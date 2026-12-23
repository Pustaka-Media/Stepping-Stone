<h1>Dirancang Agar Mudah Dibuat: DFM dan DFA</h1>

<h2>Daftar Bab Buku 64</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas <em>Design for Manufacturing</em> (DFM) dan <em>Design for Assembly</em> (DFA) pada tingkat perancangan produk mekanis pengantar hingga menengah: toleransi manufaktur dan sistem kelas ISO IT serta pengaruhnya pada pemilihan proses; perbandingan empat keluarga proses utama (permesinan, pengecoran, pembentukan lembaran logam, dan molding injeksi plastik); dampak keputusan desain terhadap biaya proses secara kualitatif; prinsip DFA termasuk tiga pertanyaan eliminasi komponen Boothroyd–Dewhurst, kemudahan orientasi dan insersi, fitur pengencang mandiri (<em>self-fastening</em>) dan penuntun pasang (<em>self-locating</em>), simetri alfa/beta serta <em>poka-yoke</em> bentuk; kuantifikasi DFA tingkat pengantar (waktu penanganan, waktu insersi, dan indeks efisiensi Perakitan <em>E<sub>ma</sub></em>); prinsip geometri ramah cetakan, bubut/frais, lembaran logam, dan las; konsolidasi komponen, pengurangan pengencang berlebih, batas servis lapangan/modularitas, dan daftar periksa audit DFM/DFA; serta dua studi kasus terhitung penuh (perombakan braket 12 menjadi 7 komponen dan evaluasi indeks DFA rakitan pompa kecil 10 menjadi 6 komponen). Buku ini TIDAK membahas pemilihan material metode Ashby secara rinci (milik Buku 63), keandalan/ekodesain/keamanan mendalam (milik Buku 65), estimasi biaya moneter lengkap dan <em>value engineering</em> (milik Buku 68), pemrograman CNC/perencanaan proses rinci (cabang Teknik Produksi dan Manufaktur), maupun perancangan <em>mold</em>/<em>die</em> detail (Buku 40 cabang Teknik Produksi dan Manufaktur).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>Boothroyd, G., Dewhurst, P., &amp; Knight, W. A. (2011).</strong> <em>Product Design for Manufacture and Assembly</em> (Edisi ke-3). Boca Raton, FL: CRC Press. (Rujukan utama prinsip DFM/DFA, tiga pertanyaan eliminasi komponen, simetri alfa/beta, waktu penanganan/insersi, dan efisiensi desain perakitan <em>E<sub>ma</sub></em>.)</li>
  <li><strong>Ulrich, K. T., Eppinger, S. D., &amp; Yang, M. C. (2020).</strong> <em>Product Design and Development</em> (Edisi ke-7). New York: McGraw-Hill Education. (Rujukan Bab 13 tentang DFM, pemicu biaya desain, arsitektur produk modular, dan rekayasa konkuren.)</li>
  <li><strong>Bralla, J. G. (Ed.). (1999).</strong> <em>Design for Manufacturability Handbook</em> (Edisi ke-2). New York: McGraw-Hill. (Rujukan pedoman praktis toleransi proses, sudut lepas cetakan, ketebalan dinding seragam, rusuk, radius sudut dalam permesinan, dan jarak lubang lembaran logam.)</li>
  <li><strong>ISO 286-1:2010.</strong> <em>Geometrical product specifications (GPS) — ISO code system for tolerances on linear sizes — Part 1: Basis of tolerances, deviations and fits.</em> Jenewa: International Organization for Standardization. (Rujukan sistem kelas toleransi internasional IT untuk pencocokan proses.)</li>
</ul>

<details>
<summary><h2>Bab 1: Fondasi Design for Manufacturing (DFM): Menyelaraskan Bentuk dengan Kemampuan Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan landasan konsep DFM sebagai jembatan antara geometri desain produk dan keterbatasan proses manufaktur. Seluruh uraian membatasi pembahasan pada prinsip rekayasa desain yang bersifat kualitatif hingga semi-kuantitatif, tanpa masuk ke pemrograman mesin CNC maupun perhitungan biaya akuntansi penuh.</p>
  <details>
  <summary><h3>A. Pengertian dan Tujuan Strategis DFM dalam Siklus Perancangan Produk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran DFM sejak tahap konsep hingga desain detail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan definisi Design for Manufacturing (DFM), posisinya dalam rekayasa konkuren, serta pengaruh keputusan bentuk awal terhadap kemudahan produksi.</p>
  <h4>Poin bahasan</h4><p>Definisi DFM menurut Boothroyd, Dewhurst, &amp; Knight (2011) dan Ulrich, Eppinger, &amp; Yang (2020); perbedaan DFM dengan inspeksi mutu pascaproduksi; fase penguncian biaya pada desain konsep; koordinasi antara perancang mekanik dan insinyur proses.</p>
  <h4>Definisi &amp; notasi</h4><p>DFM (Design for Manufacturing) = perancangan komponen agar mudah dan ekonomis diproduksi oleh proses terpilih; DfM/A = integrasi DFM dan DFA (Boothroyd et al., 2011, Bab 1); biaya terkunci = porsi biaya produksi yang sudah ditentukan oleh keputusan geometri dan spesifikasi gambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penerapan DFM empat langkah: (1) identifikasi fungsi utama dan batas beban; (2) pilih keluarga proses kandidat berdasarkan volume produksi dan material; (3) sesuaikan geometri, jari-jari, dan ketebalan dengan kapabilitas proses; (4) tinjau ulang toleransi bersama tim manufaktur.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus rumah sensor plastik untuk produksi 50.000 unit/tahun: perubahan dari blok aluminium frais (waktu siklus lama) ke cetakan injeksi berdinding seragam 2,2 mm memangkas kebutuhan operasi sekunder. Latihan: petakan tiga keputusan geometri awal pada braket dudukan kipas yang mengunci pilihan proses sebelum gambar detail dirilis.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas prinsip konsep dan alur kerja DFM tingkat pengantar; perhitungan estimasi biaya terperinci dan value engineering dibahas di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi seluruh bab DFM berikutnya, terutama Bab 2 (toleransi manufaktur) dan Bab 3 (pemilihan proses).</p>
  <h4>Kesalahan umum</h4><p>Menganggap DFM baru diperlukan setelah prototipe gagal dibuat, padahal biaya perbaikan gambar jauh lebih murah pada tahap konsep daripada setelah perkakas cetak dibuat.</p>
  </details>
  <details>
  <summary><h3>B. Menyesuaikan Geometri Komponen dengan Kapabilitas Proses</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fitur geometris komponen dengan batas fisik perkakas produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fitur geometri yang sulit diproduksi dan menggantinya dengan bentuk yang selaras dengan kemampuan proses terpilih.</p>
  <h4>Poin bahasan</h4><p>Konsep fitur ramah proses; sudut dalam tajam vs radius ujung pahat; rongga dalam yang memerlukan rasio panjang-terhadap-diameter besar; ketergantungan bentuk terhadap arah bukaan cetakan atau sumbu pahat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kedalaman terhadap lebar rongga = d / w; jari-jari sudut dalam minimum r_min; kemampuan proses = rentang dimensi dan bentuk yang dapat dihasilkan stabil tanpa perlakuan khusus (Bralla, 1999, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi fitur: (1) tandai semua sudut tajam dalam, lubang buntu terlalu dalam, dan undercut; (2) tanyakan apakah fitur tersebut menuntut fungsi mekanis mutlak; (3) ganti sudut tajam dalam dengan fillet minimum sesuai jari-jari pahat atau ejektor; (4) dokumentasikan kompromi fungsi-produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blok manifold aluminium dengan rongga sedalam 40 mm dan lebar 10 mm (d/w = 4), penggunaan sudut tajam 0 mm memaksa EDM yang lambat. Dengan mengubah sudut menjadi radius 3 mm, rongga dapat dikerjakan dengan end mill standar. Latihan: audit sketsa rumah sakelar untuk menandai dua fitur yang mengharuskan perkakas khusus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi parameter pemotongan CNC (kecepatan potong, makan per gigi) yang menjadi cakupan cabang Teknik Produksi dan Manufaktur.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A. Menjadi jembatan ke Bab 11 (desain ramah cetakan) dan Bab 12 (desain ramah bubut/frais).</p>
  <h4>Kesalahan umum</h4><p>Membuat sudut dalam tajam semata-mata karena mudah digambar di perangkat lunak CAD tanpa mempertimbangkan jari-jari pahat potong.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Volume Produksi dengan Pemilihan Strategi DFM</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana skala produksi menggeser strategi desain komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah komponen lebih tepat dirancang untuk proses fleksibel berbiaya perkakas rendah atau proses otomatis berbiaya perkakas tinggi.</p>
  <h4>Poin bahasan</h4><p>Volume produksi rendah (prototipe/batch kecil), menengah, dan tinggi; biaya perkakas awal (tooling) vs biaya per unit; fleksibilitas perubahan desain terhadap investasi cetakan.</p>
  <h4>Definisi &amp; notasi</h4><p>V = volume produksi tahunan (unit/tahun); titik impas konseptual antara dua proses = kondisi saat total biaya (perkakas tetap + biaya variabel) bernilai setara (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks keputusan kualitatif: (1) jika V rendah (misalnya di bawah 500 unit/tahun), prioritaskan permesinan CNC atau fabrikasi lembaran logam agar terhindar dari biaya cetakan; (2) jika V tinggi (misalnya di atas 20.000 unit/tahun), optimalkan bentuk untuk molding injeksi atau die casting meski biaya perkakas awal besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen penutup pompa yang diproduksi 200 unit/tahun lebih masuk akal dirancang dari pelat baja tekuk daripada cetakan injeksi. Sebaliknya, pada 80.000 unit/tahun, penyatuan empat pelat menjadi satu cangkang cetak injeksi lebih efisien. Latihan: tentukan arah strategi DFM untuk komponen dengan target 1.000 unit/tahun vs 100.000 unit/tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tarif jam mesin, depresiasi cetakan, atau titik impas finansial detail (diserahkan ke Buku 68).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A. Mengaitkan skala produksi dengan Bab 3 (pemilihan proses) dan Bab 4 (dampak biaya kualitatif).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan desain cetakan injeksi mahal untuk produk rintisan bervolume kecil yang desainnya masih berpotensi berubah.</p>
  </details>
  <details>
  <summary><h3>D. Rekayasa Konkuren dan Peran Tim Lintas Fungsi dalam DFM</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme kolaborasi desain dan manufaktur sebelum rilis gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang alur tinjauan desain lintas fungsi antara desainer produk, insinyur manufaktur, pemasok, dan pengendali mutu.</p>
  <h4>Poin bahasan</h4><p>Tembok pemisah tradisional (over-the-wall engineering) vs rekayasa konkuren; masukan dini dari bengkel dan pemasok; pencatatan keputusan kompromi desain (design trade-off log).</p>
  <h4>Definisi &amp; notasi</h4><p>Engineering Change Order (ECO) = perintah perubahan rekayasa resmi setelah gambar dirilis; tinjauan DFM dini = pemeriksaan gambar pada tahap tata letak sebelum pemesanan bahan baku dan perkakas (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tinjauan lintas fungsi: (1) bagikan model 3D dan daftar bahan sementara sebelum finalisasi; (2) minta umpan balik terstruktur mengenai keterjepitan, akses pahat, dan ketersediaan bahan standar; (3) catat setiap usulan perubahan beserta dampak fungsionalnya; (4) kunci spesifikasi yang telah disepakati.</p>
  <h4>Contoh &amp; latihan</h4><p>Umpan balik pemasok die casting sebelum pembuatan mold menemukan bahwa rusuk setebal 4 mm di atas dinding 2 mm akan memicu sink mark. Koreksi rasio ketebalan sebelum pemotongan baja mold menghemat beberapa minggu revisi. Latihan: susun agenda rapat tinjauan DFM selama 45 menit untuk komponen rumah motor kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen proyek organisasi skala besar atau sistem ERP perusahaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A–1.C. Menjadi acuan praktis untuk Bab 18 (daftar periksa audit DFM/DFA).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan gambar final kepada bagian produksi tanpa konsultasi sehingga perubahan kecil menuntut penerbitan ECO yang memperlambat jadwal.</p>
  </details>
  <details>
  <summary><h3>E. Standarisasi Komponen dan Fitur sebagai Pengungkit DFM</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pemanfaatan ukuran standar pasar untuk menekan kompleksitas produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip standarisasi ukuran lubang, pengencang, ketebalan pelat, dan profil bahan baku pada desain komponen.</p>
  <h4>Poin bahasan</h4><p>Komponen komersial siap pakai (COTS); ukuran nominal standar metrik (ulir M4, M5, M6, ketebalan pelat 1,5 mm atau 2,0 mm); pengurangan variasi perkakas di lantai produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Katalog standar = daftar ukuran baku bahan baku dan perkakas yang umum tersedia; penyimpangan non-standar = dimensi khusus yang menuntut perkakas atau pesanan baja khusus (Bralla, 1999, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standarisasi: (1) inventarisasi semua ukuran lubang, ulir, dan ketebalan dalam satu rakitan; (2) kelompokkan dimensi yang berdekatan ke satu ukuran standar; (3) prioritaskan profil batang/pelat standar pasar; (4) verifikasi bahwa fungsi struktural tetap terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu rangka mesin yang semula memakai ulir M4, M4,5 (non-standar), M5, dan M6 disederhanakan menjadi hanya M5 dan M6. Operator tidak perlu sering mengganti mata tap atau kunci torsi. Latihan: tinjau daftar komponen rakitan meja uji dan gabungkan variasi ukuran baut yang hanya berbeda 1 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas seleksi kekuatan statis atau lelah baut (yang dibahas pada rumpun Elemen Mesin dan Kekuatan Material).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.B. Berhubungan erat dengan Bab 5 (DFA) dan Bab 15 (penghindaran pengencang berlebih).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan ketebalan pelat 1,7 mm atau diameter lubang 6,35 mm pada gambar metrik hanya karena mengikuti hasil optimasi numerik mentah tanpa membulatkan ke ukuran stok standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Toleransi Manufaktur, Kelas IT, dan Pengaruhnya terhadap Pilihan Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan hubungan antara ketepatan dimensi, standar kelas toleransi ISO 286-1, dan kapabilitas proses produksi. Pembahasan difokuskan pada pemilihan toleransi yang rasional serta pengantar analisis tumpukan toleransi sederhana untuk mendukung keputusan DFM.</p>
  <details>
  <summary><h3>A. Konsep Toleransi Dimensi dan Biaya Presisi Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna toleransi manufaktur dan konsekuensi praktis dari spesifikasi terlalu ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dimensi fungsional kritis dari dimensi non-kritis agar toleransi ketat hanya diberikan di tempat yang benar-benar diperlukan.</p>
  <h4>Poin bahasan</h4><p>Ukuran nominal, batas atas/bawah, deviasi, dan toleransi total; toleransi umum (general tolerance) vs toleransi ketat khusus; hubungan non-linear antara penyempitan toleransi dan kesulitan produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>T = batas atas - batas bawah (mm); toleransi simetris ditulis ±t sehingga T = 2t (ISO 286-1:2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur alokasi toleransi DFM: (1) tandai seluruh permukaan kontak, dudukan bantalan, dan sambungan presisi sebagai fitur kritis; (2) biarkan permukaan bebas udara menggunakan toleransi umum bengkel; (3) periksa apakah setiap toleransi ketat memiliki alasan fungsi yang terdokumentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat penutup debu berlubang baut M6 tidak memerlukan toleransi posisi ±0,02 mm; toleransi ±0,25 mm sudah cukup untuk perakitan mulus sekaligus menghindari proses gerinda atau reaming tambahan. Latihan: klasifikasikan lima dimensi pada poros berstep menjadi dimensi fungsional kritis dan non-kritis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar GD&amp;T lanjutan secara menyeluruh (topik tersebut dibahas pada rumpun Gambar Teknik, CAD, dan Simulasi).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.B. Menjadi dasar bagi Bab 2.B (kelas IT) dan Bab 2.E (tumpukan toleransi).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan toleransi ±0,05 mm secara menyeluruh di blok judul gambar sehingga setiap sisi luar non-fungsional memicu biaya pengerjaan dan inspeksi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Memahami Sistem Kelas Toleransi ISO (IT Grade) dalam Pemilihan Proses</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kelas toleransi internasional sebagai bahasa bersama antara desainer dan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca makna kelas toleransi IT5 sampai IT13 dan memetakannya ke keluarga proses manufaktur yang wajar.</p>
  <h4>Poin bahasan</h4><p>International Tolerance Grade (IT); rentang kelas IT untuk permesinan presisi, permesinan umum, pengecoran, dan pencetakan plastik; ketergantungan nilai toleransi terhadap rentang ukuran nominal.</p>
  <h4>Definisi &amp; notasi</h4><p>IT = kelas toleransi baku ISO 286-1:2010 (semakin kecil angka IT, semakin sempit toleransinya); contoh urutan umum: IT5–IT7 (gerinda/reaming), IT7–IT10 (bubut/frais standar), IT11–IT13 (pengecoran pasir/die casting kasar, sesuai ukuran nominal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencocokan proses: (1) tentukan kelas IT yang dibutuhkan oleh fungsi suaian; (2) bandingkan dengan tabel kapabilitas proses referensi (Bralla, 1999); (3) jika proses pilihan utama tidak sanggup mencapai IT tersebut, pilih apakah akan menambah operasi akhir lokal atau melonggarkan spesifikasi desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang dudukan bantalan menuntut ketelitian sekelas IT6–IT7; pengecoran pasir biasa tidak dapat mencapainya langsung, sehingga desain menambahkan stok permesinan (machining allowance) 2–3 mm untuk dibubut akhir. Latihan: petakan empat fitur pada rumah roda gigi ke proses awal dan proses finishing bila diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi tabel suaian poros-lubang lengkap H7/g6 untuk perakitan transmisi daya (dibahas di rumpun Elemen Mesin dan Gambar Teknik).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.A. Langsung terhubung dengan Bab 3 (pemilihan proses).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan satu proses tunggal seperti pengecoran atau pencetakan 3D FDM mampu memenuhi kelas IT6 secara konsisten tanpa operasi permesinan lanjutan.</p>
  </details>
  <details>
  <summary><h3>C. Permukaan Kritis vs Permukaan Bebas dalam Gambar DFM</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan pembedaan visual dan fungsional untuk menyederhanakan pembuatan benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi datum primer, permukaan pasangan, dan permukaan luar bebas untuk meminimalkan jumlah permukaan yang harus dikerjakan presisi.</p>
  <h4>Poin bahasan</h4><p>Permukaan datum; permukaan kontak (mating surface); permukaan bebas (free surface); stok permesinan lokal (boss atau pad) untuk menghindari pengerjaan satu sisi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Boss/pad = tonjolan lokal kecil pada permukaan cor yang hanya diratakan pada titik tumpu baut atau rangka sehingga area pemotongan frais jauh berkurang (Bralla, 1999).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyederhanaan permukaan: (1) tentukan permukaan kontak minimum yang menjamin stabilitas geometris; (2) pecah alas datar luas pada komponen cor menjadi empat pad tumpu terpisah; (3) arahkan permesinan akhir hanya pada pad dan lubang pasak.</p>
  <h4>Contoh &amp; latihan</h4><p>Alas rumah pompa cor seluas 200 × 150 mm yang diganti dengan empat pad sudut 30 × 30 mm memangkas luas area frais secara drastis sekaligus menjaga bidang duduk tetap stabil dan rata. Latihan: rancang ulang sisi bawah dudukan kompresor cor agar tidak perlu difrais seluruh permukaannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi kekakuan kontak elemen hingga (FEA).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.A–2.B. Berhubungan dengan Bab 12 (prinsip desain ramah bubut/frais).</p>
  <h4>Kesalahan umum</h4><p>Memerintahkan pengerjaan frais halus pada seluruh permukaan benda cor padahal hanya tiga titik tumpuan baut yang bersentuhan dengan rangka.</p>
  </details>
  <details>
  <summary><h3>D. Kekasaran Permukaan dan Pengaruhnya terhadap Operasi Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterkaitan antara nilai kekasaran permukaan (Ra) dan urutan pengerjaan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas kekasaran permukaan yang memadai bagi fungsi geser, segel, atau tampilan tanpa memaksa pemolesan berlebihan.</p>
  <h4>Poin bahasan</h4><p>Kekasaran rata-rata aritmetika Ra (µm); keterkaitan antara Ra dan kebutuhan proses (frais kasar, frais halus, gerinda, lapping); toleransi dimensi vs kekasaran permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ra = deviasi rata-rata profil permukaan terhadap garis tengah (µm); catatan prinsip: toleransi sangat sempit menuntut kekasaran permukaan yang rendah agar kesalahan pengukuran tidak didominasi tekstur puncak-lembah. (Rujukan: ISO 286-1:2010; Bralla, 1999, Bab 1.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemilihan Ra: (1) identifikasi fungsi permukaan (bebas, kontak statis, permukaan segel elastomer, bantalan luncur); (2) terapkan nilai Ra paling longgar yang masih aman menurut standar komponen pasangan (misalnya segel cincin-O); (3) periksa kesesuaian dengan proses utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Sisi luar braket dicat bubuk tidak membutuhkan Ra 0,4 µm hasil gerinda; kekasaran Ra 3,2–6,3 µm bahkan memberi cengkeraman cat yang lebih baik. Latihan: bandingkan tuntutan kekasaran untuk alur cincin-O statis, dinding luar rumah motor, dan dudukan bantalan poros.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tribologi keausan, pelumasan hidrodinamik, atau kelelahan kontak (cakupan rumpun Tribologi dan Pelumasan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.B. Terhubung ke Bab 4 (dampak keputusan desain terhadap biaya proses secara kualitatif).</p>
  <h4>Kesalahan umum</h4><p>Meminta kekasaran sangat halus (Ra 0,8 µm) pada permukaan yang hanya bersentuhan dengan udara atau akan dilapisi cat pelindung.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Tumpukan Toleransi Sederhana: Kasus Terburuk (Worst-Case) vs RSS</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alat hitung praktis untuk memeriksa celah rakitan akibat akumulasi toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung variasi celah maksimum/minimum dengan metode Worst-Case dan Root-Sum-Square (RSS) untuk melonggarkan toleransi komponen tanpa gagal rakit.</p>
  <h4>Poin bahasan</h4><p>Rantai dimensi (loop toleransi); metode batas ekstrem (Worst-Case); metode statistik akar jumlah kuadrat (RSS); asumsi distribusi independen dan terpusat pada RSS.</p>
  <h4>Definisi &amp; notasi</h4><p>T_WC = Σ |t_i|; T_RSS = √(Σ t_i²); kedua rumus berlaku untuk komponen dimensi linear satu arah dengan batas simetris ±t_i. (Rujukan: ISO 286-1:2010; Bralla, 1999, Bab 1.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan rantai: (1) susun sketsa loop dimensi tertutup hingga celah yang diperiksa; (2) hitung T_WC sebagai batas paling konservatif; (3) jika T_WC terlalu lebar, hitung T_RSS sebagai estimasi statistik untuk produksi massal yang terkendali (Cp/Cpk baik); (4) alokasikan ulang toleransi pada elemen termudah.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat pelat bertumpuk memiliki toleransi masing-masing ±0,20 mm, ±0,15 mm, ±0,25 mm, dan ±0,10 mm. Perhitungan menghasilkan T_WC = 0,20 + 0,15 + 0,25 + 0,10 = ±0,70 mm, sedangkan T_RSS = √(0,04 + 0,0225 + 0,0625 + 0,01) = ±0,367 mm (penurunan rentang sekitar 47,5% dibandingkan Worst-Case). Latihan: jika celah maksimum yang diizinkan ±0,50 mm, tentukan apakah perakitan aman di bawah Worst-Case atau menuntut pengendalian statistik.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tumpukan linear 1D pengantar; simulasi Monte Carlo 3D tidak termasuk cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.A. Menjadi jembatan ke analisis keandalan rakitan dan pengendalian kualitas.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus RSS untuk produksi batch sangat kecil (misalnya 5 unit) atau proses yang belum stabil, di mana asumsi distribusi normal terpusat tidak berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pemilihan Proses: Permesinan, Pengecoran, Pembentukan Lembaran, dan Molding</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan empat keluarga proses manufaktur utama dari sudut pandang bentuk komponen, volume produksi, sifat material dasar, dan toleransi yang dapat dicapai. Fokusnya adalah pemilihan konsep proses untuk desain produk, bukan tata cara pengoperasian mesin.</p>
  <details>
  <summary><h3>A. Matriks Seleksi Awal Keluarga Proses Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kerangka sistematis untuk menyaring empat kelompok proses utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring kandidat proses antara permesinan, pengecoran, pembentukan lembaran, dan molding berdasarkan bentuk, material, serta volume.</p>
  <h4>Poin bahasan</h4><p>Proses pengurangan material (subtraktif/permesinan); proses solidifikasi (pengecoran &amp; molding); proses deformasi plastis (pembentukan lembaran); batasan geometris 2D, 2.5D, dan 3D kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter penyaring utama: (1) keluarga material; (2) kompleksitas rongga/dinding; (3) volume produksi; (4) target toleransi dan kekasaran awal (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyaringan: (1) singkirkan proses yang tidak kompatibel dengan material komponen (misalnya molding injeksi termoplastik untuk baja karbon); (2) singkirkan proses yang melampaui anggaran waktu/perkakas untuk volume target; (3) evaluasi dua kandidat tersisa pada tingkat fitur lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Penutup kotak elektronik berdimensi tipis konstan dan volume 10.000 unit/tahun paling cocok disaring ke pembentukan lembaran logam atau molding injeksi plastik, bukan frais dari blok padat. Latihan: saring tiga keluarga proses kandidat untuk poros berstep baja dan bodi katup aluminium berongga dalam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proses manufaktur aditif lanjutan, sinter metalurgi serbuk penuh, atau mikrofabrikasi semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.C dan Bab 2.B. Menjadi peta panduan bagi Bab 3.B sampai Bab 3.F.</p>
  <h4>Kesalahan umum</h4><p>Memilih proses hanya karena mesin tersebut kebetulan tersedia di bengkel kampus tanpa mempertimbangkan kelayakan pada volume produksi target.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik dan Batas Desain untuk Permesinan (Bubut dan Frais)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan permesinan unggul serta keterbatasan geometrinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri komponen yang ideal untuk bubut/frais serta menghindari fitur yang meningkatkan limbah serpihan material.</p>
  <h4>Poin bahasan</h4><p>Proses subtraktif; buy-to-fly ratio (rasio massa bahan baku terhadap massa produk jadi); aksesibilitas pahat lurus; keunggulan pada akurasi dimensi tinggi dan biaya perkakas awal rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi material = m_jadi / m_bahan_baku; pada permesinan dari blok padat berongga, proporsi serpihan (scrap) dapat menjadi sangat besar dibanding proses cetak mendekati bentuk akhir (near-net-shape). (Rujukan: Bralla, 1999; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kelayakan permesinan: (1) periksa apakah bentuk bersifat aksisimetris (bubut) atau prismatik (frais); (2) perkirakan berapa persen volume blok awal yang harus dibuang; (3) pastikan tidak ada rongga tertutup penuh atau sudut dalam tajam tanpa jalan keluar pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros transmisi berdiameter 25–40 mm berbahan baja karbon sangat sesuai dibuat melalui bubut karena rasio serpihan moderat dan akurasi konsentrisitas tinggi. Latihan: identifikasi dua komponen pada sepeda lipat yang lebih ideal dibubut dibandingkan dicor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi umur pahat Taylor, pemrograman G-code, atau gaya potong (ranah cabang Teknik Produksi).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.A. Diperdalam aturan geometrinya pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Merancang kotak tipis berongga dalam yang harus difrais dari balok aluminium pejal untuk produksi puluhan ribu unit sehingga rasio serpihan sangat boros.</p>
  </details>
  <details>
  <summary><h3>C. Karakteristik dan Batas Desain untuk Pengecoran Logam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kelebihan pengecoran untuk geometri 3D kompleks dan cacat desain yang perlu dihindari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan komponen logam berongga/kompleks layak dicor serta membedakan kebutuhan dasar cor pasir dan die casting.</p>
  <h4>Poin bahasan</h4><p>Pengecoran pasir (cetakan sekali pakai, fleksibel untuk ukuran besar/volume kecil) vs die casting (cetakan logam permanen, presisi lebih baik, volume tinggi); penyusutan solidifikasi; inti pasir (core).</p>
  <h4>Definisi &amp; notasi</h4><p>Shrinkage allowance = penyusutan dimensi saat logam cair membeku; ketebalan dinding minimum untuk menjamin pengisian logam cair sebelum membeku dini. (Rujukan: Bralla, 1999; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi kelayakan cor: (1) periksa apakah komponen memiliki bentuk internal berongga yang sulit dipahat; (2) pastikan semua rongga dapat dibentuk oleh inti yang punya jalan keluar (core print); (3) pilih cor pasir untuk batch kecil atau die casting untuk logam non-fero volume besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumah pompa air berongga spiral akan memakan waktu sangat lama bila difrais penuh, tetapi efisien bila dicor sebagai near-net-shape lalu hanya diratakan pada bidang flens dan lubang poros. Latihan: bandingkan kelayakan cor pasir dan die casting untuk komponen braket aluminium 500 unit vs 40.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sistem saluran tuang (gating/riser) atau simulasi solidifikasi (ranah Buku 40 cabang Teknik Produksi).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.A. Berhubungan erat dengan Bab 11 (sudut lepas dan ketebalan seragam).</p>
  <h4>Kesalahan umum</h4><p>Menggambar percabangan rusuk tebal menempel di dinding tipis yang memicu titik panas (hot spot) dan rongga penyusutan (shrinkage porosity).</p>
  </details>
  <details>
  <summary><h3>D. Karakteristik dan Batas Desain untuk Pembentukan Lembaran Logam</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan potensi kekuatan-berat dan efisiensi material dari proses potong-tekuk pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang bentuk yang dapat dipotong dari lembaran datar dan ditekuk tanpa robek atau gangguan alat tekan.</p>
  <h4>Poin bahasan</h4><p>Proses blanking, punching, dan bending; pola bentangan datar (flat pattern); radius tekuk dalam minimum; arah serat hasil canai pelat (grain direction).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas umum radius tekuk dalam R_min sebanding dengan ketebalan pelat t (bergantung keuletan logam); kelonggaran tekuk BA = (π/180) · A · (R + K · t), dengan A sudut tekuk derajat dan K faktor posisi sumbu netral (Bralla, 1999).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur evaluasi lembaran logam: (1) pastikan komponen memiliki ketebalan dinding seragam penuh; (2) periksa apakah bentangan datar bersarang rapat (nesting) untuk menekan sisa pelat; (3) jaga jarak lubang ke tepi tekukan agar lubang tidak melengkung (oval) saat ditekuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pelat baja dengan R = 3,0 mm, t = 2,0 mm, sudut tekuk A = 90°, dan faktor K = 0,40, kelonggaran tekuknya BA = (π/180) × 90 × (3,0 + 0,40 × 2,0) = 5,969 mm. Latihan: identifikasi fitur yang membuat suatu braket pelat tidak dapat dibentangkan menjadi lembaran datar tanpa pengelasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan gaya tekan press brake maupun konstruksi die progresif multi-tahap.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.A. Diperluas pada Bab 13 (prinsip desain ramah lembaran logam dan las).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan lubang baut tepat di garis tekukan sehingga setelah ditekuk bentuk lubang berubah menjadi elips dan baut tidak bisa masuk.</p>
  </details>
  <details>
  <summary><h3>E. Karakteristik dan Batas Desain untuk Molding Injeksi Plastik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kemampuan pencetakan injeksi dalam mengintegrasikan banyak fitur sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah komponen termoplastik memenuhi syarat untuk cetak injeksi dan mengenali risiko cacat cetakan akibat geometri.</p>
  <h4>Poin bahasan</h4><p>Molding injeksi termoplastik; garis pemisah cetakan (parting line); sudut lepas (draft angle); rusuk penguat (rib), bos baut, dan risiko sink mark.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ketebalan rusuk terhadap dinding utama disarankan dijaga sekitar 0,5–0,6 kali ketebalan dinding nominal untuk mencegah cekungan susut permukaan (sink mark) di sisi kosmetik (Bralla, 1999).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi desain molding: (1) tentukan bidang garis pemisah cetakan agar benda dapat dilepas dengan dua belah mold sederhana; (2) pastikan semua dinding vertikal searah bukaan memiliki draft angle; (3) konversi dinding tebal menjadi dinding tipis berusuk agar waktu pendinginan pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila cangkang penutup ABS memiliki tebal dinding nominal 2,5 mm, maka ketebalan rusuk penguat yang aman berada pada kisaran 1,25–1,50 mm agar sisi luar tidak berbayang cekung. Latihan: tunjukkan arah bukaan cetakan terbaik pada sebuah wadah plastik berbentuk huruf U.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sistem saluran pendingin mold, analisis aliran lelehan (moldflow), atau pemilihan polimer spesifik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.A. Berhubungan langsung dengan Bab 11 (sudut lepas, dinding seragam, undercut).</p>
  <h4>Kesalahan umum</h4><p>Merancang satu bagian dinding setebal 8 mm pada rumah plastik hanya untuk mengejar kekakuan, sehingga waktu pendinginan membengkak dan timbul rongga udara internal (void).</p>
  </details>
  <details>
  <summary><h3>F. Studi Banding Kualitatif Empat Proses untuk Satu Komponen Contoh</h3></summary>
  <p><strong>Catatan:</strong> Mensintesis perbandingan keempat keluarga proses pada kasus komponen nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perbandingan lintas proses untuk satu fungsi mekanis yang sama guna melatih intuisi pemilihan proses.</p>
  <h4>Poin bahasan</h4><p>Konsep arsitektur alternatif (redesain sesuai proses); kompromi biaya perkakas, waktu siklus, integrasi fitur, dan kekakuan spesifik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel perbandingan kualitatif: atribut utama meliputi biaya perkakas awal, keleluasaan bentuk 3D, pemborosan bahan, kebutuhan pengerjaan akhir, dan ambang volume ekonomis (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur studi banding: (1) tetapkan fungsi tunggal (misalnya dudukan penyangga sensor); (2) sketsa ulang bentuk spesifik yang paling ramah untuk masing-masing proses (bukan memakai gambar yang sama persis); (3) nilai kelayakan setiap alternatif pada skenario volume kecil vs besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyangga sensor dapat dibuat sebagai: (a) balok aluminium difrais untuk 20 unit uji; (b) pelat baja tekuk untuk 1.000 unit; atau (c) komponen plastik nilon cetak injeksi berusuk untuk 50.000 unit. Latihan: buat perbandingan serupa untuk komponen tuas rem tangan berukuran kecil.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan bersifat kualitatif-strategis tanpa memasukkan angka kurs atau harga bahan baku aktual.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.B–3.E. Mengantarkan langsung ke Bab 4 (dampak biaya proses secara kualitatif).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu file CAD yang sama persis untuk membandingkan biaya pengecoran dan lembaran logam tanpa menyesuaikan geometri terhadap karakter masing-masing proses.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dampak Keputusan Desain terhadap Biaya Proses secara Kualitatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pemicu utama biaya produksi (cost drivers) akibat keputusan desain seperti jumlah setelan, kompleksitas perkakas, limbah bahan, dan operasi inspeksi. Pembahasan tetap kualitatif; pemodelan biaya moneter dan value engineering menjadi cakupan Buku 68.</p>
  <details>
  <summary><h3>A. Peta Pemicu Biaya (Cost Drivers) pada Desain Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mengenali faktor desain yang paling kuat mengerek biaya manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana geometri, material, toleransi, dan jumlah operasi memengaruhi beban biaya relatif suatu komponen.</p>
  <h4>Poin bahasan</h4><p>Cost driver material (massa &amp; rasio scrap), cost driver pemrosesan (waktu siklus &amp; jumlah setelan), cost driver perkakas (slider/inti), dan cost driver mutu (inspeksi ketat).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan konseptual: beban biaya relatif = fungsi(kompleksitas fitur, kelas toleransi, kebutuhan setelan ulang, volume) (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi pemicu biaya: (1) telusuri setiap operasi yang dibutuhkan untuk mengubah bahan mentah menjadi komponen jadi; (2) tandai operasi yang hanya ada akibat satu fitur kecil; (3) uji apakah fitur tersebut dapat dihapus atau disederhanakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu alur kecil di sisi belakang blok membuat benda harus dibalik dan dicekam ulang pada mesin frais; satu fitur sepele itu menambah biaya setelan dan risiko kesalahan datum. Latihan: daftar tiga pemicu biaya teratas pada sebuah roda gigi poros sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tarif rupiah/dolar per jam mesin atau perhitungan akuntansi biaya langsung (cakupan Buku 68).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.F. Menjadi kerangka bagi Bab 4.B–4.E.</p>
  <h4>Kesalahan umum</h4><p>Hanya berfokus pada penghematan massa bahan baku tanpa menyadari bahwa geometri yang semakin rumit justru melipatgandakan waktu mesin.</p>
  </details>
  <details>
  <summary><h3>B. Dampak Jumlah Setelan Mesin (Setup) dan Pencekaman Khusus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan biaya tersembunyi akibat terlalu banyak sisi pengerjaan pada mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan fitur pengerjaan ke sesedikit mungkin arah akses pahat untuk menekan waktu setelan dan error posisi.</p>
  <h4>Poin bahasan</h4><p>Setelan tunggal vs multi-setelan; ragum standar vs fixture khusus; kesalahan tumpukan akibat pelepasan dan pencekaman ulang benda kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan kualitatif: pengurangan jumlah sisi pengerjaan mengurangi waktu henti produksi untuk pemposisian ulang serta menjaga ketelitian hubungan posisi antar-lubang. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 1.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyederhanaan setelan: (1) kelompokkan semua lubang dan kantong berdasarkan vektor arah masuk pahat; (2) usahakan fitur berada pada satu atau dua bidang paralel; (3) bila terdapat fitur miring kecil, uji apakah dapat diluruskan ke sumbu utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggeser lubang baut kabel yang miring 15° menjadi sejajar sumbu tegak menghilangkan kebutuhan meja putar atau fixture miring khusus. Latihan: evaluasi sebuah blok dudukan sensor enam sisi untuk menekan jumlah pencekaman dari empat menjadi dua.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang konstruksi mekanis jig dan fixture secara detail.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.A. Terkait erat dengan Bab 12 (prinsip desain ramah bubut dan frais).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan lubang berulir pada tiga sudut miring berbeda tanpa alasan fungsional sehingga memaksa pencekaman ulang berkali-kali.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Kompleksitas Cetakan dan Penggeser (Slider/Lifter)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan biaya perkakas mold akibat undercut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fitur undercut yang menuntut mekanisme samping pada cetakan dan merubahnya ke bentuk bukaan lurus.</p>
  <h4>Poin bahasan</h4><p>Undercut luar dan dalam; mekanisme penggeser (side-action slider) dan lifter; lubang tembus bertingkat (shut-off) sebagai solusi bebas penggeser.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan desain bebas slider: seluruh permukaan harus memiliki jalur lepas bebas sejajar arah bukaan cetakan (line of draw) tanpa terhalang tonjolan melintang (Bralla, 1999).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penghindaran slider: (1) proyeksi siluet benda searah bukaan cetakan; (2) identifikasi daerah yang terhalang bayangan geometris; (3) terapkan lubang jendela tembus (pass-through) atau belah geometri agar dapat dicetak oleh mold dua bagian biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Kait pengunci pada sisi dinding wadah plastik yang awalnya membentuk undercut diubah dengan menambahkan lubang tembus tepat di bawah kait sehingga inti dari bawah dapat membentuk kait tanpa slider samping. Latihan: revisi lubang kunci samping pada boks plastik agar lolos cetak tanpa penggeser.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung harga baja perkakas atau waktu EDM pembuat slider.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.E. Diperdalam pada Bab 11.D (mengatasi undercut secara geometris).</p>
  <h4>Kesalahan umum</h4><p>Menggambar lubang bundar samping di dinding kotak cetak injeksi tanpa menyadari bahwa fitur itu memaksa tambahan inti samping bergerak.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Limbah Material dan Operasi Sekunder (Deburring &amp; Finishing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan beban pengerjaan tambahan pasca-proses utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun desain yang meminimalkan sisa serpihan (scrap), burrs tajam, dan kebutuhan penghilangan tepi tajam secara manual.</p>
  <h4>Poin bahasan</h4><p>Deburring manual; pemilihan chamfer terintegrasi pada proses potong; pelapisan permukaan yang membutuhkan masking khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Masking = penutupan sementara area fungsional (misalnya ulir atau bidang kontak konduktif) sebelum proses pengecatan atau pelapisan, yang meningkatkan waktu kerja manual. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 1.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengurangan operasi sekunder: (1) berikan chamfer tipis pada tepi yang mudah menghasilkan burr; (2) rancang area bebas cat agar terhindar dari masking rumit; (3) hindari pemotongan sudut dalam yang menuntut pembersihan kikir manual.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan chamfer 0,5 × 45° langsung pada profil pahat bubut menghapus tahap pengikiran manual di meja perakitan setelah pembubutan selesai. Latihan: tinjau komponen rumah konektor logam yang akan dicat bubuk dan tentukan area mana yang perlu didesain bebas masking.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik kimia pelapisan logam (anodizing, elektroplating) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.A. Terkait dengan Bab 2.D (kekasaran permukaan).</p>
  <h4>Kesalahan umum</h4><p>Melupakan tahap deburring dan masking saat membandingkan alternatif desain sehingga operasi sekunder justru menjadi beban tersembunyi.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Persyaratan Inspeksi dan Risiko Cacat Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kaitan antara ketatnya spesifikasi gambar dan biaya pemeriksaan mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari fitur yang sulit diukur dengan alat ukur bengkel standar (jangka sorong/mikrometer) kecuali benar-benar kritis.</p>
  <h4>Poin bahasan</h4><p>Pengukuran kontak standar vs CMM (Coordinate Measuring Machine); aksesibilitas alat ukur; korelasi antara toleransi ketat dan tingkat produk afkir (scrap rate).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya kegagalan mutu = beban dari bagian yang harus diperbaiki (rework) atau dibuang akibat proses tidak mampu mempertahankan spesifikasi terlalu ketat. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 1.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit kemudahan inspeksi: (1) periksa apakah setiap dimensi ber-toleransi dapat diukur dari datum yang sama dengan datum pencekaman; (2) hindari dimensi tersembunyi di dasar lubang sempit; (3) selaraskan akurasi desain dengan kapabilitas proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Memberikan dimensi kedalaman bahu internal dari sisi luar yang tak sejajar datum memaksa pemeriksaan dengan fixture ukur khusus; merujuknya dari permukaan datum atas membuat pengecekan cepat dengan pengukur kedalaman standar. Latihan: revisi penempatan dimensi kritis pada sketsa dudukan bantalan agar mudah diverifikasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori Statistical Process Control (SPC) atau diagram kendali mutu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.E dan Bab 4.A. Menjadi jembatan ke Bab 17 (pengantar ke estimasi biaya Buku 68).</p>
  <h4>Kesalahan umum</h4><p>Menentukan dimensi teoretis di titik perpotongan maya luar benda yang tidak dapat disentuh langsung oleh rahang jangka sorong maupun sensor standar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Fondasi Design for Assembly (DFA) dan Tiga Pertanyaan Eliminasi Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari pembuatan komponen tunggal ke kemudahan menggabungkan komponen menjadi produk utuh. Pusat metode ini adalah pengurangan jumlah komponen secara rasional menggunakan uji fungsi tiga pertanyaan Boothroyd–Dewhurst.</p>
  <details>
  <summary><h3>A. Pengertian DFA dan Mengapa Pengurangan Komponen Menekan Biaya Total</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan DFA sebagai langkah pertama sebelum mengoptimalkan proses komponen tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penghapusan satu komponen menghapus sekaligus biaya material, biaya perkakas, pengadaan, penyimpanan, perakitan, dan risiko cacat.</p>
  <h4>Poin bahasan</h4><p>Design for Assembly (DFA); efek berantai pengurangan part (cascading cost reduction); perbedaan mengoptimalkan pembuatan part vs menghilangkan part itu sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Boothroyd et al. (2011, Bab 1), setiap komponen yang dihapus tidak hanya menghilangkan waktu pasangnya, tetapi juga biaya gambar, manajemen inventaris, inspeksi masuk, dan risiko salah pasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan prioritas DFM/DFA: (1) lakukan analisis DFA terlebih dahulu untuk menghapus komponen yang tidak mutlak perlu; (2) baru terapkan DFM pada komponen-komponen yang benar-benar tersisa agar tidak membuang waktu mengoptimalkan komponen yang sebenarnya bisa dieliminasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus dua braket siku terpisah dan empat sekrup dengan melipat pelat dasar langsung menurunkan jumlah SKU inventaris dari 12 menjadi beberapa item saja. Latihan: uraikan lima biaya tidak langsung yang ikut hilang ketika satu baut dan ring berhasil dieliminasi dari lini perakitan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ongkos logistik, pergudangan, atau pembelian (cakupan Buku 68 dan manajemen rantai pasok).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A. Membuka seluruh bagian DFA pada Bab 5–10.</p>
  <h4>Kesalahan umum</h4><p>Langsung memperbaiki toleransi dan bentuk suatu sekrup agar lebih murah dibubut sebelum mempertanyakan apakah sekrup itu sebenarnya perlu ada.</p>
  </details>
  <details>
  <summary><h3>B. Tiga Pertanyaan Eliminasi Komponen Boothroyd–Dewhurst</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alat uji paling mendasar untuk menetapkan jumlah komponen minimum teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tiga pertanyaan uji fungsi secara disiplin terhadap setiap komponen dalam suatu rakitan.</p>
  <h4>Poin bahasan</h4><p>Konsep jumlah komponen minimum teoretis (N_min); gerakan relatif fungsional; perbedaan material/sifat fisik wajib; akses perakitan atau pembongkaran servis wajib.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pertanyaan Boothroyd–Dewhurst (Boothroyd et al., 2011, Bab 3): (1) Apakah komponen bergerak relatif terhadap bagian yang sudah terpasang selama produk beroperasi? (2) Apakah komponen harus terbuat dari material berbeda atau terisolasi secara fisik? (3) Apakah komponen harus terpisah agar perakitan atau pembongkaran servis komponen lain dimungkinkan?</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi N_min: (1) pilih satu komponen dasar (base part) sebagai acuan awal (dihitung wajib = 1); (2) untuk setiap komponen berikutnya, tanyakan ketiga pertanyaan tersebut; (3) jika ketiganya dijawab 'Tidak', komponen tersebut adalah kandidat eliminasi/integrasi; (4) jika minimal satu dijawab 'Ya', tandai sebagai komponen wajib.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rakitan pompa kecil: impeler berputar relatif terhadap rumah (Ya pada Q1 menjadi wajib); cincin-O harus elastomer lunak berbeda dari rumah kaku (Ya pada Q2 menjadi wajib); tutup rumah harus dibuka untuk membersihkan sumbatan (Ya pada Q3 menjadi wajib); sedangkan empat ring pegas terpisah umumnya menjawab 'Tidak' pada ketiga pertanyaan menjadi kandidat eliminasi. Latihan: uji lima komponen dalam rakitan senter genggam menggunakan ketiga pertanyaan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Uji tiga pertanyaan mengidentifikasi kandidat teoretis; keputusan akhir tetap harus mempertimbangkan batas servis dan biaya perkakas (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.A. Digunakan langsung dalam perhitungan indeks efisiensi DFA pada Bab 9, 19, dan 20.</p>
  <h4>Kesalahan umum</h4><p>Menjawab 'Ya' pada pertanyaan gerak relatif padahal komponen hanya bergerak saat dirakit, bukan selama produk menjalankan fungsi kerjanya.</p>
  </details>
  <details>
  <summary><h3>C. Mengidentifikasi Komponen Pengikat dan Pendukung sebagai Kandidat Eliminasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan untuk mengenali komponen non-produktif (sekrup, ring, mur, pasak tambahan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan komponen fungsional inti dari komponen pendukung yang hanya ada akibat cara penyambungan lama.</p>
  <h4>Poin bahasan</h4><p>Komponen primer (pembawa fungsi) vs komponen sekunder (pengikat/penghubung); pengencang terpisah; gasket datar terpisah yang dapat diganti desain alur.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi DFA dasar: baut, mur, ring datar, ring pegas, dan lem biasanya tidak memenuhi satu pun dari tiga kriteria minimum teoretis apabila terdapat alternatif penggabungan bentuk. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit cepat: (1) hitung total komponen; (2) pisahkan jumlah pengencang (baut/mur/ring) dari komponen struktur; (3) bila rasio pengencang melebihi setengah dari total jumlah bagian, tandai rakitan sebagai prioritas tinggi untuk konsolidasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Braket 12 komponen yang memiliki 4 sekrup dan 4 ring berarti 67% jumlah komponennya hanyalah pengencang. Peluang penyederhanaannya sangat besar. Latihan: audit sebuah colokan listrik atau stopkontak sederhana untuk menghitung persentase komponen pengencangnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan torsi pengencangan sambungan baut kritis berbeban tinggi (cakupan Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.B. Diperdalam pada Bab 14 (konsolidasi komponen) dan Bab 15 (penggantian sekrup).</p>
  <h4>Kesalahan umum</h4><p>Menghitung baut dan ring sebagai komponen struktural yang tak tersentuh sehingga rasio efisiensi DFA sulit meningkat.</p>
  </details>
  <details>
  <summary><h3>D. Peran Komponen Dasar (Base Part) sebagai Pondasi Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi memilih satu komponen utama sebagai tempat semua bagian lain ditumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang satu komponen dasar yang stabil, berat, dan memiliki dudukan yang memudahkan perakitan dari satu arah.</p>
  <h4>Poin bahasan</h4><p>Base part; stabilitas saat diletakkan di meja rakit; fitur penumpu (nest) dan referensi posisi; perakitan berurutan dari bawah ke atas (top-down/Z-axis assembly).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip dasar perakitan satu arah (Z-axis stack): semakin banyak komponen dapat dijatuhkan lurus dari atas ke komponen dasar tanpa membalik rakitan, semakin rendah waktu dan kesalahan perakitan (Boothroyd et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan base part: (1) pilih komponen terbesar atau terberat sebagai base part; (2) berikan bidang bawah datar agar tidak terguling; (3) tambahkan pin atau dinding pemandu untuk menahan bagian lain sebelum dikunci; (4) hindari keharusan membalik rakitan di tengah proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah cangkang belakang plastik agar memiliki tiga kaki datar dan tiang pemandu papan PCB memungkinkan seluruh komponen dalam ditaruh dari atas lalu ditutup dengan cangkang depan tanpa membalik unit sekali pun. Latihan: pilih base part terbaik untuk rakitan kipas meja portabel dan rencanakan urutan tumpuk vertikalnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain meja kerja ergonomis maupun jalur konveyor otomatis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.A. Terkait dengan Bab 6 (insersi komponen) dan Bab 7 (self-locating).</p>
  <h4>Kesalahan umum</h4><p>Memulai perakitan dari komponen kecil berbentuk bulat sehingga operator harus terus memegang atau menggunakan ragum hanya agar rakitan tidak menggelinding.</p>
  </details>
  <details>
  <summary><h3>E. Hambatan Praktis dan Alasan Valid Mempertahankan Komponen Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Memberikan keseimbangan realistis bahwa tidak semua komponen kandidat eliminasi harus digabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang kapan pemisahan komponen justru lebih menguntungkan karena faktor cetakan, transportasi, perawatan, atau variasi produk.</p>
  <h4>Poin bahasan</h4><p>Batas kepraktisan konsolidasi; keterbatasan dimensi mesin cetak; biaya perawatan/penggantian bagian cepat aus; strategi platform/modularitas untuk beberapa varian produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip keseimbangan DFA: N_aktual boleh lebih besar daripada N_min apabila penggabungan menciptakan lonjakan biaya cetakan ekstrem atau menyulitkan penggantian suku cadang aus (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar pemeriksaan penahan konsolidasi: (1) apakah komponen rentan aus lebih cepat dari bagian utamanya? (2) apakah penggabungan membuat cetakan menjadi jauh lebih mahal karena undercut kompleks? (3) apakah pemisahan diperlukan untuk efisiensi pengiriman datar?</p>
  <h4>Contoh &amp; latihan</h4><p>Impeler pompa dan rumah pompa tidak digabung walau keduanya berbahan polimer karena impeler harus berputar; sementara tutup rumah pompa tetap dipisah agar pengguna dapat membuka dan membersihkan kotoran. Latihan: berikan dua alasan valid mengapa gagang teko listrik dapat dibiarkan terpisah dari wadah logamnya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam mengenai strategi servis lapangan dan modularitas disajikan di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.B. Menjadi penyeimbang bagi Bab 14 (konsolidasi komponen).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan konsolidasi absolut hingga menghasilkan satu bagian monolitik super rumit yang jika satu kaitnya patah memaksa seluruh produk dibuang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kemudahan Orientasi, Pengambilan, dan Insersi Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan faktor fisik yang menentukan seberapa cepat operator atau mesin dapat mengambil, memutar, membawa, dan memasukkan komponen ke tempatnya. Seluruh konsep mengacu pada taksonomi penanganan dan insersi Boothroyd–Dewhurst.</p>
  <details>
  <summary><h3>A. Mencegah Komponen Saling Kusut dan Menempel (Tangling &amp; Nesting)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan masalah klasik komponen kecil di kotak penampung perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendesain celah, ujung tertutup, atau tonjolan kecil agar komponen tidak saling mengait atau menumpuk rapat saat diambil.</p>
  <h4>Poin bahasan</h4><p>Tangling (saling mengait, seperti pegas ujung terbuka atau kait); nesting (saling menempel masuk ke dalam satu sama lain, seperti cangkir tipis tanpa rusuk pemisah); waktu pengambilan ekstra.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria desain bebas kusut: celah bukaan pada cincin/klip harus lebih kecil daripada ketebalan kawatnya (atau tertutup penuh) agar bagian lain tidak bisa menyelip masuk (Boothroyd et al., 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) ubah pegas ujung terbuka menjadi ujung rapat dan rata (closed &amp; ground ends); (2) beri rusuk penahan (stacking rib/stop) di bagian luar cangkir atau tutup agar tidak masuk penuh; (3) hindari celah tipis yang dapat menjepit bagian kembarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Cincin penahan kabel berbahan baja tipis yang ujungnya berjarak 2 mm sering tersangkut membentuk rantai di kotak komponen. Dengan memperkecil celah menjadi kurang dari tebal kawat 1,0 mm, waktu pengambilan kembali normal. Latihan: sketsa modifikasi kecil pada wadah plastik tipis agar mudah dipisahkan saat ditumpuk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan mekanis pengumpan getar (vibratory bowl feeder) secara detail.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.D. Menjadi bagian langsung dari penilaian waktu penanganan di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi komponen saat berada dalam jumlah besar di wadah pasok padahal di gambar tunggal bentuknya tampak sederhana.</p>
  </details>
  <details>
  <summary><h3>B. Kemudahan Pegang (Graspability): Ukuran, Ketebalan, dan Fleksibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas fisik jari manusia dalam memungut komponen dari permukaan rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah komponen terlalu kecil, terlalu tipis/licin, atau terlalu lentur sehingga menghambat pengambilan cepat satu tangan.</p>
  <h4>Poin bahasan</h4><p>Batas ukuran pegang nyaman; komponen tipis (sheet/washer di bawah 0,5 mm); komponen fleksibel (karet, kabel, pegas lunak); kebutuhan pinset atau bantuan dua tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter penanganan Boothroyd–Dewhurst: komponen di bawah 6 mm ukuran utama atau tebal di bawah 2 mm cenderung menaikkan penalti waktu pengambilan karena memerlukan pengamatan dan ketangkasan jari ekstra (Boothroyd et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur peningkatan pegang: (1) jika memungkinkan, perbesar fitur genggaman atau tambahkan tab kecil; (2) untuk komponen tipis seperti gasket, integrasikan ke permukaan bagian kaku (overmolding atau dicetak langsung) bila memungkinkan; (3) hindari bahan licin tanpa tekstur di area pegang.</p>
  <h4>Contoh &amp; latihan</h4><p>Ring datar sangat tipis sering menempel karena gaya gesek dan tegangan permukaan sehingga operator tidak sengaja mengambil dua lembar sekaligus. Mengubahnya menjadi kepala sekrup berflens menghilangkan kebutuhan memegang ring tipis terpisah. Latihan: identifikasi dua komponen pada alat tulis yang paling sulit diambil dengan sarung tangan kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biomekanika tangan atau standar ergonomi pabrik secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6.A. Menentukan kode penanganan pada Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Merancang shim penyeimbang setebal 0,2 mm yang tidak terintegrasi sehingga operator harus memisahkan lembaran satu per satu dengan pinset.</p>
  </details>
  <details>
  <summary><h3>C. Desain Bidang Pemasangan yang Terlihat Jelas (Visibilitas dan Akses)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pemasangan buta (blind assembly) dan ruang gerak tangan/obeng yang sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan target lubang, ulir, atau kait dapat dilihat dan dijangkau langsung oleh jari maupun perkakas tanpa rintangan.</p>
  <h4>Poin bahasan</h4><p>Blind assembly (perakitan buta); clearance jari dan perkakas (obeng, kunci soket); jarak dari dinding penghalang; efek penurunan visibilitas terhadap waktu insersi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip akses lurus: setiap sekrup atau kait harus memiliki jalur masuk lurus bebas halangan dengan ruang radial cukup bagi mata kunci atau gagang pengencang (Boothroyd et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit akses: (1) simulasi silinder ruang perkakas sepanjang sumbu baut di model CAD; (2) periksa benturan terhadap dinding, rusuk, atau pipa di sekitarnya; (3) geser posisi pengencang atau sediakan lubang akses pada dinding penghalang bila benar-benar terkurung.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah baut penutup diletakkan tepat di belakang flens saluran masuk pipa sehingga kunci torsi lurus tidak dapat masuk. Menggeser baut 18 mm ke samping memungkinkan obeng elektrik masuk tegak lurus dengan cepat. Latihan: periksa jarak aman dinding terhadap kepala baut soket M5 pada desain dudukan motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis jangkauan lengan robot industri.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.D. Mempengaruhi langsung nilai waktu insersi pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Merancang posisi sekrup di CAD dengan tampilan transparan sehingga lupa bahwa saat dirakit nyata tangan dan obeng tidak bisa menjangkau ke dalam.</p>
  </details>
  <details>
  <summary><h3>D. Chamfer dan Panduan Masuk untuk Mempercepat Insersi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sudut miring kecil mengubah insersi rumit menjadi mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan chamfer, radius lead-in, atau ujung tirus pada pin, poros, dan lubang pasangan.</p>
  <h4>Poin bahasan</h4><p>Lead-in chamfer; toleransi posisi awal tangan; rasio ketebalan/diameter yang menyebabkan kemacetan (jamming/wedging) saat masuk miring.</p>
  <h4>Definisi &amp; notasi</h4><p>Geometri chamfer umum: chamfer 45° atau 30° sebesar 0,5–1,5 mm pada mulut lubang dan ujung poros sudah cukup untuk mengoreksi ketidaklurusan awal tangan operator secara mandiri. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penambahan lead-in: (1) periksa semua sambungan pin-ke-lubang dan poros-ke-bushing; (2) tambahkan chamfer pada kedua sisi (paling baik pada ujung jantan dan mulut betina); (3) untuk komponen pendek yang dimasukkan ke lubang sempit, pertahankan panjang panduan agar tidak miring dan macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasukkan poros berujung rata berdiameter 10,00 mm ke lubang 10,02 mm membutuhkan ketelitian tinggi. Menambahkan ujung tirus 1,5 mm × 30° memungkinkan operator meluncurkan poros langsung masuk tanpa macet. Latihan: gambarkan modifikasi profil masuk pada pasak penentu posisi (dowel pin) agar mudah dirakit cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis gaya tekan press-fit atau pemuaian termal (shrink-fit).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6.C. Terhubung langsung dengan Bab 7 (fitur self-locating).</p>
  <h4>Kesalahan umum</h4><p>Menghapus chamfer di ujung poros dan mulut lubang karena dianggap menghemat satu langkah desain di gambar 2D.</p>
  </details>
  <details>
  <summary><h3>E. Merakit dari Satu Arah Utama (Top-Down Assembly)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan gerakan lengan operator dan mencegah pembalikan produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ulang urutan perakitan sehingga seluruh komponen utama dipasang searah sumbu vertikal atas ke bawah.</p>
  <h4>Poin bahasan</h4><p>Sumbu perakitan tunggal (Z-axis); biaya waktu pembalikan rakitan (reorientation); kestabilan komponen sementara sebelum pengikatan akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Penalti reorientasi: setiap kali produk harus dibalik 180° atau dimiringkan 90° di tengah proses, terdapat penambahan waktu tidak produktif dan risiko komponen sebelumnya bergeser jatuh. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur konversi top-down: (1) petakan arah vektor insersi tiap komponen dalam rakitan sekarang; (2) identifikasi komponen yang masuk dari bawah atau samping; (3) ubah bentuk sambungan (misalnya lubang tembus dari atas atau kait miring) agar dapat dirakit dari atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti dua sekrup yang dipasang dari bawah alas dengan dua sekrup yang menembus dari sisi atas menghilangkan langkah membalik unit berat seberat 4 kg di meja rakit. Latihan: periksa diagram rakitan lampu meja dan susun urutan baru agar seluruh pengencangan dilakukan dari satu sisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak sel kerja manufaktur atau penyeimbangan lini perakitan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.D dan Bab 6.C. Berhubungan erat dengan studi kasus di Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyisipkan satu sekrup dari sisi bawah pada langkah terakhir saat seluruh isi bagian atas masih longgar belum terkunci.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengencang Mandiri (Self-Fastening) dan Penuntun Pasang (Self-Locating)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menanamkan fungsi penyambungan dan pemposisian langsung ke dalam geometri komponen. Pembahasan mencakup fitur kait lentur (snap-fit), tab-dan-slot, serta pasak cetakan guna mengurangi kebutuhan sekrup terpisah.</p>
  <details>
  <summary><h3>A. Jenis-Jenis Fitur Pengunci Mandiri (Snap-Fit)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keluarga sambungan klik berbasis kelenturan elastis material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara tipe cantilever, annular, dan torsion snap-fit sesuai bentuk produk dan arah beban pelepasan.</p>
  <h4>Poin bahasan</h4><p>Cantilever snap-fit (lengan lentur berkait); annular snap-fit (cincin melingkar untuk benda silindris); torsion snap-fit; pengunci permanen vs dapat dilepas (separable).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan dasar: cantilever paling umum dan mudah dirancang untuk tutup kotak; annular cocok untuk tutup botol atau pipa; sudut pengunci kembali menentukan apakah kait dapat dibuka ulang tanpa patah. (Rujukan: Bralla, 1999; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan snap-fit: (1) tentukan apakah sambungan harus permanen atau bisa dibuka untuk servis; (2) periksa arah bukaan cetakan agar kait mudah dibentuk tanpa penggeser mahal; (3) pastikan bahan cukup ulet (seperti PP, ABS, POM, nilon) agar tidak retak saat melentur.</p>
  <h4>Contoh &amp; latihan</h4><p>Tutup kompartemen baterai remote menggunakan cantilever snap-fit bersudut kembali landai sehingga dapat dibuka-tutup ratusan kali. Sebaliknya, rumah pengisi daya ponsel memakai kait pengunci permanen bersudut 90°. Latihan: pilih jenis snap-fit terbaik untuk tutup tempat makan silindris dan rumah sensor persegi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain snap-fit logam pegas presisi tinggi atau kelelahan siklus tinggi di atas ratusan ribu pembukaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.C. Rumus regangan cantilever dibahas di Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kait snap-fit yang kaku pada plastik getas seperti akrilik atau polistirena biasa sehingga langsung patah pada percobaan tekan pertama.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Dasar Regangan Lentur pada Cantilever Snap-Fit</h3></summary>
  <p><strong>Catatan:</strong> Memberikan perhitungan pengantar agar lengan kait plastik tidak patah saat dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung regangan lentur maksimum pada pangkal lengan kait cantilever persegi panjang dan membandingkannya dengan batas regangan izin plastik.</p>
  <h4>Poin bahasan</h4><p>L = panjang lengan (mm); h = ketebalan pangkal lengan (mm); y = besar lendutan/tinggi kait (mm); regangan ε; regangan izin material.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus regangan lendutan lengan persegi panjang seragam: ε = (3 · y · h) / (2 · L²), untuk lenturan ujung y akibat dorongan perakitan (panduan praktis desain polimer dan Bralla, 1999). Penambahan jari-jari fillet pada pangkal lengan wajib dilakukan untuk menghindari konsentrasi tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) tentukan material (misalnya ABS atau POM) dan batas regangan izin tekannya; (2) ukur L, h, dan y; (3) hitung ε; (4) jika ε melebihi batas izin, perpanjang lengan L, kurangi tebal h, atau ubah lengan menjadi meruncing (tapered).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lengan snap-fit berbahan ABS dengan panjang L = 18,0 mm, tebal pangkal h = 2,0 mm, dan lendutan y = 1,5 mm, diperoleh ε = (3 × 1,5 × 2,0) / (2 × 18,0²) = 9,0 / 648,0 = 0,0139 atau 1,39% (masih aman di bawah batas praktis ABS sekitar 2,0%). Jika diuji pada POM dengan L = 20,0 mm, h = 2,2 mm, dan y = 1,8 mm, ε = 1,49% (aman di bawah batas praktis POM). Latihan: hitung ulang ε bila panjang lengan ABS dipendekkan menjadi 12,0 mm dan jelaskan risikonya.</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku sebagai estimasi analitis awal penampang seragam; analisis kelelahan dan efek mulur (creep) jangka panjang tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.A. Berhubungan dengan sifat mekanik dasar material (Buku 63).</p>
  <h4>Kesalahan umum</h4><p>Membuat sudut tajam di pangkal lengan kait tanpa fillet atau memendekkan L demi menghemat ruang sehingga regangan melonjak dan lengan patah.</p>
  </details>
  <details>
  <summary><h3>C. Sistem Tab-dan-Slot pada Lembaran Logam dan Plastik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengunci arah gerak sekaligus mengurangi jumlah sekrup dengan lidah dan celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pasangan lidah (tab) dan lubang celah (slot) untuk menahan satu sisi tutup sehingga sisi seberang hanya butuh satu titik pengunci.</p>
  <h4>Poin bahasan</h4><p>Tab-dan-slot (lidah dan celah); engsel hidup (living hinge) pada plastik polipropilena; pengurangan jumlah sekrup hingga separuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip penahanan engsel pasif: dua tab di sisi belakang menahan gerakan translasi dan angkat sehingga sisi depan cukup dikunci dengan satu sekrup atau satu kait snap-fit. (Rujukan: Bralla, 1999; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain tab-dan-slot: (1) tempatkan dua atau lebih tab di sisi komponen yang paling jarang dibuka; (2) pastikan ukuran slot memiliki kelonggaran masuk yang memadai terhadap tebal tab; (3) gunakan satu pengencang aktif di sisi seberang untuk menutup seluruh bingkai.</p>
  <h4>Contoh &amp; latihan</h4><p>Tutup panel baja kecil yang sebelumnya memakai empat sekrup sudut diubah menjadi dua tab selip di sisi bawah dan dua sekrup di sisi atas (atau satu pengunci putar). Waktu rakit berkurang nyata. Latihan: sketsa penempatan tab dan slot untuk tutup kotak sekering berukuran 150 × 100 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas beban geser statis atau getaran tinggi pada panel struktural pesawat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.D dan Bab 6.E. Diterapkan pada studi kasus braket di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membuat lebar celah slot persis sama dengan lebar tab tanpa kelonggaran manufaktur sehingga cat atau variasi potong menghambat penyisipan.</p>
  </details>
  <details>
  <summary><h3>D. Fitur Penuntun Pasang Mandiri (Self-Locating Features)</h3></summary>
  <p><strong>Catatan:</strong> Mempermudah penjajaran posisi komponen sebelum operasi penguncian akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menanamkan pin panduan, bahu dudukan, atau bibir tepi agar komponen jatuh tepat ke posisi akhirnya tanpa pengukuran manual.</p>
  <h4>Poin bahasan</h4><p>Self-locating; datum pin terintegrasi; bibir tumpang tindih (lap joint/lip-and-groove); pemisahan fungsi pemposisian dari fungsi pengikatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan 3-2-1 sederhana untuk lokasi bidang: komponen didudukkan stabil di satu bidang rata, ditahan dua titik arah samping, dan satu titik penghenti arah bujur agar posisi unik tanpa goyang. (Rujukan: Bralla, 1999; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan self-locating: (1) cetak pin pemandu menyatu dengan cangkang; (2) buat satu lubang bulat dan satu lubang slot lonjong (diamond pin/slot) pada pasangan agar tidak terjadi penguncian berlebih akibat toleransi jarak pin; (3) beri chamfer di ujung pin.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pin pengarah plastik yang dipasang masuk ke lubang bulat (pin pertama) dan lubang lonjong (pin kedua) pada papan sirkuit mencegah papan bengkok bila jarak antar-lubang sedikit meleset. Latihan: jelaskan mengapa dua lubang bulat kaku justru berisiko membuat komponen macet saat dirakit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi geometris posisi sejati (true position GD&amp;T) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6.D. Sangat penting untuk kecepatan perakitan otomatis maupun manual.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan batang ulir sekrup untuk menentukan posisi presisi dua komponen padahal ulir memiliki kelonggaran radial yang besar.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Penggabungan Non-Sekrup: Press-Fit, Crimp, dan Heat Staking</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan metode penyatuan cepat untuk perakitan permanen selain ulir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara press-fit, tekuk jepit (crimping), pengelasan ultrasonik, atau heat staking sesuai fungsi servis dan material.</p>
  <h4>Poin bahasan</h4><p>Press-fit (sambungan tekan); crimping/swaging (lipatan tekan logam); heat staking (pelelehan tiang plastik untuk mengunci pelat lain); ultrasonik plastik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan awal: press-fit cocok untuk poros-roda atau bushing permanen; heat staking cocok untuk mengunci pelat tipis logam/PCB ke cangkang plastik tanpa baut; pengelasan/crimp untuk volume tinggi permanen. (Rujukan: Bralla, 1999; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi metode: (1) pastikan produk atau sub-rakitan tidak menuntut pembongkaran berulang; (2) cocokkan kompatibilitas material (sejenis vs beda jenis); (3) periksa waktu siklus dan akses kepala alat penekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menahan pelat nama logam atau papan tombol ke rangka plastik secara permanen, heat staking tiga tiang cetakan sekaligus dalam satu tekanan lebih cepat dibandingkan memasang tiga sekrup kecil. Latihan: bandingkan keunggulan dan kekurangan antara heat staking dan sekrup self-tapping untuk casing pengisi daya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan gangguan (interference fit) tegangan cincin Lamé secara analitis (ranah Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.A. Menjadi jembatan ke Bab 15 (menghindari sekrup berlebih).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sambungan permanen seperti lem atau heat staking pada bagian yang harus dibuka berkala oleh teknisi servis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Simetri Geometris, Asimetri Terarah, dan Prinsip Poka-Yoke Bentuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemanfaatan simetri untuk memangkas waktu pemutaran komponen saat dirakit, serta penggunaan asimetri yang jelas (poka-yoke) saat suatu komponen hanya boleh dipasang dalam satu orientasi fungsional.</p>
  <details>
  <summary><h3>A. Konsep Simetri Alfa dan Beta dalam Orientasi Komponen</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ukuran matematis tingkat simetri komponen Boothroyd–Dewhurst.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut simetri putar alfa (α) dan beta (β) untuk menilai seberapa cepat komponen dapat diorientasikan.</p>
  <h4>Poin bahasan</h4><p>Simetri alfa (α): sudut terkecil putaran komponen mengelilingi sumbu tegak lurus arah insersi hingga profilnya tampak sama; simetri beta (β): sudut terkecil putaran mengelilingi sumbu arah insersi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang nilai α dan β: 0° (simetri penuh sepanjang sumbu, seperti bola atau poros bulat polos untuk β), 90°, 180°, hingga 360° (tidak simetris sama sekali) (Boothroyd et al., 2011, Bab 3). Semakin kecil nilai α + β, semakin cepat orientasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) tentukan sumbu insersi komponen; (2) putar komponen mengelilingi sumbu insersi untuk menemukan sudut pengulangan β; (3) putar dari ujung ke ujung tegak lurus sumbu insersi untuk menemukan sudut α; (4) jumlahkan α + β.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder polos berujung sama di kedua sisi memiliki α = 180° dan β = 0° (α + β = 180°). Jika ditambahkan alur di satu ujung, α berubah menjadi 360° karena harus diputar penuh untuk menemukan arah benar. Latihan: tentukan nilai α dan β untuk sebuah kubus pejal, sekrup kepala silinder, dan pelat persegi panjang berlubang di satu sudut.</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai untuk mengevaluasi kecepatan orientasi penanganan manual atau feeder sederhana.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6.A. Menjadi input langsung tabel waktu penanganan di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menukar definisi sumbu alfa dan beta sehingga nilai α + β menjadi keliru saat dimasukkan ke lembar hitung DFA.</p>
  </details>
  <details>
  <summary><h3>B. Menciptakan Simetri Sempurna pada Fitur Non-Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menghemat waktu orientasi dengan menyamakan kedua sisi komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan lubang atau fitur kembar yang tidak mengganggu fungsi agar operator tidak perlu memeriksa sisi atas/bawah atau kiri/kanan.</p>
  <h4>Poin bahasan</h4><p>Simetri yang disengaja (enforced symmetry); penambahan fitur cermin berbiaya rendah; dampak terhadap kesalahan orientasi dan waktu putar.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas DFA simetri: jika suatu komponen tidak boleh terbalik tetapi hampir simetris, ubahlah menjadi **simetris penuh** bila fungsi mengizinkan, atau buatlah **jelas tidak simetris** bila orientasi harus tunggal (Boothroyd et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penambahan simetri: (1) identifikasi komponen yang hanya sedikit tidak simetris (misalnya hanya berbeda 1 mm jarak lubang); (2) periksa apakah kedua ujung dapat dibuat identik tanpa merusak fungsi mekanis; (3) uji apakah modifikasi cetakan atau lubang kembar menambah waktu mesin berarti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pin engsel yang salah satu ujungnya diberi chamfer lebih besar membuat operator harus memperhatikan ujung mana yang masuk terlebih dahulu. Memberi chamfer identik di kedua ujung membuat α = 180° sehingga bisa dimasukkan dari sisi mana pun. Latihan: modifikasi desain pelat penghubung yang lubang bautnya sedikit bergeser 2 mm dari tengah agar menjadi simetris penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak diterapkan pada fitur kelistrikan terpolarisasi atau aliran katup searah yang wajib memiliki orientasi tunggal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.A. Berhubungan erat dengan Bab 8.C (kasus sebaliknya: asimetri tegas).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan perbedaan jarak lubang hanya 1 mm antara sisi kiri dan kanan yang memaksa operator membolak-balik komponen untuk mencocokkannya.</p>
  </details>
  <details>
  <summary><h3>C. Asimetri yang Jelas (Exaggerated Asymmetry) untuk Komponen Terarah</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi bahaya pemasangan terbalik pada komponen yang wajib memiliki satu orientasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbesar perbedaan visual maupun fisik pada komponen yang memang tidak boleh simetris agar salah orientasi langsung terlihat dan terasa.</p>
  <h4>Poin bahasan</h4><p>Asimetri tipis berbahaya vs asimetri tegas; fitur pembeda visual (garis/warna/tanda arah) dan pembeda fisik (offset pin/keyway).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip orientasi tegas: komponen yang secara visual tampak simetris padahal fungsionalnya searah adalah sumber cacat perakitan terbesar karena operator akan mudah memasangnya terbalik. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membuat asimetri tegas: (1) hilangkan kemiripan halus; (2) ubah salah satu sudut menjadi potong miring besar, tonjolan jari, atau geser posisi pin pengunci cukup jauh; (3) kombinasikan pembeda fisik dengan penanda arah cetak (panah timbul).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah saringan katup air tampak simetris dari luar namun arah aliran panahnya hanya satu. Dengan mempertegas salah satu ujungnya menjadi trapesium bersudut besar, salah orientasi menjadi mudah dicegah dalam sekejap. Latihan: rancang ulang fitur luar sebuah konektor 4-pin simetris agar mustahil tertukar posisi atas-bawah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain label simbol instruksi grafis keselamatan internasional (ISO 7010).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.A–8.B. Menjadi dasar langsung konsep poka-yoke bentuk pada Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menempelkan stiker panah kecil sebagai satu-satunya pencegah salah pasang pada komponen yang bisa masuk secara fisik dalam posisi terbalik.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Poka-Yoke Bentuk: Mencegah Salah Pasang secara Fisik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pencegahan kesalahan tingkat mekanis yang memblokir pemasangan keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang geometri antarmuka sedemikian rupa sehingga komponen hanya bisa duduk sempurna pada orientasi yang benar.</p>
  <h4>Poin bahasan</h4><p>Poka-yoke (error-proofing) geometris; pola lubang tak simetris (keyed hole pattern); tonjolan pengunci (blocking pin/rib); perbandingan pencegahan fisik vs peringatan visual.</p>
  <h4>Definisi &amp; notasi</h4><p>Hierarki kendali kesalahan: (1) desain fisik menolak kesalahan (terkuat); (2) sistem mendeteksi kesalahan saat dirakit; (3) peringatan tertulis/SOP (terlemah). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur poka-yoke bentuk: (1) bayangkan setiap kemungkinan salah pasang (terbalik 180°, miring, tertukar kiri-kanan); (2) rancang halangan fisik (seperti pin tambahan atau alur asimetris) yang bertabrakan hanya saat komponen diletakkan salah; (3) uji coba pada model cetak 3D atau mockup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada modul pemegang baterai atau papan sirkuit persegi, memindahkan satu dari empat lubang sudut sebesar 4 mm membuat papan sama sekali tidak dapat dibaut bila diputar 180°. Latihan: terapkan dua ide poka-yoke bentuk pada rakitan tutup tangki bahan bakar kecil atau filter udara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sensor deteksi otomatis optik/induktif pada jalur pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.C. Langsung berkontribusi pada penurunan risiko cacat di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pelatihan operator dan kalimat 'jangan dipasang terbalik' di lembar instruksi kerja padahal geometri fisik membolehkannya.</p>
  </details>
  <details>
  <summary><h3>E. Studi Latihan Membedakan Komponen Harus Simetris vs Harus Poka-Yoke</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan mengambil keputusan antara menyamakan bentuk atau membedakannya secara tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi satu daftar komponen mesin untuk menentukan strategi orientasi optimal bagi masing-masing item.</p>
  <h4>Poin bahasan</h4><p>Keputusan simetri vs asimetri; konsekuensi fungsi bila terbalik; perbandingan peningkatan kemudahan rakit.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan dua kolom: jika membalik posisi tetap aman dan berfungsi penuh menjadi buat simetris penuh; jika membalik posisi merusak fungsi atau membahayakan menjadi buat poka-yoke asimetri tegas. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) kumpulkan 6 komponen rakitan kecil; (2) tanyakan 'apa yang terjadi jika bagian ini dipasang terbalik 180°?'; (3) tetapkan status wajib simetri atau wajib poka-yoke; (4) sketsa perubahan kecil untuk menegaskan status tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Ring penjarak datar polos sebaiknya simetris penuh (α=180°, β=0°); sedangkan katup searah (check valve) wajib berfitur poka-yoke agar mustahil menghambat aliran ke arah sebaliknya. Latihan: klasifikasikan bushing lurus, gasket kepala pompa asimetris, klip kabel, dan penutup soket daya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis risiko keselamatan tingkat sistem (dibahas pada Buku 65 DfX Keamanan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.B–8.D. Mengakhiri aspek kualitatif orientasi sebelum masuk ke kuantifikasi DFA di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengubah semua komponen menjadi simetris secara seragam padahal beberapa di antaranya memiliki aliran, kutub, atau permukaan kontak searah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kuantifikasi DFA Tingkat Pengantar: Metode Boothroyd–Dewhurst</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca melalui perhitungan indeks efisiensi perakitan (DFA index/efficiency) secara terstruktur menggunakan rumus dasar Boothroyd–Dewhurst. Tujuannya memberi ukuran objektif untuk membandingkan desain awal dengan hasil perombakan.</p>
  <details>
  <summary><h3>A. Pengertian Indeks Efisiensi Perakitan (DFA Efficiency)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tolok ukur kuantitatif tunggal untuk menilai mutu desain rakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arti setiap variabel dalam rumus efisiensi perakitan manual Boothroyd–Dewhurst serta cara membacanya.</p>
  <h4>Poin bahasan</h4><p>N_min (jumlah komponen minimum teoretis); t_ma (total estimasi waktu perakitan manual, detik); waktu standar 3 detik per komponen ideal; efisiensi desain DFA (E_ma).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus dasar Boothroyd–Dewhurst (Boothroyd et al., 2011, Bab 3): E_ma = (3 × N_min) / t_ma × 100%, di mana 3 detik adalah asumsi waktu ideal minimum untuk mengambil, memosisikan, dan memasang satu komponen bebas hambatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan nilai E_ma: (1) pastikan N_min diperoleh dari uji tiga pertanyaan (Bab 5.B); (2) pastikan t_ma merupakan jumlah waktu penanganan + insersi seluruh komponen serta operasi tambahan (seperti pembalikan); (3) gunakan E_ma untuk membandingkan dua versi desain produk yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah produk memiliki N_min = 3 dan waktu perakitan total awal t_ma = 60 detik, maka E_ma = (3 × 3) / 60 × 100% = 15,0%. Jika setelah perombakan t_ma turun menjadi 30 detik (dengan N_min tetap 3), E_ma melonjak menjadi 30,0%. Latihan: hitung E_ma untuk produk dengan N_min = 4 dan t_ma = 48 detik.</p>
  <h4>Batas Cakupan</h4><p>Nilai 3 detik adalah konstanta pembanding standar Boothroyd–Dewhurst, bukan target wajib untuk produk berat atau berukuran besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.B. Menjadi dasar langsung analisis di Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan skor E_ma dari dua produk yang sama sekali berbeda fungsi dan ukuran (misalnya senter vs mesin mobil) secara mentah.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Lembar Kerja Evaluasi DFA (DFA Worksheet)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan format pencatatan rapi agar setiap komponen dan operasi dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun tabel evaluasi DFA yang memuat nama komponen, jumlah kembar, waktu penanganan, waktu insersi, total waktu, dan status N_min.</p>
  <h4>Poin bahasan</h4><p>Kolom lembar kerja: ID, nama komponen, jumlah (qty), kode/waktu penanganan (t_h), kode/waktu insersi (t_i), total waktu baris = qty × (t_h + t_i), dan kolom evaluasi N_min (0 atau 1 per fitur).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan total waktu rakitan: t_ma = Σ [qty_k × (t_h,k + t_i,k)] + Σ t_operasi_tambahan (seperti membalik unit, inspeksi khusus, atau penyesuaian posisi). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengisian lembar kerja: (1) bongkar produk (atau urutkan langkah dari CAD) satu per satu; (2) mulai dari base part di baris pertama; (3) isi qty dan waktu estimasi setiap komponen; (4) jumlahkan t_ma dan N_min di baris paling bawah; (5) hitung E_ma.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu braket sederhana terdiri atas pelat dasar (qty 1, t_h=1,95 s, t_i=1,50 s), penutup (qty 1, t_h=1,80 s, t_i=1,80 s), dan 2 sekrup (qty 2, t_h=1,80 s, t_i=4,50 s). Total t_ma = 3,45 + 3,60 + 2×6,30 = 19,65 detik. Latihan: tambahkan dua bushing karet (masing-masing t_h=2,00 s, t_i=2,50 s) dan hitung ulang t_ma.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan nilai estimasi tingkat pengantar yang disederhanakan; perangkat lunak komersial DFMA memiliki basis data kode mikro lebih luas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.A. Digunakan secara penuh pada studi kasus Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan jumlah komponen kembar (qty) dengan waktu satuan atau melupakan waktu operasi tambahan seperti pembalikan produk.</p>
  </details>
  <details>
  <summary><h3>C. Menilai Operasi Non-Komponen: Pembalikan, Penyetelan, dan Pengencangan Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Memastikan beban waktu tidak hanya dihitung dari komponen fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan aktivitas tambahan seperti membalik produk berat, mengoles perekat, atau menguji fungsi antara ke dalam t_ma.</p>
  <h4>Poin bahasan</h4><p>Operasi terpisah (separate operations): reorientasi rakitan, penambahan lem/pelumas, penyolderan, pemeriksaan visual berulang, dan penyesuaian celah (adjustment).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap operasi terpisah menambah waktu t_op ke t_ma tanpa menambah nilai N_min, sehingga secara langsung menurunkan efisiensi E_ma dan menjadikannya target perbaikan utama. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencatatan: (1) telusuri video atau langkah kerja perakitan; (2) tandai momen ketika operator tidak sedang memasukkan part baru melainkan memutar alat atau menunggu lem kering; (3) catat sebagai baris operasi terpisah di lembar kerja DFA.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perakitan motor kecil, membalik rangka untuk memasang penutup bawah menambah sekitar 4–6 detik waktu non-komponen. Mengubah arah baut agar bisa dipasang dari atas langsung menghapus beban waktu tersebut. Latihan: identifikasi tiga operasi non-komponen dalam proses merakit komputer meja atau rakitan lampu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis waktu kerja mendalam seperti MTM (Methods-Time Measurement) atau stopwatch studi pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.B. Menunjang penguatan argumen di Bab 6.E (perakitan satu arah).</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris operasi membalik rakitan atau mengoles lem dari lembar kerja sehingga hasil t_ma tampak terlalu optimistis.</p>
  </details>
  <details>
  <summary><h3>D. Menafsirkan Nilai DFA untuk Memandu Prioritas Perombakan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah angka efisiensi menjadi keputusan desain yang tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan komponen atau kelompok operasi mana yang memberi penghematan waktu terbesar bila diperbaiki.</p>
  <h4>Poin bahasan</h4><p>Analisis kontribusi waktu per baris (prinsip Pareto 80/20); mengurutkan baris dengan total waktu tertinggi; menargetkan eliminasi komponen dengan N_min = 0 terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi persentase baris = [t_baris / t_ma] × 100%. Komponen yang tidak wajib (N_min = 0) sekaligus berwaktu tinggi adalah prioritas perbaikan nomor satu. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan prioritas: (1) urutkan baris lembar kerja DFA dari total waktu terbesar ke terkecil; (2) tandai baris dengan N_min = 0; (3) ajukan ide konsolidasi, penggantian snap-fit, atau penghapusan pengencang pada tiga penyumbang waktu teratas; (4) hitung ulang estimasi E_ma sesudah perombakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada braket 12 komponen, kelompok empat sekrup menyumbang 31,20 detik dari total 65,05 detik (48,0% waktu rakit!). Mengurangi jumlah sekrup dari 4 menjadi 2 dan menghapus 4 ring memberikan lompatan efisiensi jauh lebih besar daripada memperhalus chamfer pelat dasar. Latihan: urutkan prioritas revisi pada data pompa di Bab 20.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pertimbangan kelayakan kekuatan mekanis maupun kepatuhan standar keselamatan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.B–9.C. Menjadi metode kerja utama pada Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu memperbaiki komponen penyumbang 2% waktu rakit sambil membiarkan kelompok pengencang penyumbang 50% waktu tak tersentuh.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Kuantifikasi DFA Tingkat Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Membangun sikap kritis agar angka indeks tidak diperlakukan sebagai kebenaran mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami asumsi di balik tabel waktu generik dan batas berlakunya terhadap produk ukuran sangat besar atau perakitan otomatis penuh.</p>
  <h4>Poin bahasan</h4><p>Asumsi produk meja kerja manual (ringan/sedang); ketergantungan pada konsistensi penilai; tidak memasukkan biaya perkakas mold secara langsung ke dalam angka E_ma.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks E_ma adalah alat pembanding desain (relatif), bukan pengukur tunggal profitabilitas produk. Peningkatan E_ma wajib diuji terhadap dampak biaya perkakas di Buku 68. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi kritis: (1) gunakan penilai dan asumsi tabel yang sama persis untuk membandingkan Desain A vs Desain B; (2) pisahkan klaim waktu perakitan dari klaim biaya cetak; (3) lakukan uji coba rakit prototipe fisik sederhana untuk memverifikasi apakah waktu aktual sejalan dengan tren estimasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan E_ma dari 20% menjadi 40% dengan menyatukan 3 bagian logam menjadi 1 die casting berongga rumit sangat mungkin menurunkan waktu rakit, tetapi untuk volume 500 unit/tahun biaya cetakannya belum tentu balik modal. Latihan: berikan dua kondisi saat skor E_ma lebih tinggi bukan berarti desain lebih murah secara total.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi dengan simulasi perakitan otomatis (robotik/high-speed feeder).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.A–9.D. Mengaitkan erat hasil DFA dengan Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim angka estimasi E_ma sebagai jaminan waktu siklus pabrik aktual tanpa memvalidasi di lini produksi atau bengkel prototipe.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Waktu Penanganan Manual dan Waktu Insersi sebagai Ukuran Kesulitan Rakitan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dua komponen waktu utama dalam lembar kerja DFA—waktu penanganan (handling time) dan waktu insersi (insertion time)—beserta penalti spesifik akibat ukuran, kelenturan, hambatan akses, serta jenis pengencangan.</p>
  <details>
  <summary><h3>A. Anatomi Waktu Penanganan Manual (t_h)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan elemen gerak tangan yang membentuk waktu penanganan satu komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan faktor utama yang menaikkan waktu penanganan: simetri, ukuran/tebal, kecenderungan kusut, dan kebutuhan alat bantu.</p>
  <h4>Poin bahasan</h4><p>Waktu ambil, orientasi, dan bawa ke titik rakit; satu tangan vs dua tangan; komponen bebas masalah vs komponen sulit dipegang/dipisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur konseptual Boothroyd–Dewhurst: t_h = waktu dasar (berdasarkan α + β) + penalti dimensi/ketebalan/kelenturan/kekusutan. Nilai tipikal satu tangan komponen mudah berkisar 1,5–2,3 detik (Boothroyd et al., 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi t_h: (1) tentukan apakah komponen diambil satu tangan tanpa alat, satu tangan dengan pinset, atau dua tangan; (2) periksa potensi kusut/menempel; (3) tentukan sudut simetri α + β; (4) catat faktor yang membuat t_h tinggi agar dapat dirancang ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Klip pegas terbuka kecil yang mudah kusut membutuhkan waktu pemisahan ekstra sehingga t_h dapat melonjak melebihi 3,0–4,0 detik dibandingkan balok plastik kokoh berujung simetris (sekitar 1,5–1,8 detik). Latihan: bandingkan estimasi kualitatif t_h antara mur M6 polos, mur M2 sangat kecil, dan kabel fleksibel panjang.</p>
  <h4>Batas Cakupan</h4><p>Angka yang disajikan adalah nilai referensi pengantar ilustratif berdasarkan pola tabel Boothroyd–Dewhurst, bukan pengganti lisensi tabel lengkap komersial.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.A dan Bab 9.B. Berpasangan dengan waktu insersi di Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka t_h = 1,5 detik seragam untuk semua part meski terdapat gasket karet lemas dan pegas kusut di dalam daftar komponen.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi Waktu Insersi Manual (t_i)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tahapan saat komponen masuk, diluruskan, ditahan, dan diamankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan beban waktu antara insersi langsung lepas, insersi dengan penahanan (holding down), snap-fit, dan pengencangan ulir.</p>
  <h4>Poin bahasan</h4><p>Insersi bebas (drop-in); insersi yang memerlukan penahanan agar tidak bergeser sebelum terkunci; pengencangan mekanis (sekrup/keling/snap-fit); hambatan akses dan visibilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur tipikal ilustratif: letak bebas lurus t_i ≈ 1,5 detik; snap-fit lurus ≈ 1,5–2,5 detik; insersi dengan penahanan/akses terhalang naik ke ≈ 3,0–4,5 detik; pemasangan dan pengencangan sekrup manual/bertenaga dapat mencapai ≈ 4,5–6,0+ detik per buah. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi t_i: (1) periksa apakah komponen langsung stabil di tempatnya tanpa perlu dipegangi tangan kedua; (2) catat apakah obeng atau kunci harus menjangkau celah sempit; (3) nilai apakah proses penguncian dapat dialihkan ke kait snap-fit atau pasak tekan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti empat sekrup M5 (masing-masing t_i ≈ 6,0 s, total 24 s hanya untuk mengencangkan) dengan dua sekrup self-tapping dan tab selip memangkas drastis waktu pengencangan di meja rakit. Latihan: klasifikasikan lima langkah pemasangan penutup kipas angin berdasarkan kategori insersi ringan vs berat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman robot perakitan atau kontrol torsi otomatis servo.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6.C–6.D dan Bab 10.A. Dipakai langsung pada Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu 'memegang sambil mengencangkan' (holding down) pada komponen yang belum memiliki fitur self-locating.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Penalti Ukuran Mikro, Berat Berlebih, dan Akses Terhalang</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi tiga pemicu ekstrem yang merusak kecepatan perakitan manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui batas praktis yang mendorong kebutuhan alat bantu (pinset, obeng magnet, pengangkat mekanis) beserta dampaknya pada desain.</p>
  <h4>Poin bahasan</h4><p>Penalti mikro (komponen sulit dijepit ujung jari); penalti massa/dimensi besar (butuh dua tangan atau alat angkat); penalti terhalang (penglihatan/tangan tidak sampai langsung).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perpindahan dari satu tangan bebas menuju dua tangan atau alat bantu pinset menambah beban waktu dan meningkatkan peluang jatuhnya komponen (dropped part). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: (1) perbesar fitur pegang pada komponen kecil; (2) untuk unit berat, rancang pegangan terintegrasi dan permukaan luncur; (3) buka jendela akses lurus untuk perkakas pengencang.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut berukuran sangat kecil M1,6 pada perangkat konsumen sering memaksa operator memakai pinset dan obeng bermagnet. Meningkatkan desain ke M2,5 atau memakai snap-fit plastik meningkatkan kecepatan kerja secara nyata. Latihan: identifikasi potensi penalti dimensi atau akses pada perakitan panel aki kendaraan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar batas angkat beban K3 secara rinci (diserahkan ke referensi ergonomi/K3).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10.A–10.B. Menguatkan alasan perubahan desain pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan obeng kecil di tangan operator selalu mampu menahan sekrup miring tanpa jatuh di dalam rongga mesin.</p>
  </details>
  <details>
  <summary><h3>D. Peran Penyelarasan Otomatis dan Penahan Mandiri dalam Menekan t_i</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara konkret memangkas t_i tanpa mengganti metode penguncian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kombinasi chamfer, bahu pemandu, dan kantong penahan (nest) agar komponen masuk sendiri dan tidak jatuh.</p>
  <h4>Poin bahasan</h4><p>Pemangkasan penalti 'tidak mudah sejajar' (difficult to align); pemangkasan penalti 'harus ditahan' (not held down); kontribusi terhadap kelelahan operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip pengurangan t_i: setiap fitur chamfer dan penahan posisi langsung mengonversi dua variabel buruk di matriks waktu insersi menjadi insersi lurus sederhana. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) tandai semua komponen yang memerlukan kedua tangan untuk menahan dan membaut bersamaan; (2) tambahkan bibir penyangga sementara (resting ledge) atau klip snap kecil agar komponen duduk sendiri; (3) pastikan kedua tangan bebas saat tahap penguncian.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila tutup belakang panel listrik diberi bibir penahan di sisi bawah, operator tidak perlu menahan beban panel dengan lengan kiri sambil memutar sekrup dengan tangan kanan. Latihan: rancang satu fitur penahan sementara untuk memasang braket sensor di dinding vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas otomatisasi feeder pneumatic atau fixture vakum pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.D dan Bab 10.B. Sangat relevan untuk perakitan produk besar maupun kecil.</p>
  <h4>Kesalahan umum</h4><p>Merancang permukaan sambungan datar polos sehingga setiap komponen bergeser jatuh sesaat tangan operator melepas pegangan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Evaluasi Sensitivitas Waktu pada Satu Rakitan Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan memperkirakan dampak perubahan satu fitur terhadap total waktu rakit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan simulasi 'bagaimana-jika' (what-if) pada lembar kerja DFA sederhana untuk melihat komponen mana yang paling sensitif.</p>
  <h4>Poin bahasan</h4><p>Analisis sensitivitas sederhana; perbandingan skenario sebelum vs sesudah satu perbaikan tunggal; pelacakan dampak pada E_ma.</p>
  <h4>Definisi &amp; notasi</h4><p>Δt_ma = t_ma,awal - t_ma,revisi; % penghematan = (Δt_ma / t_ma,awal) × 100%. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur latihan: (1) pilih data awal braket 12 komponen (t_ma = 65,05 s); (2) uji skenario A: hanya menghilangkan 4 ring pegas (hemat 4 × 4,65 s = 18,60 s); (3) uji skenario B: hanya mengganti 4 sekrup menjadi self-tapping (hemat 4 × 1,50 s = 6,00 s); (4) bandingkan mana perubahan yang paling besar dampaknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus 4 ring pegas terpisah menghemat 18,60 detik (28,6% dari 65,05 detik), tiga kali lebih besar dibandingkan hanya memperpendek waktu putar ulir sekrup dari 6,0 s menjadi 4,5 s. Latihan: hitung dampak terhadap t_ma bila waktu penanganan satu pelat dasar turun dari 1,95 s ke 1,50 s.</p>
  <h4>Batas Cakupan</h4><p>Angka didasarkan pada skenario ilustratif braket pada Bab 19; validasi waktu nyata tetap harus dilakukan pada prototipe fisik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.B dan Bab 10.A–10.B. Menyiapkan pembaca menuju bagian DFM khusus proses di Bab 11–13.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua perbaikan kecil memiliki efek penghematan setara tanpa memeriksa frekuensi jumlah komponen (qty) yang terdampak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Prinsip Desain Ramah Cetakan: Sudut Lepas (Draft), Ketebalan Dinding, dan Undercut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan geometris utama untuk komponen hasil molding injeksi dan pengecoran (khususnya die casting). Pembahasan berfokus pada kemampuan lepas dari cetakan serta pencegahan cacat susut dan keretakan, tanpa memasuki perancangan saluran pendingin mold.</p>
  <details>
  <summary><h3>A. Sudut Lepas Cetakan (Draft Angle) dan Offset Geometri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi sudut kemiringan dinding untuk pelepasan benda dari cetakan tanpa goresan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran horizontal dinding akibat draft angle dan menetapkan sudut minimum untuk permukaan halus maupun bertekstur.</p>
  <h4>Poin bahasan</h4><p>Draft angle (θ); arah bukaan cetakan (line of draw); goresan pelepasan (drag marks); penambahan sudut untuk permukaan bertekstur.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus pergeseran horizontal sisi akibat draft: Δx = h · tan(θ), dengan h tinggi dinding (mm) dan θ sudut lepas (derajat). Panduan umum Bralla (1999): permukaan polos 0,5°–1,5°; permukaan bertekstur memerlukan tambahan sekitar 1° per kedalaman tekstur tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan draft: (1) tentukan garis pemisah cetakan (parting line) dan arah bukaan inti/rongga; (2) periksa seluruh dinding vertikal yang sejajar arah bukaan; (3) hitung Δx pada dinding tinggi agar celah rakitan tidak terganggu; (4) terapkan draft ke arah yang mempertahankan ketebalan dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil hitung Python untuk Δx = h · tan(θ): pada dinding h = 25 mm dengan θ = 1,5°, Δx = 0,655 mm; pada h = 40 mm dengan θ = 2,0°, Δx = 1,397 mm; pada h = 50 mm dengan θ = 3,0°, Δx = 2,620 mm; dan pada h = 60 mm dengan θ = 1,0°, Δx = 1,047 mm. Latihan: pastikan apakah rongga selebar 20 mm di puncak masih cukup untuk memuat PCB selebar 18 mm di dasar bila h = 40 mm dan θ = 2,0° di kedua sisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan gaya ejeksi pin maupun desain mekanisme pelontar cetakan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.C dan Bab 3.E. Diperluas ke ketebalan dinding pada Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Membuat dinding vertikal 0° murni pada wadah dalam dengan alasan estetika sehingga produk terjepit di inti cetakan dan retak saat dilontarkan.</p>
  </details>
  <details>
  <summary><h3>B. Ketebalan Dinding Seragam dan Pengurangan Risiko Cacat Susut</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak perbedaan ketebalan dinding terhadap pendinginan, kelengkungan (warpage), dan void.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang transisi ketebalan dinding yang bertahap serta membuang bagian massa berlebih (coring out).</p>
  <h4>Poin bahasan</h4><p>Uniform wall thickness; sink mark (cekungan susut permukaan); void (rongga vakum internal); transisi bertahap (tapered transition); coring out.</p>
  <h4>Definisi &amp; notasi</h4><p>Pedoman proporsi molding dan die casting: perubahan ketebalan antar-zona bersebelahan dianjurkan landai (misalnya transisi miring rasio 3:1) serta ketebalan dinding seragam guna menyamakan laju pendinginan (Bralla, 1999).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi dinding: (1) periksa penampang lintang 3D (analisis tebal dinding CAD); (2) tandai area yang terlalu tebal di titik pertemuan; (3) lakukan coring out pada blok padat dan ganti dengan struktur cangkang berusuk; (4) haluskan pertemuan sudut dengan fillet.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kenop pemutar plastik berbentuk silinder pejal berdiameter 25 mm diubah menjadi dinding cangkang 2,5 mm dengan empat rusuk radial dalam tebal 1,5 mm. Waktu pendinginan memendek dan permukaan luar bebas cekungan susut. Latihan: identifikasi bagian padat pada tuas plastik yang perlu di-coring out.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi termal aliran lelehan polimer maupun analisis metalurgi solidifikasi baja.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.A. Terkait langsung dengan desain rusuk dan bos di Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menebalkan satu sudut komponen secara mendadak hanya untuk tempat ulir sehingga area itu membeku paling akhir dan melengkungkan seluruh bidang datar.</p>
  </details>
  <details>
  <summary><h3>C. Desain Rusuk Penguat (Ribs) dan Bos Baut (Bosses) yang Benar</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara mendapatkan kekakuan tinggi dan titik tumpu baut tanpa mempertebal dinding utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ketebalan, tinggi, jarak antar-rusuk, serta sudut lepas pada fitur rib dan boss.</p>
  <h4>Poin bahasan</h4><p>Rusuk penguat (rib); rasio tebal rib terhadap dinding utama (t_r / t_w); tinggi rib maksimum terhadap tebal dinding; gusset penyangga bos; penghindaran bos menempel langsung di dinding luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan proporsi praktis (Bralla, 1999): t_r sekitar 0,5–0,6 × t_w; tinggi rusuk dijaga sekitar kurang dari atau sama dengan 3 × t_w; fillet pangkal kecil (sekitar 0,25–0,5 × t_w) agar tidak menambah massa berlebih di persimpangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan: (1) tetapkan tebal dinding nominal t_w; (2) hitung lebar dasar rib sebesar 0,5–0,6 × t_w; (3) tambahkan sudut lepas minimal 0,5°–1° pada kedua sisi rib; (4) untuk bos baut di dekat dinding luar, hubungkan dengan rusuk gusset alih-alih menyatukan dindingnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rumah kontroler ABS memiliki dinding nominal t_w = 2,4 mm, ketebalan pangkal rusuk yang disarankan adalah 1,2–1,4 mm dengan tinggi maksimum sekitar 7,2 mm. Bila butuh kekakuan lebih, gunakan dua rusuk sejajar berjarak minimal 2–3 kali tebal dinding daripada satu rusuk tebal. Latihan: tentukan ukuran aman rusuk dan fillet pangkal untuk dinding tebal 3,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi tegangan lentur elemen hingga untuk beban kejut ekstrem.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.B. Berhubungan dengan penempatan sekrup pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Merancang rusuk setebal dinding utama (rasio 1:1) yang meninggalkan garis cekung memanjang di permukaan tampak luar.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Geometris Mengatasi Undercut tanpa Penggeser (Slider)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah fitur pengunci samping menjadi bukaan lurus yang jauh lebih murah dicetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan jendela tembus (shut-off/pass-through) atau pembagian garis pemisah cetakan bertingkat (stepped parting line) untuk menghindari mekanisme samping.</p>
  <h4>Poin bahasan</h4><p>Undercut eksternal dan internal; shut-off hole (lubang tembus di bawah kait); telescoping shut-off; pembelahan geometri pada garis pemisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep shut-off: dua belahan cetakan (inti dan rongga) bertemu langsung melalui lubang jendela kecil untuk membentuk langit-langit kait tanpa perlu slider samping. (Rujukan: Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eliminasi undercut: (1) periksa model 3D searah bukaan cetakan; (2) soroti area bayangan tertutup (undercut); (3) tambahkan lubang kecil di dasar tepat di bawah kait atau lubang samping yang terbuka ke tepi parting line; (4) konfirmasi apakah lubang tambahan mengganggu perlindungan debu/air (IP rating).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rumah sensor non-tahan air, kait snap-fit di dalam kotak dapat dicetak oleh mold dua bagian biasa dengan membuat celah persegi kecil tepat di bawah ujung kait agar ujung inti cetakan menjulang masuk. Latihan: usulkan modifikasi bukaan cetakan untuk sebuah lubang pengait di dinding wadah plastik.</p>
  <h4>Batas Cakupan</h4><p>Untuk produk kedap air tinggi (IP67 ke atas) yang melarang lubang tembus di dinding, slider atau inti geser tetap diperlukan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.C dan Bab 11.A. Menjadi jembatan ke optimasi biaya perkakas Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan lubang jendela shut-off pada produk yang secara eksplisit mensyaratkan selubung kedap cairan tanpa memeriksa kebutuhan segel.</p>
  </details>
  <details>
  <summary><h3>E. Penempatan Garis Pemisah Cetakan (Parting Line) dan Radius Transisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pengaruh garis temu cetakan terhadap penampilan, flash, dan keamanan sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih posisi parting line paling sederhana dan datar serta menerapkan radius sudut yang mengurangi konsentrasi tegangan.</p>
  <h4>Poin bahasan</h4><p>Parting line (garis pemisah); flash (sirip tipis plastik/logam di garis temu); step parting line; radius sudut dalam dan luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip estetika &amp; perkakas: parting line paling ekonomis adalah satu bidang datar tunggal; menempatkannya pada tepi tajam bawah atau alur estetis membantu menyamarkan garis temu dan flash minor. (Rujukan: Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan: (1) cari kontur terlebar benda searah bukaan cetakan; (2) periksa apakah satu bidang datar bisa memisahkan seluruh fitur eksternal; (3) hindari menyilangan parting line di permukaan pegang jari atau bidang segel halus; (4) beri radius pada seluruh sudut tajam transisi aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Meletakkan parting line di alur keliling pegangan obeng atau di tepi paling bawah penutup meja membuat sedikit bekas cetakan tidak mengganggu genggaman pengguna maupun tampilan depan. Latihan: tentukan posisi parting line terbaik untuk sebuah mouse komputer sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tata cara pembuatan permukaan parting surface pada software CAD/CAM cetakan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.A–11.D. Menutup bab desain ramah cetakan sebelum masuk ke permesinan (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Meletakkan garis pemisah cetakan melintas tepat di atas bidang kontak segel cincin-O sehingga flash tipis memicu kebocoran fluida.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Prinsip Desain Ramah Bubut dan Frais: Akses Pahat, Radius Dalam, dan Setelan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyesuaian desain komponen logam agar efisien dikerjakan di mesin bubut dan frais standar. Fokusnya adalah geometri ramah pahat, ukuran fitur standar, dan pengurangan jumlah setelan, bukan pemrograman jalur pahat CNC.</p>
  <details>
  <summary><h3>A. Radius Sudut Dalam Kantong (Pocket) dan Kesesuaian dengan Pahat Frais</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan geometri pahat silindris berputar saat memotong sudut kantong dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jari-jari sudut dalam kantong lebih besar dari jari-jari pahat frais standar agar tidak terjadi getaran (chatter) dan waktu pemotongan lambat.</p>
  <h4>Poin bahasan</h4><p>End mill silindris; rasio panjang-terhadap-diameter pahat (L/D); sudut pelepasan tulang anjing (dog-bone relief) bila komponen kotak tajam harus masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Pedoman praktis permesinan (Bralla, 1999): jari-jari sudut dalam disarankan sedikit lebih besar daripada jari-jari pahat standar (misalnya R_sudut lebih dari atau sama dengan 1,1–1,3 × R_pahat), dan kedalaman kantong idealnya dijaga kurang dari atau sama dengan 3–4 × diameter pahat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kantong: (1) identifikasi semua sudut dalam tegak lurus lantai kantong; (2) periksa kedalaman kantong h dan pilih diameter pahat minimum yang kaku (D lebih dari atau sama dengan h / 4); (3) berikan radius sudut minimal sedikit lebih besar dari D/2; (4) jika blok kotak bersudut tajam wajib masuk, gunakan relief sudut dog-bone.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kantong aluminium sedalam 24 mm, diameter pahat yang stabil minimal sekitar 6 mm (D/h = 1/4), sehingga sudut dalam sebaiknya minimal R3,5–R4,0 mm agar pahat tidak berhenti tajam dan bergetar di pojok. Latihan: tentukan radius sudut dalam minimum untuk kantong sedalam 40 mm dengan pahat frais standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan geometri mata potong karbida maupun strategi jalur potong adaptif (trochoidal milling).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.B. Melanjutkan pembahasan akses fitur di Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kantong sedalam 50 mm dengan sudut dalam R1,0 mm yang memaksa penggunaan pahat mikro super panjang yang mudah patah.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Dinding Tipis Getar dan Lubang Terlalu Dalam</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi risiko lendutan komponen dan penyimpangan sumbu lubang akibat gaya potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga ketebalan minimum dinding permesinan dan membatasi rasio kedalaman-terhadap-diameter lubang bor.</p>
  <h4>Poin bahasan</h4><p>Lendutan dinding tipis (deflection/chatter); rasio kedalaman lubang terhadap diameter (L/D); lubang buntu (blind hole) vs lubang tembus (through hole); dasar bor kerucut 118°.</p>
  <h4>Definisi &amp; notasi</h4><p>Pedoman umum: lubang bor standar nyaman pada L/D kurang dari atau sama dengan 3–4; di atas itu risiko serpihan tersumbat dan bor patah meningkat drastis; dinding logam hasil frais idealnya lebih dari atau sama dengan 1,0–1,5 mm untuk aluminium dan lebih dari atau sama dengan 0,8 mm untuk baja agar tidak melengkung (Bralla, 1999).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah revisi: (1) periksa semua lubang buntu dalam dan ubah menjadi lubang bertingkat (counterbore) bila memungkinkan; (2) sesuaikan dasar lubang buntu dengan sudut ujung bor standar 118° (atau 135°), bukan dasar datar mutlak; (3) perkuat dinding tipis dengan rusuk penumpu sementara atau tebal minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lubang berdiameter 4 mm sedalam 28 mm (L/D = 7) berisiko bengkok dan memakan waktu bor ketuk (peck drilling) lama. Memperbesar diameter saluran non-kritis menjadi 6 mm menurunkan rasio L/D menjadi 4,7 sehingga jauh lebih aman. Latihan: revisi gambar blok berlubang buntu datar agar cocok dengan mata bor twist standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengeboran lubang dalam khusus (gun drilling).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12.A. Berhubungan dengan pembuatan ulir pada Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Menggambar lubang buntu berujung datar 180° padahal mata bor standar berujung kerucut 118°, sehingga memaksa tambahan operasi end mill.</p>
  </details>
  <details>
  <summary><h3>C. Desain Fitur Berulir dan Relief Ujung Ulir</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tap ulir dan pahat bubut dapat bekerja aman hingga akhir panjang ulir fungsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kedalaman ulir efektif, lubang pra-bor lebih dalam dari panjang ulir, dan alur pembebas (thread relief) pada poros bubut.</p>
  <h4>Poin bahasan</h4><p>Blind tapped hole (lubang ulir buntu); alur relief/undercut ujung ulir; jarak aman kepala baut dari dinding; panjang efektif ulir baja vs aluminium.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis panjang ulir: untuk sambungan baut umum pada baja, panjang ulir efektif sekitar 1–1,5 × diameter nominal (D); pada aluminium lunak sekitar 1,5–2 × D; lubang bor pra-tap harus lebih dalam dari panjang ulir penuh agar tap tidak menabrak dasar. (Rujukan: Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain ulir: (1) gunakan ukuran metrik standar (M4, M5, M6, M8); (2) pastikan ruang bebas untuk ujung tap tirus di lubang buntu; (3) pada poros berstep bubut, tambahkan alur relief tipis sebelum bahu vertikal agar mur atau komponen lain dapat duduk rapat tanpa bertumpu di radius pahat.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut M6 yang dipasang ke blok aluminium cukup memakai panjang ulir efektif 9–12 mm (1,5–2 × D) dengan kedalaman lubang pra-bor minimal 15–16 mm. Menuntut ulir penuh 30 mm pada M6 sangat berisiko mematahkan mata tap. Latihan: tentukan kedalaman bor pra-tap dan panjang ulir aman untuk baut M8 pada pelat baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan geser jalur ulir maupun pemilihan kelas toleransi ulir khusus dirgantara.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.E dan Bab 12.B. Terhubung ke Bab 15 mengenai rasionalisasi pengencang.</p>
  <h4>Kesalahan umum</h4><p>Menentukan panjang ulir 5 kali diameter baut di lubang buntu tanpa ada alasan beban struktural, sehingga menaikkan risiko tap patah di dalam benda kerja.</p>
  </details>
  <details>
  <summary><h3>D. Minimasi Jumlah Setelan dan Pencekaman pada Permesinan</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi risiko ketidaklurusan antar-fitur dan waktu henti ganti sisi pencekaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang permukaan datar paralel untuk rahang ragum serta mengonsolidasikan fitur ke sesedikit mungkin arah sumbu pahat.</p>
  <h4>Poin bahasan</h4><p>Orientasi 3-sumbu (top/bottom); ragum paralel; bidang datum konsisten; lubang pasak pada komponen rumit untuk orientasi ulang akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip 2-setelan: bagian prismatik yang dirancang agar seluruh fitur pentingnya dapat diakses hanya dari atas dan bawah jauh lebih murah dan akurat daripada bagian yang membutuhkan akses dari enam sisi. (Rujukan: Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyederhanaan setelan: (1) kelompokkan fitur ke bidang atas, bawah, dan samping; (2) periksa apakah lubang samping yang hanya satu buah bisa dipindah ke atas atau diganti dudukan luar; (3) sisakan dua permukaan luar paralel untuk pencekaman ragum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat dudukan motor aluminium, memindahkan dua lubang pengikat kabel dari sisi miring 30° ke sisi datar atas menurunkan jumlah setelan frais dari tiga menjadi satu setelan atas saja. Latihan: identifikasi fitur mana yang paling mahal akibat menambah setelan pada sketsa blok penyangga poros.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman mesin CNC 5-sumbu simultan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.B. Mendukung efisiensi biaya relatif pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Merancang komponen luar serba melengkung organik tanpa satu pun sisi datar yang bisa dijepit aman oleh ragum mesin standar.</p>
  </details>
  <details>
  <summary><h3>E. Desain Ramah Bubut: Bahu Poros, Chamfer, dan Kestabilan Benda Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan bentuk komponen silindris agar mudah dijepit chuck dan dikerjakan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan ukuran batang standar, mengurangi rasio panjang-diameter yang melentur, serta menambahkan chamfer ujung yang bersih.</p>
  <h4>Poin bahasan</h4><p>Chuck jaws grip; rasio panjang bebas terhadap diameter (L/D pada bubut); penggunaan ukuran stok batang standar sebagai diameter luar terbesar; alur relief gerinda.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis stok standar: jika diameter luar terbesar sebuah bushing sama persis dengan ukuran stok batang bundar standar (misalnya Ø25 mm atau Ø30 mm) tanpa menuntut toleransi halus, operator dapat melewati langkah pembubutan permukaan luar penuh. (Rujukan: Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain poros: (1) tetapkan diameter terbesar sesuai stok standar yang tersedia; (2) hindari membuat poros panjang dan kurus tanpa penyangga senter (tailstock); (3) berikan chamfer 45° di setiap tepi masuk dan alur pembebas pada bahu pertemuan gerinda.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros transmisi berdiameter utama 28 mm dengan bahu 30 mm dapat langsung dibuat dari batang baja Ø30 mm standar tanpa membuang banyak serpihan seperti bila dirancang dengan bahu Ø31,5 mm. Latihan: periksa sebuah sketsa pin berstep dan ubah dimensinya agar selaras dengan ukuran stok batang standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembubutan presisi sub-mikron maupun penyeimbangan dinamis kecepatan sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.B dan Bab 12.D. Mengakhiri bab permesinan sebelum beralih ke lembaran logam (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan diameter bahu non-kritis 31,2 mm sehingga bengkel wajib membeli batang Ø35 mm dan membubut buang hampir 4 mm keliling.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Prinsip Desain Ramah Lembaran Logam dan Pengelasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aturan desain komponen berbasis potong-tekuk pelat tipis serta dasar penggabungan las untuk rangka dan selubung mesin. Tujuannya mencegah cacat robek tekuk, distorsi lubang, serta kesulitan akses elektroda las.</p>
  <details>
  <summary><h3>A. Radius Tekuk Minimum dan Orientasi Terhadap Arah Serat Pelat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah retak halus di sisi luar tekukan saat pelat dibentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jari-jari tekuk dalam minimum yang selaras dengan ketebalan serta keuletan material, serta menaruh garis tekuk melintang terhadap arah serat canai.</p>
  <h4>Poin bahasan</h4><p>Radius tekuk dalam (R_in); arah serat canai (grain/rolling direction); springback (kembali lentur elastis setelah penekan diangkat).</p>
  <h4>Definisi &amp; notasi</h4><p>Pedoman dasar Bralla (1999): untuk baja lunak ulet dan aluminium 5052, R_in umumnya minimal sama dengan ketebalan pelat (1 × t) hingga 1,5 × t; baja berkekuatan tinggi atau paduan aluminium lebih getas memerlukan radius lebih besar agar sisi luar tidak retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain tekuk: (1) pastikan semua garis tekuk dalam satu komponen memakai radius yang sama bila mungkin agar tidak perlu ganti pisau V-die; (2) tempatkan garis tekuk tegak lurus (atau minimal miring) terhadap arah serat bahan; (3) perhitungkan sudut springback di perkakas produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat aluminium 5052 setebal 2,0 mm aman ditekuk 90° dengan radius dalam 2,0 mm (1 × t) melintang serat. Meminta radius dalam 0,2 mm tajam justru memicu retak rambut sepanjang lipatan. Latihan: tentukan apakah dua garis tekuk berbeda radius pada satu braket bisa disamakan ke 1 × t.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi elemen hingga peregangan logam (forming simulation) untuk deep drawing kompleks.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.D. Melanjutkan pembahasan jarak lubang ke tekukan di Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Menggambar tekukan sudut tajam 0 mm pada komponen pelat CAD tanpa mengaktifkan fungsi sheet metal bend radius.</p>
  </details>
  <details>
  <summary><h3>B. Jarak Aman Lubang, Slot, dan Tepi terhadap Garis Tekukan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah deformasi lubang menjadi oval akibat tarikan plastis zona tekuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jarak minimum tepi lubang dari garis tekuk serta menyediakan bend relief (takik pelepas) di ujung tekukan parsial.</p>
  <h4>Poin bahasan</h4><p>Deformasi lubang dekat tekukan; jarak aman lubang ke garis tekuk; takik pelepas tekuk (bend relief) untuk mencegah robek di ujung flens.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis jarak lubang (Bralla, 1999): jarak minimum tepi lubang terdekat ke garis tekuk dalam umumnya lebih dari atau sama dengan 2 × t + R_in (atau minimal 2,5–3 × t pada kasus umum); lebar takik relief minimal sama dengan ketebalan pelat t dan sedalam t + R_in.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: (1) ukur jarak terdekat setiap tepi lubang dan slot ke garis tekuk dalam; (2) jika terlalu dekat, geser lubang menjauh atau ubah bentuk menjadi slot pemanjang bila fungsi mengizinkan; (3) tambahkan takik relief di tiap flens parsial yang tidak selebar tepi utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pelat baja t = 2,0 mm dengan R_in = 2,0 mm, tepi lubang baut sebaiknya berjarak minimal 2 × 2,0 + 2,0 = 6,0 mm dari garis tekuk. Jika berjarak hanya 2 mm, lubang akan tertarik memanjang saat ditekan V-die. Latihan: periksa sebuah sketsa braket huruf L dan tandai lubang yang rawan melengkung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan kekuatan tarik/geser sisa akibat pengurangan luas penampang lubang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13.A. Berhubungan dengan dimensi minimum flens di Bab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan lubang baut tepat di dekat batas tekukan dan lupa memeriksa hasil bentangan datar sebelum memotong pelat laser.</p>
  </details>
  <details>
  <summary><h3>C. Tinggi Flens Minimum, Nesting Bentangan Datar, dan Penyeragaman Tekuk</h3></summary>
  <p><strong>Catatan:</strong> Menjamin benda kerja tetap aman bertumpu pada bahu V-die mesin tekuk dan memaksimalkan efisiensi lembaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tinggi bibir tekukan (flens) cukup panjang untuk ditumpu die serta merancang profil luar agar bersarang rapat.</p>
  <h4>Poin bahasan</h4><p>Minimum flange length; nesting (tata letak potong rapat di lembaran besar); urutan tekuk bebas tabrakan (bend sequence collision).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip nesting dan flens: panjang flens minimum harus melampaui setengah lebar bukaan V-die agar pelat tidak melesat jatuh masuk ke celah die saat ditekan; umumnya di atas 4 × t + R_in untuk bukaan die standar. (Rujukan: Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) cek tinggi setiap flens pendek agar tidak di bawah batas minimum die; (2) rentangkan bentangan datar 2D dan tata salinannya berdampingan untuk memeriksa sisa potongan; (3) simulasikan urutan tekuk dari tengah ke tepi agar tidak bertabrakan dengan ram mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyederhanakan bentuk braket trapesium bersayap lebar menjadi persegi panjang kompak meningkatkan jumlah potongan per lembar pelat standar 1.220 × 2.440 mm sekaligus menekan limbah scrap. Latihan: identifikasi potensi benturan ram mesin press brake pada kotak tertutup empat sisi yang terlalu tinggi dan sempit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma optimasi nesting perangkat lunak laser cutting.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13.B. Menyiapkan konsep sambungan pelat ke las pada Bab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Merancang bibir penekuk sangat sempit (misalnya 3 mm pada pelat tebal 2 mm) sehingga pelat tidak bisa ditekuk dengan alat tekan standar.</p>
  </details>
  <details>
  <summary><h3>D. Desain Sambungan Las yang Mudah Diakses dan Meminimalkan Distorsi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penempatan kampuh las agar tukang las atau robot memiliki ruang gerak lurus dan panas merata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sambungan las tumpul/sudut yang cukup kuat tanpa menumpuk pengelasan berlebihan (over-welding).</p>
  <h4>Poin bahasan</h4><p>Las sudut (fillet weld) vs las tumpul (butt weld); las terputus-putus (intermittent/stitch weld); akses nosel/elektroda; distorsi termal akibat panas berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip las efisien: menggunakan las terputus-putus (stitch weld) di tempat yang tidak menuntut kedap cairan atau beban fatik tinggi mampu menekan masukan panas, distorsi, dan waktu pengelasan secara signifikan. (Rujukan: Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi las: (1) pastikan setiap garis las memiliki garis pandang dan akses ruang nosel; (2) hindari menaruh beberapa garis las berpotongan pada satu titik sudut sempit; (3) pertimbangkan mengganti dua pelat yang dilas siku dengan satu pelat yang ditekuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah dua pelat siku yang dilas sepanjang 200 mm menjadi satu pelat yang ditekuk 90° langsung menghapus seluruh persiapan tepi, las, gerinda bekas las, dan risiko pelat melengkung. Latihan: identifikasi dua sambungan las pada rangka meja sederhana yang dapat diganti tekukan lembaran logam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan kekuatan fatik las sesuai kode AWS D1.1 atau perancangan WPS (Welding Procedure Specification).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13.A–13.C. Terhubung langsung dengan prinsip pengurangan part di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mewajibkan las penuh keliling (all-around weld) pada braket beban ringan yang sebenarnya cukup ditahan tiga titik las pendek.</p>
  </details>
  <details>
  <summary><h3>E. Menggabungkan Fitur Potong Laser, Tab-Slot, dan Las Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan akurasi potong laser untuk menghapus kebutuhan fixture las yang mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pasangan lidah (tab) dan celah (slot) pada rangka pelat agar potongan langsung mengunci sendiri pada sudut 90° sebelum dilas.</p>
  <h4>Poin bahasan</h4><p>Self-jigging / tab-and-slot welding; akurasi potong laser CNC; pengurangan waktu penjepitan dan pengukuran sudut siku.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip self-jigging: dengan memanfaatkan fitur tab-and-slot pada rangka pelat, komponen langsung membentuk rangka kokoh dan siku secara mandiri sehingga operator cukup melakukan tack weld tanpa ragum pengukur sudut rumit. (Rujukan: Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perancangan: (1) tambahkan lidah pendek sepanjang 10–15 mm pada sisi pertemuan pelat; (2) buat slot pasangan dengan kelonggaran tipis (sekitar 0,1–0,2 mm sesuai proses potong) pada pelat induk; (3) selaraskan panjang lidah sedikit di bawah tebal pelat jika tidak ingin menonjol keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka dudukan mesin potong laser dengan 4 pelat ber-tab-dan-slot dapat dirangkai seperti puzzle oleh satu teknisi dalam beberapa menit sebelum dilas titik, tanpa membuat meja fixture baja mahal. Latihan: rancang sambungan sudut dua pelat 3 mm menggunakan sistem self-jigging untuk mempermudah pengelasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan sisa termal di sekitar area las titik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.C dan Bab 13.D. Melengkapi tiga bab proses DFM (Bab 11–13).</p>
  <h4>Kesalahan umum</h4><p>Merancang pelat datar tanpa fitur bantu lokasi sehingga setiap pengelasan rangka menuntut pengukuran manual berulang dengan penggaris siku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konsolidasi Komponen: Satu Bagian Banyak Fungsi sebagai Puncak DFA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan strategi kreatif menggabungkan dua atau lebih komponen terpisah menjadi satu komponen multifungsi. Strategi ini merupakan penggerak terbesar lonjakan efisiensi indeks DFA bila diterapkan secara proporsional.</p>
  <details>
  <summary><h3>A. Prinsip Multifungsi: Menggabungkan Peran Struktur, Penuntun, dan Pengikat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memanfaatkan keluwesan proses Near-Net-Shape (molding, die casting, lembaran tekuk) untuk menyatukan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan fungsi setiap komponen kecil dalam satu sub-rakitan dan memindahkannya sebagai fitur menyatu pada komponen utama.</p>
  <h4>Poin bahasan</h4><p>Integrasi fungsi (function sharing); penggabungan braket, pengarah kabel, engsel hidup, dan dudukannya ke dalam satu cangkang cetak injeksi atau pelat tekuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep Boothroyd et al. (2011): bila dua bagian tidak memiliki gerak relatif, tidak butuh beda material, dan tidak menghalangi perakitan/servis, maka menggabungkannya ke satu komponen tunggal menghasilkan satu biaya cetak lebih efisien tanpa biaya sambungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi: (1) tuliskan fungsi tunggal setiap komponen kecil (misalnya: menahan kabel, menopang PCB, menjadi pegangan); (2) uji apakah fungsi itu dapat diwujudkan sebagai klip, tiang, atau rusuk langsung di dinding cangkang utama; (3) periksa apakah penambahan fitur tersebut menimbulkan undercut sulit.</p>
  <h4>Contoh &amp; latihan</h4><p>Dinding bagian dalam cangkang plastik printer dapat sekaligus memuat alur pengarah kabel, tiang dudukan PCB, pelindung debu, dan kaki bantalan bawah. Lima komponen lepas menyatu menjadi satu hasil cetak injeksi. Latihan: pilih satu rakitan lampu belajar dan sebutkan tiga komponen lepas yang fungsinya dapat diserap ke rangka utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak diterapkan bila menggabungkan fungsi menuntut pencampuran dua material dengan sifat fisik yang bertentangan mutlak (misalnya konduktor tembaga dan isolator plastik, kecuali overmolding khusus).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.B dan Bab 11–13. Menjadi inti dari Bab 14.B–14.E.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan bagian logam struktural berat dan karet peredam secara paksa dalam satu proses standar tanpa mempertimbangkan perbedaan sifat material.</p>
  </details>
  <details>
  <summary><h3>B. Mengubah Susunan Pelat dan Pengelasan Menjadi Satu Komponen Tekuk</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip konsolidasi secara spesifik pada struktur lembaran logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi rakitan multi-pelat siku/penguat yang dapat direduksi menjadi satu pola bentangan datar terlipat.</p>
  <h4>Poin bahasan</h4><p>Single-piece folded bracket; penghapusan las sudut dan sekrup penyambung; kekakuan lipatan flens.</p>
  <h4>Definisi &amp; notasi</h4><p>Manfaat ganda konsolidasi pelat: menghapus waktu penyiapan las, menghilangkan celah kesalahan sudut siku, dan memotong jumlah inventaris SKU komponen mentah. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 1 &amp; 3; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) gabungkan seluruh pelat datar yang saling bersentuhan dalam model 3D; (2) periksa apakah hasilnya dapat dibentangkan menjadi satu lembaran tanpa saling bertumpuk; (3) ubah sudut pertemuan tajam menjadi radius tekuk standar; (4) jaga agar semua lubang masih di jarak aman garis tekuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Braket dudukan motor yang sebelumnya terdiri atas satu pelat dasar datar plus dua kuping siku terpisah yang masing-masing dibaut dengan dua sekrup diubah menjadi satu pelat baja berbentuk kanal U tekuk. Jumlah komponen struktur turun dari 3 menjadi 1. Latihan: sketsa ulang sebuah rak sudut dua pelat las menjadi satu pola bentangan datar tekuk.</p>
  <h4>Batas Cakupan</h4><p>Harus memperhatikan batas panjang bukaan mesin press brake dan ketersediaan ruang tekuk bebas tabrakan (Bab 13.C).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13.A–13.C. Langsung diaplikasikan pada studi kasus braket Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membuat satu bentangan datar raksasa yang sangat tidak beraturan sehingga ruang kosong (waste) di lembaran pelat jauh melebihi penghematan waktu las.</p>
  </details>
  <details>
  <summary><h3>C. Konsolidasi Fitur pada Molding Injeksi dan Die Casting</h3></summary>
  <p><strong>Catatan:</strong> Memaksimalkan potensi desain 3D bebas pada proses berbasis cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan saluran pemandu, bos baut, dudukan pegas, dan label teks timbul langsung ke dalam cangkang cetakan.</p>
  <h4>Poin bahasan</h4><p>Mold-in features; label huruf timbul/cekung (embossed/debossed text) pengganti stiker; living hinge; alur seal terintegrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai tambah mold-in: stiker peringatan atau nomor seri kertas membutuhkan langkah tempel manual dan rentan mengelupas; memindahkannya ke relief permukaan cetakan hanya menuntut sedikit pengerjaan awal baja mold. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 1 &amp; 3; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi fitur molding: (1) daftar semua aksesoris tempel di cangkang (stiker, klip kabel, kaki plastik terpisah); (2) ubah tiap item menjadi fitur cetakan searah bukaan mold; (3) pastikan tidak ada fitur yang menimbulkan dinding terlalu tebal atau undercut baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti stiker tanda kutub '+' dan '−' di kompartemen baterai dengan huruf timbul cetak langsung menghilangkan biaya cetak stiker, penyimpanan, dan risiko terkelupas. Latihan: temukan empat fitur yang dapat dicetak menyatu pada wadah peralatan rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan label spesifikasi listrik atau sertifikasi keselamatan yang berubah-ubah antar-batch produksi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.A–11.E. Terhubung ke studi kasus pompa Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mencetak seluruh informasi tanggal produksi yang berubah tiap minggu ke baja mold padahal lebih efisien dicetak laser/tinta di akhir lini.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Komponen Bergerak dengan Mekanisme Lentur (Compliant Mechanisms)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan konsep engsel hidup dan lengan lentur sebagai pengganti engsel multi-bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan sambungan putar berpin-dan-pegas berbiaya tinggi dapat diganti satu bagian lentur terpadu.</p>
  <h4>Poin bahasan</h4><p>Living hinge (engsel tipis polipropilena); compliant latch (pengait lentur menyatu); batas kelelahan lentur material polimer.</p>
  <h4>Definisi &amp; notasi</h4><p>Material klasik untuk engsel hidup adalah polipropilena (PP) karena memiliki ketahanan lelah lentur sangat tinggi setelah rantai molekulnya terorientasi pada tekukan pertama. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 1 &amp; 3; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi: (1) periksa apakah rentang gerak putar cukup kecil atau beban yang ditahan ringan; (2) pilih material polimer ulet (seperti PP) yang mendukung lenturan berulang; (3) pastikan ketebalan bagian leher engsel cukup tipis agar tidak retak saat ditekuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Tutup botol sampo atau kotak alat makan plastik memakai engsel hidup cetak tunggal sehingga menggantikan dua belah engsel, satu pin baja, dan perakitan manual. Latihan: nilai kelayakan engsel hidup untuk penutup kotak sekering berbahan ABS dibandingkan PP.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk sambungan pintu mesin berat, beban geser tinggi, atau temperatur kerja di luar batas aman polimer.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.A–7.B. Terhubung ke batas servis di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merancang engsel hidup tipis pada bahan getas seperti polistirena atau nilon terisi serat kaca tinggi yang akan langsung patah saat ditekuk.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Trade-Off Sebelum Menggabungkan Dua Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mencegah konsolidasi berlebihan yang justru menaikkan biaya produksi total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pemeriksaan empat kriteria (material, cetakan, cacat/afkir, dan servis) sebelum menyetujui penggabungan dua bagian.</p>
  <h4>Poin bahasan</h4><p>Risiko yield loss (kerusakan satu fitur kecil membuang seluruh komponen mahal); kompleksitas cetakan; waktu siklus cetak; biaya logistik penggantian.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus keputusan kualitatif: gabungkan dua bagian HANYA jika penghematan perakitan dan SKU lebih besar daripada kenaikan risiko biaya perkakas, cacat produksi, dan kesulitan perawatan. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 1 &amp; 3; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur empat uji: (1) uji kompatibilitas material dan suhu kerja; (2) uji apakah penggabungan menambah slider mahal pada cetakan; (3) uji konsekuensi bila satu ujung kecil rusak saat dikirim; (4) uji kemudahan bongkar-pasang untuk komponen cepat aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah poros baja presisi dan wadah plastik murah disatukan melalui insert molding yang rumit, kegagalan satu cacat permukaan plastik memaksa poros mahal ikut terbuang. Dalam kondisi tingkat cacat tinggi, memisahkannya mungkin lebih bijak. Latihan: evaluasi plus-minus menggabungkan pelindung layar kaca ke rangka aluminium ponsel.</p>
  <h4>Batas Cakupan</h4><p>Analisis biaya finansial menyeluruh antara dua alternatif dibahas pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.E dan Bab 14.A–14.D. Menjadi jembatan ke Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus pemisahan komponen demi mengejar jumlah part terkecil di atas kertas tanpa memperhitungkan biaya penggantian satu sub-komponen yang cepat aus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Jebakan Pengencang Berlebih: Mengganti Sekrup dengan Arsitektur Antarmuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kebiasaan desain yang cenderung menambahkan satu sekrup baru setiap kali muncul masalah celah atau bunyi getar. Pembahasan menyajikan strategi pengurangan pengencang yang sistematis sekaligus aman secara mekanis.</p>
  <details>
  <summary><h3>A. Mengapa Sekrup Merupakan Penyumbang Waktu Rakitan Terbesar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan biaya riil satu set baut-ring-mur dibanding komponen struktural utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi kumulatif seluruh operasi pengambilan, pelurusan, penyetelan, dan pemutaran sekrup terhadap t_ma.</p>
  <h4>Poin bahasan</h4><p>Overhead sekrup (kepala, ulir, lubang bor, ulir dalam/tap, ring datar, ring pegas, mur); potensi cross-threading (ulir selek); risiko kendor akibat getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara empiris dalam studi Boothroyd–Dewhurst (Boothroyd et al., 2011), pengencang berulir sering menyumbang sebagian kecil bobot produk tetapi menyerap proporsi besar waktu perakitan manual dan kegagalan mutu di lini produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit pengencang: (1) hitung total jumlah pengencang dalam satu produk; (2) ukur persentase waktu rakit yang habis hanya untuk memutar baut; (3) periksa apakah ring datar dan ring pegas terpisah benar-benar diwajibkan oleh beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi kasus braket 12 komponen (Bab 19), 4 sekrup M5 dan 4 ring pegas menghabiskan waktu 49,80 detik dari total 65,05 detik (76,6% waktu rakit!). Itu bukti kuat bahwa sekrup sering menjadi pemicu waktu terbesar. Latihan: audit jumlah sekrup pada sebuah casing kipas meja atau stopkontak.</p>
  <h4>Batas Cakupan</h4><p>Tidak meniadakan peran vital baut pada sambungan struktur utama beban dinamis tinggi atau sambungan bertekanan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.C dan Bab 10.B. Mengawali seluruh teknik pengurangan sekrup di Bab 15.B–15.E.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan baut keenam atau ketujuh pada penutup ringan hanya karena 'agar terasa lebih kuat' tanpa analisis beban nyata.</p>
  </details>
  <details>
  <summary><h3>B. Mengganti Ring Terpisah dengan Sekrup Berflens atau Kepala Terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Solusi paling sederhana dan cepat untuk langsung memangkas jumlah komponen tanpa mengubah cetakan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sekrup kepala flens (flange head) atau sekrup SEMS (ring terpasang permanen di bawah kepala) sebagai pengganti baut + ring lepas.</p>
  <h4>Poin bahasan</h4><p>Flange head screw; SEMS screw (captive washer assembly); penghematan 1–2 komponen dan satu langkah penanganan per titik baut.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan waktu langsung: meniadakan 1 ring datar dan 1 ring pegas terpisah pada tiap baut berarti menghapus dua komponen yang tipis dan sulit diambil jari (t_h tinggi). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur substitusi: (1) identifikasi semua baut yang dipasangi ring datar/pegas lepas; (2) periksa apakah sekrup kepala flens bergerigi atau SEMS tersedia dalam katalog standar ukuran tersebut; (3) verifikasi luas tumpu kepala flens mencukupi untuk bahan lunak seperti plastik atau aluminium.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti 4 sekrup M5 + 4 ring pegas lepas menjadi 4 sekrup flens M5 langsung memangkas jumlah komponen dari 8 menjadi 4 dan menghapus seluruh kesulitan memungut ring kecil. Latihan: hitung berapa komponen hilang bila strategi yang sama diterapkan pada penutup panel berisi 12 baut.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan pada sambungan khusus yang mensyaratkan ring perataan sudut atau ring isolator listrik terpisah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15.A. Terhubung ke penggunaan ulir pembentuk sendiri di Bab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Tetap memisahkan baut dan dua jenis ring pada gambar BOM padahal ruang perakitan sempit dan operator sering menjatuhkan ring.</p>
  </details>
  <details>
  <summary><h3>C. Sekrup Pembentuk Ulir Sendiri (Thread-Forming / Self-Tapping) pada Plastik dan Pelat</h3></summary>
  <p><strong>Catatan:</strong> Menghapus operasi pengeboran ulir (tapping) terpisah di bengkel manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan penggunaan sekrup self-tapping yang sesuai pada bos plastik atau lubang pelat tipis.</p>
  <h4>Poin bahasan</h4><p>Thread-forming screw (mendesak material tanpa memotong serpihan, cocok untuk plastik ulet seperti ABS/nilon); thread-cutting screw (memotong alur ulir untuk plastik lebih kaku); bos cetak berdiameter tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan penting servis: sekrup self-tapping ke dalam bos plastik umumnya hanya tahan beberapa kali siklus buka-tutup (biasanya kurang dari 5–10 kali) sebelum ulir plastik mulai aus; untuk servis rutin tinggi, gunakan sisipan ulir kuningan (brass insert). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) tentukan apakah sambungan jarang dibuka atau dibuka berulang kali; (2) pilih jenis sekrup sesuai keuletan polimer/logam; (3) pastikan ketebalan dinding bos mencukupi agar tidak pecah (crack) saat ulir dibentuk paksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tutup belakang mainan atau elektronik rumah tangga yang nyaris tak pernah dibuka, sekrup self-tapping ke bos cetak menghilangkan biaya tap dan sisipan ulir kuningan sekaligus mempercepat pemasangan. Latihan: jelaskan kapan Anda wajib menolak sekrup self-tapping dan memilih insert logam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan torsi patah (stripping torque) secara analitis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.C dan Bab 15.B. Melengkapi strategi pengencang di Bab 15.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai sekrup self-tapping pada pintu akses servis rutin yang harus dibuka teknisi setiap bulan sehingga bos plastik cepat hancur.</p>
  </details>
  <details>
  <summary><h3>D. Menata Ulang Antarmuka Penutup untuk Mengurangi Jumlah Titik Baut</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip penahanan geometris agar satu sisi dikunci pasif dan sisi lain aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengombinasikan bibir tumpang tindih, pasak, atau tab-dan-slot sehingga tutup empat sisi cukup memakai 1–2 sekrup.</p>
  <h4>Poin bahasan</h4><p>Antarmuka geser-lalu-kunci (slide-and-lock); pemisahan penahan beban samping dari pengunci arah buka; pencegahan bunyi getar dengan rusuk tekan kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip arsitektur antarmuka: daripada menempelkan tutup datar pada kotak datar dengan 4–6 sekrup keliling, beri bibir keliling (tongue-and-groove) untuk kaku samping dan tab pengait di satu sisi. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perombakan tutup: (1) identifikasi arah beban yang mencoba membuka tutup; (2) tahan minimal satu sisi dengan tab selip atau lidah engsel pasif; (3) beri rusuk pengunci geser di tengah; (4) kunci sisi berlawanan dengan 1 atau 2 sekrup standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tutup panel bodi kendaraan roda dua atau kotak kontrol mesin sering memakai dua lidah di belakang dan dua kait atau satu baut di depan—jauh lebih cepat dipasang dan lebih kaku daripada empat baut di sudut polos. Latihan: rancang ulang penutup kotak berukuran 200 × 150 mm dari enam baut menjadi dua tab dan dua baut.</p>
  <h4>Batas Cakupan</h4><p>Harus diuji ulang terhadap kerapatan segel bila penutup menuntut perlindungan kedap air bertekanan (IP65+).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.C dan Bab 15.A. Diterapkan pada kedua studi kasus Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Menghapus sekrup dari penutup ber-gasket karet terlalu jauh sehingga celah antar-titik jepit menganga dan memicu kebocoran.</p>
  </details>
  <details>
  <summary><h3>E. Mengatasi Masalah Getaran dan Celah Tanpa Menambah Sekrup</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis akar penyebab bunyi/celah daripada menambalnya dengan baut ekstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rusuk penekan lokal (crush rib), celah bertingkat (overlap step), atau kekakuan geometris yang tepat untuk menghilangkan celah longgar.</p>
  <h4>Poin bahasan</h4><p>Crush rib (rusuk kecil tipis yang tertekan tipis saat dirakit untuk menghilangkan permainan/goyangan); bibir pelindung celah (reveal/shadow line) untuk menyamarkan toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip desain celah: pada dua komponen cetak yang bersentuhan di garis panjang, menyembunyikan celah dengan bibir bertingkat (step/reveal) jauh lebih murah dan bersih daripada menambah lima sekrup agar rapat sempurna. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbaikan getaran: (1) tentukan apakah kelonggaran muncul karena variasi toleransi atau kurangnya penumpu tengah; (2) tambahkan rusuk penekan atau pad karet kecil di titik tengah bentang; (3) buat garis estetika shadow line agar ketidaksamaan celah 0,3 mm tidak terlihat mata.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika tutup plastik panjang sedikit melengkung dan berbunyi saat bergetar, alih-alih menambah dua sekrup di tengah, perancang menambahkan dua rusuk tumpu elastis tipis di dinding dalam yang menekan rapat tutup saat terkunci. Latihan: usulkan solusi non-sekrup untuk menghilangkan bunyi bergetar pada tutup saringan udara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis getaran harmonik dan isolasi frekuensi resonansi (ranah rumpun Getaran Mekanik).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.E dan Bab 15.D. Membawa kita ke batas konsolidasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan baut ekstra sebagai solusi standar setiap kali prototipe pertama terlihat memiliki celah tipis di tengah bentang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Batas Konsolidasi: Servis Lapangan, Modularitas, dan Pembongkaran Parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini bertindak sebagai pengimbang disiplin terhadap dorongan ekstrem mengurangi jumlah komponen. Tidak semua penggabungan komponen menguntungkan ketika produk harus diservis, dibersihkan, ditingkatkan, atau didaur ulang di lapangan.</p>
  <details>
  <summary><h3>A. Kriteria Kapan Komponen Wajib Dipisahkan untuk Servis Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari perangkap produk 'sekali rusak langsung buang' yang mahal bagi pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen habis pakai atau cepat aus (baterai, filter, seal, bantalan, sikat motor) yang wajib mudah dilepas.</p>
  <h4>Poin bahasan</h4><p>Wear parts (komponen cepat aus); mean time between maintenance (MTBM); pembongkaran non-destruktif; akses servis cepat tanpa membongkar rangka utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip Q3 Boothroyd–Dewhurst: pemisahan komponen dianggap **wajib** apabila akses untuk perakitan atau pembongkaran servis bagian lain menuntutnya (Boothroyd et al., 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit servis: (1) buat daftar semua komponen dengan umur pakai lebih pendek dari umur produk total; (2) periksa berapa banyak bagian lain yang harus dibuka untuk menjangkaunya; (3) pastikan bagian tersebut memakai sambungan yang dapat dibuka ulang (sekrup standar atau kait lepas) dan bukan lem permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Tutup rumah pompa air dan cincin-O elastomer tidak boleh dilem permanen karena kotoran/kerak harus dibersihkan berkala dan seal perlu diganti setelah beberapa tahun. Latihan: identifikasi tiga komponen pada blender atau penyedot debu yang wajib mudah dilepas untuk perawatan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam mengenai keandalan kuantitatif (MTBF/Weibull) berada pada Buku 65 dan rumpun Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.B dan Bab 14.E. Melanjutkan pembahasan modularitas di Bab 16.B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan tutup dan badan pompa dengan las ultrasonik permanen sehingga sumbatan kecil memaksa pengguna membuang seluruh unit pompa.</p>
  </details>
  <details>
  <summary><h3>B. Modularitas Produk dan Arsitektur Platform untuk Banyak Varian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan mempertahankan batas modul demi efisiensi produksi varian produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang satu inti modul seragam dengan bagian antar-muka standar agar beberapa model produk dapat berbagi perkakas cetak mahal.</p>
  <h4>Poin bahasan</h4><p>Arsitektur modular; platform produk; penundaan diferensiasi varian (postponement); keseragaman dudukan dan konektor.</p>
  <h4>Definisi &amp; notasi</h4><p>Manfaat platform: memisahkan pelat depan berlogo atau panel kontrol dari badan mesin utama memungkinkan satu cetakan mahal badan mesin dipakai bersama oleh lima varian produk berbeda (Ulrich et al., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi modularitas: (1) petakan fitur mana yang seragam di semua model produk dan mana yang berbeda antar-model; (2) pisahkan fitur berbeda tersebut menjadi modul kecil yang murah dicetak; (3) standarkan titik dudukan modul ke badan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu badan mesin cuci atau panel kontrol industri dapat memakai rangka dasar yang sama sementara modul tombol depannya ditukar sesuai varian kelas standar atau premium. Latihan: tentukan batas pemisahan modul pada lini produk penyeduh kopi otomatis dua varian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen rantai pasok global atau konfigurasi ERP produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A. Terkait erat dengan efisiensi biaya perkakas pada Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan bagian panel variasi bahasa dan warna ke dalam cetakan bodi besar sehingga tiap varian menuntut investasi cetakan penuh baru.</p>
  </details>
  <details>
  <summary><h3>C. Desain Ramah Pembongkaran (Design for Disassembly) sebagai Pengantar Daur Ulang</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan sambungan DFA dengan kemudahan pemisahan material di akhir masa pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sambungan mekanis sederhana dan penandaan kode material untuk mempermudah pemisahan plastik, logam, dan komponen elektronik.</p>
  <h4>Poin bahasan</h4><p>Design for Disassembly (DfD); pencampuran material tak kompatibel (misalnya insert logam tertanam permanen di plastik daur ulang); pengurangan jenis alat bongkar.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan batas cakupan: aspek lingkungan mendalam (eco-design, penilaian siklus hidup/LCA) dibahas secara khusus di Buku 65 (*DfX: Keandalan, Lingkungan, dan Keamanan*). (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas DfD dalam konteks DFM/DFA: (1) gunakan sesedikit mungkin jenis pengencang (misalnya satu ukuran obeng Phillips); (2) hindari merekatkan dua jenis plastik berbeda bila bisa dikaitkan secara mekanis; (3) sediakan celah congkel untuk membuka kait snap-fit.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan kait snap-fit lepas-pasang untuk menyatukan tutup polipropilena dengan dudukan elektronik memungkinkan pemisahan cepat dalam hitungan detik saat unit masuk proses daur ulang dibandingkan dengan penyatuan lem epoksi permanen. Latihan: sebutkan satu kerugian daur ulang dari overmolding karet lembut permanen pada pegangan plastik keras.</p>
  <h4>Batas Cakupan</h4><p>Analisis daur ulang, jejak karbon, dan standar lingkungan ISO 14006 diserahkan ke Buku 65.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A. Memberi konteks ke Buku 65.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim sambungan lem permanen adalah solusi DFA terbaik karena cepat dirakit tanpa memeriksa biaya dan hambatan saat produk harus dibongkar.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Waktu Perakitan Awal vs Waktu Servis Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Memberi cara pandang total biaya kepemilikan saat menentukan jenis sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penghematan beberapa detik di jalur perakitan dengan lonjakan jam kerja teknisi bila perbaikan sulit dilakukan.</p>
  <h4>Poin bahasan</h4><p>Trade-off waktu rakit (t_ma) vs waktu bongkar-pasang servis (MTTR konseptual); probabilitas kegagalan lapangan; akses perkakas di ruang sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah praktis: hemat 5 detik di lini pabrik dengan membuat sambungan permanen tidak sepadan bila kerusakan satu komponen berpeluang memaksa pembongkaran merusak produk di lokasi pelanggan. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pertimbangan: (1) taksir frekuensi servis yang wajar selama masa pakai produk; (2) bila frekuensi servis nol (produk bersegel/ekonomis), prioritaskan sambungan cepat permanen; (3) bila komponen harus sering diakses, prioritaskan sekrup standar atau kait lepas cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah filter udara pada mesin pompa yang perlu dibersihkan setiap tiga bulan dirancang dengan dua klip tekan lepas-tangan cepat (waktu rakit sedikit lebih mahal dibanding lem), tetapi menghemat waktu servis puluhan kali selama bertahun-tahun. Latihan: tentukan pilihan sambungan terbaik untuk penutup baterai vs pengunci kabel di dalam adaptor daya bersegel.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai waktu kerja servis dalam satuan moneter (cakupan Buku 68 dan analisis keandalan Buku 65).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A–16.C. Menguatkan keseimbangan rekomendasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengoptimalkan kemudahan produksi satu arah di lantai pabrik seolah-olah produk tidak akan pernah membutuhkan perawatan sepanjang hidupnya.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Uji Batas Konsolidasi Sebelum Penguncian Desain</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemeriksaan cepat agar pengurangan komponen tetap realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan empat gerbang pertanyaan penahan konsolidasi sebelum menggabungkan bagian di model CAD final.</p>
  <h4>Poin bahasan</h4><p>Gerbang servis (apakah harus dibuka rutin?); gerbang material (apakah perlu sifat fisik berlawanan?); gerbang cetakan (apakah memicu slider sangat rumit?); gerbang varian (apakah dibutuhkan untuk platform multi-model?).</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan akhir: jika keempat gerbang aman (tidak ada halangan), lanjutkan penggabungan; jika salah satu terpicu kuat, pertahankan pemisahan yang rapi dan rancang antarmuka yang ramah rakit. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksekusi: (1) tinjau setiap usulan penggabungan hasil analisis DFA Bab 14; (2) beri nilai lulus/tahan pada keempat gerbang; (3) dokumentasikan alasan jika suatu kandidat eliminasi tetap dipertahankan terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kasus rakitan pompa kecil (Bab 20), impeler, rumah bawah, tutup atas, dan cincin-O dipertahankan terpisah karena lolos alasan gerak relatif, servis, dan perbedaan material elastomer. Sementara itu, sekrup dikurangi dan poros diintegrasikan. Latihan: uji usulan menggabungkan gagang dan badan panci dengan keempat gerbang ini.</p>
  <h4>Batas Cakupan</h4><p>Merupakan alat bantu keputusan rekayasa kualitatif tingkat desain konsep.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A–16.D. Mengantar menuju jembatan biaya ke Buku 68 (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan dokumen keputusan desain kosong sehingga tim baru di masa depan kembali bingung mengapa dua bagian sengaja dipisah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menjembatani DFM/DFA ke Estimasi Biaya Manufaktur (Pengantar ke Buku 68)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup kesenjangan konseptual antara kualitas teknis DFM/DFA dan perhitungan biaya moneter. Sesuai batas cakupan, seluruh uraian bersifat pengantar struktur data dan hubungan kualitatif; perhitungan biaya rinci dan value engineering berada di Buku 68.</p>
  <details>
  <summary><h3>A. Daftar Bahan (Bill of Materials / BOM) Terstruktur sebagai Masukan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana hasil perbaikan DFA langsung menyederhanakan BOM produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami elemen BOM relevan yang digunakan tim biaya untuk menghitung dampak perubahan desain.</p>
  <h4>Poin bahasan</h4><p>BOM berjenjang (indented BOM); SKU (Stock Keeping Unit); kode komponen buatan sendiri (make) vs beli jadi (buy); perubahan BOM sebelum dan sesudah DFA.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan langsung: setiap eliminasi satu baris unik pada BOM menurunkan bukan hanya biaya unit material/proses melainkan juga biaya manajemen pengadaan, pergudangan, dan kontrol mutu masuk. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyusunan BOM perbandingan: (1) susun tabel BOM desain awal (nama, qty, material, proses); (2) susun tabel BOM revisi DFA dengan format sejajar; (3) tandai baris yang dihapus, digabung, atau diganti COTS; (4) serahkan kedua tabel kepada tim estimasi biaya (Buku 68).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi kasus braket Bab 19, jumlah baris SKU unik tetap ramping sedangkan total kuantitas item turun dari 12 menjadi 7. Daftar yang jelas ini memudahkan tim pembelian meminta penawaran pemasok secara akurat. Latihan: buat perbandingan ringkas tabel BOM sebelum dan sesudah untuk sebuah gantungan kunci multifungsi sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem perangkat lunak ERP maupun perhitungan overhead pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.B dan Bab 14. Menjadi antarmuka langsung dengan Buku 68.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyerahkan berkas gambar CAD 3D kepada bagian biaya tanpa disertai tabel BOM lengkap yang mencatat proses dan kuantitas per unit.</p>
  </details>
  <details>
  <summary><h3>B. Mengelompokkan Komponen Biaya: Material, Proses, Perkakas, dan Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan empat ember utama tempat penghematan DFM/DFA terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arah perubahan masing-masing ember biaya saat perancang memilih proses atau mengurangi jumlah komponen.</p>
  <h4>Poin bahasan</h4><p>Biaya material (termasuk scrap); biaya pemrosesan komponen (mesin &amp; siklus); biaya perkakas (tooling amortization); biaya tenaga kerja perakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah kualitatif: pengurangan jumlah komponen lewat konsolidasi umumnya menurunkan biaya perakitan dan bisa menekan biaya material total, tetapi dapat menaikkan biaya perkakas cetakan di awal (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) buat matriks empat kolom (Material, Proses, Perkakas, Perakitan); (2) beri tanda arah perubahan kualitatif (Turun, Tetap, Naik) untuk setiap usulan redesain; (3) identifikasi apakah volume produksi cukup besar untuk menyerap potensi kenaikan biaya perkakas.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah rangka braket baja dari 4 pelat las menjadi 1 die casting aluminium: biaya perakitan turun kuat, proses permesinan turun, tetapi biaya perkakas naik tajam. Pilihan ini menguntungkan hanya pada volume produksi tinggi. Latihan: petakan tanda arah keempat ember biaya untuk substitusi 4 sekrup lepas menjadi 2 sekrup self-tapping + tab-slot.</p>
  <h4>Batas Cakupan</h4><p>Seluruh pemodelan rumus harga per unit, depresiasi, dan target costing dijelaskan secara lengkap di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.A dan Bab 17.A. Mendukung komunikasi dengan manajer produk.</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan suatu ide DFM hanya dari turunnya biaya perakitan sambil menutup mata terhadap lonjakan biaya perkakas mold.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Hubungan Desain dengan Waktu Siklus dan Kapasitas Lini</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan waktu t_ma dan kompleksitas fitur dengan kemampuan pabrik memenuhi permintaan pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penyederhanaan desain meningkatkan laju keluaran (throughput) tanpa menambah mesin baru.</p>
  <h4>Poin bahasan</h4><p>Waktu siklus proses (cycle time); waktu takt (takt time) tingkat pengantar; efek hambatan (bottleneck) akibat satu komponen sulit dirakit.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip keluaran: menurunkan t_ma dari 65 detik menjadi 32 detik pada satu stasiun perakitan berpotensi menggandakan kapasitas unit per jam di stasiun tersebut (bila stasiun itu merupakan bottleneck). (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis kualitatif: (1) tandai langkah perakitan atau pemesinan paling lambat; (2) periksa apakah langkah itu berasal dari satu fitur desain rumit (misalnya sekrup di sudut terhalang); (3) fokuskan revisi DFM/DFA pada fitur penghambat tersebut terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam perakitan pompa kecil, pemangkasan t_ma dari 58,36 detik menjadi 27,90 detik (hemat 52,2%) membuka peluang menaikkan keluaran harian secara nyata dengan jumlah meja kerja yang sama. Latihan: jelaskan bagaimana satu baut yang mudah jatuh menghambat seluruh alur lini produksi seri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyeimbangan lini industri (line balancing) maupun metode simulasi antrean pabrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.D dan Bab 10.E. Terhubung ke studi kasus Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Mempercepat tahap kerja yang sudah cepat sementara mengabaikan satu tahap perakitan sekrup yang menjadi leher botol utama.</p>
  </details>
  <details>
  <summary><h3>D. Peran Komunikasi dengan Pemasok dalam Memvalidasi Kelayakan DFM</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pentingnya verifikasi desain oleh pelaksana produksi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pertanyaan teknis terfokus saat mengirimkan model 3D untuk tinjauan kemampuan manufaktur (RFQ/DFM feedback).</p>
  <h4>Poin bahasan</h4><p>Request for Quotation (RFQ); DFM report pemasok; saran relaksasi toleransi dan perubahan draft angle dari bengkel spesialis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemasok proses (bengkel CNC, injection molder, sheet metal shop) memiliki pengetahuan praktis tentang batas mesin mereka sendiri yang dapat melengkapi pedoman umum buku teks. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kolaborasi: (1) kirim model netral (STEP) beserta gambar 2D toleransi kritis dan estimasi volume tahunan; (2) minta tiga saran DFM dari pemasok untuk menekan kesulitan proses; (3) uji apakah saran tersebut tidak merusak fungsi inti produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasok lembaran logam menyarankan mengganti dua sudut tekuk dengan radius sedikit berbeda menjadi satu radius seragam agar bisa dikerjakan dalam satu setelan V-die tanpa bongkar pasang pisau. Latihan: tuliskan tiga pertanyaan DFM spesifik yang wajib Anda sertakan saat meminta tinjauan desain wadah plastik ke vendor mold.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi kontrak pembelian maupun klausul hukum pemasok.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.D dan Bab 17.B. Menguatkan langkah tinjauan desain di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan berkas gambar dengan catatan kaku 'dilarang diubah' sehingga menutup peluang saran hemat biaya dari pemasok berpengalaman.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 64 versus Buku 68 (Value Engineering)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas agar tidak terjadi tumpang tindih dengan buku lanjutan di rumpun yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan keluaran konkret Buku 64 yang menjadi masukan siap pakai bagi Buku 68.</p>
  <h4>Poin bahasan</h4><p>Keluaran Buku 64: arsitektur bagian yang ramping, proses terpilih, toleransi rasional, dan indeks efisiensi DFA (E_ma). Keluaran Buku 68: pemodelan biaya moneter lengkap, analisis fungsi-biaya FAST, dan target costing.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan disiplin menjaga fokus pembaca: Buku 64 menjawab 'bagaimana bentuk paling mudah dibuat dan dirakit?', sedangkan Buku 68 menjawab 'berapa biaya tepatnya dan bagaimana menyeimbangkan nilai fungsi terhadap harga jual?'. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur transisi: (1) selesaikan audit DFM/DFA dan pastikan E_ma naik secara realistis; (2) kunci daftar material dan BOM terpadu; (3) bawa paket data tersebut ke metode Estimasi Biaya dan Value Engineering pada Buku 68.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang insinyur yang telah merombak braket dari 12 bagian menjadi 7 bagian (Buku 64) lalu memasukkan data waktu rakit baru dan penawaran baja ke tabel target costing untuk menentukan margin produk (Buku 68). Latihan: klasifikasikan empat tugas rekayasa ke dalam cakupan Buku 64 atau Buku 68.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang teori Function Analysis System Technique (FAST) maupun target costing milik Buku 68.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17.A–17.D. Menutup jembatan antar-buku menuju daftar periksa audit (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan spekulasi harga rupiah tanpa referensi data pemasok ke dalam analisis DFM sehingga keputusan desain tidak dapat diverifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Daftar Periksa Audit DFM/DFA dan Gerbang Tinjauan Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh prinsip kualitatif dan kuantitatif DFM/DFA ke dalam satu instrumen pemeriksaan praktis siap pakai. Daftar periksa dirancang agar dapat dijalankan pada tahap tinjauan tata letak sebelum rilis gambar produksi.</p>
  <details>
  <summary><h3>A. Daftar Periksa DFM Umum: Toleransi, Standarisasi, dan Datum</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan saringan verifikasi cepat lintas proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan toleransi, datum, kekasaran permukaan, dan standarisasi bahan baku sebelum gambar dikirim ke produksi.</p>
  <h4>Poin bahasan</h4><p>Checklist DFM umum; pengecekan toleransi kritis vs umum; ketersediaan stok standar; konsistensi penempatan datum ukur dan pencekaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Status evaluasi per butir: Memenuhi / Perlu Revisi / Tidak Berlaku, disertai alasan singkat bila suatu syarat dilonggarkan. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) buka gambar 2D dan model 3D komponen; (2) periksa satu per satu item toleransi paling ketat; (3) pastikan seluruh ukuran ulir dan ketebalan pelat sudah merujuk katalog standar; (4) verifikasi bahwa area non-fungsional bebas tuntutan kekasaran berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Temuan audit umum: satu gambar pelat dudukan memiliki 3 ukuran baut (M4, M5, M6) dan toleransi umum ±0,05 mm. Setelah ditinjau dengan daftar periksa, baut diseragamkan ke M5 dan toleransi umum dilonggarkan ke ±0,2 mm. Latihan: gunakan daftar periksa ini untuk mengevaluasi salah satu gambar kerja sederhana yang pernah Anda buat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pemeriksaan kekuatan struktural maupun inspeksi keselamatan regulasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1–4. Digabungkan bersama checklist proses dan DFA di Bab 18.B–18.C.</p>
  <h4>Kesalahan umum</h4><p>Mencentang 'Memenuhi' pada semua baris secara otomatis tanpa benar-benar membuka spesifikasi blok judul dan toleransi gambar.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Khusus Proses (Molding, Pengecoran, Permesinan, Lembaran)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan aturan teknis Bab 11–13 menjadi item audit siap periksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pemeriksaan fitur geometri spesifik sesuai keluarga proses yang terpilih untuk tiap komponen.</p>
  <h4>Poin bahasan</h4><p>Cek molding/casting (draft angle, tebal dinding seragam, rasio rib, undercut); cek permesinan (radius sudut dalam, L/D lubang, akses pahat, jumlah setelan); cek lembaran (R_in lebih dari atau sama dengan t, jarak lubang ke tekuk, bend relief).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap komponen wajib diaudit hanya dengan daftar periksa yang sesuai proses pembuatannya agar tinjauan tetap ringkas dan tajam. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: (1) kelompokkan komponen dalam BOM berdasarkan proses; (2) jalankan daftar periksa proses terkait pada model 3D; (3) beri tanda warna merah di model untuk setiap fitur yang melanggar panduan (misalnya sudut dalam 0 mm atau dinding tanpa draft).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat meninjau rumah plastik ABS, checklist langsung menangkap dua cacat: dinding bos terlalu tebal (rasio 1:1 terhadap dinding utama) dan satu lubang samping membentuk undercut tanpa jendela shut-off. Latihan: susun 5 butir pemeriksaan wajib untuk sebuah braket baja tekuk.</p>
  <h4>Batas Cakupan</h4><p>Parameter rinci dapat disesuaikan kembali bila pemasok memiliki kemampuan mesin khusus di atas standar umum.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11–13. Berpasangan dengan checklist DFA di Bab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan molding injeksi seperti draft angle untuk memeriksa komponen hasil potong-tekuk pelat datar.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa DFA: Eliminasi, Orientasi, Pengencang, dan Poka-Yoke</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap aspek kemudahan perakitan telah diperiksa secara disiplin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi rasio jumlah komponen terhadap N_min, bebas kusut, akses perkakas lurus, perakitan satu arah, dan pencegahan salah pasang.</p>
  <h4>Poin bahasan</h4><p>Checklist DFA: hasil uji tiga pertanyaan Q1–Q3; cek tangling/nesting; cek ukuran pegang; cek simetri α + β vs poka-yoke; cek ruang bebas obeng; cek perakitan dari atas ke bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator peringatan awal: bila lebih dari 50% komponen merupakan pengencang lepas atau terdapat perakitan yang menuntut pembalikan unit berkali-kali, desain wajib masuk sesi perombakan. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) jalankan lembar kerja DFA dasar; (2) periksa seluruh baris penyumbang waktu teratas (Pareto); (3) pastikan tiap komponen terarah memiliki fitur pencegah salah pasang fisik; (4) verifikasi bahwa urutan rakit tidak terhambat dinding sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit pada sebuah rakitan kotak kontrol menemukan bahwa penutup bawah membutuhkan 4 sekrup dari sisi bawah sehingga unit harus dibalik 180°. Mengubah jalur baut tembus dari atas langsung menghapus hambatan ini. Latihan: audit langkah perakitan sebuah senter atau mouse sederhana dengan 6 kriteria DFA.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perakitan meja kerja manual; jalur robotik kecepatan tinggi memerlukan cek tambahan sistem feeder.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5–10 dan Bab 14–16. Melengkapi Bab 18.A–18.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung total jumlah komponen tanpa memeriksa apakah komponen yang tersisa sulit dipegang atau bisa terpasang terbalik.</p>
  </details>
  <details>
  <summary><h3>D. Menjalankan Gerbang Tinjauan Desain (Design Gate Review)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kapan dan bagaimana hasil audit DFM/DFA dipakai untuk menyetujui kelanjutan proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur alur keputusan lulus/revisi antara tim desain dan manufaktur sebelum pengadaan bahan atau baja mold.</p>
  <h4>Poin bahasan</h4><p>Design Gate Review; kriteria lulus bersyarat vs tunda rilis; pencatatan risiko terbuka (open action items) beserta penanggung jawab.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga keputusan gerbang: (1) Lulus (siap rilis produksi); (2) Lulus dengan revisi minor (perbaikan gambar tanpa ubah konsep); (3) Tahan (redesain besar diperlukan sebelum belanja perkakas). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur rapat gerbang: (1) presentasikan hasil daftar periksa dan skor E_ma awal vs revisi; (2) bahas setiap butir merah yang belum terselesaikan; (3) putuskan apakah akan diperbaiki atau diterima sebagai kompromi resmi (waiver); (4) tandatangani notulen keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah desain pompa yang masih memiliki 1 undercut tanpa solusi slider ditahan di gerbang tinjauan selama satu minggu untuk revisi geometri tutup, sehingga menghindari risiko keterlambatan modifikasi mold berbulan-bulan. Latihan: simulasikan kriteria lulus/tahan untuk proyek rakitan lampu meja mahasiswa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar manajemen mutu korporat ISO 9001 secara luas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.D dan Bab 18.A–18.C. Menjadi pengantar ke dua studi kasus penuh di Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan pengadaan cetakan mahal saat masih ada poin kritis daftar periksa berstatus merah yang belum memiliki rencana perbaikan.</p>
  </details>
  <details>
  <summary><h3>E. Mendokumentasikan Alasan Kompromi dan Pembelajaran Lintas Proyek</h3></summary>
  <p><strong>Catatan:</strong> Membangun memori teknis tim agar kesalahan manufaktur tidak berulang di produk berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat setiap keputusan pengecualian (trade-off log) secara ringkas agar dapat diaudit kembali di masa depan.</p>
  <h4>Poin bahasan</h4><p>Design Trade-off Log; pelajaran yang dipetik (lessons learned); pembaruan standar internal tim.</p>
  <h4>Definisi &amp; notasi</h4><p>Isi catatan minimal: (1) fitur/komponen yang dikompromikan; (2) aturan DFM/DFA yang dilanggar; (3) alasan fungsi/servis mengapa aturan dilanggar; (4) tanggal dan penyetuju keputusan. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencatatan: (1) isi satu baris log untuk setiap keputusan pengecualian selama rapat gerbang desain; (2) simpan berkas log berdampingan dengan dokumen BOM dan gambar; (3) tinjau ulang log di awal proyek baru serupa.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan log menjelaskan bahwa dinding luar kotak sensor tetap memakai sudut hampir tegak (draft minimum 0,5° bukan 2°) karena harus sejajar rapat dengan bingkai panel instrumen pabrik. Latihan: tulis satu entri trade-off log lengkap untuk keputusan mempertahankan dua sekrup pengunci servis pada tutup pompa.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi ringkas operasional rekayasa, bukan arsip birokrasi berlapis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18.D. Mengakhiri bagian kerangka metode sebelum dua studi kasus utuh.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kompromi teknis cukup diingat di kepala perancang sehingga ketika ia pindah proyek, alasan desain lama hilang begitu saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus 1: Perombakan Rakitan Braket 12 Komponen Menjadi 7 Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca langkah demi langkah merombak satu rakitan braket mekanis sederhana dari desain awal 12 komponen yang padat pengencang menjadi 7 komponen terpadu. Seluruh angka waktu dan efisiensi DFA dihitung dan diverifikasi secara konsisten.</p>
  <details>
  <summary><h3>A. Deskripsi Desain Awal Braket 12 Komponen dan Identifikasi Masalah</h3></summary>
  <p><strong>Catatan:</strong> Memetakan struktur awal braket sebelum dilakukan perbaikan DFM/DFA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginventarisasi seluruh 12 komponen awal, fungsi masing-masing, serta hambatan perakitan dan pembuatannya.</p>
  <h4>Poin bahasan</h4><p>Daftar 12 komponen awal: pelat dasar baja (1), braket siku kiri (1), braket siku kanan (1), pelat penguat atas (1), sekrup M5 (4), dan ring pegas M5 (4). Total N = 12 komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pengencang awal = (4 sekrup + 4 ring) / 12 komponen = 66,7%. Tingginya rasio pengencang menunjukkan adanya ruang pengurangan besar. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) bongkar struktur braket menjadi daftar baris lengkap; (2) catat proses pembuatan tiap bagian (potong, tekuk, las/baut); (3) tandai titik pembalikan dan kesulitan memegang ring pegas kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Braket penyangga panel instrumen ringan menggunakan dua kuping siku terpisah yang dibautkan ke pelat dasar serta dikunci bersama pelat atas memakai empat sekrup M5 dan empat ring pegas lepas. Seluruh sambungan ini bisa disederhanakan tanpa kehilangan fungsi topangan dasar. Latihan: buat sketsa diagram bongkar (exploded view) kasar dari ke-12 komponen tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kasus ini bersifat edukasional tingkat pengantar dengan beban statis ringan-menengah; kekuatan beban berat menuntut analisis FEA tersendiri.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5–10 dan Bab 14–15. Menjadi dasar perhitungan awal pada Bab 19.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung mendesain ulang bentuk pelat tanpa terlebih dulu mencatat jumlah total komponen dan masalah perakitan kondisi awal.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Tiga Pertanyaan dan Perhitungan DFA Desain Awal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan skor baseline kuantitatif sebagai patokan objektif perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan uji Q1–Q3 untuk menentukan N_min serta menghitung t_ma dan E_ma untuk desain awal 12 komponen.</p>
  <h4>Poin bahasan</h4><p>Evaluasi N_min: pelat dasar (base part, wajib = 1); penutup/penguat atas (terpisah untuk akses kabel/servis menjadi Q3 Ya, wajib = 1); fitur pengikat/isolasi fungsional minimum (1) sehingga ditetapkan N_min = 3 sebagai patokan perbandingan teoretis.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan lembar kerja awal (terverifikasi Python): Pelat dasar (1×[1,95+1,50] = 3,45 s); Braket siku kiri (1×[2,10+2,00] = 4,10 s); Braket siku kanan (1×[2,10+2,00] = 4,10 s); Pelat penguat atas (1×[1,80+1,80] = 3,60 s); Sekrup M5 ×4 (4×[1,80+6,00] = 31,20 s); Ring pegas M5 ×4 (4×[2,15+2,50] = 18,60 s). Total t_ma,awal = 65,05 detik. E_ma,awal = (3 × 3) / 65,05 × 100% = 13,84%. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: (1) verifikasi jumlah kuantitas = 1+1+1+1+4+4 = 12; (2) periksa kembali penjumlahan setiap baris: 3,45 + 4,10 + 4,10 + 3,60 + 31,20 + 18,60 = 65,05 s; (3) identifikasi dua penyumbang waktu terbesar (sekrup 48,0% dan ring pegas 28,6%).</p>
  <h4>Contoh &amp; latihan</h4><p>Berdasarkan urutan Pareto, pengencang (sekrup + ring) menyedot 49,80 detik dari 65,05 detik (76,6% total waktu rakit). Artinya, sasaran utama perombakan haruslah memangkas jumlah pengencang. Latihan: hitung bagaimana perubahan nilai E_ma bila N_min diasumsikan 2 alih-alih 3 (dengan t_ma tetap 65,05 s).</p>
  <h4>Batas Cakupan</h4><p>Angka waktu merupakan estimasi tingkat pengantar yang konsisten untuk membandingkan kondisi sebelum vs sesudah dalam kasus yang sama.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.A–9.D dan Bab 19.A. Digunakan untuk mengukur hasil di Bab 19.D.</p>
  <h4>Kesalahan umum</h4><p>Salah menjumlahkan waktu satuan tanpa mengalikan qty = 4 pada baris sekrup dan ring sehingga hasil t_ma meleset jauh.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Redesain: Lipat Tunggal, Tab-dan-Slot, dan Sekrup Self-Tapping</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kombinasi prinsip konsolidasi DFM/DFA pada struktur braket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang ulang braket dari 12 komponen menjadi 7 komponen yang tetap kuat, mudah dirakit, dan lebih siap menahan getaran.</p>
  <h4>Poin bahasan</h4><p>Komponen redesain (7 bagian): (1) rangka braket lipat tunggal (menggabungkan pelat dasar + siku kiri + siku kanan); (2) pelat penutup berlidah (tab-and-slot); (3) sekrup self-tapping kepala flens M5 (×2, mengganti 4 sekrup + 4 ring); (4) bushing karet peredam getar (×2, peningkatan fungsi isolasi); (5) penjepit kabel snap-in (1).</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan rekayasa penting: pada kasus nyata ini, tim juga menambahkan fungsi peredaman getaran (2 bushing karet) dan penataan kabel (1 klip snap-in) sambil tetap memangkas total komponen dari 12 menjadi 7 dan memangkas waktu rakit lebih dari setengah. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perubahan geometri: (1) gabungkan pelat dasar dan dua braket siku menjadi satu bentangan datar pelat baja tekuk dengan R_in lebih dari atau sama dengan t; (2) ubah dua titik baut sisi belakang penutup menjadi tab selip; (3) ganti dua sekrup depan plus ring pegas menjadi sekrup flens self-tapping; (4) tambahkan lubang aman jarak lebih dari atau sama dengan 2t + R_in untuk bushing.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu rangka lipat tunggal langsung menghapus dua bagian siku sekaligus menghilangkan kesalahan ketidaksejajaran sudut saat pemasangan. Sementara itu, dua bushing karet dipasang mudah di lubang ber-chamfer untuk meningkatkan mutu produk akhir. Latihan: pastikan apakah jarak lubang bushing baru ke garis tekukan sudah memenuhi aturan Bab 13.B.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan pelat tekuk menuntut pengecekan batas tinggi flens dan jarak lubang terhadap garis tekuk (Bab 13.B–13.C).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13.A–13.B, Bab 14.B, dan Bab 15.B–15.D. Dievaluasi kuantitatif pada Bab 19.D.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan pelat dasar dan kedua siku tanpa memeriksa bentangan datar 2D apakah dua sayap tekuk saling bertabrakan.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Kuantitatif Desain Baru (7 Komponen) dan Perbandingan Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan peningkatan efisiensi rakitan secara terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung t_ma,baru, E_ma,baru, selisih waktu detik, serta persentase penghematan terhadap desain awal.</p>
  <h4>Poin bahasan</h4><p>Perhitungan lembar kerja baru (terverifikasi Python): Rangka braket lipat tunggal (1×[1,95+1,50] = 3,45 s); Pelat penutup berlidah (1×[1,80+1,80] = 3,60 s); Sekrup self-tapping M5 ×2 (2×[1,80+4,50] = 12,60 s); Bushing karet peredam ×2 (2×[2,00+2,50] = 9,00 s); Penjepit kabel snap-in (1×[1,50+1,50] = 3,00 s). Total N = 7, t_ma,baru = 31,65 detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan efisiensi (dengan basis pembanding sama N_min = 3): E_ma,baru = (3 × 3) / 31,65 × 100% = 28,44%. Penghematan waktu = 65,05 − 31,65 = 33,40 detik atau penurunan sebesar 51,3%. Jumlah komponen turun dari 12 menjadi 7 (turun 41,7%). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi perbandingan: (1) pastikan jumlah qty = 1+1+2+2+1 = 7; (2) periksa penjumlahan baris: 3,45 + 3,60 + 12,60 + 9,00 + 3,00 = 31,65 s; (3) pastikan konstanta N_min = 3 dipertahankan sama agar perbandingan E_ma adil.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun ditambahkan dua bushing peredam dan satu penjepit kabel yang tadinya tidak ada, penghapusan dua braket siku, dua sekrup, dan empat ring pegas tetap berhasil menaikkan E_ma dari 13,84% menjadi 28,44% (lebih dari dua kali lipat). Latihan: hitung ulang penghematan waktu bila kedua bushing karet ternyata sudah tersedia menyatu dan waktunya menjadi nol.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan mengasumsikan volume produksi cukup untuk memanfaatkan biaya dies tekuk pelat tunggal secara ekonomis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 19.B–19.C. Diuji aspek manufaktur dan risikonya di Bab 19.E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nilai N_min saat menghitung desain revisi sehingga lonjakan E_ma menjadi tidak valid secara perbandingan.</p>
  </details>
  <details>
  <summary><h3>E. Audit Akhir DFM/DFA dan Pelajaran yang Dipetik dari Kasus Braket</h3></summary>
  <p><strong>Catatan:</strong> Menutup studi kasus pertama dengan pemeriksaan risiko manufaktur dan rangkuman kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan verifikasi silang atas potensi masalah pada desain baru (seperti akses perkakas dan kelelahan pelat) sebelum rilis.</p>
  <h4>Poin bahasan</h4><p>Poin audit akhir: akses lurus obeng untuk 2 sekrup depan; radius tekuk R_in lebih dari atau sama dengan t; jarak lubang bushing ke tekuk; penguncian tab penutup agar bebas getar; pencatatan BOM 7 baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan gerbang: Lulus tinjauan DFM/DFA tingkat konsep untuk dilanjutkan ke uji prototipe fisik dan perhitungan estimasi biaya Buku 68. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan akhir: (1) tinjau kembali empat kriteria batas konsolidasi Bab 16.E; (2) periksa arah perakitan top-down tanpa membalik braket; (3) catat pembelajaran utama bagi proyek struktur pelat lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga pelajaran terbesar: (1) sekrup dan ring adalah penyumbang waktu terbesar; (2) mengganti sambungan siku dengan satu lipatan pelat menghapus banyak komponen sekaligus menjaga ketepatan sudut; (3) pengurangan jumlah komponen tidak berarti menurunkan fungsi—bahkan memberi ruang untuk fitur tambahan bernilai seperti peredam getaran. Latihan: tuliskan satu risiko bila braket baru ini dipasang di lingkungan luar ruang lembap.</p>
  <h4>Batas Cakupan</h4><p>Analisis kekuatan beban getaran atau korosi jangka panjang diserahkan ke Buku 65 dan rumpun terkait.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 19.D. Mengantar menuju Studi Kasus 2 pada rakitan pompa kecil di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan tahap uji prototipe fisik setelah perhitungan DFA selesai padahal toleransi celah tab-and-slot perlu divalidasi langsung di bengkel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus 2: Evaluasi Indeks DFA pada Rakitan Pompa Kecil dan Ringkasan Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan metode kuantifikasi DFA secara penuh pada rakitan pompa air kecil berbasis fluida yang menuntut kedap cairan dan kemudahan servis. Seluruh perhitungan diperiksa menggunakan skrip Python sebelum ditutup dengan rangkuman kerangka kerja DFM/DFA terpadu.</p>
  <details>
  <summary><h3>A. Karakteristik Rakitan Pompa Kecil Awal (10 Komponen)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arsitektur awal sebuah pompa fluida kecil dengan tuntutan khusus penyegelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginventarisasi 10 komponen awal beserta syarat fungsional (gerak putar, kedap cairan, dan bongkar-bersih berkala).</p>
  <h4>Poin bahasan</h4><p>Daftar 10 komponen awal: rumah pompa bawah (1), rumah pompa atas (1), impeler (1), gasket cincin-O (1), poros baja (1), sekrup M4 (4), dan klip penahan (1). Total N = 10.</p>
  <h4>Definisi &amp; notasi</h4><p>Tantangan spesifik fluida: berbeda dengan braket kering di Bab 19, desain pompa wajib menjaga kompresi rata pada cincin-O agar tidak bocor sekaligus mudah dibuka saat impeler tersumbat. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur inventarisasi: (1) catat fungsi setiap komponen; (2) pisahkan mana komponen basah yang kontak fluida dan mana pengikat luar; (3) identifikasi potensi kesulitan penanganan cincin-O karet lemas dan pemasangan klip penahan kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Gasket cincin-O karet cenderung melar dan meleset keluar dari alurnya bila ditaruh sebelum rumah atas menekan rapat. Selain itu, klip penahan kecil membutuhkan alat tang khusus saat dirakit di ruang sempit. Latihan: klasifikasikan kesepuluh komponen awal pompa berdasarkan kemudahan pegang dan orientasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain profil sudu hidrodinamika impeler maupun kalkulasi head/debit pompa (ranah Konversi Energi dan Termofluida).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A dan Bab 19. Menjadi dasar analisis awal Bab 20.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan persyaratan kedap fluida dan langsung menghapus gasket cincin-O demi menaikkan indeks DFA di atas kertas.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan N_min dan Perhitungan Indeks DFA Awal Pompa</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tiga pertanyaan eliminasi pada rakitan berfluida serta menghitung skor awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan N_min = 4 secara logis serta menghitung t_ma,awal dan E_ma,awal.</p>
  <h4>Poin bahasan</h4><p>Justifikasi N_min = 4: (1) rumah pompa bawah sebagai base part (wajib = 1); (2) tutup rumah pompa atas harus terpisah untuk akses pembersihan/servis impeler (Q3 Ya menjadi wajib = 1); (3) impeler berputar relatif terhadap rumah (Q1 Ya menjadi wajib = 1); (4) cincin-O harus berbahan elastomer berbeda dari rumah kaku (Q2 Ya menjadi wajib = 1). Poros, sekrup, dan klip dievaluasi sebagai kandidat konsolidasi/eliminasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan lembar kerja awal (terverifikasi Python): Rumah bawah (1×[2,25+1,50] = 3,75 s); Rumah atas (1×[2,25+2,00] = 4,25 s); Impeler (1×[1,80+2,50] = 4,30 s); Gasket cincin-O (1×[3,06+2,50] = 5,56 s); Poros baja (1×[1,50+2,00] = 3,50 s); Sekrup M4 ×4 (4×[1,80+6,00] = 31,20 s); Klip penahan (1×[2,30+3,50] = 5,80 s). Total t_ma,awal = 58,36 detik. E_ma,awal = (3 × 4) / 58,36 × 100% = 20,56%. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan: (1) pastikan qty = 1+1+1+1+1+4+1 = 10; (2) verifikasi penjumlahan baris: 3,75 + 4,25 + 4,30 + 5,56 + 3,50 + 31,20 + 5,80 = 58,36 s; (3) perhatikan bahwa 4 sekrup menyumbang 53,5% total waktu perakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Klip penahan kecil (5,80 s) dan gasket cincin-O yang mudah meleset (5,56 s) masing-masing memakan waktu lebih besar dibandingkan merakit rumah bawah itu sendiri (3,75 s). Latihan: jelaskan alasan mengapa poros baja dalam skenario pompa beban kecil dapat diintegrasikan dengan impeler polimer atau insert-molded.</p>
  <h4>Batas Cakupan</h4><p>Untuk pompa industri bertekanan tinggi atau fluida abrasif berat, pemisahan poros baja dan impeler tetap diperlukan karena alasan kekuatan dan perawatan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.B dan Bab 20.A. Menjadi pembanding bagi hasil revisi di Bab 20.D.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan N_min = 1 pada pompa karena mengabaikan bahwa impeler wajib berputar bebas dan cincin-O membutuhkan material elastomer.</p>
  </details>
  <details>
  <summary><h3>C. Redesain Pompa: Alur Seal Mandiri, Kait Snap-Fit, dan Pengurangan Sekrup</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan strategi DFM cetakan dengan DFA kemudahan rakit pada produk bersegel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang ulang pompa dari 10 komponen menjadi 6 komponen yang tetap rapat dan mudah dibuka untuk servis.</p>
  <h4>Poin bahasan</h4><p>Komponen redesain (6 bagian): (1) rumah pompa bawah bertulang (draft angle seragam, alur duduk cincin-O mandiri yang menjepit ringan agar tak mudah meleset); (2) tutup pompa berkait snap-fit di satu sisi; (3) impeler terintegrasi poros (menghapus poros terpisah dan klip penahan); (4) seal cincin-O beralur mandiri; (5) sekrup pengunci servis M4 self-tapping (×2, di sisi depan berseberangan kait).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip penyegelan aman: kombinasi dua kait penahan di belakang dan dua sekrup servis di depan tetap menjaga tekanan jepit merata pada tutup pompa bertekanan rendah tanpa kehilangan kemudahan pembersihan berkala. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain: (1) pastikan rumah bawah dan tutup memiliki dinding seragam ber-draft dan rusuk luar tipis; (2) cetak alur penahan sedikit meruncing (dovetail ringan/pinch tab) untuk menahan cincin-O saat pemasangan vertikal; (3) integrasikan bentuk poros ke impeler dengan chamfer ujung masuk; (4) hilangkan klip penahan luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memangkas klip penahan serta dua dari empat sekrup, operator cukup menjatuhkan impeler dari atas, menekan cincin-O ke alur mandiri, mengaitkan sisi belakang tutup, dan mengencangkan dua sekrup depan tanpa membalik pompa. Latihan: sketsa posisi dua kait belakang dan dua sekrup depan terhadap keliling lingkaran cincin-O agar kompresi tetap rata.</p>
  <h4>Batas Cakupan</h4><p>Jika pompa dioperasikan pada tekanan tinggi yang melengkungkan tutup di sisi kait, jumlah baut keliling harus dievaluasi ulang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.A–11.C, Bab 15.D, dan Bab 20.B. Dievaluasi pada Bab 20.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hanya satu sekrup di satu sisi tutup melingkar yang menyebabkan tekanan segel cincin-O timpang dan memicu rembesan air.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Indeks DFA Desain Baru Pompa (6 Komponen) dan Analisis Hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengukur secara tepat lompatan efisiensi perakitan pompa sesudah redesain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung t_ma,baru, E_ma,baru, penghematan detik, serta persentase peningkatan efisiensi dibandingkan desain awal.</p>
  <h4>Poin bahasan</h4><p>Perhitungan lembar kerja baru (terverifikasi Python): Rumah bawah bertulang (1×[2,10+1,50] = 3,60 s); Tutup pompa kait snap-fit (1×[1,95+2,00] = 3,95 s); Impeler terintegrasi poros (1×[1,50+2,00] = 3,50 s); Seal cincin-O alur mandiri (1×[2,25+2,00] = 4,25 s); Sekrup pengunci servis M4 ×2 (2×[1,80+4,50] = 12,60 s). Total N = 6, t_ma,baru = 27,90 detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan efisiensi (dengan basis sama N_min = 4): E_ma,baru = (3 × 4) / 27,90 × 100% = 43,01%. Penghematan waktu = 58,36 − 27,90 = 30,46 detik atau turun 52,2%. Jumlah komponen berkurang dari 10 menjadi 6 (turun 40,0%). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) pastikan qty = 1+1+1+1+2 = 6; (2) periksa penjumlahan baris: 3,60 + 3,95 + 3,50 + 4,25 + 12,60 = 27,90 s; (3) bandingkan rasio lonjakan E_ma: dari 20,56% ke 43,01% (+22,45 poin persentase).</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan bahwa pengurangan waktu penanganan cincin-O dari 3,06 s ke 2,25 s dan insersi dari 2,50 s ke 2,00 s berkat alur mandiri menyumbang penghematan kecil tetapi bermakna (1,31 s), sedangkan eliminasi 2 sekrup dan 1 klip penahan menyumbang penghematan terbesar (24,40 s). Latihan: hitung ulang E_ma jika keempat sekrup dipertahankan utuh tetapi perubahan lain tetap diterapkan.</p>
  <h4>Batas Cakupan</h4><p>Skor 43,01% menunjukkan arsitektur perakitan yang sangat ramping untuk produk bersegel fluida tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 20.B–20.C. Ditutup dengan perbandingan dua studi kasus di Bab 20.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selesainya perhitungan indeks DFA berarti pompa siap diproduksi massal tanpa melalui uji tekan kebocoran dan uji umur pakai.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Lintas Studi Kasus: Braket Kering vs Pompa Bersegel</h3></summary>
  <p><strong>Catatan:</strong> Mengasah kepekaan membaca perbedaan kendala desain antara komponen struktur dan komponen fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil, pemicu utama, dan batasan wajib pada Studi Kasus 1 (Bab 19) dan Studi Kasus 2 (Bab 20).</p>
  <h4>Poin bahasan</h4><p>Ringkasan angka terverifikasi: Braket (Bab 19): 12 menjadi 7 komponen (−41,7%), t_ma 65,05 menjadi 31,65 s (−51,3%), E_ma 13,84% menjadi 28,44% (N_min = 3). Pompa (Bab 20): 10 menjadi 6 komponen (−40,0%), t_ma 58,36 menjadi 27,90 s (−52,2%), E_ma 20,56% menjadi 43,01% (N_min = 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Pelajaran utama perbandingan: walaupun profil produk berbeda jauh (lembaran logam kering vs molding plastik bersegel fluida), pola penghematan terbesar ternyata seragam: memangkas pengencang berlebih, menambahkan fitur panduan/alur mandiri, dan menjaga arah perakitan dari atas ke bawah. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sintesis: (1) bandingkan penggerak utama penghematan di kedua kasus; (2) catat kendala unik yang mencegah penurunan N hingga menyentuh N_min (bushing peredam pada braket, 2 sekrup servis pada pompa); (3) terapkan logika serupa saat mengevaluasi produk nyata pembaca.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus braket, kita rela mempertahankan dua bushing karet tambahan demi meredam getaran. Pada kasus pompa, kita mempertahankan dua sekrup servis demi keamanan segel dan kemudahan perawatan. Latihan: tuliskan satu strategi konsolidasi yang sukses di Bab 19 tetapi berisiko bila dipaksakan mentah pada pompa di Bab 20.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini bertujuan mendidik penalaran desain, bukan membandingkan harga jual kedua jenis produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 19.D dan Bab 20.D. Mengantar menuju penutup terpadu di Bab 20.F.</p>
  <h4>Kesalahan umum</h4><p>Memaksa target E_ma pompa disamakan dengan produk sekali pakai tanpa memedulikan kewajiban bongkar-bersih.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Alur Kerja Terpadu DFM/DFA untuk Proyek Nyata</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta jalan ringkas dari sketsa awal hingga kesiapan masuk ke analisis biaya (Buku 68).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan siklus tujuh langkah DFM/DFA lengkap untuk setiap proyek perancangan produk mekanis baru.</p>
  <h4>Poin bahasan</h4><p>Tujuh langkah terpadu: (1) Tetapkan fungsi, volume, dan batas servis; (2) Jalankan DFA awal (uji Q1–Q3 &amp; lembar kerja E_ma); (3) Konsolidasi komponen &amp; kurangi sekrup tanpa melanggar batas servis; (4) Pilih keluarga proses kandidat paling selaras; (5) Terapkan aturan DFM spesifik proses &amp; toleransi IT rasional; (6) Tambah poka-yoke bentuk, chamfer, dan akses perkakas; (7) Audit dengan daftar periksa Bab 18 dan serahkan BOM ramping ke Buku 68.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi dalam seri *Metodologi Perancangan Produk*: meneruskan pemilihan material dasar dari Buku 63, menyerahkan arsitektur manufaktur/rakitan bersih ke Buku 65 (DfX keandalan/lingkungan/keamanan) dan Buku 68 (estimasi biaya dan value engineering). (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011, Bab 3; Bralla, 1999.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penerapan proyek: gunakan ketujuh langkah di atas sebagai siklus iteratif ringkas pada tiap tinjauan konsep dan tinjauan desain detail sebelum pengadaan perkakas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam proyek rancang bangun meja uji atau produk konsumen skala kecil, menghabiskan satu hari kerja di awal untuk menjalankan siklus 7 langkah ini sering kali memangkas separuh jumlah komponen dan mencegah revisi bengkel yang mahal. Latihan penutup: pilih satu perangkat mekanis sederhana di sekitar Anda, susun daftar komponennya, dan jalankan minimal langkah 1–4 pada selembar kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman mesin produksi (Teknik Produksi) maupun rincian biaya akuntansi (Buku 68).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: seluruh Bab 1–20. Menutup seluruh cakupan *Dirancang Agar Mudah Dibuat: DFM dan DFA*.</p>
  <h4>Kesalahan umum</h4><p>Menganggap langkah 1–7 hanya berlaku bagi perusahaan manufaktur raksasa padahal prinsip paling dasar (pengurangan baut, toleransi wajar, dan simetri) sangat berguna bahkan pada proyek prototipe satu unit.</p>
  </details>
</details>

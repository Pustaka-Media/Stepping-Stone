<h1>Biaya di Atas Kertas: Estimasi Biaya dan Value Engineering</h1>

<h2>Daftar Bab Buku 68</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas estimasi biaya manufaktur dan <em>value engineering</em> dalam konteks perancangan produk mekanis: komponen biaya produk (material, proses, perakitan, overhead, dan margin vs markup); estimasi tahap konsep (analog, parametrik aturan pangkat 0,6, dan COTS); estimasi tahap detail (<em>bottom-up costing</em> dari BOM); amortisasi perkakas/cetakan dan volume titik impas (<em>break-even volume</em>); jebakan harga material per kilogram; <em>Value Engineering</em> (VE), perumusan fungsi dua kata (kata kerja aktif–kata benda terukur), pemisahan fungsi dasar dan sekunder, diagram <em>Function Analysis System Technique</em> (FAST) tingkat pengantar, serta Indeks Nilai (<em>Value Index</em>); <em>target costing</em> dan penutupan kesenjangan biaya (<em>cost gap</em>) tanpa mengorbankan fungsi; <em>trade-off</em> performa terhadap biaya, biaya tersembunyi garansi/<em>rework</em>, biaya kemasan/pengiriman, biaya energi pakai (TCO sederhana), analisis sensitivitas harga bahan baku, diskusi <em>should-cost</em> dengan pemasok, jembatan DFM/DFA Buku 64 ke pohon biaya pompa kecil, studi kasus VE bor tangan, serta dokumentasi asumsi estimasi. Buku ini TIDAK membahas akuntansi biaya PSAK/buku besar, sistem ERP, <em>value stream mapping</em> (rumpun Manajemen Operasi Manufaktur), analisis investasi diskonto/NPV (cabang Matematika Keuangan di bidang 01), pemilihan material Ashby terperinci (milik Buku 63), maupun detail geometri DFM/DFA (milik Buku 64).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>Ulrich, K. T., Eppinger, S. D., &amp; Yang, M. C. (2020).</strong> <em>Product Design and Development</em> (Edisi ke-7). New York: McGraw-Hill Education. (Rujukan utama Bab 13 tentang struktur biaya manufaktur, estimasi biaya komponen/perakitan/overhead, <em>target costing</em>, dan analisis volume.)</li>
  <li><strong>Miles, L. D. (1972).</strong> <em>Techniques of Value Analysis and Engineering</em> (Edisi ke-2). New York: McGraw-Hill. (Karya primer <em>Value Analysis / Value Engineering</em>, empat jenis nilai, pemetaan fungsi kata kerja–kata benda, serta pemisahan fungsi dasar dan sekunder.)</li>
  <li><strong>SAVE International. (2020).</strong> <em>Value Methodology Standard.</em> Mount Royal, NJ: SAVE International. (Standar resmi enam tahap <em>Job Plan</em> Metodologi Nilai dan diagram <em>Function Analysis System Technique</em> / FAST.)</li>
  <li><strong>Boothroyd, G., Dewhurst, P., &amp; Knight, W. A. (2011).</strong> <em>Product Design for Manufacture and Assembly</em> (Edisi ke-3). Boca Raton, FL: CRC Press. (Rujukan biaya pemrosesan, waktu perakitan sebagai masukan biaya, amortisasi perkakas, dan integrasi hasil DFM/DFA Buku 64.)</li>
</ul>

<details>
<summary><h2>Bab 1: Komponen Biaya Produk: Material, Proses, Perakitan, Overhead, dan Margin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur dasar biaya manufaktur satu unit produk mekanis hingga menjadi harga jual. Pembahasan difokuskan pada kacamata perancang produk untuk memahami ke mana uang mengalir, tanpa memasuki akuntansi biaya buku besar atau sistem ERP.</p>
  <details>
  <summary><h3>A. Anatomi Biaya Langsung dan Biaya Tidak Langsung Produk</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan elemen biaya yang dapat ditelusuri langsung ke satu unit produk dari biaya bersama pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan biaya material, biaya proses mesin, biaya tenaga kerja perakitan, serta overhead pabrik pada sebuah struktur produk.</p>
  <h4>Poin bahasan</h4><p>Biaya bahan baku langsung (material); biaya pemrosesan komponen; biaya tenaga kerja perakitan; overhead pabrik; perbedaan biaya tetap dan biaya variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya produksi (COGS) = Biaya Langsung (Material + Proses + Perakitan) + Overhead Pabrik (Ulrich, Eppinger, &amp; Yang, 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengelompokan: (1) catat setiap bahan yang terpasang di produk sebagai biaya material; (2) catat jam mesin sebagai biaya proses; (3) catat waktu kerja operator sebagai biaya perakitan; (4) tambahkan alokasi overhead pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu rakitan ilustratif dengan material Rp 45.000, proses Rp 30.000, dan perakitan Rp 15.000, biaya langsungnya adalah Rp 90.000. Jika overhead ditetapkan 20% dari biaya langsung (Rp 18.000), maka biaya produksi total (COGS) menjadi Rp 108.000 per unit. Latihan: kelompokkan enam pos pengeluaran bengkel bubut ke dalam biaya langsung dan overhead.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar pelaporan akuntansi keuangan PSAK maupun pembebanan biaya departemen penjualan.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi perhitungan seluruh bab dalam buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan biaya bahan baku langsung dengan total biaya produksi sehingga harga jual ditetapkan terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Margin Kotor terhadap Harga Jual dan Markup terhadap Biaya</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan hitung klasik antara persentase margin dan persentase markup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung harga jual yang benar dari target margin maupun target markup serta membandingkan selisih hasilnya.</p>
  <h4>Poin bahasan</h4><p>Margin kotor (persentase terhadap harga jual); markup (persentase terhadap biaya produksi); risiko salah hitung harga penawaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika target margin m dihitung dari harga jual P: P = COGS / (1 − m). Jika markup k dihitung dari biaya produksi: P = COGS × (1 + k) (Ulrich et al., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) pastikan apakah manajemen menyebut 'margin 25%' atau 'markup 25%'; (2) gunakan rumus pembagi (1 − m) untuk margin; (3) periksa kembali (P − COGS) / P agar sama dengan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk COGS = Rp 108.000, harga dengan margin 25% adalah Rp 108.000 / 0,75 = Rp 144.000 (laba Rp 36.000, tepat 25% dari Rp 144.000). Sebaliknya, markup 25% menghasilkan Rp 108.000 × 1,25 = Rp 135.000 (laba hanya Rp 27.000 atau 20,0% margin). Latihan: hitung harga jual untuk COGS Rp 80.000 dengan margin 30%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pajak pertambahan nilai (PPN), diskon distributor bertingkat, maupun strategi penetapan harga pemasaran.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A. Dipakai langsung saat menetapkan target biaya di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan biaya produksi dengan 1,25 ketika target perusahaan sebenarnya adalah margin kotor 25% dari harga jual.</p>
  </details>
  <details>
  <summary><h3>C. Biaya Material: Berat Bersih, Berat Kotor, dan Sisa Potongan (Scrap)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan selisih antara berat produk jadi di CAD dengan berat bahan baku yang harus dibeli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya material efektif dengan memasukkan faktor sisa potongan (scrap) dan nilai jual kembali geram.</p>
  <h4>Poin bahasan</h4><p>Berat bersih (net weight) vs berat beli (gross weight); rasio scrap pada potong laser dan pembubutan; pemanfaatan bahan daur ulang (regrind) pada plastik.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya material efektif = (m_kotor × harga_bahan) − (m_scrap × nilai_jual_scrap), dengan m_kotor selalu lebih besar atau sama dengan m_bersih (Boothroyd, Dewhurst, &amp; Knight, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) ambil massa jadi dari model CAD; (2) tambahkan cadangan potongan tepi, kerf laser, atau runner cetak injeksi; (3) kalikan harga beli per kilogram; (4) kurangkan nilai jual kembali limbah logam jika signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat baja jadi seberat 2,0 kg dipotong dari lembaran dengan efisiensi sarang 75%, sehingga massa kotor yang dibeli adalah 2,0 / 0,75 = 2,67 kg. Perbedaan 0,67 kg tersebut nyata membebani biaya unit. Latihan: jelaskan mengapa komponen aluminium frais berongga memiliki biaya scrap lebih besar daripada komponen cor near-net-shape.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fluktuasi kontrak komoditas logam berjangka (sensitivitas dibahas pada Bab 17).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A. Berhubungan erat dengan jebakan harga per kg di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung massa model CAD dengan harga baja per kilogram tanpa memasukkan limbah pemotongan atau penyisihan dudukan ragum.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Pemrosesan dan Biaya Perakitan sebagai Fungsi Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan waktu siklus mesin dan waktu rakit operator dengan angka rupiah per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi biaya proses dan perakitan sederhana berdasarkan tarif jam mesin dan tarif upah perakitan.</p>
  <h4>Poin bahasan</h4><p>Waktu siklus (cycle time); tarif jam mesin (machine hour rate); waktu setelan (setup time) dibagi ukuran batch; waktu perakitan manual t_ma.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya proses per unit = [(t_setup / N_batch) + t_siklus] × tarif_mesin; biaya perakitan = t_ma × tarif_operator (Boothroyd et al., 2011, Bab 1 &amp; 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: (1) konversi waktu siklus detik menjadi jam atau gunakan tarif per detik; (2) sebarkan biaya setelan ke jumlah unit dalam satu batch produksi; (3) gunakan t_ma hasil analisis DFA Buku 64 untuk komponen perakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tarif operator rakit adalah Rp 54.000/jam (Rp 15/detik), maka pemangkasan waktu perakitan dari 60 detik menjadi 30 detik menghemat Rp 450 per unit. Pada 50.000 unit/tahun, penghematan langsungnya mencapai Rp 22,5 juta/tahun. Latihan: hitung biaya setelan per unit bila waktu setup 2 jam (tarif Rp 150.000/jam) dijalankan untuk batch 50 unit vs 1.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan antrean pabrik atau penyeimbangan lini produksi kompleks.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A. Langsung terhubung dengan hasil DFA Buku 64 pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghitung biaya produksi per unit hanya dari waktu potong saat mesin menyala tanpa memperhitungkan waktu setelan awal pada batch kecil.</p>
  </details>
  <details>
  <summary><h3>E. Overhead Pabrik: Apa yang Tercakup dan Cara Mengalokasikannya Secara Wajar</h3></summary>
  <p><strong>Catatan:</strong> Memahami komponen biaya bersama pabrik seperti listrik, sewa, perawatan mesin, dan supervisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari salah alokasi overhead yang terlalu tinggi pada komponen otomatis atau terlalu rendah pada komponen padat karya.</p>
  <h4>Poin bahasan</h4><p>Overhead tetap dan variabel; alokasi persentase biaya langsung (burden rate); keterbatasan alokasi seragam pada pabrik multi-proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Overhead alokasi sederhana = k_oh × biaya_langsung; angka k_oh bervariasi sangat lebar antara bengkel kecil dan pabrik berstandar mutu tinggi (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kehati-hatian: (1) tanyakan kepada bagian produksi atau pemasok dasar alokasi overhead mereka; (2) gunakan angka persentase yang konsisten saat membandingkan dua desain; (3) pisahkan biaya perkakas khusus (tooling) dari overhead umum.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen sederhana dari mesin otomatis tidak layak dibebani overhead supervisi manual yang sama besar dengan komponen yang membutuhkan inspeksi tangan satu per satu. Sebagai ilustrasi, untuk dua komponen berbiaya langsung Rp 50.000, jalur otomatis (k_oh = 15%) menghasilkan overhead Rp 7.500 (total Rp 57.500), sedangkan jalur manual intensif (k_oh = 35%) menghasilkan overhead Rp 17.500 (total Rp 67.500). Latihan: sebutkan empat pos biaya yang masuk dalam overhead sebuah bengkel manufaktur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Activity-Based Costing (ABC) korporat secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A–1.D. Menutup pengenalan komponen biaya sebelum masuk ke estimasi tahap konsep (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Mencampur biaya investasi cetakan injeksi (tooling) ke dalam persentase overhead tahunan sehingga volume produksi rendah terlihat murah semu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Estimasi Biaya Tahap Konsep: Metode Analog dan Parametrik Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali perancang dengan metode taksiran cepat saat gambar detail belum tersedia. Fokusnya adalah rentang kewajaran biaya (order-of-magnitude) untuk menyaring alternatif konsep produk sejak dini.</p>
  <details>
  <summary><h3>A. Mengapa Estimasi Konsep Lebih Menentukan daripada Akurasi Desimal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran taksiran kasar dalam mengunci anggaran konsep produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tujuan ketelitian taksiran konsep (kisaran ±20%–30%) dari estimasi detail penawaran harga (±5%–10%).</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian estimasi awal; biaya terkunci pada tahap konsep; bahaya kelumpuhan analisis (analysis paralysis) bila menuntut akurasi semu terlalu dini.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi tahap konsep berfokus pada perbandingan relatif antar-kandidat konsep, bukan untuk mencetak angka kontrak pembelian final (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi awal: (1) tetapkan rentang bawah, tengah, dan atas untuk setiap konsep; (2) singkirkan konsep yang bahkan batas bawahnya melampaui anggaran pasar; (3) lanjutkan riset detail hanya pada konsep pemenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika merancang pengering tangan, dua konsep (rangka aluminium cor vs cangkang ABS cetak) dapat dibanding kasar sebelum CAD selesai penuh. Selisih biaya perkakas sudah cukup jelas mengarahkan pilihan sesuai target volume. Latihan: jelaskan mengapa menaksir biaya komponen dengan ketelitian hingga ratusan rupiah pada tahap sketsa justru menyesatkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak digunakan sebagai dasar penandatanganan kontrak pemasok.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A. Mengawali metode analog (Bab 2.B) dan parametrik (Bab 2.C).</p>
  <h4>Kesalahan umum</h4><p>Menyajikan angka estimasi konsep tunggal tanpa rentang ketidakpastian sehingga manajemen mengira angka tersebut sudah pasti.</p>
  </details>
  <details>
  <summary><h3>B. Metode Analog: Membandingkan dengan Produk Pembanding yang Sudah Ada</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan data historis produk sejenis sebagai patokan biaya tercepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan biaya produk acuan terhadap perbedaan ukuran, fitur, atau volume produk baru.</p>
  <h4>Poin bahasan</h4><p>Produk pembanding (benchmark product); faktor penyesuaian fitur (tambah/kurang); koreksi inflasi atau kurs mata uang secara wajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya produk baru ≈ Biaya produk acuan + ΔBiaya fitur tambahan − ΔBiaya fitur yang dihapus (Ulrich et al., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi analog: (1) pilih 1–2 produk serupa dari katalog internal atau pasar; (2) catat kesamaan utama (fungsi, material, volume); (3) susun daftar perbedaan fitur; (4) berikan estimasi selisih rupiah untuk tiap perbedaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika perusahaan sudah membuat pompa air 100 W dengan biaya Rp 120.000, lalu ingin membuat versi 150 W dengan sakelar tahan air tambahan, biaya awal dapat ditaksir dari Rp 120.000 ditambah selisih motor lebih besar (+Rp 25.000) dan sakelar tahan air (+Rp 8.000), menghasilkan estimasi akhir Rp 153.000/unit. Latihan: pilih satu produk rumah tangga dan susun daftar penyesuaian untuk versi mini berdaya setengahnya.</p>
  <h4>Batas Cakupan</h4><p>Akurasi sangat bergantung pada kemiripan teknologi dan tahun data produk acuan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.A. Berpasangan dengan metode parametrik di Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan produk pembanding yang berbeda proses manufaktur secara radikal (misalnya membandingkan rangka las dengan rangka injeksi plastik).</p>
  </details>
  <details>
  <summary><h3>C. Metode Parametrik Sederhana dan Aturan Pangkat 0,6</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan estimasi cepat berdasarkan parameter fisik dominan (massa, daya, luas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan perubahan biaya akibat perubahan ukuran/kapasitas menggunakan hubungan penskalaan non-linear.</p>
  <h4>Poin bahasan</h4><p>Variabel penggerak biaya (cost driver parameter); aturan pangkat 0,6 (six-tenths rule) untuk peralatan proses dan bejana/tangki.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus penskalaan kapasitas/massa: C₂ = C₁ × (W₂ / W₁)^n, dengan eksponen n umumnya berkisar 0,5–0,7 (nilai klasik 0,6 untuk peralatan teknis sejenis; tidak linear n = 1). (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penggunaan: (1) pastikan teknologi dan material antara ukuran 1 dan 2 sama; (2) tentukan parameter dominan W (misalnya massa baja atau kapasitas liter); (3) hitung rasio (W₂/W₁)^0,6; (4) nyatakan hasil sebagai estimasi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bejana baja tahan karat berkapasitas/massa referensi W₁ = 10 kg memiliki biaya pembuatan C₁ = Rp 1.500.000. Untuk versi lebih besar W₂ = 20 kg dengan teknologi sama, aturan pangkat 0,6 memberi C₂ = 1.500.000 × (20/10)^0,6 = Rp 2.273.575 (jauh lebih realistis daripada estimasi linear Rp 3.000.000 karena biaya setelan dan pengelasan tidak ikut berlipat ganda penuh). Latihan: hitung taksiran biaya bila massa naik dari 10 kg menjadi 30 kg dengan n = 0,6.</p>
  <h4>Batas Cakupan</h4><p>Aturan 0,6 tidak berlaku jika lonjakan ukuran memaksa perpindahan proses manufaktur atau kelas mesin yang sama sekali baru.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.A–2.B. Dilanjutkan dengan metode berbasis daftar proses di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstrapolasi sepuluh kali lipat ukuran menggunakan eksponen 0,6 tanpa memeriksa apakah bahan baku tetap tersedia dalam lembaran standar.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Cepat Berbasis Kelompok Komponen (Beli Jadi vs Buatan Sendiri)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan penaksiran dengan memisahkan item katalog pasar (COTS) dari komponen kustom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun struktur estimasi awal yang memisahkan harga pasar komponen siap beli dan taksiran kasar komponen kustom.</p>
  <h4>Poin bahasan</h4><p>Komponen COTS (motor listrik, bantalan, baut, sakelar standar); komponen kustom (cangkang cetak, poros bubut, pelat tekuk).</p>
  <h4>Definisi &amp; notasi</h4><p>Total estimasi konsep = Σ harga_COTS + Σ estimasi_komponen_kustom + estimasi_perakitan (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) beri harga katalog atau pasar daring aktual untuk seluruh komponen standar; (2) fokuskan usaha estimasi hanya pada 3–5 komponen kustom paling besar; (3) tambahkan persentase cadangan ketidakpastian (contingency) sekitar 10%–15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam desain bor tangan, motor DC, bantalan bola, chuck, dan kabel daya bisa langsung dicari harga pasar grosirnya. Upaya perhitungan teknis cukup diarahkan pada rumah plastik dan roda gigi kustom. Latihan: pisahkan komponen sebuah kipas angin meja ke dalam kelompok COTS dan komponen kustom.</p>
  <h4>Batas Cakupan</h4><p>Harga pasar eceran selalu lebih tinggi dari harga pembelian grosir volume pabrik; gunakan faktor koreksi yang konsisten.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.A. Menyiapkan kerangka menuju estimasi detail BOM pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu menghitung biaya pembuatan mur dan sekrup M5 dari nol padahal item tersebut selalu dibeli sebagai barang katalog.</p>
  </details>
  <details>
  <summary><h3>E. Menyajikan Rentang Estimasi Konsep untuk Pengambilan Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Mengomunikasikan hasil taksiran secara jujur kepada pemangku kepentingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan konsep lengkap dengan nilai dasar, rentang atas/bawah, dan asumsi utama.</p>
  <h4>Poin bahasan</h4><p>Rentang optimis–moderat–pesimis; asumsi volume produksi tahunan; asumsi harga material dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Transparansi asumsi lebih penting daripada ketepatan semu; setiap angka estimasi konsep wajib disertai catatan 'berdasarkan volume X unit/tahun'. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyajian: (1) buat tabel ringkas berdampingan antara Konsep A, B, dan C; (2) cantumkan asumsi volume dan material di bawah tabel; (3) soroti konsep mana yang masih berada di bawah batas biaya target.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel menampilkan Konsep A (COGS Rp 110.000 ± 20%, tooling Rp 15 juta) dan Konsep B (COGS Rp 72.000 ± 20%, tooling Rp 180 juta). Manajemen dapat langsung menilai kelayakan modal awal terhadap volume pasar. Latihan: buat kerangka tabel tiga baris untuk membandingkan dua ide rangka sepeda listrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis arus kas atau nilai sekarang bersih (NPV) cabang Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.B–2.D. Menutup estimasi tahap konsep sebelum masuk ke estimasi detail (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan asumsi volume dan langsung melaporkan satu angka biaya satuan bulat dalam rapat pimpinan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Estimasi Biaya Tahap Detail dari Gambar Kerja dan Daftar Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penyusunan estimasi biaya dari bawah ke atas (bottom-up costing) saat gambar teknik, material, dan urutan proses setiap komponen sudah ditetapkan.</p>
  <details>
  <summary><h3>A. Pendekatan Bottom-Up Costing dari Bill of Materials (BOM) Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membangun total biaya produk dengan menjumlahkan biaya setiap komponen dan sub-rakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pohon biaya (cost tree) terstruktur yang diturunkan langsung dari BOM berjenjang.</p>
  <h4>Poin bahasan</h4><p>BOM berjenjang (level 0 produk akhir, level 1 sub-rakitan, level 2 komponen); perhitungan biaya dari tingkat terbawah naik ke atas.</p>
  <h4>Definisi &amp; notasi</h4><p>COGS_produk = Σ [qty_i × (biaya_mat_i + biaya_proses_i)] + biaya_perakitan_akhir + overhead (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) konfirmasi setiap baris BOM memiliki material, massa, dan proses utama; (2) hitung biaya per baris untuk 1 unit produk; (3) jumlahkan naik ke tingkat sub-rakitan; (4) periksa apakah ada item kecil (lem, gemuk, sekrup) yang tertinggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pohon biaya rakitan pompa kecil di Bab 19 memisahkan rumah bawah, tutup, impeler, cincin-O, dan sekrup sehingga kontribusi rupiah tiap item terlihat jelas untuk dievaluasi. Latihan: susun hierarki level 0–2 untuk sebuah senter genggam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitur konfigurasi BOM otomatis di perangkat lunak PLM/ERP.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A dan Bab 2.D. Diperdalam per komponen pada Bab 3.B–3.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung biaya sub-rakitan dua kali (double counting) dengan menjumlahkan baris induk sekaligus anak-anak komponennya.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Biaya Komponen Permesinan (Bubut dan Frais)</h3></summary>
  <p><strong>Catatan:</strong> Menaksir beban mesin berdasarkan volume buangan material dan waktu setelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan biaya satu komponen bubut/frais dari blok stok bahan, waktu pemotongan kasar-halus, dan pembagian waktu setup.</p>
  <h4>Poin bahasan</h4><p>Biaya stok bahan baku; waktu setup (pemasangan ragum, penentuan nol, ganti pahat); waktu siklus potong; biaya operasi deburring dan inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya permesinan = biaya_stok + [(t_setup / N_batch) + t_potong + t_bongkar_pasang] × tarif_jam_mesin (Boothroyd et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tentukan ukuran stok awal sesuai katalog standar; (2) taksir waktu setup total untuk satu batch; (3) taksir waktu potong dari fitur dan toleransi; (4) tambahkan waktu bongkar-pasang benda kerja di ragum.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila stok aluminium bernilai Rp 22.000, waktu potong 6 menit (0,1 jam × Rp 150.000/jam = Rp 15.000), dan waktu setup 30 menit (Rp 75.000) dibagi batch 50 unit (Rp 1.500/unit), maka biaya komponennya sekitar Rp 38.500/unit. Latihan: hitung ulang biaya per unit jika batch produksi turun dari 50 unit menjadi 5 unit saja.</p>
  <h4>Batas Cakupan</h4><p>Tarif jam mesin bersifat ilustratif; gunakan tarif aktual bengkel atau penawaran pemasok setempat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.D dan Bab 3.A. Terhubung dengan Bab 5 (volume produksi).</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung biaya waktu bongkar-pasang benda kerja dan waktu pergantian sisi pencekaman pada komponen multi-setelan.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Biaya Komponen Cetak Injeksi Plastik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan elemen biaya per tembakan (shot) pada mesin molding injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana massa resin, jumlah rongga cetakan (cavity), waktu pendinginan, dan biaya mold membentuk biaya per unit.</p>
  <h4>Poin bahasan</h4><p>Massa resin (part + runner); harga resin per kg; jumlah rongga cetakan (n_cav); waktu siklus injeksi; tarif mesin injeksi berdasarkan gaya jepit (tonase).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya variabel per unit ≈ (massa_efektif × harga_resin) + [(t_siklus / n_cav) × tarif_mesin_per_detik]; amortisasi mold dihitung terpisah pada Bab 4 (Boothroyd et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) peroleh volume/massa bagian dari CAD dan kalikan densitas polimer; (2) taksir waktu siklus (sangat dipengaruhi dinding paling tebal); (3) bagi biaya waktu siklus dengan jumlah cavity mold; (4) tambahkan amortisasi mold sesuai volume total.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tutup plastik 50 g dengan harga resin Rp 30.000/kg memiliki biaya bahan Rp 1.500. Jika waktu siklus 25 detik pada cetakan 2-cavity (12,5 detik/unit) dan tarif mesin Rp 100/detik, biaya prosesnya Rp 1.250/unit (total variabel Rp 2.750/unit sebelum amortisasi mold). Latihan: jelaskan efek terhadap biaya proses bila dinding tebal dipangkas sehingga waktu siklus turun dari 25 detik menjadi 18 detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan mesin berdasarkan kalkulasi tekanan injeksi moldflow.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.C dan Bab 3.A. Terhubung erat dengan DFM ketebalan dinding (Buku 64).</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah jumlah cavity dari 1 menjadi 8 selalu termurah tanpa memeriksa apakah volume penjualan sanggup menutupi lonjakan harga cetakan.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Biaya Komponen Lembaran Logam dan Pengelasan</h3></summary>
  <p><strong>Catatan:</strong> Menaksir biaya dari pola bentangan datar, panjang potong, jumlah tekukan, dan panjang las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan biaya komponen potong laser/punch, tekuk press brake, serta las sambungan.</p>
  <h4>Poin bahasan</h4><p>Luas bentangan datar (nesting); biaya potong per meter; biaya per langkah tekuk; biaya las dan gerinda pembersih bekas las.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya lembaran = biaya_pelat_kotor + (panjang_potong × tarif_potong) + (n_tekuk × tarif_tekuk) + biaya_finishing (cat/anodizing) (Boothroyd et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) buka bentangan datar di CAD untuk mendapat luas dan panjang kontur total; (2) hitung jumlah tekukan yang memerlukan perubahan arah; (3) tambahkan biaya pelapisan cat atau elektroplating bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua braket siku (pelat kotor Rp 14.000 + potong Rp 8.000 + 4 tekuk × Rp 1.500 + las dan gerinda Rp 10.000 = Rp 38.000) dibanding satu braket lipat tunggal (pelat kotor Rp 13.000 + potong Rp 6.000 + 2 tekuk × Rp 1.500 + las Rp 0 = Rp 22.000) menunjukkan penghematan langsung Rp 16.000/unit sekaligus menghapus operasi gerinda las. Latihan: identifikasi faktor utama yang membuat biaya potong laser meningkat tajam pada desain berlubang dekoratif sangat banyak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya konstruksi die progresif kecepatan sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.A. Terhubung ke studi kasus braket Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung biaya luas bersih pelat tanpa memasukkan waktu penembusan awal laser (piercing) pada puluhan lubang kecil.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Silang Estimasi Detail terhadap Penawaran Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perhitungan internal tetap berpijak pada realitas pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil estimasi bottom-up dengan minimal dua penawaran pemasok (RFQ) dan melacak sumber selisih terbesar.</p>
  <h4>Poin bahasan</h4><p>Request for Quotation (RFQ); perbedaan asumsi material, toleransi, atau volume; biaya pengepakan dan pengiriman dari pemasok.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika selisih estimasi internal dan penawaran pemasok melebihi sekitar 15%–20%, periksa apakah ada syarat toleransi/finishing pada gambar yang menaikkan harga di luar dugaan. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur rekonsiliasi: (1) minta pemasok memisahkan biaya perkakas dari biaya satuan; (2) bandingkan asumsi waktu siklus dan grade material; (3) perbarui basis data tarif internal agar estimasi proyek berikutnya makin akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Penawaran bengkel ternyata 35% lebih tinggi dari taksiran awal karena catatan blok judul gambar mencantumkan toleransi umum ±0,02 mm. Setelah dilonggarkan ke ±0,15 mm, penawaran turun mendekati taksiran internal. Latihan: buat tiga pertanyaan klarifikasi jika satu penawaran pemasok tampak jauh lebih murah dari dua lainnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum pengadaan atau syarat pembayaran kontrak.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.B–3.D. Menyiapkan pembahasan biaya perkakas di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih besar dengan penawaran vendor pasti akibat vendor mengambil untung berlebihan tanpa memeriksa kembali kerumitan gambar sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Biaya Cetakan, Perkakas, dan Amortisasi terhadap Volume Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas investasi perkakas awal (tooling) seperti mold injeksi, dies tekuk, dan fixture las, serta bagaimana biaya tetap tersebut dibagi rata ke setiap unit produk sepanjang umur produksi.</p>
  <details>
  <summary><h3>A. Jenis-Jenis Investasi Perkakas Awal dalam Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perkakas umum bengkel dari perkakas khusus produk (dedicated tooling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen mana yang membutuhkan mold, dies, pola cor, atau fixture khusus beserta dampaknya pada modal awal.</p>
  <h4>Poin bahasan</h4><p>Soft tooling (cetakan aluminium/batch kecil) vs hard tooling (cetakan baja keras/volume ratusan ribu); dies potong-tekuk; jig/fixture perakitan dan las.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya perkakas adalah investasi tetap awal (F) yang nilainya tidak berubah meski perusahaan hanya memproduksi 1 unit atau 10.000 unit (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: (1) tandai setiap komponen non-standar dalam BOM; (2) tanyakan prosesnya apakah memakai perkakas umum (pisau bubut standar) atau perkakas khusus (cetakan injeksi); (3) susun daftar belanja perkakas awal terpisah dari biaya satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Produk kotak elektronik berbasis lembaran logam potong laser cukup membutuhkan biaya fixture kecil, sedangkan versi cetak injeksi plastik menuntut investasi baja mold ratusan juta rupiah sebelum unit pertama keluar. Latihan: sebutkan perkakas khusus yang dibutuhkan untuk memproduksi botol minum plastik berulir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan penyusutan pajak fiskal atas aset tetap.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.C. Menjadi dasar rumus amortisasi di Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan biaya fixture las dan alat bantu cek mutu (go/no-go gauge) saat menyusun anggaran perkakas awal.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Amortisasi Perkakas per Unit</h3></summary>
  <p><strong>Catatan:</strong> Menyebarkan investasi cetakan ke volume produksi yang direncanakan secara realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban amortisasi per unit pada beberapa skenario volume penjualan (rendah, sedang, tinggi).</p>
  <h4>Poin bahasan</h4><p>Total biaya perkakas (T_tool); volume produksi terencana sepanjang umur produk (V_total); biaya perkakas diamortisasi per unit (c_tool).</p>
  <h4>Definisi &amp; notasi</h4><p>c_tool = T_tool / V_total. Catatan penting: makin kecil volume produksi aktual, makin besar beban c_tool yang melompat ke setiap unit produk (Boothroyd et al., 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) pastikan V_total adalah estimasi volume penjualan realistis, bukan angka kapasitas mesin maksimum; (2) bagi T_tool dengan V_total; (3) uji pula skenario pesimis (misalnya hanya tercapai 50% target) agar risiko terlihat jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Cetakan injeksi seharga Rp 180.000.000: pada V = 1.000 unit, beban cetakannya Rp 180.000/unit (sangat mahal!); pada V = 10.000 unit turun ke Rp 18.000/unit; pada V = 50.000 unit turun tajam menjadi Rp 3.600/unit. Latihan: hitung amortisasi per unit untuk fixture las seharga Rp 12.000.000 pada volume 400 unit dan 4.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan nilai waktu uang/diskonto bunga modal (ranah Matematika Keuangan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.A. Dipakai langsung pada perhitungan titik impas Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan target volume lima tahun paling optimistis agar beban amortisasi per unit tampak kecil di atas kertas.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Fitur Geometri (Undercut/Slider) terhadap Lonjakan Harga Cetakan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keputusan DFM Buku 64 dengan kenaikan biaya investasi mold.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami elemen desain mana (slider, lifter, permukaan cermin, toleransi super ketat) yang melipatgandakan harga perkakas.</p>
  <h4>Poin bahasan</h4><p>Slider samping untuk undercut; cavity tambahan; pemolesan permukaan optik/glossy; baja mold khusus tahan korosi/aus.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap mekanisme bergerak (slider/lifter) menambah waktu pengerjaan baja mold, perawatan berkala, dan risiko kegagalan cetakan selama produksi berlangsung. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) tinjau desain untuk menghapus undercut sebagaimana panduan Buku 64; (2) minta rincian vendor berapa rupiah selisih harga cetakan jika satu fitur slider berhasil dihilangkan; (3) bandingkan apakah selisih tersebut lebih besar daripada penghematan perakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus dua undercut samping pada cangkang plastik dapat menghemat investasi mekanisme slider sekaligus mempercepat perawatan rutin mold selama bertahun-tahun. Latihan: jelaskan mengapa permintaan permukaan luar 'cermin sempurna tanpa bekas tekstur' cenderung menaikkan harga mold.</p>
  <h4>Batas Cakupan</h4><p>Harga aktual pembuat mold sangat bergantung pada ukuran, jumlah cavity, dan standar baja regional.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.A dan pengetahuan DFM Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui penambahan satu lubang samping kecil di gambar akhir tanpa menanyakan dampak harganya terhadap konstruksi baja cetakan.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Multi-Cavity dan Family Mold untuk Menekan Biaya Satuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan dan risiko menggabungkan beberapa komponen dalam satu cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan cetakan rongga tunggal, multi-cavity identik, dan family mold (beberapa bagian berbeda dalam satu tembakan).</p>
  <h4>Poin bahasan</h4><p>Single-cavity vs multi-cavity; family mold; risiko ketidakseimbangan aliran plastik dan pemborosan saat satu komponen rusak.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-cavity menurunkan biaya proses per unit (waktu siklus dibagi n_cav) tetapi menaikkan biaya investasi awal T_tool dan menuntut mesin berdaya jepit lebih besar. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) pakai family mold hanya jika beberapa bagian kecil memakai jenis polimer dan warna yang persis sama serta volume rasio 1:1; (2) pastikan semua komponen di family mold memiliki ketebalan dinding sebanding agar laju pendinginan seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Sepasang tutup depan dan tutup belakang kotak sakelar dengan bahan ABS yang sama sering cocok dicetak dalam satu family mold untuk volume menengah, menghemat waktu tukar cetakan dan investasi dua mold terpisah. Latihan: sebutkan satu risiko utama jika mencetak komponen besar dan komponen sangat kecil dalam satu family mold.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi keseimbangan runner otomatis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.C dan Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan dua komponen dengan warna berbeda atau ketebalan dinding jauh berbeda ke dalam satu family mold sehingga memicu cacat produksi.</p>
  </details>
  <details>
  <summary><h3>E. Risiko Perubahan Desain Setelah Pembuatan Perkakas Dimulai</h3></summary>
  <p><strong>Catatan:</strong> Menekankan mahalnya revisi geometri setelah baja mold dipotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep 'baja aman' (steel safe) dan pentingnya membekukan desain lewat tinjauan DFM sebelum memesan perkakas.</p>
  <h4>Poin bahasan</h4><p>Konsep steel-safe (menyisakan ruang agar lebih mudah membuang baja daripada menambah las baja); biaya ECO pasca-tooling; jadwal tertunda akibat revisi mold.</p>
  <h4>Definisi &amp; notasi</h4><p>Menambah fitur lubang atau rusuk baru di cetakan jauh lebih mudah (hanya membuang baja mold) dibandingkan menghilangkan rusuk atau mempertebal area yang sudah terpotong habis. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengendalian risiko: (1) lakukan validasi penuh dengan prototipe cetak 3D atau CNC sebelum rilis mold; (2) jalankan daftar periksa DFM/DFA Buku 64; (3) jika ada fitur estetis yang belum pasti, komunikasikan agar dibuat secara steel-safe.</p>
  <h4>Contoh &amp; latihan</h4><p>Menguji kait snap-fit dengan prototipe cetak 3D/SLS sebelum memotong baja mold mencegah biaya las revisi baja dan penundaan peluncuran produk berbulan-bulan. Latihan: berikan dua alasan mengapa revisi desain sesudah cetakan selesai sangat mengganggu jadwal peluncuran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klausul asuransi keterlambatan proyek pemasok.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.A–4.D. Membawa kita langsung ke perbandingan titik impas volume di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan perintah pembuatan cetakan baja keras untuk produk baru yang belum pernah diuji prototipe fungsionalnya sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengaruh Volume Produksi terhadap Pilihan Proses dan Titik Impas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan biaya tetap perkakas dan biaya variabel per unit untuk menghitung titik impas (break-even volume) antar-proses manufaktur sehingga keputusan investasi menjadi objektif.</p>
  <details>
  <summary><h3>A. Persamaan Biaya Total dan Kurva Biaya Satuan terhadap Volume</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan secara matematis bagaimana volume mengubah proses mana yang paling murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun fungsi biaya total TC(V) dan biaya rata-rata per unit c(V) untuk membandingkan dua alternatif proses.</p>
  <h4>Poin bahasan</h4><p>Biaya tetap awal F (tooling/setup khusus); biaya variabel per unit v (material + proses + rakit); volume produksi V.</p>
  <h4>Definisi &amp; notasi</h4><p>TC(V) = F + v × V; biaya satuan rata-rata c(V) = (F / V) + v (Ulrich et al., 2020, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) tentukan nilai F dan v untuk Proses A dan Proses B; (2) hitung c(V) pada beberapa titik volume (misalnya 1.000, 5.000, 10.000, dan 50.000 unit); (3) amati bagaimana kurva c(V) melandai mendekati nilai v saat V membesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada CNC (F = Rp 2.000.000, v = Rp 45.000/unit): untuk V = 1.000 unit, c = Rp 47.000/unit; untuk V = 50.000 unit, c = Rp 45.040/unit. Pada Mold Injeksi (F = Rp 180.000.000, v = Rp 12.000/unit): untuk V = 1.000 unit, c = Rp 192.000/unit; untuk V = 50.000 unit, c = Rp 15.600/unit. Latihan: hitung c(V) kedua proses tersebut pada V = 20.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan biaya variabel konstan tanpa diskon curah bahan baku tambahan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.B. Langsung berlanjut ke rumus titik impas Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua proses hanya pada nilai biaya variabel v tanpa memasukkan investasi tetap F.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Volume Titik Impas (Break-Even Volume) Dua Proses</h3></summary>
  <p><strong>Catatan:</strong> Menemukan angka volume tepat ketika dua proses menghasilkan biaya total yang sama persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung V* secara analitis dan menerjemahkannya menjadi aturan keputusan praktis.</p>
  <h4>Poin bahasan</h4><p>Volume titik impas V*; selisih biaya tetap ΔF; selisih biaya variabel Δv; daerah keunggulan masing-masing proses.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus titik impas: F₁ + v₁ · V* = F₂ + v₂ · V* sehingga V* = (F₂ − F₁) / (v₁ − v₂), dengan F₂ lebih besar dari F₁ dan v₁ lebih besar dari v₂. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan proses berbiaya tetap rendah memiliki biaya variabel lebih tinggi (jika satu proses unggul di keduanya, ia mendominasi mutlak); (2) hitung V*; (3) bulatkan ke atas ke unit bulat; (4) jika volume target di bawah V*, pilih Proses 1; jika di atas V*, pilih Proses 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kasus CNC vs Mold Injeksi pada Bab 5.A: V* = (180.000.000 − 2.000.000) / (45.000 − 12.000) = 178.000.000 / 33.000 = 5.393,9 unit (dibulatkan 5.394 unit). Di bawah 5.394 unit, CNC lebih hemat (misalnya pada 5.000 unit: CNC Rp 45.400/u vs Mold Rp 48.000/u). Di atas itu, Mold unggul jauh (pada 10.000 unit: Mold Rp 30.000/u vs CNC Rp 45.200/u). Latihan: hitung V* baru jika harga mold berhasil ditekan menjadi Rp 134.000.000.</p>
  <h4>Batas Cakupan</h4><p>Analisis murni biaya moneter; belum memasukkan keterbatasan kapasitas waktu mesin atau keunggulan tampilan permukaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.A. Diterapkan pada skenario ketidakpastian volume di Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Salah mengurangkan penyebut dan pembilang sehingga menghasilkan volume titik impas negatif.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Ketidakpastian Volume Penjualan dengan Strategi Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerugian modal akibat taruhan cetakan mahal pada produk baru yang belum pasti laku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang strategi jembatan (bridge tooling) dari proses fleksibel menuju proses massal.</p>
  <h4>Poin bahasan</h4><p>Peluncuran bertahap (staged launch); bridge tooling (CNC / cetakan silikon / soft mold aluminium); titik transisi investasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika estimasi permintaan pasar belum pasti apakah akan melewati V*, memulai dengan proses ber-F rendah membatasi risiko kerugian investasi hangus. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah strategi: (1) jalankan batch awal ratusan unit menggunakan CNC atau cetak 3D industri untuk menguji penerimaan pasar; (2) perbaiki keluhan desain dari pelanggan nyata; (3) barulah kunci investasi hard tooling baja ketika permintaan terbukti melampaui V*.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rintisan alat kesehatan memilih memproduksi 400 unit pertama memakai mesin CNC (F kecil) untuk uji pasar awal selama enam bulan. Setelah kontrak 15.000 unit didapat, barulah mereka membuat cetakan injeksi baja keras. Latihan: uraikan satu risiko jika mereka langsung membuat cetakan baja di hari pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup opsi keuangan (real options) kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.B. Berhubungan dengan batas siklus hidup produk.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli cetakan multi-cavity termahal sebelum produk memiliki validasi pembeli nyata.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Tiga Proses: Memetakan Zona Ekonomis</h3></summary>
  <p><strong>Catatan:</strong> Memperluas analisis titik impas ke tiga alternatif sekaligus (misalnya CNC, Thermoforming, dan Injection Molding).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas bawah dan atas volume untuk setiap proses agar tidak terjebak pada alternatif yang selalu lebih mahal (dominated).</p>
  <h4>Poin bahasan</h4><p>Kurva selubung bawah (lower envelope); proses terdominasi; dua titik impas berurutan V*₁₂ dan V*₂₃.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah proses menengah hanya layak dipilih bila terdapat rentang volume di mana kurva TC-nya berada paling bawah di antara seluruh kandidat. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) urutkan proses dari F terkecil ke terbesar; (2) hitung V* antara proses 1–2 dan 2–3; (3) periksa apakah V*₁₂ lebih kecil dari V*₂₃ (jika tidak, proses 2 terdominasi dan harus dicoret).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penutup plastik: CNC/3D Printing unggul di volume puluhan–ratusan unit; vacuum forming unggul di ribuan unit; sedangkan injection molding menguasai di atas beberapa ribu hingga ratusan ribu unit. Latihan: buat sketsa kualitatif sumbu TC terhadap V untuk tiga metode fabrikasi dudukan logam.</p>
  <h4>Batas Cakupan</h4><p>Bergantung erat pada dimensi dan kompleksitas bentuk komponen.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.B. Menyiapkan pemahaman atas biaya per kg di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan proses perantara selalu menjadi pilihan terbaik untuk volume sedang tanpa memeriksa apakah ia terdominasi oleh dua ekstremnya.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kapasitas Mesin dan Waktu Pengiriman pada Keputusan Volume</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa harga per unit bukan satu-satunya batasan ketika volume melonjak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah proses murah bertarif rendah mampu memenuhi jadwal pengiriman pasar.</p>
  <h4>Poin bahasan</h4><p>Waktu siklus kumulatif; jumlah shift produksi; batasan lead time pemasok.</p>
  <h4>Definisi &amp; notasi</h4><p>Total jam mesin dibutuhkan = V × t_siklus; jika melebihi jam kerja tersedia, perusahaan wajib menambah mesin, cavity, atau beralih ke proses lebih cepat. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cek: (1) hitung total jam produksi untuk target tahunan; (2) bandingkan dengan kapasitas kerja realistis (misalnya 2.000 jam/tahun untuk 1 shift); (3) evaluasi apakah biaya lembur atau sewa mesin tambahan mengubah titik impas.</p>
  <h4>Contoh &amp; latihan</h4><p>Walau biaya CNC terlihat kompetitif pada 5.000 unit, bila 1 unit memakan 20 menit, total waktunya adalah 1.667 jam mesin (hampir setahun penuh di satu mesin tunggal). Faktor kecepatan ini bisa mendorong peralihan lebih cepat ke molding. Latihan: hitung total jam mesin yang dibutuhkan untuk memproduksi 10.000 unit bila waktu siklus 6 menit per unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penjadwalan lantai produksi (MPS/MRP).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 5.A–5.D. Menutup bab titik impas volume.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan titik impas moneter murni untuk memilih proses lambat sehingga pesanan pelanggan terlambat berbulan-bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Jebakan Biaya Material: Mengapa Harga per Kilogram Tidak Cukup</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkritisi kebiasaan keliru membandingkan alternatif desain semata-mata dari harga bahan baku per kilogram. Keputusan material harus dinilai berdasarkan biaya komponen jadi yang sudah mencakup densitas, kekakuan, proses, dan limbah.</p>
  <details>
  <summary><h3>A. Perbedaan Harga per Kilogram vs Harga per Volume dan per Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa logam atau plastik berharga per kg lebih mahal bisa menghasilkan komponen lebih murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi harga per kilogram menjadi harga per liter (berdasarkan densitas) dan biaya untuk kekuatan/kekakuan setara.</p>
  <h4>Poin bahasan</h4><p>Harga per massa (Rp/kg); densitas ρ (kg/m³ atau g/cm³); harga per volume (Rp/liter); kaitan ringkas dengan pemilihan material Ashby (Buku 63).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya per volume = ρ × harga_per_kg. Bahan ringan dengan harga/kg tinggi bisa lebih ekonomis untuk volume rongga yang sama (Ulrich et al., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) bandingkan selalu massa komponen fungsional setara, bukan harga/kg mentah; (2) perhitungkan perbedaan tebal dinding minimum; (3) periksa apakah material ringan memungkinkan penghematan ongkos kirim.</p>
  <h4>Contoh &amp; latihan</h4><p>Polimer berharga Rp 40.000/kg (ρ ≈ 1,05 g/cm³) dibandingkan baja berharga Rp 18.000/kg (ρ ≈ 7,85 g/cm³): untuk volume 1 liter benda yang sama, polimer hanya berharga sekitar Rp 42.000 sedangkan baja mencapai Rp 141.300 (lebih dari tiga kali lipat!). Latihan: bandingkan biaya per liter antara aluminium (ρ = 2,70 g/cm³; Rp 55.000/kg) dan baja (ρ = 7,85 g/cm³; Rp 18.000/kg).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi indeks kinerja grafik Ashby yang menjadi domain penuh Buku 63.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.C. Langsung mengaitkan harga material dengan kemudahan proses di Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Menolak polimer atau paduan aluminium sejak rapat konsep hanya karena angka harga per kilogramnya lebih tinggi daripada baja karbon.</p>
  </details>
  <details>
  <summary><h3>B. Efek Kemudahan Pemrosesan (Machinability &amp; Moldability) terhadap Biaya Total</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana material murah yang keras/sulit dipotong justru mendongkrak biaya jam mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh kecepatan potong, umur pahat, dan waktu pendinginan terhadap biaya komponen jadi.</p>
  <h4>Poin bahasan</h4><p>Machinability (kemudahan dibubut/frais); keausan mata pahat; waktu pendinginan polimer; kebutuhan perlakuan panas atau pelapisan anti-karat.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya komponen jadi = biaya_bahan_kotor + biaya_proses + biaya_pelapisan_tambahan. Material murah yang wajib dicat anti-karat bisa lebih mahal daripada aluminium atau baja tahan karat tanpa cat. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020; Boothroyd, Dewhurst, &amp; Knight, 2011.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) daftar semua operasi pendukung yang dipicu oleh pilihan material; (2) masukkan biaya cat/anodizing/pemanasan ke dalam lembar estimasi; (3) bandingkan angka biaya akhir di ujung lini.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja karbon biasa lebih murah dari baja tahan karat per kg, tetapi bila komponen dipakai di area lembap dan harus melalui pelapisan elektroplating plus inspeksi tambahan, selisih biaya akhirnya bisa menyempit drastis. Latihan: sebutkan dua biaya tersembunyi yang muncul jika mengganti aluminium 6061 dengan baja paduan keras untuk komponen frais kompleks.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan parameter potong metalurgi secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6.A. Berhubungan erat dengan rasio serpihan di Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil harga beli bahan mentah dari lembar penawaran distributor tanpa memasukkan biaya finishing anti-korosi wajib.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Rasio Serpihan (Buy-to-Fly Ratio) pada Komponen Permesinan</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti pemborosan finansial ketika sebagian besar blok bahan mahal berakhir menjadi geram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya material efektif per unit berdasarkan persentase massa yang dibuang menjadi serpihan.</p>
  <h4>Poin bahasan</h4><p>Buy-to-fly ratio (m_beli / m_jadi); limbah potongan sudut lembaran; kerugian pada logam khusus bernilai tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah blok seberat 5 kg seharga Rp 60.000/kg dibubut menjadi komponen jadi seberat 0,5 kg, biaya material efektif per kilogram produk jadi melonjak sepuluh kali lipat menjadi Rp 600.000/kg jadi! (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020; Boothroyd, Dewhurst, &amp; Knight, 2011.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: (1) hitung rasio m_beli / m_jadi untuk tiap komponen kustom; (2) bila melebihi 3:1 pada volume tinggi, pertimbangkan beralih ke bentuk near-net-shape (pengecoran, tempa, ekstrusi, atau las rakit).</p>
  <h4>Contoh &amp; latihan</h4><p>Rumah bracket tipis yang difrais dari balok aluminium pejal 2,5 kg menghasilkan produk jadi 0,4 kg (rasio 6,25:1). Mengubahnya menjadi pelat tekuk atau die casting memangkas pembelian bahan mentah secara drastis. Latihan: hitung biaya material efektif per kg jadi bila batang 4 kg (Rp 50.000/kg) dibubut menjadi poros 1,2 kg.</p>
  <h4>Batas Cakupan</h4><p>Nilai jual kembali serpihan logam (scrap value) biasanya jauh lebih rendah dari harga blok bahan baku murni.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.C dan Bab 6.A. Terhubung ke pilihan proses DFM (Buku 64).</p>
  <h4>Kesalahan umum</h4><p>Melupakan beban pembuangan dan biaya waktu mesin ekstra untuk merontokkan 80% massa bahan mentah menjadi serpihan.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Minimum Order Quantity (MOQ) dan Ketersediaan Stok Pasar</h3></summary>
  <p><strong>Catatan:</strong> Memahami jebakan memesan material langka atau ukuran non-standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak MOQ pemasok dan waktu tunggu pengiriman terhadap biaya modal dan jadwal produksi.</p>
  <h4>Poin bahasan</h4><p>Minimum Order Quantity (MOQ); ukuran ketebalan pelat dan batang standar pasar; risiko stok berlebih yang tidak terpakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Harga murah per kilogram tidak ada gunanya jika pemasok mewajibkan pembelian minimum satu ton sementara kebutuhan proyek hanya 50 kilogram. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020; Boothroyd, Dewhurst, &amp; Knight, 2011.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) periksa stok katalog lokal sebelum mengunci jenis paduan logam atau grade plastik khusus di gambar; (2) satukan beberapa komponen agar memakai grade dan ketebalan yang sama demi memenuhi MOQ dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Merancang satu pelat tipis memakai baja paduan impor langka tebal 1,8 mm menuntut MOQ besar dan tunggu impor berbulan-bulan. Mengubahnya ke baja lokal standar tebal 2,0 mm memotong biaya inventaris sekaligus mempercepat produksi. Latihan: jelaskan dua kerugian bisnis akibat menetapkan lima jenis plastik berbeda pada satu produk kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model matematika pengelolaan persediaan (EOQ).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6.A–6.C. Terkait dengan prinsip standarisasi DFM (Buku 64).</p>
  <h4>Kesalahan umum</h4><p>Memilih material eksotis dari daftar perangkat lunak CAD luar negeri tanpa mengecek apakah material tersebut dijual eceran di pasar lokal.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Membandingkan Biaya Komponen Jadi Lintas Material</h3></summary>
  <p><strong>Catatan:</strong> Melatih kebiasaan mengevaluasi total biaya komponen, bukan harga satuan bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan sederhana antara dua opsi material mencakup bahan kotor, proses, finishing, dan berat.</p>
  <h4>Poin bahasan</h4><p>Studi kasus braket ringan: Baja karbon dicat vs Aluminium die casting/ekstrusi vs Plastik nilon berusuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Penentuan pemenang didasarkan pada biaya unit total terendah yang tetap memenuhi syarat kekuatan, ketahanan lingkungan, dan volume produksi. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020; Boothroyd, Dewhurst, &amp; Knight, 2011.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur latihan: (1) tulis berat kotor dan harga/kg tiap opsi; (2) tambahkan perkiraan biaya proses utama dan finishing; (3) tambahkan amortisasi perkakas pada volume target; (4) bandingkan total biaya per unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada volume 30.000 unit, braket nilon cetak injeksi mungkin tampak memakai bahan lebih mahal per kg daripada baja, tetapi tidak memerlukan cat anti-karat dan hanya butuh satu tahap cetak tanpa tekuk-las sehingga total biaya unitnya justru paling kompetitif. Latihan: evaluasi dua kandidat material untuk penutup kotak panel listrik luar ruangan.</p>
  <h4>Batas Cakupan</h4><p>Gunakan penawaran aktual pemasok setempat bila proyek masuk tahap pengadaan nyata.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 6.A–6.D. Menutup bagian Estimasi Biaya sebelum memasuki bagian Value Engineering (Bab 7–10).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan pemenang material berdasarkan satu baris kolom 'harga bahan/kg' saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pengantar Value Engineering dan Konsep Nilai Produk (Miles &amp; SAVE)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka separuh kedua buku mengenai Value Engineering (VE). Pembahasan bersandar pada metodologi resmi Lawrence D. Miles dan standar SAVE International untuk meningkatkan nilai produk tanpa mengorbankan fungsi penting.</p>
  <details>
  <summary><h3>A. Pengertian Nilai (Value) dalam Rekayasa Produk</h3></summary>
  <p><strong>Catatan:</strong> Membedakan produk 'murah' dari produk 'bernilai tinggi'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami definisi formal nilai sebagai rasio fungsi terhadap biaya serta empat kategori nilai menurut Miles.</p>
  <h4>Poin bahasan</h4><p>Value = Fungsi / Biaya; Use value (nilai guna); Esteem value (nilai kebanggaan/estetika); Exchange value (nilai tukar); Cost value (nilai biaya produksi).</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Miles (1972) dan SAVE International (2020), peningkatan nilai dicapai dengan tiga jalur: (1) fungsi naik dengan biaya tetap; (2) fungsi tetap dengan biaya turun (paling umum dalam VE desain); atau (3) fungsi naik sekaligus biaya turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) tanyakan fungsi apa yang benar-benar dibayar pelanggan; (2) bedakan fitur yang memberi nilai guna dari fitur yang hanya menaikkan biaya tanpa dirasakan pengguna; (3) fokuskan usaha pada peningkatan rasio Fungsi/Biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti casing baja berat pada pengukur suhu rumah tangga dengan plastik ABS kuat menurunkan biaya produksi sekaligus membuat alat lebih ringan digenggam—nilai guna naik saat biaya turun. Latihan: berikan masing-masing satu contoh fitur bernilai guna dan bernilai estetika pada sebuah jam tangan atau botol minum.</p>
  <h4>Batas Cakupan</h4><p>VE bukan pemotongan kualitas atau pengurangan keamanan demi menekan biaya.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1–6. Mengawali seluruh bagian Value Engineering (Bab 7–12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'murah' selalu berarti 'bernilai tinggi' padahal menurunkan mutu di bawah harapan pelanggan justru menghancurkan nilai.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Value Analysis (VA), Value Engineering (VE), dan Pemotongan Biaya Biasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konteks penerapan analisis nilai dan disiplin yang membedakannya dari sekadar memangkas anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan VE (saat tahap desain) dari VA (pada produk sudah berjalan) serta pemotongan biaya reaktif (cost cutting).</p>
  <h4>Poin bahasan</h4><p>Value Engineering (VE, proaktif sebelum produksi); Value Analysis (VA, evaluatif pada produk eksisting); cost cutting (sering memotong fitur atau mutu tanpa kajian fungsi).</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut SAVE International (2020), metodologi nilai selalu berpusat pada **analisis fungsi** sebelum mencari solusi biaya, berbeda dari pemotongan anggaran seragam yang memukul rata seluruh komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembedaan: (1) saat mengevaluasi komponen, jangan langsung bertanya 'bagaimana membuat barang ini lebih murah?'; (2) tanyakan dahulu 'apa fungsi komponen ini dan adakah cara lain mencapai fungsi tersebut dengan biaya lebih rendah?'.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemotongan biaya biasa memangkas tebal dinding pelat secara paksa sehingga rangka bergetar. Sebaliknya, VE mempertanyakan fungsi kekakuan pelat, lalu menggantinya dengan tekukan rusuk penguat sehingga tetap kaku namun lebih tipis dan hemat. Latihan: beri satu contoh perbedaan pendekatan cost cutting vs VE pada meja kerja kantor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup restrukturisasi anggaran tenaga kerja korporat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.A. Diperkuat oleh rencana kerja standar pada Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai label 'Value Engineering' untuk membenarkan penurunan spesifikasi mutu yang membuat produk sering rusak di tangan pelanggan.</p>
  </details>
  <details>
  <summary><h3>C. Enam Tahap Rencana Kerja Metodologi Nilai (SAVE Job Plan)</h3></summary>
  <p><strong>Catatan:</strong> Memberi kerangka kerja rapat tim lintas fungsi yang terstruktur dan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan keenam fase standar SAVE International dalam satu sesi proyek perbaikan desain.</p>
  <h4>Poin bahasan</h4><p>1. Information (kumpul data &amp; biaya); 2. Function Analysis (definisikan fungsi &amp; FAST); 3. Creative (curah pendapat alternatif); 4. Evaluation (saring ide terbaik); 5. Development (susun rincian teknis &amp; biaya); 6. Presentation (usulkan keputusan).</p>
  <h4>Definisi &amp; notasi</h4><p>Disiplin utama Job Plan (SAVE International, 2020): pisahkan tegas tahap *Creative* (bebas ide tanpa kritik dini) dari tahap *Evaluation* (penyaringan realistis berbasis angka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kerja praktis: (1) kumpulkan BOM dan data biaya awal; (2) petakan fungsi produk; (3) hasilkan banyak ide alternatif pemenuhan fungsi; (4) beri skor kelayakan dan estimasi hemat biaya; (5) kembangkan prototipe atau gambar revisi ide pemenang; (6) presentasikan ke pembuat keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim teknik menjalankan workshop VE dua hari untuk lampu jalan LED: Hari 1 fokus pada pengumpulan data biaya heatsink dan analisis fungsi pembuang panas; Hari 2 menghasilkan ide integrasi sirip ke bodi utama, menyaring biaya, dan menyusun rekomendasi akhir. Latihan: urutkan kegiatan lokakarya VE kecil Anda ke dalam enam fase Job Plan.</p>
  <h4>Batas Cakupan</h4><p>Implementasi tindak lanjut (post-presentation) mengikuti siklus manajemen proyek tim.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.A–7.B. Menjadi peta jalan untuk Bab 8–12.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke tahap evaluasi dan mengkritik ide pertama sebelum fase analisis fungsi dan curah pendapat selesai dilakukan.</p>
  </details>
  <details>
  <summary><h3>D. Mengenali Peluang Biaya Tinggi yang Tidak Dibayar Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Melatih insting mengenali pemborosan rekayasa tersembunyi (over-engineering).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi toleransi berlebih, fitur langka dipakai, atau material terlalu mewah yang melampaui kebutuhan pelanggan.</p>
  <h4>Poin bahasan</h4><p>Unnecessary cost (biaya tak perlu menurut Miles, 1972); fitur warisan (legacy features); spesifikasi keamanan berlebih di luar standar wajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Miles (1972), biaya tak perlu adalah bagian biaya yang tidak menambah fungsi guna, kualitas, umur pakai, maupun daya tarik visual di mata pembeli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah deteksi: (1) tandai komponen berbiaya terbesar dalam BOM; (2) periksa spesifikasi paling ketat atau fitur yang hanya ada 'karena desain tahun lalu juga begitu'; (3) tanyakan apakah pelanggan akan menyadari atau peduli jika spesifikasi tersebut disederhanakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rangka dudukan mesin cetak di dalam ruang ber-AC dilapisi cat epoksi tingkat kelautan padahal cat bubuk standar sudah cukup melindungi seumur hidup alat. Selisih biaya tersebut murni biaya tak perlu. Latihan: sebutkan dua contoh fitur atau toleransi over-engineering pada produk elektronik rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Jangan menyederhanakan margin keselamatan wajib yang diatur kode standar teknik atau hukum.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.A. Menjadi jembatan ke analisis fungsi kata kerja–kata benda di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencabut fitur yang memang merupakan alasan utama pelanggan memilih produk tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Tim Lintas Fungsi sebagai Syarat Keberhasilan Lokakarya VE</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa VE tidak dapat berjalan efektif bila dikerjakan sendirian oleh satu desainer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk komposisi tim VE seimbang yang mewakili desain, produksi, pengadaan, kualitas, dan perspektif pelanggan.</p>
  <h4>Poin bahasan</h4><p>Bias kepemilikan desain (not-invented-here syndrome); peran fasilitator nilai netral; kontribusi unik tiap disiplin dalam menilai fungsi dan biaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah fasilitasi: tim 4–6 orang lintas bidang lebih produktif menghasilkan ide terobosan dibandingkan satu orang pakar yang sudah terlalu terikat pada desain lama. (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan tim: (1) tunjuk satu fasilitator yang tidak merancang desain awal; (2) libatkan perwakilan pemasok bila komponen utama dibeli jadi; (3) pastikan semua peserta memiliki data biaya BOM yang sama sebelum rapat dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam sesi VE bor tangan, perwakilan bengkel servis menyumbang wawasan berharga bahwa hampir semua kerusakan datang dari sakelar murah, sementara bagian pemasaran memastikan pegangan karet tetap wajib demi kenyamanan. Latihan: tentukan empat peran utama yang akan Anda undang untuk workshop VE sebuah dispenser air.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik psikologi dinamika kelompok lanjutan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.C. Menutup bab pengantar VE sebelum masuk ke perumusan fungsi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyelenggarakan tinjauan VE tanpa melibatkan bagian produksi atau pembelian sehingga estimasi biaya hanya berupa tebakan tim desain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemetaan Fungsi Kata Kerja–Kata Benda: Fungsi Dasar vs Sekunder</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan bahasa inti Value Engineering: menerjemahkan benda fisik menjadi kalimat fungsi dua kata (kata kerja aktif + kata benda terukur) untuk membuka kebebasan berpikir mencari alternatif desain.</p>
  <details>
  <summary><h3>A. Aturan Dua Kata: Kata Kerja Aktif + Kata Benda Terukur</h3></summary>
  <p><strong>Catatan:</strong> Mengabstraksi benda fisik agar pikiran perancang tidak terjebak pada bentuk lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi setiap komponen menjadi tepat dua kata (kata kerja aktif + kata benda yang sedapat mungkin terukur).</p>
  <h4>Poin bahasan</h4><p>Active verb + measurable noun; penghindaran kata benda berbentuk nama komponen; contoh pensil ('membuat tanda' bukan 'menggores grafit').</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan Miles (1972) dan SAVE International (2020): semakin abstrak kata bendanya (tetapi tetap akurat secara fisik), semakin luas ruang kreativitas solusi pengganti yang terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perumusan: (1) ambil satu komponen; (2) tanyakan 'apa yang sebenarnya dilakukan benda ini?'; (3) nyatakan dalam 1 kata kerja aktif + 1 kata benda; (4) uji apakah fungsi itu masih dapat dipenuhi oleh teknologi yang sama sekali berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi pegas di dalam pulpen bukan 'mendorong plastik' melainkan 'menyimpan energi' atau 'memposisikan ujung'. Fungsi cat di pagar bukan 'melapisi besi' melainkan 'mencegah korosi'. Latihan: ubahlah nama benda berikut menjadi fungsi dua kata: (a) sekrup, (b) kipas pendingin, (c) cincin-O, (d) pegangan cangkir.</p>
  <h4>Batas Cakupan</h4><p>Tetap pertahankan akurasi teknis fisika agar definisi fungsi tidak terlalu kabur sehingga sulit dievaluasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.A. Digunakan untuk menyusun diagram FAST pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan cara kerja fisik atau nama bahan ke dalam definisi fungsi (misalnya 'memutar baut') sehingga menutup ide alternatif non-ulir.</p>
  </details>
  <details>
  <summary><h3>B. Memisahkan Fungsi Dasar (Basic Function) dari Fungsi Sekunder (Secondary Function)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan fungsi mana yang membuat produk wajib ada di mata pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan seluruh daftar fungsi produk ke dalam fungsi dasar, fungsi sekunder wajib, dan fungsi sekunder penunjang.</p>
  <h4>Poin bahasan</h4><p>Basic function (alasan utama eksistensi produk; bila dihapus, produk kehilangan tujuan); secondary function (mendukung fungsi dasar atau timbul akibat metode desain saat ini).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji sederhana: jika kita mengubah teknologi desain, fungsi dasar tetap harus ada, sedangkan fungsi sekunder yang lahir dari teknologi lama (misalnya 'menghilangkan panas mesin' pada alat listrik lama) mungkin ikut lenyap (Miles, 1972).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: (1) tulis semua fungsi produk dalam kartu/tabel; (2) tanyakan 'tanpa fungsi ini, apakah produk masih menjalankan tujuan utamanya?'; (3) beri label Dasar (B) untuk yang mutlak, dan Sekunder (S) untuk pendukung/ikutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bor tangan listrik, fungsi dasar utamanya adalah 'menembus material' (atau 'menciptakan lubang'). Fungsi sekunder termasuk 'mengatur kecepatan', 'melindungi kabel', dan 'mengurangi getaran'. Latihan: pisahkan fungsi dasar dan tiga fungsi sekunder dari sebuah setrika listrik.</p>
  <h4>Batas Cakupan</h4><p>Suatu produk sederhana idealnya hanya memiliki satu atau sangat sedikit fungsi dasar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.A. Berhubungan langsung dengan penetapan nilai fungsi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyebut semua fitur kenyamanan tambahan sebagai fungsi dasar sehingga tim enggan mempertanyakan biayanya.</p>
  </details>
  <details>
  <summary><h3>C. Mengidentifikasi Fungsi yang Timbul Akibat Desain Lama (Unwanted/Induced Functions)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap efek samping desain yang justru memaksa penambahan komponen baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menandai komponen yang hanya ada untuk mengatasi kelemahan komponen lain (seperti kipas pendingin atau peredam getar).</p>
  <h4>Poin bahasan</h4><p>Induced secondary function; biaya berantai untuk memperbaiki gejala desain sendiri; contoh: menambahkan perisai panas karena motor terlalu panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghapusan satu fungsi ikutan sering kali memberikan penghematan jauh lebih besar daripada sekadar memurahkan komponen penangan gejalanya (Miles, 1972).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) periksa komponen seperti kipas ekstra, peredam, atau penguat lokal; (2) tanyakan 'masalah apa yang diperbaiki bagian ini?'; (3) cari apakah sumber masalah tersebut dapat dikurangi sehingga fungsi penangan ikut hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika penggerak lampu LED dirancang berdaya terlalu boros sehingga wajib memakai heatsink aluminium besar, meningkatkan efisiensi rangkaian listrik justru dapat menghapus kebutuhan heatsink raksasa tersebut. Latihan: sebutkan satu komponen di kendaraan bermotor atau peralatan dapur yang hanya ada untuk mengatasi efek samping bagian lain.</p>
  <h4>Batas Cakupan</h4><p>Untuk batas fisika tak terhindarkan (seperti gesekan bantalan pada kecepatan tinggi), fungsi sekunder tetap diperlukan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.B. Menjadi titik serang utama saat brainstorming solusi.</p>
  <h4>Kesalahan umum</h4><p>Menerima keberadaan heatsink besar atau pelindung getar sebagai hal mutlak tanpa pernah memeriksa apakah sumber panas/getarnya bisa ditekan.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan Fungsi dengan Komponen pada Matriks Fungsi–Biaya</h3></summary>
  <p><strong>Catatan:</strong> Melihat berapa rupiah sebenarnya dibelanjakan untuk setiap fungsi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks silang antara daftar fungsi (baris) dan daftar komponen BOM (kolom) beserta porsi biayanya.</p>
  <h4>Poin bahasan</h4><p>Function-Cost Matrix; alokasi persentase biaya komponen yang memiliki lebih dari satu fungsi; penjumlahan biaya per fungsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah komponen berbiaya Rp 20.000 menjalankan dua fungsi dengan bobot 60% dan 40%, maka Rp 12.000 dialokasikan ke fungsi pertama dan Rp 8.000 ke fungsi kedua. (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengisian: (1) tulis komponen dan biaya BOM di bagian atas kolom; (2) tulis daftar fungsi di sisi baris; (3) bagi biaya tiap komponen ke fungsi yang benar-benar didukungnya; (4) jumlahkan tiap baris untuk melihat fungsi mana yang paling mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bor tangan, cangkang plastik menopang fungsi 'melindungi komponen' (50%), 'memberi genggaman' (35%), dan 'membangun estetika' (15%). Menjumlahkan seluruh kolom menyingkap apakah biaya fungsi estetika sudah terlampau mahal. Latihan: buat matriks 3×3 sederhana untuk sebuah cangkir termos (badan, tutup, gasket).</p>
  <h4>Batas Cakupan</h4><p>Pembagian persentase fungsi ganda bersifat perkiraan profesional berbasis konsensus tim VE.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.A dan Bab 8.B. Digunakan langsung untuk menghitung indeks nilai di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengalokasikan 100% biaya satu komponen multifungsi ke satu fungsi saja sehingga fungsi lain terlihat gratis secara keliru.</p>
  </details>
  <details>
  <summary><h3>E. Merumuskan 'Worth' (Nilai Tukar Minimum) untuk Setiap Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menciptakan tolok ukur imajinatif untuk menantang biaya aktual suatu fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan biaya terendah teoretis yang secara logika cukup untuk mencapai suatu fungsi (cost-to-worth ratio).</p>
  <h4>Poin bahasan</h4><p>Worth (biaya terendah yang mungkin untuk menjalankan fungsi); Value Gap = Biaya Aktual / Worth (rasio lebih dari 2–3 menandakan peluang besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep Miles (1972): 'worth' dihitung bukan dari harga komponen saat ini, melainkan dengan membayangkan cara paling murah dan sederhana di dunia untuk memenuhi fungsi dua kata itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) ambil satu fungsi dari matriks; (2) tanyakan 'kalau saya hanya peduli fungsi ini tanpa merek dan tanpa desain lama, berapa biaya paling murahnya?'; (3) bandingkan dengan biaya aktual komponen; (4) prioritaskan fungsi dengan rasio Biaya/Worth tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fungsi 'mencegah benda tergelincir' di kaki alat meja, memakai kaki karet cor khusus berharga Rp 12.000 sedangkan strip karet potong sederhana (worth) mungkin hanya Rp 2.000 (rasio 6:1). Itu sinyal kuat untuk mencari desain lebih sederhana. Latihan: taksir 'worth' untuk fungsi 'menutup lubang akses debu' pada sebuah boks listrik.</p>
  <h4>Batas Cakupan</h4><p>Worth hanyalah angka kompas pemicu kreativitas, bukan target harga wajib bila estetika atau ergonomi menuntut lebih.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.D. Mengantar langsung menuju visualisasi alur fungsi diagram FAST (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan 'worth' dengan harga penawaran vendor termurah untuk komponen lama yang sama persis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Diagram FAST (Function Analysis System Technique) Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara memetakan hubungan sebab-akibat antar-fungsi produk dalam satu diagram logika kiri-ke-kanan yang dikenal sebagai diagram FAST menurut standar SAVE International.</p>
  <details>
  <summary><h3>A. Tujuan dan Anatomi Dasar Diagram FAST</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana diagram FAST menyusun ratusan fungsi acak menjadi cerita logika yang utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali elemen kunci FAST: garis lingkup (scope line), fungsi tingkat tertinggi, jalur kritis, fungsi 'how', dan fungsi 'why'.</p>
  <h4>Poin bahasan</h4><p>Higher-order function (tujuan besar di kiri garis lingkup); Basic function; Secondary functions; garis batas cakupan (left &amp; right scope lines); critical path.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan arah logika FAST (SAVE International, 2020): membaca dari kiri ke kanan menjawab pertanyaan **BAGAIMANA (HOW?)**; membaca dari kanan ke kiri menjawab pertanyaan **MENGAPA (WHY?)**.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan: (1) temukan garis cakupan kiri dan kanan; (2) semua kotak di dalam garis cakupan adalah area tanggung jawab tim desain; (3) uji setiap pasangan kotak bersebelahan dengan pertanyaan 'How?' dan 'Why?'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh alur bor tangan: [Melubangi Benda] --HOW-menjadi [Memutar Mata Bor] --HOW-menjadi [Menghasilkan Torsi] --HOW-menjadi [Mengubah Energi Listrik]. Membaca balik: mengapa mengubah energi listrik? Untuk menghasilkan torsi! Latihan: susun tiga kotak rantai How-Why untuk sebuah setrika listrik.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tipe diagram FAST klasik/teknis tingkat pengantar (bukan diagram alir proses bisnis).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.A–8.B. Memandu pembangunan diagram FAST di Bab 9.B–9.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis langkah waktu kronologis (pertama nyalakan, kedua tunggu panas) alih-alih logika sebab-akibat How-Why.</p>
  </details>
  <details>
  <summary><h3>B. Menempatkan Garis Lingkup (Scope Line) untuk Menjaga Fokus Tim</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas masalah agar sesi analisis tidak melebar ke luar kendali tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memposisikan fungsi tingkat tertinggi di luar batas kiri dan fungsi input dasar di luar batas kanan.</p>
  <h4>Poin bahasan</h4><p>Left scope line (batas tujuan masalah); right scope line (batas asumsi input dasar seperti 'menerima listrik PLN'); cakupan kendali tim desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh kotak yang berada **di antara** kedua garis cakupan adalah fungsi yang dapat dirombak dan dicari alternatifnya oleh tim VE. (Rujukan: SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penetapan: (1) tanyakan tujuan paling akhir yang berada sedikit di luar kendali alat (misalnya 'memudahkan pemasangan rak'); (2) taruh di kiri garis batas; (3) taruh pasokan energi atau input baku di kanan garis batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk proyek pompa air mini, 'mendistribusikan air' ditaruh di kiri garis batas dan 'menerima daya 12V DC' ditaruh di kanan. Tim tidak membuang waktu mendesain ulang aki atau sumber air kota. Latihan: tentukan posisi kedua garis batas untuk proyek lampu belajar LED.</p>
  <h4>Batas Cakupan</h4><p>Jika suatu saat ruang lingkup diperluas oleh manajemen, garis batas dapat digeser ke kiri secara sadar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.A. Melanjutkan penataan jalur kritis di Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggambar garis cakupan sehingga tim menghabiskan jam rapat untuk membahas hal di luar kewenangan produk.</p>
  </details>
  <details>
  <summary><h3>C. Uji Logika How–Why untuk Membangun Jalur Kritis Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap kotak pada jalur utama memiliki hubungan teknis yang sahih dan tak melompat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hubungan antar-fungsi sepanjang jalur kritis dari kiri ke kanan dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Critical path (jalur kritis horizontal); fungsi pendukung/sewaktu (when?); pemecahan fungsi paralel (and/or).</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah uji ganda (SAVE International, 2020): bila kotak A terhubung ke B di kanannya, maka 'HOW A?' harus dijawab B, dan 'WHY B?' harus dijawab A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) susun kartu fungsi di meja; (2) jalankan uji How ke arah kanan; (3) jalankan uji Why ke arah kiri; (4) jika logika terputus atau terasa janggal, sisipkan kotak fungsi perantara yang hilang atau perbaiki kata kerjanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika [Membuat Cahaya] langsung dihubungkan ke [Membawa Listrik], pertanyaan 'HOW membuat cahaya?' terasa melompat—harus disisipkan [Mengubah Energi] di antaranya agar logika fisika lengkap. Latihan: uji tiga sambungan kotak pada diagram sederhana sebuah ketel pemanas air.</p>
  <h4>Batas Cakupan</h4><p>Tidak perlu menjadi pohon teknis raksasa dengan seratus kotak; 8–15 kotak tajam biasanya sudah cukup untuk satu produk mekanis kecil.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.A–9.B. Melengkapi diagram dengan fungsi pendukung di Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nama komponen fisik ke dalam kotak FAST sehingga alur logika menjadi kaku.</p>
  </details>
  <details>
  <summary><h3>D. Menempatkan Fungsi Sekunder 'Kapan' (When?) dan Fungsi Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi diagram dengan fitur keamanan, keandalan, dan kenyamanan yang berjalan bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memposisikan fungsi keselamatan, estetika, dan perlindungan di atas/bawah jalur kritis sesuai aturan FAST.</p>
  <h4>Poin bahasan</h4><p>All-the-time functions (berjalan sepanjang waktu, misalnya 'melindungi pengguna', 'mencegah korosi'); same-time / when functions (terjadi hanya saat fungsi tertentu aktif, misalnya 'mengurangi getaran').</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut konvensi FAST: fungsi sepanjang waktu diletakkan di area atas kanan diagram, sedangkan fungsi yang aktif bersamaan dengan satu kotak kritis dihubungkan vertikal di bawah kotak tersebut. (Rujukan: SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penataan: (1) pisahkan fungsi yang selalu aktif (misalnya 'mematuhi standar keamanan') ke sudut atas; (2) hubungkan fungsi pendukung lokal (misalnya 'menyerap panas' di bawah 'mengubah energi') secara vertikal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bor tangan, 'mencegah sengatan listrik' berjalan sepanjang waktu (di atas), sedangkan 'mengeluarkan debu panas' terjadi saat motor aktif (vertikal di bawah 'menghasilkan torsi'). Latihan: tempatkan fungsi 'mempermudah genggaman' dan 'mencegah karat' pada sketsa FAST sebuah obeng.</p>
  <h4>Batas Cakupan</h4><p>Tetap jaga diagram sederhana agar mudah dipahami peserta rapat lintas bidang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.C. Mengantar ke pemanfaatan FAST untuk memicu biaya di Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh fungsi keselamatan dan estetika di dalam jalur kritis horizontal sehingga diagram tampak kacau.</p>
  </details>
  <details>
  <summary><h3>E. Mengaitkan Biaya dan Ide Baru Langsung pada Kotak Diagram FAST</h3></summary>
  <p><strong>Catatan:</strong> Mengubah diagram FAST dari sekadar gambar teori menjadi alat bidik penghematan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis nominal biaya BOM tepat di bawah tiap kotak fungsi untuk menyoroti kotak termahal.</p>
  <h4>Poin bahasan</h4><p>Cost-loaded FAST diagram; sasaran brainstorming kreatif terfokus; eliminasi fungsi cabang berbiaya tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menempelkan angka biaya tepat pada kotak FAST, tim dapat langsung menunjuk fungsi mana yang memakan biaya tak seimbang terhadap posisinya di jalur kritis. (Rujukan: SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pindahkan total biaya baris dari Matriks Fungsi–Biaya (Bab 8.D) ke masing-masing kotak FAST; (2) lingkari 2–3 kotak dengan biaya terbesar; (3) fokuskan curah pendapat pada 'cara baru apa untuk menjawab pertanyaan HOW di kotak ini?'.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kotak 'menyalurkan torsi' menyumbang Rp 76.000 (38%) sedangkan 'mengemas estetika' menyumbang Rp 24.000 (12%) pada bor tangan Rp 200.000, tim dapat langsung membedah kotak estetika dan transmisi terlebih dahulu. Latihan: identifikasi kotak mana yang paling menarik diserang jika dua kotak menghabiskan 70% biaya produk.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan data biaya yang wajar dari Bab 3 agar arah prioritas akurat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.D dan Bab 9.C–9.D. Langsung diteruskan pada penghitungan Indeks Nilai di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membuat diagram FAST yang indah di papan tulis lalu meninggalkannya tanpa pernah menempelkan angka biaya atau menggunakannya untuk menggali ide baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Evaluasi Nilai: Indeks Nilai Fungsi terhadap Biaya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonversi peta fungsi dan data biaya menjadi angka pemeringkat objektif menggunakan Indeks Nilai (Value Index) guna memastikan usaha Value Engineering diarahkan pada fungsi yang paling timpang.</p>
  <details>
  <summary><h3>A. Menghitung Bobot Kepentingan Fungsi (Function Weighting)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan persentase kontribusi setiap fungsi terhadap nilai produk di mata pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bobot persentase fungsi yang berjumlah tepat 100% melalui perbandingan berpasangan (pairwise comparison) sederhana.</p>
  <h4>Poin bahasan</h4><p>Bobot fungsi (%F); perbandingan berpasangan (A vs B lebih penting mana dan seberapa kuat); konsensus tim lintas fungsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Total bobot seluruh fungsi dalam satu produk wajib sama dengan 100% (Σ %F_i = 100%). (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembobotan: (1) daftar 4–7 fungsi utama produk; (2) bandingkan berpasangan satu per satu; (3) jumlahkan skor tiap fungsi; (4) normalisasi setiap skor dibagi total skor agar membentuk persentase 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bor tangan: menghasilkan torsi putar = 35%, mencengkeram mata bor = 25%, melindungi &amp; menggenggam = 20%, mengatur kecepatan = 12%, serta estetika &amp; kemasan premium = 8% (total tepat 100%). Latihan: berikan bobot persentase masuk akal untuk empat fungsi utama sebuah payung lipat.</p>
  <h4>Batas Cakupan</h4><p>Bobot bersifat subjektif terstruktur; gunakan masukan suara pelanggan/pemasaran agar tidak bias rekayasa semata.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.B. Menjadi pembilang pada rumus Indeks Nilai di Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Memberi bobot sama rata kepada semua fungsi sehingga fitur kosmetik kecil dianggap setara dengan fungsi keselamatan inti.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Indeks Nilai (Value Index / VI) dan Cara Membacanya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara langsung persentase manfaat dengan persentase biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Indeks Nilai tiap fungsi dan menafsirkan apakah biaya sebuah fungsi sudah wajar, terlalu murah, atau terlalu boros.</p>
  <h4>Poin bahasan</h4><p>Persentase fungsi (%F); persentase biaya (%C = biaya_fungsi / total_biaya × 100%); Indeks Nilai VI = %F / %C.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpretasi nilai: VI ≈ 1,0 menunjukkan keseimbangan wajar antara kepentingan dan biaya; VI di bawah 1,0 (misalnya 0,67) menandakan **biaya terlalu besar relatif terhadap fungsinya** (prioritas VE tinggi); VI di atas 1,0 menandakan fungsi bernilai sangat efisien (atau berisiko terlalu dihemat bila ekstrem). (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) pastikan Σ %F = 100% dan Σ %C = 100%; (2) hitung VI = %F / %C untuk tiap fungsi; (3) urutkan dari VI terkecil ke terbesar untuk menentukan daftar sasaran perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bor tangan (total biaya Rp 200.000): fungsi 'estetika &amp; kemasan premium' memiliki %F = 8% dan biaya Rp 24.000 (%C = 12,0%), menghasilkan VI = 8 / 12 = 0,67 (target VE nomor 1!). Sementara itu, fungsi 'menghasilkan torsi putar' (%F = 35%, %C = 38,0%) memberi VI = 0,92. Latihan: hitung VI untuk fungsi yang memiliki %F = 20% dan %C = 10%.</p>
  <h4>Batas Cakupan</h4><p>Indeks Nilai adalah alat penyaring relatif dalam satu produk, bukan untuk dibandingkan lintas industri berbeda.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.D dan Bab 10.A. Dipakai penuh dalam studi kasus Bor Tangan di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap VI di atas 1,5 selalu sempurna padahal dalam beberapa kasus itu bisa berarti komponen keselamatan penting diberi anggaran terlalu tipis.</p>
  </details>
  <details>
  <summary><h3>C. Grafik Peringkat Nilai (Value Matrix) untuk Rapat Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil analisis fungsi-biaya secara visual agar mudah dibaca pengambil keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi setiap fungsi pada kuadran sumbu horizontal %C dan sumbu vertikal %F.</p>
  <h4>Poin bahasan</h4><p>Garis diagonal keseimbangan (%F = %C, yaitu VI = 1,0); area di bawah diagonal (boros / perlu perbaikan); area di atas diagonal (efisien).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi yang terletak jauh di kanan-bawah diagonal adalah penyumbang pemborosan terbesar karena memakan proporsi uang tinggi dengan kontribusi nilai relatif kecil. (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur visual: (1) buat sumbu X (%C) dan sumbu Y (%F) berskala sama; (2) tarik garis lurus y = x; (3) plot titik untuk tiap fungsi; (4) soroti titik di bawah garis dengan warna berbeda sebagai target utama ide baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam plot bor tangan, titik 'estetika &amp; kemasan' (12%, 8%) jelas jatuh di bawah garis keseimbangan, sementara 'housing' (17%, 20%) dan 'chuck' (22%, 25%) duduk rapi di atas garis. Latihan: tentukan di kuadran mana letak fungsi (%C = 40%, %F = 15%).</p>
  <h4>Batas Cakupan</h4><p>Jangan menyembunyikan nilai absolut rupiah di balik persentase karena fungsi kecil yang boros bisa saja bernilai rupiah sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10.B. Menguatkan prioritas di Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Memfokuskan rapat hanya pada satu fungsi ber-VI rendah tetapi berbiaya total Rp 1.000 sambil mengabaikan fungsi bernilai Rp 76.000.</p>
  </details>
  <details>
  <summary><h3>D. Menyeimbangkan Indeks Nilai dengan Nominal Rupiah Absolut</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan mengejar perbaikan persentase besar pada item yang nominal rupiahnya sepele.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan nilai VI dengan selisih biaya absolut agar dampak penghematan benar-benar signifikan.</p>
  <h4>Poin bahasan</h4><p>Biaya sasaran seimbang = %F_i × Total_Biaya; potensi hemat maksimum = Biaya_Aktual − (%F_i × Total_Biaya).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh hitung: pada produk Rp 200.000, fungsi dengan %F = 8% memiliki biaya seimbang sekitar Rp 16.000. Karena biaya aktualnya Rp 24.000, indikasi ruang perbaikan awalnya sekitar Rp 8.000/unit. (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah prioritas ganda: (1) hitung VI untuk semua fungsi; (2) hitung indikasi selisih rupiah terhadap garis seimbang; (3) prioritaskan perbaikan yang memiliki VI rendah sekaligus selisih rupiah besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghemat Rp 8.000 dari fungsi estetika/kemasan (Rp 24.000 menjadi Rp 16.000) memberi dampak bisnis jauh lebih besar daripada memotong setengah harga stiker peringatan dari Rp 400 ke Rp 200. Latihan: hitung indikasi biaya seimbang untuk fungsi torsi (%F = 35%) pada total produk Rp 200.000.</p>
  <h4>Batas Cakupan</h4><p>Indikasi biaya seimbang bersifat panduan arah; hasil penghematan nyata tetap harus diuji kelayakan teknisnya.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10.B–10.C. Menyiapkan masuk ke Target Costing di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap selisih rupiah di atas garis seimbang pasti dapat dipangkas 100% tanpa memperhitungkan batasan proses manufaktur.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Evaluasi Indeks Nilai pada Produk Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan penguasaan perhitungan VI sebelum diterapkan pada studi kasus besar Bab 20.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan lengkap bobot fungsi, persentase biaya, dan indeks nilai untuk satu produk meja kerja.</p>
  <h4>Poin bahasan</h4><p>Tabel latihan 4 baris komponen/fungsi: lampu meja (menghasilkan cahaya, mengarahkan posisi, menopang stabilitas, estetika sakelar/kabel).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi kunci: pastikan Σ %F = 100%, Σ biaya = total produk, Σ %C = 100%, dan VI = %F / %C. (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) susun 4 fungsi dengan total biaya misalnya Rp 100.000; (2) isi estimasi biaya tiap fungsi; (3) tentukan bobot %F berdasarkan survei kecil rekan tim; (4) hitung VI dan pilih satu fungsi target VE.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika fungsi 'menopang stabilitas' memakan Rp 35.000 (35%) padahal bobotnya hanya 20%, maka VI = 0,57—sinyal kuat bahwa alas lampu terlalu berat/mahal sehingga perlu dicari solusi pemberat atau geometri kaki lebih efisien. Latihan: lengkapi tabel untuk tiga fungsi sisanya pada produk lampu meja tersebut.</p>
  <h4>Batas Cakupan</h4><p>Gunakan angka aktual dari BOM saat mempraktikkan metode ini di proyek nyata.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10.A–10.D. Menutup alat evaluasi nilai sebelum memasuki Target Costing (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pemeriksaan jumlah total kolom sehingga persentase %F tidak tepat 100% dan mengacaukan semua angka VI.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Target Costing: Menurunkan Batas Biaya dari Harga Pasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik arah berpikir tradisional ('biaya + laba = harga jual') menjadi pendekatan berbasis pasar ('harga pasar − target laba = batas biaya maksimal') agar produk yang dirancang benar-benar laku dijual.</p>
  <details>
  <summary><h3>A. Pergeseran Paradigma: Cost-Plus Pricing vs Target Costing</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pasar sering menolak harga hasil hitungan tradisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan rumus penetapan harga cost-plus dengan rumus batas biaya target costing.</p>
  <h4>Poin bahasan</h4><p>Cost-plus (berorientasi pabrik internal); Target Costing (berorientasi harga yang bersedia dibayar pasar); batas biaya produksi (allowable cost).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Target Costing (Ulrich et al., 2020): C_target = P_pasar × (1 − m_target), di mana P_pasar adalah harga jual kompetitif pasar dan m_target adalah margin laba kotor sasaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) riset harga pesaing sekelas di pasar; (2) tentukan margin laba kotor yang wajib dicapai perusahaan; (3) hitung C_target sebagai plafon keras bagi tim perancang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk produk yang hanya laku di pasar pada harga P_pasar = Rp 250.000 dengan target margin 30%, batas biaya maksimalnya adalah C_target = Rp 250.000 × (1 − 0,30) = Rp 175.000. Latihan: hitung C_target bila pesaing memaksa harga pasar turun ke Rp 220.000 dengan margin tetap 30%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi promosi potongan harga sementara atau penetrasi pasar rugi awal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.B. Menjadi dasar perhitungan kesenjangan biaya di Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Merancang produk mewah hingga selesai lalu berharap bagian pemasaran sanggup menjualnya berapa pun harga yang muncul dari hitungan cost-plus.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Kesenjangan Biaya (Cost Gap) Sejak Tahap Desain</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa jauh desain saat ini melampaui batas anggaran pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih antara estimasi biaya berjalan (C_current) dengan C_target dan persentase penghematan yang wajib dicari.</p>
  <h4>Poin bahasan</h4><p>Current/drifting cost (estimasi biaya berdasarkan rancangan sekarang); Target cost; Cost gap = C_current − C_target.</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase pengurangan wajib = [(C_current − C_target) / C_current] × 100%. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) susun estimasi biaya detail desain awal (Bab 3); (2) bandingkan terhadap C_target; (3) jika C_current melebihi C_target, nyatakan proyek masuk tahap penutupan kesenjangan biaya memakai DFM/DFA dan VE.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan C_target = Rp 175.000 dan estimasi desain awal C_current = Rp 198.000, terdapat kesenjangan biaya (cost gap) sebesar Rp 23.000 per unit atau 11,6% dari biaya sekarang yang harus dipangkas sebelum rilis produksi. Latihan: jika C_current berhasil turun ke Rp 180.000, berapa persen lagi gap yang tersisa?</p>
  <h4>Batas Cakupan</h4><p>Tidak membenarkan pemangkasan biaya dengan cara memanipulasi asumsi overhead di atas kertas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.A dan Bab 11.A. Menjadi jembatan ke Bab 11.C (pemecahan target) dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cost gap 10%–15% saat rapat tinjauan desain dengan asumsi 'nanti di pabrik juga turun sendiri'.</p>
  </details>
  <details>
  <summary><h3>C. Memecah Target Biaya ke Tingkat Sub-Rakitan dan Komponen</h3></summary>
  <p><strong>Catatan:</strong> Membagi beban penghematan secara adil dan terarah kepada tiap bagian tim desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendistribusikan angka C_target produk akhir menjadi pagu biaya masing-masing modul/sub-rakitan.</p>
  <h4>Poin bahasan</h4><p>Target cost decomposition; alokasi proporsional terhadap bobot fungsi (Bab 10) vs pemotongan seragam; tanggung jawab anggaran per insinyur.</p>
  <h4>Definisi &amp; notasi</h4><p>Memotong semua sub-rakitan sebesar 11,6% rata adalah cara malas dan berbahaya; alokasi ideal mengikuti potensi nilai fungsi dan indikasi biaya seimbang dari analisis VE. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dekomposisi: (1) tentukan total gap yang wajib ditutup (misalnya Rp 23.000); (2) periksa modul mana yang memiliki VI paling rendah atau jumlah sekrup terbanyak; (3) bebankan target penghematan lebih besar ke modul tersebut dan jaga ketat modul keselamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bor tangan ber-gap Rp 23.000, sub-rakitan kemasan/estetika diberi target turun Rp 8.000, housing/rakitan luar Rp 9.000 (melalui DFA), dan motor/transmisi Rp 6.000, sehingga total penghematan tepat Rp 23.000. Latihan: distribusikan target penghematan Rp 15.000 ke tiga modul pompa (rumah, impeler, pengikat/seal) dengan alasan teknis.</p>
  <h4>Batas Cakupan</h4><p>Keberhasilan butuh kolaborasi antar-penanggung jawab modul agar penghematan satu sisi tidak melempar beban biaya ke modul lain.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10.D dan Bab 11.B. Terkait dengan alur kerja Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menuntut penurunan biaya yang sama besar dari komponen keselamatan inti yang sudah sangat tipis marginnya.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Perangkap Mematok Harga Pasar Secara Asal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan angka P_pasar berpijak pada data persaingan nyata, bukan angan-angan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi rentang harga jual kompetitor untuk fitur dan mutu yang benar-benar sebanding.</p>
  <h4>Poin bahasan</h4><p>Produk pembanding sekelas (apples-to-apples); variasi harga ritel vs harga keluar pabrik (ex-factory price); margin saluran distribusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan fatal: memakai harga jual toko daring (yang sudah berisi biaya iklan/komisi/margin pengecer) sebagai P_pasar pabrik tanpa memotong rantai distribusi. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi: (1) kumpulkan minimal 3 produk pesaing sekelas; (2) pisahkan harga eceran konsumen dari harga jual produsen; (3) pastikan fitur dasar pesaing selaras dengan spesifikasi produk kita.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah bor dijual eceran Rp 400.000 namun potongan distribusi/ritel menyerap 37,5%, maka pendapatan bersih pabrik hanyalah Rp 250.000—angka itulah yang menjadi dasar sahih perhitungan C_target. Latihan: hitung harga ex-factory jika harga ritel Rp 300.000 dan margin saluran distribusi 30%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis elastisitas harga mikroekonomi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.A. Menutup celah salah hitung pemasukan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan harga eceran tertinggi pesaing premium sebagai acuan untuk produk kelas ekonomis.</p>
  </details>
  <details>
  <summary><h3>E. Melacak Penutupan Kesenjangan Biaya Sepanjang Proyek</h3></summary>
  <p><strong>Catatan:</strong> Memantau apakah ide-ide penghematan benar-benar menutup cost gap menuju rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat papan pantau sederhana (waterfall / bridge) dari C_current awal menuju C_target.</p>
  <h4>Poin bahasan</h4><p>Cost reduction waterfall; status ide (diusulkan, sedang divalidasi, disetujui); disiplin pemantauan mingguan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya penghematan dari ide yang sudah lolos uji teknis dan gambar kerja yang boleh dicatat sebagai penutup cost gap resmi. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemantauan: (1) mulai grafik jembatan dari C_current (Rp 198.000); (2) kurangkan tiap ide tervalidasi (DFM, VE, pemasok); (3) periksa apakah ujung kanan jembatan sudah menyentuh atau berada di bawah C_target (Rp 175.000).</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik jembatan menunjukkan: Awal Rp 198.000 menjadi DFA kurangi sekrup (-Rp 7.000) menjadi VE kemasan (-Rp 8.000) menjadi Seragamkan ketebalan pelat (-Rp 9.000) menjadi Proyeksi akhir Rp 174.000 (berhasil melewati target Rp 175.000!). Latihan: susun daftar empat ide berstatus 'disetujui' vs 'masih usulan' untuk menjaga kejujuran laporan proyek.</p>
  <h4>Batas Cakupan</h4><p>Hindari memasukkan ide berisiko tinggi yang belum diuji ke dalam proyeksi biaya akhir.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.B–11.C. Mengantar menuju taktik pemotongan biaya tanpa mengorbankan fungsi di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim gap sudah tertutup dengan mencampurkan ide spekulatif yang belum disetujui tim kualitas maupun manufaktur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Menutup Kesenjangan Biaya (Cost Gap) tanpa Mengorbankan Fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah empat tuas utama rekayasa untuk memangkas biaya menuju C_target secara sehat—menyederhanakan fungsi berlebih, mengonsolidasikan komponen, melonggarkan toleransi non-kritis, dan memilih proses yang tepat.</p>
  <details>
  <summary><h3>A. Empat Tuas Rekayasa Pengurangan Biaya yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan urutan prioritas taktik penutupan cost gap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih taktik mana yang menghasilkan penghematan tercepat dengan risiko terendah terhadap kepuasan pengguna.</p>
  <h4>Poin bahasan</h4><p>Tuas 1: Eliminasi komponen/fitur non-fungsional (DFM/DFA). Tuas 2: Relaksasi toleransi &amp; kekasaran non-kritis. Tuas 3: Substitusi material setara fungsi. Tuas 4: Optimasi proses &amp; kemasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Ulrich et al. (2020) dan Boothroyd et al. (2011), mengeliminasi komponen dan melonggarkan spesifikasi berlebih umumnya jauh lebih efektif daripada menawar harga pemasok secara paksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksekusi: (1) uji apakah ada fitur dengan bobot fungsi nol/sangat rendah; (2) jalankan daftar periksa pengurangan part Buku 64; (3) koreksi toleransi yang lebih ketat dari kebutuhan fungsional; (4) evaluasi ulang material/proses.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit penutup sakelar, menghapus lubang hias samping (menghapus slider mold) dan menyatukan dua ukuran baut menjadi satu memberikan penghematan lebih besar dan risiko lebih rendah dibanding menipiskan dinding di bawah batas aman. Latihan: urutkan empat ide penghematan sebuah meja lipat dari risiko terendah ke tertinggi.</p>
  <h4>Batas Cakupan</h4><p>Keempat tuas tidak boleh mengorbankan standar keselamatan wajib atau fungsi inti produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.B. Melanjutkan rincian taktik di Bab 12.B–12.E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan harga pemasok tanpa mau menyentuh gambar desain sendiri yang boros.</p>
  </details>
  <details>
  <summary><h3>B. Menghapus 'Fitur Emas' (Gold-Plating) yang Tak Diminta Pasar</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi dan memangkas fitur tambahan buatan insinyur yang jarang dimanfaatkan pengguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan data umpan balik pengguna atau bobot fungsi untuk membuang fitur mahal berdaya guna rendah.</p>
  <h4>Poin bahasan</h4><p>Gold-plating (fitur mewah di luar ekspektasi pelanggan); biaya verifikasi dan perakitan tambahan yang menyertai setiap fitur ekstra.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: setiap fitur tambahan bukan hanya menambah biaya bahan komponennya, tetapi juga menambah risiko rusak, ruang papan kontrol, dan beban garansi. (Rujukan: Miles, 1972; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) daftar semua fitur sekunder produk; (2) tanyakan 'apakah pembeli mau membayar selisih harga hanya demi fitur ini?'; (3) bila tidak, hapus atau pindahkan menjadi aksesori opsional terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan lampu indikator tiga warna di sisi belakang alat ukur yang biasanya menghadap tembok hanya menambah PCB, LED, lubang casing, dan waktu rakit tanpa dirasakan pengguna. Latihan: sebutkan dua contoh fitur gold-plating yang sering muncul pada alat dapur atau aksesori komputer.</p>
  <h4>Batas Cakupan</h4><p>Jangan menghapus fitur diferensiasi utama yang memang dijanjikan dalam strategi merek produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8.B dan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah banyak tombol dan lampu kecil otomatis menaikkan persepsi nilai di mata semua segmen pembeli.</p>
  </details>
  <details>
  <summary><h3>C. Substitusi Komponen Kustom dengan Item Katalog Pasar (COTS)</h3></summary>
  <p><strong>Catatan:</strong> Menghapus biaya desain, perkakas, dan pengujian komponen yang sudah banyak diproduksi massal oleh spesialis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti poros, braket, atau konektor kustom buatan sendiri dengan ukuran standar katalog siap beli.</p>
  <h4>Poin bahasan</h4><p>Komponen COTS (Commercial Off-The-Shelf); skala ekonomi pabrik spesialis; kecepatan pengadaan dan ketersediaan suku cadang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah biaya: komponen kustom hanya layak bila tidak ada satu pun ukuran katalog standar yang mendekati fungsi dan ruang yang dibutuhkan. (Rujukan: Miles, 1972; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah substitusi: (1) periksa seluruh komponen kustom kecil pada BOM; (2) cari apakah ada padanan katalog (misalnya pin pasak standar, pegas tekan katalog, gagang jadi); (3) sedikit sesuaikan lubang dudukan agar cocok dengan barang katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti roda gigi plastik cetak kustom kecil dengan roda gigi standar katalog bervolume jutaan unit menghapus investasi mold khusus sekaligus memangkas biaya satuan hingga separuh. Latihan: identifikasi dua bagian pada proyek mekanik kampus yang seharusnya dibeli sebagai item katalog standar.</p>
  <h4>Batas Cakupan</h4><p>Pastikan kontinuitas pasokan pemasok katalog agar tidak terjadi penghentian produksi mendadak (end-of-life).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.D dan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Membuat baut khusus atau ring berdimensi ganjil dari mesin bubut hanya karena sedikit menghemat ruang 0,5 mm.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Risiko Penurunan Mutu yang Merugikan Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menjaga batas tegas antara efisiensi nilai (VE) dan pemangkasan kualitas ceroboh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan uji validasi keandalan singkat untuk setiap ide penghematan biaya sebelum disetujui.</p>
  <h4>Poin bahasan</h4><p>Uji fungsi minimum; faktor keamanan minimum; batas keausan wajar; pemantauan biaya garansi (dibahas penuh di Bab 14).</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut Miles (1972) dan SAVE International (2020), pemotongan biaya hanya sah sebagai keberhasilan Value Engineering apabila mutu fungsional dan keselamatan tetap terjaga penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengaman: (1) tiap ide hemat wajib disertai catatan 'apa risiko kegagalan baru yang mungkin timbul?'; (2) jalankan uji fisik (beban, jatuh, buka-tutup, panas) pada sampel hasil ubahan; (3) batalkan ide jika memicu kerusakan dini.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti bantalan bola baja tertutup menjadi bushing plastik murah pada poros motor berkecepatan tinggi memang menghemat biaya BOM, tetapi bisa memicu panas berlebih dan klaim garansi dalam beberapa bulan. Latihan: sebutkan satu uji sederhana wajib sebelum menyetujui penggantian sekrup baja dengan sekrup plastik/snap-fit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar pengujian keandalan statistik Weibull (ranah Buku 65).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.B dan Bab 12.A. Berhubungan langsung dengan Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerima laporan penghematan biaya departemen desain tanpa meminta bukti uji ketahanan pada versi murahnya.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas Pelaksanaan Ide dengan Matriks Dampak vs Kemudahan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan pengerjaan penghematan agar hasil besar diraih lebih awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh ide hasil brainstorming ke dalam empat kuadran: Quick Wins, Proyek Besar, Tambahan Minor, dan Hindari.</p>
  <h4>Poin bahasan</h4><p>Dampak penghematan rupiah/unit (tinggi vs rendah); usaha/biaya implementasi &amp; risiko (mudah vs sulit).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadran Quick Wins (hemat besar + mudah/cepat diubah tanpa ganti mold) wajib dieksekusi pertama untuk langsung menggerus cost gap. (Rujukan: Miles, 1972; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) kumpulkan 10–15 ide penghematan; (2) beri estimasi kasar penghematan per unit dan waktu/biaya revisi; (3) plot ke matriks 2×2; (4) jadwalkan Quick Wins minggu ini dan proyek perubahan perkakas ke rilis generasi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus 4 ring pegas lepas (diganti sekrup flens) adalah Quick Win karena menghemat komponen tanpa mengubah baja mold. Sebaliknya, mengganti bodi logam cor menjadi cetak injeksi plastik masuk kategori proyek besar jangka menengah. Latihan: klasifikasikan tiga ide penghematan pada produk pilihan Anda ke kuadran matriks 2×2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup jadwal Gantt proyek menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.C dan Bab 12.A–12.D.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan seluruh energi tim mengejar satu ide berisiko tinggi sementara tiga Quick Wins mudah dibiarkan tak dikerjakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Trade-Off Performa terhadap Biaya dalam Keputusan Spesifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menimbang secara rasional titik temu antara peningkatan kinerja teknis dan lonjakan biaya yang menyertainya agar spesifikasi produk tidak melampaui kurva nilai ekonomis.</p>
  <details>
  <summary><h3>A. Hukum Hasil yang Menurun (Diminishing Returns) pada Performa Produk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa peningkatan kecil di dekat batas ekstrem teknologi selalu memakan biaya sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk kurva biaya terhadap performa teknis untuk menemukan titik 'cukup baik' (sweet spot).</p>
  <h4>Poin bahasan</h4><p>Kurva biaya–performa eksponensial; diminishing returns; spesifikasi berlebihan (over-spec); batas kebutuhan nyata pengguna.</p>
  <h4>Definisi &amp; notasi</h4><p>Meningkatkan efisiensi pompa atau akurasi sensor dari 90% ke 95% mungkin hanya menaikkan biaya 15%, tetapi mengejar dari 98% ke 99,5% sering kali menggandakan biaya komponen dan pengujian. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) plot dua atau tiga tingkat spesifikasi kandidat terhadap estimasi biayanya; (2) tandai batas minimum kepuasan pasar; (3) periksa apakah tambahan biaya untuk tingkat tertinggi sebanding dengan tambahan harga yang mau dibayar pembeli.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bor tangan rumah tangga, meningkatkan masa pakai sikat karbon dari 100 jam menjadi 1.000 jam (kelas industri berat) melipatgandakan biaya motor padahal pengguna rumah tangga rata-rata memakainya hanya beberapa jam setahun. Latihan: berikan satu contoh diminishing returns pada spesifikasi sepeda komuter atau kipas angin meja.</p>
  <h4>Batas Cakupan</h4><p>Untuk produk dirgantara atau alat medis kritis nyawa, margin keselamatan ekstrem tetap diwajibkan oleh regulasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.D dan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih tingkat spesifikasi tertinggi di katalog pemasok hanya agar terlihat paling unggul di lembar brosur.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Matriks Keputusan Berbobot (Biaya vs Performa)</h3></summary>
  <p><strong>Catatan:</strong> Memberi cara terstruktur untuk memilih antara beberapa alternatif desain yang saling beradu unggul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skor total berbobot yang memasukkan performa teknis, kemudahan produksi, dan biaya secara transparan.</p>
  <h4>Poin bahasan</h4><p>Kriteria evaluasi; bobot kepentingan (total 100%); skala skor 1–5; skor tertimbang total = Σ (bobot_j × skor_j).</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan kehati-hatian: jangan membiarkan kriteria biaya mendapat bobot terlalu kecil jika proyek memiliki plafon C_target keras. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) tetapkan 4–6 kriteria (termasuk biaya unit dan biaya perkakas); (2) sepakati bobot antar-anggota tim sebelum menilai; (3) beri skor berbasis bukti untuk tiap alternatif desain; (4) kalikan dan jumlahkan skor total.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pemilihan jenis motor untuk kipas kecil, motor DC brushless mendapat skor tinggi di efisiensi dan hening tetapi skor lebih rendah di biaya unit dibanding motor induksi AC. Dengan bobot Efisiensi 30%, Kebisingan 20%, dan Biaya Unit 50%, motor DC brushless (skor 5, 5, 2) memperoleh nilai 0,30×5 + 0,20×5 + 0,50×2 = 3,50, sedangkan motor induksi AC (skor 3, 3, 5) memperoleh 0,30×3 + 0,20×3 + 0,50×5 = 4,00. Matriks berbobot membantu tim memutuskan secara objektif sesuai target pasar. Latihan: buat matriks sederhana 3 kriteria × 2 alternatif untuk memilih bahan casing power bank.</p>
  <h4>Batas Cakupan</h4><p>Matriks berbobot membantu diskusi tim, bukan pengganti uji kelayakan mutlak (pass/fail) keselamatan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10.A dan Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Mengubah-ubah bobot kriteria setelah skor keluar hanya agar alternatif favorit perancang tetap menang.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Konsep Elastisitas Harga–Fitur untuk Keputusan Tambahan</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah sebuah peningkatan performa layak dimasukkan ke harga jual produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tambahan biaya fitur (ΔC) terhadap tambahan nilai jual yang dirasakan pembeli (ΔP).</p>
  <h4>Poin bahasan</h4><p>Tambahan biaya manufaktur per unit (ΔC); kesediaan membayar pelanggan (willingness to pay, ΔP); syarat ekonomi penambahan fitur (ΔP harus cukup menutup ΔC dan margin).</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah margin aman: jika target margin perusahaan 30%, maka fitur tambahan berbiaya ΔC = Rp 14.000 baru impas marginnya bila pasar mau membayar tambahan harga ΔP = 14.000 / 0,70 = Rp 20.000. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung ΔC akibat peningkatan spesifikasi; (2) tanyakan tim pemasaran/riset pasar apakah konsumen mau membayar kenaikan ΔP yang menutup margin; (3) jika tidak, tahan fitur tersebut untuk varian premium.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah layar LCD berwarna berbiaya Rp 35.000 pada pengukur tekanan angin manual mungkin hanya menaikkan nilai jual Rp 25.000 di mata pelanggan—keputusan itu justru merusak margin. Latihan: hitung kenaikan harga jual minimum agar fitur baru berbiaya Rp 21.000 tetap mempertahankan margin 30%.</p>
  <h4>Batas Cakupan</h4><p>Estimasi kesediaan membayar pasar berada di ranah pemasaran; perancang memakai data tersebut sebagai masukan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.B dan Bab 11.A.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan fitur mahal hanya karena selisih biayanya tampak kecil terhadap harga jual tanpa memeriksa margin persentasenya.</p>
  </details>
  <details>
  <summary><h3>D. Menawarkan Varian Bertingkat (Good–Better–Best) untuk Menjaga Nilai</h3></summary>
  <p><strong>Catatan:</strong> Mengakomodasi segmen pasar sensitif harga sekaligus segmen performa tinggi tanpa mengorbankan margin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan platform bersama (modularitas) agar versi dasar berbiaya rendah dan versi premium berbagi perkakas inti.</p>
  <h4>Poin bahasan</h4><p>Arsitektur platform produk; lini Good (dasar, biaya minimal), Better (seimbang), Best (fitur penuh, margin tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip hemat tooling: seluruh varian Good–Better–Best sedapat mungkin berbagi rangka utama dan cetakan mahal yang sama, lalu dibedakan pada modul luar murah atau aksesori. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) definisikan fungsi wajib yang dimiliki ketiga varian; (2) isolasi fitur pembeda premium menjadi modul pasang-cepat; (3) uji apakah varian dasar masih menguntungkan pada harga pasar terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lini bor tangan, ketiga varian memakai casing cetakan dan pegangan yang identik, sementara versi Better/Best dibedakan dari kapasitas baterai dan tambahan chuck logam tanpa kunci. Latihan: rancang perbedaan modul sederhana untuk lini Good–Better sebuah kipas angin meja.</p>
  <h4>Batas Cakupan</h4><p>Hindari terlalu banyak variasi kecil (SKU sprawl) yang menaikkan kerumitan gudang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13.C dan konsep modularitas Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Membuat tiga desain cetakan bodi yang berbeda total untuk varian dasar, menengah, dan premium.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Keputusan Trade-Off Spesifikasi untuk Peninjauan Ulang</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan alasan pemilihan spesifikasi agar mudah dievaluasi bila harga komponen berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat batas toleransi keputusan (misalnya 'pakai Aluminium hanya bila selisih harga terhadap Baja kurang dari Rp X').</p>
  <h4>Poin bahasan</h4><p>Decision threshold; pencatatan asumsi volume dan harga pasar pada saat keputusan diambil.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi keputusan spesifikasi memudahkan generasi tim berikutnya menilai apakah kompromi lama masih berlaku saat kondisi pasar berubah. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) catat dua opsi yang dipertandingkan beserta angka biaya/performanya; (2) nyatakan pemicu kapan opsi yang kalah akan diambil kembali; (3) lampirkan pada berkas tinjauan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan tertulis menjelaskan bahwa rumah pompa dipilih dari plastik ABS alih-alih aluminium cor selama suhu fluida kerja di bawah 50°C dan volume di atas 5.000 unit/tahun. Latihan: tulis satu kalimat pemicu keputusan ulang untuk memilih motor brushless dibanding motor sikat karbon.</p>
  <h4>Batas Cakupan</h4><p>Berjalan beriringan dengan Bab 21 (dokumentasi asumsi estimasi).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13.A–13.D. Menuju biaya tersembunyi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan kompromi performa vs biaya hanya lewat percakapan lisan tanpa catatan tertulis di dokumen proyek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Biaya Tersembunyi: Garansi, Rework, dan Kegagalan Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas pandangan biaya dari harga keluar pintu pabrik (factory gate cost) ke beban finansial nyata akibat produk cacat, perbaikan ulang, dan klaim garansi di tangan pelanggan.</p>
  <details>
  <summary><h3>A. Biaya Kualitas Buruk (Cost of Poor Quality / COPQ)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan empat kantong biaya akibat kegagalan mutu produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan biaya pencegahan, biaya penilaian, biaya kegagalan internal (rework/scrap), dan biaya kegagalan eksternal (garansi/retur).</p>
  <h4>Poin bahasan</h4><p>COPQ: scrap dan rework di pabrik (internal); ongkos kirim balik, ganti unit, teknisi lapangan, dan rusaknya reputasi merek (eksternal).</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum, biaya memperbaiki satu cacat di tangan pelanggan (eksternal) jauh lebih mahal dibandingkan mencegahnya di tahap desain atau menangkapnya di jalur produksi (Ulrich et al., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kesadaran biaya: (1) saat mengevaluasi penghematan komponen murah, taksir risiko tingkat kegagalan; (2) kalikan peluang gagal dengan biaya penanganan klaim garansi per unit; (3) tambahkan ke perbandingan biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu sakelar murah menghemat Rp 5.000/unit tetapi menaikkan tingkat kerusakan dari 0,5% ke 4% sementara biaya satu klaim garansi (kirim + ganti + layanan) Rp 250.000, maka tambahan beban garansi per unit terjual adalah (0,04 − 0,005) × 250.000 = Rp 8.750/unit—jauh lebih mahal dari penghematannya! Latihan: hitung beban garansi rata-rata per unit jika tingkat gagal 2% dan biaya klaim Rp 150.000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis distribusi kegagalan statistik Weibull atau MTBF (cakupan Buku 65 dan rumpun Teknik Keandalan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12.D. Langsung berlanjut ke biaya perbaikan/servis di Bab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi desain murah hanya dari angka BOM pabrik tanpa pernah melihat data historis tingkat klaim garansi.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Rework dan Scrap di Lantai Produksi akibat Desain Rentan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fitur desain sulit (seperti salah pasang terbalik) dengan pemborosan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir beban tersembunyi akibat komponen sering cacat rakit atau tidak lolos uji akhir.</p>
  <h4>Poin bahasan</h4><p>First-pass yield (persentase unit lulus uji pertama kali tanpa bongkar ulang); biaya waktu teknisi rework; risiko kerusakan sekunder saat bongkar ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali unit harus dibongkar dan dirakit ulang akibat baut selek atau komponen terbalik, biaya perakitan unit itu membengkak berlipat ganda. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) terapkan fitur poka-yoke bentuk (Buku 64) pada komponen berisiko salah orientasi; (2) beri toleransi yang dapat dipenuhi stabil oleh proses agar tingkat scrap rendah; (3) perhitungkan kerugian waktu rework saat membandingkan alternatif desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus risiko salah pasang katup searah dengan tonjolan pengunci asimetris mencegah pemborosan pembongkaran pompa penuh yang gagal uji tekan di akhir lini. Latihan: sebutkan satu jenis cacat perakitan yang sering memaksa rework berbiaya tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penerapan Six Sigma atau grafik kendali SPC secara detail.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14.A dan prinsip poka-yoke Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tingkat gagal 5% di lini perakitan sebagai hal biasa yang cukup ditutup dengan tambahan operator perbaikan.</p>
  </details>
  <details>
  <summary><h3>C. Desain Modular untuk Menekan Biaya Perbaikan Garansi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kemudahan ganti komponen cepat memangkas biaya layanan purna jual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang batas modul agar teknisi cukup mengganti bagian yang rusak murah, bukan membuang seluruh produk.</p>
  <h4>Poin bahasan</h4><p>Field-replaceable unit (FRU); sambungan lepas-pasang cepat pada komponen rawan aus; penurunan waktu kerja teknisi di lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu papan sensor kecil seharga Rp 15.000 dilem mati ke rangka bodi Rp 180.000, maka satu kerusakan sensor memaksa perusahaan mengganti barang senilai Rp 195.000. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) identifikasi 2–3 bagian paling sering memicu klaim garansi; (2) pastikan bagian itu dapat diganti terpisah dalam beberapa menit memakai alat standar; (3) hitung penghematan biaya suku cadang garansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaruh kabel daya pada terminal colok lepas-cepat (bukan disolder mati terpendam lem) memungkinkan teknisi servis mengganti kabel yang putus akibat tertekuk dalam 3 menit saja. Latihan: pilih satu bagian pada penyedot debu atau setrika yang sebaiknya dibuat mudah dilepas untuk menekan biaya klaim garansi.</p>
  <h4>Batas Cakupan</h4><p>Seimbangkan dengan kebutuhan biaya perkakas dan kemudahan perakitan awal (Bab 16 Buku 64).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14.A dan batas servis Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Membuat seluruh bagian produk bersegel permanen padahal masa garansi menuntut perbaikan tanpa mengganti unit baru.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Titik Impas Investasi Peningkatan Kualitas Komponen</h3></summary>
  <p><strong>Catatan:</strong> Memberi alat hitung sederhana untuk membenarkan pembelian komponen lebih bermutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kenaikan harga BOM komponen bermutu dengan penurunan beban klaim garansi yang diharapkan.</p>
  <h4>Poin bahasan</h4><p>Tambahan biaya komponen (ΔC_komponen); penurunan peluang kerusakan (Δp_gagal); biaya rata-rata 1 klaim garansi (C_klaim).</p>
  <h4>Definisi &amp; notasi</h4><p>Investasi kualitas menguntungkan secara ekonomi apabila Δp_gagal × C_klaim lebih besar daripada ΔC_komponen. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) catat selisih harga antara komponen standar vs kelas lebih awet; (2) gunakan data lapangan atau uji umur untuk memperkirakan penurunan peluang gagal; (3) hitung apakah penghematan garansi menutup selisih harga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa dengan C_klaim = Rp 200.000, menaikkan mutu cincin-O senilai ΔC = Rp 3.000 sudah impas cukup bila berhasil menekan tingkat kebocoran lapangan sebesar 1,5% saja (0,015 × 200.000 = Rp 3.000). Latihan: hitung penurunan tingkat gagal minimum agar tambahan biaya sakelar Rp 6.000 impas bila C_klaim = Rp 300.000.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan nilai reputasi merek jangka panjang yang sering bernilai jauh lebih besar dari biaya langsung klaim.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14.A. Mendukung keputusan trade-off di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Selalu menolak usulan komponen sedikit lebih mahal karena hanya melihat kenaikan BOM tanpa menghitung pengurangan risiko garansi.</p>
  </details>
  <details>
  <summary><h3>E. Biaya Tersembunyi Reputasi dan Dukungan Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi gambaran kerugian kualitatif akibat produk yang sulit dipasang atau cepat rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari beban waktu layanan pelanggan (CS), ulasan negatif daring, dan hilangnya pembelian berulang.</p>
  <h4>Poin bahasan</h4><p>Biaya panggilan bantuan pelanggan (call center); tingkat pengembalian produk (return rate); nilai jangka panjang merek.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada penjualan daring modern, ulasan bintang rendah akibat produk gagal rakit oleh pembeli atau cacat awal dapat meruntuhkan volume penjualan seluruh lini. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan dari desain: (1) pastikan instruksi pasang dan antarmuka poka-yoke jelas bagi pengguna akhir; (2) perhatikan detail kecil yang sering dikeluhkan di ulasan produk pesaing sebelum mengunci spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyederhanakan perakitan mandiri kipas angin berdiri agar dapat dirakit pengguna dalam 5 menit tanpa salah pasang memangkas jumlah komplain CS dan menjaga ulasan bintang tinggi. Latihan: sebutkan dua keluhan produk pesaing yang sebenarnya berakar dari desain mekanis yang kurang rapi.</p>
  <h4>Batas Cakupan</h4><p>Bersifat kualitatif-strategis sebagai pengingat keseimbangan keputusan biaya.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14.A–14.D. Membawa kita ke biaya kemasan dan angkut di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memangkas Rp 1.000 biaya baut atau panduan pasang lalu menerima gelombang keluhan pembeli yang merusak citra merek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Biaya Kemasan, Pengiriman, dan Logistik sebagai Bagian Biaya Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti biaya hilir yang sering dilupakan saat perancang hanya melihat barang di meja bengkel. Bentuk fisik produk yang mudah ditumpuk dan dikirim datar dapat menghemat biaya logistik secara dramatis.</p>
  <details>
  <summary><h3>A. Pengaruh Dimensi dan Bobot Produk terhadap Biaya Angkut (Berat Volume)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep berat volumetrik yang sering membuat produk ringan tetap mahal dikirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bagaimana volume kemasan luar menentukan jumlah unit yang muat dalam satu palet atau kontainer.</p>
  <h4>Poin bahasan</h4><p>Berat aktual vs berat volumetrik (P × L × T / pembagi ekspedisi); cube efficiency (efisiensi pemanfaatan ruang kontainer); flat-pack design.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ekspedisi modern, pengirim membayar mana yang lebih besar antara berat timbangan fisik dan berat volumetrik ruang yang dimakan kotak. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah optimasi desain: (1) periksa bagian produk yang paling menonjol (gagang, kaki lebar, dudukan antena) dan membuat kotak luar membengkak; (2) uji apakah bagian itu dapat dilipat, dilepas mudah, atau disusun bersarang (nesting).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kursi plastik atau braket meja berbentuk huruf L kaku menyisakan lebih dari 50% ruang udara kosong di dalam kardus. Desain bongkar-pasang datar (flat-pack) dapat melipatgandakan jumlah unit per pengiriman. Latihan: tunjukkan satu fitur menonjol pada kipas meja yang paling banyak membuang ruang kemasan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan tarif kontainer laut internasional atau bea cukai impor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.A. Melanjutkan pembahasan perlindungan kemasan di Bab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Mendesain rangka kaku lebar permanen lalu baru memikirkan ukuran kardusnya tepat seminggu sebelum pengiriman perdana.</p>
  </details>
  <details>
  <summary><h3>B. Menyeimbangkan Biaya Kemasan Pelindung vs Risiko Kerusakan Kirim</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemborosan karton/busa berlebih sekaligus menghindari barang pecah saat dikirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana kekuatan fisik cangkang produk sendiri membantu meringankan tuntutan kemasan luar.</p>
  <h4>Poin bahasan</h4><p>Karton bergelombang (single/double wall); penyangga kertas cetak (molded pulp) vs busa styrofoam; uji jatuh dasar (drop test); kerusakan selama transit.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah biaya total: total biaya pengiriman aman = biaya_bahan_kemasan + biaya_angkut + (peluang_rusak_kirim × biaya_penggantian). (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) identifikasi sudut produk paling rentan patah bila kotak jatuh; (2) perkuat sudut internal produk (rusuk kecil/fillet) agar tidak menuntut busa luar terlalu tebal; (3) gunakan satu ukuran kotak modular untuk beberapa varian bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah rusuk tipis di dalam sudut bodi plastik sering kali jauh lebih murah per unit daripada memesan busa pelindung tebal khusus di setiap pengiriman. Latihan: sebutkan dua cara menekan volume udara kosong di dalam kotak pengiriman sebuah lampu meja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar uji getaran kontainer ASTM D4169 secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15.A. Terkait dengan aspek biaya garansi Bab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih kotak kardus paling tipis demi menghemat Rp 1.500 lalu menanggung 5% unit penyok/pecah selama pengiriman.</p>
  </details>
  <details>
  <summary><h3>C. Desain Bersarang (Nesting) dan Kemudahan Penumpukan (Stackability)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana bentuk tirus/draft membantu mengurangi volume gudang hingga separuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang wadah, tutup, atau rangka agar dapat ditumpuk rapat satu sama lain saat dikirim kosong.</p>
  <h4>Poin bahasan</h4><p>Stackable/nestable geometry; rusuk penahan agar tidak terjepit (anti-jamming stop); batas kekuatan tumpuk vertikal palet.</p>
  <h4>Definisi &amp; notasi</h4><p>Manfaat ganda: bukan hanya menghemat truk pengiriman produk jadi, melainkan juga menekan biaya angkut komponen setengah jadi dari pabrik vendor cetak ke pabrik perakitan. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa komponen besar berbentuk mangkuk atau selubung terbuka; (2) terapkan sudut tirus (draft angle memadai) dan rusuk pembatas tumpuk; (3) pastikan tidak ada fitur luar yang mengait saat ditumpuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Ember atau kotak panel listrik dengan sudut lepas 3° dan rusuk penahan tumpuk memungkinkan puluhan unit masuk ke satu palet tinggi tanpa terjepit sulit dilepas. Latihan: jelaskan perbedaan kebutuhan draft angle untuk lepas cetakan biasa (1°) vs kebutuhan nesting kirim (3°–5°).</p>
  <h4>Batas Cakupan</h4><p>Pastikan penyesuaian tirus tidak merusak ruang dalam komponen elektronik atau fungsi pasangan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.A Buku 64 (draft angle) dan Bab 15.A.</p>
  <h4>Kesalahan umum</h4><p>Merancang boks komponen besar berdinding tegak murni sehingga tidak dapat disarang saat dikirim dari vendor.</p>
  </details>
  <details>
  <summary><h3>D. Kemasan Ramah Lini dan Biaya Pemasok (Incoming Packaging)</h3></summary>
  <p><strong>Catatan:</strong> Mengingat bahwa komponen kecil juga menuntut biaya kemas sebelum masuk meja rakit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan desain tahan goresan ringan atau dilengkapi baki balik pakai (returnable tray) untuk menurunkan biaya limbah kardus sekali pakai.</p>
  <h4>Poin bahasan</h4><p>Baki returnable antara vendor dekat dan pabrik; perlindungan permukaan kosmetik; waktu bongkar kemasan di lini perakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin mudah komponen dikeluarkan dari kemasannya oleh operator, semakin rendah biaya penanganan tidak langsung di lantai pabrik. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) tinjau komponen rawan tergores (kaca, plastik mengilap); (2) diskusikan dengan pemasok apakah baki susun ulang lebih ekonomis untuk jarak dekat; (3) hindari membungkus plastik satuan untuk sekrup atau part tak kosmetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan lapisan tekstur halus (matte) pada cangkang plastik menyamarkan goresan kirim sehingga tidak wajib dibungkus kantong plastik terpisah per unit seperti permukaan hitam mengilap. Latihan: identifikasi satu contoh kemasan berlapis-lapis berlebihan pada komponen rakitan kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen logistik balik lintas negara.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15.B. Berhubungan dengan biaya penanganan perakitan Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Meminta lapisan hitam glossy penuh pada bagian yang tersembunyi di dalam mesin sehingga memaksa biaya bungkus pelindung ekstra.</p>
  </details>
  <details>
  <summary><h3>E. Memasukkan Biaya Kemasan dan Angkut ke Lembar Estimasi Landed Cost</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi gambaran biaya penuh produk hingga tiba di gudang pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan baris kemasan primer, karton induk (master carton), dan estimasi angkut rata-rata per unit di bawah COGS pabrik.</p>
  <h4>Poin bahasan</h4><p>Ex-works / factory cost vs landed cost; alokasi biaya karton induk per unit (biaya_karton / isi_per_karton).</p>
  <h4>Definisi &amp; notasi</h4><p>Landed cost ≈ COGS pabrik + biaya_kemasan_per_unit + (biaya_angkut_pengiriman / jumlah_unit_terkirim). (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tentukan berapa unit masuk satu karton induk; (2) bagi harga karton dan busa dengan jumlah isi; (3) tambahkan estimasi biaya pengiriman per unit untuk melihat daya saing harga pasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu produk pompa memiliki COGS Rp 80.000, kemasan Rp 4.000, dan ongkos kirim Rp 6.000/unit, maka total landed cost-nya Rp 90.000. Selisih Rp 10.000 ini sangat penting agar margin kotor di Target Costing tidak meleset. Latihan: hitung biaya kemasan per unit jika satu karton induk Rp 18.000 memuat 12 unit produk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fluktuasi tarif bahan bakar kargo harian.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.A dan Bab 15.A–15.D. Menutup aspek biaya logistik menuju biaya energi pakai di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua pemasok hanya dari harga keluar pabrik (ex-works) padahal salah satunya berjarak sangat jauh dan memakan biaya angkut tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Biaya Energi Pakai (Total Cost of Ownership) sebagai Argumen Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsep biaya kepemilikan total (TCO) selama masa pakai produk—khususnya konsumsi listrik dan perawatan—sebagai alasan sahih ketika desain awal sedikit lebih mahal namun jauh lebih hemat bagi pelanggan.</p>
  <details>
  <summary><h3>A. Pengertian Biaya Pembelian Awal vs Biaya Kepemilikan Total (TCO)</h3></summary>
  <p><strong>Catatan:</strong> Mengajak perancang melihat biaya di luar harga beli di kasir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur TCO sederhana yang menggabungkan harga beli, energi pakai tahunan, perawatan rutin, dan nilai sisa.</p>
  <h4>Poin bahasan</h4><p>Total Cost of Ownership (TCO); biaya akuisisi (CapEx); biaya operasional energi &amp; perawatan (OpEx).</p>
  <h4>Definisi &amp; notasi</h4><p>TCO = Harga_Beli + (Daya × Jam_Pakai × Tarif_Listrik × Umur_Tahun) + Biaya_Perawatan_Total. (Rujukan: Miles, 1972; Ulrich, Eppinger, &amp; Yang, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) taksir jam pakai realistis pelanggan per tahun; (2) hitung perbedaan daya watt antara dua desain motor/lampu; (3) kalikan tarif listrik selama umur ekonomis produk (misalnya 3–5 tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor pompa hemat energi berharga Rp 100.000 lebih mahal saat dibeli, tetapi memangkas daya listrik 50 W. Jika pompa beroperasi 8 jam/hari (2.920 jam/tahun) dengan tarif Rp 1.500/kWh, penghematan listriknya adalah 0,05 kW × 2.920 × 1.500 = Rp 219.000 per tahun! Latihan: hitung penghematan listrik per tahun untuk lampu LED 10 W dibanding lampu halogen 50 W yang menyala 6 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan faktor diskonto nilai sekarang bersih (NPV) cabang Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 7.A (nilai guna) dan Bab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh pembeli selalu memilih harga beli termurah di awal tanpa peduli tagihan listrik bulanan.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Argumen Hemat Energi Berlaku Kuat di Pasar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan segmen pembeli yang peduli TCO dari segmen yang hanya peduli harga awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah produk yang dirancang cocok memakai strategi efisiensi energi berbiaya awal lebih tinggi.</p>
  <h4>Poin bahasan</h4><p>Produk beban kontinu (pompa air, kulkas, AC, lampu ruang kerja) vs produk sesekali pakai (bor hobi, obeng elektrik jarang pakai).</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin tinggi jam operasi tahunan produk, semakin dominan porsi biaya listrik dalam TCO dan semakin kuat alasan menaikkan kualitas efisiensi komponen. (Rujukan: Miles, 1972; Ulrich, Eppinger, &amp; Yang, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur segmentasi: (1) hitung rasio biaya listrik tahunan terhadap harga beli produk; (2) bila biaya listrik tahunan melampaui 30%–50% harga beli, prioritaskan efisiensi desain sebagai nilai jual utama; (3) bila di bawah 5%, prioritaskan harga beli terjangkau.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bor hobi yang hanya dipakai 5 jam setahun, selisih efisiensi motor 15% nyaris tidak terasa di tagihan listrik. Sebaliknya, bagi pompa kolam ikan yang menyala 24 jam sehari, efisiensi motor menjadi alasan pembelian nomor satu. Latihan: klasifikasikan dua produk rumah tangga ke dalam prioritas harga awal vs prioritas hemat energi.</p>
  <h4>Batas Cakupan</h4><p>Kebutuhan modal tunai pembeli tetap membatasi seberapa mahal harga awal dapat diterima pasar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A. Berhubungan dengan nilai estetika dan performa Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan harga jual produk sesekali pakai sebesar 40% dengan alasan hemat energi yang butuh 50 tahun untuk balik modal.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Masa Balik Modal Sederhana (Simple Payback) untuk Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan angka komunikasi yang mudah dipahami konsumen maupun tim penjualan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa bulan atau tahun selisih harga beli awal kembali lunas dari penghematan energi.</p>
  <h4>Poin bahasan</h4><p>Simple payback period = ΔHarga_Beli / Penghematan_Tahunan (tahun).</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah komunikasi: masa balik modal di bawah 1–2 tahun umumnya sangat menarik bagi konsumen rumah tangga maupun industri kecil. (Rujukan: Miles, 1972; Ulrich, Eppinger, &amp; Yang, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung ΔHarga antara opsi standar dan hemat energi; (2) hitung penghematan listrik/perawatan per tahun; (3) bagi ΔHarga dengan penghematan tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus pompa di Bab 16.A (ΔHarga = Rp 100.000, hemat Rp 219.000/tahun), masa balik modalnya adalah 100.000 / 219.000 = 0,46 tahun (sekitar 5,5 bulan). Angka ini menjadi argumen nilai yang sangat kuat. Latihan: hitung payback bila selisih harga beli Rp 450.000 dan penghematan listrik Rp 150.000/tahun.</p>
  <h4>Batas Cakupan</h4><p>Payback sederhana tidak memperhitungkan inflasi tarif listrik maupun bunga pinjaman.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A–16.B.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan angka payback berdasarkan asumsi penggunaan 24 jam penuh padahal pelanggan nyata hanya menyalakan alat 2 jam sehari.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan Efisiensi Mekanis dengan Pengurangan Biaya Energi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kontribusi langsung perancangan mekanik (gesekan rendah, bobot ringan) terhadap penghematan daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kehilangan daya akibat gesekan bantalan, kebocoran seal, atau hambatan aliran fluida yang dapat ditekan lewat desain.</p>
  <h4>Poin bahasan</h4><p>Rugi gesekan mekanis; efisiensi transmisi roda gigi; rugi aerodinamika/hidrolika; ketepatan dimensi celah.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengurangi beban torsi atau panas berlebih bukan hanya menghemat listrik, melainkan juga berpotensi memperkecil ukuran motor dan heatsink sehingga biaya BOM ikut turun (efeek ganda!). (Rujukan: Miles, 1972; Ulrich, Eppinger, &amp; Yang, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) identifikasi titik panas atau suara berisik saat produk berjalan; (2) periksa apakah pelumasan, kelurusan poros, atau ukuran celah dapat ditingkatkan; (3) hitung efeknya terhadap ukuran motor minimum yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyelaraskan dudukan poros impeler secara tepat agar bebas gesekan samping menurunkan arus motor dan memperpanjang umur pakai baterai pada produk portabel. Latihan: berikan satu contoh perbaikan mekanis sederhana yang menurunkan beban kerja motor listrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi hidrodinamika detail (cabang Konversi Energi dan Termofluida).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A dan prinsip Value Engineering Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Memilih motor berdaya lebih besar untuk 'menutupi' rugi gesekan mekanis tinggi daripada memperbaiki kelurusan rakitan.</p>
  </details>
  <details>
  <summary><h3>E. Merangkum Argumen Nilai Produk di Luar Lembar BOM</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan adil antara biaya manufaktur awal dan nilai pakai pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu ringkasan perbandingan nilai 3 tahun antara dua opsi desain.</p>
  <h4>Poin bahasan</h4><p>Biaya akuisisi awal, biaya energi 3 tahun, perkiraan biaya perawatan/suku cadang, dan total TCO 3 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Produk pemenang VE jangka panjang adalah produk dengan rasio manfaat terhadap TCO paling menguntungkan bagi pelanggan akhir. (Rujukan: Miles, 1972; Ulrich, Eppinger, &amp; Yang, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) isi tabel 4 baris perbandingan 3 tahun; (2) beri catatan jelas seluruh asumsi jam pakai dan tarif listrik; (3) gunakan sebagai bahan presentasi persetujuan manajemen saat opsi hemat energi lebih mahal di BOM.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan asumsi Bab 16.A (2.920 jam/tahun, tarif Rp 1.500/kWh selama 3 tahun): pompa standar (0,20 kW; beli Rp 600.000 + listrik 3 tahun Rp 2.628.000) menghasilkan TCO Rp 3.228.000, sedangkan pompa hemat energi (0,15 kW; beli Rp 700.000 + listrik 3 tahun Rp 1.971.000) menghasilkan TCO Rp 2.671.000—hemat Rp 557.000 selama 3 tahun walau lebih mahal Rp 100.000 di BOM. Latihan: buat kerangka tabel TCO 3 tahun untuk membandingkan dua jenis pemanas air listrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis jejak karbon siklus hidup penuh (LCA berada di Buku 65).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 16.A–16.D. Menutup bagian nilai pelanggan menuju analisis sensitivitas harga di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan asumsi umur pakai tidak realistis agar opsi mahal terlihat selalu unggul dalam tabel TCO.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Sensitivitas Biaya terhadap Fluktuasi Harga Bahan Baku</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali perancang dengan alat sederhana untuk menguji ketahanan estimasi biaya terhadap gejolak harga bahan baku (baja, aluminium, resin plastik, atau tembaga) dan menentukan kapan pembaruan harga wajib dilakukan.</p>
  <details>
  <summary><h3>A. Pengertian Sensitivitas Biaya dan Variabel Paling Rentan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali komponen mana dalam BOM yang paling kuat mengguncang total biaya saat harga pasar bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase perubahan COGS akibat kenaikan/penurunan persentase harga bahan baku utama.</p>
  <h4>Poin bahasan</h4><p>Porsi biaya bahan baku (m_share); persen perubahan harga bahan (Δ%); dampak langsung pada COGS total.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus dampak linear langsung: ΔCOGS = COGS_dasar × m_share × Δ% harga bahan (Ulrich et al., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung proporsi masing-masing bahan baku utama (baja, aluminium, resin, tembaga) terhadap total COGS; (2) pilih 2–3 bahan dengan porsi terbesar; (3) uji skenario −15%, 0%, dan +15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada produk dengan COGS dasar Rp 120.000 dan porsi bahan baku utama 55% (Rp 66.000): bila harga bahan turun 15%, COGS turun Rp 9.900 menjadi Rp 110.100 (−8,25%); bila harga bahan naik 15%, COGS naik Rp 9.900 menjadi Rp 129.900 (+8,25%). Latihan: hitung perubahan COGS bila porsi bahan baku 40% dan harga bahan melonjak +20%.</p>
  <h4>Batas Cakupan</h4><p>Analisis linear mengasumsikan perusahaan belum menaikkan harga jual atau mengganti material.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.C dan Bab 3.A. Diperluas menjadi grafik tornado pada Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan harga baja 20% otomatis menaikkan harga produk jadi 20% padahal porsi baja mungkin hanya 40%.</p>
  </details>
  <details>
  <summary><h3>B. Membuat Grafik Sensitivitas Sederhana (Tornado Chart)</h3></summary>
  <p><strong>Catatan:</strong> Menvisualisasikan secara cepat parameter mana yang paling membahayakan margin produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan faktor risiko biaya (harga baja, kurs, tarif listrik, waktu perakitan, volume) dari yang paling sensitif ke paling tenang.</p>
  <h4>Poin bahasan</h4><p>Variabel independen; rentang gangguan simetris (misalnya ±15%); pengurutan batang mendatar dari terlebar di atas ke tersempit di bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan melihat dua batang teratas grafik tornado, tim tahu persis faktor apa yang wajib dipantau ketat dan dilindungi lewat desain atau negosiasi pemasok. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) uji perubahan ±15% satu variabel pada satu waktu (ceteris paribus); (2) catat perubahan rupiah pada COGS untuk tiap variabel; (3) urutkan dari rentang terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika grafik tornado menunjukkan harga tembaga dan volume penjualan berada jauh di puncak risiko sementara tarif perakitan di bagian bawah, fokus manajemen risiko wajib diarahkan pada desain hemat tembaga dan validasi volume pasar. Latihan: urutkan tiga variabel berdasarkan pengaruhnya terhadap COGS pada studi kasus CNC vs Mold (Bab 5.A).</p>
  <h4>Batas Cakupan</h4><p>Analisis satu variabel tidak menangkap interaksi simultan dua krisis sekaligus.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17.A. Berhubungan dengan pemicu pembaruan estimasi di Bab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah dua parameter bersamaan saat menguji sensitivitas sehingga tidak jelas mana yang sebenarnya menyebabkan lonjakan biaya.</p>
  </details>
  <details>
  <summary><h3>C. Menguji Ketahanan Target Costing pada Skenario Harga Terburuk</h3></summary>
  <p><strong>Catatan:</strong> Memastikan margin perusahaan tidak langsung negatif saat bahan baku naik tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas kenaikan harga bahan baku maksimum yang masih menjaga margin di atas titik impas.</p>
  <h4>Poin bahasan</h4><p>Stress testing biaya; buffer keamanan margin; batas ambang harga bahan (threshold price).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus batas toleransi kenaikan bahan = Margin_Cadangan_Rp / Biaya_Bahan_Saat_Ini. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan cadangan keuntungan minimum sebelum proyek dianggap merugi; (2) bagi dengan nilai rupiah bahan baku rentan; (3) laporkan persentase tersebut sebagai 'batas aman kenaikan harga bahan'.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika cadangan margin bersih suatu produk adalah Rp 18.000/unit sementara biaya resin plastiknya Rp 60.000/unit, kenaikan harga resin sebesar 30% saja sudah menggerus seluruh laba tersebut hingga nol. Latihan: hitung batas toleransi kenaikan harga aluminium bila laba bersih Rp 15.000 dan biaya aluminium Rp 75.000/unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup instrumen lindung nilai keuangan (hedging komoditas).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.A dan Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan proyek ber-margin tipis 5% tanpa pernah melakukan uji tekanan terhadap lonjakan harga logam.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Desain untuk Menahan Dampak Gejolak Harga Bahan</h3></summary>
  <p><strong>Catatan:</strong> Memberi cara teknis nyata guna mengurangi ketergantungan pada satu material bergejolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang geometri fleksibel yang siap menerima substitusi grade material alternatif atau pengurangan massa.</p>
  <h4>Poin bahasan</h4><p>Dual-material readiness (desain cetakan yang bisa dipakai oleh dua grade plastik berdekatan); optimasi rusuk penguat untuk menekan massa bahan; ukuran standar multi-pemasok.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengurangi massa komponen 15% dengan rekayasa rusuk penguat otomatis memotong dampak kenaikan harga per kg bahan sebesar 15% pula. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) pastikan spesifikasi gambar tidak mengunci satu merek resin tunggal jika padanan umumnya tersedia; (2) gunakan desain cangkang tipis berusuk daripada dinding pejal berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila rumah sensor dapat memakai ABS maupun HIPS dengan perubahan kecil parameter mesin cetak, tim pembelian memiliki posisi tawar kuat saat harga salah satu resin melonjak. Latihan: sebutkan satu cara teknis mengurangi sensitivitas produk terhadap kenaikan harga tembaga.</p>
  <h4>Batas Cakupan</h4><p>Substitusi material tetap wajib melewati verifikasi ulang sifat mekanis dan suhu kerja.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17.A–17.C dan prinsip DFM Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Mengunci satu merek dagang material tunggal di gambar produksi sehingga perusahaan tidak berdaya ketika pemasok tersebut menaikkan harga.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Kapan Lembar Estimasi Biaya Wajib Diperbarui</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan disiplin pemeliharaan data biaya agar keputusan desain tidak memakai angka kedaluwarsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pemicu waktu dan pemicu pergerakan harga untuk memutakhirkan estimasi BOM.</p>
  <h4>Poin bahasan</h4><p>Pemicu waktu (tinjauan triwulan/semester); pemicu harga (pergerakan harga bahan utama lebih dari 5%–10%); pemicu desain (setiap revisi geometri utama).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap angka biaya wajib diberi **cap tanggal referensi** (misalnya 'perkiraan per Desember 2026'). (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) simpan tautan atau rujukan daftar harga bahan utama; (2) beri batas ambang pemicu revisi otomatis; (3) perbarui kolom harga bahan saja di model spreadsheet tanpa mengubah struktur rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika harga aluminium global melonjak 12% dalam satu kuartal, ambang pemicu 10% aktif dan memaksa tim meninjau ulang perbandingan antara opsi ekstrusi aluminium dan baja tekuk. Latihan: sebutkan tiga pemicu yang mewajibkan perhitungan ulang BOM sebelum peluncuran produk baru.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pencatatan dokumen asumsi secara lengkap disajikan pada Bab 21.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 17.A–17.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan lembar estimasi biaya berusia dua tahun lalu sebagai dasar penentuan harga jual peluncuran produk tahun ini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Negosiasi Spesifikasi dengan Pemasok Berbasis Biaya Terbuka (Should-Cost)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara berdiskusi secara kolaboratif dan berbasis data dengan pemasok komponen menggunakan pendekatan estimasi biaya wajar (should-cost) tanpa terjebak tawar-menawar buta.</p>
  <details>
  <summary><h3>A. Pengertian Analisis Should-Cost sebagai Bahasa Bersama</h3></summary>
  <p><strong>Catatan:</strong> Mengubah negosiasi harga dari 'tebak-tebakan potongan' menjadi diskusi teknis transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perkiraan biaya wajar berdasarkan material, proses, waktu siklus, dan margin wajar pemasok.</p>
  <h4>Poin bahasan</h4><p>Should-cost model (estimasi bottom-up independen dari sudut pandang pabrik efisien); open-book costing (rincian biaya terbuka).</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuan should-cost bukanlah memaksa pemasok merugi, melainkan menemukan **selisih asumsi teknis** yang membuat penawaran vendor lebih mahal dari perkiraan (Ulrich et al., 2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan: (1) hitung estimasi biaya material, waktu siklus, dan perkakas menggunakan panduan Bab 3–4; (2) identifikasi dua pos biaya terbesar; (3) siapkan pertanyaan teknis mengenai toleransi atau efisiensi mesin pemasok.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika should-cost menaksir harga braket Rp 28.000 namun penawaran vendor Rp 40.000, diskusi terbuka sering menyingkap bahwa vendor memakai pelat impor ukuran non-standar atau menambahkan proses finishing yang sebenarnya tidak diperlukan. Latihan: sebutkan tiga pos data yang harus terpisah dalam penawaran open-book pemasok.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi lelang terbalik atau hukum persaingan dagang.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.E. Berlanjut ke negosiasi spesifikasi pada Bab 18.B.</p>
  <h4>Kesalahan umum</h4><p>Membuka negosiasi dengan kalimat 'turunkan harga 20%' tanpa memberi satu pun petunjuk fitur mana yang boleh disederhanakan.</p>
  </details>
  <details>
  <summary><h3>B. Menukar Kelonggaran Spesifikasi dengan Penurunan Harga (Trade-Out)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan solusi menang-menang yang meringankan kerja bengkel pemasok sekaligus menekan harga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi spesifikasi pada gambar yang boleh dilonggarkan tanpa merusak fungsi demi memangkas harga vendor.</p>
  <h4>Poin bahasan</h4><p>Relaksasi toleransi non-kritis; penyeragaman ukuran stok/radius; kelonggaran jadwal tunggu (lead time); pemesanan batch lebih teratur.</p>
  <h4>Definisi &amp; notasi</h4><p>Diskusi paling produktif selalu berbunyi: 'bila kami longgarkan spesifikasi A atau naikkan ukuran batch B, berapa penghematan biaya per unit yang bisa dicapai?'. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) minta pemasok menandai tiga hal paling menyulitkan pada gambar kita; (2) verifikasi secara internal apakah hal tersebut penting bagi fungsi; (3) setujui perubahan gambar yang langsung memangkas waktu siklus vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Vendor permesinan menyatakan 30% waktu pengerjaan habis hanya untuk menjaga kekasaran permukaan luar non-fungsional di Ra 0,8 µm. Melonggarkannya ke Ra 3,2 µm langsung menurunkan penawaran harga tanpa mengurangi kinerja produk. Latihan: usulkan dua pertanyaan trade-out untuk dikirim ke bengkel lembaran logam.</p>
  <h4>Batas Cakupan</h4><p>Semua perubahan spesifikasi wajib disahkan secara tertulis pada revisi gambar terbaru.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18.A dan prinsip toleransi DFM Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Menolak seluruh masukan kemudahan produksi dari pemasok berpengalaman karena menganggap gambar desain awal sudah sempurna.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan Penawaran Pemasok Secara Setara (Apples-to-Apples)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan memilih penawaran 'murah' yang menyembunyikan biaya tambahan di catatan kaki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeragamkan syarat pengiriman, pajak, biaya perkakas, MOQ, dan cakupan finishing sebelum membandingkan angka.</p>
  <h4>Poin bahasan</h4><p>Normalisasi tabel penawaran (RFQ comparison sheet); syarat Incoterms sederhana (franco pabrik vs sampai gudang); masa berlaku harga.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu bandingkan **total landed cost per unit** pada volume dan spesifikasi yang sama persis. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah normalisasi: (1) masukkan 2–3 penawaran berdampingan di satu tabel; (2) pastikan semuanya memakai grade material, ketebalan, dan jumlah cavity yang sebanding; (3) tambahkan biaya angkut dan finishing yang belum dimasukkan oleh vendor tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasok A menawarkan Rp 15.000/unit belum termasuk ongkos kirim dan pelapisan seng, sementara Pemasok B menawarkan Rp 18.000/unit terima beres di gudang. Setelah dinormalisasi, Pemasok B justru lebih murah dan lebih praktis. Latihan: daftar empat syarat catatan kaki wajib diperiksa sebelum menyetujui penawaran cetakan injeksi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup evaluasi finansial mendalam kesehatan perusahaan pemasok.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 15.E dan Bab 18.A.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih angka rupiah terkecil di halaman pertama PDF penawaran tanpa membaca bagian pengecualian.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Perangkap Menekan Margin Pemasok Terlalu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keberlanjutan mutu dan keandalan pengiriman jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari risiko kegagalan kualitas, substitusi bahan diam-diam, dan keterlambatan kirim bila pemasok dipaksa bekerja tanpa margin sehat.</p>
  <h4>Poin bahasan</h4><p>Hubungan kemitraan jangka panjang; risiko pengurangan kualitas tersembunyi (silent quality fade); biaya pindah pemasok (switching cost).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya pindah ke pemasok baru ketika vendor lama gulung tikar atau gagal kirim sering kali jauh lebih mahal daripada penghematan kecil 2%–3% harga satuan. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kehati-hatian: (1) alokasikan margin wajar dalam model should-cost; (2) jika satu vendor menawar jauh di bawah harga pasar bahan baku, selidiki apakah ia memakai bahan daur ulang tak sesuai spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penawaran cetakan plastik yang 40% di bawah seluruh pesaing sering berujung pada pemakaian baja lunak berumur pendek sehingga cetakan cepat aus dan memproduksi banyak flash. Latihan: jelaskan satu bahaya bila perusahaan hanya bergantung pada satu pemasok termurah untuk komponen kritis.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip etika dan risiko teknis pengadaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 14.A dan Bab 18.A–18.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kemenangan negosiasi terbaik adalah saat pemasok mengeluh tidak memperoleh keuntungan sedikit pun.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Paket Data Teknis untuk Diskusi Vendor Efisien</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemasok bisa memberi harga akurat dengan cepat sejak putaran pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kelengkapan paket RFQ: file 3D netral (STEP), gambar 2D toleransi kritis, BOM, estimasi volume tahunan, dan target harga bila relevan.</p>
  <h4>Poin bahasan</h4><p>Paket RFQ lengkap; kejelasan ekspektasi kualitas dan jadwal; pengurangan waktu tanya-jawab berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin jelas dan rapi paket gambar yang dikirim, semakin kecil cadangan risiko ketidakpastian yang harus ditambahkan oleh pemasok ke dalam harga penawarannya. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; Boothroyd, Dewhurst, &amp; Knight, 2011.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cek file 3D bebas kesalahan geometri; (2) pastikan semua toleransi kritis diberi balon/tanda jelas di gambar 2D; (3) sertakan volume estimasi tahunan dan MOQ yang diharapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengiriman paket gambar lengkap beserta tabel volume 1.000 / 10.000 / 50.000 unit memungkinkan pemasok langsung merekomendasikan peralihan proses yang paling hemat. Latihan: centang lima dokumen wajib sebelum mengirim permintaan harga poros bubut ke tiga bengkel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup templat kontrak hukum pengadaan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 18.A–18.D. Mengantar menuju dua studi kasus besar di Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan sketsa foto buram tanpa ukuran toleransi lalu mengeluh harga penawaran vendor terlalu melambung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Jembatan DFM/DFA (Buku 64) ke Pohon Biaya Rakitan Pompa Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode bottom-up costing secara nyata dengan mengambil hasil redesain pompa kecil 6 komponen dari Buku 64 (t_ma = 27,90 detik) dan menyusun pohon biaya rupiah per unit yang terverifikasi.</p>
  <details>
  <summary><h3>A. Menerima Keluaran BOM dan Waktu Perakitan dari Buku 64</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan secara konkret pekerjaan DFM/DFA menjadi masukan perhitungan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menata ulang daftar 6 komponen pompa hasil redesain Buku 64 menjadi baris BOM siap diberi harga.</p>
  <h4>Poin bahasan</h4><p>BOM 6 komponen (qty total 6): rumah bawah bertulang (1), tutup pompa kait snap-fit (1), impeler terintegrasi poros (1), seal cincin-O elastomer (1), sekrup pengunci servis M4 (×2). Total waktu rakit t_ma = 27,90 detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Data masukan berasal langsung dari hasil terverifikasi Studi Kasus 2 pada Buku 64 Bab 20.D. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) salin nama komponen, qty, dan t_ma tiap baris dari lembar kerja DFA; (2) tambahkan kolom kosong untuk biaya material, biaya proses, dan tarif perakitan; (3) catat volume produksi asumsi (ilustratif 20.000 unit/tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Pemisahan yang rapi antara daftar fungsi/waktu (Buku 64) dan daftar rupiah/unit (Buku 68) mencegah pencampuran asumsi. Latihan: periksa kembali apakah jumlah qty 1+1+1+1+2 sudah tepat 6 komponen sesuai Buku 64.</p>
  <h4>Batas Cakupan</h4><p>Seluruh angka tarif rupiah adalah simulasi edukasional ilustratif untuk melatih penyusunan pohon biaya, bukan kuotasi pemasok aktual.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.A dan Buku 64 Bab 20.D. Dilanjutkan perhitungan baris per baris pada Bab 19.B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung biaya perakitan menggunakan waktu lama (58,36 s) pada BOM baru (6 komponen) sehingga manfaat DFA tidak terlihat.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Biaya Langsung per Komponen (Material, Proses, Perakitan)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan proses pengisian bottom-up costing secara akurat dan transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan seluruh biaya material, biaya proses komponen, serta biaya perakitan manual (tarif ilustratif Rp 15/detik = Rp 54.000/jam).</p>
  <h4>Poin bahasan</h4><p>Rincian ilustratif (terverifikasi Python): Rumah bawah (mat Rp 11.000, proc Rp 14.000, t 3,60 s); Tutup snap-fit (mat Rp 7.500, proc Rp 11.500, t 3,95 s); Impeler+poros (mat Rp 6.000, proc Rp 8.500, t 3,50 s); Seal cincin-O (mat Rp 4.500, proc Rp 1.500, t 4,25 s); Sekrup M4 ×2 (mat Rp 400/u = Rp 800, proc Rp 0 karena COTS, t 2×6,30 = 12,60 s).</p>
  <h4>Definisi &amp; notasi</h4><p>Total hasil hitung Python: Material = Rp 29.800; Proses = Rp 35.500; Total t_ma = 27,90 detik; Biaya perakitan (@ Rp 15/detik) = 27,90 × 15 = Rp 418,50. Total biaya langsung (sebelum overhead &amp; amortisasi mold) = 29.800 + 35.500 + 418,50 = Rp 65.718,50/unit. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) jumlahkan kolom material: 11.000 + 7.500 + 6.000 + 4.500 + 800 = 29.800; (2) jumlahkan kolom proses: 14.000 + 11.500 + 8.500 + 1.500 + 0 = 35.500; (3) periksa waktu: 3,60 + 3,95 + 3,50 + 4,25 + 12,60 = 27,90 s; (4) kalikan tarif operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan temuan tajam ini: meskipun waktu perakitan sangat penting untuk throughput pabrik, pada tarif operator Rp 15/detik proporsi biaya rakit langsung (Rp 418,50) jauh lebih kecil dibandingkan biaya proses (Rp 35.500) dan material (Rp 29.800). Itulah mengapa DFM proses dan optimasi dinding tetap krusial! Latihan: hitung ulang biaya perakitan bila tarif operator naik menjadi Rp 30/detik.</p>
  <h4>Batas Cakupan</h4><p>Tarif operator negara maju yang tinggi akan memperbesar porsi biaya perakitan secara tajam dibanding contoh ilustratif ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1.D dan Bab 19.A. Melanjutkan penambahan overhead dan tooling di Bab 19.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan jumlah qty = 2 pada harga material dan waktu insersi sekrup M4.</p>
  </details>
  <details>
  <summary><h3>C. Menambahkan Amortisasi Cetakan dan Overhead ke Pohon Biaya Pompa</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi gambaran biaya penuh produksi di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung beban per unit akibat cetakan injeksi tiga komponen plastik dan alokasi overhead pabrik.</p>
  <h4>Poin bahasan</h4><p>Misal total biaya perkakas cetak (rumah bawah, tutup, impeler) = Rp 240.000.000 diamortisasi selama 2 tahun (40.000 unit total menjadi Rp 6.000/unit); overhead 20% dari biaya langsung (0,20 × 65.718,50 = Rp 13.143,70/unit).</p>
  <h4>Definisi &amp; notasi</h4><p>COGS penuh pompa (ilustratif) = 65.718,50 + 13.143,70 + 6.000 = Rp 84.862,20/unit. Untuk target margin kotor 30%, harga jual keluar pabrik minimum = 84.862,20 / 0,70 = Rp 121.231,71/unit. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) pastikan volume amortisasi realistis (di sini 40.000 unit selama 2 tahun); (2) pisahkan amortisasi perkakas dari overhead umum; (3) periksa kelayakan harga jual terhadap pasar pompa sekelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila volume aktual ternyata hanya terjual 10.000 unit total sebelum produk dihentikan, amortisasi perkakas melompat dari Rp 6.000 menjadi Rp 24.000/unit sehingga COGS naik tajam ke Rp 102.862/unit. Latihan: hitung COGS penuh baru pada skenario volume total 80.000 unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya kemasan dan kirim (ditambahkan terpisah untuk landed cost).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 4.B dan Bab 19.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai biaya mold penuh ke harga jual unit tahun pertama saja sehingga produk terlihat tidak kompetitif.</p>
  </details>
  <details>
  <summary><h3>D. Menvisualisasikan Pohon Biaya (Cost Tree) untuk Memandu Target VE</h3></summary>
  <p><strong>Catatan:</strong> Menemukan komponen penyumbang rupiah terbesar pada pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan biaya tiap komponen pompa berdasarkan prinsip Pareto (80/20).</p>
  <h4>Poin bahasan</h4><p>Porsi biaya langsung per baris (dari Rp 65.718,50): Rumah bawah Rp 25.054 (38,1%); Tutup pompa Rp 19.059,25 (29,0%); Impeler+poros Rp 14.552,50 (22,1%); Seal cincin-O Rp 6.063,75 (9,2%); Sekrup M4 ×2 Rp 989 (1,5%).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga komponen plastik utama (rumah bawah, tutup, impeler) menyerap 89,2% dari total biaya langsung pompa! (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) tandai dua komponen teratas (rumah bawah dan tutup); (2) periksa apakah ketebalan dinding, waktu siklus injeksi, atau jumlah cavity masih bisa dioptimalkan; (3) jangan habiskan waktu menawar harga sekrup Rp 400.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan waktu siklus cetak rumah pompa bawah sebesar 20% memberi penghematan jauh lebih besar daripada memotong harga beli dua sekrup M4 hingga setengahnya. Latihan: usulkan satu langkah DFM dari Buku 64 yang paling efektif menekan biaya proses rumah bawah.</p>
  <h4>Batas Cakupan</h4><p>Tetap pertahankan verifikasi keselamatan segel dan keandalan sebelum memodifikasi dinding pompa.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 19.B–19.C. Menuju studi kasus kedua (Bor Tangan) di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengejar penghematan agresif pada komponen kecil penyumbang 1,5% biaya sambil membiarkan tiga komponen plastik penyumbang 89,2% tak tersentuh.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pelajaran Terintegrasi dari Kaitan Buku 64 dan Buku 68</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan sinergi saling melengkapi antara DFM/DFA dan Estimasi Biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum bagaimana rekayasa desain yang baik langsung menghasilkan struktur biaya yang transparan dan mudah dikelola.</p>
  <h4>Poin bahasan</h4><p>Buku 64 fokus pada kemudahan geometri dan perakitan (mengurangi part &amp; t_ma); Buku 68 menerjemahkan perubahan tersebut menjadi rupiah, titik impas volume, dan perlindungan margin.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan kedua buku secara berurutan mencegah perbaikan buta di mana tim menghemat detik rakitan sambil tanpa sengaja meledakkan biaya cetakan. (Rujukan: Boothroyd, Dewhurst, &amp; Knight, 2011; Ulrich, Eppinger, &amp; Yang, 2020, Bab 13.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur proyek: selalu bawa lembar kerja DFA (Buku 64) dan pohon biaya BOM (Buku 68) secara berdampingan di setiap rapat tinjauan desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pohon biaya pompa membuktikan bahwa di pasar upah perakitan moderat, pengurangan biaya **proses injeksi dan material** berdampingan dengan pengurangan komponen DFA adalah kombinasi pemenang utama. Latihan: tuliskan satu alasan mengapa dua pendekatan ini wajib berjalan bersama sejak awal konsep.</p>
  <h4>Batas Cakupan</h4><p>Merupakan sintesis konseptual untuk menjembatani seri Metodologi Perancangan Produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 19.A–19.D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan tim desain tanpa pernah bertukar data dengan tim biaya sampai cetakan sudah selesai dipesan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Value Engineering: Analisis Fungsi dan Biaya Bor Tangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu satu studi kasus penuh Value Engineering pada produk rumah tangga bermotor—bor tangan listrik (total biaya ilustratif Rp 200.000)—dari pemetaan fungsi, pembobotan, perhitungan Indeks Nilai, hingga usulan perbaikan bernilai tinggi.</p>
  <details>
  <summary><h3>A. Gambaran Produk Bor Tangan dan Struktur Biaya Awal (Rp 200.000)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan objek kasus nyata yang akrab bagi semua perancang mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan lima kelompok fungsi utama bor tangan listrik beserta alokasi biaya BOM awalnya.</p>
  <h4>Poin bahasan</h4><p>Lima kelompok fungsi bor tangan (total biaya Rp 200.000): (1) Menghasilkan torsi putar — Rp 76.000; (2) Mencengkeram mata bor / chuck — Rp 44.000; (3) Melindungi &amp; menggenggam / housing — Rp 34.000; (4) Mengatur kecepatan / sakelar — Rp 22.000; (5) Estetika &amp; kemasan premium — Rp 24.000.</p>
  <h4>Definisi &amp; notasi</h4><p>Penjumlahan biaya: 76.000 + 44.000 + 34.000 + 22.000 + 24.000 = tepat Rp 200.000 (100,0%). (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan tidak ada komponen utama bor (motor, roda gigi, chuck, cangkang, sakelar, kabel, boks) yang terlewat; (2) kelompokkan biaya tiap item ke fungsi yang paling relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Boks koper plastik cetak tiup mewah dan stiker metalik ikut memakan Rp 24.000 (12,0% dari total biaya produk!), lebih besar daripada sakelar pengatur kecepatan bor itu sendiri (Rp 22.000). Latihan: sebutkan komponen fisik utama yang termasuk di dalam kelompok 'Menghasilkan torsi putar'.</p>
  <h4>Batas Cakupan</h4><p>Angka biaya adalah model edukasional realistis untuk melatih metodologi VE standar SAVE.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 8–10. Menjadi input langsung matriks Indeks Nilai Bab 20.B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan biaya koper/kemasan dan hanya menghitung isi di dalam bodi bor saat menganalisis nilai produk.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Bobot Fungsi, %C, dan Indeks Nilai (VI) Bor Tangan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan perhitungan Value Index secara disiplin pada kelima fungsi bor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi tabel VI lengkap dan mengidentifikasi fungsi mana yang paling timpang biayanya.</p>
  <h4>Poin bahasan</h4><p>Hasil hitung terverifikasi Python: Menghasilkan torsi putar (%F = 35%, C = Rp 76.000, %C = 38,0%, VI = 0,92); Mencengkeram mata bor (%F = 25%, C = Rp 44.000, %C = 22,0%, VI = 1,14); Melindungi &amp; menggenggam (%F = 20%, C = Rp 34.000, %C = 17,0%, VI = 1,18); Mengatur kecepatan (%F = 12%, C = Rp 22.000, %C = 11,0%, VI = 1,09); Estetika &amp; kemasan premium (%F = 8%, C = Rp 24.000, %C = 12,0%, VI = 0,67).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan jumlah: Σ %F = 35+25+20+12+8 = 100%; Σ %C = 38+22+17+11+12 = 100%; total biaya = Rp 200.000. (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) urutkan dari VI terendah ke tertinggi; (2) temukan dua fungsi di bawah garis keseimbangan 1,0: yaitu 'Estetika &amp; kemasan premium' (VI = 0,67) dan 'Menghasilkan torsi putar' (VI = 0,92).</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi 'Melindungi &amp; menggenggam' memiliki VI = 1,18—berarti cangkang bor sudah sangat efisien secara biaya terhadap fungsinya, sehingga tim sebaiknya tidak memangkas ketebalan dinding cangkang secara gegabah. Latihan: hitung biaya seimbang (%F × Rp 200.000) untuk masing-masing kelima fungsi bor tersebut.</p>
  <h4>Batas Cakupan</h4><p>Angka bobot %F mengasumsikan segmen pembeli bor rumah tangga praktis yang lebih mementingkan fungsi kerja daripada koper pajangan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 10.B dan Bab 20.A. Menjadi panduan sesi ide kreatif Bab 20.C.</p>
  <h4>Kesalahan umum</h4><p>Memangkas kualitas chuck (VI = 1,14) atau cangkang (VI = 1,18) yang sudah efisien padahal masalah terbesar ada di VI = 0,67.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Diagram FAST Ringkas Bor Tangan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kelima fungsi bor ke dalam alur sebab-akibat How–Why.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun jalur kritis sederhana dan meletakkan biaya tepat di bawah tiap kotak.</p>
  <h4>Poin bahasan</h4><p>Jalur kritis: [Menembus Material] (di kiri garis lingkup) --HOW-menjadi [Mencengkeram Mata Bor] --HOW-menjadi [Menyalurkan Torsi] --HOW-menjadi [Mengubah Listrik] --HOW-menjadi [Menerima Daya] (di kanan garis lingkup).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pendukung: 'Mengatur kecepatan' (ketika melubangi bahan berbeda); 'Melindungi &amp; menggenggam' (sepanjang waktu); 'Estetika &amp; kemasan' (di luar fungsi kerja utama). (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) verifikasi pembacaan kanan-ke-kiri dengan pertanyaan Why; (2) tandai kotak paling mahal Rp 76.000 ('menyalurkan/menghasilkan torsi') dan kotak sekunder boros Rp 24.000 ('estetika/kemasan').</p>
  <h4>Contoh &amp; latihan</h4><p>Diagram FAST memperjelas bahwa koper plastik besar sama sekali tidak berada di jalur kritis pembuatan lubang. Bila target pasar adalah pembeli ekonomis, koper tersebut dapat dengan aman diganti kardus kokoh. Latihan: di posisi mana fungsi 'Mencegah sengatan listrik' seharusnya diletakkan pada diagram FAST bor tangan?</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke seluruh 30 sub-komponen dalam motor listrik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 9.A–9.E dan Bab 20.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan fungsi 'mengemas koper' ke dalam jalur kritis horizontal pembuatan lubang.</p>
  </details>
  <details>
  <summary><h3>D. Sesi Kreatif dan Penyaringan Ide Perbaikan pada Dua Target Utama</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan ide alternatif nyata pada fungsi ber-VI rendah (0,67 dan 0,92).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan estimasi penghematan dan risiko mutu dari tiap ide yang diusulkan tim.</p>
  <h4>Poin bahasan</h4><p>Target 1 (Estetika &amp; kemasan, VI = 0,67): mengganti koper tiup mahal dengan kotak karton corrugated kuat berdesain ringkas + cetak warna satu sisi menjadi estimasi hemat Rp 12.000/unit. Target 2 (Torsi putar, VI = 0,92): menyederhanakan susunan bantalan/roda gigi ke modul katalog standar menjadi estimasi hemat Rp 6.000/unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan penting mutu: tim **menolak** ide mengganti sakelar (VI = 1,09) dan chuck (VI = 1,14) dengan versi lebih murah karena berisiko merusak reputasi dan klaim garansi (Bab 14). (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyaringan: (1) pisahkan ide aman (Quick Wins) dari ide yang menuntut uji umur panjang; (2) taksir penghematan bersih setelah biaya perubahan cetakan; (3) pastikan keamanan isolasi listrik tetap 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan dua perubahan terpilih (hemat Rp 12.000 + Rp 6.000 = Rp 18.000/unit), biaya total bor turun dari Rp 200.000 menjadi Rp 182.000 (turun 9,0%) sekaligus menjaga chuck, sakelar, dan housing tetap tangguh. Latihan: hitung ulang rasio Indeks Nilai baru untuk 'Estetika &amp; kemasan' jika biayanya turun dari Rp 24.000 menjadi Rp 12.000 (asumsi total biaya baru Rp 188.000).</p>
  <h4>Batas Cakupan</h4><p>Gunakan pengujian prototipe beban penuh untuk memvalidasi usulan roda gigi katalog sebelum produksi massal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 12.D–12.E dan Bab 20.B–20.C.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui pemotongan biaya kemasan tanpa menguji ketahanan jatuh kotak karton baru saat dikirim ekspedisi.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Nilai dan Strategi Varian Produk Pasca-VE</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan hasil analisis untuk merancang lini Good vs Better yang lebih menguntungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan koper plastik mewah bukan sebagai fitur wajib di varian dasar, melainkan sebagai paket bundel opsional pada varian Better.</p>
  <h4>Poin bahasan</h4><p>Varian Good (kotak karton kuat, biaya Rp 182.000); Varian Better (mesin bor yang sama persis + koper plastik + paket mata bor, dijual pada harga lebih tinggi dengan margin ekstra).</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan ini menaikkan nilai bagi pelanggan hemat sekaligus tetap melayani pembeli yang memang menyukai koper penyimpanan. (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bisnis-teknik: (1) gunakan platform bor tunggal Rp 182.000 di kedua varian; (2) tawarkan kemasan koper hanya bila tambahan harga jualnya sanggup menutup ΔC plus target margin 30%.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengikuti Bab 13.C, jika tambahan koper berbiaya Rp 12.000, ia wajib dijual minimal lebih mahal Rp 12.000 / 0,70 ≈ Rp 17.143 di varian Better agar margin persentase tetap terjaga. Latihan: berikan satu alasan mengapa menyatukan isi mekanik bor di kedua varian menekan biaya stok gudang.</p>
  <h4>Batas Cakupan</h4><p>Keputusan penetapan lini akhir tetap melibatkan divisi pemasaran dan penjualan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 13.D dan Bab 20.D.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksa semua pembeli membayar biaya koper padahal sebagian besar bengkel menyimpan bor di rak dinding.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Pelajaran Studi Kasus Bor Tangan</h3></summary>
  <p><strong>Catatan:</strong> Menarik benang merah metode VE untuk diterapkan pada produk bermotor lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bagaimana angka VI dan FAST menjaga objektivitas tim dalam melindungi komponen inti.</p>
  <h4>Poin bahasan</h4><p>Pelajaran kunci: (1) jangan tebak komponen mana yang mahal—hitung matriks fungsi–biaya; (2) komponen pengemasan sering menyembunyikan pemborosan besar; (3) melindungi fungsi ber-VI tinggi menjaga kepuasan pelanggan jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaidah penutup studi kasus: keberhasilan VE diukur dari turunnya biaya **tanpa** meningkatnya klaim garansi maupun turunnya skor kepuasan pembeli. (Rujukan: Miles, 1972; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur replikasi: gunakan pola Tabel 5 fungsi Bab 20 ini sebagai templat workshop VE dua jam untuk setiap produk baru di tim Anda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada setrika listrik atau blender dapur, pembaca dapat langsung meniru lima langkah Bab 20: (1) bagi ke 5 fungsi utama; (2) beri bobot 100%; (3) alokasikan biaya BOM; (4) hitung VI; (5) serang dua fungsi ber-VI terendah. Latihan penutup: buat rencana 5 fungsi awal untuk sebuah pengering rambut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian keselamatan listrik IEC/SNI produk bermotor.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 20.A–20.E. Menutup studi kasus sebelum bab dokumentasi (Bab 21).</p>
  <h4>Kesalahan umum</h4><p>Menutup lokakarya VE tanpa menunjuk penanggung jawab dan tenggat waktu pengujian ide terpilih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Dokumentasi Asumsi Estimasi dan Pembaruan Biaya Berkala</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memastikan seluruh kerja keras estimasi biaya dan Value Engineering tetap dapat diaudit, ditelusuri, dan diperbarui dengan cepat saat harga bahan, kurs, atau volume produksi berubah.</p>
  <details>
  <summary><h3>A. Mengapa Angka Estimasi Tanpa Asumsi Tidak Dapat Dipercaya</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pentingnya transparansi di balik setiap sel rupiah pada spreadsheet biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar asumsi wajib yang selalu melekat pada laporan estimasi biaya produk.</p>
  <h4>Poin bahasan</h4><p>Asumsi volume produksi (unit/tahun); tanggal &amp; sumber harga bahan baku; kurs mata uang (jika ada impor); tarif jam mesin &amp; overhead; tingkat scrap dan reject.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap dokumen estimasi tanpa cap tanggal, asumsi volume, dan sumber harga berisiko besar menyesatkan keputusan di rapat beberapa bulan kemudian. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standar: (1) buat satu tab atau kotak header khusus bernama 'ASUMSI UTAMA' di setiap file estimasi; (2) pisahkan sel input (angka yang sering berubah) dengan warna berbeda dari sel rumus otomatis; (3) cantumkan nama penyusun dan tanggal revisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lembar estimasi bertuliskan 'COGS Pompa Rp 84.862' harus selalu diikuti keterangan 'Asumsi: 20.000 unit/tahun, amortisasi mold 2 tahun, tarif operator Rp 54.000/jam, per Desember 2026'. Latihan: sebutkan empat asumsi yang wajib ada di header spreadsheet biaya braket baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur basis data ERP perusahaan besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 2.E dan Bab 17.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan angka konstanta harga baja langsung di dalam rumus Excel (hardcoding) sehingga sangat sulit diperbarui.</p>
  </details>
  <details>
  <summary><h3>B. Menjaga Riwayat Versi Estimasi dari Konsep ke Produksi Massal</h3></summary>
  <p><strong>Catatan:</strong> Melacak bagaimana biaya produk berevolusi (atau membengkak) sepanjang siklus pengembangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat perubahan versi estimasi (V0 Konsep, V1 Tata Letak, V2 Pasca-VE/DFM, V3 Penawaran Final RFQ).</p>
  <h4>Poin bahasan</h4><p>Cost tracking log; alasan perubahan antar-versi (desain berubah, harga naik, atau negosiasi pemasok); deteksi dini cost creep.</p>
  <h4>Definisi &amp; notasi</h4><p>Cost creep adalah pembengkakan biaya perlahan akibat puluhan tambahan kecil fitur atau toleransi yang tidak terasa satu per satu namun merusak margin saat digabung. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) beri nomor versi dan tanggal setiap kali BOM dikunci; (2) buat satu tabel ringkasan yang menampilkan COGS tiap versi berdampingan; (3) tulis satu baris alasan setiap kali biaya melonjak lebih dari 3%.</p>
  <h4>Contoh &amp; latihan</h4><p>Melihat grafik V0 Rp 170.000 menjadi V1 Rp 198.000 (akibat tambahan fitur) menjadi V2 Rp 174.000 (berkat VE &amp; DFM) memberi pelajaran nyata bagi seluruh tim rekayasa untuk menjaga disiplin. Latihan: rancang tabel lima kolom untuk melacak perubahan biaya proyek Anda dari sketsa hingga penawaran vendor.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi ringkas operasional rekayasa produk.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 11.E dan Bab 21.A.</p>
  <h4>Kesalahan umum</h4><p>Menimpa terus-menerus satu file estimasi lama sehingga jejak mengapa biaya pernah naik atau turun hilang selamanya.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan Estimasi Awal dengan Biaya Aktual Pascaproduksi</h3></summary>
  <p><strong>Catatan:</strong> Membangun umpan balik pembelajaran agar akurasi estimasi tim terus membaik di proyek berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan tinjauan pasca-peluncuran (post-mortem biaya) untuk mengoreksi tarif internal dan faktor scrap.</p>
  <h4>Poin bahasan</h4><p>Variance analysis sederhana (Estimasi vs Aktual); akar selisih (waktu siklus meleset, scrap lebih tinggi, atau salah taksir ongkos kirim).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih persentase = [(Biaya_Aktual − Estimasi) / Estimasi] × 100%. Selisih positif konsisten menandakan model estimasi internal terlalu optimistis. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tunggu hingga produksi batch awal stabil; (2) kumpulkan faktur aktual bahan, mesin, dan kemasan; (3) bandingkan tiap kategori terhadap model estimasi; (4) perbarui tabel referensi tarif tim.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila estimasi biaya permesinan selalu meleset 15% lebih rendah dari tagihan aktual bengkel karena waktu bongkar-pasang lupa dihitung penuh, perbaikan asumsi waktu setup akan menyehatkan seluruh estimasi proyek masa depan. Latihan: sebutkan dua pos biaya yang paling sering meleset lebih mahal dari perkiraan awal.</p>
  <h4>Batas Cakupan</h4><p>Dilakukan secara objektif untuk perbaikan proses, bukan mencari pihak yang disalahkan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3.E dan Bab 21.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tinjauan biaya aktual setelah produk diluncurkan sehingga kesalahan taksiran yang sama diulang terus setiap tahun.</p>
  </details>
  <details>
  <summary><h3>D. Checklist Kesiapan Dokumen Biaya Sebelum Persetujuan Investasi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa akhir agar keputusan belanja perkakas diambil di atas data sahih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan data estimasi, titik impas volume, sensitivitas, dan validasi pemasok sebelum menandatangani PO perkakas.</p>
  <h4>Poin bahasan</h4><p>Cek BOM lengkap tanpa item hilang; cek pisahan biaya tetap vs variabel; cek amortisasi pada skenario volume konservatif; cek margin kotor terhadap P_pasar; cek sensitivitas bahan ±15%; cek validasi RFQ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu pos kritis belum memiliki bukti (misalnya harga cetakan masih tebakan kasar tanpa RFQ pemasok), tunda keputusan investasi sampai data lengkap. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa seluruh 6 butir checklist; (2) lampirkan tautan ke berkas gambar dan penawaran pemasok; (3) presentasikan ringkasan satu halaman kepada pengambil keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lembar ringkasan eksekutif berisi COGS penuh, C_target, titik impas V*, biaya tooling, dan batas aman kenaikan bahan membantu direksi menyetujui investasi mold dengan tenang. Latihan: centang checklist ini terhadap salah satu proyek desain produk sederhana yang pernah Anda rencanakan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian hukum kontrak atau studi kelayakan keuangan korporat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: seluruh Bab 1–20 dan Bab 21.A–21.C.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui investasi ratusan juta rupiah hanya berdasarkan satu angka total estimasi di surel singkat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Alur Kerja Terpadu Estimasi Biaya dan Value Engineering</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan peta jalan praktis satu halaman dari tahap konsep hingga produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan siklus tujuh langkah Estimasi Biaya dan VE secara berulang pada setiap proyek perancangan produk mekanis.</p>
  <h4>Poin bahasan</h4><p>Tujuh langkah terpadu: (1) Tetapkan P_pasar dan C_target; (2) Lakukan estimasi konsep (analog/parametrik) &amp; cek volume V*; (3) Susun BOM detail dan pohon biaya bottom-up; (4) Petakan fungsi dua kata, FAST, dan hitung Indeks Nilai (VI); (5) Jalankan Quick Wins DFM/DFA &amp; VE untuk menutup cost gap; (6) Validasi penawaran should-cost dengan pemasok dan cek TCO/garansi; (7) Dokumentasikan seluruh asumsi, cap tanggal, dan pantau realisasi pascaproduksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi dalam seri *Metodologi Perancangan Produk*: menerima arsitektur dan waktu perakitan dari Buku 64 (*DFM dan DFA*) serta seleksi material dasar dari Buku 63, lalu menyerahkan kelayakan biaya terverifikasi ke gerbang rilis produksi. (Rujukan: Ulrich, Eppinger, &amp; Yang, 2020, Bab 13; SAVE International, 2020.)</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemakaian: gunakan ketujuh langkah tersebut secara berurutan agar setiap rupiah pada desain produk dapat dipertanggungjawabkan secara teknis dan ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim teknik kecil yang konsisten menjalankan tujuh langkah ini dapat memotong siklus revisi desain, menghindari jebakan cetakan mahal bervolume kecil, dan mempertahankan margin sehat di tengah persaingan pasar. Latihan penutup: pilih satu perangkat rumah tangga atau proyek pribadi dan jalankan langkah 1 sampai 4 pada satu lembar kerja terstruktur.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup akuntansi biaya PSAK, ERP, maupun analisis diskonto NPV cabang Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: seluruh Bab 1–21. Menutup seluruh cakupan *Biaya di Atas Kertas: Estimasi Biaya dan Value Engineering*.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan metode estimasi biaya dan VE hanya sekali di akhir proyek saat gambar sudah dibekukan, bukan sebagai panduan aktif sejak hari pertama konsep.</p>
  </details>
</details>

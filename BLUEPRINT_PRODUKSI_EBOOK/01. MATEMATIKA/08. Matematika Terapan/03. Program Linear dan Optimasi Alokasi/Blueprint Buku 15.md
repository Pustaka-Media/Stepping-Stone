<h1>Formulasi Model Program Linear</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> Buku 15 membahas tahap perumusan model program linear secara utuh: definisi peubah keputusan, fungsi tujuan linear, kendala sumber daya, permintaan, campuran bahan, syarat ketaknegatifan, serta audit kelayakan dan satuan. Penyelesaian grafis dan kasus khusus (daerah kosong, tak terbatas, banyak optimum) dibahas pada Buku 16; algoritma simpleks dibahas pada Buku 17; dualitas dan analisis sensitivitas formal menjadi cakupan Buku 18 dan Buku 19.</p>

<details>
<summary><h2>Bab 1: Gagasan optimasi bersyarat</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka mengenalkan inti program linear sebagai alat merumuskan keputusan alokasi sumber daya terbatas secara matematis tanpa membahas algoritma penyelesaian (Hillier &amp; Lieberman, 2001).</p>

  <details>
  <summary><h3>A. Masalah alokasi sumber daya terbatas</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan struktur dasar keputusan saat kapasitas tidak cukup untuk semua kegiatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi komponen sumber daya, kegiatan bersaing, dan sasaran dalam cerita optimasi (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran kelangkaan bahan, waktu, atau anggaran</li>
    <li>Pembedaan antara tujuan tunggal dan banyak pembatas</li>
    <li>Klasifikasi awal maksimisasi vs minimisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Program linear memodelkan optimasi fungsi tujuan linear <em>Z</em> di bawah himpunan pertidaksamaan atau persamaan kendala linear (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca narasi masalah, lingkari besaran yang ingin dimaksimalkan atau diminimalkan, lalu daftar seluruh batas sumber daya beserta angkanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel memiliki 100 jam mesin bubut dan 80 jam frais untuk memilih produksi komponen A dan B. Latihan: identifikasi tujuan dan sumber daya terbatas dari cerita jadwal shift klinik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode grafis (Buku 16) ataupun algoritma simpleks (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum memformalkan peubah keputusan di Bab 2.</p>
  </details>

  <details>
  <summary><h3>B. Tiga pilar model program linear</h3></summary>
  <p><strong>Catatan:</strong> Penjelasan hubungan peubah keputusan, fungsi tujuan, dan kendala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan unsur cerita nyata ke tiga blok penyusun model baku (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah keputusan sebagai besaran yang dapat diatur pengambil keputusan</li>
    <li>Fungsi tujuan sebagai ukuran kinerja tunggal</li>
    <li>Kendala sebagai aturan kelayakan teknis dan pasar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur kanonik program linear memuat vektor keputusan <em>x = (x<sub>1</sub>, &hellip;, x<sub>n</sub>)</em>, tujuan <em>Z = &sum; c<sub>j</sub>x<sub>j</sub></em>, dan kendala <em>&sum; a<sub>ij</sub>x<sub>j</sub> &le;/&ge;/= b<sub>i</sub></em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel tiga baris yang memisahkan: apa yang diputuskan, apa yang diukur, dan apa yang membatasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik roti memilih jumlah roti <em>x<sub>1</sub></em> dan kue <em>x<sub>2</sub></em>, memaksimalkan laba <em>Z = 8.000x<sub>1</sub> + 12.000x<sub>2</sub></em>, dibatasi tepung 40 kg dan oven 150 menit. Latihan: susun tiga pilar untuk kasus pengiriman barang dua gudang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan tujuan majemuk (<em>goal programming</em>) berada di luar buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntun struktur seluruh bab formulasi dari Bab 2 hingga Bab 18.</p>
  </details>

  <details>
  <summary><h3>C. Empat asumsi dasar linearitas</h3></summary>
  <p><strong>Catatan:</strong> Memahami syarat proporsionalitas, aditivitas, divisibilitas, dan kepastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi apakah suatu situasi nyata layak dimodelkan sebagai program linear (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proporsionalitas: kontribusi sebanding langsung dengan jumlah unit</li>
    <li>Aditivitas: kontribusi total adalah penjumlahan lurus tiap kegiatan</li>
    <li>Divisibilitas (pecahan dibolehkan) dan kepastian parameter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu model bersifat linear apabila setiap suku memenuhi sifat homogenitas <em>f(kx) = kf(x)</em> dan aditivitas <em>f(x + y) = f(x) + f(y)</em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tiap kalimat soal: apakah ada diskon volume, efek interaksi kuadratik <em>x<sub>1</sub>x<sub>2</sub></em>, atau syarat wajib bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya lembur melonjak dua kali lipat setelah jam ke-40 melanggar proporsionalitas satu peubah, kecuali dipecah menjadi dua peubah (reguler dan lembur). Latihan: uji keempat asumsi pada kasus pembelian bahan dengan diskon grosir.</p>
  <h4>Batas Cakupan</h4>
  <p>Program bilangan bulat dan optimasi stokastik berada pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah penyalahgunaan program linear pada masalah non-linear di Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku perkalian <em>x<sub>1</sub>x<sub>2</sub></em> atau rasio <em>x<sub>1</sub>/x<sub>2</sub></em> langsung ke model linear tanpa linearisasi.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk umum dan ketepatan tanda pertidaksamaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenal arti <em>&le;</em>, <em>&ge;</em>, dan <em>=</em> sesuai kalimat perintah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan frasa bahasa Indonesia sehari-hari ke operator pertidaksamaan tepat (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frasa &lsquo;paling banyak / tidak melebihi&rsquo; sebagai <em>&le;</em></li>
    <li>Frasa &lsquo;minimal / sekurang-kurangnya&rsquo; sebagai <em>&ge;</em></li>
    <li>Frasa &lsquo;tepat / sama dengan&rsquo; sebagai <em>=</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap batas atas memakai tanda <em>&le;</em>, batas bawah memakai <em>&ge;</em>, dan syarat keseimbangan eksak memakai tanda <em>=</em> (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi kata kunci batas di soal cerita sebelum menuliskan simbol matematikanya agar tidak terbalik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: &lsquo;stok tepung tersedia 40 kg&rsquo; menjadi <em>&le; 40</em>; &lsquo;kebutuhan protein minimal 20 kg&rsquo; menjadi <em>&ge; 20</em>. Latihan: ubah lima kalimat persyaratan produksi menjadi pertidaksamaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mengubah pertidaksamaan menjadi persamaan berpeubah slack/surplus (milik Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ketepatan penulisan kendala pada Bab 4 sampai Bab 6.</p>
  </details>

  <details>
  <summary><h3>E. Peran parameter dan variabel yang tidak dicampur</h3></summary>
  <p><strong>Catatan:</strong> Membedakan data konstan yang diketahui dari besaran yang dicari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan angka koefisien tetap dari peubah keputusan sebelum menyusun model (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi koefisien tujuan <em>c<sub>j</sub></em> dan koefisien teknis <em>a<sub>ij</sub></em></li>
    <li>Peran ruas kanan <em>b<sub>i</sub></em> sebagai kapasitas</li>
    <li>Pencegahan menyamaratakan parameter dengan keputusan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter model (<em>c<sub>j</sub>, a<sub>ij</sub>, b<sub>i</sub></em>) dianggap konstan diketahui pada tahap formulasi deterministik, sedangkan <em>x<sub>j</sub></em> dicari nilainya (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar dua kolom: &lsquo;Diketahui (Parameter)&rsquo; lengkap dengan satuannya, dan &lsquo;Dicari (Peubah Keputusan)&rsquo;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0,5 kg tepung per roti adalah parameter <em>a<sub>11</sub></em>, sedangkan banyak roti yang dibuat adalah peubah <em>x<sub>1</sub></em>. Latihan: kelompokkan delapan besaran dari soal pakan ternak ke dalam dua kolom tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas perubahan parameter <em>c<sub>j</sub></em> atau <em>b<sub>i</sub></em> dibahas di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar pembaca ke perancangan peubah keputusan di Bab 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Peubah keputusan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih perumusan peubah keputusan yang tepat, tunggal, terukur, dan bersatuan jelas sebagai kunci utama keberhasilan model (Taha, 2007).</p>

  <details>
  <summary><h3>A. Mendefinisikan peubah secara operasional</h3></summary>
  <p><strong>Catatan:</strong> Menulis makna, cakupan waktu, dan satuan setiap peubah tanpa ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan definisi peubah keputusan lengkap yang langsung dapat dipakai menyusun rumus (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur wajib: objek, aksi, periode waktu, dan satuan</li>
    <li>Pembedaan antara &lsquo;jumlah unit dibuat&rsquo; dan &lsquo;jumlah bahan dibeli&rsquo;</li>
    <li>Pemberian nama simbol konsisten (<em>x<sub>1</sub>, x<sub>2</sub></em> atau <em>x<sub>A</sub>, x<sub>B</sub></em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi peubah yang baik berbentuk: <em>x<sub>j</sub></em> = banyaknya [objek] yang [tindakan] per [satuan waktu] dalam [unit ukur] (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap kalimat definisi peubah: bila dua analis berbeda membacanya, apakah keduanya menulis persamaan yang sama?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>x<sub>1</sub></em> = jumlah loyang roti tawar yang diproduksi per hari (buah), bukan sekadar &lsquo;roti&rsquo;. Latihan: perbaiki empat definisi peubah kabur menjadi operasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada peubah kontinu; peubah biner 0-1 untuk keputusan ya/tidak masuk ke cabang Integer Programming.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pilar pertama Bab 1 menuju penyusunan fungsi tujuan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis &lsquo;<em>x<sub>1</sub></em> = roti&rsquo; sehingga satuan koefisien fungsi tujuan dan kendala menjadi rancu.</p>
  </details>

  <details>
  <summary><h3>B. Memilih jumlah peubah yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan peubah harus digabung atau dipecah untuk menangkap aturan soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah suatu kasus memerlukan dua, tiga, atau lebih peubah keputusan (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu peubah per kombinasi keputusan berbeda (misal produk &times; shift)</li>
    <li>Pemecahan peubah untuk jam reguler vs lembur</li>
    <li>Menghindari peubah berlebih yang saling menentukan secara linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya peubah keputusan minimal harus cukup membedakan setiap tindakan dengan koefisien biaya atau pemakaian sumber daya berlainan (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar setiap pilihan yang punya laba, biaya, atau kebutuhan bahan berbeda; tetapkan satu peubah untuk tiap baris unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pekerja dapat bekerja reguler (Rp20.000/jam) dan lembur (Rp30.000/jam), pisahkan menjadi <em>x<sub>reg</sub></em> dan <em>x<sub>lem</sub></em>. Latihan: tentukan jumlah peubah untuk dua jenis produk di dua pabrik berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi jaringan beribu-ribu peubah menggunakan notasi indeks ganda berada di rumpun Jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan model campuran multi-tahap di Bab 10.</p>
  </details>

  <details>
  <summary><h3>C. Konvensi satuan dan keselarasan antar peubah</h3></summary>
  <p><strong>Catatan:</strong> Memastikan semua satuan peubah cocok dengan satuan koefisien kendala dan tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kecocokan dimensi pada setiap perkalian <em>a<sub>ij</sub>x<sub>j</sub></em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi ton ke kg atau jam ke menit sebelum merumuskan</li>
    <li>Pemeriksaan konsistensi satuan rupiah per unit vs ribu rupiah per batch</li>
    <li>Menghindari pencampuran satuan berat dan volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi suku kendala harus memenuhi <em>[a<sub>ij</sub>] &middot; [x<sub>j</sub>] = [b<sub>i</sub>]</em> untuk setiap baris <em>i</em> dan kolom <em>j</em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan satuan tiap faktor di atas rumus dalam tanda kurung siku, coret unit yang saling menghilangkan, lalu cocokkan sisanya dengan ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0,5 kg/roti &times; <em>x<sub>1</sub></em> roti = 0,5<em>x<sub>1</sub></em> kg, cocok dengan stok 40 kg. Latihan: koreksi rumus bila stok tertulis 0,04 ton namun pemakaian tertulis dalam gram.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi satuan teknik kompleks berada di luar bahasan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih pemeriksaan dimensi sejak awal sebelum masuk ke Bab 11.</p>
  </details>

  <details>
  <summary><h3>D. Peubah berindeks ganda untuk kasus terstruktur</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan notasi rapi <em>x<sub>ij</sub></em> untuk pasangan asal-tujuan atau bahan-produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan peubah berindeks ketika banyak keputusan membentuk pola tabel teratur (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks pertama sebagai asal/bahan dan indeks kedua sebagai tujuan/produk</li>
    <li>Manfaat penulisan ringkas menggunakan tanda sigma <em>&sum;</em></li>
    <li>Penerjemahan kembali <em>x<sub>23</sub></em> ke makna kalimat nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk alokasi <em>m</em> sumber ke <em>n</em> produk, peubah ditulis <em>x<sub>ij</sub></em> (<em>i = 1, &hellip;, m; j = 1, &hellip;, n</em>) (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks kecil baris-kolom terlebih dahulu sebelum menulis simbol sigma agar indeks tidak tertukar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>x<sub>12</sub></em> = kg tepung merek 1 yang dipakai membuat kue jenis 2. Latihan: terjemahkan arti <em>&sum;<sub>i=1..2</sub> x<sub>i1</sub></em> pada model campuran pakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan transportasi penuh dibahas tersendiri di rumpun Jaringan.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat membantu perumusan kendala campuran bahan di Bab 6.</p>
  </details>

  <details>
  <summary><h3>E. Latihan identifikasi peubah dari cerita panjang</h3></summary>
  <p><strong>Catatan:</strong> Menyaring informasi penting dan mengabaikan angka pengalih pada narasi bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan himpunan peubah keputusan akurat dari soal cerita penuh kalimat tambahan (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilah data relevan dari latar belakang naratif</li>
    <li>Menguji apakah tujuan dan kendala bisa ditulis memakai peubah yang dipilih</li>
    <li>Revisi bila ada informasi soal yang tak bisa diwakili</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan peubah dinyatakan lengkap apabila seluruh biaya, laba, dan batas sumber daya dapat diekspresikan sebagai fungsi linear dari peubah tersebut (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca soal dua kali: pertama untuk memahami konteks, kedua untuk menguji apakah setiap kalimat syarat dapat diubah menjadi rumus memakai peubah pilihanmu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tahun berdiri pabrik adalah pengalih, sedangkan kapasitas mesin 150 jam/minggu relevan. Latihan: tentukan peubah lengkap dari soal cerita toko roti Bab 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum masuk ke penulisan nilai angka optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka perumusan fungsi tujuan pada Bab 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Fungsi tujuan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menerjemahkan target keuntungan, pendapatan, biaya, atau efisiensi menjadi satu fungsi linear tunggal yang terukur (Hillier &amp; Lieberman, 2001).</p>

  <details>
  <summary><h3>A. Membedakan tujuan maksimisasi dan minimisasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan arah optimasi yang selaras dengan indikator kinerja utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih operator <em>Maks</em> atau <em>Min</em> beserta jenis besaran yang diukur (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Maksimisasi untuk laba bersih, margin kontribusi, pendapatan, atau output</li>
    <li>Minimisasi untuk biaya total, limbah, waktu tempuh, atau pemakaian bahan</li>
    <li>Keselarasan arah optimasi dengan definisi peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tujuan standar ditulis <em>Maks Z = &sum;<sub>j=1..n</sub> c<sub>j</sub>x<sub>j</sub></em> atau <em>Min Z = &sum;<sub>j=1..n</sub> c<sub>j</sub>x<sub>j</sub></em> dengan <em>c<sub>j</sub></em> konstan (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi kata kunci sasaran pada kalimat terakhir soal, cek apakah nilai makin besar atau makin kecil yang diinginkan, lalu tulis tanda <em>Maks</em> atau <em>Min</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Maks Z = 50.000x<sub>1</sub> + 40.000x<sub>2</sub></em> (laba rupiah/hari), dibanding <em>Min Z = 4.000x<sub>1</sub> + 7.000x<sub>2</sub></em> (biaya pakan rupiah/hari). Latihan: tentukan arah optimasi untuk lima kasus industri berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi multi-tujuan serentak seperti biaya minimum sekaligus mutu maksimum tidak dicakup pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung definisi peubah Bab 2 dengan penyusunan kendala Bab 4.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung koefisien kontribusi bersih</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan mencampur harga jual kotor dengan laba bersih per unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan koefisien <em>c<sub>j</sub></em> dari selisih harga jual dan biaya variabel langsung (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Margin kontribusi = harga jual &minus; biaya bahan &minus; biaya kerja variabel</li>
    <li>Pengecualian biaya tetap (sewa gedung) dari koefisien <em>c<sub>j</sub></em></li>
    <li>Konsistensi skala ribuan rupiah untuk mencegah angka terlalu panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien laba bersih per unit memenuhi <em>c<sub>j</sub> = p<sub>j</sub> &minus; v<sub>j</sub></em>, dengan <em>p<sub>j</sub></em> harga jual dan <em>v<sub>j</sub></em> biaya variabel per unit (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan daftar harga jual dan seluruh biaya variabel per unit, kurangkan secara teliti, lalu abaikan biaya tetap karena tidak berubah oleh keputusan <em>x<sub>j</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: roti dijual Rp20.000 dengan biaya variabel Rp12.000 memberi koefisien <em>c<sub>1</sub> = 8.000</em> (bukan 20.000). Latihan: hitung koefisien margin bila harga jual Rp50.000, bahan Rp22.000, kemasan Rp3.000, dan sewa Rp5.000.000/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Akuntansi biaya berbasis aktivitas (ABC) dibahas di bidang manajemen biaya.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah cacat umum pada studi kasus pabrik roti Bab 15 dan bengkel Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya sewa tetap langsung sebagai konstanta dalam fungsi tujuan padahal tidak mengubah titik optimum.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi tujuan dengan biaya terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tujuan saat biaya bahan dan biaya proses dicatat pada pos berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjumlahkan komponen pendapatan dan pengurang biaya ke dalam ekspresi linear bersih (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan suku pendapatan positif dan suku biaya negatif</li>
    <li>Penyederhanaan koefisien peubah sejenis</li>
    <li>Pengecekan tanda akhir setiap koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pendapatan linear <em>R(x) = &sum; p<sub>j</sub>x<sub>j</sub></em> dan biaya variabel <em>C(x) = &sum; v<sub>j</sub>x<sub>j</sub></em>, maka <em>Z = R(x) &minus; C(x)</em> tetap linear (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan pendapatan terlebih dulu, kurangkan setiap pos biaya variabel yang sepadan dengan peubahnya, lalu kumpulkan suku-suku sejenis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menjual produk A seharga Rp80.000 dengan biaya bahan Rp30.000 dan tenaga kerja Rp10.000 menghasilkan <em>40.000x<sub>A</sub></em>. Latihan: sederhanakan <em>Z = 25x<sub>1</sub> + 30x<sub>2</sub> &minus; (10x<sub>1</sub> + 12x<sub>2</sub> + 5x<sub>1</sub>)</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema biaya bertingkat atau diskon kuantitas non-linear tidak tercakup di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung model campuran bahan dan produksi bertahap di Bab 10.</p>
  </details>

  <details>
  <summary><h3>D. Skala angka dan penyederhanaan koefisien</h3></summary>
  <p><strong>Catatan:</strong> Memilih satuan moneter ringkas agar fungsi tujuan mudah dibaca dan dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menskalakan fungsi tujuan dalam ribuan atau jutaan rupiah tanpa mengubah lokasi optimum (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian seluruh <em>c<sub>j</sub></em> dengan faktor positif sama (misal 1.000)</li>
    <li>Sifat tak berubahnya titik optimum akibat penskalaan positif</li>
    <li>Kewajiban mengalikan balik saat melaporkan nilai <em>Z</em> akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap konstanta skalar <em>&alpha; &gt; 0</em>, memaksimalkan <em>&alpha;Z</em> menghasilkan himpunan solusi optimum <em>x*</em> yang sama dengan memaksimalkan <em>Z</em> (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi semua koefisien dengan pangkat sepuluh yang sesuai, cantumkan catatan satuan baru di sebelah <em>Z</em> (misal dalam ribu rupiah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Maks Z = 8.000x<sub>1</sub> + 12.000x<sub>2</sub></em> dapat ditulis <em>Maks Z&prime; = 8x<sub>1</sub> + 12x<sub>2</sub></em> (ribu rupiah). Latihan: sederhanakan <em>Min Z = 4.000x<sub>1</sub> + 7.000x<sub>2</sub></em> dan tafsirkan nilai <em>Z&prime; = 440</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagian dengan bilangan negatif membalik tanda optimasi dari maks ke min.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu kerapian penulisan pada semua latihan Bab 13 sampai Bab 18.</p>
  </details>

  <details>
  <summary><h3>E. Menguji kewajaran satuan dan nilai uji fungsi tujuan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan cepat dengan memasukkan satu rencana produksi contoh ke dalam <em>Z</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi akurasi rumus tujuan menggunakan satu skenario numerik manual (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi nilai <em>Z</em> pada titik nol dan satu titik contoh</li>
    <li>Pencocokan hasil rumus dengan perhitungan manual cerita</li>
    <li>Deteksi salah tanda positif atau negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tujuan tanpa konstanta wajib memberi <em>Z(0) = 0</em>; setiap unit tambahan kegiatan menguntungkan menaikkan nilai <em>Z</em> pada maksimisasi (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu rencana sederhana misalnya (10, 5), hitung total laba atau biaya langsung dari kalimat soal, lalu bandingkan dengan hasil substitusi ke <em>Z</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 30 roti dan 30 kue, <em>Z = 8.000(30) + 12.000(30) = 600.000</em> rupiah, cocok dengan hitungan manual 240.000 + 360.000. Latihan: uji nilai <em>Z</em> untuk pakan (40, 40) kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mengecek kelayakan titik terhadap kendala (dibahas Bab 4 dan Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan mengantar pembaca ke penyusunan kendala sumber daya Bab 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kendala sumber daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penyusunan batas atas kapasitas bahan baku, tenaga kerja, mesin, dan anggaran dalam bentuk pertidaksamaan linear (Taha, 2007).</p>

  <details>
  <summary><h3>A. Struktur umum kendala kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Pola pemakaian total tidak boleh melampaui stok atau waktu tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan pertidaksamaan kendala sumber daya lengkap dengan satuan konsisten (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruas kiri sebagai jumlah pemakaian oleh seluruh peubah</li>
    <li>Operator <em>&le;</em> untuk batas kapasitas maksimum</li>
    <li>Ruas kanan sebagai ketersediaan sumber daya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala sumber daya ke-<em>i</em> berbentuk <em>&sum;<sub>j=1..n</sub> a<sub>ij</sub>x<sub>j</sub> &le; b<sub>i</sub></em>, dengan <em>a<sub>ij</sub></em> kebutuhan per unit dan <em>b<sub>i</sub></em> stok tersedia (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap sumber daya terbatas, tulis kebutuhan dari produk pertama, tambahkan produk kedua, seterusnya, lalu batasi <em>&le;</em> total kapasitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tepung tersedia 40 kg, roti perlu 0,5 kg dan kue 0,8 kg menghasilkan <em>0,5x<sub>1</sub> + 0,8x<sub>2</sub> &le; 40</em>. Latihan: tulis kendala waktu oven bila roti 2 menit, kue 3 menit, dan oven beroperasi 150 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala lunak (<em>soft constraints</em>) yang boleh dilanggar dengan penalti.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan fungsi tujuan Bab 3 menuju sistem kendala lengkap.</p>
  </details>

  <details>
  <summary><h3>B. Kendala tenaga kerja dan jam mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengubah data pekerja, jumlah mesin, dan jadwal shift menjadi kapasitas jam efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ruas kanan kapasitas <em>b<sub>i</sub></em> dari jumlah sumber dikali jam kerja aktif (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian jumlah mesin &times; jam operasional per hari</li>
    <li>Pemotongan waktu istirahat atau perawatan rutin</li>
    <li>Konversi konsisten jam ke menit bila koefisien dalam menit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas efektif total dihitung dari <em>b<sub>i</sub> = N<sub>unit</sub> &times; T<sub>aktif</sub> &times; &eta;</em>, dengan <em>&eta;</em> faktor efisiensi waktu (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terlebih dahulu kapasitas total per hari/minggu, pastikan satuannya sama dengan kebutuhan tiap produk, baru tulis pertidaksamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 mesin bubut bekerja 50 jam/minggu memberi batas 100 jam; jika A butuh 2 jam dan B butuh 1 jam, didapat <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em>. Latihan: hitung batas kapasitas jika ada 3 mesin beroperasi 8 jam/hari selama 5 hari dengan perawatan 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjadwalan urutan kerja antar mesin (<em>job-shop scheduling</em>) dibahas di cabang Teknik Industri.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada kajian kasus bengkel di Bab 18.</p>
  </details>

  <details>
  <summary><h3>C. Kendala anggaran dan modal kerja</h3></summary>
  <p><strong>Catatan:</strong> Membatasi total pengeluaran bahan dan operasional agar tidak melampaui plafon dana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kendala batas modal dengan memisahkan biaya per unit dan kas tersedia (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya satuan setiap peubah sebagai koefisien kiri</li>
    <li>Plafon dana tunai sebagai ruas kanan</li>
    <li>Pembedaan antara batas anggaran dan fungsi tujuan laba</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala anggaran berbentuk <em>&sum;<sub>j=1..n</sub> v<sub>j</sub>x<sub>j</sub> &le; B</em>, dengan <em>v<sub>j</sub></em> pengeluaran kas per unit dan <em>B</em> anggaran tersedia (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan semua biaya variabel yang harus dibayar dari plafon anggaran; jangan ikutkan biaya penyusutan non-kas kecuali diminta soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modal bahan Rp1.000.000 dengan biaya bahan A Rp20.000 dan B Rp25.000 memberi <em>20.000x<sub>1</sub> + 25.000x<sub>2</sub> &le; 1.000.000</em> (atau <em>20x<sub>1</sub> + 25x<sub>2</sub> &le; 1.000</em> ribu rupiah). Latihan: sederhanakan kendala modal jika plafon Rp2.400.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Perencanaan arus kas multi-periode dan bunga pinjaman masuk ke cabang Matematika Keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu melengkapi model maksimisasi Bab 8.</p>
  </details>

  <details>
  <summary><h3>D. Kendala gudang, ruang, dan kapasitas angkut</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan batas fisik volume, berat, atau jumlah rak penyimpanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan dimensi fisik penyimpanan menjadi kendala linear terpisah (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas berat (kg) terpisah dari batas volume (m<sup>3</sup>)</li>
    <li>Batas total unit jika ukuran produk sama</li>
    <li>Pengecekan bahwa tidak ada dua batas berbeda digabung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap batas fisik bebas menghasilkan satu baris kendala sendiri agar kelayakan ruang dan bobot diuji terpisah (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kendaraan angkut dibatasi berat dan volume sekaligus; bila ya, tulis dua baris pertidaksamaan terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: truk memuat maksimum 2.000 kg dan 12 m<sup>3</sup>; jika peti A (50 kg; 0,4 m<sup>3</sup>) dan B (80 kg; 0,3 m<sup>3</sup>), tulis <em>50x<sub>1</sub> + 80x<sub>2</sub> &le; 2.000</em> dan <em>0,4x<sub>1</sub> + 0,3x<sub>2</sub> &le; 12</em>. Latihan: uji kelayakan muatan (20, 10) peti.</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah penataan ruang tiga dimensi (<em>bin packing</em>) berada di cabang Ilmu Komputer/OR lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan perlunya memisahkan jenis kendala fisik sebelum masuk ke Bab 5.</p>
  </details>

  <details>
  <summary><h3>E. Deteksi kendala sumber daya yang berlebih</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah sebuah batas selalu otomatis terpenuhi oleh batas lain yang lebih ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kendala redundan secara cepat pada formulasi dua peubah (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua kendala searah berkelipatan</li>
    <li>Arti kelayakan praktis: kapasitas cadangan besar</li>
    <li>Alasan tetap menyimpan kendala saat tahap formulasi awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah kendala disebut redundan bila menghilangkannya tidak mengubah himpunan titik layak <em>S</em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai ruas kiri maksimum yang diizinkan kendala pertama dengan ruas kanan kendala kedua; bila lebih kecil, kendala kedua longgar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tersedia <em>x<sub>1</sub> + x<sub>2</sub> &le; 30</em>, maka kendala <em>x<sub>1</sub> + x<sub>2</sub> &le; 50</em> selalu terpenuhi sehingga redundan. Latihan: periksa apakah <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em> dan <em>4x<sub>1</sub> + 2x<sub>2</sub> &le; 250</em> memuat kendala redundan.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji redundansi formal matriks berukuran besar dilakukan oleh perangkat lunak solver.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan mengantar pembaca ke kendala permintaan pasar di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kendala di tahap formulasi tanpa memastikan batas itu benar-benar selalu kalah ketat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kendala permintaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perumusan batas pasar, pesanan kontrak minimum, plafon penjualan maksimum, dan kewajiban produksi eksak (Hillier &amp; Lieberman, 2001).</p>

  <details>
  <summary><h3>A. Batas permintaan maksimum pasar</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar model tidak menyarankan produksi melebihi daya serap pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kendala batas atas penjualan untuk setiap produk (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk <em>x<sub>j</sub> &le; D<sub>maks,j</sub></em> untuk tiap produk</li>
    <li>Arti ekonomi kelebihan produksi tak terjual</li>
    <li>Pembedaan kendala pasar dari kapasitas produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala permintaan maksimum berbentuk <em>x<sub>j</sub> &le; d<sub>j</sub></em> dengan <em>d<sub>j</sub></em> perkiraan penjualan tertinggi per periode (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat proyeksi serapan pasar masing-masing barang dan tulis satu pertidaksamaan batas atas terpisah per peubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kue premium paling banyak laku 30 loyang per hari ditulis <em>x<sub>2</sub> &le; 30</em>. Latihan: tulis kendala bila permintaan roti tawar maksimal 60 buah dan roti manis maksimal 45 buah.</p>
  <h4>Batas Cakupan</h4>
  <p>Model persediaan dengan penyimpanan antar periode dan permintaan acak berada di rumpun Inventori.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kendala kapasitas Bab 4 dengan realitas penjualan pasar.</p>
  </details>

  <details>
  <summary><h3>B. Pesanan kontrak minimum dan kuota wajib</h3></summary>
  <p><strong>Catatan:</strong> Menjamin jumlah produksi memenuhi komitmen minimal kepada pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan pertidaksamaan batas bawah <em>&ge;</em> dari kewajiban pengiriman (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk <em>x<sub>j</sub> &ge; D<sub>min,j</sub></em> untuk komitmen kontrak</li>
    <li>Konsekuensi ketidaklayakan bila batas minimum melebihi kapasitas</li>
    <li>Pembedaan batas minimum per produk dan total gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala kuota minimum dinyatakan <em>x<sub>j</sub> &ge; m<sub>j</sub></em> atau untuk kelompok barang <em>&sum; x<sub>j</sub> &ge; M</em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kontrak berlaku per jenis barang atau gabungan total; tulis satu baris <em>&ge;</em> sesuai bunyi kesepakatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel wajib memasok minimal 15 unit A dan total minimal 40 unit A dan B menjadi <em>x<sub>1</sub> &ge; 15</em> dan <em>x<sub>1</sub> + x<sub>2</sub> &ge; 40</em>. Latihan: uji apakah rencana (20, 15) memenuhi kedua kendala tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Penalti keterlambatan atau kontrak fleksibel dibahas pada model penalti lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemeriksaan konflik antar kendala pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda <em>&le;</em> untuk kata kunci &lsquo;minimal&rsquo; atau &lsquo;paling sedikit&rsquo;.</p>
  </details>

  <details>
  <summary><h3>C. Kendala kesamaan eksak dan keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kewajiban memproduksi tepat sejumlah pesanan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan tanda sama dengan <em>=</em> secara tepat dalam model permintaan (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian <em>x<sub>j</sub> = q<sub>j</sub></em> atau <em>&sum; x<sub>j</sub> = Q</em></li>
    <li>Kapan persamaan mengurangi derajat kebebasan model</li>
    <li>Cara mengecek konsistensi dengan batas lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala kesamaan berbentuk <em>&sum; a<sub>ij</sub>x<sub>j</sub> = b<sub>i</sub></em> mewajibkan titik layak terletak tepat pada garis batas (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda <em>=</em> hanya bila soal tegas menyatakan jumlah tidak boleh kurang maupun lebih; jika masih ada ruang berlebih, gunakan <em>&ge;</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panitia memesan tepat 100 kotak makan dari paket A dan B sehingga <em>x<sub>1</sub> + x<sub>2</sub> = 100</em>. Latihan: tulis model kendala jika paket A wajib tepat 40 kotak dan total minimal 100 kotak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengolahan persamaan eksak dalam metode Big-M atau Dua Fase dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas permintaan dengan keseimbangan total campuran di Bab 6.</p>
  </details>

  <details>
  <summary><h3>D. Rentang permintaan berbatas ganda</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat antara nilai minimum dan maksimum secara sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah pertidaksamaan majemuk <em>m &le; x &le; d</em> menjadi dua kendala baku (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi batas ganda ke dua baris kendala terpisah</li>
    <li>Uji syarat kelayakan awal <em>m &le; d</em></li>
    <li>Kasus khusus saat <em>m = d</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ganda <em>m<sub>j</sub> &le; x<sub>j</sub> &le; d<sub>j</sub></em> ekuivalen dengan pasangan kendala <em>x<sub>j</sub> &ge; m<sub>j</sub></em> dan <em>x<sub>j</sub> &le; d<sub>j</sub></em> (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pecah menjadi dua baris terpisah sebelum memasukkan ke format baku program linear atau solver.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produksi susu berada di antara 20 dan 50 liter ditulis <em>x<sub>1</sub> &ge; 20</em> serta <em>x<sub>1</sub> &le; 50</em>. Latihan: periksa apa yang terjadi bila soal memberi syarat <em>60 &le; x<sub>1</sub> &le; 50</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan batas atas peubah tersembunyi (<em>bounded-variable simplex</em>) berada di OR lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan format konsisten menuju Bab 12 (kesalahan umum formulasi).</p>
  </details>

  <details>
  <summary><h3>E. Kendala keseimbangan pasokan antar periode sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan permintaan suatu periode dengan ketersediaan tanpa menumpuk berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan syarat hubungan sederhana produksi dan penjualan per produk (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk <em>x<sub>1</sub> &minus; s<sub>1</sub> = d<sub>1</sub></em> atau <em>x<sub>j</sub> &le; d<sub>j</sub></em></li>
    <li>Menjaga tanda koefisien stok tetap positif</li>
    <li>Pencegahan duplikasi penghitungan permintaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan keseimbangan arus menyatakan: stok awal + produksi &minus; penjualan = stok akhir (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan arus masuk bertanda positif dan arus keluar bertanda negatif, lalu kumpulkan seluruh peubah di ruas kiri dan konstanta di ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: stok awal 10 unit, produksi <em>x<sub>1</sub></em>, permintaan tepat 50 unit, dan stok akhir <em>s<sub>1</sub></em> memberi <em>x<sub>1</sub> &minus; s<sub>1</sub> = 40</em>. Latihan: ubah jika stok awal 0 dan stok akhir minimal 5 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Model perencanaan agregat 12 bulan lengkap dibahas pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka kendala campuran bahan di Bab 6.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kendala campuran bahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan teknik linearisasi rasio, persentase, dan batas mutu nutrisi yang menjadi inti masalah <em>blending</em> dan pakan ternak (Winston, 2004).</p>

  <details>
  <summary><h3>A. Linearisasi kendala persentase dan proporsi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah syarat pecahan <em>x<sub>1</sub>/(x<sub>1</sub> + x<sub>2</sub>) &ge; p</em> menjadi bentuk linear sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghilangkan penyebut peubah dengan perkalian silang aman untuk <em>x<sub>j</sub> &ge; 0</em> (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan bentuk pecahan tidak boleh masuk langsung ke program linear</li>
    <li>Langkah perkalian silang dan pemindahan suku ke ruas kiri</li>
    <li>Syarat validitas: penyebut selalu bernilai positif atau nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <em>x<sub>1</sub> + x<sub>2</sub> &gt; 0</em> dan proporsi <em>0 &le; p &le; 1</em>, syarat <em>x<sub>1</sub>/(x<sub>1</sub> + x<sub>2</sub>) &ge; p</em> ekuivalen dengan bentuk linear <em>(1 &minus; p)x<sub>1</sub> &minus; px<sub>2</sub> &ge; 0</em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua ruas dengan total campuran (<em>x<sub>1</sub> + x<sub>2</sub></em>), jabarkan tanda kurung, kumpulkan seluruh suku peubah di kiri, dan sisakan angka 0 di ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jagung minimal 60% dari campuran <em>x<sub>1</sub> + x<sub>2</sub></em> menjadi <em>0,4x<sub>1</sub> &minus; 0,6x<sub>2</sub> &ge; 0</em>; di (60, 40) bernilai tepat 0, di (30, 40) bernilai &minus;12 (gagal). Latihan: linearisasi syarat kedelai maksimal 35% dari total campuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila jumlah total bernilai nol, rasio 0/0 tidak terdefinisi sehingga biasanya disertai kendala total minimal <em>x<sub>1</sub> + x<sub>2</sub> &ge; M</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung model minimisasi biaya pakan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ruas kanan tetap berupa <em>0,6</em> alih-alih <em>0,6(x<sub>1</sub> + x<sub>2</sub>)</em>.</p>
  </details>

  <details>
  <summary><h3>B. Kendala perbandingan antar dua peubah</h3></summary>
  <p><strong>Catatan:</strong> Menulis syarat komposisi seperti &lsquo;minimal dua kali lipat&rsquo; atau &lsquo;tidak melebihi sepertiga&rsquo;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan kalimat perbandingan nisbah dua produk ke pertidaksamaan homogen (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola <em>x<sub>1</sub> &ge; k x<sub>2</sub> &hArr; x<sub>1</sub> &minus; k x<sub>2</sub> &ge; 0</em></li>
    <li>Menjaga arah tanda saat menyederhanakan pecahan</li>
    <li>Uji titik cepat untuk memastikan tidak terbalik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan linear <em>x<sub>1</sub>/x<sub>2</sub> &le; k</em> (<em>x<sub>2</sub> &gt; 0</em>) diubah menjadi <em>x<sub>1</sub> &minus; kx<sub>2</sub> &le; 0</em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu substitusi satu pasangan angka contoh yang jelas (misal 20 dan 10) ke rumus akhir untuk memastikan urutan <em>x<sub>1</sub></em> dan <em>x<sub>2</sub></em> tidak tertukar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah roti <em>x<sub>1</sub></em> minimal dua kali kue <em>x<sub>2</sub></em> ditulis <em>x<sub>1</sub> &ge; 2x<sub>2</sub></em> atau <em>x<sub>1</sub> &minus; 2x<sub>2</sub> &ge; 0</em>. Latihan: uji titik (10, 20) dan (25, 10) pada rumus tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala perbandingan kuadratik atau eksponensial.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alat pemodelan bauran produk Bab 8 dan Bab 10.</p>
  </details>

  <details>
  <summary><h3>C. Kendala mutu minimum dan maksimum gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menulis syarat kadar protein, energi, oktan, atau kelembaban campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kendala rata-rata tertimbang mutu bahan baku secara linear (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandungan nutrisi per kg bahan dikali berat bahan</li>
    <li>Syarat minimum (<em>&ge;</em>) untuk protein atau angka oktan</li>
    <li>Syarat maksimum (<em>&le;</em>) untuk kadar air atau belerang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tiap bahan <em>j</em> mengandung kadar <em>k<sub>ij</sub></em> per kg, syarat kadar rata-rata minimal <em>L<sub>i</sub></em> ditulis <em>&sum; (k<sub>ij</sub> &minus; L<sub>i</sub>)x<sub>j</sub> &ge; 0</em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total zat aktif di ruas kiri, bandingkan dengan target kadar dikali total berat campuran di ruas kanan, lalu pindahkan seluruh peubah ke kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jagung (10% protein) dan kedelai (40% protein) dicampur untuk mencapai minimal 20% protein menjadi <em>0,10x<sub>1</sub> + 0,40x<sub>2</sub> &ge; 0,20(x<sub>1</sub> + x<sub>2</sub>)</em> atau <em>&minus;0,10x<sub>1</sub> + 0,20x<sub>2</sub> &ge; 0</em>. Latihan: bentuk kendala untuk target protein minimal 20 kg tanpa syarat rasio.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencampuran zat yang mengalami reaksi kimia pengubahan massa tidak dicakup di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan model diet dan pakan ternak pada Bab 9.</p>
  </details>

  <details>
  <summary><h3>D. Kendala jumlah total campuran eksak</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan syarat komposisi persen dengan target ukuran batch tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan kendala persentase ketika total berat campuran diketahui konstan <em>T</em> (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi <em>&sum; x<sub>j</sub> = T</em> ke ruas kanan syarat persen</li>
    <li>Keuntungan koefisien menjadi angka konstanta sederhana</li>
    <li>Uji ulang agar total seluruh bahan tetap sama dengan <em>T</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika total campuran tetap <em>&sum; x<sub>j</sub> = T</em>, syarat kadar <em>&sum; k<sub>ij</sub>x<sub>j</sub> / T &ge; L<sub>i</sub></em> langsung menjadi <em>&sum; k<sub>ij</sub>x<sub>j</sub> &ge; L<sub>i</sub>T</em> (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan persamaan total <em>&sum; x<sub>j</sub> = T</em> benar-benar tertulis dalam daftar kendala sebelum mengganti penyebut dengan konstanta <em>T</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuat tepat 100 kg pakan dengan protein minimal 20% memberi <em>x<sub>1</sub> + x<sub>2</sub> = 100</em> dan <em>0,10x<sub>1</sub> + 0,40x<sub>2</sub> &ge; 20</em>. Latihan: cek apakah (40, 40) sah bila syarat total 100 kg berlaku.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika ukuran batch bebas ditentukan model, wajib kembali memakai linearisasi Subbab A.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan antara masalah batch tetap dan batch bebas di Bab 14.</p>
  </details>

  <details>
  <summary><h3>E. Audit titik uji kendala campuran</h3></summary>
  <p><strong>Catatan:</strong> Pengecekan numerik rasio asli agar hasil linearisasi terbukti ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kendala campuran hasil linearisasi memakai dua titik uji nyata (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji satu titik yang memenuhi syarat dan satu yang melanggar</li>
    <li>Pembandingan hasil rasio asli dengan ruas kiri linear</li>
    <li>Deteksi kesalahan tanda negatif saat memindahkan suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala linear sah bila memiliki tanda (lulus/gagal) identik dengan pertidaksamaan pecahan aslinya di seluruh titik positif yang diuji (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil komposisi (60, 40) dan (30, 40), hitung persentase manualnya terlebih dulu, lalu cocokkan dengan nilai pertidaksamaan linearnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas bahan pengikat maksimal 35% <em>x<sub>2</sub> &le; 0,35(x<sub>1</sub> + x<sub>2</sub>)</em> menghasilkan <em>&minus;0,35x<sub>1</sub> + 0,65x<sub>2</sub> &le; 0</em>; di (70, 30) memberi &minus;5 (lulus, 30%) dan di (50, 50) memberi +15 (gagal, 50%). Latihan: audit kendala <em>&minus;0,1x<sub>1</sub> + 0,2x<sub>2</sub> &ge; 0</em> di titik (50, 50) dan (80, 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis sensitivitas harga bahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan membuka syarat ketaknegatifan di Bab 7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Tanda ketaknegatifan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menegaskan alasan matematis dan praktis di balik syarat <em>x<sub>j</sub> &ge; 0</em> serta pengecualian peubah bebas tanda (Vanderbei, 2001).</p>

  <details>
  <summary><h3>A. Alasan fisik syarat <em>x<sub>j</sub> &ge; 0</em></h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa produksi atau pembelian barang tidak boleh bernilai negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan syarat ketaknegatifan secara eksplisit untuk seluruh peubah keputusan fisik (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti nol sebagai keputusan tidak menjalankan kegiatan</li>
    <li>Mengapa angka negatif merusak logika minimisasi biaya</li>
    <li>Penulisan ringkas <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em> di baris terakhir model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat ketaknegatifan membatasi domain pada ortan positif: <em>x<sub>j</sub> &ge; 0</em> untuk semua <em>j = 1, &hellip;, n</em> (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan selalu baris <em>x<sub>j</sub> &ge; 0</em> di bagian penutup setiap formulasi program linear tanpa terkecuali bagi besaran fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em>, minimisasi biaya pakan <em>4.000x<sub>1</sub> + 7.000x<sub>2</sub></em> dapat mengecil tanpa batas dengan mengisi nilai negatif. Latihan: tuliskan syarat ketaknegatifan lengkap untuk model empat bahan baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat bilangan bulat (<em>x<sub>j</sub> &isin; Z<sub>+</sub></em>) berada di cabang Integer Programming.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin daerah layak berada di kuadran pertama sebelum dibahas secara grafis di Buku 16.</p>
  </details>

  <details>
  <summary><h3>B. Peubah bebas tanda dan teknik pemisahan</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan singkat kasus perubahan bersih yang boleh positif maupun negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangani peubah tidak terbatas tanda (<em>urs</em>) dengan dekomposisi dua peubah tak negatif (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh praktis: selisih perubahan persediaan atau arus kas bersih</li>
    <li>Substitusi <em>x = x<sup>+</sup> &minus; x<sup>&minus;</sup></em> dengan <em>x<sup>+</sup>, x<sup>&minus;</sup> &ge; 0</em></li>
    <li>Interpretasi akhir bila <em>x<sup>+</sup> &gt; 0</em> atau <em>x<sup>&minus;</sup> &gt; 0</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah bebas tanda <em>x &isin; R</em> dapat diganti oleh selisih dua peubah tak negatif <em>x = x<sup>+</sup> &minus; x<sup>&minus;</sup></em> dengan <em>x<sup>+</sup>, x<sup>&minus;</sup> &ge; 0</em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika suatu besaran seperti perubahan saldo boleh naik atau turun, nyatakan sebagai selisih peubah kenaikan dan penurunan lalu pertahankan keduanya <em>&ge; 0</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perubahan produksi bulan ini dibanding bulan lalu <em>d = d<sup>+</sup> &minus; d<sup>&minus;</sup></em>; nilai <em>d = &minus;15</em> diwakili <em>d<sup>+</sup> = 0, d<sup>&minus;</sup> = 15</em>. Latihan: ubah model sederhana yang memuat satu peubah bebas tanda menjadi bentuk tak negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep lengkap dekomposisi dalam algoritma simpleks dibahas pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi jembatan rapi bagi model keseimbangan selisih di Bab 10.</p>
  </details>

  <details>
  <summary><h3>C. Batas bawah positif dibanding ketaknegatifan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat <em>x<sub>j</sub> &ge; 0</em> dari kewajiban minimum <em>x<sub>j</sub> &ge; m<sub>j</sub></em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat batas bawah positif sebagai kendala fungsional tersendiri (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran <em>x<sub>j</sub> &ge; 0</em> sebagai syarat domain dasar</li>
    <li>Peran <em>x<sub>j</sub> &ge; 10</em> sebagai kendala kontrak fungsional</li>
    <li>Mengapa batas bawah positif tetap aman jika ditulis terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <em>x<sub>j</sub> &ge; m<sub>j</sub></em> dengan <em>m<sub>j</sub> &gt; 0</em>, nilai <em>x<sub>j</sub></em> otomatis tak negatif, namun memisahkan keduanya memperjelas struktur tabel kendala (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis <em>x<sub>j</sub> &ge; m<sub>j</sub></em> bersama daftar kendala permintaan, lalu tetap tuliskan <em>x<sub>j</sub> &ge; 0</em> di baris domain paling bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontrak minimal 15 unit A ditulis <em>x<sub>1</sub> &ge; 15</em> di daftar kendala dan <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em> di bagian bawah. Latihan: periksa apakah peubah <em>x<sub>1</sub></em> boleh nol bila terdapat kendala <em>x<sub>1</sub> &ge; 15</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Substitusi pergeseran peubah <em>y = x &minus; m</em> dibahas pada analisis lanjut bila diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan penulisan kendala permintaan Bab 5.</p>
  </details>

  <details>
  <summary><h3>D. Implikasi kelalaian syarat ketaknegatifan</h3></summary>
  <p><strong>Catatan:</strong> Dampak langsung ketika baris <em>x<sub>j</sub> &ge; 0</em> terlupakan dalam formulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali gejala solusi tak masuk akal akibat hilangnya batasan tanda (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Produksi negatif yang &lsquo;menciptakan&rsquo; bahan baku palsu</li>
    <li>Biaya negatif tanpa batas pada minimisasi</li>
    <li>Pengaruhnya pada validitas daerah layak grafis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghilangkan <em>x<sub>j</sub> &ge; 0</em> memungkinkan suku <em>a<sub>ij</sub>x<sub>j</sub> &lt; 0</em> yang seolah menambah stok sumber daya tersedia secara artifisial (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menguji model dengan software atau hitungan manual, segera periksa apakah semua peubah bernilai nol atau positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan <em>x<sub>1</sub> = &minus;10</em>, kendala tepung <em>0,5x<sub>1</sub> + 0,8x<sub>2</sub> &le; 40</em> berubah seolah stok tepung naik menjadi 45 kg. Latihan: jelaskan efek serupa pada kendala waktu mesin bubut.</p>
  <h4>Batas Cakupan</h4>
  <p>Penelusuran titik tak terbatas secara grafis dibahas mendalam pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan daftar periksa kesalahan formulasi pada Bab 12.</p>
  </details>

  <details>
  <summary><h3>E. Menulis blok tanda lengkap sebagai standar baku</h3></summary>
  <p><strong>Catatan:</strong> Format akhir baris domain yang rapi untuk seluruh model program linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membiasakan penulisan notasi domain baku di akhir setiap model (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar peubah kontinu tak negatif</li>
    <li>Penandaan peubah bebas tanda bila ada</li>
    <li>Pengelompokan peubah berindeks <em>x<sub>ij</sub> &ge; 0, &forall;i, j</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan domain baku menyertakan seluruh peubah yang digunakan pada tujuan dan kendala tepat satu kali dengan batasnya (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satu per satu simbol peubah yang muncul di fungsi tujuan dan kendala, lalu salin ke baris domain akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em> untuk dua produk, atau <em>x<sub>ij</sub> &ge; 0</em> untuk <em>i = 1, 2; j = 1, 2, 3</em>. Latihan: lengkapi blok domain untuk model campuran tiga bahan dan dua produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas notasi pemrograman solver komputer (Python/Excel).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membuka model maksimisasi campuran produk di Bab 8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Model maksimisasi campuran produk</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkai seluruh unsur Bab 2 sampai Bab 7 menjadi satu model penuh penentuan bauran produk (<em>product mix</em>) yang memaksimalkan laba (Hillier &amp; Lieberman, 2001).</p>

  <details>
  <summary><h3>A. Anatomi masalah campuran produk</h3></summary>
  <p><strong>Catatan:</strong> Struktur khas perusahaan yang memproduksi beberapa barang memakai sumber daya bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan matriks bahan-produk ke dalam satu formulasi maksimisasi utuh (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan peubah kuantitas produksi tiap jenis barang</li>
    <li>Daftar seluruh proses bersama (bahan, tenaga kerja, mesin)</li>
    <li>Batas penjualan pasar masing-masing produk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model campuran produk klasik: <em>Maks Z = &sum; c<sub>j</sub>x<sub>j</sub></em> dengan kendala <em>&sum; a<sub>ij</sub>x<sub>j</sub> &le; b<sub>i</sub></em> dan <em>0 &le; x<sub>j</sub> &le; d<sub>j</sub></em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel matriks data (baris = sumber daya, kolom = produk, kolom akhir = kapasitas), lalu ubah tiap baris menjadi satu pertidaksamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bengkel membuat produk A (laba Rp50.000, bubut 2 jam, frais 1 jam) dan B (laba Rp40.000, bubut 1 jam, frais 2 jam) dengan batas 100 jam dan 80 jam. Latihan: tuliskan model lengkap tiga baris kendala dan blok domain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penentuan urutan antrean pekerjaan di lantai produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3, Bab 4, Bab 5, dan Bab 7 dalam satu kerangka operasional.</p>
  </details>

  <details>
  <summary><h3>B. Menangani kapasitas multi-stasiun dan multi-produk</h3></summary>
  <p><strong>Catatan:</strong> Memperluas formulasi dari dua menjadi tiga produk dan empat mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun model bauran produk berskala menengah tanpa terlewat satu pun kendala stasiun kerja (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan tabel data 4 &times; 3 yang rapi</li>
    <li>Verifikasi setiap entri nol saat suatu produk tidak melewati mesin tertentu</li>
    <li>Penulisan ringkas tiga baris produk dengan margin masing-masing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika produk <em>j</em> tidak menggunakan sumber daya <em>i</em>, koefisien teknisnya bernilai <em>a<sub>ij</sub> = 0</em> sehingga suku tersebut tidak muncul di kendala <em>i</em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel matriks penuh dahulu termasuk angka 0 agar pergeseran kolom tidak terjadi saat menyalin ke rumus aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produk C tidak melewati mesin frais sehingga <em>a<sub>frais,C</sub> = 0</em> dan kendala frais tetap <em>x<sub>A</sub> + 2x<sub>B</sub> &le; 80</em>. Latihan: lengkapi model untuk tiga produk pada mesin potong, rakit, dan cat.</p>
  <h4>Batas Cakupan</h4>
  <p>Matriks jarang berukuran ratusan kolom diproses dengan perangkat lunak optimasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kerapian matriks sebelum beralih ke model pakan Bab 9.</p>
  </details>

  <details>
  <summary><h3>C. Menambahkan kendala proporsi bauran produk</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan maksimisasi laba dengan syarat keseimbangan penjualan antar produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyertakan kendala perbandingan penjualan atau keragaman produk dalam model bauran (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat variasi agar satu produk tidak mendominasi penuh</li>
    <li>Batas minimal produk pelengkap demi kepuasan pelanggan</li>
    <li>Linearisasi syarat proporsi penjualan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bauran penjualan <em>x<sub>A</sub> &le; p(x<sub>A</sub> + x<sub>B</sub>)</em> diubah menjadi <em>(1 &minus; p)x<sub>A</sub> &minus; px<sub>B</sub> &le; 0</em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis syarat keragaman setelah semua kendala sumber daya agar struktur model mudah dibaca dan diaudit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produk A paling banyak 70% dari total unit menjadi <em>0,3x<sub>A</sub> &minus; 0,7x<sub>B</sub> &le; 0</em>. Latihan: uji apakah rencana (40, 20) memenuhi syarat tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek substitusi permintaan lintas produk non-linear tidak dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan teknik Bab 6 ke kasus bauran produk nyata.</p>
  </details>

  <details>
  <summary><h3>D. Uji kelayakan satu rencana produksi awal</h3></summary>
  <p><strong>Catatan:</strong> Pengecekan manual bahwa model tidak mustahil dipenuhi oleh rencana wajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi konsistensi angka kendala menggunakan satu titik uji positif (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi satu titik produksi masuk akal ke seluruh kendala</li>
    <li>Perhitungan sisa kapasitas tiap sumber daya (<em>slack</em> intuitif)</li>
    <li>Evaluasi laba contoh <em>Z</em> untuk membandingkan kewajaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana uji <em>x<sub>0</sub></em> dinyatakan layak bila seluruh kendala dan syarat ketaknegatifan terpenuhi bersamaan (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan rencana (40, 20) pada bengkel Subbab A ke kendala bubut dan frais, catat selisih sisa kapasitas, lalu hitung laba <em>Z</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (40, 20), bubut = 100/100 jam (penuh), frais = 80/80 jam (penuh), laba <em>Z = Rp2.800.000</em>. Latihan: uji apakah (30, 30) layak dan berapa sisa jam mesinnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membuktikan keoptimalan global (menjadi ranah Buku 16 dan 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah wajib verifikasi model pada Bab 11 dan Bab 18.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi siap serah ke tahap penyelesaian</h3></summary>
  <p><strong>Catatan:</strong> Format akhir lembar formulasi yang bersih dan siap dikerjakan grafis maupun solver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun ringkasan model maksimisasi satu halaman yang lengkap dan mudah diaudit (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan baku: definisi peubah, fungsi tujuan, kendala berlabel, domain</li>
    <li>Pelabelan kode kendala (K1, K2, &hellip;) untuk memudahkan rujukan</li>
    <li>Catatan satuan di setiap baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi formulasi standar memungkinkan analis kedua memverifikasi ulang makna setiap koefisien tanpa membaca ulang seluruh narasi (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label nama deskriptif di sisi kanan tiap baris kendala, misalnya &lsquo;(jam bubut)&rsquo; atau &lsquo;(kuota A)&rsquo;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100 (jam mesin bubut)</em> jelas maksud dan satuannya. Latihan: rapikan formulasi lengkap dari soal Subbab A sesuai standar dokumentasi ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kode implementasi solver.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mengantar pembaca ke model minimisasi biaya pakan di Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Model minimisasi biaya pakan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan formulasi klasik masalah diet atau campuran pakan ternak (<em>feed mix</em>) untuk memenuhi gizi minimum dengan biaya serendah mungkin (Winston, 2004).</p>

  <details>
  <summary><h3>A. Anatomi masalah diet dan pakan ternak</h3></summary>
  <p><strong>Catatan:</strong> Struktur khas minimisasi biaya bahan baku dengan batas bawah kandungan nutrisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun model minimisasi biaya pakan lengkap dari tabel harga dan kadar nutrisi (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah keputusan berupa massa tiap bahan (kg)</li>
    <li>Fungsi tujuan minimisasi total biaya pembelian</li>
    <li>Kendala nutrisi minimum bertanda <em>&ge;</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model diet klasik berbentuk <em>Min Z = &sum; c<sub>j</sub>x<sub>j</sub></em> dengan kendala <em>&sum; a<sub>ij</sub>x<sub>j</sub> &ge; b<sub>i</sub></em> dan <em>x<sub>j</sub> &ge; 0</em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel dua arah: baris = jenis nutrisi (protein, kalori, mineral), kolom = bahan baku (jagung, kedelai), baris terbawah = harga per kg.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jagung (Rp4.000/kg, 0,10 kg protein/kg, 3,0 Mkal/kg) dan kedelai (Rp7.000/kg, 0,40 kg protein/kg, 2,0 Mkal/kg) untuk minimal 20 kg protein dan 180 Mkal memberi <em>Min Z = 4.000x<sub>1</sub> + 7.000x<sub>2</sub></em>. Latihan: tuliskan kedua kendala nutrisi dan uji titik (40, 40).</p>
  <h4>Batas Cakupan</h4>
  <p>Keberagaman rasa dan palatabilitas manusia dibahas secara kualitatif sebagai batas model.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kendala campuran Bab 6 pada konteks minimisasi nyata.</p>
  </details>

  <details>
  <summary><h3>B. Batas atas toksisitas atau kandungan serat maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan pertidaksamaan <em>&le;</em> agar bahan tertentu tidak meracuni atau merusak mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan kendala nutrisi minimum dan batas aman maksimum dalam satu formulasi (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan baris <em>&ge;</em> (protein) dan <em>&le;</em> (serat kasar atau lemak)</li>
    <li>Batas maksimum proporsi satu bahan murah</li>
    <li>Pengecekan keseimbangan antar keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pakan realistis memadukan kendala gizi minimum <em>&sum; a<sub>ij</sub>x<sub>j</sub> &ge; b<sub>i</sub><sup>min</sup></em> dan batas toleransi <em>&sum; d<sub>kj</sub>x<sub>j</sub> &le; b<sub>k</sub><sup>maks</sup></em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah setiap bahan mengandung zat yang harus dibatasi atasnya (misal kadar garam atau lemak), lalu tambahkan satu baris <em>&le;</em> terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kadar kedelai dibatasi maksimal 60% dari total berat menjadi <em>&minus;0,6x<sub>1</sub> + 0,4x<sub>2</sub> &le; 0</em>. Latihan: uji kelayakan (40, 40) terhadap batas maksimum tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup interaksi penyerapan zat besi/kalsium non-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga realisme biologis model sebelum menguji konflik di Bab 11.</p>
  </details>

  <details>
  <summary><h3>C. Menangani variasi kadar per satuan berat dan persen</h3></summary>
  <p><strong>Catatan:</strong> Konversi yang sering memicu kesalahan skala antara persen, gram, dan kg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyeragamkan semua kadar nutrisi ke satuan konsisten per kg bahan sebelum menyusun rumus (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi 10% menjadi 0,10 kg/kg atau 100 g/kg</li>
    <li>Penyelarasan ruas kanan target kebutuhan dalam unit yang sama</li>
    <li>Pemeriksaan kewajaran angka hasil substitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh koefisien <em>a<sub>ij</sub></em> pada baris <em>i</em> wajib dinyatakan dalam satuan [unit nutrisi <em>i</em>] per [unit peubah <em>x<sub>j</sub></em>] (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu satuan paling mudah (biasanya gram atau desimal kg) per baris nutrisi, lalu konversikan seluruh angka di baris tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila protein ditulis dalam desimal (0,10 dan 0,40), maka target 20.000 gram harus diubah menjadi 20 kg agar sebanding. Latihan: ubah baris kalsium (2% dan 5%, minimal 3 kg) menjadi dua versi yang ekuivalen (kg dan gram).</p>
  <h4>Batas Cakupan</h4>
  <p>Variansi alami kadar panen bahan baku dibahas dalam analisis probabilistik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian dimensi Bab 2 pada aplikasi nutrisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <em>10x<sub>1</sub> + 40x<sub>2</sub> &ge; 20</em> dengan mencampur persen utuh dan kilogram.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan campuran layak murah dan mahal</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi manual dua sampai tiga komposisi layak untuk membangun intuisi biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan total biaya serta surplus gizi dari beberapa titik uji layak (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi serentak ke kendala protein, kalori, dan biaya</li>
    <li>Menghitung kelebihan nutrisi di atas batas minimum</li>
    <li>Menangkap trade-off antara harga murah dan kepadatan gizi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Surplus kendala ke-<em>i</em> adalah <em>s<sub>i</sub> = &sum; a<sub>ij</sub>x<sub>j</sub> &minus; b<sub>i</sub> &ge; 0</em> yang menyatakan kelebihan pemenuhan target (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total biaya dan surplus masing-masing kendala pada tiga rencana campuran layak yang berbeda, lalu susun dalam tabel perbandingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: campuran (40, 40) memberi protein 20 kg (surplus 0), kalori 200 Mkal (surplus 20), biaya Rp440.000; dibanding (30, 50) berbiaya Rp470.000. Latihan: hitung biaya dan surplus untuk (60, 35).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membuktikan (40, 40) adalah biaya minimum mutlak (dilakukan di Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani tahap formulasi dengan pembacaan tabel titik pojok di Buku 16.</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan formulasi pakan akhir yang siap pakai</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tujuan, gizi minimum, batas aman, dan syarat ketaknegatifan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan satu formulasi minimisasi biaya pakan lengkap dan terverifikasi (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan definisi peubah (kg/hari)</li>
    <li>Urutan baris terstruktur: tujuan, gizi min, batas maks, domain</li>
    <li>Verifikasi ulang seluruh koefisien terhadap tabel data awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formulasi diet lengkap memungkinkan peternak atau pabrik pakan menginput koefisien langsung ke solver tanpa tafsiran ganda (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca balik setiap baris persamaan menjadi kalimat bahasa Indonesia biasa; pastikan bunyinya cocok dengan teks soal asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris <em>3,0x<sub>1</sub> + 2,0x<sub>2</sub> &ge; 180</em> dibaca &lsquo;total energi dari jagung dan kedelai minimal 180 Mkal per hari&rsquo;. Latihan: lakukan pembacaan balik untuk seluruh model Subbab A dan B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penentuan stok pengadaan gudang antar minggu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan membuka model campuran dengan prioritas di Bab 10.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Model campuran dengan prioritas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menangani beberapa sasaran yang tidak sebanding memakai kendala ambang batas, bobot skalar, dan penalti linear sederhana (Hillier &amp; Lieberman, 2001).</p>

  <details>
  <summary><h3>A. Mengubah tujuan sekunder menjadi kendala ambang</h3></summary>
  <p><strong>Catatan:</strong> Teknik paling praktis memprioritaskan satu tujuan utama sembari menjaga mutu tujuan kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun model prioritas dengan mengunci batas minimal atau maksimal sasaran kedua (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan satu indikator utama sebagai fungsi tujuan <em>Z</em></li>
    <li>Penetapan batas kinerja wajib bagi indikator pendukung</li>
    <li>Kelebihan: tetap murni program linear standar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode <em>&epsilon;-constraint</em> memaksimalkan tujuan utama <em>Z<sub>1</sub>(x)</em> dengan tambahan kendala <em>Z<sub>2</sub>(x) &ge; &epsilon;</em> untuk sasaran kedua (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan sasaran berdasarkan prioritas manajemen; taruh prioritas satu di <em>Maks/Min Z</em>, dan ubah prioritas dua menjadi satu baris kendala baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tujuan utama memaksimalkan laba dan tujuan kedua menjaga total produksi minimal 50 unit, tambahkan <em>x<sub>1</sub> + x<sub>2</sub> &ge; 50</em>. Latihan: ubah masalah minimisasi biaya dengan target mutu minimal 85 menjadi formulasi linear.</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva Pareto penuh untuk semua nilai <em>&epsilon;</em> dibahas pada optimasi multi-objektif lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan Bab 8 dan Bab 9 ke keputusan berprioritas ganda.</p>
  </details>

  <details>
  <summary><h3>B. Pembobotan linear dua tujuan sepadan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua kriteria bersatuan sama atau ternormalisasi ke satu fungsi tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan fungsi tujuan tertimbang <em>Z = w<sub>1</sub>Z<sub>1</sub> + w<sub>2</sub>Z<sub>2</sub></em> secara konsisten (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat penyamaan satuan sebelum menjumlahkan dua tujuan</li>
    <li>Pemilihan bobot <em>w<sub>1</sub>, w<sub>2</sub> &ge; 0</em> dengan <em>w<sub>1</sub> + w<sub>2</sub> = 1</em></li>
    <li>Peringatan tanda berlawanan antara laba (+) dan biaya (&minus;)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tujuan gabungan tertimbang berbentuk <em>Maks Z = w<sub>1</sub>Z<sub>1</sub>(x) &minus; w<sub>2</sub>Z<sub>2</sub>(x)</em> bila <em>Z<sub>1</sub></em> ingin dimaksimalkan dan <em>Z<sub>2</sub></em> diminimalkan (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan keduanya bersatuan moneter (misal rupiah) atau sudah dinormalisasi, lalu kalikan masing-masing dengan bobot kepentingannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggabungkan laba (Rp/hari) berbobot 0,7 dan penalti limbah (Rp/hari) berbobot 0,3 menghasilkan <em>Maks Z = 0,7 Laba &minus; 0,3 BiayaLimbah</em>. Latihan: bentuk fungsi tujuan gabungan untuk dua pos biaya waktu dan upah.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode <em>Analytical Hierarchy Process</em> untuk menentukan bobot subjektif di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan menjumlahkan rupiah langsung dengan jam tanpa faktor konversi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung skor jam kerja dan juta rupiah tanpa penyetaraan satuan atau normalisasi.</p>
  </details>

  <details>
  <summary><h3>C. Peubah deviasi untuk sasaran lunak sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengenal cara memodelkan target yang diinginkan tetapi boleh meleset dengan penalti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis kendala target memakai selisih kurang (<em>d<sup>&minus;</sup></em>) dan selisih lebih (<em>d<sup>+</sup></em>) (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan <em>f(x) + d<sup>&minus;</sup> &minus; d<sup>+</sup> = T</em> dengan <em>d<sup>&minus;</sup>, d<sup>+</sup> &ge; 0</em></li>
    <li>Meminimalkan penalti deviasi yang tidak diinginkan</li>
    <li>Perbedaan kendala lunak dari kendala keras wajib</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika target produksi sebesar <em>T</em> boleh kurang namun dikenai penalti per unit kekurangan, tulis <em>x<sub>1</sub> + x<sub>2</sub> + d<sup>&minus;</sup> &minus; d<sup>+</sup> = T</em> dan minimalkan <em>p &middot; d<sup>&minus;</sup></em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan sepasang peubah deviasi tak negatif hanya pada kendala yang dinyatakan &lsquo;diusahakan&rsquo; atau &lsquo;target fleksibel&rsquo;, bukan batas hukum/fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target 100 unit dengan denda kekurangan Rp5.000/unit ditulis <em>x<sub>1</sub> + x<sub>2</sub> + d<sup>&minus;</sup> &minus; d<sup>+</sup> = 100</em> dan suku biaya <em>+5.000d<sup>&minus;</sup></em>. Latihan: ubah bila yang didenda justru kelebihan produksi di atas 100 unit.</p>
  <h4>Batas Cakupan</h4>
  <p><em>Lexicographic goal programming</em> berjenjang banyak dipelajari di OR lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan fleksibilitas bisnis secara elegan tanpa keluar dari linearitas.</p>
  </details>

  <details>
  <summary><h3>D. Menjaga konsistensi saat kendala prioritas bertabrakan</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi awal bila syarat target terlalu tinggi dibanding kapasitas sumber daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kendala keras yang tak bisa ditawar dari kendala prioritas yang bisa dilonggarkan (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan daftar kendala keras (mesin, hukum) dan lunak (target)</li>
    <li>Uji apakah dua syarat prioritas saling meniadakan</li>
    <li>Urutan pelonggaran bila model tak layak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaklayakan akibat target berlebih diatasi dengan mengonversi kendala prioritas terendah menjadi kendala lunak berpenalti (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Labeli tiap baris kendala dengan [Keras] atau [Prioritas] agar jelas baris mana yang boleh disesuaikan jika terjadi benturan kapasitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kapasitas oven hanya cukup untuk 50 roti tetapi target penjualan minimal 60 roti, target pasar diberi label [Prioritas] dan dilonggarkan dengan penalti kekurangan. Latihan: tandai label keras/prioritas pada lima kendala cerita bengkel.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian konflik grafis daerah kosong dibahas di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke bab pemeriksaan kelayakan model (Bab 11).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan struktur model campuran multi-prioritas</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga pendekatan prioritas (ambang batas, bobot, deviasi) dalam satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih teknik pemodelan prioritas paling sederhana sesuai informasi soal (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan memakai <em>&epsilon;-constraint</em></li>
    <li>Kapan memakai bobot linear tertimbang</li>
    <li>Kapan memakai peubah deviasi berpenalti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan pendekatan prioritas bergantung pada apakah informasi yang tersedia berupa batas minimum mutlak, bobot kepentingan relatif, atau biaya denda per unit (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan frasa di soal dengan tabel tiga pendekatan sebelum menulis baris tambahan agar model tetap ramping dan mudah ditafsirkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: frasa &lsquo;biaya denda kekurangan Rp5.000/unit&rsquo; langsung mengarah ke peubah deviasi <em>d<sup>&minus;</sup></em>. Latihan: pilih metode paling tepat untuk tiga studi kasus singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman kuadratik atau penalti tak-linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan membuka pemeriksaan kelayakan model di Bab 11.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Memeriksa kelayakan model</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun prosedur audit cepat untuk memastikan model hasil formulasi konsisten, masuk akal, berdimensi seragam, dan memiliki minimal satu solusi layak (Vanderbei, 2001).</p>

  <details>
  <summary><h3>A. Uji substitusi titik uji layak</h3></summary>
  <p><strong>Catatan:</strong> Langkah praktis membuktikan model tidak memuat kontradiksi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari dan menguji satu titik contoh yang memenuhi seluruh baris kendala (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan satu solusi intuitif dari cerita soal</li>
    <li>Substitusi berurutan ke setiap baris kendala</li>
    <li>Pencatatan margin sisa (<em>slack</em>) atau kelebihan (<em>surplus</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah formulasi dikatakan layak (<em>feasible</em>) apabila terdapat minimal satu vektor <em>x &ge; 0</em> yang memenuhi seluruh kendala fungsionalnya secara serentak (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji titik (0, 0) terlebih dahulu untuk model maksimisasi murni <em>&le;</em>; bila ada kendala <em>&ge;</em> atau <em>=</em>, pilih titik positif realistis dari cerita.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model katering <em>x<sub>1</sub> + x<sub>2</sub> &le; 100</em> dan <em>2x<sub>1</sub> + x<sub>2</sub> &le; 140</em>, titik uji (40, 50) memberi total 90 &le; 100 (sisa 10) dan waktu 130 &le; 140 (sisa 10), sehingga model terbukti layak. Latihan: uji titik (40, 20) pada model bengkel Bab 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ketidaklayakan umum tanpa titik uji dilakukan melalui metode grafis (Buku 16) atau Fase I Simpleks (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi filter keamanan utama sebelum model diserahkan ke tahap komputasi.</p>
  </details>

  <details>
  <summary><h3>B. Pemeriksaan dimensi dan konsistensi satuan</h3></summary>
  <p><strong>Catatan:</strong> Audit ulang semua koefisien baris per baris agar tidak ada pencampuran unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kesamaan satuan antara ruas kiri dan ruas kanan setiap kendala (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan satuan tiap suku <em>a<sub>ij</sub>x<sub>j</sub></em></li>
    <li>Deteksi satuan waktu tercampur (jam vs menit)</li>
    <li>Deteksi satuan moneter tercampur (ribu rupiah vs rupiah penuh)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris kendala <em>i</em> harus homogen dimensi sehingga <em>[a<sub>ij</sub>][x<sub>j</sub>] = [b<sub>i</sub>]</em> untuk semua <em>j</em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nama satuan di sebelah kanan setiap baris, periksa satu per satu dari fungsi tujuan sampai baris kendala terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>0,5 kg/buah &times; x<sub>1</sub> buah + 0,8 kg/buah &times; x<sub>2</sub> buah &le; 40 kg</em> terbukti homogen kg. Latihan: temukan satu kesalahan satuan pada kendala <em>2 jam &middot; x<sub>1</sub> + 30 menit &middot; x<sub>2</sub> &le; 100 jam</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemeriksaan dimensi dasar, bukan analisis tak-berdimensi rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah cacat tersembunyi yang menyebabkan solver mengeluarkan hasil tidak masuk akal.</p>
  </details>

  <details>
  <summary><h3>C. Mendeteksi konflik antar kendala berlawanan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pasangan baris kendala yang langsung saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ketidaklayakan struktural dari dua pertidaksamaan sejajar atau batas bertabrakan (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus batas minimum melebihi batas maksimum (<em>x<sub>1</sub> &ge; 50</em> dan <em>x<sub>1</sub> &le; 30</em>)</li>
    <li>Kasus kapasitas tak cukup memenuhi kuota wajib</li>
    <li>Tanda-tanda kendala terlalu ketat karena salah baca soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua kendala menghasilkan <em>&sum; a<sub>j</sub>x<sub>j</sub> &ge; L</em> dan <em>&sum; a<sub>j</sub>x<sub>j</sub> &le; U</em> dengan <em>L &gt; U</em>, daerah layak model pasti kosong (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan batas bawah dan batas atas untuk setiap peubah maupun jumlah totalnya sebelum menyelesaikan model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kontrak menuntut <em>x<sub>1</sub> + x<sub>2</sub> &ge; 90</em> tetapi oven hanya muat <em>x<sub>1</sub> + x<sub>2</sub> &le; 75</em>, model mustahil layak. Latihan: periksa apakah pasangan <em>x<sub>1</sub> &ge; 20, x<sub>2</sub> &ge; 30, x<sub>1</sub> + x<sub>2</sub> &le; 45</em> layak.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi kompromi ketika konflik memang berasal dari bisnis nyata dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rambu awal menuju pembahasan daerah kosong pada Buku 16.</p>
  </details>

  <details>
  <summary><h3>D. Uji kelengkapan syarat soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Pencocokan silang tiap kalimat angka di soal dengan satu baris model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada satu pun syarat penting yang terlewat atau tertulis dua kali (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik memberi tanda centang pada tiap kalimat bersyarat di soal</li>
    <li>Mengecek apakah seluruh angka relevan telah masuk model</li>
    <li>Mencatat angka pengalih yang sengaja diabaikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit keterlacakan menjamin pemetaan satu-ke-satu antara syarat teknis narasi dan baris kendala/koefisien model (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca soal kalimat demi kalimat sambil menunjuk bagian rumus mana yang mewakilinya; sisakan hanya kalimat latar belakang umum tanpa tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kalimat &lsquo;biaya sewa gedung Rp5.000.000/bulan&rsquo; ditandai pengalih biaya tetap, sedangkan &lsquo;jam bubut 100 jam&rsquo; dicentang pada kendala K1. Latihan: lakukan centang keterlacakan pada soal pakan Bab 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup validasi statistik kebenaran data survei lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian tingkat akhir sebelum mengulas daftar kesalahan umum Bab 12.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa lima menit pra-penyelesaian</h3></summary>
  <p><strong>Catatan:</strong> Prosedur ringkas audit mandiri setiap formulasi program linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan checklist lima butir untuk memastikan model siap dihitung secara grafis atau solver (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Butir 1–2: peubah jelas dan tujuan terukur</li>
    <li>Butir 3–4: seluruh kendala linear, satuan konsisten, dan domain lengkap</li>
    <li>Butir 5: minimal satu titik uji berhasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist pra-penyelesaian memangkas kesalahan formulasi dasar sebelum analis menghabiskan waktu di tahap perhitungan (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang kelima butir berurutan di sudut lembar kerja sebelum mengunci formulasi final.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model bengkel Bab 8 lulus seluruh lima butir dengan titik uji (40, 20). Latihan: audit formulasi buatan sendiri dari soal Bab 6 Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji sensitivitas pasca-optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan mengantar pembaca ke analisis kesalahan umum di Bab 12.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum formulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kekeliruan formulasi yang paling sering terjadi beserta contoh perbaikan konkretnya agar pembaca terhindar dari model keliru (Taha, 2007).</p>

  <details>
  <summary><h3>A. Salah arah tanda pertidaksamaan</h3></summary>
  <p><strong>Catatan:</strong> Kekeliruan menukar <em>&le;</em> dan <em>&ge;</em> pada batas kapasitas atau kuota minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi serta memperbaiki arah pertidaksamaan yang bertentangan dengan kalimat soal (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: produksi nol selalu tampak layak padahal ada kontrak wajib</li>
    <li>Frasa jebakan: &lsquo;tidak kurang dari&rsquo; (= <em>&ge;</em>) dan &lsquo;paling banyak&rsquo; (= <em>&le;</em>)</li>
    <li>Uji cepat memakai angka ekstrem 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi titik nol membedakan kendala batas atas (<em>0 &le; b<sub>i</sub></em> benar) dari batas bawah wajib (<em>0 &ge; b<sub>i</sub></em> salah untuk <em>b<sub>i</sub> &gt; 0</em>) (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan secara lisan: apakah memproduksi 0 unit melanggar kalimat ini? Jika ya, tanda wajib <em>&ge;</em> atau <em>=</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kalimat &lsquo;kebutuhan protein tidak kurang dari 20 kg&rsquo; salah bila ditulis <em>&le; 20</em>; bentuk benar adalah <em>&ge; 20</em>. Latihan: koreksi tanda pada empat kalimat batas bersyarat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembalikan tanda akibat perkalian negatif di aljabar dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Meneguhkan disiplin tanda Bab 1 dan Bab 5.</p>
  </details>

  <details>
  <summary><h3>B. Menulis kendala tetap non-linear</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan perkalian antar peubah atau pecahan berpeubah langsung ke model LP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali suku non-linear terselubung dan meluruskan yang bisa dilinearisasi (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk terlarang: <em>x<sub>1</sub>x<sub>2</sub></em>, <em>x<sub>1</sub><sup>2</sup></em>, <em>&radic;x<sub>1</sub></em>, dan rasio <em>x<sub>1</sub>/x<sub>2</sub></em></li>
    <li>Pembedaan non-linear sejati dari rasio yang bisa dikali silang</li>
    <li>Contoh perbaikan rasio proporsi campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertidaksamaan pecahan linear <em>x<sub>1</sub>/(x<sub>1</sub> + x<sub>2</sub>) &ge; p</em> dapat dilinearisasi menjadi <em>(1 &minus; p)x<sub>1</sub> &minus; px<sub>2</sub> &ge; 0</em> selama <em>x<sub>1</sub> + x<sub>2</sub> &gt; 0</em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai setiap suku kendala dan tujuan: pastikan hanya ada konstanta dikali tepat satu peubah berpangkat satu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>x<sub>1</sub>/(x<sub>1</sub> + x<sub>2</sub>) &ge; 0,6</em> wajib diubah menjadi <em>0,4x<sub>1</sub> &minus; 0,6x<sub>2</sub> &ge; 0</em>. Latihan: identifikasi mana dari empat rumus yang valid linear dan mana yang non-linear sejati.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik linearisasi potongan-garis (<em>piecewise linear</em>) berada di OR lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali aturan Bab 1 Subbab C dan Bab 6 Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengalikan silang rasio ketika tanda penyebut belum dipastikan positif.</p>
  </details>

  <details>
  <summary><h3>C. Mencampur harga jual, biaya variabel, dan biaya tetap</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan menghitung koefisien <em>c<sub>j</sub></em> sehingga arah pilihan produk meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi koefisien fungsi tujuan agar mencerminkan margin kontribusi atau biaya variabel sejati (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan omzet kotor alih-alih laba bersih per unit</li>
    <li>Memasukkan biaya sewa bulanan ke koefisien tiap unit barang</li>
    <li>Melupakan biaya bahan baku dalam perhitungan margin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tetap <em>F</em> hanya menggeser nilai <em>Z</em> secara konstan dan tidak memengaruhi solusi optimum <em>x*</em> selama model linear (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang tiap <em>c<sub>j</sub></em> memakai rumus satu-per-satu: harga jual dikurangi seluruh biaya yang muncul karena membuat 1 unit barang tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: roti berharga jual Rp20.000 dan berbiaya bahan+kerja Rp12.000 harus memakai <em>c<sub>1</sub> = 8.000</em>, bukan 20.000. Latihan: koreksi fungsi tujuan yang mencampur omzet produk A dengan laba produk B.</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan tutup pabrik jangka panjang yang memuat biaya tetap biner berada di Integer Programming.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan ketelitian Bab 3 Subbab B.</p>
  </details>

  <details>
  <summary><h3>D. Lupa konversi satuan dan syarat domain</h3></summary>
  <p><strong>Catatan:</strong> Dua kekeliruan teknis ringan yang paling sering menghilangkan nilai sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menangkap ketimpangan satuan dan hilangnya baris <em>x<sub>j</sub> &ge; 0</em> dalam satu putaran cek (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan mencampur jam dengan menit pada satu kendala mesin</li>
    <li>Lupa menuliskan baris domain <em>x<sub>j</sub> &ge; 0</em> di penutup model</li>
    <li>Salah menggeser koma desimal persentase</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehilangan syarat <em>x<sub>j</sub> &ge; 0</em> memperluas daerah layak ke kuadran negatif sehingga merusak sifat terbatas model (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bacakan ulang setiap baris kendala bersama satuannya secara eksplisit dan pastikan baris ketaknegatifan berada paling bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>2x<sub>1</sub> + 3x<sub>2</sub> &le; 2,5</em> (jam) keliru bila koefisien 2 dan 3 dalam menit; perbaikannya <em>2x<sub>1</sub> + 3x<sub>2</sub> &le; 150</em> (menit). Latihan: perbaiki tiga baris model cacat satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada model deterministik manual.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kesiapan pembaca menghadapi latihan penuh Bab 13 dan Bab 14.</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnosis model cacat lengkap</h3></summary>
  <p><strong>Catatan:</strong> Satu studi formulasi bermasalah yang mengandung empat kesalahan klasik sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan dan memperbaiki seluruh cacat formulasi tanpa melihat kunci jawaban terlebih dulu (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan definisi peubah dan arah tujuan</li>
    <li>Pengecekan tanda, linearitas, dan satuan semua kendala</li>
    <li>Uji ulang memakai satu titik numerik layak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan mengkritik model orang lain merupakan indikator paling kuat bahwa pembaca benar-benar menguasai prinsip formulasi (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan baris demi baris model cacat dengan cerita aslinya, tandai tiap kesalahan dengan kode (T=tanda, S=satuan, L=linearitas, D=domain), lalu tulis ulang versi benarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model pakan contoh sengaja memakai tanda <em>&le;</em> pada protein, membiarkan rasio pecahan, dan lupa <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em>. Latihan: tulis ulang versi bersihnya dan uji titik (40, 40).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum meminta penyelesaian titik optimum grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar pembaca ke latihan maksimisasi di Bab 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan formulasi maksimisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan bertahap menyusun model maksimisasi laba, output, dan pemanfaatan kapasitas secara mandiri (Hillier &amp; Lieberman, 2001).</p>

  <details>
  <summary><h3>A. Soal dua produk dua kendala kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Latihan fondasi menerjemahkan cerita pendek langsung ke bentuk model standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan model maksimisasi dua peubah dua kendala secara tepat dan lengkap (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi dua peubah produksi dengan satuan unit/hari</li>
    <li>Penulisan margin kontribusi sebagai fungsi tujuan</li>
    <li>Penyusunan dua pertidaksamaan batas kapasitas dan domain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model maksimisasi dasar: <em>Maks Z = c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub></em> dengan <em>a<sub>11</sub>x<sub>1</sub> + a<sub>12</sub>x<sub>2</sub> &le; b<sub>1</sub></em>, <em>a<sub>21</sub>x<sub>1</sub> + a<sub>22</sub>x<sub>2</sub> &le; b<sub>2</sub></em>, dan <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel 2 &times; 2 dahulu, lalu salin tiap baris ke rumus dan verifikasi dengan titik uji sederhana (10, 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengerajin membuat meja (laba Rp150.000, kayu 4 m, tukang 3 jam) dan kursi (laba Rp90.000, kayu 2 m, tukang 2 jam) dengan stok 80 m kayu dan 60 jam kerja. Latihan: tulis formulasi lengkapnya dan uji kelayakan (10, 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian titik optimum meja dan kursi dilakukan pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2, Bab 3, Bab 4, dan Bab 7 sekaligus.</p>
  </details>

  <details>
  <summary><h3>B. Soal tiga produk dengan batas pasar berbeda</h3></summary>
  <p><strong>Catatan:</strong> Latihan menengah menambahkan peubah ketiga serta batas permintaan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun model maksimisasi tiga peubah dengan kendala kapasitas dan pasar terpisah (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan kendala mesin dari batas serapan pasar tiap produk</li>
    <li>Penanganan produk yang tidak memakai salah satu mesin (<em>a<sub>ij</sub> = 0</em>)</li>
    <li>Penulisan blok domain tiga peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan peubah ketiga menambah satu kolom matriks tanpa mengubah struktur linear <em>&sum; a<sub>ij</sub>x<sub>j</sub> &le; b<sub>i</sub></em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar tiga peubah, tulis kendala kapasitas gabungan terlebih dahulu, lalu tambahkan baris <em>x<sub>j</sub> &le; d<sub>j</sub></em> di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: usaha tas membuat ransel, selempang, dan dompet memakai kulit dan mesin jahit dengan plafon penjualan 40, 50, dan 80 unit. Latihan: rumuskan model lengkapnya beserta titik uji kelayakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Model tiga peubah diselesaikan memakai metode Simpleks pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian menyusun kolom berindeks nol.</p>
  </details>

  <details>
  <summary><h3>C. Soal maksimisasi dengan kendala perbandingan bauran</h3></summary>
  <p><strong>Catatan:</strong> Latihan menggabungkan batas kapasitas fisik dan syarat proporsi produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan kendala proporsi atau rasio yang sudah dilinearisasi ke model maksimisasi (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Linearisasi syarat &lsquo;minimal 40% dari total produksi&rsquo;</li>
    <li>Pencegahan salah letak koefisien antar dua peubah</li>
    <li>Uji dua titik contoh terhadap rasio asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat proporsi <em>x<sub>1</sub> &ge; 0,4(x<sub>1</sub> + x<sub>2</sub>)</em> disederhanakan menjadi <em>0,6x<sub>1</sub> &minus; 0,4x<sub>2</sub> &ge; 0</em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kendala sumber daya terlebih dulu, tulis pertidaksamaan proporsi dalam bentuk pecahan sementara, lalu kali silang menjadi linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produksi meja minimal 40% dari total meja dan kursi pada Subbab A memberi <em>0,6x<sub>1</sub> &minus; 0,4x<sub>2</sub> &ge; 0</em>. Latihan: uji apakah rencana (10, 20) memenuhi syarat tersebut (jelaskan alasannya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala persentase berbasis nilai rupiah bila tidak diminta.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan Bab 6 dalam konteks maksimisasi.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan kunci dan audit mandiri latihan</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi koefisien, satuan, tanda, dan titik uji seluruh soal Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi hasil formulasi sendiri terhadap daftar periksa lima butir Bab 11 (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan definisi peubah dan angka <em>c<sub>j</sub></em></li>
    <li>Verifikasi semua arah tanda pertidaksamaan</li>
    <li>Uji balik nilai <em>Z</em> dari perhitungan manual cerita</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kunci jawaban yang sah mencantumkan satuan tiap baris dan minimal satu titik uji yang memenuhi semua kendala (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai baris yang berbeda dari kunci jawaban lalu identifikasi apakah hanya berbeda skala positif (sah) atau berbeda arah tanda (salah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Subbab A, (10, 15) memakai kayu 4(10)+2(15) = 70 &le; 80 m dan kerja 3(10)+2(15) = 60 &le; 60 jam, laba Rp2.850.000. Latihan: audit jawabanmu di Subbab B dengan cara sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan urutan penulisan baris kendala tidak memengaruhi keabsahan model.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur sebelum berpindah ke latihan minimisasi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jawaban salah hanya karena memakai skala ribu rupiah dibanding rupiah penuh.</p>
  </details>

  <details>
  <summary><h3>E. Refleksi pola soal maksimisasi untuk catatan cepat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga ciri utama masalah maksimisasi yang siap dipakai ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun templat pribadi formulasi maksimisasi dalam satu halaman ringkas (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri kata kunci maksimisasi</li>
    <li>Susunan baku urutan baris kendala</li>
    <li>Langkah pencegahan kesalahan klasik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Templat terstruktur mempercepat perumusan masalah bisnis baru sekaligus meminimalkan risiko kelalaian baris domain (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat struktur empat blok: Peubah &rarr; Maks <em>Z</em> &rarr; Kendala Kapasitas/Pasar/Proporsi &rarr; Domain <em>&ge; 0</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: blok kapasitas selalu memakai <em>&le;</em>, sedangkan blok proporsi selalu memiliki ruas kanan 0. Latihan: tambahkan satu contoh bidang lain dari pengalaman sendiri ke templat tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kode solver digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka latihan minimisasi di Bab 14.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan formulasi minimisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang untuk memantapkan penyusunan model minimisasi biaya, waktu, dan pemakaian bahan baku (Winston, 2004).</p>

  <details>
  <summary><h3>A. Soal diet dua bahan dengan dua target gizi</h3></summary>
  <p><strong>Catatan:</strong> Latihan inti menyusun model minimisasi biaya memenuhi target minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan model minimisasi dua peubah dua kendala <em>&ge;</em> lengkap dengan uji titik layak (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi massa tiap bahan baku (kg/hari)</li>
    <li>Fungsi tujuan minimisasi biaya total</li>
    <li>Dua pertidaksamaan kebutuhan gizi minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model minimisasi dasar: <em>Min Z = c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub></em> dengan <em>a<sub>11</sub>x<sub>1</sub> + a<sub>12</sub>x<sub>2</sub> &ge; b<sub>1</sub></em>, <em>a<sub>21</sub>x<sub>1</sub> + a<sub>22</sub>x<sub>2</sub> &ge; b<sub>2</sub></em>, dan <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan seluruh satuan gizi menjadi konsisten per kg bahan, tulis fungsi biaya, lalu periksa bahwa titik nol tidak memenuhi syarat gizi positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahan A (Rp6.000/kg, vit 2 unit, mineral 1 unit) dan bahan B (Rp9.000/kg, vit 1 unit, mineral 3 unit) untuk minimal 10 unit vit dan 15 unit mineral. Latihan: tulis formulasi lengkapnya dan uji titik (3, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai biaya optimum pasti dicari lewat metode grafis pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan Bab 9 pada masalah dasar baru.</p>
  </details>

  <details>
  <summary><h3>B. Soal campuran tiga bahan dengan batas atas dan bawah</h3></summary>
  <p><strong>Catatan:</strong> Latihan menengah menggabungkan kendala <em>&ge;</em>, <em>&le;</em>, dan ukuran batch <em>=</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun model minimisasi campuran dengan batas mutu ganda dan total tetap (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan total batch <em>x<sub>1</sub> + x<sub>2</sub> + x<sub>3</sub> = T</em></li>
    <li>Kendala mutu minimum dan batas kontaminasi maksimum</li>
    <li>Penyederhanaan kadar persen karena <em>T</em> diketahui</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan total batch tetap <em>&sum; x<sub>j</sub> = T</em>, syarat kadar minimum <em>L</em> ditulis linear sebagai <em>&sum; k<sub>j</sub>x<sub>j</sub> &ge; LT</em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan total berat terlebih dahulu, baru tambahkan syarat kadar minimum dan maksimum tiap unsur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meramu tepat 100 kg pupuk dari tiga bahan (N, P, K) dengan kadar N minimal 15% menjadi <em>x<sub>1</sub> + x<sub>2</sub> + x<sub>3</sub> = 100</em> dan baris N <em>&ge; 15</em> kg. Latihan: susun satu baris batas maksimum kadar air 10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus pencampuran bahan berreaksi eksotermik berada di luar lingkup linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 6 Subbab D ke latihan terpadu.</p>
  </details>

  <details>
  <summary><h3>C. Soal penugasan jam kerja berbiaya minimum</h3></summary>
  <p><strong>Catatan:</strong> Latihan minimisasi upah untuk memenuhi kebutuhan jam layanan minimal per shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan jadwal sederhana jumlah pekerja paruh waktu dan penuh waktu (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah banyak pekerja reguler dan paruh waktu</li>
    <li>Kendala kebutuhan layanan minimal di tiap jendela waktu</li>
    <li>Biaya total upah harian yang diminimalkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah penjadwalan tenaga kerja memenuhi <em>&sum; a<sub>ij</sub>x<sub>j</sub> &ge; r<sub>i</sub></em> untuk tiap slot waktu <em>i</em> dengan meminimalkan total upah (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel silang (baris = shift/slot waktu, kolom = jenis pekerja), isi angka 1 jika pekerja hadir pada slot itu dan 0 jika tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusat layanan perlu minimal 6 staf pagi dan 8 staf siang dari pekerja penuh (pagi+siang, Rp160.000) dan paruh waktu (siang saja, Rp90.000). Latihan: tulis formulasi lengkapnya dan uji rencana (6, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembulatan menjadi bilangan bulat berada di cabang Integer Programming.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan minimisasi di luar domain pakan ternak.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan pengecekan biaya pada titik layak</h3></summary>
  <p><strong>Catatan:</strong> Menguji kewajaran hasil latihan minimisasi memakai dua rencana pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keakuratan formulasi Bab 14 serta melacak surplus kendala (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kelayakan dua rencana contoh per soal</li>
    <li>Perhitungan selisih surplus tiap target minimum</li>
    <li>Audit arah tanda dan satuan biaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model minimisasi biaya, membandingkan dua titik layak membantu membangun intuisi bahwa menaikkan bahan berlebih tanpa perlu selalu menaikkan biaya (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi kedua titik contoh ke seluruh kendala, tandai baris mana yang berlebih, lalu bandingkan total biayanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Subbab A, (3, 4) memberi vit = 10 (&ge; 10), mineral = 15 (&ge; 15), biaya Rp54.000. Latihan: bandingkan dengan (5, 4) dan hitung surplus serta kenaikan biayanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bukti dualitas atau harga bayangan (milik Buku 18 dan Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian latihan dasar sebelum soal cerita pabrik roti Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan titik uji berbiaya paling murah yang dicoba otomatis optimum mutlak tanpa analisis grafis/simpleks.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbedaan pola maksimisasi dan minimisasi</h3></summary>
  <p><strong>Catatan:</strong> Tabel perbandingan langsung antara latihan Bab 13 dan Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ciri khas struktur kendala, titik nol, dan potensi masalah tak terbatas pada kedua tipe model (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan arah tujuan, tanda kendala dominan, dan peran (0, 0)</li>
    <li>Mengapa model minimisasi wajib memiliki kendala <em>&ge;</em> atau <em>=</em></li>
    <li>Pola pengecekan kesalahan cepat masing-masing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model minimisasi tanpa kendala batas bawah <em>&ge;</em> atau <em>=</em> untuk <em>c<sub>j</sub> &gt; 0</em> akan langsung berhenti pada solusi sepele <em>x = 0</em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang setiap model minimisasi buatanmu: pastikan ada minimal satu kendala yang mencegah jawaban nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pabrik roti (maksimisasi), (0, 0) layak; pada pakan ternak (minimisasi), (0, 0) tidak layak karena melanggar target protein. Latihan: susun satu tabel pembanding empat baris untuk kedua tipe model.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus degenerasi dan dualitas penuh dibahas di Buku 17 dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka soal cerita penuh pabrik roti pada Bab 15.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita pabrik roti</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara utuh satu studi kasus produksi harian pabrik roti dari narasi bisnis mentah hingga formulasi final terverifikasi (Hillier &amp; Lieberman, 2001).</p>

  <details>
  <summary><h3>A. Membaca narasi dan menyaring data relevan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kapasitas bahan, waktu oven, laba bersih, dan informasi pengalih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengekstrak tabel parameter lengkap dari soal cerita pabrik roti (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilahan tepung (40 kg), waktu oven (150 menit), dan batas penjualan</li>
    <li>Pengabaian biaya sewa tetap serta jumlah karyawan tetap</li>
    <li>Pencatatan margin bersih roti (Rp8.000) dan kue (Rp12.000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstraksi data operasional memetakan seluruh informasi relevan ke matriks (baris = sumber daya, kolom = produk, kanan = kapasitas) (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coret kalimat pengalih, garis bawahi seluruh batas numerik dan satuan, lalu salin ke satu tabel kecil dua kolom produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: roti <em>x<sub>1</sub></em> butuh 0,5 kg tepung &amp; 2 menit oven; kue <em>x<sub>2</sub></em> butuh 0,8 kg tepung &amp; 3 menit oven. Latihan: tambahkan satu bahan mentega (stok 10 kg; 0,1 kg/roti; 0,25 kg/kue) ke tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup variasi resep bertahap atau adonan setengah jadi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan saring narasi Bab 2 Subbab E secara penuh.</p>
  </details>

  <details>
  <summary><h3>B. Merumuskan tujuan, kendala, dan syarat domain</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tabel data pabrik roti menjadi model program linear standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis lengkap fungsi tujuan, kendala kapasitas, kendala permintaan, dan ketaknegatifan (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan: <em>Maks Z = 8.000x<sub>1</sub> + 12.000x<sub>2</sub></em></li>
    <li>Kendala tepung: <em>0,5x<sub>1</sub> + 0,8x<sub>2</sub> &le; 40</em></li>
    <li>Kendala oven: <em>2x<sub>1</sub> + 3x<sub>2</sub> &le; 150</em> dan domain <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model utuh pabrik roti dapat disederhanakan menjadi skala ribu rupiah <em>Z&prime; = 8x<sub>1</sub> + 12x<sub>2</sub></em> tanpa menggeser himpunan titik optimum (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan empat blok baku berurutan (Peubah, Tujuan, Kendala berlabel, Domain) dan pastikan semua satuan sepadan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tambahan batas pasar kue maksimal 40 buah ditambahkan, tulis <em>x<sub>2</sub> &le; 40</em> di bawah kendala oven. Latihan: periksa apakah kendala tepung terpotong habis oleh batas oven di kuadran pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencari titik maksimum pasti menggunakan garis selidik dilakukan pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 3, Bab 4, Bab 5, dan Bab 7 dalam satu kasus nyata.</p>
  </details>

  <details>
  <summary><h3>C. Menguji lima rencana produksi pabrik roti</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rencana layak dan tak layak untuk memahami mana kendala yang paling mengikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kelayakan dan total laba lima kombinasi (<em>x<sub>1</sub>, x<sub>2</sub></em>) secara numerik (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi titik melanggar batas oven meski tepung cukup</li>
    <li>Pengamatan nilai <em>Z</em> seragam sepanjang garis batas oven</li>
    <li>Pencatatan sisa tepung (<em>slack</em>) pada tiap rencana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik (<em>x<sub>1</sub>, x<sub>2</sub></em>) layak bila memenuhi seluruh batas bahan dan waktu serentak; laba <em>Z = 8.000x<sub>1</sub> + 12.000x<sub>2</sub></em> (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pemakaian tepung, pemakaian oven, status layak/gagal, dan nilai <em>Z</em> dalam satu tabel lima baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (80, 0) gagal (oven 160 &gt; 150); (40, 25) gagal (oven 155 &gt; 150); sedangkan (0, 50), (30, 30), dan (60, 10) semuanya layak dengan laba sama <em>Rp600.000</em>. Latihan: jelaskan mengapa ketiga rencana layak itu memberi laba persis sama (perhatikan rasio 8/12 = 2/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Fenomena banyak penyelesaian optimum ini dibahas secara geometris penuh pada Buku 16 Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan emas menuju pemahaman kasus khusus di Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa kendala tepung lalu menyatakan (80, 0) layak tanpa mengecek batas waktu oven.</p>
  </details>

  <details>
  <summary><h3>D. Audit dimensi, kelengkapan, dan variasi skenario</h3></summary>
  <p><strong>Catatan:</strong> Pengecekan ulang terhadap kasus perubahan jam oven atau kenaikan harga bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketahanan model pabrik roti terhadap satu skenario perubahan syarat (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek satuan kg, menit, dan rupiah pada setiap baris</li>
    <li>Dampak penambahan 1 jam (60 menit) kapasitas oven</li>
    <li>Dampak syarat proporsi minimal 20 roti tawar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kapasitas oven ditambah 60 menit, ruas kanan kendala oven berubah dari 150 menjadi 210 menit tanpa mengubah koefisien teknis kiri (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin model awal, ubah hanya satu angka atau tambah satu kendala baru sesuai skenario, lalu evaluasi ulang rencana (30, 30).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambah syarat minimal 20 roti menulis <em>x<sub>1</sub> &ge; 20</em> sehingga rencana (0, 50) tidak lagi layak, namun (30, 30) tetap layak. Latihan: rumuskan model jika harga jual kue naik Rp2.000/buah.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis rentang harga bayangan formal berada pada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kepekaan adaptasi model saat data bisnis berubah.</p>
  </details>

  <details>
  <summary><h3>E. Menulis ringkasan manajerial hasil formulasi</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan kerangka keputusan dan asumsi pabrik roti dalam bahasa lugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun satu paragraf laporan untuk pemilik usaha yang menjelaskan cakupan dan keterbatasan model (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan tujuan, batas utama (oven), dan satu contoh rencana layak</li>
    <li>Pencatatan asumsi linearitas dan tidak ada produk cacat</li>
    <li>Saran langkah berikutnya: penyelesaian grafis/solver</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan formulasi yang bernilai bisnis menegaskan kendala mana yang paling membatasi sekaligus asumsi operasional yang harus dipantau pemilik (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tiga kalimat: sasaran &amp; variabel, temuan kendala paling ketat (oven 150 menit), dan rencana tindak lanjut penyelesaian optimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: &lsquo;Dengan oven sebagai batas utama 150 menit/hari, rencana 30 roti dan 30 kue menghasilkan laba Rp600.000 dengan sisa tepung 1 kg.&rsquo; Latihan: tulis catatan asumsi risiko bila oven sering terlambat panas 15 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis arus kas atau pemasaran ritel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan membuka analisis batas sumber daya di Bab 16.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan cepat dua skenario oven</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi tabel perubahan laba bila kapasitas oven diperbesar 30 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelayakan dan laba rencana baru saat oven ditambah dari 150 menjadi 180 menit (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rencana (40, 25) yang semula gagal oven 155 menit kini menjadi layak</li>
    <li>Pengecekan bahwa tepung 40 kg tetap menjadi batas aktif baru</li>
    <li>Perhitungan kenaikan laba Rp20.000 dibanding rencana (30, 30)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas baru oven <em>2x<sub>1</sub> + 3x<sub>2</sub> &le; 180</em> memberi ruang lebih luas namun tetap dibatasi tepung <em>0,5x<sub>1</sub> + 0,8x<sub>2</sub> &le; 40</em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan koordinat rencana ke kedua pertidaksamaan baru, cek mana yang bersisa nol, dan hitung selisih laba terhadap Rp600.000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (40, 25), oven = 155 &le; 180 menit (sisa 25), tepung = 40 &le; 40 kg (penuh), laba Rp620.000. Latihan: uji kelayakan (50, 18) pada skenario oven 180 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis biaya investasi pembelian oven baru.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi simulasi skenario pabrik roti sebelum beralih ke Bab 16.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir batas sumber daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih kepekaan membaca kelonggaran, keketatan, dan efek penambahan kapasitas sebelum beralih ke analisis sensitivitas formal di buku lanjutan (Vanderbei, 2001).</p>

  <details>
  <summary><h3>A. Membedakan kendala mengikat dan kendala longgar</h3></summary>
  <p><strong>Catatan:</strong> Arti fisis sisa kapasitas nol dibanding kapasitas tersisa positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kendala aktif (<em>binding</em>) dan tidak aktif (<em>non-binding</em>) pada rencana uji (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sisa kapasitas (<em>slack</em>) = <em>b<sub>i</sub> &minus; &sum; a<sub>ij</sub>x<sub>j</sub></em></li>
    <li>Kendala mengikat bila sisa bernilai tepat nol</li>
    <li>Mengapa menaikkan sumber daya longgar tidak menambah laba</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kendala <em>&le;</em>, nilai <em>slack s<sub>i</sub> = 0</em> menandakan kapasitas terpakai penuh (kendala mengikat), sedangkan <em>s<sub>i</sub> &gt; 0</em> berarti tersisa kapasitas menganggur (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi titik rencana ke setiap baris kendala, hitung selisih kanan minus kiri, lalu tandai mana yang 0 (mengikat) dan mana yang positif (longgar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rencana pabrik roti (30, 30), oven 150/150 menit (<em>slack = 0</em>, mengikat) dan tepung 39/40 kg (<em>slack = 1</em> kg, longgar). Latihan: tentukan status mengikat/longgar untuk (40, 20) pada bengkel Bab 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Harga bayangan tepat per unit tambahan dibahas pada Buku 18 dan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam interpretasi praktis dari Bab 15 Subbab C.</p>
  </details>

  <details>
  <summary><h3>B. Menaksir nilai tambah jika kapasitas dinaikkan</h3></summary>
  <p><strong>Catatan:</strong> Perkiraan intuitif sumber daya mana yang paling layak diprioritaskan untuk ditambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai urutan prioritas penambahan kapasitas berdasarkan status kendala dan efisiensi penggunaan (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas diberikan hanya pada kendala mengikat</li>
    <li>Perbandingan laba per jam atau per kg sumber daya tiap produk</li>
    <li>Peringatan batas sebelum kendala lain gantian mengikat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rencana tunggal dengan kendala <em>a<sub>i1</sub>x<sub>1</sub> + a<sub>i2</sub>x<sub>2</sub> &le; b<sub>i</sub></em>, rasio <em>c<sub>j</sub>/a<sub>ij</sub></em> memberi gambaran efisiensi produk <em>j</em> memakai sumber daya <em>i</em> (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio margin per unit sumber daya yang mengikat untuk masing-masing produk, lalu taksir berapa unit ekstra bisa dihasilkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada oven pabrik roti, roti memberi 8.000/2 = Rp4.000/menit dan kue 12.000/3 = Rp4.000/menit; taksiran lokal kasar dari rasio Rp4.000/menit untuk tambahan 30 menit oven memang Rp120.000 bila tepung diabaikan, tetapi karena kendala tepung <em>0,5x<sub>1</sub> + 0,8x<sub>2</sub> &le; 40</em> segera aktif, kenaikan laba maksimum nyata hanya Rp40.000 (dari Rp600.000 menjadi Rp640.000 di titik (80, 0)). Latihan: hitung rasio efisiensi jam bubut dan frais pada bengkel Bab 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perhitungan <em>allowable increase</em> sensitivitas simpleks.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi wawasan bisnis langsung di atas angka formulasi.</p>
  </details>

  <details>
  <summary><h3>C. Menilai dampak penyusutan atau gangguan kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Analisis risiko bila stok bahan berkurang atau mesin rusak sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah rencana produksi aktif tetap layak saat ruas kanan <em>b<sub>i</sub></em> turun (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan kapasitas pada kendala mengikat langsung memaksa revisi rencana</li>
    <li>Kendala longgar aman selama penurunan &le; <em>slack</em></li>
    <li>Penentuan ambang batas gangguan aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana uji tetap layak terhadap penurunan kapasitas <em>&Delta;b<sub>i</sub> &gt; 0</em> selama <em>&Delta;b<sub>i</sub> &le; s<sub>i</sub></em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai penurunan hipotetis (misal listrik padam 15 menit) dengan tabel <em>slack</em> setiap baris kendala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rencana (30, 30), kekurangan pasokan tepung sebesar 0,5 kg masih aman (<em>0,5 &le; 1</em>), namun kekurangan 3 kg membuat rencana tidak layak. Latihan: tentukan penurunan maksimum aman jam mesin bila <em>slack</em> = 12 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi cadangan stok pengaman stokastik berada di rumpun Inventori.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kesadaran risiko operasional pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiayai pengadaan tambahan untuk sumber daya yang sebenarnya sudah longgar dan memiliki <em>slack</em> besar.</p>
  </details>

  <details>
  <summary><h3>D. Menangani perubahan efisiensi koefisien teknis <em>a<sub>ij</sub></em></h3></summary>
  <p><strong>Catatan:</strong> Dampak perbaikan mesin atau pemborosan bahan terhadap ruang gerak kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan bagaimana turunnya koefisien pemakaian bahan memperbesar kapasitas efektif (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan <em>a<sub>ij</sub></em> memutar kemiringan garis kendala</li>
    <li>Contoh: penghematan tepung per roti dari 0,5 kg menjadi 0,4 kg</li>
    <li>Uji ulang kelayakan rencana yang sebelumnya tipis gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan koefisien teknis <em>a<sub>ij</sub></em> pada kendala <em>&le;</em> memperluas himpunan titik layak karena setiap unit mengonsumsi lebih sedikit sumber daya (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti satu koefisien <em>a<sub>ij</sub></em> dengan nilai baru hasil perbaikan proses, lalu periksa kembali status layak rencana lama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila perbaikan oven memotong waktu panggang kue dari 3 menit menjadi 2,5 menit, rencana (40, 25) yang semula butuh 155 menit kini hanya 142,5 &le; 150 menit (menjadi layak). Latihan: uji dampak penghematan 0,2 jam bubut pada bengkel Bab 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas formal koefisien matriks <em>A</em> berada di OR lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian batas ruas kanan dengan batas koefisien kiri.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun catatan rekomendasi prioritas sumber daya</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan satu paragraf berisi urutan tindakan peningkatan kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan memo prioritas perbaikan sumber daya berbasis angka <em>slack</em> dan rasio efisiensi (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar kendala mengikat beserta rasio efisiensi tertinggi</li>
    <li>Identifikasi sumber daya berlebih yang tidak mendesak ditambah</li>
    <li>Batasan asumsi yang perlu diverifikasi sebelum investasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi kapasitas yang kuat mencantumkan besaran <em>slack</em> saat ini, estimasi manfaat tambahan, dan titik batas baru ketika kendala kedua mulai aktif (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan sumber daya dari <em>slack</em> terkecil (0) ke terbesar, lalu tuliskan satu kalimat alasan bisnis untuk dua prioritas teratas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di pabrik roti, prioritaskan perluasan jam oven terlebih dahulu ketimbang membeli tambahan tepung karena tepung masih tersisa 1 kg. Latihan: tulis rekomendasi serupa untuk kasus tiga mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis pengembalian investasi (NPV/IRR) berada di Matematika Keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka sintesis penuh tujuan serta kendala di Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan tujuan dan kendala</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh komponen formulasi menjadi alur kerja lengkap end-to-end sebelum memasuki kajian kasus penutup bengkel di Bab 18 (Taha, 2007).</p>

  <details>
  <summary><h3>A. Alur kerja enam langkah dari narasi ke model</h3></summary>
  <p><strong>Catatan:</strong> Protokol baku menyusun model program linear secara konsisten tanpa melompati tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan enam langkah sistematis dari pembacaan cerita hingga audit titik uji (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1–3: pahami masalah, definisikan peubah, susun tujuan</li>
    <li>Langkah 4–5: tulis seluruh kendala dan blok domain</li>
    <li>Langkah 6: uji satuan dan substitusi satu titik layak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan standar formulasi LP memastikan setiap koefisien di fungsi tujuan dan kendala diturunkan langsung dari definisi peubah yang sudah terkunci (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar enam nomor pada setiap soal cerita panjang agar tidak ada kendala penting yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada proyek katering, langkah 1–2 mengunci <em>x<sub>1</sub>, x<sub>2</sub></em> sebagai jumlah paket; langkah 3 mengunci laba bersih; langkah 4–5 menulis stok dan kontrak; langkah 6 menguji titik (20, 20). Latihan: terapkan enam langkah pada kasus pengemasan teh.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasuki langkah gambar grafik atau iterasi simpleks.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh keterampilan Bab 1 sampai Bab 16 dalam satu prosedur.</p>
  </details>

  <details>
  <summary><h3>B. Menyatukan kendala campuran <em>&le;</em>, <em>&ge;</em>, dan <em>=</em></h3></summary>
  <p><strong>Catatan:</strong> Mengelola model realistis yang memuat tiga jenis operator sekaligus dalam satu formulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengombinasikan kapasitas atas, kontrak minimum, dan keseimbangan eksak secara rapi (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan baris kendala berdasarkan kategori (kapasitas, pasar, proporsi)</li>
    <li>Penomoran K1, K2, &hellip; untuk keterlacakan</li>
    <li>Verifikasi bahwa setiap baris bertanda sesuai makna kalimat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model campuran menuliskan blok <em>&le;</em>, <em>&ge;</em>, dan <em>=</em> secara berurutan tanpa mengubah arah tanda sebelum masuk tahap bentuk standar simpleks (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan semua kendala sumber daya bersama, diikuti kendala pasar/kontrak, kemudian kendala komposisi/persentase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K1: <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em> (bubut); K2: <em>x<sub>1</sub> &ge; 15</em> (kontrak); K3: <em>x<sub>1</sub> + x<sub>2</sub> = 60</em> (total target). Latihan: uji apakah rencana (40, 20) memenuhi ketiga kendala tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Penambahan peubah slack, surplus, dan buatan dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penataan bersih bagi kajian kasus Bab 18.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun tabel matriks koefisien ringkas</h3></summary>
  <p><strong>Catatan:</strong> Transformasi model baris aljabar menjadi bentuk tabel/matriks terstruktur siap input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi formulasi program linear ke tabel matriks <em>A</em>, vektor <em>b</em>, dan vektor <em>c</em> (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris koefisien tujuan <em>c = (c<sub>1</sub>, c<sub>2</sub>, &hellip;, c<sub>n</sub>)</em></li>
    <li>Matriks teknis <em>A</em> lengkap dengan entri nol</li>
    <li>Kolom operator dan ruas kanan <em>b</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi matriks standar menulis <em>Maks/Min c<sup>T</sup>x</em> dengan kendala <em>Ax (&le;/&ge;/=) b</em> dan <em>x &ge; 0</em> (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sejajarkan tiap kolom berdasarkan peubahnya; isi 0 pada kolom yang tidak muncul di suatu baris agar mudah disalin ke spreadsheet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model bengkel Bab 8 menghasilkan <em>c = [50, 40]</em> (ribu rupiah), baris matriks <em>[2, 1] &le; 100</em> dan <em>[1, 2] &le; 80</em>. Latihan: susun tabel matriks untuk tiga peubah dan empat kendala dari Bab 13 Subbab B.</p>
  <h4>Batas Cakupan</h4>
  <p>Aljabar matriks invers basis dibahas dalam Simpleks Revisi di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani penulisan manual ke input perangkat lunak optimasi.</p>
  </details>

  <details>
  <summary><h3>D. Uji silang terbalik: membaca model menjadi cerita</h3></summary>
  <p><strong>Catatan:</strong> Latihan balik mengubah rumus LP menjadi narasi operasional bahasa Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada ketidaksinkronan makna dengan menerjemahkan balik setiap baris ke kalimat (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terjemahan peubah beserta periode dan satuan</li>
    <li>Terjemahan arah optimasi dan arti tiap koefisien</li>
    <li>Pencocokan hasil terjemahan balik dengan soal asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji terjemahan balik adalah verifikasi paling peka terhadap kesalahan tanda, satuan, maupun tertukarnya koefisien antar kolom (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup soal asli, baca formulasi finalmu lalu tulis ulang satu paragraf ceritanya, kemudian bandingkan kedua teks tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em> dibaca &lsquo;tiap unit A memakai 2 jam dan tiap unit B memakai 1 jam dengan batas 100 jam&rsquo;. Latihan: terjemahkan balik model pakan Bab 9 Subbab A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian sensitivitas parameter.</p>
  <h4>Keterkaitan</h4>
  <p>Menegakkan standar kejelasan komunikasi model Bab 15 Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis model simbolis tanpa pernah memeriksa kembali apakah terjemahan baliknya cocok dengan kalimat soal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan paket lengkap siap audit</h3></summary>
  <p><strong>Catatan:</strong> Satu latihan komprehensif menyusun formulasi dari nol beserta tabel matriks dan uji titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan satu formulasi lengkap berstandar produksi secara mandiri dalam satu halaman (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan empat blok baku plus matriks koefisien</li>
    <li>Sertakan satu titik uji layak dan satu titik uji melanggar</li>
    <li>Satu kalimat interpretasi batas utama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Paket formulasi final memuat definisi operasional, tujuan, kendala berlabel, domain, matriks ringkas, dan bukti titik uji (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format satu halaman penuh: kiri untuk model aljabar, kanan untuk tabel matriks, satuan, dan hasil titik uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model percetakan <em>x<sub>1</sub> + 2x<sub>2</sub> &le; 120</em> (kertas) dan <em>3x<sub>1</sub> + x<sub>2</sub> &le; 150</em> (cetak), titik (30, 40) lolos kedua kendala (110 &le; 120; 130 &le; 150), sedangkan (50, 40) melanggar kertas (130 &gt; 120). Latihan: lengkapi paket satu halaman untuk model percetakan brosur dan poster.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum meminta pencarian titik pojok optimum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan membuka kajian kasus penutup bengkel di Bab 18.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus alokasi jam kerja bengkel</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh kaidah formulasi, uji satuan, linearisasi, analisis kelonggaran, dan dokumentasi profesional pada kasus alokasi jam kerja bengkel pemesinan (Hillier &amp; Lieberman, 2001).</p>

  <details>
  <summary><h3>A. Membaca data operasional dan memetakan proses</h3></summary>
  <p><strong>Catatan:</strong> Ekstraksi jadwal mesin bubut, frais, tenaga kerja, dan pesanan komponen A serta B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel data bersih dari profil operasional bengkel pemesinan (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen A (margin Rp50.000, bubut 2 jam, frais 1 jam) dan B (margin Rp40.000, bubut 1 jam, frais 2 jam)</li>
    <li>Kapasitas efektif mingguan: 100 jam bubut dan 80 jam frais</li>
    <li>Syarat kontrak minimal A dan plafon permintaan B</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan data bengkel mengikat seluruh satuan ke per minggu (jam/minggu, unit/minggu, rupiah/minggu) agar tidak terjadi selisih skala (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan data jam operasi bersih dari waktu perawatan berkala, catat margin kontribusi bersih per unit, dan susun ke tabel 2 &times; 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua mesin bubut masing-masing aktif 50 jam/minggu memberi total 100 jam; frais 80 jam. Latihan: tambahkan data jam finis (tersedia 70 jam; A butuh 0,5 jam, B butuh 1 jam) ke tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya setup pergantian pahat atau penjadwalan urutan antrean kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan ekstraksi data Bab 2 dan kapasitas mesin Bab 4.</p>
  </details>

  <details>
  <summary><h3>B. Menulis formulasi lengkap bengkel pemesinan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tujuan maksimisasi laba dengan seluruh kendala jam kerja, kontrak, dan proporsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghasilkan model program linear lengkap untuk bengkel pemesinan (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah <em>x<sub>1</sub>, x<sub>2</sub></em> sebagai jumlah komponen A dan B per minggu</li>
    <li>Fungsi tujuan <em>Maks Z = 50.000x<sub>1</sub> + 40.000x<sub>2</sub></em> (atau <em>50x<sub>1</sub> + 40x<sub>2</sub></em> ribu rupiah)</li>
    <li>Kendala bubut, frais, kontrak minimum, dan domain <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model inti bengkel: <em>Maks Z = 50x<sub>1</sub> + 40x<sub>2</sub></em> (ribu rupiah) dengan kendala <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em>, <em>x<sub>1</sub> + 2x<sub>2</sub> &le; 80</em>, dan <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em> (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun keempat blok baku secara berurutan lengkap dengan label deskriptif di sisi kanan tiap baris kendala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila terdapat kontrak minimal 10 unit A, tambahkan K3: <em>x<sub>1</sub> &ge; 10</em>. Latihan: tambahkan syarat komposisi bahwa komponen A minimal 40% dari total output mingguan dalam bentuk linear.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencari titik optimum secara grafis dengan garis selidik dilakukan pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi puncak penerapan seluruh bab formulasi (Bab 1 hingga Bab 17).</p>
  </details>

  <details>
  <summary><h3>C. Menguji rencana produksi dan analisis kelonggaran</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi numerik rencana uji (40, 20) serta perbandingan dua alternatif mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kelayakan, nilai laba, dan status kendala mengikat dari tiga rencana bengkel (Winston, 2004).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi rencana (40, 20): bubut 100/100 jam, frais 80/80 jam</li>
    <li>Perbandingan dengan rencana (30, 25) dan (20, 30)</li>
    <li>Identifikasi sisa jam menganggur (<em>slack</em>) tiap mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rencana (40, 20), kedua kendala mesin memiliki <em>slack = 0</em> (serentak mengikat) dengan laba <em>Z = Rp2.800.000</em> per minggu (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel uji berisi kolom (<em>x<sub>1</sub>, x<sub>2</sub></em>), jam bubut, sisa bubut, jam frais, sisa frais, status layak, dan total laba <em>Z</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rencana (30, 25) memakai bubut 85 jam (sisa 15), frais 80 jam (sisa 0), laba Rp2.500.000; lebih rendah dari (40, 20). Latihan: uji kelayakan dan laba rencana (20, 30) serta (45, 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti keoptimalan global melalui sudut poligon layak dibahas di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode uji kelayakan Bab 11 dan analisis <em>slack</em> Bab 16.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun memo rekomendasi kapasitas untuk manajer</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan temuan formulasi bengkel ke saran tindakan mingguan yang ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis rekomendasi terukur mengenai alokasi waktu dan prioritas penambahan mesin (Vanderbei, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penekanan bahwa kedua mesin terpakai penuh pada rencana (40, 20)</li>
    <li>Peringatan asumsi bebas gangguan mesin dan pasokan bahan cukup</li>
    <li>Rekomendasi pencatatan jam kerja aktual per minggu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan menambah jam lembur atau mesin hanya menguntungkan bila diterapkan pada kendala mengikat dan diimbangi ketersediaan permintaan pasar (Vanderbei, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu memo pendek berisi target produksi acuan, mesin kritis, satu risiko gangguan, dan langkah verifikasi lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila hanya satu jenis mesin yang bisa dilemburkan 10 jam, evaluasi dulu apakah mesin pasangannya tidak menghambat kenaikan output. Latihan: tuliskan satu paragraf memo rekomendasi berdasarkan hasil tabel Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan biaya lembur optimal dan harga bayangan penuh dibahas di Buku 18 dan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai tambah nyata pemodelan matematika bagi operasional bengkel.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan menuju Buku 16: penyelesaian grafis</h3></summary>
  <p><strong>Catatan:</strong> Penutupan Buku 15 dan pengenalan visual bagaimana model formulasi segera diselesaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum artefak siap serah Buku 15 dan menjelaskan pertanyaan yang akan dijawab oleh Buku 16 (Hillier &amp; Lieberman, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan model final dua peubah yang siap digambar</li>
    <li>Perbedaan peran pemodel (Buku 15) dan pemecah masalah (Buku 16)</li>
    <li>Pertanyaan jembatan: titik pojok mana yang memaksimalkan <em>Z</em>?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formulasi yang bersih dari Buku 15 menjadi masukan langsung bagi konstruksi daerah layak, titik pojok, dan garis selidik pada Buku 16 (Hillier &amp; Lieberman, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsipkan lembar formulasi final bengkel dan pabrik roti sebagai bahan uji langsung saat mulai menggambar garis kendala di Buku 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model bengkel <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em> dan <em>x<sub>1</sub> + 2x<sub>2</sub> &le; 80</em> langsung menghasilkan titik potong (40, 20) pada grafik kuadran I. Latihan: tuliskan koordinat potong sumbu kedua garis tersebut sebagai persiapan Buku 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kasus khusus daerah kosong dan tak terbatas dimulai pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh 18 bab Buku 15 dan mengantar pembaca menuju Buku 16 (Penyelesaian Grafis dan Kasus Khusus).</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa pra-serah kajian kasus bengkel</h3></summary>
  <p><strong>Catatan:</strong> Prosedur verifikasi akhir sebelum dokumen formulasi bengkel diteruskan ke tahap grafis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh lima elemen audit model terpenuhi tanpa celah pada kasus akhir (Taha, 2007).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kejelasan definisi peubah per minggu beserta satuan</li>
    <li>Kesesuaian tanda seluruh kendala dan domain ketaknegatifan</li>
    <li>Pencantuman bukti substitusi rencana uji (40, 20) dan (30, 25)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumen formulasi siap serah memiliki keterlacakan penuh dari data mentah hingga matriks koefisien dan titik uji (Taha, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang berurutan: satuan &rarr; koefisien margin &rarr; operator tanda &rarr; domain &rarr; uji titik layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rencana (40, 20), bubut = 100/100 jam, frais = 80/80 jam, laba Rp2.800.000. Latihan: lakukan verifikasi lima butir yang sama setelah menambahkan kendala jam finis 70 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tahap evaluasi seluruh titik pojok dilanjutkan langsung pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 15 secara tuntas.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ol>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2001). <em>Introduction to Operations Research</em> (ed. ke-7). McGraw-Hill. <a href="https://abdulkadir.blog.uma.ac.id/wp-content/uploads/sites/621/2020/01/Introduction-to-Operations-Research-Hillier-Lieberman.pdf">PDF</a></li>
<li>Taha, H. A. (2007). <em>Operations Research: An Introduction</em> (ed. ke-8). Pearson Prentice Hall. <a href="https://lalt.fecfau.unicamp.br/projects/wp-content/uploads/2020/livros/Pesquisa%20Operacional/Hamdy_A_Taha_2007_EN_Operations_Research_An_Introduction_8th_Ed.pdf">PDF</a></li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (ed. ke-4). Brooks/Cole (Cengage Learning).</li>
<li>Vanderbei, R. J. (2001). <em>Linear Programming: Foundations and Extensions</em> (ed. ke-2). Kluwer Academic Publishers.</li>
</ol>

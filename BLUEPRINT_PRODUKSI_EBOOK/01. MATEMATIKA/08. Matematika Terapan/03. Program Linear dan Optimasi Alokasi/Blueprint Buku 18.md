<h1>Blueprint Buku 18: Dualitas dan Analisis Sensitivitas</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas teori dualitas dan analisis sensitivitas pasca-optimal untuk program linear, mulai dari penyusunan model dual, teorema dualitas lemah dan kuat, kelonggaran komplementer, harga bayangan (shadow price), selang perubahan koefisien tujuan (c<sub>j</sub>), ruas kanan (b<sub>i</sub>), dan koefisien kendala (a<sub>ij</sub>), pembacaan tabel kepekaan, negosiasi harga, hingga soal cerita pembelian bahan baku dan kajian kasus penambahan jam lembur. Buku ini tidak mengulang iterasi dasar metode Simplex (Buku 17) maupun membahas model transportasi (Buku 19).</p>

<details>
<summary><h2>Bab 1: Gagasan model dual</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan mengapa setiap masalah program linear (primal) selalu memiliki pasangan kembar (dual) yang meninjau masalah optimasi sumber daya dari sudut pandang penilaian nilai wajar sumber daya.</p>

  <details>
  <summary><h3>A. Dua sudut pandang: produsen vs penilai sumber daya</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan masalah primal sebagai sudut pandang manajer produksi dan masalah dual sebagai sudut pandang pembeli atau penilai sumber daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan makna intuitif pasangan primal-dual pada satu masalah alokasi yang sama (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Primal: memaksimalkan laba produksi dari kapasitas sumber daya yang terbatas.</li>
    <li>Dual: meminimalkan total nilai bayar atas seluruh sumber daya yang tersedia.</li>
    <li>Syarat tawar-menawar dual: harga sumber daya minimal sebanding dengan laba setiap produk.</li>
    <li>Pada kondisi seimbang, total nilai seluruh sumber daya tepat sama dengan laba maksimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika primal memaksimalkan Z = c<sup>T</sup>x dengan Ax &le; b, x &ge; 0, maka dual meminimalkan W = b<sup>T</sup>y dengan A<sup>T</sup>y &ge; c, y &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi dulu siapa pengambil keputusan primal (berapa produk dibuat) dan siapa pengambil keputusan dual (berapa nilai tiap unit sumber daya).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bengkel sepatu (Buku 16–17), primal mencari jumlah sepatu (x<sub>1</sub>, x<sub>2</sub>) untuk memaksimalkan laba Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub> dari 100 kulit dan 80 jam jahit. Dual mencari nilai wajar per satuan kulit (y<sub>1</sub>) dan per jam jahit (y<sub>2</sub>) untuk meminimalkan total biaya sewa Min W = 100y<sub>1</sub> + 80y<sub>2</sub>. Latihan: sebutkan arti ekonomi y<sub>1</sub> dan y<sub>2</sub> pada bengkel mebel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemahaman konseptual sebelum masuk aturan formal penyusunan dual di Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung catatan nilai baris Z akhir kolom slack pada Buku 17 Bab 9C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira variabel dual y<sub>i</sub> memiliki satuan yang sama dengan variabel produksi x<sub>j</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa masalah dual penting bagi analisis keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat praktis model dual bagi manajer, termasuk penetapan batas harga beli bahan baku dan efisiensi perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyebutkan minimal tiga kegunaan praktis teori dualitas dalam optimasi (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memberi nilai ekonomis (harga bayangan) pada setiap sumber daya terbatas.</li>
    <li>Menjadi dasar uji kewajaran apakah sebuah proyek atau bahan baku tambahan menguntungkan.</li>
    <li>Bila jumlah kendala jauh lebih banyak daripada variabel, menyelesaikan dual sering lebih ringkas.</li>
    <li>Membuka jalan bagi analisis sensitivitas di Bab 6 sampai Bab 10.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dualitas menghubungkan optimasi kuantitas (x*) di ruang primal dengan optimasi nilai harga internal (y*) di ruang dual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat setiap keputusan bisnis yang tidak cukup dijawab oleh 'berapa unit yang dibuat', melainkan membutuhkan jawaban 'berapa batas harga beli bahan'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pemilik bengkel sepatu ditawari kulit tambahan seharga Rp30.000/satuan, nilai dual optimum y<sub>1</sub>* = 80/3 (&approx;Rp26.667/satuan) langsung memberi sinyal untuk menolak penawaran tersebut! Latihan: sebutkan satu keuntungan komputasi bila primal memiliki 2 variabel dan 10 kendala.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode dual Simplex formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan motivasi bagi seluruh Bab 4 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dualitas hanya merupakan latihan manipulasi aljabar tanpa makna bisnis.</p>
  </details>

  <details>
  <summary><h3>C. Menjelaskan satuan variabel dual dengan tepat</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pemeriksaan dimensi satuan agar nilai y<sub>i</sub> tidak salah ditafsirkan sebagai rupiah total atau unit produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan satuan setiap variabel dual dari satuan fungsi tujuan dan kendala primal (Winston, 2004, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan fungsi tujuan primal Z: misalnya ribu rupiah per minggu.</li>
    <li>Satuan ruas kanan kendala i (b<sub>i</sub>): misalnya jam kerja per minggu.</li>
    <li>Satuan variabel dual y<sub>i</sub> selalu sama dengan (satuan Z) / (satuan b<sub>i</sub>).</li>
    <li>Hasil kali b<sub>i</sub> &middot; y<sub>i</sub> kembali berdimensi sama dengan Z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi [y<sub>i</sub>] = [Z] / [b<sub>i</sub>] untuk setiap kendala i = 1, ..., m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan b<sub>i</sub> dan satuan Z berdampingan lalu bagi keduanya untuk memastikan satuan y<sub>i</sub> benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (Buku 17 Bab 18), Z bersatuan ribu rupiah dan b<sub>2</sub> (tukang) bersatuan jam. Maka satuan y<sub>2</sub> adalah ribu rupiah per jam. Karena y<sub>2</sub>* = 350/3, artinya nilai marginal jam tukang sekitar Rp116.667 per jam. Latihan: tentukan satuan y<sub>1</sub> (kulit) dan y<sub>2</sub> (jam jahit) pada model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh program linear satu tujuan.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan satuan pada harga bayangan Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis harga bayangan jam tukang sebagai 'Rp116.667' tanpa kata 'per jam'.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan jumlah variabel dan kendala antara primal dan dual</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan sifat simetri ukuran matriks antara masalah primal dan pasangan dualnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memprediksi banyaknya variabel dan kendala dual langsung dari dimensi primal (Vanderbei, 2001, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kendala struktural primal menghasilkan tepat satu variabel dual.</li>
    <li>Setiap variabel keputusan primal menghasilkan tepat satu kendala struktural dual.</li>
    <li>Jika primal punya n variabel dan m kendala, dual punya m variabel dan n kendala.</li>
    <li>Dual dari dual selalu kembali ke primal semula.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Primal (n variabel, m kendala) &hArr; Dual (m variabel, n kendala), dengan matriks koefisien dual A<sup>T</sup> berukuran n &times; m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menyusun persamaan dual, tulis ukuran primal (n &times; m) lalu balik menjadi ukuran dual (m &times; n) sebagai cek awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model mebel memiliki 3 produk (n = 3) dan 3 sumber daya (m = 3), sehingga dualnya juga memiliki 3 variabel dan 3 kendala. Model sepatu memiliki n = 2, m = 2 sehingga dualnya 2 variabel dan 2 kendala. Jika suatu primal punya 4 produk dan 2 kendala, dualnya hanya punya 2 variabel dan 4 kendala! Latihan: tentukan ukuran dual dari primal 3 variabel dan 5 kendala.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa ukuran struktur sebelum penyusunan tanda pertidaksamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cek struktural pertama untuk prosedur Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun model dual dengan jumlah variabel sama dengan jumlah variabel primal saat n &ne; m.</p>
  </details>

  <details>
  <summary><h3>E. Gambaran batas cakupan Buku 18 dibanding Buku 17 dan 19</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa Buku 18 fokus pada dualitas dan analisis sensitivitas, bukan pengulangan iterasi Simplex maupun masalah transportasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik memahami posisi Buku 18 di dalam rangkaian Program Linear dan Optimasi Alokasi (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 17 mengajarkan cara menghitung tabel akhir Simplex.</li>
    <li>Buku 18 menafsirkan dualitas, harga bayangan, dan selang perubahan parameter dari tabel akhir tersebut.</li>
    <li>Buku 19 membahas model transportasi khusus dan distribusi.</li>
    <li>Di Buku 18, solusi tabel akhir Buku 17 dipakai kembali sebagai titik berangkat analisis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur Buku 18: Bentuk Dual &rarr; Hubungan Primal-Dual &rarr; Harga Bayangan &rarr; Selang Sensitivitas (c<sub>j</sub>, b<sub>i</sub>, a<sub>ij</sub>) &rarr; Keputusan Manajemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel optimal dari Buku 17 sebagai masukan analisis tanpa mengulang semua iterasi awal dari nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kajian kasus Bab 18 (penambahan jam lembur), kita langsung berangkat dari tabel optimal model mebel Buku 17 (s<sub>1</sub>=30, x<sub>2</sub>=50, x<sub>3</sub>=20, Z=20.000) untuk menentukan batas maksimum lembur tukang. Latihan: sebutkan dua jenis parameter yang selang perubahannya dianalisis di Buku 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan metode transportasi (Buku 19) maupun pemrograman bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan antar buku rumpun Program Linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang perhitungan iterasi penuh dari iterasi 0 ketika seharusnya langsung memakai matriks B<sup>-1</sup> tabel akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Menyusun model dual</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan prosedur sistematis mengubah program linear primal berbentuk simetris maupun campuran menjadi model dual lengkap beserta tanda variabelnya.</p>

  <details>
  <summary><h3>A. Aturan standar primal maksimisasi semua-&le; ke dual minimisasi semua-&ge;</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan empat langkah transformasi langsung untuk bentuk primal simetris paling umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun dual dari primal maksimisasi semua-&le; dengan tepat (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: balik arah tujuan dari Maks Z menjadi Min W.</li>
    <li>Langkah 2: tukar koefisien tujuan c dengan ruas kanan b.</li>
    <li>Langkah 3: transpos matriks koefisien kendala (A menjadi A<sup>T</sup>).</li>
    <li>Langkah 4: ubah seluruh tanda kendala &le; menjadi &ge;, dengan seluruh y<sub>i</sub> &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Primal: Maks Z = c<sup>T</sup>x, Ax &le; b, x &ge; 0 &hArr; Dual: Min W = b<sup>T</sup>y, A<sup>T</sup>y &ge; c, y &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis koefisien primal dalam matriks, baca ke bawah (per kolom) untuk menyusun setiap baris kendala dual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari primal sepatu Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub> dengan 2x<sub>1</sub> + x<sub>2</sub> &le; 100 dan x<sub>1</sub> + 2x<sub>2</sub> &le; 80 (x<sub>1</sub>, x<sub>2</sub> &ge; 0): diperoleh dual Min W = 100y<sub>1</sub> + 80y<sub>2</sub> dengan kendala 2y<sub>1</sub> + y<sub>2</sub> &ge; 60, y<sub>1</sub> + 2y<sub>2</sub> &ge; 40, dan y<sub>1</sub>, y<sub>2</sub> &ge; 0. Latihan: susun dual model Wyndor (Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>; x<sub>1</sub>&le;4, 2x<sub>2</sub>&le;12, 3x<sub>1</sub>+2x<sub>2</sub>&le;18).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk simetris maksimisasi semua-&le;.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi templat utama bagi latihan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mentranspos matriks A sehingga menyusun baris kendala dual dari baris primal, bukan dari kolom primal.</p>
  </details>

  <details>
  <summary><h3>B. Aturan primal minimisasi semua-&ge; ke dual maksimisasi semua-&le;</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk cerminan dari subbab A untuk masalah minimisasi biaya berkendala kebutuhan minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun dual dari primal minimisasi semua-&ge; secara akurat (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Balik arah tujuan dari Min Z menjadi Maks W.</li>
    <li>Tukar b menjadi koefisien tujuan dual dan c menjadi ruas kanan dual.</li>
    <li>Transpos matriks A menjadi A<sup>T</sup>.</li>
    <li>Ubah seluruh tanda kendala &ge; menjadi &le;, dengan seluruh y<sub>i</sub> &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Primal: Min Z = c<sup>T</sup>x, Ax &ge; b, x &ge; 0 &hArr; Dual: Maks W = b<sup>T</sup>y, A<sup>T</sup>y &le; c, y &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa pasangan simetris selalu berlawanan: (Maks, &le;) &harr; (Min, &ge;).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari masalah diet minimum (Buku 16 Bab 8B): Min Z = 4x<sub>1</sub> + 7x<sub>2</sub> dengan 0,1x<sub>1</sub> + 0,4x<sub>2</sub> &ge; 20 dan 3x<sub>1</sub> + 2x<sub>2</sub> &ge; 180 (x<sub>1</sub>, x<sub>2</sub> &ge; 0). Dualnya adalah Maks W = 20y<sub>1</sub> + 180y<sub>2</sub> dengan kendala 0,1y<sub>1</sub> + 3y<sub>2</sub> &le; 4, 0,4y<sub>1</sub> + 2y<sub>2</sub> &le; 7, dan y<sub>1</sub>, y<sub>2</sub> &ge; 0. Latihan: periksa apakah dual dari dual kembali persis ke primal diet.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kendala &ge; dan variabel nonnegatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sifat simetris penuh antara maksimisasi dan minimisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tanda kendala dual tetap &ge; padahal primal sudah berbentuk minimisasi semua-&ge;.</p>
  </details>

  <details>
  <summary><h3>C. Menangani kendala campuran (&le;, &ge;, dan =) menggunakan tabel aturan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aturan tanda variabel dual dan tanda kendala dual pada masalah primal tak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan tanda y<sub>i</sub> (nonnegatif, nonpositif, atau bebas) dari bentuk tiap kendala primal (Winston, 2004, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada primal Maks: kendala &le; &rarr; y<sub>i</sub> &ge; 0; kendala &ge; &rarr; y<sub>i</sub> &le; 0; kendala = &rarr; y<sub>i</sub> bebas.</li>
    <li>Pada primal Maks: variabel x<sub>j</sub> &ge; 0 &rarr; kendala dual &ge;; x<sub>j</sub> &le; 0 &rarr; kendala dual &le;; x<sub>j</sub> bebas &rarr; kendala dual =.</li>
    <li>Kendala persamaan (=) pada primal selalu menghasilkan variabel dual bebas tanda (unrestricted).</li>
    <li>Alternatif aman: ubah semua kendala primal ke bentuk &le; dulu dengan mengalikan -1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pasangan tanda untuk primal Maks (SOB): Sense constraint i (&le;, &ge;, =) menentukan sign y<sub>i</sub> (&ge;0, &le;0, bebas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar tanda tiap baris kendala primal dan tiap variabel primal sebelum menulis satu pun persamaan dual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan primal Maks Z = 5x<sub>1</sub> + 2x<sub>2</sub> dengan kendala x<sub>1</sub> + x<sub>2</sub> &le; 10 (y<sub>1</sub>&ge;0), 2x<sub>1</sub> + x<sub>2</sub> = 12 (y<sub>2</sub> bebas), dan x<sub>1</sub> &ge; 2 (y<sub>3</sub>&le;0), serta x<sub>1</sub>, x<sub>2</sub> &ge; 0. Dualnya Min W = 10y<sub>1</sub> + 12y<sub>2</sub> + 2y<sub>3</sub> dengan y<sub>1</sub> + 2y<sub>2</sub> + y<sub>3</sub> &ge; 5 dan y<sub>1</sub> + y<sub>2</sub> &ge; 2. Latihan: tentukan tanda y<sub>i</sub> bila primal berbentuk Min.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan pemetaan tanda.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan penting saat menemui soal campuran di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan semua variabel dual y<sub>i</sub> &ge; 0 secara refleks padahal terdapat kendala persamaan (=) atau (&ge;).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun dual model mebel tiga variabel</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan konversi penuh pada model mebel dari Buku 17 sebagai rujukan tetap untuk bab-bab berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membentuk ketiga kendala dual model mebel dan mencocokkan artinya dengan masing-masing produk (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Primal: Maks Z = 400x<sub>1</sub> + 300x<sub>2</sub> + 250x<sub>3</sub> (kayu 100, tukang 120, finishing 90).</li>
    <li>Dual tujuan: Min W = 100y<sub>1</sub> + 120y<sub>2</sub> + 90y<sub>3</sub>.</li>
    <li>Kendala dual: 2y<sub>1</sub>+3y<sub>2</sub>+y<sub>3</sub> &ge; 400 (meja), y<sub>1</sub>+2y<sub>2</sub>+y<sub>3</sub> &ge; 300 (kursi), y<sub>1</sub>+y<sub>2</sub>+2y<sub>3</sub> &ge; 250 (rak).</li>
    <li>Seluruh variabel dual memenuhi y<sub>1</sub>, y<sub>2</sub>, y<sub>3</sub> &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>A<sup>T</sup>y &ge; c dengan y<sub>1</sub> (nilai kayu), y<sub>2</sub> (nilai jam tukang), dan y<sub>3</sub> (nilai jam finishing).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan label nama produk di samping setiap kendala dual agar mudah diverifikasi kembali ke kolom primal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek kendala dual pertama (meja): satu unit meja membutuhkan 2 kayu, 3 jam tukang, dan 1 jam finishing dengan laba 400 ribu rupiah. Maka total nilai sumber daya untuk membuat 1 meja minimal 400 ribu rupiah: 2y<sub>1</sub> + 3y<sub>2</sub> + y<sub>3</sub> &ge; 400. Latihan: periksa apakah solusi y = (0, 350/3, 200/3) memenuhi ketiga kendala dual tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Model rujukan untuk kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung bagi Bab 3 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menukar baris 2 dan baris 3 saat membaca kolom produk rak (1, 1, 2).</p>
  </details>

  <details>
  <summary><h3>E. Audit silang model dual sebelum digunakan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa empat langkah untuk memastikan model dual yang disusun bebas salah transpos atau salah tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi keabsahan model dual secara mandiri dalam satu menit (Vanderbei, 2001, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah: (variabel dual = kendala primal) dan (kendala dual = variabel primal).</li>
    <li>Cek vektor: ruas kanan b primal menjadi koefisien tujuan dual; c primal menjadi RHS dual.</li>
    <li>Cek satu elemen matriks acak: a<sub>ij</sub> primal wajib menjadi a<sub>ji</sub> dual.</li>
    <li>Cek sifat simetri: ambil dual dari hasil Anda dan cocokkan dengan primal asli.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual(Dual(P)) = P merupakan uji kebenaran mutlak untuk setiap konversi primal-dual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan uji empat poin pada setiap model dual hasil susunan sebelum masuk ke perhitungan nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu: a<sub>12</sub> primal = 1 (kulit untuk sepatu santai) dan a<sub>21</sub> primal = 1 (jam jahit untuk sepatu kerja). Pada model mebel: a<sub>21</sub> primal = 3 (jam tukang untuk meja) wajib muncul pada baris 1 (meja) kolom 2 (y<sub>2</sub>) di dual sebagai 3y<sub>2</sub>. Latihan: lakukan cek elemen a<sub>32</sub> pada model mebel.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup keterampilan penyusunan model dual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman wajib sebelum mempelajari hubungan nilai tujuan primal-dual di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi arah tanda &ge; pada kendala dual setelah mentranspos angka dengan benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Hubungan nilai tujuan primal dan dual</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan teorema dualitas lemah, teorema dualitas kuat, dan sifat kelonggaran komplementer sebagai fondasi untuk membuktikan keoptimalan pasangan solusi primal-dual.</p>

  <details>
  <summary><h3>A. Teorema dualitas lemah (Weak Duality)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk setiap titik layak primal x dan titik layak dual y, nilai tujuan primal tidak pernah melampaui nilai tujuan dual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menggunakan teorema dualitas lemah untuk mengurung nilai optimum Z* (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk primal Maks dan dual Min: c<sup>T</sup>x &le; b<sup>T</sup>y bagi setiap x layak dan y layak.</li>
    <li>Bukti ringkas satu baris: c<sup>T</sup>x &le; (A<sup>T</sup>y)<sup>T</sup>x = y<sup>T</sup>Ax &le; y<sup>T</sup>b = b<sup>T</sup>y.</li>
    <li>Setiap solusi layak dual memberi batas atas sah bagi nilai optimum primal.</li>
    <li>Jika c<sup>T</sup>x = b<sup>T</sup>y, kedua titik tersebut otomatis optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Dualitas Lemah: jika x &isin; S<sub>P</sub> dan y &isin; S<sub>D</sub>, maka Z(x) = c<sup>T</sup>x &le; b<sup>T</sup>y = W(y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu titik layak primal dan satu titik layak dual sederhana untuk memperoleh interval [Z(x), W(y)] tempat nilai optimum berada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub>; Min W = 100y<sub>1</sub> + 80y<sub>2</sub>), titik x = (50, 0) layak primal dengan Z = 3.000. Titik y = (30, 10) memenuhi 2(30)+10 = 70 (&ge;60) dan 30+2(10) = 50 (&ge;40) sehingga layak dual dengan W = 100(30)+80(10) = 3.800. Maka pasti 3.000 &le; Z* &le; 3.800 (eksak: 3.200). Latihan: uji y = (30, 5) dan hitung batas atas W-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perluasan untuk program nonlinier (dualitas Lagrange).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan langsung ke teorema dualitas kuat di subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah pertidaksamaan menjadi Z(x) &ge; W(y) pada pasangan primal Maks dan dual Min.</p>
  </details>

  <details>
  <summary><h3>B. Teorema dualitas kuat (Strong Duality)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan bahwa apabila salah satu masalah memiliki solusi optimum berhingga, maka pasangannya juga beroptimum berhingga dengan nilai tujuan tepat sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi kesamaan Z* = W* pada kasus nyata (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika primal punya optimum berhingga x*, dual punya optimum berhingga y*.</li>
    <li>Nilai optimum keduanya identik: Z* = c<sup>T</sup>x* = b<sup>T</sup>y* = W*.</li>
    <li>Tidak ada celah dualitas (duality gap = 0) pada program linear.</li>
    <li>Solusi y* langsung terbaca dari baris Z akhir tabel optimal primal (kolom slack).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Dualitas Kuat: max{c<sup>T</sup>x : Ax &le; b, x &ge; 0} = min{b<sup>T</sup>y : A<sup>T</sup>y &ge; c, y &ge; 0} bila keduanya layak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil y<sub>i</sub>* dari baris Z akhir kolom s<sub>i</sub> tabel optimal primal, lalu hitung b<sup>T</sup>y* dan pastikan tepat sama dengan Z*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (Buku 17), Z* = 20.000 dan y* = (0, 350/3, 200/3). Hitung W* = 100(0) + 120(350/3) + 90(200/3) = 0 + 14.000 + 6.000 = 20.000 (tepat sama!). Pada model sepatu, y* = (80/3, 20/3) memberi W* = 100(80/3) + 80(20/3) = 9.600/3 = 3.200 = Z*. Latihan: verifikasi W* = Z* = 36 pada model Wyndor dengan y* = (0, 3/2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada program linear; tidak berlaku umum untuk pemrograman bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi hubungan langsung antara keluaran Buku 17 dan model dual Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai W* berbeda dari Z* karena salah menyalin koefisien slack atau lupa tanda minus pada minimisasi.</p>
  </details>

  <details>
  <summary><h3>C. Kelonggaran komplementer (Complementary Slackness)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan 'nol berpasangan' antara sisa sumber daya primal dengan harga bayangan dual, serta antara surplus dual dengan produksi primal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menggunakan syarat komplementer untuk menguji keoptimalan tanpa mengulang iterasi Simplex (Winston, 2004, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika kendala primal ke-i longgar (s<sub>i</sub>* &gt; 0), maka y<sub>i</sub>* = 0.</li>
    <li>Jika y<sub>i</sub>* &gt; 0, maka kendala primal ke-i wajib aktif (s<sub>i</sub>* = 0).</li>
    <li>Jika variabel primal x<sub>j</sub>* &gt; 0, maka kendala dual ke-j wajib aktif (t<sub>j</sub>* = 0).</li>
    <li>Jika kendala dual ke-j bersurplus (t<sub>j</sub>* &gt; 0), maka produk x<sub>j</sub>* = 0 (tidak diproduksi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat Kelonggaran Komplementer: s<sub>i</sub>* &middot; y<sub>i</sub>* = 0 untuk semua i = 1..m, dan x<sub>j</sub>* &middot; (a<sub>j</sub><sup>T</sup>y* - c<sub>j</sub>) = 0 untuk semua j = 1..n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan setiap variabel primal dengan kendala dualnya, dan setiap slack primal dengan variabel dualnya; periksa apakah hasil kali tiap pasangan tepat 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (x* = (0, 50, 20), s* = (30, 0, 0), y* = (0, 350/3, 200/3)): s<sub>1</sub>*=30 &gt; 0 &rarr; y<sub>1</sub>*=0 (cocok!); x<sub>2</sub>*=50 &gt; 0 &rarr; y<sub>1</sub>+2y<sub>2</sub>+y<sub>3</sub> = 300 (cocok!); x<sub>3</sub>*=20 &gt; 0 &rarr; y<sub>1</sub>+y<sub>2</sub>+2y<sub>3</sub> = 250 (cocok!); sedangkan untuk meja x<sub>1</sub>*=0, surplus dualnya 2(0)+3(350/3)+200/3 - 400 = 50/3 &gt; 0 (persis reduced cost meja di Buku 17!). Latihan: cek keempat pasangan komplementer pada model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai uji verifikasi dan pembacaan struktur optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi dasar matematis mengapa nilai marginal kayu = 0 saat kayu tersisa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira s<sub>i</sub>* = 0 memaksa y<sub>i</sub>* &gt; 0 (padahal pada degenerasi keduanya bisa sama-sama 0).</p>
  </details>

  <details>
  <summary><h3>D. Kemungkinan status kombinasi primal dan dual</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keempat kombinasi status kelayakan/ketakberbatasan antara pasangan primal dan dual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyimpulkan status dual apabila status primal diketahui (misalnya primal tak terbatas) (Vanderbei, 2001, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Primal beroptimum berhingga &hArr; Dual beroptimum berhingga (Z* = W*).</li>
    <li>Primal tak terbatas &rarr; Dual tidak layak (kosong).</li>
    <li>Dual tak terbatas &rarr; Primal tidak layak (kosong).</li>
    <li>Keduanya bisa sama-sama tidak layak pada kasus patologis tertentu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika primal Maks tak terbatas, tidak mungkin ada y layak dual karena W(y) harus menjadi batas atas bagi Z(x) yang menuju +&infin;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel 2&times;2 status kombinasi primal-dual sebagai rujukan cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah model primal memiliki solusi tak terbatas (seperti contoh Buku 16 Bab 8C), tanpa menghitung ulang dapat langsung dipastikan bahwa model dualnya tidak memiliki daerah layak. Latihan: mungkinkah primal beroptimum tunggal sedangkan dual tidak layak?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi logis hubungan status.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan taksonomi kasus khusus Buku 16 dengan teori dualitas Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'Primal tidak layak pasti berarti Dual tak terbatas' (padahal keduanya juga bisa sama-sama tidak layak).</p>
  </details>

  <details>
  <summary><h3>E. Membuktikan keoptimalan solusi kandidat memakai dualitas</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan cara tercepat membuktikan bahwa sebuah tebakan solusi (x, y) benar-benar optimal tanpa menyusun tabel Simplex.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu melakukan pembuktian keoptimalan tiga langkah menggunakan dualitas kuat (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: verifikasi x layak terhadap seluruh kendala primal.</li>
    <li>Langkah 2: verifikasi y layak terhadap seluruh kendala dual.</li>
    <li>Langkah 3: hitung Z(x) dan W(y); jika Z(x) = W(y), keduanya terbukti optimal!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat optimalitas (certificate of optimality): (x &isin; S<sub>P</sub>) &and; (y &isin; S<sub>D</sub>) &and; (c<sup>T</sup>x = b<sup>T</sup>y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketiga syarat secara terpisah dengan tanda centang di samping setiap baris kendala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan x = (2, 6) optimal pada Wyndor (Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>), cukup tunjukkan x layak (2&le;4, 12&le;12, 18&le;18, Z=36) dan y = (0, 3/2, 1) layak dual (3(1)=3&ge;3, 2(3/2)+2(1)=5&ge;5, W=12(3/2)+18(1)=36). Karena Z = W = 36, bukti selesai! Latihan: buktikan x = (40, 20) dan y = (80/3, 20/3) optimal pada model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada setiap pasangan primal-dual linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman praktis Bab 3 sebelum mendalami harga bayangan di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa Z(x) = W(y) tanpa mengecek apakah y benar-benar memenuhi seluruh kendala dual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Harga bayangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan makna ekonomis harga bayangan (shadow price) sebagai perubahan nilai fungsi tujuan optimum per satu satuan kenaikan ruas kanan kendala.</p>

  <details>
  <summary><h3>A. Definisi tepat harga bayangan (shadow price)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan harga bayangan dari harga pasar bahan baku dan menegaskan bahwa angka itu adalah nilai marginal terhadap tujuan Z*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendefinisikan harga bayangan beserta asumsi 'ceteris paribus' di baliknya (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga bayangan y<sub>i</sub>* = &Delta;Z* / &Delta;b<sub>i</sub> bila hanya b<sub>i</sub> yang naik sebesar 1 unit.</li>
    <li>Nilainya selalu berlaku dalam selang perubahan b<sub>i</sub> tertentu (bukan selamanya).</li>
    <li>Untuk kendala kapasitas &le; pada maksimisasi, harga bayangan selalu bernilai &ge; 0.</li>
    <li>Beda penting: jika harga bahan sudah masuk ke laba c<sub>j</sub>, harga bayangan adalah premi tambahan maksimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>y<sub>i</sub>* = &part;Z* / &part;b<sub>i</sub> = entri baris Z akhir pada kolom slack s<sub>i</sub> (selama b<sub>i</sub> tetap dalam selang kelayakan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ucapkan dalam bahasa bisnis: 'Setiap tambahan 1 [satuan b<sub>i</sub>], selama masih dalam selang valid, menaikkan laba maksimum sebesar [y<sub>i</sub>*] [satuan Z].'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu, y<sub>1</sub>* = 80/3 (&approx;Rp26.667/satuan kulit) dan y<sub>2</sub>* = 20/3 (&approx;Rp6.667/jam jahit). Jika kulit ditambah 6 satuan (masih dalam selang), laba naik tepat 6 &times; 80/3 = Rp160.000 (dari Rp3.200.000 menjadi Rp3.360.000, selaras dengan Buku 16 Bab 18D!). Latihan: tafsirkan y<sub>2</sub>* = 20/3 bila jam jahit ditambah 6 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Selang keberlakuan dihitung rinci di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konsep inti bagi Bab 5, Bab 14, Bab 15, dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap harga bayangan sama dengan harga beli bahan baku di toko.</p>
  </details>

  <details>
  <summary><h3>B. Cara membaca harga bayangan dari baris Z akhir Simplex</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan lokasi pasti nilai harga bayangan pada tabel optimal maksimisasi maupun minimisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengekstrak seluruh nilai y<sub>i</sub>* langsung dari tabel akhir Simplex (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada tabel optimal maksimisasi semua-&le;: y<sub>i</sub>* adalah angka di baris Z pada kolom s<sub>i</sub>.</li>
    <li>Semua nilainya nonnegatif karena menambah kapasitas tidak pernah menurunkan laba maksimum.</li>
    <li>Untuk kendala longgar (s<sub>i</sub> &gt; 0 di VB), kolom s<sub>i</sub> di baris Z selalu 0.</li>
    <li>Untuk minimisasi berkendala &ge;, tanda harga bayangan perlu diperhatikan (menaikkan syarat minimum menaikkan biaya).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel optimal primal Maks semua-&le;: y* = (z<sub>s<sub>1</sub></sub>, z<sub>s<sub>2</sub></sub>, ..., z<sub>s<sub>m</sub></sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai kolom s<sub>1</sub>..s<sub>m</sub> pada baris Z akhir dengan kurung label 'Harga Bayangan (y*)'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel akhir Wyndor (Buku 17), kolom slack (s<sub>1</sub>, s<sub>2</sub>, s<sub>3</sub>) di baris Z bernilai (0, 3/2, 1). Artinya tambahan 1 unit kapasitas 1 bernilai 0, kapasitas 2 bernilai 1,5, dan kapasitas 3 bernilai 1. Latihan: baca harga bayangan ketiga kendala model mebel dari baris Z akhir (0, 350/3, 200/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada pembacaan tabel akhir tanpa mengulang iterasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung hasil tabel akhir dari Buku 17 Bab 9C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca koefisien baris Z kolom variabel keputusan nonbasis (reduced cost) sebagai harga bayangan sumber daya.</p>
  </details>

  <details>
  <summary><h3>C. Arti ekonomi harga bayangan nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kendala yang masih bersisa (slack &gt; 0) selalu memiliki harga bayangan tepat nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu meyakinkan manajemen mengapa menambah sumber daya bersisa tidak menguntungkan (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber daya bersisa belum terpakai habis pada rencana optimum.</li>
    <li>Menambah 1 unit lagi hanya menambah tumpukan sisa di gudang (slack naik +1).</li>
    <li>Laba maksimum Z* tidak berubah sedikit pun (&Delta;Z* = 0).</li>
    <li>Bahkan sebaiknya dievaluasi apakah sebagian sisa itu bisa disewakan atau dialihkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika s<sub>i</sub>* &gt; 0, maka menurut kelonggaran komplementer berlaku y<sub>i</sub>* = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai slack terlebih dahulu; jika positif, langsung nyatakan harga bayangannya 0 dan sarankan tidak membeli tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, kayu bersisa 30 satuan (s<sub>1</sub>* = 30) sehingga harga bayangannya y<sub>1</sub>* = 0. Jika pemasok memberi diskon besar untuk membeli tambahan 50 satuan kayu saat ini, pembelian tersebut tidak menaikkan laba mingguan sama sekali. Latihan: jelaskan arti y<sub>1</sub>* = 0 pada kapasitas 1 model Wyndor (s<sub>1</sub>* = 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam satu periode produksi; tidak memperhitungkan tujuan penimbunan strategis antar periode.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan dengan kelonggaran komplementer Bab 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira harga bayangan nol berarti bahan kayu tidak berguna sama sekali (padahal 70 satuan kayu tetap dipakai!).</p>
  </details>

  <details>
  <summary><h3>D. Membedakan harga bayangan dari keuntungan per unit produk</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan umum yang menyamakan nilai y<sub>i</sub>* dengan margin laba produk c<sub>j</sub>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan dengan contoh mengapa harga bayangan bersifat gabungan lintas produk (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laba per unit c<sub>j</sub> melekat pada produk (bila dijual 1 unit).</li>
    <li>Harga bayangan y<sub>i</sub>* melekat pada sumber daya (bila kapasitas ditambah 1 unit dan bauran produksi dioptimalkan ulang).</li>
    <li>Kenaikan kapasitas sering menggeser produksi dari satu produk ke produk lain secara simultan.</li>
    <li>Satuan c<sub>j</sub> adalah rupiah/unit produk, sedangkan satuan y<sub>i</sub>* adalah rupiah/unit sumber daya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan Z* saat b<sub>i</sub> naik &Delta;b<sub>i</sub> terjadi melalui penyesuaian vektor basis x*<sub>baru</sub> = B<sup>-1</sup>(b + &Delta;b<sub>i</sub>e<sub>i</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan perubahan jumlah masing-masing produk sebelum dan sesudah b<sub>i</sub> naik 1 satuan untuk melihat asal angka y<sub>i</sub>*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu, menambah 6 satuan kulit menggeser produksi dari (40, 20) menjadi (44, 18): sepatu kerja naik +4 pasang (+Rp240.000), sepatu santai turun -2 pasang (-Rp80.000), sehingga laba bersih naik +Rp160.000. Dibagi 6 satuan kulit memberi tepat Rp26.667/satuan = y<sub>1</sub>*! Latihan: periksa perubahan produksi pada Wyndor saat b<sub>3</sub> naik dari 18 menjadi 21.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada intuisi ekonomi di balik nilai y<sub>i</sub>*.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman keputusan lembur di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dampak tambahan 1 jam tukang dengan mengalikannya ke laba satu produk saja tanpa memperhitungkan pergeseran bauran.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa harga bayangan bersifat lokal (punya batas berlaku)</h3></summary>
  <p><strong>Catatan:</strong> Memberi peringatan awal bahwa harga bayangan berhenti berlaku begitu ada kendala lain yang ikut menjadi batas baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik memahami perlunya menghitung selang perubahan ruas kanan (Bab 7) sebelum mengambil keputusan besar (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat b<sub>i</sub> ditambah terus, salah satu variabel basis lain akan menyentuh 0.</li>
    <li>Pada titik itu, basis berubah dan nilai harga bayangan turun (fungsi nilai cekung/piecewise linear).</li>
    <li>Nilai y<sub>i</sub>* hanya sah selama b<sub>i</sub> berada dalam selang kelayakan (allowable range).</li>
    <li>Jika b<sub>i</sub> melampaui batas atas selang, wajib lakukan perhitungan ulang (atau dual Simplex).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi nilai optimum Z*(b<sub>i</sub>) bersifat linier sepotong-sepotong (piecewise linear) dan cekung (concave) untuk maksimisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sertakan kalimat 'berlaku selama b<sub>i</sub> berada pada selang [...]' setiap kali menyebutkan harga bayangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, y<sub>2</sub>* (jam tukang) = 350/3 (&approx;Rp116.667/jam) hanya berlaku sampai tambahan +60 jam lembur (b<sub>2</sub> = 180 jam), karena pada 180 jam produksi rak (x<sub>3</sub>) turun menjadi 0! Di atas 180 jam, nilai marginal jam tukang turun. Latihan: prediksi apa yang terjadi pada sisa kayu bila jam tukang terus ditambah.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan batas selang formal dijelaskan di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun kebutuhan logis atas Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan harga bayangan dengan tambahan kapasitas besar (+500 jam) tanpa memeriksa batas atas selang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Harga bayangan kendala sumber daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendalami penerapan harga bayangan pada berbagai jenis kendala sumber daya (jam kerja, bahan baku, kapasitas mesin) serta kapan harga bayangan disebut biaya tertanam vs biaya tambahan.</p>

  <details>
  <summary><h3>A. Harga bayangan pada kendala bahan baku (biaya tertanam vs tambahan)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua aturan keputusan beli bahan baku: apakah biaya bahan baku sudah dikurangkan dalam c<sub>j</sub> atau belum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membandingkan harga beli tambahan dengan harga bayangan tanpa menghitung ganda biaya bahan (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika c<sub>j</sub> adalah margin kontribusi (biaya bahan normal SUDAH dikurangkan), maka y<sub>i</sub>* adalah batas PREMI tambahan maksimum di atas harga normal.</li>
    <li>Jika c<sub>j</sub> adalah harga jual kotor (biaya bahan normal BELUM dikurangkan), maka y<sub>i</sub>* adalah batas HARGA TOTAL maksimum.</li>
    <li>Kesalahan mencampur keduanya adalah sumber kerugian finansial paling sering.</li>
    <li>Selalu periksa definisi koefisien c<sub>j</sub> di soal sebelum memutuskan beli/tolak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan beli (bila biaya normal p<sub>0</sub> sudah masuk dalam c<sub>j</sub>): beli tambahan selama harga baru p<sub>baru</sub> &le; p<sub>0</sub> + y<sub>i</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua baris pembanding: (1) definisi c<sub>j</sub> (bersih vs kotor), (2) bandingkan p<sub>baru</sub> dengan ambang batas yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (y<sub>1</sub>* = Rp26.667/satuan kulit), jika laba c<sub>j</sub> dihitung setelah dikurangi harga kulit normal Rp50.000/satuan, maka pemilik boleh membeli kulit tambahan sampai harga Rp76.667/satuan (premi maksimum Rp26.667). Jika c<sub>j</sub> dihitung sebelum biaya kulit, batas totalnya Rp26.667. Latihan: tentukan batas beli bila biaya kulit normal Rp40.000/satuan dan sudah dikurangkan dalam c<sub>j</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keputusan satu periode dalam selang kelayakan b<sub>i</sub>.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep harga bayangan dari Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak tawaran kulit tambahan seharga Rp60.000 karena hanya melihat y<sub>1</sub>* = Rp26.667 tanpa menambahkan harga normal Rp50.000.</p>
  </details>

  <details>
  <summary><h3>B. Harga bayangan pada kendala jam kerja dan mesin</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pembacaan y<sub>i</sub>* untuk mengevaluasi kelayakan lembur operator atau penyewaan jam mesin ekstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung laba bersih tambahan dari penambahan jam kerja/mesin di dalam selang valid (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan laba kotor akibat +&Delta;b<sub>i</sub> jam adalah &Delta;Z = y<sub>i</sub>* &middot; &Delta;b<sub>i</sub>.</li>
    <li>Biaya lembur ekstra untuk &Delta;b<sub>i</sub> jam adalah (tarif lembur) &middot; &Delta;b<sub>i</sub>.</li>
    <li>Tambahan laba bersih = (y<sub>i</sub>* - tarif lembur) &middot; &Delta;b<sub>i</sub>.</li>
    <li>Keputusan menguntungkan bila y<sub>i</sub>* &gt; tarif lembur (untuk biaya tetap upah normal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laba bersih tambahan = (y<sub>i</sub>* - r<sub>lembur</sub>) &middot; &Delta;b<sub>i</sub>, berlaku untuk &Delta;b<sub>i</sub> dalam selang kelayakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih (y<sub>i</sub>* - r<sub>lembur</sub>) terlebih dahulu; jika positif, kalikan dengan jumlah jam lembur maksimum dalam selang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, y<sub>2</sub>* (jam tukang) = 350/3 (&approx;Rp116.667/jam). Dengan upah lembur Rp80.000/jam, setiap jam lembur (maksimal +60 jam) memberi laba bersih ekstra (350/3 - 80) = 110/3 (&approx;Rp36.667/jam). Untuk +30 jam, laba bersih naik Rp1.100.000! Latihan: berapa tambahan laba bersih bila tarif lembur naik menjadi Rp100.000/jam untuk +30 jam?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis lembur penuh hingga batas atas selang dikupas di Kajian Kasus Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penambahan jam lembur selalu menguntungkan tanpa mengurangkan tarif lembur per jam.</p>
  </details>

  <details>
  <summary><h3>C. Membandingkan peringkat sumber daya leher botol</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan urutan nilai y<sub>i</sub>* untuk menentukan prioritas alokasi anggaran investasi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun peringkat prioritas penambahan sumber daya secara objektif (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber daya ber-y<sub>i</sub>* terbesar memberi tambahan Z tertinggi per satu unit kapasitas.</li>
    <li>Hati-hati bila satuan berbeda (kg vs jam): bandingkan laba tambahan per Rp1 biaya tambah, bukan per 1 unit fisik!</li>
    <li>Rasio efisiensi investasi = y<sub>i</sub>* / (biaya per unit kapasitas tambahan).</li>
    <li>Sumber daya ber-y<sub>i</sub>* = 0 selalu berada di urutan paling bawah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks prioritas investasi sumber daya ke-i: I<sub>i</sub> = y<sub>i</sub>* / p<sub>i</sub> (tambahan Z per rupiah yang dikeluarkan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio I<sub>i</sub> untuk tiap kendala aktif, lalu urutkan dari nilai terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel: jam tukang (y<sub>2</sub>* = 350/3 &approx; 116,67 ribu/jam, biaya lembur 80 ribu/jam) memberi rasio 116,67/80 = 1,46. Jam finishing (y<sub>3</sub>* = 200/3 &approx; 66,67 ribu/jam, misal biaya lembur 40 ribu/jam) memberi rasio 66,67/40 = 1,67! Walau y<sub>2</sub>* lebih besar per jam, jam finishing lebih efisien per rupiah lembur. Latihan: bandingkan efisiensi kulit (y<sub>1</sub>*=80/3, biaya 20k) vs jahit (y<sub>2</sub>*=20/3, biaya 4k) pada model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan marjinal lokal sebelum kendala lain menyentuh batas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan intuisi ekonomi dari Bab 4 dan Buku 17 Bab 18D.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memprioritaskan sumber daya dengan angka y<sub>i</sub>* terbesar tanpa memperhitungkan biaya per unitnya.</p>
  </details>

  <details>
  <summary><h3>D. Memanfaatkan kendala bersisa untuk penghematan biaya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sisi sebaliknya dari harga bayangan nol: mencari cara mengurangi kapasitas longgar tanpa mengganggu laba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung berapa unit sumber daya bersisa yang aman dialihkan atau dijual kembali (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika s<sub>i</sub>* &gt; 0, maka kapasitas b<sub>i</sub> dapat dikurangi sampai b<sub>i</sub> - s<sub>i</sub>* tanpa menurunkan Z* sedikit pun.</li>
    <li>Penghematan diperoleh dari meniadakan sewa berlebih atau mengalihkan bahan ke lini lain.</li>
    <li>Nilai batas bawah pengurangan ini persis sama dengan batas bawah selang kelayakan b<sub>i</sub>.</li>
    <li>Bila pengurangan melebihi s<sub>i</sub>*, barulah kendala menjadi aktif dan Z* mulai turun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas aman pengurangan sumber daya longgar ke-i: b<sub>i,min</sub> = b<sub>i</sub> - s<sub>i</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca nilai s<sub>i</sub>* dari kolom VB tabel optimal lalu kurangkan langsung dari kapasitas awal b<sub>i</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, kayu tersedia 100 satuan dan bersisa s<sub>1</sub>* = 30 satuan. Pemilik bengkel dapat mengurangi pembelian kayu dari 100 menjadi 70 satuan tanpa mengurangi laba Rp20.000.000 sedikit pun! Latihan: berapa kapasitas minimum kendala 1 model Wyndor (b<sub>1</sub>=4, s<sub>1</sub>*=2) tanpa menurunkan Z*=36?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan stok pengaman untuk risiko keterlambatan pasokan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cermin dari penambahan kapasitas pada subbab A dan B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi kapasitas lebih besar dari s<sub>i</sub>* sambil berharap laba tetap tidak berubah.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi nilai harga bayangan dengan uji perubahan +1 unit</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara praktis membuktikan bahwa angka harga bayangan benar dengan menghitung ulang satu perubahan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi angka y<sub>i</sub>* secara numerik dengan mengganti b<sub>i</sub> menjadi b<sub>i</sub> + &Delta; (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih &Delta; kecil (misalnya +1 atau +3 satuan agar pembagian bersih).</li>
    <li>Selesaikan sistem kendala aktif baru dengan matriks B<sup>-1</sup>.</li>
    <li>Hitung nilai Z* baru lalu bagi (Z*<sub>baru</sub> - Z*<sub>lama</sub>) dengan &Delta;.</li>
    <li>Pastikan hasilnya tepat sama dengan y<sub>i</sub>*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi empiris: (Z*(b<sub>i</sub> + &Delta;) - Z*(b<sub>i</sub>)) / &Delta; = y<sub>i</sub>* (untuk &Delta; kecil di dalam selang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu perubahan &Delta; kecil yang tidak membuat satu pun variabel basis menjadi negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (y<sub>3</sub>* = 200/3), naikkan jam finishing b<sub>3</sub> dari 90 menjadi 93 (&Delta; = +3). Kolom s<sub>3</sub> pada B<sup>-1</sup> adalah [-1/3, -1/3, 2/3]<sup>T</sup> sehingga (s<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>) baru = (30-1, 50-1, 20+2) = (29, 49, 22). Laba baru Z = 300(49)+250(22) = 14.700+5.500 = 20.200. Selisih 200/3 per jam tepat sama dengan y<sub>3</sub>*! Latihan: lakukan uji serupa pada b<sub>2</sub> (120 &rarr; 123).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada perubahan kecil di dalam selang kelayakan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju perhitungan selang ruas kanan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji perubahan &Delta; terlalu besar sehingga keluar dari selang dan mengira angka y<sub>i</sub>* sebelumnya salah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Selang perubahan koefisien tujuan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menghitung selang perubahan koefisien fungsi tujuan (c<sub>j</sub>) untuk variabel basis maupun nonbasis agar bauran produksi optimal x* tetap tidak berubah.</p>

  <details>
  <summary><h3>A. Selang perubahan c<sub>j</sub> untuk variabel keputusan NONBASIS</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa besar laba produk yang belum diproduksi harus naik agar mulai layak masuk ke bauran produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan batas atas c<sub>j</sub> variabel nonbasis langsung dari reduced cost di tabel akhir (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel nonbasis x<sub>j</sub> memiliki reduced cost z<sub>j</sub> &gt; 0 pada baris Z akhir maksimisasi.</li>
    <li>Menaikkan c<sub>j</sub> sebesar &Delta;c<sub>j</sub> menurunkan z<sub>j</sub> sebesar &Delta;c<sub>j</sub>.</li>
    <li>Basis tetap optimal selama z<sub>j</sub> - &Delta;c<sub>j</sub> &ge; 0, yaitu &Delta;c<sub>j</sub> &le; z<sub>j</sub>.</li>
    <li>Menurunkan c<sub>j</sub> berapa pun (-&infin;) tidak pernah mengubah basis optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk variabel keputusan nonbasis x<sub>j</sub> (maksimisasi): -&infin; &lt; c<sub>j</sub><sup>baru</sup> &le; c<sub>j</sub><sup>lama</sup> + z<sub>j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca reduced cost z<sub>j</sub> dari baris Z akhir kolom x<sub>j</sub>, lalu tambahkan ke c<sub>j</sub><sup>lama</sup> untuk memperoleh batas atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, meja (x<sub>1</sub>) nonbasis dengan c<sub>1</sub> = 400 ribu dan reduced cost z<sub>1</sub> = 50/3 (&approx;16,67 ribu). Jadi meja tetap tidak diproduksi selama c<sub>1</sub> &le; 400 + 50/3 = 1.250/3 (&approx;Rp416.667/unit). Jika laba meja naik menjadi Rp420.000/unit, meja mulai menguntungkan untuk masuk basis! Latihan: hitung selang c<sub>1</sub> nonbasis pada EX 3 Buku 17 (c<sub>1</sub>=4, z<sub>1</sub>=1).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk perubahan satu koefisien c<sub>j</sub> saja (variabel lain tetap).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti pengamatan reduced cost di Buku 17 Bab 17C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis batas bawah variabel nonbasis sebagai 0 alih-alih -&infin; (padahal menurunkan laba produk yang sudah tidak dibuat tetap membuatnya tidak dibuat).</p>
  </details>

  <details>
  <summary><h3>B. Selang perubahan c<sub>j</sub> untuk variabel keputusan BASIS (dua variabel)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kemiringan garis selidik sebagai intuisi cepat untuk menghitung selang c<sub>1</sub> dan c<sub>2</sub> pada model dua variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menemukan rentang optimalitas c<sub>1</sub> dan c<sub>2</sub> dari rasio kemiringan kendala aktif (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika titik optimum adalah perpotongan dua garis kendala aktif, kemiringan tujuan harus berada di antara keduanya.</li>
    <li>Ketaksamaan: kemiringan paling landai &le; c<sub>1</sub>/c<sub>2</sub> &le; kemiringan paling curam.</li>
    <li>Tahan satu koefisien tetap lalu selesaikan ketaksamaan untuk koefisien satunya.</li>
    <li>Di titik ujung selang terjadi kasus banyak penyelesaian optimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua kendala aktif dengan rasio koefisien r<sub>1</sub> &le; r<sub>2</sub>: r<sub>1</sub> &le; c<sub>1</sub>/c<sub>2</sub> &le; r<sub>2</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rasio a<sub>i1</sub>/a<sub>i2</sub> dari kedua kendala aktif, apitkan c<sub>1</sub>/c<sub>2</sub> di antaranya, lalu hitung batas bawah dan atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (kendala aktif 2x<sub>1</sub>+x<sub>2</sub>=100 rasio 2, dan x<sub>1</sub>+2x<sub>2</sub>=80 rasio 1/2): 1/2 &le; c<sub>1</sub>/c<sub>2</sub> &le; 2. Jika c<sub>2</sub>=40 tetap, maka 20 &le; c<sub>1</sub> &le; 80 ribu rupiah. Jika c<sub>1</sub>=60 tetap, maka 30 &le; c<sub>2</sub> &le; 120 ribu rupiah. Latihan: cek selang c<sub>1</sub> (c<sub>2</sub>=5 tetap) pada Wyndor (x<sub>2</sub> aktif 2x<sub>2</sub>=12, 3x<sub>1</sub>+2x<sub>2</sub>=18).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk n = 2 sebagai intuisi visual sebelum rumus tabel umum di subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras langsung dengan analisis sensitivitas grafis di Buku 16 Bab 14E dan 18E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa saat c<sub>1</sub> berubah, nilai x* tetap sama (40, 20) tetapi nilai Z* ikut berubah sebesar &Delta;c<sub>1</sub> &middot; x<sub>1</sub>*!</p>
  </details>

  <details>
  <summary><h3>C. Selang perubahan c<sub>j</sub> untuk variabel BASIS dari tabel akhir Simplex</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prosedur aljabar umum untuk menghitung selang c<sub>k</sub> variabel basis pada masalah n &ge; 3 variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun ketaksamaan z<sub>j</sub> - &Delta;c<sub>k</sub> &middot; a<sub>kj</sub> &ge; 0 untuk seluruh kolom nonbasis j (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika c<sub>k</sub> pada variabel basis baris k naik sebesar &Delta;, setiap koefisien nonbasis z<sub>j</sub> berubah menjadi z<sub>j</sub> - &Delta; &middot; a<sub>kj</sub>.</li>
    <li>Syarat tetap optimal: z<sub>j</sub> - &Delta; &middot; a<sub>kj</sub> &ge; 0 untuk semua kolom nonbasis j.</li>
    <li>Jika a<sub>kj</sub> &gt; 0 memberi batas atas &Delta; &le; z<sub>j</sub> / a<sub>kj</sub>.</li>
    <li>Jika a<sub>kj</sub> &lt; 0 memberi batas bawah &Delta; &ge; z<sub>j</sub> / a<sub>kj</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas &Delta;c<sub>k</sub>: max<sub>j: a<sub>kj</sub>&lt;0</sub> (z<sub>j</sub>/a<sub>kj</sub>) &le; &Delta;c<sub>k</sub> &le; min<sub>j: a<sub>kj</sub>&gt;0</sub> (z<sub>j</sub>/a<sub>kj</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin baris tabel optimal tempat variabel basis x<sub>k</sub> berada beserta baris Z optimal; bagi setiap z<sub>j</sub> nonbasis dengan elemen baris x<sub>k</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, uji c<sub>2</sub> (kursi, basis baris x<sub>2</sub> = [x<sub>1</sub>: 5/3, s<sub>2</sub>: 2/3, s<sub>3</sub>: -1/3], baris Z = [x<sub>1</sub>: 50/3, s<sub>2</sub>: 350/3, s<sub>3</sub>: 200/3]). Batas atas dari x<sub>1</sub>: (50/3)/(5/3) = 10; dari s<sub>2</sub>: (350/3)/(2/3) = 175. Batas bawah dari s<sub>3</sub>: (200/3)/(-1/3) = -200. Jadi -200 &le; &Delta;c<sub>2</sub> &le; 10, artinya 100 &le; c<sub>2</sub> &le; 310 ribu rupiah! Latihan: hitung selang c<sub>3</sub> (rak) pada model mebel.</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan satu koefisien c<sub>k</sub> pada satu waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti teknis dari tabel kepekaan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan elemen negatif tetapi lupa membalik tanda ketaksamaan sehingga batas bawah dan batas atas tertukar.</p>
  </details>

  <details>
  <summary><h3>D. Apa yang terjadi pada Z* bila c<sub>j</sub> berubah di dalam selang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dengan tegas dua hal: bauran produksi x* tetap, sedangkan laba optimum Z* berubah linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung nilai Z* baru secara cepat tanpa menyelesaikan ulang tabel Simplex (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika variabel nonbasis berubah di dalam selang (x<sub>j</sub>*=0), baik x* maupun Z* tidak berubah.</li>
    <li>Jika variabel basis berubah sebesar &Delta;c<sub>k</sub> di dalam selang, x* tetap tetapi Z*<sub>baru</sub> = Z*<sub>lama</sub> + &Delta;c<sub>k</sub> &middot; x<sub>k</sub>*.</li>
    <li>Menaikkan c<sub>k</sub> sebesar +10 menaikkan Z* tepat 10 &middot; x<sub>k</sub>*.</li>
    <li>Menurunkan c<sub>k</sub> sebesar -10 menurunkan Z* tepat 10 &middot; x<sub>k</sub>*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama c<sub>k</sub> berada dalam selang optimalitas: x* tetap, Z*<sub>baru</sub> = Z*<sub>lama</sub> + (c<sub>k</sub><sup>baru</sup> - c<sub>k</sub><sup>lama</sup>) &middot; x<sub>k</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan dulu c<sub>k</sub><sup>baru</sup> masuk ke dalam selang, baru kalikan selisihnya dengan x<sub>k</sub>*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (x<sub>2</sub>* = 50, selang c<sub>2</sub> = [100, 310]), bila laba kursi naik dari 300 menjadi 308 ribu rupiah (&Delta;c<sub>2</sub> = +8, masih dalam selang!), bauran produksi tetap (0, 50, 20) dan laba baru Z* = 20.000 + 8(50) = 20.400 ribu rupiah. Latihan: hitung Z* baru bila laba kursi turun menjadi 280 ribu rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila c<sub>k</sub><sup>baru</sup> keluar dari selang optimalitas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman operasional selang koefisien tujuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Z* ikut tetap tidak berubah hanya karena titik optimum x* tetap sama.</p>
  </details>

  <details>
  <summary><h3>E. Aturan 100% untuk perubahan serentak dua atau lebih koefisien c<sub>j</sub></h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aturan praktis 100% rule untuk menguji apakah dua atau lebih koefisien tujuan boleh berubah bersama-sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menerapkan aturan 100% secara cepat untuk menguji keamanan perubahan c<sub>j</sub> simultan (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk tiap koefisien c<sub>j</sub> yang berubah, hitung fraksi r<sub>j</sub> = |&Delta;c<sub>j</sub>| / (batas perubahan maksimum ke arah itu).</li>
    <li>Jumlahkan seluruh fraksi: R = &sum; r<sub>j</sub>.</li>
    <li>Jika R &le; 1 (100%), basis optimal x* DIJAMIN tetap optimal.</li>
    <li>Jika R &gt; 1 (100%), aturan tidak dapat menjamin; wajib hitung ulang model.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan 100%: &sum;<sub>j</sub> (|&Delta;c<sub>j</sub>| / Allowable<sub>j</sub>) &le; 1 &rArr; basis optimal tetap bertahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio masing-masing perubahan ke arah kenaikan/penurunan yang tepat, lalu jumlahkan persentasenya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (c<sub>1</sub>=60 selang [20, 80], c<sub>2</sub>=40 selang [30, 120]): jika c<sub>1</sub> naik +10 (batas naik 20 &rarr; 50%) dan c<sub>2</sub> naik +20 (batas naik 80 &rarr; 25%), totalnya 50% + 25% = 75% &le; 100%, sehingga (40, 20) dijamin tetap optimal! Latihan: uji bila c<sub>1</sub> naik +15 dan c<sub>2</sub> turun -5.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan syarat cukup, bukan syarat perlu (bila &gt;100% terkadang basis masih bisa bertahan).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kegunaan selang satu-variabel Bab 6A–C ke situasi pasar nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan basis PASTI berubah begitu jumlah persentase mencapai 105% (padahal artinya 'tidak dijamin, cek ulang').</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Selang perubahan ruas kanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menghitung selang kelayakan ruas kanan (b<sub>i</sub>) menggunakan kolom slack pada matriks B<sup>-1</sup> di tabel akhir Simplex agar harga bayangan y<sub>i</sub>* tetap sah.</p>

  <details>
  <summary><h3>A. Mengapa perubahan b<sub>i</sub> mengubah nilai RHS tetapi mempertahankan harga bayangan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dampak perubahan ruas kanan b<sub>i</sub> (menggeser titik sudut, menjaga kelayakan dual) dari perubahan koefisien tujuan c<sub>j</sub>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan mengapa selama x<sub>B</sub><sup>baru</sup> &ge; 0, himpunan variabel basis dan harga bayangan tetap sama (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan b<sub>i</sub> tidak mengubah baris Z koefisien nonbasis (syarat optimalitas tetap utuh).</li>
    <li>Perubahan b<sub>i</sub> hanya menggeser nilai solusi variabel basis: x<sub>B</sub><sup>baru</sup> = B<sup>-1</sup>(b + &Delta;b<sub>i</sub>e<sub>i</sub>).</li>
    <li>Selama seluruh elemen x<sub>B</sub><sup>baru</sup> tetap nonnegatif (&ge; 0), basis yang sama tetap optimal.</li>
    <li>Akibatnya, nilai harga bayangan y<sub>i</sub>* tetap tepat sama di sepanjang selang ini.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x<sub>B</sub><sup>baru</sup> = x<sub>B</sub><sup>lama</sup> + &Delta;b<sub>i</sub> &middot; (kolom s<sub>i</sub> pada tabel akhir) &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa kolom s<sub>i</sub> pada blok kendala tabel akhir Simplex memuat langsung kolom ke-i dari matriks B<sup>-1</sup>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, bila jam tukang b<sub>2</sub> berubah sebesar &Delta;b<sub>2</sub>, maka nilai basis baru menjadi: s<sub>1</sub> = 30 - (1/3)&Delta;b<sub>2</sub>, x<sub>2</sub> = 50 + (2/3)&Delta;b<sub>2</sub>, dan x<sub>3</sub> = 20 - (1/3)&Delta;b<sub>2</sub>. Selama ketiganya &ge; 0, harga bayangan jam tukang tetap 350/3! Latihan: tulis sistem serupa untuk perubahan jam finishing &Delta;b<sub>3</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada perubahan satu ruas kanan b<sub>i</sub> pada satu waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti teknis dari evaluasi lembur di Kajian Kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bauran produksi x<sub>B</sub> tetap tidak berubah saat b<sub>i</sub> berubah di dalam selang (padahal x<sub>B</sub> bergerak linier, hanya basisnya yang tetap!).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung selang kelayakan b<sub>i</sub> untuk kendala AKTIF</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas dan batas bawah &Delta;b<sub>i</sub> dari sistem ketaksamaan x<sub>B</sub> + &Delta;b<sub>i</sub>(B<sup>-1</sup>)<sub>:,i</sub> &ge; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung selang [b<sub>i,min</sub>, b<sub>i,maks</sub>] dari tabel akhir Simplex secara tepat (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap baris r: jika koefisien d<sub>ri</sub> &gt; 0 memberi batas bawah &Delta;b<sub>i</sub> &ge; -RHS<sub>r</sub> / d<sub>ri</sub>.</li>
    <li>Jika koefisien d<sub>ri</sub> &lt; 0 memberi batas atas &Delta;b<sub>i</sub> &le; -RHS<sub>r</sub> / d<sub>ri</sub>.</li>
    <li>Jika d<sub>ri</sub> = 0, baris tersebut tidak membatasi &Delta;b<sub>i</sub>.</li>
    <li>Ubah &Delta;b<sub>i</sub> ke selang b<sub>i</sub> asli dengan menambahkan b<sub>i</sub><sup>lama</sup>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas &Delta;b<sub>i</sub>: max<sub>r: d<sub>ri</sub>&gt;0</sub> (-RHS<sub>r</sub>/d<sub>ri</sub>) &le; &Delta;b<sub>i</sub> &le; min<sub>r: d<sub>ri</sub>&lt;0</sub> (-RHS<sub>r</sub>/d<sub>ri</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin kolom RHS dan kolom s<sub>i</sub> tabel optimal berdampingan, lalu hitung -RHS<sub>r</sub> / d<sub>ri</sub> untuk setiap d<sub>ri</sub> &ne; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, untuk b<sub>2</sub> = 120 (tukang): s<sub>1</sub> (30, -1/3) memberi batas atas +90; x<sub>2</sub> (50, +2/3) memberi batas bawah -75; x<sub>3</sub> (20, -1/3) memberi batas atas +60. Ambil irisan terketat: -75 &le; &Delta;b<sub>2</sub> &le; 60, sehingga selang jam tukang adalah [45, 180] jam! Latihan: hitung selang b<sub>3</sub> (finishing = 90) model mebel (kunci: [60, 180]).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk kendala aktif (kolom slack nonbasis).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rumus utama yang dipakai kembali di Bab 10, Bab 15, dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi RHS dengan d<sub>ri</sub> tanpa tanda negatif sehingga batas bawah dan atas tertukar.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung selang kelayakan b<sub>i</sub> untuk kendala LONGGAR</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara paling cepat menentukan selang ruas kanan bila sumber daya tersebut masih bersisa (slack &gt; 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menulis selang [b<sub>i</sub> - s<sub>i</sub>*, +&infin;) langsung tanpa menghitung pecahan (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika kendala kapasitas ke-i longgar dengan sisa s<sub>i</sub>* &gt; 0, menambah b<sub>i</sub> tanpa batas tetap layak.</li>
    <li>Batas atas selang ruas kanan kendala longgar selalu +&infin;.</li>
    <li>Batas bawah adalah kapasitas terpakai saat ini: b<sub>i</sub> - s<sub>i</sub>*.</li>
    <li>Di sepanjang seluruh selang tersebut, baik x* maupun Z* tidak berubah sama sekali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kendala kapasitas &le; yang longgar (s<sub>i</sub>* &gt; 0 di VB): b<sub>i</sub> - s<sub>i</sub>* &le; b<sub>i</sub><sup>baru</sup> &lt; +&infin;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup kurangkan nilai slack s<sub>i</sub>* dari b<sub>i</sub> untuk batas bawah, dan tulis &infin; untuk batas atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, kayu (b<sub>1</sub> = 100) bersisa s<sub>1</sub>* = 30 satuan. Jadi selang kelayakan kayu adalah [70, +&infin;). Pada model Wyndor, kendala 1 (b<sub>1</sub> = 4) bersisa s<sub>1</sub>* = 2 sehingga selangnya [2, +&infin;). Latihan: tentukan batas bawah kapasitas bila b<sub>i</sub> = 250 dan s<sub>i</sub>* = 45.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kendala kapasitas &le;; untuk kendala kebutuhan &ge; bersurplus berlaku (-&infin;, b<sub>i</sub> + e<sub>i</sub>*].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kasus kendala aktif dari subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis batas atas +&infin; pada kendala &ge; bersurplus (seharusnya batas bawah -&infin;!).</p>
  </details>

  <details>
  <summary><h3>D. Menghitung nilai Z* baru dan solusi x<sub>B</sub> baru di dalam selang</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan harga bayangan y<sub>i</sub>* dengan vektor kolom B<sup>-1</sup> untuk memperbarui laba dan bauran produksi tanpa iterasi ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung nilai x<sub>B</sub><sup>baru</sup> dan Z*<sup>baru</sup> untuk sembarang b<sub>i</sub> valid (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan laba: Z*<sub>baru</sub> = Z*<sub>lama</sub> + y<sub>i</sub>* &middot; &Delta;b<sub>i</sub>.</li>
    <li>Perubahan solusi basis: x<sub>B</sub><sup>baru</sup> = x<sub>B</sub><sup>lama</sup> + (kolom s<sub>i</sub>) &middot; &Delta;b<sub>i</sub>.</li>
    <li>Cek hasil dengan substitusi langsung x<sub>B</sub><sup>baru</sup> ke fungsi tujuan asli.</li>
    <li>Cocok untuk simulasi skenario cepat di depan rapat manajemen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama &Delta;b<sub>i</sub> dalam selang: Z*<sub>baru</sub> = Z*<sub>lama</sub> + y<sub>i</sub>*&Delta;b<sub>i</sub> dan x<sub>B</sub><sup>baru</sup> = x<sub>B</sub><sup>lama</sup> + d<sub>:,i</sub>&Delta;b<sub>i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan &Delta;b<sub>i</sub> berada dalam selang Bab 7B terlebih dahulu sebelum memakai kedua rumus ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, bila jam tukang ditambah +30 jam (b<sub>2</sub>: 120 &rarr; 150, masih di dalam [45, 180]): s<sub>1</sub> = 30 - 10 = 20, x<sub>2</sub> = 50 + 20 = 70 kursi, x<sub>3</sub> = 20 - 10 = 10 rak, dan Z* = 20.000 + 30(350/3) = 23.500 ribu rupiah! Latihan: hitung (s<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>) dan Z* pada b<sub>2</sub> = 180 (+60 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila &Delta;b<sub>i</sub> keluar dari selang kelayakan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis skenario Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung Z*<sub>baru</sub> dengan harga bayangan saat &Delta;b<sub>i</sub> sudah melampaui batas atas selang.</p>
  </details>

  <details>
  <summary><h3>E. Aturan 100% untuk perubahan serentak ruas kanan b<sub>i</sub></h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan praktis 100% ke perubahan simultan dua atau lebih kapasitas sumber daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menilai apakah perubahan b<sub>1</sub> dan b<sub>2</sub> serentak menjaga kevalidan seluruh harga bayangan (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung fraksi |&Delta;b<sub>i</sub>| / (batas perubahan maksimum ke arah itu) untuk setiap b<sub>i</sub> yang berubah.</li>
    <li>Jumlahkan seluruh fraksi tersebut.</li>
    <li>Jika jumlah &le; 100%, basis optimal dan seluruh harga bayangan y<sub>i</sub>* dijamin tetap valid.</li>
    <li>Perubahan total Z* = &sum; y<sub>i</sub>* &middot; &Delta;b<sub>i</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan 100% RHS: &sum;<sub>i</sub> (|&Delta;b<sub>i</sub>| / Allowable<sub>i</sub>) &le; 1 &rArr; Z*<sub>baru</sub> = Z*<sub>lama</sub> + &sum; y<sub>i</sub>*&Delta;b<sub>i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji 100% sebelum menjumlahkan dua kenaikan kapasitas secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (b<sub>1</sub>=100 selang [40, 160], b<sub>2</sub>=80 selang [50, 200]): jika kulit naik +15 (15/60 = 25%) dan jahit naik +30 (30/120 = 25%), totalnya 50% &le; 100%. Maka keduanya valid serentak dan &Delta;Z = 15(80/3) + 30(20/3) = 400 + 200 = 600 ribu rupiah (Z baru = 3.800)! Latihan: uji bila kulit naik +40 dan jahit turun -20.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan syarat cukup (bukan syarat perlu).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi paralelisme dengan Aturan 100% koefisien tujuan di Bab 6E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kenaikan dua kapasitas secara serentak selalu sah dijumlahkan tanpa menguji aturan 100%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Selang perubahan koefisien kendala</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dampak perubahan koefisien teknis a<sub>ij</sub> (efisiensi pemakaian sumber daya per unit produk), baik untuk variabel nonbasis maupun variabel basis.</p>

  <details>
  <summary><h3>A. Perubahan koefisien teknis a<sub>ij</sub> untuk variabel NONBASIS</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah perbaikan efisiensi teknologi pada produk yang saat ini tidak dibuat dapat membuatnya masuk ke solusi optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menguji apakah kolom nonbasis x<sub>j</sub> baru tetap ber-reduced cost nonnegatif menggunakan harga bayangan y* (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk variabel nonbasis x<sub>j</sub>, nilai reduced cost barunya dihitung langsung dari dual: z<sub>j</sub><sup>baru</sup> = (a<sub>j</sub><sup>baru</sup>)<sup>T</sup>y* - c<sub>j</sub>.</li>
    <li>Syarat tetap optimal (x<sub>j</sub> tetap 0): z<sub>j</sub><sup>baru</sup> &ge; 0.</li>
    <li>Jika z<sub>j</sub><sup>baru</sup> &lt; 0, produk tersebut kini menguntungkan untuk diproduksi dan perlu satu iterasi pivot.</li>
    <li>Tidak memengaruhi kelayakan RHS karena x<sub>j</sub> = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk variabel nonbasis x<sub>j</sub>: basis tetap optimal selama &sum;<sub>i=1..m</sub> a<sub>ij</sub><sup>baru</sup> y<sub>i</sub>* &ge; c<sub>j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kolom koefisien teknologi baru a<sub>j</sub><sup>baru</sup> dengan vektor harga bayangan y*, lalu bandingkan dengan laba c<sub>j</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (meja x<sub>1</sub> nonbasis, c<sub>1</sub> = 400, y* = (0, 350/3, 200/3)), kebutuhan semula (2, 3, 1) memberi nilai sumber daya 1.250/3 (&approx;416,67 &ge; 400). Jika proses baru menghemat jam tukang dari 3 menjadi 2,5 jam (2; 2,5; 1), nilainya turun menjadi 2,5(350/3)+200/3 = 1.075/3 &approx; 358,33 (&lt; 400)! Meja kini menguntungkan untuk diproduksi. Latihan: berapa batas maksimum jam tukang meja agar tetap tidak diproduksi?</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perubahan kolom nonbasis yang analisisnya sangat bersih.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung syarat kelayakan dual Bab 2–3 ke perubahan efisiensi produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa menghemat pemakaian kayu (y<sub>1</sub>*=0) sama sekali tidak membantu meja menjadi layak produksi.</p>
  </details>

  <details>
  <summary><h3>B. Menambahkan produk baru ke dalam model yang sudah optimal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip yang persis sama dengan subbab A untuk menilai apakah satu jenis produk baru layak diproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyaring ide produk baru hanya dengan perkalian titik a<sub>baru</sub><sup>T</sup>y* vs c<sub>baru</sub> (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Produk baru awalnya dapat dianggap sebagai variabel nonbasis bernilai 0.</li>
    <li>Hitung biaya peluang sumber daya yang dimakannya: y<sub>1</sub>*a<sub>1</sub> + y<sub>2</sub>*a<sub>2</sub> + ... + y<sub>m</sub>*a<sub>m</sub>.</li>
    <li>Bandingkan dengan laba produk baru c<sub>baru</sub>.</li>
    <li>Jika c<sub>baru</sub> &gt; a<sub>baru</sub><sup>T</sup>y*, produk baru layak diproduksi (memperbesar Z*).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk baru layak masuk basis jika dan hanya jika c<sub>baru</sub> - a<sub>baru</sub><sup>T</sup>y* &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kebutuhan sumber daya produk baru dengan harga bayangan masing-masing, jumlahkan, lalu bandingkan dengan taksiran laba per unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bengkel mebel mempertimbangkan produk baru 'Bangku' dengan laba Rp200.000/unit, memakai 1 kayu, 1 jam tukang, dan 1 jam finishing. Biaya peluang sumber dayanya = 1(0) + 1(350/3) + 1(200/3) = 550/3 &approx; Rp183.333. Karena laba Rp200.000 &gt; Rp183.333, Bangku layak diproduksi! Latihan: evaluasi 'Lemari kecil' berlaba Rp300.000 dengan kebutuhan (2 kayu, 2 tukang, 2 finishing).</p>
  <h4>Batas Cakupan</h4>
  <p>Tahap penyaringan awal; jumlah unit optimal dihitung dengan memasukkan kolom ke tabel Simplex.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan penuh informasi dual dari Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima setiap produk baru yang berlaba positif tanpa menghitung nilai peluang sumber daya langka yang dipakainya.</p>
  </details>

  <details>
  <summary><h3>C. Dampak perubahan koefisien teknis a<sub>ij</sub> pada variabel BASIS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa perubahan efisiensi pada produk yang sedang diproduksi (variabel basis) jauh lebih rumit daripada nonbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik memahami bahwa mengubah a<sub>ij</sub> di dalam matriks basis B dapat memengaruhi kelayakan maupun keoptimalan sekaligus (Vanderbei, 2001, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien a<sub>ij</sub> untuk variabel basis berada langsung di dalam matriks B.</li>
    <li>Mengubah B mengubah B<sup>-1</sup>, sehingga memengaruhi nilai RHS baru (x<sub>B</sub>) sekaligus nilai baris Z (y*).</li>
    <li>Tidak dapat dinilai hanya dengan rumus sederhana satu baris.</li>
    <li>Untuk model kecil, pendekatan paling aman dan bebas galat adalah menyelesaikan ulang tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila a<sub>ij</sub> untuk x<sub>j</sub> &isin; VB berubah menjadi a<sub>ij</sub> + &Delta;, matriks basis baru B<sub>baru</sub> = B + &Delta;e<sub>i</sub>e<sub>k</sub><sup>T</sup> mengubah sekaligus B<sup>-1</sup>b dan c<sub>B</sub><sup>T</sup>B<sup>-1</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dulu apakah variabel tersebut masuk VB; jika ya, hitung ulang solusi dengan B<sub>baru</sub> atau perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, kursi (x<sub>2</sub> = 50) sedang berada di basis. Jika jumlah jam tukang per kursi membaik dari 2 menjadi 1,8 jam, baik jumlah kursi/rak optimum maupun harga bayangan jam tukang keduanya berubah. Latihan: bedakan kompleksitas perubahan jam tukang pada meja (nonbasis) vs pada kursi (basis).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual tanpa penurunan formula Sherman-Morrison.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan mengapa laporan sensitivitas perangkat lunak tidak langsung mencetak selang a<sub>ij</sub> basis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus nonbasis (a<sup>T</sup>y* &ge; c) untuk variabel yang sedang berada di dalam basis.</p>
  </details>

  <details>
  <summary><h3>D. Menambahkan kendala baru pada solusi yang sudah optimal</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah suatu aturan atau batas baru langsung terpenuhi oleh solusi saat ini atau memaksa perhitungan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi dampak kendala tambahan dengan substitusi langsung terlebih dahulu (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: substitusikan x* optimal saat ini ke dalam kendala baru.</li>
    <li>Jika terpenuhi, kendala baru bersifat redundan dan solusi lama x*, Z* tetap optimal!</li>
    <li>Jika dilanggar, solusi lama tidak lagi layak; tambahkan kendala dan selesaikan ulang (dengan dual Simplex atau perangkat lunak).</li>
    <li>Menambahkan kendala yang dilanggar tidak pernah menaikkan nilai Z* maksimisasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika x* memenuhi a<sub>m+1</sub><sup>T</sup>x* &le; b<sub>m+1</sub>, maka x* tetap optimal tanpa perubahan apa pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji substitusi titik x* ke kendala baru sebelum melakukan perubahan tabel apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (40 kerja, 20 santai, Z=3.200), jika muncul batas permintaan santai x<sub>2</sub> &le; 25, substitusi memberi 20 &le; 25 (terpenuhi!), maka solusi tidak berubah. Sebaliknya, bila muncul batas kerja x<sub>1</sub> &le; 35, substitusi memberi 40 &gt; 35 (dilanggar), sehingga optimum turun seperti pada Buku 16 Bab 18F. Latihan: uji kendala x<sub>2</sub> + x<sub>3</sub> &le; 80 pada model mebel (0, 50, 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyaringan cepat sebelum optimasi ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan wawasan kendala redundan Buku 16 dengan analisis pasca-optimal Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengulang seluruh iterasi Simplex padahal kendala baru sebenarnya sudah dipenuhi oleh x*.</p>
  </details>

  <details>
  <summary><h3>E. Menilai selang efisiensi a<sub>ij</sub> nonbasis secara aljabar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas bawah atau atas efisiensi satu koefisien a<sub>ij</sub> nonbasis agar tetap tidak masuk basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung tepat berapa persen penghematan satu sumber daya yang memicu produk nonbasis masuk ke produksi (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahan seluruh koefisien lain tetap, ubah hanya a<sub>ij</sub> menjadi a<sub>ij</sub><sup>baru</sup>.</li>
    <li>Selesaikan ketaksamaan y<sub>i</sub>*a<sub>ij</sub><sup>baru</sup> + &sum;<sub>r&ne;i</sub> y<sub>r</sub>*a<sub>rj</sub> &ge; c<sub>j</sub>.</li>
    <li>Jika y<sub>i</sub>* = 0, koefisien tersebut tidak punya pengaruh (rentang (-&infin;, +&infin;)).</li>
    <li>Sangat berguna sebagai target efisiensi tim teknik/rekayasa produk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a<sub>ij</sub> nonbasis dengan y<sub>i</sub>* &gt; 0: a<sub>ij</sub><sup>baru</sup> &ge; a<sub>ij</sub><sup>lama</sup> - z<sub>j</sub> / y<sub>i</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi reduced cost z<sub>j</sub> dengan harga bayangan y<sub>i</sub>* untuk mengetahui penghematan maksimum sebelum produk mulai layak dibuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (meja x<sub>1</sub> nonbasis, z<sub>1</sub> = 50/3, tukang y<sub>2</sub>* = 350/3): penghematan jam tukang maksimum agar meja tetap 0 adalah (50/3) / (350/3) = 1/7 &approx; 0,143 jam. Jadi meja tetap tidak dibuat selama a<sub>21</sub> &ge; 3 - 1/7 = 20/7 &approx; 2,86 jam/meja! Jika tim teknik berhasil menekan jam tukang meja ke 2,5 jam, meja mulai layak diproduksi. Latihan: hitung batas bawah jam finishing meja (a<sub>31</sub> = 1, y<sub>3</sub>* = 200/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk satu koefisien teknis pada kolom nonbasis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebelum merangkum analisis kepekaan terpadu di Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi z<sub>j</sub> dengan y<sub>i</sub>* sehingga menganggap penghematan jam tukang sebesar 50/3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Analisis kepekaan sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan konsep selang c<sub>j</sub> dan b<sub>i</sub> dalam bentuk pertanyaan praktis 'bagaimana-jika' (what-if analysis) sehari-hari untuk bisnis kecil hingga menengah.</p>

  <details>
  <summary><h3>A. Pola lima pertanyaan 'bagaimana-jika' yang paling sering diajukan</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan pertanyaan bisnis nyata ke dalam jenis analisis sensitivitas yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memetakan pertanyaan manajerial ke prosedur analisis sensitivitas yang sesuai (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'Jika harga jual produk X turun 10%, apakah jadwal berubah?' &rarr; uji selang c<sub>j</sub> basis.</li>
    <li>'Jika produk Y naik laba Rp20.000, apakah mulai dibuat?' &rarr; uji reduced cost c<sub>j</sub> nonbasis.</li>
    <li>'Jika mesin rusak dan jam kerja berkurang 10 jam, berapa rugi kita?' &rarr; uji selang b<sub>i</sub>.</li>
    <li>'Jika pemasok menawarkan bahan ekstra dengan harga lebih mahal, boleh dibeli?' &rarr; uji y<sub>i</sub>*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pertanyaan how-if diuji terlebih dahulu apakah termasuk perubahan c<sub>j</sub>, b<sub>i</sub>, a<sub>ij</sub>, atau penambahan kendala/produk baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan pertanyaan dalam satu kata ('c', 'b', 'a', atau 'baru') sebelum memilih rumus dari Bab 6–8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Manajer bertanya: 'Seberapa besar laba rak (x<sub>3</sub>) boleh turun sebelum kami berhenti memproduksinya?' Ini termasuk perubahan c<sub>3</sub> variabel basis! Mengacu model mebel (Bab 6C), rak tetap diproduksi selama berada di dalam selang c<sub>3</sub>. Latihan: klasifikasikan pertanyaan 'Apakah layak menambah 10 jam finishing dengan sewa Rp50.000/jam?'</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemetaan pertanyaan sebelum kalkulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis praktis dari Bab 4 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung harga bayangan padahal yang ditanyakan adalah perubahan harga jual produk.</p>
  </details>

  <details>
  <summary><h3>B. Mengukur dampak perubahan persentase kecil pada parameter utama</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kepekaan relatif nilai Z* terhadap perubahan +1% pada masing-masing harga jual maupun kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali parameter mana yang paling menentukan naik-turunnya laba total (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah satu parameter sebesar +1% (atau -1%) dari nilai dasar.</li>
    <li>Hitung perubahan absolut &Delta;Z* lalu nyatakan dalam persentase &Delta;Z* / Z*.</li>
    <li>Parameter dengan persentase dampak terbesar disebut parameter paling sensitif.</li>
    <li>Perhatian pengawasan manajemen wajib difokuskan pada parameter paling sensitif tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elastisitas nilai tujuan terhadap b<sub>i</sub>: E<sub>b<sub>i</sub></sub> = (y<sub>i</sub>* &middot; b<sub>i</sub>) / Z*. Terhadap c<sub>j</sub>: E<sub>c<sub>j</sub></sub> = (c<sub>j</sub> &middot; x<sub>j</sub>*) / Z*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio kontribusi masing-masing sumber daya b<sub>i</sub>y<sub>i</sub>*/Z* (jumlah seluruhnya selalu tepat 100% menurut dualitas kuat!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (Z* = 20.000): kontribusi kayu = 100(0)/20.000 = 0%, kontribusi tukang = 120(350/3)/20.000 = 14.000/20.000 = 70%, kontribusi finishing = 90(200/3)/20.000 = 6.000/20.000 = 30%. Artinya perubahan 1% jam tukang mengubah laba 0,70%, jauh lebih sensitif dari finishing (0,30%)! Latihan: hitung porsi kontribusi kulit vs jahit pada model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku secara lokal selama parameter tetap di dalam selang.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi elegan dari teorema dualitas kuat Bab 3B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahan baku paling mahal pasti paling sensitif padahal bisa jadi bersisa.</p>
  </details>

  <details>
  <summary><h3>C. Mengidentifikasi parameter kokoh (robust) vs parameter rentan (fragile)</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan koefisien model berdasarkan lebar selang perubahannya relatif terhadap nilai saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menandai estimasi data yang perlu dipantau ketat karena selangnya sempit (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang lebar (misalnya &gt;&plusmn;25%): rencana produksi sangat kokoh terhadap ketidakpastian data.</li>
    <li>Selang sempit (misalnya &lt;&plusmn;5%): rencana produksi rentan berubah jika taksiran meleset sedikit.</li>
    <li>Parameter rentan wajib diverifikasi ulang dengan data lapangan paling akurat.</li>
    <li>Selang sangat sempit untuk c<sub>1</sub> nonbasis memberi sinyal peluang besar untuk sedikit menaikkan harga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin keamanan relatif ke arah naik/turun = (Batas - Nilai Saat Ini) / Nilai Saat Ini &times; 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah batas bawah dan batas atas selang menjadi persentase simpangan dari nilai saat ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, laba kursi (c<sub>2</sub> = 300) memiliki batas atas 310 (margin naik hanya +3,3%, rentan!) namun batas bawah 100 (margin turun -66,7%, sangat kokoh!). Artinya sedikit kenaikan harga kursi (+3,5%) sudah cukup mengubah bauran produksi optimal! Latihan: hitung margin keamanan naik dan turun c<sub>1</sub> = 60 pada model sepatu (selang [20, 80]).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis satu arah tanpa memodelkan distribusi peluang acak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keluaran angka selang Bab 6–7 dengan manajemen risiko operasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat lebar total selang tanpa memperhatikan seberapa dekat nilai saat ini ke salah satu ujungnya.</p>
  </details>

  <details>
  <summary><h3>D. Memahami perilaku solusi saat parameter tepat di batas ujung selang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan situasi transisi ketika perubahan &Delta;c<sub>j</sub> atau &Delta;b<sub>i</sub> tepat menyentuh batas bawah atau batas atas selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan apa yang terjadi tepat di titik ujung selang optimalitas dan selang kelayakan (Vanderbei, 2001, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tepat di ujung selang c<sub>j</sub>: muncul kasus banyak penyelesaian optimum (dua titik sudut sama-sama optimum).</li>
    <li>Tepat di ujung selang b<sub>i</sub>: satu variabel basis turun menyentuh 0 (terjadi degenerasi pada sudut pertemuan baru).</li>
    <li>Di luar ujung selang b<sub>i</sub>: nilai harga bayangan berganti ke kemiringan segmen berikutnya.</li>
    <li>Di luar ujung selang c<sub>j</sub>: satu variabel nonbasis menggantikan variabel basis lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik ujung selang c<sub>j</sub> adalah titik terjadinya multiple optimal solutions; titik ujung selang b<sub>i</sub> adalah titik pergantian basis (breakpoint fungsi Z*(b<sub>i</sub>)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan satu garis bilangan sederhana dengan tanda batas kiri dan kanan serta catatan kondisi di titik batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (c<sub>2</sub>=40 tetap, selang c<sub>1</sub> = [20, 80]), tepat di c<sub>1</sub> = 80 rasio c<sub>1</sub>/c<sub>2</sub> = 2 tepat sejajar kendala kulit 2x<sub>1</sub>+x<sub>2</sub>=100, sehingga sudut (40, 20) dan (50, 0) sama-sama optimal dengan Z = 4.000! Latihan: cek nilai produksi (s<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>) model mebel tepat di batas atas b<sub>2</sub> = 180 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan tabel pivot lanjutan di luar ujung selang (dual Simplex).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan wawasan kasus khusus Buku 16 dengan analisis sensitivitas Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pada batas ujung selang solusi langsung menjadi tidak layak.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa singkat sebelum menjawab pertanyaan what-if</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan alur kerja empat langkah agar tidak melompat langsung ke rumus yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjawab pertanyaan sensitivitas sederhana secara rapi dan bebas kesalahan konsep (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: apakah hanya satu parameter yang berubah, atau lebih dari satu?</li>
    <li>Langkah 2: apakah perubahan masih berada di dalam selang valid (atau &le;100%)?</li>
    <li>Langkah 3: apakah yang diminta perubahan bauran x*, nilai Z*, atau keduanya?</li>
    <li>Langkah 4: apakah hasilnya perlu ditulis ulang dengan satuan dan catatan asumsi?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kevalidan rumus sensitivitas linier menuntut verifikasi prasyarat selang sebelum angka akhir dikalikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan selalu kalimat 'Karena [nilai baru] masih berada di dalam selang [min, maks], maka...' di awal jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika diminta dampak kenaikan laba sepatu kerja dari 60 menjadi 70 ribu rupiah: (1) satu parameter c<sub>1</sub> basis; (2) 70 &isin; [20, 80], valid!; (3) bauran tetap (40, 20), Z* naik +10(40) = +400 ribu menjadi Rp3.600.000. Latihan: jalankan empat langkah ini untuk perubahan b<sub>1</sub> sepatu dari 100 menjadi 130.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 dan menyiapkan format terstruktur Tabel Kepekaan di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman kerja cepat sebelum membaca format baku laporan di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan &Delta;b dengan y* tanpa mengecek apakah b<sub>baru</sub> masih berada dalam selang valid.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel kepekaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membakukan cara membaca dan menyusun Tabel Kepekaan (Sensitivity Report) dua blok (Variabel Keputusan dan Kendala) yang umum dihasilkan Excel Solver maupun perangkat lunak optimasi.</p>

  <details>
  <summary><h3>A. Struktur standar blok pertama: Variabel Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan enam kolom wajib pada blok Variabel Keputusan dalam laporan kepekaan modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca arti tiap kolom blok Variabel Keputusan dengan tepat (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nama Variabel dan Nilai Akhir (Final Value = x<sub>j</sub>*).</li>
    <li>Reduced Cost (z<sub>j</sub>): 0 untuk variabel basis, positif untuk variabel nonbasis maksimisasi.</li>
    <li>Koefisien Tujuan Saat Ini (Objective Coefficient = c<sub>j</sub>).</li>
    <li>Allowable Increase dan Allowable Decrease (kenaikan dan penurunan maksimum agar basis tetap).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang Optimalitas c<sub>j</sub> = [c<sub>j</sub> - Allowable Decrease, c<sub>j</sub> + Allowable Increase].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas bawah dengan mengurangkan Allowable Decrease dan batas atas dengan menambahkan Allowable Increase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model mebel, baris kursi (x<sub>2</sub>) terbaca: Final Value = 50, Reduced Cost = 0, Coeff = 300, Allowable Increase = 10, Allowable Decrease = 200. Jadi selang c<sub>2</sub> = [100, 310]. Baris meja (x<sub>1</sub>): Final Value = 0, Reduced Cost = 50/3 (&approx;16,67), Coeff = 400, Allowable Increase = 50/3 (&approx;16,67) dan Allowable Decrease = 1E+30 (tidak terbatas). Latihan: susun baris lengkap untuk rak (x<sub>3</sub>).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi tanda positif pada Excel Solver (Reduced Cost = 0 atau negatif untuk maks; di sini pakai besarnya penalti).</p>
  <h4>Keterkaitan</h4>
  <p>Menstandarkan penyajian seluruh hasil Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kolom Allowable Increase dan Allowable Decrease pada variabel nonbasis x<sub>1</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Struktur standar blok kedua: Kendala</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kolom utama pada blok Kendala (Constraints) dalam laporan kepekaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca Shadow Price, RHS, Allowable Increase, dan Allowable Decrease untuk setiap kendala (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai Akhir Terpakai (LHS pada x*) dan Nilai RHS Saat Ini (b<sub>i</sub>).</li>
    <li>Shadow Price (y<sub>i</sub>*): 0 bila kendala longgar, positif bila kendala &le; aktif.</li>
    <li>Allowable Increase dan Allowable Decrease untuk b<sub>i</sub>.</li>
    <li>Selisih (RHS - Final Value) adalah besarnya slack untuk kendala &le;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang Kelayakan b<sub>i</sub> = [b<sub>i</sub> - Allowable Decrease, b<sub>i</sub> + Allowable Increase].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah Final Value = RHS; jika sama berarti aktif (bottleneck), jika lebih kecil berarti longgar dengan Shadow Price 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model mebel: Kayu (Final 70, Shadow 0, RHS 100, Inc +&infin;, Dec 30 &rarr; selang [70, +&infin;)); Tukang (Final 120, Shadow 350/3, RHS 120, Inc 60, Dec 75 &rarr; selang [45, 180]); Finishing (Final 90, Shadow 200/3, RHS 90, Inc 90, Dec 30 &rarr; selang [60, 180]). Latihan: susun tabel dua baris blok kendala untuk model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup contoh tangkapan layar aplikasi berlisensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menstandarkan seluruh hasil Bab 4, Bab 5, dan Bab 7 ke dalam satu format pelaporan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kolom Final Value blok Kendala sebagai nilai sisa (slack), padahal Final Value adalah jumlah terpakai (LHS).</p>
  </details>

  <details>
  <summary><h3>C. Cara menulis nilai tak hingga (1E+30) dan tanda nol pada tabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konvensi notasi 'tak terbatas' pada laporan perangkat lunak optimasi dan artinya secara bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menafsirkan angka sangat besar seperti 1E+30 sebagai 'tanpa batas' (+&infin; atau -&infin;) (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perangkat lunak tidak menulis simbol &infin;, melainkan 1E+30 atau &lsquo;inf&rsquo;.</li>
    <li>Allowable Increase = &infin; pada kendala &le; longgar berarti menambah bahan berapa pun tidak mengubah solusi.</li>
    <li>Allowable Decrease = &infin; pada x<sub>j</sub> nonbasis berarti menurunkan labanya berapa pun tetap tidak diproduksi.</li>
    <li>Pada penyajian manusia, selalu tulis simbol +&infin; atau 'tidak terbatas'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol 1E+30 pada kolom Allowable Increase/Decrease merepresentasikan +&infin;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti 1E+30 dengan 'tidak terbatas (&infin;)' saat menyalin tabel ke dalam laporan manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kendala kayu model mebel, Allowable Increase = &infin; berarti menambah kayu menjadi 150, 500, atau 10.000 satuan tetap menghasilkan sisa berlebih dengan laba tetap Rp20.000.000. Latihan: sebutkan arti Allowable Decrease = &infin; pada laba meja x<sub>1</sub> (nonbasis).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan laporan teks/spreadsheet.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kebingungan teknis saat pembaca mempraktikkan soal di komputer.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan kepada direktur bahwa 'kayu boleh ditambah sampai 10 pangkat 30 unit'.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun tabel kepekaan model sepatu secara lengkap dari nol</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan penyusunan kedua blok tabel kepekaan dari hasil tabel akhir Simplex model sepatu tanpa perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengisi sendiri seluruh kolom blok Variabel Keputusan dan Kendala dari satu tabel akhir Simplex (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil x* = (40, 20), s* = (0, 0), Z* = 3.200.</li>
    <li>Ambil Reduced Cost (0, 0) dan Shadow Price (80/3, 20/3).</li>
    <li>Isi Allowable Increase/Decrease c<sub>1</sub> (+20, -40) dan c<sub>2</sub> (+80, -10).</li>
    <li>Isi Allowable Increase/Decrease b<sub>1</sub> (+60, -60) dan b<sub>2</sub> (+120, -30).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh angka dalam Tabel Kepekaan berasal murni dari tabel optimal akhir Simplex (c<sub>j</sub>, b<sub>i</sub>, B<sup>-1</sup>, dan baris Z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar kerja kosong 2 blok dan isi satu per satu merujuk hasil Python/perhitungan Bab 6 dan Bab 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada blok Kendala sepatu: Kulit (Final 100, Shadow 80/3, RHS 100, Inc 60, Dec 60) dan Jahit (Final 80, Shadow 20/3, RHS 80, Inc 120, Dec 30). Dari sini langsung terbaca bahwa kulit punya rentang [40, 160] dan jahit [50, 200]. Latihan: verifikasi bahwa 40 + (2/3)(60) = 80 dan 20 - (1/3)(60) = 0 pada batas atas kulit.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan model sepatu sebagai latihan penyusunan tabel mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman terpadu dari Bab 4 sampai Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi batas atas b<sub>1</sub> dan b<sub>2</sub> terhadap kedua variabel basis x<sub>1</sub> dan x<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kejanggalan degenerasi pada tabel kepekaan</h3></summary>
  <p><strong>Catatan:</strong> Memberi catatan peringatan singkat ketika salah satu Allowable Increase atau Decrease bernilai tepat nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali tanda degenerasi atau banyak penyelesaian dari angka 0 pada kolom Allowable (Vanderbei, 2001, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika Allowable Decrease/Increase = 0 pada blok Variabel Keputusan, kemungkinan ada banyak penyelesaian optimum.</li>
    <li>Jika Allowable Decrease/Increase = 0 pada blok Kendala, terjadi degenerasi primal (ada variabel basis = 0).</li>
    <li>Pada kasus degenerasi, harga bayangan mungkin tidak simetris untuk arah naik vs turun.</li>
    <li>Bila melihat angka 0, jangan pakai harga bayangan secara membabi buta; cek ulang model.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Allowable = 0 pada baris kendala menandakan RHS tepat berada di titik pergantian basis (degenerasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari setiap angka 0 di kolom Allowable dan beri catatan kaki 'Waspada degenerasi / solusi alternatif'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu tabel kepekaan menampilkan Allowable Increase = 0 pada jam tukang, menaikkan jam tukang sedikit saja bisa langsung memicu perubahan basis sehingga nilai Shadow Price saat ini mungkin tidak berlaku ke arah kenaikan. Latihan: bedakan arti 'Reduced Cost = 0 pada variabel basis' dengan 'Allowable Increase = 0 pada variabel nonbasis'.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan praktis agar pembaca tidak terjebak angka nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum masuk ke interpretasi manajemen di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan model error ketika menjumpai angka 0 pada kolom Allowable.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Menafsirkan hasil dual bagi manajemen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan angka-angka teknis dualitas, harga bayangan, reduced cost, dan selang kepekaan ke dalam rekomendasi keputusan yang ringkas dan mudah dipahami eksekutif nonteknis.</p>

  <details>
  <summary><h3>A. Menyusun memo singkat harga bayangan bagi pemilik usaha</h3></summary>
  <p><strong>Catatan:</strong> Mengubah istilah dualitas teknis menjadi bahasa bisnis yang menyoroti mana sumber daya bernilai dan mana yang longgar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menulis rekomendasi tindakan berdasarkan peringkat harga bayangan dan selangnya (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari istilah teknis seperti 'dual', 'matriks B invers', atau 'variabel nonbasis'.</li>
    <li>Fokus pada tiga angka: sisa sumber daya, nilai tambah per unit, dan batas maksimum penambahan.</li>
    <li>Sertakan perbandingan terhadap biaya nyata (upah lembur atau harga beli bahan).</li>
    <li>Akhiri dengan tindakan jelas: tambah, pertahankan, atau kurangi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format memo keputusan: Temuan Sumber Daya &rarr; Nilai Marginal vs Biaya &rarr; Batas Aman &rarr; Rekomendasi Aksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kalimat aktif singkat dengan satuan rupiah lengkap (bukan ribu rupiah mentah tanpa keterangan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh memo bengkel mebel: 'Saat ini jam tukang dan finishing terpakai habis, sedangkan bahan kayu tersisa 30 satuan. Tambahan 1 jam tukang bernilai Rp116.667/jam (berlaku hingga +60 jam) sehingga lembur bertarif Rp80.000/jam sangat menguntungkan. Sebaliknya, pembelian kayu tambahan sebaiknya ditunda.' Latihan: tulis memo serupa untuk bengkel sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komunikasi hasil deterministik satu periode.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah hasil Bab 4, Bab 5, dan Bab 10 menjadi produk komunikasi kerja nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Melampirkan tabel Excel mentah kepada pemilik usaha tanpa menyertakan satu paragraf rekomendasi.</p>
  </details>

  <details>
  <summary><h3>B. Menilai penawaran kontrak baru memakai reduced cost</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan informasi reduced cost untuk memutuskan syarat harga minimum saat pelanggan menawar produk yang sedang tidak dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan kenaikan laba minimum agar sebuah produk nonbasis layak masuk jadwal produksi (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduced cost z<sub>j</sub> menunjukkan kekurangan laba per unit agar produk j mulai bersaing.</li>
    <li>Harga jual minimum baru = harga jual saat ini + z<sub>j</sub>.</li>
    <li>Alternatif lain: kurangi biaya produksi per unit sebesar minimal z<sub>j</sub>.</li>
    <li>Menolak pesanan khusus berharga di bawah ambang tersebut akan menjaga laba total.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Harga penawaran minimum produk nonbasis j: p<sub>min,j</sub> = p<sub>saat ini,j</sub> + z<sub>j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan langsung angka reduced cost ke harga jual saat ini untuk memperoleh batas bawah negosiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, meja (x<sub>1</sub>) tidak diproduksi dengan reduced cost Rp16.667/unit. Jika seorang pelanggan ingin memesan meja khusus dan bengkel menaikkan harga jual meja minimal Rp17.000/unit (atau menekan biaya bahan sebesar itu), barulah produksi meja mulai masuk akal! Latihan: hitung kenaikan harga minimum jika reduced cost suatu produk sebesar Rp45.000/unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis lokal sebelum kuantitas pesanan besar mengubah basis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan makna reduced cost dari Bab 6A dan Buku 17 Bab 17C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui pesanan meja pada harga diskon hanya karena laba per mejanya masih terlihat positif Rp350.000.</p>
  </details>

  <details>
  <summary><h3>C. Menetapkan anggaran pengawasan risiko dari selang kepekaan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan lebar Allowable Increase/Decrease untuk memprioritaskan data mana yang wajib diperiksa ulang sebelum eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengelompokkan parameter ke dalam prioritas pantau tinggi, sedang, dan rendah (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas tinggi: parameter ber-margin keamanan &lt; 10% (rentan mengubah jadwal).</li>
    <li>Prioritas sedang: margin 10% sampai 25%.</li>
    <li>Prioritas rendah: margin &gt; 25% atau kendala bersisa sangat banyak.</li>
    <li>Fokuskan waktu rapat dan survei pasar pada parameter prioritas tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor urgensi pemantauan meningkat tajam saat |Allowable| / |Nilai Saat Ini| mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung margin persen setiap variabel basis dan kendala aktif, lalu urutkan dari yang paling sempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, laba kursi (c<sub>2</sub>=300) punya margin naik hanya +3,3% (batas atas 310), sehingga menjadi prioritas pantau tertinggi! Sebaliknya, kapasitas kayu (b<sub>1</sub>=100, selang [70, &infin;)) punya margin aman 30% turun dan tak terbatas naik, sehingga prioritas pantau rendah. Latihan: tentukan prioritas pantau untuk kulit (selang [40, 160]) vs jahit (selang [50, 200]) pada model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan untuk alokasi waktu manajemen, bukan analisis statistik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep parameter rentan dari Bab 9C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang waktu mengaudit angka kendala longgar yang sebenarnya punya margin tak terbatas.</p>
  </details>

  <details>
  <summary><h3>D. Mengevaluasi nilai total sumber daya (akuntansi biaya internal)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan persamaan Z* = W* = &sum; b<sub>i</sub>y<sub>i</sub>* untuk memperlihatkan berapa persen nilai perusahaan disumbangkan oleh tiap sumber daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun rincian kontribusi nilai sumber daya internal bagi manajemen (Vanderbei, 2001, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap sumber daya menyumbang nilai internal b<sub>i</sub> &middot; y<sub>i</sub>*.</li>
    <li>Jumlah seluruh sumbangan selalu tepat sama dengan laba maksimum Z*.</li>
    <li>Sumber daya bersisa menyumbang nilai internal 0 (bukan tidak penting, tetapi tidak membatasi).</li>
    <li>Berguna sebagai bahan pertimbangan sewa mesin atau alokasi anggaran pemeliharaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi nilai internal: Z* = b<sub>1</sub>y<sub>1</sub>* + b<sub>2</sub>y<sub>2</sub>* + ... + b<sub>m</sub>y<sub>m</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan setiap b<sub>i</sub> dengan y<sub>i</sub>*, lalu hitung persentasenya terhadap Z*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (Z* = Rp3.200.000): kulit (100 &times; 80/3 = Rp2.666.667, porsi 83,3%) dan jam jahit (80 &times; 20/3 = Rp533.333, porsi 16,7%). Total tepat Rp3.200.000! Ini menegaskan bahwa kulit jauh lebih dominan membatasi bengkel sepatu dibanding jam jahit. Latihan: lakukan dekomposisi nilai internal untuk model Wyndor (b = (4, 12, 18), y* = (0, 3/2, 1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Didasarkan pada dualitas kuat; tidak menggantikan laporan akuntansi keuangan resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penerapan bisnis langsung dari Bab 3B dan Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira porsi 83,3% berarti biaya pembelian kulit adalah 83,3% dari total pengeluaran bengkel.</p>
  </details>

  <details>
  <summary><h3>E. Menyampaikan batasan asumsi sebelum keputusan dieksekusi</h3></summary>
  <p><strong>Catatan:</strong> Melatih disiplin mencantumkan tiga pengingat penting agar manajemen tidak menyalahgunakan angka sensitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun catatan kaki keterbatasan yang jelas pada setiap laporan sensitivitas (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi satu per satu (ceteris paribus): selang standar hanya berlaku jika parameter lain tidak ikut berubah.</li>
    <li>Asumsi linearitas: harga jual per unit dianggap tidak jatuh saat volume naik.</li>
    <li>Asumsi divisibilitas: solusi pecahan mungkin perlu dibulatkan dengan cek ulang kendala.</li>
    <li>Jika kondisi nyata melampaui selang, model wajib dihitung ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Angka sensitivitas adalah panduan keputusan lokal di sekitar titik optimum saat ini, bukan jaminan mutlak di luar selang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akhiri setiap memo sensitivitas dengan satu kotak singkat bertajuk 'Batasan Berlaku'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus bengkel mebel, catatan kaki wajib berbunyi: 'Nilai tambah lembur Rp116.667/jam berlaku maksimal sampai +60 jam lembur (total 180 jam tukang) dengan asumsi harga jual kursi dan rak tetap serta tidak ada perubahan kapasitas finishing.' Latihan: tulis catatan kaki serupa untuk rekomendasi kulit bengkel sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 sebelum merangkum kesalahan umum dualitas di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip pelaporan jujur pada Buku 16 Bab 16E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan batas atas lembur tanpa menyebutkan asumsi kapasitas sumber daya lain tetap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum dualitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan konsep dan perhitungan paling sering terjadi dalam penyusunan dual, pembacaan harga bayangan, dan interpretasi selang sensitivitas.</p>

  <details>
  <summary><h3>A. Lupa mentranspos matriks atau salah membalik tanda pertidaksamaan</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti dua kekeliruan mekanis tersering saat mengubah primal menjadi dual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengaudit dan memperbaiki kesalahan transpos serta tanda pada model dual (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Primal baris &harr; dual kolom: a<sub>ij</sub> primal harus berpindah menjadi a<sub>ji</sub> dual.</li>
    <li>Primal Maks (&le;) wajib berpasangan dengan dual Min (&ge;).</li>
    <li>Primal Min (&ge;) wajib berpasangan dengan dual Maks (&le;).</li>
    <li>Kesalahan tanda pada kendala persamaan (=) membuat y<sub>i</sub> keliru dibatasi &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji cepat: ambil satu koefisien asimetris (a<sub>12</sub> &ne; a<sub>21</sub>) dan pastikan posisinya berpindah baris-kolom pada model dual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis matriks A secara eksplisit sebelum menyalin kolom demi kolom ke baris kendala dual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, kebutuhan tukang untuk rak adalah a<sub>23</sub> = 1 dan kebutuhan finishing untuk kursi adalah a<sub>32</sub> = 1; sebaliknya kebutuhan tukang untuk meja adalah a<sub>21</sub> = 3 sedangkan kebutuhan kayu untuk kursi adalah a<sub>12</sub> = 1. Jika di dual muncul 3y<sub>1</sub> (bukan 3y<sub>2</sub>) pada baris meja, terjadi salah transpos! Latihan: temukan kesalahan bila dual dari Maks Z = 60x<sub>1</sub>+40x<sub>2</sub> ditulis Min W = 60y<sub>1</sub>+40y<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengulas kembali aturan penyusunan dari Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cek kesalahan sebelum latihan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar vektor b dan vektor c dengan benar tetapi lupa mentranspos angka di dalam matriks A.</p>
  </details>

  <details>
  <summary><h3>B. Menyamakan harga bayangan dengan harga jual atau harga beli bahan</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan interpretasi ekonomi paling fatal yang menyebabkan pemilik usaha rugi saat menerima tawaran bahan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan nilai marginal y<sub>i</sub>* dari harga pasar dan memeriksa apakah biaya normal sudah dikurangkan dalam c<sub>j</sub> (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga bayangan y<sub>i</sub>* mengukur perubahan Z* per unit tambahan sumber daya.</li>
    <li>Jika c<sub>j</sub> sudah memperhitungkan biaya bahan normal, y<sub>i</sub>* adalah batas PREMI di atas harga normal.</li>
    <li>Membayar penuh sebesar (harga normal + y<sub>i</sub>*) hanya membuat impas (&Delta;laba bersih = 0).</li>
    <li>Keuntungan bersih positif hanya muncul bila biaya tambahan lebih rendah dari batas y<sub>i</sub>*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tambahan laba bersih positif &hArr; (Biaya tambahan per unit) &lt; y<sub>i</sub>* (bila biaya normal sudah dihitung dalam c<sub>j</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan selalu: 'Apakah harga bahan normal sudah dikurangkan saat menghitung laba c<sub>j</sub> di soal?'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya bahan normal adalah Rp50.000/kg dan y<sub>1</sub>* = Rp20.000/kg (laba c<sub>j</sub> bersih), membeli bahan ekstra seharga Rp65.000/kg tetap menguntungkan (premi Rp15.000 &lt; Rp20.000)! Sebaliknya membeli di Rp75.000/kg justru merugi Rp5.000/kg. Latihan: tentukan untung/rugi bila ditawari bahan seharga Rp70.000/kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pencegahan salah tafsir harga bayangan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat aturan Bab 5A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak tawaran bahan yang sebenarnya masih memberi laba bersih positif karena salah membandingkan dengan y<sub>i</sub>* mentah.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan harga bayangan di luar selang kelayakan b<sub>i</sub></h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dengan contoh angka nyata bagaimana ekstrapolasi linear melampaui batas atas selang melebih-lebihkan proyeksi laba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menolak perhitungan proyeksi Z* yang memakai y<sub>i</sub>* di luar selang valid (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi Z*(b<sub>i</sub>) selalu cekung (maksimisasi): kemiringannya turun setiap melewati batas atas selang.</li>
    <li>Mengalikan y<sub>i</sub>* dengan &Delta;b<sub>i</sub> di luar selang selalu menghasilkan proyeksi terlalu optimis.</li>
    <li>Wajib cek b<sub>i</sub><sup>baru</sup> &isin; [b<sub>i,min</sub>, b<sub>i,maks</sub>] sebelum mengalikan y<sub>i</sub>*.</li>
    <li>Di luar selang, sebutkan bahwa nilai Z* tersebut hanya 'batas atas kasar' dan wajib hitung ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk maksimisasi, jika b<sub>i</sub><sup>baru</sup> &gt; b<sub>i,maks</sub>, maka Z*(b<sub>i</sub><sup>baru</sup>) &le; Z*(b<sub>i</sub>) + y<sub>i</sub>*(b<sub>i</sub><sup>baru</sup> - b<sub>i</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua kolom saat mengevaluasi tambahan besar: 'Dalam selang?' (Ya/Tidak) sebelum 'Proyeksi Laba'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (tukang b<sub>2</sub>=120, selang [45, 180], y<sub>2</sub>*=350/3), jika seseorang mengusulkan +120 jam lembur (b<sub>2</sub>=240) lalu memproyeksikan laba naik 120 &times; 350/3 = Rp14.000.000 (total Rp34.000.000), itu SALAH! Pada b<sub>2</sub> = 180 jam, rak sudah turun menjadi 0. Proyeksi tersebut pasti melebih-lebihkan laba asli. Latihan: cek apakah +40 jam lembur pada model mebel masih sah memakai y<sub>2</sub>*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung nilai kemiringan segmen baru setelah melewati batas atas.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan peringatan Bab 4E dan Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi kenaikan laba linier tanpa batas hanya karena harga bayangan saat ini tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Mengira c<sub>j</sub> berubah berarti x* dan Z* sama-sama tetap</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dengan jelas perilaku titik optimum x* (tetap) vs perilaku nilai optimum Z* (berubah linier) ketika c<sub>j</sub> bergeser di dalam selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghindari kesalahan melaporkan Z* lama saat koefisien laba produk basis berubah (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika c<sub>k</sub> variabel basis berubah sebesar &Delta;c<sub>k</sub> di dalam selang: x* TETAP, tetapi Z* BERUBAH.</li>
    <li>Perubahan Z* tepat sebesar &Delta;c<sub>k</sub> &middot; x<sub>k</sub>*.</li>
    <li>Sebaliknya, jika c<sub>j</sub> variabel nonbasis berubah di dalam selang (x<sub>j</sub>*=0), maka x* maupun Z* keduanya tetap.</li>
    <li>Jangan pernah lupa menghitung ulang Z* baru untuk variabel basis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam selang optimalitas c<sub>k</sub>: x*<sub>baru</sub> = x*<sub>lama</sub>, namun Z*<sub>baru</sub> = Z*<sub>lama</sub> + &Delta;c<sub>k</sub> &middot; x<sub>k</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua baris jawaban terpisah: (1) Bauran x* (Tetap/Berubah), (2) Laba Z* (nilai baru).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (x<sub>1</sub>* = 40, selang c<sub>1</sub> = [20, 80]), bila laba sepatu kerja turun dari Rp60.000 menjadi Rp50.000 (&Delta;c<sub>1</sub> = -10 ribu), rencana tetap 40 pasang kerja dan 20 pasang santai, tetapi laba total TURUN Rp400.000 menjadi Rp2.800.000 (bukan tetap Rp3.200.000!). Latihan: hitung Z* baru bila laba sepatu santai (x<sub>2</sub>*=20) naik dari 40 menjadi 60 ribu rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengulas kembali konsep Bab 6D.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan umum yang sering muncul pada soal evaluasi kepekaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab 'karena masih dalam selang, produksi dan laba keduanya tidak berubah'.</p>
  </details>

  <details>
  <summary><h3>E. Mengabaikan aturan 100% saat dua parameter berubah bersama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa dua perubahan kecil yang masing-masing berada di dalam selang tunggal belum tentu tetap valid bila digabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendeteksi kapan perubahan simultan melewati batas aman aturan 100% (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan tunggal 80% + perubahan tunggal 80% = 160% (&gt; 100%).</li>
    <li>Walaupun masing-masing tampak 'aman secara terpisah', gabungannya bisa menggeser basis!</li>
    <li>Wajib gunakan aturan 100% untuk menguji perubahan serentak.</li>
    <li>Jika jumlah &gt; 100%, selesaikan ulang model untuk mendapatkan jawaban eksak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat cukup gabungan: &sum; (|&Delta;<sub>i</sub>| / Allowable<sub>i</sub>) &le; 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah mengecek dua perubahan secara terpisah lalu langsung menyimpulkan 'keduanya aman'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model sepatu (kulit selang [40, 160], jahit selang [50, 200]), jika kulit naik +45 (45/60 = 75%) dan jahit naik +60 (60/120 = 50%), masing-masing masih di dalam selang tunggal. Namun jumlah persentasenya 75% + 50% = 125% (&gt; 100%), sehingga tidak dijamin valid memakai rumus linear gabungan! Latihan: berapa batas kenaikan jahit agar jika digabung dengan kulit +45 tetap &le; 100%?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup rangkuman kesalahan umum dualitas dan kepekaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perisai terakhir sebelum latihan Bab 13 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'aman karena kedua angka masih di dalam rentang masing-masing' tanpa menjumlahkan fraksi persentasenya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan menyusun dual</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang menyusun model dual dari primal simetris, minimisasi, berkendala campuran, hingga verifikasi silang ukuran dan kelonggaran komplementer.</p>

  <details>
  <summary><h3>A. Latihan 1: primal maksimisasi dua variabel tiga kendala</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi primal berbentuk empat persegi panjang (2 variabel, 3 kendala) agar pembaca terbiasa dengan matriks tak bujur sangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun dual berdimensi 3 variabel dan 2 kendala dari primal 2&times;3 (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Primal: Maks Z = 5x<sub>1</sub> + 4x<sub>2</sub>; 2x<sub>1</sub>+x<sub>2</sub>&le;20, x<sub>1</sub>+x<sub>2</sub>&le;12, x<sub>1</sub>+2x<sub>2</sub>&le;18 (x<sub>1</sub>, x<sub>2</sub>&ge;0).</li>
    <li>Jumlah variabel dual = 3 (y<sub>1</sub>, y<sub>2</sub>, y<sub>3</sub> &ge; 0); jumlah kendala dual = 2.</li>
    <li>Fungsi tujuan dual: Min W = 20y<sub>1</sub> + 12y<sub>2</sub> + 18y<sub>3</sub>.</li>
    <li>Kendala dual: 2y<sub>1</sub> + y<sub>2</sub> + y<sub>3</sub> &ge; 5 dan y<sub>1</sub> + y<sub>2</sub> + 2y<sub>3</sub> &ge; 4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Primal (n = 2, m = 3) &hArr; Dual (m = 3, n = 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca matriks A kolom per kolom lalu tempelkan koefisien c sebagai RHS dual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Buku 16 Bab 13A, solusi primal adalah x* = (8, 4) dengan Z* = 56 (K<sub>1</sub> dan K<sub>2</sub> aktif, K<sub>3</sub> longgar sisa 2). Menurut kelonggaran komplementer, y<sub>3</sub>* = 0; selesaikan 2y<sub>1</sub>+y<sub>2</sub>=5 dan y<sub>1</sub>+y<sub>2</sub>=4 &rarr; y* = (1, 3, 0)! Cek W* = 20(1)+12(3)+18(0) = 56 = Z*. Latihan: susun dual untuk model Wyndor (x<sub>1</sub>&le;4, 2x<sub>2</sub>&le;12, 3x<sub>1</sub>+2x<sub>2</sub>&le;18).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala persamaan atau &ge; (dibahas di subbab C).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung aturan Bab 2A pada soal baru dari Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun hanya dua variabel dual karena melihat primal hanya memiliki x<sub>1</sub> dan x<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Latihan 2: primal minimisasi dua variabel dua kendala</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi dari masalah minimisasi biaya berkendala &ge; ke dual maksimisasi berkendala &le;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membalik seluruh arah tujuan dan tanda kendala secara konsisten (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Primal: Min Z = 6x<sub>1</sub> + 5x<sub>2</sub>; x<sub>1</sub>+2x<sub>2</sub>&ge;10, 3x<sub>1</sub>+x<sub>2</sub>&ge;15 (x<sub>1</sub>, x<sub>2</sub>&ge;0).</li>
    <li>Dual: Maks W = 10y<sub>1</sub> + 15y<sub>2</sub>.</li>
    <li>Kendala dual: y<sub>1</sub> + 3y<sub>2</sub> &le; 6 dan 2y<sub>1</sub> + y<sub>2</sub> &le; 5.</li>
    <li>Tanda variabel dual: y<sub>1</sub>, y<sub>2</sub> &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Min (&ge;) &hArr; Maks (&le;) dengan y &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menyusun dual, selesaikan dual dengan grafik dua variabel (Buku 16) untuk menguji kesamaan nilai W* dan Z*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Buku 16 Bab 12B, primal optimum di (4, 3) dengan Z* = 39 (kedua kendala aktif). Selesaikan y<sub>1</sub>+3y<sub>2</sub>=6 dan 2y<sub>1</sub>+y<sub>2</sub>=5 &rarr; 5y<sub>1</sub> = 9 &rarr; y<sub>1</sub>=9/5, y<sub>2</sub>=7/5. Cek W* = 10(9/5)+15(7/5) = 18+21 = 39 = Z*! Latihan: susun dan cek dual untuk masalah diet Buku 16 Bab 8B.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk primal minimisasi simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan Bab 2B dengan verifikasi nilai langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kendala dual tetap bertanda &ge; pada masalah maksimisasi.</p>
  </details>

  <details>
  <summary><h3>C. Latihan 3: primal dengan kendala persamaan dan &ge; campuran</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan tabel tanda variabel bebas (unrestricted) dan nonpositif pada primal tak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan tanda setiap variabel dan kendala dual secara akurat (Winston, 2004, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Primal: Maks Z = 3x<sub>1</sub> + 2x<sub>2</sub> + x<sub>3</sub>.</li>
    <li>Kendala: x<sub>1</sub>+x<sub>2</sub>+x<sub>3</sub> = 10 (y<sub>1</sub> bebas), 2x<sub>1</sub>+x<sub>2</sub> &le; 12 (y<sub>2</sub>&ge;0), x<sub>3</sub> &ge; 2 (y<sub>3</sub>&le;0).</li>
    <li>Variabel primal: x<sub>1</sub>&ge;0 (&rarr; kendala dual &ge;), x<sub>2</sub>&ge;0 (&rarr; &ge;), x<sub>3</sub> bebas (&rarr; =).</li>
    <li>Dual: Min W = 10y<sub>1</sub> + 12y<sub>2</sub> + 2y<sub>3</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dual kendala: y<sub>1</sub>+2y<sub>2</sub> &ge; 3; y<sub>1</sub>+y<sub>2</sub> &ge; 2; y<sub>1</sub>+y<sub>3</sub> = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label tanda di samping tiap baris kendala dan di bawah tiap variabel primal sebelum menulis dual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bagaimana kendala persamaan pertama di primal menghasilkan y<sub>1</sub> bebas tanda, sedangkan variabel bebas x<sub>3</sub> di primal menghasilkan kendala persamaan ketiga (y<sub>1</sub> + y<sub>3</sub> = 1) di dual. Latihan: ubah kendala ketiga primal menjadi x<sub>3</sub> &ge; 0 lalu lihat perubahan kendala dual ketiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyusunan model dual tanpa mencari solusi numeriknya.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman aturan tanda campuran dari Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis y<sub>3</sub> &ge; 0 untuk kendala &ge; pada primal maksimisasi.</p>
  </details>

  <details>
  <summary><h3>D. Latihan 4: mengubah primal ke bentuk kanonik dulu sebelum menyusun dual</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan metode alternatif yang aman bagi pemula: ubah semua kendala ke &le; dulu agar tidak perlu menghafal tanda y<sub>i</sub> &le; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuktikan bahwa kedua cara penyusunan dual menghasilkan model yang ekuivalen (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala x<sub>3</sub> &ge; 2 dikalikan -1 menjadi -x<sub>3</sub> &le; -2 (variabel baru u<sub>3</sub> &ge; 0).</li>
    <li>Kendala persamaan x<sub>1</sub>+x<sub>2</sub>+x<sub>3</sub> = 10 dipecah menjadi dua kendala &le; berlawanan (u<sub>1</sub><sup>+</sup>, u<sub>1</sub><sup>-</sup> &ge; 0).</li>
    <li>Substitusi kembali y<sub>1</sub> = u<sub>1</sub><sup>+</sup> - u<sub>1</sub><sup>-</sup> (bebas) dan y<sub>3</sub> = -u<sub>3</sub> (&le; 0).</li>
    <li>Kedua model dual menghasilkan nilai optimum W* yang tepat sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap variabel bebas y<sub>1</sub> dapat ditulis sebagai selisih dua variabel nonnegatif y<sub>1</sub> = u<sub>1</sub><sup>+</sup> - u<sub>1</sub><sup>-</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode konversi ke &le; dulu apabila merasa ragu menentukan tanda variabel dual secara langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Latihan 3, kendala -x<sub>3</sub> &le; -2 memberi suku -2u<sub>3</sub> di fungsi tujuan dual dan -u<sub>3</sub> di kendala ketiga dual. Dengan mendefinisikan y<sub>3</sub> = -u<sub>3</sub> (&le; 0), diperoleh kembali +2y<sub>3</sub> dan +y<sub>3</sub> yang persis sama! Latihan: periksa konversi untuk 2x<sub>1</sub> + x<sub>2</sub> &ge; 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Sebagai metode verifikasi tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penyeimbang keamanan terhadap metode aturan langsung Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda ruas kanan -2 saat mengalikan kendala x<sub>3</sub> &ge; 2 dengan -1.</p>
  </details>

  <details>
  <summary><h3>E. Latihan 5: menguji Dual(Dual(P)) = P sebagai validasi akhir</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan teknik cek bolak-balik pada satu model tiga variabel tiga kendala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi sendiri kebenaran susunan dual tanpa kunci jawaban (Vanderbei, 2001, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil hasil dual dari model mebel (Min W = 100y<sub>1</sub> + 120y<sub>2</sub> + 90y<sub>3</sub>).</li>
    <li>Susun dual dari model tersebut menggunakan aturan Min (&ge;) &rarr; Maks (&le;).</li>
    <li>Cocokkan kembali koefisien tujuan, matriks kendala, dan ruas kanan dengan primal asli.</li>
    <li>Jika satu saja angka berbeda, temukan baris mana yang salah transpos.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat involusi dualitas: D(D(P)) &equiv; P.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek ini sebagai langkah terakhir pada setiap tugas penyusunan model dual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari dual mebel Min W = 100y<sub>1</sub>+120y<sub>2</sub>+90y<sub>3</sub> dengan kendala (2,3,1)&ge;400, (1,2,1)&ge;300, (1,1,2)&ge;250, dualnya kembali menjadi Maks Z = 400x<sub>1</sub>+300x<sub>2</sub>+250x<sub>3</sub> dengan (2,1,1)&le;100, (3,2,1)&le;120, (1,1,2)&le;90 — tepat 100% identik! Latihan: lakukan uji serupa pada dual model toko roti Buku 17 Bab 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup rangkaian latihan penyusunan dual di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran latihan harga bayangan di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa fungsi tujuan tanpa mencocokkan kembali elemen luar-diagonal matriks A.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan harga bayangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan paket latihan terarah untuk membaca, menghitung, memverifikasi, dan menafsirkan harga bayangan dari berbagai model dua dan tiga variabel.</p>

  <details>
  <summary><h3>A. Latihan 1: menghitung harga bayangan model toko roti (Buku 17)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kembali hasil tabel akhir toko roti Buku 17 Bab 16D untuk melatih verifikasi harga bayangan tiga kendala aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi Z* = W* pada model toko roti tiga produk aktif (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas b = (120 kg tepung, 100 menit oven, 90 menit tenaga).</li>
    <li>Baris Z akhir kolom slack memberi y* = (11/6, 5/6, 1/2) ribu rupiah.</li>
    <li>Uji dualitas kuat: 120(11/6) + 100(5/6) + 90(1/2) = 220 + 250/3 + 45 = 1.045/3.</li>
    <li>Cocok persis dengan Z* = 1.045/3 ribu rupiah (&approx;Rp348.333)!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kontribusi tiap sumber daya: tepung Rp220.000 (63,2%), oven Rp83.333 (23,9%), tenaga kerja Rp45.000 (12,9%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ketiga kendala dual (2y<sub>1</sub>+y<sub>2</sub>+y<sub>3</sub>=5, y<sub>1</sub>+2y<sub>2</sub>+y<sub>3</sub>=4, 2y<sub>1</sub>+y<sub>2</sub>+3y<sub>3</sub>=6) untuk menguji ulang apakah y* tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi kendala dual pertama (roti tawar): 2(11/6)+5/6+1/2 = 22/6+5/6+3/6 = 30/6 = 5 (cocok!). Latihan: verifikasi kendala dual kedua (roti manis = 4) dan ketiga (bolu = 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan model toko roti untuk latihan verifikasi dualitas kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan keluaran Buku 17 Bab 16E secara penuh ke Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membagi 120 &times; 11/6 sehingga mengira nilai kontribusi tepung bukan 220.</p>
  </details>

  <details>
  <summary><h3>B. Latihan 2: menguji kelayakan beli bahan tambahan di toko roti</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan keputusan beli bahan berdasarkan harga bayangan dan definisi biaya tertanam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memutuskan apakah penawaran tepung, oven, atau tenaga kerja ekstra menguntungkan (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga bayangan tepung = 11/6 (&approx;Rp1.833/kg).</li>
    <li>Harga bayangan oven = 5/6 (&approx;Rp833/menit).</li>
    <li>Harga bayangan tenaga = 1/2 (Rp500/menit = Rp30.000/jam).</li>
    <li>Bandingkan masing-masing dengan biaya tambahan nyata per satuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan menguntungkan bila biaya tambahan per satuan lebih kecil daripada harga bayangan y<sub>i</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan biaya bahan normal sudah dikurangkan dalam laba c<sub>j</sub>, lalu hitung laba bersih per satuan tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pekerja toko roti menawarkan lembur seharga Rp24.000/jam (= Rp400/menit), karena Rp400/menit &lt; y<sub>3</sub>* = Rp500/menit, lembur menguntungkan (bersih +Rp100/menit = +Rp6.000/jam) selama masih di dalam selang kelayakan! Sebaliknya bila tepung tambahan mengenakan premi Rp2.500/kg (&gt; Rp1.833/kg), sebaiknya ditolak. Latihan: evaluasi sewa oven ekstra Rp700/menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya evaluasi marginal sebelum melewati batas atas selang b<sub>i</sub>.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat aturan bisnis dari Bab 5A dan 5B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan upah lembur Rp24.000/jam langsung dengan Rp500/menit tanpa menyamakan satuan waktu.</p>
  </details>

  <details>
  <summary><h3>C. Latihan 3: menghitung selang kelayakan ruas kanan model toko roti</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas maksimum penambahan tepung dan tenaga kerja menggunakan kolom slack B<sup>-1</sup> dari Buku 17 Bab 16D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung selang [b<sub>min</sub>, b<sub>maks</sub>] ketiga sumber daya toko roti (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>RHS optimum: (x<sub>1</sub>=115/3, x<sub>2</sub>=80/3, x<sub>3</sub>=25/3).</li>
    <li>Kolom s<sub>1</sub> (tepung): [5/6, -1/3, -1/6]<sup>T</sup>.</li>
    <li>Kolom s<sub>3</sub> (tenaga): [-1/2, 0, 1/2]<sup>T</sup>.</li>
    <li>Cari batas &Delta;b<sub>1</sub> dan &Delta;b<sub>3</sub> agar ketiga produk tetap &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tepung (b<sub>1</sub>=120): x<sub>1</sub> memberi -46; x<sub>2</sub> memberi +80; x<sub>3</sub> memberi +50. Irisan terketat: -46 &le; &Delta;b<sub>1</sub> &le; 50 &rarr; selang [74, 170] kg!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi perhitungan yang persis sama untuk kolom s<sub>3</sub> (tenaga kerja, b<sub>3</sub>=90).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tenaga kerja (b<sub>3</sub>=90): x<sub>1</sub> (115/3, -1/2) memberi batas atas &Delta;b<sub>3</sub> &le; 230/3 (&approx;76,67 menit); x<sub>3</sub> (25/3, 1/2) memberi batas bawah &Delta;b<sub>3</sub> &ge; -50/3 (&approx;-16,67 menit). Jadi selang tenaga adalah [73,33; 166,67] menit! Latihan: hitung selang oven b<sub>2</sub> (100 menit, kolom s<sub>2</sub> = [-1/6, 2/3, -1/6]<sup>T</sup>).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk perubahan satu ruas kanan pada satu waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prosedur Bab 7B pada sistem tiga produk aktif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas bawah negatif saat menghitung selang kelayakan.</p>
  </details>

  <details>
  <summary><h3>D. Latihan 4: membandingkan dua sumber daya pada model Wyndor</h3></summary>
  <p><strong>Catatan:</strong> Melatih keputusan cepat mana yang lebih menguntungkan ditambah antara kapasitas 2 (b<sub>2</sub>=12) dan kapasitas 3 (b<sub>3</sub>=18) pada Wyndor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memadukan harga bayangan dan selang kelayakan untuk memilih opsi ekspansi terbaik (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wyndor optimum: x* = (2, 6), s<sub>1</sub>*=2, Z* = 36; y* = (0, 3/2, 1).</li>
    <li>Selang b<sub>2</sub> = [6, 18] (naik maks +6 unit); selang b<sub>3</sub> = [12, 24] (naik maks +6 unit).</li>
    <li>Tambahan penuh +6 unit b<sub>2</sub> memberi &Delta;Z = 6(3/2) = +9 (Z = 45).</li>
    <li>Tambahan penuh +6 unit b<sub>3</sub> memberi &Delta;Z = 6(1) = +6 (Z = 42).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan total tambahan laba bersih (&Delta;Z - biaya tambahan) untuk setiap opsi ekspansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ukuran penambahan tidak melampaui batas atas selang masing-masing sebelum membandingkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya tambahan kapasitas 2 adalah 1,0 per unit dan kapasitas 3 adalah 0,4 per unit, maka: kapasitas 2 bersih = (1,5 - 1,0) = 0,5/unit (total +3 untuk 6 unit); kapasitas 3 bersih = (1,0 - 0,4) = 0,6/unit (total +3,6 untuk 6 unit). Jadi kapasitas 3 lebih unggul! Latihan: hitung laba bersih total jika kapasitas 2 hanya seharga 0,5/unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan dua opsi ekspansi terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung sebelum soal cerita bahan baku di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kapasitas 2 semata karena y<sub>2</sub>* = 1,5 &gt; y<sub>3</sub>* = 1 tanpa melihat selisih biaya.</p>
  </details>

  <details>
  <summary><h3>E. Latihan 5: menguji dampak harga bayangan pada kendala yang salah hitung</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca mengenali ketidakkonsistenan antara nilai Z* baru dan harga bayangan saat melakukan uji perubahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendeteksi kesalahan hitung dengan membandingkan &Delta;Z terhadap y<sub>i</sub>*&Delta;b<sub>i</sub> (Vanderbei, 2001, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam selang valid, hubungan &Delta;Z = y<sub>i</sub>*&Delta;b<sub>i</sub> bersifat eksak (bukan taksiran!).</li>
    <li>Jika hasil penyelesaian ulang memberi selisih walau kecil, pasti ada salah hitung atau sudah keluar selang.</li>
    <li>Gunakan uji ini sebagai pengontrol mutu hitungan manual.</li>
    <li>Cek ulang selang b<sub>i</sub> bila hasil tampak lebih kecil dari y<sub>i</sub>*&Delta;b<sub>i</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam selang valid: Z*(b<sub>i</sub> + &Delta;b<sub>i</sub>) - Z*(b<sub>i</sub>) - y<sub>i</sub>*&Delta;b<sub>i</sub> = 0 tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil satu nilai uji di tengah selang, hitung solusi baru, dan cek apakah selisih tepat nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Wyndor (b<sub>2</sub> = 12, selang [6, 18], y<sub>2</sub>* = 1,5), jika b<sub>2</sub> dinaikkan menjadi 16 (&Delta; = +4), maka Z* wajib menjadi 36 + 4(1,5) = 42. Cek langsung: x<sub>2</sub> = 8, 3x<sub>1</sub> + 16 = 18 &rarr; x<sub>1</sub> = 2/3, Z = 3(2/3)+5(8) = 2+40 = 42 (tepat!). Latihan: lakukan uji serupa saat b<sub>2</sub> = 20 (di luar selang!).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum masuk ke soal cerita Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan ketelitian verifikasi numerik sebelum kajian kasus puncak.</p>
  <h4>Kesalahan umum</h4>
  <p>Panik saat b<sub>2</sub> = 20 tidak menghasilkan Z = 48 (padahal memang sudah keluar selang [6, 18]!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita menambah bahan baku</h2></summary>

<p><strong>Catatan:</strong> Bab ini membimbing analisis lengkap keputusan pembelian bahan baku tambahan pada studi kasus bengkel sepatu menggunakan harga bayangan, selang kelayakan, dan perbandingan premi pemasok.</p>

  <details>
  <summary><h3>A. Deskripsi kasus dan pertanyaan bisnis pemasok kulit</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tawaran pemasok bahan kulit tambahan untuk bengkel sepatu (model Buku 16–17) ke dalam kerangka analisis sensitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memisahkan data model awal dari parameter penawaran baru (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model awal: Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub> (ribu Rp), 2x<sub>1</sub>+x<sub>2</sub>&le;100 (kulit), x<sub>1</sub>+2x<sub>2</sub>&le;80 (jahit).</li>
    <li>Solusi saat ini: 40 pasang kerja, 20 pasang santai, Z* = Rp3.200.000.</li>
    <li>Tawaran pemasok: tambahan hingga 30 satuan kulit dengan premi ekstra Rp20.000/satuan di atas harga normal.</li>
    <li>Pertanyaan inti: apakah tawaran harus diterima seluruhnya, sebagian, atau ditolak?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter penawaran: &Delta;b<sub>1</sub> = +30 satuan kulit, biaya premi r = 20 ribu rupiah/satuan (biaya normal kulit sudah terhitung dalam laba 60 dan 40).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat ketiga komponen kunci sebelum menghitung: harga bayangan y<sub>1</sub>*, selang atas b<sub>1,maks</sub>, dan biaya premi r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemasok juga menawarkan alternatif kedua: tambahan 80 satuan kulit dengan premi Rp15.000/satuan (namun wajib ambil seluruh 80 satuan sekaligus!). Keputusan opsi kedua akan diuji pada subbab E. Latihan: identifikasi apakah biaya normal kulit sudah termasuk dalam Z atau belum.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada satu jenis bahan baku (kulit) dengan kapasitas jahit tetap 80 jam.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan model sepatu Buku 16–17 dengan teori harga bayangan Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat 'wajib ambil 80 satuan sekaligus' pada tawaran alternatif pemasok.</p>
  </details>

  <details>
  <summary><h3>B. Menguji apakah jumlah tambahan masih dalam selang kelayakan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa terlebih dahulu apakah +30 satuan kulit berada di dalam selang [40, 160] sebelum memakai harga bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memvalidasi keberlakuan y<sub>1</sub>* = 80/3 untuk skenario +30 satuan kulit (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas kulit saat ini b<sub>1</sub> = 100 satuan.</li>
    <li>Batas atas selang kelayakan kulit adalah b<sub>1,maks</sub> = 160 satuan (&Delta;b<sub>1</sub> maks = +60).</li>
    <li>Tambahan +30 memberi b<sub>1</sub><sup>baru</sup> = 130 satuan.</li>
    <li>Karena 130 &isin; [40, 160], harga bayangan y<sub>1</sub>* = 80/3 (&approx;Rp26.667/satuan) valid penuh!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x<sub>1</sub><sup>baru</sup> = 40 + (2/3)(30) = 60; x<sub>2</sub><sup>baru</sup> = 20 - (1/3)(30) = 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung x<sub>B</sub><sup>baru</sup> dari kolom s<sub>1</sub> tabel akhir Simplex dan pastikan seluruhnya &ge; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b<sub>1</sub> = 130 satuan: produksi menjadi 60 pasang sepatu kerja dan 10 pasang sepatu santai (keduanya positif!). Cek kendala: kulit 2(60)+10 = 130 (pas!), jahit 60+2(10) = 80 (pas!). Latihan: cek posisi produksi bila kulit ditambah +60 satuan menjadi 160.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi kelayakan dalam selang.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prosedur Bab 7B dan 7D pada soal cerita.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima +30 satuan tetapi tetap berencana membuat 20 pasang sepatu santai (sehingga jam jahit melampaui 80 jam).</p>
  </details>

  <details>
  <summary><h3>C. Menghitung tambahan laba bersih dan keputusan opsi pertama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kenaikan laba kotor dari tambahan +30 kulit terhadap total premi yang harus dibayar ke pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung nilai ekonomi bersih keputusan pembelian bahan baku tambahan (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan laba kotor: &Delta;Z = 30 &times; 80/3 = 800 ribu rupiah (Z baru = Rp4.000.000).</li>
    <li>Total premi dibayar ke pemasok: 30 &times; 20 = 600 ribu rupiah.</li>
    <li>Tambahan laba bersih: 800 - 600 = +200 ribu rupiah!</li>
    <li>Keputusan: TERIMA seluruh 30 satuan kulit tambahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laba bersih tambahan = (y<sub>1</sub>* - r) &middot; &Delta;b<sub>1</sub> = (80/3 - 20) &times; 30 = (20/3) &times; 30 = 200 ribu rupiah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi silang dengan menghitung langsung Z(60, 10) - Z(40, 20) - 600.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji silang: Z(60, 10) = 60(60) + 40(10) = 3.600 + 400 = 4.000 ribu rupiah. Dikurangi laba lama 3.200 ribu rupiah dan premi 600 ribu rupiah memberi tepat +200 ribu rupiah bersih! Latihan: berapa premi maksimum agar opsi pertama tepat impas (laba bersih 0)?</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan biaya pengiriman tetap bila ada (lihat subbab F).</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah hasil selang menjadi keputusan bisnis tegas.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan Z = Rp4.000.000 tanpa mengurangkan premi Rp600.000 yang dibayarkan ke pemasok.</p>
  </details>

  <details>
  <summary><h3>D. Mengapa penawaran di atas harga bayangan harus ditolak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dengan angka nyata apa yang terjadi jika pemasok menaikkan premi menjadi Rp30.000/satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan kepada pemilik usaha mengapa lebih banyak bahan justru bisa menurunkan laba bersih (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika premi r = 30 ribu/satuan (&gt; y<sub>1</sub>* = 26,67 ribu), tiap satuan tambahan merugikan.</li>
    <li>Total premi untuk 30 satuan: 30 &times; 30 = 900 ribu rupiah.</li>
    <li>Kenaikan laba kotor hanya 800 ribu rupiah.</li>
    <li>Laba bersih turun sebesar -100 ribu rupiah!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila r &gt; y<sub>1</sub>*, pembelian &Delta;b<sub>1</sub> &gt; 0 menghasilkan (y<sub>1</sub>* - r)&Delta;b<sub>1</sub> &lt; 0 (rugi bersih).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan langsung r dengan y<sub>1</sub>* sebelum menjanjikan pesanan ke pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat r = Rp30.000/satuan, lebih baik tetap bertahan di 100 satuan kulit dengan laba Rp3.200.000 daripada menambah menjadi 130 satuan dan laba bersih turun menjadi Rp3.100.000. Latihan: hitung selisih rugi bila r = Rp35.000/satuan untuk 30 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku bila seluruh syarat lain (harga jual, jam jahit) tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penguat visual bagi aturan batas harga beli Bab 5A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli tambahan bahan karena merasa 'penjualan naik dari 3,2 juta ke 4,0 juta', melupakan biaya premi 900 ribu.</p>
  </details>

  <details>
  <summary><h3>E. Menguji tawaran alternatif yang melampaui batas atas selang (+80 satuan)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi skenario kedua ketika pemasok mewajibkan pembelian paket +80 satuan kulit sekaligus (b<sub>1</sub> = 180 &gt; 160).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung nilai optimum eksak di luar selang kelayakan agar tidak tertipu proyeksi linier palsu (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada b<sub>1</sub> = 160 (+60 satuan), sepatu santai turun menjadi 0 dan sepatu kerja mencapai 80 pasang (habis jam jahit!).</li>
    <li>20 satuan kulit terakhir (dari 160 ke 180) tidak dapat dipakai sama sekali karena jam jahit 80 jam sudah habis!</li>
    <li>Laba kotor pada b<sub>1</sub> = 180 tetap Rp4.800.000 (sama persis dengan b<sub>1</sub> = 160!).</li>
    <li>Total premi paket 80 satuan = 80 &times; 15 = 1.200 ribu rupiah; kenaikan laba kotor 1.600 ribu &rarr; bersih +400 ribu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk b<sub>1</sub> &ge; 160 (saat b<sub>2</sub> = 80 tetap), berlaku Z*(b<sub>1</sub>) = 4.800 ribu rupiah (konstan, harga bayangan baru y<sub>1</sub>* = 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kembali model dengan batas b<sub>1</sub> = 180 dan bandingkan kenaikan laba kotor eksak dengan biaya paket total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan kejutannya: jika dibandingkan proyeksi palsu 80 &times; 80/3 = 2.133 ribu (salah!), kenyataannya kenaikan laba kotor hanya 1.600 ribu. Namun karena premi paket 1.200 ribu masih di bawah 1.600 ribu, paket tetap untung bersih +400 ribu rupiah (20 satuan kulit sisanya masuk gudang minggu depan). Latihan: hitung ulang jika premi paket Rp22.000/satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan kasus transisi penting melewati batas atas selang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peringatan Bab 12C dengan studi kasus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memproyeksikan keuntungan paket +80 kulit sebesar 80 &times; Rp26.667 = Rp2.133.333 tanpa menyadari batas jam jahit.</p>
  </details>

  <details>
  <summary><h3>F. Memasukkan biaya pengiriman tetap ke dalam keputusan pembelian</h3></summary>
  <p><strong>Catatan:</strong> Menguji dampak biaya tetap (misalnya ongkos kirim truk Rp150.000 sekali jalan) terhadap jumlah pembelian minimum agar impas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menggabungkan biaya tetap satu kali dengan margin harga bayangan per unit (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laba bersih per unit tambahan = y<sub>1</sub>* - r.</li>
    <li>Dengan ongkos kirim tetap F, laba bersih total = (y<sub>1</sub>* - r)&Delta;b<sub>1</sub> - F.</li>
    <li>Titik impas pembelian minimum: &Delta;b<sub>1,impas</sub> = F / (y<sub>1</sub>* - r).</li>
    <li>Pembelian kecil di bawah titik impas akan merugi walaupun r &lt; y<sub>1</sub>*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laba bersih dengan ongkos kirim F: &Delta;Z<sub>bersih</sub> = (y<sub>1</sub>* - r)&Delta;b<sub>1</sub> - F &gt; 0 &hArr; &Delta;b<sub>1</sub> &gt; F / (y<sub>1</sub>* - r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi ongkos kirim tetap F dengan margin bersih per unit (y<sub>1</sub>* - r) untuk memperoleh volume pesanan minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada opsi pertama (y<sub>1</sub>* = 80/3, r = 20, margin bersih = 20/3 ribu/satuan), jika ada ongkos kirim truk F = Rp150.000 sekali jalan, maka volume impas adalah 150 / (20/3) = 22,5 satuan kulit! Jadi membeli 30 satuan masih untung (+Rp50.000), tetapi membeli hanya 15 satuan justru merugi (-Rp50.000). Latihan: berapa ongkos kirim maksimum agar pembelian 30 satuan tetap impas?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis lot pemesanan ekonomis (EOQ) multi-periode.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian pembelian bahan baku secara lengkap dan realistis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembelian sekecil 5 satuan selalu menguntungkan selama premi &lt; y<sub>1</sub>* tanpa menghitung ongkos kirim tetap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir nilai tambahan bahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan menaksir cepat batas atas nilai tambahan bahan baku ketika waktu tidak cukup untuk menyusun seluruh tabel kepekaan penuh.</p>

  <details>
  <summary><h3>A. Taksiran cepat nilai tambahan menggunakan batas dualitas lemah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sifat cekung fungsi Z*(b<sub>i</sub>) untuk memperkirakan batas atas keuntungan tambahan bahan sebelum menghitung selang eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menggunakan y<sub>i</sub>* &middot; &Delta;b<sub>i</sub> sebagai batas atas taksiran untuk &Delta;b<sub>i</sub> &gt; 0 (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk maksimisasi, tambahan kapasitas besar selalu memberi hasil &le; y<sub>i</sub>* &middot; &Delta;b<sub>i</sub>.</li>
    <li>Jika premi total pemasok sudah melebihi y<sub>i</sub>* &middot; &Delta;b<sub>i</sub>, tawaran pasti merugi dan bisa langsung ditolak!</li>
    <li>Aturan cepat ini menghemat waktu rapat tanpa perlu menghitung ulang tabel.</li>
    <li>Untuk tawaran murah di bawah batas atas, barulah cek selang b<sub>i</sub> secara eksak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas cepat untuk kenaikan kapasitas &Delta;b<sub>i</sub> &gt; 0: &Delta;Z*<sub>eksak</sub> &le; y<sub>i</sub>* &middot; &Delta;b<sub>i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan langsung harga bayangan dengan jumlah tambahan; tolak cepat tawaran yang biayanya melampaui angka tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seseorang menawarkan tambahan 200 satuan kulit pada bengkel sepatu (y<sub>1</sub>* = 80/3 &approx; Rp26.667) seharga premi Rp6.000.000 total (Rp30.000/satuan). Batas atas manfaatnya paling tinggi 200 &times; 80/3 = Rp5.333.333 (&lt; Rp6.000.000). Tawaran langsung ditolak dalam 5 detik tanpa perlu menghitung selang! Latihan: uji cepat tawaran 100 jam jahit seharga premi Rp800.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya batas atas penyaringan; bukan nilai eksak di luar selang.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi intuisi kecekungan Bab 4E dan Bab 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima tawaran secara otomatis hanya karena biaya di bawah batas atas y<sub>i</sub>*&Delta;b<sub>i</sub> tanpa mengecek apakah &Delta;b<sub>i</sub> keluar selang.</p>
  </details>

  <details>
  <summary><h3>B. Taksiran batas bawah penurunan laba saat bahan langka</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat yang sama secara terbalik ketika kapasitas tiba-tiba berkurang (mesin rusak atau pasokan terlambat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memperkirakan dampak minimum kerugian saat pasokan terganggu mendadak (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk penurunan kapasitas &Delta;b<sub>i</sub> &lt; 0, penurunan laba sesungguhnya paling sedikit sebesar y<sub>i</sub>* &middot; |&Delta;b<sub>i</sub>|.</li>
    <li>Di dalam selang, penurunan laba tepat sama dengan y<sub>i</sub>* &middot; |&Delta;b<sub>i</sub>|.</li>
    <li>Di luar selang (penurunan tajam), kerugian makin besar karena kendala lain ikut terpukul.</li>
    <li>Berguna untuk menilai biaya wajar menyewa mesin cadangan darurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk penurunan &Delta;b<sub>i</sub> &lt; 0 pada maksimisasi: Z*(b<sub>i</sub>) - Z*(b<sub>i</sub> + &Delta;b<sub>i</sub>) &ge; y<sub>i</sub>* &middot; |&Delta;b<sub>i</sub>|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan besarnya kekurangan kapasitas dengan y<sub>i</sub>* sebagai taksiran batas bawah kerugian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pasokan kulit bengkel sepatu terlambat dan berkurang 15 satuan (b<sub>1</sub>: 100 &rarr; 85, masih di dalam selang [40, 160]), kerugian laba tepat 15 &times; 80/3 = Rp400.000. Jika berkurang 70 satuan (di luar selang), kerugian pasti lebih besar dari 70 &times; 80/3 = Rp1.866.667! Latihan: hitung kerugian bila jam tukang bengkel mebel turun 30 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk perubahan satu sumber daya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan simetris subbab A untuk manajemen risiko gangguan pasokan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kerugian akibat kekurangan 70 satuan kulit 'paling besar Rp1.866.667' (seharusnya 'paling sedikit'!).</p>
  </details>

  <details>
  <summary><h3>C. Memperkirakan titik henti manfaat dari kapasitas sumber daya kedua</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan batas sumber daya lain yang tidak ikut ditambah untuk menaksir kapan bahan tambahan mulai tidak berguna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menaksir kasar kapasitas kulit maksimum yang masih bisa diolah oleh jam jahit yang ada (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Misalkan hanya kulit yang ditambah sedangkan jam jahit tetap 80 jam.</li>
    <li>Tiap sepatu kerja memakai 2 kulit per 1 jam jahit (rasio 2:1).</li>
    <li>Dengan 80 jam jahit penuh, kulit maksimum yang mungkin terpakai adalah 80 &times; 2 = 160 satuan!</li>
    <li>Angka 160 satuan inilah batas atas selang kulit yang didapat tanpa membuka tabel Simplex.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas pemakaian maksimum sumber daya 1 oleh sumber daya 2: b<sub>1,jenuh</sub> = b<sub>2</sub> &middot; max<sub>j</sub>(a<sub>1j</sub> / a<sub>2j</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio konsumsi (a<sub>1j</sub>/a<sub>2j</sub>) terbesar di antara seluruh produk, lalu kalikan dengan kapasitas b<sub>2</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, jam tukang (b<sub>2</sub>) ditambah terus sementara finishing tetap 90 jam. Rasio (tukang/finishing) tiap produk: meja 3/1 = 3, kursi 2/1 = 2, rak 1/2 = 0,5. Jadi jika b<sub>2</sub> melebihi 90 &times; 2 = 180 (untuk basis kursi/rak), rak habis dan batas atas selang jam tukang tepat 180 jam! Latihan: hitung titik jenuh jam jahit pada model sepatu bila kulit tetap 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran intuitif cepat untuk dua kendala aktif dominan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi batas atas selang dari Bab 7B dengan cara logika fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan b<sub>2</sub> dengan rasio terkecil alih-alih rasio produk yang mendominasi.</p>
  </details>

  <details>
  <summary><h3>D. Menilai rentang harga bahan dengan tabel skenario tiga tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel ringkas (pesimis, dasar, optimis) untuk perubahan harga premi pemasok agar rapat negosiasi lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyajikan analisis skenario tiga tingkat untuk satu bahan baku (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario rendah (premi di bawah y<sub>1</sub>*): beli penuh hingga batas atas selang.</li>
    <li>Skenario impas (premi = y<sub>1</sub>*): netral (tambahan laba kotor tepat habis bayar premi).</li>
    <li>Skenario tinggi (premi di atas y<sub>1</sub>*): tolak seluruhnya, pertahankan kapasitas dasar.</li>
    <li>Memudahkan pengambil keputusan melihat risiko dan batas atas harga secara visual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan biner tajam di sekitar r = y<sub>1</sub>* (titik impas harga premi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel 3 baris: Premi Rendah, Premi Impas (y<sub>i</sub>*), dan Premi Tinggi beserta kolom &Delta;Z<sub>bersih</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada opsi +30 satuan kulit sepatu: premi Rp15.000 &rarr; bersih +Rp350.000 (terima); premi Rp26.667 &rarr; bersih Rp0 (impas); premi Rp30.000 &rarr; bersih -Rp100.000 (tolak). Latihan: buat tabel tiga tingkat serupa untuk +30 jam lembur tukang mebel (y<sub>2</sub>* = Rp116.667/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan untuk komunikasi cepat sebelum negosiasi pemasok.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 17 (Kepekaan dan negosiasi harga).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mencantumkan skenario titik impas sebagai batas keras dalam negosiasi.</p>
  </details>

  <details>
  <summary><h3>E. Kapan taksiran harus diganti perhitungan ulang penuh</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tiga indikator yang menandakan perlunya menjalankan ulang metode Simplex secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali batas kevalidan analisis sensitivitas lokal (Vanderbei, 2001, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikator 1: perubahan parameter melampaui selang Allowable Increase/Decrease.</li>
    <li>Indikator 2: dua atau lebih parameter berubah serentak dengan total aturan 100% &gt; 100%.</li>
    <li>Indikator 3: perubahan menyangkut koefisien teknis a<sub>ij</sub> pada variabel basis atau penambahan kendala yang melanggar x*.</li>
    <li>Jika salah satu indikator menyala, wajib hitung ulang tabel optimum baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis lokal berhenti akurat tepat saat salah satu dari tiga indikator batas di atas terlampaui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga indikator sebagai gerbang akhir sebelum menandatangani kontrak besar dengan pemasok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apabila sebuah toko roti ingin menambah tepung +80 kg (melewati selang [74, 170] karena 120+80=200), sekaligus menurunkan harga bolu -15%, kedua indikator 1 dan 2 menyala sehingga perhitungan ulang penuh wajib dilakukan. Latihan: sebutkan satu kasus ketika perubahan besar tidak memerlukan perhitungan ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum masuk ke Bab 17 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin akurasi dalam seluruh penerapan analisis sensitivitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksakan rumus harga bayangan walaupun dua indikator pelanggaran selang sudah menyala.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kepekaan dan negosiasi harga</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan angka harga bayangan, reduced cost, dan selang optimalitas menjadi panduan taktis dalam negosiasi harga jual dengan pelanggan maupun harga beli dengan pemasok.</p>

  <details>
  <summary><h3>A. Menetapkan batas atas harga beli dalam negosiasi pemasok</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan harga bayangan sebagai titik henti objektif (walk-away price) saat pemasok menaikkan harga bahan baku langka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu merumuskan target harga dan batas maksimum negosiasi pemasok secara terukur (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga bayangan y<sub>i</sub>* menentukan premi maksimum yang masih menjaga laba tidak turun.</li>
    <li>Target pembukaan negosiasi berada jauh di bawah y<sub>i</sub>* agar tersisa margin bersih.</li>
    <li>Batas henti (walk-away price) tepat di p<sub>normal</sub> + y<sub>i</sub>* (bila p<sub>normal</sub> sudah masuk c<sub>j</sub>).</li>
    <li>Jumlah pembelian yang dinegosiasikan tidak boleh melampaui Allowable Increase tanpa hitung ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang negosiasi menguntungkan pemasok: p<sub>normal</sub> &le; p<sub>sepakat</sub> &lt; p<sub>normal</sub> + y<sub>i</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan tiga angka sebelum masuk ruang negosiasi: target awal, batas impas (y<sub>i</sub>*), dan volume maksimum (Allowable Increase).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tambahan hingga 60 satuan kulit sepatu (y<sub>1</sub>* = Rp26.667/satuan), bila harga normal sudah masuk c<sub>j</sub>, jangan pernah menyetujui premi di atas Rp26.667/satuan. Membuka negosiasi di premi Rp10.000–Rp15.000 memberi ruang kompromi aman hingga Rp20.000. Latihan: tentukan batas henti negosiasi jam finishing mebel (y<sub>3</sub>* = Rp66.667/jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas kuantitatif; aspek relasi jangka panjang pemasok dibahas sebagai catatan kualitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 5A ke situasi tawar-menawar bisnis.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka negosiasi dengan langsung menyebutkan angka harga bayangan y<sub>i</sub>* kepada pemasok sehingga seluruh margin pindah ke pemasok.</p>
  </details>

  <details>
  <summary><h3>B. Menetapkan batas bawah harga jual produk yang belum diproduksi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan reduced cost untuk menentukan harga minimum yang masuk akal saat pelanggan menawar produk nonbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung syarat harga jual minimum agar pesanan khusus tidak menggerus laba total (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk produk nonbasis x<sub>j</sub>, reduced cost z<sub>j</sub> menunjukkan selisih laba yang harus ditutup.</li>
    <li>Harga jual minimum = harga saat ini + z<sub>j</sub>.</li>
    <li>Jika pelanggan menawar di bawah angka tersebut, produksi produk lain jauh lebih menguntungkan.</li>
    <li>Bila pelanggan bersedia membayar sedikit di atasnya, pesanan kecil layak diterima.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Harga penawaran minimum produk nonbasis j: p<sub>j,min</sub> = p<sub>j,awal</sub> + z<sub>j</sub> (berlaku untuk volume pesanan kecil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan reduced cost ke harga jual saat ini dan pastikan harga baru tetap kompetitif di pasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, meja (x<sub>1</sub>) tidak diproduksi dengan reduced cost Rp16.667/unit. Jika harga meja saat ini Rp800.000/unit (laba Rp400.000), maka pelanggan harus membayar minimal Rp816.667/unit agar bengkel tidak rugi secara biaya peluang. Latihan: apakah pesanan khusus 1 meja berharga Rp810.000 sebaiknya diterima?</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pesanan bervolume besar, kendala kapasitas harus dihitung ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan reduced cost Bab 6A dan Bab 11B ke taktik negosiasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima diskon harga meja hanya karena biaya bahan langsungnya masih tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Menilai permintaan diskon harga pada produk unggulan (variabel basis)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan selang optimalitas c<sub>k</sub> untuk memantau seberapa aman pemberian diskon pada produk yang sedang diproduksi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung dampak diskon terhadap bauran produksi dan laba bersih sekaligus (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa batas bawah Allowable Decrease c<sub>k</sub> dari tabel kepekaan.</li>
    <li>Jika diskon masih di dalam selang: jumlah produksi x* tidak berubah, laba turun sebesar (diskon) &times; x<sub>k</sub>*.</li>
    <li>Jika diskon melewati batas bawah selang: bauran produksi ikut berubah ke produk lain yang lebih menguntungkan.</li>
    <li>Bandingkan penurunan laba akibat diskon dengan manfaat akuisisi pelanggan baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan laba akibat diskon d pada produk basis k (dalam selang): &Delta;Z* = -d &middot; x<sub>k</sub>*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas bawah selang c<sub>k</sub> terlebih dahulu, lalu nyatakan nilai rupiah total pengurangan laba per minggu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, kursi (x<sub>2</sub>* = 50) memiliki selang laba [100, 310] ribu rupiah (saat ini 300). Jika pembeli grosir meminta diskon Rp20.000/kursi (laba menjadi 280, masih dalam selang), jadwal tetap 50 kursi dan 20 rak, tetapi laba mingguan turun 20 &times; 50 = Rp1.000.000 (menjadi Rp19.000.000). Latihan: hitung dampak diskon Rp30.000/pasang pada sepatu kerja (x<sub>1</sub>*=40, selang [20, 80]).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi jumlah permintaan pelanggan tetap sama pada harga tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan Bab 6C dan 6D ke praktik penetapan harga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira diskon kecil Rp20.000/unit pada 50 kursi tidak berdampak signifikan pada laba mingguan.</p>
  </details>

  <details>
  <summary><h3>D. Menghadapi kenaikan harga dua bahan baku sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan 100% dalam konteks negosiasi ketika dua sumber daya sama-sama mengalami kenaikan biaya premi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menguji ketahanan anggaran saat pemasok menaikkan dua harga sekaligus (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa fraksi kenaikan biaya terhadap margin aman tiap parameter.</li>
    <li>Jika total fraksi &le; 100%, struktur rencana produksi tetap bertahan.</li>
    <li>Jika &gt; 100%, lakukan simulasi ulang model sebelum menyetujui kontrak.</li>
    <li>Pertimbangkan menegosiasikan penguncian harga (fixed-price contract) pada parameter paling rentan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas penguncian harga kontrak diarahkan pada parameter dengan margin keamanan persen terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar parameter berurutan dari margin persen tersempit hingga terlebar sebagai panduan kontrak tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel, margin naik laba kursi hanya +3,3% (300 &rarr; 310), sehingga perubahan kecil pada biaya variabel atau harga jual kursi paling cepat mengubah jadwal produksi. Mengunci harga bahan baku kursi memberi stabilitas tertinggi! Latihan: bandingkan margin turun c<sub>1</sub> sepatu (60 &rarr; 20, -66,7%) dengan c<sub>2</sub> (40 &rarr; 30, -25%).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan taktis awal sebelum model probabilistik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan aturan 100% Bab 6E dan 7E ke manajemen kontrak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci harga bahan yang sedang bersisa banyak dan mengabaikan parameter paling rentan.</p>
  </details>

  <details>
  <summary><h3>E. Etika dan keterbatasan data dalam negosiasi berbasis model</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahwa keputusan akhir negosiasi tetap mempertimbangkan faktor kualitatif di luar angka linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyandingkan hasil kuantitatif sensitivitas dengan pertimbangan reputasi dan kualitas pemasok (Vanderbei, 2001, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kualitas bahan, ketepatan waktu kirim, dan risiko gagal pasok tidak tercatat di angka y<sub>i</sub>*.</li>
    <li>Terkadang membayar sedikit lebih mahal kepada pemasok andal lebih bijak daripada harga termurah yang berisiko.</li>
    <li>Gunakan angka model sebagai batas rasional, bukan satu-satunya penentu keputusan.</li>
    <li>Jaga kerahasiaan angka harga bayangan dan reduced cost internal saat bernegosiasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan negosiasi akhir = Batas Kuantitatif (y<sub>i</sub>*, z<sub>j</sub>, selang) + Pertimbangan Kualitatif (kualitas, waktu kirim, reputasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan satu poin pertimbangan non-keuangan dalam setiap rekomendasi negosiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun pemasok kedua menawarkan kulit dengan premi Rp18.000/satuan dibanding pemasok utama Rp20.000/satuan (selisih Rp60.000 untuk 30 satuan), jika pemasok kedua sering terlambat kirim 3 hari, memilih pemasok utama tetap lebih aman. Latihan: sebutkan dua risiko non-harga dalam kontrak jam lembur tukang.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus puncak Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dimensi manajerial sebelum studi kasus terpadu lembur di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan angka selang harga sebagai alat kaku tanpa memeriksa keandalan mitra dagang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penambahan jam lembur</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep Buku 18 (dualitas, harga bayangan, selang kelayakan, perbandingan biaya, dan komunikasi eksekutif) pada kajian kasus penambahan jam lembur tukang bengkel mebel dari Buku 17.</p>

  <details>
  <summary><h3>A. Latar belakang kasus dan titik awal tabel optimal Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kembali model mebel Buku 17 dengan usulan manajemen untuk menambah jam lembur tukang sebesar Rp80.000/jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu merumuskan parameter dasar dan pertanyaan keputusan kajian kasus lembur (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model awal: Maks Z = 400x<sub>1</sub> + 300x<sub>2</sub> + 250x<sub>3</sub> (ribu rupiah); kayu 100, tukang 120, finishing 90.</li>
    <li>Solusi awal Buku 17: 0 meja, 50 kursi, 20 rak; sisa kayu s<sub>1</sub> = 30; Z* = Rp20.000.000.</li>
    <li>Harga bayangan awal: kayu y<sub>1</sub>* = 0, tukang y<sub>2</sub>* = 350/3 (&approx;Rp116.667/jam), finishing y<sub>3</sub>* = 200/3 (&approx;Rp66.667/jam).</li>
    <li>Tarif lembur tukang yang ditawarkan: r<sub>lembur</sub> = Rp80.000/jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan utama: apakah lembur menguntungkan? Berapa jam lembur maksimum yang masih valid dengan nilai y<sub>2</sub>* = 350/3?</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat vektor baris B<sup>-1</sup> untuk kolom s<sub>2</sub> (tukang) dari Buku 17 Bab 15D: [s<sub>1</sub>: -1/3, x<sub>2</sub>: 2/3, x<sub>3</sub>: -1/3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena tarif lembur Rp80.000/jam &lt; harga bayangan jam tukang Rp116.667/jam, lembur menghasilkan keuntungan bersih sebesar 350/3 - 80 = 110/3 (&approx;Rp36.667/jam) selama berada di dalam selang kelayakan! Latihan: berapa tarif lembur maksimum agar bengkel tepat impas?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi kapasitas kayu tetap 100 satuan dan jam finishing tetap 90 jam.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung kajian kasus Buku 17 Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai seluruh iterasi Simplex dari nol padahal tabel akhir Buku 17 sudah tersedia.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung selang kelayakan jam tukang dan batas maksimum lembur</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas penambahan jam lembur tukang dari sistem ketaksamaan x<sub>B</sub><sup>baru</sup> &ge; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuktikan bahwa batas maksimum lembur pada basis saat ini adalah +60 jam (b<sub>2</sub> = 180 jam) (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>s<sub>1</sub> = 30 - (1/3)&Delta;b<sub>2</sub> &ge; 0 &rarr; &Delta;b<sub>2</sub> &le; 90.</li>
    <li>x<sub>2</sub> = 50 + (2/3)&Delta;b<sub>2</sub> &ge; 0 &rarr; &Delta;b<sub>2</sub> &ge; -75.</li>
    <li>x<sub>3</sub> = 20 - (1/3)&Delta;b<sub>2</sub> &ge; 0 &rarr; &Delta;b<sub>2</sub> &le; 60 (paling ketat!).</li>
    <li>Selang kelayakan jam tukang: -75 &le; &Delta;b<sub>2</sub> &le; 60 &hArr; [45, 180] jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas lembur dengan harga bayangan y<sub>2</sub>* = 350/3 adalah &Delta;b<sub>2,maks</sub> = +60 jam (total 180 jam tukang/minggu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan variabel mana yang lebih dulu menyentuh nol saat &Delta;b<sub>2</sub> dinaikkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat &Delta;b<sub>2</sub> mencapai +60 jam (b<sub>2</sub> = 180 jam), produksi rak (x<sub>3</sub>) tepat turun menjadi 0, produksi kursi (x<sub>2</sub>) melonjak menjadi 90 unit, dan sisa kayu (s<sub>1</sub>) turun menjadi 10 satuan. Latihan: cek apakah kayu (100 satuan) mencukupi untuk 90 kursi dan 0 rak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan tarif lembur progresif.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan penuh rumus selang RHS Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil batas atas dari kayu (+90 jam) alih-alih dari rak (+60 jam) sehingga x<sub>3</sub> menjadi negatif (-10).</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan tiga skenario lembur (0 jam, +30 jam, dan +60 jam)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bauran produksi, laba kotor, biaya lembur, dan laba bersih pada tiga tingkat jam lembur yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun tabel perbandingan skenario lembur yang lengkap dan terverifikasi (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario dasar (0 jam lembur, b<sub>2</sub>=120): 50 kursi, 20 rak, s<sub>1</sub>=30, Z=20.000, lembur=0, bersih=20.000 ribu.</li>
    <li>Skenario +30 jam (b<sub>2</sub>=150): 70 kursi, 10 rak, s<sub>1</sub>=20, Z=23.500, lembur=2.400, bersih=21.100 ribu (+1.100).</li>
    <li>Skenario +60 jam (b<sub>2</sub>=180): 90 kursi, 0 rak, s<sub>1</sub>=10, Z=27.000, lembur=4.800, bersih=22.200 ribu (+2.200).</li>
    <li>Seluruh angka diverifikasi ulang terhadap kendala kayu, tukang, dan finishing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan laba bersih = (350/3 - 80) &middot; &Delta;b<sub>2</sub> = (110/3) &middot; &Delta;b<sub>2</sub> ribu rupiah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi setiap skenario dengan substitusi langsung (x<sub>2</sub>, x<sub>3</sub>) ke fungsi tujuan dan ketiga kendala asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek skenario +60 jam (90 kursi, 0 rak): kayu = 90 (&le;100, sisa 10); tukang = 2(90) = 180 (pas!); finishing = 90 (&le;90, pas!); Z = 300(90) = 27.000 ribu rupiah. Dikurangi biaya lembur 60 &times; 80 = 4.800 ribu rupiah memberi laba bersih Rp22.200.000 (naik Rp2.200.000 dibanding dasar!). Latihan: verifikasi skenario +30 jam (70 kursi, 10 rak).</p>
  <h4>Batas Cakupan</h4>
  <p>Skenario di atas +60 jam memerlukan analisis ulang (lihat subbab D).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti kuantitatif kajian kasus puncak Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan biaya lembur Rp4.800.000 sehingga melaporkan kenaikan laba Rp7.000.000.</p>
  </details>

  <details>
  <summary><h3>D. Apa yang terjadi jika lembur melampaui +60 jam (b<sub>2</sub> &gt; 180 jam)?</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa menambah jam tukang di atas 180 jam tidak bisa lagi menaikkan produksi kursi maupun laba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuktikan berhentinya manfaat lembur tukang setelah jam finishing habis terpakai (Winston, 2004, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada 90 kursi dan 0 rak, jam finishing terpakai tepat 90 dari 90 jam (penuh!).</li>
    <li>Setiap kursi membutuhkan 1 jam finishing; tanpa tambahan jam finishing, kursi tidak bisa melewati 90 unit.</li>
    <li>Meja membutuhkan 1 jam finishing dan menghasilkan 400 ribu (memakai 3 jam tukang = 133,3/jam vs kursi 300/jam).</li>
    <li>Untuk b<sub>2</sub> &gt; 180 jam, basis berubah karena kursi (x<sub>2</sub>) mulai dapat digeser bertahap ke meja (x<sub>1</sub>) sehingga wajib dihitung ulang dengan model baru.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di atas 180 jam tukang (saat finishing tetap 90 jam), basis lama (s<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>) tidak lagi layak sehingga wajib diperiksa perubahan basis baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan efisiensi laba per jam finishing: meja memberi 400 ribu/jam finishing (butuh 3 jam tukang), sedangkan kursi memberi 300 ribu/jam finishing (butuh 2 jam tukang)!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika jam tukang sangat melimpah (misal 270 jam, +150 jam) sementara finishing tetap 90 jam, bengkel bisa beralih membuat meja! Karena 1 meja = 400 ribu/jam finishing vs 1 kursi = 300 ribu/jam finishing, tambahan +1 jam tukang di atas 180 jam menaikkan laba sebesar (400 - 300) = 100 ribu per 1 meja (1 meja butuh +1 jam tukang tambahan dibanding kursi, namun cek kayu: 2 kayu &le; 100 &rarr; 50 meja maks!). Latihan: mengapa lembur Rp80.000/jam tetap layak diuji ulang di atas 180 jam?</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan pendalaman saat melewati titik pergantian basis (breakpoint).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan peringatan Bab 12C dan Bab 16E secara nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan produksi pasti mentok di 90 kursi tanpa melihat kemungkinan bergeser ke meja (x<sub>1</sub>) yang memakai lebih banyak jam tukang.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi gabungan: menambah jam tukang vs menambah jam finishing</h3></summary>
  <p><strong>Catatan:</strong> Menguji perubahan simultan dengan aturan 100% ketika pemilik bengkel juga memiliki opsi menambah sedikit jam finishing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memadukan dua opsi lembur secara aman menggunakan aturan 100% RHS (Taha, 2007, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang tukang: naik maks +60 jam (y<sub>2</sub>* = 350/3 ribu/jam).</li>
    <li>Selang finishing: naik maks +90 jam (y<sub>3</sub>* = 200/3 ribu/jam).</li>
    <li>Contoh gabungan: +30 jam tukang (30/60 = 50%) dan +30 jam finishing (30/90 = 33,3%).</li>
    <li>Total 83,3% &le; 100% &rarr; DIJAMIN valid serentak!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tambahan laba kotor gabungan = 30(350/3) + 30(200/3) = 3.500 + 2.000 = 5.500 ribu rupiah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan total fraksi &le; 100%, lalu hitung laba bersih setelah dikurangi kedua biaya lembur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika upah lembur tukang Rp80.000/jam (biaya Rp2.400.000) dan finishing Rp40.000/jam (biaya Rp1.200.000), total biaya lembur Rp3.600.000. Laba bersih naik 5.500 - 3.600 = +Rp1.900.000 (laba bersih menjadi Rp21.900.000)! Latihan: hitung total persentase aturan 100% bila tukang ditambah +40 jam dan finishing +45 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Menerapkan aturan 100% Bab 7E pada kajian kasus puncak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh perangkat analisis sensitivitas dalam satu keputusan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan 30 jam tukang dan 30 jam finishing tanpa menguji dulu apakah total aturan 100% di bawah 100%.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan eksekutif keputusan lembur dan penutup Buku 18</h3></summary>
  <p><strong>Catatan:</strong> Menyusun laporan akhir satu paragraf bebas jargon teknis beserta rekomendasi bertahap dan catatan batasan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyajikan laporan analisis sensitivitas lengkap yang siap dibaca pemilik usaha (Hillier &amp; Lieberman, 2001, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi utama: jalankan lembur tukang hingga +60 jam/minggu (tarif Rp80.000/jam).</li>
    <li>Jadwal baru: alihkan produksi menjadi 90 kursi/minggu (tanpa rak dan meja) untuk laba bersih Rp22.200.000 (+Rp2.200.000).</li>
    <li>Pantau bahan kayu (tersisa 10 satuan, cukup) dan pastikan permintaan pasar 90 kursi/minggu terserap.</li>
    <li>Catatan asumsi: harga jual kursi tetap stabil dan produktivitas jam lembur setara jam reguler.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan tuntas mencakup rekomendasi angka, kenaikan laba bersih, penyesuaian jadwal, status sumber daya, dan catatan asumsi kelelahan/pasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup seluruh seri Buku 18 dengan mengarahkan pembaca menuju optimasi jaringan dan transportasi di Buku 19.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan eksekutif: 'Dengan tarif lembur Rp80.000/jam, bengkel disarankan menambah hingga 60 jam lembur tukang per minggu (total 180 jam) dan mengalihkan produksi ke 90 kursi per minggu. Laba bersih mingguan naik dari Rp20.000.000 menjadi Rp22.200.000 (setelah biaya lembur Rp4.800.000). Bahan kayu tetap mencukupi (sisa 10 satuan). Rekomendasi ini mengasumsikan seluruh 90 kursi dapat terjual pada harga normal dan kualitas kerja lembur tetap terjaga.' Latihan: tulis ringkasan alternatif bila permintaan pasar kursi maksimal hanya 70 unit/minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh cakupan Buku 18; model transportasi dan distribusi dimulai pada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan seluruh alur Bab 1 sampai Bab 18 Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan keuntungan kotor Rp27.000.000 sebagai laba akhir atau lupa mengingatkan risiko kejenuhan permintaan 90 kursi/minggu.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ol>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2001). <em>Introduction to Operations Research</em> (ed. ke-7). McGraw-Hill. <a href="https://abdulkadir.blog.uma.ac.id/wp-content/uploads/sites/621/2020/01/Introduction-to-Operations-Research-Hillier-Lieberman.pdf">PDF</a></li>
<li>Taha, H. A. (2007). <em>Operations Research: An Introduction</em> (ed. ke-8). Pearson Prentice Hall. <a href="https://lalt.fecfau.unicamp.br/projects/wp-content/uploads/2020/livros/Pesquisa%20Operacional/Hamdy_A_Taha_2007_EN_Operations_Research_An_Introduction_8th_Ed.pdf">PDF</a></li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (ed. ke-4). Brooks/Cole (Cengage Learning).</li>
<li>Vanderbei, R. J. (2001). <em>Linear Programming: Foundations and Extensions</em> (ed. ke-2). Kluwer Academic Publishers.</li>
</ol>

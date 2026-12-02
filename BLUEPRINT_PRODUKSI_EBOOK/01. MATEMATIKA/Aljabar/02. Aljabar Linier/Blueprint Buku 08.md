<h1>Matriks dan Determinan: Operasi, Invers, dan Penyelesaian Sistem</h1>

<h2>Daftar Bab Buku 08</h2>

<details>
<summary><h2>Bab 1: Entri, ukuran, dan identitas matriks</h2></summary>

<p><strong>Catatan:</strong> Menetapkan matriks sebagai objek berindeks agar setiap operasi berikut memiliki domain yang jelas.</p>

  <details>
  <summary><h3>A. Indeks baris dan kolom</h3></summary>

  <p><strong>Catatan:</strong> Indeks diberi makna sebelum pembaca diminta memakai rumus penjumlahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca lokasi entri tanpa menukar dua indeks.</p>

  <h4>Poin bahasan</h4>
  <p>posisi; baris; kolom; penulisan berurutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=(aᵢⱼ) berukuran m×n dengan 1≤i≤m,1≤j≤n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung baris dan kolom → cocokkan indeks → ambil entri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,2,3;4,5,6] mempunyai a₂₃=6 dan a₁₂=2. Latihan: untuk B=[7,−1;0,5;2,9] tentukan ukuran, b₃₂, dan b₂₁ (kunci: 3×2, 9, dan 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Semua entri real; matriks tidak diperlakukan sebagai tabel data Markdown.</p>

  <h4>Keterkaitan</h4>
  <p>Indeks ini digunakan dalam aturan baris-kolom pada Bab 3B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Kesamaan matriks dan ukuran</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan ukuran mendahului perbandingan nilai agar bentuk objek tidak diabaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan dua matriks sama.</p>

  <h4>Poin bahasan</h4>
  <p>ukuran sama; semua entri berpadanan; persamaan skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=B iff ukurannya sama dan aᵢⱼ=bᵢⱼ untuk semua i,j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek ukuran dahulu → samakan entri → selesaikan syarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[x,2;3,y]=[1,2;3,4] memberi x=1,y=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar angka sama dalam susunan berbeda belum berarti matriks sama.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan per entri menjadi dasar pembuktian hukum penjumlahan Bab 2E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Matriks baris dan matriks kolom</h3></summary>

  <p><strong>Catatan:</strong> Orientasi mengubah jenis keluaran meskipun daftar komponennya sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan orientasi vektor yang direpresentasikan.</p>

  <h4>Poin bahasan</h4>
  <p>ukuran 1×n; ukuran n×1; produk berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>r=[1,2,3], c=[1;2;3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan ukuran → tentukan apakah rc dan cr sah → bedakan keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>rc=[14], sedangkan cr=[1,2,3;2,4,6;3,6,9].</p>

  <h4>Batas Cakupan</h4>
  <p>Skalar 14 dapat diidentifikasi dengan entri matriks 1×1, tetapi ukuran tetap dicatat.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan dua produk menjadi contoh pemeriksaan ukuran Bab 3A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Matriks nol dan identitas yang sesuai</h3></summary>

  <p><strong>Catatan:</strong> Identitas kiri dan kanan dapat berbeda ukuran pada objek yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih unsur nol dan identitas dengan ukuran tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Oₘₙ; Iₙ; diagonal satu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(Iₙ)ᵢⱼ=1 bila i=j dan 0 selainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis ukuran A → pilih O dan I yang bisa dioperasikan → cek hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=[1,2,3;4,5,6], I₂A=A=AI₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks identitas selalu persegi; nol dapat persegi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Ukuran ini mencegah salah pembatalan dalam persamaan matriks Bab 11. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Persegi, diagonal, dan submatriks</h3></summary>

  <p><strong>Catatan:</strong> Istilah struktur dipisahkan dari aturan operasi agar tidak muncul determinan pada objek tidak persegi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk awal tanpa menganggap semua matriks persegi.</p>

  <h4>Poin bahasan</h4>
  <p>diagonal utama; submatriks; indeks terpilih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>diagonal utama aᵢᵢ; matriks persegi memiliki m=n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>klasifikasikan bentuk → ambil baris/kolom terpilih dengan urutan tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,0;0,3] diagonal; submatriks baris 1–2 kolom 2–3 dari [1,2,3;4,5,6] ialah [2,3;5,6].</p>

  <h4>Batas Cakupan</h4>
  <p>Submatriks umum dibedakan dari minor dan kofaktor bertanda yang dikenalkan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk diagonal dipakai Bab 6A; penghapusan baris/kolom menjadi minor Bab 14A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Penjumlahan, skalar, dan persamaan entri</h2></summary>

<p><strong>Catatan:</strong> Mengembangkan operasi per entri serta memisahkannya dari produk matriks yang akan datang.</p>

  <details>
  <summary><h3>A. Penjumlahan pada ukuran yang sama</h3></summary>

  <p><strong>Catatan:</strong> Operasi ini mempertahankan posisi, sehingga tidak ada pasangan baris-kolom yang dikalikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah dua matriks seukuran.</p>

  <h4>Poin bahasan</h4>
  <p>penjumlahan lokal; ukuran tetap; komutatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(A+B)ᵢⱼ=aᵢⱼ+bᵢⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa ukuran → jumlahkan entri berpadanan → cek satu entri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;1,1]+[1,2;0,1]=[3,3;1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjumlah matriks berbeda ukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan produk yang memiliki syarat ukuran berbeda pada Bab 3A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Kelipatan skalar seluruh matriks</h3></summary>

  <p><strong>Catatan:</strong> Pembedaan jumlah baris yang berubah menjadi penting ketika determinan diperkenalkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan skalar dari matriks pengali.</p>

  <h4>Poin bahasan</h4>
  <p>faktor real; semua entri; faktor negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(cA)ᵢⱼ=caᵢⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan setiap entri termasuk nol → periksa tanda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>−2[2,1;1,1]=[−4,−2;−2,−2].</p>

  <h4>Batas Cakupan</h4>
  <p>Mengalikan semua entri bukan sama dengan mengalikan hanya satu baris.</p>

  <h4>Keterkaitan</h4>
  <p>Akibat det(cA)=cⁿdet(A) diturunkan pada Bab 15B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Pengurangan dan lawan aditif</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan balik sederhana mendeteksi salah tanda yang dapat terbawa ke persamaan panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan A−B tanpa aturan baru tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <p>−B; nol; pengurangan tidak komutatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A−B=A+(−1)B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bentuk lawan → jumlahkan → cek dengan menambah B kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;1,1]−[1,2;0,1]=[1,−1;1,0].</p>

  <h4>Batas Cakupan</h4>
  <p>B−A umumnya berbeda; nol yang dipakai harus seukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Pemindahan suku aditif dipakai dalam persamaan AX+B=C pada Bab 11A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Persamaan linear dalam entri matriks</h3></summary>

  <p><strong>Catatan:</strong> Soal ini menyediakan pembanding aman sebelum bentuk AX=B memerlukan invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari matriks tak diketahui melalui operasi per entri.</p>

  <h4>Poin bahasan</h4>
  <p>koefisien skalar; entri bebas; solusi unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>2X+A=B berarti setiap entri memenuhi 2xᵢⱼ+aᵢⱼ=bᵢⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>isolasi 2X → bagi skalar tak nol → verifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=[2,1;1,1], B=[1,2;0,1], X=[−1/2,1/2;−1/2,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Pembagian skalar diperbolehkan; belum ada pembagian oleh matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk dengan pengali matriks ditangani pada Bab 11A–B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Pembuktian distributivitas skalar melalui entri</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian per entri menjadi metode yang dapat digunakan ulang, bukan sekadar daftar identitas hafalan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi bukti umum c(A+B)=cA+cB.</p>

  <h4>Poin bahasan</h4>
  <p>hukum real; indeks sembarang; ukuran tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[c(A+B)]ᵢⱼ=c(aᵢⱼ+bᵢⱼ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih i,j sembarang → gunakan distributivitas real → simpulkan kesamaan semua entri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk c=2, A=[1], B=[3], kedua sisi [8]; lalu buktikan untuk m×n.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh angka hanya ilustrasi, bukan bukti untuk semua ukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Metode ini dipakai untuk transpose pada Bab 5B dan asosiativitas pada Bab 4A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Perkalian matriks yang terdefinisi</h2></summary>

<p><strong>Catatan:</strong> Menurunkan produk dari aksi pada kolom dan aturan baris-kolom sambil memeriksa bentuk hasil.</p>

  <details>
  <summary><h3>A. Syarat ukuran produk dan bentuk hasil</h3></summary>

  <p><strong>Catatan:</strong> Pertanyaan bentuk diselesaikan sebelum angka agar tidak membuang kerja pada operasi ilegal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan keterdefinisian AB sebelum menghitung.</p>

  <h4>Poin bahasan</h4>
  <p>dimensi dalam cocok; dimensi luar hasil; BA terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A:m×n, B:n×p memberi AB:m×p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis rantai ukuran → cocokkan n → tulis ukuran keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,2,3;4,5,6], B=[1,0;0,1;1,1] memberi AB berukuran 2×2 dan BA 3×3.</p>

  <h4>Batas Cakupan</h4>
  <p>Keterdefinisian AB tidak otomatis menentukan kesamaan atau ukuran BA.</p>

  <h4>Keterkaitan</h4>
  <p>Produk numeriknya dihitung pada Bab 3B dan orientasi dibahas Bab 1C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Aturan baris-kolom dan penjumlahan indeks</h3></summary>

  <p><strong>Catatan:</strong> Satu entri dikerjakan lengkap sebelum mengisi seluruh matriks untuk memperjelas indeks yang dijumlah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung setiap entri hasil secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <p>baris A; kolom B; indeks penghubung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(AB)ᵢⱼ=Σₖ₌₁ⁿaᵢₖbₖⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih pasangan i,j → hitung n produk → jumlahkan → ulangi seluruh keluaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A,B Bab 3A, AB=[4,5;10,11].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengalikan entri yang hanya menempati posisi sama.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini menjadi dasar hukum asosiatif Bab 4A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Produk sebagai kumpulan aksi pada kolom</h3></summary>

  <p><strong>Catatan:</strong> Sudut pandang kolom menjelaskan mengapa menyelesaikan banyak ruas kanan dapat dilakukan serentak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kolom AB tanpa menghitung semuanya.</p>

  <h4>Poin bahasan</h4>
  <p>kolom bⱼ; keluaran Abⱼ; ruas kanan paralel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AB=[Ab₁,…,Abₚ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil satu kolom B → kalikan A → cocokkan dengan kolom produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1]: kolom kedua AB ialah A[2;1]=[5;3].</p>

  <h4>Batas Cakupan</h4>
  <p>Aksi linear tetap konkret; teori transformasi abstrak diserahkan ke Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Kolom identitas dipakai untuk membangun invers pada Bab 10B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan produk biasa dan produk per entri</h3></summary>

  <p><strong>Catatan:</strong> Dua operasi sama-sama mungkin tetapi menjawab pertanyaan berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyangkal penggunaan aturan Hadamard untuk AB.</p>

  <h4>Poin bahasan</h4>
  <p>produk baris-kolom; produk per entri sebagai pembanding.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A∘B berarti aᵢⱼbᵢⱼ, bukan produk AB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung keduanya untuk ukuran sama → bandingkan satu entri yang berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1]: AB=[2,5;1,3], A∘B=[2,2;0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Produk per entri hanya pembanding definisi, bukan topik komputasi lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan aturan Bab 3B sebelum penggunaan hukum produk Bab 4. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Perkalian berurutan pada masukan</h3></summary>

  <p><strong>Catatan:</strong> Urutan tahap memberi makna operasional pada posisi faktor, bukan aturan simbol semata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan A(Bx) tanpa menukar urutan tahap.</p>

  <h4>Poin bahasan</h4>
  <p>tahap kanan dahulu; masukan dan keluaran; tiga ukuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(AB)x=A(Bx) untuk ukuran cocok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung Bx → gunakan hasil sebagai masukan A → bandingkan dengan (AB)x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1], x=[1;1]: Bx=[3;1], A(Bx)=[7;4].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membangun teori komposisi pemetaan abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Kebalikan urutan tahap menuntut pembalikan urutan invers pada Bab 9D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksa satu entri dan satu kolom</h3></summary>

  <p><strong>Catatan:</strong> Diagnosis dibedakan dari pembuktian keseluruhan hasil agar pemeriksa tidak terlalu percaya satu kecocokan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kesalahan produk melalui pemeriksaan lokal.</p>

  <h4>Poin bahasan</h4>
  <p>ukuran; entri sasaran; kolom hasil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>uji c₂₁=r₂(A)b₁(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>audit ukuran → hitung ulang satu entri → cek satu kolom penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>klaim [4,5;9,11] bagi produk Bab 3B salah karena c₂₁=4+6=10.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan lokal dapat menemukan kesalahan, tetapi kelulusan lokal belum membuktikan semua entri benar.</p>

  <h4>Keterkaitan</h4>
  <p>Audit menyeluruh dipakai pada tugas hasil berantai Bab 20A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Hukum produk dan kegagalan aturan skalar</h2></summary>

<p><strong>Catatan:</strong> Membuktikan aturan yang sah dan membangun contoh tandingan untuk komutativitas, pembatalan dan hasil kali nol.</p>

  <details>
  <summary><h3>A. Asosiativitas tanpa pertukaran faktor</h3></summary>

  <p><strong>Catatan:</strong> Bukti umum memakai jumlah berhingga dan tidak bergantung pada kebetulan matriks contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (AB)C=A(BC).</p>

  <h4>Poin bahasan</h4>
  <p>pengelompokan; jumlah berhingga; indeks k,l.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[(AB)C]ᵢⱼ=ΣₗΣₖaᵢₖbₖₗcₗⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis dua sisi → tukar urutan jumlah berhingga → samakan setiap entri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1], C=[1,1;0,2]: AB=[2,5;1,3] sehingga (AB)C=[2,12;1,7]; BC=[1,5;0,2] sehingga A(BC)=[2,12;1,7]. Entri (1,2) lewat dua pengelompokan: ((AB)C)₁₂ = 2·1 + 5·2 = 12 dan (A(BC))₁₂ = 2·5 + 1·2 = 12; secara umum entri (i,l) kedua sisi sama-sama jumlah ganda Σⱼ Σₖ AᵢⱼBⱼₖCₖₗ, dan jumlah berhingga boleh disusun ulang — contoh angka ini ilustrasi, bukti umumnya adalah penyusunan ulang indeks tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran harus kompatibel; asosiatif tidak berarti komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin manipulasi tanpa tanda kurung pada rumus invers Bab 9D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Distributivitas kiri dan kanan</h3></summary>

  <p><strong>Catatan:</strong> Dua bentuk ditulis terpisah agar pembaca memperhatikan posisi faktor bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan produk atas penjumlahan dengan urutan tetap.</p>

  <h4>Poin bahasan</h4>
  <p>A(B+C); (A+B)C; suku terurut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A(B+C)=AB+AC dan (A+B)C=AC+BC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa ukuran → gunakan aturan entri → pertahankan posisi faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1], C=I₂: A(B+I₂)=[4,6;2,4].</p>

  <h4>Batas Cakupan</h4>
  <p>Distributivitas tidak mengizinkan memindahkan faktor dari kanan ke kiri.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar perluasan (A+B)² pada Bab 4D dan persamaan Bab 11. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Nonkomutativitas pada ukuran sama</h3></summary>

  <p><strong>Catatan:</strong> Contoh tidak hanya mengandalkan perbedaan ukuran sehingga kegagalan aturan skalar terlihat tegas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan AB≠BA dengan matriks persegi kecil.</p>

  <h4>Poin bahasan</h4>
  <p>produk terdefinisi; posisi faktor; contoh tandingan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>komutator AB−BA mengukur selisih dua urutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung dua produk → bandingkan entri → jelaskan tahap berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1]: AB=[2,5;1,3], BA=[4,3;1,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua pasangan gagal komutatif; I dan matriks diagonal tertentu dapat komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan pembalikan urutan transpose Bab 5C dan invers Bab 9D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Kuadrat jumlah dengan dua suku silang</h3></summary>

  <p><strong>Catatan:</strong> Dua suku silang harus terlihat sebelum hasil diringkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan (A+B)² tanpa menyatukan AB dan BA.</p>

  <h4>Poin bahasan</h4>
  <p>urutan silang; komutatif sebagai syarat khusus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(A+B)²=A²+AB+BA+B².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>distribusikan dua kali → identifikasi dua suku silang → gabungkan hanya jika AB=BA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A,B Bab 4C, (A+B)²=[12,15;5,7], bukan A²+2AB+B².</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus binomial skalar tidak otomatis berlaku untuk matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan distributivitas Bab 4B dan mendukung polinomial matriks Bab 6F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Hasil kali nol dengan faktor tidak nol</h3></summary>

  <p><strong>Catatan:</strong> Satu contoh cukup menggugurkan klaim universal tetapi tidak menggugurkan syarat pembatalan yang tepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyangkal inferensi AB=0 berarti salah satu faktor nol.</p>

  <h4>Poin bahasan</h4>
  <p>pembagi nol; contoh persegi; faktor singular.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AB=O dapat terjadi meskipun A≠O dan B≠O.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih dua matriks proyeksi koordinat → kalikan → cek keduanya tak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[1,0;0,0][0,0;0,1]=O₂₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggeneralisasi aturan ini untuk faktor yang sudah terbukti invertibel.</p>

  <h4>Keterkaitan</h4>
  <p>Pembatalan yang sah dibuktikan melalui invers pada Bab 11D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Pembatalan yang gagal tanpa hipotesis</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan tampak seperti pemindahan aljabar biasa tetapi sebenarnya memerlukan sifat tambahan faktor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi contoh AB=AC dengan B≠C.</p>

  <h4>Poin bahasan</h4>
  <p>faktor singular; selisih masuk ruang nol; bukti penyangkal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A(B−C)=O tidak memaksa B−C=O.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih A yang mematikan satu baris keluaran → buat B,C berbeda → cek produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,0;0,0], B=I₂, C=[1,0;0,2] memberi AB=AC tetapi B≠C.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus pembatalan untuk A invertibel ditunda sampai invers tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Dipasangkan dengan pemulihan pembatalan Bab 11D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Transpose, simetri, dan jejak</h2></summary>

<p><strong>Catatan:</strong> Mengembangkan pertukaran indeks serta dua struktur real yang berguna tanpa masuk teorema spektral.</p>

  <details>
  <summary><h3>A. Transpose dan ukuran hasil</h3></summary>

  <p><strong>Catatan:</strong> Pertukaran indeks dilihat sebagai operasi tersendiri sebelum dikaitkan dengan perkalian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menukar baris dengan kolom secara terkontrol.</p>

  <h4>Poin bahasan</h4>
  <p>indeks terbalik; bentuk n×m; transpose ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(Aᵀ)ᵢⱼ=aⱼᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pindahkan baris menjadi kolom → tulis ukuran baru → transpose sekali lagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[1,2,3;4,5,6]ᵀ=[1,4;2,5;3,6].</p>

  <h4>Batas Cakupan</h4>
  <p>Transpose bukan invers dan tidak memerlukan matriks persegi.</p>

  <h4>Keterkaitan</h4>
  <p>Ukuran transpose dipakai dalam pembuktian produk pada Bab 5C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Transpose jumlah dan kelipatan skalar</h3></summary>

  <p><strong>Catatan:</strong> Bukti per entri memperlihatkan mengapa skalar tidak berubah oleh transpose real.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan linearitas operasi transpose.</p>

  <h4>Poin bahasan</h4>
  <p>indeks per entri; skalar real; penjumlahan seukuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(A+B)ᵀ=Aᵀ+Bᵀ; (cA)ᵀ=cAᵀ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil entri i,j → gunakan indeks j,i pada sisi asal → samakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=[2,1;1,1], B=[1,2;0,1], (A+B)ᵀ=[3,1;3,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum penjumlahan ini berbeda dari hukum urutan produk.</p>

  <h4>Keterkaitan</h4>
  <p>Metode berasal dari Bab 2E; produk memerlukan aturan berbeda pada Bab 5C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Transpose hasil kali membalik urutan</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan bentuk dan nilai dipakai bersamaan karena matriks persegi dapat menyembunyikan salah urutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (AB)ᵀ=BᵀAᵀ dengan ukuran cocok.</p>

  <h4>Poin bahasan</h4>
  <p>faktor terbalik; bentuk p×m; indeks jumlah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[(AB)ᵀ]ᵢⱼ=Σₖaⱼₖbₖᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis entri kedua sisi → cocokkan ukuran → bandingkan contoh salah urutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1]: (AB)ᵀ=[2,1;5,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan AᵀBᵀ umumnya salah meskipun ukurannya memungkinkan.</p>

  <h4>Keterkaitan</h4>
  <p>Pola pembalikan juga muncul pada invers produk Bab 9D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Simetris dan antisimetris real</h3></summary>

  <p><strong>Catatan:</strong> Dekomposisi ini menggunakan pembagian skalar biasa dan tidak memerlukan pemilihan basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan A menjadi dua bagian dengan simetri berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Sᵀ=S; Kᵀ=−K; diagonal K nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S=(A+Aᵀ)/2, K=(A−Aᵀ)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung S,K → periksa transpose → jumlahkan kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,3;1,2] memberi S=[1,2;2,2], K=[0,1;−1,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Bekerja atas ℝ; tidak memperkenalkan Hermitian kompleks atau diagonal spektral.</p>

  <h4>Keterkaitan</h4>
  <p>Simetri kelak menjadi hipotesis penting di Buku 11, bukan teorema yang dibuktikan di sini. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Jejak dan siklus dua faktor</h3></summary>

  <p><strong>Catatan:</strong> Satu bilangan merangkum sebagian informasi tanpa menentukan seluruh matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tr(A) serta membuktikan tr(AB)=tr(BA).</p>

  <h4>Poin bahasan</h4>
  <p>jumlah diagonal; linearitas jejak; produk berbeda ukuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tr(A)=Σᵢaᵢᵢ; A:m×n,B:n×m memungkinkan dua jejak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis jumlah ganda → tukar indeks → cek contoh persegi panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>r=[1,2,3], c=[1;2;3] memberi tr(rc)=14=tr(cr).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan jejak tidak berarti AB=BA; jejak hanya untuk matriks persegi.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan determinan pada Bab 12 dan dipisahkan dari rumus spektrum Buku 11. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Matriks terstruktur dan pangkat eksak</h2></summary>

<p><strong>Catatan:</strong> Memanfaatkan bentuk diagonal, segitiga dan nilpoten untuk menghitung pangkat kecil tanpa teori eigen.</p>

  <details>
  <summary><h3>A. Perkalian diagonal kiri dan kanan</h3></summary>

  <p><strong>Catatan:</strong> Matriks diagonal membuat posisi faktor dapat dibaca langsung dari perubahan baris atau kolom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penskalaan baris dan penskalaan kolom.</p>

  <h4>Poin bahasan</h4>
  <p>diagonal pengali; entri dᵢaᵢⱼ; entri aᵢⱼdⱼ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D=diag(d₁,…,dₙ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung DA dan AD dari indeks → identifikasi arah penskalaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>D=diag(2,3), A=[2,1;1,1]: DA=[4,2;3,3], AD=[4,3;2,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran D kiri dan kanan disesuaikan bila A persegi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk memahami matriks elementer penskalaan pada Bab 8B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Penutupan produk segitiga</h3></summary>

  <p><strong>Catatan:</strong> Argumen posisi nol mengurangi perhitungan tanpa memerlukan perluasan semua entri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan produk dua matriks segitiga atas tetap segitiga atas.</p>

  <h4>Poin bahasan</h4>
  <p>posisi i lebih besar dari j; nol struktural; diagonal hasil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(UV)ᵢᵢ=uᵢᵢvᵢᵢ untuk U,V segitiga atas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>analisis suku uᵢₖvₖⱼ saat i lebih besar dari j → tunjukkan semua nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;0,3][1,4;0,2]=[2,10;0,6].</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua faktor harus segitiga dengan orientasi sama dan persegi seukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Diagonal hasil menjelaskan produk determinan segitiga pada Bab 13D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Pangkat nol dan pangkat positif</h3></summary>

  <p><strong>Catatan:</strong> Aturan pangkat berasal dari faktor yang sama sehingga tidak memerlukan komutativitas semua matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan pangkat matriks persegi secara konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>A⁰=Iₙ; Aᵏ produk k faktor; eksponen bulat nonnegatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AᵖAᵠ=Aᵖ⁺ᵠ untuk p,q≥0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan asosiativitas → hitung pangkat bertahap → cek bentuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=[2,1;1,1], A²=[5,3;3,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Pangkat nol didefinisikan sebagai identitas juga untuk matriks nol; pangkat negatif memerlukan invers.</p>

  <h4>Keterkaitan</h4>
  <p>Pangkat negatif diperkenalkan pada Bab 9E dan determinannya pada Bab 15D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Nilpoten dan berakhirnya pangkat</h3></summary>

  <p><strong>Catatan:</strong> Contoh ini menyiapkan invers berbentuk jumlah pendek tanpa menggunakan pembagian entri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali matriks tidak nol yang pangkatnya nol.</p>

  <h4>Poin bahasan</h4>
  <p>N²=O; N≠O; jumlah berhingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N=[0,1;0,0] memenuhi N²=O.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung N² → pisahkan sifat N dan N² → uji rumus I+N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(I₂+N)²=I₂+2N=[1,2;0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk Jordan; contoh nilpoten adalah objek konkret saja.</p>

  <h4>Keterkaitan</h4>
  <p>Invers I+N diperiksa dengan identitas pada Bab 10E; Jordan milik Buku 11. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Idempoten dan pangkat yang menetap</h3></summary>

  <p><strong>Catatan:</strong> Pangkat yang menetap tidak menjamin dapat membalik aksi matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan Pᵏ=P untuk k≥1 bila P²=P.</p>

  <h4>Poin bahasan</h4>
  <p>idempoten; induksi; tidak selalu identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P=[1,0;0,0] mempunyai P²=P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>verifikasi kuadrat → gunakan induksi pada k → bedakan dari I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P³=P tetapi P tidak invertibel karena mematikan [0;1].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengembangkan teori proyeksi ortogonal atau ruang hasil kali dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung contoh hasil kali nol Bab 4E dan saksi singular Bab 9C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Evaluasi polinomial pada satu matriks</h3></summary>

  <p><strong>Catatan:</strong> Konstanta tidak ditambahkan ke setiap entri, melainkan dikalikan identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung p(A) dengan konstanta sebagai kelipatan identitas.</p>

  <h4>Poin bahasan</h4>
  <p>konstanta c₀I; pangkat seukuran; substitusi matriks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(t)=c₀+c₁t+…+cₖtᵏ; p(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung pangkat yang perlu → kalikan koefisien → jumlahkan matriks seukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], p(t)=t²−3t+1 memberi p(A)=O₂₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teorema Cayley–Hamilton atau menggeneralisasi dari satu contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 2 dan Bab 6C; relasi polinomial umum untuk eigen diserahkan ke Buku 11. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Partisi dan aritmetika blok</h2></summary>

<p><strong>Catatan:</strong> Memadatkan operasi dengan blok kompatibel tanpa memperlakukan blok sebagai skalar komutatif.</p>

  <details>
  <summary><h3>A. Memilih partisi yang kompatibel</h3></summary>

  <p><strong>Catatan:</strong> Pembagian yang baik menonjolkan struktur, tetapi pembagian yang tidak cocok dapat membuat rumus produk ilegal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas blok sesuai dimensi dalam.</p>

  <h4>Poin bahasan</h4>
  <p>potongan baris; potongan kolom; kesesuaian irisan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M=[A B;C D] dengan ukuran blok dinyatakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih jumlah baris tiap grup → pilih kolom tiap grup → cek ukuran seluruh matriks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[1,2,0;3,4,0;0,0,5] dapat dipartisi 2+1 pada kedua arah.</p>

  <h4>Batas Cakupan</h4>
  <p>Garis partisi bukan entri baru; blok boleh tidak persegi.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat ukuran memakai Bab 3A dan mendasari Bab 7B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Aturan produk dua kali dua blok</h3></summary>

  <p><strong>Catatan:</strong> Ukuran semua suku adalah bagian pembuktian sehingga rumus tidak menjadi mnemonik tanpa domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung produk blok dengan urutan dipertahankan.</p>

  <h4>Poin bahasan</h4>
  <p>empat blok keluaran; jumlah produk; nol berukuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[A B;C D][E F;G H]=[AE+BG AF+BH;CE+DG CF+DH].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek delapan produk → jumlahkan hanya yang seukuran → gabungkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk blok skalar [2,1;1,3]²=[5,5;5,10].</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku karena kompatibilitas partisi, bukan karena blok dianggap bilangan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai memverifikasi faktorisasi Schur pada Bab 18B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Blok diagonal sebagai masalah terpisah</h3></summary>

  <p><strong>Catatan:</strong> Tidak ada interaksi lintas blok ketika kedua blok silang nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung produk dan pangkat blok diagonal.</p>

  <h4>Poin bahasan</h4>
  <p>nol silang; setiap blok persegi; kemandirian bagian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>diag(A,D)diag(E,H)=diag(AE,DH).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan blok → pertahankan nol silang → periksa tiap blok sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag([2],I₂)²=diag([4],I₂).</p>

  <h4>Batas Cakupan</h4>
  <p>Tiap blok dapat berukuran berbeda, tetapi partisi pasangan harus cocok.</p>

  <h4>Keterkaitan</h4>
  <p>Invers dan determinan blok diagonal dipakai pada Bab 18A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Blok segitiga dengan pengaruh searah</h3></summary>

  <p><strong>Catatan:</strong> Blok silang membawa pengaruh yang sering hilang bila pembaca hanya memperhatikan diagonal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nol satu blok dari nol dua blok.</p>

  <h4>Poin bahasan</h4>
  <p>segitiga blok; interaksi B; diagonal blok.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M=[A B;0 D].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan dua matriks berbentuk ini → baca blok kanan atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;0,3]²=[4,5;0,9], blok silang tidak tetap nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk segitiga blok belum berarti diagonal blok atau bebas interaksi.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus invers segitiga blok dibangun pada Bab 18C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Mengapa rumus ad−bc tidak berlaku untuk blok sembarang</h3></summary>

  <p><strong>Catatan:</strong> Contoh tandingan mengunci batas analogi skalar sebelum metode yang benar diperkenalkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak penentuan determinan blok tanpa hipotesis.</p>

  <h4>Poin bahasan</h4>
  <p>blok tidak komutatif; objek AD−BC; batas rumus skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det([A B;C D]) tidak otomatis det(AD−BC).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan matriks blok kecil yang diverifikasi → bandingkan dua determinan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=I₂,B=[0,1;0,0],C=[0,0;1,0],D=diag(2,3): det(M)=4, det(AD−BC)=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus khusus komutatif perlu syarat dan bukti sendiri; tidak dinyatakan sebagai rumus umum.</p>

  <h4>Keterkaitan</h4>
  <p>Formula bersyarat yang sah menggunakan Schur pada Bab 18D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Matriks elementer dan jejak operasi</h2></summary>

<p><strong>Catatan:</strong> Menyatakan operasi baris Buku 07 sebagai perkalian matriks dan membuktikan hubungan aljabarnya.</p>

  <details>
  <summary><h3>A. Pertukaran baris melalui matriks permutasi</h3></summary>

  <p><strong>Catatan:</strong> Sisi tempat matriks elementer bekerja memiliki akibat yang dapat diuji langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun matriks yang menukar dua baris.</p>

  <h4>Poin bahasan</h4>
  <p>operasi pada I; perkalian kiri; pertukaran balik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P=[0,1;1,0], P²=I₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tukar baris I → kalikan PA → cocokkan dengan operasi pada A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1] memberi PA=[1,1;2,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Perkalian kanan AP menukar kolom, bukan baris.</p>

  <h4>Keterkaitan</h4>
  <p>Jejak pertukaran dipakai pada PA=LU di Bab 17D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Penskalaan baris sebagai perkalian kiri</h3></summary>

  <p><strong>Catatan:</strong> Syarat c≠0 memisahkan perubahan reversibel dari hilangnya informasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan pengali satu baris dan inversnya.</p>

  <h4>Poin bahasan</h4>
  <p>diagonal pengali; skalar tak nol; operasi balik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E=diag(c,1), E⁻¹=diag(1/c,1) untuk c≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>operasikan I → kalikan EA → verifikasi E⁻¹E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>c=2, A=[2,1;1,1] memberi EA=[4,2;1,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengali nol bukan matriks elementer invertibel.</p>

  <h4>Keterkaitan</h4>
  <p>Perubahan determinan satu baris dihitung pada Bab 13B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Penambahan kelipatan baris sebagai matriks</h3></summary>

  <p><strong>Catatan:</strong> Pencatatan matriks memperlihatkan satu langkah eliminasi sebagai objek yang bisa dikomposisikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat E untuk R₂←R₂+kR₁.</p>

  <h4>Poin bahasan</h4>
  <p>sumber dan sasaran; invers dengan −k; diagonal satu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E=[1,0;k,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan EA → cocokkan dua baris → balik dengan mengganti tanda k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>k=−2, A=[2,1;1,1] memberi EA=[2,1;−3,−1].</p>

  <h4>Batas Cakupan</h4>
  <p>Baris sumber dan sasaran berbeda sebagaimana Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Matriks pengali ini menyediakan faktor L pada Bab 17A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Urutan produk operasi elementer</h3></summary>

  <p><strong>Catatan:</strong> Produk jejak menjadi ringkasan langkah yang lebih pendek tetapi tetap dapat diperiksa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan jejak yang dijalankan berturut-turut.</p>

  <h4>Poin bahasan</h4>
  <p>operasi pertama di kanan; Eₖ…E₁A; identitas awal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila E₁ lalu E₂ diterapkan, hasil E₂E₁A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis urutan waktu → letakkan pengali baru di kiri → cek pada A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], E₁=P, E₂=diag(2,1) memberi [2,2;2,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menulis E₁E₂A bila urutan aksi yang diminta berlawanan.</p>

  <h4>Keterkaitan</h4>
  <p>Ketika hasilnya I, jejak memberikan invers pada Bab 10C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Membedakan ekuivalensi baris dan kesamaan matriks</h3></summary>

  <p><strong>Catatan:</strong> Matriks berbeda dapat mengodekan syarat solusi yang sama ketika ruas kanan ditransformasikan juga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan informasi yang dijaga operasi elementer.</p>

  <h4>Poin bahasan</h4>
  <p>EA tidak harus A; ruang nol tetap; matriks diperbesar ikut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ax=b setara EAx=Eb untuk E invertibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan kedua ruas → gunakan E⁻¹ untuk arah balik → bandingkan matriks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,2;2,4], E=[1,0;−2,1] memberi EA=[1,2;0,0] ≠ A.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekuivalensi sistem bukan klaim ruang kolom tetap sebagai himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan ekuivalensi Buku 07 Bab 3 dan mempersiapkan invers Bab 9. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Invers sebagai pembalik dua arah</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan invertibilitas tanpa determinan terlebih dahulu dan menegaskan hipotesis persegi.</p>

  <details>
  <summary><h3>A. Definisi invers dan verifikasi dua produk</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi langsung dapat mendahului metode menghitung invers sehingga objek yang dicari jelas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa calon invers dengan identitas.</p>

  <h4>Poin bahasan</h4>
  <p>matriks persegi; kiri dan kanan; calon B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A⁻¹=B berarti AB=BA=Iₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung AB dan BA → bandingkan dengan identitas → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,−1;−1,2] memenuhi kedua produk I₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi invers dua sisi untuk matriks persegi; bukan membalik tiap entri.</p>

  <h4>Keterkaitan</h4>
  <p>Cara memperoleh B dikembangkan pada Bab 10A–C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Keunikan invers dengan asosiativitas</h3></summary>

  <p><strong>Catatan:</strong> Bukti singkat memperlihatkan fungsi asosiativitas yang sesungguhnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua calon invers harus sama.</p>

  <h4>Poin bahasan</h4>
  <p>invers kiri dan kanan; pengelompokan; identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila BA=I dan AC=I maka B=B(AC)=(BA)C=C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis asumsi → kelompokkan tanpa menukar faktor → simpulkan keunikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>gunakan dua calon bagi A=[2,1;1,1] dan tunjukkan keduanya wajib [1,−1;−1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran semua produk harus cocok; kesimpulan tidak berasal dari membandingkan satu entri saja.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin metode reduksi Bab 10B dan adjugat Bab 16B menghasilkan invers sama. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Saksi singular dari vektor tak nol</h3></summary>

  <p><strong>Catatan:</strong> Saksi kecil lebih kuat daripada pernyataan bahwa algoritme tertentu kebetulan gagal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tidak ada invers dengan Av=0,v≠0.</p>

  <h4>Poin bahasan</h4>
  <p>konflik v=A⁻¹Av=0; informasi hilang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>singular berarti matriks persegi tidak invertibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari v tak nol yang dimatikan → andaikan ada invers → turunkan kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,2;2,4] mematikan v=[−2;1], sehingga tidak invertibel.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua matriks singular adalah nol; teori kernel abstrak tetap Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria determinan nol memberi tes setara pada Bab 15A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Invers produk dan pembalikan urutan</h3></summary>

  <p><strong>Catatan:</strong> Urutan pembalikan dijelaskan sebagai membatalkan tahap terakhir terlebih dahulu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (AB)⁻¹=B⁻¹A⁻¹.</p>

  <h4>Poin bahasan</h4>
  <p>kedua faktor invertibel; dua produk identitas; tahap dibatalkan terbalik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(ABC)⁻¹=C⁻¹B⁻¹A⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan calon dari dua sisi → kelompokkan pasangan invers → jangan menukar faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1], (AB)⁻¹=[3,−5;−1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Faktor harus persegi seukuran dan invertibel.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung aksi berurutan Bab 3E dan solusi AXB=C pada Bab 11C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Transpose, skalar, dan pangkat invers</h3></summary>

  <p><strong>Catatan:</strong> Setiap identitas diturunkan dari calon pembalik, bukan diterima hanya karena mirip aturan skalar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan tiga identitas invers bersyarat.</p>

  <h4>Poin bahasan</h4>
  <p>transpose; skalar tak nol; eksponen negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(Aᵀ)⁻¹=(A⁻¹)ᵀ; (cA)⁻¹=c⁻¹A⁻¹; A⁻ᵏ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan produk identitas → transpose atau skalakan → cek syarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>c=2, A=[2,1;1,1]: (2A)⁻¹=[1/2,−1/2;−1/2,1]; A⁻²=[2,−3;−3,5].</p>

  <h4>Batas Cakupan</h4>
  <p>c≠0; A invertibel; pangkat negatif tidak didefinisikan bagi A singular.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan transpose Bab 5C, pangkat Bab 6C dan verifikasi Bab 9A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Menghitung invers dan batasnya</h2></summary>

<p><strong>Catatan:</strong> Menerapkan eliminasi warisan sebagai alat memperoleh invers, bukan mengulang pengajaran Gauss dari awal.</p>

  <details>
  <summary><h3>A. Rumus invers dua kali dua</h3></summary>

  <p><strong>Catatan:</strong> Penyebut diperkenalkan bersama syaratnya agar rumus tidak dipakai pada matriks singular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan ad−bc sebagai syarat dan penyebut.</p>

  <h4>Poin bahasan</h4>
  <p>pertukaran diagonal; lawan tanda luar diagonal; skalar penyebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[a,b;c,d]⁻¹=(ad−bc)⁻¹[d,−b;−c,a].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung ad−bc → tolak nol → bentuk calon → verifikasi produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[3,1;2,1]⁻¹=[1,−1;−2,3] karena ad−bc=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus khusus 2×2; dasar determinan umum menyusul Bab 12–14.</p>

  <h4>Keterkaitan</h4>
  <p>Derivasi umum melalui adjugat dibahas Bab 16B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Reduksi matriks diperbesar dengan identitas</h3></summary>

  <p><strong>Catatan:</strong> Identitas adalah kumpulan target kolom yang harus dicapai untuk membangun pembalik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung A⁻¹ melalui [A|I].</p>

  <h4>Poin bahasan</h4>
  <p>n ruas kanan; operasi serentak; blok kiri I.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[A|Iₙ] → [Iₙ|A⁻¹] bila A invertibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan Gauss–Jordan Buku 07 → bawa seluruh kolom identitas → verifikasi hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>T=[1,2,0;0,1,3;0,0,1] memberi T⁻¹=[1,−2,6;0,1,−3;0,0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya matriks persegi; algoritme dasar dirujuk, bukan diajarkan ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai sudut pandang kolom Bab 3C dan banyak ruas kanan Buku 07 Bab 13. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Jejak elementer yang menghasilkan invers</h3></summary>

  <p><strong>Catatan:</strong> Hubungan jejak dan pembalik menjelaskan mengapa membawa identitas bekerja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pengali total adalah A⁻¹ ketika EA=I.</p>

  <h4>Poin bahasan</h4>
  <p>perkalian seluruh jejak; blok kanan; invers dua sisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E=Eₖ…E₁ dan EA=Iₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>catat E → cocokkan dengan blok kanan → gunakan invertibilitas persegi → periksa AE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk T Bab 10B, E=[1,−2,6;0,1,−3;0,0,1] memenuhi ET=TE=I₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada matriks persegi satu invers kiri cukup; buktikan lewat n pivot dan reduksi, bukan menganggap komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan produk operasi Bab 8D dan kriteria pivot dari Buku 07. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan blok kiri menjadi identitas</h3></summary>

  <p><strong>Catatan:</strong> Hasil negatif harus memiliki alasan struktural yang dapat diperiksa di luar jejak perhitungan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi singularitas saat reduksi invers.</p>

  <h4>Poin bahasan</h4>
  <p>pivot kurang dari n; baris nol koefisien; target tidak tercapai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>rank(A) lebih kecil dari n melarang A⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi A → hitung pivot → tunjukkan satu target kolom tidak tercapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[1,2;2,4] tidak dapat direduksi ke I₂; target e₂ tidak berada pada garis keluaran y=2x.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membaca blok kanan sebagai invers hanya karena reduksi sudah berhenti.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan saksi Bab 9C dengan konsistensi Buku 07 Bab 11. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Invers dari identitas polinomial pendek</h3></summary>

  <p><strong>Catatan:</strong> Syarat nilpoten membuat identitas berhingga dan bebas persoalan konvergensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun invers tanpa reduksi bila tersedia relasi yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>nilpoten; produk teleskopik; calon I−N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila N²=O, (I+N)(I−N)=I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>perluas dua produk → hapus N² → verifikasi pada contoh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>N=[0,1;0,0] memberi (I+N)⁻¹=[1,−1;0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai deret tak hingga atau mengklaim rumus berlaku bila N²≠O.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan contoh Bab 6D dan membedakannya dari invers I−C pada Bab 20D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Invers satu sisi pada matriks persegi panjang</h3></summary>

  <p><strong>Catatan:</strong> Contoh ukuran berbeda mencegah pembaca memperluas teorema persegi tanpa hipotesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan invers kiri, invers kanan dan invers dua sisi.</p>

  <h4>Poin bahasan</h4>
  <p>ukuran berbeda; hasil satu identitas; rank.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=[1,0,0;0,1,0], B=[1,0;0,1;0,0].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung AB dan BA → tulis kedua ukuran → nyatakan batas istilah invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>AB=I₂ tetapi BA=diag(1,1,0)≠I₃.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan pseudoinvers atau SVD; jangan menerapkan teorema satu sisi persegi di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Penegasan domain untuk pembatalan Bab 11D; pseudoinvers milik pembahasan lanjutan di luar buku. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Persamaan matriks dan penyelesaian sistem</h2></summary>

<p><strong>Catatan:</strong> Menempatkan invers pada sisi yang benar serta membedakan keberadaan, keunikan dan kompatibilitas.</p>

  <details>
  <summary><h3>A. Persamaan AX=B dengan pengali kiri</h3></summary>

  <p><strong>Catatan:</strong> Posisi A menentukan sisi tempat pembalik harus bekerja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan beberapa ruas kanan sebagai satu persamaan.</p>

  <h4>Poin bahasan</h4>
  <p>A persegi invertibel; X berbentuk n×p; perkalian kiri.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X=A⁻¹B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kurangi suku tambahan jika ada → kalikan kiri → substitusi AX.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1] memberi X=[1,1;−1,0].</p>

  <h4>Batas Cakupan</h4>
  <p>Jika A singular, formula tidak tersedia; konsistensi per kolom kembali ke Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai invers Bab 10 dan menjadi kasus banyak target pada Bab 20B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Persamaan XA=B dengan pengali kanan</h3></summary>

  <p><strong>Catatan:</strong> Dua persamaan serupa menghasilkan jawaban berbeda karena perkalian tidak komutatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan yang variabel matriksnya berada di kiri.</p>

  <h4>Poin bahasan</h4>
  <p>ukuran X; kalikan kanan; urutan tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X=BA⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis sisi pengali → kalikan kanan → verifikasi XA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1] memberi X=[−1,3;−1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>A harus persegi invertibel; A⁻¹B menjawab persamaan lain.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan Bab 11A untuk mencegah pemindahan faktor seperti skalar. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Persamaan dua sisi AXB=C</h3></summary>

  <p><strong>Catatan:</strong> Isolasi dilakukan langkah demi langkah agar tidak lahir rumus invers produk dengan urutan keliru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisolasi X dengan dua invers terurut.</p>

  <h4>Poin bahasan</h4>
  <p>invers kiri A; invers kanan B; bentuk X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X=A⁻¹CB⁻¹ bila A,B invertibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan kiri A⁻¹ → kalikan kanan B⁻¹ → substitusi dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1], C=I₂ memberi X=[1,−3;−1,4].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membalik C tanpa kebutuhan; A,B dapat berbeda ukuran persegi yang cocok dengan X.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 9D dan kedua sisi pembatalan Bab 11A–B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Pemulihan hukum pembatalan dengan invers</h3></summary>

  <p><strong>Catatan:</strong> Klaim skalar dipulihkan secara terbatas setelah hipotesisnya dibuat eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pembatalan sah di bawah hipotesis invertibel.</p>

  <h4>Poin bahasan</h4>
  <p>AB=AC; BA=CA; sisi pembalik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A invertibel memberi AB=AC ⇒ B=C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan dari sisi yang bersebelahan A → gunakan identitas → simpulkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1] dapat dibatalkan; A=[1,0;0,0] pada Bab 4F tidak dapat.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat invertibel cukup; jangan menganggap semua matriks tak nol memenuhi syarat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab contoh kegagalan Bab 4F dan menyiapkan pembuktian keunikan solusi Bab 11E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Keunikan Ax=b untuk semua ruas kanan</h3></summary>

  <p><strong>Catatan:</strong> Kuantor setiap b harus tertulis agar tidak bercampur dengan hasil satu soal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan x=A⁻¹b sekaligus eksistensi dan keunikan.</p>

  <h4>Poin bahasan</h4>
  <p>setiap b; calon solusi; pembatalan; satu b versus semua b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A invertibel iff Ax=b punya tepat satu solusi untuk setiap b∈ℝⁿ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>verifikasi A(A⁻¹b)=b → batalkan A pada dua solusi → gunakan n pivot untuk arah balik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], b=[5;3] memberi x=[2;1].</p>

  <h4>Batas Cakupan</h4>
  <p>Ekuivalensi ini bagi A persegi; suatu sistem tinggi juga dapat unik untuk b tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria determinan invertibel ditambahkan pada Bab 15A; sistem tinggi sudah ada di Buku 07. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Persamaan singular dengan beberapa kolom target</h3></summary>

  <p><strong>Catatan:</strong> Membawa beberapa target tidak menghilangkan kewajiban memeriksa masing-masing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kolom kompatibel dan tidak kompatibel.</p>

  <h4>Poin bahasan</h4>
  <p>AX=B per kolom; arah homogen; solusi matriks tidak selalu ada.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=[1,2;2,4] memerlukan b₂ⱼ=2b₁ⱼ bagi setiap j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi seluruh B → cek tiap kolom → parameterkan hanya jika semuanya lolos.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>B=[3,1;6,2] kompatibel; B=[3,1;6,3] tidak memberi X sama sekali.</p>

  <h4>Batas Cakupan</h4>
  <p>Satu kolom target gagal membuat seluruh persamaan matriks tidak punya solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai kompatibilitas Buku 07 Bab 13 dan membatasi penggunaan rumus Bab 11A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Determinan ukuran kecil dan maknanya</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan skalar determinan pada matriks persegi sebelum mengembangkan algoritme dan identitas umumnya.</p>

  <details>
  <summary><h3>A. Determinan sebagai skalar, bukan matriks</h3></summary>

  <p><strong>Catatan:</strong> Pembedaan jenis keluaran mencegah penyebut dan pembalik matriks saling tertukar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hasil det(A) dari A dan inversnya.</p>

  <h4>Poin bahasan</h4>
  <p>domain persegi; nilai bertanda; notasi det.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det([a])=a dan det([a,b;c,d])=ad−bc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek persegi → tentukan ukuran kecil → hitung skalar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1] memberi det(A)=1, bukan matriks [1] sebagai invers A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mendefinisikan determinan biasa untuk matriks persegi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan invers Bab 10A dan koefisien pada Bab 16. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>B. Determinan dua kali dua dan tanda</h3></summary>

  <p><strong>Catatan:</strong> Pasangan baris terbalik memberi persiapan konkret bagi aturan pertukaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ad−bc dengan urutan yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>dua hasil kali; pengurangan; tanda orientasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ=ad−bc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis produk diagonal → kurangkan → cek saat baris ditukar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>det([1,2;3,4])=−2, sedangkan det([3,4;1,2])=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanda negatif sah; jangan mengambil nilai mutlak kecuali menanyakan ukuran geometri.</p>

  <h4>Keterkaitan</h4>
  <p>Tanda umum dibuktikan melalui sifat determinan Bab 13A; luas memakai mutlak pada Bab 12E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>C. Rumus enam suku dan Sarrus tiga kali tiga</h3></summary>

  <p><strong>Catatan:</strong> Mnemonik diperbolehkan sesudah domainnya dibatasi secara tegas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung determinan 3×3 tanpa memperluas aturan ke ukuran lain.</p>

  <h4>Poin bahasan</h4>
  <p>tiga suku positif; tiga negatif; batas Sarrus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(A)=a₁₁a₂₂a₃₃+a₁₂a₂₃a₃₁+a₁₃a₂₁a₃₂−a₁₃a₂₂a₃₁−a₁₁a₂₃a₃₂−a₁₂a₂₁a₃₃.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis enam suku → beri tanda → jumlahkan → cek metode lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>G=[1,2,3;0,4,5;1,0,6] mempunyai det(G)=22.</p>

  <h4>Batas Cakupan</h4>
  <p>Sarrus hanya 3×3; untuk 4×4 gunakan reduksi atau kofaktor.</p>

  <h4>Keterkaitan</h4>
  <p>G dihitung ulang dengan kofaktor pada Bab 14C–D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>D. Determinan nol dan hilangnya informasi</h3></summary>

  <p><strong>Catatan:</strong> Dua pemeriksaan memberi makna pada nol tanpa memerlukan geometri sebagai bukti tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan contoh determinan nol dengan singularitas konkret.</p>

  <h4>Poin bahasan</h4>
  <p>kolom proporsional; vektor dimatikan; noninvertibel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det([1,2;2,4])=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung det → temukan v≠0 dengan Av=0 → jelaskan gagal pembalikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>v=[−2;1] menjadi saksi bagi matriks tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tidak menggantikan teorema umum det(A)=0 iff singular yang dibahas Bab 15A.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai saksi Bab 9C dan mendahului kriteria umum Bab 15A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>E. Luas sebagai nilai mutlak determinan</h3></summary>

  <p><strong>Catatan:</strong> Tanda dan ukuran dipisahkan agar pembaca tidak menjawab luas negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan faktor ukuran tanpa menghilangkan tanda aljabar.</p>

  <h4>Poin bahasan</h4>
  <p>kolom sisi; paralelogram; segitiga separuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>luas paralelogram=|det([u v])|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>susun kolom vektor sisi → hitung det → ambil mutlak → bagi dua untuk segitiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>u=[1;3],v=[2;4] memberi luas 2 dan luas segitiga 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya interpretasi ringkas di ℝ²; teori geometri dan perubahan variabel integral tidak diambil alih.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi makna bagi faktor skala Bab 15B; aplikasi geometris lebih jauh berada di cabang Geometri. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Determinan melalui operasi baris</h2></summary>

<p><strong>Catatan:</strong> Menurunkan hasil segitiga dengan buku besar faktor sehingga ekuivalensi baris tidak disalahartikan sebagai nilai determinan tetap.</p>

  <details>
  <summary><h3>A. Tiga sifat operasi dan normalisasi</h3></summary>

  <p><strong>Catatan:</strong> Dasar aksiomatik diumumkan agar sifat awal tidak dibuktikan secara melingkar dari rumus yang belum ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan karakterisasi determinan secara eksplisit.</p>

  <h4>Poin bahasan</h4>
  <p>det(I)=1; tukar tanda; skala satu baris; penambahan kelipatan tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det adalah fungsi unik pada matriks persegi yang memenuhi empat sifat tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan sifat sebagai dasar → terapkan satu per satu → bedakan dari invariansi solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=[2,1;1,1], pertukaran dua baris mengubah 1 menjadi −1.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksistensi/keunikan dapat dibuktikan induktif melalui kofaktor Bab 14; bukan diasumsikan bagi fungsi sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikuti fungsi operasi elementer Bab 8 dan diperkaya konstruksi kofaktor Bab 14. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>B. Penskalaan satu baris dan pencatatan faktor</h3></summary>

  <p><strong>Catatan:</strong> Buku besar faktor diarahkan kembali ke matriks awal, bukan berhenti pada angka terakhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak det sesudah satu baris dikalikan c.</p>

  <h4>Poin bahasan</h4>
  <p>det baru c kali lama; pemulihan faktor; c≠0 pada eliminasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jika U diperoleh dari A dengan Rᵢ←cRᵢ maka det(U)=c det(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>catat c → hitung det matriks baru → bagi c saat kembali ke A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], skala baris pertama 2 memberi [4,2;1,1] dengan det 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Skala satu baris berbeda dari cA yang menskalakan semua baris.</p>

  <h4>Keterkaitan</h4>
  <p>Faktor semua baris menghasilkan rumus Bab 15B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>C. Penambahan kelipatan baris tanpa perubahan</h3></summary>

  <p><strong>Catatan:</strong> Operasi eliminasi yang paling sering dipakai memiliki biaya faktor satu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan matriks sambil menjaga determinan.</p>

  <h4>Poin bahasan</h4>
  <p>baris berbeda; kelipatan; nol target.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(Rᵢ+kRⱼ)=det(A) untuk i≠j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih target → ubah seluruh baris → pertahankan nilai det.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;4,4] dengan R₂←R₂−2R₁ menjadi [2,1;0,2], kedua det 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengganti baris dengan jumlah yang melibatkan hilangnya koefisien diri tidak otomatis operasi elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan jejak elementer Bab 8C dan faktorisasi LU Bab 17A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>D. Determinan segitiga dan diagonal nol</h3></summary>

  <p><strong>Catatan:</strong> Syarat bentuk ditulis sebelum cara cepat agar diagonal tidak dianggap cukup untuk semua matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali diagonal dengan syarat bentuk.</p>

  <h4>Poin bahasan</h4>
  <p>segitiga atas/bawah; nol diagonal; matriks singular.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(U)=∏ᵢuᵢᵢ untuk U segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek semua entri di bawah/atas diagonal nol → kalikan diagonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>det([2,5,1;0,−3,4;0,0,2])=−12.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai hasil kali diagonal pada matriks umum yang belum ditriangulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini dipakai mengembalikan determinan A pada Bab 13E dan faktor U Bab 17E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>E. Eliminasi dengan pertukaran dan faktor gabungan</h3></summary>

  <p><strong>Catatan:</strong> Contoh memakai kedua jenis biaya sekaligus untuk menguji ketelitian pencatatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memulihkan determinan asal dari hasil segitiga.</p>

  <h4>Poin bahasan</h4>
  <p>banyak pertukaran s; produk skala q; det(U).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(A)=(−1)ˢdet(U)/q bila q adalah produk skala baris yang dilakukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>catat tiap perubahan → triangulasi → hitung diagonal → koreksi tanda dan faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[0,2;3,4], tukar baris lalu skala baris kedua 1/2 memberi U=[3,4;0,1], sehingga det(A)=−6.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika tidak ada penskalaan, q=1; jangan mengalikan ulang faktor yang telah dibatalkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding independen bagi ekspansi kofaktor Bab 14 dan PA=LU Bab 17D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>F. Mendeteksi nol dari baris dependen</h3></summary>

  <p><strong>Catatan:</strong> Menemukan hubungan data dapat lebih efektif daripada mengembangkan rumus panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan alasan det nol tanpa perhitungan lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>baris sama; kelipatan; kombinasi; baris nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>kombinasi baris yang menghasilkan baris nol memberi det(A)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari relasi → lakukan operasi tak mengubah nol/tidak nol → tunjukkan bentuk singular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[1,2,3;2,4,6;0,1,1] mempunyai det 0 karena baris kedua dua kali pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Banyak entri tidak nol tidak menjamin det tidak nol.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai redundansi Buku 07 dan disatukan dengan kriteria invertibel Bab 15A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Minor, kofaktor, dan ekspansi Laplace</h2></summary>

<p><strong>Catatan:</strong> Membangun rumus rekursif serta strategi memilih baris/kolom dengan tanda yang dapat diaudit.</p>

  <details>
  <summary><h3>A. Submatriks terhapus dan determinan minor</h3></summary>

  <p><strong>Catatan:</strong> Pembedaan nama matriks dan bilangannya menghindari kesalahan tipe pada ekspansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk minor tanpa menukar baris yang tersisa.</p>

  <h4>Poin bahasan</h4>
  <p>hapus satu baris dan kolom; urutan tersisa; notasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Âᵢⱼ adalah matriks terhapus, Mᵢⱼ=det(Âᵢⱼ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tandai i,j → hapus keduanya → pertahankan urutan → hitung det kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk G=[1,2,3;0,4,5;1,0,6], M₁₂=det([0,5;1,6])=−5.</p>

  <h4>Batas Cakupan</h4>
  <p>Minor di sini bilangan determinan; beberapa sumber menyebut matriks terhapus sebagai minor, sehingga konvensi dicatat.</p>

  <h4>Keterkaitan</h4>
  <p>Tanda tambahan diberikan melalui kofaktor Bab 14B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>B. Pola tanda kofaktor dan matriks kofaktor</h3></summary>

  <p><strong>Catatan:</strong> Kasus minor negatif pada posisi negatif menunjukkan dua tanda dapat saling membatalkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Cᵢⱼ dengan tanda posisi.</p>

  <h4>Poin bahasan</h4>
  <p>papan tanda; indeks mulai satu; matriks C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cᵢⱼ=(−1)ⁱ⁺ʲMᵢⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung minor → tentukan paritas i+j → beri tanda → susun C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>bagi G Bab 14A, C=[24,5,−4;−12,3,2;−2,−5,4].</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks kofaktor belum adjugat sebelum ditranspose.</p>

  <h4>Keterkaitan</h4>
  <p>Transpose C membentuk adjugat pada Bab 16A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>C. Ekspansi sepanjang satu baris</h3></summary>

  <p><strong>Catatan:</strong> Ekspansi satu baris menurunkan persoalan ukuran besar menjadi determinan lebih kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung det dengan ΣaᵢⱼCᵢⱼ.</p>

  <h4>Poin bahasan</h4>
  <p>baris tetap; pasangan entri-kofaktor; rekursi ukuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(A)=ΣⱼaᵢⱼCᵢⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih satu baris → hitung suku tak nol → jumlahkan dengan tanda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>baris pertama G memberi 1·24+2·5+3·(−4)=22.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengalikan kofaktor dari baris berbeda dengan entri baris yang dipilih.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus enam suku Bab 12C merupakan kasus khusus ekspansi ini. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>D. Ekspansi sepanjang satu kolom</h3></summary>

  <p><strong>Catatan:</strong> Pengujian dua lintasan mengurangi risiko satu pola salah tanda yang terus terulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil sama melalui kolom berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>kolom tetap; indeks i berjalan; independensi pilihan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(A)=ΣᵢaᵢⱼCᵢⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih kolom berisi nol → hitung suku tersisa → bandingkan baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>kolom pertama G memberi 1·24+0·(−12)+1·(−2)=22.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan pilihan ekspansi adalah teorema, bukan dugaan dari satu contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan baris/kolom dijelaskan melalui transpose determinan pada Bab 15E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>E. Ekspansi jarang untuk ukuran empat</h3></summary>

  <p><strong>Catatan:</strong> Ukuran empat memaksa pemilihan metode yang tidak bergantung mnemonik tiga diagonal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan banyak nol untuk mengurangi kerja rekursif.</p>

  <h4>Poin bahasan</h4>
  <p>baris jarang; minor 3×3; pemilihan strategi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(diag(G,2))=2 det(G).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih baris terakhir → sisakan minor G → hitung → cek reduksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag([1,2,3;0,4,5;1,0,6],2) mempunyai det 44.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas Sarrus ke 4×4; identitas blok umum dibahas sesudahnya.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil cocok dengan determinan blok diagonal pada Bab 18A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>F. Konstruksi dan keunikan fungsi determinan</h3></summary>

  <p><strong>Catatan:</strong> Bab ini menutup alasan bahwa empat sifat dasar benar-benar menentukan satu fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun argumen induksi bagi sifat determinan.</p>

  <h4>Poin bahasan</h4>
  <p>basis ukuran satu; multilinear per baris; alternasi; normalisasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>mulai det([a])=a dan gunakan ekspansi kolom pertama secara rekursif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan multilinear dengan induksi → buktikan nol bila dua baris sama dan tanda pertukaran → cek det(I)=1 → gunakan reduksi untuk keunikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>langkah dasar konstruksi: det([a b;c d]) = a·det([d]) − c·det([b]) = ad − bc. Ilustrasi multilinear pada ukuran 2: mengganti baris pertama dengan jumlah (a+a′, b+b′) memberi (a+a′)d − c(b+b′) = (ad − cb) + (a′d − cb′), yaitu jumlah kedua determinan; dua baris sama [a,b;a,b] memberi ab − ab = 0 (alternasi). Titik induksi: andaikan sifat multilinear dan alternasi berlaku bagi minor (n−1)×(n−1); ekspansi kolom pertama mewariskannya ke baris pertama, dan pertukaran dua baris lain diwarisi dari tanda minor yang bersesuaian. Sebagai pelengkap (bukan bukti): fungsi yang hanya mengalikan diagonal gagal pada [0,1;1,0] karena memberi 0 alih-alih −1.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti harus mencakup baris pertama dan baris lain dalam rekursi; contoh angka bukan bukti eksistensi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengisi dasar teoretis Bab 13A; multilinear digunakan untuk Cramer pada Bab 16D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Identitas determinan dan syarat invertibel</h2></summary>

<p><strong>Catatan:</strong> Menyatukan reduksi dan sifat fungsi untuk memperoleh identitas yang sah serta menolak analogi penjumlahan.</p>

  <details>
  <summary><h3>A. Determinan tak nol ekuivalen invertibel</h3></summary>

  <p><strong>Catatan:</strong> Tiga bahasa yang telah dipelajari kini disatukan tanpa menganggap det sebagai algoritme tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan det(A)≠0 iff rank(A)=n iff A invertibel.</p>

  <h4>Poin bahasan</h4>
  <p>n pivot; diagonal segitiga; invers dari identitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A∈ℝ^{n×n} dan rank(A) jumlah pivot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi dengan operasi invertibel → bedakan pivot penuh dan baris nol → gunakan Bab 10B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;1,1] invertibel karena det 1; [1,2;2,4] tidak karena det 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema untuk A persegi; tidak dipakai untuk menentukan konsistensi semua sistem singular hanya dari det.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 9C, Bab 10B–D, dan rank dari Buku 07. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>B. Skala seluruh matriks dan homogenitas derajat n</h3></summary>

  <p><strong>Catatan:</strong> Kasus matriks kecil mematahkan dugaan bahwa determinan linear terhadap seluruh matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan det(cA)=cⁿdet(A).</p>

  <h4>Poin bahasan</h4>
  <p>n baris terskala; c=0; perbedaan satu baris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A:n×n memberi det(cA)=cⁿdet(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>terapkan sifat skala pada setiap baris → kalikan faktor → tangani c=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1] memberi det(2A)=4, bukan 2.</p>

  <h4>Batas Cakupan</h4>
  <p>n≥1; pangkat n berasal dari jumlah baris, bukan banyak entri.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan skala satu baris Bab 13B dan contoh penjumlahan Bab 15F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>C. Determinan produk melalui matriks elementer</h3></summary>

  <p><strong>Catatan:</strong> Pemisahan kasus menjaga bukti dari pembagian oleh bilangan yang mungkin nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan det(AB)=det(A)det(B).</p>

  <h4>Poin bahasan</h4>
  <p>faktor singular; faktor invertibel; jejak elementer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>untuk A,B:n×n, det(AB)=det(A)det(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bila B singular gunakan v≠0 yang dimatikan B → AB singular; bila B invertibel gunakan karakterisasi fungsi det(CB)/det(B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], B=[1,2;0,1] memberi det(AB)=1·1=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kasus singular tidak membagi det(B); kesamaan determinan tidak berarti AB=BA.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar det invers/pangkat pada Bab 15D dan determinan blok Bab 18D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>D. Determinan invers dan pangkat</h3></summary>

  <p><strong>Catatan:</strong> Kasus nol dan negatif dipisahkan agar notasi pangkat tidak menyembunyikan domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung det(A⁻¹) serta det(Aᵏ) dengan hipotesis tepat.</p>

  <h4>Poin bahasan</h4>
  <p>produk identitas; eksponen negatif; A⁰.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(A⁻¹)=1/det(A); det(Aᵏ)=det(A)ᵏ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan AA⁻¹=I → kalikan berulang → catat syarat untuk k lebih kecil dari 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>D=diag(2,3) memberi det(D⁻¹)=1/6 dan det(D²)=36.</p>

  <h4>Batas Cakupan</h4>
  <p>A⁰=I untuk semua A; rumus det(A)⁰ tidak dipakai sebagai angka 0⁰ jika A singular.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai invers Bab 9E dan produk determinan Bab 15C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>E. Determinan transpose dan operasi kolom</h3></summary>

  <p><strong>Catatan:</strong> Alat hitung determinan lebih luas daripada operasi yang boleh diterapkan pada sistem tanpa pelabelan ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan aturan kolom dari det(Aᵀ)=det(A).</p>

  <h4>Poin bahasan</h4>
  <p>transpose; tanda pertukaran kolom; skala kolom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(Aᵀ)=det(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan melalui karakterisasi atau ekspansi → terjemahkan operasi kolom menjadi baris transpose.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>G=[1,2,3;0,4,5;1,0,6] dan Gᵀ keduanya det 22.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi kolom untuk menghitung det tidak otomatis mempertahankan himpunan solusi Ax=b dengan label tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai transpose Bab 5C dan batas operasi kolom Buku 07 Bab 3F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>F. Determinan jumlah bukan jumlah determinan</h3></summary>

  <p><strong>Catatan:</strong> Pembaca menghubungkan contoh gagal dengan lokasi tepat dari syarat yang dilanggar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat contoh tandingan dan menjelaskan multilinear per baris.</p>

  <h4>Poin bahasan</h4>
  <p>perubahan banyak baris; suku silang; bukan aditif global.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(A+B) umumnya tidak sama det(A)+det(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil A=B=I₂ → hitung kedua sisi → bedakan dari perubahan satu baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>det(I₂+I₂)=4 sedangkan det(I₂)+det(I₂)=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menolak linearitas pada satu baris ketika baris lain tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan multilinear Bab 14F dan homogenitas Bab 15B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Adjugat dan aturan Cramer</h2></summary>

<p><strong>Catatan:</strong> Menggunakan kofaktor untuk identitas teoretis serta sistem kecil tanpa mengklaimnya sebagai algoritme numerik unggul.</p>

  <details>
  <summary><h3>A. Adjugat sebagai transpose kofaktor</h3></summary>

  <p><strong>Catatan:</strong> Matriks yang tampak hampir sama dapat gagal menjadi calon pembalik bila transpose terlewat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk adj(A) dengan indeks yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>matriks kofaktor C; transpose; indeks terbalik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>adj(A)=Cᵀ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung C → transpose → cek posisi luar diagonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[3,1;2,1] memiliki C=[1,−2;−1,3] dan adj(A)=[1,−1;−2,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Adjugat bukan adjoint konjugat; istilah dibedakan dari materi kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 14B dan menyediakan numerator invers pada Bab 16B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>B. Identitas adjugat termasuk kasus singular</h3></summary>

  <p><strong>Catatan:</strong> Pemisahan identitas dan operasi pembagian membuat kasus batas tetap bermakna.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan A adj(A)=adj(A)A=det(A)I.</p>

  <h4>Poin bahasan</h4>
  <p>diagonal dari ekspansi; luar diagonal dari baris/kolom berulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila det(A)≠0, A⁻¹=adj(A)/det(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>baca entri produk → gunakan ekspansi untuk diagonal → gunakan dua baris sama untuk luar diagonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A=[1,2;2,4], adj(A)=[4,−2;−2,1] dan kedua produk nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas tetap berlaku saat singular, tetapi pembagian det tidak diperbolehkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 13F, Bab 14C dan syarat invertibel Bab 15A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>C. Cramer pada sistem dua dan tiga variabel</h3></summary>

  <p><strong>Catatan:</strong> Penggantian satu kolom membedakan koefisien yang diminta tanpa menyusun seluruh invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat solusi dengan penggantian kolom.</p>

  <h4>Poin bahasan</h4>
  <p>Aⱼ dari kolom j diganti b; penyebut bersama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>xⱼ=det(Aⱼ)/det(A) untuk det(A)≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek det(A) → ganti satu kolom dengan b tanpa mengubah yang lain → hitung rasio → substitusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], b=[5;3]: det(A₁)=2, det(A₂)=1, sehingga x=[2;1].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengganti baris; metode dipakai untuk sistem kecil eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Konsistensi dan verifikasi merujuk Bab 11E serta Buku 07. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>D. Pembuktian Cramer melalui multilinear kolom</h3></summary>

  <p><strong>Catatan:</strong> Bukti menonjolkan mekanisme pemilihan satu suku alih-alih hafalan rasio.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa numerator memilih tepat satu bobot.</p>

  <h4>Poin bahasan</h4>
  <p>b=Σxₖaₖ; kolom berulang; suku tersisa j.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(Aⱼ)=xⱼdet(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ganti kolom j dengan b → uraikan multilinear → semua k≠j memuat kolom sama → bagi det(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>terapkan argumen simbolik untuk j=2 pada A=[2,1;1,1] dan b=[5;3].</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan telah dijamin det(A)≠0; sampel bukan pengganti argumen umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 14F, operasi kolom Bab 15E, dan batas pembagian Bab 15A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

  <details>
  <summary><h3>E. Mengapa Cramer tidak mengklasifikasi semua kasus singular</h3></summary>

  <p><strong>Catatan:</strong> Kasus sangat degenerat memperlihatkan kelemahan kriteria yang sering dipakai tanpa syarat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak inferensi tak hingga dari semua numerator nol.</p>

  <h4>Poin bahasan</h4>
  <p>penyebut nol; contoh rank rendah; kembali ke eliminasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>rasio 0/0 tidak mendefinisikan solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek det nol → jangan membagi → uji kompatibilitas dengan rank atau persamaan asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=O₂₂,b=[1;0] membuat det(A),det(A₁),det(A₂) semuanya nol tetapi Ax=b tidak konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Singular dapat kosong atau tak hingga; gunakan Buku 07, bukan pola numerator saja.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kompatibilitas Bab 11F dan kriteria rank Buku 07 Bab 10. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 5 (Determinants).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Faktorisasi segitiga secara aljabar eksak</h2></summary>

<p><strong>Catatan:</strong> Mengemas jejak eliminasi menjadi LU atau PA=LU pada contoh kecil, tanpa algoritme numerik produksi.</p>

  <details>
  <summary><h3>A. Membangun L dari satu pengali eliminasi</h3></summary>

  <p><strong>Catatan:</strong> Faktor L menyimpan pembalikan operasi, bukan menyalin tanda dari E secara membuta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh A=LU dari E A=U.</p>

  <h4>Poin bahasan</h4>
  <p>invers E; diagonal L satu; pengali positif kembali.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=[2,1;4,4], E=[1,0;−2,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung U=EA → bentuk L=E⁻¹ → kalikan LU untuk memeriksa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>L=[1,0;2,1], U=[2,1;0,2], LU=A.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tanpa pertukaran; tidak mengklaim semua A memiliki LU tanpa pivot.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai matriks elementer Bab 8C dan menyediakan sistem bertingkat Bab 17C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Urutan invers jejak dan faktor bawah</h3></summary>

  <p><strong>Catatan:</strong> Contoh bawah menyorot perubahan baris antara yang memengaruhi pengali berikutnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan L sebagai invers produk eliminasi.</p>

  <h4>Poin bahasan</h4>
  <p>E₂E₁A=U; L=E₁⁻¹E₂⁻¹; pengali bawah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jejak k operasi memberi L=E₁⁻¹…Eₖ⁻¹ bila tidak membutuhkan permutasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>balik urutan produk → gabungkan pengali bawah → cek hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[1,0,0;2,1,0;3,4,1] memerlukan tiga penghilangan entri bawah dan memberi L=A,U=I₃; pengali terakhir perlu mempertimbangkan baris yang telah berubah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan angka setiap posisi L selalu salinan langsung satu jejak yang memakai pertukaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan pembalikan invers Bab 9D dan membatasi generalisasi sebelum Bab 17D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan Ly=b lalu Ux=y</h3></summary>

  <p><strong>Catatan:</strong> Perantara y bukan solusi x dan perlu diberi nama agar dua tahap tidak tertukar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan faktor yang sama pada target berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>substitusi maju; substitusi balik; y perantara.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=LU memberi LUx=b, Ly=b dan Ux=y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>selesaikan sistem bawah → selesaikan sistem atas → uji Ax.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;4,4], b=[5;12] memberi y=[5;2], x=[2;1].</p>

  <h4>Batas Cakupan</h4>
  <p>Substitusi dasar sudah dipelajari Buku 07; di sini fokus kegunaan faktor yang disimpan.</p>

  <h4>Keterkaitan</h4>
  <p>Banyak target dapat menggunakan L,U yang sama seperti gagasan Buku 07 Bab 13. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Pertukaran dan bentuk PA=LU</h3></summary>

  <p><strong>Catatan:</strong> Kegagalan membawa permutasi ke b adalah kesalahan model sistem, bukan kesalahan faktorisasi semata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga permutasi ruas kanan ketika LU perlu pertukaran.</p>

  <h4>Poin bahasan</h4>
  <p>P A; P b; perubahan urutan; P⁻¹=Pᵀ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PA=LU memberi Ly=Pb lalu Ux=y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih P dari pertukaran → faktorkan PA → ubah b dengan P yang sama → verifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[0,1;2,3], P=[0,1;1,0], L=I₂,U=[2,3;0,1], b=[1;5] memberi x=[1;1].</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh hanya pertukaran sederhana; tidak mengimplementasikan pivoting numerik atau algoritme PLU umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 8A, Bab 8E dan penempatan ruas kanan Buku 07. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Determinan dari faktor segitiga dan permutasi</h3></summary>

  <p><strong>Catatan:</strong> Rumus singkat berasal dari identitas produk sehingga faktor yang hilang dapat ditelusuri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung det(A) dari PA=LU.</p>

  <h4>Poin bahasan</h4>
  <p>det(P)=±1; det(L)=1; diagonal U.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(A)=det(P)∏uᵢᵢ bila L unit bawah dan P permutasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung tanda P → kalikan diagonal U → cocokkan metode langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[0,1;2,3] pada Bab 17D mempunyai det −2.</p>

  <h4>Batas Cakupan</h4>
  <p>Unit diagonal L harus dinyatakan; bila L tidak unit, det(L) harus ikut.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 13D dan Bab 15C; dibandingkan buku besar operasi Bab 13E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Invers blok dan komplemen Schur</h2></summary>

<p><strong>Catatan:</strong> Mengembangkan pengayaan blok dengan syarat invertibilitas tertulis pada setiap langkah pembagian.</p>

  <details>
  <summary><h3>A. Invers dan determinan blok diagonal</h3></summary>

  <p><strong>Catatan:</strong> Dua pernyataan serupa dipisahkan menurut hipotesis yang sungguh diperlukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dua blok independen.</p>

  <h4>Poin bahasan</h4>
  <p>A,D persegi; invers masing-masing; produk det.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>diag(A,D)⁻¹=diag(A⁻¹,D⁻¹), det=det(A)det(D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek kedua blok invertibel untuk invers → kalikan blok → hitung det.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>diag([2],I₂) mempunyai invers diag([1/2],I₂) dan det 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus determinan tetap sah bila satu blok singular; rumus invers tidak.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas struktur blok Bab 7C dengan identitas produk Bab 15C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Eliminasi blok dan definisi Schur</h3></summary>

  <p><strong>Catatan:</strong> Rumus diturunkan dari persamaan agar lokasi setiap faktor dapat diaudit lewat ukuran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan S=D−CA⁻¹B dari persamaan blok.</p>

  <h4>Poin bahasan</h4>
  <p>A invertibel; ukuran S; eliminasi variabel x.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ax+By=f,Cx+Dy=g ⇒ Sy=g−CA⁻¹f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>isolasi x=A⁻¹(f−By) → substitusi → jaga urutan faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=2I₂,B=C=I₂,D=3I₂ memberi S=(5/2)I₂.</p>

  <h4>Batas Cakupan</h4>
  <p>A harus invertibel untuk definisi berbasis A ini; D tidak harus invertibel.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 7B dan persamaan pengali kiri Bab 11A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Invers blok segitiga</h3></summary>

  <p><strong>Catatan:</strong> Tanda dan urutan blok silang berasal dari persamaan, bukan analogi kebalikan entri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun pembalik matriks dengan satu blok silang.</p>

  <h4>Poin bahasan</h4>
  <p>A,D invertibel; blok −A⁻¹BD⁻¹.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[A B;0 D]⁻¹=[A⁻¹ −A⁻¹BD⁻¹;0 D⁻¹].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tetapkan blok diagonal pembalik → tentukan blok silang dari produk nol → cek dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>[2,1;0,3]⁻¹=[1/2,−1/6;0,1/3].</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan faktor tidak diubah; A dan D boleh berbeda ukuran persegi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7D dan menjadi kasus C=0 dalam faktorisasi Bab 18D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Determinan blok melalui faktorisasi Schur</h3></summary>

  <p><strong>Catatan:</strong> Faktorisasi memberi bukti sekaligus cara memeriksa syarat, bukan rumus tunggal yang harus dipercaya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan det(M)=det(A)det(S) di bawah syarat A invertibel.</p>

  <h4>Poin bahasan</h4>
  <p>M=[A B;C D]; S=D−CA⁻¹B; faktor unit segitiga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M=[I 0;CA⁻¹ I]diag(A,S)[I A⁻¹B;0 I].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan tiga faktor → gunakan determinan faktor unit satu → peroleh rumus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M=[2I₂ I₂;I₂ 3I₂] mempunyai det 25.</p>

  <h4>Batas Cakupan</h4>
  <p>S boleh singular untuk rumus det; jangan menulis det(AD−BC) tanpa syarat komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab contoh tandingan Bab 7E dan memakai multiplicativity Bab 15C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Menyelesaikan sistem blok dengan syarat tambahan</h3></summary>

  <p><strong>Catatan:</strong> Pembalikan sistem blok memerlukan syarat tambahan yang tidak diperlukan sekadar menghitung determinan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh x,y ketika A dan S invertibel.</p>

  <h4>Poin bahasan</h4>
  <p>Sy=g−CA⁻¹f; x=A⁻¹(f−By); verifikasi dua persamaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila A,S invertibel maka M invertibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung ruas kanan tereduksi → selesaikan y → pulihkan x → uji kedua blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>M Bab 18D dengan f=[3;3],g=[4;4] memberi x=[1;1],y=[1;1].</p>

  <h4>Batas Cakupan</h4>
  <p>Jika A invertibel dan S singular, M singular; sistem dapat kosong atau tak hingga menurut kompatibilitas, bukan diselesaikan dengan S⁻¹.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 18B–D dan kriteria solusi unik Bab 11E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Matriks berparameter dan kasus singular</h2></summary>

<p><strong>Catatan:</strong> Menggunakan determinan untuk menemukan parameter kritis lalu kembali ke sistem asal untuk mengklasifikasi solusi pada titik kritis.</p>

  <details>
  <summary><h3>A. Domain invers dari polinomial determinan</h3></summary>

  <p><strong>Catatan:</strong> Pencarian domain harus dilakukan sebelum rumus pecahan dianggap berlaku untuk semua t.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai parameter yang mengizinkan invers.</p>

  <h4>Poin bahasan</h4>
  <p>t tetap; det polinomial; nilai kritis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A(t)=[t,1;1,t], det=t²−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung det simbolik → faktorkan → tulis t≠1,−1 → cek nilai acuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>t=2 memberi A⁻¹=(1/3)[2,−1;−1,2].</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter adalah koefisien tetap per matriks; teori polinomial karakteristik bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 10A dan pembagian kasus Buku 07 Bab 12. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Rumus invers dengan pengecualian eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi simbolik membuktikan satu keluarga sekaligus, sedangkan nilai contoh hanya pemeriksa tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun A(t)⁻¹ dan memverifikasi identitas simbolik.</p>

  <h4>Poin bahasan</h4>
  <p>adjugat polinomial; penyebut t²−1; dua produk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A(t)⁻¹=(t²−1)⁻¹[t,−1;−1,t].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan numerator dengan A → dapatkan (t²−1)I → bagi hanya di domain sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>t=0 memberi [0,1;1,0] sebagai inversnya sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyederhanakan faktor dengan menghapus nilai parameter yang tetap perlu dianalisis.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan identitas adjugat Bab 16B dan domain Bab 19A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Sistem pada dua parameter kritis</h3></summary>

  <p><strong>Catatan:</strong> Ruas kanan harus tetap diperiksa setelah parameter singular ditemukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasi Ax=b ketika rumus invers tidak tersedia.</p>

  <h4>Poin bahasan</h4>
  <p>t=1; t=−1; kompatibilitas b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b=[1;1] memberi kasus berbeda pada dua nilai kritis A(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>t=1: x+y=1; t=−1: −x+y=1 dan x−y=1 konflik → tulis keluarga atau kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada t=1, (x,y)=(1−s,s); pada t=−1 tidak ada solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>det nol hanya memberi noninvertibel, bukan langsung memberi status konsistensi bagi b tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai klasifikasi rank Buku 07 dan batas Cramer Bab 16E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh ruas kanan pada parameter yang sama</h3></summary>

  <p><strong>Catatan:</strong> Data yang berubah harus diidentifikasi agar kesimpulan dari satu sistem tidak dipinjam ke sistem lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua b untuk matriks singular tetap.</p>

  <h4>Poin bahasan</h4>
  <p>keluaran yang dicapai; konflik; pangkal berubah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A(−1)=[−1,1;1,−1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan b=[1;1] dan b=[1;−1] → reduksi masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>b=[1;−1] memberi (x,y)=(s,1+s), berbeda dari konflik untuk b=[1;1].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menganggap det sebagai fungsi dari b; det hanya milik A.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 11F dan gagasan banyak ruas kanan Buku 07 Bab 13. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Parameter dalam struktur segitiga</h3></summary>

  <p><strong>Catatan:</strong> Struktur menyederhanakan perhitungan tetapi tidak menghapus kewajiban menyatakan domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan bentuk untuk mendeteksi nilai kritis tanpa membagi pivot prematur.</p>

  <h4>Poin bahasan</h4>
  <p>diagonal t dan t−2; faktor det; entri silang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U(t)=[t,1;0,t−2], det=t(t−2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>baca det → pisahkan t=0,2 → tulis invers hanya untuk t lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>t=3 memberi U⁻¹=[1/3,−1/3;0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Adanya entri silang 1 tidak menyelamatkan invertibilitas saat salah satu diagonal nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan determinan segitiga Bab 13D dan invers segitiga Bab 18C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Determinan kecil tidak cukup mengukur kepekaan</h3></summary>

  <p><strong>Catatan:</strong> Ukuran determinan bergantung skala sehingga tidak menjadi skor universal kestabilan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyangkal pengukuran kondisi hanya dari besar det.</p>

  <h4>Poin bahasan</h4>
  <p>skala; dua matriks; galat data relatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(εI₂)=ε² meski penskalaan seragam; diag(ε,1/ε) berdet 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan arah penskalaan → hitung invers → pisahkan det dari kondisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ε=1/1000: det(εI₂)=1/1000000 sedangkan det(diag(ε,1/ε))=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mendefinisikan ambang kondisi numerik; teori norm/kondisi dan algoritmenya di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan peringatan residu versus galat Buku 07 Bab 17 dan membatasi interpretasi rumus invers Bab 16. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Tugas integratif dan pemilihan metode</h2></summary>

<p><strong>Catatan:</strong> Memadukan operasi, invers, faktor dan determinan dalam masalah baru dengan bukti domain serta pemeriksaan akhir yang terpisah.</p>

  <details>
  <summary><h3>A. Rangkaian dua tahap dengan data persegi panjang</h3></summary>

  <p><strong>Catatan:</strong> Tugas menuntut kesesuaian ukuran serta kesesuaian nilai secara bersamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan hasil produk dan menjelaskan arti urutan tahap.</p>

  <h4>Poin bahasan</h4>
  <p>ukuran tahap; aksi pada masukan; verifikasi satu produk lengkap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R=[1,0,2;0,1,1], Q=[1,2;0,1;1,0].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tentukan RQ → gunakan pada x → bandingkan R(Qx).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>RQ=[3,2;1,1], x=[2;1] menghasilkan [8;3].</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi sekadar agregasi linear; tidak mengklaim data empiris atau model statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3A–E dan audit lokal Bab 3F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Beberapa target dengan satu invers yang disimpan</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan setiap kolom mencegah satu target benar menutupi kesalahan target lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan AX=B dan memeriksa seluruh kolom.</p>

  <h4>Poin bahasan</h4>
  <p>tiga target; invers bersama; residu matriks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A=[3,1;2,1], B=[4,1,0;3,0,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung A⁻¹ sekali → kalikan seluruh B → uji AX=B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>X=[1,1,−1;1,−2,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Invers bukan rekomendasi metode numerik produksi; ini latihan eksak ukuran kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 10A, Bab 11A dan sudut pandang kolom Bab 3C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Audit hasil invers dan determinan yang saling terkait</h3></summary>

  <p><strong>Catatan:</strong> Tugas menguji batas daya informasi determinan secara langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi calon pembalik salah meskipun determinannya cocok.</p>

  <h4>Poin bahasan</h4>
  <p>syarat produk identitas; det calon; perlu tidak cukup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>det(B)=1/det(A) syarat perlu, bukan cukup bagi B=A⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek determinan calon → hitung AB → tolak bila bukan I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A=[2,1;1,1], calon B=I₂ berdet 1 sama dengan det(A⁻¹), tetapi AB=A≠I₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesamaan satu invariant tidak membuktikan kesamaan matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 9A, Bab 15D, dan sikap audit Bab 3F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Model masukan internal tanpa deret tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Keluaran diuji terhadap persamaan asal dan batas makna besaran, bukan hanya hasil perkalian invers.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan x=Cx+d melalui I−C secara eksak.</p>

  <h4>Poin bahasan</h4>
  <p>total masukan; kebutuhan internal; persamaan baru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(I−C)x=d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bentuk I−C → cek invertibel → cari x → substitusi ke model awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>C=diag(1/2,1/3), d=[2;2] memberi x=[4;3].</p>

  <h4>Batas Cakupan</h4>
  <p>Angka adalah model mainan; tidak menyatakan semua C nonnegatif menghasilkan invers nonnegatif atau proses konvergen.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Bab 11E dan membedakan invers eksak dari deret terbatas Bab 10E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Sistem terpartisi dengan pemeriksaan Schur</h3></summary>

  <p><strong>Catatan:</strong> Partisi yang sesuai membuat setiap objek tereduksi tetap memiliki ukuran jelas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem tiga variabel lewat blok kecil.</p>

  <h4>Poin bahasan</h4>
  <p>blok A 2×2; blok D 1×1; pemulihan variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M=[2,0,1;0,2,1;1,1,2], b=[3;3;4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>partisi A=2I₂ → hitung S=1 → selesaikan y → pulihkan x → cek Mz.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>z=[1;1;1] dan det(M)=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat A invertibel dicek; tidak mengasumsikan semua partisi matriks invertibel memiliki A invertibel.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 7A, Bab 18B–E dan kriteria det Bab 15A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Klasifikasi lengkap dan pembandingan metode</h3></summary>

  <p><strong>Catatan:</strong> Tugas akhir meminta alasan metode dan domain selain angka jawaban.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara invers, Cramer, faktor dan eliminasi berdasarkan domain.</p>

  <h4>Poin bahasan</h4>
  <p>matriks singular; det; biaya hitungan tangan; verifikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A(t)=[1,t;0,1−t], b=[2;1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>det=1−t → t≠1 gunakan invers/Cramer → t=1 uji baris terakhir → cek formula.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>t≠1: y=1/(1−t),x=2−t/(1−t); t=1 konflik 0=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim Cramer tercepat untuk sistem besar; saat singular kembali ke prinsip Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 11E, Bab 16C–E, Bab 17 dan pembagian kasus Bab 19. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

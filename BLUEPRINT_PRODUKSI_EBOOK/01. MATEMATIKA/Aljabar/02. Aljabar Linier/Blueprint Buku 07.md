<h1>Sistem Persamaan Linear: Eliminasi Gauss, Ruang Solusi, dan Konsistensi</h1>

<h2>Daftar Bab Buku 07</h2>

<details>
<summary><h2>Bab 1: Persamaan linear dan himpunan solusi</h2></summary>

<p><strong>Catatan:</strong> Menetapkan objek SPL, ukuran data, dan kriteria pemenuhan serentak sebelum eliminasi.</p>

  <details>
  <summary><h3>A. Linearitas terhadap variabel yang dicari</h3></summary>

  <p><strong>Catatan:</strong> Kata linear selalu dibaca relatif terhadap daftar besaran yang sedang dicari, bukan tampilan huruf semata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan persamaan linear dari persamaan nonlinear.</p>

  <h4>Poin bahasan</h4>
  <p>koefisien tetap; pangkat satu; produk variabel bukan linear.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a₁x₁ + … + aₙxₙ = b dengan aᵢ dan b skalar tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tentukan variabel → periksa setiap kemunculan → klasifikasikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>bedakan 2x − 3y = 5, xy = 1, dan x² + y = 0; ax + y = 1 linear terhadap x,y jika a tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Bekerja atas ℝ; koefisien boleh nol; parameter bukan variabel yang sedang diselesaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan parameter dan variabel dipakai kembali saat klasifikasi koefisien berparameter pada Bab 12. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Urutan variabel dan koefisien nol</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan penempatan satu nol akan mengubah sistem sebelum metode eliminasi sempat dijalankan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun koefisien tanpa mengubah urutan variabel.</p>

  <h4>Poin bahasan</h4>
  <p>suku absen; pengurutan x₁,…,xₙ; ruas kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>aᵢⱼ adalah koefisien variabel xⱼ pada persamaan ke-i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih urutan tetap → pindahkan konstanta → tulis nol pada suku absen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ubah y + 2x = 5 dan x − z = 1 ke urutan x,y,z: (2,1,0;5), (1,0,−1;1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengurutan hanya notasi; tidak menukar nilai variabel secara diam-diam.</p>

  <h4>Keterkaitan</h4>
  <p>Urutan koordinat ini menjadi acuan kolom matriks diperbesar pada Bab 4 dan pembacaan jawaban Bab 6D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Solusi sebagai tupel serentak</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan kandidat harus berjalan sampai persamaan terakhir meskipun persamaan awal sudah cocok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi tupel terhadap seluruh persamaan.</p>

  <h4>Poin bahasan</h4>
  <p>urutan komponen; satu persamaan tidak cukup; penolakan kandidat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S = {x ∈ ℝⁿ : setiap persamaan terpenuhi}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusi komponen berurutan → hitung setiap ruas → terima hanya bila semua benar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>uji (2,1) dan (1,2) pada x+y=3, 2x−y=3; hanya (2,1) lolos.</p>

  <h4>Batas Cakupan</h4>
  <p>Satu kandidat sah belum membuktikan keunikan atau kelengkapan.</p>

  <h4>Keterkaitan</h4>
  <p>Substitusi digunakan sebagai pemeriksa independen bagi keluaran eliminasi Bab 5 dan audit Bab 18F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Konsisten dan tidak konsisten</h3></summary>

  <p><strong>Catatan:</strong> Keberadaan satu saksi cukup untuk konsistensi, tetapi klaim ketidakadaan memerlukan alasan yang menutup semua kandidat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keberadaan solusi dari cara menghitungnya.</p>

  <h4>Poin bahasan</h4>
  <p>minimal satu solusi; kontradiksi; sistem ekuivalen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>konsisten berarti S ≠ ∅; tidak konsisten berarti S = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan syarat yang harus dipenuhi → identifikasi kontradiksi atau tunjukkan saksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=2, x+y=3 tidak konsisten; x+y=2, 2x+2y=4 konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Tak hingga solusi berbeda dari tidak ada solusi; bukti klasifikasi umum menunggu eliminasi.</p>

  <h4>Keterkaitan</h4>
  <p>Bahasa eksistensi ini diterjemahkan menjadi baris kontradiksi pada Bab 4E dan kriteria rank Bab 10B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Jumlah persamaan bukan jumlah kendala bebas</h3></summary>

  <p><strong>Catatan:</strong> Dua soal berukuran sama sengaja dipasangkan agar pembaca mencari isi kendala, bukan menghitung baris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyangkal penentuan jumlah solusi hanya dari m dan n.</p>

  <h4>Poin bahasan</h4>
  <p>redundansi; persamaan bertentangan; jumlah variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>m menyatakan banyak persamaan, n banyak variabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buat dua sistem dengan ukuran sama tetapi solusi berbeda → bandingkan kendalanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>bandingkan x+y=2, 2x+2y=4 dengan x+y=2, 2x+2y=5.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran m×n tidak cukup menentukan rank atau konsistensi.</p>

  <h4>Keterkaitan</h4>
  <p>Redundansi mendapat gambaran geometris pada Bab 2D dan ukuran aljabarnya pada Bab 10A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Geometri sistem dua dan tiga variabel</h2></summary>

<p><strong>Catatan:</strong> Menafsirkan solusi sebagai irisan agar keluaran eliminasi memiliki makna, tanpa menjadikan gambar sebagai bukti tunggal.</p>

  <details>
  <summary><h3>A. Garis berpotongan dan titik solusi</h3></summary>

  <p><strong>Catatan:</strong> Ilustrasi titik potong membantu memaknai solusi, bukan menggantikan pemeriksaan koordinat eksak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan solusi unik dengan perpotongan dua garis.</p>

  <h4>Poin bahasan</h4>
  <p>arah garis; titik bersama; pemeriksaan aljabar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>garis ax+by=c dengan (a,b) ≠ (0,0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gambar dua garis → baca kandidat titik → substitusi ke kedua persamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=3 dan x−y=1 berpotongan pada (2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Gambar hanya ilustrasi; koordinat eksak ditetapkan aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Titik potong ini menjadi kasus nol parameter dalam klasifikasi rank pada Bab 10C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Garis sejajar dan garis berhimpit</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan seluruh persamaan membuat kasus garis vertikal tidak memerlukan aturan terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan irisan kosong dan tak hingga titik.</p>

  <h4>Poin bahasan</h4>
  <p>koefisien proporsional; konstanta proporsional atau tidak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>berhimpit berarti himpunan titik kedua garis sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan kelipatan seluruh persamaan, bukan kemiringan saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+2y=4 dengan 2x+4y=8 berhimpit; dengan 2x+4y=9 sejajar.</p>

  <h4>Batas Cakupan</h4>
  <p>Hindari membagi koefisien yang nol; garis vertikal tetap tercakup.</p>

  <h4>Keterkaitan</h4>
  <p>Kelipatan yang sama pada dua ruas menjelaskan munculnya identitas atau kontradiksi pada Bab 4E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Bidang dan garis irisan di ruang tiga</h3></summary>

  <p><strong>Catatan:</strong> Satu huruf bebas harus menggerakkan titik di ruang tiga, bukan sekadar memberi nilai satu koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca satu parameter sebagai arah irisan bidang.</p>

  <h4>Poin bahasan</h4>
  <p>dua kendala independen; arah garis; titik pangkal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bidang ax+by+cz=d dengan normal tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>nyatakan satu variabel sebagai t → tulis tiga koordinat → periksa dua bidang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y+z=3, x−y=1 memberi (2−t/2,1−t/2,t).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membangun teori normal atau hasil kali silang; cukup koordinat konkret.</p>

  <h4>Keterkaitan</h4>
  <p>Penulisan tiga koordinat diperluas menjadi bentuk vektor parametrik pada Bab 7D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Tiga bidang dengan garis bersama</h3></summary>

  <p><strong>Catatan:</strong> Persamaan tambahan dapat benar-benar hadir di soal tanpa menyusutkan irisan yang sudah ada.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persamaan ketiga yang tidak menambah kendala.</p>

  <h4>Poin bahasan</h4>
  <p>persamaan turunan; irisan tetap garis; dependensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>persamaan redundan adalah akibat linear persamaan lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>jumlahkan dua persamaan → cocokkan persamaan ketiga → pertahankan parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y+z=3, x−y=1, 2x+z=4; persamaan ketiga jumlah dua pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Redundansi tidak berarti sistem kosong dan tidak berarti semua persamaan identik.</p>

  <h4>Keterkaitan</h4>
  <p>Ide kendala turunan mendahului operasi penjumlahan baris Bab 3C dan pembacaan rank Bab 10A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Persamaan degenerat dan ruang seluruhnya</h3></summary>

  <p><strong>Catatan:</strong> Sebelum menggambar, pembaca harus memastikan persamaan memang mendefinisikan objek geometris yang disebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan garis/bidang dari persamaan 0=0.</p>

  <h4>Poin bahasan</h4>
  <p>normal nol; seluruh ruang; himpunan kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>0x+0y=0 berlaku pada ℝ²; 0x+0y=1 tidak mempunyai titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>periksa semua koefisien sebelum memakai istilah garis atau bidang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>tentukan irisan x+y=2 dengan 0x+0y=0 dan dengan 0x+0y=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk linear dapat degenerat; jangan selalu menganggap setiap persamaan sebuah garis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan seluruh ruang dan himpunan kosong menjadi penafsiran baris nol di Bab 4E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Operasi baris yang mempertahankan solusi</h2></summary>

<p><strong>Catatan:</strong> Membuktikan reversibilitas tiga operasi dasar dan mencegah perubahan sistem yang tidak ekuivalen.</p>

  <details>
  <summary><h3>A. Menukar dua persamaan</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian dimulai dari perubahan urutan yang paling sederhana agar arti ekuivalensi terlihat langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan urutan persamaan tidak memengaruhi solusi.</p>

  <h4>Poin bahasan</h4>
  <p>urutan syarat; pertukaran baris; operasi invers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rᵢ ↔ Rⱼ menukar baris i dan j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>lakukan pertukaran → tulis operasi balik yang sama → bandingkan syarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>tukar dua baris sistem 2x+y=5, x−y=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pertukaran baris berbeda dari pertukaran kolom/variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Pertukaran yang aman ini dipakai ketika calon pivot pertama nol pada Bab 5A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Mengalikan seluruh baris dengan skalar tak nol</h3></summary>

  <p><strong>Catatan:</strong> Contoh pengali nol memperlihatkan informasi yang hilang dan mengapa operasi balik menjadi syarat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan larangan pengali nol.</p>

  <h4>Poin bahasan</h4>
  <p>semua koefisien dan ruas kanan; faktor invers.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rᵢ ← cRᵢ, c ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kalikan setiap entri → balik dengan 1/c → simpulkan ekuivalen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ubah 2x−4y=6 menjadi x−2y=3; bandingkan pengalian dengan nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Skalar boleh negatif atau pecahan, tetapi harus tetap dan tak nol pada kasus yang ditinjau.</p>

  <h4>Keterkaitan</h4>
  <p>Larangan pembagian oleh nol mendasari percabangan parameter pada Bab 12B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Menambahkan kelipatan baris lain</h3></summary>

  <p><strong>Catatan:</strong> Baris sumber dipertahankan agar pembaca dapat menuliskan operasi invers secara eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga solusi saat menghilangkan satu koefisien.</p>

  <h4>Poin bahasan</h4>
  <p>baris sumber tetap; baris sasaran; operasi balik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rᵢ ← Rᵢ+cRⱼ dengan i ≠ j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih c agar koefisien sasaran nol → ubah seluruh baris sasaran → catat sumber.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>dari x+y=3 dan 2x−y=3, lakukan R₂←R₂−2R₁ sehingga −3y=−3.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk i≠j, c boleh nol dan operasi selalu reversibel dengan Rᵢ←Rᵢ−cRⱼ. Memakai baris sendiri menghasilkan (1+c)Rᵢ, yang tidak reversibel saat c=−1. Penskalaan Rᵢ←cRᵢ memerlukan c≠0.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan kelipatan untuk meniadakan entri dihitung secara sistematis pada Bab 5B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Ruas kanan mengikuti operasi yang sama</h3></summary>

  <p><strong>Catatan:</strong> Kolom konstanta diperlakukan sebagai bagian persamaan, bukan catatan di luar perhitungan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi eliminasi koefisien tanpa pembaruan konstanta.</p>

  <h4>Poin bahasan</h4>
  <p>koefisien diperbesar; operasi serentak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[A|b] memuat koefisien A dan konstanta b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>operasikan baris lengkap termasuk b → baca kembali persamaannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R₂−2R₁ pada (1,1;3),(2,−1;3) harus memberi (0,−3;−3), bukan (0,−3;3).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum memakai perkalian matriks elementer; fokus persamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Kekeliruan yang sama muncul sebagai jejak salah yang harus diperbaiki pada Bab 18A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Membatalkan operasi untuk membuktikan kesetaraan</h3></summary>

  <p><strong>Catatan:</strong> Argumen maju dan balik mengangkat pengamatan numerik menjadi jaminan bagi semua solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi argumen dua arah pada eliminasi.</p>

  <h4>Poin bahasan</h4>
  <p>solusi lama memenuhi baru; operasi balik memulihkan lama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S(A,b) = S(A′,b′) untuk langkah baris reversibel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis operasi maju dan balik → buktikan inklusi dua arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>tunjukkan R₂←R₂+3R₁ dibalik R₂←R₂−3R₁.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji satu tupel hanya pemeriksaan contoh, bukan bukti kesetaraan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Jaminan dua arah dipakai untuk membuktikan kelengkapan parameterisasi pada Bab 7E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Mengapa operasi kolom bukan operasi baris</h3></summary>

  <p><strong>Catatan:</strong> Perubahan posisi koefisien dapat mengubah arti koordinat meskipun angka jawaban tampak masuk akal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan akibat pertukaran variabel pada jawaban.</p>

  <h4>Poin bahasan</h4>
  <p>urutan masukan berubah; koefisien kolom; pelabelan ulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>pertukaran kolom x,y berarti pertukaran peran koordinat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan sistem sebelum/sesudah → jika kolom ditukar, kembalikan label solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2x+y=5, x−y=1 mempunyai (2,1); kolom ditukar menghasilkan koordinat (1,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode utama buku hanya operasi baris; tidak mengajarkan pivot kolom penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pelabelan kolom mengikuti urutan variabel Bab 1B; operasi matriks yang lebih umum ditangani Buku 08. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Matriks diperbesar dan bentuk eselon</h2></summary>

<p><strong>Catatan:</strong> Menetapkan REF serta letak pivot untuk sistem persegi maupun persegi panjang.</p>

  <details>
  <summary><h3>A. Membaca ukuran matriks diperbesar</h3></summary>

  <p><strong>Catatan:</strong> Pencocokan jumlah kolom dengan daftar variabel menjadi pemeriksaan awal sebelum aritmetika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan m persamaan dan n variabel dengan ukuran representasi.</p>

  <h4>Poin bahasan</h4>
  <p>baris persamaan; kolom variabel; kolom terakhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A ∈ ℝ^{m×n}; [A|b] ∈ ℝ^{m×(n+1)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung m,n → tulis A,b terpisah → periksa ukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>sistem dua persamaan tiga variabel memberi A berukuran 2×3 dan [A|b] 2×4.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks adalah objek notasi; penyajian bukan tabel data Markdown.</p>

  <h4>Keterkaitan</h4>
  <p>Ukuran yang sama menentukan ruang masukan dan keluaran pada Bab 11A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Entri pemimpin dan baris nol</h3></summary>

  <p><strong>Catatan:</strong> Pemindaian harus mencakup konstanta agar kontradiksi tidak tertutup oleh nol di bagian koefisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan entri pertama tak nol pada setiap baris.</p>

  <h4>Poin bahasan</h4>
  <p>pemimpin dibaca dari kiri; baris nol tidak punya pemimpin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>pivot adalah entri pemimpin tak nol pada tahap eliminasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pindai setiap baris → tandai pemimpin → bedakan bagian A dan b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>identifikasi pemimpin pada (0,2,−1;4) dan (0,0,0;1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemimpin pada kolom konstanta berarti kontradiksi, bukan variabel baru.</p>

  <h4>Keterkaitan</h4>
  <p>Pivot konstanta menjelaskan perbedaan dua rank pada Bab 10B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Syarat bentuk eselon baris</h3></summary>

  <p><strong>Catatan:</strong> Bentuk eselon diperkenalkan sebagai sekumpulan syarat yang bisa diuji, bukan rupa diagonal tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji REF tanpa mewajibkan diagonal satu.</p>

  <h4>Poin bahasan</h4>
  <p>baris nol di bawah; pivot bergerak ke kanan; nol di bawah pivot.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>REF adalah bentuk eselon baris; pivot boleh bukan 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek syarat satu per satu → tunjukkan syarat pertama yang gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(2,1;3),(0,−3;−3) adalah REF; (0,1;2),(1,0;3) bukan REF.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi REF di buku ini tidak mewajibkan pivot 1; RREF berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>REF merupakan keluaran tahap maju Bab 5 dan masukan normalisasi Gauss–Jordan Bab 6A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Kolom yang dilewati saat mencari pivot</h3></summary>

  <p><strong>Catatan:</strong> Kemajuan algoritme diukur lewat posisi aktif, bukan tuntutan pivot pada setiap diagonal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kolom nol tanpa berhenti terlalu dini.</p>

  <h4>Poin bahasan</h4>
  <p>pivot bukan selalu diagonal; perpindahan kolom kandidat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>kolom tanpa pivot pada A mengarah pada variabel bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bila kolom tersisa nol di bawah posisi aktif, lanjut kolom berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(0,1,2;3),(0,0,1;1) mempunyai pivot di kolom 2 dan 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Kolom pertama nol tidak berarti seluruh sistem tidak punya solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Kolom terlewati menjadi variabel bebas yang didaftarkan pada Bab 7A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Baris kontradiksi dan baris identitas</h3></summary>

  <p><strong>Catatan:</strong> Dua baris dengan koefisien nol dapat memiliki akibat logis yang berlawanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan baris akhir tanpa menghapus informasi.</p>

  <h4>Poin bahasan</h4>
  <p>0=0; 0=c; baris kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(0,…,0;c) bertentangan jika c ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>baca sebagai persamaan → putuskan apakah kendala, identitas, atau kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>bedakan (0,0;0) dengan (0,0;2); jelaskan akibatnya pada solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan satu kontradiksi mengalahkan parameter bebas pada baris lain.</p>

  <h4>Keterkaitan</h4>
  <p>Pembacaan ini harus dilakukan sebelum menghitung parameter pada Bab 10D dan audit Bab 18C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Eliminasi Gauss dan substitusi balik</h2></summary>

<p><strong>Catatan:</strong> Menghasilkan solusi dari REF melalui proses maju dan balik yang dapat ditelusuri.</p>

  <details>
  <summary><h3>A. Memilih pivot tak nol</h3></summary>

  <p><strong>Catatan:</strong> Pertukaran baris menyelamatkan pilihan pivot tanpa perlu mengubah nama variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih baris aktif yang memungkinkan eliminasi.</p>

  <h4>Poin bahasan</h4>
  <p>kandidat pivot; pertukaran bila perlu; pecahan eksak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>posisi aktif (i,j) adalah lokasi calon pivot berikut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari entri tak nol di kolom aktif → tukar ke baris aktif → catat pivot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada (0,1;1),(1,1;3), tukar baris dulu; hasil (2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membagi dengan pivot nol; strategi stabilitas numerik dibahas tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan operasi Bab 3A; kasus parameter yang sekadar memerlukan pertukaran diuji pada Bab 12E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Menghilangkan entri di bawah pivot</h3></summary>

  <p><strong>Catatan:</strong> Pengali eliminasi diturunkan dari tuntutan nol pada satu posisi agar rumus tidak dihafal tanpa alasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pengali eliminasi pada setiap baris bawah.</p>

  <h4>Poin bahasan</h4>
  <p>faktor pengali; menjaga baris atas; operasi penuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>untuk pivot p=aᵢⱼ ≠ 0, gunakan Rₖ←Rₖ−(aₖⱼ/p)Rᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung pengali → operasikan baris → periksa nol sasaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(2,1;5),(1,−1;1): R₂←R₂−R₁/2 memberi (0,−3/2;−3/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Semua hitungan rasional eksak; pemilihan pecahan bukan pembulatan.</p>

  <h4>Keterkaitan</h4>
  <p>Reversibilitas berasal dari Bab 3C dan pengulangan pada blok sisanya dibahas Bab 5C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Mengulang proses pada blok tersisa</h3></summary>

  <p><strong>Catatan:</strong> Sistem tiga variabel memperlihatkan bahwa eliminasi adalah pengulangan lokal dengan bagian yang sudah selesai tetap terjaga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan eliminasi maju tanpa merusak pivot lama.</p>

  <h4>Poin bahasan</h4>
  <p>baris aktif bertambah; nol lama dipertahankan; berhenti saat habis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>blok aktif adalah baris di bawah pivot terakhir dan kolom di kanannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari pivot pada blok aktif → eliminasi di bawahnya → jaga nol lama → ulangi pada blok tersisa → substitusi balik dari baris terbawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>contoh terhitung: [1,1,1|6]; [2,−1,1|3]; [1,2,−1|2] → R₂←R₂−2R₁, R₃←R₃−R₁ memberi [1,1,1|6]; [0,−3,−1|−9]; [0,1,−2|−4] → R₃←R₃+(1/3)R₂ memberi baris [0,0,−7/3|−7]; substitusi balik: z=3, y=2, x=1. Latihan: selesaikan x+y+z=5, 2x−y=1, x+2y+z=6 dan tulis REF-nya (kunci: (1,1,3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim semua sistem menjadi segitiga persegi; baris nol mungkin muncul.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan syarat REF Bab 4C dengan substitusi balik pada Bab 5D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Substitusi balik pada sistem segitiga</h3></summary>

  <p><strong>Catatan:</strong> Membaca persamaan dari bawah memastikan setiap nilai yang digunakan sudah tersedia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh nilai variabel dari persamaan terbawah.</p>

  <h4>Poin bahasan</h4>
  <p>urutan terbalik; koefisien pivot; konstanta terbarui.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>aᵢᵢxᵢ + Σ_{j lebih besar dari i} aᵢⱼxⱼ = bᵢ pada kasus segitiga persegi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>mulai baris terakhir → substitusi nilai yang telah diketahui → bagi pivot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>z=3, y+z=5, x+y+z=6 memberi (1,2,3). Sistem segitiga ini contoh teknik tersendiri untuk melatih substitusi balik, bukan bentuk eselon dari sistem Bab 5C; hasil yang sama sengaja dipilih agar mudah diperiksa silang pada Bab 5E.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika variabel bebas ada, nilai pivot dinyatakan sebagai fungsi parameter, bukan dipaksa angka.</p>

  <h4>Keterkaitan</h4>
  <p>Sesudah substitusi balik, pemeriksaan terhadap seluruh persamaan asal dilakukan pada Bab 5E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa solusi pada sistem asal</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan dilakukan terhadap input awal agar kesalahan yang konsisten di baris antara tetap dapat terdeteksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan verifikasi akhir dan pengecekan langkah.</p>

  <h4>Poin bahasan</h4>
  <p>residu per persamaan; solusi eksak; kesalahan salin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>residu rᵢ = ruas kiri ke-i − bᵢ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusi seluruh komponen ke persamaan awal → tulis setiap residu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>periksa (1,2,3) pada sistem Bab 5C: ketiga residu 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Residu nol membuktikan kandidat solusi, bukan kelengkapan semua solusi pada sistem singular.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan uji tupel Bab 1C dan menjadi kebiasaan pada tugas integratif Bab 19A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Membandingkan urutan eliminasi</h3></summary>

  <p><strong>Catatan:</strong> Dua jejak yang sah dapat memiliki pecahan antara berbeda tanpa menandakan salah satu metode keliru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa jalur berbeda memberi himpunan solusi sama.</p>

  <h4>Poin bahasan</h4>
  <p>pivot berbeda; biaya pecahan; ekuivalensi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>REF tidak tunggal, tetapi operasi sah menjaga S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>selesaikan sistem sama dengan dua urutan pivot → cocokkan hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2x+y=5, x−y=1: mulai baris pertama atau kedua; solusi tetap (2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan algoritme LU; hanya membandingkan jejak baris.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan REF ini dikontraskan dengan keunikan RREF pada Bab 6E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Gauss–Jordan dan eselon tereduksi</h2></summary>

<p><strong>Catatan:</strong> Menggunakan RREF untuk membaca solusi dan mendiskusikan keunikannya tanpa mengulang eliminasi maju.</p>

  <details>
  <summary><h3>A. Menormalkan pivot menjadi satu</h3></summary>

  <p><strong>Catatan:</strong> Normalisasi dipisahkan dari eliminasi agar pembaca tahu tambahan yang diminta oleh bentuk tereduksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah pemimpin tak nol menjadi pivot satu.</p>

  <h4>Poin bahasan</h4>
  <p>pembagian baris; skalar invers; ruas kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rᵢ←Rᵢ/p dengan p ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ambil baris REF → bagi seluruh entri dengan pivot → cek pemimpin 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(0,−3;−3) menjadi (0,1;1).</p>

  <h4>Batas Cakupan</h4>
  <p>Normalisasi bukan syarat wajib REF, tetapi wajib RREF.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai perkalian baris tak nol Bab 3B dan menyediakan pivot satu untuk Bab 6B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Menghilangkan entri di atas pivot</h3></summary>

  <p><strong>Catatan:</strong> Penghapusan ke arah atas menyelesaikan kolom pivot, bukan mengharuskan semua kolom berisi pivot.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan reduksi tanpa substitusi balik terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>kolom pivot bersih; gerak dari bawah; operasi penuh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RREF memiliki pivot 1 sebagai satu-satunya entri tak nol di kolomnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan pivot bawah → nolkan entri di atas → lanjut ke pivot sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,1;3),(0,1;1) menjadi (1,0;2),(0,1;1).</p>

  <h4>Batas Cakupan</h4>
  <p>Nol di atas pivot tidak berarti semua kolom adalah kolom pivot.</p>

  <h4>Keterkaitan</h4>
  <p>Setelah kolom pivot bersih, variabel bebas tetap harus diperiksa pada Bab 7A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Menguji seluruh syarat RREF</h3></summary>

  <p><strong>Catatan:</strong> Contoh diagonal satu yang gagal mencegah pemberian nama RREF berdasarkan satu ciri visual.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bentuk tereduksi dan bentuk yang hanya tampak rapi.</p>

  <h4>Poin bahasan</h4>
  <p>syarat REF ditambah pivot 1 dan kolom pivot bersih.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RREF = reduced row echelon form.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>audit baris nol, urutan pivot, nilai pivot dan kolomnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1,2;3),(0,1;1) belum RREF karena entri di atas pivot kedua 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai istilah RREF hanya karena diagonal satu.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan seluruh syarat diperlukan sebelum menggunakan teorema keunikan Bab 6E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Membaca variabel dari baris tereduksi</h3></summary>

  <p><strong>Catatan:</strong> Matriks yang telah rapi tetap harus diterjemahkan kembali ke bahasa variabel semula.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan RREF kembali menjadi relasi koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>baris persamaan; kolom konstanta; urutan variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>xⱼ variabel pivot jika kolom j pada A memuat pivot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cocokkan kolom dengan urutan variabel → tulis setiap baris tak nol sebagai persamaan → tandai variabel bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>baca (1,0,2;3),(0,1,−1;1) menjadi x+2z=3, y−z=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tetap belum menetapkan nilai variabel bebas; parameterisasi lengkap pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Relasi yang dibaca di sini menjadi input penetapan parameter pada Bab 7B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Keunikan RREF dan pemeriksaan dua jalur</h3></summary>

  <p><strong>Catatan:</strong> Keunikan menyangkut matriks tereduksi, bukan keunikan solusi sistem yang diwakilinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai keunikan bentuk tereduksi sebagai pemeriksa hasil kerja.</p>

  <h4>Poin bahasan</h4>
  <p>matriks ekuivalen baris; REF dapat berbeda; RREF tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dua matriks ekuivalen baris mempunyai RREF sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan setiap kombinasi baris tak nol RREF memiliki pemimpin pada suatu kolom pivot → kesamaan kombinasi baris memaksa set pivot sama → selisih baris berpadanan nol pada semua kolom pivot sehingga nol → bandingkan hasil dua jalur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>reduksi (1,1;3),(2,−1;3) dengan dua pilihan pivot hingga identitas diperbesar (2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan kesamaan himpunan kombinasi baris akibat operasi reversibel; bukan kesamaan himpunan solusi saja, terutama untuk sistem tidak konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Jaminan kombinasi baris berasal dari Bab 3E; jumlah solusi tetap ditentukan secara terpisah pada Bab 10. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Variabel bebas dan bentuk parametrik</h2></summary>

<p><strong>Catatan:</strong> Menulis seluruh solusi konsisten tanpa menghilangkan koordinat bebas atau mengacaukan parameter dan variabel.</p>

  <details>
  <summary><h3>A. Menentukan variabel pivot dan bebas</h3></summary>

  <p><strong>Catatan:</strong> Variabel bebas dibaca dari bagian koefisien setelah konsistensi diperiksa terlebih dahulu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai kolom A yang tidak mempunyai pivot.</p>

  <h4>Poin bahasan</h4>
  <p>indeks kolom; pemimpin; parameter independen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>variabel bebas adalah variabel yang kolomnya pada A tanpa pivot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>temukan pivot dalam RREF → daftar semua kolom A → tandai sisanya bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada x+2z=3, y−z=1, z bebas; x,y pivot.</p>

  <h4>Batas Cakupan</h4>
  <p>Kolom b bukan variabel bebas; klasifikasi solusi tetap memerlukan konsistensi.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai pivot Bab 4D dan menyiapkan perhitungan nullitas pada Bab 9F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Satu parameter dan tiga koordinat</h3></summary>

  <p><strong>Catatan:</strong> Koordinat yang dipilih bebas tetap dituliskan dalam tupel akhir agar jawaban tidak kehilangan dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan satu keluarga solusi dengan semua komponen.</p>

  <h4>Poin bahasan</h4>
  <p>parameter t; koordinat pivot bergantung t; cakupan ℝ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>z=t berarti t ∈ ℝ bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tetapkan z=t → nyatakan x,y → tulis tupel lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+2z=3, y−z=1 memberi (3−2t,1+t,t).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menetapkan t=0 kecuali mencari satu solusi partikular.</p>

  <h4>Keterkaitan</h4>
  <p>Pengelompokan tupel menjadi pangkal dan arah dilakukan pada Bab 7D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Dua parameter yang independen</h3></summary>

  <p><strong>Catatan:</strong> Pembaca membandingkan keluarga dua parameter dengan keluarga satu parameter yang keliru untuk melihat solusi yang terbuang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga dua derajat kebebasan tetap terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>s,t independen; satu relasi tiga variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x+y+z=2 menyisakan dua parameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>y=s, z=t → x=2−s−t → tulis semua koordinat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(x,y,z)=(2−s−t,s,t); bandingkan kesalahan y=z=t yang hanya memberi sebagian solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter berbeda tidak boleh disamakan tanpa kendala tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Independensi arah yang menjamin parameter tidak berlebihan dibuktikan pada Bab 8E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Bentuk vektor parametrik</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan konstanta dari koefisien parameter membuat struktur keluarga dapat diperiksa dengan substitusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan komponen tetap dan arah keluarga solusi.</p>

  <h4>Poin bahasan</h4>
  <p>vektor pangkal; vektor arah; koefisien parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x=x_p+t v untuk satu parameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kelompokkan konstanta dan koefisien t per koordinat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(3−2t,1+t,t)=(3,1,0)+t(−2,1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Vektor arah bukan titik solusi sistem nonhomogen secara otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Arah homogen dibangun pada Bab 8C dan pangkal partikular dijelaskan pada Bab 9A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Memastikan seluruh solusi terwakili</h3></summary>

  <p><strong>Catatan:</strong> Dua arah pembuktian harus ditulis terpisah agar rumus yang hanya menghasilkan sebagian solusi tidak diterima.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua arah dalam parameterisasi.</p>

  <h4>Poin bahasan</h4>
  <p>setiap parameter menghasilkan solusi; setiap solusi memiliki parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>representasi lengkap berarti tepat S, bukan subhimpunan S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusi rumus parametrik → kemudian ambil solusi sembarang dan pilih parameter dari koordinat bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>buktikan { (2−s−t,s,t):s,t∈ℝ } tepat solusi x+y+z=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji beberapa nilai parameter bukan bukti kelengkapan.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik ini menjadi dasar pembuktian S=x_p+N(A) pada Bab 9C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Parameterisasi berbeda untuk himpunan sama</h3></summary>

  <p><strong>Catatan:</strong> Kesamaan keluarga ditentukan oleh himpunan yang tercapai, bukan kesamaan nama atau skala parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keluarga solusi tanpa terpaku nama parameter.</p>

  <h4>Poin bahasan</h4>
  <p>pergeseran parameter; arah diskalakan; parameter domain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>t=2u+1 tetap mencakup ℝ jika u ∈ ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari hubungan parameter dua arah → cek himpunan yang dicapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>bandingkan (3−2t,1+t,t) dengan (1−4u,2+2u,1+2u).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggantian t=u² tidak mencakup seluruh ℝ; domain parameter harus diperiksa.</p>

  <h4>Keterkaitan</h4>
  <p>Pergeseran pangkal dipelajari kembali pada Bab 9E; domain parameter layak berbeda pada Bab 15C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Sistem homogen dan ruang nol</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan solusi trivial, solusi khusus dan kombinasi linear yang membangun semua solusi Ax=0.</p>

  <details>
  <summary><h3>A. Mengapa solusi nol selalu ada</h3></summary>

  <p><strong>Catatan:</strong> Solusi nol adalah titik awal pembuktian konsistensi homogen, bukan jawaban lengkap secara otomatis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan konsistensi setiap sistem homogen.</p>

  <h4>Poin bahasan</h4>
  <p>ruas kanan nol; substitusi nol; kasus unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>homogen berarti Ax=0; solusi trivial x=0 ∈ ℝⁿ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusikan nol pada setiap persamaan → simpulkan konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2x−y+z=0 selalu dipenuhi (0,0,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Vektor nol ruas kanan berada di ℝᵐ, berbeda ukuran dari nol masukan bila m≠n.</p>

  <h4>Keterkaitan</h4>
  <p>Setelah eksistensi terjamin, Bab 8B menentukan apakah ada solusi nonnol. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Solusi nontrivial dan kolom bebas</h3></summary>

  <p><strong>Catatan:</strong> Satu koordinat bebas yang dapat diaktifkan menghubungkan hasil eliminasi dengan keberadaan solusi nontrivial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan nontrivialitas dengan kebebasan parameter.</p>

  <h4>Poin bahasan</h4>
  <p>parameter tidak semuanya nol; pivot kurang dari n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>nontrivial berarti x≠0; untuk homogen, ada nontrivial iff r lebih kecil dari n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung pivot → cari kolom bebas → bangun solusi dengan satu parameter 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+2y=0 mempunyai t(−2,1); x=0,y=0 hanya trivial.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan berlaku atas ℝ; tidak menyimpulkan rank dari banyak persamaan saja.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi satu per satu ini disistematisasi menjadi solusi khusus pada Bab 8C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Membangun solusi khusus homogen</h3></summary>

  <p><strong>Catatan:</strong> Pola satu parameter aktif membuat tiap vektor memiliki jejak yang jelas pada koordinat bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh satu vektor untuk setiap variabel bebas.</p>

  <h4>Poin bahasan</h4>
  <p>satu parameter 1; lainnya 0; koordinat pivot dihitung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>vⱼ adalah solusi khusus untuk parameter bebas ke-j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi → parameterisasi → aktifkan satu parameter tiap kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y+z=0 memberi (−1,1,0) dan (−1,0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mengubah koordinat pivot menjadi nol tanpa menghitung relasi.</p>

  <h4>Keterkaitan</h4>
  <p>Pola koordinat ini digunakan untuk membuktikan independensi pada Bab 8E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Kombinasi linear solusi homogen</h3></summary>

  <p><strong>Catatan:</strong> Distributivitas menunjukkan mengapa kombinasi solusi homogen tetap sah untuk setiap skalar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tertutupnya solusi terhadap kombinasi linear.</p>

  <h4>Poin bahasan</h4>
  <p>distributivitas sistem; penjumlahan solusi; skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N(A)={x∈ℝⁿ:Ax=0}; span adalah seluruh kombinasi linear berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gunakan A(su+tv)=sAu+tAv → simpulkan nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>gabungkan (−1,1,0) dan (−1,0,1) untuk x+y+z=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Aksioma ruang vektor abstrak Buku 09; di sini bukti konkret pada persamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat homogen ini menjadi bagian arah dari keluarga nonhomogen pada Bab 9C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Independensi solusi khusus</h3></summary>

  <p><strong>Catatan:</strong> Koordinat bebas berfungsi sebagai pembaca koefisien kombinasi, sehingga bukti tidak membutuhkan determinan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa parameter bebas memberi arah yang tidak berlebihan.</p>

  <h4>Poin bahasan</h4>
  <p>pola 1 pada koordinat bebas berbeda; kombinasi nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>v₁,…,v_k independen jika Σcⱼvⱼ=0 hanya saat semua cⱼ=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>lihat koordinat bebas satu per satu dalam kombinasi nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>buktikan (−1,1,0),(−1,0,1) independen dari koordinat kedua dan ketiga.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis dan dimensi abstrak dikembangkan Buku 09; gunakan bukti koordinat konkret.</p>

  <h4>Keterkaitan</h4>
  <p>Jumlah arah independen menghasilkan nullitas pada Bab 9F; teori basis umum dilanjutkan Buku 09. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Solusi partikular dan himpunan afin</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan Ax=b dengan ruang nol serta membedakan solusi nonhomogen dari subruang.</p>

  <details>
  <summary><h3>A. Memilih satu solusi partikular</h3></summary>

  <p><strong>Catatan:</strong> Menolkan parameter adalah pilihan praktis untuk pangkal, bukan kewajiban yang menentukan jawaban tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh titik pangkal untuk sistem konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>set parameter bebas nol; solusi tidak harus unik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_p menyatakan satu vektor dengan Ax_p=b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi sistem konsisten → set parameter bebas 0 → hitung koordinat pivot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada x+2z=3, y−z=1, pilih x_p=(3,1,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem tidak konsisten tidak mempunyai solusi partikular.</p>

  <h4>Keterkaitan</h4>
  <p>Pangkal baru yang juga sah dibandingkan pada Bab 9E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Selisih dua solusi berada di ruang nol</h3></summary>

  <p><strong>Catatan:</strong> Pengurangan dua persamaan menghilangkan ruas kanan dan menjelaskan asal arah homogen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan arah perpindahan antarsolusi homogen.</p>

  <h4>Poin bahasan</h4>
  <p>linearitas; ruas kanan saling menghapus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jika Au=Av=b maka A(u−v)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kurangkan dua persamaan matriks atau tiap persamaan komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(3,1,0) dan (1,2,1) sama-sama solusi; selisih (−2,1,1) berada di N(A).</p>

  <h4>Batas Cakupan</h4>
  <p>Jumlah dua solusi nonhomogen umumnya menghasilkan ruas kanan 2b, bukan b.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan linearitas konkret Bab 8D dan memasok arah kelengkapan pada Bab 9C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Menurunkan rumus seluruh solusi</h3></summary>

  <p><strong>Catatan:</strong> Pembuktian keluarga lengkap memadukan satu pangkal yang diketahui dan seluruh perpindahan yang diperbolehkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan S=x_p+N(A) dengan dua arah.</p>

  <h4>Poin bahasan</h4>
  <p>konstruksi kandidat; kelengkapan; homogen terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_p+N(A)={x_p+v:v∈N(A)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>buktikan setiap x_p+v solusi → untuk solusi x gunakan v=x−x_p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>terapkan pada x+y=2: (2,0)+t(−1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus hanya setelah konsistensi dan x_p telah tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan parameterisasi Bab 7E, ruang nol Bab 8, dan selisih solusi Bab 9B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Mengapa garis tidak melalui nol bukan subruang</h3></summary>

  <p><strong>Catatan:</strong> Ketiadaan nol menjadi penyangkal cepat sebelum mencoba membuktikan aksioma penutupan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan afin dan linear dengan contoh penyangkal.</p>

  <h4>Poin bahasan</h4>
  <p>tidak memuat nol; tidak tertutup tambah; translasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>himpunan afin di sini adalah translasi subruang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>uji nol → uji jumlah dua solusi → bandingkan sistem homogen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=2 memuat (2,0),(0,2), tetapi tidak (0,0) dan tidak jumlahnya (2,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyebut seluruh solusi Ax=b sebagai ruang vektor bila b≠0.</p>

  <h4>Keterkaitan</h4>
  <p>Gagasan subruang diperdalam di Buku 09; di sini perbandingan cukup memakai solusi homogen Bab 8A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Mengganti titik pangkal tanpa mengubah keluarga</h3></summary>

  <p><strong>Catatan:</strong> Pangkal dapat berganti sementara himpunan perpindahannya tetap, sehingga jawaban tidak perlu seragam bentuknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ketaktergantungan S pada pilihan x_p.</p>

  <h4>Poin bahasan</h4>
  <p>dua titik pangkal; selisih di N(A); perubahan parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_p+N(A)=x_q+N(A) bila Ax_p=Ax_q=b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis x_q=x_p+v₀ dengan v₀∈N(A) → serap v₀ ke parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=2: pangkal (2,0) atau (0,2) memberi garis sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik pangkal boleh diubah hanya ke solusi sistem yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan penggantian parameter Bab 7F menggunakan selisih homogen Bab 9B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Dimensi arah dan jumlah parameter</h3></summary>

  <p><strong>Catatan:</strong> Derajat kebebasan menghitung arah, bukan jumlah persamaan yang tercetak atau jumlah titik sampel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung derajat kebebasan sistem konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>banyak kolom n; pivot r; parameter n−r.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>nullitas(A)=n−r; dimensi afin S sama dengan dimensi N(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung variabel bebas → cocokkan jumlah arah independen → nyatakan ukuran keluarga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>satu persamaan x+y+z=2 memiliki dua arah bebas; sistem unik memiliki nol parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>Himpunan kosong tidak diberi dimensi n−r sebagai ruang solusi afin.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria rank pada Bab 10 memisahkan kapan hitungan ini sah dan kapan himpunan solusi kosong. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Rank dan kriteria konsistensi</h2></summary>

<p><strong>Catatan:</strong> Menyatukan pivot, rank matriks koefisien dan rank diperbesar untuk klasifikasi lengkap.</p>

  <details>
  <summary><h3>A. Rank sebagai banyak pivot koefisien</h3></summary>

  <p><strong>Catatan:</strong> Menghitung baris asal yang tidak nol dapat melebihkan banyak kendala yang sungguh independen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rank tanpa determinan.</p>

  <h4>Poin bahasan</h4>
  <p>baris tak nol REF A; invariansi operasi baris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>r=rank(A)=banyak pivot pada A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi A → hitung pivot → cocokkan r≤min(m,n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>rank dari baris (1,2,3),(2,4,6) adalah 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Baris tak nol pada matriks asal tidak selalu independen.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan REF Bab 4C dan memberi ukuran aljabar bagi redundansi Bab 1E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan rank A dan rank diperbesar</h3></summary>

  <p><strong>Catatan:</strong> Satu kolom tambahan cukup mendeteksi ruas kanan yang bertentangan dengan kendala koefisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pivot konstanta sebagai sumber ketidakkonsistenan.</p>

  <h4>Poin bahasan</h4>
  <p>tambahan satu kolom; rank sama atau naik satu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>rank(A)≤rank([A|b])≤rank(A)+1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi [A|b] → hitung pivot sebelum dan termasuk kolom b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=2, 2x+2y=5 mempunyai rank A=1, rank diperbesar=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menghitung kolom b sebagai kolom variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Baris kontradiksi Bab 4E diterjemahkan ke syarat konsistensi sebelum Bab 10C–D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Kriteria rank untuk solusi unik</h3></summary>

  <p><strong>Catatan:</strong> Contoh sistem tinggi sengaja dipakai untuk mematahkan dugaan bahwa unik selalu berarti matriks persegi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan syarat konsisten dan n pivot.</p>

  <h4>Poin bahasan</h4>
  <p>eksistensi; tidak ada parameter; persegi panjang tinggi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>unik iff rank(A)=rank([A|b])=n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek rank sama → cek semua n kolom A pivot → baca solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=3, x−y=1, 2x=4 adalah sistem 3×2 dengan solusi unik (2,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks tidak perlu persegi untuk suatu b mempunyai solusi unik.</p>

  <h4>Keterkaitan</h4>
  <p>Kasus m lebih besar dari n diuji lagi melalui data tambahan pada Bab 16E dan tugas Bab 19A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Kriteria rank untuk tak hingga solusi</h3></summary>

  <p><strong>Catatan:</strong> Parameter baru dihitung setelah pemeriksaan keberadaan selesai agar sistem konflik tidak diberi keluarga palsu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran konsistensi sebelum menghitung parameter.</p>

  <h4>Poin bahasan</h4>
  <p>r lebih kecil dari n; satu parameter real sudah memberi tak hingga nilai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jika rank A=rank diperbesar=r lebih kecil dari n, ada n−r parameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek kontradiksi dahulu → hitung parameter → tulis bentuk solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y+z=2 dan 2x+2y+2z=4 memberi r=1 dan dua parameter.</p>

  <h4>Batas Cakupan</h4>
  <p>r lebih kecil dari n saja tidak menjamin solusi jika rank diperbesar lebih besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan bukti kelengkapan Bab 7E dan jumlah arah homogen Bab 8E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Klasifikasi sistem dari data rank</h3></summary>

  <p><strong>Catatan:</strong> Pohon keputusan harus sekaligus menolak pasangan angka rank yang melanggar ukuran matriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan tiga kemungkinan secara lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>kosong; satu; tak hingga; batas ukuran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>atas ℝ SPL hanya memiliki 0,1, atau tak hingga solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>susun cabang berdasarkan dua rank dan n → uji apakah data rank mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>klasifikasikan m=3,n=4,r=2 dengan rank diperbesar 2 atau 3; tolak r=5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai determinan atau menyatakan sistem luas pasti konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonsolidasikan Bab 10A–D dan menjadi pemeriksa akhir pada Bab 18F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Persamaan vektor dan ruang kolom</h2></summary>

<p><strong>Catatan:</strong> Membaca Ax=b sebagai pencarian koefisien kombinasi kolom tanpa mengulang teori ruang vektor abstrak.</p>

  <details>
  <summary><h3>A. Perkalian matriks dengan vektor dari persamaan</h3></summary>

  <p><strong>Catatan:</strong> Perkalian Ax diperkenalkan dari persamaan komponen sehingga ukuran hasil tidak sekadar dihafal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan Ax dari koefisien tiap baris.</p>

  <h4>Poin bahasan</h4>
  <p>ukuran masukan dan keluaran; penjumlahan skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(Ax)ᵢ=Σⱼaᵢⱼxⱼ; A:m×n mengirim ℝⁿ ke ℝᵐ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung komponen hasil satu per satu → cocokkan sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A dengan baris (1,2),(0,1),(1,0) mengirim (2,1) ke (4,1,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi matriks umum dan komposisi tetap Buku 08–09.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan tata letak koefisien Bab 1B; perkalian matriks umum tetap menjadi materi Buku 08. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Kombinasi linear kolom</h3></summary>

  <p><strong>Catatan:</strong> Membaca secara kolom memberi sudut pandang baru terhadap variabel sebagai bobot yang dicari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan variabel sebagai bobot kolom.</p>

  <h4>Poin bahasan</h4>
  <p>kolom aⱼ; bobot xⱼ; b yang dicapai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ax=x₁a₁+…+xₙaₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis kolom → kalikan bobot → jumlahkan → samakan dengan b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk a₁=(1,0,1),a₂=(2,1,0), bobot (2,1) memberi (4,1,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Kolom berada di ℝᵐ, bukan ℝⁿ secara otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Penafsiran ini membuat konsistensi menjadi masalah keanggotaan pada Bab 11C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Konsistensi sebagai keanggotaan ruang kolom</h3></summary>

  <p><strong>Catatan:</strong> Syarat pada b menggambarkan keluaran yang mungkin, sedangkan x tetap merupakan masukan yang dicari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan keberadaan solusi melalui b.</p>

  <h4>Poin bahasan</h4>
  <p>seluruh kombinasi kolom; syarat jangkauan; keluaran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Col(A)={Ax:x∈ℝⁿ}⊆ℝᵐ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis Ax=b → reduksi → tafsirkan kondisi pada b sebagai keanggotaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A Bab 11A, b=(p,q,r) tercapai iff p=2q+r.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyamakan Col(A) dengan himpunan solusi yang berada di ℝⁿ.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu membedakan Col(A) dari N(A) Bab 8D dan menangani banyak ruas kanan pada Bab 13C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Pivot kolom asli dan pembangkit minimal</h3></summary>

  <p><strong>Catatan:</strong> Reduksi dipakai sebagai penunjuk indeks; vektor jawaban diambil kembali dari data asli.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil kolom pembangkit dari A, bukan dari hasil reduksi.</p>

  <h4>Poin bahasan</h4>
  <p>indeks pivot; kolom bebas; ruang kolom berubah oleh operasi baris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>kolom asli pada indeks pivot membentuk basis Col(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi A untuk indeks → kembali ke A → pilih kolom asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A berkolom (1,2),(2,4): ambil (1,2), bukan (1,0) dari RREF.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah basis dipakai operasional sebagai pembangkit independen; teori umum Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Alasan larangan mengambil kolom RREF dijelaskan pada Bab 11F dan didiagnosis pada Bab 18E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Dependensi kolom dan ketidakunikan bobot</h3></summary>

  <p><strong>Catatan:</strong> Dua bobot berbeda menghasilkan keluaran sama tepat karena selisihnya memberi kombinasi kolom nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan Ax=0 dengan banyak representasi b.</p>

  <h4>Poin bahasan</h4>
  <p>bobot nol nontrivial; solusi berbeda; kolom saling bergantung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σcⱼaⱼ=0 dengan c≠0 berarti kolom dependen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari c di N(A) → tambahkan tc ke satu bobot yang menghasilkan b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>kolom (1,2),(2,4) menghasilkan b=(3,6) dari (3,0) maupun (1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Banyak representasi hanya untuk b yang memang tercapai.</p>

  <h4>Keterkaitan</h4>
  <p>Ini adalah penafsiran kolom dari selisih solusi Bab 9B dan nullspace Bab 8D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Baris tereduksi tidak menjaga ruang kolom sebagai himpunan</h3></summary>

  <p><strong>Catatan:</strong> Contoh garis yang berubah menunjukkan bahwa mempertahankan rank lebih lemah daripada mempertahankan ruang kolom.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyangkal invariansi yang keliru dengan ukuran tetap.</p>

  <h4>Poin bahasan</h4>
  <p>N(A) tetap; Col(A) umumnya berubah; rank tetap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R=EA, E invertibel dari operasi baris; Col(R)=E Col(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan kolom asli dan tereduksi → periksa contoh vektor keanggotaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A berkolom (1,2),(2,4) mempunyai ruang kolom garis y=2x; RREF bergaris y=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti matriks elementer formal di Buku 08; contoh ini cukup menunjukkan batas eliminasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan aturan Bab 11D; matriks elementer formal baru dibangun di Buku 08. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Koefisien berparameter dan pembagian kasus</h2></summary>

<p><strong>Catatan:</strong> Menghindari hilangnya kasus singular ketika pivot berupa ekspresi parameter.</p>

  <details>
  <summary><h3>A. Parameter tetap dan variabel solusi</h3></summary>

  <p><strong>Catatan:</strong> Parameter ditempatkan sebagai data tetap untuk setiap anggota keluarga agar ukuran sistem tidak berubah diam-diam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan a dari x,y dalam keluarga sistem.</p>

  <h4>Poin bahasan</h4>
  <p>satu sistem per nilai a; koefisien berubah; jumlah solusi dapat berubah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a∈ℝ adalah parameter, bukan variabel eliminasi bersama x,y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis variabel solusi → tempatkan parameter pada koefisien → cari pivot bersyarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=1, x+ay=2 memiliki dua variabel solusi untuk setiap a.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menghitung a sebagai kolom variabel bila tugasnya klasifikasi keluarga.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan pembedaan linearitas Bab 1A dan mempersiapkan percabangan pivot pada Bab 12B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Memisahkan kasus sebelum membagi</h3></summary>

  <p><strong>Catatan:</strong> Kasus nol diperiksa sebelum pembagian agar informasi yang hilang dapat ditangani pada sistem asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi nilai parameter yang menolkan pivot.</p>

  <h4>Poin bahasan</h4>
  <p>syarat a−1≠0; kasus nol; kembali ke persamaan asal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(a−1)y=1 hanya boleh dibagi jika a≠1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>catat faktor calon pembagi → cabang nol dan tak nol → selesaikan tiap cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=1, x+ay=2: a≠1 memberi y=1/(a−1); a=1 tidak konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyebut penyebut nol setelah selesai tidak menggantikan analisis cabang.</p>

  <h4>Keterkaitan</h4>
  <p>Dasarnya operasi reversibel Bab 3B; kelalaian cabang menjadi bahan audit Bab 18D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Parameter yang mengubah unik menjadi tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Hilangnya pivot dapat membebaskan variabel bila ruas kanannya menghilang bersama koefisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis hilangnya kendala tanpa kontradiksi.</p>

  <h4>Poin bahasan</h4>
  <p>koefisien dan ruas kanan sama-sama nol; rank turun.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x+y=1, x+ay=a mengarah (a−1)y=a−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>a≠1: y=1,x=0; a=1: x+y=1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>tulis solusi setiap cabang dan verifikasi untuk a=0,1,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada a=1 jangan mencoret a−1; parameter bebas harus dipertahankan.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan kontradiksi Bab 12B; klasifikasi umumnya memakai Bab 10D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Dua parameter dan syarat kompatibilitas</h3></summary>

  <p><strong>Catatan:</strong> Wilayah parameter dipisah berdasarkan koefisien dan kompatibilitas, bukan sekadar daftar contoh nilai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan locus parameter sistem konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>a mengontrol koefisien; b ruas kanan; kondisi bersyarat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x+y=1, x+ay=b memberi (a−1)y=b−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>jika a≠1 selesaikan; jika a=1 wajib b=1 → bedakan tak hingga/kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>petakan (a,b)=(2,3),(1,1),(1,2) ke tiga jenis solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil merupakan kondisi pada pasangan parameter, bukan hanya nilai a.</p>

  <h4>Keterkaitan</h4>
  <p>Kasus dua parameter yang lebih integratif diberikan pada Bab 19C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Pivot nol yang dapat ditukar</h3></summary>

  <p><strong>Catatan:</strong> Pilihan baris yang buruk tidak boleh ditafsirkan sebagai sifat singular dari seluruh sistem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kegagalan pilihan pivot dari singularitas sistem.</p>

  <h4>Poin bahasan</h4>
  <p>nol pada diagonal; baris lain tak nol; pertukaran aman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a=0 tidak otomatis membuat rank turun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>uji baris bawah sebelum menyimpulkan kehilangan pivot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ax+y=1, x=2 tetap unik untuk semua a, solusi (2,1−2a), termasuk a=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai rumus yang membagi a lalu menyatakan a=0 tidak ada solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan pertukaran aman Bab 5A dan membedakan pivot nol dari pivot kecil pada Bab 17C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa cabang parameter pada sistem asal</h3></summary>

  <p><strong>Catatan:</strong> Contoh numerik berfungsi sebagai alarm tambahan setelah identitas simbolik dan cakupan cabang diperiksa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kelengkapan klasifikasi parameter.</p>

  <h4>Poin bahasan</h4>
  <p>gabungan cabang menutup ℝ; cabang saling lepas; substitusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>untuk a≠1 pada x+y=1,x+ay=2: x=(a−2)/(a−1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusi rumus simbolik → periksa a=1 terpisah → pastikan tidak ada nilai hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>uji a=2 memberi (0,1), a=0 memberi (2,−1), a=1 kontradiksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh nilai hanya tes tambahan; pembuktian berlaku untuk seluruh a pada cabang.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai pemeriksaan substitusi Bab 5E dan pembuktian semua kasus dari Bab 12B–D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Banyak ruas kanan dengan koefisien yang sama</h2></summary>

<p><strong>Catatan:</strong> Memakai jejak eliminasi yang sama untuk beberapa b tanpa mengajarkan invers atau faktorisasi formal.</p>

  <details>
  <summary><h3>A. Memisahkan masalah A yang sama</h3></summary>

  <p><strong>Catatan:</strong> Dua ruas kanan menandai dua tugas yang berbagi koefisien, bukan tambahan persamaan untuk satu tupel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keluarga Ax=bⱼ sebagai tugas berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>koefisien tetap; keluaran berubah; jejak baris dapat dipakai ulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b₁,b₂∈ℝᵐ; setiap xⱼ memenuhi Axⱼ=bⱼ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tetapkan A → tulis daftar b → jangan menjumlah b tanpa alasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=p, x−y=q diselesaikan untuk (p,q)=(3,1) dan (1,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan satu sistem yang menuntut satu x untuk dua b berbeda sekaligus.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan pemisahan A dan b Bab 4A dan menyiapkan pencatatan paralel Bab 13B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Menerapkan operasi pada semua kolom ruas kanan</h3></summary>

  <p><strong>Catatan:</strong> Penghematan terjadi pada jejak operasi, sementara tiap kolom keluaran tetap dibaca sendiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghemat kerja sambil menjaga konstanta konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>operasi sumber sama; setiap b ikut; pencatatan terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[A|b₁ b₂] mewakili dua tugas dengan A sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>reduksi A sambil membawa kedua b → baca dua solusi terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk A berbaris (1,1),(1,−1), b₁=(3,1) memberi (2,1), b₂=(1,3) memberi (2,−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks hasil bukan invers kecuali b yang dipilih tepat kolom identitas dan A persegi invertibel.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pembaruan konstanta Bab 3D; kaitan dengan invers dipelajari kelak di Buku 08. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Ruas kanan kompatibel pada A singular</h3></summary>

  <p><strong>Catatan:</strong> A yang sama dapat menerima satu data keluaran dan menolak data keluaran lainnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan b mana yang lolos kendala akhir.</p>

  <h4>Poin bahasan</h4>
  <p>kolom tertransformasi; baris nol A; syarat b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>untuk A berbaris (1,2),(2,4), wajib b₂=2b₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eliminasi kedua baris → tulis syarat ruas kanan → parameterisasi bila lolos.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>b=(3,6) konsisten; b=(3,7) tidak konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak semua b harus mendapat status sama hanya karena A sama.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai keanggotaan Col(A) Bab 11C serta perbandingan dua rank Bab 10B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Superposisi untuk solusi yang diketahui</h3></summary>

  <p><strong>Catatan:</strong> Kombinasi solusi mengubah ruas kanan dengan kombinasi yang sama; ini bukan penutupan pada satu b tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun solusi ruas kanan gabungan dari linearitas.</p>

  <h4>Poin bahasan</h4>
  <p>A(su+tv)=sAu+tAv; b gabungan; keunikan terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bila Au=b₁ dan Av=b₂, maka su+tv solusi s b₁+t b₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bentuk kombinasi → hitung ruas kanan → verifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>solusi (2,1) untuk (3,1) dan (2,−1) untuk (1,3) memberi (4,0) untuk (4,4).</p>

  <h4>Batas Cakupan</h4>
  <p>Superposisi tidak menyatakan solusi nonhomogen tertutup pada b yang tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas linearitas homogen Bab 8D dan menjelaskan peringatan penjumlahan solusi Bab 9B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Informasi rank yang dapat dipakai ulang</h3></summary>

  <p><strong>Catatan:</strong> Arah solusi dapat dipakai ulang, tetapi pangkal tetap bergantung pada data keluaran yang sedang diminta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat A dari sifat pasangan A,b.</p>

  <h4>Poin bahasan</h4>
  <p>nullspace tetap; rank A tetap; konsistensi tergantung b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jumlah parameter bila konsisten tetap n−r untuk A sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>simpan pivot dan arah homogen → uji b → cari pangkal sesuai b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A berbaris (1,2),(2,4) selalu ber-nullitas 1; b kompatibel memberi garis dengan pangkal berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyalin x_p lama untuk b baru tanpa uji.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan S=x_p+N(A) Bab 9C dengan uji kompatibilitas Bab 13C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Model campuran dan neraca linear</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan persamaan konservasi dan komposisi dengan unit serta syarat fisik eksplisit.</p>

  <details>
  <summary><h3>A. Variabel besaran dan satuan dalam model</h3></summary>

  <p><strong>Catatan:</strong> Definisi besaran dan unit ditulis sebelum koefisien supaya hasil hitung dapat dikembalikan ke situasi asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan arti setiap variabel sebelum merakit sistem.</p>

  <h4>Poin bahasan</h4>
  <p>jumlah bahan; unit sama; data terukur.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x,y adalah massa bahan dalam kg; koefisien konsentrasi tak bersatuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>definisikan variabel dan unit → tulis target → pisahkan koefisien dan konstanta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>campuran x+y=10, 0,2x+0,5y=3,2 memakai total zat dalam kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan linear hanya jika koefisien konsentrasi diketahui tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan linearitas terhadap variabel Bab 1A dan memasok model massa pada Bab 14B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>B. Neraca total dan neraca komponen</h3></summary>

  <p><strong>Catatan:</strong> Persamaan total dan persamaan zat terlarut memiliki makna berbeda meskipun memakai variabel yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dua kendala yang tidak saling menggantikan.</p>

  <h4>Poin bahasan</h4>
  <p>total massa; massa zat; dua syarat independen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>total zat = c₁x+c₂y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis x+y=M → tulis c₁x+c₂y=K → eliminasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>data Bab 14A memberi x=6,y=4; cek total 10 dan zat 3,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai persen 20 sebagai pengganti 0,2 pada perhitungan massa.</p>

  <h4>Keterkaitan</h4>
  <p>Penyelesaian memakai Gauss Bab 5; hasilnya masih harus disaring secara fisik pada Bab 14C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>C. Kelayakan fisik setelah solusi aljabar</h3></summary>

  <p><strong>Catatan:</strong> Nilai negatif dapat menunjukkan target model mustahil tanpa membuat perhitungan SPL menjadi salah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak besaran negatif meskipun memenuhi persamaan.</p>

  <h4>Poin bahasan</h4>
  <p>nonnegatif; batas stok; pemisahan model dan SPL.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>layak berarti solusi memenuhi juga x,y≥0 dan batas fisik yang diberikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>selesaikan SPL → cek unit dan tanda → nyatakan ketidaklayakan, bukan salah eliminasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>target zat 8 pada total massa 10 dengan kadar 0,2 dan 0,5 memberi x=−10,y=20, tidak layak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan optimasi atau program linear; hanya menyaring solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Pemisahan solusi aljabar dan kelayakan dipakai kembali pada aliran Bab 15B serta tugas Bab 19D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>D. Model produksi dengan tiga produk</h3></summary>

  <p><strong>Catatan:</strong> Lebih banyak komponen menguji disiplin satuan dan urutan variabel, bukan memperkenalkan metode baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tiga kendala sumber daya.</p>

  <h4>Poin bahasan</h4>
  <p>tiap kolom produk; tiap baris sumber; total terpakai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x₁,x₂,x₃ jumlah unit produk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>definisikan kebutuhan per unit → bentuk tiga persamaan → selesaikan dan cek unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y+z=6, 2x+y+z=7, x+2y+z=8 memberi (1,2,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Model persamaan mengasumsikan sumber habis tepat; kapasitas ≤ adalah topik berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan model Bab 14A–B dengan eliminasi tiga variabel Bab 5C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran redundan dan data bertentangan</h3></summary>

  <p><strong>Catatan:</strong> Pengukuran ekstra berfungsi sebagai pemeriksa kompatibilitas, bukan persamaan yang boleh dibuang ketika mengganggu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah data baru menambah informasi.</p>

  <h4>Poin bahasan</h4>
  <p>pengukuran turunan; syarat jumlah; konflik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>data redundan tidak mengubah S; data konflik membuat S kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek persamaan tambahan pada solusi lama → uji apakah akibat linear atau pembatas baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada campuran Bab 14B, tambahkan 2x+2y=20 atau =21; yang kedua bertentangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak otomatis mengubah data yang konflik menjadi solusi pendekatan.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai kriteria rank Bab 10B dan mendahului pemeriksaan titik tambahan Bab 16E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>F. Mengembalikan jawaban ke pertanyaan model</h3></summary>

  <p><strong>Catatan:</strong> Menyampaikan status model adalah bagian jawaban agar angka yang benar tidak diberi makna fisik yang keliru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan interpretasi yang menyebut unit dan batas.</p>

  <h4>Poin bahasan</h4>
  <p>nilai variabel; seluruh kendala; sisa sumber.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jawaban model adalah nilai besaran bersama validasi, bukan tupel tanpa arti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis hasil aljabar → beri unit → periksa neraca → sebutkan kelayakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>tulis 6 kg bahan kadar 20% dan 4 kg bahan kadar 50%, bukan sekadar (6,4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambah klaim tentang biaya atau mutu yang tidak tersedia dalam data.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan verifikasi Bab 5E, kelayakan Bab 14C, dan audit kelengkapan Bab 18F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aliran jaringan dan persamaan simpul</h2></summary>

<p><strong>Catatan:</strong> Memakai konservasi lokal untuk melihat redundansi dan parameter bebas pada jaringan kecil.</p>

  <details>
  <summary><h3>A. Arah aliran dan konvensi tanda</h3></summary>

  <p><strong>Catatan:</strong> Konvensi tanda dibuat eksplisit sehingga kesalahan orientasi tidak tersamarkan sebagai kesalahan eliminasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun persamaan masuk sama dengan keluar.</p>

  <h4>Poin bahasan</h4>
  <p>orientasi sisi; suplai; aliran bertanda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>fᵢ negatif berarti arah aktual berlawanan dari orientasi yang ditetapkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>gambar jaringan berpanah → tetapkan orientasi → tulis neraca tiap simpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>satu simpul dengan masuk 5 dan keluar f₁,f₂ memberi f₁+f₂=5.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika arah fisik satu arah wajib, fᵢ≥0 menjadi syarat tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan neraca besaran Bab 14A dan menyediakan persamaan bagi Bab 15B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>B. Dua jalur paralel dan satu parameter</h3></summary>

  <p><strong>Catatan:</strong> Satu simpul percabangan dapat menyisakan pilihan aliran; conservation tidak selalu menentukan satu angka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kebebasan pembagian aliran.</p>

  <h4>Poin bahasan</h4>
  <p>suplai total tetap; pembagian tidak ditentukan; rentang layak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f₁+f₂=10 memberi (f₁,f₂)=(t,10−t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>selesaikan aljabar → kemudian iris t dengan syarat arah fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk aliran nonnegatif, 0≤t≤10; tunjukkan t=3 dan t=7 sama-sama layak.</p>

  <h4>Batas Cakupan</h4>
  <p>Eliminasi tidak memilih pembagian terbaik tanpa fungsi tujuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan parameterisasi Bab 7B; pembatasan nonnegatif ini diterapkan pada tugas Bab 19D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>C. Neraca simpul yang redundan</h3></summary>

  <p><strong>Catatan:</strong> Rentang parameter diperoleh dari arti fisik setiap komponen, bukan ditambahkan sebagai tebakan masuk akal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi akibat menjumlahkan seluruh neraca.</p>

  <h4>Poin bahasan</h4>
  <p>aliran internal saling hapus; suplai total nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jumlah masuk eksternal harus sama dengan keluar eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>jumlahkan persamaan simpul → hapus kontribusi sisi internal → baca syarat global.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>jaringan rantai masuk 5, keluar 5 mempunyai dua persamaan identik f=5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan semua persamaan jaringan selalu independen.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penyaringan Bab 14C dan dipadukan dengan dua neraca pada Bab 19D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>D. Ketidakseimbangan suplai sebagai sertifikat konflik</h3></summary>

  <p><strong>Catatan:</strong> Menjumlahkan neraca dapat memberi pemeriksaan global yang lebih cepat daripada menyelesaikan semua variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan ketidakmungkinan tanpa menghitung semua aliran.</p>

  <h4>Poin bahasan</h4>
  <p>total suplai; total permintaan; kontradiksi global.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jumlah semua neraca menghasilkan 0=selisih suplai–permintaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tulis neraca → jumlahkan → temukan angka tak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>rantai dengan suplai 5 dan permintaan 6 menuntut f=5 serta f=6.</p>

  <h4>Batas Cakupan</h4>
  <p>Model keadaan tunak tanpa penyimpanan; bila ada penumpukan model perlu diubah.</p>

  <h4>Keterkaitan</h4>
  <p>Ini penerapan kombinasi persamaan Bab 3C dan pendahulu sertifikat konflik Bab 19F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>E. Siklus dan keluarga aliran</h3></summary>

  <p><strong>Catatan:</strong> Aliran yang beredar dalam siklus mengubah nilai sisi tanpa menambah suplai dari luar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan sirkulasi dengan solusi homogen.</p>

  <h4>Poin bahasan</h4>
  <p>tambahan sama sepanjang siklus; neraca tidak berubah; satu arah bebas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sirkulasi homogen memberi tambahan masuk=keluar pada tiap simpul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tambahkan t pada semua sisi siklus berorientasi → cek neraca simpul tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>tiga simpul melingkar tanpa suplai memberi f₁=f₂=f₃=t.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan teori graf lengkap atau optimasi aliran; hanya sistem kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Sirkulasi dibaca sebagai arah homogen Bab 8D; keseluruhan aliran menjadi translasi seperti Bab 9C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Interpolasi sebagai pencarian koefisien linear</h2></summary>

<p><strong>Catatan:</strong> Membedakan linear terhadap koefisien dari nonlinear terhadap titik serta memeriksa data interpolasi yang berulang.</p>

  <details>
  <summary><h3>A. Koefisien polinomial sebagai variabel</h3></summary>

  <p><strong>Catatan:</strong> Titik input dianggap data tetap sehingga kuadrat pada t tidak menghilangkan linearitas terhadap koefisien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun SPL dari nilai fungsi yang diketahui.</p>

  <h4>Poin bahasan</h4>
  <p>titik tetap; a,b,c tak diketahui; evaluasi linear dalam koefisien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(t)=a+bt+ct².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusi setiap t yang diketahui → tulis persamaan dalam a,b,c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p(0)=1,p(1)=3,p(2)=7 memberi a=1, a+b+c=3, a+2b+4c=7.</p>

  <h4>Batas Cakupan</h4>
  <p>t bukan variabel solusi sistem ini; derajat maksimal dua bukan selalu tepat dua.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan definisi linear relatif terhadap variabel Bab 1A dan materi polinomial Buku 05. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>B. Menentukan polinomial derajat paling tinggi dua</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan pada titik input asal memastikan koefisien hasil eliminasi benar-benar membangun fungsi yang diminta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem koefisien dengan eliminasi.</p>

  <h4>Poin bahasan</h4>
  <p>urutan a,b,c; titik berbeda; cek kembali nilai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>koefisien (a,b,c) mendefinisikan p secara tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eliminasi dua persamaan setelah a diketahui → cari b,c → evaluasi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>data Bab 16A memberi p(t)=1+t+t².</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai rumus determinan Vandermonde; teori polinomial umum Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan eliminasi Bab 5C dan verifikasi substitusi Bab 5E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>C. Titik berulang dengan nilai sama atau berbeda</h3></summary>

  <p><strong>Catatan:</strong> Mengulang input tidak memberi informasi baru kecuali nilainya justru menimbulkan konflik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kendala redundan dan tidak konsisten pada interpolasi.</p>

  <h4>Poin bahasan</h4>
  <p>input sama; keluaran sama; konflik fungsi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(t₀)=u dan p(t₀)=v kompatibel iff u=v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan t dulu → cocokkan nilai → klasifikasikan kendala.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p(1)=3 dua kali tidak menambah informasi; p(1)=3 dan p(1)=4 mustahil.</p>

  <h4>Batas Cakupan</h4>
  <p>Data berulang tidak boleh dihitung sebagai titik independen.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan redundansi Bab 1E dan baris identitas/kontradiksi Bab 4E dalam bahasa fungsi. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>D. Terlalu sedikit titik untuk koefisien</h3></summary>

  <p><strong>Catatan:</strong> Keluarga fungsi muncul karena datanya kurang, bukan karena koefisien tidak dapat diperlakukan secara linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis keluarga interpolan alih-alih satu tebakan.</p>

  <h4>Poin bahasan</h4>
  <p>tiga koefisien; dua kendala; parameter c.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(0)=1,p(1)=3 memberi a=1,b=2−c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tetapkan c=t → tulis seluruh p → verifikasi kedua titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p(s)=1+(2−t)s+t s² untuk t∈ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyebut satu polinomial sebagai jawaban unik jika ada parameter bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan dua arah parameterisasi Bab 7E dan jumlah parameter Bab 10D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

  <details>
  <summary><h3>E. Data tambahan yang menguji model derajat</h3></summary>

  <p><strong>Catatan:</strong> Titik pemeriksa menguji batas model derajat yang telah dipilih, bukan mengizinkan penggantian model diam-diam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kesesuaian titik keempat setelah model ditemukan.</p>

  <h4>Poin bahasan</h4>
  <p>sistem tinggi; cek data tambahan; penolakan model.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>koefisien hasil tiga titik adalah kandidat untuk seluruh data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung p pada titik tambahan → bandingkan nilai → putuskan konsisten/tidak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p=1+t+t² memprediksi p(3)=13; data 13 lolos, data 14 membuat derajat ≤2 tidak cocok.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menaikkan derajat atau melakukan regresi tanpa mengubah soal secara eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan pengukuran ekstra Bab 14E dan menjadi tugas mandiri pada Bab 19E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations) dan Bab 10 (Applications).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Hitungan eksak, pembulatan, dan residu</h2></summary>

<p><strong>Catatan:</strong> Menandai batas eliminasi tangan pada data hampiran tanpa mengambil alih analisis numerik.</p>

  <details>
  <summary><h3>A. Pecahan rasional dan persamaan eksak</h3></summary>

  <p><strong>Catatan:</strong> Pembaca diminta menyatakan mana angka yang dianggap eksak sebelum menilai kecocokan hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertahankan hasil aritmetika tanpa pembulatan prematur.</p>

  <h4>Poin bahasan</h4>
  <p>pecahan tereduksi; digit desimal; makna data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1/3 eksak berbeda dari 0,333 jika dianggap bilangan rasional tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>simpan pecahan saat eliminasi → bulatkan hanya jika diminta pada jawaban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x=1/3 memenuhi 3x=1; x=0,333 meninggalkan residu −0,001.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan semua desimal adalah aproksimasi; data 0,5 dapat tepat berarti 1/2.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan aritmetika pecahan Buku 01 dan pemeriksaan kandidat Bab 1C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 11 (Numerical Linear Algebra).</p>

  </details>

  <details>
  <summary><h3>B. Residu bukan galat solusi</h3></summary>

  <p><strong>Catatan:</strong> Dua besaran ini hidup pada ruang yang dapat berbeda ukuran; kesamaan kecil angkanya tidak menyamakan maknanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kecocokan persamaan dari kedekatan ke solusi benar.</p>

  <h4>Poin bahasan</h4>
  <p>r=A x̂−b; solusi benar x; dua ukuran berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>residu r∈ℝᵐ, galat e=x̂−x∈ℝⁿ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>hitung residu dan, bila x diketahui, galat → jangan samakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>0,001x=1 punya x=1000; x̂=999 ber-residu −0,001 tetapi galat −1.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka kecil memerlukan skala; pembahasan bilangan kondisi lanjut di luar buku.</p>

  <h4>Keterkaitan</h4>
  <p>Ukuran mengikuti Ax pada Bab 11A; pembahasan kondisi numerik diarahkan ke cabang Ilmu Komputer. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 11 (Numerical Linear Algebra).</p>

  </details>

  <details>
  <summary><h3>C. Pivot kecil dan kebutuhan pertukaran numerik</h3></summary>

  <p><strong>Catatan:</strong> Pertukaran pada data hampiran memiliki alasan praktis tambahan meskipun semua langkah sah secara eksak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi peringatan pembagian oleh angka kecil pada data hampiran.</p>

  <h4>Poin bahasan</h4>
  <p>valid eksak; pertumbuhan angka; pivoting.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>pivot kecil bukan pivot nol dan tidak otomatis singular.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>bandingkan dua urutan baris secara eksak → tunjukkan ukuran pengali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>0,001x+y=1, x+y=2: pertukaran membuat pivot pertama 1, bukan 0,001.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memberi ambang toleransi universal; algoritme stabilitas produksi ke Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan pilihan pivot Bab 5A dan membedakannya dari hilangnya pivot pada Bab 12E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 11 (Numerical Linear Algebra).</p>

  </details>

  <details>
  <summary><h3>D. Data hampir redundan berbeda dari data identik</h3></summary>

  <p><strong>Catatan:</strong> Selisih kecil tetap nonnol dalam masalah eksak; keputusan toleransi memerlukan konteks data yang terpisah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah penghapusan persamaan hanya karena koefisien dekat.</p>

  <h4>Poin bahasan</h4>
  <p>2 dibanding 2,001; rank eksak; toleransi kontekstual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ekuivalensi eksak tidak sama dengan kedekatan numerik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>kurangkan baris → pertahankan selisih nonnol → periksa akibatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=2, 2x+2,001y=4,001 memberi (1,1); bukan satu persamaan redundan.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila data berasal pengukuran, ketidakpastian harus dinyatakan; jangan menetapkan toleransi tanpa dasar pengukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan redundansi Bab 1E dan parameter yang tepat menolkan pivot Bab 12B. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 11 (Numerical Linear Algebra).</p>

  </details>

  <details>
  <summary><h3>E. Ketidakcocokan data dan batas solusi eksak</h3></summary>

  <p><strong>Catatan:</strong> Mengganti tujuan menjadi pendekatan merupakan perubahan masalah yang harus disebut, bukan langkah eliminasi tersembunyi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan tidak konsisten dari pencarian pendekatan.</p>

  <h4>Poin bahasan</h4>
  <p>model eksak; data bising; least squares sebagai pertanyaan baru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>solusi eksak memenuhi semua persamaan, pendekatan meminimalkan ukuran residu yang ditentukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>uji konsistensi → jika konflik, laporkan kosong → nyatakan pendekatan perlu tujuan tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x=1 dan x=1,1 tidak punya solusi eksak; jangan langsung menjawab x=1,05 sebagai solusi sistem.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan proyeksi/least squares tidak di buku ini; arah teori ke ruang hasil kali dalam Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria konflik tetap Bab 10B; proyeksi dan least squares memerlukan bekal ruang hasil kali dalam Buku 09. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 11 (Numerical Linear Algebra).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Diagnosis eliminasi dan kelengkapan jawaban</h2></summary>

<p><strong>Catatan:</strong> Menguji hasil kerja yang sengaja salah, bukan mencetak ulang katalog aturan dari Bab 1–17.</p>

  <details>
  <summary><h3>A. Operasi baris yang kehilangan konstanta</h3></summary>

  <p><strong>Catatan:</strong> Audit dimulai dari langkah pertama yang tidak ekuivalen agar koreksi tidak menutupi sumber kesalahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan langkah pertama yang tidak ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <p>audit jejak; ruas kanan tertinggal; koreksi minimal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>baris diperbesar menyimpan seluruh persamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tandai langkah salah → hitung ulang → selesaikan dan cek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>pada x+y=3,2x−y=3, audit R₂−2R₁ ditulis −3y=3; koreksi menjadi −3y=−3.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya diagnosis operasi; tidak menurunkan ulang tiga operasi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai operasi seluruh baris Bab 3D dan verifikasi akhir Bab 5E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Variabel bebas yang dipaksa nol</h3></summary>

  <p><strong>Catatan:</strong> Satu jawaban yang benar dapat tetap gagal memenuhi tuntutan seluruh solusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan satu contoh solusi bukan seluruh keluarga.</p>

  <h4>Poin bahasan</h4>
  <p>solusi partikular; parameter hilang; contoh tandingan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_p satu anggota S; S umumnya lebih besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>uji jawaban tunggal → temukan solusi lain → tulis keluarga lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>untuk x+y=2, jawaban hanya (2,0) tidak lengkap; (0,2) juga solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Gunakan Bab 7 untuk prosedur; di sini fokus deteksi ketidaklengkapan.</p>

  <h4>Keterkaitan</h4>
  <p>Prosedur pemulihan keluarga berasal dari Bab 7B–E dan pangkal partikular Bab 9A. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Baris kontradiksi yang dibuang</h3></summary>

  <p><strong>Catatan:</strong> Baris yang tampak mengganggu justru dapat menjadi bukti penolakan semua kandidat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klaim solusi dari penghapusan baris bermasalah.</p>

  <h4>Poin bahasan</h4>
  <p>0=c tak nol; parameter tak relevan; kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>satu persamaan salah membuat irisan seluruh syarat kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>identifikasi baris akhir → baca sebagai persamaan → batalkan klaim konsistensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>audit x+y=2,2x+2y=5 yang disimpulkan garis karena satu variabel bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyamakan baris (0,0;1) dengan (0,0;0).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan pembacaan kontradiksi Bab 4E sebelum aturan jumlah parameter Bab 10D. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Kasus parameter yang hilang saat pembagian</h3></summary>

  <p><strong>Catatan:</strong> Rumus yang benar pada satu cabang belum mengklasifikasi seluruh keluarga parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memulihkan cabang nol sebelum menerima rumus umum.</p>

  <h4>Poin bahasan</h4>
  <p>pembagi a−1; cabang singular; syarat rumus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>domain rumus solusi dapat mengecualikan parameter yang tetap harus dianalisis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cari pembagi → buat cabang nol → kembali ke sistem awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>audit x+y=1,x+ay=a yang hanya dijawab (0,1) untuk semua a; pada a=1 seluruh x+y=1 solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambah cabang yang bertentangan dengan syarat soal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembalikan disiplin pembagian kasus Bab 12B–D dan pemeriksaan cakupan Bab 12F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Ruang kolom yang diambil dari matriks salah</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan pembangkit dapat ditemukan dengan menguji satu vektor terhadap garis ruang kolom asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan invariansi rank dari invariansi vektor pembangkit.</p>

  <h4>Poin bahasan</h4>
  <p>indeks pivot benar; vektor asli; dimensi ruang ambien.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>basis Col(A) berasal kolom A, bukan sembarang kolom RREF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cek ukuran dan keanggotaan vektor yang diklaim → ambil ulang kolom asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>A berkolom (1,3),(2,6): RREF memberi kolom pivot (1,0), tetapi (1,0)∉Col(A); klaim basis {(1,0)} salah dan basis kolom asli yang benar {(1,3)}.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori basis abstrak tidak diulang; cukup penyangkal numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai aturan kolom asli Bab 11D dan contoh perubahan ruang kolom Bab 11F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Audit solusi dan audit kelengkapan secara terpisah</h3></summary>

  <p><strong>Catatan:</strong> Kartu pemeriksaan memisahkan kebenaran anggota, kelengkapan keluarga, dan kelengkapan kasus parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pemeriksaan akhir yang menguji dua jenis klaim berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>kandidat memenuhi; jumlah parameter; semua cabang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>benar sebagai anggota tidak sama dengan lengkap sebagai himpunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>substitusi setiap kandidat → cek parameter n−r bila konsisten → verifikasi cakupan dua arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>audit {(2,0)} untuk x+y=2 dan keluarga (2−t,t); hanya keluarga kedua lengkap.</p>

  <h4>Batas Cakupan</h4>
  <p>Kartu audit khusus SPL; tidak menjadi peta administratif antarbuku.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 1C, Bab 7E, Bab 10D, dan Bab 12F sebelum tugas integratif Bab 19. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tugas integratif sistem linear</h2></summary>

<p><strong>Catatan:</strong> Menggabungkan klasifikasi, parameter, interpretasi dan pemeriksaan melalui tugas baru dengan keluaran terukur.</p>

  <details>
  <summary><h3>A. Sistem tinggi dengan solusi unik yang terverifikasi</h3></summary>

  <p><strong>Catatan:</strong> Dua versi data tambahan menuntut pembaca memeriksa konsistensi sebelum menyebut jawaban unik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem lebih banyak persamaan daripada variabel.</p>

  <h4>Poin bahasan</h4>
  <p>cek konsistensi persamaan tambahan; rank penuh kolom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A berukuran 3×2 dapat rank 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>eliminasi → cari solusi → uji tiga persamaan → jelaskan keunikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y=4,2x−y=2,3x=6 memberi (2,2); ubah persamaan terakhir menjadi 3x=7 dan tentukan status.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyimpulkan konflik hanya dari m lebih besar dari n.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan sistem tinggi Bab 10C, pemeriksaan persamaan ekstra Bab 14E, dan verifikasi Bab 5E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>B. Sistem lebar dengan dua arah bebas</h3></summary>

  <p><strong>Catatan:</strong> Keluaran harus menyertakan kedua arah bebas agar kelengkapan tidak disembunyikan di balik beberapa titik contoh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan seluruh keluarga dan membuktikan kelengkapannya.</p>

  <h4>Poin bahasan</h4>
  <p>dua kendala; empat variabel; dua parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x+z=2,y+w=3 memiliki n=4,r=2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>tetapkan z=s,w=t → tulis vektor pangkal dan dua arah → cek semua koordinat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(x,y,z,w)=(2,3,0,0)+s(−1,0,1,0)+t(0,−1,0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Nyatakan s,t∈ℝ independen; bukan memilih beberapa sampel saja.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan dua parameter Bab 7C, independensi arah Bab 8E, dan hitungan nullitas Bab 9F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>C. Keluarga dua parameter dengan tiga jenis solusi</h3></summary>

  <p><strong>Catatan:</strong> Klasifikasi harus membagi seluruh bidang parameter menjadi wilayah saling lepas dengan status yang jelas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan klasifikasi yang lengkap dan saling lepas.</p>

  <h4>Poin bahasan</h4>
  <p>parameter a,b; pivot a; ruas kanan kompatibel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x+y=2,x+(1+a)y=b memberi ay=b−2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>a≠0: y=(b−2)/a,x=2−y; a=0,b=2: tak hingga; a=0,b≠2: kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>verifikasi (a,b)=(1,3),(0,2),(0,3) lalu buktikan formula cabang.</p>

  <h4>Batas Cakupan</h4>
  <p>Cabang parameter harus mencakup seluruh ℝ², bukan hanya contoh pasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan eliminasi bersyarat Bab 12B–D dan audit cakupan Bab 12F. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>D. Neraca aliran dengan larangan nilai negatif</h3></summary>

  <p><strong>Catatan:</strong> Tugas memiliki dua jawaban berbeda yang sama-sama perlu ditulis: keluarga aljabar dan bagian yang layak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parameter aljabar dan rentang layak model.</p>

  <h4>Poin bahasan</h4>
  <p>suplai 12; kebutuhan cabang; nonnegatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f₁+f₂=12, f₂−f₃=5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f₃=t → f₂=5+t,f₁=7−t → iris nonnegatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>keluarga (7−t,5+t,t), t∈ℝ secara aljabar; layak tepat 0≤t≤7.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa optimasi; tidak memilih satu t sebagai terbaik.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan neraca Bab 15A–B, pembatasan parameter Bab 15B, dan kelayakan Bab 14C. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>E. Interpolasi dan satu pengukuran pemeriksa</h3></summary>

  <p><strong>Catatan:</strong> Prediksi pada titik baru menjadi alat menolak model tanpa mengulang penyusunan koefisien dari awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji model koefisien terhadap seluruh data.</p>

  <h4>Poin bahasan</h4>
  <p>derajat ≤2; tiga koefisien; data tambahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(t)=a+bt+ct².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>susun dari p(0)=2,p(1)=4,p(2)=8 → temukan p → cek p(3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>p(t)=2+t+t² memberi p(3)=14; jelaskan mengapa data tambahan p(3)=15 menolak model.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah derajat atau merata-ratakan data ketika soal meminta solusi eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan interpolasi Bab 16A–B dan pemeriksaan batas derajat Bab 16E. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

  <details>
  <summary><h3>F. Sertifikat konflik dari kombinasi persamaan</h3></summary>

  <p><strong>Catatan:</strong> Kontradiksi disajikan sebagai sertifikat singkat yang dapat diperiksa tanpa mempercayai seluruh jejak eliminasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan alasan ketidakkonsistenan yang dapat diperiksa langsung.</p>

  <h4>Poin bahasan</h4>
  <p>kombinasi ruas kiri nol; ruas kanan tak nol; argumen tanpa semua solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>jika kombinasi persamaan menghasilkan 0=c≠0 maka S=∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>pilih koefisien kombinasi → tulis hasil di dua ruas → nyatakan kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>x+y+z=1, x−y+z=2, 2x+2z=4: jumlah dua pertama mengharuskan 2x+2z=3, bertentangan dengan 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikat cukup membuktikan kosong; tidak menyatakan persamaan ketiga selalu independen.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan kombinasi reversibel Bab 3C dan makna baris kontradiksi Bab 4E; berbeda dari pencarian solusi Bab 5. Sumber: Gilbert Strang, Introduction to Linear Algebra, 5th ed. (2016), Bab 2 (Solving Linear Equations).</p>

  </details>

</details>

<h1>Masalah Transportasi dan Distribusi</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Buku 19 membahas model transportasi satu komoditas, penyusunan tabel transportasi, keseimbangan pasokan-permintaan (sumber semu dan tujuan semu), solusi awal (Pojok Barat Laut, Biaya Terkecil, dan Aproksimasi Vogel), uji optimalitas (Batu Loncatan dan MODI), perbaikan alokasi, serta evaluasi penghematan dan keputusan gudang dasar. Masalah penugasan murni (assignment problem) dan algoritma Hungaria menjadi milik Buku 20, sedangkan algoritma graf umum menjadi milik cabang Matematika Diskrit.</p>

<details>
<summary><h2>Bab 1: Gagasan masalah transportasi</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan struktur jaringan distribusi satu komoditas dari beberapa sumber ke beberapa tujuan, biaya angkut per satuan, dan syarat dasar agar rencana kirim layak.</p>

  <details>
  <summary><h3>A. Sumber dan tujuan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan himpunan titik asal (pabrik/gudang) dan titik penerima (pasar/toko) beserta kapasitas masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan sumber, tujuan, pasokan, dan permintaan secara tepat ke dalam model distribusi satu komoditas (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi m sumber (S<sub>1</sub>, ..., S<sub>m</sub>) dengan kapasitas pasokan a<sub>i</sub> satuan.</li>
    <li>Identifikasi n tujuan (T<sub>1</sub>, ..., T<sub>n</sub>) dengan kebutuhan permintaan b<sub>j</sub> satuan.</li>
    <li>Pengiriman hanya bergerak satu arah dari sumber ke tujuan tanpa aliran balik pada model dasar.</li>
    <li>Kesamaan satuan ukur (ton, palet, karung) antara pasokan dan permintaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah keputusan x<sub>ij</sub> &ge; 0 menyatakan banyak satuan komoditas yang dikirim dari sumber ke-i ke tujuan ke-j. Kapasitas pasokan dilambangkan a<sub>i</sub> dan permintaan dilambangkan b<sub>j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat kelayakan dasar: &Sigma;<sub>j=1..n</sub> x<sub>ij</sub> = a<sub>i</sub> untuk tiap i = 1..m, &Sigma;<sub>i=1..m</sub> x<sub>ij</sub> = b<sub>j</sub> untuk tiap j = 1..n, dan x<sub>ij</sub> &ge; 0 (jika sistem seimbang &Sigma;a<sub>i</sub> = &Sigma;b<sub>j</sub>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A Distribusi Beras, 3 gudang memiliki pasokan a = (40, 60, 50) ton (total 150 ton) dan 3 pasar meminta b = (50, 60, 40) ton (total 150 ton). Jumlah peubah aliran x<sub>ij</sub> adalah 3 &times; 3 = 9 rute.</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah aliran melalui gudang perantara (transshipment) hanya disentuh sepintas di Bab 16; algoritma graf umum (jalur terpendek/pohon merentang) menjadi milik cabang Matematika Diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan linear di Buku 16 ke struktur khusus matriks transportasi yang lebih ringkas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan satuan pasokan (karung 50 kg) dengan permintaan (ton) sebelum menyusun kendala baris dan kolom.</p>
  </details>

  <details>
  <summary><h3>B. Biaya angkut per satuan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter c<sub>ij</sub> sebagai biaya linear untuk memindahkan satu satuan barang pada rute (i, j).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merumuskan fungsi tujuan biaya angkut total dan menguji asumsi proporsionalitas tarif per satuan (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen c<sub>ij</sub>: tarif truk, bongkar muat variabel, dan asuransi per satuan.</li>
    <li>Asumsi linearitas: mengirim 10 ton berbiaya tepat 10 kali mengirim 1 ton.</li>
    <li>Perbedaan biaya tetap sewa gudang (di luar model dasar) dengan biaya angkut variabel.</li>
    <li>Menangani rute terlarang dengan biaya penalti sangat besar M.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c<sub>ij</sub> menyatakan biaya angkut per satuan barang dari sumber i ke tujuan j. Fungsi tujuan total ditulis Z = &Sigma;<sub>i</sub> &Sigma;<sub>j</sub> c<sub>ij</sub> x<sub>ij</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan fungsi tujuan: (1) pastikan c<sub>ij</sub> dalam satu mata uang dan per satu satuan barang; (2) kalikan tiap rute dengan peubah x<sub>ij</sub>; (3) jumlahkan seluruh m &times; n suku untuk diminimumkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model A Beras memiliki matriks biaya (ribu rupiah/ton): P1 = (8, 6, 10), P2 = (9, 12, 13), P3 = (14, 9, 16). Mengirim 30 ton dari P1 ke T3 menghabiskan 30 &times; 10 = 300 ribu rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Diskon volume bertingkat (piecewise) atau biaya sewa truk penuh per perjalanan berada di luar model transportasi linear dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan penulisan fungsi tujuan di Bab 1A dan menjadi masukan utama metode solusi awal Bab 4 sampai 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya tetap sewa armada bulanan ke dalam c<sub>ij</sub> sehingga pengiriman nol pun terkesan gratis padahal tetap berbiaya.</p>
  </details>

  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Membedah kasus Distribusi Beras 3&times;3 secara utuh dari narasi hingga formulasi program linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menerjemahkan narasi distribusi sederhana menjadi model matematika transportasi yang siap diselesaikan (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca data pasokan P1=40, P2=60, P3=50 ton dan permintaan T1=50, T2=60, T3=40 ton.</li>
    <li>Menyusun 3 kendala pasokan dan 3 kendala permintaan lengkap.</li>
    <li>Mengecek total pasokan = total permintaan = 150 ton.</li>
    <li>Menandai salah satu rencana kirim layak sederhana untuk intuisi awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana kirim layak (feasible solution) adalah himpunan x<sub>ij</sub> &ge; 0 yang memenuhi seluruh kendala baris a<sub>i</sub> dan kolom b<sub>j</sub> secara serentak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total pasokan = 40+60+50 = 150; total permintaan = 50+60+40 = 150. Kendala baris: x<sub>11</sub>+x<sub>12</sub>+x<sub>13</sub>=40; x<sub>21</sub>+x<sub>22</sub>+x<sub>23</sub>=60; x<sub>31</sub>+x<sub>32</sub>+x<sub>33</sub>=50.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika manajer memilih rencana sederhana P1&rarr;T1=40, P2&rarr;T1=10, P2&rarr;T2=50, P3&rarr;T2=10, P3&rarr;T3=40, total biayanya 40(8)+10(9)+50(12)+10(9)+40(16) = 320+90+600+90+640 = 1.740 ribu rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian solusi optimal belum dilakukan di bab ini; kita baru memastikan model dan kelayakan rencana kirim.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus acuan utama (Model A) yang terus dipakai dari Bab 2 hingga Bab 10 agar perbandingan antar-metode jelas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rencana kirim pertama yang memenuhi seluruh pesanan otomatis sudah termurah padahal belum diuji terhadap alternatif lain.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Membangun kebiasaan audit cepat kelayakan rencana kirim sebelum menghitung biaya total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memverifikasi jumlah baris, jumlah kolom, non-negativitas, dan ketelitian perkalian biaya pada setiap rencana kirim (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan silang tiap baris harus tepat sama dengan pasokan a<sub>i</sub>.</li>
    <li>Penjumlahan silang tiap kolom harus tepat sama dengan permintaan b<sub>j</sub>.</li>
    <li>Tidak boleh ada alokasi bernilai negatif (x<sub>ij</sub> &ge; 0).</li>
    <li>Menghitung ulang Z dengan menjumlahkan per baris dan membandingkannya dengan penjumlahan per kolom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji keseimbangan sel: &Sigma;<sub>j</sub> x<sub>ij</sub> = a<sub>i</sub> dan &Sigma;<sub>i</sub> x<sub>ij</sub> = b<sub>j</sub>; uji konsistensi total: &Sigma;<sub>i</sub> a<sub>i</sub> = &Sigma;<sub>j</sub> b<sub>j</sub> = &Sigma;<sub>i,j</sub> x<sub>ij</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 4 langkah: (1) cek x<sub>ij</sub> &ge; 0; (2) jumlahkan baris satu per satu; (3) jumlahkan kolom satu per satu; (4) kalikan tiap sel isi dengan c<sub>ij</sub> lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada rencana optimal Model A: P1&rarr;T2=10 (60), P1&rarr;T3=30 (300), P2&rarr;T1=50 (450), P2&rarr;T3=10 (130), P3&rarr;T2=50 (450). Jumlah baris: 40, 60, 50. Jumlah kolom: 50, 60, 40. Total Z = 1.390 ribu (hemat 350 ribu dibanding 1.740).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas uji optimalitas formal (Batu Loncatan dan MODI) yang baru diajarkan pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari kesalahan aritmatika dasar sebelum melangkah ke Bab 2 (tabel transportasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung percaya pada total biaya tanpa menjumlahkan ulang baris dan kolom sehingga 10 ton barang terlewat atau terkirim ganda.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun tabel biaya</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan membaca data rute tertulis dan menyusunnya menjadi matriks biaya siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengekstrak tarif angkut per satuan dari soal cerita ke matriks m&times;n tanpa tertukar baris dan kolom (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi tetap: baris selalu menyatakan sumber, kolom selalu menyatakan tujuan.</li>
    <li>Mengekstrak angka pasokan dan permintaan ke pinggir kanan dan bawah matriks.</li>
    <li>Mengonversi tarif per peti/truk ke tarif per satuan seragam.</li>
    <li>Menandai sel rute yang tidak tersedia dengan tanda blok atau biaya M.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks biaya C berukuran m&times;n dengan elemen c<sub>ij</sub> di perpotongan baris sumber i dan kolom tujuan j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: tulis nama sumber di sisi kiri, nama tujuan di atas, isi c<sub>ij</sub> di tengah, tulis a<sub>i</sub> di kanan, b<sub>j</sub> di bawah, dan total di sudut kanan bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan cepat: pabrik semen P1(120), P2(180), P3(100) mengirim ke proyek K1(90), K2(110), K3(130), K4(70) dengan tarif P1=(18,15,22,14), P2=(16,12,17,20), P3=(21,14,15,19) ribu/ton. Total pasokan = total permintaan = 400 ton (Model C).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari perhitungan alokasi sebelum tabel terverifikasi penuh; latihan solusi awal dimulai di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi Bab 2 dan soal cerita panjang di Bab 14 serta Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi baris dan kolom di tengah pengerjaan sehingga tarif P1&rarr;K4 tertulis pada sel P2&rarr;K3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Menyusun tabel transportasi</h2></summary>

<p><strong>Catatan:</strong> Mengubah model program linear berpeubah banyak menjadi satu tabel transportasi ringkas sehingga seluruh perhitungan alokasi, biaya, dan uji optimalitas terbaca dalam satu layar.</p>

  <details>
  <summary><h3>A. Baris sumber</h3></summary>
  <p><strong>Catatan:</strong> Menata seluruh informasi titik asal di sisi kiri dan kanan tabel transportasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun baris sumber beserta kolom pasokan a<sub>i</sub> dengan konsisten pada tabel transportasi (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap baris mewakili tepat satu sumber fisik (atau satu sumber semu bila diperlukan).</li>
    <li>Kolom paling kanan menampung nilai pasokan a<sub>i</sub> yang tidak berubah selama iterasi.</li>
    <li>Label sumber mencantumkan nama ringkas (P1, P2, P3) beserta satuan di judul tabel.</li>
    <li>Total pasokan &Sigma;a<sub>i</sub> ditulis di sudut kanan bawah untuk verifikasi silang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris i (i = 1..m) memuat pasangan (c<sub>ij</sub>, x<sub>ij</sub>) untuk semua tujuan j serta nilai kapasitas tetap a<sub>i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format sel standar: tulis biaya satuan c<sub>ij</sub> di sudut kanan atas sel (dalam kotak kecil) dan jumlah alokasi x<sub>ij</sub> di tengah sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A Beras, baris P1 memuat kotak biaya (8, 6, 10) dan pasokan a<sub>1</sub>=40; baris P2 memuat (9, 12, 13) dan a<sub>2</sub>=60; baris P3 memuat (14, 9, 16) dan a<sub>3</sub>=50.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan baris khusus gudang transshipment pada bab ini; dibahas ringkas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mengorganisasi data Bab 1 ke dalam bentuk visual baku yang dipakai di seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka alokasi di sudut kotak biaya sehingga tertukar antara tarif Rp10.000/ton dan pengiriman 10 ton.</p>
  </details>

  <details>
  <summary><h3>B. Kolom tujuan</h3></summary>
  <p><strong>Catatan:</strong> Menata seluruh titik penerima beserta angka permintaannya di bagian atas dan bawah tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun kolom tujuan beserta baris permintaan b<sub>j</sub> secara rapi dan bebas ambigu (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kolom mewakili satu pasar, proyek, gudang cabang, atau tujuan semu.</li>
    <li>Baris paling bawah mencatat permintaan b<sub>j</sub> masing-masing tujuan.</li>
    <li>Penulisan satuan biaya dan satuan muatan wajib seragam di seluruh kolom.</li>
    <li>Menyediakan ruang sisa di bagian atas/samping untuk nilai pengganda MODI (u<sub>i</sub>, v<sub>j</sub>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom j (j = 1..n) menampung seluruh aliran masuk ke tujuan j dengan batas tepat &Sigma;<sub>i</sub> x<sub>ij</sub> = b<sub>j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur vertikal kolom: judul tujuan j &rarr; n+... m sel (c<sub>ij</sub>, x<sub>ij</sub>) &rarr; angka permintaan b<sub>j</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C Semen (400 ton), empat kolom adalah K1(90), K2(110), K3(130), dan K4(70). Penjumlahan mendatar 90+110+130+70 = 400 cocok dengan jumlah pasokan 120+180+100 = 400.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas kolom tujuan semu secara mendalam; aturan dummy diajarkan lengkap di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tata letak baris Bab 2A menjadi kisi m&times;n penuh yang siap menerima metode solusi awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis permintaan kota sebagai angka negatif sehingga pembaca salah menafsirkan arah arus barang.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan pengisian tabel kosong dengan data Model D Air Mineral 3&times;4 secara langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengisi seluruh sel tabel transportasi termasuk kotak biaya, pasokan, dan permintaan dari soal tertulis (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memindahkan 12 tarif c<sub>ij</sub> dari daftar harga ke kisi 3&times;4.</li>
    <li>Menempatkan pasokan A1=300, A2=400, A3=300 palet di sisi kanan.</li>
    <li>Menempatkan permintaan D1=200, D2=250, D3=300, D4=250 palet di sisi bawah.</li>
    <li>Memastikan ruang tengah sel dikosongkan sampai alokasi awal dimulai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel transportasi lengkap (kosong alokasi) memuat 12 kotak biaya c<sub>ij</sub>, 3 nilai a<sub>i</sub>, 4 nilai b<sub>j</sub>, dan 1 total gabungan 1.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pengisian bebas galat: isi semua biaya baris demi baris dulu, lalu cek silang per kolom dengan naskah soal asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model D Air Mineral (ribu rupiah/palet): A1=(25, 18, 22, 30), A2=(19, 24, 16, 20), A3=(28, 20, 18, 15). Cek total: 300+400+300 = 1.000 dan 200+250+300+250 = 1.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menghitung biaya total karena alokasi x<sub>ij</sub> belum diisi; Model D diselesaikan penuh di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa tabel yang sama berlaku untuk skala kecil (Model A) maupun skala lebih besar (Model C dan D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin tarif P2&rarr;D3 (16) ke sel P3&rarr;D2 (20) karena tidak membaca judul baris dan kolom secara berpasangan.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah jumlah seluruh pasokan sama dengan jumlah seluruh permintaan sebelum masuk ke algoritma alokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menentukan status seimbang atau tidak seimbang suatu tabel transportasi dan menghitung selisihnya (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung S = &Sigma;<sub>i=1..m</sub> a<sub>i</sub> dan D = &Sigma;<sub>j=1..n</sub> b<sub>j</sub> secara terpisah.</li>
    <li>Jika S = D, tabel seimbang dan langsung siap diolah.</li>
    <li>Jika S &gt; D, terdapat kelebihan pasokan sebesar S &minus; D (perlu tujuan semu).</li>
    <li>Jika S &lt; D, terdapat kekurangan pasokan sebesar D &minus; S (perlu sumber semu).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih keseimbangan &delta; = &Sigma;a<sub>i</sub> &minus; &Sigma;b<sub>j</sub>. Tabel seimbang tepat bila &delta; = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur wajib sebelum Bab 4: hitung S, hitung D, tulis &delta; = S &minus; D. Jangan pernah menjalankan Pojok Barat Laut, Biaya Terkecil, atau Vogel jika &delta; &ne; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model A Beras: S=150, D=150 (&delta;=0, seimbang). Model B1 Pupuk: S=30+50+40=120, D=25+30+20+25=100 (&delta;=+20, perlu tujuan semu G5 berpermintaan 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penentuan biaya penalti pada sumber/tujuan semu dijelaskan di Bab 3B dan 3C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan logis langsung menuju Bab 3 (Kasus seimbang dan tak seimbang).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengisi sel tanpa mengecek S dan D sehingga algoritma berakhir dengan sisa barang atau pesanan tak terlayani tanpa disadari.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa jumlah sel basis</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan aturan klasik banyaknya sel terisi (basis) agar tabel siap diuji optimalitasnya nanti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung jumlah sel basis yang disyaratkan (m + n &minus; 1) dan mengenali kasus degenerasi awal (Vanderbei, 2001, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus banyak sel basis non-degenerat adalah m + n &minus; 1.</li>
    <li>Pada matriks 3&times;3 dibutuhkan 3 + 3 &minus; 1 = 5 sel terisi.</li>
    <li>Pada matriks 3&times;4 dibutuhkan 3 + 4 &minus; 1 = 6 sel terisi.</li>
    <li>Bila sel terisi kurang dari m + n &minus; 1, tabel mengalami degenerasi (perlu sel nol semu &epsilon;).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat kebebasan kisi m&times;n adalah m + n &minus; 1 karena satu kendala dari m + n persamaan selalu bergantung linear (jumlah baris = jumlah kolom).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek setelah alokasi awal: hitung sel bertanda basis (k). Jika k = m + n &minus; 1, aman; jika k &lt; m + n &minus; 1, tambahkan (m + n &minus; 1 &minus; k) sel nol independen tanpa membentuk lintasan tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A Beras (3&times;3), rencana awal Pojok Barat Laut mengisi 5 sel: (1,1), (2,1), (2,2), (3,2), (3,3). Karena 5 = 3 + 3 &minus; 1, solusi awal tidak degenerat.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan teknis degenerasi di tengah iterasi diperagakan secara konkret pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori bagi prosedur MODI (m + n persamaan, m + n &minus; 1 tautan basis) di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka semua sel bernilai nol otomatis bukan basis, padahal tepat 1 sel nol mungkin wajib ditandai sebagai basis saat degenerasi terjadi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Kasus seimbang dan tak seimbang</h2></summary>

<p><strong>Catatan:</strong> Menangani ketimpangan antara total pasokan dan total permintaan menggunakan sumber semu maupun tujuan semu beserta penafsiran bisnisnya.</p>

  <details>
  <summary><h3>A. Jumlah pasokan dan permintaan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga kondisi neraca jaringan: seimbang, surplus pasokan, dan defisit pasokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengklasifikasikan neraca pasokan dan permintaan serta menafsirkan artinya bagi stok gudang atau pesanan tertunda (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Surplus (&Sigma;a<sub>i</sub> &gt; &Sigma;b<sub>j</sub>): ada barang yang tidak jadi dikirim dan tersimpan di pabrik.</li>
    <li>Defisit (&Sigma;a<sub>i</sub> &lt; &Sigma;b<sub>j</sub>): ada permintaan pasar yang tidak terpenuhi.</li>
    <li>Seimbang (&Sigma;a<sub>i</sub> = &Sigma;b<sub>j</sub>): seluruh stok habis terdistribusi dan seluruh permintaan terpenuhi.</li>
    <li>Kewajiban menyeimbangkan tabel sebelum menjalankan metode solusi awal mana pun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S = &Sigma;a<sub>i</sub>, D = &Sigma;b<sub>j</sub>. Jika S &gt; D, tambahkan tujuan semu berpermintaan S &minus; D; jika S &lt; D, tambahkan sumber semu berpasokan D &minus; S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan S dan D. Hitung selisih mutlak |S &minus; D|. Pilih satu sisi untuk ditambahi satu baris atau satu kolom semu (dummy) sehingga S' = D' = maks(S, D).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1 Pupuk, S = 30+50+40 = 120 ton sedangkan D = 25+30+20+25 = 100 ton (surplus 20 ton). Pada Model B2, S = 30+45+25 = 100 ton sedangkan D = 40+50+30 = 120 ton (defisit 20 ton).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model penalti bertingkat per pelanggan atau batas kapasitas jalan; fokus pada penyeimbangan baku.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti uji keseimbangan Bab 2D menjadi tindakan korektif nyata sebelum Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memangkas angka pasokan atau permintaan secara sepihak tanpa menambahkan kolom/baris semu sehingga solusi terbaik justru hilang.</p>
  </details>

  <details>
  <summary><h3>B. Sumber semu</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan baris pabrik bayangan saat total permintaan pasar melampaui kapasitas seluruh pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menambahkan baris sumber semu beserta biaya angkut nol atau biaya penalti kekurangan pasokan (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber semu ditambahkan sebagai baris ke-(m+1) dengan pasokan D &minus; S.</li>
    <li>Jika tidak ada denda kekurangan, seluruh biaya c<sub>m+1,j</sub> diisi 0.</li>
    <li>Jika kota tertentu memiliki denda kekurangan p<sub>j</sub>, isi c<sub>m+1,j</sub> = p<sub>j</sub>.</li>
    <li>Alokasi x<sub>m+1,j</sub> berarti permintaan kota j yang gagal dipasok.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris sumber semu S<sub>d</sub> memiliki pasokan a<sub>d</sub> = D &minus; S &gt; 0 dan tarif c<sub>d,j</sub> = 0 (atau denda penalti p<sub>j</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung defisit D &minus; S; (2) tambah baris S<sub>d</sub> di bawah; (3) isi c<sub>d,j</sub> = 0 (atau p<sub>j</sub>); (4) verifikasi jumlah baris dan kolom kini sama dengan D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B2 (a = [30, 45, 25], b = [40, 50, 30]), tambahkan baris P4 dengan pasokan 20 dan tarif (0, 0, 0). Solusi optimalnya mengalokasikan P4&rarr;K2 = 5 dan P4&rarr;K3 = 15 (total biaya angkut 900 ribu rupiah).</p>
  <h4>Batas Cakupan</h4>
  <p>Alokasi ke sumber semu tidak boleh dianggap sebagai kiriman fisik oleh tim ekspedisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kebalikan simetris dari tujuan semu pada Bab 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi tarif sumber semu dengan angka rata-rata kota lain sehingga model salah memilih kota mana yang dikorbankan.</p>
  </details>

  <details>
  <summary><h3>C. Tujuan semu</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kolom pasar bayangan saat total pasokan pabrik melebihi total permintaan pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menambahkan kolom tujuan semu dan menjelaskan pabrik mana yang menyimpan kelebihan stok (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan semu ditambahkan sebagai kolom ke-(n+1) dengan permintaan S &minus; D.</li>
    <li>Biaya angkut ke tujuan semu umumnya 0 (atau biaya simpan lokal h<sub>i</sub>).</li>
    <li>Alokasi x<sub>i,n+1</sub> menunjukkan sisa stok yang tetap berada di pabrik i.</li>
    <li>Pada perhitungan Vogel (VAM), biaya 0 pada kolom semu ikut dihitung dalam penalti baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom tujuan semu G<sub>d</sub> memiliki permintaan b<sub>d</sub> = S &minus; D &gt; 0 dan tarif c<sub>i,d</sub> = 0 (atau biaya simpan h<sub>i</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung surplus S &minus; D; (2) tambah kolom G<sub>d</sub> di kanan; (3) isi c<sub>i,d</sub> = 0 (atau h<sub>i</sub>); (4) verifikasi S = D' = 120.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1 Pupuk (S=120, D=100), tambahkan kolom G5 berpermintaan 20 dengan tarif (0, 0, 0). Solusi optimal menempatkan seluruh sisa 20 ton di P2 (P2&rarr;G5 = 20) dengan total biaya kirim 1.025 ribu rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika seluruh pabrik memiliki biaya simpan sama besar, penambahan konstanta h pada kolom semu hanya menggeser nilai Z sebesar h(S &minus; D) tanpa mengubah alokasi.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada latihan Bab 11, Bab 12, dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kolom semu saat menghitung penalti VAM atau salah mengartikan P2&rarr;G5=20 sebagai pengiriman ke gudang fiktif.</p>
  </details>

  <details>
  <summary><h3>D. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan Model B1 Pupuk (surplus) secara ringkas dan membandingkan posisi sisa stoknya dengan Model B2 (defisit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membaca tabel solusi tak seimbang dan menerjemahkannya menjadi rekomendasi stok maupun penjatahan pasokan (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca matriks biaya Model B1 (ribu/ton): P1=(12,10,15,11,0), P2=(14,9,13,16,0), P3=(11,13,10,12,0).</li>
    <li>Memeriksa solusi optimal Model B1: P1&rarr;G1=5, P1&rarr;G4=25, P2&rarr;G2=30, P2&rarr;G5=20, P3&rarr;G1=20, P3&rarr;G3=20.</li>
    <li>Memverifikasi total biaya Model B1: 5(12)+25(11)+30(9)+20(0)+20(11)+20(10) = 60+275+270+0+220+200 = 1.025 ribu.</li>
    <li>Membandingkan dengan Model B2 optimal: P1&rarr;K1=30, P2&rarr;K2=45, P3&rarr;K1=10, P3&rarr;K3=15, P4(semu)&rarr;K2=5, P4&rarr;K3=15 (biaya 900 ribu).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana fisik nyata diperoleh dengan mengabaikan sel baris/kolom semu setelah solusi optimal ditemukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek biaya total dua arah: jumlahkan biaya sel fisik saja dan pastikan cocok dengan Z termasuk sel semu berbiaya 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1, manajer tidak perlu mengirim 20 ton dari P2 karena P2 memiliki tarif relatif mahal ke G1, G3, dan G4; menyimpan 20 ton di P2 menghemat biaya angkut dibanding menahan stok di P1 atau P3.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji MODI penuh untuk Model B1 baru dijabarkan di Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai praktis konsep dummy bagi perencanaan persediaan pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membayar biaya angkut palsu atau menghapus alokasi dummy sebelum mengecek jumlah sel basis m + n &minus; 1.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan keputusan operasional dari solusi model tak seimbang agar mudah dipahami pihak non-teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu melaporkan hasil alokasi seimbang dan tak seimbang secara jelas dalam satu paragraf keputusan (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan daftar pengiriman fisik dari catatan sisa stok (tujuan semu) atau kekurangan (sumber semu).</li>
    <li>Sertakan total biaya kirim dalam satuan rupiah lengkap.</li>
    <li>Sebutkan asumsi biaya semu = 0 (tidak ada denda atau biaya simpan diferensial).</li>
    <li>Tandai jika terdapat alternatif rencana dengan biaya yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan keputusan standar memuat: status neraca (surplus/defisit), jadwal kirim fisik, alokasi semu, dan total biaya Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pola 3 kalimat: (1) status keseimbangan dan total muatan; (2) rincian rute aktif; (3) implikasi stok sisa atau pesanan yang tertunda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan singkat Model B2: permintaan melampaui pasokan 20 ton. Pengiriman optimal menghabiskan Rp900.000 (P1&rarr;K1=30, P2&rarr;K2=45, P3&rarr;K1=10, P3&rarr;K3=15). Akibatnya, K2 kurang 5 ton dan K3 kurang 15 ton.</p>
  <h4>Batas Cakupan</h4>
  <p>Format laporan manajerial panjang beserta analisis kepekaan disajikan di Bab 18D.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian persiapan tabel Bab 1 sampai 3 sebelum masuk ke algoritma solusi awal Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menulis angka Z tanpa menyebutkan kota mana yang kekurangan pasokan 15 ton.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Solusi awal pojok barat laut</h2></summary>

<p><strong>Catatan:</strong> Mempelajari metode solusi awal paling mekanis dan cepat (Northwest Corner Method) sebagai titik berangkat menuju uji optimalitas.</p>

  <details>
  <summary><h3>A. Langkah pengisian</h3></summary>
  <p><strong>Catatan:</strong> Mengikuti aturan baku mulai dari sel kiri atas (1,1) dan bergerak ke kanan atau ke bawah hingga seluruh pasokan dan permintaan habis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjalankan algoritma Pojok Barat Laut pada tabel seimbang berukuran berapa pun secara tepat (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai selalu dari sel sudut kiri atas (1,1).</li>
    <li>Alokasikan x<sub>ij</sub> = min(sisa a<sub>i</sub>, sisa b<sub>j</sub>).</li>
    <li>Jika sisa baris habis, coret baris dan turun satu langkah ke sel (i+1, j); jika sisa kolom habis, geser ke kanan ke sel (i, j+1).</li>
    <li>Jika baris dan kolom habis bersamaan (bukan sel terakhir), tandai satu sel nol sebagai basis untuk menjaga m + n &minus; 1 sel basis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan transisi Pojok Barat Laut: x<sub>ij</sub> = min(r<sub>i</sub>, k<sub>j</sub>), lalu perbarui r<sub>i</sub> &larr; r<sub>i</sub> &minus; x<sub>ij</sub> dan k<sub>j</sub> &larr; k<sub>j</sub> &minus; x<sub>ij</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi sampai mencapai sudut kanan bawah (m, n): tentukan min(sisa baris, sisa kolom) &rarr; catat di sel &rarr; kurangi margin baris dan kolom &rarr; bergerak ke kanan atau bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh mini pada tabel 2&times;2 dengan pasokan a = (30, 20) dan permintaan b = (25, 25): mulai dari (1,1), isi x<sub>11</sub> = min(30,25) = 25 (kolom 1 habis, sisa baris 1 = 5); geser kanan ke (1,2), isi x<sub>12</sub> = min(5,25) = 5 (baris 1 habis, sisa kolom 2 = 20); turun ke (2,2), isi x<sub>22</sub> = 20. Metode ini sama sekali tidak melihat angka biaya c<sub>ij</sub>. Latihan singkat: tentukan alokasi NW untuk a = (35, 15) dan b = (20, 30).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggabungkan heuristik biaya terkecil pada bab ini; biaya terkecil dipelajari di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik tolok ukur pertama bagi seluruh perbandingan metode di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sel termurah di langkah awal padahal sedang diminta menjalankan metode Pojok Barat Laut.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan Model A Distribusi Beras 3&times;3 secara lengkap menggunakan metode Pojok Barat Laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghasilkan tabel alokasi awal dan menghitung biaya total Pojok Barat Laut untuk Model A (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: sel (1,1), alokasi min(40, 50) = 40. Baris P1 habis; sisa T1 = 10.</li>
    <li>Langkah 2: turun ke (2,1), alokasi min(60, 10) = 10. Kolom T1 habis; sisa P2 = 50.</li>
    <li>Langkah 3: geser ke (2,2), alokasi min(50, 60) = 50. Baris P2 habis; sisa T2 = 10.</li>
    <li>Langkah 4: turun ke (3,2), alokasi min(50, 10) = 10; sisa P3 = 40. Langkah 5: (3,3) = 40.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi awal layak Model A (NW): x<sub>11</sub>=40, x<sub>21</sub>=10, x<sub>22</sub>=50, x<sub>32</sub>=10, x<sub>33</sub>=40 (selain itu 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya total: Z<sub>NW</sub> = 40(8) + 10(9) + 50(12) + 10(9) + 40(16).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil hitungan tepat: 320 + 90 + 600 + 90 + 640 = 1.740 ribu rupiah (Rp1.740.000). Jumlah sel terisi = 5 = 3 + 3 &minus; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbaikan biaya dari 1.740 menjadi 1.390 ribu baru dikerjakan di Bab 7 sampai Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil Z<sub>NW</sub> = 1.740 ini menjadi patokan langsung saat kita menguji optimalitas di Bab 7 dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui sisa permintaan T1 dari 50 menjadi 10 setelah mengisi sel (1,1), sehingga total kolom T1 membengkak menjadi 90.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memastikan alokasi Pojok Barat Laut memenuhi seluruh kendala baris, kolom, dan jumlah sel basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengaudit hasil Pojok Barat Laut dalam 30 detik tanpa melewatkan degenerasi (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah baris: P1=40, P2=10+50=60, P3=10+40=50 (cocok).</li>
    <li>Cek jumlah kolom: T1=40+10=50, T2=50+10=60, T3=40 (cocok).</li>
    <li>Cek jumlah sel basis: 5 = 3 + 3 &minus; 1 (non-degenerat).</li>
    <li>Cek tidak ada lintasan tertutup di antara sel basis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola sel terisi metode Pojok Barat Laut selalu membentuk tangga monoton dari kiri atas ke kanan bawah (sehingga bebas lintasan tertutup).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa struktur tangga: setiap langkah hanya turun atau ke kanan; periksa bahwa banyak sudut + 1 = m + n &minus; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1 Pupuk (3&times;5 dengan dummy), hasil NW adalah: (1,1)=25, (1,2)=5, (2,2)=25, (2,3)=20, (2,4)=5, (3,4)=20, (3,5)=20. Biaya = 25(12)+5(10)+25(9)+20(13)+5(16)+20(12)+20(0) = 1.155 ribu. Banyak sel = 7 = 3+5&minus;1.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membandingkan mutu biaya secara menyeluruh antar-metode (dibahas di Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh Model B1 di Bab 3 dengan latihan NW skala 3&times;5 di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi NW salah hanya karena biayanya mahal; NW memang sah sebagai titik awal tetapi belum optimal.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelebihan dan keterbatasan metode Pojok Barat Laut untuk perencanaan distribusi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan kapan Pojok Barat Laut cocok digunakan dan kapan sebaiknya beralih ke metode berbasis biaya (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan: sangat sederhana, pasti layak, bebas keputusan subjektif, mudah diprogram.</li>
    <li>Kelemahan: mengabaikan biaya c<sub>ij</sub> sehingga sering butuh banyak iterasi perbaikan.</li>
    <li>Pada Model A, NW menghasilkan biaya 1.740 ribu (350 ribu atau 20,1% lebih mahal dari optimal 1.390 ribu).</li>
    <li>Cocok sebagai bahan ajar pengantar atau uji pembanding awal, bukan rencana kirim final.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gap awal NW = (Z<sub>NW</sub> &minus; Z*) / Z<sub>NW</sub> &times; 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selalu Z<sub>NW</sub> terhadap hasil metode berbasis biaya (Bab 5 dan 6) atau solusi optimal (Bab 8 dan 9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C Semen (400 ton), NW menghasilkan 6.510 ribu sedangkan optimalnya 5.850 ribu (kelebihan bayar 660 ribu atau 10,1%). Pada Model D Air Mineral, NW = 19.050 ribu vs optimal 17.250 ribu (selisih 1.800 ribu atau 9,4%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan waktu komputasi komputer skala besar; fokus pada intuisi operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Memotivasi pembaca untuk mempelajari metode Biaya Terkecil di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan jadwal kirim hasil Pojok Barat Laut langsung ke bagian logistik tanpa diuji optimalitasnya.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penanganan degenerasi NW</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dan menangani kasus saat sisa baris dan sisa kolom habis tepat bersamaan di tengah pengisian Pojok Barat Laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menandai satu sel nol basis (&epsilon;) secara sah ketika terjadi degenerasi pada metode Pojok Barat Laut (Vanderbei, 2001, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Degenerasi terjadi bila sisa baris i sama persis dengan sisa kolom j sebelum sel terakhir.</li>
    <li>Jika keduanya dicoret sekaligus, jumlah sel basis akan kurang dari m + n &minus; 1.</li>
    <li>Solusi: isi sel tetangga (i, j+1) atau (i+1, j) dengan nilai 0 yang ditandai sebagai sel basis.</li>
    <li>Lanjutkan pengisian sampai sudut kanan bawah (m, n).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sel nol basis dilambangkan 0* (atau &epsilon;) dan diperlakukan sebagai tautan aktif dalam hitungan MODI dan Batu Loncatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat r<sub>i</sub> = k<sub>j</sub> (bukan sel (m, n)): geser ke kanan atau turun, tulis 0* sebagai sel basis, coret hanya satu dari baris/kolom yang habis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan tabel 2&times;2 dengan a = (40, 60) dan b = (40, 60). Sel (1,1) diisi 40, lalu baris 1 dan kolom 1 habis bersamaan. Tandai sel (1,2) = 0* (basis), lalu isi sel (2,2) = 60. Total sel basis = 3 = 2 + 2 &minus; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan degenerasi pada iterasi perbaikan MODI diperlihatkan lebih lanjut di Bab 7 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari kemacetan perhitungan saat siswa menemui angka pasokan dan permintaan yang sama bulat.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat diagonal dari (1,1) ke (2,2) tanpa memberi tanda 0* sehingga persamaan MODI tidak dapat dipecahkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Solusi awal biaya terkecil</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan metode Biaya Terkecil (Least Cost Method) yang memilih rute termurah secara rakus (greedy) untuk menghasilkan biaya awal yang jauh lebih rendah daripada Pojok Barat Laut.</p>

  <details>
  <summary><h3>A. Langkah pemilihan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan pengisian sel berdasarkan tarif satuan terkecil yang masih tersedia di tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjalankan prosedur Biaya Terkecil termasuk aturan pemecahan seri tarif secara konsisten (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari sel aktif dengan biaya satuan c<sub>ij</sub> paling kecil.</li>
    <li>Alokasikan sebesar mungkin: x<sub>ij</sub> = min(sisa a<sub>i</sub>, sisa b<sub>j</sub>).</li>
    <li>Coret baris atau kolom yang sisanya mencapai 0 (jika bersamaan, coret satu saja dan tandai 0*).</li>
    <li>Jika terjadi seri tarif terkecil, pilih sel yang mampu menampung alokasi terbanyak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan tiap langkah: (i*, j*) = argmin<sub>(i,j)&isin;aktif</sub> c<sub>ij</sub> dengan pemecah seri maks min(r<sub>i</sub>, k<sub>j</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi 4 langkah: cari termurah &rarr; isi sebanyak mungkin &rarr; perbarui sisa &rarr; coret baris/kolom habis, hingga seluruh pasokan dan permintaan nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A Beras, tarif termurah adalah c<sub>12</sub> = 6 (P1&rarr;T2). Setelah mengisi 40 ton, baris P1 habis dicoret. Seri berikutnya adalah c<sub>21</sub> = 9 dan c<sub>32</sub> = 9; karena T1 butuh 50 ton dan T2 butuh sisa 20 ton, pilih c<sub>21</sub> terlebih dulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Heuristik rakus tidak menjamin optimal global karena pengisian murah di awal bisa memaksa rute sangat mahal di sisa akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4 dan menjadi pembanding langsung bagi metode Vogel di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memilih sel dari baris yang sudah habis dicoret karena lupa menandai baris tersebut dengan garis silang.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan Model A Beras 3&times;3 menggunakan metode Biaya Terkecil dari langkah pertama hingga selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung seluruh alokasi dan biaya total Biaya Terkecil untuk Model A (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: c<sub>12</sub>=6 &rarr; P1&rarr;T2 = min(40,60) = 40 (P1 habis, sisa T2=20).</li>
    <li>Langkah 2: seri c<sub>21</sub>=9 (kapasitas 50) dan c<sub>32</sub>=9 (kapasitas 20) &rarr; pilih P2&rarr;T1 = 50 (T1 habis, sisa P2=10).</li>
    <li>Langkah 3: P3&rarr;T2 = min(50,20) = 20 (T2 habis, sisa P3=30).</li>
    <li>Langkah 4: tersisa kolom T3 &rarr; P2&rarr;T3 = 10, P3&rarr;T3 = 30.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi awal Biaya Terkecil Model A: x<sub>12</sub>=40, x<sub>21</sub>=50, x<sub>32</sub>=20, x<sub>23</sub>=10, x<sub>33</sub>=30.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total biaya Z<sub>LC</sub> = 40(6) + 50(9) + 20(9) + 10(13) + 30(16).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil tepat: 240 + 450 + 180 + 130 + 480 = 1.480 ribu rupiah. Biaya ini sudah 260 ribu lebih hemat dibanding Pojok Barat Laut (1.740 ribu), hanya terpaut 90 ribu dari optimal (1.390 ribu).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbaikan selisih 90 ribu menuju 1.390 dilakukan di Bab 7 sampai Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa melihat biaya c<sub>ij</sub> sejak awal langsung memangkas iterasi perbaikan secara drastis.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengambil aturan seri dengan mengisi P3&rarr;T2 lebih dahulu tanpa konsisten mencatat sisa, walau dalam kasus tertentu keduanya tetap sah bila dicatat rapi.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit hasil Biaya Terkecil untuk Model A dan Model C Semen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memastikan keseimbangan baris, kolom, jumlah basis, dan biaya pada hasil Biaya Terkecil (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek Model A: baris (40, 50+10=60, 20+30=50), kolom (50, 40+20=60, 10+30=40).</li>
    <li>Cek basis Model A: 5 sel terisi = 3 + 3 &minus; 1.</li>
    <li>Cek Model C Semen (LC): P2&rarr;K2=110 (12), P1&rarr;K4=70 (14), P3&rarr;K3=100 (15), P2&rarr;K1=70 (16), P1&rarr;K1=20 (18), P1&rarr;K3=30 (22).</li>
    <li>Total biaya Model C (LC) = 1.320+980+1.500+1.120+360+660 = 5.940 ribu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat kelayakan tetap sama: seluruh x<sub>ij</sub> &ge; 0, jumlah baris = a<sub>i</sub>, jumlah kolom = b<sub>j</sub>, dan basis = m + n &minus; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan kembali total muatan setiap langkah dengan total kapasitas S sebelum menghitung perkalian biaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C Semen, Biaya Terkecil (5.940 ribu) hanya berjarak 90 ribu (1,5%) dari optimal (5.850 ribu), jauh melampaui Pojok Barat Laut (6.510 ribu).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membandingkan cara kerja Biaya Terkecil dengan penalti Vogel (Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Memberi bahan uji siap pakai untuk perbaikan satu langkah di Bab 8 dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi apakah 6 sel yang terisi di Model C membentuk siklus tertutup atau tidak.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kekuatan dan titik lemah metode Biaya Terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menilai mengapa metode Biaya Terkecil kadang tetap menyisakan rute mahal di akhir pengisian (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jauh lebih baik dari Pojok Barat Laut karena langsung memanfaatkan informasi c<sub>ij</sub>.</li>
    <li>Masih bersifat rabun jauh (myopic): memaksakan rute murah di awal bisa memaksa sisa muatan ke rute termahal seperti P3&rarr;T3 (16) di Model A.</li>
    <li>Sangat cepat dikerjakan manual untuk tabel 3&times;3 sampai 4&times;4.</li>
    <li>Pada Model D Air Mineral, LC menghasilkan 17.600 ribu (hanya 350 ribu di atas optimal 17.250 ribu).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan LC dibanding NW = Z<sub>NW</sub> &minus; Z<sub>LC</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis perbandingan dalam dua bentuk: selisih rupiah dan persentase agar adil lintas skala kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan penghematan LC terhadap NW: Model A turun 260 ribu (14,9%); Model C turun 570 ribu (8,8%); Model D turun 1.450 ribu (7,6%).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi komprehensif tiga metode disatukan dalam satu tabel perbandingan di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mendorong kebutuhan akan metode berwawasan ke depan (selisih dua biaya terkecil) di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil Biaya Terkecil sudah pasti optimal tanpa melakukan uji Batu Loncatan atau MODI.</p>
  </details>

  <details>
  <summary><h3>E. Dampak biaya kolom semu pada Biaya Terkecil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kehati-hatian saat metode Biaya Terkecil berhadapan dengan sel berbiaya 0 pada baris atau kolom semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mencegah distorsi alokasi saat menggunakan metode Biaya Terkecil pada tabel tak seimbang (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sel semu berbiaya 0 otomatis terpilih paling pertama jika kita murni mengikuti aturan tarif terkecil.</li>
    <li>Akibatnya, pabrik yang berdekatan bisa kehilangan alokasi ke pelanggan nyata yang sebenarnya murah.</li>
    <li>Praktik aman: alokasikan sel nyata dulu jika ingin intuisi fisik, atau selalu akhiri dengan uji optimalitas MODI.</li>
    <li>Bila dummy dipilih di awal, solusi tetap layak dan dapat diperbaiki sepenuhnya oleh MODI.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel tak seimbang, c<sub>i,d</sub> = 0 adalah biaya terkecil secara matematis, sehingga sering menghabiskan dummy lebih dulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika memakai LC pada tabel dummy: (1) pastikan sisa dummy diperlakukan sebagai kolom biasa; (2) wajib jalankan uji optimalitas agar sisa stok jatuh di pabrik berbiaya kirim paling mahal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1 Pupuk, kolom semu G5 berbiaya 0 akan menyerap 20 ton dari pabrik berkapasitas terbesar/terpilih lebih dulu. Apa pun pilihan dummy awalnya, MODI akan memindahkannya ke P2 (P2&rarr;G5 = 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan penuh metode Vogel pada tabel dummy diperagakan di Bab 6 dan Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali aturan dummy Bab 3 dengan kelemahan heuristik rakus Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan kolom semu dari persaingan biaya secara sembarangan lalu memasukkannya belakangan tanpa mengecek kelayakan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Solusi awal Vogel</h2></summary>

<p><strong>Catatan:</strong> Mempelajari Metode Aproksimasi Vogel (Vogel's Approximation Method / VAM) yang menggunakan konsep biaya kesempatan (penalti) dari dua tarif terkecil pada tiap baris dan kolom.</p>

  <details>
  <summary><h3>A. Selisih dua biaya terkecil</h3></summary>
  <p><strong>Catatan:</strong> Memahami makna ekonomi penalti baris dan penalti kolom sebagai kerugian akibat tidak memakai rute termurah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung penalti baris dan penalti kolom serta menjelaskan artinya bagi keputusan alokasi (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penalti = (biaya terkecil kedua) &minus; (biaya terkecil pertama) pada tiap baris/kolom aktif.</li>
    <li>Penalti besar menandakan risiko lonjakan biaya tinggi jika rute termurah terlewat.</li>
    <li>Pilih baris atau kolom dengan penalti terbesar untuk dilayani paling dulu.</li>
    <li>Pada baris/kolom terpilih, isi sel dengan tarif satuan paling kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk baris i aktif: p<sub>i</sub><sup>R</sup> = c<sub>i,(2)</sub> &minus; c<sub>i,(1)</sub>. Untuk kolom j aktif: p<sub>j</sub><sup>K</sup> = c<sub>(2),j</sub> &minus; c<sub>(1),j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung seluruh p<sub>i</sub><sup>R</sup> dan p<sub>j</sub><sup>K</sup> &rarr; cari nilai maksimum &rarr; isi sel termurah pada baris/kolom itu &rarr; coret yang habis &rarr; hitung ulang penalti baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada putaran pertama Model A Beras: baris P1=(8,6,10) &rarr; penalti 8&minus;6 = 2; P2=(9,12,13) &rarr; penalti 12&minus;9 = 3; P3=(14,9,16) &rarr; penalti 14&minus;9 = 5. Kolom T1=(8,9,14) &rarr; 1; T2=(6,9,9) &rarr; 3; T3=(10,13,16) &rarr; 3. Penalti tertinggi adalah baris P3 (5)!</p>
  <h4>Batas Cakupan</h4>
  <p>Jika tersisa satu baris atau satu kolom aktif saja, selisih tidak perlu dihitung; isi langsung sesuai sisa kebutuhan.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan puncak teknik solusi awal sebelum masuk ke uji optimalitas Bab 7 dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan biaya terbesar dengan biaya terkecil (rentang), bukan dua biaya terkecil.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan Model A Distribusi Beras 3&times;3 secara penuh dengan metode Vogel hingga mencapai solusi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengeksekusi setiap putaran perhitungan penalti Vogel untuk Model A tanpa kesalahan coret (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran 1: penalti terbesar P3 = 5 &rarr; sel termurah c<sub>32</sub>=9 &rarr; P3&rarr;T2 = min(50, 60) = 50 (P3 habis, sisa T2=10).</li>
    <li>Putaran 2 (P1, P2 aktif): penalti P1=8&minus;6=2, P2=12&minus;9=3; kolom T1=1, T2=12&minus;6=6, T3=3. Penalti terbesar T2 = 6 &rarr; P1&rarr;T2 = min(40, 10) = 10 (T2 habis, sisa P1=30).</li>
    <li>Putaran 3 (T1, T3 aktif): penalti P1=2, P2=4; kolom T1=1, T3=3. Penalti terbesar P2 = 4 &rarr; P2&rarr;T1 = min(60, 50) = 50 (T1 habis, sisa P2=10).</li>
    <li>Putaran 4 (sisa kolom T3): P1&rarr;T3 = 30 dan P2&rarr;T3 = 10.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi VAM Model A: x<sub>12</sub>=10, x<sub>13</sub>=30, x<sub>21</sub>=50, x<sub>23</sub>=10, x<sub>32</sub>=50.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total biaya Z<sub>VAM</sub> = 10(6) + 30(10) + 50(9) + 10(13) + 50(9).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil tepat: 60 + 300 + 450 + 130 + 450 = 1.390 ribu rupiah. Pada Model A, metode Vogel langsung mencapai solusi optimal global tanpa satu pun iterasi perbaikan!</p>
  <h4>Batas Cakupan</h4>
  <p>Walau sering langsung optimal, hasil Vogel tetap wajib diuji dengan Batu Loncatan atau MODI pada Bab 7 dan 8.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa VAM jauh mengungguli NW (1.740) dan LC (1.480) di masalah yang sama.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui penalti kolom T2 setelah baris P3 dicoret (memakai biaya 9 milik P3 padahal baris P3 sudah habis).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil VAM pada Model C Semen dan Model D Air Mineral sekaligus mendeteksi kasus belum optimal (Model B1 Pupuk).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memastikan hasil VAM layak dan menyadari bahwa VAM tidak selalu langsung optimal (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model C Semen (VAM): P1&rarr;K4=70, P2&rarr;K2=110, P3&rarr;K3=100, P2&rarr;K3=30, P2&rarr;K1=40, P1&rarr;K1=50. Biaya = 5.850 ribu (langsung optimal!).</li>
    <li>Model D Air Mineral (VAM): A2&rarr;D1=200, A3&rarr;D4=250, A2&rarr;D3=200, A1&rarr;D2=250, A3&rarr;D3=50, A1&rarr;D3=50. Biaya = 17.250 ribu (langsung optimal!).</li>
    <li>Model B1 Pupuk (VAM dengan dummy): 1.095 ribu, ternyata masih bisa turun menjadi 1.025 ribu (selisih 70 ribu!).</li>
    <li>Kesimpulan kritis: VAM adalah heuristik sangat baik, bukan jaminan optimal mutlak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti empiris: pada Model B1, Z<sub>VAM</sub> = 1.095 &gt; Z* = 1.025.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jalankan uji optimalitas (Bab 7/8) seusai VAM untuk membuktikan apakah &Delta;<sub>ij</sub> &ge; 0 untuk seluruh sel kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1 Pupuk, penalti awal dummy G5 menarik alokasi P1&rarr;G5=20, sehingga mengunci biaya awal di 1.095 ribu. Uji MODI kemudian menggeser 20 ton sisa tersebut ke P2&rarr;G5 dan menurunkan biaya ke 1.025 ribu.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian iterasi perbaikan Model B1 diperagakan di Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah kaprah umum mahasiswa yang mengira VAM selalu sama dengan solusi optimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan hasil VAM Model B1 langsung sebagai jawaban akhir tanpa uji MODI.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Memposisikan metode Vogel di antara kecepatan Pojok Barat Laut dan ketepatan uji optimalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memutuskan kapan usaha tambahan menghitung penalti Vogel sebanding dengan penghematan iterasi (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampir selalu menghasilkan biaya awal sangat dekat (atau tepat sama) dengan optimum.</li>
    <li>Waktu pengerjaan per putaran lebih panjang daripada NW dan LC karena menghitung ulang penalti.</li>
    <li>Sangat ideal ketika perbaikan MODI manual mahal atau rawan galat pada tabel besar.</li>
    <li>Pemecahan seri penalti: pilih baris/kolom dengan sel termurah paling kecil, atau kapasitas terbesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Trade-off solusi awal: kompleksitas hitung awal vs. banyaknya iterasi perbaikan MODI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan VAM untuk soal ujian manual atau perencanaan taktis yang membutuhkan rencana cepat hampir optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di tiga dari empat kasus utama buku ini (Model A Beras, Model C Semen, Model D Air Mineral), VAM langsung mencapai biaya optimal global (0 iterasi perbaikan).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan angka berdampingan NW vs LC vs VAM dirangkum di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memasuki tahap kedua buku: uji optimalitas di Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan aturan seri biaya saat dua baris memiliki nilai penalti identik tanpa mencatat pilihan yang diambil.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan tabel penalti per putaran agar mudah diperiksa ulang oleh pengoreksi atau rekan tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menata kolom penalti p<sub>1</sub>, p<sub>2</sub>, p<sub>3</sub> di pinggir tabel secara rapi dan dapat diaudit (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan kolom tambahan di sebelah kanan pasokan dan baris tambahan di bawah permintaan.</li>
    <li>Berilah nomor putaran (P1, P2, ...) dan coret penalti lama saat baris/kolom habis.</li>
    <li>Tulis tanda panah atau lingkaran pada penalti maksimum yang terpilih di tiap putaran.</li>
    <li>Tulis urutan alokasi lengkap di bawah tabel sebelum menjumlahkan biaya Z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jejak audit VAM: (Putaran, Penalti Maks, Sel Terpilih, Muatan x<sub>ij</sub>, Baris/Kolom Habis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan 5 kolom kecil catatan log agar satu salah hitung di Putaran 2 langsung mudah dilacak tanpa mengulang dari nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Log ringkas Model A: P1 [R3=5 &rarr; (3,2)=50, hapus R3] &rarr; P2 [C2=6 &rarr; (1,2)=10, hapus C2] &rarr; P3 [R2=4 &rarr; (2,1)=50, hapus C1] &rarr; Sisa [(1,3)=30, (2,3)=10].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan format pencatatan ringkas tanpa aplikasi perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah latihan VAM berjenjang pada Bab 13 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus angka penalti putaran sebelumnya di kertas sehingga ketika terjadi kesalahan jumlah, langkah tidak dapat ditelusuri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Uji optimalitas dengan batu loncatan</h2></summary>

<p><strong>Catatan:</strong> Menguji apakah rencana kirim awal sudah termurah menggunakan lintasan tertutup (stepping-stone) yang menelusuri sel kosong melalui sel-sel basis secara ortogonal.</p>

  <details>
  <summary><h3>A. Menyusun lintasan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memahami empat aturan geometri lintasan tertutup (loop) pada kisi transportasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menggambar lintasan tertutup yang sah untuk setiap sel kosong pada tabel non-degenerat (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan selalu dimulai dan berakhir di sel kosong yang diuji (diberi tanda +).</li>
    <li>Semua titik sudut belokan lainnya wajib berupa sel basis yang terisi.</li>
    <li>Pergerakan hanya boleh mendatar atau tegak lurus (tidak boleh diagonal), selalu bergantian arah.</li>
    <li>Tanda + dan &minus; dipasang bergantian sepanjang sudut lintasan; setiap sel baris/kolom yang dilalui memiliki satu + dan satu &minus;.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap sel non-basis (i, j) pada basis berukuran m + n &minus; 1, terdapat tepat satu lintasan tertutup unik L(i, j).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pembentukan: berangkat dari (i, j) &rarr; belok 90&deg; hanya pada sel basis &rarr; boleh melompati sel kosong maupun sel basis lain &rarr; kembali ke (i, j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada solusi Biaya Terkecil Model A (basis: (1,2), (2,1), (2,3), (3,2), (3,3)), lintasan untuk sel kosong (1,3) adalah persegi sederhana: +(1,3) &rarr; &minus;(1,2) &rarr; +(3,2) &rarr; &minus;(3,3). Perhatikan sel (2,3) dilewati begitu saja tanpa menjadi belokan.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk banyak sel kosong pada tabel besar, metode MODI (Bab 8) jauh lebih efisien karena tidak perlu menggambar lintasan untuk tiap sel kosong.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisik untuk memahami indeks perbaikan sebelum rumus aljabar MODI diperkenalkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membelok di sel kosong atau bergerak diagonal sehingga syarat keseimbangan baris dan kolom langsung rusak.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menghitung indeks perbaikan seluruh sel kosong pada solusi awal Biaya Terkecil Model A (Z = 1.480).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung indeks biaya perubahan &Delta;<sub>ij</sub> dari lintasan tertutup dan memilih sel masuk terbaik (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sel (1,1): +(1,1)&minus;(1,2)+(3,2)&minus;(3,3)+(2,3)&minus;(2,1) &rarr; 8 &minus; 6 + 9 &minus; 16 + 13 &minus; 9 = &minus;1.</li>
    <li>Sel (1,3): +(1,3)&minus;(1,2)+(3,2)&minus;(3,3) &rarr; 10 &minus; 6 + 9 &minus; 16 = &minus;3.</li>
    <li>Sel (2,2): +(2,2)&minus;(2,3)+(3,3)&minus;(3,2) &rarr; 12 &minus; 13 + 16 &minus; 9 = +6.</li>
    <li>Sel (3,1): +(3,1)&minus;(3,3)+(2,3)&minus;(2,1) &rarr; 14 &minus; 16 + 13 &minus; 9 = +2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks perbaikan (biaya marginal per 1 satuan yang dipindahkan ke sel kosong): &Delta;<sub>ij</sub> = &Sigma;<sub>(+)</sub> c<sub>rc</sub> &minus; &Sigma;<sub>(&minus;)</sub> c<sub>rc</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika seluruh &Delta;<sub>ij</sub> &ge; 0, tabel sudah optimal. Jika ada &Delta;<sub>ij</sub> &lt; 0, pilih sel dengan nilai paling negatif untuk dimasuki alokasi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A (LC), nilai paling negatif adalah sel (1,3) dengan &Delta;<sub>13</sub> = &minus;3 ribu/ton. Artinya setiap 1 ton yang dialihkan ke rute P1&rarr;T3 akan menghemat Rp3.000!</p>
  <h4>Batas Cakupan</h4>
  <p>Pemindahan muatan &theta; = 30 ton di sepanjang lintasan tersebut (menghasilkan 1.480 &minus; 90 = 1.390) dikerjakan penuh di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi mengapa biaya 1.480 pada Bab 5 masih belum optimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menaruh tanda tambah dan kurang di sudut belokan sehingga indeks &minus;3 terbaca +3 dan pencarian berhenti terlalu dini.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi uji batu loncatan pada lintasan 6 sudut (solusi NW Model A, Z = 1.740).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menelusuri lintasan lebih panjang (6 sudut) dan memastikan tidak ada baris/kolom yang kehilangan keseimbangan (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis NW Model A: (1,1)=40, (2,1)=10, (2,2)=50, (3,2)=10, (3,3)=40.</li>
    <li>Sel (1,3) memiliki lintasan 6 sudut: +(1,3) &minus; (1,1) + (2,1) &minus; (2,2) + (3,2) &minus; (3,3).</li>
    <li>Hitung indeks: &Delta;<sub>13</sub> = 10 &minus; 8 + 9 &minus; 12 + 9 &minus; 16 = &minus;8.</li>
    <li>Batas muatan geser (&theta;) adalah minimum dari sel bertanda negatif: min(40, 50, 40) = 40 ton.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dampak biaya satu langkah: Z<sub>baru</sub> = Z<sub>lama</sub> + &theta; &middot; &Delta;<sub>ij</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keseimbangan tanda: di tiap baris yang terpakai harus ada satu (+) dan satu (&minus;); di tiap kolom yang terpakai harus ada satu (+) dan satu (&minus;).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggeser &theta; = 40 ton pada lintasan sel (1,3) di Model A (NW) menurunkan biaya sebesar 40 &times; (&minus;8) = &minus;320 ribu, dari 1.740 menjadi 1.420 ribu rupiah!</p>
  <h4>Batas Cakupan</h4>
  <p>Pengurangan biaya lanjutan dari 1.420 ke 1.390 dibahas di Bab 8 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kecocokan angka persis antara Batu Loncatan (Bab 7) dan MODI (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai minimum dari seluruh sudut lintasan (termasuk sel bertanda +) alih-alih hanya dari sudut bertanda &minus;.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menilai kepraktisan metode Batu Loncatan dibanding keterbatasannya pada kisi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan alasan Batu Loncatan kuat untuk intuisi tetapi lambat untuk tabel berukuran besar (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan: sangat visual dan mudah dipahami makna fisiknya (geser 1 ton berputar).</li>
    <li>Kelemahan: pada tabel m&times;n terdapat (m&minus;1)(n&minus;1) sel kosong yang masing-masing menuntut pencarian lintasan sendiri.</li>
    <li>Pada tabel 3&times;4 ada 6 sel kosong; pada tabel 5&times;6 ada 20 sel kosong.</li>
    <li>MODI menyelesaikan uji semua sel kosong sekaligus cukup dengan satu sistem persamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak sel non-basis pada tabel non-degenerat = mn &minus; (m + n &minus; 1) = (m &minus; 1)(n &minus; 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Batu Loncatan terutama untuk (a) membuktikan indeks satu sel tertentu, atau (b) menjalankan perbaikan muatan setelah MODI menunjuk sel masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C Semen (3&times;4), terdapat (3&minus;1)(4&minus;1) = 6 sel kosong. Menggunakan Batu Loncatan berarti mencari 6 lintasan setiap iterasi, sedangkan MODI cukup mencari 3 nilai u dan 4 nilai v.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi struktur data pohon di perangkat lunak optimasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke Bab 8 (Metode MODI).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari lintasan tertutup di semua 6 sel kosong secara manual setiap iterasi saat sebenarnya sudah bisa disaring cepat dengan MODI.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mendeteksi lintasan ilegal</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan mengenali lintasan yang tidak sah (segitiga, belokan kosong, atau baris bertumpuk tiga sudut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengidentifikasi dan memperbaiki empat jenis kesalahan geometri lintasan tertutup (Vanderbei, 2001, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segitiga (3 sudut) selalu mustahil karena lintasan ortogonal tertutup wajib berjumlah sudut genap (&ge; 4).</li>
    <li>Tiga sudut pada satu baris merusak keseimbangan tanda +/&minus;.</li>
    <li>Menggunakan sel kosong sebagai sudut belokan memunculkan alokasi negatif.</li>
    <li>Melompati sel lain diperbolehkan selama sel tersebut tidak dijadikan tempat berbelok.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang lintasan tertutup sah selalu bilangan genap: 4, 6, 8, ..., hingga maksimum 2 &middot; min(m, n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat lintasan: hitung banyak sudut (harus genap), cek setiap baris/kolom muncul 0 atau tepat 2 kali, cek hanya sudut awal yang kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A (LC), salah satu lintasan palsu yang sering muncul adalah (1,3)&rarr;(1,2)&rarr;(2,2)&rarr;(2,3). Salah karena (2,2) adalah sel kosong!</p>
  <h4>Batas Cakupan</h4>
  <p>Memperdalam kesiapan menghadapi soal jebakan di Bab 11B.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca sebelum mengerjakan perbaikan alokasi di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat belokan di (2,2) saat kosong karena mengira semua sel yang berpotongan harus diberi tanda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Uji optimalitas dengan metode MODI</h2></summary>

<p><strong>Catatan:</strong> Mempelajari Metode Distribusi Termodifikasi (Modified Distribution / u-v Method) untuk menghitung indeks perbaikan seluruh sel kosong secara aljabar dalam satu putaran cepat.</p>

  <details>
  <summary><h3>A. Nilai baris dan kolom</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan sistem persamaan dual sederhana u<sub>i</sub> + v<sub>j</sub> = c<sub>ij</sub> pada seluruh sel basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menentukan nilai pengganda baris u<sub>i</sub> dan kolom v<sub>j</sub> secara unik dengan menetapkan u<sub>1</sub> = 0 (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap sel basis (i, j) menyumbang satu persamaan linear u<sub>i</sub> + v<sub>j</sub> = c<sub>ij</sub>.</li>
    <li>Total terdapat m + n &minus; 1 persamaan untuk m + n peubah (u<sub>1</sub>..u<sub>m</sub>, v<sub>1</sub>..v<sub>n</sub>).</li>
    <li>Tetapkan satu peubah bebas = 0 (umumnya u<sub>1</sub> = 0, atau baris dengan sel basis terbanyak).</li>
    <li>Selesaikan seluruh sisa u<sub>i</sub> dan v<sub>j</sub> secara substitusi berantai tanpa matriks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem MODI: u<sub>i</sub> + v<sub>j</sub> = c<sub>ij</sub> untuk semua (i, j) &isin; Basis, dengan u<sub>1</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis u<sub>1</sub> = 0; (2) temukan v<sub>j</sub> dari sel basis di baris 1; (3) gunakan v<sub>j</sub> tersebut untuk mencari u<sub>i</sub> baris lain; (4) ulangi hingga semua terisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A (LC, basis: (1,2), (2,1), (2,3), (3,2), (3,3)): tetapkan u<sub>1</sub> = 0 &rarr; dari (1,2): v<sub>2</sub> = 6; dari (3,2): u<sub>3</sub> = 9&minus;6 = 3; dari (3,3): v<sub>3</sub> = 16&minus;3 = 13; dari (2,3): u<sub>2</sub> = 13&minus;13 = 0; dari (2,1): v<sub>1</sub> = 9&minus;0 = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Secara teori, u<sub>i</sub> dan v<sub>j</sub> adalah peubah dual dari masalah transportasi (kaitan langsung dengan Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan angka indeks perbaikan yang 100% sama dengan metode Batu Loncatan di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi u<sub>i</sub> + v<sub>j</sub> = c<sub>ij</sub> pada sel kosong, padahal rumus itu hanya berlaku pada sel basis.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menguji optimalitas Model A (LC) dan Model A (VAM) secara lengkap menggunakan u<sub>i</sub>, v<sub>j</sub>, dan &Delta;<sub>ij</sub>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung seluruh indeks &Delta;<sub>ij</sub> = c<sub>ij</sub> &minus; (u<sub>i</sub> + v<sub>j</sub>) untuk memutuskan optimal atau belum (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Model A (LC, u=[0,0,3], v=[9,6,13]): &Delta;<sub>11</sub> = 8&minus;(0+9) = &minus;1; &Delta;<sub>13</sub> = 10&minus;(0+13) = &minus;3; &Delta;<sub>22</sub> = 12&minus;(0+6) = +6; &Delta;<sub>31</sub> = 14&minus;(3+9) = +2.</li>
    <li>Perhatikan: seluruh nilai (&minus;1, &minus;3, +6, +2) persis sama dengan hasil Batu Loncatan Bab 7B!</li>
    <li>Uji Model A (VAM, basis: (1,2),(1,3),(2,1),(2,3),(3,2)): tetapkan u<sub>1</sub>=0 &rarr; v<sub>2</sub>=6, v<sub>3</sub>=10, u<sub>2</sub>=3, v<sub>1</sub>=6, u<sub>3</sub>=3.</li>
    <li>Hitung &Delta; VAM: &Delta;<sub>11</sub>=8&minus;6=+2, &Delta;<sub>22</sub>=12&minus;9=+3, &Delta;<sub>31</sub>=14&minus;9=+5, &Delta;<sub>33</sub>=16&minus;13=+3 (semua &gt; 0 &rarr; OPTIMAL UNIK!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus indeks perbaikan MODI: &Delta;<sub>ij</sub> = c<sub>ij</sub> &minus; u<sub>i</sub> &minus; v<sub>j</sub> untuk setiap sel non-basis (i, j).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah seluruh u dan v selesai, hitung c<sub>ij</sub> &minus; (u<sub>i</sub> + v<sub>j</sub>) hanya pada sel kosong; lingkari nilai negatif terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A (VAM), biaya 1.390 ribu resmi terbukti optimal unik karena keempat sel kosong memiliki &Delta;<sub>ij</sub> positif (+2, +3, +5, +3).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika terdapat satu sel kosong dengan &Delta;<sub>ij</sub> = 0 saat semua lain &ge; 0, maka ada solusi optimal alternatif (seperti Model D Air Mineral).</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat pengecekan hasil Vogel di Bab 6 dan menjadi mesin utama perbaikan di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik mengurangkan (u<sub>i</sub> + v<sub>j</sub>) &minus; c<sub>ij</sub> sehingga sel yang sebenarnya menghemat malah tampak positif.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keakuratan nilai u<sub>i</sub> dan v<sub>j</sub> serta menguji kasus solusi optimal alternatif pada Model D Air Mineral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membaca makna &Delta;<sub>ij</sub> = 0 dan memverifikasi ulang u<sub>i</sub> + v<sub>j</sub> = c<sub>ij</sub> di seluruh sel basis (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu cek balik u<sub>i</sub> + v<sub>j</sub> = c<sub>ij</sub> pada seluruh m + n &minus; 1 sel basis.</li>
    <li>Pada Model D (VAM, biaya 17.250), diperoleh u = [0, &minus;6, &minus;4] dan v = [25, 18, 22, 19].</li>
    <li>Sel kosong (1,1) memiliki &Delta;<sub>11</sub> = 25 &minus; (0 + 25) = 0; seluruh sel kosong lain positif (+11, +12, +7, +7, +6).</li>
    <li>Artinya Model D memiliki minimal dua jadwal kirim berbeda dengan total biaya sama-sama Rp17.250.000.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat optimalitas global: &Delta;<sub>ij</sub> &ge; 0 untuk semua (i, j) non-basis. Solusi optimal alternatif muncul bila &Delta;<sub>ij</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila menemukan &Delta;<sub>ij</sub> = 0 pada tabel optimal, manajer bebas memilih rute berdasarkan pertimbangan non-biaya (keamanan jalan, kecepatan, keandalan truk).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model D Air Mineral, jadwal alternatif dari NW/LC (A1&rarr;D1=50, A1&rarr;D2=250, A2&rarr;D1=150, A2&rarr;D3=250, A3&rarr;D3=50, A3&rarr;D4=250) dan jadwal dari VAM (A1&rarr;D2=250, A1&rarr;D3=50, A2&rarr;D1=200, A2&rarr;D3=200, A3&rarr;D3=50, A3&rarr;D4=250) sama-sama berbiaya tepat 17.250 ribu.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengapa dua jadwal berbeda bisa memiliki biaya identik? Karena sel (1,1) bernilai nol marginal dan dapat dimasuki dengan pergeseran &theta; = 50 palet.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara konkret teori alternatif optimal di Buku 16 dan Buku 18 ke dunia logistik.</p>
  <h4>Kesalahan umum</h4>
  <p>Panik mengira hitungan salah hanya karena hasil tabel teman berbeda padahal keduanya optimal dengan total biaya sama.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi kerja MODI dengan Batu Loncatan sebagai standar uji optimalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merangkum kapan hanya butuh MODI dan bagaimana MODI berkolaborasi dengan satu lintasan Batu Loncatan (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MODI menggantikan pencarian banyak lintasan dengan m + n &minus; 1 penjumlahan sederhana.</li>
    <li>Batu Loncatan tetap dipakai sekali saja per iterasi, khusus untuk sel masuk paling negatif.</li>
    <li>Gabungan MODI + 1 lintasan Batu Loncatan adalah alur kerja manual tercepat dan paling bebas galat.</li>
    <li>Seluruh hasil &Delta;<sub>ij</sub> MODI identik secara matematis dengan Batu Loncatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala kerja per iterasi: MODI butuh O(m + n) untuk mencari u, v dan O(mn) untuk mengecek &Delta;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pola baku: hitung u, v &rarr; hitung &Delta; &rarr; jika ada negatif, pilih paling negatif &rarr; gambar 1 lintasan tertutup &rarr; geser &theta;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C Semen (3&times;4), uji MODI untuk hasil VAM (u=[0,&minus;2,&minus;4], v=[18,14,19,14]) selesai kurang dari 1 menit dan langsung memastikan keenam sel kosong positif (+1, +3, +8, +7, +4, +9).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan penuh pemindahan muatan satu per satu dikupas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian uji optimalitas sebelum masuk ke mekanika perbaikan alokasi (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira MODI bisa mengganti seluruh langkah perbaikan alokasi tanpa menggambar satu lintasan pun untuk sel masuk.</p>
  </details>

  <details>
  <summary><h3>E. Menangani kebuntuan u-v saat degenerasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali gejala saat nilai u<sub>i</sub> dan v<sub>j</sub> terhenti di tengah jalan akibat kurangnya sel basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengatasi kebuntuan substitusi MODI dengan menambahkan satu sel nol basis 0* di posisi independen (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika komponen basis terputus menjadi dua kelompok, beberapa u<sub>i</sub> dan v<sub>j</sub> tidak dapat dihitung.</li>
    <li>Penyebab hampir selalu jumlah sel basis kurang dari m + n &minus; 1 (degenerasi).</li>
    <li>Tambahkan satu sel nol basis (0*) yang menghubungkan baris tak terhitung ke kolom terhitung.</li>
    <li>Pastikan sel 0* tidak membentuk lintasan tertutup dengan sel basis yang sudah ada.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis sah harus membentuk pohon merentang (spanning tree) pada graf bipartit baris-kolom (m + n simpul, m + n &minus; 1 sisi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat substitusi terhenti: tandai baris/kolom yang belum punya nilai &rarr; pilih satu sel kosong paling murah yang menghubungkan sisi sudah terhitung dan belum terhitung &rarr; tandai 0*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada Model A (NW) setelah iterasi 0 terjadi degenerasi (hanya 4 sel positif), maka tambahkan 0* pada satu sel penghubung (seperti pada Iterasi 1 Model A NW di Bab 9B) sehingga seluruh nilai u=[0,9,6] dan v=[0,3,10] langsung terhitung.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori pohon merentang bipartit dibahas formal pada cabang Matematika Diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat konsep 0* Bab 4E ke penyelesaian nyata di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan 0* di sel yang justru membentuk siklus dengan basis lama sehingga tetap macet dan melahirkan kontradiksi u<sub>i</sub>+v<sub>j</sub> &ne; c<sub>ij</sub>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Perbaikan alokasi</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan langkah memindahkan muatan (&theta;) sepanjang lintasan tertutup sel masuk, menangani sel keluar (termasuk kasus seri dan degenerasi), serta mengulangi uji hingga optimal.</p>

  <details>
  <summary><h3>A. Memindahkan muatan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besarnya muatan maksimum &theta; yang dapat dialihkan tanpa membuat ada alokasi menjadi negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung nilai &theta;, memperbarui seluruh sudut lintasan, dan menjaga keseimbangan basis (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi seluruh sel bertanda &minus; pada lintasan tertutup sel masuk.</li>
    <li>Tetapkan &theta; = nilai alokasi terkecil di antara sel-sel bertanda &minus; tersebut.</li>
    <li>Tambahkan &theta; pada semua sudut (+) dan kurangkan &theta; pada semua sudut (&minus;).</li>
    <li>Sel masuk resmi menjadi sel basis baru; satu sel bertanda &minus; yang turun menjadi 0 keluar dari basis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>&theta; = min<sub>(r,c)&isin;L<sup>&minus;</sup></sub> x<sub>rc</sub>; Z<sub>baru</sub> = Z<sub>lama</sub> + &theta; &middot; &Delta;<sub>masuk</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek pasca-geser: jumlah baris dan kolom tidak berubah, tidak ada sel negatif, dan jumlah sel basis tetap m + n &minus; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A (LC, Z=1.480), sel masuk (1,3) memiliki &Delta;<sub>13</sub> = &minus;3 dan lintasan +(1,3) &minus; (1,2)[40] + (3,2)[20] &minus; (3,3)[30]. Sudut negatif adalah (1,2)=40 dan (3,3)=30, jadi &theta; = min(40,30) = 30 ton. Penghematan: 30 &times; 3 = 90 ribu!</p>
  <h4>Batas Cakupan</h4>
  <p>Jika dua sel bertanda &minus; sama-sama bernilai &theta; (seri), keduanya menjadi nol; keluarkan hanya satu dari basis dan pertahankan satu lainnya sebagai 0*.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus algoritma transportasi penuh bersama Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan kedua sel nol sekaligus saat terjadi seri sehingga jumlah basis turun menjadi m + n &minus; 2.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perbaikan penuh Model A dari LC (1 iterasi) dan dari NW (3 iterasi termasuk langkah degenerat &theta; = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengeksekusi perbaikan multi-iterasi hingga seluruh &Delta;<sub>ij</sub> &ge; 0 (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari LC (1.480): geser &theta;=30 pada +(1,3)&minus;(1,2)+(3,2)&minus;(3,3) &rarr; (1,2)=10, (1,3)=30, (2,1)=50, (2,3)=10, (3,2)=50. Z = 1.390 (optimal!).</li>
    <li>Dari NW (1.740), Iterasi 0: u=[0,1,&minus;2], v=[8,11,18], masuk (1,3) (&Delta;=&minus;8), &theta;=40, keluar (1,1) &rarr; Z = 1.420.</li>
    <li>Iterasi 1 (degenerat): u=[0,9,6], v=[0,3,10], masuk (2,3) (&Delta;=&minus;6), lintasan +(2,3)&minus;(2,2)+(3,2)&minus;(3,3), min(50,0)=0 &rarr; &theta;=0! Sel (2,3)=0* masuk, sel (3,3) keluar (Z tetap 1.420).</li>
    <li>Iterasi 2: u=[0,3,0], v=[6,9,10], masuk (1,2) (&Delta;=&minus;3), &theta;=10, keluar (2,2) &rarr; Z = 1.390 (optimal!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah &theta; = 0 (pivot degenerat) tidak menurunkan biaya Z tetapi memperbaiki struktur basis agar iterasi berikutnya turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu perbarui daftar basis terlebih dulu sebelum menghitung ulang u dan v pada iterasi baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan keindahannya: baik dimulai dari NW (1.740, 3 iterasi), LC (1.480, 1 iterasi), maupun VAM (1.390, 0 iterasi), ketiga jalur selalu berakhir pada solusi optimal unik yang sama: Z* = 1.390 ribu rupiah!</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh perbaikan pada tabel 3&times;5 (Model B1 Pupuk) disajikan pada Bab 9C.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan kepada siswa bahwa solusi awal hanya memengaruhi kecepatan, bukan tujuan akhir optimum global.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi saat menemukan &theta; = 0 karena menyangka algoritma gagal menurunkan biaya.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi perbaikan 2-iterasi pada Model B1 Pupuk (tak seimbang dengan kolom semu G5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu melacak perubahan alokasi dummy selama iterasi perbaikan (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Awal VAM Model B1: (1,4)=10, (1,5)=20, (2,1)=20, (2,2)=30, (3,1)=5, (3,3)=20, (3,4)=15 (Z = 1.095).</li>
    <li>Iterasi 0: u=[0,4,1], v=[10,5,9,11,0], masuk (2,5) (&Delta;=&minus;4), &theta;=15, keluar (3,4) &rarr; Z = 1.035.</li>
    <li>Iterasi 1: u=[0,0,&minus;3], v=[14,9,13,11,0], masuk (1,1) (&Delta;=&minus;2), &theta;=5, keluar (1,5) &rarr; Z = 1.025.</li>
    <li>Cek final: u=[0,2,&minus;1], v=[12,7,11,11,&minus;2]. Semua &Delta;<sub>ij</sub> &ge; 0 (&Delta;<sub>23</sub> = 0 menandakan ada alternatif optimal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan total perbaikan Model B1 = 1.095 &minus; 1.025 = 70 ribu (gabungan penghematan 60 ribu di Iterasi 0 dan 10 ribu di Iterasi 1, atau 6,4% lebih hemat dari hasil VAM).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap iterasi memenuhi rumus Z<sub>baru</sub> = Z<sub>lama</sub> + &theta; &middot; &Delta;<sub>masuk</sub> sebagai rem pengaman hitung manual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek rumus: Iterasi 0: 1.095 + 15(&minus;4) = 1.035 (cocok!). Iterasi 1: 1.035 + 5(&minus;2) = 1.025 (cocok!). Seluruh sisa 20 ton kini pindah mulus ke P2&rarr;G5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi metode simplex jaringan umum (network simplex).</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan pertanyaan terbuka dari Bab 6C mengenai mengapa VAM Model B1 belum optimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan cek Z<sub>baru</sub> = Z<sub>lama</sub> + &theta; &middot; &Delta; sehingga salah satu tanda +/&minus; terlewat tanpa terdeteksi.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan syarat berhenti algoritma transportasi dan jaminan optimalitas globalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merumuskan kriteria berhenti formal beserta bukti bahwa tidak mungkin ada rencana lain yang lebih murah (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma berhenti tepat ketika &Delta;<sub>ij</sub> &ge; 0 untuk seluruh sel non-basis.</li>
    <li>Karena masalah transportasi bersifat linear konveks, optimum lokal otomatis optimum global.</li>
    <li>Seluruh rute yang masih memiliki &Delta;<sub>ij</sub> &gt; 0 akan menaikkan biaya sebesar &Delta;<sub>ij</sub> per satuan bila dipaksakan masuk.</li>
    <li>Sel dengan &Delta;<sub>ij</sub> = 0 menandakan rute pengganti bebas biaya tambahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti optimalitas: Z(x) &minus; Z(x*) = &Sigma;<sub>(i,j)&notin;B</sub> &Delta;<sub>ij</sub> x<sub>ij</sub> &ge; 0 untuk setiap rencana layak x &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menutup soal, selalu lampirkan dua baris bukti akhir: (a) tabel optimal &amp; total Z*, (b) seluruh nilai &Delta;<sub>ij</sub> non-negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A optimal (1.390), memaksa mengirim 1 ton dari P3 ke T1 (&Delta;<sub>31</sub> = +5) otomatis menaikkan biaya minimal Rp5.000 menjadi Rp1.395.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga fokus pada masalah transportasi; pembuktian teorema dualitas umum sudah tuntas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup siklus penyelesaian lengkap (Formulasi &rarr; Solusi Awal &rarr; Uji &rarr; Perbaikan).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti hanya karena satu sel yang diuji bernilai positif padahal masih ada sel kosong lain bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Membuat templat log iterasi ringkas agar setiap perpindahan muatan dapat diaudit baris demi baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendokumentasikan riwayat iterasi (Z, sel masuk, &Delta;, &theta;, sel keluar) secara bersih (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat nomor iterasi, nilai Z awal, nilai u dan v.</li>
    <li>Tulis sel masuk, indeks &Delta;, dan lintasan tertutupnya.</li>
    <li>Catat nilai &theta;, sel keluar, dan Z baru hasil pengurangan.</li>
    <li>Uji ulang kelayakan Z baru secara terpisah (&Sigma; c<sub>ij</sub> x<sub>ij</sub>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu baris log = (Iter, Z<sub>lama</sub>, Masuk, &Delta;, &theta;, Keluar, Z<sub>baru</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan 1 tabel log kecil di bawah setiap soal multi-iterasi untuk mengunci akurasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Log Model C Semen (NW &rarr; Optimal): Iter 0 [6.510, (1,4), &minus;10, &theta;=30, (1,2), 6.210] &rarr; Iter 1 [6.210, (2,1), &minus;9, &theta;=40, (3,4), 5.850] &rarr; OPTIMAL.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan pencatatan manual sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada laporan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menimpa angka di satu tabel kertas yang sama dengan penghapus sehingga tidak dapat mengecek ulang kesalahan jika total akhir tidak cocok.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Membandingkan solusi awal</h2></summary>

<p><strong>Catatan:</strong> Menyatukan keempat model utama buku ini (Model A, B1, C, dan D) ke dalam satu perbandingan kinerja metode Pojok Barat Laut, Biaya Terkecil, dan Vogel.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan tabel angka berdampingan biaya awal dan jumlah iterasi perbaikan ketiga metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membandingkan mutu solusi awal ketiga metode berdasarkan selisih terhadap optimum global (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model A Beras (Z*=1.390): NW=1.740 (3 iter), LC=1.480 (1 iter), VAM=1.390 (0 iter).</li>
    <li>Model B1 Pupuk (Z*=1.025): NW=1.155 (5 iter), VAM=1.095 (2 iter).</li>
    <li>Model C Semen (Z*=5.850): NW=6.510 (2 iter), LC=5.940 (1 iter), VAM=5.850 (0 iter).</li>
    <li>Model D Air Mineral (Z*=17.250): NW=19.050 (1 iter), LC=17.600 (1 iter), VAM=17.250 (0 iter).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kelebihan biaya awal (gap) = (Z<sub>awal</sub> &minus; Z*) / Z* &times; 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga metode dengan dua tolok ukur serentak: (1) besar rupiah/persen melampaui Z*, (2) jumlah iterasi MODI yang masih dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan gap terhadap Z*: pada Model A, NW meleset +25,2% (350 ribu), LC +6,5% (90 ribu), VAM 0,0%. Pada Model C, NW meleset +11,3%, LC +1,5%, VAM 0,0%. Pada Model D, NW +10,4%, LC +2,0%, VAM 0,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan pembilang: di Bab 4D/15 kita juga melaporkan penghematan terhadap biaya awal (Z<sub>NW</sub>&minus;Z*)/Z<sub>NW</sub>; selalu nyatakan pembilangnya dengan jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh hasil perhitungan Bab 4, 5, 6, dan 9 ke dalam satu pandangan utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka mentah Rp350.000 pada Model A dengan Rp1.800.000 pada Model D tanpa menyertakan persentase sehingga terlihat bias skala.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kembali bahwa seluruh selisih rupiah di tabel pembanding akurat terhadap output masing-masing bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menguji konsistensi angka antar-metode sehingga tidak ada kontradiksi di laporan akhir (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek selalu bahwa Z<sub>NW</sub> &ge; Z*, Z<sub>LC</sub> &ge; Z*, dan Z<sub>VAM</sub> &ge; Z*.</li>
    <li>Jika ada metode awal menghasilkan angka lebih kecil dari Z*, pasti ada salah hitung atau pelanggaran kendala baris/kolom.</li>
    <li>Uji persentase: Model A NW (1.740&minus;1.390)/1.740 = 20,1% penghematan; (1.740&minus;1.390)/1.390 = 25,2% kelebihan.</li>
    <li>Pastikan jumlah iterasi konsisten dengan aturan seri yang dipilih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah pasti: tidak ada solusi layak mana pun yang boleh lebih murah dari Z*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit silang: pilih satu angka di tabel perbandingan &rarr; cek kembali perkalian &Sigma; c<sub>ij</sub>x<sub>ij</sub> di bab asalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit cepat: pada Model C, selisih NW (6.510) ke Optimal (5.850) = 660 ribu. Cek log Bab 9E: Iter 0 menghemat 30&times;10 = 300 ribu, Iter 1 menghemat 40&times;9 = 360 ribu. Total = 300 + 360 = 660 ribu (cocok!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan uji statistik skala ratusan matriks acak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan seluruh rangkuman di Bab 10 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan persen penghematan (pembagi Z<sub>awal</sub>) dengan persen kelebihan (pembagi Z*).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan panduan praktis memilih metode solusi awal sesuai konteks ujian maupun operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memilih metode awal paling hemat waktu berdasarkan ukuran tabel dan tujuan analisis (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih NW hanya bila butuh titik mulai sangat cepat untuk pemrograman atau latihan iterasi perbaikan.</li>
    <li>Pilih LC bila butuh kompromi cepat manual dengan biaya cukup dekat optimum pada tabel kecil (3&times;3).</li>
    <li>Pilih VAM bila mengerjakan manual tabel 3&times;4 atau lebih besar agar langsung hemat iterasi MODI.</li>
    <li>Wajibkan uji MODI pada ketiga metode bila keputusan menyangkut anggaran logistik nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keputusan: usaha total = (usaha hitung awal) + (jumlah iterasi &times; usaha per iterasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pengerjaan tangan, 1 putaran penalti VAM umumnya jauh lebih murah waktunya daripada 2 iterasi tambahan MODI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A Beras, menghitung 3 putaran penalti VAM menghemat 3 iterasi penuh (termasuk 1 iterasi degenerat) dibanding memulai dari Pojok Barat Laut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada perangkat lunak modern, pemilihan solusi awal tidak terlalu krusial karena algoritma komputer menyelesaikan tabel ratusan baris dalam milidetik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari teori inti (Bab 1&ndash;10) menuju diagnosis kesalahan (Bab 11) dan latihan (Bab 12&ndash;18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu dengan VAM ketika soal justru secara eksplisit meminta siswa memulai dari Pojok Barat Laut.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan eksekutif satu halaman yang membandingkan mutu dan penghematan berbagai metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menuliskan tabel perbandingan bersih dan 2 kalimat interpretasi yang siap masuk laporan (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib: Model, Ukuran, Z<sub>NW</sub>, Z<sub>LC</sub>, Z<sub>VAM</sub>, Z*, Penghematan Maks.</li>
    <li>Cantumkan satuan uang seragam di judul tabel (misal: ribu rupiah).</li>
    <li>Sertakan catatan apakah optimum bersifat unik atau memiliki alternatif.</li>
    <li>Tandai kasus yang mengalami degenerasi agar pembaca memahami selisih jumlah iterasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan maksimum dari metode awal terburuk = Z<sub>terburuk</sub> &minus; Z*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan angka mutlak dan persen berdampingan agar mudah dipahami bagian keuangan maupun gudang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pola kalimat: 'Pada distribusi semen 400 ton (Model C), metode Vogel langsung mencapai biaya optimum Rp5.850.000, menghemat Rp660.000 (10,1%) dibanding metode Pojok Barat Laut dan Rp90.000 (1,5%) dibanding Biaya Terkecil.'</p>
  <h4>Batas Cakupan</h4>
  <p>Format presentasi slide eksekutif di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan templat narasi untuk Bab 15 dan Bab 18D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka biaya tanpa satuan atau lupa menyebut apakah biaya tersebut per hari, per minggu, atau per pengiriman.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh struktur biaya terhadap kinerja metode</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi matriks biaya yang membuat VAM unggul jauh atau justru mirip dengan Biaya Terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengenali pola tarif yang memicu perbedaan tajam antar-solusi awal (Vanderbei, 2001, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila tarif di tiap baris/kolom bervariasi tajam, VAM unggul telak karena menghukum keras kesalahan urutan.</li>
    <li>Bila seluruh tarif hampir seragam (misal rentang 10&ndash;12), selisih ketiga metode cenderung tipis.</li>
    <li>Kehadiran rute blok (biaya M) atau kolom semu (biaya 0) meningkatkan nilai penalti secara drastis.</li>
    <li>Pada tabel besar, keunggulan VAM dibanding NW biasanya makin besar secara persentase.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas penalti: sebaran biaya baris/kolom menentukan besar kerugian kesempatan c<sub>i,(2)</sub> &minus; c<sub>i,(1)</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati selisih tarif terbesar dan terkecil tiap baris sebelum menduga apakah Biaya Terkecil cukup akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A, baris P3 memiliki lompatan biaya besar dari 9 ke 14 (penalti 5), sehingga VAM segera mengamankan P3&rarr;T2=50. Sebaliknya, Biaya Terkecil memprioritaskan P1&rarr;T2=40 dan terjebak membayar tarif 16 di P3&rarr;T3.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas formal perubahan koefisien c<sub>ij</sub> mengikuti prinsip Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian evaluasi teoritis dengan pemahaman mendalam mengenai *mengapa* VAM bekerja baik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka VAM selalu 100% optimal di setiap matriks biaya tanpa mengingat kasus Model B1 Pupuk (1.095 vs 1.025).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum transportasi</h2></summary>

<p><strong>Catatan:</strong> Mendiagnosis kekeliruan yang paling sering menjebak pembelajar saat menyelesaikan masalah transportasi secara manual dan menunjukkan prosedur koreksi cepatnya.</p>

  <details>
  <summary><h3>A. Lupa menyeimbangkan tabel</h3></summary>
  <p><strong>Catatan:</strong> Mengenali akibat langsung bila total pasokan tidak sama dengan total permintaan tetapi algoritma langsung dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendeteksi tabel tak seimbang sebelum mengisi sel pertama dan menyisipkan dummy yang tepat (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala khas: saat sampai di sudut kanan bawah, masih tersisa pasokan atau permintaan tak nol.</li>
    <li>Kesalahan lanjutan: memangkas sisa barang secara sepihak dari kolom terakhir.</li>
    <li>Perbaikan wajib: hitung S dan D di baris pertama pengerjaan; tambahkan baris/kolom semu jika S &ne; D.</li>
    <li>Ingat aturan arah: S &gt; D butuh tujuan semu (kolom); S &lt; D butuh sumber semu (baris).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak sebelum algoritma: &Sigma;a<sub>i</sub> = &Sigma;b<sub>j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus cek mini di kanan bawah tabel: 'S = ..., D = ..., Selisih = ...' sebelum menyentuh satu pun metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1 Pupuk (S=120, D=100), lupa menambah tujuan semu G5=20 membuat sisa 20 ton di P3 menghilang sehingga rencana kirim melanggar kapasitas pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penalti denda stok habis yang berbeda tiap kota (lihat Bab 3B).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali langkah pengamanan Bab 2D dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kolom semu setelah menambahkan biaya 0 lalu lupa memasukkan sisa stok tersebut dalam pemeriksaan m + n &minus; 1 basis.</p>
  </details>

  <details>
  <summary><h3>B. Salah lintasan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kesalahan geometri lintasan Batu Loncatan saat memperbaiki alokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengenali lintasan yang tidak sah (belok di sel kosong, diagonal, atau sudut ganjil) dan menggantinya dengan lintasan unik yang benar (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membelok di sel yang sedang kosong (bukan sel basis).</li>
    <li>Menarik garis diagonal antar-sudut karena terburu-buru.</li>
    <li>Menaruh dua tanda + berturut-turut pada dua belokan bersebelahan.</li>
    <li>Berhenti di lintasan berbentuk segitiga (3 sudut).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan sah: mulai dari sel kosong, hanya belok pada sel basis, sudut genap (&ge; 4), tanda +/&minus; berselang-seling.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menggambar lintasan, hitung tanda + dan &minus; di setiap baris dan kolom yang dilewati; jumlahnya harus seimbang (1 plus dan 1 minus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada solusi Biaya Terkecil Model A, belokan palsu +(1,3)&minus;(1,2)+(2,2)&minus;(2,3) ilegal karena (2,2) kosong. Lintasan yang sah wajib turun sampai baris 3: +(1,3)&minus;(1,2)+(3,2)&minus;(3,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika sebuah lintasan benar-benar tidak dapat ditemukan, periksa apakah jumlah basis kurang dari m + n &minus; 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi benteng kontrol mutu bagi prosedur Bab 7 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sel basis yang dilompati lurus wajib ikut diberi tanda + atau &minus;.</p>
  </details>

  <details>
  <summary><h3>C. Salah menghitung indeks perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap kekeliruan tanda dan urutan pengurangan pada rumus &Delta;<sub>ij</sub> = c<sub>ij</sub> &minus; (u<sub>i</sub> + v<sub>j</sub>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memverifikasi tanda indeks perbaikan dan mencegah berhenti terlalu dini pada solusi belum optimal (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbalik menghitung (u<sub>i</sub> + v<sub>j</sub>) &minus; c<sub>ij</sub> pada soal minimasi biaya.</li>
    <li>Salah menghitung nilai u<sub>i</sub> atau v<sub>j</sub> karena memakai persamaan u<sub>i</sub> + v<sub>j</sub> = c<sub>ij</sub> pada sel kosong.</li>
    <li>Melakukan kesalahan tanda pada nilai u<sub>i</sub> atau v<sub>j</sub> negatif (contoh: 14 &minus; (&minus;4) tertulis 10 alih-alih 18).</li>
    <li>Menganggap &Delta;<sub>ij</sub> = 0 menandakan masih bisa diturunkan biayanya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji tanda minimasi biaya: &Delta;<sub>ij</sub> = c<sub>ij</sub> &minus; u<sub>i</sub> &minus; v<sub>j</sub>. Hanya nilai &Delta;<sub>ij</sub> &lt; 0 yang menurunkan total biaya Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah selesai menghitung u dan v, uji silang satu sel kosong secara terpisah menggunakan lintasan Batu Loncatan; angkanya harus 100% cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1 optimal (u=[0,2,&minus;1], v=[12,7,11,11,&minus;2]), nilai v<sub>5</sub> = &minus;2 adalah hal wajar dan sah. Untuk sel kosong (3,5) berbiaya 0: &Delta;<sub>35</sub> = 0 &minus; (&minus;1) &minus; (&minus;2) = +3 (jangan sampai terbaca &minus;3!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada soal maksimasi laba (varian khusus), aturan tanda dibalik (nilai positif menaikkan laba).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung pemeriksaan aljabar MODI Bab 8 ke praktik audit kesalahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak nilai u<sub>i</sub> atau v<sub>j</sub> negatif karena menyangka pengganda biaya harus selalu positif.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar langkah koreksi sistematis 5 menit saat tabel transportasi macet atau angkanya tidak cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu melacak sumber kesalahan dan memperbaikinya tanpa mengulang seluruh tabel dari awal (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek ulang S = D.</li>
    <li>Langkah 2: cek jumlah baris, kolom, dan non-negativitas seluruh x<sub>ij</sub>.</li>
    <li>Langkah 3: hitung banyak sel basis (harus m + n &minus; 1; tambah 0* jika kurang).</li>
    <li>Langkah 4: cek u<sub>i</sub> + v<sub>j</sub> = c<sub>ij</sub> di semua sel basis.</li>
    <li>Langkah 5: cocokkan Z<sub>baru</sub> = Z<sub>lama</sub> + &theta; &middot; &Delta;<sub>masuk</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima gerbang audit: (1) S=D, (2) margin cocok, (3) |B|=m+n&minus;1, (4) u+v=c di basis, (5) rekonsiliasi Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berhenti tepat di gerbang pertama yang gagal dan perbaiki dari titik tersebut sebelum melangkah lebih jauh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika total biaya setelah iterasi berbeda dari Z<sub>lama</sub> + &theta; &middot; &Delta;<sub>masuk</sub>, artinya hampir pasti terjadi salah tambah/kurang &theta; di salah satu sudut lintasan atau salah perkalian c<sub>ij</sub>x<sub>ij</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik debugging perangkat lunak pemrograman linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan perbaikan cepat untuk seluruh latihan di Bab 12 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus seluruh halaman pengerjaan saat Z tidak cocok padahal cukup memperbaiki satu angka salah tulis di satu sel.</p>
  </details>

  <details>
  <summary><h3>E. Salah menangani degenerasi dan seri &theta;</h3></summary>
  <p><strong>Catatan:</strong> Mencegah hilangnya satu sel basis saat dua sudut negatif mencapai nol bersamaan pada satu langkah perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mempertahankan tepat m + n &minus; 1 sel basis saat terjadi seri &theta; (Vanderbei, 2001, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila dua sel bertanda &minus; sama-sama bernilai &theta;, keduanya berubah menjadi 0 secara serentak.</li>
    <li>Mengeluarkan keduanya dari basis menurunkan jumlah basis menjadi m + n &minus; 2.</li>
    <li>Aturan benar: keluarkan hanya satu sel, dan tandai sel kedua tetap di dalam basis dengan nilai 0*.</li>
    <li>Nilai Z tetap turun sebesar &theta; &middot; |&Delta;| secara sah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ukuran basis invarians: |B<sub>baru</sub>| = |B<sub>lama</sub>| + 1 (masuk) &minus; 1 (keluar) = m + n &minus; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis secara eksplisit satu daftar terpisah 'Sel Basis Aktif' di bawah tabel dan lingkari yang bernilai 0*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A (NW) setelah Iterasi 0, sel masuk (2,3) pada Iterasi 1 menemui sudut negatif bernilai 0 (yaitu sel (3,3) yang sebelumnya 0*). Kita tetap mencatat &theta; = 0, memasukkan (2,3)=0* dan mengeluarkan (3,3), sehingga jumlah basis selalu 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus siklus tak berhingga (cycling) sangat jarang pada soal transportasi ajar dan dapat dicegah dengan aturan pemecah seri tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari kemacetan yang sering muncul pada ujian maupun Bab 12 dan 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan jumlah basis menyusut menjadi 4 pada tabel 3&times;3 sehingga nilai u dan v gagal terhitung di iterasi berikutnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan pojok barat laut</h2></summary>

<p><strong>Catatan:</strong> Serangkaian latihan bertahap metode Pojok Barat Laut dari kisi 3&times;3, 2&times;4, hingga kasus campuran tak seimbang lengkap dengan kunci hitungan terverifikasi.</p>

  <details>
  <summary><h3>A. Soal tiga sumber</h3></summary>
  <p><strong>Catatan:</strong> Latihan mandiri kisi 3&times;3 seimbang berukuran ringkas (total 75 satuan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengisi tabel 3&times;3 dengan metode Pojok Barat Laut dan menghitung total biaya awalnya secara tepat (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data pasokan: S1=20, S2=30, S3=25 (total 75).</li>
    <li>Data permintaan: D1=25, D2=20, D3=30 (total 75).</li>
    <li>Matriks biaya: S1=(5, 8, 6), S2=(7, 4, 9), S3=(6, 5, 3).</li>
    <li>Pertanyaan: susun alokasi NW, hitung banyak sel basis, dan hitung Z<sub>NW</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal 12A berukuran 3&times;3, jumlah sel basis wajib = 3 + 3 &minus; 1 = 5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari (1,1), gerak kanan/bawah, catat sisa pasokan dan permintaan di pinggir tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kunci hasil Soal 12A: (1,1)=20, (2,1)=5, (2,2)=20, (2,3)=5, (3,3)=25. Total Z<sub>NW</sub> = 20(5)+5(7)+20(4)+5(9)+25(3) = 100+35+80+45+75 = 335.</p>
  <h4>Batas Cakupan</h4>
  <p>Bandingkan dengan hasil VAM untuk soal yang sama di Bab 13A (330).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran tangan sebelum ukuran kisi naik ke 4 tujuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi (1,3)=20 di awal karena melihat angka 6 lebih kecil daripada 8.</p>
  </details>

  <details>
  <summary><h3>B. Soal empat tujuan</h3></summary>
  <p><strong>Catatan:</strong> Latihan mandiri kisi 2&times;4 seimbang (total 100 satuan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjalankan Pojok Barat Laut pada tabel persegi panjang (m &ne; n) tanpa salah hitung jumlah basis (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data pasokan: S1=45, S2=55 (total 100).</li>
    <li>Data permintaan: D1=20, D2=30, D3=25, D4=25 (total 100).</li>
    <li>Matriks biaya: S1=(4, 6, 8, 5), S2=(7, 3, 5, 6).</li>
    <li>Pertanyaan: tentukan alokasi NW dan total biaya Z<sub>NW</sub>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal 12B berukuran 2&times;4, jumlah sel basis wajib = 2 + 4 &minus; 1 = 5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan baris S1 dihabiskan seluruhnya sebelum turun ke baris S2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kunci hasil Soal 12B: (1,1)=20, (1,2)=25, (2,2)=5, (2,3)=25, (2,4)=25. Total Z<sub>NW</sub> = 20(4)+25(6)+5(3)+25(5)+25(6) = 80+150+15+125+150 = 520.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji optimalitas MODI pada tabel 2&times;4 sangat cepat karena hanya ada 2 nilai u (u<sub>1</sub>, u<sub>2</sub>).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih konsistensi gerak tangga pada tabel melebar ke kanan.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung jumlah basis yang diperlukan menjadi 4 (bukan 5).</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan Pojok Barat Laut pada kasus tak seimbang (Model B1 Pupuk, 3&times;4 &rarr; 3&times;5 dengan tujuan semu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menggabungkan langkah penyeimbangan dummy dengan prosedur Pojok Barat Laut (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan data Model B1: S=120 (30, 50, 40), D=100 (25, 30, 20, 25).</li>
    <li>Tambahkan tujuan semu G5 berpermintaan 20 dengan biaya (0, 0, 0).</li>
    <li>Jalankan NW dari (1,1) hingga (3,5).</li>
    <li>Tafsirkan arti alokasi pada sel (3,5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total baris dan kolom seimbang = 120; jumlah sel basis = 3 + 5 &minus; 1 = 7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan penyeimbangan lebih dulu, baru jalankan gerak tangga NW tanpa mengecualikan kolom G5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kunci Model B1 (NW): (1,1)=25, (1,2)=5, (2,2)=25, (2,3)=20, (2,4)=5, (3,4)=20, (3,5)=20. Biaya = 1.155 ribu. Artinya, rencana awal NW menahan 20 ton sisa stok di pabrik P3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil awal ini akan diperbaiki ke 1.025 ribu (sisa pindah ke P2) jika diuji MODI.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung materi Bab 3C dan Bab 4C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap alokasi P3&rarr;G5=20 sebagai barang yang wajib diangkut truk.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah pemeriksaan menyeluruh dan kesalahan yang kerap muncul pada ketiga soal latihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mencocokkan jawaban sendiri terhadap kunci langkah demi langkah dan menemukan titik galat secara mandiri (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah baris/kolom Soal 12A: baris (20, 5+20+5=30, 25), kolom (20+5=25, 20, 5+25=30).</li>
    <li>Cek jumlah baris/kolom Soal 12B: baris (20+25=45, 5+25+25=55), kolom (20, 25+5=30, 25, 25).</li>
    <li>Cek jumlah baris/kolom Soal 12C (Model B1): semua sesuai (30, 50, 40) dan (25, 30, 20, 25, 20).</li>
    <li>Cek pola tangga: ketiga solusi murni bergerak ke kanan atau ke bawah tanpa lompatan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga indikator sah NW: (1) margin cocok, (2) |B| = m + n &minus; 1, (3) struktur tangga monoton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika biaya berbeda, periksa dulu apakah satu angka perkalian c<sub>ij</sub>x<sub>ij</sub> meleset sebelum mengulang alokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Soal 12A, perbedaan antara NW (335) dan VAM (330) ternyata hanya 5 satuan karena struktur biaya cukup merata di kisaran 3&ndash;9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan solusi iterasi perbaikan panjang untuk Soal 12B; fokus pada penguasaan NW.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar perbandingan langsung terhadap latihan Vogel di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung percaya pada total Z tanpa mengecek satu per satu hasil perkalian baris.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Merangkum capaian ketiga soal latihan NW ke dalam satu kartu progres ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendokumentasikan waktu pengerjaan, biaya awal, dan akurasi seluruh latihan Pojok Barat Laut (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat ukuran tabel, jumlah sel basis, dan total Z<sub>NW</sub>.</li>
    <li>Tandai apakah terdapat degenerasi (0*) selama pengisian.</li>
    <li>Bandingkan apakah hasil akhir sudah dicek silang per baris dan per kolom.</li>
    <li>Siapkan kolom kosong untuk diisi hasil VAM dari Bab 13.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kartu progres latihan: (Soal, Ukuran, Basis, Degenerat?, Z<sub>NW</sub>, Z<sub>VAM</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan catatan ini sebagai tolok ukur kecepatan sebelum mengerjakan simulasi ujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan Bab 12: Soal 12A (3&times;3, 5 basis, tidak degenerat, Z=335); Soal 12B (2&times;4, 5 basis, tidak degenerat, Z=520); Soal 12C (3&times;5, 7 basis, tidak degenerat, Z=1.155).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk evaluasi mandiri tanpa sistem penilaian otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke kartu progres Bab 13E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan satuan (ribu rupiah vs. satuan umum) pada kolom biaya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Vogel</h2></summary>

<p><strong>Catatan:</strong> Serangkaian latihan berjenjang Metode Aproksimasi Vogel (VAM) untuk mempertajam ketelitian menghitung penalti baris-kolom dan membandingkan hasilnya langsung dengan Pojok Barat Laut.</p>

  <details>
  <summary><h3>A. Soal tiga sumber</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan ulang Soal 12A (kisi 3&times;3, total 75) menggunakan metode Vogel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menghitung penalti Vogel tiap putaran dan membuktikan hasilnya langsung optimal pada kisi 3&times;3 (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data pasokan S = (20, 30, 25), permintaan D = (25, 20, 30), biaya S1=(5,8,6), S2=(7,4,9), S3=(6,5,3).</li>
    <li>Putaran 1: penalti baris (1, 3, 2), kolom (1, 1, 3). Seri S2=3 dan D3=3 &rarr; pilih D3 (sel termurah 3 di S3&rarr;D3=25).</li>
    <li>Putaran 2 (S1, S2 aktif): penalti baris (1, 3), kolom (2, 4, 3) &rarr; pilih D2 (S2&rarr;D2=20).</li>
    <li>Putaran 3 (D1, D3 aktif): pilih D3 (penalti 3) &rarr; S1&rarr;D3=5. Sisa D1: S1&rarr;D1=15, S2&rarr;D1=10.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alokasi VAM Soal 12A: (1,1)=15, (1,3)=5, (2,1)=10, (2,2)=20, (3,3)=25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total Z<sub>VAM</sub> = 15(5)+5(6)+10(7)+20(4)+25(3) = 75+30+70+80+75 = 330.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji MODI (u=[0,2,&minus;3], v=[5,2,6]): &Delta;<sub>12</sub>=+6, &Delta;<sub>23</sub>=+1, &Delta;<sub>31</sub>=+4, &Delta;<sub>32</sub>=+6. Seluruh indeks positif, sehingga Z* = 330 terbukti optimal unik!</p>
  <h4>Batas Cakupan</h4>
  <p>Memperlihatkan cara memecah seri penalti (S2=3 vs D3=3) secara rapi dengan memilih sel biaya terkecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung Soal 12A (Z<sub>NW</sub>=335) dengan solusi optimal VAM (330).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencoret baris S3 setelah Putaran 1 sehingga biaya 3 tetap ikut dihitung di penalti kolom D3 pada Putaran 2.</p>
  </details>

  <details>
  <summary><h3>B. Soal empat tujuan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan VAM pada Model C Semen (3&times;4, total 400 ton) dari putaran pertama hingga selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengelola pembaruan penalti pada 3 baris dan 4 kolom secara akurat (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks biaya Model C: P1=(18,15,22,14), P2=(16,12,17,20), P3=(21,14,15,19).</li>
    <li>Urutan pengisian VAM: P1&rarr;K4=70 (14), P2&rarr;K2=110 (12), P3&rarr;K3=100 (15), P2&rarr;K3=30 (17), P2&rarr;K1=40 (16), P1&rarr;K1=50 (18).</li>
    <li>Total biaya Z<sub>VAM</sub> = 980 + 1.320 + 1.500 + 510 + 640 + 900 = 5.850 ribu.</li>
    <li>Bandingkan dengan NW (6.510) dan LC (5.940).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sel basis = 3 + 4 &minus; 1 = 6; seluruh 6 sel terisi non-degenerat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap baris dan kolom yang telah nol langsung dicoret dan tidak dipakai lagi pada penalti putaran selanjutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil VAM Model C (5.850 ribu) tepat sama dengan solusi optimal global yang terverifikasi oleh MODI (Bab 8D) dengan penghematan 660 ribu terhadap NW.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis soal cerita lengkap untuk Model C ini diuraikan terpisah di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran siswa sebelum menghadapi model 4 tujuan bernilai besar di Bab 14 dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat alokasi P2&rarr;K3=30 tetapi lupa mengurangi sisa kapasitas P2 sehingga kelebihan kirim 30 ton.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan VAM pada tabel tak seimbang (Model B1 Pupuk, 3&times;5 dengan kolom semu G5 berbiaya 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyertakan kolom semu dalam perhitungan penalti Vogel dan menguji hasilnya dengan MODI (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model B1: S=(30,50,40), D=(25,30,20,25,20), P1=(12,10,15,11,0), P2=(14,9,13,16,0), P3=(11,13,10,12,0).</li>
    <li>Urutan VAM: P1&rarr;G5=20 (0), P2&rarr;G2=30 (9), P3&rarr;G3=20 (10), P2&rarr;G1=20 (14), P1&rarr;G4=10 (11), P3&rarr;G1=5 (11), P3&rarr;G4=15 (12).</li>
    <li>Total biaya Z<sub>VAM</sub> = 0 + 270 + 200 + 280 + 110 + 55 + 180 = 1.095 ribu.</li>
    <li>Ingat kembali hasil Bab 9C: uji MODI memperbaiki 1.095 turun menjadi 1.025 ribu!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penalti awal yang melibatkan sel biaya 0 (dummy) bisa memicu pilihan awal sub-optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah VAM selesai pada tabel dummy, selalu uji minimal satu putaran u-v MODI untuk memastikan tidak ada &Delta;<sub>ij</sub> negatif tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1, sel kosong (2,5) ternyata bernilai &Delta;<sub>25</sub> = &minus;4, membuka penghematan Rp70.000 dengan memindahkan 20 ton sisa stok dari P1 ke P2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya Model B1 yang dibedah penuh di sini; varian defisit Model B2 dapat dijadikan latihan tambahan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji apakah siswa benar-benar mengingat bahwa VAM bukan jaminan optimal mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang angka 0 di kolom dummy saat menghitung penalti baris pertama.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kualitas solusi awal VAM terhadap Pojok Barat Laut pada ketiga soal latihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menarik pola umum kapan VAM langsung optimal dan kapan masih butuh perbaikan (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 12A (3&times;3): NW=335 vs VAM=330 (optimal, hemat 5).</li>
    <li>Model C (3&times;4): NW=6.510 vs VAM=5.850 (optimal, hemat 660 atau 10,1%).</li>
    <li>Model B1 (3&times;5 dummy): NW=1.155 vs VAM=1.095 (hemat 60 awal, namun masih 70 di atas Z*=1.025).</li>
    <li>Pola penting: makin besar skala dan variasi biaya, makin terasa manfaat VAM.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan awal VAM atas NW = Z<sub>NW</sub> &minus; Z<sub>VAM</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang selalu bahwa Z<sub>VAM</sub> &le; Z<sub>NW</sub>; pada kasus normal VAM jarang sekali lebih mahal daripada NW.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh tiga latihan di Bab 13 berhasil memangkas biaya awal jauh di bawah NW tanpa pengecualian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail perbandingan lintas semua model tetap terpusat di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok latihan inti Bab 12&ndash;13 sebelum masuk ke soal cerita kontekstual Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tanpa bukti bahwa semua hasil VAM pasti optimal jika biaya totalnya lebih kecil dari NW.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun log penalti ringkas</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan kolom penalti berurutan agar kesalahan di putaran tengah mudah dilacak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyajikan jejak audit VAM 4 kolom yang rapi dan mudah diperiksa ulang (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom 1: nomor putaran.</li>
    <li>Kolom 2: penalti maksimum dan baris/kolom terpilih.</li>
    <li>Kolom 3: sel termurah dan jumlah alokasi x<sub>ij</sub>.</li>
    <li>Kolom 4: baris atau kolom yang dicoret karena habis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format log baku memisahkan langkah pemilihan penalti dari tabel biaya utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda centang kecil di sebelah kiri angka biaya saat satu baris/kolom habis agar tidak terbaca dua kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh log Soal 12A: P1 [D3=3 &rarr; (3,3)=25, hapus S3] &rarr; P2 [D2=4 &rarr; (2,2)=20, hapus D2] &rarr; P3 [D3=3 &rarr; (1,3)=5, hapus D3] &rarr; Sisa [(1,1)=15, (2,1)=10].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan format perangkat lunak; cukup pensil dan kertas terstruktur.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menyelesaikan studi kasus Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh coretan penalti di satu ruang sempit sehingga angka 6 terbaca sebagai 8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita distribusi semen</h2></summary>

<p><strong>Catatan:</strong> Memandu pembaca menyelesaikan soal cerita dunia nyata (Model C Distribusi Semen, 3 pabrik ke 4 proyek, 400 ton) dari membaca narasi hingga menyusun rekomendasi kirim optimal.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak kapasitas pabrik, kebutuhan proyek, dan tarif angkut per ton dari narasi soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyaring angka relevan dari teks cerita operasional dan menyusunnya menjadi daftar parameter bersih (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas mingguan 3 pabrik semen: P1 = 120 ton, P2 = 180 ton, P3 = 100 ton.</li>
    <li>Kebutuhan 4 proyek konstruksi: K1 = 90 ton, K2 = 110 ton, K3 = 130 ton, K4 = 70 ton.</li>
    <li>Tarif truk (ribu rupiah/ton): P1 ke (K1..K4) = 18, 15, 22, 14; P2 = 16, 12, 17, 20; P3 = 21, 14, 15, 19.</li>
    <li>Abaikan informasi pengalih seperti jarak tempuh rata-rata truk bila tarif per ton sudah ditetapkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar parameter lengkap: m = 3 pabrik, n = 4 proyek, total S = 400 ton, total D = 400 ton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi tiga kelompok angka berbeda warna: (1) pasokan pabrik, (2) permintaan proyek, (3) tarif satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi awal: 120 + 180 + 100 = 400 ton; 90 + 110 + 130 + 70 = 400 ton. Neraca tepat seimbang, tidak butuh dummy.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini mengasumsikan tidak ada batas kapasitas per rute tunggal dan tidak ada diskon borongan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan ekstraksi data Bab 1E pada narasi skala bisnis menengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan tarif per ton dengan jumlah pabrik atau tertukar memasukkan kapasitas P3 (100) ke kolom proyek K3 (130).</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan seluruh data narasi ke dalam tabel transportasi 3&times;4 lengkap dengan kotak biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membangun tabel transportasi Model C secara rapi dan terverifikasi (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tuliskan judul tabel jelas: 'Distribusi Semen (ribu rupiah/ton, kapasitas dalam ton)'.</li>
    <li>Tempatkan P1, P2, P3 sebagai baris dan K1, K2, K3, K4 sebagai kolom.</li>
    <li>Pastikan 12 kotak biaya c<sub>ij</sub> sudah terisi tepat sesuai urutan.</li>
    <li>Tulis angka 400 di pojok kanan bawah sebagai konfirmasi keseimbangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran tabel: 3 baris &times; 4 kolom; target jumlah sel basis = 3 + 4 &minus; 1 = 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek silang acak 3 tarif dari naskah asli (misal P2&rarr;K2=12, P1&rarr;K3=22, P3&rarr;K1=21) sebelum memulai alokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel awal siap diisi menggunakan metode Vogel (Bab 13B) atau diperiksa silang dengan Pojok Barat Laut dan Biaya Terkecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan biaya bongkar muat tambahan bila tidak disebutkan di soal.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan alur baku Bab 2 langsung pada kasus industri bahan bangunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan satuan 'ribu rupiah/ton' sehingga hasil akhir 5.850 rawan disalahartikan sebagai Rp5.850.</p>
  </details>

  <details>
  <summary><h3>C. Menguji</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan rencana awal VAM dan membuktikan optimalitasnya menggunakan metode MODI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menguji optimalitas rencana kirim semen dengan menghitung seluruh u<sub>i</sub>, v<sub>j</sub>, dan &Delta;<sub>ij</sub> (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alokasi VAM (6 sel basis): P1&rarr;K1=50, P1&rarr;K4=70, P2&rarr;K1=40, P2&rarr;K2=110, P2&rarr;K3=30, P3&rarr;K3=100.</li>
    <li>Tetapkan u<sub>1</sub>=0 &rarr; dari (1,1): v<sub>1</sub>=18; dari (1,4): v<sub>4</sub>=14; dari (2,1): u<sub>2</sub>=&minus;2; dari (2,2): v<sub>2</sub>=14; dari (2,3): v<sub>3</sub>=19; dari (3,3): u<sub>3</sub>=&minus;4.</li>
    <li>Hitung 6 sel kosong: &Delta;<sub>12</sub>=15&minus;14=+1, &Delta;<sub>13</sub>=22&minus;19=+3, &Delta;<sub>24</sub>=20&minus;12=+8, &Delta;<sub>31</sub>=21&minus;14=+7, &Delta;<sub>32</sub>=14&minus;10=+4, &Delta;<sub>34</sub>=19&minus;10=+9.</li>
    <li>Seluruh &Delta;<sub>ij</sub> &gt; 0 &rarr; solusi OPTIMAL UNIK.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti optimalitas Model C: Z* = 5.850 ribu rupiah (Rp5.850.000/minggu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kembali setiap perkalian: 50(18)=900, 70(14)=980, 40(16)=640, 110(12)=1.320, 30(17)=510, 100(15)=1.500. Jumlah = 5.850.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan sel (1,2) memiliki &Delta;<sub>12</sub> = +1 (terkecil). Jika ada gangguan jalan sehingga memaksa rute P1&rarr;K2 dibuka, tambahan biaya hanya Rp1.000/ton.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan jam keberangkatan truk atau kapasitas bak armada.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kolaborasi mulus VAM (Bab 6/13) dengan MODI (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung &Delta;<sub>24</sub> = 20 &minus; (&minus;2 + 14) menjadi 20 &minus; 16 = 4 alih-alih 20 &minus; 12 = +8.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan solusi matematis ke dalam instruksi kirim per pabrik bagi kepala gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu merangkum jadwal kirim mingguan yang bebas istilah teknis (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pabrik P1 (120 ton): kirim 50 ton ke K1 dan 70 ton ke K4.</li>
    <li>Pabrik P2 (180 ton): kirim 40 ton ke K1, 110 ton ke K2, dan 30 ton ke K3.</li>
    <li>Pabrik P3 (100 ton): kirim seluruh 100 ton ke K3.</li>
    <li>Anggaran angkut mingguan optimal: Rp5.850.000 (rata-rata Rp14.625/ton).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya rata-rata per ton = 5.850.000 / 400 = Rp14.625/ton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rekomendasi per pabrik agar tiap kepala pabrik cukup membaca satu baris tugasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek K1 dipasok bersama oleh P1 (50 ton) dan P2 (40 ton); Proyek K3 dipasok bersama oleh P2 (30 ton) dan P3 (100 ton); sedangkan K2 dan K4 masing-masing dilayani satu pabrik tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup negosiasi ulang tarif dengan vendor ekspedisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur langsung bagi hitung penghematan biaya di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyerahkan matriks angka 0 dan angka muatan tanpa menerjemahkannya per pabrik dan per proyek.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kelayakan operasional</h3></summary>
  <p><strong>Catatan:</strong> Mengecek faktor lapangan sederhana seperti rute kosong, pembagian muatan truk, dan cadangan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menilai apakah solusi optimal secara matematis cukup tangguh terhadap kendala lapangan (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa jumlah truk: jika 1 truk memuat 10 ton, seluruh angka muatan (50, 70, 40, 110, 30, 100) habis dibagi 10!</li>
    <li>Perhatikan risiko ketergantungan: K2 dan K4 hanya menerima dari 1 pabrik; siapkan rute cadangan termurah (K2 dari P1 dengan ekstra Rp1.000/ton).</li>
    <li>Catat penghematan dibanding rencana acak/NW: Rp660.000/minggu = Rp34.320.000/tahun (52 minggu).</li>
    <li>Konfirmasikan bahwa tidak ada proyek yang menerima kurang atau lebih dari kebutuhannya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Annualisasi penghematan mingguan (52 minggu): 660.000 &times; 52 = Rp34.320.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keterbagian muatan dengan kapasitas truk standar sebelum menerbitkan surat jalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keunggulan tak terduga solusi optimal Model C adalah semua angka pengiriman berupa kelipatan 10 ton sehingga mudah dijadwalkan tepat 40 truk per minggu (5, 7, 4, 11, 3, dan 10 truk).</p>
  <h4>Batas Cakupan</h4>
  <p>Bila muatan optimal berupa pecahan desimal (misal 12,5 ton), diperlukan pembulatan operasional di luar LP dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi bisnis untuk Bab 15 (Menaksir penghematan biaya angkut).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fakta bahwa angka sel &Delta;<sub>12</sub> = +1 adalah opsi cadangan sangat murah saat P2 terhambat.</p>
  </details>

  <details>
  <summary><h3>F. Analisis gangguan rute tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menguji dampak biaya bila rute utama P3&rarr;K3 terputus sementara akibat perbaikan jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menganalisis skenario gangguan rute sederhana dengan memblokir satu sel dan menghitung ulang rencana kirim alternatif (Vanderbei, 2001, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada rencana normal, P3 mengirim seluruh 100 ton ke K3 (tarif 15).</li>
    <li>Jika rute P3&rarr;K3 ditutup (c<sub>33</sub> = M), P3 terpaksa mengalihkan stok ke K2 (tarif 14, termurah kedua bagi P3).</li>
    <li>Perhatikan &Delta;<sub>32</sub> = +4 pada tabel normal: pergeseran ini menaikkan biaya minimal sekitar Rp4.000/ton untuk setiap ton yang dialihkan.</li>
    <li>Manajer dapat membandingkan kenaikan biaya angkut darurat terhadap biaya sewa gudang sementara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks &Delta;<sub>ij</sub> memberi taksiran batas bawah tambahan biaya per satuan bila rute non-basis dipaksa aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti c<sub>33</sub> dengan M, pertahankan sisa matriks, lalu jalankan kembali VAM + MODI untuk memperoleh biaya darurat pasti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Estimasi cepat awal: memaksa 100 ton dari P3 pindah dari K3 ke rute lain (&Delta;<sub>32</sub> = +4) mengisyaratkan kenaikan biaya di kisaran beberapa ratus ribu rupiah per minggu, sehingga kontrak cadangan ke P1&rarr;K2 layak dinegosiasikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ulang darurat penuh dengan c<sub>33</sub>=M menjadi latihan mandiri lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan makna marginal &Delta;<sub>ij</sub> Bab 8 dengan manajemen risiko rantai pasok di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan &Delta;<sub>32</sub> &times; 100 secara mentah tanpa mengecek apakah 100 ton masih berada dalam batas lintasan geser &theta; yang sah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir penghematan biaya angkut</h2></summary>

<p><strong>Catatan:</strong> Mengukur nilai ekonomi nyata dari optimasi rute distribusi dibanding rencana lama, sekaligus menguji kewajaran angka penghematan sebelum dibawa ke rapat manajemen.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan mutlak, persentase, dan nilai tahunan pada seluruh model utama buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun tabel penghematan biaya angkut yang akurat dari perbandingan rencana dasar terhadap rencana optimal (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model A Beras: 1.740 &minus; 1.390 = 350 ribu/periode (hemat 20,1% dari NW).</li>
    <li>Model B1 Pupuk: 1.155 &minus; 1.025 = 130 ribu/periode (hemat 11,3% dari NW).</li>
    <li>Model C Semen: 6.510 &minus; 5.850 = 660 ribu/minggu (hemat 10,1% dari NW).</li>
    <li>Model D Air Mineral: 19.050 &minus; 17.250 = 1.800 ribu/hari (hemat 9,4% dari NW).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan (%) = (Z<sub>dasar</sub> &minus; Z*) / Z<sub>dasar</sub> &times; 100%; penghematan tahunan = selisih per periode &times; frekuensi periode per tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan selalu dua hal pada setiap klaim penghematan: (1) apa rencana dasar pembandingnya, (2) berapa panjang satu periode (hari/minggu/bulan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika jadwal Model D Air Mineral (1.000 palet) dijalankan 300 hari kerja per tahun, penghematan Rp1.800.000/hari terhadap rencana NW setara Rp540.000.000/tahun; terhadap rencana Biaya Terkecil (hemat Rp350.000/hari), nilainya Rp105.000.000/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Penghematan riil di lapangan umumnya sedikit lebih rendah dari hitungan teoretis bila rencana lama sudah menggunakan intuisi Biaya Terkecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung perbandingan metode Bab 10 dengan pengambilan keputusan finansial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim penghematan terhadap metode Pojok Barat Laut sebagai penghematan pasti perusahaan padahal manajer lama biasanya sudah mendekati metode Biaya Terkecil.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah angka penghematan masuk akal dibandingkan rata-rata biaya angkut per satuan dan batas bawah tarif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendeteksi angka penghematan yang terlalu muluk akibat salah satu atau salah titik koma (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung biaya rata-rata per satuan optimal: Z* / total muatan.</li>
    <li>Pastikan biaya rata-rata optimal berada di antara tarif termurah dan tarif termahal pada matriks biaya.</li>
    <li>Bandingkan dengan batas bawah mutlak (mengalikan tiap permintaan kolom b<sub>j</sub> dengan tarif termurah di kolom tersebut).</li>
    <li>Selisih Z* terhadap batas bawah kolom menunjukkan biaya akibat keterbatasan kapasitas pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah ideal (tanpa batas kapasitas): LB = &Sigma;<sub>j</sub> b<sub>j</sub> &middot; min<sub>i</sub> c<sub>ij</sub> &le; Z*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat 2 langkah: cek LB &le; Z* &le; biaya rata-rata &times; total muatan, lalu konfirmasi skala nol pada rupiah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model C Semen: LB = 90(16)+110(12)+130(15)+70(14) = 1.440+1.320+1.950+980 = 5.690 ribu. Karena Z* = 5.850 ribu (selisih hanya 160 ribu di atas batas mustahil LB!), angka penghematan kita sangat wajar dan terbukti ketat.</p>
  <h4>Batas Cakupan</h4>
  <p>LB hanyalah alat uji kewajaran, bukan solusi layak karena mengabaikan batas kapasitas baris a<sub>i</sub>.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan rem pengaman finansial agar analis tidak mempresentasikan angka salah hitung ke direksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan penghematan 65% padahal seluruh tarif di tabel hanya berkisar antara Rp12.000 dan Rp22.000 per ton.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menimbang nilai optimasi terhadap biaya perubahan operasional (komunikasi sopir, kontrak ulang, perangkat lunak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyimpulkan apakah penghematan biaya angkut layak dikejar setelah dikurangi biaya implementasi (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung penghematan bersih tahunan = penghematan angkut tahunan &minus; biaya implementasi tahunan.</li>
    <li>Prioritaskan optimasi pada jaringan yang berjalan berulang setiap hari atau minggu (efek kumulatif besar).</li>
    <li>Untuk pengiriman satu kali bernilai kecil, heuristik VAM sering sudah cukup menguntungkan.</li>
    <li>Pertimbangkan juga manfaat non-biaya seperti berkurangnya jarak kosong truk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan kelayakan: terapkan jadwal baru hanya bila Penghematan Bersih &gt; 0 dengan margin risiko yang memadai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selisih biaya LC ke Optimal (misal Rp350.000/hari) dengan waktu kerja staf penjadwalan (misal 1 jam/hari).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model D Air Mineral, penghematan Rp105 juta/tahun dari LC (17.600) ke Optimal (17.250) jauh melampaui biaya pengadaan lembar kerja atau pelatihan singkat tim distribusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ROI kompleks beserta nilai waktu uang mengikuti kaidah Matematika Keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kesiapan pembaca menyusun rekomendasi bisnis di Bab 18D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan biaya transaksi peralihan vendor saat merekomendasikan perubahan total rute setiap minggu.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Memformat ringkasan penghematan biaya angkut dalam satu tabel ringkas untuk presentasi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendokumentasikan biaya dasar, biaya optimal, selisih, dan periode berlakunya secara transparan (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan: Nama Model, Satuan Periode, Z<sub>dasar</sub>, Z*, Selisih/Periode, Selisih (%), Proyeksi Tahunan.</li>
    <li>Tulis catatan kaki tentang asumsi hari kerja/tahun yang dipakai.</li>
    <li>Sebutkan batas bawah ideal (LB) sebagai bukti kewajaran.</li>
    <li>Pisahkan angka pasti (hasil solver) dari angka asumsi (jumlah minggu/tahun).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi tahunan bersifat bersyarat pada volume muatan dan tarif c<sub>ij</sub> yang konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan selalu kalimat asumsi volume dan tarif tetap di bawah tabel proyeksi tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan Model C Semen: vs NW hemat Rp660.000/minggu (10,1%) atau Rp34,32 juta/tahun (52 minggu); vs LC hemat Rp90.000/minggu (1,5%) atau Rp4,68 juta/tahun; LB = Rp5.690.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan laporan arus kas akuntansi perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lampiran langsung bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan per hari dan per minggu pada satu kolom proyeksi tahunan yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menaksir penghematan cepat</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan menghitung batas bawah LB dan selisih penghematan untuk Soal 12A dan Model A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memeriksa rentang penghematan potensial suatu tabel distribusi dalam waktu di bawah 2 menit (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model A Beras: LB = 50(8) + 60(6) + 40(10) = 400 + 360 + 400 = 1.160 ribu; Z* = 1.390 ribu (jarak kapasitas = 230 ribu).</li>
    <li>Soal 12A (3&times;3): LB = 25(5) + 20(4) + 30(3) = 125 + 80 + 90 = 295; Z* = 330 (jarak kapasitas = 35).</li>
    <li>Perhatikan: selisih Z* &minus; LB menunjukkan berapa rupiah yang masih bisa dihemat jika kapasitas pabrik boleh ditambah di titik termurah!</li>
    <li>Gunakan selisih tersebut sebagai panduan awal untuk Bab 16 (Keputusan gudang).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penalti kapasitas jaringan = Z* &minus; LB &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung LB kolom demi kolom, kurangkan dari Z*, dan tafsirkan pabrik mana yang paling ketat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A Beras, jika T1 mendapat pasokan murah dari P1 (8) semua, biayanya hanya 1.160 ribu; namun kapasitas P1 hanya 40 ton sehingga memaksa T1 membeli dari P2 (9). Selisih 230 ribu inilah nilai ekonomi kelangkaan kapasitas pabrik termurah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran nilai marginal tiap ton tambahan kapasitas secara presisi dibahas di Buku 18 (harga bayangan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung konseptual langsung menuju Bab 16 (keputusan lokasi dan kapasitas gudang).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih Z* &minus; LB sebagai kesalahan algoritma padahal hal itu disebabkan batas kapasitas pasokan pabrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Transportasi dan keputusan gudang</h2></summary>

<p><strong>Catatan:</strong> Memperlihatkan bagaimana model transportasi dipakai untuk mengevaluasi keputusan gudang: memilih pabrik mana yang menyimpan kelebihan stok, membandingkan opsi perluasan kapasitas, dan memahami gagasan gudang perantara (transshipment).</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan Model B1 Pupuk (surplus 20 ton) untuk memutuskan lokasi penyimpanan stok berlebih yang paling murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memanfaatkan kolom tujuan semu untuk memilih gudang/pabrik penyimpanan sisa stok secara objektif (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Model B1, kapasitas total (120 ton) melampaui permintaan (100 ton).</li>
    <li>Opsi 1 (NW awal): sisa 20 ton ditahan di P3 &rarr; biaya kirim 1.155 ribu.</li>
    <li>Opsi 2 (VAM awal): sisa 20 ton ditahan di P1 &rarr; biaya kirim 1.095 ribu.</li>
    <li>Opsi 3 (Optimal MODI): sisa 20 ton ditahan di P2 &rarr; biaya kirim 1.025 ribu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan keputusan lokasi sisa stok = selisih biaya kirim antara menahan stok di pabrik optimal vs. pabrik non-optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memutuskan lokasi penyimpanan hanya dari sisa ruang gudang kosong; jalankan model transportasi dengan tujuan semu terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menahan 20 ton sisa stok di P2 menghemat Rp130.000 dibanding menahannya di P3, dan Rp70.000 dibanding menahannya di P1, karena rute kirim P2 ke sebagian besar pasar paling mahal.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika biaya sewa/simpan per ton di tiap pabrik berbeda (misal h<sub>1</sub>=2, h<sub>2</sub>=3, h<sub>3</sub>=1), masukkan angka h<sub>i</sub> tersebut langsung ke kolom tujuan semu G5.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan kembali konsep tujuan semu Bab 3C menjadi keputusan strategis pergudangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menahan sisa stok di pabrik yang justru paling dekat dengan pasar karena menganggap gudangnya masih luas.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengecek dampak perubahan kapasitas atau biaya simpan diferensial pada tabel keputusan gudang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memverifikasi apakah pilihan gudang terbaik berubah ketika biaya simpan lokal ditambahkan (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika biaya simpan di P2 tiba-tiba jauh lebih mahal dari P1 (misal selisih &gt; 2 ribu/ton), lokasi sisa stok bisa bergeser.</li>
    <li>Uji sederhana: masukkan h<sub>i</sub> pada kolom dummy G5 dan jalankan ulang uji MODI.</li>
    <li>Periksa pula apakah kapasitas gudang lokal sanggup menampung 20 ton sisa.</li>
    <li>Catat total biaya gabungan (biaya angkut + biaya simpan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya total jaringan = &Sigma;<sub>j&le;n</sub> c<sub>ij</sub>x<sub>ij</sub> + &Sigma;<sub>i</sub> h<sub>i</sub> x<sub>i,dummy</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji minimal dua skenario biaya simpan (seragam vs. diferensial) sebelum mengunci kontrak gudang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model B1 dengan biaya simpan 0, seluruh 20 ton disimpan di P2. Dengan selisih indeks &Delta;<sub>15</sub> = +2 dan &Delta;<sub>35</sub> = +3, P2 tetap menang selama selisih biaya simpan P2 terhadap P1 tidak melebihi Rp2.000/ton.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis keputusan membuka atau menutup gudang baru dengan biaya tetap sewa (fixed-charge) berada di ranah Program Integer (Buku 21).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan indeks &Delta;<sub>ij</sub> Bab 8 dengan analisis ambang keputusan gudang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan biaya simpan tahunan langsung ke tarif angkut mingguan tanpa menyamakan periode waktunya.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan gagasan ringkas masalah transshipment (pengiriman lewat gudang perantara) sebagai perluasan alami tabel transportasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membedakan transportasi langsung dan transshipment serta kapan gudang perantara layak dipertimbangkan (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada transportasi langsung, barang hanya bergerak dari baris sumber ke kolom tujuan.</li>
    <li>Pada transshipment, satu gudang dapat bertindak ganda: menerima barang dari pabrik sekaligus mengirim ke pasar.</li>
    <li>Secara teknis, gudang perantara dimodelkan sebagai satu baris tambahan DAN satu kolom tambahan berkapasitas penyangga B = &Sigma;a<sub>i</sub>.</li>
    <li>Alokasi pengiriman lewat gudang hanya dipilih jika total dua kakinya lebih murah dari rute langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat rute lewat hub H: c<sub>i,H</sub> + c<sub>H,j</sub> &lt; c<sub>i,j</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model transportasi langsung terlebih dahulu sebagai tolok ukur; hanya tambah titik hub H bila terbukti ada pasangan rute yang lebih murah lewat H.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan Model A Beras, tidak ada gudang perantara sehingga semua 150 ton dikirim langsung. Jika suatu hub menawarkan tarif gabungan P3&rarr;H&rarr;T3 sebesar 12 (dibanding langsung 16), maka node transshipment layak dimodelkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi jaringan aliran biaya minimum (minimum-cost network flow) penuh berada di luar fokus buku pemula ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan pembaca ke aplikasi rantai pasok modern tanpa keluar dari batas cakupan Buku 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap model transshipment selalu lebih murah dari pengiriman langsung tanpa memperhitungkan biaya bongkar-muat ganda di hub.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan opsi gudang (misal Opsi A vs Opsi B) dalam satu lembar keputusan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendokumentasikan biaya angkut, lokasi stok sisa, dan rekomendasi gudang secara ringkas (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis parameter skenario yang dibandingkan (lokasi pabrik baru atau biaya simpan).</li>
    <li>Sajikan total biaya angkut Z*, biaya simpan, dan total gabungan.</li>
    <li>Sebutkan pabrik mana yang terbebani maksimal dan mana yang menyimpan sisa.</li>
    <li>Tulis satu kalimat keputusan tegas beserta syarat berlakunya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan gudang sah bila meminimumkan (Biaya Angkut Optimal + Biaya Simpan Lokal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel 3 kolom sederhana: Skenario | Biaya Gabungan | Catatan Operasional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skenario P2 simpan 20 ton (Z*=Rp1.025.000) vs Skenario P1 simpan 20 ton (Z=Rp1.095.000) vs Skenario P3 simpan 20 ton (Z=Rp1.155.000). Rekomendasi: simpan sisa di P2 (hemat Rp70.000&ndash;Rp130.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan investasi beli tanah/bangun gudang permanen di luar lingkup model linear satu periode ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi keputusan distribusi nyata pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih gudang hanya berdasarkan biaya angkut termurah satu kota tanpa menghitung dampak berantainya ke seluruh kota lain.</p>
  </details>

  <details>
  <summary><h3>E. Menghindari perangkap keputusan gudang parsial</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan risiko mengoptimalkan satu cabang gudang secara terpisah dari jaringan keseluruhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menjelaskan mengapa optimasi lokal per gudang sering menaikkan biaya total perusahaan (Vanderbei, 2001, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika manajer P1 hanya memikirkan rute termurah miliknya, ia akan mengambil pasar terbaik bagi P2 atau P3.</li>
    <li>Akibatnya, P2 atau P3 terpaksa memakai rute mahal sehingga total biaya perusahaan justru naik.</li>
    <li>Contoh nyata terlihat pada perbedaan Biaya Terkecil (1.480) dan Optimal (1.390) di Model A.</li>
    <li>Selalu selesaikan seluruh jaringan dalam satu tabel terpadu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip optimasi jaringan: min Z<sub>total</sub> &le; &Sigma; min Z<sub>lokal</sub> (umumnya lebih murah secara ketat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satukan seluruh permintaan pelanggan dan seluruh pasokan pabrik dalam satu matriks sebelum menerbitkan jadwal kirim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Model A, P1 sangat ingin mengirim 40 ton ke T2 (tarif 6) alih-alih 30 ton ke T3 (tarif 10). Namun keputusan optimal global membatasi P1&rarr;T2 hanya 10 ton agar P3 bisa mengirim 50 ton ke T2 (9) dan menghindari tarif 16 ke T3.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi insentif antar-manajer cabang berada di ranah manajemen operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci pesan strategis utama Buku 19 sebelum latihan gabungan di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan setiap kepala gudang memilih pelanggan termurahnya masing-masing dengan sistem 'siapa cepat dia dapat'.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan solusi awal dan uji</h2></summary>

<p><strong>Catatan:</strong> Melatih pembaca menjalankan seluruh alur penyelesaian transportasi dari nol hingga tuntas (baca data &rarr; seimbangkan &rarr; solusi awal &rarr; MODI &rarr; perbaikan &rarr; kesimpulan) secara mandiri tanpa melompati satu pun tahap.</p>

  <details>
  <summary><h3>A. Membaca soal</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak seluruh data dan syarat dari satu soal gabungan sebelum menyusun tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun daftar periksa persiapan soal gabungan dalam 1 menit (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi m sumber, n tujuan, satuan barang, dan satuan uang.</li>
    <li>Hitung total pasokan S dan total permintaan D; pastikan apakah perlu dummy.</li>
    <li>Periksa apakah ada rute terlarang (M) atau permintaan khusus metode awal (NW/LC/VAM).</li>
    <li>Tuliskan target jumlah sel basis: m + n &minus; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist pra-hitung: (m, n, S, D, dummy?, metode awal, |B| wajib).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah mengisi satu angka alokasi pun sebelum ketujuh unsur checklist tertulis di bagian atas lembar kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada latihan gabungan Model D Air Mineral (3 pabrik, 4 distributor): m=3, n=4, S=1.000 palet, D=1.000 palet, tanpa dummy, target |B|=6. Data tarif per palet (ribu rupiah): A1=(25,18,22,30), A2=(19,24,16,20), A3=(28,20,18,15).</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian laporan manajerial panjang Model D disajikan pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghimpun seluruh prosedur dari Bab 1 sampai Bab 9 ke dalam satu alur kerja terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengerjakan VAM tanpa mengecek bahwa S=D atau melewatkan satu permintaan distributor di kalimat akhir soal.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan alur lengkap NW &rarr; MODI &rarr; Perbaikan dan LC &rarr; MODI &rarr; Perbaikan pada Model D Air Mineral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengeksekusi solusi awal dan iterasi perbaikan pada tabel 3&times;4 hingga mencapai biaya minimum (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur 1 (NW): (1,1)=200, (1,2)=100, (2,2)=150, (2,3)=250, (3,3)=50, (3,4)=250 &rarr; Z = 19.050 ribu.</li>
    <li>Uji MODI (NW): u=[0,6,8], v=[25,18,10,7], sel masuk (2,1) dengan &Delta;<sub>21</sub> = 19&minus;(6+25) = &minus;12.</li>
    <li>Lintasan +(2,1)&minus;(2,2)[150]+(1,2)[100]&minus;(1,1)[200]: &theta;=150, sel keluar (2,2), biaya turun 150&times;12 = 1.800 ribu &rarr; Z = 17.250 ribu!</li>
    <li>Jalur 2 (LC): awal 17.600 ribu, sel masuk (3,3) (&Delta;=&minus;7), &theta;=50, turun 350 ribu &rarr; Z = 17.250 ribu!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil terpadu Model D: ketiga jalur (NW 1 iter, LC 1 iter, VAM 0 iter) bermuara pada biaya optimal yang sama Z* = 17.250 ribu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung rumus Z<sub>baru</sub> = Z<sub>lama</sub> + &theta; &middot; &Delta;<sub>masuk</sub> di tiap iterasi sebagai pengaman aritmatika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek rumus: NW 19.050 + 150(&minus;12) = 17.250 (cocok!); LC 17.600 + 50(&minus;7) = 17.250 (cocok!).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan bahwa pada jalur NW/LC ditemukan Optimal 1 (A1&rarr;D1=50), sedangkan VAM menemukan Optimal 2 (A1&rarr;D3=50); keduanya sama-sama optimal!</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan langsung fenomena solusi optimal alternatif Bab 8C dalam latihan terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Panik mengira hasil LC dan VAM bertentangan karena dua sel berbeda bernilai 50 padahal total biayanya sama persis 17.250.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Melakukan audit menyeluruh atas solusi akhir (margin, non-negativitas, |B|, u-v, dan seluruh &Delta;<sub>ij</sub>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu membuktikan secara tuntas bahwa solusi akhir benar-benar layak dan optimal (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji margin Optimal 1: baris (50+250=300, 150+250=400, 50+250=300); kolom (50+150=200, 250, 250+50=300, 250).</li>
    <li>Uji basis: 6 sel terisi = 3 + 4 &minus; 1.</li>
    <li>Uji MODI Optimal 1: u=[0,&minus;6,&minus;4], v=[25,18,22,19].</li>
    <li>Uji seluruh sel kosong: &Delta;<sub>13</sub>=0, &Delta;<sub>14</sub>=+11, &Delta;<sub>22</sub>=+12, &Delta;<sub>24</sub>=+7, &Delta;<sub>31</sub>=+7, &Delta;<sub>32</sub>=+6 (semua &ge; 0!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat lengkap bukti akhir: layak + |B|=m+n&minus;1 + &Sigma;c<sub>ij</sub>x<sub>ij</sub> cocok + seluruh &Delta;<sub>ij</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengecekan silang dengan batas bawah LB Model D: 200(19)+250(18)+300(16)+250(15) = 3.800+4.500+4.800+3.750 = 16.850 &le; 17.250 (wajar!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jarak Z* terhadap LB ideal hanya 400 ribu (2,4%). Hal ini menunjukkan rencana optimal sudah sangat dekat dengan batas fisik mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian formal perangkat lunak, namun cukup untuk audit manual bebas galat.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci kebiasaan audit Bab 11D sebelum masuk ke kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan satu sel kosong (misal (3,2)) yang ternyata masih bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum fleksibilitas pilihan rencana kirim bila terdapat solusi optimal alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memilih di antara dua rencana kirim berbiaya sama berdasarkan faktor praktis lapangan (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimal 1 menggunakan rute A1&rarr;D1 (50 palet) dan tidak memakai A1&rarr;D3.</li>
    <li>Optimal 2 (VAM) mengganti rute A1&rarr;D1 menjadi A1&rarr;D3 (50 palet), sehingga D1 cukup dipasok penuh oleh A2 (200 palet).</li>
    <li>Kedua jadwal memiliki biaya sama-sama Rp17.250.000.</li>
    <li>Manajer dapat memilih Optimal 2 jika menyukai pengiriman tunggal penuh (A2&rarr;D1=200) demi menyederhanakan administrasi surat jalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kombinasi cembung &lambda;x<sup>(1)</sup> + (1&minus;&lambda;)x<sup>(2)</sup> (0 &le; &lambda; &le; 1) juga menghasilkan biaya minimum Rp17.250.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menemukan &Delta;<sub>ij</sub> = 0, sajikan kedua jadwal alternatif beserta satu alasan operasional untuk memilih salah satunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Optimal 2 (VAM), tiga distributor (D1, D2, D4) masing-masing hanya menerima dari 1 pabrik tunggal (A2, A1, A3), membuat koordinasi gudang jauh lebih sederhana dibanding Optimal 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagian muatan pecahan dari kombinasi cembung (misal 25/25) hanya dipakai bila diperlukan untuk meratakan risiko pemasok.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil matematis Bab 17 langsung ke naskah kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan fakta keberadaan jadwal alternatif sehingga manajer mengira hanya ada satu rencana tunggal.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi kecepatan kerja mandiri</h3></summary>
  <p><strong>Catatan:</strong> Mengatur target waktu pengerjaan satu siklus soal gabungan 3&times;4 agar siap menghadapi ujian maupun kasus kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memecah pengerjaan soal gabungan ke dalam 4 blok waktu terukur (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menit 0&ndash;2: baca data, cek S=D, susun tabel biaya bersih.</li>
    <li>Menit 2&ndash;7: kerjakan solusi awal VAM lengkap dengan log penalti.</li>
    <li>Menit 7&ndash;11: hitung u, v, seluruh &Delta;<sub>ij</sub>, dan 1 perbaikan jika diperlukan.</li>
    <li>Menit 11&ndash;15: audit margin, hitung Z*, cek LB, dan tulis kesimpulan per pabrik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total target waktu untuk kisi 3&times;4 manual dengan VAM + MODI = 12 sampai 15 menit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pencatat waktu saat mengulang latihan Model C dan Model D untuk melihat bagian mana yang paling sering memakan waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika langkah penalti VAM memakan lebih dari 6 menit, biasakan melatih penulisan kolom penalti rapi seperti pada Bab 13E.</p>
  <h4>Batas Cakupan</h4>
  <p>Waktu aktual sangat bergantung pada tingkat latihan dan ukuran tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan mahasiswa menghadapi soal komprehensif ujian akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 10 menit di NW lalu tersisa waktu terlalu sempit untuk menyelesaikan 3 iterasi MODI.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengiriman air mineral</h2></summary>

<p><strong>Catatan:</strong> Kajian kasus penutup yang mengemas Model D Pengiriman Air Mineral (3 pabrik, 4 distributor, 1.000 palet/hari) secara utuh dari data lapangan hingga laporan manajemen siap kirim.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Memahami konteks operasional harian pabrik air mineral kemasan dalam satuan palet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memetakan kapasitas produksi harian, kuota distributor, dan struktur tarif armada ke dalam model transportasi (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga pabrik produksi: A1 = 300 palet/hari, A2 = 400 palet/hari, A3 = 300 palet/hari (total 1.000 palet/hari).</li>
    <li>Empat distributor regional: D1 = 200, D2 = 250, D3 = 300, D4 = 250 palet/hari (total 1.000 palet/hari).</li>
    <li>Tarif angkut per palet (ribu rupiah): A1=(25, 18, 22, 30), A2=(19, 24, 16, 20), A3=(28, 20, 18, 15).</li>
    <li>Kondisi operasi saat ini diasumsikan mengikuti pola mekanis NW dengan biaya Rp19.050.000/hari (atau LC Rp17.600.000/hari).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala jaringan harian: 12 rute potensial, 1.000 palet/hari, 300 hari operasi/tahun (300.000 palet/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan fakta yang diketahui (kapasitas, permintaan, tarif) dari asumsi kerja (300 hari operasi/tahun, tidak ada batas truk tunggal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek keseimbangan: 300 + 400 + 300 = 1.000 palet dan 200 + 250 + 300 + 250 = 1.000 palet. Tarif termurah per palet adalah Rp15.000 (A3&rarr;D4) dan termahal Rp30.000 (A1&rarr;D4).</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian kasus ini berfokus pada biaya angkut variabel dan tidak mencakup biaya listrik pabrik atau depresiasi gudang.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh teknik Buku 19 dalam satu skenario industri berulang berskala besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan asumsi hari kerja per tahun saat mengalikan penghematan harian menjadi proyeksi tahunan.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan penyelesaian lengkap berbasis VAM + MODI dan mengonfirmasi kedua jadwal optimal alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mendemonstrasikan langkah solusi akhir kajian kasus secara transparan dan dapat direplikasi (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalankan VAM: A2&rarr;D1=200 (19), A3&rarr;D4=250 (15), A2&rarr;D3=200 (16), A1&rarr;D2=250 (18), A3&rarr;D3=50 (18), A1&rarr;D3=50 (22).</li>
    <li>Hitung total biaya: 3.800 + 3.750 + 3.200 + 4.500 + 900 + 1.100 = 17.250 ribu rupiah/hari.</li>
    <li>Uji MODI (u=[0,&minus;6,&minus;4], v=[25,18,22,19]): seluruh &Delta;<sub>ij</sub> &ge; 0 (&Delta;<sub>11</sub>=0, &Delta;<sub>14</sub>=+11, &Delta;<sub>22</sub>=+12, &Delta;<sub>24</sub>=+7, &Delta;<sub>31</sub>=+7, &Delta;<sub>32</sub>=+6).</li>
    <li>Catat Optimal 1 (hasil NW/LC): A1&rarr;D1=50, A1&rarr;D2=250, A2&rarr;D1=150, A2&rarr;D3=250, A3&rarr;D3=50, A3&rarr;D4=250 (biaya sama: Rp17.250.000/hari).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya rata-rata optimal = Rp17.250/palet (hanya Rp400/palet di atas batas bawah ideal LB = Rp16.850/palet).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan pula bukti verifikasi batas bawah LB agar pembaca non-teknis yakin tidak ada rencana yang lebih murah lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penghematan harian yang dicapai: Rp1.800.000/hari (9,4%) dibanding pola NW (19.050), atau Rp350.000/hari (2,0%) dibanding pola LC (17.600).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperpanjang pembahasan dengan model pemrograman integer untuk ukuran truk; tetap berada dalam koridor LP transportasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung seluruh angka yang telah diverifikasi di Bab 17B dan 17C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil akhir tanpa menyertakan nilai &Delta;<sub>ij</sub> sebagai bukti bahwa rencana tersebut memang optimal.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan rekomendasi operasional final antara Optimal 1 dan Optimal 2 beserta dampak tahunannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu memilih satu rencana terbaik dan menguraikan dampak biaya serta kerapian administrasinya (Winston, 2004, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi utama: pilih Optimal 2 (VAM) karena D1, D2, dan D4 masing-masing dilayani satu pabrik tunggal.</li>
    <li>Jadwal harian per pabrik: A1 kirim 250 ke D2 &amp; 50 ke D3; A2 kirim 200 ke D1 &amp; 200 ke D3; A3 kirim 50 ke D3 &amp; 250 ke D4.</li>
    <li>Dampak biaya tahunan (300 hari kerja): hemat Rp540.000.000/tahun terhadap NW atau Rp105.000.000/tahun terhadap LC.</li>
    <li>Optimal 1 disimpan sebagai rencana cadangan siap pakai jika rute A1&rarr;D3 mengalami kendala jalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana Optimal 2 merampingkan arus pasokan distributor sambil mengunci biaya minimum absolut Rp5,175 miliar/tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kesimpulan dengan pola: (1) pilihan jadwal, (2) alasan operasional, (3) dampak rupiah per tahun, (4) opsi cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan satu pabrik melayani satu distributor penuh pada tiga wilayah, tim logistik mengurangi risiko keterlambatan gabungan dan mempermudah rekonsiliasi surat jalan harian.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekomendasi bergantung pada kestabilan tarif angkut dan kuota harian distributor.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan contoh nyata manfaat menemukan &Delta;<sub>11</sub> = 0 dalam pengambilan keputusan bisnis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebutkan angka Rp540 juta tanpa menjelaskan bahwa angka tersebut dihitung dari pembanding rencana mekanis NW (300 hari/tahun).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Menata seluruh hasil kajian ke dalam struktur laporan manajerial 1 halaman yang rapi dan siap diserahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menyusun laporan optimasi distribusi yang ringkas, padat data, dan mudah dibaca pimpinan (Hillier &amp; Lieberman, 2001, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: Ringkasan eksekutif (3 kalimat: masalah, biaya optimal Rp17,25 juta/hari, penghematan tahunan).</li>
    <li>Bagian 2: Tabel jadwal kirim harian per pabrik dan distributor.</li>
    <li>Bagian 3: Perbandingan biaya awal vs. optimal (NW, LC, VAM, LB ideal).</li>
    <li>Bagian 4: Risiko operasional dan rute cadangan (Optimal 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip laporan efektif: satu halaman inti untuk pengambil keputusan, perhitungan rinci ditaruh di lampiran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satuan rupiah seragam (juta rupiah/hari atau ribu rupiah/palet) agar tidak membingungkan pembaca.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kalimat pembuka: 'Dengan menyelaraskan ulang jadwal pengiriman 1.000 palet/hari dari 3 pabrik ke 4 distributor, perusahaan dapat mengunci biaya angkut harian di Rp17.250.000 (hemat Rp105 juta&ndash;Rp540 juta per tahun tergantung tolok ukur awal).'</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan format presentasi slide atau dasbor BI.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perjalanan belajar Buku 19 dengan keluaran profesional siap pakai di dunia kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh seluruh coretan u, v, dan penalti VAM di halaman pertama laporan manajemen sehingga inti rekomendasi tenggelam.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan seluruh metrik kunci dan pelajaran penting dari seluruh rangkaian Buku 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu mengecek kelengkapan arsip kasus dan merumuskan kesiapan menuju Buku 20 (Masalah Penugasan) (Taha, 2007, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik akhir Model D: 1.000 palet/hari, Z* = Rp17.250.000/hari, LB = Rp16.850.000/hari, 2 jadwal optimal alternatif.</li>
    <li>Kompetensi yang sudah tuntas: tabel transportasi, dummy, NW, LC, VAM, Batu Loncatan, MODI, perbaikan, audit kesalahan.</li>
    <li>Periksa bahwa seluruh tabel di laporan sudah mencantumkan satuan dan tanggal asumsi tarif.</li>
    <li>Transisi materi: bila pasokan dan permintaan seluruhnya bernilai tepat 1 (satu pekerja untuk satu tugas), masalahnya menjadi Masalah Penugasan di Buku 20.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan Buku 19 ke Buku 20: masalah penugasan murni adalah kasus khusus transportasi berukuran n&times;n dengan a<sub>i</sub> = 1 dan b<sub>j</sub> = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsipkan satu berkas ringkas berisi tabel data mentah, tabel solusi optimal, dan halaman laporan 1 lembar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat nanti di Buku 20 seluruh baris dan kolom bernilai 1, metode transportasi biasa menjadi sangat degenerat sehingga metode khusus (Hungaria) jauh lebih cepat dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjelaskan algoritma Hungaria di sini agar batas cakupan Buku 19 tetap terjaga rapi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup mulus dari Buku 19 menuju Buku 20 (Masalah Penugasan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap masalah penugasan 5&times;5 lebih mudah dikerjakan manual dengan MODI daripada metode Hungaria.</p>
  </details>

  <details>
  <summary><h3>F. Rencana evaluasi berkala dan transisi ke penugasan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan kapan model distribusi harus dihitung ulang ketika tarif bahan bakar atau permintaan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab ini, pembaca mampu menentukan pemicu evaluasi ulang tabel transportasi dan memetakan batas transisi menuju Buku 20 (Vanderbei, 2001, Bab 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemicu hitung ulang 1: tarif truk berubah signifikan pada salah satu rute utama (terutama bila melewati batas &Delta;<sub>ij</sub> terdekat).</li>
    <li>Pemicu hitung ulang 2: kuota distributor bergeser lebih dari beberapa persen sehingga neraca tak lagi seimbang.</li>
    <li>Pemicu hitung ulang 3: gangguan jalur yang memblokir rute aktif (lihat Bab 14F).</li>
    <li>Tinjauan bulanan disarankan untuk menjaga penghematan tetap konsisten sepanjang tahun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang perhatian awal pada Model D: rute kosong termurah kedua setelah alternatif 0 adalah A2&rarr;D4 (+7) dan A3&rarr;D2 (+6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat jadwal evaluasi singkat setiap awal bulan: perbarui tarif BBM/truk &rarr; cek keseimbangan &rarr; uji apakah seluruh &Delta;<sub>ij</sub> masih &ge; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama tarif rute non-basis seperti A1&rarr;D4 (&Delta;=+11) tidak turun lebih dari Rp11.000/palet, jadwal Optimal 2 yang telah dipilih dipastikan tetap optimal tanpa perlu dihitung ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk evaluasi perubahan parameter secara aljabar penuh, rujuk kembali analisis kepekaan di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 19 secara utuh dengan perspektif pemeliharaan keputusan jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan jadwal kirim lama berjalan selama dua tahun tanpa pernah memverifikasi ulang perubahan tarif tol dan bahan bakar.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ol>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2001). <em>Introduction to Operations Research</em> (ed. ke-7). McGraw-Hill. <a href="https://abdulkadir.blog.uma.ac.id/wp-content/uploads/sites/621/2020/01/Introduction-to-Operations-Research-Hillier-Lieberman.pdf">PDF</a></li>
<li>Taha, H. A. (2007). <em>Operations Research: An Introduction</em> (ed. ke-8). Pearson Prentice Hall. <a href="https://lalt.fecfau.unicamp.br/projects/wp-content/uploads/2020/livros/Pesquisa%20Operacional/Hamdy_A_Taha_2007_EN_Operations_Research_An_Introduction_8th_Ed.pdf">PDF</a></li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (ed. ke-4). Brooks/Cole (Cengage Learning).</li>
<li>Vanderbei, R. J. (2001). <em>Linear Programming: Foundations and Extensions</em> (ed. ke-2). Kluwer Academic Publishers.</li>
</ol>

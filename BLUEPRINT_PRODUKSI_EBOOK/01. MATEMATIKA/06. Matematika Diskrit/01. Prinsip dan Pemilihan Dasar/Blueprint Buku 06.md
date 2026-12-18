<h1>Prinsip Sarang Merpati</h1>

<h2>Daftar Bab Buku 06</h2>
<p><strong>Batas Cakupan:</strong> bentuk dasar prinsip sarang merpati (N &gt; k), generalisasi ceil(N/k) dan N = k(m - 1) + 1, pemilihan sarang yang tepat, penerapan pada bilangan (sisa bagi modulo), tanggal dan kalender, graf sederhana, barisan (jumlah parsial dan Erdős-Szekeres), dua syarat sekaligus (k = k_1 x k_2), kebalikan sarang merpati (N &lt; k dan floor(N/k)), kesalahan umum, latihan bertahap, soal cerita kepastian, pembuktian formal, taksiran minimal, gabungan sarang dan hitung, serta kajian kasus lemari arsip. Permutasi dan kombinasi dasar dibahas di Buku 03 hingga Buku 05.</p>
<ol>
<li>Bab 1: Gagasan sarang merpati</li>
<li>Bab 2: Bentuk dasar</li>
<li>Bab 3: Generalisasi sarang merpati</li>
<li>Bab 4: Memilih sarang yang tepat</li>
<li>Bab 5: Sarang merpati pada bilangan</li>
<li>Bab 6: Sarang merpati pada tanggal</li>
<li>Bab 7: Sarang merpati pada graf</li>
<li>Bab 8: Sarang merpati pada barisan</li>
<li>Bab 9: Sarang merpati dengan dua syarat</li>
<li>Bab 10: Kebalikan sarang merpati</li>
<li>Bab 11: Kesalahan umum sarang merpati</li>
<li>Bab 12: Latihan bentuk dasar</li>
<li>Bab 13: Latihan generalisasi</li>
<li>Bab 14: Soal cerita kepastian</li>
<li>Bab 15: Sarang merpati dan pembuktian</li>
<li>Bab 16: Menaksir jumlah minimal</li>
<li>Bab 17: Gabungan sarang dan hitung</li>
<li>Bab 18: Kajian kasus lemari arsip</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan sarang merpati</h2></summary>
<p><strong>Catatan:</strong> Bab 1 membangun intuisi kepastian bahwa ketika jumlah objek melebihi jumlah wadah (sarang), minimal ada satu wadah yang harus memuat lebih dari satu objek.</p>
<details>
<summary><h3>A. Objek lebih banyak dari sarang</h3></summary>
<p><strong>Catatan:</strong> Memahami syarat utama berlakunya prinsip sarang merpati: jumlah objek N secara tegas lebih besar dari jumlah sarang k (N &gt; k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan N dan k pada suatu situasi nyata lalu menyatakan apakah jaminan tumbukan pasti berlaku.</p>
<h4>Poin bahasan</h4><p>Identifikasi objek N; identifikasi wadah/sarang k; uji ketidaksamaan N &gt; k.</p>
<h4>Definisi &amp; notasi</h4><p>Jika N objek ditempatkan ke dalam k sarang dengan N &gt; k, maka pasti terdapat minimal satu sarang yang memuat sekurang-kurangnya 2 objek.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung total objek N; (2) hitung total sarang k; (3) periksa apakah N &gt; k; jika ya, simpulkan pasti ada sarang berisi &gt;= 2 objek.</p>
<h4>Contoh &amp; latihan</h4><p>Sebanyak 8 surat dimasukkan ke dalam 7 kotak surat (N = 8, k = 7). Karena 8 &gt; 7, pasti terdapat minimal satu kotak surat yang berisi sekurang-kurangnya 2 surat. Latihan: Jika 5 siswa memilih 1 dari 6 klub olahraga berbeda, apakah pasti ada klub yang memuat minimal 2 siswa? Kunci: Tidak pasti, karena N = 5 tidak lebih besar dari k = 6.</p>
<h4>Batas Cakupan</h4><p>Hanya menyimpulkan eksistensi ('minimal satu'), tidak menentukan sarang mana yang berisi lebih dari satu.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh terkecil dua sarang di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap N &gt;= k sudah cukup menjamin tumbukan, padahal untuk N = k setiap sarang bisa tepat berisi 1 objek.</p>
</details>
<details>
<summary><h3>B. Contoh dua sarang</h3></summary>
<p><strong>Catatan:</strong> Menguji prinsip sarang merpati pada kasus paling sederhana k = 2 sarang dan N = 3 objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan seluruh partisi penempatan 3 objek ke dalam 2 sarang untuk membuktikan kebenaran prinsip.</p>
<h4>Poin bahasan</h4><p>Enumerasi (3, 0), (2, 1), (1, 2), (0, 3); setiap kasus memuat nilai &gt;= 2.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk k = 2 dan N = 3, tidak ada pasangan bilangan bulat tak negatif (a, b) dengan a + b = 3 yang keduanya &lt;= 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan semua kemungkinan isi (sarang 1, sarang 2) lalu lingkari nilai terbesar pada tiap pasangan.</p>
<h4>Contoh &amp; latihan</h4><p>Menempatkan 3 koin ke dalam 2 saku (N = 3, k = 2) hanya memiliki pembagian (3, 0), (2, 1), (1, 2), atau (0, 3); semuanya memuat minimal 2 koin dalam satu saku. Latihan: Bagaimana pembagian 4 pena ke 2 kotak? Kunci: (4,0), (3,1), (2,2), (1,3), (0,4); setiap pembagian selalu memuat minimal 2 pena di satu kotak.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada k = 2 sarang.</p>
<h4>Keterkaitan</h4><p>Menyiapkan bukti langsung bagi kesimpulan pasti di Subbab C. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Mengira satu sarang selalu pasti berisi tepat 2 objek (bisa juga berisi 3 dan sarang lain 0).</p>
</details>
<details>
<summary><h3>C. Kesimpulan yang pasti</h3></summary>
<p><strong>Catatan:</strong> Menegaskan perbedaan pernyataan 'pasti ada' (eksistensi logis) dari pernyataan 'rata-rata' atau 'mungkin terjadi'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan kalimat kesimpulan prinsip sarang merpati secara presisi tanpa melebih-lebihkan klaim.</p>
<h4>Poin bahasan</h4><p>Penggunaan kata 'minimal satu sarang' dan 'sekurang-kurangnya 2 objek'.</p>
<h4>Definisi &amp; notasi</h4><p>Bukti dengan kontradiksi: andaikan setiap sarang berisi paling banyak 1 objek; maka total objek &lt;= k x 1 = k &lt; N (kontradiksi).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kalimat kesimpulan: 'Karena N &gt; k, pasti terdapat minimal satu [sarang] yang memuat minimal dua [objek].'</p>
<h4>Contoh &amp; latihan</h4><p>Dari 13 peserta lomba yang lahir dalam 12 bulan (N = 13, k = 12), pasti ada minimal satu bulan yang memuat minimal 2 peserta. Latihan: Bolehkah disimpulkan bahwa 'semua bulan pasti ada peserta'? Kunci: Tidak; seluruh 13 peserta bisa saja lahir pada bulan Januari saja.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada ketepatan kalimat kesimpulan matematis.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab B sebelum menilai kegunaan prinsip di Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan 'tepat satu sarang berisi 2' atau 'setiap sarang minimal berisi 1'.</p>
</details>
<details>
<summary><h3>D. Menilai kegunaan</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa prinsip sarang merpati sangat ampuh justru ketika tidak mungkin memeriksa seluruh kemungkinan satu per satu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa argumen eksistensi tanpa enumerasi sangat berguna pada himpunan besar.</p>
<h4>Poin bahasan</h4><p>Sifat non-konstruktif; aplikasi cepat pada jutaan penduduk atau paket data.</p>
<h4>Definisi &amp; notasi</h4><p>Argumen non-konstruktif membuktikan keberadaan objek tanpa menunjuk identitas spesifik objek tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu memeriksa seluruh data secara langsung dengan memeriksa cukup dua angka: N dan k.</p>
<h4>Contoh &amp; latihan</h4><p>Jika suatu kota berpenduduk 1.000.000 orang dan batas maksimum helai rambut kepala adalah 500.000, tanpa menghitung satu per satu pasti ada minimal 2 penduduk berjumlah rambut tepat sama (N = 1.000.000 &gt; k = 500.001). Latihan: Sebutkan satu kelemahan argumen non-konstruktif ini. Kunci: Prinsip tidak memberitahu siapa dua penduduk tersebut atau berapa jumlah rambut mereka.</p>
<h4>Batas Cakupan</h4><p>Menjelaskan cakupan dan keterbatasan metode non-konstruktif.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan identifikasi sarang Subbab E. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Berharap prinsip sarang merpati dapat menemukan nama atau lokasi objek yang sama.</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Melatih pembaca memisahkan mana yang berperan sebagai objek N dan mana yang berperan sebagai sarang k dalam teks soal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melabeli N dan k dengan benar pada 4 situasi berbeda tanpa tertukar.</p>
<h4>Poin bahasan</h4><p>Wadah/kategori = sarang (k); benda/individu yang dimasukkan = objek (N).</p>
<h4>Definisi &amp; notasi</h4><p>Aturan cepat: setiap objek masuk ke tepat satu sarang (fungsi f: Objek -&gt; Sarang).</p>
<h4>Rumus &amp; prosedur</h4><p>Cari kata benda yang berjumlah lebih banyak dan masuk ke dalam kategori berjumlah lebih sedikit.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam soal '8 pengunjung memilih 1 dari 5 meja kafe', objeknya pengunjung (N = 8) dan sarangnya meja kafe (k = 5); karena 8 &gt; 5, pasti ada meja berisi minimal 2 pengunjung. Latihan: Tentukan N dan k pada '10 novel diletakkan di 4 rak buku'. Kunci: Objek = 10 novel (N = 10), sarang = 4 rak (k = 4).</p>
<h4>Batas Cakupan</h4><p>Khusus pemetaan satu objek ke tepat satu sarang.</p>
<h4>Keterkaitan</h4><p>Memantapkan keterampilan inti Bab 1 sebelum verifikasi Subbab F. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menukar objek dengan sarang sehingga keliru melihat N &lt; k.</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Memastikan jumlah objek N dan jumlah kategori k dihitung eksak termasuk kategori bernilai nol bila ada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kasus batas seperti 'memiliki 0 helai rambut' atau 'sisa bagi 0'.</p>
<h4>Poin bahasan</h4><p>Hitung kardinalitas k termasuk elemen nol; cek N &gt; k sebelum menyimpulkan.</p>
<h4>Definisi &amp; notasi</h4><p>Banyak sisa pembagian modulo m adalah m (yaitu {0, 1, ..., m - 1}), bukan m - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan elemen terkecil dan terbesar dari kategori sarang, lalu hitung (maks - min + 1).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk sisa bagi dengan 5, sarangnya {0, 1, 2, 3, 4} (k = 5, bukan 4). Jadi dibutuhkan N = 6 bilangan agar pasti ada dua bersisa sama. Latihan: Berapa banyak sarang untuk digit terakhir bilangan bulat positif? Kunci: {0, 1, ..., 9}, yaitu k = 10 sarang.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 1 sebelum perumusan bentuk dasar n + 1 di Bab 2.</p>
<h4>Keterkaitan</h4><p>Mengantar langsung ke rumus bentuk dasar Bab 2. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Lupa memasukkan nilai 0 ke dalam jumlah sarang.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Bentuk dasar</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membakukan bentuk klasik prinsip sarang merpati: menempatkan n + 1 objek ke dalam n sarang pasti menghasilkan minimal satu sarang berisi sekurang-kurangnya 2 objek.</p>
<details>
<summary><h3>A. N tambah satu objek</h3></summary>
<p><strong>Catatan:</strong> Menentukan nilai minimum objek N_min = k + 1 untuk menjamin adanya minimal satu pasangan dalam satu sarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung batas ambang minimal k + 1 pada kasus terburuk (worst-case).</p>
<h4>Poin bahasan</h4><p>Strategi kasus terburuk: isi semua k sarang masing-masing 1 objek, lalu objek ke-(k+1) memaksa tumbukan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk menjamin minimal 2 objek sejenis dari k kategori, diperlukan paling sedikit N_min = k + 1 objek.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung k kategori berbeda, bayangkan Anda mengambil 1 objek dari tiap kategori tanpa pengulangan, lalu tambahkan 1.</p>
<h4>Contoh &amp; latihan</h4><p>Terdapat 4 jenis kartu remi (sekop, hati, wajik, keriting). Pada kasus terburuk, 4 kartu pertama berbeda jenis; kartu ke-5 pasti kembar jenis. Jadi N_min = 4 + 1 = 5 kartu. Latihan: Berapa minimal orang yang harus dikumpulkan agar pasti ada 2 orang lahir di hari yang sama dalam seminggu? Kunci: k = 7 hari -&gt; N_min = 7 + 1 = 8 orang.</p>
<h4>Batas Cakupan</h4><p>Khusus menjamin minimal 2 objek sama (bentuk dasar).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju contoh klasik kaus kaki di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengambil nilai acak yang jauh lebih besar dari k + 1 saat soal meminta jumlah 'minimum'.</p>
</details>
<details>
<summary><h3>B. Contoh pasangan kaus kaki</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan masalah klasik mengambil kaus kaki dalam gelap agar pasti memperoleh sepasang warna sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan N_min = k + 1 untuk berbagai banyak warna kaus kaki maupun sarung tangan.</p>
<h4>Poin bahasan</h4><p>k warna kaus kaki -&gt; k + 1 pengambilan menjamin 1 pasang warna sama.</p>
<h4>Definisi &amp; notasi</h4><p>Kaus kaki tidak membedakan kaki kiri dan kanan, sehingga sarangnya hanya warna (k sarang).</p>
<h4>Rumus &amp; prosedur</h4><p>Abaikan jumlah kaus kaki per warna (selama tiap warna &gt;= 2), lalu ambil k + 1 helai.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam laci gelap terdapat 10 kaus kaki hitam, 12 putih, dan 8 biru (k = 3 warna). Pengambilan terburuk 3 helai menghasilkan 1 hitam, 1 putih, 1 biru; helai ke-4 pasti berpasangan. Jadi cukup mengambil 4 helai! Latihan: Jika ada 5 warna kaus kaki di laci (tiap warna 10 helai), berapa minimal helai diambil agar pasti dapat 1 pasang sewarna? Kunci: 5 + 1 = 6 helai.</p>
<h4>Batas Cakupan</h4><p>Khusus kaus kaki tanpa beda kiri-kanan; sarung tangan kiri/kanan perlu perhatian lebih.</p>
<h4>Keterkaitan</h4><p>Menerapkan Subbab A pada soal paling terkenal sebelum cek Subbab C. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Mengalikan jumlah warna dengan jumlah kaus kaki lalu membagi 2.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi keoptimalan N_min = k + 1 dengan menunjukkan bahwa N = k masih bisa gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun contoh tandingan (counterexample) untuk N = k yang bebas tumbukan.</p>
<h4>Poin bahasan</h4><p>Bukti dua arah: (1) N = k + 1 selalu berhasil; (2) N = k ada skenario gagal.</p>
<h4>Definisi &amp; notasi</h4><p>Sebuah nilai N_min dinyatakan benar-benar minimal bila N_min - 1 memiliki contoh tandingan.</p>
<h4>Rumus &amp; prosedur</h4><p>Distribusikan N = k objek dengan tepat 1 objek di tiap sarang untuk membuktikan tumbukan belum terjamin.</p>
<h4>Contoh &amp; latihan</h4><p>Pada k = 4 jenis kartu, klaim 'N = 4 sudah cukup' gugur karena kita bisa menarik {As Sekop, As Hati, As Wajik, As Keriting} tanpa satu pun jenis kembar. Jadi N_min = 5 benar minimal. Latihan: Berikan contoh tandingan yang menggugurkan klaim '7 orang cukup agar pasti ada 2 orang lahir di hari yang sama'. Kunci: 7 orang tersebut lahir masing-masing pada Senin, Selasa, Rabu, Kamis, Jumat, Sabtu, dan Minggu.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pembuktian batas minimal yang tajam.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B sebelum simpulan Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Hanya membuktikan N_min berhasil tanpa menunjukkan bahwa N_min - 1 bisa gagal.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum bahwa soal 'jumlah minimal agar pasti' selalu diselesaikan lewat analisis kasus terburuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan argumen dua bagian: syarat cukup (N = k + 1) dan syarat perlu (N = k gagal).</p>
<h4>Poin bahasan</h4><p>Prinsip worst-case; pola 'isi rata 1 dulu, baru tambah 1'.</p>
<h4>Definisi &amp; notasi</h4><p>N_min = k + 1 berlaku universal untuk sembarang banyak sarang k &gt;= 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh sarang dapat terisi minimal 1 objek (cek ketersediaan stok tiap jenis).</p>
<h4>Contoh &amp; latihan</h4><p>Jika suatu laci berisi 5 warna kaus kaki, minimal 6 helai menjamin 1 pasang sewarna. Latihan: Bagaimana jika warna ke-5 hanya tersedia 1 helai (tidak bisa membentuk pasang), tetap saja berapa minimal diambil agar pasti ada 1 pasang sewarna? Kunci: Kasus terburuk ambil 1 dari tiap 5 warna (termasuk yang tunggal), lalu helai ke-6 pasti cocok dengan salah satu dari 4 warna lain -&gt; tetap 6 helai!</p>
<h4>Batas Cakupan</h4><p>Menekankan ketepatan analisis kasus terburuk.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan verifikasi jumlah objek Subbab E. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Mengurangi k karena salah satu jenis hanya berjumlah 1, padahal warna tunggal tetap dapat terambil di kasus terburuk.</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan cepat antara N_min = k + 1 dan total stok tersedia pada wadah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi soal yang mustahil (tidak cukup objek untuk memaksa tumbukan).</p>
<h4>Poin bahasan</h4><p>Uji kecukupan stok total N_total &gt;= k + 1.</p>
<h4>Definisi &amp; notasi</h4><p>Bila total seluruh objek yang ada di dunia soal &lt;= k, tidak ada jaminan tumbukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan stok semua warna/kategori dan bandingkan dengan k + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Kotak memuat 3 pensil berbeda warna (merah, biru, hijau; k = 3, stok total = 3). Mustahil menjamin 2 pensil sewarna. Latihan: Sebuah keranjang berisi 3 apel dan 3 jeruk (k = 2). Berapa minimal buah diambil agar pasti ada 2 buah sejenis? Kunci: 2 + 1 = 3 buah (stok 6 &gt;= 3, memungkinkan).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 2 sebelum generalisasi ceil(N/k) di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menghubungkan bentuk dasar (Bab 2) ke generalisasi (Bab 3). Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menjawab k + 1 tanpa memeriksa apakah stok total cukup.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Generalisasi sarang merpati</h2></summary>
<p><strong>Catatan:</strong> Bab 3 memperluas bentuk dasar ke bentuk umum: menempatkan N objek ke k sarang pasti menghasilkan minimal satu sarang berisi sekurang-kurangnya ceil(N/k) objek.</p>
<details>
<summary><h3>A. Batas atas tiap sarang</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa jika setiap sarang dibatasi paling banyak (r - 1) objek, total objek tidak dapat melampaui k(r - 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus fungsi langit-langit ceil(N/k) dari bukti kontradiksi.</p>
<h4>Poin bahasan</h4><p>Fungsi langit-langit (ceiling) ceil(x); batas atas tanpa tumbukan r: k(r - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Bila N objek ditempatkan dalam k sarang, minimal satu sarang berisi sekurang-kurangnya ceil(N/k) objek.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi N dengan k. Jika ada sisa (bukan bilangan bulat), bulatkan ke atas ke bilangan bulat berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Sebanyak 25 buku disusun ke dalam 6 rak (N = 25, k = 6). Karena 25 / 6 = 4,167, maka ceil(25 / 6) = 5; pasti ada minimal 1 rak yang memuat minimal 5 buku. Latihan: Hitung jaminan isi minimal untuk 30 siswa di 4 ruang kelas. Kunci: ceil(30 / 4) = ceil(7,5) = 8 siswa.</p>
<h4>Batas Cakupan</h4><p>Khusus pembulatan ke atas ceil(N/k) untuk N, k bilangan asli.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju contoh penentuan N_min pada Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pembulatan biasa (25/6 = 4,16 -&gt; 4) bukan langit-langit ceil(25/6) = 5.</p>
</details>
<details>
<summary><h3>B. Contoh k objek per sarang</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah objek minimum N_min = k(r - 1) + 1 agar pasti ada satu sarang berisi minimal r objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membalik rumus ceil(N/k) &gt;= r menjadi N_min = k(r - 1) + 1.</p>
<h4>Poin bahasan</h4><p>Kasus terburuk: tiap sarang diisi tepat r - 1 objek lalu ditambah 1 objek terakhir.</p>
<h4>Definisi &amp; notasi</h4><p>N_min untuk menjamin minimal r objek dalam satu sarang dari k sarang adalah k(r - 1) + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan 1 dari target r, kalikan dengan jumlah sarang k, lalu tambahkan 1.</p>
<h4>Contoh &amp; latihan</h4><p>Agar pasti ada minimal 4 orang lahir di bulan yang sama (r = 4, k = 12 bulan): pada kasus terburuk tiap bulan berisi 3 orang (12 x 3 = 36), sehingga orang ke-37 memaksa ada bulan berisi 4 orang. Jadi N_min = 37 orang. Latihan: Berapa minimal kartu ditarik dari 4 jenis kartu agar pasti ada 3 kartu sejenis? Kunci: 4(3 - 1) + 1 = 9 kartu.</p>
<h4>Batas Cakupan</h4><p>Semua sarang diasumsikan berkapasitas cukup untuk menerima r - 1 objek.</p>
<h4>Keterkaitan</h4><p>Menerapkan Subbab A dalam arah balik sebelum verifikasi Subbab C. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menghitung N_min = kr + 1 alih-alih k(r - 1) + 1.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memvalidasi hasil N_min = k(r - 1) + 1 dengan mengecek ceil(N_min / k) = r sekaligus ceil((N_min - 1) / k) = r - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan ketajaman batas N_min lewat substitusi langsung ke fungsi ceil.</p>
<h4>Poin bahasan</h4><p>Uji ganda: ceil(N_min / k) = r dan ceil((N_min - 1) / k) = r - 1.</p>
<h4>Definisi &amp; notasi</h4><p>Pada N = k(r - 1), pembagian habis memberi tepat r - 1 tanpa sisa; menambah 1 memaksa pembulatan naik ke r.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi N_min dan N_min - 1 ke ceil(N/k) untuk memastikan transisi tepat terjadi di N_min.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk k = 12, r = 4: N_min = 37 -&gt; ceil(37/12) = 4, sedangkan ceil(36/12) = 3 (terbukti tajam!). Latihan: Verifikasi k = 5, r = 3 dengan N_min = 11. Kunci: ceil(11/5) = 3 dan ceil(10/5) = 2 (tepat!).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi dua arah rumus generalisasi.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B sebelum simpulan Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Melewatkan cek N_min - 1 sehingga tidak sadar nilai yang didapat terlalu besar.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum kesetaraan kedua arah: 'mengetahui N dan k -&gt; cari r = ceil(N/k)' serta 'mengetahui k dan r -&gt; cari N_min = k(r-1)+1'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih arah rumus yang tepat sesuai besaran yang ditanyakan soal.</p>
<h4>Poin bahasan</h4><p>Dua mode soal PHP umum: mode-r (cari jaminan isi) dan mode-N (cari jumlah minimal).</p>
<h4>Definisi &amp; notasi</h4><p>Bila soal menyebut 'pasti ada minimal ... objek dalam satu wadah', gunakan mode-r; bila 'berapa paling sedikit ... harus diambil', gunakan mode-N.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar dua angka yang diketahui (N, k atau k, r), lalu jalankan rumus untuk besaran ketiga.</p>
<h4>Contoh &amp; latihan</h4><p>Mode-r: 100 orang, 12 bulan -&gt; ceil(100/12) = 9 orang. Mode-N: 12 bulan, target 9 orang -&gt; 12(8)+1 = 97 orang (jadi 100 orang memang cukup!). Latihan: Untuk 7 hari dan target 5 orang, hitung N_min. Kunci: 7(5 - 1) + 1 = 29 orang.</p>
<h4>Batas Cakupan</h4><p>Menyatukan kedua bentuk soal generalisasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan penulisan simpulan formal Subbab E. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Memakai N = kr saat N habis dibagi k sehingga meleset 1 ke atas.</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Menyusun kalimat kesimpulan baku untuk bentuk generalisasi beserta syarat domainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan bukti pendek 3 kalimat untuk setiap soal generalisasi PHP.</p>
<h4>Poin bahasan</h4><p>Template bukti: (1) Definisikan N objek dan k sarang; (2) Hitung ceil(N/k) atau k(r-1)+1; (3) Nyatakan jaminan eksistensi.</p>
<h4>Definisi &amp; notasi</h4><p>Bukti lengkap harus selalu menjelaskan alasan kontradiksinya bila diminta.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis: 'Andaikan tiap sarang memuat &lt;= r-1 objek, maka total &lt;= k(r-1) &lt; N, kontradiksi.'</p>
<h4>Contoh &amp; latihan</h4><p>Contoh tertulis: 'Dari 29 siswa (objek) yang tersebar di 7 hari lahir (sarang), karena ceil(29/7) = 5, pasti terdapat minimal satu hari lahir yang memuat sekurang-kurangnya 5 siswa.' Latihan: Tulis kalimat simpulan untuk 50 merpati di 8 sarang. Kunci: Karena ceil(50/8) = 7, pasti ada minimal satu sarang yang memuat minimal 7 merpati.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 3 sebelum strategi memilih sarang di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori generalisasi (Bab 3) ke pemodelan kreatif (Bab 4). Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menulis kata 'pasti' pada nilai pembulatan ke bawah floor(N/k) saat soal menanyakan jaminan minimal maksimum.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Memilih sarang yang tepat</h2></summary>
<p><strong>Catatan:</strong> Bab 4 melatih kreativitas merancang pengelompokan (sarang) ketika wadahnya tidak tertulis secara eksplisit dalam kalimat soal.</p>
<details>
<summary><h3>A. Menentukan pengelompokan</h3></summary>
<p><strong>Catatan:</strong> Mempelajari prinsip bahwa dua objek harus masuk sarang yang sama tepat ketika keduanya memenuhi sifat yang ingin dibuktikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang definisi sarang yang langsung memicu sifat target soal.</p>
<h4>Poin bahasan</h4><p>Pemetaan sifat target -&gt; label sarang; kelengkapan dan ketidaktumpangtindihan sarang.</p>
<h4>Definisi &amp; notasi</h4><p>Sarang yang baik membentuk partisi dari semesta objek: setiap objek masuk tepat satu sarang.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca kesimpulan yang harus dibuktikan ('dua bilangan berjumlah 10', 'dua orang sebulan'), lalu buat sarang yang merepresentasikan sifat itu.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk membuktikan dari 6 angka pada {1..10} ada dua yang berjumlah 11, buat k = 5 pasangan sarang: {1,10}, {2,9}, {3,8}, {4,7}, {5,6}. Latihan: Rancang sarang agar dari 5 bilangan dalam {1..8} ada dua yang berjumlah 9. Kunci: k = 4 sarang: {1,8}, {2,7}, {3,6}, {4,5}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perancangan sarang yang saling lepas dan menyeluruh.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju contoh bulan lahir di Subbab B. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Membuat sarang yang tumpang tindih sehingga satu objek tidak jelas harus masuk sarang mana.</p>
</details>
<details>
<summary><h3>B. Contoh bulan lahir</h3></summary>
<p><strong>Catatan:</strong> Menganalisis kasus bulan lahir (k = 12) termasuk penyesuaian bila dibatasi pada satu semester (k = 6) atau kuartal (k = 4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan jumlah sarang k sesuai rentang waktu yang diberikan soal.</p>
<h4>Poin bahasan</h4><p>12 bulan kalender; 6 bulan semester; 4 kuartal; 2 paruh tahun.</p>
<h4>Definisi &amp; notasi</h4><p>Perubahan definisi pengelompokan langsung mengubah nilai k dan ambang N_min.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan secara tepat apakah pengelompokan menggunakan bulan, musim/kuartal, atau paruh tahun.</p>
<h4>Contoh &amp; latihan</h4><p>Jika 15 siswa dikelompokkan berdasarkan bulan lahir (k = 12), pasti ada minimal 2 siswa sebulan (ceil(15/12) = 2). Jika dikelompokkan berdasarkan kuartal lahir (k = 4), pasti ada minimal ceil(15/4) = 4 siswa satu kuartal! Latihan: Berapa minimal siswa agar pasti ada 3 siswa lahir pada semester yang sama (k = 2)? Kunci: 2(3 - 1) + 1 = 5 siswa.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pengelompokan waktu kalender dasar.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan Subbab A sebelum verifikasi Subbab C. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Tetap memakai k = 12 saat soal menanyakan 'kuartal lahir yang sama'.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji apakah pengelompokan yang dirancang benar-benar mencakup seluruh objek tanpa satu pun tertinggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek syarat partisi: gabungan seluruh sarang sama dengan himpunan objek yang mungkin.</p>
<h4>Poin bahasan</h4><p>Uji kelengkapan sarang; uji ketidakadaan irisan antar-sarang.</p>
<h4>Definisi &amp; notasi</h4><p>Jika ada satu kemungkinan objek yang tidak memiliki sarang, maka k kurang 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan ukuran seluruh pasangan sarang; pastikan sama dengan ukuran himpunan semesta.</p>
<h4>Contoh &amp; latihan</h4><p>Pada {1..9}, pasangan berjumlah 10 adalah {1,9},{2,8},{3,7},{4,6} ditambah sarang tunggal {5} (total k = 5 sarang, 2+2+2+2+1 = 9!). Latihan: Jika seseorang hanya membuat 4 pasangan untuk {1..9} dan melupakan {5}, mengapa buktinya cacat? Kunci: Angka 5 tidak memiliki sarang sehingga bisa saja muncul tanpa pasangan.</p>
<h4>Batas Cakupan</h4><p>Khusus verifikasi desain sarang pasangan angka.</p>
<h4>Keterkaitan</h4><p>Menjaga akurasi Subbab A sebelum simpulan Subbab D. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Melupakan elemen tengah (seperti 5 pada {1..9}) saat membuat pasangan berjumlah genap.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa keberhasilan bukti PHP bergantung 80% pada kecerdasan memilih sarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merumuskan kriteria tiga syarat sarang ideal: saling lepas, lengkap, dan jumlahnya &lt; N.</p>
<h4>Poin bahasan</h4><p>Syarat sukses: |Sarang| = k &lt; N dan dua objek di sarang sama wajib memenuhi sifat yang diminta.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak ada satu cara tunggal; pilih definisi sarang dengan k sekecil mungkin yang masih cukup.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji: 'Jika dua objek jatuh di sarang ini, apakah kesimpulan soal langsung terbukti?'.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk membuktikan 2 dari 6 titik di segitiga sama sisi sisi 2 berjarak &lt;= 1, bagi segitiga menjadi 4 segitiga kecil sama sisi sisi 1 (k = 4 &lt; 6). Latihan: Mengapa membagi menjadi 4 segitiga kecil lebih bagus daripada 9 segitiga? Kunci: Karena dengan 6 titik kita membutuhkan k &lt;= 5 agar pasti ada tumbukan.</p>
<h4>Batas Cakupan</h4><p>Konseptual pemilihan sarang geometris dan kombinatoris.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan Subbab E. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Memilih pembagian terlalu halus sehingga k &gt;= N dan prinsip gagal bekerja.</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Melatih perancangan sarang pada 4 tipe masalah berbeda: pasangan jumlah, selisih, inisial nama, dan pembagian area.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi sarang yang sah untuk tiap tipe masalah.</p>
<h4>Poin bahasan</h4><p>26 huruf inisial; pasangan berjumlah tetap; pembagian persegi; digit terakhir.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin kecil k yang sah, semakin kuat batas yang dihasilkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis jawaban berformat: 'Sarang = ..., banyak sarang k = ..., objek = ..., N = ...'.</p>
<h4>Contoh &amp; latihan</h4><p>Soal inisial: 'Berapa minimal siswa agar pasti ada 2 siswa berhuruf depan nama sama?' Sarang = 26 huruf alfabet (k = 26); N_min = 27 siswa. Latihan: Tentukan sarang untuk membuktikan dari 5 titik dalam persegi bersisi 2 pasti ada 2 titik berjarak &lt;= akar(2). Kunci: Bagi persegi menjadi 4 persegi kecil bersisi 1 (diagonal akar(2)); k = 4, N = 5 &gt; 4.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada latihan perancangan sarang elementer.</p>
<h4>Keterkaitan</h4><p>Menguji penerapan Bab 4 sebelum pengecekan Subbab F. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengira diagonal persegi bersisi 1 adalah 1 (seharusnya akar(2)).</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Memastikan jumlah objek N selalu lebih besar daripada banyak sarang k yang baru dirancang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu segera menyadari bila desain sarang terlalu banyak sehingga N &lt;= k.</p>
<h4>Poin bahasan</h4><p>Uji cepat k &lt; N; koreksi desain sarang bila gagal.</p>
<h4>Definisi &amp; notasi</h4><p>Bila setelah dirancang ternyata k &gt;= N, perkecil k dengan menggabungkan kategori yang relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan k dan N sebelum menulis kesimpulan akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 10 titik pada persegi sisi 2, membagi jadi 16 persegi kecil gagal (10 &lt; 16); ubah menjadi 9 persegi kecil (k = 9 &lt; 10 -&gt; berhasil!). Latihan: Jika ada 8 bilangan bulat dan Anda ingin membuktikan 2 memiliki selisih habis dibagi 7, cek kecukupan N terhadap k. Kunci: Sarang sisa mod 7 berjumlah k = 7; karena N = 8 &gt; 7, terbukti!</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum masuk ke aplikasi bilangan bulat di Bab 5.</p>
<h4>Keterkaitan</h4><p>Membuka langsung Bab 5 (Sarang merpati pada bilangan). Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Tetap menulis kesimpulan tumbukan ketika N masih &lt;= k.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Sarang merpati pada bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab 5 menerapkan prinsip sarang merpati pada teori bilangan dasar menggunakan kelas residu modulo m, selisih kelipatan m, dan pasangan berjumlah tetap.</p>
<details>
<summary><h3>A. Membagi menurut sisa</h3></summary>
<p><strong>Catatan:</strong> Memahami penggunaan sisa pembagian bilangan bulat oleh m (kelas residu modulo m) sebagai sarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa dari m + 1 bilangan bulat sembarang, pasti ada dua yang selisihnya habis dibagi m.</p>
<h4>Poin bahasan</h4><p>Himpunan sisa modulo m: {0, 1, ..., m - 1} (k = m sarang); sifat a ≡ b (mod m) =&gt; m | (a - b).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap bilangan bulat a menghasilkan tepat satu sisa r = a mod m dalam {0, 1, ..., m - 1}.</p>
<h4>Rumus &amp; prosedur</h4><p>Petakan tiap bilangan ke sisanya saat dibagi m. Karena ada m sisa dan m + 1 bilangan, dua bilangan berbagi sisa r yang sama sehingga selisihnya kelipatan m.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil 6 bilangan bulat sembarang (m = 5, N = 6). Sisa pembagian oleh 5 berada di {0, 1, 2, 3, 4} (k = 5 sarang). Karena 6 &gt; 5, pasti ada dua bilangan bersisa sama, sehingga selisihnya habis dibagi 5. Latihan: Berapa minimal bilangan bulat harus dipilih agar pasti ada dua yang selisihnya habis dibagi 10? Kunci: k = 10 sisa -&gt; N_min = 11 bilangan.</p>
<h4>Batas Cakupan</h4><p>Khusus bilangan bulat dan pembagi bilangan asli m &gt;= 1.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju contoh bilangan bulat di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengira sisa pembagian hanya {1, ..., m - 1} sehingga menulis k = m - 1.</p>
</details>
<details>
<summary><h3>B. Contoh bilangan bulat</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan kasus konkret himpunan bagian bilangan bulat untuk selisih kelipatan dan pasangan berjumlah tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat kelipatan atau jumlah tetap pada himpunan {1, 2, ..., 2n}.</p>
<h4>Poin bahasan</h4><p>Contoh {1..10}: 6 angka dipilih -&gt; pasti ada 2 yang berjumlah 11, atau 2 yang saling berurutan (selisih 1).</p>
<h4>Definisi &amp; notasi</h4><p>Pasangan berurutan {1,2}, {3,4}, ..., {2n-1, 2n} membentuk n sarang yang menjamin selisih 1 bila n + 1 bilangan diambil.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dua skema sarang berbeda: skema pasangan berjumlah 2n+1 dan skema pasangan berurutan.</p>
<h4>Contoh &amp; latihan</h4><p>Dari {1, 2, ..., 10}, pilih 6 bilangan: buat 5 sarang berurutan {1,2}, {3,4}, {5,6}, {7,8}, {9,10}. Karena 6 &gt; 5, pasti ada satu pasangan berurutan yang keduanya terpilih (selisih tepat 1). Latihan: Gunakan sarang mod 4 untuk membuktikan dari 5 bilangan bulat ada 2 yang selisihnya habis dibagi 4. Kunci: Sarang {0, 1, 2, 3} (k = 4); karena 5 &gt; 4, dua bersisa sama -&gt; selisih habis dibagi 4.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada sifat modulo, jumlah tetap, dan pasangan berurutan.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab A sebelum verifikasi Subbab C. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan bilangan negatif saat mengambil sisa mod m (misalnya -1 mod 5 = 4, bukan -1).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bukti modulo dengan menunjukkan contoh tandingan dari tepat m bilangan yang seluruh sisanya berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun contoh gagal ketika jumlah bilangan dikurangi 1.</p>
<h4>Poin bahasan</h4><p>Contoh tandingan {0, 1, ..., m - 1} memiliki semua sisa berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Bila N = m, tidak ada dua bilangan dalam {0, 1, ..., m - 1} yang selisihnya habis dibagi m.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil persis himpunan m sisa lengkap sebagai contoh tandingan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk m = 7, himpunan {1, 2, 3, 4, 5, 6, 7} (7 bilangan) tidak memiliki dua bilangan yang selisihnya kelipatan 7. Jadi N_min = 8 benar tajam. Latihan: Berikan contoh tandingan berisi 4 bilangan yang tak memiliki pasangan berjumlah 9 dari {1..8}. Kunci: {1, 2, 3, 4} (satu dari tiap pasangan {1,8},{2,7},{3,6},{4,5}).</p>
<h4>Batas Cakupan</h4><p>Khusus validasi ketajaman batas pada sifat bilangan.</p>
<h4>Keterkaitan</h4><p>Menguji hasil Subbab B sebelum simpulan Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Memilih contoh tandingan yang kebetulan mengandung angka 0 dan 7 untuk m = 7.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan variasi penting: selisih dua bilangan dengan syarat ganjil-genap (mod 2) atau jumlah parsial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa dari 3 bilangan bulat pasti ada dua yang jumlahnya genap.</p>
<h4>Poin bahasan</h4><p>Paritas (mod 2): 2 sarang {genap, ganjil}. Dua bilangan se-paritas selalu berjumlah genap!</p>
<h4>Definisi &amp; notasi</h4><p>a + b genap jika dan hanya jika a ≡ b (mod 2).</p>
<h4>Rumus &amp; prosedur</h4><p>Petakan tiap bilangan ke paritasnya (genap/ganjil); gunakan k = 2 sarang.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil 3 bilangan bulat apa pun: karena hanya ada 2 paritas (genap, ganjil), pasti ada 2 yang sama paritasnya, dan jumlah kedua bilangan itu selalu genap! Latihan: Berapa minimal pasangan koordinat bulat (x, y) di bidang agar pasti ada 2 titik yang titik tengahnya juga berkoordinat bulat? Kunci: Paritas (x mod 2, y mod 2) punya 2 x 2 = 4 sarang -&gt; N_min = 5 titik.</p>
<h4>Batas Cakupan</h4><p>Pengantar dua syarat paritas (diperdalam di Bab 9).</p>
<h4>Keterkaitan</h4><p>Menutup inti Bab 5 sebelum cek jumlah objek Subbab E. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Mengira titik tengah dua titik bulat selalu bulat (hanya jika keduanya sama paritas pada x dan y).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada kekeliruan saat menghitung ukuran sarang pada bilangan ganjil vs genap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah jumlah pasangan simetris dari {1..M} tepat ceil(M/2).</p>
<h4>Poin bahasan</h4><p>Untuk {1..M}: bila M genap ada M/2 pasangan; bila M ganjil ada (M-1)/2 pasangan + 1 tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah sarang pasangan pada {1..M} adalah ceil(M/2).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu uji M = 4 (k = 2) dan M = 5 (k = 3) agar tidak salah rumus.</p>
<h4>Contoh &amp; latihan</h4><p>Pada {1..11}, pasangan berjumlah 12 adalah {1,11},{2,10},{3,9},{4,8},{5,7}, ditambah {6} -&gt; k = 6 = ceil(11/2). Latihan: Berapa sarang pasangan berjumlah 14 pada {1..13}? Kunci: ceil(13/2) = 7 sarang.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 5 sebelum aplikasi kalender dan tanggal di Bab 6.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 (Sarang merpati pada tanggal). Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Membulatkan ke bawah floor(11/2) = 5 sehingga menghilangkan elemen tengah 6.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Sarang merpati pada tanggal</h2></summary>
<p><strong>Catatan:</strong> Bab 6 menerapkan prinsip sarang merpati pada wadah waktu nyata: hari dalam sepekan (k = 7), bulan (k = 12), tanggal (k = 31), dan hari dalam setahun (k = 365/366).</p>
<details>
<summary><h3>A. Contoh hari dalam satu tahun</h3></summary>
<p><strong>Catatan:</strong> Menerapkan jumlah hari dalam setahun (k = 365 biasa, k = 366 kabisat) untuk menjamin kesamaan tanggal lahir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih k = 366 ketika tahun kabisat (29 Februari) tidak dikecualikan.</p>
<h4>Poin bahasan</h4><p>k = 366 hari (aman termasuk tahun kabisat); N_min = 367 orang untuk 2 orang setanggal.</p>
<h4>Definisi &amp; notasi</h4><p>Jika soal tidak membatasi 'bukan tahun kabisat', selalu gunakan k = 366 agar jaminan berlaku mutlak.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 366(r - 1) + 1 untuk menjamin minimal r orang memiliki tanggal lahir sama.</p>
<h4>Contoh &amp; latihan</h4><p>Berapa minimal orang dalam satu gedung agar pasti ada 2 orang berulang tahun di tanggal yang sama (termasuk 29 Februari)? Dengan k = 366, N_min = 366 + 1 = 367 orang. Latihan: Jika 733 orang berkumpul, berapa minimal orang yang pasti berulang tahun di tanggal yang sama? Kunci: ceil(733 / 366) = ceil(2,0027) = 3 orang.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kepastian 100% (bukan peluang paradoks ulang tahun 50% pada 23 orang).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju verifikasi Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Tertukar dengan paradoks ulang tahun probabilitas (23 orang) yang hanya berpeluang ~50%, bukan pasti 100%.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi ambang jumlah orang pada wadah hari sepekan (k = 7), bulan (k = 12), dan tanggal sebulan (k = 31).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung N_min secara akurat untuk berbagai satuan kalender.</p>
<h4>Poin bahasan</h4><p>k = 7 hari; k = 12 bulan; k = 31 tanggal dalam sebulan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk target r orang: N_min(hari)=7(r-1)+1, N_min(bulan)=12(r-1)+1, N_min(tanggal)=31(r-1)+1.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi satuan waktu di soal (hari, tanggal, bulan, atau hari-setahun) lalu terapkan rumus generalisasi.</p>
<h4>Contoh &amp; latihan</h4><p>Agar pasti ada 3 orang lahir pada bulan yang sama: N_min = 12(3 - 1) + 1 = 25 orang. Cek balik: ceil(25/12) = 3 dan ceil(24/12) = 2 (tepat!). Latihan: Berapa minimal pengunjung agar pasti ada 4 orang datang pada hari yang sama dalam seminggu (k = 7)? Kunci: 7(4 - 1) + 1 = 22 pengunjung.</p>
<h4>Batas Cakupan</h4><p>Hanya membandingkan satu atribut waktu per soal.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab A sebelum simpulan Subbab C. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan k = 30 tanggal padahal ada bulan dengan 31 hari (seperti Januari dan Agustus).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Membedakan pertanyaan 'jumlah orang minimum untuk kepastian' dari 'kemungkinan rata-rata'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa 365 orang belum cukup untuk menjamin kesamaan tanggal lahir.</p>
<h4>Poin bahasan</h4><p>Uji kasus gagal: 365 orang lahir di 365 hari berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Meskipun 29 Februari jarang terjadi, secara logis ia tetap merupakan 1 sarang yang sah.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan asumsi tahun kabisat (366 hari) vs non-kabisat (365 hari) pada kesimpulan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila soal menyatakan 'semua lahir pada tahun 2023 (bukan kabisat)', maka k = 365 dan N_min = 366. Jika tahun lahir bebas, gunakan k = 366 dan N_min = 367. Latihan: Untuk 366 orang dengan tahun lahir bebas, apakah pasti ada 2 yang berulang tahun sama? Kunci: Belum pasti; bisa saja masing-masing menempati 366 tanggal berbeda (termasuk 29 Februari).</p>
<h4>Batas Cakupan</h4><p>Menekankan ketepatan asumsi kalender.</p>
<h4>Keterkaitan</h4><p>Menyiapkan penulisan rapi Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan 29 Februari tanpa menulis asumsi 'bukan tahun kabisat'.</p>
</details>
<details>
<summary><h3>D. Menuliskan rapi</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel ringkas acuan kalender PHP untuk r = 2, 3, 4 orang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan pembuktian tanggal lahir dalam format terstruktur (Objek, Sarang, Perhitungan, Kesimpulan).</p>
<h4>Poin bahasan</h4><p>Format 4 baris pembuktian kalender.</p>
<h4>Definisi &amp; notasi</h4><p>Tabel r = 2: k=7 -&gt; 8; k=12 -&gt; 13; k=31 -&gt; 32; k=366 -&gt; 367.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi baris r = 3 dan r = 4 dengan rumus k(r - 1) + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Baris r = 3: k=7 -&gt; 15; k=12 -&gt; 25; k=31 -&gt; 63; k=366 -&gt; 733. Latihan: Lengkapi nilai N_min untuk r = 4 pada k = 7 dan k = 12. Kunci: k=7 -&gt; 22; k=12 -&gt; 37.</p>
<h4>Batas Cakupan</h4><p>Menekankan kerapian tabel dan bukti tertulis.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab C menuju penutup Bab 6 di Subbab E. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menulis N_min = 366 x 2 = 732 alih-alih 733 untuk r = 3.</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Merangkum bahwa wadah waktu kalender bekerja persis sama seperti wadah abstrak lainnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan pengelompokan tanggal ke soal penjadwalan (misalnya tanggal jatuh tempo atau hari piket).</p>
<h4>Poin bahasan</h4><p>Transisi dari tanggal lahir ke jadwal acara/kerja berulang.</p>
<h4>Definisi &amp; notasi</h4><p>Sebanyak N tugas dalam 7 hari kerja selalu membebani minimal satu hari dengan ceil(N/7) tugas.</p>
<h4>Rumus &amp; prosedur</h4><p>Definisikan objek sebagai tugas dan sarang sebagai hari kalender yang tersedia.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang siswa memiliki 18 tugas dalam 5 hari sekolah (Senin-Jumat): pasti ada minimal 1 hari dengan ceil(18/5) = 4 tugas. Latihan: Jika ada 50 jadwal rapat dalam 12 bulan, berapa minimal rapat pada bulan terpadat? Kunci: ceil(50/12) = 5 rapat.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum aplikasi teori graf di Bab 7.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 (Sarang merpati pada graf). Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangi akhir pekan ketika soal hanya menyebut 'hari kerja Senin-Jumat' (k = 5).</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Sarang merpati pada graf</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membuktikan teorema klasik teori graf: setiap graf sederhana dengan n &gt;= 2 simpul pasti memiliki minimal dua simpul yang berderajat sama.</p>
<details>
<summary><h3>A. Derajat simpul sebagai sarang</h3></summary>
<p><strong>Catatan:</strong> Memahami definisi graf sederhana G = (V, E) dan derajat simpul deg(v) sebagai label sarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa kemungkinan derajat pada graf berorder n berada di himpunan {0, 1, ..., n - 1}.</p>
<h4>Poin bahasan</h4><p>Graf sederhana (tanpa loop dan tanpa sisi ganda); derajat 0 (terisolasi) sampai n - 1 (terhubung ke semua simpul lain).</p>
<h4>Definisi &amp; notasi</h4><p>Pada graf sederhana G = (V, E) dengan |V| = n &gt;= 2, setiap simpul v memiliki derajat deg(v) in {0, 1, ..., n - 1}.</p>
<h4>Rumus &amp; prosedur</h4><p>Amati bahwa simpul berderajat 0 (tak berteman dengan siapa pun) dan simpul berderajat n - 1 (berteman dengan semua) tidak mungkin ada bersama-sama!</p>
<h4>Contoh &amp; latihan</h4><p>Pada pesta 6 orang (n = 6), seseorang tidak mungkin tidak kenal siapa pun (derajat 0) sekaligus ada orang lain yang mengenal semua 5 orang lainnya (derajat 5). Jadi sarang efektifnya hanya {0..4} atau {1..5}, yaitu k = 5 sarang. Latihan: Jika ada 10 simpul pada graf sederhana, berapa maksimum jumlah sarang derajat yang mungkin terisi sekaligus? Kunci: n - 1 = 9 sarang.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk graf sederhana tanpa sisi ganda atau loop.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju contoh graf kecil di Subbab B. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menghitung k = n sarang karena tidak menyadari derajat 0 dan n - 1 saling meniadakan.</p>
</details>
<details>
<summary><h3>B. Contoh graf kecil</h3></summary>
<p><strong>Catatan:</strong> Menguji teorema derajat sama pada graf sederhana berukuran kecil n = 2, 3, dan 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggambar semua derajat simpul pada graf n = 3 dan n = 4 untuk membuktikan selalu ada pasangan kembar.</p>
<h4>Poin bahasan</h4><p>n = 2: (0,0) atau (1,1). n = 3: (0,0,0), (0,1,1), (1,1,2), (2,2,2).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap n &gt;= 2, jumlah simpul N = n selalu lebih besar dari jumlah sarang derajat efektif k = n - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar graf sederhana dengan n simpul, catat derajat tiap simpul, lalu tunjukkan minimal ada satu nilai derajat muncul &gt;= 2 kali.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 4: coba buat graf dengan semua derajat berbeda {0, 1, 2, 3}. Mustahil! Simpul berderajat 3 harus terhubung ke simpul berderajat 0, kontradiksi. Contoh nyata (jalur P4): derajatnya (1, 2, 2, 1) -&gt; dua simpul berderajat 1 dan dua berderajat 2! Latihan: Tentukan barisan derajat graf bintang K_{1, 3} (4 simpul) dan tunjukkan pasangan yang sama. Kunci: Derajatnya (3, 1, 1, 1); tiga simpul berderajat 1.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada graf kecil n &lt;= 5 untuk enumerasi visual.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan Subbab A sebelum verifikasi Subbab C. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menambahkan loop pada satu simpul untuk memaksakan semua derajat berbeda (melanggar syarat graf sederhana).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus mengapa teorema ini gagal pada n = 1 dan pada multigraf (mengizinkan sisi ganda).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memberi contoh tandingan multigraf dengan 3 simpul yang seluruh derajatnya berbeda.</p>
<h4>Poin bahasan</h4><p>Multigraf n = 3: derajat {0, 1, 2}? Tetap tak mungkin tanpa loop, tetapi {1, 2, 3} mungkin dengan sisi ganda!</p>
<h4>Definisi &amp; notasi</h4><p>Pada graf berorder n = 1 hanya ada 1 simpul sehingga tidak mungkin ada 'dua simpul berderajat sama'.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dua syarat wajib teorema: (1) graf sederhana, dan (2) n &gt;= 2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh tandingan multigraf 3 simpul: hubungkan A-B dengan 2 sisi dan B-C dengan 1 sisi; derajatnya deg(A)=2, deg(B)=3, deg(C)=1 (semuanya berbeda!). Latihan: Mengapa contoh A-B (2 sisi) dan B-C (1 sisi) bukan graf sederhana? Kunci: Karena terdapat sisi ganda antara simpul A dan B.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas berlakunya teorema derajat sama.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B sebelum simpulan Subbab D. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap teorema derajat sama tetap berlaku untuk multigraf.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun bukti formal 4 kalimat teorema derajat sama (juga dikenal sebagai masalah jabat tangan pesta).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan bukti lengkap berbasis dua kasus saling lepas (ada simpul derajat 0 vs tidak ada).</p>
<h4>Poin bahasan</h4><p>Kasus 1: tidak ada simpul berderajat 0 -&gt; sarang {1..n-1} (k = n-1). Kasus 2: ada simpul berderajat 0 -&gt; sarang {0..n-2} (k = n-1).</p>
<h4>Definisi &amp; notasi</h4><p>Pada kedua kasus, N = n objek dimasukkan ke k = n - 1 sarang, sehingga pasti ada 2 simpul berderajat sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis pemisahan kasus secara eksplisit sebelum menerapkan prinsip sarang merpati.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam sebuah pesta dengan n &gt;= 2 tamu, pasti ada minimal dua tamu yang memiliki jumlah kenalan sama di pesta itu (asumsi hubungan saling mengenal bersifat simetris). Latihan: Mengapa hubungan 'saling mengenal' wajib simetris agar model graf tak berarah berlaku? Kunci: Karena jika A mengenal B tetapi B tidak mengenal A, diperlukan graf berarah (di mana derajat masuk/keluar bisa berbeda).</p>
<h4>Batas Cakupan</h4><p>Khusus graf tak berarah sederhana.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan Subbab E. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Langsung berkata 'ada n-1 sarang' tanpa membuktikan Kasus 1 dan Kasus 2.</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Melatih variasi aplikasi PHP pada graf: pewarnaan sisi segitiga (K6 Ramsey dasar) dan pencocokan graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan sarang merpati pada simpul K6 yang sisinya diwarnai 2 warna.</p>
<h4>Poin bahasan</h4><p>Simpul v pada K6 punya 5 sisi insiden; 2 warna -&gt; ceil(5/2) = 3 sisi sewarna!</p>
<h4>Definisi &amp; notasi</h4><p>Pada setiap pesta 6 orang, pasti ada 3 orang saling kenal ATAU 3 orang saling tidak kenal (R(3,3) = 6).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih 1 simpul v, jadikan 5 sisi keluar dari v sebagai objek (N = 5) dan 2 warna sebagai sarang (k = 2).</p>
<h4>Contoh &amp; latihan</h4><p>Tiga sisi sewarna (katakan merah) dari v menuju A, B, C. Bila salah satu sisi segitiga ABC merah -&gt; terbentuk segitiga merah dengan v. Bila ketiga sisi ABC biru -&gt; segitiga ABC biru! Latihan: Mengapa N = 5 simpul (K5) belum cukup menjamin segitiga sewarna? Kunci: Pada K5 tiap simpul punya 4 sisi, sehingga bisa dibagi rata 2 merah dan 2 biru (contoh tandingan: segilima merah dan bintang dalam biru).</p>
<h4>Batas Cakupan</h4><p>Pengantar singkat R(3,3) = 6 tanpa teori Ramsey umum.</p>
<h4>Keterkaitan</h4><p>Memperkaya aplikasi graf Bab 7 sebelum pengecekan Subbab F. Sumber: Brualdi (2010), §3.3.</p>
<h4>Kesalahan umum</h4><p>Menyamakan N = 6 simpul dengan N = 5 sisi yang keluar dari satu simpul.</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Memastikan perbedaan jumlah simpul n, jumlah sisi C(n, 2), dan derajat simpul n - 1 pada graf lengkap K_n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kecocokan antara N dan k dalam argumen graf.</p>
<h4>Poin bahasan</h4><p>Di K_n: banyak simpul = n, derajat tiap simpul = n - 1, banyak sisi = n(n - 1)/2.</p>
<h4>Definisi &amp; notasi</h4><p>Jangan mencampur N = n simpul dengan N = n - 1 sisi keluar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan tegas: 'Objek = ... (N = ...); Sarang = ... (k = ...)'.</p>
<h4>Contoh &amp; latihan</h4><p>Pada argumen K6 (Subbab E), objeknya adalah 5 sisi keluar dari satu simpul (N = 5, bukan 6 atau 15!). Latihan: Jika K_n sisinya diwarnai 3 warna, berapa minimal n agar dari satu simpul pasti keluar minimal 3 sisi sewarna? Kunci: Butuh derajat n - 1 &gt;= 3(3 - 1) + 1 = 7 -&gt; n &gt;= 8.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum aplikasi barisan bilangan di Bab 8.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 (Sarang merpati pada barisan). Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan n = 7 pada K_n 3 warna (derajatnya baru 6 sehingga bisa 2-2-2 tiap warna).</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Sarang merpati pada barisan</h2></summary>
<p><strong>Catatan:</strong> Bab 8 menerapkan sarang merpati pada barisan bilangan a_1, a_2, ..., a_n melalui jumlah parsial modulo n serta teorema subbarisan monoton (Erdős-Szekeres).</p>
<details>
<summary><h3>A. Dua suku berbagi sifat</h3></summary>
<p><strong>Catatan:</strong> Memahami penggunaan jumlah parsial S_k = a_1 + ... + a_k (modulo n) untuk menemukan subbarisan berurutan yang habis dibagi n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa dari n bilangan bulat sembarang, pasti ada subbarisan berurutan tidak kosong yang jumlahnya kelipatan n.</p>
<h4>Poin bahasan</h4><p>Jumlah parsial S_1, S_2, ..., S_n; sisa modulo n; selisih S_j - S_i = a_{i+1} + ... + a_j.</p>
<h4>Definisi &amp; notasi</h4><p>Jika ada S_k ≡ 0 (mod n), selesai. Jika tidak ada, n jumlah parsial jatuh ke (n - 1) sarang sisa {1..n-1}, sehingga ada S_i ≡ S_j (mod n) dengan i &lt; j.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun S_1..S_n, periksa apakah ada yang habis dibagi n; jika tidak, cari dua S_i, S_j bersisa sama dan kurangkan.</p>
<h4>Contoh &amp; latihan</h4><p>Barisan n = 5: (2, 7, 1, 4, 3). Jumlah parsial: S_1=2, S_2=9, S_3=10 (habis dibagi 5!). Selesai: subbarisan (2, 7, 1) berjumlah 10 kelipatan 5. Latihan: Cari subbarisan berurutan habis dibagi 4 pada barisan (3, 3, 2, 1). Kunci: S_1=3, S_2=6, S_3=8 (habis dibagi 4!); subbarisan (3, 3, 2) berjumlah 8.</p>
<h4>Batas Cakupan</h4><p>Khusus barisan n bilangan bulat dengan target habis dibagi n.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju contoh barisan monoton di Subbab B. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Lupa kasus khusus ketika salah satu jumlah parsial S_k sudah langsung bersisa 0 mod n.</p>
</details>
<details>
<summary><h3>B. Contoh barisan</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan teorema Erdős-Szekeres: setiap barisan berisi mn + 1 bilangan real berbeda memuat subbarisan naik panjang m + 1 atau turun panjang n + 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memberi label (u_k, d_k) panjang subbarisan naik dan turun terpanjang yang berakhir di suku a_k.</p>
<h4>Poin bahasan</h4><p>Pasangan label (u_k, d_k) sebagai sarang; nilai berbeda untuk setiap k.</p>
<h4>Definisi &amp; notasi</h4><p>Jika tidak ada subbarisan naik panjang m + 1 maupun turun panjang n + 1, maka 1 &lt;= u_k &lt;= m dan 1 &lt;= d_k &lt;= n (hanya mn sarang!).</p>
<h4>Rumus &amp; prosedur</h4><p>Karena ada mn + 1 suku dan hanya mn pasangan (u_k, d_k), pasti ada i &lt; j dengan (u_i, d_i) = (u_j, d_j); namun hal itu mustahil!</p>
<h4>Contoh &amp; latihan</h4><p>Pada barisan m = 2, n = 2 (panjang 2x2+1 = 5): (3, 1, 4, 2, 5) memuat subbarisan naik panjang 3, yaitu (1, 2, 5) atau (1, 4, 5). Latihan: Berapa panjang minimum barisan bilangan berbeda untuk menjamin subbarisan naik panjang 4 atau turun panjang 4? Kunci: m = 3, n = 3 -&gt; 3 x 3 + 1 = 10 suku.</p>
<h4>Batas Cakupan</h4><p>Khusus barisan bilangan real yang seluruhnya berbeda (distinct).</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab A menuju verifikasi Subbab C. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengira panjang mn + 1 untuk menjamin panjang m atau n (seharusnya (m - 1)(n - 1) + 1).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi teorema Erdős-Szekeres dengan menyusun contoh tandingan panjang mn yang gagal memiliki subbarisan naik m+1 maupun turun n+1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun barisan contoh tandingan dari blok-blok turun.</p>
<h4>Poin bahasan</h4><p>Untuk m = 2, n = 2 (panjang 4): barisan (2, 1, 4, 3) tidak punya naik panjang 3 maupun turun panjang 3.</p>
<h4>Definisi &amp; notasi</h4><p>Susun m blok yang masing-masing terdiri dari n angka menurun secara berurutan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan nilai maksimum tiap blok naik antar-blok sehingga panjang subbarisan naik maks = m dan turun maks = n.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk m = 3, n = 2 (panjang 6): susun (2, 1, 4, 3, 6, 5). Naik terpanjang hanya 3 (mis. 1, 3, 5); turun terpanjang hanya 2 (mis. 2, 1). Jadi panjang 6 + 1 = 7 benar minimal! Latihan: Susun contoh tandingan panjang 4 untuk m = 2, n = 2. Kunci: (2, 1, 4, 3) (naik maks 2, turun maks 2).</p>
<h4>Batas Cakupan</h4><p>Khusus uji ketajaman batas Erdős-Szekeres.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B sebelum simpulan Subbab D. Sumber: Brualdi (2010), §3.3.</p>
<h4>Kesalahan umum</h4><p>Menulis contoh tandingan yang justru menyembunyikan subbarisan naik panjang m + 1.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan mengapa tidak mungkin dua indeks i &lt; j memiliki pasangan label (u_i, d_i) = (u_j, d_j) pada barisan berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan bukti kontradiksi dua kasus (a_i &lt; a_j vs a_i &gt; a_j).</p>
<h4>Poin bahasan</h4><p>Kasus a_i &lt; a_j =&gt; u_j &gt;= u_i + 1. Kasus a_i &gt; a_j =&gt; d_j &gt;= d_i + 1.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kedua kasus, label di posisi j tidak mungkin sama persis dengan label di posisi i.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan kalimat 'karena semua suku berbeda, pasti berlaku a_i &lt; a_j atau a_i &gt; a_j'.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk i &lt; j dengan (u_i, d_i) = (2, 1): bila a_i &lt; a_j, sambungkan a_j ke akhir naik terbaik di i sehingga u_j &gt;= 3 (kontradiksi!). Latihan: Apa yang terjadi bila a_i &gt; a_j? Kunci: Sambungkan a_j ke akhir turun terbaik di i sehingga d_j &gt;= 2 (kontradiksi!).</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketajaman logika bukti barisan.</p>
<h4>Keterkaitan</h4><p>Menutup inti Bab 8 sebelum cek jumlah suku Subbab E. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Lupa menyebut syarat bahwa semua suku barisan harus berbeda (distinct).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Memastikan perbedaan indeks antara 'panjang subbarisan target L' dan parameter m = L - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung menghitung panjang minimum barisan dari target naik A dan target turun B: (A - 1)(B - 1) + 1.</p>
<h4>Poin bahasan</h4><p>Target naik panjang A dan turun panjang B -&gt; N_min = (A - 1)(B - 1) + 1.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk paling sering dipakai di soal kompetisi: A = B = k -&gt; N_min = (k - 1)^2 + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan 1 dari masing-masing target panjang sebelum mengalikan, lalu tambah 1.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menjamin naik panjang 5 atau turun panjang 5: (5 - 1)(5 - 1) + 1 = 16 + 1 = 17 suku. Latihan: Berapa panjang minimum untuk menjamin naik panjang 3 atau turun panjang 6? Kunci: (3 - 1)(6 - 1) + 1 = 2 x 5 + 1 = 11 suku.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum penggabungan dua syarat di Bab 9.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 (Sarang merpati dengan dua syarat). Sumber: Brualdi (2010), §3.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung 5 x 5 + 1 = 26 alih-alih 4 x 4 + 1 = 17 untuk target panjang 5.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Sarang merpati dengan dua syarat</h2></summary>
<p><strong>Catatan:</strong> Bab 9 menggabungkan dua atribut independen secara serentak menggunakan kaidah perkalian sehingga jumlah sarang total menjadi k = k_1 x k_2.</p>
<details>
<summary><h3>A. Gabungan dua pengelompokan</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa bila objek diklasifikasi oleh atribut 1 (k_1 pilihan) sekaligus atribut 2 (k_2 pilihan), maka sarang total adalah pasangan (s_1, s_2) sebanyak k_1 x k_2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah sarang gabungan k = k_1 x k_2 dan ambang N_min = k_1 k_2 + 1.</p>
<h4>Poin bahasan</h4><p>Hasil kali Kartesius S1 x S2; |S1 x S2| = k_1 x k_2.</p>
<h4>Definisi &amp; notasi</h4><p>Dua objek masuk sarang yang sama jika dan hanya jika keduanya memiliki kesamaan pada atribut 1 DAN atribut 2 sekaligus.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung k_1, hitung k_2, kalikan untuk memperoleh k, lalu terapkan N_min = k(r - 1) + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Siswa dikelompokkan berdasarkan hari lahir (k_1 = 7) dan jenis kelamin (k_2 = 2). Total sarang = 7 x 2 = 14. Agar pasti ada 2 siswa dengan hari lahir dan jenis kelamin sama, diperlukan N_min = 14 + 1 = 15 siswa. Latihan: Berapa total sarang dan N_min untuk atribut bulan lahir (12) dan golongan darah (4)? Kunci: k = 12 x 4 = 48 sarang; N_min = 49 orang.</p>
<h4>Batas Cakupan</h4><p>Khusus penggabungan dua atribut yang saling bebas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju contoh dua sifat di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan k_1 + k_2 alih-alih mengalikannya (misal 7 + 2 = 9 bukan 14).</p>
</details>
<details>
<summary><h3>B. Contoh dua sifat</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan kasus konkret dua sifat pada kartu (4 jenis x 13 nilai = 52) dan titik kisi bulat (x mod 2, y mod 2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun sarang pasangan (atribut A, atribut B) pada masalah geometri maupun kombinatorika.</p>
<h4>Poin bahasan</h4><p>Contoh titik tengah bilangan bulat: k = 2 x 2 = 4 sarang paritas -&gt; N_min = 5 titik.</p>
<h4>Definisi &amp; notasi</h4><p>Dua titik (x1, y1) dan (x2, y2) memiliki titik tengah bulat tepat ketika x1 ≡ x2 (mod 2) DAN y1 ≡ y2 (mod 2).</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar semua 4 kombinasi paritas: (genap, genap), (genap, ganjil), (ganjil, genap), (ganjil, ganjil).</p>
<h4>Contoh &amp; latihan</h4><p>Dari 5 titik berkoordinat bulat (x, y) di bidang Kartesius, karena hanya ada 4 kombinasi paritas (k_1 = 2, k_2 = 2 -&gt; k = 4), pasti ada 2 titik yang se-paritas sehingga titik tengahnya berkoordinat bulat! Latihan: Jika ada titik di ruang 3D (x, y, z) dengan koordinat bulat, berapa minimal titik agar pasti ada 2 titik bertitik tengah bulat? Kunci: k = 2 x 2 x 2 = 8 sarang -&gt; N_min = 9 titik.</p>
<h4>Batas Cakupan</h4><p>Penggabungan 2 atribut (plus 1 ekstensi 3D di latihan).</p>
<h4>Keterkaitan</h4><p>Mempraktikkan Subbab A sebelum verifikasi Subbab C. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek paritas x saja dan melupakan paritas y.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi ambang N_min = k_1 k_2 + 1 dengan membuat contoh tandingan yang mengisi seluruh k_1 x k_2 pasangan sekali saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa N = k_1 k_2 belum menjamin kesamaan pada kedua atribut sekaligus.</p>
<h4>Poin bahasan</h4><p>Contoh tandingan matriks k_1 baris x k_2 kolom (masing-masing terisi 1 objek).</p>
<h4>Definisi &amp; notasi</h4><p>Sebanyak k_1 k_2 objek dapat terdistribusi unik ke setiap sel tabel tanpa ada satu pun tumbukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun contoh tandingan dalam bentuk tabel 2 dimensi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus titik kisi 2D, 4 titik {(0,0), (0,1), (1,0), (1,1)} tidak memiliki satu pun pasangan dengan titik tengah bulat (semuanya bernilai setengah). Jadi N_min = 5 benar tajam! Latihan: Berapa banyak sel tabel untuk atribut ukuran baju (S,M,L) dan warna (hitam, putih, biru, merah)? Kunci: 3 x 4 = 12 sel (12 orang bisa memakai kombinasi unik semua).</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembuktian ketajaman batas dua syarat.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B sebelum simpulan Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Memeriksa hanya satu baris tabel sehingga tidak menyadari k_1 x k_2 berbeda dari k_1 + k_2.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum bahwa untuk target r objek sama pada dua atribut, rumusnya menjadi N_min = (k_1 x k_2)(r - 1) + 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung generalisasi dua syarat untuk sembarang nilai r &gt;= 2.</p>
<h4>Poin bahasan</h4><p>Rumus terpadu: k = k_1 x k_2; r = ceil(N / k); N_min = k(r - 1) + 1.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin banyak atribut yang digabungkan, jumlah sarang tumbuh secara perkalian sehingga N_min melonjak cepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung k gabungan dulu sampai selesai, baru masukkan ke rumus generalisasi Bab 3.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 2 atribut: k_1 = 4 (fakultas) dan k_2 = 2 (jalur masuk) -&gt; k = 8 sarang. Agar pasti ada 3 mahasiswa sama fakultas DAN jalur masuk, N_min = 8(3 - 1) + 1 = 17 mahasiswa. Latihan: Hitung untuk 12 bulan x 2 shift kerja dengan target 4 pegawai sama. Kunci: k = 24 -&gt; 24(3) + 1 = 73 pegawai.</p>
<h4>Batas Cakupan</h4><p>Khusus penggabungan atribut independen.</p>
<h4>Keterkaitan</h4><p>Menyiapkan simpulan formal Subbab E. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Mengalikan (r - 1) terhadap masing-masing k_1 dan k_2 sehingga mendapat k_1 k_2 (r - 1)^2 + 1.</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan format bukti tertulis standar untuk persoalan sarang merpati dua syarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun argumen yang menyebutkan definisi kedua atribut, hasil kali k, serta jaminan kesamaan ganda.</p>
<h4>Poin bahasan</h4><p>Struktur: (1) Atribut 1 (k_1) &amp; Atribut 2 (k_2); (2) Total sarang k = k_1 k_2; (3) Kesimpulan ceil(N/k).</p>
<h4>Definisi &amp; notasi</h4><p>Kesimpulan harus memuat kata penghubung 'DAN' (keduanya sama sekaligus), bukan 'ATAU'.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ulang kata 'dan' pada kalimat kesimpulan akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Simpulan: 'Dari 25 siswa (k = 12 bulan x 2 gender = 24), karena 25 &gt; 24, pasti terdapat minimal 2 siswa yang lahir di bulan sama DAN berjenis kelamin sama.' Latihan: Tulis simpulan untuk 100 kartu dari 4 jenis x 13 nilai (52 sarang). Kunci: Karena ceil(100/52) = 2, pasti ada minimal 2 kartu yang identik jenis DAN nilainya.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum beralih ke kebalikan sarang merpati di Bab 10.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 (Kebalikan sarang merpati). Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengubah kata 'DAN' menjadi 'ATAU' pada kesimpulan dua syarat.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Kebalikan sarang merpati</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membahas arah sebaliknya dari prinsip sarang merpati: menjamin keberadaan sarang kosong atau sarang berisi sedikit objek melalui syarat N &lt; k dan batas bawah floor(N/k).</p>
<details>
<summary><h3>A. Menjamin ada sarang kosong</h3></summary>
<p><strong>Catatan:</strong> Memahami syarat tegas N &lt; k agar sekurang-kurangnya satu sarang (bahkan minimal k - N sarang) pasti tidak terisi objek sama sekali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah minimum sarang kosong dari pasangan (N, k) ketika N &lt; k.</p>
<h4>Poin bahasan</h4><p>Ketidaksamaan N &lt; k; jaminan minimal k - N sarang kosong; floor(N/k) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika N objek ditempatkan ke dalam k sarang dengan N &lt; k, maka pasti terdapat minimal k - N sarang kosong. Lebih umum, pasti ada minimal satu sarang yang memuat paling banyak floor(N/k) objek.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan N &lt; k; (2) hitung selisih k - N; (3) simpulkan minimal k - N sarang kosong. Bila N &gt;= k, hitung floor(N/k) untuk batas atas minimum isi satu sarang.</p>
<h4>Contoh &amp; latihan</h4><p>Sebanyak 5 berkas proyek disimpan pada 8 map berbeda (N = 5, k = 8). Karena 5 &lt; 8, pasti terdapat minimal 8 - 5 = 3 map kosong. Latihan: Jika 9 sepeda diparkir di 12 rak, berapa minimal rak yang pasti kosong? Kunci: 12 - 9 = 3 rak kosong.</p>
<h4>Batas Cakupan</h4><p>Tidak menuntut sarang mana saja yang kosong; semua objek bisa menumpuk di satu sarang.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 sebagai kebalikan langsung Bab 1-3 menuju contoh pembanding di Subbab B. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan syarat N &gt; k atau ceil(N/k) untuk menjamin sarang kosong, padahal syarat sarang kosong adalah N &lt; k.</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kasus N &lt; k (sarang kosong pasti ada) dengan kasus N = k dan N &gt; k (sarang kosong tidak lagi dijamin).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat contoh tandingan saat N &gt;= k yang meniadakan sarang kosong.</p>
<h4>Poin bahasan</h4><p>Distribusi merata satu-satu saat N = k; kasus batas N = k - 1 vs N = k.</p>
<h4>Definisi &amp; notasi</h4><p>Apabila N &gt;= k, selalu mungkin mengisi setiap sarang minimal 1 objek (contoh: 1 objek di tiap k - 1 sarang pertama dan sisanya N - (k - 1) di sarang terakhir).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dua skenario: (a) N = k - 1 wajib menyisakan minimal 1 kosong; (b) N = k bisa diisi 1-1-1-...-1 sehingga 0 kosong.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan 7 hari dalam seminggu (k = 7): jika ada 6 piket (N = 6 &lt; 7), minimal 1 hari pasti kosong. Jika ada 7 piket (N = 7), bisa tepat 1 piket per hari sehingga tak ada hari kosong. Latihan: Buat contoh yang membuat 10 bola di 5 kotak tidak memiliki kotak kosong. Kunci: Letakkan 2 bola di setiap kotak (total 10, 0 kosong).</p>
<h4>Batas Cakupan</h4><p>Menekankan peran contoh pembanding pada kasus batas N = k.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan batas bawah rata-rata di Subbab C. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap selama N tidak terlalu besar pasti masih tersisa minimal satu wadah kosong.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi jaminan sarang sedikit dengan pembulatan ke bawah floor(N/k) agar klaim tetap benar secara matematis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan eksistensi sarang berisi &lt;= floor(N/k) menggunakan kontradiksi.</p>
<h4>Poin bahasan</h4><p>Rata-rata N/k; pembulatan bawah floor(N/k) vs pembulatan atas ceil(N/k).</p>
<h4>Definisi &amp; notasi</h4><p>Bukti kontradiksi: andaikan setiap sarang berisi &gt;= floor(N/k) + 1 objek. Maka total objek &gt;= k * (floor(N/k) + 1) &gt; k * (N/k) = N, kontradiksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung q = floor(N/k), lalu simpulkan: 'Pasti ada minimal satu sarang berisi paling banyak q objek, dan minimal satu sarang berisi paling sedikit ceil(N/k) objek.'</p>
<h4>Contoh &amp; latihan</h4><p>Dari 25 siswa di 4 kelompok diskusi (N = 25, k = 4): floor(25/4) = 6 dan ceil(25/4) = 7. Pasti ada minimal 1 kelompok berisi &lt;= 6 siswa dan minimal 1 kelompok berisi &gt;= 7 siswa. Latihan: Tentukan kedua batas untuk N = 19 dan k = 5. Kunci: Paling banyak floor(19/5) = 3 dan paling sedikit ceil(19/5) = 4.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh bilangan bulat tak negatif N dan k &gt;= 1.</p>
<h4>Keterkaitan</h4><p>Menggabungkan pandangan atas-bawah sebelum penarikan simpulan Subbab D. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menukar floor dan ceil sehingga keliru menulis 'pasti ada sarang berisi &lt;= ceil(N/k)' sebagai batas ketat.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun kalimat kesimpulan kebalikan sarang merpati yang memisahkan jaminan kosong (N &lt; k) dan jaminan minimum isi (N &gt;= k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih frasa 'paling banyak' untuk floor(N/k) dan 'minimal k - N kosong' untuk N &lt; k.</p>
<h4>Poin bahasan</h4><p>Kalimat eksistensi batas atas isi sarang.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk ganda prinsip: min(isi) &lt;= floor(N/k) &lt;= N/k &lt;= ceil(N/k) &lt;= max(isi).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis nilai N, k, bandingkan keduanya, lalu tuliskan ketidaksamaan nilai minimum atau jumlah sarang kosong.</p>
<h4>Contoh &amp; latihan</h4><p>Jika 14 pertanyaan dibagi ke 18 kartu kuis (N = 14 &lt; 18), maka min(isi) &lt;= floor(14/18) = 0 dan minimal 18 - 14 = 4 kartu tidak memuat pertanyaan. Latihan: Tulis simpulan untuk 14 pertanyaan di 6 kartu. Kunci: Karena floor(14/6) = 2, pasti ada minimal 1 kartu berisi paling banyak 2 pertanyaan (dan minimal 1 kartu berisi paling sedikit ceil(14/6) = 3).</p>
<h4>Batas Cakupan</h4><p>Fokus pada perumusan kalimat logis yang bebas ambiguitas.</p>
<h4>Keterkaitan</h4><p>Menjembatani teori ke latihan identifikasi sarang Subbab E. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menulis 'pasti ada tepat k - N sarang kosong' padahal jumlah kosong bisa lebih banyak (hingga k - 1).</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Melatih pembaca menentukan objek N dan sarang k pada soal yang menanyakan slot kosong atau jumlah paling sedikit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan objek yang diisi dari slot yang bisa dibiarkan kosong.</p>
<h4>Poin bahasan</h4><p>Slot/ruang/jadwal = sarang k; item/peserta/tugas = objek N.</p>
<h4>Definisi &amp; notasi</h4><p>Syarat utama: setiap objek hanya boleh masuk tepat satu sarang; sarang kosong berarti tidak menerima objek sama sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: bila soal bertanya 'berapa minimal X kosong', maka X adalah sarang (k).</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal '11 buku diletakkan di 15 laci; buktikan minimal 4 laci kosong', objeknya buku (N = 11) dan sarangnya laci (k = 15), sehingga kosong &gt;= 15 - 11 = 4. Latihan: Tentukan N, k, dan batas sarang kosong untuk '20 tugas dibagikan ke 25 relawan'. Kunci: N = 20, k = 25, minimal 5 relawan tidak mendapat tugas.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kasus satu objek boleh digandakan ke beberapa sarang.</p>
<h4>Keterkaitan</h4><p>Memperkuat akurasi sebelum pemeriksaan batas di Subbab F. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menghitung objek sebagai sarang sehingga memperoleh selisih negatif.</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Meninjau ulang apakah terdapat objek yang wajib mengisi lebih dari satu sarang atau sarang yang sudah terisi sebelumnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan N efektif bila sebagian sarang sudah pasti terisi atau ada syarat minimal 1 objek per sarang.</p>
<h4>Poin bahasan</h4><p>N sisa vs k sisa; pengurangan kapasitas awal.</p>
<h4>Definisi &amp; notasi</h4><p>Jika s sarang sudah diisi sebelumnya oleh masing-masing 1 objek dari total N, sisa pemeriksaan sarang kosong memakai N' = N - s dan k' = k - s (tetap N' - k' = N - k).</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangi dulu objek dan sarang yang terikat kontrak tetap, lalu uji ketidaksamaan pada sisanya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 10 ruangan (k = 10), 2 ruangan dipakai khusus staf (s = 2). Tersisa 8 ruangan bagi 5 rapat (N' = 5 &lt; k' = 8), maka minimal 3 ruangan pasti kosong. Latihan: Bila dari 12 loker, 3 sudah terkunci dan ada 10 tas baru, apakah masih pasti ada loker kosong? Kunci: Tidak, karena N' = 10 &gt; k' = 9; justru pasti ada minimal 1 loker berisi &gt;= 2 tas.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 mengenai validasi jumlah objek dan sarang pada kebalikan prinsip.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum katalog kesalahan umum di Bab 11. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Melupakan sarang yang sudah dipesan atau tidak boleh digunakan dalam perhitungan k.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum sarang merpati</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membedah kesalahan yang paling sering terjadi saat menerapkan prinsip sarang merpati: salah menghitung objek, salah menghitung sarang, melebihi batas simpulan, dan cara memperbaikinya.</p>
<details>
<summary><h3>A. Salah menghitung objek</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi kesalahan akibat memasukkan objek di luar himpunan sasaran atau gagal menghitung kasus ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan kelebihan atau kekurangan 1-2 unit dalam penentuan N.</p>
<h4>Poin bahasan</h4><p>Cacah total elemen; syarat 'paling sedikit satu pasang' vs 'tepat k objek'.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan paling sering pada soal pengambilan buta: berhenti pada N = k padahal jaminan baru berlaku mulai N = k + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan angka N hasil bacaan dengan jumlah kategori k: uji skenario terburuk saat semua objek tersebar merata.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam laci berisi 4 pasang kaus kaki (2 putih, 2 hitam, 2 biru, 2 merah; k = 4 warna), mengambil 4 kaus kaki belum menjamin sepasang warna sama (bisa 1 putih, 1 hitam, 1 biru, 1 merah). Jumlah minimum yang benar adalah N = 5. Latihan: Berapa banyak kartu minimal dari dek 52 kartu (4 jenis) agar pasti ada 2 kartu sejenis? Kunci: N = 4 + 1 = 5 kartu.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada kesalahan penentuan nilai N.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju kesalahan penentuan k di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengira total semua benda di wadah (misalnya 8 kaus kaki) adalah nilai N yang dibutuhkan.</p>
</details>
<details>
<summary><h3>B. Salah menghitung sarang</h3></summary>
<p><strong>Catatan:</strong> Mencegah kesalahan akibat melupakan kategori nol, kategori gabungan, atau tanggal kabisat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendaftar lengkap seluruh nilai mungkin pemetaan agar k tidak meleset.</p>
<h4>Poin bahasan</h4><p>Batas 0 hingga m-1; tahun biasa (365) vs kabisat (366); angka 0.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai k adalah kardinalitas kodomain yang benar-benar mungkin dicapai oleh fungsi f: Objek -&gt; Sarang.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan nilai terkecil dan nilai terbesar yang mungkin bagi label sarang, lalu hitung (maks - min) + 1 (kecuali ada nilai mustahil).</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal sisa pembagian dengan 7, siswa sering menulis k = 6 karena lupa sisa 0; nilai yang benar adalah k = 7 ({0, 1, 2, 3, 4, 5, 6}). Pada graf sederhana n simpul, walau rentang derajat 0 hingga n - 1 berjumlah n, derajat 0 dan n - 1 tak mungkin ada bersamaan sehingga k efektif = n - 1. Latihan: Berapa k untuk jumlah digit satuan suatu bilangan bulat? Kunci: k = 10 ({0, 1, ..., 9}).</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketelitian enumerasi kodomain k.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju bahaya melebihi batas klaim di Subbab C. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menghitung (maks - min) tanpa menambahkan 1, atau mengabaikan label 0.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan melebihi batas</h3></summary>
<p><strong>Catatan:</strong> Menghindari klaim berlebih seperti menentukan identitas sarang, menyimpulkan pemerataan, atau mengganti 'minimal' menjadi 'tepat'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merevisi kalimat simpulan yang melampaui jaminan prinsip sarang merpati.</p>
<h4>Poin bahasan</h4><p>Eksistensi vs konstruksi; 'minimal satu' vs 'semua'; 'sekurang-kurangnya' vs 'tepat'.</p>
<h4>Definisi &amp; notasi</h4><p>Prinsip hanya menjamin max(isi) &gt;= ceil(N/k) dan min(isi) &lt;= floor(N/k), tidak lebih ketat dari itu.</p>
<h4>Rumus &amp; prosedur</h4><p>Ganti setiap klaim spesifik dengan frasa logis 'terdapat minimal satu sarang yang memuat sekurang-kurangnya ...'.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan 10 siswa di 3 kelas (ceil(10/3) = 4), pernyataan salah adalah 'setiap kelas berisi 4 siswa' atau 'ada tepat satu kelas berisi 4 siswa'. Pernyataan benar: 'minimal ada satu kelas berisi sekurang-kurangnya 4 siswa'. Latihan: Perbaiki klaim 'dari 367 orang pasti ada dua yang lahir 1 Januari'. Kunci: 'Pasti ada minimal dua orang yang lahir pada tanggal dan bulan yang sama (tidak harus 1 Januari).'</p>
<h4>Batas Cakupan</h4><p>Evaluasi ketepatan semantik kalimat bukti.</p>
<h4>Keterkaitan</h4><p>Menyiapkan langkah perbaikan sistematis di Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan sarang tertentu pasti berisi lebih dari satu objek tanpa bukti tambahan.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menerapkan daftar periksa 4 langkah untuk mendiagnosis dan memperbaiki argumen sarang merpati yang keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbaiki solusi salah secara terstruktur dari definisi N hingga kalimat akhir.</p>
<h4>Poin bahasan</h4><p>Audit N, audit k, audit sifat terpetakan, audit frasa simpulan.</p>
<h4>Definisi &amp; notasi</h4><p>Skenario terburuk (worst-case adversary): bayangkan lawan yang berusaha menyebar objek semerata mungkin; prinsip tetap berlaku hanya jika lawan tetap gagal.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan objek N. 2. Definisikan sarang k (cek 0 dan kasus mustahil). 3. Hitung ceil(N/k) atau floor(N/k). 4. Tulis kalimat dengan kata 'minimal'.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim awal: 'Ambil 6 kaus kaki dari 3 warna pasti dapat 3 warna sama.' Audit: k = 3, untuk 3 sama perlu ceil(N/3) &gt;= 3, yakni N &gt;= 2(3) + 1 = 7. Dengan N = 6 lawan bisa memberi (2, 2, 2). Perbaikan: butuh minimal 7 kaus kaki. Latihan: Gunakan audit adversary untuk memperbaiki '5 siswa pasti menghasilkan 3 siswa sejenis kelamin'. Kunci: k = 2, ceil(5/2) = 3; klaim ini justru benar!</p>
<h4>Batas Cakupan</h4><p>Metode perbaikan umum untuk soal dasar dan generalisasi.</p>
<h4>Keterkaitan</h4><p>Menguatkan kehandalan sebelum cek akhir jumlah objek di Subbab E. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Langsung mengganti rumus tanpa memeriksa apakah pemetaan N -&gt; k sudah benar.</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Menutup Bab 11 dengan verifikasi apakah ada objek ganda yang terhitung dua kali atau objek kosong yang ikut masuk N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan setiap item N adalah entitas berbeda yang masing-masing masuk ke tepat satu sarang.</p>
<h4>Poin bahasan</h4><p>Unikitas objek; larangan menghitung satu objek ke dua sarang berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah objek di semua sarang harus memenuhi Sigma |S_i| = N tanpa irisan ganda.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji total penjumlahan skenario terburuk: apakah jumlah maksimum di bawah target memang sama dengan k(m - 1)?</p>
<h4>Contoh &amp; latihan</h4><p>Untuk memastikan 4 bola berwarna sama dari k = 5 warna, skenario terburuk adalah 3 bola per warna = 5 x 3 = 15 bola. Menambah 1 bola menjadi N = 16 wajib mematahkan skenario terburuk. Latihan: Jika satu warna hanya punya 2 bola di dalam kotak, apakah N tetap 16? Kunci: Tidak; kapasitas warna itu hanya 2, sehingga skenario terburuk menjadi 2 + 4(3) = 14, dan cukup N = 15 bola.</p>
<h4>Batas Cakupan</h4><p>Menangani kasus batas kapasitas terbatas per sarang.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 sebagai bekal memasuki latihan bentuk dasar di Bab 12. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan batas stok maksimal pada salah satu warna/sarang saat menghitung N - 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Latihan bentuk dasar</h2></summary>
<p><strong>Catatan:</strong> Bab 12 menyediakan paket latihan bertahap untuk bentuk dasar prinsip sarang merpati (N &gt; k), mulai dari soal sederhana, dua syarat, campuran, pembahasan lengkap, hingga penulisan simpulan.</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Melatih identifikasi cepat N, k, dan N &gt; k pada soal kontekstual satu syarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan minimal 3 soal bentuk dasar tanpa bimbingan.</p>
<h4>Poin bahasan</h4><p>Konteks benda, warna, hari, dan sisa bagi sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap kali N &gt;= k + 1, jaminan minimal 2 objek berbagi satu sarang berlaku otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan satu baris: N = ..., k = ..., karena N &gt; k maka pasti ada minimal 2 [objek] di satu [sarang].</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: 15 penumpang naik 14 kursi; apakah pasti ada 1 kursi dipakai &gt;= 2 penumpang? (Ya, 15 &gt; 14). Soal 2: Berapa minimal kelereng diambil dari 6 warna berbeda agar pasti ada 2 sewarna? (6 + 1 = 7). Latihan: 9 burung bertengger di 8 dahan, apa kesimpulan pastinya? Kunci: Minimal ada satu dahan yang dihinggapi sekurang-kurangnya 2 burung.</p>
<h4>Batas Cakupan</h4><p>Khusus kasus batas 2 objek per sarang.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju soal dua syarat di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Mengira soal sederhana membutuhkan kombinasi atau permutasi.</p>
</details>
<details>
<summary><h3>B. Soal dua syarat</h3></summary>
<p><strong>Catatan:</strong> Melatih pemecahan soal yang menggabungkan dua atribut independen sebagai satu sarang pasangan terurut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung k = k_1 x k_2 lalu menerapkan N &gt;= k + 1.</p>
<h4>Poin bahasan</h4><p>Pasangan kategori (A, B); total sarang perkalian.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk dua atribut berukuran k_1 dan k_2 yang seluruh kombinasinya mungkin, jumlah sarang adalah k = k_1 * k_2.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar ukuran atribut pertama, atribut kedua, kalikan untuk k, lalu tambah 1 bila mencari N minimum.</p>
<h4>Contoh &amp; latihan</h4><p>Kartu identitas memakai 2 pilihan shift (pagi/malam) dan 3 pilihan warna tali (merah/biru/hijau), sehingga k = 2 x 3 = 6. Minimal ada 7 peserta agar pasti ada 2 peserta bershift dan bertali sama. Latihan: Bila ada 4 jurusan dan 2 jenjang (D3/S1), berapa minimal mahasiswa agar ada 2 berjurusan dan berjenjang sama? Kunci: k = 4 x 2 = 8, maka N = 9 mahasiswa.</p>
<h4>Batas Cakupan</h4><p>Atribut gabungan yang keduanya mungkin terjadi.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan k_1 + k_2 alih-alih mengalikannya.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menguji kemampuan memilih strategi (sisa bagi, tanggal, dua syarat, atau kebalikan sarang kosong) dalam satu paket soal acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan mana soal yang memakai N &gt; k dan mana yang memakai N &lt; k.</p>
<h4>Poin bahasan</h4><p>Identifikasi tipe masalah dari kata kunci 'minimal 2 sama' vs 'minimal ada kosong'.</p>
<h4>Definisi &amp; notasi</h4><p>Pemilihan model berdasarkan pertanyaan: tumbukan (N &gt; k) atau kekosongan (N &lt; k).</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai kata kunci terlebih dahulu sebelum menulis angka N dan k.</p>
<h4>Contoh &amp; latihan</h4><p>Soal A: Dari 8 bilangan bulat sembarang, tunjukkan ada 2 berselisih kelipatan 7 (k = 7 sisa bagi, N = 8 &gt; 7). Soal B: 6 tugas diberikan ke 9 siswa; buktikan minimal 3 siswa bebas tugas (N = 6 &lt; 9, 9 - 6 = 3). Latihan: 13 peserta memiliki bulan lahir berbeda? Kunci: Mustahil, karena k = 12 dan N = 13 &gt; 12.</p>
<h4>Batas Cakupan</h4><p>Latihan diskriminasi model dasar.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan penuh di Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Langsung menerapkan N &gt; k tanpa membaca apakah soal meminta bukti sarang kosong.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan kunci langkah demi langkah yang menampakkan pemetaan fungsi f: Objek -&gt; Sarang secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa pekerjaannya sendiri terhadap standar ketepatan definisi N, k, dan ketidaksamaan.</p>
<h4>Poin bahasan</h4><p>Format jawaban: Objek, Sarang, Ketidaksamaan, Kesimpulan.</p>
<h4>Definisi &amp; notasi</h4><p>Jawaban dianggap lengkap bila menyertakan keempat komponen: pendefinisian N, pendefinisian k, uji N &gt; k (atau N &lt; k), dan simpulan eksistensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap komponen jawaban sendiri dengan kunci pembahasan dan tandai bagian yang belum tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Pembahasan Soal A (8 bilangan, kelipatan 7): Objek = 8 bilangan (N = 8); Sarang = sisa bagi oleh 7 yaitu {0,1,2,3,4,5,6} (k = 7); Uji: 8 &gt; 7; Simpulan: pasti ada minimal 2 bilangan bersisa sama, sehingga selisihnya habis dibagi 7. Latihan: Apa yang kurang bila siswa hanya menulis '8 &gt; 7 jadi selesai'? Kunci: Belum mendefinisikan sarang sisa bagi dan belum menghubungkan sisa sama ke selisih habis dibagi 7.</p>
<h4>Batas Cakupan</h4><p>Standar koreksi mandiri bentuk dasar.</p>
<h4>Keterkaitan</h4><p>Mengarah ke perapian simpulan tertulis di Subbab E. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Melompati penjelasan hubungan antara 'berada di sarang yang sama' dan sifat yang ditanyakan soal.</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Melatih penyusunan satu kalimat penutup yang ringkas, tepat, dan bebas klaim berlebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkum bukti bentuk dasar dalam satu kalimat baku Bahasa Indonesia.</p>
<h4>Poin bahasan</h4><p>Penggunaan kata 'terdapat minimal satu', 'sekurang-kurangnya dua'.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah kalimat: [Alasan N &gt; k] =&gt; [terdapat minimal satu sarang] =&gt; [memuat minimal dua objek dengan sifat sama].</p>
<h4>Rumus &amp; prosedur</h4><p>Baca ulang kalimat simpulan: apakah masih mengandung kata ambigu seperti 'semua', 'tepat', atau 'pasti di sarang X'?</p>
<h4>Contoh &amp; latihan</h4><p>Simpulan rapi: 'Karena terdapat 9 mahasiswa dan hanya 8 kombinasi jurusan-jenjang (9 &gt; 8), pasti terdapat minimal dua mahasiswa yang memiliki jurusan dan jenjang yang sama.' Latihan: Tulis simpulan rapi untuk 5 bola masuk ke 4 keranjang. Kunci: 'Karena 5 &gt; 4, pasti terdapat minimal satu keranjang yang memuat sekurang-kurangnya dua bola.'</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 untuk disiplin penulisan matematis.</p>
<h4>Keterkaitan</h4><p>Mengantar pembaca dari bentuk dasar menuju latihan generalisasi di Bab 13. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menutup bukti dengan bahasa terlalu umum seperti 'terbukti sesuai rumus'.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan generalisasi</h2></summary>
<p><strong>Catatan:</strong> Bab 13 melatih penerapan prinsip sarang merpati yang diperumum: mencari ceil(N/k), menentukan batas minimal N = k(m - 1) + 1, serta soal pengelompokan majemuk.</p>
<details>
<summary><h3>A. Soal batas k per sarang</h3></summary>
<p><strong>Catatan:</strong> Melatih pencarian jumlah minimum objek agar minimal satu sarang pasti memuat m objek.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai rumus N_min = k(m - 1) + 1 pada berbagai konteks.</p>
<h4>Poin bahasan</h4><p>Batas target m per sarang; jumlah wadah k.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk menjamin minimal satu sarang memuat &gt;= m objek, diperlukan minimal N = k(m - 1) + 1 objek (ekivalen ceil(N/k) &gt;= m).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan banyak wadah k; (2) tentukan target m; (3) hitung skenario terburuk k(m - 1); (4) tambahkan 1.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah kotak berisi kelereng 4 warna (k = 4). Untuk memastikan minimal 5 kelereng sewarna (m = 5), perlu N = 4(5 - 1) + 1 = 17 kelereng. Latihan: Berapa minimal kartu dari 4 jenis kartu remi agar pasti ada 3 kartu sejenis? Kunci: N = 4(3 - 1) + 1 = 9 kartu.</p>
<h4>Batas Cakupan</h4><p>Diasumsikan setiap warna memiliki persediaan minimal m butir.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju soal pengelompokan di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menghitung k x m + 1 alih-alih k(m - 1) + 1.</p>
</details>
<details>
<summary><h3>B. Soal pengelompokan</h3></summary>
<p><strong>Catatan:</strong> Melatih penghitungan ceil(N/k) ketika N dan k diketahui dan yang ditanyakan adalah jaminan isi terbanyak minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi ceil(N/k) dengan benar baik saat habis dibagi maupun bersisa.</p>
<h4>Poin bahasan</h4><p>Fungsi atap ceil(N/k); kasus pembagian bersisa.</p>
<h4>Definisi &amp; notasi</h4><p>Jika N objek dibagi ke k kelompok, minimal satu kelompok memuat &gt;= ceil(N/k) objek.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi N dengan k. Jika sisa = 0, hasilnya tepat N/k. Jika sisa &gt; 0, bulatkan ke atas (hasil bagi bulat + 1).</p>
<h4>Contoh &amp; latihan</h4><p>Sebanyak 100 peserta ditempatkan pada 12 ruang seminar (N = 100, k = 12). Karena 100 / 12 = 8 sisa 4, maka ceil(100/12) = 9; pasti ada ruang memuat minimal 9 peserta. Latihan: 84 dokumen disimpan di 12 map. Berapa minimal dokumen di satu map? Kunci: 84 / 12 = 7 sisa 0, sehingga ceil(84/12) = 7.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketepatan pembulatan ke atas saat sisa = 0 vs sisa &gt; 0.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menambahkan 1 pada hasil bagi bulat meskipun sisa pembagian sama dengan nol.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan pencarian N_min dan ceil(N/k) bersama kasus bulan lahir, hari, serta warna terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan apakah N atau m yang tidak diketahui serta menyesuaikan stok terbatas.</p>
<h4>Poin bahasan</h4><p>Masalah invers (cari N) vs masalah langsung (cari m); kapasitas terbatas.</p>
<h4>Definisi &amp; notasi</h4><p>Jika sebagian sarang memiliki kapasitas c_i &lt; m - 1, kontribusi sarang tersebut pada skenario terburuk adalah c_i, bukan m - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah tiap sarang sanggup menampung m - 1 objek sebelum mengalikan dengan k.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam tas ada 2 kaus kaki merah, 6 biru, dan 6 hitam. Berapa minimal diambil agar pasti ada 4 kaus kaki sewarna (m = 4)? Skenario terburuk: merah hanya bisa 2 (&lt; 3), biru 3, hitam 3 =&gt; total 8. Maka N_min = 8 + 1 = 9. Latihan: Jika ada 50 orang lahir dalam 12 bulan, berapa minimal orang lahir pada satu bulan yang sama? Kunci: ceil(50/12) = 5 orang.</p>
<h4>Batas Cakupan</h4><p>Menguji fleksibilitas terhadap batasan dunia nyata.</p>
<h4>Keterkaitan</h4><p>Menyiapkan kunci pembahasan lengkap di Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Tetap menulis 3 x 3 + 1 = 10 padahal stok warna merah hanya 2.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan strategi pemecahan untuk soal langsung, invers, dan stok terbatas dengan argumen terburuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi jawaban melalui skenario maksimum tanpa target.</p>
<h4>Poin bahasan</h4><p>Bukti keoptimalan: tunjukkan N_min memenuhi syarat dan N_min - 1 gagal.</p>
<h4>Definisi &amp; notasi</h4><p>Jawaban optimal N_min harus didukung dua hal: (1) dengan N_min pasti berhasil; (2) dengan N_min - 1 masih ada contoh gagal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi N_min = 9 pada kasus tas kaus kaki tadi, tunjukkan pengambilan 8 buah (2M, 3B, 3H) memang belum memuat 4 sewarna.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal 50 orang di 12 bulan: 4 x 12 = 48 &lt; 50 sehingga ceil(50/12) = 5. Contoh gagal untuk 4 orang tidak berlaku, namun untuk 6 orang gagal karena 48 orang bisa dibagi 4-4-...-4 dan 2 orang tersisa membuat dua bulan berisi 5. Latihan: Tunjukkan contoh gagal bagi N = 16 untuk 4 warna target 5. Kunci: Ambil tepat 4 kelereng dari tiap warna (4 + 4 + 4 + 4 = 16).</p>
<h4>Batas Cakupan</h4><p>Pembuktian minimalitas yang ketat.</p>
<h4>Keterkaitan</h4><p>Mengarahkan ke latihan penentuan sarang pada masalah generalisasi di Subbab E. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Membuktikan N_min cukup tanpa menunjukkan bahwa N_min - 1 tidak cukup.</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Melatih perumusan sarang yang tidak langsung terlihat pada soal generalisasi (misal hari dalam minggu atau selisih).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekstrak k implisit dari konteks kalender, angka, atau distribusi beban.</p>
<h4>Poin bahasan</h4><p>Sarang tersirat: hari (7), bulan (12), kuartal (4), sisa modulo m.</p>
<h4>Definisi &amp; notasi</h4><p>Pemilihan sarang tepat membuat target m segera terbaca sebagai ceil(N/k).</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan: 'Sifat apa yang ingin dijamin sama di antara m objek tersebut?' Sifat itulah label sarangnya.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: 'Minimal berapa kali melempar dadu bersisi 6 agar satu angka pasti muncul minimal 4 kali?' Sifat yang sama = angka mata dadu (k = 6), target m = 4, maka N = 6(4 - 1) + 1 = 19 lemparan. Latihan: Berapa minimal pengunjung toko dalam seminggu agar pasti ada satu hari dengan &gt;= 10 pengunjung? Kunci: k = 7 hari, m = 10, maka N = 7(9) + 1 = 64 pengunjung.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada penerjemahan bahasa sehari-hari ke k.</p>
<h4>Keterkaitan</h4><p>Menguatkan kesiapan sebelum audit akhir di Subbab F. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Memakai jumlah lemparan atau hari sebagai target m, bukan sebagai N atau k.</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsistensi antara total objek N, kapasitas setiap sarang, dan hasil ceil(N/k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi ulang perhitungan N_min maupun ceil(N/k) dengan cepat.</p>
<h4>Poin bahasan</h4><p>Uji balik: pastikan k * (m - 1) &lt; N &lt;= k * m.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk memastikan ceil(N/k) = m, harus berlaku dua ketidaksamaan sekaligus: (m - 1)k &lt; N dan N &lt;= mk.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan nilai m hasil hitungan kembali ke rentang ((m - 1)k, mk].</p>
<h4>Contoh &amp; latihan</h4><p>Pada N = 100, k = 12, hasil m = 9. Uji: 8 x 12 = 96 &lt; 100 &lt;= 108 = 9 x 12 (Benar). Latihan: Uji apakah m = 6 benar untuk N = 72 dan k = 12. Kunci: 6 x 12 = 72 &lt;= 72 dan 5 x 12 = 60 &lt; 72 (Benar, karena tepat di batas atas).</p>
<h4>Batas Cakupan</h4><p>Alat verifikasi cepat penutup Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju soal cerita kepastian di Bab 14. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Melupakan pengujian batas bawah (m - 1)k &lt; N sehingga m terlalu besar.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Soal cerita kepastian</h2></summary>
<p><strong>Catatan:</strong> Bab 14 berfokus menerjemahkan soal cerita panjang ke dalam argumen kepastian prinsip sarang merpati secara bertahap: membaca data, memilih sarang, menyimpulkan, dan memeriksa.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Menyaring informasi relevan dari paragraf cerita yang memuat angka pengecoh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan angka kunci (N dan k) dari keterangan konteks yang tidak mempengaruhi tumbukan.</p>
<h4>Poin bahasan</h4><p>Seleksi angka penting vs angka distraktor (tanggal pembuatan, luas ruang, harga).</p>
<h4>Definisi &amp; notasi</h4><p>Hanya kardinalitas himpunan objek N dan kardinalitas himpunan kategori k yang masuk ke rumus PHP.</p>
<h4>Rumus &amp; prosedur</h4><p>Coret satuan atau atribut yang tidak sedang diuji kesamaannya, lalu daftar nilai kandidat N dan k.</p>
<h4>Contoh &amp; latihan</h4><p>Cerita: 'Sebuah gedung 5 lantai dibuka pukul 08.00 dan menampung 260 tamu yang masing-masing memilih 1 dari 8 pilihan menu makan siang.' Untuk membuktikan menu sama, lantai (5) dan jam (08.00) adalah pengecoh; data inti ialah N = 260 tamu dan k = 8 menu. Latihan: Dari cerita tersebut, berapa minimal tamu memilih satu menu yang sama? Kunci: ceil(260/8) = 33 tamu.</p>
<h4>Batas Cakupan</h4><p>Menjaga fokus pada informasi matematis relevan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju pemilihan sarang tepat di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Ikut memasukkan angka pengecoh seperti '5 lantai' ke perkalian sarang k.</p>
</details>
<details>
<summary><h3>B. Memilih sarang</h3></summary>
<p><strong>Catatan:</strong> Menentukan definisi sarang yang langsung memaksa sifat yang diminta soal terjadi bila dua objek berbagi sarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang label sarang pada soal cerita yang belum menyebut kategori secara gamblang.</p>
<h4>Poin bahasan</h4><p>Atribut implisit: lokasi meja, kombinasi pilihan, pasangan jam, atau kelompok umur.</p>
<h4>Definisi &amp; notasi</h4><p>Pemetaan baik menjamin: f(x) = f(y) =&gt; x dan y memenuhi sifat yang ingin dibuktikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kecocokan: misalkan x dan y masuk sarang yang sama; apakah pernyataan yang diminta soal langsung terbukti?</p>
<h4>Contoh &amp; latihan</h4><p>Soal cerita: 'Tiga belas paket diantar ke alamat pada 4 blok jalan berbeda.' Jika diminta minimal 4 paket di blok sama, pilih sarang = 4 blok jalan (k = 4). Maka ceil(13/4) = 4 paket di minimal satu blok. Latihan: Jika ada 5 kurir dan 13 paket, berapa minimal paket yang diantar satu kurir? Kunci: Sarang = 5 kurir (k = 5), sehingga ceil(13/5) = 3 paket.</p>
<h4>Batas Cakupan</h4><p>Kesesuaian pemetaan dengan pertanyaan cerita.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju penyimpulan di Subbab C. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Memilih sarang yang terlalu luas (misal alamat rumah) sehingga k &gt;= N dan tak ada jaminan.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Mengubah angka ceil(N/k) atau floor(N/k) kembali ke bahasa cerita asli yang bermakna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan jawaban akhir memakai nama benda dan satuan dari cerita.</p>
<h4>Poin bahasan</h4><p>Interpretasi kontekstual hasil hitung.</p>
<h4>Definisi &amp; notasi</h4><p>Angka hasil prinsip harus diikat kembali pada subjek kalimat cerita (tamu, paket, hari, atau berkas).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kalimat: 'Jadi, pasti terdapat minimal satu [nama sarang] yang memiliki minimal [hasil] [nama objek].'</p>
<h4>Contoh &amp; latihan</h4><p>Pada cerita gedung tadi: 'Jadi, pasti terdapat minimal satu pilihan menu makan siang yang dipilih oleh sekurang-kurangnya 33 tamu.' Latihan: Ubah hasil ceil(13/5) = 3 menjadi simpulan konteks kurir. Kunci: 'Jadi, pasti terdapat minimal satu kurir yang mengantar sekurang-kurangnya 3 paket.'</p>
<h4>Batas Cakupan</h4><p>Keterbacaan simpulan dalam konteks dunia nyata.</p>
<h4>Keterkaitan</h4><p>Menyiapkan langkah pemeriksaan kebenaran di Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Hanya menuliskan angka '33' tanpa menjelaskan artinya dalam cerita.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Melakukan cek kewajaran cerita dengan membangun contoh terburuk yang paling merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada asumsi tersembunyi (seperti 'tidak boleh lebih dari satu') yang dilanggar.</p>
<h4>Poin bahasan</h4><p>Validasi asumsi cerita; uji rata-rata merata.</p>
<h4>Definisi &amp; notasi</h4><p>Asumsi wajib: setiap objek terhubung ke tepat satu sarang; bila satu tamu boleh memilih 2 menu, N efektif menjadi jumlah pilihan (2 x 260).</p>
<h4>Rumus &amp; prosedur</h4><p>Coba bagi N semerata mungkin ke k sarang dan pastikan masih ada sisa yang mendorong satu sarang melewati batas bawah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 260 tamu dan 8 menu: 32 x 8 = 256 tamu, tersisa 4 tamu yang wajib menaikkan minimal 1 menu menjadi 33. Latihan: Bila tiap tamu justru memilih tepat 2 menu berbeda, berapa jumlah pilihan N efektif? Kunci: 2 x 260 = 520 pilihan (tetapi 1 menu maksimal dipilih 260 kali, jadi rata-rata 520/8 = 65 tamu per menu).</p>
<h4>Batas Cakupan</h4><p>Pengecekan batas fisik soal cerita.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan jumlah objek penutup Bab 14 di Subbab E. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Melupakan kasus satu individu boleh menyumbang lebih dari satu objek (pilihan ganda).</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi ulang bahwa total N mencakup seluruh entitas yang benar-benar masuk distribusi dan tak ada yang dikecualikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi syarat pengecualian dalam kalimat cerita (misalnya 'selain panitia').</p>
<h4>Poin bahasan</h4><p>N total vs N peserta aktif.</p>
<h4>Definisi &amp; notasi</h4><p>Jika p objek dari total T dibebaskan dari penugasan, maka objek yang dipetakan adalah N = T - p.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca ulang klausa syarat seperti 'kecuali', 'selain', atau 'tidak termasuk' untuk memastikan N tidak menggelembung.</p>
<h4>Contoh &amp; latihan</h4><p>Jika dari 260 tamu terdapat 12 tamu VIP yang tidak mengambil menu umum, maka objek untuk 8 menu umum adalah N = 260 - 12 = 248 tamu, sehingga ceil(248/8) = 31 tamu. Latihan: Dari 40 siswa, 3 tidak masuk sekolah dan sisanya dibagi ke 6 tim. Berapa minimal ukuran tim terbesar? Kunci: N = 37, k = 6, ceil(37/6) = 7 siswa.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 mengenai ketelitian membaca batas populasi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju teknik pembuktian formal di Bab 15. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Tetap memasukkan peserta yang absen atau dikecualikan ke dalam pembilang N.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Sarang merpati dan pembuktian</h2></summary>
<p><strong>Catatan:</strong> Bab 15 mengangkat prinsip sarang merpati ke tingkat pembuktian matematika formal menggunakan struktur kalimat definisi, asumsi kontradiksi, dan penutup QED.</p>
<details>
<summary><h3>A. Menuliskan argumen</h3></summary>
<p><strong>Catatan:</strong> Menyusun kerangka bukti formal dengan 4 blok wajib: definisi objek, definisi sarang, ketidaksamaan, dan rujukan prinsip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah penalaran lisan menjadi paragraf bukti matematis yang utuh.</p>
<h4>Poin bahasan</h4><p>Struktur bukti langsung dan bukti dengan kontradiksi.</p>
<h4>Definisi &amp; notasi</h4><p>Bukti formal: 'Definisikan himpunan objek X (|X| = N) dan himpunan sarang Y (|Y| = k), beserta fungsi f: X -&gt; Y. Karena N &gt; k, menurut prinsip sarang merpati terdapat x_1 != x_2 di X sehingga f(x_1) = f(x_2).'</p>
<h4>Rumus &amp; prosedur</h4><p>Susun bukti dalam urutan: (1) Misalkan..., (2) Definisikan sarang..., (3) Bandingkan |X| dan |Y|, (4) Tarik kesimpulan.</p>
<h4>Contoh &amp; latihan</h4><p>Kerangka untuk 5 titik pada persegi 2x2: misalkan X = 5 titik (N = 5); bagi persegi menjadi 4 persegi kecil 1x1 sebagai sarang Y (k = 4). Karena 5 &gt; 4, ada minimal 2 titik di satu persegi kecil 1x1, yang jarak terjauhnya akar(2). Latihan: Sebutkan 3 elemen yang wajib muncul pada awal bukti tersebut. Kunci: Himpunan 5 titik, partisi menjadi 4 persegi 1x1, dan aturan penempatan titik ke persegi.</p>
<h4>Batas Cakupan</h4><p>Menekankan kerapian sintaks bukti eksistensi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju contoh bukti tertulis lengkap di Subbab B. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Menulis bukti hanya dengan angka tanpa mendefinisikan fungsi pemetaan atau pembagian sarang.</p>
</details>
<details>
<summary><h3>B. Contoh tertulis</h3></summary>
<p><strong>Catatan:</strong> Menyajikan dua contoh bukti tertulis utuh: bukti kontradiksi untuk generalisasi dan bukti eksistensi dua bilangan berselisih kelipatan m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu meniru gaya penulisan bukti formal yang ringkas dan sah.</p>
<h4>Poin bahasan</h4><p>Bukti kontradiksi; pernyataan 'Andaikan tidak...'.</p>
<h4>Definisi &amp; notasi</h4><p>Teorema contoh: Dari setiap n + 1 bilangan bulat, terdapat dua bilangan yang selisihnya habis dibagi n.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca bukti dari kalimat pertama hingga akhir dan identifikasi letak munculnya kontradiksi matematis.</p>
<h4>Contoh &amp; latihan</h4><p>Bukti: Ambil n + 1 bilangan bulat a_1, ..., a_{n+1}. Untuk tiap i, definisikan r_i = a_i mod n pada {0, 1, ..., n-1} (k = n sarang). Karena n + 1 &gt; n, pasti ada i != j dengan r_i = r_j. Maka a_i - a_j = n(q_i - q_j), habis dibagi n. Terbukti. Latihan: Mengapa bagian 'selisih habis dibagi n' harus dibuktikan di akhir? Kunci: Karena kesamaan sisa (r_i = r_j) baru menghasilkan sifat yang diminta setelah dikurangkan.</p>
<h4>Batas Cakupan</h4><p>Model bukti klasik untuk tugas dan ujian matematika diskrit.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan celah logika di Subbab C. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Berhenti di 'dua bilangan punya sisa sama' tanpa menuliskan pengurangan a_i - a_j.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Mengaudit bukti tertulis untuk mendeteksi celah batas (misalnya titik yang jatuh tepat di garis batas partisi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menutup kasus batas sehingga setiap objek terjamin masuk ke tepat satu sarang.</p>
<h4>Poin bahasan</h4><p>Batas tertutup/terbuka pada partisi geometri; pemetaan terdefinisi baik (well-defined).</p>
<h4>Definisi &amp; notasi</h4><p>Aturan konsisten: untuk titik tepat pada garis pembatas antarpersegi kecil, tetapkan konvensi (misalnya masuk ke persegi kiri/bawah).</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan: 'Apakah ada objek yang tidak punya sarang? Apakah ada objek yang punya dua sarang?'</p>
<h4>Contoh &amp; latihan</h4><p>Pada persegi 2x2 yang dibagi 4 bagian 1x1, titik di pusat (1, 1) beririsan dengan keempat kotak. Agar fungsi f well-defined, cukup tetapkan titik batas masuk ke kotak tertentu (atau cukup 'pilih satu kotak yang memuat titik itu', karena setiap kotak tetap berdiameter akar(2)). Latihan: Apakah syarat f tidak melompati objek masih terpenuhi jika kita memilih satu kotak untuk titik batas? Kunci: Ya, setiap titik tetap terpetakan ke tepat satu kotak.</p>
<h4>Batas Cakupan</h4><p>Ketelitian definisi pemetaan pada kasus batas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan perumusan simpulan formal di Subbab D. Sumber: Brualdi (2010), §3.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan titik di garis batas pada bukti geometri sehingga fungsi tidak tegas.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menuliskan akhir bukti yang mengaitkan kembali objek x_1, x_2 ke klaim teorema secara eksplisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimpulkan bukti kontradiksi dengan menyatakan pertentangan yang dicapai.</p>
<h4>Poin bahasan</h4><p>Kalimat 'hal ini bertentangan dengan asumsi'; penanda selesai.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam bukti kontradiksi, jika pengandaian ~P menurunkan kontradiksi, maka P terbukti benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tutup dengan kalimat yang merujuk persis ke pernyataan teorema semula.</p>
<h4>Contoh &amp; latihan</h4><p>Akhir bukti kontradiksi untuk generalisasi: 'Andaikan setiap sarang berisi &lt;= m - 1 objek. Total objek paling banyak k(m - 1) &lt; k(m - 1) + 1 = N, bertentangan dengan jumlah objek sebenarnya. Jadi, minimal satu sarang berisi &gt;= m objek.' Latihan: Apa yang menjadi kontradiksi pada bukti tersebut? Kunci: Total maksimum k(m - 1) lebih kecil dari total sesungguhnya N.</p>
<h4>Batas Cakupan</h4><p>Kejelasan penutup logika bukti.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke perapian akhir simpulan Subbab E. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan 'jadi kontradiksi' tanpa menyebut dua fakta yang saling bertentangan.</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Menjaga kerapian notasi dan menghindari simbol tak terdefinisi di kalimat penutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan penyuntingan akhir sehingga seluruh variabel konsisten dari awal hingga akhir.</p>
<h4>Poin bahasan</h4><p>Konsistensi variabel (N, k, m, i, j); penanda akhir bukti.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap simbol di kalimat simpulan harus pernah diperkenalkan di bagian sebelumnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek silang: apakah huruf yang dipakai untuk sarang (k vs n) berubah di tengah paragraf?</p>
<h4>Contoh &amp; latihan</h4><p>Jika di awal didefinisikan k = 4 persegi dan N = 5 titik, jangan di akhir tiba-tiba menulis 'karena n &gt; m'. Konsisten menulis 'karena N = 5 &gt; k = 4, terdapat dua titik pada satu persegi kecil berjarak &lt;= akar(2)'. Latihan: Apa perbaikan terbaik bila sebuah bukti memakai huruf k untuk dua arti berbeda? Kunci: Ganti salah satu variabel (misalnya k untuk sarang, m untuk target per sarang).</p>
<h4>Batas Cakupan</h4><p>Standar editorial pembuktian Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju taksiran jumlah minimal di Bab 16. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Memakai satu huruf yang sama untuk menyatakan jumlah sarang sekaligus batas isi per sarang.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir jumlah minimal</h2></summary>
<p><strong>Catatan:</strong> Bab 16 memanfaatkan rata-rata N/k sebagai alat taksir cepat bagi batas bawah (floor) dan batas atas minimal (ceil) tanpa membangun konfigurasi rinci.</p>
<details>
<summary><h3>A. Menghitung rata-rata</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai rata-rata mu = N/k dan memahaminya sebagai titik jangkar antara isi minimum dan maksimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung N/k lalu menempatkannya di antara floor(N/k) dan ceil(N/k).</p>
<h4>Poin bahasan</h4><p>Rata-rata aritmetika mu = N/k; hubungan min &lt;= mu &lt;= max.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk sebarang himpunan angka x_1, ..., x_k dengan jumlah N, selalu berlaku min(x_i) &lt;= N/k &lt;= max(x_i).</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi N dengan k dalam desimal satu angka di belakang koma, lalu ambil bilangan bulat tepat di bawah dan tepat di atasnya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 530 suara untuk 6 kandidat (N = 530, k = 6), rata-rata mu = 530/6 ≈ 88,3. Karena suara adalah bilangan bulat, pemenang teratas pasti meraih minimal ceil(88,3) = 89 suara, dan posisi terbawah paling banyak floor(88,3) = 88 suara. Latihan: Hitung kedua batas untuk N = 150 dan k = 4. Kunci: mu = 37,5; minimum &lt;= 37 dan maksimum &gt;= 38.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh distribusi bilangan bulat tak negatif.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju contoh pembanding rata-rata di Subbab B. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Mengira semua kandidat harus mendekati rata-rata 88, padahal satu kandidat bisa meraih 530 dan sisanya 0.</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan distribusi sangat timpang dengan distribusi paling merata yang keduanya memiliki rata-rata mu yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa dua konfigurasi berata-rata sama bisa memiliki max dan min yang sangat berbeda.</p>
<h4>Poin bahasan</h4><p>Distribusi merata (spread &lt;= 1) vs distribusi ekstrem (N, 0, ..., 0).</p>
<h4>Definisi &amp; notasi</h4><p>Batas ceil(N/k) adalah batas terbaik (ketat) karena tercapai oleh distribusi paling merata.</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk dua contoh dengan N = 10, k = 4: (3, 3, 2, 2) dan (10, 0, 0, 0), lalu bandingkan min dan max masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 10, k = 4 (mu = 2,5): pada (3, 3, 2, 2), max = 3 dan min = 2 (tepat batas ketat). Pada (10, 0, 0, 0), max = 10 &gt;= 3 dan min = 0 &lt;= 2 (tetap memenuhi prinsip). Latihan: Buat satu konfigurasi untuk N = 11, k = 3 yang tepat mencapai batas min dan max sekaligus. Kunci: (4, 4, 3), dengan min = floor(11/3) = 3 dan max = ceil(11/3) = 4.</p>
<h4>Batas Cakupan</h4><p>Visualisasi ketajaman batas rata-rata.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil taksiran di Subbab C. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap distribusi merata selalu terjadi secara nyata.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji apakah batas bawah atau atas sudah dibulatkan ke arah yang sah untuk bilangan bulat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghindari pembulatan biasa (nearest integer) ketika yang dibutuhkan adalah ceil atau floor.</p>
<h4>Poin bahasan</h4><p>Pembulatan biasa vs pembulatan ke atas (ceil) dan ke bawah (floor).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk batas maksimum minimal gunakan ceil (selalu ke atas untuk pecahan apa pun, walau 88,01 -&gt; 89). Untuk batas minimum maksimal gunakan floor (walau 88,99 -&gt; 88).</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah memakai aturan pembulatan 0,5; selalu gunakan arah ceil untuk jaminan minimal terbesar.</p>
<h4>Contoh &amp; latihan</h4><p>Jika mu = 101/5 = 20,2, pembulatan biasa memberi 20 yang SALAH sebagai jaminan maksimum (karena 20 x 5 = 100 &lt; 101). Nilai benar: ceil(20,2) = 21. Latihan: Untuk mu = 79/4 = 19,75, berapakah batas maksimum untuk sarang terkecil (floor)? Kunci: floor(19,75) = 19 (bukan 20).</p>
<h4>Batas Cakupan</h4><p>Pencegahan kekeliruan pembulatan paling umum.</p>
<h4>Keterkaitan</h4><p>Menuju penulisan simpulan taksiran di Subbab D. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Membulatkan 20,2 menjadi 20 atau 19,75 menjadi 20.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum hasil taksiran minimal dan maksimal dalam kalimat yang tegas dan dapat diaudit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan klaim 'paling sedikit' (ceil) dan 'paling banyak' (floor) pada pelaporan data.</p>
<h4>Poin bahasan</h4><p>Pola laporan dua arah (batas bawah &amp; batas atas).</p>
<h4>Definisi &amp; notasi</h4><p>Pernyataan rangkap: sarang terisi terbanyak &gt;= ceil(N/k), sedangkan sarang terisi tersedikit &lt;= floor(N/k).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis mu, lalu sebutkan kedua batas secara terpisah dengan satuan objek.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 530 suara di 6 kandidat: rata-rata 88,3 suara. 'Pasti ada kandidat dengan minimal 89 suara, dan pasti ada kandidat dengan maksimal 88 suara.' Latihan: Tulis simpulan rangkap untuk 42 peserta di 5 tim. Kunci: 'Rata-rata 8,4; pasti ada tim berisi minimal 9 peserta dan pasti ada tim berisi paling banyak 8 peserta.'</p>
<h4>Batas Cakupan</h4><p>Format komunikasi kuantitatif yang ringkas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan identifikasi sarang taksiran di Subbab E. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan kedua klaim menjadi satu kalimat membingungkan tanpa membedakan sarang terbanyak dan tersedikit.</p>
</details>
<details>
<summary><h3>E. Latihan menentukan sarang</h3></summary>
<p><strong>Catatan:</strong> Melatih pemilihan k untuk menaksir kepadatan terendah atau tertinggi pada data tabel dan survei.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan pembagi k dari dimensi pengelompokan yang relevan.</p>
<h4>Poin bahasan</h4><p>Dimensi waktu (jam/hari/bulan), wilayah (provinsi/kecamatan), atau divisi.</p>
<h4>Definisi &amp; notasi</h4><p>Taksiran terketat muncul ketika k sesuai jumlah kelompok partisi yang saling lepas.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: apakah seluruh N objek terbagi habis tanpa tumpang tindih ke dalam k kelompok tersebut?</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah klinik melayani 215 pasien dalam 5 hari kerja (Senin-Jumat). Maka k = 5 hari dan minimal ada 1 hari dengan ceil(215/5) = 43 pasien. Latihan: Jika ada 8 jam layanan per hari, berapakah taksiran minimal jumlah pasien pada jam tersibuk di hari tersibuk itu? Kunci: N = 43 (pada hari tersibuk), k = 8 jam =&gt; ceil(43/8) = 6 pasien dalam satu jam.</p>
<h4>Batas Cakupan</h4><p>Pengaplikasian berjenjang (hari lalu jam).</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan akhir jumlah objek di Subbab F. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Membagi langsung 215 dengan 8 alih-alih 5 x 8 = 40.</p>
</details>
<details>
<summary><h3>F. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi taksiran berjenjang: ceil(ceil(N/k_1)/k_2) = ceil(N/(k_1 * k_2)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa bahwa taksiran dua tahap setara dengan satu tahap perkalian.</p>
<h4>Poin bahasan</h4><p>Sifat bersarang fungsi ceil untuk bilangan bulat positif.</p>
<h4>Definisi &amp; notasi</h4><p>Identitas: untuk N, k_1, k_2 bulat positif, ceil(ceil(N/k_1)/k_2) = ceil(N/(k_1 * k_2)).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua sisi pada kasus klinik (N = 215, k_1 = 5, k_2 = 8) dan cocokkan hasilnya.</p>
<h4>Contoh &amp; latihan</h4><p>Dua tahap: ceil(215/5) = 43, lalu ceil(43/8) = 6. Satu tahap: k = 5 x 8 = 40 slot jam, ceil(215/40) = ceil(5,375) = 6. Hasil identik! Latihan: Uji apakah dua tahap dan satu tahap sama untuk N = 100, k_1 = 3, k_2 = 4. Kunci: ceil(ceil(100/3)/4) = ceil(34/4) = 9; ceil(100/12) = 9 (identik).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 tentang konsistensi taksiran bersarang.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju gabungan sarang dan hitung di Bab 17. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pembulatan desimal antara (misal 215/5 ≈ 43 lalu mengira ceil tidak perlu lagi).</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan sarang dan hitung</h2></summary>
<p><strong>Catatan:</strong> Bab 17 memadukan prinsip sarang merpati (Buku 06) dengan teknik pencacahan sebelumnya (aturan perkalian, permutasi, dan kombinasi dari Buku 01-05) untuk menghitung N atau k terlebih dahulu.</p>
<details>
<summary><h3>A. Membaca soal</h3></summary>
<p><strong>Catatan:</strong> Mengenali ciri soal gabungan yang membutuhkan perhitungan N atau k secara tidak langsung lewat kombinatorika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kapan k langsung diberikan dan kapan k harus dihitung dulu dengan C(n,r) atau pangkat.</p>
<h4>Poin bahasan</h4><p>Nilai k berupa jumlah subhimpunan, jumlah pasangan, atau jumlah kode.</p>
<h4>Definisi &amp; notasi</h4><p>Pada soal gabungan, objek N dan/atau sarang k berupa hasil pencacahan dari Buku 01-05.</p>
<h4>Rumus &amp; prosedur</h4><p>Garis bawahi dua frasa: (1) 'berapa banyak kemungkinan label/kelompok', (2) 'berapa minimal agar pasti sama'.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: 'Setiap siswa memilih tepat 2 dari 5 klub olahraga. Minimal berapa siswa agar pasti ada 2 siswa dengan pilihan klub yang identik?' Di sini jumlah sarang tidak disebut langsung, melainkan harus dihitung dulu sebagai C(5, 2). Latihan: Sebutkan teknik pencacahan untuk menghitung sarang bila seorang siswa memilih 3 huruf berbeda berurutan dari 4 huruf. Kunci: Permutasi P(4, 3) = 24 sarang.</p>
<h4>Batas Cakupan</h4><p>Pengenalan soal lintas-bab Buku 01-06.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju langkah perhitungan awal di Subbab B. Sumber: Rosen (2019), §6.2-6.3.</p>
<h4>Kesalahan umum</h4><p>Mengira k = 5 pada contoh pilihan 2 klub dari 5 klub.</p>
</details>
<details>
<summary><h3>B. Menghitung dulu</h3></summary>
<p><strong>Catatan:</strong> Menerapkan aturan perkalian, C(n, r), P(n, r), atau 2^n untuk memperoleh nilai eksak k (atau N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah sarang gabungan tanpa menggelembungkan atau menguranginya.</p>
<h4>Poin bahasan</h4><p>C(n, r) untuk pilihan tak terurut; n^r untuk kode berulang; 2^n - 1 untuk subhimpunan tak kosong.</p>
<h4>Definisi &amp; notasi</h4><p>Ketepatan tahap hitung menentukan kebenaran tahap prinsip sarang merpati berikutnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan cek urutan dan pengulangan sebelum memilih rumus: apakah {A, B} = {B, A}? Apakah pengulangan diizinkan?</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal 2 dari 5 klub: urutan tak penting dan tanpa ulang =&gt; k = C(5, 2) = 10 pasangan klub. Untuk kode PIN 2 digit angka (0-9) dengan ulang diizinkan =&gt; k = 10^2 = 100 kode. Latihan: Hitung jumlah sarang jika tiap orang memilih tepat 1 hingga 3 buku dari 3 buku (minimal 1 buku dipilih). Kunci: 2^3 - 1 = 7 pilihan tak kosong.</p>
<h4>Batas Cakupan</h4><p>Fokus pada keakuratan angka sebelum PHP.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju penerapan prinsip di Subbab C. Sumber: Brualdi (2010), §2.4 &amp; §3.1.</p>
<h4>Kesalahan umum</h4><p>Memakai P(5, 2) = 20 padahal pilihan klub tidak memperhatikan urutan.</p>
</details>
<details>
<summary><h3>C. Memakai prinsip</h3></summary>
<p><strong>Catatan:</strong> Memasukkan nilai k (dan/atau N) hasil perhitungan ke rumus dasar N &gt;= k + 1 atau generalisasi N &gt;= k(m - 1) + 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuntaskan soal gabungan hingga memperoleh angka minimal akhir.</p>
<h4>Poin bahasan</h4><p>Integrasi k hasil kombinatorika ke rumus PHP.</p>
<h4>Definisi &amp; notasi</h4><p>Setelah k eksak ditemukan: (a) jaminan 2 objek sama butuh N = k + 1; (b) jaminan m objek sama butuh N = k(m - 1) + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis nilai k secara eksplisit, nyatakan target m, lalu hitung k(m - 1) + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Melanjutkan soal 2 dari 5 klub (k = 10): untuk menjamin 2 siswa memilih pasangan klub identik, perlu N = 10 + 1 = 11 siswa. Untuk menjamin 3 siswa memilih pasangan klub identik, perlu N = 10(3 - 1) + 1 = 21 siswa. Latihan: Jika ada k = 100 kode PIN 2 digit, berapa minimal pengguna agar pasti ada 4 pengguna ber-PIN sama? Kunci: N = 100(4 - 1) + 1 = 301 pengguna.</p>
<h4>Batas Cakupan</h4><p>Mencakup target m = 2 maupun m &gt;= 3.</p>
<h4>Keterkaitan</h4><p>Menyiapkan perumusan kalimat simpulan di Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan 1 pada langkah akhir sehingga hanya mendapat skenario terburuk.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyatukan hasil pencacahan dan kesimpulan kepastian dalam satu alur kalimat utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan bukti dua tahap secara jernih agar pembaca tahu asal angka k.</p>
<h4>Poin bahasan</h4><p>Alur kalimat: hitung k -&gt; terapkan PHP -&gt; kesimpulan.</p>
<h4>Definisi &amp; notasi</h4><p>Bukti lengkap dua tahap tidak boleh menyembunyikan rumus pencacahan yang melahirkan nilai k.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua kalimat berurutan: kalimat 1 menyatakan nilai k beserta rumusnya; kalimat 2 menyatakan kesimpulan kepastian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh rapi: 'Banyaknya kemungkinan pilihan 2 klub dari 5 klub adalah C(5, 2) = 10. Karena terdapat 21 siswa (lebih dari 10 x 2 = 20), pasti terdapat minimal 3 siswa yang memilih pasangan klub yang sama.' Latihan: Tulis simpulan dua tahap untuk 10 kode warna (2 warna dari 5, boleh sama? tidak, C(5,2)=10) dengan 11 benda. Kunci: 'Banyaknya pasangan warna berbeda C(5, 2) = 10; dengan 11 benda (11 &gt; 10), pasti ada minimal 2 benda berpasangan warna sama.'</p>
<h4>Batas Cakupan</h4><p>Standar komunikasi soal gabungan.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan jumlah objek di Subbab E. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Hanya menulis '11 siswa' tanpa menuliskan nilai k = C(5, 2) = 10.</p>
</details>
<details>
<summary><h3>E. Memeriksa jumlah objek</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi apakah semua kombinasi pada hasil hitung benar-benar sah dan tidak melanggar aturan tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kasus terlarang (misal 'dua klub yang jadwalnya bentrok') sebelum menghitung k.</p>
<h4>Poin bahasan</h4><p>Penyesuaian k efektif akibat larangan (Buku 05).</p>
<h4>Definisi &amp; notasi</h4><p>Jika terdapat b kombinasi terlarang dari total C(n, r), maka sarang efektif menjadi k = C(n, r) - b.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangi dulu pasangan terlarang dari k sebelum mengalikan k(m - 1) + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Bila klub A dan B bentrok jadwal sehingga tak boleh dipilih bersama, maka k turun dari 10 menjadi 10 - 1 = 9 pilihan sah. Minimal siswa untuk jaminan 2 pilihan identik ikut turun dari 11 menjadi 9 + 1 = 10 siswa. Latihan: Jika ada 2 pasangan klub bentrok dari 10 pasangan, berapa minimal siswa agar ada 3 siswa berpilihan sama? Kunci: k = 10 - 2 = 8, sehingga N = 8(2) + 1 = 17 siswa.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 yang menyatukan prinsip komplemen dan sarang merpati.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus terpadu lemari arsip di Bab 18. Sumber: Brualdi (2010), §3.1.</p>
<h4>Kesalahan umum</h4><p>Melupakan pengurangan pasangan terlarang sehingga menghasilkan taksiran N_min terlalu besar.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus lemari arsip</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menerapkan seluruh konsep Buku 06 pada satu studi kasus terpadu lemari arsip kantor: 4 kategori dokumen dikali 3 tingkat prioritas membentuk 12 map (sarang).</p>
<details>
<summary><h3>A. Membaca data berkas</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi parameter kasus lemari arsip: 4 kategori dokumen (Keuangan, SDM, Operasional, Legal) dan 3 tingkat prioritas (Tinggi, Sedang, Rendah).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan berkas sebagai objek N dan kombinasi (kategori, prioritas) sebagai sarang k.</p>
<h4>Poin bahasan</h4><p>4 kategori x 3 prioritas = 12 map (sarang); total berkas yang diarsipkan N.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap berkas diberi tepat satu kategori dan tepat satu tingkat prioritas, sehingga pemetaan f: Berkas -&gt; Map bersifat total dan tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat matriks 4 x 3 berisi 12 sel map sebagai wadah penyimpanan seluruh berkas.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam satu bulan masuk N = 65 berkas ke lemari arsip berisi 4 kategori x 3 prioritas = 12 map. Latihan: Jika kantor menambah 1 kategori baru (TI) tanpa mengubah tingkat prioritas, berapa total map (sarang) sekarang? Kunci: 5 x 3 = 15 map.</p>
<h4>Batas Cakupan</h4><p>Satu studi kasus konsisten sepanjang Bab 18.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju pengelompokan berkas di Subbab B. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan 4 + 3 = 7 map alih-alih mengalikan 4 x 3 = 12 map.</p>
</details>
<details>
<summary><h3>B. Mengelompokkan</h3></summary>
<p><strong>Catatan:</strong> Menghitung kapasitas rata-rata, batas minimal isi map terpadat, dan batas maksimal isi map tersepi untuk N = 65 dan k = 12.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan ceil(65/12), floor(65/12), serta menghitung ambang peringatan kapasitas map.</p>
<h4>Poin bahasan</h4><p>N = 65, k = 12; ceil(65/12) = 6; floor(65/12) = 5.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan N = 65 dan k = 12: mu = 65/12 ≈ 5,42; sehingga ceil(65/12) = 6 dan floor(65/12) = 5.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi 65 dengan 12 (hasil 5 sisa 5). Cek skenario terburuk sebelum map ke-6: 5 x 12 = 60 berkas; 5 berkas tersisa memaksa minimal satu map mencapai &gt;= 6 berkas.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 65 berkas di 12 map: pasti ada minimal satu map memuat sekurang-kurangnya 6 berkas (karena 65 &gt; 60), dan pasti ada minimal satu map memuat paling banyak 5 berkas. Jika sebuah map maksimal menampung 8 berkas, berapa berkas masuk agar pasti ada minimal satu map penuh (8 berkas)? N = 12(8 - 1) + 1 = 85 berkas. Latihan: Bila hanya ada N = 10 berkas masuk (10 &lt; 12), berapa minimal map yang pasti kosong? Kunci: 12 - 10 = 2 map kosong.</p>
<h4>Batas Cakupan</h4><p>Analisis langsung, invers, dan kebalikan sarang kosong pada kasus yang sama.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju penarikan simpulan operasional di Subbab C. Sumber: Brualdi (2010), §3.2.</p>
<h4>Kesalahan umum</h4><p>Menghitung ambang penuh 8 berkas sebagai 12 x 8 + 1 = 97 alih-alih 12 x 7 + 1 = 85.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan temuan numerik N = 65, k = 12 ke pernyataan keputusan manajemen arsip yang sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan apa yang dijamin pasti oleh data dan apa yang tidak dapat disimpulkan tanpa audit manual.</p>
<h4>Poin bahasan</h4><p>Jaminan eksistensi vs ketidakpastian identitas map.</p>
<h4>Definisi &amp; notasi</h4><p>Dari N = 65 dan k = 12, kita pasti tahu ada map berisi &gt;= 6 berkas, tetapi kita tidak tahu apakah map itu Keuangan-Tinggi atau SDM-Rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua poin: (1) kepastian numerik untuk perencanaan ruang; (2) keterbatasan non-konstruktif yang memerlukan pelabelan fisik.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan manajerial: 'Dengan 65 berkas dan 12 map, pasti terdapat minimal satu map berisi minimal 6 berkas, tetapi audit fisik tetap diperlukan untuk mengetahui map mana yang paling penuh.' Untuk mencegah map meluap (batas 8 berkas), alarm pemantauan wajib aktif sebelum total mencapai 85 berkas. Latihan: Bolehkah manajer menyimpulkan bahwa semua 12 map sudah pasti terisi minimal 5 berkas? Kunci: Tidak boleh; seluruh 65 berkas bisa saja berada di 1 map Keuangan-Tinggi dan 11 map lain kosong.</p>
<h4>Batas Cakupan</h4><p>Menghubungkan teori eksistensi ke tata kelola dokumen.</p>
<h4>Keterkaitan</h4><p>Menyiapkan format pelaporan ringkas di Subbab D. Sumber: Rosen (2019), §6.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan seluruh 12 map terisi merata 5 atau 6 berkas.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Merancang ringkasan laporan satu paragraf berisi parameter k, N, ceil(N/k), floor(N/k), dan ambang kapasitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan angka utama kasus secara transparan dan mudah diperiksa ulang.</p>
<h4>Poin bahasan</h4><p>Struktur laporan: Ruang lingkup, Parameter, Temuan Pasti, Rekomendasi.</p>
<h4>Definisi &amp; notasi</h4><p>Keterlacakan angka: setiap rekomendasi ambang kapasitas diturunkan dari rumus k(m - 1) + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun 4 baris metrik ringkas: Map (k = 12), Berkas (N = 65), Minimal Map Terpadat (6), Ambang Map Penuh 8 (85).</p>
<h4>Contoh &amp; latihan</h4><p>Laporan ringkas: 'Lemari arsip memiliki 12 map (4 kategori x 3 prioritas). Dari 65 berkas aktif, rata-rata 5,42 berkas/map; dijamin minimal satu map memuat &gt;= 6 berkas dan minimal satu map memuat &lt;= 5 berkas. Ambang kepastian tercapainya kapasitas 8 berkas/map adalah 85 berkas.' Latihan: Jika kapasitas map dinaikkan ke 10 berkas, berapakah ambang kepastian barunya? Kunci: 12(10 - 1) + 1 = 109 berkas.</p>
<h4>Batas Cakupan</h4><p>Format pelaporan praktis kasus puncak.</p>
<h4>Keterkaitan</h4><p>Menutup analisis kasus sebelum rangkuman seluruh buku di Subbab E. Sumber: Brualdi (2010), §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Menulis ambang kapasitas baru tanpa menyertakan rumus k(m - 1) + 1.</p>
</details>
<details>
<summary><h3>E. Menuliskan simpulan</h3></summary>
<p><strong>Catatan:</strong> Merangkum keseluruhan peta konsep Buku 06 (bentuk dasar, generalisasi, kebalikan, aplikasi bilangan/tanggal/graf/barisan, dan gabungan hitung).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih varian prinsip sarang merpati yang paling tepat untuk masalah baru di buku lanjutan.</p>
<h4>Poin bahasan</h4><p>Sintesis seluruh Bab 1-18 Buku 06.</p>
<h4>Definisi &amp; notasi</h4><p>Empat pilar Buku 06: (1) N &gt; k =&gt; &gt;= 2 sama; (2) ceil(N/k) dan k(m - 1) + 1; (3) N &lt; k =&gt; &gt;= k - N kosong dan floor(N/k); (4) pemilihan sarang cerdas dan gabungan pencacahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun satu lembar contekan berisi 4 pilar tersebut lengkap dengan syarat berlakunya masing-masing.</p>
<h4>Contoh &amp; latihan</h4><p>Rangkuman akhir: Gunakan N &gt; k untuk tumbukan sederhana, ceil(N/k) untuk minimal maksimum, floor(N/k) atau N &lt; k untuk batas minimum dan sarang kosong, serta hitung k lebih dulu dengan teknik Buku 01-05 pada soal gabungan. Latihan: Jika Anda ingin menjamin minimal satu dari 12 map arsip berisi &gt;= 6 berkas, berapa berkas minimal? Kunci: 12(6 - 1) + 1 = 61 berkas.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 06.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 06 dan menyelesaikan Rumpun 01. Prinsip dan Pemilihan Dasar. Sumber: Rosen (2019), §6.2; Brualdi (2010), §3.1-3.2.</p>
<h4>Kesalahan umum</h4><p>Mengakhiri pembelajaran tanpa membedakan arah ceil (minimal maksimum) dan floor (maksimal minimum).</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks kombinatorika dan matematika diskrit resmi yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (5th ed., §2.4 Combinations of Sets &amp; Ch. 3 / §3.1-3.3 The Pigeonhole Principle). Pearson Education.</li>
<li>Levin, O. (2019). <em>Discrete Mathematics: An Open Introduction</em> (§1.2 Binomial Coefficients &amp; §1.3 Combinations and Permutations). University of Northern Colorado. <a href="https://discrete.openmathbooks.org/dmoi2/">https://discrete.openmathbooks.org/dmoi2/</a></li>
<li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., §6.2 The Pigeonhole Principle &amp; §6.3 Permutations and Combinations). McGraw-Hill Education.</li>
</ul>
</details>

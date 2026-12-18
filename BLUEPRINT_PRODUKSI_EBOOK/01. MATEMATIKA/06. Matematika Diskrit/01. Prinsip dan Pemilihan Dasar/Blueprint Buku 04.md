<h1>Permutasi Lingkaran dan Bersyarat</h1>

<h2>Daftar Bab Buku 04</h2>
<p><strong>Batas Cakupan:</strong> permutasi lingkaran (siklis), permutasi kalung (refleksi), dan permutasi bersyarat seperti objek patokan, blok berdampingan, posisi terlarang, urutan relatif tetap, posisi saling berhadapan, pemisahan jenis, tabel partisi kasus, serta kajian kasus rapat keluarga. Kombinasi, prinsip sarang merpati, dan inklusi-eksklusi umum diserahkan ke Buku 05 sampai Buku 08.</p>
<ol>
<li>Bab 1: Gagasan permutasi lingkaran</li>
<li>Bab 2: Mengapa dibagi banyak posisi</li>
<li>Bab 3: Permutasi lingkaran dengan patokan</li>
<li>Bab 4: Permutasi lingkaran berpasangan</li>
<li>Bab 5: Permutasi dengan blok berdampingan</li>
<li>Bab 6: Permutasi dengan posisi terlarang</li>
<li>Bab 7: Permutasi dengan urutan tetap</li>
<li>Bab 8: Permutasi kalung</li>
<li>Bab 9: Permutasi bersyarat pada meja bundar</li>
<li>Bab 10: Permutasi dengan pemisahan jenis</li>
<li>Bab 11: Tabel kasus permutasi bersyarat</li>
<li>Bab 12: Kesalahan umum permutasi bersyarat</li>
<li>Bab 13: Latihan permutasi lingkaran</li>
<li>Bab 14: Latihan permutasi blok</li>
<li>Bab 15: Soal cerita susunan meja</li>
<li>Bab 16: Membandingkan lingkaran dan linear</li>
<li>Bab 17: Gabungan syarat ganda</li>
<li>Bab 18: Kajian kasus susunan rapat keluarga</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan permutasi lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab 1 membangun intuisi bahwa susunan di sekeliling meja bundar bergantung pada urutan tetangga relatif, bukan nomor kursi mutlak, sehingga pergeseran rotasi tidak menciptakan susunan baru.</p>
<details>
<summary><h3>A. Putaran dianggap sama</h3></summary>
<p><strong>Catatan:</strong> Mengenali kesetaraan rotasi pada susunan melingkar tanpa kursi bernomor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah dua diagram meja bundar mewakili susunan yang sama akibat pergeseran searah jarum jam.</p>
<h4>Poin bahasan</h4><p>Konsep relasi tetangga kiri-kanan; definisi rotasi siklis; pembedaan posisi relatif dan posisi mutlak.</p>
<h4>Definisi &amp; notasi</h4><p>Dua susunan siklis s1 dan s2 ekuivalen bila s2 diperoleh dari menggeser semua elemen s1 sejumlah k langkah ke arah yang sama (mod n).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah cek: (1) pilih satu objek A sebagai awal; (2) baca urutan searah jarum jam dari A pada diagram pertama dan kedua; (3) jika deretnya sama persis, kedua susunan identik.</p>
<h4>Contoh &amp; latihan</h4><p>Diagram (A-B-C-D) dan (C-D-A-B) sama-sama memiliki urutan searah jarum jam A, B, C, D sehingga dianggap satu susunan. Latihan: Apakah (A-D-C-B) sama dengan (A-B-C-D) pada meja rapat? Kunci: Berbeda, karena pada (A-D-C-B) tetangga kanan A adalah D, bukan B.</p>
<h4>Batas Cakupan</h4><p>Khusus objek berbeda di meja bundar berorientasi searah jarum jam tanpa refleksi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 sebelum masuk ke kasus numerik tiga orang pada Subbab B. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap pergeseran satu kursi menghasilkan formasi baru layaknya barisan lurus.</p>
</details>
<details>
<summary><h3>B. Contoh tiga orang di meja</h3></summary>
<p><strong>Catatan:</strong> Mencacah manual seluruh formasi berbeda bagi tepat tiga orang (Ani, Budi, Citra) di meja bundar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan keenam permutasi linear tiga orang dan mengelompokkannya menjadi tepat dua formasi melingkar.</p>
<h4>Poin bahasan</h4><p>Enumerasi 3! = 6 baris; pengelompokan rotasi; verifikasi arah baca searah jarum jam.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n = 3: himpunan kelas ekuivalensi berisi 3! / 3 = (3 - 1)! = 2 susunan siklis berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis semua 6 baris (ABC, BCA, CAB, ACB, CBA, BAC), lalu satukan yang menghasilkan deret siklis sama ketika dibaca dari A.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 3 orang di meja bundar (Ani, Budi, Citra): kelompok 1 memuat {ABC, BCA, CAB} (Budi di kiri Ani) dan kelompok 2 memuat {ACB, CBA, BAC} (Citra di kiri Ani). Jadi hanya ada 2 susunan berbeda. Latihan: Gambar ulang dua formasi itu bila dibaca berlawanan jarum jam dari Citra. Kunci: (C-A-B) dan (C-B-A), tetap 2 susunan.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada n = 3 orang berbeda tanpa syarat tambahan.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip rotasi Subbab A pada ukuran terkecil nontrivial sebelum perumusan umum di Subbab C. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung 3! = 6 susunan meja karena lupa menyatukan rotasi siklis.</p>
</details>
<details>
<summary><h3>C. Menuliskan rumusnya</h3></summary>
<p><strong>Catatan:</strong> Merumuskan ekspresi umum permutasi melingkar untuk n objek berbeda sebagai (n - 1)!.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan rumus P_siklis(n) = (n - 1)! beserta syarat domain bilangan bulat n &gt;= 1.</p>
<h4>Poin bahasan</h4><p>Notasi faktorial; formula (n - 1)!; evaluasi nilai untuk n = 1, 2, 3, 4, 5.</p>
<h4>Definisi &amp; notasi</h4><p>P_siklis(n) = (n - 1)! dengan n bilangan asli, di mana 0! = 1 sehingga untuk n = 1 hanya terdapat 1 susunan.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi n ke n - 1, kemudian kalikan (n - 1) x (n - 2) x ... x 1. Pastikan kursi identik dan refleksi tidak disamakan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 5 peserta seminar di meja bundar: P_siklis(5) = (5 - 1)! = 4! = 24 susunan berbeda. Latihan: Hitung P_siklis(6) dan P_siklis(1). Kunci: 5! = 120 dan 0! = 1.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk objek unik tanpa syarat blok, larangan, atau refleksi kalung.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi temuan n = 3 di Subbab B dan mendasari uji hasil di Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menulis rumus menjadi n! - 1 alih-alih (n - 1)! sehingga angkanya meleset jauh.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi angka hasil rumus siklis dengan membandingkan nilai kasus kecil dan batas kewajaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan perhitungan (n - 1)! dengan uji perbandingan terhadap (n - 1)!, n!, dan nilai sebelumnya.</p>
<h4>Poin bahasan</h4><p>Uji monoton; rasio rekurensi P_siklis(n) = (n - 1) x P_siklis(n - 1); sanity check satuan.</p>
<h4>Definisi &amp; notasi</h4><p>Hubungan rekursif: P_siklis(n + 1) = n x P_siklis(n) untuk semua n &gt;= 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika jawaban untuk n baru telah didapat, bagi dengan (n - 1) dan pastikan nilainya sama persis dengan P_siklis(n - 1).</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui P_siklis(4) = 6. Saat menghitung P_siklis(5), cek 24 / 4 = 6 (cocok). Jika ada klaim P_siklis(5) = 120, uji 120 / 4 = 30 != 6 sehingga salah. Latihan: Periksa klaim P_siklis(6) = 720. Kunci: Salah, 720 adalah 6!; hasil benar 5! = 120.</p>
<h4>Batas Cakupan</h4><p>Terfokus pada pemeriksaan hasil dasar tanpa syarat tambahan.</p>
<h4>Keterkaitan</h4><p>Menguji penerapan rumus Subbab C sebelum latihan mandiri Subbab E. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Langsung percaya pada keluaran kalkulator tanpa memeriksa apakah yang ditekan tombol n! atau (n - 1)!.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Melatih penghitungan susunan melingkar sederhana untuk n antara 2 sampai 7 pada berbagai situasi nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal dasar penyusunan melingkar secara akurat tanpa tertukar dengan susunan baris.</p>
<h4>Poin bahasan</h4><p>Soal kontekstual jamuan, diskusi, dan permainan papan; identifikasi nilai n dari teks.</p>
<h4>Definisi &amp; notasi</h4><p>Kata kunci 'melingkar', 'meja bundar tanpa nomor', dan 'mengelilingi api unggun' menandakan model P_siklis(n) = (n - 1)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca soal, hitung total objek unik n, pastikan tidak ada kendala posisi, lalu hitung (n - 1)!.</p>
<h4>Contoh &amp; latihan</h4><p>Tujuh mahasiswa duduk mengelilingi meja diskusi bulat: (7 - 1)! = 6! = 720 susunan. Latihan: Empat pemain catur memilih urutan kursi melingkar di ruangan bundar. Berapa susunan mungkin? Kunci: 3! = 6 susunan.</p>
<h4>Batas Cakupan</h4><p>Belum mencakup pasangan berdampingan, kursi bernomor, atau kalung.</p>
<h4>Keterkaitan</h4><p>Memantapkan penguasaan Bab 1 sebelum pemeriksaan ekuivalensi rotasi di Subbab F. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Memasukkan meja sebagai bagian dari n sehingga menghitung 8 objek alih-alih 7 peserta.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Melatih kepekaan membedakan putaran yang identik dari pembalikan arah yang berbeda pada meja bundar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan dua susunan melingkar sama lewat sudut rotasi atau berbeda lewat pasangan tetangga.</p>
<h4>Poin bahasan</h4><p>Uji sudut 360/n derajat; penomoran relatif searah jarum jam; deteksi cerminan.</p>
<h4>Definisi &amp; notasi</h4><p>Rotasi sebesar k posisi menjaga pasangan terurut (x, kanan(x)) tetap sama bagi seluruh elemen x.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar pasangan (objek -&gt; tetangga kanan) untuk kedua diagram. Jika himpunan pasangan identik, keduanya adalah putaran yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan X=(P,Q,R,S) dan Y=(R,S,P,Q): pasangan kanan X adalah {(P,Q),(Q,R),(R,S),(S,P)}, sama persis dengan Y, maka identik. Latihan: Apakah Z=(P,S,R,Q) merupakan putaran dari X? Kunci: Tidak, pasangan kanan P pada Z adalah S (bukan Q), itu cerminan.</p>
<h4>Batas Cakupan</h4><p>Hanya mengevaluasi kesetaraan rotasi pada susunan satu lingkaran.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar pembuktian pembagian n pada Bab 2. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan urutan berlawanan jarum jam dengan rotasi pada rapat manusia.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Mengapa dibagi banyak posisi</h2></summary>
<p><strong>Catatan:</strong> Bab 2 menjelaskan dasar kombinatoris aturan pembagian (division rule) yang mengubah n! permutasi linear menjadi (n - 1)! permutasi melingkar.</p>
<details>
<summary><h3>A. Memutar susunan yang sama</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa satu formasi melingkar dapat 'dipotong' di n tempat berbeda untuk menghasilkan n barisan lurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguraikan satu diagram lingkaran menjadi tepat n permutasi linear berbeda melalui rotasi.</p>
<h4>Poin bahasan</h4><p>Operasi potong-buka lingkaran; pergeseran indeks siklis; ukuran orbit rotasi.</p>
<h4>Definisi &amp; notasi</h4><p>Jika suatu konfigurasi melingkar dipotong sebelum elemen ke-k (k = 1..n), terbentuk n barisan lurus unik.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar lingkaran berlabel; mulai baca dari posisi 1, lalu posisi 2, hingga posisi n; catat seluruh n deret linear yang muncul.</p>
<h4>Contoh &amp; latihan</h4><p>Lingkaran (A-B-C-D) menghasilkan 4 barisan saat dipotong di tiap celah: ABCD, BCDA, CDAB, DABC. Latihan: Tuliskan semua barisan lurus dari lingkaran (1-2-3-4-5). Kunci: 12345, 23451, 34512, 45123, 51234 (total 5 barisan).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada objek unik; belum meninjau pola berulang yang memperkecil orbit.</p>
<h4>Keterkaitan</h4><p>Menjadi bukti visual awal bagi Subbab B. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Berhenti memotong sebelum seluruh n celah selesai sehingga ukuran kelas terasa kurang dari n.</p>
</details>
<details>
<summary><h3>B. Contoh empat orang</h3></summary>
<p><strong>Catatan:</strong> Menerapkan pengelompokan rotasi penuh pada n = 4 orang (Dina, Eko, Fani, Gilang) hingga diperoleh 24 / 4 = 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa 4! = 24 barisan terbagi rata menjadi 6 kelompok yang masing-masing memuat 4 rotasi.</p>
<h4>Poin bahasan</h4><p>Prinsip pembagian 24 / 4 = 6; representasi tabel 6 baris x 4 kolom.</p>
<h4>Definisi &amp; notasi</h4><p>Banyak kelas ekuivalensi = |Himpunan Linear| / |Ukuran Kelas| = 4! / 4 = 24 / 4 = 6.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan satu wakil per kelompok (yang dimulai dari Dina), lalu daftarkan 3! = 6 pilihan posisi bagi Eko, Fani, Gilang.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 4 orang di meja bundar (Dina, Eko, Fani, Gilang): terdapat 4! = 24 susunan lurus. Karena tiap susunan melingkar muncul 4 kali (dimulai dari D, E, F, atau G), banyak susunan melingkar berbeda adalah 24 / 4 = 6. Latihan: Jika wakil kelompok selalu diawali Eko, sebutkan 2 contoh susunan berbeda. Kunci: Misalnya (E-D-F-G) dan (E-F-D-G).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada tepat n = 4 orang tanpa syarat berdampingan.</p>
<h4>Keterkaitan</h4><p>Memperluas contoh n = 3 pada Bab 1B ke n = 4 sebelum pemeriksaan Subbab C. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Membagi 24 dengan 2 atau 3 karena salah menduga ukuran satu kelompok rotasi.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menggunakan perkalian balik untuk membuktikan bahwa jumlah kelompok x n selalu tepat sama dengan n!.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji kebenaran aturan pembagian melalui identitas P_siklis(n) x n = n!.</p>
<h4>Poin bahasan</h4><p>Uji perkalian balik; verifikasi ketidakadaan tumpang tindih antarkelompok.</p>
<h4>Definisi &amp; notasi</h4><p>Karena semua kelas saling lepas dan berukuran sama (n), maka n x (n - 1)! = n!.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan jawaban permutasi siklis Anda dengan n. Bila hasilnya tidak sama dengan n!, periksa kembali hitungan faktorialnya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 6, hasil 120 diverifikasi lewat 120 x 6 = 720 = 6! (benar). Latihan: Cek klaim permutasi siklis n = 7 adalah 840. Kunci: 840 x 7 = 5.880 != 5.040 (= 7!), jadi salah; nilai benar 720.</p>
<h4>Batas Cakupan</h4><p>Khusus untuk permutasi melingkar objek berbeda tanpa refleksi.</p>
<h4>Keterkaitan</h4><p>Mengunci pemahaman pembagian Subbab B menuju simpulan formal Subbab D. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan bahwa pembagian hanya sah bila semua kelas memiliki ukuran tepat sama.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum alasan logis mengapa aturan pembagian berlaku universal untuk setiap bilangan bulat positif n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis argumen dua kalimat yang menjelaskan pereduksian n! / n = (n - 1)!.</p>
<h4>Poin bahasan</h4><p>Prinsip aturan pembagian (division rule); penyederhanaan faktorial n! / n.</p>
<h4>Definisi &amp; notasi</h4><p>Identitas aljabar: n! / n = [n x (n - 1)!] / n = (n - 1)! untuk setiap n &gt;= 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan tiga unsur argumen: (a) total susunan linear adalah n!, (b) tiap susunan melingkar tercacah tepat n kali, (c) bagi keduanya menjadi (n - 1)!.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 8 tamu: 8! / 8 = [8 x 7!] / 8 = 7! = 5.040. Latihan: Sederhanakan 10! / 10 tanpa menghitung 10! secara penuh. Kunci: 9! = 362.880.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kasus objek kembar yang membuat orbit rotasi bervariasi.</p>
<h4>Keterkaitan</h4><p>Menyimpulkan konsep pembagian Bab 2 sebelum latihan deteksi rotasi Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menyederhanakan 6! / 6 menjadi 1! atau 5 karena mencoret tanda faktorial.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Menguji pasangan deret berukuran 4 dan 5 untuk memastikan pengelompokan orbit bebas kesalahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengelompokkan enam barisan acak ke dalam kelas-kelas rotasi yang tepat.</p>
<h4>Poin bahasan</h4><p>Klasifikasi orbit; identifikasi satu kelas vs dua kelas berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Dua barisan berada pada kelas yang sama jika dan hanya jika salah satunya muncul sebagai substring dari penggandaan barisan lain (x + x).</p>
<h4>Rumus &amp; prosedur</h4><p>Gandakan barisan pertama (contoh: ABCD -&gt; ABCDABCD), lalu cek apakah barisan kedua muncul utuh di dalamnya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk cek ABCD vs CDAB: gandakan menjadi ABCDABCD; terlihat CDAB muncul di indeks 3, maka satu kelas! Latihan: Cek apakah 12345 dan 24351 satu kelas. Kunci: 1234512345 tidak memuat 24351, maka berbeda kelas.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada pengecekan manual untuk barisan pendek.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dan mempersiapkan pendekatan objek patokan di Bab 3. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan barisan ke dalam kelas sama hanya karena huruf pertama dan terakhirnya sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Permutasi lingkaran dengan patokan</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menyajikan cara kedua memperoleh (n - 1)!, yaitu dengan mematok satu objek di kursi acuan sehingga sisa (n - 1) objek disusun secara linear.</p>
<details>
<summary><h3>A. Satu tempat dipatok</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa mematok satu objek menghilangkan simetri rotasi tanpa menghilangkan variasi susunan relatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa menetapkan ketua di posisi utara hanya dihitung 1 cara, bukan n cara.</p>
<h4>Poin bahasan</h4><p>Penghilangan simetri rotasi; objek jangkar (anchor); sisa kursi menjadi dapat dibedakan.</p>
<h4>Definisi &amp; notasi</h4><p>Begitu satu elemen A dikunci pada posisi acuan, tiap posisi lain menjadi unik ('1 kanan A', '2 kanan A', ..., 'n-1 kanan A').</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih 1 objek sebagai patokan (1 cara), beri nomor sisa kursi 1 sampai n - 1 searah jarum jam, lalu isi secara linear dalam (n - 1)! cara.</p>
<h4>Contoh &amp; latihan</h4><p>Enam delegasi rapat: patok ketua panitia di kursi paling utara (1 cara). Sisa 5 kursi kini bernomor relatif, diisi dalam 5! = 120 cara. Latihan: Jika ada 8 kursi bundar dan 1 moderator dipatok di depan layar, berapa cara menyusun sisa peserta? Kunci: 7! = 5.040 cara.</p>
<h4>Batas Cakupan</h4><p>Hanya satu objek patokan; syarat dua objek tetap dibahas di Bab 4 dan 9.</p>
<h4>Keterkaitan</h4><p>Memberi sudut pandang alternatif atas rumus Bab 2 sebelum contoh Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengalikan (n - 1)! dengan n karena mengira memilih kursi bagi patokan memberi n cara berbeda.</p>
</details>
<details>
<summary><h3>B. Contoh lima orang</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan secara terinci penataan 5 orang di meja bundar dengan mematok satu orang tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dan mendaftar pola kursi relatif untuk tepat n = 5 orang sehingga diperoleh 4! = 24.</p>
<h4>Poin bahasan</h4><p>Kunci 1 orang dari 5; pengisian bertahap 4 x 3 x 2 x 1 = 24.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n = 5: P_patokan(5) = 1 x 4 x 3 x 2 x 1 = 4! = 24.</p>
<h4>Rumus &amp; prosedur</h4><p>Letakkan orang pertama (Ardi) di posisi jam 12; isi posisi jam 2 (4 pilihan), jam 5 (3 pilihan), jam 7 (2 pilihan), dan jam 10 (1 pilihan).</p>
<h4>Contoh &amp; latihan</h4><p>Lima peserta rapat (Ardi, Bela, Cakra, Dina, Eko): patok Ardi di posisi jam 12 (1 cara). Sisa 4 orang dapat mengisi 4 kursi tersisa dalam 4 x 3 x 2 x 1 = 24 cara berbeda. Latihan: Jika Bela sudah wajib duduk tepat di kanan Ardi, berapa sisa susunan untuk Cakra, Dina, dan Eko? Kunci: 3! = 6 susunan.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada n = 5 orang berbeda dengan 1 patokan utama.</p>
<h4>Keterkaitan</h4><p>Mengonfirmasi nilai rumus Bab 1C dan 2D melalui argumen jangkar sebelum pemeriksaan Subbab C. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung sisa orang sebanyak 5 bukan 4 setelah mematok satu peserta.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memastikan pilihan objek patokan (misalnya menukar A dengan B) tidak pernah mengubah hasil akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan independensi objek patokan terhadap nilai akhir permutasi melingkar.</p>
<h4>Poin bahasan</h4><p>Uji ganti patokan; kesetaraan hasil (n - 1)! bagi siapa pun yang dipatok.</p>
<h4>Definisi &amp; notasi</h4><p>Mematok x atau mematok y sama-sama menghasilkan (n - 1)! susunan yang memetakan satu-satu himpunan kelas rotasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung susunan dengan mematok objek pertama, lalu ulangi dengan mematok objek terakhir; pastikan keduanya menghasilkan angka identik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 5 orang (A,B,C,D,E): mematok A memberi 4! = 24; mematok E juga memberi 4! = 24. Latihan: Jika ketua yang lebih senior dipatok pada rapat 7 orang, apakah hasilnya berbeda dari mematok anggota termuda? Kunci: Sama saja, keduanya 6! = 720.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada konsistensi satu patokan tanpa syarat kursi bernomor tetap.</p>
<h4>Keterkaitan</h4><p>Memperkuat Subbab B sebelum simpulan formal Subbab D. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Mengira mematok orang penting harus dikalikan bobot posisi tambahan.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyandingkan metode pembagian rotasi (Bab 2) dan metode patokan (Bab 3) sebagai dua bukti setara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih salah satu dari dua metode tersebut sesuai kemudahan pemodelan soal bersyarat.</p>
<h4>Poin bahasan</h4><p>Kesetaraan n!/n = (n-1)!; keunggulan metode patokan untuk syarat berhadapan dan posisi relatif.</p>
<h4>Definisi &amp; notasi</h4><p>Dua cara pandang: Pembagian (buang duplikat di akhir) vs Patokan (cegah duplikat sejak awal).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan metode patokan bila soal menyebut 'A duduk di tempat tertentu' atau 'B di seberang A'; gunakan pembagian bila tidak ada jangkar jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal 6 orang dengan A di dekat pintu: metode patokan langsung memberi 5! = 120. Latihan: Metode mana yang paling cepat untuk menghitung susunan 9 orang bila presiden wajib di tengah? Kunci: Metode patokan, langsung 8! = 40.320.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kasus kursi bernomor tetap yang sebenarnya merupakan permutasi linear n!.</p>
<h4>Keterkaitan</h4><p>Menyimpulkan blok dasar Bab 1 sampai Bab 3 menuju catatan Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Tetap memakai (n - 1)! ketika seluruh kursi telah diberi nomor unik 1 sampai n (seharusnya n!).</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun ringkasan tiga bab awal: definisi siklis, aturan pembagian, metode patokan, dan tabel n = 1..7.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat tabel acuan cepat permutasi linear vs melingkar beserta syarat pemakaiannya.</p>
<h4>Poin bahasan</h4><p>Tabel nilai n! dan (n - 1)! untuk n = 1 sampai 7; daftar kata kunci soal.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai ringkas (n - 1)!: n=1-&gt;1, n=2-&gt;1, n=3-&gt;2, n=4-&gt;6, n=5-&gt;24, n=6-&gt;120, n=7-&gt;720.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi kolom n, n! (linear/kursi bernomor), dan (n - 1)! (melingkar tanpa nomor); tambahkan satu contoh pembeda.</p>
<h4>Contoh &amp; latihan</h4><p>Entri tabel n = 6: linear 720, melingkar 120, selisih faktor 6x. Latihan: Lengkapi baris n = 7 untuk kedua kolom. Kunci: Linear 5.040, melingkar 720.</p>
<h4>Batas Cakupan</h4><p>Menutup fondasi sebelum memasuki syarat blok berpasangan di Bab 4.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 1 sampai Bab 3 dan menjadi pintu masuk ke Bab 4. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Menyalin nilai 1! = 0 padahal 0! = 1 dan 1! = 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Permutasi lingkaran berpasangan</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mengolah syarat satu pasangan objek yang wajib duduk bersebelahan di meja bundar menggunakan teknik penyatuan blok.</p>
<details>
<summary><h3>A. Dua orang harus berdampingan</h3></summary>
<p><strong>Catatan:</strong> Memahami syarat 'A dan B harus berdampingan' berarti antara A dan B tidak boleh ada orang lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dua kemungkinan urutan internal pasangan berdampingan (A di kiri B vs B di kiri A).</p>
<h4>Poin bahasan</h4><p>Pasangan terikat (A,B) dan (B,A); perbedaan urutan internal pada meja bundar.</p>
<h4>Definisi &amp; notasi</h4><p>Karena meja bundar berorientasi, (A,B) dan (B,A) menghasilkan urutan searah jarum jam yang berbeda (2! = 2 cara).</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai pasangan wajib berdampingan; catat bahwa keduanya menempati dua kursi berurutan dengan 2 cara susun internal.</p>
<h4>Contoh &amp; latihan</h4><p>Bila Ani dan Budi wajib bersebelahan di meja bundar berisi 5 orang, ada 2 pilihan internal: Ani-Budi atau Budi-Ani. Latihan: Jika ada pasangan baru (Citra dan Dedi) terpisah dari Ani-Budi, berapa total kombinasi arah internal keduanya? Kunci: 2! x 2! = 4.</p>
<h4>Batas Cakupan</h4><p>Khusus syarat berdampingan; syarat berhadapan dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar pemodelan blok tunggal di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan 2! sehingga hanya menghitung kasus A di kiri B.</p>
</details>
<details>
<summary><h3>B. Blok dianggap satu</h3></summary>
<p><strong>Catatan:</strong> Mereduksi n orang dengan 1 pasangan berdampingan menjadi (n - 1) unit yang disusun melingkar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah unit efektif setelah dua orang diikat menjadi satu blok.</p>
<h4>Poin bahasan</h4><p>Penyatuan unit u = n - 1; permutasi siklis unit (u - 1)! = (n - 2)!.</p>
<h4>Definisi &amp; notasi</h4><p>Jika 2 elemen diikat menjadi 1 blok B = {x, y}, maka himpunan baru beranggotakan (n - 2) + 1 = n - 1 unit.</p>
<h4>Rumus &amp; prosedur</h4><p>Keluarkan pasangan dari daftar individu, masukkan kembali sebagai 1 blok B, hitung (u - 1)! = (n - 2)!, lalu kalikan 2!.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 6 peserta rapat, ketua dan sekretaris diikat menjadi 1 blok: unit tersisa = 4 + 1 = 5. Banyak susunan melingkar unit = (5 - 1)! = 24; dikali 2 urutan internal = 48. Latihan: Berapa unit efektif jika 2 dari 9 orang diikat jadi satu blok? Kunci: 8 unit, sehingga (8 - 1)! = 5.040 susunan blok (total 10.080).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada satu blok beranggotakan tepat 2 orang.</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep Subbab A ke rumus lengkap pada contoh Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Tetap memakai n sebagai jumlah unit setelah pengikatan sehingga memperoleh (n - 1)! x 2.</p>
</details>
<details>
<summary><h3>C. Contoh</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan kasus lengkap 5 orang di meja bundar dengan satu pasangan wajib berdampingan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengerjakan soal pasangan berdampingan dari pemodelan blok hingga verifikasi angka akhir.</p>
<h4>Poin bahasan</h4><p>Langkah terpadu: bentuk blok, susun (5 - 2)! siklis, kalikan 2! internal.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus pasangan tunggal: P_pair(n) = (n - 2)! x 2! untuk n &gt;= 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung u = n - 1; (2) hitung (u - 1)!; (3) kalikan 2! = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 5 orang (A, B, C, D, E), A dan B wajib bersebelahan. Ikat B_1 = (A,B), tersisa 4 unit {B_1, C, D, E}. Susunan melingkar unit = (4 - 1)! = 6; dikali 2 urutan internal (AB/BA) = 12 susunan. Latihan: Hitung banyak susunan 7 orang bila 2 orang tertentu wajib duduk bersebelahan. Kunci: (7 - 2)! x 2! = 120 x 2 = 240 susunan.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada 1 pasangan wajib berdampingan tanpa larangan tambahan.</p>
<h4>Keterkaitan</h4><p>Menunjukkan implementasi utuh Subbab B sebelum uji kewajaran Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan (n - 2)! + 2 alih-alih mengalikannya.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji hasil P_pair(n) = 2(n - 2)! terhadap batas total tanpa syarat (n - 1)!.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan bahwa jumlah susunan bersyarat selalu lebih kecil atau sama dengan jumlah tanpa syarat.</p>
<h4>Poin bahasan</h4><p>Uji rasio 2(n - 2)! / (n - 1)! = 2 / (n - 1); kewajaran proporsi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n &gt;= 3, tepat 2 / (n - 1) bagian dari seluruh susunan melingkar menempatkan A dan B bersebelahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil P_pair(n) dengan P_siklis(n). Jika P_pair(n) melebihi P_siklis(n), pasti ada kesalahan hitung.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 5: P_pair = 12, P_siklis = 24, rasio 12/24 = 1/2 = 2/(5-1) (cocok!). Latihan: Cek klaim untuk n = 6 bahwa P_pair = 144. Kunci: P_siklis(6) = 120; 144 &gt; 120 mustahil! Hasil benar 2 x 4! = 48.</p>
<h4>Batas Cakupan</h4><p>Khusus verifikasi kasus 1 pasangan berdampingan.</p>
<h4>Keterkaitan</h4><p>Menjaga akurasi Subbab C sebelum latihan Subbab E. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Tidak pernah membandingkan hasil bersyarat terhadap batas atas tanpa syarat.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Melatih variasi soal cerita pasangan berdampingan untuk n = 4, 6, 8, dan dua pasangan sekaligus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangani soal 1 pasangan maupun pengantar 2 pasangan terpisah di meja bundar.</p>
<h4>Poin bahasan</h4><p>Latihan n = 4..8; ekstensi dua pasangan terpisah (n - 3)! x 2! x 2!.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 2 pasangan terpisah di antara n orang: u = n - 2 unit, total = (n - 3)! x 2^2.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi berapa pasangan wajib diikat; kurangi 1 dari u untuk setiap pasangan; kalikan 2 per pasangan.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga pasang suami-istri (6 orang, 3 pasangan) wajib duduk bersebelahan dengan pasangannya: u = 3 blok, susunan = (3 - 1)! x 2^3 = 2 x 8 = 16 cara. Latihan: Hitung untuk 4 pasang suami-istri (8 orang). Kunci: (4 - 1)! x 2^4 = 6 x 16 = 96 cara.</p>
<h4>Batas Cakupan</h4><p>Pasangan-pasangan diasumsikan saling lepas (tidak berbagi anggota).</p>
<h4>Keterkaitan</h4><p>Memperluas cakupan Bab 4 menuju Bab 5 (blok lebih dari 2 orang). Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan (n - 2)! x 2^2 alih-alih (n - 3)! x 2^2 ketika ada 2 pasangan.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Memastikan pengikatan blok tidak merusak aturan kesetaraan rotasi melingkar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah memutar seluruh blok (A,B) ke sisi seberang meja membentuk susunan yang identik.</p>
<h4>Poin bahasan</h4><p>Invariant pasangan kanan setelah rotasi; beda antara memutar blok vs membalik urutan dalam blok.</p>
<h4>Definisi &amp; notasi</h4><p>Merotasi seluruh meja menjaga urutan dalam blok tetap (AB tetap AB); membalik isi blok (AB -&gt; BA) selalu menghasilkan susunan baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Patok blok pertama di jam 12. Hanya urutan blok lain dan orientasi internal tiap blok yang mengubah formasi.</p>
<h4>Contoh &amp; latihan</h4><p>Susunan [(A,B)-C-D] dan [C-D-(A,B)] identik karena rotasi. Sebaliknya, [(B,A)-C-D] berbeda karena tetangga kanan A kini C, bukan B. Latihan: Apakah [(A,B)-D-C] identik dengan [(A,B)-C-D]? Kunci: Berbeda, urutan C dan D tertukar.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada kesetaraan rotasi dengan satu blok beranggotakan dua.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi bekal blok berukuran umum di Bab 5. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan rotasi blok utuh dengan pembalikan urutan di dalam blok.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Permutasi dengan blok berdampingan</h2></summary>
<p><strong>Catatan:</strong> Bab 5 memperluas metode penyatuan blok ke kelompok beranggotakan k &gt;= 2 orang sekaligus beberapa blok terpisah di sekeliling meja bundar.</p>
<details>
<summary><h3>A. Menyatukan blok</h3></summary>
<p><strong>Catatan:</strong> Mengemas satu kelompok beranggotakan k objek wajib berdampingan menjadi satu unit blok tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah unit efektif u = n - k + 1 dan permutasi internal k!.</p>
<h4>Poin bahasan</h4><p>Ukuran blok k; jumlah elemen luar n - k; permutasi internal blok k!.</p>
<h4>Definisi &amp; notasi</h4><p>Jika k objek dari n objek wajib berdampingan: banyak unit u = (n - k) + 1, susunan internal = k!.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan k dari n, tambah 1 untuk blok itu sendiri, sehingga u = n - k + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 7 peserta konferensi, 3 pembicara utama wajib duduk berurutan. Elemen luar = 4, plus 1 blok = 5 unit. Internal blok = 3! = 6. Latihan: Berapa unit efektif jika 4 dari 9 orang diikat satu blok? Kunci: (9 - 4) + 1 = 6 unit, internal 4! = 24.</p>
<h4>Batas Cakupan</h4><p>Khusus blok yang saling lepas; kasus dua blok tumpang tindih tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Meneruskan metode Bab 4B ke ukuran k umum sebelum penyusunan Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menulis jumlah unit sebagai n - k tanpa menambahkan kembali 1 untuk bloknya.</p>
</details>
<details>
<summary><h3>B. Menyusun blok</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan permutasi siklis antar-unit (u - 1)! dengan hasil kali permutasi internal tiap blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun rumus total (u - 1)! x k1! x k2! x ... x km! secara sistematis.</p>
<h4>Poin bahasan</h4><p>Kaidah perkalian antar-tahap; penyusunan siklis u unit; orientasi internal tiap blok.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk m blok saling lepas berukuran k1, k2, ..., km: u = n - (k1 + ... + km) + m, total = (u - 1)! x Π(ki!).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung u, hitung (u - 1)!, hitung faktorial internal masing-masing blok, lalu kalikan seluruh faktor.</p>
<h4>Contoh &amp; latihan</h4><p>Delapan orang terdiri atas 1 blok isi 3 dan 1 blok isi 2 (sisa 3 individu). Unit u = 3 + 2 = 5. Total = (5 - 1)! x 3! x 2! = 24 x 6 x 2 = 288. Latihan: Hitung untuk 7 orang dengan 1 blok isi 3 saja. Kunci: u = 5; 4! x 3! = 24 x 6 = 144.</p>
<h4>Batas Cakupan</h4><p>Asumsi tiap blok bebas bertukar urutan internalnya.</p>
<h4>Keterkaitan</h4><p>Menyiapkan fondasi untuk contoh tiga blok pada Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan k! ketika blok berukuran k &gt;= 3 (sering kali hanya dikali 2 atau dikali k saja).</p>
</details>
<details>
<summary><h3>C. Contoh tiga blok</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan kasus tepat tiga blok terpisah yang disusun melingkar di meja bundar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan tiga blok berbeda (tanpa atau dengan individu di luar blok) beserta faktor internalnya.</p>
<h4>Poin bahasan</h4><p>Tiga blok B1, B2, B3; permutasi siklis (3 - 1)! = 2; orientasi internal tiap blok.</p>
<h4>Definisi &amp; notasi</h4><p>Bila seluruh n orang terbagi habis ke 3 blok (ukuran k1, k2, k3): total = (3 - 1)! x k1! x k2! x k3!.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan blok B1 sebagai patokan (1 cara), susun B2 dan B3 dalam 2! = 2 cara, lalu kalikan faktorial internal ketiga blok.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga delegasi (B1 isi 2, B2 isi 2, B3 isi 2; total 6 orang) duduk mengelompok menurut asal negara: u = 3 blok, susunan = (3 - 1)! x 2! x 2! x 2! = 2 x 8 = 16 susunan. Latihan: Hitung jika B1 isi 2, B2 isi 3, dan B3 isi 2 (total 7 orang). Kunci: 2! x 2! x 3! x 2! = 2 x 2 x 6 x 2 = 48 susunan.</p>
<h4>Batas Cakupan</h4><p>Seluruh anggota dalam satu blok harus selalu duduk berurutan tanpa diselingi blok lain.</p>
<h4>Keterkaitan</h4><p>Menerapkan rumus Subbab B pada contoh konkret tiga blok sebelum uji Subbab D. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan (7 - 1)! atau mengikat hanya 2 blok padahal soal menyebut 3 blok.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Membandingkan hasil model blok terhadap total permutasi melingkar tanpa syarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi lonjakan angka tak wajar dengan mengecek P_blok &lt;= (n - 1)!.</p>
<h4>Poin bahasan</h4><p>Batas atas (n - 1)!; pemeriksaan nilai faktorial internal; proporsi susunan.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap susunan blok adalah subhimpunan dari seluruh (n - 1)! permutasi melingkar.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (n - 1)! sebagai batas atas; verifikasi bahwa hasil blok tidak pernah melampauinya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab C (total 6 orang, 3 blok isi 2): hasil 16 jauh di bawah 5! = 120 (wajar). Latihan: Cek klaim 7 orang dengan 1 blok isi 4 memberi 144. Kunci: u = 4, 3! x 4! = 6 x 24 = 144 &lt;= 720 (benar).</p>
<h4>Batas Cakupan</h4><p>Fokus pada verifikasi aritmetika dan batas atas model blok.</p>
<h4>Keterkaitan</h4><p>Menguji hasil Subbab C sebelum tinjauan kesetaraan rotasi Subbab E. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Mengira 3! = 9 bukan 6 sehingga perhitungan internal blok membengkak.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Membedakan rotasi seluruh meja yang memuat beberapa blok dari pertukaran posisi antar-blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah dua konfigurasi tiga blok identik atau berbeda.</p>
<h4>Poin bahasan</h4><p>Patok blok B1; bandingkan urutan searah jarum jam B2 dan B3 serta urutan internal.</p>
<h4>Definisi &amp; notasi</h4><p>Dua susunan tiga blok berbeda jika urutan bloknya terbalik atau minimal satu blok berubah urutan internalnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Putar meja sampai B1 berada di posisi jam 12, lalu bandingkan urutan blok dan anggota di dalamnya.</p>
<h4>Contoh &amp; latihan</h4><p>Formasi [B1-B2-B3] dan [B2-B3-B1] identik (rotasi), sedangkan [B1-B3-B2] berbeda. Latihan: Jika B1 = (A,B) diputar menjadi B1 = (B,A) sementara B2 dan B3 tetap, apakah sama? Kunci: Berbeda, urutan internal B1 terbalik.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada meja bundar tanpa refleksi cermin.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan teknik komplemen posisi terlarang pada Bab 6. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan pertukaran blok B2 dan B3 dengan rotasi keseluruhan.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Permutasi dengan posisi terlarang</h2></summary>
<p><strong>Catatan:</strong> Bab 6 memperkenalkan penyelesaian syarat 'tidak boleh bersebelahan' pada meja bundar melalui metode komplemen dan pengecekan kasus.</p>
<details>
<summary><h3>A. Dua orang tak bersebelahan</h3></summary>
<p><strong>Catatan:</strong> Memahami makna larangan dua orang (A dan B) berdampingan pada lingkaran tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kejadian saling lepas: A dan B bersebelahan vs A dan B terpisah minimal satu orang.</p>
<h4>Poin bahasan</h4><p>Himpunan semesta S; kejadian terlarang E (A dan B bersebelahan); komplemen E^c.</p>
<h4>Definisi &amp; notasi</h4><p>|E^c| = |S| - |E|, dengan |S| = (n - 1)! dan |E| = 2(n - 2)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa pada lingkaran, kursi pertama dan terakhir juga saling bersebelahan (hati-hati jangan memakai asumsi baris lurus).</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 4 orang (A,B,C,D) di meja bundar, jika A dan B dilarang berdampingan, maka B wajib duduk tepat di seberang A (hanya 2! = 2 cara untuk C dan D). Cek rumus: 3! - 2(2!) = 6 - 4 = 2. Latihan: Mengapa untuk n = 3 hasilnya 0? Kunci: 2! - 2(1!) = 0, karena di segitiga setiap dua kursi pasti bersebelahan.</p>
<h4>Batas Cakupan</h4><p>Khusus satu pasangan terlarang; dua pasangan terlarang dibahas pada Bab 17.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju perhitungan komplemen sistematis di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa kursi ke-n dan kursi ke-1 pada lingkaran saling bertetangga.</p>
</details>
<details>
<summary><h3>B. Menghitung lewat komplemen</h3></summary>
<p><strong>Catatan:</strong> Menerapkan rumus komplemen (n - 1)! - 2(n - 2)! = (n - 3)(n - 2)! secara rapi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kasus terlarang lewat komplemen maupun bentuk terfaktornya.</p>
<h4>Poin bahasan</h4><p>Faktorisasi (n - 1)! - 2(n - 2)! = (n - 3)(n - 2)!; uji kasus n = 3..7.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n &gt;= 3: banyak susunan dua orang terpisah di meja bundar adalah (n - 3)(n - 2)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total tanpa syarat, hitung total berdampingan (Bab 4), lalu kurangkan.</p>
<h4>Contoh &amp; latihan</h4><p>Lima anggota panitia (Fajar, Gita, Hadi, Ira, Joko) duduk melingkar; Fajar dan Gita dilarang bersebelahan. Total = 4! = 24; berdampingan = 2 x 3! = 12; hasil = 24 - 12 = 12 cara. Latihan: Hitung untuk 6 anggota bila dua orang tertentu dilarang bersebelahan. Kunci: 5! - 2(4!) = 120 - 48 = 72 cara.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada 1 pasangan terlarang; belum mencakup inklusi-eksklusi banyak pasangan.</p>
<h4>Keterkaitan</h4><p>Menyajikan prosedur hitung Subbab A sebelum verifikasi celah Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Mengurangkan hanya (n - 2)! sekali (lupa faktor 2 untuk AB dan BA).</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji hasil komplemen dengan metode alternatif (patok A, letakkan B di kursi non-tetangga).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa jawaban (n - 3)(n - 2)! menggunakan metode penempatan langsung.</p>
<h4>Poin bahasan</h4><p>Patok A (1 cara); pilihan kursi B = n - 3; sisa (n - 2) orang mengisi (n - 2)! cara.</p>
<h4>Definisi &amp; notasi</h4><p>Metode langsung memberi 1 x (n - 3) x (n - 2)! yang identik dengan metode komplemen.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci A di jam 12, hitung banyak kursi yang tidak bersebelahan dengannya (n - 3), lalu kalikan faktorial sisa orang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 5: kunci A (1 cara), B punya 5 - 3 = 2 pilihan kursi tak bertetangga, sisa 3 orang dalam 3! = 6 cara; total = 2 x 6 = 12 (cocok dengan Subbab B). Latihan: Cek n = 7 dengan metode langsung. Kunci: (7 - 3) x 5! = 4 x 120 = 480.</p>
<h4>Batas Cakupan</h4><p>Khusus verifikasi satu pasangan terlarang di meja bundar.</p>
<h4>Keterkaitan</h4><p>Menjamin kebenaran hasil Subbab B sebelum simpulan Subbab D. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Menulis pilihan kursi B sebagai n - 2 (hanya membuang kursi A sendiri, lupa 2 tetangganya).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan kapan komplemen lebih ringkas daripada membagi banyak kasus secara langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merumuskan kriteria efisiensi memilih metode komplemen pada soal larangan.</p>
<h4>Poin bahasan</h4><p>Perbandingan komplemen vs pencacahan langsung; prinsip penyederhanaan (n - 3)(n - 2)!.</p>
<h4>Definisi &amp; notasi</h4><p>Komplemen optimal saat kondisi 'dilarang' lebih mudah dihitung daripada kondisi 'diizinkan'.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah kasus yang harus dicacah: 1 kasus blok (berdampingan) jauh lebih sedikit daripada mengenumerasi semua jarak pisah.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 8, jarak pisah A-B bisa 1, 2, atau 3 kursi di antara keduanya, namun komplemen cukup 7! - 2(6!) = 3.600. Latihan: Tentukan hasil bagi n = 8 menggunakan rumus terfaktor (n - 3)(n - 2)!. Kunci: 5 x 720 = 3.600.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas soal tiga orang saling tidak bersebelahan (metode celah di Bab 10).</p>
<h4>Keterkaitan</h4><p>Menutup inti Bab 6 sebelum pencatatan ringkas Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung kasus komplemen dengan asumsi baris lurus (n! - 2(n-1)!) alih-alih melingkar.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merekam tabel nilai larangan satu pasangan untuk n = 3..8 beserta kedua rumusnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun ringkasan komparatif total siklis, berdampingan, dan tak bersebelahan.</p>
<h4>Poin bahasan</h4><p>Tabel identitas (n - 1)! = 2(n - 2)! + (n - 3)(n - 2)!.</p>
<h4>Definisi &amp; notasi</h4><p>Cek jumlah dua baris: 2(n - 2)! + (n - 3)(n - 2)! = (n - 1)(n - 2)! = (n - 1)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kolom n, Total Siklis, Berdampingan, dan Terpisah; verifikasi kolom 3 + kolom 4 = kolom 2.</p>
<h4>Contoh &amp; latihan</h4><p>Baris n = 6: Total = 120, Berdampingan = 48, Terpisah = 72 (48 + 72 = 120). Latihan: Lengkapi baris n = 7. Kunci: Total 720, Berdampingan 240, Terpisah 480.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum masuk ke syarat urutan tetap pada Bab 7.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dan Bab 6 menuju Bab 7. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Membiarkan jumlah kasus berdampingan + terpisah tidak sama dengan (n - 1)!.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Permutasi dengan urutan tetap</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membahas pembatasan ketika sebagian k objek harus mempertahankan urutan relatif tertentu searah jarum jam di lingkaran.</p>
<details>
<summary><h3>A. Dua orang berurutan tertentu</h3></summary>
<p><strong>Catatan:</strong> Memahami syarat 'A mendahului B' searah jarum jam setelah satu patokan tetap ditentukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dua urutan relatif (A sebelum B vs B sebelum A) dari sudut pandang kursi patokan.</p>
<h4>Poin bahasan</h4><p>Simetri tepat setengah untuk k = 2; pemakaian titik awal bersama.</p>
<h4>Definisi &amp; notasi</h4><p>Pada susunan melingkar dengan acuan tetap, peluang relatif A sebelum B dan B sebelum A persis sama besar (1/2).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan satu acuan di luar {A, B} (atau kunci A di jam 12); bagi seluruh susunan dengan 2! = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 5 pelari melewati garis start (dengan 1 acuan) atau 5 kursi bernomor relatif dari moderator, tepat separuh menempatkan A sebelum B: 4! / 2 = 12 cara. Latihan: Untuk 6 bendera dengan acuan bendera merah, berapa banyak susunan yang menempatkan bendera biru sebelum hijau searah jarum jam? Kunci: 5! / 2 = 60 cara.</p>
<h4>Batas Cakupan</h4><p>Memerlukan kesepakatan titik awal baca agar 'sebelum' dan 'sesudah' terdefinisi tegas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju generalisasi pembagian k! pada Subbab B. Sumber: Brualdi (2010), §2.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan urutan 'mendahului' pada lingkaran tanpa menetapkan titik awal baca.</p>
</details>
<details>
<summary><h3>B. Membagi faktorial</h3></summary>
<p><strong>Catatan:</strong> Menurunkan aturan pembagian k! bila k objek tertentu harus selalu muncul dalam satu urutan relatif tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung (n - 1)! / k! untuk sembarang 2 &lt;= k &lt;= n.</p>
<h4>Poin bahasan</h4><p>Kelas ekuivalensi permutasi internal k objek; aturan pembagian faktorial.</p>
<h4>Definisi &amp; notasi</h4><p>Jika k objek khusus tetap urutan relatifnya dalam susunan siklis n objek: hasil = (n - 1)! / k!.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total susunan tanpa syarat urutan, lalu bagi dengan k! (banyak urutan mungkin dari k objek khusus itu).</p>
<h4>Contoh &amp; latihan</h4><p>Dari 6 peserta rapat (dengan satu patokan di luar 3 pengurus), 3 pengurus wajib tampil berurutan (ketua, wakil, sekretaris) searah jarum jam: (6 - 1)! / 3! = 120 / 6 = 20 cara. Latihan: Hitung untuk 7 orang bila 3 orang tertentu harus selalu dalam urutan tetap (setelah patokan ditetapkan). Kunci: 6! / 3! = 720 / 6 = 120 cara.</p>
<h4>Batas Cakupan</h4><p>Khusus urutan relatif (boleh diselingi orang lain), bukan berdampingan rapat.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi Subbab A sebelum pengujian kasus kecil di Subbab C. Sumber: Brualdi (2010), §2.3.</p>
<h4>Kesalahan umum</h4><p>Membagi dengan k saja bukan k! sehingga nilai hasil terlalu besar.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil (n - 1)! / k! dengan mengalikan kembali terhadap semua k! permutasi kelompok khusus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan bahwa seluruh k! kemungkinan urutan memiliki jumlah susunan yang sama besar.</p>
<h4>Poin bahasan</h4><p>Uji partisi simetris; verifikasi perkalian balik k! x [(n-1)!/k!] = (n-1)!.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap susunan melingkar dapat dibuat ulang dengan memilih urutan relatif k objek (k! cara) lalu menempatkannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan hasil akhir Anda dengan k!; pastikan hasilnya tepat sama dengan (n - 1)!.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 6, k = 3: 20 x 3! = 20 x 6 = 120 = 5! (terbukti benar). Latihan: Verifikasi klaim untuk n = 5, k = 4 yang menyebut hasil 12. Kunci: 12 x 4! = 288 != 24 = 4! (salah); hasil benar 24 / 24 = 1.</p>
<h4>Batas Cakupan</h4><p>Khusus validasi satu kelompok k objek berurutan tetap.</p>
<h4>Keterkaitan</h4><p>Memantapkan Subbab B menuju simpulan Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan hasil 0 ketika k = n, padahal (n - 1)! / (n - 1)! = 1 (tepat satu urutan siklis tetap).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Membedakan secara tajam syarat 'berurutan rapat (blok)' vs 'urutan relatif (boleh diselingi)'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan kapan harus memakai rumus (n - k)! x k! vs (n - 1)! / k!.</p>
<h4>Poin bahasan</h4><p>Kontras blok berdampingan (Bab 5) vs urutan relatif tetap (Bab 7).</p>
<h4>Definisi &amp; notasi</h4><p>Urutan relatif: (n - 1)! / k!; urutan relatif sekaligus rapat: (n - k)! (karena internal terkunci = 1 cara).</p>
<h4>Rumus &amp; prosedur</h4><p>Baca teks soal: bila ada kata 'berdampingan/rapat', gunakan blok; bila hanya 'A mendahului B', gunakan bagi k!.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 5 objek dengan 3 objek berurutan rapat melingkar: (5 - 3)! = 2! = 2. Jika hanya urutan relatif (boleh terpisah) dari acuan: 4! / 3! = 4. Latihan: Tentukan rumus untuk 6 objek dengan 2 objek berurutan rapat. Kunci: (6 - 2)! x 1! = 4! = 24.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pemisahan kedua tipe syarat utama buku ini.</p>
<h4>Keterkaitan</h4><p>Menyatukan Bab 5 dan Bab 7 sebelum latihan Subbab E. Sumber: Brualdi (2010), §2.3.</p>
<h4>Kesalahan umum</h4><p>Mengalikan k! padahal urutan internal sudah dikunci satu arah saja.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan soal variasi urutan tetap untuk k = 2, 3, dan 4 dengan objek beragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung secara akurat variasi susunan melingkar dengan urutan relatif tetap.</p>
<h4>Poin bahasan</h4><p>Paket latihan k = 2..4; kasus khusus dua kelompok urutan tetap terpisah.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk dua kelompok saling lepas berukuran k1 dan k2: (n - 1)! / (k1! x k2!).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kedua kelompok tidak saling tumpang tindih sebelum membagi oleh hasil kali faktorialnya.</p>
<h4>Contoh &amp; latihan</h4><p>Tujuh warna lampu berurutan melingkar: merah-kuning-hijau harus urut searah jarum jam (tanpa harus rapat) dari titik sakelar. Hasil = 6! / 3! = 120. Latihan: Jika ada tambahan dua warna (biru sebelum ungu), berapa sisanya? Kunci: 6! / (3! x 2!) = 60 cara.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup kasus dua kelompok yang berbagi elemen yang sama.</p>
<h4>Keterkaitan</h4><p>Menguji penerapan penuh Bab 7 sebelum pemeriksaan rotasi Subbab F. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi kelompok kedua saat ada dua syarat urutan terpisah.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Mengecek apakah suatu rotasi melingkar tetap mempertahankan urutan relatif k objek yang ditentukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak urutan searah jarum jam saat seluruh meja diputar.</p>
<h4>Poin bahasan</h4><p>Uji invariansi urutan siklis pada k objek bila posisi start tetap.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk k = 3 (A, B, C), urutan melingkar (A -&gt; B -&gt; C -&gt; A) selalu sama dengan (B -&gt; C -&gt; A -&gt; B) tanpa memandang rotasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Coret sementara objek di luar kelompok k, lalu baca urutan siklis sisa k objek itu searah jarum jam.</p>
<h4>Contoh &amp; latihan</h4><p>Pada susunan (X-A-Y-B-Z-C), setelah menghapus X, Y, Z tersisa (A-B-C) yang tetap identik saat diputar menjadi (B-C-A). Latihan: Pada (X-A-Y-C-Z-B), apakah urutan siklis (A-B-C) terjaga? Kunci: Tidak, yang tersisa adalah (A-C-B).</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada pengecekan urutan relatif tiga atau empat objek.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dan beralih ke permutasi kalung simetris refleksi di Bab 8. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menyatakan (A-B-C) dan (A-C-B) memiliki urutan siklis yang sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Permutasi kalung</h2></summary>
<p><strong>Catatan:</strong> Bab 8 memperkenalkan permutasi kalung/gelang bagi objek fisik tanpa arah atas-bawah (seperti manik, batu permata, atau kunci) di mana putaran dan pantulan sama.</p>
<details>
<summary><h3>A. Putaran dan pantulan sama</h3></summary>
<p><strong>Catatan:</strong> Memahami perbedaan mendasar antara meja bundar (rotasi saja) dan gelang/kalung yang dapat dibalik (rotasi + refleksi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi benda nyata mana yang membolehkan refleksi dan mana yang tidak.</p>
<h4>Poin bahasan</h4><p>Simetri dihedral D_n; objek simetris (manik, bunga, kunci polos) vs objek berarah (manusia, kursi rapat).</p>
<h4>Definisi &amp; notasi</h4><p>Jika suatu rangkaian fisik dapat diangkat dan dibalik sehingga searah jarum jam berubah menjadi berlawanan jarum jam, kedua arah itu identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji fisik: bayangkan mengangkat rangkaian 180 derajat di udara. Bila bentuknya tetap sama maknanya, gunakan model kalung.</p>
<h4>Contoh &amp; latihan</h4><p>Gelang berisi 4 manik warna (merah, biru, hijau, kuning) tetap sah saat dibalik. Sebaliknya, 4 peserta rapat di meja bundar tidak boleh 'dibalik' (tangan kanan-kiri berbeda!). Latihan: Tentukan mana yang memakai model kalung: (a) 5 batu permata di liontin, (b) 5 siswa bermain di meja bundar. Kunci: (a) kalung, (b) siklis biasa.</p>
<h4>Batas Cakupan</h4><p>Khusus objek berbeda tanpa arah depan-belakang; manusia dan kursi tidak dimodelkan sebagai kalung.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 dan mendasari rumus pembagian 2 di Subbab B. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menerapkan permutasi kalung pada susunan duduk manusia di meja rapat.</p>
</details>
<details>
<summary><h3>B. Rumus setengah</h3></summary>
<p><strong>Catatan:</strong> Menurunkan rumus permutasi kalung P_kalung(n) = (n - 1)! / 2 untuk n &gt;= 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pembagi refleksi bernilai 2 dan mengapa syarat n &gt;= 3 wajib dipenuhi.</p>
<h4>Poin bahasan</h4><p>Formula (n - 1)! / 2; kasus batas n = 1 dan n = 2 (tidak ada refleksi berbeda).</p>
<h4>Definisi &amp; notasi</h4><p>P_kalung(n) = (n - 1)! / 2 untuk n &gt;= 3; untuk n = 1 dan n = 2, P_kalung(n) = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dulu permutasi siklis (n - 1)!, lalu periksa apakah n &gt;= 3; jika ya, bagi 2.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 5 manik warna berbeda pada gelang: (5 - 1)! / 2 = 24 / 2 = 12 gelang berbeda. Latihan: Mengapa untuk n = 2 manik berbeda tidak menghasilkan 1/2 = 0,5? Kunci: Karena untuk n = 2 hanya ada 1 susunan siklis dan refleksinya identik dengannya, jadi hasilnya 1.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk n manik yang seluruhnya berbeda warna/bentuk.</p>
<h4>Keterkaitan</h4><p>Menurunkan rumus resmi dari Subbab A untuk diuji pada n = 4 di Subbab C. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Membagi (n - 1)! dengan 2 untuk n = 2 sehingga memperoleh bilangan pecahan.</p>
</details>
<details>
<summary><h3>C. Contoh empat manik</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan secara lengkap pencacahan gelang dari tepat 4 manik warna berbeda (merah, biru, hijau, kuning).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memasangkan ke-6 susunan siklis menjadi tepat 3 pasangan cermin yang mewakili 3 gelang berbeda.</p>
<h4>Poin bahasan</h4><p>Enumerasi 6 siklis -&gt; 3 gelang; pasangan cermin (M-B-H-K) &lt;-&gt; (M-K-H-B).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n = 4 manik: P_kalung(4) = (4 - 1)! / 2 = 6 / 2 = 3 gelang berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan 6 susunan siklis dari patokan merah (M): MBHK, MBKH, MHBK, MHKB, MKBH, MKHB; lalu pasangkan tiap susunan dengan kebalikannya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 4 manik (M, B, H, K): pasangan 1 = {MBHK, MKHB} (merah berseberangan hijau); pasangan 2 = {MBKH, MHKB} (merah berseberangan kuning); pasangan 3 = {MHBK, MKBH} (merah berseberangan biru). Jadi hanya ada 3 gelang berbeda! Latihan: Hitung banyak gelang dari 5 manik berbeda. Kunci: (5 - 1)! / 2 = 12 gelang.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada tepat 4 manik warna unik.</p>
<h4>Keterkaitan</h4><p>Mengonfirmasi rumus Subbab B melalui enumerasi penuh sebelum cek Subbab D. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menjawab 6 gelang karena lupa membalik gelang untuk memasangkan susunan cermin.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil permutasi kalung lewat rasio P_linear(n) / P_kalung(n) = 2n untuk n &gt;= 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek cepat apakah hasil gelang sesuai dengan ukuran grup simetri dihedral 2n.</p>
<h4>Poin bahasan</h4><p>Rasio dihedral n! / [(n-1)!/2] = 2n; uji n = 3..7.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap gelang dari n manik unik (n &gt;= 3) bersesuaian dengan tepat 2n barisan lurus (n rotasi x 2 arah).</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan hasil P_kalung(n) dengan 2n; hasilnya wajib tepat sama dengan n!.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 4: 3 x (2 x 4) = 24 = 4! (cocok). Untuk n = 5: 12 x 10 = 120 = 5! (cocok). Latihan: Verifikasi klaim P_kalung(6) = 120. Kunci: 120 x 12 = 1.440 != 720 (= 6!), salah; nilai benar 60.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku bila ada manik berwarna kembar.</p>
<h4>Keterkaitan</h4><p>Menjamin kebenaran komputasi Subbab C sebelum uji refleksi Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pengali n bukannya 2n saat melakukan uji balik kalung.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Menguji pasangan deret manik apakah identik karena rotasi, identik karena refleksi, atau benar-benar berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasi dua kalung ke dalam tiga status: sama-rotasi, sama-refleksi, atau berbeda.</p>
<h4>Poin bahasan</h4><p>Balik deret kedua sebelum uji substring penggandaan.</p>
<h4>Definisi &amp; notasi</h4><p>Deret x dan y sama pada kalung bila y muncul pada (x + x) atau pada (reverse(x) + reverse(x)).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek rotasi lebih dulu; bila gagal, balik urutan y lalu ulangi cek rotasi.</p>
<h4>Contoh &amp; latihan</h4><p>Cek x = (M,B,H,K,U) dan y = (M,U,K,H,B): rotasi gagal, namun reverse(y) = (B,H,K,U,M) merupakan rotasi dari x! Jadi sama karena refleksi. Latihan: Apakah (M,B,H,K) dan (M,H,B,K) sama pada kalung? Kunci: Tidak; pada pertama M berseberangan H, pada kedua M berseberangan B.</p>
<h4>Batas Cakupan</h4><p>Khusus gelang/kalung manik berbeda.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum kembali ke meja bundar bersyarat di Bab 9. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Langsung menyatakan dua gelang berbeda hanya karena uji rotasi tidak cocok.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Permutasi bersyarat pada meja bundar</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membahas syarat geometris saling berhadapan pada meja bundar berkapasitas genap, baik satu pasang maupun beberapa pasang sekaligus.</p>
<details>
<summary><h3>A. Syarat saling berhadapan</h3></summary>
<p><strong>Catatan:</strong> Memahami syarat dua orang duduk tepat berseberangan pada meja bundar bernomor genap n = 2k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan bahwa setelah A dipatok, tepat ada 1 kursi berseberangan bagi B.</p>
<h4>Poin bahasan</h4><p>Meja genap n = 2k; pasangan diameter; penguncian 1 kursi seberang.</p>
<h4>Definisi &amp; notasi</h4><p>Pada meja bundar genap n = 2k, jika A dipatok di posisi 0, posisi tepat berseberangan dengannya adalah posisi k.</p>
<h4>Rumus &amp; prosedur</h4><p>Patok A (1 cara), letakkan B di seberangnya (1 cara), lalu susun sisa (n - 2) orang di kursi lain dalam (n - 2)! cara.</p>
<h4>Contoh &amp; latihan</h4><p>Enam direktur (n = 6): ketua dan wakil wajib duduk berhadapan. Patok ketua (1), wakil terkunci di seberang (1), sisa 4 direktur = 4! = 24 cara. Latihan: Hitung untuk 8 orang jika dua ketua panitia wajib duduk berseberangan. Kunci: (8 - 2)! = 6! = 720 cara.</p>
<h4>Batas Cakupan</h4><p>Hanya terdefinisi pada n genap karena meja ganjil tidak memiliki kursi tepat berseberangan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju contoh dua pasang berhadapan di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengalikan 2 untuk menukar A dan B padahal di meja bundar hal itu hanya rotasi 180 derajat.</p>
</details>
<details>
<summary><h3>B. Contoh dua pasang</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan kasus tepat dua pasang orang yang masing-masing wajib duduk saling berhadapan di meja bundar genap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung banyak susunan untuk n = 6 dan n = 8 saat 2 pasang wajib duduk berseberangan.</p>
<h4>Poin bahasan</h4><p>Pasangan 1 (A,B) dikunci; pilihan diameter pasangan 2 (C,D) = (n - 2) kursi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 2 pasang berhadapan pada n = 2k &gt;= 4: patok A-B (1 cara); C memilih salah satu dari (n - 2) kursi tersisa dan D otomatis di seberangnya; sisa (n - 4)! cara. Total = (n - 2) x (n - 4)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kunci A dan B pada diameter pertama; (2) pilih kursi untuk C dari (n - 2) kursi bebas (D otomatis di seberang); (3) susun sisa (n - 4) orang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada meja bundar 6 kursi, pasangan (Ardi, Bela) dan (Cakra, Dina) masing-masing harus berhadapan: kunci (Ardi, Bela) di diameter 1 (1 cara). Cakra bebas memilih 4 kursi sisa (Dina otomatis di seberang Cakra), lalu 2 orang lain mengisi 2! = 2 kursi. Total = 4 x 2! = 8 susunan. Latihan: Hitung untuk 8 kursi dengan 2 pasang wajib berhadapan. Kunci: 6 x 4! = 6 x 24 = 144 susunan.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada meja bundar genap dengan 2 pasang terpisah.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab A ke 2 pasang sebelum verifikasi Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap pilihan kursi C hanya 2 (kiri/kanan) padahal C bisa di salah satu dari (n - 2) kursi bebas.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rumus 2 pasang berhadapan lewat perkalian bertahap jumlah diameter bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek hasil (n - 2)(n - 4)! menggunakan faktor 2 x jumlah diameter sisa.</p>
<h4>Poin bahasan</h4><p>Terdapat (k - 1) diameter sisa; C dan D dapat bertukar ujung diameter (2 cara); sisa (2k - 4)!.</p>
<h4>Definisi &amp; notasi</h4><p>Identitas: 2(k - 1) x (2k - 4)! = (2k - 2)(2k - 4)! = (n - 2)(n - 4)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n = 2k, hitung (k - 1) diameter sisa, kalikan 2 (arah C-D vs D-C), lalu kalikan (n - 4)!.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 6 (k = 3): ada 2 diameter sisa x 2 arah (CD/DC) x 2! = 8 (cocok dengan Subbab B!). Latihan: Verifikasi n = 4 (2 pasang berhadapan). Kunci: 2(2-1) x 0! = 2 susunan (hanya searah vs berlawanan urutan).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi model pasangan diameter.</p>
<h4>Keterkaitan</h4><p>Memastikan ketepatan Subbab B sebelum simpulan umum Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan 2 untuk pertukaran posisi C dan D pada diameter kedua (menganggapnya rotasi padahal A-B sudah terkunci).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan pola umum m pasang berhadapan pada meja bundar berkapasitas n = 2k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kasus khusus semua k pasangan saling berhadapan: 2^(k-1) x (k - 1)!.</p>
<h4>Poin bahasan</h4><p>Generalisasi m pasang; kasus penuh m = k: (k - 1)! x 2^(k - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Jika seluruh k pasangan berhadapan pada meja 2k kursi: kunci pasangan 1 (1 cara), pilih urutan dan arah untuk (k - 1) diameter sisa: (k - 1)! x 2^(k - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah untuk k pasangan penuh: (1) kunci A1-B1; (2) kalikan (k - 1)! untuk diameter sisa; (3) kalikan 2^(k - 1) untuk orientasi ujung tiap diameter.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 3 pasang penuh (n = 6, k = 3): 2! x 2^2 = 2 x 4 = 8 susunan (cocok dengan Subbab B!). Latihan: Hitung untuk 4 pasang penuh berhadapan (n = 8, k = 4). Kunci: 3! x 2^3 = 6 x 8 = 48 susunan.</p>
<h4>Batas Cakupan</h4><p>Khusus meja bundar genap tanpa refleksi cermin.</p>
<h4>Keterkaitan</h4><p>Menutup generalisasi Bab 9 sebelum catatan akhir Subbab E. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menulis 2^k bukan 2^(k-1) sehingga menghitung rotasi 180 derajat sebagai susunan baru.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum rumus syarat berhadapan (1 pasang, 2 pasang, k pasang penuh) dalam satu lembar acuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan jumlah cara untuk pasangan berdampingan (Bab 4) vs pasangan berhadapan (Bab 9).</p>
<h4>Poin bahasan</h4><p>Perbandingan tabel n = 4, 6, 8: siklis bebas, 1 pasang rapat, 1 pasang hadap.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n = 6: bebas 120, 1 rapat 48, 1 hadap 24, 2 hadap 8, 3 hadap penuh 8.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan tiga kolom syarat untuk tiap n genap dan tuliskan rumus umumnya di bagian bawah tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 6, syarat '1 pasang hadap' (24) tepat setengah dari '1 pasang rapat' (48). Latihan: Bandingkan 1 pasang hadap vs 1 pasang rapat untuk n = 8. Kunci: 1 hadap = 6! = 720; 1 rapat = 2 x 6! = 1.440.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum memasuki pemisahan dua jenis objek di Bab 10.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 9 dan menyiapkan transisi ke metode celah Bab 10. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Menyamakan hasil 1 pasang hadap pada n = 4 (2 cara) dengan hasil pada n = 6 (24 cara).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Permutasi dengan pemisahan jenis</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mengembangkan metode celah (gap method) untuk menyusun dua kategori anggota agar berselang-seling atau tidak saling bersebelahan di meja bundar.</p>
<details>
<summary><h3>A. Pria dan wanita berselang</h3></summary>
<p><strong>Catatan:</strong> Menyusun k pria dan k wanita berselang-seling di meja bundar berkapasitas 2k kursi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan dua tahap: susun pria melingkar (k - 1)!, lalu isi k celah di antaranya oleh wanita dalam k! cara.</p>
<h4>Poin bahasan</h4><p>Tahap 1 siklis (k - 1)!; tahap 2 linear k! karena k celah kini sudah berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk k pria dan k wanita berselang-seling melingkar: P_selang(k) = (k - 1)! x k!.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kelompok pertama melingkar lebih dulu, tandai k celah di antara mereka, lalu isi celah dengan kelompok kedua.</p>
<h4>Contoh &amp; latihan</h4><p>Empat pria dan empat wanita duduk berselang-seling di meja bundar: susun 4 pria dalam 3! = 6 cara, lalu 4 wanita mengisi 4 celah dalam 4! = 24 cara; total = 6 x 24 = 144 susunan. Latihan: Hitung untuk 3 pria dan 3 wanita berselang-seling. Kunci: 2! x 3! = 2 x 6 = 12 susunan.</p>
<h4>Batas Cakupan</h4><p>Jumlah kedua kelompok sama (k = k); kasus tidak sama jumlahnya dibahas dengan celah kosong di Subbab E.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju verifikasi Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan (k - 1)! x (k - 1)! sehingga membagi rotasi dua kali.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil (k - 1)! x k! lewat pertukaran urutan tahap (wanita dulu baru pria) dan rasio terhadap (2k - 1)!.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa menyusun wanita terlebih dahulu menghasilkan angka yang identik.</p>
<h4>Poin bahasan</h4><p>Simetri urutan tahap; uji kasus kecil k = 2 (1! x 2! = 2 dari 3! = 6).</p>
<h4>Definisi &amp; notasi</h4><p>Susun wanita dulu = (k - 1)!; isi celah oleh pria = k!; hasil tetap (k - 1)! x k!.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan dengan total tanpa syarat (2k - 1)!; pastikan P_selang(k) &lt;= (2k - 1)!.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk k = 2 (2 pria, 2 wanita): berselang-seling memberi 1! x 2! = 2 dari total 3! = 6 susunan (rasio 1/3). Latihan: Verifikasi k = 5 dengan mengecek apakah 4! x 5! lebih kecil dari 9!. Kunci: 24 x 120 = 2.880 jauh lebih kecil dari 362.880 (wajar).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi formula berselang-seling.</p>
<h4>Keterkaitan</h4><p>Menguji hasil Subbab A sebelum simpulan Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Mengalikan hasil dengan 2 karena mengira 'mulai dari pria' berbeda dari 'mulai dari wanita' pada lingkaran.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan aturan umum m anggota kelompok A dan n anggota kelompok B (m &gt;= n) agar tiada dua B bersebelahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung (m - 1)! x P(m, n) saat jumlah kedua jenis tidak sama.</p>
<h4>Poin bahasan</h4><p>Metode celah umum; pemilihan n celah dari m celah tersedia lewat P(m, n).</p>
<h4>Definisi &amp; notasi</h4><p>Jika m &gt;= n, susun m anggota A melingkar dalam (m - 1)! cara, lalu tempatkan n anggota B ke m celah berbeda dalam P(m, n) = m!/(m - n)! cara.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kelompok lebih banyak (A) disusun melingkar lebih dulu agar jumlah celah m &gt;= n.</p>
<h4>Contoh &amp; latihan</h4><p>Lima dosen (A) dan tiga mahasiswa (B) duduk melingkar tanpa dua mahasiswa bersebelahan: susun dosen = 4! = 24, lalu mahasiswa mengisi 3 dari 5 celah = P(5, 3) = 60; total = 24 x 60 = 1.440 susunan. Latihan: Mengapa mustahil menyusun 3 dosen dan 5 mahasiswa tanpa dua mahasiswa bersebelahan? Kunci: Karena hanya ada 3 celah untuk 5 mahasiswa (n &gt; m).</p>
<h4>Batas Cakupan</h4><p>Minimal jumlah anggota pemisah m harus memenuhi m &gt;= n.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi Subbab A menuju penyajian rapi Subbab D. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Menyusun kelompok lebih sedikit (n) terlebih dahulu sehingga kekurangan celah.</p>
</details>
<details>
<summary><h3>D. Menuliskan rapi</h3></summary>
<p><strong>Catatan:</strong> Menyusun format jawaban dua-tahap yang transparan: sketsa celah, rumus tiap tahap, dan perkalian akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis penyelesaian metode celah yang mudah diaudit tanpa melompat baris.</p>
<h4>Poin bahasan</h4><p>Penandaan celah c1..cm pada sketsa; pemisahan jelas Tahap 1 dan Tahap 2.</p>
<h4>Definisi &amp; notasi</h4><p>Format baku: Tahap 1 = (m - 1)!, Tahap 2 = P(m, n), Total = Tahap 1 x Tahap 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis alasan mengapa Tahap 2 bukan permutasi melingkar (posisi celah sudah teridentifikasi oleh dua elemen A yang mengapitnya).</p>
<h4>Contoh &amp; latihan</h4><p>Pada 4 juri dan 2 peserta: Tahap 1 (juri melingkar) = 3! = 6; Tahap 2 (peserta di 2 dari 4 celah) = P(4, 2) = 12; Total = 72. Latihan: Tulis lengkap 2 tahap untuk 6 juri dan 3 peserta tanpa dua peserta bersebelahan. Kunci: Tahap 1 = 5! = 120; Tahap 2 = P(6, 3) = 120; Total = 14.400.</p>
<h4>Batas Cakupan</h4><p>Menekankan kerapian penulisan solusi metode celah.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembaca mengerjakan latihan Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menulis C(m, n) tanpa mengalikan n! sehingga urutan anggota B di celah terabaikan.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Melatih variasi soal pemisahan jenis: berselang-seling sama jumlah dan tidak sama jumlah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan campuran soal pemisahan jenis pada rapat, jamuan, dan lomba.</p>
<h4>Poin bahasan</h4><p>Soal k = 5 berselang-seling; soal m = 6, n = 4 terpisah; soal mustahil.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan (k - 1)! x k! untuk m = n = k, dan (m - 1)! x P(m, n) untuk m &gt; n.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah masing-masing jenis lebih dulu; pastikan jenis terbanyak menjadi kerangka lingkaran.</p>
<h4>Contoh &amp; latihan</h4><p>Lima dokter dan lima perawat duduk berselang-seling: 4! x 5! = 24 x 120 = 2.880 cara. Latihan: Enam guru dan empat siswa duduk melingkar tanpa dua siswa berdekatan. Berapa susunannya? Kunci: 5! x P(6, 4) = 120 x 360 = 43.200 cara.</p>
<h4>Batas Cakupan</h4><p>Khusus dua jenis kategori; tiga jenis terpisah tidak dibahas di bab ini.</p>
<h4>Keterkaitan</h4><p>Menguji penguasaan penuh Bab 10 sebelum cek rotasi Subbab F. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus komplemen 2-orang pada soal 3 atau 4 orang yang tidak boleh bersebelahan.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Memastikan pengisian celah setelah Tahap 1 tidak menimbulkan rotasi ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa karena posisi A telah dikunci secara relatif, tiap pemilihan P(m, n) untuk B bersifat unik.</p>
<h4>Poin bahasan</h4><p>Uji uniknya celah (antara A1-A2 berbeda dengan antara A2-A3).</p>
<h4>Definisi &amp; notasi</h4><p>Karena semua objek A berbeda, celah di antara A_i dan A_{i+1} dapat dibedakan satu sama lain secara mutlak.</p>
<h4>Rumus &amp; prosedur</h4><p>Berikan label pada dua penempatan B yang berbeda; periksa apakah tetangga A-nya sama atau berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Jika A1-B1-A2-A3 diubah menjadi A1-A2-B1-A3, tetangga B1 berubah dari (A1,A2) menjadi (A2,A3) sehingga bukan rotasi. Latihan: Kapan pemisahan jenis bisa menghasilkan rotasi kembar? Kunci: Jika seluruh objek dalam kelompok A identik (tidak dapat dibedakan).</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku bagi objek-objek yang berbeda dalam tiap kategori.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka pengorganisasian tabel kasus di Bab 11. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Membagi hasil (m - 1)! x P(m, n) lagi dengan n karena mengira rotasi B perlu dibuang.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Tabel kasus permutasi bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab 11 melatih pengelompokan soal permutasi bersyarat ke dalam tabel partisi yang saling lepas (mutually exclusive) dan lengkap (exhaustive).</p>
<details>
<summary><h3>A. Kolom syarat</h3></summary>
<p><strong>Catatan:</strong> Merancang kolom-kolom tabel kasus agar setiap syarat posisi tercermin secara tegas dan tidak ambigu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menetapkan kolom syarat yang memisahkan seluruh kemungkinan konfigurasi.</p>
<h4>Poin bahasan</h4><p>Struktur tabel: Nomor Kasus, Deskripsi Syarat, Unit Efektif u, Orientasi Internal.</p>
<h4>Definisi &amp; notasi</h4><p>Partisi valid memenuhi C1 ∩ C2 = ∅ (saling lepas) dan C1 ∪ C2 ∪ ... ∪ Ck = S (menyeluruh).</p>
<h4>Rumus &amp; prosedur</h4><p>Baca daftar syarat pada soal, buat kolom terpisah untuk tiap kategori syarat (rapat, terpisah, berhadapan, urutan tetap).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk soal 6 orang dengan fokus posisi A dan B: kolom syarat membagi semesta menjadi (1) Bersebelahan (jarak 1), (2) Dipisah 1 orang (jarak 2), dan (3) Berhadapan (jarak 3). Latihan: Sebutkan kolom syarat lengkap untuk tabel kasus 5 orang ditinjau dari jarak A dan B. Kunci: (1) Bersebelahan (jarak 1) dan (2) Dipisah 1 orang (jarak 2).</p>
<h4>Batas Cakupan</h4><p>Khusus tabel pencacahan berhingga dengan jumlah kasus kecil (2 hingga 4 kasus).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju pengisian rumus pada Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Membuat kolom kasus yang tumpang tindih sehingga satu susunan terhitung di dua baris.</p>
</details>
<details>
<summary><h3>B. Baris rumus</h3></summary>
<p><strong>Catatan:</strong> Menuliskan ekspresi faktorial yang tepat pada setiap baris kasus sesuai syaratnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencocokkan masing-masing baris syarat dengan rumus (blok, patokan, atau metode celah).</p>
<h4>Poin bahasan</h4><p>Pemetaan baris -&gt; formula; konsistensi patokan antarbaris.</p>
<h4>Definisi &amp; notasi</h4><p>Total akhir diperoleh dari kaidah penjumlahan atas semua baris saling lepas: Total = Σ N_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci objek A di kursi jam 12 pada seluruh baris tabel agar hitungan antarbaris langsung sebanding.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tabel 6 orang (A dikunci di kursi 0): Baris 1 (B di kursi 1 atau 5) -&gt; 2 x 4! = 48; Baris 2 (B di kursi 2 atau 4) -&gt; 2 x 4! = 48; Baris 3 (B di kursi 3) -&gt; 1 x 4! = 24. Latihan: Mengapa jumlah koefisien pengali kursi B selalu n - 1? Kunci: Karena seluruh n - 1 kursi sisa di luar A harus terbagi habis ke dalam baris tabel.</p>
<h4>Batas Cakupan</h4><p>Semua baris memakai semesta dan patokan yang sama.</p>
<h4>Keterkaitan</h4><p>Menyiapkan rumus untuk pengisian penuh di Subbab C. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Mengalikan angka antarbaris alih-alih menjumlahkannya.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi satu tabel kasus lengkap untuk 6 delegasi meja bundar dengan syarat gabungan posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung tiap baris tabel dan memverifikasi jumlah totalnya terhadap 5! = 120.</p>
<h4>Poin bahasan</h4><p>Tabel 3 baris lengkap untuk n = 6; jumlah verifikasi 48 + 48 + 24 = 120.</p>
<h4>Definisi &amp; notasi</h4><p>Pada n = 6 dengan A di posisi 0: jarak 1 = 48, jarak 2 = 48, jarak 3 = 24; jumlah = 120.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis nilai numerik setiap baris, jumlahkan, lalu cocokan dengan (n - 1)! = 120.</p>
<h4>Contoh &amp; latihan</h4><p>Jika soal meminta 'A dan B tidak bersebelahan maupun berhadapan pada meja 6 kursi', langsung ambil Baris 2 (jarak 2) = 48 cara! Latihan: Dari tabel yang sama, berapa cara jika A dan B boleh bersebelahan atau berhadapan? Kunci: Baris 1 + Baris 3 = 48 + 24 = 72 cara.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada meja bundar genap n = 6 dengan dua tokoh fokus.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan Subbab A dan B sebelum audit konsistensi Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Membuang Baris 3 (berhadapan) saat menghitung total verifikasi semesta.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji kelengkapan tabel dengan memeriksa apakah Σ N_i = (n - 1)! tanpa selisih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan baris yang terlewat atau ganda hitung lewat selisih jumlah.</p>
<h4>Poin bahasan</h4><p>Uji neraca semesta: Δ = (n - 1)! - Σ N_i; bila Δ &gt; 0 ada kasus hilang, bila Δ &lt; 0 ada ganda hitung.</p>
<h4>Definisi &amp; notasi</h4><p>Tabel dinyatakan terverifikasi bila Δ = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total tanpa syarat lebih dulu, lalu bandingkan dengan jumlah semua baris tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 7, bila jumlah 2 baris baru 480 padahal 6! = 720, terdapat Δ = 240 kasus yang belum terpetakan (yaitu jarak 1 = 2 x 5! = 240). Latihan: Pada n = 5, tabel jarak 1 (12) dan jarak 2 (12) dijumlahkan = 24. Apakah valid? Kunci: Valid, karena 4! = 24 sehingga Δ = 0.</p>
<h4>Batas Cakupan</h4><p>Khusus verifikasi partisi satu himpunan semesta siklis.</p>
<h4>Keterkaitan</h4><p>Menjaga akurasi Subbab C sebelum tinjauan rotasi Subbab E. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Tidak pernah menjumlahkan kembali semua baris tabel untuk mengecek kecocokan dengan (n - 1)!.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada dua baris tabel berbeda yang sebenarnya mewakili kelas rotasi yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan jarak searah vs jarak terpendek pada lingkaran.</p>
<h4>Poin bahasan</h4><p>Jarak siklis terpendek d(A,B) = min(|i - j|, n - |i - j|).</p>
<h4>Definisi &amp; notasi</h4><p>Pada n = 6, posisi 1 dan posisi 5 sama-sama berjarak 1 dari posisi 0 (digabung ke Baris 1, tidak dipisah jadi kelas berbeda jika hanya mengukur kedekatan).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji setiap pasangan baris dengan memutar lingkaran; jika salah satu berubah menjadi baris lain, satukan.</p>
<h4>Contoh &amp; latihan</h4><p>Kursi 2 dan kursi 4 sama-sama berjarak 2 langkah dari kursi 0, namun berbeda sisi (kiri vs kanan) sehingga keduanya menyumbang 2 pilihan bagi B dalam baris jarak-2. Latihan: Untuk n = 7, berapa banyak kursi berbeda pada baris jarak-3 dari kursi 0? Kunci: 2 kursi (posisi 3 dan posisi 4).</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada meja bundar berorientasi tanpa refleksi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum katalog kesalahan umum di Bab 12. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Memisahkan kursi 1 dan kursi 5 menjadi dua kasus tetapi masing-masing tetap diberi bobot 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum permutasi bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membedah tiga kekeliruan tersering dalam permutasi bersyarat beserta cara mendeteksi dan memperbaikinya secara sistematis.</p>
<details>
<summary><h3>A. Lupa membagi putaran</h3></summary>
<p><strong>Catatan:</strong> Mengenali kesalahan memakai rumus barisan lurus n! pada soal meja bundar tanpa kursi bernomor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung mendeteksi kelebihan faktor n pada jawaban soal melingkar.</p>
<h4>Poin bahasan</h4><p>Diagnosis rasio n! / (n - 1)! = n; kata kunci pemicu kesalahan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika jawaban melebihi (n - 1)!, periksa apakah pembagian rotasi n telah terlewat.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan jawaban kandidat dengan nilai (n - 1)!; bila tepat n kali lebih besar, bagi dengan n.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim: '6 tamu di meja bundar dapat duduk dalam 6! = 720 cara.' Diagnosis: lupa membagi 6 rotasi. Perbaikan: 720 / 6 = 120 cara. Latihan: Perbaiki klaim '8 anggota tim duduk melingkar dengan 1 pasangan rapat memberi 2 x 7! = 10.080 cara.' Kunci: Lupa membagi rotasi blok; hasil benar 2 x 6! = 1.440.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada kesalahan akibat lupa simetri rotasi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju kesalahan penyatuan blok pada Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Langsung menghitung n! begitu melihat angka n tanpa memeriksa bentuk geometri tempat duduk.</p>
</details>
<details>
<summary><h3>B. Salah menyatukan blok</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi dua kesalahan blok: lupa mengurangi unit (n - k + 1) dan lupa mengalikan faktorial internal k!.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kedua jenis salah hitung blok serta menghitung ulang dengan benar.</p>
<h4>Poin bahasan</h4><p>Kesalahan 1: (n - 1)! x k! (unit salah). Kesalahan 2: (n - k)! (internal k! hilang).</p>
<h4>Definisi &amp; notasi</h4><p>Formula benar untuk 1 blok ukuran k di antara n orang melingkar: (n - k)! x k!.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek dua pertanyaan: (1) berapa unit setelah ikat? (2) berapa urutan internal di dalam blok?</p>
<h4>Contoh &amp; latihan</h4><p>Pada 6 orang dengan 3 orang wajib berdampingan: siswa A menulis 3! = 6 (lupa internal 3!); siswa B menulis 5! x 3! = 720 (unit masih 6). Jawaban benar: u = 6 - 3 + 1 = 4, sehingga 3! x 3! = 6 x 6 = 36. Latihan: Koreksi klaim untuk 7 orang dengan 2 orang berdampingan yang dijawab 5! = 120. Kunci: Lupa internal 2!; hasil benar 5! x 2! = 240.</p>
<h4>Batas Cakupan</h4><p>Khusus blok yang tidak terkunci urutan internalnya.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab A ke kesalahan mengabaikan larangan di Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Mengira satu blok isi 3 hanya memiliki 3 urutan internal (seharusnya 3! = 6).</p>
</details>
<details>
<summary><h3>C. Mengabaikan larangan</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi kesalahan lupa mengurangkan kasus terlarang atau lupa faktor 2 pada komplemen pasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi jawaban syarat 'tidak bersebelahan' yang masih memuat susunan melanggar.</p>
<h4>Poin bahasan</h4><p>Cek selisih komplemen; lupa kursi penutup lingkaran (kursi n bertetangga dengan kursi 1).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 1 pasangan dilarang berdampingan di lingkaran: (n - 1)! - 2(n - 2)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ulang 1 contoh yang melanggar syarat; jika contoh itu masih termasuk dalam hitungan awal, berarti larangan belum dibuang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 5 orang dengan A dan B dilarang berdampingan, siswa mengira cukup menghitung 4! - 3! = 18 (lupa membalik B-A). Koreksi: 4! - 2(3!) = 24 - 12 = 12 cara. Latihan: Koreksi klaim bahwa untuk 4 orang dengan A, B dilarang dekat terdapat 3! = 6 cara. Kunci: Larangan belum dikurangkan; hasil benar 3! - 2(2!) = 2 cara.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada kesalahan larangan satu pasangan berdampingan.</p>
<h4>Keterkaitan</h4><p>Melengkapi tiga kesalahan utama Bab 12 sebelum panduan perbaikan Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengurangkan hanya sekali (AB) tanpa mengurangkan kebalikannya (BA).</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menerapkan daftar periksa audit 4-langkah sebelum mengunci jawaban akhir soal permutasi bersyarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi jawaban keliru sendiri secara cepat dengan checklist terstruktur.</p>
<h4>Poin bahasan</h4><p>Checklist: (1) Siklis/Linear/Kalung? (2) Jumlah unit u? (3) Internal k!? (4) Komplemen terlarang lengkap?</p>
<h4>Definisi &amp; notasi</h4><p>Setiap jawaban sah harus lolos uji batas 0 &lt;= jawaban &lt;= (n - 1)! dan uji kasus kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan keempat pertanyaan berurutan dari kanan ke kiri (cek apakah jawaban masuk akal sebelum memeriksa faktor pengali).</p>
<h4>Contoh &amp; latihan</h4><p>Jawaban 500 untuk soal 6 orang melingkar langsung tertolak oleh cek batas (5! = 120 &lt; 500). Telusuri daftar cek: ditemukan lupa membagi 6 rotasi. Latihan: Daftar cek nomor berapa yang langsung menangkap jawaban 360 untuk soal 6 orang berselang-seling 3 pria-3 wanita? Kunci: Cek batas atas (360 &gt; 120) dan cek Tahap 1 (2! x 3! = 12).</p>
<h4>Batas Cakupan</h4><p>Berlaku umum untuk seluruh soal Buku 04.</p>
<h4>Keterkaitan</h4><p>Menyatukan Subbab A-C menuju catatan ringkas Subbab E. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Langsung menyerahkan angka hasil kali kalkulator tanpa melewati cek batas (n - 1)!.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merekam tabel ringkas 'Kesalahan -&gt; Gejala -&gt; Perbaikan' untuk keempat bab inti sebelumnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat lembar diagnostik pribadi agar tidak mengulang kesalahan yang sama pada Bab 13-18.</p>
<h4>Poin bahasan</h4><p>Empat baris diagnostik: lupa rotasi, lupa refleksi kalung, salah unit/internal blok, lupa arah komplemen.</p>
<h4>Definisi &amp; notasi</h4><p>Kartu rangkuman cepat satu halaman sebagai pegangan latihan campuran.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis satu contoh angka salah dan satu angka benar di setiap baris tabel diagnostik.</p>
<h4>Contoh &amp; latihan</h4><p>Baris 'Kalung': Salah = (n-1)! untuk gelang 5 manik (24); Benar = (n-1)!/2 (12). Latihan: Lengkapi baris '1 Pasang Hadap' untuk n = 6. Kunci: Salah = 2 x 4! (48); Benar = 4! (24).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 12 sebelum masuk ke paket latihan intensif Bab 13.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan dari teori ke latihan terpadu Bab 13-14. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menulis catatan yang hanya berisi definisi tanpa menyertakan angka pembanding salah vs benar.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan permutasi lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab 13 menyediakan latihan komputasi permutasi lingkaran berjenjang mulai dari n = 4, n = 6, hingga soal campuran dengan pembahasan lengkap.</p>
<details>
<summary><h3>A. Soal empat orang</h3></summary>
<p><strong>Catatan:</strong> Melatih penghitungan dan enumerasi cepat seluruh kasus pada meja bundar berisi tepat 4 orang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan seluruh variasi soal n = 4 (bebas, 1 pasang rapat, 1 pasang hadap, dan tak berdampingan).</p>
<h4>Poin bahasan</h4><p>Semesta n = 4: 3! = 6; rapat = 4; hadap/tak rapat = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi jumlah: Rapat (4) + Berhadapan (2) = 6 = Total siklis n = 4.</p>
<h4>Rumus &amp; prosedur</h4><p>Patok orang pertama (A) di jam 12, lalu tempatkan 3 orang lain secara manual untuk membuktikan setiap rumus.</p>
<h4>Contoh &amp; latihan</h4><p>Empat orang (Ardi, Bela, Cakra, Dina) duduk di meja bundar: total bebas = (4 - 1)! = 6 susunan. Jika Ardi dan Bela wajib berdampingan = 2! x 2! = 4 susunan. Latihan: Berapa susunan jika Ardi dan Bela dilarang berdampingan pada meja 4 kursi itu? Kunci: 6 - 4 = 2 susunan (keduanya wajib berhadapan).</p>
<h4>Batas Cakupan</h4><p>Khusus tepat n = 4 orang berbeda di meja bundar.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju ukuran lebih besar n = 6 pada Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengira soal 4 orang menghasilkan 4! = 24 susunan melingkar.</p>
</details>
<details>
<summary><h3>B. Soal enam orang</h3></summary>
<p><strong>Catatan:</strong> Melatih variasi lengkap untuk tepat 6 orang di meja bundar dengan syarat tunggal maupun sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal n = 6 (bebas, 1 pasang rapat, 1 pasang hadap, 3 pria-3 wanita selang-seling).</p>
<h4>Poin bahasan</h4><p>Semesta n = 6: 5! = 120; 1 pasang rapat = 48; 1 pasang hadap = 24; 3P-3W selang-seling = 12.</p>
<h4>Definisi &amp; notasi</h4><p>Cek perbandingan n = 6: 120 &gt;= 48 &gt;= 24 &gt;= 12.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis syarat lebih dulu, pilih rumus (Bab 1, 4, 9, atau 10), lalu hitung nilai eksaknya.</p>
<h4>Contoh &amp; latihan</h4><p>Enam orang di meja bundar: total tanpa syarat = (6 - 1)! = 5! = 120. Bila 1 pasang tertentu wajib bersebelahan = 4! x 2! = 48. Latihan: Untuk 6 orang yang sama (3 pria, 3 wanita), hitung banyak susunan berselang-seling. Kunci: 2! x 3! = 2 x 6 = 12 susunan.</p>
<h4>Batas Cakupan</h4><p>Khusus tepat n = 6 orang berbeda.</p>
<h4>Keterkaitan</h4><p>Menaikkan tingkat latihan dari Subbab A menuju soal campuran Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menukar hasil 1 pasang hadap (24) dengan 1 pasang rapat (48).</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan soal meja bundar biasa, patokan kursi khusus, dan gelang manik dalam satu paket latihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilah secara mandiri apakah suatu soal termasuk permutasi linear, siklis, atau kalung.</p>
<h4>Poin bahasan</h4><p>Identifikasi kata kunci: 'bernomor' (linear), 'meja bundar' (siklis), 'gelang/kalung' (bagi 2).</p>
<h4>Definisi &amp; notasi</h4><p>Linear: n!; Siklis: (n - 1)!; Kalung (n &gt;= 3): (n - 1)! / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca setiap butir dengan teliti, tuliskan jenis simetrinya sebelum menghitung.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga soal campuran: (1) 5 siswa di kursi bernomor 1-5 -&gt; 5! = 120; (2) 5 siswa di meja bundar polos -&gt; 4! = 24; (3) 5 manik berbeda pada gelang -&gt; 4!/2 = 12. Latihan: Hitung untuk 7 orang di meja bundar dengan ketua tetap di kursi utara dan wakil di kanannya. Kunci: 1 x 1 x 5! = 120.</p>
<h4>Batas Cakupan</h4><p>Mencampur tiga model utama tanpa menggabungkan dua blok kompleks.</p>
<h4>Keterkaitan</h4><p>Menguji ketelitian pemilihan rumus sebelum pembahasan Subbab D. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus yang sama untuk semua soal dalam satu paket campuran.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan alasan langkah demi langkah atas jawaban Subbab A, B, dan C beserta jebakan umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi pengerjaan sendiri dan menjelaskan mengapa suatu opsi alternatif salah.</p>
<h4>Poin bahasan</h4><p>Pemisahan tahap hitung; perbandingan hasil salah vs benar; pengecekan batas atas.</p>
<h4>Definisi &amp; notasi</h4><p>Kualitas pembahasan diukur dari kejelasan alasan pembagi rotasi dan jumlah unit efektif.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap angka antara dengan hasil kunci; jika berbeda faktor 2 atau n, periksa refleksi atau rotasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal 5 manik berbeda (12 cara), jawaban 24 muncul bila lupa membagi 2 untuk refleksi gelang. Jawaban 120 muncul bila memakai 5! linear. Latihan: Jika soal 6 orang dengan 2 orang tak bersebelahan dijawab 96, kesalahan apa yang terjadi? Kunci: Hanya mengurangkan 4! sekali (120 - 24 = 96), seharusnya dikurang 2(4!) = 48 menjadi 72.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada umpan balik formatif paket latihan Bab 13.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab A-C sebelum latihan tambahan Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Hanya mencocokkan angka akhir tanpa menelusuri letak kesalahan faktor.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Menyediakan paket soal tambahan berukuran n = 5, 7, dan 8 untuk memantapkan kecepatan berhitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal permutasi lingkaran bernilai n lebih besar tanpa kesalahan faktorial.</p>
<h4>Poin bahasan</h4><p>Faktorial lanjutan: 6! = 720, 7! = 5.040; variasi satu syarat tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan hafal 0! sampai 7! agar perhitungan soal meja bundar cepat dan presisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Sederhanakan perkalian berurutan atau keluarkan faktor bersama sebelum mengalikan.</p>
<h4>Contoh &amp; latihan</h4><p>Tujuh tamu di meja bundar dengan satu pasangan dilarang berdampingan: (7 - 3)(7 - 2)! = 4 x 120 = 480 cara. Latihan: Hitung untuk 8 tamu bila satu pasangan wajib bersebelahan. Kunci: 2 x 6! = 2 x 720 = 1.440 cara.</p>
<h4>Batas Cakupan</h4><p>Belum mencakup multi-blok kompleks (dibahas di Bab 14).</p>
<h4>Keterkaitan</h4><p>Memperkuat kefasihan sebelum cek rotasi Subbab F. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung 6! = 620 atau 7! = 5.400 saat mengerjakan tanpa kalkulator.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Memastikan ketajaman pembaca mendeteksi susunan kembar akibat rotasi pada soal berukuran n = 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji dua susunan 6 huruf melingkar dengan metode patok dan baca searah jarum jam.</p>
<h4>Poin bahasan</h4><p>Pengecekan substring ganda pada deret 6 simbol.</p>
<h4>Definisi &amp; notasi</h4><p>Dua susunan n = 6 sama jika bacaan searah jarum jam dari A identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari huruf A pada kedua diagram, baca 5 huruf berikutnya searah jarum jam, lalu bandingkan satu per satu.</p>
<h4>Contoh &amp; latihan</h4><p>Uji (D-E-F-A-B-C) vs (F-A-B-C-D-E): dibaca dari A keduanya menghasilkan A-B-C-D-E-F sehingga identik! Latihan: Uji (A-C-B-D-E-F) vs (D-E-F-A-B-C). Kunci: Dibaca dari A menjadi A-C-B-D-E-F vs A-B-C-D-E-F; berbeda (B dan C tertukar).</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada susunan melingkar tanpa pantulan cermin.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka latihan khusus blok di Bab 14. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek apakah elemen yang berseberangan sama tanpa memeriksa urutan sisanya.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan permutasi blok</h2></summary>
<p><strong>Catatan:</strong> Bab 14 memusatkan latihan pada pemodelan dua blok, tiga blok, serta blok campuran dengan individu bebas di sekeliling meja bundar.</p>
<details>
<summary><h3>A. Soal dua blok</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan berbagai konfigurasi dengan tepat dua blok saling lepas di meja bundar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung unit efektif u = n - (k1 + k2) + 2 beserta dua faktorial internalnya.</p>
<h4>Poin bahasan</h4><p>Dua blok berukuran (k1, k2) plus individu bebas; rumus (u - 1)! x k1! x k2!.</p>
<h4>Definisi &amp; notasi</h4><p>Contoh ukuran: dua blok isi 2 pada n = 6 memberi u = 4 -&gt; 3! x 2! x 2! = 24.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung sisa individu luar blok, tambah 2 (untuk kedua blok) guna mendapat u, lalu kalikan (u - 1)! x k1! x k2!.</p>
<h4>Contoh &amp; latihan</h4><p>Tujuh orang terdiri atas blok B1 (2 orang) dan blok B2 (3 orang) serta 2 individu luar. Unit u = 2 + 2 = 4. Total = (4 - 1)! x 2! x 3! = 6 x 2 x 6 = 72 susunan. Latihan: Hitung untuk 8 orang dengan dua blok masing-masing berisi 2 orang (4 individu luar). Kunci: u = 4 + 2 = 6; 5! x 2! x 2! = 120 x 4 = 480 susunan.</p>
<h4>Batas Cakupan</h4><p>Dua blok diasumsikan tidak saling berbagi anggota.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal tiga blok di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menulis u = 2 meskipun masih ada individu di luar kedua blok.</p>
</details>
<details>
<summary><h3>B. Soal tiga blok</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan susunan melingkar yang memuat tepat tiga blok berbeda secara akurat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan (u - 1)! x k1! x k2! x k3! baik tanpa maupun dengan individu di luar blok.</p>
<h4>Poin bahasan</h4><p>Tiga blok (k1, k2, k3); jika tanpa individu luar u = 3 -&gt; (3 - 1)! = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Total = (u - 1)! x k1! x k2! x k3! dengan u = n - (k1 + k2 + k3) + 3.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis daftar ukuran tiap blok, jumlahkan individu di luar blok, hitung u, lalu selesaikan faktorialnya.</p>
<h4>Contoh &amp; latihan</h4><p>Sembilan anggota terdiri atas tiga kelompok berdampingan berukuran 2, 3, dan 4 (tanpa individu luar): u = 3 blok, susunan = (3 - 1)! x 2! x 3! x 4! = 2 x 2 x 6 x 24 = 576 susunan. Latihan: Jika ada 8 orang yang memuat tiga blok masing-masing berisi 2 orang ditambah 2 individu bebas, hitung total susunannya. Kunci: u = 2 + 3 = 5; 4! x 2! x 2! x 2! = 24 x 8 = 192 susunan.</p>
<h4>Batas Cakupan</h4><p>Setiap blok harus tetap utuh tanpa diselingi anggota blok lain.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab A ke tiga blok sebelum soal campuran Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus dua blok sehingga melupakan faktorial internal blok ketiga.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan blok berdampingan dengan syarat internal terkunci (misalnya ketua harus di ujung blok).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan faktorial internal blok bila urutan di dalam blok dibatasi.</p>
<h4>Poin bahasan</h4><p>Blok berurutan terkunci (internal = 1); blok berujung tetap (internal = (k - 2)! x 2).</p>
<h4>Definisi &amp; notasi</h4><p>Bila k orang wajib berdampingan dengan 1 orang khusus di tengah (k ganjil): internal = (k - 1)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung u seperti biasa, namun ganti k! dengan banyak susunan internal blok yang sah sesuai syarat tambahan.</p>
<h4>Contoh &amp; latihan</h4><p>Enam orang dengan 3 orang wajib berdampingan dan A harus tepat di tengah blok: u = 4 unit, internal blok = 2! (B, C di kiri/kanan A). Total = 3! x 2! = 12 cara. Latihan: Hitung untuk 7 orang dengan 3 orang wajib berdampingan namun urutannya sudah dikunci satu arah (B-A-C). Kunci: u = 5, internal = 1; total = 4! x 1 = 24 cara.</p>
<h4>Batas Cakupan</h4><p>Khusus modifikasi urutan internal pada satu blok utama.</p>
<h4>Keterkaitan</h4><p>Menaikkan penalaran sebelum pembahasan Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Tetap mengalikan k! penuh meski soal sudah mengunci posisi anggota di dalam blok.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menguraikan langkah koreksi atas kesalahan umum dalam pengerjaan soal Subbab A, B, dan C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah angka u dan faktorial internal blok sudah sesuai teks soal.</p>
<h4>Poin bahasan</h4><p>Audit dua faktor terpisah: faktor eksternal (u - 1)! dan faktor internal Π(ki!).</p>
<h4>Definisi &amp; notasi</h4><p>Bila hasil salah dengan rasio 2, 6, atau 24, curigai faktorial internal blok terlewat.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan perhitungan eksternal dan internal dalam dua baris berbeda sebelum dikalikan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal 9 orang (3 blok: 2, 3, 4), jika siswa menjawab 288, ternyata ia hanya menghitung 3! x 4! x 2 = 288 (lupa salah satu faktor 2!). Jawaban benar: 2 x 2 x 6 x 24 = 576. Latihan: Pada soal 7 orang (blok 3 dan blok 2 plus 2 bebas), jika jawaban tercatat 12, bagian mana yang hilang? Kunci: Kedua faktorial internal (2! x 3! = 12) hilang; seharusnya 6 x 12 = 72.</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis hasil latihan blok Bab 14.</p>
<h4>Keterkaitan</h4><p>Memantapkan Subbab A-C menuju uji rotasi Subbab E. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Langsung mengalikan semua bilangan dalam satu baris sehingga sulit melacak faktor yang hilang.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Mengecek kesetaraan rotasi untuk susunan melingkar yang terdiri dari tiga blok besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pergeseran posisi blok dari pembalikan anggota di dalam satu blok.</p>
<h4>Poin bahasan</h4><p>Patok blok terbesar sebagai acuan; periksa urutan blok lain dan isi masing-masing.</p>
<h4>Definisi &amp; notasi</h4><p>Pada tiga blok (B1, B2, B3), hanya ada 2 urutan blok melingkar: B1-B2-B3 dan B1-B3-B2.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai ketiga blok dengan huruf kapital, patok B1, lalu periksa kesamaan urutan searah jarum jam dan isi internal tiap blok.</p>
<h4>Contoh &amp; latihan</h4><p>Susunan [B2-B3-B1] identik dengan [B1-B2-B3], tetapi [B1-B2-B3] berbeda dengan [B1-B3-B2]. Latihan: Pada [B1-B2-B3] dengan B1=(x,y), apakah memutar meja 120 derajat mengubah B1 menjadi (y,x)? Kunci: Tidak, rotasi menjaga urutan searah jarum jam internal B1 tetap (x,y).</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada meja bundar tanpa pantulan cermin.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka penerjemahan soal cerita di Bab 15. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap rotasi 180 derajat membalik urutan anggota dalam blok.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita susunan meja</h2></summary>
<p><strong>Catatan:</strong> Bab 15 melatih strategi empat langkah menyelesaikan soal cerita nyata tentang jamuan, rapat, dan diskusi meja bundar.</p>
<details>
<summary><h3>A. Membaca syarat duduk</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan kalimat bahasa Indonesia dalam soal cerita menjadi daftar syarat matematis yang presisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekstrak nilai n, bentuk meja, dan setiap syarat posisi (rapat, terpisah, hadap, atau acuan) dari paragraf soal.</p>
<h4>Poin bahasan</h4><p>Kata kunci 'berdampingan', 'berseberangan', 'tidak berdekatan', 'kursi pimpinan', 'meja tanpa nomor'.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap soal cerita dipecah menjadi tupel: (n, jenis simetri, daftar syarat).</p>
<h4>Rumus &amp; prosedur</h4><p>Garis bawahi semua tokoh, cek apakah ada kursi khusus/bernomor, lalu tulis syarat dalam notasi singkat.</p>
<h4>Contoh &amp; latihan</h4><p>Soal cerita: 'Pada jamuan meja bundar untuk 6 tamu, ketua dan sekretaris wajib duduk bersebelahan.' Ekstraksi: n = 6, siklis biasa (tanpa refleksi), syarat = 1 blok beranggotakan 2 (K, S). Total = (6 - 2)! x 2! = 24 x 2 = 48 susunan. Latihan: Ekstrak syarat dan hitung hasil untuk: 'Tujuh peserta lomba duduk melingkar; juara 1 dan juara 2 dilarang bersebelahan.' Kunci: n = 7, siklis, komplemen 1 pasangan -&gt; 6! - 2(5!) = 480 susunan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada soal cerita meja bundar dengan satu syarat dominan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju pemilihan rumus di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Melewatkan satu kata negasi ('tidak boleh') sehingga menghitung kasus kebalikannya.</p>
</details>
<details>
<summary><h3>B. Memilih rumus</h3></summary>
<p><strong>Catatan:</strong> Menentukan secara tepat rumus mana dari Bab 1 sampai Bab 10 yang cocok dengan hasil ekstraksi syarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan setiap kondisi soal cerita ke pohon keputusan rumus tanpa ragu.</p>
<h4>Poin bahasan</h4><p>Pohon keputusan: apakah refleksi sah? -&gt; apakah ada blok? -&gt; apakah ada larangan? -&gt; apakah ada berhadapan?</p>
<h4>Definisi &amp; notasi</h4><p>Pilihan utama: (n-1)!, (n-1)!/2, (u-1)!Π(ki!), (n-3)(n-2)!, (n-2)!, atau (k-1)!k!.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan tupel syarat dari Subbab A dengan tepat satu cabang pohon keputusan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk '4 pasang tamu duduk melingkar berpasangan dengan pasangannya': refleksi tidak, blok = 4 pasangan -&gt; (4 - 1)! x 2^4 = 6 x 16 = 96. Latihan: Pilih rumus untuk '5 dokter dan 5 perawat duduk melingkar berselang-seling'. Kunci: Pemisahan jenis (Bab 10): (5 - 1)! x 5! = 2.880.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada soal cerita satu syarat utama.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju eksekusi perhitungan di Subbab C. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Memilih rumus kalung hanya karena soal menyebut 'benda bulat' padahal objeknya manusia.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan operasi faktorial dan perkalian bertahap secara rapi tanpa kesalahan aritmetika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ekspresi faktorial berukuran menengah dengan menyederhanakan suku lebih dulu.</p>
<h4>Poin bahasan</h4><p>Evaluasi tahap demi tahap; pengecekan digit satuan dan kelipatan 10.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap nilai (n - 1)! &gt;= 5! selalu berakhiran digit 0 karena memuat faktor 2 x 5.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis setiap faktor faktorial secara eksplisit sebelum mengalikan.</p>
<h4>Contoh &amp; latihan</h4><p>Tujuh orang duduk melingkar dengan 3 pengurus wajib berdampingan: u = 5, Total = 4! x 3! = 24 x 6 = 144. Latihan: Hitung susunan 8 orang dengan 2 orang wajib berhadapan di meja bundar. Kunci: (8 - 2)! = 6! = 720.</p>
<h4>Batas Cakupan</h4><p>Perhitungan dilakukan secara eksak tanpa aproksimasi Stirling.</p>
<h4>Keterkaitan</h4><p>Menyambung Subbab B menuju penulisan kesimpulan Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Salah mengalikan 24 x 6 menjadi 124 alih-alih 144.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menuliskan jawaban akhir soal cerita dalam kalimat lengkap lengkap dengan satuan dan asumsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kewajaran hasil dan merangkumnya sesuai pertanyaan teks soal.</p>
<h4>Poin bahasan</h4><p>Kalimat kesimpulan lengkap; pencantuman asumsi ('kursi tidak bernomor, refleksi dianggap berbeda').</p>
<h4>Definisi &amp; notasi</h4><p>Kesimpulan baik menjawab tepat apa yang ditanyakan soal, bukan sekadar menuliskan angka polos.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis satu kalimat penutup yang memuat jumlah susunan, satuan ('susunan berbeda'), dan syarat utamanya.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: 'Terdapat 144 susunan duduk berbeda di meja bundar yang menempatkan ketiga pengurus selalu bersebelahan.' Latihan: Tulis kalimat kesimpulan untuk hasil 480 pada soal 7 peserta dengan juara 1-2 terpisah. Kunci: 'Terdapat 480 susunan duduk melingkar berbeda dengan juara 1 dan juara 2 tidak bersebelahan.'</p>
<h4>Batas Cakupan</h4><p>Menekankan komunikasi matematis akhir soal cerita.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab C sebelum pencatatan ringkas Subbab E. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan tanpa mengecek apakah yang ditanya soal 'berapa cara' atau 'peluang'.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merekam alur 4 langkah penyelesaian soal cerita meja bundar (Ekstrak -&gt; Pilih -&gt; Hitung -&gt; Simpulkan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai lembar kerja 4 kolom untuk seluruh soal cerita meja bundar di ujian maupun latihan.</p>
<h4>Poin bahasan</h4><p>Template catatan 4 kotak; satu contoh soal cerita terisi penuh sebagai acuan.</p>
<h4>Definisi &amp; notasi</h4><p>Alur baku meminimalkan risiko salah baca syarat pada soal panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>Sediakan ruang kosong di tiap langkah untuk mencoret pengecoh pada teks cerita.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh pengecoh: 'Rapat dimulai pukul 09.00 di lantai 3 untuk 6 orang.' Waktu dan lantai dibuang; hanya n = 6 yang dipakai. Latihan: Identifikasi data pengecoh pada soal '8 tamu undangan makan 3 menu di meja bundar, 1 pasang wajib berhadapan.' Kunci: '3 menu' adalah pengecoh; yang dipakai n = 8 dan syarat 1 pasang hadap -&gt; 6! = 720.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 15 sebelum perbandingan sistematis Bab 16.</p>
<h4>Keterkaitan</h4><p>Menghubungkan soal cerita ke komparasi teori di Bab 16. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Memasukkan angka pengecoh cerita (jumlah jam, nomor ruangan, jumlah menu) ke dalam nilai n.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Membandingkan lingkaran dan linear</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menyandingkan secara kuantitatif dan konseptual permutasi linear (n!), melingkar ((n - 1)!), dan kalung ((n - 1)!/2).</p>
<details>
<summary><h3>A. Hasil lebih kecil</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa penghilangan simetri selalu memperkecil jumlah susunan berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengurutkan n! &gt;= (n - 1)! &gt;= (n - 1)!/2 untuk seluruh n &gt;= 3.</p>
<h4>Poin bahasan</h4><p>Prinsip pembagian oleh ukuran grup simetri: |Orbit| = 1 (linear), n (siklis), 2n (kalung).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n &gt;= 3: P_linear(n) = n x P_siklis(n) = 2n x P_kalung(n).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan berapa banyak transformasi identitas (1, n, atau 2n) yang diizinkan oleh soal.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 4: linear = 24, siklis = 6 (4x lebih kecil), kalung = 3 (8x lebih kecil). Latihan: Sebutkan urutan dan rasio untuk n = 5. Kunci: 120 &gt;= 24 &gt;= 12 (rasio 5x dan 10x).</p>
<h4>Batas Cakupan</h4><p>Hanya untuk objek-objek yang seluruhnya berbeda.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju tabel pembanding Subbab B. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menyangka permutasi melingkar bisa lebih besar dari permutasi linear.</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menyajikan perbandingan berdampingan untuk n = 3, 4, 5, 6, 7 beserta pertumbuhan rasionya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan seberapa cepat selisih mutlak antara linear, siklis, dan kalung tumbuh.</p>
<h4>Poin bahasan</h4><p>Tabel 5 baris (n = 3..7) berisi linear, siklis, kalung, dan selisih n! - (n-1)!.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih P_linear - P_siklis = n! - (n - 1)! = (n - 1) x (n - 1)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (n - 1)!, kalikan n untuk linear, dan bagi 2 untuk kalung.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 6: linear = 720, siklis = 120, kalung = 60, selisih linear-siklis = 600. Latihan: Lengkapi nilai untuk n = 7. Kunci: Linear 5.040, siklis 720, kalung 360, selisih linear-siklis 4.320.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada perbandingan numerik n = 3 sampai 7.</p>
<h4>Keterkaitan</h4><p>Memperjelas Subbab A sebelum pengujian Subbab C. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung selisih n! - (n - 1)! sebagai 1 alih-alih (n - 1)(n - 1)!.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rasio antar-model pada kasus bersyarat (misalnya 1 pasangan rapat linear vs siklis).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah rasio tetap terjaga ketika syarat blok ditambahkan.</p>
<h4>Poin bahasan</h4><p>Linear 1 blok ukuran 2 = 2(n - 1)!; Siklis 1 blok ukuran 2 = 2(n - 2)!; rasio tetap (n - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 1 blok ukuran k di antara n objek: rasio linear/siklis = (n - k + 1) = u.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua sisi secara terpisah lalu bagi keduanya; pastikan rasionya tepat sama dengan jumlah unit u.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 5, 1 blok ukuran 2 (u = 4): linear = 2 x 4! = 48; siklis = 2 x 3! = 12; rasio = 48 / 12 = 4 = u! Latihan: Hitung rasio linear/siklis untuk n = 6 dengan 1 blok ukuran 3. Kunci: u = 4; linear = 4! x 3! = 144, siklis = 3! x 3! = 36, rasio = 4 = u.</p>
<h4>Batas Cakupan</h4><p>Khusus perbandingan dengan satu syarat blok.</p>
<h4>Keterkaitan</h4><p>Memperdalam Subbab B menuju simpulan Subbab D. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Mengira rasio linear/siklis pada kasus blok masih n, padahal berubah menjadi jumlah unit u.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan prinsip umum bahwa pembagian simetri berlaku terhadap jumlah unit efektif, bukan selalu n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dengan tegas kapan membagi n dan kapan membagi u = n - k + 1.</p>
<h4>Poin bahasan</h4><p>Sintesis Bab 4-5 dan Bab 16; pemahaman simetri tingkat unit.</p>
<h4>Definisi &amp; notasi</h4><p>Setelah blok diikat menjadi u unit, seluruh perhitungan melingkar dilakukan atas u unit tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tentukan unit terlebih dahulu sebelum memilih antara u! (linear) dan (u - 1)! (siklis).</p>
<h4>Contoh &amp; latihan</h4><p>Jika 6 orang terdiri atas 2 blok (ukuran 3 dan 3), u = 2: linear = 2! x 3! x 3! = 72; siklis = 1! x 3! x 3! = 36 (rasio u = 2). Latihan: Bandingkan linear vs siklis bagi 2 pasang di antara 6 orang (u = 4). Kunci: Linear 4! x 4 = 96; siklis 3! x 4 = 24 (rasio u = 4).</p>
<h4>Batas Cakupan</h4><p>Menekankan aturan konseptual inti.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan terapan Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Membagi hasil blok linear oleh n penuh sehingga hasilnya terlalu kecil dan bahkan bisa berupa pecahan.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun melingkar</h3></summary>
<p><strong>Catatan:</strong> Melatih kemampuan menentukan apakah dua soal yang mirip termasuk linear, siklis, atau kalung lalu menghitungnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal komparatif berpasangan secara tepat.</p>
<h4>Poin bahasan</h4><p>Pasangan soal 'berbaris di bangku panjang' vs 'duduk di meja bundar'; 'lampu lorong' vs 'lampu cincin'.</p>
<h4>Definisi &amp; notasi</h4><p>Kata kunci ruang terbuka = linear; tertutup searah = siklis; tertutup bolak-balik = kalung.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis keduanya berdampingan, hitung rasio keduanya, dan pastikan rasio sesuai jumlah unit.</p>
<h4>Contoh &amp; latihan</h4><p>Lima anak berbaris di foto (5! = 120) vs melingkar di permainan (4! = 24). Latihan: Bandingkan 6 kunci di papan gantungan dinding lurus vs 6 kunci di ring gantungan kunci bulat. Kunci: Lurus = 6! = 720; ring bulat (kalung) = 5!/2 = 60.</p>
<h4>Batas Cakupan</h4><p>Mencakup tiga jenis simetri dasar Buku 04.</p>
<h4>Keterkaitan</h4><p>Menguji penerapan Subbab D sebelum cek rotasi Subbab F. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Memperlakukan gantungan kunci bulat sebagai meja bundar biasa tanpa membagi 2.</p>
</details>
<details>
<summary><h3>F. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Menguji pasangan konfigurasi untuk melihat mana yang berbeda pada baris lurus tetapi sama pada lingkaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjuk contoh spesifik dua barisan lurus berbeda yang melebur jadi satu susunan melingkar.</p>
<h4>Poin bahasan</h4><p>Pemetaan banyak-ke-satu f: Linear -&gt; Siklis.</p>
<h4>Definisi &amp; notasi</h4><p>Dua barisan lurus yang berbeda menjadi sama di lingkaran jika keduanya berupa pergeseran siklis.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil satu barisan lurus, geser elemen pertama ke belakang, dan tunjukkan keduanya tetap menghasilkan lingkaran identik.</p>
<h4>Contoh &amp; latihan</h4><p>Barisan 12345 dan 34512 berbeda pada antrean loket, tetapi sama saat membentuk lingkaran tari. Latihan: Apakah 12345 dan 54321 berbeda pada antrean, meja bundar, dan kalung? Kunci: Berbeda pada antrean dan meja bundar, tetapi sama pada kalung.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi geometris pemetaan simetri.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum gabungan syarat ganda di Bab 17. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Menyatakan 12345 dan 54321 identik pada meja bundar rapat.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan syarat ganda</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membahas penyelesaian dua syarat yang berlaku serentak pada meja bundar (seperti 1 pasang wajib rapat sekaligus 1 pasang lain dilarang rapat) lewat pemecahan kasus dan komplemen.</p>
<details>
<summary><h3>A. Membaca dua syarat</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi hubungan dua syarat S1 dan S2 (apakah saling bebas, bertentangan, atau berbagi anggota).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasi dua syarat sekaligus sebelum memutuskan rumus gabungan.</p>
<h4>Poin bahasan</h4><p>Syarat S1: wajib rapat (A,B); Syarat S2: dilarang rapat (C,D); pengecekan apakah {A,B} ∩ {C,D} = ∅.</p>
<h4>Definisi &amp; notasi</h4><p>Jika dua syarat saling lepas dan tak bertentangan: |S1 ∩ S2^c| = |S1| - |S1 ∩ S2|.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan himpunan anggota masing-masing syarat dan periksa irisannya terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 6 orang, S1 = (A,B) wajib berdampingan dan S2 = (C,D) dilarang berdampingan. Irisan anggota kosong, sehingga kita cukup menghitung (S1) dikurangi (S1 dan C,D berdampingan). Latihan: Mengapa syarat 'A wajib bersebelahan B' dan 'A wajib berhadapan B' pada meja 6 kursi menghasilkan 0 cara? Kunci: Keduanya saling bertentangan (jarak 1 vs jarak 3).</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada dua syarat yang jelas untuk n = 5..8.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemecahan kasus pada Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengalikan hasil S1 dan S2 seolah keduanya kejadian independen.</p>
</details>
<details>
<summary><h3>B. Memecah kasus</h3></summary>
<p><strong>Catatan:</strong> Menguraikan |S1 ∩ S2^c| menjadi pengurangan dua kejadian blok yang mudah dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan rumus tepat untuk (A,B) rapat dan (C,D) terpisah pada n orang.</p>
<h4>Poin bahasan</h4><p>S1: 1 blok (A,B) -&gt; 2(n - 2)!; S1 ∩ S2: 2 blok (A,B) dan (C,D) -&gt; 4(n - 3)!.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk {A,B} ∩ {C,D} = ∅ pada n &gt;= 4: |S1 ∩ S2^c| = 2(n - 2)! - 4(n - 3)! = 2(n - 4)(n - 3)!.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan syarat wajib (ikat A,B) lebih dulu, lalu terapkan komplemen pada syarat larangan (ikat C,D sebagai kasus gagal).</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 6 orang: S1 (AB rapat) = 2 x 4! = 48; S1 ∩ S2 (AB dan CD sama-sama rapat) = 4 x 3! = 24; hasil = 48 - 24 = 24 susunan. Latihan: Gunakan rumus terfaktor 2(n - 4)(n - 3)! untuk memeriksa n = 7. Kunci: 2(3)(4!) = 6 x 24 = 144 susunan (cocok dengan 2x5! - 4x4! = 240 - 96 = 144).</p>
<h4>Batas Cakupan</h4><p>Khusus dua pasangan saling lepas (tidak berbagi anggota).</p>
<h4>Keterkaitan</h4><p>Menyusun kerangka hitung Subbab A sebelum eksekusi contoh berbeda di Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan orientasi internal CD (faktor 2) saat menghitung irisan S1 ∩ S2.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan variasi baru dua syarat: satu pasang wajib rapat sekaligus satu pasang saling berbagi anggota dilarang rapat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangani dua syarat yang berbagi satu orang (misalnya A rapat B tetapi A tidak rapat C).</p>
<h4>Poin bahasan</h4><p>Kasus berbagi anggota: ikat (A,B) = blok 2; larang C menempel ke sisi bebas A.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n &gt;= 4 dengan (A,B) rapat dan (A,C) terpisah: blok (A,B) punya 2 orientasi; C tidak boleh di sisi A -&gt; 1 kursi terlarang dari (n - 2) kursi bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>Kunci blok (A,B) di jam 12 dengan arah A-B (1 cara); C bebas memilih kursi yang tidak menempel A (n - 3 kursi); sisa (n - 3) orang = (n - 3)!; kali 2 arah AB/BA.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 6 orang, (A,B) wajib rapat tetapi (A,C) dilarang rapat: kunci AB (1 cara). Di luar AB ada 4 kursi, namun 1 kursi menempel A sehingga C punya 3 pilihan kursi. Sisa 3 orang = 3! = 6. Kalikan 2 orientasi (AB/BA) -&gt; 2 x 3 x 6 = 36 susunan. Latihan: Hitung untuk 5 orang dengan syarat sama (AB rapat, AC terpisah). Kunci: 2 x (5 - 3) x 2! = 2 x 2 x 2 = 8 susunan.</p>
<h4>Batas Cakupan</h4><p>Memisahkan dengan jelas kasus anggota saling lepas (Subbab B) vs berbagi anggota (Subbab C).</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab B sebelum uji verifikasi Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengurangi kedua tetangga blok (AB) saat hanya A yang dilarang berdampingan dengan C.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Menguji hasil syarat ganda (Subbab B dan C) menggunakan metode penempatan langsung maupun komplemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan jawaban kedua syarat selalu berada di antara 0 dan |S1|.</p>
<h4>Poin bahasan</h4><p>Batas wajar: 0 &lt;= |S1 ∩ S2^c| &lt;= |S1|; uji balik n = 4 (hasil = 0 untuk kasus saling lepas).</p>
<h4>Definisi &amp; notasi</h4><p>Pada n = 4, jika AB rapat maka dua orang tersisa (CD) pasti otomatis rapat sehingga |S1 ∩ S2^c| = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek hasil pada n = 4; rumus yang benar harus langsung bernilai 0 untuk pasangan saling lepas.</p>
<h4>Contoh &amp; latihan</h4><p>Uji rumus Subbab B pada n = 4: 2(4-2)! - 4(4-3)! = 4 - 4 = 0 (cocok!). Uji Subbab C pada n = 4: 2(4-3)(1!) = 2 (C hanya boleh di sebelah B, tidak boleh di sebelah A -&gt; 2 susunan, cocok!). Latihan: Verifikasi n = 5 pada Subbab B dengan komplemen langsung. Kunci: 2(3!) - 4(2!) = 12 - 8 = 4 susunan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi syarat ganda melalui kasus ekstrem kecil.</p>
<h4>Keterkaitan</h4><p>Menjamin ketepatan Subbab B-C sebelum cek rotasi Subbab E. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa pada n = 4 dua orang sisa otomatis bersebelahan.</p>
</details>
<details>
<summary><h3>E. Memeriksa putaran yang sama</h3></summary>
<p><strong>Catatan:</strong> Memastikan penguncian blok pertama pada syarat ganda sudah menghilangkan semua rotasi kembar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan mengapa mengunci blok pertama tidak membuang susunan yang sah.</p>
<h4>Poin bahasan</h4><p>Blok (A,B) berfungsi ganda: memenuhi S1 sekaligus menjadi jangkar patokan meja.</p>
<h4>Definisi &amp; notasi</h4><p>Sekali arah blok (A,B) dicatat di jam 12, seluruh kursi lain bernomor mutlak.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa orientasi BA tidak mungkin diperoleh dari memutar meja berisi AB.</p>
<h4>Contoh &amp; latihan</h4><p>Pada meja 6 kursi: AB di (0,1) dan BA di (0,1) berbeda karena di AB, B ada di kanan A; sedangkan di BA, B ada di kiri A. Latihan: Jika B1 dan B2 keduanya diikat, mengapa cukup mematok B1 saja (tidak perlu mematok B2)? Kunci: Mematok B1 sudah menghilangkan seluruh simetri rotasi meja.</p>
<h4>Batas Cakupan</h4><p>Khusus meja bundar berorientasi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka kajian kasus terpadu rapat keluarga di Bab 18. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Membagi hasil dengan 2 lagi setelah mematok blok B1.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus susunan rapat keluarga</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menjadi kajian kasus puncak yang memadukan seluruh keterampilan Buku 04 dalam satu skenario terpadu: menata tempat duduk rapat keluarga besar di meja bundar.</p>
<details>
<summary><h3>A. Membaca syarat</h3></summary>
<p><strong>Catatan:</strong> Menganalisis skenario lengkap rapat keluarga berisi 8 anggota: Kakek, Nenek, Ayah, Ibu, Paman, Bibi, Rani, dan Tomi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan seluruh syarat sekaligus: (1) Kakek-Nenek wajib berdampingan, (2) Ayah-Ibu wajib berdampingan, dan (3) Rani-Tomi dilarang berdampingan.</p>
<h4>Poin bahasan</h4><p>n = 8 orang; blok B1 = (Kakek, Nenek); blok B2 = (Ayah, Ibu); larangan S_bad = (Rani, Tomi).</p>
<h4>Definisi &amp; notasi</h4><p>Kombinasi tiga metode: penyatuan blok (Bab 4-5) + komplemen (Bab 6) + syarat ganda (Bab 17).</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar seluruh 8 anggota, lingkari pasangan blok wajib, tandai pasangan terlarang, lalu cek apakah ada tumpang tindih anggota.</p>
<h4>Contoh &amp; latihan</h4><p>Seluruh 3 syarat saling lepas (tidak berbagi anggota): B1 = {Kakek, Nenek}, B2 = {Ayah, Ibu}, terlarang = {Rani, Tomi}, serta 2 anggota bebas {Paman, Bibi}. Latihan: Tuliskan jumlah unit u sebelum menerapkan larangan Rani-Tomi. Kunci: u = 2 blok + 4 individu = 6 unit.</p>
<h4>Batas Cakupan</h4><p>Satu skenario terpadu rapat keluarga yang digunakan konsisten dari Subbab A sampai E.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 dan menyiapkan pemodelan susunan pada Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengira Rani dan Tomi juga merupakan blok wajib sehingga mengurangi u terlalu banyak.</p>
</details>
<details>
<summary><h3>B. Menyusun</h3></summary>
<p><strong>Catatan:</strong> Merancang langkah hitung menggunakan komplemen: Total (B1 dan B2 rapat) dikurangi Gagal (B1, B2, dan Rani-Tomi semuanya rapat).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan model dua langkah secara simbolik sebelum mengisi angka.</p>
<h4>Poin bahasan</h4><p>Model semesta bersyarat S_wajib: u1 = 6 unit; model gagal S_gagal: u2 = 5 unit.</p>
<h4>Definisi &amp; notasi</h4><p>|Hasil| = |S_wajib| - |S_gagal| = [(6 - 1)! x 2! x 2!] - [(5 - 1)! x 2! x 2! x 2!].</p>
<h4>Rumus &amp; prosedur</h4><p>Susun ekspresi tiap tahap dalam kurung terpisah untuk menghindari kesalahan urutan operasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tahap S_wajib: 6 unit melingkar = 5! dengan orientasi internal B1 (2!) dan B2 (2!). Pada tahap S_gagal: tambah blok B3 = (Rani, Tomi) sehingga tersisa 5 unit melingkar = 4! dengan 3 orientasi internal (2^3). Latihan: Mengapa banyak unit S_gagal menjadi 5 bukan 4? Kunci: Dari 8 orang, 3 pasangan (6 orang) jadi 3 blok ditambah 2 individu bebas (Paman, Bibi) = 5 unit.</p>
<h4>Batas Cakupan</h4><p>Khusus skenario rapat keluarga 8 anggota.</p>
<h4>Keterkaitan</h4><p>Menerapkan ekstraksi Subbab A untuk dihitung pada Subbab C. Sumber: Brualdi (2010), §2.2.</p>
<h4>Kesalahan umum</h4><p>Lupa memasukkan Paman dan Bibi sehingga menghitung unit S_gagal hanya 3 blok.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi angka eksak untuk kedua bagian model dan memperoleh total susunan duduk aman rapat keluarga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan perhitungan 5! x 4 - 4! x 8 secara akurat dan memverifikasinya dengan faktorisasi.</p>
<h4>Poin bahasan</h4><p>5! x 4 = 120 x 4 = 480; 4! x 8 = 24 x 8 = 192; selisih = 480 - 192 = 288.</p>
<h4>Definisi &amp; notasi</h4><p>Uji faktorisasi: 4! x 4 x (5 - 2) = 24 x 4 x 3 = 288 susunan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua suku, kurangkan, lalu konfirmasi lewat pemfaktoran suku bersama (4! x 4).</p>
<h4>Contoh &amp; latihan</h4><p>Hasil rapat keluarga: |S_wajib| = 480; |S_gagal| = 192; Total sah = 480 - 192 = 288 susunan. Latihan: Jika ada syarat tambahan Paman dan Bibi juga wajib berhadapan, periksa apakah hal itu lebih mudah dicacah dengan mematok (Paman, Bibi). Kunci: Ya, gunakan metode patokan Bab 9 sehingga langsung membatasi posisi sisa 6 anggota.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada perhitungan eksak kasus utama 288 susunan.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan perhitungan Subbab B sebelum penulisan simpulan Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung 480 - 192 = 298 atau melupakan faktor 2 pada B3.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menafsirkan hasil 288 susunan terhadap total tanpa syarat 7! = 5.040 serta merangkum efektivitas syarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan proporsi susunan yang lolos terhadap total kemungkinan duduk bebas.</p>
<h4>Poin bahasan</h4><p>Rasio lolos = 288 / 5.040 = 2 / 35 (sekitar 5,7%).</p>
<h4>Definisi &amp; notasi</h4><p>Pemasangan tiga syarat sekaligus memangkas ruang kemungkinan lebih dari 94%.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio 288 / 5.040 dengan menyederhanakan pembilang dan penyebut memakai faktor 144 (288 = 2 x 144; 5.040 = 35 x 144).</p>
<h4>Contoh &amp; latihan</h4><p>Dari 5.040 susunan rapat keluarga tanpa aturan, hanya 288 susunan (2/35 atau sekitar 5,7%) yang memenuhi ketiga syarat keamanan dan kebersamaan sekaligus. Latihan: Berapa proporsi susunan dari |S_wajib| = 480 yang gagal akibat Rani-Tomi bersebelahan? Kunci: 192 / 480 = 2 / 5 = 40%.</p>
<h4>Batas Cakupan</h4><p>Interpretasi proporsional hasil akhir rapat keluarga.</p>
<h4>Keterkaitan</h4><p>Menutup analisis kasus sebelum rangkuman akhir buku di Subbab E. Sumber: Levin (2019), §1.3.</p>
<h4>Kesalahan umum</h4><p>Melaporkan angka 288 tanpa mengaitkannya kembali pada syarat dan total awal.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun peta penguasaan menyeluruh Buku 04 dan kesiapan melangkah ke Buku 05 (Kombinasi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkum lima pilar Buku 04: siklis (n-1)!, blok (u-1)!Π(ki!), komplemen (n-3)(n-2)!, urutan tetap (n-1)!/k!, dan kalung (n-1)!/2.</p>
<h4>Poin bahasan</h4><p>Peta konsep 5 rumus utama; pembedaan jelas kapan urutan dihitung (permutasi) vs diabaikan (kombinasi).</p>
<h4>Definisi &amp; notasi</h4><p>Buku 04 menutup seluruh variasi permutasi bersyarat dan simetri sebelum beralih ke seleksi tak berurut pada Buku 05.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kelima rumus dalam satu lembar referensi beserta satu contoh angka masing-masing dan syarat sah penggunaannya.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir: rapat keluarga (288 susunan dari 5.040) menjadi bukti bahwa penggabungan blok, komplemen, dan patokan dapat memodelkan soal nyata secara eksak. Latihan: Tuliskan kapan seorang pembelajar harus berpindah dari rumus Buku 04 ke rumus Buku 05. Kunci: Ketika urutan tempat duduk/susunan tidak lagi diperhitungkan dan soal hanya menanyakan 'berapa kelompok/tim yang dapat dipilih'.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 04.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 04 dan menjadi pintu masuk resmi ke Buku 05 (Kombinasi dan Pemilihan dengan Pengulangan). Sumber: Brualdi (2010), §2.2-2.3.</p>
<h4>Kesalahan umum</h4><p>Mengakhiri catatan tanpa membedakan syarat refleksi kalung dari meja bundar rapat.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks kombinatorika dan matematika diskrit resmi yang digunakan secara konsisten pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (5th ed., Ch. 2: Permutations and Combinations, §2.2–§2.3). Pearson Education.</li>
<li>Levin, O. (2019). <em>Discrete Mathematics: An Open Introduction</em> (Ch. 1: Counting, §1.3 Combinations and Permutations). University of Northern Colorado. <a href="https://discrete.openmathbooks.org/dmoi2/">https://discrete.openmathbooks.org/dmoi2/</a></li>
<li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., Ch. 6: Counting, §6.3 Permutations and Combinations). McGraw-Hill Education.</li>
</ul>
</details>

<h1>Aplikasi Kongruensi: Kalender dan Ciri Habis-Bagi</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Buku 34 membahas penerapan langsung aritmetika kongruensi dalam kehidupan sehari-hari dan komputasi praktis: hari dalam seminggu (mod 7), selisih tanggal lintas bulan dan tahun, aturan kabisat Gregorian (siklus 400 tahun), Kongruensi Zeller (1882), algoritma Doomsday John Conway (1973), pengantar siklus lunar, ciri habis-bagi basis 10 beserta pembuktiannya, digit cek standar industri (ISBN-10, ISBN-13, Luhn), permainan sisa, tabel periode 10^k mod m, dan tata letak penomoran kursi. Penjadwalan turnamen round-robin dibahas di Buku 35, teknik olimpiade LTE/ordo di Buku 36–37, dan masalah terbuka bilangan prima di Buku 38–39.</p>

<details>
<summary><h2>Bab 1: Gagasan Kongruensi dalam Kehidupan Sehari-hari</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan notasi kongruensi a ≡ b (mod m) dengan sistem siklik harian seperti jam 12/24, rotasi shift kerja, dan penanggalan mingguan tanpa mengulang bukti dasar dari Rumpun 02.</p>

  <details>
  <summary><h3>A. Sistem siklik dan pemetaan residu terkecil</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 1.A: Tidak mengulang pembuktian sifat relasi ekuivalensi kongruensi dari Rumpun 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi sehari-hari yang berulang menurut periode m sebagai kelas residu dalam ℤ/mℤ.</p>
  <h4>Poin bahasan</h4><p>Jam analog (mod 12), jam digital (mod 24), sudut kompas (mod 360), dan hari sepekan (mod 7).</p>
  <h4>Definisi &amp; notasi</h4><p>a ≡ b (mod m) berarti m | (a - b), dengan residu kanonik r ∈ {0, 1, ..., m - 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan a ≡ b (mod m) berarti m | (a - b), dengan residu kanonik r ∈ {0, 1, ..., m - 1}. secara bertahap lalu periksa residu kanonik sesuai konteks sistem siklik dan pemetaan residu terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan kelas residu 45 jam setelah pukul 09.00 pada sistem jam 24 jam. → (9 + 45) mod 24 = 6:00 (hari ke-2 berikutnya). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian sifat relasi ekuivalensi kongruensi dari Rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Membuka Rumpun 08 dengan aplikasi langsung yang dipakai di Bab 2 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menulis hasil 24:00 alih-alih 00:00 pada sistem residu kanonik {0, ..., 23}.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan modulus alami untuk masalah penjadwalan harian</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 1.B: Penjadwalan turnamen round-robin multi-peserta diserahkan penuh ke Buku 35.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan modulus m yang tepat dari deskripsi siklus suatu kegiatan tanpa mencampurkan beberapa periode sekaligus.</p>
  <h4>Poin bahasan</h4><p>Pengenalan periode tunggal vs gabungan dua periode melalui kpk(m₁, m₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua jadwal berperiode m₁ dan m₂ bertemu serentak kembali setiap kpk(m₁, m₂) satuan waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Dua jadwal berperiode m₁ dan m₂ bertemu serentak kembali setiap kpk(m₁, m₂) satuan waktu. secara bertahap lalu periksa residu kanonik sesuai konteks pemilihan modulus alami untuk masalah penjadwalan harian.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung selang pertemuan dua kegiatan berulang setiap 6 hari dan 10 hari. → kpk(6, 10) = 30 hari; bila bertemu pada tanggal 1 Maret, pertemuan berikutnya jatuh pada 31 Maret. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan turnamen round-robin multi-peserta diserahkan penuh ke Buku 35.</p>
  <h4>Keterkaitan</h4><p>Dasar untuk soal cerita jadwal berulang di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan m₁ · m₂ = 60 alih-alih mengambil kpk(6, 10) = 30.</p>
  </details>

  <details>
  <summary><h3>C. Konvensi penomoran berbasis 0 versus berbasis 1</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 1.C: Hanya membahas translasi indeks linear, bukan kalender bulan-matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan galat geser-satu (off-by-one) saat menerjemahkan label manusia (tanggal 1–31, bulan 1–12) ke aritmetika modulo.</p>
  <h4>Poin bahasan</h4><p>Pergeseran x ↦ ((x - 1 + k) mod m) + 1 untuk sistem penomoran berbasis 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem 1-based {1, ..., m}, penambah k tidak pernah mengembalikan nilai 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pada sistem 1-based {1, ..., m}, penambah k tidak pernah mengembalikan nilai 0. secara bertahap lalu periksa residu kanonik sesuai konteks konvensi penomoran berbasis 0 versus berbasis 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung bulan ke-15 setelah bulan ke-10 (Oktober) menggunakan rumus berbasis 1. → ((10 - 1 + 15) mod 12) + 1 = 1 (Januari). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas translasi indeks linear, bukan kalender bulan-matahari.</p>
  <h4>Keterkaitan</h4><p>Digunakan terus menerus pada penomoran kursi di Bab 16 dan perhitungan bulan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung (10 + 15) mod 12 = 1 lalu lupa memeriksa kasus tepat kelipatan 12 (yang seharusnya 12, bukan 0).</p>
  </details>

  <details>
  <summary><h3>D. Kelebihan perhitungan modulo bertahap terhadap perhitungan penuh</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 1.D: Tidak menguraikan eksponensiasi biner cepat untuk kriptografi (ranah Rumpun 02).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa mereduksi setiap langkah ke residu kecil menjaga angka tetap aman dari kesalahan hitung tangan maupun luapan bilangan (overflow).</p>
  <h4>Poin bahasan</h4><p>Sifat kompatibilitas penjumlahan dan perkalian: (a + b) mod m = ((a mod m) + (b mod m)) mod m.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan beban hitung untuk ekspresi ratusan hari atau puluhan digit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pengurangan beban hitung untuk ekspresi ratusan hari atau puluhan digit. secara bertahap lalu periksa residu kanonik sesuai konteks kelebihan perhitungan modulo bertahap terhadap perhitungan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung (1000 + 365 + 366) mod 7 dengan mereduksi setiap suku terlebih dahulu. → 1000≡6, 365≡1, 366≡2 (mod 7) → (6+1+2) mod 7 = 2. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan eksponensiasi biner cepat untuk kriptografi (ranah Rumpun 02).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik taksiran sisa cepat di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan bilangan ribuan dulu lalu baru membagi 7 sehingga rawan salah pembagian panjang.</p>
  </details>

  <details>
  <summary><h3>E. Peta cakupan Buku 34 terhadap buku tetangga Rumpun 08</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 1.E: Tidak memasukkan teorema olimpiade LTE maupun hipotesis bilangan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara jelas ranah Buku 34 (kalender, ciri habis-bagi, digit cek) dari Buku 35–39.</p>
  <h4>Poin bahasan</h4><p>Buku 34: aplikasi kongruensi linear; Buku 35: round-robin; Buku 36–37: teknik olimpiade; Buku 38–39: masalah terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh topik disusun dari siklus 7-hari menuju algoritma kalender umum, ciri habis-bagi, dan validasi kode standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Seluruh topik disusun dari siklus 7-hari menuju algoritma kalender umum, ciri habis-bagi, dan validasi kode standar. secara bertahap lalu periksa residu kanonik sesuai konteks peta cakupan buku 34 terhadap buku tetangga rumpun 08.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan buku mana yang tepat untuk persoalan: "cek apakah ISBN-10 valid" dibanding "susun jadwal 8 tim". → Validasi ISBN-10 → Buku 34 (Bab 9); jadwal 8 tim round-robin → Buku 35. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan teorema olimpiade LTE maupun hipotesis bilangan prima.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin batas cakupan antar-berkas dalam Rumpun 08.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan bab penjadwalan turnamen penuh ke dalam Buku 34.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Hari dalam Seminggu sebagai Aritmetika Modulo 7</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan tujuh hari sepekan sebagai grup siklik ℤ/7ℤ, menyamakan dua konvensi indeks hari populer (Zeller vs ISO 8601), dan melatih lompatan hari maju maupun mundur.</p>

  <details>
  <summary><h3>A. Pengkodean 7 hari pada konvensi ISO 8601 dan konvensi Zeller</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 2.A: Tidak membahas nama hari pada kalender keagamaan lokal selain korespondensi siklik 7 hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pemetaan indeks 0–6 pada Zeller (0=Sabtu) dan Conway (0=Minggu) terhadap ISO 8601 (1=Senin..7=Minggu).</p>
  <h4>Poin bahasan</h4><p>Konversi antar-konvensi selalu berupa pergeseran konstanta modulo 7.</p>
  <h4>Definisi &amp; notasi</h4><p>d_ISO = ((h_Zeller + 5) mod 7) + 1; d_Conway = (h_Zeller + 6) mod 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan d_ISO = ((h_Zeller + 5) mod 7) + 1; d_Conway = (h_Zeller + 6) mod 7. secara bertahap lalu periksa residu kanonik sesuai konteks pengkodean 7 hari pada konvensi iso 8601 dan konvensi zeller.</p>
  <h4>Contoh &amp; latihan</h4><p>Konversikan hari Selasa (d_ISO = 2) ke indeks Zeller dan Conway. → Selasa: h_Zeller = 3 (0=Sabtu,1=Minggu,2=Senin,3=Selasa), d_Conway = 2 (0=Minggu,1=Senin,2=Selasa). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas nama hari pada kalender keagamaan lokal selain korespondensi siklik 7 hari.</p>
  <h4>Keterkaitan</h4><p>Menjadi kamus indeks wajib untuk Bab 5 (Zeller) dan Bab 6 (Conway).</p>
  <h4>Kesalahan umum</h4><p>Mencampur indeks 0 = Minggu dengan 0 = Sabtu di tengah perhitungan.</p>
  </details>

  <details>
  <summary><h3>B. Pergeseran maju k hari dalam modulo 7</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 2.B: Hanya meninjau perpindahan hari relatif, belum memperhitungkan pergantian bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hari dalam seminggu k hari setelah tanggal acuan menggunakan penjumlahan modulo 7.</p>
  <h4>Poin bahasan</h4><p>Jika hari ini berindeks h, maka k hari lagi berindeks (h + k) mod 7.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k besar, pecah k = 7q + r dan cukup geser sejauh r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Untuk k besar, pecah k = 7q + r dan cukup geser sejauh r. secara bertahap lalu periksa residu kanonik sesuai konteks pergeseran maju k hari dalam modulo 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hari ini Selasa (22 Desember 2026), hari apa 100 hari dan 1000 hari dari sekarang? → 100 mod 7 = 2 → Selasa + 2 = Kamis; 1000 mod 7 = 6 → Senin. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau perpindahan hari relatif, belum memperhitungkan pergantian bulan.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam perhitungan selisih tanggal di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membagi 100 dengan 7 lalu mengambil hasil bagi 14 sebagai pergeseran alih-alih sisa 2.</p>
  </details>

  <details>
  <summary><h3>C. Pergeseran mundur k hari dan penanganan residu negatif</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 2.C: Di Python operator % sudah selalu mengembalikan nilai non-negatif untuk pembagi positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan residu mundur (h - k) mod 7 selalu dipetakan ke rentang non-negatif {0, ..., 6}.</p>
  <h4>Poin bahasan</h4><p>Dalam aritmetika tangan atau bahasa pemrograman C/Java, (-r) mod 7 harus digeser dengan +7 bila negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Formula aman: ((h - (k mod 7)) + 7) mod 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Formula aman: ((h - (k mod 7)) + 7) mod 7. secara bertahap lalu periksa residu kanonik sesuai konteks pergeseran mundur k hari dan penanganan residu negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hari ini Selasa, hari apa 50 hari yang lalu dan 365 hari yang lalu? → 50 mod 7 = 1 → Senin; 365 mod 7 = 1 → Senin. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Di Python operator % sudah selalu mengembalikan nilai non-negatif untuk pembagi positif.</p>
  <h4>Keterkaitan</h4><p>Mencegah bug tanda negatif pada implementasi Zeller di Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sisa -1 sebagai hari tak terdefinisi alih-alih menambah 7 menjadi 6.</p>
  </details>

  <details>
  <summary><h3>D. Hari berulang setiap kelipatan k hari dan subgrup ℤ/7ℤ</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 2.D: Teori orde grup umum dipelajari lebih mendalam di bidang Aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa karena 7 bilangan prima, setiap langkah k dengan 7 ∤ k mengunjungi ketujuh hari tepat sekali sebelum kembali.</p>
  <h4>Poin bahasan</h4><p>Orde elemen k ∈ ℤ/7ℤ adalah 7 untuk semua k ≢ 0 (mod 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Akibat praktis: jadwal rapat tiap 10 hari (10 ≡ 3 mod 7) bergeser 3 hari per siklus dan kembali ke hari awal setelah 7 siklus (70 hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Akibat praktis: jadwal rapat tiap 10 hari (10 ≡ 3 mod 7) bergeser 3 hari per siklus dan kembali ke hari awal setelah 7 siklus (70 hari). secara bertahap lalu periksa residu kanonik sesuai konteks hari berulang setiap kelipatan k hari dan subgrup ℤ/7ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftarkan hari rapat pertama sampai keempat bila dimulai hari Senin dengan jeda 10 hari. → Senin → Kamis → Minggu → Rabu (indeks ISO: 1, 4, 7, 3). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Teori orde grup umum dipelajari lebih mendalam di bidang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi matematis bagi tabel siklus di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira jadwal tiap 14 hari akan berganti-ganti hari dalam seminggu.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung kemunculan hari tertentu dalam satu rentang panjang</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 2.E: Tidak membahas hari libur nasional yang bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan berapa kali suatu hari (misal Jumat) muncul pada bulan berpanjang 28, 29, 30, atau 31 hari.</p>
  <h4>Poin bahasan</h4><p>28 = 4·7 memberi 4 kemunculan tiap hari; 31 = 4·7 + 3 memberi 5 kemunculan tepat bagi tiga hari pertama bulan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Bulan 31 hari yang dimulai hari Rabu pasti memiliki 5 Rabu, 5 Kamis, dan 5 Jumat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Bulan 31 hari yang dimulai hari Rabu pasti memiliki 5 Rabu, 5 Kamis, dan 5 Jumat. secara bertahap lalu periksa residu kanonik sesuai konteks menghitung kemunculan hari tertentu dalam satu rentang panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan hari apa saja yang muncul 5 kali pada Desember 2026 (31 hari, mulai Selasa). → 1 Des 2026 = Selasa → 5 kali: Selasa, Rabu, dan Kamis. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hari libur nasional yang bergerak.</p>
  <h4>Keterkaitan</h4><p>Berguna langsung pada soal kajian kasus tahunan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap bulan 30 hari hanya memiliki tepat satu hari yang muncul 5 kali (padahal dua hari pertama muncul 5 kali).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menghitung Selisih Hari Lintas Bulan dan Tahun</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan tabel residu panjang bulan modulo 7, metode penjumlahan kumulatif dari awal tahun, serta analisis pergeseran hari akibat tahun biasa (365 ≡ 1) dan kabisat (366 ≡ 2).</p>

  <details>
  <summary><h3>A. Panjang bulan dalam modulo 7</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 3.A: Konvensi panjang bulan Gregorian tetap (Jan=31, Feb=28/29, ..., Des=31).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan panjang setiap bulan (28, 29, 30, 31) menjadi residu kecil {0, 1, 2, 3} mod 7.</p>
  <h4>Poin bahasan</h4><p>31 ≡ 3, 30 ≡ 2, 29 ≡ 1, 28 ≡ 0 (mod 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran tanggal-1 antarbulan hanya membutuhkan penjumlahan angka 0, 1, 2, atau 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pergeseran tanggal-1 antarbulan hanya membutuhkan penjumlahan angka 0, 1, 2, atau 3. secara bertahap lalu periksa residu kanonik sesuai konteks panjang bulan dalam modulo 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung pergeseran dari 1 Maret ke 1 Juni dalam satu tahun yang sama. → Maret(+3) + April(+2) + Mei(+3) = 8 ≡ 1 (mod 7); jika 1 Maret Minggu (2026), 1 Juni = Senin. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Konvensi panjang bulan Gregorian tetap (Jan=31, Feb=28/29, ..., Des=31).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan dasar fungsi akumulasi bulan pada Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai 30 hari untuk bulan Agustus sehingga pergeseran September meleset satu hari.</p>
  </details>

  <details>
  <summary><h3>B. Pergeseran kumulatif nomor hari dalam setahun (day-of-year)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 3.B: Perhitungan hanya dalam satu tahun Masehi tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel offset kumulatif mod 7 dari 1 Januari untuk ke-12 bulan pada tahun biasa dan tahun kabisat.</p>
  <h4>Poin bahasan</h4><p>Tahun biasa: [0, 3, 3, 6, 1, 4, 6, 2, 5, 0, 3, 5]; tahun kabisat menambah +1 mulai Maret.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks hari tanggal (m, d) = (h_1Jan + offset[m] + (d - 1)) mod 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Indeks hari tanggal (m, d) = (h_1Jan + offset[m] + (d - 1)) mod 7. secara bertahap lalu periksa residu kanonik sesuai konteks pergeseran kumulatif nomor hari dalam setahun (day-of-year).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung hari tanggal 17 Agustus 2026 dari fakta 1 Januari 2026 adalah Kamis. → 1 Jan 2026 = Kamis; offset Ags = 2; (Kamis + 2 + 16) mod 7 = Senin. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hanya dalam satu tahun Masehi tetap.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pengecekan cepat terhadap rumus Zeller di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 untuk bulan Maret–Desember pada tahun kabisat seperti 2024 atau 2028.</p>
  </details>

  <details>
  <summary><h3>C. Selisih hari antara dua tanggal pada tahun berbeda</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 3.C: Diasumsikan keduanya berada dalam kalender Gregorian proleptik atau pasca-1582.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan kontribusi tahun penuh (365 ≡ 1 mod 7), bonus tahun kabisat (+1 per 29 Feb yang dilalui), dan offset dalam tahun.</p>
  <h4>Poin bahasan</h4><p>Setiap tahun biasa menggeser tanggal yang sama maju 1 hari; tahun kabisat menggeser 2 hari bila 29 Februari berada di antara kedua tanggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Δh ≡ (y₂ - y₁) + #kabisat_terlewati + Δoffset (mod 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Δh ≡ (y₂ - y₁) + #kabisat_terlewati + Δoffset (mod 7). secara bertahap lalu periksa residu kanonik sesuai konteks selisih hari antara dua tanggal pada tahun berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan selisih mod 7 antara 22 Desember 2024 dan 22 Desember 2026. → 2025 (+1) + 2026 (+1) = +2 hari; 22 Des 2024 = Minggu → 22 Des 2026 = Selasa. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan keduanya berada dalam kalender Gregorian proleptik atau pasca-1582.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung suku K + ⌊K/4⌋ pada Kongruensi Zeller.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 2024 sebagai penambah +2 untuk tanggal 22 Desember 2024 menuju 2025 (29 Feb 2024 sudah lewat!).</p>
  </details>

  <details>
  <summary><h3>D. Selisih tanggal menggunakan Nomor Hari Julian (Julian Day Number)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 3.D: Rumus penuh astronomi Fliegel–Van Flandern hanya dirujuk ke Dershowitz &amp; Reingold (2018).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan konsep pemetaan satu-satu tanggal kalender ke bilangan bulat tunggal JDN untuk menghitung selisih eksak.</p>
  <h4>Poin bahasan</h4><p>Untuk menghitung selisih hari total (bukan hanya mod 7), JDN(t₂) - JDN(t₁) menghilangkan kerumitan beda panjang bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hari dalam seminggu selalu ditentukan oleh JDN mod 7 (0 = Senin pada konvensi astronomi standar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Hari dalam seminggu selalu ditentukan oleh JDN mod 7 (0 = Senin pada konvensi astronomi standar). secara bertahap lalu periksa residu kanonik sesuai konteks selisih tanggal menggunakan nomor hari julian (julian day number).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan selisih eksak hari antara 1 Januari 2026 dan 1 Maret 2026 (bukan kabisat). → Selisih eksak = 59 hari (31 + 28 = 59 ≡ 3 mod 7). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Rumus penuh astronomi Fliegel–Van Flandern hanya dirujuk ke Dershowitz &amp; Reingold (2018).</p>
  <h4>Keterkaitan</h4><p>Standar baku yang dipakai pustaka datetime di perangkat lunak modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira JDN sama dengan kalender Julian kuno sebelum reformasi 1582.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung tanggal yang berselisih k hari dari tanggal tertentu</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 3.E: Hanya meninjau kalender Gregorian standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah kebalikan: mencari tanggal eksak (y, m, d) dari tanggal awal dan jarak k hari.</p>
  <h4>Poin bahasan</h4><p>Gunakan pengurangan sisa panjang bulan secara berurutan hingga sisa ≤ panjang bulan saat ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila melompati tahun penuh, kurangkan 366 (bila melewati 29 Feb kabisat) atau 365.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Bila melompati tahun penuh, kurangkan 366 (bila melewati 29 Feb kabisat) atau 365. secara bertahap lalu periksa residu kanonik sesuai konteks menghitung tanggal yang berselisih k hari dari tanggal tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan tanggal 100 hari setelah 1 Januari 2026 dan 100 hari setelah 1 Januari 2024. → 2026: 2026-04-11; 2024 (kabisat): 2024-04-10. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau kalender Gregorian standar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi arah perhitungan selisih di subbab 3.A–3.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan 29 Februari pada tahun 2024 sehingga meleset menjadi 11 April alih-alih 10 April.</p>
  </details>

  <details>
  <summary><h3>F. Periode pengulangan kalender tahunan (siklus 6, 11, dan 28 tahun)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 3.F: Pada pergantian abad non-kabisat (2100), siklus 28 tahun terputus sementara menjadi 40 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa kalender tahun biasa dapat terpakai ulang setelah 6 atau 11 tahun, dan siklus 28 tahun berlaku di dalam satu abad.</p>
  <h4>Poin bahasan</h4><p>Selama tidak melewati tahun abad non-kabisat (seperti 2100), hari awal tahun berulang setiap 28 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahun kabisat tertentu hanya terulang setiap 28 tahun di dalam abad yang sama (contoh: 2024 dan 2052).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Tahun kabisat tertentu hanya terulang setiap 28 tahun di dalam abad yang sama (contoh: 2024 dan 2052). secara bertahap lalu periksa residu kanonik sesuai konteks periode pengulangan kalender tahunan (siklus 6, 11, dan 28 tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan tahun berikutnya yang kalendernya identik dengan 2026 (bukan kabisat). → 2026→2037 (+11 tahun): 1 Jan 2026=Kamis, 1 Jan 2037=Kamis, keduanya bukan kabisat. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Pada pergantian abad non-kabisat (2100), siklus 28 tahun terputus sementara menjadi 40 tahun.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pengamatan populer tentang kalender vintage yang bisa dipakai kembali.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua tahun berulang tepat setiap 7 tahun sekali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Aturan Tahun Kabisat Gregorian sebagai Kongruensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan aturan tahun kabisat kalender Gregorian (reformasi Paus Gregorius XIII, 1582) ke dalam kondisi kongruensi modulo 4, 100, dan 400 serta menjelaskan siklus 400 tahunan tepat 146.097 hari.</p>

  <details>
  <summary><h3>A. Alasan astronomi koreksi 3 hari tiap 400 tahun</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 4.A: Koreksi detik kabisat (leap second) pada waktu UTC berada di luar cakupan kalender tanggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan selisih panjang tahun tropis (~365,2422 hari) terhadap tahun Julian rata-rata (365,25 hari).</p>
  <h4>Poin bahasan</h4><p>Kelebihan ~0,0078 hari/tahun terakumulasi menjadi ~3,12 hari setiap 400 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalender Gregorian membuang 3 hari kabisat pada tahun kelipatan 100 yang tidak habis dibagi 400.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Kalender Gregorian membuang 3 hari kabisat pada tahun kelipatan 100 yang tidak habis dibagi 400. secara bertahap lalu periksa residu kanonik sesuai konteks alasan astronomi koreksi 3 hari tiap 400 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung rata-rata panjang tahun Gregorian dari 97 tahun kabisat dalam 400 tahun. → 365 + 97/400 = 365,2425 hari (selisih hanya ~0,0003 hari/tahun atau 1 hari per ~3.300 tahun). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Koreksi detik kabisat (leap second) pada waktu UTC berada di luar cakupan kalender tanggal.</p>
  <h4>Keterkaitan</h4><p>Dasar fisik bagi syarat kongruensi pada subbab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap tahun kelipatan 4 tanpa kecuali adalah tahun kabisat.</p>
  </details>

  <details>
  <summary><h3>B. Syarat kabisat dalam notasi kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 4.B: Hanya berlaku pada kalender Gregorian (bukan kalender Hijriah maupun Imlek).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan predikat boolean is_leap(y) secara eksak dengan operator keterbagian dan kongruensi.</p>
  <h4>Poin bahasan</h4><p>y kabisat ⇔ (y ≡ 0 mod 4 dan y ≢ 0 mod 100) atau (y ≡ 0 mod 400).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk prinsip inklusi–eksklusi untuk jumlah kabisat pada [1, Y]: ⌊Y/4⌋ - ⌊Y/100⌋ + ⌊Y/400⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Bentuk prinsip inklusi–eksklusi untuk jumlah kabisat pada [1, Y]: ⌊Y/4⌋ - ⌊Y/100⌋ + ⌊Y/400⌋. secara bertahap lalu periksa residu kanonik sesuai konteks syarat kabisat dalam notasi kongruensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji status kabisat tahun 1700, 1800, 1900, 2000, 2024, dan 2100. → Kabisat: 2000, 2024; bukan kabisat: 1700, 1800, 1900, 2100. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada kalender Gregorian (bukan kalender Hijriah maupun Imlek).</p>
  <h4>Keterkaitan</h4><p>Muncul langsung dalam rumus Zeller (Bab 5) dan Conway (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tahun 1900 atau 2100 sebagai tahun kabisat karena habis dibagi 4.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian bahwa siklus 400 tahun Gregorian habis dibagi 7</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 4.C: Siklus ini merupakan keistimewaan kalender Gregorian, bukan kalender Julian (siklus 28 tahun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total hari dalam 400 tahun Gregorian berturut-turut dan menunjukkan kongruensinya terhadap 0 (mod 7).</p>
  <h4>Poin bahasan</h4><p>Terdapat 303 tahun biasa dan 97 tahun kabisat dalam setiap blok 400 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Total hari = 400·365 + 97 = 146.097 = 7 × 20.871 ≡ 0 (mod 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Total hari = 400·365 + 97 = 146.097 = 7 × 20.871 ≡ 0 (mod 7). secara bertahap lalu periksa residu kanonik sesuai konteks pembuktian bahwa siklus 400 tahun gregorian habis dibagi 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi secara aritmetika bahwa 146.097 mod 7 = 0 dan hitung jumlah minggunya. → 146097 = 7 × 20871 + 0; jadi kalender Gregorian berulang identik setiap 400 tahun. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Siklus ini merupakan keistimewaan kalender Gregorian, bukan kalender Julian (siklus 28 tahun).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa tanggal 13 jatuh pada hari Jumat tidak berpeluang persis 1/7.</p>
  <h4>Kesalahan umum</h4><p>Mengira siklus penuh kalender Gregorian adalah 100 tahun.</p>
  </details>

  <details>
  <summary><h3>D. Distribusi tidak merata hari pada tanggal 13 (contoh efek mod 7)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 4.D: Tidak mengulas aspek budaya atau takhayul Jumat tanggal 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan akibat tak langsung dari 146.097 ≡ 0 (mod 7) bahwa hari paling sering bagi tanggal 13 sepanjang 400 tahun adalah hari Jumat.</p>
  <h4>Poin bahasan</h4><p>Dalam 400 tahun terdapat 4.800 bulan; karena 4.800 mod 7 = 5, ketujuh hari tidak mungkin terbagi rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi tepat: Jumat 688 kali, Minggu &amp; Rabu 687 kali, Senin &amp; Selasa 685 kali, Kamis &amp; Sabtu 684 kali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Distribusi tepat: Jumat 688 kali, Minggu &amp; Rabu 687 kali, Senin &amp; Selasa 685 kali, Kamis &amp; Sabtu 684 kali. secara bertahap lalu periksa residu kanonik sesuai konteks distribusi tidak merata hari pada tanggal 13 (contoh efek mod 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan secara sederhana mengapa 4.800 bulan tidak dapat dibagi rata oleh 7 hari. → 4800 = 7 × 685 + 5, sehingga mustahil setiap hari memiliki frekuensi sama. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas aspek budaya atau takhayul Jumat tanggal 13.</p>
  <h4>Keterkaitan</h4><p>Aplikasi menarik teorema keterbagian pada statistik kalender.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang tanggal 13 jatuh pada hari Jumat persis 1/7.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung banyak tahun kabisat dalam rentang [y₁, y₂]</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 4.E: Hanya meninjau tahun Masehi positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai fungsi kumulatif L(Y) = ⌊Y/4⌋ - ⌊Y/100⌋ + ⌊Y/400⌋ untuk menghitung banyak kabisat pada rentang mana pun tanpa enumerasi.</p>
  <h4>Poin bahasan</h4><p>Jumlah kabisat pada [y₁, y₂] adalah L(y₂) - L(y₁ - 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan fungsi lantai (floor) digunakan untuk semua pembagian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pastikan fungsi lantai (floor) digunakan untuk semua pembagian. secara bertahap lalu periksa residu kanonik sesuai konteks menghitung banyak tahun kabisat dalam rentang [y₁, y₂].</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung banyaknya tahun kabisat antara tahun 1901 hingga 2000 (inklusif). → L(2000) = 500 - 20 + 5 = 485; L(1900) = 475 - 19 + 4 = 460; selisih = 25 tahun kabisat. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau tahun Masehi positif.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam rumus selisih tahun panjang di Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi L(y₁ - 1) dan justru mengurangi L(y₁) sehingga tahun batas awal terlewat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Kongruensi Zeller untuk Kalender Gregorian dan Julian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan setiap suku pada Kongruensi Zeller (1882), menjelaskan pergeseran Januari–Februari ke bulan 13–14 tahun sebelumnya, serta menyajikan varian ramah-komputer tanpa bilangan negatif.</p>

  <details>
  <summary><h3>A. Penurunan suku bulan ⌊13(m + 1)/5⌋ dengan menggeser awal tahun ke Maret</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 5.A: Tidak menurunkan rumus Paskah Gauss/Zeller di buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa menempatkan Maret sebagai bulan ke-3 dan Januari–Februari sebagai bulan ke-13 dan 14 mengisolasi hari kabisat 29 Februari di akhir tahun.</p>
  <h4>Poin bahasan</h4><p>Pola panjang bulan Mar..Jan adalah 31,30,31,30,31,31,30,31,30,31,31 yang residu mod 7-nya cocok dengan selisih ⌊13(m+1)/5⌋.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih f(m+1) - f(m) untuk m = 3..13 menghasilkan tepat pola [3,2,3,2,3,3,2,3,2,3,3] mod 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Selisih f(m+1) - f(m) untuk m = 3..13 menghasilkan tepat pola [3,2,3,2,3,3,2,3,2,3,3] mod 7. secara bertahap lalu periksa residu kanonik sesuai konteks penurunan suku bulan ⌊13(m + 1)/5⌋ dengan menggeser awal tahun ke maret.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung nilai ⌊13(m+1)/5⌋ mod 7 untuk bulan Maret (3), Agustus (8), dan Januari (13). → m=3: ⌊52/5⌋=10≡3; m=8: ⌊117/5⌋=23≡2; m=13: ⌊182/5⌋=36≡1 (mod 7). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Zeller (1882). Die Grundaufgaben der Kalenderrechnung auf neue und vereinfachte Weise gelöst. Württembergische Vierteljahrshefte für Landesgeschichte, 5, 313–314. Lihat pula Dershowitz &amp; Reingold (2018).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus Paskah Gauss/Zeller di buku ini.</p>
  <h4>Keterkaitan</h4><p>Fondasi deduktif penuh untuk rumus utama Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai m = 1 dan m = 2 untuk Januari dan Februari sehingga rumus meleset 1–2 hari.</p>
  </details>

  <details>
  <summary><h3>B. Rumus lengkap Kongruensi Zeller Gregorian</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 5.B: Hanya sah untuk kalender Gregorian (berlaku sejak 15 Oktober 1582 di negara Katolik Eropa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan bentuk klasik Zeller dengan parameter hari q, bulan m ∈ [3, 14], tahun abad K, dan abad berbasis nol J.</p>
  <h4>Poin bahasan</h4><p>h = (q + ⌊13(m+1)/5⌋ + K + ⌊K/4⌋ + ⌊J/4⌋ - 2J) mod 7 dengan 0=Sabtu, 1=Minggu, ..., 6=Jumat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk Januari/Februari, kurangkan 1 dari tahun sebelum menghitung K = Y mod 100 dan J = ⌊Y/100⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Untuk Januari/Februari, kurangkan 1 dari tahun sebelum menghitung K = Y mod 100 dan J = ⌊Y/100⌋. secara bertahap lalu periksa residu kanonik sesuai konteks rumus lengkap kongruensi zeller gregorian.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung hari Proklamasi RI (17 Agustus 1945) dan 1 Januari 2000 memakai Kongruensi Zeller. → 17 Ags 1945 (q=17, m=8, K=45, J=19): h=6 (Jumat); 1 Jan 2000 (q=1, m=13, K=99, J=19): h=0 (Sabtu). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Zeller (1882). Die Grundaufgaben der Kalenderrechnung auf neue und vereinfachte Weise gelöst. Württembergische Vierteljahrshefte für Landesgeschichte, 5, 313–314. Lihat pula Dershowitz &amp; Reingold (2018).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk kalender Gregorian (berlaku sejak 15 Oktober 1582 di negara Katolik Eropa).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 2, Bab 3, dan Bab 4 menjadi satu rumus tertutup O(1).</p>
  <h4>Kesalahan umum</h4><p>Pada 1 Januari 2000, memakai K = 0 dan J = 20 alih-alih K = 99 dan J = 19.</p>
  </details>

  <details>
  <summary><h3>C. Varian bebas negatif (+5J) dan bentuk 4-digit tahun komputer</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 5.C: Untuk tahun negatif (SM), konvensi astronomi tahun 0 = 1 SM harus diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti suku -2J dengan +5J (karena -2 ≡ 5 mod 7) serta menuliskan bentuk ringkas Y tanpa memisah J dan K.</p>
  <h4>Poin bahasan</h4><p>Bentuk ramah-program: h = (q + ⌊13(m+1)/5⌋ + Y + ⌊Y/4⌋ - ⌊Y/100⌋ + ⌊Y/400⌋) mod 7.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena ⌊Y/4⌋ ≥ ⌊Y/100⌋ untuk semua Y ≥ 0, jumlah di dalam kurung tidak pernah negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Karena ⌊Y/4⌋ ≥ ⌊Y/100⌋ untuk semua Y ≥ 0, jumlah di dalam kurung tidak pernah negatif. secara bertahap lalu periksa residu kanonik sesuai konteks varian bebas negatif (+5j) dan bentuk 4-digit tahun komputer.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi hari 22 Desember 2026 memakai kedua varian (+5J dan 4-digit Y). → 22 Des 2026: h=3 (Selasa). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Untuk tahun negatif (SM), konvensi astronomi tahun 0 = 1 SM harus diterapkan.</p>
  <h4>Keterkaitan</h4><p>Siap diimplementasikan langsung di C, Java, JavaScript, maupun Python.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan operator % pada bilangan negatif di C/Java tanpa mengganti -2J dengan +5J.</p>
  </details>

  <details>
  <summary><h3>D. Kongruensi Zeller untuk kalender Julian (sebelum reformasi 1582)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 5.D: Tanggal adopsi Gregorian berbeda di tiap negara (misal Inggris 1752, Rusia 1918).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan suku abad kalender Gregorian dengan suku tetap +5 - J (atau +5 + 6J) untuk tanggal historis pra-1582.</p>
  <h4>Poin bahasan</h4><p>Kalender Julian hanya memakai aturan kabisat tiap 4 tahun tanpa pengecualian abad.</p>
  <h4>Definisi &amp; notasi</h4><p>h_Julian = (q + ⌊13(m+1)/5⌋ + K + ⌊K/4⌋ + 5 + 6J) mod 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan h_Julian = (q + ⌊13(m+1)/5⌋ + K + ⌊K/4⌋ + 5 + 6J) mod 7. secara bertahap lalu periksa residu kanonik sesuai konteks kongruensi zeller untuk kalender julian (sebelum reformasi 1582).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung selisih konstanta abad Gregorian dan Julian pada abad ke-16 (J = 15, misal tahun 1582). → Gregorian: ⌊15/4⌋ - 30 = -27 ≡ 1 (mod 7); Julian: 5 - 15 = -10 ≡ 4 (mod 7). Selisih menunjukkan lonjakan 10 hari (4 Okt → 15 Okt 1582). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Zeller (1882). Die Grundaufgaben der Kalenderrechnung auf neue und vereinfachte Weise gelöst. Württembergische Vierteljahrshefte für Landesgeschichte, 5, 313–314. Lihat pula Dershowitz &amp; Reingold (2018).</p>
  <h4>Batas Cakupan</h4><p>Tanggal adopsi Gregorian berbeda di tiap negara (misal Inggris 1752, Rusia 1918).</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan anakronisme pada tanggal sejarah dunia.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus Gregorian pada tanggal 1000 Masehi tanpa memeriksa konteks kalender Julian.</p>
  </details>

  <details>
  <summary><h3>E. Implementasi Python dan verifikasi silang terhadap modul datetime</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 5.E: Menguji dengan pustaka standar melengkapi, bukan menggantikan, pembuktian Bab 5.A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang fungsi zeller_gregorian(y, m, d) dan mengujinya pada ribuan tanggal acak terhadap kalender standar Python.</p>
  <h4>Poin bahasan</h4><p>Pengujian regresi mencakup tanggal kabisat 29 Feb, awal abad 1900/2000/2100, serta Januari/Februari.</p>
  <h4>Definisi &amp; notasi</h4><p>assert zeller_to_iso(y, m, d) == datetime.date(y, m, d).isoweekday() untuk seluruh 1900 ≤ y ≤ 2100.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan assert zeller_to_iso(y, m, d) == datetime.date(y, m, d).isoweekday() untuk seluruh 1900 ≤ y ≤ 2100. secara bertahap lalu periksa residu kanonik sesuai konteks implementasi python dan verifikasi silang terhadap modul datetime.</p>
  <h4>Contoh &amp; latihan</h4><p>Tuliskan kasus uji tepi yang wajib dimasukkan dalam verifikasi otomatis. → Kasus tepi: 1900-02-28 (Rabu), 1900-03-01 (Kamis), 2000-02-29 (Selasa), 2026-12-22 (Selasa). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Menguji dengan pustaka standar melengkapi, bukan menggantikan, pembuktian Bab 5.A.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan Zeller dengan standar kualitas kode.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagian floating-point / alih-alih pembagian bulat // sehingga muncul galat pembulatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Algoritma Doomsday John Conway untuk Hitung Mental</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan metode Doomsday John Conway (1973) yang memanfaatkan tanggal jangkar mudah diingat (4/4, 6/6, 8/8, 10/10, 12/12) agar hari dalam seminggu dapat dihitung di luar kepala.</p>

  <details>
  <summary><h3>A. Konsep hari Doomsday dan daftar tanggal jangkar tiap bulan</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 6.A: Hanya berfokus pada kalender Gregorian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa dalam satu tahun Gregorian, sekumpulan tanggal khusus selalu jatuh pada hari yang sama (Doomsday tahun itu).</p>
  <h4>Poin bahasan</h4><p>Tanggal genap: 4/4, 6/6, 8/8, 10/10, 12/12; pasangan ganjil: 5/9, 9/5, 7/11, 11/7; serta 14/3 dan hari terakhir Februari.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk Januari: 3/1 pada tahun biasa, 4/1 pada tahun kabisat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Untuk Januari: 3/1 pada tahun biasa, 4/1 pada tahun kabisat. secara bertahap lalu periksa residu kanonik sesuai konteks konsep hari doomsday dan daftar tanggal jangkar tiap bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Doomsday 2026 adalah Sabtu, tentukan hari 4 Juli 2026 dan 31 Oktober 2026. → 4/7 berjarak -7 dari 11/7 → Sabtu; 31/10 berjarak +21 dari 10/10 → Sabtu. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Conway (1973). The Doomsday Algorithm (dipopulerkan ulang dalam Winning Ways, 1982). Academic Press.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada kalender Gregorian.</p>
  <h4>Keterkaitan</h4><p>Memberi alternatif mental cepat bagi Kongruensi Zeller Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanggal 3/1 untuk Januari pada tahun kabisat (seharusnya 4/1).</p>
  </details>

  <details>
  <summary><h3>B. Hari jangkar abad (anchor day) dalam siklus 400 tahun</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 6.B: Untuk kalender Julian, anchor day mengikuti aturan berbeda (mod 7 langsung).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung anchor day abad c = ⌊y/100⌋ dengan rumus (5·(c mod 4) + 2) mod 7 (0=Minggu).</p>
  <h4>Poin bahasan</h4><p>Empat abad acuan: 1800–1899 Jumat (5), 1900–1999 Rabu (3), 2000–2099 Selasa (2), 2100–2199 Minggu (0).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola turun 2 hari per abad (kecuali kelipatan 400 yang turun 1 hari menjadi Selasa lagi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pola turun 2 hari per abad (kecuali kelipatan 400 yang turun 1 hari menjadi Selasa lagi). secara bertahap lalu periksa residu kanonik sesuai konteks hari jangkar abad (anchor day) dalam siklus 400 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung anchor day untuk tahun 2026 (c=20) dan 1945 (c=19). → 2026: (5·0+2) mod 7 = 2 (Selasa); 1945: (5·3+2) mod 7 = 3 (Rabu). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Conway (1973). The Doomsday Algorithm (dipopulerkan ulang dalam Winning Ways, 1982). Academic Press.</p>
  <h4>Batas Cakupan</h4><p>Untuk kalender Julian, anchor day mengikuti aturan berbeda (mod 7 langsung).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan siklus 400 tahun Bab 4.C dengan hafalan praktis.</p>
  <h4>Kesalahan umum</h4><p>Mengira anchor day abad ke-20 (1900–1999) sama dengan 1900 (padahal tahun 1900 memiliki Doomsday Rabu).</p>
  </details>

  <details>
  <summary><h3>C. Menentukan Doomsday tahun dari dua digit terakhir yy</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 6.C: Hanya membutuhkan pembagian mental dengan 12 dan 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus Conway: anchor + ⌊yy/12⌋ + (yy mod 12) + ⌊(yy mod 12)/4⌋ mod 7.</p>
  <h4>Poin bahasan</h4><p>Alasan 12: 12 tahun biasa + 3 kabisat = 15 ≡ 1 (mod 7), sehingga setiap kelipatan 12 tahun menggeser Doomsday tepat +1 hari!</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh cepat 12 tahun: 2000 (Selasa) → 2012 (Rabu) → 2024 (Kamis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Contoh cepat 12 tahun: 2000 (Selasa) → 2012 (Rabu) → 2024 (Kamis). secara bertahap lalu periksa residu kanonik sesuai konteks menentukan doomsday tahun dari dua digit terakhir yy.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung Doomsday untuk tahun 2026 dan 1998. → 2026: 2 + 2 + 2 + 0 = 6 (Sabtu); 1998: 3 + 8 + 2 + 0 = 13 ≡ 6 (Sabtu). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Conway (1973). The Doomsday Algorithm (dipopulerkan ulang dalam Winning Ways, 1982). Academic Press.</p>
  <h4>Batas Cakupan</h4><p>Hanya membutuhkan pembagian mental dengan 12 dan 4.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar mengapa angka 12 bekerja ajaib dalam aritmetika mod 7.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tambahan ⌊(yy mod 12)/4⌋ untuk tahun kabisat sisa.</p>
  </details>

  <details>
  <summary><h3>D. Metode alternatif "ganjil + 11" untuk kalkulasi di luar kepala</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 6.D: Hanya direkomendasikan bila pembagian 12 terasa lambat secara mental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan trik Fong &amp; Walters (2010): jika yy ganjil tambah 11, bagi 2, jika ganjil tambah 11 lagi, lalu ambil (7 - r) mod 7.</p>
  <h4>Poin bahasan</h4><p>Menggantikan pembagian dengan 12 menjadi operasi paritas dan bagi-2 sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahkan hasil ke anchor day abad mod 7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Tambahkan hasil ke anchor day abad mod 7. secara bertahap lalu periksa residu kanonik sesuai konteks metode alternatif "ganjil + 11" untuk kalkulasi di luar kepala.</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan metode "ganjil + 11" pada yy = 26 (tahun 2026, anchor = Selasa/2). → 26 (genap) → bagi 2 = 13 (ganjil) → +11 = 24 → 24 mod 7 = 3 → (7 - 3) = 4 → 2 + 4 = 6 (Sabtu). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Hanya direkomendasikan bila pembagian 12 terasa lambat secara mental.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab 6.C dengan varian tercepat bagi peminat hitung mental.</p>
  <h4>Kesalahan umum</h4><p>Lupa langkah akhir mengurangkan residu dari 7 sebelum menjumlahkannya ke anchor abad.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan praktis Zeller vs Conway</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 6.E: Tidak meninjau algoritma Tomohiko Sakamoto secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kapan sebaiknya memakai Kongruensi Zeller (implementasi kode) dibanding Doomsday Conway (hitung cepat tanpa kertas).</p>
  <h4>Poin bahasan</h4><p>Zeller: satu ekspresi tertutup O(1), ramah komputer. Conway: dekomposisi modular, beban memori kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Keduanya secara matematis isomorfik dalam ℤ/7ℤ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Keduanya secara matematis isomorfik dalam ℤ/7ℤ. secara bertahap lalu periksa residu kanonik sesuai konteks perbandingan praktis zeller vs conway.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji silang hari 22 Desember 2026 memakai kedua algoritma. → Conway 2026 (DD=Sabtu): 12/12=Sabtu, +10 hari = Selasa; Zeller: Selasa. Identik. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak meninjau algoritma Tomohiko Sakamoto secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian kalender Masehi sebelum beralih ke kalender lunar Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua algoritma dapat memberi hasil berbeda pada tahun kabisat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Siklus Bulan, Kalender Lunar, dan Penjadwalan Multi-Periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas aritmetika modulo pada siklus fase bulan sinodik (~29,53 hari), sistem tahun lunar 354/355 hari, dan sinkronisasi dengan minggu 7 hari.</p>

  <details>
  <summary><h3>A. Panjang bulan sinodik dan pola bergantian 29–30 hari</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 7.A: Penentuan awal bulan resmi berbasis rukyatul hilal/hisab astronomi otoritas agama berada di luar perhitungan aritmetika murni ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kalender lunar murni memakai panjang bulan bergantian 30 dan 29 hari (rata-rata 29,5 hari) dengan koreksi hari kabisat.</p>
  <h4>Poin bahasan</h4><p>Satu tahun lunar rata-rata = 12 × 29,5 = 354 hari (atau 355 hari pada tahun kabisat lunar).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran hari dalam seminggu per tahun lunar: 354 ≡ 4 (mod 7) dan 355 ≡ 5 (mod 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pergeseran hari dalam seminggu per tahun lunar: 354 ≡ 4 (mod 7) dan 355 ≡ 5 (mod 7). secara bertahap lalu periksa residu kanonik sesuai konteks panjang bulan sinodik dan pola bergantian 29–30 hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 1 Muharram tahun ini jatuh pada hari Jumat, perkirakan hari 1 Muharram tahun berikutnya (asumsi 354 hari). → Jumat (5) + 4 = 9 ≡ 2 (mod 7) → sekitar Selasa (atau Rabu bila tahun 355 hari). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Penentuan awal bulan resmi berbasis rukyatul hilal/hisab astronomi otoritas agama berada di luar perhitungan aritmetika murni ini.</p>
  <h4>Keterkaitan</h4><p>Membandingkan pergeseran +4/+5 mod 7 terhadap +1/+2 mod 7 pada kalender Gregorian.</p>
  <h4>Kesalahan umum</h4><p>Mengira tanggal lunar selalu jatuh pada tanggal Masehi yang sama setiap tahun.</p>
  </details>

  <details>
  <summary><h3>B. Selisih tahun solar vs lunar (~10–12 hari per tahun)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 7.B: Hanya perkiraan aritmetika tabular rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran mundur tanggal awal tahun lunar terhadap musim solar sebesar 365 - 354 = 11 hari (atau 10–12 hari).</p>
  <h4>Poin bahasan</h4><p>Dalam sekitar 33 tahun Masehi, tanggal awal tahun lunar berputar penuh melintasi seluruh musim.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio: 365,2422 / 354,367 ≈ 1,0307, sehingga 33 tahun solar ≈ 34 tahun lunar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Rasio: 365,2422 / 354,367 ≈ 1,0307, sehingga 33 tahun solar ≈ 34 tahun lunar. secara bertahap lalu periksa residu kanonik sesuai konteks selisih tahun solar vs lunar (~10–12 hari per tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung total pergeseran perkiraan setelah 3 tahun biasa Gregorian terhadap 3 tahun lunar 354 hari. → 3 × (365 - 354) = 33 hari (mundur lebih dari satu bulan Masehi penuh). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Hanya perkiraan aritmetika tabular rata-rata.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan aritmetika kalender dengan fenomena pergeseran bulan Ramadan dalam tahun Masehi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan 1 hari pada tahun kabisat Gregorian saat menghitung selisih multi-tahun.</p>
  </details>

  <details>
  <summary><h3>C. Siklus Metonik 19 tahun pada kalender lunisolar</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 7.C: Penjelasan mendalam tentang pecahan lanjut pembangun 235/19 berada pada Rumpun 06.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan hampiran rasional 19 tahun tropis ≈ 235 bulan sinodik (selisih hanya ~2 jam).</p>
  <h4>Poin bahasan</h4><p>Dalam kalender lunisolar (misal Ibrani/Tionghoa), disisipkan 7 bulan kabisat selama 19 tahun (12·19 + 7 = 235).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks Metonik tahun diberikan oleh y mod 19.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Indeks Metonik tahun diberikan oleh y mod 19. secara bertahap lalu periksa residu kanonik sesuai konteks siklus metonik 19 tahun pada kalender lunisolar.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung selisih hari antara 19 × 365,2422 dan 235 × 29,53059. → 19×365,2422=6939.6018; 235×29,53059=6939.6887; selisih hanya 0.0868 hari (~2 jam). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan mendalam tentang pecahan lanjut pembangun 235/19 berada pada Rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan hampiran siklik mod 19 dalam sejarah kalender.</p>
  <h4>Kesalahan umum</h4><p>Mengira 19 tahun adalah kelipatan eksak tanpa residu jam.</p>
  </details>

  <details>
  <summary><h3>D. Pecahan siklus ganda: hari sepekan dan bulan lunar</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 7.D: Teori pembuktian umum Teorema Sisa Cina merujuk ke Rumpun 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan dua periode menggunakan Teorema Sisa Cina (CRT) bila kedua modulus saling koprima.</p>
  <h4>Poin bahasan</h4><p>Karena gcd(7, 30) = 1, pasangan (hari sepekan, tanggal bulan 30-hari) berulang tepat setiap 210 hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Aplikasi langsung pada perhitungan weton Jawa (siklus 7 hari × 5 pasaran = 35 hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Aplikasi langsung pada perhitungan weton Jawa (siklus 7 hari × 5 pasaran = 35 hari). secara bertahap lalu periksa residu kanonik sesuai konteks pecahan siklus ganda: hari sepekan dan bulan lunar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan selang pengulangan kombinasi hari Selasa dan pasaran Kliwon. → gcd(7, 5) = 1 → kpk(7, 5) = 35 hari. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Teori pembuktian umum Teorema Sisa Cina merujuk ke Rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana dua siklus tradisional memodelkan sistem kongruensi simultan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap siklus 7 hari dan 5 pasaran pernah bertabrakan sehingga periode kurang dari 35 hari.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan transisi dari kalender ke ciri habis-bagi desimal</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 7.E: Hanya berupa jembatan konseptual singkat tanpa rumus baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum bagaimana representasi basis b memunculkan pola kongruensi yang persis sama dengan sistem penanggalan.</p>
  <h4>Poin bahasan</h4><p>Pergeseran digit desimal dikendalikan oleh 10^k mod m, sebagaimana pergeseran tahun dikendalikan oleh 365^k mod 7.</p>
  <h4>Definisi &amp; notasi</h4><p>Paruh kedua Buku 34 (Bab 8–16) menerapkan mekanisme kongruensi serupa pada basis 10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Paruh kedua Buku 34 (Bab 8–16) menerapkan mekanisme kongruensi serupa pada basis 10. secara bertahap lalu periksa residu kanonik sesuai konteks ringkasan transisi dari kalender ke ciri habis-bagi desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan 365 ≡ 1 (mod 7) dengan 10 ≡ 1 (mod 9). → Keduanya menghasilkan penjumlahan sederhana: 365 mod 7 memberi +1 per tahun; 10 mod 9 memberi jumlah digit. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa jembatan konseptual singkat tanpa rumus baru.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan paruh pertama buku (kalender) dengan paruh kedua (ciri habis-bagi &amp; digit cek).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan bab kalender dan bab ciri habis-bagi sebagai dua topik yang sama sekali terpisah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Ciri Habis-Bagi Basis 10 dan Pembuktian Kongruensinya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara formal seluruh ciri habis-bagi bilangan bulat dalam basis 10 (untuk pembagi 2, 4, 8, 3, 9, 5, 10, 11, 7, 13, dan bilangan komposit) menggunakan 10^k mod m.</p>

  <details>
  <summary><h3>A. Ciri habis-bagi oleh 2^k dan 5^k (mod 2, 4, 5, 8, 10, 25)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 8.A: Hanya berlaku pada representasi basis 10 (basis lain menggunakan pembagi basisnya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa karena 10^k ≡ 0 (mod 2^k) dan (mod 5^k), keterbagian hanya bergantung pada k digit terakhir.</p>
  <h4>Poin bahasan</h4><p>Untuk N = ∑ d_i 10^i, seluruh suku dengan i ≥ k lenyap modulo 2^k maupun 5^k.</p>
  <h4>Definisi &amp; notasi</h4><p>k=1: cek digit terakhir (2, 5, 10); k=2: 2 digit terakhir (4, 25); k=3: 3 digit terakhir (8, 125).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan k=1: cek digit terakhir (2, 5, 10); k=2: 2 digit terakhir (4, 25); k=3: 3 digit terakhir (8, 125). secara bertahap lalu periksa residu kanonik sesuai konteks ciri habis-bagi oleh 2^k dan 5^k (mod 2, 4, 5, 8, 10, 25).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji apakah N = 73.416 habis dibagi 4, 8, dan 25 tanpa pembagian penuh. → 16 mod 4 = 0 (ya); 416 = 8×52 → mod 8 = 0 (ya); 16 mod 25 = 16 (tidak). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada representasi basis 10 (basis lain menggunakan pembagi basisnya).</p>
  <h4>Keterkaitan</h4><p>Langkah awal sistematis sebelum ciri jumlah digit di Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek 2 digit terakhir saat menguji keterbagian oleh 8 (contoh tandingan: 116 mod 8 = 4).</p>
  </details>

  <details>
  <summary><h3>B. Ciri jumlah digit untuk 3 dan 9 (serta casting out nines)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 8.B: Lolos uji mod 9 adalah syarat perlu, bukan cukup (tidak mendeteksi transposisi digit seperti 89 vs 98).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan N ≡ ∑ d_i (mod 9) dan (mod 3) karena 10 ≡ 1 (mod 9).</p>
  <h4>Poin bahasan</h4><p>Aplikasi pemeriksaan cepat hasil penjumlahan dan perkalian manual melalui metode casting out nines.</p>
  <h4>Definisi &amp; notasi</h4><p>N ≡ d₀ + d₁ + ... + d_k (mod 9); sisa bagi 9 juga langsung diperoleh dari reduksi jumlah digit berulang (akar digital).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan N ≡ d₀ + d₁ + ... + d_k (mod 9); sisa bagi 9 juga langsung diperoleh dari reduksi jumlah digit berulang (akar digital). secara bertahap lalu periksa residu kanonik sesuai konteks ciri jumlah digit untuk 3 dan 9 (serta casting out nines).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kebenaran perkalian 247 × 38 = 9.386 menggunakan residu modulo 9. → 247→2+4+7=13≡4; 38→11≡2; 4×2=8. Hasil 9386→9+3+8+6=26≡8 (cocok mod 9). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Lolos uji mod 9 adalah syarat perlu, bukan cukup (tidak mendeteksi transposisi digit seperti 89 vs 98).</p>
  <h4>Keterkaitan</h4><p>Landasan langsung permainan tebak angka di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan perkalian pasti 100% benar hanya karena lolos uji casting out nines.</p>
  </details>

  <details>
  <summary><h3>C. Ciri jumlah bergantian tanda untuk pembagi 11</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 8.C: Fokus pada pembagi 11; variasi bobot posisi ISBN-10 mod 11 dirinci di Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan N ≡ ∑ (-1)^i d_i (mod 11) dari fakta 10 ≡ -1 (mod 11).</p>
  <h4>Poin bahasan</h4><p>Alternating sum: digit satuan (+), puluhan (-), ratusan (+), ribuan (-), dst.</p>
  <h4>Definisi &amp; notasi</h4><p>11 | N ⇔ (d₀ - d₁ + d₂ - d₃ + ...) ≡ 0 (mod 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan 11 | N ⇔ (d₀ - d₁ + d₂ - d₃ + ...) ≡ 0 (mod 11). secara bertahap lalu periksa residu kanonik sesuai konteks ciri jumlah bergantian tanda untuk pembagi 11.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji keterbagian oleh 11 pada 918.291 dan 123.456. → 918291: (1-9+2-8+1-9) = -22 ≡ 0 (mod 11, ya); 123456: (6-5+4-3+2-1) = 3 (tidak). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembagi 11; variasi bobot posisi ISBN-10 mod 11 dirinci di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tanda dengan selalu memulai tanda (+) dari digit satuan (paling kanan).</p>
  <h4>Kesalahan umum</h4><p>Menghitung selisih digit dari kiri dengan hasil akhir tidak nol lalu salah membaca tanda sisa mod 11.</p>
  </details>

  <details>
  <summary><h3>D. Ciri blok 3 digit untuk 7, 11, dan 13 (fakta 1001 = 7·11·13)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 8.D: Efektif untuk bilangan ≥ 4 digit; untuk bilangan 3 digit gunakan ciri langsung (misal 10a + b ≡ a - 2b mod 7).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan 10³ = 1000 ≡ -1 (mod 1001) untuk menguji keterbagian oleh 7, 11, dan 13 sekaligus lewat jumlah bergantian blok 3 digit.</p>
  <h4>Poin bahasan</h4><p>Kelompokkan N menjadi blok ribuan b₀, b₁, b₂, ... dari kanan: N ≡ b₀ - b₁ + b₂ - ... (mod 1001).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena 7, 11, 13 | 1001, residu N mod 7, 11, dan 13 identik dengan residu blok bergantiannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Karena 7, 11, 13 | 1001, residu N mod 7, 11, dan 13 identik dengan residu blok bergantiannya. secara bertahap lalu periksa residu kanonik sesuai konteks ciri blok 3 digit untuk 7, 11, dan 13 (fakta 1001 = 7·11·13).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji apakah N = 1.003.002 habis dibagi 7, 11, dan 13 dengan blok 3 digit. → Blok dari kanan: 002 - 003 + 001 = 0 ≡ 0 (mod 1001), sehingga habis dibagi 7, 11, dan 13 sekaligus! (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Efektif untuk bilangan ≥ 4 digit; untuk bilangan 3 digit gunakan ciri langsung (misal 10a + b ≡ a - 2b mod 7).</p>
  <h4>Keterkaitan</h4><p>Alat tercepat pada latihan ciri habis-bagi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan blok 3 digit tanpa mengganti tanda (+) dan (-) secara bergantian.</p>
  </details>

  <details>
  <summary><h3>E. Uji pemotongan digit (osculator) untuk prima ganjil p (7, 13, 17, 19)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 8.E: Operasi ini menguji keterbagian (=0 mod p), tetapi tidak mempertahankan sisa bukan nol tanpa pengali invers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan metode pemotongan digit terakhir d₀: N = 10a + d₀ ≡ 0 (mod p) ⇔ a + m·d₀ ≡ 0 (mod p) dengan 10m ≡ 1 (mod p).</p>
  <h4>Poin bahasan</h4><p>Untuk p=7: m=-2 (a - 2d₀); p=13: m=4 (a + 4d₀); p=17: m=-5 (a - 5d₀); p=19: m=2 (a + 2d₀).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai m ditemukan dari invers modular 10⁻¹ mod p (atau negatifnya).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Nilai m ditemukan dari invers modular 10⁻¹ mod p (atau negatifnya). secara bertahap lalu periksa residu kanonik sesuai konteks uji pemotongan digit (osculator) untuk prima ganjil p (7, 13, 17, 19).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji apakah 391 habis dibagi 17 menggunakan rumus a - 5d₀. → 391 → 39 - 5(1) = 34 = 2 × 17 ≡ 0 (mod 17, ya!). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Operasi ini menguji keterbagian (=0 mod p), tetapi tidak mempertahankan sisa bukan nol tanpa pengali invers.</p>
  <h4>Keterkaitan</h4><p>Memperluas ciri habis-bagi ke semua prima yang koprima dengan 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai hasil akhir a - 2d₀ untuk membaca sisa aktual bagi 7 (sisa berubah oleh faktor invers!).</p>
  </details>

  <details>
  <summary><h3>F. Uji gabungan untuk pembagi komposit m = m₁ · m₂ koprima</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 8.F: Untuk pembagi p^k yang lebih besar, harus diuji p^k langsung, bukan dipecah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika gcd(m₁, m₂) = 1, maka m₁m₂ | N ⇔ m₁ | N dan m₂ | N.</p>
  <h4>Poin bahasan</h4><p>Contoh: 6 = 2·3, 12 = 4·3, 15 = 3·5, 18 = 2·9, 36 = 4·9, 72 = 8·9, 88 = 8·11.</p>
  <h4>Definisi &amp; notasi</h4><p>Peringatan: syarat gcd(m₁, m₂) = 1 bersifat mutlak (gagal pada 12 ≠ 2·6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Peringatan: syarat gcd(m₁, m₂) = 1 bersifat mutlak (gagal pada 12 ≠ 2·6). secara bertahap lalu periksa residu kanonik sesuai konteks uji gabungan untuk pembagi komposit m = m₁ · m₂ koprima.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji apakah 43.272 habis dibagi 36 dan 72. → 72 mod 4=0, 272 mod 8=0 (272=8·34); jumlah digit 4+3+2+7+2=18≡0 (mod 9) → habis dibagi 36 dan 72! (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Untuk pembagi p^k yang lebih besar, harus diuji p^k langsung, bukan dipecah.</p>
  <h4>Keterkaitan</h4><p>Menyokong soal pencarian digit hilang di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menguji 12 | N hanya dengan mengecek 2 | N dan 6 | N (contoh tandingan: N = 18).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Digit Cek Standar Industri: ISBN-10, ISBN-13, dan Luhn</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas aplikasi nyata kongruensi bobot linier dalam mendeteksi kesalahan ketik tunggal dan transposisi digit bersebelahan pada sistem identifikasi buku dan kartu pembayaran.</p>

  <details>
  <summary><h3>A. Struktur dan validasi ISBN-10 (modulo 11)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 9.A: Sejak 1 Januari 2007, industri penerbitan beralih ke ISBN-13 (ISO 2108).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rumus jumlah berbobot ISBN-10 (standar lama pra-2007) dengan bobot 10, 9, ..., 1 modulo 11.</p>
  <h4>Poin bahasan</h4><p>Syarat valid: ∑_{i=1}^{10} (11 - i) d_i ≡ 0 (mod 11); bila digit cek bernilai 10 ditulis huruf "X".</p>
  <h4>Definisi &amp; notasi</h4><p>Karena 11 prima, setiap kesalahan tunggal dan setiap transposisi dua digit bersebelahan selalu terdeteksi 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Karena 11 prima, setiap kesalahan tunggal dan setiap transposisi dua digit bersebelahan selalu terdeteksi 100%. secara bertahap lalu periksa residu kanonik sesuai konteks struktur dan validasi isbn-10 (modulo 11).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung digit cek untuk sembilan digit awal ISBN-10: 030640615. → s=130; digit cek = 2 → ISBN-10 lengkap: 0306406152. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: ISO (2017). ISO 2108: Information and documentation — International Standard Book Number (ISBN).</p>
  <h4>Batas Cakupan</h4><p>Sejak 1 Januari 2007, industri penerbitan beralih ke ISBN-13 (ISO 2108).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa pemilihan modulus prima 11 sangat unggul secara matematis.</p>
  <h4>Kesalahan umum</h4><p>Menulis "10" dua digit alih-alih "X" ketika residu cek bernilai 10.</p>
  </details>

  <details>
  <summary><h3>B. Struktur dan validasi ISBN-13 / EAN-13 (modulo 10)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 9.B: Berbeda dari ISBN-10, ISBN-13 selalu berakhir dengan angka 0–9 (tanpa huruf X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan kode buku modern 13 digit (awalan 978 atau 979) yang menggunakan bobot bergantian 1 dan 3 modulo 10.</p>
  <h4>Poin bahasan</h4><p>∑_{i=1}^{13} w_i d_i ≡ 0 (mod 10) dengan w = [1, 3, 1, 3, ..., 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Digit cek c = (10 - (S mod 10)) mod 10 dari 12 digit data pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Digit cek c = (10 - (S mod 10)) mod 10 dari 12 digit data pertama. secara bertahap lalu periksa residu kanonik sesuai konteks struktur dan validasi isbn-13 / ean-13 (modulo 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung digit cek untuk 12 digit awal ISBN-13: 978030640615. → s=93; digit cek = 7 → 9780306406157. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: ISO (2017). ISO 2108: Information and documentation — International Standard Book Number (ISBN).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari ISBN-10, ISBN-13 selalu berakhir dengan angka 0–9 (tanpa huruf X).</p>
  <h4>Keterkaitan</h4><p>Langsung relevan dengan penerbitan buku modern di KDP maupun Google Play Books.</p>
  <h4>Kesalahan umum</h4><p>Membalik urutan bobot (memulai dari 3 alih-alih 1 untuk digit pertama dari kiri).</p>
  </details>

  <details>
  <summary><h3>C. Kelebihan dan kelemahan deteksi galat transposisi pada mod 10</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 9.C: Hanya meninjau kesalahan transposisi dua digit bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kesalahan transposisi (a, b) ↔ (b, a) pada bobot (1, 3) gagal terdeteksi bila |a - b| = 5.</p>
  <h4>Poin bahasan</h4><p>Perubahan jumlah berbobot: (3a + b) - (3b + a) = 2(a - b) ≡ 0 (mod 10) ⇔ 5 | (a - b).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena digit a, b ∈ {0, ..., 9}, gagal deteksi terjadi tepat pada 5 pasang: (0,5), (1,6), (2,7), (3,8), (4,9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Karena digit a, b ∈ {0, ..., 9}, gagal deteksi terjadi tepat pada 5 pasang: (0,5), (1,6), (2,7), (3,8), (4,9). secara bertahap lalu periksa residu kanonik sesuai konteks kelebihan dan kelemahan deteksi galat transposisi pada mod 10.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan mengapa menukar pasangan 2 dan 7 menghasilkan ISBN-13 yang tampak valid. → 2·(7 - 2) = 10 ≡ 0 (mod 10), sehingga bobot bergantian tidak berubah. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau kesalahan transposisi dua digit bersebelahan.</p>
  <h4>Keterkaitan</h4><p>Membandingkan secara kuantitatif kualitas deteksi ISBN-10 (100%) vs ISBN-13 (~89% transposisi).</p>
  <h4>Kesalahan umum</h4><p>Mengira semua kode cek modulo 10 mendeteksi 100% kesalahan tukar posisi.</p>
  </details>

  <details>
  <summary><h3>D. Algoritma Luhn (mod 10) pada nomor kartu dan IMEI</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 9.D: Luhn adalah pendeteksi salah ketik, bukan algoritma keamanan/enkripsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan modifikasi non-linear bobot (1, 2) dari kanan di mana hasil kali ≥ 10 dikurangi 9 (identik dengan menjumlahkan kedua digitnya).</p>
  <h4>Poin bahasan</h4><p>Valid bila jumlah Luhn ≡ 0 (mod 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu-satunya pasangan transposisi yang lolos deteksi Luhn adalah 09 ↔ 90.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Satu-satunya pasangan transposisi yang lolos deteksi Luhn adalah 09 ↔ 90. secara bertahap lalu periksa residu kanonik sesuai konteks algoritma luhn (mod 10) pada nomor kartu dan imei.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa validitas untai uji Luhn 79927398713. → Jumlah Luhn(79927398713) = 70 ≡ 0 (mod 10, valid!). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: ISO/IEC (2017). ISO/IEC 7812-1: Identification cards — Identification of issuers (algoritma Luhn).</p>
  <h4>Batas Cakupan</h4><p>Luhn adalah pendeteksi salah ketik, bukan algoritma keamanan/enkripsi.</p>
  <h4>Keterkaitan</h4><p>Menutup trio sistem digit cek industri terbesar berbasis kongruensi.</p>
  <h4>Kesalahan umum</h4><p>Menggandakan digit dari arah kiri alih-alih dari kanan pada untai berpanjang ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Membangun pengkodean digit cek kustom berbasis modulus prima</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 9.E: Tidak mengulas kode koreksi galat tingkat lanjut seperti Reed-Solomon atau BCH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema validasi ID internal pendek (misal 6 digit + 1 digit cek mod 11 atau mod 13) untuk mencegah galat input manusia.</p>
  <h4>Poin bahasan</h4><p>Pilihan bobot saling berbeda dan coprime dengan modulus p menjamin deteksi penuh kesalahan tunggal dan transposisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kode alfanumerik, dapat dipilih modulus prima lebih besar seperti p = 37 (0–9, A–Z).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Untuk kode alfanumerik, dapat dipilih modulus prima lebih besar seperti p = 37 (0–9, A–Z). secara bertahap lalu periksa residu kanonik sesuai konteks membangun pengkodean digit cek kustom berbasis modulus prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung digit cek mod 11 berbobot (6,5,4,3,2) untuk kode internal 12345. → S = 6·1+5·2+4·3+3·4+2·5 = 50; c = (-50) mod 11 = 5 → kode 123455. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kode koreksi galat tingkat lanjut seperti Reed-Solomon atau BCH.</p>
  <h4>Keterkaitan</h4><p>Mengubah pemahaman teori menjadi keterampilan rekayasa praktis.</p>
  <h4>Kesalahan umum</h4><p>Memilih bobot yang sama untuk dua digit bersebelahan sehingga transposisi sama sekali tidak terdeteksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Permainan Sisa, Trik Tebak Angka, dan Akar Digital</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas aplikasi rekreatif kongruensi modulo 9 dan 11 dalam permainan tebak angka, tebak digit tersembunyi, serta trik pembuktian cepat aritmetika mental.</p>

  <details>
  <summary><h3>A. Trik menebak digit hilang dari kelipatan 9</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 10.A: Ambiguitas muncul jika digit yang dicoret adalah 0 atau 9 karena keduanya ≡ 0 (mod 9).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika angka hasil acakan digit dikurangkan dari bilangan aslinya, selisihnya selalu habis dibagi 9.</p>
  <h4>Poin bahasan</h4><p>Karena N ≡ S(N) (mod 9), maka N - perm(N) ≡ 0 (mod 9) dan N - S(N) ≡ 0 (mod 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu digit bukan nol d disembunyikan dan sisa digit berjumlah s, maka d = (9 - (s mod 9)) mod 9.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Jika satu digit bukan nol d disembunyikan dan sisa digit berjumlah s, maka d = (9 - (s mod 9)) mod 9. secara bertahap lalu periksa residu kanonik sesuai konteks trik menebak digit hilang dari kelipatan 9.</p>
  <h4>Contoh &amp; latihan</h4><p>Seseorang mencoret satu digit bukan nol dari hasil 8421 - 1248 = 7173, menyisakan 7, 1, 7. Tebak digit yang dicoret. → Jumlah sisa = 7 + 1 + 7 = 15 ≡ 6 (mod 9) → digit dicoret = 9 - 6 = 3. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Ambiguitas muncul jika digit yang dicoret adalah 0 atau 9 karena keduanya ≡ 0 (mod 9).</p>
  <h4>Keterkaitan</h4><p>Penerapan rekreatif langsung dari ciri jumlah digit Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperingatkan peserta permainan agar tidak mencoret angka 0 (yang ambigu dengan 9).</p>
  </details>

  <details>
  <summary><h3>B. Akar digital (digital root) dan sifat multiplikatifnya</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 10.B: Tidak bisa membedakan angka 0 dan 9 dalam sifat akar digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan akar digital dr(N) sebagai penjumlahan digit berulang hingga tersisa satu digit {1, ..., 9} (dengan dr(0)=0).</p>
  <h4>Poin bahasan</h4><p>Untuk N &gt; 0, dr(N) = 1 + ((N - 1) mod 9) (ekuivalen dengan N mod 9 bila hasilnya diganti 9 saat 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat: dr(a + b) = dr(dr(a) + dr(b)) dan dr(a · b) = dr(dr(a) · dr(b)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Sifat: dr(a + b) = dr(dr(a) + dr(b)) dan dr(a · b) = dr(dr(a) · dr(b)). secara bertahap lalu periksa residu kanonik sesuai konteks akar digital (digital root) dan sifat multiplikatifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung akar digital dari 7^4 dan 999 × 456. → 7^4 = 2401 → dr=7 (cek: 7²=49→4, 4²=16→7); 999×456 habis dibagi 9 → dr=9. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak bisa membedakan angka 0 dan 9 dalam sifat akar digital.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji casting out nines Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis dr(18) = 0 alih-alih 9.</p>
  </details>

  <details>
  <summary><h3>C. Trik menebak angka 3-digit dengan pembalikan (1089 trick)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 10.C: Gagal jika a = c (selisih = 0) atau |a - c| = 1 tanpa menuliskan nol di depan untuk 099.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa untuk sembarang bilangan 3 digit abc dengan |a - c| ≥ 2, selisih D = |abc - cba| ditambah kebalikannya selalu 1.089.</p>
  <h4>Poin bahasan</h4><p>D = 99|a - c| selalu kelipatan 99, sehingga digit tengah selalu 9 dan jumlah digit pertama+terakhir selalu 9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlahkan D dengan kebalikan 3-digitnya (memakai nol di depan bila D = 99): D + rev(D) = 1089.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Jumlahkan D dengan kebalikan 3-digitnya (memakai nol di depan bila D = 99): D + rev(D) = 1089. secara bertahap lalu periksa residu kanonik sesuai konteks trik menebak angka 3-digit dengan pembalikan (1089 trick).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji trik 1089 pada bilangan awal 742 dan 514. → 742-247=495, 495+594=1089; 514-415=099, 099+990=1089. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Gagal jika a = c (selisih = 0) atau |a - c| = 1 tanpa menuliskan nol di depan untuk 099.</p>
  <h4>Keterkaitan</h4><p>Ilustrasi klasik aljabar desimal dan keterbagian oleh 99 = 9·11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan angka nol di depan pada 099 sehingga menjumlahkan 99 + 99 = 198.</p>
  </details>

  <details>
  <summary><h3>D. Tebak hari lahir dalam seminggu menggunakan mod 7</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 10.D: Hanya sah untuk tanggal kalender Gregorian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur permainan interaktif cepat di kelas menggunakan algoritma Doomsday Conway (Bab 6).</p>
  <h4>Poin bahasan</h4><p>Tiga masukan cukup: abad, dua digit tahun, dan tanggal-bulan lahir.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasikan dengan metode ganjil + 11 (Bab 6.D) untuk kecepatan di bawah 10 detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Kombinasikan dengan metode ganjil + 11 (Bab 6.D) untuk kecepatan di bawah 10 detik. secara bertahap lalu periksa residu kanonik sesuai konteks tebak hari lahir dalam seminggu menggunakan mod 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasikan tebak hari lahir untuk tanggal 14 Maret 2004 (Pi Day pada tahun kabisat). → Doomsday 2004: 2 + 0 + 4 + 1 = 0 (Minggu); 14/3 adalah Doomsday → Minggu. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Conway (1973). The Doomsday Algorithm (dipopulerkan ulang dalam Winning Ways, 1982). Academic Press.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk tanggal kalender Gregorian.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 6 ke aktivitas pembelajaran menarik.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggunakan 4/1 sebagai Doomsday Januari pada tahun kabisat 2004.</p>
  </details>

  <details>
  <summary><h3>E. Trik bilangan berulang abcabc (selalu habis dibagi 1001)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 10.E: Dibatasi pada blok 3 digit; variasi blok 4 digit memakai 10001 = 73 · 137.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap bilangan 6 digit berbentuk abcabc sama dengan 1001 × abc sehingga selalu habis dibagi 7, 11, dan 13.</p>
  <h4>Poin bahasan</h4><p>abcabc = 1000·abc + abc = 1001·abc = 7 · 11 · 13 · abc.</p>
  <h4>Definisi &amp; notasi</h4><p>Aplikasi mental: minta teman memilih 3 digit abc, ulangi menjadi 6 digit, lalu bagi berurutan oleh 7, 11, dan 13 — hasilnya kembali ke abc!</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Aplikasi mental: minta teman memilih 3 digit abc, ulangi menjadi 6 digit, lalu bagi berurutan oleh 7, 11, dan 13 — hasilnya kembali ke abc! secara bertahap lalu periksa residu kanonik sesuai konteks trik bilangan berulang abcabc (selalu habis dibagi 1001).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi pada pilihan abc = 472. → 472472 / 7 = 67496; 67496 / 11 = 6136; 6136 / 13 = 472. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada blok 3 digit; variasi blok 4 digit memakai 10001 = 73 · 137.</p>
  <h4>Keterkaitan</h4><p>Berakar langsung dari sifat 1001 = 7·11·13 di Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan pembagian (7, 11, 13) memengaruhi hasil akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel Siklus Pangkat 10^k mod m dan Periode Desimal</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum tabel periodisitas 10^k mod m untuk berbagai modulus m ≤ 20, menjelaskan asal panjang blok ciri habis-bagi, dan menghubungkannya secara singkat dengan panjang periode desimal 1/m.</p>

  <details>
  <summary><h3>A. Tabel lengkap residu 10^k mod m untuk m ∈ {3, 4, 7, 8, 9, 11, 13}</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 11.A: Tidak menguraikan teori umum akar primitif dari Rumpun 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan pola siklus residu pangkat 10 modulo pembagi populer untuk referensi cepat pembuktian ciri habis-bagi.</p>
  <h4>Poin bahasan</h4><p>Setiap pembagi dengan gcd(10, m) = 1 bersifat periodik murni mulai k = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh m = 7: [1, 3, 2, 6, 4, 5] berperiode 6 (akar primitif); m = 13: [1, 10, 9, 12, 3, 4] berperiode 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Contoh m = 7: [1, 3, 2, 6, 4, 5] berperiode 6 (akar primitif); m = 13: [1, 10, 9, 12, 3, 4] berperiode 6. secara bertahap lalu periksa residu kanonik sesuai konteks tabel lengkap residu 10^k mod m untuk m ∈ {3, 4, 7, 8, 9, 11, 13}.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan bobot [1, 3, 2, 6, 4, 5] untuk menghitung 2.541 mod 7 dari kanan. → 1·1 + 4·3 + 5·2 + 2·6 = 1+12+10+12 = 35 ≡ 0 (mod 7); cek 2541 mod 7 = 0. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teori umum akar primitif dari Rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Alat bantu langsung bagi latihan ciri habis-bagi Bab 13 dan taksiran sisa Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan bobot [1, 3, 2, 6, 4, 5] mulai dari digit paling kiri alih-alih paling kanan.</p>
  </details>

  <details>
  <summary><h3>B. Ciri habis-bagi berbasis bobot berperiode untuk 7 dan 13</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 11.B: Mempertahankan nilai sisa eksak (bukan sekadar uji nol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah residu negatif kecil menjadi bobot paling ringkas: [1, 3, 2, -1, -3, -2] untuk mod 7.</p>
  <h4>Poin bahasan</h4><p>Karena 6 ≡ -1, 4 ≡ -3, dan 5 ≡ -2 (mod 7), perhitungan tangan jauh lebih kecil dan cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot ringkas mod 13: [1, -3, -4, -1, 3, 4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Bobot ringkas mod 13: [1, -3, -4, -1, 3, 4]. secara bertahap lalu periksa residu kanonik sesuai konteks ciri habis-bagi berbasis bobot berperiode untuk 7 dan 13.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung residu 54.321 mod 7 menggunakan bobot [1, 3, 2, -1, -3, -2] dari kanan. → 1·1 + 2·3 + 3·2 - 4·1 - 5·3 = 1+6+6-4-15 = -6 ≡ 1 (mod 7); cek 54321 mod 7 = 1. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Mempertahankan nilai sisa eksak (bukan sekadar uji nol).</p>
  <h4>Keterkaitan</h4><p>Lebih kuat daripada metode pemotongan digit Bab 8.E ketika yang dicari adalah sisa bagi.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan 7 pada hasil negatif -6 untuk memperoleh residu kanonik +1.</p>
  </details>

  <details>
  <summary><h3>C. Panjang periode desimal berulang 1/m sebagai orde 10 mod m</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 11.C: Teorema penuh Euler/Carmichael tentang batas atas e | φ(m) berada pada Rumpun 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan periode barisan 10^k mod m dengan banyaknya digit berulang pada ekspansi desimal pecahan 1/m.</p>
  <h4>Poin bahasan</h4><p>Untuk gcd(10, m) = 1, panjang periode desimal 1/m tepat sama dengan bilangan bulat positif terkecil e sehingga 10^e ≡ 1 (mod m).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: 1/7 = 0,142857... (e = 6); 1/11 = 0,09... (e = 2); 1/13 = 0,076923... (e = 6); 1/37 = 0,027... (e = 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Contoh: 1/7 = 0,142857... (e = 6); 1/11 = 0,09... (e = 2); 1/13 = 0,076923... (e = 6); 1/37 = 0,027... (e = 3). secara bertahap lalu periksa residu kanonik sesuai konteks panjang periode desimal berulang 1/m sebagai orde 10 mod m.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung periode desimal 1/37 dari fakta 10³ = 1000 = 27 × 37 + 1. → 10³ ≡ 1 (mod 37) dan 10¹, 10² ≢ 1 (mod 37), sehingga periode desimal 1/37 adalah 3. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</p>
  <h4>Batas Cakupan</h4><p>Teorema penuh Euler/Carmichael tentang batas atas e | φ(m) berada pada Rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesatuan antara ciri habis-bagi bilangan bulat dan ekspansi desimal pecahan.</p>
  <h4>Kesalahan umum</h4><p>Mengira periode desimal 1/p selalu sama dengan p - 1 (contoh tandingan: p = 11 memberi 2, p = 37 memberi 3).</p>
  </details>

  <details>
  <summary><h3>D. Ciri habis-bagi pada basis b selain basis 10 (basis 2, 8, dan 16)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 11.D: Hanya berupa perluasan ringkas tanpa mengulang konversi basis dasar dari komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggeneralisasi aturan jumlah digit (mod b - 1) dan jumlah bergantian (mod b + 1) ke sistem biner, oktal, dan heksadesimal.</p>
  <h4>Poin bahasan</h4><p>Pada basis 16 (heksadesimal): ciri jumlah digit berlaku untuk 15 (dan 3, 5); jumlah bergantian berlaku untuk 17.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada basis 8 (oktal): ciri jumlah digit berlaku untuk 7; jumlah bergantian berlaku untuk 9.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pada basis 8 (oktal): ciri jumlah digit berlaku untuk 7; jumlah bergantian berlaku untuk 9. secara bertahap lalu periksa residu kanonik sesuai konteks ciri habis-bagi pada basis b selain basis 10 (basis 2, 8, dan 16).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji apakah bilangan heksadesimal 0x1F5 habis dibagi 15 (0xF). → 1 + 15 + 5 = 21; 21 mod 15 = 6 (tidak). Cek desimal: 0x1F5 = 501; 501 mod 15 = 6. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa perluasan ringkas tanpa mengulang konversi basis dasar dari komputer.</p>
  <h4>Keterkaitan</h4><p>Berguna bagi pembaca bidang ilmu komputer (Bidang 08).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ciri jumlah digit mod 9 pada angka heksadesimal atau oktal.</p>
  </details>

  <details>
  <summary><h3>E. Tabel referensi cepat kombinasi pembagi 2 hingga 25</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 11.E: Tidak memperluas ke pembagi &gt; 25.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum ciri habis-bagi paling ringkas untuk seluruh pembagi bulat m ∈ [2, 25] dalam satu daftar acuan.</p>
  <h4>Poin bahasan</h4><p>Mengelompokkan menjadi: akhiran (2,4,5,8,10,16,20,25), jumlah digit (3,9), bergantian (11), blok/osculator (7,13,17,19,23), dan gabungan (6,12,14,15,18,21,22,24).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris memuat sifat: apakah menjaga residu eksak atau hanya menguji nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Setiap baris memuat sifat: apakah menjaga residu eksak atau hanya menguji nol. secara bertahap lalu periksa residu kanonik sesuai konteks tabel referensi cepat kombinasi pembagi 2 hingga 25.</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih ciri tercepat untuk menguji apakah 11.400 habis dibagi 24 dan 19. → 24=8·3: 400 mod 8=0 dan 1+1+4=6≡0 mod 3 (ya). 19 (a+2d₀): 1140+0=1140 → 114+0=114 → 11+8=19 (ya!). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke pembagi &gt; 25.</p>
  <h4>Keterkaitan</h4><p>Referensi operasional utama untuk latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menguji 24 dengan syarat 4 dan 6 yang tidak saling koprima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur Hari dalam Seminggu dan Kalender</h2></summary>

<p><strong>Catatan:</strong> Bab ini memuat rangkaian latihan bertingkat untuk menguasai aritmetika mod 7, selisih tanggal lintas tahun kabisat, Kongruensi Zeller, dan algoritma Doomsday Conway.</p>

  <details>
  <summary><h3>A. Latihan pergeseran hari maju dan mundur berskala besar</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 12.A: Belum memperhitungkan nama bulan atau tanggal akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kecepatan mereduksi rentang ratusan hingga ribuan hari modulo 7 dengan akurat.</p>
  <h4>Poin bahasan</h4><p>Gunakan pengurangan kelipatan 700, 350, dan 70 sebelum menghitung sisa akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>100 ≡ 2, 365 ≡ 1, 366 ≡ 2, 1000 ≡ 6 ≡ -1 (mod 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan 100 ≡ 2, 365 ≡ 1, 366 ≡ 2, 1000 ≡ 6 ≡ -1 (mod 7). secara bertahap lalu periksa residu kanonik sesuai konteks latihan pergeseran hari maju dan mundur berskala besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 22 Desember 2026 adalah Selasa, tentukan hari 250 hari lagi dan 1000 hari lalu. → 250 mod 7 = 5 → Minggu; 1000 hari lalu → Rabu. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan nama bulan atau tanggal akhir.</p>
  <h4>Keterkaitan</h4><p>Menguatkan penguasaan Bab 2.B dan Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan 365 menjadi 364 lalu salah arah saat mengurangi mundur.</p>
  </details>

  <details>
  <summary><h3>B. Latihan selisih hari lintas tahun kabisat abad</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 12.B: Menggunakan kalender Gregorian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketelitian dalam memperlakukan tahun 1900 (non-kabisat) vs tahun 2000 (kabisat).</p>
  <h4>Poin bahasan</h4><p>Selalu uji aturan kabisat Bab 4.B pada setiap tahun kelipatan 100 di dalam rentang.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahkan +1 hanya bila 29 Februari dari tahun kabisat benar-benar berada di antara kedua tanggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Tambahkan +1 hanya bila 29 Februari dari tahun kabisat benar-benar berada di antara kedua tanggal. secara bertahap lalu periksa residu kanonik sesuai konteks latihan selisih hari lintas tahun kabisat abad.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung hari 1 Maret 2000 dari fakta 1 Maret 1999 adalah Senin, serta 1 Maret 1900 dari 1 Maret 1899 (Rabu). → 1 Mar 1999=Senin → 1 Mar 2000=Rabu (+2, lewati 29 Feb 2000); 1 Mar 1899=Rabu → 1 Mar 1900=Kamis (+1). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kalender Gregorian.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3.C dan Bab 4.B pada kasus batas paling rawan keliru.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan +2 saat berpindah dari 1899 ke 1900 karena mengira 1900 tahun kabisat.</p>
  </details>

  <details>
  <summary><h3>C. Latihan Kongruensi Zeller lengkap pada empat tanggal sejarah</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 12.C: Seluruh tanggal berada pada masa kalender Gregorian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih substitusi q, m, K, J dengan penyesuaian Januari–Februari dan verifikasi hasil.</p>
  <h4>Poin bahasan</h4><p>Pastikan indeks 0=Sabtu, 1=Minggu, 2=Senin, 3=Selasa, 4=Rabu, 5=Kamis, 6=Jumat.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji tanggal dari abad ke-18, 19, 20, dan 21.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Uji tanggal dari abad ke-18, 19, 20, dan 21. secara bertahap lalu periksa residu kanonik sesuai konteks latihan kongruensi zeller lengkap pada empat tanggal sejarah.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung hari untuk 20 Mei 1908, 28 Oktober 1928, 10 November 1945, dan 1 Januari 2027. → 20 Mei 1908=Rabu; 28 Okt 1928=Minggu; 10 Nov 1945=Sabtu; 1 Jan 2027=Jumat. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Zeller (1882). Die Grundaufgaben der Kalenderrechnung auf neue und vereinfachte Weise gelöst. Württembergische Vierteljahrshefte für Landesgeschichte, 5, 313–314. Lihat pula Dershowitz &amp; Reingold (2018).</p>
  <h4>Batas Cakupan</h4><p>Seluruh tanggal berada pada masa kalender Gregorian.</p>
  <h4>Keterkaitan</h4><p>Evaluasi langsung dari Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menurunkan tahun 2027 menjadi 2026 (m=13) saat menghitung 1 Januari 2027.</p>
  </details>

  <details>
  <summary><h3>D. Latihan Doomsday Conway cepat tanpa kalkulator</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 12.D: Tidak mengulas penanggalan pra-1582.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penentuan anchor abad, Doomsday tahun, dan selisih hari ke tanggal jangkar bulan.</p>
  <h4>Poin bahasan</h4><p>Target: satu tanggal selesai dalam kurang dari 20 detik secara mental.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan 4/4, 6/6, 8/8, 10/10, 12/12, 5/9, 9/5, 7/11, 11/7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Gunakan 4/4, 6/6, 8/8, 10/10, 12/12, 5/9, 9/5, 7/11, 11/7. secara bertahap lalu periksa residu kanonik sesuai konteks latihan doomsday conway cepat tanpa kalkulator.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan hari untuk 20 Juli 1969 dan 17 Agustus 2045 memakai Doomsday Conway. → 1969: anchor Rabu(3), 69=5·12+9, ⌊9/4⌋=2 → DD=3+5+9+2=19≡5(Jumat); 11/7=Jumat → 20/7=Minggu. 2045: DD=Selasa → 17/8=Kamis. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Conway (1973). The Doomsday Algorithm (dipopulerkan ulang dalam Winning Ways, 1982). Academic Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas penanggalan pra-1582.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kelancaran operasional Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa 2045 memakai anchor abad Selasa (2), bukan Rabu (3).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menentukan tahun dengan syarat Jumat tanggal 13</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 12.E: Menggunakan tahun biasa 2026.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membalik masalah kalender: mencari bulan mana dalam suatu tahun yang memuat tanggal 13 jatuh pada hari Jumat.</p>
  <h4>Poin bahasan</h4><p>Tanggal 13 jatuh pada hari Jumat bila dan hanya bila tanggal 1 bulan tersebut jatuh pada hari Minggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap tahun Gregorian pasti memiliki paling sedikit 1 dan paling banyak 3 hari Jumat tanggal 13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Setiap tahun Gregorian pasti memiliki paling sedikit 1 dan paling banyak 3 hari Jumat tanggal 13. secara bertahap lalu periksa residu kanonik sesuai konteks latihan menentukan tahun dengan syarat jumat tanggal 13.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar seluruh bulan pada tahun 2026 yang memiliki Jumat tanggal 13. → 2026: [2, 3, 11] (Februari, Maret, dan November!). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan tahun biasa 2026.</p>
  <h4>Keterkaitan</h4><p>Penerapan invers dari offset kumulatif Bab 3.B dan Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu tahun bisa tidak memiliki Jumat tanggal 13 sama sekali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Ciri Habis-Bagi, Digit Hilang, dan Digit Cek</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang untuk menguji keterbagian bilangan besar, mencari digit tak diketahui dari syarat gabungan, dan memvalidasi kode ISBN/Luhn.</p>

  <details>
  <summary><h3>A. Latihan menguji keterbagian bilangan besar oleh 7, 11, dan 13</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 13.A: Berfokus pada bilangan ≥ 4 digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengelompokan blok 3 digit bergantian tanda menggunakan sifat 1001 = 7·11·13.</p>
  <h4>Poin bahasan</h4><p>Kurangkan jumlah blok ganjil dari jumlah blok genap (dimulai blok satuan dari kanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Cukup uji satu nilai selisih akhir terhadap 7, 11, dan 13.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Cukup uji satu nilai selisih akhir terhadap 7, 11, dan 13. secara bertahap lalu periksa residu kanonik sesuai konteks latihan menguji keterbagian bilangan besar oleh 7, 11, dan 13.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan pembagi mana dari {7, 11, 13} yang membagi N = 2.045.824. → Blok: 824 - 045 + 2 = 781; 781 mod 7=4, mod 11=0 (ya!), mod 13=1. Cek: 2045824 mod 11 = 0. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada bilangan ≥ 4 digit.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan langsung Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengelompokkan 3 digit dari kiri (204, 582, 4) alih-alih dari kanan.</p>
  </details>

  <details>
  <summary><h3>B. Latihan mencari dua digit hilang dari syarat gabungan (36, 72, 88)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 13.B: Asumsikan a dan b berupa digit tunggal 0–9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan syarat akhiran (4 atau 8) dengan syarat jumlah digit (9) atau bergantian (11).</p>
  <h4>Poin bahasan</h4><p>Selalu selesaikan syarat akhiran terlebih dahulu untuk membatasi nilai digit satuan b.</p>
  <h4>Definisi &amp; notasi</h4><p>Lanjutkan dengan syarat 9 atau 11 untuk menentukan digit puluhan atau ribuan a.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Lanjutkan dengan syarat 9 atau 11 untuk menentukan digit puluhan atau ribuan a. secara bertahap lalu periksa residu kanonik sesuai konteks latihan mencari dua digit hilang dari syarat gabungan (36, 72, 88).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan nilai a dan b sehingga bilangan 5-digit 3a74b habis dibagi 72. → 72=8·9: 74b habis dibagi 8 → b=4 (744=8·93). Jumlah digit 3+a+7+4+4=18+a ≡ 0 (mod 9) → a ∈ {0, 9}. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Asumsikan a dan b berupa digit tunggal 0–9.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 8.A, Bab 8.B, dan Bab 8.F.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kemungkinan a = 0 dan a = 9 sebagai dua solusi yang sama-sama sah.</p>
  </details>

  <details>
  <summary><h3>C. Latihan validasi dan perbaikan ISBN-10 rusak</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 13.C: Kode contoh menggunakan format ISBN-10 klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih deteksi digit salah atau dua digit tertukar pada kode ISBN-10 memakai modulo 11.</p>
  <h4>Poin bahasan</h4><p>Gunakan bobot 10..1 dari kiri; hitung residu jumlah berbobot mod 11.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika satu digit di posisi p (bobot w) tak terbaca, selesaikan w·d ≡ -S_lain (mod 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Jika satu digit di posisi p (bobot w) tak terbaca, selesaikan w·d ≡ -S_lain (mod 11). secara bertahap lalu periksa residu kanonik sesuai konteks latihan validasi dan perbaikan isbn-10 rusak.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari digit cek yang hilang (?) pada ISBN-10: 0-486-41108-? dan 0-201-55802-?. → 048641108 → cek 7; 020155802 → cek 5. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: ISO (2017). ISO 2108: Information and documentation — International Standard Book Number (ISBN).</p>
  <h4>Batas Cakupan</h4><p>Kode contoh menggunakan format ISBN-10 klasik.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan digit pertama dengan 1 dan digit terakhir dengan 10 (terbalik).</p>
  </details>

  <details>
  <summary><h3>D. Latihan menghitung digit cek ISBN-13 dan menguji galat transposisi</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 13.D: Hanya meninjau kesalahan satu pasang bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan jumlah berbobot (1, 3) modulo 10 serta membedakan transposisi terdeteksi vs lolos.</p>
  <h4>Poin bahasan</h4><p>Hitung S dari 12 digit awal lalu c = (10 - (S mod 10)) mod 10.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek pasangan tertukar: jika |a - b| = 5, sistem gagal mendeteksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Cek pasangan tertukar: jika |a - b| = 5, sistem gagal mendeteksi. secara bertahap lalu periksa residu kanonik sesuai konteks latihan menghitung digit cek isbn-13 dan menguji galat transposisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung digit cek untuk 978013468599 dan uji apakah menukar digit 3 dan 4 terdeteksi. → S=129; cek=1. Menukar 3↔4 (|3-4|=1 ≠ 5) pasti terdeteksi karena ΔS = ±2 ≢ 0 (mod 10). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: ISO (2017). ISO 2108: Information and documentation — International Standard Book Number (ISBN).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau kesalahan satu pasang bersebelahan.</p>
  <h4>Keterkaitan</h4><p>Evaluasi langsung Bab 9.B dan Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa kasus khusus saat S mod 10 = 0 (digit cek harus 0, bukan 10).</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari digit cek Luhn untuk nomor identifikasi</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 13.E: Tidak menggunakan nomor kartu pembayaran aktif nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih langkah pembalikan posisi dari kanan, penggandaan indeks genap, dan pengurangan 9 saat ≥ 10.</p>
  <h4>Poin bahasan</h4><p>Hitung jumlah Luhn pada digit data dengan menempatkan digit cek sebagai posisi 0 (bernilai 0 sementara).</p>
  <h4>Definisi &amp; notasi</h4><p>Digit cek c = (10 - (S mod 10)) mod 10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Digit cek c = (10 - (S mod 10)) mod 10. secara bertahap lalu periksa residu kanonik sesuai konteks latihan mencari digit cek luhn untuk nomor identifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan digit cek Luhn untuk muatan 14 digit 45320151128303. → S_temp = 46 → cek = 4 → lengkap 453201511283034. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: ISO/IEC (2017). ISO/IEC 7812-1: Identification cards — Identification of issuers (algoritma Luhn).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan nomor kartu pembayaran aktif nyata.</p>
  <h4>Keterkaitan</h4><p>Menguatkan penguasaan algoritma Luhn Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menggandakan digit pada posisi cek itu sendiri alih-alih mulai dari digit di kirinya.</p>
  </details>

  <details>
  <summary><h3>F. Latihan merancang ciri habis-bagi untuk pembagi prima 23</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 13.F: Hanya menentukan ya/tidak habis dibagi 23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penurunan rumus pemotongan digit (osculator) sendiri untuk pembagi yang tidak dihafal.</p>
  <h4>Poin bahasan</h4><p>Cari m terkecil dengan 10m ≡ 1 (mod 23): 10·7 = 70 = 3·23 + 1 ⇒ m = 7.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji keterbagian: N = 10a + d₀ habis dibagi 23 ⇔ a + 7d₀ habis dibagi 23.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Uji keterbagian: N = 10a + d₀ habis dibagi 23 ⇔ a + 7d₀ habis dibagi 23. secara bertahap lalu periksa residu kanonik sesuai konteks latihan merancang ciri habis-bagi untuk pembagi prima 23.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji apakah 3.128 habis dibagi 23 menggunakan rumus a + 7d₀. → 3128 → 312 + 56 = 368 → 36 + 56 = 92 = 4 × 23 ≡ 0 (mod 23, ya!). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya menentukan ya/tidak habis dibagi 23.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode umum Bab 8.E pada prima baru.</p>
  <h4>Kesalahan umum</h4><p>Mengambil 10m ≡ -1 (mod 23) tapi tetap memakai tanda tambah (+) alih-alih kurang (-).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal Cerita Jadwal Kegiatan Berulang dan Shift Kerja</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan situasi penjadwalan siklik nyata — jadwal piket, perawatan mesin, pengangkutan logistik, dan sinkronisasi multi-periode — tanpa masuk ke turnamen round-robin (ranah Buku 35).</p>

  <details>
  <summary><h3>A. Sinkronisasi dua dan tiga jadwal perawatan berkala</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 14.A: Tidak memperhitungkan hari libur khusus pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kpk(m₁, m₂, m₃) untuk menentukan hari pertemuan serentak berikutnya.</p>
  <h4>Poin bahasan</h4><p>Faktorkan masing-masing periode ke faktor prima dan ambil eksponen terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika mulai pada hari t₀, pertemuan berikutnya jatuh pada t₀ + kpk(m₁, m₂, m₃).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Jika mulai pada hari t₀, pertemuan berikutnya jatuh pada t₀ + kpk(m₁, m₂, m₃). secara bertahap lalu periksa residu kanonik sesuai konteks sinkronisasi dua dan tiga jadwal perawatan berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga mesin diperiksa tiap 6, 8, dan 15 hari. Jika serentak pada 1 Januari 2026, kapan serentak lagi? → kpk(6,8,15)=120 hari; 2026-05-01 (hari Jumat). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan hari libur khusus pabrik.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 1.B dan Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan atau mengalikan langsung 6·8·15 = 720 hari.</p>
  </details>

  <details>
  <summary><h3>B. Rotasi jadwal shift kerja 3-regu dan 4-regu</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 14.B: Hanya meninjau siklus tetap tanpa lembur insidental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan giliran shift Pagi–Sore–Malam–Libur sebagai fungsi modulo 4 terhadap indeks hari.</p>
  <h4>Poin bahasan</h4><p>Regu r mendapat shift ke-((t + r) mod 4) pada hari ke-t.</p>
  <h4>Definisi &amp; notasi</h4><p>Pertanyaan umum: kapan regu A kembali libur tepat pada hari Minggu?</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pertanyaan umum: kapan regu A kembali libur tepat pada hari Minggu? secara bertahap lalu periksa residu kanonik sesuai konteks rotasi jadwal shift kerja 3-regu dan 4-regu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika siklus 4 hari dan libur pertama jatuh pada Selasa, berapa hari hingga libur jatuh pada hari Minggu lagi? → Cari k terkecil dengan 4k ≡ (Minggu - Selasa) ≡ 5 (mod 7) → k = 3 (12 hari lagi). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau siklus tetap tanpa lembur insidental.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kongruensi linear ax ≡ b (mod 7) dengan manajemen operasional harian.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena gcd(4, 7) = 1 maka jawabannya selalu tepat 28 hari.</p>
  </details>

  <details>
  <summary><h3>C. Jadwal keberangkatan bus dan kereta lintas terminal</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 14.C: Tidak membahas optimasi lalu lintas stokastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan masalah waktu temu dua armada berjadwal tak sinkron menggunakan kongruensi linear.</p>
  <h4>Poin bahasan</h4><p>Bus A berangkat pada t ≡ a (mod m₁) dan bus B pada t ≡ b (mod m₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu temu pertama diselesaikan lewat substitusi atau CRT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Waktu temu pertama diselesaikan lewat substitusi atau CRT. secara bertahap lalu periksa residu kanonik sesuai konteks jadwal keberangkatan bus dan kereta lintas terminal.</p>
  <h4>Contoh &amp; latihan</h4><p>Bus A berangkat tiap 12 menit mulai 06.05; bus B tiap 15 menit mulai 06.11. Kapan berangkat bersamaan pertama kali? → t ≡ 5 (mod 12) dan t ≡ 11 (mod 15); selisih 11-5=6 habis dibagi gcd(12,15)=3 → solusi t ≡ 41 (mod 60), yaitu pukul 06.41. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi lalu lintas stokastik.</p>
  <h4>Keterkaitan</h4><p>Contoh klasik CRT dengan modulus tidak saling koprima.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyatakan tak ada waktu temu hanya karena gcd(12, 15) = 3 &gt; 1 tanpa memeriksa 3 | (11 - 5).</p>
  </details>

  <details>
  <summary><h3>D. Siklus pemberian obat atau pemeliharaan tanaman terjadwal</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 14.D: Model matematika murni; bukan panduan medis klinis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan interval jam tertentu (misal tiap 8 jam atau tiap 18 jam) ke jam dinding 24-jam.</p>
  <h4>Poin bahasan</h4><p>Gunakan residu mod 24 dan tandai hari ke-k = ⌊(t₀ + n·Δ)/24⌋.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada interval 8 jam, pola jam berulang setiap hari (kpk(8,24)/8 = 3 dosis/hari); pada 18 jam berulang tiap 4 dosis (72 jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pada interval 8 jam, pola jam berulang setiap hari (kpk(8,24)/8 = 3 dosis/hari); pada 18 jam berulang tiap 4 dosis (72 jam). secara bertahap lalu periksa residu kanonik sesuai konteks siklus pemberian obat atau pemeliharaan tanaman terjadwal.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu pompa menyala tiap 18 jam mulai Senin pukul 06.00. Kapan pompa kembali menyala tepat pukul 06.00? → kpk(18, 24) = 72 jam = 3 hari → Kamis pukul 06.00. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Model matematika murni; bukan panduan medis klinis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1.A dengan analisis pengulangan jam yang sama.</p>
  <h4>Kesalahan umum</h4><p>Mengira interval 18 jam hanya akan menyala pada jam yang sama setiap 24 jam.</p>
  </details>

  <details>
  <summary><h3>E. Pengecekan bentrokan jadwal rapat mingguan vs dwimingguan vs bulanan</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 14.E: Tidak membahas optimasi multi-tim round-robin (ranah Buku 35).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah rapat tanggal tetap (misal tanggal 15 tiap bulan) akan berbenturan dengan rapat hari tetap (misal tiap Senin).</p>
  <h4>Poin bahasan</h4><p>Gunakan tanggal 15 sebagai patokan dan periksa pergeseran hari bulan dari Bab 3.A.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila tanggal 15 jatuh pada Senin, rapat pasti bentrok pada bulan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Bila tanggal 15 jatuh pada Senin, rapat pasti bentrok pada bulan tersebut. secara bertahap lalu periksa residu kanonik sesuai konteks pengecekan bentrokan jadwal rapat mingguan vs dwimingguan vs bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa berapa kali tanggal 15 jatuh pada hari Rabu sepanjang tahun 2026. → 2026 (bulan): [4, 7] (April dan Juli). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi multi-tim round-robin (ranah Buku 35).</p>
  <h4>Keterkaitan</h4><p>Menutup kategori soal cerita dengan kasus nyata perkantoran.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan variasi panjang bulan 28/30/31 saat mengecek jadwal tanggal tetap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir Sisa Pembagian Besar tanpa Perhitungan Penuh</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih teknik mereduksi pangkat besar, faktorial, dan bilangan panjang modulo pembagi kecil menggunakan pola siklus, Fermat kecil, dan dekomposisi blok.</p>

  <details>
  <summary><h3>A. Mereduksi bilangan desimal sangat panjang modulo 7, 9, 11, dan 13</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 15.A: Tidak membahas aritmetika big-integer berbasis FFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai ciri blok 3 digit (mod 1001) dan jumlah digit (mod 9, 11) untuk menentukan sisa tanpa pembagian panjang.</p>
  <h4>Poin bahasan</h4><p>Kombinasikan blok dari kanan hingga tersisa bilangan ≤ 3 digit.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mod 9 dan 11, proses reduksi bersifat iteratif hingga 1–2 digit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Untuk mod 9 dan 11, proses reduksi bersifat iteratif hingga 1–2 digit. secara bertahap lalu periksa residu kanonik sesuai konteks mereduksi bilangan desimal sangat panjang modulo 7, 9, 11, dan 13.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung 123.456.789 mod 9, mod 11, dan mod 7. → mod 9: 0; mod 11: 5; mod 7 (blok 789-456+123=456): 1. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aritmetika big-integer berbasis FFT.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan urutan tanda blok sehingga memperoleh -456 mod 7 alih-alih +456 mod 7.</p>
  </details>

  <details>
  <summary><h3>B. Taksiran digit terakhir (mod 10) dari perpangkatan besar a^n</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 15.B: Eksponen 0 ditangani terpisah (a^0 = 1 untuk a ≠ 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan siklus 4 pada digit satuan pangkat bilangan bulat: a^{k+4} ≡ a^k (mod 10) untuk k ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Digit satuan {0,1,5,6} tetap; {4,9} berperiode 2; {2,3,7,8} berperiode 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Cukup reduksi eksponen n mod 4 (ganti 0 dengan 4 untuk n &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Cukup reduksi eksponen n mod 4 (ganti 0 dengan 4 untuk n &gt; 0). secara bertahap lalu periksa residu kanonik sesuai konteks taksiran digit terakhir (mod 10) dari perpangkatan besar a^n.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan digit terakhir dari 7^2026 dan 3^1000. → 2026 mod 4 = 2 → 7² ≡ 9; 1000 mod 4 = 0 → 3⁴ ≡ 1 (mod 10). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Eksponen 0 ditangani terpisah (a^0 = 1 untuk a ≠ 0).</p>
  <h4>Keterkaitan</h4><p>Jembatan cepat menuju teorema Euler di Rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Mereduksi eksponen 1000 mod 4 = 0 lalu menjawab 3^0 = 1 alih-alih 3^4 = 81 ≡ 1 (kebetulan sama untuk 3, salah untuk 2^4 = 6!).</p>
  </details>

  <details>
  <summary><h3>C. Taksiran dua digit terakhir (mod 100) via CRT mod 4 dan mod 25</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 15.C: Tidak menguraikan eksponensiasi modular kriptografis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah masalah a^n mod 100 menjadi sistem mod 4 dan mod 25 (dengan φ(25) = 20).</p>
  <h4>Poin bahasan</h4><p>Dua digit terakhir ditentukan unik oleh residu mod 4 dan mod 25.</p>
  <h4>Definisi &amp; notasi</h4><p>Khusus bilangan berakhiran 25, 76, 01, 00 memiliki sifat idempoten atau siklus sangat pendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Khusus bilangan berakhiran 25, 76, 01, 00 memiliki sifat idempoten atau siklus sangat pendek. secara bertahap lalu periksa residu kanonik sesuai konteks taksiran dua digit terakhir (mod 100) via crt mod 4 dan mod 25.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan dua digit terakhir dari 7^2026. → 7^2026 mod 100 = 49 (cek: 7²=49, 7⁴≡1 mod 100 → 2026=4·506+2 → 7^2026≡49 mod 100!). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan eksponensiasi modular kriptografis.</p>
  <h4>Keterkaitan</h4><p>Memperluas subbab 15.B ke dua digit terakhir.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan periode 4 untuk semua bilangan mod 100 (contoh tandingan: 2^n memiliki siklus mod 25 sepanjang 20).</p>
  </details>

  <details>
  <summary><h3>D. Mencari hari dalam seminggu untuk tahun yang sangat jauh</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 15.D: Berlaku untuk kalender Gregorian proleptik dengan asumsi tidak ada reformasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sifat siklus 400 tahun (146.097 ≡ 0 mod 7) untuk langsung mereduksi tahun ribuan ke rentang 2000–2399.</p>
  <h4>Poin bahasan</h4><p>Untuk y = 400q + r, seluruh sifat kalender Gregorian tahun y identik dengan tahun r.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: tahun 3026 identik dengan tahun 2226 (selisih 800 = 2 × 400 tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Contoh: tahun 3026 identik dengan tahun 2226 (selisih 800 = 2 × 400 tahun). secara bertahap lalu periksa residu kanonik sesuai konteks mencari hari dalam seminggu untuk tahun yang sangat jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan hari 17 Agustus 2445 dari fakta 17 Agustus 2045. → Selisih = 400 tahun tepat → 17 Ags 2445 = 17 Ags 2045 = Kamis (cek Python: Kamis). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kalender Gregorian proleptik dengan asumsi tidak ada reformasi baru.</p>
  <h4>Keterkaitan</h4><p>Memadukan siklus 400 tahun Bab 4.C dengan trik reduksi cepat.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi kelipatan 100 alih-alih 400 sehingga meleset akibat tahun abad non-kabisat.</p>
  </details>

  <details>
  <summary><h3>E. Penggunaan aritmetika mod 9 dan mod 11 sebagai uji silang kilat</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 15.E: Uji lolos bukan bukti mutlak tetapi menyaring ~99% kesalahan hitung acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengajarkan kebiasaan menguji hasil perkalian panjang atau faktorial besar menggunakan residu mod 9 dan mod 11 bersamaan.</p>
  <h4>Poin bahasan</h4><p>Kombinasi mod 9 dan mod 11 setara dengan uji mod 99 — jauh lebih ketat daripada mod 9 saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Gagal pada salah satu uji memastikan 100% adanya kesalahan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Gagal pada salah satu uji memastikan 100% adanya kesalahan perhitungan. secara bertahap lalu periksa residu kanonik sesuai konteks penggunaan aritmetika mod 9 dan mod 11 sebagai uji silang kilat.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa klaim 135 × 246 = 33.210 menggunakan uji mod 9 dan mod 11. → mod 9: 0·3=0 vs 0; mod 11: 3·4=1 vs 1 (keduanya cocok!). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</p>
  <h4>Batas Cakupan</h4><p>Uji lolos bukan bukti mutlak tetapi menyaring ~99% kesalahan hitung acak.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 8.B dan Bab 8.C sebagai kebiasaan verifikasi.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa digit satuan (mod 10) saat melakukan perkalian ratusan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Kongruensi pada Penomoran Kursi, Baris, dan Tata Letak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan pemetaan satu dimensi ↔ dua dimensi menggunakan pembagian bulat dan modulo untuk penomoran kursi teater, grid parkir, kisi spreadsheet, dan memori komputer.</p>

  <details>
  <summary><h3>A. Konversi nomor urut kursi ke pasangan (baris, kolom)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 16.A: Asumsikan semua baris memiliki lebar seragam w.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan nomor kursi berbasis 1 ke koordinat (r, c) pada ruangan berkapasitas w kursi per baris.</p>
  <h4>Poin bahasan</h4><p>r = ⌊(n - 1)/w⌋ + 1 dan c = ((n - 1) mod w) + 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan balik: n = (r - 1) · w + c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pemetaan balik: n = (r - 1) · w + c. secara bertahap lalu periksa residu kanonik sesuai konteks konversi nomor urut kursi ke pasangan (baris, kolom).</p>
  <h4>Contoh &amp; latihan</h4><p>Di auditorium dengan 12 kursi per baris, tentukan baris dan kolom kursi nomor 50 dan 60. → Kursi 50: r=⌊49/12⌋+1=5, c=(49 mod 12)+1=2; Kursi 60: r=⌊59/12⌋+1=5, c=(59 mod 12)+1=12. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Asumsikan semua baris memiliki lebar seragam w.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung dari konvensi berbasis 1 Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis c = n mod w sehingga kursi 60 memberi kolom 0 bukan kolom 12.</p>
  </details>

  <details>
  <summary><h3>B. Tata letak zig-zag (boustrophedon) menggunakan paritas baris</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 16.B: Tidak membahas pola spiral Ulam (ranah bilangan prima).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodifikasi rumus kolom untuk penomoran berkelok (baris ganjil kiri→kanan, baris genap kanan→kiri).</p>
  <h4>Poin bahasan</h4><p>Jika r ganjil: c = ((n - 1) mod w) + 1; jika r genap: c = w - ((n - 1) mod w).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak dipakai pada penomoran kavling perumahan, rak gudang, dan sensor matriks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Banyak dipakai pada penomoran kavling perumahan, rak gudang, dan sensor matriks. secara bertahap lalu periksa residu kanonik sesuai konteks tata letak zig-zag (boustrophedon) menggunakan paritas baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan w = 10, tentukan koordinat (baris, kolom) untuk nomor 13 pada pola zig-zag. → r = ⌊12/10⌋ + 1 = 2 (genap); sisa = 2 → c = 10 - 2 = 8 (baris 2, kolom 8). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pola spiral Ulam (ranah bilangan prima).</p>
  <h4>Keterkaitan</h4><p>Memperkaya subbab 16.A dengan efek paritas mod 2.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembalikan arah kolom pada baris genap.</p>
  </details>

  <details>
  <summary><h3>C. Penamaan kolom spreadsheet (base-26 bijektif: A..Z, AA..ZZ)</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 16.C: Terkait langsung dengan pemakaian Google Sheets/Excel di alur kerja modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sistem kolom A..Z, AA..AZ bukan basis-26 biasa melainkan sistem bijektif tanpa digit nol.</p>
  <h4>Poin bahasan</h4><p>Tidak ada simbol untuk 0; nilai 26 direpresentasikan sebagai Z, dan 27 sebagai AA.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma konversi: ulangi selama n &gt; 0: n -= 1, ambil huruf chr(65 + (n mod 26)), lalu n //= 26.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Algoritma konversi: ulangi selama n &gt; 0: n -= 1, ambil huruf chr(65 + (n mod 26)), lalu n //= 26. secara bertahap lalu periksa residu kanonik sesuai konteks penamaan kolom spreadsheet (base-26 bijektif: a..z, aa..zz).</p>
  <h4>Contoh &amp; latihan</h4><p>Konversikan kolom nomor 26, 27, 28, dan 52 ke nama huruf spreadsheet. → 26→Z; 27→AA; 28→AB; 52→AZ (cek: 52-1=51→51%26=25='Z', 51//26=1→'A'). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Cormen, Leiserson, Rivest, &amp; Stein (2022). Introduction to Algorithms (edisi ke-4). MIT Press.</p>
  <h4>Batas Cakupan</h4><p>Terkait langsung dengan pemakaian Google Sheets/Excel di alur kerja modern.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata sistem residu bijektif {1, ..., 26} dibanding {0, ..., 25}.</p>
  <h4>Kesalahan umum</h4><p>Mengira 52 harus menghasilkan BA karena 52 = 2 × 26.</p>
  </details>

  <details>
  <summary><h3>D. Pengindeksan melingkar (ring buffer) dan antrean parkir</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 16.D: Implementasi sinkronisasi aman utas (thread-safe) berada pada bidang Ilmu Komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan indeks (head + i) mod C untuk mengakses elemen antrean berukuran kapasitas tetap C tanpa menggeser data.</p>
  <h4>Poin bahasan</h4><p>Mencegah pemborosan ruang memori dan menjaga operasi tambah/hapus dalam waktu O(1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah elemen aktif: (tail - head + C) mod C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Jumlah elemen aktif: (tail - head + C) mod C. secara bertahap lalu periksa residu kanonik sesuai konteks pengindeksan melingkar (ring buffer) dan antrean parkir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ring buffer berkapasitas C = 8 dengan head = 5, hitung indeks slot ke-4 berikutnya. → (5 + 4) mod 8 = 1 (membungkus kembali ke awal array). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Cormen, Leiserson, Rivest, &amp; Stein (2022). Introduction to Algorithms (edisi ke-4). MIT Press.</p>
  <h4>Batas Cakupan</h4><p>Implementasi sinkronisasi aman utas (thread-safe) berada pada bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aritmetika mod m Bab 1.A dengan struktur data fundamental.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan indeks melebihi C - 1 sehingga terjadi luapan indeks larik (out-of-bounds).</p>
  </details>

  <details>
  <summary><h3>E. Pola catur dan pewarnaan grid berbasis (r + c) mod k</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 16.E: Hanya berupa pengantar invarian pewarnaan; teknik olimpiade lanjutan ada di Buku 37.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sisa bagi (r + c) mod 2 untuk pewarnaan papan catur dan (r + c) mod 3 untuk masalah penutupan ubin 1×3.</p>
  <h4>Poin bahasan</h4><p>Invarian pewarnaan membuktikan bahwa dua sudut berlawanan yang dihapus pada papan 8×8 tidak dapat ditutupi domino 1×2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ubin 1×3, setiap ubin menutupi tepat satu sel untuk masing-masing warna 0, 1, dan 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Pada ubin 1×3, setiap ubin menutupi tepat satu sel untuk masing-masing warna 0, 1, dan 2. secara bertahap lalu periksa residu kanonik sesuai konteks pola catur dan pewarnaan grid berbasis (r + c) mod k.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan mengapa papan 8×8 tanpa dua sudut berlawanan (a1 dan h8) mustahil ditutupi 31 domino. → Sudut a1 (1+1=2≡0) dan h8 (8+8=16≡0) sama warna; tersisa 30 putih dan 32 hitam sehingga mustahil dipasangkan. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</p>
  <h4>Batas Cakupan</h4><p>Hanya berupa pengantar invarian pewarnaan; teknik olimpiade lanjutan ada di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 34 dengan pemikiran pembuktian kombinatorika di Buku 37.</p>
  <h4>Kesalahan umum</h4><p>Mengira argumen luas (62 genap) sudah cukup untuk menjamin penutupan domino.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Implementasi Komputasional dan Pengujian Regresi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum desain fungsi Python bersih, kasus uji tepi, serta assertion otomatis untuk seluruh algoritma kalender, ciri habis-bagi, dan validasi digit cek dalam Buku 34.</p>

  <details>
  <summary><h3>A. Suite pengujian regresi Kongruensi Zeller 1600–2400</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 17.A: Menggunakan modul datetime standar Python sebagai oracle uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi fungsi zeller_gregorian(y, m, d) terhadap seluruh tanggal dalam satu siklus penuh 400 tahun Gregorian (146.097 hari).</p>
  <h4>Poin bahasan</h4><p>Uji mencakup tanggal 29 Februari tahun kabisat, tanggal 28 Februari non-kabisat, dan perbatasan abad 1700/1800/1900/2000/2100.</p>
  <h4>Definisi &amp; notasi</h4><p>assert zeller_to_iso(y, m, d) == datetime.date(y, m, d).isoweekday() untuk seluruh 146.097 tanggal siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan assert zeller_to_iso(y, m, d) == datetime.date(y, m, d).isoweekday() untuk seluruh 146.097 tanggal siklus. secara bertahap lalu periksa residu kanonik sesuai konteks suite pengujian regresi kongruensi zeller 1600–2400.</p>
  <h4>Contoh &amp; latihan</h4><p>Tuliskan 3 kasus uji batas abad yang wajib lolos sebelum penerapan produksi. → 1900-02-28 (Rabu), 2000-02-29 (Selasa), dan 2100-03-01 (Senin). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan modul datetime standar Python sebagai oracle uji.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketepatan komputasional penuh untuk Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji 10 tanggal acak tahun berjalan sehingga bug Januari/Februari lolos.</p>
  </details>

  <details>
  <summary><h3>B. Pengujian silang Doomsday Conway terhadap Kongruensi Zeller</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 17.B: Tidak mencakup kalender Julian pra-1582.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kedua algoritma hari dalam seminggu menghasilkan output identik pada seluruh tanggal tahun 1900–2200.</p>
  <h4>Poin bahasan</h4><p>Pengujian silang (differential testing) antara metode berbasis tanggal jangkar (Conway) dan rumus tertutup (Zeller).</p>
  <h4>Definisi &amp; notasi</h4><p>assert doomsday_weekday(y, m, d) == zeller_weekday(y, m, d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan assert doomsday_weekday(y, m, d) == zeller_weekday(y, m, d). secara bertahap lalu periksa residu kanonik sesuai konteks pengujian silang doomsday conway terhadap kongruensi zeller.</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan kecocokan kedua metode pada tanggal 22 Desember 2026 dan 17 Agustus 1945. → 2026-12-22: keduanya Selasa; 1945-08-17: keduanya Jumat. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalender Julian pra-1582.</p>
  <h4>Keterkaitan</h4><p>Menyatukan verifikasi Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan konversi indeks 0=Minggu (Conway) ke 0=Sabtu (Zeller) saat membandingkan.</p>
  </details>

  <details>
  <summary><h3>C. Validator otomatis ISBN-10, ISBN-13, dan Luhn dengan deteksi galat</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 17.C: Tidak melakukan validasi terhadap basis data registrasi penerbit eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang fungsi validasi boolean untuk masing-masing standar serta pengujian mutasi 1-digit dan transposisi.</p>
  <h4>Poin bahasan</h4><p>Setiap fungsi memeriksa panjang string, hanya menerima karakter valid (0–9, plus X di akhir ISBN-10), lalu mengecek kongruensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk seluruh mutasi 1-digit, tingkat deteksi ketiga fungsi wajib 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Untuk seluruh mutasi 1-digit, tingkat deteksi ketiga fungsi wajib 100%. secara bertahap lalu periksa residu kanonik sesuai konteks validator otomatis isbn-10, isbn-13, dan luhn dengan deteksi galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji validasi terhadap untai valid 9780201616224 dan hasil mutasi satu digitnya 9780201616227. → 9780201616224 → True (cek 4); mutasi 9780201616227 → False (selisih ≠ 0 mod 10). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: ISO (2017). ISO 2108: Information and documentation — International Standard Book Number (ISBN).</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan validasi terhadap basis data registrasi penerbit eksternal.</p>
  <h4>Keterkaitan</h4><p>Mengubah materi Bab 9 menjadi perangkat lunak siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Menerima input ISBN-10 berkarakter X di posisi tengah (bukan posisi ke-10).</p>
  </details>

  <details>
  <summary><h3>D. Generator dan penguji tabel bobot ciri habis-bagi 10^k mod m</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 17.D: Pembagi dengan faktor 2 atau 5 dipisahkan karena tidak murni periodik mulai k = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat skrip pembangkit bobot residu terkecil untuk pembagi m koprima dengan 10 (m = 3..99).</p>
  <h4>Poin bahasan</h4><p>Untuk setiap k, hitung r_k = pow(10, k, m) dan ubah ke rentang simetris (-m/2, m/2].</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi N mod m == (sum(d_i * r_i)) mod m untuk bilangan uji acak 12 digit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Verifikasi N mod m == (sum(d_i * r_i)) mod m untuk bilangan uji acak 12 digit. secara bertahap lalu periksa residu kanonik sesuai konteks generator dan penguji tabel bobot ciri habis-bagi 10^k mod m.</p>
  <h4>Contoh &amp; latihan</h4><p>Tampilkan 6 bobot simetris pertama untuk pembagi m = 17 dan m = 19. → m=17: [1, -7, -2, -3, 4, 6]; m=19: [1, -9, 5, -7, 6, 3]. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Pembagi dengan faktor 2 atau 5 dipisahkan karena tidak murni periodik mulai k = 0.</p>
  <h4>Keterkaitan</h4><p>Mengotomatisasi penyusunan tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bobot simetris tanpa memetakan residu akhir kembali ke rentang {0, ..., m - 1}.</p>
  </details>

  <details>
  <summary><h3>E. Suite assertion konversi tata letak kursi dan kolom spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 17.E: Tidak mengulas manipulasi rumus spreadsheet selain penamaan kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji sifat bijektif pemetaan encode ↔ decode pada nomor kursi (r, c) dan nama kolom Excel/Sheets (A..Z, AA..ZZ).</p>
  <h4>Poin bahasan</h4><p>Uji uji bolak-balik (round-trip): decode(encode(n)) == n untuk seluruh 1 ≤ n ≤ 10.000.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa kasus batas kelipatan eksak lebar w dan kelipatan eksak 26.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Periksa kasus batas kelipatan eksak lebar w dan kelipatan eksak 26. secara bertahap lalu periksa residu kanonik sesuai konteks suite assertion konversi tata letak kursi dan kolom spreadsheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi uji bolak-balik (round-trip) batas atas untuk kolom 702 (ZZ), 703 (AAA), dan 16.384 (XFD). → 702↔ZZ, 703↔AAA, dan 16.384↔XFD (semua lolos uji bolak-balik eksak). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Cormen, Leiserson, Rivest, &amp; Stein (2022). Introduction to Algorithms (edisi ke-4). MIT Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas manipulasi rumus spreadsheet selain penamaan kolom.</p>
  <h4>Keterkaitan</h4><p>Memastikan kebenaran implementasi Bab 16 sebelum bab studi kasus penutup.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan kasus batas 702, 703, dan 16.384 saat menguji konversi base-26 bijektif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu Penanggalan Kegiatan Tahunan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh alat Buku 34 — aritmetika mod 7, tahun kabisat, Kongruensi Zeller, Doomsday Conway, ciri habis-bagi, dan validasi kode — dalam satu skenario operasional tahunan lengkap.</p>

  <details>
  <summary><h3>A. Kajian kasus 1: Menyusun kerangka kalender operasional tahun 2026</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 18.A: Hari libur keagamaan bergerak tidak dihitung dari kalender Gregorian semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hari awal tiap bulan, daftar 5-kali hari per bulan, dan seluruh Jumat tanggal 13 pada tahun biasa 2026.</p>
  <h4>Poin bahasan</h4><p>Seluruh tanggal awal bulan diverifikasi memakai offset kumulatif Bab 3.B dan Kongruensi Zeller Bab 5.</p>
  <h4>Definisi &amp; notasi</h4><p>2026 adalah tahun biasa dengan 1 Jan = Kamis dan Doomsday = Sabtu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan 2026 adalah tahun biasa dengan 1 Jan = Kamis dan Doomsday = Sabtu. secara bertahap lalu periksa residu kanonik sesuai konteks kajian kasus 1: menyusun kerangka kalender operasional tahun 2026.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi hari 1 Januari, 1 Mei, 17 Agustus, dan 25 Desember 2026. → 1 Jan=Kamis; 1 Mei=Jumat; 17 Ags=Senin; 25 Des=Jumat. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Hari libur keagamaan bergerak tidak dihitung dari kalender Gregorian semata.</p>
  <h4>Keterkaitan</h4><p>Integrasi penuh Bab 2, Bab 3, Bab 4, Bab 5, dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai offset tahun kabisat pada tahun 2026.</p>
  </details>

  <details>
  <summary><h3>B. Kajian kasus 2: Membandingkan tahun biasa 2026 vs tahun kabisat 2028</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 18.B: Hanya membandingkan rentang tiga tahun berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pergeseran seluruh tanggal penting dan pergeseran Doomsday ketika beralih melewati 29 Februari 2028.</p>
  <h4>Poin bahasan</h4><p>2026→2027 (+1), 2027→2028 (Jan–Feb +1, Mar–Des +2).</p>
  <h4>Definisi &amp; notasi</h4><p>Doomsday: 2026 (Sabtu) → 2027 (Minggu) → 2028 (Selasa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Doomsday: 2026 (Sabtu) → 2027 (Minggu) → 2028 (Selasa). secara bertahap lalu periksa residu kanonik sesuai konteks kajian kasus 2: membandingkan tahun biasa 2026 vs tahun kabisat 2028.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan hari 1 Januari dan 17 Agustus pada tahun 2026, 2027, dan 2028. → 1 Jan: 2026=Kamis, 2027=Jumat, 2028=Sabtu; 17 Ags: 2026=Senin, 2027=Selasa, 2028=Kamis. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan rentang tiga tahun berurutan.</p>
  <h4>Keterkaitan</h4><p>Mempertegas dampak praktis satu hari kabisat pada kalender kerja.</p>
  <h4>Kesalahan umum</h4><p>Menggeser 1 Januari 2028 sebanyak +2 dari 2027 sebelum 29 Februari terlewati.</p>
  </details>

  <details>
  <summary><h3>C. Kajian kasus 3: Audit otomatis batch 5 kode ISBN-13 dan ISBN-10</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 18.C: Kode hanya diuji struktur matematis ceknya, bukan pendaftaran resmi ke agensi ISBN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur verifikasi digit cek pada contoh katalog buku untuk memisahkan kode valid dan kode salah ketik.</p>
  <h4>Poin bahasan</h4><p>Hitung jumlah berbobot mod 10 (ISBN-13) dan mod 11 (ISBN-10) secara sistematis.</p>
  <h4>Definisi &amp; notasi</h4><p>Identifikasi jenis kesalahan (galat digit tunggal vs transposisi) pada kode yang gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Identifikasi jenis kesalahan (galat digit tunggal vs transposisi) pada kode yang gagal. secara bertahap lalu periksa residu kanonik sesuai konteks kajian kasus 3: audit otomatis batch 5 kode isbn-13 dan isbn-10.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit ISBN-13: 9780134685991 (valid) vs 9780134685992 (gagal), dan ISBN-10: 0134685997. → 9780134685991 cek=1 (valid); 9780134685992 gagal (selisih +1 mod 10); 0134685997 cek=7 (valid). (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: ISO (2017). ISO 2108: Information and documentation — International Standard Book Number (ISBN).</p>
  <h4>Batas Cakupan</h4><p>Kode hanya diuji struktur matematis ceknya, bukan pendaftaran resmi ke agensi ISBN.</p>
  <h4>Keterkaitan</h4><p>Integrasi penuh Bab 9 dalam skenario penerbitan buku.</p>
  <h4>Kesalahan umum</h4><p>Menguji ISBN-13 memakai bobot 10..1 alih-alih bobot bergantian 1 dan 3.</p>
  </details>

  <details>
  <summary><h3>D. Kajian kasus 4: Merancang jadwal audit internal &amp; penomoran kursi seminar</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 18.D: Tetap berada di luar ranah turnamen round-robin (Buku 35).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan kpk multi-periode (Bab 14) dengan pemetaan kursi baris–kolom (Bab 16) untuk satu acara tahunan.</p>
  <h4>Poin bahasan</h4><p>Audit internal tiap 14 hari (Senin) dipadukan dengan laporan bulanan tiap 30 hari → sinkron tiap kpk(14,30)=210 hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Aula seminar berkapasitas w = 15 kursi per baris dengan 10 baris (total 150 kursi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Aula seminar berkapasitas w = 15 kursi per baris dengan 10 baris (total 150 kursi). secara bertahap lalu periksa residu kanonik sesuai konteks kajian kasus 4: merancang jadwal audit internal &amp; penomoran kursi seminar.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan posisi peserta nomor 97 di aula berlebar 15 kursi per baris. → r = ⌊96/15⌋ + 1 = 7; c = (96 mod 15) + 1 = 7 → Baris 7, Kursi 7. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</p>
  <h4>Batas Cakupan</h4><p>Tetap berada di luar ranah turnamen round-robin (Buku 35).</p>
  <h4>Keterkaitan</h4><p>Integrasi penuh Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis kursi 97 di Baris 6 karena lupa menambahkan +1 pada hasil pembagian bulat.</p>
  </details>

  <details>
  <summary><h3>E. Kajian kasus 5: Daftar periksa QA akhir &amp; transisi ke Buku 35</h3></summary>
  <p><strong>Catatan:</strong> Ruang lingkup 18.E: Tidak memasukkan konstruksi tabel round-robin penuh ke dalam Buku 34.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum daftar uji wajib sebelum penulisan naskah Buku 34 serta memetakan peralihan bersih menuju Buku 35.</p>
  <h4>Poin bahasan</h4><p>Seluruh perhitungan tanggal wajib lolos assertion silang antara Zeller, Conway, dan datetime standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 34 menutup aplikasi kalender, ciri habis-bagi, dan digit cek; Buku 35 membuka penjadwalan round-robin peserta genap/ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Buku 34 menutup aplikasi kalender, ciri habis-bagi, dan digit cek; Buku 35 membuka penjadwalan round-robin peserta genap/ganjil. secara bertahap lalu periksa residu kanonik sesuai konteks kajian kasus 5: daftar periksa qa akhir &amp; transisi ke buku 35.</p>
  <h4>Contoh &amp; latihan</h4><p>Tulis satu kalimat pembeda antara ruang lingkup Buku 34 dan Buku 35. → Buku 34 menerapkan kongruensi pada penanggalan, ciri habis-bagi, dan digit cek, sedangkan Buku 35 merancang jadwal pertandingan round-robin dan periode turnamen. (Coba modifikasi satu parameter angka di atas untuk latihan mandiri.) Rujukan: Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan konstruksi tabel round-robin penuh ke dalam Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 34 secara utuh dan bebas tumpang tindih dengan seluruh buku Rumpun 08.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan algoritma lingkaran round-robin di bab penutup Buku 34.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Burton (2010). Elementary Number Theory (edisi ke-7). McGraw-Hill.</li>
  <li>Rosen (2011). Elementary Number Theory and Its Applications (edisi ke-6). Addison-Wesley.</li>
  <li>Niven, Zuckerman, &amp; Montgomery (1991). An Introduction to the Theory of Numbers (edisi ke-5). Wiley.</li>
  <li>Hardy &amp; Wright (2008). An Introduction to the Theory of Numbers (edisi ke-6). Oxford University Press.</li>
  <li>Silverman (2012). A Friendly Introduction to Number Theory (edisi ke-4). Pearson.</li>
  <li>ISO/IEC (2017). ISO/IEC 7812-1: Identification cards — Identification of issuers (algoritma Luhn).</li>
  <li>Cormen, Leiserson, Rivest, &amp; Stein (2022). Introduction to Algorithms (edisi ke-4). MIT Press.</li>
  <li>Zeller (1882). Die Grundaufgaben der Kalenderrechnung auf neue und vereinfachte Weise gelöst. Württembergische Vierteljahrshefte für Landesgeschichte, 5, 313–314. Lihat pula Dershowitz &amp; Reingold (2018).</li>
  <li>Conway (1973). The Doomsday Algorithm (dipopulerkan ulang dalam Winning Ways, 1982). Academic Press.</li>
  <li>Dershowitz &amp; Reingold (2018). Calendrical Calculations: The Ultimate Edition (edisi ke-4). Cambridge University Press.</li>
  <li>ISO (2017). ISO 2108: Information and documentation — International Standard Book Number (ISBN).</li>
</ul>

<h1>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> dua variabel acak diskrit — fungsi massa peluang bersama, sebaran marjinal, sebaran bersyarat dan harapan bersyarat dari tabel, uji kebebasan, harapan jumlah dan hasil kali, kovariansi, korelasi teoretis, varian jumlah dan selisih dua peubah, sifat bilinieritas kovariansi, latihan bertahap, soal cerita dua mesin produksi, tabel lengkap, serta kajian kasus sebaran dua jenis kerusakan; satu variabel acak diskrit menjadi milik Buku 07, distribusi diskret bernama dibahas pada buku lanjutan rumpun 02, dan distribusi kontinu bersama menjadi milik rumpun 03.</p>

<details>
<summary><h2>Bab 1: Gagasan dua peubah diskrit</h2></summary>

<p><em>Konteks bab:</em> Bab 1 membahas <strong>Gagasan dua peubah diskrit</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Mengapa Perlu Mengamati Dua Variabel Sekaligus?</h3></summary>

  <p><strong>Catatan:</strong> Bab pembuka menjembatani analisis satu variabel (Buku 07) ke pasangan (X, Y) untuk menangkap pola gerak bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pertanyaan apa yang bisa dijawab distribusi bersama namun tak bisa dijawab distribusi tunggal masing-masing.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh cacat ringan dan berat dalam satu kotak; hubungan nilai ujian matematika dan fisika; keterbatasan analisis marjinal terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan acak (X, Y) : Ω → ℝ² yang memetakan setiap hasil percobaan ke dua bilangan nyata sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: 'Apakah mengetahui nilai X mengubah peluang atau ekspektasi nilai Y?' Jika ya, kedua variabel wajib dianalisis bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengetahui rata-rata cacat ringan 0,70 dan rata-rata cacat berat 0,35 belum memberi tahu apakah keduanya sering muncul di kotak yang sama atau di kotak berbeda. Latihan: sebutkan dua pasang variabel acak diskret dalam bisnis atau teknik yang penting diamati secara bersamaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua variabel diskret; perluasan ke vektor n variabel hanya disinggung sebagai catatan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung Buku 07 (Variabel Acak Diskrit) dan membuka sisa buku di rumpun 02. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengetahui PMF X dan PMF Y secara terpisah sudah cukup untuk mengetahui peluang gabungan P(X = x, Y = y).</p>

  </details>

  <details>
  <summary><h3>B. Ruang Nilai Pasangan (Support Bersama)</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketelitian mendaftar himpunan pasangan titik (x, y) di bidang Kartesius yang mungkin terjadi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan support bersama S_{X,Y} baik berbentuk persegi panjang penuh maupun segitiga/berbatasan.</p>

  <h4>Poin bahasan</h4>
  <p>Support produk Kartesius S_X × S_Y vs. support tak persegi (misal y ≤ x); pengenalan visual kisi titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S_{X,Y} = {(x, y) ∈ ℝ² : P(X = x, Y = y) > 0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap pasangan (x, y) yang relevan: apakah kedua nilai tersebut secara fisik mungkin terjadi bersamaan dalam satu percobaan?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika X = banyak bola terambil (2 bola) dan Y = banyak bola merah terambil, maka wajib 0 ≤ Y ≤ X sehingga pasangan (1, 2) mustahil (berpeluang 0). Latihan: tentukan semua pasangan support untuk lempar dua dadu dengan X = mata dadu pertama dan Y = maksimum kedua mata dadu.</p>

  <h4>Batas Cakupan</h4>
  <p>Support diskret berhingga pada kisi titik bilangan bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk tabel persegi panjang dan bentuk segitiga pada Bab 2 dan Bab 13. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap sel kosong di dalam persegi S_X × S_Y pasti terisi peluang positif.</p>

  </details>

  <details>
  <summary><h3>C. Notasi Peristiwa Gabungan pada Pasangan (X, Y)</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca menulis koma sebagai pengganti tanda irisan 'dan' di dalam pernyataan peluang bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan kondisi ruang dua dimensi seperti {X + Y ≤ 2} atau {X > Y} menjadi daftar pasangan titik.</p>

  <h4>Poin bahasan</h4>
  <p>Kesetaraan P(X = x, Y = y) ≡ P({X = x} ∩ {Y = y}); daerah titik di bawah garis x + y = k.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P((X, Y) ∈ A) = Σ_{(x, y) ∈ A} p_{X,Y}(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai pada kisi titik atau tabel dua arah seluruh sel (x, y) yang memenuhi ketaksamaan soal, lalu jumlahkan isi sel bertanda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kisi X ∈ {0, 1, 2} dan Y ∈ {0, 1}, peristiwa {X + Y ≤ 1} terdiri atas tepat tiga sel: (0, 0), (1, 0), dan (0, 1). Latihan: daftar semua sel dalam peristiwa {X ≥ 1, Y = 1} dan {X > Y}.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup operasi himpunan dasar pada kisi dua dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan langsung untuk seluruh perhitungan Bab 2–5 dan Bab 13. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca koma pada P(X = 1, Y = 0) sebagai 'atau' (gabungan) alih-alih 'dan' (irisan).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Peluang Pasangan dari Percobaan Acak</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menyusun bobot peluang setiap titik pasangan dari ruang sampel Ω yang dikenal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun tabel peluang bersama 2 arah dari eksperimen sederhana (koin, dadu, kotak bola).</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan elemen Ω ke (x, y); pengelompokan elemen sama; pemeriksaan total peluang = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_{X,Y}(x, y) = P(X = x dan Y = y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan hasil percobaan; catat pasangan (X, Y) masing-masing; jumlahkan peluang untuk pasangan identik ke dalam sel tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kotak berisi 3 merah, 2 biru, 1 hijau yang diambil 2 bola tanpa pengembalian, jika X = merah dan Y = biru, maka pasangan (1, 1) terjadi sebanyak 3×2 = 6 cara dari C(6,2) = 15 sehingga P(1, 1) = 6/15 = 0,40. Latihan: hitung sel (2, 0), (1, 0), (0, 2), (0, 1) dan pastikan totalnya 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada percobaan berhingga sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kombinatorik rumpun 01 dengan format tabel Bab 2. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi jumlah cara dengan total kombinasi ruang sampel sehingga isi tabel bukan peluang.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Awal: Menafsirkan Tabel 3×2 Cacat Ringan dan Berat</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan tabel acuan utama yang akan dipakai konsisten sepanjang buku ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca nilai peluang gabungan, menemukan pasangan tersering (modus bersama), dan mengecek total 1,00.</p>

  <h4>Poin bahasan</h4>
  <p>Cacat ringan X ∈ {0, 1, 2} dan cacat berat Y ∈ {0, 1}; modus di (0, 0) sebesar 0,40.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p(0,0)=0,40; p(0,1)=0,10; p(1,0)=0,20; p(1,1)=0,10; p(2,0)=0,05; p(2,1)=0,15.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa keenam sel bernilai ≥ 0 dan jumlahnya 0,40 + 0,10 + 0,20 + 0,10 + 0,05 + 0,15 = 1,00.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang sebuah kotak benar-benar sempurna tanpa cacat ringan maupun berat adalah p(0, 0) = 40%, sementara peluang mengalami kedua jenis cacat sekaligus (X ≥ 1, Y = 1) adalah 0,10 + 0,15 = 25%. Latihan: hitung peluang total kotak hanya memiliki tepat 1 cacat gabungan (X + Y = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel acuan 3×2 untuk memudahkan verifikasi manual di seluruh bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi data pemersatu dari Bab 1 sampai kajian kasus Bab 18. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p(2, 1) = 0,15 adalah peluang Y = 1 saja; padahal itu peluang terjadinya X = 2 DAN Y = 1 bersamaan.</p>

  </details>

  <details>
  <summary><h3>F. Peta Jalan Buku 08 dan Batas Cakupan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum alur 18 bab dari distribusi bersama hingga kovariansi, korelasi, dan varian jumlah dua peubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi setiap bab buku ini dalam rumpun Variabel Acak Diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga blok: sebaran bersama/marjinal/bersyarat/bebas (Bab 1–5), harapan &amp; kovarians/korelasi/varian jumlah (Bab 6–11), latihan &amp; kajian kasus (Bab 12–18).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran akhir: mampu menilai ketergantungan dua variabel diskret dan menghitung risiko gabungan Var(X + Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami Bab 2–5 untuk struktur tabel dua arah, Bab 6–11 untuk aljabar momen silang, lalu uji pada Bab 12–18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Bab 15 (dua mesin produksi), pembaca akan memanfaatkan sifat Cov(X, Y) dan Var(X + Y) untuk menilai apakah fluktuasi produksi saling meredam atau saling memperkuat. Latihan: sebutkan perbedaan antara korelasi teoretis di Buku 08 dan korelasi sampel di bidang Statistika.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua variabel acak diskret; kasus kontinu bersama dibahas di rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menautkan Buku 08 ke Buku 07 (sebelum) serta rumpun 02 lanjutan. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kovarians nol selalu membuktikan dua variabel saling bebas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Fungsi massa bersama</h2></summary>

<p><em>Konteks bab:</em> Bab 2 membahas <strong>Fungsi massa bersama</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi dan Dua Syarat Wajib PMF Bersama</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan aksioma dasar p_{X,Y}(x, y) sebagai perluasan langsung PMF satu variabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah sebuah tabel atau rumus dua peubah sah sebagai fungsi massa peluang bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Nonnegativitas p_{X,Y}(x, y) ≥ 0; normalisasi ganda Σ_x Σ_y p_{X,Y}(x, y) = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_{X,Y}(x, y) = P(X = x, Y = y), dengan p_{X,Y} ≥ 0 dan Σ_x Σ_y p_{X,Y}(x, y) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada sel bernilai negatif atau > 1; jumlahkan semua baris lalu semua kolom untuk memverifikasi total = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus p(x, y) = c(x + y) untuk x ∈ {1, 2} dan y ∈ {1, 2} memberi nilai [2, 3; 3, 4]·c dengan jumlah 12c = 1 ⇒ c = 1/12. Latihan: cari konstanta c agar p(x, y) = c·x·y untuk x ∈ {1, 2}, y ∈ {1, 2, 3} menjadi PMF bersama sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua peubah diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung Bab 3 (marjinal) dan Bab 13 (latihan tabel bersama). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memastikan jumlah satu baris sama dengan 1 alih-alih jumlah seluruh sel tabel.</p>

  </details>

  <details>
  <summary><h3>B. Representasi Tabel Dua Arah vs. Rumus Aljabar</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kelebihan tabel matriks (mudah dibaca dan dijumlahkan) terhadap rumus tertutup (ringkas untuk domain besar).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi rumus p(x, y) menjadi tabel dua arah yang rapi untuk perhitungan marjinal.</p>

  <h4>Poin bahasan</h4>
  <p>Penempatan sumbu X (baris) dan Y (kolom); pengisian angka 0 pada sel di luar support.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sel (i, j) menyimpan nilai p_{X,Y}(x_i, y_j).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kisi kosong baris × kolom; evaluasi rumus di tiap sel; tandai sel yang mustahil dengan angka 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p(x, y) = (x + y)/12 pada {1, 2} × {1, 2}, tabelnya adalah baris x=1: [2/12, 3/12] dan baris x=2: [3/12, 4/12]. Latihan: ubah p(x, y) = c(x + y) dengan syarat 1 ≤ x ≤ y ≤ 2 menjadi tabel segitiga.</p>

  <h4>Batas Cakupan</h4>
  <p>Paling nyaman untuk domain kecil hingga 5×5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tata letak baku bagi Tabel Bersama Lengkap Bab 17. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat domain segitiga seperti y ≤ x lalu ikut mengisi sel yang tidak valid.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung Peluang Wilayah pada Tabel Bersama</h3></summary>

  <p><strong>Catatan:</strong> Melatih penjumlahan tepat sel-sel yang berada di dalam suatu daerah kejadian A ⊂ ℝ².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(X + Y = k), P(X ≤ Y), dan P(X·Y > 0) langsung dari tabel bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Seleksi sel berdasar syarat aljabar; aturan komplemen untuk wilayah luas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P((X, Y) ∈ A) = Σ_{(x, y) ∈ A} p_{X,Y}(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arsir atau lingkari sel yang memenuhi syarat di tabel; tulis eksplisit nilai tiap sel sebelum menjumlahkannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan (p(0,0)=0,40; p(0,1)=0,10; p(1,0)=0,20; p(1,1)=0,10; p(2,0)=0,05; p(2,1)=0,15), P(X > Y) adalah sel (1,0), (2,0), dan (2,1) = 0,20 + 0,05 + 0,15 = 0,40. Latihan: hitung P(X + Y ≥ 2) memakai aturan komplemen.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjumlahan diskret berhingga pada kisi 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan membaca syarat gabungan sebelum masuk ke sebaran bersyarat Bab 4. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu sel diagonal seperti (1, 1) saat membedakan X ≤ Y dan X < Y.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan Konstanta Normalisasi pada Domain Tak Persegi</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kehati-hatian batas jumlah ganda ketika batas atas y bergantung pada nilai x.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung c dari Σ_x Σ_{y ≤ x} c·g(x, y) = 1 secara akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Indeks dalam y yang bergantung pada indeks luar x; penulisan urutan penjumlahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_{x=1}^n Σ_{y=1}^x c · g(x, y) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan penjumlahan bagian dalam untuk tiap nilai x secara terpisah agar tidak ada suku yang salah ikut dihitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p(x, y) = c·x pada 1 ≤ y ≤ x ≤ 3: x=1 memberi 1(1)=1; x=2 memberi 2(2)=4; x=3 memberi 3(3)=9; total = 14c = 1 ⇒ c = 1/14. Latihan: cari c untuk p(x, y) = c·(x − y + 1) pada 1 ≤ y ≤ x ≤ 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas jumlah sederhana berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah jebakan batas pada soal uji kebebasan Bab 5. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh persegi 3×3 alih-alih segitiga 1 ≤ y ≤ x ≤ 3.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi Sebaran Kumulatif Bersama F_{X,Y}(x, y) (Sekilas)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan konsep F_{X,Y}(x, y) = P(X ≤ x, Y ≤ y) sebagai sudut pandang akumulatif dari pojok kiri bawah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung F_{X,Y}(x, y) pada titik uji tertentu dari tabel PMF bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah seluruh sel di sebelah kiri-bawah titik (x, y); rumus selang persegi panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F_{X,Y}(x, y) = Σ_{s ≤ x} Σ_{t ≤ y} p_{X,Y}(s, t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik batas vertikal di x dan mendatar di y; jumlahkan semua sel yang berada di kuadran kiri bawah termasuk garis batasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, F(1, 0) = p(0,0) + p(1,0) = 0,40 + 0,20 = 0,60; sedangkan F(1, 1) = 0,40 + 0,10 + 0,20 + 0,10 = 0,80. Latihan: hitung F(2, 0) dan cek bahwa F(2, 1) = 1,00.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan ringan tanpa rumus inversi inklusi-eksklusi panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menyiapkan ekstraksi baris/kolom pada Bab 3. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira P(a < X ≤ b, c < Y ≤ d) sama dengan F(b, d) − F(a, c) (lupa menambahkan kembali F(a, c) setelah mengurangkan dua persegi panjang).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sebaran marjinal</h2></summary>

<p><em>Konteks bab:</em> Bab 3 membahas <strong>Sebaran marjinal</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Mengekstrak PMF Marjinal p_X(x) dan p_Y(y)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan asal istilah 'marjinal': hasil penjumlahan baris dan kolom yang diletakkan di margin (tepi) tabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sebaran marjinal X dan Y dari tabel bersama serta memverifikasi masing-masing berjumlah 1.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah mendatar per baris untuk p_X(x); jumlah menurun per kolom untuk p_Y(y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_X(x) = Σ_y p_{X,Y}(x, y); p_Y(y) = Σ_x p_{X,Y}(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom 'Total Baris' di kanan untuk p_X(x) dan baris 'Total Kolom' di bawah untuk p_Y(y); periksa sudut kanan bawah tepat 1,00.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan: p_X(0) = 0,50, p_X(1) = 0,30, p_X(2) = 0,20 (total 1,00); p_Y(0) = 0,65, p_Y(1) = 0,35 (total 1,00). Latihan: hitung marjinal p_X dan p_Y untuk p(x, y) = (x + y)/12 pada {1, 2} × {1, 2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk semua tabel bersama diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan wajib Bab 4 (bersyarat), Bab 5 (kebebasan), dan Bab 6–8 (momen). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara baris dan kolom sehingga menuliskan p_Y pada label p_X.</p>

  </details>

  <details>
  <summary><h3>B. Marjinal pada Rumus Berdomain Tak Persegi</h3></summary>

  <p><strong>Catatan:</strong> Melatih kehati-hatian batas penjumlahan ketika nilai y yang mungkin bergantung pada x.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup p_X(x) dan p_Y(y) pada domain segitiga seperti 1 ≤ y ≤ x ≤ n.</p>

  <h4>Poin bahasan</h4>
  <p>Penyesuaian batas atas/bawah penjumlahan terhadap variabel yang dibuang (summed out).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada 1 ≤ y ≤ x ≤ 3: untuk x tetap, y berjalan 1..x; untuk y tetap, x berjalan y..3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan himpunan y yang valid untuk tiap nilai x tertentu sebelum menjumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p(x, y) = x/14 pada 1 ≤ y ≤ x ≤ 3, p_X(x) = Σ_{y=1}^x (x/14) = x²/14 (jadi 1/14, 4/14, 9/14). Untuk p_Y(y), y=1 menjumlah x=1..3 memberi 6/14; y=2 memberi 5/14; y=3 memberi 3/14 (total 14/14 = 1). Latihan: verifikasi p_X dan p_Y untuk 1 ≤ x ≤ y ≤ 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan batas indeks diskret berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan saat menentukan kebebasan di Bab 5. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai batas tetap y = 1..3 saat menghitung p_X(1) sehingga melanggar syarat y ≤ x.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Marjinal Menghilangkan Informasi Ketergantungan?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dua tabel bersama yang sangat berbeda dapat memiliki sebaran marjinal yang persis sama!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun contoh tandingan dua tabel berbeda yang menghasilkan p_X dan p_Y identik.</p>

  <h4>Poin bahasan</h4>
  <p>Banyak-ke-satu (many-to-one) pemetaan dari bersama ke marjinal; hilangnya struktur korelasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua tabel p₁ ≠ p₂ dapat memenuhi Σ_y p₁ = Σ_y p₂ dan Σ_x p₁ = Σ_x p₂.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan total baris dan kolom lalu geser bobot ε dari diagonal utama ke diagonal samping (+ε, −ε).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk koin adil ganda (p_X = [0,5; 0,5], p_Y = [0,5; 0,5]), baik tabel independen [0,25, 0,25; 0,25, 0,25] maupun tabel identik sempurna [0,5, 0; 0, 0,5] menghasilkan marjinal yang persis sama! Latihan: susun satu tabel ketiga dengan korelasi negatif sempurna yang tetap bermarjinal [0,5; 0,5].</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan konseptual penting bagi analisis data multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali motivasi Bab 1A dan menjadi jembatan ke kovarians Bab 8. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba 'merekonstruksi' tabel bersama hanya dari sebaran marjinal tanpa asumsi tambahan.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung E[X], E[Y], Var(X), dan Var(Y) dari Marjinal</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan sebaran marjinal dengan seluruh alat ukur Buku 07.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak rata-rata dan varian masing-masing variabel setelah memperoleh kolom/baris marjinal.</p>

  <h4>Poin bahasan</h4>
  <p>Reduksi langsung ke kasus univariat Buku 07.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = Σ_x x p_X(x); Var(X) = Σ_x x² p_X(x) − (E[X])².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah marginal ditemukan, salin pasangan (x, p_X(x)) dan (y, p_Y(y)) ke dua tabel kecil lalu terapkan prosedur Buku 07.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari marjinal cacat acuan, E[X] = 0(0,50)+1(0,30)+2(0,20) = 0,70 dan E[X²] = 0,30 + 0,80 = 1,10 ⇒ Var(X) = 1,10 − 0,49 = 0,61. Untuk Y: E[Y] = 0,35 dan Var(Y) = 0,35(0,65) = 0,2275. Latihan: hitung SD(X) dan SD(Y).</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah standar menuju perhitungan kovarians dan korelasi di Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung langsung antara Buku 07 dan Bab 8 Buku 08. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung E[X] dengan lupa menjumlahkan peluang sepanjang kolom Y terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Verifikasi Silang Baris dan Kolom</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan cek cepat 5 detik memastikan marjinal bebas salah hitung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan jumlah p_X sama dengan jumlah p_Y sama dengan 1,00 dan setiap marjinal ≥ nilai sel di baris/kolomnya.</p>

  <h4>Poin bahasan</h4>
  <p>Invariansi Σ p_X = Σ p_Y = 1; ketaksamaan p_X(x) ≥ p_{X,Y}(x, y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada sel melebihi jumlah barisnya sendiri, terjadi salah salin angka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa total sudut kanan bawah dari dua arah: jumlah dari kanan (baris) dan jumlah dari bawah (kolom).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila jumlah p_X = 0,95 sedangkan jumlah p_Y = 1,00, segera periksa kembali penjumlahan baris X karena ada sel yang terlewat. Latihan: audit sebuah tabel 3×2 fiktif dengan sel bernilai 0,25 tetapi marjinal baris 0,20.</p>

  <h4>Batas Cakupan</h4>
  <p>Protokol cek praktis sebelum melangkah ke Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka sebaran bersyarat Bab 4. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewati pengecekan sudut kanan bawah sehingga galat terbawa sampai akhir perhitungan kovarians.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sebaran bersyarat dari tabel</h2></summary>

<p><em>Konteks bab:</em> Bab 4 membahas <strong>Sebaran bersyarat dari tabel</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi PMF Bersyarat p_{X|Y}(x | y) dan p_{Y|X}(y | x)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan cara membaca satu baris atau satu kolom saja lalu menormalisasinya agar kembali berjumlah 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung distribusi bersyarat X diketahui Y = y dan Y diketahui X = x dari tabel bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Irisan dibagi marjinal; syarat penyebut p_Y(y) > 0; sifat sah sebagai PMF satu variabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_{X|Y}(x | y) = p_{X,Y}(x, y) / p_Y(y) (selama p_Y(y) > 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci kolom Y = y yang ditanyakan; bagi setiap sel di kolom itu dengan total kolom p_Y(y); periksa jumlahnya tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, saat diketahui kotak memiliki cacat berat Y = 1 (total kolom 0,35), peluang cacat ringan X menjadi: p(0|1) = 0,10/0,35 ≈ 28,6%; p(1|1) = 0,10/0,35 ≈ 28,6%; p(2|1) = 0,15/0,35 ≈ 42,9% (total 100%). Latihan: hitung distribusi bersyarat p_{Y|X}(y | X = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup syarat diskret bernilai tepat y dengan p_Y(y) > 0.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan peluang bersyarat rumpun 01 (Buku 04) ke tabel distribusi lengkap. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi sel p_{X,Y}(x, y) dengan marjinal p_X(x) saat yang diketahui adalah Y = y.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan Distribusi Bersyarat vs. Marjinal</h3></summary>

  <p><strong>Catatan:</strong> Melatih mata melihat tanda awal ketergantungan: apakah profil persentase kolom berubah-ubah saat nilai Y berganti?</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyandingkan p_{X|Y}(·|0), p_{X|Y}(·|1), dan p_X(·) untuk mendeteksi hubungan X dan Y.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan profil antar kolom = tanda ketergantungan; kesamaan seluruh kolom = tanda kebebasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X dan Y bebas ⇔ p_{X|Y}(x | y) = p_X(x) untuk semua x, y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun semua distribusi bersyarat berdampingan dalam persentase; amati apakah nilai terbesar bergeser saat syarat berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, saat Y = 0, peluang X = 0 adalah 0,40/0,65 ≈ 61,5%; namun saat Y = 1, peluang X = 0 anjlok ke 28,6% sementara X = 2 melonjak dari 7,7% ke 42,9%! Ini bukti visual kuat adanya hubungan positif. Latihan: bandingkan kedua kolom p_{X|Y} untuk tabel koin adil ganda.</p>

  <h4>Batas Cakupan</h4>
  <p>Deteksi pola sebelum uji kebebasan formal Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi langsung bagi Bab 5 (peubah saling bebas) dan Bab 16 (menaksir arah hubungan). Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka peluang mentah antar kolom yang berbeda totalnya tanpa menormalisasi dulu.</p>

  </details>

  <details>
  <summary><h3>C. Nilai Harapan Bersyarat E[X | Y = y]</h3></summary>

  <p><strong>Catatan:</strong> Menghitung rata-rata X ketika nilai Y dikunci pada satu angka tertentu sebagai fungsi dari y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi E[X | Y = y] untuk setiap y ∈ S_Y dan melihat tren naik atau turunnya.</p>

  <h4>Poin bahasan</h4>
  <p>Penggantian p_X(x) dengan p_{X|Y}(x|y) pada rumus rata-rata Buku 07.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X | Y = y] = Σ_x x · p_{X|Y}(x | y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memperoleh PMF bersyarat kolom Y = y, kalikan tiap nilai x dengan peluang bersyaratnya lalu jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan: E[X | Y = 0] = (0×0,40 + 1×0,20 + 2×0,05)/0,65 = 0,30/0,65 ≈ 0,462; sedangkan E[X | Y = 1] = (0×0,10 + 1×0,10 + 2×0,15)/0,35 = 0,40/0,35 ≈ 1,143. Saat cacat berat muncul, rata-rata cacat ringan melonjak lebih dari 2×! Latihan: hitung E[Y | X = 0], E[Y | X = 1], dan E[Y | X = 2].</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar intuitif regresi diskret; pembahasan penuh regresi di cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk hukum ekspektasi total di subbab D. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan p_Y(y) sehingga menghitung rata-rata parsial yang jauh terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Hukum Ekspektasi Total (Tower Property) Versi Tabel</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa rata-rata berbobot dari semua harapan bersyarat E[X | Y = y] selalu memulihkan rata-rata total E[X]!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi E[X] = Σ_y E[X | Y = y] · p_Y(y) sebagai cek silang perhitungan tabel.</p>

  <h4>Poin bahasan</h4>
  <p>Rata-rata dari rata-rata bersyarat; sifat dekomposisi yang sangat berguna pada soal bertingkat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = Σ_y E[X | Y = y] · p_Y(y) = E[E[X | Y]].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan setiap E[X | Y = y] dengan bobot marjinal p_Y(y); jumlahkan untuk seluruh y; pastikan tepat sama dengan E[X].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, 0,4615 × 0,65 + 1,1429 × 0,35 = 0,30 + 0,40 = 0,70 — tepat sama dengan E[X] marjinal di Bab 3D! Latihan: verifikasi E[Y] = 0,35 memakai E[Y | X = x] dan p_X(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Versi diskret berhingga dari Tower Property.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan validasi silang kuat antara Bab 3 dan Bab 4. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata polos dari E[X|Y=0] dan E[X|Y=1] tanpa pembobotan p_Y(y).</p>

  </details>

  <details>
  <summary><h3>E. Rekonstruksi Tabel Bersama dari Marjinal dan Bersyarat</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan arah balik: jika kita tahu p_Y(y) dan seluruh p_{X|Y}(x|y), kita dapat membangun ulang seluruh tabel bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan perkalian p_{X,Y}(x, y) = p_{X|Y}(x|y) · p_Y(y) untuk mengisi sel tabel.</p>

  <h4>Poin bahasan</h4>
  <p>Padanan tabel dua arah dari pohon peluang dua tahap (Buku 05–06).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_{X,Y}(x, y) = p_{X|Y}(x | y) · p_Y(y) = p_{Y|X}(y | x) · p_X(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan setiap kolom peluang bersyarat dengan bobot marjinal kolomnya untuk memperoleh isi sel asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila p_Y(1) = 0,30 dan diketahui p_{X|Y}(x | 1) = [0,2; 0,5; 0,3], maka sel kolom Y = 1 langsung terisi [0,06; 0,15; 0,09]. Latihan: lengkapi kolom Y = 0 jika p_{X|Y}(x | 0) = [0,6; 0,3; 0,1].</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4 sebelum uji kebebasan formal Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung struktur tabel bersama dengan aturan perkalian rumpun 01. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan p_{X|Y}(x|y) dengan p_X(x) alih-alih p_Y(y).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Peubah saling bebas</h2></summary>

<p><em>Konteks bab:</em> Bab 5 membahas <strong>Peubah saling bebas</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi Kebebasan Dua Peubah Acak Diskrit</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan syarat matematis tepat bahwa mengetahui nilai satu variabel tidak mengubah distribusi variabel lainnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah X dan Y saling bebas melalui uji hasil kali marjinal p_{X,Y}(x, y) = p_X(x) p_Y(y).</p>

  <h4>Poin bahasan</h4>
  <p>Kesamaan p_{X,Y}(x, y) = p_X(x)p_Y(y) untuk SELURUH pasangan (x, y) (bukan hanya satu sel!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X ⊥ Y ⇔ p_{X,Y}(x, y) = p_X(x) · p_Y(y) untuk semua x ∈ S_X, y ∈ S_Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua marjinal p_X dan p_Y; uji sel demi sel apakah isi tabel sama dengan hasil kali marjinalnya; satu sel gagal sudah cukup untuk menyatakan bergantung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, p(0, 0) = 0,40 sedangkan p_X(0)p_Y(0) = 0,50 × 0,65 = 0,325 ≠ 0,40 ⇒ X dan Y TIDAK saling bebas (bergantung). Latihan: uji kebebasan pada p(x, y) = [0,24, 0,16; 0,36, 0,24] (semua 4 sel cocok → bebas!).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua variabel diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat kunci bagi E[XY] = E[X]E[Y] (Bab 7) dan Var(X+Y) = Var(X)+Var(Y) (Bab 10). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan uji kebebasan setelah hanya satu sel kebetulan cocok, padahal sel lain melanggar.</p>

  </details>

  <details>
  <summary><h3>B. Uji Cepat Support Tak Persegi (Langsung Bergantung!)</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan jalan pintas super cepat: jika ada sel bernilai 0 padahal kedua marjinalnya positif, keduanya pasti bergantung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan ketergantungan dalam satu detik hanya dengan melihat bentuk support segitiga atau berlubang.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat perlu kebebasan: support bersama harus berupa persegi panjang penuh S_X × S_Y.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada (x, y) dengan p_X(x) > 0, p_Y(y) > 0, tetapi p_{X,Y}(x, y) = 0, maka X dan Y pasti bergantung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari apakah ada angka 0 di dalam tabel yang baris dan kolomnya tidak seluruhnya 0; jika ada, langsung jawab 'tidak bebas'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada domain segitiga 1 ≤ y ≤ x ≤ 3, sel (1, 3) bernilai 0 padahal p_X(1) > 0 dan p_Y(3) > 0; maka tanpa perlu mengalikan apa pun langsung pasti bergantung! Latihan: periksa apakah dua peubah dengan support {(0,1), (1,0), (0,0)} mungkin saling bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat perlu tetapi bukan syarat cukup (tabel persegi penuh masih bisa bergantung seperti tabel cacat acuan).</p>

  <h4>Keterkaitan</h4>
  <p>Menghemat waktu pada latihan Bab 13 dan daftar kesalahan umum Bab 12. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tabel berbentuk persegi panjang penuh tanpa angka 0 otomatis saling bebas.</p>

  </details>

  <details>
  <summary><h3>C. Uji Faktorisasi Rumus p(x, y) = g(x) · h(y)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara tercepat menguji kebebasan ketika PMF diberikan sebagai rumus aljabar, bukan tabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan faktor fungsi x dan fungsi y pada rumus bersama bersupport persegi panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat ganda: support persegi panjang DAN rumus dapat difaktorkan menjadi perkalian g(x)h(y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X ⊥ Y ⇔ S_{X,Y} = S_X × S_Y dan p_{X,Y}(x, y) = g(x) h(y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah batas domain x dan y saling terpisah; lalu periksa apakah ekspresi rumus bisa ditulis sebagai (fungsi x saja) × (fungsi y saja).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p(x, y) = c·2^x·3^y pada x ∈ {0, 1}, y ∈ {0, 1, 2} langsung saling bebas karena support persegi dan dapat difaktorkan. Sebaliknya p(x, y) = (x + y)/12 pada {1, 2}² tidak dapat difaktorkan (ada tanda '+') sehingga bergantung. Latihan: uji p(x, y) = c·x·y pada 1 ≤ y ≤ x ≤ 3 (gagal syarat support!).</p>

  <h4>Batas Cakupan</h4>
  <p>Trik aljabar sangat kuat untuk distribusi besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan Bab 2D dan Bab 5A. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan p(x, y) = c·x·y bebas hanya karena tampak terfaktor, sambil melupakan support segitiganya.</p>

  </details>

  <details>
  <summary><h3>D. Konsekuensi Kebebasan bagi Transformasi Fungsi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa jika X dan Y bebas, maka g(X) dan h(Y) juga selalu bebas (misal X² dan 2^Y).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan kebebasan fungsi dari dua peubah bebas untuk menghitung peluang dan harapan produk dengan mudah.</p>

  <h4>Poin bahasan</h4>
  <p>P(X ∈ A, Y ∈ B) = P(X ∈ A)P(Y ∈ B); E[g(X)h(Y)] = E[g(X)]E[h(Y)].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ⊥ Y, maka g(X) ⊥ h(Y) untuk sembarang fungsi g dan h.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan dulu X dan Y bebas; setelah itu bebas memisahkan perkalian ke masing-masing variabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dua dadu adil bebas X dan Y, langsung berlaku E[X²·Y] = E[X²]·E[Y] = (91/6)×3,5 ≈ 53,08 tanpa membangun tabel 36 sel! Latihan: hitung P(X ≥ 4, Y ≤ 2) untuk dua dadu adil bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat dasar yang sangat mempercepat perhitungan Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan langsung fondasi Bab 7 (harapan hasil kali peubah). Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai E[X²·Y] = E[X²]·E[Y] pada kasus tanpa pengembalian yang tidak saling bebas.</p>

  </details>

  <details>
  <summary><h3>E. Membangun Tabel Independen Pembanding</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara membangun tabel harapan independen e_{ij} = p_X(x_i)p_Y(y_j) untuk membandingkan penyimpangan tabel nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel pembanding bebas dari marjinal tabel cacat acuan dan membaca sel mana yang kelebihan/kekurangan.</p>

  <h4>Poin bahasan</h4>
  <p>Selisih δ_{ij} = p_{ij} − p_X(x_i)p_Y(y_j); hubungan jumlah selisih = 0 di tiap baris/kolom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika δ_{ij} > 0 di pojok kiri-atas dan kanan-bawah, kedua variabel cenderung naik bersama (asosiasi positif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan marjinal baris dan kolom untuk mengisi tiap sel pembanding; kurangkan dari tabel asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, tabel bebasnya adalah baris 0: [0,325; 0,175], baris 1: [0,195; 0,105], baris 2: [0,130; 0,070]. Selisih (asli − bebas) di (0,0) = +0,075 dan di (2,1) = +0,080; keduanya melonjak di diagonal naik! Latihan: periksa apakah jumlah selisih pada tiap baris bernilai tepat 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar intuitif menuju uji independensi chi-kuadrat di bidang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok struktur tabel (Bab 1–5) dan membuka blok momen gabungan (Bab 6–11). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selisih kecil di satu sel membuktikan independensi tanpa memeriksa seluruh sel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Harapan jumlah peubah</h2></summary>

<p><em>Konteks bab:</em> Bab 6 membahas <strong>Harapan jumlah peubah</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Bukti Langsung E[X + Y] = E[X] + E[Y] dari Tabel Bersama</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara tegas dari penjumlahan ganda mengapa kelinieran harapan tidak menuntut kebebasan X dan Y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan identitas E[X + Y] = E[X] + E[Y] memakai definisi marjinal Bab 3A.</p>

  <h4>Poin bahasan</h4>
  <p>LOTUS dua variabel E[g(X, Y)] = Σ_x Σ_y g(x, y) p_{X,Y}(x, y); pemisahan penjumlahan ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X + Y] = Σ_x x (Σ_y p_{X,Y}) + Σ_y y (Σ_x p_{X,Y}) = E[X] + E[Y].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pada tabel cacat acuan dengan dua cara: (1) hitung E[X + Y] langsung per sel; (2) jumlahkan E[X] + E[Y].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, langsung dari sel: 0(0,40) + 1(0,10+0,20) + 2(0,10+0,05) + 3(0,15) = 0 + 0,30 + 0,30 + 0,45 = 1,05. Dari marjinal: E[X] + E[Y] = 0,70 + 0,35 = 1,05 (identik!). Latihan: verifikasi pula E[X − Y] = 0,70 − 0,35 = 0,35.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap yang sebelumnya ditunda di Buku 07 Bab 8B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara tuntas Buku 07 Bab 8B dengan tabel bersama Buku 08. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak memakai E[X + Y] = E[X] + E[Y] pada tabel cacat acuan hanya karena X dan Y tidak bebas.</p>

  </details>

  <details>
  <summary><h3>B. Harapan Kombinasi Linier E[aX + bY + c]</h3></summary>

  <p><strong>Catatan:</strong> Memperluas sifat kelinieran ke fungsi biaya atau skor gabungan dari dua variabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[aX + bY + c] secara instan dari E[X] dan E[Y] tanpa membangun tabel baru.</p>

  <h4>Poin bahasan</h4>
  <p>Model biaya total cacat ringan (a) + cacat berat (b) + biaya tetap (c).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[aX + bY + c] = a E[X] + b E[Y] + c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[X] dan E[Y] dari marjinal; kalikan dengan bobot biaya masing-masing; tambahkan konstanta c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila satu cacat ringan memakan biaya perbaikan Rp20 ribu dan satu cacat berat Rp100 ribu dengan biaya inspeksi tetap Rp5 ribu/kotak, maka biaya harapan per kotak adalah 20(0,70) + 100(0,35) + 5 = Rp54 ribu. Latihan: hitung E[2X − 3Y + 10] pada tabel acuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku umum tanpa syarat kebebasan.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna pada studi kasus Bab 15 dan Bab 18. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari PMF variabel baru Z = aX + bY terlebih dahulu ketika soal hanya menanyakan rata-ratanya.</p>

  </details>

  <details>
  <summary><h3>C. LOTUS Dua Variabel untuk Fungsi Tak Linier</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menghitung E[g(X, Y)] seperti E[max(X, Y)] atau E[|X − Y|] langsung dari tabel bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung harapan fungsi dua variabel nonlinier baris demi baris.</p>

  <h4>Poin bahasan</h4>
  <p>E[g(X, Y)] = Σ_x Σ_y g(x, y) p_{X,Y}(x, y); contoh maksimum, minimum, dan selisih mutlak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi tak linier g, E[g(X, Y)] tidak dapat dipisahkan menjadi g(E[X], E[Y]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi g(x, y) di setiap sel aktif tabel bersama; kalikan dengan p_{X,Y}(x, y); jumlahkan seluruh sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, hitung E[max(X, Y)]: (0,0)→0×0,40; (0,1)→1×0,10; (1,0)→1×0,20; (1,1)→1×0,10; (2,0)→2×0,05; (2,1)→2×0,15. Jumlah = 0 + 0,10 + 0,20 + 0,10 + 0,10 + 0,30 = 0,80. Latihan: hitung E[|X − Y|] dari tabel yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyiapkan metode langsung bagi perhitungan E[XY] di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas LOTUS satu variabel Buku 07 Bab 6A ke dua variabel. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[max(X, Y)] = max(E[X], E[Y]) = 0,70 (salah; nilai benarnya 0,80).</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Harapan Jumlah vs. Jumlah Dua Dadu Bergantung</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa E[X + Y] tetap sama meskipun hubungan antara X dan Y berubah total.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan E[X + Y] pada tiga tabel berbeda (bebas, positif, negatif) dengan marjinal identik.</p>

  <h4>Poin bahasan</h4>
  <p>Invariansi E[X + Y] terhadap korelasi (berbeda tajam dari Var(X + Y) yang sangat bergantung pada korelasi!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua tabel dengan p_X = [0,5; 0,5] dan p_Y = [0,5; 0,5], E[X + Y] selalu 1,0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[X + Y] pada tabel bebas, positif sempurna, dan negatif sempurna untuk melihat kesamaan rata-ratanya dan perbedaan sebarannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X, Y ∈ {0, 1} sama mungkin: saat Y = X, Z = X + Y ∈ {0, 2} (rata-rata 1, varian 1); saat Y = 1 − X, Z = 1 pasti (rata-rata 1, varian 0). Latihan: sebutkan mengapa varian berbeda padahal rata-ratanya sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan perbandingan tajam menuju Bab 8 dan Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan motivasi kuat mengapa kita memerlukan ukuran kovariansi. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[X + Y] ikut membesar saat korelasi antara X dan Y makin positif.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Praktis Evaluasi Harapan Bersama</h3></summary>

  <p><strong>Catatan:</strong> Merangkum strategi memilih cara tercepat menghitung harapan dari tabel bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara penjumlahan marjinal (untuk linier) dan LOTUS penuh (untuk nonlinier).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan dua jalur: linier → cukup pakai marjinal; nonlinier → wajib pakai sel tabel bersama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g(X, Y) = aX + bY + c, gunakan E[X], E[Y] marjinal; selain itu gunakan ΣΣ g(x, y) p(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi bentuk fungsi g(X, Y) terlebih dahulu sebelum mulai menjumlahkan sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk E[3X + 4Y] cukup pakai 3(0,70) + 4(0,35) = 3,50; untuk E[XY] wajib masuk ke Bab 7 memakai seluruh sel tabel. Latihan: klasifikasikan 4 fungsi (2X − Y, X², X·Y, min(X, Y)) ke jalur marjinal vs. jalur penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 6 sebelum fokus pada perkalian E[XY] di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan langsung mengantar Bab 7 (harapan hasil kali peubah). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan jalur cepat marjinal untuk ekspresi perkalian X·Y ketika X dan Y tidak bebas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Harapan hasil kali peubah</h2></summary>

<p><em>Konteks bab:</em> Bab 7 membahas <strong>Harapan hasil kali peubah</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Menghitung E[XY] Langsung dari Tabel Bersama</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa kita hanya perlu memperhatikan sel dengan x ≠ 0 dan y ≠ 0 saat menghitung E[XY].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung momen silang E[XY] = Σ_x Σ_y x·y·p_{X,Y}(x, y) secara cepat dan akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat penyerap nol (sel dengan x = 0 atau y = 0 memberi kontribusi 0); definisi momen silang pertama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[XY] = Σ_x Σ_y x · y · p_{X,Y}(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coret sementara seluruh baris x = 0 dan kolom y = 0; kalikan x·y·p(x, y) hanya pada sel yang tersisa lalu jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, hanya dua sel yang x ≠ 0 dan y ≠ 0: (1, 1) memberi 1×1×0,10 = 0,10 dan (2, 1) memberi 2×1×0,15 = 0,30. Jadi E[XY] = 0,40! Bandingkan dengan E[X]E[Y] = 0,70 × 0,35 = 0,245 (selisih positif +0,155!). Latihan: hitung E[XY] untuk p(x, y) = (x + y)/12 pada {1, 2} × {1, 2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi dasar langsung dari tabel dua arah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan baku utama rumus cepat kovariansi di Bab 8B. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung E[XY] dengan mengalikan E[X] dan E[Y] tanpa menguji apakah X dan Y saling bebas.</p>

  </details>

  <details>
  <summary><h3>B. Kapan E[XY] = E[X]·E[Y] Berlaku?</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara tegas bahwa kebebasan X ⊥ Y menjamin E[XY] = E[X]E[Y] (dan juga memperingatkan bahwa arah sebaliknya tidak selalu benar).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan implikasi satu arah: 'Bebas ⇒ E[XY] = E[X]E[Y]' vs. 'E[XY] = E[X]E[Y] ⇏ Bebas'.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti faktorisasi penjumlahan ganda saat p(x, y) = p_X(x)p_Y(y); contoh tandingan tak bebas tapi E[XY] = E[X]E[Y].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X ⊥ Y ⇒ E[XY] = E[X] · E[Y]; kebalikannya tidak berlaku umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila soal menyatakan X dan Y bebas, langsung kalikan E[X]E[Y]; bila tidak dinyatakan bebas, hitung E[XY] dari tabel penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tandingan klasik: X ∈ {−1, 0, 1} sama mungkin (peluang 1/3) dan Y = X² ∈ {0, 1}. Jelas Y ditentukan penuh oleh X (bergantung kuat!). Namun E[X] = 0 sehingga E[X]E[Y] = 0, dan E[XY] = E[X³] = (−1 + 0 + 1)/3 = 0! Latihan: periksa kebebasan X dan Y pada contoh tandingan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Salah satu teorema batas terpenting di seluruh kursus probabilitas dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tajam perbedaan antara tak berkorelasi dan saling bebas di Bab 8–9. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua variabel pasti saling bebas begitu menemukan E[XY] = E[X]E[Y].</p>

  </details>

  <details>
  <summary><h3>C. Mengukur Penyimpangan E[XY] − E[X]E[Y]</h3></summary>

  <p><strong>Catatan:</strong> Membangun jembatan intuitif langsung menuju definisi kovariansi: selisih antara produk rata-rata bersama dan produk rata-rata terpisah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan tanda selisih D = E[XY] − E[X]E[Y].</p>

  <h4>Poin bahasan</h4>
  <p>D > 0 (cenderung sama-sama besar/kecil); D < 0 (satu besar saat satu kecil); D = 0 (tidak berkorelasi linier).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[XY] − E[X]E[Y] = E[(X − μ_X)(Y − μ_Y)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[XY] dan E[X]E[Y]; kurangkan keduanya; perhatikan bahwa tanda positif pada cacat acuan mengonfirmasi tren positif di Bab 4B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, E[XY] − E[X]E[Y] = 0,40 − 0,245 = +0,155 > 0. Ini persis mengonfirmasi temuan Bab 4B bahwa saat Y = 1, rata-rata X melonjak dari 0,46 ke 1,14. Latihan: hitung selisih tersebut pada tabel independen [0,24, 0,16; 0,36, 0,24] (hasil tepat 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Persiapan langsung menuju definisi formal kovariansi di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan Bab 7 langsung ke Bab 8 (Kovariansi). Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira besarnya angka +0,155 sendiri sudah bisa dibandingkan antar satuan berbeda (perlu normalisasi korelasi Bab 9).</p>

  </details>

  <details>
  <summary><h3>D. Contoh Momen Silang Orde Tinggi: E[X²Y]</h3></summary>

  <p><strong>Catatan:</strong> Melatih evaluasi singkat momen silang umum untuk memantapkan penggunaan LOTUS dua variabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[X²Y] atau E[X(Y − 1)] langsung dari sel tabel bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Perluasan langsung LOTUS dua peubah; penyederhanaan dengan mencoret sel bernilai 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X²Y] = Σ_x Σ_y x² · y · p_{X,Y}(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih hanya sel dengan x ≠ 0 dan y ≠ 0; hitung x²·y·p(x, y) lalu jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, sel (1, 1) memberi 1²×1×0,10 = 0,10 dan sel (2, 1) memberi 2²×1×0,15 = 0,60; jadi E[X²Y] = 0,70. Latihan: hitung E[XY²] (karena Y ∈ {0, 1}, Y² = Y sehingga tetap 0,40!).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan singkat tanpa teori momen gabungan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek komputasi perkalian peubah sebelum definisi formal kovariansi. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan E[X²Y] = (E[X])²E[Y] saat X dan Y tidak bebas.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Peran Momen Silang dalam Teori Dua Peubah</h3></summary>

  <p><strong>Catatan:</strong> Menyimpulkan mengapa E[XY] adalah satu-satunya angka tambahan yang diperlukan di luar marjinal untuk menghitung kovariansi dan Var(X + Y).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendaftar 5 angka dasar (E[X], E[Y], E[X²], E[Y²], E[XY]) yang membuka seluruh ukuran asosiasi linier.</p>

  <h4>Poin bahasan</h4>
  <p>Paket 5 momen dasar sebagai tulang punggung Bab 8–10.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelima momen dasar: μ_X, μ_Y, E[X²], E[Y²], dan E[XY].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kelima angka tersebut pada satu lembar kerja untuk langsung menyelesaikan Cov, ρ, Var(X + Y), dan Var(X − Y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tabel cacat acuan, paket 5 angkanya adalah (0,70; 0,35; 1,10; 0,35; 0,40). Dari sini langsung keluar Var(X)=0,61, Var(Y)=0,2275, dan Cov=0,155. Latihan: tuliskan paket 5 angka untuk tabel p(x, y) = (x + y)/12 pada {1, 2}².</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7 dan menyiapkan seluruh bahan untuk Bab 8–10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3–7 langsung ke Bab 8 (Kovariansi). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang seluruh tabel dari nol untuk tiap pertanyaan berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kovariansi</h2></summary>

<p><em>Konteks bab:</em> Bab 8 membahas <strong>Kovariansi</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi Kovariansi sebagai Rata-rata Produk Simpangan</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan Cov(X, Y) secara geometris melalui empat kuadran di sekitar titik pusat (μ_X, μ_Y).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Cov(X, Y) memakai definisi dasar E[(X − μ_X)(Y − μ_Y)] dan menafsirkan tandanya.</p>

  <h4>Poin bahasan</h4>
  <p>Kuadran I &amp; III memberi tanda positif (bergerak searah); Kuadran II &amp; IV memberi tanda negatif (bergerak berlawanan arah).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(X, Y) = E[(X − μ_X)(Y − μ_Y)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung deviasi (x − μ_X) dan (y − μ_Y) untuk tiap sel; kalikan keduanya dengan p_{X,Y}(x, y); jumlahkan seluruh sel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan (μ_X = 0,70, μ_Y = 0,35), sel (0, 0) memberi (−0,70)(−0,35)(0,40) = +0,098 dan sel (2, 1) memberi (+1,30)(+0,65)(0,15) = +0,12675; jumlah keenam sel tepat +0,155. Latihan: buktikan bahwa Cov(X, X) = Var(X).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengukur hubungan linier saja; tidak mendeteksi pola lengkung simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung Bab 7C dan menyiapkan sifat aljabar Bab 11. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Cov(X, Y) selalu bernilai di antara −1 dan +1 (itu sifat korelasi ρ, bukan kovariansi!).</p>

  </details>

  <details>
  <summary><h3>B. Rumus Komputasi Cepat Cov(X, Y) = E[XY] − E[X]E[Y]</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan identitas komputasi paling praktis yang selalu menghemat banyak langkah desimal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menggunakan Cov(X, Y) = E[XY] − μ_X μ_Y pada tabel bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Penjabaran (X − μ_X)(Y − μ_Y) dan sifat kelinieran harapan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(X, Y) = E[XY] − E[X] E[Y].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil E[XY], E[X], dan E[Y] dari paket 5 momen dasar Bab 7E; kurangkan hasil kali E[X]E[Y] dari E[XY].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, Cov(X, Y) = 0,40 − (0,70)(0,35) = 0,40 − 0,245 = +0,155 (persis sama dengan definisi dasar namun 3× lebih cepat!). Latihan: hitung Cov(X, Y) untuk p(x, y) = (x + y)/12 pada {1, 2} × {1, 2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Berhati-hati terhadap pembulatan dini saat nilai μ_X, μ_Y sangat besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus kerja utama untuk Bab 14, Bab 17, dan Bab 18. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis E[X]E[Y] − E[XY] (terbalik tanda) sehingga arah hubungan positif terbaca negatif.</p>

  </details>

  <details>
  <summary><h3>C. Satuan dan Keterbatasan Skala Kovariansi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa angka Cov(X, Y) = 1.500 rupiah·jam tidak otomatis berarti hubungan lebih kuat daripada Cov = 0,155.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa mengganti satuan (misal meter ke sentimeter) melambungkan nilai kovariansi tanpa mengubah kekuatan hubungan.</p>

  <h4>Poin bahasan</h4>
  <p>Satuan Cov(X, Y) = satuan(X) × satuan(Y); sifat penskalaan Cov(aX, bY) = ab Cov(X, Y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(100X, Y) = 100 Cov(X, Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cantumkan satuan hasil kali saat melaporkan kovariansi, atau bagi dengan σ_X σ_Y untuk menjadi korelasi bebas satuan (Bab 9).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika cacat ringan X dikonversi menjadi denda D = 20.000X (rupiah), maka kovariansi melonjak dari +0,155 (cacat·cacat) menjadi +3.100 (rupiah·cacat) padahal hubungannya persis sama! Latihan: berapa nilai Cov(2X, −3Y) bila Cov(X, Y) = 0,155?</p>

  <h4>Batas Cakupan</h4>
  <p>Motivasi langsung menuju normalisasi korelasi di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan langsung menuju Bab 9 (korelasi) dan Bab 11 (sifat kovariansi). Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua nilai kovariansi mentah dari pasangan satuan berbeda untuk menentukan mana yang lebih kuat hubungannya.</p>

  </details>

  <details>
  <summary><h3>D. Tak Berkorelasi (Cov = 0) vs. Saling Bebas</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan kembali pembedaan konseptual kunci dalam teori probabilitas dua variabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa X ⊥ Y menjamin Cov(X, Y) = 0, tetapi Cov(X, Y) = 0 tidak menjamin X ⊥ Y.</p>

  <h4>Poin bahasan</h4>
  <p>Korelasi nol hanya berarti tidak ada kecenderungan linier; kemungkinan hubungan kuadratik/melingkar tetap ada.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X ⊥ Y ⇒ Cov(X, Y) = 0 (benar); Cov(X, Y) = 0 ⇒ X ⊥ Y (SALAH secara umum).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila menemukan Cov = 0, selalu cek tabel aslinya terhadap p_X(x)p_Y(y) sebelum menyimpulkan saling bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada contoh X ∈ {−1, 0, 1} dan Y = X² dari Bab 7B, Cov(X, Y) = 0 meskipun Y adalah fungsi pasti dari X! Latihan: buat satu tabel bersama kecil lain di mana Cov = 0 tetapi X dan Y jelas bergantung.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dikecualikan pada kasus khusus tertentu seperti pasangan indikator biner 2×2 (di sana Cov = 0 ⇔ bebas).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5A, Bab 7B, dan daftar kesalahan umum Bab 12. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil Cov = 0 di laporan analisis berarti tidak ada hubungan apa pun antara kedua variabel.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Nyata Arah Positif, Negatif, dan Nol</h3></summary>

  <p><strong>Catatan:</strong> Memberi tiga potret kontras untuk mengunci intuisi membaca tanda kovariansi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola positif, negatif, dan nol pada tiga contoh singkat kehidupan sehari-hari.</p>

  <h4>Poin bahasan</h4>
  <p>Positif (cacat ringan &amp; berat); negatif (jumlah lulus &amp; gagal dari batch tetap); nol (dua lemparan koin terpisah).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov > 0: cenderung searah; Cov < 0: cenderung berlawanan arah; Cov = 0: tidak ada tren linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kenaikan X secara masuk akal menaikkan, menurunkan, atau tidak memengaruhi rata-rata Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari n = 10 produk, bila X = banyak lolos dan Y = banyak gagal, maka Y = 10 − X sehingga Cov(X, Y) = Cov(X, 10 − X) = −Var(X) < 0 (negatif sempurna!). Latihan: tentukan tanda Cov(X, Y) untuk jumlah lemparan koin dan jumlah mata dadu terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 sebelum normalisasi korelasi di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi arah hubungan untuk Bab 16. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis Cov(X, 10 − X) = 0 karena mengira angka 10 menghilangkannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Korelasi sebagai ukuran teori</h2></summary>

<p><em>Konteks bab:</em> Bab 9 membahas <strong>Korelasi sebagai ukuran teori</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Definisi Koefisien Korelasi Pearson Teoretis ρ(X, Y)</h3></summary>

  <p><strong>Catatan:</strong> Menghilangkan ketergantungan satuan pada kovariansi dengan membaginya terhadap hasil kali kedua simpangan baku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ρ(X, Y) = Cov(X, Y) / (σ_X σ_Y) dan memastikan nilainya berada di dalam selang [−1, 1].</p>

  <h4>Poin bahasan</h4>
  <p>Interpretasi sebagai kovariansi dari dua variabel yang sudah distandardisasi (Z_X dan Z_Y); syarat σ_X > 0 dan σ_Y > 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ(X, Y) = Cov(X, Y) / [SD(X) · SD(Y)] = E[Z_X · Z_Y].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil Cov, SD(X), dan SD(Y) dari paket momen; bagi Cov dengan hasil kali kedua SD; periksa −1 ≤ ρ ≤ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan (Cov = +0,155, Var(X) = 0,61, Var(Y) = 0,2275), diperoleh SD(X)SD(Y) = √(0,61×0,2275) = √0,138775 ≈ 0,3725, sehingga ρ = 0,155/0,3725 ≈ +0,416 (hubungan positif sedang). Latihan: hitung ρ untuk p(x, y) = (x + y)/12 pada {1, 2}².</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran hubungan linier teoretis dari PMF (bukan koefisien sampel r dari data mentah).</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan Bab 8C dengan konsep standardisasi skor Z dari Buku 07 Bab 9C. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi Cov dengan Var(X)·Var(Y) alih-alih SD(X)·SD(Y).</p>

  </details>

  <details>
  <summary><h3>B. Batas Ketat −1 ≤ ρ(X, Y) ≤ 1 (Cauchy-Schwarz)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara sederhana mengapa korelasi tidak pernah mungkin bernilai 1,2 atau −1,5.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan batas [−1, 1] menggunakan fakta bahwa Var(Z_X ± Z_Y) ≥ 0.</p>

  <h4>Poin bahasan</h4>
  <p>Var(Z_X + Z_Y) = 2(1 + ρ) ≥ 0 ⇒ ρ ≥ −1; Var(Z_X − Z_Y) = 2(1 − ρ) ≥ 0 ⇒ ρ ≤ 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>−1 ≤ ρ(X, Y) ≤ 1 untuk semua pasangan variabel bervarian positif hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta −1 ≤ ρ ≤ 1 sebagai tes kesehatan cepat: bila hitungan memberi |ρ| > 1, pasti ada kesalahan pada Cov atau SD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seorang mahasiswa memperoleh Cov = 0,50, SD(X) = 0,40, dan SD(Y) = 0,80, maka ρ = 0,50/0,32 = 1,56 > 1 — langsung terbukti salah hitung! Latihan: periksa syarat agar ρ mencapai tepat +1 atau tepat −1 (hubungan linier sempurna Y = aX + b).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti dua baris yang sangat mudah diingat memakai varian skor Z.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan langsung pengantar Varian Jumlah Dua Peubah di Bab 10. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencurigai nilai korelasi hasil hitung seperti +1,05 atau −2,3.</p>

  </details>

  <details>
  <summary><h3>C. Invariansi Korelasi terhadap Penskalaan dan Penggeseran</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan sifat hebat ρ: menggeser dan mengalikan skala satuan positif sama sekali tidak mengubah nilai korelasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ρ(aX + b, cY + d) = tanda(a·c) · ρ(X, Y) untuk a, c ≠ 0.</p>

  <h4>Poin bahasan</h4>
  <p>Konversi satuan (Celsius ke Fahrenheit, dolar ke rupiah) menjaga |ρ| tetap identik; tanda negatif pada a atau c membalik tanda ρ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ(aX + b, cY + d) = sgn(a c) · ρ(X, Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Abaikan b dan d; periksa apakah hasil kali a·c positif (tanda ρ tetap) atau negatif (tanda ρ terbalik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan (ρ ≈ +0,416), bila X diubah ke biaya D = 20.000X + 5.000 dan Y diubah ke E = 100.000Y, korelasi ρ(D, E) tetap persis +0,416! Namun bila Z = −X, ρ(Z, Y) berbalik menjadi −0,416. Latihan: tentukan ρ(−2X + 10, −5Y − 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk transformasi linier (a, c ≠ 0).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan besar korelasi atas kovariansi mentah (Bab 8C). Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengalikan X dengan 10 juga mengalikan korelasinya dengan 10.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan Kekuatan Korelasi |ρ| Secara Hati-hati</h3></summary>

  <p><strong>Catatan:</strong> Membantu pembaca menerjemahkan angka ρ ke bahasa kualitatif tanpa terjebak mengklaim hubungan sebab-akibat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kategori korelasi lemah, sedang, kuat, serta membedakan korelasi dari kausalitas.</p>

  <h4>Poin bahasan</h4>
  <p>Patokan kasar: |ρ| ≈ 0 (tak berkorelasi linier), 0,3–0,6 (sedang), > 0,7 (kuat); korelasi ≠ kausalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ρ(X, Y) = ρ(Y, X) simetris dan tidak menetapkan siapa penyebab dan siapa akibat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan selalu nilai angka ρ beserta arah tanda; hindari kata 'menyebabkan' kecuali didukung desain eksperimen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: korelasi ρ ≈ +0,416 antara cacat ringan dan berat menunjukkan asosiasi positif sedang (kotak yang punya cacat ringan cenderung lebih sering disertai cacat berat), kemungkinan karena keduanya dipicu faktor ketiga seperti getaran mesin yang sama. Latihan: jelaskan mengapa ρ = −1 pada Y = 10 − X bukan berarti X merusak Y secara kausal.</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin interpretasi statistik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menaksir arah hubungan di Bab 16. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan korelasi tinggi pasti berarti X adalah penyebab langsung dari Y.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Kovariansi vs. Korelasi</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan sifat satuan, rentang, penskalaan, dan makna dari Cov(X, Y) vs. ρ(X, Y).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih ukuran mana yang harus dihitung: Cov untuk rumus Var(X + Y), atau ρ untuk membandingkan kekuatan hubungan.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan 4 kriteria: satuan, rentang nilai, efek penskalaan, dan kegunaan utama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan Cov di dalam aljabar varian; gunakan ρ di dalam interpretasi laporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tujuan akhir perhitungan sebelum memilih melaporkan Cov atau ρ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menghitung simpangan baku total cacat Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y), gunakan Cov = +0,155; saat menjelaskan seberapa erat hubungan keduanya kepada manajer, laporkan ρ = +0,416. Latihan: identifikasi tiga pernyataan yang benar tentang korelasi namun salah tentang kovariansi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 sebelum memasuki Varian Jumlah Dua Peubah di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8–9 langsung ke Bab 10 (varian jumlah). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka ρ alih-alih Cov ke dalam rumus Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Varian jumlah dua peubah</h2></summary>

<p><em>Konteks bab:</em> Bab 10 membahas <strong>Varian jumlah dua peubah</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Rumus Umum Var(X + Y) = Var(X) + Var(Y) + 2 Cov(X, Y)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus paling terkenal dalam manajemen risiko dan teori portofolio dua aset.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dan menggunakan Var(X + Y) termasuk suku interaksi silang 2 Cov(X, Y).</p>

  <h4>Poin bahasan</h4>
  <p>Penjabaran ((X − μ_X) + (Y − μ_Y))²; alasan munculnya faktor 2 pada suku kovariansi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X + Y) = Var(X) + Var(Y) + 2 Cov(X, Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Var(X), Var(Y), dan Cov(X, Y) dari paket 5 momen dasar; jumlahkan keduanya lalu tambahkan dua kali kovariansinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan (Var(X)=0,61, Var(Y)=0,2275, Cov=+0,155), diperoleh Var(X + Y) = 0,61 + 0,2275 + 2(0,155) = 1,1475 ⇒ SD(X + Y) ≈ 1,071 cacat. Latihan: verifikasi hasil 1,1475 dengan menghitung langsung PMF Z = X + Y ∈ {0, 1, 2, 3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua peubah diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7–8 ke perhitungan risiko gabungan di Bab 15 dan Bab 18. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku 2 Cov(X, Y) padahal X dan Y saling berkorelasi.</p>

  </details>

  <details>
  <summary><h3>B. Rumus Selisih Var(X − Y) = Var(X) + Var(Y) − 2 Cov(X, Y)</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kejutan klasik bagi pemula: pada selisih dua variabel, varian kedua tetap DITAMBAH, bukan dikurangkan!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Var(X − Y) secara akurat dan menjelaskan mengapa korelasi positif justru memperkecil varian selisih.</p>

  <h4>Poin bahasan</h4>
  <p>Var(−Y) = (−1)² Var(Y) = +Var(Y); perubahan tanda terjadi hanya pada suku −2 Cov(X, Y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X − Y) = Var(X) + Var(Y) − 2 Cov(X, Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis +Var(Y) terlebih dahulu; ganti tanda menjadi minus hanya di depan 2 Cov(X, Y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, Var(X − Y) = 0,61 + 0,2275 − 2(0,155) = 0,5275 (jauh lebih kecil dari Var(X + Y) = 1,1475!). Untuk dua peubah bebas pun, Var(X − Y) = Var(X) + Var(Y). Latihan: uji rumus pada kasus Y = X sehingga Var(X − X) = 2Var(X) − 2Var(X) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan tanda tersering dalam ujian probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus umum Var(aX + bY) di subbab D. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis Var(X − Y) = Var(X) − Var(Y) yang bahkan bisa menghasilkan angka negatif bila Var(Y) > Var(X).</p>

  </details>

  <details>
  <summary><h3>C. Kasus Khusus Saling Bebas atau Tak Berkorelasi</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan rumus jumlah dan selisih ketika Cov(X, Y) = 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Var(X + Y) = Var(X − Y) = Var(X) + Var(Y) dan SD(X + Y) = √(σ_X² + σ_Y²).</p>

  <h4>Poin bahasan</h4>
  <p>Teorema Pythagoras pada simpangan baku dua peubah tak berkorelasi; mengapa SD(X+Y) < SD(X) + SD(Y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Cov(X, Y) = 0, maka Var(X ± Y) = Var(X) + Var(Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan X dan Y tak berkorelasi terlebih dahulu; jumlahkan variannya lalu tarik akar untuk SD (jangan jumlahkan SD secara langsung!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua mesin bebas sama-sama ber-SD 3 unit (Var = 9). SD total produksinya bukan 3 + 3 = 6, melainkan √(9 + 9) = √18 ≈ 4,24 unit (efek peredaman risiko!). Latihan: hitung SD selisih produksi dua mesin bebas ber-SD 3 dan 4 unit (√(9+16) = 5 unit).</p>

  <h4>Batas Cakupan</h4>
  <p>Efek diversifikasi dasar yang mendasari statistik sampel dan portofolio.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman Bab 16B Buku 07 tentang SD(total) = √N · σ. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan simpangan baku langsung: SD(X + Y) = SD(X) + SD(Y) (hanya benar bila korelasi tepat +1!).</p>

  </details>

  <details>
  <summary><h3>D. Kombinasi Linier Umum Var(aX + bY + c)</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan aturan penggeseran, penskalaan, dan kovariansi dalam satu rumus serbaguna.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung varian dari sembarang fungsi linier biaya atau keuntungan dua variabel.</p>

  <h4>Poin bahasan</h4>
  <p>Konstanta c hilang; a dan b dikuadratkan; suku silang dikali 2ab.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(aX + bY + c) = a² Var(X) + b² Var(Y) + 2ab Cov(X, Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buang c; hitung a²Var(X), b²Var(Y), dan 2abCov(X, Y) dengan memperhatikan tanda a dan b pada hasil kali ab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya perbaikan kotak acuan adalah C = 2X + 5Y (dalam puluhan ribu rupiah). Maka Var(C) = 4(0,61) + 25(0,2275) + 2(2)(5)(0,155) = 2,44 + 5,6875 + 3,10 = 11,2275 ⇒ SD(C) ≈ 3,351 puluhan ribu (≈ Rp33.510). Latihan: hitung Var(2X − 5Y + 100).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi rumus paling serbaguna di seluruh Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung sifat kovariansi Bab 11 pada Bab 15 dan Bab 18. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan suku silang dengan faktor 2ab dan hanya menambahkan +2Cov(X, Y).</p>

  </details>

  <details>
  <summary><h3>E. Efek Korelasi Positif vs. Negatif pada Risiko Total</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan perbandingan konkret bagaimana tanda ρ mengendalikan lebar sebaran jumlah dua peubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan SD(X + Y) saat ρ = −1, ρ = 0, dan ρ = +1 untuk dua variabel ber-SD sama.</p>

  <h4>Poin bahasan</h4>
  <p>Rentang tegas: |σ_X − σ_Y| ≤ SD(X + Y) ≤ σ_X + σ_Y.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk σ_X = 3 dan σ_Y = 4: ρ = −1 ⇒ SD = 1; ρ = 0 ⇒ SD = 5; ρ = +1 ⇒ SD = 7.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ρ = −1, 0, +1 ke √(σ_X² + σ_Y² + 2ρσ_Xσ_Y) untuk melihat seluruh spektrum risiko gabungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua sumber pasokan ber-SD 3 dan 4 ton: jika keduanya sering anjlok bersamaan (ρ = +1), SD gabungannya melonjak ke 7 ton; jika saling melengkapi (ρ = −0,5), SD-nya turun drastis menjadi √(9 + 16 − 12) = √13 ≈ 3,61 ton! Latihan: hitung SD(X + Y) saat ρ = +0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan intuitif manajemen risiko dan diversifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menyiapkan dasar sifat formal kovariansi di Bab 11. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira korelasi negatif selalu membuat varian jumlah menjadi nol (hanya nol bila ρ = −1 DAN σ_X = σ_Y).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sifat kovariansi</h2></summary>

<p><em>Konteks bab:</em> Bab 11 membahas <strong>Sifat kovariansi</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Simetri dan Identitas Diri Cov(X, X) = Var(X)</h3></summary>

  <p><strong>Catatan:</strong> Merangkum dua sifat dasar pertama kovariansi yang memperlihatkan bahwa varian hanyalah kasus khusus kovariansi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan simetri Cov(X, Y) = Cov(Y, X) dan Cov(X, X) = Var(X) dalam penyederhanaan aljabar.</p>

  <h4>Poin bahasan</h4>
  <p>Kesimetrian urutan argumen; kovariansi dengan diri sendiri selalu nonnegatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(X, Y) = Cov(Y, X); Cov(X, X) = Var(X) ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tukar urutan variabel bila mempermudah; ubah Cov(X, X) langsung menjadi Var(X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel acuan, Cov(X, Y) = Cov(Y, X) = +0,155 dan Cov(X, X) = Var(X) = 0,61. Latihan: jabarkan Cov(X, X + Y) menjadi Var(X) + Cov(X, Y).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat aksiomatis dasar seperti hasil kali dalam (inner product).</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan langsung untuk manipulasi aljabar Bab 14. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Cov(X, Y) berbeda tanda dengan Cov(Y, X).</p>

  </details>

  <details>
  <summary><h3>B. Kovariansi dengan Konstanta Bernilai Nol</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara aljabar dan intuitif mengapa angka tetap tidak mungkin bergerak bersama variabel acak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan Cov(X, c) = 0 dan Cov(X + b, Y + d) = Cov(X, Y).</p>

  <h4>Poin bahasan</h4>
  <p>Penghapusan konstanta penggeser b dan d di kedua argumen kovariansi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(X, c) = 0; Cov(X + b, Y + d) = Cov(X, Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coret semua konstanta penambah/pengurang di dalam tanda Cov(·, ·) sebelum menghitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cov(X + 100, Y − 50) tepat sama dengan Cov(X, Y) = +0,155 tanpa perlu menghitung ulang tabel. Latihan: buktikan Cov(X, c) = E[cX] − E[X]·c = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sembarang konstanta real c, b, d.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan invariansi varian terhadap penggeseran di Buku 07 Bab 9A. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuang konstanta c sehingga ikut muncul di dalam penjabaran.</p>

  </details>

  <details>
  <summary><h3>C. Sifat Bilinieritas: Cov(aX + bY, Z) = a Cov(X, Z) + b Cov(Y, Z)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan sifat terkuat kovariansi: ia linier pada argumen pertama sekaligus linier pada argumen kedua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah kovariansi kombinasi linier kompleks menjadi jumlah kovariansi pasangan sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspansi seperti perkalian dua suku aljabar (FOIL); faktorisasi koefisien skalar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(aX + bY, cW + dZ) = ac Cov(X, W) + ad Cov(X, Z) + bc Cov(Y, W) + bd Cov(Y, Z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan kedua sisi seperti mengalikan dua tanda kurung; keluarkan semua angka konstanta; ganti Cov(U, U) dengan Var(U).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung Cov(X + Y, X − Y) = Var(X) − Cov(X, Y) + Cov(Y, X) − Var(Y) = Var(X) − Var(Y)! Pada tabel cacat acuan hasilnya langsung 0,61 − 0,2275 = +0,3825 tanpa membuat tabel baru! Latihan: jabarkan dan hitung Cov(2X + Y, X + 3Y) pada tabel acuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat aljabar inti untuk manipulasi peubah majemuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama pada Bab 14 (latihan kovariansi). Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan keempat pasangan suku saat kedua argumen sama-sama berbentuk penjumlahan.</p>

  </details>

  <details>
  <summary><h3>D. Menurunkan Var(X + Y + Z) Memakai Bilinieritas</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan betapa mudahnya memperluas rumus varian jumlah ke tiga variabel atau lebih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis rumus lengkap Var(X₁ + X₂ + X₃) dengan tiga suku varian dan tiga suku ganda kovariansi.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi Var(Σ X_i) = Σ Var(X_i) + 2 Σ_{i < j} Cov(X_i, X_j).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X + Y + Z) = Var(X) + Var(Y) + Var(Z) + 2Cov(X, Y) + 2Cov(X, Z) + 2Cov(Y, Z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah varian individu lalu tambahkan 2 kali kovariansi dari setiap pasangan unik (i < j).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga aset masing-masing bervarian 4 dan tiap pasangan memiliki kovariansi +1 memberi Var(X+Y+Z) = 12 + 2(1 + 1 + 1) = 18 (SD ≈ 4,24). Latihan: hitung ulang jika tiap pasangan memiliki kovariansi −1 (Var = 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar ringkas perluasan ke n variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10A dengan studi kasus multi-mesin. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan salah satu pasangan (X, Z) atau mengalikan kovariansi dengan 3 bukan 2.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Kovariansi 2×2 sebagai Ringkasan Kompak</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan cara penulisan modern seluruh informasi varian dan kovariansi dalam satu matriks simetris 2×2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks Σ = [[Var(X), Cov(X,Y)], [Cov(X,Y), Var(Y)]] dan membaca entri diagonal serta luar diagonal.</p>

  <h4>Poin bahasan</h4>
  <p>Diagonal utama berisi varian (wajib ≥ 0); luar diagonal berisi kovariansi simetris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ = [[0,61, 0,155], [0,155, 0,2275]] untuk tabel cacat acuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi kiri-atas dengan Var(X), kanan-bawah dengan Var(Y), dan kedua sudut lainnya dengan Cov(X, Y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: determinan matriks Σ pada tabel acuan adalah 0,61×0,2275 − 0,155² = 0,138775 − 0,024025 = 0,11475 > 0 (jaminan |ρ| < 1!). Latihan: susun matriks kovariansi untuk dua mesin bebas bervarian 9 dan 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar notasi saja; sifat aljabar linier matriks definit positif dibahas pada cabang statistika multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum daftar kesalahan umum Bab 12. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan simpangan baku σ di diagonal utama matriks kovariansi alih-alih varian σ².</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum dua peubah</h2></summary>

<p><em>Konteks bab:</em> Bab 12 membahas <strong>Kesalahan umum dua peubah</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Mengira Tabel Bermarjinal Sama Pasti Identik</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan jebakan bahwa sebaran marjinal menyembunyikan informasi ketergantungan antar-variabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesimpulan keliru tentang hubungan X dan Y yang hanya didasarkan pada p_X dan p_Y.</p>

  <h4>Poin bahasan</h4>
  <p>Ilustrasi ulang dua tabel berbeda dengan marjinal identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p_X dan p_Y tidak menentukan p_{X,Y} secara unik kecuali diketahui X ⊥ Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa seluruh sel tabel bersama sebelum menyimpulkan kebebasan atau korelasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengetahui 50% siswa suka matematika dan 50% suka olahraga belum memberi tahu apakah keduanya kelompok yang sama (ρ = +1) atau kelompok berlawanan (ρ = −1). Latihan: sebutkan mengapa dua pabrik dengan marjinal cacat identik tetap bisa punya biaya gabungan berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan konsep dasar dua variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 3C. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan p_X(x) × p_Y(y) untuk mengisi tabel kosong tanpa pernah menguji asumsi kebebasan.</p>

  </details>

  <details>
  <summary><h3>B. Menyimpulkan Saling Bebas dari Nilai Kovariansi Nol</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kekeliruan yang sangat sering terjadi bahkan pada analisis data profesional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan uji kebebasan lengkap (semua sel = produk marjinal) dari sekadar memeriksa Cov(X, Y) = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Cov = 0 hanya menghapus hubungan linier, bukan hubungan kuadratik atau berbentuk huruf U.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(X, Y) = 0 tidak cukup membuktikan X ⊥ Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sel tabel asli satu per satu bila menemukan Cov = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada X ∈ {−2, −1, 0, 1, 2} sama mungkin dan Y = X², jelas Y ditentukan sempurna oleh X, namun Cov(X, Y) = 0! Latihan: hitung E[XY] pada pasangan tersebut untuk memastikan nilainya nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung bagi latihan Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 7B dan Bab 8D. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kesimpulan 'X dan Y independen karena ρ = 0' pada ujian.</p>

  </details>

  <details>
  <summary><h3>C. Mengurangkan Varian pada Rumus Var(X − Y)</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kesalahan refleks menulis Var(X − Y) = Var(X) − Var(Y).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap perhitungan varian selisih menambahkan kedua variannya terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti cepat dari contoh X = Y (Var = 0) dan X bebas Y (Var = Var(X) + Var(Y)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(X − Y) = Var(X) + Var(Y) − 2 Cov(X, Y) ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kewajaran: jika X dan Y sama-sama berfluktuasi secara bebas, selisihnya X − Y justru berfluktuasi LEBIH lebar dari masing-masing!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua penimbangan independen masing-masing punya SD 2 gram; kesalahan tulis Var(X − Y) = 4 − 4 = 0 mengklaim selisihnya selalu tepat nol (mustahil!). Nilai benarnya adalah Var = 8 ⇒ SD ≈ 2,83 gram. Latihan: perbaiki kesalahan pada Var(3X − 2Y) = 9Var(X) − 4Var(Y).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan aljabar tersering di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali Bab 10B. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung SD(X − Y) = SD(X) − SD(Y) pada dua variabel acak bebas.</p>

  </details>

  <details>
  <summary><h3>D. Menyamakan Kovariansi dengan Korelasi (Lupa Membagi σ_X σ_Y)</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan kekeliruan mencampuradukkan nilai Cov (berdimensi, tak terbatas) dan ρ (bebas satuan, di [−1, 1]).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap rumus memakai besaran yang tepat: Cov di Var(X + Y), ρ di interpretasi kekuatan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan rentang dan satuan Cov vs. ρ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ = Cov / (σ_X σ_Y) ∈ [−1, 1]; Cov = ρ σ_X σ_Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa batas [−1, 1] saat melaporkan korelasi dan cek satuan saat melaporkan kovariansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data gaji (juta rupiah) dan jam kerja, Cov = 15 sangat wajar, tetapi menulis ρ = 15 jelas salah fatal. Latihan: temukan kesalahan saat seorang siswa menulis Var(X + Y) = Var(X) + Var(Y) + 2ρ.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan nomenklatur dan rumus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 8C dan Bab 9E. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi Cov dengan Var(X)·Var(Y) bukannya SD(X)·SD(Y).</p>

  </details>

  <details>
  <summary><h3>E. Salah Membagi Marjinal pada Peluang Bersyarat</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kesalahan menukar penyebut p_X(x) vs. p_Y(y) pada p_{X|Y}(x|y).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan penyebut selalu merupakan peluang marjinal dari variabel di sebelah kanan garis '|'.</p>

  <h4>Poin bahasan</h4>
  <p>p_{X|Y}(x|y) dibagi p_Y(y); p_{Y|X}(y|x) dibagi p_X(x).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek wajib: Σ_x p_{X|Y}(x | y) = 1 untuk setiap y tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menghitung kolom bersyarat, jumlahkan seluruh nilainya; bila tidak sama dengan 1, penyebut Anda salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, saat ditanya P(X = 2 | Y = 1), membagi 0,15 dengan p_X(2) = 0,20 memberi 75% (itu sebenarnya P(Y = 1 | X = 2)!), sedangkan jawaban benarnya adalah 0,15 / p_Y(1) = 0,15 / 0,35 ≈ 42,9%. Latihan: hitung ulang kedua arah bersyarat untuk sel (0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 tepat sebelum blok latihan intensif Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4A dengan Bab 12 Buku 05 (transposed conditional). Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca 'peluang X = 2 jika Y = 1' terbalik menjadi P(Y = 1 | X = 2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan tabel bersama</h2></summary>

<p><em>Konteks bab:</em> Bab 13 membahas <strong>Latihan tabel bersama</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Latihan Dasar: Normalisasi dan Ekstraksi Marjinal</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembangunan tabel dua arah utuh mulai dari menentukan konstanta c hingga mengisi total baris dan kolom.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal p(x, y) = c(x + 2y) pada persegi kecil dan mengecek total marjinalnya.</p>

  <h4>Poin bahasan</h4>
  <p>Penentuan c; tabel bersama; p_X(x) dan p_Y(y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_x Σ_y p(x, y) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel dalam kelipatan c; jumlahkan semua sel untuk mencari c; isi margin kanan dan bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: p(x, y) = c(x + 2y) pada {1, 2} × {1, 2} memberi [3, 5; 4, 6]·c dengan jumlah 18c = 1 ⇒ c = 1/18. Marjinal: p_X = [8/18, 10/18], p_Y = [7/18, 11/18]. Latihan mandiri: cari c dan kedua marjinal untuk p(x, y) = c·x·y pada {1, 2} × {1, 2, 3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel persegi kecil berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 2A dan Bab 3A. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyederhanakan dan memeriksa sudut kanan bawah tepat 18/18 = 1.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Peluang Wilayah dan Syarat Gabungan</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketelitian memilih sel yang sesuai dengan berbagai ketaksamaan linier di kisi 2D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(X = Y), P(X < Y), dan P(X + Y ≥ 3) dari tabel bersama.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan sel; komplemen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(A) = Σ_{(x, y) ∈ A} p(x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan pasangan koordinat (x, y) yang lolos syarat sebelum menjumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada tabel subbab A ([3, 5; 4, 6]/18), P(X = Y) = (3 + 6)/18 = 9/18 = 0,5; P(X < Y) = 5/18; P(X + Y ≥ 3) = (5 + 4 + 6)/18 = 15/18 = 5/6. Latihan mandiri: hitung P(X ≥ Y) dan P(X·Y ≤ 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi seleksi sel langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 1C dan Bab 2C. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan sel diagonal saat ditanya '<' ketat.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Distribusi dan Harapan Bersyarat</h3></summary>

  <p><strong>Catatan:</strong> Mengasah ekstraksi satu baris/kolom untuk menghitung PMF bersyarat dan E[X | Y = y].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung p_{X|Y}(x | 2), E[X | Y = 2], dan mengecek Hukum Ekspektasi Total.</p>

  <h4>Poin bahasan</h4>
  <p>Normalisasi kolom; rata-rata bersyarat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = Σ_y E[X | Y = y] p_Y(y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi tiap sel kolom y = 2 dengan marjinal p_Y(2); hitung rata-ratanya; verifikasi dengan kolom y = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada tabel subbab A (kolom y=2: [5/18, 6/18], p_Y(2) = 11/18), diperoleh p_{X|Y}(1|2) = 5/11 dan p_{X|Y}(2|2) = 6/11, sehingga E[X|Y=2] = (5 + 12)/11 = 17/11 ≈ 1,545. Latihan mandiri: hitung E[X|Y=1] = 11/7 dan cek (11/7)(7/18) + (17/11)(11/18) = 28/18 = E[X]!</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi dua arah lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 4A–4D. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi jumlah x·p(x, y) dengan p_Y(y).</p>

  </details>

  <details>
  <summary><h3>D. Latihan Uji Kebebasan pada Dua Tabel Berbeda</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan satu tabel bebas dan satu tabel bergantung secara berdampingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji syarat p(x, y) = p_X(x) p_Y(y) pada setiap sel kedua tabel.</p>

  <h4>Poin bahasan</h4>
  <p>Uji perkalian marjinal; deteksi cepat angka nol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X ⊥ Y ⇔ semua sel memenuhi p_{ij} = p_{i·} · p_{·j}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sel pojok kiri-atas lebih dulu; lanjutkan semua sel bila cocok, atau berhenti jika langsung gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada tabel subbab A, p(1, 1) = 3/18 = 54/324 sedangkan p_X(1)p_Y(1) = (8/18)(7/18) = 56/324 ≠ 54/324 ⇒ bergantung! Latihan mandiri: uji apakah tabel p(x, y) = [0,15, 0,35; 0,15, 0,35] saling bebas (ya, marjinal [0,5; 0,5] dan [0,3; 0,7]).</p>

  <h4>Batas Cakupan</h4>
  <p>Dua kasus kontras cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 5A–5C. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti menguji terlalu dini sebelum mengecek seluruh sel.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Domain Segitiga 1 ≤ x ≤ y ≤ 3</h3></summary>

  <p><strong>Catatan:</strong> Melatih batas indeks tak persegi agar pembaca terbiasa pada soal yang lebih menantang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan c, kedua marjinal, dan membuktikan ketidakbebasan pada p(x, y) = c·(x + y) dengan 1 ≤ x ≤ y ≤ 3.</p>

  <h4>Poin bahasan</h4>
  <p>6 sel valid segitiga atas; sel bawah bernilai 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan: (1,1), (1,2), (1,3), (2,2), (2,3), (3,3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis semua 6 pasangan secara eksplisit, jumlahkan x + y masing-masing: 2 + 3 + 4 + 4 + 5 + 6 = 24 ⇒ c = 1/24.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: p_X(1) = (2+3+4)/24 = 9/24; p_X(2) = (4+5)/24 = 9/24; p_X(3) = 6/24. Karena sel (2, 1) = 0 padahal p_X(2) > 0 dan p_Y(1) > 0, langsung terbukti bergantung. Latihan mandiri: hitung ketiga nilai marjinal p_Y(1), p_Y(2), p_Y(3) dan cek totalnya 24/24.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 dan membuka latihan kovariansi Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 2D, Bab 3B, dan Bab 5B. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Ikut menjumlahkan sel (2, 1), (3, 1), dan (3, 2) sehingga memperoleh konstanta c yang salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan kovariansi</h2></summary>

<p><em>Konteks bab:</em> Bab 14 membahas <strong>Latihan kovariansi</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Latihan Paket Lengkap: Cov, ρ, dan Var(X + Y)</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan semua perhitungan momen gabungan dalam satu latihan utuh dari awal hingga akhir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[X], E[Y], Var(X), Var(Y), E[XY], Cov(X, Y), ρ(X, Y), dan Var(X + Y) untuk satu tabel 2×2.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan paket 5 momen dasar Bab 7E.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov = E[XY] − E[X]E[Y]; ρ = Cov / (σ_X σ_Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan berurutan: marjinal → E dan E² → E[XY] → Cov → Var dan SD → ρ → Var(X ± Y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada tabel Bab 13A ([3, 5; 4, 6]/18): E[X] = 28/18 = 14/9, E[Y] = 29/18, E[XY] = (3 + 10 + 8 + 24)/18 = 45/18 = 2,5. Cov = 45/18 − (28×29)/324 = (810 − 812)/324 = −2/324 = −1/162 ≈ −0,00617 (negatif sangat lemah!). Latihan mandiri: hitung Var(X), Var(Y), dan ρ untuk tabel tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan ketelitian pecahan eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7–10 sekaligus. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan terlalu cepat menjadi 0,00 pada pecahan kecil seperti −1/162.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Bilinieritas Cov(aX + bY, cX + dY)</h3></summary>

  <p><strong>Catatan:</strong> Melatih penguraian aljabar kovariansi tanpa perlu menyusun tabel baru.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Cov(2X − Y, X + 3Y) langsung dari Var(X), Var(Y), dan Cov(X, Y).</p>

  <h4>Poin bahasan</h4>
  <p>Bilinieritas penuh; substitusi Cov(U, U) = Var(U).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(2X − Y, X + 3Y) = 2Var(X) + 5Cov(X, Y) − 3Var(Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jabarkan keempat suku terlebih dahulu, gabungkan suku silang 6 − 1 = +5, lalu masukkan angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: memakai data cacat acuan (Var(X)=0,61, Var(Y)=0,2275, Cov=+0,155): 2(0,61) + 5(0,155) − 3(0,2275) = 1,22 + 0,775 − 0,6825 = +1,3125. Latihan mandiri: hitung Cov(X + Y, X − Y) dan pastikan sama dengan Var(X) − Var(Y).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manipulasi simbolik ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 11C. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti tanda − pada −3Var(Y) karena mengalikan (−1)(+3).</p>

  </details>

  <details>
  <summary><h3>C. Latihan Penskalaan Korelasi ρ(aX + b, cY + d)</h3></summary>

  <p><strong>Catatan:</strong> Menguji refleks invariansi besar |ρ| dan pembalikan tanda saat a·c < 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan Cov dan ρ dari variabel tertransformasi tanpa membangun ulang tabel.</p>

  <h4>Poin bahasan</h4>
  <p>Cov(aX+b, cY+d) = ac Cov(X, Y); ρ(aX+b, cY+d) = sgn(ac) ρ(X, Y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggeseran +b dan +d selalu hilang pada keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tanda dari a·c; untuk Cov kalikan a·c, sedangkan untuk ρ cukup kalikan ±1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: bila Cov(X, Y) = −4 dan ρ(X, Y) = −0,8, maka untuk U = −2X + 10 dan V = 5Y − 7 diperoleh Cov(U, V) = (−2)(5)(−4) = +40 dan ρ(U, V) = −(−0,8) = +0,8. Latihan mandiri: hitung Cov dan ρ untuk W = −3X dan Z = −4Y.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan cepat konversi satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 8C dan Bab 9C. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan ρ dengan faktor skala (−2)(5) = −10 sehingga menghasilkan ρ = +8 (mustahil!).</p>

  </details>

  <details>
  <summary><h3>D. Latihan Menentukan Parameter Agar Cov = 0</h3></summary>

  <p><strong>Catatan:</strong> Melatih soal terbalik: memilih bobot konstanta k agar dua variabel gabungan menjadi tidak berkorelasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecahkan persamaan Cov(X, Y − kX) = 0 untuk menemukan k = Cov(X, Y) / Var(X) (awal regresi linier!).</p>

  <h4>Poin bahasan</h4>
  <p>Ide proyeksi ortogonal; pratinjau kemiringan garis regresi β₁ = Cov(X, Y) / Var(X).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(X, Y − kX) = 0 ⇔ k = Cov(X, Y) / Var(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jabarkan Cov(X, Y) − k Var(X) = 0 lalu isolasi k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada tabel cacat acuan (Cov = 0,155, Var(X) = 0,61), nilai k yang membuat sisa (Y − kX) tak berkorelasi dengan X adalah k = 0,155/0,61 ≈ 0,2541 — persis kemiringan garis regresi linier Y terhadap X! Latihan mandiri: cari m agar Cov(Y, X − mY) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan menawan menuju cabang Statistika (Regresi).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11C dengan teori proyeksi linier. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan Var(Y) alih-alih Var(X) saat mencari k agar Y − kX tak berkorelasi dengan X.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Contoh Tandingan Tak Bebas namun Tak Berkorelasi</h3></summary>

  <p><strong>Catatan:</strong> Mengunci pemahaman terakhir perbedaan independensi vs. korelasi nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi Cov(X, Y) = 0 sekaligus membuktikan ketergantungan pada satu tabel simetris 3×2.</p>

  <h4>Poin bahasan</h4>
  <p>Support berbentuk huruf V: (−1, 1), (0, 0), (1, 1) berpeluang 1/3 masing-masing.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = 0, E[XY] = (−1 + 0 + 1)/3 = 0 ⇒ Cov = 0; namun p(0, 1) = 0 ≠ p_X(0)p_Y(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[X], E[Y], dan E[XY] untuk membuktikan Cov = 0; tunjukkan satu sel bernilai 0 yang melanggar p_X·p_Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: jika diketahui X = 0, maka Y pasti 0 (peluang 1); jika X = ±1, maka Y pasti 1. Hubungan deterministik penuh Y = X² tetap memberi ρ = 0! Latihan mandiri: ulangi pembuktian yang sama pada bobot peluang [0,25; 0,50; 0,25].</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum soal cerita dua mesin Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 8D dan Bab 12B. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bobot tak merata [0,25; 0,50; 0,25] merusak hasil Cov = 0 (tetap 0 selama simetris di sekitar 0!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita dua mesin produksi</h2></summary>

<p><em>Konteks bab:</em> Bab 15 membahas <strong>Soal cerita dua mesin produksi</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Deskripsi Kasus: Dua Mesin Bekerja Bersama</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan seluruh alat Buku 08 pada masalah operasional pabrik nyata dengan dua mesin berpasokan listrik sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata dan risiko varian output gabungan dari dua mesin yang fluktuasinya saling berkorelasi.</p>

  <h4>Poin bahasan</h4>
  <p>Mesin A (μ = 100 unit/jam, σ = 10), Mesin B (μ = 80 unit/jam, σ = 8); tiga skenario korelasi (ρ = 0, +0,6, −0,5).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total output T = A + B ⇒ E[T] = 180 unit/jam di ketiga skenario.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Cov = ρ · σ_A · σ_B lalu evaluasi SD(T) = √(100 + 64 + 2 Cov) untuk setiap skenario.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat bebas (ρ = 0), SD(T) = √164 ≈ 12,81 unit/jam. Saat beban listrik bersama membuat keduanya turun-naik bareng (ρ = +0,6, Cov = +48), SD(T) melonjak ke √260 ≈ 16,12 unit/jam! Latihan: hitung SD(T) pada skenario penyeimbangan beban (ρ = −0,5, Cov = −40).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis risiko operasional linier dua mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6A dan Bab 10A/10E secara langsung. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira total output rata-rata ikut berubah ketika korelasi kedua mesin berganti.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Selisih Beban Dua Mesin (A − B)</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa korelasi positif justru membantu menjaga kestabilan selisih antara dua lini yang harus seimbang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[A − B] dan SD(A − B) pada ketiga skenario korelasi yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>E[A − B] = 20 unit/jam; Var(A − B) = 164 − 2 Cov.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat ρ = +0,6 (Cov = +48): Var(A − B) = 164 − 96 = 68 ⇒ SD ≈ 8,25 unit/jam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai Cov ke rumus selisih Bab 10B; bandingkan terhadap kasus bebas (SD ≈ 12,81).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pabrik merakit satu unit akhir dari 1 komponen A dan 1 komponen B, kelebihan stok antar-mesin (A − B) justru JAUH lebih stabil (SD 8,25) saat kedua mesin berkorelasi positif ketimbang bebas (SD 12,81)! Latihan: hitung SD(A − B) saat ρ = −0,5 (hasil √244 ≈ 15,62).</p>

  <h4>Batas Cakupan</h4>
  <p>Kontras tajam antara 'menjumlah risiko' dan 'menjaga keseimbangan'.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai nyata rumus Var(X − Y) Bab 10B. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung mengapa korelasi positif memperburuk risiko total (A+B) namun memperbaik stabilitas selisih (A−B).</p>

  </details>

  <details>
  <summary><h3>C. Menghitung Risiko Keuntungan Total dengan Margin Berbeda</h3></summary>

  <p><strong>Catatan:</strong> Memasukkan bobot harga jual berbeda: Rp50 ribu per unit A dan Rp75 ribu per unit B.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[Π] dan SD(Π) menggunakan rumus kombinasi linier Var(aX + bY).</p>

  <h4>Poin bahasan</h4>
  <p>Π = 50A + 75B (dalam ribuan rupiah).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Π] = 50(100) + 75(80) = Rp11.000 ribu (Rp11 juta/jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Var(Π) = 50²(100) + 75²(64) + 2(50)(75)Cov pada skenario bebas dan positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat bebas (Cov = 0), Var(Π) = 250.000 + 360.000 = 610.000 ⇒ SD(Π) ≈ Rp781 ribu/jam. Saat ρ = +0,6 (Cov = +48), suku silang menambah 7.500 × 48 = 360.000 sehingga Var = 970.000 ⇒ SD ≈ Rp985 ribu/jam! Latihan: hitung SD(Π) saat ρ = −0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung manajemen keuangan produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10D dalam angka rupiah nyata. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kuadrat pada koefisien 50 dan 75 di depan Var(A) dan Var(B).</p>

  </details>

  <details>
  <summary><h3>D. Strategi Diversifikasi Pemasok dari Korelasi Rendah</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan hasil perhitungan subbab A–C dengan keputusan manajerial memilih dua pemasok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa memilih dua pemasok dengan korelasi gangguan rendah memangkas risiko total.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan pemasok A+B (ρ = +0,6) vs. pemasok A+C (ρ = 0) dengan mean dan SD individu sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan SD total dari 16,12 ke 12,81 (−20,5% risiko) murni dari menghilangkan korelasi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai SD(total) dari dua pilihan pasangan pemasok untuk mendukung keputusan pengadaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua pemasok di kota yang sama sering terganggu banjir bersamaan (ρ > 0), sedangkan dua pemasok di kota berbeda memiliki gangguan independen (ρ ≈ 0), langsung memangkas fluktuasi pasokan dari 16,1 ke 12,8 unit/jam tanpa mengubah rata-rata sedikit pun. Latihan: hitung berapa nilai ρ yang dibutuhkan agar SD(total) turun di bawah 10 unit/jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep dasar diversifikasi portofolio.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10E dengan kasus bisnis. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai pemasok hanya dari biaya dan rata-rata produksi sambil mengabaikan korelasi risikonya.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pelajaran Kasus Dua Mesin</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 15 dengan tiga prinsip kerja analisis risiko gabungan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum pengaruh korelasi terhadap jumlah, selisih, dan kombinasi linier dua variabel acak.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga poin: (1) mean aditif tanpa peduli ρ; (2) ρ positif memperbesar SD(A+B) dan memperkecil SD(A−B); (3) diversifikasi butuh ρ rendah/negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek selalu nilai Cov atau ρ sebelum merencanakan cadangan kapasitas gabungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tiga poin ringkas tersebut sebagai panduan analisis dua sumber ketidakpastian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila manajer menetapkan cadangan gudang hanya dari 2×SD(A) + 2×SD(B) = 36 unit, padahal kedua mesin bebas (2×12,81 ≈ 26 unit), cadangan tersebut berlebihan 10 unit. Latihan: sebutkan satu contoh di luar pabrik tempat korelasi negatif sangat dicari.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 dan menyiapkan intuisi arah hubungan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10–11 dengan kajian kasus akhir Bab 18. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan ukuran cadangan bersama tanpa mengecek apakah kedua sumber bergerak searah atau independen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir arah hubungan</h2></summary>

<p><em>Konteks bab:</em> Bab 16 membahas <strong>Menaksir arah hubungan</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Membaca Arah Hubungan dari Pola Diagonal Tabel</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembaca menebak tanda Cov dan ρ dalam dua detik hanya dengan melihat letak angka besar di dalam tabel bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola diagonal utama (positif), diagonal samping (negatif), dan merata (nol/lemah).</p>

  <h4>Poin bahasan</h4>
  <p>Konsentrasi bobot di pojok kiri-atas &amp; kanan-bawah vs. pojok kanan-atas &amp; kiri-bawah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Asosiasi positif jika bobot besar berkumpul di sel (kecil, kecil) dan (besar, besar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari dua atau tiga sel berpeluang terbesar di tabel; amati apakah mereka membentuk garis naik atau garis turun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, dua sel terbesar adalah (0, 0) = 0,40 dan (1, 0) = 0,20 serta pojok jauh (2, 1) = 0,15 sementara (2, 0) hanya 0,05 — langsung tampak condong positif sebelum dihitung! Latihan: tebak tanda ρ dari tabel [0,05, 0,35; 0,40, 0,20].</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan visual cepat untuk mendeteksi kesalahan tanda perhitungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi yang memvalidasi hasil Bab 8–9. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Terburu-buru menilai arah tanpa memperhatikan urutan sumbu (X makin besar ke bawah vs. ke atas).</p>

  </details>

  <details>
  <summary><h3>B. Menaksir Arah dari Pergeseran E[X | Y = y]</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan perbandingan rata-rata bersyarat sebagai detektor arah hubungan yang jauh lebih akurat dari sekadar melihat satu sel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan kecenderungan positif atau negatif dari apakah E[X | Y = y] naik atau turun saat y membesar.</p>

  <h4>Poin bahasan</h4>
  <p>Kurva rata-rata bersyarat y ↦ E[X | Y = y]; naik = positif, turun = negatif, datar = tak berkorelasi linier.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika E[X | Y = y] fungsi naik ketat dari y, maka Cov(X, Y) > 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai E[X | Y] di nilai y terkecil dan nilai y terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, E[X | Y = 0] = 0,462 dan E[X | Y = 1] = 1,143 (naik drastis!) → dipastikan ρ > 0. Latihan: cek arah hubungan dari tabel [0,1, 0,2; 0,3, 0,1; 0,2, 0,1] dengan menghitung E[X|Y=0] vs. E[X|Y=1].</p>

  <h4>Batas Cakupan</h4>
  <p>Deteksi monotonisitas rata-rata bersyarat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4C secara langsung dengan tanda kovariansi Bab 8. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[X|Y] naik-turun berbentuk huruf U pasti menghasilkan ρ ≠ 0 (bisa tetap 0!).</p>

  </details>

  <details>
  <summary><h3>C. Mengenali Hubungan Kuat Nonlinier yang Tidak Terdeteksi ρ</h3></summary>

  <p><strong>Catatan:</strong> Melatih kewaspadaan agar pembaca tidak tertipu oleh angka ρ ≈ 0 pada data simetris berbentuk lengkung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui kapan grafik tebaran titik (scatter plot) harus diperiksa di samping angka ρ.</p>

  <h4>Poin bahasan</h4>
  <p>Pola huruf U, huruf V, dan lingkaran; keterbatasan korelasi Pearson.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pola simetris Y = (X − μ_X)², ρ = 0 walaupun Y dapat diramal 100% dari X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa tabel distribusi atau distribusi bersyarat lengkap bila ρ ≈ 0 sebelum menyatakan tidak ada hubungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada mesin yang rusak baik saat suhu terlalu dingin maupun terlalu panas (pola U), korelasi linier antara suhu dan kerusakan mendekati 0 meski suhu adalah pemicu utama! Latihan: jelaskan mengapa E[Y|X] tetap berubah-ubah walaupun ρ = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin literasi statistik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 8D dan Bab 12B. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyingkirkan variabel penting hanya karena nilai korelasi liniernya dekat nol.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir Besar |ρ| dari Selisih Tabel Asli vs. Independen</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan besar selisih δ_{ij} = p_{ij} − p_X p_Y dengan perkiraan kasar kekuatan korelasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa semakin besar selisih (asli − bebas) dibanding SD masing-masing, semakin dekat |ρ| ke 1.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk tabel 2×2, rumus indah: Cov = ad − bc (determinan 2×2 tabel!) dan ρ = (ad − bc) / √(p_X(0)p_X(1)p_Y(0)p_Y(1)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel 2×2 [[a, b], [c, d]]: Cov(X, Y) = a·d − b·c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tabel 2×2 biner, cukup hitung determinan a·d − b·c untuk langsung mengetahui tanda dan besar kovariansi!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel 2×2 [[0,40, 0,10], [0,20, 0,30]], diperoleh ad − bc = 0,12 − 0,02 = +0,10 (positif!). Karena marjinal keduanya [0,5; 0,5], SD keduanya 0,5 sehingga ρ = 0,10 / 0,25 = +0,40! Latihan: cek rumus ad − bc pada tabel independen [[0,24, 0,16], [0,36, 0,24]].</p>

  <h4>Batas Cakupan</h4>
  <p>Trik determinan super bersih khusus untuk tabel 2×2 biner {0, 1}².</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat pengecekan pada latihan Bab 13–14. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus ad − bc pada tabel 2×2 yang nilainya bukan {0, 1} (bila {x₁, x₂} × {y₁, y₂}, kalikan dengan (x₂−x₁)(y₂−y₁)).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Empat Langkah Membaca Hubungan Dua Variabel</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 16 dengan protokol ringkas sebelum menyusun laporan tabel lengkap Bab 17–18.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai keberadaan, arah, bentuk, dan kekuatan hubungan secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <p>Empat langkah: (1) cek sel nol/support; (2) lihat pola diagonal &amp; E[X|Y]; (3) hitung Cov &amp; ρ; (4) tafsirkan tanpa klaim kausalitas tergesa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis lengkap = visual tabel + uji bebas + Cov/ρ + tafsir konteks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat langkah secara berurutan pada setiap tabel bersama baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, (1) tak ada sel 0 tapi p(0,0) ≠ 0,325 → bergantung; (2) E[X|Y] naik 0,46 → 1,14 → positif; (3) Cov = +0,155, ρ = +0,416 → positif sedang; (4) perlu periksa penyebab bersama seperti getaran mesin. Latihan: jalankan protokol 4 langkah pada tabel 2×2 subbab D.</p>

  <h4>Batas Cakupan</h4>
  <p>Protokol kerja praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca ke rangkuman Bab 17 dan kajian kasus penutup Bab 18. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke angka ρ tanpa memeriksa apakah hubungan yang ada linier atau melengkung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tabel bersama lengkap</h2></summary>

<p><em>Konteks bab:</em> Bab 17 membahas <strong>Tabel bersama lengkap</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Anatomi Tabel Bersama Lengkap (Sel, Marjinal, Momen)</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan templat lembar kerja satu halaman yang merangkum seluruh angka kunci dari sebuah distribusi bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel 3×2 lengkap berisi sel p_{ij}, total baris p_X, total kolom p_Y, dan blok ringkasan 5 momen dasar.</p>

  <h4>Poin bahasan</h4>
  <p>Integrasi PMF bersama, marjinal, E[X], E[Y], Var(X), Var(Y), E[XY], Cov, ρ, dan Var(X ± Y).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu lembar kerja terpadu meminimalkan salah salin antar langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin kisi p_{ij}; lengkapi margin kanan dan bawah; buat kotak kecil di bawah berisi seluruh momen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lembar kerja lengkap tabel cacat acuan: p_X = [0,50; 0,30; 0,20], p_Y = [0,65; 0,35], E[X]=0,70, E[Y]=0,35, Var(X)=0,61, Var(Y)=0,2275, E[XY]=0,40, Cov=+0,155, ρ=+0,416, Var(X+Y)=1,1475, Var(X−Y)=0,5275. Latihan: susun lembar kerja identik untuk p(x, y) = (x + y)/12 pada {1, 2}².</p>

  <h4>Batas Cakupan</h4>
  <p>Templat rujukan utama buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh rumus Bab 2–11 dalam satu pandangan. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan baris pengecekan jumlah total = 1,00 pada sudut kanan bawah.</p>

  </details>

  <details>
  <summary><h3>B. Menambahkan Tabel Bersyarat X|Y dan Y|X</h3></summary>

  <p><strong>Catatan:</strong> Melengkapi lembar kerja dengan dua tabel turunan bersyarat yang langsung menjawab soal 'jika diketahui...'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan distribusi bersyarat kedua arah berdampingan beserta harapan bersyaratnya.</p>

  <h4>Poin bahasan</h4>
  <p>Baris E[X | Y = y] dan kolom E[Y | X = x]; verifikasi Hukum Ekspektasi Total dua arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_y E[X | Y = y] p_Y(y) = E[X] dan Σ_x E[Y | X = x] p_X(x) = E[Y].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi tiap kolom untuk X|Y dan tiap baris untuk Y|X; tambahkan baris rata-rata bersyarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tabel cacat acuan, E[Y | X = 0] = 0,10/0,50 = 0,20; E[Y | X = 1] = 0,10/0,30 ≈ 0,333; E[Y | X = 2] = 0,15/0,20 = 0,75. Cek total: 0,20(0,50) + (1/3)(0,30) + 0,75(0,20) = 0,10 + 0,10 + 0,15 = 0,35 = E[Y]! Latihan: verifikasi tren naik E[Y | X] terhadap korelasi positif +0,416.</p>

  <h4>Batas Cakupan</h4>
  <p>Melengkapi tabel lengkap tanpa menambah teori baru.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dengan kajian kasus Bab 18. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah setiap kolom bersyarat berjumlah tepat 1.</p>

  </details>

  <details>
  <summary><h3>C. Tabel Ringkasan Aturan Aljabar Dua Variabel</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun semua rumus wajib Buku 08 dalam satu daftar referensi saku siap pakai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rumus yang selalu berlaku vs. yang membutuhkan syarat saling bebas.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar 8 identitas: marjinal, bersyarat, bebas, E[aX+bY], E[XY], Cov, ρ, dan Var(aX+bY).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa syarat bebas: E[X+Y], Cov = E[XY]−E[X]E[Y], Var(X±Y) = Var(X)+Var(Y)±2Cov. Butuh bebas: p=p_X p_Y, E[XY]=E[X]E[Y].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kolom 'Syarat' setiap kali hendak menyederhanakan rumus dari tabel ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika soal tidak menyebut 'independen', jangan sekali-kali menghapus suku 2Cov(X, Y) dari Var(X + Y). Latihan: beri tanda centang atau silang pada 5 rumus jika diketahui X dan Y saling bergantung.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan referensi cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman terakhir sebelum studi kasus Bab 18. Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan versi sederhana (tanpa Cov) saat asumsi independensi tidak terpenuhi.</p>

  </details>

  <details>
  <summary><h3>D. Tabel Referensi Kasus Khusus: 2×2 dan Indikator</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan rumus pintas bersih ketika X dan Y keduanya hanya bernilai 0 atau 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Cov, ρ, dan uji kebebasan pada dua variabel indikator I_A dan I_B dalam satu baris.</p>

  <h4>Poin bahasan</h4>
  <p>Cov(I_A, I_B) = P(A ∩ B) − P(A)P(B); ekuivalensi Cov = 0 ⇔ I_A ⊥ I_B khusus untuk 2×2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cov(I_A, I_B) = P(A ∩ B) − P(A) P(B) = a d − b c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta luar biasa bahwa untuk dua variabel biner saja, tidak berkorelasi tepat setara dengan saling bebas!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada peristiwa A (peluang 0,5) dan B (peluang 0,4) dengan P(A ∩ B) = 0,2, diperoleh Cov(I_A, I_B) = 0,2 − 0,2 = 0 sehingga A dan B pasti saling bebas! Latihan: hitung Cov dan ρ bila P(A ∩ B) = 0,3.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk pasangan variabel biner {0, 1} × {0, 1}.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep peubah indikator Buku 07 Bab 11 ke Buku 08. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi sifat 'Cov = 0 ⇔ bebas' ke tabel 3×3 atau variabel kontinu umum.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Audit Akhir Lembar Kerja Dua Variabel</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan 5 pemeriksaan cepat untuk memastikan seluruh angka di lembar kerja konsisten.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi lembar kerja dari ujung ke ujung dalam waktu kurang dari satu menit.</p>

  <h4>Poin bahasan</h4>
  <p>Cek 1: Σ p = 1; Cek 2: Σ p_X = Σ p_Y = 1; Cek 3: Tower Property cocok; Cek 4: Var ≥ 0; Cek 5: −1 ≤ ρ ≤ 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelima pemeriksaan ini menangkap hampir semua kesalahan aritmatika yang mungkin terjadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Centang satu per satu setelah menyelesaikan perhitungan tabel lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila Var(X − Y) yang dihitung menghasilkan angka negatif, pasti terjadi kesalahan tanda pada −2Cov atau kesalahan pada Var(X), Var(Y). Latihan: gunakan 5 cek untuk mengaudit lembar kerja tabel Bab 13A.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 17 sebelum kajian kasus terakhir Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin kerja bagi kajian kasus Bab 18. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyerahkan hasil perhitungan tanpa memeriksa kelima invariansi dasar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus sebaran dua jenis kerusakan</h2></summary>

<p><em>Konteks bab:</em> Bab 18 membahas <strong>Kajian kasus sebaran dua jenis kerusakan</strong> dalam buku <em>Dua Variabel Acak Diskrit: Bersama, Marjinal, dan Ketergantungan</em> (Bidang 01. Matematika, cabang 10. Probabilitas, rumpun 02. Variabel Acak Diskrit) dengan penekanan pada tabel dua arah, marjinal, bersyarat, uji kebebasan, kovariansi, korelasi, dan varian jumlah dua peubah beserta contoh numerik terhitung.</p>

  <details>
  <summary><h3>A. Profil Kerusakan Ringan (X) dan Berat (Y) di Pabrik Kemasan</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan seluruh alat dari Bab 1–17 dalam satu kajian kasus mutu lengkap memakai tabel acuan 3×2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan ulang masalah kualitas dengan dua tingkat keparahan kerusakan dan mengecek ekspektasi dasar masing-masing.</p>

  <h4>Poin bahasan</h4>
  <p>X ∈ {0, 1, 2} (ringan), Y ∈ {0, 1} (berat); total 1.000 kotak inspeksi; tabel peluang bersama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = 0,70, E[Y] = 0,35, Var(X) = 0,61, Var(Y) = 0,2275, SD(X) ≈ 0,781, SD(Y) ≈ 0,477.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan proporsi ke hitungan per 1.000 kotak agar tim produksi mudah memahami (misal 400 kotak sempurna, 150 kotak mengalami 2 ringan + 1 berat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 1.000 kotak, tercatat (0,0)=400, (0,1)=100, (1,0)=200, (1,1)=100, (2,0)=50, (2,1)=150. Artinya 350 kotak punya kerusakan berat dan 250 kotak mengalami kedua jenis kerusakan sekaligus! Latihan: hitung berapa kotak yang memiliki minimal satu kerusakan apa pun (X + Y ≥ 1 → 600 kotak).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis edukasional yang melanjutkan semangat Buku 07 Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 08 dengan aplikasi nyata. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganalisis laporan 500 kotak cacat ringan dan 350 kotak cacat berat secara terpisah sehingga tidak melihat 150 kotak yang mengalami keduanya sekaligus.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan Ketergantungan dan Sinyal Peringatan Dini</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan manfaat bisnis nyata peluang bersyarat: memakai cacat ringan yang mudah dilihat sebagai peringatan dini cacat berat tersembunyi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(Y = 1 | X = 0), P(Y = 1 | X = 1), dan P(Y = 1 | X = 2) serta korelasi ρ = +0,416.</p>

  <h4>Poin bahasan</h4>
  <p>Risiko relatif cacat berat saat X = 2 vs. X = 0; bukti kuat asosiasi positif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(Y=1|X=0) = 20%; P(Y=1|X=1) = 33,3%; P(Y=1|X=2) = 75%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga peluang bersyarat terhadap rata-rata populasi P(Y = 1) = 35%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak tanpa cacat ringan hanya berpeluang 20% mengandung cacat berat, tetapi begitu terlihat 2 cacat ringan di luar kotak, peluang ada cacat berat di dalamnya melonjak menjadi 75% (hampir 4× lebih tinggi!). Latihan: hitung pula bagaimana E[X | Y = 1] dibandingkan dengan E[X | Y = 0].</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar keputusan inspeksi bertingkat (risk-based inspection).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 4A, Bab 5A, dan Bab 9A. Sumber: Bertsekas &amp; Tsitsiklis (2008); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira korelasi sedang ρ = +0,416 terlalu lemah untuk berguna secara operasional padahal lonjakan risikonya 20% → 75% sangat besar!</p>

  </details>

  <details>
  <summary><h3>C. Menghitung Total Kerusakan dan Biaya Rework Gabungan</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan estimasi biaya bila manajemen mengasumsikan X dan Y independen vs. memakai kovariansi sebenarnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung E[C] dan SD(C) untuk biaya perbaikan C = 20X + 100Y (ribuan rupiah per kotak).</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan Var(C) aktual (dengan Cov = +0,155) vs. Var(C) naif (Cov = 0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[C] = 20(0,70) + 100(0,35) = Rp49.000/kotak; Var(C) aktual = 400(0,61) + 10.000(0,2275) + 4.000(0,155) = 3.139 (SD ≈ Rp56.027).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih SD(C) aktual dibanding asumsi bebas (√2.519 ≈ Rp50.190) untuk melihat seberapa besar risiko tersembunyi akibat mengabaikan kovariansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: asumsi bebas meremehkan fluktuasi biaya perbaikan sebesar Rp5.837/kotak (+11,6% lebih besar pada kondisi nyata!). Untuk 100 kotak, risiko anggaran melonjak akibat korelasi positif. Latihan: hitung SD(total biaya) untuk 1 kontainer berisi 100 kotak independen (10 × 56.027 ≈ Rp560 ribu).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung Bab 10D dalam keputusan anggaran mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan konsekuensi finansial nyata apabila melupakan suku 2ab Cov(X, Y). Sumber: Feller (1968); Blitzstein &amp; Hwang (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung anggaran risiko dengan menganggap kerusakan ringan dan berat independen.</p>

  </details>

  <details>
  <summary><h3>D. Simulasi Strategi Inspeksi Berbasis Cacat Ringan</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi aturan praktis: periksa penuh bagian dalam hanya pada kotak yang memiliki ≥ 1 cacat ringan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung berapa persen kotak yang diperiksa dan berapa persen cacat berat yang berhasil tertangkap.</p>

  <h4>Poin bahasan</h4>
  <p>Biaya inspeksi vs. tingkat deteksi; sensitivitas dan efisiensi pemeriksaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diperiksa (X ≥ 1): 50% dari total kotak; cacat berat tertangkap (X ≥ 1, Y = 1): 0,25 / 0,35 ≈ 71,4%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi jumlah sel (X ≥ 1, Y = 1) dengan total kolom Y = 1 untuk mendapatkan daya tangkap aturan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hanya dengan membuka separuh kotak (X ≥ 1), tim mutu menangkap 250 dari 350 cacat berat (71,4%). Bila difokuskan hanya pada X = 2 (20% kotak), 150 dari 350 cacat berat (42,9%) sudah tertangkap! Latihan: hitung berapa kotak yang lolos membawa cacat berat di bawah masing-masing aturan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan praktis distribusi bersama pada desain alur kerja mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara harmonis ide uji saring Buku 05 (Bayes) dengan tabel bersama Buku 08. Sumber: Blitzstein &amp; Hwang (2019); Ross (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memeriksa 20% kotak terbaik secara acak akan memberi hasil tangkapan sama (hanya 20%, jauh kalah dari 42,9%).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Temuan Buku 08 dan Transisi ke Buku Berikutnya</h3></summary>

  <p><strong>Catatan:</strong> Menutup seluruh Buku 08 dengan menyintesis kekuatan analisis dua variabel diskret dan peta jalan ke rumpun berikutnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kompetensi utama (bersama, marjinal, bersyarat, bebas, Cov, ρ, Var(X ± Y)) dan transisi ke distribusi bernama khusus.</p>

  <h4>Poin bahasan</h4>
  <p>Rantai lengkap: Tabel bersama → Marjinal → Bersyarat/Uji bebas → Paket 5 momen → Cov/ρ → Risiko gabungan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah lanjut rumpun 02: memahami model distribusi diskret bernama (Binomial, Poisson, Hipergeometrik) pada buku-buku berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar kerja Bab 17 sebagai rujukan baku tiap kali menghadapi dua variabel acak diskret berkorelasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada masalah cacat ini, jika kita ingin memodelkan berapa banyak cacat ringan yang muncul dalam 100 titik pemeriksaan, kita beralih ke distribusi Binomial dan Poisson di buku berikutnya pada rumpun 02. Latihan: sebutkan satu perbedaan paling penting antara Buku 07 dan Buku 08.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku; tidak membahas distribusi kontinu bersama (rumpun 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 08 dan mengantar estafet ke Buku 09 pada rumpun 02. Variabel Acak Diskrit. Sumber: Ross (2019); Bertsekas &amp; Tsitsiklis (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pemeriksaan ketergantungan (Cov/ρ) ketika mulai menggabungkan beberapa distribusi diskret bernama di buku-buku berikutnya.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (Edisi ke-2). Belmont, MA: Athena Scientific.</li>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
  <li>Feller, W. (1968). <em>An Introduction to Probability Theory and Its Applications</em> (Vol. 1, Edisi ke-3). New York: Wiley.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (Edisi ke-10, Global Edition). Hoboken, NJ: Pearson.</li>
</ul>

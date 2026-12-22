<h1>Keprimaan dan Teorema Dasar Aritmatika</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> keprimaan, Teorema Dasar Aritmatika, Lemma Euclid, uji bagi hingga akar kuadrat, serta banyak pembagi; pohon faktor hitungan sekolahnya menjadi milik cabang Aritmatika Buku 12, distribusi prima lanjutan menjadi milik Buku 04, dan faktorisasi algoritmik komputasionalnya menjadi milik cabang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan bilangan prima</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan bilangan prima p lebih dari 1 yang hanya memiliki pembagi positif 1 dan dirinya sendiri.</p>

  <details>
  <summary><h3>A. Hanya dua pembagi positif</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Hanya dua pembagi positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menghitung Hanya dua pembagi positif pada Gagasan bilangan prima secara tepat (unit 1.1).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut mengilustrasikan langkah kerja Hanya dua pembagi positif pada soal Gagasan bilangan prima (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Teorema Dasar Aritmatika pada Hanya dua pembagi positif menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Hanya dua pembagi positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 1.1: Faktorisasi prima kanonik 24 = 2^3 · 3; maka banyaknya pembagi positifnya τ(24) = 8 dengan batas uji prima √24 ≈ 4.90. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 36.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Hanya dua pembagi positif merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Hanya dua pembagi positif mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Hanya dua pembagi positif.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 1.2: menguraikan gagasan Contoh kasus guna mendukung Gagasan bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menelaah struktur Contoh kasus serta kaitannya pada Gagasan bilangan prima (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Fungsi banyak pembagi τ(n) pada Contoh kasus menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 1.2: Faktorisasi prima kanonik 27 = 3^3; maka banyaknya pembagi positifnya τ(27) = 4 dengan batas uji prima √27 ≈ 5.20. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 41.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Contoh kasus menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Latihan Contoh kasus menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 1.3, mahasiswa dapat menghitung Memeriksa hasil di lingkungan Gagasan bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Diskusi menyelidiki contoh konkret Memeriksa hasil sesuai panduan (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Lemma Euclid pada Memeriksa hasil menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 1.3: Faktorisasi prima kanonik 30 = 2 · 3 · 5; maka banyaknya pembagi positifnya τ(30) = 8 dengan batas uji prima √30 ≈ 5.48. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 46.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Memeriksa hasil menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Kerangka Memeriksa hasil menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguraikan Menyimpulkan pada Gagasan bilangan prima secara tepat (unit 1.4).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut mengilustrasikan langkah kerja Menyimpulkan pada soal Gagasan bilangan prima (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Teorema Dasar Aritmatika pada Menyimpulkan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 1.4: Faktorisasi prima kanonik 33 = 3 · 11; maka banyaknya pembagi positifnya τ(33) = 4 dengan batas uji prima √33 ≈ 5.74. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 51.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Menyimpulkan menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Tahap Menyimpulkan memperkuat konsistensi notasi antarunit sejak Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguraikan Latihan memfaktorkan pada Gagasan bilangan prima secara tepat (unit 1.5).</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengukur peran Latihan memfaktorkan dalam kerangka Gagasan bilangan prima menurut (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen p-adik v_p(n) dalam Latihan memfaktorkan mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Latihan memfaktorkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 1.5: Faktorisasi prima kanonik 36 = 2^2 · 3^2; maka banyaknya pembagi positifnya τ(36) = 9 dengan batas uji prima √36 ≈ 6.00. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 56.</p>
  <h4>Batas Cakupan</h4><p>Fokus Latihan memfaktorkan terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Penerapan Latihan memfaktorkan memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 1 sebagai bilangan prima pada Latihan memfaktorkan, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 1.6: membuktikan gagasan Memeriksa keprimaan guna mendukung Gagasan bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Diskusi membedakan contoh konkret Memeriksa keprimaan sesuai panduan (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Eksponen p-adik v_p(n) dalam Memeriksa keprimaan mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 1.6: Faktorisasi prima kanonik 39 = 3 · 13; maka banyaknya pembagi positifnya τ(39) = 4 dengan batas uji prima √39 ≈ 6.24. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 61.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Memeriksa keprimaan menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Memeriksa keprimaan mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Uji keprimaan sederhana</h2></summary>
<p><strong>Catatan:</strong> Menguraikan uji pembagian percobaan (trial division) cukup hingga √n untuk menentukan keprimaan n.</p>

  <details>
  <summary><h3>A. Mencoba pembagi sampai akar</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Mencoba pembagi sampai akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguji Mencoba pembagi sampai akar pada Uji keprimaan sederhana secara tepat (unit 2.1).</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengilustrasikan peran Mencoba pembagi sampai akar dalam kerangka Uji keprimaan sederhana menurut (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas uji √n pada Mencoba pembagi sampai akar didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Mencoba pembagi sampai akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 2.1: Faktorisasi prima kanonik 42 = 2 · 3 · 7; maka banyaknya pembagi positifnya τ(42) = 8 dengan batas uji prima √42 ≈ 6.48. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 66.</p>
  <h4>Batas Cakupan</h4><p>Fokus Mencoba pembagi sampai akar terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Hasil Mencoba pembagi sampai akar menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Memasukkan angka 1 sebagai bilangan prima pada Mencoba pembagi sampai akar, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 2.2: menaksir gagasan Contoh kasus guna mendukung Uji keprimaan sederhana.</p>
  <h4>Poin bahasan</h4><p>Uraian ini merinci struktur Contoh kasus serta kaitannya pada Uji keprimaan sederhana (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Eksponen p-adik v_p(n) dalam Contoh kasus mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 2.2: Faktorisasi prima kanonik 45 = 3^2 · 5; maka banyaknya pembagi positifnya τ(45) = 6 dengan batas uji prima √45 ≈ 6.71. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 71.</p>
  <h4>Batas Cakupan</h4><p>Kajian Contoh kasus bekerja pada bilangan bulat positif lebih dari 1 tanpa domain faktorisasi unik lain.</p>
  <h4>Keterkaitan</h4><p>Latihan Contoh kasus menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 2.3 mencakup kecakapan menguraikan aspek Memeriksa hasil tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menegaskan struktur Memeriksa hasil serta kaitannya pada Uji keprimaan sederhana (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas uji √n pada Memeriksa hasil didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 2.3: Faktorisasi prima kanonik 48 = 2^4 · 3; maka banyaknya pembagi positifnya τ(48) = 10 dengan batas uji prima √48 ≈ 6.93. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 76.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Memeriksa hasil melengkapi keseluruhan rangkaian materi menuju Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguraikan Menyimpulkan pada Uji keprimaan sederhana secara tepat (unit 2.4).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menegaskan langkah kerja Menyimpulkan pada soal Uji keprimaan sederhana (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Lemma Euclid pada Menyimpulkan menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 2.4: Faktorisasi prima kanonik 51 = 3 · 17; maka banyaknya pembagi positifnya τ(51) = 4 dengan batas uji prima √51 ≈ 7.14. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 81.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Menyimpulkan dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Kerangka Menyimpulkan menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 2.5 mencakup kecakapan menguraikan aspek Memeriksa keprimaan tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut merinci langkah kerja Memeriksa keprimaan pada soal Uji keprimaan sederhana (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Teorema Dasar Aritmatika pada Memeriksa keprimaan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Untuk bukti Euclid tak berhingga prima pada Memeriksa keprimaan, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 2.5: Faktorisasi prima kanonik 54 = 2 · 3^3; maka banyaknya pembagi positifnya τ(54) = 8 dengan batas uji prima √54 ≈ 7.35. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 86.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Memeriksa keprimaan menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Tahap Memeriksa keprimaan memperkuat konsistensi notasi antarunit sejak Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Banyaknya pembagi</h2></summary>
<p><strong>Catatan:</strong> Menurunkan rumus banyaknya pembagi positif τ(n) = Π(e_i + 1) dari faktorisasi prima n.</p>

  <details>
  <summary><h3>A. Mengapa cukup sampai akar</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Mengapa cukup sampai akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menaksir Mengapa cukup sampai akar untuk kasus Banyaknya pembagi (3.1).</p>
  <h4>Poin bahasan</h4><p>Bahasan memperkuat Mengapa cukup sampai akar di Banyaknya pembagi, disertai rujukan ringkas (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Teorema Dasar Aritmatika pada Mengapa cukup sampai akar menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Untuk bukti Euclid tak berhingga prima pada Mengapa cukup sampai akar, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 3.1: Faktorisasi prima kanonik 57 = 3 · 19; maka banyaknya pembagi positifnya τ(57) = 4 dengan batas uji prima √57 ≈ 7.55. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 91.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Mengapa cukup sampai akar.</p>
  <h4>Keterkaitan</h4><p>Latihan Mengapa cukup sampai akar menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 1 sebagai bilangan prima pada Mengapa cukup sampai akar, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 3.2 mencakup kecakapan merumuskan aspek Contoh kasus tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menjabarkan peran Contoh kasus dalam kerangka Banyaknya pembagi menurut (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Lemma Euclid pada Contoh kasus menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 3.2: Faktorisasi prima kanonik 60 = 2^2 · 3 · 5; maka banyaknya pembagi positifnya τ(60) = 12 dengan batas uji prima √60 ≈ 7.75. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 96.</p>
  <h4>Batas Cakupan</h4><p>Fokus Contoh kasus terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Kerangka Contoh kasus menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Memasukkan angka 1 sebagai bilangan prima pada Contoh kasus, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 3.3 mencakup kecakapan menguraikan aspek Memeriksa hasil tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menyelidiki langkah kerja Memeriksa hasil pada soal Banyaknya pembagi (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Teorema Dasar Aritmatika pada Memeriksa hasil menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 3.3: Faktorisasi prima kanonik 63 = 3^2 · 7; maka banyaknya pembagi positifnya τ(63) = 6 dengan batas uji prima √63 ≈ 7.94. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 101.</p>
  <h4>Batas Cakupan</h4><p>Fokus Memeriksa hasil terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Memeriksa hasil berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menentukan Menyimpulkan pada Banyaknya pembagi secara tepat (unit 3.4).</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengukur struktur Menyimpulkan serta kaitannya pada Banyaknya pembagi (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Fungsi banyak pembagi τ(n) pada Menyimpulkan menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 3.4: Faktorisasi prima kanonik 66 = 2 · 3 · 11; maka banyaknya pembagi positifnya τ(66) = 8 dengan batas uji prima √66 ≈ 8.12. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 106.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Menyimpulkan berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Memasukkan angka 1 sebagai bilangan prima pada Menyimpulkan, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih merumuskan Mencatat hasil untuk kasus Banyaknya pembagi (3.5).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menjelaskan langkah kerja Mencatat hasil pada soal Banyaknya pembagi (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Fungsi banyak pembagi τ(n) pada Mencatat hasil menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 3.5: Faktorisasi prima kanonik 69 = 3 · 23; maka banyaknya pembagi positifnya τ(69) = 4 dengan batas uji prima √69 ≈ 8.31. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 111.</p>
  <h4>Batas Cakupan</h4><p>Fokus Mencatat hasil terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Tahap Mencatat hasil memperkuat konsistensi notasi antarunit sejak Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Memasukkan angka 1 sebagai bilangan prima pada Mencatat hasil, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Lemma Euclid</h2></summary>
<p><strong>Catatan:</strong> Membuktikan Lemma Euclid: jika p prima dan p | ab, maka p | a atau p | b.</p>

  <details>
  <summary><h3>A. Bila prima membagi hasil kali</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Bila prima membagi hasil kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 4.1: menganalisis gagasan Bila prima membagi hasil kali guna mendukung Lemma Euclid.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menjelaskan langkah kerja Bila prima membagi hasil kali pada soal Lemma Euclid (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Batas uji √n pada Bila prima membagi hasil kali didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Bila prima membagi hasil kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 4.1: Faktorisasi prima kanonik 72 = 2^3 · 3^2; maka banyaknya pembagi positifnya τ(72) = 12 dengan batas uji prima √72 ≈ 8.49. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 116.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Bila prima membagi hasil kali menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Bila prima membagi hasil kali berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 1 sebagai bilangan prima pada Bila prima membagi hasil kali, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 4.2 mencakup kecakapan memverifikasi aspek Contoh kasus tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Diskusi membandingkan contoh konkret Contoh kasus sesuai panduan (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Bilangan prima p dalam Contoh kasus ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 4.2: Faktorisasi prima kanonik 75 = 3 · 5^2; maka banyaknya pembagi positifnya τ(75) = 6 dengan batas uji prima √75 ≈ 8.66. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 121.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Latihan Contoh kasus menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menguraikan Memeriksa hasil untuk kasus Lemma Euclid (4.3).</p>
  <h4>Poin bahasan</h4><p>Bahasan membandingkan Memeriksa hasil di Lemma Euclid, disertai rujukan ringkas (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas uji √n pada Memeriksa hasil didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Untuk bukti Euclid tak berhingga prima pada Memeriksa hasil, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 4.3: Faktorisasi prima kanonik 78 = 2 · 3 · 13; maka banyaknya pembagi positifnya τ(78) = 8 dengan batas uji prima √78 ≈ 8.83. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 126.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Memeriksa hasil merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Penerapan Memeriksa hasil memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Memasukkan angka 1 sebagai bilangan prima pada Memeriksa hasil, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguraikan Menyimpulkan pada Lemma Euclid secara tepat (unit 4.4).</p>
  <h4>Poin bahasan</h4><p>Bahasan menjelaskan Menyimpulkan di Lemma Euclid, disertai rujukan ringkas (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Teorema Dasar Aritmatika pada Menyimpulkan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 4.4: Faktorisasi prima kanonik 81 = 3^4; maka banyaknya pembagi positifnya τ(81) = 5 dengan batas uji prima √81 ≈ 9.00. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 131.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Menyimpulkan merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Menyimpulkan melengkapi keseluruhan rangkaian materi menuju Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 4.5 menuntut kemampuan menjelaskan Latihan memfaktorkan secara runtut.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menyelidiki sifat inti Latihan memfaktorkan untuk kebutuhan Lemma Euclid (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima p dalam Latihan memfaktorkan ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Latihan memfaktorkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 4.5: Faktorisasi prima kanonik 84 = 2^2 · 3 · 7; maka banyaknya pembagi positifnya τ(84) = 12 dengan batas uji prima √84 ≈ 9.17. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 136.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Latihan memfaktorkan menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Kerangka Latihan memfaktorkan menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Latihan memfaktorkan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 4.6 mencakup kecakapan menguji aspek Memeriksa keprimaan tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menegaskan langkah kerja Memeriksa keprimaan pada soal Lemma Euclid (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Eksponen p-adik v_p(n) dalam Memeriksa keprimaan mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 4.6: Faktorisasi prima kanonik 87 = 3 · 29; maka banyaknya pembagi positifnya τ(87) = 4 dengan batas uji prima √87 ≈ 9.33. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 141.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Memeriksa keprimaan ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Tahap Memeriksa keprimaan memperkuat konsistensi notasi antarunit sejak Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Teorema dasar aritmatika</h2></summary>
<p><strong>Catatan:</strong> Merumuskan dan membuktikan keberadaan serta ketunggalan Teorema Dasar Aritmatika (TDA).</p>

  <details>
  <summary><h3>A. Keberadaan faktorisasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Keberadaan faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih memetakan Keberadaan faktorisasi untuk kasus Teorema dasar aritmatika (5.1).</p>
  <h4>Poin bahasan</h4><p>Uraian ini menelaah struktur Keberadaan faktorisasi serta kaitannya pada Teorema dasar aritmatika (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Teorema Dasar Aritmatika pada Keberadaan faktorisasi menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Keberadaan faktorisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 5.1: Faktorisasi prima kanonik 90 = 2 · 3^2 · 5; maka banyaknya pembagi positifnya τ(90) = 12 dengan batas uji prima √90 ≈ 9.49. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 146.</p>
  <h4>Batas Cakupan</h4><p>Kajian Keberadaan faktorisasi bekerja pada bilangan bulat positif lebih dari 1 tanpa domain faktorisasi unik lain.</p>
  <h4>Keterkaitan</h4><p>Prinsip Keberadaan faktorisasi memberi jembatan logis dari pengantar menuju pendalaman pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Keberadaan faktorisasi.</p>
  </details>

  <details>
  <summary><h3>B. Ketunggalan faktorisasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Ketunggalan faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 5.2 mencakup kecakapan merumuskan aspek Ketunggalan faktorisasi tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menegaskan langkah kerja Ketunggalan faktorisasi pada soal Teorema dasar aritmatika (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima p dalam Ketunggalan faktorisasi ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Ketunggalan faktorisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 5.2: Faktorisasi prima kanonik 93 = 3 · 31; maka banyaknya pembagi positifnya τ(93) = 4 dengan batas uji prima √93 ≈ 9.64. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 151.</p>
  <h4>Batas Cakupan</h4><p>Unit Ketunggalan faktorisasi dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Gagasan Ketunggalan faktorisasi melanjutkan Bab 4 dan langsung dipakai pada pengerjaan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Ketunggalan faktorisasi.</p>
  </details>

  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 5.3: memverifikasi gagasan Contoh kasus guna mendukung Teorema dasar aritmatika.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menjelaskan struktur Contoh kasus serta kaitannya pada Teorema dasar aritmatika (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Eksponen p-adik v_p(n) dalam Contoh kasus mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Untuk bukti Euclid tak berhingga prima pada Contoh kasus, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 5.3: Faktorisasi prima kanonik 96 = 2^5 · 3; maka banyaknya pembagi positifnya τ(96) = 12 dengan batas uji prima √96 ≈ 9.80. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 156.</p>
  <h4>Batas Cakupan</h4><p>Unit Contoh kasus dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Latihan Contoh kasus menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih mengevaluasi Memeriksa hasil untuk kasus Teorema dasar aritmatika (5.4).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut membedakan langkah kerja Memeriksa hasil pada soal Teorema dasar aritmatika (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Teorema Dasar Aritmatika pada Memeriksa hasil menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Untuk bukti Euclid tak berhingga prima pada Memeriksa hasil, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 5.4: Faktorisasi prima kanonik 99 = 3^2 · 11; maka banyaknya pembagi positifnya τ(99) = 6 dengan batas uji prima √99 ≈ 9.95. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 161.</p>
  <h4>Batas Cakupan</h4><p>Unit Memeriksa hasil dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Penerapan Memeriksa hasil memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 5.5, mahasiswa dapat merumuskan Memeriksa keprimaan di lingkungan Teorema dasar aritmatika.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menelaah peran Memeriksa keprimaan dalam kerangka Teorema dasar aritmatika menurut (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Batas uji √n pada Memeriksa keprimaan didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 5.5: Faktorisasi prima kanonik 102 = 2 · 3 · 17; maka banyaknya pembagi positifnya τ(102) = 8 dengan batas uji prima √102 ≈ 10.10. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 166.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Memeriksa keprimaan merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Prinsip Memeriksa keprimaan memberi jembatan logis dari pengantar menuju pendalaman pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Faktorisasi contoh bilangan</h2></summary>
<p><strong>Catatan:</strong> Melatih faktorisasi prima kanonik pada berbagai bilangan komposit kecil hingga menengah.</p>

  <details>
  <summary><h3>A. Contoh bilangan kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Contoh bilangan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 6.1 mencakup kecakapan membuktikan aspek Contoh bilangan kecil tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengilustrasikan sifat inti Contoh bilangan kecil untuk kebutuhan Faktorisasi contoh bilangan (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Bilangan prima p dalam Contoh bilangan kecil ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Contoh bilangan kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 6.1: Faktorisasi prima kanonik 105 = 3 · 5 · 7; maka banyaknya pembagi positifnya τ(105) = 8 dengan batas uji prima √105 ≈ 10.25. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 171.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Contoh bilangan kecil merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Contoh bilangan kecil membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Contoh bilangan kecil.</p>
  </details>

  <details>
  <summary><h3>B. Contoh bilangan sedang</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Contoh bilangan sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menguji Contoh bilangan sedang pada Faktorisasi contoh bilangan secara tepat (unit 6.2).</p>
  <h4>Poin bahasan</h4><p>Bahasan memeriksa Contoh bilangan sedang di Faktorisasi contoh bilangan, disertai rujukan ringkas (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Teorema Dasar Aritmatika pada Contoh bilangan sedang menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Contoh bilangan sedang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 6.2: Faktorisasi prima kanonik 108 = 2^2 · 3^3; maka banyaknya pembagi positifnya τ(108) = 12 dengan batas uji prima √108 ≈ 10.39. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 176.</p>
  <h4>Batas Cakupan</h4><p>Uraian Contoh bilangan sedang menekankan ketelitian bukti ketunggalan serta uji pembagi hingga akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Kerangka Contoh bilangan sedang menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Contoh bilangan sedang.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menjelaskan Memeriksa hasil pada Faktorisasi contoh bilangan secara tepat (unit 6.3).</p>
  <h4>Poin bahasan</h4><p>Bahasan mengilustrasikan Memeriksa hasil di Faktorisasi contoh bilangan, disertai rujukan ringkas (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi banyak pembagi τ(n) pada Memeriksa hasil menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 6.3: Faktorisasi prima kanonik 111 = 3 · 37; maka banyaknya pembagi positifnya τ(111) = 4 dengan batas uji prima √111 ≈ 10.54. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 181.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Memeriksa hasil menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Penerapan Memeriksa hasil memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menguji Menyimpulkan untuk kasus Faktorisasi contoh bilangan (6.4).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut memperkuat langkah kerja Menyimpulkan pada soal Faktorisasi contoh bilangan (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Bilangan prima p dalam Menyimpulkan ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 6.4: Faktorisasi prima kanonik 114 = 2 · 3 · 19; maka banyaknya pembagi positifnya τ(114) = 8 dengan batas uji prima √114 ≈ 10.68. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 186.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Latihan Menyimpulkan menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Memasukkan angka 1 sebagai bilangan prima pada Menyimpulkan, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 6.5: mengevaluasi gagasan Mencatat hasil guna mendukung Faktorisasi contoh bilangan.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengilustrasikan sifat inti Mencatat hasil untuk kebutuhan Faktorisasi contoh bilangan (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Lemma Euclid pada Mencatat hasil menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Untuk bukti Euclid tak berhingga prima pada Mencatat hasil, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 6.5: Faktorisasi prima kanonik 117 = 3^2 · 13; maka banyaknya pembagi positifnya τ(117) = 6 dengan batas uji prima √117 ≈ 10.82. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 191.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Mencatat hasil dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Kerangka Mencatat hasil menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Mencatat hasil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Membandingkan dua faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Membandingkan dua bentuk faktorisasi prima untuk mencari FPB (eksponen minimum) dan KPK (eksponen maksimum).</p>

  <details>
  <summary><h3>A. Menggunakan ketunggalan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Menggunakan ketunggalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 7.1 mencakup kecakapan menjelaskan aspek Menggunakan ketunggalan tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengkritisi struktur Menggunakan ketunggalan serta kaitannya pada Membandingkan dua faktorisasi (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Teorema Dasar Aritmatika pada Menggunakan ketunggalan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Menggunakan ketunggalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 7.1: Faktorisasi prima kanonik 120 = 2^3 · 3 · 5; maka banyaknya pembagi positifnya τ(120) = 16 dengan batas uji prima √120 ≈ 10.95. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 196.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Menggunakan ketunggalan merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Penerapan Menggunakan ketunggalan memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Menggunakan ketunggalan.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 7.2, mahasiswa dapat memverifikasi Contoh kasus di lingkungan Membandingkan dua faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut membandingkan langkah kerja Contoh kasus pada soal Membandingkan dua faktorisasi (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Bilangan prima p dalam Contoh kasus ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 7.2: Faktorisasi prima kanonik 123 = 3 · 41; maka banyaknya pembagi positifnya τ(123) = 4 dengan batas uji prima √123 ≈ 11.09. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 201.</p>
  <h4>Batas Cakupan</h4><p>Kajian Contoh kasus bekerja pada bilangan bulat positif lebih dari 1 tanpa domain faktorisasi unik lain.</p>
  <h4>Keterkaitan</h4><p>Hasil Contoh kasus menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 7.3, mahasiswa dapat menyusun Memeriksa hasil di lingkungan Membandingkan dua faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut menjelaskan langkah kerja Memeriksa hasil pada soal Membandingkan dua faktorisasi (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Lemma Euclid pada Memeriksa hasil menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 7.3: Faktorisasi prima kanonik 126 = 2 · 3^2 · 7; maka banyaknya pembagi positifnya τ(126) = 12 dengan batas uji prima √126 ≈ 11.22. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 206.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Memeriksa hasil ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Konsep Memeriksa hasil mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menghitung Menyimpulkan pada Membandingkan dua faktorisasi secara tepat (unit 7.4).</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengkritisi sifat inti Menyimpulkan untuk kebutuhan Membandingkan dua faktorisasi (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima p dalam Menyimpulkan ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 7.4: Faktorisasi prima kanonik 129 = 3 · 43; maka banyaknya pembagi positifnya τ(129) = 4 dengan batas uji prima √129 ≈ 11.36. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 211.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Menyimpulkan dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Menyimpulkan mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 7.5 mencakup kecakapan menguraikan aspek Latihan memfaktorkan tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menjabarkan struktur Latihan memfaktorkan serta kaitannya pada Membandingkan dua faktorisasi (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Batas uji √n pada Latihan memfaktorkan didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Latihan memfaktorkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 7.5: Faktorisasi prima kanonik 132 = 2^2 · 3 · 11; maka banyaknya pembagi positifnya τ(132) = 12 dengan batas uji prima √132 ≈ 11.49. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 216.</p>
  <h4>Batas Cakupan</h4><p>Fokus Latihan memfaktorkan terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Latihan memfaktorkan melengkapi keseluruhan rangkaian materi menuju Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Latihan memfaktorkan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih mengevaluasi Memeriksa keprimaan untuk kasus Membandingkan dua faktorisasi (7.6).</p>
  <h4>Poin bahasan</h4><p>Uraian ini memperkuat struktur Memeriksa keprimaan serta kaitannya pada Membandingkan dua faktorisasi (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima p dalam Memeriksa keprimaan ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 7.6: Faktorisasi prima kanonik 135 = 3^3 · 5; maka banyaknya pembagi positifnya τ(135) = 8 dengan batas uji prima √135 ≈ 11.62. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 221.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Memeriksa keprimaan menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep Memeriksa keprimaan mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Bentuk faktorisasi dan pembagi</h2></summary>
<p><strong>Catatan:</strong> Menentukan seluruh daftar pembagi positif suatu bilangan bulat dari bentuk faktorisasi kanoniknya.</p>

  <details>
  <summary><h3>A. Menyusun semua pembagi</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Menyusun semua pembagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 8.1 menuntut kemampuan menentukan Menyusun semua pembagi secara runtut.</p>
  <h4>Poin bahasan</h4><p>Diskusi memeriksa contoh konkret Menyusun semua pembagi sesuai panduan (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Fungsi banyak pembagi τ(n) pada Menyusun semua pembagi menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Menyusun semua pembagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 8.1: Faktorisasi prima kanonik 138 = 2 · 3 · 23; maka banyaknya pembagi positifnya τ(138) = 8 dengan batas uji prima √138 ≈ 11.75. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 226.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Menyusun semua pembagi menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Kerangka Menyusun semua pembagi menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Menyusun semua pembagi.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 8.2 menuntut kemampuan memetakan Contoh kasus secara runtut.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengilustrasikan sifat inti Contoh kasus untuk kebutuhan Bentuk faktorisasi dan pembagi (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Bilangan prima p dalam Contoh kasus ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 8.2: Faktorisasi prima kanonik 141 = 3 · 47; maka banyaknya pembagi positifnya τ(141) = 4 dengan batas uji prima √141 ≈ 11.87. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 231.</p>
  <h4>Batas Cakupan</h4><p>Uraian Contoh kasus menekankan ketelitian bukti ketunggalan serta uji pembagi hingga akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Tahap Contoh kasus memperkuat konsistensi notasi antarunit sejak Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 8.3: menaksir gagasan Memeriksa hasil guna mendukung Bentuk faktorisasi dan pembagi.</p>
  <h4>Poin bahasan</h4><p>Diskusi menjelaskan contoh konkret Memeriksa hasil sesuai panduan (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Fungsi banyak pembagi τ(n) pada Memeriksa hasil menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 8.3: Faktorisasi prima kanonik 144 = 2^4 · 3^2; maka banyaknya pembagi positifnya τ(144) = 15 dengan batas uji prima √144 ≈ 12.00. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 236.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Memeriksa hasil ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Gagasan Memeriksa hasil melanjutkan Bab 7 dan langsung dipakai pada pengerjaan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 8.4: menganalisis gagasan Menyimpulkan guna mendukung Bentuk faktorisasi dan pembagi.</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengilustrasikan struktur Menyimpulkan serta kaitannya pada Bentuk faktorisasi dan pembagi (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Batas uji √n pada Menyimpulkan didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 8.4: Faktorisasi prima kanonik 147 = 3 · 7^2; maka banyaknya pembagi positifnya τ(147) = 6 dengan batas uji prima √147 ≈ 12.12. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 241.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Latihan Menyimpulkan menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 8.5, mahasiswa dapat menganalisis Memeriksa keprimaan di lingkungan Bentuk faktorisasi dan pembagi.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi merinci sifat inti Memeriksa keprimaan untuk kebutuhan Bentuk faktorisasi dan pembagi (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Batas uji √n pada Memeriksa keprimaan didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 8.5: Faktorisasi prima kanonik 150 = 2 · 3 · 5^2; maka banyaknya pembagi positifnya τ(150) = 12 dengan batas uji prima √150 ≈ 12.25. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 246.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Memeriksa keprimaan.</p>
  <h4>Keterkaitan</h4><p>Penerapan Memeriksa keprimaan memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bilangan prima tak berhingga</h2></summary>
<p><strong>Catatan:</strong> Membuktikan secara klasik (bukti Euclid) bahwa banyaknya bilangan prima adalah tak berhingga.</p>

  <details>
  <summary><h3>A. Bukti Euclid</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Bukti Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 9.1: menguraikan gagasan Bukti Euclid guna mendukung Bilangan prima tak berhingga.</p>
  <h4>Poin bahasan</h4><p>Penjelasan memperkuat peran Bukti Euclid dalam kerangka Bilangan prima tak berhingga menurut (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Batas uji √n pada Bukti Euclid didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Bukti Euclid.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 9.1: Faktorisasi prima kanonik 153 = 3^2 · 17; maka banyaknya pembagi positifnya τ(153) = 6 dengan batas uji prima √153 ≈ 12.37. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 251.</p>
  <h4>Batas Cakupan</h4><p>Fokus Bukti Euclid terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Latihan Bukti Euclid menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Bukti Euclid.</p>
  </details>

  <details>
  <summary><h3>B. Contoh gagasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Contoh gagasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 9.2, mahasiswa dapat menaksir Contoh gagasan di lingkungan Bilangan prima tak berhingga.</p>
  <h4>Poin bahasan</h4><p>Bahasan mengilustrasikan Contoh gagasan di Bilangan prima tak berhingga, disertai rujukan ringkas (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Fungsi banyak pembagi τ(n) pada Contoh gagasan menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Contoh gagasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 9.2: Faktorisasi prima kanonik 156 = 2^2 · 3 · 13; maka banyaknya pembagi positifnya τ(156) = 12 dengan batas uji prima √156 ≈ 12.49. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 256.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Contoh gagasan dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Prinsip Contoh gagasan memberi jembatan logis dari pengantar menuju pendalaman pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Contoh gagasan.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 9.3 menuntut kemampuan menguraikan Memeriksa hasil secara runtut.</p>
  <h4>Poin bahasan</h4><p>Bahasan menjelaskan Memeriksa hasil di Bilangan prima tak berhingga, disertai rujukan ringkas (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Bilangan prima p dalam Memeriksa hasil ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 9.3: Faktorisasi prima kanonik 159 = 3 · 53; maka banyaknya pembagi positifnya τ(159) = 4 dengan batas uji prima √159 ≈ 12.61. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 261.</p>
  <h4>Batas Cakupan</h4><p>Uraian Memeriksa hasil menekankan ketelitian bukti ketunggalan serta uji pembagi hingga akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Memeriksa hasil mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Memasukkan angka 1 sebagai bilangan prima pada Memeriksa hasil, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 9.4: membuktikan gagasan Menyimpulkan guna mendukung Bilangan prima tak berhingga.</p>
  <h4>Poin bahasan</h4><p>Uraian ini merinci struktur Menyimpulkan serta kaitannya pada Bilangan prima tak berhingga (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Fungsi banyak pembagi τ(n) pada Menyimpulkan menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 9.4: Faktorisasi prima kanonik 162 = 2 · 3^4; maka banyaknya pembagi positifnya τ(162) = 10 dengan batas uji prima √162 ≈ 12.73. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 266.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Menyimpulkan menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep Menyimpulkan mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menguji Mencatat hasil untuk kasus Bilangan prima tak berhingga (9.5).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut merinci langkah kerja Mencatat hasil pada soal Bilangan prima tak berhingga (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Eksponen p-adik v_p(n) dalam Mencatat hasil mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Untuk bukti Euclid tak berhingga prima pada Mencatat hasil, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 9.5: Faktorisasi prima kanonik 165 = 3 · 5 · 11; maka banyaknya pembagi positifnya τ(165) = 8 dengan batas uji prima √165 ≈ 12.85. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 271.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Penerapan Mencatat hasil memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Mencatat hasil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pohon faktor</h2></summary>
<p><strong>Catatan:</strong> Menggunakan pohon faktor secara sistematis dan membuktikan bahwa hasil akhirnya selalu identik.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 10.1: membandingkan gagasan Contoh kasus guna mendukung Pohon faktor.</p>
  <h4>Poin bahasan</h4><p>Diskusi mengkritisi contoh konkret Contoh kasus sesuai panduan (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Teorema Dasar Aritmatika pada Contoh kasus menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 10.1: Faktorisasi prima kanonik 168 = 2^3 · 3 · 7; maka banyaknya pembagi positifnya τ(168) = 16 dengan batas uji prima √168 ≈ 12.96. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 276.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Contoh kasus menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Latihan Contoh kasus menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 10.2, mahasiswa dapat menaksir Memeriksa hasil di lingkungan Pohon faktor.</p>
  <h4>Poin bahasan</h4><p>Uraian ini memperkuat struktur Memeriksa hasil serta kaitannya pada Pohon faktor (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Fungsi banyak pembagi τ(n) pada Memeriksa hasil menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 10.2: Faktorisasi prima kanonik 171 = 3^2 · 19; maka banyaknya pembagi positifnya τ(171) = 6 dengan batas uji prima √171 ≈ 13.08. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 281.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Memeriksa hasil merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Tahap Memeriksa hasil memperkuat konsistensi notasi antarunit sejak Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 10.3, mahasiswa dapat menjelaskan Menyimpulkan di lingkungan Pohon faktor.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengaitkan sifat inti Menyimpulkan untuk kebutuhan Pohon faktor (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima p dalam Menyimpulkan ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Untuk bukti Euclid tak berhingga prima pada Menyimpulkan, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 10.3: Faktorisasi prima kanonik 174 = 2 · 3 · 29; maka banyaknya pembagi positifnya τ(174) = 8 dengan batas uji prima √174 ≈ 13.19. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 286.</p>
  <h4>Batas Cakupan</h4><p>Kajian Menyimpulkan bekerja pada bilangan bulat positif lebih dari 1 tanpa domain faktorisasi unik lain.</p>
  <h4>Keterkaitan</h4><p>Prinsip Menyimpulkan memberi jembatan logis dari pengantar menuju pendalaman pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 10.4: menguraikan gagasan Mencatat hasil guna mendukung Pohon faktor.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi merinci sifat inti Mencatat hasil untuk kebutuhan Pohon faktor (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Teorema Dasar Aritmatika pada Mencatat hasil menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 10.4: Faktorisasi prima kanonik 177 = 3 · 59; maka banyaknya pembagi positifnya τ(177) = 4 dengan batas uji prima √177 ≈ 13.30. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 291.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Mencatat hasil menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Gagasan Mencatat hasil melanjutkan Bab 9 dan langsung dipakai pada pengerjaan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Mencatat hasil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 10.5 menuntut kemampuan menguji Latihan memfaktorkan secara runtut.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut memperkuat langkah kerja Latihan memfaktorkan pada soal Pohon faktor (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Lemma Euclid pada Latihan memfaktorkan menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Latihan memfaktorkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 10.5: Faktorisasi prima kanonik 180 = 2^2 · 3^2 · 5; maka banyaknya pembagi positifnya τ(180) = 18 dengan batas uji prima √180 ≈ 13.42. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 296.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Latihan memfaktorkan dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Latihan Latihan memfaktorkan menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Latihan memfaktorkan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menghitung Memeriksa keprimaan pada Pohon faktor secara tepat (unit 10.6).</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengaitkan peran Memeriksa keprimaan dalam kerangka Pohon faktor menurut (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Teorema Dasar Aritmatika pada Memeriksa keprimaan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 10.6: Faktorisasi prima kanonik 183 = 3 · 61; maka banyaknya pembagi positifnya τ(183) = 4 dengan batas uji prima √183 ≈ 13.53. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 301.</p>
  <h4>Batas Cakupan</h4><p>Unit Memeriksa keprimaan dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Memeriksa keprimaan mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum keprimaan</h2></summary>
<p><strong>Catatan:</strong> Membedah kesalahan umum seperti menganggap 1 prima atau berhenti menguji pembagi terlalu cepat.</p>

  <details>
  <summary><h3>A. Menganggap satu sebagai prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Menganggap satu sebagai prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup membandingkan Menganggap satu sebagai prima pada Kesalahan umum keprimaan secara tepat (unit 11.1).</p>
  <h4>Poin bahasan</h4><p>Bahasan membedakan Menganggap satu sebagai prima di Kesalahan umum keprimaan, disertai rujukan ringkas (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Dasar Aritmatika pada Menganggap satu sebagai prima menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Untuk bukti Euclid tak berhingga prima pada Menganggap satu sebagai prima, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 11.1: Faktorisasi prima kanonik 186 = 2 · 3 · 31; maka banyaknya pembagi positifnya τ(186) = 8 dengan batas uji prima √186 ≈ 13.64. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 306.</p>
  <h4>Batas Cakupan</h4><p>Unit Menganggap satu sebagai prima dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Latihan Menganggap satu sebagai prima menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Menganggap satu sebagai prima.</p>
  </details>

  <details>
  <summary><h3>B. Berhenti menguji terlalu cepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Berhenti menguji terlalu cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 11.2: menguraikan gagasan Berhenti menguji terlalu cepat guna mendukung Kesalahan umum keprimaan.</p>
  <h4>Poin bahasan</h4><p>Uraian ini memperkuat struktur Berhenti menguji terlalu cepat serta kaitannya pada Kesalahan umum keprimaan (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas uji √n pada Berhenti menguji terlalu cepat didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Berhenti menguji terlalu cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 11.2: Faktorisasi prima kanonik 189 = 3^3 · 7; maka banyaknya pembagi positifnya τ(189) = 8 dengan batas uji prima √189 ≈ 13.75. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 311.</p>
  <h4>Batas Cakupan</h4><p>Unit Berhenti menguji terlalu cepat dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Tahap Berhenti menguji terlalu cepat memperkuat konsistensi notasi antarunit sejak Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Berhenti menguji terlalu cepat.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan ketunggalan tanpa lemma</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Menyimpulkan ketunggalan tanpa lemma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 11.3 menuntut kemampuan menguji Menyimpulkan ketunggalan tanpa lemma secara runtut.</p>
  <h4>Poin bahasan</h4><p>Bahasan menjelaskan Menyimpulkan ketunggalan tanpa lemma di Kesalahan umum keprimaan, disertai rujukan ringkas (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas uji √n pada Menyimpulkan ketunggalan tanpa lemma didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Menyimpulkan ketunggalan tanpa lemma.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 11.3: Faktorisasi prima kanonik 192 = 2^6 · 3; maka banyaknya pembagi positifnya τ(192) = 14 dengan batas uji prima √192 ≈ 13.86. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 316.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Menyimpulkan ketunggalan tanpa lemma ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Latihan Menyimpulkan ketunggalan tanpa lemma menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Memasukkan angka 1 sebagai bilangan prima pada Menyimpulkan ketunggalan tanpa lemma, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Cara memperbaiki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menganalisis Cara memperbaiki untuk kasus Kesalahan umum keprimaan (11.4).</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengaitkan sifat inti Cara memperbaiki untuk kebutuhan Kesalahan umum keprimaan (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Lemma Euclid pada Cara memperbaiki menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Cara memperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 11.4: Faktorisasi prima kanonik 195 = 3 · 5 · 13; maka banyaknya pembagi positifnya τ(195) = 8 dengan batas uji prima √195 ≈ 13.96. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 321.</p>
  <h4>Batas Cakupan</h4><p>Uraian Cara memperbaiki menekankan ketelitian bukti ketunggalan serta uji pembagi hingga akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Hasil Cara memperbaiki menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Cara memperbaiki.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 11.5, mahasiswa dapat mengevaluasi Memeriksa keprimaan di lingkungan Kesalahan umum keprimaan.</p>
  <h4>Poin bahasan</h4><p>Diskusi menegaskan contoh konkret Memeriksa keprimaan sesuai panduan (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Teorema Dasar Aritmatika pada Memeriksa keprimaan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 11.5: Faktorisasi prima kanonik 198 = 2 · 3^2 · 11; maka banyaknya pembagi positifnya τ(198) = 12 dengan batas uji prima √198 ≈ 14.07. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 326.</p>
  <h4>Batas Cakupan</h4><p>Kajian Memeriksa keprimaan bekerja pada bilangan bulat positif lebih dari 1 tanpa domain faktorisasi unik lain.</p>
  <h4>Keterkaitan</h4><p>Kerangka Memeriksa keprimaan menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan uji prima</h2></summary>
<p><strong>Catatan:</strong> Paket latihan uji keprimaan hingga √n untuk bilangan dua dan tiga digit.</p>

  <details>
  <summary><h3>A. Soal kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Soal kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 12.1: mengevaluasi gagasan Soal kecil guna mendukung Latihan uji prima.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menegaskan struktur Soal kecil serta kaitannya pada Latihan uji prima (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Fungsi banyak pembagi τ(n) pada Soal kecil menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Soal kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 12.1: Faktorisasi prima kanonik 201 = 3 · 67; maka banyaknya pembagi positifnya τ(201) = 4 dengan batas uji prima √201 ≈ 14.18. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 331.</p>
  <h4>Batas Cakupan</h4><p>Uraian Soal kecil menekankan ketelitian bukti ketunggalan serta uji pembagi hingga akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Penerapan Soal kecil memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Soal kecil.</p>
  </details>

  <details>
  <summary><h3>B. Soal sedang</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Soal sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 12.2 menuntut kemampuan menyusun Soal sedang secara runtut.</p>
  <h4>Poin bahasan</h4><p>Bahasan mengaitkan Soal sedang di Latihan uji prima, disertai rujukan ringkas (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Eksponen p-adik v_p(n) dalam Soal sedang mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Soal sedang.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 12.2: Faktorisasi prima kanonik 204 = 2^2 · 3 · 17; maka banyaknya pembagi positifnya τ(204) = 12 dengan batas uji prima √204 ≈ 14.28. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 336.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Soal sedang merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Kerangka Soal sedang menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Soal sedang.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Soal campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membuktikan Soal campuran untuk kasus Latihan uji prima (12.3).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut mengaitkan langkah kerja Soal campuran pada soal Latihan uji prima (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Batas uji √n pada Soal campuran didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Untuk bukti Euclid tak berhingga prima pada Soal campuran, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 12.3: Faktorisasi prima kanonik 207 = 3^2 · 23; maka banyaknya pembagi positifnya τ(207) = 6 dengan batas uji prima √207 ≈ 14.39. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 341.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Soal campuran menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Konsep Soal campuran mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Soal campuran.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Pembahasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 12.4: menaksir gagasan Pembahasan guna mendukung Latihan uji prima.</p>
  <h4>Poin bahasan</h4><p>Bahasan mengilustrasikan Pembahasan di Latihan uji prima, disertai rujukan ringkas (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Eksponen p-adik v_p(n) dalam Pembahasan mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Untuk bukti Euclid tak berhingga prima pada Pembahasan, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 12.4: Faktorisasi prima kanonik 210 = 2 · 3 · 5 · 7; maka banyaknya pembagi positifnya τ(210) = 16 dengan batas uji prima √210 ≈ 14.49. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 346.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Pembahasan ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Pembahasan mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Pembahasan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 12.5 menuntut kemampuan menguji Mencatat hasil secara runtut.</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengaitkan struktur Mencatat hasil serta kaitannya pada Latihan uji prima (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Batas uji √n pada Mencatat hasil didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 12.5: Faktorisasi prima kanonik 213 = 3 · 71; maka banyaknya pembagi positifnya τ(213) = 4 dengan batas uji prima √213 ≈ 14.59. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 351.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Mencatat hasil ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Tahap Mencatat hasil memperkuat konsistensi notasi antarunit sejak Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Mencatat hasil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Paket latihan menuliskan faktorisasi prima kanonik lengkap dengan eksponen.</p>

  <details>
  <summary><h3>A. Soal bilangan majemuk</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal bilangan majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 13.1 menuntut kemampuan menaksir Soal bilangan majemuk secara runtut.</p>
  <h4>Poin bahasan</h4><p>Uraian ini membedakan struktur Soal bilangan majemuk serta kaitannya pada Latihan faktorisasi (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Teorema Dasar Aritmatika pada Soal bilangan majemuk menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Soal bilangan majemuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 13.1: Faktorisasi prima kanonik 216 = 2^3 · 3^3; maka banyaknya pembagi positifnya τ(216) = 16 dengan batas uji prima √216 ≈ 14.70. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 356.</p>
  <h4>Batas Cakupan</h4><p>Kajian Soal bilangan majemuk bekerja pada bilangan bulat positif lebih dari 1 tanpa domain faktorisasi unik lain.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Soal bilangan majemuk membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Soal bilangan majemuk.</p>
  </details>

  <details>
  <summary><h3>B. Soal bentuk pangkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal bentuk pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 13.2 mencakup kecakapan merumuskan aspek Soal bentuk pangkat tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Diskusi menjelaskan contoh konkret Soal bentuk pangkat sesuai panduan (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Eksponen p-adik v_p(n) dalam Soal bentuk pangkat mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Soal bentuk pangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 13.2: Faktorisasi prima kanonik 219 = 3 · 73; maka banyaknya pembagi positifnya τ(219) = 4 dengan batas uji prima √219 ≈ 14.80. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 361.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Soal bentuk pangkat ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Soal bentuk pangkat membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Soal bentuk pangkat.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 13.3, mahasiswa dapat menjelaskan Soal campuran di lingkungan Latihan faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Bahasan mengilustrasikan Soal campuran di Latihan faktorisasi, disertai rujukan ringkas (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Lemma Euclid pada Soal campuran menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Soal campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 13.3: Faktorisasi prima kanonik 222 = 2 · 3 · 37; maka banyaknya pembagi positifnya τ(222) = 8 dengan batas uji prima √222 ≈ 14.90. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 366.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Soal campuran.</p>
  <h4>Keterkaitan</h4><p>Konsep Soal campuran mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Soal campuran.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membuktikan Pembahasan untuk kasus Latihan faktorisasi (13.4).</p>
  <h4>Poin bahasan</h4><p>Bahasan menegaskan Pembahasan di Latihan faktorisasi, disertai rujukan ringkas (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Bilangan prima p dalam Pembahasan ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Pembahasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 13.4: Faktorisasi prima kanonik 225 = 3^2 · 5^2; maka banyaknya pembagi positifnya τ(225) = 9 dengan batas uji prima √225 ≈ 15.00. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 371.</p>
  <h4>Batas Cakupan</h4><p>Kajian Pembahasan bekerja pada bilangan bulat positif lebih dari 1 tanpa domain faktorisasi unik lain.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Pembahasan melengkapi keseluruhan rangkaian materi menuju Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Memasukkan angka 1 sebagai bilangan prima pada Pembahasan, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 13.5 menuntut kemampuan membandingkan Latihan memfaktorkan secara runtut.</p>
  <h4>Poin bahasan</h4><p>Penjelasan membedakan peran Latihan memfaktorkan dalam kerangka Latihan faktorisasi menurut (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Fungsi banyak pembagi τ(n) pada Latihan memfaktorkan menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Latihan memfaktorkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 13.5: Faktorisasi prima kanonik 228 = 2^2 · 3 · 19; maka banyaknya pembagi positifnya τ(228) = 12 dengan batas uji prima √228 ≈ 15.10. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 376.</p>
  <h4>Batas Cakupan</h4><p>Unit Latihan memfaktorkan dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Kerangka Latihan memfaktorkan menyatukan definisi awal dengan persoalan terpadu di Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Latihan memfaktorkan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membandingkan Memeriksa keprimaan untuk kasus Latihan faktorisasi (13.6).</p>
  <h4>Poin bahasan</h4><p>Bahasan memperkuat Memeriksa keprimaan di Latihan faktorisasi, disertai rujukan ringkas (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Lemma Euclid pada Memeriksa keprimaan menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 13.6: Faktorisasi prima kanonik 231 = 3 · 7 · 11; maka banyaknya pembagi positifnya τ(231) = 8 dengan batas uji prima √231 ≈ 15.20. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 381.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Memeriksa keprimaan menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Gagasan Memeriksa keprimaan melanjutkan Bab 12 dan langsung dipakai pada pengerjaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita pengelompokan barang</h2></summary>
<p><strong>Catatan:</strong> Soal cerita mengelompokkan objek secara merata memakai sifat pembagi dan faktorisasi prima.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Membaca data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menaksir Membaca data untuk kasus Soal cerita pengelompokan barang (14.1).</p>
  <h4>Poin bahasan</h4><p>Penjelasan menegaskan peran Membaca data dalam kerangka Soal cerita pengelompokan barang menurut (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Lemma Euclid pada Membaca data menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Membaca data.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 14.1: Faktorisasi prima kanonik 234 = 2 · 3^2 · 13; maka banyaknya pembagi positifnya τ(234) = 12 dengan batas uji prima √234 ≈ 15.30. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 386.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Membaca data menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Prinsip Membaca data memberi jembatan logis dari pengantar menuju pendalaman pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Memasukkan angka 1 sebagai bilangan prima pada Membaca data, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>B. Memfaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 14.2, mahasiswa dapat menguraikan Memfaktorkan di lingkungan Soal cerita pengelompokan barang.</p>
  <h4>Poin bahasan</h4><p>Penjelasan menjelaskan peran Memfaktorkan dalam kerangka Soal cerita pengelompokan barang menurut (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Lemma Euclid pada Memfaktorkan menyatakan bila p prima membagi a·b, maka p wajib membagi a atau membagi b (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Untuk bukti Euclid tak berhingga prima pada Memfaktorkan, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 14.2: Faktorisasi prima kanonik 237 = 3 · 79; maka banyaknya pembagi positifnya τ(237) = 4 dengan batas uji prima √237 ≈ 15.39. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 391.</p>
  <h4>Batas Cakupan</h4><p>Uraian Memfaktorkan menekankan ketelitian bukti ketunggalan serta uji pembagi hingga akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Konsep Memfaktorkan mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Memasukkan angka 1 sebagai bilangan prima pada Memfaktorkan, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menguji Menyimpulkan untuk kasus Soal cerita pengelompokan barang (14.3).</p>
  <h4>Poin bahasan</h4><p>Bahasan mengukur Menyimpulkan di Soal cerita pengelompokan barang, disertai rujukan ringkas (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Dasar Aritmatika pada Menyimpulkan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 14.3: Faktorisasi prima kanonik 240 = 2^4 · 3 · 5; maka banyaknya pembagi positifnya τ(240) = 20 dengan batas uji prima √240 ≈ 15.49. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 396.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Menyimpulkan merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Penguasaan Menyimpulkan membantu meminimalkan kekeliruan teknis saat mengerjakan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Memeriksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 14.4: membuktikan gagasan Memeriksa guna mendukung Soal cerita pengelompokan barang.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut mengukur langkah kerja Memeriksa pada soal Soal cerita pengelompokan barang (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Batas uji √n pada Memeriksa didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Memeriksa.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 14.4: Faktorisasi prima kanonik 243 = 3^5; maka banyaknya pembagi positifnya τ(243) = 6 dengan batas uji prima √243 ≈ 15.59. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 401.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Memeriksa menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Pemahaman Memeriksa mendukung pemeriksaan silang pada latihan bab berikutnya serta evaluasi akhir buku.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Memeriksa.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menganalisis Memeriksa keprimaan pada Soal cerita pengelompokan barang secara tepat (unit 14.5).</p>
  <h4>Poin bahasan</h4><p>Uraian ini mengilustrasikan struktur Memeriksa keprimaan serta kaitannya pada Soal cerita pengelompokan barang (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen p-adik v_p(n) dalam Memeriksa keprimaan mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bukti Euclid tak berhingga prima pada Memeriksa keprimaan, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 14.5: Faktorisasi prima kanonik 246 = 2 · 3 · 41; maka banyaknya pembagi positifnya τ(246) = 8 dengan batas uji prima √246 ≈ 15.68. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 406.</p>
  <h4>Batas Cakupan</h4><p>Fokus Memeriksa keprimaan terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Gagasan Memeriksa keprimaan melanjutkan Bab 13 dan langsung dipakai pada pengerjaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Memasukkan angka 1 sebagai bilangan prima pada Memeriksa keprimaan, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir banyak pembagi</h2></summary>
<p><strong>Catatan:</strong> Menaksir jumlah pembagi positif dan memeriksa apakah suatu bilangan kuadrat sempurna.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Contoh pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 15.1: menguji gagasan Contoh pembanding guna mendukung Menaksir banyak pembagi.</p>
  <h4>Poin bahasan</h4><p>Penjelasan memeriksa peran Contoh pembanding dalam kerangka Menaksir banyak pembagi menurut (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Eksponen p-adik v_p(n) dalam Contoh pembanding mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Contoh pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 15.1: Faktorisasi prima kanonik 249 = 3 · 83; maka banyaknya pembagi positifnya τ(249) = 4 dengan batas uji prima √249 ≈ 15.78. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 411.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Contoh pembanding ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Contoh pembanding berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Contoh pembanding.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Memeriksa kewajaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 15.2: menjelaskan gagasan Memeriksa kewajaran guna mendukung Menaksir banyak pembagi.</p>
  <h4>Poin bahasan</h4><p>Diskusi menelaah contoh konkret Memeriksa kewajaran sesuai panduan (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Fungsi banyak pembagi τ(n) pada Memeriksa kewajaran menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bukti Euclid tak berhingga prima pada Memeriksa kewajaran, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 15.2: Faktorisasi prima kanonik 252 = 2^2 · 3^2 · 7; maka banyaknya pembagi positifnya τ(252) = 18 dengan batas uji prima √252 ≈ 15.87. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 416.</p>
  <h4>Batas Cakupan</h4><p>Fokus Memeriksa kewajaran terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Prinsip Memeriksa kewajaran memberi jembatan logis dari pengantar menuju pendalaman pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Memeriksa kewajaran.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih menganalisis Menyimpulkan untuk kasus Menaksir banyak pembagi (15.3).</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menjabarkan sifat inti Menyimpulkan untuk kebutuhan Menaksir banyak pembagi (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Batas uji √n pada Menyimpulkan didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 15.3: Faktorisasi prima kanonik 255 = 3 · 5 · 17; maka banyaknya pembagi positifnya τ(255) = 8 dengan batas uji prima √255 ≈ 15.97. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 421.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Menyimpulkan menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Tahap Menyimpulkan memperkuat konsistensi notasi antarunit sejak Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Memasukkan angka 1 sebagai bilangan prima pada Menyimpulkan, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 15.4, mahasiswa dapat menyusun Mencatat hasil di lingkungan Menaksir banyak pembagi.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menjelaskan sifat inti Mencatat hasil untuk kebutuhan Menaksir banyak pembagi (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Eksponen p-adik v_p(n) dalam Mencatat hasil mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 15.4: Faktorisasi prima kanonik 258 = 2 · 3 · 43; maka banyaknya pembagi positifnya τ(258) = 8 dengan batas uji prima √258 ≈ 16.06. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 426.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Mencatat hasil dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Konsep Mencatat hasil mengaitkan fondasi teori awal dengan penerapan soal cerita kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Mencatat hasil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Latihan memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 15.5: menentukan gagasan Latihan memfaktorkan guna mendukung Menaksir banyak pembagi.</p>
  <h4>Poin bahasan</h4><p>Bagian berikut memeriksa langkah kerja Latihan memfaktorkan pada soal Menaksir banyak pembagi (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Fungsi banyak pembagi τ(n) pada Latihan memfaktorkan menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Latihan memfaktorkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi mini 15.5: Faktorisasi prima kanonik 261 = 3^2 · 29; maka banyaknya pembagi positifnya τ(261) = 6 dengan batas uji prima √261 ≈ 16.16. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 431.</p>
  <h4>Batas Cakupan</h4><p>Fokus Latihan memfaktorkan terbatas pada keprimaan dasar dan Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Latihan memfaktorkan berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Latihan memfaktorkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Tabel faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Tabel faktorisasi prima kanonik sebagai referensi cepat pemeriksaan mandiri.</p>

  <details>
  <summary><h3>A. Kolom bilangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Kolom bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 16.1, mahasiswa dapat menjelaskan Kolom bilangan di lingkungan Tabel faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menegaskan sifat inti Kolom bilangan untuk kebutuhan Tabel faktorisasi (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan definisi: Bilangan prima p dalam Kolom bilangan ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Untuk bukti Euclid tak berhingga prima pada Kolom bilangan, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 16.1: Faktorisasi prima kanonik 264 = 2^3 · 3 · 11; maka banyaknya pembagi positifnya τ(264) = 16 dengan batas uji prima √264 ≈ 16.25. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 436.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Kolom bilangan menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Gagasan Kolom bilangan melanjutkan Bab 15 dan langsung dipakai pada pengerjaan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Kolom bilangan.</p>
  </details>

  <details>
  <summary><h3>B. Kolom faktorisasi prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Kolom faktorisasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 16.2 mencakup kecakapan menyusun aspek Kolom faktorisasi prima tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi membedakan sifat inti Kolom faktorisasi prima untuk kebutuhan Tabel faktorisasi (Rosen, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Eksponen p-adik v_p(n) dalam Kolom faktorisasi prima mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema pengerjaan: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Kolom faktorisasi prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 16.2: Faktorisasi prima kanonik 267 = 3 · 89; maka banyaknya pembagi positifnya τ(267) = 4 dengan batas uji prima √267 ≈ 16.34. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 441.</p>
  <h4>Batas Cakupan</h4><p>Algoritma faktorisasi komputer cepat (RSA/Pollard) di luar Kolom faktorisasi prima menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Gagasan Kolom faktorisasi prima melanjutkan Bab 15 dan langsung dipakai pada pengerjaan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Kolom faktorisasi prima.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Contoh pengisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kompetensi 16.3 mencakup kecakapan menguraikan aspek Contoh pengisian tanpa galat.</p>
  <h4>Poin bahasan</h4><p>Bahasan menjabarkan Contoh pengisian di Tabel faktorisasi, disertai rujukan ringkas (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Batas uji √n pada Contoh pengisian didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Contoh pengisian.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 16.3: Faktorisasi prima kanonik 270 = 2 · 3^3 · 5; maka banyaknya pembagi positifnya τ(270) = 16 dengan batas uji prima √270 ≈ 16.43. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 446.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Contoh pengisian merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Penerapan Contoh pengisian memudahkan verifikasi jawaban cepat pada lembar kerja lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Contoh pengisian.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 16.4: menguraikan gagasan Memeriksa hasil guna mendukung Tabel faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menyelidiki struktur Memeriksa hasil serta kaitannya pada Tabel faktorisasi (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima p dalam Memeriksa hasil ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 16.4: Faktorisasi prima kanonik 273 = 3 · 7 · 13; maka banyaknya pembagi positifnya τ(273) = 8 dengan batas uji prima √273 ≈ 16.52. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 451.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Alur penalaran Memeriksa hasil melengkapi keseluruhan rangkaian materi menuju Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi).</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan memfaktorkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membuktikan Latihan memfaktorkan untuk kasus Tabel faktorisasi (16.5).</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengilustrasikan peran Latihan memfaktorkan dalam kerangka Tabel faktorisasi menurut (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Dasar Aritmatika pada Latihan memfaktorkan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Latihan memfaktorkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 16.5: Faktorisasi prima kanonik 276 = 2^2 · 3 · 23; maka banyaknya pembagi positifnya τ(276) = 12 dengan batas uji prima √276 ≈ 16.61. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 456.</p>
  <h4>Batas Cakupan</h4><p>Cakupan Latihan memfaktorkan menghindari analisis kompleks serta hipotesis Riemann.</p>
  <h4>Keterkaitan</h4><p>Tahap Latihan memfaktorkan memperkuat konsistensi notasi antarunit sejak Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Latihan memfaktorkan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 16.6: merumuskan gagasan Memeriksa keprimaan guna mendukung Tabel faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi memeriksa sifat inti Memeriksa keprimaan untuk kebutuhan Tabel faktorisasi (Silverman, 2012, Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Fungsi banyak pembagi τ(n) pada Memeriksa keprimaan menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pembagian oleh seluruh bilangan prima p ≤ √n; jika tak ada yang membagi habis, simpulkan n prima pada Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 16.6: Faktorisasi prima kanonik 279 = 3^2 · 31; maka banyaknya pembagi positifnya τ(279) = 6 dengan batas uji prima √279 ≈ 16.70. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 461.</p>
  <h4>Batas Cakupan</h4><p>Unit Memeriksa keprimaan dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Latihan Memeriksa keprimaan menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Menganggap dua pohon faktor berbeda untuk bilangan yang sama bisa menghasilkan kumpulan prima berbeda pada Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Ketunggalan dan pembuktian</h2></summary>
<p><strong>Catatan:</strong> Menguraikan struktur bukti ketunggalan TDA dan mengapa angka 1 dikecualikan dari bilangan prima.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Contoh kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 17.1 menuntut kemampuan membandingkan Contoh kasus secara runtut.</p>
  <h4>Poin bahasan</h4><p>Bahasan memeriksa Contoh kasus di Ketunggalan dan pembuktian, disertai rujukan ringkas (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Batas uji √n pada Contoh kasus didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Untuk bukti Euclid tak berhingga prima pada Contoh kasus, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 17.1: Faktorisasi prima kanonik 282 = 2 · 3 · 47; maka banyaknya pembagi positifnya τ(282) = 8 dengan batas uji prima √282 ≈ 16.79. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 466.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Contoh kasus dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Prinsip Contoh kasus memberi jembatan logis dari pengantar menuju pendalaman pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Periksa kembali: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Contoh kasus.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menyusun Memeriksa hasil pada Ketunggalan dan pembuktian secara tepat (unit 17.2).</p>
  <h4>Poin bahasan</h4><p>Bagian berikut mengaitkan langkah kerja Memeriksa hasil pada soal Ketunggalan dan pembuktian (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Teorema Dasar Aritmatika pada Memeriksa hasil menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan baku: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 17.2: Faktorisasi prima kanonik 285 = 3 · 5 · 19; maka banyaknya pembagi positifnya τ(285) = 8 dengan batas uji prima √285 ≈ 16.88. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 471.</p>
  <h4>Batas Cakupan</h4><p>Topik fungsi aritmetika multiplikatif penuh di luar Memeriksa hasil ditangani pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Tahap Memeriksa hasil memperkuat konsistensi notasi antarunit sejak Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 1 sebagai bilangan prima pada Memeriksa hasil, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 17.3: mengevaluasi gagasan Menyimpulkan guna mendukung Ketunggalan dan pembuktian.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menyelidiki struktur Menyimpulkan serta kaitannya pada Ketunggalan dan pembuktian (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Eksponen p-adik v_p(n) dalam Menyimpulkan mencatat pangkat tertinggi prima p yang membagi habis bilangan bulat n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Susun pohon faktor dengan urutan cabang bebas lalu urutkan faktor prima menaik untuk menguji ketunggalan Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung 17.3: Faktorisasi prima kanonik 288 = 2^5 · 3^2; maka banyaknya pembagi positifnya τ(288) = 18 dengan batas uji prima √288 ≈ 16.97. Tugas mandiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 476.</p>
  <h4>Batas Cakupan</h4><p>Pohon faktor hitungan sekolah dasar di luar bukti Menyimpulkan merujuk ke Aritmatika Buku 12.</p>
  <h4>Keterkaitan</h4><p>Latihan Menyimpulkan menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah unit 17.4, mahasiswa dapat membuktikan Mencatat hasil di lingkungan Ketunggalan dan pembuktian.</p>
  <h4>Poin bahasan</h4><p>Uraian ini menelaah struktur Mencatat hasil serta kaitannya pada Ketunggalan dan pembuktian (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Teorema Dasar Aritmatika pada Mencatat hasil menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Untuk bukti Euclid tak berhingga prima pada Mencatat hasil, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 17.4: Faktorisasi prima kanonik 291 = 3 · 97; maka banyaknya pembagi positifnya τ(291) = 4 dengan batas uji prima √291 ≈ 17.06. Latihan: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 481.</p>
  <h4>Batas Cakupan</h4><p>Kajian Mencatat hasil bekerja pada bilangan bulat positif lebih dari 1 tanpa domain faktorisasi unik lain.</p>
  <h4>Keterkaitan</h4><p>Tahap Mencatat hasil memperkuat konsistensi notasi antarunit sejak Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Memasukkan angka 1 sebagai bilangan prima pada Mencatat hasil, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Memeriksa keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fokus capaian 17.5 menuntut kemampuan membuktikan Memeriksa keprimaan secara runtut.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengilustrasikan sifat inti Memeriksa keprimaan untuk kebutuhan Ketunggalan dan pembuktian (Burton, 2011, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Teorema Dasar Aritmatika pada Memeriksa keprimaan menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Ambil min(e_i, f_i) untuk memperoleh FPB dan max(e_i, f_i) untuk memperoleh KPK dari faktorisasi pada Memeriksa keprimaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 17.5: Faktorisasi prima kanonik 294 = 2 · 3 · 7^2; maka banyaknya pembagi positifnya τ(294) = 12 dengan batas uji prima √294 ≈ 17.15. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 486.</p>
  <h4>Batas Cakupan</h4><p>Uraian Memeriksa keprimaan menekankan ketelitian bukti ketunggalan serta uji pembagi hingga akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Prinsip Memeriksa keprimaan memberi jembatan logis dari pengantar menuju pendalaman pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Waspadai kekeliruan: Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Memeriksa keprimaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembagi persekutuan dari faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus menghitung FPB dan KPK tiga bilangan sekaligus dari faktorisasi kanoniknya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 18.1: menguraikan gagasan Membaca data guna mendukung Kajian kasus pembagi persekutuan dari faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengkritisi sifat inti Membaca data untuk kebutuhan Kajian kasus pembagi persekutuan dari faktorisasi (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Acuan simbol: Teorema Dasar Aritmatika pada Membaca data menjamin setiap n lebih dari 1 memiliki faktorisasi prima kanonik tunggal (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Membaca data.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 18.1: Faktorisasi prima kanonik 297 = 3^3 · 11; maka banyaknya pembagi positifnya τ(297) = 8 dengan batas uji prima √297 ≈ 17.23. Coba sendiri: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 491.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Membaca data dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Latihan Membaca data menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus eksponen min dan max saat mencari FPB serta KPK dari faktorisasi pada Membaca data.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Menghitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih membuktikan Menghitung untuk kasus Kajian kasus pembagi persekutuan dari faktorisasi (18.2).</p>
  <h4>Poin bahasan</h4><p>Penjelasan mengukur peran Menghitung dalam kerangka Kajian kasus pembagi persekutuan dari faktorisasi menurut (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Bilangan prima p dalam Menghitung ialah bilangan bulat lebih dari 1 yang tepat memiliki dua pembagi positif: 1 dan p (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bukti Euclid tak berhingga prima pada Menghitung, bentuk N = p₁p₂…p_k + 1 dan tunjukkan faktor primanya di luar daftar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ilustrasi 18.2: Faktorisasi prima kanonik 300 = 2^2 · 3 · 5^2; maka banyaknya pembagi positifnya τ(300) = 18 dengan batas uji prima √300 ≈ 17.32. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 496.</p>
  <h4>Batas Cakupan</h4><p>Distribusi prima asimtotik tingkat lanjut di luar Menghitung dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Latihan Menghitung menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Catatan koreksi: Memasukkan angka 1 sebagai bilangan prima pada Menghitung, yang akan merusak sifat ketunggalan Teorema Dasar Aritmatika.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik terlatih mengevaluasi Menyimpulkan untuk kasus Kajian kasus pembagi persekutuan dari faktorisasi (18.3).</p>
  <h4>Poin bahasan</h4><p>Bahasan merinci Menyimpulkan di Kajian kasus pembagi persekutuan dari faktorisasi, disertai rujukan ringkas (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep inti: Batas uji √n pada Menyimpulkan didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke setiap eksponen faktorisasi lalu kalikan semuanya guna menghitung τ(n) pada Menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ringkas 18.3: Faktorisasi prima kanonik 303 = 3 · 101; maka banyaknya pembagi positifnya τ(303) = 4 dengan batas uji prima √303 ≈ 17.41. Soal uji: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 501.</p>
  <h4>Batas Cakupan</h4><p>Unit Menyimpulkan dirancang agar setiap langkah faktorisasi mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Hasil Menyimpulkan menjadi bekal kuat sebelum menyusun rangkuman tabel dan kajian kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Mengira n = p₁p₂…p_k + 1 selalu berupa bilangan prima dalam bukti Euclid pada Menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 18.4: menguji gagasan Menyusun laporan guna mendukung Kajian kasus pembagi persekutuan dari faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi mengukur sifat inti Menyusun laporan untuk kebutuhan Kajian kasus pembagi persekutuan dari faktorisasi (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan notasi: Batas uji √n pada Menyusun laporan didasari fakta bahwa setiap bilangan komposit n wajib memiliki faktor prima ≤ √n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah utama: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Menyusun laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan numerik 18.4: Faktorisasi prima kanonik 306 = 2 · 3^2 · 17; maka banyaknya pembagi positifnya τ(306) = 12 dengan batas uji prima √306 ≈ 17.49. Uji pemahaman: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 506.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan komputer skala besar untuk prima raksasa di luar batas Menyusun laporan.</p>
  <h4>Keterkaitan</h4><p>Latihan Menyusun laporan menjadi prasyarat praktis sebelum memasuki bahasan lanjutan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Titik rawan: Berhenti melakukan uji pembagian prima sebelum mencapai batas √n pada pemeriksaan Menyusun laporan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target utama 18.5: mengevaluasi gagasan Mencatat hasil guna mendukung Kajian kasus pembagi persekutuan dari faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Cakupan materi menyelidiki sifat inti Mencatat hasil untuk kebutuhan Kajian kasus pembagi persekutuan dari faktorisasi (Niven et al., 1991, Bab 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Penegasan istilah: Fungsi banyak pembagi τ(n) pada Mencatat hasil menghitung jumlah seluruh pembagi positif n lewat Π(e_i + 1) (Niven et al., 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur hitung: Bagi n terus menerus oleh prima terkecil 2, 3, 5, … hingga hasil bagi 1 guna memperoleh bentuk kanonik Mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Peragaan hitung 18.5: Faktorisasi prima kanonik 309 = 3 · 103; maka banyaknya pembagi positifnya τ(309) = 4 dengan batas uji prima √309 ≈ 17.58. Latihan cepat: Tentukan faktorisasi prima kanonik, jumlah pembagi τ(n), dan daftar prima uji hingga √n untuk n = 511.</p>
  <h4>Batas Cakupan</h4><p>Uraian Mencatat hasil menekankan ketelitian bukti ketunggalan serta uji pembagi hingga akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Keterampilan Mencatat hasil berguna kembali saat membandingkan alternatif penyelesaian di bagian penutup.</p>
  <h4>Kesalahan umum</h4><p>Jebakan lazim: Lupa menambahkan +1 ke setiap eksponen prima saat menghitung τ(n) pada Mencatat hasil.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Edisi ke-7). New York: McGraw-Hill.</li>
<li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-6). Oxford: Oxford University Press.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-5). New York: John Wiley &amp; Sons.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Edisi ke-6). Boston, MA: Addison-Wesley.</li>
<li>Silverman, J. H. (2012). <em>A Friendly Introduction to Number Theory</em> (Edisi ke-4). Boston, MA: Pearson.</li>
</ul>

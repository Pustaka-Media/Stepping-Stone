<h1>Kriptografi Kunci Publik: RSA dan Keamanan Berbasis Faktorisasi</h1>

<h2>Daftar Bab Buku 35</h2>

<details>
<summary><h2>Bab 1: Model kunci publik RSA</h2></summary>
<p><strong>Catatan:</strong> RSA textbook memakai modulus n=pq dan eksponen publik e serta privat d yang dipilih dari relasi kongruensi. Batas bab: Ruang pesan harus direpresentasikan sebagai residu mod n; ini bukan skema enkripsi lengkap untuk produksi. Rujukan: R07-S03, R07-S04.</p>
<details>
<summary><h3>A. Modulus semiprime n</h3></summary>
<p><strong>Catatan:</strong> B35-01A — Modulus semiprime n: contoh exact terikat pada B35-01A-EX; fokusnya RSA textbook memakai modulus n=pq dan eksponen publik e serta privat d yang dipilih dari relasi kongruensi. Batas kasus: Ruang pesan harus direpresentasikan sebagai residu mod n; ini bukan skema enkripsi lengkap untuk produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Modulus semiprime n.</p>
<h4>Poin bahasan</h4>
  <p>• Modulus semiprime n; • besaran yang diperiksa pada data bab: p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Modulus semiprime n adalah subbab yang memeriksa modulus semiprime n dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Modulus semiprime n; besaran keluaran yang diamati ialah p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toy key: public (n,e)=(187,7), private (n,d)=(187,23); message residue 42 maps to 15 and back to 42. Pemeriksaan eksak: Exact key-field listing and modular exponentiation; this is not a production scheme. [Bukti lokal terikat teks: B35-01A-EX]. Latihan terhitung: dengan n=187, e=7, d=23, enkripsikan residu m=2 lalu dekripsikan. Kunci: c=2⁷=128 dan 128²³≡2 (mod 187); ini contoh mainan, bukan enkripsi produksi. Latihan terhitung: dengan n=187, e=7, d=23, enkripsikan residu m=2 lalu dekripsikan. Kunci: c=2⁷=128 dan 128²³≡2 (mod 187); ini contoh mainan, bukan enkripsi produksi. Besaran kedua yang diperiksa pada bab ini ialah q, bernilai 17 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 17.</p>
<h4>Batas Cakupan</h4>
  <p>Ruang pesan harus direpresentasikan sebagai residu mod n; ini bukan skema enkripsi lengkap untuk produksi. Jangan menyimpulkan bahwa mengetahui fungsi eksponen publik dengan sendirinya memberi padding atau keamanan skema.</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B35-01B; bekal khas: Modulus semiprime n.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Eksponen publik e</h3></summary>
<p><strong>Catatan:</strong> B35-01B — Eksponen publik e: contoh exact terikat pada B35-01B-EX; fokusnya RSA textbook memakai modulus n=pq dan eksponen publik e serta privat d yang dipilih dari relasi kongruensi. Batas kasus: Ruang pesan harus direpresentasikan sebagai residu mod n; ini bukan skema enkripsi lengkap untuk produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Eksponen publik e.</p>
<h4>Poin bahasan</h4>
  <p>• Eksponen publik e; • besaran yang diperiksa pada data bab: q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Eksponen publik e adalah subbab yang memeriksa eksponen publik e dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Eksponen publik e; besaran keluaran yang diamati ialah q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, q bernilai 17. Sebagai latihan, hitunglah q dari data itu; kunci 17. Fokusnya ialah Eksponen publik e. Data bab yang dirujuk: Contoh: Toy key: public (n,e)=(187,7), private (n,d)=(187,23); message residue 42 maps to 15 and back to 42. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Eksponen publik e.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-01A; Pemakai: B35-01C; bekal: Eksponen publik e. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Eksponen privat d</h3></summary>
<p><strong>Catatan:</strong> B35-01C — Eksponen privat d: contoh exact terikat pada B35-01C-EX; fokusnya RSA textbook memakai modulus n=pq dan eksponen publik e serta privat d yang dipilih dari relasi kongruensi. Batas kasus: Ruang pesan harus direpresentasikan sebagai residu mod n; ini bukan skema enkripsi lengkap untuk produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Eksponen privat d.</p>
<h4>Poin bahasan</h4>
  <p>• Eksponen privat d; • besaran terhitung yang diamati: n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: eksponen privat d, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: n, dalam rangka Eksponen privat d.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran n pada data bab adalah 187. Hitung sebagai latihan dan cocokkan dengan kunci 187; subbab ini membacanya dari sudut Eksponen privat d. Data bab yang dirujuk: Contoh: Toy key: public (n,e)=(187,7), private (n,d)=(187,23); message residue 42 maps to 15 and back to 42. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Eksponen privat d; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-01B; Pemakai: B35-01D; bekal: Eksponen privat d. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Residu pesan modulo n</h3></summary>
<p><strong>Catatan:</strong> B35-01D — Residu pesan modulo n: contoh exact terikat pada B35-01D-EX; fokusnya RSA textbook memakai modulus n=pq dan eksponen publik e serta privat d yang dipilih dari relasi kongruensi. Batas kasus: Ruang pesan harus direpresentasikan sebagai residu mod n; ini bukan skema enkripsi lengkap untuk produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Residu pesan modulo n.</p>
<h4>Poin bahasan</h4>
  <p>• Residu pesan modulo n; • besaran terhitung yang diamati: public_exponent.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji residu pesan modulo n memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: public_exponent, dalam rangka Residu pesan modulo n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan public_exponent pada data contoh bab. Kunci: 7. Penekanannya terletak pada Residu pesan modulo n, bukan pada penggantian data. Data bab yang dirujuk: Contoh: Toy key: public (n,e)=(187,7), private (n,d)=(187,23); message residue 42 maps to 15 and back to 42. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Residu pesan modulo n: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-01C; Pemakai: B35-01E; bekal: Residu pesan modulo n. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Fungsi RSA textbook</h3></summary>
<p><strong>Catatan:</strong> B35-01E — Fungsi RSA textbook: contoh exact terikat pada B35-01E-EX; fokusnya RSA textbook memakai modulus n=pq dan eksponen publik e serta privat d yang dipilih dari relasi kongruensi. Batas kasus: Ruang pesan harus direpresentasikan sebagai residu mod n; ini bukan skema enkripsi lengkap untuk produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Fungsi RSA textbook.</p>
<h4>Poin bahasan</h4>
  <p>• Fungsi RSA textbook; • besaran yang diperiksa pada data bab: private_exponent.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fungsi RSA textbook adalah subbab yang memeriksa fungsi RSA textbook dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: private_exponent, dalam rangka Fungsi RSA textbook.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: private_exponent. Pada contoh bab nilainya 23 — hitunglah sebagai latihan, kunci 23. Data bab yang dirujuk: Contoh: Toy key: public (n,e)=(187,7), private (n,d)=(187,23); message residue 42 maps to 15 and back to 42. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Fungsi RSA textbook: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-01D; Pemakai: B35-02A; bekal: Fungsi RSA textbook. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Residu dan unit modulo n</h2></summary>
<p><strong>Catatan:</strong> Unit di Z/nZ adalah kelas residu yang memiliki invers perkalian; untuk n=pq dengan p,q prima berbeda, unit berarti relatif prima terhadap n. Batas bab: Argumen Euler hanya langsung berlaku pada unit; residu nonunit harus ditangani terpisah. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Kelas residu</h3></summary>
<p><strong>Catatan:</strong> B35-02A — Kelas residu: contoh exact terikat pada B35-02A-EX; fokusnya Unit di Z/nZ adalah kelas residu yang memiliki invers perkalian; untuk n=pq dengan p,q prima berbeda, unit berarti relatif prima terhadap n. Batas kasus: Argumen Euler hanya langsung berlaku pada unit; residu nonunit harus ditangani terpisah. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kelas residu.</p>
<h4>Poin bahasan</h4>
  <p>• Kelas residu; • besaran yang diperiksa pada data bab: unit_residue.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kelas residu adalah subbab yang memeriksa kelas residu dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Kelas residu; besaran keluaran yang diamati ialah unit_residue.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modulo n=187, residue 2 has inverse 94, while residue 11 has gcd 11 and no inverse. Pemeriksaan eksak: Exact gcd and modular inverse checks on the displayed residues. [Bukti lokal terikat teks: B35-02A-EX]. Latihan: pada data contoh di atas, tentukan nilai unit_residue. Kunci: 2. Besaran kedua yang diperiksa pada bab ini ialah unit_gcd, bernilai 1 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 1.</p>
<h4>Batas Cakupan</h4>
  <p>Argumen Euler hanya langsung berlaku pada unit; residu nonunit harus ditangani terpisah. Jangan menyimpulkan Tidak semua residu modulo komposit memiliki invers.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-01E; Pemakai: B35-02B; bekal khas: Kelas residu.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Uji gcd dan unit</h3></summary>
<p><strong>Catatan:</strong> B35-02B — Uji gcd dan unit: contoh exact terikat pada B35-02B-EX; fokusnya Unit di Z/nZ adalah kelas residu yang memiliki invers perkalian; untuk n=pq dengan p,q prima berbeda, unit berarti relatif prima terhadap n. Batas kasus: Argumen Euler hanya langsung berlaku pada unit; residu nonunit harus ditangani terpisah. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Uji gcd dan unit.</p>
<h4>Poin bahasan</h4>
  <p>• Uji gcd dan unit; • besaran terhitung yang diamati: unit_gcd.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: uji gcd dan unit, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Uji gcd dan unit dan mengamati unit_gcd.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui unit_gcd, yang bernilai 1; latihan meminta pembaca memverifikasi angka itu dari data, kunci 1. Data bab yang dirujuk: Contoh: Modulo n=187, residue 2 has inverse 94, while residue 11 has gcd 11 and no inverse. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Uji gcd dan unit; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-02A; Pemakai: B35-02C; bekal: Uji gcd dan unit. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Invers perkalian modulo n</h3></summary>
<p><strong>Catatan:</strong> B35-02C — Invers perkalian modulo n: contoh exact terikat pada B35-02C-EX; fokusnya Unit di Z/nZ adalah kelas residu yang memiliki invers perkalian; untuk n=pq dengan p,q prima berbeda, unit berarti relatif prima terhadap n. Batas kasus: Argumen Euler hanya langsung berlaku pada unit; residu nonunit harus ditangani terpisah. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Invers perkalian modulo n.</p>
<h4>Poin bahasan</h4>
  <p>• Invers perkalian modulo n; • besaran yang diperiksa pada data bab: unit_inverse.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini invers perkalian modulo n diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Invers perkalian modulo n, relasi bab menghasilkan besaran unit_inverse yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, unit_inverse bernilai 94. Sebagai latihan, hitunglah unit_inverse dari data itu; kunci 94. Fokusnya ialah Invers perkalian modulo n. Data bab yang dirujuk: Contoh: Modulo n=187, residue 2 has inverse 94, while residue 11 has gcd 11 and no inverse. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Invers perkalian modulo n.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-02B; Pemakai: B35-02D; bekal: Invers perkalian modulo n. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Residu nonunit</h3></summary>
<p><strong>Catatan:</strong> B35-02D — Residu nonunit: contoh exact terikat pada B35-02D-EX; fokusnya Unit di Z/nZ adalah kelas residu yang memiliki invers perkalian; untuk n=pq dengan p,q prima berbeda, unit berarti relatif prima terhadap n. Batas kasus: Argumen Euler hanya langsung berlaku pada unit; residu nonunit harus ditangani terpisah. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Residu nonunit.</p>
<h4>Poin bahasan</h4>
  <p>• Residu nonunit; • keluaran data bab yang ditanyakan: nonunit_residue.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: residu nonunit, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: nonunit_residue, dalam rangka Residu nonunit.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran nonunit_residue pada data bab adalah 11. Hitung sebagai latihan dan cocokkan dengan kunci 11; subbab ini membacanya dari sudut Residu nonunit. Data bab yang dirujuk: Contoh: Modulo n=187, residue 2 has inverse 94, while residue 11 has gcd 11 and no inverse. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Residu nonunit: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-02C; Pemakai: B35-02E; bekal: Residu nonunit. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Pemisahan kasus unit</h3></summary>
<p><strong>Catatan:</strong> B35-02E — Pemisahan kasus unit: contoh exact terikat pada B35-02E-EX; fokusnya Unit di Z/nZ adalah kelas residu yang memiliki invers perkalian; untuk n=pq dengan p,q prima berbeda, unit berarti relatif prima terhadap n. Batas kasus: Argumen Euler hanya langsung berlaku pada unit; residu nonunit harus ditangani terpisah. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Pemisahan kasus unit.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan kasus unit; • keluaran data bab yang ditanyakan: nonunit_gcd.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemisahan kasus unit diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Pemisahan kasus unit, relasi bab diamati keluarannya melalui nonunit_gcd.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan nonunit_gcd pada data contoh bab. Kunci: 11. Penekanannya terletak pada Pemisahan kasus unit, bukan pada penggantian data. Data bab yang dirujuk: Contoh: Modulo n=187, residue 2 has inverse 94, while residue 11 has gcd 11 and no inverse. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pemisahan kasus unit: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-02D; Pemakai: B35-03A; bekal: Pemisahan kasus unit. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Fungsi totien untuk dua prima</h2></summary>
<p><strong>Catatan:</strong> Untuk n=pq dengan p,q prima berbeda, φ(n)=(p−1)(q−1), yang menghitung unit modulo n. Batas bab: Rumus ini memakai distinct primes; faktor berulang memerlukan rumus yang berbeda. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Unit modulo prima</h3></summary>
<p><strong>Catatan:</strong> B35-03A — Unit modulo prima: contoh exact terikat pada B35-03A-EX; fokusnya Untuk n=pq dengan p,q prima berbeda, φ(n)=(p−1)(q−1), yang menghitung unit modulo n. Batas kasus: Rumus ini memakai distinct primes; faktor berulang memerlukan rumus yang berbeda. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Unit modulo prima.</p>
<h4>Poin bahasan</h4>
  <p>• Unit modulo prima; • besaran yang diperiksa pada data bab: p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Unit modulo prima adalah subbab yang memeriksa unit modulo prima dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Unit modulo prima; besaran keluaran yang diamati ialah p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For distinct primes p=11, q=17, n=187; the formula gives φ(n)=160 and exact residue enumeration counts 160 units. Pemeriksaan eksak: Compute the product formula and independently count residues r with 0≤r&lt;n and gcd(r,n)=1. [Bukti lokal terikat teks: B35-03A-EX]. Latihan: pada data contoh di atas, tentukan nilai p. Kunci: 11. Besaran kedua yang diperiksa pada bab ini ialah q, bernilai 17 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 17.</p>
<h4>Batas Cakupan</h4>
  <p>Rumus ini memakai distinct primes; faktor berulang memerlukan rumus yang berbeda. Jangan menyimpulkan φ(n) bukan n−1 untuk modulus komposit umum.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-02E; Pemakai: B35-03B; bekal khas: Unit modulo prima.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Perkalian faktor totien</h3></summary>
<p><strong>Catatan:</strong> B35-03B — Perkalian faktor totien: contoh exact terikat pada B35-03B-EX; fokusnya Untuk n=pq dengan p,q prima berbeda, φ(n)=(p−1)(q−1), yang menghitung unit modulo n. Batas kasus: Rumus ini memakai distinct primes; faktor berulang memerlukan rumus yang berbeda. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Perkalian faktor totien.</p>
<h4>Poin bahasan</h4>
  <p>• Perkalian faktor totien; • besaran terhitung yang diamati: q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: perkalian faktor totien, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Perkalian faktor totien, relasi bab diamati keluarannya melalui q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui q=17. Latihan: peroleh kembali q dari data. Kunci: 17. Yang dibedakan di sini adalah Perkalian faktor totien. Data bab yang dirujuk: Contoh: For distinct primes p=11, q=17, n=187; the formula gives φ(n)=160 and exact residue enumeration counts 160 units..</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Perkalian faktor totien.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-03A; Pemakai: B35-03C; bekal: Perkalian faktor totien. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Rumus φ(pq)</h3></summary>
<p><strong>Catatan:</strong> B35-03C — Rumus φ(pq): contoh exact terikat pada B35-03C-EX; fokusnya Untuk n=pq dengan p,q prima berbeda, φ(n)=(p−1)(q−1), yang menghitung unit modulo n. Batas kasus: Rumus ini memakai distinct primes; faktor berulang memerlukan rumus yang berbeda. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Rumus φ(pq).</p>
<h4>Poin bahasan</h4>
  <p>• Rumus φ(pq); • keluaran data bab yang ditanyakan: n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini rumus φ(pq) diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Rumus φ(pq) dan mengamati n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui n, yang bernilai 187; latihan meminta pembaca memverifikasi angka itu dari data, kunci 187. Data bab yang dirujuk: Contoh: For distinct primes p=11, q=17, n=187; the formula gives φ(n)=160 and exact residue enumeration counts 160 units..</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Rumus φ(pq); batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-03B; Pemakai: B35-03D; bekal: Rumus φ(pq). Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Pengaruh distinct primes</h3></summary>
<p><strong>Catatan:</strong> B35-03D — Pengaruh distinct primes: contoh exact terikat pada B35-03D-EX; fokusnya Untuk n=pq dengan p,q prima berbeda, φ(n)=(p−1)(q−1), yang menghitung unit modulo n. Batas kasus: Rumus ini memakai distinct primes; faktor berulang memerlukan rumus yang berbeda. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Pengaruh distinct primes.</p>
<h4>Poin bahasan</h4>
  <p>• Pengaruh distinct primes; • keluaran data bab yang ditanyakan: totient_formula.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah pengaruh distinct primes; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: totient_formula, dalam rangka Pengaruh distinct primes.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, totient_formula bernilai 160. Sebagai latihan, hitunglah totient_formula dari data itu; kunci 160. Fokusnya ialah Pengaruh distinct primes. Data bab yang dirujuk: Contoh: For distinct primes p=11, q=17, n=187; the formula gives φ(n)=160 and exact residue enumeration counts 160 units..</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Pengaruh distinct primes; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-03C; Pemakai: B35-03E; bekal: Pengaruh distinct primes. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan faktor modulus</h3></summary>
<p><strong>Catatan:</strong> B35-03E — Pemeriksaan faktor modulus: contoh exact terikat pada B35-03E-EX; fokusnya Untuk n=pq dengan p,q prima berbeda, φ(n)=(p−1)(q−1), yang menghitung unit modulo n. Batas kasus: Rumus ini memakai distinct primes; faktor berulang memerlukan rumus yang berbeda. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Pemeriksaan faktor modulus.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan faktor modulus; • pada data bab, yang diperiksa ialah enumerated_unit_count.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan faktor modulus adalah subbab yang memeriksa pemeriksaan faktor modulus dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Pemeriksaan faktor modulus, relasi bab menghasilkan besaran enumerated_unit_count yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran enumerated_unit_count pada data bab adalah 160. Hitung sebagai latihan dan cocokkan dengan kunci 160; subbab ini membacanya dari sudut Pemeriksaan faktor modulus. Data bab yang dirujuk: Contoh: For distinct primes p=11, q=17, n=187; the formula gives φ(n)=160 and exact residue enumeration counts 160 units..</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Pemeriksaan faktor modulus dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-03D; Pemakai: B35-04A; bekal: Pemeriksaan faktor modulus. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: CRT untuk modulus semiprime</h2></summary>
<p><strong>Catatan:</strong> Chinese remainder theorem mengidentifikasi residu modulo pq dengan pasangan residu modulo p dan q ketika p dan q coprime. Batas bab: Penyatuan pasangan residu memakai coprimality; jangan terapkan bentuk produk tanpa syarat. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Reduksi modulo p</h3></summary>
<p><strong>Catatan:</strong> B35-04A — Reduksi modulo p: contoh exact terikat pada B35-04A-EX; fokusnya Chinese remainder theorem mengidentifikasi residu modulo pq dengan pasangan residu modulo p dan q ketika p dan q coprime. Batas kasus: Penyatuan pasangan residu memakai coprimality; jangan terapkan bentuk produk tanpa syarat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Reduksi modulo p.</p>
<h4>Poin bahasan</h4>
  <p>• Reduksi modulo p; • besaran yang diperiksa pada data bab: message.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Reduksi modulo p adalah subbab yang memeriksa reduksi modulo p dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Reduksi modulo p; besaran keluaran yang diamati ialah message.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: n=187, m=42: residues (9 mod 11, 8 mod 17) reconstruct to 42 modulo n. Pemeriksaan eksak: Exact inverse of p modulo q followed by two independent congruence checks. [Bukti lokal terikat teks: B35-04A-EX]. Latihan: pada data contoh di atas, tentukan nilai message. Kunci: 42. Besaran kedua yang diperiksa pada bab ini ialah residue_mod_p, bernilai 9 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 9.</p>
<h4>Batas Cakupan</h4>
  <p>Penyatuan pasangan residu memakai coprimality; jangan terapkan bentuk produk tanpa syarat. Jangan menyimpulkan Kesetaraan residu modulo p dan modulo q secara terpisah harus disatukan dengan CRT, bukan diasumsikan otomatis.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-03E; Pemakai: B35-04B; bekal khas: Reduksi modulo p.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Reduksi modulo q</h3></summary>
<p><strong>Catatan:</strong> B35-04B — Reduksi modulo q: contoh exact terikat pada B35-04B-EX; fokusnya Chinese remainder theorem mengidentifikasi residu modulo pq dengan pasangan residu modulo p dan q ketika p dan q coprime. Batas kasus: Penyatuan pasangan residu memakai coprimality; jangan terapkan bentuk produk tanpa syarat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Reduksi modulo q.</p>
<h4>Poin bahasan</h4>
  <p>• Reduksi modulo q; • pada data bab, yang diperiksa ialah residue_mod_p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini reduksi modulo q diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Reduksi modulo q dan mengamati residue_mod_p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: residue_mod_p=9, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan residue_mod_p sendiri, dengan perhatian khusus pada Reduksi modulo q. Data bab yang dirujuk: Contoh: n=187, m=42: residues (9 mod 11, 8 mod 17) reconstruct to 42 modulo n. Pemeriksaan eksak: Exact.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Reduksi modulo q; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-04A; Pemakai: B35-04C; bekal: Reduksi modulo q. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Pasangan residu CRT</h3></summary>
<p><strong>Catatan:</strong> B35-04C — Pasangan residu CRT: contoh exact terikat pada B35-04C-EX; fokusnya Chinese remainder theorem mengidentifikasi residu modulo pq dengan pasangan residu modulo p dan q ketika p dan q coprime. Batas kasus: Penyatuan pasangan residu memakai coprimality; jangan terapkan bentuk produk tanpa syarat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pasangan residu CRT.</p>
<h4>Poin bahasan</h4>
  <p>• Pasangan residu CRT; • besaran terhitung yang diamati: residue_mod_q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji pasangan residu CRT memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: residue_mod_q, dalam rangka Pasangan residu CRT.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui residue_mod_q=8. Latihan: peroleh kembali residue_mod_q dari data. Kunci: 8. Yang dibedakan di sini adalah Pasangan residu CRT. Data bab yang dirujuk: Contoh: n=187, m=42: residues (9 mod 11, 8 mod 17) reconstruct to 42 modulo n. Pemeriksaan eksak: Exact.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Pasangan residu CRT dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-04B; Pemakai: B35-04D; bekal: Pasangan residu CRT. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Keunikan kelas modulo pq</h3></summary>
<p><strong>Catatan:</strong> B35-04D — Keunikan kelas modulo pq: contoh exact terikat pada B35-04D-EX; fokusnya Chinese remainder theorem mengidentifikasi residu modulo pq dengan pasangan residu modulo p dan q ketika p dan q coprime. Batas kasus: Penyatuan pasangan residu memakai coprimality; jangan terapkan bentuk produk tanpa syarat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Keunikan kelas modulo pq.</p>
<h4>Poin bahasan</h4>
  <p>• Keunikan kelas modulo pq; • besaran yang diperiksa pada data bab: crt_reconstruction.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: keunikan kelas modulo pq, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: crt_reconstruction, dalam rangka Keunikan kelas modulo pq.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui crt_reconstruction, yang bernilai 42; latihan meminta pembaca memverifikasi angka itu dari data, kunci 42. Data bab yang dirujuk: Contoh: n=187, m=42: residues (9 mod 11, 8 mod 17) reconstruct to 42 modulo n. Pemeriksaan eksak: Exact.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Keunikan kelas modulo pq: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-04C; Pemakai: B35-04E; bekal: Keunikan kelas modulo pq. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Syarat coprimality</h3></summary>
<p><strong>Catatan:</strong> B35-04E — Syarat coprimality: contoh exact terikat pada B35-04E-EX; fokusnya Chinese remainder theorem mengidentifikasi residu modulo pq dengan pasangan residu modulo p dan q ketika p dan q coprime. Batas kasus: Penyatuan pasangan residu memakai coprimality; jangan terapkan bentuk produk tanpa syarat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Syarat coprimality.</p>
<h4>Poin bahasan</h4>
  <p>• Syarat coprimality; • keluaran data bab yang ditanyakan: congruence_p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Syarat coprimality adalah subbab yang memeriksa syarat coprimality dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Syarat coprimality, relasi bab menghasilkan besaran congruence_p yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, congruence_p bernilai ya. Sebagai latihan, hitunglah congruence_p dari data itu; kunci ya. Fokusnya ialah Syarat coprimality. Data bab yang dirujuk: Contoh: n=187, m=42: residues (9 mod 11, 8 mod 17) reconstruct to 42 modulo n. Pemeriksaan eksak: Exact.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Syarat coprimality.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-04D; Pemakai: B35-05A; bekal: Syarat coprimality. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Pemilihan eksponen dan relasi kunci</h2></summary>
<p><strong>Catatan:</strong> RSA textbook memilih gcd(e,φ(n))=1 dan d sebagai invers e modulo φ(n), sehingga ed=1+kφ(n) untuk suatu integer k. Batas bab: Relasi key hanya memberi correctness aljabar di ruang residu yang dinyatakan; ia tidak menetapkan ukuran aman. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Syarat gcd(e,φ(n))=1</h3></summary>
<p><strong>Catatan:</strong> B35-05A — Syarat gcd(e,φ(n))=1: contoh exact terikat pada B35-05A-EX; fokusnya RSA textbook memilih gcd(e,φ(n))=1 dan d sebagai invers e modulo φ(n), sehingga ed=1+kφ(n) untuk suatu integer k. Batas kasus: Relasi key hanya memberi correctness aljabar di ruang residu yang dinyatakan; ia tidak menetapkan ukuran aman. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Syarat gcd(e,φ(n))=1.</p>
<h4>Poin bahasan</h4>
  <p>• Syarat gcd(e,φ(n))=1; • besaran yang diperiksa pada data bab: phi_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Syarat gcd(e,φ(n))=1 adalah subbab yang memeriksa syarat gcd(e,φ(n))=1 dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Syarat gcd(e,φ(n))=1; besaran keluaran yang diamati ialah phi_n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ(187)=160, gcd(7,160)=1, so d=23 and ed mod φ(n)=1. Pemeriksaan eksak: Extended inverse computed by Python modular inverse and checked by multiplication modulo φ(n). [Bukti lokal terikat teks: B35-05A-EX]. Latihan: pada data contoh di atas, tentukan nilai phi_n. Kunci: 160. Besaran kedua yang diperiksa pada bab ini ialah e, bernilai 7 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 7.</p>
<h4>Batas Cakupan</h4>
  <p>Relasi key hanya memberi correctness aljabar di ruang residu yang dinyatakan; ia tidak menetapkan ukuran aman. Jangan menyimpulkan Memilih e tanpa invers modulo φ(n) membuat eksponen dekripsi yang didefinisikan ini tidak tersedia.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-04E; Pemakai: B35-05B; bekal khas: Syarat gcd(e,φ(n))=1.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Extended Euclid untuk d</h3></summary>
<p><strong>Catatan:</strong> B35-05B — Extended Euclid untuk d: contoh exact terikat pada B35-05B-EX; fokusnya RSA textbook memilih gcd(e,φ(n))=1 dan d sebagai invers e modulo φ(n), sehingga ed=1+kφ(n) untuk suatu integer k. Batas kasus: Relasi key hanya memberi correctness aljabar di ruang residu yang dinyatakan; ia tidak menetapkan ukuran aman. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Extended Euclid untuk d.</p>
<h4>Poin bahasan</h4>
  <p>• Extended Euclid untuk d; • pada data bab, yang diperiksa ialah e.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah extended Euclid untuk d; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: e, dalam rangka Extended Euclid untuk d.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, e terhitung 7. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Extended Euclid untuk d. Data bab yang dirujuk: Contoh: φ(187)=160, gcd(7,160)=1, so d=23 and ed mod φ(n)=1. Pemeriksaan eksak: Extended inverse computed by Python modular inverse.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Extended Euclid untuk d: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-05A; Pemakai: B35-05C; bekal: Extended Euclid untuk d. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Persamaan ed=1+kφ(n)</h3></summary>
<p><strong>Catatan:</strong> B35-05C — Persamaan ed=1+kφ(n): contoh exact terikat pada B35-05C-EX; fokusnya RSA textbook memilih gcd(e,φ(n))=1 dan d sebagai invers e modulo φ(n), sehingga ed=1+kφ(n) untuk suatu integer k. Batas kasus: Relasi key hanya memberi correctness aljabar di ruang residu yang dinyatakan; ia tidak menetapkan ukuran aman. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Persamaan ed=1+kφ(n).</p>
<h4>Poin bahasan</h4>
  <p>• Persamaan ed=1+kφ(n); • besaran terhitung yang diamati: gcd_e_phi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: persamaan ed=1+kφ(n), dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Persamaan ed=1+kφ(n) dan mengamati gcd_e_phi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: gcd_e_phi=1, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan gcd_e_phi sendiri, dengan perhatian khusus pada Persamaan ed=1+kφ(n). Data bab yang dirujuk: Contoh: φ(187)=160, gcd(7,160)=1, so d=23 and ed mod φ(n)=1. Pemeriksaan eksak: Extended inverse computed by Python modular inverse.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Persamaan ed=1+kφ(n); batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-05B; Pemakai: B35-05D; bekal: Persamaan ed=1+kφ(n). Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Makna invers eksponen</h3></summary>
<p><strong>Catatan:</strong> B35-05D — Makna invers eksponen: contoh exact terikat pada B35-05D-EX; fokusnya RSA textbook memilih gcd(e,φ(n))=1 dan d sebagai invers e modulo φ(n), sehingga ed=1+kφ(n) untuk suatu integer k. Batas kasus: Relasi key hanya memberi correctness aljabar di ruang residu yang dinyatakan; ia tidak menetapkan ukuran aman. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Makna invers eksponen.</p>
<h4>Poin bahasan</h4>
  <p>• Makna invers eksponen; • pada data bab, yang diperiksa ialah d.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Makna invers eksponen adalah subbab yang memeriksa makna invers eksponen dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Makna invers eksponen, relasi bab menghasilkan besaran d yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui d=23. Latihan: peroleh kembali d dari data. Kunci: 23. Yang dibedakan di sini adalah Makna invers eksponen. Data bab yang dirujuk: Contoh: φ(187)=160, gcd(7,160)=1, so d=23 and ed mod φ(n)=1. Pemeriksaan eksak: Extended inverse computed by Python modular inverse.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Makna invers eksponen dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-05C; Pemakai: B35-05E; bekal: Makna invers eksponen. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Batas pemilihan toy key</h3></summary>
<p><strong>Catatan:</strong> B35-05E — Batas pemilihan toy key: contoh exact terikat pada B35-05E-EX; fokusnya RSA textbook memilih gcd(e,φ(n))=1 dan d sebagai invers e modulo φ(n), sehingga ed=1+kφ(n) untuk suatu integer k. Batas kasus: Relasi key hanya memberi correctness aljabar di ruang residu yang dinyatakan; ia tidak menetapkan ukuran aman. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas pemilihan toy key.</p>
<h4>Poin bahasan</h4>
  <p>• Batas pemilihan toy key; • besaran yang diperiksa pada data bab: ed_mod_phi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini batas pemilihan toy key diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas pemilihan toy key dan mengamati ed_mod_phi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui ed_mod_phi, yang bernilai 1; latihan meminta pembaca memverifikasi angka itu dari data, kunci 1. Data bab yang dirujuk: Contoh: φ(187)=160, gcd(7,160)=1, so d=23 and ed mod φ(n)=1. Pemeriksaan eksak: Extended inverse computed by Python modular inverse.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas pemilihan toy key dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-05D; Pemakai: B35-06A; bekal: Batas pemilihan toy key. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Correctness RSA pada unit</h2></summary>
<p><strong>Catatan:</strong> Untuk m unit modulo n=pq, teorema Euler bersama ed≡1 mod φ(n) memberi m^{ed}≡m mod n. Batas bab: Bukti ini hanya menutup residu yang coprime dengan n. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Hipotesis unit</h3></summary>
<p><strong>Catatan:</strong> B35-06A — Hipotesis unit: contoh exact terikat pada B35-06A-EX; fokusnya Untuk m unit modulo n=pq, teorema Euler bersama ed≡1 mod φ(n) memberi m^{ed}≡m mod n. Batas kasus: Bukti ini hanya menutup residu yang coprime dengan n. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Hipotesis unit.</p>
<h4>Poin bahasan</h4>
  <p>• Hipotesis unit; • besaran yang diperiksa pada data bab: message.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Hipotesis unit adalah subbab yang memeriksa hipotesis unit dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Hipotesis unit; besaran keluaran yang diamati ialah message.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For unit m=2 mod n=187, gcd(m,n)=1; c=m^e mod n=128 and c^d mod n=2. Pemeriksaan eksak: Exact modular exponentiation, gcd check and key-relation check for a unit residue. [Bukti lokal terikat teks: B35-06A-EX]. Latihan: pada data contoh di atas, tentukan nilai message. Kunci: 2. Besaran kedua yang diperiksa pada bab ini ialah gcd_m_n, bernilai 1 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 1.</p>
<h4>Batas Cakupan</h4>
  <p>Bukti ini hanya menutup residu yang coprime dengan n. Jangan menyimpulkan Menggunakan teorema Euler pada m yang bukan unit adalah lompatan yang tidak sah.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-05E; Pemakai: B35-06B; bekal khas: Hipotesis unit.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Pangkat ed</h3></summary>
<p><strong>Catatan:</strong> B35-06B — Pangkat ed: contoh exact terikat pada B35-06B-EX; fokusnya Untuk m unit modulo n=pq, teorema Euler bersama ed≡1 mod φ(n) memberi m^{ed}≡m mod n. Batas kasus: Bukti ini hanya menutup residu yang coprime dengan n. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pangkat ed.</p>
<h4>Poin bahasan</h4>
  <p>• Pangkat ed; • besaran yang diperiksa pada data bab: gcd_m_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pangkat ed adalah subbab yang memeriksa pangkat ed dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Pangkat ed, relasi bab diamati keluarannya melalui gcd_m_n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai gcd_m_n yang sah pada contoh bab: 1. Pembaca menghitungnya sebagai latihan (kunci 1) sambil menelaah Pangkat ed. Data bab yang dirujuk: Contoh: For unit m=2 mod n=187, gcd(m,n)=1; c=m^e mod n=128 and c^d mod n=2. Pemeriksaan eksak: Exact modular.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Pangkat ed dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-06A; Pemakai: B35-06C; bekal: Pangkat ed. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Penerapan Euler</h3></summary>
<p><strong>Catatan:</strong> B35-06C — Penerapan Euler: contoh exact terikat pada B35-06C-EX; fokusnya Untuk m unit modulo n=pq, teorema Euler bersama ed≡1 mod φ(n) memberi m^{ed}≡m mod n. Batas kasus: Bukti ini hanya menutup residu yang coprime dengan n. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Penerapan Euler.</p>
<h4>Poin bahasan</h4>
  <p>• Penerapan Euler; • besaran terhitung yang diamati: is_unit.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: penerapan Euler, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Penerapan Euler, relasi bab diamati keluarannya melalui is_unit.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, is_unit terhitung ya. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Penerapan Euler. Data bab yang dirujuk: Contoh: For unit m=2 mod n=187, gcd(m,n)=1; c=m^e mod n=128 and c^d mod n=2. Pemeriksaan eksak: Exact modular. Pertanyaan khas penutup subbab ini menyangkut message, terhitung 2 pada data bab — kunci: 2.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Penerapan Euler: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-06B; Pemakai: B35-06D; bekal: Penerapan Euler. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Substitusi kφ(n)+1</h3></summary>
<p><strong>Catatan:</strong> B35-06D — Substitusi kφ(n)+1: contoh exact terikat pada B35-06D-EX; fokusnya Untuk m unit modulo n=pq, teorema Euler bersama ed≡1 mod φ(n) memberi m^{ed}≡m mod n. Batas kasus: Bukti ini hanya menutup residu yang coprime dengan n. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Substitusi kφ(n)+1.</p>
<h4>Poin bahasan</h4>
  <p>• Substitusi kφ(n)+1; • besaran terhitung yang diamati: ciphertext.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah substitusi kφ(n)+1; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: ciphertext, dalam rangka Substitusi kφ(n)+1.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: ciphertext=128, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan ciphertext sendiri, dengan perhatian khusus pada Substitusi kφ(n)+1. Data bab yang dirujuk: Contoh: For unit m=2 mod n=187, gcd(m,n)=1; c=m^e mod n=128 and c^d mod n=2. Pemeriksaan eksak: Exact modular.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Substitusi kφ(n)+1; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-06C; Pemakai: B35-06E; bekal: Substitusi kφ(n)+1. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Kesimpulan untuk unit</h3></summary>
<p><strong>Catatan:</strong> B35-06E — Kesimpulan untuk unit: contoh exact terikat pada B35-06E-EX; fokusnya Untuk m unit modulo n=pq, teorema Euler bersama ed≡1 mod φ(n) memberi m^{ed}≡m mod n. Batas kasus: Bukti ini hanya menutup residu yang coprime dengan n. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Kesimpulan untuk unit.</p>
<h4>Poin bahasan</h4>
  <p>• Kesimpulan untuk unit; • pada data bab, yang diperiksa ialah recovered.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah kesimpulan untuk unit; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Kesimpulan untuk unit, relasi bab diamati keluarannya melalui recovered.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui recovered=2. Latihan: peroleh kembali recovered dari data. Kunci: 2. Yang dibedakan di sini adalah Kesimpulan untuk unit. Data bab yang dirujuk: Contoh: For unit m=2 mod n=187, gcd(m,n)=1; c=m^e mod n=128 and c^d mod n=2. Pemeriksaan eksak: Exact modular. Yang membuat latihan subbab ini berbeda ialah kehadiran gcd_m_n bernilai 1 pada data bab (kunci 1).</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Kesimpulan untuk unit: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-06D; Pemakai: B35-06F; bekal: Kesimpulan untuk unit. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>F. Batas penerapan argumen Euler pada residu nonunit</h3></summary>
<p><strong>Catatan:</strong> B35-06F — Batas penerapan argumen Euler pada residu nonunit: contoh exact terikat pada B35-06F-EX; fokusnya Untuk m unit modulo n=pq, teorema Euler bersama ed≡1 mod φ(n) memberi m^{ed}≡m mod n. Batas kasus: Bukti ini hanya menutup residu yang coprime dengan n. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menguji kondisi tepi dan tandingan untuk dalam lingkup Batas penerapan argumen Euler pada residu nonunit.</p>
<h4>Poin bahasan</h4>
  <p>• Batas penerapan argumen Euler pada residu nonunit; • pada data bab, yang diperiksa ialah recovered_equals_m.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas penerapan argumen Euler pada residu nonunit memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Batas penerapan argumen Euler pada residu nonunit, relasi bab diamati keluarannya melalui recovered_equals_m.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui recovered_equals_m, yang bernilai ya; latihan meminta pembaca memverifikasi angka itu dari data, kunci ya. Data bab yang dirujuk: Contoh: For unit m=2 mod n=187, gcd(m,n)=1; c=m^e mod n=128 and c^d mod n=2. Pemeriksaan eksak: Exact modular.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Batas penerapan argumen Euler pada residu nonunit.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-06E; Pemakai: B35-07A; bekal: Batas penerapan argumen Euler pada residu nonunit. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Correctness RSA untuk seluruh residu</h2></summary>
<p><strong>Catatan:</strong> Untuk modulus pq dan eksponen yang sama, reduksi modulo p dan q serta CRT menangani residu yang habis dibagi faktor; residu nol ditangani eksplisit. Batas bab: Argumen memakai dua faktor prima berbeda dan relasi eksponen modulo φ(pq). Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Pemisahan p|m dan p∤m</h3></summary>
<p><strong>Catatan:</strong> B35-07A — Pemisahan p|m dan p∤m: contoh exact terikat pada B35-07A-EX; fokusnya Untuk modulus pq dan eksponen yang sama, reduksi modulo p dan q serta CRT menangani residu yang habis dibagi faktor; residu nol ditangani eksplisit. Batas kasus: Argumen memakai dua faktor prima berbeda dan relasi eksponen modulo φ(pq). Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Pemisahan p|m dan p∤m.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan p|m dan p∤m; • besaran yang diperiksa pada data bab: n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemisahan p|m dan p∤m adalah subbab yang memeriksa pemisahan p|m dan p∤m dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Pemisahan p|m dan p∤m; besaran keluaran yang diamati ialah n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=0: c=0, Dec(c)=0; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular exponentiation with pow(base, exponent, modulus); p,q are distinct primes. [Bukti lokal terikat teks: B35-07A-EX]. Latihan: pada data contoh di atas, tentukan nilai n. Kunci: 187. Satu besaran lain yang menjadi ciri subbab ini adalah phi_n dengan nilai 160 pada data bab; cocokan sebagai kunci kedua: 160. Besaran pendamping yang juga diperiksa di sini ialah e, bernilai 7 pada data bab; pembaca mencocokkannya setelah latihan utama. Kunci pendamping: 7. Sebagai pemeriksaan kedua, subbab ini menanyakan d. Pada data bab d=23; kunci pemeriksaan kedua ini 23, melengkapi fokus Pemisahan p|m dan p∤m. Besaran kedua yang diperiksa pada bab ini ialah phi_n, bernilai 160 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 160. Satu hal lagi yang hanya ditanyakan di sini: nilai message pada data bab, yaitu 0 (kunci). Pembaca juga diminta memeriksa key_relation; pada data bab hasilnya 1, dan angka itu menjadi kunci kedua subbab ini. Ciri latihan subbab ini terletak pada recovered: data bab memberi 0; kunci yang dicocokkan ialah 0.</p>
<h4>Batas Cakupan</h4>
  <p>Argumen memakai dua faktor prima berbeda dan relasi eksponen modulo φ(pq). Jangan menyimpulkan Kasus m=0 tidak perlu dipaksa menjadi unit untuk membuktikan identitas.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-06F; Pemakai: B35-07B; bekal khas: Pemisahan p|m dan p∤m.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Pemisahan q|m dan q∤m</h3></summary>
<p><strong>Catatan:</strong> B35-07B — Pemisahan q|m dan q∤m: contoh exact terikat pada B35-07B-EX; fokusnya Untuk modulus pq dan eksponen yang sama, reduksi modulo p dan q serta CRT menangani residu yang habis dibagi faktor; residu nol ditangani eksplisit. Batas kasus: Argumen memakai dua faktor prima berbeda dan relasi eksponen modulo φ(pq). Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pemisahan q|m dan q∤m.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan q|m dan q∤m; • pada data bab, yang diperiksa ialah phi_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemisahan q|m dan q∤m diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Pemisahan q|m dan q∤m dan mengamati phi_n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan phi_n senilai 160; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Pemisahan q|m dan q∤m. Data bab yang dirujuk: Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=0: c=0, Dec(c)=0; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular. Pembaca juga diminta memeriksa ciphertext; pada data bab hasilnya 0, dan angka itu menjadi kunci kedua subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Pemisahan q|m dan q∤m; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-07A; Pemakai: B35-07C; bekal: Pemisahan q|m dan q∤m. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Kasus residu nol</h3></summary>
<p><strong>Catatan:</strong> B35-07C — Kasus residu nol: contoh exact terikat pada B35-07C-EX; fokusnya Untuk modulus pq dan eksponen yang sama, reduksi modulo p dan q serta CRT menangani residu yang habis dibagi faktor; residu nol ditangani eksplisit. Batas kasus: Argumen memakai dua faktor prima berbeda dan relasi eksponen modulo φ(pq). Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Kasus residu nol.</p>
<h4>Poin bahasan</h4>
  <p>• Kasus residu nol; • pada data bab, yang diperiksa ialah e.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kasus residu nol adalah subbab yang memeriksa kasus residu nol dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Kasus residu nol, relasi bab menghasilkan besaran e yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai e yang sah pada contoh bab: 7. Pembaca menghitungnya sebagai latihan (kunci 7) sambil menelaah Kasus residu nol. Data bab yang dirujuk: Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=0: c=0, Dec(c)=0; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Kasus residu nol.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-07B; Pemakai: B35-07D; bekal: Kasus residu nol. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Kesesuaian eksponen modulo faktor</h3></summary>
<p><strong>Catatan:</strong> B35-07D — Kesesuaian eksponen modulo faktor: contoh exact terikat pada B35-07D-EX; fokusnya Untuk modulus pq dan eksponen yang sama, reduksi modulo p dan q serta CRT menangani residu yang habis dibagi faktor; residu nol ditangani eksplisit. Batas kasus: Argumen memakai dua faktor prima berbeda dan relasi eksponen modulo φ(pq). Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Kesesuaian eksponen modulo faktor.</p>
<h4>Poin bahasan</h4>
  <p>• Kesesuaian eksponen modulo faktor; • besaran yang diperiksa pada data bab: d.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah kesesuaian eksponen modulo faktor; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Kesesuaian eksponen modulo faktor dan mengamati d.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, d terhitung 23. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Kesesuaian eksponen modulo faktor. Data bab yang dirujuk: Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=0: c=0, Dec(c)=0; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular. Sebagai pembeda dari subbab pasangannya, subbab ini menanyakan phi_n yang bernilai 160 pada data bab (kunci: 160).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Kesesuaian eksponen modulo faktor; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-07C; Pemakai: B35-07E; bekal: Kesesuaian eksponen modulo faktor. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Penggabungan CRT</h3></summary>
<p><strong>Catatan:</strong> B35-07E — Penggabungan CRT: contoh exact terikat pada B35-07E-EX; fokusnya Untuk modulus pq dan eksponen yang sama, reduksi modulo p dan q serta CRT menangani residu yang habis dibagi faktor; residu nol ditangani eksplisit. Batas kasus: Argumen memakai dua faktor prima berbeda dan relasi eksponen modulo φ(pq). Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Penggabungan CRT.</p>
<h4>Poin bahasan</h4>
  <p>• Penggabungan CRT; • besaran yang diperiksa pada data bab: message.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji penggabungan CRT memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Penggabungan CRT; besaran keluaran yang diamati ialah message.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: message=0, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan message sendiri, dengan perhatian khusus pada Penggabungan CRT. Data bab yang dirujuk: Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=0: c=0, Dec(c)=0; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Penggabungan CRT dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-07D; Pemakai: B35-08A; bekal: Penggabungan CRT. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Eksponensiasi modular dan repeated squaring</h2></summary>
<p><strong>Catatan:</strong> Eksponensiasi biner menghitung a^e mod n dengan kuadrat berulang dan reduksi modulo n pada setiap tahap. Batas bab: Prosedur ini menghitung operasi modular textbook, bukan operasi padding atau protokol. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Ekspansi eksponen biner</h3></summary>
<p><strong>Catatan:</strong> B35-08A — Ekspansi eksponen biner: contoh exact terikat pada B35-08A-EX; fokusnya Eksponensiasi biner menghitung a^e mod n dengan kuadrat berulang dan reduksi modulo n pada setiap tahap. Batas kasus: Prosedur ini menghitung operasi modular textbook, bukan operasi padding atau protokol. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Ekspansi eksponen biner.</p>
<h4>Poin bahasan</h4>
  <p>• Ekspansi eksponen biner; • besaran yang diperiksa pada data bab: message.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Ekspansi eksponen biner adalah subbab yang memeriksa ekspansi eksponen biner dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Ekspansi eksponen biner; besaran keluaran yang diamati ialah message.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: m=141, e=7=(111)_2: trace residues end at m^e mod n=180; built-in exact modular power gives 180. Pemeriksaan eksak: Explicit square-and-multiply trace, cross-checked against Python modular exponentiation. [Bukti lokal terikat teks: B35-08A-EX]. Latihan: pada data contoh di atas, tentukan nilai message. Kunci: 141. Besaran kedua yang diperiksa pada bab ini ialah exponent, bernilai 7 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 7.</p>
<h4>Batas Cakupan</h4>
  <p>Prosedur ini menghitung operasi modular textbook, bukan operasi padding atau protokol. Jangan menyimpulkan Menghitung pangkat integer penuh sebelum mereduksi dapat memperbesar bilangan tanpa perlu.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-07E; Pemakai: B35-08B; bekal khas: Ekspansi eksponen biner.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Kuadrat berulang</h3></summary>
<p><strong>Catatan:</strong> B35-08B — Kuadrat berulang: contoh exact terikat pada B35-08B-EX; fokusnya Eksponensiasi biner menghitung a^e mod n dengan kuadrat berulang dan reduksi modulo n pada setiap tahap. Batas kasus: Prosedur ini menghitung operasi modular textbook, bukan operasi padding atau protokol. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Kuadrat berulang.</p>
<h4>Poin bahasan</h4>
  <p>• Kuadrat berulang; • pada data bab, yang diperiksa ialah exponent.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini kuadrat berulang diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Kuadrat berulang, relasi bab menghasilkan besaran exponent yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: exponent. Pada contoh bab nilainya 7 — hitunglah sebagai latihan, kunci 7. Data bab yang dirujuk: Contoh: m=141, e=7=(111)_2: trace residues end at m^e mod n=180; built-in exact modular power gives 180. Pemeriksaan eksak:. Ciri latihan subbab ini terletak pada binary_exponent: data bab memberi 111; kunci yang dicocokkan ialah 111.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Kuadrat berulang dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-08A; Pemakai: B35-08C; bekal: Kuadrat berulang. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Reduksi modulo n</h3></summary>
<p><strong>Catatan:</strong> B35-08C — Reduksi modulo n: contoh exact terikat pada B35-08C-EX; fokusnya Eksponensiasi biner menghitung a^e mod n dengan kuadrat berulang dan reduksi modulo n pada setiap tahap. Batas kasus: Prosedur ini menghitung operasi modular textbook, bukan operasi padding atau protokol. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Reduksi modulo n.</p>
<h4>Poin bahasan</h4>
  <p>• Reduksi modulo n; • pada data bab, yang diperiksa ialah binary_exponent.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: reduksi modulo n, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Reduksi modulo n dan mengamati binary_exponent.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan binary_exponent senilai 111; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Reduksi modulo n. Data bab yang dirujuk: Contoh: m=141, e=7=(111)_2: trace residues end at m^e mod n=180; built-in exact modular power gives 180. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Reduksi modulo n.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-08B; Pemakai: B35-08D; bekal: Reduksi modulo n. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Jejak residu antara</h3></summary>
<p><strong>Catatan:</strong> B35-08D — Jejak residu antara: contoh exact terikat pada B35-08D-EX; fokusnya Eksponensiasi biner menghitung a^e mod n dengan kuadrat berulang dan reduksi modulo n pada setiap tahap. Batas kasus: Prosedur ini menghitung operasi modular textbook, bukan operasi padding atau protokol. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Jejak residu antara.</p>
<h4>Poin bahasan</h4>
  <p>• Jejak residu antara; • keluaran data bab yang ditanyakan: repeated_squaring.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji jejak residu antara memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Jejak residu antara dan mengamati repeated_squaring.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai repeated_squaring yang sah pada contoh bab: 180. Pembaca menghitungnya sebagai latihan (kunci 180) sambil menelaah Jejak residu antara. Data bab yang dirujuk: Contoh: m=141, e=7=(111)_2: trace residues end at m^e mod n=180; built-in exact modular power gives 180. Pemeriksaan eksak:. Tidak ditanyakan di tempat lain dalam pasangan ini: binary_exponent pada data bab, yang nilainya 111 (kunci 111).</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Jejak residu antara dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-08C; Pemakai: B35-08E; bekal: Jejak residu antara. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan hasil akhir</h3></summary>
<p><strong>Catatan:</strong> B35-08E — Pemeriksaan hasil akhir: contoh exact terikat pada B35-08E-EX; fokusnya Eksponensiasi biner menghitung a^e mod n dengan kuadrat berulang dan reduksi modulo n pada setiap tahap. Batas kasus: Prosedur ini menghitung operasi modular textbook, bukan operasi padding atau protokol. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Pemeriksaan hasil akhir.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan hasil akhir; • keluaran data bab yang ditanyakan: pow_mod.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemeriksaan hasil akhir diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Pemeriksaan hasil akhir, relasi bab menghasilkan besaran pow_mod yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, pow_mod terhitung 180. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Pemeriksaan hasil akhir. Data bab yang dirujuk: Contoh: m=141, e=7=(111)_2: trace residues end at m^e mod n=180; built-in exact modular power gives 180. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Pemeriksaan hasil akhir; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-08D; Pemakai: B35-09A; bekal: Pemeriksaan hasil akhir. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Enkripsi dan dekripsi toy RSA</h2></summary>
<p><strong>Catatan:</strong> Contoh kecil menguji relasi enc/dec pada residu eksplisit; keberhasilan contoh hanya memeriksa aritmetika toy. Batas bab: Angka kecil bukan ukuran kunci, rekomendasi parameter, atau bukti keamanan. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Pemilihan residu m</h3></summary>
<p><strong>Catatan:</strong> B35-09A — Pemilihan residu m: contoh exact terikat pada B35-09A-EX; fokusnya Contoh kecil menguji relasi enc/dec pada residu eksplisit; keberhasilan contoh hanya memeriksa aritmetika toy. Batas kasus: Angka kecil bukan ukuran kunci, rekomendasi parameter, atau bukti keamanan. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Pemilihan residu m.</p>
<h4>Poin bahasan</h4>
  <p>• Pemilihan residu m; • besaran yang diperiksa pada data bab: n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemilihan residu m adalah subbab yang memeriksa pemilihan residu m dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Pemilihan residu m; besaran keluaran yang diamati ialah n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=158: c=27, Dec(c)=158; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular exponentiation with pow(base, exponent, modulus); p,q are distinct primes. [Bukti lokal terikat teks: B35-09A-EX]. Latihan: pada data contoh di atas, tentukan nilai n. Kunci: 187. Sebagai pemeriksaan kedua, subbab ini menanyakan phi_n. Pada data bab phi_n=160; kunci pemeriksaan kedua ini 160, melengkapi fokus Pemilihan residu m. Latihan lanjutan subbab ini memakai e: dari data bab diperoleh 7. Kunci lanjutan: 7. Besaran ini tidak ditanyakan pada subbab tetangga. Satu besaran lain yang menjadi ciri subbab ini adalah d dengan nilai 23 pada data bab; cocokan sebagai kunci kedua: 23. Besaran kedua yang diperiksa pada bab ini ialah phi_n, bernilai 160 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 160. Terakhir, hitung pula ciphertext dari data bab; hasilnya 27 dan berfungsi sebagai kunci pembeda subbab ini. Sebagai pembeda dari subbab pasangannya, subbab ini menanyakan message yang bernilai 158 pada data bab (kunci: 158). Tidak ditanyakan di tempat lain dalam pasangan ini: recovered pada data bab, yang nilainya 158 (kunci 158).</p>
<h4>Batas Cakupan</h4>
  <p>Angka kecil bukan ukuran kunci, rekomendasi parameter, atau bukti keamanan. Jangan menyimpulkan Satu pasangan m,c yang berhasil tidak membuktikan correctness seluruh skema.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-08E; Pemakai: B35-09B; bekal khas: Pemilihan residu m.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Pangkat publik</h3></summary>
<p><strong>Catatan:</strong> B35-09B — Pangkat publik: contoh exact terikat pada B35-09B-EX; fokusnya Contoh kecil menguji relasi enc/dec pada residu eksplisit; keberhasilan contoh hanya memeriksa aritmetika toy. Batas kasus: Angka kecil bukan ukuran kunci, rekomendasi parameter, atau bukti keamanan. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pangkat publik.</p>
<h4>Poin bahasan</h4>
  <p>• Pangkat publik; • pada data bab, yang diperiksa ialah phi_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah pangkat publik; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: phi_n, dalam rangka Pangkat publik.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan phi_n pada data contoh bab. Kunci: 160. Penekanannya terletak pada Pangkat publik, bukan pada penggantian data. Data bab yang dirujuk: Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=158: c=27, Dec(c)=158; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pangkat publik: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-09A; Pemakai: B35-09C; bekal: Pangkat publik. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Ciphertext residu</h3></summary>
<p><strong>Catatan:</strong> B35-09C — Ciphertext residu: contoh exact terikat pada B35-09C-EX; fokusnya Contoh kecil menguji relasi enc/dec pada residu eksplisit; keberhasilan contoh hanya memeriksa aritmetika toy. Batas kasus: Angka kecil bukan ukuran kunci, rekomendasi parameter, atau bukti keamanan. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Ciphertext residu.</p>
<h4>Poin bahasan</h4>
  <p>• Ciphertext residu; • besaran yang diperiksa pada data bab: e.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji ciphertext residu memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Ciphertext residu, relasi bab diamati keluarannya melalui e.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: e. Pada contoh bab nilainya 7 — hitunglah sebagai latihan, kunci 7. Data bab yang dirujuk: Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=158: c=27, Dec(c)=158; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular. Pertanyaan khas penutup subbab ini menyangkut recovered, terhitung 158 pada data bab — kunci: 158.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Ciphertext residu; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-09B; Pemakai: B35-09D; bekal: Ciphertext residu. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Pangkat privat</h3></summary>
<p><strong>Catatan:</strong> B35-09D — Pangkat privat: contoh exact terikat pada B35-09D-EX; fokusnya Contoh kecil menguji relasi enc/dec pada residu eksplisit; keberhasilan contoh hanya memeriksa aritmetika toy. Batas kasus: Angka kecil bukan ukuran kunci, rekomendasi parameter, atau bukti keamanan. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Pangkat privat.</p>
<h4>Poin bahasan</h4>
  <p>• Pangkat privat; • besaran terhitung yang diamati: d.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pangkat privat diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Pangkat privat dan mengamati d.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan d senilai 23; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Pangkat privat. Data bab yang dirujuk: Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=158: c=27, Dec(c)=158; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular. Yang membuat latihan subbab ini berbeda ialah kehadiran phi_n bernilai 160 pada data bab (kunci 160).</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Pangkat privat; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-09C; Pemakai: B35-09E; bekal: Pangkat privat. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Perbandingan m' dan m</h3></summary>
<p><strong>Catatan:</strong> B35-09E — Perbandingan m' dan m: contoh exact terikat pada B35-09E-EX; fokusnya Contoh kecil menguji relasi enc/dec pada residu eksplisit; keberhasilan contoh hanya memeriksa aritmetika toy. Batas kasus: Angka kecil bukan ukuran kunci, rekomendasi parameter, atau bukti keamanan. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Perbandingan m' dan m.</p>
<h4>Poin bahasan</h4>
  <p>• Perbandingan m' dan m; • pada data bab, yang diperiksa ialah message.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini perbandingan m' dan m diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: message, dalam rangka Perbandingan m' dan m.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai message yang sah pada contoh bab: 158. Pembaca menghitungnya sebagai latihan (kunci 158) sambil menelaah Perbandingan m' dan m. Data bab yang dirujuk: Contoh: p=11, q=17, n=187, φ(n)=160, e=7, d=23, m=158: c=27, Dec(c)=158; ed mod φ(n)=1. Pemeriksaan eksak: Exact integer modular. Satu hal lagi yang hanya ditanyakan di sini: nilai phi_n pada data bab, yaitu 160 (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Perbandingan m' dan m; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-09D; Pemakai: B35-10A; bekal: Perbandingan m' dan m. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Faktorisasi dan perolehan kunci privat</h2></summary>
<p><strong>Catatan:</strong> Jika faktor p,q diketahui, nilai φ(pq) dapat dihitung dan invers e memberi d pada model textbook. Batas bab: Implikasi ini bukan klaim ekuivalensi umum antara RSA inversion dan factoring. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Faktor menjadi totien</h3></summary>
<p><strong>Catatan:</strong> B35-10A — Faktor menjadi totien: contoh exact terikat pada B35-10A-EX; fokusnya Jika faktor p,q diketahui, nilai φ(pq) dapat dihitung dan invers e memberi d pada model textbook. Batas kasus: Implikasi ini bukan klaim ekuivalensi umum antara RSA inversion dan factoring. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Faktor menjadi totien.</p>
<h4>Poin bahasan</h4>
  <p>• Faktor menjadi totien; • besaran yang diperiksa pada data bab: distinct.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Faktor menjadi totien adalah subbab yang memeriksa faktor menjadi totien dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Faktor menjadi totien; besaran keluaran yang diamati ialah distinct.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For factors 11,17, n=187, φ(n)=160, e=7, and the inverse exponent is d=23. Pemeriksaan eksak: Trial division for the two toy factors, exact totient formula and modular inverse; no factoring attack is modeled. [Bukti lokal terikat teks: B35-10A-EX]. Latihan: pada data contoh di atas, apakah distinct bernilai benar? Kunci: ya. Besaran kedua yang diperiksa pada bab ini ialah distinct, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Implikasi ini bukan klaim ekuivalensi umum antara RSA inversion dan factoring. Jangan menyimpulkan Jangan mengganti hubungan satu arah ini dengan klaim bahwa semua cara membalik RSA sama dengan factoring.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-09E; Pemakai: B35-10B; bekal khas: Faktor menjadi totien.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Totien menjadi invers</h3></summary>
<p><strong>Catatan:</strong> B35-10B — Totien menjadi invers: contoh exact terikat pada B35-10B-EX; fokusnya Jika faktor p,q diketahui, nilai φ(pq) dapat dihitung dan invers e memberi d pada model textbook. Batas kasus: Implikasi ini bukan klaim ekuivalensi umum antara RSA inversion dan factoring. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Totien menjadi invers.</p>
<h4>Poin bahasan</h4>
  <p>• Totien menjadi invers; • besaran yang diperiksa pada data bab: distinct.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini totien menjadi invers diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: distinct, dalam rangka Totien menjadi invers.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran distinct pada data bab adalah ya. Hitung sebagai latihan dan cocokkan dengan kunci ya; subbab ini membacanya dari sudut Totien menjadi invers. Data bab yang dirujuk: Contoh: For factors 11,17, n=187, φ(n)=160, e=7, and the inverse exponent is d=23. Pemeriksaan eksak: Trial division for. Tidak ditanyakan di tempat lain dalam pasangan ini: ed_mod_phi pada data bab, yang nilainya 1 (kunci 1).</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Totien menjadi invers: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-10A; Pemakai: B35-10C; bekal: Totien menjadi invers. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Extended Euclid setelah faktorisasi n</h3></summary>
<p><strong>Catatan:</strong> B35-10C — Extended Euclid setelah faktorisasi n: contoh exact terikat pada B35-10C-EX; fokusnya Jika faktor p,q diketahui, nilai φ(pq) dapat dihitung dan invers e memberi d pada model textbook. Batas kasus: Implikasi ini bukan klaim ekuivalensi umum antara RSA inversion dan factoring. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Extended Euclid setelah faktorisasi n.</p>
<h4>Poin bahasan</h4>
  <p>• Extended Euclid setelah faktorisasi n; • besaran terhitung yang diamati: both_prime.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Extended Euclid setelah faktorisasi n adalah subbab yang memeriksa extended Euclid setelah faktorisasi n dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Extended Euclid setelah faktorisasi n dan mengamati both_prime.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan both_prime pada data contoh bab. Kunci: ya. Penekanannya terletak pada Extended Euclid setelah faktorisasi n, bukan pada penggantian data. Data bab yang dirujuk: Contoh: For factors 11,17, n=187, φ(n)=160, e=7, and the inverse exponent is d=23. Pemeriksaan eksak: Trial division for.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Extended Euclid setelah faktorisasi n dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-10B; Pemakai: B35-10D; bekal: Extended Euclid setelah faktorisasi n. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Arah implikasi factoring</h3></summary>
<p><strong>Catatan:</strong> B35-10D — Arah implikasi factoring: contoh exact terikat pada B35-10D-EX; fokusnya Jika faktor p,q diketahui, nilai φ(pq) dapat dihitung dan invers e memberi d pada model textbook. Batas kasus: Implikasi ini bukan klaim ekuivalensi umum antara RSA inversion dan factoring. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Arah implikasi factoring.</p>
<h4>Poin bahasan</h4>
  <p>• Arah implikasi factoring; • besaran yang diperiksa pada data bab: n_from_factors.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah arah implikasi factoring; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Arah implikasi factoring; besaran keluaran yang diamati ialah n_from_factors.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: n_from_factors. Pada contoh bab nilainya 187 — hitunglah sebagai latihan, kunci 187. Data bab yang dirujuk: Contoh: For factors 11,17, n=187, φ(n)=160, e=7, and the inverse exponent is d=23. Pemeriksaan eksak: Trial division for.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Arah implikasi factoring.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-10C; Pemakai: B35-10E; bekal: Arah implikasi factoring. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Batas klaim ekuivalensi</h3></summary>
<p><strong>Catatan:</strong> B35-10E — Batas klaim ekuivalensi: contoh exact terikat pada B35-10E-EX; fokusnya Jika faktor p,q diketahui, nilai φ(pq) dapat dihitung dan invers e memberi d pada model textbook. Batas kasus: Implikasi ini bukan klaim ekuivalensi umum antara RSA inversion dan factoring. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas klaim ekuivalensi.</p>
<h4>Poin bahasan</h4>
  <p>• Batas klaim ekuivalensi; • besaran yang diperiksa pada data bab: phi_from_factors.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini batas klaim ekuivalensi diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: phi_from_factors, dalam rangka Batas klaim ekuivalensi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan phi_from_factors senilai 160; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Batas klaim ekuivalensi. Data bab yang dirujuk: Contoh: For factors 11,17, n=187, φ(n)=160, e=7, and the inverse exponent is d=23. Pemeriksaan eksak: Trial division for. Terakhir, hitung pula distinct dari data bab; hasilnya ya dan berfungsi sebagai kunci pembeda subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas klaim ekuivalensi dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-10D; Pemakai: B35-11A; bekal: Batas klaim ekuivalensi. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Raw RSA bersifat deterministik</h2></summary>
<p><strong>Catatan:</strong> Pemetaan raw E(m)=m^e mod n memberi ciphertext yang sama untuk input residu yang sama karena tidak menambahkan randomness atau encoding. Batas bab: Kesimpulan berlaku pada textbook raw mapping, bukan OAEP. Rujukan: R07-S03, R07-S04.</p>
<details>
<summary><h3>A. Fungsi ciphertext raw</h3></summary>
<p><strong>Catatan:</strong> B35-11A — Fungsi ciphertext raw: contoh exact terikat pada B35-11A-EX; fokusnya Pemetaan raw E(m)=m^e mod n memberi ciphertext yang sama untuk input residu yang sama karena tidak menambahkan randomness atau encoding. Batas kasus: Kesimpulan berlaku pada textbook raw mapping, bukan OAEP. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Fungsi ciphertext raw.</p>
<h4>Poin bahasan</h4>
  <p>• Fungsi ciphertext raw; • besaran yang diperiksa pada data bab: message.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fungsi ciphertext raw adalah subbab yang memeriksa fungsi ciphertext raw dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Fungsi ciphertext raw; besaran keluaran yang diamati ialah message.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For the same raw input m=27, two evaluations give c=124 and c=124; this deterministic textbook map is not OAEP. Pemeriksaan eksak: Evaluate the same modular map twice with the same explicit inputs. [Bukti lokal terikat teks: B35-11A-EX]. Latihan: pada data contoh di atas, tentukan nilai message. Kunci: 27. Besaran kedua yang diperiksa pada bab ini ialah ciphertext_first, bernilai 124 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 124.</p>
<h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku pada textbook raw mapping, bukan OAEP. Jangan menyimpulkan Determinisme raw RSA tidak sama dengan probabilistic encryption padding.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-10E; Pemakai: B35-11B; bekal khas: Fungsi ciphertext raw.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Input sama dan keluaran sama</h3></summary>
<p><strong>Catatan:</strong> B35-11B — Input sama dan keluaran sama: contoh exact terikat pada B35-11B-EX; fokusnya Pemetaan raw E(m)=m^e mod n memberi ciphertext yang sama untuk input residu yang sama karena tidak menambahkan randomness atau encoding. Batas kasus: Kesimpulan berlaku pada textbook raw mapping, bukan OAEP. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Input sama dan keluaran sama.</p>
<h4>Poin bahasan</h4>
  <p>• Input sama dan keluaran sama; • besaran yang diperiksa pada data bab: ciphertext_first.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji input sama dan keluaran sama memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Input sama dan keluaran sama, relasi bab menghasilkan besaran ciphertext_first yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, ciphertext_first bernilai 124. Sebagai latihan, hitunglah ciphertext_first dari data itu; kunci 124. Fokusnya ialah Input sama dan keluaran sama. Data bab yang dirujuk: Contoh: For the same raw input m=27, two evaluations give c=124 and c=124; this deterministic textbook map is.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Input sama dan keluaran sama: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-11A; Pemakai: B35-11C; bekal: Input sama dan keluaran sama. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Tidak ada randomness pada raw map</h3></summary>
<p><strong>Catatan:</strong> B35-11C — Tidak ada randomness pada raw map: contoh exact terikat pada B35-11C-EX; fokusnya Pemetaan raw E(m)=m^e mod n memberi ciphertext yang sama untuk input residu yang sama karena tidak menambahkan randomness atau encoding. Batas kasus: Kesimpulan berlaku pada textbook raw mapping, bukan OAEP. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Tidak ada randomness pada raw map.</p>
<h4>Poin bahasan</h4>
  <p>• Tidak ada randomness pada raw map; • besaran yang diperiksa pada data bab: ciphertext_same_input_again.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji tidak ada randomness pada raw map memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: ciphertext_same_input_again, dalam rangka Tidak ada randomness pada raw map.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran ciphertext_same_input_again pada data bab adalah 124. Hitung sebagai latihan dan cocokkan dengan kunci 124; subbab ini membacanya dari sudut Tidak ada randomness pada raw map. Data bab yang dirujuk: Contoh: For the same raw input m=27, two evaluations give c=124 and c=124; this deterministic textbook map is.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Tidak ada randomness pada raw map; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-11B; Pemakai: B35-11D; bekal: Tidak ada randomness pada raw map. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Batas perbandingan dengan OAEP</h3></summary>
<p><strong>Catatan:</strong> B35-11D — Batas perbandingan dengan OAEP: contoh exact terikat pada B35-11D-EX; fokusnya Pemetaan raw E(m)=m^e mod n memberi ciphertext yang sama untuk input residu yang sama karena tidak menambahkan randomness atau encoding. Batas kasus: Kesimpulan berlaku pada textbook raw mapping, bukan OAEP. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Batas perbandingan dengan OAEP.</p>
<h4>Poin bahasan</h4>
  <p>• Batas perbandingan dengan OAEP; • besaran yang diperiksa pada data bab: raw_map_deterministic.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas perbandingan dengan OAEP memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Batas perbandingan dengan OAEP; besaran keluaran yang diamati ialah raw_map_deterministic.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan raw_map_deterministic pada data contoh bab. Kunci: ya. Penekanannya terletak pada Batas perbandingan dengan OAEP, bukan pada penggantian data. Data bab yang dirujuk: Contoh: For the same raw input m=27, two evaluations give c=124 and c=124; this deterministic textbook map is.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Batas perbandingan dengan OAEP; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-11C; Pemakai: B35-11E; bekal: Batas perbandingan dengan OAEP. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Contoh textbook bukan skema produksi</h3></summary>
<p><strong>Catatan:</strong> B35-11E — Contoh textbook bukan skema produksi: contoh exact terikat pada B35-11E-EX; fokusnya Pemetaan raw E(m)=m^e mod n memberi ciphertext yang sama untuk input residu yang sama karena tidak menambahkan randomness atau encoding. Batas kasus: Kesimpulan berlaku pada textbook raw mapping, bukan OAEP. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Contoh textbook bukan skema produksi.</p>
<h4>Poin bahasan</h4>
  <p>• Contoh textbook bukan skema produksi; • keluaran data bab yang ditanyakan: randomness_input_present.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah contoh textbook bukan skema produksi; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Contoh textbook bukan skema produksi; besaran keluaran yang diamati ialah randomness_input_present.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: randomness_input_present. Pada contoh bab nilainya tidak — hitunglah sebagai latihan, kunci tidak. Data bab yang dirujuk: Contoh: For the same raw input m=27, two evaluations give c=124 and c=124; this deterministic textbook map is.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Contoh textbook bukan skema produksi.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-11D; Pemakai: B35-12A; bekal: Contoh textbook bukan skema produksi. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Multiplikativitas raw RSA</h2></summary>
<p><strong>Catatan:</strong> Raw RSA mempertahankan perkalian: E(m_1)E(m_2)≡E(m_1m_2) mod n. Batas bab: Sifat aljabar ini menunjukkan struktur raw map; dampak keamanan skema perlu model yang tepat. Rujukan: R07-S03.</p>
<details>
<summary><h3>A. Homomorfisme perkalian raw</h3></summary>
<p><strong>Catatan:</strong> B35-12A — Homomorfisme perkalian raw: contoh exact terikat pada B35-12A-EX; fokusnya Raw RSA mempertahankan perkalian: E(m_1)E(m_2)≡E(m_1m_2) mod n. Batas kasus: Sifat aljabar ini menunjukkan struktur raw map; dampak keamanan skema perlu model yang tepat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Homomorfisme perkalian raw.</p>
<h4>Poin bahasan</h4>
  <p>• Homomorfisme perkalian raw; • besaran yang diperiksa pada data bab: Enc_a_Enc_b_mod_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Homomorfisme perkalian raw adalah subbab yang memeriksa homomorfisme perkalian raw dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Homomorfisme perkalian raw; besaran keluaran yang diamati ialah Enc_a_Enc_b_mod_n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: n=187, e=7, a=8, b=32: Enc(a)Enc(b) mod n=86; Enc(ab mod n)=86. Pemeriksaan eksak: Two modular exponentiations and one product reduction modulo n. [Bukti lokal terikat teks: B35-12A-EX]. Latihan: pada data contoh di atas, tentukan nilai Enc_a_Enc_b_mod_n. Kunci: 86. Besaran kedua yang diperiksa pada bab ini ialah Enc_product_mod_n, bernilai 86 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 86.</p>
<h4>Batas Cakupan</h4>
  <p>Sifat aljabar ini menunjukkan struktur raw map; dampak keamanan skema perlu model yang tepat. Jangan menyimpulkan Kesesuaian produk tidak otomatis membuktikan serangan terhadap setiap skema ber-padding.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-11E; Pemakai: B35-12B; bekal khas: Homomorfisme perkalian raw.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Produk ciphertext</h3></summary>
<p><strong>Catatan:</strong> B35-12B — Produk ciphertext: contoh exact terikat pada B35-12B-EX; fokusnya Raw RSA mempertahankan perkalian: E(m_1)E(m_2)≡E(m_1m_2) mod n. Batas kasus: Sifat aljabar ini menunjukkan struktur raw map; dampak keamanan skema perlu model yang tepat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Produk ciphertext.</p>
<h4>Poin bahasan</h4>
  <p>• Produk ciphertext; • keluaran data bab yang ditanyakan: Enc_product_mod_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah produk ciphertext; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Produk ciphertext, relasi bab menghasilkan besaran Enc_product_mod_n yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui Enc_product_mod_n, yang bernilai 86; latihan meminta pembaca memverifikasi angka itu dari data, kunci 86. Data bab yang dirujuk: Contoh: n=187, e=7, a=8, b=32: Enc(a)Enc(b) mod n=86; Enc(ab mod n)=86. Pemeriksaan eksak: Two modular exponentiations and one.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Produk ciphertext.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-12A; Pemakai: B35-12C; bekal: Produk ciphertext. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Produk plaintext</h3></summary>
<p><strong>Catatan:</strong> B35-12C — Produk plaintext: contoh exact terikat pada B35-12C-EX; fokusnya Raw RSA mempertahankan perkalian: E(m_1)E(m_2)≡E(m_1m_2) mod n. Batas kasus: Sifat aljabar ini menunjukkan struktur raw map; dampak keamanan skema perlu model yang tepat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Produk plaintext.</p>
<h4>Poin bahasan</h4>
  <p>• Produk plaintext; • pada data bab, yang diperiksa ialah Enc_a_Enc_b_mod_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Produk plaintext adalah subbab yang memeriksa produk plaintext dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Produk plaintext, relasi bab menghasilkan besaran Enc_a_Enc_b_mod_n yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, Enc_a_Enc_b_mod_n bernilai 86. Sebagai latihan, hitunglah Enc_a_Enc_b_mod_n dari data itu; kunci 86. Fokusnya ialah Produk plaintext. Data bab yang dirujuk: Contoh: n=187, e=7, a=8, b=32: Enc(a)Enc(b) mod n=86; Enc(ab mod n)=86. Pemeriksaan eksak: Two modular exponentiations and one.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Produk plaintext; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-12B; Pemakai: B35-12D; bekal: Produk plaintext. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan modulo n</h3></summary>
<p><strong>Catatan:</strong> B35-12D — Pemeriksaan modulo n: contoh exact terikat pada B35-12D-EX; fokusnya Raw RSA mempertahankan perkalian: E(m_1)E(m_2)≡E(m_1m_2) mod n. Batas kasus: Sifat aljabar ini menunjukkan struktur raw map; dampak keamanan skema perlu model yang tepat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Pemeriksaan modulo n.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan modulo n; • besaran yang diperiksa pada data bab: Enc_product_mod_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: pemeriksaan modulo n, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Pemeriksaan modulo n; besaran keluaran yang diamati ialah Enc_product_mod_n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran Enc_product_mod_n pada data bab adalah 86. Hitung sebagai latihan dan cocokkan dengan kunci 86; subbab ini membacanya dari sudut Pemeriksaan modulo n. Data bab yang dirujuk: Contoh: n=187, e=7, a=8, b=32: Enc(a)Enc(b) mod n=86; Enc(ab mod n)=86. Pemeriksaan eksak: Two modular exponentiations and one.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pemeriksaan modulo n: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-12C; Pemakai: B35-12E; bekal: Pemeriksaan modulo n. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Perbandingan dengan encoding</h3></summary>
<p><strong>Catatan:</strong> B35-12E — Perbandingan dengan encoding: contoh exact terikat pada B35-12E-EX; fokusnya Raw RSA mempertahankan perkalian: E(m_1)E(m_2)≡E(m_1m_2) mod n. Batas kasus: Sifat aljabar ini menunjukkan struktur raw map; dampak keamanan skema perlu model yang tepat. Rujukan: R07-S03.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Perbandingan dengan encoding.</p>
<h4>Poin bahasan</h4>
  <p>• Perbandingan dengan encoding; • besaran terhitung yang diamati: Enc_a_Enc_b_mod_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji perbandingan dengan encoding memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: Enc_a_Enc_b_mod_n, dalam rangka Perbandingan dengan encoding.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan Enc_a_Enc_b_mod_n pada data contoh bab. Kunci: 86. Penekanannya terletak pada Perbandingan dengan encoding, bukan pada penggantian data. Data bab yang dirujuk: Contoh: n=187, e=7, a=8, b=32: Enc(a)Enc(b) mod n=86; Enc(ab mod n)=86. Pemeriksaan eksak: Two modular exponentiations and one.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Perbandingan dengan encoding; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-12D; Pemakai: B35-13A; bekal: Perbandingan dengan encoding. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Representasi pesan dan domain plaintext</h2></summary>
<p><strong>Catatan:</strong> Sebelum pemangkatan RSA, pesan harus dipetakan ke residu yang memenuhi domain modulus; pemetaan karakter contoh buku ajar bukan format aman. Batas bab: Blueprint tidak menetapkan format pesan, padding, protokol, atau parameter produksi. Rujukan: R07-S03, R07-S04.</p>
<details>
<summary><h3>A. Pesan sebagai residu</h3></summary>
<p><strong>Catatan:</strong> B35-13A — Pesan sebagai residu: contoh exact terikat pada B35-13A-EX; fokusnya Sebelum pemangkatan RSA, pesan harus dipetakan ke residu yang memenuhi domain modulus; pemetaan karakter contoh buku ajar bukan format aman. Batas kasus: Blueprint tidak menetapkan format pesan, padding, protokol, atau parameter produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Pesan sebagai residu.</p>
<h4>Poin bahasan</h4>
  <p>• Pesan sebagai residu; • besaran yang diperiksa pada data bab: integer_message.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pesan sebagai residu adalah subbab yang memeriksa pesan sebagai residu dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Pesan sebagai residu; besaran keluaran yang diamati ialah integer_message.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: The integer 188 and 1 have the same residue mod 187; decrypting the raw residue returns 1, not the original integer 188. Pemeriksaan eksak: Exact reduction modulo n and raw RSA round trip on the representative. [Bukti lokal terikat teks: B35-13A-EX]. Latihan: pada data contoh di atas, tentukan nilai integer_message. Kunci: 188. Besaran kedua yang diperiksa pada bab ini ialah residue_representative, bernilai 1 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 1.</p>
<h4>Batas Cakupan</h4>
  <p>Blueprint tidak menetapkan format pesan, padding, protokol, atau parameter produksi. Jangan menyimpulkan Menganggap pemetaan alfabet toy sebagai encoding kriptografi modern.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-12E; Pemakai: B35-13B; bekal khas: Pesan sebagai residu.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Batas rentang m</h3></summary>
<p><strong>Catatan:</strong> B35-13B — Batas rentang m: contoh exact terikat pada B35-13B-EX; fokusnya Sebelum pemangkatan RSA, pesan harus dipetakan ke residu yang memenuhi domain modulus; pemetaan karakter contoh buku ajar bukan format aman. Batas kasus: Blueprint tidak menetapkan format pesan, padding, protokol, atau parameter produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Batas rentang m.</p>
<h4>Poin bahasan</h4>
  <p>• Batas rentang m; • besaran yang diperiksa pada data bab: residue_representative.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas rentang m adalah subbab yang memeriksa batas rentang m dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: residue_representative, dalam rangka Batas rentang m.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui residue_representative=1. Latihan: peroleh kembali residue_representative dari data. Kunci: 1. Yang dibedakan di sini adalah Batas rentang m. Data bab yang dirujuk: Contoh: The integer 188 and 1 have the same residue mod 187; decrypting the raw residue returns 1,.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Batas rentang m: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-13A; Pemakai: B35-13C; bekal: Batas rentang m. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Injectivity representasi</h3></summary>
<p><strong>Catatan:</strong> B35-13C — Injectivity representasi: contoh exact terikat pada B35-13C-EX; fokusnya Sebelum pemangkatan RSA, pesan harus dipetakan ke residu yang memenuhi domain modulus; pemetaan karakter contoh buku ajar bukan format aman. Batas kasus: Blueprint tidak menetapkan format pesan, padding, protokol, atau parameter produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Injectivity representasi.</p>
<h4>Poin bahasan</h4>
  <p>• Injectivity representasi; • keluaran data bab yang ditanyakan: recovered_residue.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah injectivity representasi; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Injectivity representasi, relasi bab diamati keluarannya melalui recovered_residue.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui recovered_residue, yang bernilai 1; latihan meminta pembaca memverifikasi angka itu dari data, kunci 1. Data bab yang dirujuk: Contoh: The integer 188 and 1 have the same residue mod 187; decrypting the raw residue returns 1,.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Injectivity representasi; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-13B; Pemakai: B35-13D; bekal: Injectivity representasi. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Encoding terpisah dari exponentiation</h3></summary>
<p><strong>Catatan:</strong> B35-13D — Encoding terpisah dari exponentiation: contoh exact terikat pada B35-13D-EX; fokusnya Sebelum pemangkatan RSA, pesan harus dipetakan ke residu yang memenuhi domain modulus; pemetaan karakter contoh buku ajar bukan format aman. Batas kasus: Blueprint tidak menetapkan format pesan, padding, protokol, atau parameter produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Encoding terpisah dari exponentiation.</p>
<h4>Poin bahasan</h4>
  <p>• Encoding terpisah dari exponentiation; • pada data bab, yang diperiksa ialah original_integer_recovered.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: encoding terpisah dari exponentiation, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Encoding terpisah dari exponentiation, relasi bab diamati keluarannya melalui original_integer_recovered.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, original_integer_recovered bernilai tidak. Sebagai latihan, hitunglah original_integer_recovered dari data itu; kunci tidak. Fokusnya ialah Encoding terpisah dari exponentiation. Data bab yang dirujuk: Contoh: The integer 188 and 1 have the same residue mod 187; decrypting the raw residue returns 1,.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Encoding terpisah dari exponentiation dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-13C; Pemakai: B35-13E; bekal: Encoding terpisah dari exponentiation. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Klaim yang tidak dibuat</h3></summary>
<p><strong>Catatan:</strong> B35-13E — Klaim yang tidak dibuat: contoh exact terikat pada B35-13E-EX; fokusnya Sebelum pemangkatan RSA, pesan harus dipetakan ke residu yang memenuhi domain modulus; pemetaan karakter contoh buku ajar bukan format aman. Batas kasus: Blueprint tidak menetapkan format pesan, padding, protokol, atau parameter produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Klaim yang tidak dibuat.</p>
<h4>Poin bahasan</h4>
  <p>• Klaim yang tidak dibuat; • keluaran data bab yang ditanyakan: residue_recovered.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: klaim yang tidak dibuat, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Klaim yang tidak dibuat; besaran keluaran yang diamati ialah residue_recovered.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran residue_recovered pada data bab adalah ya. Hitung sebagai latihan dan cocokkan dengan kunci ya; subbab ini membacanya dari sudut Klaim yang tidak dibuat. Data bab yang dirujuk: Contoh: The integer 188 and 1 have the same residue mod 187; decrypting the raw residue returns 1,.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Klaim yang tidak dibuat; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-13D; Pemakai: B35-14A; bekal: Klaim yang tidak dibuat. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: OAEP sebagai skema encryption</h2></summary>
<p><strong>Catatan:</strong> Dokumentasi pyca menempatkan OAEP sebagai padding probabilistik untuk RSA encryption; konfigurasi hash/encoding adalah bagian skema. Batas bab: Dokumentasi role bukan bukti IND-CCA atau pembacaan standar lengkap; parameter produksi tidak ditetapkan. Rujukan: R07-S04.</p>
<details>
<summary><h3>A. Encrypt dengan public key</h3></summary>
<p><strong>Catatan:</strong> B35-14A — Encrypt dengan public key: contoh exact terikat pada B35-14A-EX; fokusnya Dokumentasi pyca menempatkan OAEP sebagai padding probabilistik untuk RSA encryption; konfigurasi hash/encoding adalah bagian skema. Batas kasus: Dokumentasi role bukan bukti IND-CCA atau pembacaan standar lengkap; parameter produksi tidak ditetapkan. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Encrypt dengan public key.</p>
<h4>Poin bahasan</h4>
  <p>• Encrypt dengan public key; • besaran yang diperiksa pada data bab: rsa_primitive_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Encrypt dengan public key adalah subbab yang memeriksa encrypt dengan public key dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Encrypt dengan public key; besaran keluaran yang diamati ialah rsa_primitive_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Role trace: choose the OAEP encryption scheme and public key, encode with the scheme randomness, then decrypt with the private key; no primitive or vector is executed. Pemeriksaan eksak: Source-scoped API-role summary ; proof and standard details remain [PERLU VERIFIKASI]. [Bukti lokal terikat teks: B35-14A-EX]. Latihan: pada data contoh di atas, apakah rsa_primitive_executed bernilai benar? Kunci: tidak. Besaran kedua yang diperiksa pada bab ini ialah security_proof_claimed, bernilai tidak pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci tidak.</p>
<h4>Batas Cakupan</h4>
  <p>Dokumentasi role bukan bukti IND-CCA atau pembacaan standar lengkap; parameter produksi tidak ditetapkan. Jangan menyimpulkan Raw RSA deterministik dan OAEP tidak boleh ditulis sebagai operasi yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-13E; Pemakai: B35-14B; bekal khas: Encrypt dengan public key.. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
<details>
<summary><h3>B. Decrypt dengan private key</h3></summary>
<p><strong>Catatan:</strong> B35-14B — Decrypt dengan private key: contoh exact terikat pada B35-14B-EX; fokusnya Dokumentasi pyca menempatkan OAEP sebagai padding probabilistik untuk RSA encryption; konfigurasi hash/encoding adalah bagian skema. Batas kasus: Dokumentasi role bukan bukti IND-CCA atau pembacaan standar lengkap; parameter produksi tidak ditetapkan. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Decrypt dengan private key.</p>
<h4>Poin bahasan</h4>
  <p>• Decrypt dengan private key; • pada data bab, yang diperiksa ialah security_proof_claimed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini decrypt dengan private key diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: security_proof_claimed, dalam rangka Decrypt dengan private key.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: security_proof_claimed=tidak, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan security_proof_claimed sendiri, dengan perhatian khusus pada Decrypt dengan private key. Data bab yang dirujuk: Contoh: Role trace: choose the OAEP encryption scheme and public key, encode with the scheme randomness, then decrypt.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Decrypt dengan private key.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-14A; Pemakai: B35-14C; bekal: Decrypt dengan private key. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
<details>
<summary><h3>C. Randomized encoding role</h3></summary>
<p><strong>Catatan:</strong> B35-14C — Randomized encoding role: contoh exact terikat pada B35-14C-EX; fokusnya Dokumentasi pyca menempatkan OAEP sebagai padding probabilistik untuk RSA encryption; konfigurasi hash/encoding adalah bagian skema. Batas kasus: Dokumentasi role bukan bukti IND-CCA atau pembacaan standar lengkap; parameter produksi tidak ditetapkan. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Randomized encoding role.</p>
<h4>Poin bahasan</h4>
  <p>• Randomized encoding role; • keluaran data bab yang ditanyakan: rsa_primitive_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: randomized encoding role, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Randomized encoding role; besaran keluaran yang diamati ialah rsa_primitive_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui rsa_primitive_executed=tidak. Latihan: peroleh kembali rsa_primitive_executed dari data. Kunci: tidak. Yang dibedakan di sini adalah Randomized encoding role. Data bab yang dirujuk: Contoh: Role trace: choose the OAEP encryption scheme and public key, encode with the scheme randomness, then decrypt.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Randomized encoding role; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-14B; Pemakai: B35-14D; bekal: Randomized encoding role. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
<details>
<summary><h3>D. Hash sebagai bagian skema</h3></summary>
<p><strong>Catatan:</strong> B35-14D — Hash sebagai bagian skema: contoh exact terikat pada B35-14D-EX; fokusnya Dokumentasi pyca menempatkan OAEP sebagai padding probabilistik untuk RSA encryption; konfigurasi hash/encoding adalah bagian skema. Batas kasus: Dokumentasi role bukan bukti IND-CCA atau pembacaan standar lengkap; parameter produksi tidak ditetapkan. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Hash sebagai bagian skema.</p>
<h4>Poin bahasan</h4>
  <p>• Hash sebagai bagian skema; • besaran terhitung yang diamati: security_proof_claimed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Hash sebagai bagian skema adalah subbab yang memeriksa hash sebagai bagian skema dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: security_proof_claimed, dalam rangka Hash sebagai bagian skema.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui security_proof_claimed, yang bernilai tidak; latihan meminta pembaca memverifikasi angka itu dari data, kunci tidak. Data bab yang dirujuk: Contoh: Role trace: choose the OAEP encryption scheme and public key, encode with the scheme randomness, then decrypt.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Hash sebagai bagian skema; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-14C; Pemakai: B35-14E; bekal: Hash sebagai bagian skema. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
<details>
<summary><h3>E. Batas source dokumentasi</h3></summary>
<p><strong>Catatan:</strong> B35-14E — Batas source dokumentasi: contoh exact terikat pada B35-14E-EX; fokusnya Dokumentasi pyca menempatkan OAEP sebagai padding probabilistik untuk RSA encryption; konfigurasi hash/encoding adalah bagian skema. Batas kasus: Dokumentasi role bukan bukti IND-CCA atau pembacaan standar lengkap; parameter produksi tidak ditetapkan. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas source dokumentasi.</p>
<h4>Poin bahasan</h4>
  <p>• Batas source dokumentasi; • pada data bab, yang diperiksa ialah rsa_primitive_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas source dokumentasi adalah subbab yang memeriksa batas source dokumentasi dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas source dokumentasi dan mengamati rsa_primitive_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, rsa_primitive_executed bernilai tidak. Sebagai latihan, hitunglah rsa_primitive_executed dari data itu; kunci tidak. Fokusnya ialah Batas source dokumentasi. Data bab yang dirujuk: Contoh: Role trace: choose the OAEP encryption scheme and public key, encode with the scheme randomness, then decrypt.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Batas source dokumentasi; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-14D; Pemakai: B35-15A; bekal: Batas source dokumentasi. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Tanda tangan berbeda dari encryption</h2></summary>
<p><strong>Catatan:</strong> RSA signing dan verification mempunyai tipe tujuan berbeda dari public-key encryption; tanda tangan bukan sekadar menamai ulang enkripsi. Batas bab: Blueprint membahas pembedaan peran; tidak mengklaim bukti keamanan skema dari dokumentasi API. Rujukan: R07-S04.</p>
<details>
<summary><h3>A. Secret key pada signing</h3></summary>
<p><strong>Catatan:</strong> B35-15A — Secret key pada signing: contoh exact terikat pada B35-15A-EX; fokusnya RSA signing dan verification mempunyai tipe tujuan berbeda dari public-key encryption; tanda tangan bukan sekadar menamai ulang enkripsi. Batas kasus: Blueprint membahas pembedaan peran; tidak mengklaim bukti keamanan skema dari dokumentasi API. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Secret key pada signing.</p>
<h4>Poin bahasan</h4>
  <p>• Secret key pada signing; • besaran yang diperiksa pada data bab: signature_primitive_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Secret key pada signing adalah subbab yang memeriksa secret key pada signing dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Secret key pada signing; besaran keluaran yang diamati ialah signature_primitive_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Role trace: the private key signs a message; the public key verifies the message/signature pair. This does not encrypt the message. Pemeriksaan eksak: Source-scoped API-role distinction ; no signature primitive is executed. [Bukti lokal terikat teks: B35-15A-EX]. Latihan: pada data contoh di atas, apakah signature_primitive_executed bernilai benar? Kunci: tidak.</p>
<h4>Batas Cakupan</h4>
  <p>Blueprint membahas pembedaan peran; tidak mengklaim bukti keamanan skema dari dokumentasi API. Jangan menyimpulkan Menyebut operasi private-exponent mentah sebagai signature modern yang lengkap.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-14E; Pemakai: B35-15B; bekal khas: Secret key pada signing.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Public key pada verification</h3></summary>
<p><strong>Catatan:</strong> B35-15B — Public key pada verification: contoh exact terikat pada B35-15B-EX; fokusnya RSA signing dan verification mempunyai tipe tujuan berbeda dari public-key encryption; tanda tangan bukan sekadar menamai ulang enkripsi. Batas kasus: Blueprint membahas pembedaan peran; tidak mengklaim bukti keamanan skema dari dokumentasi API. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Public key pada verification.</p>
<h4>Poin bahasan</h4>
  <p>• Public key pada verification; • pada data bab, yang diperiksa ialah signature_primitive_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini public key pada verification diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Public key pada verification, relasi bab menghasilkan besaran signature_primitive_executed yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, signature_primitive_executed terhitung tidak. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Public key pada verification. Data bab yang dirujuk: Contoh: Role trace: the private key signs a message; the public key verifies the message/signature pair. This does.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Public key pada verification dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-15A; Pemakai: B35-15C; bekal: Public key pada verification. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Pesan dan signature sebagai pasangan</h3></summary>
<p><strong>Catatan:</strong> B35-15C — Pesan dan signature sebagai pasangan: contoh exact terikat pada B35-15C-EX; fokusnya RSA signing dan verification mempunyai tipe tujuan berbeda dari public-key encryption; tanda tangan bukan sekadar menamai ulang enkripsi. Batas kasus: Blueprint membahas pembedaan peran; tidak mengklaim bukti keamanan skema dari dokumentasi API. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pesan dan signature sebagai pasangan.</p>
<h4>Poin bahasan</h4>
  <p>• Pesan dan signature sebagai pasangan; • besaran terhitung yang diamati: signature_primitive_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji pesan dan signature sebagai pasangan memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Pesan dan signature sebagai pasangan, relasi bab menghasilkan besaran signature_primitive_executed yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: signature_primitive_executed=tidak, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan signature_primitive_executed sendiri, dengan perhatian khusus pada Pesan dan signature sebagai pasangan. Data bab yang dirujuk: Contoh: Role trace: the private key signs a message; the public key verifies the message/signature pair. This does.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pesan dan signature sebagai pasangan: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-15B; Pemakai: B35-15D; bekal: Pesan dan signature sebagai pasangan. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Perbedaan tujuan encryption</h3></summary>
<p><strong>Catatan:</strong> B35-15D — Perbedaan tujuan encryption: contoh exact terikat pada B35-15D-EX; fokusnya RSA signing dan verification mempunyai tipe tujuan berbeda dari public-key encryption; tanda tangan bukan sekadar menamai ulang enkripsi. Batas kasus: Blueprint membahas pembedaan peran; tidak mengklaim bukti keamanan skema dari dokumentasi API. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Perbedaan tujuan encryption.</p>
<h4>Poin bahasan</h4>
  <p>• Perbedaan tujuan encryption; • pada data bab, yang diperiksa ialah signature_primitive_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah perbedaan tujuan encryption; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Perbedaan tujuan encryption; besaran keluaran yang diamati ialah signature_primitive_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui signature_primitive_executed=tidak. Latihan: peroleh kembali signature_primitive_executed dari data. Kunci: tidak. Yang dibedakan di sini adalah Perbedaan tujuan encryption. Data bab yang dirujuk: Contoh: Role trace: the private key signs a message; the public key verifies the message/signature pair. This does.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Perbedaan tujuan encryption; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-15C; Pemakai: B35-15E; bekal: Perbedaan tujuan encryption. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Batas model textbook</h3></summary>
<p><strong>Catatan:</strong> B35-15E — Batas model textbook: contoh exact terikat pada B35-15E-EX; fokusnya RSA signing dan verification mempunyai tipe tujuan berbeda dari public-key encryption; tanda tangan bukan sekadar menamai ulang enkripsi. Batas kasus: Blueprint membahas pembedaan peran; tidak mengklaim bukti keamanan skema dari dokumentasi API. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas model textbook.</p>
<h4>Poin bahasan</h4>
  <p>• Batas model textbook; • besaran terhitung yang diamati: signature_primitive_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas model textbook adalah subbab yang memeriksa batas model textbook dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Batas model textbook, relasi bab menghasilkan besaran signature_primitive_executed yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui signature_primitive_executed, yang bernilai tidak; latihan meminta pembaca memverifikasi angka itu dari data, kunci tidak. Data bab yang dirujuk: Contoh: Role trace: the private key signs a message; the public key verifies the message/signature pair. This does.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas model textbook dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-15D; Pemakai: B35-16A; bekal: Batas model textbook. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: PSS sebagai skema signature</h2></summary>
<p><strong>Catatan:</strong> Dokumentasi pyca menempatkan PSS sebagai padding untuk RSA signatures dan membedakannya dari OAEP encryption. Batas bab: Tidak mengklaim formal proof, standar lengkap, atau rekomendasi parameter terkini. Rujukan: R07-S04.</p>
<details>
<summary><h3>A. Role PSS untuk signing</h3></summary>
<p><strong>Catatan:</strong> B35-16A — Role PSS untuk signing: contoh exact terikat pada B35-16A-EX; fokusnya Dokumentasi pyca menempatkan PSS sebagai padding untuk RSA signatures dan membedakannya dari OAEP encryption. Batas kasus: Tidak mengklaim formal proof, standar lengkap, atau rekomendasi parameter terkini. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Role PSS untuk signing.</p>
<h4>Poin bahasan</h4>
  <p>• Role PSS untuk signing; • besaran yang diperiksa pada data bab: purpose.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Role PSS untuk signing adalah subbab yang memeriksa role PSS untuk signing dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Role PSS untuk signing; besaran keluaran yang diamati ialah purpose.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: PSS role trace: private-key signing followed by public-key verification; PSS is kept separate from OAEP and is not executed. Pemeriksaan eksak: Source-scoped API-role summary ; no proof or standard conformance is claimed. [Bukti lokal terikat teks: B35-16A-EX]. Latihan: pada data contoh di atas, apakah oaep_encryption_executed bernilai benar? Kunci: tidak. Besaran kedua yang diperiksa pada bab ini ialah oaep_encryption_executed, bernilai tidak pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci tidak.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak mengklaim formal proof, standar lengkap, atau rekomendasi parameter terkini. Jangan menyimpulkan Menggunakan nama OAEP/PSS secara saling tukar mengaburkan tujuan keamanan.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-15E; Pemakai: B35-16B; bekal khas: Role PSS untuk signing.. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
<details>
<summary><h3>B. Role verification</h3></summary>
<p><strong>Catatan:</strong> B35-16B — Role verification: contoh exact terikat pada B35-16B-EX; fokusnya Dokumentasi pyca menempatkan PSS sebagai padding untuk RSA signatures dan membedakannya dari OAEP encryption. Batas kasus: Tidak mengklaim formal proof, standar lengkap, atau rekomendasi parameter terkini. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Role verification.</p>
<h4>Poin bahasan</h4>
  <p>• Role verification; • keluaran data bab yang ditanyakan: oaep_encryption_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah role verification; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Role verification dan mengamati oaep_encryption_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai oaep_encryption_executed yang sah pada contoh bab: tidak. Pembaca menghitungnya sebagai latihan (kunci tidak) sambil menelaah Role verification. Data bab yang dirujuk: Contoh: PSS role trace: private-key signing followed by public-key verification; PSS is kept separate from OAEP and is.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Role verification; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-16A; Pemakai: B35-16C; bekal: Role verification. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
<details>
<summary><h3>C. Pemisahan PSS dan OAEP</h3></summary>
<p><strong>Catatan:</strong> B35-16C — Pemisahan PSS dan OAEP: contoh exact terikat pada B35-16C-EX; fokusnya Dokumentasi pyca menempatkan PSS sebagai padding untuk RSA signatures dan membedakannya dari OAEP encryption. Batas kasus: Tidak mengklaim formal proof, standar lengkap, atau rekomendasi parameter terkini. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pemisahan PSS dan OAEP.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan PSS dan OAEP; • pada data bab, yang diperiksa ialah security_proof_claimed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemisahan PSS dan OAEP adalah subbab yang memeriksa pemisahan PSS dan OAEP dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Pemisahan PSS dan OAEP, relasi bab diamati keluarannya melalui security_proof_claimed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, security_proof_claimed terhitung tidak. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Pemisahan PSS dan OAEP. Data bab yang dirujuk: Contoh: PSS role trace: private-key signing followed by public-key verification; PSS is kept separate from OAEP and is.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Pemisahan PSS dan OAEP; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-16B; Pemakai: B35-16D; bekal: Pemisahan PSS dan OAEP. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
<details>
<summary><h3>D. Hash/encoding dalam signature API</h3></summary>
<p><strong>Catatan:</strong> B35-16D — Hash/encoding dalam signature API: contoh exact terikat pada B35-16D-EX; fokusnya Dokumentasi pyca menempatkan PSS sebagai padding untuk RSA signatures dan membedakannya dari OAEP encryption. Batas kasus: Tidak mengklaim formal proof, standar lengkap, atau rekomendasi parameter terkini. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Hash/encoding dalam signature API.</p>
<h4>Poin bahasan</h4>
  <p>• Hash/encoding dalam signature API; • besaran terhitung yang diamati: purpose.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini hash/encoding dalam signature API diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Hash/encoding dalam signature API, relasi bab menghasilkan besaran purpose yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: purpose=signature, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan purpose sendiri, dengan perhatian khusus pada Hash/encoding dalam signature API. Data bab yang dirujuk: Contoh: PSS role trace: private-key signing followed by public-key verification; PSS is kept separate from OAEP and is.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Hash/encoding dalam signature API; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-16C; Pemakai: B35-16E; bekal: Hash/encoding dalam signature API. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
<details>
<summary><h3>E. Batas dokumentasi engineering</h3></summary>
<p><strong>Catatan:</strong> B35-16E — Batas dokumentasi engineering: contoh exact terikat pada B35-16E-EX; fokusnya Dokumentasi pyca menempatkan PSS sebagai padding untuk RSA signatures dan membedakannya dari OAEP encryption. Batas kasus: Tidak mengklaim formal proof, standar lengkap, atau rekomendasi parameter terkini. Rujukan: R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas dokumentasi engineering.</p>
<h4>Poin bahasan</h4>
  <p>• Batas dokumentasi engineering; • besaran terhitung yang diamati: oaep_encryption_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: batas dokumentasi engineering, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Batas dokumentasi engineering; besaran keluaran yang diamati ialah oaep_encryption_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui oaep_encryption_executed=tidak. Latihan: peroleh kembali oaep_encryption_executed dari data. Kunci: tidak. Yang dibedakan di sini adalah Batas dokumentasi engineering. Data bab yang dirujuk: Contoh: PSS role trace: private-key signing followed by public-key verification; PSS is kept separate from OAEP and is.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Batas dokumentasi engineering: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-16D; Pemakai: B35-17A; bekal: Batas dokumentasi engineering. Sumber: RFC 8017 (2016), §7.1/§8.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Asumsi keamanan dan reduksi</h2></summary>
<p><strong>Catatan:</strong> Kesulitan factoring adalah konteks asumsi yang relevan bagi RSA, tetapi setiap klaim keamanan harus menyebut skema, model dan reduksinya. Batas bab: Security reductions OAEP/PSS dan ekuivalensi inversion/factoring tidak dibaca lengkap [PERLU VERIFIKASI]. Rujukan: R07-S03, R07-S04.</p>
<details>
<summary><h3>A. Problem factoring</h3></summary>
<p><strong>Catatan:</strong> B35-17A — Problem factoring: contoh exact terikat pada B35-17A-EX; fokusnya Kesulitan factoring adalah konteks asumsi yang relevan bagi RSA, tetapi setiap klaim keamanan harus menyebut skema, model dan reduksinya. Batas kasus: Security reductions OAEP/PSS dan ekuivalensi inversion/factoring tidak dibaca lengkap [PERLU VERIFIKASI]. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Problem factoring.</p>
<h4>Poin bahasan</h4>
  <p>• Problem factoring; • besaran yang diperiksa pada data bab: theorem_established_here.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Problem factoring adalah subbab yang memeriksa problem factoring dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Problem factoring; besaran keluaran yang diamati ialah theorem_established_here.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Claim audit: list the factoring assumption, state the security game, and mark any claimed reduction direction [PERLU VERIFIKASI] until its exact theorem and hypotheses are sourced. Pemeriksaan eksak: Scope check against the read sources; no RSA security reduction is inferred from the toy arithmetic. [Bukti lokal terikat teks: B35-17A-EX]. Latihan: pada data contoh di atas, apakah theorem_established_here bernilai benar? Kunci: tidak.</p>
<h4>Batas Cakupan</h4>
  <p>Security reductions OAEP/PSS dan ekuivalensi inversion/factoring tidak dibaca lengkap. Jangan menyimpulkan Hardness satu problem tidak otomatis membuktikan semua penggunaan RSA aman.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-16E; Pemakai: B35-17B; bekal khas: Problem factoring.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Asumsi dan teorema berbeda</h3></summary>
<p><strong>Catatan:</strong> B35-17B — Asumsi dan teorema berbeda: contoh exact terikat pada B35-17B-EX; fokusnya Kesulitan factoring adalah konteks asumsi yang relevan bagi RSA, tetapi setiap klaim keamanan harus menyebut skema, model dan reduksinya. Batas kasus: Security reductions OAEP/PSS dan ekuivalensi inversion/factoring tidak dibaca lengkap [PERLU VERIFIKASI]. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Asumsi dan teorema berbeda.</p>
<h4>Poin bahasan</h4>
  <p>• Asumsi dan teorema berbeda; • keluaran data bab yang ditanyakan: theorem_established_here.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah asumsi dan teorema berbeda; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: theorem_established_here, dalam rangka Asumsi dan teorema berbeda.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan theorem_established_here senilai tidak; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Asumsi dan teorema berbeda. Data bab yang dirujuk: Contoh: Claim audit: list the factoring assumption, state the security game, and mark any claimed reduction direction [PERLU.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Asumsi dan teorema berbeda; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-17A; Pemakai: B35-17C; bekal: Asumsi dan teorema berbeda. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Game keamanan</h3></summary>
<p><strong>Catatan:</strong> B35-17C — Game keamanan: contoh exact terikat pada B35-17C-EX; fokusnya Kesulitan factoring adalah konteks asumsi yang relevan bagi RSA, tetapi setiap klaim keamanan harus menyebut skema, model dan reduksinya. Batas kasus: Security reductions OAEP/PSS dan ekuivalensi inversion/factoring tidak dibaca lengkap [PERLU VERIFIKASI]. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Game keamanan.</p>
<h4>Poin bahasan</h4>
  <p>• Game keamanan; • besaran terhitung yang diamati: theorem_established_here.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini game keamanan diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Game keamanan; besaran keluaran yang diamati ialah theorem_established_here.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai theorem_established_here yang sah pada contoh bab: tidak. Pembaca menghitungnya sebagai latihan (kunci tidak) sambil menelaah Game keamanan. Data bab yang dirujuk: Contoh: Claim audit: list the factoring assumption, state the security game, and mark any claimed reduction direction [PERLU.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Game keamanan dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-17B; Pemakai: B35-17D; bekal: Game keamanan. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Arah reduction</h3></summary>
<p><strong>Catatan:</strong> B35-17D — Arah reduction: contoh exact terikat pada B35-17D-EX; fokusnya Kesulitan factoring adalah konteks asumsi yang relevan bagi RSA, tetapi setiap klaim keamanan harus menyebut skema, model dan reduksinya. Batas kasus: Security reductions OAEP/PSS dan ekuivalensi inversion/factoring tidak dibaca lengkap [PERLU VERIFIKASI]. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Arah reduction.</p>
<h4>Poin bahasan</h4>
  <p>• Arah reduction; • besaran yang diperiksa pada data bab: theorem_established_here.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah arah reduction; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Arah reduction dan mengamati theorem_established_here.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, theorem_established_here terhitung tidak. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Arah reduction. Data bab yang dirujuk: Contoh: Claim audit: list the factoring assumption, state the security game, and mark any claimed reduction direction [PERLU.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Arah reduction dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-17C; Pemakai: B35-17E; bekal: Arah reduction. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Daftar klaim terbuka</h3></summary>
<p><strong>Catatan:</strong> B35-17E — Daftar klaim terbuka: contoh exact terikat pada B35-17E-EX; fokusnya Kesulitan factoring adalah konteks asumsi yang relevan bagi RSA, tetapi setiap klaim keamanan harus menyebut skema, model dan reduksinya. Batas kasus: Security reductions OAEP/PSS dan ekuivalensi inversion/factoring tidak dibaca lengkap [PERLU VERIFIKASI]. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Daftar klaim terbuka.</p>
<h4>Poin bahasan</h4>
  <p>• Daftar klaim terbuka; • keluaran data bab yang ditanyakan: theorem_established_here.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Daftar klaim terbuka adalah subbab yang memeriksa daftar klaim terbuka dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Daftar klaim terbuka, relasi bab menghasilkan besaran theorem_established_here yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: theorem_established_here=tidak, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan theorem_established_here sendiri, dengan perhatian khusus pada Daftar klaim terbuka. Data bab yang dirujuk: Contoh: Claim audit: list the factoring assumption, state the security game, and mark any claimed reduction direction [PERLU.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Daftar klaim terbuka.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-17D; Pemakai: B35-18A; bekal: Daftar klaim terbuka. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Pemeriksaan kunci sebagai struktur aljabar</h2></summary>
<p><strong>Catatan:</strong> Kunci textbook perlu konsistensi n=pq, faktor prima berbeda, dan invers eksponen sesuai modulus totien. Batas bab: Blueprint tidak mengeluarkan ukuran kunci, sumber randomness, atau resep deployment. Rujukan: R07-S03, R07-S04.</p>
<details>
<summary><h3>A. Konsistensi faktor n</h3></summary>
<p><strong>Catatan:</strong> B35-18A — Konsistensi faktor n: contoh exact terikat pada B35-18A-EX; fokusnya Kunci textbook perlu konsistensi n=pq, faktor prima berbeda, dan invers eksponen sesuai modulus totien. Batas kasus: Blueprint tidak mengeluarkan ukuran kunci, sumber randomness, atau resep deployment. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Konsistensi faktor n.</p>
<h4>Poin bahasan</h4>
  <p>• Konsistensi faktor n; • besaran yang diperiksa pada data bab: p_and_q_prime.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Konsistensi faktor n adalah subbab yang memeriksa konsistensi faktor n dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Konsistensi faktor n; besaran keluaran yang diamati ialah p_and_q_prime.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toy key check p=11, q=17, n=187, φ(n)=160, e=7, d=23: distinct factors and inverse relation hold. Pemeriksaan eksak: Exact recomputation of the displayed toy key relations; not a production-key validator. [Bukti lokal terikat teks: B35-18A-EX]. Latihan: pada data contoh di atas, apakah p_and_q_prime bernilai benar? Kunci: ya. Besaran kedua yang diperiksa pada bab ini ialah distinct, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Blueprint tidak mengeluarkan ukuran kunci, sumber randomness, atau resep deployment. Jangan menyimpulkan Pemeriksaan konsistensi aljabar bukan audit kualitas kunci.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-17E; Pemakai: B35-18B; bekal khas: Konsistensi faktor n.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Distinctness p dan q</h3></summary>
<p><strong>Catatan:</strong> B35-18B — Distinctness p dan q: contoh exact terikat pada B35-18B-EX; fokusnya Kunci textbook perlu konsistensi n=pq, faktor prima berbeda, dan invers eksponen sesuai modulus totien. Batas kasus: Blueprint tidak mengeluarkan ukuran kunci, sumber randomness, atau resep deployment. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Distinctness p dan q.</p>
<h4>Poin bahasan</h4>
  <p>• Distinctness p dan q; • besaran yang diperiksa pada data bab: distinct.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji distinctness p dan q memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Distinctness p dan q, relasi bab diamati keluarannya melalui distinct.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: distinct. Pada contoh bab nilainya ya — hitunglah sebagai latihan, kunci ya. Data bab yang dirujuk: Contoh: Toy key check p=11, q=17, n=187, φ(n)=160, e=7, d=23: distinct factors and inverse relation hold. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Distinctness p dan q; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-18A; Pemakai: B35-18C; bekal: Distinctness p dan q. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Konsistensi totien</h3></summary>
<p><strong>Catatan:</strong> B35-18C — Konsistensi totien: contoh exact terikat pada B35-18C-EX; fokusnya Kunci textbook perlu konsistensi n=pq, faktor prima berbeda, dan invers eksponen sesuai modulus totien. Batas kasus: Blueprint tidak mengeluarkan ukuran kunci, sumber randomness, atau resep deployment. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Konsistensi totien.</p>
<h4>Poin bahasan</h4>
  <p>• Konsistensi totien; • pada data bab, yang diperiksa ialah n_consistent.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini konsistensi totien diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: n_consistent, dalam rangka Konsistensi totien.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan n_consistent senilai ya; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Konsistensi totien. Data bab yang dirujuk: Contoh: Toy key check p=11, q=17, n=187, φ(n)=160, e=7, d=23: distinct factors and inverse relation hold. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Konsistensi totien.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-18B; Pemakai: B35-18D; bekal: Konsistensi totien. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Validitas invers e</h3></summary>
<p><strong>Catatan:</strong> B35-18D — Validitas invers e: contoh exact terikat pada B35-18D-EX; fokusnya Kunci textbook perlu konsistensi n=pq, faktor prima berbeda, dan invers eksponen sesuai modulus totien. Batas kasus: Blueprint tidak mengeluarkan ukuran kunci, sumber randomness, atau resep deployment. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Validitas invers e.</p>
<h4>Poin bahasan</h4>
  <p>• Validitas invers e; • pada data bab, yang diperiksa ialah phi_consistent.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Validitas invers e adalah subbab yang memeriksa validitas invers e dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Validitas invers e, relasi bab diamati keluarannya melalui phi_consistent.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai phi_consistent yang sah pada contoh bab: ya. Pembaca menghitungnya sebagai latihan (kunci ya) sambil menelaah Validitas invers e. Data bab yang dirujuk: Contoh: Toy key check p=11, q=17, n=187, φ(n)=160, e=7, d=23: distinct factors and inverse relation hold. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Validitas invers e dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-18C; Pemakai: B35-18E; bekal: Validitas invers e. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Batas pemeriksaan toy</h3></summary>
<p><strong>Catatan:</strong> B35-18E — Batas pemeriksaan toy: contoh exact terikat pada B35-18E-EX; fokusnya Kunci textbook perlu konsistensi n=pq, faktor prima berbeda, dan invers eksponen sesuai modulus totien. Batas kasus: Blueprint tidak mengeluarkan ukuran kunci, sumber randomness, atau resep deployment. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas pemeriksaan toy.</p>
<h4>Poin bahasan</h4>
  <p>• Batas pemeriksaan toy; • pada data bab, yang diperiksa ialah gcd_e_phi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas pemeriksaan toy; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Batas pemeriksaan toy, relasi bab diamati keluarannya melalui gcd_e_phi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, gcd_e_phi terhitung 1. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Batas pemeriksaan toy. Data bab yang dirujuk: Contoh: Toy key check p=11, q=17, n=187, φ(n)=160, e=7, d=23: distinct factors and inverse relation hold. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Batas pemeriksaan toy; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-18D; Pemakai: B35-19A; bekal: Batas pemeriksaan toy. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Audit klaim contoh RSA</h2></summary>
<p><strong>Catatan:</strong> Setiap contoh RSA lokal harus menyatakan p,q,n,φ(n),e,d,m dan hasil residu yang benar-benar dihitung. Batas bab: Fixture bukan benchmark, uji kriptanalisis, atau bukti keamanan produksi. Rujukan: R07-S03, R07-S04.</p>
<details>
<summary><h3>A. Daftar input contoh</h3></summary>
<p><strong>Catatan:</strong> B35-19A — Daftar input contoh: contoh exact terikat pada B35-19A-EX; fokusnya Setiap contoh RSA lokal harus menyatakan p,q,n,φ(n),e,d,m dan hasil residu yang benar-benar dihitung. Batas kasus: Fixture bukan benchmark, uji kriptanalisis, atau bukti keamanan produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Daftar input contoh.</p>
<h4>Poin bahasan</h4>
  <p>• Daftar input contoh; • besaran yang diperiksa pada data bab: n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Daftar input contoh adalah subbab yang memeriksa daftar input contoh dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Daftar input contoh; besaran keluaran yang diamati ialah n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fixture p=11, q=17, e=7, d=23, m=141: c=180, recovered=141, ed mod φ(n)=1; no security conclusion follows. Pemeriksaan eksak: Exact modular arithmetic and explicit separation from any security claim. [Bukti lokal terikat teks: B35-19A-EX]. Latihan: pada data contoh di atas, tentukan nilai n. Kunci: 187. Besaran kedua yang diperiksa pada bab ini ialah phi_n, bernilai 160 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 160.</p>
<h4>Batas Cakupan</h4>
  <p>Fixture bukan benchmark, uji kriptanalisis, atau bukti keamanan produksi. Jangan menyimpulkan Angka sejarah sumber tidak dipakai sebagai estimasi waktu factoring masa kini.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-18E; Pemakai: B35-19B; bekal khas: Daftar input contoh.. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>B. Pemeriksaan relasi kunci</h3></summary>
<p><strong>Catatan:</strong> B35-19B — Pemeriksaan relasi kunci: contoh exact terikat pada B35-19B-EX; fokusnya Setiap contoh RSA lokal harus menyatakan p,q,n,φ(n),e,d,m dan hasil residu yang benar-benar dihitung. Batas kasus: Fixture bukan benchmark, uji kriptanalisis, atau bukti keamanan produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pemeriksaan relasi kunci.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan relasi kunci; • besaran yang diperiksa pada data bab: phi_n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: pemeriksaan relasi kunci, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Pemeriksaan relasi kunci dan mengamati phi_n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan phi_n pada data contoh bab. Kunci: 160. Penekanannya terletak pada Pemeriksaan relasi kunci, bukan pada penggantian data. Data bab yang dirujuk: Contoh: Fixture p=11, q=17, e=7, d=23, m=141: c=180, recovered=141, ed mod φ(n)=1; no security conclusion follows. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pemeriksaan relasi kunci: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-19A; Pemakai: B35-19C; bekal: Pemeriksaan relasi kunci. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>C. Pengikatan hasil ke teks</h3></summary>
<p><strong>Catatan:</strong> B35-19C — Pengikatan hasil ke teks: contoh exact terikat pada B35-19C-EX; fokusnya Setiap contoh RSA lokal harus menyatakan p,q,n,φ(n),e,d,m dan hasil residu yang benar-benar dihitung. Batas kasus: Fixture bukan benchmark, uji kriptanalisis, atau bukti keamanan produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pengikatan hasil ke teks.</p>
<h4>Poin bahasan</h4>
  <p>• Pengikatan hasil ke teks; • keluaran data bab yang ditanyakan: ed_mod_phi.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah pengikatan hasil ke teks; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: ed_mod_phi, dalam rangka Pengikatan hasil ke teks.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: ed_mod_phi. Pada contoh bab nilainya 1 — hitunglah sebagai latihan, kunci 1. Data bab yang dirujuk: Contoh: Fixture p=11, q=17, e=7, d=23, m=141: c=180, recovered=141, ed mod φ(n)=1; no security conclusion follows. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Pengikatan hasil ke teks.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-19B; Pemakai: B35-19D; bekal: Pengikatan hasil ke teks. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>D. Pemisahan contoh dan security claim</h3></summary>
<p><strong>Catatan:</strong> B35-19D — Pemisahan contoh dan security claim: contoh exact terikat pada B35-19D-EX; fokusnya Setiap contoh RSA lokal harus menyatakan p,q,n,φ(n),e,d,m dan hasil residu yang benar-benar dihitung. Batas kasus: Fixture bukan benchmark, uji kriptanalisis, atau bukti keamanan produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Pemisahan contoh dan security claim.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan contoh dan security claim; • keluaran data bab yang ditanyakan: message.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemisahan contoh dan security claim diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: message, dalam rangka Pemisahan contoh dan security claim.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan message senilai 141; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Pemisahan contoh dan security claim. Data bab yang dirujuk: Contoh: Fixture p=11, q=17, e=7, d=23, m=141: c=180, recovered=141, ed mod φ(n)=1; no security conclusion follows. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pemisahan contoh dan security claim: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-19C; Pemakai: B35-19E; bekal: Pemisahan contoh dan security claim. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
<details>
<summary><h3>E. Status verifikasi yang jujur</h3></summary>
<p><strong>Catatan:</strong> B35-19E — Status verifikasi yang jujur: contoh exact terikat pada B35-19E-EX; fokusnya Setiap contoh RSA lokal harus menyatakan p,q,n,φ(n),e,d,m dan hasil residu yang benar-benar dihitung. Batas kasus: Fixture bukan benchmark, uji kriptanalisis, atau bukti keamanan produksi. Rujukan: R07-S03, R07-S04.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Status verifikasi yang jujur.</p>
<h4>Poin bahasan</h4>
  <p>• Status verifikasi yang jujur; • besaran terhitung yang diamati: ciphertext.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini status verifikasi yang jujur diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Status verifikasi yang jujur, relasi bab diamati keluarannya melalui ciphertext.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai ciphertext yang sah pada contoh bab: 180. Pembaca menghitungnya sebagai latihan (kunci 180) sambil menelaah Status verifikasi yang jujur. Data bab yang dirujuk: Contoh: Fixture p=11, q=17, e=7, d=23, m=141: c=180, recovered=141, ed mod φ(n)=1; no security conclusion follows. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Status verifikasi yang jujur; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B35-19D; Pemakai: —; bekal: Status verifikasi yang jujur. Sumber: Katz &amp; Lindell (2020), bagian RSA dan kunci publik.</p>
</details>
</details>

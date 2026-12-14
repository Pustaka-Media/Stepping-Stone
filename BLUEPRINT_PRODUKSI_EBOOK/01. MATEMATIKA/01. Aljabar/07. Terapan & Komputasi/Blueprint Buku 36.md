<h1>Kriptografi Kurva Elips: Grup Titik Kurva dan Protokol Modern</h1>

<h2>Daftar Bab Buku 36</h2>

<details>
<summary><h2>Bab 1: Medan hingga dan bentuk Weierstrass pendek</h2></summary>
<p><strong>Catatan:</strong> Pada karakteristik p&gt;3, model y²=x³+ax+b mendefinisikan titik affine yang memenuhi persamaan beserta titik infinity O. Batas bab: Rumus ini tidak dipindah mentah ke characteristic 2/3 atau modulus composite. Rujukan: R07-S05.</p>
<details>
<summary><h3>A. Koordinat di F_p</h3></summary>
<p><strong>Catatan:</strong> B36-01A — Koordinat di F_p: contoh exact terikat pada B36-01A-EX; fokusnya Pada karakteristik p&gt;3, model y²=x³+ax+b mendefinisikan titik affine yang memenuhi persamaan beserta titik infinity O. Batas kasus: Rumus ini tidak dipindah mentah ke characteristic 2/3 atau modulus composite. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Koordinat di F_p.</p>
<h4>Poin bahasan</h4>
  <p>• Koordinat di F_p; • besaran yang diperiksa pada data bab: discriminant_factor_mod_p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Koordinat di F_p adalah subbab yang memeriksa koordinat di F_p dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Koordinat di F_p; besaran keluaran yang diamati ialah discriminant_factor_mod_p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: E/F_17: y^2=x^3+2x+2; 4a^3+27b^2 mod 17=4; G=(5,1) lies on the curve. Pemeriksaan eksak: Substitute a=b=2, p=17 and G coordinates into the defining expressions. [Bukti lokal terikat teks: B36-01A-EX]. Latihan terhitung: pada E/F₁₇: y²=x³+2x+2, uji titik (6,3). Kunci: 3²=9 dan 6³+2·6+2=230≡9 (mod 17), jadi (6,3) berada pada kurva. Latihan terhitung: pada E/F₁₇: y²=x³+2x+2, uji titik (6,3). Kunci: 3²=9 dan 6³+2·6+2=230≡9 (mod 17), jadi (6,3) berada pada kurva. Besaran kedua yang diperiksa pada bab ini ialah G_on_curve, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Rumus ini tidak dipindah mentah ke characteristic 2/3 atau modulus composite. Jangan menyimpulkan bahwa penyebut yang invertibel di suatu field otomatis invertibel pada setiap ring komposit.</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B36-01B; bekal khas: Koordinat di F_p.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Uji persamaan affine</h3></summary>
<p><strong>Catatan:</strong> B36-01B — Uji persamaan affine: contoh exact terikat pada B36-01B-EX; fokusnya Pada karakteristik p&gt;3, model y²=x³+ax+b mendefinisikan titik affine yang memenuhi persamaan beserta titik infinity O. Batas kasus: Rumus ini tidak dipindah mentah ke characteristic 2/3 atau modulus composite. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Uji persamaan affine.</p>
<h4>Poin bahasan</h4>
  <p>• Uji persamaan affine; • keluaran data bab yang ditanyakan: G_on_curve.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: uji persamaan affine, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Uji persamaan affine; besaran keluaran yang diamati ialah G_on_curve.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, G_on_curve bernilai ya. Sebagai latihan, hitunglah G_on_curve dari data itu; kunci ya. Fokusnya ialah Uji persamaan affine. Data bab yang dirujuk: Contoh: E/F_17: y^2=x^3+2x+2; 4a^3+27b^2 mod 17=4; G=(5,1) lies on the curve. Pemeriksaan eksak: Substitute a=b=2, p=17 and G. Yang membuat latihan subbab ini berbeda ialah kehadiran discriminant_factor_mod_p bernilai 4 pada data bab (kunci 4).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Uji persamaan affine; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-01A; Pemakai: B36-01C; bekal: Uji persamaan affine. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Titik infinity O</h3></summary>
<p><strong>Catatan:</strong> B36-01C — Titik infinity O: contoh exact terikat pada B36-01C-EX; fokusnya Pada karakteristik p&gt;3, model y²=x³+ax+b mendefinisikan titik affine yang memenuhi persamaan beserta titik infinity O. Batas kasus: Rumus ini tidak dipindah mentah ke characteristic 2/3 atau modulus composite. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Titik infinity O.</p>
<h4>Poin bahasan</h4>
  <p>• Titik infinity O; • besaran yang diperiksa pada data bab: discriminant_factor_mod_p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini titik infinity O diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Titik infinity O dan mengamati discriminant_factor_mod_p.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran discriminant_factor_mod_p pada data bab adalah 4. Hitung sebagai latihan dan cocokkan dengan kunci 4; subbab ini membacanya dari sudut Titik infinity O. Data bab yang dirujuk: Contoh: E/F_17: y^2=x^3+2x+2; 4a^3+27b^2 mod 17=4; G=(5,1) lies on the curve. Pemeriksaan eksak: Substitute a=b=2, p=17 and G. Satu hal lagi yang hanya ditanyakan di sini: nilai G_on_curve pada data bab, yaitu ya (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Titik infinity O dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-01B; Pemakai: B36-01D; bekal: Titik infinity O. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Karakteristik medan</h3></summary>
<p><strong>Catatan:</strong> B36-01D — Karakteristik medan: contoh exact terikat pada B36-01D-EX; fokusnya Pada karakteristik p&gt;3, model y²=x³+ax+b mendefinisikan titik affine yang memenuhi persamaan beserta titik infinity O. Batas kasus: Rumus ini tidak dipindah mentah ke characteristic 2/3 atau modulus composite. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Karakteristik medan.</p>
<h4>Poin bahasan</h4>
  <p>• Karakteristik medan; • besaran terhitung yang diamati: G_on_curve.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah karakteristik medan; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Karakteristik medan, relasi bab menghasilkan besaran G_on_curve yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan G_on_curve pada data contoh bab. Kunci: ya. Penekanannya terletak pada Karakteristik medan, bukan pada penggantian data. Data bab yang dirujuk: Contoh: E/F_17: y^2=x^3+2x+2; 4a^3+27b^2 mod 17=4; G=(5,1) lies on the curve. Pemeriksaan eksak: Substitute a=b=2, p=17 and G. Pembaca juga diminta memeriksa discriminant_factor_mod_p; pada data bab hasilnya 4, dan angka itu menjadi kunci kedua subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Karakteristik medan; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-01C; Pemakai: B36-01E; bekal: Karakteristik medan. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas short Weierstrass</h3></summary>
<p><strong>Catatan:</strong> B36-01E — Batas short Weierstrass: contoh exact terikat pada B36-01E-EX; fokusnya Pada karakteristik p&gt;3, model y²=x³+ax+b mendefinisikan titik affine yang memenuhi persamaan beserta titik infinity O. Batas kasus: Rumus ini tidak dipindah mentah ke characteristic 2/3 atau modulus composite. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas short Weierstrass.</p>
<h4>Poin bahasan</h4>
  <p>• Batas short Weierstrass; • besaran yang diperiksa pada data bab: discriminant_factor_mod_p.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas short Weierstrass; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: discriminant_factor_mod_p, dalam rangka Batas short Weierstrass.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: discriminant_factor_mod_p. Pada contoh bab nilainya 4 — hitunglah sebagai latihan, kunci 4. Data bab yang dirujuk: Contoh: E/F_17: y^2=x^3+2x+2; 4a^3+27b^2 mod 17=4; G=(5,1) lies on the curve. Pemeriksaan eksak: Substitute a=b=2, p=17 and G. Sebagai pembeda dari subbab pasangannya, subbab ini menanyakan G_on_curve yang bernilai ya pada data bab (kunci: ya).</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas short Weierstrass dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-01D; Pemakai: B36-02A; bekal: Batas short Weierstrass. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Nonsingularitas dan discriminant</h2></summary>
<p><strong>Catatan:</strong> Syarat 4a³+27b²≠0 pada field characteristic bukan 2 atau 3 mencegah model short Weierstrass memiliki singularitas. Batas bab: Kriteria tersebut dinyatakan untuk bentuk persamaan dan karakteristik yang tertulis. Rujukan: R07-S05.</p>
<details>
<summary><h3>A. Nilai discriminant</h3></summary>
<p><strong>Catatan:</strong> B36-02A — Nilai discriminant: contoh exact terikat pada B36-02A-EX; fokusnya Syarat 4a³+27b²≠0 pada field characteristic bukan 2 atau 3 mencegah model short Weierstrass memiliki singularitas. Batas kasus: Kriteria tersebut dinyatakan untuk bentuk persamaan dan karakteristik yang tertulis. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Nilai discriminant.</p>
<h4>Poin bahasan</h4>
  <p>• Nilai discriminant; • besaran yang diperiksa pada data bab: nonsingular_residue.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Nilai discriminant adalah subbab yang memeriksa nilai discriminant dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Nilai discriminant; besaran keluaran yang diamati ialah nonsingular_residue.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: a=b=2 over F_17 gives discriminant factor 140 mod 17 = 4≠0. Pemeriksaan eksak: Exact reduction of 4·2^3+27·2^2 modulo 17; the factor, not −16 times the factor, is displayed. [Bukti lokal terikat teks: B36-02A-EX]. Latihan: pada data contoh di atas, tentukan nilai nonsingular_residue. Kunci: 4. Besaran kedua yang diperiksa pada bab ini ialah nonzero, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Kriteria tersebut dinyatakan untuk bentuk persamaan dan karakteristik yang tertulis. Jangan menyimpulkan Memeriksa titik sample saja tidak membuktikan nonsingularitas kurva.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-01E; Pemakai: B36-02B; bekal khas: Nilai discriminant.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Syarat nonsingular</h3></summary>
<p><strong>Catatan:</strong> B36-02B — Syarat nonsingular: contoh exact terikat pada B36-02B-EX; fokusnya Syarat 4a³+27b²≠0 pada field characteristic bukan 2 atau 3 mencegah model short Weierstrass memiliki singularitas. Batas kasus: Kriteria tersebut dinyatakan untuk bentuk persamaan dan karakteristik yang tertulis. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Syarat nonsingular.</p>
<h4>Poin bahasan</h4>
  <p>• Syarat nonsingular; • pada data bab, yang diperiksa ialah nonzero.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji syarat nonsingular memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Syarat nonsingular dan mengamati nonzero.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui nonzero, yang bernilai ya; latihan meminta pembaca memverifikasi angka itu dari data, kunci ya. Data bab yang dirujuk: Contoh: a=b=2 over F_17 gives discriminant factor 140 mod 17 = 4≠0. Pemeriksaan eksak: Exact reduction of 4·2^3+27·2^2.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Syarat nonsingular; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-02A; Pemakai: B36-02C; bekal: Syarat nonsingular. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Peran characteristic</h3></summary>
<p><strong>Catatan:</strong> B36-02C — Peran characteristic: contoh exact terikat pada B36-02C-EX; fokusnya Syarat 4a³+27b²≠0 pada field characteristic bukan 2 atau 3 mencegah model short Weierstrass memiliki singularitas. Batas kasus: Kriteria tersebut dinyatakan untuk bentuk persamaan dan karakteristik yang tertulis. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Peran characteristic.</p>
<h4>Poin bahasan</h4>
  <p>• Peran characteristic; • besaran yang diperiksa pada data bab: nonsingular_residue.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini peran characteristic diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Peran characteristic dan mengamati nonsingular_residue.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, nonsingular_residue bernilai 4. Sebagai latihan, hitunglah nonsingular_residue dari data itu; kunci 4. Fokusnya ialah Peran characteristic. Data bab yang dirujuk: Contoh: a=b=2 over F_17 gives discriminant factor 140 mod 17 = 4≠0. Pemeriksaan eksak: Exact reduction of 4·2^3+27·2^2.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Peran characteristic: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-02B; Pemakai: B36-02D; bekal: Peran characteristic. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Contoh singular yang dilarang</h3></summary>
<p><strong>Catatan:</strong> B36-02D — Contoh singular yang dilarang: contoh exact terikat pada B36-02D-EX; fokusnya Syarat 4a³+27b²≠0 pada field characteristic bukan 2 atau 3 mencegah model short Weierstrass memiliki singularitas. Batas kasus: Kriteria tersebut dinyatakan untuk bentuk persamaan dan karakteristik yang tertulis. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Contoh singular yang dilarang.</p>
<h4>Poin bahasan</h4>
  <p>• Contoh singular yang dilarang; • besaran yang diperiksa pada data bab: nonzero.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Contoh singular yang dilarang adalah subbab yang memeriksa contoh singular yang dilarang dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Contoh singular yang dilarang, relasi bab diamati keluarannya melalui nonzero.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran nonzero pada data bab adalah ya. Hitung sebagai latihan dan cocokkan dengan kunci ya; subbab ini membacanya dari sudut Contoh singular yang dilarang. Data bab yang dirujuk: Contoh: a=b=2 over F_17 gives discriminant factor 140 mod 17 = 4≠0. Pemeriksaan eksak: Exact reduction of 4·2^3+27·2^2.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Contoh singular yang dilarang: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-02C; Pemakai: B36-02E; bekal: Contoh singular yang dilarang. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas formula discriminant</h3></summary>
<p><strong>Catatan:</strong> B36-02E — Batas formula discriminant: contoh exact terikat pada B36-02E-EX; fokusnya Syarat 4a³+27b²≠0 pada field characteristic bukan 2 atau 3 mencegah model short Weierstrass memiliki singularitas. Batas kasus: Kriteria tersebut dinyatakan untuk bentuk persamaan dan karakteristik yang tertulis. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas formula discriminant.</p>
<h4>Poin bahasan</h4>
  <p>• Batas formula discriminant; • besaran terhitung yang diamati: nonsingular_residue.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas formula discriminant memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Batas formula discriminant; besaran keluaran yang diamati ialah nonsingular_residue.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan nonsingular_residue pada data contoh bab. Kunci: 4. Penekanannya terletak pada Batas formula discriminant, bukan pada penggantian data. Data bab yang dirujuk: Contoh: a=b=2 over F_17 gives discriminant factor 140 mod 17 = 4≠0. Pemeriksaan eksak: Exact reduction of 4·2^3+27·2^2.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas formula discriminant dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-02D; Pemakai: B36-03A; bekal: Batas formula discriminant. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Identitas dan invers titik</h2></summary>
<p><strong>Catatan:</strong> O bertindak sebagai identitas penjumlahan; untuk P=(x,y), inversnya −P=(x,−y) pada model yang dinyatakan. Batas bab: Koordinat y dihitung di field; notasi −y merujuk invers aditif field. Rujukan: R07-S05.</p>
<details>
<summary><h3>A. Peran O</h3></summary>
<p><strong>Catatan:</strong> B36-03A — Peran O: contoh exact terikat pada B36-03A-EX; fokusnya O bertindak sebagai identitas penjumlahan; untuk P=(x,y), inversnya −P=(x,−y) pada model yang dinyatakan. Batas kasus: Koordinat y dihitung di field; notasi −y merujuk invers aditif field. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Peran O.</p>
<h4>Poin bahasan</h4>
  <p>• Peran O; • besaran yang diperiksa pada data bab: banyaknya entri O_plus_G.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Peran O adalah subbab yang memeriksa peran O dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Peran O; besaran keluaran yang diamati ialah banyaknya entri O_plus_G.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: banyaknya entri O_plus_G=2, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan banyaknya entri O_plus_G sendiri, dengan perhatian khusus pada Peran O.</p>
<h4>Batas Cakupan</h4>
  <p>Koordinat y dihitung di field; notasi −y merujuk invers aditif field. Jangan menyimpulkan O bukan titik affine (0,0).</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-02E; Pemakai: B36-03B; bekal khas: Peran O.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Negasi koordinat y</h3></summary>
<p><strong>Catatan:</strong> B36-03B — Negasi koordinat y: contoh exact terikat pada B36-03B-EX; fokusnya O bertindak sebagai identitas penjumlahan; untuk P=(x,y), inversnya −P=(x,−y) pada model yang dinyatakan. Batas kasus: Koordinat y dihitung di field; notasi −y merujuk invers aditif field. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Negasi koordinat y.</p>
<h4>Poin bahasan</h4>
  <p>• Negasi koordinat y; • besaran yang diperiksa pada data bab: O_plus_G.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah negasi koordinat y; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Negasi koordinat y dan mengamati O_plus_G.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui O_plus_G=[5, 1]. Latihan: peroleh kembali O_plus_G dari data. Kunci: [5, 1]. Yang dibedakan di sini adalah Negasi koordinat y. Data bab yang dirujuk: Kunci latihan subbab ini: banyaknya entri O_plus_G=2, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan banyaknya entri O_plus_G.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Negasi koordinat y; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-03A; Pemakai: B36-03C; bekal: Negasi koordinat y. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Pasangan titik invers</h3></summary>
<p><strong>Catatan:</strong> B36-03C — Pasangan titik invers: contoh exact terikat pada B36-03C-EX; fokusnya O bertindak sebagai identitas penjumlahan; untuk P=(x,y), inversnya −P=(x,−y) pada model yang dinyatakan. Batas kasus: Koordinat y dihitung di field; notasi −y merujuk invers aditif field. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pasangan titik invers.</p>
<h4>Poin bahasan</h4>
  <p>• Pasangan titik invers; • keluaran data bab yang ditanyakan: O_plus_G.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah pasangan titik invers; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Pasangan titik invers dan mengamati O_plus_G.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui O_plus_G, yang bernilai [5, 1]; latihan meminta pembaca memverifikasi angka itu dari data, kunci [5, 1]. Data bab yang dirujuk: Kunci latihan subbab ini: banyaknya entri O_plus_G=2, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan banyaknya entri O_plus_G.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Pasangan titik invers dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-03B; Pemakai: B36-03D; bekal: Pasangan titik invers. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Titik berorde dua dengan y=0</h3></summary>
<p><strong>Catatan:</strong> B36-03D — Titik berorde dua dengan y=0: contoh exact terikat pada B36-03D-EX; fokusnya O bertindak sebagai identitas penjumlahan; untuk P=(x,y), inversnya −P=(x,−y) pada model yang dinyatakan. Batas kasus: Koordinat y dihitung di field; notasi −y merujuk invers aditif field. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Titik berorde dua dengan y=0.</p>
<h4>Poin bahasan</h4>
  <p>• Titik berorde dua dengan y=0; • keluaran data bab yang ditanyakan: O_plus_G.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: titik berorde dua dengan y=0, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Titik berorde dua dengan y=0, relasi bab menghasilkan besaran O_plus_G yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, O_plus_G bernilai [5, 1]. Sebagai latihan, hitunglah O_plus_G dari data itu; kunci [5, 1]. Fokusnya ialah Titik berorde dua dengan y=0. Data bab yang dirujuk: Kunci latihan subbab ini: banyaknya entri O_plus_G=2, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan banyaknya entri O_plus_G.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Titik berorde dua dengan y=0: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-03C; Pemakai: B36-03E; bekal: Titik berorde dua dengan y=0. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Identitas bukan koordinat affine</h3></summary>
<p><strong>Catatan:</strong> B36-03E — Identitas bukan koordinat affine: contoh exact terikat pada B36-03E-EX; fokusnya O bertindak sebagai identitas penjumlahan; untuk P=(x,y), inversnya −P=(x,−y) pada model yang dinyatakan. Batas kasus: Koordinat y dihitung di field; notasi −y merujuk invers aditif field. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Identitas bukan koordinat affine.</p>
<h4>Poin bahasan</h4>
  <p>• Identitas bukan koordinat affine; • keluaran data bab yang ditanyakan: O_plus_G.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini identitas bukan koordinat affine diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: O_plus_G, dalam rangka Identitas bukan koordinat affine.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran O_plus_G pada data bab adalah [5, 1]. Hitung sebagai latihan dan cocokkan dengan kunci [5, 1]; subbab ini membacanya dari sudut Identitas bukan koordinat affine. Data bab yang dirujuk: Kunci latihan subbab ini: banyaknya entri O_plus_G=2, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan banyaknya entri O_plus_G.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Identitas bukan koordinat affine.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-03D; Pemakai: B36-04A; bekal: Identitas bukan koordinat affine. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Penjumlahan dua titik berbeda</h2></summary>
<p><strong>Catatan:</strong> Jika dua titik affine mempunyai x berbeda, slope chord menentukan koordinat jumlah melalui formula Weierstrass. Batas bab: Penyebut harus nonzero di field; kasus titik invers memakai O secara terpisah. Rujukan: R07-S05.</p>
<details>
<summary><h3>A. Slope chord</h3></summary>
<p><strong>Catatan:</strong> B36-04A — Slope chord: contoh exact terikat pada B36-04A-EX; fokusnya Jika dua titik affine mempunyai x berbeda, slope chord menentukan koordinat jumlah melalui formula Weierstrass. Batas kasus: Penyebut harus nonzero di field; kasus titik invers memakai O secara terpisah. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Slope chord.</p>
<h4>Poin bahasan</h4>
  <p>• Slope chord; • besaran yang diperiksa pada data bab: on_curve.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Slope chord adalah subbab yang memeriksa slope chord dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Slope chord; besaran keluaran yang diamati ialah on_curve.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: On E/F_17, P=(5, 1), Q=2G=(6, 3), and the chord addition gives P+Q=(10, 6). Pemeriksaan eksak: Exact modular slope inversion and substitution into the curve equation. [Bukti lokal terikat teks: B36-04A-EX]. Latihan: pada data contoh di atas, apakah on_curve bernilai benar? Kunci: ya. Besaran kedua yang diperiksa pada bab ini ialah Q, bernilai [6, 3] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [6, 3].</p>
<h4>Batas Cakupan</h4>
  <p>Penyebut harus nonzero di field; kasus titik invers memakai O secara terpisah. Jangan menyimpulkan Formula chord tidak dipakai saat x_1=x_2.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-03E; Pemakai: B36-04B; bekal khas: Slope chord.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Koordinat x jumlah</h3></summary>
<p><strong>Catatan:</strong> B36-04B — Koordinat x jumlah: contoh exact terikat pada B36-04B-EX; fokusnya Jika dua titik affine mempunyai x berbeda, slope chord menentukan koordinat jumlah melalui formula Weierstrass. Batas kasus: Penyebut harus nonzero di field; kasus titik invers memakai O secara terpisah. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Koordinat x jumlah.</p>
<h4>Poin bahasan</h4>
  <p>• Koordinat x jumlah; • keluaran data bab yang ditanyakan: Q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji koordinat x jumlah memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Koordinat x jumlah, relasi bab diamati keluarannya melalui Q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: Q=[6, 3], diperoleh dari contoh bersama bab. Pembaca diminta menurunkan Q sendiri, dengan perhatian khusus pada Koordinat x jumlah. Data bab yang dirujuk: Contoh: On E/F_17, P=(5, 1), Q=2G=(6, 3), and the chord addition gives P+Q=(10, 6). Pemeriksaan eksak: Exact modular.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Koordinat x jumlah.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-04A; Pemakai: B36-04C; bekal: Koordinat x jumlah. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Koordinat y jumlah</h3></summary>
<p><strong>Catatan:</strong> B36-04C — Koordinat y jumlah: contoh exact terikat pada B36-04C-EX; fokusnya Jika dua titik affine mempunyai x berbeda, slope chord menentukan koordinat jumlah melalui formula Weierstrass. Batas kasus: Penyebut harus nonzero di field; kasus titik invers memakai O secara terpisah. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Koordinat y jumlah.</p>
<h4>Poin bahasan</h4>
  <p>• Koordinat y jumlah; • pada data bab, yang diperiksa ialah P_plus_Q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Koordinat y jumlah adalah subbab yang memeriksa koordinat y jumlah dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Koordinat y jumlah dan mengamati P_plus_Q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui P_plus_Q=[10, 6]. Latihan: peroleh kembali P_plus_Q dari data. Kunci: [10, 6]. Yang dibedakan di sini adalah Koordinat y jumlah. Data bab yang dirujuk: Contoh: On E/F_17, P=(5, 1), Q=2G=(6, 3), and the chord addition gives P+Q=(10, 6). Pemeriksaan eksak: Exact modular.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Koordinat y jumlah.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-04B; Pemakai: B36-04D; bekal: Koordinat y jumlah. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan hasil di kurva</h3></summary>
<p><strong>Catatan:</strong> B36-04D — Pemeriksaan hasil di kurva: contoh exact terikat pada B36-04D-EX; fokusnya Jika dua titik affine mempunyai x berbeda, slope chord menentukan koordinat jumlah melalui formula Weierstrass. Batas kasus: Penyebut harus nonzero di field; kasus titik invers memakai O secara terpisah. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Pemeriksaan hasil di kurva.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan hasil di kurva; • besaran yang diperiksa pada data bab: on_curve.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemeriksaan hasil di kurva diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Pemeriksaan hasil di kurva dan mengamati on_curve.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui on_curve, yang bernilai ya; latihan meminta pembaca memverifikasi angka itu dari data, kunci ya. Data bab yang dirujuk: Contoh: On E/F_17, P=(5, 1), Q=2G=(6, 3), and the chord addition gives P+Q=(10, 6). Pemeriksaan eksak: Exact modular.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Pemeriksaan hasil di kurva.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-04C; Pemakai: B36-04E; bekal: Pemeriksaan hasil di kurva. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Kasus penyebut nol</h3></summary>
<p><strong>Catatan:</strong> B36-04E — Kasus penyebut nol: contoh exact terikat pada B36-04E-EX; fokusnya Jika dua titik affine mempunyai x berbeda, slope chord menentukan koordinat jumlah melalui formula Weierstrass. Batas kasus: Penyebut harus nonzero di field; kasus titik invers memakai O secara terpisah. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Kasus penyebut nol.</p>
<h4>Poin bahasan</h4>
  <p>• Kasus penyebut nol; • besaran terhitung yang diamati: P.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah kasus penyebut nol; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Kasus penyebut nol, relasi bab menghasilkan besaran P yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, P bernilai [5, 1]. Sebagai latihan, hitunglah P dari data itu; kunci [5, 1]. Fokusnya ialah Kasus penyebut nol. Data bab yang dirujuk: Contoh: On E/F_17, P=(5, 1), Q=2G=(6, 3), and the chord addition gives P+Q=(10, 6). Pemeriksaan eksak: Exact modular.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Kasus penyebut nol dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-04D; Pemakai: B36-05A; bekal: Kasus penyebut nol. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Doubling titik</h2></summary>
<p><strong>Catatan:</strong> Untuk P=Q pada titik affine, tangent slope memakai (3x_1²+a)/(2y_1) bila penyebut tidak nol. Batas bab: Jika 2y_1=0, hasilnya O dan formula pembagian tidak digunakan. Rujukan: R07-S05.</p>
<details>
<summary><h3>A. Tangent slope</h3></summary>
<p><strong>Catatan:</strong> B36-05A — Tangent slope: contoh exact terikat pada B36-05A-EX; fokusnya Untuk P=Q pada titik affine, tangent slope memakai (3x_1²+a)/(2y_1) bila penyebut tidak nol. Batas kasus: Jika 2y_1=0, hasilnya O dan formula pembagian tidak digunakan. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Tangent slope.</p>
<h4>Poin bahasan</h4>
  <p>• Tangent slope; • besaran yang diperiksa pada data bab: on_curve.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Tangent slope adalah subbab yang memeriksa tangent slope dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Tangent slope; besaran keluaran yang diamati ialah on_curve.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For P=G=(5, 1), the tangent formula gives 2P=(6, 3) on E/F_17. Pemeriksaan eksak: Exact modular inverse of 2y, coordinate calculation and curve-equation substitution. [Bukti lokal terikat teks: B36-05A-EX]. Latihan: pada data contoh di atas, apakah on_curve bernilai benar? Kunci: ya. Besaran kedua yang diperiksa pada bab ini ialah two_P, bernilai [6, 3] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [6, 3].</p>
<h4>Batas Cakupan</h4>
  <p>Jika 2y_1=0, hasilnya O dan formula pembagian tidak digunakan. Jangan menyimpulkan Menyalin formula chord ke doubling memberi slope yang salah.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-04E; Pemakai: B36-05B; bekal khas: Tangent slope.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Koordinat 2P</h3></summary>
<p><strong>Catatan:</strong> B36-05B — Koordinat 2P: contoh exact terikat pada B36-05B-EX; fokusnya Untuk P=Q pada titik affine, tangent slope memakai (3x_1²+a)/(2y_1) bila penyebut tidak nol. Batas kasus: Jika 2y_1=0, hasilnya O dan formula pembagian tidak digunakan. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Koordinat 2P.</p>
<h4>Poin bahasan</h4>
  <p>• Koordinat 2P; • keluaran data bab yang ditanyakan: two_P.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji koordinat 2P memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Koordinat 2P dan mengamati two_P.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, two_P terhitung [6, 3]. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Koordinat 2P. Data bab yang dirujuk: Contoh: For P=G=(5, 1), the tangent formula gives 2P=(6, 3) on E/F_17. Pemeriksaan eksak: Exact modular inverse of.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Koordinat 2P; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-05A; Pemakai: B36-05C; bekal: Koordinat 2P. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Doubling y=0 langsung ke O</h3></summary>
<p><strong>Catatan:</strong> B36-05C — Doubling y=0 langsung ke O: contoh exact terikat pada B36-05C-EX; fokusnya Untuk P=Q pada titik affine, tangent slope memakai (3x_1²+a)/(2y_1) bila penyebut tidak nol. Batas kasus: Jika 2y_1=0, hasilnya O dan formula pembagian tidak digunakan. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Doubling y=0 langsung ke O.</p>
<h4>Poin bahasan</h4>
  <p>• Doubling y=0 langsung ke O; • pada data bab, yang diperiksa ialah on_curve.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Doubling y=0 langsung ke O adalah subbab yang memeriksa doubling y=0 langsung ke O dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Doubling y=0 langsung ke O, relasi bab menghasilkan besaran on_curve yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: on_curve=ya, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan on_curve sendiri, dengan perhatian khusus pada Doubling y=0 langsung ke O. Data bab yang dirujuk: Contoh: For P=G=(5, 1), the tangent formula gives 2P=(6, 3) on E/F_17. Pemeriksaan eksak: Exact modular inverse of.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Doubling y=0 langsung ke O; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-05B; Pemakai: B36-05D; bekal: Doubling y=0 langsung ke O. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Substitusi modular</h3></summary>
<p><strong>Catatan:</strong> B36-05D — Substitusi modular: contoh exact terikat pada B36-05D-EX; fokusnya Untuk P=Q pada titik affine, tangent slope memakai (3x_1²+a)/(2y_1) bila penyebut tidak nol. Batas kasus: Jika 2y_1=0, hasilnya O dan formula pembagian tidak digunakan. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Substitusi modular.</p>
<h4>Poin bahasan</h4>
  <p>• Substitusi modular; • besaran yang diperiksa pada data bab: P.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: substitusi modular, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: P, dalam rangka Substitusi modular.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui P=[5, 1]. Latihan: peroleh kembali P dari data. Kunci: [5, 1]. Yang dibedakan di sini adalah Substitusi modular. Data bab yang dirujuk: Contoh: For P=G=(5, 1), the tangent formula gives 2P=(6, 3) on E/F_17. Pemeriksaan eksak: Exact modular inverse of.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Substitusi modular; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-05C; Pemakai: B36-05E; bekal: Substitusi modular. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan doubling</h3></summary>
<p><strong>Catatan:</strong> B36-05E — Pemeriksaan doubling: contoh exact terikat pada B36-05E-EX; fokusnya Untuk P=Q pada titik affine, tangent slope memakai (3x_1²+a)/(2y_1) bila penyebut tidak nol. Batas kasus: Jika 2y_1=0, hasilnya O dan formula pembagian tidak digunakan. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Pemeriksaan doubling.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan doubling; • besaran yang diperiksa pada data bab: two_P.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji pemeriksaan doubling memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: two_P, dalam rangka Pemeriksaan doubling.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui two_P, yang bernilai [6, 3]; latihan meminta pembaca memverifikasi angka itu dari data, kunci [6, 3]. Data bab yang dirujuk: Contoh: For P=G=(5, 1), the tangent formula gives 2P=(6, 3) on E/F_17. Pemeriksaan eksak: Exact modular inverse of.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pemeriksaan doubling: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-05D; Pemakai: B36-06A; bekal: Pemeriksaan doubling. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Hukum grup dan associativity</h2></summary>
<p><strong>Catatan:</strong> Titik kurva nonsingular dengan O dan hukum chord-tangent membentuk grup; associativity adalah teorema umum yang tidak dibuktikan oleh enumerasi finite toy. Batas bab: Bukti associativity umum [PERLU VERIFIKASI]; cek semua tuple pada satu kurva hanya bukti terbatas. Rujukan: R07-S05.</p>
<details>
<summary><h3>A. Aksioma grup</h3></summary>
<p><strong>Catatan:</strong> B36-06A — Aksioma grup: contoh exact terikat pada B36-06A-EX; fokusnya Titik kurva nonsingular dengan O dan hukum chord-tangent membentuk grup; associativity adalah teorema umum yang tidak dibuktikan oleh enumerasi finite toy. Batas kasus: Bukti associativity umum [PERLU VERIFIKASI]; cek semua tuple pada satu kurva hanya bukti terbatas. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Aksioma grup.</p>
<h4>Poin bahasan</h4>
  <p>• Aksioma grup; • besaran yang diperiksa pada data bab: equal.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Aksioma grup adalah subbab yang memeriksa aksioma grup dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Aksioma grup; besaran keluaran yang diamati ialah equal.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: On E/F_17, P=2G, Q=5G, R=7G: (P+Q)+R=(9, 1) and P+(Q+R)=(9, 1). Pemeriksaan eksak: Finite exact calculation for one triple; not a proof of general associativity. [Bukti lokal terikat teks: B36-06A-EX]. Latihan: pada data contoh di atas, apakah equal bernilai benar? Kunci: ya. Besaran kedua yang diperiksa pada bab ini ialah right, bernilai [9, 1] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [9, 1].</p>
<h4>Batas Cakupan</h4>
  <p>Bukti associativity umum; cek semua tuple pada satu kurva hanya bukti terbatas. Jangan menyimpulkan Closure dan invers saja tidak cukup untuk menyatakan grup tanpa associativity.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-05E; Pemakai: B36-06B; bekal khas: Aksioma grup.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Associativity sebagai theorem</h3></summary>
<p><strong>Catatan:</strong> B36-06B — Associativity sebagai theorem: contoh exact terikat pada B36-06B-EX; fokusnya Titik kurva nonsingular dengan O dan hukum chord-tangent membentuk grup; associativity adalah teorema umum yang tidak dibuktikan oleh enumerasi finite toy. Batas kasus: Bukti associativity umum [PERLU VERIFIKASI]; cek semua tuple pada satu kurva hanya bukti terbatas. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Associativity sebagai theorem.</p>
<h4>Poin bahasan</h4>
  <p>• Associativity sebagai theorem; • pada data bab, yang diperiksa ialah right.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji associativity sebagai theorem memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Associativity sebagai theorem; besaran keluaran yang diamati ialah right.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai right yang sah pada contoh bab: [9, 1]. Pembaca menghitungnya sebagai latihan (kunci [9, 1]) sambil menelaah Associativity sebagai theorem. Data bab yang dirujuk: Contoh: On E/F_17, P=2G, Q=5G, R=7G: (P+Q)+R=(9, 1) and P+(Q+R)=(9, 1). Pemeriksaan eksak: Finite exact calculation for one. Ciri latihan subbab ini terletak pada equal: data bab memberi ya; kunci yang dicocokkan ialah ya.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Associativity sebagai theorem; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-06A; Pemakai: B36-06C; bekal: Associativity sebagai theorem. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Closure pada contoh finite</h3></summary>
<p><strong>Catatan:</strong> B36-06C — Closure pada contoh finite: contoh exact terikat pada B36-06C-EX; fokusnya Titik kurva nonsingular dengan O dan hukum chord-tangent membentuk grup; associativity adalah teorema umum yang tidak dibuktikan oleh enumerasi finite toy. Batas kasus: Bukti associativity umum [PERLU VERIFIKASI]; cek semua tuple pada satu kurva hanya bukti terbatas. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Closure pada contoh finite.</p>
<h4>Poin bahasan</h4>
  <p>• Closure pada contoh finite; • keluaran data bab yang ditanyakan: equal.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini closure pada contoh finite diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Closure pada contoh finite, relasi bab menghasilkan besaran equal yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, equal terhitung ya. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Closure pada contoh finite. Data bab yang dirujuk: Contoh: On E/F_17, P=2G, Q=5G, R=7G: (P+Q)+R=(9, 1) and P+(Q+R)=(9, 1). Pemeriksaan eksak: Finite exact calculation for one. Tidak ditanyakan di tempat lain dalam pasangan ini: left pada data bab, yang nilainya [9, 1] (kunci [9, 1]).</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Closure pada contoh finite.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-06B; Pemakai: B36-06D; bekal: Closure pada contoh finite. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Identitas dan invers</h3></summary>
<p><strong>Catatan:</strong> B36-06D — Identitas dan invers: contoh exact terikat pada B36-06D-EX; fokusnya Titik kurva nonsingular dengan O dan hukum chord-tangent membentuk grup; associativity adalah teorema umum yang tidak dibuktikan oleh enumerasi finite toy. Batas kasus: Bukti associativity umum [PERLU VERIFIKASI]; cek semua tuple pada satu kurva hanya bukti terbatas. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Identitas dan invers.</p>
<h4>Poin bahasan</h4>
  <p>• Identitas dan invers; • besaran terhitung yang diamati: left.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji identitas dan invers memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Identitas dan invers, relasi bab diamati keluarannya melalui left.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: left=[9, 1], diperoleh dari contoh bersama bab. Pembaca diminta menurunkan left sendiri, dengan perhatian khusus pada Identitas dan invers. Data bab yang dirujuk: Contoh: On E/F_17, P=2G, Q=5G, R=7G: (P+Q)+R=(9, 1) and P+(Q+R)=(9, 1). Pemeriksaan eksak: Finite exact calculation for one. Terakhir, hitung pula equal dari data bab; hasilnya ya dan berfungsi sebagai kunci pembeda subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Identitas dan invers.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-06C; Pemakai: B36-06E; bekal: Identitas dan invers. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas enumerasi toy</h3></summary>
<p><strong>Catatan:</strong> B36-06E — Batas enumerasi toy: contoh exact terikat pada B36-06E-EX; fokusnya Titik kurva nonsingular dengan O dan hukum chord-tangent membentuk grup; associativity adalah teorema umum yang tidak dibuktikan oleh enumerasi finite toy. Batas kasus: Bukti associativity umum [PERLU VERIFIKASI]; cek semua tuple pada satu kurva hanya bukti terbatas. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas enumerasi toy.</p>
<h4>Poin bahasan</h4>
  <p>• Batas enumerasi toy; • besaran terhitung yang diamati: right.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas enumerasi toy; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Batas enumerasi toy; besaran keluaran yang diamati ialah right.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui right=[9, 1]. Latihan: peroleh kembali right dari data. Kunci: [9, 1]. Yang dibedakan di sini adalah Batas enumerasi toy. Data bab yang dirujuk: Contoh: On E/F_17, P=2G, Q=5G, R=7G: (P+Q)+R=(9, 1) and P+(Q+R)=(9, 1). Pemeriksaan eksak: Finite exact calculation for one. Pertanyaan khas penutup subbab ini menyangkut left, terhitung [9, 1] pada data bab — kunci: [9, 1].</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Batas enumerasi toy; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-06D; Pemakai: B36-07A; bekal: Batas enumerasi toy. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Scalar multiplication</h2></summary>
<p><strong>Catatan:</strong> Scalar multiplication kP didefinisikan sebagai penjumlahan berulang yang menggunakan hukum grup; double-and-add mempercepat perhitungan aritmetika. Batas bab: Identitas skalar bergantung pada group law yang sah; algoritma implementasi tidak diaudit. Rujukan: R07-S05.</p>
<details>
<summary><h3>A. Penjumlahan berulang</h3></summary>
<p><strong>Catatan:</strong> B36-07A — Penjumlahan berulang: contoh exact terikat pada B36-07A-EX; fokusnya Scalar multiplication kP didefinisikan sebagai penjumlahan berulang yang menggunakan hukum grup; double-and-add mempercepat perhitungan aritmetika. Batas kasus: Identitas skalar bergantung pada group law yang sah; algoritma implementasi tidak diaudit. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Penjumlahan berulang.</p>
<h4>Poin bahasan</h4>
  <p>• Penjumlahan berulang; • besaran yang diperiksa pada data bab: k.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan berulang adalah subbab yang memeriksa penjumlahan berulang dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Penjumlahan berulang; besaran keluaran yang diamati ialah k.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For k=5, repeated addition gives (9, 16), and the local double-and-add routine gives (9, 16). Pemeriksaan eksak: Two exact point-multiplication procedures are compared on the same toy curve. [Bukti lokal terikat teks: B36-07A-EX]. Latihan: pada data contoh di atas, tentukan nilai k. Kunci: 5. Besaran kedua yang diperiksa pada bab ini ialah repeated_addition, bernilai [9, 16] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [9, 16].</p>
<h4>Batas Cakupan</h4>
  <p>Identitas skalar bergantung pada group law yang sah; algoritma implementasi tidak diaudit. Jangan menyimpulkan kP bukan perkalian koordinat kx,ky di field.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-06E; Pemakai: B36-07B; bekal khas: Penjumlahan berulang.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Negatif scalar</h3></summary>
<p><strong>Catatan:</strong> B36-07B — Negatif scalar: contoh exact terikat pada B36-07B-EX; fokusnya Scalar multiplication kP didefinisikan sebagai penjumlahan berulang yang menggunakan hukum grup; double-and-add mempercepat perhitungan aritmetika. Batas kasus: Identitas skalar bergantung pada group law yang sah; algoritma implementasi tidak diaudit. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Negatif scalar.</p>
<h4>Poin bahasan</h4>
  <p>• Negatif scalar; • besaran terhitung yang diamati: repeated_addition.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji negatif scalar memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Negatif scalar dan mengamati repeated_addition.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan repeated_addition senilai [9, 16]; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Negatif scalar. Data bab yang dirujuk: Contoh: For k=5, repeated addition gives (9, 16), and the local double-and-add routine gives (9, 16). Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Negatif scalar; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-07A; Pemakai: B36-07C; bekal: Negatif scalar. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Double-and-add trace</h3></summary>
<p><strong>Catatan:</strong> B36-07C — Double-and-add trace: contoh exact terikat pada B36-07C-EX; fokusnya Scalar multiplication kP didefinisikan sebagai penjumlahan berulang yang menggunakan hukum grup; double-and-add mempercepat perhitungan aritmetika. Batas kasus: Identitas skalar bergantung pada group law yang sah; algoritma implementasi tidak diaudit. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Double-and-add trace.</p>
<h4>Poin bahasan</h4>
  <p>• Double-and-add trace; • pada data bab, yang diperiksa ialah double_and_add.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini double-and-add trace diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Double-and-add trace; besaran keluaran yang diamati ialah double_and_add.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai double_and_add yang sah pada contoh bab: [9, 16]. Pembaca menghitungnya sebagai latihan (kunci [9, 16]) sambil menelaah Double-and-add trace. Data bab yang dirujuk: Contoh: For k=5, repeated addition gives (9, 16), and the local double-and-add routine gives (9, 16). Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Double-and-add trace; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-07B; Pemakai: B36-07D; bekal: Double-and-add trace. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Distributivitas skalar</h3></summary>
<p><strong>Catatan:</strong> B36-07D — Distributivitas skalar: contoh exact terikat pada B36-07D-EX; fokusnya Scalar multiplication kP didefinisikan sebagai penjumlahan berulang yang menggunakan hukum grup; double-and-add mempercepat perhitungan aritmetika. Batas kasus: Identitas skalar bergantung pada group law yang sah; algoritma implementasi tidak diaudit. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Distributivitas skalar.</p>
<h4>Poin bahasan</h4>
  <p>• Distributivitas skalar; • keluaran data bab yang ditanyakan: equal.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji distributivitas skalar memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Distributivitas skalar dan mengamati equal.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, equal terhitung ya. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Distributivitas skalar. Data bab yang dirujuk: Contoh: For k=5, repeated addition gives (9, 16), and the local double-and-add routine gives (9, 16). Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Distributivitas skalar.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-07C; Pemakai: B36-07E; bekal: Distributivitas skalar. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Beda skalar dan koordinat</h3></summary>
<p><strong>Catatan:</strong> B36-07E — Beda skalar dan koordinat: contoh exact terikat pada B36-07E-EX; fokusnya Scalar multiplication kP didefinisikan sebagai penjumlahan berulang yang menggunakan hukum grup; double-and-add mempercepat perhitungan aritmetika. Batas kasus: Identitas skalar bergantung pada group law yang sah; algoritma implementasi tidak diaudit. Rujukan: R07-S05.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Beda skalar dan koordinat.</p>
<h4>Poin bahasan</h4>
  <p>• Beda skalar dan koordinat; • besaran terhitung yang diamati: k.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Beda skalar dan koordinat adalah subbab yang memeriksa beda skalar dan koordinat dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: k, dalam rangka Beda skalar dan koordinat.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: k=5, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan k sendiri, dengan perhatian khusus pada Beda skalar dan koordinat. Data bab yang dirujuk: Contoh: For k=5, repeated addition gives (9, 16), and the local double-and-add routine gives (9, 16). Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Beda skalar dan koordinat; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-07D; Pemakai: B36-08A; bekal: Beda skalar dan koordinat. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Order titik dan subgroup</h2></summary>
<p><strong>Catatan:</strong> Order P adalah bilangan positif terkecil r dengan rP=O bila order hingga; kelipatan P membentuk subgroup cyclic. Batas bab: Order toy tidak memberi parameter keamanan; subgroup validation dan cofactor tidak direduksi ke on-curve test. Rujukan: R07-S05, R07-S06.</p>
<details>
<summary><h3>A. Pemeriksaan rP=O</h3></summary>
<p><strong>Catatan:</strong> B36-08A — Pemeriksaan rP=O: contoh exact terikat pada B36-08A-EX; fokusnya Order P adalah bilangan positif terkecil r dengan rP=O bila order hingga; kelipatan P membentuk subgroup cyclic. Batas kasus: Order toy tidak memberi parameter keamanan; subgroup validation dan cofactor tidak direduksi ke on-curve test. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Pemeriksaan rP=O.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan rP=O; • besaran yang diperiksa pada data bab: candidate_order.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan rP=O adalah subbab yang memeriksa pemeriksaan rP=O dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Pemeriksaan rP=O; besaran keluaran yang diamati ialah candidate_order.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For G=(5, 1), the first positive multiple returning O is 19G; 18G is nonidentity. Pemeriksaan eksak: Finite repeated-multiple search on this toy subgroup; no security inference. [Bukti lokal terikat teks: B36-08A-EX]. Latihan: pada data contoh di atas, tentukan nilai candidate_order. Kunci: 19. Besaran kedua yang diperiksa pada bab ini ialah previous_multiple_nonidentity, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Order toy tidak memberi parameter keamanan; subgroup validation dan cofactor tidak direduksi ke on-curve test. Jangan menyimpulkan Titik di kurva tidak otomatis berada pada subgroup yang diinginkan.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-07E; Pemakai: B36-08B; bekal khas: Pemeriksaan rP=O.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Kelipatan sebagai subgroup</h3></summary>
<p><strong>Catatan:</strong> B36-08B — Kelipatan sebagai subgroup: contoh exact terikat pada B36-08B-EX; fokusnya Order P adalah bilangan positif terkecil r dengan rP=O bila order hingga; kelipatan P membentuk subgroup cyclic. Batas kasus: Order toy tidak memberi parameter keamanan; subgroup validation dan cofactor tidak direduksi ke on-curve test. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Kelipatan sebagai subgroup.</p>
<h4>Poin bahasan</h4>
  <p>• Kelipatan sebagai subgroup; • besaran terhitung yang diamati: previous_multiple_nonidentity.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kelipatan sebagai subgroup adalah subbab yang memeriksa kelipatan sebagai subgroup dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Kelipatan sebagai subgroup dan mengamati previous_multiple_nonidentity.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: previous_multiple_nonidentity. Pada contoh bab nilainya ya — hitunglah sebagai latihan, kunci ya. Data bab yang dirujuk: Contoh: For G=(5, 1), the first positive multiple returning O is 19G; 18G is nonidentity. Pemeriksaan eksak: Finite.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Kelipatan sebagai subgroup; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-08A; Pemakai: B36-08C; bekal: Kelipatan sebagai subgroup. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Order generator</h3></summary>
<p><strong>Catatan:</strong> B36-08C — Order generator: contoh exact terikat pada B36-08C-EX; fokusnya Order P adalah bilangan positif terkecil r dengan rP=O bila order hingga; kelipatan P membentuk subgroup cyclic. Batas kasus: Order toy tidak memberi parameter keamanan; subgroup validation dan cofactor tidak direduksi ke on-curve test. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Order generator.</p>
<h4>Poin bahasan</h4>
  <p>• Order generator; • pada data bab, yang diperiksa ialah subgroup_size.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini order generator diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Order generator dan mengamati subgroup_size.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan subgroup_size senilai 19; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Order generator. Data bab yang dirujuk: Contoh: For G=(5, 1), the first positive multiple returning O is 19G; 18G is nonidentity. Pemeriksaan eksak: Finite.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Order generator; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-08B; Pemakai: B36-08D; bekal: Order generator. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Cofactor sebagai istilah</h3></summary>
<p><strong>Catatan:</strong> B36-08D — Cofactor sebagai istilah: contoh exact terikat pada B36-08D-EX; fokusnya Order P adalah bilangan positif terkecil r dengan rP=O bila order hingga; kelipatan P membentuk subgroup cyclic. Batas kasus: Order toy tidak memberi parameter keamanan; subgroup validation dan cofactor tidak direduksi ke on-curve test. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Cofactor sebagai istilah.</p>
<h4>Poin bahasan</h4>
  <p>• Cofactor sebagai istilah; • besaran terhitung yang diamati: candidate_order.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini cofactor sebagai istilah diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Cofactor sebagai istilah, relasi bab menghasilkan besaran candidate_order yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai candidate_order yang sah pada contoh bab: 19. Pembaca menghitungnya sebagai latihan (kunci 19) sambil menelaah Cofactor sebagai istilah. Data bab yang dirujuk: Contoh: For G=(5, 1), the first positive multiple returning O is 19G; 18G is nonidentity. Pemeriksaan eksak: Finite.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Cofactor sebagai istilah: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-08C; Pemakai: B36-08E; bekal: Cofactor sebagai istilah. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas on-curve check</h3></summary>
<p><strong>Catatan:</strong> B36-08E — Batas on-curve check: contoh exact terikat pada B36-08E-EX; fokusnya Order P adalah bilangan positif terkecil r dengan rP=O bila order hingga; kelipatan P membentuk subgroup cyclic. Batas kasus: Order toy tidak memberi parameter keamanan; subgroup validation dan cofactor tidak direduksi ke on-curve test. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas on-curve check.</p>
<h4>Poin bahasan</h4>
  <p>• Batas on-curve check; • keluaran data bab yang ditanyakan: previous_multiple_nonidentity.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini batas on-curve check diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: previous_multiple_nonidentity, dalam rangka Batas on-curve check.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, previous_multiple_nonidentity terhitung ya. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Batas on-curve check. Data bab yang dirujuk: Contoh: For G=(5, 1), the first positive multiple returning O is 19G; 18G is nonidentity. Pemeriksaan eksak: Finite.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Batas on-curve check.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-08D; Pemakai: B36-09A; bekal: Batas on-curve check. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Elliptic-curve discrete logarithm</h2></summary>
<p><strong>Catatan:</strong> ECDLP meminta skalar k dari titik P dan Q=kP; kesulitan asumsi ini menjadi konteks skema EC, bukan konsekuensi dari operasi grup saja. Batas bab: Tidak ada klaim estimasi keamanan, parameter curve atau kekerasan universal. Rujukan: R07-S05, R07-S06.</p>
<details>
<summary><h3>A. Input generator dan target</h3></summary>
<p><strong>Catatan:</strong> B36-09A — Input generator dan target: contoh exact terikat pada B36-09A-EX; fokusnya ECDLP meminta skalar k dari titik P dan Q=kP; kesulitan asumsi ini menjadi konteks skema EC, bukan konsekuensi dari operasi grup saja. Batas kasus: Tidak ada klaim estimasi keamanan, parameter curve atau kekerasan universal. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Input generator dan target.</p>
<h4>Poin bahasan</h4>
  <p>• Input generator dan target; • besaran yang diperiksa pada data bab: candidate_verified.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Input generator dan target adalah subbab yang memeriksa input generator dan target dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Input generator dan target; besaran keluaran yang diamati ialah candidate_verified.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: With Q=7G=(0, 6), exhaustive search over residues modulo 19 returns k=[7]. Pemeriksaan eksak: Enumerate the 19 scalar residues and check each point multiple; this is not hardness evidence. [Bukti lokal terikat teks: B36-09A-EX]. Latihan: pada data contoh di atas, apakah candidate_verified bernilai benar? Kunci: ya. Besaran kedua yang diperiksa pada bab ini ialah discrete_log_candidates_mod_19, bernilai [7] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [7].</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada klaim estimasi keamanan, parameter curve atau kekerasan universal. Jangan menyimpulkan Dapat menghitung k pada group toy bukan bukti problem sulit pada group besar.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-08E; Pemakai: B36-09B; bekal khas: Input generator dan target.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Keunikan modulo order</h3></summary>
<p><strong>Catatan:</strong> B36-09B — Keunikan modulo order: contoh exact terikat pada B36-09B-EX; fokusnya ECDLP meminta skalar k dari titik P dan Q=kP; kesulitan asumsi ini menjadi konteks skema EC, bukan konsekuensi dari operasi grup saja. Batas kasus: Tidak ada klaim estimasi keamanan, parameter curve atau kekerasan universal. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Keunikan modulo order.</p>
<h4>Poin bahasan</h4>
  <p>• Keunikan modulo order; • besaran yang diperiksa pada data bab: discrete_log_candidates_mod_19.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Keunikan modulo order adalah subbab yang memeriksa keunikan modulo order dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: discrete_log_candidates_mod_19, dalam rangka Keunikan modulo order.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan discrete_log_candidates_mod_19 pada data contoh bab. Kunci: [7]. Penekanannya terletak pada Keunikan modulo order, bukan pada penggantian data. Data bab yang dirujuk: Contoh: With Q=7G=(0, 6), exhaustive search over residues modulo 19 returns k=[7]. Pemeriksaan eksak: Enumerate the 19 scalar.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Keunikan modulo order: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-09A; Pemakai: B36-09C; bekal: Keunikan modulo order. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Pemeriksaan kandidat k</h3></summary>
<p><strong>Catatan:</strong> B36-09C — Pemeriksaan kandidat k: contoh exact terikat pada B36-09C-EX; fokusnya ECDLP meminta skalar k dari titik P dan Q=kP; kesulitan asumsi ini menjadi konteks skema EC, bukan konsekuensi dari operasi grup saja. Batas kasus: Tidak ada klaim estimasi keamanan, parameter curve atau kekerasan universal. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pemeriksaan kandidat k.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan kandidat k; • keluaran data bab yang ditanyakan: candidate_verified.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemeriksaan kandidat k diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: candidate_verified, dalam rangka Pemeriksaan kandidat k.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: candidate_verified. Pada contoh bab nilainya ya — hitunglah sebagai latihan, kunci ya. Data bab yang dirujuk: Contoh: With Q=7G=(0, 6), exhaustive search over residues modulo 19 returns k=[7]. Pemeriksaan eksak: Enumerate the 19 scalar.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pemeriksaan kandidat k: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-09B; Pemakai: B36-09D; bekal: Pemeriksaan kandidat k. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Toy discrete log</h3></summary>
<p><strong>Catatan:</strong> B36-09D — Toy discrete log: contoh exact terikat pada B36-09D-EX; fokusnya ECDLP meminta skalar k dari titik P dan Q=kP; kesulitan asumsi ini menjadi konteks skema EC, bukan konsekuensi dari operasi grup saja. Batas kasus: Tidak ada klaim estimasi keamanan, parameter curve atau kekerasan universal. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Toy discrete log.</p>
<h4>Poin bahasan</h4>
  <p>• Toy discrete log; • keluaran data bab yang ditanyakan: target.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah toy discrete log; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Toy discrete log; besaran keluaran yang diamati ialah target.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan target senilai [0, 6]; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Toy discrete log. Data bab yang dirujuk: Contoh: With Q=7G=(0, 6), exhaustive search over residues modulo 19 returns k=[7]. Pemeriksaan eksak: Enumerate the 19 scalar.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Toy discrete log; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-09C; Pemakai: B36-09E; bekal: Toy discrete log. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas klaim hardness</h3></summary>
<p><strong>Catatan:</strong> B36-09E — Batas klaim hardness: contoh exact terikat pada B36-09E-EX; fokusnya ECDLP meminta skalar k dari titik P dan Q=kP; kesulitan asumsi ini menjadi konteks skema EC, bukan konsekuensi dari operasi grup saja. Batas kasus: Tidak ada klaim estimasi keamanan, parameter curve atau kekerasan universal. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas klaim hardness.</p>
<h4>Poin bahasan</h4>
  <p>• Batas klaim hardness; • keluaran data bab yang ditanyakan: discrete_log_candidates_mod_19.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas klaim hardness memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas klaim hardness dan mengamati discrete_log_candidates_mod_19.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai discrete_log_candidates_mod_19 yang sah pada contoh bab: [7]. Pembaca menghitungnya sebagai latihan (kunci [7]) sambil menelaah Batas klaim hardness. Data bab yang dirujuk: Contoh: With Q=7G=(0, 6), exhaustive search over residues modulo 19 returns k=[7]. Pemeriksaan eksak: Enumerate the 19 scalar.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Batas klaim hardness: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-09D; Pemakai: B36-10A; bekal: Batas klaim hardness. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pertukaran kunci ECDH</h2></summary>
<p><strong>Catatan:</strong> Dengan A=aG dan B=bG, kedua pihak menghitung aB=bA=abG pada subgroup yang sama. Batas bab: ECDH menghasilkan shared point/value, bukan autentikasi lawan bicara. Rujukan: R07-S06.</p>
<details>
<summary><h3>A. Kunci publik A</h3></summary>
<p><strong>Catatan:</strong> B36-10A — Kunci publik A: contoh exact terikat pada B36-10A-EX; fokusnya Dengan A=aG dan B=bG, kedua pihak menghitung aB=bA=abG pada subgroup yang sama. Batas kasus: ECDH menghasilkan shared point/value, bukan autentikasi lawan bicara. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kunci publik A.</p>
<h4>Poin bahasan</h4>
  <p>• Kunci publik A; • besaran yang diperiksa pada data bab: a.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kunci publik A adalah subbab yang memeriksa kunci publik A dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Kunci publik A; besaran keluaran yang diamati ialah a.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: a=4, b=15, A=aG=(3, 1), B=bG=(3, 16); aB=(10, 6), bA=(10, 6). Pemeriksaan eksak: Exact point arithmetic on the stated toy curve and subgroup. [Bukti lokal terikat teks: B36-10A-EX]. Latihan: pada data contoh di atas, tentukan nilai a. Kunci: 4. Besaran kedua yang diperiksa pada bab ini ialah b, bernilai 15 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 15.</p>
<h4>Batas Cakupan</h4>
  <p>ECDH menghasilkan shared point/value, bukan autentikasi lawan bicara. Jangan menyimpulkan Persamaan sama tidak mencegah man-in-the-middle tanpa protokol autentikasi.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-09E; Pemakai: B36-10B; bekal khas: Kunci publik A.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Kunci publik B</h3></summary>
<p><strong>Catatan:</strong> B36-10B — Kunci publik B: contoh exact terikat pada B36-10B-EX; fokusnya Dengan A=aG dan B=bG, kedua pihak menghitung aB=bA=abG pada subgroup yang sama. Batas kasus: ECDH menghasilkan shared point/value, bukan autentikasi lawan bicara. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Kunci publik B.</p>
<h4>Poin bahasan</h4>
  <p>• Kunci publik B; • keluaran data bab yang ditanyakan: b.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini kunci publik B diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: b, dalam rangka Kunci publik B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran b pada data bab adalah 15. Hitung sebagai latihan dan cocokkan dengan kunci 15; subbab ini membacanya dari sudut Kunci publik B. Data bab yang dirujuk: Contoh: a=4, b=15, A=aG=(3, 1), B=bG=(3, 16); aB=(10, 6), bA=(10, 6). Pemeriksaan eksak: Exact point arithmetic on the.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Kunci publik B; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-10A; Pemakai: B36-10C; bekal: Kunci publik B. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Kesamaan shared point</h3></summary>
<p><strong>Catatan:</strong> B36-10C — Kesamaan shared point: contoh exact terikat pada B36-10C-EX; fokusnya Dengan A=aG dan B=bG, kedua pihak menghitung aB=bA=abG pada subgroup yang sama. Batas kasus: ECDH menghasilkan shared point/value, bukan autentikasi lawan bicara. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Kesamaan shared point.</p>
<h4>Poin bahasan</h4>
  <p>• Kesamaan shared point; • keluaran data bab yang ditanyakan: A.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: kesamaan shared point, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Kesamaan shared point, relasi bab menghasilkan besaran A yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan A pada data contoh bab. Kunci: [3, 1]. Penekanannya terletak pada Kesamaan shared point, bukan pada penggantian data. Data bab yang dirujuk: Contoh: a=4, b=15, A=aG=(3, 1), B=bG=(3, 16); aB=(10, 6), bA=(10, 6). Pemeriksaan eksak: Exact point arithmetic on the.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Kesamaan shared point: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-10B; Pemakai: B36-10D; bekal: Kesamaan shared point. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Fresh scalar sebagai syarat protokol</h3></summary>
<p><strong>Catatan:</strong> B36-10D — Fresh scalar sebagai syarat protokol: contoh exact terikat pada B36-10D-EX; fokusnya Dengan A=aG dan B=bG, kedua pihak menghitung aB=bA=abG pada subgroup yang sama. Batas kasus: ECDH menghasilkan shared point/value, bukan autentikasi lawan bicara. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Fresh scalar sebagai syarat protokol.</p>
<h4>Poin bahasan</h4>
  <p>• Fresh scalar sebagai syarat protokol; • keluaran data bab yang ditanyakan: B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah fresh scalar sebagai syarat protokol; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Fresh scalar sebagai syarat protokol, relasi bab diamati keluarannya melalui B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: B. Pada contoh bab nilainya [3, 16] — hitunglah sebagai latihan, kunci [3, 16]. Data bab yang dirujuk: Contoh: a=4, b=15, A=aG=(3, 1), B=bG=(3, 16); aB=(10, 6), bA=(10, 6). Pemeriksaan eksak: Exact point arithmetic on the.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Fresh scalar sebagai syarat protokol; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-10C; Pemakai: B36-10E; bekal: Fresh scalar sebagai syarat protokol. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas autentikasi</h3></summary>
<p><strong>Catatan:</strong> B36-10E — Batas autentikasi: contoh exact terikat pada B36-10E-EX; fokusnya Dengan A=aG dan B=bG, kedua pihak menghitung aB=bA=abG pada subgroup yang sama. Batas kasus: ECDH menghasilkan shared point/value, bukan autentikasi lawan bicara. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas autentikasi.</p>
<h4>Poin bahasan</h4>
  <p>• Batas autentikasi; • pada data bab, yang diperiksa ialah aB.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas autentikasi; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Batas autentikasi, relasi bab diamati keluarannya melalui aB.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan aB senilai [10, 6]; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Batas autentikasi. Data bab yang dirujuk: Contoh: a=4, b=15, A=aG=(3, 1), B=bG=(3, 16); aB=(10, 6), bA=(10, 6). Pemeriksaan eksak: Exact point arithmetic on the.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Batas autentikasi: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-10D; Pemakai: B36-11A; bekal: Batas autentikasi. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Shared secret dan KDF</h2></summary>
<p><strong>Catatan:</strong> Dokumentasi pyca menganjurkan KDF untuk memproses output exchange menjadi material kunci dan memisahkan key agreement dari key use. Batas bab: KDF dan parameter tidak dieksekusi atau direkomendasikan sebagai konfigurasi produksi. Rujukan: R07-S06.</p>
<details>
<summary><h3>A. Output exchange</h3></summary>
<p><strong>Catatan:</strong> B36-11A — Output exchange: contoh exact terikat pada B36-11A-EX; fokusnya Dokumentasi pyca menganjurkan KDF untuk memproses output exchange menjadi material kunci dan memisahkan key agreement dari key use. Batas kasus: KDF dan parameter tidak dieksekusi atau direkomendasikan sebagai konfigurasi produksi. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung titik publik A=aG dan B=bG serta memeriksa kesamaan titik aB=bA pada grup lokal E(F_17) yang dinyatakan . dalam lingkup Output exchange.</p>
<h4>Poin bahasan</h4>
  <p>• Output exchange; • besaran yang diperiksa pada data bab: hasil pemeriksaan contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Output exchange adalah subbab yang memeriksa output exchange dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Output exchange; besaran keluaran yang diamati ialah hasil pemeriksaan contoh.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada kurva lokal E/F_17 dengan G=(5,1), a=6 dan b=18; A=6G=(16,13), B=18G=(5,16), serta aB=6B=18A=(16,4). Metode: penjumlahan dan pergandaan titik modulo 17; KDF tidak dijalankan [DERIVASI LOKAL: B36-11A-EX] . Latihan: ubah satu skalar dalam subgrup lalu bandingkan kembali aB dengan bA. Latihan: nyatakan kembali hasil pemeriksaan contoh dengan kata-kata sendiri dan sebutkan satu syarat yang membuatnya sah. Kunci: hasil harus sama dengan contoh, dengan syarat domain yang dinyatakan pada Definisi subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Hasil numerik hanya berlaku pada grup toy dan operand yang dicantumkan. Contoh ini tidak membuktikan autentikasi, keamanan protokol, atau kebenaran KDF; klaim di luar sumber tetap .</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: —; bekal khas: Output exchange.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Peran KDF</h3></summary>
<p><strong>Catatan:</strong> B36-11B — Peran KDF: contoh exact terikat pada B36-11B-EX; fokusnya Dokumentasi pyca menganjurkan KDF untuk memproses output exchange menjadi material kunci dan memisahkan key agreement dari key use. Batas kasus: KDF dan parameter tidak dieksekusi atau direkomendasikan sebagai konfigurasi produksi. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan titik hasil pertukaran dari material kunci yang dibentuk oleh KDF dengan konteks yang dinyatakan . dalam lingkup Peran KDF.</p>
<h4>Poin bahasan</h4>
  <p>• Peran KDF; • keluaran data bab yang ditanyakan: hasil contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Peran KDF adalah subbab yang memeriksa peran KDF dengan notasi bab yang ditetapkan pada subbab pertama. Peran KDF pada subbab ini: mengubah titik hasil pertukaran menjadi kunci simetris; memakai koordinat titik secara mentah tanpa KDF bukanlah prosedur yang dibahas.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Peran KDF, relasi bab diamati keluarannya melalui hasil contoh.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, hasil pemeriksaan contoh bernilai sesuai contoh bab. Sebagai latihan, hitunglah hasil pemeriksaan contoh dari data itu; kunci sesuai contoh bab. Fokusnya ialah Peran KDF. Data bab yang dirujuk: Pada kurva lokal E/F_17 dengan G=(5,1), a=6 dan b=18; A=6G=(16,13), B=18G=(5,16), serta aB=6B=18A=(16,4). Metode: penjumlahan dan pergandaan titik.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Peran KDF.</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: —; bekal: Peran KDF. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Context separation</h3></summary>
<p><strong>Catatan:</strong> B36-11C — Context separation: contoh exact terikat pada B36-11C-EX; fokusnya Dokumentasi pyca menganjurkan KDF untuk memproses output exchange menjadi material kunci dan memisahkan key agreement dari key use. Batas kasus: KDF dan parameter tidak dieksekusi atau direkomendasikan sebagai konfigurasi produksi. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menjelaskan mengapa konteks protokol merupakan masukan terpisah ketika hasil pertukaran diproses menjadi material kunci . dalam lingkup Context separation.</p>
<h4>Poin bahasan</h4>
  <p>• Context separation; • besaran yang diperiksa pada data bab: hasil contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: context separation, dibaca dengan notasi bab pada subbab pertama. Pemisahan konteks berarti label konteks yang berbeda pada masukan fungsi turunan menghasilkan kunci yang berbeda walaupun titik bersama yang dipakai sama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Context separation; besaran keluaran yang diamati ialah hasil contoh.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran hasil pemeriksaan contoh pada data bab adalah sesuai contoh bab. Hitung sebagai latihan dan cocokkan dengan kunci sesuai contoh bab; subbab ini membacanya dari sudut Context separation. Data bab yang dirujuk: Pada kurva lokal E/F_17 dengan G=(5,1), a=6 dan b=18; A=6G=(16,13), B=18G=(5,16), serta aB=6B=18A=(16,4). Metode: penjumlahan dan pergandaan titik.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Context separation.</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: —; bekal: Context separation. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Pemisahan key agreement dan encryption</h3></summary>
<p><strong>Catatan:</strong> B36-11D — Pemisahan key agreement dan encryption: contoh exact terikat pada B36-11D-EX; fokusnya Dokumentasi pyca menganjurkan KDF untuk memproses output exchange menjadi material kunci dan memisahkan key agreement dari key use. Batas kasus: KDF dan parameter tidak dieksekusi atau direkomendasikan sebagai konfigurasi produksi. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan hasil kesepakatan kunci dari ciphertext yang dihasilkan oleh skema enkripsi . dalam lingkup Pemisahan key agreement dan encryption.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan key agreement dan encryption; • keluaran data bab yang ditanyakan: hasil contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemisahan key agreement dan encryption diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama. Key agreement hanya menyepakati rahasia bersama; mengenkripsi pesan memerlukan skema enkripsi terpisah yang dijalankan sesudah penyaluran kunci.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Pemisahan key agreement dan encryption, relasi bab menghasilkan besaran hasil contoh yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan hasil pemeriksaan contoh pada data contoh bab. Kunci: sesuai contoh bab. Penekanannya terletak pada Pemisahan key agreement dan encryption, bukan pada penggantian data. Data bab yang dirujuk: Pada kurva lokal E/F_17 dengan G=(5,1), a=6 dan b=18; A=6G=(16,13), B=18G=(5,16), serta aB=6B=18A=(16,4). Metode: penjumlahan dan pergandaan titik.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Pemisahan key agreement dan encryption.</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: —; bekal: Pemisahan key agreement dan encryption. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas panduan engineering</h3></summary>
<p><strong>Catatan:</strong> B36-11E — Batas panduan engineering: contoh exact terikat pada B36-11E-EX; fokusnya Dokumentasi pyca menganjurkan KDF untuk memproses output exchange menjadi material kunci dan memisahkan key agreement dari key use. Batas kasus: KDF dan parameter tidak dieksekusi atau direkomendasikan sebagai konfigurasi produksi. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membatasi simpulan perhitungan ECDH pada titik bersama lokal dan membedakan fakta aljabar dari panduan implementasi . dalam lingkup Batas panduan engineering.</p>
<h4>Poin bahasan</h4>
  <p>• Batas panduan engineering; • keluaran data bab yang ditanyakan: hasil contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas panduan engineering; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: hasil contoh, dalam rangka Batas panduan engineering.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: hasil pemeriksaan contoh. Pada contoh bab nilainya sesuai contoh bab — hitunglah sebagai latihan, kunci sesuai contoh bab. Data bab yang dirujuk: Pada kurva lokal E/F_17 dengan G=(5,1), a=6 dan b=18; A=6G=(16,13), B=18G=(5,16), serta aB=6B=18A=(16,4). Metode: penjumlahan dan pergandaan titik.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas panduan engineering dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: —; bekal: Batas panduan engineering. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Autentikasi dan batas ECDH</h2></summary>
<p><strong>Catatan:</strong> ECDH tanpa autentikasi tidak mengikat public point yang diterima ke identitas peer; key confirmation dan protokol memerlukan langkah tambahan. Batas bab: Analisis handshake jaringan dan sertifikat berada di luar batas aljabar buku. Rujukan: R07-S06.</p>
<details>
<summary><h3>A. Pihak yang memiliki scalar</h3></summary>
<p><strong>Catatan:</strong> B36-12A — Pihak yang memiliki scalar: contoh exact terikat pada B36-12A-EX; fokusnya ECDH tanpa autentikasi tidak mengikat public point yang diterima ke identitas peer; key confirmation dan protokol memerlukan langkah tambahan. Batas kasus: Analisis handshake jaringan dan sertifikat berada di luar batas aljabar buku. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Pihak yang memiliki scalar.</p>
<h4>Poin bahasan</h4>
  <p>• Pihak yang memiliki scalar; • besaran yang diperiksa pada data bab: unauthenticated_ECDH_authenticates_peer.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pihak yang memiliki scalar adalah subbab yang memeriksa pihak yang memiliki scalar dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Pihak yang memiliki scalar; besaran keluaran yang diamati ialah unauthenticated_ECDH_authenticates_peer.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Protocol boundary: without authenticated binding of public points to identities, the ECDH equation alone does not establish who supplied a point. Pemeriksaan eksak: Scope distinction stated in the read engineering notes ; no handshake or attack is executed. [Bukti lokal terikat teks: B36-12A-EX]. Latihan: pada data contoh di atas, apakah unauthenticated_ECDH_authenticates_peer bernilai benar? Kunci: tidak. Besaran kedua yang diperiksa pada bab ini ialah public_point_identity_binding_present, bernilai tidak pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci tidak.</p>
<h4>Batas Cakupan</h4>
  <p>Analisis handshake jaringan dan sertifikat berada di luar batas aljabar buku. Jangan menyimpulkan Ephemeral scalar sendiri tidak membuktikan forward secrecy pada seluruh sistem.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-11E; Pemakai: B36-12B; bekal khas: Pihak yang memiliki scalar.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Binding identitas dan public point</h3></summary>
<p><strong>Catatan:</strong> B36-12B — Binding identitas dan public point: contoh exact terikat pada B36-12B-EX; fokusnya ECDH tanpa autentikasi tidak mengikat public point yang diterima ke identitas peer; key confirmation dan protokol memerlukan langkah tambahan. Batas kasus: Analisis handshake jaringan dan sertifikat berada di luar batas aljabar buku. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Binding identitas dan public point.</p>
<h4>Poin bahasan</h4>
  <p>• Binding identitas dan public point; • besaran terhitung yang diamati: public_point_identity_binding_present.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Binding identitas dan public point adalah subbab yang memeriksa binding identitas dan public point dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Binding identitas dan public point; besaran keluaran yang diamati ialah public_point_identity_binding_present.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui public_point_identity_binding_present, yang bernilai tidak; latihan meminta pembaca memverifikasi angka itu dari data, kunci tidak. Data bab yang dirujuk: Contoh: Protocol boundary: without authenticated binding of public points to identities, the ECDH equation alone does not establish.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Binding identitas dan public point; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-12A; Pemakai: B36-12C; bekal: Binding identitas dan public point. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. MITM sebagai batas model</h3></summary>
<p><strong>Catatan:</strong> B36-12C — MITM sebagai batas model: contoh exact terikat pada B36-12C-EX; fokusnya ECDH tanpa autentikasi tidak mengikat public point yang diterima ke identitas peer; key confirmation dan protokol memerlukan langkah tambahan. Batas kasus: Analisis handshake jaringan dan sertifikat berada di luar batas aljabar buku. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup MITM sebagai batas model.</p>
<h4>Poin bahasan</h4>
  <p>• MITM sebagai batas model; • besaran terhitung yang diamati: unauthenticated_ECDH_authenticates_peer.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini mITM sebagai batas model diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada MITM sebagai batas model dan mengamati unauthenticated_ECDH_authenticates_peer.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, unauthenticated_ECDH_authenticates_peer bernilai tidak. Sebagai latihan, hitunglah unauthenticated_ECDH_authenticates_peer dari data itu; kunci tidak. Fokusnya ialah MITM sebagai batas model. Data bab yang dirujuk: Contoh: Protocol boundary: without authenticated binding of public points to identities, the ECDH equation alone does not establish.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus MITM sebagai batas model: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-12B; Pemakai: B36-12D; bekal: MITM sebagai batas model. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Ephemeral versus static key</h3></summary>
<p><strong>Catatan:</strong> B36-12D — Ephemeral versus static key: contoh exact terikat pada B36-12D-EX; fokusnya ECDH tanpa autentikasi tidak mengikat public point yang diterima ke identitas peer; key confirmation dan protokol memerlukan langkah tambahan. Batas kasus: Analisis handshake jaringan dan sertifikat berada di luar batas aljabar buku. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Ephemeral versus static key.</p>
<h4>Poin bahasan</h4>
  <p>• Ephemeral versus static key; • besaran terhitung yang diamati: public_point_identity_binding_present.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini ephemeral versus static key diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Ephemeral versus static key, relasi bab diamati keluarannya melalui public_point_identity_binding_present.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran public_point_identity_binding_present pada data bab adalah tidak. Hitung sebagai latihan dan cocokkan dengan kunci tidak; subbab ini membacanya dari sudut Ephemeral versus static key. Data bab yang dirujuk: Contoh: Protocol boundary: without authenticated binding of public points to identities, the ECDH equation alone does not establish.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Ephemeral versus static key; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-12C; Pemakai: B36-12E; bekal: Ephemeral versus static key. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Syarat forward-secrecy claim</h3></summary>
<p><strong>Catatan:</strong> B36-12E — Syarat forward-secrecy claim: contoh exact terikat pada B36-12E-EX; fokusnya ECDH tanpa autentikasi tidak mengikat public point yang diterima ke identitas peer; key confirmation dan protokol memerlukan langkah tambahan. Batas kasus: Analisis handshake jaringan dan sertifikat berada di luar batas aljabar buku. Rujukan: R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Syarat forward-secrecy claim.</p>
<h4>Poin bahasan</h4>
  <p>• Syarat forward-secrecy claim; • besaran yang diperiksa pada data bab: unauthenticated_ECDH_authenticates_peer.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Syarat forward-secrecy claim adalah subbab yang memeriksa syarat forward-secrecy claim dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Syarat forward-secrecy claim, relasi bab diamati keluarannya melalui unauthenticated_ECDH_authenticates_peer.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan unauthenticated_ECDH_authenticates_peer pada data contoh bab. Kunci: tidak. Penekanannya terletak pada Syarat forward-secrecy claim, bukan pada penggantian data. Data bab yang dirujuk: Contoh: Protocol boundary: without authenticated binding of public points to identities, the ECDH equation alone does not establish.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Syarat forward-secrecy claim; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-12D; Pemakai: B36-13A; bekal: Syarat forward-secrecy claim. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: ECDSA sebagai model signature</h2></summary>
<p><strong>Catatan:</strong> Model ECDSA memakai subgroup order n, private scalar d, nonce k, r dari koordinat kG dan s=k^{-1}(z+rd) mod n. Batas bab: Rumus toy mengasumsikan invers ada dan r,s nonzero; standar lengkap/RFC6979 tidak dibaca penuh. Rujukan: R07-S06, R07-S16.</p>
<details>
<summary><h3>A. Public point Q</h3></summary>
<p><strong>Catatan:</strong> B36-13A — Public point Q: contoh exact terikat pada B36-13A-EX; fokusnya Model ECDSA memakai subgroup order n, private scalar d, nonce k, r dari koordinat kG dan s=k^{-1}(z+rd) mod n. Batas kasus: Rumus toy mengasumsikan invers ada dan r,s nonzero; standar lengkap/RFC6979 tidak dibaca penuh. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Public point Q.</p>
<h4>Poin bahasan</h4>
  <p>• Public point Q; • besaran yang diperiksa pada data bab: d.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Public point Q adalah subbab yang memeriksa public point Q dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Public point Q; besaran keluaran yang diamati ialah d.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toy ECDSA over order 19: d=7, z=15, k=1, R=(5, 1), r=5, s=12; both components are nonzero residues below n. Pemeriksaan eksak: Exact modular inverse and curve arithmetic; this is an educational signature model only. [Bukti lokal terikat teks: B36-13A-EX]. Latihan: pada data contoh di atas, tentukan nilai d. Kunci: 7. Besaran kedua yang diperiksa pada bab ini ialah z, bernilai 15 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 15.</p>
<h4>Batas Cakupan</h4>
  <p>Rumus toy mengasumsikan invers ada dan r,s nonzero; standar lengkap/RFC6979 tidak dibaca penuh. Jangan menyimpulkan ECDSA bukan ECDH dan bukan tanda tangan RSA dengan nama kurva.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-12E; Pemakai: B36-13B; bekal khas: Public point Q.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Representative z</h3></summary>
<p><strong>Catatan:</strong> B36-13B — Representative z: contoh exact terikat pada B36-13B-EX; fokusnya Model ECDSA memakai subgroup order n, private scalar d, nonce k, r dari koordinat kG dan s=k^{-1}(z+rd) mod n. Batas kasus: Rumus toy mengasumsikan invers ada dan r,s nonzero; standar lengkap/RFC6979 tidak dibaca penuh. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Representative z.</p>
<h4>Poin bahasan</h4>
  <p>• Representative z; • besaran terhitung yang diamati: z.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji representative z memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: z, dalam rangka Representative z.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui z=15. Latihan: peroleh kembali z dari data. Kunci: 15. Yang dibedakan di sini adalah Representative z. Data bab yang dirujuk: Contoh: Toy ECDSA over order 19: d=7, z=15, k=1, R=(5, 1), r=5, s=12; both components are nonzero residues. Terakhir, hitung pula r_in_range dari data bab; hasilnya ya dan berfungsi sebagai kunci pembeda subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Representative z dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-13A; Pemakai: B36-13C; bekal: Representative z. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Nonce point kG</h3></summary>
<p><strong>Catatan:</strong> B36-13C — Nonce point kG: contoh exact terikat pada B36-13C-EX; fokusnya Model ECDSA memakai subgroup order n, private scalar d, nonce k, r dari koordinat kG dan s=k^{-1}(z+rd) mod n. Batas kasus: Rumus toy mengasumsikan invers ada dan r,s nonzero; standar lengkap/RFC6979 tidak dibaca penuh. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Nonce point kG.</p>
<h4>Poin bahasan</h4>
  <p>• Nonce point kG; • keluaran data bab yang ditanyakan: nonce.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini nonce point kG diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: nonce, dalam rangka Nonce point kG.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui nonce, yang bernilai 1; latihan meminta pembaca memverifikasi angka itu dari data, kunci 1. Data bab yang dirujuk: Contoh: Toy ECDSA over order 19: d=7, z=15, k=1, R=(5, 1), r=5, s=12; both components are nonzero residues. Pertanyaan khas penutup subbab ini menyangkut s_in_range, terhitung ya pada data bab — kunci: ya.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Nonce point kG dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-13B; Pemakai: B36-13D; bekal: Nonce point kG. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Komponen r dan s</h3></summary>
<p><strong>Catatan:</strong> B36-13D — Komponen r dan s: contoh exact terikat pada B36-13D-EX; fokusnya Model ECDSA memakai subgroup order n, private scalar d, nonce k, r dari koordinat kG dan s=k^{-1}(z+rd) mod n. Batas kasus: Rumus toy mengasumsikan invers ada dan r,s nonzero; standar lengkap/RFC6979 tidak dibaca penuh. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Komponen r dan s.</p>
<h4>Poin bahasan</h4>
  <p>• Komponen r dan s; • besaran yang diperiksa pada data bab: R.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: komponen r dan s, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Komponen r dan s, relasi bab menghasilkan besaran R yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, R bernilai [5, 1]. Sebagai latihan, hitunglah R dari data itu; kunci [5, 1]. Fokusnya ialah Komponen r dan s. Data bab yang dirujuk: Contoh: Toy ECDSA over order 19: d=7, z=15, k=1, R=(5, 1), r=5, s=12; both components are nonzero residues.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Komponen r dan s; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-13C; Pemakai: B36-13E; bekal: Komponen r dan s. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas model tanda tangan</h3></summary>
<p><strong>Catatan:</strong> B36-13E — Batas model tanda tangan: contoh exact terikat pada B36-13E-EX; fokusnya Model ECDSA memakai subgroup order n, private scalar d, nonce k, r dari koordinat kG dan s=k^{-1}(z+rd) mod n. Batas kasus: Rumus toy mengasumsikan invers ada dan r,s nonzero; standar lengkap/RFC6979 tidak dibaca penuh. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas model tanda tangan.</p>
<h4>Poin bahasan</h4>
  <p>• Batas model tanda tangan; • keluaran data bab yang ditanyakan: r.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas model tanda tangan memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas model tanda tangan dan mengamati r.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran r pada data bab adalah 5. Hitung sebagai latihan dan cocokkan dengan kunci 5; subbab ini membacanya dari sudut Batas model tanda tangan. Data bab yang dirujuk: Contoh: Toy ECDSA over order 19: d=7, z=15, k=1, R=(5, 1), r=5, s=12; both components are nonzero residues.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Batas model tanda tangan; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-13D; Pemakai: B36-13F; bekal: Batas model tanda tangan. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>F. Rentang dan nilai nol r,s pada model ECDSA</h3></summary>
<p><strong>Catatan:</strong> B36-13F — Rentang dan nilai nol r,s pada model ECDSA: contoh exact terikat pada B36-13F-EX; fokusnya Model ECDSA memakai subgroup order n, private scalar d, nonce k, r dari koordinat kG dan s=k^{-1}(z+rd) mod n. Batas kasus: Rumus toy mengasumsikan invers ada dan r,s nonzero; standar lengkap/RFC6979 tidak dibaca penuh. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menguji kondisi tepi dan tandingan untuk dalam lingkup Rentang dan nilai nol r,s pada model ECDSA.</p>
<h4>Poin bahasan</h4>
  <p>• Rentang dan nilai nol r,s pada model ECDSA; • keluaran data bab yang ditanyakan: s.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji rentang dan nilai nol r,s pada model ECDSA memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Rentang dan nilai nol r,s pada model ECDSA; besaran keluaran yang diamati ialah s.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan s pada data contoh bab. Kunci: 12. Penekanannya terletak pada Rentang dan nilai nol r,s pada model ECDSA, bukan pada penggantian data. Data bab yang dirujuk: Contoh: Toy ECDSA over order 19: d=7, z=15, k=1, R=(5, 1), r=5, s=12; both components are nonzero residues.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Rentang dan nilai nol r,s pada model ECDSA: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-13E; Pemakai: B36-14A; bekal: Rentang dan nilai nol r,s pada model ECDSA. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Pemeriksaan tanda tangan ECDSA</h2></summary>
<p><strong>Catatan:</strong> Verifikasi menghitung kombinasi titik dari z, r, s dan Q, lalu membandingkan koordinat x modulo n sesuai formula yang dinyatakan. Batas bab: Equation check toy bukan validasi sertifikat, canonical encoding atau proof security. Rujukan: R07-S06, R07-S16.</p>
<details>
<summary><h3>A. Invers s</h3></summary>
<p><strong>Catatan:</strong> B36-14A — Invers s: contoh exact terikat pada B36-14A-EX; fokusnya Verifikasi menghitung kombinasi titik dari z, r, s dan Q, lalu membandingkan koordinat x modulo n sesuai formula yang dinyatakan. Batas kasus: Equation check toy bukan validasi sertifikat, canonical encoding atau proof security. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Invers s.</p>
<h4>Poin bahasan</h4>
  <p>• Invers s; • besaran yang diperiksa pada data bab: z.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Invers s adalah subbab yang memeriksa invers s dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Invers s; besaran keluaran yang diamati ialah z.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toy verification: z=0, Q=(0, 6), (r,s)=(5,16), X=(5, 1), x(X) mod 19=5; accept=True. Pemeriksaan eksak: Exact scalar multiplication, modular inverse and comparison; equation check only, not full signature validation. [Bukti lokal terikat teks: B36-14A-EX]. Latihan: pada data contoh di atas, tentukan nilai z. Kunci: 0. Besaran kedua yang diperiksa pada bab ini ialah Q, bernilai [0, 6] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [0, 6].</p>
<h4>Batas Cakupan</h4>
  <p>Equation check toy bukan validasi sertifikat, canonical encoding atau proof security. Jangan menyimpulkan Menerima signature hanya karena r,s berada pada rentang belum cukup untuk semua input validation.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-13F; Pemakai: B36-14B; bekal khas: Invers s.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Dua scalar pada verification</h3></summary>
<p><strong>Catatan:</strong> B36-14B — Dua scalar pada verification: contoh exact terikat pada B36-14B-EX; fokusnya Verifikasi menghitung kombinasi titik dari z, r, s dan Q, lalu membandingkan koordinat x modulo n sesuai formula yang dinyatakan. Batas kasus: Equation check toy bukan validasi sertifikat, canonical encoding atau proof security. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Dua scalar pada verification.</p>
<h4>Poin bahasan</h4>
  <p>• Dua scalar pada verification; • keluaran data bab yang ditanyakan: Q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dua scalar pada verification adalah subbab yang memeriksa dua scalar pada verification dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Dua scalar pada verification; besaran keluaran yang diamati ialah Q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: Q=[0, 6], diperoleh dari contoh bersama bab. Pembaca diminta menurunkan Q sendiri, dengan perhatian khusus pada Dua scalar pada verification. Data bab yang dirujuk: Contoh: Toy verification: z=0, Q=(0, 6), (r,s)=(5,16), X=(5, 1), x(X) mod 19=5; accept=True. Pemeriksaan eksak: Exact scalar multiplication,.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Dua scalar pada verification dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-14A; Pemakai: B36-14C; bekal: Dua scalar pada verification. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Titik X hasil verifikasi</h3></summary>
<p><strong>Catatan:</strong> B36-14C — Titik X hasil verifikasi: contoh exact terikat pada B36-14C-EX; fokusnya Verifikasi menghitung kombinasi titik dari z, r, s dan Q, lalu membandingkan koordinat x modulo n sesuai formula yang dinyatakan. Batas kasus: Equation check toy bukan validasi sertifikat, canonical encoding atau proof security. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Titik X hasil verifikasi.</p>
<h4>Poin bahasan</h4>
  <p>• Titik X hasil verifikasi; • pada data bab, yang diperiksa ialah r.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik X hasil verifikasi adalah subbab yang memeriksa titik X hasil verifikasi dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Titik X hasil verifikasi dan mengamati r.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui r=5. Latihan: peroleh kembali r dari data. Kunci: 5. Yang dibedakan di sini adalah Titik X hasil verifikasi. Data bab yang dirujuk: Contoh: Toy verification: z=0, Q=(0, 6), (r,s)=(5,16), X=(5, 1), x(X) mod 19=5; accept=True. Pemeriksaan eksak: Exact scalar multiplication,.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Titik X hasil verifikasi; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-14B; Pemakai: B36-14D; bekal: Titik X hasil verifikasi. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Perbandingan modulo n</h3></summary>
<p><strong>Catatan:</strong> B36-14D — Perbandingan modulo n: contoh exact terikat pada B36-14D-EX; fokusnya Verifikasi menghitung kombinasi titik dari z, r, s dan Q, lalu membandingkan koordinat x modulo n sesuai formula yang dinyatakan. Batas kasus: Equation check toy bukan validasi sertifikat, canonical encoding atau proof security. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Perbandingan modulo n.</p>
<h4>Poin bahasan</h4>
  <p>• Perbandingan modulo n; • pada data bab, yang diperiksa ialah s.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji perbandingan modulo n memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Perbandingan modulo n; besaran keluaran yang diamati ialah s.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui s, yang bernilai 16; latihan meminta pembaca memverifikasi angka itu dari data, kunci 16. Data bab yang dirujuk: Contoh: Toy verification: z=0, Q=(0, 6), (r,s)=(5,16), X=(5, 1), x(X) mod 19=5; accept=True. Pemeriksaan eksak: Exact scalar multiplication,.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Perbandingan modulo n; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-14C; Pemakai: B36-14E; bekal: Perbandingan modulo n. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas equation-only test</h3></summary>
<p><strong>Catatan:</strong> B36-14E — Batas equation-only test: contoh exact terikat pada B36-14E-EX; fokusnya Verifikasi menghitung kombinasi titik dari z, r, s dan Q, lalu membandingkan koordinat x modulo n sesuai formula yang dinyatakan. Batas kasus: Equation check toy bukan validasi sertifikat, canonical encoding atau proof security. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas equation-only test.</p>
<h4>Poin bahasan</h4>
  <p>• Batas equation-only test; • besaran terhitung yang diamati: w.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: batas equation-only test, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas equation-only test dan mengamati w.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, w bernilai 6. Sebagai latihan, hitunglah w dari data itu; kunci 6. Fokusnya ialah Batas equation-only test. Data bab yang dirujuk: Contoh: Toy verification: z=0, Q=(0, 6), (r,s)=(5,16), X=(5, 1), x(X) mod 19=5; accept=True. Pemeriksaan eksak: Exact scalar multiplication,.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Batas equation-only test.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-14D; Pemakai: B36-15A; bekal: Batas equation-only test. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Nonce reuse dan pemulihan scalar toy</h2></summary>
<p><strong>Catatan:</strong> Pada model ECDSA dengan nonce sama, dua signature untuk z berbeda memberi persamaan yang dapat dipakai menyelesaikan k lalu d jika invers yang diperlukan ada. Batas bab: Toy algebraic demonstration, bukan tutorial serangan terhadap sistem nyata atau bukti skema lengkap. Rujukan: R07-S06, R07-S16.</p>
<details>
<summary><h3>A. Dua persamaan signature</h3></summary>
<p><strong>Catatan:</strong> B36-15A — Dua persamaan signature: contoh exact terikat pada B36-15A-EX; fokusnya Pada model ECDSA dengan nonce sama, dua signature untuk z berbeda memberi persamaan yang dapat dipakai menyelesaikan k lalu d jika invers yang diperlukan ada. Batas kasus: Toy algebraic demonstration, bukan tutorial serangan terhadap sistem nyata atau bukti skema lengkap. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Dua persamaan signature.</p>
<h4>Poin bahasan</h4>
  <p>• Dua persamaan signature; • besaran yang diperiksa pada data bab: k_original.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dua persamaan signature adalah subbab yang memeriksa dua persamaan signature dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Dua persamaan signature; besaran keluaran yang diamati ialah k_original.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toy nonce reuse: (z1,z2)=(4,5), r=10, (s1,s2)=(12,6); recovery gives k=3, d=7, and both equation residuals are 0. Pemeriksaan eksak: Exact modular recovery and substitution into both toy signature equations; not an attack recipe for a real system. [Bukti lokal terikat teks: B36-15A-EX]. Latihan: pada data contoh di atas, tentukan nilai k_original. Kunci: 3. Besaran kedua yang diperiksa pada bab ini ialah r, bernilai 10 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 10.</p>
<h4>Batas Cakupan</h4>
  <p>Toy algebraic demonstration, bukan tutorial serangan terhadap sistem nyata atau bukti skema lengkap. Jangan menyimpulkan Nonce tetap tidak sama dengan deterministic nonce yang dirancang dan dianalisis standar.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-14E; Pemakai: B36-15B; bekal khas: Dua persamaan signature.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Eliminasi private scalar</h3></summary>
<p><strong>Catatan:</strong> B36-15B — Eliminasi private scalar: contoh exact terikat pada B36-15B-EX; fokusnya Pada model ECDSA dengan nonce sama, dua signature untuk z berbeda memberi persamaan yang dapat dipakai menyelesaikan k lalu d jika invers yang diperlukan ada. Batas kasus: Toy algebraic demonstration, bukan tutorial serangan terhadap sistem nyata atau bukti skema lengkap. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Eliminasi private scalar.</p>
<h4>Poin bahasan</h4>
  <p>• Eliminasi private scalar; • besaran terhitung yang diamati: r.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji eliminasi private scalar memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Eliminasi private scalar; besaran keluaran yang diamati ialah r.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, r terhitung 10. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Eliminasi private scalar. Data bab yang dirujuk: Contoh: Toy nonce reuse: (z1,z2)=(4,5), r=10, (s1,s2)=(12,6); recovery gives k=3, d=7, and both equation residuals are 0. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Eliminasi private scalar: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-15A; Pemakai: B36-15C; bekal: Eliminasi private scalar. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Syarat invers</h3></summary>
<p><strong>Catatan:</strong> B36-15C — Syarat invers: contoh exact terikat pada B36-15C-EX; fokusnya Pada model ECDSA dengan nonce sama, dua signature untuk z berbeda memberi persamaan yang dapat dipakai menyelesaikan k lalu d jika invers yang diperlukan ada. Batas kasus: Toy algebraic demonstration, bukan tutorial serangan terhadap sistem nyata atau bukti skema lengkap. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Syarat invers.</p>
<h4>Poin bahasan</h4>
  <p>• Syarat invers; • pada data bab, yang diperiksa ialah z1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Syarat invers adalah subbab yang memeriksa syarat invers dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Syarat invers, relasi bab diamati keluarannya melalui z1.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: z1=4, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan z1 sendiri, dengan perhatian khusus pada Syarat invers. Data bab yang dirujuk: Contoh: Toy nonce reuse: (z1,z2)=(4,5), r=10, (s1,s2)=(12,6); recovery gives k=3, d=7, and both equation residuals are 0. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Syarat invers; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-15B; Pemakai: B36-15D; bekal: Syarat invers. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Rekonstruksi toy</h3></summary>
<p><strong>Catatan:</strong> B36-15D — Rekonstruksi toy: contoh exact terikat pada B36-15D-EX; fokusnya Pada model ECDSA dengan nonce sama, dua signature untuk z berbeda memberi persamaan yang dapat dipakai menyelesaikan k lalu d jika invers yang diperlukan ada. Batas kasus: Toy algebraic demonstration, bukan tutorial serangan terhadap sistem nyata atau bukti skema lengkap. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Rekonstruksi toy.</p>
<h4>Poin bahasan</h4>
  <p>• Rekonstruksi toy; • besaran yang diperiksa pada data bab: z2.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: rekonstruksi toy, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Rekonstruksi toy, relasi bab menghasilkan besaran z2 yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui z2=5. Latihan: peroleh kembali z2 dari data. Kunci: 5. Yang dibedakan di sini adalah Rekonstruksi toy. Data bab yang dirujuk: Contoh: Toy nonce reuse: (z1,z2)=(4,5), r=10, (s1,s2)=(12,6); recovery gives k=3, d=7, and both equation residuals are 0. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Rekonstruksi toy.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-15C; Pemakai: B36-15E; bekal: Rekonstruksi toy. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas generalisasi</h3></summary>
<p><strong>Catatan:</strong> B36-15E — Batas generalisasi: contoh exact terikat pada B36-15E-EX; fokusnya Pada model ECDSA dengan nonce sama, dua signature untuk z berbeda memberi persamaan yang dapat dipakai menyelesaikan k lalu d jika invers yang diperlukan ada. Batas kasus: Toy algebraic demonstration, bukan tutorial serangan terhadap sistem nyata atau bukti skema lengkap. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas generalisasi.</p>
<h4>Poin bahasan</h4>
  <p>• Batas generalisasi; • pada data bab, yang diperiksa ialah s1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas generalisasi adalah subbab yang memeriksa batas generalisasi dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas generalisasi dan mengamati s1.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui s1, yang bernilai 12; latihan meminta pembaca memverifikasi angka itu dari data, kunci 12. Data bab yang dirujuk: Contoh: Toy nonce reuse: (z1,z2)=(4,5), r=10, (s1,s2)=(12,6); recovery gives k=3, d=7, and both equation residuals are 0. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Batas generalisasi: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-15D; Pemakai: B36-15F; bekal: Batas generalisasi. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>F. Substitusi ulang untuk memeriksa pemulihan nonce</h3></summary>
<p><strong>Catatan:</strong> B36-15F — Substitusi ulang untuk memeriksa pemulihan nonce: contoh exact terikat pada B36-15F-EX; fokusnya Pada model ECDSA dengan nonce sama, dua signature untuk z berbeda memberi persamaan yang dapat dipakai menyelesaikan k lalu d jika invers yang diperlukan ada. Batas kasus: Toy algebraic demonstration, bukan tutorial serangan terhadap sistem nyata atau bukti skema lengkap. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menguji kondisi tepi dan tandingan untuk dalam lingkup Substitusi ulang untuk memeriksa pemulihan nonce.</p>
<h4>Poin bahasan</h4>
  <p>• Substitusi ulang untuk memeriksa pemulihan nonce; • keluaran data bab yang ditanyakan: s2.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Substitusi ulang untuk memeriksa pemulihan nonce adalah subbab yang memeriksa substitusi ulang untuk memeriksa pemulihan nonce dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Substitusi ulang untuk memeriksa pemulihan nonce, relasi bab menghasilkan besaran s2 yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, s2 bernilai 6. Sebagai latihan, hitunglah s2 dari data itu; kunci 6. Fokusnya ialah Substitusi ulang untuk memeriksa pemulihan nonce. Data bab yang dirujuk: Contoh: Toy nonce reuse: (z1,z2)=(4,5), r=10, (s1,s2)=(12,6); recovery gives k=3, d=7, and both equation residuals are 0. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Substitusi ulang untuk memeriksa pemulihan nonce.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-15E; Pemakai: B36-16A; bekal: Substitusi ulang untuk memeriksa pemulihan nonce. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Nonce deterministic dan pemisahan tujuan key</h2></summary>
<p><strong>Catatan:</strong> Dokumentasi membedakan deterministic signing option dari fixed nonce; key signing dan key exchange harus dipisahkan menurut peran yang dinyatakan. Batas bab: RFC6979/FIPS full text tidak dibaca; tidak memberi resep parameter nonce produksi. Rujukan: R07-S06, R07-S16.</p>
<details>
<summary><h3>A. Deterministic input-dependent nonce</h3></summary>
<p><strong>Catatan:</strong> B36-16A — Deterministic input-dependent nonce: contoh exact terikat pada B36-16A-EX; fokusnya Dokumentasi membedakan deterministic signing option dari fixed nonce; key signing dan key exchange harus dipisahkan menurut peran yang dinyatakan. Batas kasus: RFC6979/FIPS full text tidak dibaca; tidak memberi resep parameter nonce produksi. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Deterministic input-dependent nonce.</p>
<h4>Poin bahasan</h4>
  <p>• Deterministic input-dependent nonce; • besaran yang diperiksa pada data bab: RFC6979_full_text_read.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Deterministic input-dependent nonce adalah subbab yang memeriksa deterministic input-dependent nonce dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Deterministic input-dependent nonce; besaran keluaran yang diamati ialah RFC6979_full_text_read.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Source-scope check: the API documentation names deterministic signing/RFC6979; this blueprint neither implements the nonce procedure nor supplies a production nonce recipe. Pemeriksaan eksak: Static documentation trace only ; RFC6979/FIPS text was not read or executed. [Bukti lokal terikat teks: B36-16A-EX]. Latihan: pada data contoh di atas, apakah RFC6979_full_text_read bernilai benar? Kunci: tidak. Besaran kedua yang diperiksa pada bab ini ialah nonce_generated, bernilai tidak pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci tidak.</p>
<h4>Batas Cakupan</h4>
  <p>RFC6979/FIPS full text tidak dibaca; tidak memberi resep parameter nonce produksi. Jangan menyimpulkan Mengulang satu nonce konstan membocorkan hubungan aljabar antar signature.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-15F; Pemakai: B36-16B; bekal khas: Deterministic input-dependent nonce.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Fixed nonce counterexample</h3></summary>
<p><strong>Catatan:</strong> B36-16B — Fixed nonce counterexample: contoh exact terikat pada B36-16B-EX; fokusnya Dokumentasi membedakan deterministic signing option dari fixed nonce; key signing dan key exchange harus dipisahkan menurut peran yang dinyatakan. Batas kasus: RFC6979/FIPS full text tidak dibaca; tidak memberi resep parameter nonce produksi. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Fixed nonce counterexample.</p>
<h4>Poin bahasan</h4>
  <p>• Fixed nonce counterexample; • besaran terhitung yang diamati: nonce_generated.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah fixed nonce counterexample; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Fixed nonce counterexample dan mengamati nonce_generated.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai nonce_generated yang sah pada contoh bab: tidak. Pembaca menghitungnya sebagai latihan (kunci tidak) sambil menelaah Fixed nonce counterexample. Data bab yang dirujuk: Contoh: Source-scope check: the API documentation names deterministic signing/RFC6979; this blueprint neither implements the nonce procedure nor supplies.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Fixed nonce counterexample dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-16A; Pemakai: B36-16C; bekal: Fixed nonce counterexample. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Pemisahan signing dan ECDH key</h3></summary>
<p><strong>Catatan:</strong> B36-16C — Pemisahan signing dan ECDH key: contoh exact terikat pada B36-16C-EX; fokusnya Dokumentasi membedakan deterministic signing option dari fixed nonce; key signing dan key exchange harus dipisahkan menurut peran yang dinyatakan. Batas kasus: RFC6979/FIPS full text tidak dibaca; tidak memberi resep parameter nonce produksi. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pemisahan signing dan ECDH key.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan signing dan ECDH key; • besaran terhitung yang diamati: production_nonce_recipe_given.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemisahan signing dan ECDH key diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Pemisahan signing dan ECDH key, relasi bab diamati keluarannya melalui production_nonce_recipe_given.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, production_nonce_recipe_given terhitung tidak. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Pemisahan signing dan ECDH key. Data bab yang dirujuk: Contoh: Source-scope check: the API documentation names deterministic signing/RFC6979; this blueprint neither implements the nonce procedure nor supplies.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Pemisahan signing dan ECDH key; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-16B; Pemakai: B36-16D; bekal: Pemisahan signing dan ECDH key. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Scope dokumentasi</h3></summary>
<p><strong>Catatan:</strong> B36-16D — Scope dokumentasi: contoh exact terikat pada B36-16D-EX; fokusnya Dokumentasi membedakan deterministic signing option dari fixed nonce; key signing dan key exchange harus dipisahkan menurut peran yang dinyatakan. Batas kasus: RFC6979/FIPS full text tidak dibaca; tidak memberi resep parameter nonce produksi. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Scope dokumentasi.</p>
<h4>Poin bahasan</h4>
  <p>• Scope dokumentasi; • pada data bab, yang diperiksa ialah RFC6979_full_text_read.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: scope dokumentasi, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Scope dokumentasi, relasi bab menghasilkan besaran RFC6979_full_text_read yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: RFC6979_full_text_read=tidak, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan RFC6979_full_text_read sendiri, dengan perhatian khusus pada Scope dokumentasi. Data bab yang dirujuk: Contoh: Source-scope check: the API documentation names deterministic signing/RFC6979; this blueprint neither implements the nonce procedure nor supplies.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Scope dokumentasi; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-16C; Pemakai: B36-16E; bekal: Scope dokumentasi. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas rekomendasi produksi</h3></summary>
<p><strong>Catatan:</strong> B36-16E — Batas rekomendasi produksi: contoh exact terikat pada B36-16E-EX; fokusnya Dokumentasi membedakan deterministic signing option dari fixed nonce; key signing dan key exchange harus dipisahkan menurut peran yang dinyatakan. Batas kasus: RFC6979/FIPS full text tidak dibaca; tidak memberi resep parameter nonce produksi. Rujukan: R07-S06, R07-S16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas rekomendasi produksi.</p>
<h4>Poin bahasan</h4>
  <p>• Batas rekomendasi produksi; • keluaran data bab yang ditanyakan: nonce_generated.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas rekomendasi produksi; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas rekomendasi produksi dan mengamati nonce_generated.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui nonce_generated=tidak. Latihan: peroleh kembali nonce_generated dari data. Kunci: tidak. Yang dibedakan di sini adalah Batas rekomendasi produksi. Data bab yang dirujuk: Contoh: Source-scope check: the API documentation names deterministic signing/RFC6979; this blueprint neither implements the nonce procedure nor supplies.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Batas rekomendasi produksi: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-16D; Pemakai: B36-17A; bekal: Batas rekomendasi produksi. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Validasi titik dan subgroup</h2></summary>
<p><strong>Catatan:</strong> On-curve check menguji persamaan titik; validasi protokol dapat juga memerlukan subgroup/order checks dan penanganan titik identitas. Batas bab: Daftar validasi bergantung standar, curve dan protokol; full standard tidak dibaca. Rujukan: R07-S05, R07-S06.</p>
<details>
<summary><h3>A. Substitusi titik pada kurva</h3></summary>
<p><strong>Catatan:</strong> B36-17A — Substitusi titik pada kurva: contoh exact terikat pada B36-17A-EX; fokusnya On-curve check menguji persamaan titik; validasi protokol dapat juga memerlukan subgroup/order checks dan penanganan titik identitas. Batas kasus: Daftar validasi bergantung standar, curve dan protokol; full standard tidak dibaca. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Substitusi titik pada kurva.</p>
<h4>Poin bahasan</h4>
  <p>• Substitusi titik pada kurva; • besaran yang diperiksa pada data bab: invalid_point_0_0_residual.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Substitusi titik pada kurva adalah subbab yang memeriksa substitusi titik pada kurva dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Substitusi titik pada kurva; besaran keluaran yang diamati ialah invalid_point_0_0_residual.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: On E/F_17, (0,0) has residual 15 and is rejected; G=(5, 1) has residual 0 and 19G=O. Pemeriksaan eksak: Exact curve substitution and toy subgroup check; the list is not a full protocol validator. [Bukti lokal terikat teks: B36-17A-EX]. Latihan: pada data contoh di atas, tentukan nilai invalid_point_0_0_residual. Kunci: 15. Besaran kedua yang diperiksa pada bab ini ialah invalid_point_0_0_on_curve, bernilai tidak pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci tidak.</p>
<h4>Batas Cakupan</h4>
  <p>Daftar validasi bergantung standar, curve dan protokol; full standard tidak dibaca. Jangan menyimpulkan Valid point check tidak otomatis sama dengan seluruh validasi subgroup/protokol.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-16E; Pemakai: B36-17B; bekal khas: Substitusi titik pada kurva.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Pemeriksaan identity point</h3></summary>
<p><strong>Catatan:</strong> B36-17B — Pemeriksaan identity point: contoh exact terikat pada B36-17B-EX; fokusnya On-curve check menguji persamaan titik; validasi protokol dapat juga memerlukan subgroup/order checks dan penanganan titik identitas. Batas kasus: Daftar validasi bergantung standar, curve dan protokol; full standard tidak dibaca. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pemeriksaan identity point.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan identity point; • pada data bab, yang diperiksa ialah invalid_point_0_0_on_curve.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemeriksaan identity point diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Pemeriksaan identity point, relasi bab menghasilkan besaran invalid_point_0_0_on_curve yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan invalid_point_0_0_on_curve senilai tidak; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Pemeriksaan identity point. Data bab yang dirujuk: Contoh: On E/F_17, (0,0) has residual 15 and is rejected; G=(5, 1) has residual 0 and 19G=O. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pemeriksaan identity point: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-17A; Pemakai: B36-17C; bekal: Pemeriksaan identity point. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Uji subgroup yang relevan</h3></summary>
<p><strong>Catatan:</strong> B36-17C — Uji subgroup yang relevan: contoh exact terikat pada B36-17C-EX; fokusnya On-curve check menguji persamaan titik; validasi protokol dapat juga memerlukan subgroup/order checks dan penanganan titik identitas. Batas kasus: Daftar validasi bergantung standar, curve dan protokol; full standard tidak dibaca. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Uji subgroup yang relevan.</p>
<h4>Poin bahasan</h4>
  <p>• Uji subgroup yang relevan; • keluaran data bab yang ditanyakan: G_residual.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji uji subgroup yang relevan memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Uji subgroup yang relevan dan mengamati G_residual.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai G_residual yang sah pada contoh bab: 0. Pembaca menghitungnya sebagai latihan (kunci 0) sambil menelaah Uji subgroup yang relevan. Data bab yang dirujuk: Contoh: On E/F_17, (0,0) has residual 15 and is rejected; G=(5, 1) has residual 0 and 19G=O. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Uji subgroup yang relevan: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-17B; Pemakai: B36-17D; bekal: Uji subgroup yang relevan. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Input encoding boundary</h3></summary>
<p><strong>Catatan:</strong> B36-17D — Input encoding boundary: contoh exact terikat pada B36-17D-EX; fokusnya On-curve check menguji persamaan titik; validasi protokol dapat juga memerlukan subgroup/order checks dan penanganan titik identitas. Batas kasus: Daftar validasi bergantung standar, curve dan protokol; full standard tidak dibaca. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Input encoding boundary.</p>
<h4>Poin bahasan</h4>
  <p>• Input encoding boundary; • pada data bab, yang diperiksa ialah G_on_curve.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah input encoding boundary; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: G_on_curve, dalam rangka Input encoding boundary.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, G_on_curve terhitung ya. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Input encoding boundary. Data bab yang dirujuk: Contoh: On E/F_17, (0,0) has residual 15 and is rejected; G=(5, 1) has residual 0 and 19G=O. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Input encoding boundary; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-17C; Pemakai: B36-17E; bekal: Input encoding boundary. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Batas scope standard</h3></summary>
<p><strong>Catatan:</strong> B36-17E — Batas scope standard: contoh exact terikat pada B36-17E-EX; fokusnya On-curve check menguji persamaan titik; validasi protokol dapat juga memerlukan subgroup/order checks dan penanganan titik identitas. Batas kasus: Daftar validasi bergantung standar, curve dan protokol; full standard tidak dibaca. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas scope standard.</p>
<h4>Poin bahasan</h4>
  <p>• Batas scope standard; • besaran yang diperiksa pada data bab: order_G_multiple_19_is_O.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas scope standard memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Batas scope standard, relasi bab diamati keluarannya melalui order_G_multiple_19_is_O.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: order_G_multiple_19_is_O=ya, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan order_G_multiple_19_is_O sendiri, dengan perhatian khusus pada Batas scope standard. Data bab yang dirujuk: Contoh: On E/F_17, (0,0) has residual 15 and is rejected; G=(5, 1) has residual 0 and 19G=O. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Batas scope standard: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-17D; Pemakai: B36-18A; bekal: Batas scope standard. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Parameter toy dan klaim keamanan</h2></summary>
<p><strong>Catatan:</strong> Kurva toy F_17 memudahkan aritmetika exact, tetapi group order kecil membuatnya contoh pedagogis dan bukan parameter kriptografi. Batas bab: Tidak memberi rekomendasi production curve atau estimasi security bits. Rujukan: R07-S05, R07-S06.</p>
<details>
<summary><h3>A. Input kurva toy</h3></summary>
<p><strong>Catatan:</strong> B36-18A — Input kurva toy: contoh exact terikat pada B36-18A-EX; fokusnya Kurva toy F_17 memudahkan aritmetika exact, tetapi group order kecil membuatnya contoh pedagogis dan bukan parameter kriptografi. Batas kasus: Tidak memberi rekomendasi production curve atau estimasi security bits. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Input kurva toy.</p>
<h4>Poin bahasan</h4>
  <p>• Input kurva toy; • besaran yang diperiksa pada data bab: affine_point_count.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Input kurva toy adalah subbab yang memeriksa input kurva toy dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Input kurva toy; besaran keluaran yang diamati ialah affine_point_count.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Exhaustive toy enumeration gives 18 affine points plus O and ord(G)=19; no production security level is inferred. Pemeriksaan eksak: Local finite enumeration and exact point multiplication; not a parameter recommendation. [Bukti lokal terikat teks: B36-18A-EX]. Latihan: pada data contoh di atas, tentukan nilai affine_point_count. Kunci: 18. Besaran kedua yang diperiksa pada bab ini ialah group_point_count_including_O, bernilai 19 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 19.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak memberi rekomendasi production curve atau estimasi security bits. Jangan menyimpulkan Keberhasilan operasi dan enumerasi toy tidak membuktikan keamanan sistem real.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-17E; Pemakai: B36-18B; bekal khas: Input kurva toy.. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>B. Enumerasi titik terbatas</h3></summary>
<p><strong>Catatan:</strong> B36-18B — Enumerasi titik terbatas: contoh exact terikat pada B36-18B-EX; fokusnya Kurva toy F_17 memudahkan aritmetika exact, tetapi group order kecil membuatnya contoh pedagogis dan bukan parameter kriptografi. Batas kasus: Tidak memberi rekomendasi production curve atau estimasi security bits. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Enumerasi titik terbatas.</p>
<h4>Poin bahasan</h4>
  <p>• Enumerasi titik terbatas; • besaran yang diperiksa pada data bab: group_point_count_including_O.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji enumerasi titik terbatas memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Enumerasi titik terbatas, relasi bab menghasilkan besaran group_point_count_including_O yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: group_point_count_including_O. Pada contoh bab nilainya 19 — hitunglah sebagai latihan, kunci 19. Data bab yang dirujuk: Contoh: Exhaustive toy enumeration gives 18 affine points plus O and ord(G)=19; no production security level is inferred..</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Enumerasi titik terbatas; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-18A; Pemakai: B36-18C; bekal: Enumerasi titik terbatas. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>C. Perbandingan order toy</h3></summary>
<p><strong>Catatan:</strong> B36-18C — Perbandingan order toy: contoh exact terikat pada B36-18C-EX; fokusnya Kurva toy F_17 memudahkan aritmetika exact, tetapi group order kecil membuatnya contoh pedagogis dan bukan parameter kriptografi. Batas kasus: Tidak memberi rekomendasi production curve atau estimasi security bits. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Perbandingan order toy.</p>
<h4>Poin bahasan</h4>
  <p>• Perbandingan order toy; • keluaran data bab yang ditanyakan: order_G.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji perbandingan order toy memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: order_G, dalam rangka Perbandingan order toy.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan order_G senilai 19; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Perbandingan order toy. Data bab yang dirujuk: Contoh: Exhaustive toy enumeration gives 18 affine points plus O and ord(G)=19; no production security level is inferred..</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Perbandingan order toy; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-18B; Pemakai: B36-18D; bekal: Perbandingan order toy. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>D. Label non-production</h3></summary>
<p><strong>Catatan:</strong> B36-18D — Label non-production: contoh exact terikat pada B36-18D-EX; fokusnya Kurva toy F_17 memudahkan aritmetika exact, tetapi group order kecil membuatnya contoh pedagogis dan bukan parameter kriptografi. Batas kasus: Tidak memberi rekomendasi production curve atau estimasi security bits. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Label non-production.</p>
<h4>Poin bahasan</h4>
  <p>• Label non-production; • keluaran data bab yang ditanyakan: order_check.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah label non-production; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Label non-production dan mengamati order_check.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai order_check yang sah pada contoh bab: ya. Pembaca menghitungnya sebagai latihan (kunci ya) sambil menelaah Label non-production. Data bab yang dirujuk: Contoh: Exhaustive toy enumeration gives 18 affine points plus O and ord(G)=19; no production security level is inferred..</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Label non-production; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-18C; Pemakai: B36-18E; bekal: Label non-production. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
<details>
<summary><h3>E. Daftar klaim keamanan yang tidak dibuat</h3></summary>
<p><strong>Catatan:</strong> B36-18E — Daftar klaim keamanan yang tidak dibuat: contoh exact terikat pada B36-18E-EX; fokusnya Kurva toy F_17 memudahkan aritmetika exact, tetapi group order kecil membuatnya contoh pedagogis dan bukan parameter kriptografi. Batas kasus: Tidak memberi rekomendasi production curve atau estimasi security bits. Rujukan: R07-S05, R07-S06.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Daftar klaim keamanan yang tidak dibuat.</p>
<h4>Poin bahasan</h4>
  <p>• Daftar klaim keamanan yang tidak dibuat; • besaran yang diperiksa pada data bab: security_bits_claimed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini daftar klaim keamanan yang tidak dibuat diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Daftar klaim keamanan yang tidak dibuat, relasi bab diamati keluarannya melalui security_bits_claimed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, security_bits_claimed terhitung tidak. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Daftar klaim keamanan yang tidak dibuat. Data bab yang dirujuk: Contoh: Exhaustive toy enumeration gives 18 affine points plus O and ord(G)=19; no production security level is inferred..</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Daftar klaim keamanan yang tidak dibuat: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B36-18D; Pemakai: —; bekal: Daftar klaim keamanan yang tidak dibuat. Sumber: Washington (2008), bagian grup titik kurva elips.</p>
</details>
</details>

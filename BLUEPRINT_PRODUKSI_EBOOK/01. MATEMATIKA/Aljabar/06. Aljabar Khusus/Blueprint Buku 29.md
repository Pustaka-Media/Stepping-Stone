<h1>Aljabar Multilinear dan Tensor: Ruang Dual, Produk Luar, dan Ruang Tensor</h1>
<h2>Daftar Bab Buku 29</h2>
<details>
<summary><h2>Bab 1: Multilinear bukan linear bersama</h2></summary>
  <p><strong>Catatan:</strong> Batas: bentuk multilinear, ruang dual, produk luar, dan ruang tensor. Aljabar linear dasar di Buku 09–11; kalkulus tensor atas ruang dan koordinat menjadi milik cabang Calculus, serta aplikasi medan fisika menjadi milik bidang Fisika. Uji setiap slot sebelum membangun ruang universal. Definisi Bab: k field, V, W, U finite-dimensional; b:V×W→U bilinear berarti linear pada setiap slot terpisah. Batas Bab: Tidak membangun ulang linear algebra Buku09–11.</p>

  <details>
  <summary><h3>A. Dua slot terpisah</h3></summary>
  <p><strong>Catatan:</strong> B29-01A (Dua slot terpisah) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji bilinearitas dengan residual pada masing-masing slot dan menolak uji linearitas gabungan yang tidak sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa linearitas b(v, −) dan b(−, w); • skalar keluar dari satu slot; • b(0, w)=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta bilinear ialah fungsi dua masukan v∈V, w∈W yang linear terhadap setiap masukan ketika yang lain ditahan tetap. Notasi b_v adalah fungsi w↦b(v, w). Notasi lokal: b_v(w)=b(v, w), b^w(v)=b(v, w).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan v dan hitung b(v,αw+βw′)−αb(v,w)−βb(v,w′); lalu tetapkan w dan hitung b(αv+βv′,w)−αb(v,w)−βb(v′,w). Kedua residual harus nol untuk semua masukan dan skalar. Pada b(x,y)=x₁y₂+2x₂y₁, b((2,4),(3,4))=32.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bentuk bilinear b pada Q² diberikan b(x, y)=x1y2+2x2y1 sehingga b((1, 2), (3, 4))=16 dan b((2, 4), (3, 4))=32. Latihan: Tentukan b((1, 2), (0, 1)) lalu periksa linearitas slot kedua pada jumlah (3, 4)+(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>V=W=Q² pada perhitungan; linearitas setiap slot memakai skalar dalam field yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B29-01B, B29-01C, B29-01D, B29-01E; Orientasi: Memfiksasi satu slot pada B29-01A menjadi tolok untuk uji additivitas gabungan di B29-01B; Catatan: Periksa b((1,2),(3,4))=16 dan linearitas tiap slot; jangan menyimpulkan universal hanya dari satu pasangan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Peta universal bukan linear gabungan</h3></summary>
  <p><strong>Catatan:</strong> B29-01B (Peta universal bukan linear gabungan) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat linear pada ruang hasil kali dengan sifat linear terpisah melalui suku silang.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan b(v+v′, w+w′); • empat suku muncul; • cross terms tidak hilang</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Linearitas gabungan berarti f(u+v)=f(u)+f(v) pada ruang V×W dengan penjumlahan komponen. Bilinearitas tidak mensyaratkan persamaan ini karena kedua slot dapat berubah sekaligus. Notasi lokal: v, v′∈V; w, w′∈W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekspansi dengan linearitas terpisah memberi b(v+v′, w+w′)=b(v, w)+b(v, w′)+b(v′, w)+b(v′, w′); pertahankan kedua suku silang saat membandingkan penjumlahan pasangan; Pada data Contoh: Peta hasil kali b:Q×Q→Q, b(x, y)=xy, bersifat bilinear tetapi b((1, 0)+(0, 1))=1 sementara b(1, 0)+b(0, hitung kembali nilai 0 dari definisi. 2) Kurangkan b(v, w)+b(v′, w′) dan hitung R=b(v, w′)+b(v′, w); pada Q dengan b(x, y)=xy dan semua input 1, R=2≠0, jadi linearitas gabungan gagal;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta hasil kali b:Q×Q→Q, b(x, y)=xy, bersifat bilinear tetapi b((1, 0)+(0, 1))=1 sementara b(1, 0)+b(0, 1)=0. Latihan: Ulangi uji linearitas gabungan pada pasangan (2, 0) dan (0, 3), lalu jelaskan asal selisih 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang hasil kali menggunakan operasi komponen; b(x, y)=xy dihitung atas Q, bukan sebagai peta satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-01A; Pemakai: B29-01E; Orientasi: Kegagalan penjumlahan gabungan tidak membatalkan linearitas per slot, sehingga B29-01C menguji perluasan ke tiga masukan; Catatan: Uji klaim pada Contoh: Peta hasil kali b:Q×Q→Q, b(x, y)=xy, bersifat bilinear tetapi b((1, 0)+(0, 1))=1 sementara b melalui definisi Peta universal bukan linear gabungan; hitung tanda dan koefisien tiap suku sebelum menyimpulkan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Tiga slot</h3></summary>
  <p><strong>Catatan:</strong> B29-01C (Tiga slot) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan peta trilinear dari nilai basis dan membuktikan linearitas tiga slot secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan t(v₁+v₂, w, u); • slot lain tetap; • iterasikan ekspansi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta trilinear adalah fungsi tiga masukan yang linear pada masing-masing slot dengan dua slot lain tetap. Koefisien t(ei, ej, ek) menentukan seluruh nilai lewat ekspansi basis. Notasi lokal: t:V×W×U→k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan v=Σi ai ei, w=Σj bj fj, u=Σl cl gl lalu kembangkan slot pertama t(v, w, u)=Σi ai t(ei, w, u), dengan dua slot lainnya tetap dan jumlah hingga; Pada data Contoh: Peta trilinear t:Q²×Q²×Q²→Q, t(x, y, z)=x1y2z1, bernilai 30 pada ((2, 1), (0, 3), (5, 4))., hitung kembali nilai 1 dari definisi. 2) Kembangkan slot kedua dan ketiga menjadi t(v, w, u)=Σi, j, l ai bj cl t(ei, fj, gl); periksa masing-masing keluarga koefisien muncul berpangkat satu untuk membuktikan tiga linearitas terpisah;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta trilinear t:Q²×Q²×Q²→Q, t(x, y, z)=x1y2z1, bernilai 30 pada ((2, 1), (0, 3), (5, 4)). Latihan: Ganti z dengan (1, 0)+(4, 4) dan tunjukkan bahwa dua nilai trilinear yang dijumlahkan tetap menghasilkan 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketiga ruang pada contoh Q²; tiga slot tidak digabung menjadi satu syarat linearitas pada Q⁶.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-01A; Pemakai: B29-12A; Orientasi: Pola tiga slot memberi konteks bagi B29-01D untuk menghitung peta dari nilai pada basis; Catatan: Uji klaim pada Contoh: Peta trilinear t:Q²×Q²×Q²→Q, t(x, y, z)=x1y2z1, bernilai 30 pada ((2, 1), (0, 3), (5, 4)). melalui definisi Tiga slot; hitung tanda dan koefisien tiap suku sebelum menyimpulkan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Nilai pada basis</h3></summary>
  <p><strong>Catatan:</strong> B29-01D (Nilai pada basis) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi bentuk bilinear secara unik dari tabel nilainya pada pasangan basis.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis semua argumen dalam basis; • mengumpulkan product koefisien; • nilai basis menentukan map</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel koefisien bilinear adalah keluarga Bij=b(ei, fj) untuk dua basis yang ditentukan. Rumus b(x, y)=Σij xiBijyj memperluas tabel menjadi peta bilinear. Notasi lokal: Bij=b(ei, fj).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan Bij=b(ei, fj), lalu substitusi x=Σi xi ei, y=Σj yj fj agar ekspansi bilinear memberi b(x, y)=Σi, j xi Bij yj; cocokkan ukuran matriks dengan dua basis input; Pada data Contoh: Dengan basis standar Q², matriks nilai bilinear B=[[1, 2], [0, 3]] memberi b((2, 1), (1, 4))=30 melalu, hitung kembali nilai 30 dari definisi. 2) Evaluasi kembali pada x=ei, y=fj untuk memperoleh Bij=b(ei, fj); jika seluruh Bij=0 maka ekspansi identik nol, dan sebaliknya b=0 memaksa setiap koefisien basis nol;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan basis standar Q², matriks nilai bilinear B=[[1, 2], [0, 3]] memberi b((2, 1), (1, 4))=30 melalui xᵀBy. Latihan: Cari b((0, 1), (5, 2)) hanya dari empat nilai basis, kemudian ubah B22 menjadi 0 dan hitung perbedaannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis domain kiri dan kanan harus disebut sebelum tabel B ditafsirkan; x, y adalah vektor kolom.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-01A; Pemakai: B29-01E; Orientasi: Data basis di B29-01D menyediakan uji konkret bagi residual nonzero yang dipakai B29-01E; Catatan: Uji klaim pada Contoh: Dengan basis standar Q², matriks nilai bilinear B=[[1, 2], [0, 3]] memberi b((2, 1), (1, 4)) melalui definisi Nilai pada basis; hitung tanda dan koefisien tiap suku sebelum menyimpulkan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Sertifikat kegagalan multilinear</h3></summary>
  <p><strong>Catatan:</strong> B29-01E (Sertifikat kegagalan multilinear) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan satu sertifikat numerik yang sah untuk membantah klaim multilinearitas.</p>

  <h4>Poin bahasan</h4>
  <p>• mencari satu slot nonlinear; • memilih input yang melanggar additivity; • menyatakan field</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat kegagalan bilinearitas ialah pilihan masukan dan skalar yang membuat salah satu residual linearitas tidak nol. Residual r mengukur selisih nilai fungsi dengan nilai yang diwajibkan aksioma. Notasi lokal: r(x, x′; y)=b(x+x′, y)−b(x, y)−b(x′, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada Q gunakan b(x, y)=x²y dan bekukan y=1; bandingkan b(1+1, 1)=4 dengan b(1, 1)+b(1, 1)=2 untuk menguji aditivitas slot pertama pada input terdefinisi; Pada data c(3, 3)−c(1, 3)−c(2, 3)=12, hitung kembali nilai 12 dari definisi. 2) Hitung residual 4−2=2≠0 di Q lalu simpulkan slot pertama bukan linear; satu pelanggaran cukup membantah bilinearitas walaupun b(x, −) linear untuk setiap x tetap;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk c(x, y)=x²y di Q, residual penjumlahan slot pertama pada (1, 2; 3) adalah c(3, 3)−c(1, 3)−c(2, 3)=12. Latihan: Uji residual homogenitas c(2x, y)−2c(x, y) pada x=y=1 dan jelaskan mengapa satu kegagalan sudah cukup.</p>

  <h4>Batas Cakupan</h4>
  <p>Field Q untuk c(x, y)=x²y; pada F2 fungsi x² sama dengan x sehingga saksi ini tidak dipindahkan langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-01A, B29-01B, B29-01D; Pemakai: —; Orientasi: Residual di B29-01E menunjukkan mengapa slot harus diperiksa terpisah; B29-02A beralih ke alat koordinat untuk evaluasi; Catatan: Uji data c(3, 3)−c(1, 3)−c(2, 3)=12 memakai definisi Sertifikat kegagalan multilinear; hitungan eksak harus memberi 12. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 2: Dual untuk evaluasi</h2></summary>
  <p><strong>Catatan:</strong> Dual dipakai sebagai alat koefisien tensor, bukan pengulangan kursus dual. Definisi Bab: V*=Homk(V, k); basis ei dan dual εi dengan εi(ej)=δij. Batas Bab: Dimensi hingga untuk identifikasi double dual onto.</p>

  <details>
  <summary><h3>A. Mengekstrak koordinat</h3></summary>
  <p><strong>Catatan:</strong> B29-02A (Mengekstrak koordinat) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak dan merekonstruksi koordinat vektor melalui basis dual serta membuktikan keunikan koefisiennya.</p>

  <h4>Poin bahasan</h4>
  <p>• menerapkan εi pada jumlah basis; • memakai delta Kronecker; • memperoleh koefisien tunggal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsional koordinat terhadap suatu basis adalah peta linear yang mengembalikan koefisien satu anggota basis dalam ekspansi unik setiap vektor. Notasi lokal: εi(ej)=δij dan εi(Σj aj ej)=ai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk v=Σj aj ej, gunakan linearitas εi agar εi(v)=Σj aj εi(ej)=Σj aj δij; periksa bahwa semua suku kecuali j=i lenyap; Pada data Contoh: Di Q³ dengan basis standar, v=5e1−7e2+2e3 mempunyai ε2(v)=−7 dan 2ε1(v)+ε3(v)=12., hitung kembali nilai 12 dari definisi. 2) Kumpulkan nilai ai=εi(v) pada seluruh indeks lalu bentuk kembali Σi εi(v)ei=v; jika semua evaluasi nol maka seluruh koefisien nol dan v=0;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di Q³ dengan basis standar, v=5e1−7e2+2e3 mempunyai ε2(v)=−7 dan 2ε1(v)+ε3(v)=12. Latihan: Tentukan koordinat w jika ε1(w)=−2, ε2(w)=4, ε3(w)=1, lalu hitung (ε1−3ε3)(w).</p>

  <h4>Batas Cakupan</h4>
  <p>V=Q³ untuk angka contoh; secara umum basis e1, …, en pada ruang berdimensi hingga atas satu field k ditetapkan sebelum εi didefinisikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B29-02B, B29-02C, B29-02D, B29-03E, B29-05A, B29-05B, B29-05E, B29-08A, B29-09A, B29-16A; Orientasi: Koordinat dual yang diekstrak di B29-02A mendefinisikan evaluasi bilinear yang diuji di B29-02B; Catatan: Uji klaim pada Contoh: Di Q³ dengan basis standar, v=5e1−7e2+2e3 mempunyai ε2(v)=−7 dan 2ε1(v)+ε3(v)=12. melalui definisi Mengekstrak koordinat; hitung tanda dan koefisien tiap suku sebelum menyimpulkan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Evaluasi dua arah</h3></summary>
  <p><strong>Catatan:</strong> B29-02B (Evaluasi dua arah) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua linearitas pasangan evaluasi sambil menjaga tipe vektor, kovektor, dan nilai scalar tetap terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>• membentuk ev:V*×V→k; • memeriksa dua linearitas; • membedakan domain dan codomain</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan evaluasi adalah peta bilinear dari ruang dual dan ruang asal yang menerapkan suatu fungsional linear kepada sebuah vektor. Notasi lokal: ev:V*×V→k, ev(φ, v)=φ(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk φ, ψ∈V* dan a, b∈k, hitung ev(aφ+bψ, v)=(aφ+bψ)(v)=aφ(v)+bψ(v), sehingga slot kovektor linear dengan v tetap; Pada data Contoh: Di Q², φ=2ε1−ε2 dan v=3e1+5e2 memberi ev(φ, v)=1, sedangkan ev(3φ, v)=3., hitung kembali nilai 3 dari definisi. 2) Dengan φ tetap, terapkan linearitas φ pada av+bw untuk memperoleh ev(φ, av+bw)=aφ(v)+bφ(w); kedua residual nol membuktikan bilinearitas evaluasi;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di Q², φ=2ε1−ε2 dan v=3e1+5e2 memberi ev(φ, v)=1, sedangkan ev(3φ, v)=3. Latihan: Ambil ψ=ε1+ε2 dan w=e1−e2, lalu periksa linearitas kedua slot pada ev(φ+ψ, v+w).</p>

  <h4>Batas Cakupan</h4>
  <p>V=Q² dalam contoh; untuk pembuktian, V adalah ruang vektor atas k dan V*=Hom_k(V, k), tanpa memilih hasil kali dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A; Pemakai: B29-02C, B29-02D, B29-02E; Orientasi: Linearitas evaluasi di B29-02B menjadi isi peta kanonik J pada B29-02C; Catatan: Uji klaim pada Contoh: Di Q², φ=2ε1−ε2 dan v=3e1+5e2 memberi ev(φ, v)=1, sedangkan ev(3φ, v)=3. melalui definisi Evaluasi dua arah; hitung tanda dan koefisien tiap suku sebelum menyimpulkan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Double dual kanonik</h3></summary>
  <p><strong>Catatan:</strong> B29-02C (Double dual kanonik) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan peta evaluasi menuju dual ganda injektif dan mengidentifikasi peran dimensi hingga dalam kesimpulan bijektif.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim v ke evaluasi pada v; • membuktikan injeksi memakai dual basis; • memakai dimensi untuk onto</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kanonik menuju dual ganda mengirim setiap vektor menjadi fungsional pada ruang dual yang mengevaluasi kovektor di vektor tersebut. Notasi lokal: J:V→V**, J(v)(φ)=φ(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi J(av+bw)(φ)=aφ(v)+bφ(w) bagi setiap φ∈V* sehingga J linear; jika J(v)=0, evaluasi pada setiap εi untuk memperoleh seluruh koordinat v nol; Pada data Contoh: Untuk V=Q² dan v=2e1−e2, J(v)(3ε1+4ε2)=2 karena 3·2+4·(−1)=2., hitung kembali nilai 2 dari definisi. 2) Simpulkan ker J={0}; untuk dim V=n&lt;∞ gunakan dim V**=n dan peringkat-nullity sehingga peringkat J=n dan J surjektif, tanpa menggunakan dimensi pada langkah injeksi;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk V=Q² dan v=2e1−e2, J(v)(3ε1+4ε2)=2 karena 3·2+4·(−1)=2. Latihan: Hitung J(e1+3e2)(ε1−ε2) lalu tentukan kernel J melalui evaluasi pada ε1 dan ε2.</p>

  <h4>Batas Cakupan</h4>
  <p>V berdimensi hingga atas field k untuk kesimpulan J bijektif; contoh numerik memakai Q² dan basis standar beserta basis dualnya.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-02B; Pemakai: —; Orientasi: Kernel J di B29-02C diperiksa melalui kovektor basis, sedangkan B29-02D memakai dualisasi untuk membalik arah peta; Catatan: Uji klaim pada Contoh: Untuk V=Q² dan v=2e1−e2, J(v)(3ε1+4ε2)=2 karena 3·2+4·(−1)=2. melalui definisi Double dual kanonik; hitung tanda dan koefisien tiap suku sebelum menyimpulkan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Transposisi sebagai pullback</h3></summary>
  <p><strong>Catatan:</strong> B29-02D (Transposisi sebagai pullback) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peta dual dari matriks dan membuktikan bahwa dualisasi membalik urutan komposisi.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan f*(ψ)=ψ∘f; • menukar urutan komposisi; • memakai basis dual</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta dual suatu transformasi linear adalah prapenyusunan kovektor kodomain dengan transformasi itu, sehingga arah domain dan kodomain berbalik. Notasi lokal: f*:W*→V*, f*(ψ)=ψ∘f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk f:V→W dan ψ∈W*, hitung f*(ψ)(v)=ψ(f(v)); jika matriks f adalah A, evaluasi pada anggota basis memberi matriks f* sama Aᵀ terhadap basis dual terkait; Pada data Contoh: Jika f:Q²→Q² bermatriks [[1, 2], [0, 3]], maka f*(ε2)=3ε2 dan f*(ε1)=ε1+2ε2., hitung kembali nilai 1 dari definisi. 2) Untuk g:W→U dan χ∈U*, evaluasi (g∘f)*(χ)(v)=χ(g(f(v)))=f*(g*(χ))(v); kesamaan seluruh evaluasi membuktikan (g∘f)*=f*∘g*;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f:Q²→Q² bermatriks [[1, 2], [0, 3]], maka f*(ε2)=3ε2 dan f*(ε1)=ε1+2ε2. Latihan: Hitung f*(2ε1−ε2), kemudian periksa nilainya pada v=e1+e2 dengan evaluasi sesudah f.</p>

  <h4>Batas Cakupan</h4>
  <p>V, W, U berdimensi hingga atas field k untuk penyajian matriks; pada contoh seluruh ruang Q² dan matriks memakai koordinat kolom.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-02B; Pemakai: B29-16E; Orientasi: Pullback pada B29-02D membedakan peta linear dual dari identifikasi tambahan yang dibahas B29-02E; Catatan: Uji klaim pada Contoh: Jika f:Q²→Q² bermatriks [[1, 2], [0, 3]], maka f*(ε2)=3ε2 dan f*(ε1)=ε1+2ε2. melalui definisi Transposisi sebagai pullback; hitung tanda dan koefisien tiap suku sebelum menyimpulkan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Pairing versus inner product</h3></summary>
  <p><strong>Catatan:</strong> B29-02E (Pairing versus inner product) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dual linear kompleks dari identifikasi melalui bentuk Hermitian dan menunjukkan ketergantungan identifikasi itu pada data tambahan.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan V* dengan V; • tanpa metric tidak ada identifikasi pilihan bebas; • complex dual linear bukan conjugate-linear</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Hermitian kompleks adalah fungsi dua vektor yang konjugat-linear pada slot pertama, linear pada slot kedua, dan simetris setelah konjugasi. Notasi lokal: h(av, w)=conj(a)h(v, w), sedangkan φ(av)=aφ(v) untuk φ∈V*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada V=C dengan h(v, w)=conj(v)w, hitung h(iv, w)=−i h(v, w), lalu bandingkan dengan φ(iv)=iφ(v) bagi fungsional linear φ; tanda membedakan dua jenis linearitas; Pada data Contoh: Dengan h(v, w)=conj(v)w pada C, h(i, 1)=−i tetapi φ(i)=i untuk φ(z)=z, sehingga kedua aturan memberi t, hitung kembali nilai 1 dari definisi. 2) Definisikan R(v)(w)=h(v, w); periksa R(av)=conj(a)R(v), sehingga R:V→V* konjugat-linear dan memakai pilihan h, berbeda dari peta linear kanonik J:V→V**;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan h(v, w)=conj(v)w pada C, h(i, 1)=−i tetapi φ(i)=i untuk φ(z)=z, sehingga kedua aturan memberi tanda berlawanan. Latihan: Ganti h dengan h2(v, w)=2conj(v)w dan hitung perubahan kovektor R(1).</p>

  <h4>Batas Cakupan</h4>
  <p>V=C pada perhitungan; h positif definit dengan konvensi konjugat-linear pada slot pertama. Identifikasi R memerlukan bentuk h yang dipilih.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02B; Pemakai: —; Orientasi: Ketergantungan Hermitian pada B29-02E menegaskan bahwa konstruksi berikutnya harus memakai definisi tensor, bukan identifikasi inner product; Catatan: Uji klaim pada Contoh: Dengan h(v, w)=conj(v)w pada C, h(i, 1)=−i tetapi φ(i)=i untuk φ(z)=z, sehingga kedua aturan melalui definisi Pairing versus inner product; hitung tanda dan koefisien tiap suku sebelum menyimpulkan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Konstruksi tensor melalui quotient</h2></summary>
  <p><strong>Catatan:</strong> Relasi bilinear dipaksakan sebelum memakai simbol tensor. Definisi Bab: F=k^(V×W) free vector space, N span relasi additivity dan scalar balancing; T=F/N. Batas Bab: Free space dapat infinite meskipun hasil tensor finite-dimensional. Pengingat: konstruksi umum modul ada di B26-04B/C; bab ini khusus R=k dengan fokus koordinat finite-dimensional dan basis tensor (B29-05A–C).</p>

  <details>
  <summary><h3>A. Generator formal</h3></summary>
  <p><strong>Catatan:</strong> B29-03A (Generator formal) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kombinasi simbol bebas dari relasi bilinear yang baru diberlakukan setelah mengambil hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• memberi simbol [v, w] independen di F; • membedakan simbol dan pasangan; • mendefinisikan finite support</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang vektor bebas atas pasangan masukan mempunyai satu vektor basis formal untuk setiap pasangan, tanpa relasi linear tambahan antarpasangan berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk vektor berhingga Σci[vi, wi] di F; Pada data 2[e1,f1]−[e2,f2], hitung kembali nilai 1 dari definisi. 2) Evaluasi sebuah fungsional yang bernilai berbeda pada [v+v′, w] dan [v, w]+[v′, w]; kesamaan baru dipaksakan modulo N;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di F, x=2[e1,f1]−[e2,f2] memiliki dua generator formal berbeda dan jumlah koefisien 2+(−1)=1. Latihan: Tuliskan dukungan hingga untuk y=3[e1,f2]+[e2,f1] dan nyatakan mengapa belum ada relasi tensor yang memindah faktor skalar</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B29-03B, B29-03C; Orientasi: Simbol bebas di B29-03A menahan semua relasi, lalu B29-03B memaksa relasi aditif pada satu slot. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Relasi penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> B29-03B (Relasi penjumlahan) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan aditivitas kedua slot dari generator subruang relasi melalui peta hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• memasukkan [v+v′, w]−[v, w]−[v′, w] ke N; • melakukan pada slot kedua; • menurunkan additivity quotient</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi aditivitas tensor adalah vektor pembangun subruang relasi yang menyamakan simbol jumlah pada satu slot dengan jumlah simbol terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena r∈N, proyeksi q memberi q(r)=0; Pada data q([e1+e2,f1]), hitung kembali nilai 1 dari definisi. 2) Tulis q([v, w])=v⊗w untuk memperoleh aditivitas; ulangi relasi slot kedua;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hasil bagi, q([e1+e2,f1])=e1⊗f1+e2⊗f1 sehingga koefisien e2⊗f1 ialah 1+0=1. Latihan: Turunkan relasi yang sama untuk q([e1−e2,f1]) dan periksa koefisien kedua kelas basis</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Relasi penjumlahan": kesimpulan dibatasi pada fokus memasukkan [v+v′, w]−[v, w]−[v′, w] ke N;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-03A; Pemakai: B29-03D; Orientasi: Relasi aditif B29-03B belum memindahkan skalar, sehingga B29-03C menambahkan penyeimbangan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Balancing scalar</h3></summary>
  <p><strong>Catatan:</strong> B29-03C (Balancing scalar) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan pemindahan skalar antarslot tanpa menganggap simbol bebas telah memenuhi relasi tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>• memaksa [av, w]−a[v, w] dan[v, aw]−a[v, w]; • menurunkan av⊗w=v⊗aw; • membedakan scalar dengan tensor</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi penyeimbangan skalar mengidentifikasi perkalian skalar pada masing-masing slot dengan perkalian skalar pada simbol tensor di ruang hasil bagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) hasil bagi mematikan [av, w]−a[v, w] dan [v, aw]−a[v, w]; Pada data q([2e1,3f1]), hitung kembali nilai 6 dari definisi. 2) Samakan kedua citra a[v, w] sehingga av⊗w=v⊗aw;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi skalar memberi q([2e1,3f1])=6(e1⊗f1) karena 2·3=6. Latihan: Hitung kelas q([−2e2,4f1]) melalui penyeimbangan skalar pada dua slot</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Balancing scalar": kesimpulan dibatasi pada fokus memaksa [av, w]−a[v, w] dan[v, aw]−a[v, w];; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-03A; Pemakai: B29-03D; Orientasi: Dua jenis relasi B29-03C dan B29-03B dipakai B29-03D untuk membuktikan peta kanonik bilinear. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Peta quotient bilinear</h3></summary>
  <p><strong>Catatan:</strong> B29-03D (Peta quotient bilinear) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa bilinearitas peta kanonik dan membuktikan bahwa tensor murni merentang kodomainnya.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan τ(v, w)=[v, w]+N; • memeriksa empat relasi; • membuktikan pure tensors span</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta tensor kanonik mengirim pasangan vektor ke kelas simbol formalnya dalam hasil bagi oleh seluruh relasi penjumlahan dan skalar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan q pada empat jenis pembangkit relasi N; Pada data r=[e1+e2,f1]−[e1,f1]−[e2,f1], hitung kembali nilai 0 dari definisi. 2) Keempat hasil nol membuktikan τ bilinear; q surjective membuat tensor murni rentangan T;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk r=[e₁+e₂,f₁]−[e₁,f₁]−[e₂,f₁], q(r)=(e₁⊗f₁+e₂⊗f₁)−e₁⊗f₁−e₂⊗f₁=0 sebagai persamaan vektor (bukan penjumlahan satu koefisien). Latihan: untuk s=[2e₁,f₂]−2[e₁,f₂], hitung q(s) (kunci: 2(e₁⊗f₂)−2(e₁⊗f₂)=0).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Peta quotient bilinear": kesimpulan dibatasi pada fokus mendefinisikan τ(v, w)=[v, w]+N;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B26-04B, B26-04C (pengingat konstruksi modul), B29-03B, B29-03C; Pemakai: B29-03E, B29-04A, B29-04B, B29-05A; Orientasi: Setelah peta quotient di B29-03D terdefinisi, B29-03E menguji apakah kelas tertentu benar-benar nol Pengingat khusus R=k dari B26-04B/C; fokus baru ialah konstruksi koordinat finite-dimensional dan basis tensor B29-05A–C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Kelas nol versus simbol nol</h3></summary>
  <p><strong>Catatan:</strong> B29-03E (Kelas nol versus simbol nol) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan nol di ruang bebas dan hasil bagi dengan fungsional yang turun melalui relasi.</p>

  <h4>Poin bahasan</h4>
  <p>• mengenali kombinasi relasi dalam kernel; • tidak membatalkan tensor sembarang; • memakai evaluasi linear sebagai saksi nonzero</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas tensor nol berarti simbol formal terletak dalam subruang relasi, bukan berarti simbol tersebut merupakan vektor nol pada ruang bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) peta ε1(v)η1(w) bilinear, maka turun melalui hasil bagi; Pada data (ε1⊗η1)(e1⊗f1), hitung kembali nilai 1 dari definisi. 2) Nilainya pada e1⊗f1 adalah 1, jadi kelas itu bukan nol;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsional ε1⊗η1 turun ke hasil bagi dan memberi (ε1⊗η1)(e1⊗f1)=1·1=1. Latihan: Tentukan apakah kelas e1⊗f2 terdeteksi oleh ε1⊗η1 atau memerlukan fungsional dual lain</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Kelas nol versus simbol nol": kesimpulan dibatasi pada fokus mengenali kombinasi relasi dalam kernel;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-03D; Pemakai: —; Orientasi: Fungsional pendeteksi di B29-03E menjadi alat untuk memastikan faktor universal pada B29-04A tidak kehilangan informasi. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 4: Universal property dan keunikan</h2></summary>
  <p><strong>Catatan:</strong> Isomorfisme unik berarti kompatibel dengan peta universal. Definisi Bab: b bilinear, V⊗W=T, τ:V×W→T; b̃:T→U linear dengan b̃τ=b. Batas Bab: Tidak menyebut setiap isomorfisme antara dua ruang sebagai unik.</p>

  <details>
  <summary><h3>A. Menurunkan map dari free space</h3></summary>
  <p><strong>Catatan:</strong> B29-04A (Menurunkan map dari free space) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi faktor linear serta membuktikan nilainya tidak bergantung pada wakil kelas hasil bagi.</p>

  <h4>Poin bahasan</h4>
  <p>• memperluas b pada generator; • membuktikan N dalam kernel; • mendapat b̃ pada quotient</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor linear suatu peta bilinear adalah peta pada hasil bagi tensor yang nilainya kompatibel dengan peta bilinear pada seluruh pasangan masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan B([v, w])=b(v, w); tiap pembangkit N dievaluasi nol karena bilinearitas; Pada data b((2,1), (3,4)), hitung kembali nilai 10 dari definisi. 2) Definisikan b̃(qx)=B(x); jika qx=qx′, x−x′∈N menjamin nilainya sama;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk b(x,y)=x1y1+x2y2, nilai b((2,1), (3,4))=2·3+1·4=10. Latihan: Periksa bahwa b(x,y)=x1y1+x2y2 mematikan setiap relasi N sebelum mendefinisikan faktor linear</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B26-04B, B26-04C (pengingat konstruksi modul), B29-03D; Pemakai: B29-04C, B29-04D, B29-04E, B29-18A; Orientasi: Peta yang turun pada B29-04A menyediakan kandidat faktor yang keunikannya dibuktikan di B29-04B Pengingat khusus R=k dari B26-04B/C; fokus baru ialah konstruksi koordinat finite-dimensional dan basis tensor B29-05A–C. Sumber: The Stacks Project, Algebra, §10.12, Lemma 10.12.2, tag 00CX (versi daring, diakses 2026-12-02); berlaku untuk modul atas ring, dikhususkan ke R=k untuk ruang vektor.</p>

</details>
  <details>
  <summary><h3>B. Keunikan faktor</h3></summary>
  <p><strong>Catatan:</strong> B29-04B (Keunikan faktor) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan kesamaan dua faktor dari kesamaan komposisinya dengan peta tensor kanonik.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai pure tensors sebagai spanning set; • dua faktor sepakat pada generator; • menyimpulkan sama di semua T</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan faktor tensor menyatakan dua peta linear yang sama pada semua tensor murni harus sama pada seluruh ruang yang direntangnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis t=Σciτ(vi, wi); Pada data e1⊗f1+e2⊗f2, hitung kembali nilai 3 dari definisi. 2) Hitung (f−g)t=Σci(fτ−gτ)(vi, wi)=0, sehingga f=g;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika b(x,y)=x1y1+2x2y2, faktor pada e1⊗f1+e2⊗f2 bernilai 1+2=3. Latihan: Bandingkan dua calon faktor pada tensor murni e1⊗f2 yang tidak muncul di jumlah tersebut</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Keunikan faktor": kesimpulan dibatasi pada fokus memakai pure tensors sebagai spanning set;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-03D; Pemakai: B29-04C, B29-04E; Orientasi: Rentangan tensor murni pada B29-04B menjadi argumen untuk membandingkan dua pasangan universal di B29-04C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Keunikan pasangan universal</h3></summary>
  <p><strong>Catatan:</strong> B29-04C (Keunikan pasangan universal) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dua peta pembanding universal saling invers melalui keunikan faktor, bukan melalui kesamaan dimensi saja.</p>

  <h4>Poin bahasan</h4>
  <p>• membangun j:T→T′ dan j′:T′→T; • j′jτ=τ dan jj′τ′=τ′; • uniqueness memberi kedua identitas</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan universal terdiri dari objek tensor beserta peta bilinearnya, dan dua pasangan universal dihubungkan isomorfisme tunggal yang menghormati kedua peta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan τ′ melalui τ dan τ melalui τ′ untuk memperoleh j, j′; Pada data 2τ(e1,f1), hitung kembali nilai 2 dari definisi. 2) j′jτ=τ dan jj′τ′=τ′; keunikan faktor masing-masing memberi kedua identitas;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pasangan universal, komposisi j′j mempertahankan 2τ(e1,f1) dengan koefisien 2·1=2. Latihan: Tulis tipe domain dan kodomain kedua komposisi sebelum menerapkan keunikan faktor</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Keunikan pasangan universal": kesimpulan dibatasi pada fokus membangun j:T→T′ dan j′:T′→T;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04A, B29-04B; Pemakai: —; Orientasi: Isomorfisme unik B29-04C memberi dasar bagi B29-04D untuk mendefinisikan peta tensor baru dari aturan bilinear. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Memakai universal property untuk definisi</h3></summary>
  <p><strong>Catatan:</strong> B29-04D (Memakai universal property untuk definisi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan peta pada tensor melalui universal property dan membuktikan kebebasannya dari presentasi tensor.</p>

  <h4>Poin bahasan</h4>
  <p>• memulai dengan bilinear formula; • menyebut codomain; • baru menyatakan linear extension</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Universal property tensor mengubah peta bilinear dari V×W menjadi peta linear tunggal pada V⊗W. Formula pada simbol murni sah hanya setelah bilinearitas masukan dipastikan. Notasi lokal: F(v, w)=f(v)⊗g(w).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Linearitas f, g dan penyeimbangan tensor target membuat F bilinear; Pada data 2·3=6, hitung kembali nilai 6 dari definisi. 2) Sifat universal memberi satu peta linear L dengan L(v⊗w)=F(v, w); jangan mendefinisikannya pada dekomposisi yang belum terbukti bebas;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f:Q→Q, f(x)=2x dan g:Q→Q, g(y)=3y, faktor tensor mengirim 1⊗1 ke 6(1⊗1) karena 2·3=6. dengan klaim akhir 2·3=6. Latihan: Hitung citra 4⊗5 dan buktikan peta (x,y)↦f(x)⊗g(y) bilinear.</p>

  <h4>Batas Cakupan</h4>
  <p>f, g linear atas field Q pada contoh; nilai simbol murni harus kompatibel relasi tensor.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04A; Pemakai: B29-06A, B29-07A, B29-07B, B29-07C, B29-07D, B29-10A, B29-10C, B29-12E; Orientasi: Konstruksi B29-04D memisahkan keberadaan faktor dari keunikannya, pembedaan yang diuji B29-04E; Catatan: Uji data 2·3=6 memakai definisi Memakai universal property untuk definisi; hitungan eksak harus memberi 6. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Membedakan existence dan uniqueness</h3></summary>
  <p><strong>Catatan:</strong> B29-04E (Membedakan existence dan uniqueness) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan syarat existence dan uniqueness pada objek universal melalui counterexample bertipe benar.</p>

  <h4>Poin bahasan</h4>
  <p>• memisahkan pembentukan quotient dan penentuan map; • menguji pasangan palsu; • menjelaskan mengapa T=0 gagal umum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan universal terdiri dari ruang T dan peta bilinear τ sedemikian sehingga setiap b mempunyai tepat satu faktor linear T→U. Kata tepat satu memuat dua kewajiban, yaitu adanya faktor dan keunikannya. Notasi lokal: τ0:k×k→0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan τ0 universal lalu faktor b(x, y)=xy melalui0; Pada data b(1,1)=1, hitung kembali nilai 1 dari definisi. 2) Setiap map 0→k bernilai0, berlawanan dengan b(1,1)=1; existence objek universal bukan hanya klaim keunikan;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Objek nol tidak universal bagi b:Q×Q→Q, b(x, y)=xy karena setiap peta linear dari 0 bernilai nol tetapi b(1,1)=1. Latihan: Jelaskan mengapa uniqueness faktor melalui 0 dapat berlaku tanpa existence, dengan memakai b yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Counterexample atas Q dengan U=Q; universal property harus mencakup semua b dan semua kodomain U.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04A, B29-04B; Pemakai: —; Orientasi: Contoh kegagalan existence pada B29-04E memotivasi basis tensor B29-05A sebagai cara membuat peta dapat dihitung; Catatan: Uji data b(1,1)=1 memakai definisi Membedakan existence dan uniqueness; hitungan eksak harus memberi 1. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 5: Basis tensor dan dimensi</h2></summary>
  <p><strong>Catatan:</strong> Coordinate functionals membuktikan independence, tidak hanya spanning. Definisi Bab: dim V=m, dim W=n; ei, fj basis, εi, ηj dual. Batas Bab: Formula mn mencakup ruang nol.</p>

  <details>
  <summary><h3>A. Ekspansi semua tensor</h3></summary>
  <p><strong>Catatan:</strong> B29-05A (Ekspansi semua tensor) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekspansi tensor murni dan jumlahnya ke keluarga pasangan basis tanpa mengasumsikan kebebasan linear keluarga itu.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan v⊗w menjadi Σij ai bj ei⊗fj; • menjumlahkan untuk tensor umum; • memperoleh spanning mn</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi koordinat tensor menuliskan elemen hasil kali tensor sebagai kombinasi pasangan basis dengan koefisien hasil kali koordinat kedua faktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekspansi slot pertama dan kedua memberi v⊗w=Σij ai bj ei⊗fj; Pada data (e1+2e2)⊗ (3f1−f2), hitung kembali nilai 6 dari definisi. 2) Karena tensor umum jumlah hingga tensor murni, pasangan basis ini rentangan seluruh T;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspansi (e1+2e2)⊗ (3f1−f2) memberi koefisien e2⊗f1 sebesar 2·3=6. Latihan: Lengkapi tiga koefisien pasangan basis lainnya lalu cocokkan dengan bilinearity pada kedua slot</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-03D; Pemakai: B29-05B; Orientasi: Ekspansi B29-05A menyediakan koefisien yang akan diambil fungsional B29-05B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Functional koefisien</h3></summary>
  <p><strong>Catatan:</strong> B29-05B (Functional koefisien) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi pengambil koefisien melalui bilinearitas dan mengevaluasinya pada kombinasi tensor basis.</p>

  <h4>Poin bahasan</h4>
  <p>• membentuk bij(v, w)=εi(v)ηj(w); • memfaktor melalui tensor; • membaca satu koefisien</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsional koefisien tensor adalah faktor linear dari hasil kali dua fungsional koordinat yang mengambil satu koefisien pasangan basis tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktor bilinear εi(v)ηj(w) melalui τ; Pada data ε2⊗η1, hitung kembali nilai 6 dari definisi. 2) Terapkan hasilnya pada Σcab ea⊗fb; semua kecuali cab dengan a=i, b=j gugur;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk v=e1+2e2 dan w=3f1−f2, fungsional ε2⊗η1 pada v⊗w bernilai 2·3=6. Latihan: Hitung nilai ε1⊗η2 pada tensor yang sama dan jelaskan koefisien yang dipilih</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Functional koefisien": kesimpulan dibatasi pada fokus membentuk bij(v, w)=εi(v)ηj(w);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-05A; Pemakai: B29-05C, B29-05E; Orientasi: Fungsional B29-05B mengisolasi koefisien, sehingga B29-05C dapat menguji independence pasangan basis. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Independence basis pasangan</h3></summary>
  <p><strong>Catatan:</strong> B29-05C (Independence basis pasangan) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kebebasan pasangan basis menggunakan seluruh fungsional pengambil koefisien yang sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>• mengandaikanΣcij ei⊗fj=0; • menerapkan setiap b̃ij; • semua cij nol</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebebasan linear pasangan basis tensor berarti relasi linear nol di antara pasangan tersebut memaksa setiap koefisiennya menjadi nol secara terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Aplikasikan ℓab untuk setiap pasangan(a, b); Pada data ℓ21(t), hitung kembali nilai 6 dari definisi. 2) Diperoleh cab=0 untuk semua pasangan, yang membuktikan independence;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kombinasi t=3e1⊗f1−e1⊗f2+6e2⊗f1−2e2⊗f2, ℓ21(t)=6. Latihan: Terapkan tiga fungsional koefisien lain agar semua koefisien t diperoleh satu per satu</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Independence basis pasangan": kesimpulan dibatasi pada fokus mengandaikanΣcij ei⊗fj=0;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-05B; Pemakai: B29-05D, B29-06C, B29-08A, B29-18A; Orientasi: Independence di B29-05C menutup bukti basis dan memungkinkan hitungan dimensi pada B29-05D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Dimensi dan ruang nol</h3></summary>
  <p><strong>Catatan:</strong> B29-05D (Dimensi dan ruang nol) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi tensor dari basis pasangan termasuk kasus salah satu ruang nol.</p>

  <h4>Poin bahasan</h4>
  <p>• menggabungkan span dan independence; • menghitung mn; • membuktikan V⊗0=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis tensor diperoleh dari seluruh pasangan anggota dua basis melalui ei⊗fj. Jumlah anggota mn memberi dimensi tensor, dengan basis kosong ketika m=0 atau n=0. Notasi lokal: m=dim V, n=dim W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung mn anggota basis pasangan yang telah terbukti independent; Pada data dim(Q²⊗Q³)=2·3=6, hitung kembali nilai 6 dari definisi. 2) Jika n=0, semua v⊗0=0 sehingga T=0 dan formula tetap berlaku;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Basis Q²⊗Q³ memiliki dimensi dim(Q²⊗Q³)=2·3=6. Latihan: Tentukan dimensi Q⁰⊗Q³ dan buktikan semua simbol 0⊗w nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua ruang finite-dimensional atas field sama; formula dimensi tidak memakai penjumlahan m+n.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-05C; Pemakai: —; Orientasi: Dimensi hasil kali di B29-05D memberi ukuran ruang, sementara B29-05E menguji nonnol tensor murni secara langsung; Catatan: Uji data dim(Q²⊗Q³)=2·3=6 memakai definisi Dimensi dan ruang nol; hitungan eksak harus memberi 6. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Pure tensor nonzero</h3></summary>
  <p><strong>Catatan:</strong> B29-05E (Pure tensor nonzero) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan saksi dual bahwa tensor murni tak nol dan menjelaskan perlunya kedua faktor tak nol.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih functional dengan φ(v)=ψ(w)=1 untuk v, w nonzero; • evaluasi tensor memberi 1; • menyimpulkan v⊗w nonzero</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tensor murni dari dua vektor tak nol di atas medan tidak nol karena terdapat fungsional dual yang mendeteksi masing-masing faktor secara nontrivial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perluas v dan w ke basis untuk memilih φ, ψ; Pada data (ε1⊗η2)(v⊗w), hitung kembali nilai 4 dari definisi. 2) fungsional φ⊗ψ menilai v⊗w menjadi 1, sehingga tensor itu tidak nol;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk v=e1+2e2 dan w=3f1+4f2, (ε1⊗η2)(v⊗w)=1·4=4 sehingga tensor tak nol. Latihan: Pilih fungsional dual lain yang juga mendeteksi tensor itu dan hitung nilainya</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Pure tensor nonzero": kesimpulan dibatasi pada fokus memilih functional dengan φ(v)=ψ(w)=1 untuk v, w nonzero;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-05B; Pemakai: B29-05F; Orientasi: Saksi fungsional B29-05E menjadi alat membandingkan representasi skalar tensor di B29-05F. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>F. Pure tensor berskala</h3></summary>
  <p><strong>Catatan:</strong> B29-05F (Pure tensor berskala) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ketidakunikan pasangan faktor suatu tensor murni nonzero melalui penskalaan.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan v⊗w=v′⊗w′ nonzero lewat functional; • membuktikan v′=av, w′=a⁻¹w; • membedakan penjumlahan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tensor murni adalah elemen yang dapat ditulis v⊗w dengan satu pasangan faktor. Pada tensor murni nonzero, persamaan v⊗w=v′⊗w′ memaksa v′=av, w′=a⁻¹w untuk a≠0. Notasi lokal: v⊗w=v′⊗w′≠0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih ψ(w)=1; kontraksi memberi v=ψ(w′)v′ sehingga v′=av dengan a≠0; Pada data (3e1)⊗ (2f1)=6, hitung kembali nilai 6 dari definisi. 2) Pilih φ(v)=1 lalu kontraksi kedua memberi w=aw′, jadi w′=a⁻¹w;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di Q²⊗Q², (3e1)⊗ (2f1)=6e1⊗f1=e1⊗ (6f1), sehingga koefisien basisnya ialah 6=6. Latihan: Buktikan faktor tak nol pada representasi tensor murni yang sama berbeda melalui skalar saling invers.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua faktor nonzero dalam pembuktian penskalaan; kasus tensor nol mempunyai kebebasan yang lebih besar.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-05E; Pemakai: B29-17A; Orientasi: Penyeimbangan pada B29-05F menetapkan koefisien tensor murni sebelum peta antartensor dibangun di B29-06A; Catatan: Uji data (3e1)⊗ (2f1)=6 memakai definisi Pure tensor berskala; hitungan eksak harus memberi 6. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Functorialitas tensor</h2></summary>
  <p><strong>Catatan:</strong> Produk dua map memiliki matrix Kronecker setelah basis ditetapkan. Definisi Bab: f:V→V′, g:W→W′; (f⊗g)(v⊗w)=f(v)⊗g(w). Batas Bab: Basis pasangan diurutkan lexicographic sebelum menulis matrix.</p>

  <details>
  <summary><h3>A. Existence map tensor</h3></summary>
  <p><strong>Catatan:</strong> B29-06A (Existence map tensor) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi peta tensor dengan domain serta kodomain benar dan memeriksa kebebasannya dari presentasi tensor.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa bilinear formula target; • memakai universal property; • membuktikan uniqueness</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta tensor dua transformasi linear adalah faktor linear dari peta bilinear yang menerapkan masing-masing transformasi pada slot yang bersesuaian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa F(v, w)=f(v)⊗g(w) bilinear; Pada data f=diag(2,1), hitung kembali nilai 6 dari definisi. 2) Faktor F melalui τ; faktor unik itulah f⊗g, dengan domain T dan target V′⊗W′;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f=diag(2,1) dan g=diag(3,1), (f⊗g)(e1⊗f1)=6(e1′⊗f1′) karena 2·3=6. Latihan: Uji bilinearitas penugasan (v,w)↦f(v)⊗g(w) sebelum menurunkannya ke tensor</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: B29-06B, B29-06C, B29-06D, B29-13D, B31-05A; Orientasi: Bilinearitas pada B29-06A menghasilkan peta tensor yang aturan komposisinya diperiksa di B29-06B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Identitas dan komposisi</h3></summary>
  <p><strong>Catatan:</strong> B29-06B (Identitas dan komposisi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan aturan komposisi dan identitas peta tensor melalui evaluasi pada pembangkit murni.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung pada pure tensors; • memperoleh (f′f)⊗ (g′g)=(f′⊗g′)(f⊗g); • memperluas secara linear</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Functorialitas tensor berarti operasi tensor pada peta mempertahankan identitas dan komposisi dengan memasangkan transformasi yang bekerja pada slot bersesuaian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi kedua sisi pada v⊗w: f′f(v)⊗g′g(w); Pada data f′f mengalikan e1, hitung kembali nilai 120 dari definisi. 2) tensor murni rentangan, maka kesamaan pada pembangkit memberi kesamaan peta dan kasus identitas;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f′f mengalikan e1 dengan 2·3 dan g′g mengalikan f1 dengan 4·5, koefisien hasil tensor ialah 2·3·4·5=120. Latihan: Periksa aturan identitas dengan mengganti keempat peta komposisi oleh peta identitas</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06A; Pemakai: B29-15C; Orientasi: Functorialitas B29-06B menjamin komposisi sah dan B29-06C menerjemahkan peta itu menjadi matriks Kronecker. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Matrix Kronecker</h3></summary>
  <p><strong>Catatan:</strong> B29-06C (Matrix Kronecker) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks peta tensor dan menunjukkan pengaruh pilihan urutan basis pasangan pada letak entri.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung image ei⊗fj; • membaca coefficient Aki Blj; • menulis block matrix</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Kronecker merepresentasikan peta tensor dengan entri yang merupakan hasil kali entri kedua matriks asal menurut urutan pasangan indeks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ekspansi f(ei)⊗g(fj)=Σkl Aki Blj e′k⊗f′l; Pada data A=diag(2,3), hitung kembali nilai 3 dari definisi. 2) Letakkan koefisien pada baris(k, l), kolom(i, j) menurut urutan yang ditetapkan;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A=diag(2,3) dan C=[[1,1],[0,1]], entri Kronecker pada pasangan (2,2) ialah 3·1=3. Latihan: Susun seluruh matriks Kronecker menurut urutan basis (1,1), (1,2), (2,1), (2,2)</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: Matrix Kronecker memerlukan urutan basis pasangan yang sama di domain dan codomain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-05C, B29-06A; Pemakai: —; Orientasi: Koefisien Kronecker di B29-06C memberi perhitungan koordinat bagi kasus injeksi pada B29-06D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Tensor injeksi atas field</h3></summary>
  <p><strong>Catatan:</strong> B29-06D (Tensor injeksi atas field) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan tensor injeksi tetap injektif melalui peta invers kiri yang bertipe benar.</p>

  <h4>Poin bahasan</h4>
  <p>• memperluas basis image; • memilih left inverses; • menensor left inverses untuk injeksi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Injeksi linear di atas medan memiliki invers kiri setelah memilih komplemen citranya, sehingga hasil kali tensor dua injeksi juga memiliki invers kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Perluas basis citra f, g untuk memperoleh s, t; Pada data (s⊗t)(f⊗g)(e1⊗f1), hitung kembali nilai 1 dari definisi. 2) Hitung (s⊗t)(f⊗g)=id; peta yang mempunyai kiri invers injective;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika s f=id pada e1 dan t g=id pada f1, maka (s⊗t)(f⊗g)(e1⊗f1)=1·1=1. Latihan: Tunjukkan bahwa persamaan komposisi itu berlaku untuk setiap tensor murni lalu gunakan spanning</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: f, g injective linear atas field; tensor modules arbitrary tidak dijamin menjaga injeksi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06A; Pemakai: B29-06E; Orientasi: Invers kiri di B29-06D adalah alat utama untuk menentukan kernel peta tensor di B29-06E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Kernel tensor satu map</h3></summary>
  <p><strong>Catatan:</strong> B29-06E (Kernel tensor satu map) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kernel peta tensor melalui pemisahan domain menjadi kernel dan komplemen linear.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih basis kernel dan complement; • memakai tensor basis; • memperoleh ker(f⊗idW)=ker f⊗W</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kernel peta tensor satu transformasi di atas medan merupakan hasil kali tensor kernel transformasi itu dengan ruang faktor yang tidak berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih basis K dan C; pada C peta f injective, sehingga f|C⊗idW injective lewat kiri invers; Pada data ker f berdimensi 1, hitung kembali nilai 2 dari definisi. 2) Dalam T=(K⊗W)⊕(C⊗W), ruang nol tepat suku langsung K⊗W;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk proyeksi f:Q²→Q dengan ker f berdimensi 1 dan W=Q², dim ker(f⊗idW)=1·2=2. Latihan: Tuliskan basis ker f⊗W dan verifikasi kedua vektor basis dipetakan ke nol</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: k field; V, W finite-dimensional; kesimpulan kernel bukan syarat urutan basis lexicographic.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06D; Pemakai: —; Orientasi: Rumus kernel di B29-06E berlandas pemetaan tensor; Bab07 berikutnya membandingkan bentuk tanda kurung dan unitnya. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 7: Asosiasi, flip dan direct sum</h2></summary>
  <p><strong>Catatan:</strong> Isomorfisme kanonik ditentukan formula, bukan equality literal ruang. Definisi Bab: α:(V⊗W)⊗U→V⊗ (W⊗U), s(v⊗w)=w⊗v. Batas Bab: Semua peta dibuktikan linear memakai universal property.</p>

  <details>
  <summary><h3>A. Reassociation</h3></summary>
  <p><strong>Catatan:</strong> B29-07A (Reassociation) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi reasosiasi beserta inversnya dan membuktikan kedua komposisi identitas pada seluruh ruang.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim (v⊗w)⊗u ke v⊗ (w⊗u); • membangun map balik; • memeriksa generator triple</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Reasosiasi tensor adalah isomorfisme kanonik antara dua penempatan tanda kurung yang mempertahankan urutan ketiga faktor dan setiap tensor murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan α((u⊗v)⊗w)=u⊗ (v⊗w) dengan memeriksa linearitas pada ketiga masukan, sehingga aturan tersebut turun melalui kedua hasil bagi tensor; Pada data faktor skalar 2,3,5, hitung kembali nilai 30 dari definisi. 2) Bangun β(u⊗ (v⊗w))=(u⊗v)⊗w dengan pemeriksaan yang sama; komposisi βα dan αβ mempertahankan setiap tensor murni, lalu linearitas memberi identitas seluruh ruang;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada faktor skalar 2,3,5, kedua reasosiasi tensor menghasilkan koefisien 2·3·5=30. Latihan: Tuliskan lintasan invers dan periksa bahwa tiga faktor kembali pada urutan semula</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: B29-07E; Orientasi: Peta reasosiasi B29-07A mengubah tanda kurung, sedangkan B29-07B mengubah urutan faktor. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Flip involution</h3></summary>
  <p><strong>Catatan:</strong> B29-07B (Flip involution) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan isomorfisme pertukaran faktor dari kesamaan literal dua tensor dalam satu ruang.</p>

  <h4>Poin bahasan</h4>
  <p>• membangun s lewat bilinear interchange; • membuktikan s²=id; • membedakan flip dengan tanda exterior</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta pertukaran tensor mengirim kedua faktor ke urutan terbalik dalam ruang tensor yang sesuai dan menjadi invers bagi pertukaran balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bilinear (v, w)↦w⊗v memberi s; Pada data 2e1⊗6f1, hitung kembali nilai 12 dari definisi. 2) peta balik s′ memenuhi s′s(v⊗w)=v⊗w; tidak menyimpulkan v⊗w=w⊗v dalam satu ruang;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertukaran mengirim 2e1⊗6f1 ke 12(f1⊗e1) karena koefisien 2·6=12. Latihan: Terapkan pertukaran dua kali pada tensor ini dan periksa koefisien kembali menjadi 12</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Flip involution": kesimpulan dibatasi pada fokus membangun s lewat bilinear interchange;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: —; Orientasi: Involusi flip B29-07B menjadi pembanding bagi identifikasi faktor tunggal di B29-07C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Unit field</h3></summary>
  <p><strong>Catatan:</strong> B29-07C (Unit field) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan perkalian skalar dan penyisipan satu saling invers melalui relasi penyeimbangan tensor.</p>

  <h4>Poin bahasan</h4>
  <p>• memetakan a⊗v ke av; • memberi invers v↦1⊗v; • memakai balancing</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Isomorfisme satuan tensor mengidentifikasi hasil kali tensor medan dengan ruang vektor melalui perkalian skalar, dengan invers yang menggunakan satu medan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) μ(a⊗v)=av terdefinisi dengan baik dari bilinear multiplication; Pada data 3⊗7e1, hitung kembali nilai 21 dari definisi. 2) μν(v)=v dan νμ(a⊗v)=1⊗av=a⊗v oleh penyeimbangan;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Isomorfisme satuan mengirim 3⊗7e1 ke 21e1 karena hasil kali skalar 3·7=21. Latihan: Terapkan invers v↦1⊗v lalu komposisi balik pada 5⊗e1</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Unit field": kesimpulan dibatasi pada fokus memetakan a⊗v ke av;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: —; Orientasi: Isomorfisme unit B29-07C memberi struktur yang diperlukan saat memecah tensor terhadap jumlah langsung di B29-07D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Distributivitas direct sum</h3></summary>
  <p><strong>Catatan:</strong> B29-07D (Distributivitas direct sum) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi isomorfisme tensor dengan jumlah langsung serta invers eksplisitnya.</p>

  <h4>Poin bahasan</h4>
  <p>• memetakan (v, w)⊗u ke (v⊗u, w⊗u); • menyusun invers dari inclusions; • cek compositions</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Distributivitas tensor adalah isomorfisme (V⊕W)⊗U→(V⊗U)⊕(W⊗U) yang mengirim (v, w)⊗u ke (v⊗u, w⊗u). Invers menjumlah citra dua penyisipan. Notasi lokal: D:(V⊕W)⊗U→(V⊗U)⊕(W⊗U).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan D((v, w)⊗u)=(v⊗u, w⊗u); Pada data 3·4=12, hitung kembali nilai 12 dari definisi. 2) Jumlah peta dari inclusions memberi invers, diperiksa pada masing-masing suku langsung pembangkit;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta distributivitas mengirim (2,3)⊗4 ke (8,12), dan komponen kedua dihitung 3·4=12. dengan klaim akhir 3·4=12. Latihan: Bentuk invers dari dua penyisipan dan uji kedua komposisi pada tensor murni.</p>

  <h4>Batas Cakupan</h4>
  <p>V, W, U atas field tetap; equality ruang tidak literal karena carrier dua konstruksi berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: —; Orientasi: Invers eksplisit B29-07D melengkapi peta struktur yang dibandingkan pada coherence B29-07E; Catatan: Uji data 3·4=12 memakai definisi Distributivitas direct sum; hitungan eksak harus memberi 12. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Coherence terukur</h3></summary>
  <p><strong>Catatan:</strong> B29-07E (Coherence terukur) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi coherence reassociation empat faktor dengan membandingkan dua peta linear bertipe sama.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan dua reassociation empat faktor; • keduanya sama pada pure tensors; • memakai spanning</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Coherence menyatakan komposisi peta reassociation yang mempunyai domain dan kodomain sama menghasilkan peta linear sama. Pemeriksaan dilakukan pada tensors murni yang merentang domain. Notasi lokal: A, B dua map reassociation empat faktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil pembangkit ((v⊗w)⊗u)⊗z dan telusuri kedua lintasan; Pada data 2·3·5·7=210, hitung kembali nilai 210 dari definisi. 2) Keduanya memberi v⊗ (w⊗ (u⊗z)); merentang membuktikan A=B;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk v=2e, w=3f, u=5g, z=7h, kedua lintasan reassociation memberi koefisien 2·3·5·7=210 pada e⊗ (f⊗ (g⊗h)). dengan klaim akhir 2·3·5·7=210. Latihan: Telusuri kedua komposisi peta empat faktor dan cocokkan tanda kurung.</p>

  <h4>Batas Cakupan</h4>
  <p>Empat ruang dan seluruh tanda kurung ditetapkan; hanya komposisi dengan domain-kodomain cocok yang dibandingkan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-07A; Pemakai: —; Orientasi: Coherence B29-07E membuat notasi bertanda kurung dapat dipercaya sebelum kontraksi menuju Hom di B29-08A; Catatan: Uji data 2·3·5·7=210 memakai definisi Coherence terukur; hitungan eksak harus memberi 210. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 8: Tensor sebagai ruang peta</h2></summary>
  <p><strong>Catatan:</strong> Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom. Definisi Bab: Φ:V*⊗W→Hom(V, W), Φ(φ⊗w)(v)=φ(v)w. Batas Bab: V finite-dimensional; tanpa itu image hanya finite-rank maps.</p>

  <details>
  <summary><h3>A. Definisi kontraksi ke Hom</h3></summary>
  <p><strong>Catatan:</strong> B29-08A (Definisi kontraksi ke Hom) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk transformasi linear dari tensor dual serta menghitung matriksnya dengan evaluasi pada basis domain.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa bilinear pasangan(φ, w); • mendapat Φ linear; • menulis domain evaluasi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kontraksi menuju ruang transformasi menerapkan kovektor pada masukan lalu mengalikan hasilnya dengan vektor keluaran, kemudian memperluas aturan secara linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Formula linear terpisah dalam φ, w memberi Φ; Pada data ε1⊗ (e1+2e2)+ε2⊗ (3e1+4e2), hitung kembali nilai 1 dari definisi. 2) Untuk tensor Σφi⊗wi, operator yang diperoleh v↦Σφi(v)wi; kolom-nya didapat dengan v=ej;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tensor ε1⊗ (e1+2e2)+ε2⊗ (3e1+4e2) mengirim e1 dengan koordinat pertama (e1+2e2)1=1. Latihan: Hitung pula citra e2 dan susun dua kolom matriks operator kontraksi</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-05C; Pemakai: B29-08B, B29-08C, B29-08E; Orientasi: Aturan kontraksi B29-08A mendefinisikan peta tensor-ke-Hom, dan B29-08B membangun inversnya. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Invers lewat dual basis</h3></summary>
  <p><strong>Catatan:</strong> B29-08B (Invers lewat dual basis) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi dua komposisi peta tensor dan ruang transformasi serta menjelaskan kebebasan hasil dari pilihan basis.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim A ke Σi εi⊗A(ei); • menghitung Φ balik; • membuktikan dua compositions</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Invers representasi tensor suatu transformasi adalah jumlah tensor fungsional koordinat dengan citra anggota basis, yang mengembalikan transformasi melalui kontraksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) ΦΨ(A)(v)=Σi εi(v)A(ei)=A(v); Pada data A(e2)=(2,5), hitung kembali nilai 5 dari definisi. 2) ΨΦ(φ⊗w)=Σi φ(ei)εi⊗w=φ⊗w, sehingga peta invers;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A(e1)=(1,2) dan A(e2)=(2,5), komponen kedua ΦΨ(A)(e2)=5. Latihan: Hitung ΦΨ(A)(3e1−e2) dan sederhanakan menggunakan linearitas A</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Invers lewat dual basis": kesimpulan dibatasi pada fokus mengirim A ke Σi εi⊗A(ei);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08A; Pemakai: B29-08D, B29-17A, B30-16C, B31-05C; Orientasi: Isomorfisme B29-08B mengubah tensor menjadi operator sehingga B29-08C dapat menguji rank satu. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Rank satu dan pure</h3></summary>
  <p><strong>Catatan:</strong> B29-08C (Rank satu dan pure) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kemurnian tensor melalui pangkat operator kontraksinya dan memperlakukan tensor nol secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung image functional tunggal; • memperoleh rank≤1; • memperlihatkan rank satu nonzero pure</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator berpangkat satu yang berasal dari tensor murni mempunyai citra di garis faktor keluaran dan berpangkat tepat satu bila kedua faktor tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) citra Rφ, w berada kw, jadi peringkat≤1; Pada data [[8,12],[12,18]], hitung kembali nilai 0 dari definisi. 2) Jika φ, w tak nol, pilih φ(v)=1 dan citra memuat w, maka peringkat=1; I2 rank2 bukan murni;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator dari v=(2,3) dan φ=(4,6) mempunyai matriks [[8,12],[12,18]] dengan determinan 8·18−12·12=0. Latihan: Tentukan pangkat operator itu dan cari vektor yang membangkitkan citranya</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Rank satu dan pure": kesimpulan dibatasi pada fokus menghitung image functional tunggal;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08A; Pemakai: —; Orientasi: Peringkat operator di B29-08C menjadi contoh kontraksi numerik yang dipakai B29-08D untuk jejak. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Trace sebagai kontraksi</h3></summary>
  <p><strong>Catatan:</strong> B29-08D (Trace sebagai kontraksi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan formula jejak sebagai kontraksi dan membuktikan nilainya tidak berubah oleh pergantian basis.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan φ⊗v↦φ(v); • menunjukkan hasil trace endomorphism; • membuktikan basis-independent</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontraksi evaluasi pada tensor dual dan vektor memberikan skalar yang sama dengan jejak transformasi yang direpresentasikan tensor tersebut pada ruang hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada tensor Ψ(A)=Σi εi⊗Aei, hitungan CΨ(A)=Σi εi(Aei); Pada data A=diag(2,3), hitung kembali nilai 5 dari definisi. 2) Jumlah diagonal ini tr A, sehingga kontraksi basis-independent;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A=diag(2,3), kontraksi tensor Ψ(A) memberi jejak 2+3=5. Latihan: Hitung jejak matriks yang sama setelah perubahan basis invertibel dan bandingkan</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Trace sebagai kontraksi": kesimpulan dibatasi pada fokus mendefinisikan φ⊗v↦φ(v);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08B; Pemakai: B31-09D; Orientasi: Jejak hasil kontraksi B29-08D memperlihatkan batas dimensi hingga yang dipertajam B29-08E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Batas infinite dimension</h3></summary>
  <p><strong>Catatan:</strong> B29-08E (Batas infinite dimension) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kegagalan surjektivitas kontraksi menuju semua endomorfisme melalui operator identitas berpangkat tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>• setiap jumlah finite φi⊗wi punya image finite-dimensional; • identity infinite rank tidak tercapai; • membatasi claim onto</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Citra kontraksi tensor aljabar pada ruang berdimensi tak hingga hanya terdiri dari operator berpangkat hingga karena tiap tensor adalah jumlah hingga tensor murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) citra ΦT berada rentangan(w1, …, wr), yang berdimensi hingga; Pada data span(e1,e2,e3), hitung kembali nilai 3 dari definisi. 2) identitas V mempunyai citra V tak hingga, maka tidak di citra Φ;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembatasan identitas pada span(e1,e2,e3) mempunyai peringkat 3=3, dan peringkat identitas ruang tak hingga tidak terbatas. Latihan: Buktikan untuk setiap n bahwa pembatasan pada span(e1,…,en) berperingkat n</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: V infinite-dimensional; hanya finite-rank operators berada pada image tensor-Hom biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08A; Pemakai: —; Orientasi: Kegagalan surjektivitas di B29-08E membatasi identifikasi tensor-Hom sebelum bentuk bilinear dibahas di B29-09A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 9: Bentuk bilinear dan perubahan basis</h2></summary>
  <p><strong>Catatan:</strong> Bentuk adalah covariant tensor, bukan endomorphism tanpa identifikasi tambahan. Definisi Bab: b:V×V→k; B=(b(ei, ej)); V*⊗V*≅Bil(V×V, k). Batas Bab: Kongruensi matrix bukan similarity umum.</p>

  <details>
  <summary><h3>A. Bilinear form sebagai tensor dual</h3></summary>
  <p><strong>Catatan:</strong> B29-09A (Bilinear form sebagai tensor dual) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekonstruksi bentuk bilinear dari tensor dualnya dan memeriksa nilai pada vektor umum.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan b=ΣBij εi⊗εj; • memeriksa evaluasi; • membedakan b dari vector tensor</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk bilinear pada ruang berdimensi hingga direpresentasikan tensor dua ruang dual dengan koefisien yang sama dengan nilai bentuk pada pasangan basis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan tensor β=ΣBij εi⊗εj; Pada data B=[[1,2],[0,3]], x=(1,2), y=(3,4), hitung kembali nilai 35 dari definisi. 2) Evaluasi β(x, y)=ΣBij xi yj=b(x, y), memakai ekspansi basis dua slot;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk B=[[1,2],[0,3]], x=(1,2), y=(3,4), bentuk xᵀBy bernilai 1·11+2·12=35. Latihan: Hitung B sebagai tensor εi⊗εj dan verifikasi nilai melalui empat pasangan basis</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A; Pemakai: B29-09B, B29-09C, B29-09D, B29-09E; Orientasi: Representasi bentuk pada B29-09A menyediakan matriks dua slot yang ditransformasikan di B29-09B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Transformasi dua slot</h3></summary>
  <p><strong>Catatan:</strong> B29-09B (Transformasi dua slot) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan aturan kongruensi matriks bentuk dengan menyubstitusikan koordinat kedua masukan secara eksplisit.</p>

  <h4>Poin bahasan</h4>
  <p>• mengganti basis dengan matrix P; • menghitung xold=Pxnew; • memperoleh Bnew=PᵀBP</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergantian basis serentak pada kedua slot bentuk bilinear mengubah matriksnya melalui kongruensi, bukan melalui keserupaan matriks operator satu slot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi xlama=Pxbaru dan ylama=Pybaru dalam xᵀBy; Pada data B=I2 dan P=[[1,1],[0,1]], hitung kembali nilai 2 dari definisi. 2) Koefisien baru xbaruᵀ(PᵀBP)ybaru, bukan P⁻¹BP;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk B=I2 dan P=[[1,1],[0,1]], entri kanan bawah PᵀBP adalah 1·1+1·1=2. Latihan: Kalikan PᵀBP secara penuh lalu periksa mengapa hasilnya kongruensi, bukan keserupaan</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Transformasi dua slot": kesimpulan dibatasi pada fokus mengganti basis dengan matrix P;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-09A; Pemakai: —; Orientasi: Kongruensi B29-09B mengarahkan perhitungan kernel yang membentuk radikal pada B29-09C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Radical kiri dan kanan</h3></summary>
  <p><strong>Catatan:</strong> B29-09C (Radical kiri dan kanan) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kedua radikal dari kernel matriks yang sesuai dan memberikan contoh ketika kedua subruang berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan kernel maps ke dual; • menghitung dua nullspaces; • menyebut nondegenerate iff invertible</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Radikal kiri dan kanan bentuk bilinear adalah himpunan vektor yang menghasilkan nol terhadap seluruh masukan pada slot lawan, masing-masing merupakan subruang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan dua sistem linear masing-masing transpose dan ordinary B; Pada data B=[[0,1],[0,0]], hitung kembali nilai 0 dari definisi. 2) Untuk B=[[0, 1], [0, 0]], diperoleh x1=0, y2=0 sehingga radicals berbeda;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: B=[[0,1],[0,0]] mengirim e1 ke nol sebab komponen pertama 0·1+1·0=0. Latihan: Selesaikan Bx=0 dan Bᵀy=0 secara terpisah untuk memperoleh kedua radikal</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Radical kiri dan kanan": kesimpulan dibatasi pada fokus mendefinisikan kernel maps ke dual;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-09A; Pemakai: —; Orientasi: Radikal kiri-kanan B29-09C memberi contoh ketaksimetrian yang dibedakan dari alternating di B29-09D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Symmetric versus alternating</h3></summary>
  <p><strong>Catatan:</strong> B29-09D (Symmetric versus alternating) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan simetri dan sifat alternating melalui koefisien diagonal serta contoh di karakteristik dua.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji Bᵀ=B dan b(v, v)=0; • memeriksa diagonal dan tanda; • menangani char2 terpisah</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk simetris mempertahankan nilai ketika masukan ditukar, sedangkan bentuk alternating bernilai nol pada diagonal dan memaksakan relasi tanda pertukaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Symmetry diuji dengan Bᵀ=B; Pada data b(e1,e1)=1·1, hitung kembali nilai 1 dari definisi. 2) alternating diuji dengan Bii=0 dan Bij+Bji=0; pada F2, I2 memenuhi symmetry tetapi b(e1, e1)=1;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di F2 untuk I2, b(e1,e1)=1·1=1 walau matriksnya simetris. Latihan: Periksa diagonal kedua basis dan jelaskan mengapa symmetry tidak memaksa sifat alternating</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: Alternating harus diuji termasuk diagonal; skew saja cukup hanya ketika2 invertible.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-09A; Pemakai: B29-09E; Orientasi: Kriteria diagonal B29-09D menjadi hipotesis pemisahan transpose pada B29-09E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Transposisi bentuk</h3></summary>
  <p><strong>Catatan:</strong> B29-09E (Transposisi bentuk) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kedua proyeksi bentuk dan menunjukkan mengapa pembagian dua membatasi karakteristik medan.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim b ke bᵗ(x, y)=b(y, x); • mengidentifikasi flip dua dual factors; • memisahkan dua eigenspaces bila 2 invertible</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Transposisi bentuk menukar kedua slot, dan ketika dua invertibel setiap bentuk terurai menjadi jumlah bagian simetris dan bagian skew secara unik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk b+=(b+bᵗ)/2, b−=(b−bᵗ)/2; Pada data B12+B21=0+1=1, hitung kembali nilai 1 dari definisi. 2) Periksa b+ᵗ=b+, b−ᵗ=−b− dan b=b++b−;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk B=[[0,1],[0,0]], dua kali entri atas b+ adalah B12+B21=0+1=1. Latihan: Hitung bagian skew dan pastikan b=b++b− tanpa membagi dua di karakteristik dua</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: 2 invertible dalam k; formula pembagian tidak digunakan di char2.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-09A, B29-09D; Pemakai: —; Orientasi: Penguraian transpose B29-09E menutup perbandingan bentuk sebelum T(V) dibangun dengan perkalian bebas di B29-10A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 10: Tensor algebra bergradasi</h2></summary>
  <p><strong>Catatan:</strong> Concatenation memperluas map linear menjadi homomorfisme algebra. Definisi Bab: T(V)=⊕r≥0 V⊗r, V⊗0=k; multiplication concatenation. Batas Bab: Direct sum berarti finite support; bukan tensor completion.</p>

  <details>
  <summary><h3>A. Grade nol dan satu</h3></summary>
  <p><strong>Catatan:</strong> B29-10A (Grade nol dan satu) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan peran satuan dan vektor pembangkit serta menentukan derajat hasil kali tanpa mengidentifikasinya dengan ruang asal.</p>

  <h4>Poin bahasan</h4>
  <p>• mengenali unit1∈k dan V⊂T(V); • membedakan degree dengan scalar; • menentukan product degree</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar tensor adalah jumlah langsung semua pangkat tensor suatu ruang, dengan medan sebagai komponen derajat nol dan penggabungan sebagai perkalian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil unit1 di grade0 dan vektor v di grade1; Pada data 1+1, hitung kembali nilai 2 dari definisi. 2) penggabungan v·w ada pada V⊗2; tidak diidentifikasi dengan vektor V tanpa peta tambahan;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua unsur derajat satu pada T(V) menghasilkan kata berderajat 1+1=2. Latihan: Tentukan derajat hasil kali tiga vektor dan sebutkan ruang tensor tempatnya berada</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D; Pemakai: B29-10B; Orientasi: Derajat hasil kali pada B29-10A menjadi data yang dibutuhkan untuk membuktikan associativity di B29-10B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Asosiativitas concatenation</h3></summary>
  <p><strong>Catatan:</strong> B29-10B (Asosiativitas concatenation) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan asosiativitas perkalian aljabar tensor untuk kata murni lalu jumlah hingga kata.</p>

  <h4>Poin bahasan</h4>
  <p>• mengecek urutan pure words; • memperluas bilinear; • memakai reassociation</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggabungan kata tensor menyusun faktor secara berurutan, sehingga dua pengelompokan tiga kata menghasilkan urutan faktor identik sebelum perluasan bilinear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk kata u=v1⊗…⊗vr, v=w1⊗…⊗ws, dan w=z1⊗…⊗zt, hitung (uv)w dan u(vw) sebagai penggabungan tiga daftar berurutan yang sama; Pada data (e1e2)e1=e1(e2e1), hitung kembali nilai 1 dari definisi. 2) Bentangkan a=Σi ai ui, b=Σj bj vj, c=Σl cl wl menjadi jumlah hingga; kedua hasil (ab)c dan a(bc) mempunyai suku ai bj cl ui vj wl yang sama;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam T(Q²), kata e1e2e1 muncul pada kedua pengelompokan (e1e2)e1=e1(e2e1), jadi koefisiennya=1. Latihan: Hitung hasil kali tiga jumlah hingga dan cocokan koefisien setiap kata berurutan</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Asosiativitas concatenation": kesimpulan dibatasi pada fokus mengecek urutan pure words;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10A; Pemakai: B29-10C, B29-10D, B29-11A, B29-13A; Orientasi: Asosiativitas penggabungan kata B29-10B menopang perluasan peta pembangkit ke aljabar pada B29-10C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Universal algebra map</h3></summary>
  <p><strong>Catatan:</strong> B29-10C (Universal algebra map) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi homomorfisme universal bersatuan dan membuktikan keunikannya dari citra ruang pembangkit.</p>

  <h4>Poin bahasan</h4>
  <p>• memperluas f:V→A ke word products; • memeriksa multiplication; • uniqueness karena V generates</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta universal aljabar tensor memperluas peta linear pembangkit menjadi homomorfisme aljabar bersatuan tunggal melalui perkalian citra setiap faktor tensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Multilinear product A memberi linear peta pada setiap tensor derajat, termasuk1↦1A; Pada data peta pembangkit mengirim e1↦2X, hitung kembali nilai 4 dari definisi. 2) penggabungan kata menjaga multiplication; pembangkit V memaksa keunikan;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika peta pembangkit mengirim e1↦2X, citra kata e1e1 ialah 4X² dan koefisiennya 2·2=4. Latihan: Periksa bahwa citra unit tetap 1 dan hasil kali kata dihormati untuk e1e2</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Universal algebra map": kesimpulan dibatasi pada fokus memperluas f:V→A ke word products;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D, B29-10B; Pemakai: B29-10E, B29-11B; Orientasi: Peta universal B29-10C mempertahankan perkalian, yang memungkinkan B29-10D mendeteksi komutator tak nol. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Tidak commutative umum</h3></summary>
  <p><strong>Catatan:</strong> B29-10D (Tidak commutative umum) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi komutator tensor yang tak nol menggunakan fungsional koefisien dan hipotesis kebebasan vektor.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai basis tensor degree2; • membedakan e1e2 dan e2e1; • memberi commutator nonzero</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketakkomutatifan aljabar tensor muncul karena urutan faktor dipertahankan, sehingga dua kata dengan faktor bebas pada urutan berlawanan tetap berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan coordinate fungsional ε1⊗ε2 pada selisih keduanya; Pada data e1e2−e2e1, hitung kembali nilai 1 dari definisi. 2) Hasil1−0=1, maka komutator tak nol bila e1, e2 independent;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada komutator e1e2−e2e1, koefisien kata e1e2 ialah 1−0=1. Latihan: Uji fungsional koefisien pada kedua urutan kata untuk menunjukkan hasil tidak nol</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Tidak commutative umum": kesimpulan dibatasi pada fokus memakai basis tensor degree2;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10B; Pemakai: —; Orientasi: Kata yang tidak komutatif pada B29-10D tetap berderajat, sifat yang diangkat oleh peta bergradasi B29-10E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Map bergradasi</h3></summary>
  <p><strong>Catatan:</strong> B29-10E (Map bergradasi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan peta terinduksi mempertahankan derajat, perkalian, dan satuan menggunakan dukungan derajat hingga.</p>

  <h4>Poin bahasan</h4>
  <p>• memperluas f ke T(f); • memeriksa setiap degree; • membedakan ideal homogeneous dan sembarang</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta bergradasi aljabar tensor bekerja pada tiap pangkat tensor melalui transformasi linear yang sama pada semua faktor dan mempertahankan komponen skalar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dari peta linear f:V→W, tetapkan F_r(v1⊗…⊗vr)=f(v1)⊗…⊗f(vr) dan F_0=id_k, lalu jumlahkan F_r pada elemen dengan dukungan derajat hingga; Pada data f(e1)=2w1+3w2, hitung kembali nilai 4 dari definisi. 2) Periksa F_(r+s)(uv)=F_r(u)F_s(v) pada tensor murni u, v; bentangkan jumlah hingga untuk memperoleh F(ab)=F(a)F(b) dan F(1)=1 tanpa mencampur derajat;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika f(e1)=2w1+3w2, peta bergradasi pada e1e1 memberi koefisien w1w1 sebesar 2·2=4. Latihan: Hitung citra e1e2 serta periksa bahwa derajat dua tidak bercampur dengan komponen skalar</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Map bergradasi": kesimpulan dibatasi pada fokus memperluas f ke T(f);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10C; Pemakai: —; Orientasi: Peta bergradasi B29-10E membawa tensor algebra menuju hasil bagi simetris yang dimulai di B29-11A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 11: Symmetric algebra sebagai pembanding</h2></summary>
  <p><strong>Catatan:</strong> Commutativity dipaksakan melalui ideal, tidak melalui pembagian factorial. Definisi Bab: S(V)=T(V)/(vw−wv), Sr grade r. Batas Bab: Field arbitrary; symmetrizer(1/r!) hanya bila r! invertible.</p>

  <details>
  <summary><h3>A. Relasi symmetric</h3></summary>
  <p><strong>Catatan:</strong> B29-11A (Relasi symmetric) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bentuk monomial terurut dari relasi pertukaran tanpa menyamakan hasil bagi dengan tensor semula.</p>

  <h4>Poin bahasan</h4>
  <p>• menurunkan uv=vu pada quotient; • menyortir words; • memperoleh monomial spanning</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar simetris adalah hasil bagi aljabar tensor oleh ideal relasi pertukaran, sehingga kata yang berbeda hanya pada urutan faktor memiliki citra sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Di hasil bagi tukar neighboring letters memakai uv=vu; Pada data e2e1−e1e2, hitung kembali nilai 0 dari definisi. 2) Inversion count turun setiap pertukaran, sehingga kata berurutan rentangan Sr;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam hasil bagi simetris, kelas e2e1−e1e2 mempunyai koefisien 1−1=0. Latihan: Urutkan e3e1e2 memakai relasi pertukaran dan catat banyaknya inversi</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10B; Pemakai: B29-11B, B29-11D; Orientasi: Relasi pertukaran B29-11A memungkinkan kata diurutkan dan mengantar model polinomial B29-11B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Model polynomial</h3></summary>
  <p><strong>Catatan:</strong> B29-11B (Model polynomial) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan isomorfisme aljabar simetris dan polinomial melalui dua homomorfisme yang saling invers pada pembangkit.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim ei ke Xi; • membangun inverse polynomial map; • membuktikan independence monomials</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model polinomial aljabar simetris mengirim basis ruang pembangkit ke variabel komutatif dan menghubungkan monomial dengan kelas kata tensor terurut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) peta T(V)→k[X1, …, Xn] membunuh J sehingga turun ke S(V); Pada data X=2,Y=3, hitung kembali nilai 16 dari definisi. 2) peta balik Xi↦[ei] menjaga komutativitas; komposisi identitas pada pembangkit memberi isomorfisme;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model polinomial mengirim X²+2XY pada X=2,Y=3 menjadi 2²+2·2·3=16. Latihan: Tentukan nilai X²+2XY di titik (−1,4) dan cocokan dengan citra kelas kata</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Model polynomial": kesimpulan dibatasi pada fokus mengirim ei ke Xi;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10C, B29-11A; Pemakai: B29-11C; Orientasi: Isomorfisme polinomial B29-11B memberi basis monomial untuk menghitung dimensi di B29-11C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Dimensi symmetric degree</h3></summary>
  <p><strong>Catatan:</strong> B29-11C (Dimensi symmetric degree) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dimensi komponen simetris dan memisahkan kasus ruang pembangkit nol dari rumus umum.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung exponent nonnegative berjumlah r; • memakai stars-and-bars dim Sr(kⁿ)=binomial(n+r−1, r) untuk n≥1; • menyatakan kasus n=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen homogen aljabar simetris mempunyai basis monomial dengan jumlah eksponen tetap, yang dihitung melalui komposisi lemah bilangan derajat tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasangkan monomial X1^a1…Xn^an dengan weak komposisi r; Pada data dim V=2 dan derajat 3, hitung kembali nilai 4 dari definisi. 2) Untuk n≥1 jumlahnya binomial(n+r−1, r); pada n=0 hanya grade0 yang berdimensi1;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dim V=2 dan derajat 3, banyak monomial adalah (2+3−1)(2+3−2)/2=4. Latihan: Daftarkan empat weak compositions dari 3 ke dua indeks dan pasangkan dengan monomial</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dimensi symmetric degree": kesimpulan dibatasi pada fokus menghitung exponent nonnegative berjumlah r;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-11B; Pemakai: —; Orientasi: Hitungan monomial B29-11C menjelaskan ukuran grade, sementara B29-11D membangun proyeksi simetris ketika faktorial invertibel. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Symmetrizer terbatas</h3></summary>
  <p><strong>Catatan:</strong> B29-11D (Symmetrizer terbatas) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa idempotensi simetrisasi dan menjelaskan kapan normalisasi faktorial tidak tersedia.</p>

  <h4>Poin bahasan</h4>
  <p>• merata-ratakan permutasi r factors bila r! invertible; • memeriksa projection; • menolak formula di characteristic pembagi r!</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator simetrisasi merata-ratakan semua permutasi faktor tensor ketika faktorial derajat invertibel, menghasilkan proyeksi ke tensor invariant terhadap permutasi tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Reindex sum menunjukkan PσEr=Er dan Er²=Er; Pada data 2·(1/2)=1, hitung kembali nilai 1 dari definisi. 2) Er mematikan permutasi differences dan mengidentifikasi hasil bagi simetris dengan citra Er;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Q, dua kali koefisien e1⊗e2 dalam E2(e1⊗e2) adalah 2·(1/2)=1. Latihan: Hitung E2 pada e2⊗e1 dan periksa idempotensi tanpa menganggap pembagian dua berlaku di F2</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: r! invertible di k; quotient S(V) sendiri tetap terdefinisi di semua characteristic.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-11A; Pemakai: —; Orientasi: Operator B29-11D membandingkan quotient simetris dengan exterior, pembedaan yang diringkas di B29-11E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Symmetric bukan exterior</h3></summary>
  <p><strong>Catatan:</strong> B29-11E (Symmetric bukan exterior) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan relasi symmetric dan exterior melalui square vektor serta dimensi komponen homogen.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan relasi v² pada dua quotient; • menghitung degree2 dimensions; • menyatakan apa yang hilang</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar symmetric memaksakan uv=vu, sedangkan aljabar exterior memaksakan v²=0 untuk setiap v. Kedua hasil bagi tensor algebra mempunyai komponen homogen yang umumnya berbeda. Notasi lokal: S²(k²) dan Λ²(k²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Basis simetris adalah e1², e1e2, e2²; Pada data 3−1=2, hitung kembali nilai 2 dari definisi. 2) eksterior membunuh kedua squares dan mengidentifikasi e2e1=−e1e2, menyisakan satu basis;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Q², dim S²=3 dan dim Λ²=1, sehingga selisih dimensi 3−1=2. dengan klaim akhir 3−1=2. Latihan: Hitung citra (e1+e2)² pada dua hasil bagi dan jelaskan sumber perbedaan.</p>

  <h4>Batas Cakupan</h4>
  <p>V=Q² pada perhitungan dimensi; kedua konstruksi juga didefinisikan pada characteristic dua dengan relasi masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: —; Orientasi: Kontras diagonal B29-11E memotivasi definisi alternating B29-12A tanpa mengandalkan karakteristik medan; Catatan: Uji data 3−1=2 memakai definisi Symmetric bukan exterior; hitungan eksak harus memberi 2. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 12: Alternating multilinear</h2></summary>
  <p><strong>Catatan:</strong> Relasi v∧v=0 adalah aksioma yang aman pada characteristic2. Definisi Bab: a:Vr→U alternating bila nol saat dua argumen sama; sign permutation diturunkan. Batas Bab: Tidak mengganti alternating hanya dengan skew di char2.</p>

  <details>
  <summary><h3>A. Dua argumen sama</h3></summary>
  <p><strong>Catatan:</strong> B29-12A (Dua argumen sama) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus suku berindeks berulang melalui syarat diagonal tanpa menggunakan pembagian dua.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai definisi alternating; • menguji diagonal; • memperluas nilai basis</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta alternating bernilai nol pada setiap masukan dengan dua slot sama, dan syarat ini dipertahankan ketika slot lain dibekukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil bentuk alternating a:V^r→k dan masukan dengan vi=vj untuk i≠j; substitusikan ke syarat diagonal sehingga a(v1, …, vr)=0 tanpa membagi skalar 2; Pada data v=(1,2), hitung kembali nilai 0 dari definisi. 2) Bentangkan setiap vi=Σm cim em menggunakan multilinearitas; setiap suku dengan dua indeks basis sama bernilai 0 sehingga hanya indeks berbeda yang perlu dijumlahkan;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Determinan dua kolom sama pada v=(1,2) ialah 1·2−2·1=0, sesuai syarat alternating. Latihan: Gunakan multilinearitas untuk menunjukkan setiap suku berindeks berulang lenyap pada bentuk berderajat tiga</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-01C; Pemakai: B29-12B, B29-12D; Orientasi: Syarat diagonal di B29-12A adalah titik awal polarisasi yang menurunkan tanda pertukaran di B29-12B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Swap dari polarization</h3></summary>
  <p><strong>Catatan:</strong> B29-12B (Swap dari polarization) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan aturan pertukaran tanda pada semua karakteristik dengan membentangkan empat suku diagonal.</p>

  <h4>Poin bahasan</h4>
  <p>• mengevaluasi dua slot u+v yang sama; • membatalkan diagonal; • memperoleh a(., u, v, .)=-a(., v, u, .)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Polarisasi diagonal alternating menurunkan hukum perubahan tanda pertukaran dengan mengevaluasi jumlah dua vektor pada dua slot dan membatalkan nilai diagonal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kembangkan nilai nol a(…, u+v, …, u+v, …) menjadi empat suku; Pada data a(e1,e2)+a(e2,e1), hitung kembali nilai 0 dari definisi. 2) Dua diagonal nol, jadi dua cross suku jumlah nol; inilah pertukaran tanda tanpa pembagian2;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk determinant, a(e1,e2)+a(e2,e1)=1+(−1)=0 setelah ekspansi diagonal. Latihan: Bentangkan a(u+v,u+v)=0 dan pisahkan dua suku silang tanpa membagi dua</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Swap dari polarization": kesimpulan dibatasi pada fokus mengevaluasi dua slot u+v yang sama;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12A; Pemakai: B29-12C; Orientasi: Tanda pertukaran B29-12B menggerakkan indeks berulang agar bersebelahan pada B29-12C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Repeated basis index</h3></summary>
  <p><strong>Catatan:</strong> B29-12C (Repeated basis index) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan lenyapnya suku berulang tanpa menganggap perubahan tanda sendiri sudah memaksa nilai nol.</p>

  <h4>Poin bahasan</h4>
  <p>• menukar posisi hingga index sama berdampingan; • alternating membuat nol; • menyortir index tersisa</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks basis berulang dalam evaluasi alternating menyebabkan nilai nol setelah dua salinan dibawa berdekatan melalui pertukaran dengan tanda yang sesuai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk a(e_i1, …, e_ir) dengan ip=iq dan p&lt;q, pindahkan e_iq ke dekat e_ip melalui pertukaran bersebelahan sambil mengalikan nilai dengan (−1)^(q−p−1); Pada data a(e2,e1,e2), hitung kembali nilai 0 dari definisi. 2) Setelah dua masukan sama bersebelahan, sifat alternating memberi nilai 0; faktor tanda tetap mengalikan nol sehingga suku awal juga nol, termasuk di karakteristik dua;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai determinant a(e2,e1,e2)=0 karena dua argumen berulang, jadi koefisien suku itu nol. Latihan: Tukar argumen bersebelahan sampai dua indeks sama berdekatan dan catat tanda setiap pertukaran</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Repeated basis index": kesimpulan dibatasi pada fokus menukar posisi hingga index sama berdampingan;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12B; Pemakai: B29-12E; Orientasi: Lenyapnya indeks berulang di B29-12C diuji pada karakteristik dua melalui contoh B29-12D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Char2 counterexample</h3></summary>
  <p><strong>Catatan:</strong> B29-12D (Char2 counterexample) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membantah identifikasi skew dengan alternating ketika karakteristik field dua.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil b(x, y)=xy pada F2; • skew karena −1=1; • diagonal b(1,1)=1 melanggar alternating</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk alternating harus bernilai nol saat dua argumen sama. Skew hanya mensyaratkan perubahan tanda pada pertukaran argumen, yang di karakteristik dua tidak lagi memaksa diagonal nol. Notasi lokal: b:F2×F2→F2, b(x, y)=xy.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Di F2 nilai−b(y, x)=b(x, y) karena −1=1; Pada data b(1,1)=1, hitung kembali nilai 1 dari definisi. 2) Akan tetapi b(1,1)=1, jadi skew tidak cukup menjadi alternating;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di F2, bentuk b(x, y)=xy memenuhi b(x, y)=−b(y, x) tetapi b(1,1)=1 sehingga tidak alternating. Latihan: Tuliskan tabel keempat nilai b dan periksa secara terpisah sifat bilinear, skew, dan diagonal nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Field F2 untuk counterexample; inferensi diagonal dari pembagian 2 tidak tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12A; Pemakai: B29-18C; Orientasi: Counterexample B29-12D menunjukkan diagonal nol tidak boleh diganti skew saja; B29-12E menyusun pemfaktoran bentuk alternating; Catatan: Uji data b(1,1)=1 memakai definisi Char2 counterexample; hitungan eksak harus memberi 1. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Faktorisasi bentuk alternating</h3></summary>
  <p><strong>Catatan:</strong> B29-12E (Faktorisasi bentuk alternating) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi peta alternating dari nilai pada indeks basis meningkat dan memfaktorkannya melalui wedge.</p>

  <h4>Poin bahasan</h4>
  <p>• menentukan nilai pada tuple basis meningkat; • mengembangkan melalui signed permutations; • membuktikan uniqueness</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai peta alternating pada repeated basis indices nol dan pada urutan berbeda ditentukan tanda permutasi. Karena itu koefisien pada indeks meningkat memberi peta linear tunggal pada ΛrV. Notasi lokal: aI=a(e_i1, …, e_ir) untuk index meningkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis vi=Σj cij ej dan bentangkan a(v1, …, vr)=Σj1, …, jr c1j1…crjr a(e_j1, …, e_jr); hapus suku yang mempunyai dua indeks sama karena nilainya nol; Pada data a(e1+e2,e3)=−1+4=3, hitung kembali nilai 3 dari definisi. 2) Urutkan tiap indeks tersisa memakai tanda permutasi, lalu tetapkan A(e_i1∧…∧e_ir)=a(e_i1, …, e_ir) untuk i1&lt;…&lt;ir; perluasan linear A memenuhi A(v1∧…∧vr)=a(v1, …, vr);</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bentuk alternating dengan a(e1,e2)=2, a(e1,e3)=−1, a(e2,e3)=4 memberi a(e1+e2,e3)=−1+4=3. Latihan: Hitung a(e2+e3,e1−e2) melalui ekspansi basis.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis finite V tetap dan field Q pada angka contoh; diagonal nol tetap ditetapkan bila karakteristik berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04D, B29-12C; Pemakai: B29-13C; Orientasi: Faktorisasi B29-12E menjadi jembatan menuju ideal kuadrat yang mengonstruksi aljabar exterior di B29-13A; Catatan: Uji data a(e1+e2,e3)=−1+4=3 memakai definisi Faktorisasi bentuk alternating; hitungan eksak harus memberi 3. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 13: Exterior algebra dari ideal kuadrat</h2></summary>
  <p><strong>Catatan:</strong> Quotient homogeneous memaksakan square zero semua vector, bukan hanya basis tanpa cross relations. Definisi Bab: Λ(V)=T(V)/(v²:v∈V); wedge ditulis ∧; Λr grade r. Batas Bab: Untuk semua characteristic, pure v∧v=0.</p>

  <details>
  <summary><h3>A. Ideal diagonal</h3></summary>
  <p><strong>Catatan:</strong> B29-13A (Ideal diagonal) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan relasi kuadrat menghasilkan ideal homogen dan perkalian bergradasi yang turun dengan sah.</p>

  <h4>Poin bahasan</h4>
  <p>• membentuk two-sided ideal generated semua v²; • grade relations homogeneous; • mendefinisikan quotient algebra</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal diagonal exterior dibangkitkan kuadrat semua vektor pada derajat dua aljabar tensor dan bersifat homogen sehingga hasil baginya tetap bergradasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) pembangkit v² berada grade2 sehingga ideal homogen; Pada data e1²=0, hitung kembali nilai 0 dari definisi. 2) hasil bagi bergradasi mematikan setiap square dan mewarisi associative multiplication dari T(V);</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam hasil bagi exterior, kelas e1²=0 karena e1² termasuk pembangkit ideal diagonal. Latihan: Periksa bahwa ideal yang dibangkitkan v² homogen dan bahwa hasil bagi tetap mempunyai derajat</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-10B; Pemakai: B29-13B, B29-13C, B29-13E; Orientasi: Ideal diagonal B29-13A menghapus kuadrat dan menghasilkan relasi silang yang diturunkan di B29-13B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Cross relation exterior</h3></summary>
  <p><strong>Catatan:</strong> B29-13B (Cross relation exterior) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan antikomutativitas wedge dari relasi kuadrat termasuk di karakteristik dua.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai (u+v)²−u²−v²; • memperoleh uv+vu=0 dalam quotient; • tidak membagi2</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi silang exterior diperoleh dengan membentangkan kuadrat jumlah dua vektor dan menghapus kuadrat masing-masing vektor di dalam ideal diagonal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ketiga squares berada ideal I; Pada data e1∧e2+e2∧e1, hitung kembali nilai 0 dari definisi. 2) citra uv+vu nol dalam Λ(V), maka u∧v=−v∧u juga ketika char2;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari (e1+e2)²=0 dan e1²=e2²=0 diperoleh e1∧e2+e2∧e1=1+(−1)=0. Latihan: Turunkan aturan pertukaran untuk u∧v pada char2 tanpa menyimpulkan wedge menjadi simetris biasa</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Cross relation exterior": kesimpulan dibatasi pada fokus memakai (u+v)²−u²−v²;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-13A; Pemakai: B29-13E, B29-14A, B29-18C; Orientasi: Relasi silang B29-13B memberi aturan tanda bagi universal property alternating B29-13C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Universal alternating algebra</h3></summary>
  <p><strong>Catatan:</strong> B29-13C (Universal alternating algebra) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa hipotesis kuadrat citra sebelum menurunkan homomorfisme dari aljabar tensor ke aljabar exterior.</p>

  <h4>Poin bahasan</h4>
  <p>• memperluas linear f:V→A dengan f(v)²=0; • ideal masuk kernel; • faktor unik hom algebra</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat universal exterior memfaktorkan peta linear ke aljabar bersatuan yang mematikan kuadrat citra setiap vektor melalui hasil bagi ideal diagonal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) universal algebra peta T(f) mematikan semua pembangkit v² dari I; Pada data a(e1,e2), hitung kembali nilai 1 dari definisi. 2) Factor melalui Λ(V); keunikan mengikuti pembangkit V dan unit;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Determinan membentuk peta alternating dan memberi a(e1,e2)=1·1−0·0=1. Latihan: Verifikasi peta pada V² mematikan diagonal sebelum menurunkan homomorfisme aljabar exterior</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Universal alternating algebra": kesimpulan dibatasi pada fokus memperluas linear f:V→A dengan f(v)²=0;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12E, B29-13A; Pemakai: B29-13D; Orientasi: Peta universal B29-13C memastikan transformasi linear turun ke exterior, yang diformalkan B29-13D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Functor exterior</h3></summary>
  <p><strong>Catatan:</strong> B29-13D (Functor exterior) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan peta exterior terdefinisi pada kelas hasil bagi dan mempertahankan komposisi serta derajat.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim v₁∧.∧vr ke f(v₁)∧.∧f(vr); • memeriksa ideal square; • komposisi terjaga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta exterior suatu transformasi linear diperoleh dari peta aljabar tensor yang mengirim ideal kuadrat domain ke ideal kuadrat kodomain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tensor peta T(f) mengirim v² ke f(v)², sehingga preserves square ideal; Pada data Λ²f(e1∧e3), hitung kembali nilai 0 dari definisi. 2) terinduksi hasil bagi peta menjaga derajat dan komposisi pada pembangkit wedges;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyeksi f:Q³→Q² mengirim e3 ke nol, maka Λ²f(e1∧e3)=0·1=0. Latihan: Hitung citra e1∧e2 dan e2∧e3 untuk membedakan pasangan yang bertahan dan yang lenyap</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Functor exterior": kesimpulan dibatasi pada fokus mengirim v₁∧.∧vr ke f(v₁)∧.∧f(vr);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06A, B29-13C; Pemakai: B29-15B, B30-16D; Orientasi: Functor exterior B29-13D menjaga derajat, lalu B29-13E memakai relasi kuadrat untuk meniadakan grade tinggi. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Grade degree tinggi</h3></summary>
  <p><strong>Catatan:</strong> B29-13E (Grade degree tinggi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan lenyapnya seluruh komponen derajat tinggi melalui prinsip banyaknya indeks dan keluarga perentang.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai repeated index untuk r&gt;n; • menunjukkan ΛrV=0; • membedakan total algebra dan grade tunggal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen exterior berderajat lebih besar dari dimensi ruang adalah nol karena setiap suku ekspansi basis mempunyai indeks yang berulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kembangkan r factors dalam n-element basis; Pada data dim V=3, hitung kembali nilai 0 dari definisi. 2) Pigeonhole memberi berulang index setiap suku, semuanya nol; karena suku rentangan, ΛrV=0;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dim V=3, setiap wedge empat basis memuat indeks berulang sehingga dim Λ⁴V=0. Latihan: Tunjukkan pigeonhole untuk empat indeks yang dipilih dari {1,2,3} dan hubungkan dengan relasi kuadrat</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Grade degree tinggi": kesimpulan dibatasi pada fokus memakai repeated index untuk r&gt;n;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-13A, B29-13B; Pemakai: —; Orientasi: Batas derajat di B29-13E membatasi daftar wedge yang perlu diurutkan pada B29-14A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 14: Basis wedge dan sign model</h2></summary>
  <p><strong>Catatan:</strong> Model subset membuktikan independence yang tidak diberi bukti di dokumentasi software. Definisi Bab: eI=e_i1∧...∧e_ir, index meningkat; product subset nol jika overlap, lainnya sign inversions. Batas Bab: Sign−1=1 di char2 tetapi overlap tetap nol.</p>

  <details>
  <summary><h3>A. Spanning wedge terurut</h3></summary>
  <p><strong>Catatan:</strong> B29-14A (Spanning wedge terurut) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan wedge umum sambil mencatat tanda dan memisahkan argumen perentangan dari kebebasan linear.</p>

  <h4>Poin bahasan</h4>
  <p>• menyortir index; • meniadakan repeated index; • menulis kombinasi eI</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wedge basis terurut adalah hasil kali anggota basis dengan indeks meningkat, yang merentang komponen exterior melalui pertukaran bertanda dan penghapusan pengulangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk hasil kali e_i1∧…∧e_ir, tukar setiap pasangan bersebelahan yang tidak terurut memakai ej∧ei=−ei∧ej sambil mencatat setiap faktor tanda; Pada data e3∧e1, hitung kembali nilai -1 dari definisi. 2) Jika dua indeks sama muncul, pindahkan keduanya berdekatan dan gunakan ei∧ei=0; jika tidak, hasilnya ±e_j1∧…∧e_jr dengan j1&lt;…&lt;jr, sehingga suku terurut merentang;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertukaran satu pasang memberi e3∧e1=−e1∧e3 dengan koefisien=−1. Latihan: Urutkan e3∧e1∧e2 dan hitung tanda total dari jumlah inversinya</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-13B; Pemakai: B29-14B, B29-14C, B29-14E, B29-15E; Orientasi: Aturan pertukaran di B29-14A merentangkan wedge terurut, dan B29-14B memberi model subset untuk melacak tanda. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Model subset asosiatif</h3></summary>
  <p><strong>Catatan:</strong> B29-14B (Model subset asosiatif) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi asosiativitas model subset melalui penghitungan inversi dan pemeriksaan kasus irisan.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung inversion counts gabungan; • menunjukkan dua grouping memberi sign sama; • memakai overlap untuk kasus nol</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model subset exterior memakai satu vektor basis untuk setiap subset indeks dan perkalian bertanda menurut jumlah inversi, dengan hasil nol jika subset beririsan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi I, J, K yang saling lepas, hitung inv(I, J)+inv(I∪J, K)=inv(I, J)+inv(I, K)+inv(J, K) sebagai jumlah pasangan indeks yang melintasi urutan; Pada data e2⋆e1, hitung kembali nilai -1 dari definisi. 2) Bandingkan dengan inv(J, K)+inv(I, J∪K) yang memberi jumlah sama; tanda kedua pengelompokan sama, sedangkan irisan tak kosong membuat keduanya 0 oleh aturan perkalian model subset;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam model subset, e2⋆e1=−e1∧e2 karena terdapat satu inversi, jadi koefisiennya 0−1=−1. Latihan: Hitung tanda produk subset {1,3}⋆{2} dengan menjumlahkan inversi yang melintasi blok</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Model subset asosiatif": kesimpulan dibatasi pada fokus menghitung inversion counts gabungan;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14A; Pemakai: B29-14C; Orientasi: Asosiativitas model B29-14B memungkinkan pemetaan wedge ke basis subset yang membuktikan independence di B29-14C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Independence melalui model</h3></summary>
  <p><strong>Catatan:</strong> B29-14C (Independence melalui model) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup celah antara perentangan dan basis dengan membangun peta ke model independen yang memenuhi relasi kuadrat.</p>

  <h4>Poin bahasan</h4>
  <p>• membuat algebra basis formal subsets; • vector squares nol melalui cancellation; • universal quotient map memberi independence</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian kebebasan wedge melalui model subset memetakan wedge terurut ke vektor basis subset berbeda sehingga setiap relasi linear dapat diuji koefisiennya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada subset algebra, v=Σai u{i} memenuhi v²=0 dari diagonal nol dan cross cancellations; Pada data dim Λ²(Q³)=3, hitung kembali nilai 3 dari definisi. 2) peta Λ(V)→A mengirim wedges meningkat ke basis uI, sehingga setiap linear relation koefisien nol;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga citra subset {1,2},{1,3},{2,3} menjadi basis berbeda sehingga dim Λ²(Q³)=3. Latihan: Terapkan peta ke model subset untuk menolak relasi linear di antara tiga wedge tersebut</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Independence melalui model": kesimpulan dibatasi pada fokus membuat algebra basis formal subsets;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14A, B29-14B; Pemakai: B29-14D, B29-14E, B29-15E; Orientasi: Basis di B29-14C membuka hitungan binomial per grade pada B29-14D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Dimensi grade dan total</h3></summary>
  <p><strong>Catatan:</strong> B29-14D (Dimensi grade dan total) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi setiap derajat exterior dan jumlah seluruh derajat dari model subset.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung subsets ukuran r; • memperoleh binomial(n, r); • menjumlahkan menjadi 2ⁿ</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis ΛrV diindeks subset ukuran r dari basis V, sehingga dimensinya binomial(n, r). Aljabar exterior total adalah jumlah langsung semua derajat, dengan dimensi 2^n jika dim V=n. Notasi lokal: dim ΛrV=binomial(n, r).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung subsets I ukuran r pada basis eksterior; Pada data 1+4+6+4+1=16, hitung kembali nilai 16 dari definisi. 2) Jumlahkan semua r:Σr binomial(n, r)=2ⁿ; untuk n=4, grade2 mempunyai6 basis;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk V=Q⁴, dimensi grade 0 sampai 4 memberi 1+4+6+4+1=16. dengan klaim akhir 1+4+6+4+1=16. Latihan: Daftar enam wedge basis derajat dua dan buktikan grade lima kosong.</p>

  <h4>Batas Cakupan</h4>
  <p>n finite dan 0≤r≤n untuk koefisien nonzero; derajat nol memiliki basis scalar 1.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14C; Pemakai: B29-15A, B29-15D, B29-16A, B29-18D; Orientasi: Hitungan dimensi B29-14D memastikan komponen mana yang memuat top wedge sebelum ekspansi di B29-14E; Catatan: Uji data 1+4+6+4+1=16 memakai definisi Dimensi grade dan total; hitungan eksak harus memberi 16. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Ekspansi wedge eksplisit</h3></summary>
  <p><strong>Catatan:</strong> B29-14E (Ekspansi wedge eksplisit) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspansi wedge kombinasi linear dan mengurutkan indeks dengan tanda yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>• mengalikan bilinear; • menghapus diagonal; • mengumpulkan signs</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi wedge memakai bilinearitas kemudian relasi ei∧ei=0 dan ej∧ei=−ei∧ej. Basis eij selalu diambil dengan i&lt;j agar setiap koefisien dapat dibandingkan. Notasi lokal: e12=e1∧e2, e13, e23.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kembangkan (e1+e2)∧(e2+e3) menjadi e12+e13+e22+e23; Pada data koefisien e13=6, hitung kembali nilai 6 dari definisi. 2) e22=0, maka koefisien tiga basis tersisa semuanya1;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspansi (2e1+e2)∧(e1+3e3) memberi −e12+6e13+3e23, sehingga koefisien e13=6. Latihan: Hitung (e1−e3)∧(e2+e3) dalam basis e12,e13,e23.</p>

  <h4>Batas Cakupan</h4>
  <p>V=Q³ dan derajat dua pada contoh; tanda minus dipahami sebagai skalar field, bukan urutan baru pada basis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14A, B29-14C; Pemakai: B29-16B; Orientasi: Koefisien eksplisit B29-14E memberi cara membaca tindakan linear pada top degree di B29-15A; Catatan: Uji data koefisien e13=6 memakai definisi Ekspansi wedge eksplisit; hitungan eksak harus memberi 6. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 15: Top wedge dan determinant</h2></summary>
  <p><strong>Catatan:</strong> Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi. Definisi Bab: dim V=n, ω=e1∧...∧en; Λn f(ω)=det(f)ω. Batas Bab: Definisi determinant dasar Buku10 dipakai, bukan dibangun ulang penuh.</p>

  <details>
  <summary><h3>A. Top degree satu dimensi</h3></summary>
  <p><strong>Catatan:</strong> B29-15A (Top degree satu dimensi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi komponen tertinggi sebagai ruang satu dimensi dan menangani pergantian generator garis itu.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai basis wedge; • menunjukkan ΛnV=kω; • memilih orientation basis tanpa geometri</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat exterior tertinggi ruang berdimensi hingga adalah garis yang dibangkitkan wedge semua anggota basis, dengan koefisien unik untuk setiap elemennya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Basis ΛnV hanya satu wedge meningkat ω; Pada data dim Λ³V=1, hitung kembali nilai 1 dari definisi. 2) Setiap top-derajat element adalah aω secara unik; ganti basis hanya mengganti pembangkit garis;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk V=Q³, garis top Λ³V dibangkitkan e1∧e2∧e3 sehingga dim Λ³V=1. Latihan: Nyatakan koefisien unik setiap elemen top-degree relatif terhadap generator itu</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14D; Pemakai: B29-15B; Orientasi: Garis top B29-15A memberi tempat satu skalar tindakan, yang dihitung sebagai determinan pada B29-15B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Coefficient determinant</h3></summary>
  <p><strong>Catatan:</strong> B29-15B (Coefficient determinant) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperoleh rumus determinan bertanda dari ekspansi wedge dan memeriksa konvensi kolom matriks.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan f(e1)∧.∧f(en); • hanya permutasi survive; • coefficient signed sum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Determinan suatu endomorfisme adalah koefisien tindakannya pada garis exterior tertinggi, dihitung dari suku permutasi ekspansi citra seluruh anggota basis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kembangkan f(e1)∧…∧f(en); suku dengan index berulang nol; Pada data A=[[1,2],[3,4]], hitung kembali nilai -2 dari definisi. 2) suku permutasi memberi Σπ sgnπ∏j Aπ(j), j=det A sebagai koefisien ω;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks A=[[1,2],[3,4]] memberi coefficient top wedge 1·4−2·3=−2. Latihan: Kembangkan f(e1)∧f(e2) dan pasangkan dua suku permutasi dengan determinan A</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Coefficient determinant": kesimpulan dibatasi pada fokus mengembangkan f(e1)∧.∧f(en);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-13D, B29-15A; Pemakai: B29-15C, B29-15D, B29-16E, B29-18D; Orientasi: Ekspansi determinan di B29-15B membuat aturan komposisi tindakan top dapat dibuktikan pada B29-15C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Multiplikativitas top action</h3></summary>
  <p><strong>Catatan:</strong> B29-15C (Multiplikativitas top action) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan determinan komposisi dari functorialitas exterior tanpa mengasumsikan matriks kedua peta invertibel.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai functor Λn pada composition; • mengalikan scalars; • memperoleh det(fg)=det f det g</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Multiplikativitas determinan berasal dari komposisi dua tindakan pada garis exterior tertinggi yang masing-masing bekerja sebagai perkalian oleh satu skalar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) terapkan functor komposisi pada ω; Pada data det A det B=(2·3)(1·4)=24, hitung kembali nilai 24 dari definisi. 2) skalar dua actions menjadi det f det g, sedangkan action komposisi skalar det(fg); kesamaan follows pada garis tak nol;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A=diag(2,3) dan B=diag(1,4), det A det B=(2·3)(1·4)=24. Latihan: Bandingkan skalar tindakan Λ²(AB) dengan produk skalar tindakan Λ²A dan Λ²B</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Multiplikativitas top action": kesimpulan dibatasi pada fokus memakai functor Λn pada composition;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-06B, B29-15B; Pemakai: —; Orientasi: Multiplikativitas pada B29-15C dipakai sebagai cek, sedangkan B29-15D membaca rank dari lenyapnya pangkat exterior. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Rank melalui exterior powers</h3></summary>
  <p><strong>Catatan:</strong> B29-15D (Rank melalui exterior powers) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pangkat transformasi melalui wedge citra dan membuktikan kriteria lenyap untuk derajat yang melampaui pangkat.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih basis image rank s; • Λr f nonzero iff r≤s untuk r≥1; • menguji minors</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat transformasi linear menentukan pangkat exterior pertama yang lenyap karena jumlah citra basis bebas membatasi ukuran wedge yang tetap tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih basis domain dengan first s citra basis citra dan remaining di ruang nol; Pada data f=diag(1,1,0), hitung kembali nilai 1 dari definisi. 2) Λrf memetakan beberapa basis wedge tak nol iff r≤s; untuk r&gt;s semuanya nol;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f=diag(1,1,0) pada Q³, rank(Λ²f)=1 karena hanya e12 bertahan. Latihan: Hitung pula Λ³f dan hubungkan lenyapnya wedge berderajat tiga dengan peringkat f</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Rank melalui exterior powers": kesimpulan dibatasi pada fokus memilih basis image rank s;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14D, B29-15B; Pemakai: —; Orientasi: Batas rank pada B29-15D membantu menafsirkan kapan wedge sebuah keluarga bebas pada B29-15E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Independence criterion</h3></summary>
  <p><strong>Catatan:</strong> B29-15E (Independence criterion) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kedua arah kriteria dengan ekspansi relasi linear dan perluasan keluarga bebas ke basis.</p>

  <h4>Poin bahasan</h4>
  <p>• memperluas independent tuple ke basis; • wedge nonzero; • dependent tuple memberi zero lewat multilinearity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria kebebasan exterior menyatakan wedge suatu keluarga vektor tidak nol tepat ketika keluarga itu bebas linear di atas medan yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika v1, …, vr bergantung linear, pilih koefisien tak nol pada Σi ai vi=0 lalu selesaikan satu vi melalui yang lain; ekspansi v1∧…∧vr hanya menyisakan suku berulang yang nol; Pada data u=(1,2), hitung kembali nilai 0 dari definisi. 2) Jika v1, …, vr bebas linear, perluas ke basis V; hasil v1∧…∧vr adalah satu anggota basis ΛrV, sehingga tidak nol dan kedua arah kriteria telah dibuktikan;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk u=(1,2) dan w=(2,4), koefisien u∧w ialah 1·4−2·2=0. Latihan: Pilih pasangan bebas e1,e2 lalu tunjukkan wedge-nya mempunyai koefisien tak nol</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Independence criterion": kesimpulan dibatasi pada fokus memperluas independent tuple ke basis;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14A, B29-14C; Pemakai: —; Orientasi: Kriteria kebebasan B29-15E beralih ke pasangan dual exterior yang mendeteksi koefisien wedge pada B29-16A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 16: Dual wedge dan contraction</h2></summary>
  <p><strong>Catatan:</strong> Pairing determinant dan interior product adalah operasi aljabar, tanpa differential forms. Definisi Bab: φ∈V*, iφ(v₁∧...∧vr)=Σj(−1)^(j−1)φ(vj)v₁∧...omit vj...∧vr. Batas Bab: Tidak ada exterior derivative/manifold.</p>

  <details>
  <summary><h3>A. Pairing exterior dual</h3></summary>
  <p><strong>Catatan:</strong> B29-16A (Pairing exterior dual) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pasangan dual exterior melalui determinan evaluasi serta menjelaskan perubahan tanda akibat pertukaran faktor.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan pairing determinant φi(vj); • alternating menjamin descent; • dual bases memberi nondegenerate</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan exterior dual memperluas evaluasi V*×V secara alternating ke Λr(V*)×Λr(V). Pada masukan murni nilainya det(φi(vj)) dengan urutan faktor tetap. Notasi lokal: 〈φ1∧…∧φr, v1∧…∧vr〉=det(φi(vj)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk matriks Mij=φi(vj) lalu definisikan pasangan dengan det M; pertukaran atau pengulangan dua vektor maupun kovektor memberi aturan alternating sehingga pasangan turun ke Λr; Pada data det[[0,1],[1,0]]=−1, hitung kembali nilai -1 dari definisi. 2) Pada basis dual terurut εI dan eJ, hitung 〈εI, eJ〉=δIJ; matriks pasangan identitas, sehingga setiap vektor tak nol berpasangan tak nol dengan sedikitnya satu anggota basis dual;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Λ²(Q³), det[[1,0],[0,1]]=1 untuk (ε1∧ε3,e1∧e3), sedangkan det[[0,1],[1,0]]=−1 setelah urutan vektor ditukar. dengan klaim akhir det[[0,1],[1,0]]=−1. Latihan: Hitung pairing (ε1+ε2)∧ε3 dengan e2∧(e1+e3).</p>

  <h4>Batas Cakupan</h4>
  <p>V=Q³ pada contoh dan r=2; pasangan ditentukan oleh evaluasi dual, bukan oleh pilihan hasil kali dalam.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02A, B29-14D; Pemakai: B29-16B, B29-16E; Orientasi: Determinan evaluasi B29-16A menetapkan pairing yang harus dihormati oleh kontraksi pada B29-16B; Catatan: Uji data det[[0,1],[1,0]]=−1 memakai definisi Pairing exterior dual; hitungan eksak harus memberi -1. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Contraction well-defined</h3></summary>
  <p><strong>Catatan:</strong> B29-16B (Contraction well-defined) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kontraksi pada hasil bagi exterior dan menghitung tanda setiap suku yang dihapus.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa repeated-slot cancellation; • menurunkan formula ke quotient; • menurunkan grade satu</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontraksi oleh φ∈V* adalah peta iφ:ΛrV→Λ^(r−1)V yang mengevaluasi satu faktor lalu menghapusnya dengan tanda (−1)^(j−1). Rumus ini harus mematikan relasi alternating. Notasi lokal: iφ:ΛrV→Λ^(r−1)V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada murni wedge jumlahkan penghapusan slot j dengan koefisien(−1)^(j−1)φ(vj); Pada data koefisien e13=−1, hitung kembali nilai -1 dari definisi. 2) berulang-slot input menghasilkan pasangan suku berlawanan tanda; karena itu formula turun ke hasil bagi;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kontraksi iε2 pada e1∧e2∧e3 memberi −e1∧e3 dengan koefisien e13=−1 karena hanya suku indeks kedua bertahan. Latihan: Hitung i_(ε1+ε3)(e1∧e2∧e3) dan periksa gradenya.</p>

  <h4>Batas Cakupan</h4>
  <p>r≥1; untuk derajat nol kontraksi didefinisikan nol dan bukan menghasilkan derajat negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14E, B29-16A; Pemakai: B29-16C; Orientasi: Well-definedness B29-16B memastikan kontraksi dapat dihitung pada hasil kali wedge di B29-16C; Catatan: Uji data koefisien e13=−1 memakai definisi Contraction well-defined; hitungan eksak harus memberi -1. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Graded Leibniz contraction</h3></summary>
  <p><strong>Catatan:</strong> B29-16C (Graded Leibniz contraction) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan aturan Leibniz kontraksi dengan tanda yang ditentukan derajat faktor kiri.</p>

  <h4>Poin bahasan</h4>
  <p>• membagi sum menurut dua blocks; • menghitung sign crossing; • memperoleh iφ(a∧b)=iφ(a)∧b+(−1)^deg a a∧iφ(b)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Leibniz berderajat untuk kontraksi menyatakan iφ(a∧b)=iφ(a)∧b+(−1)^p a∧iφ(b) bagi a homogen berderajat p. Homogen berarti seluruh sukunya berada pada satu derajat exterior. Notasi lokal: a∈ΛpV, b∈ΛqV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pisahkan removal sum menjadi slot di a dan di b; Pada data iε2(e1∧e2∧e3)=−1, hitung kembali nilai -1 dari definisi. 2) Slot b melewati p slots sehingga tanda tambahan(−1)^p; hasil iφ(a∧b)=iφ(a)∧b+(−1)^p a∧iφ(b);</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a=e1∧e2, b=e3, φ=ε2, rumus kontraksi memberi koefisien iε2(e1∧e2∧e3)=−1 pada e1∧e3. dengan klaim akhir iε2(e1∧e2∧e3)=−1. Latihan: Uji aturan Leibniz pada a=e1, b=e2∧e3, φ=ε3.</p>

  <h4>Batas Cakupan</h4>
  <p>a dan b homogen ketika tanda (−1)^p dipakai; perluas linear untuk jumlah komponen berderajat berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-16B; Pemakai: B29-16D; Orientasi: Aturan Leibniz B29-16C menjelaskan tanda yang membatalkan dua urutan penghapusan pada B29-16D; Catatan: Uji data iε2(e1∧e2∧e3)=−1 memakai definisi Graded Leibniz contraction; hitungan eksak harus memberi -1. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Dua contractions</h3></summary>
  <p><strong>Catatan:</strong> B29-16D (Dua contractions) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan antikomutasi dua kontraksi dan menangani kuadrat kontraksi tanpa asumsi karakteristik keliru.</p>

  <h4>Poin bahasan</h4>
  <p>• mengurutkan penghapusan dua index; • pasangan terms beda tanda; • memperoleh iφ iψ+iψ iφ=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi dua kontraksi menurunkan derajat dua kali. Identitas iφiψ+iψiφ=0 berasal dari pembatalan dua urutan penghapusan indeks berbeda, sementara iφ²=0 dibuktikan langsung. Notasi lokal: iφ iψ pada wedge basis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk setiap dua index terhapus i&lt;j, bandingkan dua urutan removal; Pada data −1+1=0, hitung kembali nilai 0 dari definisi. 2) tanda-nya opposite; sum iφiψ+iψiφ nol, dan untuk φ=ψ pasangan cancel tanpa membagi2;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ω=e1∧e2∧e3, iε1iε2 memberi −e3 dan iε2iε1 memberi e3, sehingga koefisien jumlahnya −1+1=0. Latihan: Periksa iε1²(ω)=0 tanpa membagi dengan 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan contoh atas Q; pembuktian kuadrat nol tidak boleh hanya membagi 2 pada field berkarakteristik dua.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-16C; Pemakai: —; Orientasi: Antikomutasi B29-16D menjadi pemeriksaan tanda sebelum peta exterior ditulis melalui minor di B29-16E; Catatan: Uji data −1+1=0 memakai definisi Dua contractions; hitungan eksak harus memberi 0. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Dual matrix minors</h3></summary>
  <p><strong>Catatan:</strong> B29-16E (Dual matrix minors) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung matriks peta exterior dan peta dualnya dari minor dengan urutan indeks yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>• mengevaluasi induced map pada dual wedge basis; • memakai determinant submatrices; • memeriksa transpose convention</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks exterior ΛrA mempunyai entri determinan submatriks A_I, J untuk himpunan indeks meningkat I, J. Peta dual menarik kovektor melalui komposisi sehingga matriksnya merupakan transpose sesuai basis dual. Notasi lokal: (ΛrA)I, J=det A_I, J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kembangkan citra basis wedge berindex J dan ambil koefisien basis I; Pada data det minor [[3,0],[0,5]]=15, hitung kembali nilai 15 dari definisi. 2) Signed permutations di ekspansi memberi minor tersebut; diag(2, 3, 5) pada grade2 memberi 6, 10, 15;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A=diag(2,3,5), minor baris dan kolom {2,3} ialah det[[3,0],[0,5]]=15, koefisien e23 pada Λ²A. dengan klaim akhir det minor [[3,0],[0,5]]=15. Latihan: Tambahkan A12=1 dan hitung koefisien e13 dari minor yang sesuai.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis wedge domain dan kodomain diurutkan sama; field Q dan r=2 pada contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-02D, B29-15B, B29-16A; Pemakai: —; Orientasi: Minor pada B29-16E menghubungkan determinan dengan koordinat tensor, yang kemudian dibandingkan dengan rank di B29-17A; Catatan: Uji data det minor [[3,0],[0,5]]=15 memakai definisi Dual matrix minors; hitungan eksak harus memberi 15. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 17: Rank tensor dua faktor</h2></summary>
  <p><strong>Catatan:</strong> Matrix rank berlaku dua faktor, tidak digeneralisasi menjadi teori tensor rank semua order. Definisi Bab: t=Σcij ei⊗fj; matrix C; rank tensor minimum jumlah pure summands. Batas Bab: Hanya order2 finite-dimensional untuk equality dengan matrix rank.</p>

  <details>
  <summary><h3>A. Outer product coefficients</h3></summary>
  <p><strong>Catatan:</strong> B29-17A (Outer product coefficients) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan matriks tensor murni dan menentukan kapan pangkatnya nol atau satu.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis v⊗w sebagai abᵀ; • setiap column dalam span a; • rank≤1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks koefisien tensor murni adalah hasil kali luar dua vektor koordinat sehingga seluruh kolom berada pada garis yang dibangkitkan faktor kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) koefisien matriks v⊗w ialah abᵀ; Pada data Hasil kali luar (1,2)(3,4), hitung kembali nilai 8 dari definisi. 2) Semua kolom kelipatan a; bila a, b tak nol, pilih bj≠0 untuk memastikan rank1;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil kali luar (1,2)(3,4)ᵀ mempunyai entri baris dua kolom dua 2·4=8. Latihan: Hitung keempat koefisien tensor murni dan tentukan peringkat matriksnya</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-05F, B29-08B; Pemakai: B29-17B, B29-17D, B29-17E, B29-18B; Orientasi: Koefisien hasil kali luar B29-17A memberi matriks yang pangkatnya menjadi batas bawah jumlah suku pada B29-17B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Lower bound jumlah summands</h3></summary>
  <p><strong>Catatan:</strong> B29-17B (Lower bound jumlah summands) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan pangkat matriks sebagai batas bawah jumlah suku murni pada setiap dekomposisi.</p>

  <h4>Poin bahasan</h4>
  <p>• image contracted map ada span faktor kedua; • rank≤jumlah terms; • memberi bound minimal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap dekomposisi tensor dua faktor menjadi sejumlah tensor murni membatasi dimensi citra kontraksi oleh banyaknya vektor faktor keluaran yang dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kontraksi V*→W mengirim φ ke Σj φ(vj)wj; Pada data Matriks I2, hitung kembali nilai 2 dari definisi. 2) citra berada rentangan(w1, …, wr), jadi peringkat matriks≤r untuk setiap decomposition;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks I2 mempunyai rank(I2)=2, maka setiap jumlah tensor murni yang mewakilinya memerlukan sedikitnya 2 suku. Latihan: Hitung citra kontraksi untuk dua fungsional dual dan tunjukkan dimensi citranya dua</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Lower bound jumlah summands": kesimpulan dibatasi pada fokus image contracted map ada span faktor kedua;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-17A; Pemakai: B29-17C, B29-17E; Orientasi: Batas kontraksi B29-17B dipasangkan dengan konstruksi dekomposisi eksplisit B29-17C. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Upper bound dari rank factorization</h3></summary>
  <p><strong>Catatan:</strong> B29-17C (Upper bound dari rank factorization) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi dekomposisi murni minimal dari faktorisasi pangkat dan mencocokkannya dengan batas bawah kontraksi.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih basis column space; • menulis C=AB; • menjumlah outer products columns/rows; • memperoleh minimal rank</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktorisasi pangkat matriks memilih basis kolom citra dan menuliskan kolom lain melalui basis tersebut sehingga matriks terurai menjadi jumlah hasil kali luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih s independent kolom C sebagai A dan tulis setiap kolom C dalam koordinat basis itu sebagai B; Pada data C=[[1,2],[2,4]], hitung kembali nilai 1 dari definisi. 2) C=Σi=1.s Acol_i Brow_i adalah decomposition s tensor murni;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks C=[[1,2],[2,4]] memenuhi rank(C)=1 karena kolom kedua dua kali kolom pertama. Latihan: Tuliskan satu faktorisasi kolom-kali-baris untuk memperoleh dekomposisi satu tensor murni</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Upper bound dari rank factorization": kesimpulan dibatasi pada fokus memilih basis column space;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-17B; Pemakai: B29-18B; Orientasi: Faktorisasi pangkat B29-17C menghasilkan jumlah suku minimal yang invariansinya diuji B29-17D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Perubahan basis dan rank</h3></summary>
  <p><strong>Catatan:</strong> B29-17D (Perubahan basis dan rank) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan transformasi koordinat dua faktor dan membuktikan invariansi pangkat tanpa memakai kongruensi bentuk bilinear.</p>

  <h4>Poin bahasan</h4>
  <p>• mentransformasi coefficients dengan invertible factors; • menjaga rank; • membedakan tensor coordinate dari bilinear form</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergantian basis tensor dua faktor mengalikan matriks koefisien dengan matriks invertibel pada kedua sisi sehingga tidak mengubah pangkat atau jumlah suku minimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Transform koefisien menjadi P⁻¹C(Q⁻¹)ᵀ menurut convention vektor basis; Pada data C=I2, hitung kembali nilai 2 dari definisi. 2) Multiplication kiri/kanan invertible tidak mengubah peringkat, karena citra dan ruang nol dimensinya terpelihara;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk C=I2 dan P,Q invertibel segitiga, rank(P⁻¹C(Q⁻¹)ᵀ)=2. Latihan: Kalikan dua matriks invertibel dan hitung determinan agar invariansi peringkat terlihat langsung</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Perubahan basis dan rank": kesimpulan dibatasi pada fokus mentransformasi coefficients dengan invertible factors;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-17A; Pemakai: —; Orientasi: Invariansi dua faktor B29-17D tidak langsung berlaku pada tiga faktor; B29-17E mengisolasi batas dari pelurusan. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Order tiga sebagai batas</h3></summary>
  <p><strong>Catatan:</strong> B29-17E (Order tiga sebagai batas) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pangkat pelurusan sebagai batas bawah tanpa mengklaim kesamaan umum dengan pangkat tensor tiga faktor.</p>

  <h4>Poin bahasan</h4>
  <p>• membentuk contraction flattening sebagai lower bound; • tidak menyatakan equality rank semua flattenings; • membatasi syllabus</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelurusan tensor tiga faktor mengelompokkan dua faktor menjadi satu sehingga pangkat matriksnya memberikan batas bawah pangkat tensor tiga faktor asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Satu murni triple memberi peringkat≤1 pada flattening; Pada data e1⊗f1⊗g1+e2⊗f2⊗g2, hitung kembali nilai 2 dari definisi. 2) Decomposition r triples memberi peringkat flattening≤r; ini hanya lower bound, bukan kesamaan tensor peringkat umum;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelurusan e1⊗f1⊗g1+e2⊗f2⊗g2 memberi matriks diag(1,1) dengan rank=2. Latihan: Uraikan tensor menjadi dua suku murni dan bandingkan batas bawah pelurusan dengan dekomposisi itu</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Order tiga sebagai batas": kesimpulan dibatasi pada fokus membentuk contraction flattening sebagai lower bound;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-17A, B29-17B; Pemakai: —; Orientasi: Batas bawah pelurusan B29-17E menjadi alat sertifikasi yang dipakai dalam dossier B29-18A. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>
<details>
<summary><h2>Bab 18: Dossier tensor tanpa koordinat tersembunyi</h2></summary>
  <p><strong>Catatan:</strong> Satukan universal map, coefficient dan operasi quotient dengan hypothesis tertulis. Definisi Bab: Semua ruang finite-dimensional atas field k kecuali counterexample yang diberi label. Batas Bab: Tanpa Tor, manifold, metric atau aplikasi medan fisika.</p>

  <details>
  <summary><h3>A. Dossier map universal</h3></summary>
  <p><strong>Catatan:</strong> B29-18A (Dossier map universal) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun sertifikat peta universal dengan domain, nilai basis, dan pemeriksaan komposisi yang dapat ditelusuri.</p>

  <h4>Poin bahasan</h4>
  <p>• merancang bilinear map ke k²; • menulis faktor linear pada tensor basis; • memeriksa uniqueness</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dossier universal merekonstruksi peta linear pada tensor dari nilai peta bilinear pada pasangan basis lalu membuktikan kompatibilitas serta keunikan faktornya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi pada empat basis pasangan untuk memperoleh citra(e11↦(1, 0), e22↦(0, 1), cross↦0); Pada data b((2,3), (4,5)), hitung kembali nilai 8 dari definisi. 2) Extend linear; keunikan karena empat tensor basis rentangan;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk b(x,y)=(x1y1,x2y2), koordinat pertama b((2,3), (4,5)) ialah 2·4=8. Latihan: Isi tiga pasangan basis lain dan gunakan rentangan empat tensor basis untuk memeriksa keunikan peta</p>

  <h4>Batas Cakupan</h4>
  <p>Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-04A, B29-05C; Pemakai: —; Orientasi: Peta universal B29-18A memasok sertifikat formal yang dibutuhkan untuk menolak tensor murni di B29-18B. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>B. Dossier tensor bukan pure</h3></summary>
  <p><strong>Catatan:</strong> B29-18B (Dossier tensor bukan pure) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menolak dekomposisi satu suku memakai minor tak nol dan memberikan dekomposisi dua suku yang cocok.</p>

  <h4>Poin bahasan</h4>
  <p>• mengontraksi t=e1⊗f1+e2⊗f2; • memperoleh identity rank2; • menolak satu-factor decomposition</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat tensor bukan murni dapat berupa kontraksi berpangkat lebih dari satu karena satu tensor murni hanya menghasilkan operator berpangkat paling tinggi satu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) kontraksi dual basis memberi peta dengan matriks I2; Pada data matriks koefisien I2, hitung kembali nilai 2 dari definisi. 2) det I2=1 sehingga rank2; satu tensor murni peringkat≤1 tidak mungkin sama t;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tensor dengan matriks koefisien I2 mempunyai rank(I2)=2 sehingga bukan satu tensor murni. Latihan: Gunakan kontraksi dual dan hitung minor 2×2 yang membuktikan pangkatnya bukan 1</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier tensor bukan pure": kesimpulan dibatasi pada fokus mengontraksi t=e1⊗f1+e2⊗f2;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-17A, B29-17C; Pemakai: —; Orientasi: Peringkat di B29-18B membedakan konstruksi tensor; B29-18C menguji lagi peran diagonal pada karakteristik dua. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>C. Dossier characteristic dua</h3></summary>
  <p><strong>Catatan:</strong> B29-18C (Dossier characteristic dua) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tiga konstruksi pada vektor sama dan menjelaskan mengapa relasi diagonal tetap diperlukan.</p>

  <h4>Poin bahasan</h4>
  <p>• memisahkan symmetric, skew, alternating; • menghitung e1² pada tensor dan exterior; • menyebut quotient yang benar</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan karakteristik dua memisahkan relasi kuadrat tensor, simetri, dan exterior dengan mengevaluasi diagonal yang tidak dipaksa nol hanya oleh pertukaran tanda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) fungsional ε1⊗ε1 memberi nilai1 pada e1⊗e1 di T²; Pada data kelas e1², hitung kembali nilai 1 dari definisi. 2) hasil bagi eksterior mematikan e1², sedangkan simetris hasil bagi tidak; kedua quotients berbeda;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di F2, e1²=0 di aljabar eksterior tetapi kelas e1² pada aljabar simetris mempunyai koefisien=1. Latihan: Bandingkan relasi diagonal dan relasi pertukaran pada generator e1 di kedua hasil bagi</p>

  <h4>Batas Cakupan</h4>
  <p>Batas unit: Field F2 untuk dossier; alternating diagonal tetap wajib.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-12D, B29-13B; Pemakai: —; Orientasi: Contoh karakteristik dua B29-18C membatasi kesimpulan diagonal sebelum tindakan top diverifikasi di B29-18D. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>D. Dossier top action</h3></summary>
  <p><strong>Catatan:</strong> B29-18D (Dossier top action) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi koefisien tindakan tertinggi secara independen dari formula determinan yang diuji.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung Λ²A untuk A2×2; • cocokkan determinant; • menjelaskan basis independence scalar</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat tindakan tertinggi membandingkan koefisien ekspansi wedge citra basis dengan determinan matriks melalui perhitungan langsung pada ruang yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung (2e1+e2)∧(e1+e2)=(2−1)e12; Pada data A=[[2,1],[1,1]], hitung kembali nilai 1 dari definisi. 2) Coefficient1 sama det A=2·1−1·1, memverifikasi top action;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A=[[2,1],[1,1]], coefficient e12 pada f(e1)∧f(e2) ialah 2·1−1·1=1. Latihan: Hitung wedge dua kolom dan cocokkan hasilnya dengan determinan tanpa memakai formula sebagai asumsi</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier top action": kesimpulan dibatasi pada fokus menghitung Λ²A untuk A2×2;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-14D, B29-15B; Pemakai: —; Orientasi: Koefisien determinan B29-18D menjadi contoh cek mandiri bagi batas domain yang ditetapkan B29-18E. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
  <details>
  <summary><h3>E. Peta pemilik materi tensor</h3></summary>
  <p><strong>Catatan:</strong> B29-18E (Peta pemilik materi tensor) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan hipotesis yang diperlukan sebelum memakai identifikasi kontraksi atau formula dimensi tensor di domain baru.</p>

  <h4>Poin bahasan</h4>
  <p>• menghubungkan algebraic tensor dengan Buku26 hanya sebagai bekal; • memisahkan contraction dari calculus; • menulis batas hasil</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas pemakaian tensor membedakan hasil kali ruang vektor atas medan, tensor modul atas gelanggang, dan struktur tambahan pada ruang yang bukan sekadar vektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis domain tensor V⊗kW dan kontraksi V*⊗W→Hom(V, W); Pada data 2⊗3, hitung kembali nilai 6 dari definisi. 2) Bedakan skalar penyeimbangan medan dari module tensor dan data manifold; identifikasi hasil yang sah hanya pada domain yang ditulis;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tensor ruang vektor Q⊗Q, peta perkalian mengirim 2⊗3 ke 2·3=6. Latihan: Bandingkan relasi penyeimbangan atas Q dengan tensor modul atas gelanggang yang memerlukan struktur tambahan</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Peta pemilik materi tensor": kesimpulan dibatasi pada fokus menghubungkan algebraic tensor dengan Buku26 hanya sebagai bekal;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: —; Orientasi: Peta batas B29-18E menutup ruang lingkup Buku29 dan menjadi daftar hipotesis sebelum memakai tensor pada modul atau bab lain. Sumber: David S. Dummit dan Richard M. Foote, Abstract Algebra, 3rd ed. (2003), Bab 10 (Modules dan Tensor Products).</p>

</details>
</details>

<h1>Domain Integral dan Unik Faktorisasi: Domain Euclid, PID, dan Teorema Bézout</h1>
<h2>Daftar Bab Buku 19</h2>
<details>
<summary><h2>Bab 1: Domain dan pembagian internal</h2></summary>
  <p><strong>Catatan:</strong> Batas: domain integral, domain Euclid, PID, dan unik faktorisasi beserta teorema Bézout. Faktorisasi polinomial elementer di Buku 05; teori bilangan di atasnya menjadi milik cabang Teori Bilangan. Letakkan ketakadaan pembagi nol sebagai alasan pembatalan, bukan asumsi semua elemen mempunyai invers.</p>
  <details>
  <summary><h3>A. Pembatalan oleh elemen nonnol</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: a≠0⇒b=c. ID B19-01A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hukum pembatalan domain tanpa membagi dalam ring.</p>
  <h4>Poin bahasan</h4>
  <p>• ab=ac; • a(b−c)=0; • a≠0⇒b=c</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D domain komutatif ber-1,1≠0; a∣b berarti b=ac dengan c∈D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: ab=ac; lalu a(b−c)=0; lalu a≠0⇒b=c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,2x=2y⇒x=y; bandingkan2·1=2·3 di Z/4Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori bilangan mendalam bukan cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Buku17–18,ideal dan quotient serta bekal metadata buku; hasilnya dipakai pada Bab 1B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Pembagi nol merusak argumen</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: Z/4Z bukan domain. ID B19-01B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan titik gagalnya pembatalan dalam quotient.</p>
  <h4>Poin bahasan</h4>
  <p>• [2]≠[0]; • [2][2]=[0]; • Z/4Z bukan domain</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 1A; pada subbab ini fokusnya: [2]≠[0];.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: [2]≠[0]; lalu [2][2]=[0]; lalu Z/4Z bukan domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan jelaskan mengapa Z/6Z gagal dengan2·3=0.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 1A; khusus subbab ini ditekankan: [2]≠[0];.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 1A; hasilnya dipakai pada Bab 1C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Relasi keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: 1∣b dan a∣0. ID B19-01C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan transitivitas dan arti pembagi unit.</p>
  <h4>Poin bahasan</h4>
  <p>• b=ac,c=du; • b=adu; • 1∣b dan a∣0</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 1A; pada subbab ini fokusnya: b=ac,c=du;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: b=ac,c=du; lalu b=adu; lalu 1∣b dan a∣0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,3∣12∣36; uji apakah0∣5.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 1A; khusus subbab ini ditekankan: b=ac,c=du;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 1B; hasilnya dipakai pada Bab 1D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Persamaan produk nol</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: domain diperlukan. ID B19-01D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeneralisasi pembatalan menjadi batas akar polynomial.</p>
  <h4>Poin bahasan</h4>
  <p>• (a−b)(a+b)=0; • a=b atau a=−b; • domain diperlukan</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 1A; pada subbab ini fokusnya: (a−b)(a+b)=0;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: (a−b)(a+b)=0; lalu a=b atau a=−b; lalu domain diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>x²=1 di Z hanya±1; Z/8Z mempunyai±1,±3.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 1A; khusus subbab ini ditekankan: (a−b)(a+b)=0;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 1C; hasilnya dipakai pada Bab 1E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Peta bekal dari ideal</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: inklusi berbalik. ID B19-01E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan subring, ideal dan pembagi utama.</p>
  <h4>Poin bahasan</h4>
  <p>• (a)={ar}; • a∣b⇔(b)⊆(a); • inklusi berbalik</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 1A; pada subbab ini fokusnya: (a)={ar};.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: (a)={ar}; lalu a∣b⇔(b)⊆(a); lalu inklusi berbalik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>(12)⊆(3) di Z; latihan terjemahkan6∣18.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 1A; khusus subbab ini ditekankan: (a)={ar};.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 1D; hasilnya dipakai pada Bab 2A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Unit dan associate</h2></summary>
  <p><strong>Catatan:</strong> Ganti keunikan literal dengan keunikan sampai unit sebelum mendefinisikan gcd.</p>
  <details>
  <summary><h3>A. Unit dan pembagi satu</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: unit punya invers unik. ID B19-02A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji unit dari persamaan internal.</p>
  <h4>Poin bahasan</h4>
  <p>• uv=1; • u∣1; • unit punya invers unik</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D domain; D× unit; a~b iff a=ub untuk u∈D×.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: uv=1; lalu u∣1; lalu unit punya invers unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Unit Z ialah±1, unit Q[x] konstanta nonnol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasi unit semua domain.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 1E; hasilnya dipakai pada Bab 2B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Associate sebagai ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: a=ub,b=vc⇒a=uvc. ID B19-02B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tiga aksioma associate.</p>
  <h4>Poin bahasan</h4>
  <p>• a=1a; • a=ub⇒b=u⁻¹a; • a=ub,b=vc⇒a=uvc</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 2A; pada subbab ini fokusnya: a=1a;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: a=1a; lalu a=ub⇒b=u⁻¹a; lalu a=ub,b=vc⇒a=uvc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,6~−6 tetapi6 tidak associate12.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 2A; khusus subbab ini ditekankan: a=1a;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 2A; hasilnya dipakai pada Bab 2C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Pembagian dua arah</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: a≠0⇒cd=1. ID B19-02C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan a∣b dan b∣a memberi associate.</p>
  <h4>Poin bahasan</h4>
  <p>• b=ac,a=bd; • a=acd; • a≠0⇒cd=1</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 2A; pada subbab ini fokusnya: b=ac,a=bd;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: b=ac,a=bd; lalu a=acd; lalu a≠0⇒cd=1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pisahkan a=0 yang memaksa b=0; latihan pada polynomial monik.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 2A; khusus subbab ini ditekankan: b=ac,a=bd;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 2B; hasilnya dipakai pada Bab 2D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi pilihan</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: normalisasi butuh unit. ID B19-02D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan wakil gcd tanpa menyebutnya kanonik di semua domain.</p>
  <h4>Poin bahasan</h4>
  <p>• Z pilih positif; • F[x] pilih monik; • normalisasi butuh unit</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 2A; pada subbab ini fokusnya: Z pilih positif;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: Z pilih positif; lalu F[x] pilih monik; lalu normalisasi butuh unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>2x+2 dan x+1 associate di Q[x], bukan di Z[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 2A; khusus subbab ini ditekankan: Z pilih positif;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 2C; hasilnya dipakai pada Bab 2E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Unit dan derajat</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: kedua derajat0. ID B19-02E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan unit polynomial domain harus konstan unit.</p>
  <h4>Poin bahasan</h4>
  <p>• fg=1; • deg(fg)=deg f+deg g; • kedua derajat0</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 2A; pada subbab ini fokusnya: fg=1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: fg=1; lalu deg(fg)=deg f+deg g; lalu kedua derajat0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[x],2 bukan unit; latihan bandingkan Q[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 2A; khusus subbab ini ditekankan: fg=1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 2D; hasilnya dipakai pada Bab 3A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Gcd dan lcm sebagai sifat universal</h2></summary>
  <p><strong>Catatan:</strong> Definisi memakai semua pembagi bersama, bukan hanya daftar faktor satu contoh.</p>
  <details>
  <summary><h3>A. Dua syarat gcd</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: d unik sampai unit. ID B19-03A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi gcd dari sifat pembagi.</p>
  <h4>Poin bahasan</h4>
  <p>• d∣a,b; • c∣a,b⇒c∣d; • d unik sampai unit</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gcd d dari a,b berarti d∣a,b dan setiap c∣a,b memenuhi c∣d; a,b tidak keduanya0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: d∣a,b; lalu c∣a,b⇒c∣d; lalu d unik sampai unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>gcd(12,18)=6; latihan tunjuk3 bukan gcd.</p>
  <h4>Batas Cakupan</h4>
  <p>Gcd belum dijamin ada pada domain sembarang.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 2E; hasilnya dipakai pada Bab 3B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Keunikan gcd</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: gunakan pembagian dua arah. ID B19-03B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua gcd associate tanpa memilih faktor prima.</p>
  <h4>Poin bahasan</h4>
  <p>• d∣e; • e∣d; • gunakan pembagian dua arah</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 3A; pada subbab ini fokusnya: d∣e;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: d∣e; lalu e∣d; lalu gunakan pembagian dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>6 dan−6 sama-sama gcd12,18 di Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 3A; khusus subbab ini ditekankan: d∣e;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 3A; hasilnya dipakai pada Bab 3C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Definisi lcm</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: bukan urutan besar angka. ID B19-03C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan syarat ganda untuk kelipatan bersama terkecil.</p>
  <h4>Poin bahasan</h4>
  <p>• a,b∣m; • a,b∣n⇒m∣n; • bukan urutan besar angka</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 3A; pada subbab ini fokusnya: a,b∣m;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: a,b∣m; lalu a,b∣n⇒m∣n; lalu bukan urutan besar angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>lcm(6,10)=30; latihan mengapa60 bukan lcm.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 3A; khusus subbab ini ditekankan: a,b∣m;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 3B; hasilnya dipakai pada Bab 3D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Kaitan gcd dengan ideal</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: gcd saja tidak cukup. ID B19-03D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pembagi bersama dan generator ideal jumlah.</p>
  <h4>Poin bahasan</h4>
  <p>• (a,b)⊆(d); • equality butuh Bézout; • gcd saja tidak cukup</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 3A; pada subbab ini fokusnya: (a,b)⊆(d);.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: (a,b)⊆(d); lalu equality butuh Bézout; lalu gcd saja tidak cukup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[x],gcd(2,x)=1 tetapi1∉(2,x).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 3A; khusus subbab ini ditekankan: (a,b)⊆(d);.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 3C; hasilnya dipakai pada Bab 3E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Kasus salah satu nol</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: lcm(a,0)=0. ID B19-03E; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup konvensi ekstrem gcd dan lcm.</p>
  <h4>Poin bahasan</h4>
  <p>• gcd(a,0)~a; • a≠0; • lcm(a,0)=0</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 3A; pada subbab ini fokusnya: gcd(a,0)~a;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: gcd(a,0)~a; lalu a≠0; lalu lcm(a,0)=0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan normalisasi gcd(−7,0) dan gcd(x²,0).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 3A; khusus subbab ini ditekankan: gcd(a,0)~a;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 3D; hasilnya dipakai pada Bab 4A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Kombinasi Bézout dan ideal dua generator</h2></summary>
  <p><strong>Catatan:</strong> Jelaskan bahwa representasi linear gcd adalah hasil struktural, bukan bagian otomatis definisi gcd.</p>
  <details>
  <summary><h3>A. Ideal kombinasi linear</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: setiap ideal memuat a,b memuat ua+vb. ID B19-04A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan formula ideal dua generator.</p>
  <h4>Poin bahasan</h4>
  <p>• jumlah kombinasi tertutup; • pengalian D menyerap; • setiap ideal memuat a,b memuat ua+vb</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(a,b)={ua+vb:u,v∈D}; ideal dari Buku18 dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: jumlah kombinasi tertutup; lalu pengalian D menyerap; lalu setiap ideal memuat a,b memuat ua+vb.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>(6,10) di Z memuat2=2·6−10.</p>
  <h4>Batas Cakupan</h4>
  <p>Keberadaan Bézout dijamin sesudah PID/Euclid.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 3E; hasilnya dipakai pada Bab 4B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Generator ideal memberi gcd</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: c∣a,b⇒c∣d. ID B19-04B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan gcd dari (a,b)=(d).</p>
  <h4>Poin bahasan</h4>
  <p>• a=dx,b=dy; • d=ua+vb; • c∣a,b⇒c∣d</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 4A; pada subbab ini fokusnya: a=dx,b=dy;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: a=dx,b=dy; lalu d=ua+vb; lalu c∣a,b⇒c∣d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z,(12,18)=(6); latihan kedua inklusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 4A; khusus subbab ini ditekankan: a=dx,b=dy;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 4A; hasilnya dipakai pada Bab 4C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Coprime dan persamaan satu</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: a∣bc⇒a∣c. ID B19-04C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai identitas1 untuk membuktikan Euclid lemma lokal.</p>
  <h4>Poin bahasan</h4>
  <p>• ua+vb=1; • kalikan c; • a∣bc⇒a∣c</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 4A; pada subbab ini fokusnya: ua+vb=1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: ua+vb=1; lalu kalikan c; lalu a∣bc⇒a∣c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>1=2·3−5 memberi3∣5c⇒3∣c.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 4A; khusus subbab ini ditekankan: ua+vb=1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 4B; hasilnya dipakai pada Bab 4D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Koefisien tidak unik</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: t∈D. ID B19-04D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keluarga solusi Bézout.</p>
  <h4>Poin bahasan</h4>
  <p>• ua+vb=d; • (u+tb)a+(v−ta)b=d; • t∈D</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 4A; pada subbab ini fokusnya: ua+vb=d;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: ua+vb=d; lalu (u+tb)a+(v−ta)b=d; lalu t∈D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>2=2·6−10=7·6−4·10; latihan t=−1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 4A; khusus subbab ini ditekankan: ua+vb=d;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 4C; hasilnya dipakai pada Bab 4E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Batas gcd tanpa Bézout</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: 2A(0)=1 mustahil di Z. ID B19-04E; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan contoh koefisien yang mustahil.</p>
  <h4>Poin bahasan</h4>
  <p>• 2A(x)+xB(x)=1; • evaluasi x=0; • 2A(0)=1 mustahil di Z</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 4A; pada subbab ini fokusnya: 2A(x)+xB(x)=1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: 2A(x)+xB(x)=1; lalu evaluasi x=0; lalu 2A(0)=1 mustahil di Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan tunjuk identitas ada di Q[x] tetapi tidak Z[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 4A; khusus subbab ini ditekankan: 2A(x)+xB(x)=1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 4D; hasilnya dipakai pada Bab 5A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Domain Euclid dan penurunan ukuran</h2></summary>
  <p><strong>Catatan:</strong> Algoritme berhenti karena fungsi bernilai bilangan asli, bukan karena norm harus mutlak biasa.</p>
  <details>
  <summary><h3>A. Aksioma pembagian Euclid</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: r=0 atau ν(r) kurang dari ν(b). ID B19-05A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan keberadaan q,r dari keunikan.</p>
  <h4>Poin bahasan</h4>
  <p>• b≠0; • a=bq+r; • r=0 atau ν(r) kurang dari ν(b)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ν:D\{0}→N0; a=bq+r,r=0 atau ν(r) kurang dari ν(b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: b≠0; lalu a=bq+r; lalu r=0 atau ν(r) kurang dari ν(b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z,17=5·3+2; latihan q berbeda dengan sisa−3.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi tidak memerlukan ν multiplicative.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 4E; hasilnya dipakai pada Bab 5B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Kasus medan</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: r=0. ID B19-05B; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan setiap field Euclidean.</p>
  <h4>Poin bahasan</h4>
  <p>• ν(a)=0 untuk a≠0; • q=a/b; • r=0</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 5A; pada subbab ini fokusnya: ν(a)=0 untuk a≠0;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: ν(a)=0 untuk a≠0; lalu q=a/b; lalu r=0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Q denganν konstan0; jangan menuntutν(1)=1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 5A; khusus subbab ini ditekankan: ν(a)=0 untuk a≠0;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 5A; hasilnya dipakai pada Bab 5C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Algoritme sisa berulang</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: N0 well-ordered. ID B19-05C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan algoritme berhenti.</p>
  <h4>Poin bahasan</h4>
  <p>• rᵢ₋₁=qᵢrᵢ+rᵢ₊₁; • ν turun ketat; • N0 well-ordered</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 5A; pada subbab ini fokusnya: rᵢ₋₁=qᵢrᵢ+rᵢ₊₁;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: rᵢ₋₁=qᵢrᵢ+rᵢ₊₁; lalu ν turun ketat; lalu N0 well-ordered.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>252=198+54,198=3·54+36,54=36+18.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 5A; khusus subbab ini ditekankan: rᵢ₋₁=qᵢrᵢ+rᵢ₊₁;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 5B; hasilnya dipakai pada Bab 5D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Invarian gcd</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: sisa terakhir nonnol gcd. ID B19-05D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan setiap langkah mempertahankan pembagi bersama.</p>
  <h4>Poin bahasan</h4>
  <p>• c∣a,b⇔c∣b,a−qb; • ulangi pembagian sisa; • sisa terakhir nonnol gcd</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 5A; pada subbab ini fokusnya: c∣a,b⇔c∣b,a−qb;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: c∣a,b⇔c∣b,a−qb; lalu ulangi pembagian sisa; lalu sisa terakhir nonnol gcd.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Urutan252,198 berakhir18; latihan84,30 berakhir6.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 5A; khusus subbab ini ditekankan: c∣a,b⇔c∣b,a−qb;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 5C; hasilnya dipakai pada Bab 5E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan divisibilitas ukuran</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: satu contoh bukan bukti umum. ID B19-05E; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi Euclid dari derajat naif.</p>
  <h4>Poin bahasan</h4>
  <p>• tentukan ν; • uji semua pembagi nonnol; • satu contoh bukan bukti umum</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 5A; pada subbab ini fokusnya: tentukan ν;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: tentukan ν; lalu uji semua pembagi nonnol; lalu satu contoh bukan bukti umum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z[x],deg tak mengizinkan membagi x oleh2 dengan sisa konstanta.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 5A; khusus subbab ini ditekankan: tentukan ν;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 5D; hasilnya dipakai pada Bab 6A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Euclid diperluas</h2></summary>
  <p><strong>Catatan:</strong> Lacak kombinasi linear bersamaan dengan sisa agar keberadaan koefisien Bézout benar-benar dibangun.</p>
  <details>
  <summary><h3>A. Inisialisasi koefisien</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: simpan s,t. ID B19-06A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dua baris awal yang menjaga invarian.</p>
  <h4>Poin bahasan</h4>
  <p>• r₀=a=1a+0b; • r₁=b=0a+1b; • simpan s,t</p>
  <h4>Definisi &amp; notasi</h4>
  <p>rᵢ=sᵢa+tᵢb; semua koefisien tetap di D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: r₀=a=1a+0b; lalu r₁=b=0a+1b; lalu simpan s,t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a=252,b=198 mulai pasangan(1,0),(0,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan algoritme keamanan kriptografi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 5E; hasilnya dipakai pada Bab 6B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Pembaruan pasangan</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: t analog. ID B19-06B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan aturan koefisien dari pembagian.</p>
  <h4>Poin bahasan</h4>
  <p>• rᵢ₊₁=rᵢ₋₁−qᵢrᵢ; • sᵢ₊₁=sᵢ₋₁−qᵢsᵢ; • t analog</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 6A; pada subbab ini fokusnya: rᵢ₊₁=rᵢ₋₁−qᵢrᵢ;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: rᵢ₊₁=rᵢ₋₁−qᵢrᵢ; lalu sᵢ₊₁=sᵢ₋₁−qᵢsᵢ; lalu t analog.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sisa54=252−198 memiliki pasangan(1,−1).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 6A; khusus subbab ini ditekankan: rᵢ₊₁=rᵢ₋₁−qᵢrᵢ;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 6A; hasilnya dipakai pada Bab 6C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Substitusi mundur</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: 18=4·252−5·198. ID B19-06C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh identitas dari daftar sisa.</p>
  <h4>Poin bahasan</h4>
  <p>• 18=54−36; • 36=198−3·54; • 18=4·252−5·198</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 6A; pada subbab ini fokusnya: 18=54−36;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: 18=54−36; lalu 36=198−3·54; lalu 18=4·252−5·198.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan verifikasi kedua sisi tepat18.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 6A; khusus subbab ini ditekankan: 18=54−36;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 6B; hasilnya dipakai pada Bab 6D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi hasil akhir</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: ud=(us)a+(ut)b. ID B19-06D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan gcd dan koefisien oleh unit yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>• d terakhir; • pilih u unit; • ud=(us)a+(ut)b</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 6A; pada subbab ini fokusnya: d terakhir;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: d terakhir; lalu pilih u unit; lalu ud=(us)a+(ut)b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gcd polynomial dinormalisasi monik dengan invers leading coefficient.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 6A; khusus subbab ini ditekankan: d terakhir;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 6C; hasilnya dipakai pada Bab 6E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Menguji sertifikat</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: setiap pembagi bersama membagi d. ID B19-06E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil tanpa mengulang seluruh algoritme.</p>
  <h4>Poin bahasan</h4>
  <p>• d∣a,b; • sa+tb=d; • setiap pembagi bersama membagi d</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 6A; pada subbab ini fokusnya: d∣a,b;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: d∣a,b; lalu sa+tb=d; lalu setiap pembagi bersama membagi d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji gcd84,30:6=−84+3·30.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 6A; khusus subbab ini ditekankan: d∣a,b;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 6D; hasilnya dipakai pada Bab 6F. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>F. Bézout memberi invers quotient</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: syarat ideal proper. ID B19-06F; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyambungkan algoritme ke invers modular polynomial.</p>
  <h4>Poin bahasan</h4>
  <p>• uf+vg=1; • dalam D/(f),[v][g]=[1]; • syarat ideal proper</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 6A; pada subbab ini fokusnya: uf+vg=1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: uf+vg=1; lalu dalam D/(f),[v][g]=[1]; lalu syarat ideal proper.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x]/(x²−2),[x+1]⁻¹=[x−1].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 6A; khusus subbab ini ditekankan: uf+vg=1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 6E; hasilnya dipakai pada Bab 7A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Gaussian integers sebagai domain Euclid</h2></summary>
  <p><strong>Catatan:</strong> Pembulatan dua koordinat memberikan jaminan sisa untuk semua pembagian, bukan ilustrasi tunggal.</p>
  <details>
  <summary><h3>A. Norma multiplicative</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: N(z) lebih dari 0 bila z≠0. ID B19-07A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan norma menjaga produk.</p>
  <h4>Poin bahasan</h4>
  <p>• N(z)=z z̄; • N(zw)=N(z)N(w); • N(z) lebih dari 0 bila z≠0</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[i]={a+bi:a,b∈Z}; N(a+bi)=a²+b².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: N(z)=z z̄; lalu N(zw)=N(z)N(w); lalu N(z) lebih dari 0 bila z≠0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>N(3+i)=10; latihan N((1+i)(2−i))=10.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori bilangan Gaussian mendalam tidak dibuka.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 6F; hasilnya dipakai pada Bab 7B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Pembulatan dua koordinat</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: q=m+ni. ID B19-07B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun q dari z/w.</p>
  <h4>Poin bahasan</h4>
  <p>• z/w=u+vi; • pilih m,n dengan galat≤1/2; • q=m+ni</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 7A; pada subbab ini fokusnya: z/w=u+vi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: z/w=u+vi; lalu pilih m,n dengan galat≤1/2; lalu q=m+ni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (7+5i)/(3+i)=2,6+0,8i; pembulatan ke integer terdekat memberi q=3+i dan r=−1−i dengan N(r)=2 lebih kecil dari 10. Latihan: bagi 8+3i oleh 2+i dengan pembulatan koordinat dan hitung norma sisa (kunci: hasil bagi kompleks (19−2i)/5=3,8−0,4i, q=4, r=−i, N(r)=1 lebih kecil dari 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 7A; khusus subbab ini ditekankan: z/w=u+vi;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 7A; hasilnya dipakai pada Bab 7C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Batas norma sisa</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: N(r)≤N(w)/2 kurang dari N(w). ID B19-07C; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bukti Euclidean Z[i].</p>
  <h4>Poin bahasan</h4>
  <p>• r=z−qw; • N(r)=N(w)·galat²; • N(r)≤N(w)/2 kurang dari N(w)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 7A; pada subbab ini fokusnya: r=z−qw;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: r=z−qw; lalu N(r)=N(w)·galat²; lalu N(r)≤N(w)/2 kurang dari N(w).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengingat kasus Bab 7B (q=3+i, r=−1−i, N(r)=2 lebih kecil dari 10) dipakai di sini hanya sebagai ilustrasi bukti umum: untuk w≠0, N(r)≤N(w)/2 lebih kecil dari N(w) karena galat tiap koordinat paling besar 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 7A; khusus subbab ini ditekankan: r=z−qw;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 7B; hasilnya dipakai pada Bab 7D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Unit Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: unit±1,±i. ID B19-07D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan semua unit melalui norma.</p>
  <h4>Poin bahasan</h4>
  <p>• uv=1⇒N(u)=1; • a²+b²=1; • unit±1,±i</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 7A; pada subbab ini fokusnya: uv=1⇒N(u)=1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: uv=1⇒N(u)=1; lalu a²+b²=1; lalu unit±1,±i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan tunjuk2+i bukan unit walau nonnol.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 7A; khusus subbab ini ditekankan: uv=1⇒N(u)=1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 7C; hasilnya dipakai pada Bab 7E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Gcd Gaussian sampai unit</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: gcd(5,2+i)~2+i. ID B19-07E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pembagian lalu menormalkan hasil.</p>
  <h4>Poin bahasan</h4>
  <p>• 5=(2+i)(2−i); • sisa sama0; • gcd(5,2+i)~2+i</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 7A; pada subbab ini fokusnya: 5=(2+i)(2−i);.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: 5=(2+i)(2−i); lalu sisa sama0; lalu gcd(5,2+i)~2+i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan wakil2+i dan−1+2i yang berbeda faktor i.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 7A; khusus subbab ini ditekankan: 5=(2+i)(2−i);.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 7D; hasilnya dipakai pada Bab 8A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Polynomial atas medan sebagai Euclidean domain</h2></summary>
  <p><strong>Catatan:</strong> Derajat sisa turun melalui invers koefisien terdepan; identitas Bézout bergantung medan koefisien.</p>
  <details>
  <summary><h3>A. Eliminasi leading term</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: kurangi a−q₁b. ID B19-08A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun satu langkah pembagian polynomial.</p>
  <h4>Poin bahasan</h4>
  <p>• deg a≥deg b; • q₁=(lc a/lc b)xᵈ; • kurangi a−q₁b</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F field; D=F[x]; ν(f)=deg f untuk f≠0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: deg a≥deg b; lalu q₁=(lc a/lc b)xᵈ; lalu kurangi a−q₁b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Q[x],x²+1=(x−1)(x+1)+2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang faktorisasi elementer Buku05.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 7E; hasilnya dipakai pada Bab 8B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>B. Terminasi pembagian</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: berhenti di r=0 atau deg r kurang dari deg b. ID B19-08B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sisa berderajat lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <p>• leading term hilang; • derajat turun; • berhenti di r=0 atau deg r kurang dari deg b</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 8A; pada subbab ini fokusnya: leading term hilang;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: leading term hilang; lalu derajat turun; lalu berhenti di r=0 atau deg r kurang dari deg b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan bagi x³+1 oleh x²+1 di Q[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 8A; khusus subbab ini ditekankan: leading term hilang;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 8A; hasilnya dipakai pada Bab 8C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>C. Keunikan quotient dan sisa</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: kontradiksi terhadap asumsi. ID B19-08C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dua pembagian memberi hasil sama.</p>
  <h4>Poin bahasan</h4>
  <p>• b(q−q′)=r′−r; • jika q≠q′ derajat≥deg b; • kontradiksi terhadap asumsi</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 8A; pada subbab ini fokusnya: b(q−q′)=r′−r;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: b(q−q′)=r′−r; lalu jika q≠q′ derajat≥deg b; lalu kontradiksi terhadap asumsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan pembagian Z yang q,r bisa berbeda jika sisa negatif diizinkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 8A; khusus subbab ini ditekankan: b(q−q′)=r′−r;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 8B; hasilnya dipakai pada Bab 8D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>D. Gcd monik polynomial</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: 1=f/2−(x−1)g/2. ID B19-08D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gcd sekaligus koefisien Bézout.</p>
  <h4>Poin bahasan</h4>
  <p>• f=x²+1,g=x+1; • sisa konstan2; • 1=f/2−(x−1)g/2</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 8A; pada subbab ini fokusnya: f=x²+1,g=x+1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: f=x²+1,g=x+1; lalu sisa konstan2; lalu 1=f/2−(x−1)g/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengingat: identitas 1=(f−(x−1)g)/2 untuk f=x²+1, g=x+1 sudah dipakai sebagai pembahasan invers utama di Buku 18 Bab 13F. Latihan berbeda: di Q[x] hitung gcd dan koefisien Bézout f=x²+1, g=x−1 (kunci: f=(x+1)g+2, gcd monik 1, 1=(f−(x+1)g)/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 8A; khusus subbab ini ditekankan: f=x²+1,g=x+1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 8C; hasilnya dipakai pada Bab 8E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>E. Perubahan karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: pembagian2 tidak tersedia. ID B19-08E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa gcd berubah setelah reduksi.</p>
  <h4>Poin bahasan</h4>
  <p>• di F2,x²+1=(x+1)²; • gcd=x+1; • pembagian2 tidak tersedia</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 8A; pada subbab ini fokusnya: di F2,x²+1=(x+1)²;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: di F2,x²+1=(x+1)²; lalu gcd=x+1; lalu pembagian2 tidak tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan bandingkan ideal(f,g) di Q[x] dan F2[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 8A; khusus subbab ini ditekankan: di F2,x²+1=(x+1)²;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 8D; hasilnya dipakai pada Bab 9A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Ideal principal dan implikasi ED ke PID</h2></summary>
  <p><strong>Catatan:</strong> Gunakan elemen berukuran minimum untuk mengendalikan seluruh ideal, termasuk kasus ideal nol.</p>
  <details>
  <summary><h3>A. Ideal nol</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: argumen minimum tidak dipakai. ID B19-09A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kasus yang tidak mempunyai elemen nonnol.</p>
  <h4>Poin bahasan</h4>
  <p>• I={0}; • I=(0); • argumen minimum tidak dipakai</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PID ialah domain setiap idealnya principal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: I={0}; lalu I=(0); lalu argumen minimum tidak dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan identifikasi generator ideal nol pada Z[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan converse PID⇒ED.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 8E; hasilnya dipakai pada Bab 9B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Minimum pada ideal nonnol</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: well-order N0. ID B19-09B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih d yang ukurannya minimal.</p>
  <h4>Poin bahasan</h4>
  <p>• I≠0; • pilih d∈I denganν(d) minimum; • well-order N0</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 9A; pada subbab ini fokusnya: I≠0;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: I≠0; lalu pilih d∈I denganν(d) minimum; lalu well-order N0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z,ideal berisi6,10 memiliki elemen positif minimum2.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 9A; khusus subbab ini ditekankan: I≠0;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 9A; hasilnya dipakai pada Bab 9C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Pembagian anggota ideal</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: r≠0 melawan minimum. ID B19-09C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sisa harus nol.</p>
  <h4>Poin bahasan</h4>
  <p>• a∈I,a=dq+r; • r=a−dq∈I; • r≠0 melawan minimum</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 9A; pada subbab ini fokusnya: a∈I,a=dq+r;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: a∈I,a=dq+r; lalu r=a−dq∈I; lalu r≠0 melawan minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpulkan setiap a∈I berada(d).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 9A; khusus subbab ini ditekankan: a∈I,a=dq+r;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 9B; hasilnya dipakai pada Bab 9D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Dua inklusi ideal</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: I=(d). ID B19-09D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan ED⇒PID tanpa melewatkan salah satu arah.</p>
  <h4>Poin bahasan</h4>
  <p>• d∈I⇒(d)⊆I; • pembagian⇒I⊆(d); • I=(d)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 9A; pada subbab ini fokusnya: d∈I⇒(d)⊆I;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: d∈I⇒(d)⊆I; lalu pembagian⇒I⊆(d); lalu I=(d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan tulis bukti untuk F[x] dengan ukuran derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 9A; khusus subbab ini ditekankan: d∈I⇒(d)⊆I;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 9C; hasilnya dipakai pada Bab 9E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Dua generator dalam PID</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: d gcd(a,b). ID B19-09E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh Bézout umum dari principalitas.</p>
  <h4>Poin bahasan</h4>
  <p>• (a,b)=(d); • d=ua+vb; • d gcd(a,b)</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 9A; pada subbab ini fokusnya: (a,b)=(d);.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: (a,b)=(d); lalu d=ua+vb; lalu d gcd(a,b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan bedakan definisi PID dari syarat setiap elemen mempunyai faktorisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 9A; khusus subbab ini ditekankan: (a,b)=(d);.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 9D; hasilnya dipakai pada Bab 10A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Irreducible dan prime</h2></summary>
  <p><strong>Catatan:</strong> Dua konsep berimpikasi searah pada domain umum dan menjadi setara pada PID dengan bantuan ideal.</p>
  <details>
  <summary><h3>A. Prime mengakibatkan irreducible</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: pembatalan membuat faktor lain unit. ID B19-10A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan implikasi tanpa asumsi PID.</p>
  <h4>Poin bahasan</h4>
  <p>• p=ab; • p∣a atau p∣b; • pembatalan membuat faktor lain unit</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p≠0 bukan unit; irreducible: p=ab⇒a atau b unit; prime: p∣ab⇒p∣a atau p∣b. Pada contoh Z[s],s²=−5,N(a+bs)=a²+5b²=z z̄ dan N(zw)=N(z)N(w).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: p=ab; lalu p∣a atau p∣b; lalu pembatalan membuat faktor lain unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan p prima biasa dalam Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Semua pembagian dilakukan dalam domain yang disebut.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 9E; hasilnya dipakai pada Bab 10B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Ideal irreducible dalam PID</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: irreducible memaksa d unit atau c unit. ID B19-10B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (p) maximal untuk p irreducible.</p>
  <h4>Poin bahasan</h4>
  <p>• (p)⊆(d)⊆D; • p=dc; • irreducible memaksa d unit atau c unit</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 10A; pada subbab ini fokusnya: (p)⊆(d)⊆D;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: (p)⊆(d)⊆D; lalu p=dc; lalu irreducible memaksa d unit atau c unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan bandingkan ideal(x) pada F[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 10A; khusus subbab ini ditekankan: (p)⊆(d)⊆D;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 10A; hasilnya dipakai pada Bab 10C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. PID membuat irreducible prime</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: (p) prime⇒p prime. ID B19-10C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan maximal dan prime ideal.</p>
  <h4>Poin bahasan</h4>
  <p>• (p) maximal; • D/(p) field; • (p) prime⇒p prime</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 10A; pada subbab ini fokusnya: (p) maximal;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: (p) maximal; lalu D/(p) field; lalu (p) prime⇒p prime.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rujuk quotient Buku18 tanpa mengasumsikan UFD lebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 10A; khusus subbab ini ditekankan: (p) maximal;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 10B; hasilnya dipakai pada Bab 10D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Tandingan domain non-UFD</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: 2 tidak membagi1±s. ID B19-10D; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan irreducible dari prime.</p>
  <h4>Poin bahasan</h4>
  <p>• D=Z[√−5]; • 6=2·3=(1+s)(1−s); • 2 tidak membagi1±s</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 10A; pada subbab ini fokusnya: D=Z[√−5];.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: D=Z[√−5]; lalu 6=2·3=(1+s)(1−s); lalu 2 tidak membagi1±s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan tunjuk2 irreducible dari norma a²+5b² yang tak bernilai2.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 10A; khusus subbab ini ditekankan: D=Z[√−5];.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 10C; hasilnya dipakai pada Bab 10E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Norma sebagai saksi irreducible</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: norma2 dan3 mustahil. ID B19-10E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan empat faktor pada contoh benar-benar irreducible.</p>
  <h4>Poin bahasan</h4>
  <p>• norma2=4,norma3=9; • norma1±s=6; • norma2 dan3 mustahil</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 10A; pada subbab ini fokusnya: norma2=4,norma3=9;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: norma2=4,norma3=9; lalu norma1±s=6; lalu norma2 dan3 mustahil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan buktikan faktor-faktor dua dekomposisi6 tidak associate.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 10A; khusus subbab ini ditekankan: norma2=4,norma3=9;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 10D; hasilnya dipakai pada Bab 11A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Keberadaan faktorisasi dalam PID</h2></summary>
  <p><strong>Catatan:</strong> Keberadaan faktor irreducible diturunkan dari berhentinya rantai ideal principal, bukan diasumsikan sebagai bagian domain.</p>
  <details>
  <summary><h3>A. Union rantai ideal</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: perkalian menyerap. ID B19-11A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan union rantai tetap ideal.</p>
  <h4>Poin bahasan</h4>
  <p>• dua elemen masuk satu tahap; • jumlah tertutup; • perkalian menyerap</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai (a₁)⊆(a₂)⊆… pada PID.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: dua elemen masuk satu tahap; lalu jumlah tertutup; lalu perkalian menyerap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan jelaskan mengapa union dua ideal tanpa rantai dapat gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembangunan teori Noetherian umum Buku24.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 10E; hasilnya dipakai pada Bab 11B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Stabilisasi rantai</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: I_N=I dan tahap berikut sama. ID B19-11B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ACC ideal pada PID.</p>
  <h4>Poin bahasan</h4>
  <p>• union I=(d); • d berada I_N; • I_N=I dan tahap berikut sama</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 11A; pada subbab ini fokusnya: union I=(d);.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: union I=(d); lalu d berada I_N; lalu I_N=I dan tahap berikut sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan rantai (2ⁿ) menurun untuk membedakan arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 11A; khusus subbab ini ditekankan: union I=(d);.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 11A; hasilnya dipakai pada Bab 11C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Pemfaktoran elemen reducible</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: equality memaksa c unit. ID B19-11C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun rantai jika faktorisasi terus gagal.</p>
  <h4>Poin bahasan</h4>
  <p>• a=bc nonunit; • (a)⊊(b); • equality memaksa c unit</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 11A; pada subbab ini fokusnya: a=bc nonunit;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: a=bc nonunit; lalu (a)⊊(b); lalu equality memaksa c unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan a=12=3·4 di Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 11A; khusus subbab ini ditekankan: a=bc nonunit;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 11B; hasilnya dipakai pada Bab 11D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Bukti kontradiksi keberadaan</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: pilihan berulang dinyatakan sebagai latar himpunan. ID B19-11D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan faktorisasi hingga.</p>
  <h4>Poin bahasan</h4>
  <p>• jika a tidak terfaktor pilih faktor gagal; • ulangi ideal naik ketat; • ACC melarang; • pilihan berulang dinyatakan sebagai latar himpunan</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 11A; pada subbab ini fokusnya: jika a tidak terfaktor pilih faktor gagal;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: jika a tidak terfaktor pilih faktor gagal; lalu ulangi ideal naik ketat; lalu ACC melarang; lalu pilihan berulang dinyatakan sebagai latar himpunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nyatakan pilihan berulang sebagai dependent choice standar; latihan jelaskan unit dikecualikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 11A; khusus subbab ini ditekankan: jika a tidak terfaktor pilih faktor gagal;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 11C; hasilnya dipakai pada Bab 11E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Kasus unit dan nol</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: elemen nonnol nonunit terfaktor. ID B19-11E; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan domain berlakunya theorem.</p>
  <h4>Poin bahasan</h4>
  <p>• unit produk kosong; • nol dikecualikan; • elemen nonnol nonunit terfaktor</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 11A; pada subbab ini fokusnya: unit produk kosong;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: unit produk kosong; lalu nol dikecualikan; lalu elemen nonnol nonunit terfaktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan mengapa0 tidak dimasukkan dalam uniqueness faktorisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 11A; khusus subbab ini ditekankan: unit produk kosong;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 11D; hasilnya dipakai pada Bab 12A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Keunikan faktorisasi dalam PID</h2></summary>
  <p><strong>Catatan:</strong> Gunakan primeness untuk memasangkan satu faktor lalu lakukan induksi jumlah faktor.</p>
  <details>
  <summary><h3>A. Pembagian produk hingga</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: p∣qⱼ untuk suatu j. ID B19-12A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas definisi prime ke banyak faktor.</p>
  <h4>Poin bahasan</h4>
  <p>• p∣q₁…qₛ; • induksi s; • p∣qⱼ untuk suatu j</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a=u p₁…pᵣ=v q₁…qₛ dengan faktor irreducible.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: p∣q₁…qₛ; lalu induksi s; lalu p∣qⱼ untuk suatu j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan p=3 pada produk2·5·9.</p>
  <h4>Batas Cakupan</h4>
  <p>Keunikan sampai unit dan urutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 11E; hasilnya dipakai pada Bab 12B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Memasangkan faktor</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: qⱼ irreducible⇒c unit. ID B19-12B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pembagi irreducible lain harus associate.</p>
  <h4>Poin bahasan</h4>
  <p>• p∣qⱼ; • qⱼ=pc; • qⱼ irreducible⇒c unit</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 12A; pada subbab ini fokusnya: p∣qⱼ;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: p∣qⱼ; lalu qⱼ=pc; lalu qⱼ irreducible⇒c unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan pasangkan faktor12=2·2·3 dan(−3)(−2)2.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 12A; khusus subbab ini ditekankan: p∣qⱼ;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 12A; hasilnya dipakai pada Bab 12C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Pembatalan satu pasangan</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: batalkan p≠0. ID B19-12C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi panjang faktorisasi.</p>
  <h4>Poin bahasan</h4>
  <p>• qⱼ=εp; • pindahkan unit; • batalkan p≠0</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 12A; pada subbab ini fokusnya: qⱼ=εp;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: qⱼ=εp; lalu pindahkan unit; lalu batalkan p≠0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tulis sisa equality setelah membatalkan faktor3.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 12A; khusus subbab ini ditekankan: qⱼ=εp;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 12B; hasilnya dipakai pada Bab 12D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Induksi uniqueness</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: r=s dan multiset associate sama. ID B19-12D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan PID⇒UFD.</p>
  <h4>Poin bahasan</h4>
  <p>• basis panjang0; • pasangan dan pembatalan; • r=s dan multiset associate sama</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 12A; pada subbab ini fokusnya: basis panjang0;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: basis panjang0; lalu pasangan dan pembatalan; lalu r=s dan multiset associate sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan jelaskan mengapa basis produk kosong tidak sama dengan faktor0.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 12A; khusus subbab ini ditekankan: basis panjang0;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 12C; hasilnya dipakai pada Bab 12E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Sertifikat lengkap UFD</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: pakai theorem uniqueness. ID B19-12E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan existence dan uniqueness.</p>
  <h4>Poin bahasan</h4>
  <p>• tulis dekomposisi; • buktikan faktor irreducible; • pakai theorem uniqueness</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 12A; pada subbab ini fokusnya: tulis dekomposisi;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: tulis dekomposisi; lalu buktikan faktor irreducible; lalu pakai theorem uniqueness.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Faktorkan12 di Z lalu jabarkan bukti tiap lapis, bukan hanya hasil numerik.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 12A; khusus subbab ini ditekankan: tulis dekomposisi;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 12D; hasilnya dipakai pada Bab 13A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Struktur pembagi dalam UFD</h2></summary>
  <p><strong>Catatan:</strong> Setelah theorem PID, pindah ke domain UFD umum dan jelaskan valuasi faktor untuk gcd serta lcm.</p>
  <details>
  <summary><h3>A. Irreducible prime dalam UFD</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: satu faktor a atau b associate p. ID B19-13A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan lemma menggunakan uniqueness.</p>
  <h4>Poin bahasan</h4>
  <p>• p∣ab; • bandingkan faktor ab dan pc; • satu faktor a atau b associate p</p>
  <h4>Definisi &amp; notasi</h4>
  <p>UFD domain dengan faktorisasi unik sampai unit/urutan; vₚ(a) eksponen p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: p∣ab; lalu bandingkan faktor ab dan pc; lalu satu faktor a atau b associate p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan mengapa argumen ini gagal di Z[√−5].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyimpulkan setiap UFD principal.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 12E; hasilnya dipakai pada Bab 13B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. Gcd dari eksponen minimum</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: uji sifat universal. ID B19-13B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun gcd tanpa algoritme Euclid.</p>
  <h4>Poin bahasan</h4>
  <p>• a=u∏pᵉ,b=v∏pᶠ; • d=∏p^min(e,f); • uji sifat universal</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 13A; pada subbab ini fokusnya: a=u∏pᵉ,b=v∏pᶠ;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: a=u∏pᵉ,b=v∏pᶠ; lalu d=∏p^min(e,f); lalu uji sifat universal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>gcd(72,90)=18; latihan faktor koefisien unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 13A; khusus subbab ini ditekankan: a=u∏pᵉ,b=v∏pᶠ;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 13A; hasilnya dipakai pada Bab 13C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Lcm dari maksimum</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: semua kelipatan bersama dibagi m. ID B19-13C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun lcm yang kompatibel dengan gcd.</p>
  <h4>Poin bahasan</h4>
  <p>• m=∏p^max(e,f); • a,b∣m; • semua kelipatan bersama dibagi m</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 13A; pada subbab ini fokusnya: m=∏p^max(e,f);.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: m=∏p^max(e,f); lalu a,b∣m; lalu semua kelipatan bersama dibagi m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>lcm(72,90)=360; periksa gcd·lcm=72·90.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 13A; khusus subbab ini ditekankan: m=∏p^max(e,f);.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 13B; hasilnya dipakai pada Bab 13D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Hukum hasil kali gcd dan lcm</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: normalisasi bila tersedia. ID B19-13D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan equality hanya sampai unit umum.</p>
  <h4>Poin bahasan</h4>
  <p>• min(e,f)+max(e,f)=e+f; • dm~ab; • normalisasi bila tersedia</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 13A; pada subbab ini fokusnya: min(e,f)+max(e,f)=e+f;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: min(e,f)+max(e,f)=e+f; lalu dm~ab; lalu normalisasi bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan a=−6,b=10 di Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 13A; khusus subbab ini ditekankan: min(e,f)+max(e,f)=e+f;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 13C; hasilnya dipakai pada Bab 13E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Coprime bukan comaximal</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: evaluasi konstanta genap. ID B19-13E; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan gcd1 dan ideal jumlah seluruh ring.</p>
  <h4>Poin bahasan</h4>
  <p>• gcd(2,x)=1 di Z[x]; • (2,x) proper; • evaluasi konstanta genap</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 13A; pada subbab ini fokusnya: gcd(2,x)=1 di Z[x];.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: gcd(2,x)=1 di Z[x]; lalu (2,x) proper; lalu evaluasi konstanta genap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan temukan mengapa lemma Euclid UFD tidak memberi Bézout.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 13A; khusus subbab ini ditekankan: gcd(2,x)=1 di Z[x];.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 13D; hasilnya dipakai pada Bab 14A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Content dan lemma Gauss</h2></summary>
  <p><strong>Catatan:</strong> Content memisahkan faktor koefisien dari bagian primitive; bukti produk primitive memakai reduksi modulo prime.</p>
  <details>
  <summary><h3>A. Memisahkan content</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: content f₀ unit. ID B19-14A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis f=c(f)f₀ dengan f₀ primitive.</p>
  <h4>Poin bahasan</h4>
  <p>• gcd koefisien; • bagi semua koefisien; • content f₀ unit</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D UFD; content c(f) gcd koefisien nonnol sampai unit; primitive berarti content unit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: gcd koefisien; lalu bagi semua koefisien; lalu content f₀ unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>6x²+9x+3=3(2x²+3x+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Polynomial nol ditangani terpisah, bukan dinormalisasi menjadi primitive.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 13E; hasilnya dipakai pada Bab 14B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>B. Primitive bukan monik</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: monik selalu primitive. ID B19-14B; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua normalisasi.</p>
  <h4>Poin bahasan</h4>
  <p>• gcd koefisien1; • leading coefficient boleh bukan1; • monik selalu primitive</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 14A; pada subbab ini fokusnya: gcd koefisien1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: gcd koefisien1; lalu leading coefficient boleh bukan1; lalu monik selalu primitive.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>2x+1 primitive di Z[x] tetapi tidak monik.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 14A; khusus subbab ini ditekankan: gcd koefisien1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 14A; hasilnya dipakai pada Bab 14C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>C. Produk primitive</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: salah satu f,g nol modulo p. ID B19-14C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan lemma Gauss.</p>
  <h4>Poin bahasan</h4>
  <p>• jika p membagi seluruh fg; • reduksi ke(D/(p))[x] domain; • salah satu f,g nol modulo p</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 14A; pada subbab ini fokusnya: jika p membagi seluruh fg;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: jika p membagi seluruh fg; lalu reduksi ke(D/(p))[x] domain; lalu salah satu f,g nol modulo p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan cocokkan dengan bukti indeks koefisien pertama pada sumber.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 14A; khusus subbab ini ditekankan: jika p membagi seluruh fg;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 14B; hasilnya dipakai pada Bab 14D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>D. Content produk</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: bandingkan koefisien. ID B19-14D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh c(fg)~c(f)c(g).</p>
  <h4>Poin bahasan</h4>
  <p>• keluarkan content f,g; • bagian primitive berproduk primitive; • bandingkan koefisien</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 14A; pada subbab ini fokusnya: keluarkan content f,g;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: keluarkan content f,g; lalu bagian primitive berproduk primitive; lalu bandingkan koefisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk(2x+2)(3x+6),content hasil6.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 14A; khusus subbab ini ditekankan: keluarkan content f,g;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 14C; hasilnya dipakai pada Bab 14E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>E. Faktor konstanta</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: p tetap prime polynomial. ID B19-14E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan prime D dan D[x].</p>
  <h4>Poin bahasan</h4>
  <p>• D[x]/(p)≅(D/(p))[x]; • target domain; • p tetap prime polynomial</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 14A; pada subbab ini fokusnya: D[x]/(p)≅(D/(p))[x];.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: D[x]/(p)≅(D/(p))[x]; lalu target domain; lalu p tetap prime polynomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan p=2 dalam Z[x], berbeda dari konstanta2 di Q[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 14A; khusus subbab ini ditekankan: D[x]/(p)≅(D/(p))[x];.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 14D; hasilnya dipakai pada Bab 15A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Mengangkat faktor dari medan pecahan</h2></summary>
  <p><strong>Catatan:</strong> Penyebut boleh dibersihkan, tetapi kesimpulan kembali ke D memakai content agar tidak kehilangan faktor skalar.</p>
  <details>
  <summary><h3>A. Medan pecahan singkat</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: invers a/b=b/a bila a≠0. ID B19-15A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun pecahan yang dipakai pada pengangkatan.</p>
  <h4>Poin bahasan</h4>
  <p>• a/b=c/d iff ad=bc; • operasi silang; • invers a/b=b/a bila a≠0</p>
  <h4>Definisi &amp; notasi</h4>
  <p>K=Frac(D),D UFD; semua penyebut nonnol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: a/b=c/d iff ad=bc; lalu operasi silang; lalu invers a/b=b/a bila a≠0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan(2/3)+(1/6)=5/6; cek pembatalan menjamin bebas wakil.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi umum localization dimiliki Buku25, hanya pecahan domain sebagai alat di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 14E; hasilnya dipakai pada Bab 15B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>B. Membersihkan penyebut</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: keluarkan content. ID B19-15B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah polynomial K[x] menjadi skalar kali primitive.</p>
  <h4>Poin bahasan</h4>
  <p>• pilih produk penyebut s; • sf∈D[x]; • keluarkan content</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 15A; pada subbab ini fokusnya: pilih produk penyebut s;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: pilih produk penyebut s; lalu sf∈D[x]; lalu keluarkan content.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>f=x/2+1/3=(1/6)(3x+2).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 15A; khusus subbab ini ditekankan: pilih produk penyebut s;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 15A; hasilnya dipakai pada Bab 15C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>C. Skalar antar primitive</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: simetri memberi a unit. ID B19-15C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan primitive f=λg memaksa λ unit D.</p>
  <h4>Poin bahasan</h4>
  <p>• λ=a/b dengan gcd(a,b)=1; • b membagi semua koefisien g⇒b unit; • simetri memberi a unit</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 15A; pada subbab ini fokusnya: λ=a/b dengan gcd(a,b)=1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: λ=a/b dengan gcd(a,b)=1; lalu b membagi semua koefisien g⇒b unit; lalu simetri memberi a unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan mengapa primitive diperlukan, memakai2x+2 dan x+1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 15A; khusus subbab ini ditekankan: λ=a/b dengan gcd(a,b)=1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 15B; hasilnya dipakai pada Bab 15D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>D. Lift faktorisasi</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: αβ unit dari content. ID B19-15D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan faktor nonkonstan K[x] menjadi D[x].</p>
  <h4>Poin bahasan</h4>
  <p>• f primitive=gh; • g=αg₀,h=βh₀; • αβ unit dari content</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 15A; pada subbab ini fokusnya: f primitive=gh;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: f primitive=gh; lalu g=αg₀,h=βh₀; lalu αβ unit dari content.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan f=x²−1 dan faktor x±1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 15A; khusus subbab ini ditekankan: f primitive=gh;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 15C; hasilnya dipakai pada Bab 15E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>E. Criterion irreducible</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: faktor konstanta nonunit ditolak primitive. ID B19-15E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan primitive positif derajat irreducible di D[x] iff di K[x].</p>
  <h4>Poin bahasan</h4>
  <p>• arah lift faktor; • arah embedding; • faktor konstanta nonunit ditolak primitive</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 15A; pada subbab ini fokusnya: arah lift faktor;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: arah lift faktor; lalu arah embedding; lalu faktor konstanta nonunit ditolak primitive.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>2x+1 irreducible di Z[x]; konstanta2 bukan primitive dan perlu kasus terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 15A; khusus subbab ini ditekankan: arah lift faktor;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 15D; hasilnya dipakai pada Bab 16A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Polynomial di atas UFD tetap UFD</h2></summary>
  <p><strong>Catatan:</strong> Gabungkan faktorisasi koefisien di D dengan faktorisasi primitive di K[x], lalu kendalikan uniqueness melalui Gauss.</p>
  <details>
  <summary><h3>A. Keberadaan faktor polynomial</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: f₀ terfaktor di K[x] lalu lift. ID B19-16A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun seluruh faktor irreducible.</p>
  <h4>Poin bahasan</h4>
  <p>• f=c f₀; • c terfaktor di D; • f₀ terfaktor di K[x] lalu lift</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D UFD,K=Frac(D); K[x] ED sehingga UFD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: f=c f₀; lalu c terfaktor di D; lalu f₀ terfaktor di K[x] lalu lift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan6x²+9x+3=3(2x+1)(x+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai theorem yang sedang dibuktikan untuk menjamin Gauss.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 15E; hasilnya dipakai pada Bab 16B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>B. Dua jenis irreducible</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: setiap faktor masuk salah satu. ID B19-16B; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan konstanta prime dan primitive positif derajat.</p>
  <h4>Poin bahasan</h4>
  <p>• konstanta irreducible D; • primitive irreducible K[x]; • setiap faktor masuk salah satu</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 16A; pada subbab ini fokusnya: konstanta irreducible D;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: konstanta irreducible D; lalu primitive irreducible K[x]; lalu setiap faktor masuk salah satu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan bandingkan2 dan x+1 dalam Z[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 16A; khusus subbab ini ditekankan: konstanta irreducible D;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 16A; hasilnya dipakai pada Bab 16C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>C. Prime primitive</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: lift pembagian memakai content. ID B19-16C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan faktor primitive irreducible tetap prime.</p>
  <h4>Poin bahasan</h4>
  <p>• p∣fg di K[x]; • p∣f atau g; • lift pembagian memakai content</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 16A; pada subbab ini fokusnya: p∣fg di K[x];.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: p∣fg di K[x]; lalu p∣f atau g; lalu lift pembagian memakai content.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan p=x+1 membagi f=x²−1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 16A; khusus subbab ini ditekankan: p∣fg di K[x];.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 16B; hasilnya dipakai pada Bab 16D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>D. Uniqueness polynomial</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: pasangkan faktor dan batalkan. ID B19-16D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan theorem D[x] UFD.</p>
  <h4>Poin bahasan</h4>
  <p>• semua irreducible prime; • keberadaan sudah dibangun; • pasangkan faktor dan batalkan</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 16A; pada subbab ini fokusnya: semua irreducible prime;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: semua irreducible prime; lalu keberadaan sudah dibangun; lalu pasangkan faktor dan batalkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada Z[x] tanpa mengklaim Z[x] PID.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 16A; khusus subbab ini ditekankan: semua irreducible prime;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 16C; hasilnya dipakai pada Bab 16E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>E. Iterasi banyak variabel</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: induksi finite variabel. ID B19-16E; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengulangi theorem dengan ring koefisien baru.</p>
  <h4>Poin bahasan</h4>
  <p>• D[x] UFD; • lalu(D[x])[y] UFD; • induksi finite variabel</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 16A; pada subbab ini fokusnya: D[x] UFD;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: D[x] UFD; lalu lalu(D[x])[y] UFD; lalu induksi finite variabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Z[x,y] UFD; batas teori Gröbner milik Buku38.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 16A; khusus subbab ini ditekankan: D[x] UFD;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 16D; hasilnya dipakai pada Bab 17A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Kriteria irreducibility melalui reduksi</h2></summary>
  <p><strong>Catatan:</strong> Alasan struktural Gauss dipakai untuk dua kriteria, bukan mengulang daftar teknik elementer Buku05.</p>
  <details>
  <summary><h3>A. Reduksi modulo prime</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: f̄ irreducible⇒kontradiksi faktor. ID B19-17A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan criterion saat leading coefficient tidak hilang.</p>
  <h4>Poin bahasan</h4>
  <p>• f=gh primitive; • reduksi menjaga jumlah derajat; • f̄ irreducible⇒kontradiksi faktor</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f∈Z[x] primitive; p prima; derajat reduksi harus dipertahankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: f=gh primitive; lalu reduksi menjaga jumlah derajat; lalu f̄ irreducible⇒kontradiksi faktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>x²+1 mod3 tidak berakar sehingga irreducible di Q[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan algoritme faktorisasi bilangan umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 16E; hasilnya dipakai pada Bab 17B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>B. Batas derajat rendah</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: cek derajat dahulu. ID B19-17B; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa uji akar hanya cukup derajat2 atau3.</p>
  <h4>Poin bahasan</h4>
  <p>• faktor reducible degree2/3 punya faktor linear; • degree4 bisa2+2; • cek derajat dahulu</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 17A; pada subbab ini fokusnya: faktor reducible degree2/3 punya faktor linear;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: faktor reducible degree2/3 punya faktor linear; lalu degree4 bisa2+2; lalu cek derajat dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>(x²+1)(x²+2) reducible di Q[x] tanpa akar rasional.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 17A; khusus subbab ini ditekankan: faktor reducible degree2/3 punya faktor linear;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 17A; hasilnya dipakai pada Bab 17C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>C. Eisenstein dari konstanta</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: p² membagi konstanta f bertentangan. ID B19-17C; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan criterion p dan p².</p>
  <h4>Poin bahasan</h4>
  <p>• modulo p faktor jadi monomial; • dua konstanta terbagi p; • p² membagi konstanta f bertentangan</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 17A; pada subbab ini fokusnya: modulo p faktor jadi monomial;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: modulo p faktor jadi monomial; lalu dua konstanta terbagi p; lalu p² membagi konstanta f bertentangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>x³−2 Eisenstein p=2; latihan x⁵−3.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 17A; khusus subbab ini ditekankan: modulo p faktor jadi monomial;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 17B; hasilnya dipakai pada Bab 17D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, §17.3, Theorem 17.17 (Eisenstein’s Criterion).</p>
  </details>
  <details>
  <summary><h3>D. Shift variabel</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: gunakan Eisenstein pada hasil. ID B19-17D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempertahankan irreducibility lewat automorfisme.</p>
  <h4>Poin bahasan</h4>
  <p>• x↦x+1; • invers x↦x−1; • gunakan Eisenstein pada hasil</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 17A; pada subbab ini fokusnya: x↦x+1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: x↦x+1; lalu invers x↦x−1; lalu gunakan Eisenstein pada hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Φ₅(x+1)=x⁴+5x³+10x²+10x+5.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 17A; khusus subbab ini ditekankan: x↦x+1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 17C; hasilnya dipakai pada Bab 17E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan criterion bukan reducible</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: cari argumen lain. ID B19-17E; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat cukup dari syarat perlu.</p>
  <h4>Poin bahasan</h4>
  <p>• tidak ada prime cocok; • theorem tak memberi keputusan; • cari argumen lain</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 17A; pada subbab ini fokusnya: tidak ada prime cocok;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: tidak ada prime cocok; lalu theorem tak memberi keputusan; lalu cari argumen lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>x²+1 tidak Eisenstein langsung tetapi irreducible di Q[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 17A; khusus subbab ini ditekankan: tidak ada prime cocok;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 17D; hasilnya dipakai pada Bab 18A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 17 "Polynomials".</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Pemisahan ED, PID, dan UFD</h2></summary>
  <p><strong>Catatan:</strong> Evaluasi akhir menuntut bukti setiap panah dan counterexample yang benar, tanpa membalik hasil karena diagram tampak simetris.</p>
  <details>
  <summary><h3>A. Diagram implikasi</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: prime⇒unik. ID B19-18A; peran fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan bukti yang tidak sirkular.</p>
  <h4>Poin bahasan</h4>
  <p>• ukuran minimum⇒principal; • ACC⇒faktor; • prime⇒unik</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ED⇒PID⇒UFD⇒domain; converse tidak diasumsikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: ukuran minimum⇒principal; lalu ACC⇒faktor; lalu prime⇒unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan tandai prasyarat tiga panah pada Z[i].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim telah membuktikan contoh PID non-ED.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 17E; hasilnya dipakai pada Bab 18B. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>B. UFD yang bukan PID</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: kontradiksi terhadap asumsi. ID B19-18B; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ideal(2,x) tidak principal.</p>
  <h4>Poin bahasan</h4>
  <p>• jika(2,x)=(d),d membagi2,x⇒unit; • ideal proper lewat konstanta genap; • kontradiksi terhadap asumsi</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 18A; pada subbab ini fokusnya: jika(2,x)=(d),d membagi2,x⇒unit;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: jika(2,x)=(d),d membagi2,x⇒unit; lalu ideal proper lewat konstanta genap; lalu kontradiksi terhadap asumsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Z[x] UFD dari Gauss; latihan mengapa argumen juga butuh unit D[x].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 18A; khusus subbab ini ditekankan: jika(2,x)=(d),d membagi2,x⇒unit;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 18A; hasilnya dipakai pada Bab 18C. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>C. Domain bukan UFD</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: faktor tidak associate via norma. ID B19-18C; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum sertifikat dua faktorisasi berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>• 6=2·3=(1+s)(1−s); • semua irreducible; • faktor tidak associate via norma</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 18A; pada subbab ini fokusnya: 6=2·3=(1+s)(1−s);.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: 6=2·3=(1+s)(1−s); lalu semua irreducible; lalu faktor tidak associate via norma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di Z[√−5],latihan tunjuk kegagalan primeness2.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 18A; khusus subbab ini ditekankan: 6=2·3=(1+s)(1−s);.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 18B; hasilnya dipakai pada Bab 18D. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>D. Medan koefisien menentukan hasil</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: tulis Bézout yang sah. ID B19-18D; peran inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan data yang sama pada dua ring.</p>
  <h4>Poin bahasan</h4>
  <p>• gcd(x²+1,x+1) di Q[x]=1; • di F2[x]=x+1; • tulis Bézout yang sah</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 18A; pada subbab ini fokusnya: gcd(x²+1,x+1) di Q[x]=1;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: gcd(x²+1,x+1) di Q[x]=1; lalu di F2[x]=x+1; lalu tulis Bézout yang sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan jelaskan mengapa1/2 tidak dapat direduksi mod2.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 18A; khusus subbab ini ditekankan: gcd(x²+1,x+1) di Q[x]=1;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 18C; hasilnya dipakai pada Bab 18E. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
  <details>
  <summary><h3>E. Dossier gcd sampai ideal</h3></summary>
  <p><strong>Catatan:</strong> Titik penentu argumen: verifikasi pembagian dan identitas. ID B19-18E; peran uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan algoritme, sertifikat dan batas.</p>
  <h4>Poin bahasan</h4>
  <p>• hitung gcd; • pulihkan koefisien; • verifikasi pembagian dan identitas</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dan definisi dasar mengikuti Bab 18A; pada subbab ini fokusnya: hitung gcd;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja berurutan: hitung gcd; lalu pulihkan koefisien; lalu verifikasi pembagian dan identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk252,198 tulis18=4·252−5·198 dan ideal(252,198)=(18).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas umum mengikuti Bab 18A; khusus subbab ini ditekankan: hitung gcd;.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan Bab 18D; hasilnya dipakai pada Buku 20 Bab 1A. Sumber: Thomas W. Judson, Abstract Algebra: Theory and Applications, Annual Edition 2024, bab 18 "Integral Domains".</p>
  </details>
</details>

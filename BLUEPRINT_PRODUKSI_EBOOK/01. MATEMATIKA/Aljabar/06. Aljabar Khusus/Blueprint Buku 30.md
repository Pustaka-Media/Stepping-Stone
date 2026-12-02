<h1>Aljabar Lie: Komutator, Homomorfisme, dan Representasi Dasar</h1>
<h2>Daftar Bab Buku 30</h2>
<details>
<summary><h2>Bab 1: Aksioma bracket dan characteristic</h2></summary>
  <p><strong>Catatan:</strong> Batas: aljabar Lie — komutator, turunan, homomorfisme, dan contoh klasik termasuk representasi dasar. Grup Lie beserta sisi manifoldnya menjadi milik cabang Geometri dan Topologi; teori grup abstrak di Buku 12–16. Alternating lebih aman daripada skew sebagai aksioma. Definisi Bab: k field, L vector space, [−, −] bilinear, [x,x]=0 dan Jacobi cyclic sum nol. Batas Bab: Contoh struktural inti atas Q atau C kecuali counterexample char2.</p>

  <details>
  <summary><h3>A. Bilinear bracket</h3></summary>
  <p><strong>Catatan:</strong> Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Pada kasus [2a+b,c], [a,c]=a, [b,c]=b, koefisien a pada [2a+b,c] bernilai 2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien a pada [2a+b,c] untuk data [2a+b,c], [a,c]=a, [b,c]=b.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa additivity dan scalar kedua slot; • membedakan bracket dan perkalian scalar; • mendefinisikan structure constants</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Braket Lie adalah peta bilinear alternating pada ruang vektor yang memenuhi identitas Jacobi; karakteristik medan tetap menentukan konsekuensi tanda. Notasi lokal: [ei, ej]=Σr cijr er. Bracket alternating: [x,x]=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi [2a+b,c], [a,c]=a, [b,c]=b; substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien a pada [2a+b,c]. 2) Hitung koefisien a pada [2a+b,c] dari data [2a+b,c], [a,c]=a, [b,c]=b dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [e_i,e_j]=Σ_k c_ijk e_k menyatakan bracket lewat konstanta struktur. Pada aljabar Lie 2-dimensi berbasis a,c dengan [a,c]=a, [c,a]=−a, [a,a]=[c,c]=0, bilinearitas memberi [2a,c]=2a; untuk data [a,c]=a, [b,c]=b diperoleh [2a+b,c]=2a+b sehingga koefisien a ialah 2. Latihan: hitung [3a,c] (kunci: 3a). Witness gagal Jacobi lihat B30-01E (orientasi maju).</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. uji alternating tidak menggantikan pemeriksaan Jacobi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-01B, B30-01C, B30-01D, B30-01E; Orientasi: Untuk melanjutkan ke Alternating menghasilkan skew, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Bilinear bracket; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [2a+b,c], [a,c]=a, [b,c]=b; 2 × 1 = 2 memeriksa koefisien a pada [2a+b,c]. Karena itu, jangan abaikan bahwa uji alternating tidak menggantikan pemeriksaan Jacobi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Alternating menghasilkan skew</h3></summary>
  <p><strong>Catatan:</strong> B30-01B — Alternating menghasilkan skew: Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Data [x+y,x+y], [x,y]=4e, [y,x]=−4e memberi koefisien e pada [x+y,x+y]=4 − 4 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e pada [x+y,x+y] untuk data [x+y,x+y], [x,y]=4e, [y,x]=−4e.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan [x+y, x+y]=0; • menghapus diagonal; • memperoleh [x, y]=−[y, x]</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: x, y∈L, [x,x]=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi [x+y,x+y], [x,y]=4e, [y,x]=−4e; substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien e pada [x+y,x+y]. 2) Hitung koefisien e pada [x+y,x+y] dari data [x+y,x+y], [x,y]=4e, [y,x]=−4e dengan substitusi eksak 4 − 4 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Q² tetapkan β bilinear dengan β(e₁,e₂)=e₁, β(e₂,e₁)=−e₁, β(e₁,e₁)=β(e₂,e₂)=0; maka β alternating dan β(e₁+e₂,e₁+e₂)=0. Latihan: hitung β(e₁+2e₂,e₁+2e₂) (kunci: 0). Witness gagal Jacobi lihat B30-01E (orientasi maju).</p>

  <h4>Batas Cakupan</h4>
  <p>k field arbitrary; termasuk characteristic2, alternating tetap aksioma.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-01A; Pemakai: B30-01C, B30-01D, B30-01E; Orientasi: Untuk melanjutkan ke Jacobi dalam dua bentuk, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Alternating menghasilkan skew; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; uji alternating tidak menggantikan pemeriksaan Jacobi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Jacobi dalam dua bentuk</h3></summary>
  <p><strong>Catatan:</strong> Untuk Jacobi dalam dua bentuk, periksa hal ini: Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Data [e,[h,f]] dan [[e,h],f] pada sl2(Q) memberi koefisien h pada kedua sisi identitas derivasi=−2 × 1 = -2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien h pada kedua sisi identitas derivasi untuk data [e,[h,f]] dan [[e,h],f] pada sl2(Q).</p>

  <h4>Poin bahasan</h4>
  <p>• mengganti [z, x] dengan −[x, z]; • menyusun cyclic sum; • memperoleh ad_x derivation identity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: J(x, y, z) cyclic Jacobi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi [e,[h,f]] dan [[e,h],f] pada sl2(Q); substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien h pada kedua sisi identitas derivasi. 2) Hitung koefisien h pada kedua sisi identitas derivasi dari data [e,[h,f]] dan [[e,h],f] pada sl2(Q) dengan substitusi eksak −2 × 1 = -2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [x, [y, z]]=[[x, y], z]+[y, [x, z]]. Pada masukan [e,[h,f]] dan [[e,h],f] pada sl2(Q), koefisien h pada kedua sisi identitas derivasi dihitung −2 × 1 = -2. Latihan: menyusun cyclic sum dengan masukan [e,[h,f]] dan [[e,h],f] pada sl2(Q).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Jacobi dalam dua bentuk": kesimpulan dibatasi pada fokus mengganti [z, x] dengan −[x, z];; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-01A, B30-01B; Pemakai: B30-01D, B30-01E; Orientasi: Untuk melanjutkan ke Lie algebra abelian, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Jacobi dalam dua bentuk; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: uji alternating tidak menggantikan pemeriksaan Jacobi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Lie algebra abelian</h3></summary>
  <p><strong>Catatan:</strong> Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Pada kasus [2x+3y,x−y] pada aljabar Lie abelian, koefisien setiap basis pada bracket bernilai 0 × 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien setiap basis pada bracket untuk data [2x+3y,x−y] pada aljabar Lie abelian.</p>

  <h4>Poin bahasan</h4>
  <p>• memberi bracket identik nol; • memeriksa Jacobi tanpa syarat dimensi; • membedakan abelian dan zero space</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: L=k², [x, y]=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi [2x+3y,x−y] pada aljabar Lie abelian; substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu koefisien setiap basis pada braket. 2) Hitung koefisien setiap basis pada braket dari data [2x+3y,x−y] pada aljabar Lie abelian dengan substitusi eksak 0 × 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q² dengan bracket 0 tetap Lie algebra nonzero. Pada masukan [2x+3y,x−y] pada aljabar Lie abelian, koefisien setiap basis pada bracket dihitung 0 × 1 = 0. Latihan: memeriksa Jacobi tanpa syarat dimensi dengan masukan [2x+3y,x−y] pada aljabar Lie abelian.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Lie algebra abelian": kesimpulan dibatasi pada fokus memberi bracket identik nol;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-01A, B30-01B, B30-01C; Pemakai: B30-18C; Orientasi: Untuk melanjutkan ke Sertifikat bracket gagal, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Lie algebra abelian; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [2x+3y,x−y] pada aljabar Lie abelian; 0 × 1 = 0 memeriksa koefisien setiap basis pada bracket. Karena itu, jangan abaikan bahwa uji alternating tidak menggantikan pemeriksaan Jacobi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Sertifikat bracket gagal</h3></summary>
  <p><strong>Catatan:</strong> B30-01E — Sertifikat bracket gagal: Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi. Data Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c memberi koefisien a pada jumlah Jacobi=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien a pada jumlah Jacobi untuk data Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih structure constants bilinear alternating; • mengevaluasi Jacobi pada triple basis; • memberi witness nonzero</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan V=Q a⊕Q b⊕Q c dan β bilinear alternating, dengan β(a,b)=a, β(b,c)=b, β(c,a)=c; tentukan pasangan terbalik dengan tanda minus dan diagonal nol. β adalah calon bracket, belum diasumsikan Lie.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung β(a,β(b,c))+β(b,β(c,a))+β(c,β(a,b)) menggunakan hanya data dan bilinearitas: hasilnya a+b+c≠0; karena itu β bukan bracket Lie.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan β(a,b)=a, β(b,c)=b, β(c,a)=c, jumlah siklik β(a,β(b,c))+β(b,β(c,a))+β(c,β(a,b))=a+b+c≠0, jadi β bukan bracket Lie. Latihan: pada Q-basis u,v,w tetapkan β bilinear alternating dengan β(u,v)=u, β(v,w)=v, β(w,u)=0; hitung jumlah siklik Jacobi pada (u,v,w) dan tentukan apakah β Lie (kunci: u+0+0=u≠0; bukan Lie).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Sertifikat bracket gagal": kesimpulan dibatasi pada fokus memilih structure constants bilinear alternating;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-01A, B30-01B, B30-01C; Pemakai: —; Orientasi: Untuk melanjutkan ke Komutator dari algebra asosiatif, bawa hipotesis uji alternating tidak menggantikan pemeriksaan Jacobi dari Sertifikat bracket gagal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; uji alternating tidak menggantikan pemeriksaan Jacobi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 2: Komutator dari algebra asosiatif</h2></summary>
  <p><strong>Catatan:</strong> Pembatalan words membuktikan Jacobi umum, bukan sampling matrix. Definisi Bab: A associative k-algebra, [x, y]=xy−yx; gln(k)=Mn(k) dengan bracket ini. Batas Bab: A tidak harus commutative; Lie bracket tidak associative umumnya.</p>

  <details>
  <summary><h3>A. Alternating komutator</h3></summary>
  <p><strong>Catatan:</strong> Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Pada kasus [X,X] untuk X=2E12+3E21, entri (1,1) pada komutator dengan dirinya bernilai 2 × 3 − 3 × 2 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan entri (1,1) pada komutator dengan dirinya untuk data [X,X] untuk X=2E12+3E21.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung xx−xx; • memakai distributivity untuk bilinear; • menyatakan semua characteristic</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komutator pada aljabar asosiatif didefinisikan sebagai xy−yx; asosiativitas dan distributivitas, bukan uji contoh terbatas, menjamin identitas Lie. Notasi lokal: A associative, [x, y]=xy−yx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kembangkan komutator atau jumlah Jacobi pada relasi [X,X] untuk X=2E12+3E21 memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi entri (1,1) pada komutator dengan dirinya terlihat. 2) Hitung entri (1,1) pada komutator dengan dirinya dari data [X,X] untuk X=2E12+3E21 dengan substitusi eksak 2 × 3 − 3 × 2 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [I, X]=0. E12E21=E11 dan E21E12=E22, sehingga[E12, E21]=diag(1, −1). Trace0. Hitung [h, E12]=2E12 untuk h diagonal tersebut, lalu bandingkan nested bracket associative yang gagal. Pada masukan [X,X] untuk X=2E12+3E21, entri (1,1) pada komutator dengan dirinya dihitung 2 × 3 − 3 × 2 = 0. Latihan: memakai distributivity untuk bilinear dengan masukan [X,X] untuk X=2E12+3E21.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. pembatalan kata memerlukan asosiativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-02B, B30-02C, B30-02D, B30-02E; Orientasi: Untuk melanjutkan ke Pembatalan Jacobi, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Alternating komutator; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 2 × 3 − 3 × 2 = 0; substitusi [X,X] untuk X=2E12+3E21 memberi entri (1,1) pada komutator dengan dirinya tersebut. Karena itu, jangan abaikan bahwa pembatalan kata memerlukan asosiativitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Pembatalan Jacobi</h3></summary>
  <p><strong>Catatan:</strong> B30-02B — Pembatalan Jacobi: Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Data ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − memberi koefisien xyz pada jumlah Jacobi komutator=1 − 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien xyz pada jumlah Jacobi komutator untuk data ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali −.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan [x, [y, z]] dan dua cyclic terms; • memasangkan dua belas suku; • memakai associativity A</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: words xyz di free associative algebra.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kembangkan komutator atau jumlah Jacobi pada relasi ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi koefisien xyz pada jumlah Jacobi komutator terlihat. 2) Hitung koefisien xyz pada jumlah Jacobi komutator dari data ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali − dengan substitusi eksak 1 − 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: xyz−xzy−yzx+zyx ditambah cyclic terms menjadi 0. Trace0. Pada masukan ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali −, koefisien xyz pada jumlah Jacobi komutator dihitung 1 − 1 = 0. Latihan: memasangkan dua belas suku dengan masukan ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali −.</p>

  <h4>Batas Cakupan</h4>
  <p>pembatalan kata memerlukan asosiativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-02A; Pemakai: B30-02C; Orientasi: Untuk melanjutkan ke Matrix units, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Pembatalan Jacobi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; pembatalan kata memerlukan asosiativitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Matrix units</h3></summary>
  <p><strong>Catatan:</strong> Untuk Matrix units, periksa hal ini: Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Data [E12,E23] dengan EijEkl=δjkEil memberi koefisien E13 pada braket matriks satuan=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien E13 pada braket matriks satuan untuk data [E12,E23] dengan EijEkl=δjkEil.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai Eij Ekl=δjk Eil; • menurunkan bracket formula; • memeriksa dua index</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Eij matrix units.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kembangkan komutator atau jumlah Jacobi pada relasi [E12,E23] dengan EijEkl=δjkEil memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi koefisien E13 pada braket matriks satuan terlihat. 2) Hitung koefisien E13 pada braket matriks satuan dari data [E12,E23] dengan EijEkl=δjkEil dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [E12, E21]=E11−E22. Trace0. Pada masukan [E12,E23] dengan EijEkl=δjkEil, koefisien E13 pada braket matriks satuan dihitung 1 × 1 = 1. Latihan: menurunkan bracket formula dengan masukan [E12,E23] dengan EijEkl=δjkEil.</p>

  <h4>Batas Cakupan</h4>
  <p>pembatalan kata memerlukan asosiativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-02A, B30-02B; Pemakai: B30-02D, B30-02E; Orientasi: Untuk melanjutkan ke Trace commutator, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Matrix units; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: pembatalan kata memerlukan asosiativitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Trace commutator</h3></summary>
  <p><strong>Catatan:</strong> Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Pada kasus tr([2E12,3E21]), jejak komutator dua matriks satuan bernilai 2 × 3 − 3 × 2 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jejak komutator dua matriks satuan untuk data tr([2E12,3E21]).</p>

  <h4>Poin bahasan</h4>
  <p>• menulis tr(XY)=Σij XijYji; • menukar indices; • memperoleh tr[X, Y]=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: tr X=Σi Xii.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kembangkan komutator atau jumlah Jacobi pada relasi tr([2E12,3E21]) memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi jejak komutator dua matriks satuan terlihat. 2) Hitung jejak komutator dua matriks satuan dari data tr([2E12,3E21]) dengan substitusi eksak 2 × 3 − 3 × 2 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sln tertutup bracket, tanpa tertutup ordinary product. Pada masukan tr([2E12,3E21]), jejak komutator dua matriks satuan dihitung 2 × 3 − 3 × 2 = 0. Latihan: menukar indices dengan masukan tr([2E12,3E21]).</p>

  <h4>Batas Cakupan</h4>
  <p>pembatalan kata memerlukan asosiativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-02A, B30-02C; Pemakai: B30-13A; Orientasi: Untuk melanjutkan ke Bracket bukan associative, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Trace commutator; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 2 × 3 − 3 × 2 = 0; substitusi tr([2E12,3E21]) memberi jejak komutator dua matriks satuan tersebut. Karena itu, jangan abaikan bahwa pembatalan kata memerlukan asosiativitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Bracket bukan associative</h3></summary>
  <p><strong>Catatan:</strong> B30-02E — Bracket bukan associative: Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx. Data [[h,e],f]−[h,[e,f]] pada sl2(Q) memberi koefisien h pada selisih bracket bersarang=2 × 1 − 0 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien h pada selisih bracket bersarang untuk data [[h,e],f]−[h,[e,f]] pada sl2(Q).</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung dua nesting pada sl2; • membandingkan hasil; • menolak aksioma associative bracket</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: e, f, h basis sl2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kembangkan komutator atau jumlah Jacobi pada relasi [[h,e],f]−[h,[e,f]] pada sl2(Q) memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi koefisien h pada selisih braket bersarang terlihat. 2) Hitung koefisien h pada selisih braket bersarang dari data [[h,e],f]−[h,[e,f]] pada sl2(Q) dengan substitusi eksak 2 × 1 − 0 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sl2(Q), relasi [h, e]=2e, [e, f]=h memberi [[h, e], f]=2h tetapi [h, [e, f]]=[h, h]=0. Pada masukan [[h,e],f]−[h,[e,f]] pada sl2(Q), koefisien h pada selisih bracket bersarang dihitung 2 × 1 − 0 = 2. Latihan: membandingkan hasil dengan masukan [[h,e],f]−[h,[e,f]] pada sl2(Q).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh sl2 atas Q dengan h≠0 dan 2 invertibel; tidak menggunakan associative multiplication sebagai braket. pembatalan kata memerlukan asosiativitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-02A, B30-02C; Pemakai: —; Orientasi: Untuk melanjutkan ke Subalgebra dan generated subalgebra, bawa hipotesis pembatalan kata memerlukan asosiativitas dari Bracket bukan associative; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; pembatalan kata memerlukan asosiativitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Subalgebra dan generated subalgebra</h2></summary>
  <p><strong>Catatan:</strong> Span saja belum tentu tertutup bracket. Definisi Bab: S subspace L subalgebra bila[S, S]⊆S; generated subalgebra intersection semua yang memuat set. Batas Bab: Subalgebra bukan otomatis ideal.</p>

  <details>
  <summary><h3>A. Uji closure basis</h3></summary>
  <p><strong>Catatan:</strong> Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Pada kasus [h,e]=e pada S=span(h,e) dalam Borel2, koefisien e yang memastikan bracket tetap di S bernilai 1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e yang memastikan bracket tetap di S untuk data [h,e]=e pada S=span(h,e) dalam Borel2.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai bilinear bracket; • cukup memeriksa pasangan basis S; • menguji hasil dalam span</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subaljabar Lie adalah subruang linear yang tertutup terhadap braket; pembangkitan berarti mengambil irisan seluruh subaljabar yang memuat data awal. Notasi lokal: S=span(s1, …, sr).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa ketertutupan subruang yang direntang pada relasi [h,e]=e pada S=ruang yang direntang oleh h,e dalam Borel2 terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung koefisien e yang memastikan braket tetap di S. 2) Hitung koefisien e yang memastikan braket tetap di S dari data [h,e]=e pada S=ruang yang direntang oleh h,e dalam Borel2 dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Upper triangular matrices subalgebra gl2. Di sl2(Q), ke dan kf masing-masing subalgebra satu dimension. Sum span(e, f) tidak closed karena[e, f]=h di luar. Generated subalgebra dari{e, f} harus menambah h, sehingga seluruh sl2. Pada masukan [h,e]=e pada S=span(h,e) dalam Borel2, koefisien e yang memastikan bracket tetap di S dihitung 1 × 1 = 1. Latihan: cukup memeriksa pasangan basis S dengan masukan [h,e]=e pada S=span(h,e) dalam Borel2.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. penutupan subruang internal tidak menyiratkan syarat ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-03B, B30-03C, B30-03D, B30-03E; Orientasi: Untuk melanjutkan ke Intersection subalgebras, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Uji closure basis; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [h,e]=e pada S=span(h,e) dalam Borel2; 1 × 1 = 1 memeriksa koefisien e yang memastikan bracket tetap di S. Karena itu, jangan abaikan bahwa penutupan subruang internal tidak menyiratkan syarat ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Intersection subalgebras</h3></summary>
  <p><strong>Catatan:</strong> B30-03B — Intersection subalgebras: Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Data span(h,e) ∩ span(h,f) dalam sl2(Q) memberi dimensi irisan dua subaljabar=2 + 2 − 3 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi irisan dua subaljabar untuk data span(h,e) ∩ span(h,f) dalam sl2(Q).</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil elemen di semua subalgebra; • menjaga sum dan bracket; • memperoleh subalgebra</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Si subalgebras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa ketertutupan subruang yang direntang pada relasi ruang yang direntang oleh h,e ∩ ruang yang direntang oleh h,f dalam sl2(Q) terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung dimensi irisan dua subaljabar. 2) Hitung dimensi irisan dua subaljabar dari data ruang yang direntang oleh h,e ∩ ruang yang direntang oleh h,f dalam sl2(Q) dengan substitusi eksak 2 + 2 − 3 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Generated subalgebra terdefinisi karena L kandidat. Di sl2(Q), ke dan kf masing-masing subalgebra satu dimension. Sum span(e, f) tidak closed karena[e, f]=h di luar. Generated subalgebra dari{e, f} harus menambah h, sehingga seluruh sl2. Pada masukan span(h,e) ∩ span(h,f) dalam sl2(Q), dimensi irisan dua subaljabar dihitung 2 + 2 − 3 = 1. Latihan: menjaga sum dan bracket dengan masukan span(h,e) ∩ span(h,f) dalam sl2(Q).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Intersection subalgebras": kesimpulan dibatasi pada fokus mengambil elemen di semua subalgebra;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-03A; Pemakai: B30-03C; Orientasi: Untuk melanjutkan ke Generation dengan bracket words, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Intersection subalgebras; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; penutupan subruang internal tidak menyiratkan syarat ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Generation dengan bracket words</h3></summary>
  <p><strong>Catatan:</strong> Untuk Generation dengan bracket words, periksa hal ini: Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Data subaljabar yang dibangkitkan e,f dengan [e,f]=h memberi dimensi span(e,f,h) sesudah satu bracket baru=1 + 1 + 1 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi span(e,f,h) sesudah satu bracket baru untuk data subaljabar yang dibangkitkan e,f dengan [e,f]=h.</p>

  <h4>Poin bahasan</h4>
  <p>• mulai span generator; • menambah brackets iteratif; • union tahap stabil di finite dimension</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: S0=span A, S_(n+1)=Sn+[Sn, Sn].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa ketertutupan subruang yang direntang pada relasi subaljabar yang dibangkitkan e,f dengan [e,f]=h terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung dimensi ruang yang direntang oleh e,f,h sesudah satu braket baru. 2) Hitung dimensi ruang yang direntang oleh e,f,h sesudah satu braket baru dari data subaljabar yang dibangkitkan e,f dengan [e,f]=h dengan substitusi eksak 1 + 1 + 1 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam sl2, e dan f menghasilkan h lalu seluruh sl2. Pada masukan subaljabar yang dibangkitkan e,f dengan [e,f]=h, dimensi span(e,f,h) sesudah satu bracket baru dihitung 1 + 1 + 1 = 3. Latihan: menambah brackets iteratif dengan masukan subaljabar yang dibangkitkan e,f dengan [e,f]=h.</p>

  <h4>Batas Cakupan</h4>
  <p>L finite-dimensional agar iterasi subspace stabil; k=Q atau C untuk contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-03A, B30-03B; Pemakai: B30-03D; Orientasi: Untuk melanjutkan ke Sum subalgebra dapat gagal, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Generation dengan bracket words; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: penutupan subruang internal tidak menyiratkan syarat ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Sum subalgebra dapat gagal</h3></summary>
  <p><strong>Catatan:</strong> Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Pada kasus [e,f]=h dengan S=Qe dan T=Qf, koefisien h yang berada di luar S+T bernilai 1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien h yang berada di luar S+T untuk data [e,f]=h dengan S=Qe dan T=Qf.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung cross brackets dua subalgebras; • menunjukkan hasil di luar sum; • memberi witness</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: S=ke, T=kf di sl2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa ketertutupan subruang yang direntang pada relasi [e,f]=h dengan S=Qe dan T=Qf terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung koefisien h yang berada di luar S+T. 2) Hitung koefisien h yang berada di luar S+T dari data [e,f]=h dengan S=Qe dan T=Qf dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Qe dan Qf subalgebra sl2 tetapi span(e, f) bukan subalgebra. Pada masukan [e,f]=h dengan S=Qe dan T=Qf, koefisien h yang berada di luar S+T dihitung 1 × 1 = 1. Latihan: menunjukkan hasil di luar sum dengan masukan [e,f]=h dengan S=Qe dan T=Qf.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Sum subalgebra dapat gagal": kesimpulan dibatasi pada fokus menghitung cross brackets dua subalgebras;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-03A, B30-03C; Pemakai: —; Orientasi: Untuk melanjutkan ke Subalgebra bukan ideal, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Sum subalgebra dapat gagal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [e,f]=h dengan S=Qe dan T=Qf; 1 × 1 = 1 memeriksa koefisien h yang berada di luar S+T. Karena itu, jangan abaikan bahwa penutupan subruang internal tidak menyiratkan syarat ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Subalgebra bukan ideal</h3></summary>
  <p><strong>Catatan:</strong> B30-03E — Subalgebra bukan ideal: Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup. Data [e,h]=−2e pada S=Qh memberi koefisien e yang membuktikan S bukan ideal=−2 × 1 = -2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e yang membuktikan S bukan ideal untuk data [e,h]=−2e pada S=Qh.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa bracket dengan elemen L di luar S; • membedakan closure internal; • memakai contoh</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: S=kh di sl2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa ketertutupan subruang yang direntang pada relasi [e,h]=−2e pada S=Qh terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung koefisien e yang membuktikan S bukan ideal. 2) Hitung koefisien e yang membuktikan S bukan ideal dari data [e,h]=−2e pada S=Qh dengan substitusi eksak −2 × 1 = -2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Qh subalgebra sl2 tetapi[e, h]=−2e tidak di Qh. Pada masukan [e,h]=−2e pada S=Qh, koefisien e yang membuktikan S bukan ideal dihitung −2 × 1 = -2. Latihan: membedakan closure internal dengan masukan [e,h]=−2e pada S=Qh.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Subalgebra bukan ideal": kesimpulan dibatasi pada fokus memeriksa bracket dengan elemen L di luar S;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-03A; Pemakai: B30-06E; Orientasi: Untuk melanjutkan ke Ideal dan operasi ideal, bawa hipotesis penutupan subruang internal tidak menyiratkan syarat ideal dari Subalgebra bukan ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; penutupan subruang internal tidak menyiratkan syarat ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 4: Ideal dan operasi ideal</h2></summary>
  <p><strong>Catatan:</strong> Ideal mensyaratkan bracket dengan seluruh algebra. Definisi Bab: I ideal bila[L, I]⊆I; center Z(L)={z:[z, L]=0}. Batas Bab: Semua linear spans dan sums di atas k yang tetap.</p>

  <details>
  <summary><h3>A. Kernel sebagai ideal pendahuluan</h3></summary>
  <p><strong>Catatan:</strong> Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Pada kasus φ(h)=1, φ(e)=0, [h,e]=e pada Borel2, dimensi ker φ=Qe bernilai 2 − 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ker φ=Qe untuk data φ(h)=1, φ(e)=0, [h,e]=e pada Borel2.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa φ([x, i])=[φx, 0]=0; • menutup kernel; • menyebut φ bracket-preserving</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal Lie I adalah subruang dengan [L,I]⊆I; kondisi terhadap semua unsur L membuat kernel dan hasil bagi kompatibel dengan braket. Notasi lokal: φ:L→M Lie hom, I=kerφ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa syarat ideal atau sentralitas pada relasi φ(h)=1, φ(e)=0, [h,e]=e pada Borel2; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan dimensi ker φ=Qe. 2) Hitung dimensi ker φ=Qe dari data φ(h)=1, φ(e)=0, [h,e]=e pada Borel2 dengan substitusi eksak 2 − 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Zero map memiliki kernel L. Pada Borel2 dengan [h, e]=e, derived ideal ke closed bracket dengan h dan e. Center solve[ah+be, h]=−be, [ah+be, e]=ae memberi a=b=0. Centralizer h=kh bukan ideal. Pada masukan φ(h)=1, φ(e)=0, [h,e]=e pada Borel2, dimensi ker φ=Qe dihitung 2 − 1 = 1. Latihan: menutup kernel dengan masukan φ(h)=1, φ(e)=0, [h,e]=e pada Borel2.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. ideal harus diuji terhadap seluruh aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-04B, B30-04C, B30-04D, B30-04E; Orientasi: Untuk melanjutkan ke Sum dan intersection ideal, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Kernel sebagai ideal pendahuluan; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 2 − 1 = 1; substitusi φ(h)=1, φ(e)=0, [h,e]=e pada Borel2 memberi dimensi ker φ=Qe tersebut. Karena itu, jangan abaikan bahwa ideal harus diuji terhadap seluruh aljabar. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Sum dan intersection ideal</h3></summary>
  <p><strong>Catatan:</strong> B30-04B — Sum dan intersection ideal: Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Data I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1 memberi dimensi I+J dengan rumus dim I+dim J−dim(I∩J)=1 + 2 − 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi I+J dengan rumus dim I+dim J−dim(I∩J) untuk data I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan [x, i+j]; • memakai closure masing-masing; • membuktikan intersection ideal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: I, J ideals.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa syarat ideal atau sentralitas pada relasi I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan dimensi I+J dengan rumus dim I+dim J−dim(I∩J). 2) Hitung dimensi I+J dengan rumus dim I+dim J−dim(I∩J) dari data I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1 dengan substitusi eksak 1 + 2 − 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sum dua ideals berbeda dari sum subalgebras umum. Pada masukan I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1, dimensi I+J dengan rumus dim I+dim J−dim(I∩J) dihitung 1 + 2 − 1 = 2. Latihan: memakai closure masing-masing dengan masukan I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Sum dan intersection ideal": kesimpulan dibatasi pada fokus mengembangkan [x, i+j];; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-04A; Pemakai: —; Orientasi: Untuk melanjutkan ke Derived algebra sebagai ideal, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Sum dan intersection ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; ideal harus diuji terhadap seluruh aljabar. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Derived algebra sebagai ideal</h3></summary>
  <p><strong>Catatan:</strong> Untuk Derived algebra sebagai ideal, periksa hal ini: Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Data peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e memberi peringkat peta bracket, yaitu dim[Borel2,Borel2]=peringkat([[0],[1]]) = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan peringkat peta bracket, yaitu dim[Borel2,Borel2] untuk data peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan [L, L] sebagai span brackets; • memakai Jacobi untuk invariance; • membuktikan ideal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: D=[L, L]=span{[x, y]}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa syarat ideal atau sentralitas pada relasi peta braket Λ²(Borel2)→Borel2 mengirim h∧e↦e; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan peringkat peta braket, yaitu dim[Borel2,Borel2]. 2) Hitung peringkat peta braket, yaitu dim[Borel2,Borel2] dari data peta braket Λ²(Borel2)→Borel2 mengirim h∧e↦e dengan substitusi eksak peringkat([[0],[1]]) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk upper triangular2×2, [L, L]=Q E12. Centralizer h=kh bukan ideal. Pada masukan peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e, peringkat peta bracket, yaitu dim[Borel2,Borel2] dihitung peringkat([[0],[1]]) = 1. Latihan: memakai Jacobi untuk invariance dengan masukan peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Derived algebra sebagai ideal": kesimpulan dibatasi pada fokus mendefinisikan [L, L] sebagai span brackets;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-04A; Pemakai: —; Orientasi: Untuk melanjutkan ke Center ideal, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Derived algebra sebagai ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: ideal harus diuji terhadap seluruh aljabar. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Center ideal</h3></summary>
  <p><strong>Catatan:</strong> Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Pada kasus A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3, dim Z(gl2(Q))=4−peringkat sistem komutator bernilai 4 − 3 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dim Z(gl2(Q))=4−peringkat sistem komutator untuk data A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung [x, z]=0; • menutup linear combination; • membedakan center dan centralizer</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Z(L)={z:[x, z]=0 semua x}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa syarat ideal atau sentralitas pada relasi A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan dim Z(gl2(Q))=4−peringkat sistem komutator. 2) Hitung dim Z(gl2(Q))=4−peringkat sistem komutator dari data A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3 dengan substitusi eksak 4 − 3 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z(gl2)=Q I melalui matrix units. Centralizer h=kh bukan ideal. Pada masukan A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3, dim Z(gl2(Q))=4−peringkat sistem komutator dihitung 4 − 3 = 1. Latihan: menutup linear combination dengan masukan A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Center ideal": kesimpulan dibatasi pada fokus menghitung [x, z]=0;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-04A; Pemakai: B30-07C; Orientasi: Untuk melanjutkan ke Centralizer subalgebra, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Center ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 4 − 3 = 1; substitusi A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3 memberi dim Z(gl2(Q))=4−peringkat sistem komutator tersebut. Karena itu, jangan abaikan bahwa ideal harus diuji terhadap seluruh aljabar. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Centralizer subalgebra</h3></summary>
  <p><strong>Catatan:</strong> B30-04E — Centralizer subalgebra: Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol. Data ad_h pada basis e,f,h berperingkat 2 dan berinti Qh memberi dim ker(ad_h)=3−peringkat(ad_h)=3 − 2 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dim ker(ad_h)=3−peringkat(ad_h) untuk data ad_h pada basis e,f,h berperingkat 2 dan berinti Qh.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan C_L(S) yang commute dengan S; • Jacobi membuktikan closure; • tidak menyebutnya selalu ideal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: C_L(S)={x:[x, s]=0 semua s∈S}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa syarat ideal atau sentralitas pada relasi ad_h pada basis e,f,h berperingkat 2 dan berinti Qh; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan dim ker(ad_h)=3−peringkat(ad_h). 2) Hitung dim ker(ad_h)=3−peringkat(ad_h) dari data ad_h pada basis e,f,h berperingkat 2 dan berinti Qh dengan substitusi eksak 3 − 2 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Centralizer h di sl2 ialah Qh, bukan ideal. Pada masukan ad_h pada basis e,f,h berperingkat 2 dan berinti Qh, dim ker(ad_h)=3−peringkat(ad_h) dihitung 3 − 2 = 1. Latihan: Jacobi membuktikan closure dengan masukan ad_h pada basis e,f,h berperingkat 2 dan berinti Qh.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Centralizer subalgebra": kesimpulan dibatasi pada fokus mendefinisikan C_L(S) yang commute dengan S;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-04A; Pemakai: —; Orientasi: Untuk melanjutkan ke Homomorfisme dan isomorfisme, bawa hipotesis ideal harus diuji terhadap seluruh aljabar dari Centralizer subalgebra; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; ideal harus diuji terhadap seluruh aljabar. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 5: Homomorfisme dan isomorfisme</h2></summary>
  <p><strong>Catatan:</strong> Linear map harus menjaga bracket, tidak sekadar dimensi. Definisi Bab: φ:L→M linear, φ[x, y]=[φx, φy]; kernel, image dalam arti linear. Batas Bab: Identitas dan composition mengikuti map yang ditulis.</p>

  <details>
  <summary><h3>A. Uji hom pada basis</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Pada kasus φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian, koefisien kedua sisi φ([h,e])=[φh,φe] bernilai 0 − 0 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien kedua sisi φ([h,e])=[φh,φe] untuk data φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan φ[ei, ej] dan [φei, φej]; • memakai bilinearity untuk semua x, y; • mencari mismatch</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Homomorfisme Lie adalah peta linear yang membawa setiap braket ke braket citra; bijektivitas membuat inversnya juga mempertahankan operasi. Notasi lokal: φ linear, L dan M Lie.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan peta pada pembangkit dalam φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh koefisien kedua sisi φ([h,e])=[φh,φe]. 2) Hitung koefisien kedua sisi φ([h,e])=[φh,φe] dari data φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian dengan substitusi eksak 0 − 0 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari algebra dua dimensi [h, e]=e, peta φ(h)=1, φ(e)=0 ke Q berbraket nol memenuhi φ[h, e]=0=[1, 0]. Pada masukan φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian, koefisien kedua sisi φ([h,e])=[φh,φe] dihitung 0 − 0 = 0. Latihan: memakai bilinearity untuk semua x, y dengan masukan φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain [h, e]=e atas Q dan kodomain abelian; linearitas φ diasumsikan atau diperiksa tersendiri. pemeriksaan basis hanya cukup setelah linearitas dipastikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-05B, B30-05C, B30-05D, B30-05E; Orientasi: Untuk melanjutkan ke Image subalgebra, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Uji hom pada basis; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 0 − 0 = 0; substitusi φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian memberi koefisien kedua sisi φ([h,e])=[φh,φe] tersebut. Karena itu, jangan abaikan bahwa pemeriksaan basis hanya cukup setelah linearitas dipastikan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Image subalgebra</h3></summary>
  <p><strong>Catatan:</strong> B30-05B — Image subalgebra: Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Data φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian memberi komponen pertama bracket citra φ([x,y])=0 × 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan komponen pertama bracket citra φ([x,y]) untuk data φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil dua images; • bracket ialah image bracket; • menutup span</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Imφ={φx:x∈L}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan peta pada pembangkit dalam φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh komponen pertama braket citra φ([x,y]). 2) Hitung komponen pertama braket citra φ([x,y]) dari data φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian dengan substitusi eksak 0 × 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Homomorfisme dari H ke Q² abelian yang mengirim x↦(1, 0), y↦(0, 1), z↦0 mempunyai citra seluruh Q² dan kernel Qz. Pada masukan φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian, komponen pertama bracket citra φ([x,y]) dihitung 0 × 1 = 0. Latihan: bracket ialah image bracket dengan masukan φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian.</p>

  <h4>Batas Cakupan</h4>
  <p>H berdimensi tiga dengan [x, y]=z; kodomain pada contoh mempunyai braket nol.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-05A; Pemakai: B30-05C; Orientasi: Untuk melanjutkan ke Injektif dan surjektif, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Image subalgebra; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; pemeriksaan basis hanya cukup setelah linearitas dipastikan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Injektif dan surjektif</h3></summary>
  <p><strong>Catatan:</strong> Untuk Injektif dan surjektif, periksa hal ini: Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Data φ(a,b)=a+b dari Q² abelian ke Q memberi dimensi ker φ=Q(1,−1)=2 − 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ker φ=Q(1,−1) untuk data φ(a,b)=a+b dari Q² abelian ke Q.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai kernel nol untuk injeksi linear; • image=M untuk onto; • membedakan isomorphism dan nonzero map</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: kerφ dan Imφ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan peta pada pembangkit dalam φ(a,b)=a+b dari Q² abelian ke Q, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh dimensi ker φ=Q(1,−1). 2) Hitung dimensi ker φ=Q(1,−1) dari data φ(a,b)=a+b dari Q² abelian ke Q dengan substitusi eksak 2 − 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada φ:Q²→Q abelian, φ(a, b)=a+b, kernel Q(1, −1) berdimensi satu dan citra Q sehingga φ surjektif tetapi tidak injektif. Pada masukan φ(a,b)=a+b dari Q² abelian ke Q, dimensi ker φ=Q(1,−1) dihitung 2 − 1 = 1. Latihan: image=M untuk onto dengan masukan φ(a,b)=a+b dari Q² abelian ke Q.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua algebra pada contoh abelian atas Q; dimensi hingga hanya diperlukan untuk penggunaan perhitungan rank-nullity.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-05A, B30-05B; Pemakai: B30-05D; Orientasi: Untuk melanjutkan ke Invers menjaga bracket, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Injektif dan surjektif; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: pemeriksaan basis hanya cukup setelah linearitas dipastikan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Invers menjaga bracket</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Pada kasus φ(h)=h, φ(e)=2e dengan [h,e]=e, koefisien e pada [φh,φe]=φ([h,e]) bernilai 1 × 2 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e pada [φh,φe]=φ([h,e]) untuk data φ(h)=h, φ(e)=2e dengan [h,e]=e.</p>

  <h4>Poin bahasan</h4>
  <p>• menerapkan φ bijective pada desired identity; • memakai injectivity; • memperoleh inverse hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: φ bijective Lie hom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan peta pada pembangkit dalam φ(h)=h, φ(e)=2e dengan [h,e]=e, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh koefisien e pada [φh,φe]=φ([h,e]). 2) Hitung koefisien e pada [φh,φe]=φ([h,e]) dari data φ(h)=h, φ(e)=2e dengan [h,e]=e dengan substitusi eksak 1 × 2 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta φ(h)=h, φ(e)=2e pada algebra [h, e]=e bijektif dan menjaga [h, 2e]=2e; inversnya mengirim e↦e/2. Pada masukan φ(h)=h, φ(e)=2e dengan [h,e]=e, koefisien e pada [φh,φe]=φ([h,e]) dihitung 1 × 2 = 2. Latihan: memakai injectivity dengan masukan φ(h)=h, φ(e)=2e dengan [h,e]=e. Latihan terhitung: untuk ψ(h)=h, ψ(e)=5e, hitung [ψh,ψe] dan ψ([h,e]) (kunci: keduanya 5e).</p>

  <h4>Batas Cakupan</h4>
  <p>Field Q pada penskalaan e/2; λ harus tidak nol untuk invers linear pada keluarga latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-05A, B30-05C; Pemakai: B30-05E; Orientasi: Untuk melanjutkan ke Mengubah basis structure constants, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Invers menjaga bracket; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada φ(h)=h, φ(e)=2e dengan [h,e]=e; 1 × 2 = 2 memeriksa koefisien e pada [φh,φe]=φ([h,e]). Karena itu, jangan abaikan bahwa pemeriksaan basis hanya cukup setelah linearitas dipastikan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Mengubah basis structure constants</h3></summary>
  <p><strong>Catatan:</strong> B30-05E — Mengubah basis structure constants: Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan. Data h′=h, e′=3e dengan [h,e]=e memberi koefisien e′ pada [h′,e′]=3 ÷ 3 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e′ pada [h′,e′] untuk data h′=h, e′=3e dengan [h,e]=e.</p>

  <h4>Poin bahasan</h4>
  <p>• mengangkut bracket lewat P invertible; • menghitung constants baru; • menjaga Jacobi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: P basis-change invertible.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan peta pada pembangkit dalam h′=h, e′=3e dengan [h,e]=e, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh koefisien e′ pada [h′,e′]. 2) Hitung koefisien e′ pada [h′,e′] dari data h′=h, e′=3e dengan [h,e]=e dengan substitusi eksak 3 ÷ 3 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada basis baru h′=h, e′=3e untuk [h, e]=e, diperoleh [h′, e′]=3e=e′ sehingga konstanta struktur tetap 1. Pada masukan h′=h, e′=3e dengan [h,e]=e, koefisien e′ pada [h′,e′] dihitung 3 ÷ 3 = 1. Latihan: menghitung constants baru dengan masukan h′=h, e′=3e dengan [h,e]=e. Latihan terhitung: bila e′=5e dan h′=h, tentukan konstanta struktur [h′,e′] terhadap e′ (kunci: tetap 1, sebab [h,5e]=5e=e′). Latihan lanjutan: dengan h′=2h, e′=e, hitung [h′,e′] terhadap basis baru (kunci: [2h,e]=2e=2e′).</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks perubahan basis harus invertibel; contoh di Q dengan basis h, e dan h′, e′ yang dibedakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-05A, B30-05D; Pemakai: B30-13F; Orientasi: Untuk melanjutkan ke Quotient dan teorema isomorfisme, bawa hipotesis pemeriksaan basis hanya cukup setelah linearitas dipastikan dari Mengubah basis structure constants; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; pemeriksaan basis hanya cukup setelah linearitas dipastikan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Quotient dan teorema isomorfisme</h2></summary>
  <p><strong>Catatan:</strong> Ideal tepat syarat independensi wakil bracket quotient. Definisi Bab: I ideal, L/I vector quotient, [x+I, y+I]=[x, y]+I. Batas Bab: Subalgebra tanpa ideal tidak memberi quotient Lie umum.</p>

  <details>
  <summary><h3>A. Bebas wakil quotient</h3></summary>
  <p><strong>Catatan:</strong> Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Pada kasus Borel2/ Qe dengan [h+Qe,h+Qe], koefisien braket kelas wakil h bernilai 0 × 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien braket kelas wakil h untuk data Borel2/ Qe dengan [h+Qe,h+Qe].</p>

  <h4>Poin bahasan</h4>
  <p>• mengganti x dengan x+i, y dengan y+j; • residual brackets berada I; • operasi well-defined</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ideal I, braket kelas koset ditetapkan oleh [x+I,y+I]=[x,y]+I; ideal menjamin hasil ini bebas dari wakil yang dipilih. Notasi lokal: I ideal, [x+I, y+I].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih wakil koset pada Borel2/ Qe dengan [h+Qe,h+Qe] dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan koefisien braket kelas wakil h. 2) Hitung koefisien braket kelas wakil h dari data Borel2/ Qe dengan [h+Qe,h+Qe] dengan substitusi eksak 0 × 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [x+i, y+j]−[x, y]=[i, y]+[x, j]+[i, j]. Quotient Borel2/ke mempunyai basis h+ke dan bracket nol. Map h+ke↦1 isomorphism dengan abelian Q. Sebaliknya quotient vector space oleh kh tidak memberi bracket bebas wakil karena[e, h]=−e di luar kh. Pada masukan Borel2/ Qe dengan [h+Qe,h+Qe], koefisien braket kelas wakil h dihitung 0 × 1 = 0. Latihan: residual brackets berada I dengan masukan Borel2/ Qe dengan [h+Qe,h+Qe].</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. wakil koset boleh diganti hanya karena subruang adalah ideal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-06B, B30-06C, B30-06D, B30-06E; Orientasi: Untuk melanjutkan ke Aksioma turun, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari Bebas wakil quotient; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada Borel2/ Qe dengan [h+Qe,h+Qe]; 0 × 1 = 0 memeriksa koefisien braket kelas wakil h. Karena itu, jangan abaikan bahwa wakil koset boleh diganti hanya karena subruang adalah ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Aksioma turun</h3></summary>
  <p><strong>Catatan:</strong> B30-06B — Aksioma turun: Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Data H/Qz dengan basis kelas x+Qz,y+Qz memberi dimensi hasil bagi Heisenberg=3 − 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi hasil bagi Heisenberg untuk data H/Qz dengan basis kelas x+Qz,y+Qz.</p>

  <h4>Poin bahasan</h4>
  <p>• menggunakan projection linear; • menurunkan alternating dan Jacobi; • menghindari pemilihan wakil khusus</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: q:L→L/I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih wakil koset pada H/Qz dengan basis kelas x+Qz,y+Qz dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan dimensi hasil bagi Heisenberg. 2) Hitung dimensi hasil bagi Heisenberg dari data H/Qz dengan basis kelas x+Qz,y+Qz dengan substitusi eksak 3 − 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Quotient Heisenberg oleh center menjadi abelian2 dimensi. Pada masukan H/Qz dengan basis kelas x+Qz,y+Qz, dimensi hasil bagi Heisenberg dihitung 3 − 1 = 2. Latihan: menurunkan alternating dan Jacobi dengan masukan H/Qz dengan basis kelas x+Qz,y+Qz.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Aksioma turun": kesimpulan dibatasi pada fokus menggunakan projection linear;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-06A; Pemakai: B30-06C, B30-06D; Orientasi: Untuk melanjutkan ke First isomorphism Lie, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari Aksioma turun; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; wakil koset boleh diganti hanya karena subruang adalah ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. First isomorphism Lie</h3></summary>
  <p><strong>Catatan:</strong> Untuk First isomorphism Lie, periksa hal ini: Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Data φ(h)=1, φ(e)=0 pada Borel2 memberi selisih dimensi Im φ dan Borel2/kerφ=1 − 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan selisih dimensi Im φ dan Borel2/kerφ untuk data φ(h)=1, φ(e)=0 pada Borel2.</p>

  <h4>Poin bahasan</h4>
  <p>• membentuk x+kerφ↦φx; • membuktikan bijeksi linear; • menjaga bracket</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: φ̄:L/kerφ→Imφ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih wakil koset pada φ(h)=1, φ(e)=0 pada Borel2 dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan selisih dimensi Im φ dan Borel2/kerφ. 2) Hitung selisih dimensi Im φ dan Borel2/kerφ dari data φ(h)=1, φ(e)=0 pada Borel2 dengan substitusi eksak 1 − 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gl2/sl2≅k abelian via trace pada char0. Quotient Borel2/ke mempunyai basis h+ke dan bracket nol. Map h+ke↦1 isomorphism dengan abelian Q. Sebaliknya quotient vector space oleh kh tidak memberi bracket bebas wakil karena[e, h]=−e di luar kh. Pada masukan φ(h)=1, φ(e)=0 pada Borel2, selisih dimensi Im φ dan Borel2/kerφ dihitung 1 − 1 = 0. Latihan: membuktikan bijeksi linear dengan masukan φ(h)=1, φ(e)=0 pada Borel2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "First isomorphism Lie": kesimpulan dibatasi pada fokus membentuk x+kerφ↦φx;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-06A, B30-06B; Pemakai: B30-06D; Orientasi: Untuk melanjutkan ke Correspondence ideal, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari First isomorphism Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: wakil koset boleh diganti hanya karena subruang adalah ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Correspondence ideal</h3></summary>
  <p><strong>Catatan:</strong> Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Pada kasus ideal Borel2 yang memuat Qe: Qe dan Borel2, banyak ideal yang berkorespondensi pada Borel2/Qe bernilai 1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan banyak ideal yang berkorespondensi pada Borel2/Qe untuk data ideal Borel2 yang memuat Qe: Qe dan Borel2.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai preimage ideal quotient; • memeriksa image ideal yang memuat I; • membuktikan inverse maps</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: J ideal L containing I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih wakil koset pada ideal Borel2 yang memuat Qe: Qe dan Borel2 dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan banyak ideal yang berkorespondensi pada Borel2/Qe. 2) Hitung banyak ideal yang berkorespondensi pada Borel2/Qe dari data ideal Borel2 yang memuat Qe: Qe dan Borel2 dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ideals di L/I bersesuaian ideals L di atas I. Pada masukan ideal Borel2 yang memuat Qe: Qe dan Borel2, banyak ideal yang berkorespondensi pada Borel2/Qe dihitung 1 + 1 = 2. Latihan: memeriksa image ideal yang memuat I dengan masukan ideal Borel2 yang memuat Qe: Qe dan Borel2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Correspondence ideal": kesimpulan dibatasi pada fokus memakai preimage ideal quotient;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-06A, B30-06B, B30-06C; Pemakai: —; Orientasi: Untuk melanjutkan ke Mengapa Qh gagal quotient, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari Correspondence ideal; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data ideal Borel2 yang memuat Qe: Qe dan Borel2 memberi banyak ideal yang berkorespondensi pada Borel2/Qe tersebut. Karena itu, jangan abaikan bahwa wakil koset boleh diganti hanya karena subruang adalah ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Mengapa Qh gagal quotient</h3></summary>
  <p><strong>Catatan:</strong> B30-06E — Mengapa Qh gagal quotient: Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil. Data [e,h]=−2e modulo S=Qh memberi koefisien kelas e+Qh pada bracket wakil=−2 × 1 = -2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien kelas e+Qh pada bracket wakil untuk data [e,h]=−2e modulo S=Qh.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung perbedaan[e, h] saat h jadi wakil0; • hasil nonzero mod Qh; • menyimpulkan tidak well-defined</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: S=kh⊂sl2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih wakil koset pada [e,h]=−2e modulo S=Qh dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan koefisien kelas e+Qh pada braket wakil. 2) Hitung koefisien kelas e+Qh pada braket wakil dari data [e,h]=−2e modulo S=Qh dengan substitusi eksak −2 × 1 = -2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sl2/Qh bukan quotient Lie dengan rumus biasa. Pada masukan [e,h]=−2e modulo S=Qh, koefisien kelas e+Qh pada bracket wakil dihitung −2 × 1 = -2. Latihan: hasil nonzero mod Qh dengan masukan [e,h]=−2e modulo S=Qh.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Mengapa Qh gagal quotient": kesimpulan dibatasi pada fokus menghitung perbedaan[e, h] saat h jadi wakil0;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-03E, B30-06A; Pemakai: —; Orientasi: Untuk melanjutkan ke Adjoint dan pusat, bawa hipotesis wakil koset boleh diganti hanya karena subruang adalah ideal dari Mengapa Qh gagal quotient; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; wakil koset boleh diganti hanya karena subruang adalah ideal. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 7: Adjoint dan pusat</h2></summary>
  <p><strong>Catatan:</strong> Jacobi menjadi representasi internal pertama. Definisi Bab: ad_x:L→L, y↦[x, y]; End(L) memakai commutator. Batas Bab: Faithful iff Z(L)=0, bukan otomatis.</p>

  <details>
  <summary><h3>A. Linearity adjoint</h3></summary>
  <p><strong>Catatan:</strong> Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Pada kasus ad_h(e)=[h,e]=2e pada sl2, koefisien e pada citra ad_h(e) bernilai 2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e pada citra ad_h(e) untuk data ad_h(e)=[h,e]=2e pada sl2.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa ad_(ax+by)=a ad_x+b ad_y; • menuliskan matrix dari bracket; • menentukan domain</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta adjoin mengirim x ke operator ad_x(y)=[x,y]; identitas Jacobi memastikan peta tersebut menghormati braket operator. Notasi lokal: ad_x(y)=[x, y].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan ad_x(y)=[x,y] pada relasi ad_h(e)=[h,e]=2e pada sl2; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai koefisien e pada citra ad_h(e). 2) Hitung koefisien e pada citra ad_h(e) dari data ad_h(e)=[h,e]=2e pada sl2 dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ad_h pada(e, f, h) ialah diag(2, −2, 0). Pada masukan ad_h(e)=[h,e]=2e pada sl2, koefisien e pada citra ad_h(e) dihitung 2 × 1 = 2. Latihan: menuliskan matrix dari bracket dengan masukan ad_h(e)=[h,e]=2e pada sl2.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. kernel adjoin sama dengan pusat, bukan selalu nol.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-07B, B30-07C, B30-07D, B30-07E; Orientasi: Untuk melanjutkan ke Homomorfisme adjoint, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Linearity adjoint; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada ad_h(e)=[h,e]=2e pada sl2; 2 × 1 = 2 memeriksa koefisien e pada citra ad_h(e). Karena itu, jangan abaikan bahwa kernel adjoin sama dengan pusat, bukan selalu nol. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Homomorfisme adjoint</h3></summary>
  <p><strong>Catatan:</strong> B30-07B — Homomorfisme adjoint: Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Data [ad_e,ad_f](e) pada sl2 memberi koefisien e pada [ad_e,ad_f](e)=ad_h(e)=2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e pada [ad_e,ad_f](e)=ad_h(e) untuk data [ad_e,ad_f](e) pada sl2.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai Jacobi dalam bentuk derivation; • memperoleh [ad_x, ad_y]=ad_[x, y]; • menguji basis</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ad:L→End(L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan ad_x(y)=[x,y] pada relasi [ad_e,ad_f](e) pada sl2; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai koefisien e pada [ad_e,ad_f](e)=ad_h(e). 2) Hitung koefisien e pada [ad_e,ad_f](e)=ad_h(e) dari data [ad_e,ad_f](e) pada sl2 dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ad:[L, L] tidak berarti iterasi scalar. Pada Heisenberg H, ad_x(y)=z, ad_y(x)=−z, ad_z=0. Kernel adjoint kz dimension 1, sehingga image dimension 2. Compute commutator[ad_x, ad_y]=0=ad_z, sejalan hom identity. Pada masukan [ad_e,ad_f](e) pada sl2, koefisien e pada [ad_e,ad_f](e)=ad_h(e) dihitung 2 × 1 = 2. Latihan: memperoleh [ad_x, ad_y]=ad_[x, y] dengan masukan [ad_e,ad_f](e) pada sl2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Homomorfisme adjoint": kesimpulan dibatasi pada fokus memakai Jacobi dalam bentuk derivation;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-07A; Pemakai: B30-07C; Orientasi: Untuk melanjutkan ke Kernel adjoint, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Homomorfisme adjoint; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; kernel adjoin sama dengan pusat, bukan selalu nol. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Kernel adjoint</h3></summary>
  <p><strong>Catatan:</strong> Untuk Kernel adjoint, periksa hal ini: Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Data H dengan pusat Qz dan ker(ad)=Qz memberi dimensi ad(H)=dim H−dim Z(H)=3 − 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ad(H)=dim H−dim Z(H) untuk data H dengan pusat Qz dan ker(ad)=Qz.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis ad_x=0 iff[x, L]=0; • memperoleh ker ad=Z(L); • memakai isomorphism theorem</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ker ad dan Z(L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan ad_x(y)=[x,y] pada relasi H dengan pusat Qz dan ker(ad)=Qz; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai dimensi ad(H)=dim H−dim Z(H). 2) Hitung dimensi ad(H)=dim H−dim Z(H) dari data H dengan pusat Qz dan ker(ad)=Qz dengan substitusi eksak 3 − 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L/Z(L)≅ad(L). Pada masukan H dengan pusat Qz dan ker(ad)=Qz, dimensi ad(H)=dim H−dim Z(H) dihitung 3 − 1 = 2. Latihan: memperoleh ker ad=Z(L) dengan masukan H dengan pusat Qz dan ker(ad)=Qz.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Kernel adjoint": kesimpulan dibatasi pada fokus menulis ad_x=0 iff[x, L]=0;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-04D, B30-07A, B30-07B; Pemakai: B30-07D, B30-07E; Orientasi: Untuk melanjutkan ke Center gln, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Kernel adjoint; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: kernel adjoin sama dengan pusat, bukan selalu nol. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Center gln</h3></summary>
  <p><strong>Catatan:</strong> Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Pada kasus X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3, dim solusi sentral=4−peringkat sistem komutator bernilai 4 − 3 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dim solusi sentral=4−peringkat sistem komutator untuk data X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai commute dengan diagonal matrix units; • memaksa off-diagonal nol; • memakai Eij untuk diagonal sama</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: X=(xij) commute semua Eij.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan ad_x(y)=[x,y] pada relasi X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai dim solusi sentral=4−peringkat sistem komutator. 2) Hitung dim solusi sentral=4−peringkat sistem komutator dari data X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3 dengan substitusi eksak 4 − 3 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Atas Q, Z(gl2)=Q I. Pada masukan X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3, dim solusi sentral=4−peringkat sistem komutator dihitung 4 − 3 = 1. Latihan: memaksa off-diagonal nol dengan masukan X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Center gln": kesimpulan dibatasi pada fokus memakai commute dengan diagonal matrix units;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-07A, B30-07C; Pemakai: —; Orientasi: Untuk melanjutkan ke Kasus adjoint nol, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Center gln; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 4 − 3 = 1; substitusi X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3 memberi dim solusi sentral=4−peringkat sistem komutator tersebut. Karena itu, jangan abaikan bahwa kernel adjoin sama dengan pusat, bukan selalu nol. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Kasus adjoint nol</h3></summary>
  <p><strong>Catatan:</strong> B30-07E — Kasus adjoint nol: Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y. Data ad pada aljabar Lie abelian Q³ memberi peringkat ad ketika semua bracket nol=0 × 3 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan peringkat ad ketika semua bracket nol untuk data ad pada aljabar Lie abelian Q³.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil algebra abelian nonzero; • ad setiap elemen nol; • menjelaskan tidak faithful</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: L abelian nonzero.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan ad_x(y)=[x,y] pada relasi ad pada aljabar Lie abelian Q³; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai peringkat ad ketika semua braket nol. 2) Hitung peringkat ad ketika semua braket nol dari data ad pada aljabar Lie abelian Q³ dengan substitusi eksak 0 × 3 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Abelian1 dimensi dapat punya representasi faithful berbeda dari ad. Pada masukan ad pada aljabar Lie abelian Q³, peringkat ad ketika semua bracket nol dihitung 0 × 3 = 0. Latihan: ad setiap elemen nol dengan masukan ad pada aljabar Lie abelian Q³.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Kasus adjoint nol": kesimpulan dibatasi pada fokus mengambil algebra abelian nonzero;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-07A, B30-07C; Pemakai: B30-14B; Orientasi: Untuk melanjutkan ke Derivasi Lie sebagai algebra, bawa hipotesis kernel adjoin sama dengan pusat, bukan selalu nol dari Kasus adjoint nol; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; kernel adjoin sama dengan pusat, bukan selalu nol. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 8: Derivasi Lie sebagai algebra</h2></summary>
  <p><strong>Catatan:</strong> Leibniz bracket adalah identitas aljabar, tanpa limit kalkulus. Definisi Bab: D∈End(L), D[x, y]=[Dx, y]+[x, Dy]; Der(L) ruang derivasi, ad(L) inner derivations. Batas Bab: Tidak mengklaim setiap derivasi inner.</p>

  <details>
  <summary><h3>A. Uji derivasi basis</h3></summary>
  <p><strong>Catatan:</strong> Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Pada kasus D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z, koefisien z pada D[x,y]=[Dx,y]+[x,Dy] bernilai 1 + 2 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien z pada D[x,y]=[Dx,y]+[x,Dy] untuk data D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z.</p>

  <h4>Poin bahasan</h4>
  <p>• memasukkan bracket basis; • memperoleh equations linear entries D; • memakai bilinearity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Derivasi Lie adalah operator linear D yang memenuhi D[x,y]=[Dx,y]+[x,Dy]; komutator derivasi kembali memenuhi aturan Leibniz. Notasi lokal: D matrix unknown, D[ei, ej].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z; bila ada dua operator, susun komutatornya sebelum menetapkan koefisien z pada D[x,y]=[Dx,y]+[x,Dy]. 2) Hitung koefisien z pada D[x,y]=[Dx,y]+[x,Dy] dari data D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z dengan substitusi eksak 1 + 2 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada algebra abelian semua End(L) derivations. Di H, diagonal D(x)=x, D(y)=2y, D(z)=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Karena image setiap inner derivation contained kz, D bukan inner. Uji pasangan lain yang bracket-nya0. Pada masukan D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z, koefisien z pada D[x,y]=[Dx,y]+[x,Dy] dihitung 1 + 2 = 3. Latihan: memperoleh equations linear entries D dengan masukan D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. aturan derivasi berlaku pada braket, bukan turunan kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-08B, B30-08C, B30-08D, B30-08E; Orientasi: Untuk melanjutkan ke Komutator dua derivasi, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Uji derivasi basis; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 2 = 3; data D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z memberi koefisien z pada D[x,y]=[Dx,y]+[x,Dy] tersebut. Karena itu, jangan abaikan bahwa aturan derivasi berlaku pada braket, bukan turunan kalkulus. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Komutator dua derivasi</h3></summary>
  <p><strong>Catatan:</strong> B30-08B — Komutator dua derivasi: Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Data [E12,E21]=E11−E22 pada End(Q²) memberi entri (1,1) komutator dua derivasi aljabar abelian=1 × 1 − 0 × 0 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan entri (1,1) komutator dua derivasi aljabar abelian untuk data [E12,E21]=E11−E22 pada End(Q²).</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan DE[x, y] dan ED[x, y]; • membatalkan mixed terms; • memperoleh [D, E] derivation</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: D, E∈Der(L).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi [E12,E21]=E11−E22 pada End(Q²); bila ada dua operator, susun komutatornya sebelum menetapkan entri (1,1) komutator dua derivasi aljabar abelian. 2) Hitung entri (1,1) komutator dua derivasi aljabar abelian dari data [E12,E21]=E11−E22 pada End(Q²) dengan substitusi eksak 1 × 1 − 0 × 0 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Der(L) Lie subalgebra End(L). Pada masukan [E12,E21]=E11−E22 pada End(Q²), entri (1,1) komutator dua derivasi aljabar abelian dihitung 1 × 1 − 0 × 0 = 1. Latihan: membatalkan mixed terms dengan masukan [E12,E21]=E11−E22 pada End(Q²).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Komutator dua derivasi": kesimpulan dibatasi pada fokus mengembangkan DE[x, y] dan ED[x, y];; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-08A; Pemakai: B30-08D; Orientasi: Untuk melanjutkan ke Inner sebagai derivasi, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Komutator dua derivasi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; aturan derivasi berlaku pada braket, bukan turunan kalkulus. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Inner sebagai derivasi</h3></summary>
  <p><strong>Catatan:</strong> Untuk Inner sebagai derivasi, periksa hal ini: Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Data ad_x(y)=[x,y]=z pada H memberi koefisien z citra derivasi dalam ad_x(y)=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien z citra derivasi dalam ad_x(y) untuk data ad_x(y)=[x,y]=z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• menerapkan Jacobi untuk ad_x; • menunjukkan linear image; • membedakan x dan operator</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ad_x bracket operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi ad_x(y)=[x,y]=z pada H; bila ada dua operator, susun komutatornya sebelum menetapkan koefisien z citra derivasi dalam ad_x(y). 2) Hitung koefisien z citra derivasi dalam ad_x(y) dari data ad_x(y)=[x,y]=z pada H dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ad_e(f)=h. Pada masukan ad_x(y)=[x,y]=z pada H, koefisien z citra derivasi dalam ad_x(y) dihitung 1 × 1 = 1. Latihan: menunjukkan linear image dengan masukan ad_x(y)=[x,y]=z pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Inner sebagai derivasi": kesimpulan dibatasi pada fokus menerapkan Jacobi untuk ad_x;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-08A; Pemakai: B30-08D, B30-08E; Orientasi: Untuk melanjutkan ke Inner ideal di Der, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Inner sebagai derivasi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: aturan derivasi berlaku pada braket, bukan turunan kalkulus. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Inner ideal di Der</h3></summary>
  <p><strong>Catatan:</strong> Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Pada kasus D=diag(1,1,2), [x,y]=z pada H, koefisien z pada [D,ad_x](y) bernilai 2 − 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien z pada [D,ad_x](y) untuk data D=diag(1,1,2), [x,y]=z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung commutator[D, ad_x](y); • memakai Leibniz; • memperoleh ad_(Dx)(y)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: D∈Der(L), [D, ad_x].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi D=diag(1,1,2), [x,y]=z pada H; bila ada dua operator, susun komutatornya sebelum menetapkan koefisien z pada [D,ad_x](y). 2) Hitung koefisien z pada [D,ad_x](y) dari data D=diag(1,1,2), [x,y]=z pada H dengan substitusi eksak 2 − 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada H, derivasi diagonal D(x)=x, D(y)=y, D(z)=2z memenuhi [D, ad_x](y)=Dz−[x, Dy]=z=ad_Dx(y). Pada masukan D=diag(1,1,2), [x,y]=z pada H, koefisien z pada [D,ad_x](y) dihitung 2 − 1 = 1. Latihan: memakai Leibniz dengan masukan D=diag(1,1,2), [x,y]=z pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>Braket pada Der(L) adalah komutator operator; D harus derivation sebelum aturan Leibniz digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-08A, B30-08B, B30-08C; Pemakai: B30-08E; Orientasi: Untuk melanjutkan ke Outer derivation konkret, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Inner ideal di Der; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 2 − 1 = 1; substitusi D=diag(1,1,2), [x,y]=z pada H memberi koefisien z pada [D,ad_x](y) tersebut. Karena itu, jangan abaikan bahwa aturan derivasi berlaku pada braket, bukan turunan kalkulus. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Outer derivation konkret</h3></summary>
  <p><strong>Catatan:</strong> B30-08E — Outer derivation konkret: Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus. Data D=id pada aljabar Lie abelian Q memberi koefisien x pada D(x)=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien x pada D(x) untuk data D=id pada aljabar Lie abelian Q.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai abelian line; • semua ad nol; • memilih identity derivation nonzero</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: L=k abelian, D=id.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi D=id pada aljabar Lie abelian Q; bila ada dua operator, susun komutatornya sebelum menetapkan koefisien x pada D(x). 2) Hitung koefisien x pada D(x) dari data D=id pada aljabar Lie abelian Q dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Lie abelian Q satu dimensi, D=id memenuhi Leibniz karena semua braket nol tetapi setiap ad_x=0 sehingga D outer. Pada masukan D=id pada aljabar Lie abelian Q, koefisien x pada D(x) dihitung 1 × 1 = 1. Latihan: semua ad nol dengan masukan D=id pada aljabar Lie abelian Q.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh algebra abelian nonzero; nol operator sendiri bukan outer karena termasuk ad(L).</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-08A, B30-08C, B30-08D; Pemakai: B30-19D; Orientasi: Untuk melanjutkan ke Seri turunan, bawa hipotesis aturan derivasi berlaku pada braket, bukan turunan kalkulus dari Outer derivation konkret; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; aturan derivasi berlaku pada braket, bukan turunan kalkulus. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 9: Seri turunan</h2></summary>
  <p><strong>Catatan:</strong> Solvable diukur derived series, bukan lower central series. Definisi Bab: L^(0)=L, L^(r+1)=[L^(r), L^(r)]; bracket subspaces berarti span. Batas Bab: Derived length dicatat dari index tahap nol pertama.</p>

  <details>
  <summary><h3>A. Derived series menurun</h3></summary>
  <p><strong>Catatan:</strong> Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Pada kasus Borel2: L′=Qe dan L″=0, panjang derived series Borel2 bernilai 1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan panjang derived series Borel2 untuk data Borel2: L′=Qe dan L″=0.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai ideal derived sebelumnya; • membuktikan nested sequence; • menghitung contoh abelian</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Seri turunan berulang mengganti setiap Lie algebra dengan span seluruh braket unsur pada tahap itu; solvabilitas berarti seri akhirnya nol. Notasi lokal: L^(r+1)=[L^(r), L^(r)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut Borel2: L′=Qe dan L″=0; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung panjang turunan seri Borel2. 2) Hitung panjang turunan seri Borel2 dari data Borel2: L′=Qe dan L″=0 dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L abelian nonzero punya L^(1)=0, length1. Borel2 mempunyai L′=ke, L″=0, derived length2. Pada sl2(Q), e=[h, e]/2, f=−[h, f]/2, h=[e, f], jadi L′=L dan derived series tidak mencapai0. Dua computations memisahkan solvable dari perfect. Pada masukan Borel2: L′=Qe dan L″=0, panjang derived series Borel2 dihitung 1 + 1 = 2. Latihan: membuktikan nested sequence dengan masukan Borel2: L′=Qe dan L″=0.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. seri turunan berbeda dari seri pusat bawah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-09B, B30-09C, B30-09D, B30-09E; Orientasi: Untuk melanjutkan ke Borel dua dimensi, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Derived series menurun; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data Borel2: L′=Qe dan L″=0 memberi panjang derived series Borel2 tersebut. Karena itu, jangan abaikan bahwa seri turunan berbeda dari seri pusat bawah. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Borel dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> B30-09B — Borel dua dimensi: Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Data [h,e]=e pada Borel2 memberi dimensi L′=Qe=peringkat([[1]]) = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi L′=Qe untuk data [h,e]=e pada Borel2.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai basis h, e dengan [h, e]=e; • menghitung derived=ke lalu0; • menyatakan length2</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: L=span(h, e), [h, e]=e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut [h,e]=e pada Borel2; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung dimensi L′=Qe. 2) Hitung dimensi L′=Qe dari data [h,e]=e pada Borel2 dengan substitusi eksak peringkat([[1]]) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Representasi h=diag(1, 0), e=E12. Pada masukan [h,e]=e pada Borel2, dimensi L′=Qe dihitung peringkat([[1]]) = 1. Latihan: menghitung derived=ke lalu0 dengan masukan [h,e]=e pada Borel2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Borel dua dimensi": kesimpulan dibatasi pada fokus memakai basis h, e dengan [h, e]=e;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-09A; Pemakai: B30-09C; Orientasi: Untuk melanjutkan ke Subalgebra dan quotient solvable, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Borel dua dimensi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; seri turunan berbeda dari seri pusat bawah. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Subalgebra dan quotient solvable</h3></summary>
  <p><strong>Catatan:</strong> Untuk Subalgebra dan quotient solvable, periksa hal ini: Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Data S=Qe abelian sebagai subaljabar Borel2 memberi dimensi derived S′=0 × 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi derived S′ untuk data S=Qe abelian sebagai subaljabar Borel2.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan derived terms inklusi dan projection; • memakai termination; • membuktikan inheritance</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: S≤L, q:L→L/I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut S=Qe abelian sebagai subaljabar Borel2; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung dimensi turunan S′. 2) Hitung dimensi turunan S′ dari data S=Qe abelian sebagai subaljabar Borel2 dengan substitusi eksak 0 × 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak memerlukan classification Lie algebras. Pada masukan S=Qe abelian sebagai subaljabar Borel2, dimensi derived S′ dihitung 0 × 1 = 0. Latihan: memakai termination dengan masukan S=Qe abelian sebagai subaljabar Borel2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Subalgebra dan quotient solvable": kesimpulan dibatasi pada fokus membandingkan derived terms inklusi dan projection;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-09A, B30-09B; Pemakai: B30-09D; Orientasi: Untuk melanjutkan ke Extension solvable, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Subalgebra dan quotient solvable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: seri turunan berbeda dari seri pusat bawah. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Extension solvable</h3></summary>
  <p><strong>Catatan:</strong> Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Pada kasus I abelian dan L/I solvable panjang 2, batas panjang seri solvable L dari 1+2 bernilai 1 + 2 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas panjang seri solvable L dari 1+2 untuk data I abelian dan L/I solvable panjang 2.</p>

  <h4>Poin bahasan</h4>
  <p>• bila I dan L/I solvable, maka satu derived term L berada I; • iterasi derived I; • mendapat bound length sum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: I solvable length a, L/I length b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut I abelian dan L/I solvable panjang 2; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung batas panjang seri solvable L dari 1+2. 2) Hitung batas panjang seri solvable L dari 1+2 dari data I abelian dan L/I solvable panjang 2 dengan substitusi eksak 1 + 2 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Normality analog grup tidak dipakai sebagai pengganti proof. Pada masukan I abelian dan L/I solvable panjang 2, batas panjang seri solvable L dari 1+2 dihitung 1 + 2 = 3. Latihan: iterasi derived I dengan masukan I abelian dan L/I solvable panjang 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Extension solvable": kesimpulan dibatasi pada fokus bila I dan L/I solvable, maka satu derived term L berada I;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-09A, B30-09C; Pemakai: —; Orientasi: Untuk melanjutkan ke Perfect bukan solvable, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Extension solvable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 2 = 3; data I abelian dan L/I solvable panjang 2 memberi batas panjang seri solvable L dari 1+2 tersebut. Karena itu, jangan abaikan bahwa seri turunan berbeda dari seri pusat bawah. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Perfect bukan solvable</h3></summary>
  <p><strong>Catatan:</strong> B30-09E — Perfect bukan solvable: Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah. Data sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h memberi dimensi [sl2,sl2] untuk sertifikat perfect=1 + 1 + 1 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi [sl2,sl2] untuk sertifikat perfect untuk data sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h.</p>

  <h4>Poin bahasan</h4>
  <p>• mengenali[L, L]=L nonzero; • series konstan; • memberi contoh sl2 char0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: L=sl2 pada characteristic0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung dimensi [sl2,sl2] untuk sertifikat perfect. 2) Hitung dimensi [sl2,sl2] untuk sertifikat perfect dari data sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h dengan substitusi eksak 1 + 1 + 1 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sl2(Q), rumus e=[h, e]/2, f=−[h, f]/2, h=[e, f] menunjukkan seluruh basis berada di [L, L], sehingga seri turunan tetap L. Pada masukan sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h, dimensi [sl2,sl2] untuk sertifikat perfect dihitung 1 + 1 + 1 = 3. Latihan: series konstan dengan masukan sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h.</p>

  <h4>Batas Cakupan</h4>
  <p>sl2 atas Q pada contoh dan division 2 sah; algebra nol dikecualikan dari implikasi non-solvable.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-09A; Pemakai: B30-14D; Orientasi: Untuk melanjutkan ke Lower central dan nilpotency, bawa hipotesis seri turunan berbeda dari seri pusat bawah dari Perfect bukan solvable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; seri turunan berbeda dari seri pusat bawah. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 10: Lower central dan nilpotency</h2></summary>
  <p><strong>Catatan:</strong> Bracket selalu dengan L, membedakan nilpotent dari solvable. Definisi Bab: γ1=L, γ_(r+1)=[L, γr]; class c bila γ_(c+1)=0, γc≠0. Batas Bab: Algebra nol diberi class0 secara konvensi.</p>

  <details>
  <summary><h3>A. Ideal lower central</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Pada kasus [E12,E23]=E13 pada matriks segitiga atas ketat 3×3, kelas nilpotensi dari γ2=QE13, γ3=0 bernilai 1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kelas nilpotensi dari γ2=QE13, γ3=0 untuk data [E12,E23]=E13 pada matriks segitiga atas ketat 3×3.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai Jacobi untuk bracket subspaces; • membuktikan γr ideals; • menutup sequence</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Seri pusat bawah didefinisikan dengan γ1=L dan γr+1=[L,γr]; nilpotensi berarti ada tahap hingga yang menjadi nol. Notasi lokal: γ1=L, γ_(r+1)=[L, γr].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data [E12,E23]=E13 pada matriks segitiga atas ketat 3×3; identifikasi basis yang tetap atau hilang, lalu tetapkan kelas nilpotensi dari γ2=QE13, γ3=0 tanpa melampaui tahap yang diketahui. 2) Hitung kelas nilpotensi dari γ2=QE13, γ3=0 dari data [E12,E23]=E13 pada matriks segitiga atas ketat 3×3 dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Abelian nonzero class1. Pada strictly upper triangular3×3, bracket [E12, E23]=E13 dan E13 central. Lower central dimensions3, 1, 0 memberi class2. Pada Borel2, γ2=ke =γ3, sehingga solvable tetapi tidak nilpotent. Pada masukan [E12,E23]=E13 pada matriks segitiga atas ketat 3×3, kelas nilpotensi dari γ2=QE13, γ3=0 dihitung 1 + 1 = 2. Latihan: membuktikan γr ideals dengan masukan [E12,E23]=E13 pada matriks segitiga atas ketat 3×3.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. nilpotensi tidak boleh disimpulkan hanya dari solvabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-10B, B30-10C, B30-10D, B30-10E; Orientasi: Untuk melanjutkan ke Nilpotent mengimplikasikan solvable, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Ideal lower central; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data [E12,E23]=E13 pada matriks segitiga atas ketat 3×3 memberi kelas nilpotensi dari γ2=QE13, γ3=0 tersebut. Karena itu, jangan abaikan bahwa nilpotensi tidak boleh disimpulkan hanya dari solvabilitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Nilpotent mengimplikasikan solvable</h3></summary>
  <p><strong>Catatan:</strong> B30-10B — Nilpotent mengimplikasikan solvable: Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Data peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z memberi peringkat peta bracket, yaitu dim H′=peringkat([[0,0,0],[0,0,0],[1,0,0]]) = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan peringkat peta bracket, yaitu dim H′ untuk data peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan L^(r)⊆γ_(r+1) via induction; • memakai termination lower central; • tidak perlu bound optimal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: L^(r)⊆γ_(r+1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data peta braket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z; identifikasi basis yang tetap atau hilang, lalu tetapkan peringkat peta braket, yaitu dim H′ tanpa melampaui tahap yang diketahui. 2) Hitung peringkat peta braket, yaitu dim H′ dari data peta braket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z dengan substitusi eksak peringkat([[0,0,0],[0,0,0],[1,0,0]]) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Heisenberg class2 juga solvable. Pada masukan peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z, peringkat peta bracket, yaitu dim H′ dihitung peringkat([[0,0,0],[0,0,0],[1,0,0]]) = 1. Latihan: memakai termination lower central dengan masukan peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Nilpotent mengimplikasikan solvable": kesimpulan dibatasi pada fokus membuktikan L^(r)⊆γ_(r+1) via induction;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-10A; Pemakai: B30-10C, B30-10E; Orientasi: Untuk melanjutkan ke Solvable tidak nilpotent, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Nilpotent mengimplikasikan solvable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; nilpotensi tidak boleh disimpulkan hanya dari solvabilitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Solvable tidak nilpotent</h3></summary>
  <p><strong>Catatan:</strong> Untuk Solvable tidak nilpotent, periksa hal ini: Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Data Borel2: [h,e]=e dan γr=Qe untuk r≥2 memberi koefisien e pada γ4=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e pada γ4 untuk data Borel2: [h,e]=e dan γr=Qe untuk r≥2.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai [h, e]=e; • lower central γ2=ke dan γr=ke selanjutnya; • derived tetap terminates</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Borel2[h, e]=e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data Borel2: [h,e]=e dan γr=Qe untuk r≥2; identifikasi basis yang tetap atau hilang, lalu tetapkan koefisien e pada γ4 tanpa melampaui tahap yang diketahui. 2) Hitung koefisien e pada γ4 dari data Borel2: [h,e]=e dan γr=Qe untuk r≥2 dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Borel2 menjadi certificate pemisahan. Pada masukan Borel2: [h,e]=e dan γr=Qe untuk r≥2, koefisien e pada γ4 dihitung 1 × 1 = 1. Latihan: lower central γ2=ke dan γr=ke selanjutnya dengan masukan Borel2: [h,e]=e dan γr=Qe untuk r≥2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Solvable tidak nilpotent": kesimpulan dibatasi pada fokus memakai [h, e]=e;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-10A, B30-10B; Pemakai: B30-19B; Orientasi: Untuk melanjutkan ke Center algebra nilpotent, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Solvable tidak nilpotent; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: nilpotensi tidak boleh disimpulkan hanya dari solvabilitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Center algebra nilpotent</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Pada kasus v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0, dim Z(H)=3−peringkat dua kendala sentralitas bernilai 3 − 2 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dim Z(H)=3−peringkat dua kendala sentralitas untuk data v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil γc terakhir nonzero; • [L, γc]=0; • menaruh γc di center</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: γc≠0, γ_(c+1)=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0; identifikasi basis yang tetap atau hilang, lalu tetapkan dim Z(H)=3−peringkat dua kendala sentralitas tanpa melampaui tahap yang diketahui. 2) Hitung dim Z(H)=3−peringkat dua kendala sentralitas dari data v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0 dengan substitusi eksak 3 − 2 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nonzero nilpotent finite class pasti center nonzero. Pada masukan v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0, dim Z(H)=3−peringkat dua kendala sentralitas dihitung 3 − 2 = 1. Latihan: [L, γc]=0 dengan masukan v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Center algebra nilpotent": kesimpulan dibatasi pada fokus mengambil γc terakhir nonzero;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-10A; Pemakai: —; Orientasi: Untuk melanjutkan ke Upper triangular ketat, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Center algebra nilpotent; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 3 − 2 = 1; substitusi v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0 memberi dim Z(H)=3−peringkat dua kendala sentralitas tersebut. Karena itu, jangan abaikan bahwa nilpotensi tidak boleh disimpulkan hanya dari solvabilitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Upper triangular ketat</h3></summary>
  <p><strong>Catatan:</strong> B30-10E — Upper triangular ketat: Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol. Data [E12,E23]=E13 pada matriks segitiga atas ketat memberi koefisien E13 pada braket dua matriks basis berurutan=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien E13 pada braket dua matriks basis berurutan untuk data [E12,E23]=E13 pada matriks segitiga atas ketat.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai superdiagonal distance products; • bracket menaikkan distance; • memperoleh nilpotency bound n−1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Un strictly upper triangular n×n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data [E12,E23]=E13 pada matriks segitiga atas ketat; identifikasi basis yang tetap atau hilang, lalu tetapkan koefisien E13 pada braket dua matriks basis berurutan tanpa melampaui tahap yang diketahui. 2) Hitung koefisien E13 pada braket dua matriks basis berurutan dari data [E12,E23]=E13 pada matriks segitiga atas ketat dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada matriks strictly upper triangular tiga kali tiga, [E12, E23]=E13 dan E13 sentral sehingga γ2=QE13, γ3=0. Pada masukan [E12,E23]=E13 pada matriks segitiga atas ketat, koefisien E13 pada braket dua matriks basis berurutan dihitung 1 × 1 = 1. Latihan: bracket menaikkan distance dengan masukan [E12,E23]=E13 pada matriks segitiga atas ketat.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran n finite dan n≥2 untuk klaim kelas n−1; braket adalah komutator atas Q.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-10A, B30-10B; Pemakai: —; Orientasi: Untuk melanjutkan ke Heisenberg sebagai contoh lengkap, bawa hipotesis nilpotensi tidak boleh disimpulkan hanya dari solvabilitas dari Upper triangular ketat; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; nilpotensi tidak boleh disimpulkan hanya dari solvabilitas. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 11: Heisenberg sebagai contoh lengkap</h2></summary>
  <p><strong>Catatan:</strong> Satu central bracket memberi quotient, center dan derivasi yang terukur. Definisi Bab: H basis x, y, z, [x, y]=z, [x, z]=[y, z]=0 atas Q. Batas Bab: H berdimensi3, bukan grup Heisenberg atau manifold.</p>

  <details>
  <summary><h3>A. Jacobi Heisenberg</h3></summary>
  <p><strong>Catatan:</strong> Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Pada kasus [x,y]=z, z sentral pada H; Jacobi(x,y,x), koefisien z pada jumlah Jacobi(x,y,x) bernilai 0 × 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien z pada jumlah Jacobi(x,y,x) untuk data [x,y]=z, z sentral pada H; Jacobi(x,y,x).</p>

  <h4>Poin bahasan</h4>
  <p>• inner bracket selalu kelipatan z; • outer bracket nol; • Jacobi terpenuhi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar Heisenberg berdimensi tiga memiliki [x,y]=z dan z sentral; relasi ini menentukan bracket, pusat, dan seri pusat bawahnya. Notasi lokal: H span(x, y, z), [x, y]=z central.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan relasi [x,y]=z dan sentralitas z pada data [x,y]=z, z sentral pada H; Jacobi(x,y,x); hitung braket atau kendala koordinat yang tersisa hingga memperoleh koefisien z pada jumlah Jacobi(x,y,x). 2) Hitung koefisien z pada jumlah Jacobi(x,y,x) dari data [x,y]=z, z sentral pada H; Jacobi(x,y,x) dengan substitusi eksak 0 × 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam H dengan [x, y]=z dan z sentral, suku Jacobi [x, [y, x]]=[x, −z]=0 dan dua suku siklik lainnya juga nol. Pada masukan [x,y]=z, z sentral pada H; Jacobi(x,y,x), koefisien z pada jumlah Jacobi(x,y,x) dihitung 0 × 1 = 0. Latihan: outer bracket nol dengan masukan [x,y]=z, z sentral pada H; Jacobi(x,y,x).</p>

  <h4>Batas Cakupan</h4>
  <p>H atas Q; braket didefinisikan bilinear dan alternating sebelum Jacobi diperiksa. semua klaim memakai bracket Heisenberg yang dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-11B, B30-11C, B30-11D, B30-11E; Orientasi: Untuk melanjutkan ke Center dan derived H, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Jacobi Heisenberg; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [x,y]=z, z sentral pada H; Jacobi(x,y,x); 0 × 1 = 0 memeriksa koefisien z pada jumlah Jacobi(x,y,x). Karena itu, jangan abaikan bahwa semua klaim memakai bracket Heisenberg yang dinyatakan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Center dan derived H</h3></summary>
  <p><strong>Catatan:</strong> B30-11B — Center dan derived H: Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Data v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H memberi dimensi Z(H) dari syarat a=b=0=3 − 2 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi Z(H) dari syarat a=b=0 untuk data v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung [ax+by+cz, x] dan [y]; • memaksa a=b=0; • memperoleh Z(H)=[H, H]=Qz</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: v=ax+by+cz di H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan relasi [x,y]=z dan sentralitas z pada data v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H; hitung braket atau kendala koordinat yang tersisa hingga memperoleh dimensi Z(H) dari syarat a=b=0. 2) Hitung dimensi Z(H) dari syarat a=b=0 dari data v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H dengan substitusi eksak 3 − 2 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk v=ax+by+cz, persamaan [v, x]=−bz dan [v, y]=az memberi Z(H)=Qz sedangkan [H, H]=Qz. Pada masukan v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H, dimensi Z(H) dari syarat a=b=0 dihitung 3 − 2 = 1. Latihan: memaksa a=b=0 dengan masukan v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>Koefisien a, b, c di Q; equality pusat dan turunan merupakan sifat khusus H, bukan identitas umum Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-11A; Pemakai: B30-11C, B30-11D, B30-11E; Orientasi: Untuk melanjutkan ke Nilpotency H, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Center dan derived H; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; semua klaim memakai bracket Heisenberg yang dinyatakan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Nilpotency H</h3></summary>
  <p><strong>Catatan:</strong> Untuk Nilpotency H, periksa hal ini: Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Data γ1=H, γ2=Qz, γ3=0 pada H memberi kelas nilpotensi H=1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kelas nilpotensi H untuk data γ1=H, γ2=Qz, γ3=0 pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung γ2=Qz, γ3=0; • memeriksa γ2 nonzero; • nilpotency class2</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: γ2(H)=kz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan relasi [x,y]=z dan sentralitas z pada data γ1=H, γ2=Qz, γ3=0 pada H; hitung braket atau kendala koordinat yang tersisa hingga memperoleh kelas nilpotensi H. 2) Hitung kelas nilpotensi H dari data γ1=H, γ2=Qz, γ3=0 pada H dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seri pusat bawah H memberikan γ1=H, γ2=Qz, γ3=0 sehingga kelas nilpotensi tepat 2 karena z≠0. Pada masukan γ1=H, γ2=Qz, γ3=0 pada H, kelas nilpotensi H dihitung 1 + 1 = 2. Latihan: memeriksa γ2 nonzero dengan masukan γ1=H, γ2=Qz, γ3=0 pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>Algebra contoh H tidak nol dan z basis nonzero; konvensi kelas nol hanya untuk algebra nol.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-11A, B30-11B; Pemakai: B30-19A; Orientasi: Untuk melanjutkan ke Ideal Heisenberg, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Nilpotency H; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: semua klaim memakai bracket Heisenberg yang dinyatakan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Ideal Heisenberg</h3></summary>
  <p><strong>Catatan:</strong> Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Pada kasus I=Qx+Qz dan [y,x]=−z pada H, dimensi ideal I bernilai 1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ideal I untuk data I=Qx+Qz dan [y,x]=−z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji span(x, z); • bracket L masuk Qz; • quotient satu dimensi abelian</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: I=span(x, z) di H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan relasi [x,y]=z dan sentralitas z pada data I=Qx+Qz dan [y,x]=−z pada H; hitung braket atau kendala koordinat yang tersisa hingga memperoleh dimensi ideal I. 2) Hitung dimensi ideal I dari data I=Qx+Qz dan [y,x]=−z pada H dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Subruang I=Qx+Qz di H memenuhi [y, x]=−z∈I dan [H, z]=0 sehingga ideal; hasil bagi H/I berdimensi satu. Pada masukan I=Qx+Qz dan [y,x]=−z pada H, dimensi ideal I dihitung 1 + 1 = 2. Latihan: bracket L masuk Qz dengan masukan I=Qx+Qz dan [y,x]=−z pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>I pada contoh subruang atas Q; pemeriksaan meliputi x, y, z dari H, bukan hanya basis I.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-11A, B30-11B; Pemakai: B30-18B; Orientasi: Untuk melanjutkan ke Derivasi diagonal H, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Ideal Heisenberg; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data I=Qx+Qz dan [y,x]=−z pada H memberi dimensi ideal I tersebut. Karena itu, jangan abaikan bahwa semua klaim memakai bracket Heisenberg yang dinyatakan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Derivasi diagonal H</h3></summary>
  <p><strong>Catatan:</strong> B30-11E — Derivasi diagonal H: Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum. Data D(x)=x, D(y)=2y, D(z)=3z pada H memberi koefisien z pada D[x,y]=1 + 2 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien z pada D[x,y] untuk data D(x)=x, D(y)=2y, D(z)=3z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• menetapkan Dx=ax, Dy=by; • Leibniz memaksa Dz=(a+b)z; • memeriksa pasangan lain</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Dx=ax, Dy=by, Dz=cz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan relasi [x,y]=z dan sentralitas z pada data D(x)=x, D(y)=2y, D(z)=3z pada H; hitung braket atau kendala koordinat yang tersisa hingga memperoleh koefisien z pada D[x,y]. 2) Hitung koefisien z pada D[x,y] dari data D(x)=x, D(y)=2y, D(z)=3z pada H dengan substitusi eksak 1 + 2 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta diagonal D dengan Dx=x, Dy=2y, Dz=3z memenuhi D[x, y]=3z=[Dx, y]+[x, Dy]. Pada masukan D(x)=x, D(y)=2y, D(z)=3z pada H, koefisien z pada D[x,y] dihitung 1 + 2 = 3. Latihan: Leibniz memaksa Dz=(a+b)z dengan masukan D(x)=x, D(y)=2y, D(z)=3z pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>D diagonal dalam basis x, y, z dan field Q; operator tak diagonal tidak diklasifikasikan oleh syarat tunggal ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-11A, B30-11B; Pemakai: B30-19D; Orientasi: Untuk melanjutkan ke Automorfisme Heisenberg secara aljabar, bawa hipotesis semua klaim memakai bracket Heisenberg yang dinyatakan dari Derivasi diagonal H; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; semua klaim memakai bracket Heisenberg yang dinyatakan. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 12: Automorfisme Heisenberg secara aljabar</h2></summary>
  <p><strong>Catatan:</strong> Aksi pada quotient menentukan skala pusat tetapi masih menyisakan central shifts. Definisi Bab: H basis x, y, z, [x, y]=z; A=[[a, b], [c, d]], φx=ax+cy+pz, φy=bx+dy+qz. Batas Bab: Ini matrix algebraic description, bukan kajian Lie group/manifold.</p>

  <details>
  <summary><h3>A. Citra pusat automorfisme</h3></summary>
  <p><strong>Catatan:</strong> Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Pada kasus φ(x)=2x, φ(y)=y, φ(z)=2z pada H, faktor skala automorfisme pada pusat Qz bernilai 2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan faktor skala automorfisme pada pusat Qz untuk data φ(x)=2x, φ(y)=y, φ(z)=2z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai Z(H)=kz characteristic; • φz=λz dengan λ≠0; • memakai bracket generator</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Automorfisme Heisenberg adalah peta linear bijektif yang mempertahankan [x,y]=z; aksi pada hasil bagi dan komponen pusat saling terikat. Notasi lokal: φ automorphism H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung citra pembangkit pada φ(x)=2x, φ(y)=y, φ(z)=2z pada H, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan faktor skala automorfisme pada pusat Qz. 2) Hitung faktor skala automorfisme pada pusat Qz dari data φ(x)=2x, φ(y)=y, φ(z)=2z pada H dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Automorfisme H dengan x↦2x, y↦y, z↦2z mengirim garis pusat Qz ke dirinya dan tidak mengirim z menjadi nol. Pada masukan φ(x)=2x, φ(y)=y, φ(z)=2z pada H, faktor skala automorfisme pada pusat Qz dihitung 2 × 1 = 2. Latihan: φz=λz dengan λ≠0 dengan masukan φ(x)=2x, φ(y)=y, φ(z)=2z pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta harus bijektif; preservasi pusat sebagai himpunan memakai surjektivitas, bukan sekadar linearitas. skala pada pusat wajib cocok dengan determinan peta hasil bagi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-12B, B30-12C, B30-12D, B30-12E; Orientasi: Untuk melanjutkan ke Skala determinant pusat, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Citra pusat automorfisme; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada φ(x)=2x, φ(y)=y, φ(z)=2z pada H; 2 × 1 = 2 memeriksa faktor skala automorfisme pada pusat Qz. Karena itu, jangan abaikan bahwa skala pada pusat wajib cocok dengan determinan peta hasil bagi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Skala determinant pusat</h3></summary>
  <p><strong>Catatan:</strong> B30-12B — Skala determinant pusat: Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Data φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z memberi koefisien z pada [φx,φy]=1 × 3 − 1 × 2 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien z pada [φx,φy] untuk data φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung [φx, φy]=(ad−bc)z; • membandingkan φ[x, y]; • memperoleh λ=det A</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: φx=ax+cy+pz, φy=bx+dy+qz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung citra pembangkit pada φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan koefisien z pada [φx,φy]. 2) Hitung koefisien z pada [φx,φy] dari data φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z dengan substitusi eksak 1 × 3 − 1 × 2 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk φx=x+y dan φy=2x+3y, braket [φx, φy]=(3−2)z=z sehingga φz harus z. Pada masukan φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z, koefisien z pada [φx,φy] dihitung 1 × 3 − 1 × 2 = 1. Latihan: membandingkan φ[x, y] dengan masukan φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z. Latihan terhitung: untuk φx=2x, φy=y pada H, hitung koefisien z pada [φx,φy] (kunci: 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks A berukuran dua atas Q; penambahan komponen pusat tidak memengaruhi perhitungan braket.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-12A; Pemakai: B30-12C, B30-12D, B30-12E; Orientasi: Untuk melanjutkan ke Central shifts bebas, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Skala determinant pusat; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; skala pada pusat wajib cocok dengan determinan peta hasil bagi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Central shifts bebas</h3></summary>
  <p><strong>Catatan:</strong> Untuk Central shifts bebas, periksa hal ini: Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Data φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H memberi koefisien z pada [φx,φy]=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien z pada [φx,φy] untuk data φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• menambahkan pz, qz pada images generator; • central brackets tidak berubah; • memperluas map linear</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: p, q central shifts.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung citra pembangkit pada φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan koefisien z pada [φx,φy]. 2) Hitung koefisien z pada [φx,φy] dari data φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Geser x↦x+5z, y↦y−2z, z↦z; braket dua citra tetap z dan invers diperoleh dengan pergeseran −5z dan +2z. Pada masukan φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H, koefisien z pada [φx,φy] dihitung 1 × 1 = 1. Latihan: central brackets tidak berubah dengan masukan φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H. Latihan terhitung: periksa geseran x↦x+z, y↦y+z mempertahankan braket (kunci: [x+z,y+z]=[x,y]=z karena z pusat).</p>

  <h4>Batas Cakupan</h4>
  <p>Aksi pada H/Qz identitas pada keluarga ini; rumus penjumlahan parameter tidak dipakai untuk seluruh automorfisme dengan A umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-12A, B30-12B; Pemakai: B30-12D, B30-12E; Orientasi: Untuk melanjutkan ke Matrix automorfisme lengkap, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Central shifts bebas; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: skala pada pusat wajib cocok dengan determinan peta hasil bagi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Matrix automorfisme lengkap</h3></summary>
  <p><strong>Catatan:</strong> Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Pada kasus A=diag(2,3), φ(z)=det(A)z pada H, faktor skala pusat det(A) bernilai 2 × 3 = 6.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan faktor skala pusat det(A) untuk data A=diag(2,3), φ(z)=det(A)z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis matrix columns(a, c, p), (b, d, q), (0, 0, det A); • determinant total(det A)²; • membuktikan semua map formula bijective hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: M columns(a, c, p), (b, d, q), (0, 0, det A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung citra pembangkit pada A=diag(2,3), φ(z)=det(A)z pada H, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan faktor skala pusat det(A). 2) Hitung faktor skala pusat det(A) dari data A=diag(2,3), φ(z)=det(A)z pada H dengan substitusi eksak 2 × 3 = 6.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika A=diag(2, 3) dan pergeseran pusat nol, matriks penuh φ adalah diag(2, 3, 6) dengan determinan 36=(det A)². Pada masukan A=diag(2,3), φ(z)=det(A)z pada H, faktor skala pusat det(A) dihitung 2 × 3 = 6. Latihan: determinant total(det A)² dengan masukan A=diag(2,3), φ(z)=det(A)z pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>A invertibel atas Q untuk automorfisme; p, q sembarang skalar dan tidak mengubah syarat invertibilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-12A, B30-12B, B30-12C; Pemakai: B30-12E; Orientasi: Untuk melanjutkan ke Aksi quotient bukan faithful, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Matrix automorfisme lengkap; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada A=diag(2,3), φ(z)=det(A)z pada H; 2 × 3 = 6 memeriksa faktor skala pusat det(A). Karena itu, jangan abaikan bahwa skala pada pusat wajib cocok dengan determinan peta hasil bagi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Aksi quotient bukan faithful</h3></summary>
  <p><strong>Catatan:</strong> B30-12E — Aksi quotient bukan faithful: Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg. Data φ(x)=x+z, φ(y)=y, φ(z)=z pada H memberi koefisien x+Z pada pφ(x) dalam H/Z=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien x+Z pada pφ(x) dalam H/Z untuk data φ(x)=x+z, φ(y)=y, φ(z)=z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil central shift nonzero; • induced map H/Z(H) identity; • φ sendiri bukan identity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: φx=x+z, φy=y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung citra pembangkit pada φ(x)=x+z, φ(y)=y, φ(z)=z pada H, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan koefisien x+Z pada pφ(x) dalam H/Z. 2) Hitung koefisien x+Z pada pφ(x) dalam H/Z dari data φ(x)=x+z, φ(y)=y, φ(z)=z pada H dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pergeseran x↦x+z, y↦y, z↦z bukan identitas H, tetapi kedua kelas x+Qz, y+Qz tetap pada hasil bagi. Pada masukan φ(x)=x+z, φ(y)=y, φ(z)=z pada H, koefisien x+Z pada pφ(x) dalam H/Z dihitung 1 × 1 = 1. Latihan: induced map H/Z(H) identity dengan masukan φ(x)=x+z, φ(y)=y, φ(z)=z pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>Yang dibandingkan adalah automorfisme algebra H dan aksi terinduksinya pada hasil bagi; bukan representasi adjoint H.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-12A, B30-12B, B30-12C, B30-12D; Pemakai: —; Orientasi: Untuk melanjutkan ke sl2 dan perubahan characteristic, bawa hipotesis skala pada pusat wajib cocok dengan determinan peta hasil bagi dari Aksi quotient bukan faithful; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; skala pada pusat wajib cocok dengan determinan peta hasil bagi. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 13: sl2 dan perubahan characteristic</h2></summary>
  <p><strong>Catatan:</strong> Tiga relasi mengendalikan contoh, namun division2 wajib sah. Definisi Bab: k=Q atau C, e=E12, f=E21, h=diag(1, −1); sl2 span(e, f, h). Batas Bab: Characteristic0 untuk simplicity dan weight arguments di sini.</p>

  <details>
  <summary><h3>A. Tabel sl2</h3></summary>
  <p><strong>Catatan:</strong> Periksa karakteristik sebelum membagi relasi dengan 2. Pada kasus [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q), koefisien e pada [h,e] bernilai 2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e pada [h,e] untuk data [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q).</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung [h, e]=2e, [h, f]=−2f, [e, f]=h; • melengkapi diagonal nol dan skew; • memeriksa closure</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sl2(k) adalah ruang matriks trace-nol dua kali dua dengan braket komutator; karakteristik medan membatasi argumen yang membagi dengan dua. Notasi lokal: e=E12, f=E21, h=E11−E22.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q); susun koefisien basis atau kendala ideal untuk memperoleh koefisien e pada [h,e]. 2) Hitung koefisien e pada [h,e] dari data [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q) dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sembilan ordered pairs basis. Di sl2(Q), ad_h mempunyai eigenvalues2, −2, 0 pada e, f, h. Projection ke e-weight ialah t(t+2)/8 dievaluasi t=ad_h. Terapkan pada e+f+h untuk mendapat e sebelum ideal closure menjangkau basis lain. Pada masukan [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q), koefisien e pada [h,e] dihitung 2 × 1 = 2. Latihan: melengkapi diagonal nol dan skew dengan masukan [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q).</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. pembagian dengan dua hanya sah pada karakteristik bukan dua.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-02D; Pemakai: B30-13B, B30-13C, B30-13D, B30-13E, B30-13F; Orientasi: Untuk melanjutkan ke Center sl2, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Tabel sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q); 2 × 1 = 2 memeriksa koefisien e pada [h,e]. Karena itu, jangan abaikan bahwa pembagian dengan dua hanya sah pada karakteristik bukan dua. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>B. Center sl2</h3></summary>
  <p><strong>Catatan:</strong> B30-13B — Center sl2: Periksa karakteristik sebelum membagi relasi dengan 2. Data v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0 memberi dimensi Z(sl2(Q))=3 − 3 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi Z(sl2(Q)) untuk data v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0.</p>

  <h4>Poin bahasan</h4>
  <p>• mengkomutasi ae+bf+ch dengan h; • a=b=0; • bracket dengan e memaksa c=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: v=ae+bf+ch di sl2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0; susun koefisien basis atau kendala ideal untuk memperoleh dimensi Z(sl2(Q)). 2) Hitung dimensi Z(sl2(Q)) dari data v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0 dengan substitusi eksak 3 − 3 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z(sl2)=0 sehingga ad faithful. Pada masukan v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0, dimensi Z(sl2(Q)) dihitung 3 − 3 = 0. Latihan: a=b=0 dengan masukan v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Center sl2": kesimpulan dibatasi pada fokus mengkomutasi ae+bf+ch dengan h;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-13A; Pemakai: B30-13C, B30-13E, B30-13F; Orientasi: Untuk melanjutkan ke Ideal sl2, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Center sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; pembagian dengan dua hanya sah pada karakteristik bukan dua. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>C. Ideal sl2</h3></summary>
  <p><strong>Catatan:</strong> Untuk Ideal sl2, periksa hal ini: Periksa karakteristik sebelum membagi relasi dengan 2. Data ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya memberi dimensi ideal yang dibangkitkan=1 + 1 + 1 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ideal yang dibangkitkan untuk data ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai eigenspace projection polynomial ad_h; • nonzero ideal mengandung satu e, f atau h; • brackets menghasilkan semua basis</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: I nonzero ideal sl2, k char0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data ideal tak nol I di sl2(Q) memuat e,f atau h; braket menghasilkan ketiganya; susun koefisien basis atau kendala ideal untuk memperoleh dimensi ideal yang dibangkitkan. 2) Hitung dimensi ideal yang dibangkitkan dari data ideal tak nol I di sl2(Q) memuat e,f atau h; braket menghasilkan ketiganya dengan substitusi eksak 1 + 1 + 1 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuktikan simplicity sl2, tanpa classification semisimple. Pada masukan ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya, dimensi ideal yang dibangkitkan dihitung 1 + 1 + 1 = 3. Latihan: nonzero ideal mengandung satu e, f atau h dengan masukan ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Ideal sl2": kesimpulan dibatasi pada fokus memakai eigenspace projection polynomial ad_h;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-13A, B30-13B; Pemakai: B30-13E, B30-13F; Orientasi: Untuk melanjutkan ke Trace-zero bukan associative subalgebra, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Ideal sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: pembagian dengan dua hanya sah pada karakteristik bukan dua. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>D. Trace-zero bukan associative subalgebra</h3></summary>
  <p><strong>Catatan:</strong> Periksa karakteristik sebelum membagi relasi dengan 2. Pada kasus h=diag(1,−1), h²=I2 pada sl2(Q), jejak h² yang keluar dari sl2 bernilai 1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jejak h² yang keluar dari sl2 untuk data h=diag(1,−1), h²=I2 pada sl2(Q).</p>

  <h4>Poin bahasan</h4>
  <p>• mengalikan h²=I; • trace I=2; • menyatakan closure hanya bracket</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: h=diag(1, −1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data h=diag(1,−1), h²=I2 pada sl2(Q); susun koefisien basis atau kendala ideal untuk memperoleh jejak h² yang keluar dari sl2. 2) Hitung jejak h² yang keluar dari sl2 dari data h=diag(1,−1), h²=I2 pada sl2(Q) dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jangan menyamakan Lie subalgebra dan associative subalgebra. Pada masukan h=diag(1,−1), h²=I2 pada sl2(Q), jejak h² yang keluar dari sl2 dihitung 1 + 1 = 2. Latihan: trace I=2 dengan masukan h=diag(1,−1), h²=I2 pada sl2(Q).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Trace-zero bukan associative subalgebra": kesimpulan dibatasi pada fokus mengalikan h²=I;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-13A; Pemakai: B30-14C; Orientasi: Untuk melanjutkan ke Char2 contrast, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Trace-zero bukan associative subalgebra; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data h=diag(1,−1), h²=I2 pada sl2(Q) memberi jejak h² yang keluar dari sl2 tersebut. Karena itu, jangan abaikan bahwa pembagian dengan dua hanya sah pada karakteristik bukan dua. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>E. Char2 contrast</h3></summary>
  <p><strong>Catatan:</strong> B30-13E — Char2 contrast: Periksa karakteristik sebelum membagi relasi dengan 2. Data [I2,I2]=0 pada matriks atas F2 memberi koefisien komutator I2 dengan dirinya=1 − 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien komutator I2 dengan dirinya untuk data [I2,I2]=0 pada matriks atas F2.</p>

  <h4>Poin bahasan</h4>
  <p>• mereduksi trace condition; • I menjadi tracezero dan central; • simplicity gagal; • relasi2e menjadi 0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: sl2(F2), I=diag(1, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data [I2,I2]=0 pada matriks atas F2; susun koefisien basis atau kendala ideal untuk memperoleh koefisien komutator I2 dengan dirinya. 2) Hitung koefisien komutator I2 dengan dirinya dari data [I2,I2]=0 pada matriks atas F2 dengan substitusi eksak 1 − 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam sl2(F2), I=diag(1, 1) mempunyai trace 0 dan berkomutasi dengan semua matriks, sehingga pusat nonzero dan simplicity gagal. Pada masukan [I2,I2]=0 pada matriks atas F2, koefisien komutator I2 dengan dirinya dihitung 1 − 1 = 0. Latihan: I menjadi tracezero dan central dengan masukan [I2,I2]=0 pada matriks atas F2.</p>

  <h4>Batas Cakupan</h4>
  <p>Field F2 pada counterexample; theorem simplicity karakteristik nol tidak diterapkan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-13A, B30-13B, B30-13C; Pemakai: B30-17E; Orientasi: Untuk melanjutkan ke Dossier koefisien struktur sl2, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Char2 contrast; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; pembagian dengan dua hanya sah pada karakteristik bukan dua. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
  <details>
  <summary><h3>F. Dossier koefisien struktur sl2</h3></summary>
  <p><strong>Catatan:</strong> Untuk Dossier koefisien struktur sl2, periksa hal ini: Periksa karakteristik sebelum membagi relasi dengan 2. Data [h,e]=2e dalam tabel bracket sl2(Q) memberi koefisien e pada ad_h(e)=2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien e pada ad_h(e) untuk data [h,e]=2e dalam tabel bracket sl2(Q).</p>

  <h4>Poin bahasan</h4>
  <p>• menulis matrices ad_e, ad_f, ad_h; • memeriksa commutator operator; • mencocokkan bracket asal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ad_e, ad_f, ad_h dalam basis(e, f, h).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data [h,e]=2e dalam tabel braket sl2(Q); susun koefisien basis atau kendala ideal untuk memperoleh koefisien e pada ad_h(e). 2) Hitung koefisien e pada ad_h(e) dari data [h,e]=2e dalam tabel braket sl2(Q) dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam basis (e, f, h), ad_h=diag(2, −2, 0) dan kolom ad_e berturut-turut 0, h, −2e, sehingga [ad_e, ad_f]=ad_h dapat dihitung matriks. Pada masukan [h,e]=2e dalam tabel bracket sl2(Q), koefisien e pada ad_h(e) dihitung 2 × 1 = 2. Latihan: memeriksa commutator operator dengan masukan [h,e]=2e dalam tabel bracket sl2(Q).</p>

  <h4>Batas Cakupan</h4>
  <p>Field Q serta basis berurutan e, f, h; perubahan urutan basis mengubah semua matriks secara serentak.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-05E, B30-13A, B30-13B, B30-13C; Pemakai: —; Orientasi: Untuk melanjutkan ke Representasi Lie dasar, bawa hipotesis pembagian dengan dua hanya sah pada karakteristik bukan dua dari Dossier koefisien struktur sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: pembagian dengan dua hanya sah pada karakteristik bukan dua. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bab 1 (Basic Concepts).</p>

</details>
</details>
<details>
<summary><h2>Bab 14: Representasi Lie dasar</h2></summary>
  <p><strong>Catatan:</strong> Representasi Lie menjaga bracket, bukan multiplication associative generator. Definisi Bab: ρ:L→gl(V) linear denganρ[x, y]=ρxρy−ρyρx. Batas Bab: Ini berbeda dari group hom G→GL(V) Buku31.</p>

  <details>
  <summary><h3>A. Aksi pada vector</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Pada kasus ρ(h)=diag(1,−1), ρ(e)=E12 pada Q², koefisien E12 pada [ρh,ρe] bernilai 1 × 1 + 1 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien E12 pada [ρh,ρe] untuk data ρ(h)=diag(1,−1), ρ(e)=E12 pada Q².</p>

  <h4>Poin bahasan</h4>
  <p>• menulis x·v=ρ(x)v; • menurunkan [x, y]·v=x·(y·v)−y·(x·v); • memakai Jacobi L</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Representasi Lie adalah homomorfisme dari Lie algebra ke aljabar operator linear; aksi vektor harus mengubah braket menjadi komutator operator. Notasi lokal: ρ:L→End(V), x·v=ρx(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai ρ(h)=diag(1,−1), ρ(e)=E12 pada Q²; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh koefisien E12 pada [ρh,ρe]. 2) Hitung koefisien E12 pada [ρh,ρe] dari data ρ(h)=diag(1,−1), ρ(e)=E12 pada Q² dengan substitusi eksak 1 × 1 + 1 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Representation tidak harus mengirim setiap x ke invertible matrix. Pada masukan ρ(h)=diag(1,−1), ρ(e)=E12 pada Q², koefisien E12 pada [ρh,ρe] dihitung 1 × 1 + 1 × 1 = 2. Latihan: menurunkan [x, y]·v=x·(y·v)−y·(x·v) dengan masukan ρ(h)=diag(1,−1), ρ(e)=E12 pada Q².</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. representasi tidak mengharuskan setiap operator invertibel.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-14B, B30-14C, B30-14D, B30-14E; Orientasi: Untuk melanjutkan ke Representasi trivial, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari Aksi pada vector; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 × 1 + 1 × 1 = 2; data ρ(h)=diag(1,−1), ρ(e)=E12 pada Q² memberi koefisien E12 pada [ρh,ρe] tersebut. Karena itu, jangan abaikan bahwa representasi tidak mengharuskan setiap operator invertibel. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>B. Representasi trivial</h3></summary>
  <p><strong>Catatan:</strong> B30-14B — Representasi trivial: Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Data ρ(x)=0 pada ruang trivial Q² memberi jejak ρ(x)=0 × 2 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jejak ρ(x) untuk data ρ(x)=0 pada ruang trivial Q².</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim semua x ke operator0; • memeriksa relasi; • mengenali setiap subspace invariant</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ρx=0 pada V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai ρ(x)=0 pada ruang trivial Q²; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh jejak ρ(x). 2) Hitung jejak ρ(x) dari data ρ(x)=0 pada ruang trivial Q² dengan substitusi eksak 0 × 2 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dimension V tidak perlu0. Natural sl2 action pada Q² memberi e(0, 1)=(1, 0), f(1, 0)=(0, 1). Tidak ada common invariant line karena e, f menghubungkan kedua basis. Trivial action Q² berbeda:semua lines invariant dan kernel seluruh L. Pada masukan ρ(x)=0 pada ruang trivial Q², jejak ρ(x) dihitung 0 × 2 = 0. Latihan: memeriksa relasi dengan masukan ρ(x)=0 pada ruang trivial Q².</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Representasi trivial": kesimpulan dibatasi pada fokus mengirim semua x ke operator0;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-07E, B30-14A; Pemakai: B30-14E; Orientasi: Untuk melanjutkan ke Representasi natural sl2, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari Representasi trivial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; representasi tidak mengharuskan setiap operator invertibel. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>C. Representasi natural sl2</h3></summary>
  <p><strong>Catatan:</strong> Untuk Representasi natural sl2, periksa hal ini: Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Data e=E12, e(0,1)=(1,0) pada representasi natural memberi koefisien pertama e(0,1)=1 × 1 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien pertama e(0,1) untuk data e=E12, e(0,1)=(1,0) pada representasi natural.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai inclusion matrices2×2; • menguji tiga relasi; • menghitung e, f pada standard basis</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ρ:sl2↪M2(k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai e=E12, e(0,1)=(1,0) pada representasi natural; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh koefisien pertama e(0,1). 2) Hitung koefisien pertama e(0,1) dari data e=E12, e(0,1)=(1,0) pada representasi natural dengan substitusi eksak 1 × 1 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Natural2 dimensi faithful. Pada masukan e=E12, e(0,1)=(1,0) pada representasi natural, koefisien pertama e(0,1) dihitung 1 × 1 = 1. Latihan: menguji tiga relasi dengan masukan e=E12, e(0,1)=(1,0) pada representasi natural.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Representasi natural sl2": kesimpulan dibatasi pada fokus memakai inclusion matrices2×2;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-13D, B30-14A; Pemakai: B30-14E; Orientasi: Untuk melanjutkan ke One-dimensional Lie action, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari Representasi natural sl2; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: representasi tidak mengharuskan setiap operator invertibel. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>D. One-dimensional Lie action</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Pada kasus ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif, ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 bernilai 0 ÷ 2 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 untuk data ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif.</p>

  <h4>Poin bahasan</h4>
  <p>• commutator scalars nol; • action harus vanish pada [L, L]; • faktor melalui abelianization</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ρ:L→gl1(k)=k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena braket skalar komutatif; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh ρ(e) pada representasi satu dimensi sl2 setelah membagi 2. 2) Hitung ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 dari data ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena braket skalar komutatif dengan substitusi eksak 0 ÷ 2 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sl2 hanya punya one-dimensional trivial representation. Pada masukan ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif, ρ(e) pada representasi satu dimensi sl2 setelah membagi 2 dihitung 0 ÷ 2 = 0. Latihan: action harus vanish pada [L, L] dengan masukan ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "One-dimensional Lie action": kesimpulan dibatasi pada fokus commutator scalars nol;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-09E, B30-14A; Pemakai: B30-14E; Orientasi: Untuk melanjutkan ke Intertwiner Lie, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari One-dimensional Lie action; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pembagi 2 tidak nol; dari data ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif, perhitungan 0 ÷ 2 = 0 menguji ρ(e) pada representasi satu dimensi sl2 setelah membagi 2. Karena itu, jangan abaikan bahwa representasi tidak mengharuskan setiap operator invertibel. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>E. Intertwiner Lie</h3></summary>
  <p><strong>Catatan:</strong> B30-14E — Intertwiner Lie: Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan. Data T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 memberi dimensi ruang peta linear yang menghormati aksi sl2 pada Q²=4 − 3 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ruang peta linear yang menghormati aksi sl2 pada Q² untuk data T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3.</p>

  <h4>Poin bahasan</h4>
  <p>• mensyaratkan Tρx=σxT; • kernel/image invariant; • menyusun linear equations</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: T:V→W intertwiner Lie.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh dimensi ruang peta linear yang menghormati aksi sl2 pada Q². 2) Hitung dimensi ruang peta linear yang menghormati aksi sl2 pada Q² dari data T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 dengan substitusi eksak 4 − 3 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Scalar identity intertwines setiap representation dengan dirinya. Pada masukan T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3, dimensi ruang peta linear yang menghormati aksi sl2 pada Q² dihitung 4 − 3 = 1. Latihan: kernel/image invariant dengan masukan T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Intertwiner Lie": kesimpulan dibatasi pada fokus mensyaratkan Tρx=σxT;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-14A, B30-14B, B30-14C, B30-14D; Pemakai: —; Orientasi: Untuk melanjutkan ke Subrepresentasi, quotient dan dual Lie, bawa hipotesis representasi tidak mengharuskan setiap operator invertibel dari Intertwiner Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; representasi tidak mengharuskan setiap operator invertibel. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 15: Subrepresentasi, quotient dan dual Lie</h2></summary>
  <p><strong>Catatan:</strong> Invariance dan tanda minus memastikan dual menjaga bracket. Definisi Bab: W invariant bilaρ(L)W⊆W; ρ*(x)φ=−φ∘ρ(x). Batas Bab: Dual memakai minus, bukan group inverse per elemen x.</p>

  <details>
  <summary><h3>A. Subrepresentation invariant</h3></summary>
  <p><strong>Catatan:</strong> Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Pada kasus [f,e]=−h, W=Qe pada modul adjoint sl2, koefisien h yang keluar dari W bernilai −1 × 1 = -1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien h yang keluar dari W untuk data [f,e]=−h, W=Qe pada modul adjoint sl2.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji generator L pada basis W; • memakai linearity untuk semua L; • membatasi aksi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subrepresentasi adalah subruang invariant terhadap semua operator aksi; invariansi diperlukan agar aksi pada hasil bagi terdefinisi. Notasi lokal: W invariant subspace V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan [f,e]=−h, W=Qe pada modul adjoint sl2; periksa penutupan atau hasil bagi dengan basis, lalu hitung koefisien h yang keluar dari W. 2) Hitung koefisien h yang keluar dari W dari data [f,e]=−h, W=Qe pada modul adjoint sl2 dengan substitusi eksak −1 × 1 = -1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Qe di adjoint sl2 tidak invariant terhadap f. Pada masukan [f,e]=−h, W=Qe pada modul adjoint sl2, koefisien h yang keluar dari W dihitung −1 × 1 = -1. Latihan: memakai linearity untuk semua L dengan masukan [f,e]=−h, W=Qe pada modul adjoint sl2.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. aksi koset memerlukan subruang invariant.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-15B, B30-15C, B30-15D, B30-15E; Orientasi: Untuk melanjutkan ke Quotient representation, bawa hipotesis aksi koset memerlukan subruang invariant dari Subrepresentation invariant; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [f,e]=−h, W=Qe pada modul adjoint sl2; −1 × 1 = -1 memeriksa koefisien h yang keluar dari W. Karena itu, jangan abaikan bahwa aksi koset memerlukan subruang invariant. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>B. Quotient representation</h3></summary>
  <p><strong>Catatan:</strong> B30-15B — Quotient representation: Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Data H/Qz dengan kelas x+Qz,y+Qz memberi dimensi representasi hasil bagi H/Qz=3 − 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi representasi hasil bagi H/Qz untuk data H/Qz dengan kelas x+Qz,y+Qz.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan x·(v+W)=xv+W; • memakai invariance W; • menurunkan identity commutator</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: q:V→V/W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan H/Qz dengan kelas x+Qz,y+Qz; periksa penutupan atau hasil bagi dengan basis, lalu hitung dimensi representasi hasil bagi H/Qz. 2) Hitung dimensi representasi hasil bagi H/Qz dari data H/Qz dengan kelas x+Qz,y+Qz dengan substitusi eksak 3 − 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa invariance formula quotient ambigu. Untuk Lie line Qx, ambilρx=[[0, 1], [0, 0]]. Span e1 invariant, namun invariant complement tidak ada karena eigenspace hanya ke1. Dual matrix−ρxᵀ=[[0, 0], [−1, 0]] memenuhi sign convention. Pada masukan H/Qz dengan kelas x+Qz,y+Qz, dimensi representasi hasil bagi H/Qz dihitung 3 − 1 = 2. Latihan: memakai invariance W dengan masukan H/Qz dengan kelas x+Qz,y+Qz.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Quotient representation": kesimpulan dibatasi pada fokus mendefinisikan x·(v+W)=xv+W;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-15A; Pemakai: B30-15D, B30-15E; Orientasi: Untuk melanjutkan ke Direct sum Lie action, bawa hipotesis aksi koset memerlukan subruang invariant dari Quotient representation; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; aksi koset memerlukan subruang invariant. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>C. Direct sum Lie action</h3></summary>
  <p><strong>Catatan:</strong> Untuk Direct sum Lie action, periksa hal ini: Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Data Q trivial ⊕ Q² natural sl2 memberi dimensi representasi jumlah langsung=1 + 2 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi representasi jumlah langsung untuk data Q trivial ⊕ Q² natural sl2.</p>

  <h4>Poin bahasan</h4>
  <p>• membuat block diagonal matrices; • bracket bekerja per block; • memeriksa invariant summands</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ρ⊕σ pada V⊕W.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan Q trivial ⊕ Q² natural sl2; periksa penutupan atau hasil bagi dengan basis, lalu hitung dimensi representasi jumlah langsung. 2) Hitung dimensi representasi jumlah langsung dari data Q trivial ⊕ Q² natural sl2 dengan substitusi eksak 1 + 2 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trivial line⊕natural sl2 berdimensi3. Pada masukan Q trivial ⊕ Q² natural sl2, dimensi representasi jumlah langsung dihitung 1 + 2 = 3. Latihan: bracket bekerja per block dengan masukan Q trivial ⊕ Q² natural sl2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Direct sum Lie action": kesimpulan dibatasi pada fokus membuat block diagonal matrices;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-15A; Pemakai: B30-15E; Orientasi: Untuk melanjutkan ke Tanda dual Lie, bawa hipotesis aksi koset memerlukan subruang invariant dari Direct sum Lie action; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: aksi koset memerlukan subruang invariant. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>D. Tanda dual Lie</h3></summary>
  <p><strong>Catatan:</strong> Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Pada kasus ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1), koefisien φ1 pada aksi dual hφ1 bernilai −1 × 1 = -1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien φ1 pada aksi dual hφ1 untuk data ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1).</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung commutator dua negative transposes; • memperoleh −ρ([x, y])ᵀ; • membuktikan hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ρ*(x)φ=−φ∘ρ(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1); periksa penutupan atau hasil bagi dengan basis, lalu hitung koefisien φ1 pada aksi dual hφ1. 2) Hitung koefisien φ1 pada aksi dual hφ1 dari data ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1) dengan substitusi eksak −1 × 1 = -1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa minus, transpose membalik commutator. Pada masukan ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1), koefisien φ1 pada aksi dual hφ1 dihitung −1 × 1 = -1. Latihan: memperoleh −ρ([x, y])ᵀ dengan masukan ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Tanda dual Lie": kesimpulan dibatasi pada fokus menghitung commutator dua negative transposes;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-15A, B30-15B; Pemakai: —; Orientasi: Untuk melanjutkan ke Irreducible dan indecomposable, bawa hipotesis aksi koset memerlukan subruang invariant dari Tanda dual Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1); −1 × 1 = -1 memeriksa koefisien φ1 pada aksi dual hφ1. Karena itu, jangan abaikan bahwa aksi koset memerlukan subruang invariant. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>E. Irreducible dan indecomposable</h3></summary>
  <p><strong>Catatan:</strong> B30-15E — Irreducible dan indecomposable: Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor. Data ρ(x)=J2=[[0,1],[0,0]] pada L=Qx memberi dimensi subruang invariant span(e1)=peringkat([[1],[0]]) = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi subruang invariant span(e1) untuk data ρ(x)=J2=[[0,1],[0,0]] pada L=Qx.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan irreducible sebagai tiada proper nonzero invariant subspace; • mendefinisikan indecomposable sebagai tiada invariant direct-sum splitting; • memberi Jordan action satu-dimensional L yang indecomposable reducible</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: L=kx, ρx=J2 satu Jordan block.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan ρ(x)=J2=[[0,1],[0,0]] pada L=Qx; periksa penutupan atau hasil bagi dengan basis, lalu hitung dimensi subruang invarian ruang yang direntang oleh e1. 2) Hitung dimensi subruang invarian ruang yang direntang oleh e1 dari data ρ(x)=J2=[[0,1],[0,0]] pada L=Qx dengan substitusi eksak peringkat([[1],[0]]) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu operator Jordan2 memberi indecomposable tetapi reducible. Pada masukan ρ(x)=J2=[[0,1],[0,0]] pada L=Qx, dimensi subruang invariant span(e1) dihitung peringkat([[1],[0]]) = 1. Latihan: mendefinisikan indecomposable sebagai tiada invariant direct-sum splitting dengan masukan ρ(x)=J2=[[0,1],[0,0]] pada L=Qx.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Irreducible dan indecomposable": kesimpulan dibatasi pada fokus mendefinisikan irreducible sebagai tiada proper nonzero invariant subspace;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-15A, B30-15B, B30-15C; Pemakai: B31-07E; Orientasi: Untuk melanjutkan ke Tensor dan Hom representasi Lie, bawa hipotesis aksi koset memerlukan subruang invariant dari Irreducible dan indecomposable; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; aksi koset memerlukan subruang invariant. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 16: Tensor dan Hom representasi Lie</h2></summary>
  <p><strong>Catatan:</strong> Aksi tensor adalah sum, berbeda dari product pada grup. Definisi Bab: ρ_(V⊗W)(x)=ρV(x)⊗I+I⊗ρW(x); Hom action x·T=σxT−Tρx. Batas Bab: Tensor algebra Buku29 sebagai bekal, tidak dibangun ulang.</p>

  <details>
  <summary><h3>A. Diagonal tensor Lie</h3></summary>
  <p><strong>Catatan:</strong> Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Pada kasus T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1, eigenvalue tensor diagonal pada e1⊗e1 bernilai 1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan eigenvalue tensor diagonal pada e1⊗e1 untuk data T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1.</p>

  <h4>Poin bahasan</h4>
  <p>• menerapkan x pada v⊗w di dua slots; • memeriksa bilinear descent; • menulis operator sum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksi Lie diagonal pada tensor murni menjumlahkan aksi di setiap faktor; aturan ini berbeda dari perkalian aksi yang dipakai representasi grup. Notasi lokal: Tx=ρVx⊗I+I⊗ρWx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh eigenvalue tensor diagonal pada e1⊗e1. 2) Hitung eigenvalue tensor diagonal pada e1⊗e1 dari data T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1 dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk h natural sl2, eigenvalues tensor adalah 2, 0, 0, −2. Pada masukan T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1, eigenvalue tensor diagonal pada e1⊗e1 dihitung 1 + 1 = 2. Latihan: memeriksa bilinear descent dengan masukan T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. aksi tensor Lie adalah jumlah operator pada faktor.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: Untuk melanjutkan ke Bracket tensor action, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Diagonal tensor Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 1 + 1 = 2; data T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1 memberi eigenvalue tensor diagonal pada e1⊗e1 tersebut. Karena itu, jangan abaikan bahwa aksi tensor Lie adalah jumlah operator pada faktor. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>B. Bracket tensor action</h3></summary>
  <p><strong>Catatan:</strong> B30-16B — Bracket tensor action: Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Data [T_h,T_e]=T_[h,e], [h,e]=2e memberi koefisien T_e pada bracket operator tensor=2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien T_e pada bracket operator tensor untuk data [T_h,T_e]=T_[h,e], [h,e]=2e.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan commutator sums; • cross terms commute; • mendapat aksi[x, y]</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Tx pada tensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada [T_h,T_e]=T_[h,e], [h,e]=2e; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh koefisien T_e pada braket operator tensor. 2) Hitung koefisien T_e pada braket operator tensor dari data [T_h,T_e]=T_[h,e], [h,e]=2e dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bukan ρx⊗σx yang linear dalam x. Pada natural sl2, h=diag(1, −1). Aksi h di Q²⊗Q² mempunyai weights2, 0, 0, −2, sebagai sum weights faktor. Formula product h⊗h justru weights1, −1, −1, 1 dan tidak linear dalam h. Pada masukan [T_h,T_e]=T_[h,e], [h,e]=2e, koefisien T_e pada bracket operator tensor dihitung 2 × 1 = 2. Latihan: cross terms commute dengan masukan [T_h,T_e]=T_[h,e], [h,e]=2e.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Bracket tensor action": kesimpulan dibatasi pada fokus mengembangkan commutator sums;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-16A; Pemakai: B30-16C, B30-16D, B30-16E; Orientasi: Untuk melanjutkan ke Hom sebagai dual tensor, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Bracket tensor action; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; aksi tensor Lie adalah jumlah operator pada faktor. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>C. Hom sebagai dual tensor</h3></summary>
  <p><strong>Catatan:</strong> Untuk Hom sebagai dual tensor, periksa hal ini: Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Data T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 memberi dimensi Hom_sl2(Q²,Q²) dari sistem komutator=4 − 3 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi Hom_sl2(Q²,Q²) dari sistem komutator untuk data T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai V*⊗W≅Hom; • menurunkan σxT−Tρx; • memeriksa invariant maps</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: x·A=σxA−Aρx pada Hom(V, W).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh dimensi Hom_sl2(Q²,Q²) dari sistem komutator. 2) Hitung dimensi Hom_sl2(Q²,Q²) dari sistem komutator dari data T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3 dengan substitusi eksak 4 − 3 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hom invariants tepat intertwiners Lie. Pada masukan T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3, dimensi Hom_sl2(Q²,Q²) dari sistem komutator dihitung 4 − 3 = 1. Latihan: menurunkan σxT−Tρx dengan masukan T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Hom sebagai dual tensor": kesimpulan dibatasi pada fokus memakai V*⊗W≅Hom;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-08B, B30-16A, B30-16B; Pemakai: B30-16E; Orientasi: Untuk melanjutkan ke Symmetric dan exterior invariant, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Hom sebagai dual tensor; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: aksi tensor Lie adalah jumlah operator pada faktor. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>D. Symmetric dan exterior invariant</h3></summary>
  <p><strong>Catatan:</strong> Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Pada kasus Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2, aksi h pada e1∧e2 ketika tr(h)=0 bernilai 1 − 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan aksi h pada e1∧e2 ketika tr(h)=0 untuk data Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2.</p>

  <h4>Poin bahasan</h4>
  <p>• aksi tensor menjaga commutation dan square ideal; • turun ke S^rV dan Λ^rV; • menghitung degree</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Tr aksi induced pada quotient symmetric/exterior.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh aksi h pada e1∧e2 ketika tr(h)=0. 2) Hitung aksi h pada e1∧e2 ketika tr(h)=0 dari data Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2 dengan substitusi eksak 1 − 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Λ² natural sl2 trivial karena trace0. Pada masukan Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2, aksi h pada e1∧e2 ketika tr(h)=0 dihitung 1 − 1 = 0. Latihan: turun ke S^rV dan Λ^rV dengan masukan Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Symmetric dan exterior invariant": kesimpulan dibatasi pada fokus aksi tensor menjaga commutation dan square ideal;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B29-13D, B30-16A, B30-16B; Pemakai: B30-17A; Orientasi: Untuk melanjutkan ke Perbedaan tensor group, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Symmetric dan exterior invariant; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Pertahankan suku pengurang pada 1 − 1 = 0; substitusi Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2 memberi aksi h pada e1∧e2 ketika tr(h)=0 tersebut. Karena itu, jangan abaikan bahwa aksi tensor Lie adalah jumlah operator pada faktor. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>E. Perbedaan tensor group</h3></summary>
  <p><strong>Catatan:</strong> B30-16E — Perbedaan tensor group: Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor. Data h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1 memberi eigenvalue jumlah aksi dua slot=1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan eigenvalue jumlah aksi dua slot untuk data h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan ρ(g)⊗σ(g) dengan sum operator Lie; • menguji identity dan linearity; • menulis pemilik bab</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Group tensor product vs Lie tensor sum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh eigenvalue jumlah aksi dua slot. 2) Hitung eigenvalue jumlah aksi dua slot dari data h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1 dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak menurunkan Lie group lewat differentiating di buku ini. Pada masukan h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1, eigenvalue jumlah aksi dua slot dihitung 1 + 1 = 2. Latihan: menguji identity dan linearity dengan masukan h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Perbedaan tensor group": kesimpulan dibatasi pada fokus membandingkan ρ(g)⊗σ(g) dengan sum operator Lie;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-16A, B30-16B, B30-16C; Pemakai: —; Orientasi: Untuk melanjutkan ke Model polynomial sl2, bawa hipotesis aksi tensor Lie adalah jumlah operator pada faktor dari Perbedaan tensor group; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; aksi tensor Lie adalah jumlah operator pada faktor. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 17: Model polynomial sl2</h2></summary>
  <p><strong>Catatan:</strong> Formal partial derivative menghasilkan keluarga representasi irreducible yang dibuktikan langsung. Definisi Bab: k=C, m≥0, Pm homogeneous degree m pada x, y; e=x∂y, f=y∂x, h=x∂x−y∂y. Batas Bab: Formal derivative aljabar; tanpa integrasi ke Lie group atau classification semua irreps.</p>

  <details>
  <summary><h3>A. Formal derivations polynomial</h3></summary>
  <p><strong>Catatan:</strong> Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Pada kasus e=x∂y, f=y∂x pada x²y, koefisien xy² pada f(x²y) bernilai 2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien xy² pada f(x²y) untuk data e=x∂y, f=y∂x pada x²y.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan ∂x(x^ay^b)=a x^(a−1)y^b; • membuktikan Leibniz pada monomials; • memperluas linear</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada P_m, operator diferensial formal memberi aksi sl2 pada monomial; bobot dan koefisien raising-lowering ditentukan oleh pangkat. Notasi lokal: ∂x(x^ay^b)=a x^(a−1)y^b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan e=x∂y, f=y∂x, dan h pada monomial di e=x∂y, f=y∂x pada x²y; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk koefisien xy² pada f(x²y). 2) Hitung koefisien xy² pada f(x²y) dari data e=x∂y, f=y∂x pada x²y dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada monomial x²y, operator e=x∂y memberi x³ sedangkan f=y∂x memberi 2xy²; keduanya menjaga derajat total 3. Pada masukan e=x∂y, f=y∂x pada x²y, koefisien xy² pada f(x²y) dihitung 2 × 1 = 2. Latihan: membuktikan Leibniz pada monomials dengan masukan e=x∂y, f=y∂x pada x²y.</p>

  <h4>Batas Cakupan</h4>
  <p>Koefisien kompleks dan eksponen bilangan bulat tidak negatif; tidak memakai limit analitik. rumus bobot memakai basis monomial dan koefisien persis.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-16D; Pemakai: B30-17B, B30-17C, B30-17D; Orientasi: Untuk melanjutkan ke Basis weights, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Formal derivations polynomial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada e=x∂y, f=y∂x pada x²y; 2 × 1 = 2 memeriksa koefisien xy² pada f(x²y). Karena itu, jangan abaikan bahwa rumus bobot memakai basis monomial dan koefisien persis. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>B. Basis weights</h3></summary>
  <p><strong>Catatan:</strong> B30-17B — Basis weights: Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Data v2=x y² dalam P3, h(v_i)=(3−2i)v_i memberi bobot h pada v2=3 − 2 × 2 = -1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bobot h pada v2 untuk data v2=x y² dalam P3, h(v_i)=(3−2i)v_i.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai vi=x^(m−i)y^i; • menghitung hvi=(m−2i)vi; • membedakan m+1 eigenvalues</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: vi=x^(m−i)y^i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan e=x∂y, f=y∂x, dan h pada monomial di v2=x y² dalam P3, h(v_i)=(3−2i)v_i; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk bobot h pada v2. 2) Hitung bobot h pada v2 dari data v2=x y² dalam P3, h(v_i)=(3−2i)v_i dengan substitusi eksak 3 − 2 × 2 = -1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P3 dengan vi=x^(3−i)y^i, hvi=(3−2i)vi sehingga bobot berturut-turut 3, 1, −1, −3. Pada masukan v2=x y² dalam P3, h(v_i)=(3−2i)v_i, bobot h pada v2 dihitung 3 − 2 × 2 = -1. Latihan: menghitung hvi=(m−2i)vi dengan masukan v2=x y² dalam P3, h(v_i)=(3−2i)v_i.</p>

  <h4>Batas Cakupan</h4>
  <p>Field C, m bilangan bulat tidak negatif; perbedaan bobot dapat gagal setelah reduksi karakteristik.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-17A; Pemakai: B30-17C, B30-17D, B30-17E; Orientasi: Untuk melanjutkan ke Raising dan lowering, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Basis weights; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; rumus bobot memakai basis monomial dan koefisien persis. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>C. Raising dan lowering</h3></summary>
  <p><strong>Catatan:</strong> Untuk Raising dan lowering, periksa hal ini: Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Data e(v2)=2v1 dan f(v1)=2v2 pada P3 memberi koefisien v1 pada e(v2)=2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien v1 pada e(v2) untuk data e(v2)=2v1 dan f(v1)=2v2 pada P3.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung evi=i v_(i−1); • fvi=(m−i)v_(i+1); • memberi zero pada endpoints</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: e=x∂y, f=y∂x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan e=x∂y, f=y∂x, dan h pada monomial di e(v2)=2v1 dan f(v1)=2v2 pada P3; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk koefisien v1 pada e(v2). 2) Hitung koefisien v1 pada e(v2) dari data e(v2)=2v1 dan f(v1)=2v2 pada P3 dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P3, e(v₂)=2v₁ dan f(v₁)=2v₂, sedangkan e(v₀)=0 serta f(v₃)=0 pada dua ujung rantai. Pada masukan e(v2)=2v1 dan f(v1)=2v2 pada P3, koefisien v1 pada e(v2) dihitung 2 × 1 = 2. Latihan: fvi=(m−i)v_(i+1) dengan masukan e(v2)=2v1 dan f(v1)=2v2 pada P3.</p>

  <h4>Batas Cakupan</h4>
  <p>m≥0 dan koefisien di C; iterasi antar bobot interior memakai koefisien nonzero.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-17A, B30-17B; Pemakai: B30-17D, B30-17E; Orientasi: Untuk melanjutkan ke Relasi operator polynomial, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Raising dan lowering; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: rumus bobot memakai basis monomial dan koefisien persis. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>D. Relasi operator polynomial</h3></summary>
  <p><strong>Catatan:</strong> Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Pada kasus [H,E]=2E pada P1, koefisien E pada komutator operator bernilai 2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien E pada komutator operator untuk data [H,E]=2E pada P1.</p>

  <h4>Poin bahasan</h4>
  <p>• memasukkan tiga formulas pada vi; • memperoleh [h, e]=2e, [h, f]=−2f, [e, f]=h; • menutup Pm</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: E, F, H matrices basis vi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan e=x∂y, f=y∂x, dan h pada monomial di [H,E]=2E pada P1; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk koefisien E pada komutator operator. 2) Hitung koefisien E pada komutator operator dari data [H,E]=2E pada P1 dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P1, matriks E=[[0, 1], [0, 0]], F=[[0, 0], [1, 0]], H=diag(1, −1) memenuhi EF−FE=H. Pada masukan [H,E]=2E pada P1, koefisien E pada komutator operator dihitung 2 × 1 = 2. Latihan: memperoleh [h, e]=2e, [h, f]=−2f, [e, f]=h dengan masukan [H,E]=2E pada P1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang Pm kompleks berdimensi m+1; urutan basis vi tetap saat matriks dikalikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-17A, B30-17B, B30-17C; Pemakai: B30-17E; Orientasi: Untuk melanjutkan ke Irreducibility Pm, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Relasi operator polynomial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada [H,E]=2E pada P1; 2 × 1 = 2 memeriksa koefisien E pada komutator operator. Karena itu, jangan abaikan bahwa rumus bobot memakai basis monomial dan koefisien persis. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>E. Irreducibility Pm</h3></summary>
  <p><strong>Catatan:</strong> B30-17E — Irreducibility Pm: Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang. Data H(v0)=2v0 pada P2, p0=H(H+2I)/8 memberi nilai p0 pada v0=2 × (2 + 2 × 1) ÷ 8 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai p0 pada v0 untuk data H(v0)=2v0 pada P2, p0=H(H+2I)/8.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai polynomial projection h untuk mengambil weight dari invariant subspace; • iterasi e/f dengan coefficients nonzero; • mendapat seluruh basis</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: W⊆Pm nonzero invariant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan H(v0)=2v0 pada polinomial P2 untuk menerapkan p0=H(H+2I)/8; substitusikan nilai eigen berulang dan hitung koefisien v0 bagi nilai p0 pada v0. 2) Hitung nilai p0 pada v0 dari data H(v0)=2v0 pada P2, p0=H(H+2I)/8 dengan substitusi eksak 2 × (2 + 2 × 1) ÷ 8 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk P2, polinomial proyeksi (H(H+2I))/8 mengambil komponen v₀ dari v₀+v₁+v₂, lalu Fv₀=2v₁ dan F²v₀=2v₂. Pada masukan H(v0)=2v0 pada P2, p0=H(H+2I)/8, nilai p0 pada v0 dihitung 2 × (2 + 2 × 1) ÷ 8 = 1. Latihan: iterasi e/f dengan coefficients nonzero dengan masukan H(v0)=2v0 pada P2, p0=H(H+2I)/8.</p>

  <h4>Batas Cakupan</h4>
  <p>m≥0 dan field C; argumen proyeksi memerlukan bobot berbeda serta koefisien interior yang tidak lenyap.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-13E, B30-17B, B30-17C, B30-17D; Pemakai: —; Orientasi: Untuk melanjutkan ke Ekstensi sentral elementer, bawa hipotesis rumus bobot memakai basis monomial dan koefisien persis dari Irreducibility Pm; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; rumus bobot memakai basis monomial dan koefisien persis. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 18: Ekstensi sentral elementer</h2></summary>
  <p><strong>Catatan:</strong> Cocycle condition diturunkan dari Jacobi, bukan diasumsikan teori kohomologi umum. Definisi Bab: ψ:L×L→k alternating; Lψ=L⊕kz, [(x, a), (y, b)]=([x, y], ψ(x, y)). Batas Bab: Tidak membangun H² atau classification ekstensi Lie.</p>

  <details>
  <summary><h3>A. Condition Jacobi central</h3></summary>
  <p><strong>Catatan:</strong> Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Pada kasus L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral, suku pusat Jacobi pada basis u,v,w bernilai 0 + 0 + 0 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan suku pusat Jacobi pada basis u,v,w untuk data L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung central component cyclic sum; • memperolehψ([x, y], z)+ψ([y, z], x)+ψ([z, x], y)=0; • memeriksa other component</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekstensi sentral menambahkan kernel satu dimensi yang commute dengan seluruh aljabar; komponen ψ menentukan bracket campuran dan harus memenuhi Jacobi. Notasi lokal: Lψ=L⊕kz, ψ alternating.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi ψ dan braket dasar pada L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan suku pusat Jacobi pada basis u,v,w. 2) Hitung suku pusat Jacobi pada basis u,v,w dari data L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral dengan substitusi eksak 0 + 0 + 0 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada L abelian setiap alternating ψ memenuhi condition. Pada masukan L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral, suku pusat Jacobi pada basis u,v,w dihitung 0 + 0 + 0 = 0. Latihan: memperolehψ([x, y], z)+ψ([y, z], x)+ψ([z, x], y)=0 dengan masukan L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. identitas Jacobi pusat harus diperiksa pada ψ.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: Untuk melanjutkan ke Center extension, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Condition Jacobi central; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Jumlahkan kontribusi pada 0 + 0 + 0 = 0; data L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral memberi suku pusat Jacobi pada basis u,v,w tersebut. Karena itu, jangan abaikan bahwa identitas Jacobi pusat harus diperiksa pada ψ. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>B. Center extension</h3></summary>
  <p><strong>Catatan:</strong> B30-18B — Center extension: Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Data p:H→Q², ker p=Qz sentral pada Heisenberg memberi dimensi garis inti sentral=3 − 2 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi garis inti sentral untuk data p:H→Q², ker p=Qz sentral pada Heisenberg.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan appended z commute dengan semua; • projection ke L hom onto; • kernel central line</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: p:Lψ→L, z=(0, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi ψ dan braket dasar pada p:H→Q², ker p=Qz sentral pada Heisenberg; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan dimensi garis inti sentral. 2) Hitung dimensi garis inti sentral dari data p:H→Q², ker p=Qz sentral pada Heisenberg dengan substitusi eksak 3 − 2 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Center total bisa lebih besar dari kernel. Pada masukan p:H→Q², ker p=Qz sentral pada Heisenberg, dimensi garis inti sentral dihitung 3 − 2 = 1. Latihan: projection ke L hom onto dengan masukan p:H→Q², ker p=Qz sentral pada Heisenberg.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Center extension": kesimpulan dibatasi pada fokus membuktikan appended z commute dengan semua;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-11D, B30-18A; Pemakai: B30-18C, B30-18D, B30-18E; Orientasi: Untuk melanjutkan ke Heisenberg dari extension, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Center extension; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; identitas Jacobi pusat harus diperiksa pada ψ. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>C. Heisenberg dari extension</h3></summary>
  <p><strong>Catatan:</strong> Untuk Heisenberg dari extension, periksa hal ini: Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Data ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc memberi nilai cocycle pada pasangan basis=1 × 1 − 0 × 0 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai cocycle pada pasangan basis untuk data ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai L=k² abelian, ψ((a, b), (c, d))=ad−bc; • memilih lifted basis; • mendapat [x, y]=z</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: L=k² abelian, ψ((a, b), (c, d))=ad−bc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi ψ dan braket dasar pada ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan nilai cocycle pada pasangan basis. 2) Hitung nilai cocycle pada pasangan basis dari data ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc dengan substitusi eksak 1 × 1 − 0 × 0 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cocycle nonzero menghasilkan nonabelian H. Pada abelian Q², ψ((a, b), (c, d))=ad−bc otomatis cocycle. Lifts x, y memberi [x, y]=z dan brackets dengan z nol, sehingga extension H. Karena quotient abelian dan ψ≠0, tidak ada Lie section. Pada masukan ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc, nilai cocycle pada pasangan basis dihitung 1 × 1 − 0 × 0 = 1. Latihan: memilih lifted basis dengan masukan ψ((1,0), (0,1))=1 dengan ψ((a,b), (c,d))=ad−bc.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Heisenberg dari extension": kesimpulan dibatasi pada fokus memakai L=k² abelian, ψ((a, b), (c, d))=ad−bc;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-01D, B30-18A, B30-18B; Pemakai: B30-18E; Orientasi: Untuk melanjutkan ke Ganti splitting, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Heisenberg dari extension; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: identitas Jacobi pusat harus diperiksa pada ψ. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>D. Ganti splitting</h3></summary>
  <p><strong>Catatan:</strong> Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Pada kasus L=Q² abelian, T(x,a)=(x,a+λx), λ([x,y]) ketika bracket basis nol bernilai 0 × 1 = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan λ([x,y]) ketika bracket basis nol untuk data L=Q² abelian, T(x,a)=(x,a+λx).</p>

  <h4>Poin bahasan</h4>
  <p>• memakai linear λ:L→k dan T(x, a)=(x, a+λx); • membandingkan brackets; • memperolehψ′−ψ=λ([x, y]) untuk T:Lψ→Lψ′</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: T(x, a)=(x, a+λx).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi ψ dan braket dasar pada L=Q² abelian, T(x,a)=(x,a+λx); hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan λ([x,y]) ketika braket basis nol. 2) Hitung λ([x,y]) ketika braket basis nol dari data L=Q² abelian, T(x,a)=(x,a+λx) dengan substitusi eksak 0 × 1 = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada abelian base perubahan splitting tidak menghapus ψ nonzero. Pada masukan L=Q² abelian, T(x,a)=(x,a+λx), λ([x,y]) ketika bracket basis nol dihitung 0 × 1 = 0. Latihan: membandingkan brackets dengan masukan L=Q² abelian, T(x,a)=(x,a+λx).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Ganti splitting": kesimpulan dibatasi pada fokus memakai linear λ:L→k dan T(x, a)=(x, a+λx);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-18A, B30-18B; Pemakai: B30-18E; Orientasi: Untuk melanjutkan ke Split extension trivial, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Ganti splitting; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada L=Q² abelian, T(x,a)=(x,a+λx); 0 × 1 = 0 memeriksa λ([x,y]) ketika bracket basis nol. Karena itu, jangan abaikan bahwa identitas Jacobi pusat harus diperiksa pada ψ. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>E. Split extension trivial</h3></summary>
  <p><strong>Catatan:</strong> B30-18E — Split extension trivial: Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan. Data ψ=0, L=Q² dan pusat tambahan Qz memberi dimensi ekstensi langsung L⊕Qz=2 + 1 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi ekstensi langsung L⊕Qz untuk data ψ=0, L=Q² dan pusat tambahan Qz.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih ψ=0; • menunjukkan direct sum Lie; • membedakan existence linear section dan Lie section</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: ψ=0 dan section s(x)=(x, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi ψ dan braket dasar pada ψ=0, L=Q² dan pusat tambahan Qz; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan dimensi ekstensi langsung L⊕Qz. 2) Hitung dimensi ekstensi langsung L⊕Qz dari data ψ=0, L=Q² dan pusat tambahan Qz dengan substitusi eksak 2 + 1 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap vector-space sequence split, tetapi Heisenberg tidak split sebagai Lie extension abelian base. Pada masukan ψ=0, L=Q² dan pusat tambahan Qz, dimensi ekstensi langsung L⊕Qz dihitung 2 + 1 = 3. Latihan: menunjukkan direct sum Lie dengan masukan ψ=0, L=Q² dan pusat tambahan Qz.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Split extension trivial": kesimpulan dibatasi pada fokus memilih ψ=0;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-18A, B30-18B, B30-18C, B30-18D; Pemakai: —; Orientasi: Untuk melanjutkan ke Dossier Lie dan pemilik hasil, bawa hipotesis identitas Jacobi pusat harus diperiksa pada ψ dari Split extension trivial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; identitas Jacobi pusat harus diperiksa pada ψ. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
</details>
<details>
<summary><h2>Bab 19: Dossier Lie dan pemilik hasil</h2></summary>
  <p><strong>Catatan:</strong> Sertifikat harus mencakup bracket, Jacobi, map dan batas field. Definisi Bab: k=Q atau C untuk dossier; structure constants, ideals dan representations dinyatakan eksplisit. Batas Bab: Tanpa Engel theorem, Lie theorem, PBW, Killing classification atau Lie manifold.</p>

  <details>
  <summary><h3>A. Dossier tiga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Pada kasus H dengan [x,y]=z sentral dan basis x,y,z, dimensi Z(H)=Qz bernilai peringkat([[1]]) = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi Z(H)=Qz untuk data H dengan [x,y]=z sentral dan basis x,y,z.</p>

  <h4>Poin bahasan</h4>
  <p>• mulai tabel Heisenberg; • validasi axioms; • hitung center dan quotient</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dossier Lie adalah sertifikat terbatas yang merangkum bracket, peta, dan hipotesis satu contoh; sertifikat tidak memperluas klaim ke semua medan. Notasi lokal: H basis x, y, z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca hanya data tersurat pada H dengan [x,y]=z sentral dan basis x,y,z, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai dimensi Z(H)=Qz. 2) Hitung dimensi Z(H)=Qz dari data H dengan [x,y]=z sentral dan basis x,y,z dengan substitusi eksak peringkat([[1]]) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beri certificate class2 dan abelianization dimension 2. Untuk H, derived dimensions3, 1, 0 dan lower central dimensions3, 1, 0 cocok, sedangkan Borel2 memberi 2, 1, 0 versus 2, 1, 1, … . Dossier perlu kedua series agar solvability tidak disalahartikan sebagai nilpotency. Pada masukan H dengan [x,y]=z sentral dan basis x,y,z, dimensi Z(H)=Qz dihitung peringkat([[1]]) = 1. Latihan: validasi axioms dengan masukan H dengan [x,y]=z sentral dan basis x,y,z.</p>

  <h4>Batas Cakupan</h4>
  <p>k=Q atau C; vector spaces finite-dimensional. Bracket alternating dan Jacobi harus dipenuhi, bukan hanya skew. contoh dossier bukan klasifikasi seluruh Lie algebra.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-11C; Pemakai: B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: Untuk melanjutkan ke Dossier dua seri, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Dossier tiga dimensi; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Dengan urutan basis yang disebut pada H dengan [x,y]=z sentral dan basis x,y,z, hitung peringkat([[1]])=1; hasil itu menguji dimensi Z(H)=Qz. Karena itu, jangan abaikan bahwa contoh dossier bukan klasifikasi seluruh Lie algebra. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>B. Dossier dua seri</h3></summary>
  <p><strong>Catatan:</strong> B30-19B — Dossier dua seri: Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Data Borel2: L′=Qe dan L″=0 memberi panjang seri turunan Borel2=1 + 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan panjang seri turunan Borel2 untuk data Borel2: L′=Qe dan L″=0.</p>

  <h4>Poin bahasan</h4>
  <p>• bandingkan Borel2 dan H; • hitung derived dan lower central; • jelaskan solvable versus nilpotent</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Borel2 dan H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca hanya data tersurat pada Borel2: L′=Qe dan L″=0, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai panjang seri turunan Borel2. 2) Hitung panjang seri turunan Borel2 dari data Borel2: L′=Qe dan L″=0 dengan substitusi eksak 1 + 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Borel2 solvable nonnilpotent, H nilpotent. Untuk H, derived dimensions3, 1, 0 dan lower central dimensions3, 1, 0 cocok, sedangkan Borel2 memberi 2, 1, 0 versus 2, 1, 1, … . Dossier perlu kedua series agar solvability tidak disalahartikan sebagai nilpotency. Pada masukan Borel2: L′=Qe dan L″=0, panjang seri turunan Borel2 dihitung 1 + 1 = 2. Latihan: hitung derived dan lower central dengan masukan Borel2: L′=Qe dan L″=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier dua seri": kesimpulan dibatasi pada fokus bandingkan Borel2 dan H;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-10C, B30-19A; Pemakai: B30-19E; Orientasi: Untuk melanjutkan ke Dossier representasi polynomial, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Dossier dua seri; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; contoh dossier bukan klasifikasi seluruh Lie algebra. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>C. Dossier representasi polynomial</h3></summary>
  <p><strong>Catatan:</strong> Untuk Dossier representasi polynomial, periksa hal ini: Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Data P2=span(x²,xy,y²) untuk aksi sl2 memberi dimensi modul polinomial P2=1 + 1 + 1 = 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dimensi modul polinomial P2 untuk data P2=span(x²,xy,y²) untuk aksi sl2.</p>

  <h4>Poin bahasan</h4>
  <p>• tulis matrices e, f, h untuk m=2; • cek relasi dan invariant weight argument; • tentukan dimensi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Pm untuk m=2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca hanya data tersurat pada P2=ruang yang direntang oleh x²,xy,y² untuk aksi sl2, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai dimensi modul polinomial P2. 2) Hitung dimensi modul polinomial P2 dari data P2=ruang yang direntang oleh x²,xy,y² untuk aksi sl2 dengan substitusi eksak 1 + 1 + 1 = 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ini irreducible3 dimensi atas C, bukan claim semua field. Pada masukan P2=span(x²,xy,y²) untuk aksi sl2, dimensi modul polinomial P2 dihitung 1 + 1 + 1 = 3. Latihan: cek relasi dan invariant weight argument dengan masukan P2=span(x²,xy,y²) untuk aksi sl2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier representasi polynomial": kesimpulan dibatasi pada fokus tulis matrices e, f, h untuk m=2;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-19A; Pemakai: B30-19E; Orientasi: Untuk melanjutkan ke Dossier outer derivation, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Dossier representasi polynomial; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Batasnya: contoh dossier bukan klasifikasi seluruh Lie algebra. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>D. Dossier outer derivation</h3></summary>
  <p><strong>Catatan:</strong> Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Pada kasus D=diag(1,1,2), [x,y]=z pada H, koefisien z pada D[x,y] bernilai 2 × 1 = 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien z pada D[x,y] untuk data D=diag(1,1,2), [x,y]=z pada H.</p>

  <h4>Poin bahasan</h4>
  <p>• bangun D diag(1, 1, 2) pada H; • cek Leibniz; • bandingkan image inner di center</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: D=diag(1, 1, 2) pada H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca hanya data tersurat pada D=diag(1,1,2), [x,y]=z pada H, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai koefisien z pada D[x,y]. 2) Hitung koefisien z pada D[x,y] dari data D=diag(1,1,2), [x,y]=z pada H dengan substitusi eksak 2 × 1 = 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D tidak inner karena Dx=x bukan central. Pada masukan D=diag(1,1,2), [x,y]=z pada H, koefisien z pada D[x,y] dihitung 2 × 1 = 2. Latihan: cek Leibniz dengan masukan D=diag(1,1,2), [x,y]=z pada H.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier outer derivation": kesimpulan dibatasi pada fokus bangun D diag(1, 1, 2) pada H;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-08E, B30-11E, B30-19A; Pemakai: B30-19E; Orientasi: Untuk melanjutkan ke Peta pemilik Lie, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Dossier outer derivation; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; Catatan: Kalikan koefisien yang dinyatakan pada D=diag(1,1,2), [x,y]=z pada H; 2 × 1 = 2 memeriksa koefisien z pada D[x,y]. Karena itu, jangan abaikan bahwa contoh dossier bukan klasifikasi seluruh Lie algebra. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
  <details>
  <summary><h3>E. Peta pemilik Lie</h3></summary>
  <p><strong>Catatan:</strong> B30-19E — Peta pemilik Lie: Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis. Data ρ(t)=diag(1,0) pada Q² untuk Lie line abelian memberi jejak ρ(t) sebagai uji aksi linear=1 + 0 = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jejak ρ(t) sebagai uji aksi linear untuk data ρ(t)=diag(1,0) pada Q² untuk Lie line abelian.</p>

  <h4>Poin bahasan</h4>
  <p>• gunakan linear algebra Buku09 dan tensor29; • bedakan module23 dan group representation31; • batasi differential language</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi lokal: Aksi Lie linear versus aksi grup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Baca hanya data tersurat pada ρ(t)=diag(1,0) pada Q² untuk Lie line abelian, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai jejak ρ(t) sebagai uji aksi linear. 2) Hitung jejak ρ(t) sebagai uji aksi linear dari data ρ(t)=diag(1,0) pada Q² untuk Lie line abelian dengan substitusi eksak 1 + 0 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Representasi Lie milik30, grup finite milik31, manifold milik Geometri. Pada masukan ρ(t)=diag(1,0) pada Q² untuk Lie line abelian, jejak ρ(t) sebagai uji aksi linear dihitung 1 + 0 = 1. Latihan: bedakan module23 dan group representation31 dengan masukan ρ(t)=diag(1,0) pada Q² untuk Lie line abelian.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Peta pemilik Lie": kesimpulan dibatasi pada fokus gunakan linear algebra Buku09 dan tensor29;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B30-19A, B30-19B, B30-19C, B30-19D; Pemakai: —; Orientasi: Untuk melanjutkan ke penerapan Lie pada representasi grup hingga, bawa hipotesis contoh dossier bukan klasifikasi seluruh Lie algebra dari Peta pemilik Lie; subbab berikut memakai gagasan ini untuk pertanyaan berbeda; contoh dossier bukan klasifikasi seluruh Lie algebra. Sumber: James E. Humphreys, Introduction to Lie Algebras and Representation Theory (1972), Bagian III (Representation Theory).</p>

</details>
</details>

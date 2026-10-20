# Aljabar Multilinear dan Tensor: Ruang Dual, Produk Luar, dan Ruang Tensor

## Daftar Bab Buku 29

<details>
<summary><strong>Bab 1: Multilinear bukan linear bersama</strong></summary>

**Catatan:** Batas: bentuk multilinear, ruang dual, produk luar, dan ruang tensor. Aljabar linear dasar di Buku 09–11; kalkulus tensor atas ruang dan koordinat menjadi milik cabang Calculus, serta aplikasi medan fisika menjadi milik bidang Fisika. Uji setiap slot sebelum membangun ruang universal.

<details>
<summary><strong>A. Dua slot terpisah</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: b(0,w)=0.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa linearitas b(v,−) dan b(−,w).
- **Poin bahasan:** • memeriksa linearitas b(v,−) dan b(−,w); • skalar keluar dari satu slot; • b(0,w)=0
- **Definisi & notasi:** k field,V,W,U finite-dimensional; b:V×W→U bilinear berarti linear pada setiap slot terpisah.
- **Rumus & prosedur:** Rangka argumen: memeriksa linearitas b(v,−) dan b(−,w). skalar keluar dari satu slot. b(0,w)=0.
- **Contoh & latihan:** b(x,y)=xᵀAy pada k².
- **Batas & asumsi:** Tidak membangun ulang linear algebra Buku09–11.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: B29-03A, B29-03B, B29-03C, B29-03D, B29-03E; Orientasi: B29-01B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Peta universal bukan linear gabungan</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: cross terms tidak hilang.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan b(v+v′,w+w′).
- **Poin bahasan:** • membandingkan b(v+v′,w+w′); • empat suku muncul; • cross terms tidak hilang
- **Definisi & notasi:** k field,V,W,U finite-dimensional; b:V×W→U bilinear berarti linear pada setiap slot terpisah.
- **Rumus & prosedur:** Rangka argumen: membandingkan b(v+v′,w+w′). empat suku muncul. cross terms tidak hilang.
- **Contoh & latihan:** Perkalian k×k→k bilinear tetapi bukan linear pada direct sum.
- **Batas & asumsi:** Tidak membangun ulang linear algebra Buku09–11.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B29-01C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Tiga slot</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: iterasikan ekspansi.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan t(v₁+v₂,w,u).
- **Poin bahasan:** • mengembangkan t(v₁+v₂,w,u); • slot lain tetap; • iterasikan ekspansi
- **Definisi & notasi:** k field,V,W,U finite-dimensional; b:V×W→U bilinear berarti linear pada setiap slot terpisah.
- **Rumus & prosedur:** Rangka argumen: mengembangkan t(v₁+v₂,w,u). slot lain tetap. iterasikan ekspansi.
- **Contoh & latihan:** t(x,y,z)=x1y2z1 pada k².
- **Batas & asumsi:** Tidak membangun ulang linear algebra Buku09–11.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: B29-12A, B29-12B, B29-12C, B29-12D, B29-12E; Orientasi: B29-01D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Nilai pada basis</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: nilai basis menentukan map.

**Brief:**
- **Tujuan:** Pembaca mampu menulis semua argumen dalam basis.
- **Poin bahasan:** • menulis semua argumen dalam basis; • mengumpulkan product koefisien; • nilai basis menentukan map
- **Definisi & notasi:** k field,V,W,U finite-dimensional; b:V×W→U bilinear berarti linear pada setiap slot terpisah.
- **Rumus & prosedur:** Rangka argumen: menulis semua argumen dalam basis. mengumpulkan product koefisien. nilai basis menentukan map.
- **Contoh & latihan:** Bilinear k²×k³→k ditentukan enam angka.
- **Batas & asumsi:** Tidak membangun ulang linear algebra Buku09–11.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B29-01E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Sertifikat kegagalan multilinear</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyatakan field.

**Brief:**
- **Tujuan:** Pembaca mampu mencari satu slot nonlinear.
- **Poin bahasan:** • mencari satu slot nonlinear; • memilih input yang melanggar additivity; • menyatakan field
- **Definisi & notasi:** k field,V,W,U finite-dimensional; b:V×W→U bilinear berarti linear pada setiap slot terpisah.
- **Rumus & prosedur:** Rangka argumen: mencari satu slot nonlinear. memilih input yang melanggar additivity. menyatakan field.
- **Contoh & latihan:** b(x,y)=x²y atas Q gagal,atas F2 fungsi x²=x berbeda konteks.
- **Batas & asumsi:** Tidak membangun ulang linear algebra Buku09–11.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B29-02A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 2: Dual untuk evaluasi</strong></summary>

**Catatan:** Dual dipakai sebagai alat koefisien tensor,bukan pengulangan kursus dual.

<details>
<summary><strong>A. Mengekstrak koordinat</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh koefisien tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan εi pada jumlah basis.
- **Poin bahasan:** • menerapkan εi pada jumlah basis; • memakai delta Kronecker; • memperoleh koefisien tunggal
- **Definisi & notasi:** V*=Homk(V,k); basis ei dan dual εi dengan εi(ej)=δij.
- **Rumus & prosedur:** Rangka argumen: menerapkan εi pada jumlah basis. memakai delta Kronecker. memperoleh koefisien tunggal.
- **Contoh & latihan:** ε2(3e1−4e2)=−4.
- **Batas & asumsi:** Dimensi hingga untuk identifikasi double dual onto.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: B29-05A, B29-05B, B29-05C, B29-05D, B29-05E, B29-05F, B29-08A, B29-08B, B29-08C, B29-08D, B29-08E, B29-16A, B29-16B, B29-16C, B29-16D, B29-16E; Orientasi: B29-02B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Evaluasi dua arah</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan domain dan codomain.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk ev:V*×V→k.
- **Poin bahasan:** • membentuk ev:V*×V→k; • memeriksa dua linearitas; • membedakan domain dan codomain
- **Definisi & notasi:** V*=Homk(V,k); basis ei dan dual εi dengan εi(ej)=δij.
- **Rumus & prosedur:** Rangka argumen: membentuk ev:V*×V→k. memeriksa dua linearitas. membedakan domain dan codomain.
- **Contoh & latihan:** ev(ε1+ε2,2e1+3e2)=5.
- **Batas & asumsi:** Dimensi hingga untuk identifikasi double dual onto.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B29-02C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Double dual kanonik</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai dimensi untuk onto.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim v ke evaluasi pada v.
- **Poin bahasan:** • mengirim v ke evaluasi pada v; • membuktikan injeksi memakai dual basis; • memakai dimensi untuk onto
- **Definisi & notasi:** V*=Homk(V,k); basis ei dan dual εi dengan εi(ej)=δij.
- **Rumus & prosedur:** Rangka argumen: mengirim v ke evaluasi pada v. membuktikan injeksi memakai dual basis. memakai dimensi untuk onto.
- **Contoh & latihan:** V→V** tidak membutuhkan pilihan basis dalam definisi.
- **Batas & asumsi:** Dimensi hingga untuk identifikasi double dual onto.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B29-02D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Transposisi sebagai pullback</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai basis dual.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan f*(ψ)=ψ∘f.
- **Poin bahasan:** • mendefinisikan f*(ψ)=ψ∘f; • menukar urutan komposisi; • memakai basis dual
- **Definisi & notasi:** V*=Homk(V,k); basis ei dan dual εi dengan εi(ej)=δij.
- **Rumus & prosedur:** Rangka argumen: mendefinisikan f*(ψ)=ψ∘f. menukar urutan komposisi. memakai basis dual.
- **Contoh & latihan:** Untuk A=[[1,2],[0,3]],matrix f* adalah Aᵀ.
- **Batas & asumsi:** Dimensi hingga untuk identifikasi double dual onto.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B29-02E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Pairing versus inner product</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: complex dual linear bukan conjugate-linear.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan V* dengan V.
- **Poin bahasan:** • membedakan V* dengan V; • tanpa metric tidak ada identifikasi pilihan bebas; • complex dual linear bukan conjugate-linear
- **Definisi & notasi:** V*=Homk(V,k); basis ei dan dual εi dengan εi(ej)=δij.
- **Rumus & prosedur:** Rangka argumen: membedakan V* dengan V. tanpa metric tidak ada identifikasi pilihan bebas. complex dual linear bukan conjugate-linear.
- **Contoh & latihan:** Evaluasi bukan Hermitian pairing.
- **Batas & asumsi:** Dimensi hingga untuk identifikasi double dual onto.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B29-03A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 3: Konstruksi tensor melalui quotient</strong></summary>

**Catatan:** Relasi bilinear dipaksakan sebelum memakai simbol tensor.

<details>
<summary><strong>A. Generator formal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mendefinisikan finite support.

**Brief:**
- **Tujuan:** Pembaca mampu memberi simbol [v,w] independen di F.
- **Poin bahasan:** • memberi simbol [v,w] independen di F; • membedakan simbol dan pasangan; • mendefinisikan finite support
- **Definisi & notasi:** F=k^(V×W) free vector space,N span relasi additivity dan scalar balancing; T=F/N.
- **Rumus & prosedur:** Rangka argumen: memberi simbol [v,w] independen di F. membedakan simbol dan pasangan. mendefinisikan finite support.
- **Contoh & latihan:** [v+w,u] belum sama [v,u]+[w,u] di F.
- **Batas & asumsi:** Free space dapat infinite meskipun hasil tensor finite-dimensional.
- **Keterkaitan:** Alat: B29-01A; Pemakai: tidak dicatat; Orientasi: B29-03B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Relasi penjumlahan</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menurunkan additivity quotient.

**Brief:**
- **Tujuan:** Pembaca mampu memasukkan [v+v′,w]−[v,w]−[v′,w] ke N.
- **Poin bahasan:** • memasukkan [v+v′,w]−[v,w]−[v′,w] ke N; • melakukan pada slot kedua; • menurunkan additivity quotient
- **Definisi & notasi:** F=k^(V×W) free vector space,N span relasi additivity dan scalar balancing; T=F/N.
- **Rumus & prosedur:** Rangka argumen: memasukkan [v+v′,w]−[v,w]−[v′,w] ke N. melakukan pada slot kedua. menurunkan additivity quotient.
- **Contoh & latihan:** (e1+e2)⊗f1=e1⊗f1+e2⊗f1.
- **Batas & asumsi:** Free space dapat infinite meskipun hasil tensor finite-dimensional.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B31-16A, B31-16B, B31-16C, B31-16D, B31-16E; Orientasi: B29-03C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Balancing scalar</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan scalar dengan tensor.

**Brief:**
- **Tujuan:** Pembaca mampu memaksa [av,w]−a[v,w] dan[v,aw]−a[v,w].
- **Poin bahasan:** • memaksa [av,w]−a[v,w] dan[v,aw]−a[v,w]; • menurunkan av⊗w=v⊗aw; • membedakan scalar dengan tensor
- **Definisi & notasi:** F=k^(V×W) free vector space,N span relasi additivity dan scalar balancing; T=F/N.
- **Rumus & prosedur:** Rangka argumen: memaksa [av,w]−a[v,w] dan[v,aw]−a[v,w]. menurunkan av⊗w=v⊗aw. membedakan scalar dengan tensor.
- **Contoh & latihan:** (2e1)⊗(3f1)=6(e1⊗f1).
- **Batas & asumsi:** Free space dapat infinite meskipun hasil tensor finite-dimensional.
- **Keterkaitan:** Alat: B29-01A; Pemakai: tidak dicatat; Orientasi: B29-03D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Peta quotient bilinear</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan pure tensors span.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan τ(v,w)=[v,w]+N.
- **Poin bahasan:** • mendefinisikan τ(v,w)=[v,w]+N; • memeriksa empat relasi; • membuktikan pure tensors span
- **Definisi & notasi:** F=k^(V×W) free vector space,N span relasi additivity dan scalar balancing; T=F/N.
- **Rumus & prosedur:** Rangka argumen: mendefinisikan τ(v,w)=[v,w]+N. memeriksa empat relasi. membuktikan pure tensors span.
- **Contoh & latihan:** 0⊗w=0 meskipun simbol formal [0,w] ada di F.
- **Batas & asumsi:** Free space dapat infinite meskipun hasil tensor finite-dimensional.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B29-04A, B29-04B, B29-04C, B29-04D, B29-04E; Orientasi: B29-03E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Kelas nol versus simbol nol</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai evaluasi linear sebagai saksi nonzero.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali kombinasi relasi dalam kernel.
- **Poin bahasan:** • mengenali kombinasi relasi dalam kernel; • tidak membatalkan tensor sembarang; • memakai evaluasi linear sebagai saksi nonzero
- **Definisi & notasi:** F=k^(V×W) free vector space,N span relasi additivity dan scalar balancing; T=F/N.
- **Rumus & prosedur:** Rangka argumen: mengenali kombinasi relasi dalam kernel. tidak membatalkan tensor sembarang. memakai evaluasi linear sebagai saksi nonzero.
- **Contoh & latihan:** e1⊗f1≠0 akan disaksikan ε1⊗η1.
- **Batas & asumsi:** Free space dapat infinite meskipun hasil tensor finite-dimensional.
- **Keterkaitan:** Alat: B29-01A; Pemakai: tidak dicatat; Orientasi: B29-04A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 4: Universal property dan keunikan</strong></summary>

**Catatan:** Isomorfisme unik berarti kompatibel dengan peta universal.

<details>
<summary><strong>A. Menurunkan map dari free space</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mendapat b̃ pada quotient.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas b pada generator.
- **Poin bahasan:** • memperluas b pada generator; • membuktikan N dalam kernel; • mendapat b̃ pada quotient
- **Definisi & notasi:** b bilinear,V⊗W=T,τ:V×W→T; b̃:T→U linear dengan b̃τ=b.
- **Rumus & prosedur:** Rangka argumen: memperluas b pada generator. membuktikan N dalam kernel. mendapat b̃ pada quotient.
- **Contoh & latihan:** Dot product menghasilkan functional T→k.
- **Batas & asumsi:** Tidak menyebut setiap isomorfisme antara dua ruang sebagai unik.
- **Keterkaitan:** Alat: B29-03D; Pemakai: tidak dicatat; Orientasi: B29-04B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Keunikan faktor</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyimpulkan sama di semua T.

**Brief:**
- **Tujuan:** Pembaca mampu memakai pure tensors sebagai spanning set.
- **Poin bahasan:** • memakai pure tensors sebagai spanning set; • dua faktor sepakat pada generator; • menyimpulkan sama di semua T
- **Definisi & notasi:** b bilinear,V⊗W=T,τ:V×W→T; b̃:T→U linear dengan b̃τ=b.
- **Rumus & prosedur:** Rangka argumen: memakai pure tensors sebagai spanning set. dua faktor sepakat pada generator. menyimpulkan sama di semua T.
- **Contoh & latihan:** Tidak cukup hanya mencocokkan dimensi.
- **Batas & asumsi:** Tidak menyebut setiap isomorfisme antara dua ruang sebagai unik.
- **Keterkaitan:** Alat: B29-03D; Pemakai: B29-05A, B29-05B, B29-05C, B29-05D, B29-05E, B29-05F, B29-18A, B29-18B, B29-18C, B29-18D, B29-18E; Orientasi: B29-04C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Keunikan pasangan universal</strong></summary>

**Catatan:** Komposisi harus bertipe benar: j′j pada T dan jj′ pada T′; uniqueness hanya untuk maps kompatibel dengan universal maps.

**Brief:**
- **Tujuan:** Pembaca mampu membangun j:T→T′ dan j′:T′→T.
- **Poin bahasan:** • membangun j:T→T′ dan j′:T′→T; • j′jτ=τ dan jj′τ′=τ′; • uniqueness memberi kedua identitas
- **Definisi & notasi:** b bilinear,V⊗W=T,τ:V×W→T; b̃:T→U linear dengan b̃τ=b.
- **Rumus & prosedur:** Rangka argumen: membangun j:T→T′ dan j′:T′→T. j′jτ=τ dan jj′τ′=τ′. uniqueness memberi kedua identitas.
- **Contoh & latihan:** Periksa domain j′j=T→T,bukan T′→T′.
- **Batas & asumsi:** Tidak menyebut setiap isomorfisme antara dua ruang sebagai unik.
- **Keterkaitan:** Alat: B29-03D; Pemakai: tidak dicatat; Orientasi: B29-04D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Memakai universal property untuk definisi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: baru menyatakan linear extension.

**Brief:**
- **Tujuan:** Pembaca mampu memulai dengan bilinear formula.
- **Poin bahasan:** • memulai dengan bilinear formula; • menyebut codomain; • baru menyatakan linear extension
- **Definisi & notasi:** b bilinear,V⊗W=T,τ:V×W→T; b̃:T→U linear dengan b̃τ=b.
- **Rumus & prosedur:** Rangka argumen: memulai dengan bilinear formula. menyebut codomain. baru menyatakan linear extension.
- **Contoh & latihan:** v⊗w↦f(v)⊗g(w) belum sah tanpa pemeriksaan.
- **Batas & asumsi:** Tidak menyebut setiap isomorfisme antara dua ruang sebagai unik.
- **Keterkaitan:** Alat: B29-03D; Pemakai: B29-06A, B29-06B, B29-06C, B29-06D, B29-06E; Orientasi: B29-04E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Membedakan existence dan uniqueness</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjelaskan mengapa T=0 gagal umum.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan pembentukan quotient dan penentuan map.
- **Poin bahasan:** • memisahkan pembentukan quotient dan penentuan map; • menguji pasangan palsu; • menjelaskan mengapa T=0 gagal umum
- **Definisi & notasi:** b bilinear,V⊗W=T,τ:V×W→T; b̃:T→U linear dengan b̃τ=b.
- **Rumus & prosedur:** Rangka argumen: memisahkan pembentukan quotient dan penentuan map. menguji pasangan palsu. menjelaskan mengapa T=0 gagal umum.
- **Contoh & latihan:** b:k×k→k, b(1,1)=1 menghalangi universal object nol.
- **Batas & asumsi:** Tidak menyebut setiap isomorfisme antara dua ruang sebagai unik.
- **Keterkaitan:** Alat: B29-03D; Pemakai: tidak dicatat; Orientasi: B29-05A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 5: Basis tensor dan dimensi</strong></summary>

**Catatan:** Coordinate functionals membuktikan independence,tidak hanya spanning.

<details>
<summary><strong>A. Ekspansi semua tensor</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh spanning mn.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan v⊗w menjadiΣij ai bj ei⊗fj.
- **Poin bahasan:** • mengembangkan v⊗w menjadiΣij ai bj ei⊗fj; • menjumlahkan untuk tensor umum; • memperoleh spanning mn
- **Definisi & notasi:** dim V=m,dim W=n; ei,fj basis,εi,ηj dual.
- **Rumus & prosedur:** Rangka argumen: mengembangkan v⊗w menjadiΣij ai bj ei⊗fj. menjumlahkan untuk tensor umum. memperoleh spanning mn.
- **Contoh & latihan:** (e1+2e2)⊗(f1−f2) mempunyai empat suku.
- **Batas & asumsi:** Formula mn mencakup ruang nol.
- **Keterkaitan:** Alat: B29-02A, B29-04B; Pemakai: tidak dicatat; Orientasi: B29-05B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Functional koefisien</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membaca satu koefisien.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk bij(v,w)=εi(v)ηj(w).
- **Poin bahasan:** • membentuk bij(v,w)=εi(v)ηj(w); • memfaktor melalui tensor; • membaca satu koefisien
- **Definisi & notasi:** dim V=m,dim W=n; ei,fj basis,εi,ηj dual.
- **Rumus & prosedur:** Rangka argumen: membentuk bij(v,w)=εi(v)ηj(w). memfaktor melalui tensor. membaca satu koefisien.
- **Contoh & latihan:** b̃12(e1⊗f2)=1.
- **Batas & asumsi:** Formula mn mencakup ruang nol.
- **Keterkaitan:** Alat: B29-02A, B29-04B; Pemakai: B29-05C, B29-05E; Orientasi: B29-05C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Independence basis pasangan</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: semua cij nol.

**Brief:**
- **Tujuan:** Pembaca mampu mengandaikanΣcij ei⊗fj=0.
- **Poin bahasan:** • mengandaikanΣcij ei⊗fj=0; • menerapkan setiap b̃ij; • semua cij nol
- **Definisi & notasi:** dim V=m,dim W=n; ei,fj basis,εi,ηj dual.
- **Rumus & prosedur:** Rangka argumen: mengandaikanΣcij ei⊗fj=0. menerapkan setiap b̃ij. semua cij nol.
- **Contoh & latihan:** Basis k²⊗k³ mempunyai enam elemen.
- **Batas & asumsi:** Formula mn mencakup ruang nol.
- **Keterkaitan:** Alat: B29-02A, B29-04B, B29-05B; Pemakai: B29-06A, B29-06B, B29-06C, B29-06D, B29-06E, B29-08A, B29-08B, B29-08C, B29-08D, B29-08E, B29-14A, B29-14B, B29-14C, B29-14D, B29-14E; Orientasi: B29-05D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Dimensi dan ruang nol</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan V⊗0=0.

**Brief:**
- **Tujuan:** Pembaca mampu menggabungkan span dan independence.
- **Poin bahasan:** • menggabungkan span dan independence; • menghitung mn; • membuktikan V⊗0=0
- **Definisi & notasi:** dim V=m,dim W=n; ei,fj basis,εi,ηj dual.
- **Rumus & prosedur:** Rangka argumen: menggabungkan span dan independence. menghitung mn. membuktikan V⊗0=0.
- **Contoh & latihan:** k²⊗k³ berdimensi6,bukan5.
- **Batas & asumsi:** Formula mn mencakup ruang nol.
- **Keterkaitan:** Alat: B29-02A, B29-04B; Pemakai: tidak dicatat; Orientasi: B29-05E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Pure tensor nonzero</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyimpulkan v⊗w nonzero.

**Brief:**
- **Tujuan:** Pembaca mampu memilih functional dengan φ(v)=ψ(w)=1 untuk v,w nonzero.
- **Poin bahasan:** • memilih functional dengan φ(v)=ψ(w)=1 untuk v,w nonzero; • evaluasi tensor memberi1; • menyimpulkan v⊗w nonzero
- **Definisi & notasi:** dim V=m,dim W=n; ei,fj basis,εi,ηj dual.
- **Rumus & prosedur:** Rangka argumen: memilih functional dengan φ(v)=ψ(w)=1 untuk v,w nonzero. evaluasi tensor memberi1. menyimpulkan v⊗w nonzero.
- **Contoh & latihan:** Di atas field tidak ada contoh v,w nonzero dengan pure tensor nol.
- **Batas & asumsi:** Formula mn mencakup ruang nol.
- **Keterkaitan:** Alat: B29-02A, B29-04B, B29-05B; Pemakai: tidak dicatat; Orientasi: B29-05F; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>F. Pure tensor berskala</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan penjumlahan.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan v⊗w=v′⊗w′ nonzero lewat functional.
- **Poin bahasan:** • membandingkan v⊗w=v′⊗w′ nonzero lewat functional; • membuktikan v′=av,w′=a⁻¹w; • membedakan penjumlahan
- **Definisi & notasi:** dim V=m,dim W=n; ei,fj basis,εi,ηj dual.
- **Rumus & prosedur:** Rangka argumen: membandingkan v⊗w=v′⊗w′ nonzero lewat functional. membuktikan v′=av,w′=a⁻¹w. membedakan penjumlahan.
- **Contoh & latihan:** e1⊗2f1=2e1⊗f1.
- **Batas & asumsi:** Formula mn mencakup ruang nol.
- **Keterkaitan:** Alat: B29-02A, B29-04B; Pemakai: tidak dicatat; Orientasi: B29-06A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 6: Functorialitas tensor</strong></summary>

**Catatan:** Produk dua map memiliki matrix Kronecker setelah basis ditetapkan.

<details>
<summary><strong>A. Existence map tensor</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan uniqueness.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa bilinear formula target.
- **Poin bahasan:** • memeriksa bilinear formula target; • memakai universal property; • membuktikan uniqueness
- **Definisi & notasi:** f:V→V′,g:W→W′; (f⊗g)(v⊗w)=f(v)⊗g(w).
- **Rumus & prosedur:** Rangka argumen: memeriksa bilinear formula target. memakai universal property. membuktikan uniqueness.
- **Contoh & latihan:** Projection k²→k memberi map k²⊗W→W.
- **Batas & asumsi:** Basis pasangan diurutkan lexicographic sebelum menulis matrix.
- **Keterkaitan:** Alat: B29-04D, B29-05C; Pemakai: tidak dicatat; Orientasi: B29-06B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Identitas dan komposisi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperluas secara linear.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung pada pure tensors.
- **Poin bahasan:** • menghitung pada pure tensors; • memperoleh (f′f)⊗(g′g)=(f′⊗g′)(f⊗g); • memperluas secara linear
- **Definisi & notasi:** f:V→V′,g:W→W′; (f⊗g)(v⊗w)=f(v)⊗g(w).
- **Rumus & prosedur:** Rangka argumen: menghitung pada pure tensors. memperoleh (f′f)⊗(g′g)=(f′⊗g′)(f⊗g). memperluas secara linear.
- **Contoh & latihan:** idV⊗idW=idT.
- **Batas & asumsi:** Basis pasangan diurutkan lexicographic sebelum menulis matrix.
- **Keterkaitan:** Alat: B29-04D, B29-05C; Pemakai: B29-07A, B29-07B, B29-07C, B29-07D, B29-07E, B29-15A, B29-15B, B29-15C, B29-15D, B29-15E; Orientasi: B29-06C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Matrix Kronecker</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menulis block matrix.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung image ei⊗fj.
- **Poin bahasan:** • menghitung image ei⊗fj; • membaca coefficient Aki Blj; • menulis block matrix
- **Definisi & notasi:** f:V→V′,g:W→W′; (f⊗g)(v⊗w)=f(v)⊗g(w).
- **Rumus & prosedur:** Rangka argumen: menghitung image ei⊗fj. membaca coefficient Aki Blj. menulis block matrix.
- **Contoh & latihan:** diag(2,3)⊗[[1,1],[0,1]] mempunyai dua block 2B,3B.
- **Batas & asumsi:** Basis pasangan diurutkan lexicographic sebelum menulis matrix.
- **Keterkaitan:** Alat: B29-04D, B29-05C; Pemakai: tidak dicatat; Orientasi: B29-06D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Tensor injeksi atas field</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menensor left inverses untuk injeksi.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas basis image.
- **Poin bahasan:** • memperluas basis image; • memilih left inverses; • menensor left inverses untuk injeksi
- **Definisi & notasi:** f:V→V′,g:W→W′; (f⊗g)(v⊗w)=f(v)⊗g(w).
- **Rumus & prosedur:** Rangka argumen: memperluas basis image. memilih left inverses. menensor left inverses untuk injeksi.
- **Contoh & latihan:** Tidak menggeneralisasi ke tensor arbitrary modules Buku26.
- **Batas & asumsi:** Basis pasangan diurutkan lexicographic sebelum menulis matrix.
- **Keterkaitan:** Alat: B29-04D, B29-05C; Pemakai: tidak dicatat; Orientasi: B29-06E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Kernel tensor satu map</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh ker(f⊗idW)=ker f⊗W.

**Brief:**
- **Tujuan:** Pembaca mampu memilih basis kernel dan complement.
- **Poin bahasan:** • memilih basis kernel dan complement; • memakai tensor basis; • memperoleh ker(f⊗idW)=ker f⊗W
- **Definisi & notasi:** f:V→V′,g:W→W′; (f⊗g)(v⊗w)=f(v)⊗g(w).
- **Rumus & prosedur:** Rangka argumen: memilih basis kernel dan complement. memakai tensor basis. memperoleh ker(f⊗idW)=ker f⊗W.
- **Contoh & latihan:** Jika rank f=1,dim W=3 maka rank(f⊗id)=3.
- **Batas & asumsi:** Basis pasangan diurutkan lexicographic sebelum menulis matrix.
- **Keterkaitan:** Alat: B29-04D, B29-05C; Pemakai: tidak dicatat; Orientasi: B29-07A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 7: Asosiasi,flip dan direct sum</strong></summary>

**Catatan:** Isomorfisme kanonik ditentukan formula,bukan equality literal ruang.

<details>
<summary><strong>A. Reassociation</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa generator triple.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim (v⊗w)⊗u ke v⊗(w⊗u).
- **Poin bahasan:** • mengirim (v⊗w)⊗u ke v⊗(w⊗u); • membangun map balik; • memeriksa generator triple
- **Definisi & notasi:** α:(V⊗W)⊗U→V⊗(W⊗U),s(v⊗w)=w⊗v.
- **Rumus & prosedur:** Rangka argumen: mengirim (v⊗w)⊗u ke v⊗(w⊗u). membangun map balik. memeriksa generator triple.
- **Contoh & latihan:** Dimensi dua sisi mnr.
- **Batas & asumsi:** Semua peta dibuktikan linear memakai universal property.
- **Keterkaitan:** Alat: B29-06B; Pemakai: B29-10A, B29-10B, B29-10C, B29-10D, B29-10E; Orientasi: B29-07B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Flip involution</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan flip dengan tanda exterior.

**Brief:**
- **Tujuan:** Pembaca mampu membangun s lewat bilinear interchange.
- **Poin bahasan:** • membangun s lewat bilinear interchange; • membuktikan s²=id; • membedakan flip dengan tanda exterior
- **Definisi & notasi:** α:(V⊗W)⊗U→V⊗(W⊗U),s(v⊗w)=w⊗v.
- **Rumus & prosedur:** Rangka argumen: membangun s lewat bilinear interchange. membuktikan s²=id. membedakan flip dengan tanda exterior.
- **Contoh & latihan:** e1⊗e2 tidak sama e2⊗e1 umumnya.
- **Batas & asumsi:** Semua peta dibuktikan linear memakai universal property.
- **Keterkaitan:** Alat: B29-06B; Pemakai: tidak dicatat; Orientasi: B29-07C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Unit field</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai balancing.

**Brief:**
- **Tujuan:** Pembaca mampu memetakan a⊗v ke av.
- **Poin bahasan:** • memetakan a⊗v ke av; • memberi invers v↦1⊗v; • memakai balancing
- **Definisi & notasi:** α:(V⊗W)⊗U→V⊗(W⊗U),s(v⊗w)=w⊗v.
- **Rumus & prosedur:** Rangka argumen: memetakan a⊗v ke av. memberi invers v↦1⊗v. memakai balancing.
- **Contoh & latihan:** k⊗V≅V secara kanonik.
- **Batas & asumsi:** Semua peta dibuktikan linear memakai universal property.
- **Keterkaitan:** Alat: B29-06B; Pemakai: tidak dicatat; Orientasi: B29-07D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Distributivitas direct sum</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: cek compositions.

**Brief:**
- **Tujuan:** Pembaca mampu memetakan (v,w)⊗u ke(v⊗u,w⊗u).
- **Poin bahasan:** • memetakan (v,w)⊗u ke(v⊗u,w⊗u); • menyusun invers dari inclusions; • cek compositions
- **Definisi & notasi:** α:(V⊗W)⊗U→V⊗(W⊗U),s(v⊗w)=w⊗v.
- **Rumus & prosedur:** Rangka argumen: memetakan (v,w)⊗u ke(v⊗u,w⊗u). menyusun invers dari inclusions. cek compositions.
- **Contoh & latihan:** (k²⊕k)⊗k² berdimensi6.
- **Batas & asumsi:** Semua peta dibuktikan linear memakai universal property.
- **Keterkaitan:** Alat: B29-06B; Pemakai: tidak dicatat; Orientasi: B29-07E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Coherence terukur</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai spanning.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan dua reassociation empat faktor.
- **Poin bahasan:** • membandingkan dua reassociation empat faktor; • keduanya sama pada pure tensors; • memakai spanning
- **Definisi & notasi:** α:(V⊗W)⊗U→V⊗(W⊗U),s(v⊗w)=w⊗v.
- **Rumus & prosedur:** Rangka argumen: membandingkan dua reassociation empat faktor. keduanya sama pada pure tensors. memakai spanning.
- **Contoh & latihan:** Tidak mengutip equality simbolik tanpa map.
- **Batas & asumsi:** Semua peta dibuktikan linear memakai universal property.
- **Keterkaitan:** Alat: B29-06B; Pemakai: tidak dicatat; Orientasi: B29-08A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 8: Tensor sebagai ruang peta</strong></summary>

**Catatan:** Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom.

<details>
<summary><strong>A. Definisi kontraksi ke Hom</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menulis domain evaluasi.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa bilinear pasangan(φ,w).
- **Poin bahasan:** • memeriksa bilinear pasangan(φ,w); • mendapat Φ linear; • menulis domain evaluasi
- **Definisi & notasi:** Φ:V*⊗W→Hom(V,W),Φ(φ⊗w)(v)=φ(v)w.
- **Rumus & prosedur:** Rangka argumen: memeriksa bilinear pasangan(φ,w). mendapat Φ linear. menulis domain evaluasi.
- **Contoh & latihan:** ε1⊗(1,2)+ε2⊗(3,4) memberi[[1,3],[2,4]].
- **Batas & asumsi:** V finite-dimensional; tanpa itu image hanya finite-rank maps.
- **Keterkaitan:** Alat: B29-02A, B29-05C; Pemakai: tidak dicatat; Orientasi: B29-08B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Invers lewat dual basis</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan dua compositions.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim A keΣi εi⊗A(ei).
- **Poin bahasan:** • mengirim A keΣi εi⊗A(ei); • menghitung Φ balik; • membuktikan dua compositions
- **Definisi & notasi:** Φ:V*⊗W→Hom(V,W),Φ(φ⊗w)(v)=φ(v)w.
- **Rumus & prosedur:** Rangka argumen: mengirim A keΣi εi⊗A(ei). menghitung Φ balik. membuktikan dua compositions.
- **Contoh & latihan:** Identitas V bersesuaianΣi εi⊗ei.
- **Batas & asumsi:** V finite-dimensional; tanpa itu image hanya finite-rank maps.
- **Keterkaitan:** Alat: B29-02A, B29-05C; Pemakai: B29-09A, B29-09B, B29-09C, B29-09D, B29-09E, B29-17A, B29-17B, B29-17C, B29-17D, B29-17E, B30-16A, B30-16B, B30-16C, B30-16D, B30-16E, B31-05A, B31-05B, B31-05C, B31-05D, B31-05E; Orientasi: B29-08C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Rank satu dan pure</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperlihatkan rank satu nonzero pure.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung image functional tunggal.
- **Poin bahasan:** • menghitung image functional tunggal; • memperoleh rank≤1; • memperlihatkan rank satu nonzero pure
- **Definisi & notasi:** Φ:V*⊗W→Hom(V,W),Φ(φ⊗w)(v)=φ(v)w.
- **Rumus & prosedur:** Rangka argumen: menghitung image functional tunggal. memperoleh rank≤1. memperlihatkan rank satu nonzero pure.
- **Contoh & latihan:** Matrix I2 rank2 bukan pure tensor.
- **Batas & asumsi:** V finite-dimensional; tanpa itu image hanya finite-rank maps.
- **Keterkaitan:** Alat: B29-02A, B29-05C; Pemakai: tidak dicatat; Orientasi: B29-08D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Trace sebagai kontraksi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan basis-independent.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan φ⊗v↦φ(v).
- **Poin bahasan:** • mendefinisikan φ⊗v↦φ(v); • menunjukkan hasil trace endomorphism; • membuktikan basis-independent
- **Definisi & notasi:** Φ:V*⊗W→Hom(V,W),Φ(φ⊗w)(v)=φ(v)w.
- **Rumus & prosedur:** Rangka argumen: mendefinisikan φ⊗v↦φ(v). menunjukkan hasil trace endomorphism. membuktikan basis-independent.
- **Contoh & latihan:** Tensor identitas berkontraksi menjadi dim V dalam k.
- **Batas & asumsi:** V finite-dimensional; tanpa itu image hanya finite-rank maps.
- **Keterkaitan:** Alat: B29-02A, B29-05C; Pemakai: tidak dicatat; Orientasi: B29-08E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Batas infinite dimension</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membatasi claim onto.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi identifikasi tensor-Hom ke finite-rank maps pada ruang berdimensi tak hingga.
- **Poin bahasan:** • setiap jumlah finite φi⊗wi punya image finite-dimensional; • identity infinite rank tidak tercapai; • membatasi claim onto
- **Definisi & notasi:** Φ:V*⊗W→Hom(V,W),Φ(φ⊗w)(v)=φ(v)w.
- **Rumus & prosedur:** Rangka argumen: setiap jumlah finite φi⊗wi punya image finite-dimensional. identity infinite rank tidak tercapai. membatasi claim onto.
- **Contoh & latihan:** Ini counterexample,bukan kursus topological tensor.
- **Batas & asumsi:** V finite-dimensional; tanpa itu image hanya finite-rank maps.
- **Keterkaitan:** Alat: B29-02A, B29-05C; Pemakai: tidak dicatat; Orientasi: B29-09A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 9: Bentuk bilinear dan perubahan basis</strong></summary>

**Catatan:** Bentuk adalah covariant tensor,bukan endomorphism tanpa identifikasi tambahan.

<details>
<summary><strong>A. Bilinear form sebagai tensor dual</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan b dari vector tensor.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan b=ΣBij εi⊗εj.
- **Poin bahasan:** • mengembangkan b=ΣBij εi⊗εj; • memeriksa evaluasi; • membedakan b dari vector tensor
- **Definisi & notasi:** b:V×V→k; B=(b(ei,ej)); V*⊗V*≅Bil(V×V,k).
- **Rumus & prosedur:** Rangka argumen: mengembangkan b=ΣBij εi⊗εj. memeriksa evaluasi. membedakan b dari vector tensor.
- **Contoh & latihan:** b(x,y)=2x1y2−x2y1.
- **Batas & asumsi:** Kongruensi matrix bukan similarity umum.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-09B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Transformasi dua slot</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh Bnew=PᵀBP.

**Brief:**
- **Tujuan:** Pembaca mampu mengganti basis dengan matrix P.
- **Poin bahasan:** • mengganti basis dengan matrix P; • menghitung xold=Pxnew; • memperoleh Bnew=PᵀBP
- **Definisi & notasi:** b:V×V→k; B=(b(ei,ej)); V*⊗V*≅Bil(V×V,k).
- **Rumus & prosedur:** Rangka argumen: mengganti basis dengan matrix P. menghitung xold=Pxnew. memperoleh Bnew=PᵀBP.
- **Contoh & latihan:** Ambil B=I2,P=[[1,1],[0,1]] memberi[[1,1],[1,2]].
- **Batas & asumsi:** Kongruensi matrix bukan similarity umum.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-09C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Radical kiri dan kanan</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyebut nondegenerate iff invertible.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan kernel maps ke dual.
- **Poin bahasan:** • mendefinisikan kernel maps ke dual; • menghitung dua nullspaces; • menyebut nondegenerate iff invertible
- **Definisi & notasi:** b:V×V→k; B=(b(ei,ej)); V*⊗V*≅Bil(V×V,k).
- **Rumus & prosedur:** Rangka argumen: mendefinisikan kernel maps ke dual. menghitung dua nullspaces. menyebut nondegenerate iff invertible.
- **Contoh & latihan:** B=[[0,1],[0,0]] punya radical kiri span e2,kanan span e1.
- **Batas & asumsi:** Kongruensi matrix bukan similarity umum.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-09D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Symmetric versus alternating</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menangani char2 terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu menguji Bᵀ=B dan b(v,v)=0.
- **Poin bahasan:** • menguji Bᵀ=B dan b(v,v)=0; • memeriksa diagonal dan tanda; • menangani char2 terpisah
- **Definisi & notasi:** b:V×V→k; B=(b(ei,ej)); V*⊗V*≅Bil(V×V,k).
- **Rumus & prosedur:** Rangka argumen: menguji Bᵀ=B dan b(v,v)=0. memeriksa diagonal dan tanda. menangani char2 terpisah.
- **Contoh & latihan:** Di F2 matrix I2 symmetric tetapi tidak alternating.
- **Batas & asumsi:** Kongruensi matrix bukan similarity umum.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-09E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Transposisi bentuk</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memisahkan dua eigenspaces bila2 invertible.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim b ke bᵗ(x,y)=b(y,x).
- **Poin bahasan:** • mengirim b ke bᵗ(x,y)=b(y,x); • mengidentifikasi flip dua dual factors; • memisahkan dua eigenspaces bila2 invertible
- **Definisi & notasi:** b:V×V→k; B=(b(ei,ej)); V*⊗V*≅Bil(V×V,k).
- **Rumus & prosedur:** Rangka argumen: mengirim b ke bᵗ(x,y)=b(y,x). mengidentifikasi flip dua dual factors. memisahkan dua eigenspaces bila2 invertible.
- **Contoh & latihan:** b=(b+bᵗ)/2+(b−bᵗ)/2 atas Q.
- **Batas & asumsi:** Kongruensi matrix bukan similarity umum.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-10A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 10: Tensor algebra bergradasi</strong></summary>

**Catatan:** Concatenation memperluas map linear menjadi homomorfisme algebra.

<details>
<summary><strong>A. Grade nol dan satu</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menentukan product degree.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali unit1∈k dan V⊂T(V).
- **Poin bahasan:** • mengenali unit1∈k dan V⊂T(V); • membedakan degree dengan scalar; • menentukan product degree
- **Definisi & notasi:** T(V)=⊕r≥0 V⊗r,V⊗0=k; multiplication concatenation.
- **Rumus & prosedur:** Rangka argumen: mengenali unit1∈k dan V⊂T(V). membedakan degree dengan scalar. menentukan product degree.
- **Contoh & latihan:** v·w berada degree2,bukan V.
- **Batas & asumsi:** Direct sum berarti finite support; bukan tensor completion.
- **Keterkaitan:** Alat: B29-07A; Pemakai: tidak dicatat; Orientasi: B29-10B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Asosiativitas concatenation</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai reassociation.

**Brief:**
- **Tujuan:** Pembaca mampu mengecek urutan pure words.
- **Poin bahasan:** • mengecek urutan pure words; • memperluas bilinear; • memakai reassociation
- **Definisi & notasi:** T(V)=⊕r≥0 V⊗r,V⊗0=k; multiplication concatenation.
- **Rumus & prosedur:** Rangka argumen: mengecek urutan pure words. memperluas bilinear. memakai reassociation.
- **Contoh & latihan:** (e1e2)e1=e1(e2e1).
- **Batas & asumsi:** Direct sum berarti finite support; bukan tensor completion.
- **Keterkaitan:** Alat: B29-07A; Pemakai: tidak dicatat; Orientasi: B29-10C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Universal algebra map</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: uniqueness karena V generates.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas f:V→A ke word products.
- **Poin bahasan:** • memperluas f:V→A ke word products; • memeriksa multiplication; • uniqueness karena V generates
- **Definisi & notasi:** T(V)=⊕r≥0 V⊗r,V⊗0=k; multiplication concatenation.
- **Rumus & prosedur:** Rangka argumen: memperluas f:V→A ke word products. memeriksa multiplication. uniqueness karena V generates.
- **Contoh & latihan:** Tidak memerlukan A commutative.
- **Batas & asumsi:** Direct sum berarti finite support; bukan tensor completion.
- **Keterkaitan:** Alat: B29-07A; Pemakai: B29-11A, B29-11B, B29-11C, B29-11D, B29-11E, B29-13A, B29-13B, B29-13C, B29-13D, B29-13E; Orientasi: B29-10D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Tidak commutative umum</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi commutator nonzero.

**Brief:**
- **Tujuan:** Pembaca mampu memakai basis tensor degree2.
- **Poin bahasan:** • memakai basis tensor degree2; • membedakan e1e2 dan e2e1; • memberi commutator nonzero
- **Definisi & notasi:** T(V)=⊕r≥0 V⊗r,V⊗0=k; multiplication concatenation.
- **Rumus & prosedur:** Rangka argumen: memakai basis tensor degree2. membedakan e1e2 dan e2e1. memberi commutator nonzero.
- **Contoh & latihan:** Untuk dim V=1 tensor algebra kebetulan k[t].
- **Batas & asumsi:** Direct sum berarti finite support; bukan tensor completion.
- **Keterkaitan:** Alat: B29-07A; Pemakai: tidak dicatat; Orientasi: B29-10E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Map bergradasi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan ideal homogeneous dan sembarang.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas f ke T(f).
- **Poin bahasan:** • memperluas f ke T(f); • memeriksa setiap degree; • membedakan ideal homogeneous dan sembarang
- **Definisi & notasi:** T(V)=⊕r≥0 V⊗r,V⊗0=k; multiplication concatenation.
- **Rumus & prosedur:** Rangka argumen: memperluas f ke T(f). memeriksa setiap degree. membedakan ideal homogeneous dan sembarang.
- **Contoh & latihan:** Map V→W mengirim grade r ke grade r.
- **Batas & asumsi:** Direct sum berarti finite support; bukan tensor completion.
- **Keterkaitan:** Alat: B29-07A; Pemakai: tidak dicatat; Orientasi: B29-11A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 11: Symmetric algebra sebagai pembanding</strong></summary>

**Catatan:** Commutativity dipaksakan melalui ideal,tidak melalui pembagian factorial.

<details>
<summary><strong>A. Relasi symmetric</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh monomial spanning.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan uv=vu pada quotient.
- **Poin bahasan:** • menurunkan uv=vu pada quotient; • menyortir words; • memperoleh monomial spanning
- **Definisi & notasi:** S(V)=T(V)/(vw−wv),Sr grade r.
- **Rumus & prosedur:** Rangka argumen: menurunkan uv=vu pada quotient. menyortir words. memperoleh monomial spanning.
- **Contoh & latihan:** e2e1e2=e1e2² di S3.
- **Batas & asumsi:** Field arbitrary; symmetrizer(1/r!) hanya bila r! invertible.
- **Keterkaitan:** Alat: B29-10C; Pemakai: tidak dicatat; Orientasi: B29-11B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Model polynomial</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan independence monomials.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim ei ke Xi.
- **Poin bahasan:** • mengirim ei ke Xi; • membangun inverse polynomial map; • membuktikan independence monomials
- **Definisi & notasi:** S(V)=T(V)/(vw−wv),Sr grade r.
- **Rumus & prosedur:** Rangka argumen: mengirim ei ke Xi. membangun inverse polynomial map. membuktikan independence monomials.
- **Contoh & latihan:** S(k²)≅k[X,Y].
- **Batas & asumsi:** Field arbitrary; symmetrizer(1/r!) hanya bila r! invertible.
- **Keterkaitan:** Alat: B29-10C; Pemakai: tidak dicatat; Orientasi: B29-11C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Dimensi symmetric degree</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyatakan kasus n=0.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung exponent nonnegative berjumlah r.
- **Poin bahasan:** • menghitung exponent nonnegative berjumlah r; • memakai stars-and-bars dim Sr(kⁿ)=binomial(n+r−1,r) untuk n≥1; • menyatakan kasus n=0
- **Definisi & notasi:** S(V)=T(V)/(vw−wv),Sr grade r.
- **Rumus & prosedur:** Rangka argumen: menghitung exponent nonnegative berjumlah r. memakai stars-and-bars dim Sr(kⁿ)=binomial(n+r−1,r) untuk n≥1. menyatakan kasus n=0.
- **Contoh & latihan:** dim S3(k²)=4,dim S0(0)=1.
- **Batas & asumsi:** Field arbitrary; symmetrizer(1/r!) hanya bila r! invertible.
- **Keterkaitan:** Alat: B29-10C; Pemakai: tidak dicatat; Orientasi: B29-11D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Symmetrizer terbatas</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menolak formula di characteristic pembagi r!.

**Brief:**
- **Tujuan:** Pembaca mampu merata-ratakan permutasi r factors bila r! invertible.
- **Poin bahasan:** • merata-ratakan permutasi r factors bila r! invertible; • memeriksa projection; • menolak formula di characteristic pembagi r!
- **Definisi & notasi:** S(V)=T(V)/(vw−wv),Sr grade r.
- **Rumus & prosedur:** Rangka argumen: merata-ratakan permutasi r factors bila r! invertible. memeriksa projection. menolak formula di characteristic pembagi r!.
- **Contoh & latihan:** Untuk r=2 atas F2 tidak membagi dengan2.
- **Batas & asumsi:** Field arbitrary; symmetrizer(1/r!) hanya bila r! invertible.
- **Keterkaitan:** Alat: B29-10C; Pemakai: tidak dicatat; Orientasi: B29-11E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Symmetric bukan exterior</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyatakan apa yang hilang.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan relasi v² pada dua quotient.
- **Poin bahasan:** • membandingkan relasi v² pada dua quotient; • menghitung degree2 dimensions; • menyatakan apa yang hilang
- **Definisi & notasi:** S(V)=T(V)/(vw−wv),Sr grade r.
- **Rumus & prosedur:** Rangka argumen: membandingkan relasi v² pada dua quotient. menghitung degree2 dimensions. menyatakan apa yang hilang.
- **Contoh & latihan:** S2(k²) dim3,Λ²(k²) dim1.
- **Batas & asumsi:** Field arbitrary; symmetrizer(1/r!) hanya bila r! invertible.
- **Keterkaitan:** Alat: B29-10C; Pemakai: tidak dicatat; Orientasi: B29-12A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 12: Alternating multilinear</strong></summary>

**Catatan:** Relasi v∧v=0 adalah aksioma yang aman pada characteristic2.

<details>
<summary><strong>A. Dua argumen sama</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperluas nilai basis.

**Brief:**
- **Tujuan:** Pembaca mampu memakai definisi alternating.
- **Poin bahasan:** • memakai definisi alternating; • menguji diagonal; • memperluas nilai basis
- **Definisi & notasi:** a:Vr→U alternating bila nol saat dua argumen sama; sign permutation diturunkan.
- **Rumus & prosedur:** Rangka argumen: memakai definisi alternating. menguji diagonal. memperluas nilai basis.
- **Contoh & latihan:** Determinant dua kolom sama nol.
- **Batas & asumsi:** Tidak mengganti alternating hanya dengan skew di char2.
- **Keterkaitan:** Alat: B29-01C; Pemakai: tidak dicatat; Orientasi: B29-12B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Swap dari polarization</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh a(...,u,v,...)=-a(...,v,u,...).

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi dua slot u+v yang sama.
- **Poin bahasan:** • mengevaluasi dua slot u+v yang sama; • membatalkan diagonal; • memperoleh a(...,u,v,...)=-a(...,v,u,...)
- **Definisi & notasi:** a:Vr→U alternating bila nol saat dua argumen sama; sign permutation diturunkan.
- **Rumus & prosedur:** Rangka argumen: mengevaluasi dua slot u+v yang sama. membatalkan diagonal. memperoleh a(...,u,v,...)=-a(...,v,u,...).
- **Contoh & latihan:** Derivasi berlaku juga char2.
- **Batas & asumsi:** Tidak mengganti alternating hanya dengan skew di char2.
- **Keterkaitan:** Alat: B29-01C; Pemakai: B29-13A, B29-13B, B29-13C, B29-13D, B29-13E; Orientasi: B29-12C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Repeated basis index</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyortir index tersisa.

**Brief:**
- **Tujuan:** Pembaca mampu menukar posisi hingga index sama berdampingan.
- **Poin bahasan:** • menukar posisi hingga index sama berdampingan; • alternating membuat nol; • menyortir index tersisa
- **Definisi & notasi:** a:Vr→U alternating bila nol saat dua argumen sama; sign permutation diturunkan.
- **Rumus & prosedur:** Rangka argumen: menukar posisi hingga index sama berdampingan. alternating membuat nol. menyortir index tersisa.
- **Contoh & latihan:** Nilai 3-form pada(e2,e1,e2) nol.
- **Batas & asumsi:** Tidak mengganti alternating hanya dengan skew di char2.
- **Keterkaitan:** Alat: B29-01C; Pemakai: tidak dicatat; Orientasi: B29-12D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Char2 counterexample</strong></summary>

**Catatan:** Skew saja tidak memaksa diagonal nol ketika characteristic2; counterexample scalar product menutup kekeliruan itu.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil b(x,y)=xy pada F2.
- **Poin bahasan:** • mengambil b(x,y)=xy pada F2; • skew karena−1=1; • diagonal b(1,1)=1 melanggar alternating
- **Definisi & notasi:** a:Vr→U alternating bila nol saat dua argumen sama; sign permutation diturunkan.
- **Rumus & prosedur:** Rangka argumen: mengambil b(x,y)=xy pada F2. skew karena−1=1. diagonal b(1,1)=1 melanggar alternating.
- **Contoh & latihan:** Anti-symmetric wording tanpa diagonal tidak cukup.
- **Batas & asumsi:** Tidak mengganti alternating hanya dengan skew di char2.
- **Keterkaitan:** Alat: B29-01C; Pemakai: tidak dicatat; Orientasi: B29-12E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Faktorisasi bentuk alternating</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan uniqueness.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan nilai pada tuple basis meningkat.
- **Poin bahasan:** • menentukan nilai pada tuple basis meningkat; • mengembangkan melalui signed permutations; • membuktikan uniqueness
- **Definisi & notasi:** a:Vr→U alternating bila nol saat dua argumen sama; sign permutation diturunkan.
- **Rumus & prosedur:** Rangka argumen: menentukan nilai pada tuple basis meningkat. mengembangkan melalui signed permutations. membuktikan uniqueness.
- **Contoh & latihan:** Alternating2-form pada k³ ditentukan tiga angka.
- **Batas & asumsi:** Tidak mengganti alternating hanya dengan skew di char2.
- **Keterkaitan:** Alat: B29-01C; Pemakai: tidak dicatat; Orientasi: B29-13A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 13: Exterior algebra dari ideal kuadrat</strong></summary>

**Catatan:** Quotient homogeneous memaksakan square zero semua vector,bukan hanya basis tanpa cross relations.

<details>
<summary><strong>A. Ideal diagonal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mendefinisikan quotient algebra.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk two-sided ideal generated semua v².
- **Poin bahasan:** • membentuk two-sided ideal generated semua v²; • grade relations homogeneous; • mendefinisikan quotient algebra
- **Definisi & notasi:** Λ(V)=T(V)/(v²:v∈V); wedge ditulis ∧; Λr grade r.
- **Rumus & prosedur:** Rangka argumen: membentuk two-sided ideal generated semua v². grade relations homogeneous. mendefinisikan quotient algebra.
- **Contoh & latihan:** e1⊗e1 nonzero di tensor tetapi nol di exterior.
- **Batas & asumsi:** Untuk semua characteristic,pure v∧v=0.
- **Keterkaitan:** Alat: B29-10C, B29-12B; Pemakai: tidak dicatat; Orientasi: B29-13B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Cross relation exterior</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak membagi2.

**Brief:**
- **Tujuan:** Pembaca mampu memakai (u+v)²−u²−v².
- **Poin bahasan:** • memakai (u+v)²−u²−v²; • memperoleh uv+vu=0 dalam quotient; • tidak membagi2
- **Definisi & notasi:** Λ(V)=T(V)/(v²:v∈V); wedge ditulis ∧; Λr grade r.
- **Rumus & prosedur:** Rangka argumen: memakai (u+v)²−u²−v². memperoleh uv+vu=0 dalam quotient. tidak membagi2.
- **Contoh & latihan:** e2∧e1=−e1∧e2.
- **Batas & asumsi:** Untuk semua characteristic,pure v∧v=0.
- **Keterkaitan:** Alat: B29-10C, B29-12B; Pemakai: B29-14A, B29-14B, B29-14C, B29-14D, B29-14E; Orientasi: B29-13C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Universal alternating algebra</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: faktor unik hom algebra.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas linear f:V→A dengan f(v)²=0.
- **Poin bahasan:** • memperluas linear f:V→A dengan f(v)²=0; • ideal masuk kernel; • faktor unik hom algebra
- **Definisi & notasi:** Λ(V)=T(V)/(v²:v∈V); wedge ditulis ∧; Λr grade r.
- **Rumus & prosedur:** Rangka argumen: memperluas linear f:V→A dengan f(v)²=0. ideal masuk kernel. faktor unik hom algebra.
- **Contoh & latihan:** Codomain tidak diasumsikan commutative biasa.
- **Batas & asumsi:** Untuk semua characteristic,pure v∧v=0.
- **Keterkaitan:** Alat: B29-10C, B29-12B; Pemakai: tidak dicatat; Orientasi: B29-13D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Functor exterior</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: komposisi terjaga.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim v₁∧...∧vr ke f(v₁)∧...∧f(vr).
- **Poin bahasan:** • mengirim v₁∧...∧vr ke f(v₁)∧...∧f(vr); • memeriksa ideal square; • komposisi terjaga
- **Definisi & notasi:** Λ(V)=T(V)/(v²:v∈V); wedge ditulis ∧; Λr grade r.
- **Rumus & prosedur:** Rangka argumen: mengirim v₁∧...∧vr ke f(v₁)∧...∧f(vr). memeriksa ideal square. komposisi terjaga.
- **Contoh & latihan:** Projection k³→k² menghapus wedge yang memuat e3.
- **Batas & asumsi:** Untuk semua characteristic,pure v∧v=0.
- **Keterkaitan:** Alat: B29-10C, B29-12B; Pemakai: B30-16A, B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: B29-13E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Grade degree tinggi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan total algebra dan grade tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu memakai repeated index untuk r&gt;n.
- **Poin bahasan:** • memakai repeated index untuk r&gt;n; • menunjukkan ΛrV=0; • membedakan total algebra dan grade tunggal
- **Definisi & notasi:** Λ(V)=T(V)/(v²:v∈V); wedge ditulis ∧; Λr grade r.
- **Rumus & prosedur:** Rangka argumen: memakai repeated index untuk r&gt;n. menunjukkan ΛrV=0. membedakan total algebra dan grade tunggal.
- **Contoh & latihan:** Λ4(k³)=0 tetapi Λ(k³) tidak nol.
- **Batas & asumsi:** Untuk semua characteristic,pure v∧v=0.
- **Keterkaitan:** Alat: B29-10C, B29-12B; Pemakai: tidak dicatat; Orientasi: B29-14A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 14: Basis wedge dan sign model</strong></summary>

**Catatan:** Model subset membuktikan independence yang tidak diberi bukti di dokumentasi software.

<details>
<summary><strong>A. Spanning wedge terurut</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menulis kombinasi eI.

**Brief:**
- **Tujuan:** Pembaca mampu menyortir index.
- **Poin bahasan:** • menyortir index; • meniadakan repeated index; • menulis kombinasi eI
- **Definisi & notasi:** eI=e_i1∧...∧e_ir,index meningkat; product subset nol jika overlap,lainnya sign inversions.
- **Rumus & prosedur:** Rangka argumen: menyortir index. meniadakan repeated index. menulis kombinasi eI.
- **Contoh & latihan:** e3∧e1∧e2=e1∧e2∧e3.
- **Batas & asumsi:** Sign−1=1 di char2 tetapi overlap tetap nol.
- **Keterkaitan:** Alat: B29-05C, B29-13B; Pemakai: tidak dicatat; Orientasi: B29-14B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Model subset asosiatif</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai overlap untuk kasus nol.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung inversion counts gabungan.
- **Poin bahasan:** • menghitung inversion counts gabungan; • menunjukkan dua grouping memberi sign sama; • memakai overlap untuk kasus nol
- **Definisi & notasi:** eI=e_i1∧...∧e_ir,index meningkat; product subset nol jika overlap,lainnya sign inversions.
- **Rumus & prosedur:** Rangka argumen: menghitung inversion counts gabungan. menunjukkan dua grouping memberi sign sama. memakai overlap untuk kasus nol.
- **Contoh & latihan:** (e1∧e2)∧e3=e1∧(e2∧e3).
- **Batas & asumsi:** Sign−1=1 di char2 tetapi overlap tetap nol.
- **Keterkaitan:** Alat: B29-05C, B29-13B; Pemakai: B29-14C; Orientasi: B29-14C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Independence melalui model</strong></summary>

**Catatan:** Spanning belum membuktikan basis; model subset menyuplai langkah independence yang tidak dieksekusi oleh dokumentasi Sage.

**Brief:**
- **Tujuan:** Pembaca mampu membuat algebra basis formal subsets.
- **Poin bahasan:** • membuat algebra basis formal subsets; • vector squares nol melalui cancellation; • universal quotient map memberi independence
- **Definisi & notasi:** eI=e_i1∧...∧e_ir,index meningkat; product subset nol jika overlap,lainnya sign inversions.
- **Rumus & prosedur:** Rangka argumen: membuat algebra basis formal subsets. vector squares nol melalui cancellation. universal quotient map memberi independence.
- **Contoh & latihan:** Semua delapan subsets memberi basis Λ(k³).
- **Batas & asumsi:** Sign−1=1 di char2 tetapi overlap tetap nol.
- **Keterkaitan:** Alat: B29-05C, B29-13B, B29-14B; Pemakai: tidak dicatat; Orientasi: B29-14D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Dimensi grade dan total</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjumlahkan menjadi2ⁿ.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung subsets ukuran r.
- **Poin bahasan:** • menghitung subsets ukuran r; • memperoleh binomial(n,r); • menjumlahkan menjadi2ⁿ
- **Definisi & notasi:** eI=e_i1∧...∧e_ir,index meningkat; product subset nol jika overlap,lainnya sign inversions.
- **Rumus & prosedur:** Rangka argumen: menghitung subsets ukuran r. memperoleh binomial(n,r). menjumlahkan menjadi2ⁿ.
- **Contoh & latihan:** dim Λ²(k⁴)=6,total16.
- **Batas & asumsi:** Sign−1=1 di char2 tetapi overlap tetap nol.
- **Keterkaitan:** Alat: B29-05C, B29-13B; Pemakai: B29-15A, B29-15B, B29-15C, B29-15D, B29-15E, B29-16A, B29-16B, B29-16C, B29-16D, B29-16E; Orientasi: B29-14E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Ekspansi wedge eksplisit</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mengumpulkan signs.

**Brief:**
- **Tujuan:** Pembaca mampu mengalikan bilinear.
- **Poin bahasan:** • mengalikan bilinear; • menghapus diagonal; • mengumpulkan signs
- **Definisi & notasi:** eI=e_i1∧...∧e_ir,index meningkat; product subset nol jika overlap,lainnya sign inversions.
- **Rumus & prosedur:** Rangka argumen: mengalikan bilinear. menghapus diagonal. mengumpulkan signs.
- **Contoh & latihan:** (e1+e2)∧(e2+e3)=e12+e13+e23.
- **Batas & asumsi:** Sign−1=1 di char2 tetapi overlap tetap nol.
- **Keterkaitan:** Alat: B29-05C, B29-13B; Pemakai: tidak dicatat; Orientasi: B29-15A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 15: Top wedge dan determinant</strong></summary>

**Catatan:** Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi.

<details>
<summary><strong>A. Top degree satu dimensi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memilih orientation basis tanpa geometri.

**Brief:**
- **Tujuan:** Pembaca mampu memakai basis wedge.
- **Poin bahasan:** • memakai basis wedge; • menunjukkan ΛnV=kω; • memilih orientation basis tanpa geometri
- **Definisi & notasi:** dim V=n,ω=e1∧...∧en; Λn f(ω)=det(f)ω.
- **Rumus & prosedur:** Rangka argumen: memakai basis wedge. menunjukkan ΛnV=kω. memilih orientation basis tanpa geometri.
- **Contoh & latihan:** Untuk k³ hanya e123 sebagai basis top.
- **Batas & asumsi:** Definisi determinant dasar Buku10 dipakai,bukan dibangun ulang penuh.
- **Keterkaitan:** Alat: B29-06B, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-15B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Coefficient determinant</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: coefficient signed sum.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan f(e1)∧...∧f(en).
- **Poin bahasan:** • mengembangkan f(e1)∧...∧f(en); • hanya permutasi survive; • coefficient signed sum
- **Definisi & notasi:** dim V=n,ω=e1∧...∧en; Λn f(ω)=det(f)ω.
- **Rumus & prosedur:** Rangka argumen: mengembangkan f(e1)∧...∧f(en). hanya permutasi survive. coefficient signed sum.
- **Contoh & latihan:** A=[[1,2],[3,4]] memberi−2e12.
- **Batas & asumsi:** Definisi determinant dasar Buku10 dipakai,bukan dibangun ulang penuh.
- **Keterkaitan:** Alat: B29-06B, B29-14D; Pemakai: B29-18A, B29-18B, B29-18C, B29-18D, B29-18E; Orientasi: B29-15C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Multiplikativitas top action</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh det(fg)=det f det g.

**Brief:**
- **Tujuan:** Pembaca mampu memakai functor Λn pada composition.
- **Poin bahasan:** • memakai functor Λn pada composition; • mengalikan scalars; • memperoleh det(fg)=det f det g
- **Definisi & notasi:** dim V=n,ω=e1∧...∧en; Λn f(ω)=det(f)ω.
- **Rumus & prosedur:** Rangka argumen: memakai functor Λn pada composition. mengalikan scalars. memperoleh det(fg)=det f det g.
- **Contoh & latihan:** Singular map mengirim top wedge ke0.
- **Batas & asumsi:** Definisi determinant dasar Buku10 dipakai,bukan dibangun ulang penuh.
- **Keterkaitan:** Alat: B29-06B, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-15D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Rank melalui exterior powers</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menguji minors.

**Brief:**
- **Tujuan:** Pembaca mampu memilih basis image rank s.
- **Poin bahasan:** • memilih basis image rank s; • Λr f nonzero iff r≤s untuk r≥1; • menguji minors
- **Definisi & notasi:** dim V=n,ω=e1∧...∧en; Λn f(ω)=det(f)ω.
- **Rumus & prosedur:** Rangka argumen: memilih basis image rank s. Λr f nonzero iff r≤s untuk r≥1. menguji minors.
- **Contoh & latihan:** Matrix rank2 pada k³ punya Λ³f=0,Λ²f≠0.
- **Batas & asumsi:** Definisi determinant dasar Buku10 dipakai,bukan dibangun ulang penuh.
- **Keterkaitan:** Alat: B29-06B, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-15E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Independence criterion</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: dependent tuple memberi zero lewat multilinearity.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas independent tuple ke basis.
- **Poin bahasan:** • memperluas independent tuple ke basis; • wedge nonzero; • dependent tuple memberi zero lewat multilinearity
- **Definisi & notasi:** dim V=n,ω=e1∧...∧en; Λn f(ω)=det(f)ω.
- **Rumus & prosedur:** Rangka argumen: memperluas independent tuple ke basis. wedge nonzero. dependent tuple memberi zero lewat multilinearity.
- **Contoh & latihan:** v₁∧v₂=0 iff v₁,v₂ dependent untuk dua vector.
- **Batas & asumsi:** Definisi determinant dasar Buku10 dipakai,bukan dibangun ulang penuh.
- **Keterkaitan:** Alat: B29-06B, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-16A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 16: Dual wedge dan contraction</strong></summary>

**Catatan:** Pairing determinant dan interior product adalah operasi aljabar,tanpa differential forms.

<details>
<summary><strong>A. Pairing exterior dual</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: dual bases memberi nondegenerate.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan pairing determinant φi(vj).
- **Poin bahasan:** • mendefinisikan pairing determinant φi(vj); • alternating menjamin descent; • dual bases memberi nondegenerate
- **Definisi & notasi:** φ∈V*,iφ(v₁∧...∧vr)=Σj(−1)^(j−1)φ(vj)v₁∧...omit vj...∧vr.
- **Rumus & prosedur:** Rangka argumen: mendefinisikan pairing determinant φi(vj). alternating menjamin descent. dual bases memberi nondegenerate.
- **Contoh & latihan:** Λr(V*)≅(ΛrV)* finite-dimensional.
- **Batas & asumsi:** Tidak ada exterior derivative/manifold.
- **Keterkaitan:** Alat: B29-02A, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-16B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Contraction well-defined</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menurunkan grade satu.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa repeated-slot cancellation.
- **Poin bahasan:** • memeriksa repeated-slot cancellation; • menurunkan formula ke quotient; • menurunkan grade satu
- **Definisi & notasi:** φ∈V*,iφ(v₁∧...∧vr)=Σj(−1)^(j−1)φ(vj)v₁∧...omit vj...∧vr.
- **Rumus & prosedur:** Rangka argumen: memeriksa repeated-slot cancellation. menurunkan formula ke quotient. menurunkan grade satu.
- **Contoh & latihan:** iε2(e123)=−e13.
- **Batas & asumsi:** Tidak ada exterior derivative/manifold.
- **Keterkaitan:** Alat: B29-02A, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-16C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Graded Leibniz contraction</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh iφ(a∧b)=iφ(a)∧b+(−1)^deg a a∧iφ(b).

**Brief:**
- **Tujuan:** Pembaca mampu membagi sum menurut dua blocks.
- **Poin bahasan:** • membagi sum menurut dua blocks; • menghitung sign crossing; • memperoleh iφ(a∧b)=iφ(a)∧b+(−1)^deg a a∧iφ(b)
- **Definisi & notasi:** φ∈V*,iφ(v₁∧...∧vr)=Σj(−1)^(j−1)φ(vj)v₁∧...omit vj...∧vr.
- **Rumus & prosedur:** Rangka argumen: membagi sum menurut dua blocks. menghitung sign crossing. memperoleh iφ(a∧b)=iφ(a)∧b+(−1)^deg a a∧iφ(b).
- **Contoh & latihan:** iε1(e1∧e2)=e2.
- **Batas & asumsi:** Tidak ada exterior derivative/manifold.
- **Keterkaitan:** Alat: B29-02A, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-16D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Dua contractions</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh iφ iψ+iψ iφ=0.

**Brief:**
- **Tujuan:** Pembaca mampu mengurutkan penghapusan dua index.
- **Poin bahasan:** • mengurutkan penghapusan dua index; • pasangan terms beda tanda; • memperoleh iφ iψ+iψ iφ=0
- **Definisi & notasi:** φ∈V*,iφ(v₁∧...∧vr)=Σj(−1)^(j−1)φ(vj)v₁∧...omit vj...∧vr.
- **Rumus & prosedur:** Rangka argumen: mengurutkan penghapusan dua index. pasangan terms beda tanda. memperoleh iφ iψ+iψ iφ=0.
- **Contoh & latihan:** iε1²=0 juga di char2.
- **Batas & asumsi:** Tidak ada exterior derivative/manifold.
- **Keterkaitan:** Alat: B29-02A, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-16E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Dual matrix minors</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa transpose convention.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi induced map pada dual wedge basis.
- **Poin bahasan:** • mengevaluasi induced map pada dual wedge basis; • memakai determinant submatrices; • memeriksa transpose convention
- **Definisi & notasi:** φ∈V*,iφ(v₁∧...∧vr)=Σj(−1)^(j−1)φ(vj)v₁∧...omit vj...∧vr.
- **Rumus & prosedur:** Rangka argumen: mengevaluasi induced map pada dual wedge basis. memakai determinant submatrices. memeriksa transpose convention.
- **Contoh & latihan:** Λ² diag(2,3,5) diagonal(6,10,15).
- **Batas & asumsi:** Tidak ada exterior derivative/manifold.
- **Keterkaitan:** Alat: B29-02A, B29-14D; Pemakai: tidak dicatat; Orientasi: B29-17A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 17: Rank tensor dua faktor</strong></summary>

**Catatan:** Matrix rank berlaku dua faktor,tidak digeneralisasi menjadi teori tensor rank semua order.

<details>
<summary><strong>A. Outer product coefficients</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: rank≤1.

**Brief:**
- **Tujuan:** Pembaca mampu menulis v⊗w sebagai abᵀ.
- **Poin bahasan:** • menulis v⊗w sebagai abᵀ; • setiap column dalam span a; • rank≤1
- **Definisi & notasi:** t=Σcij ei⊗fj; matrix C; rank tensor minimum jumlah pure summands.
- **Rumus & prosedur:** Rangka argumen: menulis v⊗w sebagai abᵀ. setiap column dalam span a. rank≤1.
- **Contoh & latihan:** (1,2)⊗(3,4) memberi[[3,4],[6,8]].
- **Batas & asumsi:** Hanya order2 finite-dimensional untuk equality dengan matrix rank.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-17B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Lower bound jumlah summands</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi bound minimal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan rank matrix sebagai lower bound jumlah pure summands.
- **Poin bahasan:** • image contracted map ada span faktor kedua; • rank≤jumlah terms; • memberi bound minimal
- **Definisi & notasi:** t=Σcij ei⊗fj; matrix C; rank tensor minimum jumlah pure summands.
- **Rumus & prosedur:** Rangka argumen: image contracted map ada span faktor kedua. rank≤jumlah terms. memberi bound minimal.
- **Contoh & latihan:** I2 butuh setidaknya dua pure terms.
- **Batas & asumsi:** Hanya order2 finite-dimensional untuk equality dengan matrix rank.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-17C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Upper bound dari rank factorization</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh minimal rank.

**Brief:**
- **Tujuan:** Pembaca mampu memilih basis column space.
- **Poin bahasan:** • memilih basis column space; • menulis C=AB; • menjumlah outer products columns/rows; • memperoleh minimal rank
- **Definisi & notasi:** t=Σcij ei⊗fj; matrix C; rank tensor minimum jumlah pure summands.
- **Rumus & prosedur:** Rangka argumen: memilih basis column space. menulis C=AB. menjumlah outer products columns/rows. memperoleh minimal rank.
- **Contoh & latihan:** [[1,2],[2,4]] pure nonzero.
- **Batas & asumsi:** Hanya order2 finite-dimensional untuk equality dengan matrix rank.
- **Keterkaitan:** Alat: B29-08B; Pemakai: B29-18A, B29-18B, B29-18C, B29-18D, B29-18E; Orientasi: B29-17D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Perubahan basis dan rank</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan tensor coordinate dari bilinear form.

**Brief:**
- **Tujuan:** Pembaca mampu mentransformasi coefficients dengan invertible factors.
- **Poin bahasan:** • mentransformasi coefficients dengan invertible factors; • menjaga rank; • membedakan tensor coordinate dari bilinear form
- **Definisi & notasi:** t=Σcij ei⊗fj; matrix C; rank tensor minimum jumlah pure summands.
- **Rumus & prosedur:** Rangka argumen: mentransformasi coefficients dengan invertible factors. menjaga rank. membedakan tensor coordinate dari bilinear form.
- **Contoh & latihan:** Jangan memakai PᵀBP untuk arbitrary V⊗W change tanpa convention.
- **Batas & asumsi:** Hanya order2 finite-dimensional untuk equality dengan matrix rank.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-17E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Order tiga sebagai batas</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membatasi syllabus.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk contraction flattening sebagai lower bound.
- **Poin bahasan:** • membentuk contraction flattening sebagai lower bound; • tidak menyatakan equality rank semua flattenings; • membatasi syllabus
- **Definisi & notasi:** t=Σcij ei⊗fj; matrix C; rank tensor minimum jumlah pure summands.
- **Rumus & prosedur:** Rangka argumen: membentuk contraction flattening sebagai lower bound. tidak menyatakan equality rank semua flattenings. membatasi syllabus.
- **Contoh & latihan:** Tidak membangun algoritme general tensor decomposition.
- **Batas & asumsi:** Hanya order2 finite-dimensional untuk equality dengan matrix rank.
- **Keterkaitan:** Alat: B29-08B; Pemakai: tidak dicatat; Orientasi: B29-18A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 18: Dossier tensor tanpa koordinat tersembunyi</strong></summary>

**Catatan:** Satukan universal map,coefficient dan operasi quotient dengan hypothesis tertulis.

<details>
<summary><strong>A. Dossier map universal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa uniqueness.

**Brief:**
- **Tujuan:** Pembaca mampu merancang bilinear map ke k².
- **Poin bahasan:** • merancang bilinear map ke k²; • menulis faktor linear pada tensor basis; • memeriksa uniqueness
- **Definisi & notasi:** Semua ruang finite-dimensional atas field k kecuali counterexample yang diberi label.
- **Rumus & prosedur:** Rangka argumen: merancang bilinear map ke k². menulis faktor linear pada tensor basis. memeriksa uniqueness.
- **Contoh & latihan:** b(x,y)=(x1y1,x2y2) pada k²×k².
- **Batas & asumsi:** Tanpa Tor,manifold,metric atau aplikasi medan fisika.
- **Keterkaitan:** Alat: B29-04B, B29-15B, B29-17C; Pemakai: tidak dicatat; Orientasi: B29-18B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Dossier tensor bukan pure</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menolak satu-factor decomposition.

**Brief:**
- **Tujuan:** Pembaca mampu mengontraksi t=e1⊗f1+e2⊗f2.
- **Poin bahasan:** • mengontraksi t=e1⊗f1+e2⊗f2; • memperoleh identity rank2; • menolak satu-factor decomposition
- **Definisi & notasi:** Semua ruang finite-dimensional atas field k kecuali counterexample yang diberi label.
- **Rumus & prosedur:** Rangka argumen: mengontraksi t=e1⊗f1+e2⊗f2. memperoleh identity rank2. menolak satu-factor decomposition.
- **Contoh & latihan:** Beri sertifikat determinant1.
- **Batas & asumsi:** Tanpa Tor,manifold,metric atau aplikasi medan fisika.
- **Keterkaitan:** Alat: B29-04B, B29-15B, B29-17C; Pemakai: tidak dicatat; Orientasi: B29-18C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Dossier characteristic dua</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyebut quotient yang benar.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan symmetric,skew,alternating.
- **Poin bahasan:** • memisahkan symmetric,skew,alternating; • menghitung e1² pada tensor dan exterior; • menyebut quotient yang benar
- **Definisi & notasi:** Semua ruang finite-dimensional atas field k kecuali counterexample yang diberi label.
- **Rumus & prosedur:** Rangka argumen: memisahkan symmetric,skew,alternating. menghitung e1² pada tensor dan exterior. menyebut quotient yang benar.
- **Contoh & latihan:** Di F2 tanda minus hilang tetapi diagonal exterior tetap nol.
- **Batas & asumsi:** Tanpa Tor,manifold,metric atau aplikasi medan fisika.
- **Keterkaitan:** Alat: B29-04B, B29-15B, B29-17C; Pemakai: tidak dicatat; Orientasi: B29-18D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Dossier top action</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjelaskan basis independence scalar.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung Λ²A untuk A2×2.
- **Poin bahasan:** • menghitung Λ²A untuk A2×2; • cocokkan determinant; • menjelaskan basis independence scalar
- **Definisi & notasi:** Semua ruang finite-dimensional atas field k kecuali counterexample yang diberi label.
- **Rumus & prosedur:** Rangka argumen: menghitung Λ²A untuk A2×2. cocokkan determinant. menjelaskan basis independence scalar.
- **Contoh & latihan:** A=[[2,1],[1,1]] memberi scalar1.
- **Batas & asumsi:** Tanpa Tor,manifold,metric atau aplikasi medan fisika.
- **Keterkaitan:** Alat: B29-04B, B29-15B, B29-17C; Pemakai: tidak dicatat; Orientasi: B29-18E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Peta pemilik materi tensor</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menulis batas hasil.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan algebraic tensor dengan Buku26 hanya sebagai bekal.
- **Poin bahasan:** • menghubungkan algebraic tensor dengan Buku26 hanya sebagai bekal; • memisahkan contraction dari calculus; • menulis batas hasil
- **Definisi & notasi:** Semua ruang finite-dimensional atas field k kecuali counterexample yang diberi label.
- **Rumus & prosedur:** Rangka argumen: menghubungkan algebraic tensor dengan Buku26 hanya sebagai bekal. memisahkan contraction dari calculus. menulis batas hasil.
- **Contoh & latihan:** Serahkan homological tensor ke Buku26 dan tensor calculus ke cabang Calculus.
- **Batas & asumsi:** Tanpa Tor,manifold,metric atau aplikasi medan fisika.
- **Keterkaitan:** Alat: B29-04B, B29-15B, B29-17C; Pemakai: tidak dicatat; Orientasi: B30-01A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

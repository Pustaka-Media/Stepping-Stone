# Teori Representasi: Representasi Grup Terhingga, Karakter, dan Dekomposisi

## Daftar Bab Buku 31

<details>
<summary><strong>Bab 1: Representasi grup sebagai aksi linear</strong></summary>

**Catatan:** Batas: representasi grup terhingga — karakter, dekomposisi, dan teorema dasarnya. Representasi aljabar Lie di Buku 30; teori modul pendukung di Buku 23. Field dan dimensi harus disebut sebelum berbicara dekomposisi. Definisi Bab: G finite, V finite-dimensional, ρ:G→GL(V) hom; ordinary theory berikut atas C kecuali disebut lain. Batas Bab: Teori grup Buku12–16 dan modul Buku23 hanya prasyarat.

<details>
<summary><strong>A. Homomorfisme aksi</strong></summary>

**Catatan:** Field dan dimensi harus disebut sebelum berbicara dekomposisi.

**Brief:**
- **Tujuan:** Pembaca mampu menguji ρ1=I danρ(gh)=ρgρh pada presentation generators/relations dan memeriksa alasannya pada “Homomorfisme aksi”.
- **Poin bahasan:** • memeriksa ρ(gh)=ρgρh danρ1=I; • menurunkan inverse; • membedakan aksi kanan
- **Definisi & notasi:** Notasi lokal: ρ:G→GL(V).
- **Rumus & prosedur:** 1) Uji ρ1=I danρ(gh)=ρgρh pada presentation generators/relations. 2) Substitusi h=g⁻¹ memberi ρ(g⁻¹)=ρg⁻¹, jadi aksi setiap elemen invertible.
- **Contoh & latihan:** Generator C3 harus memenuhi A³=I. Sign representation S3 memberi ρ((12))=−1, ρ((123))=1. Kernel A3, maka bukan faithful. Permutation representation C³ justru faithful karena permutation yang fixes setiap basis harus identity.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: B31-01B, B31-01C, B31-01D, B31-01E, B31-02A, B31-02B, B31-02C, B31-02D, B31-02E, B31-04A, B31-04B, B31-04C, B31-04D, B31-04E; Orientasi: Pemeriksaan Bab pada B31-01E; Catatan: Titik verifikasi Bab: ρgρh ex=e_(gh)x membuktikan group law pada basis, sehingga pada seluruh span.

</details>

<details>
<summary><strong>B. Matrix dan basis</strong></summary>

**Catatan:** Field dan dimensi harus disebut sebelum berbicara dekomposisi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Coordinates baru vnew=P⁻¹vold” pada “Matrix dan basis”.
- **Poin bahasan:** • mengganti basis dengan P; • memperoleh P⁻¹ρgP; • memahami representasi sama dalam coordinates berbeda
- **Definisi & notasi:** Notasi lokal: P basis-change invertible.
- **Rumus & prosedur:** 1) Coordinates baru vnew=P⁻¹vold. 2) Image baru P⁻¹ρgPvnew menunjukkan conjugation satu P yang sama bagi seluruh g.
- **Contoh & latihan:** Conjugating semua matrices dengan P yang sama wajib.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A; Pemakai: B31-01D, B31-09A, B31-09B, B31-09C, B31-09D, B31-09E; Orientasi: Pemeriksaan Bab pada B31-01E; Catatan: Titik verifikasi Bab: ρgρh ex=e_(gh)x membuktikan group law pada basis, sehingga pada seluruh span.

</details>

<details>
<summary><strong>C. Trivial dan faithful</strong></summary>

**Catatan:** Field dan dimensi harus disebut sebelum berbicara dekomposisi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Cari seluruh g yang bertindak identity” pada “Trivial dan faithful”.
- **Poin bahasan:** • membedakan semua matrices identity dan kernel1; • menentukan kernel representation; • memberi contoh
- **Definisi & notasi:** Notasi lokal: kerρ={g:ρg=I}.
- **Rumus & prosedur:** 1) Cari seluruh g yang bertindak identity. 2) Pada sign S3, kernel adalah permutations genap A3; karena bukan{1}, representation tidak faithful.
- **Contoh & latihan:** Sign S3 mempunyai kernel A3 sehingga tidak faithful.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A; Pemakai: B31-01E; Orientasi: Pemeriksaan Bab pada B31-01E; Catatan: Titik verifikasi Bab: ρgρh ex=e_(gh)x membuktikan group law pada basis, sehingga pada seluruh span.

</details>

<details>
<summary><strong>D. Permutation representation</strong></summary>

**Catatan:** Field dan dimensi harus disebut sebelum berbicara dekomposisi.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan ρg ex=e_gx dan memeriksa alasannya pada “Permutation representation”.
- **Poin bahasan:** • memetakan basis ex ke e_(gx); • memeriksa multiplication; • menghitung dimension ukuran set
- **Definisi & notasi:** Notasi lokal: ex basis indexed finite G-set X.
- **Rumus & prosedur:** 1) Tetapkan ρg ex=e_gx. 2) ρgρh ex=e_(gh)x membuktikan group law pada basis, sehingga pada seluruh span.
- **Contoh & latihan:** S3 pada C³ permutes tiga coordinate vectors.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-01B; Pemakai: B31-01E; Orientasi: Pemeriksaan Bab pada B31-01E; Catatan: Titik verifikasi Bab: ρgρh ex=e_(gh)x membuktikan group law pada basis, sehingga pada seluruh span.

</details>

<details>
<summary><strong>E. Aksi bukan Lie representation</strong></summary>

**Catatan:** Field dan dimensi harus disebut sebelum berbicara dekomposisi.

**Brief:**
- **Tujuan:** Pembaca mampu menguji map pada identity group dan zero vector Lie algebra dan memeriksa alasannya pada “Aksi bukan Lie representation”.
- **Poin bahasan:** • membandingkan group product dan Lie bracket; • identity group harus invertible image; • memisahkan dua pemilik teori
- **Definisi & notasi:** Notasi lokal: ρ1=I versusρLie(0)=0.
- **Rumus & prosedur:** 1) Uji map pada identity group dan zero vector Lie algebra. 2) Zero operator tidak dapat image1 pada V≠0, tetapi trivial Lie action mengirim semua x ke0.
- **Contoh & latihan:** Zero operator bukan image identity group pada V nonzero.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-01C, B31-01D; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Representasi grup sebagai aksi linear; Catatan: Titik verifikasi Bab: ρgρh ex=e_(gh)x membuktikan group law pada basis, sehingga pada seluruh span.

</details>

</details>

<details>
<summary><strong>Bab 2: Intertwiner dan equivalence</strong></summary>

**Catatan:** Peta antara representasi harus equivariant untuk seluruh grup. Definisi Bab: T:V→W linear, Tρg=σgT; HomG(V, W) ruang intertwiners. Batas Bab: Nonzero intertwiner tidak otomatis isomorphism untuk reducible representations.

<details>
<summary><strong>A. Persamaan intertwiner</strong></summary>

**Catatan:** Peta antara representasi harus equivariant untuk seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Equality ini juga memberi Tρ(s⁻¹)=σ(s⁻¹)T” pada “Persamaan intertwiner”.
- **Poin bahasan:** • menulis Tρs=σsT untuk generators; • memperluas melalui words; • memecahkan linear equations
- **Definisi & notasi:** Notasi lokal: Tρs=σsT pada generators s.
- **Rumus & prosedur:** 1) Equality ini juga memberi Tρ(s⁻¹)=σ(s⁻¹)T. 2) Induksi panjang word memberi equivariance seluruh g; entries T diperoleh dari sistem linear ini.
- **Contoh & latihan:** C2 trivial ke sign tidak mempunyai map nonzero atas C.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A; Pemakai: B31-02B, B31-02C, B31-02D, B31-02E; Orientasi: Pemeriksaan Bab pada B31-02E; Catatan: Titik verifikasi Bab: Block multiplication menjaga gh, dan projections/inclusions commute dengan tiap block, sehingga summands invariant.

</details>

<details>
<summary><strong>B. Kernel dan image invariant</strong></summary>

**Catatan:** Peta antara representasi harus equivariant untuk seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jika Tv=0, maka Tρgv=σgTv=0” pada “Kernel dan image invariant”.
- **Poin bahasan:** • menerapkan equivariance pada kernel dan image; • menutup invariant subspaces; • memakai induced map
- **Definisi & notasi:** Notasi lokal: T:V→W equivariant.
- **Rumus & prosedur:** 1) Jika Tv=0, maka Tρgv=σgTv=0. 2) Jika w=Tv, makaσgw=Tρgv∈Im T; kernel dan image invariant.
- **Contoh & latihan:** Rank-nullity berlaku tanpa semisimplicity. Untuk C2, ρ(s)=diag(1, −1). Equation Tρs=ρsT pada T=[[a, b], [c, d]] memaksa b=c=0. Commutant dimension2 dan dua coordinate projections equivariant; nonzero projection tidak isomorphism.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-02A; Pemakai: B31-02C, B31-02D, B31-02E, B31-03A, B31-03B, B31-03C, B31-03D, B31-03E, B31-08A, B31-08B, B31-08C, B31-08D, B31-08E; Orientasi: Pemeriksaan Bab pada B31-02E; Catatan: Titik verifikasi Bab: Block multiplication menjaga gh, dan projections/inclusions commute dengan tiap block, sehingga summands invariant.

</details>

<details>
<summary><strong>C. Equivalence representasi</strong></summary>

**Catatan:** Peta antara representasi harus equivariant untuk seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Dari Tρg=σgT, kalikan kiri/kanan T⁻¹ untukρgT⁻¹=T⁻¹σg” pada “Equivalence representasi”.
- **Poin bahasan:** • menguji T bijective dan equivariant; • inverse menjaga equivariance; • equivalence relation
- **Definisi & notasi:** Notasi lokal: T bijective equivariant.
- **Rumus & prosedur:** 1) Dari Tρg=σgT, kalikan kiri/kanan T⁻¹ untukρgT⁻¹=T⁻¹σg. 2) Inverse juga equivariant, sehingga equivalence membutuhkan satu simultaneous intertwiner.
- **Contoh & latihan:** Matrix similarity individual tidak cukup tanpa satu T serentak.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-02A, B31-02B; Pemakai: B31-02E; Orientasi: Pemeriksaan Bab pada B31-02E; Catatan: Titik verifikasi Bab: Block multiplication menjaga gh, dan projections/inclusions commute dengan tiap block, sehingga summands invariant.

</details>

<details>
<summary><strong>D. Direct sum action</strong></summary>

**Catatan:** Peta antara representasi harus equivariant untuk seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun blocks diag(ρg, σg) dan memeriksa alasannya pada “Direct sum action”.
- **Poin bahasan:** • memakai block diagonal ρ⊕σ; • inclusions dan projections equivariant; • menyebut invariant summands
- **Definisi & notasi:** Notasi lokal: ρ⊕σ pada V⊕W.
- **Rumus & prosedur:** 1) Susun blocks diag(ρg, σg). 2) Block multiplication menjaga gh, dan projections/inclusions commute dengan tiap block, sehingga summands invariant.
- **Contoh & latihan:** Trivial⊕sign C2 matrix diag(1, −1). Untuk C2, ρ(s)=diag(1, −1). Equation Tρs=ρsT pada T=[[a, b], [c, d]] memaksa b=c=0. Commutant dimension2 dan dua coordinate projections equivariant; nonzero projection tidak isomorphism.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-02A, B31-02B; Pemakai: B31-02E; Orientasi: Pemeriksaan Bab pada B31-02E; Catatan: Titik verifikasi Bab: Block multiplication menjaga gh, dan projections/inclusions commute dengan tiap block, sehingga summands invariant.

</details>

<details>
<summary><strong>E. Endomorphism algebra</strong></summary>

**Catatan:** Peta antara representasi harus equivariant untuk seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk T, U commuting denganρg, hitung(TU)ρg=TρgU=ρgTU” pada “Endomorphism algebra”.
- **Poin bahasan:** • menutup composition dan addition dalam EndG(V); • identitas endomorphism; • bedakan center grup
- **Definisi & notasi:** Notasi lokal: EndG(V)={T:Tρg=ρgT}.
- **Rumus & prosedur:** 1) Untuk T, U commuting denganρg, hitung(TU)ρg=TρgU=ρgTU. 2) Linearity serupa memberi closure sum/scalar dan identity ada, sehingga algebra.
- **Contoh & latihan:** EndG(V) tidak selalu hanya scalars. Untuk C2, ρ(s)=diag(1, −1). Equation Tρs=ρsT pada T=[[a, b], [c, d]] memaksa b=c=0. Commutant dimension2 dan dua coordinate projections equivariant; nonzero projection tidak isomorphism.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-02A, B31-02B, B31-02C, B31-02D; Pemakai: B31-08E; Orientasi: Integrasi hasil dan batas Bab: Intertwiner dan equivalence; Catatan: Titik verifikasi Bab: Block multiplication menjaga gh, dan projections/inclusions commute dengan tiap block, sehingga summands invariant.

</details>

</details>

<details>
<summary><strong>Bab 3: Subrepresentasi dan quotient</strong></summary>

**Catatan:** Invariant complement adalah hasil,tidak boleh diasumsikan pada semua field. Definisi Bab: W⊆V invariant bilaρgW⊆W; quotient action g(v+W)=ρg(v)+W. Batas Bab: Field umum untuk definisi; Maschke datang kemudian.

<details>
<summary><strong>A. Menguji subrepresentation</strong></summary>

**Catatan:** Invariant complement adalah hasil, tidak boleh diasumsikan pada semua field.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung ρs(wi) untuk setiap generating s dan inverse dan memeriksa alasannya pada “Menguji subrepresentation”.
- **Poin bahasan:** • menguji generating matrices pada basis W; • memakai inverse generators untuk equality; • menutup seluruh G
- **Definisi & notasi:** Notasi lokal: W=span(wi)⊆V.
- **Rumus & prosedur:** 1) Hitung ρs(wi) untuk setiap generating s dan inverse. 2) Jika semua masuk W, word products menjaga W dan action restriction menjadi representation.
- **Contoh & latihan:** Garis(1, 1, 1) invariant pada permutation S3.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-02B; Pemakai: B31-03B, B31-03C, B31-03D, B31-03E, B31-06A, B31-06B, B31-06C, B31-06D, B31-06E; Orientasi: Pemeriksaan Bab pada B31-03E; Catatan: Titik verifikasi Bab: Complement span e1 harus invariant line lain, tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia.

</details>

<details>
<summary><strong>B. Quotient well-defined</strong></summary>

**Catatan:** Invariant complement adalah hasil, tidak boleh diasumsikan pada semua field.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Wakil v+w menghasilkan differenceρgw∈W, sehingga quotient action bebas wakil” pada “Quotient well-defined”.
- **Poin bahasan:** • mengganti wakil v+w; • difference tetap W; • menurunkan group law quotient
- **Definisi & notasi:** Notasi lokal: q:V→V/W.
- **Rumus & prosedur:** 1) Wakil v+w menghasilkan differenceρgw∈W, sehingga quotient action bebas wakil. 2) qρgρh=qρgh menurunkan group law.
- **Contoh & latihan:** Projection V→V/W equivariant. Di F2², J=[[1, 1], [0, 1]] satisfies J²=I. Fixed vectors solve y=0, sehingga line e1 invariant tetapi tanpa invariant complement. Ordinary field C memberi diagonalizable involution dan berbeda hypotheses.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-02B, B31-03A; Pemakai: B31-03C, B31-03D, B31-16A, B31-16B, B31-16C, B31-16D, B31-16E; Orientasi: Pemeriksaan Bab pada B31-03E; Catatan: Titik verifikasi Bab: Complement span e1 harus invariant line lain, tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia.

</details>

<details>
<summary><strong>C. Sum dan intersection invariant</strong></summary>

**Catatan:** Invariant complement adalah hasil, tidak boleh diasumsikan pada semua field.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “ρg(w+u)=ρgw+ρgu∈W+U” pada “Sum dan intersection invariant”.
- **Poin bahasan:** • memakai closure masing-masing ρg; • memperoleh lattice submodules; • membedakan ordinary complements
- **Definisi & notasi:** Notasi lokal: W, U invariant.
- **Rumus & prosedur:** 1) ρg(w+u)=ρgw+ρgu∈W+U. 2) Untuk v∈W∩U, ρgv berada keduanya; inverse g memberi equality subspaces.
- **Contoh & latihan:** Sum-zero plane dan diagonal line di C³.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-02B, B31-03A, B31-03B; Pemakai: B31-07D; Orientasi: Pemeriksaan Bab pada B31-03E; Catatan: Titik verifikasi Bab: Complement span e1 harus invariant line lain, tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia.

</details>

<details>
<summary><strong>D. Reducible bukan decomposable umum</strong></summary>

**Catatan:** Invariant complement adalah hasil, tidak boleh diasumsikan pada semua field.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “J²=I dan fixed vectors memenuhi y=0” pada “Reducible bukan decomposable umum”.
- **Poin bahasan:** • mengambil C2 atas F2 bertindak J2; • invariant line ada; • menunjukkan complement tidak invariant
- **Definisi & notasi:** Notasi lokal: G=C2, k=F2, J=[[1, 1], [0, 1]].
- **Rumus & prosedur:** 1) J²=I dan fixed vectors memenuhi y=0. 2) Complement span e1 harus invariant line lain, tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia.
- **Contoh & latihan:** Ini satu counterexample modular, bukan teori modular penuh.
- **Batas & asumsi:** Field F2; characteristic membagi order C2, tidak mengklaim Maschke.
- **Keterkaitan:** Alat: B31-02B, B31-03A, B31-03B; Pemakai: B31-06E; Orientasi: Pemeriksaan Bab pada B31-03E; Catatan: Titik verifikasi Bab: Complement span e1 harus invariant line lain, tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia.

</details>

<details>
<summary><strong>E. Invariant versus pointwise fixed</strong></summary>

**Catatan:** Invariant complement adalah hasil, tidak boleh diasumsikan pada semua field.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Transposition mengalikan semua vectors W dengan−1, sehinggaρgW=W” pada “Invariant versus pointwise fixed”.
- **Poin bahasan:** • membedakanρgW=W danρgw=w untuk semua w; • memakai sign line; • menghindari istilah ambigu
- **Definisi & notasi:** Notasi lokal: W sign line di S3.
- **Rumus & prosedur:** 1) Transposition mengalikan semua vectors W dengan−1, sehinggaρgW=W. 2) Untuk w≠0, ρg w≠w; invariance set bukan pointwise fixing.
- **Contoh & latihan:** Sign line invariant tetapi bukan fixed pointwise oleh transposition.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-02B, B31-03A; Pemakai: B31-05D; Orientasi: Integrasi hasil dan batas Bab: Subrepresentasi dan quotient; Catatan: Titik verifikasi Bab: Complement span e1 harus invariant line lain, tetapi setiap invariant line F2 fixed dan hanya line e1 tersedia.

</details>

</details>

<details>
<summary><strong>Bab 4: Dual dan unitary averaging</strong></summary>

**Catatan:** Inverse pada dual grup diperlukan agar multiplication tidak terbalik. Definisi Bab: ρ*(g)φ=φ∘ρ(g⁻¹); complex inner product positive definite. Batas Bab: Unitary averaging khusus finite G atas C.

<details>
<summary><strong>A. Aksi contragredient</strong></summary>

**Catatan:** Inverse pada dual grup diperlukan agar multiplication tidak terbalik.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi ρ*(g)ρ*(h)φ pada v menjadiφ(ρ(h⁻¹)ρ(g⁻¹)v) dan memeriksa alasannya pada “Aksi contragredient”.
- **Poin bahasan:** • memeriksa g, h pada functional; • inverse membalik order; • memperoleh group hom
- **Definisi & notasi:** Notasi lokal: ρ*(g)φ=φ∘ρ(g⁻¹).
- **Rumus & prosedur:** 1) Evaluasi ρ*(g)ρ*(h)φ pada v menjadiφ(ρ(h⁻¹)ρ(g⁻¹)v). 2) Product samaρ((gh)⁻¹), jadi dual group law benar.
- **Contoh & latihan:** Dual matrix=(ρ(g⁻¹))ᵀ, bukan−ρgᵀ. Ambil permutation transposition S pada C² dan usual inner product. S unitary karena S*=S=S⁻¹. Average arbitrary positive form diag(1, 3) menghasilkan diag(2, 2), yang invariant; pairing dual tetap memakai inverse operator.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A; Pemakai: B31-04B, B31-04C, B31-04D, B31-05A, B31-05B, B31-05C, B31-05D, B31-05E; Orientasi: Pemeriksaan Bab pada B31-04E; Catatan: Titik verifikasi Bab: Eigenvalues roots unity mempunyai modulus1 / trace inverse adalah conjugate trace.

</details>

<details>
<summary><strong>B. Evaluation invariant</strong></summary>

**Catatan:** Inverse pada dual grup diperlukan agar multiplication tidak terbalik.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi ev(ρ*gφ, ρgv)=φ(ρ(g⁻¹)ρgv) dan memeriksa alasannya pada “Evaluation invariant”.
- **Poin bahasan:** • menghitung (ρ*g φ)(ρg v)=φ(v); • menafsirkan invariant pairing; • membedakan Hermitian form
- **Definisi & notasi:** Notasi lokal: ev:V*×V→C.
- **Rumus & prosedur:** 1) Evaluate ev(ρ*gφ, ρgv)=φ(ρ(g⁻¹)ρgv). 2) Product operators identity, maka pairing invariant bernilaiφ(v).
- **Contoh & latihan:** Dual trivial line tetap trivial. Ambil permutation transposition S pada C² dan usual inner product. S unitary karena S*=S=S⁻¹. Average arbitrary positive form diag(1, 3) menghasilkan diag(2, 2), yang invariant; pairing dual tetap memakai inverse operator.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-04A; Pemakai: B31-04C, B31-04E; Orientasi: Pemeriksaan Bab pada B31-04E; Catatan: Titik verifikasi Bab: Eigenvalues roots unity mempunyai modulus1 / trace inverse adalah conjugate trace.

</details>

<details>
<summary><strong>C. Membuat invariant inner product</strong></summary>

**Catatan:** Inverse pada dual grup diperlukan agar multiplication tidak terbalik.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Reindex g↦gh untuk membuktikan invariance terhadap h” pada “Membuat invariant inner product”.
- **Poin bahasan:** • merata-ratakan pairing〈ρgv, ρgw〉0; • reindex g; • positivity tetap strict
- **Definisi & notasi:** Notasi lokal: 〈v, w〉G=Σg〈ρgv, ρgw〉0/∣G∣.
- **Rumus & prosedur:** 1) Reindex g↦gh untuk membuktikan invariance terhadap h. 2) Untuk v≠0, setiapρgv≠0 sehingga positive sum tetap strict positive.
- **Contoh & latihan:** Faktor1/∣G∣ boleh karena C. Ambil permutation transposition S pada C² dan usual inner product. S unitary karena S*=S=S⁻¹. Average arbitrary positive form diag(1, 3) menghasilkan diag(2, 2), yang invariant; pairing dual tetap memakai inverse operator.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-04A, B31-04B; Pemakai: B31-04D, B31-04E; Orientasi: Pemeriksaan Bab pada B31-04E; Catatan: Titik verifikasi Bab: Eigenvalues roots unity mempunyai modulus1 / trace inverse adalah conjugate trace.

</details>

<details>
<summary><strong>D. Eigenvalues roots unity</strong></summary>

**Catatan:** Inverse pada dual grup diperlukan agar multiplication tidak terbalik.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “A^m=I membuat minimal polynomial membagi X^m−1, squarefree atas C” pada “Eigenvalues roots unity”.
- **Poin bahasan:** • memakai g finite order; • minimal divides X^m−1; • diagonalizable atas C dan eigenvalues modulus1
- **Definisi & notasi:** Notasi lokal: g order m, A=ρg.
- **Rumus & prosedur:** 1) A^m=I membuat minimal polynomial membagi X^m−1, squarefree atas C. 2) Eigenvalues roots unity mempunyai modulus1; trace inverse adalah conjugate trace.
- **Contoh & latihan:** χ(g⁻¹)=conj χ(g).
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-04A, B31-04C; Pemakai: B31-09D; Orientasi: Pemeriksaan Bab pada B31-04E; Catatan: Titik verifikasi Bab: Eigenvalues roots unity mempunyai modulus1 / trace inverse adalah conjugate trace.

</details>

<details>
<summary><strong>E. Orthogonal complement invariant</strong></summary>

**Catatan:** Inverse pada dual grup diperlukan agar multiplication tidak terbalik.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk v∈W⊥, w∈W, hitung〈ρgv, w〉=〈v, ρ(g⁻¹)w〉” pada “Orthogonal complement invariant”.
- **Poin bahasan:** • memakai invariant inner product; • memindahkan ρg melalui pairing; • memperoleh W⊥ invariant
- **Definisi & notasi:** Notasi lokal: W⊥ relatif invariant inner product.
- **Rumus & prosedur:** 1) Untuk v∈W⊥, w∈W, hitung〈ρgv, w〉=〈v, ρ(g⁻¹)w〉. 2) Right member0 karena W invariant, jadi W⊥ invariant complement.
- **Contoh & latihan:** Ini proof complex case Maschke, tetapi general nonmodular proof menyusul.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01A, B31-04B, B31-04C; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Dual dan unitary averaging; Catatan: Titik verifikasi Bab: Eigenvalues roots unity mempunyai modulus1 / trace inverse adalah conjugate trace.

</details>

</details>

<details>
<summary><strong>Bab 5: Tensor,Hom dan invariants</strong></summary>

**Catatan:** Tensor product action grup adalah product dua operators. Definisi Bab: g(v⊗w)=ρg v⊗σg w; g·T=σg Tρ(g⁻¹) pada Hom(V, W). Batas Bab: Tensor linear algebra Buku29 dirujuk, tidak diulang.

<details>
<summary><strong>A. Tensor action well-defined</strong></summary>

**Catatan:** Tensor product action grup adalah product dua operators.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Product TgTh=(ρgρh)⊗(σgσh)” pada “Tensor action well-defined”.
- **Poin bahasan:** • memakai induced map ρg⊗σg; • memeriksa group composition; • dimension product
- **Definisi & notasi:** Notasi lokal: Tg=ρg⊗σg pada V⊗W.
- **Rumus & prosedur:** 1) Product TgTh=(ρgρh)⊗(σgσh). 2) Homomorphism laws faktor memberi Tgh dan T1=I, sehingga tensor action well-defined.
- **Contoh & latihan:** Sign⊗sign S3 menjadi trivial. Tensor sign⊗sign S3 trivial karena(−1)(−1)=1 pada transposition. Kedua factors tidak punya fixed vector nonzero, tetapi tensor line seluruhnya fixed. Hom(sign, sign) fixed dimension1, cocok dual-tensor identification.
- **Batas & asumsi:** G finite; V, W finite-dimensional atas C; aksi g pada tensor adalah product operator.
- **Keterkaitan:** Alat: B29-06C, B29-08B, B30-16E, B31-04A; Pemakai: B31-05B, B31-05C, B31-05D; Orientasi: Pemeriksaan Bab pada B31-05E; Catatan: Titik verifikasi Bab: Pada tensor, dua signs multiply menjadi1, sehingga(V⊗W)^G seluruh line.

</details>

<details>
<summary><strong>B. Hom action sebagai conjugation</strong></summary>

**Catatan:** Tensor product action grup adalah product dua operators.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹) dan memeriksa alasannya pada “Hom action sebagai conjugation”.
- **Poin bahasan:** • menghitung g·(h·T); • memakai inverse product; • mendapatkan gh action
- **Definisi & notasi:** Notasi lokal: g·A=σgAρ(g⁻¹) pada Hom(V, W).
- **Rumus & prosedur:** 1) Compute g·(h·A)=σgσhAρ(h⁻¹)ρ(g⁻¹). 2) Product menjadiσ(gh)Aρ((gh)⁻¹); fixed A tepat intertwiner.
- **Contoh & latihan:** HomG(V, W) adalah fixed vectors Hom. Tensor sign⊗sign S3 trivial karena(−1)(−1)=1 pada transposition. Kedua factors tidak punya fixed vector nonzero, tetapi tensor line seluruhnya fixed. Hom(sign, sign) fixed dimension1, cocok dual-tensor identification.
- **Batas & asumsi:** G finite; V, W complex finite-dimensional; Hom action memerlukan inverse ρ(g⁻¹).
- **Keterkaitan:** Alat: B29-08B, B31-04A, B31-05A; Pemakai: B31-05C, B31-05E, B31-10A, B31-10B, B31-10C, B31-10D, B31-10E; Orientasi: Pemeriksaan Bab pada B31-05E; Catatan: Titik verifikasi Bab: Pada tensor, dua signs multiply menjadi1, sehingga(V⊗W)^G seluruh line.

</details>

<details>
<summary><strong>C. Dual tensor Hom identification</strong></summary>

**Catatan:** Tensor product action grup adalah product dua operators.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan bahwa Φ:V*⊗W→Hom(V, W) mengintertwine aksi grup g·T=σgTρ(g⁻¹).
- **Poin bahasan:** • memakai V*⊗W≅Hom; • menunjukkan equivariance formula; • menjaga dual inverse
- **Definisi & notasi:** Notasi lokal: Φ:V*⊗W→Hom(V, W).
- **Rumus & prosedur:** 1) Untukφ⊗w, apply dual-tensor action menghasilkan (φ∘ρ(g⁻¹))⊗σgw. 2) Φ mengubahnya keσgΦ(φ⊗w)ρ(g⁻¹), sehingga isomorphism G-equivariant.
- **Contoh & latihan:** Domain V finite-dimensional. Tensor sign⊗sign S3 trivial karena(−1)(−1)=1 pada transposition. Kedua factors tidak punya fixed vector nonzero, tetapi tensor line seluruhnya fixed. Hom(sign, sign) fixed dimension1, cocok dual-tensor identification.
- **Batas & asumsi:** G finite; V finite-dimensional untuk tensor-Hom onto; W complex finite-dimensional; aksi dual grup menggunakan inverse.
- **Keterkaitan:** Alat: B29-08B, B29-08E, B31-04A, B31-05A, B31-05B; Pemakai: B31-05E; Orientasi: Pemeriksaan Bab pada B31-05E; Catatan: Titik verifikasi Bab: Pada tensor, dua signs multiply menjadi1, sehingga(V⊗W)^G seluruh line.

</details>

<details>
<summary><strong>D. Fixed vectors tensor</strong></summary>

**Catatan:** Tensor product action grup adalah product dua operators.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Nonzero vector sign tidak fixed transposition, jadi V^G=W^G=0” pada “Fixed vectors tensor”.
- **Poin bahasan:** • membedakan V^G⊗W^G dan(V⊗W)^G; • memberi proper inclusion; • memakai sign pair
- **Definisi & notasi:** Notasi lokal: V=W=sign S3.
- **Rumus & prosedur:** 1) Nonzero vector sign tidak fixed transposition, jadi V^G=W^G=0. 2) Pada tensor, dua signs multiply menjadi1, sehingga(V⊗W)^G seluruh line.
- **Contoh & latihan:** Sign mempunyai fixed0, tetapi sign⊗sign fixed line.
- **Batas & asumsi:** G=S3; V=W=sign complex satu dimension; fixed berarti pointwise fixed, bukan sekadar invariant.
- **Keterkaitan:** Alat: B29-08B, B31-03E, B31-04A, B31-05A; Pemakai: tidak dicatat; Orientasi: Pemeriksaan Bab pada B31-05E; Catatan: Titik verifikasi Bab: Pada tensor, dua signs multiply menjadi1, sehingga(V⊗W)^G seluruh line.

</details>

<details>
<summary><strong>E. Averaging operator invariants</strong></summary>

**Catatan:** Tensor product action grup adalah product dua operators.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Reindex h g untuk memperoleh ρhE=E, sehingga image fixed” pada “Averaging operator invariants”.
- **Poin bahasan:** • menetapkan E=Σρg/∣G∣; • membuktikan image fixed dan E identity di fixed; • memperoleh E²=E
- **Definisi & notasi:** Notasi lokal: E=Σgρg/∣G∣.
- **Rumus & prosedur:** 1) Reindex h g untuk memperoleh ρhE=E, sehingga image fixed. 2) Jika v fixed, Ev=v; akibatnya E²=E dan image tepat V^G.
- **Contoh & latihan:** Trace E sama dim V^G di characteristic0.
- **Batas & asumsi:** G finite; atas C bilangan ∣G∣ invertible; averaging finite sum, bukan group integration.
- **Keterkaitan:** Alat: B29-08B, B31-04A, B31-05B, B31-05C; Pemakai: B31-10A, B31-10B, B31-10C, B31-10D, B31-10E; Orientasi: Integrasi hasil dan batas Bab: Tensor, Hom dan invariants; Catatan: Titik verifikasi Bab: Pada tensor, dua signs multiply menjadi1, sehingga(V⊗W)^G seluruh line.

</details>

</details>

<details>
<summary><strong>Bab 6: Averaging projection Maschke</strong></summary>

**Catatan:** Projection biasa dibuat equivariant dengan reindexing seluruh grup. Definisi Bab: k field dengan∣G∣ invertible; W invariant, P:V→W linear retraction; Pbar=Σρg Pρ(g⁻¹)/∣G∣. Batas Bab: Syarat char k tidak membagi∣G∣ wajib.

<details>
<summary><strong>A. Memilih retraction linear</strong></summary>

**Catatan:** Projection biasa dibuat equivariant dengan reindexing seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Extend basis W menjadi basis V” pada “Memilih retraction linear”.
- **Poin bahasan:** • memperluas basis W ke V; • mendefinisikan P identity pada W dan nol complement linear; • belum equivariant
- **Definisi & notasi:** Notasi lokal: P:V→W linear retraction. ∣G∣ invertible dalam k.
- **Rumus & prosedur:** 1) Extend basis W menjadi basis V. 2) Tetapkan P identity pada basis W dan nol pada tambahan basis; P|W=id meski belum equivariant.
- **Contoh & latihan:** V finite-dimensional sehingga pilihan basis elementer. Untuk C2 acting swap coordinates, ambil W=span(1, 1), P=[[1, 0], [1, 0]]. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Image W, kernel span(1, −1), dan matrix commute dengan S.
- **Batas & asumsi:** G finite, k field dan∣G∣ invertible; W invariant.
- **Keterkaitan:** Alat: B31-03A; Pemakai: B31-06B, B31-06C, B31-06D, B31-06E; Orientasi: Pemeriksaan Bab pada B31-06E; Catatan: Titik verifikasi Bab: v=Pbarv+(v−Pbarv) dengan intersection W∩U=0, maka direct sum.

</details>

<details>
<summary><strong>B. Image dan restriction Pbar</strong></summary>

**Catatan:** Projection biasa dibuat equivariant dengan reindexing seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Invariance W membuat Im Pg⊆W dan Pg(w)=w untuk w∈W” pada “Image dan restriction Pbar”.
- **Poin bahasan:** • tiap conjugate image di W; • tiap conjugate identity pada W; • average tetap retraction
- **Definisi & notasi:** Notasi lokal: Pg=ρgPρ(g⁻¹).
- **Rumus & prosedur:** 1) Invariance W membuat Im Pg⊆W dan Pg(w)=w untuk w∈W. 2) Average Pbar tetap dua properties itu, sehingga Pbar²=Pbar.
- **Contoh & latihan:** Pbar²=Pbar mengikuti image dan restriction, bukan asumsi.
- **Batas & asumsi:** ∣G∣ invertible dalam k dan W invariant; P semula retraction linear.
- **Keterkaitan:** Alat: B31-03A, B31-06A; Pemakai: B31-06C, B31-06D, B31-06E; Orientasi: Pemeriksaan Bab pada B31-06E; Catatan: Titik verifikasi Bab: v=Pbarv+(v−Pbarv) dengan intersection W∩U=0, maka direct sum.

</details>

<details>
<summary><strong>C. Equivariance average</strong></summary>

**Catatan:** Projection biasa dibuat equivariant dengan reindexing seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Conjugate ρhPbarρ(h⁻¹)=ΣgP_hg/∣G∣” pada “Equivariance average”.
- **Poin bahasan:** • menghitung ρh Pbarρ(h⁻¹); • substitusi index hg; • jumlah tidak berubah
- **Definisi & notasi:** Notasi lokal: Pbar=ΣgPg/∣G∣.
- **Rumus & prosedur:** 1) Conjugate ρhPbarρ(h⁻¹)=ΣgP_hg/∣G∣. 2) Permutasi index hg menjaga sum, maka Pbar commute dengan semuaρh.
- **Contoh & latihan:** ∣G∣ invertible membolehkan average. Untuk C2 acting swap coordinates, ambil W=span(1, 1), P=[[1, 0], [1, 0]]. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Image W, kernel span(1, −1), dan matrix commute dengan S.
- **Batas & asumsi:** G finite dan∣G∣ invertible dalam k untuk normalization sum.
- **Keterkaitan:** Alat: B31-03A, B31-06A, B31-06B; Pemakai: B31-06D, B31-06E; Orientasi: Pemeriksaan Bab pada B31-06E; Catatan: Titik verifikasi Bab: v=Pbarv+(v−Pbarv) dengan intersection W∩U=0, maka direct sum.

</details>

<details>
<summary><strong>D. Invariant complement kernel</strong></summary>

**Catatan:** Kernel projection invariant memberi complement setelah image dan restriction projection dibuktikan; ordinary complement saja tidak cukup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Equivariance memberi Pbarρgu=ρgPbaru=0, sehingga U invariant” pada “Invariant complement kernel”.
- **Poin bahasan:** • memakai Pbar equivariant; • ker Pbar invariant; • menulis v=Pbar v+(v−Pbar v)
- **Definisi & notasi:** Notasi lokal: U=ker Pbar.
- **Rumus & prosedur:** 1) Equivariance memberi Pbarρgu=ρgPbaru=0, sehingga U invariant. 2) v=Pbarv+(v−Pbarv) dengan intersection W∩U=0, maka direct sum.
- **Contoh & latihan:** V=W⊕ker Pbar. Untuk C2 acting swap coordinates, ambil W=span(1, 1), P=[[1, 0], [1, 0]]. Average(P+SPS)/2=[[1, 1], [1, 1]]/2. Image W, kernel span(1, −1), dan matrix commute dengan S.
- **Batas & asumsi:** W invariant; Pbar equivariant retraction; ∣G∣ invertible dalam k pada konstruksinya.
- **Keterkaitan:** Alat: B31-03A, B31-06A, B31-06B, B31-06C; Pemakai: B31-06E, B31-07A, B31-07B, B31-07C, B31-07D, B31-07E; Orientasi: Pemeriksaan Bab pada B31-06E; Catatan: Titik verifikasi Bab: v=Pbarv+(v−Pbarv) dengan intersection W∩U=0, maka direct sum.

</details>

<details>
<summary><strong>E. Kegagalan pembagian modular</strong></summary>

**Catatan:** Projection biasa dibuat equivariant dengan reindexing seluruh grup.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung (J−I)(x, y)=(y, 0); kernel hanya span e1 dan memeriksa alasannya pada “Kegagalan pembagian modular”.
- **Poin bahasan:** • memakai G=C2, k=F2, J=[[1, 1], [0, 1]]; • semua invariant complement ke span e1 akan membutuhkan second eigenvector; • eigenspace hanya span e1
- **Definisi & notasi:** Notasi lokal: J:C2→GL2(F2).
- **Rumus & prosedur:** 1) Hitung (J−I)(x, y)=(y, 0); kernel hanya span e1. 2) Invariant complement line harus fixed karena GL1(F2)={1}, bertentangan dengan kernel tunggal.
- **Contoh & latihan:** J²=I tetapi module bukan semisimple.
- **Batas & asumsi:** k=F2, G=C2; division∣G∣ tidak tersedia.
- **Keterkaitan:** Alat: B31-03A, B31-03D, B31-06A, B31-06B, B31-06C, B31-06D; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Averaging projection Maschke; Catatan: Titik verifikasi Bab: v=Pbarv+(v−Pbarv) dengan intersection W∩U=0, maka direct sum.

</details>

</details>

<details>
<summary><strong>Bab 7: Maschke dan complete reducibility</strong></summary>

**Catatan:** Induksi dimensi menghasilkan finite direct sum irreducibles. Definisi Bab: G finite, char k tidak membagi∣G∣; irreducible berarti nonzero tanpa proper nonzero invariant subspace. Batas Bab: Complete reducibility bukan hasil untuk setiap algebra Lie.

<details>
<summary><strong>A. Memilih submodule minimal</strong></summary>

**Catatan:** Induksi dimensi menghasilkan finite direct sum irreducibles.

**Brief:**
- **Tujuan:** Pembaca mampu memilih invariant S dengan dimensi positif minimum dan memeriksa alasannya pada “Memilih submodule minimal”.
- **Poin bahasan:** • memilih nonzero invariant subspace berdimensi minimum; • ia irreducible; • memakai finite dimension
- **Definisi & notasi:** Notasi lokal: S minimal nonzero invariant subspace.
- **Rumus & prosedur:** 1) Pilih invariant S dengan dimensi positif minimum. 2) Proper nonzero invariant U⊂S akan lebih kecil, kontradiksi; jadi S irreducible.
- **Contoh & latihan:** Representasi nol adalah empty direct sum, bukan irrep.
- **Batas & asumsi:** G finite, k field nonmodular, representasi finite-dimensional.
- **Keterkaitan:** Alat: B31-06D; Pemakai: B31-07B, B31-07C, B31-07D; Orientasi: Pemeriksaan Bab pada B31-07E; Catatan: Titik verifikasi Bab: Schur membuat setiap equivariant map menghormati jenis, meskipun pilihan individual copies tidak canonical.

</details>

<details>
<summary><strong>B. Induksi dekomposisi</strong></summary>

**Catatan:** Induksi dimensi menghasilkan finite direct sum irreducibles.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Maschke menyediakan invariant U dengan V=S⊕U” pada “Induksi dekomposisi”.
- **Poin bahasan:** • mengambil complement Maschke; • dimension berkurang; • mengulangi sampai irreducibles
- **Definisi & notasi:** Notasi lokal: V nonzero, S irreducible summand.
- **Rumus & prosedur:** 1) Maschke menyediakan invariant U dengan V=S⊕U. 2) Induksi dim U<dim V memberi finite decomposition; V=0 menjadi empty sum.
- **Contoh & latihan:** Tidak mengklaim summands embedded canonical. Permutation C³ S3 splits diagonal line dan sum-zero plane dengan projection all-ones/3. Dimensions1+2=3. Kernel projection invariant karena permutation menjaga coordinate sum, sebagai concrete Maschke complement.
- **Batas & asumsi:** char k tidak membagi∣G∣ dan dim V finite.
- **Keterkaitan:** Alat: B31-06D, B31-07A; Pemakai: B31-07C, B31-07D, B31-07E, B31-11A, B31-11B, B31-11C, B31-11D, B31-11E, B31-15A, B31-15B, B31-15C, B31-15D, B31-15E; Orientasi: Pemeriksaan Bab pada B31-07E; Catatan: Titik verifikasi Bab: Schur membuat setiap equivariant map menghormati jenis, meskipun pilihan individual copies tidak canonical.

</details>

<details>
<summary><strong>C. Semisimple quotient</strong></summary>

**Catatan:** Induksi dimensi menghasilkan finite direct sum irreducibles.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Map U→V/W, u↦u+W injective karena intersection0” pada “Semisimple quotient”.
- **Poin bahasan:** • memakai dekomposisi V=W⊕U; • quotient V/W≅U; • menurunkan semisimplicity
- **Definisi & notasi:** Notasi lokal: V=W⊕U equivariant.
- **Rumus & prosedur:** 1) Map U→V/W, u↦u+W injective karena intersection0. 2) Onto karena setiap v=w+u, dan action preserved; quotient isomorphic U.
- **Contoh & latihan:** Field tetap nonmodular. Permutation C³ S3 splits diagonal line dan sum-zero plane dengan projection all-ones/3. Dimensions1+2=3. Kernel projection invariant karena permutation menjaga coordinate sum, sebagai concrete Maschke complement.
- **Batas & asumsi:** Nonmodular Maschke memberi invariant complement, tidak hanya complement linear.
- **Keterkaitan:** Alat: B31-06D, B31-07A, B31-07B; Pemakai: B31-07D, B31-07E; Orientasi: Pemeriksaan Bab pada B31-07E; Catatan: Titik verifikasi Bab: Schur membuat setiap equivariant map menghormati jenis, meskipun pilihan individual copies tidak canonical.

</details>

<details>
<summary><strong>D. Isotypic components</strong></summary>

**Catatan:** Induksi dimensi menghasilkan finite direct sum irreducibles.

**Brief:**
- **Tujuan:** Pembaca mampu mengelompokkan seluruh summands equivalent Vi menjadi sum isotypic V[i] dan memeriksa alasannya pada “Isotypic components”.
- **Poin bahasan:** • mengelompokkan semua copies satu irrep; • sum submodule terdefinisi; • membedakan component canonical dan basis copies
- **Definisi & notasi:** Notasi lokal: Vi irreps pairwise nonisomorphic.
- **Rumus & prosedur:** 1) Kelompokkan seluruh summands equivalent Vi menjadi sum isotypic V[i]. 2) Schur membuat setiap equivariant map menghormati jenis, meskipun pilihan individual copies tidak canonical.
- **Contoh & latihan:** Dua trivial lines dalam C² tidak punya pemisahan garis kanonik.
- **Batas & asumsi:** k=C untuk scalar Schur dan ordinary isotypic interpretation.
- **Keterkaitan:** Alat: B31-03C, B31-06D, B31-07A, B31-07B, B31-07C; Pemakai: B31-19E; Orientasi: Pemeriksaan Bab pada B31-07E; Catatan: Titik verifikasi Bab: Schur membuat setiap equivariant map menghormati jenis, meskipun pilihan individual copies tidak canonical.

</details>

<details>
<summary><strong>E. Counterexample comparison Lie</strong></summary>

**Catatan:** Induksi dimensi menghasilkan finite direct sum irreducibles.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Pada C2/F2, average tidak terdefinisi dan Jordan block tidak split” pada “Counterexample comparison Lie”.
- **Poin bahasan:** • membandingkan C2 modular Jordan dan satu-dimensional Lie Jordan; • mencatat alasan Maschke tidak berlaku; • memisahkan hypotheses
- **Definisi & notasi:** Notasi lokal: Jordan modules untuk grup/Lie.
- **Rumus & prosedur:** 1) Pada C2/F2, average tidak terdefinisi dan Jordan block tidak split. 2) Pada Lie line/C, tidak ada averaging finite group yang memaksa splitting; kedua failures punya hypotheses berbeda.
- **Contoh & latihan:** Tidak memindahkan averaging grup finite ke semua Lie representations.
- **Batas & asumsi:** Bedakan C2/F2 dari Lie algebra berdimensi1 atas C; bukan ordinary Maschke.
- **Keterkaitan:** Alat: B30-15E, B31-06D, B31-07B, B31-07C; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Maschke dan complete reducibility; Catatan: Titik verifikasi Bab: Schur membuat setiap equivariant map menghormati jenis, meskipun pilihan individual copies tidak canonical.

</details>

</details>

<details>
<summary><strong>Bab 8: Lemma Schur</strong></summary>

**Catatan:** Irreducibility memberi division endomorphisms,algebraically closed memberi scalars. Definisi Bab: V, W irreducible finite-dimensional complex representations; T∈HomG(V, W). Batas Bab: Scalar conclusion membutuhkan C atau field algebraically closed.

<details>
<summary><strong>A. Nonzero intertwiner irrep</strong></summary>

**Catatan:** Irreducibility memberi division endomorphisms, algebraically closed memberi scalars.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Kernel invariant tidak mungkin V, maka0” pada “Nonzero intertwiner irrep”.
- **Poin bahasan:** • kernel invariant dan tidak seluruh V; • image nonzero invariant; • memperoleh bijective T
- **Definisi & notasi:** Notasi lokal: T:V→W nonzero antara irreps.
- **Rumus & prosedur:** 1) Kernel invariant tidak mungkin V, maka0. 2) Image invariant nonzero harus W; T bijective.
- **Contoh & latihan:** Dua nonisomorphic irreps punya Hom0. Pada representation1⊕sign C2, commutant diagonal matrices dimension2. Pada standard S3, commuting dengan R dan S memberi scalar matrices dimension1. Bandingkan nonzero intertwiner types berbeda, yang harus0.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-02B; Pemakai: B31-08B, B31-08C, B31-08D, B31-08E, B31-11A, B31-11B, B31-11C, B31-11D, B31-11E; Orientasi: Pemeriksaan Bab pada B31-08E; Catatan: Titik verifikasi Bab: Complex structure J commute dengan R tetapi bukan scalar real / scalar Schur tidak berlaku.

</details>

<details>
<summary><strong>B. Endomorphism irrep scalar</strong></summary>

**Catatan:** Irreducibility memberi division endomorphisms, algebraically closed memberi scalars.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “T−λI equivariant dan singular” pada “Endomorphism irrep scalar”.
- **Poin bahasan:** • memilih eigenvalue λ∈C; • T−λI singular intertwiner; • Schur pertama memaksanya zero
- **Definisi & notasi:** Notasi lokal: T∈EndG(V), λ eigenvalue di C.
- **Rumus & prosedur:** 1) T−λI equivariant dan singular. 2) Schur nonzero intertwiner harus bijective; singular memaksa T−λI=0, sehingga T scalar.
- **Contoh & latihan:** EndG(V)=C I. Pada representation1⊕sign C2, commutant diagonal matrices dimension2. Pada standard S3, commuting dengan R dan S memberi scalar matrices dimension1. Bandingkan nonzero intertwiner types berbeda, yang harus0.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-02B, B31-08A; Pemakai: B31-08C, B31-08D, B31-08E, B31-15A, B31-15B, B31-15C, B31-15D, B31-15E; Orientasi: Pemeriksaan Bab pada B31-08E; Catatan: Titik verifikasi Bab: Complex structure J commute dengan R tetapi bukan scalar real / scalar Schur tidak berlaku.

</details>

<details>
<summary><strong>C. Hom equivalent irreps</strong></summary>

**Catatan:** Irreducibility memberi division endomorphisms, algebraically closed memberi scalars.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “S⁻¹T∈EndG(V)=CI” pada “Hom equivalent irreps”.
- **Poin bahasan:** • memilih fixed isomorphism S; • S⁻¹T scalar; • memperoleh dim Hom=1
- **Definisi & notasi:** Notasi lokal: S:V→W fixed isomorphism irreps.
- **Rumus & prosedur:** 1) S⁻¹T∈EndG(V)=CI. 2) Jadi T=cS untuk unique c, memberi dim HomG(V, W)=1.
- **Contoh & latihan:** Tidak menyatakan ada canonical isomorphism. Pada representation1⊕sign C2, commutant diagonal matrices dimension2. Pada standard S3, commuting dengan R dan S memberi scalar matrices dimension1. Bandingkan nonzero intertwiner types berbeda, yang harus0.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-02B, B31-08A, B31-08B; Pemakai: B31-08E; Orientasi: Pemeriksaan Bab pada B31-08E; Catatan: Titik verifikasi Bab: Complex structure J commute dengan R tetapi bukan scalar real / scalar Schur tidak berlaku.

</details>

<details>
<summary><strong>D. Batas field real</strong></summary>

**Catatan:** Irreducibility memberi division endomorphisms, algebraically closed memberi scalars.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “R minimal polynomial X²+X+1 tidak punya real root, sehingga representation real irreducible” pada “Batas field real”.
- **Poin bahasan:** • mengambil C3 rotations pada R²; • commuting complex structure memberi nonscalar endomorphism; • menunjukkan scalar theorem gagal atas R
- **Definisi & notasi:** Notasi lokal: R rotation120° pada R².
- **Rumus & prosedur:** 1) R minimal polynomial X²+X+1 tidak punya real root, sehingga representation real irreducible. 2) Complex structure J commute dengan R tetapi bukan scalar real; scalar Schur tidak berlaku.
- **Contoh & latihan:** Rotation120° punya tidak ada invariant real line.
- **Batas & asumsi:** k=R, G=C3; algebraically closed hypothesis sengaja tidak dipenuhi.
- **Keterkaitan:** Alat: B31-02B, B31-08A, B31-08B; Pemakai: tidak dicatat; Orientasi: Pemeriksaan Bab pada B31-08E; Catatan: Titik verifikasi Bab: Complex structure J commute dengan R tetapi bukan scalar real / scalar Schur tidak berlaku.

</details>

<details>
<summary><strong>E. Commutant reducible</strong></summary>

**Catatan:** Irreducibility memberi division endomorphisms, algebraically closed memberi scalars.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Matrix blocks T_ij intertwine tiap copy; Schur membuat blocks antar types nol” pada “Commutant reducible”.
- **Poin bahasan:** • memakai decomposition copiesVi^mi; • Schur membuat off-type blocks nol dan same-type scalar blocks; • memperoleh∏M_mi(C)
- **Definisi & notasi:** Notasi lokal: V=⊕i Vi^mi.
- **Rumus & prosedur:** 1) Matrix blocks T_ij intertwine tiap copy; Schur membuat blocks antar types nol. 2) Blocks sesama type scalar, memberi EndG(V)≅∏i M_mi(C).
- **Contoh & latihan:** Untuk trivial⊕trivial, commutant M2(C).
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-02B, B31-02E, B31-08A, B31-08B, B31-08C; Pemakai: B31-13A, B31-13B, B31-13C, B31-13D, B31-13E; Orientasi: Integrasi hasil dan batas Bab: Lemma Schur; Catatan: Titik verifikasi Bab: Complex structure J commute dengan R tetapi bukan scalar real / scalar Schur tidak berlaku.

</details>

</details>

<details>
<summary><strong>Bab 9: Karakter sebagai class function</strong></summary>

**Catatan:** Trace menghapus basis,namun class order dan sizes tetap data wajib. Definisi Bab: χV(g)=trρg; S3 kelas(e), (12), (123) dengan sizes1, 3, 2. Batas Bab: Ordinary complex characters; bukan Brauer characters.

<details>
<summary><strong>A. Trace basis-independent</strong></summary>

**Catatan:** Trace menghapus basis, namun class order dan sizes tetap data wajib.

**Brief:**
- **Tujuan:** Pembaca mampu mengganti basis oleh P dan gunakan tr(P⁻¹AP)=tr(APP⁻¹) dan memeriksa alasannya pada “Trace basis-independent”.
- **Poin bahasan:** • memakai tr(P⁻¹AP)=tr A; • menurunkan invariant equivalence; • memakai matrix trace cyclicity
- **Definisi & notasi:** Notasi lokal: χρ(g)=trρg.
- **Rumus & prosedur:** 1) Ganti basis oleh P dan gunakan tr(P⁻¹AP)=tr(APP⁻¹). 2) Hasil tr A, menunjukkan character tidak berubah basis.
- **Contoh & latihan:** Karakter tidak mencatat pilihan basis. Classes S3 berukuran1, 3, 2. Standard trace row(2, 0, −1), permutation row(3, 1, 0), dan trivial row(1, 1, 1). Subtraction permutation−trivial menghasilkan standard; identity values mencocokkan dimensions.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01B; Pemakai: B31-09B, B31-09C, B31-09D, B31-09E; Orientasi: Pemeriksaan Bab pada B31-09E; Catatan: Titik verifikasi Bab: Dual inverse transpose memberi tr A⁻¹=conj tr A pada finite-order complex matrices.

</details>

<details>
<summary><strong>B. Conjugacy invariance</strong></summary>

**Catatan:** Trace menghapus basis, namun class order dan sizes tetap data wajib.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Homomorphism menulis image sebagaiρhρgρh⁻¹” pada “Conjugacy invariance”.
- **Poin bahasan:** • menulis ρ(hgh⁻¹)=ρhρgρh⁻¹; • trace sama; • memperoleh class function
- **Definisi & notasi:** Notasi lokal: χ(hgh⁻¹).
- **Rumus & prosedur:** 1) Homomorphism menulis image sebagaiρhρgρh⁻¹. 2) Cyclic trace mereduksi ke trρg, sehingga χ class function.
- **Contoh & latihan:** Pada S3 cukup tiga values dengan class labels.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01B, B31-09A; Pemakai: B31-09C, B31-09D; Orientasi: Pemeriksaan Bab pada B31-09E; Catatan: Titik verifikasi Bab: Dual inverse transpose memberi tr A⁻¹=conj tr A pada finite-order complex matrices.

</details>

<details>
<summary><strong>C. Karakter direct sum</strong></summary>

**Catatan:** Trace menghapus basis, namun class order dan sizes tetap data wajib.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Trace block diagonal ialah jumlah traces kedua blocks” pada “Karakter direct sum”.
- **Poin bahasan:** • memakai trace block diagonal; • memperolehχ_(V⊕W)=χV+χW; • degree χ(1)=dim V
- **Definisi & notasi:** Notasi lokal: χ_(V⊕W) dan χ(1).
- **Rumus & prosedur:** 1) Trace block diagonal ialah jumlah traces kedua blocks. 2) Pada identity, tr I=dim V; untuk permutation S3 trace adalah jumlah fixed points.
- **Contoh & latihan:** Permutation S3 character(3, 1, 0). Classes S3 berukuran1, 3, 2. Standard trace row(2, 0, −1), permutation row(3, 1, 0), dan trivial row(1, 1, 1). Subtraction permutation−trivial menghasilkan standard; identity values mencocokkan dimensions.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01B, B31-09A, B31-09B; Pemakai: B31-09D, B31-09E, B31-14A, B31-14B, B31-14C, B31-14D, B31-14E, B31-14F; Orientasi: Pemeriksaan Bab pada B31-09E; Catatan: Titik verifikasi Bab: Dual inverse transpose memberi tr A⁻¹=conj tr A pada finite-order complex matrices.

</details>

<details>
<summary><strong>D. Karakter tensor dan dual</strong></summary>

**Catatan:** Trace menghapus basis, namun class order dan sizes tetap data wajib.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Trace A⊗B=Σij AiiBjj=tr A tr B” pada “Karakter tensor dan dual”.
- **Poin bahasan:** • memakai trace Kronecker product; • χtensor=χVχW; • dual character conjugate karena finite order
- **Definisi & notasi:** Notasi lokal: χtensor dan χdual.
- **Rumus & prosedur:** 1) Trace A⊗B=Σij AiiBjj=tr A tr B. 2) Dual inverse transpose memberi tr A⁻¹=conj tr A pada finite-order complex matrices.
- **Contoh & latihan:** Standard S3(2, 0, −1) tensor sign tetap sama.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B29-08D, B31-01B, B31-04D, B31-09A, B31-09B, B31-09C; Pemakai: B31-09E; Orientasi: Pemeriksaan Bab pada B31-09E; Catatan: Titik verifikasi Bab: Dual inverse transpose memberi tr A⁻¹=conj tr A pada finite-order complex matrices.

</details>

<details>
<summary><strong>E. Character bukan vector eigenbasis</strong></summary>

**Catatan:** Trace menghapus basis, namun class order dan sizes tetap data wajib.

**Brief:**
- **Tujuan:** Pembaca mampu memilih A dan P⁻¹AP dengan P nontrivial; traces sama tetapi coordinate eigenvectors berubah dan memeriksa alasannya pada “Character bukan vector eigenbasis”.
- **Poin bahasan:** • membedakan trace values dan eigenvectors; • memberi dua matrices conjugate dengan basis berbeda; • menyebut finite complex equivalence theorem belum dibuktikan
- **Definisi & notasi:** Notasi lokal: Trace versus eigenvectors.
- **Rumus & prosedur:** 1) Ambil A dan P⁻¹AP dengan P nontrivial; traces sama tetapi coordinate eigenvectors berubah. 2) Jadi character bukan daftar eigenvectors; equivalence ditentukan setelah multiplicity theorem.
- **Contoh & latihan:** Claim karakter menentukan representation ditunda sampai orthogonality.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-01B, B31-09A, B31-09C, B31-09D; Pemakai: B31-10A, B31-10B, B31-10C, B31-10D, B31-10E; Orientasi: Integrasi hasil dan batas Bab: Karakter sebagai class function; Catatan: Titik verifikasi Bab: Dual inverse transpose memberi tr A⁻¹=conj tr A pada finite-order complex matrices.

</details>

</details>

<details>
<summary><strong>Bab 10: Inner product dan Hom averaging</strong></summary>

**Catatan:** Inner product karakter muncul sebagai trace projector pada Hom. Definisi Bab: 〈χ, ψ〉=Σg conjχ(g)ψ(g)/∣G∣=Σkelas size(C)conjχ(c)ψ(c)/∣G∣. Batas Bab: C, finite dimension; bobot kelas tidak boleh dihapus.

<details>
<summary><strong>A. Weighted sum</strong></summary>

**Catatan:** Inner product karakter muncul sebagai trace projector pada Hom.

**Brief:**
- **Tujuan:** Pembaca mampu memecah G menjadi disjoint conjugacy classes dan memeriksa alasannya pada “Weighted sum”.
- **Poin bahasan:** • mengelompokkan sum per conjugacy class; • memakai class functions; • menentukan urutan rows
- **Definisi & notasi:** Notasi lokal: 〈χ, ψ〉=Σg conjχ(g)ψ(g)/∣G∣.
- **Rumus & prosedur:** 1) Pecah G menjadi disjoint conjugacy classes. 2) Class functions constant pada tiap class, sehingga kontribusi class C ialah size(C)conjχ(c)ψ(c).
- **Contoh & latihan:** Untuk S3 weights(1, 3, 2)/6. Weighted norm standard=(1·4+3·0+2·1)/6=1. Pairing trivial dengan standard=(2+0−2)/6=0. Raw unweighted sum tidak memberi hasil ini; class sizes wajib dalam normalized product.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-05B, B31-05E, B31-09E; Pemakai: B31-10B, B31-10C, B31-10D, B31-10E; Orientasi: Pemeriksaan Bab pada B31-10E; Catatan: Titik verifikasi Bab: Untuk trivial⊕sign C2, commutant diagonal dimension2 / untuk irrep dimension1 oleh Schur.

</details>

<details>
<summary><strong>B. Character Hom</strong></summary>

**Catatan:** Inner product karakter muncul sebagai trace projector pada Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Character aksi Hom ialahχV(g⁻¹)χW(g)” pada “Character Hom”.
- **Poin bahasan:** • memakai Hom≅V*⊗W; • memperolehχHom(g)=conjχV(g)χW(g); • menerapkan trace average
- **Definisi & notasi:** Notasi lokal: Hom(V, W)≅V*⊗W.
- **Rumus & prosedur:** 1) Character aksi Hom ialahχV(g⁻¹)χW(g). 2) Atas C, χV(g⁻¹)=conjχV(g), memberi integrand inner product.
- **Contoh & latihan:** Hom invariants adalah intertwiner space. Weighted norm standard=(1·4+3·0+2·1)/6=1. Pairing trivial dengan standard=(2+0−2)/6=0. Raw unweighted sum tidak memberi hasil ini; class sizes wajib dalam normalized product.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-05B, B31-05E, B31-09E, B31-10A; Pemakai: B31-10C, B31-10D, B31-10E; Orientasi: Pemeriksaan Bab pada B31-10E; Catatan: Titik verifikasi Bab: Untuk trivial⊕sign C2, commutant diagonal dimension2 / untuk irrep dimension1 oleh Schur.

</details>

<details>
<summary><strong>C. Trace projector</strong></summary>

**Catatan:** Inner product karakter muncul sebagai trace projector pada Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “EH²=EH sehingga Hom=Im EH⊕ker EH, diagonal eigenvalues1, 0” pada “Trace projector”.
- **Poin bahasan:** • memakai E²=E sehingga eigenvalues0, 1; • trace E=rank E; • memperoleh〈χV, χW〉=dim HomG(V, W)
- **Definisi & notasi:** Notasi lokal: EH average di Hom.
- **Rumus & prosedur:** 1) EH²=EH sehingga Hom=Im EH⊕ker EH, diagonal eigenvalues1, 0. 2) Trace EH=rank EH=dim HomG(V, W); gunakan linearitas trace untuk character sum.
- **Contoh & latihan:** Equality integers sebagai bilangan kompleks, tidak cuma modulo p.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-05B, B31-05E, B31-09E, B31-10A, B31-10B; Pemakai: B31-10D, B31-10E, B31-11A, B31-11B, B31-11C, B31-11D, B31-11E, B31-17A, B31-17B, B31-17C, B31-17D, B31-17E; Orientasi: Pemeriksaan Bab pada B31-10E; Catatan: Titik verifikasi Bab: Untuk trivial⊕sign C2, commutant diagonal dimension2 / untuk irrep dimension1 oleh Schur.

</details>

<details>
<summary><strong>D. Norm karakter</strong></summary>

**Catatan:** Inner product karakter muncul sebagai trace projector pada Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Hom trace formula memberi dim EndG(V)” pada “Norm karakter”.
- **Poin bahasan:** • mengkhususkan V=W; • memperoleh dim EndG(V); • menguji irrep dan reducible
- **Definisi & notasi:** Notasi lokal: 〈χV, χV〉.
- **Rumus & prosedur:** 1) Hom trace formula memberi dim EndG(V). 2) Untuk trivial⊕sign C2, commutant diagonal dimension2; untuk irrep dimension1 oleh Schur.
- **Contoh & latihan:** Trivial⊕sign C2 norm²2, irrep norm²1. Weighted norm standard=(1·4+3·0+2·1)/6=1. Pairing trivial dengan standard=(2+0−2)/6=0. Raw unweighted sum tidak memberi hasil ini; class sizes wajib dalam normalized product.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-05B, B31-05E, B31-09E, B31-10A, B31-10B, B31-10C; Pemakai: B31-11D; Orientasi: Pemeriksaan Bab pada B31-10E; Catatan: Titik verifikasi Bab: Untuk trivial⊕sign C2, commutant diagonal dimension2 / untuk irrep dimension1 oleh Schur.

</details>

<details>
<summary><strong>E. Salah bobot class</strong></summary>

**Catatan:** Inner product karakter muncul sebagai trace projector pada Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Raw sum trivial×standard=2+0−1=1” pada “Salah bobot class”.
- **Poin bahasan:** • menghitung dot product tanpa sizes; • membandingkan weighted product; • memberi contradiction orthogonality
- **Definisi & notasi:** Notasi lokal: S3 weights(1, 3, 2).
- **Rumus & prosedur:** 1) Raw sum trivial×standard=2+0−1=1. 2) Weighted sum=1·2+3·0+2·(−1)=0; division6 memberi orthogonality.
- **Contoh & latihan:** Pada S3, trivial versus standard raw sum1, bobot sum0.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-05B, B31-05E, B31-09E, B31-10A, B31-10B, B31-10C; Pemakai: B31-14D; Orientasi: Integrasi hasil dan batas Bab: Inner product dan Hom averaging; Catatan: Titik verifikasi Bab: Untuk trivial⊕sign C2, commutant diagonal dimension2 / untuk irrep dimension1 oleh Schur.

</details>

</details>

<details>
<summary><strong>Bab 11: Orthogonality dan multiplicity</strong></summary>

**Catatan:** Schur plus Hom formula membuktikan theorem,bukan sekadar cek tabel. Definisi Bab: χi irreducible complex characters; V≅⊕miVi. Batas Bab: Multiplicity nonnegative integer untuk actual characters, bukan semua class functions.

<details>
<summary><strong>A. Row orthogonality</strong></summary>

**Catatan:** Schur plus Hom formula membuktikan theorem, bukan sekadar cek tabel.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Schur memberi Hom dimension0 jika nonisomorphic dan1 jika same type” pada “Row orthogonality”.
- **Poin bahasan:** • menggabungkan dim Hom dari Schur; • memperoleh〈χi, χj〉=δij; • menyatakan all hypotheses
- **Definisi & notasi:** Notasi lokal: Vi, Vj irreps.
- **Rumus & prosedur:** 1) Schur memberi Hom dimension0 jika nonisomorphic dan1 jika same type. 2) Hom trace formula mengubah dimensions itu menjadi〈χi, χj〉=δij.
- **Contoh & latihan:** Nonisomorphic labels diperlukan. Character standard tensor square(4, 0, 1) mempunyai multiplicities1, 1, 1 terhadap trivial, sign, standard. Dimension check1+1+2=4. Product character theorem dan orthogonality, tidak inspeksi eigenbasis, memberi decomposition.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08A, B31-10C; Pemakai: B31-11B, B31-11C, B31-11D, B31-11E, B31-14A, B31-14B, B31-14C, B31-14D, B31-14E, B31-14F, B31-19A, B31-19B, B31-19C, B31-19D, B31-19E; Orientasi: Pemeriksaan Bab pada B31-11E; Catatan: Titik verifikasi Bab: Jika norm²1, tepat satu mi=1 dan lainnya0, sehingga V irreducible.

</details>

<details>
<summary><strong>B. Extract multiplicity</strong></summary>

**Catatan:** Schur plus Hom formula membuktikan theorem, bukan sekadar cek tabel.

**Brief:**
- **Tujuan:** Pembaca mampu memilih inner product denganχj dan pakai linearitas dan memeriksa alasannya pada “Extract multiplicity”.
- **Poin bahasan:** • mengembangkanχV=Σmiχi; • mengambil inner product denganχj; • mendapatkan mj
- **Definisi & notasi:** Notasi lokal: χV=Σi miχi.
- **Rumus & prosedur:** 1) Ambil inner product denganχj dan pakai linearitas. 2) Orthogonality membuat semua terms kecuali j nol, sehingga mj=〈χj, χV〉.
- **Contoh & latihan:** Permutation S3 memberi multiplicities1, 0, 1. Character standard tensor square(4, 0, 1) mempunyai multiplicities1, 1, 1 terhadap trivial, sign, standard. Dimension check1+1+2=4. Product character theorem dan orthogonality, tidak inspeksi eigenbasis, memberi decomposition.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08A, B31-10C, B31-11A; Pemakai: B31-11C, B31-11D, B31-11E, B31-12A, B31-12B, B31-12C, B31-12D, B31-12E; Orientasi: Pemeriksaan Bab pada B31-11E; Catatan: Titik verifikasi Bab: Jika norm²1, tepat satu mi=1 dan lainnya0, sehingga V irreducible.

</details>

<details>
<summary><strong>C. Uniqueness dekomposisi</strong></summary>

**Catatan:** Schur plus Hom formula membuktikan theorem, bukan sekadar cek tabel.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Inner product tiapχi memberi multiplicities sama” pada “Uniqueness dekomposisi”.
- **Poin bahasan:** • memakai multiplicities dari character; • Schur dan complete reducibility; • equivalence iff equal character
- **Definisi & notasi:** Notasi lokal: V, W semisimple denganχV=χW.
- **Rumus & prosedur:** 1) Inner product tiapχi memberi multiplicities sama. 2) Pairkan copies Vi lewat isomorphisms dan direct sum maps; V≅W tanpa canonical embedded splitting.
- **Contoh & latihan:** Ini tidak menjadikan embedded copies canonical. Character standard tensor square(4, 0, 1) mempunyai multiplicities1, 1, 1 terhadap trivial, sign, standard. Dimension check1+1+2=4. Product character theorem dan orthogonality, tidak inspeksi eigenbasis, memberi decomposition.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08A, B31-10C, B31-11A, B31-11B; Pemakai: B31-11D; Orientasi: Pemeriksaan Bab pada B31-11E; Catatan: Titik verifikasi Bab: Jika norm²1, tepat satu mi=1 dan lainnya0, sehingga V irreducible.

</details>

<details>
<summary><strong>D. Irreducibility norm criterion</strong></summary>

**Catatan:** Schur plus Hom formula membuktikan theorem, bukan sekadar cek tabel.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Decompose V dan hitung norm²χV=Σmi²” pada “Irreducibility norm criterion”.
- **Poin bahasan:** • memakai Σmi² untuk norm²; • bila V nonzero norm²1 maka satu copy satu irrep; • menyatakan actual representation
- **Definisi & notasi:** Notasi lokal: V≠0 actual representation.
- **Rumus & prosedur:** 1) Decompose V dan hitung norm²χV=Σmi². 2) Jika norm²1, tepat satu mi=1 dan lainnya0, sehingga V irreducible.
- **Contoh & latihan:** Class function bernorm1 belum otomatis character.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08A, B31-10C, B31-10D, B31-11A, B31-11B, B31-11C; Pemakai: B31-14D; Orientasi: Pemeriksaan Bab pada B31-11E; Catatan: Titik verifikasi Bab: Jika norm²1, tepat satu mi=1 dan lainnya0, sehingga V irreducible.

</details>

<details>
<summary><strong>E. Tensor decomposition via characters</strong></summary>

**Catatan:** Schur plus Hom formula membuktikan theorem, bukan sekadar cek tabel.

**Brief:**
- **Tujuan:** Pembaca mampu mengalikan class values entrywise dan memeriksa alasannya pada “Tensor decomposition via characters”.
- **Poin bahasan:** • mengalikan characters; • mengambil weighted products; • memeriksa dimension sum
- **Definisi & notasi:** Notasi lokal: χ_(V⊗W)=χVχW.
- **Rumus & prosedur:** 1) Multiply class values entrywise. 2) Ambil weighted inner products dengan tiap irrep dan cekΣmi di=dim V dim W untuk decomposition.
- **Contoh & latihan:** Standard⊗standard S3=trivial⊕sign⊕standard.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08A, B31-10C, B31-11A, B31-11B; Pemakai: B31-14E; Orientasi: Integrasi hasil dan batas Bab: Orthogonality dan multiplicity; Catatan: Titik verifikasi Bab: Jika norm²1, tepat satu mi=1 dan lainnya0, sehingga V irreducible.

</details>

</details>

<details>
<summary><strong>Bab 12: Regular representation</strong></summary>

**Catatan:** Setiap irrep muncul dan multiplicity sama dimension. Definisi Bab: A=C[G], basis eg; left regular action Lh eg=e_hg. Batas Bab: Left/right action conventions dibedakan.

<details>
<summary><strong>A. Regular character</strong></summary>

**Catatan:** Setiap irrep muncul dan multiplicity sama dimension.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Lh eg=e_hg fixed iff h=1” pada “Regular character”.
- **Poin bahasan:** • menghitung fixed basis vectors left translation; • hanya identity mempunyai fixed; • χreg=(∣G∣, 0, ..., 0)
- **Definisi & notasi:** Notasi lokal: A=C[G] left regular.
- **Rumus & prosedur:** 1) Lh eg=e_hg fixed iff h=1. 2) Trace permutation matrix∣G∣ pada1 dan0 selainnya, memberi regular character.
- **Contoh & latihan:** S3 row(6, 0, 0). Regular S3 row(6, 0, 0) memberi multiplicities1, 1, 2 melalui identity-only weighted sum. Dimensions1²+1²+2²=6. Setiap irrep muncul karena cyclic image C[G]→V onto dan Maschke splits kernel.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11B; Pemakai: B31-12B, B31-12C, B31-12D, B31-12E; Orientasi: Pemeriksaan Bab pada B31-12E; Catatan: Titik verifikasi Bab: Dim A=∣G∣ dan tiap block dimension di², sehinggaΣdi²=∣G∣.

</details>

<details>
<summary><strong>B. Setiap irrep quotient regular</strong></summary>

**Catatan:** Setiap irrep muncul dan multiplicity sama dimension.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Image F invariant nonzero sehingga seluruh V” pada “Setiap irrep quotient regular”.
- **Poin bahasan:** • memilih v≠0 di irrep V; • map A→V, a↦av onto; • Maschke memberi summand
- **Definisi & notasi:** Notasi lokal: v≠0 di irrep V, F:A→V, a↦av.
- **Rumus & prosedur:** 1) Image F invariant nonzero sehingga seluruh V. 2) Maschke memisah kernel, jadi V muncul sebagai summand regular; jumlah types finite.
- **Contoh & latihan:** Finite list irreps karena regular finite-dimensional. Regular S3 row(6, 0, 0) memberi multiplicities1, 1, 2 melalui identity-only weighted sum. Dimensions1²+1²+2²=6. Setiap irrep muncul karena cyclic image C[G]→V onto dan Maschke splits kernel.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11B, B31-12A; Pemakai: B31-12C, B31-12D, B31-12E; Orientasi: Pemeriksaan Bab pada B31-12E; Catatan: Titik verifikasi Bab: Dim A=∣G∣ dan tiap block dimension di², sehinggaΣdi²=∣G∣.

</details>

<details>
<summary><strong>C. Multiplicity regular</strong></summary>

**Catatan:** Setiap irrep muncul dan multiplicity sama dimension.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Inner product denganχi hanya kontribusi identity” pada “Multiplicity regular”.
- **Poin bahasan:** • memasukkanχreg ke inner product; • memperoleh mi=χi(1)=di; • menulis regular decomposition
- **Definisi & notasi:** Notasi lokal: χreg=(∣G∣, 0, …, 0).
- **Rumus & prosedur:** 1) Inner product denganχi hanya kontribusi identity. 2) Multiplicity=(∣G∣/∣G∣)χi(1)=di.
- **Contoh & latihan:** S3 regular=1⊕sign⊕2standard. Regular S3 row(6, 0, 0) memberi multiplicities1, 1, 2 melalui identity-only weighted sum. Dimensions1²+1²+2²=6. Setiap irrep muncul karena cyclic image C[G]→V onto dan Maschke splits kernel.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11B, B31-12A, B31-12B; Pemakai: B31-12D, B31-12E; Orientasi: Pemeriksaan Bab pada B31-12E; Catatan: Titik verifikasi Bab: Dim A=∣G∣ dan tiap block dimension di², sehinggaΣdi²=∣G∣.

</details>

<details>
<summary><strong>D. Sum squares dimensions</strong></summary>

**Catatan:** Setiap irrep muncul dan multiplicity sama dimension.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi dimension decomposition regular dan memeriksa alasannya pada “Sum squares dimensions”.
- **Poin bahasan:** • mengevaluasi regular character di1; • memperoleh Σdi²=∣G∣; • memakai sebagai consistency check
- **Definisi & notasi:** Notasi lokal: A≅⊕i Vi^di.
- **Rumus & prosedur:** 1) Evaluasi dimension decomposition regular. 2) Dim A=∣G∣ dan tiap block dimension di², sehinggaΣdi²=∣G∣.
- **Contoh & latihan:** 1²+1²+2²=6.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11B, B31-12A, B31-12B, B31-12C; Pemakai: B31-12E; Orientasi: Pemeriksaan Bab pada B31-12E; Catatan: Titik verifikasi Bab: Dim A=∣G∣ dan tiap block dimension di², sehinggaΣdi²=∣G∣.

</details>

<details>
<summary><strong>E. Endomorphism regular</strong></summary>

**Catatan:** Setiap irrep muncul dan multiplicity sama dimension.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “A-linearity memberi T(a)=aT(1)=ab” pada “Endomorphism regular”.
- **Poin bahasan:** • setiap A-linear endomorphism ditentukan image1; • ia right multiplication; • composition membalik product
- **Definisi & notasi:** Notasi lokal: T∈End_A(A), b=T(1).
- **Rumus & prosedur:** 1) A-linearity memberi T(a)=aT(1)=ab. 2) Rb∘Rc=R_cb, maka correspondence b↦Rb anti-isomorphism A→End_A(A).
- **Contoh & latihan:** End_A(A)≅A^op.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11B, B31-12A, B31-12B, B31-12C, B31-12D; Pemakai: B31-13A, B31-13B, B31-13C, B31-13D, B31-13E; Orientasi: Integrasi hasil dan batas Bab: Regular representation; Catatan: Titik verifikasi Bab: Dim A=∣G∣ dan tiap block dimension di², sehinggaΣdi²=∣G∣.

</details>

</details>

<details>
<summary><strong>Bab 13: Banyaknya irreps dan completeness tabel</strong></summary>

**Catatan:** Pusat group algebra menghitung kelas dan banyak blok secara independen. Definisi Bab: Z(A) center C[G]; class sums zC=Σg∈C g; irreps V1, ..., Vr. Batas Bab: Tidak mengasumsikan theorem jumlah irreps saat membuktikannya.

<details>
<summary><strong>A. Basis class sums</strong></summary>

**Catatan:** Pusat group algebra menghitung kelas dan banyak blok secara independen.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Equality hah⁻¹=a memaksa coefficients constant tiap conjugacy orbit” pada “Basis class sums”.
- **Poin bahasan:** • membandingkan coefficients h a h⁻¹=a; • coefficients konstan per kelas; • class sums independent
- **Definisi & notasi:** Notasi lokal: a=Σg ag g central.
- **Rumus & prosedur:** 1) Equality hah⁻¹=a memaksa coefficients constant tiap conjugacy orbit. 2) Class sums disjoint supports memberi independent spanning basis Z(A).
- **Contoh & latihan:** dim Z(C[S3])=3. S3 punya tiga conjugacy classes, jadi class sums memberi center dimension3. Regular decomposition memberi commutant C×C×M2(C), center dimension3. Equality ini menjustifikasi tiga irreps exhaustive, bukan mengasumsikan rows tabel lengkap.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-08E, B31-12E; Pemakai: B31-13B, B31-13C, B31-13D; Orientasi: Pemeriksaan Bab pada B31-13E; Catatan: Titik verifikasi Bab: r=k orthonormal characters independent, sehingga basis CF(G).

</details>

<details>
<summary><strong>B. Center commutant regular</strong></summary>

**Catatan:** Pusat group algebra menghitung kelas dan banyak blok secara independen.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan regular decomposition dan block form Schur dan memeriksa alasannya pada “Center commutant regular”.
- **Poin bahasan:** • memakai A^op≅End_A(A); • dekomposisi regular dan Schur memberi∏M_di(C); • center tiap block satu dimensi
- **Definisi & notasi:** Notasi lokal: End_A(A)≅∏i M_di(C).
- **Rumus & prosedur:** 1) Gunakan regular decomposition dan block form Schur. 2) Center setiap matrix block scalar, jadi dimension center r, sama center A^op.
- **Contoh & latihan:** Maka dim Z(A)=r. S3 punya tiga conjugacy classes, jadi class sums memberi center dimension3. Regular decomposition memberi commutant C×C×M2(C), center dimension3. Equality ini menjustifikasi tiga irreps exhaustive, bukan mengasumsikan rows tabel lengkap.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-08E, B31-12E, B31-13A; Pemakai: B31-13C, B31-13D, B31-19A, B31-19B, B31-19C, B31-19D, B31-19E; Orientasi: Pemeriksaan Bab pada B31-13E; Catatan: Titik verifikasi Bab: r=k orthonormal characters independent, sehingga basis CF(G).

</details>

<details>
<summary><strong>C. Jumlah irrep sama kelas</strong></summary>

**Catatan:** Class count dibandingkan dengan center commutant regular; completeness tidak diasumsikan ketika membangun daftar irreps.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Class sums memberi dim Z(A)=k” pada “Jumlah irrep sama kelas”.
- **Poin bahasan:** • menyamakan dua perhitungan dim center; • memperoleh r=jumlah conjugacy classes; • menutup completeness
- **Definisi & notasi:** Notasi lokal: r jumlah irreps, k jumlah classes.
- **Rumus & prosedur:** 1) Class sums memberi dim Z(A)=k. 2) Opposite-algebra/commutant computation memberi dimension r, sehingga r=k tanpa asumsi completeness sebelumnya.
- **Contoh & latihan:** Tiga rows orthonormal S3 telah exhaustive. S3 punya tiga conjugacy classes, jadi class sums memberi center dimension3. Regular decomposition memberi commutant C×C×M2(C), center dimension3. Equality ini menjustifikasi tiga irreps exhaustive, bukan mengasumsikan rows tabel lengkap.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-08E, B31-12E, B31-13A, B31-13B; Pemakai: B31-13D, B31-13E, B31-14A, B31-14B, B31-14C, B31-14D, B31-14E, B31-14F; Orientasi: Pemeriksaan Bab pada B31-13E; Catatan: Titik verifikasi Bab: r=k orthonormal characters independent, sehingga basis CF(G).

</details>

<details>
<summary><strong>D. Characters basis class functions</strong></summary>

**Catatan:** Pusat group algebra menghitung kelas dan banyak blok secara independen.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Nilai per class membuat dim CF(G)=k” pada “Characters basis class functions”.
- **Poin bahasan:** • memakai row orthogonality untuk independence; • jumlah rows sama dimension class functions; • memperoleh spanning
- **Definisi & notasi:** Notasi lokal: CF(G) complex class functions.
- **Rumus & prosedur:** 1) Nilai per class membuat dim CF(G)=k. 2) r=k orthonormal characters independent, sehingga basis CF(G).
- **Contoh & latihan:** Setiap class function ekspansi kompleks, bukan selalu actual character.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-08E, B31-12E, B31-13A, B31-13B, B31-13C; Pemakai: B31-13E; Orientasi: Pemeriksaan Bab pada B31-13E; Catatan: Titik verifikasi Bab: r=k orthonormal characters independent, sehingga basis CF(G).

</details>

<details>
<summary><strong>E. Column orthogonality</strong></summary>

**Catatan:** Pusat group algebra menghitung kelas dan banyak blok secara independen.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Row orthogonality memberi UU*=I pada square matrix U” pada “Column orthogonality”.
- **Poin bahasan:** • menulis weighted square character matrix U; • rows unitary dan square; • columns unitary juga
- **Definisi & notasi:** Notasi lokal: U_iC=√(size(C)/∣G∣)χi(c).
- **Rumus & prosedur:** 1) Row orthogonality memberi UU*=I pada square matrix U. 2) Maka U*U=I; expand entries untuk column orthogonality dengan centralizer weights.
- **Contoh & latihan:** Σi conjχi(c)χi(d)=0 untuk kelas berbeda, diagonal∣G∣/size(C).
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-08E, B31-12E, B31-13C, B31-13D; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Banyaknya irreps dan completeness tabel; Catatan: Titik verifikasi Bab: r=k orthonormal characters independent, sehingga basis CF(G).

</details>

</details>

<details>
<summary><strong>Bab 14: Tabel dan matrix S3</strong></summary>

**Catatan:** Matrix konkret dan character decomposition saling memverifikasi. Definisi Bab: r=(123), s=(12); r³=s²=1, srs=r⁻¹; basis plane u=e1−e2, v=e2−e3. Batas Bab: Gunakan convention action permutation ex↦e_gx.

<details>
<summary><strong>A. Plane sum-zero</strong></summary>

**Catatan:** Matrix konkret dan character decomposition saling memverifikasi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Projection ke diagonal ialah(Σxi/3)(1, 1, 1)” pada “Plane sum-zero”.
- **Poin bahasan:** • memisahkan C³=diagonal⊕W; • W invariant; • menghitung character subtraction
- **Definisi & notasi:** Notasi lokal: W={(x1, x2, x3):Σxi=0}.
- **Rumus & prosedur:** 1) Projection ke diagonal ialah(Σxi/3)(1, 1, 1). 2) Kernel W invariant dan complement diagonal; trace subtraction memberi (3, 1, 0)−(1, 1, 1)=(2, 0, −1).
- **Contoh & latihan:** χW=(2, 0, −1). R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]] satisfy R³=S²=I, SRS=R². Traces2, 0, −1 pada identity, transposition, 3-cycle. Weighted norm1 membuktikan standard irrep actual representation.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-09C, B31-11A, B31-13C; Pemakai: B31-14B, B31-14C, B31-14D, B31-14E, B31-14F; Orientasi: Pemeriksaan Bab pada B31-14F; Catatan: Titik verifikasi Bab: Dimensional check1+1+2=4 cocok W⊗W.

</details>

<details>
<summary><strong>B. Matrices generator standard</strong></summary>

**Catatan:** Matrix konkret dan character decomposition saling memverifikasi.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan r=(123):ru=v, rv=−u−v; apply s=(12):su=−u, sv=u+v dan memeriksa alasannya pada “Matrices generator standard”.
- **Poin bahasan:** • menghitung r(u)=v, r(v)=−u−v; • s(u)=−u, s(v)=u+v; • menulis columns
- **Definisi & notasi:** Notasi lokal: u=e1−e2, v=e2−e3.
- **Rumus & prosedur:** 1) Apply r=(123):ru=v, rv=−u−v; apply s=(12):su=−u, sv=u+v. 2) Masukkan coordinates sebagai columns R, S, bukan rows.
- **Contoh & latihan:** R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]].
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-09C, B31-11A, B31-13C, B31-14A; Pemakai: B31-14C, B31-14D, B31-18A, B31-18B, B31-18C, B31-18D, B31-18E; Orientasi: Pemeriksaan Bab pada B31-14F; Catatan: Titik verifikasi Bab: Dimensional check1+1+2=4 cocok W⊗W.

</details>

<details>
<summary><strong>C. Validasi presentation S3</strong></summary>

**Catatan:** Matrix konkret dan character decomposition saling memverifikasi.

**Brief:**
- **Tujuan:** Pembaca mampu mengalikan untuk R³=I, S²=I dan memeriksa alasannya pada “Validasi presentation S3”.
- **Poin bahasan:** • memeriksa R³=I, S²=I, SRS=R⁻¹; • trace R=−1, trace S=0; • membangun representation
- **Definisi & notasi:** Notasi lokal: R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]].
- **Rumus & prosedur:** 1) Multiply untuk R³=I, S²=I. 2) Compute SRS=R²=R⁻¹, sehingga presentation S3 terpenuhi.
- **Contoh & latihan:** Jangan menukar convention permutation tanpa menyesuaikan matrices.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-09C, B31-11A, B31-13C, B31-14A, B31-14B; Pemakai: B31-14D, B31-14F, B31-20A, B31-20B, B31-20C, B31-20D, B31-20E; Orientasi: Pemeriksaan Bab pada B31-14F; Catatan: Titik verifikasi Bab: Dimensional check1+1+2=4 cocok W⊗W.

</details>

<details>
<summary><strong>D. Tiga rows dan Gram</strong></summary>

**Catatan:** Matrix konkret dan character decomposition saling memverifikasi.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung weighted Gram memakai sizes1, 3, 2; diagonal1 dan off-diagonal0 dan memeriksa alasannya pada “Tiga rows dan Gram”.
- **Poin bahasan:** • memakai trivial(1, 1, 1), sign(1, −1, 1), standard(2, 0, −1); • weighted Gram I3; • memakai completeness Bab13
- **Definisi & notasi:** Notasi lokal: Rows1, ε, W pada classes e, t, r.
- **Rumus & prosedur:** 1) Hitung weighted Gram memakai sizes1, 3, 2; diagonal1 dan off-diagonal0. 2) Karena classes tiga dan rows tiga, tabel exhaustive oleh completeness theorem.
- **Contoh & latihan:** Sum dimension squares6. R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]] satisfy R³=S²=I, SRS=R². Traces2, 0, −1 pada identity, transposition, 3-cycle. Weighted norm1 membuktikan standard irrep actual representation.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-09C, B31-10E, B31-11A, B31-11D, B31-13C, B31-14A, B31-14B, B31-14C; Pemakai: B31-14E, B31-14F; Orientasi: Pemeriksaan Bab pada B31-14F; Catatan: Titik verifikasi Bab: Dimensional check1+1+2=4 cocok W⊗W.

</details>

<details>
<summary><strong>E. Dekomposisi standard tensor</strong></summary>

**Catatan:** Matrix konkret dan character decomposition saling memverifikasi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Weighted products dengan1, ε, W masing-masing(4+2)/6=1, (4+2)/6=1, (8−2)/6=1” pada “Dekomposisi standard tensor”.
- **Poin bahasan:** • menghitung product row(4, 0, 1); • inner products1, 1, 1; • mencocokkan dimensions4
- **Definisi & notasi:** Notasi lokal: χW²=(4, 0, 1).
- **Rumus & prosedur:** 1) Weighted products dengan1, ε, W masing-masing(4+2)/6=1, (4+2)/6=1, (8−2)/6=1. 2) Dimensional check1+1+2=4 cocok W⊗W.
- **Contoh & latihan:** W⊗W≅1⊕sign⊕W. R=[[0, −1], [1, −1]], S=[[-1, 1], [0, 1]] satisfy R³=S²=I, SRS=R². Traces2, 0, −1 pada identity, transposition, 3-cycle. Weighted norm1 membuktikan standard irrep actual representation.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-09C, B31-11A, B31-11E, B31-13C, B31-14A, B31-14D; Pemakai: tidak dicatat; Orientasi: Pemeriksaan Bab pada B31-14F; Catatan: Titik verifikasi Bab: Dimensional check1+1+2=4 cocok W⊗W.

</details>

<details>
<summary><strong>F. Tandingan modular S3</strong></summary>

**Catatan:** Matrix konkret dan character decomposition saling memverifikasi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Maschke menggunakan denominator6, yang tidak invertible di char2 atau3” pada “Tandingan modular S3”.
- **Poin bahasan:** • membatasi ordinary table ke char0; • menyatakan average gagal bila char2 atau3; • merujuk Jordan C2 counterexample
- **Definisi & notasi:** Notasi lokal: χordinary S3 dan modular reduction.
- **Rumus & prosedur:** 1) Maschke menggunakan denominator6, yang tidak invertible di char2 atau3. 2) Oleh sebab itu decomposition ordinary tidak diwariskan hanya dengan mereduksi entries tabel.
- **Contoh & latihan:** Tidak mereduksi nilai tabel begitu saja untuk decomposition modular.
- **Batas & asumsi:** Ordinary tabel atas C; contrast hanya field characteristic2 atau3, tanpa teori modular penuh.
- **Keterkaitan:** Alat: B31-09C, B31-11A, B31-13C, B31-14A, B31-14C, B31-14D; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Tabel dan matrix S3; Catatan: Titik verifikasi Bab: Dimensional check1+1+2=4 cocok W⊗W.

</details>

</details>

<details>
<summary><strong>Bab 15: Grup abelian dan cyclic</strong></summary>

**Catatan:** Schur memaksa image commute sebagai scalars pada irrep. Definisi Bab: G finite abelian, complex representations; Cn=〈g〉, ζ primitive nth root. Batas Bab: Tidak memindahkan hasil ke irreducibles real tanpa adjustment.

<details>
<summary><strong>A. Irrep abelian satu dimensi</strong></summary>

**Catatan:** Schur memaksa image commute sebagai scalars pada irrep.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Semua ρg commute denganρh, sehinggaρg∈EndG(Vi)=CI” pada “Irrep abelian satu dimensi”.
- **Poin bahasan:** • tiapρg intertwines karena G abelian; • Schur membuat scalar; • invariant setiap line; • irreducibility memaksa dimension1
- **Definisi & notasi:** Notasi lokal: G abelian, Vi complex irrep.
- **Rumus & prosedur:** 1) Semua ρg commute denganρh, sehinggaρg∈EndG(Vi)=CI. 2) Setiap line invariant; irreducibility memaksa dim Vi=1.
- **Contoh & latihan:** Untuk C3 tiga complex irreps, bukan real rotation2 sebagai complex irrep.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08B; Pemakai: B31-15B, B31-15C, B31-15D, B31-15E; Orientasi: Pemeriksaan Bab pada B31-15E; Catatan: Titik verifikasi Bab: Tiap irrep line, memilih basis satu vector per line membuat semuaρg diagonal sekaligus.

</details>

<details>
<summary><strong>B. Karakter cyclic eksplisit</strong></summary>

**Catatan:** Schur memaksa image commute sebagai scalars pada irrep.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan ρj(g)=ζj; relation gⁿ=1 terpenuhi dan memeriksa alasannya pada “Karakter cyclic eksplisit”.
- **Poin bahasan:** • mengirim generator keζj; • menurunkanχj(g^a)=ζ^(ja); • memperoleh n maps
- **Definisi & notasi:** Notasi lokal: Cn=〈g〉, ζ primitive n.
- **Rumus & prosedur:** 1) Set ρj(g)=ζj; relation gⁿ=1 terpenuhi. 2) Homomorphism memberiχj(g^a)=ζ^(ja), untuk j modulo n.
- **Contoh & latihan:** j=0, ..., n−1. Pada C3, ζ³=1, ζ≠1. Character rows(1, 1, 1), (1, ζ, ζ²), (1, ζ², ζ); sum1+ζ+ζ²=0 memberi orthogonality. Tensor χ1⊗χ1=χ2 dan dualχ1*=χ2.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08B, B31-15A; Pemakai: B31-15C, B31-15D, B31-15E, B31-18A, B31-18B, B31-18C, B31-18D, B31-18E; Orientasi: Pemeriksaan Bab pada B31-15E; Catatan: Titik verifikasi Bab: Tiap irrep line, memilih basis satu vector per line membuat semuaρg diagonal sekaligus.

</details>

<details>
<summary><strong>C. Orthogonality geometric sum</strong></summary>

**Catatan:** Schur memaksa image commute sebagai scalars pada irrep.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jika i≠j, q≠1 dan(1−q)Σa=0..n−1 q^a=1−qⁿ=0” pada “Orthogonality geometric sum”.
- **Poin bahasan:** • menghitung Σa ζ^((i−j)a); • nol bila i≠j; • memperoleh norm1
- **Definisi & notasi:** Notasi lokal: q=ζ^(i−j).
- **Rumus & prosedur:** 1) Jika i≠j, q≠1 dan(1−q)Σa=0..n−1 q^a=1−qⁿ=0. 2) Maka sum0; jika i=j, sum n, memberi normalized inner productδij.
- **Contoh & latihan:** Untuk C2 rows(1, 1), (1, −1). Pada C3, ζ³=1, ζ≠1. Character rows(1, 1, 1), (1, ζ, ζ²), (1, ζ², ζ); sum1+ζ+ζ²=0 memberi orthogonality. Tensor χ1⊗χ1=χ2 dan dualχ1*=χ2.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08B, B31-15A, B31-15B; Pemakai: B31-15D; Orientasi: Pemeriksaan Bab pada B31-15E; Catatan: Titik verifikasi Bab: Tiap irrep line, memilih basis satu vector per line membuat semuaρg diagonal sekaligus.

</details>

<details>
<summary><strong>D. Diagonalization representations abelian</strong></summary>

**Catatan:** Schur memaksa image commute sebagai scalars pada irrep.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Maschke memberi decomposition irreps” pada “Diagonalization representations abelian”.
- **Poin bahasan:** • memakai complete reducibility satu-dimensional; • memperoleh simultaneous eigenbasis; • menegaskan finite complex setting
- **Definisi & notasi:** Notasi lokal: V complex rep finite abelian.
- **Rumus & prosedur:** 1) Maschke memberi decomposition irreps. 2) Tiap irrep line, memilih basis satu vector per line membuat semuaρg diagonal sekaligus.
- **Contoh & latihan:** Semua matrices dapat didiagonal secara serentak. Pada C3, ζ³=1, ζ≠1. Character rows(1, 1, 1), (1, ζ, ζ²), (1, ζ², ζ); sum1+ζ+ζ²=0 memberi orthogonality. Tensor χ1⊗χ1=χ2 dan dualχ1*=χ2.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08B, B31-15A, B31-15B, B31-15C; Pemakai: tidak dicatat; Orientasi: Pemeriksaan Bab pada B31-15E; Catatan: Titik verifikasi Bab: Tiap irrep line, memilih basis satu vector per line membuat semuaρg diagonal sekaligus.

</details>

<details>
<summary><strong>E. Dual dan tensor cyclic</strong></summary>

**Catatan:** Schur memaksa image commute sebagai scalars pada irrep.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Product valuesζ^(ia)ζ^(ja)=ζ^((i+j)a)” pada “Dual dan tensor cyclic”.
- **Poin bahasan:** • menambahkan indices modulo n untuk tensor; • menegasi index dual; • mengenali trivial index
- **Definisi & notasi:** Notasi lokal: χi⊗χj, χi* untuk Cn.
- **Rumus & prosedur:** 1) Product valuesζ^(ia)ζ^(ja)=ζ^((i+j)a). 2) Inverse element givesζ^(−ia); indices tensor ditambah dan dual dinegasi modulo n.
- **Contoh & latihan:** χ1⊗χ2=χ0 pada C3.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07B, B31-08B, B31-15A, B31-15B; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Grup abelian dan cyclic; Catatan: Titik verifikasi Bab: Tiap irrep line, memilih basis satu vector per line membuat semuaρg diagonal sekaligus.

</details>

</details>

<details>
<summary><strong>Bab 16: Induksi melalui cosets</strong></summary>

**Catatan:** Induced representation dibangun sebagai balanced tensor,bukan formula karakter tanpa ruang. Definisi Bab: H≤G, W H-module; Ind_H^G W=C[G]⊗_(C[H])W; gh⊗w=g⊗hw. Batas Bab: H finite index otomatis; balanced module tensor dirujuk Buku26 dengan konstruksi lokal.

<details>
<summary><strong>A. Balanced quotient induction</strong></summary>

**Catatan:** Induced representation dibangun sebagai balanced tensor, bukan formula karakter tanpa ruang.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Quotient symbols linear di w oleh gh⊗w−g⊗hw” pada “Balanced quotient induction”.
- **Poin bahasan:** • mengambil free symbols g⊗w linear di w; • memaksakan gh⊗w=g⊗hw; • G aksi left multiplication well-defined
- **Definisi & notasi:** Notasi lokal: Ind W=C[G]⊗_(C[H])W.
- **Rumus & prosedur:** 1) Quotient symbols linear di w oleh gh⊗w−g⊗hw. 2) Left multiplication a sends relation ke agh⊗w−ag⊗hw, sehingga aksi G turun.
- **Contoh & latihan:** Left cosets gH dipakai. H=〈(12)〉≤S3 index3. Ind trivial mempunyai basis tiga cosets dan permutation action. Dimensions[G:H]·1=3; images generator memberi permutation matrices, dan character counts fixed cosets(3, 1, 0).
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B29-03B, B31-03B; Pemakai: B31-16B, B31-16C, B31-16D, B31-16E; Orientasi: Pemeriksaan Bab pada B31-16E; Catatan: Titik verifikasi Bab: Left action permutes basis via g′g, tepat left regular module.

</details>

<details>
<summary><strong>B. Coset basis induction</strong></summary>

**Catatan:** Induced representation dibangun sebagai balanced tensor, bukan formula karakter tanpa ruang.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Setiap g uniquely t h, sehingga C[G]=⊕t tC[H] sebagai right module” pada “Coset basis induction”.
- **Poin bahasan:** • memilih left coset representatives t; • decomposition C[G]=⊕t tC[H]; • memperoleh⊕t t⊗W
- **Definisi & notasi:** Notasi lokal: t representatives left cosets G/H.
- **Rumus & prosedur:** 1) Setiap g uniquely t h, sehingga C[G]=⊕t tC[H] sebagai right module. 2) Tensor tiap summand dengan W memberi⊕t W dan dimension[G:H]dim W.
- **Contoh & latihan:** dim Ind=[G:H]dim W. H=〈(12)〉≤S3 index3. Ind trivial mempunyai basis tiga cosets dan permutation action. Dimensions[G:H]·1=3; images generator memberi permutation matrices, dan character counts fixed cosets(3, 1, 0).
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B29-03B, B31-03B, B31-16A; Pemakai: B31-16C, B31-16D, B31-16E, B31-17A, B31-17B, B31-17C, B31-17D, B31-17E; Orientasi: Pemeriksaan Bab pada B31-16E; Catatan: Titik verifikasi Bab: Left action permutes basis via g′g, tepat left regular module.

</details>

<details>
<summary><strong>C. Matrix action cosets</strong></summary>

**Catatan:** Induced representation dibangun sebagai balanced tensor, bukan formula karakter tanpa ruang.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan g pada t⊗w menjadi t′h⊗w=t′⊗hw dan memeriksa alasannya pada “Matrix action cosets”.
- **Poin bahasan:** • menulis gt=t′h; • mengirim t⊗w ke t′⊗hw; • menjaga multiplication; • membedakan pilihan representatives
- **Definisi & notasi:** Notasi lokal: gt=t′h dengan h∈H.
- **Rumus & prosedur:** 1) Apply g pada t⊗w menjadi t′h⊗w=t′⊗hw. 2) Masukkan matrix action h sebagai block dari column t ke row t′; relasi quotient menjamin multiplication.
- **Contoh & latihan:** Ind trivial adalah permutation module G/H. H=〈(12)〉≤S3 index3. Ind trivial mempunyai basis tiga cosets dan permutation action. Dimensions[G:H]·1=3; images generator memberi permutation matrices, dan character counts fixed cosets(3, 1, 0).
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B29-03B, B31-03B, B31-16A, B31-16B; Pemakai: B31-16D, B31-16E; Orientasi: Pemeriksaan Bab pada B31-16E; Catatan: Titik verifikasi Bab: Left action permutes basis via g′g, tepat left regular module.

</details>

<details>
<summary><strong>D. Induction dari trivial subgroup</strong></summary>

**Catatan:** Induced representation dibangun sebagai balanced tensor, bukan formula karakter tanpa ruang.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Balanced relations hanya scalars sehingga eg⊗1 menjadi basis indexed G” pada “Induction dari trivial subgroup”.
- **Poin bahasan:** • memakai H={1}, W=C; • memperoleh regular module; • cocokkan dimension dan character
- **Definisi & notasi:** Notasi lokal: H={1}, W=C.
- **Rumus & prosedur:** 1) Balanced relations hanya scalars sehingga eg⊗1 menjadi basis indexed G. 2) Left action permutes basis via g′g, tepat left regular module.
- **Contoh & latihan:** Ind_1^G 1=C[G].
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B29-03B, B31-03B, B31-16A, B31-16B, B31-16C; Pemakai: tidak dicatat; Orientasi: Pemeriksaan Bab pada B31-16E; Catatan: Titik verifikasi Bab: Left action permutes basis via g′g, tepat left regular module.

</details>

<details>
<summary><strong>E. Transitivity induction</strong></summary>

**Catatan:** Induced representation dibangun sebagai balanced tensor, bukan formula karakter tanpa ruang.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Map g⊗(k⊗w)↦gk⊗w menghormati kedua balancing relations” pada “Transitivity induction”.
- **Poin bahasan:** • memetakan g⊗(k⊗w) ke gk⊗w untuk H≤K≤G; • memeriksa balancing; • membangun inverse
- **Definisi & notasi:** Notasi lokal: H≤K≤G.
- **Rumus & prosedur:** 1) Map g⊗(k⊗w)↦gk⊗w menghormati kedua balancing relations. 2) Inverse g⊗w↦g⊗(1⊗w) mempunyai kedua compositions identity pada generators.
- **Contoh & latihan:** Dimension indices multiply, tetapi proof map tetap diperlukan.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B29-03B, B31-03B, B31-16A, B31-16B, B31-16C; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Induksi melalui cosets; Catatan: Titik verifikasi Bab: Left action permutes basis via g′g, tepat left regular module.

</details>

</details>

<details>
<summary><strong>Bab 17: Frobenius reciprocity elementer</strong></summary>

**Catatan:** Bijection Hom dibuktikan lewat restriction pada1⊗W. Definisi Bab: HomG(Ind_H^G W, V)≅HomH(W, Res_H V); F↦(w↦F(1⊗w)). Batas Bab: Arah maps dan H-action harus cocok.

<details>
<summary><strong>A. Restriction Hom ke unit coset</strong></summary>

**Catatan:** Bijection Hom dibuktikan lewat restriction pada1⊗W.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “f(w)=F(1⊗w); f(hw)=F(h⊗w)=hF(1⊗w)” pada “Restriction Hom ke unit coset”.
- **Poin bahasan:** • memakai h⊗w=1⊗hw; • membuktikan H-equivariance; • linearity obvious
- **Definisi & notasi:** Notasi lokal: F:Ind W→V G-linear.
- **Rumus & prosedur:** 1) f(w)=F(1⊗w); f(hw)=F(h⊗w)=hF(1⊗w). 2) Jadi f H-linear, memberi restriction Hom map.
- **Contoh & latihan:** Tidak memilih value independent untuk tiap coset.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-10C, B31-16B; Pemakai: B31-17B, B31-17C, B31-17D, B31-17E; Orientasi: Pemeriksaan Bab pada B31-17E; Catatan: Titik verifikasi Bab: Reciprocity Hom menyamakannya dengan dim HomH(W, Res V), lalu ke inner product H.

</details>

<details>
<summary><strong>B. Membangun inverse reciprocity</strong></summary>

**Catatan:** Bijection Hom dibuktikan lewat restriction pada1⊗W.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan F(g⊗w)=g f(w); gh f(w)=g f(hw) membuktikan balanced relation dan memeriksa alasannya pada “Membangun inverse reciprocity”.
- **Poin bahasan:** • dari f H-linear tetapkan F(g⊗w)=g f(w); • memeriksa balanced relation; • memperoleh G-linearity
- **Definisi & notasi:** Notasi lokal: f:W→Res V H-linear.
- **Rumus & prosedur:** 1) Tetapkan F(g⊗w)=g f(w); gh f(w)=g f(hw) membuktikan balanced relation. 2) Formula F(a g⊗w)=aF(g⊗w) memberi G-equivariance.
- **Contoh & latihan:** F(gh⊗w)=gh f(w)=g f(hw). Restrict standard ke C2 menjadi eigenlines+1 dan−1. Reciprocity memberi multiplicity standard dalam Ind1 dan Indsign masing-masing1. Lengkapi dengan trivial/sign S3 untuk Ind1=1⊕W dan Indsign=sign⊕W.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-10C, B31-16B, B31-17A; Pemakai: B31-17C, B31-17D, B31-17E; Orientasi: Pemeriksaan Bab pada B31-17E; Catatan: Titik verifikasi Bab: Reciprocity Hom menyamakannya dengan dim HomH(W, Res V), lalu ke inner product H.

</details>

<details>
<summary><strong>C. Dua maps inverse</strong></summary>

**Catatan:** Bijection Hom dibuktikan lewat restriction pada1⊗W.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Starting f, evaluation F(1⊗w)=f(w)” pada “Dua maps inverse”.
- **Poin bahasan:** • menghitung pada1⊗w dan g⊗w; • memakai generators spanning; • memperoleh isomorphism ruang Hom
- **Definisi & notasi:** Notasi lokal: Maps F↦f dan f↦F.
- **Rumus & prosedur:** 1) Starting f, evaluation F(1⊗w)=f(w). 2) Starting F, G-linearity memberi gF(1⊗w)=F(g⊗w); generators span sehingga recovered F.
- **Contoh & latihan:** Tidak sekadar equality dimensions. Restrict standard ke C2 menjadi eigenlines+1 dan−1. Reciprocity memberi multiplicity standard dalam Ind1 dan Indsign masing-masing1. Lengkapi dengan trivial/sign S3 untuk Ind1=1⊕W dan Indsign=sign⊕W.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-10C, B31-16B, B31-17A, B31-17B; Pemakai: B31-17D, B31-17E; Orientasi: Pemeriksaan Bab pada B31-17E; Catatan: Titik verifikasi Bab: Reciprocity Hom menyamakannya dengan dim HomH(W, Res V), lalu ke inner product H.

</details>

<details>
<summary><strong>D. Character reciprocity</strong></summary>

**Catatan:** Bijection Hom dibuktikan lewat restriction pada1⊗W.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Hom trace formula mengubah left member ke dim HomG(Ind W, V)” pada “Character reciprocity”.
- **Poin bahasan:** • menerapkan Hom inner product formula; • memperoleh〈χIndW, χV〉G=〈χW, χResV〉H; • menulis bobot masing-masing
- **Definisi & notasi:** Notasi lokal: 〈χIndW, χV〉G.
- **Rumus & prosedur:** 1) Hom trace formula mengubah left member ke dim HomG(Ind W, V). 2) Reciprocity Hom menyamakannya dengan dim HomH(W, Res V), lalu ke inner product H.
- **Contoh & latihan:** Ordinary complex representation saja. Restrict standard ke C2 menjadi eigenlines+1 dan−1. Reciprocity memberi multiplicity standard dalam Ind1 dan Indsign masing-masing1. Lengkapi dengan trivial/sign S3 untuk Ind1=1⊕W dan Indsign=sign⊕W.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-10C, B31-16B, B31-17A, B31-17B, B31-17C; Pemakai: B31-17E; Orientasi: Pemeriksaan Bab pada B31-17E; Catatan: Titik verifikasi Bab: Reciprocity Hom menyamakannya dengan dim HomH(W, Res V), lalu ke inner product H.

</details>

<details>
<summary><strong>E. Contoh Ind C2 ke S3</strong></summary>

**Catatan:** Bijection Hom dibuktikan lewat restriction pada1⊗W.

**Brief:**
- **Tujuan:** Pembaca mampu membatasi standard memakai S eigenvalues1, −1, sehingga Res W=1⊕εH dan memeriksa alasannya pada “Contoh Ind C2 ke S3”.
- **Poin bahasan:** • Res standard ke transposition subgroup memiliki eigenvalues1, −1; • multiplicities lewat reciprocity; • Ind trivial=1⊕standard
- **Definisi & notasi:** Notasi lokal: H=〈(12)〉≤S3.
- **Rumus & prosedur:** 1) Restrict standard memakai S eigenvalues1, −1, sehingga Res W=1⊕εH. 2) Reciprocity memberi Ind1=1⊕W, IndεH=ε⊕W, dengan dimensions3.
- **Contoh & latihan:** Ind sign=sign⊕standard, masing-masing dimension3.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-10C, B31-16B, B31-17A, B31-17B, B31-17C, B31-17D; Pemakai: B31-18A, B31-18B, B31-18C, B31-18D, B31-18E; Orientasi: Integrasi hasil dan batas Bab: Frobenius reciprocity elementer; Catatan: Titik verifikasi Bab: Reciprocity Hom menyamakannya dengan dim HomH(W, Res V), lalu ke inner product H.

</details>

</details>

<details>
<summary><strong>Bab 18: Restriksi dan branching S3</strong></summary>

**Catatan:** Pembatasan dapat memecah irrep meskipun tidak mengubah vector space. Definisi Bab: H=C2 atau C3 di S3; Res mempertahankan matrices hanya pada H. Batas Bab: Branching hanya contoh elementer, bukan symmetric-group theory umum.

<details>
<summary><strong>A. Restriction standard ke C2</strong></summary>

**Catatan:** Pembatasan dapat memecah irrep meskipun tidak mengubah vector space.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Solve(S−I)(a, b)=0 untuk b=2a, sehingga eigenline+1 span(u+2v)” pada “Restriction standard ke C2”.
- **Poin bahasan:** • memakai S eigenvalues±1; • memberi dua eigenlines; • memperoleh 1⊕sign
- **Definisi & notasi:** Notasi lokal: S=[[-1, 1], [0, 1]].
- **Rumus & prosedur:** 1) Solve(S−I)(a, b)=0 untuk b=2a, sehingga eigenline+1 span(u+2v). 2) Solve(S+I)(a, b)=0 memberi b=0, eigenline−1 span u.
- **Contoh & latihan:** Eigenline S untuk+1 adalah span(u+2v). Standard restricted C3 mempunyai eigenvaluesζ, ζ² dari R minimal polynomial X²+X+1. Sum dimensions1+1=2. Restricted sign S3 ke A3 trivial, memperlihatkan restriction dapat menambah kernel relatif subgroup.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14B, B31-15B, B31-17E; Pemakai: B31-18B, B31-18C, B31-18D, B31-18E; Orientasi: Pemeriksaan Bab pada B31-18E; Catatan: Titik verifikasi Bab: Linear extension mengidentifikasi Ind_H1 dengan permutation module C³.

</details>

<details>
<summary><strong>B. Restriction standard ke C3</strong></summary>

**Catatan:** Pembatasan dapat memecah irrep meskipun tidak mengubah vector space.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Over C roots X²+X+1 adalahζ, ζ² distinct” pada “Restriction standard ke C3”.
- **Poin bahasan:** • memakai R minimal X²+X+1; • dua eigenvaluesζ, ζ²; • memperolehχ1⊕χ2
- **Definisi & notasi:** Notasi lokal: R²+R+I=0.
- **Rumus & prosedur:** 1) Over C roots X²+X+1 adalahζ, ζ² distinct. 2) Decompose W menjadi dua eigenlines, memberi Res_C3 W=χ1⊕χ2.
- **Contoh & latihan:** Atas R eigenlines complex tidak tersedia. Standard restricted C3 mempunyai eigenvaluesζ, ζ² dari R minimal polynomial X²+X+1. Sum dimensions1+1=2. Restricted sign S3 ke A3 trivial, memperlihatkan restriction dapat menambah kernel relatif subgroup.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14B, B31-15B, B31-17E, B31-18A; Pemakai: B31-18E; Orientasi: Pemeriksaan Bab pada B31-18E; Catatan: Titik verifikasi Bab: Linear extension mengidentifikasi Ind_H1 dengan permutation module C³.

</details>

<details>
<summary><strong>C. Restriction bukan faithful criterion otomatis</strong></summary>

**Catatan:** Pembatasan dapat memecah irrep meskipun tidak mengubah vector space.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Definition restriction membuat ρh=I iff h∈kerρ” pada “Restriction bukan faithful criterion otomatis”.
- **Poin bahasan:** • mengambil sign S3 terbatas A3; • menjadi trivial; • kernel bertambah relatif subgroup
- **Definisi & notasi:** Notasi lokal: ker(Res_Hρ)=H∩kerρ.
- **Rumus & prosedur:** 1) Definition restriction membuat ρh=I iff h∈kerρ. 2) Pada sign S3, H=A3 seluruh subgroup di kernel, sehingga restriction trivial.
- **Contoh & latihan:** Faithfulness dihitung sebagai intersection kernel dengan H.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14B, B31-15B, B31-17E, B31-18A; Pemakai: B31-18E; Orientasi: Pemeriksaan Bab pada B31-18E; Catatan: Titik verifikasi Bab: Linear extension mengidentifikasi Ind_H1 dengan permutation module C³.

</details>

<details>
<summary><strong>D. Permutation induction comparison</strong></summary>

**Catatan:** Pembatasan dapat memecah irrep meskipun tidak mengubah vector space.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Map gH↦g(point0) well-defined dan bijective equivariant” pada “Permutation induction comparison”.
- **Poin bahasan:** • mengenali S3/C2 tiga points; • map coset ke moved point stabilizer; • memperoleh permutation3
- **Definisi & notasi:** Notasi lokal: S3/H tiga cosets, H point stabilizer.
- **Rumus & prosedur:** 1) Map gH↦g(point0) well-defined dan bijective equivariant. 2) Linear extension mengidentifikasi Ind_H1 dengan permutation module C³.
- **Contoh & latihan:** W sum-zero dan trivial line membagi induction.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14B, B31-15B, B31-17E, B31-18A; Pemakai: B31-18E; Orientasi: Pemeriksaan Bab pada B31-18E; Catatan: Titik verifikasi Bab: Linear extension mengidentifikasi Ind_H1 dengan permutation module C³.

</details>

<details>
<summary><strong>E. Menguji branching dimensions</strong></summary>

**Catatan:** Pembatasan dapat memecah irrep meskipun tidak mengubah vector space.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung mj melalui inner products H dan memeriksa alasannya pada “Menguji branching dimensions”.
- **Poin bahasan:** • jumlah dimension summands sama original; • multiplicity dari inner products; • menolak character noninteger multiplicities
- **Definisi & notasi:** Notasi lokal: Res V≅⊕j mjWj.
- **Rumus & prosedur:** 1) Hitung mj melalui inner products H. 2) Evaluasi identity character:dim V=Σmj dim Wj; noninteger/negative multiplicity membatalkan calon branching actual representation.
- **Contoh & latihan:** Standard dim2 tetap2 pada semua restriction. Standard restricted C3 mempunyai eigenvaluesζ, ζ² dari R minimal polynomial X²+X+1. Sum dimensions1+1=2. Restricted sign S3 ke A3 trivial, memperlihatkan restriction dapat menambah kernel relatif subgroup.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14B, B31-15B, B31-17E, B31-18A, B31-18B, B31-18C, B31-18D; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Restriksi dan branching S3; Catatan: Titik verifikasi Bab: Linear extension mengidentifikasi Ind_H1 dengan permutation module C³.

</details>

</details>

<details>
<summary><strong>Bab 19: Projector isotypic dan central idempotents</strong></summary>

**Catatan:** Projector dihitung dari averaging dan orthogonality,bukan perintah software. Definisi Bab: e_i=(di/∣G∣)Σg χi(g⁻¹)g∈C[G]; Pi=ρ(e_i). Batas Bab: Pi memproyeksikan isotypic component, bukan satu copy arbitrary.

<details>
<summary><strong>A. Centrality coefficient character</strong></summary>

**Catatan:** Projector dihitung dari averaging dan orthogonality, bukan perintah software.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Conjugate h ei h⁻¹ dan reindex g↦hgh⁻¹” pada “Centrality coefficient character”.
- **Poin bahasan:** • mengonjugasi sum defining e_i; • class function membuat coefficients tetap; • memperoleh element center
- **Definisi & notasi:** Notasi lokal: ei=(di/∣G∣)Σgχi(g⁻¹)g.
- **Rumus & prosedur:** 1) Conjugate h ei h⁻¹ dan reindex g↦hgh⁻¹. 2) Class-function coefficients tidak berubah, sehingga ei central dan acts scalar pada irrep.
- **Contoh & latihan:** Schur memberi action scalar pada irrep Vj.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11A, B31-13B; Pemakai: B31-19B, B31-19C, B31-19D, B31-19E; Orientasi: Pemeriksaan Bab pada B31-19E; Catatan: Titik verifikasi Bab: Image fixed V^G / pada permutation3 S3, Ev=(Σvi/3)(1, 1, 1), matrix all-ones/3.

</details>

<details>
<summary><strong>B. Scalar central idempotent</strong></summary>

**Catatan:** Projector dihitung dari averaging dan orthogonality, bukan perintah software.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Trace action equals di〈χi, χj〉=diδij” pada “Scalar central idempotent”.
- **Poin bahasan:** • menghitung trace action e_i pada Vj; • orthogonality memberi diδij; • membagi dj; • scalar actionδij
- **Definisi & notasi:** Notasi lokal: ei acting pada Vj.
- **Rumus & prosedur:** 1) Trace action equals di〈χi, χj〉=diδij. 2) Schur scalar times dj equals trace; jika i=j, scalar1, selainnya0.
- **Contoh & latihan:** Ini membuktikan idempotent dan orthogonal pada regular faithful module.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11A, B31-13B, B31-19A; Pemakai: B31-19C, B31-19D, B31-19E; Orientasi: Pemeriksaan Bab pada B31-19E; Catatan: Titik verifikasi Bab: Image fixed V^G / pada permutation3 S3, Ev=(Σvi/3)(1, 1, 1), matrix all-ones/3.

</details>

<details>
<summary><strong>C. Resolusi identitas projector</strong></summary>

**Catatan:** Projector dihitung dari averaging dan orthogonality, bukan perintah software.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Setiap ei ej danΣei acts menurut scalarsδij dan1 pada semua regular blocks” pada “Resolusi identitas projector”.
- **Poin bahasan:** • semua irreps exhausted; • Σi ei acts identity pada regular; • memperoleh Σei=1
- **Definisi & notasi:** Notasi lokal: Regular module faithful.
- **Rumus & prosedur:** 1) Setiap ei ej danΣei acts menurut scalarsδij dan1 pada semua regular blocks. 2) Faithfulness left multiplication memberi ei ej=δij ei, Σei=1 dalam algebra.
- **Contoh & latihan:** PiPj=δijPi dan image type i. Trivial central idempotent e1=(1/6)Σg g memberi all-ones/3 pada permutation C³. Rank1 adalah multiplicity trivial karena degree1. Standard projector I−e1 rank2, tetapi multiplicity standard1 karena degree2.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11A, B31-13B, B31-19A, B31-19B; Pemakai: B31-19D, B31-19E; Orientasi: Pemeriksaan Bab pada B31-19E; Catatan: Titik verifikasi Bab: Image fixed V^G / pada permutation3 S3, Ev=(Σvi/3)(1, 1, 1), matrix all-ones/3.

</details>

<details>
<summary><strong>D. Projection fixed vectors sebagai kasus</strong></summary>

**Catatan:** Projector dihitung dari averaging dan orthogonality, bukan perintah software.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan ρ untuk memperoleh average E dan memeriksa alasannya pada “Projection fixed vectors sebagai kasus”.
- **Poin bahasan:** • memilih trivial irrep degree1; • e_triv average; • imageV^G
- **Definisi & notasi:** Notasi lokal: e_triv=Σg g/∣G∣.
- **Rumus & prosedur:** 1) Apply ρ untuk memperoleh average E. 2) Image fixed V^G; pada permutation3 S3, Ev=(Σvi/3)(1, 1, 1), matrix all-ones/3.
- **Contoh & latihan:** Pada permutation S3, P=(1/3)all-ones matrix. Trivial central idempotent e1=(1/6)Σg g memberi all-ones/3 pada permutation C³. Rank1 adalah multiplicity trivial karena degree1. Standard projector I−e1 rank2, tetapi multiplicity standard1 karena degree2.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-11A, B31-13B, B31-19A, B31-19B, B31-19C; Pemakai: B31-19E; Orientasi: Pemeriksaan Bab pada B31-19E; Catatan: Titik verifikasi Bab: Image fixed V^G / pada permutation3 S3, Ev=(Σvi/3)(1, 1, 1), matrix all-ones/3.

</details>

<details>
<summary><strong>E. Multiplicity versus rank projector</strong></summary>

**Catatan:** Projector dihitung dari averaging dan orthogonality, bukan perintah software.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Pi identity pada type i dan nol pada types lain” pada “Multiplicity versus rank projector”.
- **Poin bahasan:** • rank Pi=mi di; • trace Pi sama rank; • membagi di untuk multiplicity
- **Definisi & notasi:** Notasi lokal: Pi=ρ(ei), V[i]≅Vi^mi.
- **Rumus & prosedur:** 1) Pi identity pada type i dan nol pada types lain. 2) Rank Pi=dim V[i]=mi di; divide di untuk multiplicity, bukan menyamakannya dengan rank.
- **Contoh & latihan:** Standard isotypic di regular S3 rank4, multiplicity2.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-07D, B31-11A, B31-13B, B31-19A, B31-19B, B31-19C, B31-19D; Pemakai: B31-20A, B31-20B, B31-20C, B31-20D, B31-20E; Orientasi: Integrasi hasil dan batas Bab: Projector isotypic dan central idempotents; Catatan: Titik verifikasi Bab: Image fixed V^G / pada permutation3 S3, Ev=(Σvi/3)(1, 1, 1), matrix all-ones/3.

</details>

</details>

<details>
<summary><strong>Bab 20: Dossier representasi finite</strong></summary>

**Catatan:** Sertifikat matrix,karakter dan theorem dipisahkan dari source software. Definisi Bab: Seluruh dossier ordinary complex, kelas dan sizes tertulis; exceptions modular diberi field. Batas Bab: Tidak membangun Lie characters, modular character theory atau algoritme GAP.

<details>
<summary><strong>A. Dossier presentation dan character</strong></summary>

**Catatan:** Sertifikat matrix, karakter dan theorem dipisahkan dari source software.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung R, S standard lalu tiga relations dan memeriksa alasannya pada “Dossier presentation dan character”.
- **Poin bahasan:** • membangun R, S standard S3; • memeriksa relasi; • menghitung tiga trace dan Gram
- **Definisi & notasi:** Notasi lokal: Presentation r³=s²=1, srs=r⁻¹.
- **Rumus & prosedur:** 1) Hitung R, S standard lalu tiga relations. 2) Trace pada I, S, R memberi (2, 0, −1); weighted Gram menguji tabel contoh, tanpa menggantikan proof general.
- **Contoh & latihan:** Tiga calculations bukan proof orthogonality umum; theorem dari Hom averaging.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14C, B31-19E; Pemakai: B31-20B, B31-20C, B31-20D, B31-20E; Orientasi: Pemeriksaan Bab pada B31-20E; Catatan: Titik verifikasi Bab: Complement invariant ke line e1 membutuhkan nonzero fixed vector lain, tidak ada / hipotesis nonmodular gagal.

</details>

<details>
<summary><strong>B. Dossier dekomposisi permutation</strong></summary>

**Catatan:** Sertifikat matrix, karakter dan theorem dipisahkan dari source software.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi Pdiag²=Pdiag dan commute dengan permutation matrices dan memeriksa alasannya pada “Dossier dekomposisi permutation”.
- **Poin bahasan:** • memisahkan fixed line dan sum-zero plane; • menulis intertwiners inclusion/projection; • memperoleh character sum
- **Definisi & notasi:** Notasi lokal: Pdiag(v)=(Σvi/3)(1, 1, 1).
- **Rumus & prosedur:** 1) Verify Pdiag²=Pdiag dan commute dengan permutation matrices. 2) Image diagonal trivial dan kernel sum-zero standard, memberi C³≅1⊕W.
- **Contoh & latihan:** Pbar pada plane complement dapat dihitung explicit.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14C, B31-19E, B31-20A; Pemakai: B31-20C, B31-20E; Orientasi: Pemeriksaan Bab pada B31-20E; Catatan: Titik verifikasi Bab: Complement invariant ke line e1 membutuhkan nonzero fixed vector lain, tidak ada / hipotesis nonmodular gagal.

</details>

<details>
<summary><strong>C. Dossier regular dan completeness</strong></summary>

**Catatan:** Sertifikat matrix, karakter dan theorem dipisahkan dari source software.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Inner products reg row(6, 0, 0) memberi multiplicities1, 1, 2” pada “Dossier regular dan completeness”.
- **Poin bahasan:** • menyusun dimensions1, 1, 2; • menghitung multiplicities regular; • membuktikan table exhaustive memakai class count
- **Definisi & notasi:** Notasi lokal: Regular S3, classes sizes1, 3, 2.
- **Rumus & prosedur:** 1) Inner products reg row(6, 0, 0) memberi multiplicities1, 1, 2. 2) Dimension sum6 dan class-count theorem membuktikan tiga irrep exhaustive.
- **Contoh & latihan:** Jangan menganggap software row order sebagai labels.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14C, B31-19E, B31-20A, B31-20B; Pemakai: B31-20E; Orientasi: Pemeriksaan Bab pada B31-20E; Catatan: Titik verifikasi Bab: Complement invariant ke line e1 membutuhkan nonzero fixed vector lain, tidak ada / hipotesis nonmodular gagal.

</details>

<details>
<summary><strong>D. Dossier hipotesis Maschke</strong></summary>

**Catatan:** Sertifikat matrix, karakter dan theorem dipisahkan dari source software.

**Brief:**
- **Tujuan:** Pembaca mampu mengenumerasi vectors fixed J menghasilkan 0, e1 dan memeriksa alasannya pada “Dossier hipotesis Maschke”.
- **Poin bahasan:** • mengulang J C2 atas F2; • mencari semua eigenvectors; • membuktikan no invariant complement
- **Definisi & notasi:** Notasi lokal: J di F2.
- **Rumus & prosedur:** 1) Enumerasi vectors fixed J menghasilkan 0, e1. 2) Complement invariant ke line e1 membutuhkan nonzero fixed vector lain, tidak ada; hipotesis nonmodular gagal.
- **Contoh & latihan:** Char k membagi group order adalah sumber kegagalan.
- **Batas & asumsi:** k=F2, G=C2; tidak mengklaim tabel ordinary sebagai modular decomposition.
- **Keterkaitan:** Alat: B31-14C, B31-19E, B31-20A; Pemakai: B31-20E; Orientasi: Pemeriksaan Bab pada B31-20E; Catatan: Titik verifikasi Bab: Complement invariant ke line e1 membutuhkan nonzero fixed vector lain, tidak ada / hipotesis nonmodular gagal.

</details>

<details>
<summary><strong>E. Peta pemilik representasi</strong></summary>

**Catatan:** Sertifikat matrix, karakter dan theorem dipisahkan dari source software.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan persamaan aksi grup dan Lie, serta menjelaskan mengapa class functions dan averaging finite G mengendalikan dekomposisi di buku ini.
- **Poin bahasan:** • merujuk group conjugacy Buku13–15 dan tensor29; • membedakan Lie30 dan module23; • membatasi induction ke dasar
- **Definisi & notasi:** Notasi lokal: Domain group, Liemodule dan tensor.
- **Rumus & prosedur:** 1) Pisahkan equations ρ(gh)=ρgρh dariρ[x, y]=[ρx, ρy]. 2) Jelaskan bahwa class functions dan average finite G menjadi alat decomposition di sini, sedangkan Lie brackets tetap Buku30.
- **Contoh & latihan:** Tidak mengulang construction quotient group atau algebraic Lie theory.
- **Batas & asumsi:** G finite; representasi finite-dimensional atas C; dual grup memakai inverse, bukan minus aksi Lie.
- **Keterkaitan:** Alat: B31-14C, B31-19E, B31-20A, B31-20B, B31-20C, B31-20D; Pemakai: tidak dicatat; Orientasi: Integrasi hasil dan batas Bab: Dossier representasi finite; Catatan: Titik verifikasi Bab: Complement invariant ke line e1 membutuhkan nonzero fixed vector lain, tidak ada / hipotesis nonmodular gagal.

</details>

</details>

# Aljabar Lie: Komutator, Homomorfisme, dan Representasi Dasar

## Daftar Bab Buku 30

<details>
<summary><strong>Bab 1: Aksioma bracket dan characteristic</strong></summary>

**Catatan:** Batas: aljabar Lie — komutator, turunan, homomorfisme, dan contoh klasik termasuk representasi dasar. Grup Lie beserta sisi manifoldnya menjadi milik cabang Geometri dan Topologi; teori grup abstrak di Buku 12–16. Alternating lebih aman daripada skew sebagai aksioma.

<details>
<summary><strong>A. Bilinear bracket</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mendefinisikan structure constants.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa additivity dan scalar kedua slot.
- **Poin bahasan:** • memeriksa additivity dan scalar kedua slot; • membedakan bracket dan perkalian scalar; • mendefinisikan structure constants
- **Definisi & notasi:** k field,L vector space,[−,−] bilinear,[x,x]=0 dan Jacobi cyclic sum nol.
- **Rumus & prosedur:** Rangka argumen: memeriksa additivity dan scalar kedua slot. membedakan bracket dan perkalian scalar. mendefinisikan structure constants.
- **Contoh & latihan:** [ei,ej]=Σk cijk ek.
- **Batas & asumsi:** Contoh struktural inti atas Q atau C kecuali counterexample char2.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: B30-02A, B30-02B, B30-02C, B30-02D, B30-02E, B30-05A, B30-05B, B30-05C, B30-05D, B30-05E; Orientasi: B30-01B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Alternating menghasilkan skew</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh [x,y]=−[y,x].

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan [x+y,x+y]=0.
- **Poin bahasan:** • mengembangkan [x+y,x+y]=0; • menghapus diagonal; • memperoleh [x,y]=−[y,x]
- **Definisi & notasi:** k field,L vector space,[−,−] bilinear,[x,x]=0 dan Jacobi cyclic sum nol.
- **Rumus & prosedur:** Rangka argumen: mengembangkan [x+y,x+y]=0. menghapus diagonal. memperoleh [x,y]=−[y,x].
- **Contoh & latihan:** Dalam char2 diagonal tetap aksioma terpisah.
- **Batas & asumsi:** Contoh struktural inti atas Q atau C kecuali counterexample char2.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: B30-02A, B30-02B, B30-02C, B30-02D, B30-02E; Orientasi: B30-01C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Jacobi dalam dua bentuk</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh ad_x derivation identity.

**Brief:**
- **Tujuan:** Pembaca mampu mengganti [z,x] dengan−[x,z].
- **Poin bahasan:** • mengganti [z,x] dengan−[x,z]; • menyusun cyclic sum; • memperoleh ad_x derivation identity
- **Definisi & notasi:** k field,L vector space,[−,−] bilinear,[x,x]=0 dan Jacobi cyclic sum nol.
- **Rumus & prosedur:** Rangka argumen: mengganti [z,x] dengan−[x,z]. menyusun cyclic sum. memperoleh ad_x derivation identity.
- **Contoh & latihan:** [x,[y,z]]=[[x,y],z]+[y,[x,z]].
- **Batas & asumsi:** Contoh struktural inti atas Q atau C kecuali counterexample char2.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: B30-02A, B30-02B, B30-02C, B30-02D, B30-02E, B30-04A, B30-04B, B30-04C, B30-04D, B30-04E, B30-07A, B30-07B, B30-07C, B30-07D, B30-07E, B30-18A, B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: B30-01D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Lie algebra abelian</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan abelian dan zero space.

**Brief:**
- **Tujuan:** Pembaca mampu memberi bracket identik nol.
- **Poin bahasan:** • memberi bracket identik nol; • memeriksa Jacobi tanpa syarat dimensi; • membedakan abelian dan zero space
- **Definisi & notasi:** k field,L vector space,[−,−] bilinear,[x,x]=0 dan Jacobi cyclic sum nol.
- **Rumus & prosedur:** Rangka argumen: memberi bracket identik nol. memeriksa Jacobi tanpa syarat dimensi. membedakan abelian dan zero space.
- **Contoh & latihan:** Q² dengan bracket0 tetap Lie algebra nonzero.
- **Batas & asumsi:** Contoh struktural inti atas Q atau C kecuali counterexample char2.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B30-01E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Sertifikat bracket gagal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi witness nonzero.

**Brief:**
- **Tujuan:** Pembaca mampu memilih structure constants bilinear alternating.
- **Poin bahasan:** • memilih structure constants bilinear alternating; • mengevaluasi Jacobi pada triple basis; • memberi witness nonzero
- **Definisi & notasi:** k field,L vector space,[−,−] bilinear,[x,x]=0 dan Jacobi cyclic sum nol.
- **Rumus & prosedur:** Rangka argumen: memilih structure constants bilinear alternating. mengevaluasi Jacobi pada triple basis. memberi witness nonzero.
- **Contoh & latihan:** Di basis a,b,c,set[a,b]=a,[b,c]=b,[c,a]=c; cyclic Jacobi=a+b+c.
- **Batas & asumsi:** Contoh struktural inti atas Q atau C kecuali counterexample char2.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B30-02A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 2: Komutator dari algebra asosiatif</strong></summary>

**Catatan:** Pembatalan words membuktikan Jacobi umum,bukan sampling matrix.

<details>
<summary><strong>A. Alternating komutator</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyatakan semua characteristic.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung xx−xx.
- **Poin bahasan:** • menghitung xx−xx; • memakai distributivity untuk bilinear; • menyatakan semua characteristic
- **Definisi & notasi:** A associative k-algebra,[x,y]=xy−yx; gln(k)=Mn(k) dengan bracket ini.
- **Rumus & prosedur:** Rangka argumen: menghitung xx−xx. memakai distributivity untuk bilinear. menyatakan semua characteristic.
- **Contoh & latihan:** [I,X]=0.
- **Batas & asumsi:** A tidak harus commutative; Lie bracket tidak associative umumnya.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: tidak dicatat; Orientasi: B30-02B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Pembatalan Jacobi</strong></summary>

**Catatan:** Jacobi komutator dibuktikan oleh pembatalan words formal; tes matrices hanya ilustrasi.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan [x,[y,z]] dan dua cyclic terms.
- **Poin bahasan:** • mengembangkan [x,[y,z]] dan dua cyclic terms; • memasangkan dua belas suku; • memakai associativity A
- **Definisi & notasi:** A associative k-algebra,[x,y]=xy−yx; gln(k)=Mn(k) dengan bracket ini.
- **Rumus & prosedur:** Rangka argumen: mengembangkan [x,[y,z]] dan dua cyclic terms. memasangkan dua belas suku. memakai associativity A.
- **Contoh & latihan:** xyz−xzy−yzx+zyx ditambah cyclic terms menjadi0.
- **Batas & asumsi:** A tidak harus commutative; Lie bracket tidak associative umumnya.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: tidak dicatat; Orientasi: B30-02C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Matrix units</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa dua index.

**Brief:**
- **Tujuan:** Pembaca mampu memakai Eij Ekl=δjk Eil.
- **Poin bahasan:** • memakai Eij Ekl=δjk Eil; • menurunkan bracket formula; • memeriksa dua index
- **Definisi & notasi:** A associative k-algebra,[x,y]=xy−yx; gln(k)=Mn(k) dengan bracket ini.
- **Rumus & prosedur:** Rangka argumen: memakai Eij Ekl=δjk Eil. menurunkan bracket formula. memeriksa dua index.
- **Contoh & latihan:** [E12,E21]=E11−E22.
- **Batas & asumsi:** A tidak harus commutative; Lie bracket tidak associative umumnya.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: B30-03A, B30-03B, B30-03C, B30-03D, B30-03E, B30-11A, B30-11B, B30-11C, B30-11D, B30-11E, B30-13A, B30-13B, B30-13C, B30-13D, B30-13E, B30-13F; Orientasi: B30-02D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Trace commutator</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh tr[X,Y]=0.

**Brief:**
- **Tujuan:** Pembaca mampu menulis tr(XY)=Σij XijYji.
- **Poin bahasan:** • menulis tr(XY)=Σij XijYji; • menukar indices; • memperoleh tr[X,Y]=0
- **Definisi & notasi:** A associative k-algebra,[x,y]=xy−yx; gln(k)=Mn(k) dengan bracket ini.
- **Rumus & prosedur:** Rangka argumen: menulis tr(XY)=Σij XijYji. menukar indices. memperoleh tr[X,Y]=0.
- **Contoh & latihan:** sln tertutup bracket,tanpa tertutup ordinary product.
- **Batas & asumsi:** A tidak harus commutative; Lie bracket tidak associative umumnya.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: tidak dicatat; Orientasi: B30-02E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Bracket bukan associative</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menolak aksioma associative bracket.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dua nesting pada sl2.
- **Poin bahasan:** • menghitung dua nesting pada sl2; • membandingkan hasil; • menolak aksioma associative bracket
- **Definisi & notasi:** A associative k-algebra,[x,y]=xy−yx; gln(k)=Mn(k) dengan bracket ini.
- **Rumus & prosedur:** Rangka argumen: menghitung dua nesting pada sl2. membandingkan hasil. menolak aksioma associative bracket.
- **Contoh & latihan:** [[h,e],f]=2h tetapi[h,[e,f]]=0.
- **Batas & asumsi:** A tidak harus commutative; Lie bracket tidak associative umumnya.
- **Keterkaitan:** Alat: B30-01A, B30-01B, B30-01C; Pemakai: tidak dicatat; Orientasi: B30-03A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 3: Subalgebra dan generated subalgebra</strong></summary>

**Catatan:** Span saja belum tentu tertutup bracket.

<details>
<summary><strong>A. Uji closure basis</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menguji hasil dalam span.

**Brief:**
- **Tujuan:** Pembaca mampu memakai bilinear bracket.
- **Poin bahasan:** • memakai bilinear bracket; • cukup memeriksa pasangan basis S; • menguji hasil dalam span
- **Definisi & notasi:** S subspace L subalgebra bila[S,S]⊆S; generated subalgebra intersection semua yang memuat set.
- **Rumus & prosedur:** Rangka argumen: memakai bilinear bracket. cukup memeriksa pasangan basis S. menguji hasil dalam span.
- **Contoh & latihan:** Upper triangular matrices subalgebra gl2.
- **Batas & asumsi:** Subalgebra bukan otomatis ideal.
- **Keterkaitan:** Alat: B30-02C; Pemakai: B30-04A, B30-04B, B30-04C, B30-04D, B30-04E; Orientasi: B30-03B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Intersection subalgebras</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh subalgebra.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil elemen di semua subalgebra.
- **Poin bahasan:** • mengambil elemen di semua subalgebra; • menjaga sum dan bracket; • memperoleh subalgebra
- **Definisi & notasi:** S subspace L subalgebra bila[S,S]⊆S; generated subalgebra intersection semua yang memuat set.
- **Rumus & prosedur:** Rangka argumen: mengambil elemen di semua subalgebra. menjaga sum dan bracket. memperoleh subalgebra.
- **Contoh & latihan:** Generated subalgebra terdefinisi karena L kandidat.
- **Batas & asumsi:** Subalgebra bukan otomatis ideal.
- **Keterkaitan:** Alat: B30-02C; Pemakai: tidak dicatat; Orientasi: B30-03C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Generation dengan bracket words</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: union tahap stabil di finite dimension.

**Brief:**
- **Tujuan:** Pembaca mampu membangun subalgebra generated melalui iterasi bracket words.
- **Poin bahasan:** • mulai span generator; • menambah brackets iteratif; • union tahap stabil di finite dimension
- **Definisi & notasi:** S subspace L subalgebra bila[S,S]⊆S; generated subalgebra intersection semua yang memuat set.
- **Rumus & prosedur:** Rangka argumen: mulai span generator. menambah brackets iteratif. union tahap stabil di finite dimension.
- **Contoh & latihan:** Dalam sl2,e dan f menghasilkan h lalu seluruh sl2.
- **Batas & asumsi:** Subalgebra bukan otomatis ideal.
- **Keterkaitan:** Alat: B30-02C; Pemakai: tidak dicatat; Orientasi: B30-03D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Sum subalgebra dapat gagal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi witness.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung cross brackets dua subalgebras.
- **Poin bahasan:** • menghitung cross brackets dua subalgebras; • menunjukkan hasil di luar sum; • memberi witness
- **Definisi & notasi:** S subspace L subalgebra bila[S,S]⊆S; generated subalgebra intersection semua yang memuat set.
- **Rumus & prosedur:** Rangka argumen: menghitung cross brackets dua subalgebras. menunjukkan hasil di luar sum. memberi witness.
- **Contoh & latihan:** Qe dan Qf subalgebra sl2 tetapi span(e,f) bukan subalgebra.
- **Batas & asumsi:** Subalgebra bukan otomatis ideal.
- **Keterkaitan:** Alat: B30-02C; Pemakai: tidak dicatat; Orientasi: B30-03E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Subalgebra bukan ideal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai contoh.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa bracket dengan elemen L di luar S.
- **Poin bahasan:** • memeriksa bracket dengan elemen L di luar S; • membedakan closure internal; • memakai contoh
- **Definisi & notasi:** S subspace L subalgebra bila[S,S]⊆S; generated subalgebra intersection semua yang memuat set.
- **Rumus & prosedur:** Rangka argumen: memeriksa bracket dengan elemen L di luar S. membedakan closure internal. memakai contoh.
- **Contoh & latihan:** Qh subalgebra sl2 tetapi[e,h]=−2e tidak di Qh.
- **Batas & asumsi:** Subalgebra bukan otomatis ideal.
- **Keterkaitan:** Alat: B30-02C; Pemakai: tidak dicatat; Orientasi: B30-04A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 4: Ideal dan operasi ideal</strong></summary>

**Catatan:** Ideal mensyaratkan bracket dengan seluruh algebra.

<details>
<summary><strong>A. Kernel sebagai ideal pendahuluan</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyebut φ bracket-preserving.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa φ([x,i])=[φx,0]=0.
- **Poin bahasan:** • memeriksa φ([x,i])=[φx,0]=0; • menutup kernel; • menyebut φ bracket-preserving
- **Definisi & notasi:** I ideal bila[L,I]⊆I; center Z(L)={z:[z,L]=0}.
- **Rumus & prosedur:** Rangka argumen: memeriksa φ([x,i])=[φx,0]=0. menutup kernel. menyebut φ bracket-preserving.
- **Contoh & latihan:** Zero map memiliki kernel L.
- **Batas & asumsi:** Semua linear spans dan sums di atas k yang tetap.
- **Keterkaitan:** Alat: B30-01C, B30-03A; Pemakai: B30-06A, B30-06B, B30-06C, B30-06D, B30-06E; Orientasi: B30-04B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Sum dan intersection ideal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan intersection ideal.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan[x,i+j].
- **Poin bahasan:** • mengembangkan[x,i+j]; • memakai closure masing-masing; • membuktikan intersection ideal
- **Definisi & notasi:** I ideal bila[L,I]⊆I; center Z(L)={z:[z,L]=0}.
- **Rumus & prosedur:** Rangka argumen: mengembangkan[x,i+j]. memakai closure masing-masing. membuktikan intersection ideal.
- **Contoh & latihan:** Sum dua ideals berbeda dari sum subalgebras umum.
- **Batas & asumsi:** Semua linear spans dan sums di atas k yang tetap.
- **Keterkaitan:** Alat: B30-01C, B30-03A; Pemakai: tidak dicatat; Orientasi: B30-04C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Derived algebra sebagai ideal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan ideal.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan[L,L] sebagai span brackets.
- **Poin bahasan:** • mendefinisikan[L,L] sebagai span brackets; • memakai Jacobi untuk invariance; • membuktikan ideal
- **Definisi & notasi:** I ideal bila[L,I]⊆I; center Z(L)={z:[z,L]=0}.
- **Rumus & prosedur:** Rangka argumen: mendefinisikan[L,L] sebagai span brackets. memakai Jacobi untuk invariance. membuktikan ideal.
- **Contoh & latihan:** Untuk upper triangular2×2,[L,L]=Q E12.
- **Batas & asumsi:** Semua linear spans dan sums di atas k yang tetap.
- **Keterkaitan:** Alat: B30-01C, B30-03A; Pemakai: B30-09A, B30-09B, B30-09C, B30-09D, B30-09E; Orientasi: B30-04D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Center ideal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan center dan centralizer.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung[x,z]=0.
- **Poin bahasan:** • menghitung[x,z]=0; • menutup linear combination; • membedakan center dan centralizer
- **Definisi & notasi:** I ideal bila[L,I]⊆I; center Z(L)={z:[z,L]=0}.
- **Rumus & prosedur:** Rangka argumen: menghitung[x,z]=0. menutup linear combination. membedakan center dan centralizer.
- **Contoh & latihan:** Z(gl2)=Q I melalui matrix units.
- **Batas & asumsi:** Semua linear spans dan sums di atas k yang tetap.
- **Keterkaitan:** Alat: B30-01C, B30-03A; Pemakai: tidak dicatat; Orientasi: B30-04E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Centralizer subalgebra</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak menyebutnya selalu ideal.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan C_L(S) yang commute dengan S.
- **Poin bahasan:** • mendefinisikan C_L(S) yang commute dengan S; • Jacobi membuktikan closure; • tidak menyebutnya selalu ideal
- **Definisi & notasi:** I ideal bila[L,I]⊆I; center Z(L)={z:[z,L]=0}.
- **Rumus & prosedur:** Rangka argumen: mendefinisikan C_L(S) yang commute dengan S. Jacobi membuktikan closure. tidak menyebutnya selalu ideal.
- **Contoh & latihan:** Centralizer h di sl2 ialah Qh,bukan ideal.
- **Batas & asumsi:** Semua linear spans dan sums di atas k yang tetap.
- **Keterkaitan:** Alat: B30-01C, B30-03A; Pemakai: tidak dicatat; Orientasi: B30-05A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 5: Homomorfisme dan isomorfisme</strong></summary>

**Catatan:** Linear map harus menjaga bracket,tidak sekadar dimensi.

<details>
<summary><strong>A. Uji hom pada basis</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mencari mismatch.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan φ[ei,ej] dan[φei,φej].
- **Poin bahasan:** • membandingkan φ[ei,ej] dan[φei,φej]; • memakai bilinearity untuk semua x,y; • mencari mismatch
- **Definisi & notasi:** φ:L→M linear,φ[x,y]=[φx,φy]; kernel,image dalam arti linear.
- **Rumus & prosedur:** Rangka argumen: membandingkan φ[ei,ej] dan[φei,φej]. memakai bilinearity untuk semua x,y. mencari mismatch.
- **Contoh & latihan:** Trace gln→k abelian adalah Lie hom.
- **Batas & asumsi:** Identitas dan composition mengikuti map yang ditulis.
- **Keterkaitan:** Alat: B30-01A; Pemakai: B30-06A, B30-06B, B30-06C, B30-06D, B30-06E, B30-07A, B30-07B, B30-07C, B30-07D, B30-07E, B30-12A, B30-12B, B30-12C, B30-12D, B30-12E, B30-14A, B30-14B, B30-14C, B30-14D, B30-14E; Orientasi: B30-05B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Image subalgebra</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menutup span.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil dua images.
- **Poin bahasan:** • mengambil dua images; • bracket ialah image bracket; • menutup span
- **Definisi & notasi:** φ:L→M linear,φ[x,y]=[φx,φy]; kernel,image dalam arti linear.
- **Rumus & prosedur:** Rangka argumen: mengambil dua images. bracket ialah image bracket. menutup span.
- **Contoh & latihan:** Image ad akan menjadi subalgebra End(L).
- **Batas & asumsi:** Identitas dan composition mengikuti map yang ditulis.
- **Keterkaitan:** Alat: B30-01A; Pemakai: tidak dicatat; Orientasi: B30-05C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Injektif dan surjektif</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan isomorphism dan nonzero map.

**Brief:**
- **Tujuan:** Pembaca mampu memakai kernel nol untuk injeksi linear.
- **Poin bahasan:** • memakai kernel nol untuk injeksi linear; • image=M untuk onto; • membedakan isomorphism dan nonzero map
- **Definisi & notasi:** φ:L→M linear,φ[x,y]=[φx,φy]; kernel,image dalam arti linear.
- **Rumus & prosedur:** Rangka argumen: memakai kernel nol untuk injeksi linear. image=M untuk onto. membedakan isomorphism dan nonzero map.
- **Contoh & latihan:** Nonzero map abelian Q²→Q tidak iso.
- **Batas & asumsi:** Identitas dan composition mengikuti map yang ditulis.
- **Keterkaitan:** Alat: B30-01A; Pemakai: tidak dicatat; Orientasi: B30-05D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Invers menjaga bracket</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh inverse hom.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan φ bijective pada desired identity.
- **Poin bahasan:** • menerapkan φ bijective pada desired identity; • memakai injectivity; • memperoleh inverse hom
- **Definisi & notasi:** φ:L→M linear,φ[x,y]=[φx,φy]; kernel,image dalam arti linear.
- **Rumus & prosedur:** Rangka argumen: menerapkan φ bijective pada desired identity. memakai injectivity. memperoleh inverse hom.
- **Contoh & latihan:** Algebra Lie isomorphism lebih kuat daripada vector-space iso.
- **Batas & asumsi:** Identitas dan composition mengikuti map yang ditulis.
- **Keterkaitan:** Alat: B30-01A; Pemakai: tidak dicatat; Orientasi: B30-05E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Mengubah basis structure constants</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjaga Jacobi.

**Brief:**
- **Tujuan:** Pembaca mampu mengangkut bracket lewat P invertible.
- **Poin bahasan:** • mengangkut bracket lewat P invertible; • menghitung constants baru; • menjaga Jacobi
- **Definisi & notasi:** φ:L→M linear,φ[x,y]=[φx,φy]; kernel,image dalam arti linear.
- **Rumus & prosedur:** Rangka argumen: mengangkut bracket lewat P invertible. menghitung constants baru. menjaga Jacobi.
- **Contoh & latihan:** Rescale e→2e,f→f/2 mempertahankan relasi sl2.
- **Batas & asumsi:** Identitas dan composition mengikuti map yang ditulis.
- **Keterkaitan:** Alat: B30-01A; Pemakai: tidak dicatat; Orientasi: B30-06A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 6: Quotient dan teorema isomorfisme</strong></summary>

**Catatan:** Ideal tepat syarat independensi wakil bracket quotient.

<details>
<summary><strong>A. Bebas wakil quotient</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: operasi well-defined.

**Brief:**
- **Tujuan:** Pembaca mampu mengganti x dengan x+i,y dengan y+j.
- **Poin bahasan:** • mengganti x dengan x+i,y dengan y+j; • residual brackets berada I; • operasi well-defined
- **Definisi & notasi:** I ideal,L/I vector quotient,[x+I,y+I]=[x,y]+I.
- **Rumus & prosedur:** Rangka argumen: mengganti x dengan x+i,y dengan y+j. residual brackets berada I. operasi well-defined.
- **Contoh & latihan:** [x+i,y+j]−[x,y]=[i,y]+[x,j]+[i,j].
- **Batas & asumsi:** Subalgebra tanpa ideal tidak memberi quotient Lie umum.
- **Keterkaitan:** Alat: B30-04A, B30-05A; Pemakai: B30-18A, B30-18B, B30-18C, B30-18D, B30-18E; Orientasi: B30-06B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Aksioma turun</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menghindari pemilihan wakil khusus.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan projection linear.
- **Poin bahasan:** • menggunakan projection linear; • menurunkan alternating dan Jacobi; • menghindari pemilihan wakil khusus
- **Definisi & notasi:** I ideal,L/I vector quotient,[x+I,y+I]=[x,y]+I.
- **Rumus & prosedur:** Rangka argumen: menggunakan projection linear. menurunkan alternating dan Jacobi. menghindari pemilihan wakil khusus.
- **Contoh & latihan:** Quotient Heisenberg oleh center menjadi abelian2 dimensi.
- **Batas & asumsi:** Subalgebra tanpa ideal tidak memberi quotient Lie umum.
- **Keterkaitan:** Alat: B30-04A, B30-05A; Pemakai: tidak dicatat; Orientasi: B30-06C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. First isomorphism Lie</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjaga bracket.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk x+kerφ↦φx.
- **Poin bahasan:** • membentuk x+kerφ↦φx; • membuktikan bijeksi linear; • menjaga bracket
- **Definisi & notasi:** I ideal,L/I vector quotient,[x+I,y+I]=[x,y]+I.
- **Rumus & prosedur:** Rangka argumen: membentuk x+kerφ↦φx. membuktikan bijeksi linear. menjaga bracket.
- **Contoh & latihan:** gl2/sl2≅k abelian via trace pada char0.
- **Batas & asumsi:** Subalgebra tanpa ideal tidak memberi quotient Lie umum.
- **Keterkaitan:** Alat: B30-04A, B30-05A; Pemakai: B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: B30-06D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Correspondence ideal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan inverse maps.

**Brief:**
- **Tujuan:** Pembaca mampu memakai preimage ideal quotient.
- **Poin bahasan:** • memakai preimage ideal quotient; • memeriksa image ideal yang memuat I; • membuktikan inverse maps
- **Definisi & notasi:** I ideal,L/I vector quotient,[x+I,y+I]=[x,y]+I.
- **Rumus & prosedur:** Rangka argumen: memakai preimage ideal quotient. memeriksa image ideal yang memuat I. membuktikan inverse maps.
- **Contoh & latihan:** Ideals di L/I bersesuaian ideals L di atas I.
- **Batas & asumsi:** Subalgebra tanpa ideal tidak memberi quotient Lie umum.
- **Keterkaitan:** Alat: B30-04A, B30-05A; Pemakai: tidak dicatat; Orientasi: B30-06E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Mengapa Qh gagal quotient</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyimpulkan tidak well-defined.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung perbedaan[e,h] saat h jadi wakil0.
- **Poin bahasan:** • menghitung perbedaan[e,h] saat h jadi wakil0; • hasil nonzero mod Qh; • menyimpulkan tidak well-defined
- **Definisi & notasi:** I ideal,L/I vector quotient,[x+I,y+I]=[x,y]+I.
- **Rumus & prosedur:** Rangka argumen: menghitung perbedaan[e,h] saat h jadi wakil0. hasil nonzero mod Qh. menyimpulkan tidak well-defined.
- **Contoh & latihan:** sl2/Qh bukan quotient Lie dengan rumus biasa.
- **Batas & asumsi:** Subalgebra tanpa ideal tidak memberi quotient Lie umum.
- **Keterkaitan:** Alat: B30-04A, B30-05A; Pemakai: tidak dicatat; Orientasi: B30-07A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 7: Adjoint dan pusat</strong></summary>

**Catatan:** Jacobi menjadi representasi internal pertama.

<details>
<summary><strong>A. Linearity adjoint</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menentukan domain.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa ad_(ax+by)=a ad_x+b ad_y.
- **Poin bahasan:** • memeriksa ad_(ax+by)=a ad_x+b ad_y; • menuliskan matrix dari bracket; • menentukan domain
- **Definisi & notasi:** ad_x:L→L,y↦[x,y]; End(L) memakai commutator.
- **Rumus & prosedur:** Rangka argumen: memeriksa ad_(ax+by)=a ad_x+b ad_y. menuliskan matrix dari bracket. menentukan domain.
- **Contoh & latihan:** ad_h pada(e,f,h) ialah diag(2,−2,0).
- **Batas & asumsi:** Faithful iff Z(L)=0,bukan otomatis.
- **Keterkaitan:** Alat: B30-01C, B30-05A; Pemakai: B30-07B, B30-13A, B30-13B, B30-13C, B30-13D, B30-13E, B30-13F; Orientasi: B30-07B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Homomorfisme adjoint</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menguji basis.

**Brief:**
- **Tujuan:** Pembaca mampu memakai Jacobi dalam bentuk derivation.
- **Poin bahasan:** • memakai Jacobi dalam bentuk derivation; • memperoleh[ad_x,ad_y]=ad_[x,y]; • menguji basis
- **Definisi & notasi:** ad_x:L→L,y↦[x,y]; End(L) memakai commutator.
- **Rumus & prosedur:** Rangka argumen: memakai Jacobi dalam bentuk derivation. memperoleh[ad_x,ad_y]=ad_[x,y]. menguji basis.
- **Contoh & latihan:** ad:[L,L] tidak berarti iterasi scalar.
- **Batas & asumsi:** Faithful iff Z(L)=0,bukan otomatis.
- **Keterkaitan:** Alat: B30-01C, B30-05A, B30-07A; Pemakai: B30-08A, B30-08B, B30-08C, B30-08D, B30-08E; Orientasi: B30-07C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Kernel adjoint</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai isomorphism theorem.

**Brief:**
- **Tujuan:** Pembaca mampu menulis ad_x=0 iff[x,L]=0.
- **Poin bahasan:** • menulis ad_x=0 iff[x,L]=0; • memperoleh ker ad=Z(L); • memakai isomorphism theorem
- **Definisi & notasi:** ad_x:L→L,y↦[x,y]; End(L) memakai commutator.
- **Rumus & prosedur:** Rangka argumen: menulis ad_x=0 iff[x,L]=0. memperoleh ker ad=Z(L). memakai isomorphism theorem.
- **Contoh & latihan:** L/Z(L)≅ad(L).
- **Batas & asumsi:** Faithful iff Z(L)=0,bukan otomatis.
- **Keterkaitan:** Alat: B30-01C, B30-05A; Pemakai: tidak dicatat; Orientasi: B30-07D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Center gln</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai Eij untuk diagonal sama.

**Brief:**
- **Tujuan:** Pembaca mampu memakai commute dengan diagonal matrix units.
- **Poin bahasan:** • memakai commute dengan diagonal matrix units; • memaksa off-diagonal nol; • memakai Eij untuk diagonal sama
- **Definisi & notasi:** ad_x:L→L,y↦[x,y]; End(L) memakai commutator.
- **Rumus & prosedur:** Rangka argumen: memakai commute dengan diagonal matrix units. memaksa off-diagonal nol. memakai Eij untuk diagonal sama.
- **Contoh & latihan:** Atas Q,Z(gl2)=Q I.
- **Batas & asumsi:** Faithful iff Z(L)=0,bukan otomatis.
- **Keterkaitan:** Alat: B30-01C, B30-05A; Pemakai: tidak dicatat; Orientasi: B30-07E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Kasus adjoint nol</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjelaskan tidak faithful.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil algebra abelian nonzero.
- **Poin bahasan:** • mengambil algebra abelian nonzero; • ad setiap elemen nol; • menjelaskan tidak faithful
- **Definisi & notasi:** ad_x:L→L,y↦[x,y]; End(L) memakai commutator.
- **Rumus & prosedur:** Rangka argumen: mengambil algebra abelian nonzero. ad setiap elemen nol. menjelaskan tidak faithful.
- **Contoh & latihan:** Abelian1 dimensi dapat punya representasi faithful berbeda dari ad.
- **Batas & asumsi:** Faithful iff Z(L)=0,bukan otomatis.
- **Keterkaitan:** Alat: B30-01C, B30-05A; Pemakai: tidak dicatat; Orientasi: B30-08A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 8: Derivasi Lie sebagai algebra</strong></summary>

**Catatan:** Leibniz bracket adalah identitas aljabar,tanpa limit kalkulus.

<details>
<summary><strong>A. Uji derivasi basis</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai bilinearity.

**Brief:**
- **Tujuan:** Pembaca mampu memasukkan bracket basis.
- **Poin bahasan:** • memasukkan bracket basis; • memperoleh equations linear entries D; • memakai bilinearity
- **Definisi & notasi:** D∈End(L),D[x,y]=[Dx,y]+[x,Dy]; Der(L) ruang derivasi,ad(L) inner derivations.
- **Rumus & prosedur:** Rangka argumen: memasukkan bracket basis. memperoleh equations linear entries D. memakai bilinearity.
- **Contoh & latihan:** Pada algebra abelian semua End(L) derivations.
- **Batas & asumsi:** Tidak mengklaim setiap derivasi inner.
- **Keterkaitan:** Alat: B30-07B; Pemakai: tidak dicatat; Orientasi: B30-08B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Komutator dua derivasi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh[D,E] derivation.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan DE[x,y] dan ED[x,y].
- **Poin bahasan:** • mengembangkan DE[x,y] dan ED[x,y]; • membatalkan mixed terms; • memperoleh[D,E] derivation
- **Definisi & notasi:** D∈End(L),D[x,y]=[Dx,y]+[x,Dy]; Der(L) ruang derivasi,ad(L) inner derivations.
- **Rumus & prosedur:** Rangka argumen: mengembangkan DE[x,y] dan ED[x,y]. membatalkan mixed terms. memperoleh[D,E] derivation.
- **Contoh & latihan:** Der(L) Lie subalgebra End(L).
- **Batas & asumsi:** Tidak mengklaim setiap derivasi inner.
- **Keterkaitan:** Alat: B30-07B; Pemakai: tidak dicatat; Orientasi: B30-08C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Inner sebagai derivasi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan x dan operator.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan Jacobi untuk ad_x.
- **Poin bahasan:** • menerapkan Jacobi untuk ad_x; • menunjukkan linear image; • membedakan x dan operator
- **Definisi & notasi:** D∈End(L),D[x,y]=[Dx,y]+[x,Dy]; Der(L) ruang derivasi,ad(L) inner derivations.
- **Rumus & prosedur:** Rangka argumen: menerapkan Jacobi untuk ad_x. menunjukkan linear image. membedakan x dan operator.
- **Contoh & latihan:** ad_e(f)=h.
- **Batas & asumsi:** Tidak mengklaim setiap derivasi inner.
- **Keterkaitan:** Alat: B30-07B; Pemakai: tidak dicatat; Orientasi: B30-08D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Inner ideal di Der</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh ad_(Dx)(y).

**Brief:**
- **Tujuan:** Pembaca mampu menghitung commutator[D,ad_x](y).
- **Poin bahasan:** • menghitung commutator[D,ad_x](y); • memakai Leibniz; • memperoleh ad_(Dx)(y)
- **Definisi & notasi:** D∈End(L),D[x,y]=[Dx,y]+[x,Dy]; Der(L) ruang derivasi,ad(L) inner derivations.
- **Rumus & prosedur:** Rangka argumen: menghitung commutator[D,ad_x](y). memakai Leibniz. memperoleh ad_(Dx)(y).
- **Contoh & latihan:** Maka[Der(L),ad(L)]⊆ad(L).
- **Batas & asumsi:** Tidak mengklaim setiap derivasi inner.
- **Keterkaitan:** Alat: B30-07B; Pemakai: tidak dicatat; Orientasi: B30-08E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Outer derivation konkret</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memilih identity derivation nonzero.

**Brief:**
- **Tujuan:** Pembaca mampu memakai abelian line.
- **Poin bahasan:** • memakai abelian line; • semua ad nol; • memilih identity derivation nonzero
- **Definisi & notasi:** D∈End(L),D[x,y]=[Dx,y]+[x,Dy]; Der(L) ruang derivasi,ad(L) inner derivations.
- **Rumus & prosedur:** Rangka argumen: memakai abelian line. semua ad nol. memilih identity derivation nonzero.
- **Contoh & latihan:** Der(k)=k End sedangkan ad(k)=0.
- **Batas & asumsi:** Tidak mengklaim setiap derivasi inner.
- **Keterkaitan:** Alat: B30-07B; Pemakai: tidak dicatat; Orientasi: B30-09A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 9: Seri turunan</strong></summary>

**Catatan:** Solvable diukur derived series,bukan lower central series.

<details>
<summary><strong>A. Derived series menurun</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menghitung contoh abelian.

**Brief:**
- **Tujuan:** Pembaca mampu memakai ideal derived sebelumnya.
- **Poin bahasan:** • memakai ideal derived sebelumnya; • membuktikan nested sequence; • menghitung contoh abelian
- **Definisi & notasi:** L^(0)=L,L^(r+1)=[L^(r),L^(r)]; bracket subspaces berarti span.
- **Rumus & prosedur:** Rangka argumen: memakai ideal derived sebelumnya. membuktikan nested sequence. menghitung contoh abelian.
- **Contoh & latihan:** L abelian nonzero punya L^(1)=0,length1.
- **Batas & asumsi:** Derived length dicatat dari index tahap nol pertama.
- **Keterkaitan:** Alat: B30-04C; Pemakai: B30-10A, B30-10B, B30-10C, B30-10D, B30-10E; Orientasi: B30-09B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Borel dua dimensi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyatakan length2.

**Brief:**
- **Tujuan:** Pembaca mampu memakai basis h,e dengan[h,e]=e.
- **Poin bahasan:** • memakai basis h,e dengan[h,e]=e; • menghitung derived=ke lalu0; • menyatakan length2
- **Definisi & notasi:** L^(0)=L,L^(r+1)=[L^(r),L^(r)]; bracket subspaces berarti span.
- **Rumus & prosedur:** Rangka argumen: memakai basis h,e dengan[h,e]=e. menghitung derived=ke lalu0. menyatakan length2.
- **Contoh & latihan:** Representasi h=diag(1,0),e=E12.
- **Batas & asumsi:** Derived length dicatat dari index tahap nol pertama.
- **Keterkaitan:** Alat: B30-04C; Pemakai: tidak dicatat; Orientasi: B30-09C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Subalgebra dan quotient solvable</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan inheritance.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan derived terms inklusi dan projection.
- **Poin bahasan:** • membandingkan derived terms inklusi dan projection; • memakai termination; • membuktikan inheritance
- **Definisi & notasi:** L^(0)=L,L^(r+1)=[L^(r),L^(r)]; bracket subspaces berarti span.
- **Rumus & prosedur:** Rangka argumen: membandingkan derived terms inklusi dan projection. memakai termination. membuktikan inheritance.
- **Contoh & latihan:** Tidak memerlukan classification Lie algebras.
- **Batas & asumsi:** Derived length dicatat dari index tahap nol pertama.
- **Keterkaitan:** Alat: B30-04C; Pemakai: tidak dicatat; Orientasi: B30-09D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Extension solvable</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mendapat bound length sum.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan extension dua Lie algebras solvable tetap solvable.
- **Poin bahasan:** • bila I dan L/I solvable,maka satu derived term L berada I; • iterasi derived I; • mendapat bound length sum
- **Definisi & notasi:** L^(0)=L,L^(r+1)=[L^(r),L^(r)]; bracket subspaces berarti span.
- **Rumus & prosedur:** Rangka argumen: bila I dan L/I solvable,maka satu derived term L berada I. iterasi derived I. mendapat bound length sum.
- **Contoh & latihan:** Normality analog grup tidak dipakai sebagai pengganti proof.
- **Batas & asumsi:** Derived length dicatat dari index tahap nol pertama.
- **Keterkaitan:** Alat: B30-04C; Pemakai: tidak dicatat; Orientasi: B30-09E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Perfect bukan solvable</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi contoh sl2 char0.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali[L,L]=L nonzero.
- **Poin bahasan:** • mengenali[L,L]=L nonzero; • series konstan; • memberi contoh sl2 char0
- **Definisi & notasi:** L^(0)=L,L^(r+1)=[L^(r),L^(r)]; bracket subspaces berarti span.
- **Rumus & prosedur:** Rangka argumen: mengenali[L,L]=L nonzero. series konstan. memberi contoh sl2 char0.
- **Contoh & latihan:** e=[h,e]/2,f=−[h,f]/2,h=[e,f].
- **Batas & asumsi:** Derived length dicatat dari index tahap nol pertama.
- **Keterkaitan:** Alat: B30-04C; Pemakai: tidak dicatat; Orientasi: B30-10A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 10: Lower central dan nilpotency</strong></summary>

**Catatan:** Bracket selalu dengan L,membedakan nilpotent dari solvable.

<details>
<summary><strong>A. Ideal lower central</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menutup sequence.

**Brief:**
- **Tujuan:** Pembaca mampu memakai Jacobi untuk bracket subspaces.
- **Poin bahasan:** • memakai Jacobi untuk bracket subspaces; • membuktikan γr ideals; • menutup sequence
- **Definisi & notasi:** γ1=L,γ_(r+1)=[L,γr]; class c bila γ_(c+1)=0,γc≠0.
- **Rumus & prosedur:** Rangka argumen: memakai Jacobi untuk bracket subspaces. membuktikan γr ideals. menutup sequence.
- **Contoh & latihan:** Abelian nonzero class1.
- **Batas & asumsi:** Algebra nol diberi class0 secara konvensi.
- **Keterkaitan:** Alat: B30-09A; Pemakai: B30-11A, B30-11B, B30-11C, B30-11D, B30-11E; Orientasi: B30-10B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Nilpotent mengimplikasikan solvable</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak perlu bound optimal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan L^(r)⊆γ_(r+1) via induction.
- **Poin bahasan:** • membuktikan L^(r)⊆γ_(r+1) via induction; • memakai termination lower central; • tidak perlu bound optimal
- **Definisi & notasi:** γ1=L,γ_(r+1)=[L,γr]; class c bila γ_(c+1)=0,γc≠0.
- **Rumus & prosedur:** Rangka argumen: membuktikan L^(r)⊆γ_(r+1) via induction. memakai termination lower central. tidak perlu bound optimal.
- **Contoh & latihan:** Heisenberg class2 juga solvable.
- **Batas & asumsi:** Algebra nol diberi class0 secara konvensi.
- **Keterkaitan:** Alat: B30-09A; Pemakai: tidak dicatat; Orientasi: B30-10C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Solvable tidak nilpotent</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: derived tetap terminates.

**Brief:**
- **Tujuan:** Pembaca mampu memakai[h,e]=e.
- **Poin bahasan:** • memakai[h,e]=e; • lower central γ2=ke dan γr=ke selanjutnya; • derived tetap terminates
- **Definisi & notasi:** γ1=L,γ_(r+1)=[L,γr]; class c bila γ_(c+1)=0,γc≠0.
- **Rumus & prosedur:** Rangka argumen: memakai[h,e]=e. lower central γ2=ke dan γr=ke selanjutnya. derived tetap terminates.
- **Contoh & latihan:** Borel2 menjadi certificate pemisahan.
- **Batas & asumsi:** Algebra nol diberi class0 secara konvensi.
- **Keterkaitan:** Alat: B30-09A; Pemakai: tidak dicatat; Orientasi: B30-10D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Center algebra nilpotent</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menaruh γc di center.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil γc terakhir nonzero.
- **Poin bahasan:** • mengambil γc terakhir nonzero; • [L,γc]=0; • menaruh γc di center
- **Definisi & notasi:** γ1=L,γ_(r+1)=[L,γr]; class c bila γ_(c+1)=0,γc≠0.
- **Rumus & prosedur:** Rangka argumen: mengambil γc terakhir nonzero. [L,γc]=0. menaruh γc di center.
- **Contoh & latihan:** Nonzero nilpotent finite class pasti center nonzero.
- **Batas & asumsi:** Algebra nol diberi class0 secara konvensi.
- **Keterkaitan:** Alat: B30-09A; Pemakai: tidak dicatat; Orientasi: B30-10E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Upper triangular ketat</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh nilpotency bound n−1.

**Brief:**
- **Tujuan:** Pembaca mampu memakai superdiagonal distance products.
- **Poin bahasan:** • memakai superdiagonal distance products; • bracket menaikkan distance; • memperoleh nilpotency bound n−1
- **Definisi & notasi:** γ1=L,γ_(r+1)=[L,γr]; class c bila γ_(c+1)=0,γc≠0.
- **Rumus & prosedur:** Rangka argumen: memakai superdiagonal distance products. bracket menaikkan distance. memperoleh nilpotency bound n−1.
- **Contoh & latihan:** Strict upper triangular3×3 class2.
- **Batas & asumsi:** Algebra nol diberi class0 secara konvensi.
- **Keterkaitan:** Alat: B30-09A; Pemakai: tidak dicatat; Orientasi: B30-11A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 11: Heisenberg sebagai contoh lengkap</strong></summary>

**Catatan:** Satu central bracket memberi quotient,center dan derivasi yang terukur.

<details>
<summary><strong>A. Jacobi Heisenberg</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: Jacobi terpenuhi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Jacobi Heisenberg melalui centrality hasil bracket.
- **Poin bahasan:** • inner bracket selalu kelipatan z; • outer bracket nol; • Jacobi terpenuhi
- **Definisi & notasi:** H basis x,y,z,[x,y]=z,[x,z]=[y,z]=0 atas Q.
- **Rumus & prosedur:** Rangka argumen: inner bracket selalu kelipatan z. outer bracket nol. Jacobi terpenuhi.
- **Contoh & latihan:** x=E12,y=E23,z=E13.
- **Batas & asumsi:** H berdimensi3,bukan grup Heisenberg atau manifold.
- **Keterkaitan:** Alat: B30-02C, B30-10A; Pemakai: tidak dicatat; Orientasi: B30-11B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Center dan derived H</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh Z(H)=[H,H]=Qz.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung[ax+by+cz,x] dan[y].
- **Poin bahasan:** • menghitung[ax+by+cz,x] dan[y]; • memaksa a=b=0; • memperoleh Z(H)=[H,H]=Qz
- **Definisi & notasi:** H basis x,y,z,[x,y]=z,[x,z]=[y,z]=0 atas Q.
- **Rumus & prosedur:** Rangka argumen: menghitung[ax+by+cz,x] dan[y]. memaksa a=b=0. memperoleh Z(H)=[H,H]=Qz.
- **Contoh & latihan:** Center1 dimensi,abelianization2 dimensi.
- **Batas & asumsi:** H berdimensi3,bukan grup Heisenberg atau manifold.
- **Keterkaitan:** Alat: B30-02C, B30-10A; Pemakai: B30-12A, B30-12B, B30-12C, B30-12D, B30-12E, B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: B30-11C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Nilpotency H</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: nilpotency class2.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung γ2=Qz,γ3=0.
- **Poin bahasan:** • menghitung γ2=Qz,γ3=0; • memeriksa γ2 nonzero; • nilpotency class2
- **Definisi & notasi:** H basis x,y,z,[x,y]=z,[x,z]=[y,z]=0 atas Q.
- **Rumus & prosedur:** Rangka argumen: menghitung γ2=Qz,γ3=0. memeriksa γ2 nonzero. nilpotency class2.
- **Contoh & latihan:** Derived length2 juga,namun definisinya berbeda.
- **Batas & asumsi:** H berdimensi3,bukan grup Heisenberg atau manifold.
- **Keterkaitan:** Alat: B30-02C, B30-10A; Pemakai: tidak dicatat; Orientasi: B30-11D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Ideal Heisenberg</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: quotient satu dimensi abelian.

**Brief:**
- **Tujuan:** Pembaca mampu menguji span(x,z).
- **Poin bahasan:** • menguji span(x,z); • bracket L masuk Qz; • quotient satu dimensi abelian
- **Definisi & notasi:** H basis x,y,z,[x,y]=z,[x,z]=[y,z]=0 atas Q.
- **Rumus & prosedur:** Rangka argumen: menguji span(x,z). bracket L masuk Qz. quotient satu dimensi abelian.
- **Contoh & latihan:** Qx sendiri subalgebra tetapi bukan ideal.
- **Batas & asumsi:** H berdimensi3,bukan grup Heisenberg atau manifold.
- **Keterkaitan:** Alat: B30-02C, B30-10A; Pemakai: tidak dicatat; Orientasi: B30-11E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Derivasi diagonal H</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa pasangan lain.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan Dx=ax,Dy=by.
- **Poin bahasan:** • menetapkan Dx=ax,Dy=by; • Leibniz memaksa Dz=(a+b)z; • memeriksa pasangan lain
- **Definisi & notasi:** H basis x,y,z,[x,y]=z,[x,z]=[y,z]=0 atas Q.
- **Rumus & prosedur:** Rangka argumen: menetapkan Dx=ax,Dy=by. Leibniz memaksa Dz=(a+b)z. memeriksa pasangan lain.
- **Contoh & latihan:** a=b=1 memberi diag(1,1,2),outer karena image inner di Qz.
- **Batas & asumsi:** H berdimensi3,bukan grup Heisenberg atau manifold.
- **Keterkaitan:** Alat: B30-02C, B30-10A; Pemakai: tidak dicatat; Orientasi: B30-12A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 12: Automorfisme Heisenberg secara aljabar</strong></summary>

**Catatan:** Aksi pada quotient menentukan skala pusat tetapi masih menyisakan central shifts.

<details>
<summary><strong>A. Citra pusat automorfisme</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai bracket generator.

**Brief:**
- **Tujuan:** Pembaca mampu memakai Z(H)=kz characteristic.
- **Poin bahasan:** • memakai Z(H)=kz characteristic; • φz=λz dengan λ≠0; • memakai bracket generator
- **Definisi & notasi:** H basis x,y,z,[x,y]=z; A=[[a,b],[c,d]],φx=ax+cy+pz,φy=bx+dy+qz.
- **Rumus & prosedur:** Rangka argumen: memakai Z(H)=kz characteristic. φz=λz dengan λ≠0. memakai bracket generator.
- **Contoh & latihan:** Center preserved oleh semua Lie automorphisms.
- **Batas & asumsi:** Ini matrix algebraic description,bukan kajian Lie group/manifold.
- **Keterkaitan:** Alat: B30-05A, B30-11B; Pemakai: tidak dicatat; Orientasi: B30-12B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Skala determinant pusat</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh λ=det A.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung[φx,φy]=(ad−bc)z.
- **Poin bahasan:** • menghitung[φx,φy]=(ad−bc)z; • membandingkan φ[x,y]; • memperoleh λ=det A
- **Definisi & notasi:** H basis x,y,z,[x,y]=z; A=[[a,b],[c,d]],φx=ax+cy+pz,φy=bx+dy+qz.
- **Rumus & prosedur:** Rangka argumen: menghitung[φx,φy]=(ad−bc)z. membandingkan φ[x,y]. memperoleh λ=det A.
- **Contoh & latihan:** Aksi quotient invertible memaksa det A≠0.
- **Batas & asumsi:** Ini matrix algebraic description,bukan kajian Lie group/manifold.
- **Keterkaitan:** Alat: B30-05A, B30-11B; Pemakai: tidak dicatat; Orientasi: B30-12C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Central shifts bebas</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperluas map linear.

**Brief:**
- **Tujuan:** Pembaca mampu menambahkan pz,qz pada images generator.
- **Poin bahasan:** • menambahkan pz,qz pada images generator; • central brackets tidak berubah; • memperluas map linear
- **Definisi & notasi:** H basis x,y,z,[x,y]=z; A=[[a,b],[c,d]],φx=ax+cy+pz,φy=bx+dy+qz.
- **Rumus & prosedur:** Rangka argumen: menambahkan pz,qz pada images generator. central brackets tidak berubah. memperluas map linear.
- **Contoh & latihan:** x↦x+z,y↦y,z↦z automorphism nontrivial.
- **Batas & asumsi:** Ini matrix algebraic description,bukan kajian Lie group/manifold.
- **Keterkaitan:** Alat: B30-05A, B30-11B; Pemakai: tidak dicatat; Orientasi: B30-12D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Matrix automorfisme lengkap</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan semua map formula bijective hom.

**Brief:**
- **Tujuan:** Pembaca mampu menulis matrix columns(a,c,p),(b,d,q),(0,0,det A).
- **Poin bahasan:** • menulis matrix columns(a,c,p),(b,d,q),(0,0,det A); • determinant total(det A)²; • membuktikan semua map formula bijective hom
- **Definisi & notasi:** H basis x,y,z,[x,y]=z; A=[[a,b],[c,d]],φx=ax+cy+pz,φy=bx+dy+qz.
- **Rumus & prosedur:** Rangka argumen: menulis matrix columns(a,c,p),(b,d,q),(0,0,det A). determinant total(det A)². membuktikan semua map formula bijective hom.
- **Contoh & latihan:** a=d=2,b=c=p=q=0 memberi z↦4z.
- **Batas & asumsi:** Ini matrix algebraic description,bukan kajian Lie group/manifold.
- **Keterkaitan:** Alat: B30-05A, B30-11B; Pemakai: tidak dicatat; Orientasi: B30-12E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Aksi quotient bukan faithful</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: φ sendiri bukan identity.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil central shift nonzero.
- **Poin bahasan:** • mengambil central shift nonzero; • induced map H/Z(H) identity; • φ sendiri bukan identity
- **Definisi & notasi:** H basis x,y,z,[x,y]=z; A=[[a,b],[c,d]],φx=ax+cy+pz,φy=bx+dy+qz.
- **Rumus & prosedur:** Rangka argumen: mengambil central shift nonzero. induced map H/Z(H) identity. φ sendiri bukan identity.
- **Contoh & latihan:** Informasi quotient saja tidak menentukan seluruh automorphism.
- **Batas & asumsi:** Ini matrix algebraic description,bukan kajian Lie group/manifold.
- **Keterkaitan:** Alat: B30-05A, B30-11B; Pemakai: tidak dicatat; Orientasi: B30-13A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 13: sl2 dan perubahan characteristic</strong></summary>

**Catatan:** Tiga relasi mengendalikan contoh,namun division2 wajib sah.

<details>
<summary><strong>A. Tabel sl2</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa closure.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung[h,e]=2e,[h,f]=−2f,[e,f]=h.
- **Poin bahasan:** • menghitung[h,e]=2e,[h,f]=−2f,[e,f]=h; • melengkapi diagonal nol dan skew; • memeriksa closure
- **Definisi & notasi:** k=Q atau C,e=E12,f=E21,h=diag(1,−1); sl2 span(e,f,h).
- **Rumus & prosedur:** Rangka argumen: menghitung[h,e]=2e,[h,f]=−2f,[e,f]=h. melengkapi diagonal nol dan skew. memeriksa closure.
- **Contoh & latihan:** Sembilan ordered pairs basis.
- **Batas & asumsi:** Characteristic0 untuk simplicity dan weight arguments di sini.
- **Keterkaitan:** Alat: B30-02C, B30-07A; Pemakai: B30-13C, B30-14A, B30-14B, B30-14C, B30-14D, B30-14E, B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: B30-13B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Center sl2</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: bracket dengan e memaksa c=0.

**Brief:**
- **Tujuan:** Pembaca mampu mengkomutasi ae+bf+ch dengan h.
- **Poin bahasan:** • mengkomutasi ae+bf+ch dengan h; • a=b=0; • bracket dengan e memaksa c=0
- **Definisi & notasi:** k=Q atau C,e=E12,f=E21,h=diag(1,−1); sl2 span(e,f,h).
- **Rumus & prosedur:** Rangka argumen: mengkomutasi ae+bf+ch dengan h. a=b=0. bracket dengan e memaksa c=0.
- **Contoh & latihan:** Z(sl2)=0 sehingga ad faithful.
- **Batas & asumsi:** Characteristic0 untuk simplicity dan weight arguments di sini.
- **Keterkaitan:** Alat: B30-02C, B30-07A; Pemakai: B30-13C; Orientasi: B30-13C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Ideal sl2</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: brackets menghasilkan semua basis.

**Brief:**
- **Tujuan:** Pembaca mampu memakai eigenspace projection polynomial ad_h.
- **Poin bahasan:** • memakai eigenspace projection polynomial ad_h; • nonzero ideal mengandung satu e,f atau h; • brackets menghasilkan semua basis
- **Definisi & notasi:** k=Q atau C,e=E12,f=E21,h=diag(1,−1); sl2 span(e,f,h).
- **Rumus & prosedur:** Rangka argumen: memakai eigenspace projection polynomial ad_h. nonzero ideal mengandung satu e,f atau h. brackets menghasilkan semua basis.
- **Contoh & latihan:** Membuktikan simplicity sl2,tanpa classification semisimple.
- **Batas & asumsi:** Characteristic0 untuk simplicity dan weight arguments di sini.
- **Keterkaitan:** Alat: B30-02C, B30-07A, B30-13A, B30-13B; Pemakai: tidak dicatat; Orientasi: B30-13D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Trace-zero bukan associative subalgebra</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyatakan closure hanya bracket.

**Brief:**
- **Tujuan:** Pembaca mampu mengalikan h²=I.
- **Poin bahasan:** • mengalikan h²=I; • trace I=2; • menyatakan closure hanya bracket
- **Definisi & notasi:** k=Q atau C,e=E12,f=E21,h=diag(1,−1); sl2 span(e,f,h).
- **Rumus & prosedur:** Rangka argumen: mengalikan h²=I. trace I=2. menyatakan closure hanya bracket.
- **Contoh & latihan:** Jangan menyamakan Lie subalgebra dan associative subalgebra.
- **Batas & asumsi:** Characteristic0 untuk simplicity dan weight arguments di sini.
- **Keterkaitan:** Alat: B30-02C, B30-07A; Pemakai: tidak dicatat; Orientasi: B30-13E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Char2 contrast</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: relasi2e menjadi0.

**Brief:**
- **Tujuan:** Pembaca mampu mereduksi trace condition.
- **Poin bahasan:** • mereduksi trace condition; • I menjadi tracezero dan central; • simplicity gagal; • relasi2e menjadi0
- **Definisi & notasi:** k=Q atau C,e=E12,f=E21,h=diag(1,−1); sl2 span(e,f,h).
- **Rumus & prosedur:** Rangka argumen: mereduksi trace condition. I menjadi tracezero dan central. simplicity gagal. relasi2e menjadi0.
- **Contoh & latihan:** sl2(F2) tidak sama structural dengan sl2(Q).
- **Batas & asumsi:** Characteristic0 untuk simplicity dan weight arguments di sini.
- **Keterkaitan:** Alat: B30-02C, B30-07A; Pemakai: tidak dicatat; Orientasi: B30-13F; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>F. Dossier koefisien struktur sl2</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mencocokkan bracket asal.

**Brief:**
- **Tujuan:** Pembaca mampu menulis matrices ad_e,ad_f,ad_h.
- **Poin bahasan:** • menulis matrices ad_e,ad_f,ad_h; • memeriksa commutator operator; • mencocokkan bracket asal
- **Definisi & notasi:** k=Q atau C,e=E12,f=E21,h=diag(1,−1); sl2 span(e,f,h).
- **Rumus & prosedur:** Rangka argumen: menulis matrices ad_e,ad_f,ad_h. memeriksa commutator operator. mencocokkan bracket asal.
- **Contoh & latihan:** ad_h diag(2,−2,0),ad_e(f)=h,ad_e(h)=−2e.
- **Batas & asumsi:** Characteristic0 untuk simplicity dan weight arguments di sini.
- **Keterkaitan:** Alat: B30-02C, B30-07A; Pemakai: tidak dicatat; Orientasi: B30-14A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 14: Representasi Lie dasar</strong></summary>

**Catatan:** Representasi Lie menjaga bracket,bukan multiplication associative generator.

<details>
<summary><strong>A. Aksi pada vector</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai Jacobi L.

**Brief:**
- **Tujuan:** Pembaca mampu menulis x·v=ρ(x)v.
- **Poin bahasan:** • menulis x·v=ρ(x)v; • menurunkan[x,y]·v=x·(y·v)−y·(x·v); • memakai Jacobi L
- **Definisi & notasi:** ρ:L→gl(V) linear denganρ[x,y]=ρxρy−ρyρx.
- **Rumus & prosedur:** Rangka argumen: menulis x·v=ρ(x)v. menurunkan[x,y]·v=x·(y·v)−y·(x·v). memakai Jacobi L.
- **Contoh & latihan:** Representation tidak harus mengirim setiap x ke invertible matrix.
- **Batas & asumsi:** Ini berbeda dari group hom G→GL(V) Buku31.
- **Keterkaitan:** Alat: B30-05A, B30-13A; Pemakai: B30-16A, B30-16B, B30-16C, B30-16D, B30-16E, B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: B30-14B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Representasi trivial</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mengenali setiap subspace invariant.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim semua x ke operator0.
- **Poin bahasan:** • mengirim semua x ke operator0; • memeriksa relasi; • mengenali setiap subspace invariant
- **Definisi & notasi:** ρ:L→gl(V) linear denganρ[x,y]=ρxρy−ρyρx.
- **Rumus & prosedur:** Rangka argumen: mengirim semua x ke operator0. memeriksa relasi. mengenali setiap subspace invariant.
- **Contoh & latihan:** Dimension V tidak perlu0.
- **Batas & asumsi:** Ini berbeda dari group hom G→GL(V) Buku31.
- **Keterkaitan:** Alat: B30-05A, B30-13A; Pemakai: tidak dicatat; Orientasi: B30-14C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Representasi natural sl2</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menghitung e,f pada standard basis.

**Brief:**
- **Tujuan:** Pembaca mampu memakai inclusion matrices2×2.
- **Poin bahasan:** • memakai inclusion matrices2×2; • menguji tiga relasi; • menghitung e,f pada standard basis
- **Definisi & notasi:** ρ:L→gl(V) linear denganρ[x,y]=ρxρy−ρyρx.
- **Rumus & prosedur:** Rangka argumen: memakai inclusion matrices2×2. menguji tiga relasi. menghitung e,f pada standard basis.
- **Contoh & latihan:** Natural2 dimensi faithful.
- **Batas & asumsi:** Ini berbeda dari group hom G→GL(V) Buku31.
- **Keterkaitan:** Alat: B30-05A, B30-13A; Pemakai: tidak dicatat; Orientasi: B30-14D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. One-dimensional Lie action</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: faktor melalui abelianization.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi aksi Lie satu dimensi melalui abelianization.
- **Poin bahasan:** • commutator scalars nol; • action harus vanish pada[L,L]; • faktor melalui abelianization
- **Definisi & notasi:** ρ:L→gl(V) linear denganρ[x,y]=ρxρy−ρyρx.
- **Rumus & prosedur:** Rangka argumen: commutator scalars nol. action harus vanish pada[L,L]. faktor melalui abelianization.
- **Contoh & latihan:** sl2 hanya punya one-dimensional trivial representation.
- **Batas & asumsi:** Ini berbeda dari group hom G→GL(V) Buku31.
- **Keterkaitan:** Alat: B30-05A, B30-13A; Pemakai: tidak dicatat; Orientasi: B30-14E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Intertwiner Lie</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyusun linear equations.

**Brief:**
- **Tujuan:** Pembaca mampu mensyaratkan Tρx=σxT.
- **Poin bahasan:** • mensyaratkan Tρx=σxT; • kernel/image invariant; • menyusun linear equations
- **Definisi & notasi:** ρ:L→gl(V) linear denganρ[x,y]=ρxρy−ρyρx.
- **Rumus & prosedur:** Rangka argumen: mensyaratkan Tρx=σxT. kernel/image invariant. menyusun linear equations.
- **Contoh & latihan:** Scalar identity intertwines setiap representation dengan dirinya.
- **Batas & asumsi:** Ini berbeda dari group hom G→GL(V) Buku31.
- **Keterkaitan:** Alat: B30-05A, B30-13A; Pemakai: B30-15A, B30-15B, B30-15C, B30-15D, B30-15E; Orientasi: B30-15A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 15: Subrepresentasi,quotient dan dual Lie</strong></summary>

**Catatan:** Invariance dan tanda minus memastikan dual menjaga bracket.

<details>
<summary><strong>A. Subrepresentation invariant</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membatasi aksi.

**Brief:**
- **Tujuan:** Pembaca mampu menguji generator L pada basis W.
- **Poin bahasan:** • menguji generator L pada basis W; • memakai linearity untuk semua L; • membatasi aksi
- **Definisi & notasi:** W invariant bilaρ(L)W⊆W; ρ*(x)φ=−φ∘ρ(x).
- **Rumus & prosedur:** Rangka argumen: menguji generator L pada basis W. memakai linearity untuk semua L. membatasi aksi.
- **Contoh & latihan:** Qe di adjoint sl2 tidak invariant terhadap f.
- **Batas & asumsi:** Dual memakai minus,bukan group inverse per elemen x.
- **Keterkaitan:** Alat: B30-14E; Pemakai: B30-17A, B30-17B, B30-17C, B30-17D, B30-17E; Orientasi: B30-15B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Quotient representation</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menurunkan identity commutator.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan x·(v+W)=xv+W.
- **Poin bahasan:** • mendefinisikan x·(v+W)=xv+W; • memakai invariance W; • menurunkan identity commutator
- **Definisi & notasi:** W invariant bilaρ(L)W⊆W; ρ*(x)φ=−φ∘ρ(x).
- **Rumus & prosedur:** Rangka argumen: mendefinisikan x·(v+W)=xv+W. memakai invariance W. menurunkan identity commutator.
- **Contoh & latihan:** Tanpa invariance formula quotient ambigu.
- **Batas & asumsi:** Dual memakai minus,bukan group inverse per elemen x.
- **Keterkaitan:** Alat: B30-14E; Pemakai: tidak dicatat; Orientasi: B30-15C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Direct sum Lie action</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa invariant summands.

**Brief:**
- **Tujuan:** Pembaca mampu membuat block diagonal matrices.
- **Poin bahasan:** • membuat block diagonal matrices; • bracket bekerja per block; • memeriksa invariant summands
- **Definisi & notasi:** W invariant bilaρ(L)W⊆W; ρ*(x)φ=−φ∘ρ(x).
- **Rumus & prosedur:** Rangka argumen: membuat block diagonal matrices. bracket bekerja per block. memeriksa invariant summands.
- **Contoh & latihan:** Trivial line⊕natural sl2 berdimensi3.
- **Batas & asumsi:** Dual memakai minus,bukan group inverse per elemen x.
- **Keterkaitan:** Alat: B30-14E; Pemakai: tidak dicatat; Orientasi: B30-15D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Tanda dual Lie</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan hom.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung commutator dua negative transposes.
- **Poin bahasan:** • menghitung commutator dua negative transposes; • memperoleh−ρ([x,y])ᵀ; • membuktikan hom
- **Definisi & notasi:** W invariant bilaρ(L)W⊆W; ρ*(x)φ=−φ∘ρ(x).
- **Rumus & prosedur:** Rangka argumen: menghitung commutator dua negative transposes. memperoleh−ρ([x,y])ᵀ. membuktikan hom.
- **Contoh & latihan:** Tanpa minus,transpose membalik commutator.
- **Batas & asumsi:** Dual memakai minus,bukan group inverse per elemen x.
- **Keterkaitan:** Alat: B30-14E; Pemakai: B30-16A, B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: B30-15E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Irreducible dan indecomposable</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi Jordan action satu-dimensional L yang indecomposable reducible.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan irreducible sebagai tiada proper nonzero invariant subspace.
- **Poin bahasan:** • mendefinisikan irreducible sebagai tiada proper nonzero invariant subspace; • mendefinisikan indecomposable sebagai tiada invariant direct-sum splitting; • memberi Jordan action satu-dimensional L yang indecomposable reducible
- **Definisi & notasi:** W invariant bilaρ(L)W⊆W; ρ*(x)φ=−φ∘ρ(x).
- **Rumus & prosedur:** Rangka argumen: mendefinisikan irreducible sebagai tiada proper nonzero invariant subspace. mendefinisikan indecomposable sebagai tiada invariant direct-sum splitting. memberi Jordan action satu-dimensional L yang indecomposable reducible.
- **Contoh & latihan:** Satu operator Jordan2 memberi indecomposable tetapi reducible.
- **Batas & asumsi:** Dual memakai minus,bukan group inverse per elemen x.
- **Keterkaitan:** Alat: B30-14E; Pemakai: tidak dicatat; Orientasi: B30-16A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 16: Tensor dan Hom representasi Lie</strong></summary>

**Catatan:** Aksi tensor adalah sum,berbeda dari product pada grup.

<details>
<summary><strong>A. Diagonal tensor Lie</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menulis operator sum.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan x pada v⊗w di dua slots.
- **Poin bahasan:** • menerapkan x pada v⊗w di dua slots; • memeriksa bilinear descent; • menulis operator sum
- **Definisi & notasi:** ρ_(V⊗W)(x)=ρV(x)⊗I+I⊗ρW(x); Hom action x·T=σxT−Tρx.
- **Rumus & prosedur:** Rangka argumen: menerapkan x pada v⊗w di dua slots. memeriksa bilinear descent. menulis operator sum.
- **Contoh & latihan:** Untuk h natural sl2,eigenvalues tensor adalah2,0,0,−2.
- **Batas & asumsi:** Tensor algebra Buku29 sebagai bekal,tidak dibangun ulang.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D; Pemakai: tidak dicatat; Orientasi: B30-16B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Bracket tensor action</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mendapat aksi[x,y].

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan commutator sums.
- **Poin bahasan:** • mengembangkan commutator sums; • cross terms commute; • mendapat aksi[x,y]
- **Definisi & notasi:** ρ_(V⊗W)(x)=ρV(x)⊗I+I⊗ρW(x); Hom action x·T=σxT−Tρx.
- **Rumus & prosedur:** Rangka argumen: mengembangkan commutator sums. cross terms commute. mendapat aksi[x,y].
- **Contoh & latihan:** Bukan ρx⊗σx yang linear dalam x.
- **Batas & asumsi:** Tensor algebra Buku29 sebagai bekal,tidak dibangun ulang.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D; Pemakai: tidak dicatat; Orientasi: B30-16C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Hom sebagai dual tensor</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa invariant maps.

**Brief:**
- **Tujuan:** Pembaca mampu memakai V*⊗W≅Hom.
- **Poin bahasan:** • memakai V*⊗W≅Hom; • menurunkan σxT−Tρx; • memeriksa invariant maps
- **Definisi & notasi:** ρ_(V⊗W)(x)=ρV(x)⊗I+I⊗ρW(x); Hom action x·T=σxT−Tρx.
- **Rumus & prosedur:** Rangka argumen: memakai V*⊗W≅Hom. menurunkan σxT−Tρx. memeriksa invariant maps.
- **Contoh & latihan:** Hom invariants tepat intertwiners Lie.
- **Batas & asumsi:** Tensor algebra Buku29 sebagai bekal,tidak dibangun ulang.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D; Pemakai: tidak dicatat; Orientasi: B30-16D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Symmetric dan exterior invariant</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menghitung degree.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan aksi Lie ke symmetric dan exterior powers.
- **Poin bahasan:** • aksi tensor menjaga commutation dan square ideal; • turun ke S^rV danΛ^rV; • menghitung degree
- **Definisi & notasi:** ρ_(V⊗W)(x)=ρV(x)⊗I+I⊗ρW(x); Hom action x·T=σxT−Tρx.
- **Rumus & prosedur:** Rangka argumen: aksi tensor menjaga commutation dan square ideal. turun ke S^rV danΛ^rV. menghitung degree.
- **Contoh & latihan:** Λ² natural sl2 trivial karena trace0.
- **Batas & asumsi:** Tensor algebra Buku29 sebagai bekal,tidak dibangun ulang.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D; Pemakai: tidak dicatat; Orientasi: B30-16E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Perbedaan tensor group</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menulis pemilik bab.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan ρ(g)⊗σ(g) dengan sum operator Lie.
- **Poin bahasan:** • membandingkan ρ(g)⊗σ(g) dengan sum operator Lie; • menguji identity dan linearity; • menulis pemilik bab
- **Definisi & notasi:** ρ_(V⊗W)(x)=ρV(x)⊗I+I⊗ρW(x); Hom action x·T=σxT−Tρx.
- **Rumus & prosedur:** Rangka argumen: membandingkan ρ(g)⊗σ(g) dengan sum operator Lie. menguji identity dan linearity. menulis pemilik bab.
- **Contoh & latihan:** Tidak menurunkan Lie group lewat differentiating di buku ini.
- **Batas & asumsi:** Tensor algebra Buku29 sebagai bekal,tidak dibangun ulang.
- **Keterkaitan:** Alat: B29-08B, B29-13D, B30-14A, B30-15D; Pemakai: tidak dicatat; Orientasi: B30-17A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 17: Model polynomial sl2</strong></summary>

**Catatan:** Formal partial derivative menghasilkan keluarga representasi irreducible yang dibuktikan langsung.

<details>
<summary><strong>A. Formal derivations polynomial</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperluas linear.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan ∂x(x^ay^b)=a x^(a−1)y^b.
- **Poin bahasan:** • mendefinisikan ∂x(x^ay^b)=a x^(a−1)y^b; • membuktikan Leibniz pada monomials; • memperluas linear
- **Definisi & notasi:** k=C,m≥0,Pm homogeneous degree m pada x,y;e=x∂y,f=y∂x,h=x∂x−y∂y.
- **Rumus & prosedur:** Rangka argumen: mendefinisikan ∂x(x^ay^b)=a x^(a−1)y^b. membuktikan Leibniz pada monomials. memperluas linear.
- **Contoh & latihan:** [x∂y,y∂x]=x∂x−y∂y.
- **Batas & asumsi:** Formal derivative aljabar; tanpa integrasi ke Lie group atau classification semua irreps.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A; Pemakai: tidak dicatat; Orientasi: B30-17B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Basis weights</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan m+1 eigenvalues.

**Brief:**
- **Tujuan:** Pembaca mampu memakai vi=x^(m−i)y^i.
- **Poin bahasan:** • memakai vi=x^(m−i)y^i; • menghitung hvi=(m−2i)vi; • membedakan m+1 eigenvalues
- **Definisi & notasi:** k=C,m≥0,Pm homogeneous degree m pada x,y;e=x∂y,f=y∂x,h=x∂x−y∂y.
- **Rumus & prosedur:** Rangka argumen: memakai vi=x^(m−i)y^i. menghitung hvi=(m−2i)vi. membedakan m+1 eigenvalues.
- **Contoh & latihan:** m=2 weights2,0,−2.
- **Batas & asumsi:** Formal derivative aljabar; tanpa integrasi ke Lie group atau classification semua irreps.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A; Pemakai: B30-17E; Orientasi: B30-17C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Raising dan lowering</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi zero pada endpoints.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung evi=i v_(i−1).
- **Poin bahasan:** • menghitung evi=i v_(i−1); • fvi=(m−i)v_(i+1); • memberi zero pada endpoints
- **Definisi & notasi:** k=C,m≥0,Pm homogeneous degree m pada x,y;e=x∂y,f=y∂x,h=x∂x−y∂y.
- **Rumus & prosedur:** Rangka argumen: menghitung evi=i v_(i−1). fvi=(m−i)v_(i+1). memberi zero pada endpoints.
- **Contoh & latihan:** m=2,e v₂=2v1,fv0=2v1.
- **Batas & asumsi:** Formal derivative aljabar; tanpa integrasi ke Lie group atau classification semua irreps.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A; Pemakai: B30-17E; Orientasi: B30-17D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Relasi operator polynomial</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menutup Pm.

**Brief:**
- **Tujuan:** Pembaca mampu memasukkan tiga formulas pada vi.
- **Poin bahasan:** • memasukkan tiga formulas pada vi; • memperoleh[h,e]=2e,[h,f]=−2f,[e,f]=h; • menutup Pm
- **Definisi & notasi:** k=C,m≥0,Pm homogeneous degree m pada x,y;e=x∂y,f=y∂x,h=x∂x−y∂y.
- **Rumus & prosedur:** Rangka argumen: memasukkan tiga formulas pada vi. memperoleh[h,e]=2e,[h,f]=−2f,[e,f]=h. menutup Pm.
- **Contoh & latihan:** Pemeriksaan basis membuktikan relasi semua vector Pm.
- **Batas & asumsi:** Formal derivative aljabar; tanpa integrasi ke Lie group atau classification semua irreps.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A; Pemakai: tidak dicatat; Orientasi: B30-17E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Irreducibility Pm</strong></summary>

**Catatan:** Projection polynomial h mengambil weight vector sebelum e/f menjangkau semua weights; characteristic0 menjamin coefficient tidak lenyap.

**Brief:**
- **Tujuan:** Pembaca mampu memakai polynomial projection h untuk mengambil weight dari invariant subspace.
- **Poin bahasan:** • memakai polynomial projection h untuk mengambil weight dari invariant subspace; • iterasi e/f dengan coefficients nonzero; • mendapat seluruh basis
- **Definisi & notasi:** k=C,m≥0,Pm homogeneous degree m pada x,y;e=x∂y,f=y∂x,h=x∂x−y∂y.
- **Rumus & prosedur:** Rangka argumen: memakai polynomial projection h untuk mengambil weight dari invariant subspace. iterasi e/f dengan coefficients nonzero. mendapat seluruh basis.
- **Contoh & latihan:** Char0 dan distinct weights penting; m=0 trivial line tetap irreducible.
- **Batas & asumsi:** Formal derivative aljabar; tanpa integrasi ke Lie group atau classification semua irreps.
- **Keterkaitan:** Alat: B30-13A, B30-14A, B30-15A, B30-17B, B30-17C; Pemakai: B30-19A, B30-19B, B30-19C, B30-19D, B30-19E; Orientasi: B30-18A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 18: Ekstensi sentral elementer</strong></summary>

**Catatan:** Cocycle condition diturunkan dari Jacobi,bukan diasumsikan teori kohomologi umum.

<details>
<summary><strong>A. Condition Jacobi central</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memeriksa other component.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung central component cyclic sum.
- **Poin bahasan:** • menghitung central component cyclic sum; • memperolehψ([x,y],z)+ψ([y,z],x)+ψ([z,x],y)=0; • memeriksa other component
- **Definisi & notasi:** ψ:L×L→k alternating; Lψ=L⊕kz,[(x,a),(y,b)]=([x,y],ψ(x,y)).
- **Rumus & prosedur:** Rangka argumen: menghitung central component cyclic sum. memperolehψ([x,y],z)+ψ([y,z],x)+ψ([z,x],y)=0. memeriksa other component.
- **Contoh & latihan:** Pada L abelian setiap alternating ψ memenuhi condition.
- **Batas & asumsi:** Tidak membangun H² atau classification ekstensi Lie.
- **Keterkaitan:** Alat: B30-01C, B30-06A; Pemakai: tidak dicatat; Orientasi: B30-18B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Center extension</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: kernel central line.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan appended z commute dengan semua.
- **Poin bahasan:** • membuktikan appended z commute dengan semua; • projection ke L hom onto; • kernel central line
- **Definisi & notasi:** ψ:L×L→k alternating; Lψ=L⊕kz,[(x,a),(y,b)]=([x,y],ψ(x,y)).
- **Rumus & prosedur:** Rangka argumen: membuktikan appended z commute dengan semua. projection ke L hom onto. kernel central line.
- **Contoh & latihan:** Center total bisa lebih besar dari kernel.
- **Batas & asumsi:** Tidak membangun H² atau classification ekstensi Lie.
- **Keterkaitan:** Alat: B30-01C, B30-06A; Pemakai: tidak dicatat; Orientasi: B30-18C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Heisenberg dari extension</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mendapat[x,y]=z.

**Brief:**
- **Tujuan:** Pembaca mampu memakai L=k² abelian,ψ((a,b),(c,d))=ad−bc.
- **Poin bahasan:** • memakai L=k² abelian,ψ((a,b),(c,d))=ad−bc; • memilih lifted basis; • mendapat[x,y]=z
- **Definisi & notasi:** ψ:L×L→k alternating; Lψ=L⊕kz,[(x,a),(y,b)]=([x,y],ψ(x,y)).
- **Rumus & prosedur:** Rangka argumen: memakai L=k² abelian,ψ((a,b),(c,d))=ad−bc. memilih lifted basis. mendapat[x,y]=z.
- **Contoh & latihan:** Cocycle nonzero menghasilkan nonabelian H.
- **Batas & asumsi:** Tidak membangun H² atau classification ekstensi Lie.
- **Keterkaitan:** Alat: B30-01C, B30-06A; Pemakai: tidak dicatat; Orientasi: B30-18D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Ganti splitting</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperolehψ′−ψ=λ([x,y]) untuk T:Lψ→Lψ′.

**Brief:**
- **Tujuan:** Pembaca mampu memakai linear λ:L→k dan T(x,a)=(x,a+λx).
- **Poin bahasan:** • memakai linear λ:L→k dan T(x,a)=(x,a+λx); • membandingkan brackets; • memperolehψ′−ψ=λ([x,y]) untuk T:Lψ→Lψ′
- **Definisi & notasi:** ψ:L×L→k alternating; Lψ=L⊕kz,[(x,a),(y,b)]=([x,y],ψ(x,y)).
- **Rumus & prosedur:** Rangka argumen: memakai linear λ:L→k dan T(x,a)=(x,a+λx). membandingkan brackets. memperolehψ′−ψ=λ([x,y]) untuk T:Lψ→Lψ′.
- **Contoh & latihan:** Pada abelian base perubahan splitting tidak menghapus ψ nonzero.
- **Batas & asumsi:** Tidak membangun H² atau classification ekstensi Lie.
- **Keterkaitan:** Alat: B30-01C, B30-06A; Pemakai: tidak dicatat; Orientasi: B30-18E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Split extension trivial</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan existence linear section dan Lie section.

**Brief:**
- **Tujuan:** Pembaca mampu memilih ψ=0.
- **Poin bahasan:** • memilih ψ=0; • menunjukkan direct sum Lie; • membedakan existence linear section dan Lie section
- **Definisi & notasi:** ψ:L×L→k alternating; Lψ=L⊕kz,[(x,a),(y,b)]=([x,y],ψ(x,y)).
- **Rumus & prosedur:** Rangka argumen: memilih ψ=0. menunjukkan direct sum Lie. membedakan existence linear section dan Lie section.
- **Contoh & latihan:** Setiap vector-space sequence split,tetapi Heisenberg tidak split sebagai Lie extension abelian base.
- **Batas & asumsi:** Tidak membangun H² atau classification ekstensi Lie.
- **Keterkaitan:** Alat: B30-01C, B30-06A; Pemakai: tidak dicatat; Orientasi: B30-19A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 19: Dossier Lie dan pemilik hasil</strong></summary>

**Catatan:** Sertifikat harus mencakup bracket,Jacobi,map dan batas field.

<details>
<summary><strong>A. Dossier tiga dimensi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: hitung center dan quotient.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun sertifikat struktur dan quotient Heisenberg.
- **Poin bahasan:** • mulai tabel Heisenberg; • validasi axioms; • hitung center dan quotient
- **Definisi & notasi:** k=Q atau C untuk dossier; structure constants,ideals dan representations dinyatakan eksplisit.
- **Rumus & prosedur:** Rangka argumen: mulai tabel Heisenberg. validasi axioms. hitung center dan quotient.
- **Contoh & latihan:** Beri certificate class2 dan abelianization dimension2.
- **Batas & asumsi:** Tanpa Engel theorem,Lie theorem,PBW,Killing classification atau Lie manifold.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E; Pemakai: tidak dicatat; Orientasi: B30-19B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Dossier dua seri</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: jelaskan solvable versus nilpotent.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan solvability dan nilpotency dengan dua seri eksplisit.
- **Poin bahasan:** • bandingkan Borel2 dan H; • hitung derived dan lower central; • jelaskan solvable versus nilpotent
- **Definisi & notasi:** k=Q atau C untuk dossier; structure constants,ideals dan representations dinyatakan eksplisit.
- **Rumus & prosedur:** Rangka argumen: bandingkan Borel2 dan H. hitung derived dan lower central. jelaskan solvable versus nilpotent.
- **Contoh & latihan:** Borel2 solvable nonnilpotent,H nilpotent.
- **Batas & asumsi:** Tanpa Engel theorem,Lie theorem,PBW,Killing classification atau Lie manifold.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E; Pemakai: tidak dicatat; Orientasi: B30-19C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Dossier representasi polynomial</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tentukan dimensi.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi representasi polynomial sl2 pada degree2.
- **Poin bahasan:** • tulis matrices e,f,h untuk m=2; • cek relasi dan invariant weight argument; • tentukan dimensi
- **Definisi & notasi:** k=Q atau C untuk dossier; structure constants,ideals dan representations dinyatakan eksplisit.
- **Rumus & prosedur:** Rangka argumen: tulis matrices e,f,h untuk m=2. cek relasi dan invariant weight argument. tentukan dimensi.
- **Contoh & latihan:** Ini irreducible3 dimensi atas C,bukan claim semua field.
- **Batas & asumsi:** Tanpa Engel theorem,Lie theorem,PBW,Killing classification atau Lie manifold.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E; Pemakai: tidak dicatat; Orientasi: B30-19D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Dossier outer derivation</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: bandingkan image inner di center.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan derivasi diagonal Heisenberg tertentu bukan inner.
- **Poin bahasan:** • bangun D diag(1,1,2) pada H; • cek Leibniz; • bandingkan image inner di center
- **Definisi & notasi:** k=Q atau C untuk dossier; structure constants,ideals dan representations dinyatakan eksplisit.
- **Rumus & prosedur:** Rangka argumen: bangun D diag(1,1,2) pada H. cek Leibniz. bandingkan image inner di center.
- **Contoh & latihan:** D tidak inner karena Dx=x bukan central.
- **Batas & asumsi:** Tanpa Engel theorem,Lie theorem,PBW,Killing classification atau Lie manifold.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E; Pemakai: tidak dicatat; Orientasi: B30-19E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Peta pemilik Lie</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: batasi differential language.

**Brief:**
- **Tujuan:** Pembaca mampu menempatkan representasi Lie dan bekalnya tanpa mengambil teori manifold.
- **Poin bahasan:** • gunakan linear algebra Buku09 dan tensor29; • bedakan module23 dan group representation31; • batasi differential language
- **Definisi & notasi:** k=Q atau C untuk dossier; structure constants,ideals dan representations dinyatakan eksplisit.
- **Rumus & prosedur:** Rangka argumen: gunakan linear algebra Buku09 dan tensor29. bedakan module23 dan group representation31. batasi differential language.
- **Contoh & latihan:** Representasi Lie milik30,grup finite milik31,manifold milik Geometri.
- **Batas & asumsi:** Tanpa Engel theorem,Lie theorem,PBW,Killing classification atau Lie manifold.
- **Keterkaitan:** Alat: B30-06C, B30-11B, B30-17E; Pemakai: tidak dicatat; Orientasi: B31-01A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

# Teori Kisi: Kisi Terurut, Kisi Distributif, dan Kisi Boolean

## Daftar Bab Buku 33

<details>
<summary><strong>Bab 1: Poset dan order sebelum operasi</strong></summary>

**Catatan:** Batas: teori kisi dan kisi terurut — distributif, dengan kisi Boolean sebagai kasus khusus; kesetaraan kisi Boolean dengan aljabar Boolean menjadi milik Buku 32. Operasi logika sederhana di Buku 32; ordinal serta kardinal milik Logika Matematika; kisi untuk kripto di Buku 37. Hasse diagram hanya mewakili relation,tidak menggantikan definisinya.

<details>
<summary><strong>A. Uji tiga aksioma order</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menulis carrier.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan reflexivity,antisymmetry,transitivity.
- **Poin bahasan:** • membedakan reflexivity,antisymmetry,transitivity; • mencari pasangan/triple gagal; • menulis carrier
- **Definisi & notasi:** (P,≤) reflexive,antisymmetric,transitive; x&lt;y berarti≤ dan≠.
- **Rumus & prosedur:** Rangka argumen: membedakan reflexivity,antisymmetry,transitivity. mencari pasangan/triple gagal. menulis carrier.
- **Contoh & latihan:** Divisibility pada positive integers poset,tetapi pada semua integers hanya preorder sebelum quotient associates.
- **Batas & asumsi:** Tanpa ordinal/kardinal atau geometric lattices untuk kripto Buku37.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B33-01B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Comparable dan chain</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan partial dan total order.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa x≤y atau y≤x.
- **Poin bahasan:** • memeriksa x≤y atau y≤x; • mendefinisikan chain subset; • membedakan partial dan total order
- **Definisi & notasi:** (P,≤) reflexive,antisymmetric,transitive; x&lt;y berarti≤ dan≠.
- **Rumus & prosedur:** Rangka argumen: memeriksa x≤y atau y≤x. mendefinisikan chain subset. membedakan partial dan total order.
- **Contoh & latihan:** Divisors12 mempunyai2 dan3 incomparable.
- **Batas & asumsi:** Tanpa ordinal/kardinal atau geometric lattices untuk kripto Buku37.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B33-01C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Minimal bukan least</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: least bila ada unik.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan tiada element strictly below dan berada di bawah semua.
- **Poin bahasan:** • membedakan tiada element strictly below dan berada di bawah semua; • memberi dua minima; • least bila ada unik
- **Definisi & notasi:** (P,≤) reflexive,antisymmetric,transitive; x&lt;y berarti≤ dan≠.
- **Rumus & prosedur:** Rangka argumen: membedakan tiada element strictly below dan berada di bawah semua. memberi dua minima. least bila ada unik.
- **Contoh & latihan:** Poset dua incomparable elements punya dua minimal,tanpa least.
- **Batas & asumsi:** Tanpa ordinal/kardinal atau geometric lattices untuk kripto Buku37.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: B33-02A, B33-02B, B33-02C, B33-02D, B33-02E; Orientasi: B33-01D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Cover dan diagram</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: merekonstruksi relation melalui paths.

**Brief:**
- **Tujuan:** Pembaca mampu menghapus reflexive/transitive edges.
- **Poin bahasan:** • menghapus reflexive/transitive edges; • menggambar x≺y bila tiada intermediate; • merekonstruksi relation melalui paths
- **Definisi & notasi:** (P,≤) reflexive,antisymmetric,transitive; x&lt;y berarti≤ dan≠.
- **Rumus & prosedur:** Rangka argumen: menghapus reflexive/transitive edges. menggambar x≺y bila tiada intermediate. merekonstruksi relation melalui paths.
- **Contoh & latihan:** Pada divisors12,1≺2≺4≺12 dan1≺3≺6≺12.
- **Batas & asumsi:** Tanpa ordinal/kardinal atau geometric lattices untuk kripto Buku37.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B33-01E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Order isomorphism</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan bijective monotone umum.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa bijection menjaga dan merefleksi≤.
- **Poin bahasan:** • memeriksa bijection menjaga dan merefleksi≤; • inverse monotone; • membedakan bijective monotone umum
- **Definisi & notasi:** (P,≤) reflexive,antisymmetric,transitive; x&lt;y berarti≤ dan≠.
- **Rumus & prosedur:** Rangka argumen: memeriksa bijection menjaga dan merefleksi≤. inverse monotone. membedakan bijective monotone umum.
- **Contoh & latihan:** Identity antichain2→chain2 monotone bijective tetapi inverse tidak monotone.
- **Batas & asumsi:** Tanpa ordinal/kardinal atau geometric lattices untuk kripto Buku37.
- **Keterkaitan:** Alat: bekal metadata buku; Pemakai: tidak dicatat; Orientasi: B33-02A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 2: Upper bounds dan least bound</strong></summary>

**Catatan:** Least upper bound lebih kuat dari maximal upper bound.

<details>
<summary><strong>A. Menghitung upper bounds</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memisahkan membership S.

**Brief:**
- **Tujuan:** Pembaca mampu menelusuri semua candidates≥dua elements.
- **Poin bahasan:** • menelusuri semua candidates≥dua elements; • mencatat seluruh set; • memisahkan membership S
- **Definisi & notasi:** Ub(S)={u:s≤u untuk semua s∈S}; sup S least Ub; inf dual.
- **Rumus & prosedur:** Rangka argumen: menelusuri semua candidates≥dua elements. mencatat seluruh set. memisahkan membership S.
- **Contoh & latihan:** Upper bounds2,3 pada divisors12 ialah6,12.
- **Batas & asumsi:** Existence bounds diperiksa,bukan diasumsikan finite berarti lattice.
- **Keterkaitan:** Alat: B33-01C; Pemakai: tidak dicatat; Orientasi: B33-02B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Least upper bound unik</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyatakan existence terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan uniqueness least upper bound tanpa mengasumsikan existence.
- **Poin bahasan:** • bila u,v keduanya least,maka u≤v dan v≤u; • antisymmetry memberi equality; • menyatakan existence terpisah
- **Definisi & notasi:** Ub(S)={u:s≤u untuk semua s∈S}; sup S least Ub; inf dual.
- **Rumus & prosedur:** Rangka argumen: bila u,v keduanya least,maka u≤v dan v≤u. antisymmetry memberi equality. menyatakan existence terpisah.
- **Contoh & latihan:** Sup{2,3}=6,bukan12.
- **Batas & asumsi:** Existence bounds diperiksa,bukan diasumsikan finite berarti lattice.
- **Keterkaitan:** Alat: B33-01C; Pemakai: B33-03A, B33-03B, B33-03C, B33-03D, B33-03E; Orientasi: B33-02C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Greatest lower bound</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai uniqueness dual.

**Brief:**
- **Tujuan:** Pembaca mampu membalik inequalities lower bound.
- **Poin bahasan:** • membalik inequalities lower bound; • mencari greatest candidate; • memakai uniqueness dual
- **Definisi & notasi:** Ub(S)={u:s≤u untuk semua s∈S}; sup S least Ub; inf dual.
- **Rumus & prosedur:** Rangka argumen: membalik inequalities lower bound. mencari greatest candidate. memakai uniqueness dual.
- **Contoh & latihan:** Inf{4,6}=2 pada divisors12.
- **Batas & asumsi:** Existence bounds diperiksa,bukan diasumsikan finite berarti lattice.
- **Keterkaitan:** Alat: B33-01C; Pemakai: B33-03A, B33-03B, B33-03C, B33-03D, B33-03E; Orientasi: B33-02D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Bounds subset kosong</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: inf∅=top.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan bounds subset kosong dan kaitannya dengan endpoints.
- **Poin bahasan:** • kondisi universal kosong membuat semua elements upper/lower bounds; • sup∅=bottom jika ada; • inf∅=top
- **Definisi & notasi:** Ub(S)={u:s≤u untuk semua s∈S}; sup S least Ub; inf dual.
- **Rumus & prosedur:** Rangka argumen: kondisi universal kosong membuat semua elements upper/lower bounds. sup∅=bottom jika ada. inf∅=top.
- **Contoh & latihan:** Ini perlu untuk complete lattice,bukan convention angka0,1.
- **Batas & asumsi:** Existence bounds diperiksa,bukan diasumsikan finite berarti lattice.
- **Keterkaitan:** Alat: B33-01C; Pemakai: B33-18A, B33-18B, B33-18C, B33-18D, B33-18E; Orientasi: B33-02E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Poset tanpa join</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi certificate.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil a,b minimal dengan incomparable upper bounds c,d tanpa relation.
- **Poin bahasan:** • mengambil a,b minimal dengan incomparable upper bounds c,d tanpa relation; • tidak ada least upper bound; • memberi certificate
- **Definisi & notasi:** Ub(S)={u:s≤u untuk semua s∈S}; sup S least Ub; inf dual.
- **Rumus & prosedur:** Rangka argumen: mengambil a,b minimal dengan incomparable upper bounds c,d tanpa relation. tidak ada least upper bound. memberi certificate.
- **Contoh & latihan:** Empat elements a,b&lt;c,d adalah poset bukan lattice.
- **Batas & asumsi:** Existence bounds diperiksa,bukan diasumsikan finite berarti lattice.
- **Keterkaitan:** Alat: B33-01C; Pemakai: tidak dicatat; Orientasi: B33-03A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 3: Definisi lattice dan contoh</strong></summary>

**Catatan:** Setiap pasangan perlu meet dan join; operasi mengikuti order.

<details>
<summary><strong>A. Menguji lattice finite</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: gagal satu pair cukup.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung lower/upper bounds semua pairs.
- **Poin bahasan:** • menghitung lower/upper bounds semua pairs; • memeriksa unique greatest/least; • gagal satu pair cukup
- **Definisi & notasi:** L nonempty lattice,a∧b=inf{a,b},a∨b=sup{a,b}.
- **Rumus & prosedur:** Rangka argumen: menghitung lower/upper bounds semua pairs. memeriksa unique greatest/least. gagal satu pair cukup.
- **Contoh & latihan:** Poset diamond4 adalah powerset dua points,lattice.
- **Batas & asumsi:** Join bukan otomatis penjumlahan,meet bukan perkalian.
- **Keterkaitan:** Alat: B33-02B, B33-02C; Pemakai: B33-04A, B33-04B, B33-04C, B33-04D, B33-04E, B33-11A, B33-11B, B33-11C, B33-11D, B33-11E; Orientasi: B33-03B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Chain lattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh lattice.

**Brief:**
- **Tujuan:** Pembaca mampu memakai min/max untuk tiap pair.
- **Poin bahasan:** • memakai min/max untuk tiap pair; • membuktikan bound properties; • memperoleh lattice
- **Definisi & notasi:** L nonempty lattice,a∧b=inf{a,b},a∨b=sup{a,b}.
- **Rumus & prosedur:** Rangka argumen: memakai min/max untuk tiap pair. membuktikan bound properties. memperoleh lattice.
- **Contoh & latihan:** Z dengan usual order lattice,tanpa top/bottom.
- **Batas & asumsi:** Join bukan otomatis penjumlahan,meet bukan perkalian.
- **Keterkaitan:** Alat: B33-02B, B33-02C; Pemakai: tidak dicatat; Orientasi: B33-03C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Divisor lattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memastikan closure.

**Brief:**
- **Tujuan:** Pembaca mampu memakai gcd sebagai greatest divisor,lcm sebagai least multiple.
- **Poin bahasan:** • memakai gcd sebagai greatest divisor,lcm sebagai least multiple; • membatasi divisors N; • memastikan closure
- **Definisi & notasi:** L nonempty lattice,a∧b=inf{a,b},a∨b=sup{a,b}.
- **Rumus & prosedur:** Rangka argumen: memakai gcd sebagai greatest divisor,lcm sebagai least multiple. membatasi divisors N. memastikan closure.
- **Contoh & latihan:** Pada divisors12,4∨6=12,4∧6=2.
- **Batas & asumsi:** Join bukan otomatis penjumlahan,meet bukan perkalian.
- **Keterkaitan:** Alat: B33-02B, B33-02C; Pemakai: tidak dicatat; Orientasi: B33-03D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Subspace lattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyebut ambient vector space.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan sum dan intersection adalah bounds universal subspaces.
- **Poin bahasan:** • intersection greatest lower; • sum least upper; • span union bukan union; • menyebut ambient vector space
- **Definisi & notasi:** L nonempty lattice,a∧b=inf{a,b},a∨b=sup{a,b}.
- **Rumus & prosedur:** Rangka argumen: intersection greatest lower. sum least upper. span union bukan union. menyebut ambient vector space.
- **Contoh & latihan:** Dua distinct lines di k² join seluruh plane.
- **Batas & asumsi:** Join bukan otomatis penjumlahan,meet bukan perkalian.
- **Keterkaitan:** Alat: B33-02B, B33-02C; Pemakai: tidak dicatat; Orientasi: B33-03E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Powerset sebagai contoh order</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: merujuk Boolean structure32 tanpa reproof complement.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil inclusion.
- **Poin bahasan:** • mengambil inclusion; • meet intersection dan join union; • merujuk Boolean structure32 tanpa reproof complement
- **Definisi & notasi:** L nonempty lattice,a∧b=inf{a,b},a∨b=sup{a,b}.
- **Rumus & prosedur:** Rangka argumen: mengambil inclusion. meet intersection dan join union. merujuk Boolean structure32 tanpa reproof complement.
- **Contoh & latihan:** Fokus bound semantics,bukan operasi proposisi.
- **Batas & asumsi:** Join bukan otomatis penjumlahan,meet bukan perkalian.
- **Keterkaitan:** Alat: B32-02C, B33-02B, B33-02C; Pemakai: tidak dicatat; Orientasi: B33-04A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 4: Laws lattice dan reconstruction</strong></summary>

**Catatan:** Operasi algebraic dan order menentukan satu sama lain.

<details>
<summary><strong>A. Commutative dan idempotent</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak memakai arithmetic analogy.

**Brief:**
- **Tujuan:** Pembaca mampu memakai uniqueness bounds pada unordered pair dan singleton.
- **Poin bahasan:** • memakai uniqueness bounds pada unordered pair dan singleton; • mendapat dua laws; • tidak memakai arithmetic analogy
- **Definisi & notasi:** ∧,∨ commutative,associative,idempotent dan absorption; a≤b iff a∧b=a.
- **Rumus & prosedur:** Rangka argumen: memakai uniqueness bounds pada unordered pair dan singleton. mendapat dua laws. tidak memakai arithmetic analogy.
- **Contoh & latihan:** a∨a=a selalu.
- **Batas & asumsi:** Tidak mensyaratkan distributivity untuk seluruh lattice.
- **Keterkaitan:** Alat: B33-03A; Pemakai: tidak dicatat; Orientasi: B33-04B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Associative bounds</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: dual meet.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan associativity lattice dari bound property triple.
- **Poin bahasan:** • kedua grouping join mempunyai upper bounds sama triple; • uniqueness memberi equality; • dual meet
- **Definisi & notasi:** ∧,∨ commutative,associative,idempotent dan absorption; a≤b iff a∧b=a.
- **Rumus & prosedur:** Rangka argumen: kedua grouping join mempunyai upper bounds sama triple. uniqueness memberi equality. dual meet.
- **Contoh & latihan:** (a∨b)∨c=a∨(b∨c).
- **Batas & asumsi:** Tidak mensyaratkan distributivity untuk seluruh lattice.
- **Keterkaitan:** Alat: B33-03A; Pemakai: tidak dicatat; Orientasi: B33-04C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Absorption dari inequality</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: dual untuk meet.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan absorption dari inequality meet dan join.
- **Poin bahasan:** • a∧b≤a; • join dengan a menghasilkan a; • dual untuk meet
- **Definisi & notasi:** ∧,∨ commutative,associative,idempotent dan absorption; a≤b iff a∧b=a.
- **Rumus & prosedur:** Rangka argumen: a∧b≤a. join dengan a menghasilkan a. dual untuk meet.
- **Contoh & latihan:** a∨(a∧b)=a.
- **Batas & asumsi:** Tidak mensyaratkan distributivity untuk seluruh lattice.
- **Keterkaitan:** Alat: B33-03A; Pemakai: B33-06A, B33-06B, B33-06C, B33-06D, B33-06E; Orientasi: B33-04D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Order dari algebra laws</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memulihkan bounds.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan reflexive,antisymmetric,transitive relation a∧b=a.
- **Poin bahasan:** • membuktikan reflexive,antisymmetric,transitive relation a∧b=a; • memakai absorption untuk join criterion; • memulihkan bounds
- **Definisi & notasi:** ∧,∨ commutative,associative,idempotent dan absorption; a≤b iff a∧b=a.
- **Rumus & prosedur:** Rangka argumen: membuktikan reflexive,antisymmetric,transitive relation a∧b=a. memakai absorption untuk join criterion. memulihkan bounds.
- **Contoh & latihan:** Lengkapi greatest-lower proof yang source jadikan exercise.
- **Batas & asumsi:** Tidak mensyaratkan distributivity untuk seluruh lattice.
- **Keterkaitan:** Alat: B33-03A; Pemakai: B33-05A, B33-05B, B33-05C, B33-05D, B33-05E, B33-07A, B33-07B, B33-07C, B33-07D, B33-07E, B33-10A, B33-10B, B33-10C, B33-10D, B33-10E; Orientasi: B33-04E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Monotonicity lattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan equality.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan monotonicity kedua operasi lattice.
- **Poin bahasan:** • a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; • memakai bounds; • membedakan equality
- **Definisi & notasi:** ∧,∨ commutative,associative,idempotent dan absorption; a≤b iff a∧b=a.
- **Rumus & prosedur:** Rangka argumen: a≤b memberi a∧c≤b∧c dan a∨c≤b∨c. memakai bounds. membedakan equality.
- **Contoh & latihan:** Monotone map tidak otomatis lattice hom.
- **Batas & asumsi:** Tidak mensyaratkan distributivity untuk seluruh lattice.
- **Keterkaitan:** Alat: B33-03A; Pemakai: B33-12A, B33-12B, B33-12C, B33-12D, B33-12E, B33-15A, B33-15B, B33-15C, B33-15D, B33-15E, B33-20A, B33-20B, B33-20C, B33-20D, B33-20E, B33-21A, B33-21B, B33-21C, B33-21D, B33-21E; Orientasi: B33-05A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 5: Duality dan order reversal</strong></summary>

**Catatan:** Dual theorem menukar greatest dan least secara sistematis.

<details>
<summary><strong>A. Poset dual</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: maximal menjadi minimal.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa axioms reversed order.
- **Poin bahasan:** • memeriksa axioms reversed order; • membalik diagram; • maximal menjadi minimal
- **Definisi & notasi:** Lop memakai≥; meet_Lop=join_L dan sebaliknya.
- **Rumus & prosedur:** Rangka argumen: memeriksa axioms reversed order. membalik diagram. maximal menjadi minimal.
- **Contoh & latihan:** Least L menjadi greatest Lop.
- **Batas & asumsi:** Anti-isomorphism tidak sama monotone isomorphism.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-05B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Lattice dual</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mempertahankan carrier.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan bounds dual memberi operasi tertukar.
- **Poin bahasan:** • menunjukkan bounds dual memberi operasi tertukar; • menurunkan dual laws; • mempertahankan carrier
- **Definisi & notasi:** Lop memakai≥; meet_Lop=join_L dan sebaliknya.
- **Rumus & prosedur:** Rangka argumen: menunjukkan bounds dual memberi operasi tertukar. menurunkan dual laws. mempertahankan carrier.
- **Contoh & latihan:** Divisors12 dual via d↦12/d sebagai anti-isomorphism.
- **Batas & asumsi:** Anti-isomorphism tidak sama monotone isomorphism.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-05C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Proof dual yang sah</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menghasilkan theorem dual.

**Brief:**
- **Tujuan:** Pembaca mampu menukar inequalities,meet/join,upper/lower.
- **Poin bahasan:** • menukar inequalities,meet/join,upper/lower; • menjaga quantifiers; • menghasilkan theorem dual
- **Definisi & notasi:** Lop memakai≥; meet_Lop=join_L dan sebaliknya.
- **Rumus & prosedur:** Rangka argumen: menukar inequalities,meet/join,upper/lower. menjaga quantifiers. menghasilkan theorem dual.
- **Contoh & latihan:** Dual arbitrary meet closure menjadi arbitrary join closure pada interior operators.
- **Batas & asumsi:** Anti-isomorphism tidak sama monotone isomorphism.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-05D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Self-dual contoh</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak mengulang equivalence Boolean32.

**Brief:**
- **Tujuan:** Pembaca mampu memberi explicit anti-isomorphism pada powerset via complement.
- **Poin bahasan:** • memberi explicit anti-isomorphism pada powerset via complement; • menyatakan map di antara orders; • tidak mengulang equivalence Boolean32
- **Definisi & notasi:** Lop memakai≥; meet_Lop=join_L dan sebaliknya.
- **Rumus & prosedur:** Rangka argumen: memberi explicit anti-isomorphism pada powerset via complement. menyatakan map di antara orders. tidak mengulang equivalence Boolean32.
- **Contoh & latihan:** Bukan semua lattice self-dual.
- **Batas & asumsi:** Anti-isomorphism tidak sama monotone isomorphism.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-05E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Counterexample transfer dual</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memisahkan dua failures.

**Brief:**
- **Tujuan:** Pembaca mampu membalik poset tanpa join menjadi tanpa meet.
- **Poin bahasan:** • membalik poset tanpa join menjadi tanpa meet; • witness tetap dilabeli; • memisahkan dua failures
- **Definisi & notasi:** Lop memakai≥; meet_Lop=join_L dan sebaliknya.
- **Rumus & prosedur:** Rangka argumen: membalik poset tanpa join menjadi tanpa meet. witness tetap dilabeli. memisahkan dua failures.
- **Contoh & latihan:** Poset a,b&lt;c,d tidak punya join(a,b) dan meet(c,d).
- **Batas & asumsi:** Anti-isomorphism tidak sama monotone isomorphism.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-06A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 6: Sublattice dan interval</strong></summary>

**Catatan:** Subposet yang lattice secara internal belum tentu sublattice.

<details>
<summary><strong>A. Closure sublattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan order-only condition.

**Brief:**
- **Tujuan:** Pembaca mampu menguji inherited operasi semua pairs.
- **Poin bahasan:** • menguji inherited operasi semua pairs; • restriction memenuhi laws; • membedakan order-only condition
- **Definisi & notasi:** S sublattice bila tertutup inherited∧,∨; interval[a,b]={x:a≤x≤b}.
- **Rumus & prosedur:** Rangka argumen: menguji inherited operasi semua pairs. restriction memenuhi laws. membedakan order-only condition.
- **Contoh & latihan:** {1,2,6,12} tertutup gcd/lcm di divisors12.
- **Batas & asumsi:** BoundS bisa berbeda dari boundL; empty subset tidak dianggap lattice.
- **Keterkaitan:** Alat: B33-04C; Pemakai: tidak dicatat; Orientasi: B33-06B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Internal lattice bukan sublattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menolak sublattice.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil subset{0,a,b,1} dalam P({1,2,3}),a={1},b={2}.
- **Poin bahasan:** • mengambil subset{0,a,b,1} dalam P({1,2,3}),a={1},b={2}; • internal join1 berbeda inherited{1,2}; • menolak sublattice
- **Definisi & notasi:** S sublattice bila tertutup inherited∧,∨; interval[a,b]={x:a≤x≤b}.
- **Rumus & prosedur:** Rangka argumen: mengambil subset{0,a,b,1} dalam P({1,2,3}),a={1},b={2}. internal join1 berbeda inherited{1,2}. menolak sublattice.
- **Contoh & latihan:** Internal diamond4 masih lattice dengan induced order.
- **Batas & asumsi:** BoundS bisa berbeda dari boundL; empty subset tidak dianggap lattice.
- **Keterkaitan:** Alat: B33-04C; Pemakai: tidak dicatat; Orientasi: B33-06C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Interval tertutup</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: bottom a,top b.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan interval poset lattice tertutup inherited meet dan join.
- **Poin bahasan:** • untuk x,y∈[a,b],bounds a≤x∧y dan x∨y≤b; • memperoleh interval sublattice; • bottom a,top b
- **Definisi & notasi:** S sublattice bila tertutup inherited∧,∨; interval[a,b]={x:a≤x≤b}.
- **Rumus & prosedur:** Rangka argumen: untuk x,y∈[a,b],bounds a≤x∧y dan x∨y≤b. memperoleh interval sublattice. bottom a,top b.
- **Contoh & latihan:** [2,12] pada divisors12 berisi2,4,6,12.
- **Batas & asumsi:** BoundS bisa berbeda dari boundL; empty subset tidak dianggap lattice.
- **Keterkaitan:** Alat: B33-04C; Pemakai: tidak dicatat; Orientasi: B33-06D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Intersection sublattices</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: L kandidat.

**Brief:**
- **Tujuan:** Pembaca mampu membangun generated sublattice dari intersection keluarga containing sublattices.
- **Poin bahasan:** • closure terjaga intersection nonempty; • memakai generated sublattice intersection semua containing A; • L kandidat
- **Definisi & notasi:** S sublattice bila tertutup inherited∧,∨; interval[a,b]={x:a≤x≤b}.
- **Rumus & prosedur:** Rangka argumen: closure terjaga intersection nonempty. memakai generated sublattice intersection semua containing A. L kandidat.
- **Contoh & latihan:** Empty intersection of containing family ditafsir L.
- **Batas & asumsi:** BoundS bisa berbeda dari boundL; empty subset tidak dianggap lattice.
- **Keterkaitan:** Alat: B33-04C; Pemakai: tidak dicatat; Orientasi: B33-06E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Union sublattice dapat gagal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan chain union.

**Brief:**
- **Tujuan:** Pembaca mampu memilih dua sublattices dengan cross join di luar union.
- **Poin bahasan:** • memilih dua sublattices dengan cross join di luar union; • menulis pair witness; • membedakan chain union
- **Definisi & notasi:** S sublattice bila tertutup inherited∧,∨; interval[a,b]={x:a≤x≤b}.
- **Rumus & prosedur:** Rangka argumen: memilih dua sublattices dengan cross join di luar union. menulis pair witness. membedakan chain union.
- **Contoh & latihan:** Di P({1,2}),{∅,{1}} dan{∅,{2}} union tidak closed join.
- **Batas & asumsi:** BoundS bisa berbeda dari boundL; empty subset tidak dianggap lattice.
- **Keterkaitan:** Alat: B33-04C; Pemakai: tidak dicatat; Orientasi: B33-07A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 7: Product dan lattice maps</strong></summary>

**Catatan:** Product order menghasilkan operasi coordinatewise.

<details>
<summary><strong>A. Product bounds</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menghitung ukuran finite.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa componentwise meet/join memenuhi universal bounds.
- **Poin bahasan:** • memeriksa componentwise meet/join memenuhi universal bounds; • memperoleh lattice; • menghitung ukuran finite
- **Definisi & notasi:** L×M order per coordinate; f lattice hom bila menjaga binary∧,∨.
- **Rumus & prosedur:** Rangka argumen: memeriksa componentwise meet/join memenuhi universal bounds. memperoleh lattice. menghitung ukuran finite.
- **Contoh & latihan:** Chain2×chain3 punya6 elements.
- **Batas & asumsi:** Preserving0,1 tambahan untuk bounded hom,bukan otomatis.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-07B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Projection hom</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menentukan fibers.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan πL,πM menjaga operasi.
- **Poin bahasan:** • menunjukkan πL,πM menjaga operasi; • projection onto; • menentukan fibers
- **Definisi & notasi:** L×M order per coordinate; f lattice hom bila menjaga binary∧,∨.
- **Rumus & prosedur:** Rangka argumen: menunjukkan πL,πM menjaga operasi. projection onto. menentukan fibers.
- **Contoh & latihan:** Projection product berbeda dari order embedding.
- **Batas & asumsi:** Preserving0,1 tambahan untuk bounded hom,bukan otomatis.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-07C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Diagonal embedding</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mengidentifikasi diagonal sublattice.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim x↦(x,x).
- **Poin bahasan:** • mengirim x↦(x,x); • menjaga meet/join dan merefleksi order; • mengidentifikasi diagonal sublattice
- **Definisi & notasi:** L×M order per coordinate; f lattice hom bila menjaga binary∧,∨.
- **Rumus & prosedur:** Rangka argumen: mengirim x↦(x,x). menjaga meet/join dan merefleksi order. mengidentifikasi diagonal sublattice.
- **Contoh & latihan:** Pada L×L,bukan semua pair di diagonal.
- **Batas & asumsi:** Preserving0,1 tambahan untuk bounded hom,bukan otomatis.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-07D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Map monotone belum hom</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan preservation.

**Brief:**
- **Tujuan:** Pembaca mampu memakai bounds hanya memberi f(a∧b)≤fa∧fb.
- **Poin bahasan:** • memakai bounds hanya memberi f(a∧b)≤fa∧fb; • mencari strict case; • membedakan preservation
- **Definisi & notasi:** L×M order per coordinate; f lattice hom bila menjaga binary∧,∨.
- **Rumus & prosedur:** Rangka argumen: memakai bounds hanya memberi f(a∧b)≤fa∧fb. mencari strict case. membedakan preservation.
- **Contoh & latihan:** Dari diamond4 ke chain2,kirim0,a,b ke0 dan1 ke1; join(a,b) tidak preserved.
- **Batas & asumsi:** Preserving0,1 tambahan untuk bounded hom,bukan otomatis.
- **Keterkaitan:** Alat: B33-04D; Pemakai: tidak dicatat; Orientasi: B33-07E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Lattice embedding</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi criterion.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan injective lattice hom merefleksi order.
- **Poin bahasan:** • hom injective merefleksi order dari meet equality; • image sublattice; • memberi criterion
- **Definisi & notasi:** L×M order per coordinate; f lattice hom bila menjaga binary∧,∨.
- **Rumus & prosedur:** Rangka argumen: hom injective merefleksi order dari meet equality. image sublattice. memberi criterion.
- **Contoh & latihan:** Subspace inclusion ambient diperiksa apakah sum/intersection preserved.
- **Batas & asumsi:** Preserving0,1 tambahan untuk bounded hom,bukan otomatis.
- **Keterkaitan:** Alat: B33-04D; Pemakai: B33-08A, B33-08B, B33-08C, B33-08D, B33-08E; Orientasi: B33-08A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 8: Homomorphism,quotient target dan kernels</strong></summary>

**Catatan:** Kernel pair adalah congruence,berbeda dari kernel0 Boolean.

<details>
<summary><strong>A. Kernel pair equivalence</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyebut congruence.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kernel pair hom lattice equivalence compatible.
- **Poin bahasan:** • equality image reflexive,symmetric,transitive; • compatibility karena f menjaga operations; • menyebut congruence
- **Definisi & notasi:** f:L→M lattice hom; kerpair={(a,b):fa=fb}; image sublattice.
- **Rumus & prosedur:** Rangka argumen: equality image reflexive,symmetric,transitive. compatibility karena f menjaga operations. menyebut congruence.
- **Contoh & latihan:** Projection chain2×chain2→chain2 identifies horizontal fibers.
- **Batas & asumsi:** Lattice umum tidak punya scalar subtraction atau zero kernel criterion.
- **Keterkaitan:** Alat: B33-07E; Pemakai: B33-09A, B33-09B, B33-09C, B33-09D, B33-09E; Orientasi: B33-08B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Image hom sublattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menutup image.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil fa,fb.
- **Poin bahasan:** • mengambil fa,fb; • join image f(a∨b),meet image f(a∧b); • menutup image
- **Definisi & notasi:** f:L→M lattice hom; kerpair={(a,b):fa=fb}; image sublattice.
- **Rumus & prosedur:** Rangka argumen: mengambil fa,fb. join image f(a∨b),meet image f(a∧b). menutup image.
- **Contoh & latihan:** Image mungkin tidak memuat bottom ambient bila hom bukan bounded.
- **Batas & asumsi:** Lattice umum tidak punya scalar subtraction atau zero kernel criterion.
- **Keterkaitan:** Alat: B33-07E; Pemakai: tidak dicatat; Orientasi: B33-08C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Bijective hom inverse</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh lattice iso.

**Brief:**
- **Tujuan:** Pembaca mampu memakai unique preimages.
- **Poin bahasan:** • memakai unique preimages; • preservation dibalik; • memperoleh lattice iso
- **Definisi & notasi:** f:L→M lattice hom; kerpair={(a,b):fa=fb}; image sublattice.
- **Rumus & prosedur:** Rangka argumen: memakai unique preimages. preservation dibalik. memperoleh lattice iso.
- **Contoh & latihan:** Bijective monotone saja belum cukup.
- **Batas & asumsi:** Lattice umum tidak punya scalar subtraction atau zero kernel criterion.
- **Keterkaitan:** Alat: B33-07E; Pemakai: tidak dicatat; Orientasi: B33-08D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Constant map hom</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak bounded pada nontrivial target.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan binary lattice hom constant dari bounded hom.
- **Poin bahasan:** • constant c menjaga binary meet/join karena idempotence; • map monotone; • tidak bounded pada nontrivial target
- **Definisi & notasi:** f:L→M lattice hom; kerpair={(a,b):fa=fb}; image sublattice.
- **Rumus & prosedur:** Rangka argumen: constant c menjaga binary meet/join karena idempotence. map monotone. tidak bounded pada nontrivial target.
- **Contoh & latihan:** Ini membedakan lattice hom dan Boolean unital hom.
- **Batas & asumsi:** Lattice umum tidak punya scalar subtraction atau zero kernel criterion.
- **Keterkaitan:** Alat: B33-07E; Pemakai: tidak dicatat; Orientasi: B33-08E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Zero kernel tidak cukup</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: map tetap tidak injective.

**Brief:**
- **Tujuan:** Pembaca mampu memberi hom lattice noninjective dengan zero kernel trivial.
- **Poin bahasan:** • dari chain3{0&lt;a&lt;1} ke chain2,tetapkan f0=0,fa=f1=1; • min/max terjaga dan kernel0={0}; • map tetap tidak injective
- **Definisi & notasi:** f:L→M lattice hom; kerpair={(a,b):fa=fb}; image sublattice.
- **Rumus & prosedur:** Rangka argumen: dari chain3{0&lt;a&lt;1} ke chain2,tetapkan f0=0,fa=f1=1. min/max terjaga dan kernel0={0}. map tetap tidak injective.
- **Contoh & latihan:** Criterion zero-kernel Boolean tidak berlaku untuk lattice hom umum.
- **Batas & asumsi:** Lattice umum tidak punya scalar subtraction atau zero kernel criterion.
- **Keterkaitan:** Alat: B33-07E; Pemakai: tidak dicatat; Orientasi: B33-09A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 9: Congruence sebagai relation compatible</strong></summary>

**Catatan:** Equivalence relation harus compatible dengan kedua operasi.

<details>
<summary><strong>A. Identity dan universal congruence</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak menganggap singleton dilarang untuk lattice.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa dua extreme relations.
- **Poin bahasan:** • memeriksa dua extreme relations; • mencatat quotient L dan singleton; • tidak menganggap singleton dilarang untuk lattice
- **Definisi & notasi:** θ equivalence,aθa′ dan bθb′⇒(a∧b)θ(a′∧b′),(a∨b)θ(a′∨b′).
- **Rumus & prosedur:** Rangka argumen: memeriksa dua extreme relations. mencatat quotient L dan singleton. tidak menganggap singleton dilarang untuk lattice.
- **Contoh & latihan:** Ini bukan truncated label Extreme.
- **Batas & asumsi:** Convex classes perlu,tetapi tidak cukup sendiri untuk arbitrary lattice congruence.
- **Keterkaitan:** Alat: B33-08A; Pemakai: B33-10A, B33-10B, B33-10C, B33-10D, B33-10E; Orientasi: B33-09B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Convexity classes</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh interval closure.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan setiap congruence class convex dalam order lattice.
- **Poin bahasan:** • jika a≤b≤c dan aθc,maka b=a∨b θc∨b=c; • memakai transitivity; • memperoleh interval closure
- **Definisi & notasi:** θ equivalence,aθa′ dan bθb′⇒(a∧b)θ(a′∧b′),(a∨b)θ(a′∨b′).
- **Rumus & prosedur:** Rangka argumen: jika a≤b≤c dan aθc,maka b=a∨b θc∨b=c. memakai transitivity. memperoleh interval closure.
- **Contoh & latihan:** Pada chain3 kelas{0,1} dengan middle terpisah tidak congruence.
- **Batas & asumsi:** Convex classes perlu,tetapi tidak cukup sendiri untuk arbitrary lattice congruence.
- **Keterkaitan:** Alat: B33-08A; Pemakai: tidak dicatat; Orientasi: B33-09C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Intersection congruences</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: candidate universal.

**Brief:**
- **Tujuan:** Pembaca mampu membangun generated congruence melalui intersection.
- **Poin bahasan:** • equivalence dan compatibility terjaga intersection; • generated congruence intersection containing pairs; • candidate universal
- **Definisi & notasi:** θ equivalence,aθa′ dan bθb′⇒(a∧b)θ(a′∧b′),(a∨b)θ(a′∨b′).
- **Rumus & prosedur:** Rangka argumen: equivalence dan compatibility terjaga intersection. generated congruence intersection containing pairs. candidate universal.
- **Contoh & latihan:** Tidak memakai union relations sebagai join langsung.
- **Batas & asumsi:** Convex classes perlu,tetapi tidak cukup sendiri untuk arbitrary lattice congruence.
- **Keterkaitan:** Alat: B33-08A; Pemakai: tidak dicatat; Orientasi: B33-09D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Chain interval partition</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi nonconvex failure.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan partition chain finite ke convex blocks compatible min/max.
- **Poin bahasan:** • membuktikan partition chain finite ke convex blocks compatible min/max; • menghasilkan quotient chain; • memberi nonconvex failure
- **Definisi & notasi:** θ equivalence,aθa′ dan bθb′⇒(a∧b)θ(a′∧b′),(a∨b)θ(a′∨b′).
- **Rumus & prosedur:** Rangka argumen: membuktikan partition chain finite ke convex blocks compatible min/max. menghasilkan quotient chain. memberi nonconvex failure.
- **Contoh & latihan:** Chain3 punya empat congruences.
- **Batas & asumsi:** Convex classes perlu,tetapi tidak cukup sendiri untuk arbitrary lattice congruence.
- **Keterkaitan:** Alat: B33-08A; Pemakai: tidak dicatat; Orientasi: B33-09E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Congruence product example</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menghubungkan projection kernel.

**Brief:**
- **Tujuan:** Pembaca mampu memakai same first coordinate pada L×M.
- **Poin bahasan:** • memakai same first coordinate pada L×M; • compatibility coordinatewise; • menghubungkan projection kernel
- **Definisi & notasi:** θ equivalence,aθa′ dan bθb′⇒(a∧b)θ(a′∧b′),(a∨b)θ(a′∨b′).
- **Rumus & prosedur:** Rangka argumen: memakai same first coordinate pada L×M. compatibility coordinatewise. menghubungkan projection kernel.
- **Contoh & latihan:** Classes semua{a}×M.
- **Batas & asumsi:** Convex classes perlu,tetapi tidak cukup sendiri untuk arbitrary lattice congruence.
- **Keterkaitan:** Alat: B33-08A; Pemakai: tidak dicatat; Orientasi: B33-10A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 10: Quotient lattice dan first iso</strong></summary>

**Catatan:** Order quotient didefinisikan operasi,bukan membandingkan sembarang wakil.

<details>
<summary><strong>A. Well-defined operations classes</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menurunkan laws lattice.

**Brief:**
- **Tujuan:** Pembaca mampu memakai congruence compatibility.
- **Poin bahasan:** • memakai congruence compatibility; • menunjukkan hasil independent dua wakil; • menurunkan laws lattice
- **Definisi & notasi:** L/θ classes,[a]∧[b]=[a∧b],[a]∨[b]=[a∨b]; order[A]≤[B] iff[A]∧[B]=[A].
- **Rumus & prosedur:** Rangka argumen: memakai congruence compatibility. menunjukkan hasil independent dua wakil. menurunkan laws lattice.
- **Contoh & latihan:** Equality class membutuhkan θ,bukan equality representative.
- **Batas & asumsi:** Representativewise order sembarang tidak well-defined.
- **Keterkaitan:** Alat: B33-04D, B33-09A; Pemakai: tidak dicatat; Orientasi: B33-10B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Order quotient</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak mensyaratkan semua wakil comparable.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan algebra-to-order theorem.
- **Poin bahasan:** • menggunakan algebra-to-order theorem; • membuktikan projection monotone; • tidak mensyaratkan semua wakil comparable
- **Definisi & notasi:** L/θ classes,[a]∧[b]=[a∧b],[a]∨[b]=[a∨b]; order[A]≤[B] iff[A]∧[B]=[A].
- **Rumus & prosedur:** Rangka argumen: menggunakan algebra-to-order theorem. membuktikan projection monotone. tidak mensyaratkan semua wakil comparable.
- **Contoh & latihan:** Chain3 collapses bottom interval memberi chain2.
- **Batas & asumsi:** Representativewise order sembarang tidak well-defined.
- **Keterkaitan:** Alat: B33-04D, B33-09A; Pemakai: tidak dicatat; Orientasi: B33-10C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. First isomorphism lattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjaga dua operations.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan[a]↦fa.
- **Poin bahasan:** • mendefinisikan[a]↦fa; • kernelpair membuat injective; • onto image; • menjaga dua operations
- **Definisi & notasi:** L/θ classes,[a]∧[b]=[a∧b],[a]∨[b]=[a∨b]; order[A]≤[B] iff[A]∧[B]=[A].
- **Rumus & prosedur:** Rangka argumen: mendefinisikan[a]↦fa. kernelpair membuat injective. onto image. menjaga dua operations.
- **Contoh & latihan:** Product projection quotient isomorphic first factor.
- **Batas & asumsi:** Representativewise order sembarang tidak well-defined.
- **Keterkaitan:** Alat: B33-04D, B33-09A; Pemakai: tidak dicatat; Orientasi: B33-10D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Bounded quotient</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menetapkan singleton case.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan endpoints lattice pada quotient termasuk kasus singleton.
- **Poin bahasan:** • bila L bounded,projection0 dan1 jadi bounds; • constants boleh collapse hanya universal congruence; • menetapkan singleton case
- **Definisi & notasi:** L/θ classes,[a]∧[b]=[a∧b],[a]∨[b]=[a∨b]; order[A]≤[B] iff[A]∧[B]=[A].
- **Rumus & prosedur:** Rangka argumen: bila L bounded,projection0 dan1 jadi bounds. constants boleh collapse hanya universal congruence. menetapkan singleton case.
- **Contoh & latihan:** Tidak mengimpor ideal-difference relation Boolean tanpa hypotheses.
- **Batas & asumsi:** Representativewise order sembarang tidak well-defined.
- **Keterkaitan:** Alat: B33-04D, B33-09A; Pemakai: tidak dicatat; Orientasi: B33-10E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Congruence lifting</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: inverse via classes.

**Brief:**
- **Tujuan:** Pembaca mampu menarik congruence quotient ke L melalui projection.
- **Poin bahasan:** • menarik congruence quotient ke L melalui projection; • memperoleh congruences containing θ; • inverse via classes
- **Definisi & notasi:** L/θ classes,[a]∧[b]=[a∧b],[a]∨[b]=[a∨b]; order[A]≤[B] iff[A]∧[B]=[A].
- **Rumus & prosedur:** Rangka argumen: menarik congruence quotient ke L melalui projection. memperoleh congruences containing θ. inverse via classes.
- **Contoh & latihan:** Ini interval correspondence,bukan subgroup theorem.
- **Batas & asumsi:** Representativewise order sembarang tidak well-defined.
- **Keterkaitan:** Alat: B33-04D, B33-09A; Pemakai: tidak dicatat; Orientasi: B33-11A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 11: Bounded,atoms dan complements</strong></summary>

**Catatan:** Complement tidak tunggal tanpa distributivity.

<details>
<summary><strong>A. Finite lattice bounded</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjelaskan empty join convention.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan finite nonempty lattice mempunyai top dan bottom.
- **Poin bahasan:** • join seluruh elements menjadi1,meet menjadi0; • memakai finite nonempty L; • menjelaskan empty join convention
- **Definisi & notasi:** Bounded L memiliki0,1; b complement a bila a∧b=0 dan a∨b=1; atom minimal nonzero.
- **Rumus & prosedur:** Rangka argumen: join seluruh elements menjadi1,meet menjadi0. memakai finite nonempty L. menjelaskan empty join convention.
- **Contoh & latihan:** Infinite Z lattice tidak bounded.
- **Batas & asumsi:** Kisi Boolean equivalence dan ring structure tetap Buku32.
- **Keterkaitan:** Alat: B33-03A; Pemakai: B33-18A, B33-18B, B33-18C, B33-18D, B33-18E; Orientasi: B33-11B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Atom dan coatom</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membaca diagram.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan minimal di atas0 dan maximal di bawah1.
- **Poin bahasan:** • mendefinisikan minimal di atas0 dan maximal di bawah1; • membedakan dengan arbitrary join-irreducible; • membaca diagram
- **Definisi & notasi:** Bounded L memiliki0,1; b complement a bila a∧b=0 dan a∨b=1; atom minimal nonzero.
- **Rumus & prosedur:** Rangka argumen: mendefinisikan minimal di atas0 dan maximal di bawah1. membedakan dengan arbitrary join-irreducible. membaca diagram.
- **Contoh & latihan:** Chain3 middle sekaligus atom dan coatom.
- **Batas & asumsi:** Kisi Boolean equivalence dan ring structure tetap Buku32.
- **Keterkaitan:** Alat: B33-03A; Pemakai: tidak dicatat; Orientasi: B33-11C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Complement endpoints</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak mengekstrapolasi uniqueness umum.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan complement0 hanya1 dan complement1 hanya0.
- **Poin bahasan:** • menunjukkan complement0 hanya1 dan complement1 hanya0; • memakai equations; • tidak mengekstrapolasi uniqueness umum
- **Definisi & notasi:** Bounded L memiliki0,1; b complement a bila a∧b=0 dan a∨b=1; atom minimal nonzero.
- **Rumus & prosedur:** Rangka argumen: menunjukkan complement0 hanya1 dan complement1 hanya0. memakai equations. tidak mengekstrapolasi uniqueness umum.
- **Contoh & latihan:** Atom M3 punya dua complements.
- **Batas & asumsi:** Kisi Boolean equivalence dan ring structure tetap Buku32.
- **Keterkaitan:** Alat: B33-03A; Pemakai: B33-14A, B33-14B, B33-14C, B33-14D, B33-14E, B33-14F; Orientasi: B33-11D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Chain3 tidak complemented</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: join tetap a.

**Brief:**
- **Tujuan:** Pembaca mampu menguji candidates0,a,1 untuk complement a.
- **Poin bahasan:** • menguji candidates0,a,1 untuk complement a; • meet0 memaksa candidate0; • join tetap a
- **Definisi & notasi:** Bounded L memiliki0,1; b complement a bila a∧b=0 dan a∨b=1; atom minimal nonzero.
- **Rumus & prosedur:** Rangka argumen: menguji candidates0,a,1 untuk complement a. meet0 memaksa candidate0. join tetap a.
- **Contoh & latihan:** Distributive bounded tidak cukup menjadi Boolean.
- **Batas & asumsi:** Kisi Boolean equivalence dan ring structure tetap Buku32.
- **Keterkaitan:** Alat: B33-03A; Pemakai: tidak dicatat; Orientasi: B33-11E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Relative complements</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi contoh interval chain.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan relative complement interval dari global complement.
- **Poin bahasan:** • pada interval[a,b],memerlukan meet=a dan join=b; • membedakan global complement; • memberi contoh interval chain
- **Definisi & notasi:** Bounded L memiliki0,1; b complement a bila a∧b=0 dan a∨b=1; atom minimal nonzero.
- **Rumus & prosedur:** Rangka argumen: pada interval[a,b],memerlukan meet=a dan join=b. membedakan global complement. memberi contoh interval chain.
- **Contoh & latihan:** Pada Boolean lattice interval complemented melalui Buku32,tanpa bukti ulang equivalence.
- **Batas & asumsi:** Kisi Boolean equivalence dan ring structure tetap Buku32.
- **Keterkaitan:** Alat: B33-03A; Pemakai: tidak dicatat; Orientasi: B33-12A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 12: Distributivity dan pemisahan sifat</strong></summary>

**Catatan:** Satu identity distributive mengimplikasikan dualnya melalui lattice laws.

<details>
<summary><strong>A. Inequality universal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: witness strict mematahkan D.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan(a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity.
- **Poin bahasan:** • menunjukkan(a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity; • equality tambahan distributivity; • witness strict mematahkan D
- **Definisi & notasi:** D:a∧(b∨c)=(a∧b)∨(a∧c); dual join over meet.
- **Rumus & prosedur:** Rangka argumen: menunjukkan(a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity. equality tambahan distributivity. witness strict mematahkan D.
- **Contoh & latihan:** M3 dengan distinct atoms memberi0&lt;a.
- **Batas & asumsi:** Tidak mengasumsikan semua modular lattices distributive.
- **Keterkaitan:** Alat: B33-04E; Pemakai: B33-16A, B33-16B, B33-16C, B33-16D, B33-16E; Orientasi: B33-12B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Dual distributivity proof</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan converse via duality.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali.
- **Poin bahasan:** • mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; • absorption mereduksi ke a∨(b∧c); • membuktikan converse via duality
- **Definisi & notasi:** D:a∧(b∨c)=(a∧b)∨(a∧c); dual join over meet.
- **Rumus & prosedur:** Rangka argumen: mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali. absorption mereduksi ke a∨(b∧c). membuktikan converse via duality.
- **Contoh & latihan:** Tidak mengutip duality saja tanpa proof satu implication.
- **Batas & asumsi:** Tidak mengasumsikan semua modular lattices distributive.
- **Keterkaitan:** Alat: B33-04E; Pemakai: B33-13A, B33-13B, B33-13C, B33-13D, B33-13E; Orientasi: B33-12C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Chains distributive</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh D.

**Brief:**
- **Tujuan:** Pembaca mampu mengurutkan b≤c atau c≤b.
- **Poin bahasan:** • mengurutkan b≤c atau c≤b; • mengevaluasi min/max; • memperoleh D
- **Definisi & notasi:** D:a∧(b∨c)=(a∧b)∨(a∧c); dual join over meet.
- **Rumus & prosedur:** Rangka argumen: mengurutkan b≤c atau c≤b. mengevaluasi min/max. memperoleh D.
- **Contoh & latihan:** Chain3 distributive tetapi bukan complemented.
- **Batas & asumsi:** Tidak mengasumsikan semua modular lattices distributive.
- **Keterkaitan:** Alat: B33-04E; Pemakai: tidak dicatat; Orientasi: B33-12D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Products dan sublattices distributive</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyebut surjectivity image.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan distributivity pada products,sublattices dan homomorphic images.
- **Poin bahasan:** • identity turun restriction dan berlaku per coordinate; • homomorphic images juga; • menyebut surjectivity image
- **Definisi & notasi:** D:a∧(b∨c)=(a∧b)∨(a∧c); dual join over meet.
- **Rumus & prosedur:** Rangka argumen: identity turun restriction dan berlaku per coordinate. homomorphic images juga. menyebut surjectivity image.
- **Contoh & latihan:** Distributors lattice N via prime exponents product chains.
- **Batas & asumsi:** Tidak mengasumsikan semua modular lattices distributive.
- **Keterkaitan:** Alat: B33-04E; Pemakai: tidak dicatat; Orientasi: B33-12E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Unique complement dalam distributive</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menolak converse unique existence sebagai automatic.

**Brief:**
- **Tujuan:** Pembaca mampu merujuk proof Buku32,b=b∧c=c.
- **Poin bahasan:** • merujuk proof Buku32,b=b∧c=c; • memakai hanya bounded distributive hypotheses; • menolak converse unique existence sebagai automatic
- **Definisi & notasi:** D:a∧(b∨c)=(a∧b)∨(a∧c); dual join over meet.
- **Rumus & prosedur:** Rangka argumen: merujuk proof Buku32,b=b∧c=c. memakai hanya bounded distributive hypotheses. menolak converse unique existence sebagai automatic.
- **Contoh & latihan:** Tidak membuka Boolean algebra↔lattice proof kedua.
- **Batas & asumsi:** Tidak mengasumsikan semua modular lattices distributive.
- **Keterkaitan:** Alat: B32-03A, B33-04E; Pemakai: tidak dicatat; Orientasi: B33-13A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 13: Modular law dan subspace lattice</strong></summary>

**Catatan:** Modular law hanya untuk a≤c,lebih lemah daripada distributivity.

<details>
<summary><strong>A. Distributive implies modular</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh modular law.

**Brief:**
- **Tujuan:** Pembaca mampu memakai dual D dan a≤c.
- **Poin bahasan:** • memakai dual D dan a≤c; • mengganti a∧c=a; • memperoleh modular law
- **Definisi & notasi:** a≤c⇒a∨(b∧c)=(a∨b)∧c; subspaces meet intersection,join sum.
- **Rumus & prosedur:** Rangka argumen: memakai dual D dan a≤c. mengganti a∧c=a. memperoleh modular law.
- **Contoh & latihan:** Semua chains modular.
- **Batas & asumsi:** Tidak membangun projective geometry atau dimension theory umum.
- **Keterkaitan:** Alat: B33-12B; Pemakai: B33-14A, B33-14B, B33-14C, B33-14D, B33-14E, B33-14F; Orientasi: B33-13B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Satu inequality modular umum</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: missing inequality adalah isi modularity.

**Brief:**
- **Tujuan:** Pembaca mampu memakai a≤c.
- **Poin bahasan:** • memakai a≤c; • lhs≤c dan lhs≤a∨b; • memperoleh lhs≤rhs; • missing inequality adalah isi modularity
- **Definisi & notasi:** a≤c⇒a∨(b∧c)=(a∨b)∧c; subspaces meet intersection,join sum.
- **Rumus & prosedur:** Rangka argumen: memakai a≤c. lhs≤c dan lhs≤a∨b. memperoleh lhs≤rhs. missing inequality adalah isi modularity.
- **Contoh & latihan:** Witness strict N5 akan diuji.
- **Batas & asumsi:** Tidak membangun projective geometry atau dimension theory umum.
- **Keterkaitan:** Alat: B33-12B; Pemakai: tidak dicatat; Orientasi: B33-13C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Modularity subspaces</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh equality.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan modular identity untuk lattice subspaces.
- **Poin bahasan:** • ambil u∈(A+B)∩C,u=a+b,A⊆C; • maka b=u−a∈B∩C; • memperoleh equality
- **Definisi & notasi:** a≤c⇒a∨(b∧c)=(a∨b)∧c; subspaces meet intersection,join sum.
- **Rumus & prosedur:** Rangka argumen: ambil u∈(A+B)∩C,u=a+b,A⊆C. maka b=u−a∈B∩C. memperoleh equality.
- **Contoh & latihan:** Dua inclusions memberi proof,bukan dimension check saja.
- **Batas & asumsi:** Tidak membangun projective geometry atau dimension theory umum.
- **Keterkaitan:** Alat: B33-12B; Pemakai: tidak dicatat; Orientasi: B33-13D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Non-distributive subspaces</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: sum intersections=0.

**Brief:**
- **Tujuan:** Pembaca mampu memberi certificate nondistributivity tiga lines pada plane.
- **Poin bahasan:** • ambil tiga distinct lines di Q²; • satu line∩sum dua lainnya=line; • sum intersections=0
- **Definisi & notasi:** a≤c⇒a∨(b∧c)=(a∨b)∧c; subspaces meet intersection,join sum.
- **Rumus & prosedur:** Rangka argumen: ambil tiga distinct lines di Q². satu line∩sum dua lainnya=line. sum intersections=0.
- **Contoh & latihan:** Lattice subspaces modular tetapi bukan distributive.
- **Batas & asumsi:** Tidak membangun projective geometry atau dimension theory umum.
- **Keterkaitan:** Alat: B33-12B; Pemakai: tidak dicatat; Orientasi: B33-13E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Modular law dual</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menjelaskan modularity self-dual.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun equivalent b≤c version dari reverse order.
- **Poin bahasan:** • menyusun equivalent b≤c version dari reverse order; • memeriksa substitution variables; • menjelaskan modularity self-dual
- **Definisi & notasi:** a≤c⇒a∨(b∧c)=(a∨b)∧c; subspaces meet intersection,join sum.
- **Rumus & prosedur:** Rangka argumen: menyusun equivalent b≤c version dari reverse order. memeriksa substitution variables. menjelaskan modularity self-dual.
- **Contoh & latihan:** Tidak memberi structural theorem semua modular lattices.
- **Batas & asumsi:** Tidak membangun projective geometry atau dimension theory umum.
- **Keterkaitan:** Alat: B33-12B; Pemakai: tidak dicatat; Orientasi: B33-14A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 14: M3 dan N5 sebagai sertifikat</strong></summary>

**Catatan:** Tabel order eksplisit mencegah diagram salah label.

<details>
<summary><strong>A. Meet join M3</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membangun semua pairs.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun seluruh operations M3 dari tiga atoms incomparable.
- **Poin bahasan:** • atoms berbeda meet0 join1; • endpoints bekerja seperti bounds; • membangun semua pairs
- **Definisi & notasi:** M3={0,a,b,c,1} tiga incomparable atoms; N5 chain0&lt;a&lt;b&lt;1 dan0&lt;c&lt;1.
- **Rumus & prosedur:** Rangka argumen: atoms berbeda meet0 join1. endpoints bekerja seperti bounds. membangun semua pairs.
- **Contoh & latihan:** M3 lima elements,bukan chain3.
- **Batas & asumsi:** Tidak mengklaim membuktikan forbidden-sublattice characterization umum.
- **Keterkaitan:** Alat: B33-11C, B33-13A; Pemakai: tidak dicatat; Orientasi: B33-14B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. M3 complemented non-distributive</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi witness.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan complement existence dari distributivity memakai M3.
- **Poin bahasan:** • a punya complements b,c; • menghitung a∧(b∨c)=a sedangkan rhs0; • memberi witness
- **Definisi & notasi:** M3={0,a,b,c,1} tiga incomparable atoms; N5 chain0&lt;a&lt;b&lt;1 dan0&lt;c&lt;1.
- **Rumus & prosedur:** Rangka argumen: a punya complements b,c. menghitung a∧(b∨c)=a sedangkan rhs0. memberi witness.
- **Contoh & latihan:** Semua elements M3 complemented.
- **Batas & asumsi:** Tidak mengklaim membuktikan forbidden-sublattice characterization umum.
- **Keterkaitan:** Alat: B33-11C, B33-13A; Pemakai: tidak dicatat; Orientasi: B33-14C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. M3 modular</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh modular.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan M3 modular dengan exhaustive comparable-pair cases.
- **Poin bahasan:** • untuk x≤z,kasus x=0,z=1 atau x=z mencakup semua comparable pairs; • masing-masing identity langsung; • memperoleh modular
- **Definisi & notasi:** M3={0,a,b,c,1} tiga incomparable atoms; N5 chain0&lt;a&lt;b&lt;1 dan0&lt;c&lt;1.
- **Rumus & prosedur:** Rangka argumen: untuk x≤z,kasus x=0,z=1 atau x=z mencakup semua comparable pairs. masing-masing identity langsung. memperoleh modular.
- **Contoh & latihan:** Positive check semua pairs/triples tidak diganti satu witness.
- **Batas & asumsi:** Tidak mengklaim membuktikan forbidden-sublattice characterization umum.
- **Keterkaitan:** Alat: B33-11C, B33-13A; Pemakai: B33-22A, B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: B33-14D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Tabel N5</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memastikan lattice.

**Brief:**
- **Tujuan:** Pembaca mampu menulis c∧a=c∧b=0,c∨a=c∨b=1.
- **Poin bahasan:** • menulis c∧a=c∧b=0,c∨a=c∨b=1; • operations chain biasa; • memastikan lattice
- **Definisi & notasi:** M3={0,a,b,c,1} tiga incomparable atoms; N5 chain0&lt;a&lt;b&lt;1 dan0&lt;c&lt;1.
- **Rumus & prosedur:** Rangka argumen: menulis c∧a=c∧b=0,c∨a=c∨b=1. operations chain biasa. memastikan lattice.
- **Contoh & latihan:** a&lt;b strict diperlukan untuk pentagon.
- **Batas & asumsi:** Tidak mengklaim membuktikan forbidden-sublattice characterization umum.
- **Keterkaitan:** Alat: B33-11C, B33-13A; Pemakai: B33-22A, B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: B33-14E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. N5 nonmodular</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: rhs(a∨c)∧b=b≠a.

**Brief:**
- **Tujuan:** Pembaca mampu memakai a≤b.
- **Poin bahasan:** • memakai a≤b; • lhs a∨(c∧b)=a; • rhs(a∨c)∧b=b≠a
- **Definisi & notasi:** M3={0,a,b,c,1} tiga incomparable atoms; N5 chain0&lt;a&lt;b&lt;1 dan0&lt;c&lt;1.
- **Rumus & prosedur:** Rangka argumen: memakai a≤b. lhs a∨(c∧b)=a. rhs(a∨c)∧b=b≠a.
- **Contoh & latihan:** Ini juga certificate nondistributive.
- **Batas & asumsi:** Tidak mengklaim membuktikan forbidden-sublattice characterization umum.
- **Keterkaitan:** Alat: B33-11C, B33-13A; Pemakai: tidak dicatat; Orientasi: B33-14F; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>F. Dua counterexamples berbeda</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memisahkan implication yang gagal.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan M3 modular dan N5 nonmodular.
- **Poin bahasan:** • membandingkan M3 modular dan N5 nonmodular; • mencatat keduanya nondistributive; • memisahkan implication yang gagal
- **Definisi & notasi:** M3={0,a,b,c,1} tiga incomparable atoms; N5 chain0&lt;a&lt;b&lt;1 dan0&lt;c&lt;1.
- **Rumus & prosedur:** Rangka argumen: membandingkan M3 modular dan N5 nonmodular. mencatat keduanya nondistributive. memisahkan implication yang gagal.
- **Contoh & latihan:** Tidak menyebut semua nondistributive lattices sama M3 atau N5.
- **Batas & asumsi:** Tidak mengklaim membuktikan forbidden-sublattice characterization umum.
- **Keterkaitan:** Alat: B33-11C, B33-13A; Pemakai: tidak dicatat; Orientasi: B33-15A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 15: Ideal lattice dan downsets</strong></summary>

**Catatan:** Lattice ideal membutuhkan finite joins,downset umum belum cukup.

<details>
<summary><strong>A. Ideal principal lattice</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan↓a ideal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan principal downset tertutup finite joins.
- **Poin bahasan:** • x,y≤a⇒x∨y≤a; • downset closure; • membuktikan↓a ideal
- **Definisi & notasi:** I nonempty downward closed,closed binary joins;↓a principal; finite lattice bottom0.
- **Rumus & prosedur:** Rangka argumen: x,y≤a⇒x∨y≤a. downset closure. membuktikan↓a ideal.
- **Contoh & latihan:** Pada divisors12,↓6={1,2,3,6}.
- **Batas & asumsi:** Boolean ideals32 kasus khusus,bukan diulang sebagai Boolean quotient.
- **Keterkaitan:** Alat: B33-04E; Pemakai: B33-16A, B33-16B, B33-16C, B33-16D, B33-16E; Orientasi: B33-15B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Downset bukan ideal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memberi counterexample.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil downset{0,a,b} di M3.
- **Poin bahasan:** • mengambil downset{0,a,b} di M3; • join(a,b)=1 di luar; • memberi counterexample
- **Definisi & notasi:** I nonempty downward closed,closed binary joins;↓a principal; finite lattice bottom0.
- **Rumus & prosedur:** Rangka argumen: mengambil downset{0,a,b} di M3. join(a,b)=1 di luar. memberi counterexample.
- **Contoh & latihan:** Jangan menyebut semua downsets sebagai ideals lattice asal.
- **Batas & asumsi:** Boolean ideals32 kasus khusus,bukan diulang sebagai Boolean quotient.
- **Keterkaitan:** Alat: B33-04E; Pemakai: tidak dicatat; Orientasi: B33-15C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Generated ideal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membuktikan least ideal.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil elements≤finite joins generators.
- **Poin bahasan:** • mengambil elements≤finite joins generators; • menutup downward dan joins; • membuktikan least ideal
- **Definisi & notasi:** I nonempty downward closed,closed binary joins;↓a principal; finite lattice bottom0.
- **Rumus & prosedur:** Rangka argumen: mengambil elements≤finite joins generators. menutup downward dan joins. membuktikan least ideal.
- **Contoh & latihan:** Empty generating set di bounded lattice memberi{0}.
- **Batas & asumsi:** Boolean ideals32 kasus khusus,bukan diulang sebagai Boolean quotient.
- **Keterkaitan:** Alat: B33-04E; Pemakai: tidak dicatat; Orientasi: B33-15D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Finite ideals principal</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh I=↓s.

**Brief:**
- **Tujuan:** Pembaca mampu menggabungkan seluruh elements I melalui finite join.
- **Poin bahasan:** • menggabungkan seluruh elements I melalui finite join; • hasil s∈I; • memperoleh I=↓s
- **Definisi & notasi:** I nonempty downward closed,closed binary joins;↓a principal; finite lattice bottom0.
- **Rumus & prosedur:** Rangka argumen: menggabungkan seluruh elements I melalui finite join. hasil s∈I. memperoleh I=↓s.
- **Contoh & latihan:** Tidak menggeneralisasi ke infinite lattice.
- **Batas & asumsi:** Boolean ideals32 kasus khusus,bukan diulang sebagai Boolean quotient.
- **Keterkaitan:** Alat: B33-04E; Pemakai: tidak dicatat; Orientasi: B33-15E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Ideal lattice operations</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan union dan join.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan meet dan join di lattice ideals tanpa menyamakan join dengan union.
- **Poin bahasan:** • arbitrary intersections ideals memuat0 pada bounded L; • join generated union; • membedakan union dan join
- **Definisi & notasi:** I nonempty downward closed,closed binary joins;↓a principal; finite lattice bottom0.
- **Rumus & prosedur:** Rangka argumen: arbitrary intersections ideals memuat0 pada bounded L. join generated union. membedakan union dan join.
- **Contoh & latihan:** Untuk infinite chain N0,ideal N0 sendiri bukan principal.
- **Batas & asumsi:** Boolean ideals32 kasus khusus,bukan diulang sebagai Boolean quotient.
- **Keterkaitan:** Alat: B33-04E; Pemakai: tidak dicatat; Orientasi: B33-16A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 16: Join-irreducible dan join-prime</strong></summary>

**Catatan:** Finite distributive case menghubungkan dua notions yang berbeda umum.

<details>
<summary><strong>A. Join-prime implies irreducible</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: mendapat equality.

**Brief:**
- **Tujuan:** Pembaca mampu memakai j=a∨b.
- **Poin bahasan:** • memakai j=a∨b; • primeness memberi j≤a atau b; • kedua candidates≤j; • mendapat equality
- **Definisi & notasi:** j≠0 join-irreducible bila j=a∨b⇒j=a atau j=b; join-prime bila j≤a∨b⇒j≤a atau j≤b.
- **Rumus & prosedur:** Rangka argumen: memakai j=a∨b. primeness memberi j≤a atau b. kedua candidates≤j. mendapat equality.
- **Contoh & latihan:** Converse butuh hypotheses tambahan.
- **Batas & asumsi:** Finite L bounded; Boolean atom proof tetap32.
- **Keterkaitan:** Alat: B33-12A, B33-15A; Pemakai: tidak dicatat; Orientasi: B33-16B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Cover criterion finite</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: converse via join seluruh proper elements.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan cover criterion finite join-irreducible.
- **Poin bahasan:** • jika j punya unique lower cover c maka proper x&lt;j berada≤c; • j tidak join proper elements; • converse via join seluruh proper elements
- **Definisi & notasi:** j≠0 join-irreducible bila j=a∨b⇒j=a atau j=b; join-prime bila j≤a∨b⇒j≤a atau j≤b.
- **Rumus & prosedur:** Rangka argumen: jika j punya unique lower cover c maka proper x&lt;j berada≤c. j tidak join proper elements. converse via join seluruh proper elements.
- **Contoh & latihan:** Join-irreducible bukan hanya atom.
- **Batas & asumsi:** Finite L bounded; Boolean atom proof tetap32.
- **Keterkaitan:** Alat: B33-12A, B33-15A; Pemakai: tidak dicatat; Orientasi: B33-16C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Decompose elements finite</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: induction terminate.

**Brief:**
- **Tujuan:** Pembaca mampu memakai induction finite lower interval.
- **Poin bahasan:** • memakai induction finite lower interval; • bila x bukan irreducible atau0,pecah x=a∨b dengan a,b&lt;x; • induction terminate
- **Definisi & notasi:** j≠0 join-irreducible bila j=a∨b⇒j=a atau j=b; join-prime bila j≤a∨b⇒j≤a atau j≤b.
- **Rumus & prosedur:** Rangka argumen: memakai induction finite lower interval. bila x bukan irreducible atau0,pecah x=a∨b dengan a,b&lt;x. induction terminate.
- **Contoh & latihan:** x=0 empty join; tidak perlu distributivity.
- **Batas & asumsi:** Finite L bounded; Boolean atom proof tetap32.
- **Keterkaitan:** Alat: B33-12A, B33-15A; Pemakai: B33-17A, B33-17B, B33-17C, B33-17D, B33-17E; Orientasi: B33-16D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Distributive memberi join-prime</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh prime.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan join-irreducible menjadi join-prime pada distributive lattice.
- **Poin bahasan:** • j≤a∨b⇒j=(j∧a)∨(j∧b); • irreducible memaksa salah satu term j; • memperoleh prime
- **Definisi & notasi:** j≠0 join-irreducible bila j=a∨b⇒j=a atau j=b; join-prime bila j≤a∨b⇒j≤a atau j≤b.
- **Rumus & prosedur:** Rangka argumen: j≤a∨b⇒j=(j∧a)∨(j∧b). irreducible memaksa salah satu term j. memperoleh prime.
- **Contoh & latihan:** Inilah input representasi finite distributive.
- **Batas & asumsi:** Finite L bounded; Boolean atom proof tetap32.
- **Keterkaitan:** Alat: B33-12A, B33-15A; Pemakai: B33-17A, B33-17B, B33-17C, B33-17D, B33-17E; Orientasi: B33-16E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Tandingan di M3</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyimpulkan irreducible tidak selalu join-prime.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan atom a irreducible di M3.
- **Poin bahasan:** • membuktikan atom a irreducible di M3; • menulis a≤b∨c=1 tanpa a≤b atau a≤c; • menyimpulkan irreducible tidak selalu join-prime
- **Definisi & notasi:** j≠0 join-irreducible bila j=a∨b⇒j=a atau j=b; join-prime bila j≤a∨b⇒j≤a atau j≤b.
- **Rumus & prosedur:** Rangka argumen: membuktikan atom a irreducible di M3. menulis a≤b∨c=1 tanpa a≤b atau a≤c. menyimpulkan irreducible tidak selalu join-prime.
- **Contoh & latihan:** Struktur atom dan prime jangan disamakan umum.
- **Batas & asumsi:** Finite L bounded; Boolean atom proof tetap32.
- **Keterkaitan:** Alat: B33-12A, B33-15A; Pemakai: tidak dicatat; Orientasi: B33-17A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 17: Representasi finite distributive oleh downsets</strong></summary>

**Catatan:** Downsets di poset irreducibles berbeda dari ideals lattice asal.

<details>
<summary><strong>A. Map ke downsets</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai decomposition x untuk injectivity.

**Brief:**
- **Tujuan:** Pembaca mampu membangun embedding finite distributive lattice ke downsets irreducibles.
- **Poin bahasan:** • tetapkan Φ(x)={j∈J:j≤x}; • downward dalam J; • memakai decomposition x untuk injectivity
- **Definisi & notasi:** J=J(L) poset join-irreducibles; O(J) semua downsets,meet∩,join∪; L finite distributive.
- **Rumus & prosedur:** Rangka argumen: tetapkan Φ(x)={j∈J:j≤x}. downward dalam J. memakai decomposition x untuk injectivity.
- **Contoh & latihan:** Chain3 mempunyai J={a,1} berurutan.
- **Batas & asumsi:** Ini Birkhoff finite proof lokal,bukan Boolean classification32 atau representation infinite.
- **Keterkaitan:** Alat: B33-16C, B33-16D; Pemakai: B33-17C; Orientasi: B33-17B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Preserve meet dan join</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh lattice hom.

**Brief:**
- **Tujuan:** Pembaca mampu meet criterion langsung.
- **Poin bahasan:** • meet criterion langsung; • join-prime memberi join union; • memperoleh lattice hom
- **Definisi & notasi:** J=J(L) poset join-irreducibles; O(J) semua downsets,meet∩,join∪; L finite distributive.
- **Rumus & prosedur:** Rangka argumen: meet criterion langsung. join-prime memberi join union. memperoleh lattice hom.
- **Contoh & latihan:** Di M3 join-prime gagal sehingga map tidak menjaga join.
- **Batas & asumsi:** Ini Birkhoff finite proof lokal,bukan Boolean classification32 atau representation infinite.
- **Keterkaitan:** Alat: B33-16C, B33-16D; Pemakai: B33-17C; Orientasi: B33-17C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Surjectivity downsets</strong></summary>

**Catatan:** Join-prime finite mengubah join D menjadi downset D secara tepat; pada lattice nondistributive langkah ini gagal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan setiap downset irreducibles adalah image suatu elemen lattice.
- **Poin bahasan:** • untuk D downset ambil x=∨D; • setiap j≤x berada≤salah satu d∈D oleh finite join-prime; • downward memberi j∈D
- **Definisi & notasi:** J=J(L) poset join-irreducibles; O(J) semua downsets,meet∩,join∪; L finite distributive.
- **Rumus & prosedur:** Rangka argumen: untuk D downset ambil x=∨D. setiap j≤x berada≤salah satu d∈D oleh finite join-prime. downward memberi j∈D.
- **Contoh & latihan:** D empty menghasilkan x=0.
- **Batas & asumsi:** Ini Birkhoff finite proof lokal,bukan Boolean classification32 atau representation infinite.
- **Keterkaitan:** Alat: B33-16C, B33-16D, B33-17A, B33-17B; Pemakai: tidak dicatat; Orientasi: B33-17D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Isomorphism dan ukuran contoh</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: merekonstruksi chain3.

**Brief:**
- **Tujuan:** Pembaca mampu menggabungkan inverse maps.
- **Poin bahasan:** • menggabungkan inverse maps; • menghitung downsets chain2 sebanyak3; • merekonstruksi chain3
- **Definisi & notasi:** J=J(L) poset join-irreducibles; O(J) semua downsets,meet∩,join∪; L finite distributive.
- **Rumus & prosedur:** Rangka argumen: menggabungkan inverse maps. menghitung downsets chain2 sebanyak3. merekonstruksi chain3.
- **Contoh & latihan:** Distributive lattice finite tidak harus ukuran power2.
- **Batas & asumsi:** Ini Birkhoff finite proof lokal,bukan Boolean classification32 atau representation infinite.
- **Keterkaitan:** Alat: B33-16C, B33-16D; Pemakai: B33-22A, B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: B33-17E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Boolean sebagai kasus khusus</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: merujuk equivalence Boolean32 untuk kesimpulan complement.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi antichain irreducibles sebagai kasus powerset.
- **Poin bahasan:** • jika J antichain maka setiap subset downset; • O(J)=P(J); • merujuk equivalence Boolean32 untuk kesimpulan complement
- **Definisi & notasi:** J=J(L) poset join-irreducibles; O(J) semua downsets,meet∩,join∪; L finite distributive.
- **Rumus & prosedur:** Rangka argumen: jika J antichain maka setiap subset downset. O(J)=P(J). merujuk equivalence Boolean32 untuk kesimpulan complement.
- **Contoh & latihan:** Tidak membuktikan ulang classification Boolean finite.
- **Batas & asumsi:** Ini Birkhoff finite proof lokal,bukan Boolean classification32 atau representation infinite.
- **Keterkaitan:** Alat: B32-12E, B33-16C, B33-16D; Pemakai: tidak dicatat; Orientasi: B33-18A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 18: Complete lattice dan arbitrary bounds</strong></summary>

**Catatan:** Complete berarti semua subsets,bukan sekadar bounded.

<details>
<summary><strong>A. Finite lattice complete</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: dual gives all infima.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan finite nonempty lattice complete termasuk empty bounds.
- **Poin bahasan:** • finite subset join ditentukan associativity; • empty join bottom finite L; • dual gives all infima
- **Definisi & notasi:** L complete bila sup S dan inf S ada untuk setiap S⊆L,termasuk kosong.
- **Rumus & prosedur:** Rangka argumen: finite subset join ditentukan associativity. empty join bottom finite L. dual gives all infima.
- **Contoh & latihan:** Finite nonempty lattice selalu bounded complete.
- **Batas & asumsi:** Set-sized orders saja; tanpa ordinal/kardinal course.
- **Keterkaitan:** Alat: B33-02D, B33-11A; Pemakai: tidak dicatat; Orientasi: B33-18B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Powerset complete</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: empty intersection universe.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan powerset memiliki arbitrary meets dan joins.
- **Poin bahasan:** • union arbitrary family least upper; • intersection arbitrary family greatest lower; • empty intersection universe
- **Definisi & notasi:** L complete bila sup S dan inf S ada untuk setiap S⊆L,termasuk kosong.
- **Rumus & prosedur:** Rangka argumen: union arbitrary family least upper. intersection arbitrary family greatest lower. empty intersection universe.
- **Contoh & latihan:** Ini struktur order,bukan logical normal forms.
- **Batas & asumsi:** Set-sized orders saja; tanpa ordinal/kardinal course.
- **Keterkaitan:** Alat: B33-02D, B33-11A; Pemakai: tidak dicatat; Orientasi: B33-18C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Bounded tetapi tidak complete</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tidak ada least rational upper.

**Brief:**
- **Tujuan:** Pembaca mampu mengambil Q∩[0,1],S={q:q²&lt;1/2}.
- **Poin bahasan:** • mengambil Q∩[0,1],S={q:q²&lt;1/2}; • supremum real irrational; • tidak ada least rational upper
- **Definisi & notasi:** L complete bila sup S dan inf S ada untuk setiap S⊆L,termasuk kosong.
- **Rumus & prosedur:** Rangka argumen: mengambil Q∩[0,1],S={q:q²&lt;1/2}. supremum real irrational. tidak ada least rational upper.
- **Contoh & latihan:** Memakai density Q dan irrationality√2 sebagai bekal,bukan analisis baru.
- **Batas & asumsi:** Set-sized orders saja; tanpa ordinal/kardinal course.
- **Keterkaitan:** Alat: B33-02D, B33-11A; Pemakai: tidak dicatat; Orientasi: B33-18D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Sup semua memberi inf</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: kosong menangani top.

**Brief:**
- **Tujuan:** Pembaca mampu membangun arbitrary infimum dari existence seluruh suprema.
- **Poin bahasan:** • definisikan inf S=sup lowerbounds(S); • periksa lower dan greatest; • kosong menangani top
- **Definisi & notasi:** L complete bila sup S dan inf S ada untuk setiap S⊆L,termasuk kosong.
- **Rumus & prosedur:** Rangka argumen: definisikan inf S=sup lowerbounds(S). periksa lower dan greatest. kosong menangani top.
- **Contoh & latihan:** Existence semua sups sudah cukup complete.
- **Batas & asumsi:** Set-sized orders saja; tanpa ordinal/kardinal course.
- **Keterkaitan:** Alat: B33-02D, B33-11A; Pemakai: B33-19A, B33-19B, B33-19C, B33-19D, B33-19E, B33-20A, B33-20B, B33-20C, B33-20D, B33-20E, B33-21A, B33-21B, B33-21C, B33-21D, B33-21E; Orientasi: B33-18E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Lattice infinite tanpa bounds</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: bukan complete.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan binary lattice infinite dari complete lattice.
- **Poin bahasan:** • Z dengan min/max memiliki semua binary operations; • tidak punya sup Z; • bukan complete
- **Definisi & notasi:** L complete bila sup S dan inf S ada untuk setiap S⊆L,termasuk kosong.
- **Rumus & prosedur:** Rangka argumen: Z dengan min/max memiliki semua binary operations. tidak punya sup Z. bukan complete.
- **Contoh & latihan:** Tidak menyamakan finite pair completeness dengan arbitrary completeness.
- **Batas & asumsi:** Set-sized orders saja; tanpa ordinal/kardinal course.
- **Keterkaitan:** Alat: B33-02D, B33-11A; Pemakai: tidak dicatat; Orientasi: B33-19A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 19: Closure operator dan fixed elements</strong></summary>

**Catatan:** Closed elements complete dengan join yang mungkin berubah.

<details>
<summary><strong>A. Uji tiga conditions closure</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai finite powerset.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa monotonicity,extensive,idempotence terpisah.
- **Poin bahasan:** • memeriksa monotonicity,extensive,idempotence terpisah; • memberi failure witness; • memakai finite powerset
- **Definisi & notasi:** c:L→L monotone,extensive x≤cx,idempotent c²=c; L complete.
- **Rumus & prosedur:** Rangka argumen: memeriksa monotonicity,extensive,idempotence terpisah. memberi failure witness. memakai finite powerset.
- **Contoh & latihan:** Saturation oleh equivalence relation contoh closure.
- **Batas & asumsi:** Closed subposet belum tentu sublattice dengan inherited join.
- **Keterkaitan:** Alat: B33-18D; Pemakai: tidak dicatat; Orientasi: B33-19B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Fixed elements closed meets</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: all meet fixed.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan fixed elements closure operator tertutup arbitrary meets.
- **Poin bahasan:** • untuk family closed xi,c(∧xi)≤cxi=xi; • extensive memberi reverse bound; • all meet fixed
- **Definisi & notasi:** c:L→L monotone,extensive x≤cx,idempotent c²=c; L complete.
- **Rumus & prosedur:** Rangka argumen: untuk family closed xi,c(∧xi)≤cxi=xi. extensive memberi reverse bound. all meet fixed.
- **Contoh & latihan:** Empty meet top juga fixed.
- **Batas & asumsi:** Closed subposet belum tentu sublattice dengan inherited join.
- **Keterkaitan:** Alat: B33-18D; Pemakai: tidak dicatat; Orientasi: B33-19C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Join closed elements</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan ordinary join.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan join pada closed subposet sebagai closure ordinary join.
- **Poin bahasan:** • tetapkan join_c xi=c(∨xi); • closed dan least upper among closed; • membedakan ordinary join
- **Definisi & notasi:** c:L→L monotone,extensive x≤cx,idempotent c²=c; L complete.
- **Rumus & prosedur:** Rangka argumen: tetapkan join_c xi=c(∨xi). closed dan least upper among closed. membedakan ordinary join.
- **Contoh & latihan:** Subspace closure span:union dua lines belum subspace.
- **Batas & asumsi:** Closed subposet belum tentu sublattice dengan inherited join.
- **Keterkaitan:** Alat: B33-18D; Pemakai: tidak dicatat; Orientasi: B33-19D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Closed-set reconstruction</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: fixed family sama.

**Brief:**
- **Tujuan:** Pembaca mampu membangun closure operator dari intersection-closed family termasuk top.
- **Poin bahasan:** • dari family closed under arbitrary intersections termasuk top,tetapkan c(x)=meet closed supersets; • cek conditions; • fixed family sama
- **Definisi & notasi:** c:L→L monotone,extensive x≤cx,idempotent c²=c; L complete.
- **Rumus & prosedur:** Rangka argumen: dari family closed under arbitrary intersections termasuk top,tetapkan c(x)=meet closed supersets. cek conditions. fixed family sama.
- **Contoh & latihan:** Moore family finite sebagai model,tanpa topology axioms.
- **Batas & asumsi:** Closed subposet belum tentu sublattice dengan inherited join.
- **Keterkaitan:** Alat: B33-18D; Pemakai: tidak dicatat; Orientasi: B33-19E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Image versus fixed</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh induced complete lattice.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan image closure operator sama dengan fixed elements.
- **Poin bahasan:** • c²=c memberi image⊆fixed; • fixed x=cx memberi reverse; • identify image; • memperoleh induced complete lattice
- **Definisi & notasi:** c:L→L monotone,extensive x≤cx,idempotent c²=c; L complete.
- **Rumus & prosedur:** Rangka argumen: c²=c memberi image⊆fixed. fixed x=cx memberi reverse. identify image. memperoleh induced complete lattice.
- **Contoh & latihan:** Projection-like idempotence bukan linear projection umum.
- **Batas & asumsi:** Closed subposet belum tentu sublattice dengan inherited join.
- **Keterkaitan:** Alat: B33-18D; Pemakai: tidak dicatat; Orientasi: B33-20A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 20: Galois connection order</strong></summary>

**Catatan:** Adjunction order memberi closure,bukan teori Galois field Buku21.

<details>
<summary><strong>A. Membuktikan adjunction</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh unit dan counit.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa dua implications untuk arbitrary x,y.
- **Poin bahasan:** • memeriksa dua implications untuk arbitrary x,y; • menulis domains; • memperoleh unit dan counit
- **Definisi & notasi:** f:P→Q,g:Q→P monotone,f(x)≤y iff x≤g(y); unit x≤gf(x),counit fg(y)≤y.
- **Rumus & prosedur:** Rangka argumen: memeriksa dua implications untuk arbitrary x,y. menulis domains. memperoleh unit dan counit.
- **Contoh & latihan:** Direct image u_!:P(X)→P(Y) left adjoint inverse image u⁻¹.
- **Batas & asumsi:** Galois connection monotone convention,bukan antitone convention yang dicampur.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: tidak dicatat; Orientasi: B33-20B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Left preserves joins</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: menyatakan existing bounds.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan left adjoint menjaga joins dengan universal property.
- **Poin bahasan:** • f(sup xi)≤y iff semua fxi≤y; • universal property memberi f(sup)=sup fxi; • menyatakan existing bounds
- **Definisi & notasi:** f:P→Q,g:Q→P monotone,f(x)≤y iff x≤g(y); unit x≤gf(x),counit fg(y)≤y.
- **Rumus & prosedur:** Rangka argumen: f(sup xi)≤y iff semua fxi≤y. universal property memberi f(sup)=sup fxi. menyatakan existing bounds.
- **Contoh & latihan:** Right adjoint dual preserves meets.
- **Batas & asumsi:** Galois connection monotone convention,bukan antitone convention yang dicampur.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: tidak dicatat; Orientasi: B33-20C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Composite gf closure</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memperoleh closure.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan composite gf closure dan fg interior.
- **Poin bahasan:** • unit memberi extensive; • maps monotone; • counit dan unit memberi gfgf=gf; • memperoleh closure
- **Definisi & notasi:** f:P→Q,g:Q→P monotone,f(x)≤y iff x≤g(y); unit x≤gf(x),counit fg(y)≤y.
- **Rumus & prosedur:** Rangka argumen: unit memberi extensive. maps monotone. counit dan unit memberi gfgf=gf. memperoleh closure.
- **Contoh & latihan:** fg interior contractive,idempotent.
- **Batas & asumsi:** Galois connection monotone convention,bukan antitone convention yang dicampur.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: tidak dicatat; Orientasi: B33-20D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Image-preimage saturation</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: fixed sets saturated.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung closure saturation dari image-preimage set map.
- **Poin bahasan:** • untuk set map u:X→Y,c(A)=u⁻¹(u(A)); • fibers union description; • fixed sets saturated
- **Definisi & notasi:** f:P→Q,g:Q→P monotone,f(x)≤y iff x≤g(y); unit x≤gf(x),counit fg(y)≤y.
- **Rumus & prosedur:** Rangka argumen: untuk set map u:X→Y,c(A)=u⁻¹(u(A)). fibers union description. fixed sets saturated.
- **Contoh & latihan:** u(a)=u(b) memaksa a,b muncul bersama pada closed subset.
- **Batas & asumsi:** Galois connection monotone convention,bukan antitone convention yang dicampur.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: tidak dicatat; Orientasi: B33-20E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Adjoint uniqueness</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memakai antisymmetry.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan uniqueness right adjoint pada orders tetap.
- **Poin bahasan:** • bila g,g′ right adjoints f,maka x≤gy iff x≤g′y untuk semua x; • choose x=gy dan g′y; • memakai antisymmetry
- **Definisi & notasi:** f:P→Q,g:Q→P monotone,f(x)≤y iff x≤g(y); unit x≤gf(x),counit fg(y)≤y.
- **Rumus & prosedur:** Rangka argumen: bila g,g′ right adjoints f,maka x≤gy iff x≤g′y untuk semua x. choose x=gy dan g′y. memakai antisymmetry.
- **Contoh & latihan:** Right adjoint unique on given orders.
- **Batas & asumsi:** Galois connection monotone convention,bukan antitone convention yang dicampur.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: tidak dicatat; Orientasi: B33-21A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 21: Fixed point monotone pada complete lattice</strong></summary>

**Catatan:** Tarski existence tidak memerlukan continuity atau numerical contraction.

<details>
<summary><strong>A. Prefixed set nonempty</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: conclude fμ≤μ.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan infimum prefixed elements tetap prefixed.
- **Poin bahasan:** • top selalu di P; • inf P ada; • memakai monotonicity fμ≤fp≤p; • conclude fμ≤μ
- **Definisi & notasi:** f:L→L monotone,L complete; P={x:f(x)≤x},μ=∧P; Q={x:x≤f(x)}.
- **Rumus & prosedur:** Rangka argumen: top selalu di P. inf P ada. memakai monotonicity fμ≤fp≤p. conclude fμ≤μ.
- **Contoh & latihan:** Ini pertama kali memperlihatkan μ prefixed.
- **Batas & asumsi:** Iterasi finite hanya finite L; tidak memakai transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: B33-21B; Orientasi: B33-21B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Least fixed point proof</strong></summary>

**Catatan:** Infimum prefixed elements perlu dibuktikan fixed dengan dua inequalities,tidak langsung disamakan dengan fixed point.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan least fixed point dari dua inequalities pada infimum prefixed elements.
- **Poin bahasan:** • monotonicity dari fμ≤μ memberi f(fμ)≤fμ; • jadi fμ∈P; • μ≤fμ; • memperoleh equality
- **Definisi & notasi:** f:L→L monotone,L complete; P={x:f(x)≤x},μ=∧P; Q={x:x≤f(x)}.
- **Rumus & prosedur:** Rangka argumen: monotonicity dari fμ≤μ memberi f(fμ)≤fμ. jadi fμ∈P. μ≤fμ. memperoleh equality.
- **Contoh & latihan:** Setiap fixed point termasuk P sehingga μ least fixed.
- **Batas & asumsi:** Iterasi finite hanya finite L; tidak memakai transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-21A; Pemakai: tidak dicatat; Orientasi: B33-21C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Greatest fixed point dual</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: setiap fixed≤ν.

**Brief:**
- **Tujuan:** Pembaca mampu memakai ν=∨Q.
- **Poin bahasan:** • memakai ν=∨Q; • membalik proof; • memperoleh fν=ν; • setiap fixed≤ν
- **Definisi & notasi:** f:L→L monotone,L complete; P={x:f(x)≤x},μ=∧P; Q={x:x≤f(x)}.
- **Rumus & prosedur:** Rangka argumen: memakai ν=∨Q. membalik proof. memperoleh fν=ν. setiap fixed≤ν.
- **Contoh & latihan:** Bottom menjamin Q nonempty.
- **Batas & asumsi:** Iterasi finite hanya finite L; tidak memakai transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: tidak dicatat; Orientasi: B33-21D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Finite monotone iteration</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: finite forces stabilization fixed least.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan finite monotone iteration dari bottom mencapai least fixed point.
- **Poin bahasan:** • mulai x0=bottom,x_(n+1)=f(xn); • induction sequence increasing; • finite forces stabilization fixed least
- **Definisi & notasi:** f:L→L monotone,L complete; P={x:f(x)≤x},μ=∧P; Q={x:x≤f(x)}.
- **Rumus & prosedur:** Rangka argumen: mulai x0=bottom,x_(n+1)=f(xn). induction sequence increasing. finite forces stabilization fixed least.
- **Contoh & latihan:** Tidak mengklaim arbitrary infinite monotone map stabilizes padaω.
- **Batas & asumsi:** Iterasi finite hanya finite L; tidak memakai transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: B33-22A, B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: B33-21E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Fixed points tidak semua prefixed</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: memisahkan sets.

**Brief:**
- **Tujuan:** Pembaca mampu memberi monotone f pada chain3 dengan f(0)=0,f(a)=0,f(1)=1.
- **Poin bahasan:** • memberi monotone f pada chain3 dengan f(0)=0,f(a)=0,f(1)=1; • a prefixed tetapi bukan fixed; • memisahkan sets
- **Definisi & notasi:** f:L→L monotone,L complete; P={x:f(x)≤x},μ=∧P; Q={x:x≤f(x)}.
- **Rumus & prosedur:** Rangka argumen: memberi monotone f pada chain3 dengan f(0)=0,f(a)=0,f(1)=1. a prefixed tetapi bukan fixed. memisahkan sets.
- **Contoh & latihan:** Least fixed0,greatest1.
- **Batas & asumsi:** Iterasi finite hanya finite L; tidak memakai transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: tidak dicatat; Orientasi: B33-22A; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

<details>
<summary><strong>Bab 22: Dossier kisi,sertifikat dan batas</strong></summary>

**Catatan:** Counterexamples dan universal proofs tidak saling menggantikan.

<details>
<summary><strong>A. Dossier divisor12</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: cocokkan gcd/lcm dan prime exponents.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun sertifikat distributive divisor lattice12.
- **Poin bahasan:** • bangun relation divisibility; • compute semua meets/joins; • cocokkan gcd/lcm dan prime exponents
- **Definisi & notasi:** D12 divisors12,M3,N5,chains dan powersets memakai order eksplisit.
- **Rumus & prosedur:** Rangka argumen: bangun relation divisibility. compute semua meets/joins. cocokkan gcd/lcm dan prime exponents.
- **Contoh & latihan:** D12≅chain3×chain2 sehingga distributive.
- **Batas & asumsi:** Tidak membuka Boolean ring32,logic normal forms,ordinal/kardinal atau crypto lattices37.
- **Keterkaitan:** Alat: B33-14C, B33-14D, B33-17D, B33-21D; Pemakai: tidak dicatat; Orientasi: B33-22B; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>B. Dossier tiga sifat</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: nyatakan positive universal case.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan tiga sifat lattice melalui chain3,M3 dan N5.
- **Poin bahasan:** • bandingkan chain3,M3,N5; • berikan witness complement/distributivity/modularity; • nyatakan positive universal case
- **Definisi & notasi:** D12 divisors12,M3,N5,chains dan powersets memakai order eksplisit.
- **Rumus & prosedur:** Rangka argumen: bandingkan chain3,M3,N5. berikan witness complement/distributivity/modularity. nyatakan positive universal case.
- **Contoh & latihan:** Chain3 distributive noncomplemented,M3 modular complemented nonD,N5 nonmodular.
- **Batas & asumsi:** Tidak membuka Boolean ring32,logic normal forms,ordinal/kardinal atau crypto lattices37.
- **Keterkaitan:** Alat: B33-14C, B33-14D, B33-17D, B33-21D; Pemakai: tidak dicatat; Orientasi: B33-22C; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>C. Dossier congruence quotient</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: buktikan first iso map.

**Brief:**
- **Tujuan:** Pembaca mampu membangun quotient congruence chain3 dan menguji nonconvex partition.
- **Poin bahasan:** • collapse interval chain3; • hitung classes dan operasi; • buktikan first iso map
- **Definisi & notasi:** D12 divisors12,M3,N5,chains dan powersets memakai order eksplisit.
- **Rumus & prosedur:** Rangka argumen: collapse interval chain3. hitung classes dan operasi. buktikan first iso map.
- **Contoh & latihan:** Nonconvex partition harus ditolak sebelum quotient.
- **Batas & asumsi:** Tidak membuka Boolean ring32,logic normal forms,ordinal/kardinal atau crypto lattices37.
- **Keterkaitan:** Alat: B33-14C, B33-14D, B33-17D, B33-21D; Pemakai: tidak dicatat; Orientasi: B33-22D; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>D. Dossier representasi finite</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: membedakan dari Boolean powerset classification.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung J(chain3)={a,1} dengan a&lt;1.
- **Poin bahasan:** • menghitung J(chain3)={a,1} dengan a&lt;1; • menulis tiga downsets dan inverse join; • membedakan dari Boolean powerset classification
- **Definisi & notasi:** D12 divisors12,M3,N5,chains dan powersets memakai order eksplisit.
- **Rumus & prosedur:** Rangka argumen: menghitung J(chain3)={a,1} dengan a&lt;1. menulis tiga downsets dan inverse join. membedakan dari Boolean powerset classification.
- **Contoh & latihan:** J berurutan menghasilkan3 downsets,bukan4.
- **Batas & asumsi:** Tidak membuka Boolean ring32,logic normal forms,ordinal/kardinal atau crypto lattices37.
- **Keterkaitan:** Alat: B33-14C, B33-14D, B33-17D, B33-21D; Pemakai: tidak dicatat; Orientasi: B33-22E; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

<details>
<summary><strong>E. Peta pemilik teori kisi</strong></summary>

**Catatan:** Langkah akhir yang perlu dipertanggungjawabkan: tandai lattice kripto berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu merujuk Boolean equivalence32 dan group sublattices sebagai examples saja.
- **Poin bahasan:** • merujuk Boolean equivalence32 dan group sublattices sebagai examples saja; • membatasi Galois connection sebagai order; • tandai lattice kripto berbeda
- **Definisi & notasi:** D12 divisors12,M3,N5,chains dan powersets memakai order eksplisit.
- **Rumus & prosedur:** Rangka argumen: merujuk Boolean equivalence32 dan group sublattices sebagai examples saja. membatasi Galois connection sebagai order. tandai lattice kripto berbeda.
- **Contoh & latihan:** Tidak menyamakan order lattice dengan discrete additive lattice Buku37.
- **Batas & asumsi:** Tidak membuka Boolean ring32,logic normal forms,ordinal/kardinal atau crypto lattices37.
- **Keterkaitan:** Alat: B33-14C, B33-14D, B33-17D, B33-21D; Pemakai: tidak dicatat; Orientasi: pemilik topik Buku34–38 sesuai batas; Catatan: bekal Bab dan tautan kritis,tidak mengklaim semua lemma prerequisite telah terdaftar

</details>

</details>

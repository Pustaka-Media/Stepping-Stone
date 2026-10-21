# Teori Kisi: Kisi Terurut, Kisi Distributif, dan Kisi Boolean

## Daftar Bab Buku 33

<details>
<summary><strong>Bab 1: Poset dan order sebelum operasi</strong></summary>

**Catatan:** Batas: teori kisi dan kisi terurut — distributif, dengan kisi Boolean sebagai kasus khusus; kesetaraan kisi Boolean dengan aljabar Boolean menjadi milik Buku 32. Operasi logika sederhana di Buku 32; ordinal serta kardinal milik Logika Matematika; kisi untuk kripto di Buku 37. Hasse diagram hanya mewakili relation, tidak menggantikan definisinya. Definisi Bab: (P, ≤) reflexive, antisymmetric, transitive; x<y berarti≤ dan≠. Batas Bab: Tanpa ordinal/kardinal atau geometric lattices untuk kripto Buku37.

<details>
<summary><strong>A. Uji tiga aksioma order</strong></summary>

**Catatan:** Hasse diagram hanya mewakili relation, tidak menggantikan definisinya.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “a∣a; dua divisibilities a∣b, b∣a memaksa a=b oleh positivity” pada “Uji tiga aksioma order”.
- **Poin bahasan:** • membedakan reflexivity, antisymmetry, transitivity; • mencari pasangan/triple gagal; • menulis carrier
- **Definisi & notasi:** Notasi lokal: P positive integers, a≤b iff a∣b.
- **Rumus & prosedur:** 1) a∣a; dua divisibilities a∣b, b∣a memaksa a=b oleh positivity. 2) a∣b∣c memberi a∣c dengan multiplying quotients; untuk all integers, 1 dan −1 melanggar antisymmetry.
- **Contoh & latihan:** Divisibility pada positive integers poset, tetapi pada semua integers hanya preorder sebelum quotient associates.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: —; Pemakai: B33-01B, B33-01C, B33-01D, B33-01E; Orientasi: Pemeriksaan Bab pada B33-01E; Catatan: Titik verifikasi Bab: Setiap relation strict dapat dipulihkan via finite cover paths / hilangkan loops dan transitive edges pada diagram.

</details>

<details>
<summary><strong>B. Comparable dan chain</strong></summary>

**Catatan:** Hasse diagram hanya mewakili relation, tidak menggantikan definisinya.

**Brief:**
- **Tujuan:** Pembaca mampu menguji apakah a∣b atau b∣a dan memeriksa alasannya pada “Comparable dan chain”.
- **Poin bahasan:** • memeriksa x≤y atau y≤x; • mendefinisikan chain subset; • membedakan partial dan total order
- **Definisi & notasi:** Notasi lokal: a, b divisors12.
- **Rumus & prosedur:** 1) Uji apakah a∣b atau b∣a. 2) Pada2, 3, keduanya gagal sehingga incomparable; chain adalah subset dengan setiap pair comparable, bukan seluruh poset otomatis.
- **Contoh & latihan:** Divisors12 mempunyai2 dan 3 incomparable. Di divisors12, 2 dan 3 incomparable, tetapi1 least dan 12 greatest. Covers1≺2≺4≺12 memberi chain length3. Poset two incomparable points justru dua minimal tanpa least, meski carrier finite.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01A; Pemakai: B33-01C, B33-01D, B33-01E; Orientasi: Pemeriksaan Bab pada B33-01E; Catatan: Titik verifikasi Bab: Setiap relation strict dapat dipulihkan via finite cover paths / hilangkan loops dan transitive edges pada diagram.

</details>

<details>
<summary><strong>C. Minimal bukan least</strong></summary>

**Catatan:** Hasse diagram hanya mewakili relation, tidak menggantikan definisinya.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Tidak ada element strictly below a maupun b, jadi keduanya minimal” pada “Minimal bukan least”.
- **Poin bahasan:** • membedakan tiada element strictly below dan berada di bawah semua; • memberi dua minima; • least bila ada unik
- **Definisi & notasi:** Notasi lokal: P={a, b}, a, b incomparable.
- **Rumus & prosedur:** 1) Tidak ada element strictly below a maupun b, jadi keduanya minimal. 2) Least harus≤keduanya, tetapi tidak ada candidate; least bila ada unique oleh antisymmetry.
- **Contoh & latihan:** Poset dua incomparable elements punya dua minimal, tanpa least.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01A, B33-01B; Pemakai: B33-01D, B33-02A, B33-02B, B33-02C, B33-02D, B33-02E; Orientasi: Pemeriksaan Bab pada B33-01E; Catatan: Titik verifikasi Bab: Setiap relation strict dapat dipulihkan via finite cover paths / hilangkan loops dan transitive edges pada diagram.

</details>

<details>
<summary><strong>D. Cover dan diagram</strong></summary>

**Catatan:** Hasse diagram hanya mewakili relation, tidak menggantikan definisinya.

**Brief:**
- **Tujuan:** Pembaca mampu mencatat edge x→y ketika x<y tanpa z satisfying x<z<y dan memeriksa alasannya pada “Cover dan diagram”.
- **Poin bahasan:** • menghapus reflexive/transitive edges; • menggambar x≺y bila tiada intermediate; • merekonstruksi relation melalui paths
- **Definisi & notasi:** Notasi lokal: x≺y cover di finite P.
- **Rumus & prosedur:** 1) Simpan edge x→y ketika x<y tanpa z satisfying x<z<y. 2) Setiap relation strict dapat dipulihkan via finite cover paths; hilangkan loops dan transitive edges pada diagram.
- **Contoh & latihan:** Pada divisors12, 1≺2≺4≺12 dan 1≺3≺6≺12. Di divisors12, 2 dan 3 incomparable, tetapi1 least dan 12 greatest. Covers1≺2≺4≺12 memberi chain length3. Poset two incomparable points justru dua minimal tanpa least, meski carrier finite.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01A, B33-01B, B33-01C; Pemakai: B33-16B; Orientasi: Pemeriksaan Bab pada B33-01E; Catatan: Titik verifikasi Bab: Setiap relation strict dapat dipulihkan via finite cover paths / hilangkan loops dan transitive edges pada diagram.

</details>

<details>
<summary><strong>E. Order isomorphism</strong></summary>

**Catatan:** Hasse diagram hanya mewakili relation, tidak menggantikan definisinya.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Monotonicity domain hanya mensyaratkan reflexive pairs, sehingga f monotone” pada “Order isomorphism”.
- **Poin bahasan:** • memeriksa bijection menjaga dan merefleksi≤; • inverse monotone; • membedakan bijective monotone umum
- **Definisi & notasi:** Notasi lokal: f antichain2→chain2 bijection.
- **Rumus & prosedur:** 1) Ambil antirantai P={a, b}, rantai Q={0<1}, dan bijeksi f(a)=0, f(b)=1; semua perbandingan di P berbentuk x≤x sehingga f mempertahankan urutan. 2) Di Q berlaku 0≤1 tetapi f⁻¹(0)=a≰b=f⁻¹(1); invers tidak monoton sehingga bijeksi monoton ini bukan isomorfisme urutan, meskipun kedua himpunan sama besar.
- **Contoh & latihan:** Identity antichain2→chain2 monotone bijective tetapi inverse tidak monotone.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01A, B33-01B; Pemakai: B33-04D; Orientasi: Integrasi hasil dan batas Bab: Poset dan order sebelum operasi; Catatan: Titik verifikasi Bab: Setiap relation strict dapat dipulihkan via finite cover paths / hilangkan loops dan transitive edges pada diagram.

</details>

</details>

<details>
<summary><strong>Bab 2: Upper bounds dan least bound</strong></summary>

**Catatan:** Least upper bound lebih kuat dari maximal upper bound. Definisi Bab: Ub(S)={u:s≤u untuk semua s∈S}; sup S least Ub; inf dual. Batas Bab: Existence bounds diperiksa, bukan diasumsikan finite berarti lattice.

<details>
<summary><strong>A. Menghitung upper bounds</strong></summary>

**Catatan:** Least upper bound lebih kuat dari maximal upper bound.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Scan 1, 2, 3, 4, 6, 12 untuk divisibility oleh 2 dan 3” pada “Menghitung upper bounds”.
- **Poin bahasan:** • menelusuri semua candidates≥dua elements; • mencatat seluruh set; • memisahkan membership S
- **Definisi & notasi:** Notasi lokal: Ub{2, 3} di divisors12.
- **Rumus & prosedur:** 1) Scan 1, 2, 3, 4, 6, 12 untuk divisibility oleh 2 dan 3. 2) Candidates6, 12; least6 karena 6∣12, sementara members input tidak perlu upper bounds.
- **Contoh & latihan:** Upper bounds2, 3 pada divisors12 ialah 6, 12.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01C; Pemakai: B33-02B, B33-02C, B33-02D, B33-02E; Orientasi: Pemeriksaan Bab pada B33-02E; Catatan: Titik verifikasi Bab: Sup∅ ialah least P, inf∅ greatest P, bila endpoints exist.

</details>

<details>
<summary><strong>B. Least upper bound unik</strong></summary>

**Catatan:** Least upper bound lebih kuat dari maximal upper bound.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Karena u least dan v upper, u≤v” pada “Least upper bound unik”.
- **Poin bahasan:** • bila u, v keduanya least, maka u≤v dan v≤u; • antisymmetry memberi equality; • menyatakan existence terpisah
- **Definisi & notasi:** Notasi lokal: u, v least upper bounds S.
- **Rumus & prosedur:** 1) Karena u least dan v upper, u≤v. 2) Karena v least dan u upper, v≤u; antisymmetry memberi equality tanpa mengklaim existence.
- **Contoh & latihan:** Sup{2, 3}=6, bukan12. Pada divisors12, upper bounds2, 3 adalah 6, 12 dan join6. Lower bounds4, 6 adalah 1, 2 dan meet2. Pada four-point poset a, b<c, d, dua incomparable upper bounds menolak join(a, b).
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01C, B33-02A; Pemakai: B33-02C, B33-02D, B33-02E, B33-03A, B33-03B, B33-03C, B33-03D, B33-03E; Orientasi: Pemeriksaan Bab pada B33-02E; Catatan: Titik verifikasi Bab: Sup∅ ialah least P, inf∅ greatest P, bila endpoints exist.

</details>

<details>
<summary><strong>C. Greatest lower bound</strong></summary>

**Catatan:** Least upper bound lebih kuat dari maximal upper bound.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Common divisors1, 2 ialah seluruh lower bounds” pada “Greatest lower bound”.
- **Poin bahasan:** • membalik inequalities lower bound; • mencari greatest candidate; • memakai uniqueness dual
- **Definisi & notasi:** Notasi lokal: Lb{4, 6} di divisors12.
- **Rumus & prosedur:** 1) Common divisors1, 2 ialah seluruh lower bounds. 2) Karena 1∣2, greatest2 dan inf{4, 6}=2.
- **Contoh & latihan:** Inf{4, 6}=2 pada divisors12. Pada divisors12, upper bounds2, 3 adalah 6, 12 dan join6. Lower bounds4, 6 adalah 1, 2 dan meet2. Pada four-point poset a, b<c, d, dua incomparable upper bounds menolak join(a, b).
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01C, B33-02A, B33-02B; Pemakai: B33-02D, B33-02E, B33-03A, B33-03B, B33-03C, B33-03D, B33-03E; Orientasi: Pemeriksaan Bab pada B33-02E; Catatan: Titik verifikasi Bab: Sup∅ ialah least P, inf∅ greatest P, bila endpoints exist.

</details>

<details>
<summary><strong>D. Bounds subset kosong</strong></summary>

**Catatan:** Least upper bound lebih kuat dari maximal upper bound.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Setiap u satisfies semua s≤u secara vacuous, sehingga Ub∅=P dan Lb∅=P” pada “Bounds subset kosong”.
- **Poin bahasan:** • kondisi universal kosong membuat semua elements upper/lower bounds; • sup∅=bottom jika ada; • inf∅=top
- **Definisi & notasi:** Notasi lokal: S=∅⊆P.
- **Rumus & prosedur:** 1) Setiap u satisfies semua s≤u secara vacuous, sehingga Ub∅=P dan Lb∅=P. 2) Sup∅ ialah least P, inf∅ greatest P, bila endpoints exist.
- **Contoh & latihan:** Ini perlu untuk complete lattice, bukan convention angka0, 1.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01C, B33-02A, B33-02B, B33-02C; Pemakai: B33-18A, B33-18B, B33-18C, B33-18D, B33-18E; Orientasi: Pemeriksaan Bab pada B33-02E; Catatan: Titik verifikasi Bab: Sup∅ ialah least P, inf∅ greatest P, bila endpoints exist.

</details>

<details>
<summary><strong>E. Poset tanpa join</strong></summary>

**Catatan:** Least upper bound lebih kuat dari maximal upper bound.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Ub{a, b}={c, d}” pada “Poset tanpa join”.
- **Poin bahasan:** • mengambil a, b minimal dengan incomparable upper bounds c, d tanpa relation; • tidak ada least upper bound; • memberi certificate
- **Definisi & notasi:** Notasi lokal: P={a, b, c, d}, a, b<c, d.
- **Rumus & prosedur:** 1) Ub{a, b}={c, d}. 2) c, d incomparable sehingga tidak ada least upper bound; poset ini bukan lattice.
- **Contoh & latihan:** Empat elements a, b<c, d adalah poset bukan lattice.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01C, B33-02A, B33-02B, B33-02C; Pemakai: B33-03A; Orientasi: Integrasi hasil dan batas Bab: Upper bounds dan least bound; Catatan: Titik verifikasi Bab: Sup∅ ialah least P, inf∅ greatest P, bila endpoints exist.

</details>

</details>

<details>
<summary><strong>Bab 3: Definisi lattice dan contoh</strong></summary>

**Catatan:** Setiap pasangan perlu meet dan join; operasi mengikuti order. Definisi Bab: L nonempty lattice, a∧b=inf{a, b}, a∨b=sup{a, b}. Batas Bab: Join bukan otomatis penjumlahan, meet bukan perkalian.

<details>
<summary><strong>A. Menguji lattice finite</strong></summary>

**Catatan:** Setiap pasangan perlu meet dan join; operasi mengikuti order.

**Brief:**
- **Tujuan:** Pembaca mampu mengenumerasi shared lower/upper bounds dan cari greatest/least candidates dan memeriksa alasannya pada “Menguji lattice finite”.
- **Poin bahasan:** • menghitung lower/upper bounds semua pairs; • memeriksa unique greatest/least; • gagal satu pair cukup
- **Definisi & notasi:** Notasi lokal: Finite P dan pair(x, y).
- **Rumus & prosedur:** 1) Untuk setiap x, y∈P hingga, enumerasi Lxy={z:z≤x dan z≤y} serta Uxy={z:x≤z dan y≤z}; cari anggota yang membatasi semua anggota Lxy atau Uxy dengan arah yang sesuai. 2) Jika Lxy mempunyai terbesar dan Uxy mempunyai terkecil untuk setiap pasangan, tetapkan x∧y dan x∨y pada kedua anggota itu; pasangan yang gagal menjadi saksi terlabel bahwa P bukan lattice.
- **Contoh & latihan:** Poset diamond4 adalah powerset dua points, lattice.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-02B, B33-02C, B33-02E; Pemakai: B33-03B, B33-03C, B33-03D, B33-03E, B33-04A, B33-04B, B33-04C, B33-04D, B33-04E, B33-11A, B33-11B, B33-11C, B33-11D, B33-11E; Orientasi: Pemeriksaan Bab pada B33-03E; Catatan: Titik verifikasi Bab: Sum U+W contained setiap common upper subspace dan contains U, W, sehingga join, bukan plain union.

</details>

<details>
<summary><strong>B. Chain lattice</strong></summary>

**Catatan:** Setiap pasangan perlu meet dan join; operasi mengikuti order.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk x≤y, min(x, y)=x dan max(x, y)=y” pada “Chain lattice”.
- **Poin bahasan:** • memakai min/max untuk tiap pair; • membuktikan bound properties; • memperoleh lattice
- **Definisi & notasi:** Notasi lokal: Chain C.
- **Rumus & prosedur:** 1) Untuk x≤y, min(x, y)=x dan max(x, y)=y. 2) Semua lower bounds pair≤x dan semua upper bounds≥y, sehingga binary lattice bahkan C=Z tanpa endpoints.
- **Contoh & latihan:** Z dengan usual order lattice, tanpa top/bottom.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-02B, B33-02C, B33-03A; Pemakai: B33-03C; Orientasi: Pemeriksaan Bab pada B33-03E; Catatan: Titik verifikasi Bab: Sum U+W contained setiap common upper subspace dan contains U, W, sehingga join, bukan plain union.

</details>

<details>
<summary><strong>C. Divisor lattice</strong></summary>

**Catatan:** Setiap pasangan perlu meet dan join; operasi mengikuti order.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Gcd(a, b) divides keduanya dan setiap common divisor divides gcd” pada “Divisor lattice”.
- **Poin bahasan:** • memakai gcd sebagai greatest divisor, lcm sebagai least multiple; • membatasi divisors N; • memastikan closure
- **Definisi & notasi:** Notasi lokal: Positive divisors N.
- **Rumus & prosedur:** 1) Pada pembagi positif N, hitung d=gcd(a, b); periksa d∣a, d∣b serta c∣d untuk setiap c yang membagi a dan b, sehingga d adalah batas bawah terbesar dalam urutan divisibilitas. 2) Hitung m=lcm(a, b); periksa a∣m, b∣m dan m∣t untuk setiap kelipatan bersama t; karena N sendiri kelipatan bersama, m∣N sehingga operasi tetap di dalam semesta.
- **Contoh & latihan:** Pada divisors12, 4∨6=12, 4∧6=2. Divisors12 memberi 4∧6=2, 4∨6=12 melalui gcd/lcm. Dua distinct lines di Q² memberi meet0, join plane; plain union belum subspace. Kedua examples memakai universal bounds dengan operations berbeda.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-02B, B33-02C, B33-03A, B33-03B; Pemakai: B33-22A; Orientasi: Pemeriksaan Bab pada B33-03E; Catatan: Titik verifikasi Bab: Sum U+W contained setiap common upper subspace dan contains U, W, sehingga join, bukan plain union.

</details>

<details>
<summary><strong>D. Subspace lattice</strong></summary>

**Catatan:** Setiap pasangan perlu meet dan join; operasi mengikuti order.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Intersection memuat setiap common lower subspace dan contained U, W” pada “Subspace lattice”.
- **Poin bahasan:** • intersection greatest lower; • sum least upper; • span union bukan union; • menyebut ambient vector space
- **Definisi & notasi:** Notasi lokal: Subspaces U, W≤V.
- **Rumus & prosedur:** 1) Untuk subruang U, W≤V, hitung U∩W; setiap subruang S dengan S⊆U dan S⊆W memenuhi S⊆U∩W, sehingga irisan memenuhi sifat batas bawah terbesar. 2) Bentuk U+W={u+w:u∈U, w∈W}; setiap subruang T yang memuat U dan W juga memuat seluruh u+w, sehingga U+W adalah batas atas terkecil, bukan sekadar gabungan himpunan.
- **Contoh & latihan:** Dua distinct lines di k² join seluruh plane.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-02B, B33-02C, B33-03A; Pemakai: B33-13C; Orientasi: Pemeriksaan Bab pada B33-03E; Catatan: Titik verifikasi Bab: Sum U+W contained setiap common upper subspace dan contains U, W, sehingga join, bukan plain union.

</details>

<details>
<summary><strong>E. Powerset sebagai contoh order</strong></summary>

**Catatan:** Setiap pasangan perlu meet dan join; operasi mengikuti order.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Membership memberi A∩B greatest common subset” pada “Powerset sebagai contoh order”.
- **Poin bahasan:** • mengambil inclusion; • meet intersection dan join union; • merujuk Boolean structure32 tanpa reproof complement
- **Definisi & notasi:** Notasi lokal: Subsets A, B⊆X.
- **Rumus & prosedur:** 1) Membership memberi A∩B greatest common subset. 2) Membership memberi A∪B least common superset; struktur Boolean lanjut tetap Buku32.
- **Contoh & latihan:** Fokus bound semantics, bukan operasi proposisi. Divisors12 memberi 4∧6=2, 4∨6=12 melalui gcd/lcm. Dua distinct lines di Q² memberi meet0, join plane; plain union belum subspace. Kedua examples memakai universal bounds dengan operations berbeda.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B32-02C, B33-02B, B33-02C, B33-03A; Pemakai: B33-18B; Orientasi: Integrasi hasil dan batas Bab: Definisi lattice dan contoh; Catatan: Titik verifikasi Bab: Sum U+W contained setiap common upper subspace dan contains U, W, sehingga join, bukan plain union.

</details>

</details>

<details>
<summary><strong>Bab 4: Laws lattice dan reconstruction</strong></summary>

**Catatan:** Operasi algebraic dan order menentukan satu sama lain. Definisi Bab: ∧, ∨ commutative, associative, idempotent dan absorption; a≤b iff a∧b=a. Batas Bab: Tidak mensyaratkan distributivity untuk seluruh lattice.

<details>
<summary><strong>A. Commutative dan idempotent</strong></summary>

**Catatan:** Operasi algebraic dan order menentukan satu sama lain.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Pair unordered mempunyai set bounds sama saat input ditukar, sehingga commutative oleh uniqueness” pada “Commutative dan idempotent”.
- **Poin bahasan:** • memakai uniqueness bounds pada unordered pair dan singleton; • mendapat dua laws; • tidak memakai arithmetic analogy
- **Definisi & notasi:** Notasi lokal: GLB(a, b) dan LUB(a, b).
- **Rumus & prosedur:** 1) Bandingkan himpunan batas bawah pasangan (a, b) dengan (b, a); keduanya sama sehingga uniqueness memberi a∧b=b∧a, dan alasan batas atas memberi a∨b=b∨a. 2) Untuk pasangan (a, a), a sendiri menjadi batas bawah terbesar dan batas atas terkecil; karena itu a∧a=a∨a=a, tanpa menambahkan asumsi distributivitas pada lattice.
- **Contoh & latihan:** a∨a=a selalu. Untuk divisors12, a=2, b=3, c=4, hitung(a∨b)∨c=lcm(6, 4)=12 dan a∨(b∨c)=lcm(2, 12)=12. Absorption2∨(2∧3)=lcm(2, 1)=2, menguji identities tanpa arithmetic addition analogy.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03A; Pemakai: B33-04B, B33-04C, B33-04D, B33-04E; Orientasi: Pemeriksaan Bab pada B33-04E; Catatan: Titik verifikasi Bab: Absorption memberi equivalent join criterion / setiap x≤a, b satisfies x∧(a∧b)=x, sehingga operations recover bounds.

</details>

<details>
<summary><strong>B. Associative bounds</strong></summary>

**Catatan:** Operasi algebraic dan order menentukan satu sama lain.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Upper bound grouping iff upper bound a, b, c” pada “Associative bounds”.
- **Poin bahasan:** • kedua grouping join mempunyai upper bounds sama triple; • uniqueness memberi equality; • dual meet
- **Definisi & notasi:** Notasi lokal: (a∨b)∨c.
- **Rumus & prosedur:** 1) Upper bound grouping iff upper bound a, b, c. 2) a∨(b∨c) punya same upper-bound set dan least property, sehingga equality; reverse order memberi meet associativity.
- **Contoh & latihan:** (a∨b)∨c=a∨(b∨c). Untuk divisors12, a=2, b=3, c=4, hitung(a∨b)∨c=lcm(6, 4)=12 dan a∨(b∨c)=lcm(2, 12)=12. Absorption2∨(2∧3)=lcm(2, 1)=2, menguji identities tanpa arithmetic addition analogy.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03A, B33-04A; Pemakai: B33-04C, B33-04D, B33-04E; Orientasi: Pemeriksaan Bab pada B33-04E; Catatan: Titik verifikasi Bab: Absorption memberi equivalent join criterion / setiap x≤a, b satisfies x∧(a∧b)=x, sehingga operations recover bounds.

</details>

<details>
<summary><strong>C. Absorption dari inequality</strong></summary>

**Catatan:** Operasi algebraic dan order menentukan satu sama lain.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “a greatest lower bound dirinya dengan a∨b, sehingga a∧(a∨b)=a” pada “Absorption dari inequality”.
- **Poin bahasan:** • a∧b≤a; • join dengan a menghasilkan a; • dual untuk meet
- **Definisi & notasi:** Notasi lokal: a∧b≤a≤a∨b.
- **Rumus & prosedur:** 1) a greatest lower bound dirinya dengan a∨b, sehingga a∧(a∨b)=a. 2) a least upper bound dirinya dengan a∧b, sehingga a∨(a∧b)=a.
- **Contoh & latihan:** a∨(a∧b)=a. Untuk divisors12, a=2, b=3, c=4, hitung(a∨b)∨c=lcm(6, 4)=12 dan a∨(b∨c)=lcm(2, 12)=12. Absorption2∨(2∧3)=lcm(2, 1)=2, menguji identities tanpa arithmetic addition analogy.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03A, B33-04A, B33-04B; Pemakai: B33-04D, B33-04E, B33-06A, B33-06B, B33-06C, B33-06D, B33-06E; Orientasi: Pemeriksaan Bab pada B33-04E; Catatan: Titik verifikasi Bab: Absorption memberi equivalent join criterion / setiap x≤a, b satisfies x∧(a∧b)=x, sehingga operations recover bounds.

</details>

<details>
<summary><strong>D. Order dari algebra laws</strong></summary>

**Catatan:** Operasi algebraic dan order menentukan satu sama lain.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Idempotence, commutativity, associativity membuktikan reflexive, antisymmetric, transitive relation” pada “Order dari algebra laws”.
- **Poin bahasan:** • membuktikan reflexive, antisymmetric, transitive relation a∧b=a; • memakai absorption untuk join criterion; • memulihkan bounds
- **Definisi & notasi:** Notasi lokal: a≤b iff a∧b=a.
- **Rumus & prosedur:** 1) Idempotence, commutativity, associativity membuktikan reflexive, antisymmetric, transitive relation. 2) Absorption memberi equivalent join criterion; setiap x≤a, b satisfies x∧(a∧b)=x, sehingga operations recover bounds.
- **Contoh & latihan:** Lengkapi greatest-lower proof yang source jadikan exercise.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-01E, B33-03A, B33-04A, B33-04B, B33-04C; Pemakai: B33-04E, B33-05A, B33-05B, B33-05C, B33-05D, B33-05E, B33-07A, B33-07B, B33-07C, B33-07D, B33-07E, B33-10A, B33-10B, B33-10C, B33-10D, B33-10E; Orientasi: Pemeriksaan Bab pada B33-04E; Catatan: Titik verifikasi Bab: Absorption memberi equivalent join criterion / setiap x≤a, b satisfies x∧(a∧b)=x, sehingga operations recover bounds.

</details>

<details>
<summary><strong>E. Monotonicity lattice</strong></summary>

**Catatan:** Monotonicity memberi satu inequality pada join images dan bukan equality otomatis.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan monotonicity operasi lattice dari preservation operasi oleh peta antar lattice.
- **Poin bahasan:** • a≤b memberi a∧c≤b∧c dan a∨c≤b∨c; • memakai bounds; • membedakan equality
- **Definisi & notasi:** Operasi temu dan join monoton terhadap setiap argumen melalui universal bounds. Lattice homomorphism lebih kuat karena menuntut equality f(a∧b)=fa∧fb dan f(a∨b)=fa∨fb. Notasi lokal: a≤b, c fixed.
- **Rumus & prosedur:** 1) a∧c lower bound b, c, maka a∧c≤b∧c. 2) b∨c upper bound a, c, maka a∨c≤b∨c; inequalities tidak harus equalities.
- **Contoh & latihan:** Contoh: Pada powerset dua titik, peta monoton f ke chain2 dengan f(∅)=f({p})=f({q})=0, f({p, q})=1 gagal menjaga join dua singletons. Latihan: Buktikan monotonicity temu x↦x∧c pada lattice umum dan tentukan apakah peta itu selalu menjaga join.
- **Batas & asumsi:** L arbitrary lattice; distributivitas tidak diasumsikan untuk peta x↦x∧c yang diuji.
- **Keterkaitan:** Alat: B33-03A, B33-04A, B33-04B, B33-04C, B33-04D; Pemakai: B33-12A, B33-12B, B33-12C, B33-12D, B33-12E, B33-15A, B33-15B, B33-15C, B33-15D, B33-15E, B33-20A, B33-20B, B33-20C, B33-20D, B33-20E, B33-21A, B33-21B, B33-21C, B33-21D, B33-21E; Orientasi: Penggunaan hasil: Membedakan monotonicity operasi lattice dari preservation operasi oleh peta antar lattice. Selanjutnya, buktikan monotonicity temu x↦x∧c pada lattice umum dan tentukan apakah peta itu selalu menjaga join; Catatan: Monotonicity memberi satu inequality pada join images dan bukan equality otomatis.

</details>

</details>

<details>
<summary><strong>Bab 5: Duality dan order reversal</strong></summary>

**Catatan:** Dual theorem menukar greatest dan least secara sistematis. Definisi Bab: Lop memakai≥; meet_Lop=join_L dan sebaliknya. Batas Bab: Anti-isomorphism tidak sama monotone isomorphism.

<details>
<summary><strong>A. Poset dual</strong></summary>

**Catatan:** Membalik letak gambar tanpa membalik relasi yang didefinisikan tidak membangun poset dual.

**Brief:**
- **Tujuan:** Pembaca mampu mengonstruksi poset dual dan memeriksa perubahan peran minimal, maksimal, least, dan greatest.
- **Poin bahasan:** • memeriksa axioms reversed order; • membalik diagram; • maximal menjadi minimal
- **Definisi & notasi:** Poset dual P^op mempunyai carrier yang sama dengan P dan relasi x≤op y tepat ketika y≤P x. Ketiga aksioma order tetap berlaku karena setiap rantai pertidaksamaan dibaca terbalik. Notasi lokal: P^op relation x≤op y iff y≤P x.
- **Rumus & prosedur:** 1) Definisikan x≤op y iff y≤x; refleksivitas mengikuti x≤x, antisimetri memakai y≤x dan x≤y, sedangkan transitivitas membalik z≤y≤x menjadi x≤op z. 2) Jika m maksimal di P dan x≤op m maka m≤x memaksa x=m; jadi m minimal di P^op, dengan semesta sama dan peran elemen terkecil/terbesar ikut bertukar.
- **Contoh & latihan:** Contoh: Dalam poset pembagi 18, relasi 3≤9 dibalik menjadi 9≤op3 sehingga elemen least 1 berubah menjadi greatest pada dual. Latihan: Tentukan semua elemen minimal poset dual pembagi 18 dan cocokkan dengan elemen maksimal poset asal.
- **Batas & asumsi:** Poset awal harus ditetapkan; angka contoh diurutkan divisibility, bukan order numerik biasa.
- **Keterkaitan:** Alat: B33-04D; Pemakai: B33-05B, B33-05C, B33-05D, B33-05E; Orientasi: Penggunaan hasil: Mengonstruksi poset dual dan memeriksa perubahan peran minimal, maksimal, least, dan greatest. Selanjutnya, tentukan semua elemen minimal poset dual pembagi 18 dan cocokkan dengan elemen maksimal poset asal; Catatan: Membalik letak gambar tanpa membalik relasi yang didefinisikan tidak membangun poset dual.

</details>

<details>
<summary><strong>B. Lattice dual</strong></summary>

**Catatan:** Menukar tanda operasi saja tanpa menukar arti order menghasilkan pemeriksaan bounds yang salah.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan operasi lattice dual dari pertukaran batas atas dan batas bawah.
- **Poin bahasan:** • menunjukkan bounds dual memberi operasi tertukar; • menurunkan dual laws; • mempertahankan carrier
- **Definisi & notasi:** Lattice dual L^op menukar temu dan join karena batas bawah pada order terbalik adalah batas atas pada order asal. Carrier tetap, tetapi syarat greatest dan least juga ikut berbalik. Notasi lokal: L^op bounds.
- **Rumus & prosedur:** 1) Common lowers di opposite ialah common uppers original. 2) Jadi meet_op=join_L dan join_op=meet_L; d↦12/d reverses divisibility pada divisors12.
- **Contoh & latihan:** Contoh: Pada pembagi 18, join 2 dan 3 adalah 6 sehingga meet_op(2, 3)=6, sedangkan join_op(2, 3)=1 dari gcd asal. Latihan: Hitung temu dan join dual untuk pasangan 6, 9, kemudian uji hukum absorpsi pada dual.
- **Batas & asumsi:** L nonempty lattice; rumus berlaku untuk operasi binary dan tidak mengasumsikan completeness.
- **Keterkaitan:** Alat: B33-04D, B33-05A; Pemakai: B33-05C, B33-05D, B33-05E; Orientasi: Penggunaan hasil: Menurunkan operasi lattice dual dari pertukaran batas atas dan batas bawah. Selanjutnya, hitung temu dan join dual untuk pasangan 6, 9, kemudian uji hukum absorpsi pada dual; Catatan: Menukar tanda operasi saja tanpa menukar arti order menghasilkan pemeriksaan bounds yang salah.

</details>

<details>
<summary><strong>C. Proof dual yang sah</strong></summary>

**Catatan:** Mengganti hanya simbol kesimpulan tanpa menelusuri lemma yang dipakai bukan bukti dual yang sah.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan prinsip dualitas pada seluruh rangkaian argumen beserta quantifier dan hipotesisnya.
- **Poin bahasan:** • menukar inequalities, meet/join, upper/lower; • menjaga quantifiers; • menghasilkan theorem dual
- **Definisi & notasi:** Prinsip dualitas lattice membawa teorema tentang temu, join, dan order ke teorema pada order terbalik dengan operasi tertukar. Quantifier dan carrier tidak berubah, sedangkan arah pertidaksamaan berubah. Notasi lokal: Dual transformation proof.
- **Rumus & prosedur:** 1) Replace setiap≤ dengan≥, ∧ dengan∨, dan lower/greatest dengan upper/least. 2) Quantifiers dan domains tetap; apply theorem di opposite lattice untuk membuktikan dual statement.
- **Contoh & latihan:** Contoh: Bukti a≤a∨b berubah pada order dual menjadi a≥a∧b, yakni sifat batas bawah yang sesuai untuk temu. Latihan: Dualkan bukti bahwa join tiga elemen asosiatif, dengan menyebut setiap pertukaran upper bound menjadi lower bound.
- **Batas & asumsi:** Setiap lemma yang digunakan juga harus didualkan; hipotesis tambahan seperti kelengkapan tetap harus dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-05A, B33-05B; Pemakai: B33-05E; Orientasi: Penggunaan hasil: Menerapkan prinsip dualitas pada seluruh rangkaian argumen beserta quantifier dan hipotesisnya. Selanjutnya, dualkan bukti bahwa join tiga elemen asosiatif, dengan menyebut setiap pertukaran upper bound menjadi lower bound; Catatan: Mengganti hanya simbol kesimpulan tanpa menelusuri lemma yang dipakai bukan bukti dual yang sah.

</details>

<details>
<summary><strong>D. Self-dual contoh</strong></summary>

**Catatan:** Bijection yang hanya monoton satu arah tidak otomatis anti-isomorfisme.

**Brief:**
- **Tujuan:** Pembaca mampu menyajikan anti-isomorfisme eksplisit pada powerset tanpa menyimpulkan semua lattice self-dual.
- **Poin bahasan:** • memberi explicit anti-isomorphism pada powerset via complement; • menyatakan map di antara orders; • tidak mengulang equivalence Boolean32
- **Definisi & notasi:** Anti-isomorfisme order adalah bijeksi f dengan x≤y tepat ketika f(y)≤f(x). Complement powerset adalah contoh karena involusi dan membalik inclusion serta menukar union dengan intersection. Notasi lokal: C:P(X)→P(X), C(A)=X\A.
- **Rumus & prosedur:** 1) Inclusion A⊆B iff C(B)⊆C(A). 2) Double complement memberi bijection inverse dirinya, sehingga explicit order anti-isomorphism; tidak menyatakan setiap lattice self-dual.
- **Contoh & latihan:** Contoh: Pada P({u, v, w}), peta A↦{u, v, w}\A adalah involusi dan mengirim {u}⊆{u, v} ke {w}⊆{v, w}. Latihan: Verifikasi bahwa complement mengirim join dua himpunan menjadi temu kedua citra, lalu tulis inverse peta-nya.
- **Batas & asumsi:** Universe powerset tetap selama complement dihitung; klaim hanya untuk contoh self-dual ini.
- **Keterkaitan:** Alat: B33-04D, B33-05A, B33-05B; Pemakai: —; Orientasi: Penggunaan hasil: Menyajikan anti-isomorfisme eksplisit pada powerset tanpa menyimpulkan semua lattice self-dual. Selanjutnya, verifikasi bahwa complement mengirim join dua himpunan menjadi temu kedua citra, lalu tulis inverse peta-nya; Catatan: Bijection yang hanya monoton satu arah tidak otomatis anti-isomorfisme.

</details>

<details>
<summary><strong>E. Counterexample transfer dual</strong></summary>

**Catatan:** Counterexample harus mempertahankan carrier dan labels, bukan mengganti poset saat arah dibalik.

**Brief:**
- **Tujuan:** Pembaca mampu memindahkan counterexample ketiadaan join menjadi counterexample ketiadaan temu dengan label elemen yang tetap.
- **Poin bahasan:** • membalik poset tanpa join menjadi tanpa meet; • witness tetap dilabeli; • memisahkan dua failures
- **Definisi & notasi:** Ketiadaan least upper bound berarti himpunan upper bounds tidak mempunyai anggota least. Dalam dual, himpunan yang sama menjadi lower bounds tanpa greatest, sehingga kegagalan join berubah menjadi kegagalan temu. Notasi lokal: P={a, b<c, d}.
- **Rumus & prosedur:** 1) Pada P={p, q, r, s} dengan p, q<r, s, hitung himpunan batas atas p, q sebagai {r, s}; karena r≰s dan s≰r, himpunan ini tidak mempunyai anggota terkecil sehingga join tidak ada. 2) Dalam P^op, hitung L_op(p, q)={r, s} sebagai himpunan batas bawah p, q dengan keduanya tak terbanding; tidak ada anggota terbesar sehingga temu p, q tidak ada, memakai label dan semesta yang sama.
- **Contoh & latihan:** Contoh: Pada poset empat elemen p, q<r, s, pasangan p, q tidak mempunyai join; pada dual pasangan yang sama tidak mempunyai temu karena dua lower bounds incomparable. Latihan: Jelaskan kegagalan temu(r, s) pada poset asal dan tunjukkan kegagalan join(r, s) yang bersesuaian di dual.
- **Batas & asumsi:** Keempat titik hanya mempunyai relasi p, q<r, s beserta reflexivity dan transitivity; tidak ada relasi r≤s.
- **Keterkaitan:** Alat: B33-04D, B33-05A, B33-05B, B33-05C; Pemakai: —; Orientasi: Penggunaan hasil: Memindahkan counterexample ketiadaan join menjadi counterexample ketiadaan temu dengan label elemen yang tetap. Selanjutnya, jelaskan kegagalan temu(r, s) pada poset asal dan tunjukkan kegagalan join(r, s) yang bersesuaian di dual; Catatan: Counterexample harus mempertahankan carrier dan labels, bukan mengganti poset saat arah dibalik.

</details>

</details>

<details>
<summary><strong>Bab 6: Sublattice dan interval</strong></summary>

**Catatan:** Subposet yang lattice secara internal belum tentu sublattice. Definisi Bab: S sublattice bila tertutup inherited∧, ∨; interval[a, b]={x:a≤x≤b}. Batas Bab: BoundS bisa berbeda dari boundL; empty subset tidak dianggap lattice.

<details>
<summary><strong>A. Closure sublattice</strong></summary>

**Catatan:** Subposet yang lattice secara internal belum tentu sublattice.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung gcd/lcm semua six unordered distinct pairs dan memeriksa alasannya pada “Closure sublattice”.
- **Poin bahasan:** • menguji inherited operasi semua pairs; • restriction memenuhi laws; • membedakan order-only condition
- **Definisi & notasi:** Notasi lokal: S={1, 2, 6, 12} divisors12.
- **Rumus & prosedur:** 1) Untuk himpunan pembagi tak kosong S yang diberikan, enumerasi pasangan x, y∈S dan hitung gcd(x, y), lcm(x, y); catat hasil di luar S sebagai saksi kegagalan ketertutupan. 2) Jika semua hasil berada di S, definisikan x∧S y=gcd(x, y), x∨S y=lcm(x, y); hukum lattice diwarisi dari lattice pembagi sehingga S sublattice dengan operasi yang sama.
- **Contoh & latihan:** {1, 2, 6, 12} tertutup gcd/lcm di divisors12.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04C; Pemakai: B33-06B, B33-06C, B33-06D, B33-06E; Orientasi: Pemeriksaan Bab pada B33-06E; Catatan: Titik verifikasi Bab: Intersection candidates containing A ialah sublattice minimum / L candidate memastikan family tidak kosong.

</details>

<details>
<summary><strong>B. Internal lattice bukan sublattice</strong></summary>

**Catatan:** Subposet yang lattice secara internal belum tentu sublattice.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Internal join singleton1, singleton2 ialah top{1, 2, 3}” pada “Internal lattice bukan sublattice”.
- **Poin bahasan:** • mengambil subset{0, a, b, 1} dalam P({1, 2, 3}), a={1}, b={2}; • internal join1 berbeda inherited{1, 2}; • menolak sublattice
- **Definisi & notasi:** Notasi lokal: S={∅, {1}, {2}, {1, 2, 3}}⊆P({1, 2, 3}).
- **Rumus & prosedur:** 1) Internal join singleton1, singleton2 ialah top{1, 2, 3}. 2) Ambient join{1, 2} tidak di S, sehingga induced-poset lattice bukan sublattice.
- **Contoh & latihan:** Internal diamond4 masih lattice dengan induced order.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04C, B33-06A; Pemakai: B33-06E; Orientasi: Pemeriksaan Bab pada B33-06E; Catatan: Titik verifikasi Bab: Intersection candidates containing A ialah sublattice minimum / L candidate memastikan family tidak kosong.

</details>

<details>
<summary><strong>C. Interval tertutup</strong></summary>

**Catatan:** Subposet yang lattice secara internal belum tentu sublattice.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk x, y interval, a lower bound pair memberi a≤x∧y, dan x∧y≤b” pada “Interval tertutup”.
- **Poin bahasan:** • untuk x, y∈[a, b], bounds a≤x∧y dan x∨y≤b; • memperoleh interval sublattice; • bottom a, top b
- **Definisi & notasi:** Notasi lokal: [a, b] interval L.
- **Rumus & prosedur:** 1) Untuk x, y interval, a lower bound pair memberi a≤x∧y, dan x∧y≤b. 2) b upper bound pair memberi x∨y≤b, dan a≤x∨y, sehingga interval closed, bottom a/top b.
- **Contoh & latihan:** [2, 12] pada divisors12 berisi2, 4, 6, 12.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04C, B33-06A; Pemakai: B33-06D; Orientasi: Pemeriksaan Bab pada B33-06E; Catatan: Titik verifikasi Bab: Intersection candidates containing A ialah sublattice minimum / L candidate memastikan family tidak kosong.

</details>

<details>
<summary><strong>D. Intersection sublattices</strong></summary>

**Catatan:** Subposet yang lattice secara internal belum tentu sublattice.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “x, y di intersection membuat operations berada setiap Si, sehingga closed” pada “Intersection sublattices”.
- **Poin bahasan:** • closure terjaga intersection nonempty; • memakai generated sublattice intersection semua containing A; • L kandidat
- **Definisi & notasi:** Notasi lokal: Family Si sublattices containing A.
- **Rumus & prosedur:** 1) Untuk S=∩i Si dan x, y∈S, periksa x∧y, x∨y∈Si bagi setiap i karena Si sublattice; akibatnya kedua hasil operasi juga berada dalam irisan S. 2) Ambil S=∩{H:H sublattice L dan A⊆H}; keluarga ini memuat L sendiri, dan irisan S memuat A serta termuat setiap calon, sehingga S adalah sublattice terkecil pembangkit A.
- **Contoh & latihan:** Empty intersection of containing family ditafsir L.
- **Batas & asumsi:** L lattice tak kosong; A⊆L tak kosong dan setiap Si adalah sublattice yang memuat A. Irisan keluarga indeks kosong ditafsirkan sebagai L.
- **Keterkaitan:** Alat: B33-04C, B33-06A, B33-06C; Pemakai: B33-06E; Orientasi: Pemeriksaan Bab pada B33-06E; Catatan: Titik verifikasi Bab: Intersection candidates containing A ialah sublattice minimum / L candidate memastikan family tidak kosong.

</details>

<details>
<summary><strong>E. Union sublattice dapat gagal</strong></summary>

**Catatan:** Subposet yang lattice secara internal belum tentu sublattice.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Masing-masing chain closed inherited∩, ∪” pada “Union sublattice dapat gagal”.
- **Poin bahasan:** • memilih dua sublattices dengan cross join di luar union; • menulis pair witness; • membedakan chain union
- **Definisi & notasi:** Notasi lokal: S={∅, {1}}, T={∅, {2}} di P({1, 2}).
- **Rumus & prosedur:** 1) Masing-masing chain closed inherited∩, ∪. 2) Cross join{1}∨{2}={1, 2} tidak di union, sehingga union gagal sublattice.
- **Contoh & latihan:** Di P({1, 2}), {∅, {1}} dan{∅, {2}} union tidak closed join.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04C, B33-06A, B33-06B, B33-06D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Sublattice dan interval; Catatan: Titik verifikasi Bab: Intersection candidates containing A ialah sublattice minimum / L candidate memastikan family tidak kosong.

</details>

</details>

<details>
<summary><strong>Bab 7: Product dan lattice maps</strong></summary>

**Catatan:** Product order menghasilkan operasi coordinatewise. Definisi Bab: L×M order per coordinate; f lattice hom bila menjaga binary∧, ∨. Batas Bab: Preserving0, 1 tambahan untuk bounded hom, bukan otomatis.

<details>
<summary><strong>A. Product bounds</strong></summary>

**Catatan:** Product order menghasilkan operasi coordinatewise.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “(a∧b, c∧d) greatest lower bound pairs karena properties tiap coordinate” pada “Product bounds”.
- **Poin bahasan:** • memeriksa componentwise meet/join memenuhi universal bounds; • memperoleh lattice; • menghitung ukuran finite
- **Definisi & notasi:** Notasi lokal: L×M coordinate order.
- **Rumus & prosedur:** 1) (a∧b, c∧d) greatest lower bound pairs karena properties tiap coordinate. 2) Join coordinatewise dual; finite carrier size∣L∣∣M∣.
- **Contoh & latihan:** Chain2×chain3 punya6 elements. Chain2×chain3 mempunyai six pairs. Meet(1, 1), (0, 2)=(0, 1), join=(1, 2). Projection pertama preserves operations tetapi fiber0 size3, sehingga bukan embedding; diagonal map chain3→chain3² injective hom.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D; Pemakai: B33-07B, B33-07C, B33-07D, B33-07E; Orientasi: Pemeriksaan Bab pada B33-07E; Catatan: Titik verifikasi Bab: f(a∨b)=1 tetapi fa∨fb=0, menolak hom / bound inequalities saja belum equalities.

</details>

<details>
<summary><strong>B. Projection hom</strong></summary>

**Catatan:** Product order menghasilkan operasi coordinatewise.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan projection ke coordinate meet/join dan dapat operations images dan memeriksa alasannya pada “Projection hom”.
- **Poin bahasan:** • menunjukkan πL, πM menjaga operasi; • projection onto; • menentukan fibers
- **Definisi & notasi:** Notasi lokal: πL:L×M→L.
- **Rumus & prosedur:** 1) Apply projection ke coordinate meet/join dan dapat operations images. 2) Setiap a punya preimage(a, m0), sehingga onto; fiber a ialah{a}×M, bukan singleton umumnya.
- **Contoh & latihan:** Projection product berbeda dari order embedding. Chain2×chain3 mempunyai six pairs. Meet(1, 1), (0, 2)=(0, 1), join=(1, 2). Projection pertama preserves operations tetapi fiber0 size3, sehingga bukan embedding; diagonal map chain3→chain3² injective hom.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-07A; Pemakai: B33-07C, B33-07E; Orientasi: Pemeriksaan Bab pada B33-07E; Catatan: Titik verifikasi Bab: f(a∨b)=1 tetapi fa∨fb=0, menolak hom / bound inequalities saja belum equalities.

</details>

<details>
<summary><strong>C. Diagonal embedding</strong></summary>

**Catatan:** Product order menghasilkan operasi coordinatewise.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Δ(a∧b)=Δa∧Δb, join serupa” pada “Diagonal embedding”.
- **Poin bahasan:** • mengirim x↦(x, x); • menjaga meet/join dan merefleksi order; • mengidentifikasi diagonal sublattice
- **Definisi & notasi:** Notasi lokal: Δ:L→L×L, x↦(x, x).
- **Rumus & prosedur:** 1) Δ(a∧b)=Δa∧Δb, join serupa. 2) Δa≤Δb iff a≤b, sehingga injective order-reflecting hom dan image diagonal sublattice.
- **Contoh & latihan:** Pada L×L, bukan semua pair di diagonal.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-07A, B33-07B; Pemakai: B33-07E; Orientasi: Pemeriksaan Bab pada B33-07E; Catatan: Titik verifikasi Bab: f(a∨b)=1 tetapi fa∨fb=0, menolak hom / bound inequalities saja belum equalities.

</details>

<details>
<summary><strong>D. Map monotone belum hom</strong></summary>

**Catatan:** Product order menghasilkan operasi coordinatewise.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Comparable pairs memiliki monotone images, sehingga f monotone” pada “Map monotone belum hom”.
- **Poin bahasan:** • memakai bounds hanya memberi f(a∧b)≤fa∧fb; • mencari strict case; • membedakan preservation
- **Definisi & notasi:** Notasi lokal: f:diamond4→chain2, f0=fa=fb=0, f1=1.
- **Rumus & prosedur:** 1) Comparable pairs memiliki monotone images, sehingga f monotone. 2) f(a∨b)=1 tetapi fa∨fb=0, menolak hom; bound inequalities saja belum equalities.
- **Contoh & latihan:** Dari diamond4 ke chain2, kirim0, a, b ke0 dan 1 ke1; join(a, b) tidak preserved.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-07A; Pemakai: B33-07E; Orientasi: Pemeriksaan Bab pada B33-07E; Catatan: Titik verifikasi Bab: f(a∨b)=1 tetapi fa∨fb=0, menolak hom / bound inequalities saja belum equalities.

</details>

<details>
<summary><strong>E. Lattice embedding</strong></summary>

**Catatan:** Product order menghasilkan operasi coordinatewise.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “fa≤fb memberi f(a∧b)=fa∧fb=fa” pada “Lattice embedding”.
- **Poin bahasan:** • hom injective merefleksi order dari meet equality; • image sublattice; • memberi criterion
- **Definisi & notasi:** Notasi lokal: f injective lattice hom.
- **Rumus & prosedur:** 1) fa≤fb memberi f(a∧b)=fa∧fb=fa. 2) Injectivity memaksa a∧b=a, sehingga a≤b; image closed operations, maka embedding.
- **Contoh & latihan:** Subspace inclusion ambient diperiksa apakah sum/intersection preserved.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-07A, B33-07B, B33-07C, B33-07D; Pemakai: B33-08A, B33-08B, B33-08C, B33-08D, B33-08E; Orientasi: Integrasi hasil dan batas Bab: Product dan lattice maps; Catatan: Titik verifikasi Bab: f(a∨b)=1 tetapi fa∨fb=0, menolak hom / bound inequalities saja belum equalities.

</details>

</details>

<details>
<summary><strong>Bab 8: Homomorphism, quotient target dan kernels</strong></summary>

**Catatan:** Kernel pair adalah congruence, berbeda dari kernel0 Boolean. Definisi Bab: f:L→M lattice hom; kerpair={(a, b):fa=fb}; image sublattice. Batas Bab: Lattice umum tidak punya scalar subtraction atau zero kernel criterion.

<details>
<summary><strong>A. Kernel pair equivalence</strong></summary>

**Catatan:** Kernel pair adalah congruence, berbeda dari kernel0 Boolean.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Equality images equivalence relation” pada “Kernel pair equivalence”.
- **Poin bahasan:** • equality image reflexive, symmetric, transitive; • compatibility karena f menjaga operations; • menyebut congruence
- **Definisi & notasi:** Notasi lokal: aθb iff fa=fb.
- **Rumus & prosedur:** 1) Equality images equivalence relation. 2) If aθa′, bθb′, f(a∧b)=fa∧fb=fa′∧fb′ dan join serupa; θ congruence.
- **Contoh & latihan:** Projection chain2×chain2→chain2 identifies horizontal fibers. Chain3→chain2 dengan 0↦0, a↦1, 1↦1 preserves min/max dan zero kernel{0}, namun a dan 1 images sama. Kernel pair{{0}, {a, 1}} mencatat kegagalan injectivity, yang tidak terlihat dari zero kernel.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-07E; Pemakai: B33-08B, B33-08C, B33-08D, B33-08E, B33-09A, B33-09B, B33-09C, B33-09D, B33-09E; Orientasi: Pemeriksaan Bab pada B33-08E; Catatan: Titik verifikasi Bab: Jadi binary hom meski f0=f1=c, tidak preserving two distinct target bounds.

</details>

<details>
<summary><strong>B. Image hom sublattice</strong></summary>

**Catatan:** Kernel pair adalah congruence, berbeda dari kernel0 Boolean.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk u=fa, v=fb, u∧v=f(a∧b) dan u∨v=f(a∨b)” pada “Image hom sublattice”.
- **Poin bahasan:** • mengambil fa, fb; • join image f(a∨b), meet image f(a∧b); • menutup image
- **Definisi & notasi:** Notasi lokal: Im f.
- **Rumus & prosedur:** 1) Untuk u=fa, v=fb, u∧v=f(a∧b) dan u∨v=f(a∨b). 2) Kedua results dalam image, sehingga image sublattice dengan inherited order.
- **Contoh & latihan:** Image mungkin tidak memuat bottom ambient bila hom bukan bounded.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-07E, B33-08A; Pemakai: B33-08C, B33-08D, B33-08E; Orientasi: Pemeriksaan Bab pada B33-08E; Catatan: Titik verifikasi Bab: Jadi binary hom meski f0=f1=c, tidak preserving two distinct target bounds.

</details>

<details>
<summary><strong>C. Bijective hom inverse</strong></summary>

**Catatan:** Kernel pair adalah congruence, berbeda dari kernel0 Boolean.

**Brief:**
- **Tujuan:** Pembaca mampu memilih a=f⁻¹u, b=f⁻¹v dan gunakan f(a∧b)=u∧v dan memeriksa alasannya pada “Bijective hom inverse”.
- **Poin bahasan:** • memakai unique preimages; • preservation dibalik; • memperoleh lattice iso
- **Definisi & notasi:** Notasi lokal: f bijective lattice hom.
- **Rumus & prosedur:** 1) Pilih a=f⁻¹u, b=f⁻¹v dan gunakan f(a∧b)=u∧v. 2) Inverse memberi f⁻¹(u∧v)=a∧b, join serupa; inverse hom.
- **Contoh & latihan:** Bijective monotone saja belum cukup. Chain3→chain2 dengan 0↦0, a↦1, 1↦1 preserves min/max dan zero kernel{0}, namun a dan 1 images sama. Kernel pair{{0}, {a, 1}} mencatat kegagalan injectivity, yang tidak terlihat dari zero kernel.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-07E, B33-08A, B33-08B; Pemakai: B33-08E; Orientasi: Pemeriksaan Bab pada B33-08E; Catatan: Titik verifikasi Bab: Jadi binary hom meski f0=f1=c, tidak preserving two distinct target bounds.

</details>

<details>
<summary><strong>D. Constant map hom</strong></summary>

**Catatan:** Kernel pair adalah congruence, berbeda dari kernel0 Boolean.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “f(x∧y)=c=c∧c dan f(x∨y)=c=c∨c” pada “Constant map hom”.
- **Poin bahasan:** • constant c menjaga binary meet/join karena idempotence; • map monotone; • tidak bounded pada nontrivial target
- **Definisi & notasi:** Notasi lokal: f(x)=c constant.
- **Rumus & prosedur:** 1) f(x∧y)=c=c∧c dan f(x∨y)=c=c∨c. 2) Jadi binary hom meski f0=f1=c, tidak preserving two distinct target bounds.
- **Contoh & latihan:** Ini membedakan lattice hom dan Boolean unital hom.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-07E, B33-08A, B33-08B; Pemakai: —; Orientasi: Pemeriksaan Bab pada B33-08E; Catatan: Titik verifikasi Bab: Jadi binary hom meski f0=f1=c, tidak preserving two distinct target bounds.

</details>

<details>
<summary><strong>E. Zero kernel tidak cukup</strong></summary>

**Catatan:** Kernel pair adalah congruence, berbeda dari kernel0 Boolean.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Monotone chain map preserves min/max, sehingga lattice hom” pada “Zero kernel tidak cukup”.
- **Poin bahasan:** • dari chain3{0<a<1} ke chain2, tetapkan f0=0, fa=f1=1; • min/max terjaga dan kernel0={0}; • map tetap tidak injective
- **Definisi & notasi:** Notasi lokal: f:C3→C2, f0=0, fa=f1=1.
- **Rumus & prosedur:** 1) Monotone chain map preserves min/max, sehingga lattice hom. 2) Zero kernel{0}, tetapi fa=f1 dengan a≠1; criterion Boolean tidak berlaku di lattice umum.
- **Contoh & latihan:** Criterion zero-kernel Boolean tidak berlaku untuk lattice hom umum.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-07E, B33-08A, B33-08B, B33-08C; Pemakai: B33-10C; Orientasi: Integrasi hasil dan batas Bab: Homomorphism, quotient target dan kernels; Catatan: Titik verifikasi Bab: Jadi binary hom meski f0=f1=c, tidak preserving two distinct target bounds.

</details>

</details>

<details>
<summary><strong>Bab 9: Congruence sebagai relation compatible</strong></summary>

**Catatan:** Equivalence relation harus compatible dengan kedua operasi. Definisi Bab: θ equivalence, aθa′ dan bθb′⇒(a∧b)θ(a′∧b′), (a∨b)θ(a′∨b′). Batas Bab: Convex classes perlu, tetapi tidak cukup sendiri untuk arbitrary lattice congruence.

<details>
<summary><strong>A. Identity dan universal congruence</strong></summary>

**Catatan:** Equivalence relation harus compatible dengan kedua operasi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Equal pairs compatible karena operations functions; all pairs compatible trivially” pada “Identity dan universal congruence”.
- **Poin bahasan:** • memeriksa dua extreme relations; • mencatat quotient L dan singleton; • tidak menganggap singleton dilarang untuk lattice
- **Definisi & notasi:** Notasi lokal: ΔL identity, ∇L universal relations.
- **Rumus & prosedur:** 1) Periksa relasi Δ={(x, x):x∈L}: jika a=b dan c=d maka a∧c=b∧d serta a∨c=b∨d; untuk relasi universal L×L, kompatibilitas berlaku karena semua pasangan diizinkan. 2) Kelas Δ adalah singleton sehingga L/Δ≅L; pada relasi universal semua elemen berada di satu kelas sehingga quotient mempunyai satu elemen dengan [x]∧[x]=[x]∨[x]=[x].
- **Contoh & latihan:** Ini bukan truncated label Extreme. Pada C3, partition{{0, a}, {1}} convex dan compatible min/max. Partition{{0, 1}, {a}} gagal:0~1 tetapi0∧a=0 tidak equivalent1∧a=a. Convexity perlu sebelum class operations dapat dipercaya.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-08A; Pemakai: B33-09B, B33-09C, B33-09D, B33-09E, B33-10A, B33-10B, B33-10C, B33-10D, B33-10E; Orientasi: Pemeriksaan Bab pada B33-09E; Catatan: Titik verifikasi Bab: Nonconvex partition{{0, 1}, {a}} C3 fails:0θ1 tetapi0∧a=0 tidakθ1∧a=a.

</details>

<details>
<summary><strong>B. Convexity classes</strong></summary>

**Catatan:** Equivalence relation harus compatible dengan kedua operasi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Compatibility join b memberi a∨b=b θc∨b=c” pada “Convexity classes”.
- **Poin bahasan:** • jika a≤b≤c dan aθc, maka b=a∨b θc∨b=c; • memakai transitivity; • memperoleh interval closure
- **Definisi & notasi:** Notasi lokal: a≤b≤c, aθc.
- **Rumus & prosedur:** 1) Compatibility join b memberi a∨b=b θc∨b=c. 2) Transitivity dengan aθc memberi aθb, sehingga class convex.
- **Contoh & latihan:** Pada chain3 kelas{0, 1} dengan middle terpisah tidak congruence.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-08A, B33-09A; Pemakai: B33-09C, B33-09D, B33-09E; Orientasi: Pemeriksaan Bab pada B33-09E; Catatan: Titik verifikasi Bab: Nonconvex partition{{0, 1}, {a}} C3 fails:0θ1 tetapi0∧a=0 tidakθ1∧a=a.

</details>

<details>
<summary><strong>C. Intersection congruences</strong></summary>

**Catatan:** Equivalence relation harus compatible dengan kedua operasi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Intersection equivalence relations tetap equivalence” pada “Intersection congruences”.
- **Poin bahasan:** • equivalence dan compatibility terjaga intersection; • generated congruence intersection containing pairs; • candidate universal
- **Definisi & notasi:** Notasi lokal: Family θi congruences.
- **Rumus & prosedur:** 1) Intersection equivalence relations tetap equivalence. 2) Compatibility berlaku di setiap θi, jadi intersection congruence; generated pairs gunakan intersection containing candidates, universal candidate ada.
- **Contoh & latihan:** Tidak memakai union relations sebagai join langsung.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-08A, B33-09A, B33-09B; Pemakai: B33-09E; Orientasi: Pemeriksaan Bab pada B33-09E; Catatan: Titik verifikasi Bab: Nonconvex partition{{0, 1}, {a}} C3 fails:0θ1 tetapi0∧a=0 tidakθ1∧a=a.

</details>

<details>
<summary><strong>D. Chain interval partition</strong></summary>

**Catatan:** Equivalence relation harus compatible dengan kedua operasi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jika x≤y, min/max images blocks mengikuti block order, independent representatives” pada “Chain interval partition”.
- **Poin bahasan:** • membuktikan partition chain finite ke convex blocks compatible min/max; • menghasilkan quotient chain; • memberi nonconvex failure
- **Definisi & notasi:** Notasi lokal: Finite chain partition convex blocks.
- **Rumus & prosedur:** 1) Jika x≤y, min/max images blocks mengikuti block order, independent representatives. 2) Nonconvex partition{{0, 1}, {a}} C3 fails:0θ1 tetapi0∧a=0 tidakθ1∧a=a.
- **Contoh & latihan:** Chain3 punya empat congruences. Pada C3, partition{{0, a}, {1}} convex dan compatible min/max. Partition{{0, 1}, {a}} gagal:0~1 tetapi0∧a=0 tidak equivalent1∧a=a. Convexity perlu sebelum class operations dapat dipercaya.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-08A, B33-09A, B33-09B; Pemakai: B33-22C; Orientasi: Pemeriksaan Bab pada B33-09E; Catatan: Titik verifikasi Bab: Nonconvex partition{{0, 1}, {a}} C3 fails:0θ1 tetapi0∧a=0 tidakθ1∧a=a.

</details>

<details>
<summary><strong>E. Congruence product example</strong></summary>

**Catatan:** Equivalence relation harus compatible dengan kedua operasi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Equality first coordinate equivalence” pada “Congruence product example”.
- **Poin bahasan:** • memakai same first coordinate pada L×M; • compatibility coordinatewise; • menghubungkan projection kernel
- **Definisi & notasi:** Notasi lokal: θ pada L×M same first coordinate.
- **Rumus & prosedur:** 1) Equality first coordinate equivalence. 2) Operations first-coordinate only depend first inputs, sehingga θ congruence dan projection kernel pair.
- **Contoh & latihan:** Classes semua{a}×M. Pada C3, partition{{0, a}, {1}} convex dan compatible min/max. Partition{{0, 1}, {a}} gagal:0~1 tetapi0∧a=0 tidak equivalent1∧a=a. Convexity perlu sebelum class operations dapat dipercaya.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-08A, B33-09A, B33-09B, B33-09C; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Congruence sebagai relation compatible; Catatan: Titik verifikasi Bab: Nonconvex partition{{0, 1}, {a}} C3 fails:0θ1 tetapi0∧a=0 tidakθ1∧a=a.

</details>

</details>

<details>
<summary><strong>Bab 10: Quotient lattice dan first iso</strong></summary>

**Catatan:** Order quotient didefinisikan operasi, bukan membandingkan sembarang wakil. Definisi Bab: L/θ classes, [a]∧[b]=[a∧b], [a]∨[b]=[a∨b]; order[A]≤[B] iff[A]∧[B]=[A]. Batas Bab: Representativewise order sembarang tidak well-defined.

<details>
<summary><strong>A. Well-defined operations classes</strong></summary>

**Catatan:** Order quotient didefinisikan operasi, bukan membandingkan sembarang wakil.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Bila aθa′ dan bθb′, compatibility memberi [a∧b]=[a′∧b′] dan join analogous” pada “Well-defined operations classes”.
- **Poin bahasan:** • memakai congruence compatibility; • menunjukkan hasil independent dua wakil; • menurunkan laws lattice
- **Definisi & notasi:** Notasi lokal: [a]θ operasi.
- **Rumus & prosedur:** 1) Bila aθa′ dan bθb′, compatibility memberi [a∧b]=[a′∧b′] dan join analogous. 2) Identities lattice descend classwise, sehingga quotient well-defined lattice.
- **Contoh & latihan:** Equality class membutuhkan θ, bukan equality representative.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-09A; Pemakai: B33-10B, B33-10C, B33-10D, B33-10E; Orientasi: Pemeriksaan Bab pada B33-10E; Catatan: Titik verifikasi Bab: Jika q0=q1, maka setiap qa di antara same bounds, sehingga seluruh quotient singleton dan θ universal.

</details>

<details>
<summary><strong>B. Order quotient</strong></summary>

**Catatan:** Order quotient didefinisikan operasi, bukan membandingkan sembarang wakil.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Lattice-to-order theorem memberi quotient partial order” pada “Order quotient”.
- **Poin bahasan:** • menggunakan algebra-to-order theorem; • membuktikan projection monotone; • tidak mensyaratkan semua wakil comparable
- **Definisi & notasi:** Notasi lokal: [A]≤[B] iff[A]∧[B]=[A].
- **Rumus & prosedur:** 1) Lattice-to-order theorem memberi quotient partial order. 2) Jika a≤b, maka q(a)∧q(b)=q(a), jadi projection monotone; tidak menguji arbitrary representatives.
- **Contoh & latihan:** Chain3 collapses bottom interval memberi chain2. Quotient C3 oleh collapse0~a menghasilkan classes A={0, a}, B={1}, dengan A∧B=A, A∨B=B. Projection monotone dan onto. Memilih representatives1 dan a menunjukkan mengapa order quotient bukan arbitrary representative comparison.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-09A, B33-10A; Pemakai: B33-10C, B33-10D, B33-10E; Orientasi: Pemeriksaan Bab pada B33-10E; Catatan: Titik verifikasi Bab: Jika q0=q1, maka setiap qa di antara same bounds, sehingga seluruh quotient singleton dan θ universal.

</details>

<details>
<summary><strong>C. First isomorphism lattice</strong></summary>

**Catatan:** Order quotient didefinisikan operasi, bukan membandingkan sembarang wakil.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan f̄([a])=fa; kernelpair definition memberi well-defined/injective dan memeriksa alasannya pada “First isomorphism lattice”.
- **Poin bahasan:** • mendefinisikan [a]↦fa; • kernelpair membuat injective; • onto image; • menjaga dua operations
- **Definisi & notasi:** Notasi lokal: f̄:L/kerpair f→Im f.
- **Rumus & prosedur:** 1) Set f̄([a])=fa; kernelpair definition memberi well-defined/injective. 2) Onto image dan hom dari class operations, sehingga first isomorphism.
- **Contoh & latihan:** Product projection quotient isomorphic first factor. Quotient C3 oleh collapse0~a menghasilkan classes A={0, a}, B={1}, dengan A∧B=A, A∨B=B. Projection monotone dan onto. Memilih representatives1 dan a menunjukkan mengapa order quotient bukan arbitrary representative comparison.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-08E, B33-09A, B33-10A, B33-10B; Pemakai: B33-10E; Orientasi: Pemeriksaan Bab pada B33-10E; Catatan: Titik verifikasi Bab: Jika q0=q1, maka setiap qa di antara same bounds, sehingga seluruh quotient singleton dan θ universal.

</details>

<details>
<summary><strong>D. Bounded quotient</strong></summary>

**Catatan:** Order quotient didefinisikan operasi, bukan membandingkan sembarang wakil.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “q0∧qa=q0 dan q1∨qa=q1, sehingga bounds images” pada “Bounded quotient”.
- **Poin bahasan:** • bila L bounded, projection0 dan 1 jadi bounds; • constants boleh collapse hanya universal congruence; • menetapkan singleton case
- **Definisi & notasi:** Notasi lokal: L bounded, q:L→L/θ.
- **Rumus & prosedur:** 1) q0∧qa=q0 dan q1∨qa=q1, sehingga bounds images. 2) Jika q0=q1, maka setiap qa di antara same bounds, sehingga seluruh quotient singleton dan θ universal.
- **Contoh & latihan:** Tidak mengimpor ideal-difference relation Boolean tanpa hypotheses.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-09A, B33-10A, B33-10B; Pemakai: B33-10E; Orientasi: Pemeriksaan Bab pada B33-10E; Catatan: Titik verifikasi Bab: Jika q0=q1, maka setiap qa di antara same bounds, sehingga seluruh quotient singleton dan θ universal.

</details>

<details>
<summary><strong>E. Congruence lifting</strong></summary>

**Catatan:** Order quotient didefinisikan operasi, bukan membandingkan sembarang wakil.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Relation[a]θ~[b]θ iff aφb independent representatives karena θ⊆φ” pada “Congruence lifting”.
- **Poin bahasan:** • menarik congruence quotient ke L melalui projection; • memperoleh congruences containing θ; • inverse via classes
- **Definisi & notasi:** Notasi lokal: θ⊆φ congruences L.
- **Rumus & prosedur:** 1) Relation[a]θ~[b]θ iff aφb independent representatives karena θ⊆φ. 2) Pullback congruence quotient melalui q mengembalikan φ; inverse construction memberi correspondence.
- **Contoh & latihan:** Ini interval correspondence, bukan subgroup theorem. Quotient C3 oleh collapse0~a menghasilkan classes A={0, a}, B={1}, dengan A∧B=A, A∨B=B. Projection monotone dan onto. Memilih representatives1 dan a menunjukkan mengapa order quotient bukan arbitrary representative comparison.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04D, B33-09A, B33-10A, B33-10B, B33-10C, B33-10D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Quotient lattice dan first iso; Catatan: Titik verifikasi Bab: Jika q0=q1, maka setiap qa di antara same bounds, sehingga seluruh quotient singleton dan θ universal.

</details>

</details>

<details>
<summary><strong>Bab 11: Bounded, atoms dan complements</strong></summary>

**Catatan:** Complement tidak tunggal tanpa distributivity. Definisi Bab: Bounded L memiliki0, 1; b complement a bila a∧b=0 dan a∨b=1; atom minimal nonzero. Batas Bab: Kisi Boolean equivalence dan ring structure tetap Buku32.

<details>
<summary><strong>A. Finite lattice bounded</strong></summary>

**Catatan:** Complement tidak tunggal tanpa distributivity.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Iterated join seluruh elements ialah upper bound semua, jadi greatest1” pada “Finite lattice bounded”.
- **Poin bahasan:** • join seluruh elements menjadi 1, meet menjadi 0; • memakai finite nonempty L; • menjelaskan empty join convention
- **Definisi & notasi:** Notasi lokal: Finite nonempty L.
- **Rumus & prosedur:** 1) Iterated join seluruh elements ialah upper bound semua, jadi greatest1. 2) Iterated meet memberi least0; empty join/meet kemudian0/1, bukan assume sejak awal.
- **Contoh & latihan:** Infinite Z lattice tidak bounded. Di chain3, middle a tidak punya complement:meet(a, x)=0 memaksa x=0, tetapi join(a, 0)=a≠1. Di M3, atom a punya dua complements b, c. Bound endpoints tetap unique complements1 dan 0.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03A; Pemakai: B33-11B, B33-11C, B33-11D, B33-11E, B33-18A, B33-18B, B33-18C, B33-18D, B33-18E; Orientasi: Pemeriksaan Bab pada B33-11E; Catatan: Titik verifikasi Bab: Lalu a∨0=a≠1, sehingga a tidak punya complement.

</details>

<details>
<summary><strong>B. Atom dan coatom</strong></summary>

**Catatan:** Complement tidak tunggal tanpa distributivity.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Atom satisfies p>0 tanpa x strictly0<x<p” pada “Atom dan coatom”.
- **Poin bahasan:** • mendefinisikan minimal di atas0 dan maximal di bawah1; • membedakan dengan arbitrary join-irreducible; • membaca diagram
- **Definisi & notasi:** Notasi lokal: Atom p, coatom q.
- **Rumus & prosedur:** 1) Atom satisfies p>0 tanpa x strictly0<x<p. 2) Reverse order criterion untuk coatom q<1; chain4 mempunyai join-irreducibles yang bukan atoms, sehingga notions berbeda.
- **Contoh & latihan:** Chain3 middle sekaligus atom dan coatom. Di chain3, middle a tidak punya complement:meet(a, x)=0 memaksa x=0, tetapi join(a, 0)=a≠1. Di M3, atom a punya dua complements b, c. Bound endpoints tetap unique complements1 dan 0.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03A, B33-11A; Pemakai: B33-11D, B33-11E; Orientasi: Pemeriksaan Bab pada B33-11E; Catatan: Titik verifikasi Bab: Lalu a∨0=a≠1, sehingga a tidak punya complement.

</details>

<details>
<summary><strong>C. Complement endpoints</strong></summary>

**Catatan:** Complement tidak tunggal tanpa distributivity.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Equation0∨b=1 memaksa b=1” pada “Complement endpoints”.
- **Poin bahasan:** • menunjukkan complement0 hanya 1 dan complement1 hanya 0; • memakai equations; • tidak mengekstrapolasi uniqueness umum
- **Definisi & notasi:** Notasi lokal: b complement0.
- **Rumus & prosedur:** 1) Equation0∨b=1 memaksa b=1. 2) Untuk complement1, equation1∧b=0 memaksa b=0; endpoints unique tanpa distributivity.
- **Contoh & latihan:** Atom M3 punya dua complements. Di chain3, middle a tidak punya complement:meet(a, x)=0 memaksa x=0, tetapi join(a, 0)=a≠1. Di M3, atom a punya dua complements b, c. Bound endpoints tetap unique complements1 dan 0.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03A, B33-11A; Pemakai: B33-11D, B33-11E, B33-14A, B33-14B, B33-14C, B33-14D, B33-14E, B33-14F; Orientasi: Pemeriksaan Bab pada B33-11E; Catatan: Titik verifikasi Bab: Lalu a∨0=a≠1, sehingga a tidak punya complement.

</details>

<details>
<summary><strong>D. Chain3 tidak complemented</strong></summary>

**Catatan:** Ketidakadaan complement elemen interior tidak menolak bahwa 0 dan 1 saling complement.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan bounded distributive lattice belum tentu complemented melalui eliminasi seluruh kandidat contoh finite.
- **Poin bahasan:** • menguji candidates0, a, 1 untuk complement a; • meet0 memaksa candidate0; • join tetap a
- **Definisi & notasi:** Complement x dari a pada lattice berbatas harus memenuhi a∧x=0, a∨x=1. Pada chain dengan elemen interior, temu nol memaksa x=0 tetapi join dengan 0 tetap a<1. Notasi lokal: C3={0<a<1}.
- **Rumus & prosedur:** 1) a∧b=0 memaksa b=0 karena min operation. 2) Lalu a∨0=a≠1, sehingga a tidak punya complement.
- **Contoh & latihan:** Contoh: Pada chain 0<a<1, kandidat complement middle a hanya 0, a, 1; ketiganya gagal memenuhi temu 0 sekaligus join 1. Latihan: Tuliskan pasangan nilai (a∧x, a∨x) untuk ketiga kandidat dan bandingkan dengan complement endpoints.
- **Batas & asumsi:** Chain3 nontrivial dengan a interior; contoh menolak existence complement, bukan hukum distributive chain.
- **Keterkaitan:** Alat: B33-03A, B33-11A, B33-11B, B33-11C; Pemakai: B33-11E; Orientasi: Penggunaan hasil: Membuktikan bounded distributive lattice belum tentu complemented melalui eliminasi seluruh kandidat contoh finite. Selanjutnya, tuliskan pasangan nilai (a∧x, a∨x) untuk ketiga kandidat dan bandingkan dengan complement endpoints; Catatan: Ketidakadaan complement elemen interior tidak menolak bahwa 0 dan 1 saling complement.

</details>

<details>
<summary><strong>E. Relative complements</strong></summary>

**Catatan:** Complement tidak tunggal tanpa distributivity.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Relative complement y perlu x∧y=a, x∨y=b” pada “Relative complements”.
- **Poin bahasan:** • pada interval[a, b], memerlukan meet=a dan join=b; • membedakan global complement; • memberi contoh interval chain
- **Definisi & notasi:** Notasi lokal: Interval[a, b], x∈[a, b].
- **Rumus & prosedur:** 1) Relative complement y perlu x∧y=a, x∨y=b. 2) Pada chain[a, b] dengan a<x<b, meet condition memaksa y=a dan join gagal; global0, 1 tidak dipakai mengganti interval bounds.
- **Contoh & latihan:** Pada Boolean lattice interval complemented melalui Buku32, tanpa bukti ulang equivalence.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03A, B33-11A, B33-11B, B33-11C, B33-11D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Bounded, atoms dan complements; Catatan: Titik verifikasi Bab: Lalu a∨0=a≠1, sehingga a tidak punya complement.

</details>

</details>

<details>
<summary><strong>Bab 12: Distributivity dan pemisahan sifat</strong></summary>

**Catatan:** Satu identity distributive mengimplikasikan dualnya melalui lattice laws. Definisi Bab: D:a∧(b∨c)=(a∧b)∨(a∧c); dual join over meet. Batas Bab: Tidak mengasumsikan semua modular lattices distributive.

<details>
<summary><strong>A. Inequality universal</strong></summary>

**Catatan:** Satu identity distributive mengimplikasikan dualnya melalui lattice laws.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Tiap term≤a dan≤b∨c” pada “Inequality universal”.
- **Poin bahasan:** • menunjukkan (a∧b)∨(a∧c)≤a∧(b∨c) dari monotonicity; • equality tambahan distributivity; • witness strict mematahkan D
- **Definisi & notasi:** Notasi lokal: r=(a∧b)∨(a∧c).
- **Rumus & prosedur:** 1) Tiap term≤a dan≤b∨c. 2) Karena join juga lower bound a, b∨c, r≤a∧(b∨c); reverse inequality tambahan distributivity.
- **Contoh & latihan:** M3 dengan distinct atoms memberi 0<a. Pada M3, a∧(b∨c)=a tetapi(a∧b)∨(a∧c)=0, strict universal inequality. Pada chain3, pair b≤c menjadikan kedua distributive expressions min(a, c), sehingga identity valid untuk semua triples.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E; Pemakai: B33-12B, B33-12C, B33-12D, B33-12E, B33-16A, B33-16B, B33-16C, B33-16D, B33-16E; Orientasi: Pemeriksaan Bab pada B33-12E; Catatan: Titik verifikasi Bab: Homomorphic image satisfies identity dengan choosing preimages setiap triple / surjectivity hanya ke image.

</details>

<details>
<summary><strong>B. Dual distributivity proof</strong></summary>

**Catatan:** Satu identity distributive mengimplikasikan dualnya melalui lattice laws.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan (a∨b)∧(a∨c)=((a∨b)∧a)∨((a∨b)∧c) dan memeriksa alasannya pada “Dual distributivity proof”.
- **Poin bahasan:** • mengembangkan(a∨b)∧(a∨c) menggunakan D dua kali; • absorption mereduksi ke a∨(b∧c); • membuktikan converse via duality
- **Definisi & notasi:** Notasi lokal: Assume meet distributes over join.
- **Rumus & prosedur:** 1) Expand (a∨b)∧(a∨c)=((a∨b)∧a)∨((a∨b)∧c). 2) Absorption dan expansion kedua memberi a∨(b∧c); opposite proof memberi converse dual identity.
- **Contoh & latihan:** Tidak mengutip duality saja tanpa proof satu implication.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E, B33-12A; Pemakai: B33-12C, B33-12D, B33-12E, B33-13A, B33-13B, B33-13C, B33-13D, B33-13E; Orientasi: Pemeriksaan Bab pada B33-12E; Catatan: Titik verifikasi Bab: Homomorphic image satisfies identity dengan choosing preimages setiap triple / surjectivity hanya ke image.

</details>

<details>
<summary><strong>C. Chains distributive</strong></summary>

**Catatan:** Satu identity distributive mengimplikasikan dualnya melalui lattice laws.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “b∨c=c dan a∧b≤a∧c” pada “Chains distributive”.
- **Poin bahasan:** • mengurutkan b≤c atau c≤b; • mengevaluasi min/max; • memperoleh D
- **Definisi & notasi:** Notasi lokal: Chain, b≤c case.
- **Rumus & prosedur:** 1) b∨c=c dan a∧b≤a∧c. 2) Maka (a∧b)∨(a∧c)=a∧c=left; case c≤b symmetric, sehingga distributive.
- **Contoh & latihan:** Chain3 distributive tetapi bukan complemented. Pada M3, a∧(b∨c)=a tetapi(a∧b)∨(a∧c)=0, strict universal inequality. Pada chain3, pair b≤c menjadikan kedua distributive expressions min(a, c), sehingga identity valid untuk semua triples.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E, B33-12A, B33-12B; Pemakai: B33-12D; Orientasi: Pemeriksaan Bab pada B33-12E; Catatan: Titik verifikasi Bab: Homomorphic image satisfies identity dengan choosing preimages setiap triple / surjectivity hanya ke image.

</details>

<details>
<summary><strong>D. Products dan sublattices distributive</strong></summary>

**Catatan:** Satu identity distributive mengimplikasikan dualnya melalui lattice laws.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Closed sublattice inherits identity, product identity berlaku coordinatewise” pada “Products dan sublattices distributive”.
- **Poin bahasan:** • identity turun restriction dan berlaku per coordinate; • homomorphic images juga; • menyebut surjectivity image
- **Definisi & notasi:** Notasi lokal: Distributive L.
- **Rumus & prosedur:** 1) Substitusikan x, y, z pada sublattice tertutup untuk memperoleh x∧(y∨z)=(x∧y)∨(x∧z) dari L; pada produk, periksa identitas itu pada setiap koordinat secara terpisah. 2) Untuk homomorfisme f:L→M, pilih prabayang x, y, z bagi setiap tiga anggota im f; terapkan f pada identitas distributif agar identitas yang sama berlaku di citra, tanpa menganggap f onto M.
- **Contoh & latihan:** Distributors lattice N via prime exponents product chains.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E, B33-12A, B33-12B, B33-12C; Pemakai: B33-22A; Orientasi: Pemeriksaan Bab pada B33-12E; Catatan: Titik verifikasi Bab: Homomorphic image satisfies identity dengan choosing preimages setiap triple / surjectivity hanya ke image.

</details>

<details>
<summary><strong>E. Unique complement dalam distributive</strong></summary>

**Catatan:** Satu identity distributive mengimplikasikan dualnya melalui lattice laws.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan bahwa dua complements suatu elemen pada lattice bounded distributive harus sama, tanpa mengasumsikan existence complement bagi setiap elemen.
- **Poin bahasan:** • merujuk proof Buku32, b=b∧c=c; • memakai hanya bounded distributive hypotheses; • menolak converse unique existence sebagai automatic
- **Definisi & notasi:** Notasi lokal: b, c complements a di distributive L.
- **Rumus & prosedur:** 1) b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c. 2) Swap memberi c=b∧c, sehingga unique bila exists; tidak menyimpulkan every element complemented.
- **Contoh & latihan:** Tidak membuka Boolean algebra↔lattice proof kedua. Pada M3, a∧(b∨c)=a tetapi(a∧b)∨(a∧c)=0, strict universal inequality. Pada chain3, pair b≤c menjadikan kedua distributive expressions min(a, c), sehingga identity valid untuk semua triples.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B32-03A, B33-04E, B33-12A, B33-12B; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Distributivity dan pemisahan sifat; Catatan: Titik verifikasi Bab: Homomorphic image satisfies identity dengan choosing preimages setiap triple / surjectivity hanya ke image.

</details>

</details>

<details>
<summary><strong>Bab 13: Modular law dan subspace lattice</strong></summary>

**Catatan:** Modular law hanya untuk a≤c, lebih lemah daripada distributivity. Definisi Bab: a≤c⇒a∨(b∧c)=(a∨b)∧c; subspaces meet intersection, join sum. Batas Bab: Tidak membangun projective geometry atau dimension theory umum.

<details>
<summary><strong>A. Distributive implies modular</strong></summary>

**Catatan:** Modular law hanya untuk a≤c, lebih lemah daripada distributivity.

**Brief:**
- **Tujuan:** Pembaca mampu mendistribusikan (a∨b)∧c=(a∧c)∨(b∧c) dan memeriksa alasannya pada “Distributive implies modular”.
- **Poin bahasan:** • memakai dual D dan a≤c; • mengganti a∧c=a; • memperoleh modular law
- **Definisi & notasi:** Notasi lokal: a≤c di distributive L.
- **Rumus & prosedur:** 1) Distribute (a∨b)∧c=(a∧c)∨(b∧c). 2) a∧c=a, sehingga modular equality a∨(b∧c).
- **Contoh & latihan:** Semua chains modular. Dalam Q², ambil A=span e1, B=span e2, C=A, memenuhi A⊆C. Maka (A+B)∩C=A=A+(B∩C). Untuk three distinct lines U, V, W, distributivity fails U∩(V+W)=U sedangkan intersections sum0.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-12B; Pemakai: B33-13B, B33-13C, B33-13D, B33-13E, B33-14A, B33-14B, B33-14C, B33-14D, B33-14E, B33-14F; Orientasi: Pemeriksaan Bab pada B33-13E; Catatan: Titik verifikasi Bab: U∩V=U∩W=0, sehingga sum intersections0≠U / subspace lattice nonD.

</details>

<details>
<summary><strong>B. Satu inequality modular umum</strong></summary>

**Catatan:** Witness strict pada N5 tidak menolak inequality universal, tetapi menolak equality modular.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan arah inequality modular yang selalu sah dan menunjukkan strictness tidak membantah hukum lattice.
- **Poin bahasan:** • memakai a≤c; • lhs≤c dan lhs≤a∨b; • memperoleh lhs≤rhs; • missing inequality adalah isi modularity
- **Definisi & notasi:** Inequality modular universal menyatakan a∨(d∧c)≤(a∨d)∧c bila a≤c. Kedua komponen di kiri berada di bawah c dan di bawah a∨d, sehingga joinnya di bawah temu kedua batas. Notasi lokal: r=a∨(b∧c), a≤c.
- **Rumus & prosedur:** 1) a dan b∧c≤c, sehingga r≤c. 2) Kedua terms≤a∨b, jadi r≤(a∨b)∧c; missing opposite inequality adalah isi modularity.
- **Contoh & latihan:** Contoh: Pada N5 dengan 0<a<b<1 dan c incomparable a, b, inequality modular memberi a∨(c∧b)=a<b=(a∨c)∧b, sehingga inequality universal dapat ketat. Latihan: Buktikan a∨(d∧b)≤(a∨d)∧b untuk setiap a≤b dengan memeriksa dua sifat batas atas-kiri.
- **Batas & asumsi:** L arbitrary lattice dengan a≤c; equality tambahan adalah modularity, bukan aksioma lattice umum.
- **Keterkaitan:** Alat: B33-12B, B33-13A; Pemakai: B33-13C, B33-13E; Orientasi: Penggunaan hasil: Membuktikan arah inequality modular yang selalu sah dan menunjukkan strictness tidak membantah hukum lattice. Selanjutnya, buktikan a∨(d∧b)≤(a∨d)∧b untuk setiap a≤b dengan memeriksa dua sifat batas atas-kiri; Catatan: Witness strict pada N5 tidak menolak inequality universal, tetapi menolak equality modular.

</details>

<details>
<summary><strong>C. Modularity subspaces</strong></summary>

**Catatan:** Modular law hanya untuk a≤c, lebih lemah daripada distributivity.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “A+(B∩C) contained(A+B)∩C langsung” pada “Modularity subspaces”.
- **Poin bahasan:** • ambil u∈(A+B)∩C, u=a+b, A⊆C; • maka b=u−a∈B∩C; • memperoleh equality
- **Definisi & notasi:** Notasi lokal: Subspaces A⊆C.
- **Rumus & prosedur:** 1) A+(B∩C) contained(A+B)∩C langsung. 2) v=a+b dalam right side memberi b=v−a∈B∩C, sehingga reverse inclusion.
- **Contoh & latihan:** Dua inclusions memberi proof, bukan dimension check saja.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03D, B33-12B, B33-13A, B33-13B; Pemakai: B33-13D; Orientasi: Pemeriksaan Bab pada B33-13E; Catatan: Titik verifikasi Bab: U∩V=U∩W=0, sehingga sum intersections0≠U / subspace lattice nonD.

</details>

<details>
<summary><strong>D. Non-distributive subspaces</strong></summary>

**Catatan:** Modular law hanya untuk a≤c, lebih lemah daripada distributivity.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “V+W=Q² sehingga U∩(V+W)=U” pada “Non-distributive subspaces”.
- **Poin bahasan:** • ambil tiga distinct lines di Q²; • satu line∩sum dua lainnya=line; • sum intersections=0
- **Definisi & notasi:** Notasi lokal: Three distinct lines U, V, W⊂Q².
- **Rumus & prosedur:** 1) V+W=Q² sehingga U∩(V+W)=U. 2) U∩V=U∩W=0, sehingga sum intersections0≠U; subspace lattice nonD.
- **Contoh & latihan:** Lattice subspaces modular tetapi bukan distributive. Dalam Q², ambil A=span e1, B=span e2, C=A, memenuhi A⊆C. Maka (A+B)∩C=A=A+(B∩C). Untuk three distinct lines U, V, W, distributivity fails U∩(V+W)=U sedangkan intersections sum0.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-12B, B33-13A, B33-13C; Pemakai: —; Orientasi: Pemeriksaan Bab pada B33-13E; Catatan: Titik verifikasi Bab: U∩V=U∩W=0, sehingga sum intersections0≠U / subspace lattice nonD.

</details>

<details>
<summary><strong>E. Modular law dual</strong></summary>

**Catatan:** Modular law hanya untuk a≤c, lebih lemah daripada distributivity.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Reverse order hypothesis menjadi x≥z dan operations exchanged:x∧(y∨z)=(x∧y)∨z” pada “Modular law dual”.
- **Poin bahasan:** • menyusun equivalent b≤c version dari reverse order; • memeriksa substitution variables; • menjelaskan modularity self-dual
- **Definisi & notasi:** Notasi lokal: Modular law in L^op.
- **Rumus & prosedur:** 1) Reverse order hypothesis menjadi x≥z dan operations exchanged:x∧(y∨z)=(x∧y)∨z. 2) Rename x=c, z=a dan commute sides untuk original a≤c identity; modularity self-dual.
- **Contoh & latihan:** Tidak memberi structural theorem semua modular lattices.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-12B, B33-13A, B33-13B; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Modular law dan subspace lattice; Catatan: Titik verifikasi Bab: U∩V=U∩W=0, sehingga sum intersections0≠U / subspace lattice nonD.

</details>

</details>

<details>
<summary><strong>Bab 14: M3 dan N5 sebagai sertifikat</strong></summary>

**Catatan:** Tabel order eksplisit mencegah diagram salah label. Definisi Bab: M3={0, a, b, c, 1} tiga incomparable atoms; N5 chain0<a<b<1 dan 0<c<1. Batas Bab: Tidak mengklaim membuktikan forbidden-sublattice characterization umum.

<details>
<summary><strong>A. Meet join M3</strong></summary>

**Catatan:** Tabel order eksplisit mencegah diagram salah label.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Comparable pairs meet=min/join=max” pada “Meet join M3”.
- **Poin bahasan:** • atoms berbeda meet0 join1; • endpoints bekerja seperti bounds; • membangun semua pairs
- **Definisi & notasi:** Notasi lokal: M3={0, a, b, c, 1}, atoms a, b, c.
- **Rumus & prosedur:** 1) Comparable pairs meet=min/join=max. 2) Distinct atoms have sole common lower0 dan sole common upper1, sehingga table complete.
- **Contoh & latihan:** M3 lima elements, bukan chain3. Pada M3 distinct atoms always meet0/join1, sehingga semua complemented dan modular via comparable-case split. Pada N5, 0<a<b<1, c incomparable chain, modular lhs a∨(c∧b)=a tetapi rhs b. Labels tidak dipertukarkan.
- **Batas & asumsi:** M3: a, b, c three incomparable atoms; tidak memakai chain N5.
- **Keterkaitan:** Alat: B33-11C, B33-13A; Pemakai: B33-14B, B33-14C, B33-14F; Orientasi: Pemeriksaan Bab pada B33-14F; Catatan: Titik verifikasi Bab: Compute(a∨c)∧b=1∧b=b≠a, sehingga nonmodular dan karenanya nonD.

</details>

<details>
<summary><strong>B. M3 complemented non-distributive</strong></summary>

**Catatan:** Tabel order eksplisit mencegah diagram salah label.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “a∧b=a∧c=0 dan a∨b=a∨c=1, memberi two complements” pada “M3 complemented non-distributive”.
- **Poin bahasan:** • a punya complements b, c; • menghitung a∧(b∨c)=a sedangkan rhs0; • memberi witness
- **Definisi & notasi:** Notasi lokal: M3 three atoms.
- **Rumus & prosedur:** 1) a∧b=a∧c=0 dan a∨b=a∨c=1, memberi two complements. 2) a∧(b∨c)=a sementara(a∧b)∨(a∧c)=0, menolak distributivity.
- **Contoh & latihan:** Semua elements M3 complemented. Pada M3 distinct atoms always meet0/join1, sehingga semua complemented dan modular via comparable-case split. Pada N5, 0<a<b<1, c incomparable chain, modular lhs a∨(c∧b)=a tetapi rhs b. Labels tidak dipertukarkan.
- **Batas & asumsi:** Hanya M3 di unit ini; semua atoms pairwise incomparable.
- **Keterkaitan:** Alat: B32-03E, B33-11C, B33-13A, B33-14A; Pemakai: B33-14C, B33-14F; Orientasi: Pemeriksaan Bab pada B33-14F; Catatan: Titik verifikasi Bab: Compute(a∨c)∧b=1∧b=b≠a, sehingga nonmodular dan karenanya nonD.

</details>

<details>
<summary><strong>C. M3 modular</strong></summary>

**Catatan:** Tabel order eksplisit mencegah diagram salah label.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jika x=0, identity becomes y∧z=y∧z; jika z=1, becomes x∨y=x∨y” pada “M3 modular”.
- **Poin bahasan:** • untuk x≤z, kasus x=0, z=1 atau x=z mencakup semua comparable pairs; • masing-masing identity langsung; • memperoleh modular
- **Definisi & notasi:** Notasi lokal: M3 comparable x≤z.
- **Rumus & prosedur:** 1) Jika x=0, identity becomes y∧z=y∧z; jika z=1, becomes x∨y=x∨y. 2) Sisa comparable pair x=z, maka absorption membuat kedua sides x; seluruh cases modular.
- **Contoh & latihan:** Positive check semua pairs/triples tidak diganti satu witness.
- **Batas & asumsi:** M3 dengan bounds0, 1 dan three atoms; modularity diuji tanpa assume distributivity.
- **Keterkaitan:** Alat: B33-11C, B33-13A, B33-14A, B33-14B; Pemakai: B33-14F, B33-22A, B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: Pemeriksaan Bab pada B33-14F; Catatan: Titik verifikasi Bab: Compute(a∨c)∧b=1∧b=b≠a, sehingga nonmodular dan karenanya nonD.

</details>

<details>
<summary><strong>D. Tabel N5</strong></summary>

**Catatan:** Tabel order eksplisit mencegah diagram salah label.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Comparable chain pairs pakai min/max” pada “Tabel N5”.
- **Poin bahasan:** • menulis c∧a=c∧b=0, c∨a=c∨b=1; • operations chain biasa; • memastikan lattice
- **Definisi & notasi:** Notasi lokal: N5 chain0<a<b<1 dan 0<c<1.
- **Rumus & prosedur:** 1) Comparable chain pairs pakai min/max. 2) Cross pairs c, a dan c, b punya meet0/join1, sehingga seluruh table lattice terisi.
- **Contoh & latihan:** a<b strict diperlukan untuk pentagon. Pada M3 distinct atoms always meet0/join1, sehingga semua complemented dan modular via comparable-case split. Pada N5, 0<a<b<1, c incomparable chain, modular lhs a∨(c∧b)=a tetapi rhs b. Labels tidak dipertukarkan.
- **Batas & asumsi:** N5: c incomparable dengan a, b; M3 tidak digunakan sebagai definisi lokal.
- **Keterkaitan:** Alat: B33-11C, B33-13A; Pemakai: B33-14E, B33-14F, B33-22A, B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: Pemeriksaan Bab pada B33-14F; Catatan: Titik verifikasi Bab: Compute(a∨c)∧b=1∧b=b≠a, sehingga nonmodular dan karenanya nonD.

</details>

<details>
<summary><strong>E. N5 nonmodular</strong></summary>

**Catatan:** Memilih triple tanpa memeriksa syarat a≤b tidak menghasilkan witness modularity yang sah.

**Brief:**
- **Tujuan:** Pembaca mampu memberi witness nonmodularity N5 dengan hypothesis comparable yang benar.
- **Poin bahasan:** • memakai a≤b; • lhs a∨(c∧b)=a; • rhs(a∨c)∧b=b≠a
- **Definisi & notasi:** N5 mempunyai chain 0<a<b<1 dan titik c dengan 0<c<1 yang incomparable terhadap a, b. Cross meets bernilai 0 dan cross joins bernilai 1 sehingga pasangan a≤b melanggar modular equality. Notasi lokal: a≤b di N5.
- **Rumus & prosedur:** 1) Compute a∨(c∧b)=a∨0=a. 2) Compute(a∨c)∧b=1∧b=b≠a, sehingga nonmodular dan karenanya nonD.
- **Contoh & latihan:** Contoh: Dalam N5, ambil a≤b dan elemen c di luar chain: a∨(c∧b)=a namun (a∨c)∧b=b, sehingga modularity gagal. Latihan: Dari dua nilai tersebut simpulkan nondistributivity memakai implication distributive⇒modular yang sudah dibuktikan.
- **Batas & asumsi:** Labels N5 tetap; tidak menggunakan tabel M3 yang mempunyai tiga atoms sejajar.
- **Keterkaitan:** Alat: B33-11C, B33-13A, B33-14D; Pemakai: B33-14F; Orientasi: Penggunaan hasil: Memberi witness nonmodularity N5 dengan hypothesis comparable yang benar. Selanjutnya, dari dua nilai tersebut simpulkan nondistributivity memakai implication distributive⇒modular yang sudah dibuktikan; Catatan: Memilih triple tanpa memeriksa syarat a≤b tidak menghasilkan witness modularity yang sah.

</details>

<details>
<summary><strong>F. Dua counterexamples berbeda</strong></summary>

**Catatan:** Tabel order eksplisit mencegah diagram salah label.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan M3 case split comparable pairs untuk certificate modular dan triple atoms untuk nonD dan memeriksa alasannya pada “Dua counterexamples berbeda”.
- **Poin bahasan:** • membandingkan M3 modular dan N5 nonmodular; • mencatat keduanya nondistributive; • memisahkan implication yang gagal
- **Definisi & notasi:** Notasi lokal: M3 dan N5 separately labeled.
- **Rumus & prosedur:** 1) Gunakan M3 case split comparable pairs untuk certificate modular dan triple atoms untuk nonD. 2) Pada N5 gunakan a≤b, c witness modular failure; dua five-element models tidak isomorphic karena modularity berbeda.
- **Contoh & latihan:** Tidak menyebut semua nondistributive lattices sama M3 atau N5.
- **Batas & asumsi:** Dua model dibedakan eksplisit: M3 three atoms; N5 chain0<a<b<1 dan 0<c<1.
- **Keterkaitan:** Alat: B33-11C, B33-13A, B33-14A, B33-14B, B33-14C, B33-14D, B33-14E; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: M3 dan N5 sebagai sertifikat; Catatan: Titik verifikasi Bab: Compute(a∨c)∧b=1∧b=b≠a, sehingga nonmodular dan karenanya nonD.

</details>

</details>

<details>
<summary><strong>Bab 15: Ideal lattice dan downsets</strong></summary>

**Catatan:** Lattice ideal membutuhkan finite joins, downset umum belum cukup. Definisi Bab: I nonempty downward closed, closed binary joins; ↓a principal; finite lattice bottom0. Batas Bab: Boolean ideals32 kasus khusus, bukan diulang sebagai Boolean quotient.

<details>
<summary><strong>A. Ideal principal lattice</strong></summary>

**Catatan:** Lattice ideal membutuhkan finite joins, downset umum belum cukup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “y≤x≤a memberi downward closure” pada “Ideal principal lattice”.
- **Poin bahasan:** • x, y≤a⇒x∨y≤a; • downset closure; • membuktikan↓a ideal
- **Definisi & notasi:** Notasi lokal: ↓a lattice principal ideal.
- **Rumus & prosedur:** 1) y≤x≤a memberi downward closure. 2) Jika x, y≤a, join x∨y≤a dan ideal nonempty karena a∈↓a.
- **Contoh & latihan:** Pada divisors12, ↓6={1, 2, 3, 6}. Downset{0, a, b} M3 gagal ideal karena join(a, b)=1 missing. Generated ideal dari{a, b} seluruh M3; principal↓a hanya{0, a}. Ini membedakan downset closure dari tambahan finite-join closure.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E; Pemakai: B33-15B, B33-15C, B33-15D, B33-15E, B33-16A, B33-16B, B33-16C, B33-16D, B33-16E; Orientasi: Pemeriksaan Bab pada B33-15E; Catatan: Titik verifikasi Bab: Semua members≤s, dan downward closure memberi seluruh↓s masuk I, sehingga I=↓s.

</details>

<details>
<summary><strong>B. Downset bukan ideal</strong></summary>

**Catatan:** Lattice ideal membutuhkan finite joins, downset umum belum cukup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Elements below a atau b hanyalah endpoints yang sudah S, sehingga downset” pada “Downset bukan ideal”.
- **Poin bahasan:** • mengambil downset{0, a, b} di M3; • join(a, b)=1 di luar; • memberi counterexample
- **Definisi & notasi:** Notasi lokal: S={0, a, b} di M3.
- **Rumus & prosedur:** 1) Elements below a atau b hanyalah endpoints yang sudah S, sehingga downset. 2) a∨b=1 tidak di S, sehingga bukan lattice ideal.
- **Contoh & latihan:** Jangan menyebut semua downsets sebagai ideals lattice asal.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E, B33-15A; Pemakai: B33-15C, B33-15E; Orientasi: Pemeriksaan Bab pada B33-15E; Catatan: Titik verifikasi Bab: Semua members≤s, dan downward closure memberi seluruh↓s masuk I, sehingga I=↓s.

</details>

<details>
<summary><strong>C. Generated ideal</strong></summary>

**Catatan:** Lattice ideal membutuhkan finite joins, downset umum belum cukup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Family downward closed dan join witnesses digabung finite unions” pada “Generated ideal”.
- **Poin bahasan:** • mengambil elements≤finite joins generators; • menutup downward dan joins; • membuktikan least ideal
- **Definisi & notasi:** Notasi lokal: 〈A〉={x:x≤∨ finite F, F⊆A}.
- **Rumus & prosedur:** 1) Family downward closed dan join witnesses digabung finite unions. 2) Setiap ideal containing A memuat joins witnesses beserta lower elements, sehingga least; empty F memberi 0 bila bounded.
- **Contoh & latihan:** Empty generating set di bounded lattice memberi{0}.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E, B33-15A, B33-15B; Pemakai: B33-15D, B33-15E; Orientasi: Pemeriksaan Bab pada B33-15E; Catatan: Titik verifikasi Bab: Semua members≤s, dan downward closure memberi seluruh↓s masuk I, sehingga I=↓s.

</details>

<details>
<summary><strong>D. Finite ideals principal</strong></summary>

**Catatan:** Lattice ideal membutuhkan finite joins, downset umum belum cukup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Join s seluruh members belongs I karena nonempty dan finite join closed” pada “Finite ideals principal”.
- **Poin bahasan:** • menggabungkan seluruh elements I melalui finite join; • hasil s∈I; • memperoleh I=↓s
- **Definisi & notasi:** Notasi lokal: Finite ideal I.
- **Rumus & prosedur:** 1) Join s seluruh members belongs I karena nonempty dan finite join closed. 2) Semua members≤s, dan downward closure memberi seluruh↓s masuk I, sehingga I=↓s.
- **Contoh & latihan:** Tidak menggeneralisasi ke infinite lattice. Downset{0, a, b} M3 gagal ideal karena join(a, b)=1 missing. Generated ideal dari{a, b} seluruh M3; principal↓a hanya{0, a}. Ini membedakan downset closure dari tambahan finite-join closure.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E, B33-15A, B33-15C; Pemakai: B33-15E; Orientasi: Pemeriksaan Bab pada B33-15E; Catatan: Titik verifikasi Bab: Semua members≤s, dan downward closure memberi seluruh↓s masuk I, sehingga I=↓s.

</details>

<details>
<summary><strong>E. Ideal lattice operations</strong></summary>

**Catatan:** Lattice ideal membutuhkan finite joins, downset umum belum cukup.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Arbitrary intersections contain0 dan closed downward/joins” pada “Ideal lattice operations”.
- **Poin bahasan:** • arbitrary intersections ideals memuat 0 pada bounded L; • join generated union; • membedakan union dan join
- **Definisi & notasi:** Notasi lokal: Ideals bounded L.
- **Rumus & prosedur:** 1) Arbitrary intersections contain0 dan closed downward/joins. 2) Least upper bound family ideals ialah ideal generated union; plain union dapat gagal memuat cross joins.
- **Contoh & latihan:** Untuk infinite chain N0, ideal N0 sendiri bukan principal.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-04E, B33-15A, B33-15B, B33-15C, B33-15D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Ideal lattice dan downsets; Catatan: Titik verifikasi Bab: Semua members≤s, dan downward closure memberi seluruh↓s masuk I, sehingga I=↓s.

</details>

</details>

<details>
<summary><strong>Bab 16: Join-irreducible dan join-prime</strong></summary>

**Catatan:** Finite distributive case menghubungkan dua notions yang berbeda umum. Definisi Bab: j≠0 join-irreducible bila j=a∨b⇒j=a atau j=b; join-prime bila j≤a∨b⇒j≤a atau j≤b. Batas Bab: Finite L bounded; Boolean atom proof tetap32.

<details>
<summary><strong>A. Join-prime implies irreducible</strong></summary>

**Catatan:** Finite distributive case menghubungkan dua notions yang berbeda umum.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Prime property memberi j≤a atau j≤b” pada “Join-prime implies irreducible”.
- **Poin bahasan:** • memakai j=a∨b; • primeness memberi j≤a atau b; • kedua candidates≤j; • mendapat equality
- **Definisi & notasi:** Notasi lokal: j≠0 join-prime, j=a∨b.
- **Rumus & prosedur:** 1) Prime property memberi j≤a atau j≤b. 2) Karena a, b≤j, antisymmetry memberi j=a atau j=b, sehingga irreducible.
- **Contoh & latihan:** Converse butuh hypotheses tambahan. Pada chain3, both a dan 1 join-irreducible, tetapi hanya a atom. Di M3, atom a irreducible namun a≤b∨c=1 tanpa≤b atau≤c, sehingga nonprime. Distributivity diperlukan untuk converse irreducible⇒prime.
- **Batas & asumsi:** L bounded, j≠0 join-prime; distributivity tidak diperlukan untuk implication ke irreducible.
- **Keterkaitan:** Alat: B33-12A, B33-15A; Pemakai: B33-16B, B33-16C, B33-16D, B33-16E; Orientasi: Pemeriksaan Bab pada B33-16E; Catatan: Titik verifikasi Bab: Irreducibility memaksa satu term j, sehingga j≤a atau j≤b.

</details>

<details>
<summary><strong>B. Cover criterion finite</strong></summary>

**Catatan:** Finite distributive case menghubungkan dua notions yang berbeda umum.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Setiap x<j extends maximal proper element di bawah j, yang harus c; join dua proper elements≤c<j” pada “Cover criterion finite”.
- **Poin bahasan:** • jika j punya unique lower cover c maka proper x<j berada≤c; • j tidak join proper elements; • converse via join seluruh proper elements
- **Definisi & notasi:** Notasi lokal: Finite j unique lower cover c.
- **Rumus & prosedur:** 1) Setiap x<j extends maximal proper element di bawah j, yang harus c; join dua proper elements≤c<j. 2) Converse:join semua proper elements tetap<j bila irreducible, sehingga greatest proper c dan unique cover.
- **Contoh & latihan:** Join-irreducible bukan hanya atom. Pada chain3, both a dan 1 join-irreducible, tetapi hanya a atom. Di M3, atom a irreducible namun a≤b∨c=1 tanpa≤b atau≤c, sehingga nonprime. Distributivity diperlukan untuk converse irreducible⇒prime.
- **Batas & asumsi:** L finite bounded, j≠0; join-irreducibility, tidak assume distributivity pada cover criterion.
- **Keterkaitan:** Alat: B33-01D, B33-12A, B33-15A, B33-16A; Pemakai: B33-16C, B33-16E; Orientasi: Pemeriksaan Bab pada B33-16E; Catatan: Titik verifikasi Bab: Irreducibility memaksa satu term j, sehingga j≤a atau j≤b.

</details>

<details>
<summary><strong>C. Decompose elements finite</strong></summary>

**Catatan:** Finite distributive case menghubungkan dua notions yang berbeda umum.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jika x=0, empty join; kalau irreducible, singleton decomposition” pada “Decompose elements finite”.
- **Poin bahasan:** • memakai induction finite lower interval; • bila x bukan irreducible atau 0, pecah x=a∨b dengan a, b<x; • induction terminate
- **Definisi & notasi:** Notasi lokal: x finite L.
- **Rumus & prosedur:** 1) Jika x=0, empty join; kalau irreducible, singleton decomposition. 2) Otherwise x=a∨b dengan a, b<x; induksi cardinality lower intervals memberi finite joins irreducibles.
- **Contoh & latihan:** x=0 empty join; tidak perlu distributivity. Pada chain3, both a dan 1 join-irreducible, tetapi hanya a atom. Di M3, atom a irreducible namun a≤b∨c=1 tanpa≤b atau≤c, sehingga nonprime. Distributivity diperlukan untuk converse irreducible⇒prime.
- **Batas & asumsi:** L finite bounded; x=0 empty join; induksi finite lower interval, tanpa perlu distributivity.
- **Keterkaitan:** Alat: B33-12A, B33-15A, B33-16A, B33-16B; Pemakai: B33-16D, B33-16E, B33-17A, B33-17B, B33-17C, B33-17D, B33-17E; Orientasi: Pemeriksaan Bab pada B33-16E; Catatan: Titik verifikasi Bab: Irreducibility memaksa satu term j, sehingga j≤a atau j≤b.

</details>

<details>
<summary><strong>D. Distributive memberi join-prime</strong></summary>

**Catatan:** Finiteness saja tidak mengubah irreducible menjadi prime pada M3.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan join-irreducible menjadi join-prime dalam lattice distributive dengan isolasi peran distributivitas.
- **Poin bahasan:** • j≤a∨b⇒j=(j∧a)∨(j∧b); • irreducible memaksa salah satu term j; • memperoleh prime
- **Definisi & notasi:** Join-irreducible j≠0 tidak dapat ditulis join dua elemen proper di bawahnya. Dalam lattice distributive, j=(j∧a)∨(j∧b) mengubah syarat j≤a∨b menjadi equality yang dapat diuji irreducibility. Notasi lokal: j irreducible, L distributive.
- **Rumus & prosedur:** 1) j≤a∨b memberi j=j∧(a∨b)=(j∧a)∨(j∧b). 2) Irreducibility memaksa satu term j, sehingga j≤a atau j≤b.
- **Contoh & latihan:** Contoh: Dalam lattice distributive P({p, q}), atom {p} di bawah {p}∨{q} dan memenuhi {p}=({p}∧{p})∨({p}∧{q}), sehingga jatuh di salah satu suku. Latihan: Buktikan irreducible j≤a∨b memaksa j≤a atau j≤b dengan expanding j∧(a∨b), lalu bandingkan dengan atom M3.
- **Batas & asumsi:** L finite distributive dalam penggunaan berikut; implication ini memakai distributivity, bukan hanya finiteness.
- **Keterkaitan:** Alat: B33-12A, B33-15A, B33-16A, B33-16C; Pemakai: B33-16E, B33-17A, B33-17B, B33-17C, B33-17D, B33-17E; Orientasi: Penggunaan hasil: Membuktikan join-irreducible menjadi join-prime dalam lattice distributive dengan isolasi peran distributivitas. Selanjutnya, buktikan irreducible j≤a∨b memaksa j≤a atau j≤b dengan expanding j∧(a∨b), lalu bandingkan dengan atom M3; Catatan: Finiteness saja tidak mengubah irreducible menjadi prime pada M3.

</details>

<details>
<summary><strong>E. Tandingan di M3</strong></summary>

**Catatan:** Finite distributive case menghubungkan dua notions yang berbeda umum.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “a join-irreducible karena proper lowers hanya 0” pada “Tandingan di M3”.
- **Poin bahasan:** • membuktikan atom a irreducible di M3; • menulis a≤b∨c=1 tanpa a≤b atau a≤c; • menyimpulkan irreducible tidak selalu join-prime
- **Definisi & notasi:** Notasi lokal: M3 distinct atoms a, b, c.
- **Rumus & prosedur:** 1) a join-irreducible karena proper lowers hanya 0. 2) a≤b∨c=1 tetapi a tidak≤b, c, sehingga bukan join-prime.
- **Contoh & latihan:** Struktur atom dan prime jangan disamakan umum.
- **Batas & asumsi:** Model M3 nondistributive, tidak memakai prime lemma distributive.
- **Keterkaitan:** Alat: B33-12A, B33-15A, B33-16A, B33-16B, B33-16C, B33-16D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Join-irreducible dan join-prime; Catatan: Titik verifikasi Bab: Irreducibility memaksa satu term j, sehingga j≤a atau j≤b.

</details>

</details>

<details>
<summary><strong>Bab 17: Representasi finite distributive oleh downsets</strong></summary>

**Catatan:** Downsets di poset irreducibles berbeda dari ideals lattice asal. Definisi Bab: J=J(L) poset join-irreducibles; O(J) semua downsets, meet∩, join∪; L finite distributive. Batas Bab: Ini Birkhoff finite proof lokal, bukan Boolean classification32 atau representation infinite.

<details>
<summary><strong>A. Map ke downsets</strong></summary>

**Catatan:** Downset dalam J(L) tidak sama dengan ideal lattice L yang tertutup join semua anggota.

**Brief:**
- **Tujuan:** Pembaca mampu membangun embedding finite distributive lattice ke downsets join-irreducibles dan membuktikan injektivitasnya.
- **Poin bahasan:** • tetapkan Φ(x)={j∈J:j≤x}; • downward dalam J; • memakai decomposition x untuk injectivity
- **Definisi & notasi:** J(L) adalah poset join-irreducibles nonzero dengan order warisan L. Peta Φ mengirim x ke semua j∈J(L) yang berada di bawah x, sehingga hasilnya downset dalam J(L). Notasi lokal: L finite distributive, J=J(L), Φx={j≤x}.
- **Rumus & prosedur:** 1) Definisikan Φ(x)={j∈J:j≤x}; bila i≤j≤x dengan i, j∈J, transitivity memberi i≤x sehingga i∈Φ(x), membuktikan himpunan images memang downsets pada J. 2) Gunakan finite irreducible decomposition x=∨Φ(x); dari Φ(x)=Φ(y) peroleh x=∨Φ(x)=∨Φ(y)=y, sehingga Φ injective tanpa mengasumsikan surjectivity lebih dulu.
- **Contoh & latihan:** Contoh: Untuk chain 0<a<1, himpunan J={a, 1} memberi Φ(0)=∅, Φ(a)={a}, Φ(1)={a, 1}, semuanya downsets di J. Latihan: Buktikan jika j∈Φ(x) dan i≤j dengan i∈J maka i∈Φ(x), lalu gunakan dekomposisi irreducible untuk injeksi.
- **Batas & asumsi:** L finite distributive; finiteness untuk dekomposisi sebagai join irreducibles dan distributivitas untuk preservation join berikutnya.
- **Keterkaitan:** Alat: B33-16C, B33-16D; Pemakai: B33-17B, B33-17C, B33-17D, B33-17E; Orientasi: Penggunaan hasil: Membangun embedding finite distributive lattice ke downsets join-irreducibles dan membuktikan injektivitasnya. Selanjutnya, buktikan jika j∈Φ(x) dan i≤j dengan i∈J maka i∈Φ(x), lalu gunakan dekomposisi irreducible untuk injeksi; Catatan: Downset dalam J(L) tidak sama dengan ideal lattice L yang tertutup join semua anggota.

</details>

<details>
<summary><strong>B. Preserve meet dan join</strong></summary>

**Catatan:** Menyalin kriteria temu ke join tanpa join-primality mengasumsikan kesimpulan yang perlu dibuktikan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan preservation temu dan join peta irreducible dengan memisahkan peran batas dan join-primality.
- **Poin bahasan:** • meet criterion langsung; • join-prime memberi join union; • memperoleh lattice hom
- **Definisi & notasi:** Meet-preservation Φ(x∧y)=Φ(x)∩Φ(y) berasal dari kriteria batas bawah. Join-preservation Φ(x∨y)=Φ(x)∪Φ(y) memakai bahwa irreducibles finite distributive menjadi join-prime. Notasi lokal: Φ(x∧y), Φ(x∨y).
- **Rumus & prosedur:** 1) Untuk j∈J, universal property temu memberi j≤x∧y iff j≤x dan j≤y; terjemahkan membership tersebut menjadi Φ(x∧y)=Φ(x)∩Φ(y) untuk seluruh x, y. 2) Pada join gunakan join-primality j≤x∨y iff j≤x atau j≤y, yang diperoleh dari distributivity dan irreducibility; membership memberi Φ(x∨y)=Φ(x)∪Φ(y).
- **Contoh & latihan:** Contoh: Pada chain empat elemen 0<a<b<1, Φ(a)∩Φ(b)={a}=Φ(a∧b) dan Φ(a)∪Φ(b)={a, b}=Φ(a∨b). Latihan: Untuk x, y tidak harus comparable, buktikan preservation join memakai lemma join-prime dan jelaskan mengapa bukti temu tidak memerlukan lemma itu.
- **Batas & asumsi:** L finite distributive pada arah join; argumen temu masih sah untuk irreducibles pada lattice yang lebih umum.
- **Keterkaitan:** Alat: B33-16C, B33-16D, B33-17A; Pemakai: B33-17C, B33-17D, B33-17E; Orientasi: Penggunaan hasil: Membuktikan preservation temu dan join peta irreducible dengan memisahkan peran batas dan join-primality. Selanjutnya, untuk x, y tidak harus comparable, buktikan preservation join memakai lemma join-prime dan jelaskan mengapa bukti temu tidak memerlukan lemma itu; Catatan: Menyalin kriteria temu ke join tanpa join-primality mengasumsikan kesimpulan yang perlu dibuktikan.

</details>

<details>
<summary><strong>C. Surjectivity downsets</strong></summary>

**Catatan:** Tidak cukup membuktikan D⊆Φ(∨D); inclusion balik adalah bagian yang memakai prime lemma.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan surjektivitas representasi downsets beserta kasus downset kosong.
- **Poin bahasan:** • untuk D downset ambil x=∨D; • setiap j≤x berada≤salah satu d∈D oleh finite join-prime; • downward memberi j∈D
- **Definisi & notasi:** Downset D di J adalah subset yang memuat setiap irreducible di bawah anggotanya. Pada L finite distributive, elemen x=∨D mempunyai Φ(x)=D karena join-primality menempatkan setiap j≤x di bawah satu anggota D. Notasi lokal: D downset J, x=∨D. L finite distributive.
- **Rumus & prosedur:** 1) Untuk downset D⊆J tetapkan x=∨D; setiap d∈D memenuhi d≤x sehingga D⊆Φ(x), sedangkan bagi D=∅ dipakai x=0 dan Φ(0)=∅ sebab setiap j∈J nonzero. 2) Jika D nonempty dan j∈Φ(x), finite join-primality menurunkan j≤∨D menjadi j≤d untuk suatu d∈D; downward closure D memberi j∈D sehingga Φ(x)⊆D dan Φ(∨D)=D.
- **Contoh & latihan:** Contoh: Ambil downset D={a, b} dalam J(chain4)={a, b, 1}; join D=b dan Φ(b)={a, b} sehingga D diperoleh kembali. Latihan: Buktikan Φ(∨D)⊆D untuk downset D umum melalui finite join-primality, lalu tangani D=∅ secara terpisah.
- **Batas & asumsi:** L finite distributive; join D finite dan join kosong 0; frasa finite distributive merupakan hipotesis pokok.
- **Keterkaitan:** Alat: B33-16C, B33-16D, B33-17A, B33-17B; Pemakai: B33-17D, B33-17E; Orientasi: Penggunaan hasil: Membuktikan surjektivitas representasi downsets beserta kasus downset kosong. Selanjutnya, buktikan Φ(∨D)⊆D untuk downset D umum melalui finite join-primality, lalu tangani D=∅ secara terpisah; Catatan: Tidak cukup membuktikan D⊆Φ(∨D), inclusion balik adalah bagian yang memakai prime lemma.

</details>

<details>
<summary><strong>D. Isomorphism dan ukuran contoh</strong></summary>

**Catatan:** Jumlah dua irreducibles tidak otomatis berarti lattice asal mempunyai empat elemen.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung representasi finite pada contoh dan membedakan banyak downsets dari banyak seluruh subsets.
- **Poin bahasan:** • menggabungkan inverse maps; • menghitung downsets chain2 sebanyak3; • merekonstruksi chain3
- **Definisi & notasi:** Isomorfisme lattice ialah bijeksi yang menjaga temu dan join beserta inversnya. Pada representasi Birkhoff finite, invers Φ adalah peta D↦∨D, yang hanya menerima downsets di J. Notasi lokal: L=C3={0<a<1}.
- **Rumus & prosedur:** 1) Untuk chain3 L={0<a<1}, hitung J={a, 1} dan tiga downsets ∅, {a}, {a, 1}; peta Φ mengirim 0, a, 1 ke ketiganya secara berurutan sehingga carrier representation cocok. 2) Hitung inverse Ψ(D)=∨D: Ψ(∅)=0, Ψ({a})=a, Ψ({a, 1})=1; periksa ΦΨ dan ΨΦ identitas pada ketiga inputs serta union/intersection cocok dengan max/min chain.
- **Contoh & latihan:** Contoh: Chain tiga elemen mempunyai tepat tiga downsets irreducible, bukan empat, karena subset {1} menghilangkan predecessor a. Latihan: Tuliskan inverse join untuk ketiga downsets itu lalu verifikasi komposisi kedua maps pada setiap elemen.
- **Batas & asumsi:** Contoh chain3 dengan J berurutan dua titik; tidak mengganti domain inverse dengan powerset arbitrary J.
- **Keterkaitan:** Alat: B33-16C, B33-16D, B33-17A, B33-17B, B33-17C; Pemakai: B33-17E, B33-22A, B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: Penggunaan hasil: Menghitung representasi finite pada contoh dan membedakan banyak downsets dari banyak seluruh subsets. Selanjutnya, tuliskan inverse join untuk ketiga downsets itu lalu verifikasi komposisi kedua maps pada setiap elemen; Catatan: Jumlah dua irreducibles tidak otomatis berarti lattice asal mempunyai empat elemen.

</details>

<details>
<summary><strong>E. Boolean sebagai kasus khusus</strong></summary>

**Catatan:** Seluruh downsets membentuk powerset hanya bila tidak ada constraint predecessor yang memotong subsets.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi kasus Boolean dalam representasi finite distributive melalui antichain irreducibles.
- **Poin bahasan:** • jika J antichain maka setiap subset downset; • O(J)=P(J); • merujuk equivalence Boolean32 untuk kesimpulan complement
- **Definisi & notasi:** Antichain adalah poset tanpa dua elemen berbeda yang comparable. Untuk antichain J, syarat downset menjadi vacuous sehingga O(J)=P(J) dan representasi menghasilkan Boolean powerset. Notasi lokal: J antichain.
- **Rumus & prosedur:** 1) Jika J antichain, setiap S⊆J downward closed karena i≤j dengan i, j∈J memaksa i=j; oleh sebab itu O(J)=P(J) dengan union dan intersection sebagai operasi lattice. 2) Gunakan isomorfisme Φ:L→P(J) untuk mendefinisikan x′=Φ⁻¹(J∖Φ(x)); periksa Φ(x∧x′)=∅ dan Φ(x∨x′)=J, lalu injectivity memberi x∧x′=0, x∨x′=1.
- **Contoh & latihan:** Contoh: Jika J terdiri atas dua titik incomparable p, q, semua subsets downsets sehingga O(J) mempunyai empat elemen dan complement set biasa tersedia. Latihan: Bandingkan dengan J chain dua titik dan jelaskan mengapa subset singleton atas tidak lagi downset.
- **Batas & asumsi:** Pembahasan finite; equivalence Boolean lengkap menjadi bekal Buku32, bukan pembuktian ulang classification di unit ini.
- **Keterkaitan:** Alat: B32-12E, B33-16C, B33-16D, B33-17A, B33-17B, B33-17C, B33-17D; Pemakai: —; Orientasi: Penggunaan hasil: Mengidentifikasi kasus Boolean dalam representasi finite distributive melalui antichain irreducibles. Selanjutnya, bandingkan dengan J chain dua titik dan jelaskan mengapa subset singleton atas tidak lagi downset; Catatan: Seluruh downsets membentuk powerset hanya bila tidak ada constraint predecessor yang memotong subsets.

</details>

</details>

<details>
<summary><strong>Bab 18: Complete lattice dan arbitrary bounds</strong></summary>

**Catatan:** Complete berarti semua subsets, bukan sekadar bounded. Definisi Bab: L complete bila sup S dan inf S ada untuk setiap S⊆L, termasuk kosong. Batas Bab: Set-sized orders saja; tanpa ordinal/kardinal course.

<details>
<summary><strong>A. Finite lattice complete</strong></summary>

**Catatan:** Complete berarti semua subsets, bukan sekadar bounded.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Binary associativity memberi join/meet setiap nonempty finite subset” pada “Finite lattice complete”.
- **Poin bahasan:** • finite subset join ditentukan associativity; • empty join bottom finite L; • dual gives all infima
- **Definisi & notasi:** Notasi lokal: Finite nonempty L.
- **Rumus & prosedur:** 1) Dalam lattice hingga tak kosong, bentuk ∨A dan ∧A untuk A≠∅ dengan iterasi operasi biner; asosiativitas dan komutativitas membuat hasil bebas urutan penggabungan. 2) Tetapkan 0=∧L dan 1=∨L; untuk keluarga kosong gunakan ∨∅=0, ∧∅=1, sehingga setiap A⊆L mempunyai supremum dan infimum karena semua subset L hingga.
- **Contoh & latihan:** Finite nonempty lattice selalu bounded complete. Q∩[0, 1] bounded lattice dengan min/max, tetapi rationals q²<1/2 tidak punya rational supremum. Sebaliknya powerset N complete dengan arbitrary unions/intersections. Binary pair bounds tidak menjamin bounds semua subsets.
- **Batas & asumsi:** L finite nonempty lattice; bottom/top dibangun dengan iterated finite bounds.
- **Keterkaitan:** Alat: B33-02D, B33-11A; Pemakai: B33-18B, B33-18C, B33-18D, B33-18E; Orientasi: Pemeriksaan Bab pada B33-18E; Catatan: Titik verifikasi Bab: Maka m lower S dan dominates every lower bound, sehingga inf S=m / empty S menghasilkan top=sup L.

</details>

<details>
<summary><strong>B. Powerset complete</strong></summary>

**Catatan:** Complete berarti semua subsets, bukan sekadar bounded.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan inclusion membuktikan arbitrary union least upper bound dan intersection greatest lower bound dan memeriksa alasannya pada “Powerset complete”.
- **Poin bahasan:** • union arbitrary family least upper; • intersection arbitrary family greatest lower; • empty intersection universe
- **Definisi & notasi:** Notasi lokal: P(X), family Ai.
- **Rumus & prosedur:** 1) Untuk keluarga Ai⊆X, buktikan Ai⊆∪i Ai dan setiap batas atas U memuat ∪i Ai; dualnya, ∩i Ai termuat setiap Ai dan memuat seluruh batas bawah keluarga. 2) Untuk keluarga kosong tetapkan ∪∅=∅ dan irisan kosong X; kedua nilai memberi batas yang benar sehingga P(X) lengkap bahkan bila X atau keluarga indeks tak hingga.
- **Contoh & latihan:** Ini struktur order, bukan logical normal forms.
- **Batas & asumsi:** L=P(X), X arbitrary set; families boleh empty; universe untuk empty intersection tetap X.
- **Keterkaitan:** Alat: B33-02D, B33-03E, B33-11A, B33-18A; Pemakai: B33-18C, B33-18D, B33-18E; Orientasi: Pemeriksaan Bab pada B33-18E; Catatan: Titik verifikasi Bab: Maka m lower S dan dominates every lower bound, sehingga inf S=m / empty S menghasilkan top=sup L.

</details>

<details>
<summary><strong>C. Bounded tetapi tidak complete</strong></summary>

**Catatan:** Complete berarti semua subsets, bukan sekadar bounded.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “S bounded rational upper1 tetapi real supremum1/√2 irrational” pada “Bounded tetapi tidak complete”.
- **Poin bahasan:** • mengambil Q∩[0, 1], S={q:q²<1/2}; • supremum real irrational; • tidak ada least rational upper
- **Definisi & notasi:** Notasi lokal: L=Q∩[0, 1], S={q∈L:q²<1/2}.
- **Rumus & prosedur:** 1) S bounded rational upper1 tetapi real supremum1/√2 irrational. 2) Density Q membuat setiap rational upper bound mempunyai strictly smaller rational upper bound, sehingga tidak ada least.
- **Contoh & latihan:** Memakai density Q dan irrationality√2 sebagai bekal, bukan analisis baru.
- **Batas & asumsi:** L bounded infinite lattice; bekal density Q dan irrationality√2, tanpa assume complete.
- **Keterkaitan:** Alat: B33-02D, B33-11A, B33-18A, B33-18B; Pemakai: B33-18D, B33-18E; Orientasi: Pemeriksaan Bab pada B33-18E; Catatan: Titik verifikasi Bab: Maka m lower S dan dominates every lower bound, sehingga inf S=m / empty S menghasilkan top=sup L.

</details>

<details>
<summary><strong>D. Sup semua memberi inf</strong></summary>

**Catatan:** Complete berarti semua subsets, bukan sekadar bounded.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Let T=lowerbounds S, m=sup T; setiap s∈S upper T, sehingga m≤s” pada “Sup semua memberi inf”.
- **Poin bahasan:** • definisikan inf S=sup lowerbounds(S); • periksa lower dan greatest; • kosong menangani top
- **Definisi & notasi:** Notasi lokal: All subsets L have sup.
- **Rumus & prosedur:** 1) Let T=lowerbounds S, m=sup T; setiap s∈S upper T, sehingga m≤s. 2) Maka m lower S dan dominates every lower bound, sehingga inf S=m; empty S menghasilkan top=sup L.
- **Contoh & latihan:** Existence semua sups sudah cukup complete. Q∩[0, 1] bounded lattice dengan min/max, tetapi rationals q²<1/2 tidak punya rational supremum. Sebaliknya powerset N complete dengan arbitrary unions/intersections. Binary pair bounds tidak menjamin bounds semua subsets.
- **Batas & asumsi:** L set-sized order dengan supremum setiap subset termasuk empty; infimum diturunkan, bukan diasumsikan.
- **Keterkaitan:** Alat: B33-02D, B33-11A, B33-18A, B33-18B, B33-18C; Pemakai: B33-19A, B33-19B, B33-19C, B33-19D, B33-19E, B33-20A, B33-20B, B33-20C, B33-20D, B33-20E, B33-21A, B33-21B, B33-21C, B33-21D, B33-21E; Orientasi: Pemeriksaan Bab pada B33-18E; Catatan: Titik verifikasi Bab: Maka m lower S dan dominates every lower bound, sehingga inf S=m / empty S menghasilkan top=sup L.

</details>

<details>
<summary><strong>E. Lattice infinite tanpa bounds</strong></summary>

**Catatan:** Complete berarti semua subsets, bukan sekadar bounded.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Min/max setiap finite pair memberi lattice” pada “Lattice infinite tanpa bounds”.
- **Poin bahasan:** • Z dengan min/max memiliki semua binary operations; • tidak punya sup Z; • bukan complete
- **Definisi & notasi:** Notasi lokal: Z usual order.
- **Rumus & prosedur:** 1) Pada Z dengan urutan biasa, hitung a∧b=min(a, b), a∨b=max(a, b) untuk setiap pasangan; kedua operasi tersedia meskipun himpunan seluruh bilangan bulat tak hingga. 2) Andaikan Z mempunyai batas atas M∈Z bagi seluruh Z; elemen M+1 melanggar M+1≤M, sehingga Z tidak mempunyai supremum dalam dirinya dan lattice ini tidak lengkap.
- **Contoh & latihan:** Tidak menyamakan finite pair completeness dengan arbitrary completeness.
- **Batas & asumsi:** L=Z usual order; binary min/max exist, tetapi tidak ada upper bound Z.
- **Keterkaitan:** Alat: B33-02D, B33-11A, B33-18A, B33-18B, B33-18C; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Complete lattice dan arbitrary bounds; Catatan: Titik verifikasi Bab: Maka m lower S dan dominates every lower bound, sehingga inf S=m / empty S menghasilkan top=sup L.

</details>

</details>

<details>
<summary><strong>Bab 19: Closure operator dan fixed elements</strong></summary>

**Catatan:** Closed elements complete dengan join yang mungkin berubah. Definisi Bab: c:L→L monotone, extensive x≤cx, idempotent c²=c; L complete. Batas Bab: Closed subposet belum tentu sublattice dengan inherited join.

<details>
<summary><strong>A. Uji tiga conditions closure</strong></summary>

**Catatan:** Closed elements complete dengan join yang mungkin berubah.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “A⊆cA dan A⊆B gives every class meeting A also meeting B, sehingga monotone” pada “Uji tiga conditions closure”.
- **Poin bahasan:** • memeriksa monotonicity, extensive, idempotence terpisah; • memberi failure witness; • memakai finite powerset
- **Definisi & notasi:** Notasi lokal: c:P(X)→P(X) saturation equivalence.
- **Rumus & prosedur:** 1) A⊆cA dan A⊆B gives every class meeting A also meeting B, sehingga monotone. 2) Saturating union full classes lagi tidak menambah elements, sehingga idempotent; uji ketiga conditions terpisah.
- **Contoh & latihan:** Saturation oleh equivalence relation contoh closure. Saturation c pada X={a, b, c} dengan classes{a, b}, {c} memberi c({a})={a, b}, c({b, c})=X. Fixed sets∅, {a, b}, {c}, X. Test c²=c dan monotonicity sebelum memakai complete closed-set lattice.
- **Batas & asumsi:** L set-sized complete lattice; c monotone, extensive, idempotent; closed joins dihitung dengan closure ordinary join.
- **Keterkaitan:** Alat: B33-18D; Pemakai: B33-19B, B33-19C, B33-19D, B33-19E; Orientasi: Pemeriksaan Bab pada B33-19E; Catatan: Titik verifikasi Bab: Inclusion candidate sets memberi monotone / cx already M memberi c(cx)=cx dan fixed family exactly M.

</details>

<details>
<summary><strong>B. Fixed elements closed meets</strong></summary>

**Catatan:** Closed elements complete dengan join yang mungkin berubah.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Monotonicity memberi cm≤cxi=xi setiap i, sehingga cm≤m” pada “Fixed elements closed meets”.
- **Poin bahasan:** • untuk family closed xi, c(∧xi)≤cxi=xi; • extensive memberi reverse bound; • all meet fixed
- **Definisi & notasi:** Notasi lokal: xi fixed c, m=∧i xi.
- **Rumus & prosedur:** 1) Monotonicity memberi cm≤cxi=xi setiap i, sehingga cm≤m. 2) Extensivity memberi m≤cm, sehingga m fixed; empty meet top juga fixed.
- **Contoh & latihan:** Empty meet top juga fixed. Saturation c pada X={a, b, c} dengan classes{a, b}, {c} memberi c({a})={a, b}, c({b, c})=X. Fixed sets∅, {a, b}, {c}, X. Test c²=c dan monotonicity sebelum memakai complete closed-set lattice.
- **Batas & asumsi:** L set-sized complete lattice; c monotone, extensive, idempotent; closed joins dihitung dengan closure ordinary join.
- **Keterkaitan:** Alat: B33-18D, B33-19A; Pemakai: B33-19C, B33-19D, B33-19E; Orientasi: Pemeriksaan Bab pada B33-19E; Catatan: Titik verifikasi Bab: Inclusion candidate sets memberi monotone / cx already M memberi c(cx)=cx dan fixed family exactly M.

</details>

<details>
<summary><strong>C. Join closed elements</strong></summary>

**Catatan:** Closed elements complete dengan join yang mungkin berubah.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Idempotence memberi cj=j dan xi≤j” pada “Join closed elements”.
- **Poin bahasan:** • tetapkan join_c xi=c(∨xi); • closed dan least upper among closed; • membedakan ordinary join
- **Definisi & notasi:** Notasi lokal: j=c(∨i xi), xi fixed.
- **Rumus & prosedur:** 1) Idempotence memberi cj=j dan xi≤j. 2) Fixed upper bound y memberi ∨xi≤y, lalu j≤cy=y, sehingga least upper di closed subposet, bukan inherited join selalu.
- **Contoh & latihan:** Subspace closure span:union dua lines belum subspace.
- **Batas & asumsi:** L set-sized complete lattice; c monotone, extensive, idempotent; closed joins dihitung dengan closure ordinary join.
- **Keterkaitan:** Alat: B33-18D, B33-19A, B33-19B; Pemakai: B33-19D, B33-19E; Orientasi: Pemeriksaan Bab pada B33-19E; Catatan: Titik verifikasi Bab: Inclusion candidate sets memberi monotone / cx already M memberi c(cx)=cx dan fixed family exactly M.

</details>

<details>
<summary><strong>D. Closed-set reconstruction</strong></summary>

**Catatan:** Closed elements complete dengan join yang mungkin berubah.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Define cx=∧{m∈M:x≤m}; meet closed membuat cx∈M dan x≤cx” pada “Closed-set reconstruction”.
- **Poin bahasan:** • dari family closed under arbitrary intersections termasuk top, tetapkan c(x)=meet closed supersets; • cek conditions; • fixed family sama
- **Definisi & notasi:** Notasi lokal: M⊆L closed arbitrary meets, top∈M.
- **Rumus & prosedur:** 1) Define cx=∧{m∈M:x≤m}; meet closed membuat cx∈M dan x≤cx. 2) Inclusion candidate sets memberi monotone; cx already M memberi c(cx)=cx dan fixed family exactly M.
- **Contoh & latihan:** Moore family finite sebagai model, tanpa topology axioms.
- **Batas & asumsi:** L set-sized complete lattice; c monotone, extensive, idempotent; closed joins dihitung dengan closure ordinary join.
- **Keterkaitan:** Alat: B33-18D, B33-19A, B33-19B, B33-19C; Pemakai: B33-19E; Orientasi: Pemeriksaan Bab pada B33-19E; Catatan: Titik verifikasi Bab: Inclusion candidate sets memberi monotone / cx already M memberi c(cx)=cx dan fixed family exactly M.

</details>

<details>
<summary><strong>E. Image versus fixed</strong></summary>

**Catatan:** Closed elements complete dengan join yang mungkin berubah.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “y=cx implies cy=c²x=cx=y, sehingga image⊆fixed” pada “Image versus fixed”.
- **Poin bahasan:** • c²=c memberi image⊆fixed; • fixed x=cx memberi reverse; • identify image; • memperoleh induced complete lattice
- **Definisi & notasi:** Notasi lokal: c closure operator.
- **Rumus & prosedur:** 1) y=cx implies cy=c²x=cx=y, sehingga image⊆fixed. 2) y fixed implies y=cy∈image, sehingga equality; closed lattice operations memakai meet dan closure join.
- **Contoh & latihan:** Projection-like idempotence bukan linear projection umum. Saturation c pada X={a, b, c} dengan classes{a, b}, {c} memberi c({a})={a, b}, c({b, c})=X. Fixed sets∅, {a, b}, {c}, X. Test c²=c dan monotonicity sebelum memakai complete closed-set lattice.
- **Batas & asumsi:** L set-sized complete lattice; c monotone, extensive, idempotent; closed joins dihitung dengan closure ordinary join.
- **Keterkaitan:** Alat: B33-18D, B33-19A, B33-19B, B33-19C, B33-19D; Pemakai: B33-20D; Orientasi: Integrasi hasil dan batas Bab: Closure operator dan fixed elements; Catatan: Titik verifikasi Bab: Inclusion candidate sets memberi monotone / cx already M memberi c(cx)=cx dan fixed family exactly M.

</details>

</details>

<details>
<summary><strong>Bab 20: Galois connection order</strong></summary>

**Catatan:** Adjunction order memberi closure, bukan teori Galois field Buku21. Definisi Bab: f:P→Q, g:Q→P monotone, f(x)≤y iff x≤g(y); unit x≤gf(x), counit fg(y)≤y. Batas Bab: Galois connection monotone convention, bukan antitone convention yang dicampur.

<details>
<summary><strong>A. Membuktikan adjunction</strong></summary>

**Catatan:** f dan g tidak harus inverse bijections meskipun memenuhi dua implikasi adjunction.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan adjunction image-preimage dan menurunkan unit serta counit dengan domains yang tepat.
- **Poin bahasan:** • memeriksa dua implications untuk arbitrary x, y; • menulis domains; • memperoleh unit dan counit
- **Definisi & notasi:** Galois connection monoton terdiri dari f:P→Q dan g:Q→P dengan f(x)≤y iff x≤g(y). Persamaan ini memberi x≤gf(x) dan fg(y)≤y melalui substitusi identity bounds. Notasi lokal: f:P→Q, g:Q→P adjoints.
- **Rumus & prosedur:** 1) Uji f(x)≤y iff x≤g(y); substitusi y=fx memberi unit x≤gfx. 2) Substitusi x=gy memberi counit fgy≤y; direct-image/preimage follows membership.
- **Contoh & latihan:** Contoh: Untuk u:{p, q, r}→{0, 1} dengan up=uq=0, ur=1, diperoleh u({p})⊆{0} dan {p}⊆u⁻¹({0})={p, q}, sesuai adjunction. Latihan: Buktikan kedua arah u(A)⊆B iff A⊆u⁻¹(B) dengan membership arbitrary, bukan hanya contoh singleton.
- **Batas & asumsi:** Kedua maps monoton dengan konvensi adjunction searah; tidak memakai konvensi antitone dari teori Galois lain.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: B33-20B, B33-20C, B33-20D, B33-20E; Orientasi: Penggunaan hasil: Membuktikan adjunction image-preimage dan menurunkan unit serta counit dengan domains yang tepat. Selanjutnya, buktikan kedua arah u(A)⊆B iff A⊆u⁻¹(B) dengan membership arbitrary, bukan hanya contoh singleton; Catatan: f dan g tidak harus inverse bijections meskipun memenuhi dua implikasi adjunction.

</details>

<details>
<summary><strong>B. Left preserves joins</strong></summary>

**Catatan:** Monotone saja tidak cukup untuk preservation join; adjunction memberi inclusion yang hilang.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan left adjoint menjaga semua joins yang ada dan menyatakan teorema dual right adjoint.
- **Poin bahasan:** • f(sup xi)≤y iff semua fxi≤y; • universal property memberi f(sup)=sup fxi; • menyatakan existing bounds
- **Definisi & notasi:** Left adjoint f menjaga supremum keluarga xi bila supremum domain itu ada, karena upper bounds f(xi) setara upper bounds xi setelah memakai right adjoint g. Secara dual g menjaga meets yang ada. Notasi lokal: s=sup xi existing in P.
- **Rumus & prosedur:** 1) f(s) upper each fxi by monotonicity. 2) Jika y upper all fxi, adjunction memberi xi≤gy semua i, maka s≤gy dan fs≤y, sehingga fs=sup fxi.
- **Contoh & latihan:** Contoh: Direct image u! pada u:{p, q, r}→{0, 1}, up=uq=0, ur=1 mengirim union {p}∪{r} ke {0, 1}, sama dengan union dua citra. Latihan: Turunkan preservation join arbitrary left adjoint dari universal upper-bound kriteria dan tangani keluarga kosong.
- **Batas & asumsi:** Supremum pada domain harus exist; preservation menghasilkan supremum pada kodomain, bukan mengasumsikan semua poset complete.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-20A; Pemakai: B33-20C; Orientasi: Penggunaan hasil: Membuktikan left adjoint menjaga semua joins yang ada dan menyatakan teorema dual right adjoint. Selanjutnya, turunkan preservation join arbitrary left adjoint dari universal upper-bound kriteria dan tangani keluarga kosong; Catatan: Monotone saja tidak cukup untuk preservation join, adjunction memberi inclusion yang hilang.

</details>

<details>
<summary><strong>C. Composite gf closure</strong></summary>

**Catatan:** Membuktikan extensivity saja belum menunjukkan closure karena idempotence tetap harus diturunkan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan closure gf dan interior fg dari unit-counit tanpa mengasumsikan kedua maps saling invers.
- **Poin bahasan:** • unit memberi extensive; • maps monotone; • counit dan unit memberi gfgf=gf; • memperoleh closure
- **Definisi & notasi:** Closure adalah peta monoton extensive idempoten, sedangkan interior monoton contractive idempoten. Komposisi gf pada adjunction menjadi closure dan fg menjadi interior melalui unit serta counit. Notasi lokal: c=gf, i=fg.
- **Rumus & prosedur:** 1) Unit gives x≤cx, c monotone; apply g pada counit untuk c²x≤cx. 2) Unit pada cx gives reverse, sehingga closure; dual reasoning memberi i contractive idempotent interior.
- **Contoh & latihan:** Contoh: Pada adjunction direct-image/preimage di atas, gf({q})={p, q} dan gf(gf({q}))={p, q} sehingga komposisinya idempoten. Latihan: Gunakan unit x≤gfx dan counit fgy≤y untuk membuktikan dua inequalities gfgfx≤gfx dan kebalikannya.
- **Batas & asumsi:** Komposisi harus sesuai domain:gf:P→P, fg:Q→Q; tidak tertukar saat idempotence dibuktikan.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-20A, B33-20B; Pemakai: B33-20D; Orientasi: Penggunaan hasil: Menurunkan closure gf dan interior fg dari unit-counit tanpa mengasumsikan kedua maps saling invers. Selanjutnya, gunakan unit x≤gfx dan counit fgy≤y untuk membuktikan dua inequalities gfgfx≤gfx dan kebalikannya; Catatan: Membuktikan extensivity saja belum menunjukkan closure karena idempotence tetap harus diturunkan.

</details>

<details>
<summary><strong>D. Image-preimage saturation</strong></summary>

**Catatan:** Fixed subset tidak boleh memuat satu titik fiber sambil menghilangkan titik lain yang berimage sama.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung closure saturation dan mengkarakterisasi fixed subsets sebagai union fibers peta himpunan.
- **Poin bahasan:** • untuk set map u:X→Y, c(A)=u⁻¹(u(A)); • fibers union description; • fixed sets saturated
- **Definisi & notasi:** Saturation c(A)=u⁻¹(u(A)) menambahkan semua titik yang mempunyai image sama dengan suatu anggota A. Fixed subset tepat union fibers u, sehingga pilihan titik dari satu fiber harus diikuti seluruh fiber tersebut. Notasi lokal: u:X→Y, cA=u⁻¹u(A).
- **Rumus & prosedur:** 1) x∈cA iff ada a∈A dengan ux=ua, jadi cA union fibers meeting A. 2) Saturated sets precisely unions fibers dan c(cA)=cA; example two points same image harus muncul bersama.
- **Contoh & latihan:** Contoh: Untuk u:{a, b, c, d}→{1, 2}, ua=ub=1, uc=ud=2, saturation c({b, c})=u⁻¹u({b, c})={a, b, c, d}. Latihan: Daftarkan seluruh fixed subsets c dan tunjukkan bahwa masing-masing merupakan union fibers u.
- **Batas & asumsi:** Domain dan kodomain contoh finite tetapi formula berlaku untuk peta himpunan umum; fiber kosong bukan subset domain baru.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-19E, B33-20A, B33-20C; Pemakai: —; Orientasi: Penggunaan hasil: Menghitung closure saturation dan mengkarakterisasi fixed subsets sebagai union fibers peta himpunan. Selanjutnya, daftarkan seluruh fixed subsets c dan tunjukkan bahwa masing-masing merupakan union fibers u; Catatan: Fixed subset tidak boleh memuat satu titik fiber sambil menghilangkan titik lain yang berimage sama.

</details>

<details>
<summary><strong>E. Adjoint uniqueness</strong></summary>

**Catatan:** Mengganti domain order dapat mengubah kandidat adjoint walaupun rumus fungsi terlihat sama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan uniqueness right adjoint pada sepasang orders yang telah ditetapkan.
- **Poin bahasan:** • bila g, g′ right adjoints f, maka x≤gy iff x≤g′y untuk semua x; • choose x=gy dan g′y; • memakai antisymmetry
- **Definisi & notasi:** Right adjoint g dari f ditentukan oleh lower set {x:f(x)≤y} pada setiap y. Dua right adjoints mempunyai lower sets yang sama sehingga antisymmetry memaksa nilainya sama. Notasi lokal: g, g′ right adjoints same f.
- **Rumus & prosedur:** 1) Untuk setiap x, x≤gy iff fx≤y iff x≤g′y. 2) Ambil x=gy dan x=g′y memberi two inequalities, sehingga equality tiap y.
- **Contoh & latihan:** Contoh: Identity f pada chain {0<1<2} mempunyai right adjoint g=identity sebab fx≤y iff x≤y; mengganti g(1)=2 merusak equivalence pada x=2, y=1. Latihan: Andaikan g dan h right adjoints f, substitusikan x=gy serta x=hy untuk membuktikan gy=hy.
- **Batas & asumsi:** f serta kedua orders tetap; uniqueness tidak menyatakan right adjoint selalu ada.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-20A; Pemakai: —; Orientasi: Penggunaan hasil: Membuktikan uniqueness right adjoint pada sepasang orders yang telah ditetapkan. Selanjutnya, andaikan g dan h right adjoints f, substitusikan x=gy serta x=hy untuk membuktikan gy=hy; Catatan: Mengganti domain order dapat mengubah kandidat adjoint walaupun rumus fungsi terlihat sama.

</details>

</details>

<details>
<summary><strong>Bab 21: Fixed point monotone pada complete lattice</strong></summary>

**Catatan:** Tarski existence tidak memerlukan continuity atau numerical contraction. Definisi Bab: f:L→L monotone, L complete; P={x:f(x)≤x}, μ=∧P; Q={x:x≤f(x)}. Batas Bab: Iterasi finite hanya finite L; tidak memakai transfinite iteration.

<details>
<summary><strong>A. Prefixed set nonempty</strong></summary>

**Catatan:** Tarski existence tidak memerlukan continuity atau numerical contraction.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Top∈P karena ftop≤top, sehingga P nonempty dan μ exist” pada “Prefixed set nonempty”.
- **Poin bahasan:** • top selalu di P; • inf P ada; • memakai monotonicity fμ≤fp≤p; • conclude fμ≤μ
- **Definisi & notasi:** Notasi lokal: P={x:fx≤x}, μ=∧P.
- **Rumus & prosedur:** 1) Top∈P karena ftop≤top, sehingga P nonempty dan μ exist. 2) Untuk p∈P, μ≤p memberi fμ≤fp≤p, sehingga fμ≤μ.
- **Contoh & latihan:** Ini pertama kali memperlihatkan μ prefixed. Pada chain3, f0=0, fa=0, f1=1 monotone. Prefixed set semua elements, tetapi fixed set{0, 1}; μ=0, ν=1. Iteration dari bottom langsung stable0, memperlihatkan prefixed tidak sama fixed.
- **Batas & asumsi:** L set-sized complete lattice dan f monotone; tidak memakai continuity, contraction, atau transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D; Pemakai: B33-21B, B33-21C, B33-21D, B33-21E; Orientasi: Pemeriksaan Bab pada B33-21E; Catatan: Titik verifikasi Bab: Finiteness forces adjacent equality setelah finitely many strict increases / induksi xr≤p tiap fixed p memberi limit least fixed.

</details>

<details>
<summary><strong>B. Least fixed point proof</strong></summary>

**Catatan:** Infimum prefixed elements perlu dibuktikan fixed dengan dua inequalities, tidak langsung disamakan dengan fixed point.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Monotonicity memberi f(fμ)≤fμ, sehingga fμ∈P” pada “Least fixed point proof”.
- **Poin bahasan:** • monotonicity dari fμ≤μ memberi f(fμ)≤fμ; • jadi fμ∈P; • μ≤fμ; • memperoleh equality
- **Definisi & notasi:** Notasi lokal: fμ≤μ.
- **Rumus & prosedur:** 1) Monotonicity memberi f(fμ)≤fμ, sehingga fμ∈P. 2) Definition inf P gives μ≤fμ; gabung equality dan setiap fixed x∈P memberi μ≤x, sehingga least fixed.
- **Contoh & latihan:** Setiap fixed point termasuk P sehingga μ least fixed.
- **Batas & asumsi:** L set-sized complete lattice dan f monotone; tidak memakai continuity, contraction, atau transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-21A; Pemakai: B33-21C, B33-21D, B33-21E; Orientasi: Pemeriksaan Bab pada B33-21E; Catatan: Titik verifikasi Bab: Finiteness forces adjacent equality setelah finitely many strict increases / induksi xr≤p tiap fixed p memberi limit least fixed.

</details>

<details>
<summary><strong>C. Greatest fixed point dual</strong></summary>

**Catatan:** Tarski existence tidak memerlukan continuity atau numerical contraction.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Bottom∈Q dan setiap q≤fq≤fν memberi ν≤fν” pada “Greatest fixed point dual”.
- **Poin bahasan:** • memakai ν=∨Q; • membalik proof; • memperoleh fν=ν; • setiap fixed≤ν
- **Definisi & notasi:** Notasi lokal: Q={x:x≤fx}, ν=∨Q.
- **Rumus & prosedur:** 1) Bottom∈Q dan setiap q≤fq≤fν memberi ν≤fν. 2) Monotonicity memberi fν≤f(fν), jadi fν∈Q dan fν≤ν; fixed equality, dan setiap fixed≤ν.
- **Contoh & latihan:** Bottom menjamin Q nonempty. Pada chain3, f0=0, fa=0, f1=1 monotone. Prefixed set semua elements, tetapi fixed set{0, 1}; μ=0, ν=1. Iteration dari bottom langsung stable0, memperlihatkan prefixed tidak sama fixed.
- **Batas & asumsi:** L set-sized complete lattice dan f monotone; tidak memakai continuity, contraction, atau transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-21A, B33-21B; Pemakai: B33-21D, B33-21E; Orientasi: Pemeriksaan Bab pada B33-21E; Catatan: Titik verifikasi Bab: Finiteness forces adjacent equality setelah finitely many strict increases / induksi xr≤p tiap fixed p memberi limit least fixed.

</details>

<details>
<summary><strong>D. Finite monotone iteration</strong></summary>

**Catatan:** Tarski existence tidak memerlukan continuity atau numerical contraction.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “x0≤x1 dan monotonicity menginduksi increasing sequence” pada “Finite monotone iteration”.
- **Poin bahasan:** • mulai x0=bottom, x_(n+1)=f(xn); • induction sequence increasing; • finite forces stabilization fixed least
- **Definisi & notasi:** Notasi lokal: x0=bottom, x_(r+1)=f(xr), L finite.
- **Rumus & prosedur:** 1) x0≤x1 dan monotonicity menginduksi increasing sequence. 2) Finiteness forces adjacent equality setelah finitely many strict increases; induksi xr≤p tiap fixed p memberi limit least fixed.
- **Contoh & latihan:** Tidak mengklaim arbitrary infinite monotone map stabilizes padaω.
- **Batas & asumsi:** L finite complete, f monotone; tidak mengekstrapolasi stabilizationω pada infinite L.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-21A, B33-21B, B33-21C; Pemakai: B33-21E, B33-22A, B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: Pemeriksaan Bab pada B33-21E; Catatan: Titik verifikasi Bab: Finiteness forces adjacent equality setelah finitely many strict increases / induksi xr≤p tiap fixed p memberi limit least fixed.

</details>

<details>
<summary><strong>E. Fixed points tidak semua prefixed</strong></summary>

**Catatan:** Tarski existence tidak memerlukan continuity atau numerical contraction.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Images ordered0≤0≤1, sehingga monotone” pada “Fixed points tidak semua prefixed”.
- **Poin bahasan:** • memberi monotone f pada chain3 dengan f(0)=0, f(a)=0, f(1)=1; • a prefixed tetapi bukan fixed; • memisahkan sets
- **Definisi & notasi:** Notasi lokal: f:C3→C3, f0=0, fa=0, f1=1.
- **Rumus & prosedur:** 1) Images ordered0≤0≤1, sehingga monotone. 2) a prefixed karena fa=0≤a, tetapi bukan fixed; fixed set{0, 1}, least0/greatest1.
- **Contoh & latihan:** Least fixed0, greatest1. Pada chain3, f0=0, fa=0, f1=1 monotone. Prefixed set semua elements, tetapi fixed set{0, 1}; μ=0, ν=1. Iteration dari bottom langsung stable0, memperlihatkan prefixed tidak sama fixed.
- **Batas & asumsi:** L set-sized complete lattice dan f monotone; tidak memakai continuity, contraction, atau transfinite iteration.
- **Keterkaitan:** Alat: B33-04E, B33-18D, B33-21A, B33-21B, B33-21C, B33-21D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Fixed point monotone pada complete lattice; Catatan: Titik verifikasi Bab: Finiteness forces adjacent equality setelah finitely many strict increases / induksi xr≤p tiap fixed p memberi limit least fixed.

</details>

</details>

<details>
<summary><strong>Bab 22: Dossier kisi, sertifikat dan batas</strong></summary>

**Catatan:** Counterexamples dan universal proofs tidak saling menggantikan. Definisi Bab: D12 divisors12, M3, N5, chains dan powersets memakai order eksplisit. Batas Bab: Tidak membuka Boolean ring32, logic normal forms, ordinal/kardinal atau crypto lattices37.

<details>
<summary><strong>A. Dossier divisor12</strong></summary>

**Catatan:** Counterexamples dan universal proofs tidak saling menggantikan.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Encode d=2^α3^β dengan 0≤α≤2, 0≤β≤1; divisibility coordinatewise” pada “Dossier divisor12”.
- **Poin bahasan:** • bangun relation divisibility; • compute semua meets/joins; • cocokkan gcd/lcm dan prime exponents
- **Definisi & notasi:** Notasi lokal: D12 positive divisors12.
- **Rumus & prosedur:** 1) Encode d=2^α3^β dengan 0≤α≤2, 0≤β≤1; divisibility coordinatewise. 2) Gcd/lcm coordinate min/max memberi iso chain3×chain2, sehingga distributive dan explicit tables cocok.
- **Contoh & latihan:** D12≅chain3×chain2 sehingga distributive. Divisors12 iso chain3×chain2 via prime exponents. M3 modular nonD, N5 nonmodular, chain3 distributive noncomplemented. Sertifikat harus menyebut table atau witness spesifik setiap sifat, bukan menghitung elements saja.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-03C, B33-12D, B33-14C, B33-14D, B33-17D, B33-21D; Pemakai: B33-22B, B33-22C, B33-22D, B33-22E; Orientasi: Pemeriksaan Bab pada B33-22E; Catatan: Titik verifikasi Bab: Inverse join mengirimnya0, a, 1 dan operations union/intersection cocok min/max, sehingga representation size3 bukan powerset4.

</details>

<details>
<summary><strong>B. Dossier tiga sifat</strong></summary>

**Catatan:** Counterexamples dan universal proofs tidak saling menggantikan.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Chain3 min/max distributive tetapi middle tidak complemented; M3 table modular/complemented dengan D witness gagal” pada “Dossier tiga sifat”.
- **Poin bahasan:** • bandingkan chain3, M3, N5; • berikan witness complement/distributivity/modularity; • nyatakan positive universal case
- **Definisi & notasi:** Notasi lokal: Chain3, M3, N5.
- **Rumus & prosedur:** 1) Chain3 min/max distributive tetapi middle tidak complemented; M3 table modular/complemented dengan D witness gagal. 2) N5 witness a≤b, c memberi modular failure, sehingga tiga sifat terpisah.
- **Contoh & latihan:** Chain3 distributive noncomplemented, M3 modular complemented nonD, N5 nonmodular.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-14C, B33-14D, B33-17D, B33-21D, B33-22A; Pemakai: B33-22E; Orientasi: Pemeriksaan Bab pada B33-22E; Catatan: Titik verifikasi Bab: Inverse join mengirimnya0, a, 1 dan operations union/intersection cocok min/max, sehingga representation size3 bukan powerset4.

</details>

<details>
<summary><strong>C. Dossier congruence quotient</strong></summary>

**Catatan:** Counterexamples dan universal proofs tidak saling menggantikan.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Min/max class operations independent representatives karena convex blocks” pada “Dossier congruence quotient”.
- **Poin bahasan:** • collapse interval chain3; • hitung classes dan operasi; • buktikan first iso map
- **Definisi & notasi:** Notasi lokal: C3 quotient partition{{0, a}, {1}}.
- **Rumus & prosedur:** 1) Min/max class operations independent representatives karena convex blocks. 2) Map 0, a↦0 dan 1↦1 hom, kernelpair partition dan first iso quotient C2; nonconvex{{0, 1}, {a}} ditolak dengan meet a.
- **Contoh & latihan:** Nonconvex partition harus ditolak sebelum quotient. Divisors12 iso chain3×chain2 via prime exponents. M3 modular nonD, N5 nonmodular, chain3 distributive noncomplemented. Sertifikat harus menyebut table atau witness spesifik setiap sifat, bukan menghitung elements saja.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-09D, B33-14C, B33-14D, B33-17D, B33-21D, B33-22A; Pemakai: B33-22E; Orientasi: Pemeriksaan Bab pada B33-22E; Catatan: Titik verifikasi Bab: Inverse join mengirimnya0, a, 1 dan operations union/intersection cocok min/max, sehingga representation size3 bukan powerset4.

</details>

<details>
<summary><strong>D. Dossier representasi finite</strong></summary>

**Catatan:** Counterexamples dan universal proofs tidak saling menggantikan.

**Brief:**
- **Tujuan:** Pembaca mampu mengenumerasi downsets∅, {a}, {a, 1} dan memeriksa alasannya pada “Dossier representasi finite”.
- **Poin bahasan:** • menghitung J(chain3)={a, 1} dengan a<1; • menulis tiga downsets dan inverse join; • membedakan dari Boolean powerset classification
- **Definisi & notasi:** Notasi lokal: J(C3)={a, 1}, a<1.
- **Rumus & prosedur:** 1) Enumerasi downsets∅, {a}, {a, 1}. 2) Inverse join mengirimnya0, a, 1 dan operations union/intersection cocok min/max, sehingga representation size3 bukan powerset4.
- **Contoh & latihan:** J berurutan menghasilkan 3 downsets, bukan4. Divisors12 iso chain3×chain2 via prime exponents. M3 modular nonD, N5 nonmodular, chain3 distributive noncomplemented. Sertifikat harus menyebut table atau witness spesifik setiap sifat, bukan menghitung elements saja.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-14C, B33-14D, B33-17D, B33-21D, B33-22A; Pemakai: B33-22E; Orientasi: Pemeriksaan Bab pada B33-22E; Catatan: Titik verifikasi Bab: Inverse join mengirimnya0, a, 1 dan operations union/intersection cocok min/max, sehingga representation size3 bukan powerset4.

</details>

<details>
<summary><strong>E. Peta pemilik teori kisi</strong></summary>

**Catatan:** Counterexamples dan universal proofs tidak saling menggantikan.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan lattice order dengan lattice aditif diskret, serta menempatkan Galois connection sebagai adjunction order.
- **Poin bahasan:** • merujuk Boolean equivalence32 dan group sublattices sebagai examples saja; • membatasi Galois connection sebagai order; • tandai lattice kripto berbeda
- **Definisi & notasi:** Notasi lokal: Order lattice versus additive lattice.
- **Rumus & prosedur:** 1) Pisahkan GLB/LUB posets dari discrete additive subgroup Euclidean yang dipakai lattice kripto Buku37. 2) Boolean equivalence tetap32, Galois connection memakai adjunction order, bukan field Galois classification.
- **Contoh & latihan:** Tidak menyamakan order lattice dengan discrete additive lattice Buku37.
- **Batas & asumsi:** L nonempty lattice, atau P poset pada unit order; distributivity, modularity, dan completeness hanya bila dinyatakan.
- **Keterkaitan:** Alat: B33-14C, B33-14D, B33-17D, B33-21D, B33-22A, B33-22B, B33-22C, B33-22D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Dossier kisi, sertifikat dan batas; Catatan: Titik verifikasi Bab: Inverse join mengirimnya0, a, 1 dan operations union/intersection cocok min/max, sehingga representation size3 bukan powerset4.

</details>

</details>

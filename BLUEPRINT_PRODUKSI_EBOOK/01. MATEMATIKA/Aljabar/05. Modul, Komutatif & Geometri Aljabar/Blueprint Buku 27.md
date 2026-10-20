<details>
<summary><h1>Geometri Aljabar: Himpunan Aljabar, Kurva, dan Cincin Koordinat</h1></summary>

**Catatan:** Batas: himpunan aljabar afin, kurva, dan cincin koordinat. Fondasi komutatifnya dirujuk ke Buku 24–25; geometri bilangan menjadi milik cabang Teori Bilangan; kriptografi kurva di Buku 36.

## Metadata Buku

- **fokus:** Geometri Aljabar: Himpunan Aljabar, Kurva, dan Cincin Koordinat
- **level:** S1 GLOBAL
- **posisi:** Aljabar — Rumpun05, Buku27
- **prasyarat:** Buku18 ring/ideal/quotient; B24-08A Hilbert/ACC, B25-04C universal localization; fungsi polynomial serta linear algebra Buku09. Nullstellensatz dibuktikan lokal B27-05A–07F, tidak memakai Chevalley.
- **konvensi:** R komutatif ber-1; modul unital. Ring nol diizinkan, tetapi prima/maximal proper dan domain/field nonnol. Jika R=0 semua modul unital nol; konstruksi bebas/homologi mereduksi ke objek nol. Medan k dan characteristic disebut pada unit terkait.
- **jalur_inti:** Urutan Bab; setiap Brief tujuh label. Alat adalah bekal tersedia, Orientasi memuat rujukan maju/pembacaan lanjutan; bukan prasyarat diam-diam.
- **pengayaan:** Counterexample, map witness dan tugas verifikasi; tidak membuka scheme/sheaf, derived categories, spectral sequences atau kriptografi kurva.
- **tujuan:** ["Titik dipisahkan dari ideal; syarat medan menentukan zero sets yang terlihat.", "Zero set bergantung field dan ideal generated persamaan.", "Ideal vanishing selalu radical, sementara ideal presentasi arbitrary dapat menyimpan nilpoten.", "Closed sets adalah algebraic sets di k^n; ruang tidak biasanya Hausdorff.", "Proof dipilih elementer agar tidak mengimpor Chevalley atau Zorn tersembunyi.", "Maximal ideals polynomial ring atas k algebraically closed tepat ideal titik.", "Rabinowitsch trick menambahkan satu variabel untuk mendeteksi pangkat.", "Ring coordinate klasik reduced karena memakai vanishing ideal, bukan arbitrary defining ideal.", "Irreducibility topologis diterjemahkan ke prime vanishing ideal.", "Finite decomposition closed sets menggunakan ACC ideal tanpa mengambil primary decomposition ulang.", "Regular map global didefinisikan coordinatewise sebagai polynomial functions.", "Panah fungsi berlawanan dengan map titik; dibuktikan dari coordinates.", "Certificate iso memerlukan map dua arah dan dua composites.", "Kernel substitution dibuktikan untuk arbitrary polynomial, bukan sampel parameter.", "Contoh kurva menguji reducibility, parametrization dan inverse polynomial.", "Tangent space diperoleh linearisasi; singularity dibatasi kurva contoh dengan certificate lokal.", "Ring lokal menyimpan fractions yang denominator tidak vanishing pada titik.", "Rational functions memakai fraction field domain; rational maps tidak selalu global morphism.", "Contoh tambahan menguji syarat irreducibility serta informasi ring yang tidak diberikan gambar.", "Tugas akhir menggabungkan seluruh certificate tanpa memasuki kriptografi kurva atau geometri bilangan."]
- **cakupan:** ["Ruang afin dan evaluasi polynomial", "Himpunan aljabar dari persamaan", "Vanishing ideal dan fungsi polynomial", "Topologi Zariski klasik", "Lemma algebraic untuk Nullstellensatz", "Weak Nullstellensatz dengan maximal existence yang tersedia", "Strong Nullstellensatz dan radical", "Cincin koordinat dan data fungsi", "Irreducibility dan domain", "Noetherian topology dan finite components", "Morphism affine melalui polynomial functions", "Pullback dan dualitas affine terbatas", "Isomorfisme dan perubahan koordinat", "Parabola sebagai certificate lengkap", "Kurva bidang dan cusp", "Ruang singgung dari persamaan", "Fungsi lokal dan ring lokal kurva", "Fungsi rational dan opens", "Sertifikat persamaan kurva dan karakteristik", "Penutup: audit medan, ring dan peta"]
- **hasil_belajar:** [["Pembaca mampu menentukan A_k^n=k^n dan koordinat suatu titik.", "Pembaca mampu membuktikan ev_a:k[x1,…,xn]→k unital k-algebra map.", "Pembaca mampu membuktikan ker ev_a=(x1−a1,…,xn−an).", "Pembaca mampu menurunkan m_a maximal karena quotient sama k.", "Pembaca mampu membuktikan algebraically closed field tidak finite."], ["Pembaca mampu menentukan V(F) dengan kuantor semua persamaan.", "Pembaca mampu membuktikan V(F)=V((F)).", "Pembaca mampu membuktikan ∩V(Iλ)=V(sum Iλ).", "Pembaca mampu membuktikan V(I)∪V(J)=V(IJ).", "Pembaca mampu membandingkan V_R(x²+1) dan V_C(x²+1)."], ["Pembaca mampu menentukan semua polynomial vanishing pada X.", "Pembaca mampu membuktikan f^m∈I(X) memaksa f∈I(X).", "Pembaca mampu membuktikan J⊆I(V(J)) dan X⊆V(I(X)).", "Pembaca mampu mendefinisikan algebra k[X] sebagai image restriction polynomial→k^X.", "Pembaca mampu membuktikan x²−x vanishing pada seluruh F2 walau polynomial nonzero.", "Pembaca mampu membedakan k[x]/(x²) dari coordinate ring V(x²)."], ["Pembaca mampu membuktikan keluarga V(I) menjadi closed sets topologi.", "Pembaca mampu mendefinisikan D_X(f)={a∈X:f(a)≠0}.", "Pembaca mampu membuktikan proper closed subset A_k¹ finite bila k infinite.", "Pembaca mampu menolak pemisahan dua titik oleh disjoint nonempty opens.", "Pembaca mampu membuktikan closed subset X berwujud V_X(J) dan f∈k[X] menentukan D_X(f)."], ["Pembaca mampu memisahkan generator transcendental dan algebraic pada field finite type.", "Pembaca mampu membuat generator algebraic integral atas A=k[t1,…,tr,1/f].", "Pembaca mampu membuktikan jika field L=A[b1,…,bs] dengan b_i integral maka A field.", "Pembaca mampu membuktikan k[t1,…,tr,1/f] bukan field untuk r≥1 dan k infinite.", "Pembaca mampu membuktikan field finite generated sebagai k-algebra sama k bila k algebraically closed."], ["Pembaca mampu membuktikan ideal proper J termuat maximal m dengan ACC.", "Pembaca mampu membuktikan polynomial ring modulo maximal sama k.", "Pembaca mampu membuktikan m=(xi−ai) dari citra koordinat di residue field.", "Pembaca mampu menurunkan V(J) nonempty untuk J proper.", "Pembaca mampu membuktikan V(J)=∅ iff1∈J."], ["Pembaca mampu membuktikan √J⊆I(V(J)).", "Pembaca mampu membangun K=(J,1−tf) dan membuktikan V(K)=∅ bila f vanishing pada V(J).", "Pembaca mampu menurunkan f^N∈J dari1∈(J,1−tf).", "Pembaca mampu menggabungkan dua inclusion dan menyatakan semua hypothesis.", "Pembaca mampu menolak equality klasik pada J=(x²+1)⊂R[x].", "Pembaca mampu membuktikan V dan I inverse inclusion-reversing antara radical ideals dan algebraic subsets."], ["Pembaca mampu menetapkan k[X]=k[x]/I(X) dengan interpretasi fungsi.", "Pembaca mampu membaca Y⊆X closed dari ideal coordinate ring.", "Pembaca mampu membuktikan k[X]→k evaluasi a punya kernel maximal.", "Pembaca mampu membuktikan coordinate ring dua sumbu reduced bukan domain.", "Pembaca mampu membuktikan ring fungsi polynomial pada r titik distinct di A¹ adalah k^r."], ["Pembaca mampu membedakan tidak terurai dari sekadar satu equation.", "Pembaca mampu membuktikan X irreducible iff I(X) prima.", "Pembaca mampu menurunkan X irreducible iff k[X] domain.", "Pembaca mampu membuktikan irreducible iff setiap dua nonempty relative opens beririsan.", "Pembaca mampu membuktikan closure U=X bila U nonempty open dan X irreducible."], ["Pembaca mampu membuktikan Zariski closed chains stabil melalui ascending vanishing ideals.", "Pembaca mampu membuktikan setiap nonempty closed set finite union irreducible closed.", "Pembaca mampu membuktikan decomposition irredundant mempunyai components maximal irreducible dan unik.", "Pembaca mampu menghubungkan components dengan minimal primes atas I(X).", "Pembaca mampu mengurai V(xy(x−y)) menjadi tiga components."], ["Pembaca mampu mendefinisikan F:X→Y dengan coordinate functions dari k[X].", "Pembaca mampu membuktikan F(X)⊆Y iff h(f1,…,fm)=0 dalam k[X] untuk semua h∈I(Y).", "Pembaca mampu membuktikan composite morphisms polynomial lewat substitution.", "Pembaca mampu membuktikan preimage closed algebraic di Y closed di X.", "Pembaca mampu menolak reciprocal map A¹→A¹ yang diberi nilai0 di origin sebagai polynomial."], ["Pembaca mampu membangun F*:k[Y]→k[X] dengan h↦h∘F.", "Pembaca mampu membangun F dari ψ:k[Y]→k[X] melalui ψ([yj]).", "Pembaca mampu membuktikan Hom_morph(X,Y)≅Hom_kalg(k[Y],k[X]).", "Pembaca mampu membuktikan (G∘F)*=F*∘G*.", "Pembaca mampu membuktikan Y closed dalam X memberi surjection k[X]→k[Y].", "Pembaca mampu menjelaskan mengapa bijective morphism belum tentu inverse polynomial."], ["Pembaca mampu menentukan F dengan inverse polynomial G.", "Pembaca mampu membuktikan X≅Y iff k[X]≅k[Y] sebagai k-algebras.", "Pembaca mampu membuktikan a↦Aa+b iso A^n bila A invertible.", "Pembaca mampu membuktikan graph F:A^n→A^m algebraic dan iso A^n.", "Pembaca mampu menggunakan domain dan idempotent sebagai invariant affine iso."], ["Pembaca mampu menetapkan φ:k[x,y]→k[t],x↦t,y↦t².", "Pembaca mampu membuktikan setiap f yang φ(f)=0 divisible y−x².", "Pembaca mampu membuktikan k[x,y]/(y−x²)≅k[t] serta I(parabola)=(y−x²).", "Pembaca mampu membuktikan t↦(t,t²) iso line ke parabola.", "Pembaca mampu mengubah problem fungsi parabola menjadi polynomial satu variabel."], ["Pembaca mampu membuktikan V(xy) dua garis dengan ring reduced non-domain.", "Pembaca mampu membangun map t↦(t²,t³) menuju V(y²−x³).", "Pembaca mampu membuktikan k[x,y]/(y²−x³)≅k[t²,t³].", "Pembaca mampu membuktikan pullback k[cusp]→k[t] tidak onto karena t hilang.", "Pembaca mampu mengubah x²+y²=1 ke uv=1 bila char k≠2 dan i∈k."], ["Pembaca mampu mendefinisikan T_aX sebagai v yang memenuhi linear terms semua f∈I(X).", "Pembaca mampu membuktikan gradients generator I(X) cukup untuk tangent constraints.", "Pembaca mampu menghitung tangent dimension parabola1 dan crossing origin2.", "Pembaca mampu menghitung tangent cusp serta membandingkan titik nonzero.", "Pembaca mampu membuktikan a+εv menjadi zero persamaan modε² iff v∈T_aX.", "Pembaca mampu mengidentifikasi dual(m_a/m_a²) dengan tangent melalui evaluation derivative."], ["Pembaca mampu mendefinisikan O_(X,a)=A_(m_a).", "Pembaca mampu membuktikan f/g↦f(a)/g(a) mempunyai kernel m_a A_(m_a).", "Pembaca mampu membuktikan1/t tidak berada k[t]_(t).", "Pembaca mampu mengirim local ring parabola di(c,c²) ke k[t]_(t−c).", "Pembaca mampu membuktikan t=y/x regular pada cusp di semua titik nonzero."], ["Pembaca mampu mendefinisikan k(X)=Frac k[X].", "Pembaca mampu membuktikan f/g terdefinisi pada D_X(g) bila g≠0.", "Pembaca mampu membuktikan D_X(g) iso closed graph z g(x)=1 dalam X×A¹.", "Pembaca mampu mendefinisikan rational map sebagai morphism pada nonempty open modulo agreement pada smaller dense open.", "Pembaca mampu membuktikan cusp dan line birational tanpa global iso."], ["Pembaca mampu membuktikan k[x,y]/(xy−1)≅k[t,t⁻¹].", "Pembaca mampu menolak iso k[t] dan k[t,t⁻¹] sebagai k-algebras melalui units.", "Pembaca mampu membuktikan V(y^p−x^p)=V(y−x) tetapi quotient equation nonreduced.", "Pembaca mampu menghitung quadratic initial form curve y²−x²(x+1) di origin.", "Pembaca mampu memverifikasi image graph t↦(t,t²,t³) dengan kernel(y−x²,z−x³)."], ["Pembaca mampu memilah mana klaim perlu algebraically closed dan mana tidak.", "Pembaca mampu membandingkan parabola, axes dan cusp melalui rings.", "Pembaca mampu membedakan morphism, bijective morphism, iso dan rational map.", "Pembaca mampu mengidentifikasi classical points dengan maximal ideals coordinate algebra tanpa menghapus nonmaximal primes.", "Pembaca mampu memeriksa certificate setiap klaim tanpa mengambil materi cabang lain."]]
- **batas_cakupan:** Batas: himpunan aljabar afin, kurva, dan cincin koordinat. Fondasi komutatifnya dirujuk ke Buku 24–25; geometri bilangan menjadi milik cabang Teori Bilangan; kriptografi kurva di Buku 36.
- **pola_evaluasi:** Sebut ring/medan, domain-codomain, witness, kernel/image dan hypothesis; theorem umum tidak disahkan oleh fixture finite.
- **rujukan:** The Stacks Project, Commutative Algebra, commit a04446e57ec1fbc252a871afcec7752fb2807b14, algebra.tex: localization, spectrum, Ext/Tor dan Nullstellensatz dibaca selektif. Proof elementer dilengkapi lokal; arah Ext pertama memakai precomposition, bukan arah keliru pada snapshot lemma-ext-welldefined. Dokumentasi Macaulay2 hanya pembanding historis, tidak dijalankan. Ledger sumber pembangunan25–27 menjelaskan pembatasan.

## Daftar Bab Buku 27

<details>
<summary><strong>Bab 1: Ruang afin dan evaluasi polynomial</strong></summary>

**Catatan:** Titik dipisahkan dari ideal; syarat medan menentukan zero sets yang terlihat.

**Fokus Bab:** Ruang afin dan evaluasi polynomial
**Capaian Bab:** Pembaca mampu menentukan A_k^n=k^n dan koordinat suatu titik. Pembaca mampu membuktikan ev_a:k[x1,…,xn]→k unital k-algebra map. Pembaca mampu membuktikan ker ev_a=(x1−a1,…,xn−an). Pembaca mampu menurunkan m_a maximal karena quotient sama k. Pembaca mampu membuktikan algebraically closed field tidak finite.
**Batas Bab:** k field; algebraically closed disebut pada theorem yang membutuhkannya.

<details>
<summary><strong>A. Ruang afin sebagai himpunan</strong></summary>

**ID:** B27-01A
**Peran:** fondasi

**Catatan:** Titik klasik ialah tuple scalar.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan A_k^n=k^n dan koordinat suatu titik.
- **Poin bahasan:** • Struktur medan; • Tuple koordinat; • Koordinat titik
- **Definisi & notasi:** a=(a1,…,an)∈k^n.
- **Rumus & prosedur:** Pisahkan xi sebagai variabel dari ai sebagai scalar.
- **Contoh & latihan:** (2,4) pada A_C² memenuhi y=x².
- **Batas & asumsi:** Belum memakai spectrum sebagai definisi titik klasik.
- **Keterkaitan:** Alat: bekal dasar yang disebut pada konteks; Pemakai: B27-01B, B27-01E, B27-11A; Orientasi: tidak dinyatakan; Catatan: Bekal fungsi dan polynomial Buku17.

</details>

<details>
<summary><strong>B. Evaluasi sebagai map algebra</strong></summary>

**ID:** B27-01B
**Peran:** inti

**Catatan:** Evaluasi menghubungkan persamaan dan ideal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ev_a:k[x1,…,xn]→k unital k-algebra map.
- **Poin bahasan:** • Substitusi polynomial; • Pelestarian penjumlahan; • Perkalian unsur
- **Definisi & notasi:** ev_a(f)=f(a).
- **Rumus & prosedur:** Verifikasi pada ekspansi monomial arbitrary.
- **Contoh & latihan:** Pada a=(2,4), x²y+y² bernilai32.
- **Batas & asumsi:** Tidak membuktikan homomorfisme hanya dari satu hitungan.
- **Keterkaitan:** Alat: B27-01A; Pemakai: B27-01C, B27-02A, B27-02B, B27-02D, B27-03A, B27-04B, B27-05A, B27-08E, B27-14A; Orientasi: tidak dinyatakan; Catatan: B27-01A; polynomial Buku17.

</details>

<details>
<summary><strong>C. Kernel evaluasi titik</strong></summary>

**ID:** B27-01C
**Peran:** inti

**Catatan:** Titik memberi maximal ideal secara eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ker ev_a=(x1−a1,…,xn−an).
- **Poin bahasan:** • Identitas telescoping; • Constant remainder; • Kernel peta
- **Definisi & notasi:** f(x)−f(a) ditulisΣ(xi−ai)g_i dengan substitusi variabel satu per satu.
- **Rumus & prosedur:** Gunakan identity x^m−a^m divisible x−a.
- **Contoh & latihan:** Di dua variabel kernel evaluasi(0,0) ialah(x,y).
- **Batas & asumsi:** n finite; tidak memerlukan k algebraically closed.
- **Keterkaitan:** Alat: B27-01B; Pemakai: B27-01D, B27-04C, B27-14B; Orientasi: tidak dinyatakan; Catatan: B27-01B.

</details>

<details>
<summary><strong>D. Maximal ideal dari titik</strong></summary>

**ID:** B27-01D
**Peran:** inti

**Catatan:** Arah titik→maximal tidak membutuhkan closure algebraic.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan m_a maximal karena quotient sama k.
- **Poin bahasan:** • Evaluasi onto; • First iso; • Field quotient
- **Definisi & notasi:** k[x]/m_a≅k via evaluation.
- **Rumus & prosedur:** Constant polynomial menunjukkan onto; pakai criterion B18-18B.
- **Contoh & latihan:** Di R[x],(x²+1) maximal tetapi bukan m_a real.
- **Batas & asumsi:** Tidak mengklaim semua maximal titik sebelum Nullstellensatz.
- **Keterkaitan:** Alat: B27-01C; Pemakai: B27-06C, B27-08C; Orientasi: tidak dinyatakan; Catatan: B27-01C; B18-18B.

</details>

<details>
<summary><strong>E. Medan infinite dari closure algebraic</strong></summary>

**ID:** B27-01E
**Peran:** uji

**Catatan:** Infinitude akan dipakai pada lemma algebraic berikutnya.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan algebraically closed field tidak finite.
- **Poin bahasan:** • Daftar unsur; • Polynomial khusus; • Tanpa akar
- **Definisi & notasi:** Bila k finite, P(T)=∏_(a∈k)(T−a)−1 bernilai−1 pada semua unsur.
- **Rumus & prosedur:** P nonconstant tidak punya akar, contradiction algebraically closed.
- **Contoh & latihan:** Berlaku characteristic apa pun karena−1≠0 di field.
- **Batas & asumsi:** Tidak mengklasifikasi finite fields.
- **Keterkaitan:** Alat: B27-01A; Pemakai: B27-05D, B27-10E, B27-11E; Orientasi: tidak dinyatakan; Catatan: B27-01A.

</details>

</details>

<details>
<summary><strong>Bab 2: Himpunan aljabar dari persamaan</strong></summary>

**Catatan:** Zero set bergantung field dan ideal generated persamaan.

**Fokus Bab:** Himpunan aljabar dari persamaan
**Capaian Bab:** Pembaca mampu menentukan V(F) dengan kuantor semua persamaan. Pembaca mampu membuktikan V(F)=V((F)). Pembaca mampu membuktikan ∩V(Iλ)=V(sum Iλ). Pembaca mampu membuktikan V(I)∪V(J)=V(IJ). Pembaca mampu membandingkan V_R(x²+1) dan V_C(x²+1).
**Batas Bab:** V_k(F)={a:semua f∈F vanishing di a}.

<details>
<summary><strong>A. Zero set keluarga polynomial</strong></summary>

**ID:** B27-02A
**Peran:** fondasi

**Catatan:** Sistem memerlukan semua persamaan sekaligus.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan V(F) dengan kuantor semua persamaan.
- **Poin bahasan:** • Keluarga persamaan; • Simultaneous zeros; • Empty family
- **Definisi & notasi:** V(∅)=k^n;V(1)=∅.
- **Rumus & prosedur:** Gunakan vacuous universal pada keluarga kosong.
- **Contoh & latihan:** V(x,y) di A_k² ialah{(0,0)}.
- **Batas & asumsi:** Tidak menyamakan union persamaan dengan union zero sets.
- **Keterkaitan:** Alat: B27-01B; Pemakai: B27-02B, B27-02E, B27-03A, B27-03C, B27-04A; Orientasi: tidak dinyatakan; Catatan: B27-01B.

</details>

<details>
<summary><strong>B. Mengganti keluarga oleh ideal</strong></summary>

**ID:** B27-02B
**Peran:** inti

**Catatan:** Semua konsekuensi ideal vanishing di titik solusi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan V(F)=V((F)).
- **Poin bahasan:** • Kombinasi polynomial; • Evaluasi polynomial; • Dua inclusion
- **Definisi & notasi:** Setiap g=Σh_i f_i mengevaluasi0 bila semua f_i0.
- **Rumus & prosedur:** Arah balik F⊆(F).
- **Contoh & latihan:** V(x²,xy) sama zero set ideal generated keduanya.
- **Batas & asumsi:** Bukan klaim ideal dapat dipulihkan dari titik.
- **Keterkaitan:** Alat: B27-02A, B27-01B; Pemakai: B27-02C, B27-02D, B27-06D; Orientasi: tidak dinyatakan; Catatan: B27-02A,B27-01B; ideal Buku18.

</details>

<details>
<summary><strong>C. Intersection zero sets</strong></summary>

**ID:** B27-02C
**Peran:** inti

**Catatan:** Logika semua persamaan menghasilkan intersection.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ∩V(Iλ)=V(sum Iλ).
- **Poin bahasan:** • Lingkup kuantor; • Ideal sum; • Infinite family
- **Definisi & notasi:** Titik memenuhi semua ideal iff memenuhi union generator.
- **Rumus & prosedur:** Gunakan B untuk ideal sum.
- **Contoh & latihan:** V(x)∩V(y)=V(x,y).
- **Batas & asumsi:** Arbitrary intersection sah; sum ideal selalu kombinasi finite.
- **Keterkaitan:** Alat: B27-02B; Pemakai: B27-04A; Orientasi: tidak dinyatakan; Catatan: B27-02B.

</details>

<details>
<summary><strong>D. Union dua zero sets</strong></summary>

**ID:** B27-02D
**Peran:** inti

**Catatan:** Union finite memakai product persamaan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan V(I)∪V(J)=V(IJ).
- **Poin bahasan:** • Product nilai field; • Witness di luar; • Dua containment
- **Definisi & notasi:** Jika a di luar kedua zero sets, pilih f∈I,g∈J nonvanishing maka fg(a)≠0.
- **Rumus & prosedur:** Sebaliknya semua product vanishing bila salah satu ideal vanishing.
- **Contoh & latihan:** V(xy)=V(x)∪V(y) dua sumbu.
- **Batas & asumsi:** k field dipakai agar product nonzero tetap nonzero.
- **Keterkaitan:** Alat: B27-02B, B27-01B; Pemakai: B27-04A, B27-09A, B27-09B; Orientasi: tidak dinyatakan; Catatan: B27-02B,B27-01B.

</details>

<details>
<summary><strong>E. Ketergantungan pada medan</strong></summary>

**ID:** B27-02E
**Peran:** uji

**Catatan:** Medan adalah data masalah, bukan dekorasi.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan V_R(x²+1) dan V_C(x²+1).
- **Poin bahasan:** • Field asal; • Akar polynomial; • Empty vs nonempty
- **Definisi & notasi:** V_R kosong;V_C={i,−i}.
- **Rumus & prosedur:** Gunakan kuadrat real≥0 dan factorization kompleks.
- **Contoh & latihan:** Ideal nonunit dapat zero set kosong di R.
- **Batas & asumsi:** Tidak menerapkan Nullstellensatz klasik pada arbitrary field.
- **Keterkaitan:** Alat: B27-02A; Pemakai: B27-07E; Orientasi: tidak dinyatakan; Catatan: B27-02A.

</details>

</details>

<details>
<summary><strong>Bab 3: Vanishing ideal dan fungsi polynomial</strong></summary>

**Catatan:** Ideal vanishing selalu radical, sementara ideal presentasi arbitrary dapat menyimpan nilpoten.

**Fokus Bab:** Vanishing ideal dan fungsi polynomial
**Capaian Bab:** Pembaca mampu menentukan semua polynomial vanishing pada X. Pembaca mampu membuktikan f^m∈I(X) memaksa f∈I(X). Pembaca mampu membuktikan J⊆I(V(J)) dan X⊆V(I(X)). Pembaca mampu mendefinisikan algebra k[X] sebagai image restriction polynomial→k^X. Pembaca mampu membuktikan x²−x vanishing pada seluruh F2 walau polynomial nonzero. Pembaca mampu membedakan k[x]/(x²) dari coordinate ring V(x²).
**Batas Bab:** k field, X subset k^n.

<details>
<summary><strong>A. Definisi I(X)</strong></summary>

**ID:** B27-03A
**Peran:** fondasi

**Catatan:** Zero set kosong memiliki ideal satuan.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan semua polynomial vanishing pada X.
- **Poin bahasan:** • Kuantor titik; • Sifat penutupan; • Ideal vanishing
- **Definisi & notasi:** I(X)={f:f(a)=0 untuk semua a∈X}.
- **Rumus & prosedur:** Closure selisih dan multiplier dari evaluasi.
- **Contoh & latihan:** I(∅)=seluruh polynomial ring.
- **Batas & asumsi:** Tidak memerlukan X algebraic untuk definisi.
- **Keterkaitan:** Alat: B27-01B, B27-02A; Pemakai: B27-03B, B27-03C, B27-03D, B27-07E; Orientasi: tidak dinyatakan; Catatan: B27-01B,B27-02A.

</details>

<details>
<summary><strong>B. Vanishing ideal radical</strong></summary>

**ID:** B27-03B
**Peran:** inti

**Catatan:** Field tidak mempunyai nilpoten nonzero.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan f^m∈I(X) memaksa f∈I(X).
- **Poin bahasan:** • Evaluasi pangkat; • Struktur medan; • Radical ideal
- **Definisi & notasi:** f(a)^m=0 di field⇒f(a)=0.
- **Rumus & prosedur:** Berlaku semua titik sehingga f vanishing.
- **Contoh & latihan:** I({0}) di A_k¹ ialah(x).
- **Batas & asumsi:** Tidak menyatakan semua radical ideals vanishing ideals untuk field umum.
- **Keterkaitan:** Alat: B27-03A, B24-10A; Pemakai: B27-03F, B27-07A, B27-08A; Orientasi: tidak dinyatakan; Catatan: B27-03A; B24-10A.

</details>

<details>
<summary><strong>C. Dua inclusion universal</strong></summary>

**ID:** B27-03C
**Peran:** inti

**Catatan:** Adjunction inclusion belum inverse correspondence.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan J⊆I(V(J)) dan X⊆V(I(X)).
- **Poin bahasan:** • Kuantor silang; • Dua operasi; • Arah inklusi
- **Definisi & notasi:** Setiap persamaan J vanishing pada zero set-nya.
- **Rumus & prosedur:** Periksa dua inclusion langsung tanpa Nullstellensatz.
- **Contoh & latihan:** Di R,J=(x²+1), inclusion pertama strict sampai ring penuh.
- **Batas & asumsi:** Equality memerlukan kondisi tambahan.
- **Keterkaitan:** Alat: B27-02A, B27-03A; Pemakai: B27-07A, B27-07F; Orientasi: tidak dinyatakan; Catatan: B27-02A,B27-03A.

</details>

<details>
<summary><strong>D. Fungsi polynomial pada X</strong></summary>

**ID:** B27-03D
**Peran:** fondasi

**Catatan:** Fungsi dibedakan modulo ideal vanishing, bukan arbitrary J.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan algebra k[X] sebagai image restriction polynomial→k^X.
- **Poin bahasan:** • Pembatasan fungsi; • Pointwise ring; • Kernel I(X)
- **Definisi & notasi:** k[X]≅k[x1,…,xn]/I(X).
- **Rumus & prosedur:** Kernel restriction tepat I(X); first iso.
- **Contoh & latihan:** Pada X={0,1}⊂k, polynomial x² dan x sama fungsi.
- **Batas & asumsi:** k arbitrary untuk definisi; coordinate ring classical memakai ideal vanishing.
- **Keterkaitan:** Alat: B27-03A, B23-07E; Pemakai: B27-03E, B27-03F, B27-04E, B27-08A, B27-11B, B27-12C; Orientasi: tidak dinyatakan; Catatan: B27-03A; B23-07E; first iso ring Buku18.

</details>

<details>
<summary><strong>E. Field dua unsur dan fungsi identik</strong></summary>

**ID:** B27-03E
**Peran:** uji

**Catatan:** Polynomial formal dan fungsi dapat berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan x²−x vanishing pada seluruh F2 walau polynomial nonzero.
- **Poin bahasan:** • Dua unsur; • Evaluasi polynomial; • Polynomial formal
- **Definisi & notasi:** F2={0,1}; polynomial x²−x mempunyai coefficient x² nonzero.
- **Rumus & prosedur:** Evaluasi0²−0=0 dan1²−1=0 mencakup semua unsur, jadi map polynomial ke fungsi F2 tidak injective.
- **Contoh & latihan:** Bandingkan polynomial x dengan x² sebagai dua wakil fungsi sama.
- **Batas & asumsi:** Hanya F2; tidak memakai teori general finite fields Buku22 yang belum dibangun.
- **Keterkaitan:** Alat: B27-03D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-03D.

</details>

<details>
<summary><strong>F. Dua ideal untuk satu underlying set</strong></summary>

**ID:** B27-03F
**Peran:** uji

**Catatan:** Ring presentasi arbitrary bukan otomatis coordinate ring zero set.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan k[x]/(x²) dari coordinate ring V(x²).
- **Poin bahasan:** • Zero set; • Ideal vanishing; • Unsur nilpoten
- **Definisi & notasi:** V(x²)={0};I({0})=(x), jadi k[V(x²)]≅k.
- **Rumus & prosedur:** Kelas x nonzero nilpoten dalam quotient(x²), sehingga quotient itu bukan ring fungsi titik klasik.
- **Contoh & latihan:** Bandingkan thickening algebraic dan underlying set.
- **Batas & asumsi:** Tidak membuka scheme untuk menamai struktur nilpoten.
- **Keterkaitan:** Alat: B27-03B, B27-03D, B24-10F; Pemakai: B27-19C; Orientasi: tidak dinyatakan; Catatan: B27-03B,B27-03D; B24-10F.

</details>

</details>

<details>
<summary><strong>Bab 4: Topologi Zariski klasik</strong></summary>

**Catatan:** Closed sets adalah algebraic sets di k^n; ruang tidak biasanya Hausdorff.

**Fokus Bab:** Topologi Zariski klasik
**Capaian Bab:** Pembaca mampu membuktikan keluarga V(I) menjadi closed sets topologi. Pembaca mampu mendefinisikan D_X(f)={a∈X:f(a)≠0}. Pembaca mampu membuktikan proper closed subset A_k¹ finite bila k infinite. Pembaca mampu menolak pemisahan dua titik oleh disjoint nonempty opens. Pembaca mampu membuktikan closed subset X berwujud V_X(J) dan f∈k[X] menentukan D_X(f).
**Batas Bab:** Tidak mengambil topologi Spec dari Buku25 sebagai definisi ulang.

<details>
<summary><strong>A. Aksioma topologi</strong></summary>

**ID:** B27-04A
**Peran:** inti

**Catatan:** Aksioma topologi berasal dari operasi ideal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan keluarga V(I) menjadi closed sets topologi.
- **Poin bahasan:** • Himpunan kosong; • Seluruh ruang afin; • Irisan himpunan; • Union finite
- **Definisi & notasi:** Gunakan2C/D dan extreme2A.
- **Rumus & prosedur:** Nyatakan open ialah complement closed.
- **Contoh & latihan:** Dari V(x),V(y) bangun opens pada A_k².
- **Batas & asumsi:** Bukan metric topology.
- **Keterkaitan:** Alat: B27-02A, B27-02C, B27-02D; Pemakai: B27-04B, B27-04C, B27-09A; Orientasi: tidak dinyatakan; Catatan: B27-02A,B27-02C,B27-02D.

</details>

<details>
<summary><strong>B. Principal opens pada himpunan</strong></summary>

**ID:** B27-04B
**Peran:** fondasi

**Catatan:** Sama formula tidak menyamakan dua ruang.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan D_X(f)={a∈X:f(a)≠0}.
- **Poin bahasan:** • Himpunan komplemen; • Relative topology; • Basis open utama
- **Definisi & notasi:** D_X(f)=X\V_X(f).
- **Rumus & prosedur:** Tunjukkan intersection D(f)∩D(g)=D(fg).
- **Contoh & latihan:** D_A¹(x)=k\{0}.
- **Batas & asumsi:** Notasi menyerupai D pada Spec tetapi domain adalah titik klasik.
- **Keterkaitan:** Alat: B27-04A, B27-01B; Pemakai: B27-04E, B27-09D, B27-18B; Orientasi: tidak dinyatakan; Catatan: B27-04A,B27-01B.

</details>

<details>
<summary><strong>C. Garis afin infinite cofinite</strong></summary>

**ID:** B27-04C
**Peran:** inti

**Catatan:** Topology garis berbeda dari topology Euclidean.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan proper closed subset A_k¹ finite bila k infinite.
- **Poin bahasan:** • Akar polynomial; • Nonzero ideal; • Finite zeros
- **Definisi & notasi:** Jika V(I) proper, ada nonzero f∈I; zeros f finite.
- **Rumus & prosedur:** Setiap finite set closed melalui product(T−a), jadi topologi cofinite.
- **Contoh & latihan:** A_C¹ dua nonempty opens selalu beririsan.
- **Batas & asumsi:** Prasyarat bound jumlah akar polynomial dari pembagian linear; tidak berlaku discrete untuk infinite k.
- **Keterkaitan:** Alat: B27-04A, B27-01C; Pemakai: B27-04D, B27-09E, B27-11E; Orientasi: tidak dinyatakan; Catatan: B27-04A,B27-01C.

</details>

<details>
<summary><strong>D. Tidak Hausdorff pada garis infinite</strong></summary>

**ID:** B27-04D
**Peran:** uji

**Catatan:** Counterexample terbatas pada garis infinite.

**Brief:**
- **Tujuan:** Pembaca mampu menolak pemisahan dua titik oleh disjoint nonempty opens.
- **Poin bahasan:** • Topologi kofinite; • Infinite field; • Dua titik
- **Definisi & notasi:** Dua cofinite nonempty opens berintersection nonempty.
- **Rumus & prosedur:** Gunakan3C untuk closed finite, bukan intuition gambar.
- **Contoh & latihan:** 0 dan1 di A_C¹ tidak punya disjoint Zariski neighborhoods.
- **Batas & asumsi:** Tidak menyatakan semua affine algebraic sets non-Hausdorff; finite sets dapat discrete.
- **Keterkaitan:** Alat: B27-04C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-04C.

</details>

<details>
<summary><strong>E. Topology subspace dan coordinate functions</strong></summary>

**ID:** B27-04E
**Peran:** inti

**Catatan:** Open dapat dibaca dari fungsi yang terdefinisi pada X.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan closed subset X berwujud V_X(J) dan f∈k[X] menentukan D_X(f).
- **Poin bahasan:** • Wakil modulo I(X); • Relative closed; • Well-defined open
- **Definisi & notasi:** Jika f−g∈I(X),f(a)=g(a) semua a sehingga D_X(f)=D_X(g).
- **Rumus & prosedur:** Angkat fungsi ke polynomial dan gunakan relative topology.
- **Contoh & latihan:** Pada parabola, D_X(y)=D_X(x) bila y=x².
- **Batas & asumsi:** Belum mengasumsikan parabola ring iso; identity nilai cukup.
- **Keterkaitan:** Alat: B27-03D, B27-04B; Pemakai: B27-08B, B27-11D, B27-14E; Orientasi: tidak dinyatakan; Catatan: B27-03D,B27-04B.

</details>

</details>

<details>
<summary><strong>Bab 5: Lemma algebraic untuk Nullstellensatz</strong></summary>

**Catatan:** Proof dipilih elementer agar tidak mengimpor Chevalley atau Zorn tersembunyi.

**Fokus Bab:** Lemma algebraic untuk Nullstellensatz
**Capaian Bab:** Pembaca mampu memisahkan generator transcendental dan algebraic pada field finite type. Pembaca mampu membuat generator algebraic integral atas A=k[t1,…,tr,1/f]. Pembaca mampu membuktikan jika field L=A[b1,…,bs] dengan b_i integral maka A field. Pembaca mampu membuktikan k[t1,…,tr,1/f] bukan field untuk r≥1 dan k infinite. Pembaca mampu membuktikan field finite generated sebagai k-algebra sama k bila k algebraically closed.
**Batas Bab:** k algebraically closed; finite lists; konsep algebraic independence dirumuskan eksplisit.

<details>
<summary><strong>A. Memilih subset bebas algebraic</strong></summary>

**ID:** B27-05A
**Peran:** fondasi

**Catatan:** Maximal di keluarga finite berbeda dari lemma Zorn.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan generator transcendental dan algebraic pada field finite type.
- **Poin bahasan:** • Kebebasan algebraic; • Maximal finite subset; • Algebraic remainder
- **Definisi & notasi:** t1,…,tr algebraically independent bila map k[T]→k[t] injective.
- **Rumus & prosedur:** Dari finite generators field L pilih subset maksimal independent; tiap generator lain algebraic over k(t1,…,tr), sebab dependence dengan subset memberi polynomial equation nonzero dalam generator itu.
- **Contoh & latihan:** Jika r=0 semua generators algebraic over k.
- **Batas & asumsi:** Pemilihan dari finite set tidak memakai general transcendence basis theorem.
- **Keterkaitan:** Alat: B27-01B; Pemakai: B27-05B, B27-05E; Orientasi: tidak dinyatakan; Catatan: B27-01B.

</details>

<details>
<summary><strong>B. Integrality setelah membersihkan denominator</strong></summary>

**ID:** B27-05B
**Peran:** inti

**Catatan:** Satu denominator mengendalikan finite equations.

**Brief:**
- **Tujuan:** Pembaca mampu membuat generator algebraic integral atas A=k[t1,…,tr,1/f].
- **Poin bahasan:** • Monic equation; • Finite denominators; • Satu product
- **Definisi & notasi:** Untuk tiap b algebraic over k(t), monic equation koefisien rational; product f semua denominator membuat koefisien di A.
- **Rumus & prosedur:** Ambil f nonzero; b integral berarti memenuhi monic equation coefficients A.
- **Contoh & latihan:** Contoh b dengan b²=1/t membutuhkan invert t.
- **Batas & asumsi:** Finite generator lists penting; tidak membagi unsur arbitrary tanpa localization.
- **Keterkaitan:** Alat: B27-05A, B25-05D, B25-04A; Pemakai: B27-05C, B27-05D, B27-05E; Orientasi: tidak dinyatakan; Catatan: B27-05A; B25-05D,B25-04A.

</details>

<details>
<summary><strong>C. Finite integral algebra dan field descent</strong></summary>

**ID:** B27-05C
**Peran:** inti

**Catatan:** Field descent diturunkan, bukan dikutip tanpa lemma.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan jika field L=A[b1,…,bs] dengan b_i integral maka A field.
- **Poin bahasan:** • Pangkat terbatas; • Finite module; • Determinant trick; • Inverse equation
- **Definisi & notasi:** Powers below monic degrees span L sebagai A-modul. Untuk c∈L, multiplication c pada finite spanning set memberi monic equation via det(cI−C); gunakan generator1 untuk faithfulness.
- **Rumus & prosedur:** Jika0≠a∈A, a⁻¹ integral: (a⁻¹)^n+c1(a⁻¹)^(n−1)+⋯+cn=0; kali a^(n−1) memberi a⁻¹∈A.
- **Contoh & latihan:** Proof memakai finite spanning, bukan basis yang belum tentu ada.
- **Batas & asumsi:** Jangan menyamakan integral dan algebraic untuk arbitrary base ring; determinant identity dibuktikan via adjugate Buku08.
- **Keterkaitan:** Alat: B27-05B, B23-13D; Pemakai: B27-05E; Orientasi: tidak dinyatakan; Catatan: B27-05B,B23-13D untuk identity adjugate; determinant Buku08.

</details>

<details>
<summary><strong>D. Polynomial localized bukan field bila ada variabel</strong></summary>

**ID:** B27-05D
**Peran:** inti

**Catatan:** Memilih satu linear factor menghalangi field.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan k[t1,…,tr,1/f] bukan field untuk r≥1 dan k infinite.
- **Poin bahasan:** • Pilih c; • Linear factor; • Proper ideal
- **Definisi & notasi:** Pilih c∈k sehingga t1−c tidak membagi f; hanya finitely many c terlarang karena degree t1.
- **Rumus & prosedur:** Evaluasi t1=c memberi quotient k[t2,…,tr,1/f(c,t2,…)] nonzero, maka(t1−c) proper. Karena localization domain injective, t1−c sendiri nonzero, jadi A bukan field.
- **Contoh & latihan:** r=1,f=t1, pilih c=1.
- **Batas & asumsi:** k infinite dari1E; f nonzero dan variabel independent5A.
- **Keterkaitan:** Alat: B27-01E, B27-05B, B25-12B, B25-03F; Pemakai: B27-05E; Orientasi: tidak dinyatakan; Catatan: B27-01E,B27-05B; B25-12B,B25-03F.

</details>

<details>
<summary><strong>E. Zariski lemma dalam konteks yang dibutuhkan</strong></summary>

**ID:** B27-05E
**Peran:** inti

**Catatan:** Lemma ini menutup kebutuhan weak Nullstellensatz secara lokal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan field finite generated sebagai k-algebra sama k bila k algebraically closed.
- **Poin bahasan:** • Subset independent; • Integral finite; • Contradiction r&gt;0
- **Definisi & notasi:** L=k[t,b] field; A=k[t,1/f]⊂L dan L=A[b] karena L=k[t,b] serta1/f∈L.
- **Rumus & prosedur:** B dan C membuat A field; D memaksa r=0. Semua b algebraic over algebraically closed k sehingga b∈k, jadi L=k.
- **Contoh & latihan:** Bedakan finite type sebagai algebra dari finite-dimensional module pada langkah awal.
- **Batas & asumsi:** Tidak memakai constructibility/Chevalley dari proof sumber Stacks; derivasi lokal untuk k algebraically closed saja.
- **Keterkaitan:** Alat: B27-05A, B27-05B, B27-05C, B27-05D; Pemakai: B27-06B, B27-20A; Orientasi: tidak dinyatakan; Catatan: B27-05A,B27-05B,B27-05C,B27-05D.

</details>

</details>

<details>
<summary><strong>Bab 6: Weak Nullstellensatz dengan maximal existence yang tersedia</strong></summary>

**Catatan:** Maximal ideals polynomial ring atas k algebraically closed tepat ideal titik.

**Fokus Bab:** Weak Nullstellensatz dengan maximal existence yang tersedia
**Capaian Bab:** Pembaca mampu membuktikan ideal proper J termuat maximal m dengan ACC. Pembaca mampu membuktikan polynomial ring modulo maximal sama k. Pembaca mampu membuktikan m=(xi−ai) dari citra koordinat di residue field. Pembaca mampu menurunkan V(J) nonempty untuk J proper. Pembaca mampu membuktikan V(J)=∅ iff1∈J.
**Batas Bab:** k algebraically closed; n finite.

<details>
<summary><strong>A. Maximal existence pada polynomial quotient</strong></summary>

**ID:** B27-06A
**Peran:** inti

**Catatan:** Existence mempunyai hypothesis dan ID eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ideal proper J termuat maximal m dengan ACC.
- **Poin bahasan:** • Hilbert Noetherian; • Proper ideals; • Maximal relatif
- **Definisi & notasi:** k[x1,…,xn] Noetherian; keluarga proper ideal pemuat J nonempty dan punya maximal dari ACC.
- **Rumus & prosedur:** Pakai B24-08A,B24-02D; tidak mengutip existence arbitrary dari Buku18.
- **Contoh & latihan:** J=(x²,y) termuat(x,y).
- **Batas & asumsi:** Tidak memakai lemma Zorn; quotient juga Noetherian bila dipilih jalur quotient.
- **Keterkaitan:** Alat: B24-08A, B24-02D, B25-13E; Pemakai: B27-06B, B27-06D; Orientasi: tidak dinyatakan; Catatan: B24-08A,B24-02D; B25-13E.

</details>

<details>
<summary><strong>B. Residue algebra maximal</strong></summary>

**ID:** B27-06B
**Peran:** inti

**Catatan:** Finite type field tidak boleh diasumsikan scalar k sebelum lemma.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan polynomial ring modulo maximal sama k.
- **Poin bahasan:** • Quotient field; • Finite type; • Zariski lemma
- **Definisi & notasi:** L=k[x]/m field finite type k-algebra.
- **Rumus & prosedur:** Gunakan5E untuk L=k dengan struktur k-algebra tetap.
- **Contoh & latihan:** Citra variabel xi adalah scalar ai∈k.
- **Batas & asumsi:** Algebraically closed wajib pada hasil L=k.
- **Keterkaitan:** Alat: B27-06A, B27-05E; Pemakai: B27-06C; Orientasi: tidak dinyatakan; Catatan: B27-06A,B27-05E; B18-18B.

</details>

<details>
<summary><strong>C. Maximal adalah ideal titik</strong></summary>

**ID:** B27-06C
**Peran:** inti

**Catatan:** Weak theorem berbicara maximal, bukan semua titik Spec.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan m=(xi−ai) dari citra koordinat di residue field.
- **Poin bahasan:** • Coordinate images; • Arah inklusi; • Sifat ideal maksimal
- **Definisi & notasi:** xi−ai∈m dan m_a maximal dari1D.
- **Rumus & prosedur:** Karena m_a⊆m dan proper, equality.
- **Contoh & latihan:** Pada C[x,y], setiap maximal mempunyai dua coordinate scalars.
- **Batas & asumsi:** Bukan seluruh prime ideals berbentuk m_a.
- **Keterkaitan:** Alat: B27-06B, B27-01D; Pemakai: B27-06D, B27-20A, B27-20D; Orientasi: tidak dinyatakan; Catatan: B27-06B,B27-01D.

</details>

<details>
<summary><strong>D. Proper ideal memiliki titik nol</strong></summary>

**ID:** B27-06D
**Peran:** inti

**Catatan:** Keberadaan titik mengikuti maximal yang telah dibenarkan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan V(J) nonempty untuk J proper.
- **Poin bahasan:** • Maximal pemuat; • Ideal titik; • Evaluasi pada titik
- **Definisi & notasi:** Pilih m_a⊇J; maka semua f∈J vanish pada a.
- **Rumus & prosedur:** Converse V(J) nonempty⇒J proper karena1 tidak vanishing.
- **Contoh & latihan:** J=(xy−1) mempunyai titik(1,1).
- **Batas & asumsi:** Theorem k algebraically closed; contoh bukan proof umum.
- **Keterkaitan:** Alat: B27-06A, B27-06C, B27-02B; Pemakai: B27-06E; Orientasi: tidak dinyatakan; Catatan: B27-06A,B27-06C,B27-02B.

</details>

<details>
<summary><strong>E. Empty zero set certificate</strong></summary>

**ID:** B27-06E
**Peran:** uji

**Catatan:** Existential certificate tidak sama algoritme komputasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan V(J)=∅ iff1∈J.
- **Poin bahasan:** • Contrapositive weak; • Unsur satuan; • Sertifikat kombinasi ideal
- **Definisi & notasi:** J proper iff ada zero point, jadi empty iff J=ring.
- **Rumus & prosedur:** Mintakan finite combination1=Σh_i f_i bila J generated f_i.
- **Contoh & latihan:** J=(x,xy−1):1=yx−(xy−1).
- **Batas & asumsi:** Tidak memberi algoritme mencari certificate; Gröbner Buku38.
- **Keterkaitan:** Alat: B27-06D; Pemakai: B27-07B; Orientasi: tidak dinyatakan; Catatan: B27-06D.

</details>

</details>

<details>
<summary><strong>Bab 7: Strong Nullstellensatz dan radical</strong></summary>

**Catatan:** Rabinowitsch trick menambahkan satu variabel untuk mendeteksi pangkat.

**Fokus Bab:** Strong Nullstellensatz dan radical
**Capaian Bab:** Pembaca mampu membuktikan √J⊆I(V(J)). Pembaca mampu membangun K=(J,1−tf) dan membuktikan V(K)=∅ bila f vanishing pada V(J). Pembaca mampu menurunkan f^N∈J dari1∈(J,1−tf). Pembaca mampu menggabungkan dua inclusion dan menyatakan semua hypothesis. Pembaca mampu menolak equality klasik pada J=(x²+1)⊂R[x]. Pembaca mampu membuktikan V dan I inverse inclusion-reversing antara radical ideals dan algebraic subsets.
**Batas Bab:** k algebraically closed, polynomial ring dengan finite variables.

<details>
<summary><strong>A. Inclusion radical ke vanishing ideal</strong></summary>

**ID:** B27-07A
**Peran:** inti

**Catatan:** Satu arah tidak cukup untuk equality.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan √J⊆I(V(J)).
- **Poin bahasan:** • Pangkat masuk; • Nilpoten scalar; • Titik arbitrary
- **Definisi & notasi:** f^n∈J⇒f(a)^n=0 pada semua a∈V(J), jadi f(a)=0.
- **Rumus & prosedur:** Ini berlaku field arbitrary, tidak memerlukan closure algebraic.
- **Contoh & latihan:** J=(x²),f=x.
- **Batas & asumsi:** Arah converse belum dibuktikan di unit ini.
- **Keterkaitan:** Alat: B27-03B, B27-03C, B24-10A; Pemakai: B27-07B, B27-07D; Orientasi: tidak dinyatakan; Catatan: B27-03B,B27-03C; B24-10A.

</details>

<details>
<summary><strong>B. Ideal Rabinowitsch</strong></summary>

**ID:** B27-07B
**Peran:** inti

**Catatan:** Variabel baru memaksa inverse yang mustahil di semua zero points.

**Brief:**
- **Tujuan:** Pembaca mampu membangun K=(J,1−tf) dan membuktikan V(K)=∅ bila f vanishing pada V(J).
- **Poin bahasan:** • Variabel baru; • Dua equations; • Kontradiksi asumsi
- **Definisi & notasi:** Jika(a,b) zero K, a∈V(J),f(a)=0 tetapi1−bf(a)=1.
- **Rumus & prosedur:** Pakai weak theorem untuk menyimpulkan1∈K.
- **Contoh & latihan:** J=(x²), f=x, tambahan1−tx.
- **Batas & asumsi:** Theorem weak diterapkan pada n+1 finite variables.
- **Keterkaitan:** Alat: B27-07A, B27-06E; Pemakai: B27-07C; Orientasi: tidak dinyatakan; Catatan: B27-07A,B27-06E.

</details>

<details>
<summary><strong>C. Substitusi inverse dan clear denominator</strong></summary>

**ID:** B27-07C
**Peran:** inti

**Catatan:** Witness denominator memberi pangkat, bukan f∈J langsung.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan f^N∈J dari1∈(J,1−tf).
- **Poin bahasan:** • Finite certificate; • Lokalisasi pada f; • Pembersihan denominator
- **Definisi & notasi:** Tulis1=Σh_i(x,t)g_i(x)+q(x,t)(1−tf),g_i∈J finite; substitute t=1/f di R_f memberi1∈J R_f.
- **Rumus & prosedur:** Contraction criterion B25-06D memberi f^N∈J; bila f=0 immediate.
- **Contoh & latihan:** Tidak meniadakan witness bila f nol-pembagi modulo J.
- **Batas & asumsi:** R=k[x],S pangkat f; hasil juga dapat dilihat dengan mengalikan denominator certificate.
- **Keterkaitan:** Alat: B27-07B, B25-06D, B25-04B; Pemakai: B27-07D; Orientasi: tidak dinyatakan; Catatan: B27-07B; B25-06D,B25-04B.

</details>

<details>
<summary><strong>D. Equality I(V(J))=√J</strong></summary>

**ID:** B27-07D
**Peran:** inti

**Catatan:** Pangkat adalah informasi yang zero set tidak membedakan.

**Brief:**
- **Tujuan:** Pembaca mampu menggabungkan dua inclusion dan menyatakan semua hypothesis.
- **Poin bahasan:** • Arah mudah; • Trik Rabinowitsch; • Finite variables; • Closure field
- **Definisi & notasi:** Strong Nullstellensatz: I(V(J))=√J.
- **Rumus & prosedur:** Gabungkan A–C untuk setiap f; jangan menyimpulkan I(V(J))=J jika J nonradical.
- **Contoh & latihan:** V(x²) sama V(x), tetapi quotient dua ideal berbeda.
- **Batas & asumsi:** k algebraically closed, n finite; tidak berlaku umum di R.
- **Keterkaitan:** Alat: B27-07A, B27-07C; Pemakai: B27-07E, B27-07F, B27-08A, B27-11B, B27-14C, B27-16B, B27-18C, B27-20A; Orientasi: tidak dinyatakan; Catatan: B27-07A,B27-07C.

</details>

<details>
<summary><strong>E. Counterexample real untuk converse</strong></summary>

**ID:** B27-07E
**Peran:** uji

**Catatan:** Hypothesis field tidak boleh dihapus.

**Brief:**
- **Tujuan:** Pembaca mampu menolak equality klasik pada J=(x²+1)⊂R[x].
- **Poin bahasan:** • Empty real zero; • Unit ideal vanishing; • Radical proper
- **Definisi & notasi:** I(V_R(J))=R[x] tetapi√J=J karena quotient R[x]/(x²+1) field.
- **Rumus & prosedur:** Gunakan irreducibility quadratic real dan criterion prime/radical dari Buku18/24.
- **Contoh & latihan:** Tidak menyebut failure karena ideal tak radical; J justru radical.
- **Batas & asumsi:** Field R bukan algebraically closed.
- **Keterkaitan:** Alat: B27-02E, B27-03A, B27-07D, B24-12B; Pemakai: B27-20A; Orientasi: tidak dinyatakan; Catatan: B27-02E,B27-03A,B27-07D; B24-12B.

</details>

<details>
<summary><strong>F. Radical–algebraic set correspondence</strong></summary>

**ID:** B27-07F
**Peran:** inti

**Catatan:** Correspondence memerlukan memilih kelas ideal radical.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan V dan I inverse inclusion-reversing antara radical ideals dan algebraic subsets.
- **Poin bahasan:** • Strong theorem; • Algebraic closure operator; • Dua inverse
- **Definisi & notasi:** Jika X=V(J), V(I(X))=X dari inclusion universal dan strong theorem.
- **Rumus & prosedur:** J radical memberi I(V(J))=J.
- **Contoh & latihan:** Closed inclusions berbalik menjadi ideal inclusions.
- **Batas & asumsi:** Tidak mengganti prime spectrum semua titik dengan maximal point set tanpa penjelasan.
- **Keterkaitan:** Alat: B27-07D, B27-03C; Pemakai: B27-08B, B27-09B, B27-10A, B27-10D; Orientasi: tidak dinyatakan; Catatan: B27-07D,B27-03C.

</details>

</details>

<details>
<summary><strong>Bab 8: Cincin koordinat dan data fungsi</strong></summary>

**Catatan:** Ring coordinate klasik reduced karena memakai vanishing ideal, bukan arbitrary defining ideal.

**Fokus Bab:** Cincin koordinat dan data fungsi
**Capaian Bab:** Pembaca mampu menetapkan k[X]=k[x]/I(X) dengan interpretasi fungsi. Pembaca mampu membaca Y⊆X closed dari ideal coordinate ring. Pembaca mampu membuktikan k[X]→k evaluasi a punya kernel maximal. Pembaca mampu membuktikan coordinate ring dua sumbu reduced bukan domain. Pembaca mampu membuktikan ring fungsi polynomial pada r titik distinct di A¹ adalah k^r.
**Batas Bab:** X algebraic affine; k algebraically closed untuk correspondence ideal-set.

<details>
<summary><strong>A. Definisi coordinate algebra</strong></summary>

**ID:** B27-08A
**Peran:** fondasi

**Catatan:** Vanishing ideal adalah pilihan canonical.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan k[X]=k[x]/I(X) dengan interpretasi fungsi.
- **Poin bahasan:** • Konstruksi hasil bagi; • Pembatasan fungsi; • Ring tanpa nilpoten nonzero
- **Definisi & notasi:** Gunakan restriction03D dan radical03B.
- **Rumus & prosedur:** Tunjukkan nilpoten fungsi harus nol pointwise.
- **Contoh & latihan:** Pada X=V(x²),k[X]=k, bukan dual numbers.
- **Batas & asumsi:** Definisi fungsi sah field umum; theorem correspondence memakai closure.
- **Keterkaitan:** Alat: B27-03D, B27-03B, B27-07D; Pemakai: B27-08B, B27-08C, B27-08D, B27-08E, B27-09C, B27-11A; Orientasi: tidak dinyatakan; Catatan: B27-03D,B27-03B,B27-07D.

</details>

<details>
<summary><strong>B. Ideals fungsi dan closed subsets</strong></summary>

**ID:** B27-08B
**Peran:** inti

**Catatan:** Relative geometry memakai quotient ambient.

**Brief:**
- **Tujuan:** Pembaca mampu membaca Y⊆X closed dari ideal coordinate ring.
- **Poin bahasan:** • Lift ideal; • Containment I(X); • Zero set relatif
- **Definisi & notasi:** Ideal Jbar⊆k[X] berasal J⊇I(X); V_X(Jbar)=V(J)⊆X.
- **Rumus & prosedur:** Bebas wakil karena beda polynomial vanish pada X.
- **Contoh & latihan:** X=V(y−x²),Y ditambah x=0 memberi satu titik.
- **Batas & asumsi:** Radical correspondence pakai7F, bukan semua ideals unik.
- **Keterkaitan:** Alat: B27-08A, B27-07F, B27-04E; Pemakai: B27-12E; Orientasi: tidak dinyatakan; Catatan: B27-08A,B27-07F,B27-04E.

</details>

<details>
<summary><strong>C. Evaluation point pada coordinate ring</strong></summary>

**ID:** B27-08C
**Peran:** inti

**Catatan:** Titik klasik memberi maximal fungsi vanishing.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan k[X]→k evaluasi a punya kernel maximal.
- **Poin bahasan:** • Wakil fungsi; • Onto constants; • Kernel peta
- **Definisi & notasi:** m_a^X={f∈k[X]:f(a)=0}.
- **Rumus & prosedur:** Gunakan1D dan quotient correspondence.
- **Contoh & latihan:** Pada parabola a=(c,c²),kernel generated class x−c.
- **Batas & asumsi:** Tidak semua prime coordinate ring harus maximal.
- **Keterkaitan:** Alat: B27-08A, B27-01D; Pemakai: B27-16F, B27-17A, B27-20D; Orientasi: tidak dinyatakan; Catatan: B27-08A,B27-01D.

</details>

<details>
<summary><strong>D. Reduced tidak berarti domain</strong></summary>

**ID:** B27-08D
**Peran:** uji

**Catatan:** Reduced dan integral memuat quantifier berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan coordinate ring dua sumbu reduced bukan domain.
- **Poin bahasan:** • Ideal radical; • Unsur nol-pembagi; • Dua kelas
- **Definisi & notasi:** k[x,y]/(xy) reduced karena(xy) radical, tetapi[x][y]=0 dan keduanya nonzero.
- **Rumus & prosedur:** Gunakan equality(xy)=(x)∩(y) dan prime components Buku24.
- **Contoh & latihan:** Bandingkan coordinate ring garis k[t] domain.
- **Batas & asumsi:** Algebraically closed untuk menyebut coordinate ring exact dari equation; algebraic quotient statement field arbitrary.
- **Keterkaitan:** Alat: B27-08A, B24-10E, B24-17B; Pemakai: B27-15A, B27-20B; Orientasi: tidak dinyatakan; Catatan: B27-08A; B24-10E,B24-17B.

</details>

<details>
<summary><strong>E. Finite set coordinate algebra</strong></summary>

**ID:** B27-08E
**Peran:** inti

**Catatan:** Interpolation memberi seluruh fungsi finite set.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ring fungsi polynomial pada r titik distinct di A¹ adalah k^r.
- **Poin bahasan:** • Lagrange polynomials; • Evaluation map; • Surjektivitas peta
- **Definisi & notasi:** Untuk distinct a_i, L_i(T)=∏_(j≠i)(T−a_j)/(a_i−a_j) bernilai delta.
- **Rumus & prosedur:** Map evaluation onto k^r; kernel I(X), first iso.
- **Contoh & latihan:** X={0,1} memberi k×k.
- **Batas & asumsi:** r finite; denominator nonzero di field; tidak mengklaim semua fungsi pada infinite X polynomial.
- **Keterkaitan:** Alat: B27-08A, B27-01B; Pemakai: B27-13E; Orientasi: tidak dinyatakan; Catatan: B27-08A,B27-01B.

</details>

</details>

<details>
<summary><strong>Bab 9: Irreducibility dan domain</strong></summary>

**Catatan:** Irreducibility topologis diterjemahkan ke prime vanishing ideal.

**Fokus Bab:** Irreducibility dan domain
**Capaian Bab:** Pembaca mampu membedakan tidak terurai dari sekadar satu equation. Pembaca mampu membuktikan X irreducible iff I(X) prima. Pembaca mampu menurunkan X irreducible iff k[X] domain. Pembaca mampu membuktikan irreducible iff setiap dua nonempty relative opens beririsan. Pembaca mampu membuktikan closure U=X bila U nonempty open dan X irreducible.
**Batas Bab:** X nonempty algebraic; k algebraically closed untuk converse yang memakai I/V.

<details>
<summary><strong>A. Definisi irreducible closed set</strong></summary>

**ID:** B27-09A
**Peran:** fondasi

**Catatan:** Jumlah equation tidak menghitung komponen.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan tidak terurai dari sekadar satu equation.
- **Poin bahasan:** • Himpunan tidak kosong; • Union closed; • Inklusi closed strict
- **Definisi & notasi:** X irreducible bila X=Y∪Z closed relatif memaksa X=Y atau X=Z.
- **Rumus & prosedur:** Tolak dua sumbu sebagai counterexample.
- **Contoh & latihan:** V(xy) satu equation tetapi reducible.
- **Batas & asumsi:** Empty set tidak disebut irreducible.
- **Keterkaitan:** Alat: B27-04A, B27-02D; Pemakai: B27-09B, B27-09D, B27-10B, B27-10C; Orientasi: tidak dinyatakan; Catatan: B27-04A,B27-02D.

</details>

<details>
<summary><strong>B. Prime vanishing ideal iff irreducible</strong></summary>

**ID:** B27-09B
**Peran:** inti

**Catatan:** Bukti dua arah memerlukan witness, bukan slogan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan X irreducible iff I(X) prima.
- **Poin bahasan:** • Product vanishing; • Union zero; • Witness di luar; • Pembuktian arah balik
- **Definisi & notasi:** Jika fg vanish pada X, X⊆V(f)∪V(g) sehingga irreducibility memaksa salah satu vanish. Jika X=Y∪Z proper, pilih f vanish Y tetapi tidak X dan g vanish Z tetapi tidak X memakai ideal-set correspondence.
- **Rumus & prosedur:** Product fg vanish pada X, contradict primacy.
- **Contoh & latihan:** Gunakan strong theorem untuk menjamin witness fungsi pemisah closed proper.
- **Batas & asumsi:** X nonempty; k algebraically closed pada pilihan witness umum.
- **Keterkaitan:** Alat: B27-09A, B27-07F, B27-02D; Pemakai: B27-09C, B27-10D; Orientasi: tidak dinyatakan; Catatan: B27-09A,B27-07F,B27-02D.

</details>

<details>
<summary><strong>C. Coordinate ring domain</strong></summary>

**ID:** B27-09C
**Peran:** inti

**Catatan:** Domain berlaku coordinate ring vanishing.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan X irreducible iff k[X] domain.
- **Poin bahasan:** • Prime ideal; • Quotient domain; • Ideal tetap proper
- **Definisi & notasi:** I(X) prima iff polynomial quotient domain.
- **Rumus & prosedur:** Gunakan B dan criterion prime quotient Buku18.
- **Contoh & latihan:** Parabola akan irreducible setelah ring iso k[t].
- **Batas & asumsi:** k[X] bukan quotient arbitrary nonradical.
- **Keterkaitan:** Alat: B27-09B, B27-08A; Pemakai: B27-10E, B27-13E, B27-18A; Orientasi: tidak dinyatakan; Catatan: B27-09B,B27-08A; prime quotient Buku18.

</details>

<details>
<summary><strong>D. Open subsets nonempty beririsan</strong></summary>

**ID:** B27-09D
**Peran:** inti

**Catatan:** Irreducibility mengendalikan overlaps opens.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan irreducible iff setiap dua nonempty relative opens beririsan.
- **Poin bahasan:** • Himpunan komplemen; • Union closed; • Negasi pernyataan himpunan
- **Definisi & notasi:** Disjoint nonempty opens memberi union dua proper closed X.
- **Rumus & prosedur:** Tulis dua arah dengan de Morgan.
- **Contoh & latihan:** D_X(f) danD_X(g) beririsan bila f,g nonzero pada coordinate domain.
- **Batas & asumsi:** Tidak memakai Hausdorff argument sebagai definisi irreducible.
- **Keterkaitan:** Alat: B27-09A, B27-04B; Pemakai: B27-09E; Orientasi: tidak dinyatakan; Catatan: B27-09A,B27-04B.

</details>

<details>
<summary><strong>E. Dense nonempty open pada irreducible</strong></summary>

**ID:** B27-09E
**Peran:** uji

**Catatan:** Dense tidak berarti tidak ada titik hilang.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan closure U=X bila U nonempty open dan X irreducible.
- **Poin bahasan:** • Closed closure; • Open complement; • Irisan himpunan
- **Definisi & notasi:** Jika closure U proper, complement nonempty open disjoint U, contradiction D.
- **Rumus & prosedur:** Gunakan untuk domain rational maps nanti.
- **Contoh & latihan:** A¹\{0} dense di A¹ infinite.
- **Batas & asumsi:** Tidak menyatakan dense open sama seluruh set.
- **Keterkaitan:** Alat: B27-09D, B27-04C; Pemakai: B27-18B; Orientasi: tidak dinyatakan; Catatan: B27-09D,B27-04C.

</details>

</details>

<details>
<summary><strong>Bab 10: Noetherian topology dan finite components</strong></summary>

**Catatan:** Finite decomposition closed sets menggunakan ACC ideal tanpa mengambil primary decomposition ulang.

**Fokus Bab:** Noetherian topology dan finite components
**Capaian Bab:** Pembaca mampu membuktikan Zariski closed chains stabil melalui ascending vanishing ideals. Pembaca mampu membuktikan setiap nonempty closed set finite union irreducible closed. Pembaca mampu membuktikan decomposition irredundant mempunyai components maximal irreducible dan unik. Pembaca mampu menghubungkan components dengan minimal primes atas I(X). Pembaca mampu mengurai V(xy(x−y)) menjadi tiga components.
**Batas Bab:** k algebraically closed; ambient finite variables.

<details>
<summary><strong>A. Descending chain closed sets</strong></summary>

**ID:** B27-10A
**Peran:** inti

**Catatan:** Noetherian topology memakai DCC closed.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Zariski closed chains stabil melalui ascending vanishing ideals.
- **Poin bahasan:** • I/V reversal; • Teorema Basis Hilbert; • Kondisi rantai naik ideal
- **Definisi & notasi:** X1⊇X2⊇⋯ memberi I(X1)⊆I(X2)⊆⋯ stabil.
- **Rumus & prosedur:** Gunakan7F untuk kembali dari equality ideal ke equality closed.
- **Contoh & latihan:** A_k^n Noetherian topological space.
- **Batas & asumsi:** Tidak menyamakan ring ACC ideal dengan ACC closed; arah berbalik.
- **Keterkaitan:** Alat: B27-07F, B24-08A, B24-02A; Pemakai: B27-10B; Orientasi: tidak dinyatakan; Catatan: B27-07F; B24-08A,B24-02A.

</details>

<details>
<summary><strong>B. Finite irreducible decomposition closed</strong></summary>

**ID:** B27-10B
**Peran:** inti

**Catatan:** Finite union components berasal topological Noetherian.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan setiap nonempty closed set finite union irreducible closed.
- **Poin bahasan:** • Minimal bad closed; • Reducible split; • Strict subsets
- **Definisi & notasi:** Jika ada counterexample, DCC memberi yang minimal; reducible X=Y∪Z dengan dua closed proper yang masing-masing good.
- **Rumus & prosedur:** Gabungkan finite decompositions Y,Z untuk contradiction.
- **Contoh & latihan:** Bukti dual maximal-bad ideal Buku24, bukan pengulangan theorem primary.
- **Batas & asumsi:** DCC minimal-bad principle via descending strict chain; classical choice untuk urutan jika perlu.
- **Keterkaitan:** Alat: B27-10A, B27-09A; Pemakai: B27-10C; Orientasi: tidak dinyatakan; Catatan: B27-10A,B27-09A.

</details>

<details>
<summary><strong>C. Komponen maximal irreducible</strong></summary>

**ID:** B27-10C
**Peran:** inti

**Catatan:** Geometric components unik, embedded primary data berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan decomposition irredundant mempunyai components maximal irreducible dan unik.
- **Poin bahasan:** • Containment finite union; • Induksi irreducibility; • Dua daftar
- **Definisi & notasi:** Irreducible Y⊆union X_i memaksa Y⊆suatu X_i.
- **Rumus & prosedur:** Bandingkan dua finite irredundant decompositions; inclusions dua arah memaksa daftar maximal sama.
- **Contoh & latihan:** Pada dua sumbu components V(x),V(y).
- **Batas & asumsi:** Tidak menyimpulkan primary components algebraic semuanya unik.
- **Keterkaitan:** Alat: B27-10B, B27-09A; Pemakai: B27-10D, B27-10E, B27-15A; Orientasi: tidak dinyatakan; Catatan: B27-10B,B27-09A.

</details>

<details>
<summary><strong>D. Minimal primes dan components</strong></summary>

**ID:** B27-10D
**Peran:** inti

**Catatan:** Minimal primes, bukan semua Ass, membaca components.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan components dengan minimal primes atas I(X).
- **Poin bahasan:** • Inclusion reversal; • Prime irreducible; • Pembalikan maximal dan minimal
- **Definisi & notasi:** Irreducible closed maximal di X sesuai prime ideal minimal pemuat I(X).
- **Rumus & prosedur:** Gunakan9B dan7F.
- **Contoh & latihan:** I=(x²,xy) underlying set V(x) hanya satu component meski associated primes dua.
- **Batas & asumsi:** Embedded associated prime bukan component baru.
- **Keterkaitan:** Alat: B27-10C, B27-09B, B27-07F, B24-18E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-10C,B27-09B,B27-07F; B24-18E.

</details>

<details>
<summary><strong>E. Contoh tiga garis</strong></summary>

**ID:** B27-10E
**Peran:** uji

**Catatan:** Intersection point bukan otomatis component.

**Brief:**
- **Tujuan:** Pembaca mampu mengurai V(xy(x−y)) menjadi tiga components.
- **Poin bahasan:** • Product zeros; • Garis distinct; • Komponen tidak redundant
- **Definisi & notasi:** V(x),V(y),V(x−y) masing-masing line irreducible karena quotient k[t].
- **Rumus & prosedur:** Witness titik nonzero di setiap garis tidak di dua lainnya bila k infinite; k algclosed infinite dari1E.
- **Contoh & latihan:** Origin milik semua components tetapi bukan component keempat.
- **Batas & asumsi:** Tidak menghitung intersection multiplicity di sini.
- **Keterkaitan:** Alat: B27-10C, B27-09C, B27-01E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-10C,B27-09C,B27-01E.

</details>

</details>

<details>
<summary><strong>Bab 11: Morphism affine melalui polynomial functions</strong></summary>

**Catatan:** Regular map global didefinisikan coordinatewise sebagai polynomial functions.

**Fokus Bab:** Morphism affine melalui polynomial functions
**Capaian Bab:** Pembaca mampu mendefinisikan F:X→Y dengan coordinate functions dari k[X]. Pembaca mampu membuktikan F(X)⊆Y iff h(f1,…,fm)=0 dalam k[X] untuk semua h∈I(Y). Pembaca mampu membuktikan composite morphisms polynomial lewat substitution. Pembaca mampu membuktikan preimage closed algebraic di Y closed di X. Pembaca mampu menolak reciprocal map A¹→A¹ yang diberi nilai0 di origin sebagai polynomial.
**Batas Bab:** X⊆k^n,Y⊆k^m algebraic; classical affine setting.

<details>
<summary><strong>A. Definisi polynomial morphism</strong></summary>

**ID:** B27-11A
**Peran:** fondasi

**Catatan:** Codomain equations adalah bagian validasi map.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan F:X→Y dengan coordinate functions dari k[X].
- **Poin bahasan:** • Fungsi koordinat; • Image constraint; • Function classes
- **Definisi & notasi:** F(a)=(f1(a),…,fm(a)),f_i∈k[X], dan semua image di Y.
- **Rumus & prosedur:** Jangan cukup menulis tuple polynomial tanpa memeriksa image equations.
- **Contoh & latihan:** t↦(t,t²) dari A¹ menuju parabola.
- **Batas & asumsi:** Istilah morphism di buku ini global polynomial affine, tidak sheaf-based definition.
- **Keterkaitan:** Alat: B27-08A, B27-01A; Pemakai: B27-11B, B27-11C, B27-11E, B27-12F, B27-15B; Orientasi: tidak dinyatakan; Catatan: B27-08A,B27-01A.

</details>

<details>
<summary><strong>B. Menguji image dengan ideal Y</strong></summary>

**ID:** B27-11B
**Peran:** inti

**Catatan:** Constraint image diterjemahkan ke relations target.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan F(X)⊆Y iff h(f1,…,fm)=0 dalam k[X] untuk semua h∈I(Y).
- **Poin bahasan:** • Substitusi polynomial; • Function equality; • Ideal relasi target
- **Definisi & notasi:** h(F(a))=0 semua a iff substituted function zero.
- **Rumus & prosedur:** Cukup cek generators I(Y) bila tersedia.
- **Contoh & latihan:** Parabola: y−x² setelah substitution t,t² menjadi0.
- **Batas & asumsi:** Tidak memakai arbitrary defining ideal sebagai I(Y) tanpa radical certificate.
- **Keterkaitan:** Alat: B27-11A, B27-03D, B27-07D; Pemakai: B27-11C, B27-11D, B27-12A, B27-12B, B27-13D, B27-18D; Orientasi: tidak dinyatakan; Catatan: B27-11A,B27-03D,B27-07D.

</details>

<details>
<summary><strong>C. Composition morphism</strong></summary>

**ID:** B27-11C
**Peran:** inti

**Catatan:** Substitution menyediakan composition geometric.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan composite morphisms polynomial lewat substitution.
- **Poin bahasan:** • Nested polynomial; • Domain peta; • Image peta
- **Definisi & notasi:** G∘F mempunyai coordinate g_j(f1,…,fm).
- **Rumus & prosedur:** Periksa representatives independent modulo I(X) memakai11B.
- **Contoh & latihan:** A¹→parabola→A¹ projection x composite identity.
- **Batas & asumsi:** Tidak semua set map polynomial.
- **Keterkaitan:** Alat: B27-11A, B27-11B; Pemakai: B27-12D, B27-13A; Orientasi: tidak dinyatakan; Catatan: B27-11A,B27-11B.

</details>

<details>
<summary><strong>D. Morphism continuous</strong></summary>

**ID:** B27-11D
**Peran:** inti

**Catatan:** Continuity adalah konsekuensi polynomial formulas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan preimage closed algebraic di Y closed di X.
- **Poin bahasan:** • Equations pulled back; • Zero sets; • Topologi Zariski
- **Definisi & notasi:** F⁻¹V_Y(J)=V_X({h(f):h∈J}).
- **Rumus & prosedur:** Gunakan evaluasi identity pada setiap a.
- **Contoh & latihan:** Projection parabola→line continuous.
- **Batas & asumsi:** Continuous alone tidak menjamin polynomial morphism; converse tidak diklaim.
- **Keterkaitan:** Alat: B27-11B, B27-04E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-11B,B27-04E.

</details>

<details>
<summary><strong>E. Set map yang bukan polynomial</strong></summary>

**ID:** B27-11E
**Peran:** uji

**Catatan:** Mengisi nilai di titik hilang tidak menghapus denominator.

**Brief:**
- **Tujuan:** Pembaca mampu menolak reciprocal map A¹→A¹ yang diberi nilai0 di origin sebagai polynomial.
- **Poin bahasan:** • Infinite field; • Polynomial identity; • Missing point
- **Definisi & notasi:** Jika p(t)=1/t untuk t≠0, tp(t)−1 punya infinitely many roots, jadi polynomial nol; evaluasi0 memberi−1=0.
- **Rumus & prosedur:** Map reciprocal hanya regular pada punctured line.
- **Contoh & latihan:** k algebraically closed sehingga infinite.
- **Batas & asumsi:** Tidak memakai metric discontinuity untuk membantah polynomial property.
- **Keterkaitan:** Alat: B27-01E, B27-04C, B27-11A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-01E,B27-04C,B27-11A.

</details>

</details>

<details>
<summary><strong>Bab 12: Pullback dan dualitas affine terbatas</strong></summary>

**Catatan:** Panah fungsi berlawanan dengan map titik; dibuktikan dari coordinates.

**Fokus Bab:** Pullback dan dualitas affine terbatas
**Capaian Bab:** Pembaca mampu membangun F*:k[Y]→k[X] dengan h↦h∘F. Pembaca mampu membangun F dari ψ:k[Y]→k[X] melalui ψ([yj]). Pembaca mampu membuktikan Hom_morph(X,Y)≅Hom_kalg(k[Y],k[X]). Pembaca mampu membuktikan (G∘F)*=F*∘G*. Pembaca mampu membuktikan Y closed dalam X memberi surjection k[X]→k[Y]. Pembaca mampu menjelaskan mengapa bijective morphism belum tentu inverse polynomial.
**Batas Bab:** k algebraically closed; k-algebra maps unital dan fixing k.

<details>
<summary><strong>A. Pullback fungsi</strong></summary>

**ID:** B27-12A
**Peran:** inti

**Catatan:** Fungsi ditarik balik, bukan didorong ke depan.

**Brief:**
- **Tujuan:** Pembaca mampu membangun F*:k[Y]→k[X] dengan h↦h∘F.
- **Poin bahasan:** • Prakomposisi peta; • Pelestarian tambah dan kali; • Arah panah
- **Definisi & notasi:** F*([h])=[h(f1,…,fm)].
- **Rumus & prosedur:** 11B menjamin ideal I(Y) terbunuh, sehingga well-defined.
- **Contoh & latihan:** Parametrization parabola memberi[x]↦t,[y]↦t².
- **Batas & asumsi:** Arah X→Y menghasilkan algebra map Y→X.
- **Keterkaitan:** Alat: B27-11B, B23-07D; Pemakai: B27-12B, B27-12C, B27-12E, B27-14A; Orientasi: tidak dinyatakan; Catatan: B27-11B; B23-07D.

</details>

<details>
<summary><strong>B. Map algebra menentukan coordinates</strong></summary>

**ID:** B27-12B
**Peran:** inti

**Catatan:** Generator ring target menentukan seluruh map titik.

**Brief:**
- **Tujuan:** Pembaca mampu membangun F dari ψ:k[Y]→k[X] melalui ψ([yj]).
- **Poin bahasan:** • Generators coordinate; • Image relations; • Evaluasi fungsi
- **Definisi & notasi:** f_j=ψ([y_j]); untuk semua h∈I(Y),h(f)=ψ([h])=0.
- **Rumus & prosedur:** Evaluasi pada a memastikan F(a)∈Y.
- **Contoh & latihan:** Map k[u]→k[t],u↦t² memberi square map.
- **Batas & asumsi:** Map harus k-algebra, bukan ring map yang mengubah scalar k.
- **Keterkaitan:** Alat: B27-12A, B27-11B; Pemakai: B27-12C; Orientasi: tidak dinyatakan; Catatan: B27-12A,B27-11B.

</details>

<details>
<summary><strong>C. Dua konstruksi inverse</strong></summary>

**ID:** B27-12C
**Peran:** inti

**Catatan:** Dualitas dibuktikan pada generators dan evaluations.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Hom_morph(X,Y)≅Hom_kalg(k[Y],k[X]).
- **Poin bahasan:** • Coordinate recovery; • Generator recovery; • Keunikan peta
- **Definisi & notasi:** Mulai F, pullback coordinate memulihkan f_j; mulai ψ, generators memulihkan ψ.
- **Rumus & prosedur:** Equality fungsi di k[X] sama pointwise pada X dari3D.
- **Contoh & latihan:** Tidak membutuhkan menyebut scheme equivalence.
- **Batas & asumsi:** Affine algebraic sets classical dan global polynomial maps saja.
- **Keterkaitan:** Alat: B27-12A, B27-12B, B27-03D; Pemakai: B27-12D, B27-12F, B27-13B; Orientasi: tidak dinyatakan; Catatan: B27-12A,B27-12B,B27-03D.

</details>

<details>
<summary><strong>D. Composition berbalik</strong></summary>

**ID:** B27-12D
**Peran:** inti

**Catatan:** Contravariance adalah konsekuensi composition fungsi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan (G∘F)*=F*∘G*.
- **Poin bahasan:** • Domain dan codomain; • Prakomposisi peta; • Peta identitas
- **Definisi & notasi:** h∘G∘F=(h∘G)∘F.
- **Rumus & prosedur:** Tulis domain algebra dari setiap composite.
- **Contoh & latihan:** Projection dan parametrization parabola akan memberi inverse pullbacks.
- **Batas & asumsi:** Tidak menukar urutan formula matrix tanpa type.
- **Keterkaitan:** Alat: B27-12C, B27-11C; Pemakai: B27-13B; Orientasi: tidak dinyatakan; Catatan: B27-12C,B27-11C.

</details>

<details>
<summary><strong>E. Closed inclusion menjadi quotient map</strong></summary>

**ID:** B27-12E
**Peran:** inti

**Catatan:** Closed inclusion lebih kuat dari injective point map.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Y closed dalam X memberi surjection k[X]→k[Y].
- **Poin bahasan:** • Vanishing ideals; • Pembatasan fungsi; • Konstruksi hasil bagi
- **Definisi & notasi:** I(X)⊆I(Y), jadi quotient polynomial ring memberi map onto.
- **Rumus & prosedur:** Kernel ideal fungsi X vanishing pada Y.
- **Contoh & latihan:** Origin di parabola memberi quotient k[t]→k,t↦0.
- **Batas & asumsi:** Tidak mengatakan arbitrary injective morphism memberi surjection ring.
- **Keterkaitan:** Alat: B27-12A, B27-08B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-12A,B27-08B.

</details>

<details>
<summary><strong>F. Membedakan bijeksi dan iso</strong></summary>

**ID:** B27-12F
**Peran:** uji

**Catatan:** Algebra map dapat mendeteksi inverse yang hilang.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa bijective morphism belum tentu inverse polynomial.
- **Poin bahasan:** • Inverse set; • Coordinate ring; • Kriteria isomorfisme
- **Definisi & notasi:** Iso memerlukan inverse morphism, bukan hanya inverse function set.
- **Rumus & prosedur:** Siapkan cusp normalization Bab15 yang bijective tetapi algebra map tidak onto.
- **Contoh & latihan:** Tidak menebak iso dari cardinality titik.
- **Batas & asumsi:** Cusp example memakai characteristic0 pada pembahasan tangent; bijective parametrization sendiri semua field algclosed.
- **Keterkaitan:** Alat: B27-12C, B27-11A; Pemakai: B27-13A, B27-15B, B27-15D; Orientasi: tidak dinyatakan; Catatan: B27-12C,B27-11A.

</details>

</details>

<details>
<summary><strong>Bab 13: Isomorfisme dan perubahan koordinat</strong></summary>

**Catatan:** Certificate iso memerlukan map dua arah dan dua composites.

**Fokus Bab:** Isomorfisme dan perubahan koordinat
**Capaian Bab:** Pembaca mampu menentukan F dengan inverse polynomial G. Pembaca mampu membuktikan X≅Y iff k[X]≅k[Y] sebagai k-algebras. Pembaca mampu membuktikan a↦Aa+b iso A^n bila A invertible. Pembaca mampu membuktikan graph F:A^n→A^m algebraic dan iso A^n. Pembaca mampu menggunakan domain dan idempotent sebagai invariant affine iso.
**Batas Bab:** Coordinate algebra tetap k-algebra, scalar field sama.

<details>
<summary><strong>A. Definisi affine isomorphism</strong></summary>

**ID:** B27-13A
**Peran:** fondasi

**Catatan:** Inverse harus berada kelas morphism yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan F dengan inverse polynomial G.
- **Poin bahasan:** • Dua morphisms; • Dua composites; • Domain dan codomain
- **Definisi & notasi:** GF=id_X,FG=id_Y.
- **Rumus & prosedur:** Verifikasi pada points atau coordinate generators dengan12C.
- **Contoh & latihan:** Translation A¹,t↦t+a inverse t−a.
- **Batas & asumsi:** Bijective saja tidak cukup.
- **Keterkaitan:** Alat: B27-12F, B27-11C; Pemakai: B27-13B, B27-13C, B27-13D, B27-14D, B27-20C; Orientasi: tidak dinyatakan; Catatan: B27-12F,B27-11C.

</details>

<details>
<summary><strong>B. Criterion ring iso</strong></summary>

**ID:** B27-13B
**Peran:** inti

**Catatan:** Algebraic certificate dan geometric certificate setara di lingkup affine.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan X≅Y iff k[X]≅k[Y] sebagai k-algebras.
- **Poin bahasan:** • Pullback fungsi; • Inverse algebra map; • Rekonstruksi morphism
- **Definisi & notasi:** Iso morphism memberi inverse pullbacks; iso algebras memberi inverse morphisms lewat12B/C.
- **Rumus & prosedur:** Composition reversal tidak mengganggu identity.
- **Contoh & latihan:** Parabola ring k[t] akan memberi iso line.
- **Batas & asumsi:** Field k fixed; abstract ring iso tidak otomatis cukup.
- **Keterkaitan:** Alat: B27-13A, B27-12C, B27-12D; Pemakai: B27-13E, B27-15D, B27-19B; Orientasi: tidak dinyatakan; Catatan: B27-13A,B27-12C,B27-12D.

</details>

<details>
<summary><strong>C. Automorphism linear affine</strong></summary>

**ID:** B27-13C
**Peran:** inti

**Catatan:** Bukan semua automorphisms harus linear.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan a↦Aa+b iso A^n bila A invertible.
- **Poin bahasan:** • Matrix inverse; • Constant shift; • Polynomial inverse
- **Definisi & notasi:** Inverse x↦A⁻¹(x−b).
- **Rumus & prosedur:** Cek dua composites; semua coefficients di k.
- **Contoh & latihan:** Shear(x,y)↦(x,y+x²) juga iso dengan inverse(x,y−x²), walau nonlinear.
- **Batas & asumsi:** Untuk shear gunakan substitution terpisah, bukan formula linear inverse.
- **Keterkaitan:** Alat: B27-13A; Pemakai: B27-15E; Orientasi: tidak dinyatakan; Catatan: B27-13A; matrices Buku08.

</details>

<details>
<summary><strong>D. Graph polynomial sebagai closed subset</strong></summary>

**ID:** B27-13D
**Peran:** inti

**Catatan:** Persamaan graph memberi inverse coordinate projection.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan graph F:A^n→A^m algebraic dan iso A^n.
- **Poin bahasan:** • Equations y_j−f_j(x); • Peta proyeksi; • Peta invers
- **Definisi & notasi:** Graph defined oleh y_j=f_j(x).
- **Rumus & prosedur:** Map x↦(x,F(x)),inverse projection, cek composites.
- **Contoh & latihan:** Graph t↦t² ialah parabola.
- **Batas & asumsi:** Graph bukan semua bijective projections dari arbitrary closed sets.
- **Keterkaitan:** Alat: B27-13A, B27-11B; Pemakai: B27-19E; Orientasi: tidak dinyatakan; Catatan: B27-13A,B27-11B.

</details>

<details>
<summary><strong>E. Invariant ring untuk menolak iso</strong></summary>

**ID:** B27-13E
**Peran:** uji

**Catatan:** Satu invariant berbeda cukup menolak iso.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan domain dan idempotent sebagai invariant affine iso.
- **Poin bahasan:** • Ring iso; • Ring domain; • Product idempotent
- **Definisi & notasi:** Domain k[t] tidak isomorphic k×k karena latter punya nonzero zero divisors/idempotent nontrivial.
- **Rumus & prosedur:** Ring iso menjaga equations e²=e dan ab=0.
- **Contoh & latihan:** Line tidak iso dua titik.
- **Batas & asumsi:** Tidak mengklaim daftar invariant ini complete classification.
- **Keterkaitan:** Alat: B27-13B, B27-08E, B27-09C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-13B,B27-08E,B27-09C.

</details>

</details>

<details>
<summary><strong>Bab 14: Parabola sebagai certificate lengkap</strong></summary>

**Catatan:** Kernel substitution dibuktikan untuk arbitrary polynomial, bukan sampel parameter.

**Fokus Bab:** Parabola sebagai certificate lengkap
**Capaian Bab:** Pembaca mampu menetapkan φ:k[x,y]→k[t],x↦t,y↦t². Pembaca mampu membuktikan setiap f yang φ(f)=0 divisible y−x². Pembaca mampu membuktikan k[x,y]/(y−x²)≅k[t] serta I(parabola)=(y−x²). Pembaca mampu membuktikan t↦(t,t²) iso line ke parabola. Pembaca mampu mengubah problem fungsi parabola menjadi polynomial satu variabel.
**Batas Bab:** k algebraically closed untuk coordinate ring set; algebraic quotient iso sah semua field.

<details>
<summary><strong>A. Map substitution ke k[t]</strong></summary>

**ID:** B27-14A
**Peran:** fondasi

**Catatan:** Satu hitungan belum menentukan kernel.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan φ:k[x,y]→k[t],x↦t,y↦t².
- **Poin bahasan:** • Citra generator; • Algebra map; • Surjektivitas peta
- **Definisi & notasi:** Map onto karena t image x.
- **Rumus & prosedur:** Hitung φ(x²y+y²)=2t⁴.
- **Contoh & latihan:** Di characteristic2 hasil0; jangan mengasumsikan2≠0.
- **Batas & asumsi:** Formula symbolic sah semua characteristic.
- **Keterkaitan:** Alat: B27-01B, B27-12A; Pemakai: B27-14B; Orientasi: tidak dinyatakan; Catatan: B27-01B,B27-12A.

</details>

<details>
<summary><strong>B. Kernel tepat(y−x²)</strong></summary>

**ID:** B27-14B
**Peran:** inti

**Catatan:** Remainder menunjukkan seluruh kernel.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan setiap f yang φ(f)=0 divisible y−x².
- **Poin bahasan:** • Monic division y; • Remainder k[x]; • Identifikasi remainder
- **Definisi & notasi:** Untuk f=Σa_j(x)y^j, identity y^j−x^(2j) divisible y−x² memberi f=q(y−x²)+r(x),r=f(x,x²).
- **Rumus & prosedur:** φ(f)=r(t); jika0, seluruh coefficients r nol, maka kernel tepat ideal.
- **Contoh & latihan:** Monic division coefficient ring k[x] tidak membutuhkan field k[x].
- **Batas & asumsi:** Tidak memakai Gröbner basis untuk certificate ini.
- **Keterkaitan:** Alat: B27-14A, B27-01C; Pemakai: B27-14C, B27-15C, B27-19E; Orientasi: tidak dinyatakan; Catatan: B27-14A,B27-01C; identity selisih pangkat, bukan pembagian field pada coefficient ring k[x].

</details>

<details>
<summary><strong>C. Ring quotient dan coordinate ring</strong></summary>

**ID:** B27-14C
**Peran:** inti

**Catatan:** Dua klaim mempunyai hypothesis field berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan k[x,y]/(y−x²)≅k[t] serta I(parabola)=(y−x²).
- **Poin bahasan:** • First iso; • Domain quotient; • Strong theorem
- **Definisi & notasi:** Kernel B memberi iso; ideal prima sehingga radical, lalu7D memberi vanishing ideal sama.
- **Rumus & prosedur:** Inverse k[t]→quotient mengirim t ke[x].
- **Contoh & latihan:** Tulis relation[y]=[x]².
- **Batas & asumsi:** k algebraically closed untuk I(V) equality; quotient iso field arbitrary.
- **Keterkaitan:** Alat: B27-14B, B27-07D; Pemakai: B27-14D, B27-16A, B27-17D, B27-18A, B27-20B; Orientasi: tidak dinyatakan; Catatan: B27-14B,B27-07D; prime quotient Buku18.

</details>

<details>
<summary><strong>D. Parametrization dan projection inverse</strong></summary>

**ID:** B27-14D
**Peran:** inti

**Catatan:** Set parametrization di sini punya inverse morphism eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan t↦(t,t²) iso line ke parabola.
- **Poin bahasan:** • Image equation; • Peta proyeksi; • Dua composites
- **Definisi & notasi:** Inverse(a,b)↦a karena b=a² pada parabola.
- **Rumus & prosedur:** Cek polynomial coordinates dan composites.
- **Contoh & latihan:** Titik(−2,4) kembali−2.
- **Batas & asumsi:** Bukan cukup bijective; kedua maps polynomial.
- **Keterkaitan:** Alat: B27-14C, B27-13A; Pemakai: B27-14E; Orientasi: tidak dinyatakan; Catatan: B27-14C,B27-13A.

</details>

<details>
<summary><strong>E. Fungsi dan principal opens parabola</strong></summary>

**ID:** B27-14E
**Peran:** uji

**Catatan:** Iso memindahkan tugas fungsi tanpa menggambar ulang.

**Brief:**
- **Tujuan:** Pembaca mampu mengubah problem fungsi parabola menjadi polynomial satu variabel.
- **Poin bahasan:** • Ring transport; • Akar fungsi; • Himpunan terbuka
- **Definisi & notasi:** Function[x+y] menjadi t+t².
- **Rumus & prosedur:** Zero points parameter t=0,−1; di char2 kedua tetap0,1 distinct.
- **Contoh & latihan:** D_X(y) sesuai D_A¹(t) karena y=t².
- **Batas & asumsi:** Jika roots coincide pada fungsi lain, gunakan radical untuk zero sets.
- **Keterkaitan:** Alat: B27-14D, B27-04E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-14D,B27-04E.

</details>

</details>

<details>
<summary><strong>Bab 15: Kurva bidang dan cusp</strong></summary>

**Catatan:** Contoh kurva menguji reducibility, parametrization dan inverse polynomial.

**Fokus Bab:** Kurva bidang dan cusp
**Capaian Bab:** Pembaca mampu membuktikan V(xy) dua garis dengan ring reduced non-domain. Pembaca mampu membangun map t↦(t²,t³) menuju V(y²−x³). Pembaca mampu membuktikan k[x,y]/(y²−x³)≅k[t²,t³]. Pembaca mampu membuktikan pullback k[cusp]→k[t] tidak onto karena t hilang. Pembaca mampu mengubah x²+y²=1 ke uv=1 bila char k≠2 dan i∈k.
**Batas Bab:** Kurva bidang di sini V(f) dengan f nonconstant nonzero; tidak membangun genus/dimensi umum.

<details>
<summary><strong>A. Dua sumbu sebagai reducible curve</strong></summary>

**ID:** B27-15A
**Peran:** inti

**Catatan:** Reducible curve berbeda dari thickened component.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan V(xy) dua garis dengan ring reduced non-domain.
- **Poin bahasan:** • Komponen irreducible; • Konstruksi hasil bagi; • Perpotongan dua garis
- **Definisi & notasi:** Rujuk8D dan10C; kedua components line.
- **Rumus & prosedur:** Jelaskan origin intersection, bukan embedded component tambahan.
- **Contoh & latihan:** Bandingkan primary embedded contoh B24-18E.
- **Batas & asumsi:** Tidak mengulang proof ideal monomial Buku24.
- **Keterkaitan:** Alat: B27-08D, B27-10C, B24-18E; Pemakai: B27-16C; Orientasi: tidak dinyatakan; Catatan: B27-08D,B27-10C; B24-18E.

</details>

<details>
<summary><strong>B. Parametrization cusp</strong></summary>

**ID:** B27-15B
**Peran:** inti

**Catatan:** Rational inverse pada open belum inverse global.

**Brief:**
- **Tujuan:** Pembaca mampu membangun map t↦(t²,t³) menuju V(y²−x³).
- **Poin bahasan:** • Persamaan kurva; • Image peta; • Inverse set
- **Definisi & notasi:** Jika x≠0, t=y/x memberi t²=x,t³=y; bila x=0 maka y=0,t=0.
- **Rumus & prosedur:** Jadi bijective pada points cusp, dengan t=0 pada origin.
- **Contoh & latihan:** Gunakan y²=x³ untuk identity quotient saat x≠0.
- **Batas & asumsi:** Bukti set sah field apa pun; tidak menyatakan inverse polynomial.
- **Keterkaitan:** Alat: B27-11A, B27-12F; Pemakai: B27-15C, B27-16D, B27-17E; Orientasi: tidak dinyatakan; Catatan: B27-11A,B27-12F.

</details>

<details>
<summary><strong>C. Kernel cusp dan subalgebra</strong></summary>

**ID:** B27-15C
**Peran:** inti

**Catatan:** Parity exponent memberi kernel universal, bukan sampel t.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan k[x,y]/(y²−x³)≅k[t²,t³].
- **Poin bahasan:** • Monic division y; • Dua jenis pangkat; • Independen monomial
- **Definisi & notasi:** Reduksi berulang y²=x³ pada setiap monomial memberi remainder a(x)+yb(x), yang tersubstitusi a(t²)+t³b(t²).
- **Rumus & prosedur:** Even exponents2i dan odd exponents3+2j disjoint; equality0 memaksa a=b=0.
- **Contoh & latihan:** Image tepat subalgebra generated t²,t³.
- **Batas & asumsi:** Statement quotient field arbitrary; coordinate ring set pakai algclosed dan prime/radical.
- **Keterkaitan:** Alat: B27-15B, B27-14B; Pemakai: B27-15D, B27-16D, B27-17E, B27-18E; Orientasi: tidak dinyatakan; Catatan: B27-15B,B27-14B.

</details>

<details>
<summary><strong>D. Bijective cusp map bukan iso</strong></summary>

**ID:** B27-15D
**Peran:** uji

**Catatan:** Bijeksi tertentu tidak cukup untuk iso.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pullback k[cusp]→k[t] tidak onto karena t hilang.
- **Poin bahasan:** • Semigroup exponent; • Tidak ada t¹; • Iso criterion
- **Definisi & notasi:** Subalgebra k[t²,t³] hanya memakai exponents0 dan≥2.
- **Rumus & prosedur:** Linear independence monomials membuat t di luar image.
- **Contoh & latihan:** Map point bijective15B tidak punya inverse polynomial.
- **Batas & asumsi:** Tidak membuktikan cusp tidak abstract iso line lewat map lain di unit ini; singularity nanti memberi invariant tambahan.
- **Keterkaitan:** Alat: B27-15C, B27-13B, B27-12F; Pemakai: B27-20B, B27-20C; Orientasi: tidak dinyatakan; Catatan: B27-15C,B27-13B,B27-12F.

</details>

<details>
<summary><strong>E. Circle complex dan bentuk persamaan</strong></summary>

**ID:** B27-15E
**Peran:** uji

**Catatan:** Characteristic mengubah perubahan koordinat yang sah.

**Brief:**
- **Tujuan:** Pembaca mampu mengubah x²+y²=1 ke uv=1 bila char k≠2 dan i∈k.
- **Poin bahasan:** • Linear substitution; • Syarat characteristic medan; • Peta invers
- **Definisi & notasi:** u=x+iy,v=x−iy memberi uv=x²+y².
- **Rumus & prosedur:** Inverse x=(u+v)/2,y=(u−v)/(2i).
- **Contoh & latihan:** Curve iso hyperbola uv=1, coordinate ring Laurent k[u,u⁻¹].
- **Batas & asumsi:** k algclosed char≠2; jangan pakai formula pembagian2 pada char2.
- **Keterkaitan:** Alat: B27-13C, B25-05D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-13C; B25-05D.

</details>

</details>

<details>
<summary><strong>Bab 16: Ruang singgung dari persamaan</strong></summary>

**Catatan:** Tangent space diperoleh linearisasi; singularity dibatasi kurva contoh dengan certificate lokal.

**Fokus Bab:** Ruang singgung dari persamaan
**Capaian Bab:** Pembaca mampu mendefinisikan T_aX sebagai v yang memenuhi linear terms semua f∈I(X). Pembaca mampu membuktikan gradients generator I(X) cukup untuk tangent constraints. Pembaca mampu menghitung tangent dimension parabola1 dan crossing origin2. Pembaca mampu menghitung tangent cusp serta membandingkan titik nonzero. Pembaca mampu membuktikan a+εv menjadi zero persamaan modε² iff v∈T_aX. Pembaca mampu mengidentifikasi dual(m_a/m_a²) dengan tangent melalui evaluation derivative.
**Batas Bab:** k algebraically closed, characteristic0 untuk kriteria kurva yang dipakai di Bab ini.

<details>
<summary><strong>A. Linearisasi di titik</strong></summary>

**ID:** B27-16A
**Peran:** fondasi

**Catatan:** Tangent memakai vanishing ideal, bukan gambar saja.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan T_aX sebagai v yang memenuhi linear terms semua f∈I(X).
- **Poin bahasan:** • Derivative polynomial; • Semua relations; • Vector subspace
- **Definisi & notasi:** T_aX={v:Σ_j ∂f/∂x_j(a)v_j=0 semua f∈I(X)}.
- **Rumus & prosedur:** Buktikan closure vector via homogeneous linear constraints.
- **Contoh & latihan:** Pada parabola a=(c,c²),constraint v_y−2c v_x=0.
- **Batas & asumsi:** Tidak memakai arbitrary nonradical defining ideal tanpa I(X) certificate.
- **Keterkaitan:** Alat: B27-14C; Pemakai: B27-16B, B27-16E; Orientasi: tidak dinyatakan; Catatan: B27-14C; derivative polynomial dan linear algebra Buku09.

</details>

<details>
<summary><strong>B. Cukup cek generator ideal</strong></summary>

**ID:** B27-16B
**Peran:** inti

**Catatan:** Radicalization harus ditetapkan sebelum linearization.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan gradients generator I(X) cukup untuk tangent constraints.
- **Poin bahasan:** • Product rule; • Generator combination; • Nilai nol
- **Definisi & notasi:** Jika f=Σh_i g_i,df(a)=Σh_i(a)dg_i(a) karena g_i(a)=0.
- **Rumus & prosedur:** Jadi kernel Jacobian generator sama definition A.
- **Contoh & latihan:** Untuk principal parabola satu row(−2c,1).
- **Batas & asumsi:** Generators ideal vanishing, bukan hanya persamaan dengan zero set sama.
- **Keterkaitan:** Alat: B27-16A, B27-07D; Pemakai: B27-16C, B27-16D, B27-16F, B27-19C; Orientasi: tidak dinyatakan; Catatan: B27-16A,B27-07D.

</details>

<details>
<summary><strong>C. Tangent parabola dan dua sumbu</strong></summary>

**ID:** B27-16C
**Peran:** inti

**Catatan:** Tangent dimension dapat melonjak pada crossing.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung tangent dimension parabola1 dan crossing origin2.
- **Poin bahasan:** • Jacobian row; • Rank Jacobian; • Dimensi kernel
- **Definisi & notasi:** Parabola gradient(−2x,1) selalu rank1. xy gradient(y,x) nol di origin.
- **Rumus & prosedur:** Di titik nonzero tiap sumbu rank1.
- **Contoh & latihan:** Origin crossing tangent seluruh k² meski dua branches satu-dimensional.
- **Batas & asumsi:** Kriteria singular curve dibatasi contoh dengan generically1-dimensional parameter pieces.
- **Keterkaitan:** Alat: B27-16B, B27-15A; Pemakai: B27-19D; Orientasi: tidak dinyatakan; Catatan: B27-16B,B27-15A.

</details>

<details>
<summary><strong>D. Cusp singular di origin</strong></summary>

**ID:** B27-16D
**Peran:** inti

**Catatan:** Syarat characteristic menjaga derivative certificate.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung tangent cusp serta membandingkan titik nonzero.
- **Poin bahasan:** • Gradient(−3x²,2y); • Titik origin; • Rank Jacobian
- **Definisi & notasi:** Di origin Jacobian nol sehingga tangent k²; pada nonzero cusp rank1 di char0.
- **Rumus & prosedur:** Gunakan kernel equation15C sebagai ideal vanishing.
- **Contoh & latihan:** Generic open cusp iso punctured line dari15B setelah menginvert x.
- **Batas & asumsi:** Tidak mengklaim Jacobian criterion arbitrary characteristic tanpa proof.
- **Keterkaitan:** Alat: B27-16B, B27-15C, B27-15B; Pemakai: B27-19D; Orientasi: tidak dinyatakan; Catatan: B27-16B,B27-15C,B27-15B.

</details>

<details>
<summary><strong>E. Dual numbers menjelaskan tangent vectors</strong></summary>

**ID:** B27-16E
**Peran:** inti

**Catatan:** First-order deformation memotret tangent tanpa analisis limit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan a+εv menjadi zero persamaan modε² iff v∈T_aX.
- **Poin bahasan:** • Taylor order1; • ε²=0; • Relasi persamaan
- **Definisi & notasi:** f(a+εv)=f(a)+εΣ∂f(a)v.
- **Rumus & prosedur:** Ekspansi monomial memberi identity; karena f(a)=0, syarat tepat linearized constraints.
- **Contoh & latihan:** Untuk cusp origin semua v lolos first-order equation.
- **Batas & asumsi:** Ini penggunaan ring dual numbers, bukan pembukaan scheme functor points umum.
- **Keterkaitan:** Alat: B27-16A, B23-18A; Pemakai: B27-16F; Orientasi: tidak dinyatakan; Catatan: B27-16A; B23-18A.

</details>

<details>
<summary><strong>F. Intrinsic m/m² sebagai cotangent</strong></summary>

**ID:** B27-16F
**Peran:** inti

**Catatan:** Tangent dimension menjadi invariant ring lokal, bukan sekadar embedding.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi dual(m_a/m_a²) dengan tangent melalui evaluation derivative.
- **Poin bahasan:** • Derivation at a; • Product rule; • Linear dual
- **Definisi & notasi:** v memberi ℓ([f])=df(a)v untuk f∈m_a; product dua vanishing functions punya derivative0.
- **Rumus & prosedur:** Converse linear ℓ menentukan v_j=ℓ([xj−aj]); expansion polynomial modulo m² memberi semua values, constraints I(X) memastikan well-defined.
- **Contoh & latihan:** Dimension m/m² invariant algebra iso, sehingga cusp origin tangent2 bukan smooth line tangent1.
- **Batas & asumsi:** Finite generators coordinate algebra; no general smoothness theorem claimed.
- **Keterkaitan:** Alat: B27-16B, B27-16E, B27-08C; Pemakai: B27-17D, B27-20B; Orientasi: tidak dinyatakan; Catatan: B27-16B,B27-16E,B27-08C.

</details>

</details>

<details>
<summary><strong>Bab 17: Fungsi lokal dan ring lokal kurva</strong></summary>

**Catatan:** Ring lokal menyimpan fractions yang denominator tidak vanishing pada titik.

**Fokus Bab:** Fungsi lokal dan ring lokal kurva
**Capaian Bab:** Pembaca mampu mendefinisikan O_(X,a)=A_(m_a). Pembaca mampu membuktikan f/g↦f(a)/g(a) mempunyai kernel m_a A_(m_a). Pembaca mampu membuktikan1/t tidak berada k[t]_(t). Pembaca mampu mengirim local ring parabola di(c,c²) ke k[t]_(t−c). Pembaca mampu membuktikan t=y/x regular pada cusp di semua titik nonzero.
**Batas Bab:** X irreducible classical affine, A=k[X] domain; a∈X.

<details>
<summary><strong>A. Localization di maximal titik</strong></summary>

**ID:** B27-17A
**Peran:** fondasi

**Catatan:** Denominator menghindari ideal titik.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan O_(X,a)=A_(m_a).
- **Poin bahasan:** • Nonvanishing denominator; • Local ring; • Ideal maksimal
- **Definisi & notasi:** Unsur f/g dengan g(a)≠0.
- **Rumus & prosedur:** Pakai konstruksi B25-08D, bukan membangun fraction relation ulang.
- **Contoh & latihan:** Line di0 memberi k[t]_(t).
- **Batas & asumsi:** Ini model ring lokal affine, tidak membangun sheaf.
- **Keterkaitan:** Alat: B27-08C, B25-08D; Pemakai: B27-17B, B27-17C, B27-17D, B27-17E; Orientasi: tidak dinyatakan; Catatan: B27-08C; B25-08D.

</details>

<details>
<summary><strong>B. Nilai fungsi lokal</strong></summary>

**ID:** B27-17B
**Peran:** inti

**Catatan:** Residue map berbeda dari equality fractions.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan f/g↦f(a)/g(a) mempunyai kernel m_a A_(m_a).
- **Poin bahasan:** • Universal evaluation; • Unit denominator; • Nilai residue
- **Definisi & notasi:** Evaluation A→k mengirim g∉m_a ke unit.
- **Rumus & prosedur:** Perluas via universal localization; kernel fractions numerator vanishing.
- **Contoh & latihan:** 1/(1+t) regular di0 dan bernilai1.
- **Batas & asumsi:** Nilai residue tidak menentukan seluruh fungsi lokal.
- **Keterkaitan:** Alat: B27-17A, B25-04B, B25-09A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-17A; B25-04B,B25-09A.

</details>

<details>
<summary><strong>C. Fungsi rational tidak regular di semua titik</strong></summary>

**ID:** B27-17C
**Peran:** uji

**Catatan:** Certificate nonregular memeriksa semua fractions.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan1/t tidak berada k[t]_(t).
- **Poin bahasan:** • Domain fraction equality; • Keterbagian integer; • Denominator value
- **Definisi & notasi:** Jika1/t=f/g,g(0)≠0 maka g=tf sehingga g(0)=0 contradiction.
- **Rumus & prosedur:** Gunakan cross product sah karena domain.
- **Contoh & latihan:** 1/t regular pada semua a≠0.
- **Batas & asumsi:** Tidak menilai regularity dari satu expression jika ada pembatalan; argument menolak semua wakil.
- **Keterkaitan:** Alat: B27-17A, B25-02D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-17A; B25-02D.

</details>

<details>
<summary><strong>D. Parabola local ring transport</strong></summary>

**ID:** B27-17D
**Peran:** inti

**Catatan:** Global iso membawa struktur lokal.

**Brief:**
- **Tujuan:** Pembaca mampu mengirim local ring parabola di(c,c²) ke k[t]_(t−c).
- **Poin bahasan:** • Iso ring; • Maximal transport; • Universal property
- **Definisi & notasi:** Ring iso14C mengirim m_a ke(t−c).
- **Rumus & prosedur:** Formula fractions menjaga denominator nonvanishing dan punya inverse.
- **Contoh & latihan:** Tangent dimension1 sesuai cotangent dimension di semua titik.
- **Batas & asumsi:** Tidak mengklaim semua curve local rings PID tanpa hypothesis.
- **Keterkaitan:** Alat: B27-14C, B27-17A, B27-16F; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-14C,B27-17A,B27-16F.

</details>

<details>
<summary><strong>E. Cusp open inverse menjadi regular lokal</strong></summary>

**ID:** B27-17E
**Peran:** inti

**Catatan:** Kegagalan inverse terkonsentrasi di singular point.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan t=y/x regular pada cusp di semua titik nonzero.
- **Poin bahasan:** • Denominator x; • Himpunan terbuka; • Inverse morphism
- **Definisi & notasi:** Pada cusp nonzero x≠0, jadi y/x∈local ring.
- **Rumus & prosedur:** Di origin tidak ada expression local untuk parameter t: jika t=f(t²,t³)/g(t²,t³) dengan g(0)≠0, ruas t g punya coefficient t nonzero sedangkan f tidak.
- **Contoh & latihan:** Cusp map inverse regular di punctured cusp tetapi tidak di origin.
- **Batas & asumsi:** Gunakan embedding A⊂k[t] dari15C dan coefficient comparison.
- **Keterkaitan:** Alat: B27-17A, B27-15C, B27-15B; Pemakai: B27-18E; Orientasi: tidak dinyatakan; Catatan: B27-17A,B27-15C,B27-15B.

</details>

</details>

<details>
<summary><strong>Bab 18: Fungsi rational dan opens</strong></summary>

**Catatan:** Rational functions memakai fraction field domain; rational maps tidak selalu global morphism.

**Fokus Bab:** Fungsi rational dan opens
**Capaian Bab:** Pembaca mampu mendefinisikan k(X)=Frac k[X]. Pembaca mampu membuktikan f/g terdefinisi pada D_X(g) bila g≠0. Pembaca mampu membuktikan D_X(g) iso closed graph z g(x)=1 dalam X×A¹. Pembaca mampu mendefinisikan rational map sebagai morphism pada nonempty open modulo agreement pada smaller dense open. Pembaca mampu membuktikan cusp dan line birational tanpa global iso.
**Batas Bab:** X irreducible, A=k[X] domain; k algebraically closed.

<details>
<summary><strong>A. Field fungsi</strong></summary>

**ID:** B27-18A
**Peran:** fondasi

**Catatan:** Irreducibility menjamin domain yang dibutuhkan.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan k(X)=Frac k[X].
- **Poin bahasan:** • Ring domain; • Pecahan dalam domain; • Ring asal
- **Definisi & notasi:** Regular polynomial functions masuk field secara injective.
- **Rumus & prosedur:** Pakai field fractions sebagai bekal; tidak ulang konstruksi domain lengkap.
- **Contoh & latihan:** k(parabola)≅k(t).
- **Batas & asumsi:** Frac untuk reducible coordinate ring tidak disebut field tanpa modifikasi.
- **Keterkaitan:** Alat: B27-09C, B27-14C, B25-05E; Pemakai: B27-18B; Orientasi: tidak dinyatakan; Catatan: B27-09C,B27-14C,B25-05E; teori Frac lebih luas milik Buku19.

</details>

<details>
<summary><strong>B. Rational function pada principal open</strong></summary>

**ID:** B27-18B
**Peran:** inti

**Catatan:** Domain of definition adalah bagian data representasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan f/g terdefinisi pada D_X(g) bila g≠0.
- **Poin bahasan:** • Dense open; • Fraction equality; • Evaluasi pada titik
- **Definisi & notasi:** g nonzero sebagai fungsi berarti D(g) nonempty;9E memberi dense.
- **Rumus & prosedur:** Dua fractions equal dalam field memberi nilai sama di overlap denominator nonzero.
- **Contoh & latihan:** 1/x pada line minus0.
- **Batas & asumsi:** Tidak mengeklaim equality field menentukan nilai di zeros denominator.
- **Keterkaitan:** Alat: B27-18A, B27-09E, B27-04B; Pemakai: B27-18C, B27-18D; Orientasi: tidak dinyatakan; Catatan: B27-18A,B27-09E,B27-04B.

</details>

<details>
<summary><strong>C. Coordinate algebra principal open sebagai affine model</strong></summary>

**ID:** B27-18C
**Peran:** inti

**Catatan:** Open dapat diberi affine model tanpa sheaf theory.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan D_X(g) iso closed graph z g(x)=1 dalam X×A¹.
- **Poin bahasan:** • Tambahan inverse variable; • Peta proyeksi; • Formula inverse
- **Definisi & notasi:** Y={(a,b):a∈X,bg(a)=1}; projection Y→D_X(g) inverse a↦(a,1/g(a)).
- **Rumus & prosedur:** Pada open, regular coordinates dimaknai locally fractions; algebra A[z]/(zg−1)≅A_g lewat universal property.
- **Contoh & latihan:** G_m=A¹\0 mempunyai ring Laurent.
- **Batas & asumsi:** g≠0 di domain A. Pada open, morphism diartikan coordinate locally fractions, perluasan eksplisit dari morphism affine global Bab11. Equality presentation ideal dengan full vanishing memakai domain A_g dan strong theorem; bukan asumsi set-only.
- **Keterkaitan:** Alat: B27-18B, B27-07D, B25-04C; Pemakai: B27-18D, B27-19A; Orientasi: tidak dinyatakan; Catatan: B27-18B,B27-07D; B25-04C.

</details>

<details>
<summary><strong>D. Rational map dan equivalence domain</strong></summary>

**ID:** B27-18D
**Peran:** fondasi

**Catatan:** Istilah morphism diperluas eksplisit untuk opens.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan rational map sebagai morphism pada nonempty open modulo agreement pada smaller dense open.
- **Poin bahasan:** • Domain open; • Coordinates fractions; • Pembuktian ekuivalensi
- **Definisi & notasi:** Untuk affine target, tuple rational functions yang memenuhi relations di field memberi map pada common denominator open.
- **Rumus & prosedur:** Finite denominators product nonzero domain memastikan open nonempty.
- **Contoh & latihan:** Reciprocal line memiliki domain D(t), bukan seluruh line.
- **Batas & asumsi:** Definisi morphism pada open di sini via local fractions sebagaimana18B/C, bukan global polynomial restriction saja.
- **Keterkaitan:** Alat: B27-18B, B27-18C, B27-11B; Pemakai: B27-18E, B27-20C; Orientasi: tidak dinyatakan; Catatan: B27-18B,B27-18C,B27-11B.

</details>

<details>
<summary><strong>E. Birational cusp dan line</strong></summary>

**ID:** B27-18E
**Peran:** inti

**Catatan:** Sama function field lebih lemah dari sama affine ring.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan cusp dan line birational tanpa global iso.
- **Poin bahasan:** • Function field; • Punctured opens; • Rational inverse
- **Definisi & notasi:** k(t²,t³)=k(t) karena t=t³/t².
- **Rumus & prosedur:** Parametrization dan y/x inverse pada x≠0,t≠0.
- **Contoh & latihan:** Local failure di origin17E menjelaskan mengapa birational tidak iso.
- **Batas & asumsi:** Tidak memasukkan classification birational curves atau genus.
- **Keterkaitan:** Alat: B27-15C, B27-17E, B27-18D; Pemakai: B27-20C; Orientasi: tidak dinyatakan; Catatan: B27-15C,B27-17E,B27-18D.

</details>

</details>

<details>
<summary><strong>Bab 19: Sertifikat persamaan kurva dan karakteristik</strong></summary>

**Catatan:** Contoh tambahan menguji syarat irreducibility serta informasi ring yang tidak diberikan gambar.

**Fokus Bab:** Sertifikat persamaan kurva dan karakteristik
**Capaian Bab:** Pembaca mampu membuktikan k[x,y]/(xy−1)≅k[t,t⁻¹]. Pembaca mampu menolak iso k[t] dan k[t,t⁻¹] sebagai k-algebras melalui units. Pembaca mampu membuktikan V(y^p−x^p)=V(y−x) tetapi quotient equation nonreduced. Pembaca mampu menghitung quadratic initial form curve y²−x²(x+1) di origin. Pembaca mampu memverifikasi image graph t↦(t,t²,t³) dengan kernel(y−x²,z−x³).
**Batas Bab:** k algebraically closed; syarat characteristic dinyatakan per contoh.

<details>
<summary><strong>A. Hyperbola sebagai torus satu dimensi</strong></summary>

**ID:** B27-19A
**Peran:** inti

**Catatan:** Inverse coordinate mengubah algebra global.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan k[x,y]/(xy−1)≅k[t,t⁻¹].
- **Poin bahasan:** • Generator inverse; • Map dua arah; • Kernel peta
- **Definisi & notasi:** x↦t,y↦t⁻¹, inverse t↦[x],t⁻¹↦[y].
- **Rumus & prosedur:** Relation[x][y]=1 memberi algebra map inverse; composites fix generators.
- **Contoh & latihan:** Hyperbola iso punctured line dalam pengertian affine model18C.
- **Batas & asumsi:** Tidak menyamakan dengan entire line karena unit groups berbeda.
- **Keterkaitan:** Alat: B27-18C, B25-05D; Pemakai: B27-19B; Orientasi: tidak dinyatakan; Catatan: B27-18C; B25-05D.

</details>

<details>
<summary><strong>B. Line bukan hyperbola</strong></summary>

**ID:** B27-19B
**Peran:** uji

**Catatan:** Units memberi invariant selain zero divisors.

**Brief:**
- **Tujuan:** Pembaca mampu menolak iso k[t] dan k[t,t⁻¹] sebagai k-algebras melalui units.
- **Poin bahasan:** • Unit polynomial; • Unit nonconstant; • Iso invariant
- **Definisi & notasi:** Units k[t] tepat k×; t unit Laurent tetapi bukan scalar.
- **Rumus & prosedur:** Jika k-algebra iso dari Laurent ke polynomial, image t scalar unit dan map tidak injective karena t−c nonzero.
- **Contoh & latihan:** Jadi hyperbola tidak affine iso line.
- **Batas & asumsi:** k-algebra map fixes k; abstract ring argument perlu konteks berbeda.
- **Keterkaitan:** Alat: B27-19A, B27-13B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-19A,B27-13B.

</details>

<details>
<summary><strong>C. Persamaan pangkat dalam characteristic p</strong></summary>

**ID:** B27-19C
**Peran:** uji

**Catatan:** Radicalization mencegah tangent palsu dari equation nonreduced.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan V(y^p−x^p)=V(y−x) tetapi quotient equation nonreduced.
- **Poin bahasan:** • Freshman identity; • Radical ideal; • Vanishing ideal
- **Definisi & notasi:** Di char p,y^p−x^p=(y−x)^p.
- **Rumus & prosedur:** Underlying set line; coordinate ring klasik quotient(y−x), bukan quotient power.
- **Contoh & latihan:** Gradient equation power semuanya0, sehingga tidak boleh dipakai untuk tangent classical line.
- **Batas & asumsi:** p prime characteristic field; Bab16 memakai ideal vanishing.
- **Keterkaitan:** Alat: B27-03F, B27-16B, B24-10F; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-03F,B27-16B; B24-10F.

</details>

<details>
<summary><strong>D. Node dengan dua tangent directions</strong></summary>

**ID:** B27-19D
**Peran:** inti

**Catatan:** Branch direction bukan bukti component decomposition.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung quadratic initial form curve y²−x²(x+1) di origin.
- **Poin bahasan:** • Constant/linear terms; • Quadratic part; • Faktor linear
- **Definisi & notasi:** Di char0, initial degree2 ialah y²−x²=(y−x)(y+x).
- **Rumus & prosedur:** Gradient origin0 sehingga tangent vector space k²; dua linear factors hanya tangent-cone directions, bukan dua components curve otomatis.
- **Contoh & latihan:** Bandingkan crossing axes yang benar-benar reducible.
- **Batas & asumsi:** Tidak mengklaim global irreducibility dari gambar node; tangent cone berbeda dari tangent space.
- **Keterkaitan:** Alat: B27-16C, B27-16D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-16C,B27-16D.

</details>

<details>
<summary><strong>E. Eliminasi melalui substitusi bukan Gröbner</strong></summary>

**ID:** B27-19E
**Peran:** uji

**Catatan:** Certificate khusus tidak mengklaim algoritme elimination umum.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi image graph t↦(t,t²,t³) dengan kernel(y−x²,z−x³).
- **Poin bahasan:** • Successive monic reduction; • Remainder k[x]; • Surjektivitas peta
- **Definisi & notasi:** Kurangi f oleh y−x² dan z−x³; remainder r(x), substitution memberi r(t).
- **Rumus & prosedur:** Kernel tepat dua relations; quotient k[t].
- **Contoh & latihan:** Bandingkan cusp yang tidak mempunyai coordinate t langsung.
- **Batas & asumsi:** Metode khusus graph; algoritme Gröbner umum tetap Buku38.
- **Keterkaitan:** Alat: B27-14B, B27-13D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-14B,B27-13D.

</details>

</details>

<details>
<summary><strong>Bab 20: Penutup: audit medan, ring dan peta</strong></summary>

**Catatan:** Tugas akhir menggabungkan seluruh certificate tanpa memasuki kriptografi kurva atau geometri bilangan.

**Fokus Bab:** Penutup: audit medan, ring dan peta
**Capaian Bab:** Pembaca mampu memilah mana klaim perlu algebraically closed dan mana tidak. Pembaca mampu membandingkan parabola, axes dan cusp melalui rings. Pembaca mampu membedakan morphism, bijective morphism, iso dan rational map. Pembaca mampu mengidentifikasi classical points dengan maximal ideals coordinate algebra tanpa menghapus nonmaximal primes. Pembaca mampu memeriksa certificate setiap klaim tanpa mengambil materi cabang lain.
**Batas Bab:** Classical affine geometry; no schemes, genus, projective geometry lengkap.

<details>
<summary><strong>A. Checklist Nullstellensatz</strong></summary>

**ID:** B27-20A
**Peran:** uji

**Catatan:** Syarat field wajib ikut pernyataan akhir.

**Brief:**
- **Tujuan:** Pembaca mampu memilah mana klaim perlu algebraically closed dan mana tidak.
- **Poin bahasan:** • Easy inclusion; • Weak existence; • Radical equality; • Contoh penyangkal
- **Definisi & notasi:** J⊆I(V(J)) selalu; I(V(J))=√J memakai k algclosed finite variables.
- **Rumus & prosedur:** Minta proof chain5E→6C→7D dan counterexample real7E.
- **Contoh & latihan:** Tidak memakai sumber Stacks yang menyebut Chevalley sebagai bekal tak diberikan.
- **Batas & asumsi:** Proof lokal Zariski lemma dan ACC disediakan; triangulasi teoretis kedua belum diklaim.
- **Keterkaitan:** Alat: B27-05E, B27-06C, B27-07D, B27-07E; Pemakai: B27-20E; Orientasi: tidak dinyatakan; Catatan: B27-05E,B27-06C,B27-07D,B27-07E.

</details>

<details>
<summary><strong>B. Checklist tiga kurva</strong></summary>

**ID:** B27-20B
**Peran:** uji

**Catatan:** Tiga contoh menguji tiga pertanyaan berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan parabola, axes dan cusp melalui rings.
- **Poin bahasan:** • Ring domain; • Kurva yang reducible; • Bijective noniso
- **Definisi & notasi:** Parabola k[t]; axes k[x,y]/xy reduced non-domain; cusp k[t²,t³] domain dengan normalization map noniso.
- **Rumus & prosedur:** Minta map/kernel atau invariant yang menjustifikasi setiap baris.
- **Contoh & latihan:** Tangent cusp origin2 dari16D/F memberi invariant lokal terhadap line.
- **Batas & asumsi:** Tidak menebak dari sketsa atau jumlah equations.
- **Keterkaitan:** Alat: B27-14C, B27-08D, B27-15D, B27-16F; Pemakai: B27-20E; Orientasi: tidak dinyatakan; Catatan: B27-14C,B27-08D,B27-15D,B27-16F.

</details>

<details>
<summary><strong>C. Checklist jenis map</strong></summary>

**ID:** B27-20C
**Peran:** uji

**Catatan:** Satu kata map tidak cukup menentukan kelasnya.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan morphism, bijective morphism, iso dan rational map.
- **Poin bahasan:** • Global functions; • Peta invers; • Dense domain
- **Definisi & notasi:** Parametrization cusp bijective morphism noniso; reciprocal line rational non-global; parabola parametrization iso.
- **Rumus & prosedur:** Tuliskan domain, codomain dan pullback direction setiap map.
- **Contoh & latihan:** Inverse cusp di punctured open tidak memperbaiki origin.
- **Batas & asumsi:** Tidak menyamakan function-field iso dengan coordinate-ring iso.
- **Keterkaitan:** Alat: B27-13A, B27-15D, B27-18D, B27-18E; Pemakai: B27-20E; Orientasi: tidak dinyatakan; Catatan: B27-13A,B27-15D,B27-18D,B27-18E.

</details>

<details>
<summary><strong>D. Jembatan Spec dan points</strong></summary>

**ID:** B27-20D
**Peran:** inti

**Catatan:** Classical points bukan seluruh prime spectrum.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi classical points dengan maximal ideals coordinate algebra tanpa menghapus nonmaximal primes.
- **Poin bahasan:** • Weak theorem; • Quotient ideals; • Generic primes
- **Definisi & notasi:** Max k[X] sesuai a∈X dari6C; Spec k[X] juga berisi nonmaximal primes, misalnya0 pada irreducible positive-dimensional examples.
- **Rumus & prosedur:** Pada line, prime0 generic di Spec tetapi bukan point tuple baru di A_k¹.
- **Contoh & latihan:** Topology closed classical berasal restrict V pada maximal points.
- **Batas & asumsi:** Tidak membangun scheme/sheaf; Spec theorem dan topology milik Buku25.
- **Keterkaitan:** Alat: B27-06C, B27-08C, B25-14A, B25-16F; Pemakai: B27-20E; Orientasi: tidak dinyatakan; Catatan: B27-06C,B27-08C; B25-14A,B25-16F.

</details>

<details>
<summary><strong>E. Batas pemilik dan kesiapan naskah</strong></summary>

**ID:** B27-20E
**Peran:** uji

**Catatan:** Blueprint affine pengantar bukan pengganti seluruh kurikulum geometry.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa certificate setiap klaim tanpa mengambil materi cabang lain.
- **Poin bahasan:** • Struktur medan; • Ideal radical; • Map formula; • Kepemilikan materi
- **Definisi & notasi:** Jawaban final menyebut medan, ideal vanishing, coordinate ring, map dan hypothesis yang dipakai.
- **Rumus & prosedur:** Minta witness nilpoten atau denominator bila claim membedakan set dan ring.
- **Contoh & latihan:** Kriptografi kurva Buku36, Gröbner Buku38, geometri bilangan Teori Bilangan tidak dibuka.
- **Batas & asumsi:** Pekerjaan ini tidak menyatakan hasil audit independen atau seluruh teori AG lengkap.
- **Keterkaitan:** Alat: B27-20A, B27-20B, B27-20C, B27-20D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B27-20A,B27-20B,B27-20C,B27-20D.

</details>

</details>

</details>

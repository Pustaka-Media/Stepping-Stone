<details>
<summary><h1>Aljabar Homologis: Urutan Eksak, Tor, dan Ext</h1></summary>

**Catatan:** Batas: urutan eksak, funktorial Tor dan Ext, serta homologi atas modul. Homologi ruang dan topologi aljabar menjadi milik cabang Topologi.

## Metadata Buku

- **fokus:** Aljabar Homologis: Urutan Eksak, Tor, dan Ext
- **level:** S1 GLOBAL; aljabar homologis sebagai pengayaan S1 dengan resolusi konkret
- **posisi:** Aljabar — Rumpun05, Buku26
- **prasyarat:** Buku23 modul, universal free property, kernel dan quotient; Buku25 localization sebagai bekal khusus. Pilihan preimage arbitrary memakai aksioma pilihan sebagai latar eksplisit B26-09C; tidak dianggap hasil tanpa prasyarat.
- **konvensi:** R komutatif ber-1; modul unital. Ring nol diizinkan, tetapi prima/maximal proper dan domain/field nonnol. Jika R=0 semua modul unital nol; konstruksi bebas/homologi mereduksi ke objek nol. Medan k dan characteristic disebut pada unit terkait.
- **jalur_inti:** Urutan Bab; setiap Brief tujuh label. Alat adalah bekal tersedia, Orientasi memuat rujukan maju/pembacaan lanjutan; bukan prasyarat diam-diam.
- **pengayaan:** Counterexample, map witness dan tugas verifikasi; tidak membuka scheme/sheaf, derived categories, spectral sequences atau kriptografi kurva.
- **tujuan:** ["Eksak adalah kondisi pada setiap posisi, bukan sekadar composite nol.", "Split adalah struktur tambahan yang dapat diuji lewat peta.", "Hom menjaga kernel tetapi tidak selalu surjectivity yang dibutuhkan untuk split.", "Tensor mewakili bilinear balanced maps; bukan product Cartesian.", "Proof right exactness menggunakan quotient presentation, bukan asumsi flat.", "Composite nol memungkinkan quotient cycle modulo boundary.", "Homology mencatat kegagalan exactness pada suatu degree.", "Homotopic chain maps memberi map homology sama melalui boundary eksplisit.", "Resolusi dibangun berulang dari penutup bebas, bukan selalu berhenti.", "Independensi berasal dari lift dan homotopy, bukan kemiripan contoh.", "Tor memakai homology chain complex tensor resolusi pertama.", "Formula cyclic dihitung dari kernel, bukan sekadar gcd ditebak.", "Ext diperoleh dari cohomology Hom dengan resolusi argumen pertama.", "Formula integer memperlihatkan beda Ext dari Tor meski gcd dapat sama.", "Long exact sequence dibangun dengan lift cycles dan boundary, bukan nama snake lemma saja.", "Free terms membuat short exact degreewise setelah tensor atau Hom.", "Resolusi compatible dibangun agar long exact sequences pertama mempunyai alasan.", "Dua properti menjelaskan exactness yang telah diuji, bukan klasifikasi seluruh modul.", "Tugas akhir meminta resolusi, convention, quotient dan arah map terpisah."]
- **cakupan:** ["Urutan eksak sebagai kernel sama image", "Splitting dan extension nonsplit", "Hom dan arah exactness", "Tensor product dari relasi bilinear", "Right exactness tensor dan kegagalan kiri", "Kompleks dan chain maps", "Homology dan cohomology konkret", "Homotopy sebagai sertifikat map homologis", "Resolusi bebas dan prinsip pilihan eksplisit", "Perbandingan resolusi dan independensi", "Definisi Tor dan funktorialitas", "Tor cyclic dan resolusi yang tidak pendek", "Definisi Ext dan arah panah", "Ext cyclic dan hambatan extension", "Connecting homomorphism pada kompleks", "Long exact sequences pada argumen kedua", "Argumen pertama dan horseshoe", "Flat dan projective dalam batas pengantar", "Audit hitungan dan batas homologi modul"]
- **hasil_belajar:** [["Pembaca mampu menguji im f=ker g pada L→M→N.", "Pembaca mampu membuktikan0→L→M eksak iff map L→M injektif.", "Pembaca mampu membuktikan M→N→0 eksak iff map M→N onto.", "Pembaca mampu menggabungkan injection, kernel=image dan surjection.", "Pembaca mampu memberi witness kernel lebih besar dari image."], ["Pembaca mampu mendefinisikan s:N→M dengan ps=id_N.", "Pembaca mampu membuktikan M≅L⊕N bila section tersedia.", "Pembaca mampu membuktikan retraction r:M→L dengan ri=id memberi section.", "Pembaca mampu menolak section Z2→Z pada reduksi mod2.", "Pembaca mampu membangun section ketika N free melalui lift basis."], ["Pembaca mampu membangun Hom(M,f) melalui postcomposition.", "Pembaca mampu membangun Hom(f,N) melalui precomposition.", "Pembaca mampu membuktikan0→Hom(M,L)→Hom(M,N)→Hom(M,P) exact bila0→L→N→P exact.", "Pembaca mampu membuktikan0→Hom(P,T)→Hom(N,T)→Hom(L,T) exact dari short exact.", "Pembaca mampu menghitung cokernel map Hom(Z,Z)→Hom(Z,Z) dari kali2."], ["Pembaca mampu memisahkan additivity dua slot dan relasi scalar.", "Pembaca mampu membangun M⊗_R N dari free module berlabel pasangan.", "Pembaca mampu membuktikan balanced bilinear b turun unik menjadi linear M⊗N→P.", "Pembaca mampu membuktikan R⊗N≅N dan R^(S)⊗N≅N^(S).", "Pembaca mampu membuktikan f⊗g terdefinisi melalui bilinear universal property.", "Pembaca mampu membuktikan(R/I)⊗N≅N/IN dengan map dua arah."], ["Pembaca mampu membuktikan f onto memberi f⊗id onto.", "Pembaca mampu membuktikan coker(f⊗id)≅(coker f)⊗T.", "Pembaca mampu menurunkan L⊗T→M⊗T→N⊗T→0 exact dari L→M→N→0.", "Pembaca mampu menghitung tensor sequence ×2 dengan Z2.", "Pembaca mampu membuktikan(M⊕N)⊗T≅(M⊗T)⊕(N⊗T)."], ["Pembaca mampu memeriksa d_(i−1)d_i=0 pada semua degree.", "Pembaca mampu membuktikan B_i=im d_(i+1)⊆Z_i=ker d_i.", "Pembaca mampu mendefinisikan α_i:C_i→D_i dengan commuting square.", "Pembaca mampu membuktikan composition menjaga square condition.", "Pembaca mampu membedakan differential naik dan turun."], ["Pembaca mampu membentuk quotient cycles modulo boundaries.", "Pembaca mampu membuktikan H_i=0 iff exact di C_i.", "Pembaca mampu membuktikan chain map memberi H_i(α)[z]=[α_i z].", "Pembaca mampu menghitung homology Z6 kali2→Z6 pada degree1 dan0.", "Pembaca mampu menghitung H0 dan H1 pada cochain N --×m→N.", "Pembaca mampu membedakan tipe quotient meski contoh cyclic finite sejenis."], ["Pembaca mampu menentukan h_i:C_i→D_(i+1) dengan α−β=dh+hd.", "Pembaca mampu membuktikan homotopic maps menginduksi homology map sama.", "Pembaca mampu menurunkan H_i=0 jika id homotopic zero.", "Pembaca mampu membuktikan h⊗id memberi homotopy setelah tensor.", "Pembaca mampu membuktikan precomposition dengan h memberi cochain homotopy."], ["Pembaca mampu mendefinisikan exact complex F_•→M→0 dengan F_i free.", "Pembaca mampu membuktikan setiap modul mempunyai resolusi bebas.", "Pembaca mampu membangun lift map dari free module R^(S) melalui surjection.", "Pembaca mampu membuktikan M fg atas R Noetherian mempunyai resolusi dengan tiap F_i finite free.", "Pembaca mampu membuktikan …→R --ε→R --ε→R→k→0 exact untuk R=k[ε]/ε²."], ["Pembaca mampu mengangkat f:M→N menjadi α0:F0→G0.", "Pembaca mampu membangun α_i agar d_G α_i=α_(i−1)d_F.", "Pembaca mampu membangun h_i untuk α−β yang mengangkat map M→N sama.", "Pembaca mampu membuktikan ada chain homotopy equivalence F↔G.", "Pembaca mampu menurunkan isomorfisme canonical homology setelah dua operasi.", "Pembaca mampu membandingkan resolusi F dengan F⊕(R --id→R)."], ["Pembaca mampu mendefinisikan Tor_i(M,N)=H_i(F_•⊗N).", "Pembaca mampu membuktikan Tor0(M,N)≅M⊗N.", "Pembaca mampu membangun Tor_i(f,N) melalui lift chain map.", "Pembaca mampu membangun Tor_i(M,g) melalui id_F⊗g.", "Pembaca mampu membuktikan Tor_i(F,N)=0 untuk i&gt;0 bila F free."], ["Pembaca mampu memeriksa0→Z --m→Z→Z/m→0 exact.", "Pembaca mampu menurunkan Tor1^Z(Z/m,N)≅N[m].", "Pembaca mampu membuktikan N[m]≅Z/d untuk N=Z/n,d=gcd(m,n).", "Pembaca mampu membuktikan Tor_i^Z(Z/m,N)=0 untuk i≥2.", "Pembaca mampu menghitung Tor_i^R(k,k)≅k untuk R=k[ε]/ε².", "Pembaca mampu membedakan quotient N/mN dari kernel N[m] pada data yang sama."], ["Pembaca mampu membuktikan δ²=0 untuk Hom(F_•,N).", "Pembaca mampu mendefinisikan Ext_R^i(M,N)=H^i(Hom(F_•,N)).", "Pembaca mampu membuktikan Ext0(M,N)≅Hom(M,N).", "Pembaca mampu membangun Ext^i(f,N):Ext^i(M',N)→Ext^i(M,N) untuk f:M→M'.", "Pembaca mampu membangun Ext^i(M,g) melalui postcomposition."], ["Pembaca mampu membuktikan Ext_Z^1(Z/m,N)≅N/mN.", "Pembaca mampu menurunkan N/mN≅Z/d saat N=Z/n.", "Pembaca mampu membuktikan Ext_Z^i(Z/m,N)=0 untuk i≥2.", "Pembaca mampu mengukur perubahan lift e atas generator Z/m melalui kelas me∈N/mN.", "Pembaca mampu menghitung Ext_R^i(k,k)≅k di semua i≥0."], ["Pembaca mampu membangun δ:H_i(C)→H_(i−1)(A) dari lift di B.", "Pembaca mampu membuktikan mengganti b oleh b+j(x) mengubah a dengan boundary dx.", "Pembaca mampu membuktikan mengganti c oleh c+dy tidak mengubah connecting class.", "Pembaca mampu membuktikan kernel H(B)→H(C) sama image H(A).", "Pembaca mampu membuktikan ker δ=im H(B) dan ker H(A→B)=im δ.", "Pembaca mampu merangkai map …→H_i(B)→H_i(C)→H_(i−1)(A)→…."], ["Pembaca mampu membuktikan F⊗− menjaga short exact bila F free.", "Pembaca mampu membuktikan Hom(F,−) menjaga short exact bila F free.", "Pembaca mampu membangun …→Tor_i(M,N'')→Tor_(i−1)(M,N')→….", "Pembaca mampu membangun0→Hom(M,N')→Hom(M,N)→Hom(M,N'')→Ext1(M,N')→….", "Pembaca mampu memverifikasi connecting pada contoh integer dengan lift element."], ["Pembaca mampu membangun F0=F0'⊕F0''→M dari cover ujung.", "Pembaca mampu membuktikan0→K'→K→K''→0 pada diagram cover compatible.", "Pembaca mampu mengulang cover kernels sehingga F_i=F_i'⊕F_i'' menjadi resolusi M.", "Pembaca mampu menurunkan sequence0→Hom(M'',N)→Hom(M,N)→Hom(M',N)→Ext1(M'',N)→….", "Pembaca mampu menurunkan …→Tor1(M'',N)→M'⊗N→M⊗N→M''⊗N→0."], ["Pembaca mampu mendefinisikan P projective bila map P→N lift melalui setiap surjection E→N.", "Pembaca mampu membuktikan projective P menjadi summand free dan converse.", "Pembaca mampu mendefinisikan T flat bila−⊗T menjaga injections.", "Pembaca mampu membuktikan Tor1(M,T)=0 untuk semua M iff T flat.", "Pembaca mampu membuktikan P projective iff Ext1(P,N)=0 untuk semua N."], ["Pembaca mampu menghasilkan Tor0,Tor1,Ext0,Ext1 dengan model masing-masing.", "Pembaca mampu membedakan Tor dan Ext melalui target torsion-free.", "Pembaca mampu membandingkan positive Tor dan Ext yang tidak berhenti.", "Pembaca mampu memeriksa f:M→M' dan g:N→N' memberi Tor searah dan Ext pertama terbalik.", "Pembaca mampu menghubungkan B25-11E dengan short exact sequence.", "Pembaca mampu membedakan proof invariansi, hitungan resolusi dan interpretasi extension."]]
- **batas_cakupan:** Batas: urutan eksak, funktorial Tor dan Ext, serta homologi atas modul. Homologi ruang dan topologi aljabar menjadi milik cabang Topologi.
- **pola_evaluasi:** Sebut ring/medan, domain-codomain, witness, kernel/image dan hypothesis; theorem umum tidak disahkan oleh fixture finite.
- **rujukan:** The Stacks Project, Commutative Algebra, commit a04446e57ec1fbc252a871afcec7752fb2807b14, algebra.tex: localization, spectrum, Ext/Tor dan Nullstellensatz dibaca selektif. Proof elementer dilengkapi lokal; arah Ext pertama memakai precomposition, bukan arah keliru pada snapshot lemma-ext-welldefined. Dokumentasi Macaulay2 hanya pembanding historis, tidak dijalankan. Ledger sumber pembangunan25–27 menjelaskan pembatasan.

## Daftar Bab Buku 26

<details>
<summary><strong>Bab 1: Urutan eksak sebagai kernel sama image</strong></summary>

**Catatan:** Eksak adalah kondisi pada setiap posisi, bukan sekadar composite nol.

**Fokus Bab:** Urutan eksak sebagai kernel sama image
**Capaian Bab:** Pembaca mampu menguji im f=ker g pada L→M→N. Pembaca mampu membuktikan0→L→M eksak iff map L→M injektif. Pembaca mampu membuktikan M→N→0 eksak iff map M→N onto. Pembaca mampu menggabungkan injection, kernel=image dan surjection. Pembaca mampu memberi witness kernel lebih besar dari image.
**Batas Bab:** R komutatif ber-1; semua modul unital dan map R-linear.

<details>
<summary><strong>A. Eksak di satu posisi</strong></summary>

**ID:** B26-01A
**Peran:** fondasi

**Catatan:** Dua submodul dibandingkan di modul tengah.

**Brief:**
- **Tujuan:** Pembaca mampu menguji im f=ker g pada L→M→N.
- **Poin bahasan:** • Image peta; • Kernel peta; • Modul tengah
- **Definisi & notasi:** Urutan eksak di M bila im f=ker g⊆M.
- **Rumus & prosedur:** Periksa composite gf=0 lalu containment balik kernel⊆image.
- **Contoh & latihan:** Z kali2→Z→Z2 eksak di Z.
- **Batas & asumsi:** gf=0 saja belum cukup.
- **Keterkaitan:** Alat: B23-06A, B23-06B; Pemakai: B26-01B, B26-01C, B26-01E, B26-05C, B26-07B; Orientasi: tidak dinyatakan; Catatan: Bekal B23-06A,B23-06B.

</details>

<details>
<summary><strong>B. Nol di ujung kiri</strong></summary>

**ID:** B26-01B
**Peran:** inti

**Catatan:** Ujung nol mengkodekan injectivity.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan0→L→M eksak iff map L→M injektif.
- **Poin bahasan:** • Image nol; • Kernel trivial; • Pembuktian ekuivalensi
- **Definisi & notasi:** Image map0→L ialah0.
- **Rumus & prosedur:** Cocokkan eksak di L dengan criterion kernel trivial.
- **Contoh & latihan:** Kali2:Z→Z injektif, kali2:Z6→Z6 tidak.
- **Batas & asumsi:** Tidak memakai rank modul.
- **Keterkaitan:** Alat: B26-01A, B23-06C; Pemakai: B26-01D; Orientasi: tidak dinyatakan; Catatan: B26-01A; B23-06C.

</details>

<details>
<summary><strong>C. Nol di ujung kanan</strong></summary>

**ID:** B26-01C
**Peran:** inti

**Catatan:** Ujung kanan mengkodekan surjectivity.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan M→N→0 eksak iff map M→N onto.
- **Poin bahasan:** • Kernel map nol; • Image penuh; • Surjektivitas peta
- **Definisi & notasi:** Ker(N→0)=N.
- **Rumus & prosedur:** Terapkan definisi pada N.
- **Contoh & latihan:** Z→Z6 onto; inclusion2Z→Z tidak.
- **Batas & asumsi:** Codomain tetap penting.
- **Keterkaitan:** Alat: B26-01A; Pemakai: B26-01D; Orientasi: tidak dinyatakan; Catatan: B26-01A.

</details>

<details>
<summary><strong>D. Short exact sequence</strong></summary>

**ID:** B26-01D
**Peran:** fondasi

**Catatan:** Exactness tidak menyediakan dekomposisi langsung.

**Brief:**
- **Tujuan:** Pembaca mampu menggabungkan injection, kernel=image dan surjection.
- **Poin bahasan:** • Tiga posisi; • Konstruksi hasil bagi; • Identifikasi modul
- **Definisi & notasi:** 0→L→M→N→0 short exact iff tiga syarat posisi terpenuhi.
- **Rumus & prosedur:** Gunakan first iso untuk N≅M/im L.
- **Contoh & latihan:** 0→2Z→Z→Z2→0 memakai inclusion lalu reduksi.
- **Batas & asumsi:** Tidak mengasumsikan section ada.
- **Keterkaitan:** Alat: B26-01B, B26-01C, B23-07E; Pemakai: B26-02A, B26-02B, B26-02C, B26-03C, B26-03D, B26-09A, B26-12A, B26-15A, B26-16A, B26-17A, B26-17B, B26-19E; Orientasi: tidak dinyatakan; Catatan: B26-01B,B26-01C; B23-07E.

</details>

<details>
<summary><strong>E. Composite nol yang tidak eksak</strong></summary>

**ID:** B26-01E
**Peran:** uji

**Catatan:** Satu witness cukup membantah exactness.

**Brief:**
- **Tujuan:** Pembaca mampu memberi witness kernel lebih besar dari image.
- **Poin bahasan:** • Syarat chain complex; • Containment strict; • Contoh penyangkal
- **Definisi & notasi:** Z kali2→Z→0 composite nol tetapi image2Z≠kernel Z.
- **Rumus & prosedur:** Pilih1 dalam kernel di luar image.
- **Contoh & latihan:** Bandingkan dengan mengganti map pertama identity.
- **Batas & asumsi:** Bukan semua tiga-term complex exact.
- **Keterkaitan:** Alat: B26-01A; Pemakai: B26-06A; Orientasi: tidak dinyatakan; Catatan: B26-01A.

</details>

</details>

<details>
<summary><strong>Bab 2: Splitting dan extension nonsplit</strong></summary>

**Catatan:** Split adalah struktur tambahan yang dapat diuji lewat peta.

**Fokus Bab:** Splitting dan extension nonsplit
**Capaian Bab:** Pembaca mampu mendefinisikan s:N→M dengan ps=id_N. Pembaca mampu membuktikan M≅L⊕N bila section tersedia. Pembaca mampu membuktikan retraction r:M→L dengan ri=id memberi section. Pembaca mampu menolak section Z2→Z pada reduksi mod2. Pembaca mampu membangun section ketika N free melalui lift basis.
**Batas Bab:** 0→L --i→M --p→N→0 short exact.

<details>
<summary><strong>A. Section map kanan</strong></summary>

**ID:** B26-02A
**Peran:** fondasi

**Catatan:** Linearitas membatasi pilihan lift.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan s:N→M dengan ps=id_N.
- **Poin bahasan:** • Arah map; • Linearitas peta; • Right inverse
- **Definisi & notasi:** Section harus R-linear, bukan sekadar pilihan preimage set.
- **Rumus & prosedur:** Periksa type composite ps.
- **Contoh & latihan:** Pada L⊕N→N, s(n)=(0,n).
- **Batas & asumsi:** Set section tidak cukup untuk splitting modul.
- **Keterkaitan:** Alat: B26-01D, B23-04D; Pemakai: B26-02B, B26-02D, B26-02E, B26-14D; Orientasi: tidak dinyatakan; Catatan: B26-01D; B23-04D.

</details>

<details>
<summary><strong>B. Section memberi dekomposisi</strong></summary>

**ID:** B26-02B
**Peran:** inti

**Catatan:** Exactness memberi tempat bagi sisa lift.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan M≅L⊕N bila section tersedia.
- **Poin bahasan:** • Map penjumlahan; • Kernel peta; • Peta invers
- **Definisi & notasi:** Φ(l,n)=i(l)+s(n).
- **Rumus & prosedur:** Untuk m, m−s(pm)∈ker p=im i; uniqueness dari i injective dan menerapkan p.
- **Contoh & latihan:** Tulis inverse m↦(i⁻¹(m−s(pm)),pm).
- **Batas & asumsi:** i⁻¹ hanya pada im i.
- **Keterkaitan:** Alat: B26-02A, B26-01D; Pemakai: B26-02C, B26-17A, B26-18B; Orientasi: tidak dinyatakan; Catatan: B26-02A,B26-01D.

</details>

<details>
<summary><strong>C. Retraction map kiri</strong></summary>

**ID:** B26-02C
**Peran:** inti

**Catatan:** Dua bentuk splitting ekuivalen.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan retraction r:M→L dengan ri=id memberi section.
- **Poin bahasan:** • Idempotent correction; • Kernel r; • Lift n
- **Definisi & notasi:** Untuk n=pm, definisikan s(n)=m−i(rm).
- **Rumus & prosedur:** Jika lift berubah i(l), hasil tak berubah karena ri(l)=l; verifikasi ps=id.
- **Contoh & latihan:** Projection L⊕N→L memberi retraction.
- **Batas & asumsi:** Butuh short exact agar beda lift berada im i.
- **Keterkaitan:** Alat: B26-02B, B26-01D; Pemakai: B26-18E; Orientasi: tidak dinyatakan; Catatan: B26-02B,B26-01D.

</details>

<details>
<summary><strong>D. Extension integer tidak split</strong></summary>

**ID:** B26-02D
**Peran:** uji

**Catatan:** Torsion menghalangi section linear.

**Brief:**
- **Tujuan:** Pembaca mampu menolak section Z2→Z pada reduksi mod2.
- **Poin bahasan:** • Relasi kali2; • Torsion-free target; • Image generator
- **Definisi & notasi:** Jika s linear,2s([1])=0 di Z sehingga s([1])=0.
- **Rumus & prosedur:** Tidak mungkin reduksi s([1])=[1].
- **Contoh & latihan:** 0→Z kali2→Z→Z2→0 nonsplit.
- **Batas & asumsi:** Hanya Z-modul; bukan bukti semua exact sequences nonsplit.
- **Keterkaitan:** Alat: B26-02A, B23-10C; Pemakai: B26-03E, B26-05D, B26-14D; Orientasi: tidak dinyatakan; Catatan: B26-02A; B23-10C.

</details>

<details>
<summary><strong>E. Quotient free memberi split</strong></summary>

**ID:** B26-02E
**Peran:** inti

**Catatan:** Freeness quotient cukup, tidak perlu freeness submodul.

**Brief:**
- **Tujuan:** Pembaca mampu membangun section ketika N free melalui lift basis.
- **Poin bahasan:** • Pemilihan basis; • Pemilihan preimage; • Ekstensi linear
- **Definisi & notasi:** Pilih lift tiap basis N lalu perluas linear.
- **Rumus & prosedur:** Untuk finite basis gunakan B23-12D; arbitrary basis memakai pilihan preimage sebagaimana B26-09C nanti.
- **Contoh & latihan:** Sequence onto Z^n split.
- **Batas & asumsi:** Untuk arbitrary free N, prinsip pilihan digunakan eksplisit; proof finite tidak memerlukannya.
- **Keterkaitan:** Alat: B26-02A, B23-12D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-02A; B23-12D.

</details>

</details>

<details>
<summary><strong>Bab 3: Hom dan arah exactness</strong></summary>

**Catatan:** Hom menjaga kernel tetapi tidak selalu surjectivity yang dibutuhkan untuk split.

**Fokus Bab:** Hom dan arah exactness
**Capaian Bab:** Pembaca mampu membangun Hom(M,f) melalui postcomposition. Pembaca mampu membangun Hom(f,N) melalui precomposition. Pembaca mampu membuktikan0→Hom(M,L)→Hom(M,N)→Hom(M,P) exact bila0→L→N→P exact. Pembaca mampu membuktikan0→Hom(P,T)→Hom(N,T)→Hom(L,T) exact dari short exact. Pembaca mampu menghitung cokernel map Hom(Z,Z)→Hom(Z,Z) dari kali2.
**Batas Bab:** Modul atas R tetap; Hom pointwise dari B23-05E.

<details>
<summary><strong>A. Covariant pada target</strong></summary>

**ID:** B26-03A
**Peran:** fondasi

**Catatan:** Argumen kedua menjaga arah.

**Brief:**
- **Tujuan:** Pembaca mampu membangun Hom(M,f) melalui postcomposition.
- **Poin bahasan:** • Domain dan codomain; • Arah sama; • Komposisi peta
- **Definisi & notasi:** f:N→P memberi h↦fh dari Hom(M,N) ke Hom(M,P).
- **Rumus & prosedur:** Periksa linear dan preservation composite.
- **Contoh & latihan:** M=Z, map kali2 pada target memberi kali2 pada nilai h(1).
- **Batas & asumsi:** Bukan precomposition.
- **Keterkaitan:** Alat: B23-05E, B23-05C; Pemakai: B26-03B, B26-03C, B26-13E; Orientasi: tidak dinyatakan; Catatan: B23-05E,B23-05C.

</details>

<details>
<summary><strong>B. Contravariant pada sumber</strong></summary>

**ID:** B26-03B
**Peran:** fondasi

**Catatan:** Type menentukan arah panah.

**Brief:**
- **Tujuan:** Pembaca mampu membangun Hom(f,N) melalui precomposition.
- **Poin bahasan:** • Domain dan codomain; • Arah terbalik; • Urutan komposisi
- **Definisi & notasi:** f:M→P memberi h↦hf dari Hom(P,N) ke Hom(M,N).
- **Rumus & prosedur:** Tulis domain h sebelum menyusun composite.
- **Contoh & latihan:** Z kali2→Z memberi kali2 pada Hom(−,Z).
- **Batas & asumsi:** Arah dibalik di argumen pertama saja.
- **Keterkaitan:** Alat: B26-03A, B23-05C; Pemakai: B26-03D, B26-08E, B26-13A; Orientasi: tidak dinyatakan; Catatan: B26-03A; B23-05C.

</details>

<details>
<summary><strong>C. Left exact pada target</strong></summary>

**ID:** B26-03C
**Peran:** inti

**Catatan:** Factor kernel memberi exactness kiri.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan0→Hom(M,L)→Hom(M,N)→Hom(M,P) exact bila0→L→N→P exact.
- **Poin bahasan:** • Injektivitas peta; • Factor kernel; • Unique lift
- **Definisi & notasi:** Map h:M→N yang composite ke P nol mempunyai image dalam L.
- **Rumus & prosedur:** Gunakan inverse inclusion pada image untuk memperoleh unique M→L.
- **Contoh & latihan:** Pada extension nonsplit, Hom(Z2,Z)→Hom(Z2,Z2) tidak onto.
- **Batas & asumsi:** Tidak menambahkan0 di ujung kanan tanpa hipotesis.
- **Keterkaitan:** Alat: B26-03A, B26-01D; Pemakai: B26-16B; Orientasi: tidak dinyatakan; Catatan: B26-03A,B26-01D.

</details>

<details>
<summary><strong>D. Left exact contravariant</strong></summary>

**ID:** B26-03D
**Peran:** inti

**Catatan:** Quotient menyediakan factorization contravariant.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan0→Hom(P,T)→Hom(N,T)→Hom(L,T) exact dari short exact.
- **Poin bahasan:** • Prakomposisi peta; • Map quotient; • Kernel peta
- **Definisi & notasi:** h:N→T yang membunuh L turun unik melalui P≅N/L.
- **Rumus & prosedur:** Pakai criterion map turun B23-07D.
- **Contoh & latihan:** T=Z pada sequence kali2:Z→Z.
- **Batas & asumsi:** Urutan objek Hom dibalik.
- **Keterkaitan:** Alat: B26-03B, B26-01D, B23-07D; Pemakai: B26-03E; Orientasi: tidak dinyatakan; Catatan: B26-03B,B26-01D; B23-07D.

</details>

<details>
<summary><strong>E. Kegagalan onto pada Hom</strong></summary>

**ID:** B26-03E
**Peran:** uji

**Catatan:** Hom tidak otomatis exact penuh.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung cokernel map Hom(Z,Z)→Hom(Z,Z) dari kali2.
- **Poin bahasan:** • Identifikasi Hom; • Map kali2; • Cokernel peta
- **Definisi & notasi:** Restriction sepanjang ×2 menjadi integer multiplication2.
- **Rumus & prosedur:** Image2Z, sehingga quotient Z2.
- **Contoh & latihan:** Hubungkan dengan nonsplit02D tanpa mendefinisikan Ext sebelum Bab13.
- **Batas & asumsi:** Cokernel ini preview hambatan; definisi Ext menunggu resolusi.
- **Keterkaitan:** Alat: B26-03D, B26-02D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-03D,B26-02D.

</details>

</details>

<details>
<summary><strong>Bab 4: Tensor product dari relasi bilinear</strong></summary>

**Catatan:** Tensor mewakili bilinear balanced maps; bukan product Cartesian.

**Fokus Bab:** Tensor product dari relasi bilinear
**Capaian Bab:** Pembaca mampu memisahkan additivity dua slot dan relasi scalar. Pembaca mampu membangun M⊗_R N dari free module berlabel pasangan. Pembaca mampu membuktikan balanced bilinear b turun unik menjadi linear M⊗N→P. Pembaca mampu membuktikan R⊗N≅N dan R^(S)⊗N≅N^(S). Pembaca mampu membuktikan f⊗g terdefinisi melalui bilinear universal property. Pembaca mampu membuktikan(R/I)⊗N≅N/IN dengan map dua arah.
**Batas Bab:** R commutative ber-1; M,N R-modul.

<details>
<summary><strong>A. Balanced bilinear map</strong></summary>

**ID:** B26-04A
**Peran:** fondasi

**Catatan:** Bilinearity berbeda dari linearitas product modul.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan additivity dua slot dan relasi scalar.
- **Poin bahasan:** • Dua distribusi; • Scalar balance; • Modul tujuan
- **Definisi & notasi:** b(rm,n)=b(m,rn)=r b(m,n) dan additivity tiap slot.
- **Rumus & prosedur:** Tulis tiga relasi sebelum mencari model tensor.
- **Contoh & latihan:** Multiplication R×N→N balanced.
- **Batas & asumsi:** Tidak menyamakan map linear pada product dengan bilinear.
- **Keterkaitan:** Alat: B23-01A, B23-05A; Pemakai: B26-04B; Orientasi: tidak dinyatakan; Catatan: B23-01A,B23-05A.

</details>

<details>
<summary><strong>B. Konstruksi quotient bebas</strong></summary>

**ID:** B26-04B
**Peran:** inti

**Catatan:** Relasi quotient membangun bilinearity universal.

**Brief:**
- **Tujuan:** Pembaca mampu membangun M⊗_R N dari free module berlabel pasangan.
- **Poin bahasan:** • Generator simbol; • Relasi tambah; • Relasi scalar; • Konstruksi hasil bagi
- **Definisi & notasi:** Ambil R^(M×N), quotient oleh relasi dua additivity dan scalar di tiap slot.
- **Rumus & prosedur:** Tuliskan generator relasi e_(m+m',n)−e_(m,n)−e_(m',n) serta scalar analog.
- **Contoh & latihan:** Definisikan m⊗n sebagai kelas e_(m,n).
- **Batas & asumsi:** Anggota tensor adalah jumlah finite pure tensors, bukan selalu satu.
- **Keterkaitan:** Alat: B26-04A, B23-12E, B23-07C; Pemakai: B26-04C, B26-05B; Orientasi: tidak dinyatakan; Catatan: B26-04A; B23-12E,B23-07C.

</details>

<details>
<summary><strong>C. Sifat universal tensor</strong></summary>

**ID:** B26-04C
**Peran:** inti

**Catatan:** Universal property memeriksa semua relasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan balanced bilinear b turun unik menjadi linear M⊗N→P.
- **Poin bahasan:** • Map bebas; • Relasi terbunuh; • Keunikan peta
- **Definisi & notasi:** Map e_(m,n)↦b(m,n) membunuh semua generator relasi.
- **Rumus & prosedur:** Gunakan B23-16D versi berindeks dari universal free property.
- **Contoh & latihan:** R⊗N→N,r⊗n↦rn.
- **Batas & asumsi:** R sama di semua slot.
- **Keterkaitan:** Alat: B26-04B, B23-12C, B23-07D; Pemakai: B26-04D, B26-04E, B26-04F, B26-05B, B26-05E, B26-18C; Orientasi: tidak dinyatakan; Catatan: B26-04B; B23-12C,B23-07D.

</details>

<details>
<summary><strong>D. Tensor dengan R dan free modules</strong></summary>

**ID:** B26-04D
**Peran:** inti

**Catatan:** Koordinat tensor free tetap finite support.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan R⊗N≅N dan R^(S)⊗N≅N^(S).
- **Poin bahasan:** • Map inverse; • Basis labels; • Finite support
- **Definisi & notasi:** n↦1⊗n inverse multiplication; e_s⊗n↦n pada koordinat s.
- **Rumus & prosedur:** Bangun inverse dengan finite sum setiap koordinat; cek pure tensors.
- **Contoh & latihan:** Z²⊗Z3≅Z3².
- **Batas & asumsi:** Direct sum, bukan infinite product.
- **Keterkaitan:** Alat: B26-04C, B23-12A; Pemakai: B26-04E, B26-05D, B26-12A, B26-16A; Orientasi: tidak dinyatakan; Catatan: B26-04C; B23-12A.

</details>

<details>
<summary><strong>E. Functoriality tensor</strong></summary>

**ID:** B26-04E
**Peran:** inti

**Catatan:** Map pada generator harus menghormati relasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan f⊗g terdefinisi melalui bilinear universal property.
- **Poin bahasan:** • Pure tensors; • Domain dan codomain; • Peta identitas; • Komposisi peta
- **Definisi & notasi:** (f⊗g)(m⊗n)=f(m)⊗g(n).
- **Rumus & prosedur:** Periksa balanced map lalu uniqueness memberi identity/composition.
- **Contoh & latihan:** Kali2 pada Z ditensorZ2 menjadi zero map.
- **Batas & asumsi:** Tor belum didefinisikan; ini hanya functor tensor.
- **Keterkaitan:** Alat: B26-04C, B26-04D; Pemakai: B26-05A, B26-05E, B26-08D, B26-11A, B26-11D; Orientasi: tidak dinyatakan; Catatan: B26-04C,B26-04D.

</details>

<details>
<summary><strong>F. Tensor quotient cyclic</strong></summary>

**ID:** B26-04F
**Peran:** uji

**Catatan:** Tensor quotient dibaca sebagai quotient target.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan(R/I)⊗N≅N/IN dengan map dua arah.
- **Poin bahasan:** • Residue scalar; • Konstruksi hasil bagi; • Peta invers
- **Definisi & notasi:** [r]⊗n↦[rn], [n]↦[1]⊗n.
- **Rumus & prosedur:** Beda wakil di IN terbunuh; periksa composites.
- **Contoh & latihan:** Z/m⊗Z/n≅Z/gcd(m,n).
- **Batas & asumsi:** Formula terakhir memakai ideal integer mZ+nZ, bukan cardinality dugaan.
- **Keterkaitan:** Alat: B26-04C, B23-07D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-04C; B23-07D.

</details>

</details>

<details>
<summary><strong>Bab 5: Right exactness tensor dan kegagalan kiri</strong></summary>

**Catatan:** Proof right exactness menggunakan quotient presentation, bukan asumsi flat.

**Fokus Bab:** Right exactness tensor dan kegagalan kiri
**Capaian Bab:** Pembaca mampu membuktikan f onto memberi f⊗id onto. Pembaca mampu membuktikan coker(f⊗id)≅(coker f)⊗T. Pembaca mampu menurunkan L⊗T→M⊗T→N⊗T→0 exact dari L→M→N→0. Pembaca mampu menghitung tensor sequence ×2 dengan Z2. Pembaca mampu membuktikan(M⊕N)⊗T≅(M⊗T)⊕(N⊗T).
**Batas Bab:** R komutatif; semua peta linear.

<details>
<summary><strong>A. Tensor map onto</strong></summary>

**ID:** B26-05A
**Peran:** inti

**Catatan:** Generator tensor cukup untuk onto.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan f onto memberi f⊗id onto.
- **Poin bahasan:** • Pure tensor lift; • Finite sum; • Surjektivitas peta
- **Definisi & notasi:** Setiap n⊗t di target punya lift m⊗t.
- **Rumus & prosedur:** Angkat tiap pure tensor dalam jumlah finite.
- **Contoh & latihan:** Z→Z6 ditensorZ4 tetap onto.
- **Batas & asumsi:** Tidak menyimpulkan injection diwariskan.
- **Keterkaitan:** Alat: B26-04E; Pemakai: B26-05C; Orientasi: tidak dinyatakan; Catatan: B26-04E.

</details>

<details>
<summary><strong>B. Cokernel tensor</strong></summary>

**ID:** B26-05B
**Peran:** inti

**Catatan:** Quotient relasi menjelaskan right exactness.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan coker(f⊗id)≅(coker f)⊗T.
- **Poin bahasan:** • Quotient relations; • Bilinear descend; • Dua inverse
- **Definisi & notasi:** Relations image f pada slot pertama tepat quotient oleh im(f⊗id).
- **Rumus & prosedur:** Bangun balanced maps dua arah lewat quotient M/im f.
- **Contoh & latihan:** Uji ×m pada Z menghasilkan T/mT.
- **Batas & asumsi:** f tidak harus injektif.
- **Keterkaitan:** Alat: B26-04B, B26-04C, B23-17A; Pemakai: B26-05C, B26-11B; Orientasi: tidak dinyatakan; Catatan: B26-04B,B26-04C; B23-17A.

</details>

<details>
<summary><strong>C. Right exactness</strong></summary>

**ID:** B26-05C
**Peran:** inti

**Catatan:** Eksak di kanan terjaga.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan L⊗T→M⊗T→N⊗T→0 exact dari L→M→N→0.
- **Poin bahasan:** • Cokernel peta; • Surjektivitas peta; • Kernel=image
- **Definisi & notasi:** N≅coker f dengan map quotient asal.
- **Rumus & prosedur:** Gunakan A dan B untuk mengidentifikasi kernel map tensor.
- **Contoh & latihan:** Z kali2→Z→Z2→0 ditensorZ2.
- **Batas & asumsi:** Syarat exact asal wajib; composite nol saja tidak cukup.
- **Keterkaitan:** Alat: B26-05A, B26-05B, B26-01A; Pemakai: B26-05D, B26-18C; Orientasi: tidak dinyatakan; Catatan: B26-05A,B26-05B,B26-01A.

</details>

<details>
<summary><strong>D. Injection yang hilang</strong></summary>

**ID:** B26-05D
**Peran:** uji

**Catatan:** Kegagalan kiri menjadi motivasi Tor.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung tensor sequence ×2 dengan Z2.
- **Poin bahasan:** • Map asal injective; • Map hasil nol; • Kernel baru
- **Definisi & notasi:** Z⊗Z2≅Z2 dan ×2⊗id menjadi0.
- **Rumus & prosedur:** Maka0→Z2 --0→Z2 tidak exact di kiri.
- **Contoh & latihan:** Bandingkan dengan sequence asal02D.
- **Batas & asumsi:** Tensor tetap right exact, bukan exact penuh.
- **Keterkaitan:** Alat: B26-05C, B26-04D, B26-02D; Pemakai: B26-18C; Orientasi: tidak dinyatakan; Catatan: B26-05C,B26-04D,B26-02D.

</details>

<details>
<summary><strong>E. Tensor finite direct sum</strong></summary>

**ID:** B26-05E
**Peran:** inti

**Catatan:** Direct sum berbeda dari product infinite.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan(M⊕N)⊗T≅(M⊗T)⊕(N⊗T).
- **Poin bahasan:** • Peta proyeksi; • Arah inklusi; • Dua composites
- **Definisi & notasi:** Kirim(m,n)⊗t ke(m⊗t,n⊗t).
- **Rumus & prosedur:** Inverse melalui dua inclusions; verify bilinear dan generator.
- **Contoh & latihan:** (Z⊕Z2)⊗Z3≅Z3.
- **Batas & asumsi:** Tidak mengklaim tensor menjaga infinite products.
- **Keterkaitan:** Alat: B26-04C, B26-04E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-04C,B26-04E.

</details>

</details>

<details>
<summary><strong>Bab 6: Kompleks dan chain maps</strong></summary>

**Catatan:** Composite nol memungkinkan quotient cycle modulo boundary.

**Fokus Bab:** Kompleks dan chain maps
**Capaian Bab:** Pembaca mampu memeriksa d_(i−1)d_i=0 pada semua degree. Pembaca mampu membuktikan B_i=im d_(i+1)⊆Z_i=ker d_i. Pembaca mampu mendefinisikan α_i:C_i→D_i dengan commuting square. Pembaca mampu membuktikan composition menjaga square condition. Pembaca mampu membedakan differential naik dan turun.
**Batas Bab:** Complex homological dibatasi bawah bila perlu resolusi; d_i:C_i→C_(i−1).

<details>
<summary><strong>A. Definisi chain complex</strong></summary>

**ID:** B26-06A
**Peran:** fondasi

**Catatan:** Complex belum tentu exact.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa d_(i−1)d_i=0 pada semua degree.
- **Poin bahasan:** • Pembagian degree; • Peta differential; • Composite nol
- **Definisi & notasi:** C_• ialah keluarga modul dan differentials dengan d²=0.
- **Rumus & prosedur:** Tuliskan type dua differential berturut.
- **Contoh & latihan:** Z --0→Z --×2→Z complex.
- **Batas & asumsi:** Urutan ditulis dari degree tinggi ke rendah.
- **Keterkaitan:** Alat: B26-01E; Pemakai: B26-06B, B26-06C, B26-06E; Orientasi: tidak dinyatakan; Catatan: B26-01E.

</details>

<details>
<summary><strong>B. Cycles dan boundaries</strong></summary>

**ID:** B26-06B
**Peran:** fondasi

**Catatan:** Inclusion membuat homology quotient sah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan B_i=im d_(i+1)⊆Z_i=ker d_i.
- **Poin bahasan:** • Penutupan submodul; • Komposisi peta; • Arah inklusi
- **Definisi & notasi:** d_i d_(i+1)=0 memberi semua boundary cycle.
- **Rumus & prosedur:** Gunakan kernel/image B23, bukan asumsi quotient otomatis.
- **Contoh & latihan:** Di complex Z ×2→Z→0, B0=2Z,Z0=Z.
- **Batas & asumsi:** Nilai d0=0 saat kompleks berhenti di degree0.
- **Keterkaitan:** Alat: B26-06A, B23-06A, B23-06B; Pemakai: B26-07A; Orientasi: tidak dinyatakan; Catatan: B26-06A; B23-06A,B23-06B.

</details>

<details>
<summary><strong>C. Chain map</strong></summary>

**ID:** B26-06C
**Peran:** fondasi

**Catatan:** Commutation diperlukan agar cycles dipetakan ke cycles.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan α_i:C_i→D_i dengan commuting square.
- **Poin bahasan:** • Degree tetap; • Peta diferensial; • Domain dan codomain
- **Definisi & notasi:** d_D α_i=α_(i−1)d_C.
- **Rumus & prosedur:** Periksa tiap square, bukan hanya map terakhir.
- **Contoh & latihan:** Multiplication integer a di semua degree complex integer ialah chain map.
- **Batas & asumsi:** Bukan map yang menggeser degree.
- **Keterkaitan:** Alat: B26-06A, B23-05C; Pemakai: B26-06D, B26-07C, B26-08A; Orientasi: tidak dinyatakan; Catatan: B26-06A; B23-05C.

</details>

<details>
<summary><strong>D. Identity dan komposisi chain maps</strong></summary>

**ID:** B26-06D
**Peran:** inti

**Catatan:** Komposisi diperiksa di setiap degree.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan composition menjaga square condition.
- **Poin bahasan:** • Dua squares; • Urutan komposisi; • Peta identitas
- **Definisi & notasi:** Jika α:C→D,β:D→E, maka βα:C→E.
- **Rumus & prosedur:** Substitusi d_E β α=β d_D α=β α d_C.
- **Contoh & latihan:** Matriks degreewise dapat dipakai bila basis finite.
- **Batas & asumsi:** Tidak memperkenalkan derived category.
- **Keterkaitan:** Alat: B26-06C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-06C.

</details>

<details>
<summary><strong>E. Cochain convention</strong></summary>

**ID:** B26-06E
**Peran:** fondasi

**Catatan:** Arah differential menentukan indeks boundary.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan differential naik dan turun.
- **Poin bahasan:** • Notasi superscript degree; • Degree+1; • Cochain map
- **Definisi & notasi:** d^i:C^i→C^(i+1), d^(i+1)d^i=0.
- **Rumus & prosedur:** Ubah diagram degree tanpa menukar kernel/image indeks.
- **Contoh & latihan:** Hom dari chain complex akan memberi cochain complex.
- **Batas & asumsi:** Jangan memakai rumus H_i pada superscript tanpa menyesuaikan indeks.
- **Keterkaitan:** Alat: B26-06A; Pemakai: B26-07E, B26-08E, B26-13A, B26-15F; Orientasi: tidak dinyatakan; Catatan: B26-06A.

</details>

</details>

<details>
<summary><strong>Bab 7: Homology dan cohomology konkret</strong></summary>

**Catatan:** Homology mencatat kegagalan exactness pada suatu degree.

**Fokus Bab:** Homology dan cohomology konkret
**Capaian Bab:** Pembaca mampu membentuk quotient cycles modulo boundaries. Pembaca mampu membuktikan H_i=0 iff exact di C_i. Pembaca mampu membuktikan chain map memberi H_i(α)[z]=[α_i z]. Pembaca mampu menghitung homology Z6 kali2→Z6 pada degree1 dan0. Pembaca mampu menghitung H0 dan H1 pada cochain N --×m→N. Pembaca mampu membedakan tipe quotient meski contoh cyclic finite sejenis.
**Batas Bab:** H_i=Z_i/B_i; H^i=ker d^i/im d^(i−1).

<details>
<summary><strong>A. Definisi homology</strong></summary>

**ID:** B26-07A
**Peran:** fondasi

**Catatan:** Boundary mengidentifikasi cycles yang ekuivalen.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk quotient cycles modulo boundaries.
- **Poin bahasan:** • Arah inklusi; • Konstruksi hasil bagi; • Equality kelas
- **Definisi & notasi:** H_i(C)=ker d_i/im d_(i+1).
- **Rumus & prosedur:** Gunakan6B agar quotient sah; dua cycles sama bila selisih boundary.
- **Contoh & latihan:** Z ×2→Z→0 memberi H0=Z2,H1=0.
- **Batas & asumsi:** Bukan homology ruang topologis.
- **Keterkaitan:** Alat: B26-06B, B23-07A; Pemakai: B26-07B, B26-07C, B26-07D, B26-07E, B26-11A, B26-15A; Orientasi: tidak dinyatakan; Catatan: B26-06B; B23-07A.

</details>

<details>
<summary><strong>B. Vanishing iff exact</strong></summary>

**ID:** B26-07B
**Peran:** inti

**Catatan:** Acyclic dan contractible berbeda syarat.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan H_i=0 iff exact di C_i.
- **Poin bahasan:** • Quotient nol; • Kernel=image; • Dua arah
- **Definisi & notasi:** Z_i/B_i=0 iff Z_i=B_i.
- **Rumus & prosedur:** Rujuk criterion quotient extreme dan definisi exact.
- **Contoh & latihan:** Complex dengan semua differential nol punya H_i=C_i.
- **Batas & asumsi:** Tidak menyebut semua acyclic complex contractible.
- **Keterkaitan:** Alat: B26-07A, B26-01A, B23-07E; Pemakai: B26-08C, B26-09A, B26-09E; Orientasi: tidak dinyatakan; Catatan: B26-07A,B26-01A; B23-07E.

</details>

<details>
<summary><strong>C. Map pada homology</strong></summary>

**ID:** B26-07C
**Peran:** inti

**Catatan:** Dua preservation membuat induced map sah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan chain map memberi H_i(α)[z]=[α_i z].
- **Poin bahasan:** • Cycle dijaga; • Boundary dijaga; • Bebas wakil
- **Definisi & notasi:** dαz=αdz=0 dan α d w=d α w.
- **Rumus & prosedur:** Turunkan map quotient; composition dari6D.
- **Contoh & latihan:** Kali3 pada complex ×2 menginduksi identity pada H0=Z2.
- **Batas & asumsi:** Tidak semua module map degreewise adalah chain map.
- **Keterkaitan:** Alat: B26-06C, B26-07A; Pemakai: B26-08B, B26-11D, B26-15D; Orientasi: tidak dinyatakan; Catatan: B26-06C,B26-07A.

</details>

<details>
<summary><strong>D. Homology complex cyclic</strong></summary>

**ID:** B26-07D
**Peran:** uji

**Catatan:** Ring scalar mengubah kernel.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung homology Z6 kali2→Z6 pada degree1 dan0.
- **Poin bahasan:** • Kernel peta; • Image peta; • Dua degree
- **Definisi & notasi:** H1={0,3}≅Z2,H0=Z6/{0,2,4}≅Z2.
- **Rumus & prosedur:** Daftar semua residu dan tulis isomorfisme, bukan equality literal set.
- **Contoh & latihan:** Bandingkan ×2:Z→Z yang injective.
- **Batas & asumsi:** Dua-term complex tidak otomatis resolusi Z2 atas Z6.
- **Keterkaitan:** Alat: B26-07A; Pemakai: B26-07F; Orientasi: tidak dinyatakan; Catatan: B26-07A.

</details>

<details>
<summary><strong>E. Cohomology dua-term</strong></summary>

**ID:** B26-07E
**Peran:** inti

**Catatan:** Cokernel terletak pada degree1 cochain ini.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung H0 dan H1 pada cochain N --×m→N.
- **Poin bahasan:** • Kernel degree0; • Cokernel degree1; • Indeks degree
- **Definisi & notasi:** H^0=N[m],H^1=N/mN.
- **Rumus & prosedur:** Definisikan N[m]={n:mn=0}; tidak tukar kernel dengan cokernel.
- **Contoh & latihan:** N=Z,m=2 memberi H0=0,H1=Z2.
- **Batas & asumsi:** Degree di luar0,1 ialah0.
- **Keterkaitan:** Alat: B26-06E, B26-07A; Pemakai: B26-07F, B26-13B, B26-14A; Orientasi: tidak dinyatakan; Catatan: B26-06E,B26-07A.

</details>

<details>
<summary><strong>F. Tidak mengidentifikasi Tor dengan Ext</strong></summary>

**ID:** B26-07F
**Peran:** uji

**Catatan:** Isomorphism type pada satu contoh bukan definisi.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan tipe quotient meski contoh cyclic finite sejenis.
- **Poin bahasan:** • Chain vs cochain; • Kernel vs cokernel; • Nilai berbeda
- **Definisi & notasi:** Untuk N=Z,m=2, kernel×2=0 tetapi cokernel Z2.
- **Rumus & prosedur:** Simpan contoh sebagai audit saat mendefinisikan Tor dan Ext kelak.
- **Contoh & latihan:** Bandingkan N=Z4,m=6 yang keduanya berjenis Z2.
- **Batas & asumsi:** Belum memberi definisi Tor/Ext di sini; hanya data homology.
- **Keterkaitan:** Alat: B26-07D, B26-07E; Pemakai: B26-12F; Orientasi: tidak dinyatakan; Catatan: B26-07D,B26-07E.

</details>

</details>

<details>
<summary><strong>Bab 8: Homotopy sebagai sertifikat map homologis</strong></summary>

**Catatan:** Homotopic chain maps memberi map homology sama melalui boundary eksplisit.

**Fokus Bab:** Homotopy sebagai sertifikat map homologis
**Capaian Bab:** Pembaca mampu menentukan h_i:C_i→D_(i+1) dengan α−β=dh+hd. Pembaca mampu membuktikan homotopic maps menginduksi homology map sama. Pembaca mampu menurunkan H_i=0 jika id homotopic zero. Pembaca mampu membuktikan h⊗id memberi homotopy setelah tensor. Pembaca mampu membuktikan precomposition dengan h memberi cochain homotopy.
**Batas Bab:** α,β:C→D chain maps.

<details>
<summary><strong>A. Formula chain homotopy</strong></summary>

**ID:** B26-08A
**Peran:** fondasi

**Catatan:** Homotopy bukan equality map asli.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan h_i:C_i→D_(i+1) dengan α−β=dh+hd.
- **Poin bahasan:** • Degree+1; • Dua suku; • Domain dan codomain
- **Definisi & notasi:** α_i−β_i=d_(i+1)h_i+h_(i−1)d_i.
- **Rumus & prosedur:** Tulis semua sumber/target untuk dua composite.
- **Contoh & latihan:** Pada complex identity R→R, h0=id memberi contracting homotopy.
- **Batas & asumsi:** Indeks harus mengikuti chain convention.
- **Keterkaitan:** Alat: B26-06C; Pemakai: B26-08B, B26-08D, B26-08E, B26-10C; Orientasi: tidak dinyatakan; Catatan: B26-06C.

</details>

<details>
<summary><strong>B. Cycle difference menjadi boundary</strong></summary>

**ID:** B26-08B
**Peran:** inti

**Catatan:** Kesamaan baru muncul setelah quotient homology.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan homotopic maps menginduksi homology map sama.
- **Poin bahasan:** • Unsur cycle; • Suku hd nol; • Unsur boundary
- **Definisi & notasi:** Jika dz=0,(α−β)z=d h z.
- **Rumus & prosedur:** Kelas perbedaan nol karena boundary.
- **Contoh & latihan:** Gunakan map identity dan zero pada contractible complex R --id→R.
- **Batas & asumsi:** Ini mengisi proof yang dihilangkan sumber Stacks, secara lokal.
- **Keterkaitan:** Alat: B26-08A, B26-07C; Pemakai: B26-08C; Orientasi: tidak dinyatakan; Catatan: B26-08A,B26-07C.

</details>

<details>
<summary><strong>C. Contractible mengakibatkan acyclic</strong></summary>

**ID:** B26-08C
**Peran:** inti

**Catatan:** Sertifikat homotopy lebih kuat dari vanishing.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan H_i=0 jika id homotopic zero.
- **Poin bahasan:** • Identity induced; • Zero induced; • H nol
- **Definisi & notasi:** H(id)=id,H(0)=0 sehingga id_H=0.
- **Rumus & prosedur:** Pakai B dan arti identitas nol.
- **Contoh & latihan:** Complex dua-term identity mempunyai homology nol.
- **Batas & asumsi:** Converse acyclic⇒contractible tidak diklaim.
- **Keterkaitan:** Alat: B26-08B, B26-07B; Pemakai: B26-10F; Orientasi: tidak dinyatakan; Catatan: B26-08B,B26-07B.

</details>

<details>
<summary><strong>D. Tensor menjaga homotopy</strong></summary>

**ID:** B26-08D
**Peran:** inti

**Catatan:** Preservasi homotopy tidak memerlukan flatness.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan h⊗id memberi homotopy setelah tensor.
- **Poin bahasan:** • Pelestarian penjumlahan; • Pelestarian komposisi; • Peta differential
- **Definisi & notasi:** Tensor α−β=dh+hd menjadi formula sama di C⊗N.
- **Rumus & prosedur:** Cek pure tensors lalu perluas linear.
- **Contoh & latihan:** Contractible summand tetap contractible setelah tensor.
- **Batas & asumsi:** Tidak memakai exactness tensor untuk argumen ini.
- **Keterkaitan:** Alat: B26-08A, B26-04E; Pemakai: B26-10E, B26-11C; Orientasi: tidak dinyatakan; Catatan: B26-08A,B26-04E.

</details>

<details>
<summary><strong>E. Hom membalik homotopy</strong></summary>

**ID:** B26-08E
**Peran:** inti

**Catatan:** Precomposition membalik sumber, bukan target N.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan precomposition dengan h memberi cochain homotopy.
- **Poin bahasan:** • Arrow reversal; • Degree−1; • Boundary formula
- **Definisi & notasi:** Pada φ∈Hom(D_i,N), k^i(φ)=φh_(i−1).
- **Rumus & prosedur:** Hitung kδ+δk sebagai precomposition α−β.
- **Contoh & latihan:** Identity complex menjadi Hom contractible complex.
- **Batas & asumsi:** Jangan menyalin arah salah lemma-ext-welldefined sumber.
- **Keterkaitan:** Alat: B26-08A, B26-03B, B26-06E; Pemakai: B26-10E, B26-13D; Orientasi: tidak dinyatakan; Catatan: B26-08A,B26-03B,B26-06E.

</details>

</details>

<details>
<summary><strong>Bab 9: Resolusi bebas dan prinsip pilihan eksplisit</strong></summary>

**Catatan:** Resolusi dibangun berulang dari penutup bebas, bukan selalu berhenti.

**Fokus Bab:** Resolusi bebas dan prinsip pilihan eksplisit
**Capaian Bab:** Pembaca mampu mendefinisikan exact complex F_•→M→0 dengan F_i free. Pembaca mampu membuktikan setiap modul mempunyai resolusi bebas. Pembaca mampu membangun lift map dari free module R^(S) melalui surjection. Pembaca mampu membuktikan M fg atas R Noetherian mempunyai resolusi dengan tiap F_i finite free. Pembaca mampu membuktikan …→R --ε→R --ε→R→k→0 exact untuk R=k[ε]/ε².
**Batas Bab:** Modul arbitrary atas R; pilihan preimage basis arbitrary memakai aksioma pilihan sebagai latar set-teoretis.

<details>
<summary><strong>A. Augmentasi resolusi</strong></summary>

**ID:** B26-09A
**Peran:** fondasi

**Catatan:** M bukan term tensor yang dipakai menghitung positive homology.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan exact complex F_•→M→0 dengan F_i free.
- **Poin bahasan:** • Map augmentasi; • Kernel=image; • Degree nol
- **Definisi & notasi:** H0(F_•)≅M,H_i(F_•)=0 untuk i&gt;0.
- **Rumus & prosedur:** Bedakan augmented complex yang exact dan complex tanpa M dengan H0=M.
- **Contoh & latihan:** 0→Z kali m→Z→Z/m→0 untuk m&gt;0.
- **Batas & asumsi:** Finite length bukan bagian definisi resolusi umum.
- **Keterkaitan:** Alat: B26-07B, B26-01D; Pemakai: B26-09B, B26-09E, B26-10A, B26-12A, B26-13A; Orientasi: tidak dinyatakan; Catatan: B26-07B,B26-01D.

</details>

<details>
<summary><strong>B. Membangun resolusi berulang</strong></summary>

**ID:** B26-09B
**Peran:** inti

**Catatan:** Kernel baru dapat membutuhkan infinitely many generators.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan setiap modul mempunyai resolusi bebas.
- **Poin bahasan:** • Penutup bebas; • Kernel peta; • Iterasi penutup kernel
- **Definisi & notasi:** Pilih F0=R^(M)→M, lalu F1 free onto kernel, dan ulang.
- **Rumus & prosedur:** Map F_(i+1) ke F_i melalui kernel inclusion; image tepat kernel by construction.
- **Contoh & latihan:** Modul yang tidak fg tetap memakai himpunan basis, bukan R^n finite.
- **Batas & asumsi:** Iterasi dan lift arbitrary memakai latar pilihan di C; bukan theorem ring Noetherian.
- **Keterkaitan:** Alat: B26-09A, B23-12E; Pemakai: B26-09D, B26-17C; Orientasi: tidak dinyatakan; Catatan: B26-09A; B23-12E.

</details>

<details>
<summary><strong>C. Lift basis arbitrary</strong></summary>

**ID:** B26-09C
**Peran:** inti

**Catatan:** Proof umum menyatakan bekal set-teoretisnya.

**Brief:**
- **Tujuan:** Pembaca mampu membangun lift map dari free module R^(S) melalui surjection.
- **Poin bahasan:** • Pilihan per indeks; • Finite support; • Ekstensi peta linear
- **Definisi & notasi:** Untuk tiap s pilih preimage n_s dari citra e_s; g(Σr_s e_s)=Σr_s n_s.
- **Rumus & prosedur:** Nyatakan penggunaan aksioma pilihan untuk family arbitrary; cek pg=f pada setiap basis.
- **Contoh & latihan:** Bila S finite cukup pilihan finite dari B23-12D.
- **Batas & asumsi:** Aksioma pilihan diterima sebagai latar, tidak dibuktikan; tidak mengklaim pilihan general tanpa syarat.
- **Keterkaitan:** Alat: B23-12C, B23-12D; Pemakai: B26-10A, B26-10B, B26-16B, B26-17A, B26-18A; Orientasi: tidak dinyatakan; Catatan: B23-12C,B23-12D.

</details>

<details>
<summary><strong>D. Resolusi finite free atas Noetherian</strong></summary>

**ID:** B26-09D
**Peran:** inti

**Catatan:** Dua arti finiteness resolusi dipisahkan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan M fg atas R Noetherian mempunyai resolusi dengan tiap F_i finite free.
- **Poin bahasan:** • Kernel fg; • Langkah induksi; • Panjang tak dijamin
- **Definisi & notasi:** Pilih finite generators M; setiap kernel submodul finite free fg menurut B24-04C.
- **Rumus & prosedur:** Ulang pilihan finite generators kernel.
- **Contoh & latihan:** Z/m memakai panjang1; ring lain mungkin infinite length.
- **Batas & asumsi:** Tiap term finite tidak berarti jumlah term finite.
- **Keterkaitan:** Alat: B26-09B, B24-04C, B24-04D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-09B; B24-04C,B24-04D.

</details>

<details>
<summary><strong>E. Resolusi periodic dual numbers</strong></summary>

**ID:** B26-09E
**Peran:** uji

**Catatan:** Finite ring presentation tidak menjamin resolusi pendek.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan …→R --ε→R --ε→R→k→0 exact untuk R=k[ε]/ε².
- **Poin bahasan:** • Square zero; • Kernel ε; • Image ε
- **Definisi & notasi:** Ker(×ε)=(ε)=im(×ε); ker R→k=(ε).
- **Rumus & prosedur:** Tulis unsur a+bε untuk menghitung kernel.
- **Contoh & latihan:** Ini resolusi infinite dengan term rank1.
- **Batas & asumsi:** Tidak mengganti ε dengan arbitrary nilpoten tanpa menghitung kernel.
- **Keterkaitan:** Alat: B26-09A, B26-07B; Pemakai: B26-12E, B26-14E, B26-19C; Orientasi: tidak dinyatakan; Catatan: B26-09A,B26-07B.

</details>

</details>

<details>
<summary><strong>Bab 10: Perbandingan resolusi dan independensi</strong></summary>

**Catatan:** Independensi berasal dari lift dan homotopy, bukan kemiripan contoh.

**Fokus Bab:** Perbandingan resolusi dan independensi
**Capaian Bab:** Pembaca mampu mengangkat f:M→N menjadi α0:F0→G0. Pembaca mampu membangun α_i agar d_G α_i=α_(i−1)d_F. Pembaca mampu membangun h_i untuk α−β yang mengangkat map M→N sama. Pembaca mampu membuktikan ada chain homotopy equivalence F↔G. Pembaca mampu menurunkan isomorfisme canonical homology setelah dua operasi. Pembaca mampu membandingkan resolusi F dengan F⊕(R --id→R).
**Batas Bab:** F,G free resolutions; augmentations disebut eksplisit.

<details>
<summary><strong>A. Lift map pada degree0</strong></summary>

**ID:** B26-10A
**Peran:** inti

**Catatan:** Degree0 memulai konstruksi chain map.

**Brief:**
- **Tujuan:** Pembaca mampu mengangkat f:M→N menjadi α0:F0→G0.
- **Poin bahasan:** • Augmentasi onto; • Free source; • Pengangkatan peta
- **Definisi & notasi:** ε_G α0=f ε_F.
- **Rumus & prosedur:** Gunakan lift basis arbitrary9C.
- **Contoh & latihan:** Map Z/m→Z/m identity dapat diangkat identity Z.
- **Batas & asumsi:** Tidak menuntut lift unik.
- **Keterkaitan:** Alat: B26-09C, B26-09A; Pemakai: B26-10B; Orientasi: tidak dinyatakan; Catatan: B26-09C,B26-09A.

</details>

<details>
<summary><strong>B. Induksi lift degree tinggi</strong></summary>

**ID:** B26-10B
**Peran:** inti

**Catatan:** Exactness target membuka setiap langkah lift.

**Brief:**
- **Tujuan:** Pembaca mampu membangun α_i agar d_G α_i=α_(i−1)d_F.
- **Poin bahasan:** • Composite nol; • Image kernel; • Target exact
- **Definisi & notasi:** α_(i−1)d_F mempunyai image dalam ker d_G=im d_G berikutnya.
- **Rumus & prosedur:** Lift melalui surjection G_i→ker d_(i−1) memakai F_i free.
- **Contoh & latihan:** Tulis langkah i=1 dengan augmentation sebagai d0.
- **Batas & asumsi:** Target resolution exact; sekadar target complex tidak cukup.
- **Keterkaitan:** Alat: B26-10A, B26-09C; Pemakai: B26-10C, B26-11C; Orientasi: tidak dinyatakan; Catatan: B26-10A,B26-09C.

</details>

<details>
<summary><strong>C. Dua lift homotopic</strong></summary>

**ID:** B26-10C
**Peran:** inti

**Catatan:** Uniqueness hanya sampai homotopy.

**Brief:**
- **Tujuan:** Pembaca mampu membangun h_i untuk α−β yang mengangkat map M→N sama.
- **Poin bahasan:** • Selisih degree0; • Koreksi lift sebelumnya; • Lift rekursif
- **Definisi & notasi:** γ0=α0−β0 berimage dalam ker ε_G; lift h0. Lalu γ_i−h_(i−1)d_F berimage ker d_G.
- **Rumus & prosedur:** Pilih h_i sehingga d_G h_i=γ_i−h_(i−1)d_F.
- **Contoh & latihan:** Formula lengkap memberi γ=dh+hd.
- **Batas & asumsi:** Semua F_i free dan G exact; prinsip pilihan9C tetap latar.
- **Keterkaitan:** Alat: B26-10B, B26-08A; Pemakai: B26-10D, B26-11C, B26-13D; Orientasi: tidak dinyatakan; Catatan: B26-10B,B26-08A.

</details>

<details>
<summary><strong>D. Dua resolusi satu modul</strong></summary>

**ID:** B26-10D
**Peran:** inti

**Catatan:** Homotopy equivalence cukup untuk invariansi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ada chain homotopy equivalence F↔G.
- **Poin bahasan:** • Lift identity; • Dua composites; • Sertifikat chain homotopy
- **Definisi & notasi:** Lift id_M dua arah; composites dan identity mengangkat map sama.
- **Rumus & prosedur:** Gunakan C untuk composites homotopic identity.
- **Contoh & latihan:** Tidak harus iso modul degreewise.
- **Batas & asumsi:** Free resolutions; bukan semua complex dengan homology sama.
- **Keterkaitan:** Alat: B26-10C; Pemakai: B26-10E; Orientasi: tidak dinyatakan; Catatan: B26-10C.

</details>

<details>
<summary><strong>E. Independensi setelah tensor dan Hom</strong></summary>

**ID:** B26-10E
**Peran:** inti

**Catatan:** Independensi dibuktikan sebelum nama invariant dipakai.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan isomorfisme canonical homology setelah dua operasi.
- **Poin bahasan:** • Homotopy tensor; • Homotopy Hom; • Inverse induced
- **Definisi & notasi:** Homotopy equivalence D tetap demikian setelah tensor N dan Hom(−,N).
- **Rumus & prosedur:** Gunakan8D/E; kedua composite induced identity.
- **Contoh & latihan:** Ini landasan definisi Tor/Ext, bukan uji satu resolusi saja.
- **Batas & asumsi:** Canonical berarti map induced tidak bergantung pilihan lift; bukan equality literal quotient.
- **Keterkaitan:** Alat: B26-10D, B26-08D, B26-08E; Pemakai: B26-10F, B26-11A, B26-11E, B26-13B, B26-14C, B26-19F; Orientasi: tidak dinyatakan; Catatan: B26-10D,B26-08D,B26-08E.

</details>

<details>
<summary><strong>F. Menambah summand contractible</strong></summary>

**ID:** B26-10F
**Peran:** uji

**Catatan:** Resolusi tidak unik sebagai daftar matriks.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan resolusi F dengan F⊕(R --id→R).
- **Poin bahasan:** • Arah inklusi; • Peta proyeksi; • Sertifikat chain homotopy
- **Definisi & notasi:** Projection dan inclusion homotopy inverse karena summand contractible.
- **Rumus & prosedur:** Gunakan explicit h=id pada summand.
- **Contoh & latihan:** Hasil Tor/Ext tidak berubah walau ukuran matriks resolusi bertambah.
- **Batas & asumsi:** Satu contoh mengilustrasikan E, tidak membuktikan general independence.
- **Keterkaitan:** Alat: B26-10E, B26-08C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-10E,B26-08C.

</details>

</details>

<details>
<summary><strong>Bab 11: Definisi Tor dan funktorialitas</strong></summary>

**Catatan:** Tor memakai homology chain complex tensor resolusi pertama.

**Fokus Bab:** Definisi Tor dan funktorialitas
**Capaian Bab:** Pembaca mampu mendefinisikan Tor_i(M,N)=H_i(F_•⊗N). Pembaca mampu membuktikan Tor0(M,N)≅M⊗N. Pembaca mampu membangun Tor_i(f,N) melalui lift chain map. Pembaca mampu membangun Tor_i(M,g) melalui id_F⊗g. Pembaca mampu membuktikan Tor_i(F,N)=0 untuk i&gt;0 bila F free.
**Batas Bab:** i≥0; R commutative ber-1.

<details>
<summary><strong>A. Tor dari resolusi bebas</strong></summary>

**ID:** B26-11A
**Peran:** fondasi

**Catatan:** Resolusi menyelesaikan ketidakexactan tensor.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan Tor_i(M,N)=H_i(F_•⊗N).
- **Poin bahasan:** • Resolusi M; • Tensor dengan resolusi; • Quotient homology
- **Definisi & notasi:** F_•→M free resolution; independensi dari10E.
- **Rumus & prosedur:** Jangan menambahkan augmentation M⊗N sebagai term saat mengambil H0.
- **Contoh & latihan:** Pakai resolusi Z/m pada Bab12.
- **Batas & asumsi:** Bukan mendefinisikan Tor_i sebagai seluruh kernel tanpa quotient boundary.
- **Keterkaitan:** Alat: B26-10E, B26-07A, B26-04E; Pemakai: B26-11B, B26-11C, B26-11D, B26-11E, B26-12B, B26-12D, B26-12E, B26-18D; Orientasi: tidak dinyatakan; Catatan: B26-10E,B26-07A,B26-04E.

</details>

<details>
<summary><strong>B. Degree nol tensor biasa</strong></summary>

**ID:** B26-11B
**Peran:** inti

**Catatan:** Degree0 mengembalikan tensor.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Tor0(M,N)≅M⊗N.
- **Poin bahasan:** • Cokernel d1; • Right exactness; • Map augmentasi
- **Definisi & notasi:** H0(F⊗N)=coker(d1⊗id).
- **Rumus & prosedur:** Gunakan5B pada coker d1=M.
- **Contoh & latihan:** Untuk M=Z/m, Tor0=N/mN.
- **Batas & asumsi:** Tidak menyamakan Tor1 dengan cokernel yang sama.
- **Keterkaitan:** Alat: B26-11A, B26-05B; Pemakai: B26-12F, B26-16C, B26-17E, B26-19A; Orientasi: tidak dinyatakan; Catatan: B26-11A,B26-05B.

</details>

<details>
<summary><strong>C. Covariant pada argumen pertama</strong></summary>

**ID:** B26-11C
**Peran:** inti

**Catatan:** Tor menjaga arah map sumber modul.

**Brief:**
- **Tujuan:** Pembaca mampu membangun Tor_i(f,N) melalui lift chain map.
- **Poin bahasan:** • Lift f; • Homotopy uniqueness; • Arrow same
- **Definisi & notasi:** f:M→M' memberi Tor_i(M,N)→Tor_i(M',N).
- **Rumus & prosedur:** Pilih lift10B, tensor, lalu homology;10C dan8D memberi independence.
- **Contoh & latihan:** Identity dan composition dari lift composites.
- **Batas & asumsi:** Tidak membalik panah seperti Ext pertama.
- **Keterkaitan:** Alat: B26-10B, B26-10C, B26-08D, B26-11A; Pemakai: B26-19D; Orientasi: tidak dinyatakan; Catatan: B26-10B,B26-10C,B26-08D,B26-11A.

</details>

<details>
<summary><strong>D. Covariant pada argumen kedua</strong></summary>

**ID:** B26-11D
**Peran:** inti

**Catatan:** Dua argumen covariant dengan konstruksi berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membangun Tor_i(M,g) melalui id_F⊗g.
- **Poin bahasan:** • Target map; • Chain square; • Pelestarian komposisi
- **Definisi & notasi:** g:N→N' memberi F⊗N→F⊗N'.
- **Rumus & prosedur:** Terapkan4E degreewise lalu7C.
- **Contoh & latihan:** Kali a:N→N memberi kali a pada Tor.
- **Batas & asumsi:** Tidak membutuhkan lift resolusi N karena definisi memakai resolusi M.
- **Keterkaitan:** Alat: B26-11A, B26-04E, B26-07C; Pemakai: B26-19D; Orientasi: tidak dinyatakan; Catatan: B26-11A,B26-04E,B26-07C.

</details>

<details>
<summary><strong>E. Free first argument</strong></summary>

**ID:** B26-11E
**Peran:** inti

**Catatan:** Resolusi pendek adalah certificate vanishing.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Tor_i(F,N)=0 untuk i&gt;0 bila F free.
- **Poin bahasan:** • Resolusi panjang0; • Term nol; • Invariansi pilihan resolusi
- **Definisi & notasi:** Pakai F pada degree0 dan0 di degree positif.
- **Rumus & prosedur:** Dapatkan positive homology nol lalu gunakan10E.
- **Contoh & latihan:** Tor1(Z,Z2)=0.
- **Batas & asumsi:** Tidak menyimpulkan semua torsion-free modules free.
- **Keterkaitan:** Alat: B26-11A, B26-10E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-11A,B26-10E.

</details>

</details>

<details>
<summary><strong>Bab 12: Tor cyclic dan resolusi yang tidak pendek</strong></summary>

**Catatan:** Formula cyclic dihitung dari kernel, bukan sekadar gcd ditebak.

**Fokus Bab:** Tor cyclic dan resolusi yang tidak pendek
**Capaian Bab:** Pembaca mampu memeriksa0→Z --m→Z→Z/m→0 exact. Pembaca mampu menurunkan Tor1^Z(Z/m,N)≅N[m]. Pembaca mampu membuktikan N[m]≅Z/d untuk N=Z/n,d=gcd(m,n). Pembaca mampu membuktikan Tor_i^Z(Z/m,N)=0 untuk i≥2. Pembaca mampu menghitung Tor_i^R(k,k)≅k untuk R=k[ε]/ε². Pembaca mampu membedakan quotient N/mN dari kernel N[m] pada data yang sama.
**Batas Bab:** Untuk Z/m,m&gt;0; contoh dual numbers diberi ring sendiri.

<details>
<summary><strong>A. Resolusi Z/m atas Z</strong></summary>

**ID:** B26-12A
**Peran:** inti

**Catatan:** Syarat m nonzero mengendalikan panjang resolusi.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa0→Z --m→Z→Z/m→0 exact.
- **Poin bahasan:** • Injectivity m; • Image mZ; • Map augmentasi
- **Definisi & notasi:** m&gt;0 sehingga ×m di Z injective.
- **Rumus & prosedur:** Periksa setiap posisi; tensor N memberi complex N --m→N.
- **Contoh & latihan:** Z6 ditensor Z4 memakai map×6 pada Z4.
- **Batas & asumsi:** m=0 tidak memakai resolusi injective ini.
- **Keterkaitan:** Alat: B26-09A, B26-01D, B26-04D; Pemakai: B26-12B, B26-12D, B26-14A, B26-14C; Orientasi: tidak dinyatakan; Catatan: B26-09A,B26-01D,B26-04D.

</details>

<details>
<summary><strong>B. Tor1 cyclic dengan target arbitrary</strong></summary>

**ID:** B26-12B
**Peran:** inti

**Catatan:** Di resolusi ini boundary degree1 nol.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan Tor1^Z(Z/m,N)≅N[m].
- **Poin bahasan:** • Kernel m; • Boundary nol; • Struktur modul
- **Definisi & notasi:** F_i=0 untuk i≥2, jadi H1=ker(×m:N→N).
- **Rumus & prosedur:** Tulis N[m] lalu identifikasi dari12A.
- **Contoh & latihan:** Tor1(Z/2,Z)=0.
- **Batas & asumsi:** Tidak mengasumsikan N finite.
- **Keterkaitan:** Alat: B26-12A, B26-11A; Pemakai: B26-12C, B26-12F, B26-19B; Orientasi: tidak dinyatakan; Catatan: B26-12A,B26-11A.

</details>

<details>
<summary><strong>C. Target cyclic finite</strong></summary>

**ID:** B26-12C
**Peran:** inti

**Catatan:** Gcd muncul dari divisibility kernel.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan N[m]≅Z/d untuk N=Z/n,d=gcd(m,n).
- **Poin bahasan:** • Keterbagian integer; • Generator n/d; • Order d
- **Definisi & notasi:** Kernel generated[n/d] dan berorde d.
- **Rumus & prosedur:** mn condition: n∣ma iff n/d∣a menggunakan coprimality m/d,n/d.
- **Contoh & latihan:** m=6,n=4 memberi{0,2}≅Z2.
- **Batas & asumsi:** Isomorphism, bukan equality sets dengan Z/d.
- **Keterkaitan:** Alat: B26-12B; Pemakai: B26-19A; Orientasi: tidak dinyatakan; Catatan: B26-12B; divisibility integer Buku19.

</details>

<details>
<summary><strong>D. Higher Tor vanishing untuk cyclic integer</strong></summary>

**ID:** B26-12D
**Peran:** inti

**Catatan:** Vanishing datang dari resolusi sah, bukan pola angka.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Tor_i^Z(Z/m,N)=0 untuk i≥2.
- **Poin bahasan:** • Panjang resolusi1; • Term nol; • Invariansi pilihan resolusi
- **Definisi & notasi:** Resolusi12A tidak punya positive term di atas1.
- **Rumus & prosedur:** Terapkan definisi homology.
- **Contoh & latihan:** Jangan memperluas ke semua modul atas semua ring.
- **Batas & asumsi:** m&gt;0 dan ring Z pada theorem ini.
- **Keterkaitan:** Alat: B26-12A, B26-11A; Pemakai: B26-19B; Orientasi: tidak dinyatakan; Catatan: B26-12A,B26-11A.

</details>

<details>
<summary><strong>E. Tor dual numbers di semua degree</strong></summary>

**ID:** B26-12E
**Peran:** uji

**Catatan:** Ring scalar mengubah durasi homology.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung Tor_i^R(k,k)≅k untuk R=k[ε]/ε².
- **Poin bahasan:** • Resolusi periodic; • ε bertindak nol; • Quotient homology
- **Definisi & notasi:** Tensor resolusi9E dengan k=R/(ε) membuat semua differential nol.
- **Rumus & prosedur:** Setiap term k sehingga H_i=k untuk i≥0.
- **Contoh & latihan:** Kontras dengan vanishing12D.
- **Batas & asumsi:** Tensor k di atas R, bukan di atas field k.
- **Keterkaitan:** Alat: B26-09E, B26-11A; Pemakai: B26-19C; Orientasi: tidak dinyatakan; Catatan: B26-09E,B26-11A.

</details>

<details>
<summary><strong>F. Tor0 dan Tor1 dari satu map</strong></summary>

**ID:** B26-12F
**Peran:** uji

**Catatan:** Indeks adalah bagian definisi.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan quotient N/mN dari kernel N[m] pada data yang sama.
- **Poin bahasan:** • Degree nol; • Degree satu; • Contoh berbeda
- **Definisi & notasi:** N=Z,m=2 memberi Tor0=Z2,Tor1=0.
- **Rumus & prosedur:** Hitung dua degree terpisah sebelum menuliskan gcd finite.
- **Contoh & latihan:** N=Z4,m=6 memberi dua tipe Z2 tetapi quotient/ker berbeda model.
- **Batas & asumsi:** Tidak menukar rumus karena finite example kebetulan sejenis.
- **Keterkaitan:** Alat: B26-11B, B26-12B, B26-07F; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-11B,B26-12B,B26-07F.

</details>

</details>

<details>
<summary><strong>Bab 13: Definisi Ext dan arah panah</strong></summary>

**Catatan:** Ext diperoleh dari cohomology Hom dengan resolusi argumen pertama.

**Fokus Bab:** Definisi Ext dan arah panah
**Capaian Bab:** Pembaca mampu membuktikan δ²=0 untuk Hom(F_•,N). Pembaca mampu mendefinisikan Ext_R^i(M,N)=H^i(Hom(F_•,N)). Pembaca mampu membuktikan Ext0(M,N)≅Hom(M,N). Pembaca mampu membangun Ext^i(f,N):Ext^i(M',N)→Ext^i(M,N) untuk f:M→M'. Pembaca mampu membangun Ext^i(M,g) melalui postcomposition.
**Batas Bab:** i≥0; d^i(φ)=φd_(i+1), tanpa sign tambahan dalam convention ini.

<details>
<summary><strong>A. Complex Hom dari resolusi</strong></summary>

**ID:** B26-13A
**Peran:** fondasi

**Catatan:** Contravariance mengubah chain menjadi cochain.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan δ²=0 untuk Hom(F_•,N).
- **Poin bahasan:** • Prakomposisi peta; • Arrow degree naik; • Square zero
- **Definisi & notasi:** Hom(F0,N)→Hom(F1,N)→⋯ dengan δφ=φd.
- **Rumus & prosedur:** δ²φ=φd d=0.
- **Contoh & latihan:** Pada resolusi×m di Z, δ ialah×m pada N.
- **Batas & asumsi:** Jangan mempertahankan arah chain setelah Hom.
- **Keterkaitan:** Alat: B26-03B, B26-06E, B26-09A; Pemakai: B26-13B, B26-13E; Orientasi: tidak dinyatakan; Catatan: B26-03B,B26-06E,B26-09A.

</details>

<details>
<summary><strong>B. Ext sebagai cohomology</strong></summary>

**ID:** B26-13B
**Peran:** fondasi

**Catatan:** Definisi mengikuti cochain grading.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan Ext_R^i(M,N)=H^i(Hom(F_•,N)).
- **Poin bahasan:** • Resolusi bebas; • Quotient cohomology; • Independensi pilihan resolusi
- **Definisi & notasi:** Independensi melalui10E dan homotopy Hom8E.
- **Rumus & prosedur:** Tulis cycles dan boundaries pada degree i.
- **Contoh & latihan:** Panjang1 integer memberi cokernel di degree1.
- **Batas & asumsi:** Bukan kernel degree1 bila differential masuk nonzero.
- **Keterkaitan:** Alat: B26-13A, B26-10E, B26-07E; Pemakai: B26-13C, B26-13D, B26-13E, B26-14A, B26-14E; Orientasi: tidak dinyatakan; Catatan: B26-13A,B26-10E,B26-07E.

</details>

<details>
<summary><strong>C. Ext0 sama dengan Hom</strong></summary>

**ID:** B26-13C
**Peran:** inti

**Catatan:** Degree0 kembali ke Hom biasa.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Ext0(M,N)≅Hom(M,N).
- **Poin bahasan:** • Kernel δ0; • Membunuh relations; • Peta turun quotient
- **Definisi & notasi:** φ:F0→N dengan φd1=0 turun unik melalui M=coker d1.
- **Rumus & prosedur:** Gunakan criterion quotient map.
- **Contoh & latihan:** Hom(Z/m,N)≅N[m].
- **Batas & asumsi:** Tidak mendefinisikan Ext negatif; buku memakai i≥0.
- **Keterkaitan:** Alat: B26-13B, B23-07D; Pemakai: B26-16D, B26-17D, B26-19A; Orientasi: tidak dinyatakan; Catatan: B26-13B; B23-07D.

</details>

<details>
<summary><strong>D. Contravariant pertama</strong></summary>

**ID:** B26-13D
**Peran:** inti

**Catatan:** Arah pertama ditentukan precomposition.

**Brief:**
- **Tujuan:** Pembaca mampu membangun Ext^i(f,N):Ext^i(M',N)→Ext^i(M,N) untuk f:M→M'.
- **Poin bahasan:** • Lift f; • Prakomposisi peta; • Independensi pilihan lift
- **Definisi & notasi:** Lift α:F→G memberi Hom(G,N)→Hom(F,N).
- **Rumus & prosedur:** 8E dan10C memberi map cohomology bebas pilihan; compositions membalik urutan.
- **Contoh & latihan:** Tulis domain dan codomain sebelum composite.
- **Batas & asumsi:** Koreksi arah panah snapshot lemma-ext-welldefined Stacks dipertahankan; tidak menyalin salah arah.
- **Keterkaitan:** Alat: B26-13B, B26-10C, B26-08E; Pemakai: B26-17D, B26-19D; Orientasi: tidak dinyatakan; Catatan: B26-13B,B26-10C,B26-08E.

</details>

<details>
<summary><strong>E. Covariant kedua</strong></summary>

**ID:** B26-13E
**Peran:** inti

**Catatan:** Ext membalik tepat argumen pertama.

**Brief:**
- **Tujuan:** Pembaca mampu membangun Ext^i(M,g) melalui postcomposition.
- **Poin bahasan:** • Map target; • Cochain map; • Arah sama
- **Definisi & notasi:** g:N→N' memberi Hom(F,N)→Hom(F,N').
- **Rumus & prosedur:** Periksa gφd=(gφ)d lalu induce cohomology.
- **Contoh & latihan:** Kali a pada target memberi multiplication a pada Ext.
- **Batas & asumsi:** Tidak membalik kedua argumen sekaligus.
- **Keterkaitan:** Alat: B26-13A, B26-13B, B26-03A; Pemakai: B26-19D; Orientasi: tidak dinyatakan; Catatan: B26-13A,B26-13B,B26-03A.

</details>

</details>

<details>
<summary><strong>Bab 14: Ext cyclic dan hambatan extension</strong></summary>

**Catatan:** Formula integer memperlihatkan beda Ext dari Tor meski gcd dapat sama.

**Fokus Bab:** Ext cyclic dan hambatan extension
**Capaian Bab:** Pembaca mampu membuktikan Ext_Z^1(Z/m,N)≅N/mN. Pembaca mampu menurunkan N/mN≅Z/d saat N=Z/n. Pembaca mampu membuktikan Ext_Z^i(Z/m,N)=0 untuk i≥2. Pembaca mampu mengukur perubahan lift e atas generator Z/m melalui kelas me∈N/mN. Pembaca mampu menghitung Ext_R^i(k,k)≅k di semua i≥0.
**Batas Bab:** m,n&gt;0; scalar Z kecuali unit terakhir.

<details>
<summary><strong>A. Ext1 cyclic dengan target arbitrary</strong></summary>

**ID:** B26-14A
**Peran:** inti

**Catatan:** Ext1 membaca cokernel, Tor1 kernel.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Ext_Z^1(Z/m,N)≅N/mN.
- **Poin bahasan:** • Hom free rank1; • Cokernel peta; • Degree satu
- **Definisi & notasi:** Hom(Z,N)≅N lewat nilai1; induced differential×m.
- **Rumus & prosedur:** Resolusi12A dan cohomology dua-term7E memberi formula.
- **Contoh & latihan:** Ext1(Z2,Z)=Z2 sementara Tor1(Z2,Z)=0.
- **Batas & asumsi:** N arbitrary Z-modul.
- **Keterkaitan:** Alat: B26-12A, B26-13B, B26-07E; Pemakai: B26-14B, B26-14C, B26-14D, B26-16E, B26-18E, B26-19B; Orientasi: tidak dinyatakan; Catatan: B26-12A,B26-13B,B26-07E.

</details>

<details>
<summary><strong>B. Target cyclic finite untuk Ext</strong></summary>

**ID:** B26-14B
**Peran:** inti

**Catatan:** Quotient dan kernel punya identifikasi berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan N/mN≅Z/d saat N=Z/n.
- **Poin bahasan:** • Image generated m; • Konstruksi hasil bagi; • Pembagi bersama terbesar
- **Definisi & notasi:** Z/n modulo subgroup m(Z/n)≅Z/(mZ+nZ).
- **Rumus & prosedur:** Ideal mZ+nZ=dZ memberi quotient cyclic.
- **Contoh & latihan:** m=6,n=4 memberi dua cosets{0,2},{1,3}.
- **Batas & asumsi:** Bukan equality literal dengan kernel{0,2}.
- **Keterkaitan:** Alat: B26-14A, B23-07E; Pemakai: B26-19A; Orientasi: tidak dinyatakan; Catatan: B26-14A; B23-07E.

</details>

<details>
<summary><strong>C. Higher Ext cyclic integer</strong></summary>

**ID:** B26-14C
**Peran:** inti

**Catatan:** Vanishing tidak menyiratkan degree1 nol.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Ext_Z^i(Z/m,N)=0 untuk i≥2.
- **Poin bahasan:** • Resolusi panjang1; • Cochain nol; • Independensi pilihan resolusi
- **Definisi & notasi:** Hom F_i nol untuk i≥2.
- **Rumus & prosedur:** Gunakan resolusi sah12A, bukan asumsi projective dimension semua ring1.
- **Contoh & latihan:** Ext1 boleh nonzero walau higher hilang.
- **Batas & asumsi:** m&gt;0, ring Z dan argumen pertama Z/m.
- **Keterkaitan:** Alat: B26-14A, B26-12A, B26-10E; Pemakai: B26-19B; Orientasi: tidak dinyatakan; Catatan: B26-14A,B26-12A,B26-10E.

</details>

<details>
<summary><strong>D. Sertifikat nonsplit cyclic extension</strong></summary>

**ID:** B26-14D
**Peran:** inti

**Catatan:** Hambatan lift dijelaskan tanpa mengklaim theorem classification umum.

**Brief:**
- **Tujuan:** Pembaca mampu mengukur perubahan lift e atas generator Z/m melalui kelas me∈N/mN.
- **Poin bahasan:** • Pengangkatan generator; • Submodul N; • Perubahan m n; • Section criterion
- **Definisi & notasi:** Dalam0→N→E→Z/m→0, lift e memberi me=i(n); ganti e+i(t) mengubah n menjadi n+mt.
- **Rumus & prosedur:** Kelas[n] intrinsic; kelas0 iff ada lift e' dengan me'=0, yang memberi section.
- **Contoh & latihan:** Sequence0→Z kali2→Z→Z2→0 memberi kelas1 mod2 setelah identifikasi inclusion×2.
- **Batas & asumsi:** Ini criterion cyclic langsung; klasifikasi seluruh extensions sebagai Yoneda Ext tidak dibuktikan.
- **Keterkaitan:** Alat: B26-14A, B26-02A, B26-02D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-14A,B26-02A,B26-02D.

</details>

<details>
<summary><strong>E. Ext dual numbers</strong></summary>

**ID:** B26-14E
**Peran:** uji

**Catatan:** Ring bukan field walau memakai coefficient field.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung Ext_R^i(k,k)≅k di semua i≥0.
- **Poin bahasan:** • Resolusi periodic; • Hom maps nol; • Quotient cohomology
- **Definisi & notasi:** Hom_R(R,k)≅k dan precomposition ε nol karena εk=0.
- **Rumus & prosedur:** Gunakan9E degreewise.
- **Contoh & latihan:** Bandingkan dengan Tor12E tanpa menganggap dua functor sama.
- **Batas & asumsi:** R=k[ε]/ε², bukan scalar field k.
- **Keterkaitan:** Alat: B26-09E, B26-13B; Pemakai: B26-19C; Orientasi: tidak dinyatakan; Catatan: B26-09E,B26-13B.

</details>

</details>

<details>
<summary><strong>Bab 15: Connecting homomorphism pada kompleks</strong></summary>

**Catatan:** Long exact sequence dibangun dengan lift cycles dan boundary, bukan nama snake lemma saja.

**Fokus Bab:** Connecting homomorphism pada kompleks
**Capaian Bab:** Pembaca mampu membangun δ:H_i(C)→H_(i−1)(A) dari lift di B. Pembaca mampu membuktikan mengganti b oleh b+j(x) mengubah a dengan boundary dx. Pembaca mampu membuktikan mengganti c oleh c+dy tidak mengubah connecting class. Pembaca mampu membuktikan kernel H(B)→H(C) sama image H(A). Pembaca mampu membuktikan ker δ=im H(B) dan ker H(A→B)=im δ. Pembaca mampu merangkai map …→H_i(B)→H_i(C)→H_(i−1)(A)→….
**Batas Bab:** 0→A_•→B_•→C_•→0 degreewise short exact.

<details>
<summary><strong>A. Mengangkat cycle</strong></summary>

**ID:** B26-15A
**Peran:** inti

**Catatan:** Cycle memberi alasan differential lift jatuh ke A.

**Brief:**
- **Tujuan:** Pembaca mampu membangun δ:H_i(C)→H_(i−1)(A) dari lift di B.
- **Poin bahasan:** • Surjection degreewise; • Diferensial lift; • Kernel image
- **Definisi & notasi:** Untuk cycle c, pilih b di B_i; db punya image0 di C_(i−1), jadi db=j(a) unik.
- **Rumus & prosedur:** Injection j mengidentifikasi a; d a=0 karena j d a=d²b=0.
- **Contoh & latihan:** Tulis diagram square degree i dan i−1.
- **Batas & asumsi:** Bukan mengangkat seluruh chain map, hanya satu unsur.
- **Keterkaitan:** Alat: B26-07A, B26-01D; Pemakai: B26-15B, B26-15E, B26-16E; Orientasi: tidak dinyatakan; Catatan: B26-07A,B26-01D.

</details>

<details>
<summary><strong>B. Bebas pilihan lift</strong></summary>

**ID:** B26-15B
**Peran:** inti

**Catatan:** Perbedaan lift ditelan quotient homology.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan mengganti b oleh b+j(x) mengubah a dengan boundary dx.
- **Poin bahasan:** • Dua lift; • Exact kernel; • Unsur boundary
- **Definisi & notasi:** b'−b=j(x), sehingga a'−a=dx.
- **Rumus & prosedur:** Kelas[a] sama.
- **Contoh & latihan:** Jangan mengklaim a sendiri unik tanpa memperhitungkan pilihan b.
- **Batas & asumsi:** Injeksi j memberi uniqueness a untuk lift tetap.
- **Keterkaitan:** Alat: B26-15A; Pemakai: B26-15C; Orientasi: tidak dinyatakan; Catatan: B26-15A.

</details>

<details>
<summary><strong>C. Bebas wakil cycle</strong></summary>

**ID:** B26-15C
**Peran:** inti

**Catatan:** Boundary di C tidak mengubah kelas connecting.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan mengganti c oleh c+dy tidak mengubah connecting class.
- **Poin bahasan:** • Lift y; • Koreksi b; • Square zero
- **Definisi & notasi:** Pilih lift z dari y dan gunakan b+dz sebagai lift baru; d(b+dz)=db.
- **Rumus & prosedur:** Gabungkan dengan B untuk arbitrary lift.
- **Contoh & latihan:** Periksa linearitas dengan memilih lift jumlah sebagai jumlah lift.
- **Batas & asumsi:** Tidak memakai naturality tanpa memeriksa map diagram.
- **Keterkaitan:** Alat: B26-15B; Pemakai: B26-15D; Orientasi: tidak dinyatakan; Catatan: B26-15B.

</details>

<details>
<summary><strong>D. Exactness di H_i(B)</strong></summary>

**ID:** B26-15D
**Peran:** inti

**Catatan:** Koreksi boundary mengubah cycle menjadi image A.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kernel H(B)→H(C) sama image H(A).
- **Poin bahasan:** • Cycle B; • Boundary image C; • Koreksi lift
- **Definisi & notasi:** Jika cycle b turun dy, angkat y ke z dan b−dz∈im j.
- **Rumus & prosedur:** Preimage a cycle karena j injective; memberi kelas b dari A.
- **Contoh & latihan:** Converse image A turun nol langsung.
- **Batas & asumsi:** Complexes degreewise short exact.
- **Keterkaitan:** Alat: B26-15C, B26-07C; Pemakai: B26-15E, B26-15F; Orientasi: tidak dinyatakan; Catatan: B26-15C,B26-07C.

</details>

<details>
<summary><strong>E. Exactness pada dua posisi lain</strong></summary>

**ID:** B26-15E
**Peran:** inti

**Catatan:** Dua koreksi lift menghasilkan exactness lengkap.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ker δ=im H(B) dan ker H(A→B)=im δ.
- **Poin bahasan:** • Connecting nol; • Koreksi lift; • Boundary dalam B
- **Definisi & notasi:** Jika a=dx untuk δ[c], kurangi lift b dengan j(x) agar cycle. Jika j(a)=db, image b di C cycle dan δ[image b]=[a].
- **Rumus & prosedur:** Tuliskan converse masing-masing dengan d²=0.
- **Contoh & latihan:** Kedua formula menutup tiga posisi berulang.
- **Batas & asumsi:** Tidak menyimpulkan tanpa memeriksa dua converse.
- **Keterkaitan:** Alat: B26-15A, B26-15D; Pemakai: B26-15F; Orientasi: tidak dinyatakan; Catatan: B26-15A,B26-15D.

</details>

<details>
<summary><strong>F. Long exact sequence dan versi cochain</strong></summary>

**ID:** B26-15F
**Peran:** inti

**Catatan:** Arah connecting mengikuti grading, bukan mnemonic nama functor.

**Brief:**
- **Tujuan:** Pembaca mampu merangkai map …→H_i(B)→H_i(C)→H_(i−1)(A)→….
- **Poin bahasan:** • Tiga exactness; • Degree shift; • Cochain naik
- **Definisi & notasi:** Pada cochain connecting H^i(C)→H^(i+1)(A).
- **Rumus & prosedur:** Gunakan D/E lalu ulang tiap i; cochain proof sama dengan indeks naik.
- **Contoh & latihan:** Tandai connecting menaikkan degree Ext tetapi menurunkan degree Tor.
- **Batas & asumsi:** Naturality dari commutative lifts dapat dibuktikan dengan memilih lift compatible; tidak memakai spectral sequence.
- **Keterkaitan:** Alat: B26-15D, B26-15E, B26-06E; Pemakai: B26-16C, B26-16D, B26-17D, B26-17E, B26-19F; Orientasi: tidak dinyatakan; Catatan: B26-15D,B26-15E,B26-06E.

</details>

</details>

<details>
<summary><strong>Bab 16: Long exact sequences pada argumen kedua</strong></summary>

**Catatan:** Free terms membuat short exact degreewise setelah tensor atau Hom.

**Fokus Bab:** Long exact sequences pada argumen kedua
**Capaian Bab:** Pembaca mampu membuktikan F⊗− menjaga short exact bila F free. Pembaca mampu membuktikan Hom(F,−) menjaga short exact bila F free. Pembaca mampu membangun …→Tor_i(M,N'')→Tor_(i−1)(M,N')→…. Pembaca mampu membangun0→Hom(M,N')→Hom(M,N)→Hom(M,N'')→Ext1(M,N')→…. Pembaca mampu memverifikasi connecting pada contoh integer dengan lift element.
**Batas Bab:** M fixed;0→N'→N→N''→0 short exact.

<details>
<summary><strong>A. Free tensor exact</strong></summary>

**ID:** B26-16A
**Peran:** inti

**Catatan:** Freeness membuat operasi coordinatewise.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan F⊗− menjaga short exact bila F free.
- **Poin bahasan:** • Direct sum copies; • Finite support; • Lift koordinat
- **Definisi & notasi:** F=R^(S) memberi F⊗N≅N^(S).
- **Rumus & prosedur:** Kernels dan images diperiksa coordinatewise; lift finite support memakai finite pilihan.
- **Contoh & latihan:** F=R² memberi dua salinan sequence.
- **Batas & asumsi:** Tidak memakai tensor arbitrary exact sebagai hipotesis.
- **Keterkaitan:** Alat: B26-04D, B26-01D; Pemakai: B26-16C, B26-18C; Orientasi: tidak dinyatakan; Catatan: B26-04D,B26-01D.

</details>

<details>
<summary><strong>B. Free Hom exact</strong></summary>

**ID:** B26-16B
**Peran:** inti

**Catatan:** Surjectivity Hom free bergantung lift basis.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Hom(F,−) menjaga short exact bila F free.
- **Poin bahasan:** • Product coordinates; • Left exact; • Lift basis
- **Definisi & notasi:** Onto Hom(F,N)→Hom(F,N'') diperoleh memilih lift tiap nilai basis.
- **Rumus & prosedur:** Pakai9C dan3C; Hom(F,N)≅N^S dengan product untuk arbitrary S.
- **Contoh & latihan:** F=R memberi sequence asal.
- **Batas & asumsi:** Aksioma pilihan untuk arbitrary basis dinyatakan; jangan tukar product dan sum.
- **Keterkaitan:** Alat: B26-09C, B26-03C; Pemakai: B26-16D; Orientasi: tidak dinyatakan; Catatan: B26-09C,B26-03C.

</details>

<details>
<summary><strong>C. Long exact Tor pada target</strong></summary>

**ID:** B26-16C
**Peran:** inti

**Catatan:** Kegagalan injection diukur image connecting Tor1.

**Brief:**
- **Tujuan:** Pembaca mampu membangun …→Tor_i(M,N'')→Tor_(i−1)(M,N')→….
- **Poin bahasan:** • Resolusi M; • Tensor degreewise; • Connecting homomorphism
- **Definisi & notasi:** 0→F⊗N'→F⊗N→F⊗N''→0 short exact complexes dari A.
- **Rumus & prosedur:** Terapkan15F dan identify H0 dengan tensor11B.
- **Contoh & latihan:** Tail Tor1(M,N'')→M⊗N'→M⊗N→M⊗N''→0.
- **Batas & asumsi:** Tidak menulis0 di depan tail tanpa alasan.
- **Keterkaitan:** Alat: B26-16A, B26-15F, B26-11B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-16A,B26-15F,B26-11B.

</details>

<details>
<summary><strong>D. Long exact Ext pada target</strong></summary>

**ID:** B26-16D
**Peran:** inti

**Catatan:** Covariance kedua tampak pada entire sequence.

**Brief:**
- **Tujuan:** Pembaca mampu membangun0→Hom(M,N')→Hom(M,N)→Hom(M,N'')→Ext1(M,N')→….
- **Poin bahasan:** • Resolusi M; • Hom degreewise; • Cochain connecting
- **Definisi & notasi:** Gunakan B untuk short exact cochain Hom(F,−).
- **Rumus & prosedur:** Apply15F versi cochain;identify Ext0 dengan13C.
- **Contoh & latihan:** Untuk M=Z2 dan target sequence×2 integer, connecting Hom(Z2,Z2)→Ext1(Z2,Z) iso.
- **Batas & asumsi:** Tidak membalik target arrows.
- **Keterkaitan:** Alat: B26-16B, B26-15F, B26-13C; Pemakai: B26-16E; Orientasi: tidak dinyatakan; Catatan: B26-16B,B26-15F,B26-13C.

</details>

<details>
<summary><strong>E. Menghitung connecting cyclic</strong></summary>

**ID:** B26-16E
**Peran:** uji

**Catatan:** Lift konkret mengikat formula abstrak ke kelas.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi connecting pada contoh integer dengan lift element.
- **Poin bahasan:** • Resolusi×2; • Pengangkatan nilai1; • Differential kali2; • Divide inclusion
- **Definisi & notasi:** Pada target0→Z --2→Z→Z2→0 dan M=Z2, δ([1])=[1] pada Ext1(Z2,Z)=Z2.
- **Rumus & prosedur:** Lift map F0→Z bernilai1; precompose×2 bernilai2; inverse inclusion×2 memberi1.
- **Contoh & latihan:** Membuktikan nonzero connecting, bukan hanya menghitung ukuran.
- **Batas & asumsi:** Tipe inclusion×2 menentukan identifikasi; bukan pembagian bebas ring umum.
- **Keterkaitan:** Alat: B26-16D, B26-14A, B26-15A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-16D,B26-14A,B26-15A.

</details>

</details>

<details>
<summary><strong>Bab 17: Argumen pertama dan horseshoe</strong></summary>

**Catatan:** Resolusi compatible dibangun agar long exact sequences pertama mempunyai alasan.

**Fokus Bab:** Argumen pertama dan horseshoe
**Capaian Bab:** Pembaca mampu membangun F0=F0'⊕F0''→M dari cover ujung. Pembaca mampu membuktikan0→K'→K→K''→0 pada diagram cover compatible. Pembaca mampu mengulang cover kernels sehingga F_i=F_i'⊕F_i'' menjadi resolusi M. Pembaca mampu menurunkan sequence0→Hom(M'',N)→Hom(M,N)→Hom(M',N)→Ext1(M'',N)→…. Pembaca mampu menurunkan …→Tor1(M'',N)→M'⊗N→M⊗N→M''⊗N→0.
**Batas Bab:** 0→M'→M→M''→0 short exact; free resolutions memakai pilihan9C.

<details>
<summary><strong>A. Memilih free cover compatible</strong></summary>

**ID:** B26-17A
**Peran:** inti

**Catatan:** Cover free split meski extension modul tidak split.

**Brief:**
- **Tujuan:** Pembaca mampu membangun F0=F0'⊕F0''→M dari cover ujung.
- **Poin bahasan:** • Lift basis quotient; • Cover submodul; • Surjektivitas peta
- **Definisi & notasi:** Lift F0''→M'' ke M, gabung dengan F0'→M'→M.
- **Rumus & prosedur:** Surjectivity: kurangi lift quotient, sisa di M'.
- **Contoh & latihan:** Diagram tiga augmentations commute.
- **Batas & asumsi:** Jangan mengasumsikan sequence asal split.
- **Keterkaitan:** Alat: B26-09C, B26-02B, B26-01D; Pemakai: B26-17B; Orientasi: tidak dinyatakan; Catatan: B26-09C,B26-02B,B26-01D.

</details>

<details>
<summary><strong>B. Kernel covers short exact</strong></summary>

**ID:** B26-17B
**Peran:** inti

**Catatan:** Koreksi komponen pertama membuka induction.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan0→K'→K→K''→0 pada diagram cover compatible.
- **Poin bahasan:** • Kernel quotient; • Koreksi lift; • Surjektivitas peta
- **Definisi & notasi:** K'=kerF0'→M',K=kerF0→M,K''=kerF0''→M''.
- **Rumus & prosedur:** Untuk x''∈K'', image lift di M berada M'; kurangi image x' dari cover F0' agar pasangan masuk K. Kernel projection K→K'' tepat K'.
- **Contoh & latihan:** Ini proof elementer kernel sequence, bukan sekadar menyebut snake lemma.
- **Batas & asumsi:** R arbitrary commutative; covers onto.
- **Keterkaitan:** Alat: B26-17A, B26-01D; Pemakai: B26-17C; Orientasi: tidak dinyatakan; Catatan: B26-17A,B26-01D.

</details>

<details>
<summary><strong>C. Horseshoe degreewise</strong></summary>

**ID:** B26-17C
**Peran:** inti

**Catatan:** Split degreewise bukan split sebagai complexes.

**Brief:**
- **Tujuan:** Pembaca mampu mengulang cover kernels sehingga F_i=F_i'⊕F_i'' menjadi resolusi M.
- **Poin bahasan:** • Iterasi kernel; • Compatible differential; • Split degreewise
- **Definisi & notasi:** B memberi short exact kernels untuk langkah berikutnya.
- **Rumus & prosedur:** Pilih covers kernel endpoints, gabung lift; differential melalui kernel inclusion; commute dan exact by construction.
- **Contoh & latihan:** 0→F'→F→F''→0 split tiap degree.
- **Batas & asumsi:** Tidak menegaskan differential block diagonal; ada off-diagonal koreksi.
- **Keterkaitan:** Alat: B26-17B, B26-09B; Pemakai: B26-17D, B26-17E; Orientasi: tidak dinyatakan; Catatan: B26-17B,B26-09B.

</details>

<details>
<summary><strong>D. Ext long exact pertama</strong></summary>

**ID:** B26-17D
**Peran:** inti

**Catatan:** Horseshoe mendukung exactness di variabel yang dibalik.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan sequence0→Hom(M'',N)→Hom(M,N)→Hom(M',N)→Ext1(M'',N)→….
- **Poin bahasan:** • Hom reversal; • Split terms; • Cochain LES
- **Definisi & notasi:** Degreewise split F'→F→F'' memberi0→Hom(F'',N)→Hom(F,N)→Hom(F',N)→0.
- **Rumus & prosedur:** Apply15F dan13C; connecting dari M' menuju degree berikutnya M''.
- **Contoh & latihan:** Periksa arah berbeda dari target sequence16D.
- **Batas & asumsi:** Tidak memakai incorrect direction sumber.
- **Keterkaitan:** Alat: B26-17C, B26-15F, B26-13D, B26-13C; Pemakai: B26-18E; Orientasi: tidak dinyatakan; Catatan: B26-17C,B26-15F,B26-13D,B26-13C.

</details>

<details>
<summary><strong>E. Tor long exact pertama</strong></summary>

**ID:** B26-17E
**Peran:** inti

**Catatan:** Split resolusi terms cukup, bukan tensor flat arbitrary.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan …→Tor1(M'',N)→M'⊗N→M⊗N→M''⊗N→0.
- **Poin bahasan:** • Split terms tensor; • Homological LES; • Degree nol
- **Definisi & notasi:** Degreewise split F sequence tetap short exact setelah tensor N.
- **Rumus & prosedur:** Apply15F dan11B.
- **Contoh & latihan:** M'=Z,M=Z map×2,M''=Z2,N=Z2 memberi connecting iso Z2→Z2.
- **Batas & asumsi:** Tidak perlu membuktikan balancedness Tor untuk sequence ini.
- **Keterkaitan:** Alat: B26-17C, B26-15F, B26-11B; Pemakai: B26-18D; Orientasi: tidak dinyatakan; Catatan: B26-17C,B26-15F,B26-11B.

</details>

</details>

<details>
<summary><strong>Bab 18: Flat dan projective dalam batas pengantar</strong></summary>

**Catatan:** Dua properti menjelaskan exactness yang telah diuji, bukan klasifikasi seluruh modul.

**Fokus Bab:** Flat dan projective dalam batas pengantar
**Capaian Bab:** Pembaca mampu mendefinisikan P projective bila map P→N lift melalui setiap surjection E→N. Pembaca mampu membuktikan projective P menjadi summand free dan converse. Pembaca mampu mendefinisikan T flat bila−⊗T menjaga injections. Pembaca mampu membuktikan Tor1(M,T)=0 untuk semua M iff T flat. Pembaca mampu membuktikan P projective iff Ext1(P,N)=0 untuk semua N.
**Batas Bab:** R commutative ber-1; definisi melalui map lifting/tensor.

<details>
<summary><strong>A. Projective melalui lifting</strong></summary>

**ID:** B26-18A
**Peran:** fondasi

**Catatan:** Projective bukan sinonim finite free.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan P projective bila map P→N lift melalui setiap surjection E→N.
- **Poin bahasan:** • Semua surjections; • Lift map; • Lingkup kuantor
- **Definisi & notasi:** Lifting property meminta map linear g:P→E dengan pg=f.
- **Rumus & prosedur:** Bedakan dari lift satu map saja.
- **Contoh & latihan:** Free modules projective oleh9C.
- **Batas & asumsi:** Aksioma pilihan tetap latar untuk free infinite.
- **Keterkaitan:** Alat: B26-09C; Pemakai: B26-18B; Orientasi: tidak dinyatakan; Catatan: B26-09C.

</details>

<details>
<summary><strong>B. Projective iff direct summand free</strong></summary>

**ID:** B26-18B
**Peran:** inti

**Catatan:** Summand mewarisi lifting.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan projective P menjadi summand free dan converse.
- **Poin bahasan:** • Free cover; • Peta section; • Peta retraksi
- **Definisi & notasi:** Free cover F→P split oleh lifting id_P, jadi F≅ker⊕P.
- **Rumus & prosedur:** Converse: extend map P→N ke F via projection, lift F, restrict ke P.
- **Contoh & latihan:** Ideal direct summand ring memberi contoh, tanpa classification baru.
- **Batas & asumsi:** Free cover umum dari B23-12E; tidak semua submodul free projective.
- **Keterkaitan:** Alat: B26-18A, B26-02B, B23-12E; Pemakai: B26-18E; Orientasi: tidak dinyatakan; Catatan: B26-18A,B26-02B; B23-12E.

</details>

<details>
<summary><strong>C. Flat melalui tensor exact</strong></summary>

**ID:** B26-18C
**Peran:** fondasi

**Catatan:** Flatness mengisi bagian kiri yang hilang.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan T flat bila−⊗T menjaga injections.
- **Poin bahasan:** • Right exactness; • Injection preservation; • Full short exact
- **Definisi & notasi:** Karena5C, menjaga injections ekuivalen menjaga short exact sequences.
- **Rumus & prosedur:** Uji free T melalui coordinate formula dan commutativity tensor flip m⊗n↦n⊗m.
- **Contoh & latihan:** Z2 tidak flat atas Z dari5D.
- **Batas & asumsi:** Flip dibuktikan langsung via universal property; tidak menyatakan Tor balanced theorem.
- **Keterkaitan:** Alat: B26-05C, B26-05D, B26-04C, B26-16A; Pemakai: B26-18D, B26-19E; Orientasi: tidak dinyatakan; Catatan: B26-05C,B26-05D,B26-04C,B26-16A.

</details>

<details>
<summary><strong>D. Flat criterion via Tor1</strong></summary>

**ID:** B26-18D
**Peran:** inti

**Catatan:** Criterion adalah universal, bukan satu hitungan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan Tor1(M,T)=0 untuk semua M iff T flat.
- **Poin bahasan:** • LES pertama; • Free cover; • Kernel injection
- **Definisi & notasi:** Jika semua Tor1 nol,17E menjaga setiap injection. Jika flat, tensor resolusi M tetap exact pada positive degrees sehingga Tor1 nol.
- **Rumus & prosedur:** Uraikan resolusi sebagai short exact kernels; flat menjaga setiap satuannya.
- **Contoh & latihan:** Z2 gagal criterion melalui Tor1(Z2,Z2)=Z2.
- **Batas & asumsi:** Kuantor semua M wajib; satu pasangan Tor1 nol tidak cukup.
- **Keterkaitan:** Alat: B26-17E, B26-11A, B26-18C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-17E,B26-11A,B26-18C.

</details>

<details>
<summary><strong>E. Projective dan vanishing Ext1</strong></summary>

**ID:** B26-18E
**Peran:** inti

**Catatan:** Universal Ext1 vanishing menguji splitting semua extensions.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan P projective iff Ext1(P,N)=0 untuk semua N.
- **Poin bahasan:** • Hom exact; • Resolusi bebas; • Obstruction connecting
- **Definisi & notasi:** Projective memberi short exact kernels split dalam resolusi yang mulai free cover→P; gunakan Hom atau resolusi projective summand free untuk vanishing. Arah balik:18B dan long exact pertama untuk0→K→F→P→0 memberi surjection Hom(F,K)→Hom(K,K) jika Ext1(P,K)=0; lift id_K memberi retraction.
- **Rumus & prosedur:** Untuk arah maju, free cover split; K projective sebagai summand free, ulang sehingga Hom-resolusi split exact.
- **Contoh & latihan:** Z2 bukan projective karena Ext1(Z2,Z)=Z2.
- **Batas & asumsi:** Kuantor semua N; tidak cukup satu Ext1 nol. Tidak memakai klasifikasi extensions sebagai bekal.
- **Keterkaitan:** Alat: B26-18B, B26-17D, B26-02C, B26-14A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-18B,B26-17D,B26-02C,B26-14A.

</details>

</details>

<details>
<summary><strong>Bab 19: Audit hitungan dan batas homologi modul</strong></summary>

**Catatan:** Tugas akhir meminta resolusi, convention, quotient dan arah map terpisah.

**Fokus Bab:** Audit hitungan dan batas homologi modul
**Capaian Bab:** Pembaca mampu menghasilkan Tor0,Tor1,Ext0,Ext1 dengan model masing-masing. Pembaca mampu membedakan Tor dan Ext melalui target torsion-free. Pembaca mampu membandingkan positive Tor dan Ext yang tidak berhenti. Pembaca mampu memeriksa f:M→M' dan g:N→N' memberi Tor searah dan Ext pertama terbalik. Pembaca mampu menghubungkan B25-11E dengan short exact sequence. Pembaca mampu membedakan proof invariansi, hitungan resolusi dan interpretasi extension.
**Batas Bab:** Tidak membuka derived categories, spectral sequences atau homologi ruang.

<details>
<summary><strong>A. Pasangan m=6,n=4</strong></summary>

**ID:** B26-19A
**Peran:** uji

**Catatan:** Nilai sama tidak menyamakan fungsi empat invariant.

**Brief:**
- **Tujuan:** Pembaca mampu menghasilkan Tor0,Tor1,Ext0,Ext1 dengan model masing-masing.
- **Poin bahasan:** • Dua kernels; • Dua cokernels; • Identifikasi modul
- **Definisi & notasi:** Tor0=Z4/6Z4, Tor1=ker×6; Ext0=ker×6,Ext1=Z4/6Z4.
- **Rumus & prosedur:** Model kernel{0,2}; quotient dua cosets. Semuanya berjenis Z2 tetapi konstruksi berbeda.
- **Contoh & latihan:** Tuliskan isomorfisme Z2→kernel [a]↦[2a].
- **Batas & asumsi:** Isomorphisms harus diberi formula; equality sets tidak sah.
- **Keterkaitan:** Alat: B26-12C, B26-14B, B26-13C, B26-11B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-12C,B26-14B,B26-13C,B26-11B.

</details>

<details>
<summary><strong>B. Pasangan m=2,N=Z</strong></summary>

**ID:** B26-19B
**Peran:** uji

**Catatan:** Contoh menguji definisi, bukan klasifikasi semua modul.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan Tor dan Ext melalui target torsion-free.
- **Poin bahasan:** • Kernel sama nol; • Cokernel isomorfik Z2; • Degree tinggi
- **Definisi & notasi:** Tor1(Z2,Z)=0,Ext1(Z2,Z)=Z2.
- **Rumus & prosedur:** Jelaskan mengapa ini membantah rumus Tor1=cokernel.
- **Contoh & latihan:** Higher keduanya nol untuk cyclic integer.
- **Batas & asumsi:** Tidak menyimpulkan target torsion-free selalu flat pada semua ring.
- **Keterkaitan:** Alat: B26-12B, B26-14A, B26-12D, B26-14C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-12B,B26-14A,B26-12D,B26-14C.

</details>

<details>
<summary><strong>C. Periodic law dual numbers</strong></summary>

**ID:** B26-19C
**Peran:** uji

**Catatan:** Counterexample menolak generalisasi resolusi panjang1.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan positive Tor dan Ext yang tidak berhenti.
- **Poin bahasan:** • Resolusi infinite; • Tensor nol; • Hom nol
- **Definisi & notasi:** Tor_i^R(k,k)=Ext_R^i(k,k)=k untuk semua i≥0.
- **Rumus & prosedur:** Rujuk proof9E,12E,14E; tidak ulang seluruh resolusi.
- **Contoh & latihan:** Satu matrix[ε] tiap degree memberi data ringkas.
- **Batas & asumsi:** Tidak menyebut semua modules atas ring ini periodic tanpa proof.
- **Keterkaitan:** Alat: B26-09E, B26-12E, B26-14E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-09E,B26-12E,B26-14E.

</details>

<details>
<summary><strong>D. Panah pada diagram functor</strong></summary>

**ID:** B26-19D
**Peran:** uji

**Catatan:** Arah bukan pilihan kosmetik.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa f:M→M' dan g:N→N' memberi Tor searah dan Ext pertama terbalik.
- **Poin bahasan:** • Type first; • Type second; • Pelestarian komposisi
- **Definisi & notasi:** Tor_i(f,g):Tor_i(M,N)→Tor_i(M',N'); Ext punya map Ext(M',N)→Ext(M,N') lewat dua slot.
- **Rumus & prosedur:** Susun precomposition lalu postcomposition dan cek commute pada representative cochains.
- **Contoh & latihan:** Tandai mengapa tidak ada panah Ext(M,N)→Ext(M',N') dari f,g saja.
- **Batas & asumsi:** Tidak membangun bifunctor notation kategori lanjut.
- **Keterkaitan:** Alat: B26-11C, B26-11D, B26-13D, B26-13E; Pemakai: B26-19F; Orientasi: tidak dinyatakan; Catatan: B26-11C,B26-11D,B26-13D,B26-13E.

</details>

<details>
<summary><strong>E. Uji localized exactness</strong></summary>

**ID:** B26-19E
**Peran:** inti

**Catatan:** Bekal localization diberi nama exactness di buku pemiliknya.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan B25-11E dengan short exact sequence.
- **Poin bahasan:** • Kernel preservation; • Image preservation; • Two endpoints
- **Definisi & notasi:** Localization menjaga injection dan surjection melalui witness, maka exact functor.
- **Rumus & prosedur:** Gunakan proof Buku25, bukan membangunnya ulang; hubungkan sifat flat melalui localization tensor model hanya sebagai orientasi bila belum dibuktikan.
- **Contoh & latihan:** Sequence×2 integer localized pada pangkat2 menjadi split iso di dua term awal dan quotient0.
- **Batas & asumsi:** Tidak memakai formula S⁻¹M≅S⁻¹R⊗M tanpa certificate universal property; formula itu latihan opsional, bukan alat.
- **Keterkaitan:** Alat: B25-11B, B25-11C, B25-11E, B26-01D, B26-18C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B25-11B,B25-11C,B25-11E; B26-01D,B26-18C.

</details>

<details>
<summary><strong>F. Sertifikat akhir homologi algebraic</strong></summary>

**ID:** B26-19F
**Peran:** uji

**Catatan:** Nama invariant memerlukan certificate, bukan angka saja.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan proof invariansi, hitungan resolusi dan interpretasi extension.
- **Poin bahasan:** • Resolusi sah; • Lift comparison; • Unsur boundary; • Batas cakupan
- **Definisi & notasi:** Setiap jawaban Tor/Ext menyebut ring, dua modul, resolusi, degree, kernel dan image.
- **Rumus & prosedur:** Minta satu nonsplit sequence, satu chain homotopy dan satu induced map dengan arah benar.
- **Contoh & latihan:** Gunakan contoh19A–D tanpa homologi ruang.
- **Batas & asumsi:** Topologi pemilik homologi ruang; geometry Buku27 tidak diasumsikan untuk proof homologi modul.
- **Keterkaitan:** Alat: B26-10E, B26-15F, B26-19D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B26-10E,B26-15F,B26-19D.

</details>

</details>

</details>

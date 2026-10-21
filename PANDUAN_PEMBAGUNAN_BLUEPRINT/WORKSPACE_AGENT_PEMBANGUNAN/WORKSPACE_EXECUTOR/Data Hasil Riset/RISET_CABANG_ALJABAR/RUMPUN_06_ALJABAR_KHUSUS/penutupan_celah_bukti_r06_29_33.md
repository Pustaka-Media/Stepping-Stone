# Argumen pembangunan dan celah bukti Buku29–33

## 1. Provenance dan status

Mandat Operator “Selesaikan pembangunan Blueprint semua Buku di Rumpun 06.” Baseline566f37591e9c1fab7e333119f3db7fc337e51127:28 sudah dibangun,29–33 masih skeleton. Buku28 beserta seluruh hasil historis tidak ditulis ulang. Flag izin_membangun=false dan PERLU VERIFIKASI dalam bekal lama adalah fase riset,bukan penolakan mandat baru atau klaim bukti baru sudah ada pada fase lama.

Ledger sumber pembangunan membedakan pembacaan aktual Stacks,Judson,docstrings Sage/GAP dan formalisasi mathlib dengan proof lokal di bawah. Sumber diambil melalui API GitHub pada commit immutable dan hash diverifikasi. Platform bukan alasan kredibilitas. Tujuh file riset diambil ulang,tiga file mathlib baru dibaca selektif; imports/helper Lean tidak dianggap telah dibaca atau dijalankan. Tidak menjalankan Sage,GAP,Lean atau web search umum. Bukti berikut adalah argumen Executor untuk diaudit,bukan keputusan Auditor atau pengganti naskah buku.

## 2. Tensor,dual dan exterior — Buku29

### 2.1 Universal property dan basis

Konstruksi Stacks memakai free vector space atas V×W modulo span empat relasi bilinear. Map bilinear b memperluas unik ke free space dan relasi masuk kernel sehingga turun ke quotient. Pure tensors generate sehingga faktor linear unik. Untuk dua pasangan universal,(T,τ),(T′,τ′),ambil j:T→T′,j′:T′→T dengan jτ=τ′ dan j′τ′=τ. Maka j′jτ=τ dan jj′τ′=τ′; uniqueness memberi j′j=idT,jj′=idT′. Kalimat komposisi pada proof sumber yang domainnya tertukar tidak disalin.

Jika ei,fj basis,ekspansi bilinear memberi spanning ei⊗fj. Map bilinear εi(v)ηj(w) turun menjadi functional yang membaca coefficient ij; setiap linear relation memaksa seluruh coefficients nol. Inilah independence dan dimensi mn,termasuk ruang nol. Map f⊗g well-defined karena formula target bilinear. Flip,reassociation,unit dan distributivity direct sum punya inverse eksplisit pada generators; pernyataan Stacks flip/multilinear yang proof-nya Omitted dilengkapi lokal,bukan dilaporkan sebagai proof sumber.

V*⊗W→Hom(V,W),φ⊗w↦(v↦φ(v)w),memiliki inverse A↦Σi εi⊗Aei untuk V finite-dimensional. Dua compositions identity dibuktikan via dual basis. Tanpa finite V,setiap tensor sum finite menghasilkan finite-rank map; identity pada infinite-dimensional V tidak tercapai. Tensor dua faktor diidentifikasi matrix coefficients; pure nonzero rank1. Rank sum≤jumlah pure terms memberi lower bound,rank factorization C=AB memberi upper bound. Equality rank ini tidak diklaim untuk order≥3. Bilinear form memakai dual di kedua slot dan matrix berubah PᵀBP,bukan similarity umum.

### 2.2 Symmetric dan alternating

Tensor algebra direct sum graded mempunyai multiplication concatenation. Map linear V→A memperluas ke word products; uniqueness karena V generates. S(V) quotient commutators teridentifikasi polynomial algebra melalui dua maps generators yang inverse; monomials memberi basis Sr dengan dim binomial(n+r−1,r) untuk n≥1,r≥0. Jika V=0,grade0=k dan grade positive nol. Symmetrizer memakai1/r! hanya bila invertible; konstruksi quotient tidak membutuhkannya.

Alternating berarti nol bila dua slots sama. Expand pada dua slots u+v memberi swap sign tanpa membagi2. Di F2,b(x,y)=xy memenuhi skew tetapi b(1,1)=1 sehingga bukan alternating. Exterior algebra quotient oleh semua v²; cross relation uv+vu=0 datang dari(u+v)²−u²−v². Menghapus repeated index dan sorting memberi spanning wedges berindex meningkat,tetapi belum independence.

Bukti lokal independence: buat vector space A dengan basis uI untuk semua subsets index. Tetapkan uIuJ=0 bila overlap; selain itu(−1)^inv(I,J)u_(I∪J),dengan inv pasangan i∈I,j∈J,i>j. Ketika tiga subsets disjoint,inversion totals grouping sama; jika overlap,kedua grouping nol. Jadi A associative unital. Untuk v=Σai u{i},v²=0: diagonal zero,cross pairs cancel,juga char2. Map T(V)→A membunuh ideal square dan turun Λ(V)→A,mengirim wedges meningkat ke distinct basis uI. Independence mengikuti. Maka dim ΛrV=binomial(n,r),total2ⁿ dan grade r>n nol. Ini tambahan lokal,docstring Sage hanya menyatakan basis.

Top wedge line memberi determinant lewat signed expansion; functor composition memberi multiplicativity. Rank via Λr memakai basis image rank s:nonzero iff1≤r≤s. Pairing exterior dual determinant bernilai delta pada dual wedge bases sehingga perfect finite-dimensional. Formula contraction menghapus satu slot dengan sign(−1)^(j−1); repeated-slot terms cancel sehingga well-defined. Dua removal orders memberi opposite signs,membuktikan anticommutation dan iφ²=0 juga char2. Tidak membangun differential forms,metric atau physics tensor.

## 3. Lie algebra dan representasi dasar — Buku30

### 3.1 Jacobi,ideal dan derivasi

Untuk associative A,[x,y]=xy−yx. Bilinear dan diagonal zero langsung; Jacobi cyclic expansion adalah

`xyz−xzy−yzx+zyx + yzx−yxz−zxy+xzy + zxy−zyx−xyz+yxz = 0`.

Cancellation formal membuktikan semua substitutions dalam associative algebra,tidak hanya matrices sampled. Definisi alternating dan Leibniz/Jacobi dibandingkan dengan mathlib Basic; imported lemmas tidak dianggap telah diverifikasi. Jacobi memberi closure ideal[L,L],centralizer subalgebra dan ad_x derivation. Quotient bracket bebas wakil karena residual[i,y]+[x,j]+[i,j]∈I. Kernel/image dan first iso memakai linear map plus bracket compatibility. Kernel ad=Z(L);[ad_x,ad_y]=ad_[x,y] dari Jacobi. Expand DE[x,y]−ED[x,y] untuk melihat Der(L) closed commutator;[D,ad_x]=ad_(Dx),jadi inner derivations ideal. Pada abelian nonzero L,semua End(L) derivations sementara ad=0,sehingga tidak semua derivasi inner.

Derived terms ideals menurun. Jika I dan L/I solvable,satu derived term L berada I; iterasi derived I memberi termination. Lower central γ_(r+1)=[L,γr] berbeda:induksi L^(r)⊆γ_(r+1) memberi nilpotent⇒solvable. Algebra[h,e]=e mempunyai derived ke lalu0,tetapi lower central stabil ke sehingga tidak nilpotent. Heisenberg[x,y]=z central memiliki center/derived kz dan γ3=0. Diagonal derivation Dx=x,Dy=y,Dz=2z memenuhi Leibniz dan bukan inner karena image inner di center.

### 3.2 Contoh klasik dan characteristic

Di sl2(k),k=Q atau C,[h,e]=2e,[h,f]=−2f,[e,f]=h. Center nol. Untuk nonzero ideal I,ad_h stability memberi polynomial projections ke eigenvalues2,−2,0 yang distinct. Pilih nonzero coefficient dari member I,maka salah satu e,f,h berada I. Bracket dengan elemen L menghasilkan dua yang lain,sehingga I=L. Pada char2,h=I central dan proof division2/projections distinct gagal; tidak mengklaim simplicity di sana. h²=I menunjukkan tracezero bukan associative subalgebra char0.

Automorphism Heisenberg membawa center kz ke dirinya. Jika images x,y modulo center memberi A=[[a,b],[c,d]],maka φz=[φx,φy]=det(A)z. Central shifts pz,qz bebas; matrix columns(a,c,p),(b,d,q),(0,0,det A) punya determinant(det A)². Jadi semua formula dengan det A≠0 automorphisms; central shifts memberi kernel nontrivial aksi pada quotient. Ini aljabar matrix,bukan Lie manifold.

### 3.3 Representasi dan ekstensi sentral

Representasi Lie ρ linear ke End(V) dengan commutator; dual memakai−ρ(x)ᵀ,karena transpose membalik product. Tensor action ρV(x)⊗I+I⊗ρW(x) punya cross terms commute,sehingga relasi bracket terjaga; Hom action σxT−Tρx menghasilkan fixed maps intertwiners. Aksi menjaga commutation/square ideals sehingga turun symmetric/exterior powers.

Pada homogeneous polynomials Pm(C²),e=x∂y,f=y∂x,h=x∂x−y∂y memakai formal derivatives monomial. Untuk vi=x^(m−i)y^i,evi=i v_(i−1),fvi=(m−i)v_(i+1),hvi=(m−2i)vi. Substitusi basis memeriksa tiga relasi sl2. Nonzero invariant subspace stabil h,sehingga polynomial projection memilih weight vector; e/f menjangkau seluruh basis karena coefficients interior nonzero char0. Maka Pm irreducible,termasuk m=0 line. Tidak mengklasifikasi semua finite-dimensional irreps atau melakukan integrasi ke group.

Pada L⊕kz,bracket([x,y],ψ(x,y)) alternating bila ψ alternating. Jacobi central component persis cyclic sum ψ([x,y],z)=0. Ganti coordinates T(x,a)=(x,a+λx) memberi hom Lψ→Lψ′ iff ψ′−ψ=λ([x,y]). Pada abelian base semua ψ alternating memenuhi cocycle dan section shift tidak menghapus ψ nonzero; symplectic form k² menghasilkan Heisenberg. Tidak membangun H².

## 4. Maschke,Schur,karakter dan dekomposisi — Buku31

### 4.1 Averaging dan field

Untuk invariant W,ambil ordinary linear retraction P:V→W. Bila∣G∣ invertible,Pbar=ΣρgPρ(g⁻¹)/∣G∣ mempunyai image dalam W dan identity di W,karena setiap conjugate demikian. Reindex hg menunjukkan commute denganρh. Jadi ker Pbar invariant dan V=W⊕ker Pbar. Induksi finite dimension menghasilkan complete reducibility. Mathlib Maschke melakukan conjugation average dalam orientasi g⁻¹πg; jumlah ekuivalen melalui inverse permutation. Statement formal lebih general pada ring/retraction,kita hanya menggunakan field,finite dimension. Tidak mengeksekusi Lean atau mengklaim semua imports dibaca.

Atas F2,C2 generator J=[[1,1],[0,1]] punya J²=I,tetapi fixed vectors hanya ke1. Invariant complement satu dimensi harus fixed karena GL1(F2)={1},mustahil independent dari e1. Jadi modular boundary punya proof,bukan hanya average undefined.

Schur: nonzero intertwiner irreps mempunyai kernel0 dan full image sehingga bijective. Untuk End irrep finite-dimensional atas C,ada eigenvalue λ dan singular T−λI; Schur pertama memaksanya zero. Atas R rotation representation C3 berdimensi2 mempunyai complex-structure commutant bukan scalar real; scalar conclusion tidak digeneralisasi. Decomposed module⊕Vi^mi punya commutant∏M_mi(C),dari zero Hom antar tipe dan satu-dimensional Hom same type.

### 4.2 Hom trace dan completeness tanpa circularity

Aksi Hom adalah g·T=σgTρ(g⁻¹),teridentifikasi V*⊗W. Trace-nya χV(g⁻¹)χW(g). Eigenvalues finite-order matrices roots unity atas C,maka χV(g⁻¹)=conjχV(g). Average operator Hom projector ke HomG(V,W),trace projector=rank karena idempotent eigenvalues0,1. Jadi〈χV,χW〉=dim HomG(V,W). Schur memberi row orthogonality; Maschke plus additivity memberi multiplicity mj=〈χj,χV〉 dan uniqueness equivalence decomposition. Class sum perlu bobot ukuran kelas; norm1 criterion memerlukan actual nonzero representation.

Regular module A=C[G] punya character∣G∣ di identity,0 di tempat lain. Setiap irrep V quotient A melalui a↦av,v≠0,lalu Maschke memberi summand. Jadi finitely many irreps,dan regular multiplicity di=dim Vi melalui Hom character formula. MakaΣdi²=∣G∣. Ini belum mengasumsikan jumlah irreps=jumlah kelas.

End_A(A) adalah right multiplications,sehingga isomorphic A^op. Schur dan regular decomposition memberi End_A(A)≅∏M_di(C). Center mempunyai dimension r,sementara Z(A) memiliki basis sums tiap conjugacy class:centrality iff coefficients konstan per class. Opposite algebra mempunyai center sama. Maka r=jumlah classes. Characters orthonormal sebanyak dimension class functions sehingga basis,dan weighted square matrix menjadi unitary; column orthogonality mengikuti. Ini proof completeness lokal,tidak diklaim seluruhnya terbaca dalam Character.lean yang hanya mencakup definisi/basic identities/Hom formula/orthogonality dengan helper imports.

Untuk central ei=(di/∣G∣)Σχi(g⁻¹)g,class coefficients memberi centrality. Pada Vj,Schur scalar; trace-nya diδij,sehingga scalarδij. Semua irreps ada di regular faithful module,maka ei ej=δij ei danΣei=1 di A. Pada V arbitrary,rankρ(ei)=mi di,bukan multiplicity langsung.

### 4.3 Induksi dasar

Ind W= C[G]⊗_(C[H])W berarti quotient linear symbols dengan gh⊗w=g⊗hw. Left coset representatives t memberi C[G]=⊕t tC[H] sebagai right module,sehingga Ind≅⊕t W dan dimension[G:H]dim W. Left action g well-defined; gt=t′h memberi matrix blocks. Ini konstruksi lokal balanced quotient,bukan teori Tor umum.

Frobenius reciprocity:F↦(w↦F(1⊗w)); balik f↦(g⊗w↦g f(w)). H-equivariance memastikan balanced relation; kedua compositions identity pada spanning generators. Hom-character formula memberi character reciprocity. Transitivity induction map g⊗(k⊗w)↦gk⊗w punya inverse g⊗w↦g⊗(1⊗w),bebas balancing. S3 matrices memakai action ex↦e_gx,basis u=e1−e2,v=e2−e3,kelas(e),(12),(123),sizes(1,3,2). GAP hanya pembanding konvensi rows,bukan sumber proof atau hasil eksekusi tabel.

## 5. Boolean,ideal quotient dan finite atoms — Buku32

### 5.1 Order,complement dan quotient

Boolean asal nontrivial bounded distributive complemented lattice. Order a≤b iff a∧b=a,dual a∨b=b. Jika b,c complements a,maka b=b∧(a∨c)=b∧c dan simetris c=b∧c,sehingga unik. Double complement dan De Morgan terbukti dengan uniqueness setelah memeriksa dua complement equations. Complement anti-isomorphism order,bukan unital hom biasa.

Ideal downward dan finite-join closed. Definisikan a△b=(a∧b′)∨(a′∧b). Decompose menurut b,b′ untuk inequality a△c≤(a△b)∨(b△c),sehingga a~b iff a△b∈I transitive. Untuk compatibility,Boolean expansion memberi(a∧c)△(b∧d)≤(a△b)∨(c△d),dual untuk join; complement difference sama a△b. Maka quotient operasi bebas wakil. Kernel0 hom ideal dan f(a)=f(b) iff a△b∈kernel; first iso mengikuti. I=B memberi singleton quotient,ditandai sebagai degenerasi meskipun asal nontrivial. Pada P(X),I=P(A),projection S↦S\A memberi quotient P(X\A),termasuk A=X singleton.

Aljabar ring a+b=a△b,ab=a∧b dapat diverifikasi pada disjoint regions tiga elements:delapan intersections choice a/a′,b/b′,c/c′ join1 dan pairwise disjoint; restriction ke tiap region adalah bit arithmetic. Ini membuktikan associativity addition dan distributivity tanpa mengasumsikan finite B atau classification finite. Converse ring x²=x:expansion(x+1)² memberi2x=0; expansion(x+y)² lalu memberi xy=yx. Set x∨y=x+y+xy,x′=1+x; identities kembali Boolean. Hom dictionaries langsung dari formulas. Splitting r↦(ar,a′r),inverse sum,transport splitting interval yang telah dibuktikan sebelumnya,bukan theorem baru tanpa bekal.

### 5.2 Atom dan finite classification

Finite B:di bawah b≠0 pilih minimal nonzero p,ia atom. Atoms berbeda meet0. Ambil s join seluruh atoms≤b. Jika s<b,maka b∧s′≠0 karena b=(b∧s)∨(b∧s′). Pilih atom p di bawah residual; p≤b tetapi p∧s=0,kontradiksi p sudah salah satu atom pembentuk s. Maka b=s. Ini mengisi langkah existence atom residual yang tidak dijustifikasi penuh dalam lemma-atoms sumber.

Atom join-prime finite: p≤∨ai membuat p=∨(p∧ai); setiap term0 atau p,sehingga salah satu p≤ai. Untuk atoms berbeda,maka p persis salah satu ai. Map Φ(b)={p:p≤b},inverse S↦∨S,memiliki kedua compositions identity dan menjaga meet/intersection,join/union,complement/relative complement. Di proof Judson classification satu baris mencampur meet dan join; kita memakai semua join pada baris preservasi join. B≅P(AtB),ukuran2ⁿ,n≥1. Tidak memperluas finite classification ke infinite atau mengklaim Stone duality.

Subalgebra P(X) finite mempunyai atoms yang merupakan nonempty disjoint blocks covering X; union blocks semua elements. Hom unital P(X)→P(Y) mengambil singletons X ke partition Y,yaitu fibers fungsi u:Y→X. Maka f=u⁻¹,injective iff u onto,surjective iff u injective. Automorphisms adalah extensions direct permutation atoms; inverse-image description memakai inverse permutation,jadi tidak mencampur arah composition. Finite filters principal,ultrafilter tepat↑atom; tidak memakai ultrafilter lemma infinite. Semua klaim rangkaian dibatasi model ideal two-valued,diagram modulo equality behavior,tidak menjamin hazards/timing atau minimum physical cost.

## 6. Kisi umum dan finite representation — Buku33

### 6.1 Operasi dan congruence

Meet/join ditentukan bounds. Commutativity/idempotence dari uniqueness,associativity karena dua groupings mempunyai bounds sama. Conversely laws lattice memberi order a∧b=a,dan greatest-lower property: x≤a,b⇒x∧(a∧b)=(x∧a)∧b=x; a∧b≤a,b oleh absorption/associativity. Dual gives join. Ini melengkapi exercise greatest-lower sumber.

Congruence adalah equivalence compatible kedua operations,menjamin quotient well-defined. Classes convex: a≤b≤c,aθc⇒b=a∨b θc∨b=c. Convexity sendiri tidak diasumsikan cukup pada arbitrary lattice. Quotient order berasal meet classes,bukan compare arbitrary representatives. First iso via[a]↦fa dengan kernel pair. Hom constant menjaga binary operations tetapi bukan bounded hom nontrivial; zero kernel tidak menjamin injective pada lattice umum,misalnya chain3→chain2 dengan f0=0,fa=f1=1.

M3 mempunyai tiga atoms,semua distinct meet0 join1,complement setiap atom dua. D fails pada(a,b,c). Comparable pair modular M3 hanya cases x=0,z=1 atau x=z,sehingga modular law diperiksa universal. N5:0<a<b<1 dan0<c<1; a∨(c∧b)=a tetapi(a∨c)∧b=b,sehingga nonmodular. Subspaces modular karena u∈(A+B)∩C,A⊆C membuat u=a+b dan b=u−a∈B∩C. Tiga lines Q² memberi nondistributivity. Tidak mengklaim forbidden-sublattice theorem umum telah dibuktikan.

### 6.2 Birkhoff finite lokal

Dalam finite L,setiap x join join-irreducibles≤x via induction lower interval; x=0 empty join. Join-irreducible j punya unique lower cover:join semua proper elements tidak sama j karena finite irreducibility,maka join itu greatest proper element. Converse unique lower cover c memuat semua proper elements di bawahnya,sehingga join dua proper tidak mencapai j.

Jika L distributive,j≤a∨b⇒j=(j∧a)∨(j∧b); irreducible memberi j≤a atau b. Jadi j join-prime. Let J poset irreducibles,Φx={j:j≤x} downset. Meets preserved langsung,joins oleh join-prime. Decomposition x membuktikan injective. Untuk downset D⊆J,ambil x=∨D. Jika j≤x,finite join-prime memberi j≤d untuk suatu d∈D sehingga j∈D. D empty handled j≠0. Jadi Φ onto dan L≅O(J). Chain3 memiliki J chain2 dan tiga downsets,bukan empat subsets. Boolean case J antichain hanya dirujuk ke classification32,tidak diulang sebagai kursus Boolean.

### 6.3 Completeness,closure,adjunction dan fixed point lokal

Semua sups memberi inf S=sup lowerbounds(S); empty subsets menangani endpoints. Complete bukan sekadar bounded. Untuk closure c monotone,extensive,idempotent pada complete L,meet closed family fixed dari c(∧xi)≤xi dan extensivity; join closed adalah c(∨xi),bukan inherited join umumnya. Intersection-closed family termasuk top menghasilkan closure x↦meet closed supersets. Image sama fixed oleh idempotence.

Monotone adjunction f:P→Q,g:Q→P memakai f(x)≤y iff x≤g(y); unit x≤gfx dan counit fgy≤y memberi gf extensive idempotent,fg contractive idempotent. Universal bound criterion membuktikan f preserves joins,g preserves meets; right adjoint unique lewat double inequalities. Ini Galois connection order,bukan field Galois Buku21.

Tarski existence: P={x:f(x)≤x} nonempty karena top,μ=∧P. Untuk semua p∈P,fμ≤fp≤p,jadi fμ≤μ. Monotonicity memberi f(fμ)≤fμ,sehingga fμ∈P dan μ≤fμ. Maka μ fixed,dan setiap fixed∈P memberi μ least fixed. Dual memberi greatest fixed dari supremum postfixed. Finite iteration bottom increasing,finite L forces equality sehingga mencapai least fixed. Tidak mengklaim iterationω cukup untuk arbitrary complete lattice atau membangun transfinite ordinal theory.

## 7. Batas verifikasi

Registry fixture berisi model exact terpilih,bukan semua505 examples atau seluruh proof. Formal associative-word cancellation adalah schema universal untuk komutator; finite matrix/exterior/powerset/lattice models tidak membuktikan seluruh generalisasi. Parser/layout,roundtrip dan anchor hipotesis hanya konsistensi/editorial. Prosa Tujuan/default Catatan/kerangka Rumus sebagian diturunkan dari taskcard; notasi/batas dibagi per Bab. Review ini tidak mengklaim independent prose review semua unit atau pairwise overlap seluruh seri. Auditor tetap memeriksa seluruh505 Brief dan boundary dengan95 Brief Buku28 serta lintas pemilik.

## 8. Tambahan operasional R07 — masih objek audit

Bagian terdahulu adalah bukti lokal historis, bukan klaim temuan R06 ditutup. `cards_r07_operasional_29.txt`–`33.txt` memuat505 records berurutan sesuai ID canonical: notasi lokal,dua langkah operasi,dan asumsi khusus bila berbeda. Generator memeriksa cardinality/alignment dan guard lama tetap berlaku. Sumber tambahan adalah authoring lokal,tidak ada pembacaan sumber baru atau eksekusi Sage/GAP/Lean.

Khusus B29-06E,pilih V=ker(f)⊕C atas field. Restriction f|C punya left inverse pada image yang diperluas linear, sehingga f|C⊗idW injective. Direct-sum tensor decomposition membuat kernel tepat ker(f)⊗W;syarat lexicographic hanya berlaku pada representasi matrix B29-06C,bukan proof kernel.

B30-16C memakai dual Lie x·φ=−φ∘ρx, sehingga φ⊗w dipetakan menjadi σxT−Tρx. B31-05C sebaliknya memakai dual grup g·φ=φ∘ρ(g⁻¹), sehingga identifikasi memberi σgTρ(g⁻¹). Kedua tujuan dan operasi dibedakan secara eksplisit.

Pada M3,three distinct atoms memberi pairwise meet0/join1 dan distributivity failure;N5 memakai chain0<a<b<1 serta atom c yang incomparable a,b. Unit33-14A–C hanya menotasikan M3,14D–E hanya N5,14F membandingkan keduanya. Join-irreducible⇒prime membutuhkan distributivity;finite decomposition saja tidak. Bab18 memisahkan finite lattice,powerset arbitrary,bounded rational counterexample,all-sups criterion dan Z tanpa bounds.

Graf R07 menambah dependensi intraBab dan67 bekal lintasBab dengan alasan di `cards_r07_pemakai_lintas_bab.txt`. Inverse users dibangkitkan dari Alat;bukan edges Orientasi. Periksa necessity/kecukupan setiap edge secara independen. Bab-level calculations di `cards_r07_latihan_bab.txt` melengkapi maksimal tiga contoh pendek per Bab dan tidak berarti semua contoh telah diuji mesin.

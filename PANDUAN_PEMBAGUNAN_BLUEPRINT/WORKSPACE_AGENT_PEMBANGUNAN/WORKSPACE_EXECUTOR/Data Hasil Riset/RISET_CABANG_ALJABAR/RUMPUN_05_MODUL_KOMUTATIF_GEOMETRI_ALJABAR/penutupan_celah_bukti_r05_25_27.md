# Derivasi dan batas proof produksi Buku25–27

## 1. Status dan provenance

Operator secara eksplisit memerintahkan pembangunan Buku25–27 sekarang. Mandat tiga target ini menggantikan batas berhenti dua buku untuk pekerjaan ini saja; tidak diubah menjadi klaim Auditor telah menutup temuan Buku23–24. Baseline sebelum perubahan ialah commit `0cf15a5e7b5f5db8d15fc98b7b12ea681b924940`. Buku23–24 dan700 Blueprint luar scope dilindungi hash;37 alat lama tidak diubah.

Catatan/index riset lama tetap merekam celah sebelum pembangunan. Dokumen ini menjelaskan derivasi lokal yang kini dimasukkan dalam Brief, bukan menulis ulang status pembacaan historis. Sumber aktual dan batasnya ada pada `sumber_pembangunan_r05_25_27.json`. Pembacaan satu karya Stacks tidak disebut triangulasi beberapa buku. Dokumentasi M2 tidak dijalankan.

## 2. Buku25: fraction witness, ideal dan existence terkendali

### 2.1 Konstruksi ring dan universal property

B25-02A–03F mengisi langkah yang diringkas sumber. Untuk transitivitas gunakan t(av−cs)=v(at−bs)+s(bv−ct); witness pertama u dan kedua w menghasilkan witness uwt∈S. Jangan membatalkan t. Penggantian wakil pada penjumlahan menghasilkan cross difference t²(as'−a's), pada product menghasilkan bt(as'−a's); witness lama membunuh keduanya. Hukum ring diwariskan setelah operasi bebas wakil, dengan numerator common denominator untuk associativity/distributivity.

B25-04B mengirim witness melalui f ke target; f(u) unit sehingga boleh dibatalkan. Formula g(a/s)=f(a)f(s)⁻¹ menjadi bebas wakil, dan keunikan mengikuti a/s=(a/1)(s/1)⁻¹. Kernel map asal ialah unsur yang dibunuh suatu s∈S; zero ring terjadi iff0∈S. Contoh Z6→F3 adalah iso hasil localization, bukan embedding ring asal.

### 2.2 Ideal, local ring dan residue

B25-06D: jika r/1=a/t dengan a∈I, witness u memberi utr=ua∈I; sebaliknya sr∈I memberi r/1=sr/s. Jadi contraction extension ialah S-saturation. Prima disjoint S tersaturasi karena sr∈p,s∉p⇒r∈p; prime correspondence diperoleh bersama recovery setiap ideal target dari contraction.

Pada R_p, numerator di luar p mempunyai inverse s/a. Semua ideal proper harus berada dalam pR_p; pR_p proper dan setiap ideal lebih besar memuat unit, sehingga ia maximal unik. Ini existence konstruktif untuk ring lokal itu, bukan peminjaman existence maximal arbitrary. B25-09B memberi iso κ(p)≅Frac(R/p) dengan formula numerator/denominator dan inverse lift residue, tanpa menunggu theorem quotient-localization12B.

### 2.3 Modul dan batas local-global

Scalar localization module adalah (a/s)(m/t)=am/(st), bukan product dua module elements. Snapshot sumber memiliki formula yang menulis dua numerator modul seolah bisa dikalikan; produksi menjaga tipe scalar versus modul. Criterion m/s=0 ialah witness um=0. Bila f(m)/s nol, ganti numerator menjadi um∈ker f dan denominator us, sehingga m/s berada localization kernel. Bersama image formula dan quotient map, ini membuktikan preservation kernel=image sebelum istilah exact functor diberi tempat di Buku26.

B25 Bab13 membatasi existence pada R Noetherian. ACC memberi maximal ideal disjoint S; jika a,b di luar P tetapi ab∈P, dua pembesaran P+(a),P+(b) bertemu S. Product dua witnesses berada sekaligus P dan S, contradiction; jadi P prima. Memakai quotient dan S pangkat f memberi prima pemisah f∉√I. Maximal ideal pemuat ideal proper tersedia melalui ACC pada keluarga proper ideals. Tidak memakai Zorn untuk general non-Noetherian rings.

Akibatnya radical-intersection converse, finite subcover, dan local detection yang dibuktikan di sini diberi syarat Noetherian. Ini pembatasan eksposisi, bukan klaim theorem general salah. Nonzero m terdeteksi pada maximal pemuat Ann(m): witness s di luar maximal yang membunuh m akan masuk Ann(m), contradiction. Equality submodules dan iso maps diuji melalui quotient/kernel/cokernel dengan criterion tersebut. Graph memisahkan preview15E dari proof homeomorphism16D; tidak memakai quasi-compactness untuk membuktikan homeomorphism.

## 3. Buku26: independence Tor/Ext dan long exact sequences

### 3.1 Fondasi tensor dan choice

B26-04A–05E membangun tensor sebagai quotient free module pada pasangan oleh relasi bilinear/scalar. Universal property diturunkan dengan membunuh semua generator relasi. R^(S)⊗N≅N^(S), bukan product infinite. Cokernel tensor ditentukan quotient relations sehingga tensor right exact, tetapi ×2 ditensorZ2 kehilangan injectivity.

Resolusi arbitrary dibangun dari free covers B23-12E dan kernels berulang. General lifting dari basis arbitrary menggunakan **aksioma pilihan sebagai latar yang diterima**, eksplisit pada metadata dan B26-09C. Ini bukan proof AC/Zorn dan bukan mengklaim general lift tersedia dari finite-lift B23-12D saja. Pembaca yang tidak menerima latar tersebut dapat memakai resolusi/lift eksplisit pada contoh integer dan dual numbers; hasil general ditulis dengan latar ini, tidak disimpulkan hanya dari contoh.

### 3.2 Comparison dan homotopy

B26-10A/B mengangkat map degree0 melalui augmentation onto, kemudian inductively mengangkat map F_i ke kernel target differential karena target exact. Untuk dua lift α,β, lift selisih γ0 ke h0; pada degree i, γ_i−h_(i−1)d_F berimage dalam kernel target sehingga dapat diangkat menjadi h_i. Jadi γ=dh+hd. Pada cycle z, γz=d(hz) boundary, sehingga induced homology map sama.

Lift identity antar dua free resolutions memberikan dua chain maps whose composites homotopic identity. Tensor membawa h menjadi h⊗id tanpa membutuhkan flatness. Hom memberi cochain homotopy k^i(φ)=φh_(i−1), membalik arah sumber. Jadi homology/cohomology sesudah kedua operasi independent of resolution and choice of lifts. Ini proof umum yang tidak bisa digantikan grid gcd.

Tor_i(M,N)=H_i(F⊗N) covariant kedua argumen. Ext^i(M,N)=H^i(Hom(F,N)); f:M→M' menghasilkan Ext^i(M',N)→Ext^i(M,N). Panah keliru pada snapshot lemma-ext-welldefined sumber tidak disalin. Ext0=Hom dan Tor0=tensor mengikuti kernel relations dan right exactness. Tidak mengklaim balancedness Tor telah dibuktikan atau setiap ring mempunyai resolution length1.

### 3.3 Connecting dan horseshoe

B26 Bab15 memberi element chase untuk short exact complexes. Lift cycle c ke b; db=j(a) dengan a cycle. Ganti b oleh b+j(x) mengubah a oleh boundary dx; ganti c oleh c+dy dapat memakai b+dz sehingga db tetap. Exactness di H(B) memakai koreksi b−dz; kerδ memakai koreksi b−j(x); kerH(A→B) memakai j(a)=db lalu δ[image b]=[a]. Ketiga posisi dirangkai menjadi LES; cochain convention menaikkan degree connecting.

Untuk argumen kedua, free tensor adalah sum copies dan free Hom memilih lift basis, sehingga short exact degreewise complexes tersedia. Untuk argumen pertama, horseshoe tidak diasumsikan: lift free cover quotient ke tengah, gabung cover submodul; kernel projection onto dibuktikan dengan mengoreksi image lift menggunakan cover kiri. Iterasi memberi F_i=F_i'⊕F_i'' dengan off-diagonal differentials yang mungkin nonzero. Degreewise split cukup untuk short exact setelah tensor/Hom, lalu Bab15 memberi LES. Tidak menganggap sequence modul asal split.

Cyclic integer resolution0→Z --m→Z→Z/m→0 memerlukan m>0. Tor1=N[m], Ext1=N/mN; higher vanish pada resolusi ini. R=k[ε]/ε² mempunyai periodic resolution ×ε karena ker×ε=im×ε=(ε), sehingga Tor_i(k,k) dan Ext^i(k,k) nonzero semua degree. General Yoneda classification extensions, derived categories, spectral sequences dan homology spaces tidak diklaim dibangun.

## 4. Buku27: Nullstellensatz tanpa Chevalley

### 4.1 Lemma field finite type pada lingkup algebraically closed

B27-05A memilih maximal independent subset t1,…,tr dari finite generating list field L sebagai k-algebra; generator lain b_i algebraic over k(t). Ini finite selection, bukan general transcendence basis theorem. Bersihkan finite coefficient denominators monic equations menjadi satu nonzero f, sehingga semua b_i integral atas A=k[t,1/f]. Karena L field memuat1/f dan L=k[t,b], didapat L=A[b].

Monic equations membatasi powers b_i sehingga L finite A-module. Untuk setiap c∈L, multiplication c pada finite spanning list memberi matrix C atas A; adjugate identity memaksa det(cI−C) membunuh semua spanning generators dan1, maka c integral. Khusus a⁻¹ untuk0≠a∈A, monic equation dikalikan a^(n−1) memperlihatkan a⁻¹∈A. Jadi A field.

Jika r≥1, k infinite karena algebraically closed field tidak dapat finite (polynomial ∏(T−a)−1 tidak punya root pada finite field). Pilih c∈k agar t1−c tidak membagi f, hanya finite pilihan terlarang. Quotient A/(t1−c)≅k[t2,…,tr,1/f(c,t2,…)] nonzero. Unsur t1−c nonzero oleh domain embedding, tetapi nonunit, contradiction A field. Maka r=0. Seluruh b algebraic over algebraically closed k, jadi L=k. Ini derivasi lokal yang sengaja tidak memakai proof Stacks berbasis constructibility/Chevalley.

### 4.2 Weak dan strong theorem

Hilbert/ACC B24-08A/B24-02D memberi maximal ideal pemuat setiap proper polynomial ideal; B27-06A menyebut ID dan lingkup itu. Quotient maximal ialah field finite type, jadi sama k dari05E. Citra variabel ialah a_i∈k, sehingga maximal ideal=(xi−ai). Ini weak theorem, dengan existence yang benar-benar tersedia.

Jika f vanishing di V(J), ideal K=(J,1−tf) pada satu variabel tambahan tidak punya zero point. Weak theorem memberi1∈K. Certificate finite1=Σh_i g_i+q(1−tf) disubstitusi t=1/f dalam R_f; maka1∈J R_f. Saturation B25-06D memberi f^N∈J, dengan exponent dapat dinaikkan≥1 bila perlu. Arah mudah√J⊆I(V(J)) dari field tidak punya nilpoten nonzero. Jadi equality strong berlaku k algebraically closed dan finite variables. Contoh real(x²+1) membantah penghapusan hypothesis.

## 5. Kurva, map dan sumber informasi yang hilang

Coordinate ring klasik adalah k[x]/I(X), bukan arbitrary quotient defining equations. B27-14B membuktikan parabola kernel melalui selisih powers y^j−x^(2j), sehingga tidak mengasumsikan division field atas k[x]. Cusp reduction y²=x³ memberi remainder a(x)+yb(x); substitusi t²,t³ mempunyai exponents even dan odd disjoint, maka kernel tepat. t tidak berada k[t²,t³], sehingga bijective parametrization cusp bukan iso map itu.

Morphism global affine Bab11 berarti polynomial coordinate functions. Pada opens Bab18 secara eksplisit memperluas pemakaian regular map ke coordinates locally fractions. Model affine D_X(g) ialah graph zg=1; inverse memiliki fraction coordinate1/g. Tidak diam-diam menyebut inverse ini restriction polynomial global. Birational cusp/line berarti inverse di dense punctured opens atau field fungsi sama; bukan coordinate algebra global sama.

Tangent constraints memakai semua I(X); generator cukup karena product rule pada vanishing points. Scalar char0 dibatasi untuk contoh singularity yang dipakai. Dual-number expansion memberi derivative linear terms dan identification dual(m/m²) memberi invariant intrinsic untuk contoh. Tidak mengklaim full Jacobian criterion arbitrary characteristic, genus, projective theory atau classification curves. Equation power di char p menunjukkan mengapa tangent tidak boleh dihitung dari arbitrary nonradical ideal.

## 6. Gerbang audit

Derivasi tersedia dalam rancangan, tetapi kecukupan proof dan kurikulum masih harus diperiksa Auditor. Fixture148 hanya subset,128 di antaranya counts kernel/cokernel pada64 cyclic pairs; tidak memverifikasi seluruh299 contoh. Export spec-identical dan graph reciprocal bukan jalur independen. Mandat audit seluruh299 Brief menggunakan dua lensa pada `instruksi_audit_r05_25_27.md` §1–5. Tidak mengubah hasil audit Buku23–24 atau menyatakan Rumpun05 selesai tanpa keputusan Operator.

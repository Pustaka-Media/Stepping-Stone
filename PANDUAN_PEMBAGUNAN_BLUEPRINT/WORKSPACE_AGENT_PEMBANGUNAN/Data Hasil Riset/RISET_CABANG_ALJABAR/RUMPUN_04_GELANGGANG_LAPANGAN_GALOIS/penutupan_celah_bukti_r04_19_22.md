# Penutupan celah riset dan batas bukti Buku19–22

## 1. Mandat dan asal argumen

Mandat Operator: “Selesaikan pembangunan Blueprint di Rumpun 04.” Sisa target ialah19–22;17–18 tidak ditulis ulang. Snapshot sebelum perubahan84228e63c6c4811428000f5820aaa790df4f6ddf. Status ini pembangunan, bukan keputusan audit. Bekal/hasil riset historis tetap; izin_membangun=false merekam fase sebelum mandat.

Lima berkas Judson diambil ulang melalui API pada commit3069910e3ded72ff5e18837a97a0e810c92790e2 dan SHA cocok ledger. Node yang benar-benar dibaca ulang dicatat di sumber_pembangunan_r04_19_22.json. Lima bab tetap satu karya; GitHub transport, bukan alasan kredibilitas. Proof yang tidak dibaca di sumber dilengkapi lokal di taskcards dan bagian berikut. Tidak mengeksekusi Sage/GAP/Lean. Catatan berikut argumentasi Executor untuk diuji, bukan sertifikasi independent.

## 2. Domain, Gauss, dan uniqueness

B19-07: untuk z/w=u+vi,pilih integer m,n dengan |u−m|,|v−n|≤1/2. Dengan q=m+ni,r=z−qw diperoleh N(r)=N(w)((u−m)²+(v−n)²)≤N(w)/2<N(w) untuk w≠0. Ini bukti semua pembagian Z[i],bukan grid contoh. Semua unit mempunyai norma1 dan sebaliknya.

B19-09–12: ideal nol=(0). Pada ideal nonnol ED,pilih d berukuran minimum,dan pembagian a=dq+r membuat r∈I,sehingga r=0. PID memberi ACC karena union rantai ideal principal=(d) dan d sudah berada suatu tahap. Bila elemen tak mempunyai faktorisasi,pilih faktor tak terfaktor sehingga principal ideals naik ketat; dependent choice standar dinyatakan. Irreducible p dalam PID membuat(p) maximal lalu prime. Existence dan primeness bersama memberi uniqueness lewat pasangan faktor dan cancellation. Bukan asumsi semua domain UFD.

B19-14–16: pada UFD,irreducible prime dibuktikan dari uniqueness. Jika primitive f,g berproduk tidak primitive,pilih prime p yang membagi semua koefisien produk. Reduksi di(D/(p))[x] domain membuat salah satu faktor nol,kontradiksi primitive. Maka content(fg) associate content(f)content(g). Jika f,g primitive dan f=(a/b)g dengan gcd(a,b)=1,setiap prime divisor b akan membagi semua koefisien g dari persamaan bf=ag; lemma prime UFD memaksa b unit. Argumen simetris membuat a unit. Ini tidak memakai Bézout pada arbitrary UFD. Clear denominators lalu pisahkan content untuk mengangkat faktor K[x] ke D[x]. Primitive irreducible menjadi prime di D[x] dengan pengangkatan pembagian tersebut; konstanta prime tetap prime karena quotient polynomial domain. Gabungkan existence di D dan K[x] dengan uniqueness untuk theorem D[x] UFD.

Pecahan pada B19-15A memakai denominator nonnol. Untuk transitivity,ad=bc dan cf=de memberi d(af−be)=0 sehingga af=be; bebas wakil operasi diperiksa dengan cross multiplication. Asosiatif/commutatif/distributif turun dari D; a/b nonzero punya invers b/a. Sumber fractions meninggalkan beberapa aksioma sebagai latihan; tidak dianggap proof sumber lengkap.

Z[x] UFD bukan PID: jika(2,x)=(d),d membagi2 dan x sehingga d unit,namun konstanta setiap anggota ideal genap. Domain Z[√−5] bukan UFD:6=2·3=(1+s)(1−s),norma a²+5b² tak bernilai2 atau3. Ini membuktikan empat faktor irreducible dengan norma4,9,6,6,dan faktor pada dua sisi tidak associate. Tidak mengklaim contoh PID non-ED telah dibuktikan.

## 3. Ekstensi dan closure tanpa circularity

B20-04–07 membangun minimal dari kernel evaluasi nonnol proper,irreducible dari product zero,quotient field lalu F[α]=F(α). Basis pangkat memakai remainder dan minimality. Tower law memerlukan spanning dan independence basis produk. Algebraicity transitive bahkan untuk tower tidak finite secara keseluruhan: satu polynomial α memakai finitely many koefisien algebraic,bangkitkan finite subextension dari koefisien tersebut,lalu tower finite.

B20-10–11: splitting field diperoleh menambah akar faktor irreducible dan menurunkan degree sisa. Uniqueness memperluas peta satu akar lalu seluruh faktor; polynomial reducible tidak diasumsikan irreducible tanpa langkah reduksi. Keunikan hanya sampai F-isomorfisme,dengan banyak pilihan citra akar.

B20-15: konstruksi closure lokal memakai A=F[Xf] untuk seluruh polynomial nonkonstan f∈F[X],I generated f(Xf). Bila1∈I,sertifikatnya finite; pilih akar untuk finitely many polynomial dalam iterated finite extension dan evaluasi semua variabel relevan di sana,menghasilkan1=0. Jadi I proper. Dengan Zorn pilih maximal M⊇I; F menyuntik ke K=A/M karena konstanta nonnol unit. K algebraic atas F: setiap generator akar polynomial dan setiap elemen adalah polynomial finite dalam generator,semuanya berada subextension finite. Iterasi Fn→Fn+1 yang menambah akar semua polynomial tahap sebelumnya dan unionω memberi algebraic extension closed,karena koefisien polynomial finite ada pada satu tahap. Zorn/choice adalah bekal himpunan,bukan algoritme finite.

B20-16: pada dua closures gunakan Zorn atas partial F-embeddings. Jika domain belum seluruh closure,adjoin satu elemen algebraic dan pilih akar minimal di target closed. Maka domain maksimal seluruh closure. Citra closed karena isomorfik closure asal; target algebraic di atas citra sehingga tidak dapat punya elemen baru berdegree>1. Embedding onto. Peta tidak kanonik. Closure relatif Q dalam R hanya real algebraic numbers,tidak closed. C closed tetapi tidak algebraic atas Q.

B20-17–18 ditempatkan sesudah closure: normality via extension embeddings tidak memakai theorem maju tersembunyi. Normality tidak transitive:Q⊂Q(√2)⊂Q(⁴√2) normal per tahap tetapi total tidak. Normal closure menambah semua conjugates,bukan sekadar satu akar.

## 4. Artin dan generalitas korespondensi

B21-04 Dedekind: dalam relasi fungsi ∑ciσi(x)=0 pilih support minimal. Ambil a yang memisahkan dua maps,kurangi relasi pada ax dengan σ1(a) kali relasi pada x; support menyusut tetapi ada koefisien nonzero,kontradiksi. Jadi automorphisms berbeda independent sebagai fungsi atas target field.

B21-05 Artin untuk H finite,n=|H|,K=E^H: andaikan n+1 elemen xj K-independent. Sistem n persamaan ∑yjσ(xj)=0 punya solusi E-nonnol. Pilih support minimal,normalisasi y1=1. Untuk τ∈H,τ(y) solusi karena τ mempermutasi baris. Selisih τ(y)−y support lebih kecil sehingga nol; semua yj∈K,bertentangan independence. Maka[E:K]≤n. Dedekind dan dimensi ruang fungsi K-linear memberi bound balik n≤[E:K]. H sudah seluruh AutK(E) karena bound jumlah maps. Polynomial orbit berbeda dari a mempunyai koefisien fixed dan split squarefree; minimal membagi orbit polynomial,sehingga E/K normal separable.

B21-06–09: untuk finite normal separable E/F,embedding count memberi|G|=[E:F]. Artin memberi E^G=F. Untuk tiap intermediate K,E/K tetap normal separable,sehingga dua peta subgroup/fixed field saling invers. Normality K/F setara stabilitas semuaσ(K),setara normality H. Restriction well-defined hanya dalam kasus stabil; extension embedding ke E membuatnya onto dan kernel H,sehingga quotient group sah. Argumen ini lokal mencakup arbitrary characteristic dengan separability,lebih luas daripada statement Judson yang dibaca membatasi finite base atau characteristic0. Generalisasi tidak diatribusikan sebagai theorem sumber tanpa batas.

## 5. Radical iff characteristic nol dan koreksi sumber

Node Judson galois-lemma-radical-extension menulis K1=F(ωβ) tanpa pembuktian bahwa satu produk menghasilkan kedua elemen,dan menormalisasi per tahap tanpa memastikan total normal atas F. Node theorem perlu kemudian mengganti tower radical dengan splitting field polynomial asal tanpa justificasi equality. Ketiga langkah itu tidak disalin.

B21-14–15: characteristic0; radicand0 memberi tahap trivial. Adjoin μm dengan m kelipatan semua radical exponents. μm cyclic: finite abelian group exponent M mempunyai elemen order M; root bound memberi m≤M≤m. Cyclotomic group membenam ke(Z/mZ)×,jadi abelian. Bangun N0=F(μm). Pada tahap i,tambahkan seluruh akar X^ni−σ(ai) untuk semua conjugate radicand ai di Ni−1,σ∈Gal(Ni−1/F). Product conjugate polynomial berkoefisien F dan himpunan akar stabil terhadap F-embeddings; Ni/F normal separable. Kernel Gal(Ni/Ni−1) membenam ke produk μni karena semua roots unity sudah ada; kernel abelian. Induksi exact restriction sequences memberi Gal(Nakhir/F) solvable. Splitting field L polynomial asal hanya subfield Nakhir,dan restriction memberi Gal(L/F) quotient solvable. Tidak menggunakan transitivity normality yang salah.

B21-16 lemma cyclic prime: jika L/K cyclic orderℓ dan μℓ⊆K,pilih generatorσ danζ primitive. Operator R(a)=∑j ζ^(−j)σʲ(a) tidak nol oleh Dedekind,sehingga ada w≠0 denganσw=ζw. Maka w^ℓ∈K dan orbit w panjangℓ,jadi L=K(w). Tidak memerlukan theorem Kummer umum.

B21-17 arah cukup lokal: untuk G solvable,m=|G|,ambil F′=F(μm),N=LF′. Gal(N/F′) menyuntik ke G,sehingga solvable. Refine menjadi subnormal series faktor cyclic prime. Fixed-field tower mempunyai setiap langkah cyclic prime Galois; μℓ sudah tersedia sehingga lemma resolvent memberi radical di tiap langkah. F′/F juga radical,maka N memuat seluruh roots dalam radical tower. Iff dibatasi characteristic0 dan finite splitting field. Ini bukan klaim converse sudah terbaca di Judson.

B21-18 quintic x⁵−4x+2 Eisenstein2; sign pada−2,−1,0,1,2 memberi tiga interval akar real. Derivative5x⁴−4 punya dua critical points sehingga tepat tiga real roots; analisis dasar dipakai sebagai bekal,bukan dibangun di sini. Conjugation transposition; irreducibility degree5 memberi5-cycle lewat Cauchy. Conjugates transposition oleh5-cycle memberi edge graph connected karena selisih nonzero modulo prime5; edge swaps generate S5. Nonsolvability memakai A5 simple dari Buku16. Bukan bukti semua quintic nonsolvable; x⁵−1 diberi tower quadratic berbeda.

## 6. Lapangan hingga dan batas fixture

B22-04–05: splitting field X^(pⁿ)−X mempunyai pⁿ roots berbeda karena derivative−1. Roots tertutup tambah,kali,negatif,invers memakai Frobenius,memuat0,1,sehingga field; minimal splitting field sama dengan set roots. Field lain ukuran sama seluruh elemennya roots melalui Lagrange,jadi isomorfik sebagai splitting field.

B22-11 cyclicity memakai finite abelian structure,elemen berorder exponent M,dan bound roots X^M−1. B22-16 subfield pᵐ perlu m∣n dari tower; converse melalui polynomial division X^(pᵐ)−X∣X^(pⁿ)−X dan closure roots. Unik sebagai subset karena semua pᵐ elemennya roots polynomial sama. Trace nonzero memakai Dedekind,meskipun trace1 dapat0 saat p∣n. Norm onto dari generator cyclic dan formula exponent geometric.

Quartic f=X⁴+X³+X²+X+1 irreducible atas F2:tanpa root,dan remainder terhadap satu-satunya quadratic irreducible X²+X+1 adalah X+1. Root order5. g=X⁴+X+1 juga irreducible dengan remainder1; rootβ mempunyaiβ³≠1,β⁵=β²+β≠1 sehingga order15. Isomorfisme antar models mengirimα keβ³,bukanβ. F9:i degree2 order4;1+i order8,minimal X²+X+2. Semua klaim tersebut punya fixture exact terpilih.

Registry bukan proof seluruh394 Brief. Python memeriksa aritmetika/model kecil,tidak closure,Zorn,Artin,radical iff atau kesederhanaan A5. Parser layout dan anchor hipotesis hanya kontrak editorial. Review/lensa overlap seluruh unit oleh Auditor tetap diperlukan.

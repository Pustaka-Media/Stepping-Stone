# Derivasi produksi Buku23–24 dan batas verifikasinya

## 1. Arti status

Dokumen ini menjelaskan bagaimana celah eksposisi riset Buku23–24 ditangani dalam Brief produksi, bukan mengubah status baca sumber historis atau memberikan pengesahan independen. Penutupan yang dimaksud ialah tersedianya langkah proof dalam rancangan. Auditor masih wajib memeriksa kebenaran, kecukupan prasyarat dan overlap. Celah Buku25–27 tidak ditutup. Acuan pembacaan aktual: `sumber_pembangunan_r05.json`.

## 2. Modul bebas, rank dan finite relations

B23-11A–12G membangun definisi basis melalui koefisien finite unik, direct sum fungsi bersupport finite dan delta basis (ring nonnol untuk basis berlabel), serta F(a)=Σa(s)b_s. Evaluasi pada setiap indeks memberi uniqueness; union support finite memberi linearitas. Lift finite free memilih preimage tiap basis dan memperluas, tidak mengklaim lift unik. Ring nol dipisahkan pada11E; tidak diberi invariant rank dari jumlah label.

B23-15A setelah perbaikan audit: R komutatif ber-1 nonnol DILENGKAPI maximal ideal p yang tersedia (contoh Z,p=2Z). Iso R^m→R^n mengirim pR^m tepat ke pR^n; quotient menjadi iso (R/p)^m→(R/p)^n dan dimensi finite memberi m=n. B18-18B hanya menyediakan criterion quotient field untuk p yang sudah maximal, bukan existence p. Klaim awal bahwa existence dari Buku18 merupakan bekal dicabut: rute umum memerlukan lemma Zorn di luar cakupan. B23-15B–D mengikuti hipotesis terbatas ini;17C tentang fg/fp tidak memakai rank. Tidak memakai tensor.

B23-17C memisahkan fg/fp. B24-04A–E: R^n Noetherian dibuktikan induksi melalui sumbu dan quotient; setiap fg module quotient R^n, maka semua submodulnya fg, termasuk kernel generator. Generator kernel memberi finite matrix presentation. Penggabungan Noetherian pada03E menggunakan intersection, image dan lift generator, bukan snake lemma.

B24-09C memberi counterexample di ring infinite variables dengan proof criterion cyclic: jika M=R/J fp, pilih π:R^n→M berkernel generated k_l dan q:R→M. Pilih lifts u:R^n→R,v:R→R^n sehingga qu=π dan πv=q. Untuk r∈J,vr∈kerπ sehingga r=(1−uv(1))r+u(vr). Semua 1−uv(1),u(k_l) masuk J; mereka generate J. Arah J fg⇒R/J fp langsung. Ideal semua variabel tidak fg melalui finite support dan evaluasi, jadi quotient cyclic ini tidak fp. Tidak hanya mengutip invariansi relations tanpa proof.

## 3. Hilbert dan keberadaan primary decomposition

B24-06A–07E memakai L_d, ideal koefisien x^d dari polynomial dalam J berdegree≤d. Nol dimasukkan. Penjumlahan dan multiplier menjaga bound walau koefisien teratas lenyap karena nol-pembagi. Multiplikasi x memberi L_d⊆L_(d+1); ACC memberi stabilisasi d0. Pilih finite generators L_d untuk d≤d0 dan polynomial witnesses f_(d,i). Daftar ini finite dan berada di J. Untuk f degree e, gunakan tingkat e bila e≤d0 atau x^(e−d0) kali tingkat d0 bila e>d0, untuk membatalkan coefficient degree e. Remainder degree lebih kecil atau nol. Induksi termasuk constant memberi J sama dengan ideal generated witnesses. Tidak ada pembagian oleh leading coefficient/nonunit. Ini adaptasi proof leading-coefficient Stacks yang benar-benar dibaca.

B24-14A–D: jika ada ideal proper tanpa decomposition finite irreducible, ACC memberi counterexample Q maksimal. Q bukan irreducible, sehingga Q=J∩K dengan dua ideal strictly lebih besar; maximality membuat keduanya punya finite decomposition. Menggabungkan daftar membantah pilihan Q. Ini existence nonkonstruktif, bukan algoritme M2.

B24-15A–E: pindah ke quotient Noetherian dengan0 irreducible. Jika ab=0,a≠0, pilih n dengan Ann(b^n)=Ann(b^(n+1)). Untuk z=sa=rb^n, zb=0 sehingga rb^(n+1)=0; stabilisasi memberi z=rb^n=0. Jadi(a)∩(b^n)=0. Irreducibility dan a≠0 memaksa(b^n)=0. Ini tepat criterion primary. Finite irreducible decomposition memberi finite primary decomposition; penggabungan radical sama serta penghapusan redundancy memberi minimal decomposition. Proof ini lokal, tidak diatribusikan kepada algebra.tex atau dokumentasi M2.

## 4. Uniqueness yang tepat

B24-18A–B: injeksi R/I→⊕R/Q_i menunjukkan annihilator tuple intersection annihilators komponen nonzero. Untuk Q_i p_i-primary, annihilator setiap nonzero class punya radical p_i: Q_i⊆Ann(class) dan primary property memberi Ann(class)⊆p_i. Jika finite intersection ideal adalah prima P, product ideal termuat P; primacy memaksa satu ideal sama P. Maka Ass(R/I)⊆{p_i}.

B24-19A–C: irredundansi memberi t dalam semua Q_j kecuali Q_i. Nonzero multiples [t] hanya memiliki komponen i nonzero; annihilator masing-masing punya radical p_i. Pilih annihilator maksimal di cyclic submodule R[t] melalui ACC. Jika ab membunuh m dan b tidak, bm nonzero; Ann(bm)⊇Ann(m), maximality memaksa equality sehingga a membunuh m. Annihilator maksimal proper ini prima, jadi sama dengan radical p_i. Dengan demikian setiap p_i associated dan set radicals sama intrinsic Ass(R/I), bukan seluruh komponen primary unik.

B24-19E: untuk radical p_i minimal dalam daftar distinct, tiap j≠i punya a_j∈p_j\p_i. Pilih pangkat s_j∈Q_j; product s di luar p_i dan dalam semua komponen lain. Untuk r∈Q_i, sr∈I. Sebaliknya sr∈I dan s∉p_i memaksa r∈Q_i oleh primary property. Maka Q_i={r:ada s∉p_i,sr∈I}, intrinsic untuk isolated component. Ini witness lemma, tidak membangun ring localization pemilik Buku25.

B24-19D: Qλ=(x²,y−λx) mempunyai quotient k[x]/(x²). Untuk f=xg, reduksi modulo Qλ memberi xg(0,0), sehingga (x)∩Qλ=x(x,y)=I. Untuk λ≠μ, y−λx modulo Qμ adalah(μ−λ)x≠0. Jadi embedded components benar-benar tidak unik, bahkan memakai λ=0,1 pada setiap field. Radicals tetap(x),(x,y).

## 5. Contoh dan ownership

B24-17B membuktikan ideal monomial mempunyai basis k dari semua monomial divisible oleh generator: ekspansi polynomial multiplier memberi satu containment dan tiap monomial divisible memberi arah balik. Predicate exponent membuktikan equality decomposition I=(x²,xy) untuk semua polynomial. Grid144 exponent dalam uji hanyalah cross-check, bukan pengganti proof.

B23-06E kini pernyataan orientasi; proof first iso berada07E setelah quotient sah. B23-08D membedakan minimal inclusion/minimum tanpa mengasumsikan basis lebih awal; Q torsion-free/non-fg pada10D dan proof Q nonfree pada14D setelah basis. Hasil ring ideal/quotient Buku18 dan UFD Buku19 dipakai sebagai prasyarat, bukan diklaim sudah dibangun oleh ronde ini. Buku25/26/27/38 tetap pemilik localization/derived functors/geometri/Gröbner. Derivasi lokal di atas masih memerlukan pemeriksaan Auditor, khususnya proof annihilator, cyclic finite presentation dan syarat minimality isolated component. Tidak ada klaim pembacaan sumber teoretis primary kedua atau triangulasi independen.

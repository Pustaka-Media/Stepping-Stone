# Bukti lokal dan batas atribusi — Buku28

## 1. Mandat, konvensi, dan sumber

Operator memberi mandat kelanjutan “Lanjutkan pembangunan seperti biasanya.” Executor memilih target berikut pada urutan seri, Buku28, sebagai satu ronde terpisah. Ini bukan keputusan Auditor menutup R05/R05b atau seluruh Rumpun05. Bekal riset historis berstatus `izin_membangun=false` tetap rekaman fase sebelum mandat kelanjutan, tidak ditimpa. Buku29–33 belum dibangun.

Semigrup di sini selalu nonkosong; monoid trivial boleh. Submonoid memuat1 ambient, sedangkan subsemigrup hanya nonkosong dan tertutup. Ideal nonkosong; preimage ideal/subsemigrup perlu diuji nonkosong. Komposisi fg=f∘g. U(S) selalu menambah identitas baru; S¹ mempertahankan identitas lama bila ada. Perbedaan ini penting untuk universal property dan representasi reguler.

Sumber di `sumber_pembangunan_buku_28.json`: mathlib4 dibaca selektif untuk Con, kongruensi terbangkit, kernel, quotient/lift dan free monoid; Sage/GAP hanya dokumentasi definisi, bukan bukti umum. Tidak menjalankan Lean/Sage/GAP dan tidak mengklaim dependensi formal yang diimpor telah dibaca. Bukti elementer tambahan berikut lokal, bukan kutipan atau triangulasi teori dari dokumentasi perangkat lunak.

## 2. Aksioma, unitisasi, dan pembatalan

B28-01B/01D: pada xy=x kedua pengelompokan triple bernilai x, tetapi ab≠ba untuk a≠b. Setiap elemen identitas kanan dan idempoten. Identitas kiri e mengharuskan e=ex=x untuk setiap x, mustahil bila lebih dari satu elemen. Jadi idempoten, identitas sepihak, dan identitas dua sisi berbeda.

B28-02A/02B: bila e kiri dan f kanan, ef=f=e. Dua penyerap z,z′ memenuhi zz′=z=z′. Dalam monoid,0=1 memaksa x=1x=0x=0, sehingga hanya satu elemen; kasus trivial tidak dilarang.

B28-02C/02D: U(S)=S⊔{𝟙baru}; produk dua elemen lama tetap, faktor baru dihapus. Triple lama asosiatif dari S, triple berfaktor baru mereduksi ke produk faktor lama yang sama. Untuk peta semigrup f:S→M, perluasan f̃(s)=f(s),f̃(𝟙baru)=1M menjaga produk dengan pemisahan kasus dan unital. Setiap perluasan unital wajib sama pada seluruh S dan satu baru, sehingga unik. Bahkan bila S telah monoid, f boleh tidak menjaga satu lama; universal property ini tidak otomatis berlaku pada konstruksi S¹=S tanpa penambahan.

B28-04C–E: ba=1 dan ac=1 memberi b=b(ac)=(ba)c=c. Unit tertutup perkalian karena v⁻¹u⁻¹ invers uv dari kedua sisi. Pada M hingga cancellative, Lₐ dan Rₐ injektif sehingga surjektif. Pilih ax=1 dan ya=1, maka x=y dan a unit. Di N0 aditif hukum pembatalan berlaku tetapi1+x=0 mustahil. Pada fungsi N0, p(n)=max(n−1,0),s(n)=n+1 memberi ps=id namun sp(0)=1≠0; invers sepihak tidak cukup tanpa hipotesis lain.

## 3. Substruktur, kongruensi, dan quotient

B28-05B/C: irisan subsemigrup tertutup tetapi dapat kosong, seperti{0}∩{1} dalam monoid perkalian{0,1}. Submonoid seluruhnya memuat1 sehingga irisan tidak kosong. Untuk A≠∅, semua produk nonkosong elemen A adalah subsemigrup terkecil: penutupan dari konkatenasi, minimalitas dari induksi panjang. Untuk monoid izinkan produk kosong; ⟨∅⟩mon={1}. Closure iteratif C→C∪CC pada S hingga berhenti karena kenaikan ketat menambah elemen; tidak memberi algoritme berhenti untuk S sembarang.

B28-06E/08A–D: kernel relasi f berisi pasangan dengan nilai sama, bukan fiber satu. Ekuivalensi kompatibel kiri dan kanan sama dengan bentuk serentak: abρa′bρa′b′. Sebaliknya, tahan salah satu pasangan lewat refleksivitas. Mod3 pada N0 aditif kompatibel karena selisih jumlah adalah jumlah selisih kelipatan3. Pada min(3,x+y), partisi{0},{1,2},{3} ekuivalensi tetapi1ρ2 dan1*1=2 tidakρ2*1=3. Kegagalan terletak pada kompatibilitas, bukan asosiativitas operasi atau validitas partisi.

B28-09A–D: [a][b]=[ab] bebas wakil tepat karena dua faktor dapat diganti kompatibel. Asosiativitas turun ke kelas, dan untuk monoid [1] netral. q onto karena setiap kelas memiliki wakil, tanpa pemilihan wakil serentak. Bila ρ⊆kerrel f, f̄([a])=f(a) bebas wakil dan menjaga operasi; gq=f menentukan g pada semua kelas, jadi unik. Untuk ρ=kerrel f, peta kelas ke im f injektif oleh definisi kernel dan onto oleh definisi citra, maka isomorfisme. Jangan mengganti im f dengan seluruh target bila f tidak onto.

B28-10A–E: irisan kongruensi mewarisi semua aksioma; keluarga kandidat memuat relasi universal, sehingga Cg(R) ada dan minimal. Rantai penggantian xuy↔xvy dalam konteks S¹ stabil kiri/kanan, refleksif dengan rantai panjang nol, simetris dan transitif; memuat R dan terkandung setiap kongruensi memuat R, jadi sama dengan Cg(R). Join adalah Cg(union), bukan union biasa: pada left-zero tiga elemen, pasangan a~b dan b~c memaksa a~c. Untuk q onto dan ρ⊇kerrel q, definisikan q(a)σq(b) iff aρb. Perubahan wakil aman dari inklusi kernel; surjeksi menjamin definisi berlaku pada semua elemen target. Konstruksi ini dan tarikan balik saling invers.

## 4. Ideal dan quotient Rees

B28-11A/B: ideal kiri I menyerap SI, ideal kanan menyerap IS. Setiap ideal sejenis memuat produk internalnya, tetapi subsemigrup seperti2N0 pada N0 aditif belum tentu ideal:0 di dalam,0+1 tidak. S¹a,aS¹,S¹aS¹ memuat a dan menyerap dari sisi tepat; setiap ideal dengan a memuat seluruh formula lewat perkalian. Tanpa satu tambahan Sa tidak harus memuat a.

B28-11C/D: ρI=Δ∪I² adalah partisi satu blok I dan singleton luar I. Jika salah satu faktor yang diganti berada di I, kedua hasil perkalian tetap I karena penyerapan dua sisi; jika tidak, faktor yang diganti identik. Maka ρI kongruensi dan quotient Rees memiliki penyerap kelas I. Jika I=S hasil satu elemen, tetap sah. Ini tidak memakai theorem struktur Rees matrix. Preimage ideal menyerap tetapi dapat kosong; citra ideal menyerap seluruh target bila f onto, karena setiap pengali target dapat ditulis f(s).

## 5. Konstruksi bebas dan tiga normal form lokal

B28-12A–E: A* terdiri dari tuple hingga, perkalian konkatenasi, satu tuple kosong. Ini konstruksi aljabar universal, bukan materi bahasa formal. Evaluasi Eα tuple menjadi produk berurutan α(aᵢ), kosong menjadi1. Induksi panjang membuktikan Eα(uv)=Eα(u)Eα(v). Homomorfisme yang sama pada generator harus sama pada setiap tuple dari pelestarian produk dan satu. Restriksi dan evaluasi saling invers dengan α tetap; bukan klaim semua isomorfisme abstrak unik. Untuk A+ hanya produk nonkosong dan A≠∅, target cukup semigrup; tidak memakai satu tersembunyi. Library formal tidak dijadikan alasan mengadopsi carrier semigrup kosong.

B28-13A/B: P=A*/Cg(R). α menghasilkan peta P→M iff Eα menyamakan semua pasangan R: kernel Eα kongruensi yang memuat R sehingga memuat Cg(R), lalu faktor melalui quotient. Keunikan dari proyeksi onto dan keunikan evaluasi.

B28-13C: relasi a²=a mengurangi seluruh aⁿ,n≥1 ke a, memberi paling banyak dua kelasε,a. Model{1,e},e²=e≠1 memenuhi relasi dan memisahkan kedua kelas, jadi tepat dua; reduksi saja belum membuktikan pemisahan.

B28-13D: relasi a³=a mengurangi n≥3 menjadi n−2, memberiε,a,a². Model eksponen{0,1,2}, reduksi q(0)=0,q(n)=1+(n−1 mod2) untuk n>0, dengan produk q(i+j), memenuhi q(q(i+j)+k)=q(i+j+k): untuk jumlah positif reduksi menjaga paritas, untuk jumlah nol semua faktor relevan nol. Jadi asosiatif dan ketiga elemen berbeda, membuktikan normal form tepat. a² adalah identitas siklus positif, bukan satu global0 model ini.

B28-13E/F: pada ⟨a,b∣ab=ba⟩, tukar setiap adjacent ba menjadi ab. Jumlah inversi pasangan b sebelum a turun tepat satu, maka proses berhenti di aᵐbⁿ. Peta ke N0² dengan a↦(1,0),b↦(0,1) memisahkan pasangan eksponen, sehingga form unik. Tidak ada klaim prosedur ini berlaku untuk semua presentasi. Rantai memberi sertifikat equality, model pemisah memberi sertifikat inequality; pencarian gagal tidak membuktikan inequality.

## 6. Transformasi, periodisitas, dan idempoten

B28-14A–E: T(X) memakai fg=f∘g. Konstanta memenuhi cₓcᵧ=cₓ dan membentuk ideal bila X nonkosong. Unit tepat bijeksi. Pada monoid M, LₐLᵦ=Lₐᵦ dan Lₐ(1)=a memberi embedding ke T(M). Tanpa identitas, right-zero dua elemen mempunyai semua Lₐ=id pada S, jadi tidak faithful. Pada S¹ selalu Lₐ(1)=a, memulihkan embedding semigrup ke T(S¹). Ini bukan theorem orbit/stabilizer.

B28-15A/B: pigeonhole pada a¹,…,aᴺ⁺¹ memberi pengulangan. Pilih m terkecil dengan aᵐ berulang kemudian dan r positif terkecil dengan aᵐ⁺ʳ=aᵐ. Hukum pangkat merambatkan periode r ke semua n≥m. Jika m≤i<j<m+r dan aⁱ=aʲ, letakkan d=j−i<r. Kalikan dengan pangkat t=m+kr−i≥0 untuk k besar (bila t=0 cukup equality lama). Didapat aᵐ⁺ᵏʳ=aᵐ⁺ᵏʳ⁺ᵈ. Periodisitas r mereduksi ini menjadi aᵐ=aᵐ⁺ᵈ, melawan minimalitas r. Sebelum m tidak ada pengulangan dengan pangkat kemudian, dari definisi m. Jadi setiap n≥m mereduksi ke j=m+((n−m) mod r), dan aⁿ=aⁿ′ pada ekor iff n≡n′ mod r. Ini adalah bukti kanonik, bukan kesimpulan dari daftar pangkat contoh.

B28-15C/D: ambil k≥m dengan r∣k. Maka a²ᵏ=aᵏ, jadi e=aᵏ idempoten. Bila aᵗ idempoten, aᵗ=a²ᵗ memaksa t≥m dan r∣t, jadi semua idempoten dalam pangkat positif sama dengan e. Keunikan hanya dalam ⟨a⟩sg, bukan seluruh monoid; presentasi a³=a mempunyai satu global selain idempoten siklus positif a².

B28-15E: ekor C={aⁿ:n≥m} mempunyai tepat r kelas residu dan perkalian penjumlahan residu. Residu0 memberi identitas e; setiap residu s memiliki residu−s diwakili eksponen≥m. Maka C grup lokal dengan identitas e yang tidak harus sama1 global. Ini tidak membuktikan seluruh semigrup hingga grup.

## 7. Relasi Green, semilattice, dan batas evaluasi

B28-16A–C: S¹a⊆S¹b iff a=xb untuk x∈S¹. Arah maju evaluasi a, arah balik ya=yxb. Ini memberi preorder; L equality ideal kiri, R equality ideal kanan, J equality ideal dua sisi, H=L∩R. Semua ekuivalensi langsung dari equality/intersection, bukan theorem struktur. L atau R mengakibatkan J dengan perluasan sisi lainnya. H-class tidak diklaim grup umum. Pada left-zero, ideal kiri seluruh S, kanan singleton; jadi L universal,R diagonal,J universal,H diagonal. Pada lawan, L dan R bertukar, J/H tetap.

B28-16D/E: pada truncated additive Mk ideal utama{a,…,k}, semuanya berbeda sehingga L=R=J=H diagonal. Pada rectangular band (i,j)(k,l)=(i,l), ideal kiri I×{j}, kanan{i}×J, dua sisi seluruh B; H diagonal. Penamaan baris/kolom mengikuti pasangan yang tertulis, bukan gambar yang bisa tertukar. Tidak membangun D=J atau Rees matrix.

B28-17B: pada band komutatif, x≤y iff xy=x. Refleksif dari x²=x; antisimetri memakai xy=yx; transitif xz=(xy)z=x(yz)=xy=x. xy adalah lower bound dan setiap t≤x,y memenuhi t(xy)=(tx)y=ty=t, jadi greatest lower bound. Tanpa komutatif, left-zero membuat setiap x≤y dan antisimetri gagal. Homomorfisme semilattice monoton, tetapi fungsi nonempty:P({1,2})→{0,1} monoton namun tidak menjaga meet untuk singleton terpisah. Teori kisi umum tetap Buku33.

Fixture pada `registry_contoh_buku_28.json` memeriksa tabel model kecil lengkap dan contoh lebih besar terpilih. Mereka bukan bukti umum untuk argumen di atas, bukan validasi seluruh contoh95 Brief, dan bukan audit independen. Review Executor tercatat terpisah agar Auditor dapat menguji kebenaran dan overlap tanpa mengandalkan status PASS lokal.

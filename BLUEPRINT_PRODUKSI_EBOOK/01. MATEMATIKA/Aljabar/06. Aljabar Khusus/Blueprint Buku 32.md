<h1>Aljabar Boolean: Logika, Himpunan, dan Rangkaian Digital</h1>
<h2>Daftar Bab Buku 32</h2>
<details>
<summary><h2>Bab 1: Aljabar Boolean sebagai struktur</h2></summary>
  <p><strong>Catatan:</strong> Batas: aljabar Boolean — operasi logika, sifatnya, dan penerapannya pada rangkaian digital. Logika pembuktian serta teori model menjadi milik cabang Logika Matematika, hukum ekuivalensi proposisi serta bentuk normal dan fungsi Boolean menjadi milik cabang Logika Matematika Buku 06–07; teori kisi umum di Buku 33. Operasi diperlakukan aljabar, tidak mengulang kursus ekuivalensi proposisi. Definisi Bab: B dengan∧, ∨, complement a′, 0, 1; bounded distributive complemented lattice, 0≠1 pada B asal. Batas Bab: Kisi umum di Buku33; logika formal dan normal forms di cabang Logika.</p>

  <details>
  <summary><h3>A. Data struktur Boolean</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Data struktur Boolean: contoh P({1,2}) dengan irisan, gabungan, komplemen relatif memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyebut himpunan pembawa dan lima operasi/konstanta; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebut himpunan pembawa dan lima operasi/konstanta dan memeriksa ketertutupan pada unit Data struktur Boolean.</p>

  <h4>Poin bahasan</h4>
  <p>• menyebut himpunan pembawa dan lima operasi/konstanta; • memeriksa ketertutupan; • membedakan model dan sintaks</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aljabar Boolean B memiliki operasi ∧,∨,komplemen a′ dan elemen 0,1; sebagai kisi, B berbatas, distributif, dan berkomplemen, dengan 0≠1 pada struktur asal. Pertanyaan yang dijawab pada unit Data struktur Boolean: menyebut himpunan pembawa dan lima operasi/konstanta. Notasi lokal: U={1, 2}, B=P(U).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftar∅,{1},{2},U sebagai himpunan pembawa. Contoh kerja: P({1,2}) dengan irisan, gabungan, komplemen relatif; uji relasi U={1, 2} dan catat asumsi yang dipakai. 2) Irisan, gabungan, komplemen relatif tetap himpunan pembawa,sementara0=∅ dan 1=U;ini model struktur,bukan strings formulas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P({1,2}) dengan irisan, gabungan, komplemen relatif. Penyelesaian: Daftar∅,{1},{2},U sebagai himpunan pembawa. Pemeriksaan: Irisan, gabungan, komplemen relatif tetap himpunan pembawa,sementara0=∅ dan 1=U;ini model struktur,bukan strings formulas. Latihan: membedakan model dan sintaks.</p>

  <h4>Batas Cakupan</h4>
  <p>B berbatas, distributif, dan berkomplemen, tak trivial; contoh yang menolak salah satu aksioma diberi nama model terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-01B, B32-01C, B32-01D, B32-01E; Orientasi: Pada B32-01B (Identitas struktur), pembaca perlu memakai commutative, associative, idempotent dan absorption; bekal dari B32-01A ialah menyebut himpunan pembawa dan lima operasi/konstanta. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-01A→B32-01B dipertahankan: target meminta memakai commutative, associative, idempotent dan absorption, dan bekal menyebut himpunan pembawa dan lima operasi/konstanta dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Identitas struktur</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Identitas struktur: contoh a∧(a∨b)=a,bukan distributivity memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai commutative, associative, idempotent dan absorption; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai commutative, associative, idempotent dan absorption dan membedakan axioms dan hasil pada unit Identitas struktur.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai commutative, associative, idempotent dan absorption; • membedakan axioms dan hasil; • menulis quantifier</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Identitas struktur: memakai commutative, associative, idempotent dan absorption. Notasi lokal: a, b∈B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dari a≤a∨b,GLB(a,a∨b)=a. Contoh kerja: a∧(a∨b)=a,bukan distributivity. 2) Dari a∧b≤a,LUB(a,a∧b)=a;ini absorption,berbeda identity distributif tiga variables.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a∧(a∨b)=a, bukan distributivity. Pada P({1,2}) dengan A={1}, B={2}: A∩(A∪B)={1}∩{1,2}={1}=A, membuktikan absorption. Penyangkal distributivitas M₃ menjadi pembahasan utama B32-01D. Penyelesaian: Dari a≤a∨b,GLB(a,a∨b)=a. Pemeriksaan: Dari a∧b≤a,LUB(a,a∧b)=a;ini absorption,berbeda identity distributif tiga variables. Latihan: menulis quantifier.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Identitas struktur": kesimpulan dibatasi pada fokus memakai commutative, associative, idempotent dan absorption;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-01A; Pemakai: B32-01C, B32-01D, B32-01E; Orientasi: Pada B32-01C (Boundedness), pembaca perlu menguji a∧1=a, a∨0=a dan absorbing counterparts; bekal dari B32-01B ialah memakai commutative, associative, idempotent dan absorption. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-01B→B32-01C dipertahankan: target meminta menguji a∧1=a, a∨0=a dan absorbing counterparts, dan bekal memakai commutative, associative, idempotent dan absorption dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Boundedness</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Boundedness: contoh Pada P(U), 1_B=U (untuk U={1,2}, 1_B={1,2}; untuk U={1} justru 1_B={1}) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji a∧1=a, a∨0=a dan absorbing counterparts; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji a∧1=a, a∨0=a dan absorbing counterparts dan menentukan bottom/top pada unit Boundedness.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji a∧1=a, a∨0=a dan absorbing counterparts; • menentukan bottom/top; • tidak memakai 1 sebagai angka biasa</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Boundedness: menguji a∧1=a, a∨0=a dan absorbing counterparts. Notasi lokal: 0 bottom, 1 top B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Karena0≤a≤1,GLB(a,1)=a dan LUB(a,0)=a. Contoh kerja: Pada powerset,1=seluruh universe,bukan singleton{1}. 2) Universal bounds memberi a∧0=0,a∨1=1;simbol 1_B adalah unsur top U; ia boleh kebetulan singleton bila U={1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P(U), 1_B=U dan 0_B=∅; untuk U={1,2}, 1_B={1,2}≠{1}. Untuk U={1}, justru 1_B={1}. Latihan: untuk U={a,b,c}, A={a}: A∩1_B={a}, A∪0_B={a}; 1_B={a,b,c}. Pada P({1, 2}), top={1, 2}, bottom∅, complement{1}={2}. M3 tiga atom memberi a∧(b∨c)=a tetapi(a∧b)∨(a∧c)=0. Ini concrete witness mengapa berkomplemen saja tidak cukup Boolean. Penyelesaian: Karena0≤a≤1,GLB(a,1)=a dan LUB(a,0)=a. Pemeriksaan: Universal bounds memberi a∧0=0,a∨1=1;simbol1 adalah unsur himpunan pembawa,bukan singleton. Latihan: tidak memakai 1 sebagai angka biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Boundedness": kesimpulan dibatasi pada fokus menguji a∧1=a, a∨0=a dan absorbing counterparts;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-01A, B32-01B; Pemakai: B32-01D, B32-01E; Orientasi: Pada B32-01D (Distributive hypothesis), pembaca perlu memeriksa a∧(b∨c)=(a∧b)∨(a∧c); bekal dari B32-01C ialah menguji a∧1=a, a∨0=a dan absorbing counterparts. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-01C→B32-01D dipertahankan: target meminta memeriksa a∧(b∨c)=(a∧b)∨(a∧c), dan bekal menguji a∧1=a, a∨0=a dan absorbing counterparts dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Distributive hypothesis</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Distributive hypothesis: contoh Diamond M3 bukan Boolean meskipun semua elemen berkomplemen memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa a∧(b∨c)=(a∧b)∨(a∧c); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa a∧(b∨c)=(a∧b)∨(a∧c) dan membedakan dari sekadar berkomplemen pada unit Distributive hypothesis.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa a∧(b∨c)=(a∧b)∨(a∧c); • membedakan dari sekadar berkomplemen; • memberi certificate</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Distributive hypothesis: memeriksa a∧(b∨c)=(a∧b)∨(a∧c). Notasi lokal: M3 atom p, q, r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap atom berkomplemen oleh dua atom lain,dan endpoints saling complement. Contoh kerja: Diamond M3 bukan Boolean meskipun semua elemen berkomplemen. 2) p∧(q∨r)=p tetapi(p∧q)∨(p∧r)=0,sehingga berkomplemen saja tidak Boolean.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diamond M3 bukan Boolean meskipun semua elemen berkomplemen. Penyelesaian: Setiap atom berkomplemen oleh dua atom lain,dan endpoints saling complement. Pemeriksaan: p∧(q∨r)=p tetapi(p∧q)∨(p∧r)=0,sehingga berkomplemen saja tidak Boolean. Latihan: pada N₅ dengan 0&lt;a&lt;b&lt;1 dan c tak sebanding dengan a,b, serta a∨c=b∨c=1 dan a∧c=b∧c=0, uji distributivitas pada b,a,c (kunci: b∧(a∨c)=b, sedangkan (b∧a)∨(b∧c)=a≠b).</p>

  <h4>Batas Cakupan</h4>
  <p>M3 sebagai kisi berbatas sebagai contoh penyangkal; distributivity tidak diasumsikan pada model ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-01A, B32-01B, B32-01C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-01D tentang memeriksa a∧(b∨c)=(a∧b)∨(a∧c), subbab berikut B32-01E (Complement existence) mengerjakan mencari b dengan a∧b=0, a∨b=1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-01D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Complement existence</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Complement existence: contoh Pada P({1,2}),complement{1}={2} memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mencari b dengan a∧b=0, a∨b=1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mencari b dengan a∧b=0, a∨b=1 dan mencatat existence untuk setiap a pada unit Complement existence.</p>

  <h4>Poin bahasan</h4>
  <p>• mencari b dengan a∧b=0, a∨b=1; • mencatat existence untuk setiap a; • menunda uniqueness ke proof</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Complement existence: mencari b dengan a∧b=0, a∨b=1. Notasi lokal: A⊆U, Ac=U\A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Membership t∈A∩Ac impossible,sehingga meet empty. Contoh kerja: Pada P({1,2}),complement{1}={2}. 2) Setiap t∈U berada A atau Ac,sehingga join U;existence diperiksa untuk arbitrary A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1, 2}), complement{1}={2}. Di sini {1}ᶜ={2} dengan {1}∩{2}=∅ dan {1}∪{2}=U, membuktikan existence komplemen. Penyangkal distributivitas M₃ lihat B32-01D. Penyelesaian: Membership t∈A∩Ac impossible,sehingga meet empty. Pemeriksaan: Setiap t∈U berada A atau Ac,sehingga join U;existence diperiksa untuk arbitrary A. Latihan: menunda uniqueness ke proof.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Complement existence": kesimpulan dibatasi pada fokus mencari b dengan a∧b=0, a∨b=1;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-01A, B32-01B, B32-01C; Pemakai: B32-03A; Orientasi: Pada B32-03A (Bukti uniqueness), pembaca perlu menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c; bekal dari B32-01E ialah mencari b dengan a∧b=0, a∨b=1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-01E→B32-03A dipertahankan: target meminta menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c, dan bekal mencari b dengan a∧b=0, a∨b=1 dipakai dalam alasan review: Kartu lintas-bab menyatakan: Proof uniqueness diawali existence complements untuk setiap input Boolean. Sumber B32-01E (Complement existence) membahas • mencari b dengan a∧b=0, a∨b=1; • mencatat existence…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 2: Order yang ditentukan operasi</h2></summary>
  <p><strong>Catatan:</strong> Equivalence Boolean/lattice dimiliki buku ini, detail order umum tetap33. Definisi Bab: a≤b iff a∧b=a iff a∨b=b. Batas Bab: Tidak mendefinisikan order memakai nilai numerik elements.</p>

  <details>
  <summary><h3>A. Equivalence dua rumus order</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Equivalence dua rumus order: contoh Subset relation pada powerset memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai absorption untuk dua implications; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekuivalensi kriteria order melalui temu dan join tanpa mengasumsikan kesimpulan pada awal argumen.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai absorption untuk dua implications; • menghindari circularity; • memperoleh relation sama</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan didefinisikan oleh a≤b jika dan hanya jika a∧b=a, ekuivalen dengan a∨b=b. Pertanyaan yang dijawab pada unit Equivalence dua rumus order: memakai absorption untuk dua implications. Notasi lokal: a∧b=a versus a∨b=b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika a∧b=a,maka a∨b=(a∧b)∨b=b oleh absorption. Contoh kerja: Subset relation pada powerset. 2) Jika a∨b=b,maka a∧b=a∧(a∨b)=a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1, 2, 3}), A={1}, B={1, 3} memenuhi A∩B=A dan A∪B=B sehingga kedua rumus order menyatakan A≤B. Latihan: Gunakan A={1, 2}, B={2, 3} untuk memeriksa bahwa kedua kriteria order sama-sama gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>B aljabar Boolean tetap; 0 dan 1 adalah elemen himpunan pembawa, bukan bilangan pembanding numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-02B, B32-02C, B32-02D, B32-02E; Orientasi: Pada B32-02B (Poset dari meet), pembaca perlu membuktikan refleksif dari idempotence; bekal dari B32-02A ialah memakai absorption untuk dua implications. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-02A→B32-02B dipertahankan: target meminta membuktikan refleksif dari idempotence, dan bekal memakai absorption untuk dua implications dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Poset dari meet</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Poset dari meet: contoh a≤b≤c memberi a∧c=a memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membuktikan refleksif dari idempotence; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan tiga aksioma poset dari hukum idempoten, komutatif, dan asosiatif temu.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan refleksif dari idempotence; • antisimetris dari commutativity; • transitif dari associativity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Poset dari meet: membuktikan refleksif dari idempotence. Notasi lokal: a≤b defined a∧b=a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Idempotence memberi refleksif;commutativity memberi a=b ketika a≤b≤a. Contoh kerja: a≤b≤c memberi a∧c=a. 2) Jika a≤b≤c,a∧c=(a∧b)∧c=a∧(b∧c)=a,sehingga transitif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({p, q}), relasi temu A∩B=A memenuhi antisimetri karena A⊆B dan B⊆A memaksa anggota kedua himpunan sama. Latihan: Buktikan transitivitas relasi temu langsung dari A∩B=A, B∩C=B menggunakan asosiasi, bukan gambar himpunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan interpretasi elemen sebagai angka atau himpunan; contoh powerset hanya model konkret.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-02A; Pemakai: B32-02C, B32-02D, B32-02E; Orientasi: Pada B32-02C (Meet dan join sebagai bounds), pembaca perlu memeriksa a∧b batas bawah; bekal dari B32-02B ialah membuktikan refleksif dari idempotence. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-02B→B32-02C dipertahankan: target meminta memeriksa a∧b batas bawah, dan bekal membuktikan refleksif dari idempotence dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Meet dan join sebagai bounds</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Meet dan join sebagai bounds: contoh Ini membangun correspondence operasi-order Boolean memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa a∧b batas bawah; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi operasi Boolean sebagai batas bawah terbesar dan batas atas terkecil dalam order yang diturunkan.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa a∧b batas bawah; • membuktikan greatest property; • dual untuk join</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Meet dan join sebagai bounds: memeriksa a∧b batas bawah. Notasi lokal: m=a∧b, j=a∨b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) m∧a=m,m∧b=m,jadi m batas bawah;setiap x≤a,b memberi x∧m=x. Contoh kerja: Ini membangun correspondence operasi-order Boolean. 2) Dual computation menunjukkan j batas atas terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A={1, 2}, B={2, 3}, temu A∩B={2} memuat setiap batas bawah bersama, sedangkan join A∪B={1, 2, 3} terkandung pada setiap batas atas bersama. Latihan: Daftarkan seluruh batas bawah dan batas atas A, B pada P({1, 2, 3, 4}), lalu temukan yang ekstrem.</p>

  <h4>Batas Cakupan</h4>
  <p>Bounds diperiksa dalam aljabar B yang sama; memperbesar himpunan pembawa dapat menambah kandidat batas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-02A, B32-02B; Pemakai: B32-02D, B32-02E, B33-03E; Orientasi: Pada B32-02D (Monotonicity operasi), pembaca perlu memakai order definitions dan distributivity/absorption; bekal dari B32-02C ialah memeriksa a∧b batas bawah. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-02C→B32-02D dipertahankan: target meminta memakai order definitions dan distributivity/absorption, dan bekal memeriksa a∧b batas bawah dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Monotonicity operasi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Monotonicity operasi: contoh Menambahkan same branch switch tidak membalik order memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai order definitions dan distributivity/absorption; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan monotonicity temu dan join serta membedakannya dari preservasi pertidaksamaan ketat.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai order definitions dan distributivity/absorption; • membuktikan a∧c≤b∧c bila a≤b; • dual untuk join</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Monotonicity operasi: memakai order definitions dan distributivity/absorption. Notasi lokal: a≤b, c∈B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a∧c≤a≤b dan≤c,maka a∧c≤b∧c. Contoh kerja: Menambahkan same branch switch tidak membalik order. 2) b∨c batas atas a,c,sehingga a∨c≤b∨c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan A={1}⊆B={1, 2} dan C={2, 3}, diperoleh A∩C=∅⊆{2}=B∩C serta A∪C={1, 2, 3}=B∪C. Latihan: Cari contoh A⊊B yang tetap menghasilkan A∩C=B∩C, lalu jelaskan mengapa monoton tidak berarti ketat.</p>

  <h4>Batas Cakupan</h4>
  <p>c elemen tetap dalam B; tidak mengasumsikan peta a↦a∧c injektif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-02A, B32-02B, B32-02C; Pemakai: B32-02E; Orientasi: Pada B32-02E (Order setara annihilation), pembaca perlu mengembangkan a=(a∧b)∨(a∧b′); bekal dari B32-02D ialah memakai order definitions dan distributivity/absorption. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-02D→B32-02E dipertahankan: target meminta mengembangkan a=(a∧b)∨(a∧b′), dan bekal memakai order definitions dan distributivity/absorption dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Order setara annihilation</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Order setara annihilation: contoh Ini sertifikat algebraic inequality,bukan bentuk normal memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengembangkan a=(a∧b)∨(a∧b′); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengembangkan a=(a∧b)∨(a∧b′) dan memperoleh a≤b iff a∧b′=0 pada unit Order setara annihilation.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan a=(a∧b)∨(a∧b′); • memperoleh a≤b iff a∧b′=0; • dual a′∨b=1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Order setara annihilation: mengembangkan a=(a∧b)∨(a∧b′). Notasi lokal: a∧b′=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Expand a=a∧(b∨b′)=(a∧b)∨(a∧b′). Contoh kerja: Ini sertifikat algebraic inequality,bukan bentuk normal. 2) Jika second term0,a=a∧b;sebaliknya a≤b memaksa a∧b′≤b∧b′=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada universe {1, 2, 3, 4}, A={2}, B={1, 2} memenuhi A∩Bᶜ=∅ sehingga A≤B, sedangkan C={2, 4} memberi C∩Bᶜ={4}≠∅. Latihan: Turunkan A≤B dari dekomposisi A=(A∩B)∪(A∩Bᶜ) dan uji kriterianya pada C.</p>

  <h4>Batas Cakupan</h4>
  <p>Complement b′ selalu relatif pada top 1 dari B; perubahan universe harus dinyatakan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-02A, B32-02B, B32-02C, B32-02D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-02E tentang mengembangkan a=(a∧b)∨(a∧b′), subbab berikut B32-03A (Bukti uniqueness) mengerjakan menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-02E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Complement unik dan De Morgan</h2></summary>
  <p><strong>Catatan:</strong> Uniqueness memakai distributivity, tidak hanya boundedness. Definisi Bab: b, c complements a; involution a↦a′; all operations dalam B. Batas Bab: Jangan menyebut complement unik pada semua complemented lattices.</p>

  <details>
  <summary><h3>A. Bukti uniqueness</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Bukti uniqueness: contoh Setiap langkah diberi alasan distributif/identity memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c dan simetris c=b∧c pada unit Bukti uniqueness.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c; • simetris c=b∧c; • memperoleh b=c</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komplemen a ialah elemen b dengan a∧b=0 dan a∨b=1; komplemen itu tunggal dan pemetaan a↦a′ involutif. Pertanyaan yang dijawab pada unit Bukti uniqueness: menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c. Notasi lokal: b, c complements a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Expand b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c. Contoh kerja: Setiap langkah diberi alasan distributif/identity. 2) Swap b,c untuk c=b∧c,sehingga b=c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({u, v, w}), complement A={u, w} harus {v}; jika C juga complement, maka C=C∩(A∪{v})=C∩{v} sehingga C⊆{v}. Latihan: Tuliskan inklusi sebaliknya dan simpulkan C={v}, lalu pindahkan argumen itu ke simbol ∧ dan ∨.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksistensi complements telah diasumsikan pada Boolean; uniqueness dibuktikan, bukan ditambahkan sebagai aksioma baru.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-01E; Pemakai: B32-03B, B32-03C, B32-03D, B32-03E, B33-12E; Orientasi: Pada B32-03B (Double complement), pembaca perlu memperhatikan a complement a′; bekal dari B32-03A ialah menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-03A→B32-03B dipertahankan: target meminta memperhatikan a complement a′, dan bekal menulis b=b∧(a∨c)=(b∧a)∨(b∧c)=b∧c dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Double complement</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Double complement: contoh 0′=1 dan 1′=0 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memperhatikan a complement a′; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan involusi complement dan pertukaran endpoints dari uniqueness yang telah dibuktikan.</p>

  <h4>Poin bahasan</h4>
  <p>• memperhatikan a complement a′; • memakai uniqueness; • memperoleh (a′)′=a</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Double complement: memperhatikan a complement a′. Notasi lokal: a complement a′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Commutativity memberi a′∧a=0,a′∨a=1. Contoh kerja: 0′=1 dan 1′=0. 2) Uniqueness complement a′ memaksa(a′)′=a;endpoints memberi 0′=1,1′=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A={u} dalam P({u, v}), diperoleh A′={v}, A″={u}, ∅′={u, v}, dan {u, v}′=∅. Latihan: Buktikan a merupakan complement a′ hanya dari persamaan semula, lalu gunakan uniqueness untuk involusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Uniqueness complement dipakai dari unit sebelumnya; contoh dua titik tidak menggantikan bukti simbolik.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-03A; Pemakai: B32-03C, B32-03D; Orientasi: Pada B32-03C (Order reversal), pembaca perlu bila a≤b, maka b′∧a=0; bekal dari B32-03B ialah memperhatikan a complement a′. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-03B→B32-03C dipertahankan: target meminta bila a≤b, maka b′∧a=0, dan bekal memperhatikan a complement a′ dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Order reversal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Order reversal: Complement adalah order anti-isomorphism. Gunakan ilustrasi tersebut untuk bila a≤b, maka b′∧a=0; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan complement merupakan bijeksi pembalik order beserta arah balik implikasinya.</p>

  <h4>Poin bahasan</h4>
  <p>• bila a≤b, maka b′∧a=0; • menyimpulkan b′≤a′; • converse via involution</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Order reversal: bila a≤b, maka b′∧a=0. Notasi lokal: a≤b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Monotonicity memberi b′∧a≤b′∧b=0. Contoh kerja: bila a≤b,maka b′∧a=0; menyimpulkan b′≤a′; converse via involution. 2) Annihilation criterion pada b′ dan a′ memberi b′≤a′;converse dengan involution.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada universe {u, v, w}, A={u}⊆B={u, v} memberi B′={w}⊆A′={v, w}, memperlihatkan arah order berbalik. Latihan: Buktikan converse B′≤A′⇒A≤B menggunakan involusi, lalu cari saksi bila arah complement tidak dibalik.</p>

  <h4>Batas Cakupan</h4>
  <p>B Boolean dan complement relatif pada elemen top tetap; bukan homomorfisme monoton biasa. Batas khusus Order reversal: Complement adalah order anti-isomorphism. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-03A, B32-03B; Pemakai: B32-03D; Orientasi: Pada B32-03D (De Morgan meet), pembaca perlu membuktikan a′∨b′ complement a∧b dengan dua equations; bekal dari B32-03C ialah bila a≤b, maka b′∧a=0. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-03C→B32-03D dipertahankan: target meminta membuktikan a′∨b′ complement a∧b dengan dua equations, dan bekal bila a≤b, maka b′∧a=0 dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. De Morgan meet</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit De Morgan meet: contoh (a∧b)′=a′∨b′ memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membuktikan a′∨b′ complement a∧b dengan dua equations; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hukum De Morgan dengan memeriksa dua syarat complement pada calon hasil.</p>

  <h4>Poin bahasan</h4>
  <p>• membuktikan a′∨b′ complement a∧b dengan dua equations; • uniqueness complement; • dual formula</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit De Morgan meet: membuktikan a′∨b′ complement a∧b dengan dua equations. Notasi lokal: c=a′∨b′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Distribute(a∧b)∧c=(a∧b∧a′)∨(a∧b∧b′)=0. Contoh kerja: (a∧b)′=a′∨b′. 2) Dual expansion(a∧b)∨c=(a∨c)∧(b∨c)=1,sehingga c=(a∧b)′.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A={u, v}, B={v, w} dalam P({u, v, w, z}), (A∩B)′={u, w, z}=A′∪B′. Latihan: Hitung kedua sisi formula dual (A∪B)′=A′∩B′ untuk pasangan yang sama dan verifikasi endpoints.</p>

  <h4>Batas Cakupan</h4>
  <p>Distributivitas Boolean diperlukan dalam pembuktian; tanda prime tidak diperlakukan sebagai operator linear.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-03A, B32-03B, B32-03C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-03D tentang membuktikan a′∨b′ complement a∧b dengan dua equations, subbab berikut B32-03E (Nonuniqueness witness) mengerjakan mengambil atom a di M3 dengan atom b, c lain; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-03D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Nonuniqueness witness</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Nonuniqueness witness: contoh Ini merujuk model kisi33,bukan mengembangkan teori kisi di sini memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil atom a di M3 dengan atom b, c lain; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil atom a di M3 dengan atom b, c lain dan meet0 dan join1 untuk keduanya pada unit Nonuniqueness witness.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil atom a di M3 dengan atom b, c lain; • meet0 dan join1 untuk keduanya; • menunjukkan distributivity hilang</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Nonuniqueness witness: mengambil atom a di M3 dengan atom b, c lain. Notasi lokal: M3 atom a, others b, c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Compute a∧b=a∧c=0 dan a∨b=a∨c=1. Contoh kerja: Ini merujuk model kisi33,bukan mengembangkan teori kisi di sini. 2) Karena b≠c,complements tidak unique dan distributivity hypothesis pada proof uniqueness esensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada M3 dengan atoms a, b, c, kedua b dan c memenuhi a∧b=a∧c=0 serta a∨b=a∨c=1, padahal b≠c. Latihan: Hitung a∧(b∨c) dan (a∧b)∨(a∧c), lalu tunjukkan tepat hipotesis uniqueness yang gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>M3 bukan aljabar Boolean; simbol complement tunggal tidak dipilih sembarang untuk menutupi nonuniqueness.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-03A; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-03E tentang mengambil atom a di M3 dengan atom b, c lain, subbab berikut B32-04A (Dual axioms) mengerjakan menukar tiap identity dan melihat paired axiom; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-03E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 4: Dualitas Boolean</h2></summary>
  <p><strong>Catatan:</strong> Tukar meet/join dan 0/1 sambil menjaga complement. Definisi Bab: B^op reverse order; dual term diperoleh∧↔∨, 0↔1. Batas Bab: Duality theorem struktur, bukan semantics propositional proof system.</p>

  <details>
  <summary><h3>A. Dual axioms</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dual axioms: contoh Complement a sama elemen dalam reverse order memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menukar tiap identity dan melihat paired axiom; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menukar tiap identity dan melihat paired axiom dan menunjukkan B^op tetap Boolean pada unit Dual axioms.</p>

  <h4>Poin bahasan</h4>
  <p>• menukar tiap identity dan melihat paired axiom; • menunjukkan B^op tetap Boolean; • memakai 0≠1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisi dual Bᵒᵖ membalik urutan; bentuk dual diperoleh dengan menukar ∧ dengan ∨ serta 0 dengan 1. Pertanyaan yang dijawab pada unit Dual axioms: menukar tiap identity dan melihat paired axiom. Notasi lokal: Bop reverse order.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Meet_op=join_B,join_op=meet_B,bottom_op=1_B,top_op=0_B. Contoh kerja: Complement a sama elemen dalam reverse order. 2) Aksioma paired lattice/distributif dan complement equations tetap berlaku,jadi Bop Boolean.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Complement a sama elemen dalam reverse order. Penyelesaian: Meet_op=join_B,join_op=meet_B,bottom_op=1_B,top_op=0_B. Pemeriksaan: Aksioma paired lattice/distributif dan complement equations tetap berlaku,jadi Bop Boolean. Latihan: memakai 0≠1.</p>

  <h4>Batas Cakupan</h4>
  <p>B berbatas, distributif, dan berkomplemen, tak trivial; contoh yang menolak salah satu aksioma diberi nama model terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-04B, B32-04C, B32-04D, B32-04E; Orientasi: Pada B32-04B (Menghasilkan identity dual), pembaca perlu mentransformasi absorption dan distributivity; bekal dari B32-04A ialah menukar tiap identity dan melihat paired axiom. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-04A→B32-04B dipertahankan: target meminta mentransformasi absorption dan distributivity, dan bekal menukar tiap identity dan melihat paired axiom dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Menghasilkan identity dual</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Menghasilkan identity dual: contoh Dual a∧1=a ialah a∨0=a memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mentransformasi absorption dan distributivity; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti simbol∧ dengan∨ dan constant1 dengan 0 di kedua sisi dan memeriksa alasannya pada “Menghasilkan identity dual”.</p>

  <h4>Poin bahasan</h4>
  <p>• mentransformasi absorption dan distributivity; • menyatakan identity berlaku universal; • membedakan dual dari complementing variables</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Menghasilkan identity dual: mentransformasi absorption dan distributivity. Notasi lokal: t=a∧1=a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Replace simbol∧ dengan∨ dan constant1 dengan 0 di kedua sisi. Contoh kerja: Dual a∧1=a ialah a∨0=a. 2) Hasil a∨0=a valid di Bop/B;variables tetap sama,bukan diganti complements.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dual a∧1=a ialah a∨0=a. Dual identity A∩U=A ialah A∪∅=A. Untuk A={1}, kedua results{1}. Complement map memetakan inclusion A⊆U ke∅⊆U\A, menukar endpoints, bukan unital hom pada order original. Penyelesaian: Replace simbol∧ dengan∨ dan constant1 dengan 0 di kedua sisi. Pemeriksaan: Hasil a∨0=a valid di Bop/B;variables tetap sama,bukan diganti complements. Latihan: membedakan dual dari complementing variables.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Menghasilkan identity dual": kesimpulan dibatasi pada fokus mentransformasi absorption dan distributivity;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-04A; Pemakai: B32-04C, B32-04E; Orientasi: Pada B32-04C (Anti-isomorphism complement), pembaca perlu menunjukkan (a∨b)′=a′∧b′; bekal dari B32-04B ialah mentransformasi absorption dan distributivity. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-04B→B32-04C dipertahankan: target meminta menunjukkan (a∨b)′=a′∧b′, dan bekal mentransformasi absorption dan distributivity dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Anti-isomorphism complement</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Anti-isomorphism complement: contoh Complement bukan hom Boolean biasa karena menukar0,1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menunjukkan (a∨b)′=a′∧b′; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan (a∨b)′=a′∧b′ dan involution memberi bijection pada unit Anti-isomorphism complement.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan (a∨b)′=a′∧b′; • involution memberi bijection; • menukar bounds</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Anti-isomorphism complement: menunjukkan (a∨b)′=a′∧b′. Notasi lokal: C(a)=a′:B→Bop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) De Morgan memberi C(a∨b)=Ca∧Cb,dan formula dual untuk meet. Contoh kerja: Complement bukan hom Boolean biasa karena menukar0,1. 2) Involution memberi invers sama map;bounds tertukar,jadi anti-isomorphism di order original.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Complement bukan hom Boolean biasa karena menukar0,1. Penyelesaian: De Morgan memberi C(a∨b)=Ca∧Cb,dan formula dual untuk meet. Pemeriksaan: Involution memberi invers sama map;bounds tertukar,jadi anti-isomorphism di order original. Latihan: menukar bounds.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Anti-isomorphism complement": kesimpulan dibatasi pada fokus menunjukkan (a∨b)′=a′∧b′;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-04A, B32-04B; Pemakai: B32-04D, B32-04E; Orientasi: Pada B32-04D (Inequality dual), pembaca perlu membalik a≤b menjadi b′≤a′; bekal dari B32-04C ialah menunjukkan (a∨b)′=a′∧b′. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-04C→B32-04D dipertahankan: target meminta membalik a≤b menjadi b′≤a′, dan bekal menunjukkan (a∨b)′=a′∧b′ dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Inequality dual</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Inequality dual: contoh X⊆Y⇒Yᶜ⊆Xᶜ memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membalik a≤b menjadi b′≤a′; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membalik a≤b menjadi b′≤a′ dan menguji formula pada subsets pada unit Inequality dual.</p>

  <h4>Poin bahasan</h4>
  <p>• membalik a≤b menjadi b′≤a′; • menguji formula pada subsets; • menjaga arah panah</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Inequality dual: membalik a≤b menjadi b′≤a′. Notasi lokal: X⊆Y⊆U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika t∉Y,maka t∉X sehingga U\Y⊆U\X. Contoh kerja: X⊆Y⇒Yᶜ⊆Xᶜ. 2) Reverse inclusion diperoleh dari complement dua kali,menunjukkan direction inequality harus dibalik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: X⊆Y⇒Yᶜ⊆Xᶜ. Dual identity A∩U=A ialah A∪∅=A. Untuk A={1}, kedua results{1}. Complement map memetakan inclusion A⊆U ke∅⊆U\A, menukar endpoints, bukan unital hom pada order original. Penyelesaian: Jika t∉Y,maka t∉X sehingga U\Y⊆U\X. Pemeriksaan: Reverse inclusion diperoleh dari complement dua kali,menunjukkan direction inequality harus dibalik. Latihan: menjaga arah panah. Latihan terhitung: untuk A={1}, B={1,2} pada U={1,2}, inklusi A⊆B memberi Bᶜ=∅⊆{2}=Aᶜ (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Inequality dual": kesimpulan dibatasi pada fokus membalik a≤b menjadi b′≤a′;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-04A, B32-04C; Pemakai: B32-04E; Orientasi: Pada B32-04E (Dual argument audit), pembaca perlu menulis proof satu identity; bekal dari B32-04D ialah membalik a≤b menjadi b′≤a′. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-04D→B32-04E dipertahankan: target meminta menulis proof satu identity, dan bekal membalik a≤b menjadi b′≤a′ dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Dual argument audit</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dual argument audit: contoh Proof uniqueness complement tetap memerlukan distributivity dual memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis proof satu identity; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menulis proof satu identity dan memetakan setiap lemma ke dual pada unit Dual argument audit.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis proof satu identity; • memetakan setiap lemma ke dual; • tidak sekadar mengganti tanda acak</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dual argument audit: menulis proof satu identity. Notasi lokal: b complement a di proof dual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Transform b=b∧(a∨c) menjadi b=b∨(a∧c). Contoh kerja: Proof uniqueness complement tetap memerlukan distributivity dual. 2) Distributivity dual memberi b=(b∨a)∧(b∨c)=b∨c;swap memberi equality,mengecek setiap transformed lemma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proof uniqueness complement tetap memerlukan distributivity dual. Penyelesaian: Transform b=b∧(a∨c) menjadi b=b∨(a∧c). Pemeriksaan: Distributivity dual memberi b=(b∨a)∧(b∨c)=b∨c;swap memberi equality,mengecek setiap transformed lemma. Latihan: tidak sekadar mengganti tanda acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dual argument audit": kesimpulan dibatasi pada fokus menulis proof satu identity;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-04A, B32-04B, B32-04C, B32-04D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-04E tentang menulis proof satu identity, subbab berikut B32-05A (Preservation operasi) mengerjakan menguji f(a∧b), f(a∨b), f0, f1; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-04E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 5: Homomorfisme Boolean</h2></summary>
  <p><strong>Catatan:</strong> Constants dan complement termasuk data preservation. Definisi Bab: f:B→C menjaga∧, ∨, 0, 1; complement terjaga otomatis oleh uniqueness. Batas Bab: Carrier nontrivial kecuali quotient singleton yang ditandai.</p>

  <details>
  <summary><h3>A. Preservation operasi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Preservation operasi: contoh Map constant0 gagal menjaga1 pada C tak trivial memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji f(a∧b), f(a∨b), f0, f1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji f(a∧b), f(a∨b), f0, f1 dan mengembangkan image complement pada unit Preservation operasi.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji f(a∧b), f(a∨b), f0, f1; • mengembangkan image complement; • memperoleh f(a′)=f(a)′</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Homomorfisme Boolean f:B→C mempertahankan ∧,∨,0,1; pelestarian komplemen mengikuti keunikan komplemen. Pertanyaan yang dijawab pada unit Preservation operasi: menguji f(a∧b), f(a∨b), f0, f1. Notasi lokal: f:B→C preserving0, 1, ∧, ∨.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) f(a)∧f(a′)=f0=0 dan f(a)∨f(a′)=f1=1. Contoh kerja: Map constant0 gagal menjaga1 pada C tak trivial. 2) Uniqueness target memberi f(a′)=f(a)′;constant0 map fails f1=1 pada target tak trivial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Map constant0 gagal menjaga1 pada C tak trivial. Penyelesaian: f(a)∧f(a′)=f0=0 dan f(a)∨f(a′)=f1=1. Pemeriksaan: Uniqueness target memberi f(a′)=f(a)′;constant0 map fails f1=1 pada target tak trivial. Latihan: memperoleh f(a′)=f(a)′.</p>

  <h4>Batas Cakupan</h4>
  <p>B berbatas, distributif, dan berkomplemen, tak trivial; contoh yang menolak salah satu aksioma diberi nama model terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-05B, B32-05C, B32-05D, B32-05E; Orientasi: Pada B32-05B (Order monotone), pembaca perlu memakai a∧b=a; bekal dari B32-05A ialah menguji f(a∧b), f(a∨b), f0, f1. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-05A→B32-05B dipertahankan: target meminta memakai a∧b=a, dan bekal menguji f(a∧b), f(a∨b), f0, f1 dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Order monotone</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Order monotone: contoh Monotone saja belum tentu hom Boolean memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai a∧b=a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan f pada a∧b=a dan memeriksa alasannya pada “Order monotone”.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai a∧b=a; • menerapkan f; • memperoleh f(a)≤f(b)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Order monotone: memakai a∧b=a. Notasi lokal: a≤b, f Boolean hom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Apply f pada a∧b=a. Contoh kerja: Monotone saja belum tentu hom Boolean. 2) Equality f(a)∧f(b)=f(a) membuktikan monotone;tidak mengasumsikan converse bagi arbitrary monotone map.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Monotone saja belum tentu hom Boolean. f:P({1, 2})→P({2}), f(A)=A∩{2}. Kernel{∅, {1}} dan image{∅, {2}}. f({1})=f(∅), jadi noninjective, sementara f preserves target-relative complements dan top. Penyelesaian: Apply f pada a∧b=a. Pemeriksaan: Equality f(a)∧f(b)=f(a) membuktikan monotone;tidak mengasumsikan converse bagi arbitrary monotone map. Latihan: memperoleh f(a)≤f(b).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Order monotone": kesimpulan dibatasi pada fokus memakai a∧b=a;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-05A; Pemakai: B32-05C, B32-05D, B32-05E; Orientasi: Pada B32-05C (Kernel ideal awal), pembaca perlu mendefinisikan ker0 f={a:f(a)=0}; bekal dari B32-05B ialah memakai a∧b=a. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-05B→B32-05C dipertahankan: target meminta mendefinisikan ker0 f={a:f(a)=0}, dan bekal memakai a∧b=a dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Kernel ideal awal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Kernel ideal awal: contoh Projection P({1,2})→P({1}) via irisan memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mendefinisikan ker0 f={a:f(a)=0}; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan ker0 f={a:f(a)=0} dan menutup downward dan berhingga joins pada unit Kernel ideal awal.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan ker0 f={a:f(a)=0}; • menutup downward dan berhingga joins; • membedakan kernel pair</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Kernel ideal awal: mendefinisikan ker0 f={a:f(a)=0}. Notasi lokal: I=ker0 f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x≤a∈I,maka f(x)≤f(a)=0,jadi x∈I. Contoh kerja: Projection P({1,2})→P({1}) via irisan. 2) Jika a,b∈I,f(a∨b)=0∨0=0;jadi ideal dengan 0∈I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Projection P({1, 2})→P({1}) via irisan. f:P({1, 2})→P({2}), f(A)=A∩{2}. Penyelesaian: Jika x≤a∈I,maka f(x)≤f(a)=0,jadi x∈I. Pemeriksaan: Jika a,b∈I,f(a∨b)=0∨0=0;jadi ideal dengan 0∈I. Latihan: membedakan kernel pair.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Kernel ideal awal": kesimpulan dibatasi pada fokus mendefinisikan ker0 f={a:f(a)=0};; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-05A, B32-05B; Pemakai: B32-05D, B32-05E; Orientasi: Pada B32-05D (Injective via zero kernel), pembaca perlu menggunakan beda simetris a△b=(a∧b′)∨(a′∧b); bekal dari B32-05C ialah mendefinisikan ker0 f={a:f(a)=0}. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-05C→B32-05D dipertahankan: target meminta menggunakan beda simetris a△b=(a∧b′)∨(a′∧b), dan bekal mendefinisikan ker0 f={a:f(a)=0} dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Injective via zero kernel</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Injective via zero kernel: contoh Ini criterion Boolean,bukan semua lattice hom memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menggunakan beda simetris a△b=(a∧b′)∨(a′∧b); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan beda simetris a△b=(a∧b′)∨(a′∧b) dan f(a)=f(b) membuat image△ nol pada unit Injective via zero kernel.</p>

  <h4>Poin bahasan</h4>
  <p>• menggunakan beda simetris a△b=(a∧b′)∨(a′∧b); • f(a)=f(b) membuat image△ nol; • memperoleh a=b jika ker0={0}</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Injective via zero kernel: menggunakan beda simetris a△b=(a∧b′)∨(a′∧b). Notasi lokal: a△b=(a∧b′)∨(a′∧b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika f(a)=f(b),image beda simetris0. Contoh kerja: Ini criterion Boolean,bukan semua lattice hom. 2) Kernel{0} memaksa a△b=0,sehingga a≤b dan b≤a,memberi injective.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ini criterion Boolean,bukan semua lattice hom. Penyelesaian: Jika f(a)=f(b),image beda simetris0. Pemeriksaan: Kernel{0} memaksa a△b=0,sehingga a≤b dan b≤a,memberi injective. Latihan: memperoleh a=b jika ker0={0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Injective via zero kernel": kesimpulan dibatasi pada fokus menggunakan beda simetris a△b=(a∧b′)∨(a′∧b);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-05A, B32-05B, B32-05C; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-05D tentang menggunakan beda simetris a△b=(a∧b′)∨(a′∧b), subbab berikut B32-05E (Image dan inverse iso) mengerjakan image tertutup konstanta/complement; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-05D dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Image dan inverse iso</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Image dan inverse iso: Relabel universe memberi powerset isomorphism. Gunakan ilustrasi tersebut untuk image tertutup konstanta/complement; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat image tertutup konstanta/complement dan bijective hom invers menjaga operasi pada unit Image dan inverse iso.</p>

  <h4>Poin bahasan</h4>
  <p>• image tertutup konstanta/complement; • bijective hom invers menjaga operasi; • first isomorphism dibangun sesudah quotient</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Image dan inverse iso: image tertutup konstanta/complement. Notasi lokal: Im f dan f bijective.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Images closed operasi/konstanta karena f preserves;complement image f(a′). Contoh kerja: image tertutup konstanta/complement; bijective hom invers menjaga operasi; first isomorphism dibangun sesudah quotient. 2) Untuk invers bijective,pilih u=f(a),v=f(b);f⁻¹(u∧v)=a∧b,dan operations lain serupa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relabel universe memberi powerset isomorphism. f:P({1, 2})→P({2}), f(A)=A∩{2}. Penyelesaian: Images closed operasi/konstanta karena f preserves;complement image f(a′). Pemeriksaan: Untuk invers bijective,pilih u=f(a),v=f(b);f⁻¹(u∧v)=a∧b,dan operations lain serupa. Latihan: first isomorphism dibangun sesudah quotient.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Image dan inverse iso: Relabel universe memberi powerset isomorphism. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-05A, B32-05B, B32-05C; Pemakai: B32-09D; Orientasi: Pada B32-09D (First isomorphism Boolean), pembaca perlu memakai ideal ker0 f; bekal dari B32-05E ialah image tertutup konstanta/complement. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-05E→B32-09D dipertahankan: target meminta memakai ideal ker0 f, dan bekal image tertutup konstanta/complement dipakai dalam alasan review: Kartu lintas-bab menyatakan: Map quotient ke image bijective hom; inverse preservation memberi first isomorphism. Sumber B32-05E (Image dan inverse iso) membahas • image tertutup konstanta/complement; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Subaljabar dan generated structure</h2></summary>
  <p><strong>Catatan:</strong> Subset harus memuat constants dan complement, tidak cukup sublattice. Definisi Bab: S⊆B subalgebra bila 0, 1∈S dan tertutup∧, ∨, ′; 〈A〉 intersection subalgebras yang memuat A. Batas Bab: Tidak mengajarkan normal form semua propositional formulas.</p>

  <details>
  <summary><h3>A. Uji subalgebra powerset</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Uji subalgebra powerset: contoh {∅,{1},{1,2}} bukan subalgebra P({1,2}) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa ketertutupan complement dan joins; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa ketertutupan complement dan joins dan memakai berhingga examples pada unit Uji subalgebra powerset.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa ketertutupan complement dan joins; • memakai berhingga examples; • menolak subset hanya closed gabungan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Subaljabar S⊆B memuat 0,1 dan tertutup terhadap ∧,∨,′; subaljabar yang dibangkitkan A adalah irisan semua subaljabar yang memuat A. Pertanyaan yang dijawab pada unit Uji subalgebra powerset: memeriksa ketertutupan complement dan joins. Notasi lokal: S={∅, {1}, {1, 2}}⊆P({1, 2}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) S closed gabungan/irisan dari chain. Contoh kerja: {∅,{1},{1,2}} bukan subalgebra P({1,2}); uji relasi S={∅, {1}, {1, 2}}⊆P({1, 2}) dan catat asumsi yang dipakai. 2) Complement{1}={2} tidak di S,sehingga S bukan Boolean subalgebra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: {∅,{1},{1,2}} bukan subalgebra P({1,2}). Penyelesaian: S closed gabungan/irisan dari chain. Pemeriksaan: Complement{1}={2} tidak di S,sehingga S bukan Boolean subalgebra. Latihan: menolak subset hanya closed gabungan.</p>

  <h4>Batas Cakupan</h4>
  <p>B berbatas, distributif, dan berkomplemen, tak trivial; contoh yang menolak salah satu aksioma diberi nama model terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-06B, B32-06C, B32-06D, B32-06E; Orientasi: Pada B32-06B (Subalgebra dua elemen), pembaca perlu menunjukkan{0, 1} tertutup; bekal dari B32-06A ialah memeriksa ketertutupan complement dan joins. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-06A→B32-06B dipertahankan: target meminta menunjukkan{0, 1} tertutup, dan bekal memeriksa ketertutupan complement dan joins dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Subalgebra dua elemen</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Subalgebra dua elemen: contoh Pada P({1,2}),top adalah atom di subalgebra{0,1} memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menunjukkan{0, 1} tertutup; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa operation tables0∧1=0, 0∨1=1, 0′=1, 1′=0 dan memeriksa alasannya pada “Subalgebra dua elemen”.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan{0, 1} tertutup; • selalu minimum subalgebra; • membedakan atom B dan atom subalgebra</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Subalgebra dua elemen: menunjukkan{0, 1} tertutup. Notasi lokal: S={0, 1}⊆B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Check operation tables0∧1=0,0∨1=1,0′=1,1′=0. Contoh kerja: Pada P({1,2}),top adalah atom di subalgebra{0,1}. 2) Setiap unital subalgebra memuat0,1,jadi S minimum;atom S adalah 1 meski1 bukan atom B umumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P({1,2}),top adalah atom di subalgebra{0,1}. Penyelesaian: Check operation tables0∧1=0,0∨1=1,0′=1,1′=0. Pemeriksaan: Setiap unital subalgebra memuat0,1,jadi S minimum;atom S adalah 1 meski1 bukan atom B umumnya. Latihan: membedakan atom B dan atom subalgebra.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Subalgebra dua elemen": kesimpulan dibatasi pada fokus menunjukkan{0, 1} tertutup;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-06A; Pemakai: B32-06C, B32-06D, B32-06E; Orientasi: Pada B32-06C (Generated oleh satu elemen), pembaca perlu membentuk subset{0, a, a′, 1}; bekal dari B32-06B ialah menunjukkan{0, 1} tertutup. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-06B→B32-06C dipertahankan: target meminta membentuk subset{0, a, a′, 1}, dan bekal menunjukkan{0, 1} tertutup dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Generated oleh satu elemen</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Generated oleh satu elemen: contoh Jika a tak trivial maka empat elemen berbeda memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membentuk subset{0, a, a′, 1}; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membentuk subset{0, a, a′, 1} dan memeriksa ketertutupan pada unit Generated oleh satu elemen.</p>

  <h4>Poin bahasan</h4>
  <p>• membentuk subset{0, a, a′, 1}; • memeriksa ketertutupan; • mengidentifikasi collision untuk a=0 atau 1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Generated oleh satu elemen: membentuk subset{0, a, a′, 1}. Notasi lokal: S={0, a, a′, 1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Complement swaps pairs dan meet/join a,a′ memberi 0,1;semua pairs closed. Contoh kerja: Jika a tak trivial maka empat elemen berbeda. 2) Jika a≠0,1,empat unsur distinct;semua subalgebra containing a memuat S,sehingga generated.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika a tak trivial maka empat elemen berbeda. Penyelesaian: Complement swaps pairs dan meet/join a,a′ memberi 0,1;semua pairs closed. Pemeriksaan: Jika a≠0,1,empat unsur distinct;semua subalgebra containing a memuat S,sehingga generated. Latihan: mengidentifikasi collision untuk a=0 atau 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Generated oleh satu elemen": kesimpulan dibatasi pada fokus membentuk subset{0, a, a′, 1};; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-06A, B32-06B; Pemakai: B32-06D; Orientasi: Pada B32-06D (Generated finite partition), pembaca perlu memakai blocks hasil intersections a_i atau a_i′ yang nonzero; bekal dari B32-06C ialah membentuk subset{0, a, a′, 1}. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-06C→B32-06D dipertahankan: target meminta memakai blocks hasil intersections a_i atau a_i′ yang nonzero, dan bekal membentuk subset{0, a, a′, 1} dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Generated finite partition</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Generated finite partition: contoh Fokus struktur subalgebra berhingga,bukan teori fungsi/bentuk normal cabang Logika memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai blocks hasil intersections a_i atau a_i′ yang nonzero; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai blocks hasil intersections a_i atau a_i′ yang nonzero dan blocks disjoint join1 pada unit Generated finite partition.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai blocks hasil intersections a_i atau a_i′ yang nonzero; • blocks disjoint join1; • seluruh generated unsur unions blocks</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Generated finite partition: memakai blocks hasil intersections a_i atau a_i′ yang nonzero. Notasi lokal: bε=∧i literal(a_i, ε_i) nonzero blocks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Distinct blocks disjoint karena ada coordinate opposite,dan distributivity memberi join seluruh blocks1. Contoh kerja: Fokus struktur subalgebra berhingga,bukan teori fungsi/bentuk normal cabang Logika. 2) Unions blocks closed Boolean dan memuat generators;setiap generated expression tetap gabungan blocks,sehingga tepat generated subalgebra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fokus struktur subalgebra berhingga, bukan teori fungsi/bentuk normal cabang Logika. Penyelesaian: Distinct blocks disjoint karena ada coordinate opposite,dan distributivity memberi join seluruh blocks1. Pemeriksaan: Unions blocks closed Boolean dan memuat generators;setiap generated expression tetap gabungan blocks,sehingga tepat generated subalgebra. Latihan: seluruh generated unsur unions blocks.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Generated finite partition": kesimpulan dibatasi pada fokus memakai blocks hasil intersections a_i atau a_i′ yang nonzero;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-06A, B32-06B, B32-06C; Pemakai: B32-13C; Orientasi: Pada B32-13C (Subalgebra dari partition), pembaca perlu mengambil unions blocks partition X; bekal dari B32-06D ialah memakai blocks hasil intersections a_i atau a_i′ yang nonzero. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-06D→B32-13C dipertahankan: target meminta mengambil unions blocks partition X, dan bekal memakai blocks hasil intersections a_i atau a_i′ yang nonzero dipakai dalam alasan review: Kartu lintas-bab menyatakan: Blocks generated finite subalgebra pairwise disjoint cover universe, sehingga partition benar. Sumber B32-06D (Generated finite partition) membahas • memakai blocks hasil…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Subalgebra versus ideal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Subalgebra versus ideal: P({1}) sebagai subsets di P({1,2}) adalah ideal,tetapi bukan unital subalgebra. Gunakan ilustrasi tersebut untuk ideal proper tidak memuat 1; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat ideal proper tidak memuat 1 dan subalgebra wajib memuat 1 pada unit Subalgebra versus ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• ideal proper tidak memuat 1; • subalgebra wajib memuat 1; • membedakan kedua notions</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Subalgebra versus ideal: ideal proper tidak memuat 1. Notasi lokal: I proper, S unital subalgebra.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) S harus memuat1,sedangkan1∉I. Contoh kerja: ideal proper tidak memuat1; subalgebra wajib memuat1; membedakan kedua notions; uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Pada P({1,2}),{∅,{1}} downward/join closed tetapi missing top dan complement{2},memberi witness ideal bukan subalgebra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P({1}) sebagai subsets di P({1, 2}) adalah ideal, tetapi bukan unital subalgebra. Penyelesaian: S harus memuat1,sedangkan1∉I. Pemeriksaan: Pada P({1,2}),{∅,{1}} downward/join closed tetapi missing top dan complement{2},memberi witness ideal bukan subalgebra. Latihan: membedakan kedua notions. Latihan terhitung: pada P({1,2}), periksa {∅,{2}} (kunci: ideal karena downward dan join closed, tetapi bukan subaljabar unital karena tidak memuat top {1,2}).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Subalgebra versus ideal: P({1}) sebagai subsets di P({1,2}) adalah ideal,tetapi bukan unital subalgebra. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-06A, B32-06B; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-06E tentang ideal proper tidak memuat 1, subbab berikut B32-07A (Product componentwise) mengerjakan memeriksa axioms per coordinate; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-06E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 7: Product Boolean dan interval</h2></summary>
  <p><strong>Catatan:</strong> Product membuat struktur baru, interval membutuhkan complement relatif. Definisi Bab: B×C componentwise; [0, a] dengan top a dan complement relatif x↦a∧x′. Batas Bab: Interval mungkin singleton bila a=0.</p>

  <details>
  <summary><h3>A. Product componentwise</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Product componentwise: contoh Dua Boolean2 elemen product mempunyai4 elemen memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa axioms per coordinate; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi meet, join, complement per coordinate dan memeriksa alasannya pada “Product componentwise”.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa axioms per coordinate; • konstanta product(0, 0), (1, 1); • complement(a, b)=(a′, b′)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk B×C memakai operasi per koordinat; interval [0,a] memiliki elemen terbesar a dan komplemen relatif x↦a∧x′. Pertanyaan yang dijawab pada unit Product componentwise: memeriksa axioms per coordinate. Notasi lokal: B×C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluate meet,join,complement per coordinate. Contoh kerja: Dua Boolean2 elemen product mempunyai4 elemen; uji relasi b)=(a′, b′) dan catat asumsi yang dipakai. 2) Semua Boolean identities berlaku karena equality tiap coordinate;bottom(0,0),top(1,1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua Boolean2 elemen product mempunyai4 elemen. Pada U={1, 2, 3}, a={1, 2}, splitting S↦(S∩a, S∩{3}) mengirim{2, 3} ke ({2}, {3}). Invers gabungan mengembalikan{2, 3}. Interval[0, a] top a dengan complement relatif{1}↦{2}. Penyelesaian: Evaluate meet,join,complement per coordinate. Pemeriksaan: Semua Boolean identities berlaku karena equality tiap coordinate;bottom(0,0),top(1,1). Latihan: complement(a, b)=(a′, b′).</p>

  <h4>Batas Cakupan</h4>
  <p>B berbatas, distributif, dan berkomplemen, tak trivial; contoh yang menolak salah satu aksioma diberi nama model terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-07B, B32-07C, B32-07D, B32-07E; Orientasi: Pada B32-07B (Projections product), pembaca perlu menunjukkan projections menjaga operasi/konstanta; bekal dari B32-07A ialah memeriksa axioms per coordinate. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-07A→B32-07B dipertahankan: target meminta menunjukkan projections menjaga operasi/konstanta, dan bekal memeriksa axioms per coordinate dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Projections product</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Projections product: contoh b↦(b,0) tidak menjaga1 bila C tak trivial memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menunjukkan projections menjaga operasi/konstanta; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan projections menjaga operasi/konstanta dan menentukan zero kernels pada unit Projections product.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan projections menjaga operasi/konstanta; • menentukan zero kernels; • membedakan embeddings tanpa unit</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Projections product: menunjukkan projections menjaga operasi/konstanta. Notasi lokal: πB:B×C→B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) πB((x,y)∧(u,v))=x∧u dan formulas lain serupa. Contoh kerja: b↦(b,0) tidak menjaga1 bila C tak trivial. 2) Kernel0={0}×C;embedding b↦(b,0) fails top ketika C tak trivial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: b↦(b,0) tidak menjaga1 bila C tak trivial. Penyelesaian: πB((x,y)∧(u,v))=x∧u dan formulas lain serupa. Pemeriksaan: Kernel0={0}×C;embedding b↦(b,0) fails top ketika C tak trivial. Latihan: membedakan embeddings tanpa unit. Latihan terhitung: untuk B=C=aljabar Boolean dua unsur, hitung πB((1,0)∧(1,1)) (kunci: 1). Latihan terhitung: kernel proyeksi πB pada B×C ialah {0}×C (kunci). Fokus khas subbab: memeriksa proyeksi koordinat pertama pada produk dua aljabar Boolean, menunjukkan kernelnya berbentuk {0}×C dan bahwa penyisipan b↦(b,0) gugur sebagai peta unital begitu faktor kedua tidak trivial.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Projections product": kesimpulan dibatasi pada fokus menunjukkan projections menjaga operasi/konstanta;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-07A; Pemakai: B32-07D, B32-07E; Orientasi: Pada B32-07D (Splitting oleh elemen), pembaca perlu memetakan x↦(x∧a, x∧a′); bekal dari B32-07B ialah menunjukkan projections menjaga operasi/konstanta. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-07B→B32-07D dipertahankan: target meminta memetakan x↦(x∧a, x∧a′), dan bekal menunjukkan projections menjaga operasi/konstanta dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Interval Boolean</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Interval Boolean: contoh Pada powerset,[0,A]≅P(A) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membatasi meet/join pada≤a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membatasi meet/join pada≤a dan menguji komplemen relatif x∧(a∧x′)=0, x∨(a∧x′)=a pada unit Interval Boolean.</p>

  <h4>Poin bahasan</h4>
  <p>• membatasi meet/join pada≤a; • menguji komplemen relatif x∧(a∧x′)=0, x∨(a∧x′)=a; • identity top relatif</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Interval Boolean: membatasi meet/join pada≤a. Notasi lokal: x≤a, komplemen relatif r=a∧x′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) x∧r=0 dan r≤a. Contoh kerja: Pada powerset,[0,A]≅P(A). 2) x∨r=(x∨a)∧(x∨x′)=a∧1=a,sehingga[0,a] Boolean dengan relative top a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada powerset, [0, A]≅P(A). Invers gabungan mengembalikan{2, 3}. Penyelesaian: x∧r=0 dan r≤a. Pemeriksaan: x∨r=(x∨a)∧(x∨x′)=a∧1=a,sehingga[0,a] Boolean dengan relative top a. Latihan: identity top relatif. Latihan terhitung: pada P({1,2,3}) dengan A={1,2}, interval [0,A] mempunyai tepat 4 unsur dengan top relatif A (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Interval Boolean": kesimpulan dibatasi pada fokus membatasi meet/join pada≤a;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-07A; Pemakai: B32-07D, B32-07E; Orientasi: Pada B32-07D (Splitting oleh elemen), pembaca perlu memetakan x↦(x∧a, x∧a′); bekal dari B32-07C ialah membatasi meet/join pada≤a. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-07C→B32-07D dipertahankan: target meminta memetakan x↦(x∧a, x∧a′), dan bekal membatasi meet/join pada≤a dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Splitting oleh elemen</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Splitting oleh elemen: contoh B≅[0,a]×[0,a′] memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memetakan x↦(x∧a, x∧a′); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan x↦(x∧a, x∧a′) dan invers(u, v)↦u∨v pada unit Splitting oleh elemen.</p>

  <h4>Poin bahasan</h4>
  <p>• memetakan x↦(x∧a, x∧a′); • invers(u, v)↦u∨v; • memakai distributivity dan disjointness</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Splitting oleh elemen: memetakan x↦(x∧a, x∧a′). Notasi lokal: F(x)=(x∧a, x∧a′).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Invers G(u,v)=u∨v memberi GFx=x∧(a∨a′)=x. Contoh kerja: B≅[0,a]×[0,a′]; uji relasi x↦(x∧a, x∧a′) dan catat asumsi yang dipakai. 2) FGu,v=(u,v) karena cross meets0 dan u≤a,v≤a′;operations preserved coordinatewise.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: B≅[0, a]×[0, a′]. Invers gabungan mengembalikan{2, 3}. Penyelesaian: Invers G(u,v)=u∨v memberi GFx=x∧(a∨a′)=x. Pemeriksaan: FGu,v=(u,v) karena cross meets0 dan u≤a,v≤a′;operations preserved coordinatewise. Latihan: memakai distributivity dan disjointness.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Splitting oleh elemen": kesimpulan dibatasi pada fokus memetakan x↦(x∧a, x∧a′);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-07A, B32-07B, B32-07C; Pemakai: B32-07E; Orientasi: Pada B32-07E (Counting product finite), pembaca perlu menghitung cardinality product; bekal dari B32-07D ialah memetakan x↦(x∧a, x∧a′). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-07D→B32-07E dipertahankan: target meminta menghitung cardinality product, dan bekal memetakan x↦(x∧a, x∧a′) dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Counting product finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Counting product finite: contoh P(X⊔Y)≅P(X)×P(Y) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung cardinality product; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung cardinality serta atom product Boolean melalui pemisahan universe disjoint.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung cardinality product; • atom berasal satu coordinate; • menghubungkan dua disjoint universes</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Counting product finite: menghitung cardinality product. Notasi lokal: Berhingga B, C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Product himpunan pembawa cardinality∣B∣∣C∣. Contoh kerja: P(X⊔Y)≅P(X)×P(Y); uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Nonzero atom product harus exactly satu coordinate nonzero atom;power sets disjoint universes memberi restriction bijection.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk X={p, q}, Y={r}, peta pembatasan S↦(S∩X, S∩Y) memberi bijeksi 8 subsets X⊔Y dengan 4·2 pasangan subsets. Latihan: Tentukan atoms pada product P(X)×P(Y) dan jelaskan mengapa satu atom hanya nonzero pada satu komponen.</p>

  <h4>Batas Cakupan</h4>
  <p>X, Y berhingga dan disjoint pada perhitungan 8=4·2; jika tidak disjoint harus memakai tagged disjoint gabungan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-07A, B32-07B, B32-07C, B32-07D; Pemakai: B32-13A; Orientasi: Pada B32-13A (Ukuran yang mungkin), pembaca perlu menghitung subsets atom; bekal dari B32-07E ialah menghitung cardinality product. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-07E→B32-13A dipertahankan: target meminta menghitung subsets atom, dan bekal menghitung cardinality product dipakai dalam alasan review: Kartu lintas-bab menyatakan: Counting powerset product sesuai splitting disjoint universes dan memberi faktor2 per atom. Sumber B32-07E (Counting product finite) membahas • menghitung cardinality product; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 8: Ideal Boolean</h2></summary>
  <p><strong>Catatan:</strong> Ideal mengkode bagian yang akan dinolkan pada quotient. Definisi Bab: I nonempty, downward closed dan closed finite joins; principal↓a={x:x≤a}. Batas Bab: Proper iff1∉I; zero ideal{0} diperbolehkan.</p>

  <details>
  <summary><h3>A. Membuktikan ideal utama</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Membuktikan ideal utama: contoh ↓{1} pada P({1,2})={∅,{1}} memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai monotonicity join di bawah a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai monotonicity join di bawah a dan downward ketertutupan pada unit Membuktikan ideal utama.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai monotonicity join di bawah a; • downward ketertutupan; • menunjukkan a generator</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ideal Boolean tak kosong bersifat tertutup ke bawah dan terhadap gabungan berhingga; ideal utama yang dibangkitkan a ialah ↓a={x:x≤a}. Pertanyaan yang dijawab pada unit Membuktikan ideal utama: memakai monotonicity join di bawah a. Notasi lokal: ↓a={x:x≤a}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika y≤x≤a,maka y≤a. Contoh kerja: ↓{1} pada P({1,2})={∅,{1}}. 2) Jika x,y≤a,least-upper-bound property memberi x∨y≤a;0 ada,sehingga ideal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ↓{1} pada P({1, 2})={∅, {1}}. Di P({1, 2}), I=↓{1}, J=↓{2}. Gabungan{∅, {1}, {2}} bukan ideal karena join singletons top missing. Ideal generated gabungan seluruh P({1, 2}), sedangkan irisan{∅}. Penyelesaian: Jika y≤x≤a,maka y≤a. Pemeriksaan: Jika x,y≤a,least-upper-bound property memberi x∨y≤a;0 ada,sehingga ideal. Latihan: menunjukkan a generator.</p>

  <h4>Batas Cakupan</h4>
  <p>B berbatas, distributif, dan berkomplemen, tak trivial; contoh yang menolak salah satu aksioma diberi nama model terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-08B, B32-08C, B32-08D, B32-08E; Orientasi: Pada B32-08B (Sum ideal generated), pembaca perlu mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators; bekal dari B32-08A ialah memakai monotonicity join di bawah a. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-08A→B32-08B dipertahankan: target meminta mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators, dan bekal memakai monotonicity join di bawah a dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Sum ideal generated</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Sum ideal generated: contoh Dua distinct principal ideals dapat punya gabungan bukan ideal memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators dan membuktikan least ideal pada unit Sum ideal generated.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators; • membuktikan least ideal; • tidak memakai gabungan sembarang</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Sum ideal generated: mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators. Notasi lokal: 〈I∪J〉={x:x≤i∨j, i∈I, j∈J}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Downward ketertutupan immediate;join dua members berbatas join i-parts dan j-parts. Contoh kerja: Dua distinct principal ideals dapat punya gabungan bukan ideal; uji relasi 〈I∪J〉={x:x≤i∨j, i∈I, j∈J} dan catat asumsi yang dipakai. 2) Setiap ideal containing I,J memuat semua such x,sehingga least;plain gabungan dapat missing i∨j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua distinct principal ideals dapat punya gabungan bukan ideal. Penyelesaian: Downward ketertutupan immediate;join dua members berbatas join i-parts dan j-parts. Pemeriksaan: Setiap ideal containing I,J memuat semua such x,sehingga least;plain gabungan dapat missing i∨j. Latihan: tidak memakai gabungan sembarang.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Sum ideal generated": kesimpulan dibatasi pada fokus mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-08A; Pemakai: B32-08C, B32-08E; Orientasi: Pada B32-08C (Intersection ideal), pembaca perlu memeriksa 0 dan dua ketertutupan conditions; bekal dari B32-08B ialah mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-08B→B32-08C dipertahankan: target meminta memeriksa 0 dan dua ketertutupan conditions, dan bekal mendefinisikan join ideal sebagai downward ketertutupan berhingga joins generators dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Intersection ideal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Intersection ideal: contoh Berhingga B setiap ideal principal dengan generator join semua unsur memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memeriksa 0 dan dua ketertutupan conditions; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa 0 dan dua ketertutupan conditions dan arbitrary irisan ideal pada unit Intersection ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• memeriksa 0 dan dua ketertutupan conditions; • arbitrary irisan ideal; • memberi largest ideal B</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Intersection ideal: memeriksa 0 dan dua ketertutupan conditions. Notasi lokal: Family ideals Ii.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Irisan memuat0 dan ketertutupan downward/join berlaku di setiap Ii. Contoh kerja: Berhingga B setiap ideal principal dengan generator join semua unsur. 2) Berhingga ideal I mempunyai s=∨I∈I,dengan I=↓s;empty irisan family didefinisikan B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berhingga B setiap ideal principal dengan generator join semua unsur. Penyelesaian: Irisan memuat0 dan ketertutupan downward/join berlaku di setiap Ii. Pemeriksaan: Berhingga ideal I mempunyai s=∨I∈I,dengan I=↓s;empty irisan family didefinisikan B. Latihan: memberi largest ideal B.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Intersection ideal": kesimpulan dibatasi pada fokus memeriksa 0 dan dua ketertutupan conditions;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-08A, B32-08B; Pemakai: B32-08E; Orientasi: Pada B32-08E (Preimage ideal), pembaca perlu untuk hom f dan ideal J target, membuktikan f⁻¹J downward dan join closed; bekal dari B32-08C ialah memeriksa 0 dan dua ketertutupan conditions. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-08C→B32-08E dipertahankan: target meminta untuk hom f dan ideal J target, membuktikan f⁻¹J downward dan join closed, dan bekal memeriksa 0 dan dua ketertutupan conditions dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Ideal tidak closed complement</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Ideal tidak closed complement: ↓{1} tidak memuat complement{2}. Gunakan ilustrasi tersebut untuk jika a dan a′ sama-sama di ideal maka 1 masuk; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat jika a dan a′ sama-sama di ideal maka 1 masuk dan proper ideal tidak demikian pada unit Ideal tidak closed complement.</p>

  <h4>Poin bahasan</h4>
  <p>• jika a dan a′ sama-sama di ideal maka 1 masuk; • proper ideal tidak demikian; • memberi witness</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Ideal tidak closed complement: jika a dan a′ sama-sama di ideal maka 1 masuk. Notasi lokal: a, a′∈I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Join ketertutupan memberi 1=a∨a′∈I. Contoh kerja: jika a dan a′ sama-sama di ideal maka1 masuk; proper ideal tidak demikian; memberi witness. 2) Downward ketertutupan kemudian I=B;jadi proper ideal tidak dapat closed complement.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ↓{1} tidak memuat complement{2}. Di P({1, 2}), I=↓{1}, J=↓{2}. Gabungan{∅, {1}, {2}} bukan ideal karena join singletons top missing. Ideal generated gabungan seluruh P({1, 2}), sedangkan irisan{∅}. Penyelesaian: Join ketertutupan memberi 1=a∨a′∈I. Pemeriksaan: Downward ketertutupan kemudian I=B;jadi proper ideal tidak dapat closed complement. Latihan: memberi witness.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Ideal tidak closed complement: ↓{1} tidak memuat complement{2}. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-08A; Pemakai: B32-10A; Orientasi: Pada B32-10A (Dual ideal menjadi filter), pembaca perlu memetakan I ke{a′:a∈I}; bekal dari B32-08D ialah jika a dan a′ sama-sama di ideal maka 1 masuk. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-08D→B32-10A dipertahankan: target meminta memetakan I ke{a′:a∈I}, dan bekal jika a dan a′ sama-sama di ideal maka 1 masuk dipakai dalam alasan review: Kartu lintas-bab menyatakan: Proper ideal tidak memuat complementary pair; dual filter tidak memuat0. Sumber B32-08D (Ideal tidak closed complement) membahas • jika a dan a′ sama-sama di ideal maka 1 masuk; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Preimage ideal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Preimage ideal: Kernel pair berbeda dari set zero kernel. Gunakan ilustrasi tersebut untuk untuk hom f dan ideal J target, membuktikan f⁻¹J downward dan join closed; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk hom f dan ideal J target, membuktikan f⁻¹J downward dan join closed dan unital menjaga properness pada unit Preimage ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk hom f dan ideal J target, membuktikan f⁻¹J downward dan join closed; • unital menjaga properness; • kernel muncul saat J={0}</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Preimage ideal: untuk hom f dan ideal J target, membuktikan f⁻¹J downward dan join closed. Notasi lokal: f:B→C, J ideal C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika x≤y dan fy∈J,fx≤fy memberi fx∈J;join ketertutupan dari f(a∨b)=fa∨fb. Contoh kerja: untuk hom f dan ideal J target,membuktikan f⁻¹J downward dan join closed; unital menjaga properness; kernel muncul saat J={0}. 2) Jika J proper,1∉J dan f1=1 membuat preimage proper;J={0} memberi zero kernel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk hom f dan ideal J target,membuktikan f⁻¹J downward dan join closed; unital menjaga properness; kernel muncul saat J={0}. Penyelesaian: Jika x≤y dan fy∈J,fx≤fy memberi fx∈J;join ketertutupan dari f(a∨b)=fa∨fb. Pemeriksaan: Jika J proper,1∉J dan f1=1 membuat preimage proper;J={0} memberi zero kernel. Latihan: kernel muncul saat J={0}.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Preimage ideal: Kernel pair berbeda dari set zero kernel. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-08A, B32-08B, B32-08C; Pemakai: B32-09D; Orientasi: Pada B32-09D (First isomorphism Boolean), pembaca perlu memakai ideal ker0 f; bekal dari B32-08E ialah untuk hom f dan ideal J target, membuktikan f⁻¹J downward dan join closed. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-08E→B32-09D dipertahankan: target meminta memakai ideal ker0 f, dan bekal untuk hom f dan ideal J target, membuktikan f⁻¹J downward dan join closed dipakai dalam alasan review: Kartu lintas-bab menyatakan: Zero kernel preimage{0} adalah ideal sehingga quotient first iso dapat dibentuk. Sumber B32-08E (Preimage ideal) membahas • untuk hom f dan ideal J target, membuktikan f⁻¹J…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 9: Quotient Boolean melalui symmetric difference</h2></summary>
  <p><strong>Catatan:</strong> Relasi equivalence diturunkan dari ideal sebelum menulis operasi kelas. Definisi Bab: a△b=(a∧b′)∨(a′∧b); a~I b iff a△b∈I. Batas Bab: Quotient B/I singleton bila I=B, diizinkan khusus sebagai degenerasi.</p>

  <details>
  <summary><h3>A. Equivalence modulo ideal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Equivalence modulo ideal: contoh Triangle inequality terbukti via splitting menurut b,b′ memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai a△a=0 dan symmetry; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai a△a=0 dan symmetry dan inequality a△c≤(a△b)∨(b△c) pada unit Equivalence modulo ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai a△a=0 dan symmetry; • inequality a△c≤(a△b)∨(b△c); • memperoleh transitivitas</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Beda simetris a△b=(a∧b′)∨(a′∧b); kongruensi modulo ideal I ditentukan oleh a~_I b jika dan hanya jika a△b∈I. Pertanyaan yang dijawab pada unit Equivalence modulo ideal: memakai a△a=0 dan symmetry. Notasi lokal: a~b iff a△b∈I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Difference refleksif0 dan symmetric;split menurut b,b′ memberi a△c≤(a△b)∨(b△c). Contoh kerja: Triangle inequality terbukti via splitting menurut b,b′. 2) Join/downward ketertutupan I memberi transitivitas ketika kedua differences masuk I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Triangle inequality terbukti via splitting menurut b,b′. Penyelesaian: Difference refleksif0 dan symmetric;split menurut b,b′ memberi a△c≤(a△b)∨(b△c). Pemeriksaan: Join/downward ketertutupan I memberi transitivitas ketika kedua differences masuk I. Latihan: memperoleh transitivitas.</p>

  <h4>Batas Cakupan</h4>
  <p>I ideal Boolean; I=B menghasilkan quotient singleton yang diizinkan sebagai degenerasi, B asal tak trivial.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-09B, B32-09C, B32-09D, B32-09E; Orientasi: Pada B32-09B (Compatibility operasi quotient), pembaca perlu memakai (a∧c)△(b∧d)≤(a△b)∨(c△d); bekal dari B32-09A ialah memakai a△a=0 dan symmetry. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-09A→B32-09B dipertahankan: target meminta memakai (a∧c)△(b∧d)≤(a△b)∨(c△d), dan bekal memakai a△a=0 dan symmetry dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Compatibility operasi quotient</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Compatibility operasi quotient: contoh Ideality membuat operasi kelas bebas wakil memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai (a∧c)△(b∧d)≤(a△b)∨(c△d); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai (a∧c)△(b∧d)≤(a△b)∨(c△d) dan dual untuk join pada unit Compatibility operasi quotient.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai (a∧c)△(b∧d)≤(a△b)∨(c△d); • dual untuk join; • complement difference=a△b</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Compatibility operasi quotient: memakai (a∧c)△(b∧d)≤(a△b)∨(c△d). Notasi lokal: a~b, c~d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Change satu input: (a∧c)△(b∧c)≤a△b,lalu(c△d) mengontrol input kedua. Contoh kerja: Ideality membuat operasi kelas bebas wakil. 2) Triangle inequality memberi combined bound;complement difference sama dan join via De Morgan,sehingga congruence.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ideality membuat operasi kelas bebas wakil. Quotient P({1, 2, 3}) oleh I=P({1}) mempunyai four classes indexed∅, {2}, {3}, {2, 3}. Setiap class berisi pasangan S, S∪{1}. Check beda simetris pasangan{2}, {1, 2}={1} masuk I. Penyelesaian: Change satu input: (a∧c)△(b∧c)≤a△b,lalu(c△d) mengontrol input kedua. Pemeriksaan: Triangle inequality memberi combined bound;complement difference sama dan join via De Morgan,sehingga congruence. Latihan: complement difference=a△b.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Compatibility operasi quotient": kesimpulan dibatasi pada fokus memakai (a∧c)△(b∧d)≤(a△b)∨(c△d);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-09A; Pemakai: B32-09C, B32-09D, B32-09E; Orientasi: Pada B32-09C (Projection dan zero class), pembaca perlu mendefinisikan q(a)=[a]; bekal dari B32-09B ialah memakai (a∧c)△(b∧d)≤(a△b)∨(c△d). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-09B→B32-09C dipertahankan: target meminta mendefinisikan q(a)=[a], dan bekal memakai (a∧c)△(b∧d)≤(a△b)∨(c△d) dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Projection dan zero class</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Projection dan zero class: contoh B/{0}≅B,sementara B/B singleton memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mendefinisikan q(a)=[a]; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan operations kelas dengan representatives, compatibility memberi independence dan memeriksa alasannya pada “Projection dan zero class”.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan q(a)=[a]; • menjaga operations dan konstanta; • [a]=[0] iff a∈I</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Projection dan zero class: mendefinisikan q(a)=[a]. Notasi lokal: q(a)=[a]I.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan operations kelas dengan representatives,compatibility memberi independence. Contoh kerja: B/{0}≅B,sementara B/B singleton. 2) q preserves konstanta/operations dan[a]=[0] iff a△0=a∈I;I=B menghasilkan singleton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: B/{0}≅B, sementara B/B singleton. Quotient P({1, 2, 3}) oleh I=P({1}) mempunyai four classes indexed∅, {2}, {3}, {2, 3}. Setiap class berisi pasangan S, S∪{1}. Check beda simetris pasangan{2}, {1, 2}={1} masuk I. Penyelesaian: Definisikan operations kelas dengan representatives,compatibility memberi independence. Pemeriksaan: q preserves konstanta/operations dan[a]=[0] iff a△0=a∈I;I=B menghasilkan singleton. Latihan: [a]=[0] iff a∈I. Latihan terhitung: pada quotient yang sama, [{2,3}]△[{3}]=[{2}] sebab {2,3}△{3}={2} (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Projection dan zero class": kesimpulan dibatasi pada fokus mendefinisikan q(a)=[a];; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-09A, B32-09B; Pemakai: B32-09D, B32-09E; Orientasi: Pada B32-09D (First isomorphism Boolean), pembaca perlu memakai ideal ker0 f; bekal dari B32-09C ialah mendefinisikan q(a)=[a]. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-09C→B32-09D dipertahankan: target meminta memakai ideal ker0 f, dan bekal mendefinisikan q(a)=[a] dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. First isomorphism Boolean</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit First isomorphism Boolean: contoh Irisan projection P({1,2}) ke P({2}) menghapus atom1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai ideal ker0 f; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai ideal ker0 f dan f(a)=f(b) iff a△b∈ker pada unit First isomorphism Boolean.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai ideal ker0 f; • f(a)=f(b) iff a△b∈ker; • quotient map ke image bijective hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit First isomorphism Boolean: memakai ideal ker0 f. Notasi lokal: f̄:B/ker0f→Im f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Map[a]↦fa well-defined karena f(a△b)=0 iff fa=fb. Contoh kerja: Irisan projection P({1,2}) ke P({2}) menghapus atom1. 2) Map injective,onto image dan menjaga operations;invers bijective hom memberi iso.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Irisan projection P({1,2}) ke P({2}) menghapus atom1. Penyelesaian: Map[a]↦fa well-defined karena f(a△b)=0 iff fa=fb. Pemeriksaan: Map injective,onto image dan menjaga operations;invers bijective hom memberi iso. Latihan: quotient map ke image bijective hom.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "First isomorphism Boolean": kesimpulan dibatasi pada fokus memakai ideal ker0 f;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-05E, B32-08E, B32-09A, B32-09B, B32-09C; Pemakai: B32-09E; Orientasi: Pada B32-09E (Quotient powerset), pembaca perlu untuk I=P(A) di P(X), map[S]↦S\A; bekal dari B32-09D ialah memakai ideal ker0 f. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-09D→B32-09E dipertahankan: target meminta untuk I=P(A) di P(X), map[S]↦S\A, dan bekal memakai ideal ker0 f dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Quotient powerset</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Quotient powerset: X={1,2,3},A={1} memberi quotient4 elemen. Gunakan ilustrasi tersebut untuk untuk I=P(A) di P(X), map[S]↦S\A; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat untuk I=P(A) di P(X), map[S]↦S\A dan memeriksa kernel dan onto pada unit Quotient powerset.</p>

  <h4>Poin bahasan</h4>
  <p>• untuk I=P(A) di P(X), map[S]↦S\A; • memeriksa kernel dan onto; • memperoleh P(X)/I≅P(X\A)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Quotient powerset: untuk I=P(A) di P(X), map[S]↦S\A. Notasi lokal: I=P(A)⊆P(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) r(S)=S\A preserves Boolean operations relatif X\A dan onto. Contoh kerja: untuk I=P(A) di P(X),map[S]↦S\A; memeriksa kernel dan onto; memperoleh P(X)/I≅P(X\A). 2) rS=rT iff S△T⊆A,sehingga class map[S]↦S\A well-defined bijective.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk I=P(A) di P(X),map[S]↦S\A; memeriksa kernel dan onto; memperoleh P(X)/I≅P(X\A). Penyelesaian: r(S)=S\A preserves Boolean operations relatif X\A dan onto. Pemeriksaan: rS=rT iff S△T⊆A,sehingga class map[S]↦S\A well-defined bijective. Latihan: memperoleh P(X)/I≅P(X\A).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Quotient powerset: X={1,2,3},A={1} memberi quotient4 elemen. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-09A, B32-09B, B32-09C, B32-09D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-09E tentang untuk I=P(A) di P(X), map[S]↦S\A, subbab berikut B32-10A (Dual ideal menjadi filter) mengerjakan memetakan I ke{a′:a∈I}; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-09E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 10: Filter dan maximal ideal finite</h2></summary>
  <p><strong>Catatan:</strong> Duality ideal/filter dipakai secara finite, tanpa ultrafilter lemma infinite. Definisi Bab: F upward closed, nonempty, finite meets; principal↑a; proper iff0∉F. Batas Bab: Maximal ideal/ultrafilter classification di bab ini hanya finite B.</p>

  <details>
  <summary><h3>A. Dual ideal menjadi filter</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dual ideal menjadi filter: contoh Complement-unsur image bukan set-theoretic difference B\I umumnya memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memetakan I ke{a′:a∈I}; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan I ke{a′:a∈I} dan De Morgan menukar ketertutupan pada unit Dual ideal menjadi filter.</p>

  <h4>Poin bahasan</h4>
  <p>• memetakan I ke{a′:a∈I}; • De Morgan menukar ketertutupan; • properness terjaga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter tak kosong tertutup ke atas dan terhadap irisan berhingga; filter utama ↑a, dan filter proper tidak memuat 0. Pertanyaan yang dijawab pada unit Dual ideal menjadi filter: memetakan I ke{a′:a∈I}. Notasi lokal: F={a′:a∈I}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pembalikan urutan converts downward ketertutupan menjadi upward ketertutupan. Contoh kerja: Complement-unsur image bukan set-theoretic difference B\I umumnya. 2) De Morgan converts berhingga joins menjadi meets;1=0′∈F dan 0∈F iff1∈I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Complement-unsur image bukan set-theoretic difference B\I umumnya. Penyelesaian: Pembalikan urutan converts downward ketertutupan menjadi upward ketertutupan. Pemeriksaan: De Morgan converts berhingga joins menjadi meets;1=0′∈F dan 0∈F iff1∈I. Latihan: properness terjaga.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga tak trivial untuk classification; sets pada powerset examples berhingga; semua hom unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-08D; Pemakai: B32-10B, B32-10C, B32-10D, B32-10E; Orientasi: Pada B32-10B (Principal filter finite), pembaca perlu mengambil meet semua members berhingga filter; bekal dari B32-10A ialah memetakan I ke{a′:a∈I}. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-10A→B32-10B dipertahankan: target meminta mengambil meet semua members berhingga filter, dan bekal memetakan I ke{a′:a∈I} dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Principal filter finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Principal filter finite: contoh Pada P(X),↑A={S:A⊆S} memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil meet semua members berhingga filter; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil meet semua members berhingga filter dan menunjukkan F=↑a pada unit Principal filter finite.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil meet semua members berhingga filter; • menunjukkan F=↑a; • proper iff a≠0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Principal filter finite: mengambil meet semua members berhingga filter. Notasi lokal: Berhingga filter F, a=∧F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Berhingga meet ketertutupan memberi a∈F. Contoh kerja: Pada P(X),↑A={S:A⊆S}. 2) Definition meet memberi setiap x∈F above a,dan upward ketertutupan memberi semua↑a masuk F;proper iff a≠0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P(X), ↑A={S:A⊆S}. Pada P({1, 2, 3}), filter↑{2} berisi{2}, {1, 2}, {2, 3}, U. Ini ultrafilter karena singleton atom{2}. Maximal ideal pasangannya consists subsets{1, 3}, dan evaluation membership2 memberi quotient2. Penyelesaian: Berhingga meet ketertutupan memberi a∈F. Pemeriksaan: Definition meet memberi setiap x∈F above a,dan upward ketertutupan memberi semua↑a masuk F;proper iff a≠0. Latihan: proper iff a≠0.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Principal filter finite": kesimpulan dibatasi pada fokus mengambil meet semua members berhingga filter;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-10A; Pemakai: B32-10C, B32-10D, B32-10E; Orientasi: Pada B32-10C (Ultrafilter atom), pembaca perlu menunjukkan↑p untuk atom p proper maximal filter; bekal dari B32-10B ialah mengambil meet semua members berhingga filter. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-10B→B32-10C dipertahankan: target meminta menunjukkan↑p untuk atom p proper maximal filter, dan bekal mengambil meet semua members berhingga filter dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Ultrafilter atom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Ultrafilter atom: contoh Pada powerset,filters ini memilih satu point memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menunjukkan↑p untuk atom p proper maximal filter; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan↑p untuk atom p proper maximal filter dan setiap larger proper filter impossible pada unit Ultrafilter atom.</p>

  <h4>Poin bahasan</h4>
  <p>• menunjukkan↑p untuk atom p proper maximal filter; • setiap larger proper filter impossible; • converse berhingga minimal generator atom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Ultrafilter atom: menunjukkan↑p untuk atom p proper maximal filter. Notasi lokal: p atom, F=↑p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk tiap x,split p=(p∧x)∨(p∧x′);exactly satu term p,sehingga x atau x′∈F. Contoh kerja: Pada powerset,filters ini memilih satu point. 2) Larger proper filter tidak boleh menambahkan missing x karena x′ sudah ada;converse berhingga F=↑a maximal memaksa a atom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada powerset,filters ini memilih satu point. Penyelesaian: Untuk tiap x,split p=(p∧x)∨(p∧x′);exactly satu term p,sehingga x atau x′∈F. Pemeriksaan: Larger proper filter tidak boleh menambahkan missing x karena x′ sudah ada;converse berhingga F=↑a maximal memaksa a atom. Latihan: converse berhingga minimal generator atom.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Ultrafilter atom": kesimpulan dibatasi pada fokus menunjukkan↑p untuk atom p proper maximal filter;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-10A, B32-10B; Pemakai: B32-10D; Orientasi: Pada B32-10D (Maximal ideal finite), pembaca perlu menghubungkan complement filter ke maximal ideal; bekal dari B32-10C ialah menunjukkan↑p untuk atom p proper maximal filter. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-10C→B32-10D dipertahankan: target meminta menghubungkan complement filter ke maximal ideal, dan bekal menunjukkan↑p untuk atom p proper maximal filter dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Maximal ideal finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Maximal ideal finite: contoh I_p pada P(X) semua subsets yang tidak memuat p memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghubungkan complement filter ke maximal ideal; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghubungkan complement filter ke maximal ideal dan memperoleh I_p={x:p tidak≤x} pada unit Maximal ideal finite.</p>

  <h4>Poin bahasan</h4>
  <p>• menghubungkan complement filter ke maximal ideal; • memperoleh I_p={x:p tidak≤x}; • quotient Boolean2</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Maximal ideal finite: menghubungkan complement filter ke maximal ideal. Notasi lokal: Ip={x:p tidak≤x} berhingga B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Complement correspondence mengidentifikasinya dengan complement filter↑p. Contoh kerja: I_p pada P(X) semua subsets yang tidak memuat p; uji relasi I_p={x:p tidak≤x} dan catat asumsi yang dipakai. 2) Evaluation ep(x)=1 iff p≤x preserves Boolean operations;kernel Ip dan image2 membuktikan quotient2 serta maximality.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: I_p pada P(X) semua subsets yang tidak memuat p. Penyelesaian: Complement correspondence mengidentifikasinya dengan complement filter↑p. Pemeriksaan: Evaluation ep(x)=1 iff p≤x preserves Boolean operations;kernel Ip dan image2 membuktikan quotient2 serta maximality. Latihan: quotient Boolean2.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Maximal ideal finite": kesimpulan dibatasi pada fokus menghubungkan complement filter ke maximal ideal;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-10A, B32-10B, B32-10C; Pemakai: B32-17D; Orientasi: Pada B32-17D (Quotient ring Boolean), pembaca perlu quotient oleh ideal tetap idempotent; bekal dari B32-10D ialah menghubungkan complement filter ke maximal ideal. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-10D→B32-17D dipertahankan: target meminta quotient oleh ideal tetap idempotent, dan bekal menghubungkan complement filter ke maximal ideal dipakai dalam alasan review: Kartu lintas-bab menyatakan: Finite maximal Boolean ideal memberi quotient2, yang menjadi field F2 dalam ring dictionary. Sumber B32-10D (Maximal ideal finite) membahas • menghubungkan complement filter ke…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Failure infinite atomic shortcut</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Failure infinite atomic shortcut: contoh Tidak menggunakan choice untuk existence ultrafilter di buku ini memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menolak berhingga meet semua members untuk infinite filter; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menolak berhingga meet semua members untuk infinite filter dan memberi cofinite filter sebagai nonprincipal pada unit Failure infinite atomic shortcut.</p>

  <h4>Poin bahasan</h4>
  <p>• menolak berhingga meet semua members untuk infinite filter; • memberi cofinite filter sebagai nonprincipal; • membatasi conclusion</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Failure infinite atomic shortcut: menolak berhingga meet semua members untuk infinite filter. Notasi lokal: Cofinite filter di P(N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Berhingga intersections cofinite,tetapi irisan seluruh cofinite subsets empty. Contoh kerja: Tidak menggunakan choice untuk existence ultrafilter di buku ini; uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Tidak ada nonzero generator a yang included semua cofinite sets;berhingga principal-filter proof tidak digeneralisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak menggunakan choice untuk existence ultrafilter di buku ini. Penyelesaian: Berhingga intersections cofinite,tetapi irisan seluruh cofinite subsets empty. Pemeriksaan: Tidak ada nonzero generator a yang included semua cofinite sets;berhingga principal-filter proof tidak digeneralisasi. Latihan: membatasi conclusion.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya cofinite filter sebagai counterexample; tidak memakai ultrafilter lemma infinite.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-10A, B32-10B; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-10E tentang menolak berhingga meet semua members untuk infinite filter, subbab berikut B32-11A (Existence atom di bawah nonzero) mengerjakan memilih unsur minimal nonzero dalam↓b; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-10E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 11: Atom dan dekomposisi finite</h2></summary>
  <p><strong>Catatan:</strong> Residual nonzero menutup gap lemma atom sumber. Definisi Bab: B finite nontrivial; p atom bila p>0 dan tiada0&lt;x&lt;p. Batas Bab: Infinite Boolean algebra dapat atomless; finite hypothesis esensial.</p>

  <details>
  <summary><h3>A. Existence atom di bawah nonzero</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Existence atom di bawah nonzero: contoh B berhingga setiap b≠0 punya atom di bawahnya memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih unsur minimal nonzero dalam↓b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan setiap elemen Boolean berhingga nonzero mempunyai atom di bawahnya.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih unsur minimal nonzero dalam↓b; • berhingga menjamin minimum minimal; • memperoleh atom p≤b</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Atom p pada aljabar Boolean berhingga memenuhi p&gt;0 dan tidak ada x dengan 0&lt;x&lt;p. Pertanyaan yang dijawab pada unit Existence atom di bawah nonzero: memilih unsur minimal nonzero dalam↓b. Notasi lokal: 0&lt;b berhingga B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih minimal member p dari berhingga nonempty set{x:0&lt;x≤b}. Contoh kerja: B berhingga setiap b≠0 punya atom di bawahnya. 2) Jika0&lt;y&lt;p,maka y ada set yang sama,contradiction;sehingga p atom≤b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam P({r, s, t}), elemen b={r, t} nonzero memuat atom {r}; interval di bawah {r} hanya ∅ dan {r}. Latihan: Daftarkan semua elemen minimal nonzero di bawah b dan jelaskan di mana finiteness menjamin pemilihan minimal.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga dan b&gt;0; minimal bukan berarti satu atom terpilih menjadi least seluruh kandidat.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-11B, B32-11C, B32-11D, B32-11E; Orientasi: Pada B32-11B (Atom berbeda disjoint), pembaca perlu p∧q≤p; bekal dari B32-11A ialah memilih unsur minimal nonzero dalam↓b. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-11A→B32-11B dipertahankan: target meminta p∧q≤p, dan bekal memilih unsur minimal nonzero dalam↓b dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Atom berbeda disjoint</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Atom berbeda disjoint: Ini property Boolean/distributif atomic context. Gunakan ilustrasi tersebut untuk p∧q≤p; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat p∧q≤p dan bila nonzero sama p pada unit Atom berbeda disjoint.</p>

  <h4>Poin bahasan</h4>
  <p>• p∧q≤p; • bila nonzero sama p; • symmetric memaksa p=q; • conclude distinct meet0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Atom berbeda disjoint: p∧q≤p. Notasi lokal: p, q atom-atom berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) r=p∧q≤p,dan jika r≠0 maka r=p. Contoh kerja: p∧q≤p; bila nonzero sama p; symmetric memaksa p=q; conclude distinct meet0. 2) Maka p≤q;atom q memaksa p=q,contradiction,sehingga r=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua atom berbeda {r} dan {s} pada P({r, s, t}) mempunyai temu ∅; temu nonzero akan memaksa kedua singleton sama. Latihan: Buktikan secara simbolik bahwa p∧q≠0 memaksa p=q bagi atoms p, q, tanpa menggunakan model himpunan.</p>

  <h4>Batas Cakupan</h4>
  <p>p, q atom dalam Boolean yang sama; pembuktian disjointness tidak memerlukan seluruh himpunan pembawa berhingga. Batas khusus Atom berbeda disjoint: Ini property Boolean/distributif atomic context. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-11A; Pemakai: B32-11C, B32-11D, B32-11E; Orientasi: Pada B32-11C (Join semua atom bawah b), pembaca perlu menulis s join atom≤b; bekal dari B32-11B ialah p∧q≤p. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-11B→B32-11C dipertahankan: target meminta menulis s join atom≤b, dan bekal p∧q≤p dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Join semua atom bawah b</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Join semua atom bawah b: contoh b=0 memakai empty join0 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menulis s join atom≤b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup pembuktian dekomposisi atom melalui residual nonzero, bukan sekadar menyatakan spanning.</p>

  <h4>Poin bahasan</h4>
  <p>• menulis s join atom≤b; • andaikan s&lt;b maka b∧s′≠0; • pilih atom residual contradiction</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Join semua atom bawah b: menulis s join atom≤b. Notasi lokal: s=∨{p atom:p≤b}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) s≤b;jika b∧s′=0,annihilation criterion memberi b≤s. Contoh kerja: b=0 memakai empty join0. 2) Jika residual nonzero,existence atom memberi q≤b∧s′;q≤b⇒q≤s,contradiction q≠0;jadi b=s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk b={r, s, t}, gunakan s0={r, s}; residual b∩s0′={t} menyediakan atom yang belum dihitung sehingga s0 belum join semua atoms di bawah b. Latihan: Dalam B finite umum, andaikan s adalah join seluruh atoms di bawah b dan b∧s′&gt;0, lalu tunjukkan kontradiksi dengan atom residual.</p>

  <h4>Batas Cakupan</h4>
  <p>Finiteness diperlukan untuk join keluarga atom dan lemma atom residual; notasi s0 contoh dibedakan dari seluruh join s.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-11A, B32-11B; Pemakai: B32-11D, B32-11E; Orientasi: Pada B32-11D (Atom di bawah finite join), pembaca perlu memakai distributivity p=p∧∨ai; bekal dari B32-11C ialah menulis s join atom≤b. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-11C→B32-11D dipertahankan: target meminta memakai distributivity p=p∧∨ai, dan bekal menulis s join atom≤b dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Atom di bawah finite join</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Atom di bawah finite join: contoh Untuk atom-atom berbeda,p hanya salah satu ai memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai distributivity p=p∧∨ai; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai distributivity p=p∧∨ai dan tiap p∧ai bernilai0 atau p pada unit Atom di bawah finite join.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai distributivity p=p∧∨ai; • tiap p∧ai bernilai0 atau p; • setidaknya satu p≤ai</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Atom di bawah finite join: memakai distributivity p=p∧∨ai. Notasi lokal: p atom, p≤∨i ai berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Distribute p=∨i(p∧ai). Contoh kerja: Untuk atom-atom berbeda,p hanya salah satu ai. 2) Tiap meet0 atau p;karena p≠0,satu term p,sehingga p≤ai untuk salah satu index.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Atom {s} berada di bawah join {r}∨{s, t}={r, s, t} dan sudah berada di bawah salah satu sukunya, yaitu {s, t}. Latihan: Buktikan p≤a∨b⇒p≤a atau p≤b melalui p=(p∧a)∨(p∧b), lalu perluas ke tiga suku.</p>

  <h4>Batas Cakupan</h4>
  <p>Keluarga join berhingga; tidak mengklaim complete primeness untuk join arbitrary pada Boolean infinite.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-11A, B32-11B, B32-11C; Pemakai: B32-11E; Orientasi: Pada B32-11E (Unique subset atom), pembaca perlu menyamakan dua joins subsets atom; bekal dari B32-11D ialah memakai distributivity p=p∧∨ai. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-11D→B32-11E dipertahankan: target meminta menyamakan dua joins subsets atom, dan bekal memakai distributivity p=p∧∨ai dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Unique subset atom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Unique subset atom: contoh Tidak mengasumsikan uniqueness decomposition sebelum proof memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyamakan dua joins subsets atom; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyamakan dua joins subsets atom dan mengambil atom di beda simetris subsets pada unit Unique subset atom.</p>

  <h4>Poin bahasan</h4>
  <p>• menyamakan dua joins subsets atom; • mengambil atom di beda simetris subsets; • memberi contradiction</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Unique subset atom: menyamakan dua joins subsets atom. Notasi lokal: ∨S=∨T untuk subsets berhingga atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika p∈S\T,join-prime memberi p≤q untuk satu q∈T. Contoh kerja: Tidak mengasumsikan uniqueness decomposition sebelum proof. 2) Distinct-atom lemma memaksa p=q,contradiction;swap sets memberi S=T.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Join singleton {r} dan {t} menghasilkan {r, t}; memasukkan atom {s} mengubah join menjadi {r, s, t}, sehingga dua subset atom ini tidak sama nilainya. Latihan: Andaikan dua subset atoms mempunyai join sama dan pilih p pada selisih kedua subset, lalu pakai join-primality untuk kontradiksi.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga dan subset atom tidak mengandung pengulangan; join kosong menghasilkan 0.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-11A, B32-11B, B32-11C, B32-11D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-11E tentang menyamakan dua joins subsets atom, subbab berikut B32-12A (Dua maps inverse atom) mengerjakan memakai decomposition b dan join-prime atom; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-11E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 12: Representasi powerset finite</h2></summary>
  <p><strong>Catatan:</strong> Map atom memberi classification Boolean finite, tidak Stone duality infinite. Definisi Bab: X=At(B), Φ(b)={p∈X:p≤b}; Ψ(S)=∨p∈S p. Batas Bab: B finite; nontrivial memberi X nonempty.</p>

  <details>
  <summary><h3>A. Dua maps inverse atom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dua maps inverse atom: contoh Tiga atom menghasilkan delapan unsur memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai decomposition b dan join-prime atom; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai decomposition b dan join-prime atom dan menunjukkan ΨΦ=id dan ΦΨ=id pada unit Dua maps inverse atom.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai decomposition b dan join-prime atom; • menunjukkan ΨΦ=id dan ΦΨ=id; • memperoleh bijection</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X=At(B), pemetaan Φ(b)={p∈X:p≤b} dan Ψ(S)=∨_{p∈S}p menghubungkan B dengan himpunan kuasa P(X). Pertanyaan yang dijawab pada unit Dua maps inverse atom: memakai decomposition b dan join-prime atom. Notasi lokal: Φ(b)={p atom:p≤b}, Ψ(S)=∨S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atom decomposition memberi ΨΦ(b)=b. Contoh kerja: Tiga atom menghasilkan delapan unsur. 2) Join-primality dan distinctness memberi ΦΨ(S)=S,termasuk empty case0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga atom menghasilkan delapan unsur. Atom map pada P({p, q}) mengirim{p} ke set yang satu anggotanya atom{p}. Ada four unsur dan four subsets atom set. Meet menjadi irisan atom sets dan complement exchanges two singleton types. Penyelesaian: Atom decomposition memberi ΨΦ(b)=b. Pemeriksaan: Join-primality dan distinctness memberi ΦΨ(S)=S,termasuk empty case0. Latihan: memperoleh bijection.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga tak trivial untuk classification; sets pada powerset examples berhingga; semua hom unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-12B, B32-12C, B32-12D, B32-12E; Orientasi: Pada B32-12B (Preservation meet atom), pembaca perlu p≤a∧b iff p≤a dan p≤b; bekal dari B32-12A ialah memakai decomposition b dan join-prime atom. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-12A→B32-12B dipertahankan: target meminta p≤a∧b iff p≤a dan p≤b, dan bekal memakai decomposition b dan join-prime atom dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Preservation meet atom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Preservation meet atom: Tidak memerlukan coefficient coordinates. Gunakan ilustrasi tersebut untuk p≤a∧b iff p≤a dan p≤b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat p≤a∧b iff p≤a dan p≤b dan Φ meet=irisan pada unit Preservation meet atom.</p>

  <h4>Poin bahasan</h4>
  <p>• p≤a∧b iff p≤a dan p≤b; • Φ meet=irisan; • menurunkan preserve0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Preservation meet atom: p≤a∧b iff p≤a dan p≤b. Notasi lokal: Φ(a∧b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atom p≤a∧b iff p≤a dan p≤b. Contoh kerja: p≤a∧b iff p≤a dan p≤b; Φ meet=irisan; menurunkan preserve0. 2) Set membership equivalence memberi irisan;tidak ada atom≤0,sehinggaΦ0=∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak memerlukan coefficient coordinates. Atom map pada P({p, q}) mengirim{p} ke set yang satu anggotanya atom{p}. Ada four unsur dan four subsets atom set. Meet menjadi irisan atom sets dan complement exchanges two singleton types. Penyelesaian: Atom p≤a∧b iff p≤a dan p≤b. Pemeriksaan: Set membership equivalence memberi irisan;tidak ada atom≤0,sehinggaΦ0=∅. Latihan: menurunkan preserve0.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Preservation meet atom: Tidak memerlukan coefficient coordinates. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-12A; Pemakai: B32-12C, B32-12D, B32-12E; Orientasi: Pada B32-12C (Preservation join atom), pembaca perlu memakai atom join-prime; bekal dari B32-12B ialah p≤a∧b iff p≤a dan p≤b. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-12B→B32-12C dipertahankan: target meminta memakai atom join-prime, dan bekal p≤a∧b iff p≤a dan p≤b dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Preservation join atom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Preservation join atom: contoh Koreksi typographic join/meet pada proof sumber memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai atom join-prime; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan representasi atom menjaga join dengan memakai primality, bukan menukar join dengan temu.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai atom join-prime; • memperoleh Φ(a∨b)=Φa∪Φb; • tidak mencampur meet dalam formula</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Preservation join atom: memakai atom join-prime. Notasi lokal: Φ(a∨b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Join-prime atom memberi p≤a∨b iff p≤a atau p≤b. Contoh kerja: Koreksi typographic join/meet pada proof sumber. 2) Membership equivalence memberi gabungan,bukan irisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada B=P({p, q, r}), Φ({p}∨{r})={{p}, {r}}=Φ({p})∪Φ({r}), sehingga join-preservation terlihat pada dua atom berbeda. Latihan: Buktikan equality Φ(a∨b)=Φ(a)∪Φ(b) melalui atom join-prime dan cari bagian bukti yang gagal pada M3.</p>

  <h4>Batas Cakupan</h4>
  <p>B Boolean berhingga pada representasi penuh; join-primality untuk pasangan tidak memerlukan daftar semua atom lebih dahulu.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-12A, B32-12B; Pemakai: B32-12D, B32-12E; Orientasi: Pada B32-12D (Preservation complement atom), pembaca perlu atom p berada tepat salah satu a, a′; bekal dari B32-12C ialah memakai atom join-prime. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-12C→B32-12D dipertahankan: target meminta atom p berada tepat salah satu a, a′, dan bekal memakai atom join-prime dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Preservation complement atom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Preservation complement atom: Φ1=X. Gunakan ilustrasi tersebut untuk atom p berada tepat salah satu a, a′; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan representasi atom menjaga complement dengan memisahkan existence dan exclusivity membership.</p>

  <h4>Poin bahasan</h4>
  <p>• atom p berada tepat salah satu a, a′; • memakai distributivity dan p≠0; • complement menjadi X\Φa</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Preservation complement atom: atom p berada tepat salah satu a, a′. Notasi lokal: Φ(a′).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) p=(p∧a)∨(p∧a′) memastikan atom di salah satu. Contoh kerja: atom p berada tepat salah satu a,a′; memakai distributivity dan p≠0; complement menjadi X\Φa. 2) Keduanya impossible karena meet a,a′=0,sehinggaΦ(a′)=At(B)\Φ(a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan X={{p}, {q}} sebagai atom set P({p, q}), Φ({p}′)=Φ({q})={{q}}=X\{{p}}, sehingga complement-preservation menghitung atom yang tidak dipilih. Latihan: Tunjukkan setiap atom berada tepat di salah satu a, a′ memakai distributivitas, lalu periksa Φ(0)=∅ dan Φ(1)=X.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga tak trivial dan semua complement relatif pada top B; atom p berbeda tipe dari singleton {p} pada powerset X. Batas khusus Preservation complement atom: Φ1=X. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-12A, B32-12B, B32-12C; Pemakai: B32-12E; Orientasi: Pada B32-12E (Classification finite Boolean), pembaca perlu menyimpulkan B≅P(X); bekal dari B32-12D ialah atom p berada tepat salah satu a, a′. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-12D→B32-12E dipertahankan: target meminta menyimpulkan B≅P(X), dan bekal atom p berada tepat salah satu a, a′ dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Classification finite Boolean</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Classification finite Boolean: contoh Dua Boolean berhingga iso iff jumlah atom sama memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyimpulkan B≅P(X); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan invers maps dan preservation∧, ∨, ′ untuk B≅P(X) dan memeriksa alasannya pada “Classification berhingga Boolean”.</p>

  <h4>Poin bahasan</h4>
  <p>• menyimpulkan B≅P(X); • converse powerset memenuhi axioms; • menyatakan iso sampai relabel atom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Classification finite Boolean: menyimpulkan B≅P(X). Notasi lokal: B berhingga, X=At(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gabungkan invers maps dan preservation∧,∨,′ untuk B≅P(X). Contoh kerja: Dua Boolean berhingga iso iff jumlah atom sama. 2) Sebaliknya membership proves P(X) Boolean;jadi iso class ditentukan cardinality X,bukan chosen labels.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua Boolean berhingga iso iff jumlah atom sama. Penyelesaian: Gabungkan invers maps dan preservation∧,∨,′ untuk B≅P(X). Pemeriksaan: Sebaliknya membership proves P(X) Boolean;jadi iso class ditentukan cardinality X,bukan chosen labels. Latihan: menyatakan iso sampai relabel atom.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Classification finite Boolean": kesimpulan dibatasi pada fokus menyimpulkan B≅P(X);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-12A, B32-12B, B32-12C, B32-12D; Pemakai: B33-17E; Orientasi: Pada B33-17E (Boolean sebagai kasus khusus), pembaca perlu jika J antichain maka setiap subset downset; bekal dari B32-12E ialah menyimpulkan B≅P(X). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-12E→B33-17E dipertahankan: target meminta jika J antichain maka setiap subset downset, dan bekal menyimpulkan B≅P(X) dipakai dalam alasan review: Dipertahankan sebagai lintas-buku: Poin bahasan B33-17E secara eksplisit menyebut ‘jika J antichain maka setiap subset downset; O(J)=P(J); merujuk equivalence Boolean32 untuk kesimpulan complement’, yang…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 13: Cardinality dan subalgebra partition</h2></summary>
  <p><strong>Catatan:</strong> Bentuk2ⁿ berasal atoms, bukan asumsi bit strings sejak awal. Definisi Bab: n=jumlah atoms B≥1; finite nontrivial B; partitions finite set X. Batas Bab: Tidak membuat teori Boolean functions atau normal forms baru.</p>

  <details>
  <summary><h3>A. Ukuran yang mungkin</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Ukuran yang mungkin: contoh Boolean tak trivial terkecil ukuran2 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung subsets atom; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung subsets atom dan memperoleh ∣B∣=2ⁿ pada unit Ukuran yang mungkin.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung subsets atom; • memperoleh ∣B∣=2ⁿ; • menolak ukuran6</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika B berhingga dan nontrivial, banyak atomnya n≥1; subaljabar P(X) ditentukan oleh partisi berhingga pada X. Pertanyaan yang dijawab pada unit Ukuran yang mungkin: menghitung subsets atom. Notasi lokal: n=∣At B∣.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atom bijection memberi∣B∣=∣P(At B)∣=2^n. Contoh kerja: Boolean tak trivial terkecil ukuran2. 2) Angka6 bukan power2 sehingga bukan cardinality aljabar Boolean berhingga;tak trivial mensyaratkan n≥1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Boolean tak trivial terkecil ukuran2. Partition{{1, 2}, {3}} pada X123 memberi subalgebra∅, {1, 2}, {3}, X size4. Refine ke singleton partition memberi ambient size8. Arah refinement lebih halus menghasilkan lebih besar subalgebra, bukan sebaliknya. Penyelesaian: Atom bijection memberi∣B∣=∣P(At B)∣=2^n. Pemeriksaan: Angka6 bukan power2 sehingga bukan cardinality aljabar Boolean berhingga;tak trivial mensyaratkan n≥1. Latihan: menolak ukuran6.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga tak trivial untuk classification; sets pada powerset examples berhingga; semua hom unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-07E; Pemakai: B32-13B, B32-13C, B32-13D, B32-13E; Orientasi: Pada B32-13B (Ukuran interval dan ideal), pembaca perlu menghitung atom≤a; bekal dari B32-13A ialah menghitung subsets atom. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-13A→B32-13B dipertahankan: target meminta menghitung atom≤a, dan bekal menghitung subsets atom dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Ukuran interval dan ideal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Ukuran interval dan ideal: contoh Dalam B8,principal ideal generated dua atom mempunyai4 elemen memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung atom≤a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi atom map ke interval↓a, range semua subsets Φ(a) dan memeriksa alasannya pada “Ukuran interval dan ideal”.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung atom≤a; • interval↓a≅P(At(a)); • ideal berhingga ukuran2^r</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Ukuran interval dan ideal: menghitung atom≤a. Notasi lokal: a dengan r atom di bawahnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Restrict atom map ke interval↓a,range semua subsets Φ(a). Contoh kerja: Dalam B8,principal ideal generated dua atom mempunyai4 elemen. 2) Interval dan principal ideal punya2^r unsur,dengan top relatif a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam B8,principal ideal generated dua atom mempunyai4 elemen. Penyelesaian: Restrict atom map ke interval↓a,range semua subsets Φ(a). Pemeriksaan: Interval dan principal ideal punya2^r unsur,dengan top relatif a. Latihan: ideal berhingga ukuran2^r.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Ukuran interval dan ideal": kesimpulan dibatasi pada fokus menghitung atom≤a;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-13A; Pemakai: B32-13C, B32-13D; Orientasi: Pada B32-13C (Subalgebra dari partition), pembaca perlu mengambil unions blocks partition X; bekal dari B32-13B ialah menghitung atom≤a. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-13B→B32-13C dipertahankan: target meminta mengambil unions blocks partition X, dan bekal menghitung atom≤a dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Subalgebra dari partition</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Subalgebra dari partition: contoh X empat points,partition{{1,2},{3,4}} memberi subalgebra4 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengambil unions blocks partition X; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengambil unions blocks partition X dan ketertutupan complement relatif X pada unit Subalgebra dari partition.</p>

  <h4>Poin bahasan</h4>
  <p>• mengambil unions blocks partition X; • ketertutupan complement relatif X; • atom subalgebra adalah blocks</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Subalgebra dari partition: mengambil unions blocks partition X. Notasi lokal: Partition Π berhingga X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Family all unions blocks closed gabungan/irisan dan complement karena blocks disjoint cover X. Contoh kerja: X empat points,partition{{1,2},{3,4}} memberi subalgebra4; uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Minimal nonempty members ialah single blocks,sehingga atom subalgebra tepat Π.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: X empat points,partition{{1,2},{3,4}} memberi subalgebra4. Penyelesaian: Family all unions blocks closed gabungan/irisan dan complement karena blocks disjoint cover X. Pemeriksaan: Minimal nonempty members ialah single blocks,sehingga atom subalgebra tepat Π. Latihan: atom subalgebra adalah blocks.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Subalgebra dari partition": kesimpulan dibatasi pada fokus mengambil unions blocks partition X;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-06D, B32-13A, B32-13B; Pemakai: B32-13D, B32-13E; Orientasi: Pada B32-13D (Partition dari subalgebra), pembaca perlu memilih atom berhingga subalgebra sebagai nonempty subsets X; bekal dari B32-13C ialah mengambil unions blocks partition X. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-13C→B32-13D dipertahankan: target meminta memilih atom berhingga subalgebra sebagai nonempty subsets X, dan bekal mengambil unions blocks partition X dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Partition dari subalgebra</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Partition dari subalgebra: contoh Ini classification substructures powerset,bukan classification arbitrary lattices memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih atom berhingga subalgebra sebagai nonempty subsets X; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih atom berhingga subalgebra sebagai nonempty subsets X dan membuktikan disjoint cover pada unit Partition dari subalgebra.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih atom berhingga subalgebra sebagai nonempty subsets X; • membuktikan disjoint cover; • memulihkan seluruh subalgebra</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Partition dari subalgebra: memilih atom berhingga subalgebra sebagai nonempty subsets X. Notasi lokal: S subalgebra P(X) berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atom S nonempty disjoint dan join seluruh X,memberi partition Π. Contoh kerja: Ini classification substructures powerset,bukan classification arbitrary lattices; uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Berhingga atom decomposition di S menulis setiap member gabungan blocks,sehingga memulihkan S dari Π.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ini classification substructures powerset,bukan classification arbitrary lattices. Penyelesaian: Atom S nonempty disjoint dan join seluruh X,memberi partition Π. Pemeriksaan: Berhingga atom decomposition di S menulis setiap member gabungan blocks,sehingga memulihkan S dari Π. Latihan: memulihkan seluruh subalgebra.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Partition dari subalgebra": kesimpulan dibatasi pada fokus memilih atom berhingga subalgebra sebagai nonempty subsets X;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-13A, B32-13B, B32-13C; Pemakai: B32-13E; Orientasi: Pada B32-13E (Refinement dan inclusion), pembaca perlu membandingkan dua partitions; bekal dari B32-13D ialah memilih atom berhingga subalgebra sebagai nonempty subsets X. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-13D→B32-13E dipertahankan: target meminta membandingkan dua partitions, dan bekal memilih atom berhingga subalgebra sebagai nonempty subsets X dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Refinement dan inclusion</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Refinement dan inclusion: contoh Partition singleton menghasilkan seluruh P(X) memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan dua partitions; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan dua partitions dan finer partition memberi lebih banyak unions pada unit Refinement dan inclusion.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan dua partitions; • finer partition memberi lebih banyak unions; • menentukan arah subalgebra inclusion</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Refinement dan inclusion: membandingkan dua partitions. Notasi lokal: Π finer than Σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Setiap Σ-block gabungan Π-blocks,sehingga setiap Σ-gabungan juga Π-gabungan. Contoh kerja: Partition singleton menghasilkan seluruh P(X). 2) Maka SΣ⊆SΠ;converse inclusion memberi decomposition Σ-blocks oleh atom SΠ,menentukan refinement direction.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Partition singleton menghasilkan seluruh P(X). Partition{{1, 2}, {3}} pada X123 memberi subalgebra∅, {1, 2}, {3}, X size4. Refine ke singleton partition memberi ambient size8. Arah refinement lebih halus menghasilkan lebih besar subalgebra, bukan sebaliknya. Penyelesaian: Setiap Σ-block gabungan Π-blocks,sehingga setiap Σ-gabungan juga Π-gabungan. Pemeriksaan: Maka SΣ⊆SΠ;converse inclusion memberi decomposition Σ-blocks oleh atom SΠ,menentukan refinement direction. Latihan: menentukan arah subalgebra inclusion.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Refinement dan inclusion": kesimpulan dibatasi pada fokus membandingkan dua partitions;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-13A, B32-13C, B32-13D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-13E tentang membandingkan dua partitions, subbab berikut B32-14A (Inverse image sebagai hom) mengerjakan menguji invers image u:Y→X menjaga gabungan dan irisan; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-13E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 14: Hom finite powerset dan inverse image</h2></summary>
  <p><strong>Catatan:</strong> Arah fungsi set berlawanan arah hom Boolean. Definisi Bab: f:P(X)→P(Y) unital Boolean hom; X, Y finite nonempty. Batas Bab: Tidak mengidentifikasi hom dengan direct-image sembarang.</p>

  <details>
  <summary><h3>A. Inverse image sebagai hom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Inverse image sebagai hom: contoh Direct image gagal irisan bila u tidak injective memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menguji invers image u:Y→X menjaga gabungan dan irisan; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji invers image u:Y→X menjaga gabungan dan irisan dan membuktikan u⁻¹(X\S)=Y\u⁻¹(S) pada unit Inverse image sebagai hom.</p>

  <h4>Poin bahasan</h4>
  <p>• menguji invers image u:Y→X menjaga gabungan dan irisan; • membuktikan u⁻¹(X\S)=Y\u⁻¹(S); • menurunkan hom unital Boolean</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Homomorfisme Boolean unital f:P(X)→P(Y) untuk X,Y berhingga tak kosong ditentukan oleh prabayang u⁻¹ bagi suatu fungsi u:Y→X. Pertanyaan yang dijawab pada unit Inverse image sebagai hom: menguji invers image u:Y→X menjaga gabungan dan irisan. Notasi lokal: u:Y→X, f=u⁻¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) y∈f(A∩B) iff uy∈A,B;gabungan serupa. Contoh kerja: Direct image gagal irisan bila u tidak injective. 2) y∈f(X\A) iff y∉f(A),serta fX=Y,f∅=∅;jadi unital Boolean hom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Direct image gagal irisan bila u tidak injective. Penyelesaian: y∈f(A∩B) iff uy∈A,B;gabungan serupa. Pemeriksaan: y∈f(X\A) iff y∉f(A),serta fX=Y,f∅=∅;jadi unital Boolean hom. Latihan: menurunkan hom unital Boolean.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga tak trivial untuk classification; sets pada powerset examples berhingga; semua hom unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-14B, B32-14C, B32-14D, B32-14E; Orientasi: Pada B32-14B (Memulihkan fungsi point), pembaca perlu images singleton X pairwise disjoint dan join Y; bekal dari B32-14A ialah menguji invers image u:Y→X menjaga gabungan dan irisan. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-14A→B32-14B dipertahankan: target meminta images singleton X pairwise disjoint dan join Y, dan bekal menguji invers image u:Y→X menjaga gabungan dan irisan dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Memulihkan fungsi point</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Memulihkan fungsi point: f(S)=u⁻¹(S). Gunakan ilustrasi tersebut untuk images singleton X pairwise disjoint dan join Y; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat images singleton X pairwise disjoint dan join Y dan setiap y tepat satu image{x} pada unit Memulihkan fungsi point.</p>

  <h4>Poin bahasan</h4>
  <p>• images singleton X pairwise disjoint dan join Y; • setiap y tepat satu image{x}; • tetapkan u(y)=x</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Memulihkan fungsi point: images singleton X pairwise disjoint dan join Y. Notasi lokal: f:P(X)→P(Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Images singleton pairwise disjoint dan gabungan Y dari preservation berhingga joins/top. Contoh kerja: images singleton X pairwise disjoint dan join Y; setiap y tepat satu image{x}; tetapkan u(y)=x. 2) Tiap y belongs unique f({x});tetapkan u(y)=x,lalu f(A)=u⁻¹A dengan unions singletons.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(S)=u⁻¹(S). u:{a, b, c}→{1, 2}, ua=ub=1, uc=2. Pullback{1}={a, b}, pullback{2}={c}; hom injective karena u onto. Hom tidak onto karena singleton{a} tidak gabungan fibers. Penyelesaian: Images singleton pairwise disjoint dan gabungan Y dari preservation berhingga joins/top. Pemeriksaan: Tiap y belongs unique f({x});tetapkan u(y)=x,lalu f(A)=u⁻¹A dengan unions singletons. Latihan: tetapkan u(y)=x.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Memulihkan fungsi point: f(S)=u⁻¹(S). Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-14A; Pemakai: B32-14C, B32-14D, B32-14E; Orientasi: Pada B32-14C (Composition contravariant), pembaca perlu menghitung (v∘u)⁻¹=u⁻¹∘v⁻¹ dengan domains cocok; bekal dari B32-14B ialah images singleton X pairwise disjoint dan join Y. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-14B→B32-14C dipertahankan: target meminta menghitung (v∘u)⁻¹=u⁻¹∘v⁻¹ dengan domains cocok, dan bekal images singleton X pairwise disjoint dan join Y dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Composition contravariant</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Composition contravariant: contoh Jangan menyamakan bijections tanpa map arah memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung (v∘u)⁻¹=u⁻¹∘v⁻¹ dengan domains cocok; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung (v∘u)⁻¹=u⁻¹∘v⁻¹ dengan domains cocok dan membedakan orientation pada unit Composition contravariant.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung (v∘u)⁻¹=u⁻¹∘v⁻¹ dengan domains cocok; • membedakan orientation; • memakai pointwise proof</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Composition contravariant: menghitung (v∘u)⁻¹=u⁻¹∘v⁻¹ dengan domains cocok. Notasi lokal: u:Y→X, v:X→Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk A⊆Z,y∈(v∘u)⁻¹A iff v(uy)∈A. Contoh kerja: Jangan menyamakan bijections tanpa map arah. 2) Ini iff y∈u⁻¹(v⁻¹A),sehingga order composition reversed pada homs.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jangan menyamakan bijections tanpa map arah. u:{a, b, c}→{1, 2}, ua=ub=1, uc=2. Pullback{1}={a, b}, pullback{2}={c}; hom injective karena u onto. Hom tidak onto karena singleton{a} tidak gabungan fibers. Penyelesaian: Untuk A⊆Z,y∈(v∘u)⁻¹A iff v(uy)∈A. Pemeriksaan: Ini iff y∈u⁻¹(v⁻¹A),sehingga order composition reversed pada homs. Latihan: memakai pointwise proof.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Composition contravariant": kesimpulan dibatasi pada fokus menghitung (v∘u)⁻¹=u⁻¹∘v⁻¹ dengan domains cocok;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-14A, B32-14B; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-14C tentang menghitung (v∘u)⁻¹=u⁻¹∘v⁻¹ dengan domains cocok, subbab berikut B32-14D (Injective hom criterion finite) mengerjakan u onto membuat different subsets distinguished; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-14C dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Injective hom criterion finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Injective hom criterion finite: Y dua points tidak dapat surj ke X tiga points. Gunakan ilustrasi tersebut untuk u onto membuat different subsets distinguished; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat u onto membuat different subsets distinguished dan jika u miss x maka{x} kernel pada unit Injective hom criterion finite.</p>

  <h4>Poin bahasan</h4>
  <p>• u onto membuat different subsets distinguished; • jika u miss x maka{x} kernel; • memperoleh f inj iff u surj</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Injective hom criterion finite: u onto membuat different subsets distinguished. Notasi lokal: u onto versus f=u⁻¹ injective.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika A≠B,pilih x dalam beda simetris dan y dengan uy=x;preimages berbeda. Contoh kerja: u onto membuat different subsets distinguished; jika u miss x maka{x} kernel; memperoleh f inj iff u surj. 2) Jika u miss x,preimage{x}=preimage∅,sehingga f tidak injective.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Y dua points tidak dapat surj ke X tiga points. Penyelesaian: Jika A≠B,pilih x dalam beda simetris dan y dengan uy=x;preimages berbeda. Pemeriksaan: Jika u miss x,preimage{x}=preimage∅,sehingga f tidak injective. Latihan: memperoleh f inj iff u surj.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Injective hom criterion finite: Y dua points tidak dapat surj ke X tiga points.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-14A, B32-14B; Pemakai: B32-21C; Orientasi: Pada B32-21C (Dossier hom contravariant), pembaca perlu memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2; bekal dari B32-14D ialah u onto membuat different subsets distinguished. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-14D→B32-21C dipertahankan: target meminta memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2, dan bekal u onto membuat different subsets distinguished dipakai dalam alasan review: Kartu lintas-bab menyatakan: Surjection set example memberi hom pullback injective. Sumber B32-14D (Injective hom criterion finite) membahas • u onto membuat different subsets distinguished; • jika u miss x…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Surjective hom criterion finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Surjective hom criterion finite: Hom P({1,2,3})→P({1,2}) surj dapat menghapus satu atom. Gunakan ilustrasi tersebut untuk jika u injective, setiap subset Y invers image subset X; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat jika u injective, setiap subset Y invers image subset X dan jika fibers collide, output tak pisahkan pair pada unit Surjective hom criterion finite.</p>

  <h4>Poin bahasan</h4>
  <p>• jika u injective, setiap subset Y invers image subset X; • jika fibers collide, output tak pisahkan pair; • memperoleh f surj iff u inj</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Surjective hom criterion finite: jika u injective, setiap subset Y invers image subset X. Notasi lokal: u injective versus f onto.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk T⊆Y,set A=u(T);injectivity memberi u⁻¹A=T. Contoh kerja: jika u injective,setiap subset Y invers image subset X; jika fibers collide,output tak pisahkan pair; memperoleh f surj iff u inj. 2) Jika uy=uy′,semua preimages memuat kedua atau tidak keduanya,sehingga singleton y tidak dicapai bila y≠y′.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hom P({1, 2, 3})→P({1, 2}) surj dapat menghapus satu atom. Penyelesaian: Untuk T⊆Y,set A=u(T);injectivity memberi u⁻¹A=T. Pemeriksaan: Jika uy=uy′,semua preimages memuat kedua atau tidak keduanya,sehingga singleton y tidak dicapai bila y≠y′. Latihan: memperoleh f surj iff u inj.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Surjective hom criterion finite: Hom P({1,2,3})→P({1,2}) surj dapat menghapus satu atom.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-14A, B32-14B; Pemakai: B32-21C; Orientasi: Pada B32-21C (Dossier hom contravariant), pembaca perlu memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2; bekal dari B32-14E ialah jika u injective, setiap subset Y invers image subset X. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-14E→B32-21C dipertahankan: target meminta memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2, dan bekal jika u injective, setiap subset Y invers image subset X dipakai dalam alasan review: Kartu lintas-bab menyatakan: Fiber bertabrakan mencegah singleton image, sehingga hom contoh tidak onto. Sumber B32-14E (Surjective hom criterion finite) membahas • jika u injective, setiap subset Y invers…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 15: Automorfisme dan simetri atom</h2></summary>
  <p><strong>Catatan:</strong> Automorfisme Boolean finite sama dengan permutasi atoms. Definisi Bab: B≅P(X), ∣X∣=n; Aut(B) unital algebra automorphisms. Batas Bab: Simetri wires atau timing tidak mengikuti automorphism struktur.</p>

  <details>
  <summary><h3>A. Atom preserved iso</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Atom preserved iso: contoh Top bukan atom kecuali n=1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai order isomorphism; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai order isomorphism dan image minimal nonzero tetap minimal nonzero pada unit Atom preserved iso.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai order isomorphism; • image minimal nonzero tetap minimal nonzero; • memperoleh permutation atom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk B≅P(X) dengan |X|=n, automorfisme Boolean unital menginduksi dan ditentukan oleh permutasi atom-atomnya. Pertanyaan yang dijawab pada unit Atom preserved iso: memakai order isomorphism. Notasi lokal: f:B≅B berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Order iso mengirim interval[0,p] bijective ke[0,fp]. Contoh kerja: Top bukan atom kecuali n=1. 2) Jika p atom,interval dua unsur,target juga;f permutes berhingga atom set.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Top bukan atom kecuali n=1. B dengan three atom mempunyai Aut(B)=S3 size6. Unsur dengan dua atom punya stabilizer S2×S1 size2, sehingga orbit size3. Concretely three two-unsur subsets saling terhubung permutations atom. Penyelesaian: Order iso mengirim interval[0,p] bijective ke[0,fp]. Pemeriksaan: Jika p atom,interval dua unsur,target juga;f permutes berhingga atom set. Latihan: memperoleh permutation atom.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga tak trivial untuk classification; sets pada powerset examples berhingga; semua hom unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-15B, B32-15C, B32-15D, B32-15E; Orientasi: Pada B32-15B (Extending atom permutation), pembaca perlu mengirim subset atom ke permuted subset; bekal dari B32-15A ialah memakai order isomorphism. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-15A→B32-15B dipertahankan: target meminta mengirim subset atom ke permuted subset, dan bekal memakai order isomorphism dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Extending atom permutation</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Extending atom permutation: contoh Transposition dua atom memberi automorphism tak trivial B4 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengirim subset atom ke permuted subset; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengirim subset atom ke permuted subset dan menjaga gabungan/meet/complement pada unit Extending atom permutation.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim subset atom ke permuted subset; • menjaga gabungan/meet/complement; • memperoleh automorphism</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Extending atom permutation: mengirim subset atom ke permuted subset. Notasi lokal: σ permutation At B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada himpunan kuasa,set σ*(S)={σp:p∈S}. Contoh kerja: Transposition dua atom memberi automorphism tak trivial B4. 2) Bijection preserves gabungan/irisan/complement,dan conjugation oleh atom map memberi automorphism B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transposition dua atom memberi automorphism tak trivial B4. Penyelesaian: Pada himpunan kuasa,set σ*(S)={σp:p∈S}. Pemeriksaan: Bijection preserves gabungan/irisan/complement,dan conjugation oleh atom map memberi automorphism B. Latihan: memperoleh automorphism.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Extending atom permutation": kesimpulan dibatasi pada fokus mengirim subset atom ke permuted subset;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-15A; Pemakai: B32-15C, B32-15D, B32-15E; Orientasi: Pada B32-15C (Uniqueness extension), pembaca perlu memakai atom decomposition; bekal dari B32-15B ialah mengirim subset atom ke permuted subset. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-15B→B32-15C dipertahankan: target meminta memakai atom decomposition, dan bekal mengirim subset atom ke permuted subset dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Uniqueness extension</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Uniqueness extension: contoh Count automorphisms n!,bukan(2ⁿ)! memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai atom decomposition; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai atom decomposition dan hom ditentukan images atom pada unit Uniqueness extension.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai atom decomposition; • hom ditentukan images atom; • memperoleh Aut(B)≅Sn dengan direct permutation extension</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Uniqueness extension: memakai atom decomposition. Notasi lokal: f automorphism B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Decomposition a=∨p≤a p memberi f(a)=∨p≤a f(p),jadi atom images determine f. Contoh kerja: Count automorphisms n!,bukan(2ⁿ)!. 2) Setiap atom permutation extends uniquely dan composition respected,memberi Aut(B)≅Sn.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Count automorphisms n!, bukan(2ⁿ)!. Penyelesaian: Decomposition a=∨p≤a p memberi f(a)=∨p≤a f(p),jadi atom images determine f. Pemeriksaan: Setiap atom permutation extends uniquely dan composition respected,memberi Aut(B)≅Sn. Latihan: memperoleh Aut(B)≅Sn dengan direct permutation extension.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Uniqueness extension": kesimpulan dibatasi pada fokus memakai atom decomposition;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-15A, B32-15B; Pemakai: B32-15D, B32-15E; Orientasi: Pada B32-15D (Orbit elemen finite), pembaca perlu permutasi atom menjaga jumlah atom di bawah elemen; bekal dari B32-15C ialah memakai atom decomposition. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-15C→B32-15D dipertahankan: target meminta permutasi atom menjaga jumlah atom di bawah elemen, dan bekal memakai atom decomposition dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Orbit elemen finite</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Orbit elemen finite: B8 punya empat orbits sizes levels0,1,2,3. Gunakan ilustrasi tersebut untuk permutasi atom menjaga jumlah atom di bawah elemen; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat permutasi atom menjaga jumlah atom di bawah elemen dan setiap subsets sama cardinality satu orbit pada unit Orbit elemen finite.</p>

  <h4>Poin bahasan</h4>
  <p>• permutasi atom menjaga jumlah atom di bawah elemen; • setiap subsets sama cardinality satu orbit; • classify orbits</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Orbit elemen finite: permutasi atom menjaga jumlah atom di bawah elemen. Notasi lokal: a, b dengan sama jumlah atom r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Permutation atom dapat dipilih mengirim Φ(a) bijective ke Φ(b) dan complements bijective. Contoh kerja: permutasi atom menjaga jumlah atom di bawah elemen; setiap subsets sama cardinality satu orbit; classify orbits. 2) Extension memberi f(a)=b;jumlah atom invariant,sehingga orbits indexed r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permutasi atom menjaga jumlah atom di bawah elemen; setiap subsets sama cardinality satu orbit; classify orbits. Penyelesaian: Permutation atom dapat dipilih mengirim Φ(a) bijective ke Φ(b) dan complements bijective. Pemeriksaan: Extension memberi f(a)=b;jumlah atom invariant,sehingga orbits indexed r. Latihan: classify orbits.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Orbit elemen finite: B8 punya empat orbits sizes levels0,1,2,3. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-15A, B32-15B, B32-15C; Pemakai: B32-15E; Orientasi: Pada B32-15E (Stabilizer elemen), pembaca perlu permutations memisahkan atom dalam a dan a′; bekal dari B32-15D ialah permutasi atom menjaga jumlah atom di bawah elemen. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-15D→B32-15E dipertahankan: target meminta permutations memisahkan atom dalam a dan a′, dan bekal permutasi atom menjaga jumlah atom di bawah elemen dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Stabilizer elemen</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Stabilizer elemen: B8,singleton stabilizer2,orbit3. Gunakan ilustrasi tersebut untuk permutations memisahkan atom dalam a dan a′; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat permutations memisahkan atom dalam a dan a′ dan stabilizer≅Sr×S_(n−r) pada unit Stabilizer elemen.</p>

  <h4>Poin bahasan</h4>
  <p>• permutations memisahkan atom dalam a dan a′; • stabilizer≅Sr×S_(n−r); • cocok orbit-stabilizer</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Stabilizer elemen: permutations memisahkan atom dalam a dan a′. Notasi lokal: Φ(a) size r dari n atom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Stabilizer harus preserve subset Φ(a) dan complement setwise. Contoh kerja: permutations memisahkan atom dalam a dan a′; stabilizer≅Sr×S_(n−r); cocok orbit-stabilizer; uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Restrictions independent memberi Sr×S_(n−r);index n!/(r!(n−r)!) cocok number r-subsets.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: B8, singleton stabilizer2, orbit3. Penyelesaian: Stabilizer harus preserve subset Φ(a) dan complement setwise. Pemeriksaan: Restrictions independent memberi Sr×S_(n−r);index n!/(r!(n−r)!) cocok number r-subsets. Latihan: cocok orbit-stabilizer. Latihan terhitung: pada himpunan 4 unsur, tentukan orbit singleton dan orde stabilizernya (kunci: orbit 4, stabilizer S₁×S₃ berorde 6, cocok dengan 24/4).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Stabilizer elemen: B8,singleton stabilizer2,orbit3. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-15A, B32-15B, B32-15C, B32-15D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-15E tentang permutations memisahkan atom dalam a dan a′, subbab berikut B32-16A (Addition symmetric difference) mengerjakan memakai associativity via eight disjoint regions tiga unsur; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-15E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 16: Boolean ring dan karakteristik dua</h2></summary>
  <p><strong>Catatan:</strong> Equivalence ring diturunkan secara aljabar, tanpa mengimpor logical normal form. Definisi Bab: a+b=a△b, ab=a∧b; Boolean ring unital dengan x²=x untuk semua x. Batas Bab: Singleton quotient diizinkan sebagai zero ring khusus, asal B nontrivial.</p>

  <details>
  <summary><h3>A. Addition symmetric difference</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Addition symmetric difference: contoh Pada powerset addition adalah set beda simetris memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai associativity via eight disjoint regions tiga unsur; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai associativity via eight disjoint regions tiga unsur dan zero0 dan a+a=0 pada unit Addition symmetric difference.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai associativity via eight disjoint regions tiga unsur; • zero0 dan a+a=0; • membuktikan abelian grup</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam gelanggang Boolean unital, a+b=a△b, ab=a∧b, dan x²=x untuk setiap x; akibatnya karakteristiknya dua. Pertanyaan yang dijawab pada unit Addition symmetric difference: memakai associativity via eight disjoint regions tiga unsur. Notasi lokal: a+b=a△b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Split universe1 menjadi eight pairwise disjoint regions dari a,b,c;XOR selects regions odd membership,independent parentheses. Contoh kerja: Pada powerset addition adalah set beda simetris. 2) Commutativity obvious dari formula,zero0 dan a+a=0;sehingga abelian additive grup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada powerset addition adalah set beda simetris. Penyelesaian: Split universe1 menjadi eight pairwise disjoint regions dari a,b,c;XOR selects regions odd membership,independent parentheses. Pemeriksaan: Commutativity obvious dari formula,zero0 dan a+a=0;sehingga abelian additive grup. Latihan: membuktikan abelian grup.</p>

  <h4>Batas Cakupan</h4>
  <p>Ring Boolean unital; multiplication associative, x²=x; zero ring hanya sebagai quotient degenerat yang ditandai.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-16B, B32-16C, B32-16D, B32-16E, B32-16F; Orientasi: Pada B32-16B (Ring distributivity), pembaca perlu mengembangkan a∧(b△c); bekal dari B32-16A ialah memakai associativity via eight disjoint regions tiga unsur. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-16A→B32-16B dipertahankan: target meminta mengembangkan a∧(b△c), dan bekal memakai associativity via eight disjoint regions tiga unsur dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Ring distributivity</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Ring distributivity: contoh Multiplication meet associative dengan unit1 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengembangkan a∧(b△c); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendistribusikan a ke terms b∧c′ dan b′∧c dan memeriksa alasannya pada “Ring distributivity”.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan a∧(b△c); • memisahkan disjoint terms; • memperoleh a(b+c)=ab+ac</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Ring distributivity: mengembangkan a∧(b△c). Notasi lokal: a(b+c)=a∧(b△c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Distribute a ke terms b∧c′ dan b′∧c. Contoh kerja: Multiplication meet associative dengan unit1. 2) Minterms di dalam a menjadi exactly beda simetris ab,ac,sehingga distributivity ring;right side juga via commutative meet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Multiplication meet associative dengan unit1. Pada P({1, 2}), A={1}, B={1, 2}, ring sum A△B={2}, product A∩B={1}. A+A=∅ dan A²=A. Recover join A+B+AB={2}△{1}={1, 2}, dengan addition beda simetris. Penyelesaian: Distribute a ke terms b∧c′ dan b′∧c. Pemeriksaan: Minterms di dalam a menjadi exactly beda simetris ab,ac,sehingga distributivity ring;right side juga via commutative meet. Latihan: memperoleh a(b+c)=ab+ac. Fokus khas subbab: menelusuri distribusi perkalian irisan atas gabungan melalui minterm b∧c′ dan b′∧c, memeriksa bagaimana suku-suku beda simetris muncul persis satu kali pada himpunan bagian P({1,2}).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Ring distributivity": kesimpulan dibatasi pada fokus mengembangkan a∧(b△c);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-16A; Pemakai: B32-16E, B32-16F; Orientasi: Pada B32-16E (Memulihkan operasi lattice), pembaca perlu menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x; bekal dari B32-16B ialah mengembangkan a∧(b△c). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-16B→B32-16E dipertahankan: target meminta menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x, dan bekal mengembangkan a∧(b△c) dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Boolean ring char2</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Boolean ring char2: contoh Nonzero Gelanggang Boolean characteristic2 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengevaluasi(x+1)²=x+1 dan x²=x; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan (x+1)²=x+1 untuk x²+2x+1=x+1 dan memeriksa alasannya pada “Gelanggang Boolean char2”.</p>

  <h4>Poin bahasan</h4>
  <p>• mengevaluasi(x+1)²=x+1 dan x²=x; • menurunkan 2x=0; • khusus x=1 memberi 2=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Boolean ring char2: mengevaluasi(x+1)²=x+1 dan x²=x. Notasi lokal: x²=x pada unital Gelanggang Boolean.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Expand(x+1)²=x+1 untuk x²+2x+1=x+1. Contoh kerja: Nonzero Gelanggang Boolean characteristic2. 2) Cancel x²=x dan 1 untuk 2x=0;khusus x=1 memberi 2·1=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nonzero Gelanggang Boolean characteristic2. A+A=∅ dan A²=A. Penyelesaian: Expand(x+1)²=x+1 untuk x²+2x+1=x+1. Pemeriksaan: Cancel x²=x dan 1 untuk 2x=0;khusus x=1 memberi 2·1=0. Latihan: khusus x=1 memberi 2=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Boolean ring char2": kesimpulan dibatasi pada fokus mengevaluasi(x+1)²=x+1 dan x²=x;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-16A; Pemakai: B32-16D, B32-16E, B32-16F; Orientasi: Pada B32-16D (Commutativity Boolean ring), pembaca perlu mengembangkan(x+y)²=x+y; bekal dari B32-16C ialah mengevaluasi(x+1)²=x+1 dan x²=x. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-16C→B32-16D dipertahankan: target meminta mengembangkan(x+y)²=x+y, dan bekal mengevaluasi(x+1)²=x+1 dan x²=x dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Commutativity Boolean ring</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Commutativity Boolean ring: contoh Tidak mengasumsikan commutative sebelum membuktikannya memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengembangkan(x+y)²=x+y; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengembangkan x²+xy+yx+y²=x+y memberi xy+yx=0 dan memeriksa alasannya pada “Commutativity Gelanggang Boolean”.</p>

  <h4>Poin bahasan</h4>
  <p>• mengembangkan(x+y)²=x+y; • memperoleh xy+yx=0; • dengan 2=0 memperoleh xy=yx</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Commutativity Boolean ring: mengembangkan(x+y)²=x+y. Notasi lokal: (x+y)²=x+y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Expand x²+xy+yx+y²=x+y memberi xy+yx=0. Contoh kerja: Tidak mengasumsikan commutative sebelum membuktikannya. 2) Char2 memberi−yx=yx,sehingga xy=yx;commutativity bukan diasumsikan pada awal derivation.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak mengasumsikan commutative sebelum membuktikannya. A+A=∅ dan A²=A. Penyelesaian: Expand x²+xy+yx+y²=x+y memberi xy+yx=0. Pemeriksaan: Char2 memberi−yx=yx,sehingga xy=yx;commutativity bukan diasumsikan pada awal derivation. Latihan: dengan 2=0 memperoleh xy=yx. Latihan terhitung: pada ring Boolean P({1,2}), hitung {1}△{1,2} dan perkalian {1}·{1,2} (kunci: {2} dan {1}).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Commutativity Boolean ring": kesimpulan dibatasi pada fokus mengembangkan(x+y)²=x+y;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-16A, B32-16C; Pemakai: B32-16E, B32-16F; Orientasi: Pada B32-16E (Memulihkan operasi lattice), pembaca perlu menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x; bekal dari B32-16D ialah mengembangkan(x+y)²=x+y. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-16D→B32-16E dipertahankan: target meminta menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x, dan bekal mengembangkan(x+y)²=x+y dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Memulihkan operasi lattice</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Memulihkan operasi lattice: contoh Ring ideals sesuai Boolean ideals,diturunkan dari formulas memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa complement x(1+x)=0 dan join x, 1+x=1 dan memeriksa alasannya pada “Memulihkan operasi lattice”.</p>

  <h4>Poin bahasan</h4>
  <p>• menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x; • memeriksa complement dan distributif identities; • memperoleh invers constructions</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Memulihkan operasi lattice: menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x. Notasi lokal: x∧y=xy, x∨y=x+y+xy, x′=1+x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Check complement x(1+x)=0 dan join x,1+x=1. Contoh kerja: Ring ideals sesuai Boolean ideals,diturunkan dari formulas. 2) Expand lattice expressions dengan ring distributivity/idempotence;absorptions dan distributif laws hold,dan beda simetris recovered addition.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ring ideals sesuai Boolean ideals,diturunkan dari formulas. Penyelesaian: Check complement x(1+x)=0 dan join x,1+x=1. Pemeriksaan: Expand lattice expressions dengan ring distributivity/idempotence;absorptions dan distributif laws hold,dan beda simetris recovered addition. Latihan: memperoleh invers constructions.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Memulihkan operasi lattice": kesimpulan dibatasi pada fokus menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-16A, B32-16B, B32-16C, B32-16D; Pemakai: B32-16F; Orientasi: Pada B32-16F (Map Boolean dan ring), pembaca perlu hom Boolean menjaga beda simetris dan meet; bekal dari B32-16E ialah menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-16E→B32-16F dipertahankan: target meminta hom Boolean menjaga beda simetris dan meet, dan bekal menetapkan x∧y=xy, x∨y=x+y+xy, x′=1+x dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>F. Map Boolean dan ring</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Map Boolean dan ring: Equivalence struktur juga berlaku pada maps,bukan hanya objects. Gunakan ilustrasi tersebut untuk hom Boolean menjaga beda simetris dan meet; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat hom Boolean menjaga beda simetris dan meet dan unital ring hom menjaga join x+y+xy dan complement1+x pada unit Map Boolean dan ring.</p>

  <h4>Poin bahasan</h4>
  <p>• hom Boolean menjaga beda simetris dan meet; • unital ring hom menjaga join x+y+xy dan complement1+x; • memperoleh correspondence hom dua arah</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Map Boolean dan ring: hom Boolean menjaga beda simetris dan meet. Notasi lokal: f unital ring hom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) f(xy)=fx fy,f(x+y+xy)=fx+fy+fx fy,f(1+x)=1+fx memberi Boolean hom. Contoh kerja: hom Boolean menjaga beda simetris dan meet; unital ring hom menjaga join x+y+xy dan complement1+x; memperoleh correspondence hom dua arah. 2) Boolean hom preserves meet dan polynomial XOR expression,sehingga ring hom conversely.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hom Boolean menjaga beda simetris dan meet; unital ring hom menjaga join x+y+xy dan complement1+x; memperoleh correspondence hom dua arah. Penyelesaian: f(xy)=fx fy,f(x+y+xy)=fx+fy+fx fy,f(1+x)=1+fx memberi Boolean hom. Pemeriksaan: Boolean hom preserves meet dan polynomial XOR expression,sehingga ring hom conversely. Latihan: memperoleh correspondence hom dua arah.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Map Boolean dan ring: Equivalence struktur juga berlaku pada maps,bukan hanya objects. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-16A, B32-16B, B32-16C, B32-16D, B32-16E; Pemakai: B32-17B; Orientasi: Pada B32-17B (Product map ring), pembaca perlu mengirim r↦(ar, a′r); bekal dari B32-16F ialah hom Boolean menjaga beda simetris dan meet. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-16F→B32-17B dipertahankan: target meminta mengirim r↦(ar, a′r), dan bekal hom Boolean menjaga beda simetris dan meet dipakai dalam alasan review: Kartu lintas-bab menyatakan: Product map ring equivalent unital Boolean hom dengan relative units pada factors. Sumber B32-16F (Map Boolean dan ring) membahas • hom Boolean menjaga beda simetris dan meet; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 17: Pemecahan oleh idempotent</h2></summary>
  <p><strong>Catatan:</strong> Semua elemen Boolean ring idempotent dan membelah ring menjadi product. Definisi Bab: R Boolean unital, a²=a, a′=1+a; aR dan a′R units masing-masing a, a′. Batas Bab: Ini specialization Boolean, bukan general decomposition commutative ring theory.</p>

  <details>
  <summary><h3>A. Orthogonal idempotents</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Orthogonal idempotents: contoh Pasangan saling annihilate memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung aa′=a+a²=0; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung aa′=a+a²=0 dan a+a′=1 pada unit Orthogonal idempotents.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung aa′=a+a²=0; • a+a′=1; • memeriksa ideals aR, a′R</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk idempoten a²=a pada gelanggang Boolean unital, a′=1+a dan gelanggang terurai melalui ideal aR dan a′R. Pertanyaan yang dijawab pada unit Orthogonal idempotents: menghitung aa′=a+a²=0. Notasi lokal: a′=1+a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) aa′=a+a²=0 dan a+a′=1 di char2. Contoh kerja: Pasangan saling annihilate. 2) aR closed addition dan multiplication oleh R,unit relatif a;a′R analog,sehingga orthogonal ideals.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasangan saling annihilate. Pada F2×F2, a=(1, 0), a′=(0, 1), aa′=0 dan a+a′=1. Map (r1, r2)↦((r1, 0), (0, r2)) splits two ideals dengan relative units a, a′. Invers menjumlah factors. Penyelesaian: aa′=a+a²=0 dan a+a′=1 di char2. Pemeriksaan: aR closed addition dan multiplication oleh R,unit relatif a;a′R analog,sehingga orthogonal ideals. Latihan: memeriksa ideals aR, a′R.</p>

  <h4>Batas Cakupan</h4>
  <p>Ring Boolean unital; multiplication associative, x²=x; zero ring hanya sebagai quotient degenerat yang ditandai.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-17B, B32-17C, B32-17D, B32-17E; Orientasi: Pada B32-17B (Product map ring), pembaca perlu mengirim r↦(ar, a′r); bekal dari B32-17A ialah menghitung aa′=a+a²=0. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-17A→B32-17B dipertahankan: target meminta mengirim r↦(ar, a′r), dan bekal menghitung aa′=a+a²=0 dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Product map ring</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Product map ring: contoh Ring version splitting interval Bab7 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengirim r↦(ar, a′r); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengirim r↦(ar, a′r) dan invers(u, v)↦u+v pada unit Product map ring.</p>

  <h4>Poin bahasan</h4>
  <p>• mengirim r↦(ar, a′r); • invers(u, v)↦u+v; • membuktikan bijective ring hom</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Product map ring: mengirim r↦(ar, a′r). Notasi lokal: F(r)=(ar, a′r).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) G(u,v)=u+v memberi GF(r)=(a+a′)r=r. Contoh kerja: Ring version splitting interval Bab7; uji relasi r↦(ar, a′r) dan catat asumsi yang dipakai. 2) Orthogonality memberi FG(u,v)=(u,v),dan F respects product/addition;units relatif(a,a′).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ring version splitting interval Bab7. Invers menjumlah factors. Penyelesaian: G(u,v)=u+v memberi GF(r)=(a+a′)r=r. Pemeriksaan: Orthogonality memberi FG(u,v)=(u,v),dan F respects product/addition;units relatif(a,a′). Latihan: membuktikan bijective ring hom.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Product map ring": kesimpulan dibatasi pada fokus mengirim r↦(ar, a′r);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-16F, B32-17A; Pemakai: B32-17C, B32-17E; Orientasi: Pada B32-17C (Principal ideal identifikasi), pembaca perlu r≤a iff ar=r; bekal dari B32-17B ialah mengirim r↦(ar, a′r). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-17B→B32-17C dipertahankan: target meminta r≤a iff ar=r, dan bekal mengirim r↦(ar, a′r) dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Principal ideal identifikasi</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Principal ideal identifikasi: Tidak semua ideals infinite principal. Gunakan ilustrasi tersebut untuk r≤a iff ar=r; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat r≤a iff ar=r dan memperoleh↓a=aR pada unit Principal ideal identifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>• r≤a iff ar=r; • memperoleh↓a=aR; • menafsirkan top relatif sebagai unit a</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Principal ideal identifikasi: r≤a iff ar=r. Notasi lokal: r≤a iff ar=r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Boolean-order definition meet=product memberi equality criterion. Contoh kerja: r≤a iff ar=r; memperoleh↓a=aR; menafsirkan top relatif sebagai unit a. 2) Jika r∈aR,r=at maka ar=a²t=r;converse r=ar∈aR,sehingga↓a=aR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak semua ideals infinite principal. Invers menjumlah factors. Penyelesaian: Boolean-order definition meet=product memberi equality criterion. Pemeriksaan: Jika r∈aR,r=at maka ar=a²t=r;converse r=ar∈aR,sehingga↓a=aR. Latihan: menafsirkan top relatif sebagai unit a.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Principal ideal identifikasi: Tidak semua ideals infinite principal. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-17A, B32-17B; Pemakai: B32-17E; Orientasi: Pada B32-17E (Contoh dua coordinat), pembaca perlu memakai R=F2×F2, a=(1, 0); bekal dari B32-17C ialah r≤a iff ar=r. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-17C→B32-17E dipertahankan: target meminta memakai R=F2×F2, a=(1, 0), dan bekal r≤a iff ar=r dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Quotient ring Boolean</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Quotient ring Boolean: Quotient by maximal ideal berhingga menjadi F2. Gunakan ilustrasi tersebut untuk quotient oleh ideal tetap idempotent; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat quotient oleh ideal tetap idempotent dan ring addition relation a+b∈I sama a△b∈I pada unit Quotient ring Boolean.</p>

  <h4>Poin bahasan</h4>
  <p>• quotient oleh ideal tetap idempotent; • ring addition relation a+b∈I sama a△b∈I; • cocok Boolean quotient</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Quotient ring Boolean: quotient oleh ideal tetap idempotent. Notasi lokal: R/I quotient ring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) [r]²=[r²]=[r],jadi quotient Boolean. Contoh kerja: quotient oleh ideal tetap idempotent; ring addition relation a+b∈I sama a△b∈I; cocok Boolean quotient. 2) r−s=r+s=r△s di char2,sehingga equality ring classes sama Boolean quotient relation;operations match polynomial formulas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: quotient oleh ideal tetap idempotent; ring addition relation a+b∈I sama a△b∈I; cocok Boolean quotient. Penyelesaian: [r]²=[r²]=[r],jadi quotient Boolean. Pemeriksaan: r−s=r+s=r△s di char2,sehingga equality ring classes sama Boolean quotient relation;operations match polynomial formulas. Latihan: cocok Boolean quotient.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Quotient ring Boolean: Quotient by maximal ideal berhingga menjadi F2. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-10D, B32-17A; Pemakai: B32-17E; Orientasi: Pada B32-17E (Contoh dua coordinat), pembaca perlu memakai R=F2×F2, a=(1, 0); bekal dari B32-17D ialah quotient oleh ideal tetap idempotent. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-17D→B32-17E dipertahankan: target meminta memakai R=F2×F2, a=(1, 0), dan bekal quotient oleh ideal tetap idempotent dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Contoh dua coordinat</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Contoh dua coordinat: contoh Book32 bukan kursus medan extensions Buku20 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai R=F2×F2, a=(1, 0); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa pemecahan Gelanggang Boolean dua koordinat beserta relative units tiap faktor.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai R=F2×F2, a=(1, 0); • menghitung a′=(0, 1); • memperoleh dua factors F2</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Contoh dua coordinat: memakai R=F2×F2, a=(1, 0). Notasi lokal: R=F2×F2, a=(1, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) a′=1+a=(0,1),dan aR=F2×{0},a′R={0}×F2. Contoh kerja: Book32 bukan kursus medan extensions Buku20. 2) Product map(r1,r2)↦((r1,0), (0,r2)) mempunyai invers sum,concrete splitting.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam F2×F2, a=(1, 0), a′=(0, 1) memenuhi aa′=0 dan a+a′=(1, 1), dengan aR dan a′R masing-masing dua elemen. Latihan: Tulis product isomorphism r↦(ar, a′r) pada keempat elemen R dan periksa inverse melalui penjumlahan.</p>

  <h4>Batas Cakupan</h4>
  <p>R=F2×F2 pada contoh; penjumlahan di setiap koordinat modulo 2.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-17A, B32-17B, B32-17C, B32-17D; Pemakai: —; Orientasi: Transisi baca, bukan prasyarat graf: setelah B32-17E tentang memakai R=F2×F2, a=(1, 0), subbab berikut B32-18A (Semantics series) mengerjakan menelusuri jalur tertutup dua contacts; bandingkan perubahan pertanyaan tanpa menganggap contoh sebelumnya sebagai teorema baru; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-17E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 18: Model saklar series-parallel</h2></summary>
  <p><strong>Catatan:</strong> Rangkaian dipandang modulo perilaku switching ideal, bukan diagram literal. Definisi Bab: Input bits0/1; series=∧, parallel=∨, negated contact a′; equivalence iff output sama semua inputs. Batas Bab: Tanpa delay, hazards, tegangan atau klaim physical correctness.</p>

  <details>
  <summary><h3>A. Semantics series</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Semantics series: contoh Switch a series b memodelkan a∧b memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menelusuri jalur tertutup dua contacts; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menelusuri jalur tertutup dua contacts dan output1 iff keduanya1 pada unit Semantics series.</p>

  <h4>Poin bahasan</h4>
  <p>• menelusuri jalur tertutup dua contacts; • output1 iff keduanya1; • memberi truth check empat input</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan bit masukan 0/1, rangkaian seri dimodelkan oleh ∧, paralel oleh ∨, dan kontak bernegasi oleh a′; kesetaraan diuji pada semua masukan. Pertanyaan yang dijawab pada unit Semantics series: menelusuri jalur tertutup dua contacts. Notasi lokal: Series switches a, b∈{0, 1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Enumerasi00,01,10,11;path closed hanya11. Contoh kerja: Switch a series b memodelkan a∧b; uji relasi b∈{0, 1} dan catat asumsi yang dipakai. 2) Outputs0,0,0,1 sama meet truth function,di model ideal tanpa waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Switch a series b memodelkan a∧b. Untuk diagram(a∨b)∧(a∨b′), empat outputs pada 00, 01, 10, 11 ialah 0, 0, 1, 1. Itu sama a melalui distributivity dual. Equivalence ini input-output ideal, bukan jaminan delay, hazards, atau minimum biaya physical. Penyelesaian: Enumerasi00,01,10,11;path closed hanya11. Pemeriksaan: Outputs0,0,0,1 sama meet truth function,di model ideal tanpa waktu. Latihan: memberi truth check empat input.</p>

  <h4>Batas Cakupan</h4>
  <p>Inputs two-valued dan circuits ideal combinational; Tanpa delay, hazards, atau klaim optimality fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-18B, B32-18C, B32-18D, B32-18E; Orientasi: Pada B32-18B (Semantics parallel), pembaca perlu output1 bila setidaknya satu path tertutup; bekal dari B32-18A ialah menelusuri jalur tertutup dua contacts. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-18A→B32-18B dipertahankan: target meminta output1 bila setidaknya satu path tertutup, dan bekal menelusuri jalur tertutup dua contacts dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Semantics parallel</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Semantics parallel: Parallel contact duplicates a∨a=a. Gunakan ilustrasi tersebut untuk output1 bila setidaknya satu path tertutup; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat output1 bila setidaknya satu path tertutup dan memeriksa empat input pada unit Semantics parallel.</p>

  <h4>Poin bahasan</h4>
  <p>• output1 bila setidaknya satu path tertutup; • memeriksa empat input; • memodelkan join</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Semantics parallel: output1 bila setidaknya satu path tertutup. Notasi lokal: Parallel contacts a, b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada 00 kedua paths open,output0;pada 01,10,11 satu path closed,output1. Contoh kerja: output1 bila setidaknya satu path tertutup; memeriksa empat input; memodelkan join. 2) Outputs match join;dua copies a parallel memberi a∨a=a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Parallel contact duplicates a∨a=a. Penyelesaian: Pada 00 kedua paths open,output0;pada 01,10,11 satu path closed,output1. Pemeriksaan: Outputs match join;dua copies a parallel memberi a∨a=a. Latihan: memodelkan join.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas khusus Semantics parallel: Parallel contact duplicates a∨a=a. Jika syarat itu gagal, simpulan tidak boleh dipindahkan ke contoh lain.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-18A; Pemakai: B32-18C, B32-18D, B32-18E; Orientasi: Pada B32-18C (Quotient diagrams), pembaca perlu mendefinisikan evaluation tiap diagram; bekal dari B32-18B ialah output1 bila setidaknya satu path tertutup. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-18B→B32-18C dipertahankan: target meminta mendefinisikan evaluation tiap diagram, dan bekal output1 bila setidaknya satu path tertutup dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Quotient diagrams</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Quotient diagrams: contoh Diagram berbeda dapat satu elemen algebra functions memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mendefinisikan evaluation tiap diagram; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan evaluation tiap diagram dan equality fungsi equivalence pada unit Quotient diagrams.</p>

  <h4>Poin bahasan</h4>
  <p>• mendefinisikan evaluation tiap diagram; • equality fungsi equivalence; • composition respects equivalence</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Quotient diagrams: mendefinisikan evaluation tiap diagram. Notasi lokal: E(D):input assignments→{0, 1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Equality functions refleksif,symmetric,transitif,jadi diagram equivalence. Contoh kerja: Diagram berbeda dapat satu elemen algebra functions; uji relasi assignments→{0, 1} dan catat asumsi yang dipakai. 2) Composition gates memakai functions outputs,sehingga replacing equal subfunction preserves global function.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diagram berbeda dapat satu elemen algebra functions. Penyelesaian: Equality functions refleksif,symmetric,transitif,jadi diagram equivalence. Pemeriksaan: Composition gates memakai functions outputs,sehingga replacing equal subfunction preserves global function. Latihan: composition respects equivalence.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Quotient diagrams": kesimpulan dibatasi pada fokus mendefinisikan evaluation tiap diagram;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-18A, B32-18B; Pemakai: B32-18D, B32-18E; Orientasi: Pada B32-18D (Pengurangan cabang ideal), pembaca perlu memakai absorption a∨(a∧b)=a; bekal dari B32-18C ialah mendefinisikan evaluation tiap diagram. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-18C→B32-18D dipertahankan: target meminta memakai absorption a∨(a∧b)=a, dan bekal mendefinisikan evaluation tiap diagram dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Pengurangan cabang ideal</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Pengurangan cabang ideal: contoh Tidak mengklaim minimum physical cost memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai absorption a∨(a∧b)=a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai absorption a∨(a∧b)=a dan menghapus redundant branch pada unit Pengurangan cabang ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai absorption a∨(a∧b)=a; • menghapus redundant branch; • membandingkan connectivity semua input</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Pengurangan cabang ideal: memakai absorption a∨(a∧b)=a. Notasi lokal: D=a∨(a∧b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika a=0,kedua branches output0. Contoh kerja: Tidak mengklaim minimum physical cost. 2) Jika a=1,first branch already closed,jadi D=1 terlepas b;hapus redundant branch sebagai identity ideal,bukan cost theorem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak mengklaim minimum physical cost. Penyelesaian: Jika a=0,kedua branches output0. Pemeriksaan: Jika a=1,first branch already closed,jadi D=1 terlepas b;hapus redundant branch sebagai identity ideal,bukan cost theorem. Latihan: membandingkan connectivity semua input.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Pengurangan cabang ideal": kesimpulan dibatasi pada fokus memakai absorption a∨(a∧b)=a;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-18A, B32-18B, B32-18C; Pemakai: B32-18E; Orientasi: Pada B32-18E (Certificate riset switching), pembaca perlu menyederhanakan(a∨b)∧(a∨b′)∧(a∨b); bekal dari B32-18D ialah memakai absorption a∨(a∧b)=a. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-18D→B32-18E dipertahankan: target meminta menyederhanakan(a∨b)∧(a∨b′)∧(a∨b), dan bekal memakai absorption a∨(a∧b)=a dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Certificate riset switching</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Certificate riset switching: contoh Membedakan proof identity dan engineering performance memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menyederhanakan(a∨b)∧(a∨b′)∧(a∨b); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sertifikat kesetaraan perilaku circuit ideal melalui identitas dan tabel masukan lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>• menyederhanakan(a∨b)∧(a∨b′)∧(a∨b); • distributivity memberi a∨(b∧b′)=a; • memverifikasi empat inputs</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Certificate riset switching: menyederhanakan(a∨b)∧(a∨b′)∧(a∨b). Notasi lokal: D=(a∨b)∧(a∨b′)∧(a∨b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Dua factors pertama menjadi a∨(b∧b′)=a oleh distributivity dual. Contoh kerja: Membedakan proof identity dan engineering performance. 2) Remaining a∧(a∨b)=a;four-input-row check confirms behavior only.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Identitas switching (a∨b)∧(a∨b′)∧(a∨b)=a terverifikasi pada empat pasangan bits karena dua faktor pertama menjadi a∨(b∧b′)=a. Latihan: Buat tabel output lengkap pada (0, 0), (0, 1), (1, 0), (1, 1) dan tentukan cabang redundant melalui absorpsi.</p>

  <h4>Batas Cakupan</h4>
  <p>Contacts dua-valued combinational; tanpa delay, hazard, tegangan, atau klaim minimum implementasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-18A, B32-18B, B32-18C, B32-18D; Pemakai: B32-21D; Orientasi: Pada B32-21D (Dossier wiring certificate), pembaca perlu membandingkan NAND constructions dan M(s, a, a); bekal dari B32-18E ialah menyederhanakan(a∨b)∧(a∨b′)∧(a∨b). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-18E→B32-21D dipertahankan: target meminta membandingkan NAND constructions dan M(s, a, a), dan bekal menyederhanakan(a∨b)∧(a∨b′)∧(a∨b) dipakai dalam alasan review: Kartu lintas-bab menyatakan: Switching identity perlu truth certificate dan tidak membuktikan minimum physical cost. Sumber B32-18E (Certificate riset switching) membahas • menyederhanakan(a∨b)∧(a∨b′)∧(a∨b); •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 19: Gate NAND dan implementasi identitas</h2></summary>
  <p><strong>Catatan:</strong> Universal gate digunakan sebagai konstruksi circuit tertentu, bukan kursus fungsi Boolean lengkap. Definisi Bab: NAND(a, b)=(a∧b)′; two-valued ideal gate. Batas Bab: Normal forms dan logical completeness teori tetap cabang Logika.</p>

  <details>
  <summary><h3>A. Negasi dari NAND</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Negasi dari NAND: contoh Satu NAND(a,a) implements NOT memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memasang kedua inputs a; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memasang kedua inputs a dan output(a∧a)′=a′ pada unit Negasi dari NAND.</p>

  <h4>Poin bahasan</h4>
  <p>• memasang kedua inputs a; • output(a∧a)′=a′; • memakai idempotence</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gerbang NAND didefinisikan oleh NAND(a,b)=(a∧b)′; model ini memakai gerbang ideal dua nilai. Pertanyaan yang dijawab pada unit Negasi dari NAND: memasang kedua inputs a. Notasi lokal: N(a, b)=(a∧b)′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tie inputs keduanya a,sehingga output(a∧a)′. Contoh kerja: Satu NAND(a,a) implements NOT. 2) Idempotence mereduksi ke a′;satu gate sufficient pada construction ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu NAND(a, a) implements NOT. NAND(a, a)=a′; NAND(NAND(a, b), NAND(a, b))=a∧b bila first NAND output shared. Hitung dua gates, bukan tiga, karena satu node shared. Fanout ideal diperlukan dalam gate-count model ini. Penyelesaian: Tie inputs keduanya a,sehingga output(a∧a)′. Pemeriksaan: Idempotence mereduksi ke a′;satu gate sufficient pada construction ini. Latihan: memakai idempotence.</p>

  <h4>Batas Cakupan</h4>
  <p>Inputs two-valued dan circuits ideal combinational; Tanpa delay, hazards, atau klaim optimality fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-19B, B32-19C, B32-19D, B32-19E; Orientasi: Pada B32-19B (AND dua tahap), pembaca perlu memasang NAND pertama pada a, b; bekal dari B32-19A ialah memasang kedua inputs a. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-19A→B32-19B dipertahankan: target meminta memasang NAND pertama pada a, b, dan bekal memasang kedua inputs a dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. AND dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit AND dua tahap: contoh Dua NAND untuk construction ini,bukan optimality theorem umum memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memasang NAND pertama pada a, b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memasang NAND pertama pada a, b dan NAND kedua mengikat output ke dua inputs pada unit AND dua tahap.</p>

  <h4>Poin bahasan</h4>
  <p>• memasang NAND pertama pada a, b; • NAND kedua mengikat output ke dua inputs; • double complement memberi a∧b</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit AND dua tahap: memasang NAND pertama pada a, b. Notasi lokal: z=N(a, b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gate pertama memberi z=(a∧b)′. Contoh kerja: Dua NAND untuk construction ini,bukan optimality theorem umum. 2) Gate kedua N(z,z)=z′=a∧b memakai double complement.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua NAND untuk construction ini,bukan optimality theorem umum. Penyelesaian: Gate pertama memberi z=(a∧b)′. Pemeriksaan: Gate kedua N(z,z)=z′=a∧b memakai double complement. Latihan: double complement memberi a∧b.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "AND dua tahap": kesimpulan dibatasi pada fokus memasang NAND pertama pada a, b;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-19A; Pemakai: B32-19C, B32-19D, B32-19E; Orientasi: Pada B32-19C (OR melalui De Morgan gate), pembaca perlu membuat negasi a, b dengan tied NAND; bekal dari B32-19B ialah memasang NAND pertama pada a, b. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-19B→B32-19C dipertahankan: target meminta membuat negasi a, b dengan tied NAND, dan bekal memasang NAND pertama pada a, b dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. OR melalui De Morgan gate</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit OR melalui De Morgan gate: contoh Tiga NAND construction dengan input complements belum tersedia memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membuat negasi a, b dengan tied NAND; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat negasi a, b dengan tied NAND dan memberi dua output negasi sebagai inputs NAND ketiga pada unit OR melalui De Morgan gate.</p>

  <h4>Poin bahasan</h4>
  <p>• membuat negasi a, b dengan tied NAND; • memberi dua output negasi sebagai inputs NAND ketiga; • output a∨b</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit OR melalui De Morgan gate: membuat negasi a, b dengan tied NAND. Notasi lokal: z=N(N(a, a), N(b, b)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inner tied gates menghasilkan a′ dan b′. Contoh kerja: Tiga NAND construction dengan input complements belum tersedia; uji relasi z=N(N(a, a), N(b, b)) dan catat asumsi yang dipakai. 2) Outer gate memberi(a′∧b′)′=a∨b;hitung tiga gates jika input complements belum tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga NAND construction dengan input complements belum tersedia. Penyelesaian: Inner tied gates menghasilkan a′ dan b′. Pemeriksaan: Outer gate memberi(a′∧b′)′=a∨b;hitung tiga gates jika input complements belum tersedia. Latihan: output a∨b.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "OR melalui De Morgan gate": kesimpulan dibatasi pada fokus membuat negasi a, b dengan tied NAND;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-19A, B32-19B; Pemakai: B32-19D, B32-19E; Orientasi: Pada B32-19D (Menilai fanout), pembaca perlu membedakan satu output dibagi ke dua inputs dan dua gate terpisah; bekal dari B32-19C ialah membuat negasi a, b dengan tied NAND. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-19C→B32-19D dipertahankan: target meminta membedakan satu output dibagi ke dua inputs dan dua gate terpisah, dan bekal membuat negasi a, b dengan tied NAND dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Menilai fanout</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Menilai fanout: contoh Fanout ideal tidak membawa delay/drive-current guarantee memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membedakan satu output dibagi ke dua inputs dan dua gate terpisah; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung node output z hanya sekali sebagai shared wire dan memeriksa alasannya pada “Menilai fanout”.</p>

  <h4>Poin bahasan</h4>
  <p>• membedakan satu output dibagi ke dua inputs dan dua gate terpisah; • menghitung gates model; • menulis assumptions</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Menilai fanout: membedakan satu output dibagi ke dua inputs dan dua gate terpisah. Notasi lokal: N(z, z) tied inputs.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung node output z hanya sekali sebagai shared wire. Contoh kerja: Fanout ideal tidak membawa delay/drive-current guarantee; uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Distinguish penggunaan wire dua kali dari duplication gate penghasil z;gate count memerlukan ideal fanout assumption.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fanout ideal tidak membawa delay/drive-current guarantee. NAND(a, a)=a′; NAND(NAND(a, b), NAND(a, b))=a∧b bila first NAND output shared. Hitung dua gates, bukan tiga, karena satu node shared. Fanout ideal diperlukan dalam gate-count model ini. Penyelesaian: Hitung node output z hanya sekali sebagai shared wire. Pemeriksaan: Distinguish penggunaan wire dua kali dari duplication gate penghasil z;gate count memerlukan ideal fanout assumption. Latihan: menulis assumptions.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Menilai fanout": kesimpulan dibatasi pada fokus membedakan satu output dibagi ke dua inputs dan dua gate terpisah;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-19A, B32-19B, B32-19C; Pemakai: B32-21D; Orientasi: Pada B32-21D (Dossier wiring certificate), pembaca perlu membandingkan NAND constructions dan M(s, a, a); bekal dari B32-19D ialah membedakan satu output dibagi ke dua inputs dan dua gate terpisah. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-19D→B32-21D dipertahankan: target meminta membandingkan NAND constructions dan M(s, a, a), dan bekal membedakan satu output dibagi ke dua inputs dan dua gate terpisah dipakai dalam alasan review: Kartu lintas-bab menyatakan: Gate count construction memerlukan declared sharing/fanout model. Sumber B32-19D (Menilai fanout) membahas • membedakan satu output dibagi ke dua inputs dan dua gate terpisah; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Kegagalan wiring tertukar</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Kegagalan wiring tertukar: contoh AND output0,OR output1 pada witness itu memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengganti parallel dan series; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengganti parallel dan series dan memilih input(1, 0) pada unit Kegagalan wiring tertukar.</p>

  <h4>Poin bahasan</h4>
  <p>• mengganti parallel dan series; • memilih input(1, 0); • menunjukkan outputs berbeda</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Kegagalan wiring tertukar: mengganti parallel dan series. Notasi lokal: AND versus OR di input(a, b)=(1, 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Series output1∧0=0. Contoh kerja: AND output0,OR output1 pada witness itu. 2) Parallel output1∨0=1;witness ini membantah equivalence jika wiring tertukar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: AND output0,OR output1 pada witness itu. Penyelesaian: Series output1∧0=0. Pemeriksaan: Parallel output1∨0=1;witness ini membantah equivalence jika wiring tertukar. Latihan: menunjukkan outputs berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Kegagalan wiring tertukar": kesimpulan dibatasi pada fokus mengganti parallel dan series;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-19A, B32-19B, B32-19C; Pemakai: B32-20E; Orientasi: Pada B32-20E (Komposisi blok circuit), pembaca perlu mengganti subcircuit dengan equivalent block; bekal dari B32-19E ialah mengganti parallel dan series. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-19E→B32-20E dipertahankan: target meminta mengganti subcircuit dengan equivalent block, dan bekal mengganti parallel dan series dipakai dalam alasan review: Kartu lintas-bab menyatakan: Witness AND versus OR menjelaskan mengapa substitusi blok perlu actual function equivalence. Sumber B32-19E (Kegagalan wiring tertukar) membahas • mengganti parallel dan series; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 20: Multiplexer dan isolasi blok</h2></summary>
  <p><strong>Catatan:</strong> Algebra memilih cabang lewat selector yang complemented. Definisi Bab: M(s, a, b)=(s∧a)∨(s′∧b); circuits ideal combinational. Batas Bab: Bukan teori normal-form Shannon expansion umum atau sequential logic.</p>

  <details>
  <summary><h3>A. Dua mode selector</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dua mode selector: contoh Selector tidak disebut free parameter continuous memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengevaluasi s=1 dan s=0; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mensubstitusikan s=1 memberi a∨0=a dan memeriksa alasannya pada “Dua mode selector”.</p>

  <h4>Poin bahasan</h4>
  <p>• mengevaluasi s=1 dan s=0; • mendapatkan a dan b; • menyatakan domain two-valued</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Multiplexer M(s,a,b)=(s∧a)∨(s′∧b) memilih salah satu masukan data menurut bit seleksi s. Pertanyaan yang dijawab pada unit Dua mode selector: mengevaluasi s=1 dan s=0. Notasi lokal: M(s, a, b)=(s∧a)∨(s′∧b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi s=1 memberi a∨0=a. Contoh kerja: Selector tidak disebut free parameter continuous. 2) Substitusi s=0 memberi 0∨b=b;selector two-valued dan inputs data roles tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selector tidak disebut free parameter continuous. M(s, a, b) pada s=1 gives a, pada s=0 gives b. Dengan data a=b=1, output1 pada kedua selector values. Dengan b=a′, output1 tepat saat s=a, pada empat pairs selector/data. Penyelesaian: Substitusi s=1 memberi a∨0=a. Pemeriksaan: Substitusi s=0 memberi 0∨b=b;selector two-valued dan inputs data roles tetap. Latihan: menyatakan domain two-valued.</p>

  <h4>Batas Cakupan</h4>
  <p>Inputs two-valued dan circuits ideal combinational; Tanpa delay, hazards, atau klaim optimality fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-20B, B32-20C, B32-20D, B32-20E; Orientasi: Pada B32-20B (Disjoint branches), pembaca perlu menghitung (s∧a)∧(s′∧b)=0; bekal dari B32-20A ialah mengevaluasi s=1 dan s=0. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-20A→B32-20B dipertahankan: target meminta menghitung (s∧a)∧(s′∧b)=0, dan bekal mengevaluasi s=1 dan s=0 dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Disjoint branches</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Disjoint branches: contoh Ideal exclusivity tidak mencegah hazard physical memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk menghitung (s∧a)∧(s′∧b)=0; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung (s∧a)∧(s′∧b)=0 dan memperjelas branch exclusivity pada unit Disjoint branches.</p>

  <h4>Poin bahasan</h4>
  <p>• menghitung (s∧a)∧(s′∧b)=0; • memperjelas branch exclusivity; • tidak mengekstrapolasi timing</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Disjoint branches: menghitung (s∧a)∧(s′∧b)=0. Notasi lokal: u=s∧a, v=s′∧b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Meet u∧v=(s∧s′)∧a∧b=0. Contoh kerja: Ideal exclusivity tidak mencegah hazard physical. 2) Jadi branches disjoint algebraically;tidak menyimpulkan transitions physical bebas hazard.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ideal exclusivity tidak mencegah hazard physical. Penyelesaian: Meet u∧v=(s∧s′)∧a∧b=0. Pemeriksaan: Jadi branches disjoint algebraically;tidak menyimpulkan transitions physical bebas hazard. Latihan: tidak mengekstrapolasi timing.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Disjoint branches": kesimpulan dibatasi pada fokus menghitung (s∧a)∧(s′∧b)=0;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-20A; Pemakai: B32-20C, B32-20D, B32-20E; Orientasi: Pada B32-20C (Mux identitas data sama), pembaca perlu memasang a=b; bekal dari B32-20B ialah menghitung (s∧a)∧(s′∧b)=0. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-20B→B32-20C dipertahankan: target meminta memasang a=b, dan bekal menghitung (s∧a)∧(s′∧b)=0 dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Mux identitas data sama</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Mux identitas data sama: contoh Gate network dapat diganti wire pada model ideal memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memasang a=b; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memasang a=b dan memakai distributivity a∧(s∨s′) pada unit Mux identitas data sama.</p>

  <h4>Poin bahasan</h4>
  <p>• memasang a=b; • memakai distributivity a∧(s∨s′); • output a</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Mux identitas data sama: memasang a=b. Notasi lokal: M(s, a, a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Factor a untuk a∧(s∨s′). Contoh kerja: Gate network dapat diganti wire pada model ideal. 2) Complement join1 memberi output a;wire replacement valid untuk ideal input-output behavior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gate network dapat diganti wire pada model ideal. Penyelesaian: Factor a untuk a∧(s∨s′). Pemeriksaan: Complement join1 memberi output a;wire replacement valid untuk ideal input-output behavior. Latihan: output a. Latihan terhitung: pada mux dengan s=1, s′=0, a=1, b=0, tentukan output (kunci: a=1 sebab selektor memilih data pertama). Fokus khas subbab: membuktikan identitas multiplekser ketika kedua masukan data sama persis, melalui faktorisasi a∧(s∨s′)=a berkat hukum komplemen s∨s′=1, sehingga jaringan gerbang boleh diganti satu kawat tunggal pada model ideal.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Mux identitas data sama": kesimpulan dibatasi pada fokus memasang a=b;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-20A, B32-20B; Pemakai: B32-20E; Orientasi: Pada B32-20E (Komposisi blok circuit), pembaca perlu mengganti subcircuit dengan equivalent block; bekal dari B32-20C ialah memasang a=b. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-20C→B32-20E dipertahankan: target meminta mengganti subcircuit dengan equivalent block, dan bekal memasang a=b dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Mux complementary data</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Mux complementary data: contoh Tidak membuka teori semua Boolean functions memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai b=a′; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai b=a′ dan menulis M(s, a, a′) pada unit Mux complementary data.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai b=a′; • menulis M(s, a, a′); • menguji delapan assignments; • membedakan selector dan data roles</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Mux complementary data: memakai b=a′. Notasi lokal: M(s, a, a′).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada s=1 output a,pada s=0 output a′. Contoh kerja: Tidak membuka teori semua Boolean functions. 2) Empat(s,a) pairs memberi 1 pada(1,1), (0,0),nol pada lainnya;cek roles selector/data,b tidak independent setelah substitution.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tidak membuka teori semua Boolean functions. Penyelesaian: Pada s=1 output a,pada s=0 output a′. Pemeriksaan: Empat(s,a) pairs memberi 1 pada(1,1), (0,0),nol pada lainnya;cek roles selector/data,b tidak independent setelah substitution. Latihan: menguji delapan assignments. Latihan terhitung: dengan output (s∧a)∨(s′∧b), nilai pada (s,a,b)=(0,1,0) ialah 0 (kunci). Latihan terhitung lanjutan: nilai output pada (s,a,b)=(1,0,1) ialah 0 sebab selektor memilih a (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Mux complementary data": kesimpulan dibatasi pada fokus memakai b=a′;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-20A, B32-20B; Pemakai: B32-20E; Orientasi: Pada B32-20E (Komposisi blok circuit), pembaca perlu mengganti subcircuit dengan equivalent block; bekal dari B32-20D ialah memakai b=a′. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-20D→B32-20E dipertahankan: target meminta mengganti subcircuit dengan equivalent block, dan bekal memakai b=a′ dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Komposisi blok circuit</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Komposisi blok circuit: contoh Equivalence black-box tidak berarti internal wiring sama memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk mengganti subcircuit dengan equivalent block; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengganti subcircuit dengan equivalent block dan congruence semantics menjaga output global pada unit Komposisi blok circuit.</p>

  <h4>Poin bahasan</h4>
  <p>• mengganti subcircuit dengan equivalent block; • congruence semantics menjaga output global; • menulis interface inputs</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Komposisi blok circuit: mengganti subcircuit dengan equivalent block. Notasi lokal: C(D) context circuit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika E(D)=E(D′),outputs di interface sama setiap assignment. Contoh kerja: Equivalence black-box tidak berarti internal wiring sama. 2) Induksi topological gates setelah interface memberi E(C(D))=E(C(D′));wiring internal boleh berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Equivalence black-box tidak berarti internal wiring sama. Penyelesaian: Jika E(D)=E(D′),outputs di interface sama setiap assignment. Pemeriksaan: Induksi topological gates setelah interface memberi E(C(D))=E(C(D′));wiring internal boleh berbeda. Latihan: menulis interface inputs.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Komposisi blok circuit": kesimpulan dibatasi pada fokus mengganti subcircuit dengan equivalent block;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-19E, B32-20A, B32-20B, B32-20C, B32-20D; Pemakai: B32-21D; Orientasi: Pada B32-21D (Dossier wiring certificate), pembaca perlu membandingkan NAND constructions dan M(s, a, a); bekal dari B32-20E ialah mengganti subcircuit dengan equivalent block. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-20E→B32-21D dipertahankan: target meminta membandingkan NAND constructions dan M(s, a, a), dan bekal mengganti subcircuit dengan equivalent block dipakai dalam alasan review: Kartu lintas-bab menyatakan: Equality interface functions menjamin komposisi dossier preserves output. Sumber B32-20E (Komposisi blok circuit) membahas • mengganti subcircuit dengan equivalent block; •…. Ini prasyarat konten, bukan sekadar kedekatan topik. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>
<details>
<summary><h2>Bab 21: Dossier struktur dan switching</h2></summary>
  <p><strong>Catatan:</strong> Setiap klaim dipisahkan antara algebra, finite classification dan model gate. Definisi Bab: B finite nontrivial untuk dossier atoms; circuits ideal two-valued. Batas Bab: Tanpa Stone duality infinite, model theory, normal forms atau physical circuit optimization.</p>

  <details>
  <summary><h3>A. Dossier B8 atoms</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier B8 atoms: contoh Delapan unsur dan tiga atom memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membangun P({1, 2, 3}); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun P({1, 2, 3}) dan menulis atom map dan complement pada unit Dossier B8 atoms.</p>

  <h4>Poin bahasan</h4>
  <p>• membangun P({1, 2, 3}); • menulis atom map dan complement; • menghitung principal ideal↓{1, 2}</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dossier membatasi klasifikasi atom pada aljabar Boolean berhingga nontrivial dan memakai model rangkaian kombinatorial dua nilai. Pertanyaan yang dijawab pada unit Dossier B8 atoms: membangun P({1, 2, 3}). Notasi lokal: B=P({1, 2, 3}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atom singletons;Φ(A) set singletons contained A memberi bijection8unsur. Contoh kerja: Delapan unsur dan tiga atom; uji relasi B=P({1, 2, 3}) dan catat asumsi yang dipakai. 2) Ideal↓{1,2}={∅,{1},{2},{1,2}} size4,dan complement relatif universe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Delapan unsur dan tiga atom. P({1, 2, 3}) punya eight unsur; ideal P({1}) dua members tetapi quotient four classes. Pullback dari surjection3→2 injective hom4→8, tetapi tidak surjective. Pisahkan ketiga counts sebelum menguji wiring ideal. Penyelesaian: Atom singletons;Φ(A) set singletons contained A memberi bijection8unsur. Pemeriksaan: Ideal↓{1,2}={∅,{1},{2},{1,2}} size4,dan complement relatif universe. Latihan: menghitung principal ideal↓{1, 2}.</p>

  <h4>Batas Cakupan</h4>
  <p>B berhingga tak trivial untuk classification; sets pada powerset examples berhingga; semua hom unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B32-21B, B32-21C, B32-21D, B32-21E; Orientasi: Pada B32-21B (Dossier quotient menghapus atom), pembaca perlu memakai I=P({1}); bekal dari B32-21A ialah membangun P({1, 2, 3}). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-21A→B32-21B dipertahankan: target meminta memakai I=P({1}), dan bekal membangun P({1, 2, 3}) dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>B. Dossier quotient menghapus atom</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier quotient menghapus atom: contoh Zero class dua unsur,tetapi quotient empat unsur memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memakai I=P({1}); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi A ke{2, 3}; zero class{∅, {1}} dan memeriksa alasannya pada “Dossier quotient menghapus atom”.</p>

  <h4>Poin bahasan</h4>
  <p>• memakai I=P({1}); • memberi quotient map S↦S\{1}; • menghitung empat quotient classes</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier quotient menghapus atom: memakai I=P({1}). Notasi lokal: I=P({1})⊆P({1, 2, 3}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Restrict A ke{2,3};zero class{∅,{1}}. Contoh kerja: Zero class dua unsur,tetapi quotient empat unsur. 2) Tiap output subset{2,3} punya dua representatives,sehingga four quotient classes,bukan dua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Zero class dua unsur,tetapi quotient empat unsur. Penyelesaian: Restrict A ke{2,3};zero class{∅,{1}}. Pemeriksaan: Tiap output subset{2,3} punya dua representatives,sehingga four quotient classes,bukan dua. Latihan: menghitung empat quotient classes.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier quotient menghapus atom": kesimpulan dibatasi pada fokus memakai I=P({1});; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-21A; Pemakai: B32-21E; Orientasi: Pada B32-21E (Peta pemilik Boolean), pembaca perlu merujuk poset/kisi33 sebagai struktur umum; bekal dari B32-21B ialah memakai I=P({1}). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-21B→B32-21E dipertahankan: target meminta merujuk poset/kisi33 sebagai struktur umum, dan bekal memakai I=P({1}) dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>C. Dossier hom contravariant</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier hom contravariant: contoh Hom P2→P3 inj tetapi tidak onto memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2 dan menulis invers-image hom pada unit Dossier hom contravariant.</p>

  <h4>Poin bahasan</h4>
  <p>• memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2; • menulis invers-image hom; • menguji injectivity/non-surjectivity</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier hom contravariant: memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2. Notasi lokal: u:{a, b, c}→{1, 2}, ua=ub=1, uc=2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Preimages singletons ialah{a,b} dan{c};u onto,sehingga hom injective. Contoh kerja: Hom P2→P3 inj tetapi tidak onto; uji relasi c}→{1, 2} dan catat asumsi yang dipakai. 2) Tidak ada preimage singleton{a} karena fiber a,b tak terpisah,jadi bukan surjective.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hom P2→P3 inj tetapi tidak onto. P({1, 2, 3}) punya eight unsur; ideal P({1}) dua members tetapi quotient four classes. Pullback dari surjection3→2 injective hom4→8, tetapi tidak surjective. Pisahkan ketiga counts sebelum menguji wiring ideal. Penyelesaian: Preimages singletons ialah{a,b} dan{c};u onto,sehingga hom injective. Pemeriksaan: Tidak ada preimage singleton{a} karena fiber a,b tak terpisah,jadi bukan surjective. Latihan: menguji injectivity/non-surjectivity.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier hom contravariant": kesimpulan dibatasi pada fokus memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-14D, B32-14E, B32-21A; Pemakai: B32-21E; Orientasi: Pada B32-21E (Peta pemilik Boolean), pembaca perlu merujuk poset/kisi33 sebagai struktur umum; bekal dari B32-21C ialah memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2. Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-21C→B32-21E dipertahankan: target meminta merujuk poset/kisi33 sebagai struktur umum, dan bekal memilih u:{a, b, c}→{1, 2}, u(a)=u(b)=1, u(c)=2 dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>D. Dossier wiring certificate</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Dossier wiring certificate: contoh Mengurangi gate count bukan bukti minimal semua implementations memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk membandingkan NAND constructions dan M(s, a, a); jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi NAND AND/OR constructions pada empat input pairs dan mux-data-sama pada semua(s, a) dan memeriksa alasannya pada “Dossier wiring certificate”.</p>

  <h4>Poin bahasan</h4>
  <p>• membandingkan NAND constructions dan M(s, a, a); • menyusun table input lengkap; • membatasi klaim ke ideal behavior</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Dossier wiring certificate: membandingkan NAND constructions dan M(s, a, a). Notasi lokal: Ideal gate certificates.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluate NAND AND/OR constructions pada empat input pairs dan mux-data-sama pada semua(s,a). Contoh kerja: Mengurangi gate count bukan bukti minimal semua implementations; uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Cocokkan tables dengan simplified expressions;laporkan gate count construction,tanpa optimality atau physics claim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengurangi gate count bukan bukti minimal semua implementations. Penyelesaian: Evaluate NAND AND/OR constructions pada empat input pairs dan mux-data-sama pada semua(s,a). Pemeriksaan: Cocokkan tables dengan simplified expressions;laporkan gate count construction,tanpa optimality atau physics claim. Latihan: membatasi klaim ke ideal behavior. Latihan terhitung: NAND(1,1)=0 sedangkan NAND(1,0)=1 (kunci).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Dossier wiring certificate": kesimpulan dibatasi pada fokus membandingkan NAND constructions dan M(s, a, a);; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-18E, B32-19D, B32-20E, B32-21A; Pemakai: B32-21E; Orientasi: Pada B32-21E (Peta pemilik Boolean), pembaca perlu merujuk poset/kisi33 sebagai struktur umum; bekal dari B32-21D ialah membandingkan NAND constructions dan M(s, a, a). Bawa asumsi yang telah diperiksa, bukan seluruh contoh sebagai hipotesis baru; Catatan: Edge B32-21D→B32-21E dipertahankan: target meminta merujuk poset/kisi33 sebagai struktur umum, dan bekal membandingkan NAND constructions dan M(s, a, a) dipakai dalam alasan review: Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
  <details>
  <summary><h3>E. Peta pemilik Boolean</h3></summary>
  <p><strong>Catatan:</strong> Catatan unit Peta pemilik Boolean: contoh Kesetaraan aljabar Boolean dengan berbatas berkomplemen kisi distributif dimiliki32 memberi satu ilustrasi, bukan bukti umum. Gunakan ilustrasi tersebut untuk merujuk poset/kisi33 sebagai struktur umum; jangan memperluasnya ke semua kasus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan equivalence struktur Boolean dan kisi berbatas distributif dan berkomplemen, serta memisahkannya dari bentuk normal logika dan model switching ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• merujuk poset/kisi33 sebagai struktur umum; • menahan propositional equivalence dan bentuk normal di Logika; • menandai model digital</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan yang dijawab pada unit Peta pemilik Boolean: merujuk poset/kisi33 sebagai struktur umum. Notasi lokal: Struktur Boolean versus topik tetangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan equivalence Boolean dengan kisi berbatas distributif dan berkomplemen sebagai hasil struktur buku ini. Contoh kerja: Kesetaraan aljabar Boolean dengan berbatas berkomplemen kisi distributif dimiliki32; uji relasi a∧b=b∧a dan a∨b=b∨a dan catat asumsi yang dipakai. 2) Pisahkan kisi umum Buku33,bentuk normal di Logika,dan switching hanya model ideal;tidak menarik Stone infinite conclusion.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kesetaraan aljabar Boolean dengan berbatas berkomplemen kisi distributif dimiliki32. Penyelesaian: Nyatakan equivalence Boolean dengan kisi berbatas distributif dan berkomplemen sebagai hasil struktur buku ini. Pemeriksaan: Pisahkan kisi umum Buku33,bentuk normal di Logika,dan switching hanya model ideal;tidak menarik Stone infinite conclusion. Latihan: menandai model digital.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Cakupan subbab "Peta pemilik Boolean": kesimpulan dibatasi pada fokus merujuk poset/kisi33 sebagai struktur umum;; syarat umum mengikuti subbab pertama bab ini, dan hasil tidak dipindahkan ke struktur yang lebih umum tanpa bukti tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B32-21A, B32-21B, B32-21C, B32-21D; Pemakai: —; Orientasi: Penutup Buku 32: unit B32-21E mengakhiri Dossier struktur dan switching dengan merujuk poset/kisi33 sebagai struktur umum; catat batas yang digunakan dan jangan memperluasnya ke rumpun lain; Catatan: Tidak ada pemakai prasyarat terverifikasi yang keluar dari B32-21E dalam review ini. Karena itu Pemakai ditampilkan sebagai —; hubungan urutan baca ke unit selanjutnya tidak dicatat sebagai prasyarat. Sumber: B. A. Davey dan H. A. Priestley, Introduction to Lattices and Order, 2nd ed. (2002), Bab 4 (Modular, Distributive and Boolean Lattices).</p>

</details>
</details>

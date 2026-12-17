<h1>Aturan Inferensi Predikat dan Argumen Berkuantor</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> aturan inferensi predikat (instansiasi universal $\forall E$, generalisasi universal $\forall I$, instansiasi eksistensial $\exists E$, generalisasi eksistensial $\exists I$), syarat <em>eigenvariable</em> dan saksi baru, urutan penerapan aturan, argumen berkuantor sah, kesalahan generalisasi dan saksi, contoh penyangkal, serta kajian kasus data terbatas. Negasi berkuantor menjadi milik Buku 10, aturan inferensi proposisional murni menjadi milik Buku 12, dan pembuktian formal lanjutan menjadi milik rumpun 03 (Pembuktian Matematis).</p>

<details>
<summary><h2>Bab 1: Aturan instansiasi universal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aturan $\forall E$, yaitu cara memperoleh kasus tertentu dari pernyataan universal. Fokusnya meliputi pilihan term tertutup, pemeriksaan bentuk formula, deret instansiasi, serta peran domain tak kosong. Bab ini belum membahas aturan inferensi berkuantor lainnya secara rinci.</p>

  <details>
  <summary><h3>A. Dari semua ke satu contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan perpindahan dari klaim tentang setiap anggota domain ke kasus satu anggota tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa pernyataan universal menyediakan setiap kasus yang sesuai, bukan hanya kasus yang sudah disebutkan dalam premis.</p>
  <h4>Poin bahasan</h4><ul><li>Universalitas sebagai sumber contoh individual.</li><li>Perbedaan premis universal dan kesimpulan instansinya.</li><li>Penggunaan aturan dalam argumen berkuantor.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika $\varphi(x)$ adalah formula dengan kemungkinan kemunculan bebas $x$, maka $\forall x\,\varphi(x)$ menyatakan bahwa semua anggota domain memenuhi formula itu. Aturan $\forall E$ mengizinkan pemilihan suatu term tertutup $t$ yang merujuk pada anggota domain, lalu mengganti kemunculan bebas $x$ dengan $t$ secara bebas tangkapan, ditulis $\varphi[t/x]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari premis yang bentuk utamanya universal, berlaku $\forall x\,\varphi(x)\vdash\varphi[t/x]$. Syarat bentuk utama penting: aturan diterapkan pada formula yang paling luar adalah $\forall x$, bukan pada bagian di dalam formula lain. Contoh: dari $\forall u\,L(u)$, dengan $L$ menyatakan “adalah ringan” dan domain benda di laboratorium, diperoleh $L(s)$ untuk konstanta tertutup $s$ yang menamai sebuah benda.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam domain alat musik, dari $\forall z\,M(z)$, dengan $M$ berarti “terbuat dari kayu”, gunakan $t=v$ untuk memperoleh $M(v)$; $v$ menamai sebuah biola.</li><li><strong>Latihan 1:</strong> Dari $\forall x\,C(x)$, tulis instansiasi untuk konstanta tertutup $k$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa aturan ini tidak langsung mengizinkan pengambilan kesimpulan dari $\forall x\,C(x)\lor S$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada satu langkah $\forall E$, bukan pembuktian lengkap atau aturan kuantor lain. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1, “$\forall E$”.</p>
  <h4>Keterkaitan</h4><p>Aturan ini menjadi dasar deret instansiasi di subbab E. Lambang $\vdash$ menandai keterderivasian, sedangkan $\models$ menyatakan konsekuensi semantik.</p>
  <h4>Kesalahan umum</h4><p>Mengira instansiasi menghasilkan klaim baru yang lebih kuat daripada premis, atau menerapkan aturan pada bagian formula yang bukan operator utamanya. Periksa pula bahwa term yang dipilih merujuk pada anggota domain yang sedang digunakan.</p>
  </details>

  <details>
  <summary><h3>B. Contoh bilangan asli</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mempraktikkan $\forall E$ pada formula aritmetika dengan domain $\mathbb{N}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung instansiasi numerik dan membedakan bentuk logis hasil substitusi dari pemeriksaan kebenaran aritmetiknya.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan bilangan sebagai term tertutup.</li><li>Evaluasi ruas setelah substitusi.</li><li>Kebergantungan kesimpulan pada kebenaran premis universal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Domain contoh ini adalah $\mathbb{N}=\{0,1,2,\ldots\}$. Term tertutup seperti $4$ dan $0$ tidak memiliki variabel bebas. Formula $\forall n\in\mathbb{N}\,(n^2\ge n)$ berarti setiap bilangan asli memenuhi pertidaksamaan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil formula yang berada di bawah kuantor, lalu ganti variabel terikat pada kemunculan bebasnya dengan term pilihan. Dari $\forall n\in\mathbb{N}\,(n^2\ge n)$, substitusi $t=4$ memberi $4^2\ge4$, yaitu $16\ge4$. Substitusi $t=0$ memberi $0^2\ge0$, yaitu $0\ge0$. Kedua hasil merupakan kasus dari satu premis universal; evaluasi numerik mengonfirmasi bahwa keduanya benar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $\mathbb{N}$, gunakan premis $\forall n\in\mathbb{N}\,(n^2\ge n)$ dengan $t=4$ dan $t=0$ seperti di atas. Premisnya benar untuk semua anggota domain tersebut.</li><li><strong>Latihan 1:</strong> Dari $\forall m\in\mathbb{N}\,(m+2>m)$, tulis hasil substitusi $t=3$.</li><li><strong>Latihan 2:</strong> Evaluasi hasil substitusi $t=1$ dari premis yang sama.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh ini menilai instansiasi dan evaluasi bilangan asli, bukan membuktikan identitas atau teorema aritmetika umum. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1, “$\forall E$”.</p>
  <h4>Keterkaitan</h4><p>Kasus numerik memperlihatkan penerapan mekanis aturan, sedangkan subbab D memeriksa apakah inferensi tetap sah ketika sebuah premis universal ternyata salah.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan kebenaran premis universal hanya karena beberapa instansiasinya benar. $\forall E$ mempertahankan konsekuensi dari premis, tetapi tidak membuktikan bahwa premis tersebut benar pada seluruh domain.</p>
  </details>

  <details>
  <summary><h3>C. Substitusi term tertutup dan penangkapan variabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan substitusi yang menghindari perubahan makna akibat ikatan variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan $\varphi[t/x]$ secara tepat, terutama saat formula memiliki kuantor lain dengan variabel yang dapat berkonflik.</p>
  <h4>Poin bahasan</h4><ul><li>Term tertutup sebagai pilihan instansiasi.</li><li>Substitusi pada kemunculan bebas, bukan kemunculan terikat.</li><li>Penghindaran penangkapan variabel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Term $t$ tertutup jika tidak mengandung variabel bebas. Notasi $\varphi[t/x]$ berarti mengganti kemunculan bebas $x$ dalam $\varphi$ oleh $t$. Penangkapan terjadi bila variabel dalam $t$ menjadi terikat oleh kuantor di dalam $\varphi$ setelah penggantian. Syarat ini menjaga makna substitusi; penggunaan konstanta tertutup sering menghindari masalah tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam domain bilangan bulat, ambil $\forall x\,\exists y\,(x<y)$. Dengan term tertutup $t=c$, yaitu konstanta yang menamai suatu bilangan bulat, diperoleh $\exists y\,(c<y)$. Kemunculan terikat $y$ tetap terikat, sedangkan $x$ diganti. Jika term mengandung variabel, periksa apakah variabel itu akan tertangkap oleh kuantor dalam formula; bila perlu, ubah nama variabel terikat terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam domain bilangan bulat, instansiasi $\forall x\,\exists y\,(x<y)$ dengan $t=c$ menghasilkan $\exists y\,(c<y)$, bukan formula dengan $x$ bebas.</li><li><strong>Latihan 1:</strong> Untuk $\forall r\,H(r,d)$, tulis instansiasi dengan konstanta tertutup $e$.</li><li><strong>Latihan 2:</strong> Tentukan kemunculan variabel yang diganti dalam $\forall x\,(A(x)\land\exists z\,B(x,z))$ saat $t=k$.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah ketepatan sintaktis substitusi, bukan teori lengkap tentang kesetaraan formula atau perubahan nama variabel. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1, “$\forall E$”.</p>
  <h4>Keterkaitan</h4><p>Substitusi bebas tangkapan melengkapi syarat term tertutup pada subbab A dan membantu memeriksa validitas langkah pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengganti kemunculan $x$ yang sudah terikat kuantor lain, dan jangan membiarkan substitusi mengubah variabel bebas menjadi terikat. Pastikan juga nama konstanta yang dipilih memang merujuk pada anggota domain.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa keabsahan instansiasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan pemeriksaan bentuk dan makna untuk menilai langkah $\forall E$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan langkah instansiasi yang sah dari penerapan aturan pada formula yang salah bentuk atau premis yang tidak tersedia.</p>
  <h4>Poin bahasan</h4><ul><li>Operator utama premis.</li><li>Kecocokan hasil substitusi.</li><li>Uji konsekuensi semantik dengan contoh penyangkal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Suatu langkah sah secara sintaktis jika formula premis berbentuk $\forall x\,\varphi(x)$ pada operator utamanya dan hasilnya tepat $\varphi[t/x]$. Secara semantik, $\Gamma\models\psi$ berarti setiap penafsiran yang membuat semua anggota $\Gamma$ benar juga membuat $\psi$ benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa berurutan: identifikasi kuantor paling luar, tentukan cakupan variabelnya, pilih term tertutup yang merujuk pada anggota domain, lakukan substitusi bebas tangkapan, lalu cocokkan kesimpulan. Sebagai contoh penyangkal, domainnya $\{p,q\}$, dengan $p\ne q$, $U$ benar hanya pada $p$, dan $V$ benar pada keduanya. Premis $(\forall x\,U(x))\lor(\forall x\,V(x))$ benar, tetapi kesimpulan $U(q)$ salah. Karena itu, aturan $\forall E$ tidak dapat diterapkan langsung pada bagian kiri disjungsi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam domain $\{p,q\}$ dengan penafsiran pada prosedur di atas, formula $(\forall x\,U(x))\lor(\forall x\,V(x))$ benar melalui bagian kedua, sedangkan $U(q)$ salah. Langkah ke kesimpulan itu tidak sah.</li><li><strong>Latihan 1:</strong> Periksa apakah dari $\forall z\,K(z)$ dapat diperoleh $K(a)$ untuk konstanta tertutup $a$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa premis $\exists x\,K(x)$ tidak menjadi dasar aturan $\forall E$.</li></ul>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini terbatas pada $\forall E$ dan pembacaan konsekuensi; teknik pembuktian formal lanjutan termasuk rumpun Pembuktian Matematis. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1, “$\forall E$”.</p>
  <h4>Keterkaitan</h4><p>Uji semantik membantu menemukan kesalahan yang tidak tampak dari bentuk tulisan saja; subbab E menerapkan pemeriksaan serupa pada beberapa langkah berturut-turut.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kuantor universal yang muncul di mana saja dalam premis dapat langsung diinstansiasi. Aturan hanya berlaku saat formula yang dipakai sebagai premis memiliki kuantor universal sebagai operator utama.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun deret instansiasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pencatatan beberapa penerapan $\forall E$ dari satu premis universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun deret langkah yang teratur, mencatat sumber setiap kesimpulan, dan tidak mencampur instansiasi dengan pembuktian premis.</p>
  <h4>Poin bahasan</h4><ul><li>Pengulangan aturan pada premis yang sama.</li><li>Penomoran baris dan pencatatan alasan.</li><li>Ketepatan pilihan term pada domain tertentu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Deret instansiasi adalah urutan formula yang masing-masing diperoleh dengan menerapkan $\forall E$ pada premis universal yang tersedia. Sebuah term tertutup boleh dipilih kembali atau diganti dengan term tertutup lain, selama setiap pilihan merujuk pada anggota domain yang dimaksud.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis premis universal, pilih term pertama, catat hasil beserta alasan $\forall E$, lalu ulangi untuk term berikutnya. Misalnya, dalam domain bilangan bulat, dari $\forall z\,(z+1>z)$ diperoleh $a+1>a$ dan $b+1>b$, dengan $a$ dan $b$ konstanta yang menamai bilangan bulat. Kedua baris diturunkan langsung dari premis yang sama. Tidak diperlukan kesimpulan baru yang menghubungkan $a$ dan $b$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain bilangan bulat, baris 1: $\forall z\,(z+1>z)$, premis; baris 2: $a+1>a$, $\forall E$ dari baris 1; baris 3: $b+1>b$, $\forall E$ dari baris 1.</li><li><strong>Latihan 1:</strong> Dari $\forall u\,T(u)$, tulis dua instansiasi berurutan untuk konstanta $r$ dan $s$.</li><li><strong>Latihan 2:</strong> Tandai premis asal dan aturan yang digunakan pada setiap baris latihan pertama.</li></ul>
  <h4>Batas Cakupan</h4><p>Deret ini hanya mengulang instansiasi; ia bukan pembuktian bahwa premis universal benar. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1, “$\forall E$”.</p>
  <h4>Keterkaitan</h4><p>Pencatatan baris menyiapkan pembaca untuk argumen berkuantor yang menggunakan beberapa aturan. Syarat aturan lain tidak disimpulkan dari latihan ini.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengubah konstanta tanpa menjelaskan bahwa setiap baris tetap berasal dari premis, atau mencatat hasil yang tidak sama dengan substitusi variabel pada formula asal.</p>
  </details>

  <details>
  <summary><h3>F. Batas cakupan dan domain tak kosong</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum batas penggunaan $\forall E$ dan kaitannya dengan asumsi mengenai domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pemilihan term sesuai domain serta membedakan aturan instansiasi dari klaim tentang apakah domain memiliki anggota.</p>
  <h4>Poin bahasan</h4><ul><li>Term harus menamai anggota domain.</li><li>Asumsi domain tak kosong dalam pembacaan kuantor.</li><li>Batas bab terhadap aturan kuantor lain.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Domain $D$ adalah himpunan objek yang menjadi jangkauan variabel. Pada semantik standar, domain struktur orde pertama tak kosong. Konstanta yang muncul dalam bahasa ditafsirkan sebagai anggota domain. Karena itu, term tertutup yang dipakai pada $\forall E$ menunjuk objek dalam domain penafsiran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\forall x\,\varphi(x)$ benar pada $D$, setiap anggota $D$ memenuhi $\varphi$. Maka, untuk term tertutup $t$ yang menamai anggota domain, instansiasi $\varphi[t/x]$ benar pada penafsiran itu. Jangan menyamakan hal ini dengan aturan untuk memperkenalkan kuantor eksistensial atau universal. Contoh: pada domain satu unsur $\{w\}$, dari $\forall x\,J(x)$ diperoleh $J(w)$. Jika domain kosong diizinkan dalam suatu sistem, tidak ada term yang menamai anggotanya, sehingga alasan pemilihan saksi untuk instansiasi tidak tersedia.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam domain tak kosong $\{w\}$, interpretasikan $J$ benar pada $w$. Premis $\forall x\,J(x)$ menghasilkan instansiasi $J(w)$.</li><li><strong>Latihan 1:</strong> Dalam domain $\{d\}$, tulis instansiasi $\forall x\,F(x)$ dengan konstanta yang menamai $d$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa term untuk instansiasi harus menunjuk anggota domain penafsiran.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini membahas $\forall E$, bukan $\forall I$, $\exists E$, $\exists I$, atau perdebatan sistem dengan domain kosong. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1 dan 36.3, “$\forall E$” dan “Empty domains”.</p>
  <h4>Keterkaitan</h4><p>Pemahaman domain menjadi prasyarat bagi aturan kuantor lain yang dibahas di bab berikutnya. Rujukan tambahan untuk aturan kuantor: Open Logic Project (2026), “Natural Deduction: Quantifier Rules”; Zach et al. (2024), Bagian 2.5.3; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai objek di luar domain sebagai term instansiasi, atau menyimpulkan bahwa satu instansiasi membuktikan klaim universal. Periksa domain, bentuk utama formula, dan term tertutup sebelum menerapkan aturan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Generalisasi universal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kapan hasil tentang unsur sembarang dapat digeneralisasi menjadi pernyataan universal melalui $\forall I$. Fokusnya ialah syarat unsur yang dipilih, larangan ketergantungan pada asumsi terbuka, dan pemeriksaan nama bebas. Bab ini tidak membahas negasi berkuantor atau pembuktian formal lanjutan.</p>

  <details>
  <summary><h3>A. Dari sembarang unsur ke semua</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan gagasan dasar generalisasi universal dari unsur yang dipilih tanpa kekhususan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa bukti untuk unsur sembarang dapat mendukung kesimpulan universal, asalkan unsur itu tidak dipilih berdasarkan sifat khusus atau asumsi yang membatasi.</p>
  <h4>Poin bahasan</h4><ul><li>Bedakan bukti tentang satu unsur tertentu dari bukti tentang sembarang unsur.</li><li>Generalisasi mengikat kemunculan bebas variabel yang dipilih.</li><li>Kesimpulan harus sesuai dengan domain pembicaraan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan $\forall I$ menyimpulkan $\forall x\,\varphi(x)$ setelah $\varphi(c)$ dibuktikan, dengan syarat nama $c$ mewakili unsur sembarang dan tidak bergantung pada asumsi terbuka yang membatasi nilainya. Notasi substitusi ditulis $\varphi[c/x]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema ringkasnya: dari $\varphi(c)$, simpulkan $\forall x\,\varphi(x)$ hanya jika syarat unsur sembarang terpenuhi. Periksa domain $D$, identifikasi semua asumsi aktif, lalu pastikan kesimpulan tidak mengandung syarat khusus yang hanya berlaku bagi $c$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{N}$, ambil $c$ sembarang dan tetapkan $\varphi(x): x+0=x$. Karena $c+0=c$, diperoleh $\forall x\in\mathbb{N}\,(x+0=x)$ melalui $\forall I$.</li><li><strong>Latihan 1:</strong> Nyatakan syarat yang harus diperiksa sebelum menggeneralisasi dari $\varphi(c)$ ke $\forall x\,\varphi(x)$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa bukti hanya untuk $c=0$ tidak membuktikan $\forall x\in\mathbb{N}\,(x+0=x)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan peran $\forall I$ tanpa mengulang rincian aturan pada Bab 1–4. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.4; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Generalisasi universal melengkapi $\forall E$: yang pertama bergerak dari unsur sembarang ke semua unsur, sedangkan yang kedua menerapkan pernyataan universal pada term tertentu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu contoh yang benar sudah cukup untuk membuktikan pernyataan universal. Kesimpulan universal memerlukan alasan yang berlaku bagi setiap anggota domain, bukan hanya nilai yang kebetulan diperiksa.</p>
  </details>

  <details>
  <summary><h3>B. Syarat eigenvariable dan unsur sembarang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah status nama sementara yang dipakai sebagai unsur sembarang dalam penerapan $\forall I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konstanta yang benar-benar bebas dari nama yang telah terikat oleh informasi khusus dalam asumsi atau konteks pembuktian.</p>
  <h4>Poin bahasan</h4><ul><li>Nama eigenvariable menandai unsur sembarang, bukan saksi khusus.</li><li>Nama tidak boleh muncul bebas dalam asumsi terbuka yang menjadi sandaran hasil.</li><li>Penggantian nama baru tidak menghapus ketergantungan logis yang sudah ada.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta $c$ dapat berfungsi sebagai eigenvariable ketika diperkenalkan tanpa batasan khusus. Untuk menyimpulkan $\forall x\,\varphi(x)$ dari $\varphi(c)$, kesimpulan tidak boleh bergantung pada asumsi terbuka yang menyebut $c$ secara bebas atau menetapkan sifat khusus baginya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menerapkan $\forall I$, telusuri asumsi yang masih terbuka. Jika suatu asumsi memuat $c$ bebas, hasil dapat bergantung pada pilihan $c$ itu dan generalisasi tidak sah. Periksa pula bahwa penggantian $c$ dengan nama lain tidak mengubah alasan pembuktian.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{R}$, misalkan $c$ dipilih dengan syarat $c&gt;0$. Dari asumsi itu diperoleh $c&gt;0$, tetapi tidak sah menyimpulkan $\forall x\in\mathbb{R}\,(x&gt;0)$: pemilihan $c$ tidak sembarang.</li><li><strong>Latihan 1:</strong> Tentukan apakah nama $c$ masih bebas dalam asumsi terbuka $\varphi(c)$.</li><li><strong>Latihan 2:</strong> Berikan alasan mengapa nama eigenvariable tidak boleh diperlakukan sebagai saksi tertentu.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas syarat eigenvariable untuk $\forall I$, bukan keseluruhan teori variabel terikat. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.4; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Syarat unsur sembarang berpasangan dengan syarat saksi baru pada $\exists E$, tetapi keduanya memiliki fungsi dan arah inferensi yang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap huruf yang belum dikuantifikasi otomatis boleh digeneralisasi. Statusnya bergantung pada asumsi terbuka dan cara nama itu diperkenalkan, bukan pada bentuk hurufnya.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pembuktian aritmetika</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan generalisasi universal pada bukti bahwa kuadrat bilangan genap tetap genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun argumen aritmetika yang menunjukkan peran unsur sembarang, asumsi sementara, dan penutupan asumsi sebelum $\forall I$.</p>
  <h4>Poin bahasan</h4><ul><li>Mulai dengan bilangan bulat sembarang $c$.</li><li>Gunakan definisi genap sebagai kelipatan dua.</li><li>Generalisasikan hanya setelah implikasi untuk $c$ diperoleh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n\in\mathbb{Z}$, predikat “$n$ genap” berarti terdapat $k\in\mathbb{Z}$ sehingga $n=2k$. Bentuk target ialah $\forall n\in\mathbb{Z}\,(n\text{ genap}\to n^2\text{ genap})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil $c$ sembarang dalam $\mathbb{Z}$ dan andaikan $c$ genap. Maka ada $k\in\mathbb{Z}$ dengan $c=2k$. Akibatnya $c^2=(2k)^2=4k^2=2(2k^2)$. Karena $2k^2\in\mathbb{Z}$, $c^2$ genap. Jadi $c\text{ genap}\to c^2\text{ genap}$. Tutup asumsi, lalu gunakan $\forall I$ pada $c$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $c=6$, ambil $k=3$. Maka $c^2=36=2(18)$, sehingga kuadratnya genap. Contoh ini mengilustrasikan perhitungan; generalisasi berasal dari argumen untuk $c$ sembarang.</li><li><strong>Latihan 1:</strong> Tunjukkan bahwa $2k^2$ merupakan bilangan bulat jika $k\in\mathbb{Z}$.</li><li><strong>Latihan 2:</strong> Tandai langkah yang memungkinkan penerapan $\forall I$.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh ini memakai definisi genap, tanpa mengembangkan teori pembuktian aritmetika. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.4; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Struktur contoh ini dapat dipakai sebagai pola untuk hasil berbentuk universal atas implikasi, selama pembuktian kasus sembarang tidak memiliki asumsi khusus yang tersisa.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada contoh numerik seperti $c=6$ lalu mengklaim hasil untuk semua bilangan bulat. Perhitungan satu nilai bukan bukti bagi unsur sembarang.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa larangan asumsi terbuka</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pemeriksaan apakah hasil tentang nama sementara masih bergantung pada asumsi yang membatasi nama tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kegagalan generalisasi yang terjadi ketika asumsi terbuka menyebut unsur yang hendak digeneralisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Asumsi terbuka tetap menjadi dasar bagi baris yang diturunkan darinya.</li><li>Kesimpulan universal tidak boleh mewarisi batasan khusus pada unsur.</li><li>Uji model dapat memperlihatkan bahwa langkah tersebut tidak sah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Asumsi terbuka ialah asumsi yang belum dilepas dalam derivasi. Jika $\varphi(c)$ diperoleh hanya dari asumsi yang memuat $c$ bebas, maka $\forall I$ pada $c$ tidak dibenarkan selama asumsi itu masih terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit derivasi dengan menandai asumsi aktif pada baris $\varphi(c)$. Tanyakan apakah asumsi itu tetap benar untuk setiap penggantian $c$. Jika tidak, jangan menyimpulkan $\forall x\,\varphi(x)$. Melepas asumsi kemudian tidak mengesahkan langkah generalisasi yang sebelumnya melanggar syarat.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{0,1\}$, tetapkan $c=0$ dan $P=\{0\}$. Dari asumsi terbuka $P(c)$, diperoleh $P(c)$, tetapi $\forall x\in D\,P(x)$ salah karena $P(1)$ salah. Maka generalisasi dari baris itu tidak sah.</li><li><strong>Latihan 1:</strong> Sebutkan asumsi terbuka yang menghalangi generalisasi pada contoh.</li><li><strong>Latihan 2:</strong> Jelaskan apa yang berubah jika bukti $P(c)$ tidak bergantung pada asumsi $P(c)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada larangan asumsi terbuka untuk $\forall I$, bukan aturan pelepasan asumsi secara menyeluruh. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.4; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi syarat eigenvariable pada Subbab B dan menjadi langkah audit sebelum menyatakan kesimpulan universal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa karena nama $c$ tampak umum, asumsi yang menyebutnya dapat diabaikan. Ketergantungan pada asumsi harus diperiksa dalam derivasi, bukan ditentukan dari tampilan nama.</p>
  </details>

  <details>
  <summary><h3>E. Audit penggunaan nama bebas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa cakupan nama bebas agar generalisasi tidak mengikat variabel atau unsur yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penggantian variabel yang tepat dari perubahan argumen predikat yang tidak dibenarkan oleh bukti.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa posisi nama dalam setiap argumen predikat.</li><li>Generalisasi atas satu posisi tidak mengubah posisi lain.</li><li>Uji kesahihan dengan interpretasi yang membuat premis benar dan kesimpulan salah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam $P(a,x)$, variabel $x$ dan konstanta $a$ menempati posisi berbeda. Generalisasi terhadap posisi kedua menghasilkan $\forall x\,P(a,x)$; hal itu tidak mengikuti hanya dari satu fakta $P(a,a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit substitusi dengan membandingkan rumus sebelum dan sesudah generalisasi. Tentukan variabel yang hendak diikat, lacak kemunculan bebasnya, lalu pertahankan semua argumen lain. Jika fakta awal hanya memberi satu pasangan, fakta itu tidak menjamin predikat berlaku bagi setiap nilai posisi yang digeneralisasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{0,1\}$, tetapkan $a=0$ dan $P=\{(0,0)\}$. Premis $P(a,a)$ benar, tetapi $\forall x\in D\,P(a,x)$ salah karena $P(0,1)$ salah. Jadi generalisasi salah dari $P(a,a)$ ke $\forall x\,P(a,x)$.</li><li><strong>Latihan 1:</strong> Tunjukkan posisi argumen mana yang berubah pada generalisasi keliru tersebut.</li><li><strong>Latihan 2:</strong> Berikan interpretasi yang membedakan $P(a,a)$ dari $\forall x\,P(a,x)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini menitikberatkan cakupan dan nama bebas dalam penerapan $\forall I$, bukan teori substitusi lengkap. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.4; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Audit nama bebas menghubungkan syarat unsur sembarang dengan ketelitian notasi predikat dan mencegah perubahan makna saat variabel dikuantifikasi.</p>
  <h4>Kesalahan umum</h4><p>Membaca $P(a,a)$ seolah-olah menyatakan bahwa setiap unsur memenuhi $P$ pada argumen kedua. Satu pasangan yang memenuhi relasi tidak memberikan cakupan universal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Instansiasi eksistensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memakai pernyataan eksistensial melalui saksi sementara dan aturan $\exists E$, termasuk syarat bahwa konstanta saksi baru tidak boleh muncul pada kesimpulan atau asumsi terbuka. Fokusnya adalah inferensi yang sah, bukan pembuktian formal lanjutan.</p>

  <details>
  <summary><h3>A. Dari ada ke satu saksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa keberadaan suatu objek memungkinkan penalaran dengan satu saksi sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa $\exists x\,\varphi(x)$ menjamin adanya objek yang memenuhi $\varphi$, tanpa menetapkan identitas objek tersebut.</p>
  <h4>Poin bahasan</h4><ul><li>Eksistensi menyatakan bahwa setidaknya satu anggota domain memenuhi predikat.</li><li>Saksi sementara dipakai hanya untuk memperoleh konsekuensi yang berlaku tanpa bergantung pada identitasnya.</li><li>Aturan $\exists E$ bukan izin untuk memilih objek tertentu yang tidak dijamin premis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk domain $D$, $\exists x\,\varphi(x)$ berarti ada anggota $D$ yang memenuhi $\varphi$. Dalam penggunaan $\exists E$, nama saksi bersifat sementara dan tidak boleh menjadi bagian dari kesimpulan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\exists x\,\varphi(x)$, buka subbukti dengan asumsi $\varphi(a)$, lalu turunkan $\chi$. Jika $a$ tidak muncul pada premis eksistensial, $\chi$, atau asumsi terbuka lain, simpulkan $\chi$ dengan $\exists E$. Skema ringkas: $\exists x\,\varphi(x),\ [\varphi(a)]\vdash\chi$, maka $\exists x\,\varphi(x)\vdash\chi$ dengan syarat kebaruan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain peserta lomba, dari $\exists x\,P(x)$ dan premis $\forall x(P(x)\to Q(x))$, ambil saksi sementara $a$; diperoleh $Q(a)$, sehingga $\exists x\,Q(x)$ melalui $\exists I$. Kesimpulan tidak menyebut $a$ sebagai nama tetap.</li><li><strong>Latihan 1:</strong> Pada domain buku, jelaskan mengapa $\exists x\,P(x)$ tidak cukup untuk menyimpulkan $P(b)$ bagi konstanta tetap $b$.</li><li><strong>Latihan 2:</strong> Tentukan apakah kesimpulan $\exists x\,Q(x)$ bergantung pada identitas saksi dalam skema tersebut.</li></ul>
  <h4>Batas Cakupan</h4><p>Negasi berkuantor dibahas di Buku 10, sedangkan aturan proposisional murni di Buku 12. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.5; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, aturan $\exists\text{Elim}$.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi subbab B–E. Aturan $\exists I$ dan $\forall E$ dibahas pada bagian lain Buku 13; pembuktian formal lanjutan termasuk rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Menganggap saksi sementara sebagai nama objek tertentu, atau menyimpulkan bahwa setiap objek memenuhi predikat hanya karena ada satu objek yang memenuhinya.</p>
  </details>

  <details>
  <summary><h3>B. Memberi nama saksi baru</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan syarat kebaruan konstanta saat membuka subbukti untuk $\exists E$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan konstanta sementara secara terkendali agar kesimpulan tidak bergantung pada pilihan saksi tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Konstanta $a$ menamai saksi sementara, bukan objek yang telah dikenal.</li><li>Konstanta itu tidak boleh muncul pada premis $\exists x\,\varphi(x)$, kesimpulan $\chi$, maupun asumsi terbuka selain asumsi saksi itu sendiri.</li><li>Kesegaran nama mencegah informasi yang tidak diberikan premis masuk ke dalam derivasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta baru atau *fresh constant* ialah nama yang belum digunakan dalam konteks relevan. Untuk menerapkan $\exists E$ pada $\exists x\,\varphi(x)$, asumsi sementara adalah $\varphi(a)$ dengan $a$ baru; setelah subbukti ditutup, $a$ tidak boleh tersisa pada $\chi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konteks, pilih nama baru $a$, asumsikan $\varphi(a)$, dan turunkan $\chi$. Pastikan $a$ tidak ada pada $\exists x\,\varphi(x)$, $\chi$, atau asumsi terbuka lain. Baru kemudian lepaskan asumsi sementara dengan $\exists E$. Jika syarat gagal, pilih nama lain atau susun ulang argumen.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $D=\{\text{pulau}_1,\text{pulau}_2\}$ dengan $P(x)$ = “berpenghuni” ($P=\{\text{pulau}_1\}$) dan $R(x)$ = “memiliki pelabuhan” ($R=\{\text{pulau}_2\}$), premis $\exists x\,P(x)$ dan $R(a)$ (dengan $a=\text{pulau}_2$) keduanya benar. Jika saksi untuk $\exists x\,P(x)$ secara keliru diberi nama $a$ yang sudah terpakai oleh $R(a)$, diperoleh $P(a)\land R(a)$ lalu $\exists x\,(P(x)\land R(x))$ yang salah; ini membuktikan kewajiban memilih konstanta baru $b$ di luar premis terbuka.</li><li><strong>Latihan 1:</strong> Uji apakah $a$ dapat dipakai jika premis lain yang masih terbuka ialah $R(a)$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa kesimpulan $Q(a)$ tidak memenuhi syarat pelepasan asumsi saksi.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan teori pembuktian formal lanjutan. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.5; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, aturan $\exists\text{Elim}$ dan syarat *eigenvariable*.</p>
  <h4>Keterkaitan</h4><p>Perhatikan hubungan dengan $\forall I$: keduanya membatasi nama sementara agar generalisasi atau pelepasan asumsi tidak melampaui informasi yang tersedia. Sumber terkait: Zach et al. (2024), *Sets, Logic, Computation*, Bagian 2.5.3.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta yang sudah muncul dalam asumsi terbuka, membiarkannya muncul pada kesimpulan, atau menganggap nama baru berarti saksi unik.</p>
  </details>

  <details>
  <summary><h3>C. Contoh bilangan dan keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini menunjukkan penggunaan saksi baru untuk memperoleh kesimpulan eksistensial yang lebih lemah dari premis aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penerapan $\exists E$ pada klaim tentang bilangan bulat, kemudian menghapus nama saksi dari kesimpulan.</p>
  <h4>Poin bahasan</h4><ul><li>Premis menyatakan adanya bilangan bulat lebih dari sepuluh yang habis dibagi enam.</li><li>Bilangan yang habis dibagi enam adalah genap karena $6=2\cdot3$.</li><li>Kesimpulan hanya menyatakan adanya bilangan bulat genap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Domainnya $\mathbb{Z}$. “$n$ habis dibagi $6$” berarti terdapat $k\in\mathbb{Z}$ sehingga $n=6k$. “$n$ genap” berarti terdapat $m\in\mathbb{Z}$ sehingga $n=2m$. Predikat dan saksi digunakan dalam batas subbukti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari premis $\exists n\in\mathbb{Z}\,(n>10\land n\text{ habis dibagi }6)$, ambil konstanta baru $a$ dan asumsikan $a>10\land a\text{ habis dibagi }6$. Maka $a=6k$ untuk suatu $k\in\mathbb{Z}$, sehingga $a=2(3k)$ dan $a$ genap. Dengan $\exists I$, peroleh $\exists n\in\mathbb{Z}\,(n\text{ genap})$. Terapkan $\exists E$; $a$ tidak muncul pada premis atau kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Derivasi di atas menggunakan domain $\mathbb{Z}$ dan menyimpulkan $\exists n\in\mathbb{Z}\,(n\text{ genap})$.</li><li><strong>Latihan 1:</strong> Nyatakan definisi keterbagian dengan kuantor sebelum menggunakan saksi $a$.</li><li><strong>Latihan 2:</strong> Tunjukkan langkah aljabar yang menyatakan $6k=2(3k)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Argumen ini berfokus pada $\exists E$, bukan teori keterbagian. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.5; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, aturan $\exists\text{Elim}$.</p>
  <h4>Keterkaitan</h4><p>Contoh menggabungkan saksi eksistensial, fakta aritmetika, dan $\exists I$. Keterampilan menyusun bukti terperinci dibahas lebih lanjut dalam rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Menulis $a$ pada kesimpulan akhir, atau menyimpulkan bahwa semua bilangan bulat genap dari satu saksi yang genap.</p>
  </details>

  <details>
  <summary><h3>D. Subbukti dan pelepasan asumsi eksistensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada struktur subbukti yang memungkinkan asumsi saksi dilepaskan secara sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan asumsi sementara $\varphi(a)$ dari premis tetap dan mengetahui kapan $\exists E$ dapat menutup subbukti.</p>
  <h4>Poin bahasan</h4><ul><li>Subbukti dimulai setelah premis eksistensial tersedia.</li><li>Konstanta saksi hanya berlaku di dalam subbukti yang bersangkutan.</li><li>Kesimpulan subbukti harus sama dengan kesimpulan yang hendak diturunkan dari premis eksistensial.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Asumsi terbuka ialah asumsi yang belum dilepaskan pada suatu langkah. Dalam penerapan $\exists E$, asumsi $\varphi(a)$ ditutup setelah derivasi mencapai $\chi$. Nama $a$ harus baru terhadap premis eksistensial, $\chi$, dan asumsi terbuka lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema: dari premis $\exists x\,\varphi(x)$, buka subbukti dengan $\varphi(a)$; turunkan $\chi$; tutup subbukti dan tulis $\chi$ melalui $\exists E$. Secara ringkas, jika $\varphi(a)\vdash\chi$ dan syarat kebaruan terpenuhi, maka $\exists x\,\varphi(x)\vdash\chi$. Premis lain yang dipakai tetap terbuka, tetapi tidak boleh memuat $a$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain kendaraan, dari premis tunggal $\exists x\,(L(x)\land E(x))$ (“ada kendaraan beroda empat yang bertenaga listrik”), buka subbukti dengan saksi baru $c$ dan asumsikan $L(c)\land E(c)$. Dengan eliminasi konjungsi peroleh $E(c)$, lalu dengan $\exists I$ peroleh $\exists x\,E(x)$. Tutup subbukti dan keluarkan $\exists x\,E(x)$ melalui $\exists E$ karena $c$ tidak muncul pada kesimpulan maupun asumsi terbuka lain.</li><li><strong>Latihan 1:</strong> Tandai asumsi yang masih terbuka sebelum dan sesudah penerapan $\exists E$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa $\exists x\,Q(x)$ dapat menjadi $\chi$, tetapi $Q(a)$ tidak.</li></ul>
  <h4>Batas Cakupan</h4><p>Aturan proposisional di dalam subbukti hanya dipakai sebagai pendukung, bukan fokus bab. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.5; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, $\exists\text{Elim}$.</p>
  <h4>Keterkaitan</h4><p>Format subbukti menghubungkan penggunaan saksi dengan disiplin asumsi pada derivasi. Lihat juga Magnus &amp; Zach, Bab 37, *Proofs with quantifiers*.</p>
  <h4>Kesalahan umum</h4><p>Melepaskan asumsi sebelum memperoleh $\chi$, memakai premis yang memuat $a$, atau membawa hasil yang masih bergantung pada $a$ keluar dari subbukti.</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan kesimpulan bebas saksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pemeriksaan akhir agar kesimpulan hasil $\exists E$ tidak menyebut konstanta saksi sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil penalaran berlaku berdasarkan premis yang tersedia, bukan karena identitas nama saksi yang dipilih.</p>
  <h4>Poin bahasan</h4><ul><li>Kesimpulan $\chi$ harus bebas dari konstanta saksi $a$.</li><li>Kesimpulan eksistensial sering menjadi cara menyatakan kembali sifat yang diperoleh tanpa nama tertentu.</li><li>Syarat kebaruan tetap mencakup premis eksistensial dan semua asumsi terbuka.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan bebas saksi ialah rumus $\chi$ yang tidak mengandung konstanta sementara $a$. Syarat ini bukan sekadar penggantian nama: $\chi$ juga tidak boleh bergantung pada asumsi terbuka yang memuat $a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh hasil di bawah asumsi $\varphi(a)$, periksa setiap kemunculan $a$ dalam rumus kesimpulan dan daftar asumsi terbuka. Jika hasilnya $Q(a)$, gunakan $\exists I$ untuk memperoleh $\exists x\,Q(x)$ apabila aturan dan domain mendukungnya. Jika hasilnya sudah berupa $\chi$ tanpa $a$, tutup subbukti dengan $\exists E$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain anggota klub, dari $\exists x\,\forall y\,M(x,y)$ (“ada ketua yang mengenal semua anggota”), buka subbukti dengan saksi baru $c$ dan asumsikan $\forall y\,M(c,y)$. Instansiasikan $\forall E$ untuk anggota tetap $b$ agar memperoleh $M(c,b)$. Karena $M(c,b)$ masih memuat saksi $c$, ia tidak boleh dikeluarkan; terapkan $\exists I$ menjadi $\exists x\,M(x,b)$, barulah tutup subbukti dengan $\exists E$.</li><li><strong>Latihan 1:</strong> Periksa apakah $\exists x\,R(x,a)$ bebas dari konstanta saksi $a$.</li><li><strong>Latihan 2:</strong> Ubah hasil sementara $P(b)$ menjadi bentuk kesimpulan yang tidak menyebut saksi $b$, jika $\exists I$ dapat diterapkan.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas negasi berkuantor, yang menjadi materi Buku 10. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.5; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, syarat $\exists\text{Elim}$.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi subbab A–D dan menguatkan penggunaan $\exists I$. Untuk latihan pernyataan berkuantor, lihat Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menghapus huruf $a$ dari tulisan sudah cukup, padahal kesimpulan masih bergantung pada asumsi terbuka yang memuat $a$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Generalisasi eksistensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menyimpulkan pernyataan eksistensial dari kasus yang telah terbukti, pemilihan saksi, penggantian term, dan batas aturan ketika domain kosong. Fokusnya ialah $\exists I$ dan penerapannya yang sah, bukan pembahasan umum negasi berkuantor atau sistem pembuktian lanjutan.</p>
  <details>
  <summary><h3>A. Dari satu contoh ke ada</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa satu instans yang benar cukup untuk membuktikan adanya objek yang memenuhi predikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan $\exists I$ untuk mengubah bukti suatu kasus menjadi bukti eksistensial tanpa mengubah bagian rumus yang tidak dikuantifikasi.</p>
  <h4>Poin bahasan</h4><ul><li>Variabel yang dikuantifikasi menggantikan satu atau lebih kemunculan term yang sama.</li><li>Term pengganti harus tertutup dan menunjuk objek dalam domain.</li><li>Kesimpulan eksistensial tidak menyatakan bahwa saksinya unik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika $D$ memuat denotasi term tertutup $t$, aturan $\exists I$ mengizinkan inferensi dari $\varphi[t/x]$ ke $\exists x\,\varphi$. Rumus $\varphi$ dapat memiliki bagian yang tidak memuat $x$; bagian itu tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema: dari $\varphi[t/x]$ simpulkan $\exists x\,\varphi$. Contoh, dari $P(7,7)$, dengan domain yang memuat $7$, diperoleh $\exists x\,P(7,x)$ dengan mengganti kemunculan kedua, atau $\exists x\,P(x,x)$ dengan mengganti kedua kemunculan. Keduanya mengikuti substitusi yang berbeda, bukan klaim bahwa semua kemunculan wajib diganti.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam $D=\mathbb{Z}$, dari $7=7$ simpulkan $\exists x\,(7=x)$, memakai saksi $7$.</li><li><strong>Latihan 1:</strong> Dari $Q(2,5)$, tulis dua kesimpulan eksistensial berbeda dengan mengganti satu posisi variabel.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa dari $P(7,7)$ sah diperoleh kedua kesimpulan pada bagian prosedur.</li></ul>
  <h4>Batas Cakupan</h4><p>Aturan ini bukan izin memilih saksi yang tidak memenuhi instans. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.2, $\exists I$.</p>
  <h4>Keterkaitan</h4><p>Gunakan pengertian substitusi dan $\forall E$ dari Bab 1–4 bila diperlukan; pembuktian panjang berada di rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Mengubah konstanta atau bagian rumus yang tidak mengandung variabel terkuantifikasi, atau menyimpulkan eksistensi tanpa terlebih dahulu memiliki instans yang benar.</p>
  </details>

  <details>
  <summary><h3>B. Contoh bilangan dan bukti konstruktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan bukti eksistensial konstruktif dengan penunjukan saksi yang dapat diperiksa langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti eksistensial bilangan dengan menunjukkan nilai yang memenuhi persamaan, lalu menerapkan $\exists I$ secara tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Saksi dapat berupa bilangan tertentu atau tuple bilangan.</li><li>Kesetaraan aritmetika memverifikasi instans sebelum generalisasi.</li><li>Domain menentukan apakah nilai yang dipilih merupakan anggota yang diizinkan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bukti konstruktif atas $\exists a\,\varphi(a)$ memberikan saksi $t$ dan membuktikan $\varphi(t)$. Untuk tuple, kuantor ditulis berurutan atau sebagai notasi ringkas, dengan domain setiap variabel dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam $\mathbb{N}$, hitung dahulu $3^2+4^2=9+16=25=5^2$. Karena $3,4,5\in\mathbb{N}$, instans tersebut memenuhi predikat $a^2+b^2=c^2$. Dengan $\exists I$ atas tiga variabel, simpulkan $\exists a,b,c\in\mathbb{N}\,(a^2+b^2=c^2)$. Saksi yang digunakan berurutan ialah $3,4,5$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Contoh konstruktif di atas memverifikasi saksi $3,4,5$ dalam $\mathbb{N}$; nilai kuadrat dan jumlahnya dihitung eksplisit.</li><li><strong>Latihan 1:</strong> Buktikan secara konstruktif $\exists n\in\mathbb{N}\,(n+4=9)$ dengan mencantumkan saksi dan pemeriksaannya.</li><li><strong>Latihan 2:</strong> Tentukan apakah $2,3,4$ menjadi saksi untuk persamaan yang sama, lalu jelaskan hasil substitusinya.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya saksi dan $\exists I$, bukan teori bilangan Pythagoras. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.2; Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3, *Constructive Proof*.</p>
  <h4>Keterkaitan</h4><p>Notasi domain dan evaluasi term mengikuti Bab 1–4. Pembuktian teorema yang lebih luas dibahas dalam rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Menyebut saksi tanpa memeriksa persamaan, atau memakai bilangan yang tidak termasuk domain yang dinyatakan.</p>
  </details>

  <details>
  <summary><h3>C. Penggantian sebagian kemunculan term</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan penggantian satu posisi variabel dari penggantian beberapa posisi dalam satu predikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan dengan tepat kemunculan mana yang diganti saat menerapkan $\exists I$, terutama pada predikat dengan lebih dari satu argumen.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi mengganti kemunculan bebas variabel yang dipilih.</li><li>Kuantor baru mengikat posisi yang ditentukan oleh rumus sasaran.</li><li>Argumen lain dapat tetap berupa konstanta atau term tertentu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi $\varphi[t/x]$ berarti mengganti kemunculan bebas $x$ dalam $\varphi$ dengan term tertutup $t$. Jika sasaran hanya mengkuantifikasi satu posisi dalam $R(x,y)$, posisi lain tetap menjadi bagian rumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil domain $D=\mathbb{N}$ dan fakta $R(2,5)$, dengan $R(u,v)$ berarti $u&lt;v$. Dari fakta tersebut, $\exists x\,R(x,5)$ sah dengan saksi $2$, dan $\exists y\,R(2,y)$ sah dengan saksi $5$. Namun, $\exists x\,R(2,x)$ memakai penggantian posisi kedua, bukan pertama. Sebelum menarik kesimpulan, tulis rumus terbuka, tandai posisi variabel, lalu cocokkan instansnya dengan premis.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam $D=\mathbb{N}$, $R(2,5)$ benar karena $2&lt;5$; dengan saksi $5$, diperoleh $\exists y\,R(2,y)$.</li><li><strong>Latihan 1:</strong> Dari $S(4,9)$, tulis satu kesimpulan eksistensial yang mempertahankan argumen pertama.</li><li><strong>Latihan 2:</strong> Untuk $T(u,v)$ yang berarti $u+v=10$, tentukan apakah $T(3,7)$ mendukung $\exists x\,T(x,7)$ dan $\exists y\,T(3,y)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Substitusi bebas dibahas hanya sejauh diperlukan untuk $\exists I$. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.2; Zach et al. (2024), *Sets, Logic, Computation*, Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Konvensi substitusi dan notasi predikat telah diperkenalkan dalam Bab 1–4; aturan $\forall E$ menyediakan konteks pembanding.</p>
  <h4>Kesalahan umum</h4><p>Mengganti posisi yang keliru, mengganti konstanta yang tidak menjadi variabel kuantor, atau menulis kesimpulan yang tidak menghasilkan instans asal.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa keabsahan term saksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa apakah term yang dipakai sebagai saksi benar-benar tertutup, terdefinisi, dan berada dalam domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penerapan $\exists I$ yang tidak sah akibat penggunaan variabel bebas, objek di luar domain, atau term yang tidak merujuk objek.</p>
  <h4>Poin bahasan</h4><ul><li>Term tertutup tidak memiliki variabel bebas.</li><li>Denotasi saksi harus termasuk domain interpretasi.</li><li>Instans yang diperoleh harus identik dengan rumus yang telah dibuktikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam domain $D$, term tertutup $t$ dapat dipakai jika denotasinya terdefinisi dan berada di $D$. Keabsahan sintaktis sebagai term saja tidak menjamin kecocokan semantis dengan domain atau predikat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan $D=\mathbb{N}$ dan premis $P(4)$ benar. Term $4$ menjadi saksi untuk $\exists x\,P(x)$; substitusi menghasilkan $P(4)$. Sebaliknya, simbol variabel bebas $y$ bukan saksi tertutup, kecuali konteks terlebih dahulu menetapkan nilai atau menggantinya dengan term tertutup yang sah. Periksa berurutan: domain, status tertutup, denotasi, lalu kecocokan instans.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam $D=\mathbb{N}$, dari $P(4)$ simpulkan $\exists x\,P(x)$ memakai saksi $4$; jangan memakai $-1$, yang bukan anggota domain ini.</li><li><strong>Latihan 1:</strong> Untuk $D=\mathbb{Z}$ dan $Q(-1)$, tulis kesimpulan eksistensial yang sah.</li><li><strong>Latihan 2:</strong> Jelaskan kekurangan langkah dari $R(y)$ ke $\exists x\,R(x)$ bila tidak ada penetapan untuk $y$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas teori term secara lengkap; syaratnya dibatasi pada pemakaian saksi untuk $\exists I$. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.2; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, aturan $\exists\text{Intro}$.</p>
  <h4>Keterkaitan</h4><p>Konvensi variabel dan domain merujuk Bab 1–4. Syarat saksi baru untuk $\exists E$ berbeda dan tidak boleh disamakan dengan pemilihan saksi pada subbab ini.</p>
  <h4>Kesalahan umum</h4><p>Menganggap variabel bebas sebagai saksi tetap, atau mengabaikan bahwa term yang sah secara sintaktis mungkin tidak menunjuk anggota domain.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun deret eksistensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pengurutan beberapa penerapan $\exists I$ agar setiap tahap memiliki instans yang telah dibuktikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rantai inferensi dari fakta berisi konstanta menuju pernyataan dengan satu atau beberapa kuantor eksistensial.</p>
  <h4>Poin bahasan</h4><ul><li>Mulai dari rumus atomik yang benar.</li><li>Abstraksikan argumen satu per satu dan pertahankan urutan predikat.</li><li>Pastikan tiap tahap dapat diperoleh dari baris sebelumnya dengan saksi yang disebutkan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Deret eksistensial ialah rangkaian penerapan $\exists I$ yang berulang. Jika fakta memuat beberapa konstanta, kuantor dapat ditambahkan bertahap selama instans tiap langkah tetap sama dengan rumus pada baris sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam $D=\mathbb{Z}$, tetapkan $L(u,v)$ sebagai relasi $u+v=11$. Dari $L(4,7)$, dengan saksi $4$, peroleh $\exists x\,L(x,7)$. Dari rumus itu, dengan saksi $7$ untuk posisi kedua, peroleh $\exists y\,\exists x\,L(x,y)$. Urutan pengikatan dapat ditulis eksplisit; setiap kuantor baru menutupi posisi yang sesuai dan tidak mengubah relasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam $D=\mathbb{Z}$, $4+7=11$ membenarkan deret $L(4,7)$, lalu $\exists x\,L(x,7)$, lalu $\exists y\,\exists x\,L(x,y)$.</li><li><strong>Latihan 1:</strong> Dari $M(2,8,10)$, susun tiga tahap hingga semua posisi menjadi variabel terkuantifikasi.</li><li><strong>Latihan 2:</strong> Beri anotasi saksi pada setiap langkah deret yang Anda susun.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan berfokus pada $\exists I$, bukan aturan eliminasi atau pembuktian formal kompleks. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.2; Kapiʻolani CC (2024), Bagian 5.3, *Proofs of Quantified Statements*.</p>
  <h4>Keterkaitan</h4><p>Rantai inferensi memakai aturan yang diperkenalkan dalam Bab 1–4. Derivasi formal panjang menjadi materi rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Melewati tahap tanpa instans perantara, membalik urutan argumen predikat, atau mencantumkan saksi yang tidak cocok dengan rumus sebelumnya.</p>
  </details>

  <details>
  <summary><h3>F. Kontras domain kosong dan eksistensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa keberadaan saksi dalam domain menjadi syarat penting bagi pernyataan eksistensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penggunaan $\exists I$ pada domain tidak kosong dari interpretasi domain kosong, serta mengenali batas konvensi logika yang digunakan.</p>
  <h4>Poin bahasan</h4><ul><li>Makna $\exists x\,\varphi$ menuntut setidaknya satu anggota domain yang memenuhi $\varphi$.</li><li>Domain kosong tidak menyediakan saksi.</li><li>Aturan inferensi dan semantik harus dibaca dengan konvensi domain yang dinyatakan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Secara semantik, $M\models\exists x\,\varphi$ berarti ada anggota $d\in D$ yang membuat $\varphi$ benar. Jika $D=\varnothing$, tidak ada anggota seperti itu, sehingga setiap pernyataan eksistensial bernilai salah. Dalam sistem yang mengizinkan domain kosong, tidak ada term tertutup yang menamai anggota domain kosong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan $\exists I$ dari $\varphi[t/x]$ mensyaratkan term $t$ merujuk anggota domain dan instans tersebut benar. Maka, pada $D=\varnothing$, premis berupa instans dengan saksi yang merujuk anggota domain tidak tersedia. Sebaliknya, bila konvensi sistem menetapkan domain selalu tidak kosong, syarat ini dipenuhi oleh domain, tetapi kecocokan predikat dan saksi tetap harus diperiksa.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $D=\varnothing$, $\exists x\,P(x)$ salah bagi interpretasi apa pun atas $P$, sebab tidak ada anggota domain yang dapat menjadi saksi.</li><li><strong>Latihan 1:</strong> Bandingkan nilai semantik $\exists x\,(x=x)$ pada domain kosong dan pada $D=\{a\}$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa dari kebenaran premis tentang saksi dalam domain tidak kosong tidak boleh langsung memakai saksi yang sama pada domain kosong.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya dampak domain kosong terhadap saksi dan $\exists I$, bukan teori model lengkap. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.2 dan 36.3, *Empty domains*.</p>
  <h4>Keterkaitan</h4><p>Semantik $\models$ dan domain $D$ menjadi latar untuk menilai aturan sintaktis $\vdash$ yang diperkenalkan dalam Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\exists x\,\varphi$ benar hanya karena rumusnya dapat ditulis, atau menerapkan aturan dengan term yang tidak memiliki denotasi dalam domain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Urutan pemakaian aturan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah bagaimana urutan aturan kuantor membentuk dependensi saksi dan menentukan sah atau tidaknya kesimpulan. Fokusnya ialah strategi derivasi dan audit pertukaran urutan, bukan pembahasan ulang definisi aturan pada Bab 1–4 atau pembuktian formal lanjutan.</p>

  <details>
  <summary><h3>A. Instansiasi eksistensial sebelum universal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan mengapa saksi eksistensial perlu diperkenalkan sebelum instansiasi universal dalam pola derivasi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan saksi baru dari premis eksistensial, lalu menerapkan instansiasi universal tanpa mengubah ruang lingkup asumsi.</p>
  <h4>Poin bahasan</h4><ul><li>Saksi $a$ diperkenalkan oleh $\exists E$ dan harus segar.</li><li>Instansiasi universal memilih objek sembarang $b$.</li><li>Asumsi sementara ditutup kembali setelah hasil diperoleh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam derivasi, $a$ ialah konstanta saksi baru, sedangkan $b$ ialah objek sembarang untuk $\forall I$. Predikat $R(x,y)$ menghubungkan saksi dengan objek yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan $\exists x\,\forall y\,R(x,y)\vdash\forall y\,\exists x\,R(x,y)$, mulai dengan asumsi saksi $a$ yang memenuhi $\forall y\,R(a,y)$. Ambil $b$ sembarang, gunakan $\forall E$ untuk memperoleh $R(a,b)$, lalu $\exists I$ memperoleh $\exists x\,R(x,b)$. Terapkan $\forall I$ untuk mendapat $\forall y\,\exists x\,R(x,y)$. Tutup asumsi saksi dengan $\exists E$. Syaratnya, $a$ tidak muncul dalam kesimpulan akhir, dan $b$ tidak bebas dalam asumsi terbuka.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $D=\mathbb{N}$, misalkan $R(x,y)$ berarti $x\le y$. Dari $\exists x\,\forall y\,R(x,y)$, prosedur di atas sah; premis memang benar dengan saksi $0$.</li><li><strong>Latihan 1:</strong> Tuliskan baris derivasi yang mencatat pembukaan dan penutupan $\exists E$.</li><li><strong>Latihan 2:</strong> Periksa apakah $a$ boleh muncul dalam kesimpulan akhir aturan $\exists E$.</li></ul>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada urutan aturan dan syarat saksi, bukan teknik pembuktian umum. Rujukan utama: Magnus &amp; Zach (2023), Bab 37, *Proofs with quantifiers*; Zach et al. (2024), Bagian 2.5.3, *Quantifier Rules*.</p>
  <h4>Keterkaitan</h4><p>Memakai $\exists E$, $\forall E$, $\exists I$, dan $\forall I$ sebagaimana dirangkum pada Bab 1–4. Lihat juga Magnus &amp; Zach, Bab 36.1–36.5.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai nama saksi yang sudah muncul dalam asumsi terbuka. Jangan menutup $\exists E$ sebelum hasil yang diperlukan diperoleh, atau menganggap saksi eksistensial berlaku untuk semua objek tanpa langkah $\forall E$.</p>
  </details>

  <details>
  <summary><h3>B. Contoh dua kuantor bersarang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembacaan urutan dua kuantor melalui dependensi objek yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan saksi tunggal yang memenuhi semua kebutuhan dari saksi yang dapat berubah mengikuti objek.</p>
  <h4>Poin bahasan</h4><ul><li>Urutan kuantor menentukan pola pemilihan.</li><li>Dalam $\forall y\,\exists x$, pilihan $x$ boleh bergantung pada $y$.</li><li>Dalam $\exists x\,\forall y$, satu $x$ harus memenuhi seluruh kasus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kalimat berkuantor bersarang dibaca dari cakupan kuantornya. Perbedaan posisi kuantor bukan sekadar perubahan urutan kata: posisi itu membatasi kapan saksi boleh dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\forall y\,\exists x\,R(x,y)$ dengan $\exists x\,\forall y\,R(x,y)$. Pada bentuk pertama, tetapkan $y$ lalu pilih saksi $x$ untuknya. Pada bentuk kedua, pilih satu saksi $x$ terlebih dahulu dan tunjukkan bahwa ia memenuhi $R(x,y)$ untuk setiap $y$. Karena itu, bentuk pertama tidak dengan sendirinya memberi saksi tetap bagi bentuk kedua.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $D=\{0,1\}$, tetapkan $R(x,y)$ benar tepat ketika $x\ne y$. Untuk setiap $y$ tersedia $x$ yang berbeda darinya, sehingga $\forall y\,\exists x\,R(x,y)$ benar. Namun, tidak ada satu $x$ yang berbeda dari kedua anggota domain; maka $\exists x\,\forall y\,R(x,y)$ salah.</li><li><strong>Latihan 1:</strong> Nyatakan dengan kata-kata perbedaan urutan saksi pada kedua rumus.</li><li><strong>Latihan 2:</strong> Buat tabel nilai $R(x,y)$ untuk domain tersebut dan verifikasi kedua nilai kebenaran.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas efek urutan kuantor pada inferensi, bukan negasi berkuantor. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Pembacaan lingkup kuantor menjadi dasar memilih aturan pada Bab 1–4. Studi kasus pertukaran urutan dilanjutkan pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah memperlakukan saksi pada $\forall y\,\exists x\,R(x,y)$ sebagai satu konstanta tetap. Rumus itu hanya menjamin adanya saksi untuk tiap pilihan $y$, bukan satu saksi bagi semua pilihan.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa ketergantungan saksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan pemeriksaan terarah untuk memastikan saksi tidak bergantung pada objek yang seharusnya sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit asal konstanta saksi dan kebebasan variabel sebelum menerapkan generalisasi universal.</p>
  <h4>Poin bahasan</h4><ul><li>Bedakan konstanta saksi dari objek sembarang.</li><li>Catat asumsi yang masih terbuka.</li><li>Periksa syarat eigenvariable sebelum menutup aturan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Eigenvariable adalah nama objek sembarang yang dipakai dalam langkah generalisasi. Syarat $\forall I$ menuntut nama itu tidak bebas dalam asumsi terbuka yang membatasi pemilihannya. Untuk $\exists E$, konstanta saksi tidak boleh bocor ke kesimpulan atau asumsi yang tetap terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum $\forall I$, tanyakan apakah hasil yang hendak digeneralisasi diperoleh tanpa syarat khusus pada objek yang dinamai $b$. Sebelum menutup $\exists E$, tanyakan apakah kesimpulan bergantung pada saksi sementara $a$. Jika jawabannya ya, langkah tersebut belum sah. Simbol baru tidak menghapus ketergantungan logis yang sudah terbentuk.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $D=\mathbb{Z}$, misalkan $P(x)$ berarti $x=0$. Dari premis $\exists x\,P(x)$, saksi baru $a$ memberi $P(a)$ di dalam subderivasi. Tidak sah menyimpulkan $\forall x\,P(x)$ dengan menggeneralisasi $a$: $a$ ialah saksi khusus, bukan objek sembarang; memang $P(1)$ salah.</li><li><strong>Latihan 1:</strong> Tandai asumsi terbuka yang menghalangi $\forall I$ dalam contoh.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa mengganti nama $a$ tidak menjadikannya objek sembarang.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya syarat eigenvariable dalam inferensi kuantor, bukan pembahasan lengkap sistem deduksi. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Aturan dan notasi dasar dirujuk dari Bab 1–4. Syarat formal $\forall I$ dan $\exists E$ juga dibahas pada Magnus &amp; Zach, Bab 36.4–36.5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan “konstanta baru” dengan “objek sembarang” adalah kekeliruan. Kebaruan nama mendukung syarat saksi $\exists E$, tetapi tidak membenarkan generalisasi universal atas saksi tersebut.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan hasil urutan sah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum cara menguji validitas urutan aturan tanpa mengandalkan kesan dari bentuk kalimat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah setiap langkah derivasi menjaga batas asumsi dan memenuhi syarat aturan yang dipakai.</p>
  <h4>Poin bahasan</h4><ul><li>Lacak asal tiap konstanta.</li><li>Pastikan objek sembarang bebas dari asumsi pembatas.</li><li>Bedakan validitas derivasi dari sekadar kebenaran contoh tertentu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika $\Gamma\vdash\varphi$, derivasi dari asumsi $\Gamma$ menghasilkan $\varphi$ dengan aturan yang sah. Konsekuensi semantik ditulis $\Gamma\models\varphi$; satu contoh yang memenuhi premis dan menggagalkan kesimpulan menunjukkan bahwa konsekuensi itu tidak berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap langkah dengan urutan berikut: identifikasi kuantor yang hendak dihilangkan atau diperkenalkan; tentukan nama objek yang dipakai; periksa apakah nama itu segar atau sembarang sesuai aturan; lalu pastikan asumsi sementara ditutup pada tempat yang benar. Untuk membenarkan inferensi, tunjukkan derivasi sah. Untuk menolak inferensi, cari interpretasi yang membuat semua premis benar dan kesimpulan salah.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $D=\{p,q,r\}$, misalkan $Q(x)$ benar tepat untuk $p$ dan $q$. Maka $\exists x\,Q(x)$ benar, tetapi $\forall x\,Q(x)$ salah, sebab $Q(r)$ salah. Jadi pola dari eksistensi menuju universal tidak sah.</li><li><strong>Latihan 1:</strong> Catat langkah mana yang gagal jika saksi eksistensial dipakai sebagai objek sembarang.</li><li><strong>Latihan 2:</strong> Bedakan peran derivasi $\vdash$ dan pengujian model $\models$ pada contoh.</li></ul>
  <h4>Batas Cakupan</h4><p>Audit terbatas pada empat aturan kuantor dan penyangkal sederhana, bukan pembuktian matematis lanjutan. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Prosedur ini memakai aturan yang diperkenalkan pada Bab 1–4 dan menyiapkan pemeriksaan pertukaran urutan pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan validitas umum hanya karena satu model membuat premis dan kesimpulan sama-sama benar. Sebaliknya, satu penyangkal yang memenuhi premis tetapi menggagalkan kesimpulan cukup untuk menunjukkan inferensi tidak sah.</p>
  </details>

  <details>
  <summary><h3>E. Audit pertukaran urutan keliru</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji klaim yang diperoleh dengan menukar posisi kuantor tanpa bukti dependensi saksi yang memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menolak pertukaran urutan yang tidak menjaga validitas dengan membangun penyangkal yang memenuhi premis.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa apakah saksi dapat dipilih sebelum objek universal diketahui.</li><li>Gunakan model kecil untuk menguji klaim.</li><li>Jangan menyamakan dua urutan kuantor yang berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penyangkal adalah interpretasi dengan premis benar dan kesimpulan salah. Relasi $R(x,y)$ dapat ditetapkan secara eksplisit pada domain terbatas agar ketergantungan saksi terlihat langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inferensi $\forall y\,\exists x\,R(x,y)\vdash\exists x\,\forall y\,R(x,y)$ tidak sah. Untuk mengujinya, cari domain dan relasi sehingga tiap $y$ mempunyai saksi, tetapi tidak ada satu saksi yang bekerja untuk semua $y$. Kontraskan dengan inferensi sah $\exists x\,\forall y\,R(x,y)\vdash\forall y\,\exists x\,R(x,y)$ pada Subbab A: saksi tetap dari premis pertama dapat dipakai untuk setiap objek.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $D=\mathbb{Z}$, tetapkan $R(x,y)$ benar tepat ketika $x&gt;y$. Untuk setiap $y\in\mathbb{Z}$, tersedia saksi $x=y+1$ yang memenuhi $y+1&gt;y$, sehingga $\forall y\,\exists x\,R(x,y)$ benar. Namun, tidak ada bilangan bulat terbesar yang memenuhi $x&gt;y$ untuk semua $y\in\mathbb{Z}$ (sebab $y=x$ memberi $x&gt;x$ yang salah), sehingga $\exists x\,\forall y\,R(x,y)$ salah.</li><li><strong>Latihan 1:</strong> Tunjukkan saksi yang memenuhi $R(x,y)$ untuk masing-masing nilai $y$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa tidak ada saksi tetap yang dapat dipakai dalam kesimpulan.</li></ul>
  <h4>Batas Cakupan</h4><p>Audit ini membatasi diri pada pertukaran urutan kuantor dan penyangkal, tanpa membahas negasi berkuantor. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Contoh memperjelas syarat $\exists E$ dan $\forall I$ yang dirujuk pada Bab 1–4. Untuk aturan kuantor terkait, lihat Magnus &amp; Zach, Bab 36.1–36.5.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan utamanya ialah memindahkan saksi yang bergantung pada $y$ ke luar kuantor universal. Penyangkal menunjukkan bahwa saksi per kasus tidak selalu dapat diganti oleh satu saksi bersama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Argumen berkuantor sah</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pemeriksaan dan penyusunan argumen berkuantor yang sah dengan aturan yang dibahas pada Bab 1–4. Fokusnya adalah alur deduksi, pencatatan alasan tiap baris, serta penulisan kesimpulan formal; bukan pengembangan sistem pembuktian lanjutan.</p>

  <details>
  <summary><h3>A. Silogisme universal modus ponens</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan instansiasi universal sebelum menggunakan modus ponens pada kasus tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah premis universal menjadi pernyataan tentang individu yang disebut dalam premis lain, lalu memperoleh kesimpulan yang mengikuti.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan $\forall E$ mengizinkan penggantian variabel terikat dengan term tertutup yang sesuai.</li><li>Modus ponens menghubungkan implikasi hasil instansiasi dengan antesedennya.</li><li>Kesimpulan berlaku bagi individu yang ditetapkan, bukan otomatis bagi seluruh domain.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika premis memuat $\forall x\,\varphi(x)$, maka $\forall E$ memberi $\varphi[s/x]$ untuk konstanta $s$. Dari $P\to Q$ dan $P$, modus ponens menghasilkan $Q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema: $\forall x\,(P(x)\to Q(x)),\,P(s)\vdash Q(s)$. Instansiasikan premis universal pada $s$, lalu terapkan modus ponens. Langkah proposisional ini mengandaikan aturan inferensi proposisional yang telah dipelajari.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain mahasiswa terdaftar, misalkan $M(x)$ berarti “$x$ mahasiswa” dan $K(x)$ berarti “$x$ memenuhi kurikulum”. Dari $\forall x\,(M(x)\to K(x))$ dan $M(s)$, dengan $\forall E$ diperoleh $M(s)\to K(s)$; modus ponens memberi $K(s)$.</li><li><strong>Latihan 1:</strong> Dari $\forall x\,(L(x)\to T(x))$ dan $L(a)$, tuliskan kesimpulan serta alasan tiap langkah.</li><li><strong>Latihan 2:</strong> Tentukan apakah $\forall x\,(U(x)\to V(x))$ dan $V(b)$ cukup untuk menyimpulkan $U(b)$; jelaskan.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pola argumen dengan kuantor dan modus ponens, bukan pembuktian proposisional lengkap. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, dan Magnus &amp; Zach (2023), Bab 37.</p>
  <h4>Keterkaitan</h4><p>Berangkat dari $\forall E$ yang dijelaskan pada Bab 1–4; aturan proposisional yang menyertainya merupakan prasyarat dari Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan $K(s)$ hanya dari premis universal tanpa memastikan $M(s)$. Jangan pula membalik implikasi dari $M(s)\to K(s)$.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun deret deduksi alami</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun argumen sebagai urutan baris yang masing-masing memiliki dasar inferensi yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan argumen berkuantor menjadi langkah-langkah kecil, bukan melompat langsung dari premis ke kesimpulan.</p>
  <h4>Poin bahasan</h4><ul><li>Salin premis sebagai baris awal.</li><li>Catat aturan dan baris yang menjadi dasar setiap hasil.</li><li>Gunakan $\forall E$ untuk memperoleh kasus khusus, lalu aturan proposisional yang sesuai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Derivasi adalah urutan formula yang setiap barisnya merupakan premis atau mengikuti dari baris sebelumnya menurut aturan yang sah. Notasi $\Gamma\vdash\psi$ menyatakan bahwa $\psi$ dapat dideduksi dari himpunan premis $\Gamma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk argumen dengan premis $\forall x\,(P(x)\to Q(x))$ dan $P(c)\to R(c)$, instansiasi pertama memberi $P(c)\to Q(c)$. Langkah berikutnya harus menunjukkan secara eksplisit aturan yang menghubungkan formula yang tersedia dengan sasaran.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain bilangan bulat, misalkan $E(x)$ berarti “$x$ genap” dan $D(x)$ berarti “$x$ habis dibagi dua”. Premis $\forall x\,(E(x)\to D(x))$ dan $E(-4)$ menghasilkan baris 1: premis universal; baris 2: $E(-4)$, premis; baris 3: $E(-4)\to D(-4)$, $\forall E$ pada baris 1; baris 4: $D(-4)$, modus ponens pada baris 2 dan 3.</li><li><strong>Latihan 1:</strong> Susun deret baris dari $\forall x\,(H(x)\to J(x))$ dan $H(7)$ hingga kesimpulan.</li><li><strong>Latihan 2:</strong> Untuk setiap baris derivasi yang diberikan, tuliskan premis atau aturan yang membenarkannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Penekanan ada pada pencatatan deret deduksi dasar, bukan teknik pembuktian matematis lanjutan. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, dan Magnus &amp; Zach (2023), Bab 37.</p>
  <h4>Keterkaitan</h4><p>Derivasi memakai aturan kuantor Bab 1–4 dan aturan proposisional prasyarat; pembuktian formal yang lebih luas dibahas dalam rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Baris hasil tidak boleh dibiarkan tanpa alasan. Pastikan pula substitusi pada $\forall E$ konsisten dan tidak mengubah bagian formula yang bukan variabel terikat.</p>
  </details>

  <details>
  <summary><h3>C. Universal modus tollens dan silogisme hipotetis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan instansiasi universal dengan pola modus tollens dan rantai implikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan informasi universal mendukung penolakan anteseden, serta kapan dua implikasi dapat dirangkai.</p>
  <h4>Poin bahasan</h4><ul><li>Instansiasikan setiap premis universal pada individu yang sama bila argumen membahas individu tersebut.</li><li>Modus tollens memakai implikasi dan negasi konsekuen untuk memperoleh negasi anteseden.</li><li>Silogisme hipotetis merangkai dua implikasi dengan suku tengah yang cocok.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skema modus tollens ialah dari $P\to Q$ dan $\neg Q$ memperoleh $\neg P$. Silogisme hipotetis ialah dari $P\to Q$ dan $Q\to R$ memperoleh $P\to R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk modus tollens universal, instansiasikan $\forall x\,(P(x)\to Q(x))$ pada $a$, lalu gunakan $\neg Q(a)$ untuk memperoleh $\neg P(a)$. Untuk silogisme hipotetis, cocokkan konsekuen implikasi pertama dengan anteseden implikasi kedua.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain perangkat, dari $\forall x\,(A(x)\to B(x))$ dan $\forall x\,(B(x)\to C(x))$, instansiasi pada $x$ memberi dua implikasi berurutan; silogisme hipotetis menghasilkan $A(x)\to C(x)$. Karena $x$ sembarang, $\forall I$ memberi $\forall x\,(A(x)\to C(x))$, dengan syarat generalisasi dipenuhi.</li><li><strong>Latihan 1:</strong> Dari $\forall x\,(F(x)\to G(x))$ dan $\neg G(d)$, turunkan kesimpulan tentang $F(d)$.</li><li><strong>Latihan 2:</strong> Periksa apakah $\forall x\,(J(x)\to K(x))$ dan $\forall x\,(L(x)\to J(x))$ mendukung $\forall x\,(L(x)\to K(x))$; tulis aturan yang dipakai.</li></ul>
  <h4>Batas Cakupan</h4><p>Silogisme hipotetis dan modus tollens dipakai sebagai pola proposisional pendamping aturan kuantor, bukan dibahas sebagai sistem tersendiri. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, dan Magnus &amp; Zach (2023), Bab 37.</p>
  <h4>Keterkaitan</h4><p>Generalisasi pada contoh bergantung pada syarat $\forall I$ di Bab 1–4. Negasi di sini hanya bagian dari pola proposisional, bukan transformasi negasi berkuantor.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan $\neg P(a)$ dari $P(a)\to Q(a)$ saja. Untuk rantai implikasi, pastikan suku tengah identik, bukan sekadar mirip namanya.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa keabsahan tiap baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi cara mengaudit derivasi dengan menilai dukungan aturan dan syarat variabel pada setiap baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan derivasi yang sah dari argumen yang tampak meyakinkan tetapi memakai generalisasi atau saksi secara tidak berizin.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa apakah baris berasal dari premis atau aturan yang tersedia.</li><li>Untuk $\forall I$, pastikan individu yang digeneralisasi benar-benar sembarang dan tidak bergantung pada asumsi khusus.</li><li>Untuk $\exists E$, saksi harus baru dan tidak muncul dalam kesimpulan yang hendak dipertahankan secara umum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Baris sah bila dapat diturunkan dari baris sebelumnya dengan aturan yang tepat dan seluruh syaratnya terpenuhi. Konsekuensi semantik $\Gamma\models\psi$ berarti setiap interpretasi yang memenuhi $\Gamma$ juga memenuhi $\psi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Auditkan sumber tiap baris, bentuk substitusi, kecocokan aturan, lalu syarat *eigenvariable*. Contoh kekeliruan: dari $P(a)$ menyimpulkan $\forall x\,P(x)$ tidak sah, sebab $a$ mungkin individu khusus, bukan pilihan sembarang.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain bilangan asli, ambil $P(x)$ berarti “$x$ kurang dari 5”. Baris $P(2)$ benar, tetapi tidak membenarkan $\forall x\,P(x)$; misalnya $6$ menjadi penyangkal karena $P(6)$ salah. Jadi generalisasi dari satu kasus gagal.</li><li><strong>Latihan 1:</strong> Audit langkah dari $\exists x\,R(x)$ ke $R(c)$ jika $c$ telah muncul sebagai konstanta dalam premis lain.</li><li><strong>Latihan 2:</strong> Berikan interpretasi yang menunjukkan bahwa dari $Q(a)$ tidak selalu mengikuti $\forall x\,Q(x)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Audit difokuskan pada inferensi kuantor dan syarat pemakaiannya. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, dan Magnus &amp; Zach (2023), Bab 37; aturan serta syarat *eigenvariable* juga dirujuk pada Open Logic Project (2026), *Natural Deduction: Quantifier Rules*.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan $\forall I$ dan $\exists E$ merujuk pembahasan Bab 1–4 tentang variabel sembarang dan saksi baru.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebenaran satu kasus cukup untuk generalisasi, atau memakai konstanta saksi seolah-olah mewakili semua anggota domain.</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan kesimpulan formal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum hasil argumen dalam notasi yang memperjelas premis, aturan, dan status kesimpulannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan hasil deduksi secara ringkas tanpa menghilangkan dasar inferensi atau menyamakan pembuktian dengan kebenaran premis.</p>
  <h4>Poin bahasan</h4><ul><li>Daftarkan premis dengan jelas.</li><li>Gunakan $\vdash$ untuk keterdeduksian dan $\models$ untuk konsekuensi semantik.</li><li>Pastikan kesimpulan tidak lebih kuat daripada yang dibenarkan derivasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi $\Gamma\vdash\psi$ melaporkan adanya derivasi formal dari $\psi$ dengan premis $\Gamma$. Notasi $\Gamma\models\psi$ menyatakan hubungan kebenaran pada semua interpretasi yang memenuhi premis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $\Gamma=\{\varphi_1,\ldots,\varphi_n\}$, lalu susun baris derivasi hingga $\psi$. Untuk klaim universal, tunjukkan bahwa argumen memakai individu sembarang dengan syarat $\forall I$ yang berlaku; jangan mengganti langkah itu dengan satu contoh khusus.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain buku perpustakaan, misalkan $N(x)$ berarti “$x$ buku baru” dan $C(x)$ berarti “$x$ memiliki kode”. Dari $\forall x\,(N(x)\to C(x))$ dan $N(b)$, diperoleh baris $N(b)\to C(b)$ dengan $\forall E$, lalu $C(b)$ dengan modus ponens. Kesimpulan formalnya ialah $\{\forall x\,(N(x)\to C(x)),N(b)\}\vdash C(b)$.</li><li><strong>Latihan 1:</strong> Ubah argumen dari $\forall x\,(S(x)\to T(x))$ dan $S(c)$ menjadi satu pernyataan derivabilitas.</li><li><strong>Latihan 2:</strong> Jelaskan perbedaan klaim $\Gamma\vdash\psi$ dan $\Gamma\models\psi$ dengan memakai satu argumen berkuantor.</li></ul>
  <h4>Batas Cakupan</h4><p>Penulisan kesimpulan dibatasi pada argumen berkuantor elementer, tidak mencakup teori kelengkapan atau pembuktian formal lanjutan. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, dan Magnus &amp; Zach (2023), Bab 37.</p>
  <h4>Keterkaitan</h4><p>Notasi dan prosedur merangkum aturan Bab 1–4. Pembuktian matematis yang lebih luas termasuk rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis kesimpulan tanpa premis atau mengklaim $\Gamma\models\psi$ hanya karena beberapa contoh mendukungnya. Bedakan hasil derivasi dari pemeriksaan kasus terbatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kesalahan generalisasi terlalu cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji klaim universal terhadap sampel dan domain, serta menunjukkan cara memperbaiki inferensi yang mengangkat satu atau beberapa kasus menjadi kesimpulan umum tanpa dasar. Fokusnya adalah penerapan $\forall I$ secara sah, penggunaan contoh penyangkal, dan pemeriksaan asumsi; aturan kuantor lain dirujuk dari Bab 1–4, bukan diulang panjang.</p>
  <details>
  <summary><h3>A. Dari satu contoh ke semua</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pembuktian untuk objek sembarang dari pengamatan atas satu objek tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa $P(a)$ untuk satu objek $a$ tidak dengan sendirinya memberi dasar untuk menyimpulkan $\forall x\,P(x)$.</p>
  <h4>Poin bahasan</h4><ul><li>Instansiasi universal memakai $\forall E$: dari $\forall x\,P(x)$ dapat diperoleh $P(a)$.</li><li>Arah sebaliknya bukan aturan inferensi: satu instansiasi tidak mencakup seluruh domain.</li><li>Untuk memakai $\forall I$, objek yang diperiksa harus diperlakukan sebagai sembarang, tanpa asumsi khusus yang bergantung padanya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $D=\{1,2,3\}$ dan $P(x)$ berarti $x&lt;3$. Pernyataan $P(1)$ benar, tetapi $\forall x\in D\,P(x)$ salah karena $P(3)$ salah. Konstanta $a$ yang dipakai sebagai contoh tertentu tidak otomatis mewakili semua anggota $D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah bukti memperoleh $\varphi(a)$ tanpa mengandaikan sifat khusus $a$. Hanya setelah itu, bila $a$ memang sembarang dan tidak muncul dalam asumsi terbuka yang membatasi pemilihannya, $\forall I$ dapat memberi $\forall x\,\varphi(x)$. Kesimpulan yang sekadar mengikuti dari satu kasus adalah $\varphi(a)$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{1,2,3\}$, ambil $P(x)$ sebagai “$x$ ganjil”. $P(1)$ benar, tetapi $P(2)$ salah; jadi $\forall x\in D\,P(x)$ tidak terbukti.</li><li><strong>Latihan 1:</strong> Pada $D=\{2,4,6\}$, tentukan apakah $P(2)$, dengan $P(x)$ berarti “$x$ genap”, cukup untuk menyimpulkan $\forall x\in D\,P(x)$. Jelaskan dasar jawaban.</li><li><strong>Latihan 2:</strong> Berikan contoh domain dan predikat yang membuat satu instansiasi benar, tetapi klaim universalnya salah.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kesalahan generalisasi, bukan negasi berkuantor atau aturan proposisional murni. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3 (*Counterexamples*); Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.4.</p>
  <h4>Keterkaitan</h4><p>Gunakan definisi $\forall I$ dari Bab 1–4. Pembuktian formal yang lebih lanjut berada pada rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nama konstanta yang tidak dikenal sebagai jaminan bahwa objeknya sembarang. Status objek ditentukan oleh cara bukti memperkenalkannya, bukan oleh huruf yang dipakai.</p>
  </details>

  <details>
  <summary><h3>B. Contoh nilai sampel tunggal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi kesimpulan yang dapat ditarik dari satu hasil hitung atau satu pengamatan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai perbedaan antara verifikasi satu nilai, bukti universal, dan pencarian nilai yang menggugurkan klaim.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai sampel memberi informasi hanya pada objek yang diuji.</li><li>Banyak hasil cocok tetap belum menjadi bukti universal jika belum mencakup seluruh domain atau belum ada argumen umum.</li><li>Satu hasil yang gagal cukup menggugurkan klaim universal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk predikat $P(x)$ pada domain $D$, sampel $S\subseteq D$ hanya menguji anggota $S$. Jika $S$ berisi satu peserta didik, keberhasilan peserta itu tidak menetapkan hasil seluruh kelas. Klaim “semua lulus” berbentuk $\forall x\in D\,L(x)$, dengan $L(x)$ berarti peserta $x$ lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan $\forall x\in D\,P(x)$, berikan alasan yang berlaku untuk setiap $x$ sembarang di $D$. Untuk menyangkalnya, cukup temukan $a\in D$ sehingga $\neg P(a)$. Hitungan pada sampel terbatas dapat membuktikan klaim hanya bila sampel memang seluruh domain yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dalam kelas $D=\{\text{Ayu},\text{Bima},\text{Cici}\}$, misalkan Ayu lulus, Bima lulus, dan Cici tidak lulus. Data Ayu saja tidak membuktikan $\forall x\in D\,L(x)$; Cici menjadi saksi bahwa klaim itu salah.</li><li><strong>Latihan 1:</strong> Sebuah laporan menguji $4$ dari $20$ benda dan semuanya lolos. Nyatakan kesimpulan yang sah tanpa menganggap sampel mewakili seluruh populasi.</li><li><strong>Latihan 2:</strong> Tentukan informasi tambahan yang diperlukan agar pemeriksaan nilai satu per satu membuktikan klaim untuk domain berhingga.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah batas inferensi dari sampel dan sanggahan, bukan teori statistik. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3 (*Counterexamples*); Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.4.</p>
  <h4>Keterkaitan</h4><p>Bedakan pengujian kasus dari derivasi $\Gamma\vdash\forall x\,P(x)$. Aturan $\forall I$ dan syaratnya dibahas pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Mengubah “semua yang diuji berhasil” menjadi “semua anggota berhasil” tanpa menunjukkan bahwa setiap anggota domain telah diuji atau bahwa ada pembuktian umum.</p>
  </details>

  <details>
  <summary><h3>C. Membangun contoh penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pencarian satu nilai yang secara langsung membantah klaim universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan saksi kegagalan untuk menolak pernyataan $\forall x\in D\,P(x)$ dengan perhitungan yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4><ul><li>Contoh penyangkal harus berada dalam domain yang dinyatakan.</li><li>Nilainya harus membuat predikat yang diklaim universal bernilai salah.</li><li>Verifikasi banyak kasus awal tidak meniadakan kemungkinan kegagalan berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Contoh penyangkal bagi $\forall x\in D\,P(x)$ adalah objek $a\in D$ dengan $\neg P(a)$. Pada bilangan bulat taknegatif, predikat “$n^2+n+41$ prima” tampak benar pada banyak nilai awal, tetapi tidak berlaku untuk semua $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi klaim dan domainnya, lalu cari $a\in D$ yang membuatnya gagal. Substitusikan nilai itu secara teliti dan periksa hasilnya. Satu saksi cukup untuk menunjukkan $\not\models\forall x\in D\,P(x)$; ia tidak membuktikan bahwa predikat selalu salah.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Polinomial Euler $n^2+n+41$ prima untuk $n=0,\ldots,39$, tetapi pada $n=40$ diperoleh $40^2+40+41=41^2$, yang bukan prima. Jadi klaim keprimaan untuk semua $n\in\mathbb{N}$ gagal.</li><li><strong>Latihan 1:</strong> Untuk domain $D=\{1,2,3,4\}$ dan klaim “setiap $x$ memenuhi $x&lt;4$”, tentukan contoh penyangkal dan verifikasi.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu bilangan komposit dalam domain cukup membantah klaim “semua bilangan dalam domain itu prima”.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas contoh penyangkal untuk klaim universal, bukan teknik pembuktian teori bilangan secara umum. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3 (*Counterexamples*); Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.4.</p>
  <h4>Keterkaitan</h4><p>Contoh penyangkal adalah pemeriksaan semantik; ia berbeda dari derivasi formal $\Gamma\vdash\varphi$. Pengantar aturan kuantor ada pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Menguji nilai di luar domain, atau hanya menunjukkan nilai yang memenuhi predikat. Keduanya tidak membantah klaim universal yang sedang diperiksa.</p>
  </details>

  <details>
  <summary><h3>D. Cara menghindari lompatan universal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan pemeriksaan praktis sebelum menyimpulkan semua objek memenuhi suatu predikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan $\forall I$ hanya ketika derivasi berlaku bagi objek sembarang, serta mencegah asumsi khusus menyusup ke dalam generalisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Tetapkan domain sebelum memilih objek untuk diperiksa.</li><li>Gunakan objek sembarang, bukan konstanta yang diperkenalkan dengan sifat tambahan.</li><li>Pastikan kesimpulan yang akan digeneralisasi tidak bergantung pada asumsi khusus tentang objek tersebut.</li><li>Untuk klaim salah, cari contoh penyangkal alih-alih memaksakan generalisasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Objek $a$ bersifat sembarang dalam konteks $\forall I$ apabila pemilihannya tidak dibatasi oleh asumsi yang masih terbuka dan melibatkan $a$. Dari bukti $\varphi(a)$ dengan syarat itu, generalisasi memberi $\forall x\,\varphi(x)$. Syarat ini mencegah bukti kasus khusus disajikan sebagai bukti universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa berurutan: domain $D$ jelas; objek $a\in D$ diperkenalkan sembarang; setiap langkah berlaku tanpa memilih sifat khusus $a$; asumsi yang menyebut $a$ tidak mengikat kesimpulan. Jika satu syarat gagal, jangan terapkan $\forall I$. Untuk penggunaan $\exists I$, pastikan saksi memang memenuhi predikat, bukan sekadar dipilih agar kesimpulan tampak benar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{R}$, tetapkan $a$ sembarang dan buktikan $a+0=a$. Karena tidak ada asumsi khusus tentang $a$, $\forall x\in\mathbb{R}\,(x+0=x)$ sah diperoleh dengan $\forall I$.</li><li><strong>Latihan 1:</strong> Seseorang memilih $a=2$ dan membuktikan $a&lt;3$. Jelaskan mengapa langkah itu tidak membuktikan $\forall x\in\mathbb{R}\,(x&lt;3)$.</li><li><strong>Latihan 2:</strong> Periksa apakah generalisasi sah bila asumsi yang masih terbuka adalah $P(a)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada kontrol generalisasi, bukan pembuktian formal lanjutan. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.4; Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Syarat aturan dan notasi $\forall I$ dirujuk dari Bab 1–4. Pembuktian formal lanjutan berada pada rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Menyebut objek “sembarang” setelah memilihnya karena memenuhi sifat yang diperlukan. Label itu tidak menghapus ketergantungan bukti pada pilihan khusus tersebut.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengoreksi argumen cacat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini meminta pembaca menemukan premis tersembunyi yang membuat generalisasi tidak sah dan memperbaiki kesimpulannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi argumen yang memakai satu saksi, sampel terbatas, atau asumsi khusus seolah-olah cukup untuk membuktikan klaim universal.</p>
  <h4>Poin bahasan</h4><ul><li>Telusuri asal setiap konstanta dan asumsi yang memuatnya.</li><li>Bedakan kesimpulan mengenai satu objek dari kesimpulan mengenai semua objek.</li><li>Perbaiki dengan membatasi kesimpulan, membuktikan kasus sembarang, atau memberi contoh penyangkal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Argumen cacat adalah rangkaian langkah yang tidak membenarkan kesimpulannya. Jika premis hanya memberikan $Q(a)$ untuk suatu saksi tertentu, kesimpulan yang aman adalah $Q(a)$, bukan $\forall x\,Q(x)$. Notasi $\Gamma\vdash\varphi$ menyatakan derivasi dari asumsi $\Gamma$ menuju $\varphi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai premis yang menyebut objek pilihan, identifikasi apakah objek itu sembarang, lalu cek aturan yang dipakai. Jika objek diperkenalkan sebagai saksi eksistensial, ia tidak boleh digeneralisasi begitu saja. Nyatakan kesimpulan terkuat yang benar-benar didukung atau tambahkan pembuktian yang berlaku bagi objek sembarang.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{1,2,3\}$, argumen “ambil $a=1$; $a\leq 3$; maka $\forall x\in D\,(x\leq 3)$” cacat sebagai pola inferensi karena $a$ dipilih khusus. Kesimpulan memang benar, tetapi perlu alasan yang mencakup setiap anggota domain, misalnya pemeriksaan $1,2,3$.</li><li><strong>Latihan 1:</strong> Koreksi argumen “ada siswa yang hadir; siswa itu mengerjakan tugas; jadi semua siswa mengerjakan tugas”.</li><li><strong>Latihan 2:</strong> Ubah argumen dari satu nilai yang memenuhi $R(a)$ menjadi kesimpulan yang memang didukung premisnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan membatasi diri pada kesalahan inferensi kuantor dan contoh penyangkal. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3 (*Counterexamples*); Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.4.</p>
  <h4>Keterkaitan</h4><p>Penerapan aturan dasar $\forall I$ dan $\exists E$ mengikuti Bab 1–4; rincian pembuktian formal lebih lanjut berada pada rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan argumen valid hanya karena kesimpulan kebetulan benar pada domain kecil. Validitas bergantung pada dukungan premis dan aturan, bukan pada kebetulan hasil.</p>
  </details>

  <details>
  <summary><h3>F. Pemeriksaan syarat domain dan sampel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menutup bab dengan daftar pemeriksaan domain, cakupan sampel, dan status objek yang dipakai dalam inferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan klaim dan contoh penyangkal dinilai terhadap domain yang sama, serta membedakan pemeriksaan menyeluruh dari sampel parsial.</p>
  <h4>Poin bahasan</h4><ul><li>Domain menentukan objek yang dicakup oleh kuantor.</li><li>Sampel parsial hanya memberi hasil untuk anggota yang diperiksa.</li><li>Objek di luar domain tidak dapat menjadi contoh penyangkal bagi klaim tersebut.</li><li>Perubahan domain dapat mengubah nilai kebenaran klaim universal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Klaim $\forall x\in D\,P(x)$ menyatakan bahwa $P$ berlaku bagi setiap anggota $D$. Satu contoh penyangkal harus memenuhi $a\in D$ dan $\neg P(a)$. Jika pengujian mencakup seluruh domain berhingga, pemeriksaan kasus lengkap dapat menetapkan klaim pada domain itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat domain, rumus predikat, dan cakupan sampel secara terpisah. Tanyakan apakah setiap anggota domain diperiksa atau ada alasan umum; jika tidak, jangan menyimpulkan universal. Untuk klaim yang disangkal, verifikasi keanggotaan saksi dan substitusi $\varphi[a/x]$. Dalam pembuktian dengan $\forall I$, pastikan pula objek uji tidak terikat asumsi khusus.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $D=\{0,1,2\}$ dan $P(x)$ berarti $x^2\geq 0$, pemeriksaan ketiga anggota memberi $0^2=0$, $1^2=1$, dan $2^2=4$. Karena domain ini seluruhnya diperiksa, $\forall x\in D\,P(x)$ benar.</li><li><strong>Latihan 1:</strong> Pada $D=\mathbb{Z}$, apakah pemeriksaan $x=-1,0,1$ membuktikan $\forall x\in D\,(x^2\geq 0)$? Berikan alasan yang lebih umum atau batasi klaim.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa nilai $a\notin D$ tidak dapat menyangkal $\forall x\in D\,P(x)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini memeriksa domain dan sampel, bukan negasi berkuantor. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3 (*Counterexamples*); Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.4. Untuk konteks aturan terkait, lihat Bab 36.1–36.5 dan Bab 37.</p>
  <h4>Keterkaitan</h4><p>Pemilihan domain mendahului penerapan aturan kuantor yang dirujuk dari Bab 1–4. Pembuktian formal lanjutan dibahas pada rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan domain berubah di tengah argumen, atau menyamakan “belum ditemukan kegagalan” dengan “terbukti berlaku untuk semua”. Catat batas sampel sebelum menarik kesimpulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kesalahan saksi yang salah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit penggunaan nama saksi pada aturan $\exists E$, terutama syarat eigenvariable dan pemisahan saksi untuk premis eksistensial yang berbeda. Fokusnya ialah mencegah kesimpulan yang bergantung pada identitas saksi tanpa dasar. Aturan dasar $\forall E$, $\forall I$, $\exists E$, dan $\exists I$ telah diperkenalkan pada Bab 1–4; bab ini menelaah kekeliruan penerapannya, bukan membahas pembuktian formal lanjutan.</p>

<details>
<summary><h3>A. Memakai nama yang sudah terpakai</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan saksi baru dari konstanta yang sudah membawa informasi sebelumnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kapan penggunaan ulang konstanta membuat derivasi tidak sah karena menyamakan individu yang belum terbukti sama.</p>
<h4>Poin bahasan</h4><ul><li>Konstanta saksi untuk $\exists E$ harus baru terhadap konteks relevan.</li><li>Kesamaan nama menyatakan kesamaan term, bukan sekadar kemudahan notasi.</li><li>Saksi baru tidak boleh muncul dalam kesimpulan akhir aturan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Eigenvariable atau konstanta eigen ialah nama sementara yang mewakili objek yang dijamin ada oleh premis eksistensial. Untuk menerapkan $\exists E$ pada $\exists x\,P(x)$, buka subderivasi dengan $P(a)$ memakai $a$ yang segar. Nama itu tidak boleh muncul pada asumsi terbuka lain yang dapat mengaitkannya dengan objek tertentu, ataupun pada kesimpulan yang hendak ditarik dari aturan.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari $\exists x\,P(x)$ dan subderivasi $[P(a)]\vdash C$, simpulkan $C$ hanya jika $a$ segar dan tidak muncul pada $C$ maupun asumsi terbuka selain premis eksistensial yang dieliminasi. Mengganti nama saksi tidak menambah fakta tentang objeknya.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{2,5\}$, diketahui $\exists x\,P(x)$ dan fakta $P(2)$. Menggunakan $2$ sebagai saksi sementara lalu menyimpulkan sifat lain tentang $2$ mencampur saksi eksistensial dengan konstanta yang sudah menunjuk anggota domain. Gunakan nama baru $a$ untuk subderivasi $P(a)$.</li><li><strong>Latihan 1:</strong> Periksa apakah $a$ segar bila sudah muncul pada asumsi terbuka.</li><li><strong>Latihan 2:</strong> Tentukan apakah kesimpulan yang memuat $a$ memenuhi syarat $\exists E$.</li></ul>
<h4>Batas Cakupan</h4><p>Bab ini membahas disiplin saksi, bukan seluruh teknik pembuktian. Rujukan utama: Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>, syarat <em>eigenvariable</em>; Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, §36.5.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan kembali aturan $\exists E$ dari Bab 1–4 dan menyiapkan audit pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengira bahwa nama yang kebetulan tersedia otomatis boleh menjadi saksi baru. Kesegaran ditentukan oleh konteks derivasi, bukan oleh pilihan huruf.</p>
</details>

<details>
<summary><h3>B. Contoh dua pernyataan eksistensial</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menunjukkan mengapa dua premis eksistensial memerlukan nama saksi yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari penyatuan dua saksi yang tidak dinyatakan sama oleh premis.</p>
<h4>Poin bahasan</h4><ul><li>Setiap premis eksistensial menjamin keberadaan objek, tetapi tidak menyatakan identitas objeknya.</li><li>Nama saksi untuk premis berbeda harus dibedakan.</li><li>Predikat genap dan ganjil memberi contoh domain dengan sifat yang saling terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika premisnya $\exists x\,G(x)$ dan $\exists x\,H(x)$, penerapan $\exists E$ secara terpisah memakai saksi segar $a$ dan $b$. Subderivasi menghasilkan $G(a)$ dan $H(b)$, bukan $G(c)$ dan $H(c)$ dari satu nama yang sama. Tidak tersedia langkah yang menyimpulkan $a=b$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menarik kesimpulan gabungan tentang objek yang sama, perlu dasar tambahan yang menghubungkan saksi. Tanpa dasar itu, dari $G(a)$ dan $H(b)$ tidak mengikuti $\exists x\,(G(x)\land H(x))$. $\exists I$ hanya menggeneralisasi rumus yang benar-benar telah diperoleh, bukan menyatukan variabel saksi.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$, tafsirkan $G(x)$ sebagai “$x$ genap” dan $H(x)$ sebagai “$x$ ganjil”. Kedua premis $\exists x\,G(x)$ dan $\exists x\,H(x)$ benar, misalnya dengan saksi $a=2$ dan $b=1$. Pemakaian satu nama $c$ untuk memperoleh $G(c)$ serta $H(c)$ tidak sah; kesimpulan $\exists x\,(G(x)\land H(x))$ salah pada domain ini.</li><li><strong>Latihan 1:</strong> Tulis dua subderivasi dengan saksi berbeda untuk $\exists x\,P(x)$ dan $\exists x\,Q(x)$.</li><li><strong>Latihan 2:</strong> Berikan domain dan tafsir yang membantah kesimpulan gabungan.</li></ul>
<h4>Batas Cakupan</h4><p>Contoh ini khusus membahas kekeliruan saksi dan kondisi eigenvariable, bukan negasi berkuantor. Rujukan utama: Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>, syarat <em>eigenvariable</em>; Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, §36.5.</p>
<h4>Keterkaitan</h4><p>Perbedaan saksi di sini menjadi dasar untuk memeriksa kebocoran nama pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menganggap dua klaim “ada” menunjuk individu yang sama. Kesamaan saksi perlu dibuktikan, bukan disisipkan melalui pemilihan nama.</p>
</details>

<details>
<summary><h3>C. Bocornya konstanta saksi ke kesimpulan</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelaah kesimpulan yang secara tersembunyi bergantung pada nama sementara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa bahwa hasil $\exists E$ tidak mengandung konstanta saksi yang hanya diperkenalkan dalam subderivasi.</p>
<h4>Poin bahasan</h4><ul><li>Kesimpulan akhir harus tetap berlaku tanpa mengetahui identitas saksi.</li><li>Eigenvariable tidak boleh keluar dari ruang lingkup subderivasi.</li><li>Keberadaan objek tidak membenarkan klaim tentang nama tertentu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam pola $\exists E$, anggap sementara $P(a)$ untuk membuktikan kesimpulan $C$. Nama $a$ bocor apabila $C$ memuat $a$ atau apabila argumen bergantung pada fakta khusus tentang $a$. Kesimpulan yang sah harus dapat diturunkan tanpa mengasumsikan siapa saksi tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa $a$ tidak muncul pada $C$ dan tidak terdapat pada asumsi terbuka lain yang menopang $C$. Jika target memuat saksi, aturan eliminasi tidak mengizinkan target itu hanya dari premis eksistensial. Mengubah huruf dalam kesimpulan setelah derivasi tidak menghapus ketergantungan tersebut.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{4,7\}$, dari $\exists x\,P(x)$ buka subderivasi $P(a)$. Langkah menuju $P(a)$ sebagai kesimpulan akhir tidak sah dengan $\exists E$: saksi belum ditetapkan sebagai konstanta bernama. Yang dapat dipertahankan ialah kesimpulan bebas dari $a$, jika subderivasi mendukungnya.</li><li><strong>Latihan 1:</strong> Audit kesimpulan $R(a)$ setelah subderivasi berasumsi $P(a)$.</li><li><strong>Latihan 2:</strong> Buat target bebas dari saksi untuk pola premis yang sama.</li></ul>
<h4>Batas Cakupan</h4><p>Pembahasan berhenti pada kondisi penggunaan $\exists E$; teori pembuktian lanjutan berada di rumpun 03. Rujukan utama: Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>, syarat <em>eigenvariable</em>; Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, §36.5.</p>
<h4>Keterkaitan</h4><p>Subbab ini melengkapi pembahasan saksi ganda pada B dan mengarah pada prosedur perbaikan di D.</p>
<h4>Kesalahan umum</h4><p>Menganggap saksi eksistensial sebagai nama individu yang sudah diberikan. Premis hanya menyatakan adanya objek, bukan identitasnya.</p>
</details>

<details>
<summary><h3>D. Cara memperbaiki penamaan saksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi prosedur ringkas untuk memperbaiki derivasi yang memakai nama saksi secara keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menata ulang nama saksi tanpa mengubah isi premis atau menambahkan identitas yang tidak tersedia.</p>
<h4>Poin bahasan</h4><ul><li>Pilih konstanta baru yang belum muncul pada konteks relevan.</li><li>Gunakan nama berbeda untuk premis eksistensial terpisah.</li><li>Jaga agar kesimpulan eliminasi bebas dari nama saksi sementara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konstanta segar adalah nama yang tidak digunakan dalam asumsi terbuka maupun kesimpulan yang sedang dibuktikan. Jika premis pertama memakai saksi $a$, saksi untuk premis eksistensial berikutnya dapat dinamai $b$, selama keduanya memenuhi syarat kesegaran masing-masing.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertama, tandai setiap penerapan $\exists E$. Kedua, beri tiap subderivasi nama saksi segar, misalnya $a$ lalu $b$. Ketiga, batasi asumsi sementara masing-masing pada subderivasi yang sesuai. Terakhir, pastikan hasil eliminasi tidak memuat nama tersebut. Penamaan ulang memperbaiki tata nama, tetapi tidak membuktikan kesamaan saksi.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{1,3,6\}$, misalkan $P(x)$ berarti $x&lt;4$ dan $Q(x)$ berarti $x=6$. Dari $\exists x\,P(x)$ dan $\exists x\,Q(x)$, gunakan $a$ untuk $P(a)$ dan $b$ untuk $Q(b)$. Diperoleh saksi terpisah, tetapi tidak ada dasar untuk menyimpulkan bahwa keduanya sama atau bahwa satu objek memenuhi kedua predikat.</li><li><strong>Latihan 1:</strong> Ganti satu konstanta saksi yang dipakai untuk dua premis dengan nama segar.</li><li><strong>Latihan 2:</strong> Tunjukkan bagian derivasi yang harus tetap bebas dari nama sementara.</li></ul>
<h4>Batas Cakupan</h4><p>Prosedur ini memperbaiki kesalahan penamaan dalam aturan kuantor, bukan menyediakan metode pembuktian lengkap. Rujukan utama: Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>, aturan $\exists\text{Elim}$ dan syarat <em>eigenvariable</em>; Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, §36.5.</p>
<h4>Keterkaitan</h4><p>Nama segar menghubungkan aturan pada Bab 1–4 dengan pemeriksaan sistematis pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengira pemberian nama berbeda otomatis membuktikan objek berbeda. $a$ dan $b$ adalah nama berbeda, tetapi keduanya masih mungkin menunjuk objek yang sama.</p>
</details>

<details>
<summary><h3>E. Audit keunikan nama saksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan konsistensi nama saksi sebelum menerima argumen berkuantor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan daftar periksa untuk menemukan pemakaian nama lama, penyamaan saksi, dan kebocoran konstanta.</p>
<h4>Poin bahasan</h4><ul><li>Catat premis eksistensial dan nama yang diperkenalkan untuk masing-masing.</li><li>Bedakan nama sementara dari konstanta yang telah muncul.</li><li>Uji apakah kesimpulan memerlukan identitas saksi yang tidak diberikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Audit saksi memeriksa tiga hal: kesegaran nama saat membuka subderivasi $\exists E$, batas berlakunya asumsi saksi, dan ketiadaan nama itu pada kesimpulan eliminasi. Untuk beberapa premis eksistensial, buat catatan terpisah bagi setiap saksi. Nama berbeda tidak menyatakan ketidaksamaan objek; nama sama dalam satu asumsi justru memaksakan satu objek.</p>
<h4>Rumus &amp; prosedur</h4><p>Telusuri setiap $\exists E$ dari premis ke kesimpulan. Tanyakan apakah nama saksi sudah dipakai, apakah ia masuk ke target, dan apakah dua saksi telah disatukan tanpa premis penghubung. Jika salah satu jawaban menunjukkan ketergantungan tak berizin, derivasi perlu diperbaiki atau kesimpulannya ditolak.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$, dengan $P(x)$ berarti $x&gt;0$ dan $Q(x)$ berarti $x&lt;0$, audit derivasi yang mengklaim $\exists x\,P(x), \exists x\,Q(x) \vdash \exists x\,(P(x)\land Q(x))$. Premis pertama dipenuhi saksi $x=5$ dan premis kedua dipenuhi saksi $x=-3$. Menyamakan kedua saksi menjadi satu konstanta $c$ untuk menurunkan $P(c)\land Q(c)$ melanggar syarat kesegaran saksi pada $\exists E$, sebab tidak ada bilangan bulat yang sekaligus positif dan negatif.</li><li><strong>Latihan 1:</strong> Tandai tiga pemeriksaan audit pada argumen yang memuat dua $\exists E$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa $a\ne b$ juga tidak dapat disimpulkan hanya dari perbedaan nama.</li></ul>
<h4>Batas Cakupan</h4><p>Audit ini terbatas pada aturan kuantor dan syarat saksi, tidak membahas negasi berkuantor atau pembuktian formal lanjutan. Rujukan utama: Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>, syarat <em>eigenvariable</em>; Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, §36.5.</p>
<h4>Keterkaitan</h4><p>Daftar periksa merangkum subbab A–D dan mendukung penilaian kesahihan argumen berkuantor.</p>
<h4>Kesalahan umum</h4><p>Menyamakan “nama berbeda” dengan “objek berbeda”, atau menganggap satu nama untuk dua saksi sebagai pilihan notasi yang netral.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Menyusun pembuktian berkuantor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan cara menyusun, menulis, dan memeriksa pembuktian yang memakai aturan kuantor. Fokusnya ialah ketepatan target, pemilihan aturan, pengelolaan subbukti, serta pemeriksaan syarat saksi dan pelepasan asumsi; aturan proposisional hanya dipakai sebagai penunjang. Notasi dan aturan dasar merujuk Bab 1–4.</p>

  <details>
  <summary><h3>A. Menuliskan target dan struktur kuantor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca mengurai kesimpulan sebelum memilih langkah inferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kuantor terluar pada premis dan target, lalu menentukan bentuk saksi atau individu arbitrer yang diperlukan.</p>
  <h4>Poin bahasan</h4><ul><li>Bedakan target universal, eksistensial, dan gabungan formula.</li><li>Pastikan variabel terikat dan domainnya jelas.</li><li>Untuk target konjungsi, rencanakan pembuktian setiap konjungsi secara terpisah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Target ialah formula yang hendak diturunkan dari premis dengan $\vdash$. Untuk membuktikan $\forall x\,\varphi$, pilih individu arbitrer $a$ dan turunkan $\varphi[a/x]$ tanpa asumsi khusus tentang $a$. Untuk membuktikan $\exists x\,\varphi$, cukup turunkan $\varphi[t/x]$ bagi term tertutup $t$ yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh terhitung, domain $D=\mathbb{R}$: dari $\forall x\,(P(x)\land Q(x))$ turunkan $\forall x\,P(x)\land\forall x\,Q(x)$. Ambil $a$ arbitrer. Dengan $\forall E$ diperoleh $P(a)\land Q(a)$, lalu eliminasi konjungsi memberi masing-masing $P(a)$ dan $Q(a)$. Terapkan $\forall I$ pada keduanya, kemudian gabungkan hasilnya. Jadi $\forall x\,(P(x)\land Q(x))\vdash(\forall x\,P(x))\land(\forall x\,Q(x))$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pembuktian di atas memakai satu individu arbitrer, bukan saksi khusus.</li><li><strong>Latihan 1:</strong> Susun target-target antara untuk membuktikan $\forall x\,R(x)\vdash\forall x\,R(x)$.</li><li><strong>Latihan 2:</strong> Tentukan apakah target $\exists x\,P(x)$ meminta individu arbitrer atau saksi.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada perencanaan, bukan pembuktian formal lanjutan. Rujukan utama: Magnus &amp; Zach (2023), Bab 37, <em>Proofs with quantifiers</em>; Zach et al. (2024), Bagian 2.5.3, <em>Quantifier Rules</em>.</p>
  <h4>Keterkaitan</h4><p>Penguraian target mengarahkan pemilihan aturan pada Subbab B; aturan $\forall E$ dan $\forall I$ dirinci pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu contoh cukup untuk target universal, atau memakai saksi tanpa menunjukkan bahwa predikatnya berlaku pada saksi tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Memilih aturan maju dan mundur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan bentuk formula dengan arah kerja yang efisien dan sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih aturan kuantor berdasarkan posisi formula sebagai premis atau target, tanpa melanggar syarat saksi dan individu arbitrer.</p>
  <h4>Poin bahasan</h4><ul><li>Dari premis universal, instansiasikan term yang relevan.</li><li>Untuk target eksistensial, cari saksi yang dapat dibuktikan memenuhi formula.</li><li>Untuk premis eksistensial, buka subbukti dengan saksi baru.</li><li>Untuk target universal, buktikan kasus arbitrer dan periksa pembatasan $\forall I$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Langkah maju mengembangkan informasi premis; langkah mundur mengurai target menjadi sasaran antara. $\forall E$ menghasilkan $\varphi[t/x]$ dari $\forall x\,\varphi$. $\exists I$ menghasilkan $\exists x\,\varphi$ dari $\varphi[t/x]$. Pada $\exists E$, konstanta saksi harus baru dan tidak boleh muncul pada kesimpulan akhir atau asumsi terbuka yang melarang pelepasannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh terhitung, domain $D=\mathbb{Z}$: untuk $\exists x\,P(x)\lor\exists x\,Q(x)\vdash\exists x\,(P(x)\lor Q(x))$, lakukan analisis kasus atas disjungsi. Pada kasus $\exists x\,P(x)$, buka subbukti dengan konstanta baru $a$ dan asumsi $P(a)$. Dengan $\lor I$ dapatkan $P(a)\lor Q(a)$, lalu $\exists I$ memberi $\exists x\,(P(x)\lor Q(x))$. Kasus $\exists x\,Q(x)$ serupa, dengan saksi baru $b$. Terapkan $\exists E$ pada tiap kasus; kesimpulan yang sama tidak memuat saksi. Gabungkan kasus memakai aturan disjungsi proposisional. Maka $\exists x\,P(x)\lor\exists x\,Q(x)\vdash\exists x\,(P(x)\lor Q(x))$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Argumen domain bilangan bulat di atas memakai dua subbukti saksi yang terpisah.</li><li><strong>Latihan 1:</strong> Pilih aturan pertama untuk menurunkan $P(c)$ dari $\forall x\,P(x)$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa saksi $\exists x\,Q(x)$ tidak boleh langsung dipakai sebagai saksi kasus pertama.</li></ul>
  <h4>Batas Cakupan</h4><p>Analisis kasus mengandaikan aturan proposisional, yang dibahas dalam Buku 12; pembahasan di sini menitikberatkan penerapan aturan kuantor. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Syarat rinci $\forall E$, $\exists I$, $\forall I$, dan $\exists E$ mengikuti Bab 1–4; Subbab C menuliskan struktur penerapannya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap saksi dari premis eksistensial sebagai konstanta yang boleh dipakai di luar subbuktinya, atau melakukan $\forall I$ atas individu khusus.</p>
  </details>

  <details>
  <summary><h3>C. Menuliskan langkah subbukti lengkap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bentuk catatan derivasi agar asal setiap langkah dan batas subbukti dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis derivasi berkuantor dengan asumsi, saksi, dan jangkauan subbukti yang terbaca jelas.</p>
  <h4>Poin bahasan</h4><ul><li>Nomori setiap baris dan cantumkan premis atau aturan yang membenarkannya.</li><li>Tandai awal serta akhir subbukti.</li><li>Gunakan konstanta saksi baru pada $\exists E$.</li><li>Jangan menghilangkan formula perantara yang diperlukan untuk memeriksa substitusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Subbukti ialah rentang baris sementara yang diawali asumsi dan ditutup oleh aturan yang melepaskannya. Pada $\exists E$, dari $\exists x\,\varphi$ buka subbukti dengan $\varphi[c/x]$, dengan $c$ konstanta baru; turunkan kesimpulan yang tidak bergantung pada $c$, lalu tutup subbukti. Substitusi $\varphi[t/x]$ harus menghindari perubahan ikatan variabel yang tidak dimaksudkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis nomor baris berurutan, tandai batas subbukti dengan indentasi, cantumkan aturan serta nomor baris asal, dan pastikan konstanta arbitrer $c$ pada $\exists E$ maupun $\forall I$ tidak bocor ke luar cakupannya. Silogisme universal $\forall x\,(P(x)\to Q(x)),\ \forall x\,(Q(x)\to R(x))\vdash\forall x\,(P(x)\to R(x))$ ditulis dengan subbukti implikasi di dalam lingkup objek arbitrer $c$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$ dengan $P(x)$: “kelipatan 6”, $Q(x)$: “kelipatan 3”, $R(x)$: “tidak prima selain 3”, susun 8 baris: (1) $\forall x\,(P(x)\to Q(x))$ premis; (2) $\forall x\,(Q(x)\to R(x))$ premis; (3) asumsi $P(c)$ untuk $c$ arbitrer; (4) $P(c)\to Q(c)$ dari 1 ($\forall E$); (5) $Q(c)$ dari 3,4 (MP); (6) $Q(c)\to R(c)$ dari 2 ($\forall E$); (7) $R(c)$ dari 5,6 (MP); (8) $P(c)\to R(c)$ tutup subbukti ($\to I$), lalu $\forall x\,(P(x)\to R(x))$ ($\forall I$).</li><li><strong>Latihan 1:</strong> Tambahkan nomor baris serta alasan pada derivasi $\forall x\,R(x)\vdash R(a)$.</li><li><strong>Latihan 2:</strong> Tandai rentang subbukti saksi pada argumen eksistensial di Subbab B.</li></ul>
  <h4>Batas Cakupan</h4><p>Notasi derivasi cukup untuk argumen berkuantor elementer; sistem pembuktian lanjutan berada pada rumpun 03. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Format ini menerapkan aturan Bab 1–4. Syarat pelepasan subbukti diperiksa secara khusus pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menulis kesimpulan tanpa alasan baris, memakai konstanta saksi yang telah muncul sebelumnya, atau membiarkan asumsi sementara tampak sebagai premis permanen.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa pelepasan asumsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa apakah kesimpulan benar-benar bebas dari asumsi sementara dan saksi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji syarat eigenvariable sebelum menutup penerapan $\forall I$ atau $\exists E$.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk $\forall I$, individu arbitrer tidak boleh ditentukan oleh asumsi terbuka.</li><li>Untuk $\exists E$, konstanta saksi harus segar dan tidak boleh muncul pada kesimpulan yang dilepas.</li><li>Bedakan konstanta saksi sementara dari konstanta domain yang memang tetap.</li><li>Periksa seluruh asumsi terbuka, bukan hanya baris terakhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Eigenvariable</em> ialah variabel atau konstanta lokal yang dipilih dengan syarat kebebasan tertentu. Dalam $\forall I$, konstanta arbitrer tidak boleh muncul pada asumsi terbuka yang bergantung pada pembukti. Dalam $\exists E$, konstanta baru $c$ hanya mewakili saksi sementara; hasil subbukti dan kesimpulan akhir tidak boleh bergantung padanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh terhitung, domain $D=\{m,n\}$: dari $\exists x\,P(x)$, buka subbukti dengan $P(c)$, dengan $c$ baru, dan turunkan $\exists x\,P(x)$ melalui $\exists I$. Penutupan ini sah karena kesimpulan tidak memuat $c$. Sebaliknya, menyimpulkan $P(c)$ di luar subbukti tidak sah: saksi eksistensial belum ditetapkan sebagai konstanta tertentu. Pemeriksaan praktis: tandai asumsi terbuka, cari kemunculan $c$ pada kesimpulan, lalu pastikan kesimpulan tetap diturunkan setelah subbukti ditutup.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain dua unsur, saksi ada tetapi belum diketahui apakah $m$ atau $n$; karena itu $P(c)$ tidak boleh menjadi kesimpulan umum.</li><li><strong>Latihan 1:</strong> Periksa sah tidaknya $\forall x\,P(x)\vdash P(a)\vdash\forall x\,P(x)$ jika $a$ muncul pada asumsi terbuka lain.</li><li><strong>Latihan 2:</strong> Tentukan apakah kesimpulan yang memuat $c$ dapat dilepas dari subbukti $\exists E$.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokus subbab ialah disiplin eigenvariable, bukan teori pembuktian umum. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.4–36.5 dan Bab 37; Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>, syarat eigenvariable.</p>
  <h4>Keterkaitan</h4><p>Syarat $\forall I$ dan $\exists E$ melengkapi prosedur Bab 1–4 serta pencatatan pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi dari individu yang dibatasi asumsi khusus, atau membiarkan saksi baru lolos dari subbukti eksistensial.</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan kesimpulan terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum pemeriksaan akhir agar bentuk kesimpulan, domain, dan status argumen dinyatakan secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hasil derivasi beserta alasan bahwa setiap instansiasi, generalisasi, dan pelepasan asumsi sah.</p>
  <h4>Poin bahasan</h4><ul><li>Pastikan kesimpulan sama persis dengan target, termasuk lingkup kuantor dan tanda kurung.</li><li>Periksa kesesuaian domain serta substitusi term tertutup.</li><li>Pastikan saksi dan individu arbitrer memenuhi syarat aturan.</li><li>Bedakan keterderivasian $\vdash$ dari konsekuensi semantik $\models$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Argumen terverifikasi bila setiap baris mengikuti premis, aturan yang sah, dan syarat penggunaannya. Pernyataan $\Gamma\vdash\varphi$ menyatakan adanya derivasi formal dari premis $\Gamma$ ke kesimpulan $\varphi$. Pernyataan $\Gamma\models\varphi$ menyatakan bahwa setiap interpretasi yang memenuhi $\Gamma$ juga memenuhi $\varphi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan akhir atas empat unsur: kesesuaian lingkup kuantor target, keabsahan domain $D$ (termasuk apakah domain tak kosong disyaratkan), kebaruan saksi/eigenvariable, serta pemisahan klaim keterderivasian $\Gamma\vdash\varphi$ dari konsekuensi semantik $\Gamma\models\varphi$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain tak kosong $D=\mathbb{N}$, verifikasi $\forall x\,P(x)\vdash\exists x\,P(x)$: pilih konstanta $0\in\mathbb{N}$, terapkan $\forall E$ untuk memperoleh $P(0)$, lalu terapkan $\exists I$ menjadi $\exists x\,P(x)$. Catat bahwa derivasi ini memerlukan syarat domain tak kosong; pada domain kosong, $\forall x\,P(x)$ bernilai benar secara vakuus sedangkan $\exists x\,P(x)$ bernilai salah.</li><li><strong>Latihan 1:</strong> Audit semua baris contoh Subbab B untuk kesegaran saksi dan pelepasan asumsi.</li><li><strong>Latihan 2:</strong> Nyatakan perbedaan klaim $\Gamma\vdash\varphi$ dan $\Gamma\models\varphi$ dengan contoh berkuantor.</li></ul>
  <h4>Batas Cakupan</h4><p>Kesimpulan dibatasi pada validasi derivasi elementer dan tidak menggantikan pembahasan negasi berkuantor Buku 10 atau aturan proposisional Buku 12. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Untuk aturan dasar, lihat Bab 1–4; sumber pembanding ialah Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>, serta Kapiʻolani CC (2024), Bagian 5.3, <em>Proofs of Quantified Statements</em>.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim kesimpulan hanya dari pola yang tampak meyakinkan, tanpa memeriksa domain, lingkup variabel, alasan tiap baris, dan syarat eigenvariable.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pembuktian dengan kontradiksi berkuantor</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang pembuktian tak langsung untuk klaim berkuantor, terutama klaim ketidakadaan. Fokusnya ialah mengandaikan negasi sasaran, menguji konsekuensi asumsi, dan mengenali kontradiksi yang benar-benar mengikuti definisi serta aturan inferensi. Negasi kuantor dirujuk dari Buku 10; bab ini tidak mengajarkan ulang aturan negasi ataupun pembuktian formal lanjutan.</p>
  <details>
  <summary><h3>A. Mengandaikan negasi pernyataan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menata langkah awal bukti kontradiksi tanpa mencampuradukkan sasaran dengan negasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengubah klaim ketidakadaan menjadi asumsi eksistensial yang tepat dan menetapkan akibat yang perlu dibantah.</p>
  <h4>Poin bahasan</h4><ul><li>Nyatakan domain dan predikat secara eksplisit.</li><li>Untuk membuktikan tidak ada objek yang memenuhi syarat, andaikan terdapat saksi yang memenuhi syarat itu.</li><li>Kontradiksi harus bertentangan dengan definisi, asumsi yang telah diterima, atau fakta aritmetika yang terbukti.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika sasaran berbentuk $\neg\exists x\in D\,P(x)$, asumsi lawannya adalah $\exists x\in D\,P(x)$. Untuk sasaran universal, ekuivalensi $\neg\forall x\,\varphi \equiv \exists x\,\neg\varphi$ dirujuk dari Buku 10, bukan dibahas ulang di sini. Saksi sementara ditulis $a$; ia harus memenuhi syarat yang diasumsikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan sasaran, tulis negasinya dengan cakupan domain yang sama, ambil saksi jika negasi eksistensial, lalu turunkan akibatnya. Tutup bukti hanya setelah diperoleh kontradiksi yang sah; jangan menyatakan asumsi lawan salah tanpa menunjukkan benturannya.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{2,4,6\}$, klaim tidak ada anggota ganjil menjadi $\neg\exists x\in D\,O(x)$. Asumsikan $O(a)$ untuk suatu $a\in D$. Karena setiap anggota $D$ genap, definisi ganjil dan genap memberi pertentangan.</li><li><strong>Latihan 1:</strong> Tuliskan negasi klaim tidak ada bilangan real $x$ dengan $x^2=-1$; jangan gunakan hasil tersebut sebagai bukti tanpa alasan.</li><li><strong>Latihan 2:</strong> Untuk klaim $\forall x\in D\,P(x)$, identifikasi bentuk asumsi lawannya dan jelaskan arti saksi yang muncul.</li></ul>
  <h4>Batas Cakupan</h4><p>Manipulasi negasi kuantor berada di Buku 10; aturan inferensi proposisional murni di Buku 12. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, “Proof of Non-Existence” dan “Non-Constructive Proof”.</p>
  <h4>Keterkaitan</h4><p>Persiapan ini menggunakan pembacaan kuantor serta aturan Bab 1–4, khususnya $\exists E$ untuk saksi dan penutupan asumsi. Pembuktian formal lanjutan termasuk rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Mengganti negasi sasaran dengan kalimat yang hanya mirip, menghilangkan pembatas domain, atau menganggap satu contoh yang gagal membuktikan ketidakadaan. Saksi harus memenuhi seluruh predikat yang diasumsikan, bukan hanya sebagian syarat.</p>
  </details>
  <details>
  <summary><h3>B. Contoh tidak ada bilangan bulat terbesar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan asumsi saksi pada urutan bilangan bulat dan menunjukkan kontradiksi melalui penerusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyusun bukti bahwa bilangan bulat tidak memiliki anggota terbesar dengan menjaga domain dan kuantor tetap jelas.</p>
  <h4>Poin bahasan</h4><ul><li>“Terbesar” berarti tidak ada anggota domain yang lebih besar.</li><li>Negasi klaim ketidakadaan memberikan kandidat maksimum.</li><li>Penambahan satu menghasilkan bilangan bulat yang melampaui kandidat tersebut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada domain $\mathbb{Z}$, bilangan $M$ terbesar berarti $M\in\mathbb{Z}$ dan $\forall n\in\mathbb{Z}\,(n\le M)$. Klaim yang dibuktikan ialah $\neg\exists M\in\mathbb{Z}\,\forall n\in\mathbb{Z}\,(n\le M)$. Urutan $\le$ dan sifat penutupan penjumlahan pada $\mathbb{Z}$ dipakai sebagai fakta aritmetika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan ada $M\in\mathbb{Z}$ yang memenuhi $\forall n\in\mathbb{Z}\,(n\le M)$. Karena $M\in\mathbb{Z}$, berlaku $M+1\in\mathbb{Z}$. Dengan kuantor universal, kandidat $n=M+1$ harus memenuhi $M+1\le M$. Namun sifat urutan memberi $M<M+1$, sehingga asumsi maksimum mustahil. Maka $\neg\exists M\in\mathbb{Z}\,\forall n\in\mathbb{Z}\,(n\le M)$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Domain unik contoh ini adalah $\mathbb{Z}$. Andaikan maksimum $M$ ada; tinjau $M+1$. Karena $M+1>M$, $M$ bukan maksimum. Argumen berlaku untuk setiap kandidat, bukan hanya bilangan tertentu.</li><li><strong>Latihan 1:</strong> Ubah definisi “terkecil” menjadi rumus berkuantor, lalu tentukan apakah langkah penambahan satu membantah klaim tentang $\mathbb{Z}$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa argumen yang sama tidak membantah keberadaan maksimum pada domain $\{1,2,3\}$.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini memakai $\exists E$ untuk mengambil kandidat dan $\forall E$ untuk mengujinya; kaidah tersebut telah dibahas pada Bab 1–4. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, “Proof of Non-Existence”; Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.1, 36.4, dan Bab 37.</p>
  <h4>Keterkaitan</h4><p>Contoh memperlihatkan urutan penerapan aturan kuantor: kandidat diambil lebih dahulu, lalu pernyataan universal diterapkan pada term tertutup $M+1$. Teknik ini menjadi model bagi argumen ketidakadaan lain.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap $M+1$ bukan bilangan bulat, atau membuktikan hanya bahwa suatu bilangan tertentu bukan maksimum. Kontradiksi menolak setiap kandidat $M$ yang memenuhi definisi, bukan sekadar satu pilihan numerik.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa kontradiksi saksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan saksi yang sah dari asumsi saksi yang belum menghasilkan pertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menilai apakah akibat dari asumsi eksistensial sungguh bertentangan dengan sifat domain atau hanya tampak tidak masuk akal.</p>
  <h4>Poin bahasan</h4><ul><li>Saksi $a$ diperkenalkan untuk objek yang diasumsikan ada.</li><li>Setiap langkah harus mempertahankan syarat yang melekat pada saksi.</li><li>Kontradiksi memerlukan pasangan pernyataan yang tidak dapat sama-sama benar dalam interpretasi yang ditetapkan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam $\exists x\in D\,P(x)$, saksi $a$ memenuhi $a\in D$ dan $P(a)$. Pada $\exists E$, nama saksi bersifat sementara dan tidak boleh membawa informasi yang tidak diberikan asumsi. Eigenvariable ialah nama baru yang tidak muncul dalam asumsi terbuka atau kesimpulan yang hendak dipertahankan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil saksi baru $a$ dari asumsi eksistensial, gunakan hanya konsekuensi $P(a)$ dan fakta latar yang sah, lalu cari pasangan seperti $Q(a)$ dan $\neg Q(a)$. Pada penutupan $\exists E$, kesimpulan tidak boleh bergantung pada identitas khusus $a$. Syarat eigenvariable mencegah saksi sementara menyelinap menjadi objek tetap dalam hasil.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain unik $\mathbb{N}$, andaikan ada $n$ dengan $0<n<1$. Karena $n$ bilangan asli, nilai $n$ paling kecil yang positif adalah $1$, sehingga $n\ge1$. Ini bertentangan dengan $n<1$; maka tidak ada bilangan asli di antara $0$ dan $1$.</li><li><strong>Latihan 1:</strong> Periksa apakah dari $\exists x\,P(x)$ sah menyimpulkan $P(c)$ untuk konstanta $c$ yang telah muncul dalam asumsi lain.</li><li><strong>Latihan 2:</strong> Tentukan pasangan pernyataan yang bertentangan jika saksi memenuhi $R(a)$ dan fakta domain menyatakan $\forall x\,(R(x)\to S(x))$ serta $\neg S(a)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Aturan $\exists E$ dan syarat eigenvariable dirujuk dari Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, serta Zach et al. (2024), Bagian 2.5.3. Detail aturan mengikuti Bab 1–4, bukan diulang sebagai bab aturan baru.</p>
  <h4>Keterkaitan</h4><p>Contoh bilangan asli memakai sifat dasar urutan dan nilai positif terkecil. Pembuktian ini menguji konsistensi saksi, sedangkan Bab 10.B menguji kandidat maksimum di domain berbeda.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih saksi yang sudah bernama dengan sifat khusus, misalnya menyamakan saksi sembarang dengan $0$. Jangan pula menyebut dua pernyataan kontradiktif sebelum memastikan predikat, objek, domain, dan asumsi latarnya sama.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan bukti tak langsung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merapikan penutupan bukti kontradiksi dan menegaskan batas kesimpulan yang dapat ditarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyimpulkan sasaran setelah asumsi lawannya menghasilkan kontradiksi, tanpa memperluas hasil melebihi domain dan premis.</p>
  <h4>Poin bahasan</h4><ul><li>Kontradiksi harus diturunkan dari asumsi lawan dan fakta yang tersedia.</li><li>Pembatas domain tetap melekat sepanjang derivasi.</li><li>Kesimpulan akhir menolak asumsi lawan, bukan membuktikan klaim yang lebih kuat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika premis $\Gamma$ bersama asumsi $\neg C$ menghasilkan pertentangan, notasi derivasi merangkum langkah itu sebagai $\Gamma,\neg C\vdash\bot$, lalu penalaran tak langsung memberi $\Gamma\vdash C$. Simbol $\bot$ menandai kontradiksi; ia bukan objek dalam domain. Konsekuensi semantik ditulis $\Gamma\models C$ dan menyatakan kebenaran pada semua model yang memenuhi premis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis sasaran $C$, tetapkan premis, lalu andaikan $\neg C$. Bila negasi itu eksistensial, ambil saksi dengan syarat $\exists E$. Terapkan $\forall E$ hanya pada term tertutup yang sesuai, dan pastikan saksi sementara memenuhi syarat eigenvariable. Setelah derivasi mencapai pertentangan, tutup asumsi dan simpulkan $C$ relatif terhadap premis yang dipakai. Jangan mengganti derivasi dengan pernyataan “jelas kontradiksi”.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain unik $D=\{a,b\}$, tetapkan fakta $P(a)$ dan $P(b)$. Untuk membuktikan $\forall x\in D\,P(x)$, uji kedua anggota domain. Upaya mengandaikan kegagalan universal memberi anggota yang tidak memenuhi $P$, bertentangan dengan fakta yang ditetapkan.</li><li><strong>Latihan 1:</strong> Tuliskan bentuk ringkas derivasi untuk sasaran $C$ ketika $\Gamma,\neg C\vdash\bot$.</li><li><strong>Latihan 2:</strong> Bedakan klaim derivabilitas $\Gamma\vdash C$ dari validitas semantik $\Gamma\models C$ dalam satu kalimat.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini membahas rancangan argumen, bukan sistem lengkap deduksi alam atau teorema kelengkapan. Aturan kuantor dirujuk dari Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; bukti dengan kuantor diperluas pada Magnus &amp; Zach (2023), Bab 37.</p>
  <h4>Keterkaitan</h4><p>Penggunaan $\forall E$ dan $\exists E$ mengandalkan Bab 1–4. Hubungan antara $\vdash$ dan $\models$ mempersiapkan pembacaan validitas, sedangkan pembuktian formal lanjutan berada pada rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan kontradiksi dari dua kalimat yang memakai domain berbeda. Jangan menutup asumsi saksi jika kesimpulan masih menyebut identitas saksi. Pastikan pula fakta yang dipakai memang termasuk premis atau telah dibuktikan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan bukti ketidakadaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan latihan untuk menguji definisi ketidakadaan, pemilihan saksi, dan kecukupan kontradiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat merencanakan bukti ketidakadaan dan mengenali kapan suatu dugaan menghasilkan saksi yang mustahil.</p>
  <h4>Poin bahasan</h4><ul><li>Tulis sasaran sebagai negasi eksistensial dengan domain yang dinyatakan.</li><li>Ambil saksi dari negasi sasaran, bukan dari dugaan yang lebih kuat.</li><li>Gunakan definisi untuk memperoleh pertentangan, lalu tutup asumsi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Klaim “tidak ada $x$ di $D$ yang memiliki sifat $P$” ditulis $\neg\exists x\in D\,P(x)$. Untuk latihan, sebuah saksi $a$ dari asumsi $\exists x\in D\,P(x)$ harus memenuhi $a\in D$ serta $P(a)$. Penolakan saksi perlu bergantung pada sifat yang berlaku bagi semua anggota domain, bukan pada contoh pilihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rencanakan empat unsur: sasaran, asumsi lawan, akibat dari saksi, dan benturan. Jika benturan tidak muncul, periksa apakah definisi kurang kuat, fakta domain belum diberikan, atau sasaran memang salah. Jangan menyisipkan fakta baru hanya agar argumen mencapai kontradiksi. Pada latihan dengan kuantor universal, instansiasi harus memakai objek yang berada dalam domain.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Domain unik $D=\{0,1\}$ dengan predikat $P(x)$ bermakna $x>1$. Tidak ada anggota yang memenuhi $P$: andaikan ada $a\in D$ dengan $a>1$, padahal $a=0$ atau $a=1$. Keduanya bertentangan dengan $a>1$.</li><li><strong>Latihan 1:</strong> Buktikan tidak ada bilangan bulat genap yang sekaligus ganjil dengan menuliskan definisi yang dipakai dan pertentangannya.</li><li><strong>Latihan 2:</strong> Jelaskan apakah asumsi $\exists x\in\mathbb{R}\,(x^2<0)$ dapat dibantah hanya dengan definisi kuadrat dan urutan real.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan berfokus pada bukti ketidakadaan, bukan pengembangan teori bilangan atau pembuktian formal lanjutan. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, “Proof of Non-Existence”; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Latihan menggabungkan asumsi saksi, $\exists E$, dan penerapan fakta universal melalui $\forall E$, sebagaimana dibahas pada Bab 1–4. Hasilnya dapat disajikan sebagai argumen informal yang langkahnya tetap dapat diperiksa.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan ketidakadaan dari kegagalan beberapa kandidat saja. Pastikan kuantor menyatakan seluruh domain, dan bahwa alasan untuk menolak saksi berlaku bagi setiap saksi yang mungkin.</p>
  </details>
  <details>
  <summary><h3>F. Kontras bukti konstruktif dan tak konstruktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan penolakan keberadaan melalui saksi eksplisit dari bukti keberadaan yang tidak menyediakan objek secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menjelaskan perbedaan informasi yang diberikan oleh bukti konstruktif dan tak konstruktif tanpa menyamakan validitas dengan cara penyajian.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti konstruktif keberadaan menunjukkan saksi dan memeriksa sifatnya.</li><li>Bukti tak konstruktif dapat menetapkan keberadaan melalui penalaran tak langsung tanpa memilih saksi eksplisit.</li><li>Bukti ketidakadaan menolak setiap saksi yang mungkin; keduanya tidak boleh tertukar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bukti konstruktif untuk $\exists x\in D\,P(x)$ menyajikan $a\in D$ dan menunjukkan $P(a)$, sehingga $\exists I$ dapat diterapkan. Bukti tak konstruktif dapat memperoleh $\exists x\,P(x)$ dari penolakan bahwa semua kandidat gagal, tanpa menetapkan kandidat tertentu. Keabsahan tetap dinilai terhadap premis dan aturan inferensi, bukan terhadap apakah saksi mudah dihitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan keberadaan secara konstruktif, pilih term tertutup $t$, verifikasi $t\in D$ dan $\varphi(t)$, lalu gunakan $\exists I$. Untuk bukti tak konstruktif, periksa apakah penalaran hanya menjamin keberadaan atau juga mengungkap saksi. Dalam kedua bentuk, jangan menerapkan $\exists I$ sebelum predikat benar-benar terbukti untuk term yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain unik $D=\{3,5\}$, $\exists x\in D\,(x>4)$ terbukti konstruktif dengan saksi $5$, sebab $5\in D$ dan $5>4$. Argumen ini langsung menunjukkan objek yang memenuhi syarat.</li><li><strong>Latihan 1:</strong> Berikan saksi konstruktif untuk $\exists x\in\mathbb{Z}\,(x^2=9)$ dan verifikasi syaratnya.</li><li><strong>Latihan 2:</strong> Jelaskan informasi apa yang hilang jika suatu bukti menetapkan $\exists x\,P(x)$ tanpa menyebut saksi tertentu.</li></ul>
  <h4>Batas Cakupan</h4><p>Perbedaan pendekatan diperkenalkan secara konseptual, bukan sebagai teori fondasi matematika. Rujukan utama: Kapiʻolani CC (2024), Bagian 5.3, “Non-Constructive Proof”; aturan $\exists I$ dirujuk dari Magnus &amp; Zach (2023), Bab 36.2, dan Open Logic Project (2026), *Natural Deduction: Quantifier Rules*.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi contoh ketidakadaan dengan memperjelas bahwa $\exists I$ memerlukan saksi, sedangkan $\exists E$ mengatur penggunaan saksi sementara. Definisi operasional kedua aturan telah diberikan pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut bukti ketidakadaan sebagai bukti keberadaan tak konstruktif. Jangan pula menyatakan bukti konstruktif hanya karena kesimpulannya eksistensial; saksi dan verifikasi predikat harus tampak dalam argumen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Penerapan pada teori bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aturan inferensi kuantor pada argumen teori bilangan, dengan perhatian pada pemilihan saksi, parameter yang benar-benar arbitrer, dan syarat keterbagian. Fokusnya adalah memeriksa keabsahan langkah inferensi, bukan mengembangkan pembuktian formal lanjutan.</p>

  <details>
  <summary><h3>A. Contoh jumlah dua bilangan ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan saksi eksistensial yang berbeda untuk dua bilangan ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bahwa jumlah dua bilangan ganjil merupakan bilangan genap melalui instansiasi dan generalisasi eksistensial.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan domain bilangan bulat dan definisikan ganjil sebagai bilangan berbentuk $2k+1$.</li><li>Pilih saksi secara terpisah untuk setiap bilangan; nilai yang menyaksikan keanehan $a$ tidak harus sama dengan nilai untuk $b$.</li><li>Susun ulang jumlah agar tampak sebagai dua kali bilangan bulat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada domain $\mathbb{Z}$, $O(n)$ berarti bilangan $n$ ganjil jika $\exists k\,(n=2k+1)$, sedangkan $E(n)$ berarti $\exists r\,(n=2r)$. Variabel $k,m,r$ berkisar pada bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sembarang $a,b\in\mathbb{Z}$ dengan $O(a)$ dan $O(b)$. Dengan $\exists E$, gunakan saksi $k$ dan $m$ sehingga $a=2k+1$ dan $b=2m+1$. Maka $a+b=2k+1+2m+1=2(k+m+1)$. Karena $k+m+1\in\mathbb{Z}$, aturan $\exists I$ memberi $E(a+b)$. Perhatikan bahwa $k$ dan $m$ adalah dua saksi yang dapat berbeda, bukan satu saksi yang dipaksakan sama.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $\mathbb{Z}$, $7=2(3)+1$ dan $11=2(5)+1$, sehingga $18=2(3+5+1)$ genap.</li><li><strong>Latihan 1:</strong> Nyatakan argumen umum di atas dengan kuantor untuk semua $a,b\in\mathbb{Z}$.</li><li><strong>Latihan 2:</strong> Tentukan apakah satu simbol saksi yang sama untuk kedua bilangan diperlukan.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini membahas inferensi kuantor dan pemilihan saksi, bukan pembahasan negasi berkuantor atau aturan proposisional murni. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3; Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.2 dan 36.5 serta Bab 37.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan $\exists E$ untuk memperoleh bentuk saksi dan $\exists I$ untuk menyatakan hasil. Bentuk aturan dirujuk pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan penting ialah menganggap saksi untuk $a$ dan $b$ harus identik, atau menyimpulkan genap tanpa menunjukkan bahwa $k+m+1$ tetap berada dalam domain $\mathbb{Z}$.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun argumen keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan transitivitas keterbagian dengan saksi yang dipilih berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa bahwa saksi dari dua premis keterbagian dapat digabungkan untuk membentuk saksi bagi kesimpulan.</p>
  <h4>Poin bahasan</h4><ul><li>Maknai $a\mid b$ melalui keberadaan pengali integer.</li><li>Gunakan saksi berbeda pada dua premis.</li><li>Substitusikan persamaan pertama ke persamaan kedua.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $a,b\in\mathbb{Z}$, definisikan $a\mid b$ jika dan hanya jika $\exists q\in\mathbb{Z}\,(b=aq)$. Bilangan $q$ adalah saksi keterbagian; definisi ini berlaku pula saat salah satu bilangan bernilai nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil $a,b,c\in\mathbb{Z}$ dan andaikan $a\mid b$ serta $b\mid c$. Dari definisi dan $\exists E$, peroleh saksi $q,r\in\mathbb{Z}$ dengan $b=aq$ dan $c=br$. Substitusi memberi $c=(aq)r=a(qr)$. Karena $qr\in\mathbb{Z}$, tetapkan saksi $qr$ melalui $\exists I$; maka $a\mid c$. Dengan demikian, $\forall a,b,c\in\mathbb{Z}\,((a\mid b\land b\mid c)\to a\mid c)$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $\mathbb{Z}$, $3\mid12$ dengan saksi $4$, dan $12\mid60$ dengan saksi $5$. Hasil kali saksi $20$ memenuhi $60=3(20)$, jadi $3\mid60$.</li><li><strong>Latihan 1:</strong> Tulis saksi umum untuk $x\mid y$ dan $y\mid z$, lalu turunkan saksi untuk $x\mid z$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa hasil kali dua bilangan bulat tetap bilangan bulat.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah rantai inferensi kuantor dalam definisi keterbagian; teori faktor prima dan bukti formal lanjutan berada di luar cakupan. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3; Zach et al. (2024), *Sets, Logic, Computation*, Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menggabungkan pembacaan definisi eksistensial dengan substitusi dan generalisasi eksistensial. Bentuk aturan $\exists E$ dan $\exists I$ dirujuk pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan saksi $q$ dan $r$ tanpa alasan. Kesimpulan juga tidak mengikuti hanya dari kemiripan bentuk: harus ditunjukkan secara eksplisit bahwa $qr$ adalah integer dan memenuhi persamaan yang diperlukan.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa definisi saksi eksistensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pemeriksaan saksi terhadap definisi eksistensial pada domain yang ditentukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa saksi yang diusulkan memenuhi predikat sekaligus berasal dari domain kuantor.</p>
  <h4>Poin bahasan</h4><ul><li>Bedakan keberadaan saksi dari pengetahuan nilai saksi.</li><li>Uji persamaan dan keanggotaan domain secara terpisah.</li><li>Gunakan $\exists I$ hanya setelah saksi memenuhi rumus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan $\exists x\in D\,P(x)$ benar jika ada objek dalam $D$ yang memenuhi $P$. Notasi terbatas ini dapat dibaca sebagai $\exists x\,(x\in D\land P(x))$. Saksi adalah objek konkret yang memenuhi kedua syarat tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa $\exists n\in\mathbb{N}\,(n^2+1=26)$, uji calon saksi $n=5$. Karena $5\in\mathbb{N}$ dan $5^2+1=26$, diperoleh $n^2+1=26$ untuk objek tersebut. Dengan $\exists I$, simpulkan $\exists n\in\mathbb{N}\,(n^2+1=26)$. Jika calon hanya memenuhi persamaan tetapi tidak berada dalam domain, ia bukan saksi bagi pernyataan terbatas itu.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $\mathbb{N}$, $5$ menjadi saksi untuk $n^2+1=26$ karena $25+1=26$.</li><li><strong>Latihan 1:</strong> Periksa apakah $n=4$ menjadi saksi bagi $\exists n\in\mathbb{N}\,(n^2+1=26)$.</li><li><strong>Latihan 2:</strong> Berikan saksi untuk $\exists n\in\mathbb{N}\,(n+3=10)$ dan verifikasi domainnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini menguji penggunaan saksi eksistensial, bukan negasi kuantor ataupun penyelesaian umum persamaan. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3; Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.2 dan 36.5.</p>
  <h4>Keterkaitan</h4><p>Validasi saksi mendahului $\exists I$; pada $\exists E$, saksi digunakan dalam subderivasi dengan syarat kebaruan yang dirujuk pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan eksistensi hanya karena suatu nilai tampak cocok. Periksa aritmetika, domain, dan bahwa substitusi nilai tersebut benar-benar membuat predikat terpenuhi.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat umum bilangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana sifat untuk setiap bilangan diturunkan dari parameter arbitrer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penggunaan parameter arbitrer dalam $\forall I$ dari penggunaan objek tertentu dalam $\exists I$.</p>
  <h4>Poin bahasan</h4><ul><li>Pilih objek sembarang dalam domain yang dinyatakan.</li><li>Turunkan predikat untuk objek tersebut tanpa asumsi khusus tentang nilainya.</li><li>Generalisasikan hanya jika parameter tidak bergantung pada premis khusus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\forall n\in\mathbb{Z}\,P(n)$ menyatakan bahwa setiap bilangan bulat memenuhi $P$. Dalam inferensi, $\forall I$ mengizinkan generalisasi dari parameter arbitrer, bukan dari konstanta yang dipilih karena sifat khususnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil $n\in\mathbb{Z}$ secara arbitrer. Karena $n+0=n$, predikat $P(n)$ dengan $P(x)$ berarti $x+0=x$ berlaku. Parameter $n$ tidak dipilih berdasarkan fakta khusus, sehingga $\forall I$ memberi $\forall n\in\mathbb{Z}\,(n+0=n)$. Sebaliknya, dari satu contoh terhitung saja, misalnya $n=2$, aturan tersebut tidak membenarkan generalisasi ke semua bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $\mathbb{Z}$, untuk parameter arbitrer $n$, identitas $n+0=n$ berlaku; maka $\forall n\in\mathbb{Z}\,(n+0=n)$.</li><li><strong>Latihan 1:</strong> Tentukan apakah verifikasi $4+0=4$ saja membenarkan $\forall n\in\mathbb{Z}\,(n+0=n)$.</li><li><strong>Latihan 2:</strong> Berikan satu contoh parameter yang tidak layak digeneralisasikan karena dipilih dengan syarat khusus.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya pada legitimasi generalisasi universal dan bukan pembuktian sifat aritmetika dari aksioma. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3; Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.4 dan Bab 37.</p>
  <h4>Keterkaitan</h4><p>Ketentuan parameter arbitrer dan syarat $\forall I$ dirujuk pada Bab 1–4. Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, membahas aturan universal dan syarat *eigenvariable*.</p>
  <h4>Kesalahan umum</h4><p>Generalisasi dari satu bilangan tertentu tidak sah. Hindari pula parameter yang masih bergantung pada asumsi khusus yang tidak berlaku umum atau yang belum dilepaskan.</p>
  </details>

  <details>
  <summary><h3>E. Audit keabsahan parameter integer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaudit apakah parameter, term, dan saksi tetap berada dalam domain bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa kebenaran aljabar suatu persamaan belum cukup jika aturan kuantor mensyaratkan objek dalam domain tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa domain parameter dan saksi di setiap langkah.</li><li>Pastikan term tertutup yang dipakai pada $\forall E$ dapat disubstitusikan dengan benar.</li><li>Bedakan konstanta saksi baru dalam $\exists E$ dari bilangan yang dipilih karena sifat khusus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Term tertutup $t$ tidak memuat variabel bebas. Dalam $\forall E$, substitusi $\varphi[t/x]$ harus menghindari penangkapan variabel dan sesuai dengan domain. Dalam $\exists E$, konstanta saksi baru, misalnya $c$, mewakili objek sementara; ia tidak boleh membawa asumsi tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan premisnya $\forall x\in\mathbb{Z}\,(x+2\in\mathbb{Z})$. Dengan $\forall E$ dan term tertutup $t=7$, diperoleh $7+2\in\mathbb{Z}$. Namun untuk term $t=\frac{1}{2}$, substitusi tidak dibenarkan bagi kuantor atas $\mathbb{Z}$ karena $\frac{1}{2}\notin\mathbb{Z}$. Audit juga setiap saksi hasil $\exists E$: gunakan konstanta baru dan jangan menggeneralisasikannya sebagai objek sembarang.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $\mathbb{Z}$, term tertutup $7$ menghasilkan $7+2=9\in\mathbb{Z}$ melalui instansiasi pernyataan universal.</li><li><strong>Latihan 1:</strong> Audit apakah $-3$ dan $\frac{1}{2}$ dapat menjadi term instansiasi untuk kuantor atas $\mathbb{Z}$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa konstanta saksi yang diperkenalkan oleh $\exists E$ harus baru.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada syarat domain, substitusi, dan *eigenvariable*; pembuktian formal lanjutan berada di rumpun 03. Rujukan utama: Kapiʻolani CC (2024), *Discrete Math for Computer Science*, Bagian 5.3; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Zach et al. (2024), *Sets, Logic, Computation*, Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Syarat $\forall E$, $\exists E$, dan *eigenvariable* dirujuk pada Bab 1–4. Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.1, 36.3, 36.4, 36.5 dan Bab 37, membahas instansiasi serta pembuktian dengan kuantor.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan term di luar domain, mengganti variabel secara tidak aman, atau memakai konstanta saksi lama. Kesimpulan $\exists E$ tidak boleh bergantung pada identitas khusus saksi sementara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Penerapan pada himpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aturan inferensi berkuantor untuk menyusun dan memeriksa argumen elementer tentang keanggotaan, inklusi, irisan, dan gabungan himpunan. Fokusnya adalah penalaran melalui elemen sembarang, saksi, serta penarikan kesimpulan relasi himpunan, bukan pengembangan teori himpunan sistematis.</p>
  <details>
  <summary><h3>A. Contoh setiap anggota himpunan bagian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana instansiasi universal mengubah pernyataan tentang semua anggota menjadi alasan untuk satu elemen tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan definisi inklusi dengan penggunaan $\forall E$ secara tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Arti $A\subseteq B$ sebagai pernyataan tentang setiap elemen.</li><li>Pemilihan elemen dari $A$ untuk memeriksa keanggotaan di $B$.</li><li>Perbedaan contoh terpilih dan elemen sembarang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan dalam domain $D$, definisikan $A\subseteq B$ melalui $\forall x\in D\,(x\in A\implies x\in B)$. Ungkapan $\forall x\in D$ dapat dipahami sebagai kuantifikasi atas domain yang telah ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $A\subseteq B$ dan $a\in A$, gunakan $\forall E$ pada definisi inklusi untuk memperoleh $a\in A\implies a\in B$, lalu simpulkan $a\in B$. Bentuk ini memeriksa satu anggota, tetapi belum membuktikan inklusi baru.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{N}$, misalkan $A=\{2,4\}$ dan $B=\{1,2,3,4\}$. Ambil $a=4$. Karena $A\subseteq B$ dan $4\in A$, instansiasi definisi memberi $4\in B$.</li><li><strong>Latihan 1:</strong> Untuk $D=\mathbb{Z}$, periksa apakah $-2\in B$ mengikuti dari $A\subseteq B$ dan $-2\in A$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa memeriksa satu anggota saja belum membuktikan $A\subseteq B$.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan memakai definisi inklusi sebagai konteks penerapan aturan, bukan teori himpunan sistematis yang menjadi milik rumpun 04. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Prinsip ini menjadi dasar metode elemen sembarang pada Subbab B. Aturan formal $\forall E$ dijelaskan pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap pemeriksaan beberapa anggota tertentu cukup untuk membuktikan pernyataan universal. Pastikan pula premis inklusi memang tersedia sebelum menerapkan definisinya.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun argumen elemen sembarang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan elemen sembarang dan generalisasi universal untuk membuktikan inklusi berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun argumen sah dari dua inklusi menuju inklusi ketiga, dengan menjaga syarat $\forall I$.</p>
  <h4>Poin bahasan</h4><ul><li>Memilih elemen sembarang dari himpunan pertama.</li><li>Menerapkan definisi inklusi dua kali.</li><li>Menggeneralisasi hasil tanpa asumsi khusus tentang elemen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam domain $D$, $A\subseteq B$ berarti $\forall x\in D\,(x\in A\implies x\in B)$. Elemen sembarang bukan saksi khusus; ia dipilih tanpa syarat selain yang dinyatakan dalam argumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan $A\subseteq C$, ambil $x$ sembarang dengan $x\in A$. Dari $A\subseteq B$ peroleh $x\in B$, lalu dari $B\subseteq C$ peroleh $x\in C$. Karena pilihan $x$ tidak khusus, gunakan $\forall I$ untuk mendapatkan $\forall x\in D\,(x\in A\implies x\in C)$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$, buktikan $A\subseteq B\land B\subseteq C\implies A\subseteq C$. Ambil sembarang $x\in A$: premis pertama memberi $x\in B$, premis kedua memberi $x\in C$, lalu $\forall I$ memberi $A\subseteq C$. Ilustrasi numerik konkret: untuk $A=\{2\}$, $B=\{2,4\}$, dan $C=\{2,4,6\}$, pengecekan $x=2$ memenuhi $2\in A\implies 2\in B\implies 2\in C$, memverifikasi inklusi berantai tanpa menggantikan bukti umum elemen sembarang.</li><li><strong>Latihan 1:</strong> Tulis langkah inferensi yang memperoleh $x\in B$ dari $A\subseteq B$ dan $x\in A$.</li><li><strong>Latihan 2:</strong> Nyatakan syarat yang membuat penerapan $\forall I$ pada argumen tersebut sah.</li></ul>
  <h4>Batas Cakupan</h4><p>Argumen dibatasi pada pola inferensi berkuantor untuk relasi inklusi. Teori himpunan sistematis menjadi milik rumpun 04. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Metode ini menggabungkan $\forall E$ untuk memakai premis inklusi dan $\forall I$ untuk menyimpulkan inklusi. Syarat umum kedua aturan dirujuk pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Generalisasi tidak sah jika $x$ dipilih karena memiliki sifat khusus yang belum dibuktikan berlaku bagi semua elemen. Jangan pula menghilangkan langkah antara $x\in B$ dan $x\in C$.</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan irisan dan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan aturan kuantor pada definisi keanggotaan dalam irisan dan gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan inklusi sederhana dengan mengurai syarat keanggotaan dan menggeneralisasi hasil.</p>
  <h4>Poin bahasan</h4><ul><li>Keanggotaan irisan mensyaratkan keanggotaan pada kedua himpunan.</li><li>Keanggotaan gabungan mensyaratkan keanggotaan setidaknya pada salah satu himpunan.</li><li>Penggunaan saksi untuk membaca disjungsi keanggotaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk domain $D$, definisi yang digunakan ialah $x\in A\cap B$ jika dan hanya jika $x\in A\land x\in B$, serta $x\in A\cup B$ jika dan hanya jika $x\in A\lor x\in B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan inklusi, ambil elemen sembarang dari himpunan di sebelah kiri. Uraikan definisi keanggotaannya, turunkan syarat yang diperlukan, lalu gunakan $\forall I$. Pada argumen dengan disjungsi, simpulan harus mengikuti dari masing-masing kemungkinan, bukan dari satu kemungkinan saja.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{R}$, buktikan $A\cap B\subseteq A$. Ambil sembarang $x\in A\cap B$: definisi irisan memberi $x\in A\land x\in B$, lalu eliminasi konjungsi memberi $x\in A$, dan $\forall I$ menyimpulkan $A\cap B\subseteq A$. Ilustrasi konkret: dengan $A=\{1,2,3\}$ dan $B=\{2,3,4\}$, irisan $A\cap B=\{2,3\}$ memiliki elemen $2\in A$ dan $3\in A$, konsisten dengan inklusi tersebut.</li><li><strong>Latihan 1:</strong> Buktikan $A\cap B\subseteq B$ menggunakan definisi irisan.</li><li><strong>Latihan 2:</strong> Jika $x\in A\cup B$, sebutkan dua kemungkinan yang harus dipertimbangkan untuk menyimpulkan $x\in A\cup B$.</li></ul>
  <h4>Batas Cakupan</h4><p>Definisi irisan dan gabungan hanya menjadi konteks bagi inferensi; teori himpunan sistematis menjadi milik rumpun 04. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Contoh ini mengembangkan metode elemen sembarang dari Subbab B. Aturan inferensi proposisional yang menyertai uraian bukan fokus bab ini dan dirujuk pada Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar syarat irisan dengan gabungan. Dari $x\in A\cap B$ diperoleh kedua keanggotaan, sedangkan dari $x\in A\cup B$ hanya diperoleh alternatif.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa penggunaan contoh penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan satu elemen sebagai saksi untuk membantah klaim inklusi yang tidak berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bukti universal dari pemeriksaan kegagalan pada satu anggota.</p>
  <h4>Poin bahasan</h4><ul><li>Klaim inklusi menyatakan bahwa setiap anggota memenuhi syarat.</li><li>Satu anggota yang melanggar syarat cukup untuk membantah inklusi.</li><li>Saksi tidak boleh diperlakukan sebagai elemen sembarang untuk generalisasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk domain $D$, klaim $A\subseteq B$ berbentuk $\forall x\in D\,(x\in A\implies x\in B)$. Contoh penyangkal berupa saksi $c$ yang memenuhi $c\in A$ dan $c\notin B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menolak inklusi, cukup memperoleh satu saksi dengan keanggotaan di $A$ dan bukan di $B$. Ini menunjukkan bahwa implikasi dalam klaim universal gagal pada saksi tersebut. Langkah ini tidak membuktikan kebalikan inklusi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{N}$, misalkan $A=\{1,3,5\}$ dan $B=\{1,2,3\}$. Ambil saksi $c=5$. Karena $5\in A$ dan $5\notin B$, klaim $A\subseteq B$ salah.</li><li><strong>Latihan 1:</strong> Tentukan apakah $B\subseteq A$ pada contoh tersebut; berikan alasan berbasis anggota.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu elemen yang berada di kedua himpunan tidak membuktikan inklusi.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh penyangkal digunakan untuk menguji klaim keanggotaan dan inklusi, bukan untuk mengembangkan teori himpunan sistematis yang menjadi milik rumpun 04. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi pembuktian universal pada Subbab B dengan pemeriksaan kegagalan. Perbedaan saksi dan elemen sembarang berkaitan dengan syarat $\exists E$ dan $\forall I$ pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan klaim universal dari satu contoh yang cocok. Sebaliknya, satu saksi yang memenuhi $c\in A$ dan $c\notin B$ memang cukup untuk menolak $A\subseteq B$.</p>
  </details>
  <details>
  <summary><h3>E. Menuliskan kesimpulan relasi himpunan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penulisan kesimpulan inklusi dari premis berkuantor dan penggunaan saksi eksistensial secara terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga agar kesimpulan relasi himpunan tepat mengikuti bentuk premis dan aturan yang digunakan.</p>
  <h4>Poin bahasan</h4><ul><li>Menerjemahkan premis universal menjadi fakta untuk elemen tertentu.</li><li>Membedakan bukti inklusi dari bukti keberadaan anggota.</li><li>Menjaga saksi baru dalam eliminasi eksistensial.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Premis $\exists x\in D\,P(x)$ menyatakan adanya saksi yang memenuhi $P$. Dalam $\exists E$, saksi sementara harus baru dan tidak boleh muncul dalam kesimpulan yang ditarik di luar subderivasi. Syarat lengkap dirujuk pada Bab 1–4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kesimpulan inklusi, buktikan implikasi keanggotaan bagi elemen sembarang, kemudian gunakan $\forall I$. Untuk kesimpulan eksistensial, sediakan satu saksi yang memenuhi predikat dan gunakan $\exists I$. Jangan mengubah keberadaan suatu anggota menjadi pernyataan tentang semua anggota.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$, misalkan $\forall x\in D\,(x\in A\implies x\in B)$ dan $a\in A$. Dari premis universal dengan $\forall E$ pada $a$ diperoleh $a\in A\implies a\in B$, lalu $a\in B$. Kesimpulan ini menyangkut $a$, bukan seluruh anggota $A$.</li><li><strong>Latihan 1:</strong> Dari $b\in C$, tuliskan kesimpulan eksistensial yang sah pada domain $D=\mathbb{Q}$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa saksi sementara dalam $\exists E$ tidak boleh menjadi nama pada kesimpulan akhir.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini merangkum pemakaian inferensi untuk relasi himpunan; teori himpunan sistematis menjadi milik rumpun 04. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Penulisan kesimpulan memadukan pola dari Subbab A–D. Aturan $\forall E$, $\forall I$, $\exists E$, dan $\exists I$ telah diperkenalkan pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan inklusi hanya dari satu fakta keanggotaan. Jangan pula menggeneralisasi saksi khusus atau membiarkan nama saksi sementara muncul bebas dalam kesimpulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Membaca argumen berkuantor</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembacaan kritis atas bukti berkuantor yang sudah ditulis: mengenali operator utama dan lingkupnya, memeriksa aritas predikat, serta menguji apakah setiap langkah mengikuti aturan yang tepat. Bab ini bukan pengganti pembahasan aturan pada Bab 1–4 dan tidak membahas pembuktian formal lanjutan.</p>

<details>
<summary><h3>A. Menandai lingkup kuantor</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada tanda kurung dan cakupan kuantor saat membaca setiap baris bukti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bagian rumus yang dikuasai kuantor sebelum menilai penggunaan aturan inferensi.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan operator utama setelah membaca tanda kurung.</li><li>Bedakan kuantor yang mengikat seluruh implikasi dari kuantor yang hanya mengikat antesedennya.</li><li>Jangan menyimpulkan kesamaan makna hanya dari kemiripan susunan simbol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lingkup kuantor adalah bagian rumus tempat variabel terikatnya muncul. Pada $\forall x\,(P(x)\to Q(x))$, kuantor mencakup seluruh implikasi. Pada $(\forall x\,P(x))\to Q(x)$, kuantor hanya mencakup $P(x)$; kemunculan $Q(x)$ di luar lingkup itu tidak terikat oleh kuantor tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai kurung, lingkup setiap kuantor, lalu operator utama. Contoh terhitung: pada domain $\mathbb{N}=\{0,1,2,\ldots\}$ (selaras dengan Bab 1.B), tetapkan $P(x)$ sebagai “$x$ genap” dan $Q(x)$ sebagai “$x&gt;0$”. Rumus $\forall x\,(P(x)\to Q(x))$ bernilai <strong>salah</strong> sebab substitusi $x=0\in\mathbb{N}$ membuat $P(0)$ benar tetapi $Q(0)$ salah. Sebaliknya, rumus $(\forall x\,P(x))\to Q(1)$ bernilai <strong>benar</strong> karena anteseden $\forall x\,P(x)$ salah (misalnya $P(1)$ salah). Perbedaan lingkup menentukan cara membaca kedua rumus.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Lihat prosedur di atas; tandai lingkup kuantor pada kedua rumus.</li><li><strong>Latihan 1:</strong> Tandai operator utama pada $\forall x\,(P(x)\land Q(x))$.</li><li><strong>Latihan 2:</strong> Jelaskan lingkup kuantor pada $(\exists x\,P(x))\to R(a,x)$ dan periksa kemunculan $x$ yang tidak terikat.</li></ul>
<h4>Batas Cakupan</h4><p>Fokusnya pembacaan struktur, bukan aturan negasi berkuantor. Rujukan utama: Magnus &amp; Zach (2023), Bab 36 dan 37.</p>
<h4>Keterkaitan</h4><p>Lingkup yang benar diperlukan untuk memeriksa instansiasi dan generalisasi pada subbab berikutnya; aturan diringkas pada Bab 1–4.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan tanda kurung, menganggap kuantor selalu mencakup seluruh baris, atau memakai variabel bebas seolah-olah sudah terikat.</p>
</details>

<details>
<summary><h3>B. Menandai predikat dan aritas</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membiasakan pembaca mengenali banyaknya argumen predikat dan menjaga kecocokan term pada setiap langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan predikat satu tempat dan dua tempat serta menemukan perubahan rumus yang tidak sah akibat salah membaca argumen.</p>
<h4>Poin bahasan</h4><ul><li>Catat jumlah tempat pada setiap predikat.</li><li>Bedakan variabel dari konstanta dan term tertutup.</li><li>Periksa bahwa substitusi hanya mengganti kemunculan variabel yang dimaksud.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Predikat $P(x)$ memiliki satu tempat, sedangkan $R(x,y)$ memiliki dua tempat. Aritas adalah banyaknya argumen predikat. Term tertutup $a$ dapat menggantikan variabel bebas dalam rumus, tetapi urutan argumen relasi harus dipertahankan: $R(a,b)$ tidak otomatis sama dengan $R(b,a)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa $\forall E$, cocokkan predikat, aritas, dan substitusi pada seluruh lingkup. Contoh terhitung: pada domain $\mathbb{Z}$, misalkan $R(x,y)$ berarti $x&lt;y$. Dari $\forall x\,R(x,x+1)$, penerapan $\forall E$ dengan $x:=2$ menghasilkan $R(2,3)$, yang benar. Baris $R(3,2)$ bukan hasil substitusi itu dan salah menurut tafsir yang diberikan.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Gunakan derivasi pada domain $\mathbb{Z}$ di atas untuk menandai aritas dan term pengganti.</li><li><strong>Latihan 1:</strong> Dari $\forall y\,R(0,y)$, tuliskan hasil $\forall E$ untuk $y:=4$.</li><li><strong>Latihan 2:</strong> Tandai aritas setiap predikat pada $\forall x\,(P(x)\to R(x,a))$.</li></ul>
<h4>Batas Cakupan</h4><p>Subbab ini membahas pembacaan simbol dan kecocokan substitusi, bukan teori relasi secara luas. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1–36.2 dan 37.</p>
<h4>Keterkaitan</h4><p>Identifikasi aritas mendahului pemeriksaan aturan tiap baris. Notasi substitusi dan aturan dasar dirujuk pada Bab 1–4.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan argumen, menukar urutannya, atau mengganti kemunculan yang tidak berada dalam lingkup variabel.</p>
</details>

<details>
<summary><h3>C. Memeriksa aturan pada setiap langkah</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberi urutan pemeriksaan lokal untuk memastikan label aturan cocok dengan premis dan kesimpulan satu langkah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaudit derivasi baris demi baris tanpa mencampur syarat aturan yang berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi premis yang dipakai dan formula hasil.</li><li>Periksa arah penerapan aturan serta term pengganti.</li><li>Untuk aturan eksistensial dan universal, periksa syarat saksi baru atau nama arbitrer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam $\varphi[t/x]$, term tertutup $t$ menggantikan kemunculan bebas $x$ pada $\varphi$. $\forall E$ menghasilkan instansiasi; $\exists I$ memperkenalkan saksi yang memenuhi rumus. Pada $\exists E$, saksi sementara harus memakai nama baru yang tidak mengganggu asumsi atau kesimpulan. Pada $\forall I$, nama yang digeneralisasi harus arbitrer, bukan bergantung pada asumsi khusus.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh terhitung: pada domain $\mathbb{N}$, dari $\forall x\,(x+1&gt;x)$, $\forall E$ dengan $x:=3$ memberi $4&gt;3$. Sesudah itu $\exists I$ memberi $\exists y\,(y&gt;3)$ dengan saksi $y:=4$. Periksa bahwa hasil kedua memakai formula yang sungguh memuat saksi tersebut. Jangan membalik arah: dari $\exists y\,(y&gt;3)$ tidak diperoleh $\forall y\,(y&gt;3)$.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Audit dua langkah pada domain $\mathbb{N}$ di atas.</li><li><strong>Latihan 1:</strong> Dari $\forall x\,P(x)$, periksa apakah $P(c)$ dapat diperoleh dengan $\forall E$.</li><li><strong>Latihan 2:</strong> Sebutkan syarat nama baru saat $\exists E$ dipakai.</li></ul>
<h4>Batas Cakupan</h4><p>Fokusnya audit langkah, bukan penyusunan sistem pembuktian lengkap. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1–36.5 dan 37.</p>
<h4>Keterkaitan</h4><p>Rincian aturan yang sudah dipelajari pada Bab 1–4 dipakai sebagai daftar periksa; subbab ini menekankan penerapannya pada bukti tertulis.</p>
<h4>Kesalahan umum</h4><p>Menerapkan aturan ke arah terbalik, memilih saksi sembarang, atau menggeneralisasi nama yang ditetapkan oleh asumsi tertentu.</p>
</details>

<details>
<summary><h3>D. Menilai sah atau tidaknya argumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan validitas argumen dari kebenaran suatu rumus dalam satu contoh atau satu domain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah kesimpulan mengikuti premis secara formal dan semantik, serta memakai contoh penyangkal secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Argumen sah bila tidak ada penafsiran yang membuat semua premis benar dan kesimpulan salah.</li><li>Bedakan kesalahan satu langkah dari argumen yang memang valid.</li><li>Gunakan contoh penyangkal untuk menolak klaim ketidakabsahan universal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi $\Gamma\vdash\psi$ menyatakan adanya derivasi formal dari premis $\Gamma$ ke kesimpulan $\psi$. Notasi $\Gamma\models\psi$ menyatakan konsekuensi semantik: setiap penafsiran yang memenuhi semua anggota $\Gamma$ juga memenuhi $\psi$.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh terhitung: pada domain $\mathbb{R}$, premis $\forall x\,(x&gt;0\to x^2&gt;0)$ dan $3&gt;0$ menghasilkan kesimpulan $3^2&gt;0$. Instansiasi universal memberi $3&gt;0\to 3^2&gt;0$, lalu penerapan implikasi proposisional memberi $9&gt;0$. Sebaliknya, dari $\forall x\,P(x)$ dan $\exists x\,Q(x)$, kesimpulan $\forall x\,Q(x)$ tidak mengikuti: pada domain $\{a,b\}$, ambil $P$ benar untuk keduanya dan $Q$ hanya benar untuk $a$.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Periksa argumen pada domain $\mathbb{R}$ dan penyangkal pada domain $\{a,b\}$ di atas.</li><li><strong>Latihan 1:</strong> Uji apakah $\forall x\,P(x)\vdash P(c)$ memakai aturan yang tepat.</li><li><strong>Latihan 2:</strong> Berikan penafsiran yang menguji $\exists x\,P(x)\models\forall x\,P(x)$.</li></ul>
<h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada argumen berkuantor dan contoh penyangkal, bukan kelengkapan sistem formal. Rujukan utama: Magnus &amp; Zach (2023), Bab 37.</p>
<h4>Keterkaitan</h4><p>Gunakan aturan Bab 1–4 untuk memeriksa derivasi dan konsep konsekuensi semantik dari pembahasan logika predikat sebelumnya.</p>
<h4>Kesalahan umum</h4><p>Menganggap premis yang kebetulan benar dalam satu contoh membuktikan validitas, atau menganggap satu langkah salah membuat setiap argumen sejenis tidak sah.</p>
</details>

<details>
<summary><h3>E. Latihan anotasi deret argumen</h3></summary>
<p><strong>Catatan:</strong> Subbab ini mengarahkan pembaca memberi anotasi terstruktur pada deret argumen, bukan hanya menyatakan kesimpulan akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pencatatan sumber tiap baris, operator utama, substitusi, dan status langkah dalam bukti ringkas.</p>
<h4>Poin bahasan</h4><ul><li>Nomori baris dan cantumkan premis atau aturan yang membenarkannya.</li><li>Tandai kuantor, lingkup, predikat, aritas, serta term saksi.</li><li>Pisahkan langkah yang sah dari langkah yang belum memiliki justifikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anotasi adalah catatan pemeriksaan di samping setiap baris derivasi. Catatan minimal memuat rujukan baris sebelumnya, nama aturan seperti $\forall E$ atau $\exists I$, dan penggantian term yang dilakukan. Untuk $\exists E$ dan $\forall I$, catat pula pemenuhan syarat nama.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh terhitung: domain $\mathbb{Z}$, premis $\forall x\,(x&lt;0\to x^2&gt;0)$ dan $-2&lt;0$. Anotasi: baris 1 premis universal; baris 2 premis; baris 3 dari baris 1 dengan $\forall E$, substitusi $x:=-2$, menghasilkan $-2&lt;0\to(-2)^2&gt;0$; baris 4 dari baris 2–3, penerapan implikasi, menghasilkan $4&gt;0$. Periksa setiap baris terhadap rumus sebelumnya.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Anotasi empat baris pada domain $\mathbb{Z}$ di atas.</li><li><strong>Latihan 1:</strong> Beri label aturan pada $\forall x\,R(x,a)$ menuju $R(b,a)$.</li><li><strong>Latihan 2:</strong> Temukan baris yang tidak beralasan dalam deret yang berakhir dengan $\forall x\,P(x)$ setelah memakai nama khusus.</li></ul>
<h4>Batas Cakupan</h4><p>Latihan menilai pembacaan dan justifikasi lokal, bukan menyusun pembuktian panjang. Rujukan utama: Magnus &amp; Zach (2023), Bab 37.</p>
<h4>Keterkaitan</h4><p>Anotasi menggabungkan lingkup, aritas, dan audit aturan dari subbab A–D; aturan dasar dirujuk pada Bab 1–4.</p>
<h4>Kesalahan umum</h4><p>Menulis nama aturan tanpa menunjukkan baris sumber, atau menganggap hasil yang benar secara kebetulan sudah memiliki derivasi sah.</p>
</details>

<details>
<summary><h3>F. Verifikasi kebebasan nama saksi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa apakah nama saksi benar-benar baru dan apakah nama arbitrer bebas dari ketergantungan yang dilarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan pelanggaran syarat nama pada eliminasi eksistensial dan generalisasi universal dalam bukti tertulis.</p>
<h4>Poin bahasan</h4><ul><li>Pisahkan saksi sementara dari konstanta yang sudah muncul dalam premis.</li><li>Periksa apakah nama saksi muncul pada kesimpulan akhir di luar cakupan subbukti.</li><li>Untuk generalisasi, pastikan nama yang dipilih tidak ditetapkan oleh asumsi khusus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nama baru atau konstanta segar adalah nama yang belum digunakan pada konteks yang relevan. Dalam $\exists E$, saksi sementara mewakili suatu objek yang memenuhi formula eksistensial, tetapi identitasnya tidak boleh diasumsikan khusus. Dalam $\forall I$, objek bernama harus dipilih secara arbitrer agar kesimpulan universal tidak bergantung pada ciri khususnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh terhitung: pada domain $\{a,b\}$, dari $\exists x\,P(x)$, andaikan subbukti memakai saksi baru $c$ dan memperoleh $P(c)$. Kesimpulan yang dapat dilepas dari subbukti adalah klaim yang tidak menyebut $c$, bukan $P(c)$ sebagai fakta tentang konstanta tertentu. Jika $c$ sudah dipakai sebagai nama tetap dalam premis, syarat kesegaran gagal. Periksa pula bahwa tidak ada asumsi terbuka yang membuat $c$ khusus.</p>
<h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Audit penggunaan $c$ pada domain $\{a,b\}$ di atas.</li><li><strong>Latihan 1:</strong> Tentukan apakah $\forall x\,P(x)$ dapat digeneralisasi dari $P(a)$ jika $a$ muncul pada premis.</li><li><strong>Latihan 2:</strong> Periksa apakah kesimpulan yang menyebut saksi sementara boleh keluar dari subbukti $\exists E$.</li></ul>
<h4>Batas Cakupan</h4><p>Fokusnya syarat nama dan audit kesimpulan, bukan pembahasan lengkap sistem deduksi. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.4–36.5 dan 37.</p>
<h4>Keterkaitan</h4><p>Prinsip ini melengkapi aturan pada Bab 1–4. Bandingkan pula Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>, Zach et al. (2024), Bagian 2.5.3, dan Kapiʻolani CC (2024), Bagian 5.3.</p>
<h4>Kesalahan umum</h4><p>Menganggap saksi yang ada dalam premis otomatis segar, atau menggeneralisasi dari objek yang dipilih berdasarkan asumsi tertentu.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan umum inferensi predikat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis kesalahan penggunaan $\forall E$, $\forall I$, $\exists E$, dan $\exists I$, terutama pertukaran urutan kuantor, pemilihan saksi, domain yang tidak dinyatakan, serta penerapan aturan pada posisi rumus yang keliru. Fokusnya adalah pemeriksaan dan perbaikan inferensi, bukan teori negasi berkuantor atau pembuktian formal lanjutan.</p>
  <details>
  <summary><h3>A. Menukar urutan kuantor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan konsekuensi kuantor berurutan dan mencegah pertukaran yang tidak sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah perubahan urutan kuantor mempertahankan makna dan kebenaran suatu pernyataan.</p>
  <h4>Poin bahasan</h4><ul><li>Urutan kuantor menyatakan urutan pemilihan objek.</li><li>Saksi untuk kuantor eksistensial dapat bergantung pada objek yang dipilih oleh kuantor universal sebelumnya.</li><li>Kebenaran satu urutan tidak otomatis membuktikan urutan lainnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam domain $D$, $\forall x\,\exists y\,R(x,y)$ mengizinkan pilihan $y$ yang bergantung pada $x$. Sebaliknya, $\exists y\,\forall x\,R(x,y)$ menuntut satu saksi tetap yang berlaku bagi setiap $x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa urutan kuantor, lalu cari makna saksi. Untuk membantah klaim universal, cukup temukan satu objek yang gagal; untuk membantah klaim eksistensial, tunjukkan bahwa setiap calon saksi gagal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Di $\mathbb{Z}$, $\forall x\,\exists y\,(x<y)$ benar: untuk setiap $x$, pilih $y=x+1$. Namun $\exists y\,\forall x\,(x<y)$ salah. Untuk setiap calon $y\in\mathbb{Z}$, ambil $x=y$; maka $x<y$ salah.</li><li><strong>Latihan 1:</strong> Uji kedua urutan kuantor untuk $R(x,y)$ yang berarti $x=y$ pada $\mathbb{Z}$.</li><li><strong>Latihan 2:</strong> Berikan domain dan relasi yang membuat hanya satu urutan benar.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini membahas urutan kuantor sebagai sumber kesalahan inferensi, bukan hukum negasi berkuantor. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.3–36.6.</p>
  <h4>Keterkaitan</h4><p>Gunakan aturan $\forall E$, $\forall I$, $\exists E$, dan $\exists I$ sebagaimana dirangkum pada Bab 1–4; Bab 37 membahas bukti dengan kuantor.</p>
  <h4>Kesalahan umum</h4><p>Menganggap saksi $y$ yang dipilih sesudah melihat $x$ pasti dapat diganti dengan satu saksi tetap untuk semua $x$.</p>
  </details>
  <details>
  <summary><h3>B. Salah memberi nama saksi atau eigenvariable</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa nama variabel saja tidak menjamin pemenuhan syarat saksi baru dan eigenvariable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan nama yang dipakai dalam eliminasi eksistensial atau generalisasi universal mencemari bukti.</p>
  <h4>Poin bahasan</h4><ul><li>Saksi untuk $\exists E$ harus mewakili objek baru yang belum ditentukan.</li><li>Eigenvariable tidak boleh bergantung pada asumsi terbuka yang tidak semestinya.</li><li>Penggantian nama variabel terikat tidak mengubah syarat aturan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam $\exists E$, dari $\exists x\,P(x)$ dan subbukti dengan asumsi $P(a)$, simpulan harus mengikuti tanpa ketergantungan pada $a$. Untuk $\forall I$, objek arbitrer yang diwakili $a$ tidak boleh bergantung pada asumsi khusus yang masih terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menerapkan aturan, pilih nama baru yang tidak muncul pada kesimpulan yang diturunkan, asumsi lain yang relevan, atau konteks yang mengikat saksi. Setelah subbukti selesai, pastikan asumsi saksi dapat dilepaskan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{u,v\}$, dari $\exists x\,P(x)$, andaikan $P(u)$ dan simpulkan $P(u)$. Langkah ini tidak membuktikan $P(u)$ tanpa asumsi saksi. Untuk $\exists E$, saksi harus ditulis dengan nama baru, misalnya $a$, lalu simpulan yang tidak memuat $a$ diperoleh sebelum asumsi $P(a)$ dilepaskan.</li><li><strong>Latihan 1:</strong> Tinjau apakah generalisasi dari $P(a)$ menjadi $\forall x\,P(x)$ sah saat asumsi $P(a)$ masih terbuka.</li><li><strong>Latihan 2:</strong> Perbaiki nama saksi pada derivasi yang memakai konstanta kesimpulan sebagai saksi.</li></ul>
  <h4>Batas Cakupan</h4><p>Syarat eigenvariable dan saksi baru menjadi fokus; rincian aturan tidak diulang panjang. Rujukan utama: Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, syarat *eigenvariable*; Magnus &amp; Zach (2023), Bab 36.4–36.6.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan aturan pada Bab 1–4 dan gunakan kerangka bukti berkuantor di Bab 37 Magnus &amp; Zach.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa mengganti huruf saksi menjadi huruf lain otomatis membuatnya baru, padahal nama itu masih terikat oleh asumsi atau muncul pada kesimpulan.</p>
  </details>
  <details>
  <summary><h3>C. Melupakan spesifikasi domain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa penilaian validitas dan pilihan saksi selalu bergantung pada domain yang ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan pembaca menyatakan domain sebelum menerapkan atau mengevaluasi aturan kuantor.</p>
  <h4>Poin bahasan</h4><ul><li>Variabel kuantor menjelajah seluruh domain yang ditentukan.</li><li>Perubahan domain dapat mengubah nilai kebenaran premis dan simpulan.</li><li>Asumsi domain kosong perlu dinyatakan, bukan disisipkan diam-diam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Domain $D$ adalah himpunan objek yang menjadi jangkauan variabel. Konstanta atau saksi yang dipakai dalam interpretasi harus merujuk pada anggota domain. Keberadaan objek dalam domain tidak dapat disimpulkan tanpa syarat yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis domain, makna predikat, dan interpretasi konstanta sebelum menguji $\models$ atau menyusun $\vdash$. Pastikan contoh penyangkal benar-benar berada di domain tersebut dan semua premis dinilai pada interpretasi yang sama.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Ambil $D=\{0,1,2\}$ dan $P(x)$ berarti $x>1$. Maka $\exists x\,P(x)$ benar, disaksikan oleh $2$, sedangkan $\forall x\,P(x)$ salah karena $P(0)$ salah. Jika domain keliru dianggap $\{2\}$, kedua penilaian dapat berubah.</li><li><strong>Latihan 1:</strong> Evaluasi $\forall x\,Q(x)$ untuk $D=\{1,2,3\}$ dengan $Q(x)$ berarti $x$ genap.</li><li><strong>Latihan 2:</strong> Berikan interpretasi domain terbatas yang membantah simpulan dari premis yang diberikan.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup dampak domain, termasuk perhatian pada domain kosong, bukan teori model secara menyeluruh. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.3–36.6.</p>
  <h4>Keterkaitan</h4><p>Hubungkan pemeriksaan domain dengan $\models$ dan contoh penyangkal; untuk aturan formal, gunakan ringkasan Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan saksi yang bukan anggota domain, atau menganggap pernyataan benar pada satu domain otomatis benar pada domain lain.</p>
  </details>
  <details>
  <summary><h3>D. Memakai aturan saat kuantor bukan operator utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan instansiasi kuantor dari perubahan yang tidak diizinkan pada bagian dalam rumus majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah penerapan $\forall E$ pada kemunculan kuantor yang bukan operator utama dari premis yang tersedia.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan bekerja pada rumus yang menjadi premis atau baris derivasi.</li><li>Kuantor di dalam anteseden implikasi tidak otomatis dapat dihapus.</li><li>Kesimpulan harus mengikuti premis, bukan hanya bentuk bagian rumus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Operator utama sebuah rumus majemuk adalah penghubung terluar. Dalam $(\forall x\,P(x))\to Q$, operator utamanya ialah implikasi; $\forall x\,P(x)$ hanya bagian anteseden.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memperoleh $P(t)$ dengan $\forall E$, terlebih dahulu harus tersedia baris $\forall x\,P(x)$. Dari implikasi saja, bagian anteseden tidak dapat diperlakukan sebagai premis terpisah. Periksa daftar asumsi dan baris yang telah diturunkan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Di $D=\{0\}$, tetapkan $P(x)$ benar untuk setiap $x$ dan $Q$ salah. Premis $(\forall x\,P(x))\to Q$ salah. Maka penggunaan $\forall E$ pada bagian anteseden untuk menyatakan bahwa premis memberikan $P(0)$ tidak sah; premis itu bukan $\forall x\,P(x)$, melainkan implikasi.</li><li><strong>Latihan 1:</strong> Tentukan baris tambahan yang diperlukan agar $\forall E$ dapat menghasilkan $P(a)$.</li><li><strong>Latihan 2:</strong> Identifikasi operator utama pada $R\to(\exists x\,Q(x))$.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya pada posisi rumus dan penggunaan $\forall E$, bukan aturan inferensi proposisional secara lengkap. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1–36.6; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*.</p>
  <h4>Keterkaitan</h4><p>Aturan kuantor diringkas pada Bab 1–4; penerapan pada bukti lengkap dikembangkan dalam Bab 37 Magnus &amp; Zach.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kuantor dari klausa yang tampak di dalam premis tanpa terlebih dahulu membuktikan atau memperoleh klausa itu sebagai baris tersendiri.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa perbaikan bukti</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan pemeriksaan berurutan untuk menemukan dan memperbaiki kesalahan inferensi berkuantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan audit ringkas yang dapat diterapkan pada setiap baris bukti berkuantor.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa domain, bentuk rumus, dan posisi operator utama.</li><li>Pastikan saksi dan eigenvariable memenuhi syarat kebaruan.</li><li>Uji klaim semantik dengan contoh penyangkal bila perlu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Derivasi $\Gamma\vdash\varphi$ sah jika setiap baris mengikuti asumsi atau aturan yang tepat. Konsekuensi $\Gamma\models\varphi$ menyatakan bahwa setiap interpretasi yang memenuhi premis juga memenuhi simpulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa: (1) tetapkan $D$; (2) cocokkan bentuk baris dengan aturan; (3) pastikan term substitusi tertutup dan bebas untuk variabel; (4) cek saksi baru pada $\exists E$; (5) cek bahwa objek $\forall I$ arbitrer; (6) lepaskan asumsi yang tepat; (7) cari penyangkal semantik untuk menguji validitas.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$ dengan $R(x,y): x=y$, audit derivasi cacat berikut yang mengklaim $\exists y\,R(0,y)\vdash\forall x\,\exists y\,R(x,y)$: (1) $\exists y\,R(0,y)$ premis; (2) $\forall x\,\exists y\,R(x,y)$ dari $\forall I$ pada konstanta tetap $0$. Daftar periksa langkah (5) menolak baris (2) karena $0$ sudah muncul pada premis terbuka dan bukan <em>eigenvariable</em> segar. Perbaikan yang sah menuntut premis universal $\forall x\,R(x,x)$ lalu memakai variabel arbitrer segar $c$ (bukan $0$): dari $\forall E$ diperoleh $R(c,c)$, dengan $\exists I$ diperoleh $\exists y\,R(c,y)$, barulah $\forall I$ menghasilkan $\forall x\,\exists y\,R(x,y)$.</li><li><strong>Latihan 1:</strong> Audit derivasi yang memakai saksi eksistensial pada kesimpulan.</li><li><strong>Latihan 2:</strong> Buat daftar pemeriksaan domain dan eigenvariable untuk bukti singkat.</li></ul>
  <h4>Batas Cakupan</h4><p>Daftar ini memperbaiki kesalahan dasar, bukan menggantikan pembuktian formal lanjutan. Rujukan utama: Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, syarat *eigenvariable*; Magnus &amp; Zach (2023), Bab 36.3–36.6 dan Bab 37.</p>
  <h4>Keterkaitan</h4><p>Gunakan aturan yang telah diperkenalkan pada Bab 1–4. Zach et al. (2024), Bagian 2.5.3, dan Kapiʻolani CC (2024), Bagian 5.3, memberi penguatan aturan dan bukti pernyataan berkuantor.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bukti rapi secara notasi pasti sah. Setiap baris tetap memerlukan aturan, premis, dan syarat penggunaan yang dapat ditunjuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan deret berkuantor</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pemilihan dan urutan aturan $\forall E$, $\forall I$, $\exists E$, dan $\exists I$ melalui soal bertingkat, pemeriksaan contoh penyangkal, serta penulisan kesimpulan. Bab ini bukan pengantar pembuktian formal lanjutan; syarat saksi baru dan variabel eigen tetap harus dipenuhi pada setiap langkah.</p>

  <details>
  <summary><h3>A. Soal satu kuantor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penggunaan satu kuantor untuk memperoleh instansiasi atau kesimpulan eksistensial yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kapan informasi universal dapat diterapkan pada saksi yang tersedia dan kapan suatu contoh cukup untuk membentuk klaim eksistensial.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan $\forall E$ untuk mengganti variabel dengan term tertutup yang sesuai.</li><li>Gunakan $\exists I$ setelah memperoleh satu instansiasi yang memenuhi predikat.</li><li>Jangan menyimpulkan klaim universal dari satu atau beberapa contoh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\varphi[t/x]$ menyatakan hasil substitusi term tertutup $t$ untuk kemunculan bebas $x$ dalam $\varphi$. Aturan $\forall E$ dan $\exists I$ dirujuk dari Bab 1–4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\forall x\,\varphi(x)$, peroleh $\varphi[t/x]$; dari $\varphi[t/x]$, peroleh $\exists x\,\varphi(x)$. Periksa bahwa term cocok dengan domain dan substitusi tidak mengikat variabel secara keliru.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{N}$, dari $\forall n\,(n+1&gt;n)$, dengan $\forall E$ untuk $n=2$ diperoleh $3&gt;2$, lalu dengan $\exists I$ diperoleh $\exists n\,(n+1&gt;n)$.</li><li><strong>Latihan 1:</strong> Dari $\forall x\,P(x)$, turunkan $P(a)$ untuk konstanta $a$ yang mewakili anggota domain.</li><li><strong>Latihan 2:</strong> Dari $Q(b)$, tuliskan kesimpulan eksistensial yang mengikuti dengan $\exists I$.</li></ul>
  <h4>Batas Cakupan</h4><p>Negasi berkuantor dan aturan proposisional murni bukan fokus di sini. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.1 ($\forall E$) dan 36.2 ($\exists I$); Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menjadi bekal untuk menghubungkan premis berkuantor dengan saksi pada Subbab B–D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\forall E$ membolehkan substitusi sembarang yang bukan term tertutup, atau menerapkan $\exists I$ tanpa menunjukkan satu saksi yang memenuhi predikat.</p>
  </details>

  <details>
  <summary><h3>B. Soal dua kuantor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji urutan kuantor dan pemilihan aturan saat satu hasil instansiasi masih memuat kuantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun derivasi singkat dengan dua kuantor serta membedakan pertukaran urutan yang sah dalam konteks universal dari pertukaran yang tidak boleh diasumsikan secara umum.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan $\forall E$ dapat diterapkan berturut-turut pada dua variabel.</li><li>Kesimpulan universal memerlukan $\forall I$ dengan variabel yang tidak bergantung pada asumsi khusus.</li><li>Periksa apakah domain kosong diizinkan dalam kerangka yang dipakai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$R(x,y)$ adalah predikat dua tempat. $\forall x\,\forall y\,R(x,y)$ menyatakan bahwa setiap pasangan anggota domain memenuhi $R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan $\forall y\,\forall x\,R(x,y)$, ambil variabel arbitrer $y$, lalu $x$, instansiasikan premis, dan generalisasikan kembali dalam urutan terbalik. Variabel yang digeneralisasi tidak boleh bergantung pada asumsi khusus.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{a,b\}$, untuk membuktikan $\forall y\,\forall x\,(x=x)$ dari $\forall x\,\forall y\,(x=x)$, gunakan variabel arbitrer segar $u, v$ yang tidak terikat pada konstanta tetap domain: dua penerapan $\forall E$ menghasilkan $u=u$, lalu generalisasi berurutan $\forall I$ pada $u$ dan kemudian $v$ menghasilkan $\forall y\,\forall x\,(x=x)$. Verifikasi langsung pada domain $\{a,b\}$ juga mengonfirmasi $a=a$ dan $b=b$ keduanya benar.</li><li><strong>Latihan 1:</strong> Buktikan $\forall x\,\forall y\,R(x,y)\vdash\forall y\,\forall x\,R(x,y)$ dengan variabel arbitrer.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa $\forall x\,\exists y\,R(x,y)$ tidak langsung memberi $\exists y\,\forall x\,R(x,y)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada aturan kuantor, bukan sistem pembuktian lanjutan. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.3–36.4 dan Bab 37; Open Logic Project (2026), *Natural Deduction: Quantifier Rules*.</p>
  <h4>Keterkaitan</h4><p>Urutan penerapan menjadi penting ketika premis juga memuat saksi eksistensial, sebagaimana pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap urutan semua kuantor dapat ditukar. Kesetaraan urutan dua kuantor universal pada domain yang sama tidak membenarkan pertukaran kuantor universal dan eksistensial.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran dan contoh penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan premis universal dan eksistensial serta memakai model kecil untuk menguji validitas argumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan urutan aturan yang menghasilkan kesimpulan dan membedakan keberadaan saksi secara terpisah dari keberadaan satu saksi bersama.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk $\exists E$, gunakan saksi baru yang tidak muncul dalam asumsi terbuka maupun kesimpulan.</li><li>Saksi bagi dua klaim eksistensial belum tentu objek yang sama.</li><li>Model penyangkal cukup menunjukkan premis benar dan kesimpulan salah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta saksi baru, misalnya $c$, mewakili objek yang diperkenalkan sementara dalam subderivasi $\exists E$. Variabel eigen harus memenuhi syarat kebaruan dan tidak boleh muncul bebas pada kesimpulan yang hendak diturunkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk argumen campuran, instansiasikan premis universal pada saksi eksistensial, gunakan implikasi, lalu bentuk klaim eksistensial dengan $\exists I$. Untuk menguji entailmen, cari interpretasi yang memenuhi semua premis tetapi menggagalkan kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Argumen $\forall x\,(F(x)\to G(x)),\ \exists x\,F(x)\vdash\exists x\,G(x)$ sah: ambil saksi baru $c$ untuk $F(c)$, peroleh $F(c)\to G(c)$ dengan $\forall E$, lalu $G(c)$ dan $\exists x\,G(x)$.</li><li><strong>Latihan 1:</strong> Uji apakah $\exists x\,P(x),\ \exists x\,Q(x)\models\exists x\,(P(x)\land Q(x))$. Berikan penyangkal pada $D=\{1,2\}$.</li><li><strong>Latihan 2:</strong> Identifikasi syarat saksi baru pada penerapan $\exists E$ dalam argumen di atas.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya validitas inferensi kuantor, bukan negasi berkuantor. Rujukan utama: Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, khusus syarat *eigenvariable*; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Model penyangkal melengkapi derivasi sintaktis $\vdash$ dengan pemeriksaan semantik $\models$.</p>
  <h4>Kesalahan umum</h4><p>Pada $D=\{1,2\}$, tetapkan $P$ benar hanya pada $1$ dan $Q$ benar hanya pada $2$. Kedua premis benar, tetapi tidak ada anggota yang memenuhi $P(x)\land Q(x)$; menyamakan kedua saksi adalah keliru.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan rubrik verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi langkah pemeriksaan yang dapat diterapkan untuk menilai derivasi, penggunaan saksi, dan klaim validitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa setiap baris mengikuti aturan yang disebutkan dan bahwa syarat samping aturan kuantor dipenuhi.</p>
  <h4>Poin bahasan</h4><ul><li>Catat premis, target, dan alasan pada setiap baris.</li><li>Periksa cakupan variabel, term tertutup, dan kesegaran saksi.</li><li>Bedakan bukti derivasi dari pengujian model.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Derivasi $\Gamma\vdash\psi$ adalah penurunan formal dari himpunan premis $\Gamma$ menuju $\psi$. Konsekuensi $\Gamma\models\psi$ berarti setiap model yang memenuhi $\Gamma$ juga memenuhi $\psi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rubrik: 1 poin untuk target dan premis yang tepat; 1 untuk tiap penerapan aturan yang sah; 1 untuk syarat eigenvariable atau saksi baru; 1 untuk kesimpulan; 1 untuk verifikasi model bila diminta. Kurangi nilai jika kesimpulan melebihi yang didukung.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$, premis $\forall z\,(z+0=z)$ memberi $-1+0=-1$ melalui $\forall E$ dengan term $-1$. Pemeriksaan: term berada di domain, substitusi tepat, dan tidak ada generalisasi yang dilakukan.</li><li><strong>Latihan 1:</strong> Nilai derivasi yang memakai saksi $c$ yang sudah muncul bebas pada kesimpulan $\exists E$.</li><li><strong>Latihan 2:</strong> Buat daftar pemeriksaan untuk $\forall I$ ketika ada asumsi sementara dalam subderivasi.</li></ul>
  <h4>Batas Cakupan</h4><p>Rubrik ini alat latihan, bukan pengganti teori pembuktian lengkap. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Verifikasi aturan mendukung penyusunan jawaban ringkas dan dapat diaudit pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menilai derivasi hanya dari kebenaran kesimpulan, tanpa memeriksa alasan tiap baris; atau menganggap contoh terbatas sebagai bukti universal.</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan kesimpulan ringkas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penyajian hasil yang singkat, tetapi tetap menyebut aturan dan kondisi yang menentukan keabsahannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum apakah argumen sah, bagaimana saksi digunakan, atau mengapa suatu entailmen gagal, tanpa menghilangkan alasan pokok.</p>
  <h4>Poin bahasan</h4><ul><li>Nyatakan status valid atau tidak valid secara langsung.</li><li>Sebut aturan kunci dan peran saksi.</li><li>Untuk penyangkal, cantumkan domain dan interpretasi predikat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan ringkas tetap membedakan derivabilitas $\vdash$ dari konsekuensi semantik $\models$. Simbol domain $D$ menunjukkan objek yang menjadi jangkauan kuantor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pola: “Argumen sah karena …”; atau “Entailmen tidak valid: pada model …, premis benar sedangkan kesimpulan salah.” Pastikan tiap klaim dapat dilacak ke aturan atau interpretasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{u,v\}$, dari $\forall x\,\forall y\,(x=y\to x=y)$ diperoleh $\forall y\,\forall x\,(x=y\to x=y)$ dengan $\forall E$ dan generalisasi berurutan; kedua bentuk universal setara.</li><li><strong>Latihan 1:</strong> Tulis kesimpulan satu kalimat untuk argumen pada Subbab C pertama, dengan menyebut $\forall E$ dan $\exists I$.</li><li><strong>Latihan 2:</strong> Ringkas penyangkal Subbab C dalam dua kalimat, termasuk nilai predikat pada setiap anggota domain.</li></ul>
  <h4>Batas Cakupan</h4><p>Penulisan ringkas tidak mencakup teknik pembuktian matematis lanjutan. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Bab ini mengonsolidasikan latihan aturan kuantor Buku 13 dan menjadi prasyarat konseptual, bukan pengganti, rumpun 03 tentang pembuktian matematis.</p>
  <h4>Kesalahan umum</h4><p>Kesimpulan yang hanya menyatakan “benar” tanpa alasan, atau menyebut model penyangkal tanpa menunjukkan bahwa premis benar dan kesimpulan salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Hubungan proposisional dan predikat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara menggabungkan aturan kuantor dengan aturan proposisional dalam satu argumen. Fokusnya adalah urutan penerapan, penggunaan asumsi dan subbukti, serta pelepasan asumsi yang sah. Aturan proposisional murni dirujuk ke Buku 12; bab ini tidak mengembangkan teori pembuktian formal lanjutan.</p>

  <details>
  <summary><h3>A. Aturan proposisional tetap berlaku</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa hasil instansiasi kuantor dapat diproses dengan aturan proposisional yang telah dipelajari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali rumus hasil penerapan aturan kuantor sebagai premis atau kesimpulan antara bagi aturan proposisional.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan kuantor menghubungkan pernyataan umum atau eksistensial dengan kasus tertentu.</li><li>Aturan proposisional bekerja pada bentuk logis rumus yang tersedia, termasuk rumus berpredikat.</li><li>Kesahihan gabungan aturan ditentukan oleh validitas setiap langkah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika konstanta $a$ berada dalam domain $D$, penerapan $\forall E$ pada $\forall x\,P(x)$ menghasilkan $P(a)$. Rumus hasil ini dapat dipakai bersama premis lain dalam modus ponens (MP), modus tollens (MT), dilema konstruktif (CD), pengenalan implikasi ($\to I$), atau eliminasi disjungsi ($\lor E$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan objek berada dalam domain, terapkan aturan kuantor dengan substitusi yang sah, lalu identifikasi bentuk proposisional yang cocok. Jangan menyimpulkan bahwa aturan kuantor mengubah validitas aturan proposisional.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$, dari $\forall x\,(A(x)\to B(x))$ dan $A(2)$, $\forall E$ memberi $A(2)\to B(2)$; MP memberi $B(2)$.</li><li><strong>Latihan 1:</strong> Pada $D=\mathbb{N}$, tentukan kesimpulan dari $\forall x\,(C(x)\to D(x))$ dan $C(5)$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa $\forall x\,E(x)$ tidak langsung menghasilkan $\exists x\,E(x)$ tanpa memastikan ketentuan domain.</li></ul>
  <h4>Batas Cakupan</h4><p>MP, MT, CD, $\to I$, dan $\lor E$ sebagai aturan proposisional murni dibahas di Buku 12, bukan diajarkan ulang di sini. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghubungkan aturan kuantor Buku 13 dengan perangkat proposisional Buku 12, sebagai dasar untuk contoh gabungan pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan proposisional sebelum memperoleh rumus yang diperlukan, atau menganggap instansiasi universal sendiri membuktikan kesimpulan yang memerlukan MP.</p>
  </details>

  <details>
  <summary><h3>B. Contoh gabungan modus ponens dan kuantor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperagakan satu derivasi yang menggabungkan instansiasi universal, modus ponens, dan eliminasi disjungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan inferensi yang tepat untuk argumen berkuantor dengan premis universal dan fakta tentang objek tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Instansiasi hanya dilakukan pada objek yang termasuk domain.</li><li>Premis universal dapat menyediakan implikasi untuk objek yang sama.</li><li>Kesimpulan antara dapat memerlukan aturan proposisional, bukan aturan kuantor tambahan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta $d$ menamai suatu objek dalam domain. $\forall E$ mengganti variabel terikat dengan konstanta yang sesuai; MP menggunakan implikasi dan antesedennya; eliminasi disjungsi dapat menyingkirkan pilihan yang bertentangan dengan premis lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Derivasi yang diminta: $\forall x\,(P(x)\to(Q(x)\lor R(x))),\ \forall x\,\neg Q(x),\ P(d)\vdash R(d)$. Dari premis pertama, $\forall E$ memberi $P(d)\to(Q(d)\lor R(d))$. Dengan $P(d)$ dan MP diperoleh $Q(d)\lor R(d)$. Dari premis kedua, $\forall E$ memberi $\neg Q(d)$. Eliminasi disjungsi kemudian menghasilkan $R(d)$. Tiap langkah mempertahankan subskrip objek yang sama.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$, dari $\forall x\,(P(x)\to(Q(x)\lor R(x)))$, $\forall x\,\neg Q(x)$, dan $P(d)$, diperoleh $R(d)$ seperti pada derivasi di atas.</li><li><strong>Latihan 1:</strong> Pada $D=\mathbb{N}$, turunkan $S(4)$ dari $\forall x\,(T(x)\to(S(x)\lor U(x)))$, $\forall x\,\neg U(x)$, dan $T(4)$.</li><li><strong>Latihan 2:</strong> Tunjukkan langkah mana yang tidak sah jika premis $\forall x\,\neg Q(x)$ dihilangkan.</li></ul>
  <h4>Batas Cakupan</h4><p>Eliminasi disjungsi dan MP dirujuk ke Buku 12; pembahasan di sini hanya memakainya dalam rangkaian inferensi berkuantor. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Derivasi ini menjadi pola untuk menyelaraskan instansiasi beberapa premis universal sebelum menerapkan aturan proposisional.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\forall E$ pada premis pertama untuk langsung memperoleh $R(d)$, atau mencampur objek sehingga premis penyangkal tidak berlaku pada disjungsi yang sedang diuji.</p>
  </details>

  <details>
  <summary><h3>C. Subbukti bersyarat dan disjungsi di dalam kuantor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah pemakaian asumsi sementara dan rumus disjungsi yang diperoleh dari instansiasi kuantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami hubungan antara $\to I$, subbukti, dan premis berkuantor tanpa mencampur syarat pelepasan asumsi.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk membuktikan implikasi, asumsi anteseden dibuka lalu dilepas melalui $\to I$.</li><li>Rumus universal dapat diinstansiasi di dalam subbukti.</li><li>Disjungsi hasil instansiasi tetap memerlukan aturan proposisional untuk eliminasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Subbukti bersyarat mencatat asumsi sementara $A$ dan derivasi suatu $B$; $\to I$ menyimpulkan $A\to B$ setelah asumsi yang relevan dilepas. Instansiasi $\forall x\,(S(x)\to(T(x)\lor U(x)))$ pada $a$ memberi $S(a)\to(T(a)\lor U(a))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buka asumsi yang diperlukan untuk sasaran implikasi. Gunakan $\forall E$ hanya pada objek yang ditetapkan, lalu terapkan aturan proposisional di dalam subbukti. Tutup subbukti dengan $\to I$ hanya jika kesimpulan memang mengikuti dari asumsi yang dilepas dan premis yang masih tersedia.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{R}$, dari $\forall x\,(S(x)\to(T(x)\lor U(x)))$, buktikan $S(1)\to(T(1)\lor U(1))$: asumsi $S(1)$, instansiasi universal, MP, lalu $\to I$.</li><li><strong>Latihan 1:</strong> Pada $D=\mathbb{Z}$, tulis subbukti untuk $\forall x\,(V(x)\to W(x))\vdash V(0)\to W(0)$.</li><li><strong>Latihan 2:</strong> Jelaskan aturan proposisional yang diperlukan untuk memperoleh $L(3)\lor M(3)$ dari $\forall x\,(L(x)\lor M(x))$.</li></ul>
  <h4>Batas Cakupan</h4><p>Aturan $\to I$ dan pengelolaan subbukti proposisional dirujuk ke Buku 12. Di sini subbukti hanya menjadi konteks untuk menggabungkan instansiasi kuantor dengan aturan tersebut. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi contoh langsung dengan penalaran bersyarat, khususnya ketika sasaran memuat implikasi atau disjungsi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap asumsi subbukti tetap tersedia setelah $\to I$, atau mengira disjungsi yang muncul dari $\forall E$ otomatis membuktikan salah satu disjung.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa urutan lepas asumsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa kesimpulan gabungan hanya sah jika asumsi sementara dilepas pada tempat dan dengan aturan yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa ketergantungan setiap baris derivasi serta mencegah pemakaian premis yang sudah tidak tersedia.</p>
  <h4>Poin bahasan</h4><ul><li>Bedakan premis tetap dan asumsi subbukti.</li><li>Catat objek yang dipakai oleh setiap instansiasi.</li><li>Pastikan aturan proposisional diterapkan sebelum asumsi terkait dilepas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Asumsi subbukti adalah asumsi sementara yang pemakaiannya dibatasi oleh cakupan subbukti. Pelepasan asumsi bukan penghapusan premis tetap. Aturan $\to I$ hanya membenarkan implikasi yang diturunkan dari asumsi anteseden yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk audit derivasi, tandai setiap asumsi, catat rumus yang bergantung padanya, dan periksa titik penutupan subbukti. Setelah penutupan, jangan gunakan lagi hasil yang bergantung pada asumsi, kecuali hasil itu telah disimpulkan melalui aturan yang sah.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{N}$, dari $\forall x\,(H(x)\to J(x))$, buktikan $H(2)\to J(2)$. Asumsikan $H(2)$, instansiasi memberi $H(2)\to J(2)$, MP memberi $J(2)$, lalu $\to I$ melepas asumsi.</li><li><strong>Latihan 1:</strong> Pada $D=\mathbb{Z}$, audit urutan untuk $\forall x\,(K(x)\to L(x))\vdash K(-1)\to L(-1)$.</li><li><strong>Latihan 2:</strong> Tunjukkan mengapa menggunakan asumsi $M(6)$ setelah menutup subbukti yang dibuka dengan asumsi itu tidak dibenarkan.</li></ul>
  <h4>Batas Cakupan</h4><p>Teknik pengelolaan subbukti proposisional dirujuk ke Buku 12. Pembuktian formal yang lebih luas dan sistematis berada pada rumpun 03. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan cakupan asumsi penting saat aturan kuantor dan proposisional muncul bergantian dalam satu derivasi.</p>
  <h4>Kesalahan umum</h4><p>Melepas asumsi sebelum memperoleh konsekuensi yang diperlukan, atau menggunakan kesimpulan antara seolah-olah tidak bergantung pada asumsi sementara.</p>
  </details>

  <details>
  <summary><h3>E. Latihan integrasi aturan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum keterampilan memilih dan menyusun aturan kuantor serta proposisional untuk argumen campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembaca membuat derivasi ringkas, melacak domain, dan menguji apakah setiap langkah mengikuti premis yang tersedia.</p>
  <h4>Poin bahasan</h4><ul><li>Mulai dari kesimpulan antara yang paling mudah diperoleh.</li><li>Gunakan konstanta objek yang sama saat menggabungkan instansiasi.</li><li>Pisahkan pemeriksaan aturan kuantor dari pemeriksaan aturan proposisional.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Derivasi $\Gamma\vdash C$ menunjukkan bahwa kesimpulan $C$ diperoleh dari himpunan premis $\Gamma$ melalui aturan inferensi. Pada latihan integrasi, baris hasil $\forall E$ atau $\exists I$ dapat menjadi masukan bagi aturan proposisional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar premis dan sasaran; tandai kuantor serta konektor utama; pilih instansiasi yang relevan; terapkan aturan proposisional; lalu tinjau kembali apakah semua konstanta berada dalam domain dan semua asumsi telah ditangani.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{Z}$, dari $\forall x\,(A(x)\to B(x))$ dan $\neg B(7)$ diperoleh $\neg A(7)$: $\forall E$ dengan $x:=7$ menghasilkan $A(7)\to B(7)$, lalu <em>modus tollens</em> (MT) bersama $\neg B(7)$ menurunkan $\neg A(7)$.</li><li><strong>Latihan 1:</strong> Pada $D=\mathbb{N}$, buktikan $\exists x\,N(x)$ dari $\forall x\,(F(x)\to N(x))$ dan $F(3)$.</li><li><strong>Latihan 2:</strong> Pada $D=\mathbb{R}$, tentukan apakah $\forall x\,(G(x)\lor H(x))$ dan $\forall x\,\neg G(x)$ cukup untuk menyimpulkan $\forall x\,H(x)$; jelaskan strategi aturan yang diperlukan.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan mengandaikan penguasaan aturan kuantor yang dirujuk pada Bab 1–4 dan aturan proposisional Buku 12. Penyusunan sistem pembuktian lengkap berada di luar cakupan bab ini. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyatukan instansiasi, generalisasi yang telah dipelajari, serta inferensi proposisional dalam pemeriksaan argumen berkuantor.</p>
  <h4>Kesalahan umum</h4><p>Memilih aturan berdasarkan kemiripan simbol saja, bukan bentuk dan ketergantungan rumus; atau mengabaikan domain saat memakai konstanta.</p>
  </details>

  <details>
  <summary><h3>F. Batas cakupan terhadap Buku 12</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan pembagian materi agar penggunaan aturan proposisional dalam argumen berkuantor tidak mengulang pembahasan Buku 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prasyarat dan batas pembahasan bab ini terhadap aturan proposisional murni.</p>
  <h4>Poin bahasan</h4><ul><li>Buku 12 menjadi rujukan untuk bentuk, syarat, dan praktik aturan proposisional.</li><li>Buku 13 berfokus pada interaksi aturan itu dengan kuantor.</li><li>Kesahihan argumen tetap memerlukan pemeriksaan semua langkah, bukan hanya bentuk akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan proposisional murni di sini mencakup MP, MT, CD, $\to I$, dan $\lor E$. Aturan kuantor yang menjadi fokus Buku 13 ialah $\forall E$, $\forall I$, $\exists E$, dan $\exists I$, termasuk syarat objek dan asumsi yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika derivasi memakai aturan dari kedua kelompok, beri alasan terpisah untuk setiap langkah. Jangan menafsirkan ringkasan bab ini sebagai pengganti pembuktian syarat aturan, terutama syarat eigenvariable pada aturan pengenalan atau eliminasi yang melibatkannya.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{N}$, dari $\forall x\,(U(x)\lor V(x))$ dan $\neg U(8)$, $\forall E$ menghasilkan $U(8)\lor V(8)$, lalu eliminasi disjungsi (silogisme disjungtif dari Buku 12) bersama $\neg U(8)$ menghasilkan $V(8)$.</li><li><strong>Latihan 1:</strong> Pada $D=\mathbb{Z}$, klasifikasikan langkah dalam derivasi dari $\forall x\,(W(x)\to X(x))$ dan $W(0)$ menuju $X(0)$.</li><li><strong>Latihan 2:</strong> Sebutkan aturan proposisional Buku 12 yang diperlukan untuk menurunkan satu disjung dari suatu disjung dan negasi disjung lainnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Aturan proposisional murni MP, MT, CD, $\to I$, dan $\lor E$ dirujuk dari Buku 12; bab ini tidak mengulang pembuktian aturan tersebut. Rujukan utama: Magnus &amp; Zach (2023), Bab 37; Zach et al. (2024), Bagian 2.5.3. Pembahasan aturan kuantor juga selaras dengan Open Logic Project (2026), <em>Natural Deduction: Quantifier Rules</em>.</p>
  <h4>Keterkaitan</h4><p>Buku 12 menyediakan fondasi proposisional, sedangkan Buku 13 mengajarkan penerapannya bersama kuantor, syarat eigenvariable, dan saksi. Pembuktian matematis lanjutan berada pada rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aturan proposisional boleh dipakai tanpa premis yang sesuai, atau mencampur cakupan Buku 13 dengan teori pembuktian lanjutan yang belum dibahas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita berkuantor</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerjemahan soal cerita menjadi argumen berkuantor dan pemeriksaan sahnya langkah inferensi. Fokusnya ialah pemilihan domain, saksi, urutan aturan, dan ambiguitas; bukan pembuktian formal lanjutan atau teori negasi berkuantor.</p>

  <details>
  <summary><h3>A. Membaca pernyataan dan menetapkan domain</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan cakupan kuantor dengan domain yang dinyatakan atau tersirat dalam soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan objek yang dibicarakan, menetapkan domain $D$, lalu menerjemahkan ungkapan “setiap”, “ada”, dan “tidak seorang pun” secara tepat sebelum menarik kesimpulan.</p>
  <h4>Poin bahasan</h4><ul><li>Domain harus mencakup objek yang dirujuk oleh variabel.</li><li>Predikat membedakan sifat objek dari keanggotaan dalam kelompok.</li><li>Kalimat “setiap peneliti yang memakai alat X terdaftar pelatihan Y” membatasi syarat pada peneliti pemakai alat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $D$ sebagai himpunan objek pembicaraan. Misalkan $R(x)$ berarti “$x$ peneliti”, $X(x)$ berarti “$x$ memakai alat X”, dan $T(x)$ berarti “$x$ terdaftar pelatihan Y”. Pernyataan aturan dapat ditulis $\forall x((R(x)\land X(x))\to T(x))$. Domain bukan kesimpulan, melainkan batas penafsiran variabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai kata kuantitas, tetapkan $D$, definisikan predikat, lalu periksa apakah syarat melekat pada seluruh domain atau hanya kelompok tertentu. Untuk memakai aturan pada objek tertentu, gunakan $\forall E$ dengan term yang sesuai. Jangan menghilangkan syarat $R(x)$ ketika menerjemahkan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{\text{peneliti terdaftar}\}$, definisikan $X(x)$ dan $T(x)$. Aturan menjadi $\forall x(X(x)\to T(x))$. Jika $X(a)$, maka $\forall E$ memberi $X(a)\to T(a)$, sehingga diperoleh $T(a)$.</li><li><strong>Latihan 1:</strong> Tetapkan domain dan predikat untuk “setiap peminjam yang terlambat membayar denda”.</li><li><strong>Latihan 2:</strong> Jelaskan perubahan rumus jika domain mencakup semua anggota perpustakaan.</li></ul>
  <h4>Batas Cakupan</h4><p>Negasi berkuantor dibahas di Buku 10, sedangkan aturan proposisional murni di Buku 12. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.1–36.5 dan Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Penerjemahan yang benar menyediakan premis untuk $\forall E$, $\forall I$, $\exists E$, dan $\exists I$ pada subbab berikutnya. Pembuktian formal lanjutan termasuk rumpun 03.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah memakai domain terlalu luas, melupakan syarat “peneliti”, atau membaca “setiap peneliti yang memakai alat” sebagai “setiap peneliti memakai alat”.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun deret inferensi dari aturan verbal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menata penerapan aturan berkuantor agar setiap langkah menggunakan premis yang tersedia dan term yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah aturan verbal menjadi premis universal atau eksistensial, memilih instansiasi yang relevan, dan menyusun rantai inferensi tanpa melompati syarat.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan umum dapat diterapkan pada objek tertentu melalui $\forall E$.</li><li>Kesimpulan eksistensial dapat diperoleh dengan $\exists I$ dari saksi yang telah ditetapkan.</li><li>Urutan langkah harus menjaga keterlacakan setiap klaim.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Substitusi $\varphi[t/x]$ mengganti kemunculan variabel $x$ pada $\varphi$ dengan term tertutup $t$. Aturan $\forall E$ mengizinkan instansiasi universal. Aturan $\exists I$ mengizinkan penggeneralisasian eksistensial dari satu objek yang memenuhi rumus terkait. Simbol $\vdash$ menyatakan derivabilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari premis $\forall x(P(x)\to Q(x))$, gunakan $\forall E$ untuk memperoleh $P(a)\to Q(a)$. Jika juga ada $P(a)$, langkah proposisional memberi $Q(a)$; kemudian $\exists I$ memberi $\exists xQ(x)$. Saksi harus memenuhi rumus yang digeneralisasi, dan term pengganti harus sesuai dengan jenis objek dalam domain.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\mathbb{N}$, misalkan $\forall n(P(n)\to Q(n))$ dan $P(4)$. Dengan $\forall E$ diperoleh $P(4)\to Q(4)$, lalu $Q(4)$ dan, melalui $\exists I$, $\exists nQ(n)$. Jadi premis menghasilkan kesimpulan tersebut.</li><li><strong>Latihan 1:</strong> Dari $\forall x(A(x)\to B(x))$ dan $A(c)$, susun kesimpulan yang sah.</li><li><strong>Latihan 2:</strong> Tentukan premis tambahan yang diperlukan untuk menyimpulkan $\exists xB(x)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Langkah proposisional hanya digunakan sebagai pendukung, bukan dibahas sebagai pokok. Rujukan utama: Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Magnus &amp; Zach (2023), Bab 36.1–36.2 dan Bab 37.</p>
  <h4>Keterkaitan</h4><p>Susunan ini menjadi pola dasar untuk argumen cerita dan audit saksi. Notasi serta aturan yang telah dijelaskan pada Bab 1–4 tidak diulang panjang.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan $\exists xQ(x)$ hanya dari aturan universal tanpa objek yang memenuhi anteseden. Jangan pula memakai term yang tidak merujuk pada domain.</p>
  </details>

  <details>
  <summary><h3>C. Menguji klaim universal dan eksistensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan cara mendukung klaim universal dari cara membantahnya, serta menilai bukti klaim eksistensial melalui saksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah kesimpulan berkuantor mengikuti premis, menggunakan instansiasi untuk kasus tertentu dan contoh penyangkal untuk menunjukkan kegagalan klaim universal.</p>
  <h4>Poin bahasan</h4><ul><li>Satu kasus yang memenuhi syarat tidak membuktikan pernyataan universal.</li><li>Satu objek yang memenuhi predikat cukup sebagai saksi eksistensial.</li><li>Contoh penyangkal harus termasuk domain dan melanggar klaim yang diuji.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Klaim universal berbentuk $\forall xP(x)$, sedangkan klaim eksistensial berbentuk $\exists xP(x)$. Saksi $a$ mendukung klaim eksistensial jika $P(a)$ benar. Contoh penyangkal bagi klaim universal ialah objek $b$ dalam domain dengan $P(b)$ salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa argumen, catat domain dan premis, lalu cari saksi atau objek pelanggar yang sesuai. Dari $P(a)$, $\exists I$ memberi $\exists xP(x)$. Sebaliknya, dari $\exists xP(x)$ tidak boleh langsung memilih objek tertentu dengan sifat tambahan yang tidak dinyatakan. Kebenaran pada semua objek memerlukan dukungan yang mencakup domain.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{2,3,5\}$, misalkan $P(x)$ berarti “$x$ genap”. Karena $P(2)$ benar, $\exists xP(x)$ benar. Namun $3$ menjadi contoh penyangkal bagi $\forall xP(x)$.</li><li><strong>Latihan 1:</strong> Pada $D=\{a,b,c\}$ dengan hanya $Q(b)$ benar, uji $\forall xQ(x)$ dan $\exists xQ(x)$.</li><li><strong>Latihan 2:</strong> Berikan saksi untuk klaim eksistensial pada domain yang ditentukan pengajar.</li></ul>
  <h4>Batas Cakupan</h4><p>Transformasi negasi berkuantor tidak menjadi materi bab ini. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.2, 36.4 dan Bab 37; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Pengujian ini melengkapi penyusunan inferensi pada Subbab B dan membantu mengenali klaim yang terlalu kuat. $\models$ menandai konsekuensi semantik, berbeda dari derivasi $\vdash$.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap beberapa contoh positif sebagai bukti universal. Jangan memakai objek di luar domain sebagai penyangkal, atau mengklaim saksi tanpa memastikan predikatnya benar.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa ambiguitas bahasa alami</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menemukan cakupan dan hubungan syarat yang dapat berubah ketika kalimat sehari-hari diformalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali lebih dari satu pembacaan wajar atas kalimat berkuantor dan meminta konteks yang menentukan pembacaan yang dimaksud sebelum menilai argumennya.</p>
  <h4>Poin bahasan</h4><ul><li>Frasa pembatas dapat melekat pada kelompok berbeda.</li><li>Kata “ada” dapat berarti sedikitnya satu, bukan tepat satu.</li><li>Urutan kuantor dan hubungan predikat tidak boleh ditentukan hanya dari intuisi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambiguitas terjadi apabila satu kalimat mendukung lebih dari satu formalisasi yang berbeda makna. Misalnya, “setiap peneliti memakai suatu ruang” dapat dibaca sebagai $\forall x(R(x)\to\exists yS(x,y))$ atau, dengan pembacaan lain, $\exists y\forall x(R(x)\to S(x,y))$, dengan $S(x,y)$ berarti peneliti $x$ memakai ruang $y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kelompok yang dikuantifikasi, arti kata penghubung, dan urutan ketergantungan objek. Tulis tiap pembacaan sebagai rumus, lalu uji dengan skenario kecil. Jika peneliti berbeda memakai ruang berbeda, rumus pertama dapat benar sementara rumus kedua salah. Klarifikasi redaksi sebelum menarik inferensi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain individu $D=\{a,b,r,s\}$ dengan himpunan peneliti $R=\{a,b\}$ dan ruang $\{r,s\}$, anggap peneliti $a$ memakai ruang $r$ dan peneliti $b$ memakai ruang $s$ (serta tidak ada peneliti memakai ruang lainnya). Rumus $\forall x(R(x)\to\exists yS(x,y))$ benar, tetapi $\exists y\forall x(R(x)\to S(x,y))$ salah. Maka “setiap peneliti memakai suatu ruang” tidak menjamin satu ruang dipakai semua.</li><li><strong>Latihan 1:</strong> Jelaskan dua pembacaan “setiap peminjam memesan buku yang tersedia”.</li><li><strong>Latihan 2:</strong> Tulis ulang kalimat itu agar hanya memiliki satu pembacaan.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini membahas ambiguitas yang memengaruhi penerapan aturan berkuantor, bukan analisis bahasa formal secara umum. Rujukan utama: Zach et al. (2024), Bagian 2.5.3; Magnus &amp; Zach (2023), Bab 37.</p>
  <h4>Keterkaitan</h4><p>Formalisasi yang jelas diperlukan sebelum menerapkan aturan pada Subbab B dan mengaudit saksi pada Subbab E. Pembahasan negasi berkuantor tetap berada di Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar urutan kuantor tanpa alasan, menyamakan “setiap memiliki suatu” dengan “ada satu untuk semua”, atau menyisipkan makna “tepat satu” pada kata “ada”.</p>
  </details>

  <details>
  <summary><h3>E. Audit keabsahan saksi dalam kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa apakah saksi eksistensial benar-benar memenuhi syarat dan apakah penggunaannya dalam kasus mengikuti batas aturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan saksi yang sah dari objek sembarang, serta memeriksa syarat saksi baru dan variabel eigen ketika menerapkan $\exists E$ atau $\forall I$.</p>
  <h4>Poin bahasan</h4><ul><li>Saksi eksistensial harus memenuhi seluruh rumus yang dinyatakan.</li><li>Dalam $\exists E$, nama sementara harus baru dan tidak muncul dalam kesimpulan yang hendak disimpulkan.</li><li>Dalam $\forall I$, objek yang diperiksa tidak boleh memiliki asumsi khusus yang membatasi generalisasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta saksi $a$ mewakili objek yang memenuhi rumus eksistensial, tetapi pada penggunaan $\exists E$ diperlakukan sebagai saksi baru. Variabel eigen ialah nama sementara yang tidak bergantung pada pilihan khusus. Syarat ini mencegah kesimpulan melampaui informasi premis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\exists E$, dari $\exists xP(x)$ buka kasus dengan saksi baru $a$ dan asumsi $P(a)$; simpulkan $\psi$ hanya jika $\psi$ tidak bergantung pada identitas khusus $a$. Untuk $\forall I$, buktikan $P(a)$ bagi objek arbitrer tanpa asumsi khusus tentang $a$, lalu simpulkan $\forall xP(x)$. Rujuk Bab 1–4 untuk bentuk aturan lengkap.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $D=\{\text{peneliti}\}$, diketahui setiap peneliti yang memakai alat X terdaftar pelatihan Y, dan ada peneliti belum terdaftar. Dengan saksi baru $a$, diperoleh $R(a)\land\neg T(a)$. Aturan universal memberi $(R(a)\land X(a))\to T(a)$. Karena $R(a)$ dan $\neg T(a)$, langkah proposisional menghasilkan $\neg X(a)$; maka $\exists x(R(x)\land\neg X(x))$. Saksi tetap memenuhi syarat domain.</li><li><strong>Latihan 1:</strong> Tunjukkan mengapa saksi yang telah ditentukan namanya sebelumnya tidak otomatis memenuhi syarat $\exists E$.</li><li><strong>Latihan 2:</strong> Audit generalisasi dari $P(a)$ jika asumsi kasusnya memuat $Q(a)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Negasi di sini hanya muncul pada predikat, bukan sebagai aturan negasi berkuantor. Rujukan utama: Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Magnus &amp; Zach (2023), Bab 36.4–36.5 dan Bab 37; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Audit ini merangkum pemilihan domain, urutan inferensi, serta pemeriksaan klaim. Syarat eigenvariable menjadi pengaman agar derivasi $\vdash$ sejalan dengan konsekuensi semantik $\models$.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan saksi dengan objek sembarang, membawa nama saksi keluar dari kasus $\exists E$, atau menggeneralisasi dari objek yang memiliki asumsi khusus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus data sensus sekolah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai sensus lima siswa sebagai kasus untuk menerjemahkan data menjadi rumus, menguji klaim berkuantor dengan aturan inferensi, dan membedakan kesimpulan tentang populasi tercatat dari klaim yang lebih luas. Fokusnya bukan negasi berkuantor, aturan proposisional secara umum, atau pembuktian formal lanjutan.</p>
  <details>
  <summary><h3>A. Membaca tabel data populasi terbatas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan domain dan membaca setiap baris sebagai satu objek beserta atribut numeriknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi anggota domain, nilai atribut, dan predikat yang ditentukan oleh ambang terukur.</p>
  <h4>Poin bahasan</h4><ul><li>Populasi tercatat terdiri atas lima siswa.</li><li>Nilai matematika dan persentase kehadiran menjadi dasar klasifikasi.</li><li>Keanggotaan predikat diperiksa dari data, bukan disimpulkan dari baris lain.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambil $D=\{s_1,s_2,s_3,s_4,s_5\}$. Tabel sensus: $s_1:(82,96\%)$, $s_2:(74,91\%)$, $s_3:(90,88\%)$, $s_4:(68,80\%)$, $s_5:(77,95\%)$, dengan pasangan berurutan nilai matematika dan kehadiran. Definisikan $H(x)$ sebagai “nilai matematika sekurang-kurangnya 75” dan $L(x)$ sebagai “kehadiran sekurang-kurangnya 90\%”.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris, bandingkan nilai pertama dengan 75 dan nilai kedua dengan 90\%. Diperoleh $H=\{s_1,s_3,s_5\}$ dan $L=\{s_1,s_2,s_5\}$. Pengecekan satu per satu sah karena $D$ terbatas dan seluruh anggotanya tercantum.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain sensus ini, $H(s_3)$ benar karena $90\geq75$, sedangkan $L(s_3)$ salah karena $88\%<90\%$.</li><li><strong>Latihan 1:</strong> Tentukan nilai kebenaran $H(s_4)$ dan $L(s_4)$.</li><li><strong>Latihan 2:</strong> Nyatakan himpunan siswa dengan kehadiran di bawah 90\%.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menetapkan interpretasi predikat pada domain konkret, bukan teori pengukuran atau generalisasi ke sekolah lain. Rujukan utama: Magnus &amp; Zach (2023), *forall x: Calgary*, Bab 36.3 tentang domain kosong dan Bab 37 tentang pembuktian berkuantor.</p>
  <h4>Keterkaitan</h4><p>Daftar anggota $H$ dan $L$ menjadi dasar penyusunan serta pengujian rumus pada subbab berikutnya. Konvensi aturan inferensi yang dipakai dirujuk pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar urutan atribut, menganggap nilai 74 memenuhi ambang 75, atau menyamakan kehadiran tinggi dengan nilai tinggi. Persentase 90\% memenuhi ambang “sekurang-kurangnya 90\%”.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun pernyataan berkuantor dari data</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerjemahkan dua klaim tentang capaian dan kehadiran menjadi rumus yang maknanya ditentukan oleh domain sensus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan klaim universal dari klaim eksistensial serta membaca implikasi dan konjungsi secara tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Variabel $x$ merujuk anggota $D$.</li><li>Implikasi $H(x)\to L(x)$ menyatakan bahwa capaian nilai memenuhi syarat kehadiran.</li><li>Konjungsi $L(x)\land\neg H(x)$ mencari siswa yang memenuhi satu syarat tetapi tidak syarat lainnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan predikat dan domain pada Subbab A, kalimat “setiap siswa bernilai matematika sekurang-kurangnya 75 memiliki kehadiran sekurang-kurangnya 90\%” ditulis $\forall x\,(H(x)\to L(x))$. Kalimat “ada siswa dengan kehadiran sekurang-kurangnya 90\% tetapi nilai matematika di bawah 75” ditulis $\exists x\,(L(x)\land\neg H(x))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk klaim universal, periksa implikasi pada setiap anggota $D$; implikasi hanya salah saat anteseden benar dan konsekuen salah. Untuk klaim eksistensial, cari sekurang-kurangnya satu anggota yang memenuhi kedua bagian konjungsi. Negasi di sini berada pada predikat, bukan kuantor.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain bilangan $D=\{1,2,3,4\}$, tetapkan $P(x)$ berarti $x$ genap dan $Q(x)$ berarti $x>2$. Rumus $\forall x\,(P(x)\to Q(x))$ salah karena $x=2$ membuat anteseden benar dan konsekuen salah.</li><li><strong>Latihan 1:</strong> Tulis dengan kuantor klaim bahwa semua siswa yang hadir sekurang-kurangnya 90\% mendapat nilai minimal 75.</li><li><strong>Latihan 2:</strong> Uraikan makna $\exists x\,(H(x)\land L(x))$ dalam konteks tabel.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya penerjemahan dan pembacaan rumus, bukan aturan negasi berkuantor. Rujukan utama: Zach et al. (2024), *Sets, Logic, Computation*, Bagian 2.5.3, *Quantifier Rules*; Magnus &amp; Zach (2023), Bab 36.1–36.2.</p>
  <h4>Keterkaitan</h4><p>Makna rumus menentukan apa yang harus diuji sebelum menerapkan $\forall E$ atau $\exists I$. Bentuk aturan tersebut telah diperkenalkan pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca $\forall x\,(H(x)\to L(x))$ sebagai “semua siswa memenuhi $H$ dan $L$”. Jangan mengganti konjungsi pada klaim eksistensial dengan implikasi; sasaran klaimnya adalah saksi yang memenuhi dua syarat sekaligus.</p>
  </details>
  <details>
  <summary><h3>C. Menilai klaim dengan bukti atau penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji klaim pada tabel secara eksak dan menunjukkan peran contoh penyangkal serta saksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan dua klaim berkuantor pada domain terbatas dengan memeriksa baris yang relevan.</p>
  <h4>Poin bahasan</h4><ul><li>Klaim universal gugur oleh satu anggota yang membuat implikasi salah.</li><li>Klaim eksistensial benar jika ditemukan saksi yang memenuhi seluruh syarat.</li><li>Pemeriksaan menyeluruh dimungkinkan karena sensus memuat semua anggota domain yang dinyatakan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Contoh penyangkal bagi $\forall x\,(H(x)\to L(x))$ adalah anggota dengan $H$ benar dan $L$ salah. Saksi bagi $\exists x\,(L(x)\land\neg H(x))$ adalah anggota dengan $L$ benar dan $H$ salah. Notasi saksi $a$ merujuk suatu objek domain, bukan nama kelas data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari Subbab A, $s_3$ memiliki $H(s_3)$ benar dan $L(s_3)$ salah. Maka implikasi pada $s_3$ salah, sehingga $\forall x\,(H(x)\to L(x))$ salah dalam $D$. Sebaliknya, $s_2$ memenuhi $L(s_2)$ dan $\neg H(s_2)$, sehingga $\exists x\,(L(x)\land\neg H(x))$ benar dengan saksi $s_2$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain $D=\{2,3,4\}$, tetapkan $P(x)$ berarti $x$ genap dan $Q(x)$ berarti $x>2$. Klaim $\forall x\,(P(x)\to Q(x))$ salah oleh $x=2$; klaim $\exists x\,(P(x)\land Q(x))$ benar dengan saksi $x=4$.</li><li><strong>Latihan 1:</strong> Tunjukkan baris yang menyangkal atau mendukung $\forall x\,(L(x)\to H(x))$.</li><li><strong>Latihan 2:</strong> Apakah ada saksi untuk $\exists x\,(H(x)\land\neg L(x))$? Jelaskan dari tabel.</li></ul>
  <h4>Batas Cakupan</h4><p>Hasil berlaku tepat pada $D$ dan tabel yang diberikan; tidak mengklaim hubungan sebab-akibat. Rujukan utama: Open Logic Project (2026), *Natural Deduction: Quantifier Rules*, aturan $\forall\text{Elim}$ dan $\exists\text{Intro}$; Kapiʻolani CC (2024), Bagian 5.3.</p>
  <h4>Keterkaitan</h4><p>Contoh penyangkal menguji klaim universal, sedangkan saksi mendukung klaim eksistensial. Penerapan formal aturan yang sama dijelaskan pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut $s_2$ penyangkal bagi klaim universal pertama: pada $s_2$, anteseden $H(s_2)$ salah sehingga implikasi benar. Penyangkal yang tepat ialah $s_3$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan hasil dan keterbatasan sampel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kesimpulan eksak tentang sensus terbatas dari klaim yang tidak didukung mengenai populasi di luar domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan hasil uji klaim beserta batas inferensi yang ditetapkan oleh cakupan data.</p>
  <h4>Poin bahasan</h4><ul><li>Sensus lengkap memungkinkan pemeriksaan semua anggota domain yang didefinisikan.</li><li>Satu penyangkal cukup menggugurkan klaim universal.</li><li>Data lima siswa tidak otomatis mewakili siswa lain, angkatan lain, atau sekolah lain.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Domain $D$ adalah lima siswa yang tercatat, bukan seluruh kemungkinan siswa. Dalam interpretasi data ini, $\models_D$ dapat dibaca sebagai “benar pada struktur dengan domain $D$ dan interpretasi predikat dari tabel”. Ini berbeda dari klaim tentang domain yang lebih luas atau dari derivasi sintaktis $\vdash$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesimpulan yang tepat ialah $\not\models_D\forall x\,(H(x)\to L(x))$ karena $s_3$ menjadi penyangkal, dan $\models_D\exists x\,(L(x)\land\neg H(x))$ karena $s_2$ menjadi saksi. Laporkan ambang, unit, sumber pencatatan, dan siapa yang termasuk domain. Jangan mengubah temuan deskriptif menjadi prediksi tanpa premis tambahan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain minggu tercatat $D=\{m_1,m_2,m_3\}$, misalkan $P(x)$ berarti jumlah kunjungan perpustakaan sekurang-kurangnya 2 dan $Q(x)$ berarti tugas dikumpulkan tepat waktu. Data $(2,\text{ya}),(1,\text{ya}),(3,\text{tidak})$ memberi penyangkal $m_3$ bagi $\forall x\,(P(x)\to Q(x))$.</li><li><strong>Latihan 1:</strong> Tulis kesimpulan tentang dua klaim sensus dengan menyebut batas $D$.</li><li><strong>Latihan 2:</strong> Sebutkan informasi yang dibutuhkan sebelum mengekstrapolasi hasil ke sekolah lain.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini bukan pembahasan teknik sampling atau inferensi statistik. Rujukan utama: Magnus &amp; Zach (2023), Bab 36.3 dan Bab 37; Kapiʻolani CC (2024), Bagian 5.3, *Proofs of Quantified Statements*.</p>
  <h4>Keterkaitan</h4><p>Pemisahan antara kebenaran semantik dan keterderivasian formal mengantar pembaca ke pembuktian rumpun 03. Aturan kuantor tetap mengikuti pengantar pada Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut lima siswa ini sampel acak jika cara pemilihannya tidak dinyatakan. Jangan menyimpulkan bahwa kehadiran menyebabkan nilai tertentu hanya dari kecocokan atau ketidakcocokan dua atribut.</p>
  </details>
  <details>
  <summary><h3>E. Transisi menuju pembuktian formal rumpun 03</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan pemeriksaan data konkret dengan disiplin pembuktian formal tanpa mengambil alih cakupan rumpun pembuktian matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bagaimana hasil pengamatan terbatas menjadi contoh penggunaan aturan kuantor, serta kapan syarat aturan harus diperiksa.</p>
  <h4>Poin bahasan</h4><ul><li>Dari premis universal, $\forall E$ mengizinkan instansiasi pada objek yang ditentukan.</li><li>Untuk $\forall I$, objek yang dipilih tidak boleh bergantung pada asumsi khusus yang membatasinya.</li><li>Untuk $\exists E$, saksi diperkenalkan sebagai konstanta baru dan tidak boleh bocor ke kesimpulan luar.</li><li>Urutan aturan memengaruhi apakah suatu langkah sah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Substitusi $\varphi[t/x]$ mengganti kemunculan variabel bebas $x$ dengan term tertutup $t$ yang sesuai. *Eigenvariable* ialah nama sementara yang tunduk pada syarat kebaruan dan pembatasan asumsi pada $\forall I$ atau $\exists E$. Syarat ini mencegah kesimpulan bergantung pada pilihan objek yang tidak umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tabel, instansiasi universal untuk siswa tertentu dapat memeriksa $\varphi[s_3/x]$, dan saksi eksistensial dapat ditunjukkan oleh $s_2$. Dalam pembuktian umum, pastikan term tertutup cocok dengan domain; untuk generalisasi universal, objek arbitrer tidak boleh bergantung pada asumsi khusus; untuk eliminasi eksistensial, gunakan saksi baru, lalu lepaskan asumsi saksi sebelum menyimpulkan hasil. Rujuk bentuk rinci aturan pada Bab 1–4.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada domain bilangan $D=\{1,2,3\}$ dengan $P(x)$ berarti $x\leq3$, premis $\forall x\,P(x)$ mengizinkan $\forall E$ untuk memperoleh $P(2)$.</li><li><strong>Latihan 1:</strong> Jelaskan mengapa satu baris tabel tidak cukup untuk membuktikan klaim universal pada domain yang tidak diketahui lengkap.</li><li><strong>Latihan 2:</strong> Dalam eliminasi eksistensial, sebutkan dua syarat yang harus dipenuhi konstanta saksi baru.</li></ul>
  <h4>Batas Cakupan</h4><p>Rumpun ini memperkenalkan aturan dan batas sahnya, bukan menyajikan teori pembuktian formal lanjutan. Rujukan utama: Open Logic Project (2026), *Natural Deduction: Quantifier Rules*; Magnus &amp; Zach (2023), Bab 36.4–36.5 dan Bab 37; Zach et al. (2024), Bagian 2.5.3.</p>
  <h4>Keterkaitan</h4><p>Rumpun 03 mengembangkan pembuktian matematis formal. Bekal bab ini ialah membedakan saksi dari objek arbitrer, memeriksa urutan aturan, dan membatasi kesimpulan pada premis yang tersedia.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggeneralisasi dari objek yang dipilih dengan asumsi khusus. Jangan memakai konstanta yang sudah muncul dalam kesimpulan luar sebagai saksi baru $\exists E$. Jangan menyamakan keberhasilan satu instansiasi dengan bukti universal.</p>
  </details>
</details>


<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan primer berikut menjadi dasar definisi formal, syarat <em>eigenvariable</em>, contoh pembuktian, dan latihan dalam Buku 13.</p>
<ul>
<li>Kapiʻolani Community College. (2024). <em>Discrete Math for Computer Science</em>, Bagian 5.3 (<em>Proofs of Quantified Statements</em>). <a href="https://icsatkcc.github.io/Discrete-Math-for-Computer-Science/section5_3-proofs-quantifiers.html">https://icsatkcc.github.io/Discrete-Math-for-Computer-Science/section5_3-proofs-quantifiers.html</a></li>
<li>Magnus, P. D., &amp; Zach, R. (2023). <em>forall x: Calgary</em>, Bab 36 (<em>Basic rules for FOL</em>, 36.1–36.6) dan Bab 37 (<em>Proofs with quantifiers</em>). Open Logic Project. <a href="https://forallx.openlogicproject.org/html/Ch36.html">https://forallx.openlogicproject.org/html/Ch36.html</a></li>
<li>Open Logic Project. (2026). <em>Natural Deduction: Quantifier Rules</em> (ed. rev. 2026-11-16). <a href="https://builds.openlogicproject.org/content/first-order-logic/natural-deduction/quantifier-rules.pdf">https://builds.openlogicproject.org/content/first-order-logic/natural-deduction/quantifier-rules.pdf</a></li>
<li>Zach, R., et al. (2024). <em>Sets, Logic, Computation</em>, Bagian 2.5.3 (<em>Quantifier Rules</em>). Humanities LibreTexts. <a href="https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Sets_Logic_Computation_(Zach)/02%3A_II-_First-order_Logic/2.05%3A_Natural_Deduction/2.5.03%3A_Quantifier_Rules">https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Sets_Logic_Computation_(Zach)/02%3A_II-_First-order_Logic/2.05%3A_Natural_Deduction/2.5.03%3A_Quantifier_Rules</a></li>
</ul>
</details>

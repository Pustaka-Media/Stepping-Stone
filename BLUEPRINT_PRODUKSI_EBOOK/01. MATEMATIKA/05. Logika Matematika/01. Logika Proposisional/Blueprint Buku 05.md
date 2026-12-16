<h1>Tabel Kebenaran dan Keterpenuhan</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> tabel kebenaran lengkap dan parsial, tautologi, kontradiksi, kontinjensi, keterpenuhan, konsistensi himpunan rumus, ekuivalensi semantik lewat tabel, implikasi logis lewat tabel, validitas argumen lewat tabel, serta algoritme enumerasi tabel kebenaran. Definisi proposisi dasar dibahas pada Buku 02, perangkai dasar pada Buku 03 dan Buku 04, hukum aljabar ekuivalensi pada Buku 06, bentuk normal serta fungsi Boolean pada Buku 07, dan penilaian argumen lanjutan pada Buku 32.</p>

<details>
<summary><h2>Bab 1: Kegunaan tabel kebenaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan fungsi tabel kebenaran sebagai cara sistematis untuk memeriksa seluruh penetapan nilai atom dan menentukan nilai rumus pada setiap penetapan. Bab ini menjadi landasan teknis bagi pengujian tautologi, kontradiksi, keterpenuhan, ekuivalensi semantik, implikasi logis, dan validitas argumen pada bab-bab berikutnya, tanpa membahas hukum aljabar atau bentuk normal.</p>
  <details>
  <summary><h3>A. Memeriksa semua kemungkinan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan tabel sebagai pemeriksaan menyeluruh atas penetapan nilai atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penulis menjelaskan bahwa satu baris tabel mewakili satu penetapan nilai bagi semua atom yang relevan, sedangkan kolom akhir menunjukkan nilai rumus pada penetapan itu. Dengan demikian, kesimpulan tidak bergantung pada pilihan satu contoh saja.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap atom memperoleh tepat satu nilai, yaitu $B$ atau $S$.</li><li>Baris berbeda mewakili penetapan yang berbeda; seluruh baris bersama-sama menutup semua kemungkinan.</li><li>Kolom antara dapat dipakai untuk memperlihatkan tahapan evaluasi, bukan sebagai hasil akhir.</li><li>Nilai pada kolom akhir dibaca per baris, lalu pola seluruh kolom dipakai untuk klasifikasi semantik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi $v$ menetapkan nilai kepada setiap atom. Untuk rumus yang atom-atomnya $p$ dan $q$, sebuah baris dapat mencatat pasangan $v(p),v(q)$. Kolom rumus mencatat nilai hasil evaluasi berdasarkan baris itu. Pembaca dapat merujuk definisi perangkai pada Buku 03–04; subbab ini tidak mengulang tabel dasar perangkai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan himpunan atom, daftarkan semua penetapan, lalu evaluasi rumus pada setiap baris. Contoh periksa rumus $p\lor q$: untuk baris $(B,B)$, $(B,S)$, $(S,B)$, dan $(S,S)$, nilai kolom akhirnya berturut-turut $B,B,B,S$. Keempat baris mencakup semua penetapan bagi dua atom; hasil ini memastikan bahwa tidak ada kasus yang terlewat.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $p\lor q$, mulai dengan empat pasangan nilai, yakni $(B,B)$, $(B,S)$, $(S,B)$, $(S,S)$. Evaluasi kolom akhir menghasilkan $B,B,B,S$. Hasil eksplisit: rumus bernilai $B$ pada tiga penetapan dan $S$ pada satu penetapan.</li><li><strong>Latihan 1:</strong> Daftarkan semua pasangan nilai untuk atom $r$ dan $s$ tanpa mengevaluasi rumus.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa hanya memeriksa satu baris tidak cukup untuk menyimpulkan pola nilai sebuah rumus.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah kelengkapan pemeriksaan, bukan pembuktian dengan manipulasi hukum ekuivalensi. Rujukan utama: Levin (2024), <em>Discrete Mathematics: An Open Introduction</em>, edisi ke-3, §3.1, “Propositional Logic”; Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.13 tentang valuasi dan Teorema 1.15 tentang Local Determination.</p>
  <h4>Keterkaitan</h4><p>Gagasan bahwa nilai rumus ditentukan oleh nilai atomnya menjadi dasar penyusunan tabel lengkap. Buku ini memakai dasar tersebut untuk bergerak dari pemeriksaan baris ke klasifikasi semantik, sedangkan definisi proposisi dan nilai kebenaran dasar tetap berada di Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dicegah ialah menganggap contoh baris tertentu mewakili semua kemungkinan, atau mencampur nilai atom dengan nilai rumus. Penulis perlu meminta pembaca membedakan kolom penetapan atom dari kolom hasil evaluasi serta memeriksa bahwa tiap penetapan muncul tepat satu kali.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan cara menghitung banyaknya baris sebelum tabel disusun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ukuran tabel dari banyak atom berbeda yang muncul dalam rumus. Perhitungan ini berfungsi sebagai pemeriksaan awal: tabel yang jumlah barisnya salah tidak dapat menjamin bahwa seluruh valuasi sudah diuji.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap atom memiliki dua pilihan nilai, $B$ atau $S$.</li><li>Pilihan untuk atom berbeda membentuk kombinasi yang seluruhnya harus tercatat.</li><li>Untuk $n$ atom berbeda, jumlah valuasi ialah $2^n$.</li><li>Atom yang berulang dalam rumus tetap dihitung satu kali sebagai atom berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan atom berbeda yang relevan berjumlah $n$. Banyak penetapan nilai bersama untuk semua atom tersebut adalah $2^n$. Angka ini menghitung baris valuasi, bukan kolom rumus. Tabel boleh menambahkan kolom bantu tanpa mengubah jumlah baris yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh terhitung: untuk tiga atom $r,s,t$, hitung $2^3=8$. Susun semua pola sebagai berikut: mulai dengan $r=B$ untuk empat baris dan $r=S$ untuk empat baris; pada setiap kelompok, $s$ berganti setelah dua baris; $t$ berganti pada setiap baris. Urutannya menghasilkan $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$, dengan urutan komponen $r,s,t$. Hasil eksplisit: delapan baris, tanpa pola yang berulang atau tertinggal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $r,s,t$, rumus $2^3$ memberi $8$ baris. Pola yang didaftarkan ialah $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$. Jadi tabel penetapan lengkap mempunyai tepat delapan baris.</li><li><strong>Latihan 1:</strong> Hitung jumlah baris untuk lima atom berbeda.</li><li><strong>Latihan 2:</strong> Tentukan jumlah baris jika sebuah rumus memuat $p$ berulang kali bersama $q$ dan $r$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada ukuran tabel, bukan pada efisiensi penyederhanaan evaluasi. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 11, “Complete truth tables”, untuk penyusunan tabel lengkap; Levin (2024), edisi ke-3, §3.1, “Propositional Logic”, untuk valuasi proposisional.</p>
  <h4>Keterkaitan</h4><p>Rumus $2^n$ memberi pemeriksaan mekanis sebelum kolom rumus dihitung. Untuk rumus satu dan dua atom, jumlah barisnya masing-masing $2$ dan $4$; ukuran ini digunakan pada contoh berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung kemunculan atom sebagai atom berbeda: rumus yang memuat $p$ beberapa kali tetap hanya memiliki satu pilihan nilai untuk $p$ pada tiap baris. Kesalahan lain ialah menulis pola nilai bergantian tanpa memeriksa bahwa daftar akhirnya berjumlah $2^n$.</p>
  </details>
  <details>
  <summary><h3>C. Contoh satu atom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperagakan evaluasi lengkap rumus satu atom melalui dua baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengikuti alur dari penetapan nilai atom, penghitungan subrumus, hingga nilai rumus utuh. Contoh menekankan pentingnya kolom antara agar sumber nilai pada kolom akhir dapat diperiksa.</p>
  <h4>Poin bahasan</h4><ul><li>Satu atom menghasilkan dua valuasi.</li><li>Atom yang sama di dalam beberapa bagian rumus menerima nilai yang sama pada baris yang sama.</li><li>Kolom subrumus membuat tahapan evaluasi dapat diaudit.</li><li>Kesamaan nilai akhir pada semua baris dapat dikenali tanpa mengubah rumus secara aljabar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $v(p)\in\{B,S\}$. Urutan kolom yang dipakai ialah $p$, $p\to p$, lalu $\neg(p\to p)$. Notasi dan tabel nilai dasar perangkai mengacu pada Buku 03–04; di sini perhatian terletak pada pencatatan konsisten atas kedua valuasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh terhitung memakai rumus wajib $\neg(p\to p)$. Untuk baris pertama, tetapkan $v(p)=B$: kolom $p\to p$ bernilai $B$, sehingga kolom akhir bernilai $S$. Untuk baris kedua, tetapkan $v(p)=S$: kolom $p\to p$ juga bernilai $B$, sehingga kolom akhir bernilai $S$. Tabel ringkas: $(p,p\to p,\neg(p\to p))=(B,B,S)$ dan $(S,B,S)$. Hasil eksplisit: kolom akhir bernilai $S$ pada kedua valuasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\neg(p\to p)$, valuasi $v(p)=B$ memberi $(B,B,S)$ pada kolom $p$, $p\to p$, dan rumus utuh. Valuasi $v(p)=S$ memberi $(S,B,S)$. Hasil akhirnya selalu $S$.</li><li><strong>Latihan 1:</strong> Tuliskan urutan kolom yang diperlukan untuk mengevaluasi rumus satu atom yang ditetapkan pengajar.</li><li><strong>Latihan 2:</strong> Jelaskan fungsi kolom $p\to p$ dalam pemeriksaan contoh ini.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh ini menunjukkan evaluasi tabel, bukan pembuktian menggunakan hukum ekuivalensi. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 11, “Complete truth tables”, dan Bab 12, “Semantic concepts”, §§12.1–12.6; Open Logic Project (2026), Definisi 1.13 tentang valuasi dan Teorema 1.15 tentang Local Determination.</p>
  <h4>Keterkaitan</h4><p>Dua baris pada contoh menjadi model paling kecil untuk prosedur umum. Pola yang sama diperluas pada dua atom di Subbab D, lalu menjadi latihan terarah di Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Jangan memberi nilai berbeda kepada dua kemunculan $p$ pada baris yang sama. Jangan pula membaca nilai subrumus sebagai nilai rumus utuh sebelum semua tahap evaluasi selesai.</p>
  </details>
  <details>
  <summary><h3>D. Contoh dua atom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperluas contoh menjadi empat valuasi dan menampilkan kolom antara secara teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun tabel lengkap untuk rumus dengan dua atom serta menjelaskan bagaimana satu baris menjadi saksi bahwa rumus bernilai benar. Contoh ini juga memperlihatkan bahwa sebagian besar baris dapat bernilai salah tanpa meniadakan keterpenuhan.</p>
  <h4>Poin bahasan</h4><ul><li>Urutan valuasi ditetapkan sebelum evaluasi agar tidak ada baris yang terlewat.</li><li>Kolom $p\lor q$ dan $\neg p$ menjadi kolom antara menuju kolom akhir.</li><li>Model rumus adalah valuasi yang membuat kolom akhir bernilai $B$.</li><li>Kolom akhir yang memuat nilai $B$ dan $S$ menunjukkan perilaku yang tidak seragam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kolom $p,q,p\lor q,\neg p,(p\lor q)\land\neg p$. Pasangan pertama dalam setiap baris adalah nilai $v(p),v(q)$. Perangkai mengikuti notasi yang telah dipelajari pada Buku 03–04; tabel ini menerapkannya tanpa mengulang definisi lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh terhitung memakai $(p\lor q)\land\neg p$. Untuk $(B,B)$, kolom komponennya $B,S$ dan hasil akhir $S$. Untuk $(B,S)$, komponennya $B,S$ dan hasil akhir $S$. Untuk $(S,B)$, komponennya $B,B$ dan hasil akhir $B$. Untuk $(S,S)$, komponennya $S,B$ dan hasil akhir $S$. Jadi baris akhir tabel, dalam urutan tersebut, ialah $S,S,B,S$. Hasil eksplisit: valuasi $v(p)=S$ dan $v(q)=B$ merupakan model.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $(p\lor q)\land\neg p$, urutan empat pasangan ialah $(B,B),(B,S),(S,B),(S,S)$. Nilai kolom antara $(p\lor q,\neg p)$ berturut-turut $(B,S),(B,S),(B,B),(S,B)$; nilai akhir berturut-turut $S,S,B,S$. Model yang ditemukan ialah $(S,B)$.</li><li><strong>Latihan 1:</strong> Tandai baris yang menjadi model dari tabel di atas.</li><li><strong>Latihan 2:</strong> Verifikasi bahwa setiap pasangan nilai untuk $p$ dan $q$ tercantum tepat satu kali.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada tabel lengkap dan pembacaan model dari kolom akhir; klasifikasi formal dikembangkan kemudian. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 11 dan Bab 12, §§12.1–12.6; Stanford Online High School (2025), bagian 9, “More on Truth Tables”.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menghubungkan enumerasi pada Subbab B dengan keterpenuhan yang menjadi pokok buku. Pengertian formal keterpenuhan dan tautologi dirujuk secara lebih terarah pada bagian semantik berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah membalik urutan kolom antara, memakai nilai $p$ yang berbeda pada satu baris, atau menyatakan rumus tidak terpenuhi hanya karena beberapa baris bernilai $S$. Keterpenuhan cukup ditunjukkan oleh satu model.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengisi tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan pembaca untuk menyelesaikan tabel lengkap secara mandiri dengan kolom yang telah direncanakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca berlatih mengisi nilai subrumus sesuai urutan evaluasi, lalu memeriksa hasil akhir dengan membandingkan seluruh baris. Penekanan ada pada prosedur yang dapat diulang, bukan pada tebakan pola dari beberapa baris.</p>
  <h4>Poin bahasan</h4><ul><li>Susun valuasi sebelum menghitung kolom rumus.</li><li>Uraikan rumus menjadi subrumus yang diperlukan.</li><li>Isi kolom secara konsisten dari bagian yang lebih sederhana ke rumus utuh.</li><li>Periksa jumlah dan urutan baris setelah perhitungan selesai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua atom, tabel lengkap memiliki empat valuasi. Rumus yang digunakan ialah $(p\leftrightarrow q)\to p$. Kolom yang disarankan adalah $p,q,p\leftrightarrow q,(p\leftrightarrow q)\to p$. Nilai $B$ dan $S$ berlaku pada setiap kolom menurut evaluasi perangkai yang telah dipelajari sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh terhitung: gunakan urutan baris $(B,B),(B,S),(S,B),(S,S)$. Nilai $p\leftrightarrow q$ berturut-turut $B,S,S,B$. Evaluasi implikasi pada kolom akhir memberi $B,B,B,S$: tiga baris pertama berujung pada $p=B$ atau memiliki anteseden $S$, sedangkan baris terakhir memiliki anteseden $B$ dan konsekuen $S$. Hasil eksplisit: kolom akhir ialah $B,B,B,S$, sehingga baris $(S,S)$ adalah satu-satunya baris bernilai $S$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(p\leftrightarrow q)\to p$, isi pasangan nilai dalam urutan yang ditetapkan. Kolom $p\leftrightarrow q$ ialah $B,S,S,B$; kolom akhir ialah $B,B,B,S$. Hasil akhir tabel lengkap: tiga nilai $B$ dan satu nilai $S$.</li><li><strong>Latihan 1:</strong> Salin tabel contoh dengan kolom antara dan jelaskan perhitungan pada setiap baris.</li><li><strong>Latihan 2:</strong> Tukar urutan baris, lalu pastikan himpunan nilai kolom akhir tetap sama setelah baris dicocokkan dengan valuasinya.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan ini menilai keterampilan tabel lengkap, bukan tabel singkat atau penyederhanaan aljabar. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 11, Bab 12 §§12.1–12.6, Bab 14, “Shortcuts”, dan Bab 15, “Partial truth tables”; Open Logic Project (2026), Definisi 1.18 tentang keterpenuhan dan tautologi.</p>
  <h4>Keterkaitan</h4><p>Pengisian yang benar menjadi prasyarat untuk memakai tabel dalam menguji tautologi, kontradiksi, konsistensi, ekuivalensi semantik, implikasi logis, dan validitas argumen. Latihan tabel singkat dibedakan dari prosedur lengkap dan dibahas pada bagian yang sesuai.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung kolom akhir sebelum kolom subrumus tersedia. Periksa juga apakah baris terakhir sudah terisi dan apakah nilai $p$ pada kolom akhir benar-benar berasal dari baris yang sama, bukan dari baris tetangganya.</p>
  </details>
  <details>
  <summary><h3>F. Batas enumerasi manual</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa tabel lengkap tetap sistematis, tetapi ukurannya tumbuh cepat ketika atom bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai kapan tabel lengkap mudah diperiksa secara manual dan kapan banyaknya baris meningkatkan risiko kekeliruan. Pembahasan membedakan keterbatasan praktis manusia dari kelengkapan metode itu sendiri.</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah baris bertumbuh eksponensial menurut banyak atom berbeda.</li><li>Penambahan satu atom menggandakan jumlah baris.</li><li>Kesalahan pencatatan dan aritmetika lebih mungkin terjadi pada tabel besar.</li><li>Strategi singkat dapat mengurangi pekerjaan, tetapi tidak mengubah nilai semantik yang harus diperiksa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n$ atom, tabel lengkap memerlukan $2^n$ baris. Istilah enumerasi manual di sini berarti mendaftarkan dan mengevaluasi valuasi satu per satu. Batas praktisnya bergantung pada tata letak dan tujuan pemeriksaan, bukan pada perubahan definisi valuasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh terhitung: dengan sepuluh atom berbeda, banyak baris ialah $2^{10}=1.024$. Jika jumlahnya menjadi sebelas, kebutuhan berubah menjadi $2^{11}=2.048$, tepat dua kali lipat. Untuk dua puluh atom, $2^{20}=1.048.576$ baris. Hasil eksplisit: enumerasi manual berskala besar memerlukan upaya pencatatan yang tidak sebanding dengan tabel kecil, meskipun rumus jumlah baris tetap berlaku.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Hitung $2^{10}=1.024$, lalu gandakan untuk sebelas atom sehingga diperoleh $2.048$. Untuk dua puluh atom, $2^{20}=1.048.576$. Kesimpulan: penambahan satu atom selalu menggandakan baris; tabel dua puluh atom memuat lebih dari satu juta baris.</li><li><strong>Latihan 1:</strong> Hitung banyak baris untuk dua belas atom dan bandingkan dengan sebelas atom.</li><li><strong>Latihan 2:</strong> Sebutkan dua pemeriksaan sederhana yang dapat menemukan baris terlewat dalam tabel manual.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menilai skala kerja enumerasi, bukan mengajarkan algoritma komputasi atau teknik pembuktian alternatif. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 14, “Shortcuts”, dan Bab 15, “Partial truth tables”; Levin (2024), edisi ke-3, §3.1, “Propositional Logic”.</p>
  <h4>Keterkaitan</h4><p>Bab-bab berikutnya memperkenalkan pemakaian tabel parsial dan prosedur yang lebih terarah untuk pertanyaan semantik tertentu. Hasil tabel lengkap tetap menjadi standar pembanding ketika semua valuasi memang perlu diperiksa.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa metode tabel tidak sah hanya karena tabelnya besar; yang terbatas ialah kemudahan pengerjaan manual. Sebaliknya, jangan menganggap tabel singkat otomatis setara dengan tabel lengkap tanpa alasan yang menjamin bahwa bagian yang tidak ditulis tidak mengubah kesimpulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Tabel satu dan dua atom</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan cara menyusun dan membaca tabel kebenaran untuk rumus dengan satu atau dua atom proposisional. Fokusnya adalah kelengkapan baris, urutan valuasi, kolom antara, dan pemeriksaan hasil evaluasi; penerapan tabel untuk keterpenuhan, ekuivalensi semantik, implikasi logis, dan validitas argumen dibahas pada bab berikutnya.</p>
  <details>
  <summary><h3>A. Dua baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa satu atom memiliki tepat dua valuasi dan cara mengisi kolom evaluasi berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan kedua kemungkinan nilai satu atom secara lengkap, lalu memakai kolom antara agar evaluasi rumus dapat diperiksa langkah demi langkah.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk atom $p$, setiap baris menetapkan satu nilai dari $\{B,S\}$.</li><li>Dengan satu atom, jumlah baris adalah $2^1=2$.</li><li>Kolom rumus kompleks diisi berdasarkan nilai kolom bagian yang lebih sederhana.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi menetapkan nilai kebenaran bagi atom. Notasi $v(p)=B$ menyatakan bahwa $p$ bernilai benar, sedangkan $v(p)=S$ menyatakan bahwa $p$ bernilai salah. Kolom perantara mencatat hasil penerapan perangkai pada bagian rumus sebelum nilai rumus utuh ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan $B$ dan $S$ masing-masing satu kali. Evaluasi bagian terdalam terlebih dahulu, lalu isi kolom rumus utuh. Contoh berikut memeriksa kesetaraan nilai antara negasi ganda dan atom pada setiap valuasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi $\neg\neg p\leftrightarrow p$. Untuk $v(p)=B$, diperoleh $\neg p=S$, $\neg\neg p=B$, sehingga $B\leftrightarrow B=B$. Untuk $v(p)=S$, diperoleh $\neg p=B$, $\neg\neg p=S$, sehingga $S\leftrightarrow S=B$. Hasil akhirnya: rumus bernilai $B$ pada kedua baris.<table><tr><th>$p$</th><th>$\neg p$</th><th>$\neg\neg p$</th><th>$\neg\neg p\leftrightarrow p$</th></tr><tr><td>$B$</td><td>$S$</td><td>$B$</td><td>$B$</td></tr><tr><td>$S$</td><td>$B$</td><td>$S$</td><td>$B$</td></tr></table></li><li><strong>Latihan 1:</strong> Buat dua baris untuk atom $r$ dan isi kolom $\neg r$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu atom tidak menghasilkan valuasi ketiga selain $B$ dan $S$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan konsep nilai kebenaran dasar tanpa mengulang definisi perangkai. Rujukan utama: Levin (2024), <em>Discrete Mathematics: An Open Introduction</em>, edisi ke-3, bagian 3.1, “Propositional Logic”; Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.13 tentang valuasi.</p>
  <h4>Keterkaitan</h4><p>Susunan dua baris menjadi pola dasar bagi tabel dua atom pada Subbab B. Teorema 1.15, “Local Determination”, dalam Open Logic Project (2026) mendukung evaluasi rumus melalui nilai bagian-bagiannya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis satu baris saja karena atom memiliki dua kemungkinan nilai. Jangan mengisi kolom akhir sebelum kolom bagian yang diperlukan ditentukan, dan bedakan nilai atom dari nilai negasinya.</p>
  </details>
  <details>
  <summary><h3>B. Empat baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun semua pasangan valuasi untuk dua atom dan menggunakannya dalam tabel lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan empat baris yang mewakili semua cara menetapkan nilai kepada dua atom, serta mengisi kolom rumus majemuk tanpa melewatkan pasangan nilai.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap atom memiliki dua kemungkinan nilai.</li><li>Jumlah pasangan valuasi untuk $p$ dan $q$ adalah $2^2=4$.</li><li>Setiap baris harus memuat satu pasangan berbeda dari baris lainnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pasangan pada kolom atom ditulis sebagai nilai $p$ diikuti nilai $q$. Tabel lengkap mencantumkan setiap pasangan tepat satu kali. Kolom antara memperlihatkan hasil perangkai pada subrumus, sehingga nilai kolom akhir dapat dilacak ke nilai atom pada baris yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan $BB$, $BS$, $SB$, $SS$, dengan huruf pertama untuk $p$ dan huruf kedua untuk $q$. Untuk tiap baris, tentukan nilai $p\land q$, kemudian balik nilainya untuk memperoleh kolom $\neg(p\land q)$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi $\neg(p\land q)$. Pada $BB$, konjungsi bernilai $B$ sehingga negasinya $S$. Pada $BS$, $SB$, dan $SS$, konjungsi bernilai $S$, sehingga negasinya berturut-turut $B$, $B$, dan $B$. Hasil akhir kolom rumus adalah $S,B,B,B$.<table><tr><th>$p$</th><th>$q$</th><th>$p\land q$</th><th>$\neg(p\land q)$</th></tr><tr><td>$B$</td><td>$B$</td><td>$B$</td><td>$S$</td></tr><tr><td>$B$</td><td>$S$</td><td>$S$</td><td>$B$</td></tr><tr><td>$S$</td><td>$B$</td><td>$S$</td><td>$B$</td></tr><tr><td>$S$</td><td>$S$</td><td>$S$</td><td>$B$</td></tr></table></li><li><strong>Latihan 1:</strong> Tulis empat pasangan nilai untuk atom $r$ dan $s$ dengan urutan yang sama.</li><li><strong>Latihan 2:</strong> Untuk setiap pasangan pada tabel di atas, tunjukkan nilai kolom konjungsi sebelum negasi diterapkan.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah jumlah dan kelengkapan baris, bukan klasifikasi semantik rumus. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 11, “Complete truth tables”.</p>
  <h4>Keterkaitan</h4><p>Empat baris ini menjadi dasar untuk tabel lengkap rumus dua atom pada subbab berikutnya dan untuk penerapan tabel pada pembahasan semantik. Urutan yang konsisten memudahkan perbandingan kolom antarrumus.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengulang pasangan yang sama, menghilangkan pasangan $SS$, atau menganggap urutan baris mengubah nilai logis. Urutan dapat berbeda jika ditetapkan secara konsisten, tetapi semua pasangan harus muncul tepat satu kali.</p>
  </details>
  <details>
  <summary><h3>C. Urutan nilai baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan pola pengisian berulang yang membuat tabel dua atom mudah dibuat dan dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan urutan baku untuk mengurangi risiko baris terlewat, menjaga keterbacaan tabel, dan membantu memeriksa kolom antara secara sistematis.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam urutan empat baris, nilai atom pertama berubah setelah dua baris.</li><li>Nilai atom kedua berganti pada setiap baris.</li><li>Urutan baku adalah konvensi penyajian, bukan syarat yang mengubah hasil semantik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua atom $p$ dan $q$, urutan baku menuliskan $p$ sebagai $B,B,S,S$ dan $q$ sebagai $B,S,B,S$. Karena itu, pasangan valuasinya berturut-turut $BB$, $BS$, $SB$, dan $SS$. Pola tersebut diperluas saat jumlah atom bertambah, tetapi perluasan itu tidak menjadi fokus subbab ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan dahulu kolom atom menurut urutan baku. Lalu hitung subrumus pada setiap baris dan terakhir rumus utuh. Contoh berikut mengevaluasi implikasi dengan negasi pada antesedennya yang berbentuk $p\to\neg q$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $BB$, $\neg q=S$ dan $B\to S=S$. Pada $BS$, $\neg q=B$ dan $B\to B=B$. Pada $SB$, $\neg q=S$ dan $S\to S=B$. Pada $SS$, $\neg q=B$ dan $S\to B=B$. Hasil akhirnya adalah $S,B,B,B$.<table><tr><th>$p$</th><th>$q$</th><th>$\neg q$</th><th>$p\to\neg q$</th></tr><tr><td>$B$</td><td>$B$</td><td>$S$</td><td>$S$</td></tr><tr><td>$B$</td><td>$S$</td><td>$B$</td><td>$B$</td></tr><tr><td>$S$</td><td>$B$</td><td>$S$</td><td>$B$</td></tr><tr><td>$S$</td><td>$S$</td><td>$B$</td><td>$B$</td></tr></table></li><li><strong>Latihan 1:</strong> Tandai baris yang memiliki nilai $B$ pada kolom $p$.</li><li><strong>Latihan 2:</strong> Susun ulang baris dengan urutan lain, lalu periksa bahwa pasangan valuasinya tetap lengkap.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas konvensi urutan dan tabel ringkas, bukan algoritma umum atau bentuk normal. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 14, “Shortcuts”, dan Bab 15, “Partial truth tables”.</p>
  <h4>Keterkaitan</h4><p>Pola baku mendukung pemeriksaan hasil evaluasi pada Subbab D. Tabel singkat dapat membantu penalaran, tetapi tabel lengkap tetap menjadi acuan saat seluruh valuasi perlu diperiksa.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengubah pola nilai satu kolom di tengah tabel tanpa mencatat urutannya. Pastikan pula simbol pertama dalam pasangan selalu merujuk pada $p$ dan simbol kedua pada $q$.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil evaluasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai kolom antara dan pemeriksaan per baris untuk menemukan kesalahan evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa setiap nilai rumus utuh mengikuti nilai subrumus pada baris yang sama, terutama ketika rumus memuat lebih dari satu perangkai.</p>
  <h4>Poin bahasan</h4><ul><li>Tandai subrumus sebelum mengevaluasi rumus utuh.</li><li>Jangan memindahkan nilai dari satu baris ke baris lain.</li><li>Periksa keterkaitan kolom kiri dan kanan dari ekuivalensi secara terpisah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kolom antara adalah kolom yang mencatat nilai bagian rumus sebelum kolom akhir. Untuk ekuivalensi, nilai akhir $B$ diperoleh apabila kedua sisinya bernilai sama pada baris itu; jika berbeda, nilainya $S$. Pemeriksaan ini berlaku baris demi baris, bukan dengan membandingkan kolom dari baris yang berlainan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung lebih dahulu kedua subrumus, lalu evaluasi perangkai terluar. Periksa kembali setiap nilai dengan membaca pasangan nilai subrumus pada baris yang sama. Contoh berikut juga menunjukkan mengapa kolom antara berguna untuk mengaudit evaluasi berlapis.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi $(p\lor q)\leftrightarrow(\neg p\to q)$. Pada $BB$, kedua sisi bernilai $B$, maka hasil $B$. Pada $BS$, sisi kiri $B$; sisi kanan memakai $\neg p=S$ sehingga $S\to S=B$, maka hasil $B$. Pada $SB$, sisi kiri $B$; sisi kanan memakai $\neg p=B$ sehingga $B\to B=B$, maka hasil $B$. Pada $SS$, sisi kiri $S$; sisi kanan memakai $\neg p=B$ sehingga $B\to S=S$, maka hasil $B$. Jadi kolom akhir adalah $B,B,B,B$.<table><tr><th>$p$</th><th>$q$</th><th>$p\lor q$</th><th>$\neg p$</th><th>$\neg p\to q$</th><th>Rumus utuh</th></tr><tr><td>$B$</td><td>$B$</td><td>$B$</td><td>$S$</td><td>$B$</td><td>$B$</td></tr><tr><td>$B$</td><td>$S$</td><td>$B$</td><td>$S$</td><td>$B$</td><td>$B$</td></tr><tr><td>$S$</td><td>$B$</td><td>$B$</td><td>$B$</td><td>$B$</td><td>$B$</td></tr><tr><td>$S$</td><td>$S$</td><td>$S$</td><td>$B$</td><td>$S$</td><td>$B$</td></tr></table></li><li><strong>Latihan 1:</strong> Periksa nilai sisi kanan pada baris $SS$ dengan menuliskan nilai anteseden dan konsekuennya.</li><li><strong>Latihan 2:</strong> Jelaskan kolom mana yang perlu diperiksa lebih dahulu jika nilai rumus utuh diragukan.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pemeriksaan pada evaluasi tabel, tanpa mengembangkan hukum aljabar ekuivalensi. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 12, bagian 12.1 sampai 12.6, “Semantic concepts”; Open Logic Project (2026), <em>Propositional Logic</em>, Teorema 1.15, “Local Determination”.</p>
  <h4>Keterkaitan</h4><p>Stanford Online High School (2025), bagian 9, “More on Truth Tables”, juga relevan untuk praktik membaca dan menggunakan tabel. Pemeriksaan kolom perantara di sini menyiapkan penggunaan tabel sebagai bukti semantik pada bahasan lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan nilai ekuivalensi hanya dari satu sisi atau menilai implikasi sebelum kedua komponennya diketahui. Kesalahan salin nilai antarbari dapat membuat kolom akhir tampak masuk akal tetapi tidak sesuai dengan valuasi.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi kelengkapan baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan pemeriksaan struktural agar tabel dua atom memuat setiap valuasi tepat satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi jumlah baris dan keberadaan seluruh pasangan nilai sebelum menafsirkan kolom rumus, sehingga hasil evaluasi tidak bergantung pada tabel yang tidak lengkap.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung baris data, tidak termasuk baris judul.</li><li>Bandingkan pasangan atom dengan daftar empat valuasi yang mungkin.</li><li>Periksa bahwa tidak ada pasangan yang hilang atau tercatat dua kali.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua atom, kelengkapan tabel berarti kolom atom memuat pasangan $BB$, $BS$, $SB$, dan $SS$, masing-masing satu kali. Jumlah empat baris berasal dari dua pilihan nilai untuk setiap atom. Properti ini memeriksa cakupan valuasi, bukan apakah nilai rumus akhir tertentu benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dahulu banyak baris, lalu cocokkan setiap pasangan dengan daftar baku. Setelah semua pasangan tercentang, evaluasi kolom rumus. Contoh berikut menggunakan tabel dengan empat pasangan lengkap dan menghitung kolom evaluasi satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Periksa $(p\land\neg q)\lor(\neg p\land q)$. Daftar barisnya $BB$, $BS$, $SB$, $SS$, jadi keempat pasangan tercakup sekali. Untuk $BB$, kedua konjungsi $S$, hasil akhir $S$. Untuk $BS$, konjungsi kiri $B$ dan kanan $S$, hasil $B$. Untuk $SB$, konjungsi kiri $S$ dan kanan $B$, hasil $B$. Untuk $SS$, kedua konjungsi $S$, hasil $S$. Hasil akhir kolom rumus adalah $S,B,B,S$.<table><tr><th>$p$</th><th>$q$</th><th>$p\land\neg q$</th><th>$\neg p\land q$</th><th>Rumus utuh</th></tr><tr><td>$B$</td><td>$B$</td><td>$S$</td><td>$S$</td><td>$S$</td></tr><tr><td>$B$</td><td>$S$</td><td>$B$</td><td>$S$</td><td>$B$</td></tr><tr><td>$S$</td><td>$B$</td><td>$S$</td><td>$B$</td><td>$B$</td></tr><tr><td>$S$</td><td>$S$</td><td>$S$</td><td>$S$</td><td>$S$</td></tr></table></li><li><strong>Latihan 1:</strong> Periksa tabel empat baris yang diberikan pengajar dan tandai pasangan yang hilang atau berulang.</li><li><strong>Latihan 2:</strong> Buat daftar cek empat pasangan sebelum mengisi satu kolom rumus baru.</li></ul>
  <h4>Batas Cakupan</h4><p>Verifikasi di sini terbatas pada kelengkapan valuasi untuk satu dan dua atom. Rujukan utama: Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.18 tentang keterpenuhan dan tautologi, yang menggunakan valuasi sebagai dasar penilaian; Stanford Online High School (2025), bagian 9, “More on Truth Tables”.</p>
  <h4>Keterkaitan</h4><p>Kelengkapan baris diperlukan agar pengujian keterpenuhan, tautologi, dan kontradiksi melalui tabel dapat dipercaya pada pembahasan berikutnya. Tabel yang tidak lengkap tidak cukup untuk menetapkan hasil bagi semua valuasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung baris judul sebagai valuasi. Jangan menganggap empat baris otomatis lengkap tanpa memeriksa pasangan atom, sebab satu pasangan dapat berulang sementara pasangan lain hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Tabel tiga atom</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun tabel lengkap untuk tiga atom proposisional, menetapkan urutan delapan valuasi, dan melatih pembacaan kolom hasil. Fokusnya ialah prosedur serta kesimpulan semantik yang langsung didukung tabel, bukan hukum aljabar ekuivalensi, bentuk normal, atau penilaian argumen lanjutan.</p>
  <details>
  <summary><h3>A. Delapan baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bahwa tiga atom menghasilkan delapan kombinasi valuasi yang harus dicakup tabel lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan banyaknya atom berbeda dengan banyaknya baris, lalu mengisi tabel tanpa melewatkan valuasi atau menggandakan baris.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap atom menerima salah satu dari dua nilai, yaitu benar $B$ atau salah $S$.</li><li>Untuk $p,q,r$, banyak valuasi ialah $2^3=8$ baris.</li><li>Urutan tetap yang digunakan ialah $BBB$, $BBS$, $BSB$, $BSS$, $SBB$, $SBS$, $SSB$, $SSS$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi ditulis sebagai $v(p),v(q),v(r)\in\{B,S\}$. Tiga huruf berurutan, seperti $BSS$, menyatakan nilai $p,q,r$ secara berurutan. Tabel lengkap memuat satu baris untuk setiap valuasi yang mungkin. Untuk perangkai dasar, gunakan aturan pada Bab 1–2; di sini perhatian diarahkan pada cakupan baris dan kolom hasil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyak baris dengan $2^n$, dengan $n$ jumlah atom berbeda. Untuk $n=3$, diperoleh $2^3=8$. Tulis seluruh valuasi dalam urutan yang disepakati, lalu hitung kolom subrumus sebelum kolom rumus utama. Jangan menganggap kemunculan berulang suatu atom sebagai atom tambahan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi $(p\land q)\to r$. Baris $BBB$: $p\land q=B$, hasil $B$; $BBS$: $p\land q=B$, hasil $S$; $BSB$: $p\land q=S$, hasil $B$; $BSS$: $p\land q=S$, hasil $B$; $SBB$: $p\land q=S$, hasil $B$; $SBS$: $p\land q=S$, hasil $B$; $SSB$: $p\land q=S$, hasil $B$; $SSS$: $p\land q=S$, hasil $B$. Urutan kolom akhir ialah $B,S,B,B,B,B,B,B$.</li><li><strong>Latihan 1:</strong> Tuliskan delapan valuasi untuk $p,q,r$ dalam urutan yang sama.</li><li><strong>Latihan 2:</strong> Tentukan jumlah baris tabel lengkap untuk empat atom berbeda dan jelaskan hitungannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas jumlah dan cakupan baris, bukan definisi dasar nilai kebenaran yang berada di Buku 02 atau uraian perangkai yang berada di Buku 03–04. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 11; Levin (2024), <em>Discrete Mathematics: An Open Introduction</em>, edisi ke-3, bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Urutan delapan valuasi menjadi dasar pola biner pada Subbab B dan menjadi kerangka untuk seluruh pemeriksaan tabel pada bab ini.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dicegah ialah menghitung atom berdasarkan jumlah kemunculan, menulis kurang dari delapan baris, atau mengulang valuasi. Periksa bahwa setiap posisi memuat $B$ dan $S$ pada jumlah baris yang sesuai dengan urutan yang ditetapkan.</p>
  </details>
  <details>
  <summary><h3>B. Pola urutan biner</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pola perubahan nilai untuk menghasilkan dan mengaudit urutan delapan valuasi secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun baris tanpa mengandalkan tebakan serta mengenali laju perubahan nilai setiap atom.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan konvensi $B=1$ dan $S=0$ sebagai alat pengurutan.</li><li>Atom pertama berubah paling lambat, sedangkan atom terakhir berubah pada setiap baris.</li><li>Urutan menurun dari $111$ ke $000$ setara dengan daftar valuasi pada Subbab A.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pengodean biner di sini hanya membantu mengurutkan valuasi, bukan mengubah makna semantik nilai kebenaran. Dengan urutan atom $p,q,r$, urutan kode ialah $111,110,101,100,011,010,001,000$, yang dibaca kembali sebagai $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiga atom, pertahankan $p$ selama empat baris, ubah $q$ setiap dua baris, dan ubah $r$ pada tiap baris. Terapkan pola itu dari $B$ ke $S$. Sesudah daftar terbentuk, hitung kolom subrumus dan rumus utama menurut nilai pada baris yang sama, tidak menurut baris sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi $p\to(q\lor r)$ menurut urutan biner. Untuk $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$, kolom $q\lor r$ berturut-turut ialah $B,B,B,S,B,B,B,S$. Kolom hasil berturut-turut ialah $B,B,B,S,B,B,B,B$: pada $BSS$, anteseden $p$ bernilai $B$ dan konsekuen bernilai $S$, sehingga hasil $S$; pada setiap baris lain, hasil $B$. Jadi baris akhir eksplisit adalah $B,B,B,S,B,B,B,B$.</li><li><strong>Latihan 1:</strong> Tuliskan kode biner dan valuasi yang bersesuaian untuk delapan baris.</li><li><strong>Latihan 2:</strong> Tentukan banyak perubahan nilai $p$, $q$, dan $r$ sepanjang daftar, dengan tidak menghitung perubahan sebelum baris pertama.</li></ul>
  <h4>Batas Cakupan</h4><p>Pengodean biner hanya berfungsi sebagai teknik penyusunan tabel, bukan pembahasan fungsi Boolean atau bentuk normal yang menjadi materi Buku 07. Rujukan utama: Magnus &amp; Zach (2023), Bab 11; Stanford Online High School (2025), bagian 9, “More on Truth Tables”.</p>
  <h4>Keterkaitan</h4><p>Pola perubahan ini melengkapi hitungan $2^3=8$ pada Subbab A dan membuat pemeriksaan kelengkapan tabel lebih cepat sebelum evaluasi rumus.</p>
  <h4>Kesalahan umum</h4><p>Jangan membuat atom terakhir tetap pada beberapa baris atau mengubah atom pertama pada setiap baris. Urutan yang tidak konsisten dapat menghasilkan tabel dengan jumlah baris benar tetapi valuasi yang hilang atau terulang.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi rumus tiga variabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan evaluasi bertahap dari subrumus menuju kolom akhir untuk rumus yang memuat tiga atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengisian kolom antara secara teratur agar nilai rumus utama dapat ditelusuri kembali pada setiap baris.</p>
  <h4>Poin bahasan</h4><ul><li>Pisahkan subrumus yang berada di dalam tanda kurung.</li><li>Hitung negasi sebelum menggabungkannya dengan subrumus lain.</li><li>Gunakan urutan valuasi yang sama pada setiap kolom.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kolom antara mencatat nilai bagian rumus, sedangkan kolom akhir mencatat nilai seluruh rumus. Nilai atom tetap ditulis dalam urutan $p,q,r$. Aturan perangkai dasar dirujuk dari Buku 03–04 (serta ringkasannya pada Bab 1–2) dan tidak diulang di sini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rumus bertingkat, hitung terlebih dahulu kolom bagi setiap bagian terkecil yang diperlukan. Kemudian gabungkan nilai kolom tersebut sesuai struktur rumus. Pemeriksaan dilakukan per baris: semua nilai pada satu baris harus berasal dari valuasi yang sama.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi $(p\lor q)\land(\neg r)$. Untuk urutan $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$, kolom $p\lor q$ ialah $B,B,B,B,B,B,S,S$, sedangkan kolom $\neg r$ ialah $S,B,S,B,S,B,S,B$. Menggabungkan kedua kolom menghasilkan $S,B,S,B,S,B,S,S$. Hasil per baris: $BBB:S$, $BBS:B$, $BSB:S$, $BSS:B$, $SBB:S$, $SBS:B$, $SSB:S$, $SSS:S$. Kolom akhir secara eksplisit memuat delapan nilai tersebut.</li><li><strong>Latihan 1:</strong> Isi kolom antara untuk $\neg p$ dan $(\neg p)\lor r$ pada seluruh valuasi.</li><li><strong>Latihan 2:</strong> Periksa nilai rumus $(q\land r)\lor p$ pada baris $SBS$ dan $SSB$ menggunakan subrumus.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada evaluasi bertahap melalui tabel, bukan penyederhanaan menggunakan hukum aljabar ekuivalensi yang menjadi materi Buku 06. Rujukan utama: Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.13 tentang valuasi dan Teorema 1.15 tentang Local Determination; Magnus &amp; Zach (2023), Bab 11; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Kolom antara yang lengkap menyediakan dasar bagi pemeriksaan silang baris pada Subbab D serta penentuan sifat rumus pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah menghitung negasi dari nilai kolom yang keliru, menggabungkan hasil dari dua baris berbeda, atau melewatkan tanda kurung ketika menentukan urutan evaluasi.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan silang baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa ketepatan tabel melalui perhitungan per baris dan pemeriksaan kelompok baris yang memiliki ciri sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan lokal pada kolom antara maupun kolom akhir sebelum tabel dipakai untuk menarik kesimpulan.</p>
  <h4>Poin bahasan</h4><ul><li>Cocokkan setiap nilai dengan valuasi di pangkal baris.</li><li>Pisahkan kasus saat $r=B$ dan saat $r=S$.</li><li>Uji ulang baris yang hasilnya ditentukan oleh lebih dari satu subrumus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah penghitungan ulang menggunakan urutan subrumus atau pengelompokan kasus yang berbeda, tetapi tetap memakai aturan nilai yang sama. Simbol $v(p)\in\{B,S\}$ menyatakan nilai atom di bawah valuasi yang sedang diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kolom subrumus, lalu periksa kembali hasil dengan mengelompokkan baris menurut nilai satu atom. Pastikan pula jumlah entri kolom akhir sama dengan $2^3=8$. Kesepakatan dua cara penghitungan mendukung ketepatan tabel, tetapi tidak menggantikan pemeriksaan semua valuasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Periksa $(\neg p\land q)\lor r$. Pada urutan $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$, kolom $\neg p\land q$ ialah $S,S,S,S,B,B,S,S$. Kolom akhir ialah $B,S,B,S,B,B,B,S$. Pemeriksaan kasus: jika $r=B$, yaitu $BBB,BSB,SBB,SSB$, hasil selalu $B$; jika $r=S$, yaitu $BBS,BSS,SBS,SSS$, hasil mengikuti $\neg p\land q$, yaitu $S,S,B,S$. Jadi seluruh delapan hasil cocok dengan kolom akhir.</li><li><strong>Latihan 1:</strong> Periksa ulang baris $SBS$ dengan menghitung setiap subrumus.</li><li><strong>Latihan 2:</strong> Kelompokkan delapan baris untuk $\neg q\lor p$ menurut nilai $q$, lalu cocokkan hasilnya.</li></ul>
  <h4>Batas Cakupan</h4><p>Pemeriksaan berfokus pada tabel lengkap dan tidak memakai tabel parsial untuk membuktikan sifat rumus. Rujukan utama: Magnus &amp; Zach (2023), Bab 11, Bab 14 “Shortcuts”, dan Bab 15 “Partial truth tables”; Open Logic Project (2026), Teorema 1.15, Local Determination.</p>
  <h4>Keterkaitan</h4><p>Pengelompokan baris memberi cara audit yang melengkapi prosedur urutan biner dan evaluasi subrumus pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa kolom benar karena polanya tampak teratur. Kesalahan satu baris tetap mungkin terjadi; uji nilai setiap subrumus dan pastikan keempat kasus untuk setiap nilai $r$ sudah tercakup.</p>
  </details>
  <details>
  <summary><h3>E. Menarik kesimpulan dari kolom akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pola kolom akhir untuk mengidentifikasi model dan mengklasifikasikan rumus melalui tabel lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan kesimpulan semantik yang didukung langsung oleh baris bernilai benar dan salah dalam tabel.</p>
  <h4>Poin bahasan</h4><ul><li>Baris bernilai $B$ pada kolom akhir menunjukkan model rumus.</li><li>Kolom yang seluruhnya $B$ menandai tautologi, sedangkan kolom yang seluruhnya $S$ menandai kontradiksi.</li><li>Kolom yang memuat kedua nilai menandai kontinjensi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model suatu rumus ialah valuasi yang membuat rumus bernilai $B$. Keterpenuhan berarti adanya sekurang-kurangnya satu model. Tautologi bernilai $B$ pada semua valuasi; kontradiksi bernilai $S$ pada semua valuasi. Untuk kolom yang memuat $B$ dan $S$, rumus merupakan kontinjensi. Ekuivalensi semantik dan implikasi logis dibahas melalui tabel pada bagian terkait, bukan disimpulkan dari satu baris saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca seluruh kolom akhir setelah tabel lengkap diverifikasi. Catat valuasi untuk setiap entri $B$ sebagai model dan untuk setiap entri $S$ sebagai penyangkal tautologi. Lalu simpulkan keterpenuhan dan klasifikasi rumus; jangan mengabaikan baris meskipun hanya satu baris bernilai berbeda.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi $(p\leftrightarrow q)\to\neg r$. Untuk $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$, nilai $p\leftrightarrow q$ ialah $B,B,S,S,S,S,B,B$, dan nilai $\neg r$ ialah $S,B,S,B,S,B,S,B$. Kolom akhir ialah $S,B,B,B,B,B,S,B$. Maka modelnya ialah $BBS,BSB,BSS,SBB,SBS,SSS$, sedangkan baris $BBB$ dan $SSB$ bernilai $S$. Rumus terpenuhi dan merupakan kontinjensi, bukan tautologi atau kontradiksi.</li><li><strong>Latihan 1:</strong> Dari kolom hasil suatu rumus, jelaskan syarat yang cukup untuk menyatakan rumus tidak terpenuhi.</li><li><strong>Latihan 2:</strong> Tentukan apakah kolom $B,S,B,S,B,S,B,S$ menunjukkan tautologi, kontradiksi, atau kontinjensi, lalu jelaskan.</li></ul>
  <h4>Batas Cakupan</h4><p>Kesimpulan di sini diperoleh langsung dari kolom akhir, tanpa pembuktian aljabar atau teknik penilaian argumen lanjutan. Rujukan utama: Magnus &amp; Zach (2023), Bab 12, bagian 12.1–12.6; Open Logic Project (2026), Definisi 1.18 tentang keterpenuhan dan tautologi; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Pembacaan kolom akhir menyiapkan pembahasan tabel parsial, keterpenuhan, konsistensi, ekuivalensi semantik, dan validitas argumen pada bab-bab berikut dalam Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan adanya satu model dengan tautologi: satu baris $B$ hanya memastikan keterpenuhan. Tautologi memerlukan semua baris bernilai $B$, sedangkan kontinjensi memerlukan sekurang-kurangnya satu nilai $B$ dan satu nilai $S$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Membangun tabel bertahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada evaluasi bottom-up: pembaca menyusun kolom untuk subrumus, lalu memakai hasilnya untuk mengisi kolom rumus utuh. Pembahasan mengandaikan notasi valuasi dan perangkai dasar yang telah diperkenalkan pada Bab 1–2; bab ini tidak mengulang definisinya.</p>

  <details>
  <summary><h3>A. Kolom bantu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemilihan kolom bantu agar setiap langkah evaluasi tampak dan dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan subrumus yang perlu diberi kolom tersendiri sebelum kolom rumus lengkap diisi.</p>
  <h4>Poin bahasan</h4><ul><li>Daftarkan variabel proposisional, lalu subrumus dari yang paling dalam hingga yang lebih luas.</li><li>Gunakan satu kolom untuk setiap subrumus yang dipakai dalam langkah evaluasi.</li><li>Urutkan kolom sesuai ketergantungan: suatu kolom hanya boleh dihitung setelah kolom komponennya tersedia.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Subrumus ialah bagian dari rumus yang juga merupakan rumus. Untuk rumus $\neg(p\to q)\land r$, subrumus yang diperlukan mencakup $p\to q$, $\neg(p\to q)$, dan rumus lengkapnya. Kolom variabel $p$, $q$, dan $r$ menjadi masukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat urutan kolom $p,q,r,p\to q,\neg(p\to q),\neg(p\to q)\land r$. Untuk valuasi $v(p)=B$, $v(q)=S$, dan $v(r)=B$, hasil berturut-turut bagi tiga kolom terakhir ialah $S,B,B$. Setiap hasil dihitung dari subrumus tepat di sebelahnya, bukan langsung dari rumus lengkap.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dengan valuasi di atas, $v(p\to q)=S$, sehingga $v(\neg(p\to q))=B$ dan $v(\neg(p\to q)\land r)=B$.</li><li><strong>Latihan 1:</strong> Susun urutan kolom bantu untuk $(p\lor\neg q)\to(p\land r)$.</li><li><strong>Latihan 2:</strong> Susun urutan kolom bantu untuk $\neg((p\land q)\lor\neg r)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada penguraian subrumus dan perencanaan kolom, bukan pembuktian kesetaraan rumus. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 11 dan Bab 12, bagian 12.1–12.6; Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.13.</p>
  <h4>Keterkaitan</h4><p>Kolom bantu menjadi landasan bagi pengisian bagian dalam pada Subbab B dan pemeriksaan struktur pada Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Jangan melewatkan kolom untuk subrumus yang menjadi masukan bagi langkah berikutnya. Jangan pula menyamakan susunan kolom dengan urutan baris valuasi; keduanya memiliki fungsi berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Mengisi bagian dalam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih evaluasi subrumus terdalam sebelum hasilnya diteruskan ke bagian rumus yang lebih luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi kolom subrumus secara tertib dengan menerapkan aturan perangkai yang sesuai pada nilai kolom masukan.</p>
  <h4>Poin bahasan</h4><ul><li>Mulai dari variabel dan negasi yang langsung melekat pada variabel.</li><li>Hitung bagian dalam tanda kurung sebelum perangkai yang menggabungkannya dengan bagian lain.</li><li>Catat nilai $B$ atau $S$ pada setiap baris, tanpa menebak nilai rumus utuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi bottom-up berarti nilai rumus kompleks diperoleh dari nilai bagian-bagian penyusunnya. Misalnya, dalam $\neg((p\land q)\lor\neg r)$, hitung $p\land q$ dan $\neg r$ terlebih dahulu, kemudian gabungkan hasilnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk valuasi $v(p)=B$, $v(q)=S$, dan $v(r)=S$, diperoleh $v(p\land q)=S$ serta $v(\neg r)=B$. Berikutnya, nilai $(p\land q)\lor\neg r$ ialah $B$, sehingga nilai negasinya $S$. Tiap kolom baru memakai hasil kolom komponen, bukan mengulang evaluasi dari awal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada valuasi tersebut, urutan nilai subrumus $\neg((p\land q)\lor\neg r)$ ialah $S,B,B,S$ untuk $p\land q$, $\neg r$, gabungannya, dan negasi luarnya.</li><li><strong>Latihan 1:</strong> Isi kolom subrumus untuk $\neg((p\land q)\lor\neg r)$ ketika $v(p)=B$, $v(q)=B$, dan $v(r)=B$.</li><li><strong>Latihan 2:</strong> Jelaskan kolom mana yang harus dihitung lebih dahulu pada $(p\lor\neg q)\to(p\land r)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya evaluasi per baris tabel, bukan penyederhanaan aljabar rumus. Rujukan utama: Magnus &amp; Zach (2023), Bab 12, bagian 12.1–12.6; Levin (2024), <em>Discrete Mathematics: An Open Introduction</em>, edisi 3, bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Setelah kolom bagian dalam benar, kolom yang menaungi bagian tersebut dapat dihitung pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah menerapkan negasi pada bagian yang terlalu luas atau menghitung perangkai luar sebelum nilai komponennya tersedia. Perhatikan tanda kurung dan cakupan setiap perangkai.</p>
  </details>

  <details>
  <summary><h3>C. Kolom akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara memperoleh kolom rumus lengkap dari kolom subrumus yang sudah tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi kolom akhir secara konsisten dan membedakannya dari kolom bantu.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom akhir mewakili rumus utuh, bukan salah satu bagian dalamnya.</li><li>Untuk tiap baris, identifikasi nilai subrumus yang menjadi masukan langsung bagi perangkai terluar.</li><li>Pastikan setiap baris tabel memiliki tepat satu nilai akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kolom akhir adalah kolom yang judulnya memuat keseluruhan rumus yang sedang dievaluasi. Nilainya pada suatu valuasi $v$ dapat ditulis sebagai nilai rumus di bawah $v$; keputusan apakah semua valuasi menghasilkan $B$ atau tidak dibahas pada bab terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $(p\lor\neg q)\to(p\land r)$, urutkan kolom sebagai $p,q,r,\neg q,p\lor\neg q,p\land r,(p\lor\neg q)\to(p\land r)$. Pada valuasi $v(p)=S$, $v(q)=B$, dan $v(r)=B$, kolom $\neg q$ bernilai $S$, disjungsi bernilai $S$, konjungsi bernilai $S$, dan kolom akhir bernilai $B$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Dengan valuasi tersebut, nilai akhir $(p\lor\neg q)\to(p\land r)$ adalah $B$ karena anteseden dan konsekuennya sama-sama $S$.</li><li><strong>Latihan 1:</strong> Lengkapi kolom akhir rumus yang sama untuk $v(p)=B$, $v(q)=B$, dan $v(r)=S$.</li><li><strong>Latihan 2:</strong> Bandingkan kolom $p\land r$ dengan kolom rumus utuh dan jelaskan mengapa nilainya dapat berbeda.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas satu kolom akhir per rumus dan tidak menafsirkan hasilnya sebagai konsekuensi logis. Rujukan utama: Open Logic Project (2026), Definisi 1.13 dan Teorema 1.15; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Kolom akhir menjadi dasar untuk memeriksa hasil evaluasi pada Subbab D dan menyelesaikan tabel latihan pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyalin nilai salah satu subrumus sebagai nilai rumus lengkap tanpa menerapkan perangkai terluar. Pastikan judul kolom akhir memuat seluruh rumus.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil evaluasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan pemeriksaan lokal yang membantu menemukan kesalahan nilai atau urutan pengisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap nilai pada tabel mengikuti masukan yang benar dan setiap baris dihitung secara konsisten.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa kecocokan nilai kolom komponen dengan aturan perangkai yang digunakan.</li><li>Telusuri baris yang meragukan dari kolom akhir kembali ke bagian terdalam.</li><li>Bedakan kesalahan satu sel dari kesalahan susunan kolom atau baris.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan lokal ialah mencocokkan satu sel dengan nilai subrumus yang menjadi masukan langsungnya. Pemeriksaan ini tidak menggantikan verifikasi seluruh tabel, tetapi dapat menunjukkan letak awal suatu kesalahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil valuasi $v(p)=B$, $v(q)=S$, $v(r)=B$ untuk $\neg(p\to q)\land r$. Periksa berurutan: $p\to q$ bernilai $S$, negasinya $B$, lalu konjungsi dengan $r$ bernilai $B$. Jika kolom akhir tidak bernilai $B$, periksa dahulu kedua kolom masukan terakhir, lalu telusuri kolom implikasi dan negasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Jejak nilai $S,B,B$ pada kolom $p\to q$, $\neg(p\to q)$, dan $\neg(p\to q)\land r$ konsisten dengan valuasi yang ditetapkan.</li><li><strong>Latihan 1:</strong> Untuk valuasi contoh, tunjukkan pemeriksaan lokal yang memastikan nilai $p\to q$.</li><li><strong>Latihan 2:</strong> Jika kolom negasi terisi $S$, tentukan kolom mana yang perlu ditelusuri kembali dan alasannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Pemeriksaan di sini bersifat aritmetika nilai kebenaran, bukan pemeriksaan kesahihan argumen. Rujukan utama: Magnus &amp; Zach (2023), Bab 12, bagian 12.1–12.6, dan Bab 14; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Teknik pemeriksaan membantu pembaca mengoreksi tabel pada latihan serta menghubungkan struktur rumus dengan kolom pada Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Jangan hanya memeriksa hasil akhir. Nilai akhir yang tampak masuk akal masih dapat berasal dari kesalahan yang saling menutupi pada kolom antara.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengisi tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan latihan mandiri dari penataan kolom hingga pengisian seluruh baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih prosedur lengkap membangun tabel dengan kolom subrumus dan kolom akhir.</p>
  <h4>Poin bahasan</h4><ul><li>Mulai dengan mencantumkan semua valuasi untuk variabel yang muncul.</li><li>Tambahkan kolom subrumus dalam urutan evaluasi bottom-up.</li><li>Isi satu baris sampai tuntas sebelum memeriksa konsistensinya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiga variabel proposisional, tabel memuat delapan valuasi yang mungkin, karena setiap variabel dapat bernilai $B$ atau $S$. Urutan baris boleh berbeda, asalkan setiap kombinasi muncul tepat sekali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\neg((p\land q)\lor\neg r)$. Buat kolom $p,q,r,p\land q,\neg r,(p\land q)\lor\neg r,\neg((p\land q)\lor\neg r)$. Isi delapan baris variabel, hitung dua subrumus bagian dalam, lalu gabungan dan negasi luarnya. Periksa bahwa tidak ada kombinasi valuasi yang tertinggal atau berulang.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $v(p)=B$, $v(q)=S$, dan $v(r)=S$, nilai berurutan bagi $p\land q$, $\neg r$, gabungannya, dan rumus lengkap ialah $S,B,B,S$.</li><li><strong>Latihan 1:</strong> Lengkapi seluruh tabel untuk $\neg((p\land q)\lor\neg r)$.</li><li><strong>Latihan 2:</strong> Buat tabel lengkap untuk $(p\lor\neg q)\to(p\land r)$ dan periksa setiap baris dengan prosedur Subbab D.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan menekankan prosedur tabel proposisional hingga tiga variabel, bukan efisiensi komputasional atau metode pembuktian. Rujukan utama: Levin (2024), bagian 3.1; Magnus &amp; Zach (2023), Bab 11 dan Bab 12, bagian 12.1–12.6.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menggabungkan perencanaan kolom, evaluasi bagian dalam, pengisian kolom akhir, dan pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menghilangkan valuasi, menukar nilai pada satu baris, atau mengisi kolom akhir sebelum kolom komponennya selesai.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi pohon sintaks dan kolom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mencocokkan struktur pohon sintaks dengan susunan kolom agar penguraian rumus tidak menyimpang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap kolom bantu mewakili subrumus yang sah dan hubungan antarkolom sesuai struktur rumus.</p>
  <h4>Poin bahasan</h4><ul><li>Temukan perangkai utama yang menghubungkan bagian-bagian rumus.</li><li>Urai setiap bagian hingga mencapai variabel atau subrumus paling dalam.</li><li>Cocokkan setiap simpul pohon, selain simpul variabel, dengan kolom subrumus yang sesuai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pohon sintaks menggambarkan cara sebuah rumus dibangun dari variabel dan perangkai. Untuk $\neg(p\to q)\land r$, perangkai utama ialah $\land$; satu bagiannya $\neg(p\to q)$ dan bagian lainnya $r$. Struktur ini menentukan kolom mana yang dibutuhkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rumus tersebut, urutan evaluasi ialah $p\to q$, kemudian $\neg(p\to q)$, lalu penggabungan dengan $r$. Verifikasi dengan menelusuri pohon dari bagian terdalam ke akar: setiap operasi nonvariabel harus memiliki kolom, dan kolom akhir harus mewakili akar. Jangan menambahkan kolom yang bukan subrumus.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $\neg(p\to q)\land r$, simpul internal bersesuaian dengan $p\to q$, $\neg(p\to q)$, dan $\neg(p\to q)\land r$; kolom $r$ sudah tersedia sebagai kolom variabel.</li><li><strong>Latihan 1:</strong> Gambar pohon sintaks dan daftar kolom untuk $(p\lor\neg q)\to(p\land r)$.</li><li><strong>Latihan 2:</strong> Periksa apakah daftar kolom untuk $\neg((p\land q)\lor\neg r)$ memuat setiap subrumus yang diperlukan.</li></ul>
  <h4>Batas Cakupan</h4><p>Verifikasi terbatas pada keterpaduan sintaks dan tabel, bukan pembuktian kesetaraan dua pohon atau transformasi rumus. Rujukan utama: Open Logic Project (2026), Definisi 1.18; Magnus &amp; Zach (2023), Bab 15 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Pohon sintaks memandu pemilihan kolom bantu pada Subbab A dan memberi pemeriksaan struktural tambahan bagi tabel pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menentukan struktur hanya dari urutan baca. Tanda kurung dan cakupan perangkai utama harus diperhatikan agar kolom akhir tidak mewakili bagian rumus yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Keterpenuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan keterpenuhan sebagai keberadaan valuasi yang membuat rumus bernilai benar, lalu melatih pencarian dan pemeriksaan saksi. Fokusnya ialah rumus proposisional tunggal dan kaitan awal dengan model; definisi lima perangkai dasar tidak diulang, silakan merujuk Bab 1–2.</p>
  <details>
  <summary><h3>A. Rumus terpenuhi bila ada baris benar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan baris benar pada tabel kebenaran dengan keterpenuhan rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu rumus terpenuhi dengan membaca tabel kebenaran atau menalar langsung dari valuasinya.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap baris tabel untuk variabel rumus mewakili satu valuasi.</li><li>Rumus terpenuhi jika sedikitnya satu valuasi membuatnya bernilai benar.</li><li>Rumus tak terpenuhi jika semua valuasi membuatnya bernilai salah.</li><li>Keberadaan satu baris benar cukup untuk membuktikan keterpenuhan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk rumus $\varphi$, tulis $v\models\varphi$ jika valuasi $v$ membuat $\varphi$ bernilai benar. Rumus terpenuhi jika ada valuasi $v$ dengan $v\models\varphi$. Rumus tak terpenuhi jika tidak ada valuasi demikian. Nilai benar dan salah ditulis $B$ dan $S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun semua valuasi untuk variabel yang muncul dalam $\varphi$, lalu evaluasi kolom utama. Keterpenuhan setara dengan adanya baris bernilai $B$ pada kolom tersebut. Jika ada $n$ variabel berbeda, tabel lengkap memuat $2^n$ baris. Sebagai cek ringkas, $\varphi$ terpenuhi tepat ketika $\neg\varphi$ tidak benar pada semua valuasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\varphi=(p\land q)\lor\neg q$, pilih $v(p)=B$ dan $v(q)=S$. Maka $v(p\land q)=S$, $v(\neg q)=B$, sehingga $v(\varphi)=B$. Jadi $\varphi$ terpenuhi.</li><li><strong>Latihan 1:</strong> Tentukan apakah $\neg p\lor q$ terpenuhi, lalu sebutkan satu saksi.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu baris benar sudah cukup untuk membuktikan keterpenuhan.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini membahas keterpenuhan pada logika proposisional klasik, bukan validitas atau konsekuensi dalam semua kerangka formal. Rujukan utama: Open Logic Project (2026), Definisi 1.18; Magnus &amp; Zach (2023), Bab 12.3. Latar tabel dan semantik: Magnus &amp; Zach, Bab 11 dan 12.1–12.2.</p>
  <h4>Keterkaitan</h4><p>Keterpenuhan menggunakan evaluasi valuasi yang telah dipelajari sebelumnya. Perbedaannya dari validitas dibahas melalui pola semua baris, sedangkan keterkaitan dengan model diperluas pada Subbab E. Rujukan tambahan: Levin (2024), bagian 3.1; Stanford Online High School (2025), bagian 9.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan rumus tak terpenuhi hanya karena satu baris bernilai $S$. Periksa semua kemungkinan, atau berikan satu saksi yang benar. Pastikan tabel mencakup setiap variabel berbeda yang muncul dalam rumus.</p>
  </details>

  <details>
  <summary><h3>B. Contoh rumus terpenuhi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperagakan cara menemukan dan memverifikasi valuasi saksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan susunan perangkai dalam rumus untuk memilih valuasi yang memenuhi, lalu mengonfirmasi hasilnya secara sistematis.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk konjungsi, kedua bagiannya harus benar pada saksi.</li><li>Untuk disjungsi, cukup satu bagian benar.</li><li>Nilai negasi ditentukan dari nilai rumus yang dinegasikan.</li><li>Verifikasi saksi dilakukan dari bagian terdalam menuju rumus utuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi saksi bagi $\varphi$ ialah valuasi $v$ yang memenuhi $v\models\varphi$. Saksi harus memberi nilai pada semua variabel yang relevan. Dalam contoh, urutan tupel nilai mengikuti urutan variabel yang dinyatakan, dengan $B$ berarti benar dan $S$ berarti salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\varphi=(p\lor q)\land(\neg p\lor\neg q)$, pilih $v(p)=B$ dan $v(q)=S$. Bagian pertama bernilai $B\lor S=B$. Bagian kedua bernilai $S\lor B=B$, sebab $v(\neg p)=S$ dan $v(\neg q)=B$. Maka $v(\varphi)=B\land B=B$. Valuasi $(B,S)$ adalah saksi, sehingga rumus terpenuhi. Secara umum, tabel lengkap dapat dipakai untuk memastikan apakah saksi lain juga ada, tetapi satu saksi sudah membuktikan keterpenuhan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Perhitungan di atas memberi nilai akhir $B$ pada valuasi $(B,S)$; periksa bahwa setiap subrumus konsisten dengan nilai variabel.</li><li><strong>Latihan 1:</strong> Untuk $(p\lor q)\land r$, temukan satu valuasi saksi atau jelaskan jika tidak ada.</li><li><strong>Latihan 2:</strong> Buat tabel untuk $(p\land q)\lor r$ dan catat semua baris yang memenuhi rumus.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh berfokus pada satu rumus dan menunjukkan bukti keberadaan, bukan klasifikasi semua rumus ekuivalen. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.3; Open Logic Project (2026), Definisi 1.18. Untuk teknik tabel, lihat Magnus &amp; Zach, Bab 11 dan 12.1–12.2.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan konsep keterpenuhan dari Subbab A dan memberi pola pemeriksaan yang dipakai pada Subbab D. Pembahasan lanjutan tentang sistematisasi semantik dapat ditautkan ke Magnus &amp; Zach, Bab 12.4–12.6 dan Bab 14–15; lihat juga Stanford Online High School (2025), bagian 9.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menganggap satu bagian benar sudah cukup untuk seluruh konjungsi. Hitung kedua kurung, lalu nilai perangkai terluar. Jangan menukar urutan nilai dalam tupel saksi.</p>
  </details>

  <details>
  <summary><h3>C. Contoh rumus tak terpenuhi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara membuktikan bahwa tidak ada valuasi yang memenuhi rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kegagalan satu calon saksi dari bukti bahwa seluruh valuasi gagal.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus tak terpenuhi bernilai salah pada setiap valuasi.</li><li>Kontradiksi lokal dapat menggagalkan rumus tanpa perlu menuliskan tabel penuh.</li><li>Untuk rumus dengan sedikit variabel, tabel lengkap memberi pemeriksaan langsung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus $\varphi$ tak terpenuhi jika tidak ada valuasi $v$ sehingga $v\models\varphi$. Untuk memperlihatkannya, tunjukkan bahwa setiap pilihan nilai variabel membuat rumus bernilai $S$, atau tunjukkan bagian wajib yang selalu gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan $\varphi=(p\leftrightarrow\neg p)\land q$. Jika $v(p)=B$, maka $v(\neg p)=S$, sehingga $p$ dan $\neg p$ berbeda nilai. Jika $v(p)=S$, maka $v(\neg p)=B$, dan keduanya tetap berbeda. Karena bikondisional bernilai benar hanya ketika kedua sisinya sama nilai, $p\leftrightarrow\neg p$ selalu bernilai $S$. Konjungsi dengan $q$ karenanya selalu bernilai $S$, baik $v(q)=B$ maupun $v(q)=S$. Jadi tidak ada saksi dan $\varphi$ tak terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Argumen kasus di atas mencakup $v(p)=B$ dan $v(p)=S$; untuk masing-masing, bagian pertama konjungsi bernilai $S$, sehingga nilai keseluruhan $S$.</li><li><strong>Latihan 1:</strong> Gunakan tabel untuk menentukan apakah $(p\land\neg p)\lor q$ tak terpenuhi.</li><li><strong>Latihan 2:</strong> Berikan alasan singkat mengapa $(r\leftrightarrow\neg r)$ tak terpenuhi untuk setiap valuasi $r$.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembuktian di sini memakai semantik bivalen proposisional. Tidak dibahas sistem bernilai banyak atau logika nonklasik. Rujukan utama: Open Logic Project (2026), Definisi 1.18; Magnus &amp; Zach (2023), Bab 12.3. Latar evaluasi dan tabel: Magnus &amp; Zach, Bab 11 serta Bab 12.1–12.2.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi contoh saksi pada Subbab B: keterpenuhan memerlukan satu valuasi berhasil, sedangkan ketakterpenuhan memerlukan cakupan semua valuasi. Bahasan konsekuensi dan validitas pada sumber lanjutan perlu dibedakan dari pertanyaan ini. Rujukan terkait: Levin (2024), bagian 3.1; Magnus &amp; Zach, Bab 12.4–12.6.</p>
  <h4>Kesalahan umum</h4><p>Menunjukkan dua valuasi gagal belum membuktikan ketakterpenuhan jika masih ada kemungkinan lain. Sebaliknya, jika satu subrumus konjungsi terbukti selalu salah, tidak perlu menghitung kolom lain secara berulang.</p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan saksi valuasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun prosedur teratur untuk menguji calon saksi tanpa keliru membaca nilai subrumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa secara transparan apakah valuasi tertentu benar-benar memenuhi rumus yang diberikan.</p>
  <h4>Poin bahasan</h4><ul><li>Pastikan setiap variabel memperoleh nilai tepat satu kali.</li><li>Evaluasi negasi dan kurung terdalam terlebih dahulu.</li><li>Catat nilai setiap subrumus sebelum menilai rumus utuh.</li><li>Bedakan pemeriksaan satu saksi dari pencarian semua saksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk rumus dengan variabel $p,q,r$, valuasi dapat ditulis sebagai tupel $(v(p),v(q),v(r))$. Tupel adalah saksi hanya jika evaluasi rumus keseluruhan menghasilkan $B$. Ketidaksesuaian satu langkah evaluasi membatalkan klaim saksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rumus $(p\to q)\land(q\to r)\land\neg r$ dengan calon saksi $(S,S,S)$. Pertama, $p\to q$ bernilai $S\to S=B$; kedua, $q\to r$ bernilai $S\to S=B$. Selanjutnya, $\neg r=B$ karena $r=S$. Maka seluruh konjungsi bernilai $B\land B\land B=B$. Jadi $(S,S,S)$ memang saksi, dan rumus terpenuhi. Saat mencari saksi, strategi balik dapat membantu: tuntut tiap bagian konjungsi bernilai $B$, lalu pilih nilai variabel yang memenuhi tuntutan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi lengkap pada paragraf prosedur menghasilkan nilai akhir $B$ untuk tupel $(S,S,S)$.</li><li><strong>Latihan 1:</strong> Periksa apakah $(B,B,B)$ memenuhi $(p\to q)\land(q\to r)\land\neg r$.</li><li><strong>Latihan 2:</strong> Periksa calon saksi $(B,S)$ untuk $(p\lor q)\land\neg q$ dan tunjukkan nilai tiap bagian.</li></ul>
  <h4>Batas Cakupan</h4><p>Prosedur ini menguji satu valuasi yang diajukan. Prosedur tersebut tidak menyatakan bahwa saksi itu satu-satunya, kecuali semua kemungkinan telah diperiksa. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.3; Open Logic Project (2026), Definisi 1.18. Dasar evaluasi tabel ada pada Magnus &amp; Zach, Bab 11 dan 12.1–12.2.</p>
  <h4>Keterkaitan</h4><p>Verifikasi saksi mendukung contoh terpenuhi dan tak terpenuhi pada Subbab B–C. Untuk menelaah implikasi semantik dan argumen, hubungkan dengan Magnus &amp; Zach, Bab 12.4–12.6, Bab 14 dan Bab 15; serta Open Logic Project, Definisi 1.13 dan Teorema 1.15. Levin (2024), bagian 3.1, dan Stanford Online High School (2025), bagian 9, memberi konteks pembelajaran terkait.</p>
  <h4>Kesalahan umum</h4><p>Jangan menilai rumus dari nilai variabel saja tanpa menghitung perangkainya. Perhatikan bahwa implikasi dengan anteseden dan konsekuen sama-sama salah bernilai benar, dan bahwa negasi membalik nilai variabelnya.</p>
  </details>

  <details>
  <summary><h3>E. Kaitan keterpenuhan dengan model</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan valuasi saksi dengan pengertian model dalam semantik proposisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa model proposisional dapat dipandang sebagai valuasi yang membuat rumus, atau sekumpulan rumus, benar.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk satu rumus, modelnya ialah valuasi yang memenuhinya.</li><li>Untuk himpunan rumus, satu model harus memenuhi setiap anggotanya.</li><li>Himpunan terpenuhi jika mempunyai sekurang-kurangnya satu model.</li><li>Satu rumus dapat terpenuhi walaupun tidak valid pada semua valuasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam konteks proposisional, valuasi $v$ disebut model bagi $\varphi$ apabila $v\models\varphi$. Untuk himpunan rumus $\Gamma$, $v$ model bagi $\Gamma$ jika $v\models\psi$ untuk setiap $\psi\in\Gamma$. Dengan demikian, keterpenuhan satu rumus adalah kasus khusus keberadaan model bagi himpunan satu anggota.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah $\Gamma$ terpenuhi, cari satu valuasi yang membuat semua anggotanya bernilai $B$. Jika ada, valuasi itu model bagi $\Gamma$. Jika pencarian dilakukan melalui tabel, gunakan variabel gabungan yang muncul dalam seluruh anggota, lalu periksa baris yang memenuhi semuanya sekaligus. Jangan mencampur saksi yang berbeda untuk rumus berbeda: model himpunan harus satu valuasi bersama. Untuk satu rumus, prosedur ini kembali pada pemeriksaan keterpenuhan dalam Subbab A.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\Gamma=\{p\lor q,\neg p\}$, valuasi $(S,B)$ memberi $p\lor q=B$ dan $\neg p=B$. Jadi valuasi tersebut model bagi $\Gamma$, sehingga himpunan itu terpenuhi.</li><li><strong>Latihan 1:</strong> Tentukan apakah $\{p\to q,p,\neg q\}$ mempunyai model.</li><li><strong>Latihan 2:</strong> Berikan satu valuasi yang menjadi model bagi $\{r\lor s,\neg s\}$, atau tunjukkan bahwa tidak ada.</li></ul>
  <h4>Batas Cakupan</h4><p>Model dibatasi pada valuasi proposisional klasik; model struktur untuk logika predikat tidak dibahas. Rujukan utama: Open Logic Project (2026), Definisi 1.18; Magnus &amp; Zach (2023), Bab 12.3. Konteks lanjutan: Magnus &amp; Zach, Bab 12.4–12.6, Bab 14 dan Bab 15; Open Logic Project, Definisi 1.13 dan Teorema 1.15.</p>
  <h4>Keterkaitan</h4><p>Gagasan model menjadikan keterpenuhan lebih luas dari sekadar pembacaan satu baris: satu valuasi harus memenuhi semua rumus yang diuji bersama. Rujukan pendamping: Levin (2024), bagian 3.1; Stanford Online High School (2025), bagian 9. Untuk pengantar perangkai dan evaluasi, tetap gunakan Bab 1–2 buku ini.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut himpunan rumus terpenuhi hanya karena setiap rumus mempunyai saksi tersendiri. Saksi-saksi tersebut mungkin berbeda. Untuk model himpunan, tuntut satu valuasi yang memenuhi seluruh anggotanya sekaligus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tautologi lewat tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai tabel kebenaran untuk menguji apakah suatu rumus proposisional bernilai benar pada setiap valuasi. Fokusnya adalah membaca seluruh baris, menilai kolom akhir, dan membedakan tautologi dari rumus yang kontingen; pembahasan tidak mengulang definisi lengkap perangkai dasar yang tersedia di Bab 1–2.</p>
  <details>
  <summary><h3>A. Semua baris benar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan syarat tabel kebenaran yang cukup untuk menetapkan bahwa sebuah rumus adalah tautologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menghubungkan status tautologi dengan pola nilai pada kolom akhir tabel kebenaran, bukan hanya dengan beberapa baris yang dipilih.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap baris merepresentasikan satu valuasi bagi variabel proposisional dalam rumus.</li><li>Kolom akhir memuat nilai rumus utuh pada setiap valuasi.</li><li>Rumus merupakan tautologi tepat ketika seluruh nilai pada kolom akhir adalah benar.</li><li>Jika terdapat sekurang-kurangnya satu baris salah, rumus itu bukan tautologi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk rumus $\varphi$, tautologi berarti $v(\varphi)=B$ bagi setiap valuasi $v$. Jika variabel yang muncul adalah $p$ dan $q$, tabel memuat empat kombinasi nilai: $(B,B)$, $(B,S)$, $(S,B)$, dan $(S,S)$. Untuk $n$ variabel berbeda, banyak barisnya adalah $2^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan setiap kombinasi nilai variabel, hitung nilai subrumus sesuai urutan perangkai, lalu isi kolom rumus utuh. Pastikan setiap kombinasi muncul tepat sekali. Contoh terhitung: untuk rumus unik $p\lor\neg p$, nilai kolom akhirnya pada urutan valuasi $p=B,S$ adalah $B,B$. Karena tidak ada baris bernilai $S$, rumus tersebut tautologi. Contoh ini hanya mengilustrasikan kriteria semua baris benar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $p\lor\neg p$, kolom akhir untuk $p=B$ bernilai $B$, dan untuk $p=S$ juga bernilai $B$. Jadi, rumus adalah tautologi.</li><li><strong>Latihan 1:</strong> Buat tabel untuk $p\land q$ dan tentukan apakah semua nilai kolom akhirnya benar.</li><li><strong>Latihan 2:</strong> Untuk rumus dengan tiga variabel berbeda, nyatakan jumlah baris tabel yang diperlukan dan jelaskan alasannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi penentuan tautologi pada pemeriksaan tabel hingga seluruh valuasi tercakup; pembuktian dengan sistem deduksi tidak dibahas. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 12.1.</p>
  <h4>Keterkaitan</h4><p>Gagasan semua baris benar menjadi dasar bagi contoh tautologi pada Subbab B dan aturan membaca kolom akhir pada Subbab C. Notasi valuasi dan perangkai mengikuti Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya satu atau dua valuasi lalu menyatakan tautologi; melewatkan kombinasi tertentu; atau menyamakan “benar pada sebagian baris” dengan “benar pada semua baris”.</p>
  </details>
  <details>
  <summary><h3>B. Contoh rumus tautologi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperagakan pengujian dua rumus tautologi dengan menelusuri nilai subrumus dan memastikan hasil akhirnya pada setiap baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu memeriksa contoh tautologi majemuk melalui tabel lengkap serta mengaitkan pola hasilnya dengan bentuk inferensi yang dikenal.</p>
  <h4>Poin bahasan</h4><ul><li>Silogisme hipotetis menghubungkan dua implikasi berurutan dengan implikasi dari awal ke akhir.</li><li>Eksporasi menunjukkan hubungan kesetaraan antara susunan implikasi bertingkat dan anteseden konjungtif.</li><li>Kolom perantara membantu mencegah kekeliruan dalam menghitung rumus panjang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Silogisme hipotetis dan eksporasi di sini diperlakukan sebagai rumus yang diuji secara semantik. Nilai setiap subrumus dihitung berdasarkan valuasi pada baris yang sama; simbol $\equiv$ dapat dipakai untuk menyatakan kesetaraan logis, tetapi pemeriksaan dalam subbab ini tetap dilakukan pada kolom rumus utuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk silogisme hipotetis, hitung kedua implikasi di anteseden, konjungsi keduanya, lalu implikasi keseluruhan. Tabel tiga variabel memiliki delapan baris. Pada valuasi berurutan $pqr=BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$, kolom akhir rumus $((p\to q)\land(q\to r))\to(p\to r)$ ialah $B,B,B,B,B,B,B,B$. Maka rumus itu tautologi. Untuk eksporasi, bandingkan kedua sisi pada setiap valuasi; keduanya selalu bernilai sama, sehingga bikondisionalnya selalu benar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $((p\to q)\land(q\to r))\to(p\to r)$, kolom akhir untuk delapan valuasi dalam urutan yang dinyatakan pada bagian prosedur seluruhnya $B$. Ini adalah tautologi silogisme hipotetis.</li><li><strong>Latihan 1:</strong> Buat tabel lengkap untuk $(p\to(q\to r))\leftrightarrow((p\land q)\to r)$ dan tunjukkan nilai kedua sisi pada setiap baris.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa tabel tiga variabel memerlukan delapan baris, meskipun rumus memuat beberapa kemunculan variabel yang sama.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada silogisme hipotetis dan eksporasi; penurunan formal aturan inferensi tidak menjadi sasaran. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 12.1.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan kriteria Subbab A dan menyiapkan pembacaan sistematis kolom akhir pada Subbab C. Eksporasi juga menunjukkan bahwa bentuk sintaksis berbeda dapat memiliki perilaku nilai yang selaras.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya nilai kedua sisi eksporasi tanpa memeriksa semua valuasi; mengabaikan tanda kurung; atau menyimpulkan bahwa rumus tautologi hanya karena bentuknya menyerupai aturan inferensi yang dikenal.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa kolom akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi prosedur praktis untuk menguji nilai kolom akhir secara teliti dan menghindari kekeliruan saat tabel memuat banyak subrumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu mengaudit tabel kebenaran dengan memeriksa kelengkapan baris, konsistensi kolom perantara, dan hasil rumus utuh.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi semua variabel berbeda sebelum menentukan jumlah baris.</li><li>Susun valuasi dengan pola teratur agar tidak ada baris yang tertinggal atau berulang.</li><li>Hitung subrumus dari bagian terdalam menuju rumus utuh.</li><li>Periksa kembali nilai kolom akhir, sebab kolom inilah yang menentukan status tautologi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kolom akhir adalah kolom yang mencatat nilai seluruh rumus, bukan sekadar nilai perangkai utama tanpa subrumus. Urutan penulisan baris boleh berbeda, tetapi semua valuasi harus tercakup. Karena urutan baris tidak mengubah himpunan valuasi, urutan tersebut tidak mengubah status tautologi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan variabel yang tetap, misalnya dengan mengganti nilai satu variabel pada setiap kelompok baris. Buat kolom terpisah untuk subrumus yang berulang. Contoh terhitung: pada rumus unik $(p\to q)\to(p\lor q)$, urutan valuasi $(p,q)=(B,B),(B,S),(S,B),(S,S)$ memberi nilai kolom akhir $B,B,B,B$. Pemeriksaannya: nilai implikasi keseluruhan berturut-turut adalah $B$, $S\to B=B$, $B\to B=B$, dan $B\to S=S$? Baris terakhir perlu dibaca hati-hati: saat $p=S,q=S$, anteseden $p\to q=B$ dan konsekuen $p\lor q=S$, sehingga hasilnya $S$. Jadi urutan kolom akhir yang benar adalah $B,B,B,S$, bukan empat nilai benar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(p\to q)\to(p\lor q)$, valuasi $BB,BS,SB,SS$ menghasilkan kolom akhir $B,B,B,S$. Adanya nilai $S$ pada baris terakhir memastikan rumus bukan tautologi.</li><li><strong>Latihan 1:</strong> Buat tabel untuk $(p\land q)\to p$ dan periksa bahwa setiap baris tercantum tepat sekali.</li><li><strong>Latihan 2:</strong> Hitung jumlah valuasi bagi rumus dengan empat variabel berbeda dan jelaskan cara memeriksa kelengkapan tabel.</li></ul>
  <h4>Batas Cakupan</h4><p>Prosedur berfokus pada pengisian dan audit tabel proposisional, bukan penyederhanaan aljabar Boolean atau teknik pemecahan masalah komputasional. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 12.1.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerjemahkan kriteria Subbab A menjadi langkah kerja yang dapat diterapkan pada contoh di Subbab B dan keputusan status di Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kolom subrumus sebagai kolom akhir; salah menghitung implikasi ketika anteseden benar dan konsekuen salah; atau tidak melakukan pemeriksaan ulang setelah menemukan satu hasil yang tampak mencurigakan.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan status tautologi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan keputusan “tautologi” dan “bukan tautologi” berdasarkan bukti yang tampak pada seluruh kolom akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menyatakan kesimpulan yang tepat setelah tabel selesai, termasuk menunjukkan baris saksi ketika suatu rumus gagal menjadi tautologi.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom akhir yang seluruhnya benar mendukung kesimpulan tautologi.</li><li>Satu baris salah cukup untuk membantah klaim tautologi.</li><li>Baris dengan nilai salah disebut baris saksi bagi kegagalan tautologi.</li><li>Kesimpulan harus menyebut ruang valuasi yang diperiksa, bukan hanya hasil tanpa dasar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika ada valuasi $v$ sehingga $v(\varphi)=S$, maka $\varphi$ bukan tautologi. Valuasi tersebut menjadi saksi. Sebaliknya, untuk menyatakan $\varphi$ tautologi lewat tabel, pemeriksaan harus mencakup semua valuasi yang mungkin bagi variabelnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah tabel lengkap, telusuri kolom akhir. Jika semua nilainya $B$, tulis bahwa rumus tautologi. Jika ditemukan $S$, catat nilai variabel pada baris itu dan simpulkan bahwa rumus bukan tautologi. Contoh terhitung: untuk rumus unik $(p\to q)\to(q\to p)$, urutan valuasi $BB,BS,SB,SS$ memberi kolom akhir $B,B,S,B$. Valuasi $(S,B)$ menjadi satu-satunya saksi bahwa rumus ini bukan tautologi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $(p\to q)\to(q\to p)$, baris $(p,q)=(S,B)$ memberi $(S\to B)\to(B\to S)=B\to S=S$ pada rumus utuh. Karena satu baris salah sudah cukup, rumus tersebut bukan tautologi.</li><li><strong>Latihan 1:</strong> Buat tabel untuk $(p\land q)\to(q\land p)$, lalu tulis kesimpulan beserta alasan dari kolom akhirnya.</li><li><strong>Latihan 2:</strong> Untuk rumus dengan tiga variabel, jelaskan informasi yang perlu dicatat agar baris saksi dapat diperiksa ulang.</li></ul>
  <h4>Batas Cakupan</h4><p>Keputusan status didasarkan pada tabel lengkap dan tidak menggunakan bukti sintaktis sebagai pengganti pemeriksaan valuasi. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 12.1.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan pemeriksaan kolom akhir dari Subbab C. Pencatatan baris saksi juga menjadi pengantar untuk membedakan tautologi dari rumus kontingen pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu baris benar sebagai bukti tautologi; menyatakan “kontingen” hanya karena rumus bukan tautologi; atau lupa membedakan kesimpulan “bukan tautologi” dari kesimpulan yang lebih khusus “kontradiksi”.</p>
  </details>
  <details>
  <summary><h3>E. Distingsi tautologi dan kontingen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan tautologi dari kontingen berdasarkan variasi nilai rumus utuh di antara semua valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu mengklasifikasikan rumus sebagai tautologi atau kontingen dengan merujuk pada pola seluruh kolom akhir, serta tidak menyamakan kontingen dengan sekadar bukan tautologi.</p>
  <h4>Poin bahasan</h4><ul><li>Tautologi bernilai benar pada setiap valuasi.</li><li>Rumus kontingen bernilai benar pada sekurang-kurangnya satu valuasi dan salah pada sekurang-kurangnya satu valuasi.</li><li>Rumus yang selalu salah bukan tautologi, tetapi juga bukan kontingen.</li><li>Dengan demikian, keputusan “bukan tautologi” belum cukup untuk menetapkan kontingensi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus $\varphi$ kontingen jika terdapat valuasi $v_1$ dengan $v_1(\varphi)=B$ dan valuasi $v_2$ dengan $v_2(\varphi)=S$. Tautologi memenuhi nilai benar pada semua valuasi. Rumus yang bernilai salah pada semua valuasi merupakan kontradiksi; klasifikasi ini membantu menjelaskan cakupan istilah “bukan tautologi”.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kolom akhir secara menyeluruh. Semua $B$ berarti tautologi; campuran $B$ dan $S$ berarti kontingen; semua $S$ berarti kontradiksi. Contoh terhitung: pada rumus unik $p\leftrightarrow q$, valuasi $BB,BS,SB,SS$ menghasilkan kolom akhir $B,S,S,B$. Karena ada nilai benar dan nilai salah, rumus itu kontingen. Klasifikasi ini memerlukan dua jenis bukti dari tabel, bukan hanya satu baris yang membantah tautologi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $p\leftrightarrow q$, hasil kolom akhir $B,S,S,B$ menunjukkan bahwa rumus benar pada sebagian valuasi dan salah pada valuasi lain. Jadi, rumus kontingen.</li><li><strong>Latihan 1:</strong> Buat tabel untuk $\neg(p\lor q)$ dan klasifikasikan rumus berdasarkan pola kolom akhir.</li><li><strong>Latihan 2:</strong> Jelaskan dengan tabel mengapa “bukan tautologi” tidak selalu berarti “kontingen”.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup klasifikasi semantik dasar melalui tabel, tanpa memperluasnya ke satisfiabilitas dalam logika predikat. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 12.1; Levin (2024), <em>Discrete Mathematics: An Open Introduction</em>, edisi 3, bagian 3.1; Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.13, Teorema 1.15, dan Definisi 1.18; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi keputusan pada Subbab D dengan memisahkan rumus kontingen dari kontradiksi. Kerangka valuasi dan keterpenuhan menjadi landasan untuk topik berikutnya tentang hubungan antara kebenaran rumus dan pemenuhan oleh valuasi.</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap rumus yang bukan tautologi sebagai kontingen tanpa memeriksa apakah ada baris benar; menyamakan kontradiksi dengan rumus kontingen; atau mengabaikan bahwa tabel harus mencakup semua valuasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kontradiksi lewat tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai tabel kebenaran untuk menguji apakah suatu rumus salah pada setiap valuasi. Fokusnya ialah membaca kolom akhir, membedakan kontradiksi dari rumus yang sekadar salah pada sebagian baris, serta menyatakan kesimpulan dengan bukti yang dapat diperiksa. Pembahasan mengandaikan notasi dan cara mengisi kolom perangkai yang telah diperkenalkan pada Bab 1–2.</p>

  <details>
  <summary><h3>A. Semua baris salah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan kriteria tabel untuk mengenali kontradiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan hubungan antara nilai kolom akhir dan status sebuah rumus.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom akhir merangkum nilai seluruh rumus pada setiap valuasi.</li><li>Kontradiksi bernilai salah pada semua baris tabel yang lengkap.</li><li>Satu baris benar cukup untuk menunjukkan bahwa rumus bukan kontradiksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk rumus $\varphi$ dengan atom-atom yang tercantum dalam tabel, kontradiksi berarti tidak ada valuasi yang membuat $\varphi$ benar. Dalam tabel lengkap, setiap baris mewakili satu valuasi, sehingga kolom akhir seluruhnya berisi $S$. Kriteria ini tidak menyatakan bahwa setiap bagian rumus harus salah secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan semua valuasi atom, hitung kolom antara sesuai urutan perangkai, lalu evaluasi kolom utama. Jika setiap baris kolom akhir bernilai $S$, simpulkan bahwa rumus kontradiksi. Jika terdapat setidaknya satu $B$, simpulan itu tidak berlaku. Pastikan jumlah baris mencakup semua kombinasi nilai atom.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\neg(p\lor\neg p)$, baris $(B)$ memberi $p\lor\neg p=B$ dan nilai akhir $S$; baris $(S)$ juga memberi $p\lor\neg p=B$ dan nilai akhir $S$. Kolom akhir $S,S$ membuktikan kontradiksi.</li><li><strong>Latihan 1:</strong> Buat tabel $\neg(p\land q)$ dan tentukan apakah semua nilai akhirnya salah.</li><li><strong>Latihan 2:</strong> Berapa baris diperlukan untuk rumus dengan tiga atom berbeda? Jelaskan kaitannya dengan kelengkapan tabel.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pengujian pada tabel proposisional berhingga dan valuasi dua nilai. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 12.1; Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Kriteria semua baris salah menjadi dasar subbab berikutnya, yang memperlihatkan cara memperoleh nilai kolom akhir dari rumus konkret.</p>
  <h4>Kesalahan umum</h4><p>Menyebut rumus kontradiksi hanya karena satu baris bernilai $S$. Baris lain mungkin bernilai $B$, sehingga pemeriksaan wajib meliputi seluruh valuasi.</p>
  </details>

  <details>
  <summary><h3>B. Contoh rumus kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri kolom-kolom antara untuk dua rumus yang kolom akhirnya selalu salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan evaluasi bertahap tanpa melompati perangkai dalam rumus.</p>
  <h4>Poin bahasan</h4><ul><li>Subrumus dapat dihitung sebelum perangkai terluar.</li><li>Nilai akhir harus diperiksa untuk setiap valuasi atom.</li><li>Alasan kesimpulan dapat ditunjukkan melalui pola kolom.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus kontradiksi adalah rumus yang tidak benar pada valuasi mana pun. Gunakan $B$ untuk benar dan $S$ untuk salah; urutan pasangan nilai di bawah mengikuti urutan baris $(B,B),(B,S),(S,B),(S,S)$ bagi $(p,q)$. Kolom seperti $\neg p$ dan $p\lor q$ merupakan kolom antara, bukan kesimpulan status rumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\varphi=(p\lor q)\land(\neg p\land\neg q)$, kolom $p\lor q$ bernilai $B,B,B,S$, sedangkan $\neg p\land\neg q$ bernilai $S,S,S,B$. Kolom akhir bernilai $S,S,S,S$. Untuk $\psi=(p\to q)\land(p\land\neg q)$, kolom $p\to q$ bernilai $B,S,B,B$, sedangkan $p\land\neg q$ bernilai $S,B,S,S$. Kolom akhir juga $S,S,S,S$. Pada tiap rumus, kedua bagian konjungsi tidak pernah sama-sama benar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Tabel $\varphi$ menghasilkan kolom akhir $S,S,S,S$ pada urutan baris yang dinyatakan; karena itu $\varphi$ kontradiksi.</li><li><strong>Latihan 1:</strong> Susun kolom antara dan kolom akhir untuk $\psi$ dengan urutan baris yang sama.</li><li><strong>Latihan 2:</strong> Tunjukkan baris mana yang membuat $p\land\neg q$ benar, lalu periksa nilai $p\to q$ pada baris itu.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh menggunakan evaluasi tabel, bukan pembuktian sintaktis atau penyederhanaan aljabar logika. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.1; Open Logic Project (2026), Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menjadi bahan untuk latihan membaca kolom akhir dan menyatakan status rumus secara cermat.</p>
  <h4>Kesalahan umum</h4><p>Keliru menghitung implikasi pada baris $(B,S)$ atau menganggap nilai satu konjungsi menentukan nilai seluruh rumus tanpa memeriksa bagian lainnya.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa kolom akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa keputusan status rumus bertumpu pada kolom utama yang lengkap dan tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kolom akhir dari kolom antara serta memeriksa konsistensi hasilnya.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom utama adalah nilai rumus utuh pada setiap baris.</li><li>Kurung dan cakupan perangkai menentukan urutan evaluasi.</li><li>Baris yang berulang atau hilang dapat menghasilkan simpulan palsu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kolom akhir ialah kolom untuk rumus utuh, bukan kolom atom atau subrumus. Untuk $\chi=\neg((p\to q)\lor(q\to p))$, evaluasi kedua implikasi lebih dahulu, kemudian disjungsi, dan terakhir negasi. Pasangan nilai ditulis mengikuti urutan baris $(B,B),(B,S),(S,B),(S,S)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kolom $p\to q$ bernilai $B,S,B,B$, dan kolom $q\to p$ bernilai $B,B,S,B$. Maka kolom $(p\to q)\lor(q\to p)$ bernilai $B,B,B,B$, sehingga kolom akhir $\chi$ bernilai $S,S,S,S$. Untuk memeriksa tabel, cocokkan jumlah baris dengan jumlah atom, pastikan setiap pasangan muncul sekali, lalu cek bahwa operasi terluar diterapkan pada kolom yang benar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\chi$, keempat baris membuat disjungsi di dalam negasi bernilai $B$; negasinya selalu $S$, sehingga $\chi$ kontradiksi.</li><li><strong>Latihan 1:</strong> Tulis nilai kedua kolom implikasi pada setiap baris sebelum menghitung nilai akhir $\chi$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu baris yang hilang menghalangi kesimpulan bahwa kolom akhir seluruhnya salah.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya ialah akurasi tabel, bukan pembahasan kesetaraan rumus secara umum. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.1; Open Logic Project (2026), Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Sesudah kolom akhir terverifikasi, status kontradiksi dapat dinyatakan sebagai kesimpulan yang didukung bukti tabel.</p>
  <h4>Kesalahan umum</h4><p>Membaca kolom subrumus terdalam sebagai kolom akhir, atau mengabaikan negasi terluar sehingga arah nilai benar dan salah terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan status kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan simpulan dari pola kolom akhir tanpa mengklaim lebih dari yang didukung tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis hasil pengujian sebagai pernyataan yang tepat dan membedakan bukti universal dari satu contoh baris.</p>
  <h4>Poin bahasan</h4><ul><li>Semua nilai $S$ pada kolom akhir mendukung status kontradiksi.</li><li>Satu nilai $B$ menunjukkan adanya valuasi pemuas.</li><li>Klaim harus merujuk pada tabel lengkap untuk atom yang relevan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika setiap valuasi membuat $\varphi$ salah, $\varphi$ disebut kontradiksi. Dalam notasi keterpenuhan, tidak ada valuasi yang memenuhi $\varphi$; tabel menyajikan pemeriksaan seluruh kemungkinan nilai atom. Simpulan tidak boleh digeneralisasi ke rumus lain hanya karena bentuknya tampak serupa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan atom yang diuji, tunjukkan bahwa tabel mencakup semua valuasinya, lalu laporkan nilai kolom akhir. Jika seluruh nilainya $S$, simpulkan bahwa rumus tersebut kontradiksi. Jika ada $B$, catat baris itu sebagai saksi bahwa rumus bukan kontradiksi. Bedakan kalimat “ada baris salah” dari “semua baris salah”.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $\theta=(p\land q)\land\neg p$, baris $(B,B),(B,S),(S,B),(S,S)$ memberi nilai akhir berturut-turut $S,S,S,S$. Jadi $\theta$ kontradiksi, karena tidak ada valuasi pada tabel lengkap yang membuatnya benar.</li><li><strong>Latihan 1:</strong> Buat tabel $\eta=(p\lor q)\land\neg p$ dan tulis simpulan statusnya berdasarkan kolom akhir.</li><li><strong>Latihan 2:</strong> Jika kolom akhir suatu rumus memuat $B,S,S$, apakah rumus itu kontradiksi? Nyatakan alasan singkat.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini menyimpulkan status berdasarkan semantik tabel proposisional, bukan membahas sistem pembuktian. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.1; Open Logic Project (2026), Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Kesimpulan status menjadi hasil akhir dari prosedur pengisian tabel yang dilatih pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kontradiksi dari beberapa baris bernilai $S$ tanpa memastikan bahwa tidak ada baris bernilai $B$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengisi tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan pembaca mengisi tabel secara sistematis sebelum menetapkan status rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penentuan baris, kolom antara, kolom akhir, dan simpulan dalam satu prosedur.</p>
  <h4>Poin bahasan</h4><ul><li>Susun valuasi secara teratur agar tidak ada kombinasi yang terlewat.</li><li>Hitung subrumus mengikuti cakupan kurung.</li><li>Periksa kembali kolom akhir sebelum menyatakan kontradiksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua atom berbeda, tabel lengkap memuat empat valuasi. Untuk tiga atom berbeda, tabel memuat delapan valuasi. Nilai rumus pada satu baris diperoleh dengan menggunakan nilai atom pada baris itu saja; baris lain tidak mengubah hasil lokal tersebut. Status global ditentukan setelah semua baris diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Latihan pengisian: untuk $\rho=(p\land q)\lor(\neg p\land r)$, buat delapan baris bagi $(p,q,r)$. Tambahkan kolom $\neg p$, $p\land q$, $\neg p\land r$, lalu kolom akhir $\rho$. Hitung tiap kolom dari kiri ke kanan sesuai subrumusnya. Tandai baris bernilai $B$; jika tidak ada, rumus kontradiksi, sedangkan jika ada, rumus bukan kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\sigma=(p\land q)\land\neg r$, baris $(B,B,B)$ memberi $S$, baris $(B,B,S)$ memberi $B$, dan enam baris lainnya memberi $S$. Karena ada satu $B$, $\sigma$ bukan kontradiksi.</li><li><strong>Latihan 1:</strong> Lengkapi tabel $\rho$ dan tuliskan semua baris yang membuatnya benar.</li><li><strong>Latihan 2:</strong> Lengkapi tabel $\lambda=(p\land\neg q)\land r$ dan tentukan apakah seluruh kolom akhirnya bernilai $S$.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan mencakup rumus dengan paling banyak tiga atom dan tidak menuntut strategi penyederhanaan. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.1; Levin (2024), <em>Discrete Mathematics: An Open Introduction</em>, edisi 3, bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menyiapkan pembaca untuk membedakan kontradiksi dari keterpenuhan, yang keduanya dinilai melalui valuasi tetapi menjawab pertanyaan berbeda.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom akhir sebelum kolom antara, mencampur urutan nilai atom, atau menyimpulkan status dari baris contoh saja.</p>
  </details>

  <details>
  <summary><h3>F. Kontras kontradiksi dan ketakterpenuhan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan istilah kontradiksi dengan ketakterpenuhan dan membedakannya dari sekadar adanya baris salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa kontradiksi merupakan rumus tanpa valuasi pemuas, bukan rumus yang hanya gagal pada sebagian valuasi.</p>
  <h4>Poin bahasan</h4><ul><li>Valuasi pemuas memberi nilai $B$ pada rumus utuh.</li><li>Ketakterpenuhan berarti tidak ada valuasi pemuas.</li><li>Dalam tabel lengkap, ketakterpenuhan tampak sebagai kolom akhir seluruhnya $S$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sebuah valuasi memenuhi rumus jika rumus bernilai $B$ di bawah valuasi itu. Rumus yang tidak dipenuhi oleh valuasi mana pun disebut tidak terpenuhi atau tidak dapat dipenuhi, yakni unsatisfiable. Untuk rumus proposisional dalam kerangka tabel ini, istilah tersebut sejalan dengan kontradiksi. Pernyataan $\Gamma\models\varphi$ menyatakan hubungan konsekuensi semantik, bukan sekadar status satu rumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kolom akhir pada tabel lengkap. Kolom yang berisi sedikitnya satu $B$ menunjukkan adanya valuasi pemuas dan dengan demikian menolak status kontradiksi. Kolom yang hanya berisi $S$ menunjukkan bahwa tidak ada valuasi pemuas. Jangan menyamakan “salah pada valuasi ini” dengan “tidak terpenuhi oleh semua valuasi”.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\mu=(p\land q)\lor(p\land\neg q)$, nilai akhir pada baris $(B,B),(B,S),(S,B),(S,S)$ ialah $B,B,S,S$. Dua baris pertama merupakan valuasi pemuas; jadi $\mu$ bukan kontradiksi dan bukan rumus tak terpenuhi.</li><li><strong>Latihan 1:</strong> Buat tabel $\nu=(p\lor q)\land\neg q$ dan tentukan apakah ada valuasi pemuas.</li><li><strong>Latihan 2:</strong> Terangkan perbedaan antara “ada satu baris salah” dan “tidak ada baris benar”.</li></ul>
  <h4>Batas Cakupan</h4><p>Rujukan utama: Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.18; Magnus &amp; Zach (2023), Bab 12.1. Untuk konteks tabel kebenaran dan keterpenuhan, lihat juga Bab 11, Bab 12.1–12.6, Bab 14, dan Bab 15; Levin (2024), bagian 3.1; Stanford Online High School (2025), bagian 9; Open Logic Project (2026), Definisi 1.13 dan Teorema 1.15.</p>
  <h4>Keterkaitan</h4><p>Bab ini menggunakan hasil tabel untuk menetapkan ada atau tidaknya valuasi pemuas. Pembahasan konsekuensi semantik lebih lanjut dapat memakai notasi $\models$ dengan premis dan simpulan yang dinyatakan jelas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketakterpenuhan berarti rumus salah pada suatu baris tertentu saja. Ketakterpenuhan menuntut kegagalan pada setiap valuasi dalam tabel lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ekuivalensi lewat tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai tabel kebenaran untuk membandingkan nilai dua rumus pada setiap valuasi, lalu menetapkan apakah keduanya ekuivalen secara semantik. Pembahasan berfokus pada cara membaca kolom dan menarik kesimpulan; hukum aljabar ekuivalensi secara penuh menjadi cakupan Buku 06.</p>

  <details>
  <summary><h3>A. Dua rumus sama kolom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kriteria tabel untuk menyatakan dua rumus ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan dua kolom hasil rumus dengan memakai baris valuasi yang sama.</p>
  <h4>Poin bahasan</h4><ul><li>Susun satu baris untuk setiap valuasi variabel yang muncul pada kedua rumus.</li><li>Hitung nilai masing-masing rumus pada setiap baris, dengan urutan sesuai tanda kurung dan prioritas perangkai yang telah dipelajari pada Bab 1–2.</li><li>Kolom identik berarti kedua rumus bernilai sama pada semua valuasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua rumus $\varphi$ dan $\psi$ ekuivalen secara semantik jika keduanya mempunyai nilai yang sama pada setiap valuasi. Notasi $\varphi\equiv\psi$ menyatakan hubungan tersebut. Kesamaan hanya pada beberapa baris belum cukup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat kolom untuk setiap variabel, lalu kolom antara bila diperlukan, dan terakhir kolom $\varphi$ serta $\psi$. Bandingkan dua kolom terakhir dari atas ke bawah. Jika semua pasangan nilainya sama, tulis $\varphi\equiv\psi$; jika ada satu pasangan berbeda, hubungan ekuivalensi gagal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Bandingkan $(p\land q)$ dan $\neg(\neg p\lor\neg q)$. Untuk baris $(B,B)$, nilainya $B,B$; untuk $(B,S)$, $S,S$; untuk $(S,B)$, $S,S$; untuk $(S,S)$, $S,S$. Kolom sama, sehingga $(p\land q)\equiv\neg(\neg p\lor\neg q)$.</li><li><strong>Latihan 1:</strong> Buat tabel untuk membandingkan $p\lor q$ dan $\neg(\neg p\land\neg q)$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa kecocokan pada baris $(B,B)$ saja tidak membuktikan ekuivalensi.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi ekuivalensi pada pengujian nilai melalui tabel, bukan penurunan hukum umum. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.2; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Prosedur ini memakai evaluasi perangkai dari Bab 1–2 dan menjadi dasar contoh hukum De Morgan pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan ekuivalensi dari beberapa baris terpilih. Semua valuasi variabel yang relevan harus diperiksa.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hukum De Morgan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memverifikasi satu hukum De Morgan dengan membandingkan kolom secara menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung tabel dua rumus dan mengidentifikasi kecocokan pada seluruh valuasi.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung nilai bagian dalam sebelum negasi luarnya.</li><li>Gunakan baris valuasi yang sama untuk kedua sisi.</li><li>Bedakan hasil perhitungan tabel dari pembuktian aljabar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam tabel, $B$ menandai benar dan $S$ menandai salah. Ekuivalensi $\varphi\equiv\psi$ berlaku jika kolom nilai $\varphi$ dan $\psi$ sama pada seluruh valuasi. Arti perangkai dasar dirujuk ke Bab 1–2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji $\neg(p\land q)\equiv\neg p\lor\neg q$, hitung kolom $p\land q$, lalu negasikan hasilnya. Di sisi kanan, hitung $\neg p$ dan $\neg q$, kemudian nilai disjungsi. Terakhir, bandingkan kolom akhir.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk urutan baris $(B,B),(B,S),(S,B),(S,S)$, kolom $\neg(p\land q)$ bernilai $S,B,B,B$. Kolom $\neg p\lor\neg q$ juga bernilai $S,B,B,B$. Jadi $\neg(p\land q)\equiv\neg p\lor\neg q$.</li><li><strong>Latihan 1:</strong> Verifikasi $\neg(p\lor q)\equiv\neg p\land\neg q$ dengan tabel.</li><li><strong>Latihan 2:</strong> Tunjukkan kolom antara yang diperlukan untuk menguji hukum pada latihan pertama.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh ini menunjukkan verifikasi satu hukum, bukan daftar atau pembuktian lengkap seluruh hukum ekuivalensi. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.2; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Hasil tabel menyediakan bukti semantik yang dapat dibandingkan dengan manipulasi simbolik pada pembahasan aljabar di Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menegasikan hanya satu bagian atau menghitung negasi sebelum nilai bagian yang dinafikannya tersedia.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa kesamaan tiap baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa satu baris berbeda sudah cukup untuk menggugurkan ekuivalensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu melacak perbedaan nilai dua rumus pada baris tertentu dan menggunakannya sebagai uji penyangkal.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa seluruh valuasi, bukan hanya baris yang mudah dihitung.</li><li>Gunakan kolom antara untuk menemukan sumber perbedaan.</li><li>Satu baris dengan hasil berbeda membuktikan bahwa kolom tidak identik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi menetapkan nilai $B$ atau $S$ kepada setiap variabel. Pasangan hasil yang berbeda, misalnya $(B,S)$, menandai baris penyangkal bagi klaim ekuivalensi. Simbol $\not\equiv$ menyatakan bahwa rumus-rumus tersebut tidak ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris, hitung rumus pertama dan kedua secara terpisah. Jika hasilnya berbeda pada salah satu baris, catat valuasi itu dan simpulkan bukan ekuivalen. Jika tidak ada perbedaan setelah semua baris diperiksa, kedua kolom sama.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Uji $\neg(p\to q)$ dan $p\land\neg q$. Dengan urutan $(B,B),(B,S),(S,B),(S,S)$, kolom $\neg(p\to q)$ bernilai $S,B,S,S$. Kolom $p\land\neg q$ bernilai $S,B,S,S$. Tidak ada baris berbeda, sehingga $\neg(p\to q)\equiv p\land\neg q$.</li><li><strong>Latihan 1:</strong> Buat tabel bagi dua rumus pada contoh dan sertakan kolom $p\to q$.</li><li><strong>Latihan 2:</strong> Berikan alasan mengapa baris yang sama harus dipakai untuk menghitung kedua rumus.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya ialah pemeriksaan baris demi baris dan penggunaan hasil berbeda sebagai penyangkal; pembuktian dengan aturan aljabar tidak dibahas di sini. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.2; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Gagasan penyangkal ini membantu membedakan klaim ekuivalensi yang benar dari klaim yang hanya tampak benar pada valuasi tertentu.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan nilai dua rumus hanya karena keduanya sama pada sebagian besar baris. Ekuivalensi menuntut kecocokan tanpa pengecualian.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan ekuivalensi semantik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan cara menyatakan kesimpulan setelah tabel lengkap diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengubah hasil tabel menjadi pernyataan ekuivalensi atau bukan ekuivalensi dengan alasan yang memadai.</p>
  <h4>Poin bahasan</h4><ul><li>Kesimpulan harus merujuk pada semua valuasi variabel yang relevan.</li><li>Kolom akhir yang sama mendukung ekuivalensi semantik.</li><li>Baris berbeda cukup untuk menolak ekuivalensi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan $\varphi\equiv\psi$ berarti $\varphi$ dan $\psi$ mempunyai nilai kebenaran sama pada setiap valuasi. Relasi $\models$ dipakai untuk konsekuensi semantik; penggunaannya berbeda dari penulisan ekuivalensi antarrumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah valuasi untuk $n$ variabel, yaitu $2^n$. Susun semua baris, evaluasi kedua rumus, lalu bandingkan kolomnya. Nyatakan $\varphi\equiv\psi$ hanya jika seluruh pasangan nilai cocok. Jika ada satu baris berbeda, nyatakan $\varphi\not\equiv\psi$ dan sebutkan baris penyangkal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Bandingkan $p\to q$ dengan $q\to p$. Pada valuasi $p=B,q=S$, $p\to q$ bernilai $S$, sedangkan $q\to p$ bernilai $B$. Maka $p\to q\not\equiv q\to p$.</li><li><strong>Latihan 1:</strong> Temukan baris penyangkal lain untuk klaim pada contoh.</li><li><strong>Latihan 2:</strong> Jelaskan perbedaan kesimpulan $\varphi\equiv\psi$ dan $\varphi\models\psi$.</li></ul>
  <h4>Batas Cakupan</h4><p>Kesimpulan di sini bersifat semantik dan didasarkan pada tabel lengkap. Pembahasan hubungan formal antara ekuivalensi dan konsekuensi dikembangkan lebih lanjut pada bab terkait. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.2; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Pernyataan hasil tabel menjadi titik awal untuk membahas metode pembuktian ekuivalensi yang lebih ringkas.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai $\models$ seolah-olah selalu dapat menggantikan $\equiv$; perhatikan apakah yang dinyatakan adalah konsekuensi satu arah atau kesamaan nilai pada semua valuasi.</p>
  </details>

  <details>
  <summary><h3>E. Batas tabel dibanding pembuktian aljabar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan jaminan dan keterbatasan tabel kebenaran dengan pembuktian aljabar ekuivalensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih tabel untuk pemeriksaan terbatas dan mengenali kapan metode aljabar lebih sesuai.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel memberi prosedur langsung dan pemeriksaan tuntas untuk sejumlah variabel terbatas.</li><li>Jumlah baris bertambah sebagai $2^n$ ketika ada $n$ variabel.</li><li>Manipulasi aljabar dapat menyajikan alasan ringkas tanpa menuliskan semua valuasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan tabel menguji nilai rumus pada seluruh valuasi yang mungkin. Pembuktian aljabar menggunakan hukum ekuivalensi untuk mengubah rumus secara bertahap. Kedua metode dapat mendukung klaim yang sama, tetapi cara penyajiannya berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tabel, tentukan variabel berbeda yang muncul dan siapkan $2^n$ baris. Hitung kolom akhir sampai tuntas. Untuk pembuktian aljabar, terapkan hukum yang telah dibenarkan pada setiap langkah dan nyatakan alasan perubahan. Hukum aljabar ekuivalensi secara penuh adalah milik Buku 06.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(p\lor q)\land\neg p$ dan $q\land\neg p$, urutan baris $(B,B),(B,S),(S,B),(S,S)$ menghasilkan kolom masing-masing $S,S,B,S$ dan $S,S,B,S$. Jadi $(p\lor q)\land\neg p\equiv q\land\neg p$. Tabel ini memeriksa semua empat valuasi, tetapi jumlah baris tumbuh eksponensial.</li><li><strong>Latihan 1:</strong> Hitung jumlah baris tabel bagi rumus yang memuat empat variabel berbeda.</li><li><strong>Latihan 2:</strong> Uraikan perbedaan antara hasil verifikasi tabel dan pembuktian dengan hukum ekuivalensi.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini tidak mengembangkan daftar hukum atau teknik pembuktian aljabar. Hukum aljabar ekuivalensi penuh dibahas dalam Buku 06. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.2; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Hasil bab ini menyiapkan pembaca untuk memakai tabel sebagai pemeriksaan semantik dan beralih ke pembuktian aljabar saat tabel menjadi panjang.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap tabel tidak sah hanya karena panjang, atau menganggap transformasi aljabar benar tanpa alasan pada setiap langkah. Pilih metode sesuai tujuan dan jelaskan dasar kesimpulannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Implikasi logis lewat tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai tabel kebenaran untuk menguji apakah premis menjamin kesimpulan pada setiap valuasi yang relevan. Fokusnya ialah konsekuensi semantik, bukan pengulangan definisi lima perangkai dasar yang telah dibahas pada Bab 1–2. Perhatian khusus diberikan pada perbedaan antara hubungan konsekuensi $\models$ dan perangkai implikasi $\to$.</p>

  <details>
  <summary><h3>A. Baris benar premis membuat kesimpulan benar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara membaca baris tabel untuk menguji validitas argumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menjelaskan konsekuensi logis dengan memeriksa semua valuasi yang membuat setiap premis benar, lalu memastikan kesimpulan juga benar pada baris-baris itu.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom premis dan kolom kesimpulan menyatakan nilai rumus pada setiap valuasi.</li><li>Argumen valid jika tidak ada baris dengan semua premis benar dan kesimpulan salah.</li><li>Baris yang premisnya tidak semuanya benar tidak membantah konsekuensi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan premis $\Gamma$ dan kesimpulan $\varphi$, $\Gamma\models\varphi$ berarti setiap valuasi yang membuat semua anggota $\Gamma$ benar juga membuat $\varphi$ benar. Di sini benar ditulis $B$, salah ditulis $S$, dan $v$ menyatakan valuasi. Jika ada satu valuasi yang membuat semua premis benar tetapi kesimpulan salah, konsekuensi itu tidak berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat satu baris untuk setiap valuasi atom yang berbeda. Evaluasi setiap premis dan kesimpulan menurut urutan perangkai, lalu tandai baris yang seluruh premisnya bernilai $B$. Periksa kesimpulan hanya pada baris terpilih. Kesimpulan yang selalu bernilai $B$ pada baris terpilih memenuhi uji konsekuensi; jika tidak ada baris terpilih, tidak ditemukan penyangkal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Uji $p\to q, q\to r \models p\to r$. Pada baris $p=B,q=B,r=B$, ketiga rumus bernilai $B$. Pada $p=B,q=B,r=S$, premis kedua bernilai $S$. Pada $p=B,q=S,r=B$ dan $p=B,q=S,r=S$, premis pertama bernilai $S$. Pada semua baris dengan $p=S$, kesimpulan $p\to r$ bernilai $B$. Jadi tidak ada baris dengan kedua premis $B$ dan kesimpulan $S$, sehingga konsekuensi berlaku.</li><li><strong>Latihan 1:</strong> Susun tabel untuk $p\land q \models q$ dan tandai baris yang premisnya benar.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa baris dengan premis salah tidak menjadi penyangkal bagi $\Gamma\models\varphi$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi uji validitas pada tabel proposisional hingga dan konsekuensi semantik. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4–12.6; Open Logic Project (2026), Definisi 1.13 dan Teorema 1.15.</p>
  <h4>Keterkaitan</h4><p>Prosedur ini menerapkan evaluasi rumus yang dipelajari sebelumnya. Untuk latar tabel kebenaran, lihat Magnus &amp; Zach, Bab 11 dan Bab 12.1–12.3; Levin (2024), bagian 3.1; serta Stanford Online High School (2025), bagian 9.</p>
  <h4>Kesalahan umum</h4><p>Jangan menuntut kesimpulan benar pada semua baris tanpa memperhatikan premis. Jangan pula menganggap satu baris dengan premis salah sebagai bukti bahwa argumen tidak valid. Yang menentukan ialah baris dengan seluruh premis benar.</p>
  </details>

  <details>
  <summary><h3>B. Contoh implikasi logis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembuktian konsekuensi dengan mengidentifikasi baris relevan pada tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menguji argumen sederhana dan menghubungkan pola baris tabel dengan alasan mengapa premis menjamin kesimpulan.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa semua kombinasi nilai atom sebelum menyimpulkan validitas.</li><li>Pada silogisme disjungtif, premis disjungsi menuntut setidaknya satu disjungsi benar.</li><li>Premis negasi meniadakan salah satu kemungkinan tersebut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Argumen dengan premis $\Gamma$ dan kesimpulan $\varphi$ valid secara semantik apabila $\Gamma\models\varphi$. Simbol $\models$ menghubungkan sekumpulan premis dengan kesimpulan; ia bukan perangkai di dalam satu rumus. Tabel membantu menunjukkan apakah terdapat valuasi yang memenuhi premis namun menggagalkan kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji dua premis, evaluasi keduanya lebih dahulu pada setiap baris. Pada baris yang membuat semua premis bernilai $B$, catat nilai kesimpulan. Dalam silogisme disjungtif, jika $p\lor q$ benar dan $\neg p$ benar, maka $p$ salah; agar disjungsi tetap benar, $q$ harus benar. Langkah ini berlaku pada setiap baris yang memenuhi premis.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Uji $p\lor q, \neg p \models q$. Untuk $(p,q)=(B,B)$, premis $\neg p$ salah. Untuk $(B,S)$, kedua premis salah. Untuk $(S,B)$, kedua premis benar dan kesimpulan $q$ benar. Untuk $(S,S)$, premis $p\lor q$ salah. Satu-satunya baris yang memenuhi semua premis juga memenuhi kesimpulan, jadi konsekuensi berlaku.</li><li><strong>Latihan 1:</strong> Uji $p\lor q, \neg q \models p$ dengan daftar empat valuasi.</li><li><strong>Latihan 2:</strong> Nyatakan baris mana yang memenuhi kedua premis dalam $p\lor q, \neg p \models q$.</li></ul>
  <h4>Batas Cakupan</h4><p>Silogisme disjungtif dibahas di sini sebagai pola yang diperiksa melalui tabel, bukan sebagai kajian sistem pembuktian formal. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4–12.6; Open Logic Project (2026), Teorema 1.15 dan Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan tabel kebenaran dan gagasan konsekuensi yang menjadi pokok Bab 12.4–12.6 Magnus &amp; Zach. Perbandingan dengan notasi lain dapat dilihat pada Open Logic Project, Definisi 1.13 dan 1.18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa $q$ benar hanya karena salah satu premisnya benar. Kesimpulan dijamin oleh gabungan kedua premis. Periksa juga bahwa $\neg p$ benar berarti $p$ salah, bukan bahwa $p$ tidak memiliki nilai.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa baris penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan satu valuasi penyangkal untuk menunjukkan bahwa konsekuensi yang diajukan tidak berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat membantah klaim konsekuensi dengan menemukan baris yang membuat seluruh premis benar dan kesimpulan salah, serta mengenali pola sesat pikir afirmasi konsekuen.</p>
  <h4>Poin bahasan</h4><ul><li>Satu baris penyangkal cukup untuk membuktikan bahwa konsekuensi tidak berlaku.</li><li>Kesamaan nilai pada satu rumus tidak otomatis menentukan nilai atom tertentu.</li><li>Afirmasi konsekuen keliru membalik arah penalaran dari implikasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi penyangkal bagi $\Gamma\models\varphi$ ialah valuasi yang membuat setiap premis dalam $\Gamma$ bernilai $B$ dan $\varphi$ bernilai $S$. Keberadaan valuasi seperti itu memastikan bahwa $\Gamma\not\models\varphi$. Simbol ini menyatakan kegagalan hubungan konsekuensi, bukan nilai salah suatu rumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari penyangkal, tetapkan kesimpulan bernilai $S$, lalu cari nilai atom yang membuat semua premis bernilai $B$. Jika berhasil, catat valuasinya dan hitung ulang setiap rumus untuk memastikan. Jika semua kemungkinan diperiksa dan tidak ada baris demikian, klaim konsekuensi tidak terbantahkan oleh tabel tersebut.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Periksa $p\to q, q \not\models p$. Ambil $v(p)=S$ dan $v(q)=B$. Maka $v(p\to q)=B$ karena anteseden salah, dan premis $q$ bernilai $B$, sedangkan kesimpulan $p$ bernilai $S$. Jadi valuasi ini adalah penyangkal. Bentuk argumen tersebut merupakan afirmasi konsekuen yang tidak valid.</li><li><strong>Latihan 1:</strong> Cari valuasi penyangkal untuk $p\to q, q \not\models p\land q$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa nilai $q=B$ tidak cukup untuk menyimpulkan $p=B$ dari $p\to q$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kegagalan konsekuensi melalui valuasi, bukan klasifikasi lengkap semua kekeliruan informal. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4–12.6; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Baris penyangkal merupakan pasangan penting bagi uji validitas pada subbab A. Kajian lebih lanjut mengenai ekuivalensi dan sifat rumus terkait dapat ditautkan ke Magnus &amp; Zach, Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap bahwa dari implikasi yang benar dan konsekuen yang benar, anteseden pasti benar. Implikasi dapat benar ketika antesedennya salah. Pastikan pula nilai kesimpulan memang $S$ pada valuasi yang dipakai.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan hubungan konsekuensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum hasil tabel menjadi klaim konsekuensi atau kegagalannya secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menuliskan kesimpulan setelah pemeriksaan tabel, membedakan hasil valid dari hasil tidak valid, dan memberikan dasar berupa pola baris yang relevan.</p>
  <h4>Poin bahasan</h4><ul><li>Konsekuensi berlaku jika tidak ada baris penyangkal.</li><li>Kesimpulan harus menyebutkan kondisi semua premis bernilai benar.</li><li>Ketidakberlakuan konsekuensi dibuktikan dengan satu valuasi eksplisit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penulisan $\Gamma\models\varphi$ merangkum temuan bahwa setiap valuasi yang memenuhi semua premis juga memenuhi kesimpulan. Penulisan $\Gamma\not\models\varphi$ merangkum adanya valuasi penyangkal. Hubungan tersebut ditentukan oleh nilai kebenaran rumus, bukan oleh kemiripan kata atau bentuk kalimat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah mengisi tabel, tulis satu dari dua laporan. Jika setiap baris dengan seluruh premis bernilai $B$ juga memberi kesimpulan $B$, nyatakan konsekuensi berlaku. Jika ditemukan baris dengan semua premis $B$ dan kesimpulan $S$, nyatakan konsekuensi tidak berlaku serta cantumkan valuasi tersebut. Jika tidak ada baris yang memenuhi semua premis, tidak ada penyangkal; konsekuensi berlaku secara vakum.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Uji $p\land q \models p$. Pada empat valuasi $(B,B),(B,S),(S,B),(S,S)$, premis $p\land q$ hanya benar pada $(B,B)$. Di baris itu kesimpulan $p$ benar. Tiga baris lain tidak memenuhi premis, sehingga tidak menjadi penyangkal. Maka konsekuensi berlaku.</li><li><strong>Latihan 1:</strong> Uji $p\land q \models q$ dan tuliskan alasan dalam satu kalimat.</li><li><strong>Latihan 2:</strong> Untuk suatu argumen tidak valid, catat valuasi penyangkal dan nilai setiap premis serta kesimpulannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Kesimpulan subbab ini berupa laporan semantik berdasarkan tabel hingga; pembuktian sintaktis formal tidak dikembangkan. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4–12.6; Open Logic Project (2026), Definisi 1.13, Teorema 1.15, dan Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Pembahasan ini menyiapkan pembedaan antara konsekuensi dan implikasi pada subbab E. Untuk cakupan lebih luas mengenai rumus dan hubungan logis, rujuk Magnus &amp; Zach, Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis bahwa argumen tidak valid hanya karena kesimpulannya salah pada suatu baris. Baris tersebut harus membuat semua premis benar. Sebaliknya, jangan menyebut argumen valid tanpa menilai seluruh baris yang memenuhi premis.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan simbol konsekuensi dan implikasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan hubungan antarrumus dari perangkai yang membentuk satu rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menjelaskan bahwa $\models$ menyatakan konsekuensi semantik, sedangkan $\to$ adalah perangkai di dalam rumus, lalu menghindari pertukaran kedua simbol tersebut.</p>
  <h4>Poin bahasan</h4><ul><li>$\varphi\to\psi$ adalah satu rumus yang dapat dievaluasi pada suatu valuasi.</li><li>$\varphi\models\psi$ menyatakan bahwa setiap valuasi yang membuat $\varphi$ benar juga membuat $\psi$ benar.</li><li>Untuk satu premis, konsekuensi semantik berkaitan dengan validitas implikasi, tetapi notasinya tetap memiliki fungsi berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Simbol $\to$ menghubungkan dua rumus sebagai bagian dari rumus yang lebih besar; hasilnya memiliki nilai kebenaran pada tiap valuasi. Simbol $\models$ menyatakan hubungan konsekuensi antara premis dan kesimpulan, sehingga bukan perangkai dalam rumus. Dengan demikian, tabel menguji rumus berimplikasi, sedangkan klaim konsekuensi merangkum perilakunya pada semua valuasi yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu premis $\varphi$, $\varphi\models\psi$ berlaku tepat ketika tidak ada valuasi yang membuat $\varphi$ benar dan $\psi$ salah. Kondisi itu setara dengan validitas rumus $\varphi\to\psi$, yakni rumus tersebut benar pada semua valuasi. Kesetaraan pengujian ini tidak menjadikan $\models$ dan $\to$ simbol yang dapat saling menggantikan: yang satu menyatakan hubungan, yang lain membentuk rumus.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Bandingkan $p\land q \models p$ dengan rumus $(p\land q)\to p$. Pada valuasi $p=B,q=B$, rumus implikasi bernilai $B$. Pada tiga valuasi lain, anteseden bernilai $S$, sehingga implikasi juga bernilai $B$. Jadi implikasi benar pada semua baris dan klaim konsekuensi berlaku, tetapi kedua notasi tetap menyatakan hal yang berbeda.</li><li><strong>Latihan 1:</strong> Jelaskan perbedaan jenis ekspresi antara $p\to q$ dan $p\models q$.</li><li><strong>Latihan 2:</strong> Uji dengan tabel apakah $p\lor q \models p$ berlaku, lalu tulis satu valuasi penyangkal jika ada.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada konsekuensi semantik dan implikasi material dalam logika proposisional. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4–12.6; Open Logic Project (2026), Definisi 1.13, Teorema 1.15, dan Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ini melengkapi prosedur tabel di seluruh bab dan menjadi prasyarat untuk pembahasan hubungan rumus lebih lanjut. Rujukan terkait: Magnus &amp; Zach, Bab 11, Bab 12.1–12.6, Bab 14, dan Bab 15; Levin (2024), bagian 3.1; Stanford Online High School (2025), bagian 9.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyisipkan $\models$ sebagai perangkai dalam rumus atau membaca $\to$ sebagai klaim bahwa suatu kesimpulan mengikuti premis. Bedakan pula “benar pada semua valuasi” dari “benar pada semua baris dengan premis benar”.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Konsistensi kumpulan rumus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji apakah beberapa rumus proposisional dapat benar serentak pada satu valuasi. Fokusnya ialah membaca baris tabel kebenaran sebagai saksi konsistensi atau sebagai bukti bahwa tidak ada saksi; pembahasan tidak mengulang definisi perangkai dasar dari Bab 1–2.</p>
  <details>
  <summary><h3>A. Mencari baris yang memenuhi semua</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan pencarian valuasi yang membuat setiap anggota kumpulan rumus bernilai benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan konsistensi kumpulan rumus melalui tabel kebenaran dan menjelaskan fungsi baris saksi.</p>
  <h4>Poin bahasan</h4><ul><li>Daftar semua valuasi untuk variabel yang muncul.</li><li>Nilai setiap rumus pada setiap baris, bukan hanya rumus terakhir.</li><li>Satu baris dengan semua nilai $B$ sudah cukup menjadi saksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kumpulan $\Gamma$ konsisten jika ada valuasi $v$ yang memenuhi setiap rumus di dalamnya. Baris saksi memuat nilai variabel yang menentukan valuasi tersebut; rumus yang tidak semuanya bernilai $B$ pada suatu baris tidak menggugurkan konsistensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk variabel $n$, susun $2^n$ baris. Tambahkan kolom bagi setiap anggota $\Gamma$, lalu cari baris yang semua kolom itu bernilai $B$. Jika ada, laporkan valuasi saksi; jika tidak ada, kumpulan tak konsisten.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\Gamma=\{p\to q,\neg p\lor\neg q\}$, baris $(p,q)=(S,B)$ memberi $p\to q=B$ dan $\neg p\lor\neg q=B$. Jadi $\Gamma$ konsisten, dengan saksi $(S,B)$.</li><li><strong>Latihan 1:</strong> Cari saksi untuk $\{p\to q,q\}$.</li><li><strong>Latihan 2:</strong> Uji apakah $\{p,\neg q\}$ konsisten.</li></ul>
  <h4>Batas Cakupan</h4><p>Gunakan tabel hingga untuk rumus proposisional. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.3, tentang keterpenuhan bersama; Bab 11 dan Bab 12.1–12.2 untuk tabel kebenaran.</p>
  <h4>Keterkaitan</h4><p>Gagasan baris saksi menerapkan pengertian keterpenuhan rumus dari Bab 5 dan menjadi dasar keputusan pada Subbab B–F.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan tak konsisten hanya karena suatu baris gagal memenuhi semua rumus. Yang diperiksa ialah seluruh baris, sebab satu saksi sudah memadai.</p>
  </details>
  <details>
  <summary><h3>B. Contoh dua rumus konsisten</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa dua rumus dapat sama-sama benar pada satu valuasi meskipun bentuknya berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji keterpenuhan bersama dua rumus dan menuliskan saksi secara eksplisit.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai kedua rumus pada valuasi yang sama.</li><li>Pastikan saksi memenuhi kedua rumus, bukan salah satunya saja.</li><li>Bedakan konsistensi pasangan rumus dari kesetaraan logisnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pasangan $\{\varphi,\psi\}$ konsisten apabila terdapat valuasi $v$ dengan $v(\varphi)=B$ dan $v(\psi)=B$. Urutan penulisan anggota kumpulan tidak mengubah uji tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kolom untuk kedua rumus, lalu cari satu baris yang menghasilkan pasangan nilai $(B,B)$. Bila ditemukan, catat nilai semua variabel pada baris itu sebagai saksi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Ambil $\Gamma=\{p\to(q\lor r),\neg q\lor r\}$. Pada $(p,q,r)=(B,S,B)$, rumus pertama bernilai $B\to(S\lor B)=B$, dan rumus kedua bernilai $B\lor B=B$. Maka kumpulan konsisten.</li><li><strong>Latihan 1:</strong> Tentukan apakah $\{p\lor r,\neg p\lor r\}$ konsisten dan berikan saksi.</li><li><strong>Latihan 2:</strong> Uji $\{p\to q,\neg q\}$ dan tuliskan satu valuasi yang memenuhi keduanya, jika ada.</li></ul>
  <h4>Batas Cakupan</h4><p>Contoh memakai evaluasi langsung, tanpa penyederhanaan aljabar logis. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.3; Open Logic Project (2026), Definisi 1.13 dan Teorema 1.15.</p>
  <h4>Keterkaitan</h4><p>Contoh ini menerapkan prosedur Subbab A. Kesetaraan logis dibahas sebagai topik terkait, tetapi bukan syarat agar dua rumus konsisten.</p>
  <h4>Kesalahan umum</h4><p>Jangan menggabungkan nilai dari baris berbeda. Kedua rumus harus bernilai $B$ pada valuasi yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Contoh himpunan tak konsisten</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan bagaimana kendala dari beberapa rumus dapat meniadakan semua kemungkinan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketakkonsistenan dengan menurunkan pertentangan, bukan hanya menyebut tidak ditemukan saksi.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa konsekuensi rumus secara bersama.</li><li>Gunakan implikasi untuk menghubungkan variabel.</li><li>Pastikan argumen menutup seluruh kemungkinan valuasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kumpulan tak konsisten jika tidak ada valuasi yang memberi nilai $B$ kepada seluruh anggotanya. Untuk pembuktian, dapat ditunjukkan bahwa andaian terpenuhinya semua anggota memaksa satu rumus bernilai $S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil rumus yang membatasi nilai variabel, telusuri akibatnya pada anggota lain, lalu cari konflik. Verifikasi bahwa konflik berlaku untuk setiap kemungkinan, bukan hanya untuk satu baris contoh.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\Gamma=\{p\to q,q\to r,p\land\neg r\}$, anggota ketiga memaksa $p=B$ dan $r=S$. Dari $p\to q$ diperoleh $q=B$, sedangkan $q\to r$ dengan $q=B$ memaksa $r=B$. Ini bertentangan dengan $r=S$, jadi tidak ada saksi dan $\Gamma$ tak konsisten.</li><li><strong>Latihan 1:</strong> Uji konsistensi $\{p\to r,r\to s,p,\neg s\}$.</li><li><strong>Latihan 2:</strong> Tentukan apakah $\{p\lor q,\neg p,\neg q\}$ tak konsisten; jelaskan alasannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Bukti memakai aturan evaluasi tabel untuk implikasi dan konjungsi. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.3; Open Logic Project (2026), Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi pencarian saksi pada A: ketiadaan saksi dibuktikan dengan konflik yang mencakup semua baris.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa $\{p\leftrightarrow q,\neg p\lor\neg q,p\lor q\}$ konsisten dari satu pembacaan parsial. Dua rumus terakhir memaksa tepat satu variabel benar, sedangkan rumus pertama memaksa nilainya sama; kumpulan itu tak konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan status konsistensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum cara menyampaikan keputusan konsistensi dengan bukti positif atau negatif yang memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kesimpulan yang menyatakan status kumpulan, dasar keputusan, serta saksi atau alasan ketiadaan saksi.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk konsistensi, sertakan valuasi saksi.</li><li>Untuk ketakkonsistenan, jelaskan bahwa semua baris gagal atau tunjukkan konflik umum.</li><li>Batasi kesimpulan pada kumpulan dan variabel yang diuji.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai rumus pada valuasi ditulis $v(\varphi)$. Kumpulan $\Gamma$ konsisten tepat ketika ada $v$ yang membuat setiap $\varphi\in\Gamma$ bernilai $B$; selain itu, $\Gamma$ tak konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung semua baris untuk variabel dalam $\Gamma$. Catat baris dengan semua nilai $B$, jika ada. Jika tidak ada, nyatakan bahwa setiap baris menggagalkan setidaknya satu anggota. Pemeriksaan aljabar dapat menjadi bukti ringkas bila kesetaraan langkahnya jelas.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\Gamma=\{p\lor(q\land r),\neg q\lor r\}$, valuasi $(p,q,r)=(B,B,S)$ memberi $p\lor(q\land r)=B\lor(B\land S)=B$ dan $\neg q\lor r=S\lor S=S$. Baris ini bukan saksi; namun $(B,S,S)$ memberi $B$ dan $B$, sehingga $\Gamma$ konsisten dengan saksi tersebut.</li><li><strong>Latihan 1:</strong> Berikan kesimpulan lengkap untuk $\{p\leftrightarrow r,\neg p\lor r\}$.</li><li><strong>Latihan 2:</strong> Nyatakan status $\{p,\neg p\}$ dan dukung dengan evaluasi.</li></ul>
  <h4>Batas Cakupan</h4><p>Kesimpulan berlaku dalam semantik proposisional klasik dan untuk kumpulan rumus yang dinyatakan. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.3 dan Bab 12.4–12.6.</p>
  <h4>Keterkaitan</h4><p>Ketepatan pelaporan menghubungkan tabel kebenaran dengan pembuktian semantik; topik konsekuensi logis menjadi pengembangan berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Hasil pada beberapa baris yang dipilih tidak cukup untuk menyatakan tak konsisten. Untuk keputusan negatif, seluruh kemungkinan harus tercakup.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji konsistensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan latihan bertahap untuk membangun kebiasaan memilih metode dan menyajikan bukti yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih evaluasi kumpulan rumus dengan tabel, saksi, dan penalaran berbasis kendala.</p>
  <h4>Poin bahasan</h4><ul><li>Hitung variabel berbeda sebelum menentukan jumlah baris.</li><li>Pilih valuasi calon saksi, kemudian uji setiap anggota.</li><li>Jika tidak ada saksi, tuliskan alasan yang menutup semua pilihan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi ditulis sebagai tupel nilai variabel sesuai urutan yang disebutkan, misalnya $(p,q,r)=(B,S,B)$. Tupel hanya menjadi saksi jika evaluasi seluruh anggota kumpulan menghasilkan $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Latihan dapat dimulai dengan tabel penuh untuk kumpulan kecil. Setelah terampil, gunakan syarat dari rumus untuk mengurangi kemungkinan, lalu verifikasi saksi atau pertentangan dengan evaluasi langsung.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\Gamma=\{p\lor(q\land r),\neg q\lor r\}$, $(p,q,r)=(S,S,B)$ menghasilkan $S\lor(S\land B)=S$ pada rumus pertama, jadi bukan saksi. Valuasi $(B,S,B)$ memberi $B\lor(S\land B)=B$ dan $B\lor B=B$; jadi konsisten.</li><li><strong>Latihan 1:</strong> Uji $\{p\to r,q\lor r,\neg p\}$ dan catat saksi jika ada.</li><li><strong>Latihan 2:</strong> Uji $\{p\lor q,\neg p\lor r,\neg q,\neg r\}$ dengan tabel atau penalaran setara.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan berfokus pada semantik dan tidak menuntut pembuktian sistem formal. Rujukan utama: Levin (2024), bagian 3.1; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Latihan memperkuat prosedur A–D dan menyiapkan pembahasan konjungsi kumpulan pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghentikan pemeriksaan setelah rumus pertama atau menyamakan nilai tupel dengan nilai rumus. Evaluasi tiap anggota secara terpisah pada valuasi yang sama.</p>
  </details>
  <details>
  <summary><h3>F. Hubungan konsistensi dan keterpenuhan konjungsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan keterpenuhan bersama suatu kumpulan dengan keterpenuhan konjungsi yang anggotanya digabungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa menguji konsistensi kumpulan berhingga setara dengan menguji keterpenuhan konjungsinya.</p>
  <h4>Poin bahasan</h4><ul><li>Gabungkan anggota kumpulan menjadi satu konjungsi.</li><li>Satu valuasi memenuhi konjungsi tepat ketika memenuhi semua anggotanya.</li><li>Perhatikan bahwa hubungan ini langsung berlaku untuk kumpulan berhingga.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\Gamma=\{\varphi_1,\ldots,\varphi_n\}$, konjungsinya dapat ditulis $\varphi_1\land\cdots\land\varphi_n$. Kumpulan konsisten jika dan hanya jika konjungsi tersebut terpenuhi oleh suatu valuasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun konjungsi semua anggota, lalu evaluasi pada tiap baris. Nilai konjungsi adalah $B$ tepat pada baris ketika setiap kolom anggota bernilai $B$. Dengan demikian, baris saksi konjungsi juga saksi konsistensi kumpulan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\Gamma=\{p\to q,\neg p\lor r\}$, konjungsi $\bigl((p\to q)\land(\neg p\lor r)\bigr)$ bernilai $B$ pada $(p,q,r)=(B,B,B)$: kedua bagiannya bernilai $B$. Maka $\Gamma$ konsisten.</li><li><strong>Latihan 1:</strong> Tulis konjungsi untuk $\{p\lor r,\neg q\}$, lalu cari saksi keterpenuhannya.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa konjungsi $\bigl((p\to q)\land p\land\neg q\bigr)$ tidak terpenuhi pada valuasi mana pun.</li></ul>
  <h4>Batas Cakupan</h4><p>Pernyataan menggunakan konjungsi berhingga dan semantik klasik. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.3 dan Bab 14–15; Open Logic Project (2026), Definisi 1.13, Teorema 1.15, dan Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Hasil ini merangkum seluruh bab: mencari baris untuk konjungsi sama dengan mencari baris yang memenuhi setiap anggota kumpulan.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca konjungsi sebagai pilihan salah satu anggota. Semua anggota harus bernilai $B$ pada satu valuasi yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel kebenaran argumen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan tabel kebenaran untuk menilai hubungan premis dan kesimpulan suatu argumen, bukan untuk mengulang definisi lengkap perangkai dasar yang telah dibahas pada Bab 1–2. Fokusnya ialah menentukan apakah ada valuasi yang membuat semua premis benar dan kesimpulan salah. Kajian argumen lanjutan menjadi cakupan Buku 32.</p>
  <details>
  <summary><h3>A. Premis dan kesimpulan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara membaca bentuk argumen sebagai kumpulan premis yang diarahkan pada suatu kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali premis, kesimpulan, dan bentuk simbolis argumen agar dapat diuji dengan tabel kebenaran.</p>
  <h4>Poin bahasan</h4><ul><li>Premis menyatakan alasan yang diajukan; kesimpulan menyatakan hal yang hendak didukung.</li><li>Simbol $\therefore$ memisahkan premis dari kesimpulan dan bukan perangkai dalam rumus.</li><li>Urutan premis tidak mengubah syarat validitas, tetapi setiap premis harus diperiksa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Argumen berbentuk $\Gamma \therefore C$, dengan $\Gamma$ himpunan atau daftar premis dan $C$ kesimpulan. Misalnya, $\Gamma=\{p\to q,\neg q\}$ dan $C=\neg p$. Valuasi $v$ memenuhi premis jika setiap anggota $\Gamma$ bernilai $B$ di bawah $v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kolom untuk semua variabel dan rumus premis serta kesimpulan. Daftar seluruh valuasi, lalu tandai baris saat semua premis bernilai $B$. Penilaian argumen bergantung pada baris-baris tersebut, bukan pada banyaknya premis yang tampak meyakinkan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $p\to q,\neg q \therefore \neg p$, valuasi $(p,q)=(S,S)$ membuat kedua premis benar ($S\to S=B$ dan $\neg S=B$) serta kesimpulan $\neg p=B$ benar. Pada $(B,B)$ premis kedua salah; pada $(B,S)$ premis pertama salah ($B\to S=S$); pada $(S,B)$ premis kedua salah. Tidak ada baris dengan semua premis benar dan kesimpulan salah.</li><li><strong>Latihan 1:</strong> Simbolkan argumen “Jika hujan, jalan basah; hujan; jadi jalan basah.”</li><li><strong>Latihan 2:</strong> Tentukan premis dan kesimpulan dalam argumen bersimbol yang diberikan.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas struktur argumen proposisional dan notasinya, bukan analisis argumen bahasa alami yang mendalam. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Bab 1–2 memperkenalkan perangkai yang dipakai dalam rumus. Selanjutnya, Subbab B membatasi pemeriksaan pada baris ketika seluruh premis benar. Lihat pula Magnus &amp; Zach, Bab 11, Bab 12 (bagian 12.1–12.6), Bab 14 dan Bab 15; Open Logic Project (2026), Definisi 1.13, Teorema 1.15, Definisi 1.18; Stanford Online High School (2025), bagian 9.</p>
  <h4>Kesalahan umum</h4><p>Jangan memperlakukan $\therefore$ sebagai perangkai logis di dalam satu rumus. Jangan pula menyamakan premis dengan kesimpulan atau mengira bahwa kesimpulan benar pada satu baris saja sudah membuktikan validitas.</p>
  </details>
  <details>
  <summary><h3>B. Baris premis benar semua</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan pemeriksaan pada valuasi yang membuat setiap premis bernilai benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan baris relevan dalam tabel dan menjelaskan mengapa baris dengan premis yang salah tidak menjadi penyangkal validitas.</p>
  <h4>Poin bahasan</h4><ul><li>Baris relevan memenuhi semua premis sekaligus.</li><li>Jika tidak ada baris relevan, tidak terdapat contoh tandingan terhadap validitas.</li><li>Kesimpulan harus benar pada setiap baris relevan agar argumen valid.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk argumen $\Gamma\therefore C$, baris relevan adalah valuasi $v$ dengan $v(P)=B$ untuk setiap $P\in\Gamma$. Secara semantik, $\Gamma\models C$ berarti tidak ada valuasi yang memenuhi semua anggota $\Gamma$ sementara membuat $C$ salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi tabel lengkap, lalu saring baris berdasarkan kolom premis: pertahankan hanya baris yang setiap kolom premisnya bernilai $B$. Periksa kolom kesimpulan pada baris tersisa. Jika semuanya $B$, argumen valid; jika ada $S$, baris itu menjadi penyangkal.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pertimbangkan $r\land s,\ s\to t \therefore t$. Baris $(r,s,t)=(B,B,B)$ membuat kedua premis dan kesimpulan benar. Jika $t=S$, premis $s\to t$ hanya dapat benar bila $s=S$, tetapi saat itu premis $r\land s$ salah. Jadi setiap baris dengan kedua premis benar memiliki $t=B$.</li><li><strong>Latihan 1:</strong> Buat tabel untuk $a\land b \therefore b$ dan tandai baris relevan.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa baris dengan salah satu premis bernilai $S$ tidak membantah validitas.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya hanya penyaringan baris tabel untuk argumen proposisional hingga. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Subbab A memperkenalkan bentuk argumen; Subbab C membalik pencarian dengan mencari kesimpulan salah. Untuk konteks lebih luas, lihat Magnus &amp; Zach, Bab 11, Bab 12 (12.1–12.6), Bab 14 dan Bab 15; Open Logic Project (2026), Definisi 1.13, Teorema 1.15, Definisi 1.18; Stanford Online High School (2025), bagian 9.</p>
  <h4>Kesalahan umum</h4><p>Jangan memeriksa kesimpulan pada baris yang sudah gagal memenuhi suatu premis seolah-olah baris itu dapat membatalkan argumen. Jangan menyimpulkan bahwa argumen tidak valid hanya karena tabel memiliki baris dengan kesimpulan salah.</p>
  </details>
  <details>
  <summary><h3>C. Mencari baris kesimpulan salah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai pencarian penyangkal untuk menguji validitas tanpa salah membaca baris tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan valuasi yang membuat semua premis benar dan kesimpulan salah, atau memastikan bahwa valuasi semacam itu tidak ada.</p>
  <h4>Poin bahasan</h4><ul><li>Satu baris penyangkal cukup untuk membuktikan argumen tidak valid.</li><li>Ketiadaan baris penyangkal dalam tabel lengkap membuktikan validitas.</li><li>Untuk kesimpulan negasi, nilai salah berarti proposisi di dalamnya benar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penyangkal argumen $\Gamma\therefore C$ ialah valuasi $v$ yang memenuhi $v(P)=B$ untuk setiap $P\in\Gamma$ dan $v(C)=S$. Karena $\models$ menyatakan konsekuensi semantik, $\Gamma\models C$ tepat ketika penyangkal seperti itu tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menetapkan kesimpulan bernilai $S$, kemudian cari nilai variabel yang dapat membuat semua premis bernilai $B$. Jika berhasil, argumen tidak valid. Jika tidak berhasil setelah seluruh valuasi diperiksa, argumen valid. Cara ini setara dengan menyaring tabel lengkap.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk argumen $p\lor q,\ p \therefore \neg q$, tetapkan $(p,q)=(B,B)$. Maka $p\lor q=B$ dan $p=B$, sedangkan $\neg q=S$. Jadi $(B,B)$ adalah penyangkal dan argumen tidak valid.</li><li><strong>Latihan 1:</strong> Uji $u\to v,\ u \therefore v$ dengan pencarian penyangkal.</li><li><strong>Latihan 2:</strong> Cari valuasi penyangkal, jika ada, untuk $m\lor n,\ \neg m \therefore n$.</li></ul>
  <h4>Batas Cakupan</h4><p>Pencarian dibatasi pada tabel kebenaran proposisional; teknik pembuktian formal tidak dikembangkan di sini. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Subbab B menjelaskan baris relevan; metode penyangkal menguji baris relevan yang sekaligus membuat kesimpulan salah. Rujukan terkait: Magnus &amp; Zach, Bab 11, Bab 12 (12.1–12.6), Bab 14 dan Bab 15; Open Logic Project (2026), Definisi 1.13, Teorema 1.15, Definisi 1.18; Stanford Online High School (2025), bagian 9.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap baris dengan kesimpulan salah sebagai penyangkal sebelum memeriksa seluruh premis. Jangan pula menganggap satu valuasi yang gagal menjadi penyangkal membuktikan validitas; semua kemungkinan harus tercakup.</p>
  </details>
  <details>
  <summary><h3>D. Menilai validitas argumen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum kriteria tabel untuk menetapkan valid atau tidak validnya argumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan hasil pemeriksaan semua baris relevan untuk memberikan putusan validitas yang tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Validitas merupakan sifat hubungan antara premis dan kesimpulan.</li><li>Argumen valid tidak memiliki valuasi dengan premis benar semua dan kesimpulan salah.</li><li>Argumen tidak valid mempunyai sekurang-kurangnya satu valuasi penyangkal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Argumen $\Gamma\therefore C$ valid jika $\Gamma\models C$, yakni setiap valuasi yang membuat semua anggota $\Gamma$ benar juga membuat $C$ benar. Validitas tidak menyatakan bahwa premisnya faktual, melainkan bahwa tidak mungkin premis benar semua sementara kesimpulan salah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar variabel, buat $2^n$ baris untuk $n$ variabel, hitung kolom rumus, lalu cari baris dengan semua premis $B$ dan kesimpulan $S$. Ada baris demikian berarti tidak valid; tidak ada berarti valid. Perhitungan harus meliputi semua valuasi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $x\to y,\ y\to z \therefore x\to z$, kesimpulan salah hanya jika $x=B$ dan $z=S$. Agar premis pertama benar dengan $x=B$, harus $y=B$. Agar premis kedua benar dengan $y=B$, harus $z=B$, bertentangan dengan $z=S$. Maka tidak ada penyangkal dan argumen valid.</li><li><strong>Latihan 1:</strong> Tentukan validitas $c\land d \therefore c$ dengan tabel.</li><li><strong>Latihan 2:</strong> Jelaskan perbedaan bukti validitas melalui tabel lengkap dan satu penyangkal.</li></ul>
  <h4>Batas Cakupan</h4><p>Penilaian dibatasi pada argumen proposisional yang dapat ditabelkan; argumen lanjutan menjadi materi Buku 32. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Subbab A–C menyediakan bentuk, baris relevan, dan strategi penyangkal yang dirangkum di sini. Bandingkan Magnus &amp; Zach, Bab 11, Bab 12 (12.1–12.6), Bab 14 dan Bab 15; Open Logic Project (2026), Definisi 1.13, Teorema 1.15, Definisi 1.18; Stanford Online High School (2025), bagian 9.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut argumen valid hanya karena kesimpulannya benar pada beberapa baris. Jangan menyamakan validitas dengan kebenaran faktual premis atau kesimpulan.</p>
  </details>
  <details>
  <summary><h3>E. Pembedaan validitas dan keabsahan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan validitas bentuk inferensi dari keabsahan argumen yang juga mensyaratkan kebenaran premis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan penilaian struktural melalui tabel dari penilaian argumen yang premis-premisnya benar.</p>
  <h4>Poin bahasan</h4><ul><li>Validitas ditentukan oleh ada atau tidaknya baris penyangkal.</li><li>Keabsahan, dalam pemakaian bab ini, menuntut validitas serta premis-premis yang benar.</li><li>Argumen valid dapat memiliki premis salah; kesimpulannya tetap mengikuti secara logis jika premis benar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Argumen disebut valid jika $\Gamma\models C$. Argumen disebut absah jika valid dan setiap premisnya benar dalam penafsiran yang dibahas. Tabel proposisional menguji validitas untuk semua valuasi, sedangkan kebenaran faktual premis memerlukan informasi tentang konteksnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertama, uji $\Gamma\models C$ dengan mencari penyangkal. Kedua, periksa kebenaran masing-masing premis dalam konteks yang ditetapkan. Jika langkah pertama gagal, argumen tidak valid; jika berhasil tetapi ada premis salah, argumen valid namun tidak absah. Jika valid dan seluruh premis benar, argumen absah.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pertimbangkan $a\leftrightarrow b,\ a \therefore b$. Jika $a=B$ dan $a\leftrightarrow b=B$, maka $b=B$; jadi tidak ada baris dengan premis benar dan kesimpulan salah, sehingga argumen valid. Namun dalam penafsiran dengan $a=S$, premis $a$ salah, sehingga argumen itu tidak absah pada penafsiran tersebut.</li><li><strong>Latihan 1:</strong> Berikan contoh argumen valid dengan premis yang salah dalam suatu penafsiran.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa kebenaran semua premis saja tidak menjamin validitas.</li></ul>
  <h4>Batas Cakupan</h4><p>Keabsahan dibahas sebagai pembedaan konseptual, bukan evaluasi faktual atas argumen tertentu. Rujukan utama: Magnus &amp; Zach (2023), Bab 12.4; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Subbab D memberi kriteria validitas; subbab ini menambahkan pemeriksaan kebenaran premis. Untuk cakupan terkait, lihat Magnus &amp; Zach, Bab 11, Bab 12 (12.1–12.6), Bab 14 dan Bab 15; Open Logic Project (2026), Definisi 1.13, Teorema 1.15, Definisi 1.18; Stanford Online High School (2025), bagian 9. Kajian argumen lanjutan menjadi materi Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut argumen absah hanya karena bentuknya valid, tanpa menilai premis. Sebaliknya, premis yang kebetulan benar tidak menghapus kemungkinan adanya valuasi lain yang menjadi penyangkal validitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Metode tabel singkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengurangi pekerjaan tabel kebenaran saat menguji tautologi, keterpenuhan, atau validitas. Metode singkat tetap bertumpu pada tabel lengkap dan semantik Bab 1–2; penghematan langkah harus disertai alasan yang memastikan tidak ada kasus relevan yang terlewat.</p>

  <details>
  <summary><h3>A. Berhenti saat menemukan baris penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa satu valuasi yang menghasilkan nilai salah cukup untuk menggugurkan klaim tautologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghentikan pengujian secepat mungkin ketika ditemukan baris penyangkal, tanpa menyimpulkan lebih dari yang dibuktikan baris itu.</p>
  <h4>Poin bahasan</h4><ul><li>Tautologi harus bernilai benar pada setiap valuasi.</li><li>Satu valuasi dengan hasil salah membuktikan bahwa rumus bukan tautologi.</li><li>Baris penyangkal tidak membuktikan bahwa rumus selalu salah atau tidak terpenuhi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Baris penyangkal bagi $\varphi$ ialah valuasi $v$ dengan $v(\varphi)=S$. Nilai $B$ dan $S$ masing-masing menyatakan benar dan salah. Untuk makna lima perangkai dasar, rujuk Bab 1–2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah $\varphi$ tautologi, cari valuasi yang membuat $\varphi$ salah. Begitu ditemukan, catat penugasan atom dan perhitungan nilai akhir; pengujian tautologi dapat dihentikan. Jika tidak ditemukan dalam baris yang diperiksa, hasilnya belum konklusif kecuali semua kasus telah tercakup.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Uji $(p\land q)\to(r\land s)$. Pada satu baris $(B,B,S,B)$, anteseden bernilai $B$, konsekuen bernilai $S$, sehingga seluruh implikasi bernilai $S$. Baris ini menjadi saksi bahwa rumus bukan tautologi.</li><li><strong>Latihan 1:</strong> Tentukan apakah baris $(B,S,B)$ menyangkal $(p\land q)\to r$.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa satu baris bernilai $B$ tidak membuktikan suatu rumus tautologi.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya penghentian uji tautologi setelah penyangkal ditemukan, bukan penyusunan seluruh tabel. Rujukan utama: Magnus &amp; Zach (2023), Bab 14, Shortcuts, serta Bab 11.</p>
  <h4>Keterkaitan</h4><p>Baris penyangkal berhubungan dengan negasi tautologi dan konsep keterpenuhan. Pembedaan antara satu saksi dan pemeriksaan semua valuasi menjadi dasar subbab D dan E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu baris bernilai salah membuktikan rumus kontradiksi. Kesimpulan yang sah hanya bahwa rumus bukan tautologi; baris lain mungkin bernilai benar.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel parsial terarah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan pengisian nilai berdasarkan sasaran tertentu, bukan mengisi semua kolom dan baris sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai yang hendak diuji untuk menentukan bagian rumus yang perlu diperiksa dan menghindari perhitungan yang tidak relevan.</p>
  <h4>Poin bahasan</h4><ul><li>Tentukan dahulu sasaran, misalnya hasil salah atau semua premis benar.</li><li>Telusuri ketergantungan nilai dari perangkai utama ke subrumus.</li><li>Isi hanya kolom yang diperlukan, lalu lengkapi bila ada cabang kasus yang belum dipastikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel parsial mencatat sebagian nilai subrumus atau valuasi yang diperlukan untuk menjawab pertanyaan tertentu. Kolom yang belum ditentukan tidak boleh diperlakukan sebagai bernilai sembarang tanpa pemeriksaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah premis $\Gamma$ mengimplikasikan kesimpulan $\psi$, cari baris dengan semua anggota $\Gamma$ bernilai $B$ dan $\psi$ bernilai $S$. Telusuri nilai dari $\psi$ ke atom, lalu uji premis. Jika suatu premis menjadi $S$, cabang itu gugur; jika semua premis tetap $B$, ditemukan penyangkal validitas.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Uji apakah $\{p,\ p\to q\}\models q$. Sasaran $q=S$ dan premis $p=B$ memaksa $p\to q=S$. Jadi tidak ada baris yang membuat semua premis benar dan kesimpulan salah; argumen valid.</li><li><strong>Latihan 1:</strong> Susun tabel parsial untuk menguji $\{r,\ r\to s\}\models s$.</li><li><strong>Latihan 2:</strong> Tentukan nilai apa yang harus diperiksa lebih dahulu saat menguji $\{p\lor q\}\models p$.</li></ul>
  <h4>Batas Cakupan</h4><p>Tabel parsial di sini dipakai untuk penalaran kasus terbatas, bukan sebagai pengganti pembuktian bahwa seluruh kemungkinan telah tercakup. Rujukan utama: Magnus &amp; Zach (2023), Bab 15, Partial truth tables; Open Logic Project (2026), Definisi 1.13 dan Teorema 1.15.</p>
  <h4>Keterkaitan</h4><p>Strategi ini menerapkan definisi validitas melalui pencarian baris penyangkal. Untuk tabel lengkap dan pembacaan nilai komposisional, rujuk Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pemeriksaan setelah satu cabang gugur lalu menganggap semua cabang mustahil. Setiap kemungkinan yang masih dapat memenuhi sasaran harus ditelusuri.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa percabangan kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan percabangan untuk memastikan semua cara memenuhi sasaran telah diperiksa, khususnya saat membuktikan validitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara menolak kemungkinan baris penyangkal dengan memecah nilai rumus menjadi kasus-kasus yang mencakup seluruh kemungkinan.</p>
  <h4>Poin bahasan</h4><ul><li>Negasi suatu disjungsi bernilai benar hanya jika kedua bagian salah.</li><li>Implikasi bernilai salah hanya jika anteseden benar dan konsekuen salah.</li><li>Setiap percabangan harus lengkap; kontradiksi pada semua cabang meniadakan baris penyangkal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\Gamma\models\psi$, baris penyangkal harus membuat semua premis dalam $\Gamma$ bernilai $B$ dan $\psi$ bernilai $S$. Penelusuran mundur menetapkan syarat pada subrumus dari nilai sasaran tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan kesimpulan salah, uraikan syarat nilai yang timbul, lalu gunakan premis untuk memperoleh nilai atom. Bila ada pilihan, buat cabang terpisah. Validitas terbukti jika setiap cabang bertentangan dengan setidaknya satu premis atau penetapan nilai sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Uji validitas $\{p\to q,\ r\to s,\ p\lor r\}\models q\lor s$. Andaikan kesimpulan salah; maka $q=S$ dan $s=S$. Agar dua premis implikasi benar, harus berlaku $p=S$ dan $r=S$. Namun premis $p\lor r$ lalu bernilai $S$. Asumsi baris penyangkal mustahil, sehingga argumen valid.</li><li><strong>Latihan 1:</strong> Periksa dengan penelusuran mundur apakah $\{a\to b,\ a\}\models b$.</li><li><strong>Latihan 2:</strong> Untuk menguji $\{c\lor d,\ c\to e,\ d\to e\}\models e$, uraikan cabang yang timbul dari kesimpulan salah.</li></ul>
  <h4>Batas Cakupan</h4><p>Penelusuran kasus hanya membuktikan validitas jika semua cabang yang mungkin telah diperiksa. Rujukan utama: Magnus &amp; Zach (2023), Bab 14, Shortcuts, dan Bab 15, Partial truth tables; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Metode ini adalah bentuk terarah dari pemeriksaan tabel parsial. Gagasan bahwa tidak ada penugasan yang membuat premis benar dan kesimpulan salah sejalan dengan definisi validitas semantik.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kontradiksi dari satu cabang saja. Cabang lain tetap harus diperiksa, kecuali telah ditunjukkan bahwa syaratnya identik atau saling mencakup.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat saksi atau kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan pencatatan hasil yang dapat diperiksa ulang, baik berupa valuasi saksi maupun alasan semua calon saksi gugur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah hasil tabel singkat menjadi argumen yang jelas: satu valuasi menunjukkan keterpenuhan, sedangkan eliminasi semua calon valuasi menunjukkan ketidakmungkinan.</p>
  <h4>Poin bahasan</h4><ul><li>Saksi keterpenuhan harus menyebut nilai semua atom yang relevan.</li><li>Kontradiksi harus menunjukkan syarat yang saling bertentangan.</li><li>Bedakan saksi bahwa rumus bukan tautologi dari saksi bahwa argumen tidak valid.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Saksi untuk $\varphi$ ialah valuasi $v$ dengan $v(\varphi)=B$. Saksi penyangkal validitas $\Gamma\models\psi$ ialah valuasi yang membuat setiap anggota $\Gamma$ bernilai $B$ dan $\psi$ bernilai $S$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat sasaran, penugasan atom, nilai subrumus penting, lalu nilai akhir. Untuk membuktikan ketiadaan saksi, tulis asumsi sasaran, turunkan syarat pada atom, dan tunjukkan pertentangan. Jangan hanya menulis “kontradiksi” tanpa menyebut syarat yang bertentangan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Periksa keterpenuhan $(p\land\neg q)\lor(r\land q)$. Ambil $v(p)=B$, $v(q)=S$, dan $v(r)=S$. Bagian $p\land\neg q$ bernilai $B$, sehingga disjungsi bernilai $B$. Penugasan ini saksi keterpenuhan.</li><li><strong>Latihan 1:</strong> Catat saksi atau alasan ketidakmungkinan untuk $(u\land v)\land\neg u$.</li><li><strong>Latihan 2:</strong> Berikan valuasi penyangkal validitas bagi $\{x\lor y\}\models x$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pencatatan pada saksi dan kontradiksi yang diperoleh melalui tabel singkat. Rujukan utama: Magnus &amp; Zach (2023), Bab 15, Partial truth tables; Open Logic Project (2026), Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Pencatatan saksi membedakan keterpenuhan rumus, ketautologian, dan validitas argumen. Untuk latihan membaca nilai rumus secara sistematis, gunakan tabel kebenaran pada bab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Menyebut satu valuasi sebagai bukti validitas tanpa memeriksa semua premis. Saksi ketidakvalidan harus memenuhi seluruh premis, bukan hanya sebagian.</p>
  </details>

  <details>
  <summary><h3>E. Batas efektivitas tabel singkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan kapan penghematan langkah aman dan kapan tabel lengkap atau metode lain diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesimpulan prematur akibat tabel parsial yang tidak mencakup semua kemungkinan penugasan.</p>
  <h4>Poin bahasan</h4><ul><li>Baris penyangkal cukup untuk menolak tautologi atau validitas.</li><li>Untuk membuktikan tautologi, semua valuasi harus tercakup atau semua cabang harus tertutup.</li><li>Rumus dengan banyak atom dapat membuat tabel singkat tetap panjang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel lengkap untuk $n$ atom memuat $2^n$ valuasi. Tabel singkat mengurangi pekerjaan hanya jika sasaran membatasi pencarian atau percabangan dapat menutup kemungkinan secara sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari sasaran yang paling informatif, lalu periksa cabang yang diperlukan. Jika masih ada cabang terbuka, jangan menyatakan hasil universal. Lengkapi cabang, susun tabel penuh, atau gunakan pembuktian semantik yang mencakup semua kasus.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Uji apakah $(p\leftrightarrow q)\lor(r\land\neg r)$ tautologi. Bagian $r\land\neg r$ selalu bernilai $S$, sehingga rumus menyederhana menjadi $p\leftrightarrow q$. Pada $v(p)=B$ dan $v(q)=S$, rumus bernilai $S$; tautologi telah gugur tanpa memeriksa nilai $r$.</li><li><strong>Latihan 1:</strong> Jelaskan mengapa satu baris bernilai $B$ tidak membuktikan $\varphi$ tautologi.</li><li><strong>Latihan 2:</strong> Tentukan jumlah valuasi tabel lengkap untuk rumus dengan lima atom berbeda.</li></ul>
  <h4>Batas Cakupan</h4><p>Bab ini tidak membahas algoritme otomatis atau kompleksitas komputasi; fokusnya ialah kecermatan penalaran dengan tabel. Rujukan utama: Magnus &amp; Zach (2023), Bab 14, Shortcuts, dan Bab 15, Partial truth tables; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Keputusan untuk beralih ke tabel lengkap mengikuti jumlah atom serta banyaknya cabang yang tersisa. Untuk landasan nilai kebenaran, rujuk Bab 1–2; untuk pengantar tabel, bandingkan Levin (2024), bagian 3.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tabel singkat selalu lebih efisien atau menyimpulkan hasil umum dari kasus yang belum lengkap. Keabsahan kesimpulan bergantung pada cakupan kasus, bukan pada sedikitnya baris yang ditulis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Tabel untuk tiga perangkai</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan dan pemeriksaan tabel kebenaran untuk rumus yang memakai tiga perangkai dasar, dengan tiga variabel proposisional. Fokusnya adalah urutan evaluasi, kolom bantu, konsistensi baris, dan cara membaca profil kebenaran. Definisi lengkap perangkai $\neg$, $\land$, $\lor$, $\to$, dan $\leftrightarrow$ telah dibahas pada Bab 1–2; bab ini menerapkannya tanpa memperluas teori semantik.</p>

  <details>
  <summary><h3>A. Rumus campuran bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menata evaluasi rumus campuran dari bagian terdalam menuju perangkai utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan rumus bertingkat menjadi kolom-kolom yang dapat dihitung berurutan dan memastikan setiap nilai akhir dapat ditelusuri.</p>
  <h4>Poin bahasan</h4><ul><li>Gunakan tanda kurung untuk mengenali lingkup tiap perangkai.</li><li>Hitung negasi dan subrumus terlebih dahulu, lalu evaluasi perangkai yang menghubungkannya.</li><li>Bedakan kolom subrumus dari kolom rumus lengkap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi menetapkan $v(p),v(q),v(r)\in\{B,S\}$. Kolom rumus lengkap mencatat nilai seluruh rumus pada setiap valuasi; kolom bantu mencatat nilai subrumus yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rumus, tentukan dahulu lingkup tanda kurung, lalu hitung komponen terdalam, gabungkan hasilnya, dan akhiri dengan perangkai utama. Jangan mengubah urutan evaluasi yang ditentukan struktur rumus.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(\neg p\lor q)\leftrightarrow(r\land\neg p)$ pada $p=B,q=S,r=B$, diperoleh $\neg p=S$, $\neg p\lor q=S$, $r\land\neg p=S$, sehingga nilai rumus lengkap $B$.</li><li><strong>Latihan 1:</strong> Hitung rumus yang sama pada $p=B,q=B,r=S$ dengan menuliskan semua kolom bantu.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa nilai kolom rumus lengkap tidak dapat ditentukan sebelum kedua sisi $\leftrightarrow$ dievaluasi.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini berfokus pada prosedur tabel, bukan pembuktian ekuivalensi dengan hukum aljabar. Rujukan utama: Magnus &amp; Zach (2023), Bab 11 dan Bab 12, bagian 12.1–12.6; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Urutan evaluasi menjadi dasar pemilihan kolom bantu pada Subbab B dan pemeriksaan nilai pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan terjadi ketika perangkai utama dihitung sebelum nilai subrumusnya tersedia, atau ketika lingkup negasi dibaca melampaui bagian yang ditandai tanda kurung.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan urutan kolom bantu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memilih urutan kolom yang membuat perhitungan rumus tiga variabel tertib dan mudah diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel dengan kolom variabel, kolom subrumus, dan kolom akhir dalam urutan yang mengikuti struktur rumus.</p>
  <h4>Poin bahasan</h4><ul><li>Tetapkan dahulu urutan baris valuasi secara konsisten.</li><li>Letakkan kolom subrumus sebelum kolom yang bergantung padanya.</li><li>Gunakan nama atau bentuk subrumus sebagai judul kolom agar hasil dapat dilacak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiga variabel, terdapat $2^3=8$ valuasi. Suatu kolom bantu merekam nilai satu subrumus pada kedelapan baris tersebut, bukan nilai yang dipilih secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan kolom dari variabel, negasi, subrumus gabungan, hingga rumus lengkap. Contohnya, untuk $(p\to\neg q)\land(q\lor r)$, kolom yang sesuai ialah $p,q,r,\neg q,p\to\neg q,q\lor r$, lalu rumus lengkap. Urutan baris boleh berbeda, tetapi harus mencakup semua valuasi tepat satu kali.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $p=B,q=B,r=S$, berlaku $\neg q=S$, $p\to\neg q=S$, dan $q\lor r=B$; maka $(p\to\neg q)\land(q\lor r)=S$.</li><li><strong>Latihan 1:</strong> Susun judul kolom untuk $(p\lor\neg r)\to(q\land r)$ tanpa mengisi nilainya.</li><li><strong>Latihan 2:</strong> Tulis kedelapan valuasi untuk $p,q,r$ dengan urutan yang konsisten.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas optimasi tabel untuk rumus besar atau metode diagram. Rujukan utama: Stanford Online High School (2025), bagian 9; Magnus &amp; Zach (2023), Bab 12, bagian 12.1–12.6.</p>
  <h4>Keterkaitan</h4><p>Kolom yang tertata memungkinkan pemeriksaan lokal per baris dan pembacaan profil keseluruhan secara andal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menaruh kolom akhir sebelum kolom yang dibutuhkan, menghilangkan satu valuasi, atau mengganti urutan variabel di tengah tabel.</p>
  </details>

  <details>
  <summary><h3>C. Pemeriksaan konsistensi nilai</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan ketergantungan antarkolom untuk menemukan nilai yang tidak selaras pada suatu baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa bahwa setiap entri tabel mengikuti valuasi baris dan aturan perangkai yang relevan.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa satu baris dari variabel hingga kolom akhir.</li><li>Cocokkan tiap kolom gabungan dengan nilai komponen langsungnya.</li><li>Gunakan Teorema 1.15 tentang penentuan lokal sebagai prinsip bahwa nilai rumus ditentukan oleh nilai komponen yang relevan pada baris itu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika nilai variabel pada baris sudah ditetapkan, nilai setiap subrumus pada baris tersebut harus ditentukan oleh komponen langsungnya. Pemeriksaan tidak memerlukan informasi dari baris lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri kolom sesuai struktur rumus. Untuk setiap perangkai, pastikan nilai hasil cocok dengan pasangan nilai masukan pada baris yang sama. Jika tidak cocok, periksa kembali kolom masukan sebelum mengubah kolom akhir.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $(p\to\neg q)\land(q\lor r)$ dengan $p=B,q=S,r=S$, didapat $\neg q=B$, $p\to\neg q=B$, $q\lor r=S$, sehingga nilai konjungsi $S$.</li><li><strong>Latihan 1:</strong> Periksa apakah nilai akhir $B$ konsisten untuk baris contoh tersebut.</li><li><strong>Latihan 2:</strong> Pada baris $p=S,q=B,r=B$, tentukan nilai kolom $p\to\neg q$ dan jelaskan pemeriksaannya.</li></ul>
  <h4>Batas Cakupan</h4><p>Prinsip penentuan lokal dipakai untuk validasi tabel, bukan sebagai pengganti pembuktian formal yang lebih luas. Rujukan utama: Open Logic Project (2026), Teorema 1.15, Local Determination; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan per baris mendukung penyimpulan profil kebenaran pada Subbab D serta validasi substitusi pada Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Jangan menilai kolom akhir hanya dari pola baris lain; setiap baris harus konsisten dengan komponen lokalnya sendiri.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan profil kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membaca pola nilai pada kolom akhir untuk mengklasifikasikan perilaku rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rumus yang selalu bernilai benar, selalu bernilai salah, atau bernilai berbeda menurut valuasi.</p>
  <h4>Poin bahasan</h4><ul><li>Amati seluruh baris, bukan satu contoh valuasi.</li><li>Nyatakan dasar klasifikasi dengan merujuk kolom akhir.</li><li>Bedakan tautologi, kontradiksi, dan rumus kontingen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rumus tautologis bernilai $B$ pada setiap valuasi; kontradiktoris bernilai $S$ pada setiap valuasi; kontingen memiliki nilai $B$ dan $S$ pada baris berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah tabel lengkap, hitung atau baca banyaknya nilai $B$ dan $S$ pada kolom akhir. Gunakan semua valuasi untuk menetapkan profil; jangan menyimpulkan sifat universal dari baris yang terbatas.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\neg(p\leftrightarrow q)\to(p\lor q)$, jika $p=q=B$, anteseden bernilai $S$ dan konsekuen $B$, sehingga hasil $B$. Jika $p=q=S$, anteseden $S$ dan konsekuen $S$, sehingga hasil tetap $B$. Untuk $p\ne q$, anteseden dan konsekuen sama-sama $B$, sehingga hasil $B$. Jadi rumus tautologis.</li><li><strong>Latihan 1:</strong> Lengkapi tabel rumus tersebut untuk seluruh pasangan nilai $p,q$.</li><li><strong>Latihan 2:</strong> Berikan kriteria kolom akhir untuk membedakan rumus kontingen dari tautologi.</li></ul>
  <h4>Batas Cakupan</h4><p>Klasifikasi di sini bertumpu pada tabel kebenaran; pembuktian sintaktis tidak dibahas. Rujukan utama: Magnus &amp; Zach (2023), Bab 14 dan Bab 15; Levin (2024), edisi 3, bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Profil tabel berkaitan dengan konsekuensi semantik dan keterpenuhan yang dibahas pada bab lain, tanpa menggantikan pembahasan khusus tentang relasi tersebut.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut rumus tautologis hanya karena sebagian besar baris bernilai $B$; satu baris bernilai $S$ sudah menggugurkan klasifikasi itu.</p>
  </details>

  <details>
  <summary><h3>E. Latihan rumus campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguatkan keterampilan membangun tabel lengkap dari rumus campuran yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penerapan urutan kolom, evaluasi bertahap, dan pembacaan hasil tanpa melewatkan valuasi.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi perangkai utama dan subrumus.</li><li>Isi kolom bantu sebelum kolom akhir.</li><li>Periksa sedikitnya satu baris dengan substitusi langsung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel lengkap untuk tiga variabel memiliki satu baris bagi tiap anggota $\{B,S\}^3$. Setiap baris adalah satu valuasi, dan kolom akhir mencatat nilai rumus pada valuasi itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rumus baru, buat daftar subrumus yang diperlukan, urutkan kolom menurut ketergantungan, lalu evaluasi seluruh valuasi. Sesudahnya, nyatakan apakah kolom akhir menunjukkan tautologi, kontradiksi, atau kontingensi.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(p\lor q)\to\neg r$ pada $p=S,q=B,r=B$, diperoleh $p\lor q=B$ dan $\neg r=S$, maka nilai rumus $S$.</li><li><strong>Latihan 1:</strong> Lengkapi tabel $(p\lor q)\to\neg r$ untuk delapan valuasi.</li><li><strong>Latihan 2:</strong> Tentukan profil kebenaran rumus itu berdasarkan kolom akhir.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan membatasi diri pada tabel tiga variabel dan perangkai yang telah dipelajari pada Bab 1–2. Rujukan utama: Stanford Online High School (2025), bagian 9; Levin (2024), edisi 3, bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menggabungkan pengurutan kolom dari Subbab B dan pemeriksaan konsistensi dari Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Pastikan negasi hanya diterapkan pada $r$ dalam rumus contoh, bukan pada seluruh implikasi.</p>
  </details>

  <details>
  <summary><h3>F. Validasi lewat substitusi baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memvalidasi entri tertentu dengan memasukkan nilai variabel langsung ke rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kecocokan antara nilai kolom akhir dan hasil evaluasi langsung pada baris yang dipilih.</p>
  <h4>Poin bahasan</h4><ul><li>Pilih valuasi yang tercantum dalam tabel.</li><li>Substitusikan nilai ke bagian terdalam rumus.</li><li>Bandingkan hasil bertahap dengan entri kolom akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Substitusi baris berarti mengevaluasi rumus di bawah satu valuasi tertentu. Hasilnya harus sama dengan nilai kolom akhir pada baris yang bersesuaian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai variabel, evaluasi subrumus, teruskan nilai ke perangkai berikutnya, lalu cocokkan hasil akhir dengan tabel. Ulangi pada baris yang dicurigai jika ditemukan ketidaksesuaian.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $p\leftrightarrow(q\land r)$ pada $p=B,q=B,r=S$, diperoleh $q\land r=S$, sehingga $B\leftrightarrow S=S$. Entri kolom akhir pada baris itu harus $S$.</li><li><strong>Latihan 1:</strong> Validasi nilai rumus pada $p=S,q=B,r=B$ dengan substitusi langsung.</li><li><strong>Latihan 2:</strong> Jika tabel mencatat $B$ pada baris contoh, tunjukkan letak ketidaksesuaian dan nilai yang benar.</li></ul>
  <h4>Batas Cakupan</h4><p>Validasi ini memeriksa baris tertentu dan tidak dengan sendirinya membuktikan kelengkapan seluruh tabel. Rujukan utama: Open Logic Project (2026), Definisi 1.13, Teorema 1.15, Local Determination, dan Definisi 1.18; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Substitusi baris menerapkan penentuan lokal dan melengkapi pemeriksaan menyeluruh pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan hasil substitusi dengan baris yang variabelnya berbeda; kecocokan hanya berlaku untuk valuasi yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan menyusun tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih diagnosis dan perbaikan kesalahan konkret saat menyusun tabel kebenaran dengan $2^n$ baris untuk $n$ variabel. Fokusnya pada kelengkapan baris, urutan valuasi, kolom bantu, pengelompokan rumus, dan pemeriksaan hasil, bukan pengulangan definisi perangkai dasar yang telah dibahas pada Bab 1–2.</p>
  <details>
  <summary><h3>A. Jumlah baris kurang atau ganda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memusatkan perhatian pada jumlah valuasi yang wajib muncul tepat satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah baris berdasarkan banyaknya variabel berbeda dan menemukan baris yang hilang atau berulang.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk $n$ variabel, semua valuasi berjumlah $2^n$.</li><li>Variabel dihitung dari variabel berbeda dalam rumus, bukan dari banyaknya kemunculan.</li><li>Baris ganda tidak menggantikan valuasi yang terlewat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi adalah penetapan $B$ atau $S$ bagi setiap variabel. Untuk tiga variabel $p,q,r$, terdapat $2^3=8$ valuasi berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung variabel berbeda, tentukan $2^n$, lalu cocokkan setiap baris dengan satu kombinasi nilai. Tandai kombinasi yang berulang dan cari kombinasi yang belum tercantum; jangan menyimpulkan kelengkapan hanya dari jumlah baris.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $p\land(q\lor r)$, jumlah baris wajib $2^3=8$. Daftar yang mengulang $BBS$ dan tidak memuat $SBB$ tetap berjumlah delapan, tetapi tidak lengkap: ganti salinan kedua $BBS$ dengan $SBB$.</li><li><strong>Latihan 1:</strong> Tentukan jumlah baris untuk $(p\to q)\leftrightarrow(p\lor r)$ dan jelaskan apakah kemunculan $p$ dua kali menambah variabel.</li><li><strong>Latihan 2:</strong> Pada daftar valuasi tiga variabel, temukan kombinasi yang hilang jika $SSB$ tercatat dua kali.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kelengkapan kombinatorial baris, bukan pembuktian ekuivalensi. Rujukan utama: Magnus &amp; Zach (2023), Bab 11 dan Bab 12, bagian 12.1–12.6; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Jumlah baris yang tepat menjadi prasyarat bagi pengisian kolom pada subbab B dan audit menyeluruh pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kemunculan simbol sebagai variabel berbeda, atau menganggap jumlah baris yang benar otomatis menjamin setiap valuasi tercakup.</p>
  </details>
  <details>
  <summary><h3>B. Urutan nilai keliru</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan urutan baris yang sekadar berbeda dari daftar yang kehilangan atau menggandakan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan nilai secara konsisten dan melacak kesalahan saat pola pengisian kolom variabel berubah.</p>
  <h4>Poin bahasan</h4><ul><li>Urutan baris boleh bervariasi jika semua valuasi muncul tepat sekali.</li><li>Pola standar untuk dua variabel ialah $BB, BS, SB, SS$.</li><li>Dalam pola blok, variabel pertama berubah paling lambat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Urutan valuasi adalah susunan baris yang dipilih untuk tabel. Nilai kolom rumus harus dihitung berdasarkan valuasi pada baris yang sama, bukan berdasarkan posisi yang diharapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiga variabel, pola blok kolom 8 baris ditulis sebagai: kolom $p$ ialah $BBBBSSSS$, kolom $q$ ialah $BBSSBBSS$, dan kolom $r$ ialah $BSBSBSBS$. Secara baris, tulis seluruh kombinasi: $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$. Periksa bahwa perubahan nilai mengikuti pola tetap.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $p\leftrightarrow q$, urutan baris $BB,SS,BS,SB$ sah karena keempat valuasi muncul sekali. Nilai rumus berturut-turut ialah $B,B,S,S$; urutan tidak standar bukan kesalahan bila semua kolom dihitung selaras.</li><li><strong>Latihan 1:</strong> Periksa apakah $BBB,BBS,BSB,BSS,SBB,SSB,SBS,SSS$ lengkap dan tanpa pengulangan.</li><li><strong>Latihan 2:</strong> Susun pola blok tiga variabel dengan $r$ berubah paling cepat, lalu pastikan semua delapan baris tercakup.</li></ul>
  <h4>Batas Cakupan</h4><p>Yang dinilai ialah konsistensi dan kelengkapan, bukan kewajiban memakai satu urutan baku. Rujukan utama: Magnus &amp; Zach (2023), Bab 11 dan Bab 12, bagian 12.1–12.6; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Urutan baris yang tertib memudahkan perbandingan kolom dan pemeriksaan lokal dalam prosedur audit subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan nonstandar pasti salah, atau mengubah urutan satu kolom tanpa mengubah valuasi dan hasil kolom lain yang terkait.</p>
  </details>
  <details>
  <summary><h3>C. Kolom bantu dan kurung terlewat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana kolom bantu menjaga evaluasi bertahap sesuai struktur rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurai rumus majemuk menjadi bagian-bagian yang dapat dihitung dan mencegah hilangnya cakupan kurung.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom bantu mewakili subrumus yang diperlukan untuk menilai rumus utama.</li><li>Kurung menentukan pengelompokan, bukan hiasan tipografis.</li><li>Setiap hasil antara harus memakai valuasi dari baris yang sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Subrumus adalah bagian rumus yang dapat dievaluasi sebagai satu kesatuan. Kolom bantu mencatat nilai subrumus tersebut sebelum hasil akhir dihitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai subrumus terdalam, buat kolomnya, lalu hitung bagian yang lebih luas. Untuk $\neg(p\land q)$, hitung dahulu $p\land q$, kemudian negasikan hasilnya. Untuk $(\neg p)\land q$, hitung $\neg p$ sebelum menggabungkannya dengan $q$. Pertahankan tanda kurung saat menyalin rumus.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada valuasi $p=B,q=S$, rumus $\neg(p\land q)$ bernilai $B$, sebab $p\land q=S$. Rumus $(\neg p)\land q$ bernilai $S$, sebab $\neg p=S$. Menghilangkan pengelompokan dapat mengubah hasil.</li><li><strong>Latihan 1:</strong> Tentukan kolom bantu minimum untuk $(p\lor q)\to\neg r$.</li><li><strong>Latihan 2:</strong> Pada $p=S,q=B,r=B$, bandingkan hasil $\neg(p\lor q)$ dengan $(\neg p)\lor q$.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pencatatan evaluasi, bukan penyederhanaan aljabar rumus. Rujukan utama: Open Logic Project (2026), Definisi 1.13, Teorema 1.15, dan Definisi 1.18; Magnus &amp; Zach (2023), Bab 12, bagian 12.1–12.6.</p>
  <h4>Keterkaitan</h4><p>Kolom bantu membuat operator utama lebih mudah dikenali, yang menjadi fokus subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rumus kiri ke kanan tanpa membaca kurung, atau memakai hasil subrumus dari baris tetangga.</p>
  </details>
  <details>
  <summary><h3>D. Salah membaca operator utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendiagnosis perubahan makna akibat salah menentukan operator utama dan cakupan operand.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rumus yang tampak serupa tetapi memiliki pengelompokan dan tabel berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Operator utama menghubungkan bagian terbesar yang tidak berada di dalam kurung lain.</li><li>Kurung menentukan cakupan negasi dan implikasi.</li><li>Penggantian pengelompokan dapat mengubah nilai pada baris tertentu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Operator utama ialah perangkai yang membentuk struktur luar rumus setelah subrumus dalam kurung dikenali. Penentuan ini mendahului pengisian kolom akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin rumus dengan kurung utuh, kenali operator terluar, lalu pecah operandnya. Jangan menganggap implikasi berturut-turut memiliki pengelompokan yang sama; tanda kurung membedakan $p\to(q\to r)$ dari $(p\to q)\to r$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $p=B,q=S$, $\neg(p\land q)=B$, sedangkan $(\neg p)\land q=S$. Untuk $p=S,q=S,r=S$, $p\to(q\to r)=B$, sedangkan $(p\to q)\to r=S$. Perbedaan berasal dari cakupan operator, bukan urutan baris.</li><li><strong>Latihan 1:</strong> Tandai operator utama dan subrumus pada $\neg(p\lor q)\to r$.</li><li><strong>Latihan 2:</strong> Cari valuasi yang membedakan $(p\lor q)\land r$ dan $p\lor(q\land r)$.</li></ul>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada pembacaan struktur dan nilai tabel, bukan kaidah inferensi. Rujukan utama: Magnus &amp; Zach (2023), Bab 12, bagian 12.1–12.6, Bab 14 dan Bab 15; Open Logic Project (2026), Definisi 1.13 dan Teorema 1.15.</p>
  <h4>Keterkaitan</h4><p>Pengenalan operator utama mengarahkan pemilihan kolom bantu dan menjadi pemeriksaan struktur dalam audit akhir.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus tanpa kurung sebagai satu-satunya maksud yang mungkin, atau mengabaikan bahwa nilai implikasi bergantung pada pengelompokan operandnya.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur audit dan perbaikan tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan pemeriksaan jumlah baris, urutan, struktur, dan hasil dalam prosedur yang dapat diulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit tabel secara sistematis dan memperbaiki kesalahan tanpa mengisi ulang bagian yang masih benar.</p>
  <h4>Poin bahasan</h4><ul><li>Audit variabel dan jumlah baris sebelum menghitung kolom.</li><li>Periksa kelengkapan valuasi dan keselarasan baris.</li><li>Telusuri hasil akhir melalui kolom bantu sampai ke valuasi asal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Audit tabel adalah pemeriksaan berurutan terhadap struktur, kelengkapan, dan kebenaran nilai. Catatan perubahan sebaiknya menyebut baris, kolom, dan alasan koreksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: hitung variabel berbeda dan $2^n$; cocokkan valuasi; tandai kurung serta operator utama; verifikasi kolom atom; hitung ulang kolom bantu; lalu periksa kolom akhir. Jika satu nilai salah, telusuri operandnya sebelum mengganti nilai tersebut.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(p\to q)\land r$, pada $p=B,q=S,r=B$, nilai $p\to q=S$, sehingga seluruh rumus bernilai $S$. Jika tabel mencatat $B$, periksa kolom implikasi dan konjungsi pada baris itu; jangan mengubah valuasi lain.</li><li><strong>Latihan 1:</strong> Audit tabel empat baris bagi $(p\leftrightarrow q)\lor p$: periksa kelengkapan valuasi dan setiap kolom bantu.</li><li><strong>Latihan 2:</strong> Susun daftar pemeriksaan untuk menemukan satu baris ganda pada tabel tiga variabel sebelum menghitung hasil rumus.</li></ul>
  <h4>Batas Cakupan</h4><p>Audit ini berfokus pada ketepatan mekanis tabel, bukan pembuktian formal. Rujukan utama: Magnus &amp; Zach (2023), Bab 11, Bab 12, bagian 12.1–12.6, Bab 14 dan Bab 15; Levin (2024), bagian 3.1; Stanford Online High School (2025), bagian 9; Open Logic Project (2026), Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Prosedur audit merangkum keterampilan subbab A–D dan menyiapkan pemeriksaan tabel untuk pembahasan keterpenuhan.</p>
  <h4>Kesalahan umum</h4><p>Mengubah nilai akhir tanpa menelusuri kolom penyebab, atau memeriksa hasil perangkai sebelum memastikan baris dan pengelompokan rumus benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tabel kebenaran dengan komputer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas algoritme enumerasi valuasi, implementasi sederhana, dan pemeriksaan hasil tabel kebenaran. Komputer membantu menghindari kekeliruan mekanis, tetapi tidak mengubah makna semantik yang telah dibahas sebelumnya. Enumerasi lengkap tetap membutuhkan waktu dan ruang yang tumbuh eksponensial terhadap banyaknya variabel; bab ini memperkenalkan keterbatasan itu serta gagasan awal keterpenuhan tanpa membahas algoritme solver tingkat lanjut.</p>

  <details>
  <summary><h3>A. Langkah algoritme enumerasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan prosedur sistematis untuk menghasilkan semua valuasi dan menghitung nilai formula.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah penyusunan tabel kebenaran menjadi langkah-langkah yang dapat diikuti manusia maupun program, dengan memastikan tidak ada valuasi yang terlewat atau dihitung lebih dari sekali.</p>
  <h4>Poin bahasan</h4><ul><li>Daftar variabel proposisional yang muncul dalam formula, misalnya $p_1,\ldots,p_n$.</li><li>Enumerasi semua $2^n$ baris valuasi, masing-masing berupa pilihan nilai $B$ atau $S$ bagi setiap variabel.</li><li>Evaluasi subformula dari bagian paling sederhana menuju formula utuh, mengikuti struktur dan cakupan tanda kurung.</li><li>Pencatatan kolom variabel, subformula, dan nilai akhir secara konsisten.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi adalah pemetaan yang memberikan setiap variabel nilai dalam $\{B,S\}$. Untuk variabel $p$, nilai pada valuasi $v$ ditulis $v(p)$. Urutan baris boleh berbeda, asalkan setiap kombinasi nilai muncul tepat sekali. Arti perangkai dasar tidak diulang di sini; lihat Bab 1–2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan menentukan variabel berbeda yang benar-benar muncul. Bangkitkan semua tupel panjang $n$ dari $\{B,S\}^n$. Untuk setiap tupel, tetapkan nilainya pada variabel, lalu hitung subformula menurut pohon sintaksis hingga memperoleh nilai formula. Banyak baris tabel ialah $2^n$. Formula tautologis bernilai $B$ pada semua baris, sedangkan formula terpenuhi jika sedikitnya satu baris bernilai $B$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk formula $(p\land q)\to r$, variabelnya $p,q,r$, sehingga tabel memiliki $2^3=8$ baris. Pada baris $p=B,q=B,r=S$, bagian $p\land q$ bernilai $B$ dan formula utuh bernilai $S$.</li><li><strong>Latihan 1:</strong> Tentukan jumlah baris untuk formula yang variabelnya $p,q,r,s$.</li><li><strong>Latihan 2:</strong> Susun urutan evaluasi subformula untuk $\neg(p\lor q)\leftrightarrow r$.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya enumerasi semantik proposisional hingga, bukan pembuktian formal atau penyederhanaan formula. Rujukan utama: Magnus &amp; Zach (2023), <em>forall x: Calgary</em>, Bab 11, Bab 12 bagian 12.1–12.6, Bab 14 dan Bab 15; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Algoritme ini mengoperasionalkan gagasan valuasi dan tabel kebenaran dari bab sebelumnya. Hasil enumerasi dapat dipakai untuk menguji tautologi, kontradiksi, keterpenuhan, dan hubungan konsekuensi semantik yang dibahas pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah hanya mencatat variabel yang dianggap penting, menggandakan atau melewatkan baris, serta mengevaluasi formula tanpa memperhatikan kurung dan prioritas. Pastikan banyak variabel berbeda adalah $n$ dan banyak baris tepat $2^n$.</p>
  </details>

  <details>
  <summary><h3>B. Contoh pseudokode dan skrip Python</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperlihatkan implementasi minimal enumerasi valuasi dan evaluasi formula yang sama dengan prosedur manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa generator valuasi dapat dipisahkan dari fungsi evaluasi formula, sehingga contoh kecil mudah dijalankan dan diperiksa.</p>
  <h4>Poin bahasan</h4><ul><li>Generator menghasilkan tupel Boolean untuk semua kombinasi.</li><li>Setiap posisi tupel dipasangkan dengan nama variabel yang bersesuaian.</li><li>Fungsi evaluasi menerima satu valuasi dan mengembalikan satu nilai Boolean.</li><li>Pseudokode menyatakan gagasan umum, sedangkan Python memperlihatkan sintaks yang dapat dieksekusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Di dalam program, <code>True</code> mewakili $B$ dan <code>False</code> mewakili $S$. Kamus <code>v</code> menyimpan nilai tiap variabel. Untuk contoh ini, formula yang dievaluasi ialah $p\to q$. Fungsi Python menggunakan bilangan bulat agar baris keluaran True tepat ketika implikasi benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pseudokode: tentukan daftar variabel; untuk setiap tupel nilai dari semua kombinasi, bentuk valuasi; evaluasi formula; cetak valuasi dan hasilnya. Contoh Python berikut memakai generator yang diminta:</p>
  <p><code>from itertools import product<br>
  variabel = ["p", "q"]<br>
  for nilai in product([True, False], repeat=len(variabel)):<br>
  &nbsp;&nbsp;v = dict(zip(variabel, nilai))<br>
  &nbsp;&nbsp;hasil = int(not v["p"]) + int(v["q"]) &gt; 0<br>
  &nbsp;&nbsp;print(v, hasil)</code></p>
  <p>Ekspresi hasil menguji apakah setidaknya salah satu dari kondisi “$p$ bernilai $S$” atau “$q$ bernilai $B$” terpenuhi. Urutan tupel yang dikeluarkan tidak menentukan kebenaran tabel.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $p\to q$, valuasi $p=B,q=S$ memberi <code>hasil = False</code>; valuasi $p=S,q=B$ memberi <code>hasil = True</code>. Dua baris lainnya juga bernilai True.</li><li><strong>Latihan 1:</strong> Ubah daftar variabel dan fungsi evaluasi agar menghitung $\neg p$.</li><li><strong>Latihan 2:</strong> Tambahkan variabel $r$ dan hitung keluaran formula $(p\land q)\to r$ dengan aturan evaluasi yang sesuai.</li></ul>
  <h4>Batas Cakupan</h4><p>Program ini hanya contoh pendidikan untuk formula yang evaluasinya ditulis eksplisit; program tidak mem-parsing formula arbitrer. Rujukan utama: Levin (2024), <em>Discrete Mathematics: An Open Introduction</em>, edisi 3, bagian 3.1; Magnus &amp; Zach (2023), Bab 11 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Struktur program mencerminkan prosedur pada Subbab A. Pemisahan generator dan evaluator memudahkan pengujian, perluasan jumlah variabel, dan perbandingan hasil program dengan tabel yang disusun manual.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan urutan hasil generator dengan urutan tabel tertentu. Pastikan panjang <code>repeat</code> sama dengan banyak variabel dan urutan pada <code>zip</code> konsisten. Mengubah evaluasi tanpa menguji valuasi batas dapat menghasilkan tabel yang tampak masuk akal tetapi keliru.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa keluaran program</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi pemeriksaan independen untuk mendeteksi kesalahan pada generator, pemetaan variabel, atau fungsi evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan pembaca memperlakukan keluaran program sebagai hasil yang harus diverifikasi, bukan sebagai jawaban yang otomatis benar.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa jumlah baris dan keunikan setiap tupel.</li><li>Cocokkan nilai beberapa baris dengan evaluasi manual, termasuk baris yang membuat formula salah.</li><li>Pastikan setiap variabel memperoleh nilai dan tidak tertukar dengan kolom lain.</li><li>Bandingkan hasil akhir dengan kriteria semantik, seperti semua baris benar untuk tautologi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk formula $\varphi$, sebuah valuasi memenuhi $\varphi$ jika nilai formula di bawah valuasi itu adalah $B$. Himpunan valuasi yang memenuhi $\varphi$ dapat diperiksa melalui baris keluaran bernilai True. Kesetaraan semantik dua formula menuntut nilai sama pada setiap valuasi, bukan hanya pada beberapa baris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan empat pemeriksaan: (1) jumlah baris sama dengan $2^n$; (2) tidak ada tupel berulang; (3) evaluasi manual pada valuasi yang dipilih cocok; (4) simpulan akhir mengikuti seluruh kolom hasil. Untuk menguji fungsi implikasi, periksa khusus kasus anteseden $B$ dan konsekuen $S$, serta kasus anteseden $S$. Pemeriksaan ini menargetkan kondisi yang mudah tertukar.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $\neg p\lor q$, valuasi $p=B,q=S$ memberi $\neg p=S$ dan $\neg p\lor q=S$. Tiga valuasi lain memberi $B$, sehingga keluaran dengan dua variabel harus memiliki tepat satu baris bernilai False.</li><li><strong>Latihan 1:</strong> Untuk $\neg(p\land q)$, tentukan jumlah baris dan baris yang bernilai False, lalu bandingkan dengan program.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa mencocokkan hanya satu baris tidak membuktikan seluruh keluaran benar.</li></ul>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini mendukung verifikasi hasil tabel kecil, bukan pembuktian bahwa perangkat lunak umum bebas kesalahan. Rujukan utama: Open Logic Project (2026), <em>Propositional Logic</em>, Definisi 1.13, Teorema 1.15, dan Definisi 1.18; Magnus &amp; Zach (2023), Bab 12 bagian 12.1–12.6.</p>
  <h4>Keterkaitan</h4><p>Nilai baris menjadi dasar untuk menentukan keterpenuhan dan konsekuensi semantik. Pemeriksaan independen menghubungkan implementasi komputer dengan definisi formal, sehingga kesimpulan tidak bergantung pada tampilan tabel semata.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan tautologi hanya dari banyaknya baris benar, atau menyatakan dua formula ekuivalen setelah memeriksa beberapa valuasi. Periksa semua baris, dan bedakan kecocokan pada sampel dengan ekuivalensi yang mensyaratkan kecocokan menyeluruh.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir pertumbuhan waktu eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa metode tabel lengkap cepat menjadi mahal ketika banyak variabel bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan jumlah baris dengan kebutuhan komputasi, tanpa menyamakan pertumbuhan jumlah valuasi dengan waktu aktual yang juga dipengaruhi ukuran formula dan perangkat.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap variabel tambahan menggandakan jumlah valuasi.</li><li>Biaya evaluasi per baris bergantung pada panjang dan struktur formula.</li><li>Waktu dan penyimpanan tabel penuh merupakan dua ukuran berbeda.</li><li>Jumlah besar dapat membuat enumerasi tidak praktis meskipun setiap baris mudah dihitung.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat $n$ variabel berbeda, jumlah kombinasi valuasi adalah $2^n$. Dengan evaluasi yang membutuhkan waktu paling banyak sebanding dengan panjang formula $m$ per baris, pendekatan langsung memerlukan waktu sekitar $m2^n$, selain biaya keluaran atau penyimpanan yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menaksir skala, hitung $2^n$ terlebih dahulu. Secara konkret, $2^{10}=1.024$ baris, $2^{20}=1.048.576$ baris, dan $2^{30}=1.073.741.824$ baris. Kenaikan sepuluh variabel mengalikan jumlah baris dengan $1.024$. Estimasi ini menghitung valuasi, bukan detik; untuk mengubahnya menjadi waktu, ukur laju evaluasi pada perangkat dan formula yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Formula dengan sepuluh variabel berbeda memerlukan $2^{10}=1.024$ baris. Menambah sepuluh variabel menjadi dua puluh menaikkan jumlah itu menjadi $1.048.576$, tepat $1.024$ kali lebih banyak.</li><li><strong>Latihan 1:</strong> Hitung faktor kenaikan dari dua puluh menjadi tiga puluh variabel.</li><li><strong>Latihan 2:</strong> Jelaskan mengapa formula pendek dengan banyak variabel tetap dapat memerlukan enumerasi besar.</li></ul>
  <h4>Batas Cakupan</h4><p>Estimasi ini menyatakan skala enumerasi langsung, bukan batas waktu tepat untuk setiap implementasi atau klaim bahwa semua metode penyelesaian mempunyai biaya sama. Rujukan utama: Levin (2024), bagian 3.1; Magnus &amp; Zach (2023), Bab 15; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Eksponensialnya jumlah baris menjelaskan mengapa tabel lengkap efektif untuk contoh kecil tetapi bukan selalu pilihan praktis. Batas ini memotivasi pengenalan metode pencarian keterpenuhan yang tidak harus mencetak seluruh tabel.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut pertumbuhan sebagai linear karena hanya satu variabel ditambahkan pada satu langkah. Jangan pula menyimpulkan bahwa waktu tepat berlipat ganda pada setiap program; jumlah valuasi berlipat ganda, sedangkan biaya lainnya bergantung pada implementasi dan formula.</p>
  </details>

  <details>
  <summary><h3>E. Batas enumerasi dan pengantar konsep SAT</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan enumerasi valuasi dengan pertanyaan keterpenuhan dan menunjukkan batas materi yang akan dipelajari lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pertanyaan dasar SAT, yaitu apakah ada valuasi yang membuat formula bernilai $B$, serta mengapa pertanyaan itu berbeda dari mencetak seluruh tabel.</p>
  <h4>Poin bahasan</h4><ul><li>Masalah SAT menerima formula proposisional dan menanyakan apakah formula itu terpenuhi.</li><li>Satu valuasi yang memenuhi menjadi saksi jawaban “ya”.</li><li>Enumerasi dapat menjawab SAT dengan memeriksa semua valuasi, tetapi tidak selalu perlu menyajikan semua baris.</li><li>Solver modern dapat memakai strategi pencarian dan penyederhanaan yang tidak dibahas di sini.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Formula $\varphi$ terpenuhi jika ada valuasi $v$ sehingga $v(\varphi)=B$. Masalah SAT menanyakan keberadaan valuasi tersebut. Sebaliknya, formula tautologis bernilai $B$ pada setiap valuasi. Satu valuasi saksi cukup untuk membuktikan keterpenuhan, tetapi untuk menyimpulkan tidak ada valuasi yang memenuhi diperlukan alasan yang mencakup seluruh kemungkinan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode langsung menguji valuasi satu demi satu sampai menemukan saksi atau menghabiskan seluruh ruang pencarian. Jika saksi ditemukan, formula terpenuhi; jika semua kemungkinan selesai dan tidak ada saksi, formula tidak terpenuhi. Bedakan berhenti setelah saksi ditemukan dari klaim bahwa seluruh tabel sudah diperiksa. SAT berkaitan dengan keberadaan model, bukan keharusan mencetak tabel utuh.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $p\land\neg q$, valuasi $p=B,q=S$ memberi nilai $B$, sehingga formula terpenuhi tanpa perlu memeriksa baris lain untuk menjawab SAT.</li><li><strong>Latihan 1:</strong> Tentukan apakah $p\land\neg p$ terpenuhi dengan memeriksa semua valuasi.</li><li><strong>Latihan 2:</strong> Bedakan bukti keterpenuhan dari alasan bahwa suatu formula tidak terpenuhi.</li></ul>
  <h4>Batas Cakupan</h4><p>Kompleksitas NP-lengkap penuh dan solver CDCL dibahas terpisah di Ilmu Komputer. Subbab ini hanya memberi pengantar semantik SAT dan enumerasi. Rujukan utama: Open Logic Project (2026), Definisi 1.13, Teorema 1.15, dan Definisi 1.18; Magnus &amp; Zach (2023), Bab 14 dan Bab 15.</p>
  <h4>Keterkaitan</h4><p>Konsep SAT menerapkan gagasan keterpenuhan pada pencarian valuasi. Enumerasi memberi prosedur keputusan yang jelas untuk jumlah variabel terbatas, sementara perkembangan algoritme SAT menjadi topik lanjutan yang mengatasi keterbatasan praktis tabel lengkap.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap menemukan satu baris benar membuktikan tautologi; itu hanya membuktikan keterpenuhan. Jangan pula menyatakan formula tidak terpenuhi hanya karena sejumlah percobaan gagal, kecuali seluruh kemungkinan telah diperiksa atau tersedia argumen yang sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Latihan tabel campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan latihan tabel kebenaran, keterpenuhan, konsistensi, dan validitas argumen. Fokusnya ialah menerapkan prosedur yang telah dipelajari, memeriksa hasil secara sistematis, serta mendiagnosis kesalahan; definisi lengkap perangkai dasar tidak diulang dan dapat dirujuk pada Bab 1–2.</p>
  <details>
  <summary><h3>A. Soal dua atom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penyusunan tabel lengkap dan pembacaan hasil untuk rumus dengan dua atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun semua valuasi bagi dua atom, menghitung kolom antara, lalu menentukan valuasi yang memenuhi rumus.</p>
  <h4>Poin bahasan</h4><ul><li>Empat baris valuasi untuk $p$ dan $q$.</li><li>Urutan kolom mengikuti struktur rumus, dari subrumus ke rumus utama.</li><li>Kolom akhir menentukan apakah rumus terpenuhi pada suatu valuasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $v(p),v(q)\in\{B,S\}$. Nilai $B$ berarti benar dan $S$ berarti salah. Keterpenuhan pada satu valuasi ditandai ketika kolom rumus bernilai $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rumus $(p\leftrightarrow q)\land(p\to\neg q)$, hitung kolom $p\leftrightarrow q$, $p\to\neg q$, lalu konjungsi akhir. Dengan urutan baris $BB,BS,SB,SS$, hasil kolom akhir berturut-turut ialah $S,S,S,B$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $v(p)=S$ dan $v(q)=S$, diperoleh $p\leftrightarrow q=B$ serta $p\to\neg q=B$, sehingga seluruh rumus bernilai $B$. Rumus terpenuhi pada baris ini.</li><li><strong>Latihan 1:</strong> Lengkapi kolom subrumus pada keempat baris dan tandai semua valuasi yang memenuhi rumus.</li><li><strong>Latihan 2:</strong> Tentukan apakah rumus itu tautologi, kontradiksi, atau kontingensi, dengan alasan dari kolom akhir.</li></ul>
  <h4>Batas Cakupan</h4><p>Latihan dibatasi pada evaluasi dua atom dan klasifikasi berdasarkan tabel, tanpa pembuktian deduktif. Rujukan utama: Magnus &amp; Zach (2023), Bab 11, Bab 12 bagian 12.1–12.6, Bab 14 dan Bab 15; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Latihan ini menerapkan notasi valuasi dan aturan tabel yang diperkenalkan sebelumnya, lalu menyiapkan latihan dengan tiga atom.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar urutan nilai pada baris atau menghitung konjungsi akhir sebelum kedua kolom pasangannya tersedia. Periksa khususnya baris ketika kedua atom bernilai $S$.</p>
  </details>
  <details>
  <summary><h3>B. Soal tiga atom</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengembangkan latihan tabel ke tiga atom dan menekankan penghitungan bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan delapan baris valuasi dan menghitung implikasi yang memiliki subrumus majemuk pada kedua sisinya.</p>
  <h4>Poin bahasan</h4><ul><li>Susun seluruh kombinasi nilai untuk $p,q,r$.</li><li>Hitung $p\lor r$, kemudian gabungkan dengan $\neg q$.</li><li>Bandingkan anteseden dan konsekuen sebelum mengisi implikasi akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi ditulis sebagai urutan nilai $p,q,r$. Rumus terpenuhi pada baris yang kolom akhirnya bernilai $B$; baris dengan nilai $S$ menjadi saksi bahwa rumus tidak tautologis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $((p\lor r)\land\neg q)\to(p\land r)$, gunakan urutan $BBB,BBS,BSB,BSS,SBB,SBS,SSB,SSS$. Kolom akhir berturut-turut ialah $B,B,B,S,B,B,S,B$. Jadi dua baris menghasilkan $S$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $v(p)=B,v(q)=S,v(r)=S$, anteseden bernilai $B$ dan konsekuen bernilai $S$, sehingga implikasi bernilai $S$.</li><li><strong>Latihan 1:</strong> Lengkapi tabel dengan kolom untuk semua subrumus, bukan hanya kolom akhir.</li><li><strong>Latihan 2:</strong> Sebutkan dua valuasi yang memalsukan rumus dan jelaskan nilai anteseden serta konsekuennya.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya tabel proposisional hingga tiga atom, bukan penyederhanaan aljabar atau metode selain tabel. Rujukan utama: Magnus &amp; Zach (2023), Bab 11 dan Bab 12 bagian 12.1–12.6; Levin (2024), bagian 3.1; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Struktur subrumus dan evaluasi implikasi menjadi bekal untuk menguji himpunan kalimat pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah mengisi implikasi sebagai salah hanya karena salah satu sisinya salah. Implikasi bernilai $S$ hanya jika antesedennya $B$ dan konsekuennya $S$.</p>
  </details>
  <details>
  <summary><h3>C. Soal keterpenuhan dan konsistensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan keterpenuhan satu rumus dari konsistensi suatu himpunan rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari satu valuasi bersama yang membuat semua anggota himpunan bernilai benar, atau menyimpulkan bahwa tidak ada valuasi demikian.</p>
  <h4>Poin bahasan</h4><ul><li>Uji setiap rumus pada valuasi yang sama.</li><li>Satu baris yang memenuhi seluruh anggota cukup menjadi saksi konsistensi.</li><li>Jika tidak ada baris demikian, himpunan tidak konsisten.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan rumus konsisten jika terdapat valuasi yang memenuhi setiap anggotanya. Tulis himpunan soal sebagai $\{p\to\neg q,\ q\lor r,\ \neg r\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel bersama untuk atom $p,q,r$, lalu periksa kolom ketiga anggota. Dari $\neg r$ harus diperoleh $r=S$; agar $q\lor r$ bernilai $B$, diperlukan $q=B$. Agar $p\to\neg q$ tetap $B$ ketika $\neg q=S$, harus berlaku $p=S$.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Valuasi $v(p)=S,v(q)=B,v(r)=S$ memberi $p\to\neg q=B$, $q\lor r=B$, dan $\neg r=B$. Himpunan konsisten.</li><li><strong>Latihan 1:</strong> Verifikasi ketiga nilai rumus dengan kolom subrumus yang sesuai.</li><li><strong>Latihan 2:</strong> Tentukan apakah mengubah anggota terakhir menjadi $r$ menghasilkan himpunan konsisten. Berikan saksi atau tunjukkan pertentangan.</li></ul>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menggunakan pencarian valuasi pada tabel proposisional. Rujukan utama: Open Logic Project (2026), Definisi 1.13 dan Definisi 1.18; Magnus &amp; Zach (2023), Bab 12 bagian 12.1–12.6 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Keterpenuhan tiap anggota secara bersama menjadi dasar untuk memahami model dan untuk membedakan konsistensi dari validitas argumen.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai valuasi berbeda untuk memenuhi anggota yang berbeda. Konsistensi menuntut satu valuasi yang memenuhi semuanya sekaligus.</p>
  </details>
  <details>
  <summary><h3>D. Soal validitas argumen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan tabel untuk menguji apakah kesimpulan mengikuti dari semua premis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji validitas dengan mencari kemungkinan baris yang membuat seluruh premis benar dan kesimpulan salah.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai semua premis dan kesimpulan pada baris yang sama.</li><li>Baris penyangkal harus membuat semua premis $B$ dan kesimpulan $S$.</li><li>Tidak adanya baris penyangkal menandakan argumen valid.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Argumen ditulis $p\lor q,\ p\to r,\ q\to r\therefore r$. Simbol $\therefore$ memisahkan premis dari kesimpulan dan bukan perangkai di dalam rumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa delapan valuasi untuk $p,q,r$. Jika semua premis bernilai $B$, maka $p\lor q=B$, sehingga setidaknya salah satu dari $p,q$ bernilai $B$. Dari premis terkait, diperoleh $r=B$. Maka tidak ada baris yang membuat semua premis benar dan kesimpulan salah.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $v(p)=B,v(q)=S,v(r)=B$, ketiga premis bernilai $B$ dan kesimpulan $r$ bernilai $B$. Baris ini bukan penyangkal.</li><li><strong>Latihan 1:</strong> Lengkapi tabel argumen dan tandai baris ketika semua premis bernilai $B$.</li><li><strong>Latihan 2:</strong> Uji argumen dengan premis $p\lor q$ dan kesimpulan $p$. Cari baris penyangkal atau nyatakan tidak ada.</li></ul>
  <h4>Batas Cakupan</h4><p>Validitas dibatasi pada argumen proposisional dan pemeriksaan tabel, tanpa sistem pembuktian formal. Rujukan utama: Open Logic Project (2026), Teorema 1.15; Magnus &amp; Zach (2023), Bab 14 dan Bab 15; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Uji baris penyangkal menghubungkan tabel dengan konsekuensi logis, yang ditandai dengan $\models$.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan argumen tidak valid hanya karena ada baris dengan kesimpulan $S$. Baris itu harus membuat semua premis bernilai $B$.</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan dan rubrik pemeriksaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyediakan cara memeriksa tabel dan menilai jawaban berdasarkan ketepatan proses maupun simpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa tabel lengkap, nilai kolom akhir benar, dan simpulan mengikuti bukti yang tersedia.</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah baris untuk $n$ atom harus $2^n$.</li><li>Setiap kolom subrumus diperiksa sebelum kolom utama.</li><li>Simpulan harus merujuk pada baris saksi atau ketiadaan baris penyangkal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $v$ untuk satu valuasi, $\models$ untuk hubungan pemenuhan, dan $\equiv$ untuk kesetaraan logis bila membandingkan dua rumus. Notasi tersebut tidak menggantikan pemeriksaan setiap baris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rubrik pemeriksaan: 1 poin untuk jumlah dan susunan valuasi; 1 poin untuk kolom subrumus; 1 poin untuk kolom utama; 1 poin untuk simpulan yang benar; 1 poin untuk alasan berbasis tabel. Untuk tabel argumen, poin kolom utama mencakup penandaan baris penyangkal secara tepat.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(p\land q)\to p$, dengan urutan $BB,BS,SB,SS$, kolom akhir ialah $B,B,B,B$. Karena $p\land q=B$ hanya pada baris $BB$ dan di sana $p=B$, hasilnya tautologi.</li><li><strong>Latihan 1:</strong> Nilai jawaban tabel yang memiliki satu baris hilang: jelaskan komponen rubrik yang belum terpenuhi.</li><li><strong>Latihan 2:</strong> Susun daftar pemeriksaan singkat sebelum menyimpulkan suatu rumus kontingensi.</li></ul>
  <h4>Batas Cakupan</h4><p>Rubrik ini menilai tabel proposisional dasar dan tidak menetapkan bobot untuk pembuktian lain. Rujukan utama: Magnus &amp; Zach (2023), Bab 11, Bab 12 bagian 12.1–12.6, Bab 14 dan Bab 15; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Rubrik menjadi alat kendali mutu bagi semua latihan dalam bab ini, khususnya saat hasil tabel dipakai untuk menyatakan keterpenuhan atau validitas.</p>
  <h4>Kesalahan umum</h4><p>Jawaban akhir yang tepat tanpa tabel atau alasan yang memadai belum menunjukkan prosedur yang benar. Sebaliknya, tabel dengan simpulan yang bertentangan dengan kolom akhir tetap memerlukan koreksi.</p>
  </details>
  <details>
  <summary><h3>F. Soal diagnosis kesalahan tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menemukan kesalahan lokal dan menelusuri dampaknya terhadap simpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesalahan susunan baris, evaluasi subrumus, dan pembacaan kolom akhir.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa dahulu valuasi yang tercantum.</li><li>Uji nilai subrumus sesuai struktur kurung.</li><li>Telusuri apakah satu kesalahan mengubah simpulan akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diagnosis harus menyebutkan baris, kolom yang keliru, nilai yang seharusnya, dan akibatnya. Jangan menyebut hasil tabel salah tanpa menunjukkan lokasi kesalahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus $p\to(q\lor r)$. Untuk setiap baris, evaluasi $q\lor r$ lebih dahulu, lalu gunakan nilai itu sebagai konsekuen implikasi. Bandingkan hasil hitung ulang dengan tabel yang diberikan.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $v(p)=B,v(q)=S,v(r)=B$, diperoleh $q\lor r=B$, sehingga $p\to(q\lor r)=B$. Jika tabel mencatat $S$ pada baris ini, kesalahannya berada pada evaluasi implikasi atau kolom konsekuen.</li><li><strong>Latihan 1:</strong> Periksa tabel dengan urutan valuasi tiga atom yang melewatkan satu kombinasi. Tentukan baris yang hilang.</li><li><strong>Latihan 2:</strong> Berikan koreksi untuk tabel yang menghitung $p\to(q\lor r)$ sebelum menentukan kolom $q\lor r$.</li></ul>
  <h4>Batas Cakupan</h4><p>Diagnosis terbatas pada kesalahan tabel untuk rumus proposisional, bukan kekeliruan dalam pembuktian formal. Rujukan utama: Magnus &amp; Zach (2023), Bab 11 dan Bab 12 bagian 12.1–12.6; Open Logic Project (2026), Definisi 1.13; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Diagnosis melengkapi rubrik pemeriksaan dengan langkah koreksi, sehingga tabel dapat diperbaiki sebelum dipakai menarik simpulan.</p>
  <h4>Kesalahan umum</h4><p>Jangan memperbaiki kolom akhir tanpa meninjau nilai subrumus yang mendasarinya. Kesalahan pada satu kolom antara dapat menjalar ke beberapa hasil berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita tabel kebenaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerjemahan aturan berbahasa alami menjadi rumus proposisional, evaluasi rumus melalui tabel, serta penarikan kesimpulan tentang kondisi yang memenuhi aturan. Fokusnya ialah membaca struktur syarat secara cermat, bukan mengulang definisi perangkai dasar; untuk definisi tersebut, rujuk Bab 1–2. Contoh memakai konteks akses perpustakaan digital dan pengiriman logistik, dengan arti $p$, $q$, dan $r$ ditetapkan sesuai kebutuhan tiap soal.</p>

  <details>
  <summary><h3>A. Membaca dan mengisolasi aturan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan fakta, syarat, dan hasil sebelum aturan cerita diterjemahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat mengenali pernyataan atomik dan menentukan hubungan logis yang dinyatakan oleh kalimat aturan.</p>
  <h4>Poin bahasan</h4><ul><li>Catat arti setiap simbol proposisional sebelum menyusun rumus.</li><li>Tandai kata seperti “dan”, “atau”, “jika”, “hanya jika”, “kecuali”, dan “tidak”.</li><li>Bedakan syarat yang harus dipenuhi bersama dari beberapa jalur yang masing-masing cukup.</li><li>Perhatikan cakupan kata negasi dan bagian kalimat yang menjadi konsekuen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam satu soal, tetapkan $p$: pemohon merupakan anggota, $q$: identitas pemohon terverifikasi, dan $r$: kuota akses tersedia. Nilai $B$ menyatakan benar dan $S$ menyatakan salah. Notasi valuasi ditulis $v(p)\in\{B,S\}$, dengan cara serupa untuk $q$ dan $r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan kalimat menjadi klausa pendek, tentukan apakah klausa digabungkan atau membentuk syarat, lalu uji apakah susunan tersebut mempertahankan makna kalimat. Contoh: aturan “akses diberikan jika pemohon anggota dan kuota tersedia” menyebut dua syarat yang diperlukan bersama bagi pemberian akses. Jika $p$ dan $r$ berarti anggota dan kuota tersedia, sedangkan $a$ berarti akses diberikan, struktur arah syaratnya ialah $(p\land r)\to a$. Jangan menyisipkan verifikasi $q$ bila cerita tidak menyebutkannya.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk aturan $p\land(q\lor r)$, ambil $v(p)=B$, $v(q)=S$, $v(r)=B$. Karena $q\lor r$ bernilai $B$, seluruh rumus bernilai $B$.</li><li><strong>Latihan 1:</strong> Isolasi syarat pada aturan akses yang mensyaratkan keanggotaan dan verifikasi.</li><li><strong>Latihan 2:</strong> Jelaskan perbedaan antara “anggota atau terverifikasi” dan “anggota serta terverifikasi”.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada pembacaan klausa dan pemetaan syarat, tanpa membahas formalitas semantik lanjutan. Rujukan utama: Magnus &amp; Zach (2023), Bab 11 dan Bab 12 bagian 12.1–12.6; Levin (2024), bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Hasil isolasi aturan menjadi bahan untuk menyusun rumus pada Subbab B dan memeriksa tafsir alternatif pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap urutan klausa menentukan arah implikasi, atau menganggap “atau” selalu eksklusif. Makna harus ditentukan dari kalimat dan konteks, bukan dari urutan kata semata.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun rumus proposisional</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah aturan yang telah diisolasi menjadi rumus dengan tanda kurung dan arah implikasi yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menyusun rumus proposisional yang mewakili aturan cerita dan menjelaskan fungsi setiap bagiannya.</p>
  <h4>Poin bahasan</h4><ul><li>Tetapkan satu arti tetap bagi setiap proposisi atomik.</li><li>Gunakan tanda kurung untuk menampilkan cakupan syarat majemuk.</li><li>Bedakan “jika” dari “hanya jika” dengan menguji arah syarat.</li><li>Pastikan rumus tidak memasukkan kondisi yang tidak terdapat dalam cerita.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $p$: pengirim terdaftar sebagai anggota, $q$: paket telah diverifikasi, dan $r$: kuota pengiriman tersedia. Untuk kalimat “jika pengirim anggota dan paket terverifikasi, pengiriman dijadwalkan”, lambangkan hasil dengan $s$: pengiriman dijadwalkan. Definisi atomik berlaku hanya untuk soal ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan dahulu syarat yang harus hadir bersama, kemudian hubungkan kelompok tersebut dengan hasil. Aturan di atas menjadi $(p\land q)\to s$. Untuk memeriksa arah, tanyakan: bila syarat terpenuhi, apakah aturan menjanjikan hasil? Sebaliknya, “pengiriman dijadwalkan hanya jika kuota tersedia” menempatkan kuota sebagai syarat perlu, sehingga bentuknya $s\to r$. Jangan menyamakan dua arah itu tanpa kata atau konteks yang mendukungnya.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Evaluasi $(p\land q)\to r$ pada $v(p)=B$, $v(q)=B$, $v(r)=S$. Anteseden bernilai $B$ dan konsekuen $S$, sehingga implikasi bernilai $S$.</li><li><strong>Latihan 1:</strong> Rumuskan “akses tersedia hanya jika identitas terverifikasi” dengan $a$ sebagai akses tersedia dan $q$ sebagai verifikasi.</li><li><strong>Latihan 2:</strong> Rumuskan aturan bahwa pengiriman dijadwalkan bila anggota atau kuota prioritas tersedia.</li></ul>
  <h4>Batas Cakupan</h4><p>Bahasan mencakup penerjemahan kalimat bersyarat dan gabungan proposisi, bukan analisis sintaksis bahasa alami secara menyeluruh. Rujukan utama: Magnus &amp; Zach (2023), Bab 11, Bab 12 bagian 12.1–12.6, Bab 14, dan Bab 15; Open Logic Project (2026), Definisi 1.13 dan Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Rumus yang tersusun menjadi masukan untuk tabel evaluasi pada Subbab C. Pembacaan arah syarat juga mendukung pemeriksaan ambiguitas pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menaruh hasil sebagai anteseden, menghilangkan tanda kurung pada syarat majemuk, atau menafsirkan “hanya jika” sebagai arah yang terbalik.</p>
  </details>

  <details>
  <summary><h3>C. Mengisi tabel evaluasi aturan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan baris valuasi untuk memeriksa apakah suatu aturan benar pada setiap kombinasi nilai atomiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat membangun tabel evaluasi, menghitung kolom antara, dan menentukan baris yang membuat aturan benar atau salah.</p>
  <h4>Poin bahasan</h4><ul><li>Untuk tiga proposisi atomik, susun seluruh $2^3$ kombinasi nilai.</li><li>Hitung subrumus sebelum kolom rumus utama.</li><li>Gunakan urutan kolom yang konsisten agar tidak melewatkan valuasi.</li><li>Bedakan evaluasi satu baris dari pemeriksaan seluruh tabel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel evaluasi mencantumkan nilai setiap atomik dan nilai subrumus yang diperlukan. Dalam konteks ini, $p$ berarti anggota, $q$ berarti verifikasi berhasil, dan $r$ berarti kuota tersedia. Nilai rumus pada suatu baris ditentukan oleh valuasi baris tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk aturan $(p\to q)\land(q\to r)$, buat kolom $p\to q$, $q\to r$, lalu konjungsi keduanya. Pada baris $v(p)=B$, $v(q)=B$, $v(r)=S$, kolom pertama bernilai $B$, kolom kedua bernilai $S$, sehingga rumus utama bernilai $S$. Ulangi prosedur untuk setiap baris. Hanya setelah seluruh baris diperiksa, simpulkan apakah rumus benar pada semua valuasi atau hanya pada sebagian.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(p\to q)\land(q\to r)$ dengan $v(p)=B$, $v(q)=B$, $v(r)=S$, hasilnya $B\land S=S$.</li><li><strong>Latihan 1:</strong> Lengkapi tabel $p\to(q\land r)$ untuk seluruh valuasi $p$, $q$, dan $r$.</li><li><strong>Latihan 2:</strong> Tentukan baris yang membuat $(p\lor q)\to r$ bernilai $S$.</li></ul>
  <h4>Batas Cakupan</h4><p>Fokusnya tabel hingga tiga atomik dan evaluasi rumus, bukan penyederhanaan rangkaian logika atau pembuktian sistem formal. Rujukan utama: Magnus &amp; Zach (2023), Bab 12 bagian 12.1–12.6; Open Logic Project (2026), Teorema 1.15; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Tabel lengkap menyediakan bukti terstruktur untuk menentukan kondisi pemenuh pada Subbab D dan membandingkan bacaan alternatif pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menghitung kolom utama sebelum subrumus, mengulang baris, atau menyimpulkan aturan selalu benar berdasarkan satu baris saja.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan kondisi yang memenuhi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan baris bernilai benar sebagai kondisi yang memenuhi rumus aturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menyebutkan valuasi yang memenuhi aturan, membedakannya dari yang melanggar, dan menjelaskan simpulan dalam bahasa konteks.</p>
  <h4>Poin bahasan</h4><ul><li>Pilih baris yang nilai rumus utamanya $B$.</li><li>Nyatakan kembali nilai atomik dalam kata-kata yang sesuai konteks.</li><li>Periksa apakah syarat cerita membatasi kemungkinan hasil secara cukup jelas.</li><li>Jangan menyimpulkan bahwa satu kondisi merupakan satu-satunya kondisi tanpa memeriksa tabel lengkap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Suatu valuasi memenuhi rumus jika rumus bernilai $B$ di bawah valuasi tersebut. Gunakan $p$: anggota, $q$: verifikasi berhasil, dan $r$: kuota tersedia. Notasi $v\models\varphi$ menyatakan bahwa valuasi $v$ memenuhi rumus $\varphi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rumus, tandai semua baris bernilai $B$, lalu terjemahkan masing-masing baris kembali ke cerita. Sebagai contoh, aturan $ (p\lor q)\land\neg r$ menyatakan bahwa setidaknya salah satu dari keanggotaan atau verifikasi berlaku, sementara kuota tidak tersedia. Untuk $v(p)=S$, $v(q)=B$, dan $v(r)=S$, kedua bagian bernilai $B$, maka $v\models (p\lor q)\land\neg r$. Baris ini memenuhi rumus, tetapi belum tentu satu-satunya baris yang memenuhinya.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Untuk $(p\lor q)\land\neg r$ pada $v(p)=S$, $v(q)=B$, $v(r)=S$, hasilnya $B\land B=B$.</li><li><strong>Latihan 1:</strong> Daftar semua valuasi yang memenuhi $p\to(q\land r)$.</li><li><strong>Latihan 2:</strong> Terjemahkan satu baris pemenuh dari $(p\land q)\lor r$ ke aturan pengiriman.</li></ul>
  <h4>Batas Cakupan</h4><p>Subbab membahas pemenuhan rumus oleh valuasi dan pembacaan hasil tabel, tanpa memperluas pembahasan ke konsekuensi logis dari kumpulan premis. Rujukan utama: Open Logic Project (2026), Definisi 1.13 dan Teorema 1.15; Magnus &amp; Zach (2023), Bab 12 bagian 12.1–12.6 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Kesimpulan kondisi pemenuh merangkum hasil evaluasi Subbab C. Perbandingan kondisi yang memenuhi untuk dua rumus membantu mengungkap perbedaan tafsir pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan “memenuhi rumus” dengan “memenuhi semua aturan yang mungkin”, dan jangan mengubah nilai $S$ menjadi fakta yang tidak disebutkan dalam cerita.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ambiguitas bahasa alami</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pembacaan formal yang mungkin ketika cakupan frasa atau arah syarat dalam cerita belum tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat mengenali kalimat yang memungkinkan lebih dari satu pemetaan dan menjelaskan informasi yang diperlukan untuk memilih rumus.</p>
  <h4>Poin bahasan</h4><ul><li>Periksa cakupan negasi dan frasa bersyarat.</li><li>Bandingkan rumus alternatif melalui valuasi pembeda.</li><li>Bedakan ambiguitas bahasa dari perbedaan nilai dalam satu tabel.</li><li>Ajukan pertanyaan klarifikasi tentang hubungan syarat dan hasil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan $p$: anggota, $q$: identitas terverifikasi, dan $r$: kuota tersedia. Kalimat ringkas yang menyebut akses hanya saat anggota, verifikasi, dan kuota terkait dapat tidak memastikan apakah tiga syarat menjadi satu kelompok atau apakah kuota merupakan syarat terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan, misalnya, $p\to(q\land r)$ dengan $(p\to q)\land r$. Rumus pertama menyatakan bahwa keanggotaan menjamin verifikasi dan kuota; rumus kedua menuntut kuota tersedia tanpa syarat, selain implikasi ke verifikasi. Pada $v(p)=S$, $v(q)=S$, $v(r)=S$, rumus pertama bernilai $B$, sedangkan rumus kedua bernilai $S$. Valuasi ini membuktikan bahwa kedua bacaan tidak setara. Tanyakan apakah kuota harus tersedia selalu atau hanya ketika pemohon anggota.</p>
  <h4>Contoh &amp; latihan</h4><ul><li><strong>Contoh terhitung:</strong> Pada $v(p)=S$, $v(q)=S$, $v(r)=S$, $p\to(q\land r)=B$, sedangkan $(p\to q)\land r=S$.</li><li><strong>Latihan 1:</strong> Cari valuasi pembeda untuk $p\to(q\lor r)$ dan $(p\to q)\lor r$.</li><li><strong>Latihan 2:</strong> Tulis ulang aturan pengiriman agar jelas apakah verifikasi dan kuota merupakan syarat bersama.</li></ul>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada ambiguitas yang berpengaruh terhadap rumus proposisional, bukan kajian linguistik umum atau logika modal. Rujukan utama: Magnus &amp; Zach (2023), Bab 11, Bab 12 bagian 12.1–12.6, Bab 14, dan Bab 15; Levin (2024), bagian 3.1; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menguji ketepatan hasil Subbab A–D: rumus, tabel, dan simpulan hanya dapat diandalkan setelah tafsir kalimat ditetapkan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memilih satu rumus tanpa menyebut asumsi, atau menganggap rumus yang tampak mirip selalu setara. Gunakan valuasi pembeda dan nyatakan tafsir yang dipakai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengaturan lampu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan aturan nyala lampu dengan tiga masukan proposisional, lalu menguji seluruh delapan valuasi untuk membedakan kondisi lampu menyala, padam, dan konflik aturan. Model yang digunakan menetapkan bahwa lampu menyala hanya ketika sakelar utama aktif, sensor mendeteksi orang, dan mode siang hari tidak aktif. Pembahasan berfokus pada pembacaan aturan, penyusunan rumus, evaluasi tabel, dan batas abstraksi proposisional, bukan pada perancangan perangkat fisik.</p>

  <details>
  <summary><h3>A. Membaca aturan nyala</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerjemahkan deskripsi sistem tiga sensor menjadi kondisi yang dapat diuji secara logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi arti setiap masukan dan membedakan syarat yang harus terpenuhi bersama dari syarat yang meniadakan nyala.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Gunakan $p$ untuk “sakelar utama aktif”, $q$ untuk “sensor gerak mendeteksi orang”, dan $r$ untuk “mode siang hari aktif”.</li>
  <li>Aturan kasus: lampu menyala jika sakelar aktif dan ada deteksi gerak, dengan syarat mode siang tidak aktif. Ketiga kondisi ini bersifat tegas, bukan perkiraan.</li>
  <li>Nilai $B$ menyatakan proposisi benar dan $S$ menyatakan proposisi salah. Dengan demikian, $\neg r$ menyatakan mode siang tidak aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $L$ berarti “lampu menyala”. Aturan yang dipilih ialah $L=p\land(q\land\neg r)$. Pengelompokan menunjukkan bahwa deteksi gerak dan ketiadaan mode siang harus berlaku bersama, dan keseluruhan syarat itu juga harus disertai sakelar utama aktif. Makna perangkai dasar dirujuk pada Bab 1–2, bukan diulang di sini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urai kalimat aturan menjadi tiga uji: nilai $p$, nilai $q$, dan nilai $\neg r$. Lampu menyala hanya jika seluruh uji bernilai $B$. Jika salah satu bernilai $S$, rumus $L$ bernilai $S$. Dalam model ini tidak ada syarat override tambahan yang dapat membuat lampu menyala ketika salah satu syarat utama gagal.</p>
  <h4>Contoh &amp; latihan</h4><ul>
  <li><strong>Contoh terhitung:</strong> Untuk $p=B$, $q=B$, dan $r=S$, diperoleh $\neg r=B$ serta $L=B\land(B\land B)=B$.</li>
  <li><strong>Latihan 1:</strong> Nyatakan dengan kata-kata apa arti keadaan $p=S$, $q=B$, dan $r=S$ bagi aturan lampu.</li>
  <li><strong>Latihan 2:</strong> Jelaskan mengapa $r=B$ menggagalkan syarat nyala, sekalipun $p=B$ dan $q=B$.</li>
  </ul>
  <h4>Batas Cakupan</h4><p>Subbab ini menetapkan interpretasi kasus, bukan mengklaim bahwa semua sistem lampu memakai aturan tersebut. Rujukan utama: Magnus &amp; Zach (2023), Bab 11 dan Bab 12, bagian 12.1–12.6; Levin (2024), edisi 3, bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Interpretasi proposisi menjadi dasar penyusunan rumus pada Subbab B dan penetapan keluaran pada tabel Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca “mode siang tidak aktif” sebagai $r$. Kondisi itu adalah $\neg r$. Jangan pula menganggap deteksi gerak saja cukup untuk menyalakan lampu.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun rumus sistem sakelar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membentuk rumus keluaran dari syarat nyala dan memastikan lingkup setiap perangkai terbaca tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan aturan sistem sebagai rumus proposisional yang dapat dievaluasi pada setiap kombinasi masukan.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Masukan sistem ialah $p$, $q$, dan $r$; keluaran yang ditentukan ialah $L$.</li>
  <li>Nyala mensyaratkan sakelar aktif, deteksi orang, dan mode siang tidak aktif secara serentak.</li>
  <li>Rumus tidak menyatakan bahwa lampu menyala ketika sakelar utama tidak aktif ataupun ketika mode siang aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi keluaran ditulis $L=p\land(q\land\neg r)$. Tanda kurung mengelompokkan deteksi gerak bersama negasi mode siang. Karena $\land$ asosiatif dalam evaluasi tabel kebenaran, rumus ini juga dapat ditulis $(p\land q)\land\neg r$ tanpa mengubah nilai. Notasi $v(x)$ menyatakan nilai kebenaran proposisi $x$ pada satu valuasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menghitung keluaran, tentukan terlebih dahulu $v(\neg r)$: nilainya $B$ jika $v(r)=S$, dan $S$ jika $v(r)=B$. Setelah itu hitung konjungsi bagian dalam, lalu konjungsi dengan $p$. Secara ringkas, $v(L)=B$ tepat ketika $v(p)=B$, $v(q)=B$, dan $v(r)=S$; pada semua valuasi lain, $v(L)=S$.</p>
  <h4>Contoh &amp; latihan</h4><ul>
  <li><strong>Contoh terhitung:</strong> Untuk $p=B$, $q=S$, dan $r=S$, diperoleh $L=B\land(S\land B)=S$ karena deteksi gerak tidak terjadi.</li>
  <li><strong>Latihan 1:</strong> Evaluasi rumus saat $p=S$, $q=B$, dan $r=B$.</li>
  <li><strong>Latihan 2:</strong> Bandingkan $p\land(q\land\neg r)$ dengan $(p\land q)\land\neg r$ pada valuasi $p=B$, $q=B$, $r=B$.</li>
  </ul>
  <h4>Batas Cakupan</h4><p>Rumus diperlakukan sebagai pemodelan aturan yang sudah diberikan; pembuktian identitas logis dan perluasan kumpulan fungsi Boolean tidak menjadi sasaran bab ini. Rujukan utama: Open Logic Project (2026), Propositional Logic, Definisi 1.13, Teorema 1.15, dan Definisi 1.18; Magnus &amp; Zach (2023), Bab 12, bagian 12.1–12.6.</p>
  <h4>Keterkaitan</h4><p>Rumus ini menjadi kolom keluaran yang akan dihitung pada kedelapan baris Subbab C. Arti perangkai tetap merujuk Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menghilangkan negasi pada $r$, atau menafsirkan kurung seolah-olah kondisi mode siang dapat diabaikan ketika dua masukan lain benar.</p>
  </details>

  <details>
  <summary><h3>C. Mengisi tabel delapan kondisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengevaluasi rumus keluaran secara lengkap untuk setiap valuasi masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil nyala atau padam diperoleh secara eksak dan tidak ada kombinasi masukan yang terlewat.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Tiga proposisi memiliki $2^3=8$ valuasi, sebab setiap proposisi dapat bernilai $B$ atau $S$.</li>
  <li>Kolom $\neg r$ membantu mencegah kesalahan saat mengevaluasi kondisi mode siang.</li>
  <li>Urutan baris mencakup seluruh kombinasi tanpa pengulangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kolom $L$ dihitung dari $p\land(q\land\neg r)$. Setiap baris tabel mewakili satu valuasi $v$ bagi ketiga masukan. Nilai $B$ pada kolom $L$ berarti lampu menyala menurut model; nilai $S$ berarti lampu padam menurut model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kombinasi masukan, hitung $\neg r$, lalu nilai $L$. Tabel lengkapnya adalah:</p>
  <table>
  <thead><tr><th>$p$</th><th>$q$</th><th>$r$</th><th>$\neg r$</th><th>$L$</th></tr></thead>
  <tbody>
  <tr><td>$B$</td><td>$B$</td><td>$B$</td><td>$S$</td><td>$S$</td></tr>
  <tr><td>$B$</td><td>$B$</td><td>$S$</td><td>$B$</td><td>$B$</td></tr>
  <tr><td>$B$</td><td>$S$</td><td>$B$</td><td>$S$</td><td>$S$</td></tr>
  <tr><td>$B$</td><td>$S$</td><td>$S$</td><td>$B$</td><td>$S$</td></tr>
  <tr><td>$S$</td><td>$B$</td><td>$B$</td><td>$S$</td><td>$S$</td></tr>
  <tr><td>$S$</td><td>$B$</td><td>$S$</td><td>$B$</td><td>$S$</td></tr>
  <tr><td>$S$</td><td>$S$</td><td>$B$</td><td>$S$</td><td>$S$</td></tr>
  <tr><td>$S$</td><td>$S$</td><td>$S$</td><td>$B$</td><td>$S$</td></tr>
  </tbody></table>
  <h4>Contoh &amp; latihan</h4><ul>
  <li><strong>Contoh terhitung:</strong> Untuk $p=S$, $q=S$, dan $r=B$, diperoleh $\neg r=S$ dan $L=S\land(S\land S)=S$.</li>
  <li><strong>Latihan 1:</strong> Verifikasi baris $p=B$, $q=S$, dan $r=S$ dengan menghitung bagian dalam terlebih dahulu.</li>
  <li><strong>Latihan 2:</strong> Tentukan banyaknya baris yang menghasilkan $L=B$ dan jelaskan kriterianya.</li>
  </ul>
  <h4>Batas Cakupan</h4><p>Tabel hanya mencakup keluaran Boolean ideal dari rumus yang ditetapkan, tanpa waktu tunda atau keadaan peralihan. Rujukan utama: Magnus &amp; Zach (2023), Bab 11 dan Bab 14; Levin (2024), edisi 3, bagian 3.1; Stanford Online High School (2025), bagian 9.</p>
  <h4>Keterkaitan</h4><p>Hasil tabel dipakai untuk menyatakan kondisi nyala serta membahas konflik pada Subbab D. Prosedur tabel mengandalkan definisi nilai kebenaran dari Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengisi $L=B$ hanya karena $p$ dan $q$ bernilai $B$: jika $r=B$, maka $\neg r=S$ dan keluaran tetap $S$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan kondisi aman dan konflik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan hasil tabel sebagai syarat nyala, syarat padam, dan kemungkinan ketidaksesuaian antara aturan yang diminta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan tepat kapan lampu menyala, mengenali kondisi yang menahannya tetap padam, dan membedakan keadaan padam biasa dari konflik aturan.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Hanya satu valuasi menghasilkan $L=B$: $p=B$, $q=B$, dan $r=S$.</li>
  <li>Semua valuasi lainnya menghasilkan $L=S$; padam pada kondisi tersebut sesuai dengan rumus, bukan dengan sendirinya bukti kerusakan.</li>
  <li>Konflik aturan muncul jika dua ketentuan sistem menuntut keluaran berbeda pada masukan yang sama, bukan sekadar karena keluaran bernilai $S$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam bab ini, “kondisi nyala” berarti valuasi yang membuat $L=B$, sedangkan “kondisi padam” berarti valuasi yang membuat $L=S$. “Konflik aturan” berarti adanya tuntutan yang tidak dapat dipenuhi serentak pada masukan tertentu. Rumus kasus ini menetapkan satu aturan keluaran, sehingga tabelnya sendiri tidak memuat konflik internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi nyala dinyatakan oleh $p\land q\land\neg r$. Negasinya, $\neg(p\land q\land\neg r)$, mencakup semua keadaan padam. Untuk memeriksa konflik, tuliskan setiap aturan keluaran sebagai kendala pada valuasi yang sama. Jika satu aturan menuntut $L=B$ dan aturan lain menuntut $L=S$ untuk masukan identik, sistem aturan tidak konsisten; jika tidak, perbedaan keluaran antarbaris bukan konflik.</p>
  <h4>Contoh &amp; latihan</h4><ul>
  <li><strong>Contoh terhitung:</strong> Pada $p=B$, $q=B$, dan $r=B$, kondisi siang aktif membuat $\neg r=S$, sehingga $L=B\land(B\land S)=S$; ini padam sesuai aturan, bukan konflik.</li>
  <li><strong>Latihan 1:</strong> Jelaskan mengapa $p=S$, $q=B$, dan $r=S$ tidak memenuhi kondisi nyala.</li>
  <li><strong>Latihan 2:</strong> Misalkan aturan tambahan menuntut $L=B$ saat $r=B$. Tentukan apakah tuntutan itu konsisten dengan aturan kasus pada $p=B$ dan $q=B$.</li>
  </ul>
  <h4>Batas Cakupan</h4><p>“Aman” di sini hanya berarti sesuai dengan syarat logis yang dirumuskan, bukan sertifikasi keselamatan manusia atau perangkat. Konflik diuji pada tingkat aturan proposisional. Rujukan utama: Magnus &amp; Zach (2023), Bab 14 dan Bab 15; Open Logic Project (2026), Propositional Logic, Teorema 1.15 dan Definisi 1.18.</p>
  <h4>Keterkaitan</h4><p>Kesimpulan kondisi nyala dan padam mengikuti tabel Subbab C. Penilaian keselamatan teknik nyata memerlukan spesifikasi dan disiplin lain di luar logika proposisional.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut setiap keluaran padam sebagai konflik atau keadaan tidak aman. Konflik memerlukan aturan yang saling bertentangan pada masukan yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi batas model proposisional</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hal yang dapat dan tidak dapat disimpulkan dari model proposisional tiga sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel sebagai model aturan diskret tanpa menyamakan hasil logis dengan perilaku fisik perangkat.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Model menganggap setiap masukan bernilai tepat $B$ atau $S$ dan tersedia sebagai proposisi yang sudah ditafsirkan.</li>
  <li>Rumus menentukan keluaran ideal untuk setiap kombinasi masukan, tetapi tidak menentukan cara rangkaian mewujudkannya.</li>
  <li>Faktor seperti jeda sensor, kegagalan komponen, ambang deteksi, dan perubahan keadaan sepanjang waktu tidak diwakili oleh tiga proposisi ini.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Valuasi $v$ menetapkan nilai kebenaran bagi $p$, $q$, dan $r$, lalu rumus menentukan $v(L)$. Pernyataan bahwa premis menjamin kesimpulan dapat dinotasikan dengan $\models$, tetapi relasi konsekuensi itu tidak mengukur kinerja perangkat. Perangkai yang digunakan mengikuti pembahasan Bab 1–2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menilai model, periksa apakah setiap masukan memiliki arti operasional yang jelas, apakah seluruh kombinasi telah tercakup, dan apakah aturan keluaran sesuai kebutuhan kasus. Bila kebutuhan berubah, misalnya lampu harus dapat menyala melalui override, aturan baru harus dinyatakan eksplisit sebelum tabel dihitung ulang. Jangan menyimpulkan perilaku elektronik hanya dari $L=p\land(q\land\neg r)$.</p>
  <h4>Contoh &amp; latihan</h4><ul>
  <li><strong>Contoh terhitung:</strong> Rumus override $L=p\land((q\land\neg r)\lor r)$ memberi $L=B\land((B\land B)\lor S)=B$ untuk $p=B$, $q=B$, dan $r=S$; nilai ini sama dengan aturan dasar pada baris tersebut.</li>
  <li><strong>Latihan 1:</strong> Sebutkan satu informasi waktu yang tidak dinyatakan oleh tabel delapan kondisi.</li>
  <li><strong>Latihan 2:</strong> Jelaskan informasi perangkat apa yang harus ditambahkan sebelum menilai keandalan sensor secara nyata.</li>
  </ul>
  <h4>Batas Cakupan</h4><p>Implementasi gerbang fisik dan elektronika termasuk Bidang 04 Kelistrikan, sedangkan fungsi Boolean lanjutan termasuk Buku 07. Bab ini tidak merancang rangkaian atau menganalisis dinamika waktu. Rujukan utama: Stanford Online High School (2025), bagian 9; Magnus &amp; Zach (2023), Bab 15; Levin (2024), edisi 3, bagian 3.1.</p>
  <h4>Keterkaitan</h4><p>Bab ini menerapkan tabel kebenaran dan keterpenuhan yang dibahas dalam sumber logika proposisional. Untuk perluasan fungsi atau realisasi rangkaian, pembaca beralih ke cakupan yang dirujuk di atas.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap model Boolean menjelaskan ambang sensor, waktu respons, atau kondisi gagal. Kesimpulan yang sah terbatas pada keluaran rumus untuk valuasi yang dicantumkan.</p>
  </details>
</details>


<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan berikut menjadi landasan utama penyusunan definisi, notasi, metode tabel kebenaran, keterpenuhan, dan latihan dalam Buku 05.</p>
<ul>
<li>Levin, O. (2024). <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-3), bagian 3.1 (<em>Propositional Logic</em>). <a href="https://discrete.openmathbooks.org/dmoi3/sec_propositional.html">https://discrete.openmathbooks.org/dmoi3/sec_propositional.html</a></li>
<li>Magnus, P. D., &amp; Zach, R. (2023). <em>forall x: Calgary</em>, Bab 11 (<em>Complete truth tables</em>), Bab 12 (<em>Semantic concepts</em>, 12.1–12.6), Bab 14 (<em>Truth table shortcuts</em>), dan Bab 15 (<em>Partial truth tables</em>). Open Logic Project. <a href="https://forallx.openlogicproject.org/html/Ch12.html">https://forallx.openlogicproject.org/html/Ch12.html</a></li>
<li>Open Logic Project. (2026). <em>Propositional Logic</em>, Definisi 1.13 (<em>Valuations</em>), Teorema 1.15 (<em>Local Determination</em>), dan Definisi 1.18 (keterpenuhan, ketakterpenuhan, tautologi, kontingen). <a href="https://builds.openlogicproject.org/content/propositional-logic/propositional-logic.pdf">https://builds.openlogicproject.org/content/propositional-logic/propositional-logic.pdf</a></li>
<li>Stanford Online High School. (2025). <em>More on Truth Tables</em>, bagian 9.</li>
</ul>
</details>

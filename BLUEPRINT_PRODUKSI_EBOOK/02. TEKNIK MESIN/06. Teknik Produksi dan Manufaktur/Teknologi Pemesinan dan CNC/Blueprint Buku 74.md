<h1>Fisika Pemotongan: Geometri Alat dan Gaya Potong</h1>

<h2>Daftar Bab Buku 74</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan bahasan pada mekanika dasar pemotongan logam: model ortogonal dan oblik, geometri pahat tunggal dan sudut efektif, pembentukan serpih dan regangan geser, lingkaran Merchant, daya dan energi potong spesifik, gaya pada bubut/frais/bor/gerinda, suhu potong, keausan dan persamaan umur pahat Taylor/Gilbert, integritas permukaan, dinamika chatter dan Stability Lobe Diagram, cairan potong/MQL/HPC, material dan pelapisan pahat, mampu mesin, simulasi FEA pemotongan, HSM, serta eksperimen laboratorium dasar. Pengoperasian mesin manual dibahas di Buku 73.</p>

<p><strong>Rujukan Utama:</strong> Stephenson, D. A. &amp; Agapiou, J. S. (2016) <em>Metal Cutting Theory and Practice</em> (3rd ed., CRC Press); Knight, W. A. &amp; Boothroyd, G. (2005) <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed., CRC Press); Groover, M. P. (2010) <em>Fundamentals of Modern Manufacturing</em> (4th ed., John Wiley &amp; Sons).</p>

<details>
<summary><h2>Bab 1: Ruang Lingkup Fisika Pemotongan Logam</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Ruang Lingkup Fisika Pemotongan Logam melalui rangkaian materi: Peta disiplin pemotongan ortogonal dan oblik, Besaran utama pemotongan: $v_c$, $f$, $a_p$, dan laju buang material (MRR), Konsep tebal serpih sebelum potong ($t_0$) dan sesudah potong ($t_c$), Klasifikasi zona deformasi primer, sekunder, dan tersier, Kaitan antara fisika pemotongan, kualitas permukaan, dan kestabilan mesin.</p>

  <details>
  <summary><h3>A. Peta disiplin pemotongan ortogonal dan oblik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan penyederhanaan model dua dimensi ortogonal dari pemotongan nyata tiga dimensi oblik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penyederhanaan model dua dimensi ortogonal dari pemotongan nyata tiga dimensi oblik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peta disiplin pemotongan ortogonal dan oblik.</li><li>Alur verifikasi teknis: Identifikasi arah kecepatan potong dan orientasi mata potong; kemudian Terapkan sudut inklinasi untuk operasi frais atau bubut nyata.</li><li>Titik kendali utama: pemotongan oblik memiringkan sisi potong pada sudut inklinasi ($i$) sehingga serpih mengalir menyamping.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan ortogonal menempatkan sisi potong tegak lurus terhadap vektor kecepatan potong ($v_c$) sehingga memudahkan analisis gaya bidang; pemotongan oblik memiringkan sisi potong pada sudut inklinasi ($i$) sehingga serpih mengalir menyamping.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi arah kecepatan potong dan orientasi mata potong; 2. Gunakan model ortogonal untuk analisis dasar gaya dan bidang geser; 3. Terapkan sudut inklinasi untuk operasi frais atau bubut nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pahat bubut dipasang dengan sisi potong tegak lurus sumbu kecepatan dan lebar potong jauh lebih besar dari tebal serpih ($b \gg t_0$). Model analisis apa yang paling sesuai? <em>Kunci singkat:</em> Model pemotongan ortogonal 2D (regangan bidang). <em>Latihan:</em> Sebutkan $1$ contoh operasi yang lebih dekat ke pemotongan oblik.</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini membatasi pada kerangka pemodelan mekanika potong tanpa membahas simulasi elemen hingga Euler-Lagrange.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan teknis langsung menuju <em>Besaran utama pemotongan: $v_c$, $f$, $a_p$, dan laju buang material (MRR)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan model ortogonal murni untuk memprediksi arah lempar serpih pada end mill heliks bersudut $45^\circ$.</p>

  </details>

  <details>
  <summary><h3>B. Besaran utama pemotongan: $v_c$, $f$, $a_p$, dan laju buang material (MRR)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kecepatan potong dan laju pembuangan volume logam untuk operasi bubut dan frais.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan potong dan laju pembuangan volume logam untuk operasi bubut dan frais.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Besaran utama pemotongan: $v_c$, $f$, $a_p$, dan laju buang material (MRR).</li><li>Alur verifikasi teknis: Ubah seluruh satuan menjadi konsisten (misal $\text{mm}$ dan $\text{menit}$ atau $\text{m}$ dan $\text{s}$); kemudian Kalikan $MRR$ dengan energi potong spesifik untuk memperkirakan daya.</li><li>Langkah penentuan akhir: Kalikan $MRR$ dengan energi potong spesifik untuk memperkirakan daya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju pembuangan material ($MRR$) mengukur produktivitas pemesinan: pada bubut didekati $MRR = v_c \cdot f \cdot a_p$, sedangkan pada frais $MRR = w \cdot a_p \cdot v_f$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah seluruh satuan menjadi konsisten (misal $\text{mm}$ dan $\text{menit}$ atau $\text{m}$ dan $\text{s}$); 2. Hitung $MRR$ dalam $\text{cm}^3/\text{menit}$; 3. Kalikan $MRR$ dengan energi potong spesifik untuk memperkirakan daya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bubut baja memakai $v_c = 120\text{ m/menit}$, $f = 0{,}25\text{ mm/put}$, dan $a_p = 2{,}0\text{ mm}$. Hitung $MRR$ dalam $\text{cm}^3/\text{menit}$. <em>Kunci singkat:</em> $MRR = 120 \times 0{,}25 \times 2{,}0 = 60\text{ cm}^3/\text{menit}$. <em>Latihan:</em> Berapa $MRR$ jika $f$ dinaikkan menjadi $0{,}30\text{ mm/put}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalkulasi laju buang volume dasar tanpa membahas optimasi biaya per komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta disiplin pemotongan ortogonal dan oblik</em> dengan penerapan di <em>Konsep tebal serpih sebelum potong ($t_0$) dan sesudah potong ($t_c$)</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah satuan mencampur $v_c$ dalam $\text{m/menit}$ dengan $f$ dalam $\text{mm}$ tanpa konversi faktor $1000$.</p>

  </details>

  <details>
  <summary><h3>C. Konsep tebal serpih sebelum potong ($t_0$) dan sesudah potong ($t_c$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung rasio tebal serpih ($r$) sebagai indikator langsung besarnya deformasi geser.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio tebal serpih ($r$) sebagai indikator langsung besarnya deformasi geser.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Konsep tebal serpih sebelum potong ($t_0$) dan sesudah potong ($t_c$).</li><li>Alur verifikasi teknis: Ukur tebal serpih awal yang tidak terdeformasi ($t_0$); kemudian Hitung rasio $r = t_0 / t_c$.</li><li>Langkah penentuan akhir: Hitung rasio $r = t_0 / t_c$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pemotongan serpih $r = t_0 / t_c$ selalu lebih kecil dari satu karena serpih menebal dan memendek akibat deformasi geser plastis saat melewati bidang geser utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur tebal serpih awal yang tidak terdeformasi ($t_0$); 2. Ukur tebal rata-rata serpih yang sudah terpotong ($t_c$) menggunakan mikrometer bola/panjang-berat; 3. Hitung rasio $r = t_0 / t_c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tebal serpih awal $t_0 = 0{,}20\text{ mm}$ dan tebal serpih keluar $t_c = 0{,}40\text{ mm}$. Hitung rasio tebal serpih $r$. <em>Kunci singkat:</em> $r = 0{,}20 / 0{,}40 = 0{,}50$. <em>Latihan:</em> Berapa persen pemendekan panjang serpih dibandingkan panjang lintasan potong?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengukuran rasio ketebalan tanpa menguraikan ketidakstabilan serpih bergerigi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Besaran utama pemotongan: $v_c$, $f$, $a_p$, dan laju buang material (MRR)</em> agar siap dipakai pada analisis <em>Klasifikasi zona deformasi primer, sekunder, dan tersier</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik rumus menjadi $t_c / t_0$ sehingga menghasilkan rasio lebih dari satu.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi zona deformasi primer, sekunder, dan tersier</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan tiga lokasi pembangkitan panas dan gesekan utama di sekitar ujung pahat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga lokasi pembangkitan panas dan gesekan utama di sekitar ujung pahat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Klasifikasi zona deformasi primer, sekunder, dan tersier.</li><li>Alur verifikasi teknis: Gambar penampang 2D baji pahat dan benda kerja; kemudian Hubungkan tiap zona dengan distribusi panas dan pola keausan (crater di sekunder, flank di tersier).</li><li>Titik kendali utama: zona sekunder di antarmuka pahat-serpih (rake face) dengan gesekan kuat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zona primer berada di sepanjang bidang geser tempat logam mengalami regangan geser besar; zona sekunder di antarmuka pahat-serpih (rake face) dengan gesekan kuat; zona tersier di sisi relief yang menggesek permukaan jadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar penampang 2D baji pahat dan benda kerja; 2. Tandai batas bidang geser utama ($\phi$); 3. Hubungkan tiap zona dengan distribusi panas dan pola keausan (crater di sekunder, flank di tersier).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di zona manakah keausan kawah (crater wear) paling dominan terbentuk pada pahat karbida saat memotong baja kecepatan tinggi? <em>Kunci singkat:</em> Di zona deformasi sekunder (permukaan rake face) akibat suhu dan difusi kimia tinggi. <em>Latihan:</em> Di zona mana keausan tepi (flank wear) terutama muncul?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan zona deformasi dasar tanpa membahas difusi atomik metalurgi pelapisan.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Konsep tebal serpih sebelum potong ($t_0$) dan sesudah potong ($t_c$)</em> utuh, parameter di sini diteruskan ke <em>Kaitan antara fisika pemotongan, kualitas permukaan, dan kestabilan mesin</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh gaya dan panas pemotongan berasal hanya dari titik ujung lancip pahat.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan antara fisika pemotongan, kualitas permukaan, dan kestabilan mesin</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjelaskan mengapa pemahaman gaya potong penting bagi perancangan fixture dan spindel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pemahaman gaya potong penting bagi perancangan fixture dan spindel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kaitan antara fisika pemotongan, kualitas permukaan, dan kestabilan mesin.</li><li>Alur verifikasi teknis: Petakan arah komponen gaya potong ($F_c$), gaya makan ($F_f$), dan gaya radial ($F_p$); kemudian Evaluasi lendutan pahat terhadap toleransi gambar.</li><li>Titik kendali utama: mengendalikan geometri pahat menjaga gaya tetap rendah dan stabil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya potong besar dapat melenturkan benda kerja atau pahat, menurunkan akurasi ukuran, memicu chatter, serta menghabiskan daya spindel; mengendalikan geometri pahat menjaga gaya tetap rendah dan stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan arah komponen gaya potong ($F_c$), gaya makan ($F_f$), dan gaya radial ($F_p$); 2. Pastikan gaya jepit fixture mampu menahan gaya resultan dengan margin aman; 3. Evaluasi lendutan pahat terhadap toleransi gambar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika gaya radial $F_p = 300\text{ N}$ mendorong poros cantilever dengan kekakuan $k = 10.000\text{ N/mm}$, berapa lendutan radial poros? <em>Kunci singkat:</em> $\delta = 300 / 10.000 = 0{,}03\text{ mm}$ (menambah diameter $0{,}06\text{ mm}$!). <em>Latihan:</em> Berapa lendutan jika kekakuan dinaikkan dua kali lipat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghubungkan gaya potong ke akurasi makro tanpa membahas analisis modal dinamis.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Klasifikasi zona deformasi primer, sekunder, dan tersier</em> dan mendasari keputusan pada <em>Definisi sudut rake ($\alpha$), relief/clearance ($\gamma$), dan baji ($\beta$)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih toleransi ketat tanpa memperhitungkan gaya radial yang melenturkan komponen ramping.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Geometri Pahat Potong Tunggal dan Sistem Referensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Geometri Pahat Potong Tunggal dan Sistem Referensi melalui rangkaian materi: Definisi sudut rake ($\alpha$), relief/clearance ($\gamma$), dan baji ($\beta$), Pengaruh rake positif, nol, dan negatif terhadap kekuatan ujung, Sudut masuk (lead/approach angle $\kappa_r$) dan pengaruhnya pada tebal serpih, Pengaruh radius hidung ($r_\varepsilon$) dan edge honing terhadap kekasaran, Penentuan sudut efektif akibat kesalahan ketinggian pasang pahat.</p>

  <details>
  <summary><h3>A. Definisi sudut rake ($\alpha$), relief/clearance ($\gamma$), dan baji ($\beta$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung hubungan geometris antara ketiga sudut utama baji pahat ortogonal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hubungan geometris antara ketiga sudut utama baji pahat ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Definisi sudut rake ($\alpha$), relief/clearance ($\gamma$), dan baji ($\beta$).</li><li>Alur verifikasi teknis: Tetapkan bidang referensi sejajar dan tegak lurus vektor $v_c$; kemudian Hitung sudut baji tersisa $\beta = 90^\circ - \alpha - \gamma$.</li><li>Titik kendali utama: memperbesar sudut rake menurunkan gaya potong tetapi memperkecil sudut baji sehingga tepi potong lebih rapuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada baji pahat ortogonal berlaku hubungan dasar $\alpha + \beta + \gamma = 90^\circ$; memperbesar sudut rake menurunkan gaya potong tetapi memperkecil sudut baji sehingga tepi potong lebih rapuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan bidang referensi sejajar dan tegak lurus vektor $v_c$; 2. Ukur sudut rake dari bidang normal ke muka rake; 3. Hitung sudut baji tersisa $\beta = 90^\circ - \alpha - \gamma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pahat memiliki $\alpha = 10^\circ$ dan $\gamma = 7^\circ$. Hitung sudut baji $\beta$. <em>Kunci singkat:</em> $\beta = 90^\circ - 10^\circ - 7^\circ = 73^\circ$. <em>Latihan:</em> Jika pahat karbida memakai rake negatif $\alpha = -6^\circ$ dan $\gamma = 6^\circ$, berapa sudut bajinya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai konvensi sudut ortogonal tanpa membahas konversi matriks transformasi ISO 3002 lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kaitan antara fisika pemotongan, kualitas permukaan, dan kestabilan mesin</em>, uraian ini membuka jalan menuju <em>Pengaruh rake positif, nol, dan negatif terhadap kekuatan ujung</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sudut rake positif sangat besar saat memotong besi cor keras atau baja dikeraskan sehingga ujung cepat pecah.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh rake positif, nol, dan negatif terhadap kekuatan ujung</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih tanda sudut rake yang paling sesuai dengan keuletan dan kekerasan benda kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tanda sudut rake yang paling sesuai dengan keuletan dan kekerasan benda kerja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh rake positif, nol, dan negatif terhadap kekuatan ujung.</li><li>Alur verifikasi teknis: Evaluasi kekerasan material dan sifat beban (kontinu vs terputus/interrupted cut); kemudian Pilih rake negatif pada insert karbida/keramik saat memotong baja keras.</li><li>Titik kendali utama: rake negatif menghasilkan baji sangat kuat ($\beta > 90^\circ$) yang bekerja dalam kondisi tekan murni untuk material keras atau potongan terputus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rake positif menghasilkan serpih lancar dan gaya rendah untuk aluminium/baja lunak; rake negatif menghasilkan baji sangat kuat ($\beta > 90^\circ$) yang bekerja dalam kondisi tekan murni untuk material keras atau potongan terputus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi kekerasan material dan sifat beban (kontinu vs terputus/interrupted cut); 2. Pilih rake positif untuk bahan lunak atau mesin berdaya rendah; 3. Pilih rake negatif pada insert karbida/keramik saat memotong baja keras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Insert keramik memiliki rake negatif $-6^\circ$ dan sudut relief $6^\circ$. Mengapa kondisi tegangan di ujung potong keramik jauh lebih tahan retak dibanding rake positif? <em>Kunci singkat:</em> Keramik kuat terhadap tekan tetapi lemah terhadap tarik; sudut baji $90^\circ$ memfokuskan beban dalam mode tekan. <em>Latihan:</em> Kapan rake positif $+15^\circ$ jauh lebih tepat dipilih?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada kompromi sudut rake tanpa membahas analisis tegangan FEM ujung pahat.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Definisi sudut rake ($\alpha$), relief/clearance ($\gamma$), dan baji ($\beta$)</em> dengan penerapan di <em>Sudut masuk (lead/approach angle $\kappa_r$) dan pengaruhnya pada tebal serpih</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang insert rake negatif berdaya besar pada mesin bubut tua berdaya kecil sehingga memicu chatter berat.</p>

  </details>

  <details>
  <summary><h3>C. Sudut masuk (lead/approach angle $\kappa_r$) dan pengaruhnya pada tebal serpih</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung perubahan ketebalan serpih tak terdeformasi akibat kemiringan sisi potong utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan ketebalan serpih tak terdeformasi akibat kemiringan sisi potong utama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Sudut masuk (lead/approach angle $\kappa_r$) dan pengaruhnya pada tebal serpih.</li><li>Alur verifikasi teknis: Identifikasi sudut masuk toolholder (umumnya $90^\circ$, $75^\circ$, atau $45^\circ$); kemudian Antisipasi kenaikan gaya radial saat $\kappa_r$ mengecil.</li><li>Langkah penentuan akhir: Antisipasi kenaikan gaya radial saat $\kappa_r$ mengecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut masuk $\kappa_r$ mendistribusikan beban potong ke panjang sisi potong lebih besar: tebal serpih aktual menjadi $t_0 = f \sin(\kappa_r)$ dan lebar serpih $b = a_p / \sin(\kappa_r)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sudut masuk toolholder (umumnya $90^\circ$, $75^\circ$, atau $45^\circ$); 2. Hitung $t_0$ dan $b$ untuk kedalaman $a_p$ dan feed $f$ yang diberikan; 3. Antisipasi kenaikan gaya radial saat $\kappa_r$ mengecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembubutan memakai $f = 0{,}25\text{ mm/put}$, $a_p = 2{,}0\text{ mm}$, dan sudut masuk $\kappa_r = 45^\circ$. Hitung $t_0$ dan $b$. <em>Kunci singkat:</em> $t_0 = 0{,}25 \times \sin(45^\circ) \approx 0{,}177\text{ mm}$; $b = 2{,}0 / 0{,}707 \approx 2{,}83\text{ mm}$. <em>Latihan:</em> Bandingkan dengan nilai $t_0$ saat $\kappa_r = 90^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas efek sudut masuk geometri terhadap penampang serpih tanpa membahas stabilitas getaran.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengaruh rake positif, nol, dan negatif terhadap kekuatan ujung</em> agar siap dipakai pada analisis <em>Pengaruh radius hidung ($r_\varepsilon$) dan edge honing terhadap kekasaran</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sudut masuk kecil $45^\circ$ pada poros ramping yang mudah melentur akibat naiknya gaya radial.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh radius hidung ($r_\varepsilon$) dan edge honing terhadap kekasaran</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengestimasi kekasaran permukaan teoritis dan memperkuat sisi potong mikro.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi kekasaran permukaan teoritis dan memperkuat sisi potong mikro.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh radius hidung ($r_\varepsilon$) dan edge honing terhadap kekasaran.</li><li>Alur verifikasi teknis: Tentukan target kekasaran permukaan $R_a$ atau $R_t$ dari gambar; kemudian Pastikan $a_p$ minimal lebih besar dari $r_\varepsilon$ agar aksi potong stabil.</li><li>Langkah penentuan akhir: Pastikan $a_p$ minimal lebih besar dari $r_\varepsilon$ agar aksi potong stabil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radius hidung memperhalus permukaan ($R_t \approx f^2/(8r_\varepsilon)$) dan menambah kekuatan ujung, tetapi radius terlalu besar memperbesar gaya dorong radial ($F_p$) yang rawan chatter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan target kekasaran permukaan $R_a$ atau $R_t$ dari gambar; 2. Hitung kombinasi maksimum $f$ untuk radius hidung tertentu; 3. Pastikan $a_p$ minimal lebih besar dari $r_\varepsilon$ agar aksi potong stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah target finishing meminta $R_t \le 4\,\mu\text{m}$ ($0{,}004\text{ mm}$) dengan radius hidung $r_\varepsilon = 0{,}8\text{ mm}$. Berapa laju pemakanan $f$ maksimum teoritis? <em>Kunci singkat:</em> $f = \sqrt{8 r_\varepsilon R_t} = \sqrt{8 \times 0{,}8 \times 0{,}004} \approx 0{,}16\text{ mm/put}$. <em>Latihan:</em> Hitung $f$ maksimum jika radius diperkecil ke $0{,}4\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai rumus geometris ideal tanpa memasukkan efek robekan BUE.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sudut masuk (lead/approach angle $\kappa_r$) dan pengaruhnya pada tebal serpih</em> utuh, parameter di sini diteruskan ke <em>Penentuan sudut efektif akibat kesalahan ketinggian pasang pahat</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan $a_p < 0{,}5\,r_\varepsilon$ pada bahan liat sehingga serpih tergeser tidak bersih dan permukaan memburam.</p>

  </details>

  <details>
  <summary><h3>E. Penentuan sudut efektif akibat kesalahan ketinggian pasang pahat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung perubahan sudut rake dan relief aktual ketika ujung pahat tidak tepat di senter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan sudut rake dan relief aktual ketika ujung pahat tidak tepat di senter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penentuan sudut efektif akibat kesalahan ketinggian pasang pahat.</li><li>Alur verifikasi teknis: Ukur selisih tinggi ujung pahat terhadap garis senter ($\Delta h$); kemudian Koreksi rake efektif ($\alpha_{eff} = \alpha + \theta$) dan relief ($\gamma_{eff} = \gamma - \theta$).</li><li>Titik kendali utama: memasang terlalu tinggi hingga relief efektif nol menyebabkan sisi pahat bergesekan hebat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pembubutan luar, memasang pahat sedikit di atas senter menaikkan rake efektif dan menurunkan relief efektif; memasang terlalu tinggi hingga relief efektif nol menyebabkan sisi pahat bergesekan hebat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur selisih tinggi ujung pahat terhadap garis senter ($\Delta h$); 2. Hitung sudut kemiringan posisi $\theta = \arcsin(\Delta h / R)$; 3. Koreksi rake efektif ($\alpha_{eff} = \alpha + \theta$) dan relief ($\gamma_{eff} = \gamma - \theta$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Poros radius $R = 25\text{ mm}$ dibubut dengan pahat dipasang terlalu tinggi $\Delta h = 2{,}5\text{ mm}$. Hitung pergeseran sudut $\theta$. <em>Kunci singkat:</em> $\sin(\theta) = 2{,}5 / 25 = 0{,}10 \Rightarrow \theta \approx 5{,}7^\circ$ (relief berkurang $5{,}7^\circ$!). <em>Latihan:</em> Berapa sisa relief jika relief awal pahat hanya $6^\circ$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung perubahan geometri sudut akibat offset tinggi tanpa membahas lendutan elastis toolholder.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengaruh radius hidung ($r_\varepsilon$) dan edge honing terhadap kekasaran</em> dan mendasari keputusan pada <em>Empat jenis serpih utama: kontinu, BUE, tersegmentasi, dan diskontinu</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek ketinggian pahat pada benda diameter kecil di mana selisih $1\text{ mm}$ mengubah sudut secara drastis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pembentukan Serpih (Chip Formation) dan Sudut Bidang Geser</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pembentukan Serpih (Chip Formation) dan Sudut Bidang Geser melalui rangkaian materi: Empat jenis serpih utama: kontinu, BUE, tersegmentasi, dan diskontinu, Persamaan sudut bidang geser ($\phi$) dari rasio tebal serpih ($r$), Regangan geser ($\gamma_s$) dan kecepatan regangan geser pada zona primer, Kecepatan serpih ($v_c^{chip}$) dan kecepatan geser ($v_s$), Efek ukuran (size effect) pada pemotongan sangat tipis.</p>

  <details>
  <summary><h3>A. Empat jenis serpih utama: kontinu, BUE, tersegmentasi, dan diskontinu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendiagnosis kondisi proses dan material dari bentuk fisik serpihan yang keluar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis kondisi proses dan material dari bentuk fisik serpihan yang keluar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Empat jenis serpih utama: kontinu, BUE, tersegmentasi, dan diskontinu.</li><li>Alur verifikasi teknis: Amati bentuk, warna, dan sisi bawah serpih yang dihasilkan; kemudian Sesuaikan $v_c$ atau pelumasan bila muncul BUE kasar.</li><li>Titik kendali utama: Built-Up Edge (BUE) muncul pada kecepatan rendah-menengah bahan ulet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Serpih kontinu terbentuk pada logam ulet berkecepatan tinggi; Built-Up Edge (BUE) muncul pada kecepatan rendah-menengah bahan ulet; serpih gerigi (serrated) pada paduan tahan panas; serpih diskontinu pada bahan getas seperti besi cor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati bentuk, warna, dan sisi bawah serpih yang dihasilkan; 2. Hubungkan pola serpih dengan pasangan kecepatan potong dan keuletan benda; 3. Sesuaikan $v_c$ atau pelumasan bila muncul BUE kasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembubutan baja lunak $v_c = 30\text{ m/menit}$, permukaan benda tampak kasar kusam dan berbekas robekan kecil. Jenis gangguan serpih apa yang mungkin terjadi? <em>Kunci singkat:</em> Built-Up Edge (BUE); naikkan $v_c$ atau gunakan pahat berlapis lebih licin. <em>Latihan:</em> Jenis serpih apa yang normal pada besi cor kelabu?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas klasifikasi morfologi serpih tanpa membahas simulasi metalografi mikrostruktur.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penentuan sudut efektif akibat kesalahan ketinggian pasang pahat</em>, uraian ini membuka jalan menuju <em>Persamaan sudut bidang geser ($\phi$) dari rasio tebal serpih ($r$)</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan serpih pita kontinu panjang melilit benda kerja tanpa mematahkan alurnya.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan sudut bidang geser ($\phi$) dari rasio tebal serpih ($r$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung sudut bidang geser utama menggunakan hubungan geometris ortogonal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut bidang geser utama menggunakan hubungan geometris ortogonal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Persamaan sudut bidang geser ($\phi$) dari rasio tebal serpih ($r$).</li><li>Alur verifikasi teknis: Tentukan sudut rake $\alpha$ dan ukur rasio serpih $r = t_0 / t_c$; kemudian Periksa kewajaran nilai $\phi$ (umumnya $15^\circ\text{–}35^\circ$ untuk baja).</li><li>Titik kendali utama: dihitung tepat melalui $\tan(\phi) = r \cos(\alpha) / (1 - r \sin(\alpha))$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut bidang geser $\phi$ menentukan luas bidang geser dan panjang jalur serpih; dihitung tepat melalui $\tan(\phi) = r \cos(\alpha) / (1 - r \sin(\alpha))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan sudut rake $\alpha$ dan ukur rasio serpih $r = t_0 / t_c$; 2. Masukkan ke rumus $\tan(\phi)$; 3. Periksa kewajaran nilai $\phi$ (umumnya $15^\circ\text{–}35^\circ$ untuk baja).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui $\alpha = 10^\circ$ dan $r = 0{,}50$. Hitung sudut bidang geser $\phi$. <em>Kunci singkat:</em> $\tan(\phi) = (0{,}50 \times 0{,}985) / (1 - 0{,}50 \times 0{,}174) = 0{,}492 / 0{,}913 \approx 0{,}539 \Rightarrow \phi \approx 28{,}3^\circ$. <em>Latihan:</em> Hitung $\phi$ bila $\alpha = 0^\circ$ pada $r$ sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menurunkan nilai sudut geser geometris tanpa membahas kriteria sudut geser energi minimum (Bab 4).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Empat jenis serpih utama: kontinu, BUE, tersegmentasi, dan diskontinu</em> dengan penerapan di <em>Regangan geser ($\gamma_s$) dan kecepatan regangan geser pada zona primer</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satuan radian dan derajat tercampur saat menghitung fungsi trigonometri.</p>

  </details>

  <details>
  <summary><h3>C. Regangan geser ($\gamma_s$) dan kecepatan regangan geser pada zona primer</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai besarnya kerja deformasi plastis yang dialami logam saat menjadi serpih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai besarnya kerja deformasi plastis yang dialami logam saat menjadi serpih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Regangan geser ($\gamma_s$) dan kecepatan regangan geser pada zona primer.</li><li>Alur verifikasi teknis: Hitung sudut geser $\phi$ terlebih dulu; kemudian Evaluasi bagaimana menaikkan sudut rake $\alpha$ menekan besar regangan geser.</li><li>Titik kendali utama: nilainya sangat besar (sering $2\text{ hingga }5$) jauh melampaui uji tarik biasa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Regangan geser di bidang potong dihitung dengan $\gamma_s = \cot(\phi) + \tan(\phi - \alpha)$; nilainya sangat besar (sering $2\text{ hingga }5$) jauh melampaui uji tarik biasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sudut geser $\phi$ terlebih dulu; 2. Substitusi $\phi$ dan $\alpha$ ke persamaan $\gamma_s$; 3. Evaluasi bagaimana menaikkan sudut rake $\alpha$ menekan besar regangan geser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\phi = 28{,}3^\circ$ dan $\alpha = 10^\circ$, hitung regangan geser $\gamma_s$. <em>Kunci singkat:</em> $\cot(28{,}3^\circ) + \tan(18{,}3^\circ) \approx 1{,}857 + 0{,}331 \approx 2{,}19$. <em>Latihan:</em> Bandingkan nilai $\gamma_s$ bila $\phi$ turun menjadi $20^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung regangan geser rata-rata ideal tanpa menguraikan model ketebalan zona geser Oxley.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Persamaan sudut bidang geser ($\phi$) dari rasio tebal serpih ($r$)</em> agar siap dipakai pada analisis <em>Kecepatan serpih ($v_c^{chip}$) dan kecepatan geser ($v_s$)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan besarnya regangan geser saat menjelaskan mengapa logam dingin tetap memanas drastis ketika dipotong.</p>

  </details>

  <details>
  <summary><h3>D. Kecepatan serpih ($v_c^{chip}$) dan kecepatan geser ($v_s$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kinematika aliran massa serpih di sepanjang muka rake.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kinematika aliran massa serpih di sepanjang muka rake.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kecepatan serpih ($v_c^{chip}$) dan kecepatan geser ($v_s$).</li><li>Alur verifikasi teknis: Gunakan kecepatan potong $v_c$ dan rasio $r$ untuk menghitung $v_{chip}$; kemudian Gunakan kedua kecepatan ini untuk menghitung pembagian daya geser dan gesek.</li><li>Langkah penentuan akhir: Gunakan kedua kecepatan ini untuk menghitung pembagian daya geser dan gesek.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan kekekalan massa, kecepatan keluar serpih adalah $v_{chip} = r \cdot v_c$, sedangkan kecepatan geser sepanjang bidang geser adalah $v_s = v_c \cos(\alpha) / \cos(\phi - \alpha)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kecepatan potong $v_c$ dan rasio $r$ untuk menghitung $v_{chip}$; 2. Gunakan $\phi$ dan $\alpha$ untuk menghitung $v_s$; 3. Gunakan kedua kecepatan ini untuk menghitung pembagian daya geser dan gesek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $v_c = 120\text{ m/menit}$ ($2{,}0\text{ m/s}$), $r = 0{,}50$, $\alpha = 10^\circ$, dan $\phi = 28{,}3^\circ$, hitung $v_{chip}$ dan $v_s$. <em>Kunci singkat:</em> $v_{chip} = 1{,}0\text{ m/s}$; $v_s = 2{,}0 \times \cos(10^\circ) / \cos(18{,}3^\circ) \approx 2{,}07\text{ m/s}$. <em>Latihan:</em> Berapa $v_{chip}$ bila $r$ naik menjadi $0{,}60$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kinematika kecepatan bidang tanpa membahas getaran dinamis tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Regangan geser ($\gamma_s$) dan kecepatan regangan geser pada zona primer</em> utuh, parameter di sini diteruskan ke <em>Efek ukuran (size effect) pada pemotongan sangat tipis</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap serpih bergerak lebih cepat daripada kecepatan potong benda kerja.</p>

  </details>

  <details>
  <summary><h3>E. Efek ukuran (size effect) pada pemotongan sangat tipis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa energi potong spesifik melonjak ketika tebal serpih ($t_0$) sangat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa energi potong spesifik melonjak ketika tebal serpih ($t_0$) sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Efek ukuran (size effect) pada pemotongan sangat tipis.</li><li>Alur verifikasi teknis: Bandingkan rasio $t_0 / r_e$ pada operasi finishing atau gerinda; kemudian Prediksi kenaikan gaya spesifik bila $t_0$ diperkecil.</li><li>Langkah penentuan akhir: Prediksi kenaikan gaya spesifik bila $t_0$ diperkecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tebal serpih sangat kecil (seperti mikro-machining atau gerinda), radius ujung tumpul pahat ($r_e$) sebanding dengan $t_0$ sehingga sebagian besar energi habis membajak (plowing) alih-alih memotong bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan rasio $t_0 / r_e$ pada operasi finishing atau gerinda; 2. Gunakan pahat sangat tajam tanpa edge honing berlebih untuk potongan tipis; 3. Prediksi kenaikan gaya spesifik bila $t_0$ diperkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila $f$ dikecilkan dari $0{,}20\text{ mm}$ ke $0{,}02\text{ mm}$, energi spesifik biasanya naik sekitar $40\text{–}100\%$ karena size effect. Apa implikasi praktisnya pada daya gerinda? <em>Kunci singkat:</em> Daya potong per volume logam terbuang jauh lebih tinggi pada gerinda dibanding bubut kasar. <em>Latihan:</em> Mengapa radius ujung pahat ($r_e$) besar tidak cocok untuk finishing sangat tipis?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan fenomena plowing praktis tanpa menguraikan teori dislokasi gradien regangan.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kecepatan serpih ($v_c^{chip}$) dan kecepatan geser ($v_s$)</em> dan mendasari keputusan pada <em>Komponen gaya terukur ($F_c, F_t$) dan proyeksi ke bidang geser ($F_s, F_n$)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan energi spesifik konstan sama persis dari pembubutan kasar hingga penggerindaan halus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Lingkaran Merchant dan Model Gaya Potong Ortogonal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Lingkaran Merchant dan Model Gaya Potong Ortogonal melalui rangkaian materi: Komponen gaya terukur ($F_c, F_t$) dan proyeksi ke bidang geser ($F_s, F_n$), Proyeksi gaya ke muka rake ($F, N$) dan koefisien gesek ($\mu$), Teori energi minimum Merchant untuk memprediksi sudut geser, Perhitungan kekuatan geser dinamis material ($\tau_s$) selama pemotongan, Keterbatasan lingkaran Merchant dan model Lee-Shaffer/Oxley.</p>

  <details>
  <summary><h3>A. Komponen gaya terukur ($F_c, F_t$) dan proyeksi ke bidang geser ($F_s, F_n$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguraikan gaya dinamometer menjadi gaya geser dan normal pada bidang geser.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan gaya dinamometer menjadi gaya geser dan normal pada bidang geser.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Komponen gaya terukur ($F_c, F_t$) dan proyeksi ke bidang geser ($F_s, F_n$).</li><li>Alur verifikasi teknis: Ambil data $F_c$ dan $F_t$ dari sensor dinamometer; kemudian Hitung $F_s$ dan tegangan geser rata-rata $\tau_s = F_s / A_s$ dengan $A_s = (b t_0) / \sin\phi$.</li><li>Titik kendali utama: dengan sudut bidang geser $\phi$, keduanya diproyeksikan menjadi $F_s = F_c \cos\phi - F_t \sin\phi$ dan $F_n = F_c \sin\phi + F_t \cos\phi$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dinamometer mengukur gaya potong utama ($F_c$) sejajar $v_c$ dan gaya dorong ($F_t$) tegak lurus $v_c$; dengan sudut bidang geser $\phi$, keduanya diproyeksikan menjadi $F_s = F_c \cos\phi - F_t \sin\phi$ dan $F_n = F_c \sin\phi + F_t \cos\phi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil data $F_c$ dan $F_t$ dari sensor dinamometer; 2. Substitusikan sudut $\phi$ hasil ukur serpih; 3. Hitung $F_s$ dan tegangan geser rata-rata $\tau_s = F_s / A_s$ dengan $A_s = (b t_0) / \sin\phi$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data uji menunjukkan $F_c = 1.000\text{ N}$, $F_t = 400\text{ N}$, dan $\phi = 25^\circ$. Hitung $F_s$. <em>Kunci singkat:</em> $F_s = 1000 \cos(25^\circ) - 400 \sin(25^\circ) \approx 906{,}3 - 169{,}0 = 737{,}3\text{ N}$. <em>Latihan:</em> Hitung gaya normal $F_n$ pada bidang geser tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dekomposisi gaya statis 2D tanpa membahas gaya tiga sumbu pada pemotongan oblik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Efek ukuran (size effect) pada pemotongan sangat tipis</em>, uraian ini membuka jalan menuju <em>Proyeksi gaya ke muka rake ($F, N$) dan koefisien gesek ($\mu$)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda plus/minus saat memproyeksikan gaya $F_t$ ke bidang geser.</p>

  </details>

  <details>
  <summary><h3>B. Proyeksi gaya ke muka rake ($F, N$) dan koefisien gesek ($\mu$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung gaya gesek antarmuka pahat-serpih dan sudut gesek ($\beta_f$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya gesek antarmuka pahat-serpih dan sudut gesek ($\beta_f$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Proyeksi gaya ke muka rake ($F, N$) dan koefisien gesek ($\mu$).</li><li>Alur verifikasi teknis: Masukkan $F_c$, $F_t$, dan sudut rake $\alpha$; kemudian Bagi $F/N$ untuk menentukan koefisien gesek rata-rata $\mu$ dan sudut gesek $\beta_f$.</li><li>Titik kendali utama: koefisien gesek dihitung dari $\mu = F / N = \tan(\beta_f)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya gesek sepanjang muka rake adalah $F = F_c \sin\alpha + F_t \cos\alpha$ dan gaya normal $N = F_c \cos\alpha - F_t \sin\alpha$; koefisien gesek dihitung dari $\mu = F / N = \tan(\beta_f)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan $F_c$, $F_t$, dan sudut rake $\alpha$; 2. Hitung $F$ dan $N$; 3. Bagi $F/N$ untuk menentukan koefisien gesek rata-rata $\mu$ dan sudut gesek $\beta_f$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $F_c = 1.000\text{ N}$, $F_t = 400\text{ N}$, dan $\alpha = 10^\circ$, hitung $F$, $N$, dan $\mu$. <em>Kunci singkat:</em> $F = 1000(0{,}174) + 400(0{,}985) = 568\text{ N}$; $N = 1000(0{,}985) - 400(0{,}174) = 915{,}4\text{ N}$; $\mu = 568/915{,}4 \approx 0{,}62$ ($\beta_f \approx 31{,}8^\circ$). <em>Latihan:</em> Bagaimana perubahan $\mu$ bila memakai cairan pelumas efektif?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas koefisien gesek Coulomb rata-rata tanpa membahas pembagian zona lengket-gelincir (sticking-sliding).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Komponen gaya terukur ($F_c, F_t$) dan proyeksi ke bidang geser ($F_s, F_n$)</em> dengan penerapan di <em>Teori energi minimum Merchant untuk memprediksi sudut geser</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai $\mu$ gesekan pemotongan logam kering dengan koefisien gesek mekanik biasa ($0{,}15$).</p>

  </details>

  <details>
  <summary><h3>C. Teori energi minimum Merchant untuk memprediksi sudut geser</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung sudut geser optimum $\phi$ dari sudut rake dan sudut gesek.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut geser optimum $\phi$ dari sudut rake dan sudut gesek.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Teori energi minimum Merchant untuk memprediksi sudut geser.</li><li>Alur verifikasi teknis: Tentukan sudut rake $\alpha$ dan sudut gesek $\beta_f$; kemudian Bandingkan hasil prediksi dengan $\phi$ eksperimen aktual.</li><li>Langkah penentuan akhir: Bandingkan hasil prediksi dengan $\phi$ eksperimen aktual.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Merchant meminimalkan energi potong terhadap $\phi$ dan memperoleh hubungan terkenal $\phi = 45^\circ + \alpha/2 - \beta_f/2$, menunjukkan bahwa menaikkan rake atau menurunkan gesekan memperbesar $\phi$ dan meringankan potongan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan sudut rake $\alpha$ dan sudut gesek $\beta_f$; 2. Hitung $\phi = 45^\circ + (\alpha - \beta_f)/2$; 3. Bandingkan hasil prediksi dengan $\phi$ eksperimen aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\alpha = 10^\circ$ dan $\beta_f = 32^\circ$, hitung prediksi sudut geser Merchant. <em>Kunci singkat:</em> $\phi = 45^\circ + 5^\circ - 16^\circ = 34^\circ$. <em>Latihan:</em> Jika pelumas menurunkan $\beta_f$ ke $24^\circ$, berapa kenaikan sudut $\phi$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas persamaan Merchant klasik tanpa membahas konstanta kemiringan material $C$ Merchant modifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Proyeksi gaya ke muka rake ($F, N$) dan koefisien gesek ($\mu$)</em> agar siap dipakai pada analisis <em>Perhitungan kekuatan geser dinamis material ($\tau_s$) selama pemotongan</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus Merchant selalu tepat seratus persen untuk segala logam tanpa mengoreksi efek pengerasan regangan.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan kekuatan geser dinamis material ($\tau_s$) selama pemotongan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi tegangan geser aktual di zona primer dibanding kekuatan luluh statis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi tegangan geser aktual di zona primer dibanding kekuatan luluh statis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perhitungan kekuatan geser dinamis material ($\tau_s$) selama pemotongan.</li><li>Alur verifikasi teknis: Hitung luas bidang geser $A_s = b t_0 / \sin\phi$; kemudian Bandingkan dengan tabel nilai kekuatan geser bahan referensi.</li><li>Titik kendali utama: untuk banyak logam, nilai ini tetap relatif konstan melintasi berbagai parameter potong dan mendekati tegangan geser jenuh pada laju regangan tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan geser dihitung dari $\tau_s = F_s \sin\phi / (b t_0)$; untuk banyak logam, nilai ini tetap relatif konstan melintasi berbagai parameter potong dan mendekati tegangan geser jenuh pada laju regangan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung luas bidang geser $A_s = b t_0 / \sin\phi$; 2. Bagi $F_s$ dengan $A_s$ untuk memperoleh $\tau_s$ dalam $\text{MPa}$; 3. Bandingkan dengan tabel nilai kekuatan geser bahan referensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui $F_s = 737\text{ N}$, $b = 3{,}0\text{ mm}$, $t_0 = 0{,}20\text{ mm}$, dan $\phi = 25^\circ$. Hitung $\tau_s$. <em>Kunci singkat:</em> $A_s = (3 \times 0{,}20)/0{,}423 \approx 1{,}42\text{ mm}^2$; $\tau_s = 737 / 1{,}42 \approx 519\text{ MPa}$. <em>Latihan:</em> Hitung $F_s$ baru jika lebar potong $b$ diperbesar menjadi $4{,}0\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metode estimasi $\tau_s$ dari data potong tanpa menguraikan uji split-Hopkinson bar.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Teori energi minimum Merchant untuk memprediksi sudut geser</em> utuh, parameter di sini diteruskan ke <em>Keterbatasan lingkaran Merchant dan model Lee-Shaffer/Oxley</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan luas penampang serpih awal $b t_0$ langsung alih-alih luas bidang geser miring $A_s$.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan lingkaran Merchant dan model Lee-Shaffer/Oxley</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami asumsi ideal teori Merchant dan kapan model yang lebih maju dibutuhkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami asumsi ideal teori Merchant dan kapan model yang lebih maju dibutuhkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Keterbatasan lingkaran Merchant dan model Lee-Shaffer/Oxley.</li><li>Alur verifikasi teknis: Periksa kondisi pemotongan (tajam vs tumpul, laju tinggi vs rendah); kemudian Rujuk model Oxley atau simulasi FEA bila akurasi prediksi gaya $<10\%$ diperlukan.</li><li>Titik kendali utama: teori Lee-Shaffer memakai bidang garis slip plastis ($\phi = 45^\circ + \alpha - \beta_f$), sementara Oxley memasukkan efek suhu dan laju regangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran Merchant mengasumsikan pahat tajam sempurna, gesekan Coulomb konstan, dan tanpa pengerasan regangan; teori Lee-Shaffer memakai bidang garis slip plastis ($\phi = 45^\circ + \alpha - \beta_f$), sementara Oxley memasukkan efek suhu dan laju regangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kondisi pemotongan (tajam vs tumpul, laju tinggi vs rendah); 2. Gunakan Merchant untuk intuisi dan estimasi awal cepat; 3. Rujuk model Oxley atau simulasi FEA bila akurasi prediksi gaya $<10\%$ diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\alpha = 10^\circ$ dan $\beta_f = 32^\circ$, bandingkan prediksi $\phi$ Lee-Shaffer ($45^\circ + 10^\circ - 32^\circ$) dengan Merchant ($34^\circ$). <em>Kunci singkat:</em> Lee-Shaffer memberi $23^\circ$ (lebih kecil $11^\circ$ dibanding Merchant). <em>Latihan:</em> Mengapa angka eksperimen sering berada di antara kedua model tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan asumsi model analitis klasik tanpa menurunkan integrasi persamaan Oxley penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perhitungan kekuatan geser dinamis material ($\tau_s$) selama pemotongan</em> dan mendasari keputusan pada <em>Perhitungan daya potong bersih ($P_c$) dari gaya utama dan kecepatan</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan lingkaran Merchant mentah pada pemotongan tumpul dengan BUE besar lalu heran hasilnya menyimpang jauh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Daya Potong, Energi Spesifik, dan Pemilihan Motor Spindel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Daya Potong, Energi Spesifik, dan Pemilihan Motor Spindel melalui rangkaian materi: Perhitungan daya potong bersih ($P_c$) dari gaya utama dan kecepatan, Estimasi gaya dan daya memakai energi potong spesifik ($K_c$ atau $u$), Efisiensi mekanis mesin ($\eta$) dan penentuan daya motor bruto ($P_m$), Pembagian energi antara daya geser ($P_s$) dan daya gesek ($P_f$), Perhitungan torsi spindel ($T$) untuk operasi pemotongan berdiameter besar.</p>

  <details>
  <summary><h3>A. Perhitungan daya potong bersih ($P_c$) dari gaya utama dan kecepatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan daya yang benar-benar diserap di ujung pahat selama pemotongan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daya yang benar-benar diserap di ujung pahat selama pemotongan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perhitungan daya potong bersih ($P_c$) dari gaya utama dan kecepatan.</li><li>Alur verifikasi teknis: Konversikan kecepatan potong dari $\text{m/menit}$ menjadi $\text{m/s}$ (bagi $60$); kemudian Bagi $1000$ untuk memperoleh nilai dalam $\text{kW}$.</li><li>Titik kendali utama: ini adalah beban minimum sebelum rugi transmisi spindel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya potong dihitung langsung dari $P_c = F_c \cdot v_c$ (dengan $F_c$ dalam Newton dan $v_c$ dalam $\text{m/s}$ menghasilkan Watt); ini adalah beban minimum sebelum rugi transmisi spindel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan kecepatan potong dari $\text{m/menit}$ menjadi $\text{m/s}$ (bagi $60$); 2. Kalikan $F_c \times v_c$; 3. Bagi $1000$ untuk memperoleh nilai dalam $\text{kW}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gaya potong utama $F_c = 1.500\text{ N}$ pada $v_c = 120\text{ m/menit}$ ($2{,}0\text{ m/s}$). Hitung daya potong bersih $P_c$. <em>Kunci singkat:</em> $P_c = 1500 \times 2{,}0 = 3.000\text{ W} = 3{,}0\text{ kW}$. <em>Latihan:</em> Berapa $P_c$ bila $v_c$ dinaikkan menjadi $180\text{ m/menit}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung daya potong mekanis bersih tanpa membahas rugi listrik inverter drive.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keterbatasan lingkaran Merchant dan model Lee-Shaffer/Oxley</em>, uraian ini membuka jalan menuju <em>Estimasi gaya dan daya memakai energi potong spesifik ($K_c$ atau $u$)</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $60$ saat mengkonversi $\text{m/menit}$ ke $\text{m/s}$ sehingga hasil daya melambung $60$ kali lipat.</p>

  </details>

  <details>
  <summary><h3>B. Estimasi gaya dan daya memakai energi potong spesifik ($K_c$ atau $u$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kebutuhan daya motor dengan cepat memakai tabel energi spesifik material.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan daya motor dengan cepat memakai tabel energi spesifik material.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Estimasi gaya dan daya memakai energi potong spesifik ($K_c$ atau $u$).</li><li>Alur verifikasi teknis: Cari nilai $k_c$ sesuai kelompok material dan tebal serpih; kemudian Gunakan rumus praktis $P_c\text{ (kW)} = (MRR \cdot k_c) / 60.000$ (untuk $k_c$ dalam $\text{MPa}$).</li><li>Titik kendali utama: sehingga $P_c = MRR \cdot k_c$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kelompok material memiliki gaya potong spesifik tipikal $k_c$ (misal aluminium $\sim 700\text{ MPa}$, baja karbon $\sim 1.800\text{–}2.500\text{ MPa}$, baja tahan karat $\sim 2.400\text{–}3.000\text{ MPa}$); sehingga $P_c = MRR \cdot k_c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari nilai $k_c$ sesuai kelompok material dan tebal serpih; 2. Hitung $MRR$ dalam $\text{cm}^3/\text{menit}$; 3. Gunakan rumus praktis $P_c\text{ (kW)} = (MRR \cdot k_c) / 60.000$ (untuk $k_c$ dalam $\text{MPa}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membubut baja ($k_c = 2.000\text{ MPa}$) dengan $MRR = 60\text{ cm}^3/\text{menit}$. Hitung daya potong bersih $P_c$. <em>Kunci singkat:</em> $P_c = (60 \times 2000) / 60.000 = 2{,}0\text{ kW}$. <em>Latihan:</em> Hitung $P_c$ jika benda diganti aluminium ($k_c = 700\text{ MPa}$) pada $MRR$ sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai nilai energi spesifik praktis untuk estimasi cepat tanpa membahas koreksi sudut rake kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Perhitungan daya potong bersih ($P_c$) dari gaya utama dan kecepatan</em> dengan penerapan di <em>Efisiensi mekanis mesin ($\eta$) dan penentuan daya motor bruto ($P_m$)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka $k_c$ aluminium saat memotong baja paduan keras sehingga motor spindel trip kelebihan beban.</p>

  </details>

  <details>
  <summary><h3>C. Efisiensi mekanis mesin ($\eta$) dan penentuan daya motor bruto ($P_m$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memasukkan kehilangan daya gearbox dan bantalan untuk memilih kapasitas mesin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan kehilangan daya gearbox dan bantalan untuk memilih kapasitas mesin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Efisiensi mekanis mesin ($\eta$) dan penentuan daya motor bruto ($P_m$).</li><li>Alur verifikasi teknis: Hitung daya potong bersih $P_c$ untuk operasi paling berat (roughing); kemudian Bandingkan dengan rating daya kontinu motor spindel.</li><li>Titik kendali utama: maka daya motor bruto yang diperlukan adalah $P_m = P_c / \eta$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi transmisi mekanis mesin perkakas ($\eta$) umumnya berkisar $0{,}75\text{–}0{,}85$; maka daya motor bruto yang diperlukan adalah $P_m = P_c / \eta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya potong bersih $P_c$ untuk operasi paling berat (roughing); 2. Bagi dengan efisiensi transmisi $\eta$; 3. Bandingkan dengan rating daya kontinu motor spindel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operasi roughing membutuhkan $P_c = 6{,}0\text{ kW}$ pada mesin dengan efisiensi transmisi $\eta = 0{,}80$. Hitung daya motor minimum. <em>Kunci singkat:</em> $P_m = 6{,}0 / 0{,}80 = 7{,}5\text{ kW}$. <em>Latihan:</em> Berapa persen tambahan margin bila memilih mesin bermotor $11\text{ kW}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas neraca daya mekanis sederhana tanpa membahas kurva torsi vs rpm servo spindel.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Estimasi gaya dan daya memakai energi potong spesifik ($K_c$ atau $u$)</em> agar siap dipakai pada analisis <em>Pembagian energi antara daya geser ($P_s$) dan daya gesek ($P_f$)</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kelayakan pemotongan kasar hanya dengan membandingkan $P_c$ langsung terhadap rating puncak $S_6$ motor.</p>

  </details>

  <details>
  <summary><h3>D. Pembagian energi antara daya geser ($P_s$) dan daya gesek ($P_f$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami seberapa besar porsi daya yang berubah menjadi panas di bidang geser vs muka rake.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami seberapa besar porsi daya yang berubah menjadi panas di bidang geser vs muka rake.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembagian energi antara daya geser ($P_s$) dan daya gesek ($P_f$).</li><li>Alur verifikasi teknis: Hitung $P_s = F_s \cdot v_s$ dan $P_f = F \cdot v_{chip}$; kemudian Gunakan rasio keduanya untuk mengevaluasi manfaat pelumasan.</li><li>Langkah penentuan akhir: Gunakan rasio keduanya untuk mengevaluasi manfaat pelumasan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total daya potong hampir seluruhnya berubah menjadi panas melalui dua kanal: daya geser $P_s = F_s \cdot v_s$ (umumnya $65\text{–}75\%$) dan daya gesek rake $P_f = F \cdot v_{chip}$ ($25\text{–}35\%$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $P_s = F_s \cdot v_s$ dan $P_f = F \cdot v_{chip}$; 2. Jumlahkan keduanya dan verifikasi kesesuaiannya terhadap $P_c = F_c \cdot v_c$; 3. Gunakan rasio keduanya untuk mengevaluasi manfaat pelumasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $P_c = 3{,}0\text{ kW}$ dengan $P_s = 2{,}1\text{ kW}$ dan $P_f = 0{,}9\text{ kW}$, berapa persen daya yang terserap oleh gesekan antarmuka rake? <em>Kunci singkat:</em> $0{,}9 / 3{,}0 = 30\%$. <em>Latihan:</em> Komponen mana yang langsung turun bila pelumas berhasil menurunkan $\mu$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada pembagian kanal energi mekanis tanpa membahas konduksi panas transien.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Efisiensi mekanis mesin ($\eta$) dan penentuan daya motor bruto ($P_m$)</em> utuh, parameter di sini diteruskan ke <em>Perhitungan torsi spindel ($T$) untuk operasi pemotongan berdiameter besar</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa gesekan di muka rake menghasilkan panas lokal terkonsentrasi tinggi langsung pada baji pahat.</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan torsi spindel ($T$) untuk operasi pemotongan berdiameter besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memeriksa batas torsi spindel terutama pada putaran rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas torsi spindel terutama pada putaran rendah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Perhitungan torsi spindel ($T$) untuk operasi pemotongan berdiameter besar.</li><li>Alur verifikasi teknis: Hitung kecepatan sudut $\omega = 2\pi n / 60$; kemudian Pastikan $T$ di bawah rating torsi gearbox pada rpm tersebut.</li><li>Langkah penentuan akhir: Pastikan $T$ di bawah rating torsi gearbox pada rpm tersebut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada diameter besar atau pengeboran berat berkecepatan rendah, batas pemotongan sering kali ditentukan oleh torsi maksimum ($T = P_c / \omega = F_c \cdot D / 2$), bukan daya puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kecepatan sudut $\omega = 2\pi n / 60$; 2. Hitung torsi $T = P_c / \omega$ dalam $\text{N}\cdot\text{m}$; 3. Pastikan $T$ di bawah rating torsi gearbox pada rpm tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daya potong $P_c = 3.000\text{ W}$ pada putaran rendah $n = 150\text{ rpm}$. Hitung torsi spindel yang dibutuhkan. <em>Kunci singkat:</em> $\omega = 2\pi(150)/60 \approx 15{,}71\text{ rad/s}$; $T = 3000 / 15{,}71 \approx 191\text{ N}\cdot\text{m}$. <em>Latihan:</em> Berapa torsi yang dibutuhkan bila putaran dinaikkan menjadi $600\text{ rpm}$ pada daya sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kalkulasi torsi spindel statis tanpa membahas perhitungan kekuatan pasak poros utama.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pembagian energi antara daya geser ($P_s$) dan daya gesek ($P_f$)</em> dan mendasari keputusan pada <em>Dekomposisi gaya tiga dimensi ($F_c, F_f, F_p$) pada pembubutan</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek angka $\text{kW}$ mesin saat merencanakan pengeboran besar pada rpm rendah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Gaya Potong pada Proses Bubut, Frais, dan Bor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gaya Potong pada Proses Bubut, Frais, dan Bor melalui rangkaian materi: Dekomposisi gaya tiga dimensi ($F_c, F_f, F_p$) pada pembubutan, Gaya dan daya rata-rata pada proses frais (milling), Gaya dorong aksial (thrust force) dan torsi pada pengeboran, Gaya potong spesifik pada penggerindaan (grinding), Pengukuran gaya potong memakai dinamometer laboratorium.</p>

  <details>
  <summary><h3>A. Dekomposisi gaya tiga dimensi ($F_c, F_f, F_p$) pada pembubutan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami rasio tipikal ketiga komponen gaya pada operasi turning.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami rasio tipikal ketiga komponen gaya pada operasi turning.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Dekomposisi gaya tiga dimensi ($F_c, F_f, F_p$) pada pembubutan.</li><li>Alur verifikasi teknis: Hitung gaya potong utama $F_c \approx k_c \cdot f \cdot a_p$; kemudian Evaluasi arah dorongan total terhadap cekam dan tailstock.</li><li>Titik kendali utama: gaya makan aksial ($F_f$) sekitar $40\text{–}60\%$ dari $F_c$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pembubutan standar, gaya potong tangensial ($F_c$) terbesar; gaya makan aksial ($F_f$) sekitar $40\text{–}60\%$ dari $F_c$; dan gaya pasif radial ($F_p$) sekitar $20\text{–}40\%$ tergantung sudut masuk dan radius hidung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gaya potong utama $F_c \approx k_c \cdot f \cdot a_p$; 2. Taksir $F_f$ dan $F_p$ memakai faktor proporsi geometri pahat; 3. Evaluasi arah dorongan total terhadap cekam dan tailstock.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembubutan dengan $F_c = 1.200\text{ N}$ memiliki rasio $F_f/F_c = 0{,}50$ dan $F_p/F_c = 0{,}30$. Hitung besar $F_f$, $F_p$, dan resultan totalnya. <em>Kunci singkat:</em> $F_f = 600\text{ N}$, $F_p = 360\text{ N}$; $F_R = \sqrt{1200^2+600^2+360^2} \approx 1.389\text{ N}$. <em>Latihan:</em> Gaya mana yang paling menyebabkan poros ramping melengkung menjauhi pahat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas taksiran komponen gaya bubut tanpa membahas dinamometer piezoelektrik 3-sumbu.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Perhitungan torsi spindel ($T$) untuk operasi pemotongan berdiameter besar</em>, uraian ini membuka jalan menuju <em>Gaya dan daya rata-rata pada proses frais (milling)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan gaya dorong radial $F_p$ saat memakai pahat beradius hidung besar untuk finishing.</p>

  </details>

  <details>
  <summary><h3>B. Gaya dan daya rata-rata pada proses frais (milling)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kebutuhan daya dari tebal serpih rata-rata dan jumlah gigi aktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kebutuhan daya dari tebal serpih rata-rata dan jumlah gigi aktif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Gaya dan daya rata-rata pada proses frais (milling).</li><li>Alur verifikasi teknis: Hitung tebal serpih rata-rata berdasarkan lebar potong radial ($a_e$) dan diameter pisau ($D$); kemudian Kalikan $MRR$ dengan $k_c$ untuk menentukan daya rata-rata.</li><li>Titik kendali utama: estimasi daya rata-rata dihitung memakai $P_c = MRR \cdot k_c$ dengan $k_c$ dievaluasi pada tebal serpih rata-rata $h_m$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap gigi frais memotong secara terputus dengan tebal serpih berubah-ubah, gaya per gigi berosilasi; estimasi daya rata-rata dihitung memakai $P_c = MRR \cdot k_c$ dengan $k_c$ dievaluasi pada tebal serpih rata-rata $h_m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tebal serpih rata-rata berdasarkan lebar potong radial ($a_e$) dan diameter pisau ($D$); 2. Hitung $MRR = a_e \cdot a_p \cdot v_f$; 3. Kalikan $MRR$ dengan $k_c$ untuk menentukan daya rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Face milling baja ($k_c = 2.200\text{ MPa}$) memakai $a_e = 50\text{ mm}$, $a_p = 3{,}0\text{ mm}$, dan $v_f = 400\text{ mm/menit}$. Hitung $MRR$ dan $P_c$. <em>Kunci singkat:</em> $MRR = 60\text{ cm}^3/\text{menit}$; $P_c = (60 \times 2200)/60.000 = 2{,}2\text{ kW}$. <em>Latihan:</em> Berapa $P_c$ jika $a_p$ diperdalam menjadi $4{,}5\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas daya rata-rata frais tanpa menurunkan integrasi gaya sesaat sudut putar gigi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Dekomposisi gaya tiga dimensi ($F_c, F_f, F_p$) pada pembubutan</em> dengan penerapan di <em>Gaya dorong aksial (thrust force) dan torsi pada pengeboran</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai daya rata-rata tanpa margin faktor puncak saat hanya $1$ gigi yang memotong bergantian (beban kejut).</p>

  </details>

  <details>
  <summary><h3>C. Gaya dorong aksial (thrust force) dan torsi pada pengeboran</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung beban tekan vertikal dan momen puntir mata bor twist drill.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beban tekan vertikal dan momen puntir mata bor twist drill.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Gaya dorong aksial (thrust force) dan torsi pada pengeboran.</li><li>Alur verifikasi teknis: Tentukan diameter bor $D$, pemakanan $f$, dan faktor material; kemudian Pastikan gaya dorong aksial tidak melampaui kekuatan meja bor atau ragum.</li><li>Titik kendali utama: membuat pilot hole meniadakan beban chisel edge.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengeboran memiliki dua mata potong dan satu chisel edge tumpul di tengah yang menyumbang sekitar $40\text{–}60\%$ total gaya dorong aksial ($F_z$); membuat pilot hole meniadakan beban chisel edge.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan diameter bor $D$, pemakanan $f$, dan faktor material; 2. Taksir torsi $M = k_c f D^2 / 8$ (satuan konsisten); 3. Pastikan gaya dorong aksial tidak melampaui kekuatan meja bor atau ragum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengebor dengan $D = 16\text{ mm}$, $f = 0{,}20\text{ mm/put}$, dan $k_c = 2.000\text{ N/mm}^2$. Hitung taksiran torsi $M = k_c f D^2 / 8$. <em>Kunci singkat:</em> $M = (2000 \times 0{,}20 \times 256) / 8 = 12.800\text{ N}\cdot\text{mm} = 12{,}8\text{ N}\cdot\text{m}$. <em>Latihan:</em> Bagaimana torsi berubah bila diameter digandakan menjadi $32\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas estimasi torsi pengeboran dasar tanpa membahas model gaya twist drill multi-elemen.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Gaya dan daya rata-rata pada proses frais (milling)</em> agar siap dipakai pada analisis <em>Gaya potong spesifik pada penggerindaan (grinding)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan gaya dorong aksial saat ujung chisel edge mata bor besar tumpul.</p>

  </details>

  <details>
  <summary><h3>D. Gaya potong spesifik pada penggerindaan (grinding)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa energi spesifik gerinda jauh lebih besar dari bubut dan frais.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa energi spesifik gerinda jauh lebih besar dari bubut dan frais.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Gaya potong spesifik pada penggerindaan (grinding).</li><li>Alur verifikasi teknis: Hitung $MRR$ gerinda ($w \cdot a_p \cdot v_w$); kemudian Evaluasi risiko luka bakar termal bila daya per lebar kontak terlalu tinggi.</li><li>Langkah penentuan akhir: Evaluasi risiko luka bakar termal bila daya per lebar kontak terlalu tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akibat rake sangat negatif pada butir abrasif acak dan ketebalan serpih mikro, energi spesifik gerinda mencapai $30\text{–}60\text{ J/mm}^3$ (lebih dari $10$ kali lipat pembubutan biasa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $MRR$ gerinda ($w \cdot a_p \cdot v_w$); 2. Kalikan dengan energi spesifik gerinda tipikal; 3. Evaluasi risiko luka bakar termal bila daya per lebar kontak terlalu tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gerinda datar baja memiliki $MRR = 0{,}5\text{ cm}^3/\text{menit}$ ($8{,}33\text{ mm}^3/\text{s}$) dengan energi spesifik $u = 40\text{ J/mm}^3$. Hitung daya potong bersih. <em>Kunci singkat:</em> $P_c = 8{,}33 \times 40 \approx 333\text{ W}$ (hampir seluruhnya menjadi panas di benda!). <em>Latihan:</em> Bandingkan nilai energi spesifik tersebut dengan bubut baja ($\sim 2{,}5\text{ J/mm}^3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada perbandingan energi gerinda tanpa membahas model keausan butir roda abrasif.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Gaya dorong aksial (thrust force) dan torsi pada pengeboran</em> utuh, parameter di sini diteruskan ke <em>Pengukuran gaya potong memakai dinamometer laboratorium</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan laju buang volume gerinda setinggi frais tanpa membakar kekerasan permukaan baja.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran gaya potong memakai dinamometer laboratorium</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal prinsip kerja sensor regangan dan piezoelektrik dalam validasi model.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal prinsip kerja sensor regangan dan piezoelektrik dalam validasi model.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengukuran gaya potong memakai dinamometer laboratorium.</li><li>Alur verifikasi teknis: Lakukan kalibrasi nol dan verifikasi sensitivitas tiap sumbu gaya; kemudian Saring noise listrik sebelum menghitung rata-rata gaya.</li><li>Langkah penentuan akhir: Saring noise listrik sebelum menghitung rata-rata gaya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dinamometer piezoelektrik kuarsa kaku mengubah gaya menjadi muatan listrik proporsional tanpa melendut besar, ideal untuk merekam dinamika gaya potong milidetik demi milidetik pada frais atau bubut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan kalibrasi nol dan verifikasi sensitivitas tiap sumbu gaya; 2. Pastikan frekuensi pribadi dinamometer jauh di atas frekuensi masuk gigi pahat; 3. Saring noise listrik sebelum menghitung rata-rata gaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pisau frais $4$ flute berputar $1.500\text{ rpm}$. Berapa frekuensi masuk gigi (tooth passing frequency)? <em>Kunci singkat:</em> $f_t = (1500 / 60) \times 4 = 100\text{ Hz}$. <em>Latihan:</em> Berapa minimum laju sampling (Nyquist) untuk merekam sinyal dasar tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dasar akuisisi data dinamometer tanpa menguraikan pengkabelan charge amplifier.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Gaya potong spesifik pada penggerindaan (grinding)</em> dan mendasari keputusan pada <em>Neraca panas: distribusi panas ke serpih, pahat, dan benda kerja</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai frekuensi sampling terlalu rendah sehingga puncak gaya benturan gigi terlewat (aliasing).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Suhu Pemotongan dan Distribusi Panas Zona Potong</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Suhu Pemotongan dan Distribusi Panas Zona Potong melalui rangkaian materi: Neraca panas: distribusi panas ke serpih, pahat, dan benda kerja, Estimasi suhu antarmuka pahat-serpih memakai persamaan Loewen-Shaw / Trigger-Chao, Metode pengukuran suhu potong: termokopel pahat-benda dan pirometer IR, Dampak suhu tinggi terhadap kekerasan panas (hot hardness) pahat, Pengaruh cairan pendingin, MQL, dan pemotongan kering terhadap retak termal.</p>

  <details>
  <summary><h3>A. Neraca panas: distribusi panas ke serpih, pahat, dan benda kerja</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami ke mana perginya panas yang dibangkitkan pada kecepatan potong tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami ke mana perginya panas yang dibangkitkan pada kecepatan potong tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Neraca panas: distribusi panas ke serpih, pahat, dan benda kerja.</li><li>Alur verifikasi teknis: Identifikasi faktor yang meningkatkan porsi panas terbuang lewat serpih (seperti $v_c$ tinggi); kemudian Pantau warna serpih sebagai indikator suhu.</li><li>Langkah penentuan akhir: Pantau warna serpih sebagai indikator suhu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pembubutan cepat, sekitar $75\text{–}85\%$ panas terbawa pergi bersama serpih panas, $10\text{–}15\%$ masuk ke pahat (merusak kekerasan), dan hanya $5\text{–}10\%$ tertinggal di benda kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi faktor yang meningkatkan porsi panas terbuang lewat serpih (seperti $v_c$ tinggi); 2. Waspadai baja tahan karat yang menghantarkan panas buruk sehingga memaksa lebih banyak panas ke pahat; 3. Pantau warna serpih sebagai indikator suhu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika total daya potong $P_c = 2.000\text{ W}$ dan $80\%$ terbawa serpih, berapa Watt panas yang masuk ke gabungan pahat dan benda kerja? <em>Kunci singkat:</em> $20\% \times 2000 = 400\text{ W}$. <em>Latihan:</em> Mengapa potongan kasar berkecepatan tinggi kadang justru membuat benda kerja lebih dingin daripada potongan lambat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas neraca panas makro tanpa menyelesaikan persamaan diferensial perpindahan panas 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran gaya potong memakai dinamometer laboratorium</em>, uraian ini membuka jalan menuju <em>Estimasi suhu antarmuka pahat-serpih memakai persamaan Loewen-Shaw / Trigger-Chao</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan kecepatan potong pada bahan tahan panas tanpa memperhatikan lonjakan suhu muka rake pahat.</p>

  </details>

  <details>
  <summary><h3>B. Estimasi suhu antarmuka pahat-serpih memakai persamaan Loewen-Shaw / Trigger-Chao</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai bagaimana kecepatan potong dan pemakanan memengaruhi suhu rata-rata ujung pahat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai bagaimana kecepatan potong dan pemakanan memengaruhi suhu rata-rata ujung pahat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Estimasi suhu antarmuka pahat-serpih memakai persamaan Loewen-Shaw / Trigger-Chao.</li><li>Alur verifikasi teknis: Gunakan eksponen pendekatan $T \propto v_c^{0{,}45} f^{0{,}25}$; kemudian Prioritaskan menaikkan $f$ jika ingin menaikkan $MRR$ tanpa membakar pahat.</li><li>Langkah penentuan akhir: Prioritaskan menaikkan $f$ jika ingin menaikkan $MRR$ tanpa membakar pahat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu rata-rata antarmuka naik sebanding dengan $v_c^{0{,}4\text{–}0{,}5}$ dan $f^{0{,}2\text{–}0{,}3}$, menunjukkan bahwa kecepatan potong jauh lebih sensitif dalam memicu lonjakan panas daripada pemakanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan eksponen pendekatan $T \propto v_c^{0{,}45} f^{0{,}25}$; 2. Bandingkan rasio kenaikan suhu saat menggandakan $v_c$ vs menggandakan $f$; 3. Prioritaskan menaikkan $f$ jika ingin menaikkan $MRR$ tanpa membakar pahat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $v_c$ digandakan ($2\times$) pada $T \propto v_c^{0{,}45}$, berapa faktor kenaikan suhu antarmuka? <em>Kunci singkat:</em> $2^{0{,}45} \approx 1{,}37$ ($+37\%$). Bandingkan dengan menggandakan $f$: $2^{0{,}25} \approx 1{,}19$ ($+19\%$). <em>Latihan:</em> Mana yang lebih aman menaikkan $MRR$ dua kali lipat dari sisi panas pahat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tren penskalaan suhu tanpa menurunkan konstanta termal Jaeger penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Neraca panas: distribusi panas ke serpih, pahat, dan benda kerja</em> dengan penerapan di <em>Metode pengukuran suhu potong: termokopel pahat-benda dan pirometer IR</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan $f$ serendah mungkin sambil menaikkan $v_c$ drastis sehingga ujung pahat cepat hangus.</p>

  </details>

  <details>
  <summary><h3>C. Metode pengukuran suhu potong: termokopel pahat-benda dan pirometer IR</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenal teknik eksperimen pemantauan suhu di zona potong tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal teknik eksperimen pemantauan suhu di zona potong tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Metode pengukuran suhu potong: termokopel pahat-benda dan pirometer IR.</li><li>Alur verifikasi teknis: Kalibrasi pasangan material pahat dan benda untuk metode termokopel; kemudian Hindari permukaan mengilap logam polos pada pembacaan IR tanpa koreksi.</li><li>Titik kendali utama: kamera inframerah (IR) memetakan kontur suhu permukaan namun terhalang serpih dan coolant.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Termokopel pahat-benda memanfaatkan sambungan bimetallik alami antara pahat dan logam benda kerja untuk membaca suhu rata-rata antarmuka; kamera inframerah (IR) memetakan kontur suhu permukaan namun terhalang serpih dan coolant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalibrasi pasangan material pahat dan benda untuk metode termokopel; 2. Setel nilai emisivitas permukaan benda secara tepat pada kamera IR; 3. Hindari permukaan mengilap logam polos pada pembacaan IR tanpa koreksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa kamera IR sering membaca suhu terlalu rendah pada serpihan aluminium yang mengilap? <em>Kunci singkat:</em> Emisivitas aluminium poles sangat rendah ($\varepsilon < 0{,}1$) sehingga memantulkan radiasi ruangan dingin. <em>Latihan:</em> Sebutkan $1$ kelebihan termokopel terbenam (embedded thermocouple) dibanding kamera IR.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas instrumen ukur suhu laboratorium tanpa membahas desain rangkaian kompensasi cold-junction.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Estimasi suhu antarmuka pahat-serpih memakai persamaan Loewen-Shaw / Trigger-Chao</em> agar siap dipakai pada analisis <em>Dampak suhu tinggi terhadap kekerasan panas (hot hardness) pahat</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca suhu ujung pahat langsung menggunakan termometer tembak IR murah tanpa mengoreksi emisivitas.</p>

  </details>

  <details>
  <summary><h3>D. Dampak suhu tinggi terhadap kekerasan panas (hot hardness) pahat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih material pahat berdasarkan batas suhu kerja sebelum melunak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih material pahat berdasarkan batas suhu kerja sebelum melunak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Dampak suhu tinggi terhadap kekerasan panas (hot hardness) pahat.</li><li>Alur verifikasi teknis: Cocokkan perkiraan suhu potong maksimum terhadap batas hot hardness material pahat; kemudian Turunkan $v_c$ bila suhu mendekati batas lunak.</li><li>Titik kendali utama: HSS bertahan hingga $550\text{–}600^\circ\text{C}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baja karbon biasa melunak sekitar $200^\circ\text{C}$; HSS bertahan hingga $550\text{–}600^\circ\text{C}$; karbida tungsten hingga $900\text{–}1.000^\circ\text{C}$; sedangkan keramik dan CBN tetap keras di atas $1.200^\circ\text{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan perkiraan suhu potong maksimum terhadap batas hot hardness material pahat; 2. Gunakan pelapisan termal (seperti $\text{Al}_2\text{O}_3$) untuk menghalangi aliran panas ke substrat; 3. Turunkan $v_c$ bila suhu mendekati batas lunak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pemotongan baja kering mencapai suhu $850^\circ\text{C}$ di ujung pahat, material pahat mana yang wajib dipilih: HSS atau karbida berlapis? <em>Kunci singkat:</em> Karbida berlapis, karena HSS sudah kehilangan kekerasannya sejak $600^\circ\text{C}$. <em>Latihan:</em> Berapa selisih suhu aman antara batas HSS dan karbida?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas batas termal praktis pahat tanpa menguraikan diagram fasa paduan tungsten-kobalt.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Metode pengukuran suhu potong: termokopel pahat-benda dan pirometer IR</em> utuh, parameter di sini diteruskan ke <em>Pengaruh cairan pendingin, MQL, dan pemotongan kering terhadap retak termal</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa pahat HSS memotong baja pada kecepatan karbida sehingga tepi potong langsung lumer tumpul dalam hitungan detik.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh cairan pendingin, MQL, dan pemotongan kering terhadap retak termal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih strategi pendinginan agar tidak memicu kejut termal pada pahat getas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi pendinginan agar tidak memicu kejut termal pada pahat getas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh cairan pendingin, MQL, dan pemotongan kering terhadap retak termal.</li><li>Alur verifikasi teknis: Evaluasi apakah operasi bersifat kontinu (bubut) atau terputus (frais); kemudian Bila memakai coolant, alirkan deras stabil tanpa terputus-putus.</li><li>Titik kendali utama: pemotongan kering atau MQL sering justru lebih awet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pemotongan terputus seperti frais karbida atau keramik, aliran coolant cair memicu siklus panas-dingin ekstrem yang menimbulkan retak sisir (thermal comb cracks); pemotongan kering atau MQL sering justru lebih awet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah operasi bersifat kontinu (bubut) atau terputus (frais); 2. Pada frais karbida baja, pertimbangkan udara tekan/kering; 3. Bila memakai coolant, alirkan deras stabil tanpa terputus-putus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mesin frais karbida, mengapa semprotan coolant yang kadang mengenai kadang meleset lebih buruk daripada kering total? <em>Kunci singkat:</em> Kejutan dingin mendadak di atas gigi membara memicu retak lelah termal (thermal shock cracks). <em>Latihan:</em> Pada logam apa aliran coolant tekanan tinggi tetap wajib di frais?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas strategi termal fluida potong tanpa menguraikan kimia emulsi coolant.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Dampak suhu tinggi terhadap kekerasan panas (hot hardness) pahat</em> dan mendasari keputusan pada <em>Tiga mekanisme keausan utama: abrasi, adhesi, dan difusi</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyiram air dingin langsung ke insert keramik panas membara saat berhenti darurat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Mekanisme Keausan Pahat dan Persamaan Umur Pahat Taylor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mekanisme Keausan Pahat dan Persamaan Umur Pahat Taylor melalui rangkaian materi: Tiga mekanisme keausan utama: abrasi, adhesi, dan difusi, Kriteria batas umur pahat: keausan flank ($VB$) dan kegagalan mendadak, Persamaan umur pahat Taylor dasar ($v_c T^n = C$), Persamaan Taylor diperluas ($v_c T^n f^a d^b = C$), Pencarian kecepatan potong biaya minimum ($v_{min}$) dan waktu minimum ($v_{max}$).</p>

  <details>
  <summary><h3>A. Tiga mekanisme keausan utama: abrasi, adhesi, dan difusi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengaitkan tanda fisik kerusakan pahat dengan akar mekanisme penyebabnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan tanda fisik kerusakan pahat dengan akar mekanisme penyebabnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Tiga mekanisme keausan utama: abrasi, adhesi, dan difusi.</li><li>Alur verifikasi teknis: Periksa posisi aus (flank face, rake face, atau garis kedalaman/notch) memakai mikroskop; kemudian Sesuaikan grade lapisan pahat atau parameter.</li><li>Titik kendali utama: adhesi menarik serpih mikro bersama BUE.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Abrasi menggerus sisi flank oleh partikel keras benda; adhesi menarik serpih mikro bersama BUE; difusi memindahkan atom pahat ke serpih pada suhu sangat tinggi sehingga membentuk kawah (crater) di muka rake.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa posisi aus (flank face, rake face, atau garis kedalaman/notch) memakai mikroskop; 2. Hubungkan pola aus dominan dengan suhu dan kecepatan potong; 3. Sesuaikan grade lapisan pahat atau parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pahat karbida menunjukkan kawah cekung dalam di muka rake tepat di belakang sisi potong setelah kecepatan dinaikkan tajam. Mekanisme apa yang dominan? <em>Kunci singkat:</em> Keausan difusi/kimia akibat suhu antarmuka terlalu tinggi. <em>Latihan:</em> Lapisan keramik apa yang tahan difusi pada baja kecepatan tinggi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengenalan mekanisme keausan tanpa membahas kimia sintesis lapisan CVD.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaruh cairan pendingin, MQL, dan pemotongan kering terhadap retak termal</em>, uraian ini membuka jalan menuju <em>Kriteria batas umur pahat: keausan flank ($VB$) dan kegagalan mendadak</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti insert dengan tipe lebih keras namun tetap getas saat masalah sebenarnya adalah chipping benturan.</p>

  </details>

  <details>
  <summary><h3>B. Kriteria batas umur pahat: keausan flank ($VB$) dan kegagalan mendadak</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menetapkan ambang batas penggantian pahat objektif sebelum dimensi rusak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan ambang batas penggantian pahat objektif sebelum dimensi rusak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kriteria batas umur pahat: keausan flank ($VB$) dan kegagalan mendadak.</li><li>Alur verifikasi teknis: Ukur lebar pita aus $VB$ pada interval waktu potong tetap; kemudian Ganti pahat tepat sebelum masuk zona aus cepat.</li><li>Langkah penentuan akhir: Ganti pahat tepat sebelum masuk zona aus cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sesuai standar ISO 3685, umur pahat bubut umumnya berakhir ketika lebar keausan tepi rata-rata mencapai $VB = 0{,}30\text{ mm}$ (atau $VB_{max} = 0{,}60\text{ mm}$ untuk aus tak seragam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur lebar pita aus $VB$ pada interval waktu potong tetap; 2. Plot kurva keausan terhadap waktu untuk mengenali zona aus awal, stabil, dan cepat; 3. Ganti pahat tepat sebelum masuk zona aus cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keausan $VB$ terukur $0{,}10\text{ mm}$ pada menit $10$, $0{,}20\text{ mm}$ pada menit $25$, dan $0{,}30\text{ mm}$ pada menit $40$. Berapa umur pahat $T$ pada kriteria $VB = 0{,}30\text{ mm}$? <em>Kunci singkat:</em> $T = 40\text{ menit}$ potong murni. <em>Latihan:</em> Apa risiko jika operator tetap memakai pahat sampai $VB = 0{,}80\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum kriteria ISO 3685 praktis tanpa menurunkan tabel pengujian laboratorium penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Tiga mekanisme keausan utama: abrasi, adhesi, dan difusi</em> dengan penerapan di <em>Persamaan umur pahat Taylor dasar ($v_c T^n = C$)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pahat jalan terus hingga patah total dan merusak permukaan benda kerja serta toolholder.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan umur pahat Taylor dasar ($v_c T^n = C$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung perubahan umur pahat ketika kecepatan potong dinaikkan atau diturunkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan umur pahat ketika kecepatan potong dinaikkan atau diturunkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Persamaan umur pahat Taylor dasar ($v_c T^n = C$).</li><li>Alur verifikasi teknis: Tentukan konstanta $C$ dan eksponen $n$ dari data uji dua kecepatan; kemudian Bandingkan umur pahat pada dua skenario kecepatan potong.</li><li>Titik kendali utama: nilai eksponen tipikal $n \approx 0{,}12$ untuk HSS, $0{,}25$ untuk karbida, dan $0{,}50\text{–}0{,}70$ untuk keramik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Taylor menyatakan bahwa kenaikan kecil pada $v_c$ memangkas umur pahat secara eksponensial; nilai eksponen tipikal $n \approx 0{,}12$ untuk HSS, $0{,}25$ untuk karbida, dan $0{,}50\text{–}0{,}70$ untuk keramik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan konstanta $C$ dan eksponen $n$ dari data uji dua kecepatan; 2. Hitung $T = (C / v_c)^{1/n}$; 3. Bandingkan umur pahat pada dua skenario kecepatan potong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pahat karbida ($n = 0{,}25$) memiliki umur $T_1 = 60\text{ menit}$ pada $v_1 = 150\text{ m/menit}$. Berapa umur $T_2$ jika $v_c$ dinaikkan $20\%$ ke $180\text{ m/menit}$? <em>Kunci singkat:</em> $T_2 = 60 \times (150/180)^4 \approx 60 \times 0{,}482 \approx 28{,}9\text{ menit}$ (umur turun separuh!). <em>Latihan:</em> Hitung $T_2$ bila $v_c$ diturunkan menjadi $120\text{ m/menit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menerapkan persamaan Taylor dasar tanpa membahas model Taylor diperluas (memasukkan $f$ dan $a_p$).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Kriteria batas umur pahat: keausan flank ($VB$) dan kegagalan mendadak</em> agar siap dipakai pada analisis <em>Persamaan Taylor diperluas ($v_c T^n f^a d^b = C$)</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan kecepatan potong $50\%$ dengan asumsi umur pahat hanya turun $50\%$.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan Taylor diperluas ($v_c T^n f^a d^b = C$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan sensitivitas umur pahat terhadap $v_c$, pemakanan $f$, dan kedalaman $a_p$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan sensitivitas umur pahat terhadap $v_c$, pemakanan $f$, dan kedalaman $a_p$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Persamaan Taylor diperluas ($v_c T^n f^a d^b = C$).</li><li>Alur verifikasi teknis: Susun target $MRR$ yang ingin dicapai; kemudian Baru sesuaikan $v_c$ agar mencapai target umur pahat ekonomis.</li><li>Titik kendali utama: karena itu menaikkan $a_p$ lebih hemat umur pahat daripada menaikkan $v_c$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum urutan sensitivitas paling besar ke kecil adalah kecepatan potong ($1$), lalu pemakanan ($a \approx 0{,}5\text{–}0{,}8$), lalu kedalaman potong ($b \approx 0{,}15\text{–}0{,}30$); karena itu menaikkan $a_p$ lebih hemat umur pahat daripada menaikkan $v_c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun target $MRR$ yang ingin dicapai; 2. Utamakan memaksimalkan $a_p$ dan $f$ dalam batas kekakuan mesin/kekasaran; 3. Baru sesuaikan $v_c$ agar mencapai target umur pahat ekonomis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menggandakan $MRR$, bandingkan efek menaikkan $v_c$ ($2\times$) dibanding menaikkan $a_p$ ($2\times$) jika $n = 0{,}25$ dan $b = 0{,}25$. <em>Kunci singkat:</em> Menaikkan $v_c$ menurunkan umur menjadi $(1/2)^4 = 1/16$ kali; menaikkan $a_p$ hanya $(1/2)^{0{,}25/0{,}25} = 1/2$ kali. <em>Latihan:</em> Mana strategi roughing terbaik untuk menghemat insert?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas interpretasi eksponen relatif tanpa membahas regresi multi-variabel statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Persamaan umur pahat Taylor dasar ($v_c T^n = C$)</em> utuh, parameter di sini diteruskan ke <em>Pencarian kecepatan potong biaya minimum ($v_{min}$) dan waktu minimum ($v_{max}$)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong tipis berkali-kali pada kecepatan tinggi saat melakukan roughing sehingga insert jauh lebih boros.</p>

  </details>

  <details>
  <summary><h3>E. Pencarian kecepatan potong biaya minimum ($v_{min}$) dan waktu minimum ($v_{max}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeimbangkan ongkos mesin terhadap ongkos penggantian pahat secara matematis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan ongkos mesin terhadap ongkos penggantian pahat secara matematis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pencarian kecepatan potong biaya minimum ($v_{min}$) dan waktu minimum ($v_{max}$).</li><li>Alur verifikasi teknis: Catat tarif mesin per menit ($C_o$), biaya per sisi potong ($C_t$), dan waktu ganti pahat ($t_c$); kemudian Masukkan $T_{min}$ ke persamaan Taylor untuk memperoleh $v_{min}$.</li><li>Langkah penentuan akhir: Masukkan $T_{min}$ ke persamaan Taylor untuk memperoleh $v_{min}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Gilbert, kecepatan potong biaya minimum tercapai pada umur pahat $T_{min} = ((1/n) - 1) (t_c + C_t / C_o)$, sedangkan laju produksi maksimum pada $T_{max} = ((1/n) - 1) t_c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat tarif mesin per menit ($C_o$), biaya per sisi potong ($C_t$), dan waktu ganti pahat ($t_c$); 2. Hitung target umur pahat ekonomis $T_{min}$; 3. Masukkan $T_{min}$ ke persamaan Taylor untuk memperoleh $v_{min}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karbida ($n = 0{,}25$), $t_c = 2\text{ menit}$, biaya insert/sisi $C_t = \text{Rp } 30.000$, tarif mesin $C_o = \text{Rp } 3.000/\text{menit}$. Hitung $T_{min}$ dan $T_{max}$. <em>Kunci singkat:</em> $(1/n - 1) = 3$; $T_{min} = 3(2 + 10) = 36\text{ menit}$; $T_{max} = 3(2) = 6\text{ menit}$. <em>Latihan:</em> Mengapa $v_{min}$ selalu lebih lambat daripada $v_{max}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas model optimasi satu lintasan Gilbert tanpa membahas batas daya spindel.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Persamaan Taylor diperluas ($v_c T^n f^a d^b = C$)</em> dan mendasari keputusan pada <em>Parameter kekasaran permukaan ($R_a, R_z, R_t$) dan cara ukurnya</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menjalankan mesin pada kecepatan maksimum katalog tanpa pernah menghitung lonjakan biaya insert.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Integritas Permukaan, Tegangan Sisa, dan Kekasaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Integritas Permukaan, Tegangan Sisa, dan Kekasaran melalui rangkaian materi: Parameter kekasaran permukaan ($R_a, R_z, R_t$) dan cara ukurnya, Pembentukan white layer dan kerusakan termal pada baja keras, Tegangan sisa tarik versus tekan pada permukaan terpotong, Pembentukan geram tepi (burr) dan strategi minimasinya, Pengaruh kekerasan kerja lapisan bawah permukaan (work-hardened layer).</p>

  <details>
  <summary><h3>A. Parameter kekasaran permukaan ($R_a, R_z, R_t$) dan cara ukurnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan nilai kekasaran rata-rata aritmetik dari tinggi puncak-ke-lembah maksimum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nilai kekasaran rata-rata aritmetik dari tinggi puncak-ke-lembah maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Parameter kekasaran permukaan ($R_a, R_z, R_t$) dan cara ukurnya.</li><li>Alur verifikasi teknis: Gunakan profilometer stylus sepanjang panjang sampling ($L_c$); kemudian Bandingkan nilai terukur terhadap batas gambar teknik.</li><li>Langkah penentuan akhir: Bandingkan nilai terukur terhadap batas gambar teknik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$R_a$ mengukur rata-rata simpangan profil dari garis tengah, sedangkan $R_z$ dan $R_t$ menangkap goresan terdalam yang lebih sensitif terhadap awal retak lelah (fatigue crack).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan profilometer stylus sepanjang panjang sampling ($L_c$); 2. Periksa arah pengukuran tegak lurus terhadap bekas alur pahat; 3. Bandingkan nilai terukur terhadap batas gambar teknik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bubut finishing memakai $f = 0{,}12\text{ mm/put}$ dan $r_\varepsilon = 0{,}4\text{ mm}$. Hitung $R_t \approx f^2/(8r_\varepsilon)$ dan taksiran $R_a \approx R_t/4$. <em>Kunci singkat:</em> $R_t = 0{,}0144 / 3{,}2 = 4{,}5\,\mu\text{m}$; $R_a \approx 1{,}1\,\mu\text{m}$. <em>Latihan:</em> Jika $f$ dinaikkan menjadi $0{,}24\text{ mm/put}$, berapa kali $R_t$ melonjak?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas parameter kekasaran 2D dasar tanpa membahas topografi 3D areal ($S_a$).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pencarian kecepatan potong biaya minimum ($v_{min}$) dan waktu minimum ($v_{max}$)</em>, uraian ini membuka jalan menuju <em>Pembentukan white layer dan kerusakan termal pada baja keras</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur kekasaran sejajar arah alur potong sehingga nilai $R_a$ terbaca jauh lebih halus daripada sebenarnya.</p>

  </details>

  <details>
  <summary><h3>B. Pembentukan white layer dan kerusakan termal pada baja keras</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali lapisan getas hasil pemanasan berlebih dan pendinginan cepat lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali lapisan getas hasil pemanasan berlebih dan pendinginan cepat lokal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembentukan white layer dan kerusakan termal pada baja keras.</li><li>Alur verifikasi teknis: Periksa warna bakar permukaan (biru/cokelat); kemudian Lakukan uji etsa nital mikro jika dicurigai kerusakan termal kritis.</li><li>Langkah penentuan akhir: Lakukan uji etsa nital mikro jika dicurigai kerusakan termal kritis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu lokal sangat tinggi akibat pahat tumpul atau gerinda berlebih membentuk lapisan martensit ulang (white layer) super keras namun rapuh dan penuh tegangan sisa tarik yang menurunkan umur lelah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa warna bakar permukaan (biru/cokelat); 2. Ganti pahat lebih sering dan gunakan pendingin penuh; 3. Lakukan uji etsa nital mikro jika dicurigai kerusakan termal kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa lapisan white layer berbahaya pada poros berbeban dinamis meskipun kekerasannya meningkat? <em>Kunci singkat:</em> Bersifat sangat getas dan biasanya disertai tegangan sisa tarik mikro yang memicu retak lelah dini. <em>Latihan:</em> Sebutkan $1$ cara menekan pembentukan white layer pada hard turning.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kerusakan permukaan termal tanpa membahas prosedur metalografi etsa nital.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Parameter kekasaran permukaan ($R_a, R_z, R_t$) dan cara ukurnya</em> dengan penerapan di <em>Tegangan sisa tarik versus tekan pada permukaan terpotong</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap permukaan mengilap terbakar biru hasil pahat tumpul aman untuk poros roda gigi.</p>

  </details>

  <details>
  <summary><h3>C. Tegangan sisa tarik versus tekan pada permukaan terpotong</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana mekanisme deformasi dan panas mengatur kondisi tegangan sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana mekanisme deformasi dan panas mengatur kondisi tegangan sisa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Tegangan sisa tarik versus tekan pada permukaan terpotong.</li><li>Alur verifikasi teknis: Evaluasi apakah komponen mengalami beban lelah tinggi; kemudian Pertimbangkan proses finishing tekan lanjutan bila spesifikasi kritis.</li><li>Titik kendali utama: sebaliknya deformasi mekanis tekan bersih (seperti pahat tajam atau finishing ringan) serta shot peening menghasilkan tegangan sisa tekan (menguntungkan).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panas berlebih memicu tegangan sisa tarik (merugikan umur lelah); sebaliknya deformasi mekanis tekan bersih (seperti pahat tajam atau finishing ringan) serta shot peening menghasilkan tegangan sisa tekan (menguntungkan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah komponen mengalami beban lelah tinggi; 2. Pastikan pahat selalu tajam dan aliran pendingin stabil; 3. Pertimbangkan proses finishing tekan lanjutan bila spesifikasi kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua proses menghasilkan $R_a$ sama: satu dengan pahat tajam dingin dan satu dengan pahat tumpul panas. Mana yang memiliki umur lelah lebih tinggi? <em>Kunci singkat:</em> Pahat tajam dingin, karena menghindari tegangan sisa tarik dan retak mikro termal. <em>Latihan:</em> Bagaimana tegangan sisa memengaruhi benda berdinding tipis pasca-dilepas dari ragum?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas asal fisika tegangan sisa tanpa membahas pengukuran difraksi sinar-X (XRD).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pembentukan white layer dan kerusakan termal pada baja keras</em> agar siap dipakai pada analisis <em>Pembentukan geram tepi (burr) dan strategi minimasinya</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menilai mutu komponen kritis dari angka $R_a$ tanpa mengecek kondisi keausan pahat.</p>

  </details>

  <details>
  <summary><h3>D. Pembentukan geram tepi (burr) dan strategi minimasinya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengendalikan munculnya tonjolan plastik di tepi keluar pahat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengendalikan munculnya tonjolan plastik di tepi keluar pahat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembentukan geram tepi (burr) dan strategi minimasinya.</li><li>Alur verifikasi teknis: Identifikasi sisi keluar mata pahat pada gambar fitur; kemudian Tambahkan operasi chamfer ringan bila biaya deburring manual tinggi.</li><li>Titik kendali utama: menurunkan $f$ mendekati tepi keluar dan memakai sudut rake tajam memperkecil burr.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Burr keluar terbentuk ketika material tipis di tepi benda terdorong melentur alih-alih terpotong bersih saat pahat keluar; menurunkan $f$ mendekati tepi keluar dan memakai sudut rake tajam memperkecil burr.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sisi keluar mata pahat pada gambar fitur; 2. Atur arah potong frais agar sisi keluar mengarah ke bahan masih utuh; 3. Tambahkan operasi chamfer ringan bila biaya deburring manual tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila biaya deburring manual Rp 2.000/unit pada produksi $10.000\text{ unit/tahun}$, berapa anggaran yang dapat dihemat jika desain dan jalur potong meniadakan burr? <em>Kunci singkat:</em> $\text{Rp } 20\text{ juta/tahun}$. <em>Latihan:</em> Mengapa bahan ulet seperti aluminium lunak menghasilkan burr lebih besar daripada besi cor?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas mekanisme pembentukan burr tanpa menguraikan mesin deburring kimia/elektrolitik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Tegangan sisa tarik versus tekan pada permukaan terpotong</em> utuh, parameter di sini diteruskan ke <em>Pengaruh kekerasan kerja lapisan bawah permukaan (work-hardened layer)</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan mata bor keluar menembus lubang silang tanpa backing atau pecking sehingga muncul burr di dalam saluran oli.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh kekerasan kerja lapisan bawah permukaan (work-hardened layer)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur kedalaman lapisan keras akibat deformasi potong pada paduan ulet.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kedalaman lapisan keras akibat deformasi potong pada paduan ulet.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh kekerasan kerja lapisan bawah permukaan (work-hardened layer).</li><li>Alur verifikasi teknis: Pastikan kedalaman potong finishing minimal lebih besar dari kedalaman lapisan kerja keras sebelumnya; kemudian Hindari lintasan gesek tipis berulang.</li><li>Titik kendali utama: pada baja tahan karat lapisan ini mempersulit pemotongan lintasan berikutnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deformasi plastik di bawah sisi potong meninggalkan lapisan permukaan tipis (biasanya $0{,}02\text{–}0{,}15\text{ mm}$) yang lebih keras dari logam induk; pada baja tahan karat lapisan ini mempersulit pemotongan lintasan berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kedalaman potong finishing minimal lebih besar dari kedalaman lapisan kerja keras sebelumnya; 2. Gunakan pahat tajam untuk menekan zona deformasi; 3. Hindari lintasan gesek tipis berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila kedalaman lapisan kerja keras AISI 304 adalah $0{,}08\text{ mm}$, berapa minimum kedalaman potong $a_p$ lintasan berikutnya agar ujung pahat memotong logam lunak di bawahnya? <em>Kunci singkat:</em> Minimal $a_p > 0{,}08\text{ mm}$ (misal $0{,}15\text{–}0{,}25\text{ mm}$). <em>Latihan:</em> Apa akibatnya jika hanya mengambil $a_p = 0{,}03\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fenomena mikro kekerasan permukaan tanpa menguraikan pengujian nanoindentasi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pembentukan geram tepi (burr) dan strategi minimasinya</em> dan mendasari keputusan pada <em>Getaran paksa versus getaran eksitasi diri (regenerative chatter)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil potongan finishing terlalu tipis ($<0{,}05\text{ mm}$) pada baja tahan karat sehingga pahat cepat aus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Dinamika Pemesinan, Chatter, dan Stability Lobe Diagram</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dinamika Pemesinan, Chatter, dan Stability Lobe Diagram melalui rangkaian materi: Getaran paksa versus getaran eksitasi diri (regenerative chatter), Pembacaan Stability Lobe Diagram (SLD) untuk memilih rpm bebas chatter, Strategi peredaman: pahat pitch tak seragam dan peredam getar internal, Kekakuan sistem mesin-pahat-benda kerja sebagai pegas seri, Penilaian risiko chatter lewat tanda visual dan suara akustik.</p>

  <details>
  <summary><h3>A. Getaran paksa versus getaran eksitasi diri (regenerative chatter)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan getaran akibat ketakseimbangan spindel dari resonansi regeneratif pemotongan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan getaran akibat ketakseimbangan spindel dari resonansi regeneratif pemotongan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Getaran paksa versus getaran eksitasi diri (regenerative chatter).</li><li>Alur verifikasi teknis: Putar spindel tanpa memotong untuk mengecek getaran paksa; kemudian Ubah putaran spindel atau kekakuan pahat bila chatter regeneratif dominan.</li><li>Titik kendali utama: chatter regeneratif terjadi saat pahat memotong permukaan bergelombang sisa lintasan sebelumnya sehingga amplitudo melonjak cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Getaran paksa berasal dari gangguan eksternal seperti rotor tak seimbang atau bantalan rusak; chatter regeneratif terjadi saat pahat memotong permukaan bergelombang sisa lintasan sebelumnya sehingga amplitudo melonjak cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Putar spindel tanpa memotong untuk mengecek getaran paksa; 2. Dengarkan frekuensi bunyi saat chatter muncul; 3. Ubah putaran spindel atau kekakuan pahat bila chatter regeneratif dominan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika getaran sudah terasa kencang saat spindel berputar kosong tanpa menyentuh benda kerja, jenis getaran apakah itu? <em>Kunci singkat:</em> Getaran paksa (misal ketakseimbangan toolholder atau keausan bantalan). <em>Latihan:</em> Mengapa chatter regeneratif makin parah saat lebar potong $a_p$ diperbesar?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membedakan jenis getaran dasar tanpa membahas analisis spektrum FFT rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaruh kekerasan kerja lapisan bawah permukaan (work-hardened layer)</em>, uraian ini membuka jalan menuju <em>Pembacaan Stability Lobe Diagram (SLD) untuk memilih rpm bebas chatter</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecilkan kecepatan sedikit secara acak tanpa memeriksa apakah sedang mendekati frekuensi alami struktur.</p>

  </details>

  <details>
  <summary><h3>B. Pembacaan Stability Lobe Diagram (SLD) untuk memilih rpm bebas chatter</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menemukan kantong kecepatan tinggi yang memungkinkan kedalaman potong lebih besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kantong kecepatan tinggi yang memungkinkan kedalaman potong lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pembacaan Stability Lobe Diagram (SLD) untuk memilih rpm bebas chatter.</li><li>Alur verifikasi teknis: Kenali sumbu vertikal ($a_p$) dan sumbu horizontal ($n$) pada peta SLD; kemudian Pilih putaran di dekat puncak kantong untuk memaksimalkan $MRR$ tanpa getaran.</li><li>Titik kendali utama: puncak kantong stabil (sweet spot) muncul ketika frekuensi masuk gigi selaras tepat dengan frekuensi alami sistem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SLD memplot batas kedalaman potong kritis ($a_{p,lim}$) terhadap putaran spindel ($n$); puncak kantong stabil (sweet spot) muncul ketika frekuensi masuk gigi selaras tepat dengan frekuensi alami sistem.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali sumbu vertikal ($a_p$) dan sumbu horizontal ($n$) pada peta SLD; 2. Cari zona di bawah kurva stabilitas (putih/hijau); 3. Pilih putaran di dekat puncak kantong untuk memaksimalkan $MRR$ tanpa getaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di luar kantong stabil, batas $a_p$ hanya $1{,}0\text{ mm}$, sedangkan di puncak kantong $n = 12.000\text{ rpm}$ batasnya melonjak ke $4{,}0\text{ mm}$. Berapa kali peningkatan $MRR$ kasar yang bisa dicapai? <em>Kunci singkat:</em> $4$ kali lipat lebih cepat (dengan asumsi daya spindel mencukupi). <em>Latihan:</em> Apa risiko jika rpm meleset jauh dari puncak kantong tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan pembacaan diagram SLD tanpa menurunkan fungsi alih dinamika Altintas.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Getaran paksa versus getaran eksitasi diri (regenerative chatter)</em> dengan penerapan di <em>Strategi peredaman: pahat pitch tak seragam dan peredam getar internal</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menurunkan rpm saat terjadi chatter padahal kadang menaikkannya sedikit justru masuk ke kantong stabil.</p>

  </details>

  <details>
  <summary><h3>C. Strategi peredaman: pahat pitch tak seragam dan peredam getar internal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami cara desain perkakas modern mematahkan siklus resonansi chatter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara desain perkakas modern mematahkan siklus resonansi chatter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Strategi peredaman: pahat pitch tak seragam dan peredam getar internal.</li><li>Alur verifikasi teknis: Gunakan end mill variable helix untuk kantong dalam rawan getar; kemudian Jaga panjang julur pahat sependek mungkin.</li><li>Titik kendali utama: boring bar karbida/peredam dalam meningkatkan rasio $L/D$ aman.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>End mill dengan jarak antar-gigi tak seragam (variable pitch/variable helix) mengacak selang waktu benturan gigi sehingga gelombang sisa tidak saling menguatkan; boring bar karbida/peredam dalam meningkatkan rasio $L/D$ aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan end mill variable helix untuk kantong dalam rawan getar; 2. Pilih boring bar berbahan karbida padat untuk rasio $L/D$ hingga $6\text{–}8$; 3. Jaga panjang julur pahat sependek mungkin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baja memiliki modulus Young $E \approx 210\text{ GPa}$, sedangkan karbida tungsten $E \approx 600\text{ GPa}$. Berapa kali lebih kaku boring bar karbida dibanding baja pada dimensi sama? <em>Kunci singkat:</em> $600 / 210 \approx 2{,}86$ kali lebih kaku. <em>Latihan:</em> Berapa pengurangan lendutan ujung bar pada gaya radial sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas solusi perkakas peredam chatter tanpa membahas simulasi damper tuned mass.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pembacaan Stability Lobe Diagram (SLD) untuk memilih rpm bebas chatter</em> agar siap dipakai pada analisis <em>Kekakuan sistem mesin-pahat-benda kerja sebagai pegas seri</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai boring bar baja ramping $L/D = 7$ lalu menyalahkan kualitas insert saat hasil bergetar kasar.</p>

  </details>

  <details>
  <summary><h3>D. Kekakuan sistem mesin-pahat-benda kerja sebagai pegas seri</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kekakuan ekivalen dari tiga elemen pembentuk loop gaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kekakuan ekivalen dari tiga elemen pembentuk loop gaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kekakuan sistem mesin-pahat-benda kerja sebagai pegas seri.</li><li>Alur verifikasi teknis: Taksir kekakuan relatif ketiga elemen sistem; kemudian Hindari membuang biaya memperkuat elemen yang sudah paling kaku.</li><li>Titik kendali utama: elemen yang paling lentur selalu mendominasi total lendutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemotongan, benda kerja, pahat, dan spindel bekerja bagaikan pegas yang terpasang seri ($1/k_{eq} = 1/k_w + 1/k_t + 1/k_m$); elemen yang paling lentur selalu mendominasi total lendutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taksir kekakuan relatif ketiga elemen sistem; 2. Perkuat elemen yang paling lemah terlebih dulu (misal tambah tailstock pada poros ramping); 3. Hindari membuang biaya memperkuat elemen yang sudah paling kaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui $k_w = 10\text{ kN/mm}$, $k_t = 20\text{ kN/mm}$, dan $k_m = 50\text{ kN/mm}$. Hitung kekakuan ekivalen sistem. <em>Kunci singkat:</em> $1/k_{eq} = 0{,}10 + 0{,}05 + 0{,}02 = 0{,}17 \Rightarrow k_{eq} \approx 5{,}88\text{ kN/mm}$. <em>Latihan:</em> Jika $k_m$ digandakan ke $100\text{ kN/mm}$, berapa besar kenaikan $k_{eq}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas model kekakuan seri statis tanpa membahas kekakuan bantalan hidrostatik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Strategi peredaman: pahat pitch tak seragam dan peredam getar internal</em> utuh, parameter di sini diteruskan ke <em>Penilaian risiko chatter lewat tanda visual dan suara akustik</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti ragum berat mahal ketika penyebab utama lendutan sebenarnya adalah end mill sangat panjang.</p>

  </details>

  <details>
  <summary><h3>E. Penilaian risiko chatter lewat tanda visual dan suara akustik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali gejala awal resonansi sebelum permukaan rusak parah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala awal resonansi sebelum permukaan rusak parah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penilaian risiko chatter lewat tanda visual dan suara akustik.</li><li>Alur verifikasi teknis: Perhatikan suara pemotongan pada setiap peningkatan parameter; kemudian Hentikan atau sesuaikan parameter segera bila muncul nada tinggi konstan.</li><li>Titik kendali utama: jarak antar-garis terhubung dengan kecepatan permukaan dan frekuensi getar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola garis sisik periodik teratur di sepanjang permukaan potong dan suara melengking tajam menandakan chatter aktif; jarak antar-garis terhubung dengan kecepatan permukaan dan frekuensi getar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perhatikan suara pemotongan pada setiap peningkatan parameter; 2. Inspeksi permukaan benda dengan cahaya miring; 3. Hentikan atau sesuaikan parameter segera bila muncul nada tinggi konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika permukaan benda memiliki gelombang tiap jarak $s = 1{,}0\text{ mm}$ pada kecepatan potong $v_c = 120\text{ m/menit}$ ($2.000\text{ mm/s}$), berapa perkiraan frekuensi getar ($f = v_c / s$)? <em>Kunci singkat:</em> $2.000 / 1{,}0 = 2.000\text{ Hz}$. <em>Latihan:</em> Berapa frekuensi bila jarak gelombang terukur $2{,}0\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas identifikasi lapangan chatter tanpa membahas perancangan sensor akselerometer piezo.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kekakuan sistem mesin-pahat-benda kerja sebagai pegas seri</em> dan mendasari keputusan pada <em>Fungsi ganda pendinginan versus pelumasan pada kecepatan berbeda</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suara lengking kecil pada awal roughing yang akhirnya mematahkan sisi potong insert.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Cairan Pemotongan, Pelumasan Antarmuka, dan MQL</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Cairan Pemotongan, Pelumasan Antarmuka, dan MQL melalui rangkaian materi: Fungsi ganda pendinginan versus pelumasan pada kecepatan berbeda, Minimum Quantity Lubrication (MQL) dan efektivitas pemotongan hijau, Pendinginan tekanan tinggi (HPC) untuk pematahan serpih titanium dan Inconel, Evaluasi pemotongan kering (dry machining) dan syarat perkakasnya, Pengendalian kabut oli dan keselamatan kesehatan udara bengkel.</p>

  <details>
  <summary><h3>A. Fungsi ganda pendinginan versus pelumasan pada kecepatan berbeda</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih sifat fluida potong dominan sesuai rentang kecepatan pemotongan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sifat fluida potong dominan sesuai rentang kecepatan pemotongan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Fungsi ganda pendinginan versus pelumasan pada kecepatan berbeda.</li><li>Alur verifikasi teknis: Identifikasi rentang $v_c$ dan sifat tertutup operasi; kemudian Pilih emulsi/semi-sintetis untuk kecepatan tinggi.</li><li>Titik kendali utama: pada kecepatan tinggi, waktu kontak sangat singkat sehingga kapasitas pendinginan air emulsi lebih dominan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kecepatan rendah (ulir, broaching, reaming), penetrasi pelumas ke antarmuka sangat efektif sehingga butuh oli aditif EP tinggi; pada kecepatan tinggi, waktu kontak sangat singkat sehingga kapasitas pendinginan air emulsi lebih dominan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi rentang $v_c$ dan sifat tertutup operasi; 2. Pilih oli potong murni (neat oil) untuk kecepatan rendah bertekanan tinggi; 3. Pilih emulsi/semi-sintetis untuk kecepatan tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operasi pembuatan ulir dalam (tapping) lambat menghadapi masalah torsi tinggi dan lengket. Jenis fluida mana lebih tepat: air murni atau oli EP kental? <em>Kunci singkat:</em> Oli potong beraditif EP tinggi untuk menekan gesekan batas. <em>Latihan:</em> Mengapa emulsi encer lebih unggul pada pembubutan baja berkecepatan tinggi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fungsi fisik cairan potong tanpa membahas kimia formulasi surfaktan.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penilaian risiko chatter lewat tanda visual dan suara akustik</em>, uraian ini membuka jalan menuju <em>Minimum Quantity Lubrication (MQL) dan efektivitas pemotongan hijau</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai oli potong murni kental pada kecepatan sangat tinggi sehingga asap tebal mengepul di bengkel.</p>

  </details>

  <details>
  <summary><h3>B. Minimum Quantity Lubrication (MQL) dan efektivitas pemotongan hijau</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami prinsip pengkabutan mikro oli biodegradable langsung ke ujung pahat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prinsip pengkabutan mikro oli biodegradable langsung ke ujung pahat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Minimum Quantity Lubrication (MQL) dan efektivitas pemotongan hijau.</li><li>Alur verifikasi teknis: Pastikan nozzle MQL mengarah akurat $<20\text{ mm}$ dari ujung pahat; kemudian Cocokkan aplikasi terbaik seperti aluminium, baja lunak, dan frais.</li><li>Langkah penentuan akhir: Cocokkan aplikasi terbaik seperti aluminium, baja lunak, dan frais.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MQL menyemprotkan hanya puluhan mililiter oli nabati/ester per jam dalam kabut udara bertekanan tepat ke zona potong, memangkas limbah coolant hingga $>95\%$ dan menjaga serpihan tetap kering mudah didaur ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan nozzle MQL mengarah akurat $<20\text{ mm}$ dari ujung pahat; 2. Gunakan oli ester sintetis aman pernapasan; 3. Cocokkan aplikasi terbaik seperti aluminium, baja lunak, dan frais.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lini konvensional membuang $100\text{ L/bulan}$ coolant limbah, sedangkan MQL hanya mengkonsumsi $2\text{ L/bulan}$ oli habis pakai tanpa limbah cair. Berapa persen pengurangan volume cairan? <em>Kunci singkat:</em> $(100 - 2)/100 = 98\%$. <em>Latihan:</em> Sebutkan $1$ operasi yang kurang cocok memakai MQL murni (butuh pendinginan banjir).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip aplikasi MQL tanpa membahas perancangan sistem pipa aerosol sentral.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Fungsi ganda pendinginan versus pelumasan pada kecepatan berbeda</em> dengan penerapan di <em>Pendinginan tekanan tinggi (HPC) untuk pematahan serpih titanium dan Inconel</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai oli mineral sembarang pada sistem MQL sehingga menimbulkan kabut beracun di ruang kerja.</p>

  </details>

  <details>
  <summary><h3>C. Pendinginan tekanan tinggi (HPC) untuk pematahan serpih titanium dan Inconel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai manfaat semprotan terarah $70\text{–}150\text{ bar}$ dalam menembus zona gesek.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai manfaat semprotan terarah $70\text{–}150\text{ bar}$ dalam menembus zona gesek.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pendinginan tekanan tinggi (HPC) untuk pematahan serpih titanium dan Inconel.</li><li>Alur verifikasi teknis: Gunakan toolholder khusus dengan saluran coolant internal terarah; kemudian Pasang enclosure rapat agar semprotan tak keluar mesin.</li><li>Langkah penentuan akhir: Pasang enclosure rapat agar semprotan tak keluar mesin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jet cairan bertekanan tinggi diarahkan tepat di antara serpih dan muka rake untuk mengangkat serta mematahkan serpih panas, menurunkan suhu antarmuka dan melipatgandakan umur pahat pada paduan ruang angkasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan toolholder khusus dengan saluran coolant internal terarah; 2. Saring coolant halus (misal $5\,\mu\text{m}$) agar nozzle tidak mampet; 3. Pasang enclosure rapat agar semprotan tak keluar mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peningkatan ke HPC memperpanjang umur pahat titanium dari $15\text{ menit}$ menjadi $45\text{ menit}$, berapa persen penurunan frekuensi ganti pahat? <em>Kunci singkat:</em> Turun dari $4$ kali/jam menjadi $1{,}33$ kali/jam (pengurangan $66{,}7\%$). <em>Latihan:</em> Mengapa filter halus wajib ada pada sistem HPC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas manfaat mekanis HPC tanpa membahas perancangan pompa piston tekanan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Minimum Quantity Lubrication (MQL) dan efektivitas pemotongan hijau</em> agar siap dipakai pada analisis <em>Evaluasi pemotongan kering (dry machining) dan syarat perkakasnya</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengarahkan jet tekanan tinggi dari arah acak mengenai punggung serpih sehingga tak mencapai zona panas.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi pemotongan kering (dry machining) dan syarat perkakasnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan kapan pemesinan tanpa cairan sama sekali paling bersih dan ekonomis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan pemesinan tanpa cairan sama sekali paling bersih dan ekonomis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Evaluasi pemotongan kering (dry machining) dan syarat perkakasnya.</li><li>Alur verifikasi teknis: Verifikasi ketahanan panas lapisan pahat terhadap suhu kering; kemudian Jaga kekakuan mesin karena beban panas sedikit lebih tinggi.</li><li>Titik kendali utama: paling berhasil pada besi cor kelabu serta baja yang dipotong memakai karbida berlapis AlTiN, keramik, atau CBN.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan kering meniadakan biaya beli, perawatan, dan limbah cairan; paling berhasil pada besi cor kelabu serta baja yang dipotong memakai karbida berlapis AlTiN, keramik, atau CBN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi ketahanan panas lapisan pahat terhadap suhu kering; 2. Pastikan udara tekan mampu membuang serpih keluar dari rongga; 3. Jaga kekakuan mesin karena beban panas sedikit lebih tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya pengelolaan coolant mencapai $15\%$ dari total biaya komponen di lini tertentu. Bila biaya total per part Rp 40.000, berapa potensi penghematan jika beralih ke dry machining yang aman? <em>Kunci singkat:</em> $0{,}15 \times 40.000 = \text{Rp } 6.000/\text{unit}$. <em>Latihan:</em> Mengapa aluminium murni sulit dipotong kering tanpa lapisan khusus?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kelayakan dry machining tanpa membahas pengujian ketahanan korosi mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pendinginan tekanan tinggi (HPC) untuk pematahan serpih titanium dan Inconel</em> utuh, parameter di sini diteruskan ke <em>Pengendalian kabut oli dan keselamatan kesehatan udara bengkel</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan coolant pada pengeboran lubang dalam baja ulet sehingga mata bor cepat terbakar dan macet.</p>

  </details>

  <details>
  <summary><h3>E. Pengendalian kabut oli dan keselamatan kesehatan udara bengkel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga kualitas udara area pemesinan berkecepatan tinggi tetap aman bagi paru-paru.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga kualitas udara area pemesinan berkecepatan tinggi tetap aman bagi paru-paru.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengendalian kabut oli dan keselamatan kesehatan udara bengkel.</li><li>Alur verifikasi teknis: Tutup pintu enclosure mesin selama pendingin menyala; kemudian Tunggu beberapa detik sebelum membuka pintu pasca-potong.</li><li>Titik kendali utama: pemasangan mist collector terpusat atau lokal menjaga udara tetap bersih.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Putaran spindel tinggi memecah coolant menjadi kabut aerosol halus (mist) yang berbahaya bila terhirup terus-menerus; pemasangan mist collector terpusat atau lokal menjaga udara tetap bersih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tutup pintu enclosure mesin selama pendingin menyala; 2. Pasang unit pengumpul kabut berfilter HEPA sesuai volume ruang mesin; 3. Tunggu beberapa detik sebelum membuka pintu pasca-potong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batas konsentrasi kabut oli ruang kerja yang sehat dijaga $<0{,}5\text{ mg/m}^3$. Jika ruang awal mengandung $2{,}0\text{ mg/m}^3$, berapa persen efisiensi penyaringan minimum yang dibutuhkan? <em>Kunci singkat:</em> $(2{,}0 - 0{,}5) / 2{,}0 = 75\%$ (filter HEPA umumnya $>99\%$). <em>Latihan:</em> Apa risiko kesehatan jangka panjang jika kabut coolant dibiarkan memenuhi ruang tertutup?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengendalian kabut udara bengkel tanpa membahas audit K3 kimia resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Evaluasi pemotongan kering (dry machining) dan syarat perkakasnya</em> dan mendasari keputusan pada <em>Hierarki material pahat: HSS, karbida semen, keramik, CBN, dan PCD</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka pintu pengaman mesin sambil menyemprotkan coolant tekanan tinggi selama pemotongan berlangsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Material Pahat dan Pelapisan Permukaan (Tool Coatings)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Material Pahat dan Pelapisan Permukaan (Tool Coatings) melalui rangkaian materi: Hierarki material pahat: HSS, karbida semen, keramik, CBN, dan PCD, Substrat karbida semen (WC-Co) dan pengaruh ukuran butir, Pelapisan CVD versus PVD: tebal, suhu proses, dan ketajaman sisi, Peran lapisan TiN, TiCN, TiAlN, dan DLC dalam mengurangi gesekan, Penilaian keausan terukur untuk optimasi pemilihan grade pahat.</p>

  <details>
  <summary><h3>A. Hierarki material pahat: HSS, karbida semen, keramik, CBN, dan PCD</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menempatkan tiap kelas material pahat pada peta trade-off kekerasan versus ketangguhan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan tiap kelas material pahat pada peta trade-off kekerasan versus ketangguhan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Hierarki material pahat: HSS, karbida semen, keramik, CBN, dan PCD.</li><li>Alur verifikasi teknis: Evaluasi kekerasan benda kerja dan sifat beban (benturan vs kontinu); kemudian Pastikan kompatibilitas kimia (hindari PCD pada besi/baja karena difusi karbon).</li><li>Titik kendali utama: karbida semen menyeimbangkan keduanya untuk $80\%$ pekerjaan industri.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HSS paling tangguh namun paling lunak; karbida semen menyeimbangkan keduanya untuk $80\%$ pekerjaan industri; keramik dan CBN unggul pada baja keras/suhu tinggi; PCD (intan sintetis) terbaik untuk aluminium silikon abrasif tetapi dilarang untuk baja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi kekerasan benda kerja dan sifat beban (benturan vs kontinu); 2. Cocokkan kecepatan potong target; 3. Pastikan kompatibilitas kimia (hindari PCD pada besi/baja karena difusi karbon).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa PCD (intan sintetis) sangat cepat hancur bila dipakai membubut baja karbon meskipun intan adalah material terkeras? <em>Kunci singkat:</em> Pada suhu tinggi, karbon dalam intan mudah larut/berdifusi secara kimia ke dalam besi (reaksi afinitas kimia). <em>Latihan:</em> Material superkeras apa pengganti PCD yang cocok untuk baja keras $>55\text{ HRC}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan seleksi material pahat tanpa menguraikan proses sintering tekanan tinggi PCD.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengendalian kabut oli dan keselamatan kesehatan udara bengkel</em>, uraian ini membuka jalan menuju <em>Substrat karbida semen (WC-Co) dan pengaruh ukuran butir</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih keramik getas pada pekerjaan pembubutan terputus bergetar sehingga insert pecah seketika.</p>

  </details>

  <details>
  <summary><h3>B. Substrat karbida semen (WC-Co) dan pengaruh ukuran butir</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana kadar kobalt dan kehalusan butir mengatur ketangguhan insert.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana kadar kobalt dan kehalusan butir mengatur ketangguhan insert.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Substrat karbida semen (WC-Co) dan pengaruh ukuran butir.</li><li>Alur verifikasi teknis: Pilih kadar Co rendah ($6\%$) untuk finishing cepat kontinu; kemudian Cek rekomendasi kelas ISO (P01 sangat keras hingga P40 sangat tangguh).</li><li>Titik kendali utama: kadar Co lebih tinggi meningkatkan ketangguhan terhadap benturan, sementara butir sub-mikron menaikkan ketahanan aus dan kekuatan sisi potong.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karbida terdiri dari butiran keras tungsten karbida (WC) yang direkatkan kobalt (Co) ulet; kadar Co lebih tinggi meningkatkan ketangguhan terhadap benturan, sementara butir sub-mikron menaikkan ketahanan aus dan kekuatan sisi potong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih kadar Co rendah ($6\%$) untuk finishing cepat kontinu; 2. Pilih kadar Co tinggi ($10\text{–}12\%$) untuk roughing berat atau beban kejut; 3. Cek rekomendasi kelas ISO (P01 sangat keras hingga P40 sangat tangguh).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan dua insert: Grade A ($6\%$ Co) dan Grade B ($10\%$ Co). Mana lebih aman dipakai pada pemotongan kasar alur pasak berbenturan? <em>Kunci singkat:</em> Grade B ($10\%$ Co), karena lebih tangguh menyerap impak. <em>Latihan:</em> Kapan Grade A lebih unggul?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dasar komposisi karbida semen tanpa membahas diagram terner W-C-Co.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Hierarki material pahat: HSS, karbida semen, keramik, CBN, dan PCD</em> dengan penerapan di <em>Pelapisan CVD versus PVD: tebal, suhu proses, dan ketajaman sisi</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua insert karbida memiliki ketangguhan sama tanpa membaca kode aplikasi ISO P10 vs P35.</p>

  </details>

  <details>
  <summary><h3>C. Pelapisan CVD versus PVD: tebal, suhu proses, dan ketajaman sisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih metode pelapisan tipis yang sesuai untuk roughing berat maupun finishing tajam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode pelapisan tipis yang sesuai untuk roughing berat maupun finishing tajam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pelapisan CVD versus PVD: tebal, suhu proses, dan ketajaman sisi.</li><li>Alur verifikasi teknis: Pilih CVD berlapis $\text{Al}_2\text{O}_3$ untuk kecepatan tinggi kontinu pada baja dan besi cor; kemudian Pertimbangkan warna lapisan sebagai indikator awal keausan.</li><li>Titik kendali utama: PVD menghasilkan lapisan tipis ($2\text{–}4\,\mu\text{m}$) bersuhu rendah yang menjaga ketajaman sisi (ideal untuk frais dan stainless).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CVD menghasilkan lapisan tebal ($5\text{–}15\,\mu\text{m}$) sangat tahan aus termal (ideal untuk roughing bubut baja) tetapi sedikit menumpulkan tepi; PVD menghasilkan lapisan tipis ($2\text{–}4\,\mu\text{m}$) bersuhu rendah yang menjaga ketajaman sisi (ideal untuk frais dan stainless).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih CVD berlapis $\text{Al}_2\text{O}_3$ untuk kecepatan tinggi kontinu pada baja dan besi cor; 2. Pilih PVD (TiAlN/AlTiN) untuk ketajaman tepi, frais, dan ulir; 3. Pertimbangkan warna lapisan sebagai indikator awal keausan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa lapisan PVD lebih disukai untuk end mill pemotong baja tahan karat dibanding CVD? <em>Kunci singkat:</em> Lapisan PVD lebih tipis sehingga menjaga tepi potong tetap sangat tajam dan tahan beban kejut lentur tanpa retak tarik awal. <em>Latihan:</em> Mengapa lapisan $\text{Al}_2\text{O}_3$ pada CVD unggul sebagai penghalang panas?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan fungsional pelapisan tanpa membahas fisika plasma sputtering.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Substrat karbida semen (WC-Co) dan pengaruh ukuran butir</em> agar siap dipakai pada analisis <em>Peran lapisan TiN, TiCN, TiAlN, dan DLC dalam mengurangi gesekan</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih lapisan TiN atau AlTiN kasar untuk finishing aluminium lengket.</p>

  </details>

  <details>
  <summary><h3>D. Peran lapisan TiN, TiCN, TiAlN, dan DLC dalam mengurangi gesekan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencocokkan komposisi kimia lapisan terhadap jenis logam benda kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan komposisi kimia lapisan terhadap jenis logam benda kerja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peran lapisan TiN, TiCN, TiAlN, dan DLC dalam mengurangi gesekan.</li><li>Alur verifikasi teknis: Cocokkan jenis material (baja, stainless, Al, besi cor) dengan afinitas kimia lapisan; kemudian Evaluasi kenaikan umur pahat dibanding selisih harga insert.</li><li>Titik kendali utama: TiCN (abu-abu kebiruan) tahan abrasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TiN (emas) memberi tahan aus umum dan penanda keausan; TiCN (abu-abu kebiruan) tahan abrasi; TiAlN/AlTiN (ungu/hitam) membentuk lapisan pelindung oksida aluminium pada suhu tinggi; DLC sangat licin untuk aluminium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan jenis material (baja, stainless, Al, besi cor) dengan afinitas kimia lapisan; 2. Pertimbangkan pemotongan kering bila memakai TiAlN; 3. Evaluasi kenaikan umur pahat dibanding selisih harga insert.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Insert berlapis seharga Rp 120.000 bertahan $60\text{ menit}$, sedangkan insert tak berlapis seharga Rp 80.000 hanya bertahan $20\text{ menit}$. Mana yang lebih murah per jam potong? <em>Kunci singkat:</em> Berlapis Rp 120.000/jam; tak berlapis Rp 240.000/jam ($50\%$ lebih hemat memakai berlapis!). <em>Latihan:</em> Berapa penghematan untuk $100$ jam pemotongan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada seleksi praktis lapisan tanpa membahas karakterisasi XRD.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pelapisan CVD versus PVD: tebal, suhu proses, dan ketajaman sisi</em> utuh, parameter di sini diteruskan ke <em>Penilaian keausan terukur untuk optimasi pemilihan grade pahat</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih insert termurah per keping tanpa menghitung biaya per jam pemotongan aktual.</p>

  </details>

  <details>
  <summary><h3>E. Penilaian keausan terukur untuk optimasi pemilihan grade pahat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjalankan uji banding terstruktur dua grade pahat di mesin produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji banding terstruktur dua grade pahat di mesin produksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penilaian keausan terukur untuk optimasi pemilihan grade pahat.</li><li>Alur verifikasi teknis: Tetapkan batas kriteria ganti (misal $VB = 0{,}3\text{ mm}$ atau kekasaran batas); kemudian Hitung biaya total per komponen termasuk waktu ganti alat.</li><li>Langkah penentuan akhir: Hitung biaya total per komponen termasuk waktu ganti alat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan dua insert pada kondisi sama ($v_c, f, a_p$, benda kerja dari lot sama), catat jumlah komponen per sisi potong dan modus gagalnya sebelum menetapkan standar baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas kriteria ganti (misal $VB = 0{,}3\text{ mm}$ atau kekasaran batas); 2. Uji minimal $3$ sisi potong per grade untuk menekan bias acak; 3. Hitung biaya total per komponen termasuk waktu ganti alat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Grade X menghasilkan $20$ part/sisi (harga Rp 100.000/sisi); Grade Y menghasilkan $35$ part/sisi (harga Rp 140.000/sisi). Hitung biaya pahat per part masing-masing. <em>Kunci singkat:</em> Grade X $= \text{Rp } 5.000/\text{part}$; Grade Y $= \text{Rp } 4.000/\text{part}$ (hemat Rp 1.000/part). <em>Latihan:</em> Berapa penghematan jika volume produksi $10.000$ part?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas uji banding praktis di produksi tanpa membahas pengujian statistik ANOVA.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Peran lapisan TiN, TiCN, TiAlN, dan DLC dalam mengurangi gesekan</em> dan mendasari keputusan pada <em>Indeks mampu mesin (machinability rating) terhadap baja standar AISI 1212</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah grade pahat sekaligus mengubah kecepatan potong sehingga sumber peningkatan umur tak bisa dipisahkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Mampu Mesin (Machinability) Berbagai Kelompok Material</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Mampu Mesin (Machinability) Berbagai Kelompok Material melalui rangkaian materi: Indeks mampu mesin (machinability rating) terhadap baja standar AISI 1212, Pemesinan paduan titanium (Ti-6Al-4V) dan superalloy berbasis nikel, Hard turning baja dikeraskan ($45\text{–}65\text{ HRC}$) sebagai alternatif gerinda, Pemesinan material komposit (CFRP) dan pencegahan delaminasi, Pengaruh perlakuan panas awal dan struktur butir terhadap kemudahan potong.</p>

  <details>
  <summary><h3>A. Indeks mampu mesin (machinability rating) terhadap baja standar AISI 1212</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami arti angka persentase mampu mesin untuk perbandingan awal antar-logam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami arti angka persentase mampu mesin untuk perbandingan awal antar-logam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Indeks mampu mesin (machinability rating) terhadap baja standar AISI 1212.</li><li>Alur verifikasi teknis: Cari rating mampu mesin material target sebagai acuan awal; kemudian Sesuaikan ekspektasi $v_c$ dan biaya produksi.</li><li>Titik kendali utama: nilai di atas $100\%$ (seperti aluminium atau kuningan) lebih mudah dipotong, sedangkan di bawah $100\%$ (stainless, titanium) lebih sulit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala mampu mesin klasik menetapkan baja mudah potong AISI 1212 sebagai $100\%$; nilai di atas $100\%$ (seperti aluminium atau kuningan) lebih mudah dipotong, sedangkan di bawah $100\%$ (stainless, titanium) lebih sulit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari rating mampu mesin material target sebagai acuan awal; 2. Gunakan material beraditif belerang/timbal (free-machining) bila desain mengizinkan; 3. Sesuaikan ekspektasi $v_c$ dan biaya produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika AISI 1212 ($100\%$) dapat dibubut pada $v_c = 150\text{ m/menit}$, perkirakan kecepatan awal untuk baja dengan rating $60\%$ secara proporsional kasar. <em>Kunci singkat:</em> Sekitar $0{,}60 \times 150 = 90\text{ m/menit}$ (tetap wajib divalidasi katalog pahat). <em>Latihan:</em> Mengapa baja free-machining mengandung inklusi MnS (mangan sulfida)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep rating relatif tanpa membahas pengujian standar ASTM E618.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penilaian keausan terukur untuk optimasi pemilihan grade pahat</em>, uraian ini membuka jalan menuju <em>Pemesinan paduan titanium (Ti-6Al-4V) dan superalloy berbasis nikel</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai mampu mesin satu angka mutlak berlaku identik untuk seluruh jenis operasi (bubut vs bor vs gerinda).</p>

  </details>

  <details>
  <summary><h3>B. Pemesinan paduan titanium (Ti-6Al-4V) dan superalloy berbasis nikel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami tantangan panas ekstrem, konduktivitas rendah, dan reaktivitas kimia.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami tantangan panas ekstrem, konduktivitas rendah, dan reaktivitas kimia.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemesinan paduan titanium (Ti-6Al-4V) dan superalloy berbasis nikel.</li><li>Alur verifikasi teknis: Gunakan kecepatan potong rendah ($v_c \approx 30\text{–}60\text{ m/menit}$ untuk karbida) dengan pendingin tekanan tinggi; kemudian Hindari berhenti memotong agar tak terjadi pengerasan kerja.</li><li>Langkah penentuan akhir: Hindari berhenti memotong agar tak terjadi pengerasan kerja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titanium dan Inconel memiliki kekuatan tinggi di suhu panas dan konduktivitas termal sangat rendah ($\sim 7\text{ W/m}\cdot\text{K}$ pada Ti vs $50$ pada baja), sehingga panas menumpuk tajam tepat di sisi potong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kecepatan potong rendah ($v_c \approx 30\text{–}60\text{ m/menit}$ untuk karbida) dengan pendingin tekanan tinggi; 2. Pastikan kekakuan sistem tinggi untuk meredam getaran; 3. Hindari berhenti memotong agar tak terjadi pengerasan kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan konduktivitas termal: baja $\sim 50\text{ W/m}\cdot\text{K}$, aluminium $\sim 170\text{ W/m}\cdot\text{K}$, titanium $\sim 7\text{ W/m}\cdot\text{K}$. Berapa kali lebih buruk penghantaran panas titanium dibanding baja? <em>Kunci singkat:</em> Sekitar $50 / 7 \approx 7{,}1$ kali lebih buruk. <em>Latihan:</em> Apa akibatnya pada distribusi suhu ujung pahat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada mekanisme tantangan pemotongan titanium tanpa membahas spesifikasi dirgantara.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Indeks mampu mesin (machinability rating) terhadap baja standar AISI 1212</em> dengan penerapan di <em>Hard turning baja dikeraskan ($45\text{–}65\text{ HRC}$) sebagai alternatif gerinda</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong titanium dengan kecepatan potong baja karbon sehingga ujung insert terbakar dan benda bereaksi oksidasi.</p>

  </details>

  <details>
  <summary><h3>C. Hard turning baja dikeraskan ($45\text{–}65\text{ HRC}$) sebagai alternatif gerinda</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi kondisi kapan pembubutan keras memakai CBN dapat menggantikan gerinda silinder.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kondisi kapan pembubutan keras memakai CBN dapat menggantikan gerinda silinder.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Hard turning baja dikeraskan ($45\text{–}65\text{ HRC}$) sebagai alternatif gerinda.</li><li>Alur verifikasi teknis: Pastikan kekerasan benda $>45\text{ HRC}$ agar fase panas lunak di zona geser stabil; kemudian Pantau ketat keausan flank untuk mencegah white layer.</li><li>Langkah penentuan akhir: Pantau ketat keausan flank untuk mencegah white layer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mesin CNC sangat kaku dan insert CBN/keramik, baja keras dapat dibubut menghasilkan $R_a \approx 0{,}2\text{–}0{,}6\,\mu\text{m}$ tanpa cairan pendingin, memangkas waktu setup dan biaya dibanding gerinda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kekerasan benda $>45\text{ HRC}$ agar fase panas lunak di zona geser stabil; 2. Gunakan insert CBN ber-chamfer kuat dengan $a_p$ kecil ($0{,}1\text{–}0{,}3\text{ mm}$); 3. Pantau ketat keausan flank untuk mencegah white layer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hard turning memangkas waktu proses satu poros dari $12\text{ menit}$ (gerinda) menjadi $4\text{ menit}$. Berapa persen kenaikan produktivitas per jam? <em>Kunci singkat:</em> Output naik dari $5$ ke $15$ pcs/jam (naik $200\%$). <em>Latihan:</em> Kapan penggerindaan tetap tak tergantikan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kelayakan fisika hard turning tanpa membahas perancangan spindel bantalan udara.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pemesinan paduan titanium (Ti-6Al-4V) dan superalloy berbasis nikel</em> agar siap dipakai pada analisis <em>Pemesinan material komposit (CFRP) dan pencegahan delaminasi</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba hard turning pada mesin bubut manual longgar sehingga insert CBN mahal langsung sompal pecah.</p>

  </details>

  <details>
  <summary><h3>D. Pemesinan material komposit (CFRP) dan pencegahan delaminasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami perbedaan mendasar pemotongan serat rapuh abrasif dibanding logam ulet.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami perbedaan mendasar pemotongan serat rapuh abrasif dibanding logam ulet.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemesinan material komposit (CFRP) dan pencegahan delaminasi.</li><li>Alur verifikasi teknis: Gunakan sudut rake tajam dan kecepatan tinggi dengan pemakanan terkendali; kemudian Pasang penyedot debu karbon konduktif untuk keselamatan.</li><li>Titik kendali utama: serat karbon sangat abrasif sehingga membutuhkan pahat berlapis intan (PCD/diamond-coated) super tajam dan gaya dorong aksial sangat rendah agar lapisan tak terkelupas (delaminasi).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CFRP tidak mengalir plastis melainkan patah getas; serat karbon sangat abrasif sehingga membutuhkan pahat berlapis intan (PCD/diamond-coated) super tajam dan gaya dorong aksial sangat rendah agar lapisan tak terkelupas (delaminasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan sudut rake tajam dan kecepatan tinggi dengan pemakanan terkendali; 2. Beri pelat penyangga (backing plate) saat mengebor tembus; 3. Pasang penyedot debu karbon konduktif untuk keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa serat karbon pada CFRP sangat berbahaya jika debu halus masuk ke panel listrik mesin CNC? <em>Kunci singkat:</em> Serat karbon bersifat konduktif listrik sehingga memicu korsleting pada papan sirkuit. <em>Latihan:</em> Apa risiko kesehatan jika debu CFRP terhirup operator?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dasar pemotongan serat abrasif tanpa membahas manufaktur autoklaf komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Hard turning baja dikeraskan ($45\text{–}65\text{ HRC}$) sebagai alternatif gerinda</em> utuh, parameter di sini diteruskan ke <em>Pengaruh perlakuan panas awal dan struktur butir terhadap kemudahan potong</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai mata bor twist baja HSS standar pada pelat CFRP sehingga serat langsung mengelupas dan mata bor tumpul seketika.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh perlakuan panas awal dan struktur butir terhadap kemudahan potong</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengatur kondisi metalurgi bahan baku sebelum masuk lini pemesinan berat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatur kondisi metalurgi bahan baku sebelum masuk lini pemesinan berat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh perlakuan panas awal dan struktur butir terhadap kemudahan potong.</li><li>Alur verifikasi teknis: Periksa kondisi suplai bahan baku (annealed, normalized, atau quenched-tempered); kemudian Sisakan kelonggaran finishing/gerinda.</li><li>Titik kendali utama: sebaliknya baja karbon tinggi dan baja perkakas wajib dianil sferoidisasi lebih dulu agar tidak merusak pahat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baja karbon rendah kadang terlalu lunak lengket sehingga lebih mudah dipotong setelah sedikit pengerjaan dingin; sebaliknya baja karbon tinggi dan baja perkakas wajib dianil sferoidisasi lebih dulu agar tidak merusak pahat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kondisi suplai bahan baku (annealed, normalized, atau quenched-tempered); 2. Bila memproses baja perkakas, lakukan pemesinan kasar dalam kondisi lunak sebelum perlakuan panas akhir; 3. Sisakan kelonggaran finishing/gerinda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah roda gigi baja karbon tinggi dipesan dalam kondisi $60\text{ HRC}$ padahal masih harus dibor dan dibuat alur pasak. Bagaimana urutan seharusnya? <em>Kunci singkat:</em> Pesan lunak (annealed), kerjakan seluruh bubut/bor/frais, baru lakukan perlakuan panas dan gerinda akhir. <em>Latihan:</em> Mengapa struktur butir terlalu halus kadang justru menaikkan gaya potong sedikit?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sinergi metalurgi-pemesinan tanpa membahas diagram CCT perlakuan panas.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pemesinan material komposit (CFRP) dan pencegahan delaminasi</em> dan mendasari keputusan pada <em>Pengenalan model material Johnson-Cook untuk regangan dan laju tinggi</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain seluruh lubang baut dikerjakan setelah baja mengalami pengerasan penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pemodelan dan Simulasi Numerik Pemotongan Logam</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemodelan dan Simulasi Numerik Pemotongan Logam melalui rangkaian materi: Pengenalan model material Johnson-Cook untuk regangan dan laju tinggi, Pendekatan mesh Lagrangian, Eulerian, dan ALE dalam FEA pemotongan, Model gesekan antarmuka rake: Coulomb versus Zorev sticking-sliding, Validasi hasil simulasi dengan data eksperimen dinamometer, Pemanfaatan simulasi untuk desain chipbreaker dan mikro-geometri baru.</p>

  <details>
  <summary><h3>A. Pengenalan model material Johnson-Cook untuk regangan dan laju tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami tiga suku utama yang memodelkan pengerasan, laju regangan, dan pelunakan termal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami tiga suku utama yang memodelkan pengerasan, laju regangan, dan pelunakan termal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengenalan model material Johnson-Cook untuk regangan dan laju tinggi.</li><li>Alur verifikasi teknis: Kenali arti fisik tiap parameter: $A$ (luluh awal), $B/n$ (pengerasan regangan), $C$ (sensitivitas laju), $m$ (pelunakan termal); kemudian Validasi kurva terhadap data uji.</li><li>Langkah penentuan akhir: Validasi kurva terhadap data uji.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Johnson-Cook $\sigma = (A + B\varepsilon^n)(1 + C\ln\dot{\varepsilon}^*)(1 - T^{*m})$ menjadi standar simulasi pemotongan karena mencakup regangan besar, laju regangan hingga $10^5\text{ s}^{-1}$, serta kenaikan suhu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali arti fisik tiap parameter: $A$ (luluh awal), $B/n$ (pengerasan regangan), $C$ (sensitivitas laju), $m$ (pelunakan termal); 2. Pastikan suhu homolog $T^*$ berada di antara suhu ruang dan suhu leleh; 3. Validasi kurva terhadap data uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada suhu ruang ($T^* = 0$) dan laju acuan ($\dot{\varepsilon}^* = 1$), suku apa saja yang tersisa pada persamaan Johnson-Cook? <em>Kunci singkat:</em> Hanya suku pengerasan regangan $\sigma = A + B\varepsilon^n$. <em>Latihan:</em> Apa efek fisis naiknya suhu mendekati titik leleh ($T^* \to 1$) terhadap tegangan alir?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan arti fisik suku Johnson-Cook tanpa membahas fitting eksperimen SHPB.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaruh perlakuan panas awal dan struktur butir terhadap kemudahan potong</em>, uraian ini membuka jalan menuju <em>Pendekatan mesh Lagrangian, Eulerian, dan ALE dalam FEA pemotongan</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai parameter Johnson-Cook baja karbon untuk mensimulasikan titanium atau aluminium.</p>

  </details>

  <details>
  <summary><h3>B. Pendekatan mesh Lagrangian, Eulerian, dan ALE dalam FEA pemotongan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih formulasi elemen hingga yang paling stabil saat serpih terpisah besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih formulasi elemen hingga yang paling stabil saat serpih terpisah besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pendekatan mesh Lagrangian, Eulerian, dan ALE dalam FEA pemotongan.</li><li>Alur verifikasi teknis: Gunakan formulasi Lagrangian dengan kriteria pisah serpih untuk studi awal retak; kemudian Jaga ukuran elemen zona potong sangat halus ($5\text{–}20\,\mu\text{m}$).</li><li>Titik kendali utama: Eulerian membiarkan material mengalir melewati mesh tetap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lagrangian membiarkan mesh ikut berdeformasi sehingga rawan terdistorsi ekstrem tanpa remeshing; Eulerian membiarkan material mengalir melewati mesh tetap; ALE (Arbitrary Lagrangian-Eulerian) menggabungkan keduanya secara stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan formulasi Lagrangian dengan kriteria pisah serpih untuk studi awal retak; 2. Gunakan Eulerian/ALE untuk analisis suhu tunak dan gaya steady-state; 3. Jaga ukuran elemen zona potong sangat halus ($5\text{–}20\,\mu\text{m}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa formulasi Lagrangian murni sering berhenti error (negative Jacobian) pada simulasi pemotongan tanpa adaptive remeshing? <em>Kunci singkat:</em> Karena regangan geser sangat besar di depan ujung pahat melintirkan elemen mesh hingga terlipat. <em>Latihan:</em> Apa keunggulan utama pendekatan ALE dalam kasus tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan skema numerik FEA tanpa menguraikan pemrograman solver eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengenalan model material Johnson-Cook untuk regangan dan laju tinggi</em> dengan penerapan di <em>Model gesekan antarmuka rake: Coulomb versus Zorev sticking-sliding</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang ukuran mesh $1\text{ mm}$ pada simulasi tebal serpih $0{,}2\text{ mm}$ sehingga fisika zona geser hilang sama sekali.</p>

  </details>

  <details>
  <summary><h3>C. Model gesekan antarmuka rake: Coulomb versus Zorev sticking-sliding</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami keterbatasan koefisien gesek konstan pada tekanan kontak ekstrem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami keterbatasan koefisien gesek konstan pada tekanan kontak ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Model gesekan antarmuka rake: Coulomb versus Zorev sticking-sliding.</li><li>Alur verifikasi teknis: Petakan panjang kontak total pahat-serpih ($l_c$); kemudian Gunakan model Zorev dalam simulasi untuk prediksi gaya $F_t$ dan suhu lebih akurat.</li><li>Titik kendali utama: lebih jauh ke atas terjadi kontak gelincir Coulomb ($\tau = \mu \sigma_n$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dekat ujung pahat, tekanan normal sangat tinggi sehingga terjadi kontak lengket (sticking) di mana tegangan geser dibatasi kekuatan geser material ($\tau = k$); lebih jauh ke atas terjadi kontak gelincir Coulomb ($\tau = \mu \sigma_n$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan panjang kontak total pahat-serpih ($l_c$); 2. Bagi menjadi zona sticking dekat ujung dan sliding di tepi lepas; 3. Gunakan model Zorev dalam simulasi untuk prediksi gaya $F_t$ dan suhu lebih akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan normal lokal $\sigma_n = 1.500\text{ MPa}$ dengan $\mu = 0{,}6$, hasil Coulomb $\mu \sigma_n = 900\text{ MPa}$ melampaui kekuatan geser bahan $k = 450\text{ MPa}$. Berapa tegangan geser aktual di zona sticking tersebut? <em>Kunci singkat:</em> Dibatasi maksimum oleh $k = 450\text{ MPa}$. <em>Latihan:</em> Di mana letak zona sliding pada muka rake?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan konsep distribusi tegangan geser Zorev tanpa menurunkan integral profil kontak.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pendekatan mesh Lagrangian, Eulerian, dan ALE dalam FEA pemotongan</em> agar siap dipakai pada analisis <em>Validasi hasil simulasi dengan data eksperimen dinamometer</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan gesekan Coulomb tanpa batas atas sehingga prediksi suhu dan gaya dorong meledak tak realistis.</p>

  </details>

  <details>
  <summary><h3>D. Validasi hasil simulasi dengan data eksperimen dinamometer</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai ketepatan prediksi gaya, tebal serpih, dan suhu terhadap hasil potong nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai ketepatan prediksi gaya, tebal serpih, dan suhu terhadap hasil potong nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Validasi hasil simulasi dengan data eksperimen dinamometer.</li><li>Alur verifikasi teknis: Bandingkan nilai rata-rata $F_c$, $F_t$, dan $t_c$ antara FEA dan eksperimen; kemudian Sesuaikan parameter gesekan jika hanya $F_t$ yang menyimpang jauh.</li><li>Langkah penentuan akhir: Sesuaikan parameter gesekan jika hanya $F_t$ yang menyimpang jauh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulasi pemotongan dianggap terkalibrasi baik apabila selisih prediksi gaya potong ($F_c$) dan ketebalan serpih ($t_c$) berada dalam rentang $\pm 10\text{–}15\%$ terhadap data pengukuran laboratorium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai rata-rata $F_c$, $F_t$, dan $t_c$ antara FEA dan eksperimen; 2. Periksa sensitivitas mesh (mesh convergence study); 3. Sesuaikan parameter gesekan jika hanya $F_t$ yang menyimpang jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Eksperimen mengukur $F_c = 1.000\text{ N}$ sementara simulasi memprediksi $1.080\text{ N}$. Berapa persen galat relatif prediksi? <em>Kunci singkat:</em> $(1080 - 1000)/1000 = +8{,}0\%$ (diterima baik dalam batas $\pm 10\%$). <em>Latihan:</em> Apa tindakan awal jika $F_c$ akurat tetapi $F_t$ meleset $-35\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas verifikasi model simulasi tanpa membahas optimasi invers parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Model gesekan antarmuka rake: Coulomb versus Zorev sticking-sliding</em> utuh, parameter di sini diteruskan ke <em>Pemanfaatan simulasi untuk desain chipbreaker dan mikro-geometri baru</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai angka suhu simulasi tanpa pernah menguji kecocokan gaya potong dan bentuk serpihnya.</p>

  </details>

  <details>
  <summary><h3>E. Pemanfaatan simulasi untuk desain chipbreaker dan mikro-geometri baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memangkas biaya prototipe fisik insert dengan menguji bentuk alur secara virtual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas biaya prototipe fisik insert dengan menguji bentuk alur secara virtual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pemanfaatan simulasi untuk desain chipbreaker dan mikro-geometri baru.</li><li>Alur verifikasi teknis: Bangun model CAD beberapa variasi mikro-geometri insert; kemudian Pilih $1\text{–}2$ kandidat terbaik untuk diproduksi sampel fisik.</li><li>Langkah penentuan akhir: Pilih $1\text{–}2$ kandidat terbaik untuk diproduksi sampel fisik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum memotong cetakan bubuk karbida mahal, insinyur perkakas menguji variasi sudut rake lokal, lebar land, dan radius alur chipbreaker di layar untuk melihat arah lengkungan dan patahnya serpih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun model CAD beberapa variasi mikro-geometri insert; 2. Jalankan simulasi kondisi ekstrem (pemakanan kecil hingga besar); 3. Pilih $1\text{–}2$ kandidat terbaik untuk diproduksi sampel fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya prototipe fisik satu variasi cetakan insert Rp 100 juta selama $6$ minggu. Jika simulasi menyaring $5$ ide menjadi $1$ prototipe terbaik, berapa penghematan biaya langsung? <em>Kunci singkat:</em> Hemat $4 \times 100 = \text{Rp } 400\text{ juta}$. <em>Latihan:</em> Mengapa uji potong fisik akhir tetap tidak bisa dihapus total?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas nilai rekayasa simulasi perkakas tanpa membahas desain cetakan metalurgi serbuk.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Validasi hasil simulasi dengan data eksperimen dinamometer</em> dan mendasari keputusan pada <em>Karakteristik fisika HSM: beban serpih tipis dan MRR tinggi</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memesan produksi massal insert berdesain baru hanya dari gambar simulasi 2D.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Integrasi Fisika Pemotongan dalam Pemesinan Berkecepatan Tinggi (HSM)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Integrasi Fisika Pemotongan dalam Pemesinan Berkecepatan Tinggi (HSM) melalui rangkaian materi: Karakteristik fisika HSM: beban serpih tipis dan MRR tinggi, Pengaruh gaya sentrifugal pada toolholder dan pemegang seimbang (G2.5), Strategi pemotongan konstan engagement (trochoidal milling), Persyaratan kekakuan, kontrol look-ahead, dan termal spindel HSM, Keterbatasan HSM dan kapan tetap memilih pemesinan torsi tinggi.</p>

  <details>
  <summary><h3>A. Karakteristik fisika HSM: beban serpih tipis dan MRR tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bagaimana kombinasi $a_e$ kecil, $a_p$ besar, dan $v_c$ tinggi menjaga gaya tetap rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana kombinasi $a_e$ kecil, $a_p$ besar, dan $v_c$ tinggi menjaga gaya tetap rendah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Karakteristik fisika HSM: beban serpih tipis dan MRR tinggi.</li><li>Alur verifikasi teknis: Turunkan lebar kontak radial ($a_e$) menjadi $5\text{–}15\%$ diameter end mill; kemudian Gunakan koreksi penipisan serpih radial (chip thinning factor) saat menghitung $f_z$.</li><li>Langkah penentuan akhir: Gunakan koreksi penipisan serpih radial (chip thinning factor) saat menghitung $f_z$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada HSM, ketebalan serpih kecil menekan gaya potong radial dan mencegah lendutan, sementara laju pemakanan sangat cepat membuang volume besar dan mengalirkan panas keluar bersama serpih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Turunkan lebar kontak radial ($a_e$) menjadi $5\text{–}15\%$ diameter end mill; 2. Manfaatkan seluruh panjang flute ($a_p$ besar); 3. Gunakan koreksi penipisan serpih radial (chip thinning factor) saat menghitung $f_z$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>End mill $D = 10\text{ mm}$ dengan $a_e = 1{,}0\text{ mm}$ ($10\%\,D$). Karena efek chip thinning, untuk mempertahankan tebal serpih efektif $0{,}05\text{ mm}$, $f_z$ terprogram perlu dinaikkan kira-kira $\sim 1{,}6$ kali lipat menjadi berapa? <em>Kunci singkat:</em> $0{,}05 \times 1{,}6 = 0{,}08\text{ mm/gigi}$. <em>Latihan:</em> Apa risiko jika $f_z$ tetap disetel terlalu kecil tanpa kompensasi chip thinning?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip fisika HSM tanpa membahas pemrograman jalur alat CAM adaptif.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pemanfaatan simulasi untuk desain chipbreaker dan mikro-geometri baru</em>, uraian ini membuka jalan menuju <em>Pengaruh gaya sentrifugal pada toolholder dan pemegang seimbang (G2.5)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi $a_e$ tanpa menaikkan $f_z$ sehingga gigi hanya menggosok tipis dan cepat aus.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh gaya sentrifugal pada toolholder dan pemegang seimbang (G2.5)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai bahaya ketakseimbangan massa pada putaran spindel di atas $15.000\text{ rpm}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai bahaya ketakseimbangan massa pada putaran spindel di atas $15.000\text{ rpm}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pengaruh gaya sentrifugal pada toolholder dan pemegang seimbang (G2.5).</li><li>Alur verifikasi teknis: Gunakan toolholder seimbang standar ISO 1940 G2.5 untuk putaran tinggi; kemudian Hindari memakai klem baut samping Weldon pada $>12.000\text{ rpm}$.</li><li>Titik kendali utama: sedikit ketakseimbangan pada $20.000\text{ rpm}$ menghancurkan bantalan spindel presisi dan menurunkan mutu permukaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya sentrifugal $F = m e \omega^2$ naik kuadratis terhadap kecepatan putar; sedikit ketakseimbangan pada $20.000\text{ rpm}$ menghancurkan bantalan spindel presisi dan menurunkan mutu permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan toolholder seimbang standar ISO 1940 G2.5 untuk putaran tinggi; 2. Gunakan pencekam shrink-fit atau hydraulic chuck yang simetris; 3. Hindari memakai klem baut samping Weldon pada $>12.000\text{ rpm}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila kecepatan putar spindel naik dari $5.000\text{ rpm}$ ke $15.000\text{ rpm}$ ($3\times$), berapa kali lipat gaya sentrifugal akibat ketakseimbangan yang sama? <em>Kunci singkat:</em> $3^2 = 9$ kali lipat lebih besar. <em>Latihan:</em> Mengapa panjang julur pahat juga wajib diperpendek pada HSM?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak fisika rotasi cepat tanpa membahas prosedur penyeimbangan dinamis mesin balancer.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Karakteristik fisika HSM: beban serpih tipis dan MRR tinggi</em> dengan penerapan di <em>Strategi pemotongan konstan engagement (trochoidal milling)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang collet nut aus tak seimbang pada spindel $24.000\text{ rpm}$.</p>

  </details>

  <details>
  <summary><h3>C. Strategi pemotongan konstan engagement (trochoidal milling)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga sudut kontak dan gaya potong stabil saat membuat alur sempit dalam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga sudut kontak dan gaya potong stabil saat membuat alur sempit dalam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Strategi pemotongan konstan engagement (trochoidal milling).</li><li>Alur verifikasi teknis: Tetapkan sudut kontak target konstan di perangkat lunak CAM; kemudian Pantau bunyi potong yang jauh lebih halus dan konstan.</li><li>Titik kendali utama: lintasan trochoidal bergerak melingkar kecil berkesinambungan sehingga sudut kontak tetap rendah dan serpih terbuang lega.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan alur penuh ($180^\circ$ kontak) memicu lonjakan panas dan gaya; lintasan trochoidal bergerak melingkar kecil berkesinambungan sehingga sudut kontak tetap rendah dan serpih terbuang lega.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan sudut kontak target konstan di perangkat lunak CAM; 2. Pertahankan kedalaman aksial penuh untuk membagi aus ke seluruh panjang flute; 3. Pantau bunyi potong yang jauh lebih halus dan konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada alur penuh $180^\circ$ lebar $12\text{ mm}$, $a_p$ dibatasi $3\text{ mm}$; dengan trochoidal ($a_e = 1{,}5\text{ mm}$), $a_p$ bisa $20\text{ mm}$. Bandingkan ketahanan aus flute yang terpakai. <em>Kunci singkat:</em> Panjang flute terpakai naik hampir $6{,}7$ kali lebih merata sehingga umur pahat jauh lebih panjang. <em>Latihan:</em> Mengapa pembuangan serpih jauh lebih baik pada mode trochoidal?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas logika fisika stabilitas engagement tanpa membahas algoritma jalur geometri CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengaruh gaya sentrifugal pada toolholder dan pemegang seimbang (G2.5)</em> agar siap dipakai pada analisis <em>Persyaratan kekakuan, kontrol look-ahead, dan termal spindel HSM</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pemotongan lurus penuh $100\%$ lebar pada baja keras tanpa memperhatikan risiko terjepit serpih.</p>

  </details>

  <details>
  <summary><h3>D. Persyaratan kekakuan, kontrol look-ahead, dan termal spindel HSM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami batasan fisik mesin saat laju makan mendekati batas dinamis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batasan fisik mesin saat laju makan mendekati batas dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Persyaratan kekakuan, kontrol look-ahead, dan termal spindel HSM.</li><li>Alur verifikasi teknis: Aktifkan mode high-speed machining smoothing pada kontrol CNC; kemudian Pantau lonjakan suhu oli pendingin spindel.</li><li>Langkah penentuan akhir: Pantau lonjakan suhu oli pendingin spindel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemotongan sangat cepat memerlukan pengendali CNC dengan fitur look-ahead cepat agar tidak tersendat di tikungan tajam, serta pendinginan spindel aktif untuk menahan pemuaian aksial panjang pahat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Aktifkan mode high-speed machining smoothing pada kontrol CNC; 2. Lakukan siklus pemanasan spindel sebelum memotong fitur presisi tinggi; 3. Pantau lonjakan suhu oli pendingin spindel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Spindel yang memanas $\Delta T = 5^\circ\text{C}$ dengan panjang efektif $300\text{ mm}$ baja ($\alpha = 12 \times 10^{-6}/^\circ\text{C}$) memuai berapa mikrometer? <em>Kunci singkat:</em> $300 \times 12 \times 10^{-6} \times 5 = 0{,}018\text{ mm} = 18\,\mu\text{m}$. <em>Latihan:</em> Apakah pergeseran ini berarti pada komponen bertoleransi $\pm 0{,}01\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas faktor termal-dinamis HSM tanpa membahas arsitektur servo kontrol loop.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Strategi pemotongan konstan engagement (trochoidal milling)</em> utuh, parameter di sini diteruskan ke <em>Keterbatasan HSM dan kapan tetap memilih pemesinan torsi tinggi</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memotong bagian finishing presisi saat spindel masih dingin di menit pertama pagi hari.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan HSM dan kapan tetap memilih pemesinan torsi tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeimbangkan kebutuhan daya torsi rendah-cepat terhadap kasar-berat konvensional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan kebutuhan daya torsi rendah-cepat terhadap kasar-berat konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Keterbatasan HSM dan kapan tetap memilih pemesinan torsi tinggi.</li><li>Alur verifikasi teknis: Periksa kurva torsi vs rpm spindel mesin yang tersedia; kemudian Pilih strategi kombinasi (kasar di mesin torsi, finishing di HSM).</li><li>Langkah penentuan akhir: Pilih strategi kombinasi (kasar di mesin torsi, finishing di HSM).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada paduan nikel berat atau pemotongan pelat kasar berdiameter besar, mesin torsi tinggi kecepatan rendah lebih efektif daripada spindel HSM kecepatan ultra-tinggi yang torsinya kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kurva torsi vs rpm spindel mesin yang tersedia; 2. Cocokkan jenis material (Al vs Inconel) dan ukuran pahat; 3. Pilih strategi kombinasi (kasar di mesin torsi, finishing di HSM).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Spindel HSM $24.000\text{ rpm}$ memiliki daya $15\text{ kW}$, namun torsi di putaran rendah hanya $15\text{ N}\cdot\text{m}$. Apakah cocok untuk mengebor baja diameter $40\text{ mm}$ yang butuh $100\text{ N}\cdot\text{m}$? <em>Kunci singkat:</em> Tidak; spindel akan macet atau rusak karena kekurangan torsi. <em>Latihan:</em> Mesin mana yang sebaiknya dipakai untuk pengeboran besar tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas batasan strategis HSM tanpa membahas estimasi biaya investasi mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Persyaratan kekakuan, kontrol look-ahead, dan termal spindel HSM</em> dan mendasari keputusan pada <em>Studi kasus 1: Optimasi pembubutan kasar poros baja AISI 4140</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa satu jenis spindel HSM ringan mengerjakan seluruh pekerjaan kasar berat baja paduan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Analisis Gaya, Panas, dan Optimasi Parameter</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Analisis Gaya, Panas, dan Optimasi Parameter melalui rangkaian materi: Studi kasus 1: Optimasi pembubutan kasar poros baja AISI 4140, Studi kasus 2: Mengatasi chatter pada frais dinding tipis aluminium, Studi kasus 3: Diagnosa umur pahat pendek saat memotong baja tahan karat 316, Studi kasus 4: Evaluasi peralihan dari coolant banjir ke MQL pada aluminium, Studi kasus 5: Estimasi biaya per komponen berbasis persamaan Gilbert.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Optimasi pembubutan kasar poros baja AISI 4140</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu meningkatkan $MRR$ tanpa melampaui batas daya spindel $11\text{ kW}$ atau umur pahat $30\text{ menit}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan $MRR$ tanpa melampaui batas daya spindel $11\text{ kW}$ atau umur pahat $30\text{ menit}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 1: Optimasi pembubutan kasar poros baja AISI 4140.</li><li>Alur verifikasi teknis: Tentukan $a_p$ dan $f$ maksimum yang masih aman bagi kekakuan poros dan insert; kemudian Verifikasi daya motor $P_m \le 11\text{ kW}$.</li><li>Langkah penentuan akhir: Verifikasi daya motor $P_m \le 11\text{ kW}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan rumus gaya spesifik, daya motor bruto, dan umur pahat Taylor memungkinkan pemilihan pasangan $(a_p, f, v_c)$ optimal di atas kertas sebelum uji potong pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan $a_p$ dan $f$ maksimum yang masih aman bagi kekakuan poros dan insert; 2. Hitung $v_c$ yang menghasilkan umur pahat target $30\text{ menit}$; 3. Verifikasi daya motor $P_m \le 11\text{ kW}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $k_c = 2.200\text{ MPa}$, $a_p = 3{,}0\text{ mm}$, $f = 0{,}35\text{ mm/put}$, dan $v_c = 160\text{ m/menit}$ ($\eta = 0{,}80$), hitung $MRR$, $P_c$, dan $P_m$. <em>Kunci singkat:</em> $MRR = 168\text{ cm}^3/\text{menit}$; $P_c = 6{,}16\text{ kW}$; $P_m = 7{,}7\text{ kW} \le 11\text{ kW}$ (aman!). <em>Latihan:</em> Apakah $a_p$ masih boleh dinaikkan ke $4{,}0\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas optimasi analitis satu operasi tanpa membahas pemrograman NC.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keterbatasan HSM dan kapan tetap memilih pemesinan torsi tinggi</em>, uraian ini membuka jalan menuju <em>Studi kasus 2: Mengatasi chatter pada frais dinding tipis aluminium</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan $v_c$ secara ekstrem tanpa memeriksa penurunan umur pahat atau batas daya motor.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Mengatasi chatter pada frais dinding tipis aluminium</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan gabungan perubahan $a_e$, rpm, dan panjang julur untuk menyelamatkan toleransi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan gabungan perubahan $a_e$, rpm, dan panjang julur untuk menyelamatkan toleransi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 2: Mengatasi chatter pada frais dinding tipis aluminium.</li><li>Alur verifikasi teknis: Kurangi gaya radial dengan menurunkan $a_e$ dan memakai pahat ber-rake positif tajam; kemudian Uji pergeseran rpm menuju kantong stabil.</li><li>Titik kendali utama: solusi terbaik adalah memotong bertahap dari atas ke bawah (waterline) memakai end mill tajam $2$ flute.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dinding tipis ($2\text{ mm}$) sangat lentur sehingga gaya radial sedikit saja menimbulkan getaran besar; solusi terbaik adalah memotong bertahap dari atas ke bawah (waterline) memakai end mill tajam $2$ flute.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangi gaya radial dengan menurunkan $a_e$ dan memakai pahat ber-rake positif tajam; 2. Jaga dukungan bahan tebal di sisi bawah dinding selama mungkin; 3. Uji pergeseran rpm menuju kantong stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika lendutan dinding tipis turun dari $0{,}15\text{ mm}$ menjadi $0{,}03\text{ mm}$ setelah gaya radial dikurangi $80\%$, apakah masuk toleransi $\pm 0{,}05\text{ mm}$? <em>Kunci singkat:</em> Ya, karena lendutan $0{,}03\text{ mm}$ berada di dalam batas $\pm 0{,}05\text{ mm}$. <em>Latihan:</em> Mengapa strategi memotong tipis dari ujung bebas ke pangkal lebih baik?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas studi kasus kekakuan benda tipis tanpa membahas simulasi modal FEM penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Studi kasus 1: Optimasi pembubutan kasar poros baja AISI 4140</em> dengan penerapan di <em>Studi kasus 3: Diagnosa umur pahat pendek saat memotong baja tahan karat 316</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan penuh seluruh tinggi satu sisi dinding sebelum sisi lainnya sehingga kekakuan dinding hilang total.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Diagnosa umur pahat pendek saat memotong baja tahan karat 316</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengidentifikasi penyebab utama aus cepat notch wear dan penanganannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penyebab utama aus cepat notch wear dan penanganannya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 3: Diagnosa umur pahat pendek saat memotong baja tahan karat 316.</li><li>Alur verifikasi teknis: Inspeksi lokasi aus pada insert menggunakan lup; kemudian Pakai strategi ramping atau variasi $a_p$.</li><li>Titik kendali utama: mengubah sudut masuk ($\kappa_r$ lebih kecil) atau memvariasikan $a_p$ tiap lintasan membagi keausan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aus takik (notch wear) di garis kedalaman potong sering terjadi pada stainless akibat lapisan kulit keras kerja; mengubah sudut masuk ($\kappa_r$ lebih kecil) atau memvariasikan $a_p$ tiap lintasan membagi keausan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inspeksi lokasi aus pada insert menggunakan lup; 2. Kurangi $v_c$ bila warna panas terlalu tinggi dan pastikan feed cukup melewati lapisan kerja keras; 3. Pakai strategi ramping atau variasi $a_p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika umur pahat naik dari $10$ unit/sisi menjadi $25$ unit/sisi untuk batch $500$ unit, berapa pengurangan jumlah sisi insert yang dibutuhkan? <em>Kunci singkat:</em> Turun dari $50$ sisi menjadi $20$ sisi (hemat $30$ sisi potong = $60\%$). <em>Latihan:</em> Mengapa menggunakan insert sudut masuk $45^\circ$ membantu mengurangi notch wear?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas diagnosa praktis keausan notch tanpa membahas metalurgi krom-nikel.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Studi kasus 2: Mengatasi chatter pada frais dinding tipis aluminium</em> agar siap dipakai pada analisis <em>Studi kasus 4: Evaluasi peralihan dari coolant banjir ke MQL pada aluminium</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus memakai kedalaman potong $a_p$ identik persis pada kulit kasar stainless di tiap lintasan.</p>

  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Evaluasi peralihan dari coolant banjir ke MQL pada aluminium</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan mutu permukaan, gaya potong, dan biaya limbah secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan mutu permukaan, gaya potong, dan biaya limbah secara kuantitatif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 4: Evaluasi peralihan dari coolant banjir ke MQL pada aluminium.</li><li>Alur verifikasi teknis: Lakukan uji coba pada satu mesin dengan batch terkontrol; kemudian Hitung penghematan tahunan cairan limbah.</li><li>Langkah penentuan akhir: Hitung penghematan tahunan cairan limbah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada frais aluminium, MQL dengan pahat tajam dipoles menghasilkan permukaan bersih tanpa noda oksidasi air serta menghilangkan biaya penggantian dan pembuangan drum coolant.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan uji coba pada satu mesin dengan batch terkontrol; 2. Bandingkan kekasaran $R_a$, ukuran akhir, dan keausan pahat; 3. Hitung penghematan tahunan cairan limbah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu mesin menghemat Rp 1.500.000/bulan biaya coolant/limbah dengan investasi unit MQL Rp 18 juta. Berapa bulan waktu balik modalnya? <em>Kunci singkat:</em> $18 / 1{,}5 = 12\text{ bulan}$. <em>Latihan:</em> Apa dampak MQL terhadap kebersihan lantai dan keselamatan terpeleset operator?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi kasus transisi MQL tanpa membahas audit sertifikasi lingkungan ISO 14001.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Studi kasus 3: Diagnosa umur pahat pendek saat memotong baja tahan karat 316</em> utuh, parameter di sini diteruskan ke <em>Studi kasus 5: Estimasi biaya per komponen berbasis persamaan Gilbert</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memutus sistem coolant di semua mesin sebelum menguji performa pembuangan serpih pada lubang dalam.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus 5: Estimasi biaya per komponen berbasis persamaan Gilbert</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung penghematan nyata ketika kecepatan produksi disetel ke $v_{min}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan nyata ketika kecepatan produksi disetel ke $v_{min}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Studi kasus 5: Estimasi biaya per komponen berbasis persamaan Gilbert.</li><li>Alur verifikasi teknis: Kumpulkan tarif mesin ($C_o$), biaya insert ($C_t$), dan waktu ganti ($t_c$); kemudian Bandingkan total biaya per part antara setelan lama dan $v_{min}$.</li><li>Titik kendali utama: menjalankannya terlalu lambat memboroskan jam mesin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjalankan mesin terlalu cepat memperbanyak downtime ganti insert; menjalankannya terlalu lambat memboroskan jam mesin; titik optimal Gilbert meminimalkan total biaya per komponen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan tarif mesin ($C_o$), biaya insert ($C_t$), dan waktu ganti ($t_c$); 2. Hitung $v_{min}$ dari eksponen Taylor material; 3. Bandingkan total biaya per part antara setelan lama dan $v_{min}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya mesin Rp 50.000/part dan biaya pahat Rp 10.000/part pada setelan lama ($60.000/part$). Setelah optimasi ke $v_{min}$, biaya mesin turun Rp 4.000 dan pahat naik Rp 1.000. Berapa penghematan bersih per $10.000$ part? <em>Kunci singkat:</em> Hemat Rp 3.000/part $\times 10.000 = \text{Rp } 30\text{ juta}$. <em>Latihan:</em> Kapan lebih baik memilih $v_{max}$ dibanding $v_{min}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pada analisis biaya per part satu operasi tanpa membahas struktur biaya overhead pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Studi kasus 4: Evaluasi peralihan dari coolant banjir ke MQL pada aluminium</em> dan mendasari keputusan pada <em>Protokol uji pengukuran rasio tebal serpih dan sudut bidang geser</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan nilai waktu henti mesin saat menghitung biaya penggantian pahat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Eksperimen Laboratorium Dasar Fisika Pemotongan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Eksperimen Laboratorium Dasar Fisika Pemotongan melalui rangkaian materi: Protokol uji pengukuran rasio tebal serpih dan sudut bidang geser, Eksperimen penyusunan kurva Taylor dari tiga variasi kecepatan potong, Eksperimen pengaruh pemakanan ($f$) terhadap kekasaran $R_a$, Uji pembanding daya potong melalui pembacaan arus motor/load meter, Pencatatan data uji terstandar dan pengendalian variabel pengganggu.</p>

  <details>
  <summary><h3>A. Protokol uji pengukuran rasio tebal serpih dan sudut bidang geser</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melakukan eksperimen sederhana di mesin bubut untuk memverifikasi teori Merchant.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan eksperimen sederhana di mesin bubut untuk memverifikasi teori Merchant.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Protokol uji pengukuran rasio tebal serpih dan sudut bidang geser.</li><li>Alur verifikasi teknis: Potong sampel pendek pada kondisi tetap dan kumpulkan serpih bersih; kemudian Hitung $t_c$, rasio $r$, dan sudut geser $\phi$.</li><li>Langkah penentuan akhir: Hitung $t_c$, rasio $r$, dan sudut geser $\phi$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengukur tebal serpih ($t_c$) menggunakan metode panjang-berat ($t_c = m / (\rho b L_c)$) lebih akurat daripada mikrometer biasa karena permukaan serpih yang bergelombang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Potong sampel pendek pada kondisi tetap dan kumpulkan serpih bersih; 2. Timbang massa $m$ dan ukur panjang lurus $L_c$; 3. Hitung $t_c$, rasio $r$, dan sudut geser $\phi$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel serpih baja ($\rho = 7{,}85\text{ g/cm}^3 = 0{,}00785\text{ g/mm}^3$), lebar $b = 2{,}0\text{ mm}$, panjang $L_c = 100\text{ mm}$, dan massa $m = 0{,}628\text{ g}$. Hitung $t_c$. <em>Kunci singkat:</em> $t_c = 0{,}628 / (0{,}00785 \times 2 \times 100) = 0{,}40\text{ mm}$. <em>Latihan:</em> Jika $t_0 = 0{,}20\text{ mm}$, berapa rasio $r$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metode pengukuran laboratorium dasar tanpa membahas mikroskop optik cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Studi kasus 5: Estimasi biaya per komponen berbasis persamaan Gilbert</em>, uraian ini membuka jalan menuju <em>Eksperimen penyusunan kurva Taylor dari tiga variasi kecepatan potong</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur ketebalan serpih bergerigi di puncak tertinggi memakai mikrometer datar sehingga nilai $t_c$ terlalu besar.</p>

  </details>

  <details>
  <summary><h3>B. Eksperimen penyusunan kurva Taylor dari tiga variasi kecepatan potong</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memplot data log-log untuk menentukan konstanta $n$ dan $C$ secara empiris.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memplot data log-log untuk menentukan konstanta $n$ dan $C$ secara empiris.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Eksperimen penyusunan kurva Taylor dari tiga variasi kecepatan potong.</li><li>Alur verifikasi teknis: Jalankan pemotongan pada minimal $3$ kecepatan berbeda hingga kriteria $VB = 0{,}30\text{ mm}$; kemudian Hitung kemiringan garis lurus terbaik sebagai eksponen $n$.</li><li>Titik kendali utama: kemiringan garis adalah $-n$ dan perpotongan sumbu pada $T = 1$ adalah $\ln(C)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam skala logaritma, hubungan $\ln(v_c) = \ln(C) - n \ln(T)$ berbentuk garis lurus; kemiringan garis adalah $-n$ dan perpotongan sumbu pada $T = 1$ adalah $\ln(C)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan pemotongan pada minimal $3$ kecepatan berbeda hingga kriteria $VB = 0{,}30\text{ mm}$; 2. Plot titik $(\ln T, \ln v_c)$; 3. Hitung kemiringan garis lurus terbaik sebagai eksponen $n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji menghasilkan $T_1 = 60\text{ menit}$ pada $v_1 = 100\text{ m/menit}$ dan $T_2 = 15\text{ menit}$ pada $v_2 = 141{,}4\text{ m/menit}$. Hitung eksponen $n = \ln(v_2/v_1) / \ln(T_1/T_2)$. <em>Kunci singkat:</em> $\ln(1{,}414) / \ln(4) = 0{,}3466 / 1{,}3863 = 0{,}25$. <em>Latihan:</em> Hitung konstanta $C = v_1 T_1^n$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan ekstraksi parameter Taylor sederhana tanpa membahas interval kepercayaan regresi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Protokol uji pengukuran rasio tebal serpih dan sudut bidang geser</em> dengan penerapan di <em>Eksperimen pengaruh pemakanan ($f$) terhadap kekasaran $R_a$</em>. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan kurva Taylor hanya dari dua titik berdekatan sehingga sedikit kesalahan baca memutar kemiringan drastis.</p>

  </details>

  <details>
  <summary><h3>C. Eksperimen pengaruh pemakanan ($f$) terhadap kekasaran $R_a$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan kurva kekasaran teoritis terhadap pengukuran profilometer nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kurva kekasaran teoritis terhadap pengukuran profilometer nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Eksperimen pengaruh pemakanan ($f$) terhadap kekasaran $R_a$.</li><li>Alur verifikasi teknis: Bubut $4$ segmen berurutan dengan $f$ berbeda pada kecepatan dan radius pahat tetap; kemudian Bandingkan hasil ukur dengan rumus ideal $f^2/(8r_\varepsilon)$.</li><li>Langkah penentuan akhir: Bandingkan hasil ukur dengan rumus ideal $f^2/(8r_\varepsilon)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di luar rentang BUE kecepatan rendah, kenaikan kekasaran nyata umumnya mengikuti tren kuadratis $R_t \propto f^2$, tetapi getaran dan radius ujung cacat menambah offset dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bubut $4$ segmen berurutan dengan $f$ berbeda pada kecepatan dan radius pahat tetap; 2. Ukur $R_a$ masing-masing segmen minimal $3$ titik keliling; 3. Bandingkan hasil ukur dengan rumus ideal $f^2/(8r_\varepsilon)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $f = 0{,}10\text{ mm}$, $R_a$ terukur $1{,}0\,\mu\text{m}$; pada $f = 0{,}20\text{ mm}$, $R_a$ naik ke $3{,}2\,\mu\text{m}$. Mengapa kenaikannya tidak persis $4\times$ lipat? <em>Kunci singkat:</em> Adanya kontribusi kekasaran dasar dari getaran mikro dan efek elastis material pada $f$ kecil. <em>Latihan:</em> Berapa taksiran $R_a$ ideal jika $f = 0{,}20\text{ mm}$ dan $r_\varepsilon = 0{,}8\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas eksperimen tren kekasaran tanpa menguraikan penyaringan gelombang panjang cut-off.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Eksperimen penyusunan kurva Taylor dari tiga variasi kecepatan potong</em> agar siap dipakai pada analisis <em>Uji pembanding daya potong melalui pembacaan arus motor/load meter</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur kekasaran pada segmen yang terkena getaran chatter lalu memasukkannya ke kurva teori.</p>

  </details>

  <details>
  <summary><h3>D. Uji pembanding daya potong melalui pembacaan arus motor/load meter</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengestimasi perubahan gaya potong di bengkel tanpa dinamometer mahal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi perubahan gaya potong di bengkel tanpa dinamometer mahal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Uji pembanding daya potong melalui pembacaan arus motor/load meter.</li><li>Alur verifikasi teknis: Catat persen beban spindel saat berjalan kosong (daya rugi tanpa potong); kemudian Pantau kenaikan beban dari part pertama ke part ke-50 sebagai tanda pahat mulai tumpul.</li><li>Langkah penentuan akhir: Pantau kenaikan beban dari part pertama ke part ke-50 sebagai tanda pahat mulai tumpul.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika laboratorium tak memiliki dinamometer piezoelektrik, memantau persentase beban spindel (spindle load meter) mesin CNC memberi indikator praktis relatif tentang perubahan gaya dan ketumpulan pahat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat persen beban spindel saat berjalan kosong (daya rugi tanpa potong); 2. Kurangi beban saat memotong dengan beban kosong; 3. Pantau kenaikan beban dari part pertama ke part ke-50 sebagai tanda pahat mulai tumpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Beban kosong spindel $10\%$, saat memotong dengan pahat baru $50\%$, dan setelah $40$ part naik ke $62\%$. Berapa persen kenaikan gaya potong bersih akibat keausan pahat? <em>Kunci singkat:</em> Bersih naik dari $40\%$ menjadi $52\%$ (kenaikan $+30\%$). <em>Latihan:</em> Mengapa pembacaan load meter tidak seakurat dinamometer untuk mengukur gaya dorong radial $F_p$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemantauan daya praktis di bengkel tanpa membahas analisis harmonik arus motor.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Eksperimen pengaruh pemakanan ($f$) terhadap kekasaran $R_a$</em> utuh, parameter di sini diteruskan ke <em>Pencatatan data uji terstandar dan pengendalian variabel pengganggu</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi beban putar kosong spindel saat menghitung perkiraan daya potong bersih.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan data uji terstandar dan pengendalian variabel pengganggu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan hasil uji laboratorium dapat diulang dan valid secara ilmiah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan hasil uji laboratorium dapat diulang dan valid secara ilmiah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Pencatatan data uji terstandar dan pengendalian variabel pengganggu.</li><li>Alur verifikasi teknis: Ubah hanya satu variabel bebas dalam satu waktu (misal $v_c$ saja); kemudian Lakukan pengulangan uji pada titik penting untuk memeriksa konsistensi.</li><li>Langkah penentuan akhir: Lakukan pengulangan uji pada titik penting untuk memeriksa konsistensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap lembar data eksperimen harus mencatat jenis material (termasuk lot), geometri pahat lengkap, kondisi coolant, putaran aktual, serta foto serpihan agar perbandingan antar-uji tetap adil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah hanya satu variabel bebas dalam satu waktu (misal $v_c$ saja); 2. Jaga seluruh variabel lain tetap konstan; 3. Lakukan pengulangan uji pada titik penting untuk memeriksa konsistensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim mengubah $v_c$, sudut rake, dan jenis insert sekaligus dalam satu percobaan lalu mencatat umur pahat naik $50\%$. Apakah penyebab kenaikan dapat disimpulkan pasti? <em>Kunci singkat:</em> Tidak bisa; ketiga faktor tercampur (confounded). <em>Latihan:</em> Rancang langkah sederhana untuk memisahkan pengaruh ketiga faktor tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas disiplin pencatatan uji dasar tanpa membahas desain eksperimen faktorial penuh (DoE).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Uji pembanding daya potong melalui pembacaan arus motor/load meter</em> dan mendasari keputusan pada <em>Peta keterkaitan geometri, gaya, suhu, keausan, dan mutu permukaan</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji grade pahat baru pada batang baja dari lot yang berbeda kekerasan tanpa mencatat nomor sertifikat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Fisika Pemotongan dan Daftar Periksa Rekayasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sintesis Fisika Pemotongan dan Daftar Periksa Rekayasa melalui rangkaian materi: Peta keterkaitan geometri, gaya, suhu, keausan, dan mutu permukaan, Lembar contekan cepat rumus utama fisika pemotongan (formula sheet), Daftar periksa pemilihan parameter awal untuk proyek baru, Kesalahan umum insinyur proses dan cara menghindarinya, Penutup Buku 74 dan pengantar menuju pemrograman serta otomasi CNC, Lampiran evaluasi komprehensif lintas bab untuk pembaca.</p>

  <details>
  <summary><h3>A. Peta keterkaitan geometri, gaya, suhu, keausan, dan mutu permukaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyatukan seluruh konsep fisika pemotongan ke dalam satu diagram sebab-akibat utuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan seluruh konsep fisika pemotongan ke dalam satu diagram sebab-akibat utuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Peta keterkaitan geometri, gaya, suhu, keausan, dan mutu permukaan.</li><li>Alur verifikasi teknis: Mulailah selalu dari kebutuhan komponen (material, toleransi, $R_a$); kemudian Verifikasi gaya, daya motor, suhu, umur pahat, dan stabilitas chatter secara berurutan.</li><li>Titik kendali utama: yang akhirnya menentukan umur pahat Taylor ($T$), tegangan sisa, dan kekasaran ($R_a$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Geometri pahat ($\alpha, \gamma, \kappa_r, r_\varepsilon$) dan parameter ($v_c, f, a_p$) menentukan sudut geser $\phi$, gaya/daya ($F_c, P_c$), dan suhu antarmuka; yang akhirnya menentukan umur pahat Taylor ($T$), tegangan sisa, dan kekasaran ($R_a$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulailah selalu dari kebutuhan komponen (material, toleransi, $R_a$); 2. Pilih geometri pahat dan pelapisan yang sesuai; 3. Verifikasi gaya, daya motor, suhu, umur pahat, dan stabilitas chatter secara berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika permukaan benda kasar dan bergetar, sebutkan $3$ parameter hulu dari peta keterkaitan yang pertama kali harus diperiksa. <em>Kunci singkat:</em> Kekakuan julur pahat/benda, radius hidung dan keausan pahat, serta kombinasi $v_c$ dan $f$ terhadap stabilitas. <em>Latihan:</em> Mengapa menaikkan $v_c$ memengaruhi suhu jauh lebih kuat daripada menaikkan $a_p$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis seluruh cakupan Bab 1 sampai Bab 17 Buku 74.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pencatatan data uji terstandar dan pengendalian variabel pengganggu</em>, uraian ini membuka jalan menuju <em>Lembar contekan cepat rumus utama fisika pemotongan (formula sheet)</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoptimasi satu metrik (seperti $MRR$ maksimum) secara terpisah tanpa mengecek dampaknya ke daya, chatter, dan umur pahat.</p>

  </details>

  <details>
  <summary><h3>B. Lembar contekan cepat rumus utama fisika pemotongan (formula sheet)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merangkum persamaan kunci yang paling sering dipakai insinyur proses setiap hari.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum persamaan kunci yang paling sering dipakai insinyur proses setiap hari.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Lembar contekan cepat rumus utama fisika pemotongan (formula sheet).</li><li>Alur verifikasi teknis: Periksa selalu konsistensi satuan sebelum memasukkan angka; kemudian Validasi kewajaran orde besaran hasil perhitungan akhir.</li><li>Langkah penentuan akhir: Validasi kewajaran orde besaran hasil perhitungan akhir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula inti mencakup $n = 1000 v_c / (\pi D)$, $MRR = v_c f a_p$, $r = t_0/t_c$, $\tan\phi = r\cos\alpha/(1-r\sin\alpha)$, $P_c = F_c v_c = MRR\cdot k_c$, $v_c T^n = C$, dan $R_t = f^2/(8r_\varepsilon)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa selalu konsistensi satuan sebelum memasukkan angka; 2. Gunakan satuan SI ($\text{N}$, $\text{m/s}$, $\text{W}$, $\text{MPa}$) saat ragu; 3. Validasi kewajaran orde besaran hasil perhitungan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji satuan: bila $F_c$ dalam $\text{N}$ dan $v_c$ dalam $\text{m/menit}$, pembagi mana yang menghasilkan $P_c$ dalam $\text{kW}$? <em>Kunci singkat:</em> Dibagi $60.000$ ($60\text{ s/menit} \times 1000\text{ W/kW}$). <em>Latihan:</em> Hitung $P_c$ jika $F_c = 1.200\text{ N}$ dan $v_c = 150\text{ m/menit}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum persamaan dasar buku tanpa menurunkan ulang bukti trigonometri.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta keterkaitan geometri, gaya, suhu, keausan, dan mutu permukaan</em> dengan penerapan di <em>Daftar periksa pemilihan parameter awal untuk proyek baru</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan $\text{cm}^3/\text{menit}$ dengan $\text{m/s}$ langsung dalam satu perkalian tanpa konversi.</p>

  </details>

  <details>
  <summary><h3>C. Daftar periksa pemilihan parameter awal untuk proyek baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan setiap proyek pemesinan baru dimulai dari parameter yang aman dan teruji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan setiap proyek pemesinan baru dimulai dari parameter yang aman dan teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Daftar periksa pemilihan parameter awal untuk proyek baru.</li><li>Alur verifikasi teknis: Hitung estimasi awal memakai formula sheet; kemudian Mulai uji potong pertama pada $80\%$ kecepatan lalu naikkan bertahap sambil mengamati suara dan serpih.</li><li>Langkah penentuan akhir: Mulai uji potong pertama pada $80\%$ kecepatan lalu naikkan bertahap sambil mengamati suara dan serpih.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan periksa sebelum menekan tombol Start: verifikasi jenis material, pilih grade dan lapisan insert, tentukan $a_p$ dan $f$ aman, cek $v_c$ dan $n$, verifikasi $P_m \le 80\%$ daya motor, dan cek keamanan pencekaman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung estimasi awal memakai formula sheet; 2. Bandingkan dengan rentang kotak insert pabrikan; 3. Mulai uji potong pertama pada $80\%$ kecepatan lalu naikkan bertahap sambil mengamati suara dan serpih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika perhitungan awal menghasilkan kebutuhan motor $9{,}5\text{ kW}$ pada mesin berdaya $10\text{ kW}$ (beban $95\%$), apakah aman untuk produksi kontinu panjang? <em>Kunci singkat:</em> Terlalu mepet; kurangi $a_p$ atau $f$ sekitar $15\text{–}20\%$ agar beban kontinu aman di $\le 80\%$. <em>Latihan:</em> Mengapa margin $20\%$ penting ketika pahat mulai tumpul?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas ceklis rekayasa sebelum produksi tanpa membahas pemrograman post-processor CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Lembar contekan cepat rumus utama fisika pemotongan (formula sheet)</em> agar siap dipakai pada analisis <em>Kesalahan umum insinyur proses dan cara menghindarinya</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai pemotongan material mahal langsung pada batas $100\%$ daya dan kecepatan maksimum katalog.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan umum insinyur proses dan cara menghindarinya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali jebakan klasik dalam penerapan teori fisika pemotongan di pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jebakan klasik dalam penerapan teori fisika pemotongan di pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Kesalahan umum insinyur proses dan cara menghindarinya.</li><li>Alur verifikasi teknis: Tinjau ulang asumsi dasar setiap kali hasil lapangan menyimpang dari prediksi; kemudian Bangun basis data parameter terkalibrasi internal pabrik.</li><li>Langkah penentuan akhir: Bangun basis data parameter terkalibrasi internal pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jebakan tersering meliputi mengabaikan size effect, memakai rpm sama untuk semua diameter, membiarkan chatter, melupakan keausan pahat terhadap daya, serta tidak mendokumentasikan parameter berhasil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau ulang asumsi dasar setiap kali hasil lapangan menyimpang dari prediksi; 2. Gunakan data serpih dan pola aus sebagai bukti diagnostik; 3. Bangun basis data parameter terkalibrasi internal pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang insinyur memotong baja baru dengan $a_p$ sangat kecil $0{,}05\text{ mm}$ namun bingung mengapa gaya spesifik jauh lebih tinggi dari tabel. Konsep mana yang terlupa? <em>Kunci singkat:</em> Efek ukuran (size effect / plowing force) akibat rasio $t_0 / r_e$ terlalu kecil. <em>Latihan:</em> Sebutkan $1$ kesalahan umum terkait penentuan sudut rake pada besi cor.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rangkuman kesalahan konseptual tanpa membahas prosedur audit manajemen mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Daftar periksa pemilihan parameter awal untuk proyek baru</em> utuh, parameter di sini diteruskan ke <em>Penutup Buku 74 dan pengantar menuju pemrograman serta otomasi CNC</em>. <em>Sumber:</em> Knight, W. A., &amp; Boothroyd, G. (2005). <em>Fundamentals of Metal Machining and Machine Tools</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan teori fisika pemotongan padahal kesalahan berasal dari pencekaman longgar atau salah konversi satuan.</p>

  </details>

  <details>
  <summary><h3>E. Penutup Buku 74 dan pengantar menuju pemrograman serta otomasi CNC</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengakhiri pembahasan fisika ujung pahat dan menjembatani pembaca ke teknologi CNC modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengakhiri pembahasan fisika ujung pahat dan menjembatani pembaca ke teknologi CNC modern.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Penutup Buku 74 dan pengantar menuju pemrograman serta otomasi CNC.</li><li>Alur verifikasi teknis: Simpan lembar contekan rumus dan contoh perhitungan teruji; kemudian Lanjutkan ke penguasaan kode G/M, offset, dan optimasi lintasan CAM.</li><li>Langkah penentuan akhir: Lanjutkan ke penguasaan kode G/M, offset, dan optimasi lintasan CAM.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguasai geometri pahat, gaya potong, daya, suhu, umur pahat, dan dinamika chatter menjadikan pembaca siap merancang lintasan alat serta parameter CAM cerdas pada mesin CNC di buku-buku berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan lembar contekan rumus dan contoh perhitungan teruji; 2. Terapkan evaluasi biaya Gilbert pada komponen bervolume besar; 3. Lanjutkan ke penguasaan kode G/M, offset, dan optimasi lintasan CAM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang programmer CAM ingin menaikkan produktivitas kantong dalam tanpa menaikkan panas dan keausan, tiga prinsip apa dari Buku 74 yang langsung dipakai? <em>Kunci singkat:</em> Memanfaatkan $a_p$ besar dengan $a_e$ kecil (HSM), kompensasi chip thinning, dan pemilihan rpm pada zona stabilitas bebas chatter. <em>Latihan:</em> Bagaimana pemahaman $P_c$ membantu mencegah spindel overload saat menjalankan program CAM baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 74 (*Fisika Pemotongan*) dan menyiapkan transisi ke buku pemrograman CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kesalahan umum insinyur proses dan cara menghindarinya</em> dan mendasari keputusan pada <em>Lampiran evaluasi komprehensif lintas bab untuk pembaca</em>. <em>Sumber:</em> Stephenson, D. A., &amp; Agapiou, J. S. (2016). <em>Metal Cutting Theory and Practice</em> (3rd ed.). CRC Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perangkat lunak CAM dapat menggantikan pemahaman insinyur tentang batas gaya, panas, dan umur pahat.</p>

  </details>

  <details>
  <summary><h3>F. Lampiran evaluasi komprehensif lintas bab untuk pembaca</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguji penguasaan terpadu seluruh perhitungan utama di dalam satu soal integrasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji penguasaan terpadu seluruh perhitungan utama di dalam satu soal integrasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lingkup konsep: Lampiran evaluasi komprehensif lintas bab untuk pembaca.</li><li>Alur verifikasi teknis: Hitung $n$ dan $MRR$ dari data geometri; kemudian Evaluasi kelayakan daya motor serta prediksi umur pahat $T$.</li><li>Langkah penentuan akhir: Evaluasi kelayakan daya motor serta prediksi umur pahat $T$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi terpadu menggabungkan kecepatan potong, rasio serpih, sudut bidang geser, gaya/daya potong, energi spesifik, serta estimasi umur pahat Taylor untuk memastikan kesiapan aplikasi nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $n$ dan $MRR$ dari data geometri; 2. Hitung $\phi$ dan $P_c$ dari data serpih dan $k_c$; 3. Evaluasi kelayakan daya motor serta prediksi umur pahat $T$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data uji bubut: $D = 50\text{ mm}$, $v_c = 150\text{ m/menit}$, $f = 0{,}20\text{ mm/put}$, $a_p = 2{,}0\text{ mm}$, $k_c = 2.000\text{ MPa}$, $\eta = 0{,}80$. Hitung $n$, $MRR$, dan daya motor bruto $P_m$. <em>Kunci singkat:</em> $n \approx 955\text{ rpm}$; $MRR = 60\text{ cm}^3/\text{menit}$; $P_c = 2{,}0\text{ kW}$; $P_m = 2{,}5\text{ kW}$. <em>Latihan:</em> Jika $v_c$ dinaikkan ke $180\text{ m/menit}$ ($n_{Taylor} = 0{,}25$), berapa persen umur pahat berkurang?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup lampiran ini memadukan seluruh persamaan inti Buku 74 sebagai uji kesiapan akhir pembaca.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Penutup Buku 74 dan pengantar menuju pemrograman serta otomasi CNC</em> ke tahap perancangan akhir. <em>Sumber:</em> Groover, M. P. (2010). <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (4th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung setiap besaran secara terpisah tanpa mengecek apakah total daya dan gaya berada dalam batas aman mesin.</p>

  </details>

</details>

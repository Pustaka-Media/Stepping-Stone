<h1>Pecahan Lanjut: Representasi Bilangan dan Konvergen</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> pecahan lanjut sederhana sebagai representasi bilangan real, algoritma Euclid pembentuk hasil bagi parsial, barisan konvergen beserta rumus rekursif dan identitas determinan, pola selang bersarang konvergen genap dan ganjil, ekspansi tak berhingga akar dua dan akar tiga, serta konvensi bilangan negatif dan nol. Pembuktian sifat hampiran terbaik dan perbandingan galat relatif diserahkan ke <em>Blueprint Buku 25</em>, sedangkan Teorema Dirichlet dan prinsip sangkar burung diserahkan ke <em>Blueprint Buku 26</em>.</p>

<p><strong>Rujukan Utama:</strong> Hardy &amp; Wright (2008); Niven, Zuckerman, &amp; Montgomery (1991); Khinchin (1997); Rosen (2011).</p>

<details>
<summary><h2>Bab 1: Gagasan pecahan lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan pecahan lanjut sederhana sebagai representasi bertingkat bilangan real serta cara membacanya sebelum masuk ke algoritma Euclid sistematis.</p>
  <details>
  <summary><h3>A. Penulisan bertingkat bilangan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Sudut pandang: pecahan lanjut sebagai rekaman pembagian berulang yang mengurai struktur pecahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu mengubah bilangan rasional positif menjadi pecahan lanjut berhingga. Peserta didik dapat membaca kembali urutan hasil bagi sebagai konvergen.</p>
  <h4>Poin bahasan</h4><p>Kosakata: hasil bagi, sisa, pecahan lanjut, konvergen. Kalimat kunci: setiap sisa menjadi pembagi pada langkah berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut berhingga ditulis [a0; a1, ..., an], dengan ai bilangan bulat positif untuk i paling besar satu. Pada contoh ini, urutan tersebut berakhir saat sisa pembagian nol (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pembagian x = qy + r, catat q lalu lanjutkan dengan y dibagi r. Konvergen dibentuk bertahap memakai C0 = a0/1 dan Ck = (ak pk-1 + pk-2)/(ak qk-1 + qk-2), dengan awal yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>13 = 1×8 + 5; 8 = 1×5 + 3; 5 = 1×3 + 2; 3 = 1×2 + 1; 2 = 2×1 + 0, sehingga 13/8 = [1; 1, 1, 1, 2]. Konvergennya C0 = 1/1, C1 = 2/1, C2 = 3/2, C3 = 5/3, C4 = 13/8.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup bilangan rasional positif dan algoritma pembagian sampai sisa nol. Sifat pendekatan untuk bilangan irasional tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Urutan hasil bagi menjadi dasar algoritma pembentukan pada Bab 2. Konvergen menyediakan pemeriksaan tambahan atas pencatatan pembagian.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah berhenti ketika sisa pertama muncul, bukan ketika sisa nol. Kekeliruan itu menghilangkan suku lanjutan dan mengubah nilai pecahan.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Sudut pandang: contoh kasus sebagai latihan membaca perubahan hasil bagi ketika sisa mengecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menelusuri satu pecahan dari pembagian pertama sampai pembagian terakhir. Peserta didik mengenali posisi tanda pemisah dalam notasi pecahan lanjut.</p>
  <h4>Poin bahasan</h4><p>Kosakata: suku awal, suku lanjutan, notasi bertitik koma, rantai sisa. Kalimat pengarah: nilai suku ditentukan oleh hasil bagi, bukan oleh sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi [a0; a1, ..., an] memisahkan suku awal a0 dari suku berikutnya dengan titik koma. Tiap suku lanjutan berasal dari hasil bagi pada tahap pembagian berikutnya (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika pembagian berulang menghasilkan q0, q1, ..., qn, tulis [q0; q1, ..., qn]. Nilai notasi dapat dihitung dari belakang dengan xk = qk + 1/xk+1.</p>
  <h4>Contoh &amp; latihan</h4><p>19 = 2×7 + 5; 7 = 1×5 + 2; 5 = 2×2 + 1; 2 = 2×1 + 0, jadi 19/7 = [2; 1, 2, 2]. Konvergennya C0 = 2/1, C1 = 3/1, C2 = 8/3, C3 = 19/7.</p>
  <h4>Batas Cakupan</h4><p>Contoh berfokus pada pembacaan satu pecahan positif, bukan pembuktian keunikan representasi. Pecahan negatif dan perluasan notasinya dikesampingkan.</p>
  <h4>Keterkaitan</h4><p>Pembacaan suku dari rantai hasil bagi mengantar peserta didik ke kegiatan pemeriksaan hasil pada subbab C. Penghitungan dari belakang menjadi cara verifikasi alternatif.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menulis sisa sebagai suku pecahan lanjut. Suku yang benar adalah hasil bagi pada setiap tahap.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Sudut pandang: pemeriksaan sebagai pengujian konsistensi antara pembagian dan nilai pecahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menguji apakah daftar hasil bagi merekonstruksi pecahan asal. Peserta didik membandingkan hasil pembagian dengan konvergen terakhir.</p>
  <h4>Poin bahasan</h4><p>Kosakata: rekonstruksi, verifikasi, pembilang, penyebut. Kalimat kerja: hasil akhir harus kembali tepat ke pecahan semula.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi adalah pemeriksaan ulang representasi dengan menghitung nilai notasi atau mencocokkan konvergen terakhir. Untuk pecahan rasional, kesamaan nilai dapat diuji melalui perkalian silang (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk a/b dan c/d dengan penyebut positif, kesamaan berlaku tepat ketika ad = bc. Pecahan lanjut dapat dievaluasi dari belakang memakai xk = ak + 1/xk+1.</p>
  <h4>Contoh &amp; latihan</h4><p>23 = 2×9 + 5; 9 = 1×5 + 4; 5 = 1×4 + 1; 4 = 4×1 + 0, sehingga 23/9 = [2; 1, 1, 4]. Konvergennya C0 = 2/1, C1 = 3/1, C2 = 5/2, C3 = 23/9; pemeriksaan akhir memberi 23×9 = 9×23.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dibatasi pada kesamaan aritmetis dan tidak menilai mutu pendekatan konvergen. Tidak dibahas perangkat lunak atau pembulatan desimal.</p>
  <h4>Keterkaitan</h4><p>Teknik verifikasi ini melengkapi prosedur pembentukan pada subbab A dan B. Hasil yang lolos pemeriksaan dapat dirangkum pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencocokkan pembilang saja bukan bukti kesamaan pecahan. Penyebut juga harus terlibat dalam pemeriksaan silang.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Sudut pandang: simpulan sebagai rangkuman pola aritmetika yang didukung contoh, bukan klaim di luar cakupan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menyatakan hubungan antara pembagian berulang dan pecahan lanjut. Peserta didik menyusun kesimpulan dengan bukti berupa sisa terakhir dan konvergen.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pola, simpulan, terminasi, bukti hitung. Kalimat simpulan: rantai berakhir ketika pembagiannya mencapai sisa nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam algoritma pembagian untuk pecahan rasional positif, rangkaian hasil bagi membentuk notasi pecahan lanjut berhingga. Konvergen terakhir menyatakan kembali pecahan asal (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas pembagian n = qd + r mempertahankan nilai melalui penggantian n/d = q + r/d. Pengulangan hingga r = 0 menghasilkan representasi berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>29 = 2×11 + 7; 11 = 1×7 + 4; 7 = 1×4 + 3; 4 = 1×3 + 1; 3 = 3×1 + 0, maka 29/11 = [2; 1, 1, 1, 3]. Konvergennya C0 = 2/1, C1 = 3/1, C2 = 5/2, C3 = 8/3, C4 = 29/11.</p>
  <h4>Batas Cakupan</h4><p>Simpulan hanya berlaku dalam kerangka bilangan rasional positif yang diproses dengan pembagian bersisa. Klaim tentang representasi tak berhingga tidak ditarik.</p>
  <h4>Keterkaitan</h4><p>Rangkuman ini memberi landasan konseptual bagi latihan mandiri pada subbab E. Peserta didik dapat memakai pola yang sama tanpa menghafal contoh.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap daftar hasil bagi pasti benar tanpa mengecek rantai sisanya melemahkan simpulan. Pastikan setiap identitas pembagian terpenuhi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Sudut pandang: latihan sebagai penerapan mandiri dengan pencatatan terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menyelesaikan pembagian berulang secara runtut dan menuliskan seluruh konvergen. Peserta didik membedakan pekerjaan hitung dari pemeriksaan hasil.</p>
  <h4>Poin bahasan</h4><p>Kosakata: lembar kerja, urutan operasi, tabel sisa, konvergen bertahap. Kalimat instruksi: isi satu baris untuk setiap pembagian sebelum merangkum hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan pembentukan meminta peserta didik memperoleh suku pecahan lanjut dari hasil bagi dan menyusun nilai konvergen yang bersesuaian. Urutan pencatatan membantu menemukan kekeliruan lokal (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan n = qd + r secara berulang, lalu tulis suku q sesuai urutannya. Untuk konvergen, awali dengan C0 = a0/1 dan evaluasi suku berikutnya memakai relasi pecahan lanjut.</p>
  <h4>Contoh &amp; latihan</h4><p>31 = 2×13 + 5; 13 = 2×5 + 3; 5 = 1×3 + 2; 3 = 1×2 + 1; 2 = 2×1 + 0, sehingga 31/13 = [2; 2, 1, 1, 2]. Konvergennya C0 = 2/1, C1 = 5/2, C2 = 7/3, C3 = 12/5, C4 = 31/13.</p>
  <h4>Batas Cakupan</h4><p>Tugas ini menilai pembentukan dan pencatatan nilai rasional saja. Pembahasan strategi mencari aproksimasi tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Keterampilan tabel sisa dapat digunakan dalam algoritma umum pada Bab 2. Urutan konvergen akan kembali dipakai sebagai alat kontrol pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menyalin sisa ke kolom hasil bagi menyebabkan urutan yang keliru. Periksa kembali setiap baris dengan mengalikan hasil bagi dan pembagi.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Sudut pandang: konvergen sebagai jejak nilai antara yang berujung pada pecahan asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menguji konvergen terakhir dan menemukan tahap pertama yang tidak konsisten. Peserta didik menjelaskan fungsi tiap konvergen secara aritmetis.</p>
  <h4>Poin bahasan</h4><p>Kosakata: jejak antara, rekursi, konsistensi, pemeriksaan terminal. Kalimat penuntun: telusuri nilai secara berurutan, jangan hanya melihat hasil terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen adalah pecahan yang diperoleh dengan memotong daftar suku pada posisi tertentu. Pada pecahan lanjut berhingga, pemotongan penuh menghasilkan nilai pecahan yang diberikan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi [a0; a1, ..., an] dari belakang menggunakan x = an, lalu ganti berulang kali dengan ai-1 + 1/x. Nilai akhir mesti sama dengan pecahan input.</p>
  <h4>Contoh &amp; latihan</h4><p>37 = 2×15 + 7; 15 = 2×7 + 1; 7 = 7×1 + 0, jadi 37/15 = [2; 2, 7]. Konvergennya C0 = 2/1, C1 = 5/2, C2 = 37/15.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dibatasi pada daftar konvergen untuk contoh rasional berhingga. Tidak dilakukan perbandingan galat atau klaim tentang konvergen terbaik.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan konvergen menutup pembelajaran Bab 1 dan menghubungkan notasi dengan hitungan konkret. Bab 2 memperluas perhatian pada prosedur pembentukan.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergen pertama harus sama dengan pecahan asal adalah kekeliruan. Hanya konvergen terakhir yang memuat seluruh suku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Algoritma pembentukan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan algoritma pembagian Euclid menjadi barisan hasil bagi parsial bilangan bulat dan menegaskan kondisi berhenti bagi bilangan rasional.</p>
  <details>
  <summary><h3>A. Memakai algoritma pembagian</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Sudut pandang: algoritma sebagai prosedur berulang yang menjaga identitas bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik menerapkan pembagian bersisa untuk menghasilkan semua suku pecahan lanjut. Peserta didik menyajikan prosedur sebagai rangkaian langkah yang dapat diulang.</p>
  <h4>Poin bahasan</h4><p>Kosakata: algoritma, pembagi, kuosien, iterasi. Kalimat prosedural: pindahkan pembagi dan sisa ke posisi baru setelah satu pembagian selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma pembentukan adalah urutan operasi deterministik yang mencatat hasil bagi dan meneruskan sisa. Proses berhenti ketika sisa bernilai nol (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap langkah, tulis u = qv + r dengan 0 ≤ r  kurang dari  v, lalu lanjutkan memakai pasangan v dan r. Suku pecahan lanjut adalah deretan nilai q.</p>
  <h4>Contoh &amp; latihan</h4><p>41 = 2×17 + 7; 17 = 2×7 + 3; 7 = 2×3 + 1; 3 = 3×1 + 0. Hasilnya 41/17 = [2; 2, 2, 3], dengan C0 = 2/1, C1 = 5/2, C2 = 12/5, C3 = 41/17.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ditunjukkan untuk pembilang dan penyebut positif. Penggunaan bilangan bertanda tidak menjadi bagian subbab ini.</p>
  <h4>Keterkaitan</h4><p>Konsistensi prosedur dapat dilihat melalui pemeriksaan contoh pada subbab B. Prinsip pembagian yang sama menjadi landasan subbab-subbbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengubah pasangan pembagi dan sisa sebelum mencatat hasil bagi dapat menggeser seluruh urutan. Catat q terlebih dahulu, baru perbarui pasangan.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Sudut pandang: studi kasus sebagai pembacaan cermat terhadap pergantian sisa yang tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik menafsirkan hasil bagi yang berganti nilai dalam satu rantai pembagian. Peserta didik menghubungkan setiap hasil bagi dengan suku yang tepat.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pergantian sisa, urutan indeks, langkah antara, terminasi. Kalimat fokus: setiap pergantian pasangan harus mengikuti identitas pada baris sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus algoritmik memperlihatkan bagaimana perubahan besar sisa memengaruhi hasil bagi berikutnya. Rantai tetap sah selama setiap baris memenuhi identitas pembagian (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari u = qv + r, pasangan tahap selanjutnya ialah (v, r). Nilai notasi hasil bagi dapat dirakit melalui evaluasi berulang q + 1/x.</p>
  <h4>Contoh &amp; latihan</h4><p>43 = 2×18 + 7; 18 = 2×7 + 4; 7 = 1×4 + 3; 4 = 1×3 + 1; 3 = 3×1 + 0, sehingga 43/18 = [2; 2, 1, 1, 3]. Konvergennya C0 = 2/1, C1 = 5/2, C2 = 7/3, C3 = 12/5, C4 = 43/18.</p>
  <h4>Batas Cakupan</h4><p>Kasus dibatasi pada satu jalur pembagian dengan hasil bagi bulat positif. Tidak dibahas variasi implementasi komputasi.</p>
  <h4>Keterkaitan</h4><p>Kasus ini memperdalam pemakaian algoritma pada subbab A dengan pola hasil bagi yang berubah. Pemeriksaan numeriknya menjadi bekal bagi subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua hasil bagi karena beberapa nilai awal berulang akan merusak representasi. Catat setiap nilai dari barisnya sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Sudut pandang: audit aritmetika untuk mengisolasi baris yang mungkin salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik memeriksa setiap persamaan pembagian dan nilai akhir pecahan lanjut. Peserta didik dapat membedakan kesalahan lokal dari kesalahan notasi.</p>
  <h4>Poin bahasan</h4><p>Kosakata: audit, residu, identitas, nilai terminal. Kalimat pemeriksa: kalikan hasil bagi dengan pembagi, lalu tambahkan sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit algoritma adalah verifikasi semua identitas pembagian, bukan sekadar mengecek jawaban akhir. Pemeriksaan bertahap membantu menemukan letak kesalahan pencatatan (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap baris, u - qv = r dan sisa harus paling kecil dari v. Setelah itu, evaluasi notasi dari belakang untuk mencocokkan pecahan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>47 = 2×19 + 9; 19 = 2×9 + 1; 9 = 9×1 + 0, maka 47/19 = [2; 2, 9]. Konvergennya C0 = 2/1, C1 = 5/2, C2 = 47/19; baris tengah teruji karena 19 - 18 = 1.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan terfokus pada aritmetika bilangan bulat dan evaluasi eksak. Pembulatan kalkulator tidak digunakan sebagai bukti.</p>
  <h4>Keterkaitan</h4><p>Audit yang cermat memberi alasan untuk merumuskan prosedur secara ringkas pada subbab D. Teknik ini juga berguna untuk menilai catatan pada latihan.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa persamaan terakhir saja dapat melewatkan kesalahan yang kebetulan menghasilkan catatan akhir yang tampak masuk akal. Uji setiap baris.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Sudut pandang: merumuskan aturan umum dari rangkaian pembagian yang telah diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik merangkum syarat berhenti dan aturan pembaruan pasangan bilangan. Peserta didik mengemukakan simpulan dengan notasi yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pembaruan pasangan, kondisi berhenti, keluaran, prosedur umum. Kalimat rangkuman: hasil bagi dicatat sebelum sisa menjadi masukan berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma pembagian berulang menghasilkan suku pecahan lanjut dari hasil bagi berturutan. Untuk masukan rasional positif, langkah berakhir pada sisa nol (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan pasangan (n, d); selama d bukan nol, hitung n = qd + r, catat q, lalu tetapkan (n, d) menjadi (d, r).</p>
  <h4>Contoh &amp; latihan</h4><p>53 = 2×21 + 11; 21 = 1×11 + 10; 11 = 1×10 + 1; 10 = 10×1 + 0, sehingga 53/21 = [2; 1, 1, 10]. Konvergennya C0 = 2/1, C1 = 3/1, C2 = 5/2, C3 = 53/21.</p>
  <h4>Batas Cakupan</h4><p>Simpulan berkenaan dengan pembentukan pecahan lanjut berhingga, bukan sifat kualitas pendekatan. Masukan nol dan bilangan negatif tidak ditelaah.</p>
  <h4>Keterkaitan</h4><p>Aturan umum merangkum contoh kasus sebelumnya dan memudahkan pemeriksaan proses pada subbab E. Pemahaman kondisi berhenti mencegah iterasi yang tidak perlu.</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri proses ketika hasil bagi bernilai satu bukan aturan berhenti. Proses berakhir saat sisa pembagian sama dengan nol.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Sudut pandang: pembacaan konvergen sebagai uji silang atas daftar hasil bagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik menghitung konvergen dari daftar suku dan mencocokkan yang terakhir dengan pecahan awal. Peserta didik mengidentifikasi konvergen yang belum memuat seluruh daftar.</p>
  <h4>Poin bahasan</h4><p>Kosakata: potongan suku, nilai parsial, pencocokan, daftar lengkap. Kalimat penjelas: penambahan suku mengubah pecahan yang sedang dievaluasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ke-k adalah nilai pecahan lanjut yang memakai suku dari awal sampai posisi k. Konvergen terakhir pada daftar berhingga merepresentasikan bilangan masukan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung berturut-turut dengan relasi p_k = a_k p_k-1 + p_k-2 dan q_k = a_k q_k-1 + q_k-2, memakai p-2 = 0, p-1 = 1, q-2 = 1, q-1 = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>59 = 2×23 + 13; 23 = 1×13 + 10; 13 = 1×10 + 3; 10 = 3×3 + 1; 3 = 3×1 + 0, jadi 59/23 = [2; 1, 1, 3, 3]. Konvergennya C0 = 2/1, C1 = 3/1, C2 = 5/2, C3 = 18/7, C4 = 59/23.</p>
  <h4>Batas Cakupan</h4><p>Relasi digunakan untuk konvergen dari pecahan lanjut hingga dengan koefisien bulat positif. Konvergen bagi perluasan tak berhingga tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menyatukan pembentukan hasil bagi dengan perhitungan pecahan bertahap. Bab 3 kemudian menempatkan representasi berhingga dalam konteks bilangan rasional.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan indeks pada nilai awal rekursi dapat menggeser semua pembilang dan penyebut. Tetapkan kondisi awal sebelum menghitung suku berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pecahan lanjut berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sifat unik dan ambiguitas kecil pada ujung pecahan lanjut berhingga milik bilangan rasional positif.</p>
  <details>
  <summary><h3>A. Bilangan rasional</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Sudut pandang: bilangan rasional sebagai bilangan yang dapat diproses melalui pembagian bersisa hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik menghubungkan bentuk a/b dengan pecahan lanjut berhingga. Peserta didik menunjukkan hubungan itu melalui hasil bagi dan konvergen.</p>
  <h4>Poin bahasan</h4><p>Kosakata: rasional, pembagian bersisa, representasi berhingga, pecahan asal. Kalimat konsep: pembilang dan penyebut menjadi masukan bagi algoritma.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan rasional adalah hasil bagi dua bilangan bulat dengan penyebut bukan nol. Untuk pecahan positif dalam bahasan ini, pembagian berulang memberi daftar hasil bagi yang berakhir (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan n = qd + r, dengan sisa yang memenuhi 0 ≤ r  kurang dari  d, lalu ulangi pada pasangan d dan r. Pecahan lanjut terbentuk dari urutan q.</p>
  <h4>Contoh &amp; latihan</h4><p>61 = 2×25 + 11; 25 = 2×11 + 3; 11 = 3×3 + 2; 3 = 1×2 + 1; 2 = 2×1 + 0, sehingga 61/25 = [2; 2, 3, 1, 2]. Konvergennya C0 = 2/1, C1 = 5/2, C2 = 17/7, C3 = 22/9, C4 = 61/25.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menangani bilangan rasional positif dan representasi berhingga. Bilangan irasional serta persoalan pendekatannya berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Hubungan rasional dan pembagian menjadi landasan studi kasus pada subbab B. Nilai konvergen menyediakan cara menunjukkan kesetaraan representasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira bentuk a/b sudah otomatis menjadi pecahan lanjut berarti melewatkan proses hasil bagi. Representasi lanjut memerlukan penguraian bertahap.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008). Sudut pandang: contoh sebagai ilustrasi perubahan skala sisa dalam penguraian rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik menguraikan pecahan rasional yang memiliki hasil bagi antara lebih besar dari satu. Peserta didik menelusuri hubungan antara tiap sisa dan suku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Kosakata: sisa kecil, hasil bagi bertingkat, rekonstruksi, tahap akhir. Kalimat pengamatan: hasil bagi besar dapat muncul ketika pembagi relatif kecil terhadap sisa sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut berhingga menyajikan nilai rasional melalui penjumlahan berulang dengan kebalikan dari bagian berikutnya. Algoritma pembagian menentukan suku-sukunya secara sistematis (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi bersarang memakai x_n = a_n dan x_k = a_k + 1/x_k+1 untuk k yang bergerak mundur. Nilai akhirnya harus sama dengan pecahan yang diuraikan.</p>
  <h4>Contoh &amp; latihan</h4><p>67 = 2×29 + 9; 29 = 3×9 + 2; 9 = 4×2 + 1; 2 = 2×1 + 0, maka 67/29 = [2; 3, 4, 2]. Konvergennya C0 = 2/1, C1 = 7/3, C2 = 30/13, C3 = 67/29.</p>
  <h4>Batas Cakupan</h4><p>Contoh tidak dimaksudkan sebagai aturan bahwa hasil bagi harus kecil atau seragam. Pembahasan tetap pada bilangan rasional positif.</p>
  <h4>Keterkaitan</h4><p>Rantai sisa pada contoh ini menerapkan definisi subbab A dengan variasi nilai hasil bagi. Keterampilan memeriksa tiap baris dikembangkan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil bagi empat pada baris ketiga sebagai anomali dan menggantinya dengan nilai lain merupakan kesalahan. Nilainya ditentukan tepat oleh pembagian 9 oleh 2.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991). Sudut pandang: pemeriksaan berlapis dari identitas lokal sampai kesamaan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik memvalidasi setiap baris pembagian serta seluruh daftar konvergen. Peserta didik menguraikan alasan hasil akhir cocok dengan pecahan semula.</p>
  <h4>Poin bahasan</h4><p>Kosakata: validasi berlapis, identitas lokal, kesamaan global, rangkaian lengkap. Kalimat evaluasi: kebenaran akhir bertumpu pada langkah-langkah yang benar.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil pecahan lanjut terverifikasi bila pembagian pembentuknya sah dan evaluasi notasinya menghasilkan kembali pecahan input. Dua pemeriksaan itu menilai bagian yang berbeda (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa u = qv + r pada tiap tahap, kemudian gunakan relasi konvergen p_k = a_k p_k-1 + p_k-2 dan q_k = a_k q_k-1 + q_k-2.</p>
  <h4>Contoh &amp; latihan</h4><p>71 = 2×27 + 17; 27 = 1×17 + 10; 17 = 1×10 + 7; 10 = 1×7 + 3; 7 = 2×3 + 1; 3 = 3×1 + 0. Maka 71/27 = [2; 1, 1, 1, 2, 3], dengan C0 = 2/1, C1 = 3/1, C2 = 5/2, C3 = 8/3, C4 = 21/8, C5 = 71/27.</p>
  <h4>Batas Cakupan</h4><p>Validasi diarahkan pada ketepatan hitung, bukan pada pemeringkatan kualitas konvergen. Tidak digunakan pendekatan desimal.</p>
  <h4>Keterkaitan</h4><p>Dua lapis validasi menghubungkan prosedur pembagian Bab 2 dengan gagasan bilangan rasional pada subbab A. Keduanya dapat diterapkan kembali saat menyusun ringkasan.</p>
  <h4>Kesalahan umum</h4><p>Melihat kecocokan pecahan akhir tanpa menguji baris antara tidak memastikan prosedur bebas kesalahan. Audit lokal tetap diperlukan.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997). Sudut pandang: simpulan konseptual yang merangkum keluaran algoritma dan pembuktiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik menyimpulkan bagaimana pecahan rasional dituliskan sebagai pecahan lanjut berhingga. Peserta didik menyertakan kondisi penghentian dan pemeriksaan nilai.</p>
  <h4>Poin bahasan</h4><p>Kosakata: rangkuman konsep, keluaran berhingga, kondisi terminal, kesetaraan nilai. Kalimat simpulan: daftar lengkap berasal dari pembagian sampai sisa lenyap.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut berhingga adalah ekspresi bersarang dengan jumlah suku terbatas. Untuk contoh rasional positif, algoritma pembagian menghasilkan ekspresi semacam itu dan konvergen terakhir mengembalikan nilai awal (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian n = qd + r mempertahankan bentuk n/d = q + r/d. Mengulang penggantian pada sisa menghasilkan bentuk bersarang dengan suku hasil bagi.</p>
  <h4>Contoh &amp; latihan</h4><p>73 = 2×31 + 11; 31 = 2×11 + 9; 11 = 1×9 + 2; 9 = 4×2 + 1; 2 = 2×1 + 0, jadi 73/31 = [2; 2, 1, 4, 2]. Konvergennya C0 = 2/1, C1 = 5/2, C2 = 7/3, C3 = 33/14, C4 = 73/31.</p>
  <h4>Batas Cakupan</h4><p>Simpulan tidak memperluas pembahasan ke pecahan lanjut tak berhingga atau teorema aproksimasi. Fokusnya representasi rasional dan pembuktian aritmetis.</p>
  <h4>Keterkaitan</h4><p>Simpulan menyatukan definisi, algoritma, dan pemeriksaan dari tiga bab. Subbab E mengajak peserta didik mencatat hasil dengan format yang dapat ditinjau ulang.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa banyak suku selalu sama untuk semua pecahan tidak didukung prosedur. Panjang daftar bergantung pada rantai pembagian masukan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011). Sudut pandang: pencatatan sebagai dokumentasi matematis yang memudahkan peninjauan dan komunikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik menyajikan pecahan, hasil bagi, sisa, dan konvergen dalam urutan yang terbaca. Peserta didik menyiapkan catatan yang memungkinkan pemeriksaan oleh orang lain.</p>
  <h4>Poin bahasan</h4><p>Kosakata: dokumentasi, kolom, urutan suku, catatan verifikasi. Kalimat penyajian: setiap angka harus memiliki tempat dan peran yang jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil adalah representasi tertulis yang memisahkan masukan, identitas pembagian, daftar suku, dan konvergen. Susunan ini membuat alur perhitungan dapat ditelusuri (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format pencatatan dapat memuat baris n_i = q_i d_i + r_i, lalu daftar [q0; q1, ..., qn]. Lengkapi dengan konvergen yang dihitung dari relasi pembilang dan penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>79 = 2×33 + 13; 33 = 2×13 + 7; 13 = 1×7 + 6; 7 = 1×6 + 1; 6 = 6×1 + 0. Catat 79/33 = [2; 2, 1, 1, 6] beserta C0 = 2/1, C1 = 5/2, C2 = 7/3, C3 = 12/5, C4 = 79/33.</p>
  <h4>Batas Cakupan</h4><p>Format ini mengatur penyajian hitungan eksak dan tidak menetapkan tata letak khusus untuk perangkat tertentu. Penjelasan panjang tentang pembuktian umum tidak diperlukan.</p>
  <h4>Keterkaitan</h4><p>Pencatatan tertib merangkum keterampilan algoritmik Bab 2 dan pemeriksaan Bab 3. Catatan yang lengkap juga dapat digunakan sebagai bahan latihan ulang.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan hasil bagi tanpa memasangkan sisa membuat pembaca sulit menguji proses. Pisahkan angka berdasarkan fungsi matematisnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Konvergen dan urutannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan barisan konvergen C_k = p_k/q_k dari potongan awal pecahan lanjut dan urutan kedekatannya terhadap nilai asli.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008), tentang pecahan lanjut rasional. Fokusnya ialah membaca konvergen dari pembagian Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah 83/35 menjadi pecahan lanjut dan menata konvergennya menurut indeks.</p>
  <h4>Poin bahasan</h4><p>Urutan hasil dimulai dari 2/1, lalu 5/2, 7/3, 19/8, dan berakhir pada 83/35.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ke-n adalah pecahan yang diperoleh dengan menghentikan pecahan lanjut setelah suku ke-n (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian berulang memberi 83=2×35+13; 35=2×13+9; 13=1×9+4; 9=2×4+1; 4=4×1+0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 83/35 diperoleh [2; 2, 1, 2, 4], dengan C0=2/1, C1=5/2, C2=7/3, C3=19/8, dan C4=83/35.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pecahan rasional positif dan algoritma Euclid, bukan penaksiran bilangan irasional.</p>
  <h4>Keterkaitan</h4><p>Sisa pembagian yang makin kecil menyediakan koefisien untuk urutan konvergen pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Jangan menulis sisa 13 sebagai koefisien berikutnya; koefisiennya adalah hasil bagi 2.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991), untuk dasar teori bilangan. Pemeriksaan silang dilakukan melalui hasil bagi dan daftar konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah koefisien dan konvergen yang tercatat cocok dengan 89/34.</p>
  <h4>Poin bahasan</h4><p>Panjang daftar konvergen mengikuti banyaknya koefisien setelah suku awal, dengan indeks mulai dari nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan hasil berarti mencocokkan pecahan lanjut, rantai sisa, dan nilai akhir secara konsisten (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rantai hasil baginya ialah 2, 1, 1, 1, 1, 1, 1, 2; sisa berurutan ialah 21, 13, 8, 5, 3, 2, 1, 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 89/34, daftar konvergen ialah C0=2/1, C1=3/1, C2=5/2, C3=8/3, C4=13/5, C5=21/8, C6=34/13, dan C7=89/34.</p>
  <h4>Batas Cakupan</h4><p>Uji ini memastikan representasi hingga tepat, tetapi tidak membahas galat pendekatan terhadap bilangan tak rasional.</p>
  <h4>Keterkaitan</h4><p>Pencocokan nilai akhir menjadi landasan untuk merumuskan hubungan rekursif di bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah melewatkan C1=3/1 karena nilainya bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997), sebagai pengantar pecahan lanjut. Kesimpulan ditarik dari pola koefisien dan penutupan algoritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan representasi pecahan lanjut 97/38 beserta konvergen akhirnya.</p>
  <h4>Poin bahasan</h4><p>Koefisien besar di bagian akhir dapat muncul dari hasil bagi Euclid dan tidak boleh dipecah sembarangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi kanonis hingga berakhir ketika sisa pembagian menjadi nol (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pembagian ialah 97=2×38+21; 38=1×21+17; 21=1×17+4; 17=4×4+1; 4=4×1+0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan [2; 1, 1, 4, 4], konvergennya berturut-turut C0=2/1, C1=3/1, C2=5/2, C3=23/9, dan C4=97/38.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan hanya mencakup representasi sederhana dari pecahan positif yang diberikan.</p>
  <h4>Keterkaitan</h4><p>Suku akhir 4 memperlihatkan mengapa pemeriksaan sisa penting sebelum menyusun rekurensi umum.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan koefisien 4 yang muncul dua kali dengan satu koefisien 8.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011), untuk notasi dan penalaran diskret. Pencatatan terstruktur membantu menemukan kekeliruan indeks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyajikan ringkasan pembagian dan konvergen 101/41 secara tertib.</p>
  <h4>Poin bahasan</h4><p>Tabel kerja sebaiknya memisahkan hasil bagi, sisa, indeks, dan nilai konvergen.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan konvergen adalah rekaman berurutan pecahan parsial dari suatu pecahan lanjut (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari 101=2×41+19, 41=2×19+3, 19=6×3+1, dan 3=3×1+0 diperoleh koefisien [2; 2, 6, 3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 101/41, catat C0=2/1, C1=5/2, C2=32/13, lalu C3=101/41.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan ini tidak membandingkan mutu pendekatan antarpecahan.</p>
  <h4>Keterkaitan</h4><p>Susunan indeks yang jelas akan dipakai untuk menghitung konvergen melalui rumus rekursif.</p>
  <h4>Kesalahan umum</h4><p>Hindari menyalin 32/13 sebagai 32/12; penyebutnya harus mengikuti pembentukan konvergen.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008), tentang algoritma pecahan lanjut. Latihan menekankan pembentukan koefisien dari hasil bagi berturut-turut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun representasi 103/39 tanpa mengandalkan daftar jawaban konvergen terlebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Kerjakan pembagian dari pasangan pembilang dan penyebut, lalu gunakan pembagi sebelumnya sebagai bilangan yang dibagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien pecahan lanjut adalah hasil bagi bulat pada setiap tahap algoritma Euclid (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkahnya 103=2×39+25; 39=1×25+14; 25=1×14+11; 14=1×11+3; 11=3×3+2; 3=1×2+1; 2=2×1+0.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil [2; 1, 1, 1, 3, 1, 2] memberi C0=2/1, C1=3/1, C2=5/2, C3=8/3, C4=29/11, C5=37/14, dan C6=103/39.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini membatasi diri pada satu bilangan rasional dan tidak menggeneralisasi algoritma ke bilangan negatif.</p>
  <h4>Keterkaitan</h4><p>Urutan kerja ini menyiapkan penggunaan pembilang dan penyebut konvergen secara rekursif.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai 3 sebagai hasil bagi pada langkah 3=1×2+1; hasil baginya 1 dan sisanya 1.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991), mengenai sifat bilangan rasional. Kasus singkat ini menyoroti penutupan cepat algoritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa tiga konvergen untuk pecahan 107/43 dan mengonfirmasi hasil akhirnya.</p>
  <h4>Poin bahasan</h4><p>Koefisien terakhir yang besar tidak berarti urutan konvergen harus panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen terakhir mereproduksi pecahan asal setelah seluruh koefisien digunakan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian 107=2×43+21, 43=2×21+1, dan 21=21×1+0 menghasilkan [2; 2, 21].</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai parsialnya C0=2/1, C1=5/2, dan C2=107/43.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya memeriksa bentuk hingga, bukan pola konvergensi tak hingga.</p>
  <h4>Keterkaitan</h4><p>Kasus ringkas ini dapat dipakai untuk menguji rumus rekursif dengan sedikit tahap.</p>
  <h4>Kesalahan umum</h4><p>Jangan berhenti pada C1=5/2; pecahan asal baru muncul setelah koefisien 21 digunakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rumus rekursif konvergen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dan mempraktikkan rumus rekursif dua langkah untuk pembilang p_k serta penyebut q_k beserta identitas determinan.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997), tentang struktur konvergen. Contoh ini memperlihatkan pembaruan pembilang dan penyebut secara bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan rumus rekursif pada koefisien pecahan lanjut 109/45.</p>
  <h4>Poin bahasan</h4><p>Setiap koefisien baru menggabungkan dua konvergen sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus rekursif menyatakan konvergen baru melalui koefisien saat ini dan dua nilai terdahulu (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pₙ=aₙpₙ₋₁+pₙ₋₂ dan qₙ=aₙqₙ₋₁+qₙ₋₂, dengan nilai awal p₋₂=0, p₋₁=1, q₋₂=1, q₋₁=0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk [2; 2, 2, 1, 2, 2], urutannya C0=2/1, C1=5/2, C2=12/5, C3=17/7, C4=46/19, dan C5=109/45.</p>
  <h4>Batas Cakupan</h4><p>Rumus diterapkan pada koefisien pecahan lanjut sederhana, bukan pada bentuk bersarang dengan tanda negatif.</p>
  <h4>Keterkaitan</h4><p>Nilai C5 yang sama dengan 109/45 memvalidasi hasil algoritma Euclid Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai koefisien berikutnya untuk menghitung indeks sebelumnya.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011), untuk relasi rekursif dan induksi. Pemeriksaan dilakukan pada setiap pembilang serta penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi apakah konvergen 113/47 konsisten dengan koefisiennya.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan berpasangan pada pembilang dan penyebut mencegah kesalahan yang tampak benar pada satu sisi saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian rekursif berarti setiap nilai memenuhi aturan pembaruan dengan indeks yang sama (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koefisien 2, 2, 2, 9, pasangan konvergen diperbarui dengan rumus pₙ=aₙpₙ₋₁+pₙ₋₂ dan qₙ=aₙqₙ₋₁+qₙ₋₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan menghasilkan C0=2/1, C1=5/2, C2=12/5, lalu C3=113/47 untuk [2; 2, 2, 9].</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak membuktikan batas galat atau sifat pendekatan terbaik.</p>
  <h4>Keterkaitan</h4><p>Kecocokan akhir memberi uji balik terhadap hasil pembagian 113=2×47+19.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung penyebut dengan koefisien lama setelah pembilang memakai koefisien baru.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008), mengenai konvergen pecahan lanjut. Kesimpulan menekankan pengaruh koefisien akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa koefisien 25 menghasilkan konvergen terakhir 127/51.</p>
  <h4>Poin bahasan</h4><p>Koefisien besar dapat merangkum sisa kecil pada algoritma Euclid.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen akhir adalah pecahan yang diperoleh setelah koefisien terakhir dimasukkan ke rekurensi (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk [2; 2, 25], langkah akhir memenuhi p₂=25p₁+p₀ dan q₂=25q₁+q₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari C0=2/1 dan C1=5/2 diperoleh C2=(25×5+2)/(25×2+1)=127/51.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan hanya mencakup satu pembaruan terakhir dan tidak membahas aproksimasi pecahan lain.</p>
  <h4>Keterkaitan</h4><p>Pola ini menghubungkan hasil bagi besar dengan bentuk rekursif yang dipakai dalam Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengalikan pembilang 5 dengan 25 tetapi lupa menambahkan pembilang C0.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991), sebagai landasan aritmetika bilangan. Fokusnya adalah menyimpan pasangan rekursif secara rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencatat perubahan konvergen untuk pecahan 131/53.</p>
  <h4>Poin bahasan</h4><p>Kolom pembilang dan penyebut perlu diperbarui serempak pada setiap indeks.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan konvergen adalah pembilang dan penyebut yang terbentuk dari koefisien pecahan lanjut yang sama (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Koefisien [2; 2, 8, 3] memberi pasangan terakhir melalui p₃=3p₂+p₁ dan q₃=3q₂+q₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftarnya C0=2/1, C1=5/2, C2=42/17, C3=131/53; catat pasangan terakhir sebagai 131 dan 53.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan berhenti pada konvergen lengkap dan tidak menambahkan langkah setelah sisa nol.</p>
  <h4>Keterkaitan</h4><p>Rekaman pasangan memudahkan penggunaan nilai sebelumnya pada latihan menghitung konvergen.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan pencatatan yang umum ialah menulis 42/17 sebagai 42/18 karena salah menjumlahkan penyebut.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997), tentang proses pecahan lanjut. Contoh ini memeriksa pembaruan akhir yang sangat singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi hasil untuk 137/55 memakai koefisien [2; 2, 27].</p>
  <h4>Poin bahasan</h4><p>Dua konvergen awal cukup untuk membentuk konvergen terakhir pada contoh ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi konvergen berarti menghitung ulang nilai parsial dan membandingkan pecahan penutup (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembaruan terakhir ialah p₂=27×5+2 dan q₂=27×2+1.</p>
  <h4>Contoh &amp; latihan</h4><p>Maka C0=2/1, C1=5/2, dan C2=137/55, sesuai dengan pecahan yang diuji.</p>
  <h4>Batas Cakupan</h4><p>Contoh tidak memperluas pembahasan ke konvergen bagi pecahan tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Pengecekan ini menjadi jembatan menuju perhitungan banyak konvergen secara sistematis.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai 27 sebagai pengali bagi C0 saja; rekurensi juga menambahkan C0 setelah mengalikan C1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menghitung konvergen</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan langsung konvergen p_k/q_k baik dari atas ke bawah maupun secara bertahap dengan tabel rekursi.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011), untuk prosedur rekursif. Contoh lengkap memperagakan hitungan dari indeks awal hingga akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung semua konvergen dari pecahan lanjut 139/57.</p>
  <h4>Poin bahasan</h4><p>Mulai dari nilai awal, lalu proses koefisien satu demi satu agar indeks tidak tertukar.</p>
  <h4>Definisi &amp; notasi</h4><p>Menghitung konvergen berarti menghasilkan pecahan parsial secara berurutan memakai rekurensi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap koefisien aₙ, hitung pₙ=aₙpₙ₋₁+pₙ₋₂ dan qₙ=aₙqₙ₋₁+qₙ₋₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk [2; 2, 3, 1, 1, 3], diperoleh C0=2/1, C1=5/2, C2=17/7, C3=22/9, C4=39/16, dan C5=139/57.</p>
  <h4>Batas Cakupan</h4><p>Langkah hitung dibatasi pada daftar koefisien yang diberikan, tanpa pembuktian sifat asimtotik.</p>
  <h4>Keterkaitan</h4><p>Nilai akhir menjadi sasaran pemeriksaan bagi seluruh hitungan antara.</p>
  <h4>Kesalahan umum</h4><p>Jangan melewati C3=22/9 saat berpindah dari 17/7 menuju 39/16.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008), pada perhitungan konvergen berhingga. Pemeriksaan angka menggunakan koefisien dan pecahan penutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji urutan konvergen 149/61 dari pecahan lanjutnya.</p>
  <h4>Poin bahasan</h4><p>Nilai sebelum penutup berguna sebagai pemeriksaan lokal terhadap pembaruan terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan hasil adalah penghitungan ulang yang membandingkan urutan parsial dan pecahan asal (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan koefisien [2; 2, 3, 1, 6], hitung berurutan pₙ dan qₙ menggunakan rekurensi dua tahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasilnya C0=2/1, C1=5/2, C2=17/7, C3=22/9, dan C4=149/61.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada klaim tentang konvergen terbaik; yang diperiksa hanya kesetiaan hitungan.</p>
  <h4>Keterkaitan</h4><p>Nilai C3 menyediakan masukan langsung untuk koefisien terakhir 6.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai 17/7 sebagai satu-satunya masukan pada langkah akhir; C3 juga membutuhkan 5/2.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991), mengenai sifat aritmetika pecahan. Ringkasan menautkan koefisien besar dengan hasil tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyimpulkan konvergen akhir 151/63 berdasarkan koefisien yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Rekurensi tetap berlaku meskipun daftar koefisien berakhir dengan 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan hitungan ialah pernyataan bahwa konvergen terakhir sama dengan pecahan sasaran (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Koefisien [2; 2, 1, 1, 12] menghasilkan urutan melalui pₙ=aₙpₙ₋₁+pₙ₋₂ dan qₙ=aₙqₙ₋₁+qₙ₋₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan yang diperoleh ialah C0=2/1, C1=5/2, C2=7/3, C3=12/5, dan C4=151/63.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan berhenti pada representasi rasional hingga 151/63.</p>
  <h4>Keterkaitan</h4><p>Perubahan dari 12/5 ke 151/63 dapat diperiksa dengan menggabungkan dua pasangan sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung C4 sebagai 12×12/5; pembilang dan penyebut sama-sama memerlukan penjumlahan pasangan terdahulu.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997), sebagai rujukan pecahan lanjut. Subbab ini menata hasil hitung dalam bentuk yang mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuat catatan konvergen 157/65 tanpa kehilangan urutan indeks.</p>
  <h4>Poin bahasan</h4><p>Simpan setiap pecahan parsial, bukan hanya nilai awal dan nilai akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar konvergen adalah catatan berindeks yang memuat semua pecahan parsial hingga koefisien terakhir (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Koefisien [2; 2, 2, 2, 5] dihitung memakai pembaruan pembilang dan penyebut secara paralel.</p>
  <h4>Contoh &amp; latihan</h4><p>Catat C0=2/1, C1=5/2, C2=12/5, C3=29/12, lalu C4=157/65.</p>
  <h4>Batas Cakupan</h4><p>Penyajian ini terbatas pada pencatatan hasil eksak, bukan pembulatan desimal.</p>
  <h4>Keterkaitan</h4><p>Daftar yang lengkap memberi data untuk membandingkan tahap hitung pada subbab latihan.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencatat C3=29/12 sebagai 29/11; penyebutnya berasal dari rekurensi yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011), mengenai urutan prosedur dan pemeriksaan hasil. Latihan meminta pembaca menghubungkan hasil bagi dengan konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membentuk pecahan lanjut 163/67 dan menghitung seluruh konvergennya.</p>
  <h4>Poin bahasan</h4><p>Pembentukan koefisien dan perhitungan konvergen merupakan dua proses yang saling menguji.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan terpadu adalah kegiatan memperoleh koefisien melalui pembagian, kemudian memakai koefisien itu dalam rekurensi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembagian memberi 163=2×67+29; 67=2×29+9; 29=3×9+2; 9=4×2+1; 2=2×1+0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari [2; 2, 3, 4, 2] didapat C0=2/1, C1=5/2, C2=17/7, C3=73/30, dan C4=163/67.</p>
  <h4>Batas Cakupan</h4><p>Latihan mencakup satu rantai pembagian dan tidak meminta pendekatan desimal.</p>
  <h4>Keterkaitan</h4><p>Kecocokan C4 dengan 163/67 menyatukan algoritma Euclid dan rumus rekursif.</p>
  <h4>Kesalahan umum</h4><p>Hindari mengubah 9=4×2+1 menjadi hasil bagi 2; hasil baginya 4 dan sisanya 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sifat selang konvergen berpasangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pola selang bersarang antara konvergen genap dan ganjil yang mengapit bilangan sasaran dari dua sisi.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang geometris: konvergen berurutan membatasi nilai sasaran dari sisi yang bergantian. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pasangan konvergen mengapit pecahan asal. Kosakata utama: konvergen, selang, pengapit.</p>
  <h4>Poin bahasan</h4><p>Amati perubahan posisi setiap konvergen terhadap nilai sasaran. Selang pasangan mengecil ketika penyebutnya bertambah.</p>
  <h4>Definisi &amp; notasi</h4><p>Selang pengapit adalah daerah di antara dua konvergen berurutan yang memuat nilai sasaran. Untuk pecahan rasional dengan algoritme berhingga, konvergen terakhir sama dengan sasaran (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika C_n=p_n/q_n, maka p_nq_{n-1}−p_{n-1}q_n berganti tanda dengan nilai mutlak satu; akibatnya konvergen berurutan berada pada sisi berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 167/69, konvergen C_4=29/12 dan C_5=46/19 mengapit sasaran; konvergen terakhir C_6=167/69. Algoritme dimulai dengan 167=2×69+29 dan berakhir dengan 3=3×1+0.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ini meninjau pengapitan oleh konvergen berurutan, bukan mencari konvergen terbaik. Kasus bilangan irasional tak berhingga tidak dibuktikan di sini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan algoritme Euclid untuk memperoleh koefisien pecahan lanjut. Menjadi dasar pemeriksaan selang pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua konvergen berada pada sisi yang sama terhadap sasaran. Mengabaikan bahwa konvergen terakhir untuk pecahan rasional tepat sama dengan pecahan asal.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang verifikasi aritmetis menekankan dua pemeriksaan terpisah: identitas determinan dan pembagian Euclid. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi daftar konvergen tanpa mengulang seluruh penurunan. Kosakata utama: determinan, sisa, validasi.</p>
  <h4>Poin bahasan</h4><p>Bandingkan setiap dua pecahan berurutan melalui perkalian silang. Cocokkan pula koefisien dengan hasil bagi algoritme Euclid.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan konvergen adalah uji konsistensi antara rekursi pembilang-penyebut dan pecahan yang dihasilkan. Sisa Euclid harus berakhir pada nol (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan p_n=a_np_{n−1}+p_{n−2} dan q_n=a_nq_{n−1}+q_{n−2}; determinan p_nq_{n−1}−p_{n−1}q_n bernilai satu atau negatif satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 173/71, daftar berakhir C_4=173/71 dan pembagian terakhir 4=4×1+0. Uji pasangan C_2=17/7 dan C_3=39/16 memberi 17×16−39×7=−1.</p>
  <h4>Batas Cakupan</h4><p>Uji ini memastikan konsistensi hitungan, bukan membuktikan sifat aproksimasi terbaik. Tidak membahas galat relatif.</p>
  <h4>Keterkaitan</h4><p>Memakai pecahan lanjut yang dibentuk dengan algoritme Euclid. Menyiapkan pembaca untuk menyusun sendiri daftar konvergen.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya nilai pecahan akhir sehingga kesalahan pada suku antara luput. Tanda determinan boleh berganti, tetapi nilai mutlaknya harus satu.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang induktif merangkum pola dari beberapa pasangan sebelum menyatakan aturan umum. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menarik kesimpulan tentang pergiliran sisi dan penyempitan selang. Kosakata utama: induksi, pergiliran, lebar selang.</p>
  <h4>Poin bahasan</h4><p>Selisih dua konvergen berurutan ditentukan oleh hasil kali silang. Penyebut yang meningkat membuat selang pasangan semakin sempit.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar selang antara p/q dan r/s adalah nilai mutlak selisih keduanya. Untuk konvergen berurutan, lebar tersebut sama dengan satu dibagi hasil kali penyebut (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>|p_n/q_n−p_{n−1}/q_{n−1}|=1/(q_nq_{n−1}), jika determinan pasangan bernilai satu atau negatif satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 179/73, C_3=27/11 dan C_4=76/31 memiliki lebar |27/11−76/31|=1/341. Pecahan terakhir C_5=179/73 diperoleh setelah sisa Euclid mencapai 2=2×1+0.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan lebar berlaku bagi pasangan konvergen berurutan yang memenuhi identitas determinan. Tidak digunakan untuk mengulas teorema batas aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengamatan pada contoh kasus dan pemeriksaan hasil. Menjadi alat ringkas untuk mencatat hasil.</p>
  <h4>Kesalahan umum</h4><p>Menghitung selisih dengan mengurangkan pembilang dan penyebut secara terpisah. Lebar selang harus dihitung dengan penyebut bersama atau perkalian silang.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang dokumentasi menempatkan tabel sebagai alat audit urutan, bukan sekadar ringkasan. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat koefisien, konvergen, dan sisa secara tertata. Kosakata utama: tabel, indeks, jejak hitung.</p>
  <h4>Poin bahasan</h4><p>Setiap baris perlu memuat indeks, koefisien, pembilang, penyebut, dan posisi relatif. Pisahkan data Euclid dari data konvergen agar mudah diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan konvergen adalah rekaman berindeks dari pecahan yang dibangun melalui koefisien pecahan lanjut. Indeks mencegah tertukarnya urutan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan p_−2=0, p_−1=1, q_−2=1, q_−1=0; untuk setiap a_n hitung p_n=a_np_{n−1}+p_{n−2} dan q_n=a_nq_{n−1}+q_{n−2}.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 181/74, catat koefisien [2; 2, 4, 8] dan konvergen C_0=2/1, C_1=5/2, C_2=22/9, C_3=181/74. Sisa terakhir tercatat sebagai 8=8×1+0.</p>
  <h4>Batas Cakupan</h4><p>Format ini ditujukan untuk pecahan rasional positif dengan algoritme Euclid. Tidak membahas implementasi perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Mengandalkan rekursi konvergen yang telah diperiksa. Tabel yang sama dapat digunakan dalam latihan pembentukan pecahan lanjut.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan koefisien terakhir tetapi lupa menyertakan konvergen akhir. Kekeliruan indeks dapat membuat nilai C_2 tertukar dengan C_3.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang praktik mengutamakan proses dari pembagian berulang menuju notasi pecahan lanjut. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembentukan ekspansi dari pecahan rasional. Kosakata utama: hasil bagi, sisa, ekspansi berhingga.</p>
  <h4>Poin bahasan</h4><p>Bagi pembilang dengan penyebut, lalu teruskan menggunakan penyebut dan sisa. Hasil bagi berturut-turut menjadi koefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut berhingga adalah bentuk bertingkat yang koefisiennya diperoleh dari algoritme Euclid hingga sisa nol. Untuk bilangan bulat positif, koefisien setelah suku awal positif (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika x=yq+r, dengan r paling kecil nol dan kurang dari y, maka q menjadi koefisien berikutnya dan proses diteruskan pada y/r.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 191/79, langkah awalnya 191=2×79+33, lalu 79=2×33+13; seluruh koefisiennya [2; 2, 2, 1, 1, 6] dan konvergen akhirnya 191/79.</p>
  <h4>Batas Cakupan</h4><p>Latihan hanya mencakup pembilang dan penyebut positif serta koprima. Tidak membahas bentuk berlanjut tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan algoritme Euclid dan rekursi konvergen dari subbab sebelumnya. Hasilnya dapat diuji memakai identitas determinan.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan pembagian dengan sisa yang keliru karena urutan pembagi dan sisa tertukar. Menghentikan proses sebelum sisa nol menghasilkan ekspansi yang belum lengkap.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang diagnosis mencari lokasi kesalahan dengan menguji rekursi pada tiap tahap. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kesalahan dalam daftar konvergen panjang. Kosakata utama: rekursi, pemeriksaan lokal, pasangan berurutan.</p>
  <h4>Poin bahasan</h4><p>Uji pembilang dan penyebut secara bersamaan, lalu pastikan hasil akhirnya sama dengan pecahan semula. Periksa satu tahap pada satu waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan lokal menguji apakah satu konvergen dibentuk dari dua konvergen sebelumnya memakai koefisien yang benar. Pemeriksaan akhir mencocokkan hasil dengan pecahan asal (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap n, verifikasi p_n=a_np_{n−1}+p_{n−2} dan q_n=a_nq_{n−1}+q_{n−2}; kemudian pastikan p_n/q_n sama dengan rasio sasaran pada tahap terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 193/81, C_5=31/13 dan C_6=81/34 mengikuti koefisien 2, sebab 2×31+19=81 dan 2×13+8=34; konvergen terakhir C_7=193/81.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini berfokus pada keakuratan pembentukan pecahan, bukan kecepatan konvergensi. Tidak mencakup pencarian pecahan terbaik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik pencatatan dengan diagnosis hitung. Prinsip rekursinya digunakan lagi saat mempelajari bentuk tak berhingga.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien pada indeks yang bergeser satu langkah. Memeriksa pembilang saja tidak cukup karena penyebut dapat tetap salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pecahan lanjut tak berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas definisi ke pecahan lanjut tak berhingga bagi bilangan irasional beserta jaminan konvergensi limitnya.</p>
  <details>
  <summary><h3>A. Bilangan irasional</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang konseptual membedakan ekspansi yang terus berlangsung dari contoh rasional yang hanya menampilkan awalan. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami hubungan ketakberhinggaan ekspansi dan irasionalitas. Kosakata utama: irasional, ekspansi, awalan.</p>
  <h4>Poin bahasan</h4><p>Pecahan rasional memiliki algoritme Euclid yang berhenti, sedangkan bilangan irasional memiliki pecahan lanjut tak berhingga. Contoh rasional dapat memperagakan awalan tanpa menjadi irasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan irasional tidak dapat dinyatakan sebagai rasio dua bilangan bulat. Pecahan lanjut tak berhingga memiliki deretan koefisien yang tidak berakhir (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koefisien positif a_n, konvergen memenuhi p_n=a_np_{n−1}+p_{n−2} dan q_n=a_nq_{n−1}+q_{n−2}; konvergen membangun pendekatan bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 197/83 memiliki ekspansi berhingga [2; 2, 1, 2, 10] dan konvergen terakhir 197/83. Karena itu, data ini contoh algoritme rasional, bukan bukti adanya bilangan irasional.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan kriteria umum irasionalitas secara lengkap dan tidak membahas konvergen terbaik. Pecahan yang disediakan hanya menjadi pembanding berhingga.</p>
  <h4>Keterkaitan</h4><p>Memperluas algoritme Euclid dari kasus rasional menuju gagasan ekspansi tak berhingga. Menjadi landasan pembahasan bentuk khusus pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap contoh rasional berkoefisien banyak sebagai pecahan lanjut tak berhingga. Banyaknya langkah tidak sama dengan ketakberhinggaan.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang perbandingan memperlihatkan bahwa koefisien besar dapat muncul sebelum algoritme rasional berakhir. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan contoh pecahan lanjut berkoefisien besar. Kosakata utama: koefisien parsial, sisa kecil, terminasi.</p>
  <h4>Poin bahasan</h4><p>Koefisien parsial merekam hasil bagi pada langkah Euclid. Besarnya satu koefisien tidak menentukan apakah ekspansi berakhir atau berlanjut.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien parsial adalah hasil bagi bulat pada satu tahap algoritme pecahan lanjut. Terminasi terjadi ketika sisa pembagian mencapai nol (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan x_n=a_n+1/x_{n+1}; untuk ekspansi rasional, rangkaian ini berhenti pada tahap terakhir yang diperoleh dari sisa Euclid.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 199/85, ekspansinya [2; 2, 1, 13, 2], dengan langkah 27=13×2+1 dan 2=2×1+0. Koefisien 13 tetap merupakan bagian ekspansi berhingga.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menerangkan satu ekspansi rasional, bukan perilaku semua bilangan irasional. Tidak membahas pola periodik.</p>
  <h4>Keterkaitan</h4><p>Menggunakan pembagian berulang dari Bab 7. Membedakan ukuran koefisien dari panjang keseluruhan ekspansi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan koefisien 13 menandakan ekspansi tak berhingga. Sisa nol, bukan besar kecilnya koefisien, menentukan berhentinya algoritme rasional.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang audit menelusuri kesesuaian antara sisa Euclid dan konvergen berurutan. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan contoh berhingga tidak keliru dibaca sebagai ekspansi tak berhingga. Kosakata utama: audit, konvergen, residu.</p>
  <h4>Poin bahasan</h4><p>Bandingkan seluruh hasil bagi dengan daftar koefisien. Pastikan pecahan terakhir kembali tepat ke bilangan awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit pecahan lanjut adalah pemeriksaan ulang pembagian dan rekursi konvergen untuk mendeteksi salah salin. Satu tahap yang keliru dapat mengubah semua tahap sesudahnya (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pembagian x=ay+r, periksa identitas tersebut; pada konvergen, periksa p_n=a_np_{n−1}+p_{n−2} serta q_n=a_nq_{n−1}+q_{n−2}.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 211/89, langkah 23=2×10+3 dan 10=3×3+1 menghasilkan koefisien [2; 2, 1, 2, 3, 3]. Konvergen terakhir yang diberikan ialah 211/89.</p>
  <h4>Batas Cakupan</h4><p>Audit hanya memeriksa contoh rasional dan konsistensi aritmetisnya. Tidak menyimpulkan bahwa suatu deret koefisien tak berhingga konvergen.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali dua uji Bab 7, yaitu pembagian Euclid dan rekursi konvergen. Menopang kegiatan menyimpulkan pola.</p>
  <h4>Kesalahan umum</h4><p>Mengubah koefisien 3 terakhir menjadi bagian dari bilangan sasaran, bukan hasil bagi. Koefisien adalah bilangan bulat pada notasi pecahan lanjut.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang klasifikasi memisahkan sifat bilangan dari panjang contoh yang kebetulan diamati. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan perbedaan ekspansi rasional dan irasional secara hati-hati. Kosakata utama: klasifikasi, berhingga, tak berhingga.</p>
  <h4>Poin bahasan</h4><p>Ekspansi berhingga dari algoritme Euclid menunjukkan kasus rasional. Menaksir sifat suatu bilangan memerlukan bukti, bukan sekadar melihat awalan koefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi berhingga memiliki jumlah koefisien terbatas dan berhenti pada sisa nol dalam kasus rasional. Ekspansi tak berhingga tidak memiliki tahap akhir (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika algoritme Euclid untuk p/q berakhir, p/q memiliki ekspansi pecahan lanjut berhingga; koefisien awal membentuk konvergen melalui rekursi pembilang dan penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 223/91, koefisien [2; 2, 4, 1, 1, 4] berakhir dengan 4=4×1+0; C_5=223/91. Ini menggolongkan contoh tersebut sebagai rasional.</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan bukti lengkap semua kriteria untuk bilangan irasional atau sifat periodik ekspansi. Tidak membahas batas aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan gagasan irasionalitas dan audit contoh. Mengantar ke contoh lain tanpa menganggap contoh rasional sebagai ekspansi tak berhingga.</p>
  <h4>Kesalahan umum</h4><p>Menyebut pecahan tak berhingga hanya karena daftar koefisiennya panjang. Klasifikasi memerlukan alasan matematis tentang apakah ekspansi memiliki tahap akhir.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang rekonstruksi memakai konvergen untuk menguji urutan koefisien dari arah hasil. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah konvergen cocok dengan koefisien yang dicatat. Kosakata utama: rekonstruksi, urutan, pasangan bilangan.</p>
  <h4>Poin bahasan</h4><p>Rekonstruksi pembilang dan penyebut secara serentak. Cocokkan pecahan akhir dan periksa identitas untuk konvergen berurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ke-n adalah pecahan yang dibentuk dari n koefisien awal. Rekonstruksi mengulang aturan pembentukan untuk memastikan tak ada koefisien yang terlewat (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan nilai awal p_−2=0, p_−1=1, q_−2=1, q_−1=0, gunakan p_n=a_np_{n−1}+p_{n−2} dan q_n=a_nq_{n−1}+q_{n−2}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 227/93, C_2=17/7 dan C_3=22/9; koefisien berikutnya 2 memberi C_4=61/25. Konvergen terakhir C_6=227/93.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak mengukur kualitas aproksimasi relatif. Cakupannya hanya rekonstruksi konvergen dari daftar koefisien berhingga.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan rumus rekursif dan pengujian determinan yang telah dipakai sebelumnya. Menutup rangkaian latihan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pembilang dengan rekursi tetapi menyalin penyebut dari baris sebelumnya. Kedua deret harus diperbarui memakai koefisien yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pecahan lanjut akar dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji secara khusus ekspansi pecahan lanjut akar dua [1; 2, 2, 2, ...] beserta barisan konvergen Pell yang muncul darinya.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang persiapan memperkenalkan rekursi melalui contoh rasional, tanpa menyamakan contoh tersebut dengan akar dua. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan hitungan pecahan lanjut dengan kajian bentuk akar. Kosakata utama: akar, koefisien, pecahan rasional.</p>
  <h4>Poin bahasan</h4><p>Contoh rasional melatih algoritme yang kelak digunakan untuk mempelajari ekspansi akar dua. Angka pada contoh tidak menyatakan nilai akar dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan rasional adalah rasio dua bilangan bulat dengan penyebut bukan nol. Akar dua adalah bilangan yang kuadratnya sama dengan dua (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membentuk konvergen, pakai p_n=a_np_{n−1}+p_{n−2} dan q_n=a_nq_{n−1}+q_{n−2}; algoritme Euclid menguji pecahan rasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 229/95, langkah Euclid menghasilkan [2; 2, 2, 3, 2, 2] dan konvergen akhir C_5=229/95. Ini latihan rasional, bukan ekspansi akar dua.</p>
  <h4>Batas Cakupan</h4><p>Belum menurunkan ekspansi akar dua atau membuktikan irasionalitasnya. Cakupan hanya menguatkan prosedur pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Bertumpu pada rekursi konvergen Bab 7 dan konsep ekspansi Bab 8. Menyiapkan bahasa yang diperlukan untuk topik akar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pecahan 229/95 merupakan nilai akar dua karena berada dalam bab bertema akar dua. Judul bab bukan pengganti identifikasi bilangan.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang pemeriksaan menyoroti deretan koefisien satu yang panjang dan perlunya memastikan indeks. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi konvergen ketika banyak koefisien berulang. Kosakata utama: indeks, koefisien berulang, rekonstruksi.</p>
  <h4>Poin bahasan</h4><p>Koefisien yang sama berulang tetap menghasilkan pasangan pembilang dan penyebut yang berubah. Lakukan pemeriksaan indeks sebelum mengutip hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien berulang adalah nilai hasil bagi yang muncul pada beberapa tahap berturut-turut. Setiap kemunculan memiliki indeks dan konvergen tersendiri (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui p_n dan q_n pada setiap indeks dengan p_n=a_np_{n−1}+p_{n−2} dan q_n=a_nq_{n−1}+q_{n−2}, termasuk saat a_n bernilai satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 233/89, koefisien [2; 1, 1, 1, 1, 1, 1, 1, 1, 2] memberi C_8=89/34 dan C_9=233/89. Pembagian berakhir pada 2=2×1+0.</p>
  <h4>Batas Cakupan</h4><p>Deretan koefisien ini berhingga dan berasal dari pecahan rasional. Tidak digunakan untuk menyatakan pola tak berhingga suatu bilangan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan latihan pembentukan dan verifikasi dari bab sebelumnya. Membiasakan pembaca mengelola indeks sebelum mempelajari pola khusus.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan satu koefisien 1 karena tampak berulang. Penghilangan satu suku mengubah semua konvergen setelahnya.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang rangkuman menekankan bahwa sisa kecil dapat menghasilkan hasil bagi besar tanpa mengubah aturan. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak hasil bagi besar pada daftar koefisien. Kosakata utama: hasil bagi, pembagian, rangkuman.</p>
  <h4>Poin bahasan</h4><p>Ikuti pembagian secara cermat ketika sisa sebelumnya kecil. Koefisien besar tetap diproses memakai rekursi yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil bagi Euclid adalah bilangan bulat yang memenuhi pembagian x=ay+r dengan sisa yang paling kecil nol dan kurang dari pembagi positif a (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap langkah, x=ay+r menentukan koefisien y dan sisa r; konvergen dari koefisien itu dihitung dengan rekursi pembilang serta penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 239/97, pembagian 97=2×45+7 diikuti 45=6×7+3, sehingga koefisien 6 muncul. Ekspansinya [2; 2, 6, 2, 3] dan berakhir pada 3=3×1+0.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mengaitkan koefisien besar dengan batas galat atau konvergen terbaik. Contoh tetap merupakan pecahan rasional.</p>
  <h4>Keterkaitan</h4><p>Memakai prinsip pembagian berulang yang telah dipraktikkan. Menunjukkan bahwa nilai koefisien tidak mengubah prosedur rekursi.</p>
  <h4>Kesalahan umum</h4><p>Mengganti 6 dengan 7 karena sisa pembagian bernilai 7. Koefisiennya adalah hasil bagi 6, sedangkan 7 merupakan sisa.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang penyimpanan hasil memisahkan urutan koefisien dari daftar konvergen. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat rekaman ringkas yang dapat ditelusuri ulang. Kosakata utama: rekaman, koefisien, pecahan antara.</p>
  <h4>Poin bahasan</h4><p>Tuliskan setiap koefisien tepat satu kali sesuai tahapnya dan pasangkan dengan konvergen yang dihasilkan. Sertakan identitas pembagian yang penting.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman hasil adalah susunan koefisien, sisa Euclid, dan konvergen menurut urutan hitung. Susunan itu memungkinkan pembaca melacak asal setiap pecahan (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap suku a_n, hitung pasangan baru melalui p_n=a_np_{n−1}+p_{n−2} dan q_n=a_nq_{n−1}+q_{n−2}; jangan melompati indeks.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 241/99, catatan koefisien [2; 2, 3, 3, 4] menghasilkan C_2=17/7, C_3=56/23, dan C_4=241/99. Sisa terakhir memenuhi 4=4×1+0.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan ini menyangkut pecahan berhingga dan tidak menyusun tabel untuk deret tak berhingga. Tidak menilai ketelitian aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode audit dari Bab 7 pada contoh bertema akar. Menjadi rujukan saat melakukan latihan mandiri.</p>
  <h4>Kesalahan umum</h4><p>Mencampur koefisien dengan konvergen dalam satu urutan tanpa label. Angka 3 sebagai koefisien tidak sama dengan pecahan konvergen 17/7.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Sudut pandang latihan mandiri meminta peserta membangun ekspansi dan mengecek penutupnya. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pembagian Euclid sampai diperoleh pecahan lanjut lengkap. Kosakata utama: latihan, ekspansi, pemeriksaan akhir.</p>
  <h4>Poin bahasan</h4><p>Kerjakan pembagian satu per satu dan ubah hasil bagi menjadi koefisien. Akhiri dengan sisa nol, lalu cek konvergen terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi pecahan lanjut rasional adalah rangkaian koefisien yang diperoleh dengan pembagian berulang hingga sisa terakhir nol. Konvergen terakhir harus kembali pada pecahan awal (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap pembagian x=ay+r, catat a sebagai koefisien; lanjutkan pada pembagi dan sisa, kemudian bangun konvergen dengan rekursi pembilang serta penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 251/103, pembagian awal 251=2×103+45 dan 103=2×45+13; ekspansinya [2; 2, 3, 2, 6], dengan C_4=251/103.</p>
  <h4>Batas Cakupan</h4><p>Latihan ini khusus pecahan rasional positif yang diberikan. Tidak mencakup pengembangan ekspansi akar dua.</p>
  <h4>Keterkaitan</h4><p>Memadukan prosedur pembagian, rekursi konvergen, dan pencatatan hasil dari subbab sebelumnya. Menutup rangkaian contoh berhingga Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada 13 tanpa meneruskan pembagian sampai sisa nol. Hasil bagi terakhir 6 diperlukan agar konvergen akhir sama dengan 251/103.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Konvergen untuk bilangan negatif dan nol</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani konvensi floor untuk bilangan negatif serta kasus khusus bilangan nol agar a_0 selalu bilangan bulat dan a_k positif untuk k mulai 1.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: konvergen, tanda, dan pembalikan. Kalimat kunci: tanda bilangan menentukan tanda seluruh konvergen, bukan urutan algoritme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu mengubah pecahan positif menjadi pecahan negatif dan menjelaskan pengaruhnya pada konvergen.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang: pisahkan perhitungan besar bilangan dari penanganan tandanya; kerjakan algoritme Euclid pada nilai mutlak.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen adalah pecahan yang dibentuk dari awalan koefisien pecahan lanjut. Untuk bilangan negatif, negasikan nilai pecahan konvergen positif yang bersesuaian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk x = -257/105, hitung dahulu 257/105 = [2; 2, 4, 3, 1, 2], lalu negasikan tiap konvergen; algoritme Euclid memakai pembagian dengan sisa tidak negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>257/105 memiliki konvergen 2/1, 5/2, 22/9, 71/29, 93/38, dan 257/105; untuk -257/105 hasilnya -2/1, -5/2, -22/9, -71/29, -93/38, dan -257/105.</p>
  <h4>Batas Cakupan</h4><p>Contoh berfokus pada bilangan negatif yang diperoleh dengan negasi pecahan positif; pembahasan bilangan irasional dan sifat aproksimasi tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Pemahaman tanda menjadi dasar membaca tabel konvergen pada Bab 11 tanpa mengubah urutan koefisien.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menerapkan pembagian bersisa langsung pada pembilang negatif lalu menerima koefisien negatif; gunakan nilai mutlak lebih dahulu. Rujukan: Hardy & Wright (2008).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: nol, pecahan nol, dan hasil bagi. Kalimat kunci: nol tidak memiliki urutan pecahan lanjut panjang seperti pecahan positif tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membedakan representasi nol dari representasi bilangan negatif dan memeriksa hasil algoritme.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang pemeriksaan: substitusikan hasil balik ke bentuk pecahan asal, lalu periksa sisa terakhir dan tanda secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan nol adalah hasil bagi dengan pembilang nol dan penyebut tak nol; pembagian berulang biasa pada pecahan positif tidak diperlukan untuk mengenalinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 263/107, pembagian berulang memberi [2; 2, 5, 2, 4] dan Cₙ = (aₙpₙ₋₁ + pₙ₋₂)/(aₙqₙ₋₁ + qₙ₋₂); untuk nol, 0/d = 0 jika d tak nol.</p>
  <h4>Contoh &amp; latihan</h4><p>263 = 2×107+49; 107 = 2×49+9; 49 = 5×9+4; 9 = 2×4+1; 4 = 4×1+0. Konvergen akhirnya 263/107, sedangkan bentuk 0/107 langsung bernilai nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembagian dengan penyebut nol ataupun perluasan pecahan lanjut bagi bilangan kompleks.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan melalui substitusi balik melengkapi prosedur pencatatan pada tabel di bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa nol mempunyai konvergen awal 0/1 yang dihasilkan oleh algoritme Euclid yang sama; bedakan nilai nol dari proses pecahan positif. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: koefisien, awalan, dan konvergen akhir. Kalimat kunci: setiap awalan koefisien menghasilkan satu tahap pendekatan yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menyimpulkan pola konvergen dari koefisien pecahan lanjut tanpa mencampur tahap.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang induktif: bangun dua nilai awal, kemudian perbarui pembilang dan penyebut seiring koefisien berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ke-n ialah nilai pecahan yang berasal dari koefisien awal sampai koefisien ke-n, termasuk koefisien bilangan bulat pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 269/109, gunakan p₋₂=0, p₋₁=1, q₋₂=1, q₋₁=0, lalu pₙ=aₙpₙ₋₁+pₙ₋₂ dan qₙ=aₙqₙ₋₁+qₙ₋₂.</p>
  <h4>Contoh &amp; latihan</h4><p>269/109 = [2; 2, 7, 3, 2]; konvergennya berturut-turut 2/1, 5/2, 37/15, 116/47, dan 269/109.</p>
  <h4>Batas Cakupan</h4><p>Pola rekursi digunakan untuk pecahan lanjut berhingga dalam contoh; sifat limit pada pecahan tak berhingga tidak menjadi sasaran.</p>
  <h4>Keterkaitan</h4><p>Rekursi yang dirangkum di sini dapat dipindahkan langsung ke kolom pembilang dan penyebut dalam tabel.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah melewatkan konvergen setelah koefisien besar; setiap koefisien tetap menghasilkan satu tahap. Rujukan: Khinchin (1997).</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: identitas, tanda, dan representasi. Kalimat kunci: bentuk negatif dapat dicatat dengan mempertahankan magnitudo lalu menandai hasilnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menuliskan hasil pecahan lanjut negatif secara konsisten dan menjelaskan pilihan representasinya.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang pencatatan: simpan daftar koefisien positif sebagai rekaman kerja, kemudian beri tanda negatif pada nilai pecahan yang diwakilinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi pecahan lanjut adalah susunan koefisien yang bersama aturan evaluasi menyatakan suatu bilangan rasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>271/111 = [2; 2, 3, 1, 3, 3]; untuk -271/111, daftar magnitudonya tetap dan setiap konvergen dikalikan -1.</p>
  <h4>Contoh &amp; latihan</h4><p>Konvergen positifnya 2/1, 5/2, 17/7, 22/9, 83/34, 271/111; catatan untuk bilangan negatif menuliskan -2/1 sampai -271/111 pada urutan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menetapkan satu-satunya notasi pecahan lanjut untuk semua konvensi bertanda; yang dinilai ialah kejelasan nilai dan tanda.</p>
  <h4>Keterkaitan</h4><p>Pencatatan bertanda mempersiapkan pembaca membandingkan hasil sendiri dengan tabel pemeriksaan.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengubah koefisien terakhir saja untuk menyatakan tanda negatif; tindakan itu umumnya mengubah bilangan yang diwakili. Rujukan: Rosen (2011).</p>
  </details>
  <details>
  <summary><h3>E. Latihan membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: sisa, koefisien parsial, dan pembagian berulang. Kalimat kunci: sisa yang dicatat menentukan koefisien langkah sesudahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membentuk daftar koefisien dan menghubungkannya dengan daftar konvergen.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang latihan: rekam pembagian Euclid terlebih dahulu, lalu hitung konvergen secara terpisah agar dua proses dapat saling menguji.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien parsial adalah hasil bagi bulat pada setiap tahap pembagian berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>277 = 2×113+51; 113 = 2×51+11; 51 = 4×11+7; 11 = 1×7+4; 7 = 1×4+3; 4 = 1×3+1; 3 = 3×1+0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari langkah tersebut diperoleh [2; 2, 4, 1, 1, 1, 3] dan konvergen 2/1, 5/2, 22/9, 27/11, 49/20, 76/31, 277/113.</p>
  <h4>Batas Cakupan</h4><p>Latihan terbatas pada bilangan rasional positif yang pembaginya tidak nol; perkiraan desimal tidak diperlukan.</p>
  <h4>Keterkaitan</h4><p>Daftar hasil latihan dapat dijadikan bahan untuk mengisi tabel pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar sisa dengan hasil bagi saat menyalin pembagian; daftar koefisien hanya memuat hasil bagi bulat. Rujukan: Hardy & Wright (2008).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: konsistensi, pasangan bilangan, dan verifikasi. Kalimat kunci: kecocokan konvergen terakhir dengan pecahan asal menjadi pemeriksaan akhir yang kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menguji daftar konvergen dengan rekursi dan membandingkan hasil terakhir dengan pecahan asal.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang audit: periksa tiap pasangan pembilang-penyebut, bukan hanya nilai desimalnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan konvergen ialah penilaian ulang atas pasangan pembilang dan penyebut yang dihasilkan dari koefisien pecahan lanjut.</p>
  <h4>Rumus &amp; prosedur</h4><p>281/115 = [2; 2, 3, 1, 12]; pasangan konvergen dihitung dengan rekursi yang sama pada pembilang dan penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil berturut-turut ialah 2/1, 5/2, 17/7, 22/9, dan 281/115; verifikasi terakhir memberi 281×1 = 281 dan 115×1 = 115.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini menguji ketepatan aritmetika representasi, bukan kualitas pendekatan terhadap bilangan lain.</p>
  <h4>Keterkaitan</h4><p>Prosedur audit menjadi kebiasaan kerja sebelum hasil dirapikan dalam tabel konvergen.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah memeriksa pembilang akhir saja; kecocokan harus berlaku untuk pembilang dan penyebut sekaligus. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel konvergen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun tata letak tabel konvergen standar berkolom indeks, hasil bagi parsial, pembilang, penyebut, nilai desimal, dan galat.</p>
  <details>
  <summary><h3>A. Kolom langkah</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: indeks, tahap, dan urutan. Kalimat kunci: nomor langkah membantu pembaca menemukan asal setiap konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menyusun tabel yang memperlihatkan korespondensi antara langkah dan konvergen.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang penyajian: jadikan indeks sebagai penanda navigasi, bukan sebagai bagian dari nilai pecahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom langkah menyatakan urutan pembentukan konvergen dari koefisien pertama hingga koefisien yang sedang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 283/117 = [2; 2, 2, 1, 1, 2, 1, 2], beri indeks C₀ sampai C₇ sesuai banyaknya koefisien yang telah dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel langkah memuat C₀=2/1, C₁=5/2, C₂=12/5, C₃=17/7, C₄=29/12, C₅=75/31, C₆=104/43, dan C₇=283/117.</p>
  <h4>Batas Cakupan</h4><p>Satu baris hanya menunjukkan satu konvergen; tabel ini tidak memuat uraian pembuktian sifat konvergen.</p>
  <h4>Keterkaitan</h4><p>Indeks yang konsisten memudahkan pengisian kolom pembilang dan penyebut pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan mulai indeks dari satu jika konvensi tabel menetapkan C₀ untuk koefisien bilangan bulat pertama. Rujukan: Khinchin (1997).</p>
  </details>
  <details>
  <summary><h3>B. Kolom pembilang dan penyebut</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: pembilang, penyebut, dan rekursi. Kalimat kunci: kedua kolom berkembang serentak tetapi memiliki nilai awal yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu mengisi tabel konvergen dengan menghitung kolom pembilang dan penyebut secara terpisah.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang struktural: pasangan kolom membuat sumber kesalahan hitung terlihat sebelum pecahan dibentuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembilang dan penyebut konvergen adalah dua barisan bilangan bulat yang diperbarui oleh koefisien parsial yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil p₋₂=0, p₋₁=1, q₋₂=1, q₋₁=0; untuk setiap aₙ hitung pₙ=aₙpₙ₋₁+pₙ₋₂ dan qₙ=aₙqₙ₋₁+qₙ₋₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 293/119 = [2; 2, 6, 9], konvergen yang tercatat ialah 2/1, 5/2, 32/13, dan 293/119.</p>
  <h4>Batas Cakupan</h4><p>Kolom hanya menampilkan bilangan bulat dan pecahan hasil pasangan; pembuktian identitas determinan tidak disertakan.</p>
  <h4>Keterkaitan</h4><p>Susunan dua barisan ini menjadi dasar contoh pengisian tabel secara lengkap.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai nilai awal pembilang untuk kolom penyebut; nilai awal q₋₂ dan q₋₁ berbeda dari p₋₂ dan p₋₁. Rujukan: Rosen (2011).</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: baris, pasangan, dan pengisian bertahap. Kalimat kunci: satu baris tabel sebaiknya menyatukan koefisien, pasangan bilangan, dan konvergen yang bersesuaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu melengkapi tabel konvergen dari pecahan lanjut yang telah diketahui.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang praktik: isi tabel per baris, lalu cocokkan pecahan terakhir dengan bilangan masukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel konvergen adalah catatan terstruktur yang menyandingkan indeks, koefisien, pembilang, penyebut, dan nilai pecahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koefisien aₙ, pembilang baru merupakan aₙ kali pembilang sebelumnya ditambah pembilang dua tahap sebelumnya; penyebut mengikuti aturan sejajar.</p>
  <h4>Contoh &amp; latihan</h4><p>307/125 = [2; 2, 5, 5, 2]; deret konvergennya 2/1, 5/2, 27/11, 140/57, dan 307/125.</p>
  <h4>Batas Cakupan</h4><p>Contoh menilai ketepatan susunan tabel dan operasi bilangan bulat; tidak menuntut pembulatan desimal.</p>
  <h4>Keterkaitan</h4><p>Pengisian lengkap menyediakan model untuk pemeriksaan silang pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyalin koefisien ke kolom konvergen tanpa memperbarui pembilang serta penyebut. Rujukan: Hardy & Wright (2008).</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: audit, silang, dan kecocokan. Kalimat kunci: pemeriksaan silang membandingkan rekursi dengan hasil pembagian berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu mengidentifikasi kesalahan tabel dengan membandingkan dua prosedur yang menghasilkan representasi sama.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang verifikasi: gunakan pembagian Euclid untuk mengecek koefisien, lalu rekursi untuk mengecek pecahan konvergen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah penggunaan prosedur berbeda untuk menguji konsistensi satu hasil hitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>311/127 = [2; 2, 4, 2, 1, 1, 2]; cocokkan koefisien dengan sisa pembagian dan nilai Cₙ dengan pasangan pₙ/qₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan konvergen ialah 2/1, 5/2, 22/9, 49/20, 71/29, 120/49, dan 311/127; konvergen akhir harus sama dengan pecahan masukan.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan difokuskan pada koefisien dan pecahan eksak, bukan penilaian visual terhadap kemiripan desimal.</p>
  <h4>Keterkaitan</h4><p>Audit dua jalur ini berguna ketika tabel panjang dan rawan kesalahan salin.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap daftar koefisien yang benar menjamin tabel konvergen benar; rekursi pembilang atau penyebut masih dapat keliru. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: urutan tabel, entri, dan validasi. Kalimat kunci: setiap entri perlu ditautkan pada koefisien yang benar-benar telah digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menilai keteraturan indeks dan ketepatan entri pada tabel konvergen.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang pemeriksaan: telusuri tabel dari atas ke bawah, dengan perhatian pada perubahan koefisien yang kecil maupun besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi entri memastikan nilai konvergen pada suatu baris memakai awalan koefisien sampai indeks baris tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 313/129 = [2; 2, 2, 1, 8, 2], hitung satu entri baru setiap kali koefisien berikutnya ditambahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Konvergen yang sesuai adalah 2/1, 5/2, 12/5, 17/7, 148/61, dan 313/129.</p>
  <h4>Batas Cakupan</h4><p>Validasi tidak mengubah daftar koefisien dan tidak membahas keunikan representasi dalam kasus konvensi alternatif.</p>
  <h4>Keterkaitan</h4><p>Ketelitian indeks dan entri memberi landasan untuk menganalisis sumber kekeliruan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khusus yang perlu dicari ialah mengaitkan 148/61 dengan koefisien sebelum 8, padahal entri itu baru muncul setelah koefisien tersebut dipakai. Rujukan: Khinchin (1997).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum pecahan lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengidentifikasi kesalahan prosedural paling sering dalam pembentukan pecahan lanjut, rekursi, dan asumsi keperiodikan.</p>
  <details>
  <summary><h3>A. Memakai sisa terakhir bernilai satu</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: sisa akhir, terminasi, dan pembagian eksak. Kalimat kunci: sisa satu sebelum nol tetap menghasilkan koefisien sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membedakan sisa satu dari sisa nol dan menentukan titik berhenti algoritme.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang diagnosis: amati urutan sisa, bukan sekadar angka satu yang muncul menjelang akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritme berhenti saat sisa pembagian menjadi nol; sisa sebelumnya dapat bernilai satu dan tetap harus diproses.</p>
  <h4>Rumus &amp; prosedur</h4><p>317/131 menghasilkan urutan sisa 55, 21, 13, 8, 5, 3, 2, 1, 0; koefisien terakhir diperoleh dari 2 = 2×1+0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan lanjutnya [2; 2, 2, 1, 1, 1, 1, 1, 2] dan konvergen terakhirnya 317/131; angka 1 pada sisa sebelum nol tidak menjadi alasan berhenti.</p>
  <h4>Batas Cakupan</h4><p>Uraian membahas kriteria berhenti bagi pembagian berulang pecahan rasional positif, bukan algoritme untuk bilangan irasional.</p>
  <h4>Keterkaitan</h4><p>Ketepatan titik berhenti mencegah koefisien dan baris tabel terpotong.</p>
  <h4>Kesalahan umum</h4><p>Hentikan perhitungan hanya ketika sisa nol, bukan ketika sisa mencapai satu; berhenti terlalu cepat menghilangkan koefisien terakhir. Rujukan: Rosen (2011).</p>
  </details>
  <details>
  <summary><h3>B. Salah menghitung rekursi</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: nilai lama, pembaruan, dan indeks mundur. Kalimat kunci: rekursi menggabungkan dua nilai sebelumnya, bukan mengulang nilai terbaru saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menemukan kesalahan pembaruan pembilang atau penyebut pada perhitungan konvergen.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang pemecahan masalah: audit satu baris yang keliru dengan menelusuri kembali dua baris pendahulunya.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi konvergen adalah aturan pembaruan yang memakai koefisien saat ini dan dua pembilang atau penyebut sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>331/135 = [2; 2, 4, 1, 2, 4]; gunakan pₙ=aₙpₙ₋₁+pₙ₋₂ serta qₙ=aₙqₙ₋₁+qₙ₋₂ pada setiap indeks.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil yang benar ialah 2/1, 5/2, 22/9, 27/11, 76/31, dan 331/135; misalnya koefisien 4 terakhir memberi pembilang 4×76+27=331 dan penyebut 4×31+11=135.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan dibatasi pada rekursi bilangan bulat; strategi aproksimasi numerik tidak digunakan untuk membetulkan hasil.</p>
  <h4>Keterkaitan</h4><p>Mengenali sumber salah hitung membantu pembaca mengevaluasi isi tabel, bukan sekadar menyalinnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menjumlahkan koefisien dengan pembilang atau penyebut sebelumnya secara langsung; koefisien mengalikan nilai satu tahap sebelumnya. Rujukan: Hardy & Wright (2008).</p>
  </details>
  <details>
  <summary><h3>C. Menganggap semua pecahan lanjut berhingga</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: rasional, irasional, dan terminasi. Kalimat kunci: proses berhingga pada contoh rasional tidak membuktikan semua proses akan berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membedakan contoh pecahan lanjut berhingga dari kemungkinan perkembangan tak berhingga.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang konseptual: pisahkan kesimpulan dari contoh terbatas dan sifat umum bilangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut berhingga memiliki sejumlah koefisien terbatas sebelum algoritme mencapai sisa nol; pecahan lanjut tak berhingga tidak mencapai terminasi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bilangan rasional dalam bentuk pecahan tersederhana, pembagian Euclid berakhir; contoh 337/137 = [2; 2, 5, 1, 2, 1, 2] berakhir setelah sisa nol.</p>
  <h4>Contoh &amp; latihan</h4><p>337/137 memiliki tujuh koefisien dan konvergen 2/1, 5/2, 27/11, 32/13, 91/37, 123/50, 337/137; contoh ini menunjukkan satu kasus berhingga, bukan semua bilangan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya membedakan berhingga dan tak berhingga secara kualitatif; kriteria teorema untuk bilangan irasional tidak dikembangkan.</p>
  <h4>Keterkaitan</h4><p>Pembedaan jenis bilangan mencegah generalisasi berlebihan ketika mempelajari representasi lebih lanjut.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa semua bilangan memiliki pecahan lanjut berhingga hanya karena setiap contoh rasional di latihan berhenti. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: diagnosis, koreksi, dan jejak hitung. Kalimat kunci: perbaikan yang baik menunjukkan bagian yang keliru sekaligus alasan penggantinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu memperbaiki koefisien atau konvergen yang salah dengan kembali ke operasi pembagian dan rekursi.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang editorial: jangan menghapus jejak; tandai baris bermasalah, hitung ulang, lalu verifikasi nilai akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi terverifikasi ialah penggantian hasil yang salah dengan hasil yang didukung oleh langkah hitung yang dapat dilacak.</p>
  <h4>Rumus &amp; prosedur</h4><p>347/141 = [2; 2, 5, 1, 10]; cek pembagian 141=2×65+11, 65=5×11+10, dan 11=1×10+1 sebelum meneruskan hingga sisa nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Konvergen yang benar adalah 2/1, 5/2, 27/11, 32/13, dan 347/141; langkah terakhir muncul dari koefisien 10 setelah 10=10×1+0.</p>
  <h4>Batas Cakupan</h4><p>Prosedur koreksi menangani kesalahan hitung yang terlokalisasi, bukan perbedaan pilihan notasi antar buku.</p>
  <h4>Keterkaitan</h4><p>Jejak koreksi yang rapi meningkatkan mutu catatan hasil yang dibahas pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Jangan membetulkan hanya angka akhir agar cocok dengan pecahan asal; telusuri koefisien dan setiap pasangan rekursi. Rujukan: Khinchin (1997).</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: dokumentasi, rekaman, dan konsistensi. Kalimat kunci: catatan lengkap memungkinkan orang lain mengulang pemeriksaan tanpa menebak langkah yang hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menyajikan hasil pecahan lanjut dengan koefisien dan konvergen yang dapat ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Sudut pandang komunikasi matematika: sertakan cukup informasi untuk menghubungkan pecahan asal, representasi, dan konvergen akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil adalah rekaman ringkas yang memuat pecahan asal, daftar koefisien, dan nilai konvergen berurutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 349/143, catat [2; 2, 3, 1, 2, 2, 2] dan cocokkan konvergen berdasarkan pembaruan pₙ serta qₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar konvergennya 2/1, 5/2, 17/7, 22/9, 61/25, 144/59, dan 349/143; pecahan terakhir menutup catatan dengan nilai masukan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Catatan ini ditujukan bagi pemeriksaan hitung eksak dan tidak memerlukan narasi panjang ataupun pendekatan desimal.</p>
  <h4>Keterkaitan</h4><p>Kebiasaan dokumentasi merangkum keterampilan algoritme, tabel, dan koreksi dari tiga bab ini.</p>
  <h4>Kesalahan umum</h4><p>Jangan hanya menuliskan pecahan lanjut tanpa konvergen ketika tugas meminta pencatatan hasil; informasi tahap pembentukan akan hilang. Rujukan: Rosen (2011).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan membentuk pecahan lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertingkat untuk membentuk pecahan lanjut dari bilangan rasional, irasional kuadratik, dan campuran.</p>
  <details>
  <summary><h3>A. Soal rasional</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008), tentang pecahan lanjut rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa dapat mengubah hasil bagi rasional menjadi pecahan lanjut hingga algoritma berhenti.</p>
  <h4>Poin bahasan</h4><p>Kosakata: hasil bagi, sisa, dan koefisien parsial. Sudut pandang: setiap sisa menjadi masukan bagi pembagian berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut hingga adalah representasi berjenjang yang berakhir saat sisa pembagian nol. Kalimat kunci: sisa terakhir yang bukan nol menentukan koefisien parsial terakhir (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan a = qb + r, lalu ulangi dengan pasangan b dan r; untuk 353/145 diperoleh urutan koefisien [2; 2, 3, 3, 6].</p>
  <h4>Contoh &amp; latihan</h4><p>353 = 2×145 + 63; 145 = 2×63 + 19; 63 = 3×19 + 6; 19 = 3×6 + 1; 6 = 6×1 + 0, sehingga hasilnya [2; 2, 3, 3, 6].</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada bilangan rasional positif dan pembagian dengan sisa tak negatif; pecahan lanjut tak hingga tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Urutan hasil bagi ini menjadi dasar untuk membangun konvergen pada subbab pemeriksaan berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mengakhiri proses saat sisa pertama muncul, bukan saat sisa menjadi nol.</p>
  </details>
  <details>
  <summary><h3>B. Soal irasional</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991), untuk gagasan aproksimasi melalui pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa membedakan masukan rasional dari bilangan irasional dan memahami peran pemotongan desimal pada latihan.</p>
  <h4>Poin bahasan</h4><p>Kosakata: irasional, pemotongan, dan representasi hingga. Sudut pandang: data rasional yang diberikan tetap menghasilkan algoritma berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan irasional memiliki representasi pecahan lanjut tak berhingga, sedangkan 359/147 adalah rasional. Kalimat kunci: label soal tidak mengubah sifat matematis angka yang benar-benar dihitung (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pembagian Euclid berturut-turut pada pembilang dan penyebut; untuk 359/147, koefisiennya [2; 2, 3, 1, 4, 1, 2].</p>
  <h4>Contoh &amp; latihan</h4><p>359 = 2×147 + 65; 147 = 2×65 + 17; 65 = 3×17 + 14; 17 = 1×14 + 3; 14 = 4×3 + 2; 3 = 1×2 + 1; 2 = 2×1 + 0.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya mengolah 359/147 sebagai rasional; tidak menyimpulkan pecahan lanjut bilangan irasional tertentu.</p>
  <h4>Keterkaitan</h4><p>Perbedaan antara representasi hingga dan tak hingga menyiapkan pembahasan pembanding konvergen.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menganggap angka contoh menjadi irasional hanya karena judul latihan menyebut irasional.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997), mengenai struktur pecahan lanjut dan koefisien parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa dapat menelusuri perubahan koefisien ketika pembagian menghasilkan sisa kecil.</p>
  <h4>Poin bahasan</h4><p>Kosakata: sisa kecil, koefisien parsial, dan rekonstruksi. Sudut pandang: satu pembagian dengan hasil bagi besar dapat mempersingkat rantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien parsial adalah hasil bagi bulat pada setiap tahap algoritma. Kalimat kunci: besar-kecilnya sisa memengaruhi nilai koefisien tahap selanjutnya (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap tahap pilih q dan r sehingga a = qb + r dengan r paling kecil yang tak negatif; untuk 367/151 diperoleh [2; 2, 3, 10, 2].</p>
  <h4>Contoh &amp; latihan</h4><p>367 = 2×151 + 65; 151 = 2×65 + 21; 65 = 3×21 + 2; 21 = 10×2 + 1; 2 = 2×1 + 0.</p>
  <h4>Batas Cakupan</h4><p>Latihan berfokus pada pembentukan koefisien, bukan sifat optimalitas aproksimasi yang dibahas di buku lain.</p>
  <h4>Keterkaitan</h4><p>Koefisien yang diperoleh dapat diuji dengan menyusun kembali pecahan dari tingkat terdalam.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menulis 21 dibagi 2 dengan hasil bagi 9, padahal sisa 1 menuntut hasil bagi 10.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011), untuk algoritma bilangan bulat dan representasi rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa menjelaskan alasan setiap koefisien dalam pembentukan pecahan lanjut.</p>
  <h4>Poin bahasan</h4><p>Kosakata: verifikasi, hasil bagi, dan jejak pembagian. Sudut pandang: pembahasan yang baik mengaitkan setiap angka dengan satu persamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jejak pembagian adalah daftar persamaan yang menunjukkan asal setiap koefisien. Kalimat kunci: jawaban dapat diaudit tanpa menebak pola (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat aᵢ = qᵢaᵢ₊₁ + aᵢ₊₂, lalu baca qᵢ secara berurutan; 373/153 menghasilkan [2; 2, 3, 1, 1, 9].</p>
  <h4>Contoh &amp; latihan</h4><p>373 = 2×153 + 67; 153 = 2×67 + 19; 67 = 3×19 + 10; 19 = 1×10 + 9; 10 = 1×9 + 1; 9 = 9×1 + 0.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan dibatasi pada verifikasi pembagian dan tidak membahas pembuktian teorema konvergen.</p>
  <h4>Keterkaitan</h4><p>Jejak yang rapi memudahkan latihan mandiri membentuk pecahan lanjut untuk 379/155.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memeriksa persamaan awal saja sehingga kesalahan koefisien di tahap akhir luput.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008), mengenai representasi bilangan rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa berlatih mandiri mengubah pecahan dengan sedikit tahap pembagian menjadi bentuk lanjut.</p>
  <h4>Poin bahasan</h4><p>Kosakata: tahap, rasio, dan sisa akhir. Sudut pandang: panjang rantai mengikuti struktur pembagian, bukan besarnya pembilang semata.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk lanjut diperoleh dengan mengganti setiap pembagian menjadi koefisien dan sisa berikutnya. Kalimat kunci: proses selesai setelah penyebut tahap berjalan menjadi satu dan sisa nol (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 379/155, lakukan pembagian berulang: 379 = 2×155 + 69; 155 = 2×69 + 17; 69 = 4×17 + 1; 17 = 17×1 + 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Koefisien dari persamaan tersebut adalah [2; 2, 4, 17], dengan konvergen terakhir 379/155.</p>
  <h4>Batas Cakupan</h4><p>Soal ini tidak meminta pembandingan galat ataupun pemilihan aproksimasi terbaik.</p>
  <h4>Keterkaitan</h4><p>Setelah memperoleh bentuk lanjut, langkah alami berikutnya ialah memeriksa konvergen yang dibangunnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memasukkan sisa 1 sebagai koefisien tambahan, padahal koefisien terakhirnya 17.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991), untuk hubungan pecahan lanjut dan rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa mengecek apakah konvergen yang dicatat sesuai dengan koefisien parsial.</p>
  <h4>Poin bahasan</h4><p>Kosakata: konvergen, pembilang, dan penyebut. Sudut pandang: pemeriksaan silang menguji hasil rekursi dan hasil pembagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ke-n adalah pecahan yang dibentuk dari pemotongan koefisien sampai tingkat ke-n. Kalimat kunci: setiap pemotongan memberi satu pecahan antara (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pₙ = aₙpₙ₋₁ + pₙ₋₂ dan qₙ = aₙqₙ₋₁ + qₙ₋₂; koefisien [2; 2, 3, 1, 1, 1, 2, 2] menghasilkan C₇ = 383/157.</p>
  <h4>Contoh &amp; latihan</h4><p>Deret konvergennya mencakup C₀ = 2/1, C₁ = 5/2, C₂ = 17/7, C₃ = 22/9, C₄ = 39/16, C₅ = 61/25, C₆ = 161/66, dan C₇ = 383/157.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dibatasi pada rekursi dan kecocokan nilai akhir; tidak menilai konvergen terbaik.</p>
  <h4>Keterkaitan</h4><p>Rekursi ini menjadi alat utama pada latihan konvergen di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menggeser indeks awal sehingga C₀ dan C₁ tertukar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan konvergen</h2></summary>
<p><strong>Catatan:</strong> Bab ini berfokus pada latihan perhitungan rekursi konvergen, perbandingan dua pecahan berdekatan, serta verifikasi identitas determinan.</p>
  <details>
  <summary><h3>A. Soal rekursi</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997), mengenai rekursi konvergen pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa menggunakan koefisien parsial untuk membangun pembilang dan penyebut secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Kosakata: rekursi, nilai awal, dan indeks. Sudut pandang: dua barisan bilangan dibangun serempak.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekursi konvergen menghubungkan setiap pembilang dan penyebut dengan dua tingkat sebelumnya. Kalimat kunci: nilai awal menentukan seluruh barisan berikutnya (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan p₋₂ = 0, p₋₁ = 1, q₋₂ = 1, q₋₁ = 0; pakai pₙ = aₙpₙ₋₁ + pₙ₋₂ dan rumus sepadan untuk qₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 389/159 dengan [2; 2, 4, 5, 1, 2], rekursi memberi C₂ = 22/9, C₃ = 115/47, dan C₅ = 389/159.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya perhitungan rekursif hingga indeks terakhir, bukan pembuktian sifat umum barisan.</p>
  <h4>Keterkaitan</h4><p>Pasangan barisan ini dapat dipakai untuk membandingkan hasil hitung langsung dengan konvergen.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memakai nilai awal pembilang pada barisan penyebut.</p>
  </details>
  <details>
  <summary><h3>B. Soal pembanding</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011), untuk penggunaan rekursi pada perhitungan diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa membandingkan nilai konvergen dari dua pemotongan berbeda tanpa mengubah koefisien.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pemotongan, urutan, dan pembanding. Sudut pandang: konvergen yang berdekatan tingkatnya tetap merupakan pecahan berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemotongan pada indeks tertentu mempertahankan koefisien sampai posisi itu saja. Kalimat kunci: pembandingan harus menyebut indeks agar hasilnya dapat ditafsirkan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung setiap pemotongan dengan rekursi pₙ/qₙ; pada [2; 2, 6, 1, 4, 2], C₂ = 32/13 dan C₅ = 397/161.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 397/161, C₁ = 5/2, C₂ = 32/13, C₃ = 37/15, C₄ = 180/73, dan C₅ = 397/161.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan hanya mencatat pecahan dan urutannya, tanpa membahas batas galat atau konvergen terbaik.</p>
  <h4>Keterkaitan</h4><p>Pembandingan indeks membantu mendeteksi perubahan saat sebuah koefisien besar muncul.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mengira C₂ sebagai 32/15 dengan mencampur penyebut dari tingkat berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008), mengenai perhitungan konvergen pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa menggabungkan pembentukan pecahan lanjut dan evaluasi konvergennya.</p>
  <h4>Poin bahasan</h4><p>Kosakata: integrasi langkah, koefisien, dan pecahan antara. Sudut pandang: hasil algoritma pembagian menjadi masukan rekursi.</p>
  <h4>Definisi &amp; notasi</h4><p>Soal campuran menautkan ekstraksi koefisien dengan penyusunan konvergen. Kalimat kunci: ketepatan tahap pertama menentukan semua pecahan berikutnya (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari 401/163, koefisien [2; 2, 5, 1, 3, 3] dimasukkan ke rekursi konvergen; diperoleh C₂ = 27/11 dan C₅ = 401/163.</p>
  <h4>Contoh &amp; latihan</h4><p>Konvergen berturut-turut ialah 2/1, 5/2, 27/11, 32/13, 123/50, dan 401/163.</p>
  <h4>Batas Cakupan</h4><p>Contoh berhenti pada konvergen yang berasal dari pecahan rasional tersebut.</p>
  <h4>Keterkaitan</h4><p>Urutan campuran ini menjadi bahan untuk menguji kecocokan solusi lengkap.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah memakai 3 sebagai koefisien sebelum angka 1 dalam urutan yang diberikan.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991), tentang pecahan rasional dan algoritma Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa menyajikan solusi konvergen dengan jejak yang dapat ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Kosakata: pembuktian hitung, substitusi, dan pemeriksaan akhir. Sudut pandang: pembahasan mengutamakan alasan di balik pecahan, bukan daftar jawaban saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembahasan lengkap mencatat koefisien, rekursi, lalu pencocokan hasil akhir. Kalimat kunci: setiap tahap dapat diperiksa secara terpisah (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk [2; 2, 4, 2, 2, 3], ulangi rekursi pembilang dan penyebut hingga indeks lima; hasil akhir harus sama dengan 409/167.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai yang diperoleh mencakup C₂ = 22/9, C₃ = 49/20, C₄ = 120/49, dan C₅ = 409/167.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak memperluas hasil menjadi klaim tentang semua pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Format pemeriksaan ini dapat diterapkan pada soal pemeriksaan konvergen berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah hanya memverifikasi pembilang akhir dan membiarkan penyebut tidak diperiksa.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997), tentang konvergen pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa menguji konsistensi daftar konvergen dengan koefisien yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Kosakata: konsistensi, pemotongan, dan pasangan bilangan. Sudut pandang: sebuah daftar benar bila tiap tingkat mematuhi aturan yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan konvergen menilai kesesuaian antara urutan koefisien dan nilai pecahan yang ditulis. Kalimat kunci: pemeriksaan dapat dilakukan tanpa mengulang seluruh pembagian Euclid (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rekursi p dan q pada [2; 2, 4, 1, 1, 8]; daftar berakhir dengan C₅ = 419/171.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutannya adalah C₀ = 2/1, C₁ = 5/2, C₂ = 22/9, C₃ = 27/11, C₄ = 49/20, dan C₅ = 419/171.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan tidak mencakup evaluasi akurasi terhadap bilangan lain.</p>
  <h4>Keterkaitan</h4><p>Kecermatan membaca daftar konvergen berguna saat menerjemahkan data pada soal cerita.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah melewatkan C₃ karena menganggap koefisien 1 tidak menghasilkan tingkat baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita mengubah hasil bagi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan pecahan lanjut ke masalah kontekstual rasio pengukuran, roda gigi, dan kalibrasi skala sederhana.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011), mengenai pemodelan bilangan rasional dalam konteks diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa mengambil pembilang dan penyebut yang relevan dari narasi sebelum menghitung.</p>
  <h4>Poin bahasan</h4><p>Kosakata: data, rasio, dan satuan. Sudut pandang: penerjemahan cerita menjadi pecahan mendahului algoritma.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio menyatakan perbandingan dua besaran yang sejenis atau telah diseragamkan satuannya. Kalimat kunci: angka yang dibaca harus sesuai dengan urutan besaran dalam pertanyaan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun rasio 421/173, lalu lakukan pembagian berulang untuk memperoleh [2; 2, 3, 3, 1, 5].</p>
  <h4>Contoh &amp; latihan</h4><p>421 = 2×173 + 75; 173 = 2×75 + 23; 75 = 3×23 + 6; 23 = 3×6 + 5; 6 = 1×5 + 1; 5 = 5×1 + 0.</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya menafsirkan bilangan yang sudah diberikan; tidak menetapkan satuan atau konteks dunia nyata tertentu.</p>
  <h4>Keterkaitan</h4><p>Setelah rasio terbaca tepat, koefisien dapat dibentuk secara mekanis pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah membalik 421/173 menjadi 173/421 karena urutan data tidak dicermati.</p>
  </details>
  <details>
  <summary><h3>B. Membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Hardy & Wright (2008), mengenai algoritma pembentukan pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa mengubah rasio pada soal cerita menjadi pecahan lanjut yang terurut.</p>
  <h4>Poin bahasan</h4><p>Kosakata: urutan hasil bagi, sisa, dan rasio. Sudut pandang: prosedur hitung mengikuti data yang sudah dimodelkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembentukan pecahan lanjut memecah rasio menjadi hasil bagi bulat dan sisa berulang. Kalimat kunci: susunan koefisien mencerminkan urutan pembagian (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan a = qb + r pada 431/177; urutan hasil baginya adalah [2; 2, 3, 2, 1, 7].</p>
  <h4>Contoh &amp; latihan</h4><p>431 = 2×177 + 77; 177 = 2×77 + 23; 77 = 3×23 + 8; 23 = 2×8 + 7; 8 = 1×7 + 1; 7 = 7×1 + 0.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi diri pada rasio positif dan pembagian bersisa, bukan penafsiran statistik.</p>
  <h4>Keterkaitan</h4><p>Koefisien yang dibentuk dapat dipakai untuk menghitung pecahan antara sebelum menarik simpulan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mempertahankan sisa lama 77 setelah pembagi berubah menjadi 23.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Niven, Zuckerman, & Montgomery (1991), terkait rekursi pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa menghitung konvergen dari hasil bagi yang sudah diubah menjadi pecahan lanjut.</p>
  <h4>Poin bahasan</h4><p>Kosakata: perhitungan bertingkat, konvergen, dan pembilang antara. Sudut pandang: angka cerita menghasilkan urutan pecahan yang dapat dihitung tahap demi tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Menghitung konvergen berarti mengevaluasi pemotongan koefisien secara berurutan. Kalimat kunci: hasil setiap tahap dipakai kembali pada tahap sesudahnya (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 433/179 dengan [2; 2, 2, 1, 1, 2, 2, 2], gunakan rekursi konvergen hingga C₇.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftarnya mencakup C₀ = 2/1, C₁ = 5/2, C₂ = 12/5, C₃ = 17/7, C₄ = 29/12, C₅ = 75/31, C₆ = 179/74, dan C₇ = 433/179.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada pembahasan mengenai galat relatif, pembatasan galat, atau pemilihan aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Nilai yang dihitung menjadi bukti numerik untuk simpulan tentang rasio pada soal.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyalin C₆ sebagai 179/75, meskipun penyebut rekursinya 74.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Khinchin (1997), mengenai pembacaan struktur pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa menyusun simpulan yang menjawab pertanyaan dengan merujuk hasil hitung.</p>
  <h4>Poin bahasan</h4><p>Kosakata: simpulan, bukti numerik, dan konteks. Sudut pandang: jawaban akhir harus kembali kepada makna rasio dalam narasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan matematis mengaitkan data, prosedur, dan hasil yang relevan. Kalimat kunci: angka akhir perlu diterangkan sesuai pertanyaan, bukan disalin tanpa konteks (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rasio 439/181, gunakan koefisien [2; 2, 2, 1, 5, 1, 3] dan pastikan konvergen terakhir kembali ke pecahan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Konvergen akhirnya C₆ = 439/181, setelah C₄ = 97/40 dan C₅ = 114/47.</p>
  <h4>Batas Cakupan</h4><p>Simpulan hanya berlaku bagi data rasional yang dinyatakan dalam soal, bukan untuk populasi atau keadaan lain.</p>
  <h4>Keterkaitan</h4><p>Pernyataan hasil yang jelas memudahkan pencatatan dan pemeriksaan jawaban pada subbab terakhir.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah menyebut 97/40 sebagai hasil akhir padahal masih ada dua koefisien tersisa.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Rujukan: Rosen (2011), mengenai komunikasi hasil perhitungan matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Siswa mencatat data, koefisien, dan konvergen dengan notasi yang mudah diperiksa.</p>
  <h4>Poin bahasan</h4><p>Kosakata: dokumentasi, urutan, dan hasil akhir. Sudut pandang: pencatatan yang terstruktur menjaga jejak perhitungan tetap terbaca.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil memuat pecahan asal, daftar koefisien, serta konvergen yang diperlukan. Kalimat kunci: susunan yang konsisten membantu menemukan kesalahan salin (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 443/183, ubah menjadi [2; 2, 2, 1, 1, 1, 9], lalu hitung konvergen dengan rekursi pembilang dan penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan konvergennya ialah 2/1, 5/2, 12/5, 17/7, 29/12, 46/19, dan 443/183.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan tidak meminta pembuktian teorema maupun penilaian kualitas aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Rekaman yang rapi menjadi bahan untuk meninjau kembali proses pembentukan dan pemeriksaan konvergen.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan khasnya ialah mencatat C₆ sebagai 46/19 dan lupa menambahkan konvergen akhir 443/183.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir ketepatan konvergen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan taksiran batas galat dasar konvergen |x - p_k/q_k| kurang dari 1/(q_k q_{k+1}) tanpa mengambil alih teori hampiran terbaik Buku 25.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: hasil bagi, sisa, konvergen; sudut pandang: membandingkan jejak Euclid dengan urutan pendekatan. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menautkan pembagian bersisa dengan pecahan lanjut dan konvergennya.</p>
  <h4>Poin bahasan</h4><p>Baca sisa secara berurutan, lalu cocokkan hasilnya dengan daftar konvergen.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen parsial ialah pecahan yang diperoleh dengan memotong pecahan lanjut setelah suatu suku (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk x = [a0; a1, ...], tetapkan p−2=0, p−1=1, q−2=1, q−1=0; hitung pn=anpn−1+pn−2 dan qn=anqn−1+qn−2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 449/185, pembagian 449=2×185+79 hingga 2=2×1+0 memberi [2; 2, 2, 1, 12, 2] dan C0 sampai C5: 2/1, 5/2, 12/5, 17/7, 216/89, 449/185.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pecahan rasional positif dan pemeriksaan konvergen; tidak membahas ukuran galat atau klaim konvergen terbaik.</p>
  <h4>Keterkaitan</h4><p>Urutan konvergen dari rekurensi dapat diperiksa silang dengan pembagian Euclid.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap setiap hasil bagi sebagai sisa; sisa harus kurang dari pembagi pada tahap yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: koefisien parsial, rasio, pemeriksaan; sudut pandang: audit konsistensi hitungan sebelum menerima tabel. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu memeriksa apakah daftar konvergen sesuai dengan koefisien pecahan lanjut.</p>
  <h4>Poin bahasan</h4><p>Bandingkan nilai pecahan sasaran dengan beberapa konvergen awal tanpa menyamakan kedekatan dengan optimalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kewajaran adalah uji aritmetika yang memastikan langkah dan hasil antara tidak bertentangan (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pn=anpn−1+pn−2 dan qn=anqn−1+qn−2, kemudian bandingkan pn/qn dengan pecahan sasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 457/189, pembagian bersisanya menghasilkan [2; 2, 2, 1, 1, 4, 1, 2]; C4=29/12 dan C7=457/189.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini memastikan konsistensi hitungan, bukan memberikan batas galat relatif.</p>
  <h4>Keterkaitan</h4><p>Sesudah tabel dinyatakan konsisten, pembaca dapat menyusun ringkasan temuan seperti pada subbab menyimpulkan.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan pembilang saja; penyebut juga menentukan nilai pecahan.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: pola, perubahan, simpulan; sudut pandang: merangkum bukti dari tabel, bukan menebak suku berikutnya. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menyusun simpulan terbatas berdasarkan urutan konvergen yang telah dihitung.</p>
  <h4>Poin bahasan</h4><p>Simpulan harus menyebut data yang mendukungnya serta hal yang belum dibuktikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan numerik ialah pernyataan ringkas yang mengikuti langsung dari data hitungan yang tersedia (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun setiap pasangan baru dengan pn=anpn−1+pn−2 dan qn=anqn−1+qn−2.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi 461/191, koefisien [2; 2, 2, 2, 1, 1, 6] memberi C2=12/5, C3=29/12, dan C6=461/191.</p>
  <h4>Batas Cakupan</h4><p>Jangan menggeneralisasi pola satu pecahan menjadi teorema tentang semua pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Simpulan yang berlandaskan angka dapat ditulis dalam catatan hasil pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Hindari menyatakan bahwa urutan selalu mendekati dengan cara yang sama hanya karena beberapa suku awal tampak teratur.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: notasi, indeks, rekaman; sudut pandang: dokumentasi agar pembaca dapat mengulang perhitungan. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menyajikan rasio sasaran, koefisien, dan konvergen dalam catatan yang mudah diaudit.</p>
  <h4>Poin bahasan</h4><p>Catatan yang baik memisahkan data masukan, proses, dan hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekaman perhitungan adalah susunan berindeks yang menyimpan koefisien serta pecahan hasil tiap tahap (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat Cn=pn/qn dengan pn=anpn−1+pn−2 dan qn=anqn−1+qn−2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 463/193, tulis [2; 2, 1, 1, 38] dan C0=2/1, C1=5/2, C2=7/3, C3=12/5, C4=463/193.</p>
  <h4>Batas Cakupan</h4><p>Gunakan notasi berindeks untuk data yang tersedia; subbab ini tidak menaksir ketepatan secara kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Rekaman terstruktur memudahkan latihan mandiri membentuk pecahan lanjut.</p>
  <h4>Kesalahan umum</h4><p>Jangan melewatkan indeks atau menyisipkan koefisien yang tidak muncul dari pembagian bersisa.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membentuk pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: algoritme, pembagian, koefisien; sudut pandang: latihan prosedural dengan pemeriksaan balik. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat mengubah pecahan rasional menjadi pecahan lanjut melalui pembagian Euclid.</p>
  <h4>Poin bahasan</h4><p>Teruskan pembagian sampai sisa nol, lalu baca hasil bagi sesuai urutannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut hingga adalah ekspresi berlapis yang memiliki sejumlah koefisien terbatas (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk N=d0D+r1, lanjutkan D=d1r1+r2 hingga sisa terakhir membagi habis tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 467/195, sisa berturut-turut 77, 41, 36, 5, 1, 0 menghasilkan [2; 2, 1, 1, 7, 5] dan C4=91/38.</p>
  <h4>Batas Cakupan</h4><p>Latihan dibatasi pada pembilang dan penyebut positif dengan penyebut tidak nol.</p>
  <h4>Keterkaitan</h4><p>Koefisien hasil pembagian menjadi masukan rekurensi konvergen.</p>
  <h4>Kesalahan umum</h4><p>Jangan berhenti pada sisa satu; pembagian terakhir diperlukan untuk menutup algoritme dengan sisa nol.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: verifikasi, pasangan pembilang-penyebut, identitas; sudut pandang: menguji tabel dari dua arah. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat memverifikasi konvergen menggunakan koefisien dan rasio akhir.</p>
  <h4>Poin bahasan</h4><p>Periksa rekurensi tiap baris serta kesamaan pecahan terakhir dengan rasio masukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi konvergen ialah pengujian bahwa pecahan berindeks mematuhi aturan pembentukan dan data akhir (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pn=anpn−1+pn−2 serta qn=anqn−1+qn−2; sederhanakan pn/qn bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 479/197, daftar [2; 2, 3, 6, 1, 3] berujung pada C5=479/197, dengan C2=17/7 dan C3=107/44.</p>
  <h4>Batas Cakupan</h4><p>Uji ini memeriksa kebenaran representasi rasional, bukan membahas sifat pendekatan optimum.</p>
  <h4>Keterkaitan</h4><p>Keterampilan verifikasi menjadi dasar membaca tabel kasus pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan tabel benar hanya karena suku awal cocok; telusuri setiap indeks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pecahan lanjut dan Euclid</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan secara eksplisit langkah-langkah algoritma Euclid, koefisien Bézout, dan konvergen kedua terakhir pecahan lanjut.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: algoritme Euclid, koefisien, urutan; sudut pandang: memakai data sisa sebagai jejak representasi. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menjelaskan hubungan antara pembagian Euclid dan koefisien pecahan lanjut.</p>
  <h4>Poin bahasan</h4><p>Urutan hasil bagi membentuk koefisien, sedangkan sisa menentukan kelanjutan pembagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritme Euclid adalah prosedur pembagian berulang yang berakhir ketika sisa menjadi nol (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika A=d0B+r1, lalu B=d1r1+r2, koefisien pecahan lanjut dibaca sebagai [d0; d1, d2, ...].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 487/201, jejak sisa 85, 31, 23, 8, 7, 1, 0 memberi [2; 2, 2, 1, 2, 1, 7] dan C6=487/201.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya mencakup representasi rasional melalui pembagian berulang.</p>
  <h4>Keterkaitan</h4><p>Koefisien yang ditemukan dapat dipakai untuk menghitung konvergen secara rekursif.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca sisa sebagai koefisien; koefisien berasal dari hasil bagi bulat.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: uji balik, hasil bagi, kesesuaian; sudut pandang: mengonfirmasi keluaran hitung dengan operasi asal. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menguji hasil pecahan lanjut melalui pengulangan pembagian dan rekurensi.</p>
  <h4>Poin bahasan</h4><p>Satu pemeriksaan memakai sisa, pemeriksaan lain memakai konvergen terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji balik adalah pemeriksaan hasil dengan menelusuri kembali operasi yang menghasilkan data tersebut (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek A=d0B+r1 pada setiap tahap dan hitung pn=anpn−1+pn−2, qn=anqn−1+qn−2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 491/203, koefisien [2; 2, 2, 1, 1, 2, 1, 4] memberi C4=29/12, C6=104/43, dan C7=491/203.</p>
  <h4>Batas Cakupan</h4><p>Uji balik menegaskan aritmetika untuk bilangan yang diberikan, bukan sifat umum semua pendekatan.</p>
  <h4>Keterkaitan</h4><p>Hasil yang lolos uji dapat diringkas menjadi simpulan berbasis data.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengubah koefisien terakhir saat membandingkan hasil, sebab itu mengubah rasio yang direkonstruksi.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: inferensi, bukti numerik, batas klaim; sudut pandang: menarik pernyataan hanya sejauh didukung hitungan. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat merumuskan simpulan tentang representasi rasional dari data pembagian.</p>
  <h4>Poin bahasan</h4><p>Nyatakan hubungan yang teramati dan bedakan dari klaim yang memerlukan pembuktian lebih luas.</p>
  <h4>Definisi &amp; notasi</h4><p>Inferensi terukur adalah kesimpulan yang lingkupnya tidak melampaui data atau aturan yang telah dibuktikan (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan rekurensi pn=anpn−1+pn−2 dan qn=anqn−1+qn−2 untuk menautkan koefisien dengan pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 499/205, koefisien [2; 2, 3, 3, 2, 1, 2] menghasilkan C2=17/7, C3=56/23, dan C6=499/205.</p>
  <h4>Batas Cakupan</h4><p>Simpulan tidak mencakup teorema tentang bilangan irasional atau kualitas konvergen.</p>
  <h4>Keterkaitan</h4><p>Pernyataan berbasis data ini dapat disimpan dengan format pencatatan yang konsisten.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut pola sementara sebagai hukum universal tanpa pembuktian.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: tabel, kolom, keterlacakan; sudut pandang: menyusun bukti hitung agar mudah diperiksa pembaca. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat mencatat jejak Euclid dan daftar konvergen secara teratur.</p>
  <h4>Poin bahasan</h4><p>Sajikan koefisien, sisa, serta konvergen dengan urutan yang tidak mengaburkan tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel keterlacakan menghubungkan setiap tahap pembagian dengan koefisien dan pecahan yang bersesuaian (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap baris, catat pembagian U=Vd+r serta rekurensi pn=anpn−1+pn−2 dan qn=anqn−1+qn−2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 503/207, tabel koefisien [2; 2, 3, 14, 2] memuat C2=17/7, C3=243/100, dan C4=503/207.</p>
  <h4>Batas Cakupan</h4><p>Penyajian dibatasi pada ketelitian notasi dan pelaporan hasil hitung.</p>
  <h4>Keterkaitan</h4><p>Tabel yang rapi menjadi bahan untuk pemeriksaan mandiri pada kasus berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatukan sisa dan konvergen dalam satu kolom karena keduanya mewakili besaran berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konvergen</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: rekurensi, indeks, validasi; sudut pandang: memeriksa nilai parsial satu demi satu. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menemukan kekeliruan konvergen dengan memeriksa hubungan antartahap.</p>
  <h4>Poin bahasan</h4><p>Validasi lokal pada setiap tahap mencegah kesalahan merambat sampai hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen pada indeks n adalah pecahan pn/qn yang dibentuk dari koefisien sampai indeks tersebut (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa silang pn=anpn−1+pn−2 dan qn=anqn−1+qn−2 untuk tiap indeks setelah nilai awal ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi 509/211, [2; 2, 2, 2, 1, 5, 2] memberi C3=29/12, C5=234/97, dan C6=509/211.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi urutan hingga; tidak membahas perilaku tak hingga.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan indeks merupakan bekal untuk membaca dan mengolah tabel pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan koefisien an+1 ketika menghitung Cn.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus tabel konvergen akar tiga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kajian kasus lengkap pembangunan dan verifikasi tabel konvergen akar tiga [1; 1, 2, 1, 2, ...] hingga konvergen kedelapan.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: entri, indeks, koefisien; sudut pandang: menafsirkan tabel kasus tanpa menambah klaim di luar datanya. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat membaca koefisien dan konvergen yang disajikan dalam tabel kasus.</p>
  <h4>Poin bahasan</h4><p>Perhatikan indeks setiap entri dan cocokkan pecahan terakhir dengan rasio yang dicantumkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel konvergen adalah susunan berindeks yang menampilkan pecahan parsial dari koefisien tertentu (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari koefisien an, bangun pn=anpn−1+pn−2 dan qn=anqn−1+qn−2.</p>
  <h4>Contoh &amp; latihan</h4><p>Data 521/215 memiliki [2; 2, 2, 1, 3, 8], dengan C3=17/7, C4=63/26, dan C5=521/215.</p>
  <h4>Batas Cakupan</h4><p>Nama kajian akar tiga menandai konteks tabel; contoh rasional ini tidak membuktikan sifat akar tiga.</p>
  <h4>Keterkaitan</h4><p>Pembacaan entri menjadi langkah awal sebelum menghitung atau menyusun laporan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan indeks C4 sebagai koefisien keempat tanpa melihat penomoran yang dimulai dari C0.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: nilai antara, rekurensi, substitusi; sudut pandang: memperoleh entri tabel dari koefisien secara bertahap. Rujukan: Hardy & Wright (2008).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menghitung konvergen berikutnya dengan menggunakan dua nilai sebelumnya.</p>
  <h4>Poin bahasan</h4><p>Hitung pembilang dan penyebut terpisah agar operasi tetap mudah ditelusuri.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghitungan rekursif membentuk nilai baru dari nilai pada dua indeks terdahulu (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koefisien an, gunakan pn=anpn−1+pn−2 dan qn=anqn−1+qn−2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 523/217, koefisien [2; 2, 2, 3, 1, 1, 5] menghasilkan C3=41/17, C5=94/39, dan C6=523/217.</p>
  <h4>Batas Cakupan</h4><p>Penghitungan dibatasi pada daftar koefisien hingga yang diberikan.</p>
  <h4>Keterkaitan</h4><p>Nilai yang dihitung dapat diperiksa melalui kecocokan tabel dan rasio sasaran.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan koefisien yang sama pada pembilang tetapi mengabaikannya pada penyebut.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: temuan, dukungan, cakupan; sudut pandang: merumuskan hasil kajian dari entri yang telah diperiksa. Rujukan: Niven, Zuckerman, & Montgomery (1991).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menyusun simpulan singkat yang merujuk pada angka tertentu dalam tabel.</p>
  <h4>Poin bahasan</h4><p>Pilih bukti berupa koefisien dan konvergen yang relevan, lalu batasi makna simpulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpulan tabel adalah pernyataan yang diturunkan dari nilai tercatat dan aturan pembentukannya (Niven, Zuckerman, &amp; Montgomery, 1991).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rekurensi pn=anpn−1+pn−2 dan qn=anqn−1+qn−2 sebagai dasar menilai konsistensi entri.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 541/223, [2; 2, 2, 1, 7, 4] memberi C3=17/7, C4=131/54, dan C5=541/223.</p>
  <h4>Batas Cakupan</h4><p>Simpulan hanya berlaku pada tabel dan rasio contoh yang sedang dikaji.</p>
  <h4>Keterkaitan</h4><p>Simpulan teruji dapat diubah menjadi laporan dengan mencantumkan bukti numeriknya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan bahwa semua tabel memiliki pola koefisien yang sama berdasarkan satu kasus.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: metode, hasil, uraian; sudut pandang: mengomunikasikan proses agar dapat direplikasi. Rujukan: Khinchin (1997).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat menulis laporan ringkas yang memisahkan prosedur, hasil, dan simpulan.</p>
  <h4>Poin bahasan</h4><p>Sertakan data pecahan, daftar koefisien, serta beberapa konvergen sebagai bukti.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan perhitungan adalah uraian terstruktur tentang data, langkah, keluaran, dan batas penafsiran (Khinchin, 1997).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan penggunaan pn=anpn−1+pn−2 dan qn=anqn−1+qn−2, lalu cantumkan Cn=pn/qn.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 547/225, laporan dapat memuat [2; 2, 3, 7, 1, 3], C3=124/51, C4=141/58, dan C5=547/225.</p>
  <h4>Batas Cakupan</h4><p>Laporan ini menyajikan satu kasus rasional dan tidak mengklaim hasil bagi bilangan lain.</p>
  <h4>Keterkaitan</h4><p>Format laporan yang terang memudahkan pencatatan serta peninjauan ulang hasil.</p>
  <h4>Kesalahan umum</h4><p>Jangan hanya melaporkan pecahan akhir tanpa menjelaskan koefisien atau cara mendapatkannya.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Kosakata: arsip, urutan, ringkasan; sudut pandang: menyimpan keluaran dengan bentuk yang praktis untuk dibandingkan. Rujukan: Rosen (2011).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik dapat mengarsipkan hasil pecahan lanjut beserta konvergen pentingnya.</p>
  <h4>Poin bahasan</h4><p>Rekam rasio asal, koefisien, dan indeks konvergen secara konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil adalah ringkasan permanen yang memungkinkan perhitungan diperiksa tanpa mengulang seluruh uraian (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan an serta pasangan pn dan qn yang memenuhi pn=anpn−1+pn−2 dan qn=anqn−1+qn−2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 557/229, catat [2; 2, 3, 5, 6], C3=90/37, dan C4=557/229.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan cukup memuat data utama; pembuktian teorema umum berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Arsip angka dapat menjadi bahan pembanding saat membaca kasus konvergen lain.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan pecahan sasaran dari catatan karena pembaca perlu memeriksa konvergen terakhir.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (6th ed., D. R. Heath-Brown &amp; J. Silverman, Eds.). Oxford University Press. ISBN 978-0-19-921986-5.</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-0-471-62546-9.</li>
  <li>Khinchin, A. Ya. (1997). <em>Continued Fractions</em> (Dover ed.). Dover Publications. ISBN 978-0-486-69630-0.</li>
  <li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Addison-Wesley. ISBN 978-0-321-50031-1.</li>
</ol>

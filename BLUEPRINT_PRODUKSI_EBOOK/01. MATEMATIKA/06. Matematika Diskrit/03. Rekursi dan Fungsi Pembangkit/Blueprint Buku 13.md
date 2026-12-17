<h1>Penyelesaian Rekursi: Substitusi dan Metode Penjumlahan</h1>

<p><strong>Catatan:</strong> Blueprint ini merancang struktur buku <em>Penyelesaian Rekursi: Substitusi dan Metode Penjumlahan</em> (Bidang 01. MATEMATIKA — Cabang 06. Matematika Diskrit — Rumpun 03. Rekursi dan Fungsi Pembangkit). Cakupan buku meliputi pembedaan bentuk rekursif dari solusi tertutup, substitusi mundur dan maju, penutupan deret geometri hingga, koefisien berubah dan substitusi variabel, substitusi rekursi berganda serta pembagian dua, perhitungan langkah substitusi dan pencegahan galat off-by-one, metode penjumlahan langsung dan faktor penjumlah, penjumlahan teleskop (pecahan parsial, faktorial, binomial, akar), eksplorasi tabel, metode tebak-dan-induksi, audit nilai awal, katalog kesalahan umum, latihan bertahap, soal cerita biaya bertingkat, perbandingan metode, taksiran laju pertumbuhan, serta kajian kasus pembelahan bakteri.</p>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> penyelesaian rekursi lewat substitusi dan metode penjumlahan; perumusan persamaan rekursi dari masalah menjadi milik Buku 12, akar karakteristik untuk kasus homogen menjadi milik Buku 14, penanganan non-homogen serta kondisi awal orde tinggi menjadi milik Buku 15, dan fungsi pembangkit menjadi milik Buku 16.</p>

<details>
<summary><h2>Bab 1: Gagasan menyelesaikan rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membedakan definisi rekursif dari bentuk tertutup, menetapkan prasyarat batas nilai awal, serta memetakan metode substitusi dan penjumlahan.</p>

  <details>
  <summary><h3>A. Makna solusi bentuk tertutup bagi barisan rekursif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan perbedaan komputasi berantai pada relasi rekursi dan evaluasi langsung lewat rumus eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bentuk rekursif dari solusi bentuk tertutup serta memeriksa apakah suatu rumus eksplisit memenuhi relasi yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan waktu evaluasi langsung a_n = f(n) dibanding evaluasi bertahap dari a_0 sampai a_n.</li>
    <li>Pengertian solusi bentuk tertutup sebagai ekspresi eksplisit dalam n tanpa merujuk suku sebelumnya.</li>
    <li>Dua syarat kelengkapan solusi: memenuhi persamaan rekursi untuk seluruh n pada domain dan cocok dengan seluruh nilai awal.</li>
    <li>Alasan beberapa rekursi diselesaikan dengan manipulasi langsung alih-alih metode akar karakteristik.</li>
    <li>Posisi metode substitusi dan penjumlahan sebagai fondasi sebelum teknik lanjutan di buku berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi rekursi orde pertama berbentuk a_n = G(a_{n-1}, n) untuk n &gt;= n_0 dengan nilai awal a_{n_0} = c. Fungsi eksplisit f: {n &gt;= n_0} -&gt; R disebut solusi bentuk tertutup apabila f(n_0) = c dan f(n) = G(f(n-1), n) untuk setiap n &gt; n_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kandidat f(n): (1) Substitusi n = n_0 dan periksa f(n_0) = a_{n_0}; (2) Substitusi a_{n-1} = f(n-1) ke ruas kanan rekursi; (3) Sederhanakan hingga identik dengan f(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = a_{n-1} + 3 dengan a_0 = 2, kandidat f(n) = 3n + 2 memberi f(0) = 2 dan f(n-1) + 3 = 3(n-1) + 2 + 3 = 3n + 2 = f(n), sehingga f valid. Latihan: Verifikasi apakah g(n) = 2^{n+1} - 1 adalah solusi a_n = 2a_{n-1} + 1 dengan a_0 = 1. Kunci: g(0) = 2^1 - 1 = 1 dan 2g(n-1) + 1 = 2(2^n - 1) + 1 = 2^{n+1} - 1 = g(n), valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan pengertian dan verifikasi solusi bentuk tertutup; perumusan relasi rekursi dari soal cerita menjadi milik Buku 12, sedangkan metode akar karakteristik menjadi milik Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan seluruh bab pada buku ini dan berhubungan langsung dengan hasil formulasi dari Buku 12. Sumber: Epp (2020), §5.7, hlm. 340-342; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus eksplisit sudah benar hanya karena cocok untuk a_0, a_1, dan a_2 tanpa memverifikasi kesamaan aljabar pada indeks umum n.</p>
  </details>

  <details>
  <summary><h3>B. Anatomi relasi rekursi: indeks, koefisien, dan suku beban</h3></summary>
  <p><strong>Catatan:</strong> Membedah komponen relasi rekursi agar pembaca dapat memilih strategi penyelesaian yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi suku rekursif, koefisien, pergeseran indeks, dan suku non-homogen f(n) pada persamaan rekursi orde pertama maupun pembagian indeks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran indeks n sebagai parameter ukuran masalah atau langkah waktu diskrit.</li>
    <li>Klasifikasi koefisien tetap c versus koefisien bergantung indeks c(n).</li>
    <li>Identifikasi suku tambahan g(n) yang tidak bergantung pada suku barisan sebelumnya.</li>
    <li>Perbedaan rekursi pengurangan indeks (n - 1, n - k) dan rekursi pembagian indeks (n/2, floor(n/2)).</li>
    <li>Dampak perubahan indeks awal n_0 = 0 atau n_0 = 1 terhadap ekspresi akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bentuk umum a_n = c_n * a_{n-1} + g(n), c_n adalah koefisien pengali, g(n) adalah suku beban (inhomogeneity), dan n - 1 adalah indeks pendahulu. Jika c_n konstan c, relasi disebut berkoefisien tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan struktur empat langkah: (1) Tentukan semua indeks di ruas kanan; (2) Catat koefisien setiap suku a_j; (3) Isolasi suku g(n) yang bebas dari barisan; (4) Tetapkan domain n &gt;= n_0 beserta nilai awalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada b_n = 2b_{n-1} + n^2 untuk n &gt;= 1, b_0 = 4, koefisien tetap c = 2, indeks mundur 1 langkah, dan suku beban g(n) = n^2. Latihan: Tentukan komponen c_n, indeks pendahulu, dan g(n) dari T(n) = n * T(n-1) + 5 untuk n &gt;= 2. Kunci: c_n = n (tidak konstan), indeks pendahulu n - 1, suku beban g(n) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan berhenti pada identifikasi struktur persamaan; solusi sistematis untuk kasus non-homogen orde tinggi menggunakan solusi khusus menjadi milik Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung sebelum memilih antara substitusi berulang (Bab 2) dan metode penjumlahan (Bab 5). Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 1-2; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan suku konstanta aditif seperti +5 ke dalam koefisien pengali atau mengabaikan syarat domain n &gt;= n_0.</p>
  </details>

  <details>
  <summary><h3>C. Peran nilai awal dalam menjamin ketunggalan solusi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa satu relasi rekursi menghasilkan keluarga solusi tak hingga jika kondisi awal tidak ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dan membuktikan secara ringkas bahwa nilai awal menentukan satu solusi tunggal dari keluarga solusi umum rekursi orde pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluarga solusi dengan parameter bebas C ketika kondisi awal dihilangkan.</li>
    <li>Pembuktian ketunggalan sederhana dengan induksi matematika pada n &gt;= n_0.</li>
    <li>Pengaruh kesalahan satu digit pada nilai awal terhadap pertumbuhan suku besar.</li>
    <li>Kasus khusus ketika persamaan tidak bergantung pada nilai awal pada domain tergeser.</li>
    <li>Konsistensi antara banyaknya syarat awal dan kedalaman indeks pendahulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk relasi orde satu a_n = G(a_{n-1}, n) pada n &gt; n_0, pasangan (relasi, a_{n_0} = c) menentukan barisan tunggal bila G merupakan fungsi terdefinisi baik pada setiap pasangan (nilai, n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema induksi ketunggalan: Misalkan (a_n) dan (b_n) sama-sama memenuhi relasi dan a_{n_0} = b_{n_0}. Basis: a_{n_0} = b_{n_0}. Langkah induksi: jika a_{k-1} = b_{k-1}, maka a_k = G(a_{k-1}, k) = G(b_{k-1}, k) = b_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi a_n = 2a_{n-1} dipenuhi oleh a_n = C * 2^n untuk sebarang C. Saat a_0 = 5, hanya C = 5 yang valid sehingga a_n = 5 * 2^n tunggal. Latihan: Tentukan nilai C sehingga a_n = C * 3^n - 1 memenuhi a_n = 3a_{n-1} + 2 dengan a_1 = 8. Kunci: C * 3^1 - 1 = 8 memberi 3C = 9, jadi C = 3 dan a_n = 3^{n+1} - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada rekursi orde pertama dan pengingat peran nilai awal; penentuan nilai awal simultan pada rekursi non-homogen orde tinggi menjadi milik Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Berlanjut ke Bab 10 tentang verifikasi solusi memakai nilai awal. Sumber: Epp (2020), §5.6-5.7; Lehman, Leighton, &amp; Meyer (2015), Ch. 5 &amp; Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kondisi awal pada n = 1 ke rumus yang diturunkan dengan asumsi n_0 = 0 tanpa menggeser eksponen atau indeks.</p>
  </details>

  <details>
  <summary><h3>D. Kapan memilih substitusi, penjumlahan, atau tabel eksplorasi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan matriks pemilihan taktis berdasarkan bentuk relasi sebelum masuk ke hitungan detail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan bentuk relasi rekursi ke metode penyelesaian paling ringkas: substitusi maju/mundur, penjumlahan teleskop, atau tabel pola.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekursi a_n - a_{n-1} = g(n) langsung cocok dengan penjumlahan teleskop.</li>
    <li>Rekursi a_n = r * a_{n-1} + g(n) dengan r konstan cocok dengan substitusi mundur lalu deret geometri.</li>
    <li>Rekursi koefisien berubah a_n = c_n * a_{n-1} + g(n) cocok dengan faktor penjumlah atau substitusi bertahap.</li>
    <li>Rekursi pembagian indeks T(n) = aT(n/b) + f(n) cocok dengan substitusi berulang pada pangkat b.</li>
    <li>Kapan tabel eksplorasi membantu merumuskan dugaan sebelum dibuktikan dengan induksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi penyelesaian dikatakan efisien bila meminimalkan langkah aljabar berulang dan menghasilkan bentuk tertutup yang segera dapat diverifikasi dengan induksi matematika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan cepat: (1) Jika koefisien a_{n-1} adalah 1 -&gt; gunakan teleskop/penjumlahan; (2) Jika koefisien konstan r != 1 -&gt; substitusi mundur menjadi jumlah berbobot r^k; (3) Jika indeks terbagi b -&gt; substitusi dengan n = b^k; (4) Jika pola belum tampak -&gt; bangun tabel 6 suku pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi a_n = a_{n-1} + 4n lebih cepat dijumlahkan secara teleskop menjadi a_0 + 2n(n+1), bukan dikalikan faktor pangkat. Latihan: Pilih metode paling ringkas untuk T(n) = 2T(n/2) + n dengan T(1) = 1. Kunci: Substitusi mundur dengan n = 2^k menghasilkan jumlah k+1 suku bernilai n, yakni T(n) = n(log_2 n + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi peta pemilihan metode dalam lingkup buku ini; perbandingan menyeluruh antar teknik dilakukan di Bab 15, dan fungsi pembangkit tetap menjadi milik Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pengenalan bentuk (1.B) dengan teknik praktis di Bab 2, 5, 6, 7, dan 8. Sumber: Cormen et al. (2022), Ch. 4 (§4.3-4.4); Graham, Knuth, &amp; Patashnik (1994), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan substitusi berulang panjang pada relasi selisih sederhana yang sebenarnya langsung selesai dalam satu baris teleskop.</p>
  </details>

  <details>
  <summary><h3>E. Standar pembuktian hasil substitusi dengan induksi</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa substitusi dan pola tabel menghasilkan konjektur yang wajib ditutup dengan bukti induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti induksi lengkap (basis, hipotesis, langkah induktif, simpulan) untuk mengesahkan rumus eksplisit hasil substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran pola substitusi sebagai alat penemuan (heuristik), bukan bukti deduktif penuh.</li>
    <li>Kewajiban mencocokkan nilai awal pada basis induksi.</li>
    <li>Penggunaan hipotesis induksi pada n = k untuk membuktikan klaim pada n = k + 1.</li>
    <li>Penyesuaian batas bawah ketika pembuktian memerlukan induksi kuat.</li>
    <li>Struktur penulisan bukti yang ringkas dan dapat diaudit baris demi baris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pernyataan P(n) yang menyatakan a_n = f(n), induksi matematika memverifikasi: (i) P(n_0) benar, dan (ii) untuk setiap k &gt;= n_0, P(k) berimplikasi P(k + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka bukti empat baris: Basis: hitung a_{n_0} dan f(n_0). Hipotesis: asumsikan a_k = f(k) untuk suatu k &gt;= n_0. Langkah induktif: a_{k+1} = G(a_k, k+1) = G(f(k), k+1) = f(k+1). Simpulan: P(n) berlaku bagi semua n &gt;= n_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dugaan a_n = 2^n - 1 untuk a_n = 2a_{n-1} + 1, a_0 = 0. Basis n = 0: f(0) = 1 - 1 = 0 = a_0. Langkah: a_{k+1} = 2(2^k - 1) + 1 = 2^{k+1} - 1. Terbukti. Latihan: Buktikan dengan induksi bahwa a_n = a_{n-1} + 2n - 1, a_0 = 0 memiliki solusi a_n = n^2. Kunci: Basis a_0 = 0 = 0^2; langkah a_{k+1} = k^2 + 2(k+1) - 1 = k^2 + 2k + 1 = (k+1)^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan induksi sebatas alat pengesahan rumus rekursi; teori induksi terstruktur dan pembuktian umum berada di ranah Logika Matematika (cabang 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar wajib untuk seluruh latihan di Bab 2, 7, 9, dan 12. Sumber: Epp (2020), §5.7, hlm. 345-349; Rosen (2019), §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada frase 'dan seterusnya' sesudah tiga kali substitusi tanpa menutup argumen dengan induksi formal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Metode substitusi berulang</h2></summary>
<p><strong>Catatan:</strong> Bab inti berjumlah enam subbab yang mengupas substitusi mundur dan maju secara bertahap untuk relasi linear orde satu berkoefisien tetap maupun berubah.</p>

  <details>
  <summary><h3>A. Substitusi mundur: membuka rekursi lapis demi lapis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan mekanisme membuka a_n ke dalam a_{n-1}, a_{n-2}, hingga a_{n-k} secara tertib tanpa menyederhanakan terlalu cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan ekspansi substitusi mundur sedikitnya tiga langkah dan membaca pola koefisien serta suku tambahan secara presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan menjaga struktur ekspresi (misalnya menulis 2(2a_{n-2} + 1) + 1) sebelum mereduksi.</li>
    <li>Penandaan indeks k sebagai banyaknya substitusi yang sudah dijalankan.</li>
    <li>Konsistensi antara pangkat koefisien dan indeks suku a_{n-k}.</li>
    <li>Identifikasi saat ekspansi berhenti tepat di nilai awal a_{n_0}.</li>
    <li>Pencatatan jumlah suku pada bagian deret tambahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi mundur (backward substitution atau unwinding) adalah proses mengganti suku a_{n-j} pada ruas kanan persamaan rekursi dengan definisi rekursifnya untuk j = 1, 2, ..., k secara berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a_n = r*a_{n-1} + c: langkah 1 memberi r*a_{n-1} + c; langkah 2 memberi r^2*a_{n-2} + r*c + c; langkah k memberi r^k*a_{n-k} + c * sum_{j=0}^{k-1} r^j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 3a_{n-1} + 2 dengan a_0 = 1: a_n = 3(3a_{n-2}+2)+2 = 3^2 a_{n-2} + 2(3+1) = 3^k a_{n-k} + 2(3^{k-1}+...+1). Saat k = n, a_n = 3^n(1) + 2((3^n-1)/2) = 2*3^n - 1. Latihan: Ekspansikan b_n = 2b_{n-1} + 5 hingga langkah ke-k dan substitusi b_0 = 1. Kunci: b_n = 2^k b_{n-k} + 5(2^k - 1); untuk k = n diperoleh b_n = 2^n + 5(2^n - 1) = 6*2^n - 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas substitusi mundur pada satu suku pendahulu; kasus bercabang atau dua suku pendahulu dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk deret geometri dan penjumlahan suku pada Bab 2.C serta Bab 4. Sumber: Rosen (2019), §8.1; Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan hasil kali konstan terlalu dini (misal menulis 6+2=8 alih-alih 2*3+2) sehingga pola pangkat tertutup.</p>
  </details>

  <details>
  <summary><h3>B. Substitusi maju: membangun pola dari nilai awal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arah sebaliknya, yaitu menghitung a_0, a_1, a_2, a_3 dari awal tanpa menyederhanakan nilai numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan substitusi maju secara simbolik agar rumus umum tampak jelas dari suku-suku kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan arah substitusi maju versus mundur untuk mengenali pola.</li>
    <li>Teknik menyimpan suku sebagai ekspresi terstruktur bukan bilangan tunggal.</li>
    <li>Penempatan kondisi awal a_0 langsung pada baris pertama.</li>
    <li>Validitas strategi ini untuk relasi yang memiliki suku bergantung n seperti +n atau +2^n.</li>
    <li>Pemeriksaan lintas arah dengan substitusi mundur untuk mencegah salah indeks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi maju (forward substitution) adalah evaluasi berurutan a_{n_0+1}, a_{n_0+2}, a_{n_0+3}, ... dengan menyubstitusikan ekspresi simbolik suku sebelumnya sehingga pola sebagai fungsi n terbaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a_n = a_{n-1} + g(n): a_1 = a_0 + g(1), a_2 = a_0 + g(1) + g(2), ..., a_n = a_0 + sum_{i=1}^{n} g(i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 2a_{n-1} + 1, a_0 = 3: a_1 = 2*3 + 1, a_2 = 2^2*3 + 2 + 1, a_3 = 2^3*3 + 2^2 + 2 + 1. Polanya a_n = 3*2^n + (2^n - 1) = 4*2^n - 1. Latihan: Gunakan substitusi maju untuk menebak rumus a_n = a_{n-1} + 2n dengan a_0 = 1. Kunci: a_1 = 1+2, a_2 = 1+2+4, a_3 = 1+2+4+6; pola a_n = 1 + n(n+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penemuan pola awal pada rekursi orde pertama; pengesahan matematis tetap memerlukan induksi (Subbab 1.E).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat selaras dengan pembuatan tabel substitusi pada Bab 8. Sumber: Epp (2020), §5.7, hlm. 340-344.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung hasil numerik (misal a_3 = 31) sehingga hubungan pangkat 2^n dan nilai awal a_0 tidak kelihatan.</p>
  </details>

  <details>
  <summary><h3>C. Menutup deret geometri yang muncul saat substitusi</h3></summary>
  <p><strong>Catatan:</strong> Merinci evaluasi jumlah hingga geometri saat koefisien r konstan dan mengantisipasi kasus batas r = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi deret geometri hingga dalam hasil substitusi mundur untuk r != 1 maupun r = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus jumlah hingga sum_{j=0}^{k-1} r^j = (r^k - 1)/(r - 1) untuk r != 1.</li>
    <li>Penanganan kasus khusus r = 1 yang menghasilkan k alih-alih pembagian nol.</li>
    <li>Adaptasi rumus untuk rasio pecahan 0 &lt; r &lt; 1 atau rasio negatif r &lt; 0.</li>
    <li>Batas indeks penjumlahan ketika nilai awal berada pada n_0 = 1 alih-alih n_0 = 0.</li>
    <li>Pemeriksaan ulang dengan substitusi k = 1 dan k = 2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r != 1 dan bilangan bulat k &gt;= 1, deret geometri hingga didefinisikan oleh S_k(r) = 1 + r + r^2 + ... + r^{k-1} = (r^k - 1)/(r - 1). Untuk r = 1, S_k(1) = k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi umum a_n = r*a_{n-1} + c dengan nilai awal a_0 adalah: a_n = r^n*a_0 + c*(r^n - 1)/(r - 1) jika r != 1, dan a_n = a_0 + c*n jika r = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = (1/2)a_{n-1} + 4, a_0 = 2: diperoleh a_n = 2*(1/2)^n + 4*(1 - (1/2)^n)/(1/2) = 8 - 6*(1/2)^n. Latihan: Selesaikan a_n = -2a_{n-1} + 3 dengan a_0 = 0. Kunci: a_n = 3*((-2)^n - 1)/(-2 - 1) = 1 - (-2)^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk jumlah geometri berkoefisien tetap; deret aritmetika-geometri yang muncul dari g(n) = n dibahas di Bab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dari ekspansi 2.A dan menjadi modal utama untuk Bab 4 dan Bab 14. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2-2.3; Rosen (2019), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis batas atas eksponen menjadi r^{k-1} - 1 atau keliru membagi dengan (1 - r) alih-alih (r - 1) tanpa membalik tanda pembilang.</p>
  </details>

  <details>
  <summary><h3>D. Substitusi pada suku beban bergantung n (linear dan eksponensial)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus g(n) tidak konstan, yaitu polinomial linear atau eksponensial c^n, memakai manipulasi deret dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspresikan hasil substitusi mundur ketika g(n) = d*n atau g(n) = q^n serta menyederhanakan penjumlahannya secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi a_n = r*a_{n-1} + q^n menghasilkan deret geometri dengan rasio (q/r).</li>
    <li>Pemisahan kasus resonansi saat q = r yang menghasilkan faktor n*r^n.</li>
    <li>Penggunaan identitas sum_{j=0}^{k-1} j*x^j untuk suku beban linear g(n) = d*n.</li>
    <li>Pengecekan indeks g(n - j) agar tidak tertukar dengan g(j).</li>
    <li>Verifikasi nilai pada n = 0, 1, 2 setelah penyederhanaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a_n = r*a_{n-1} + g(n) dengan nilai awal a_0, substitusi penuh sebanyak n langkah menghasilkan a_n = r^n*a_0 + sum_{j=0}^{n-1} r^j * g(n - j).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika g(n) = q^n: (1) Untuk q != r, sum_{j=0}^{n-1} r^j q^{n-j} = q*(q^n - r^n)/(q - r); (2) Untuk q = r, sum_{j=0}^{n-1} r^j r^{n-j} = n*r^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 2a_{n-1} + 2^n dengan a_0 = 1, substitusi menghasilkan 2^n*1 + sum_{j=0}^{n-1} 2^j * 2^{n-j} = 2^n + n*2^n = (n+1)2^n. Latihan: Tentukan solusi a_n = 2a_{n-1} + 3^n dengan a_0 = 1. Kunci: a_n = 2^n + 3*(3^n - 2^n)/(3 - 2) = 3^{n+1} - 2^{n+1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyelesaikan suku beban sederhana dengan substitusi langsung; teori umum solusi khusus dan metode koefisien tak tentu menjadi milik Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 2.C menuju teknik penjumlahan sistematis di Bab 5. Sumber: Rosen (2019), §8.1-8.2; Graham, Knuth, &amp; Patashnik (1994), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis g(j) alih-alih g(n - j) di dalam tanda sigma sehingga urutan pembobotan pangkat r^j terbalik.</p>
  </details>

  <details>
  <summary><h3>E. Substitusi pada koefisien bergantung indeks (munculnya faktorial)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana koefisien seperti c_n = n atau c_n = n/(n-1) membentuk hasil kali berantai atau pembatalan faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspresikan solusi rekursi a_n = c_n * a_{n-1} + g(n) dengan menyusun hasil kali koefisien menjadi faktorial atau pecahan tereduksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk murni a_n = c_n * a_{n-1} menghasilkan a_n = a_{n_0} * prod_{i=n_0+1}^{n} c_i.</li>
    <li>Pengenalan faktorial n! saat c_n = n dan rasio faktorial saat c_n = n + d.</li>
    <li>Pembatalan berantai pada koefisien rasional seperti c_n = (n+1)/n.</li>
    <li>Penambahan suku g(n) dengan membagi kedua ruas dengan hasil kali faktor penjumlah.</li>
    <li>Pemeriksaan domain agar tidak terjadi pembagian dengan nol pada faktor penyebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor penjumlah (summation factor) s_n dipilih sehingga s_n * c_n = s_{n-1}. Mengalikan kedua ruas a_n = c_n*a_{n-1} + g(n) dengan s_n mengubah relasi menjadi s_n*a_n = s_{n-1}*a_{n-1} + s_n*g(n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk c_n = (a_n koefisien) dengan n &gt;= 1: s_n = 1 / prod_{i=1}^{n} c_i. Setelah dikalikan, S_n = s_n*a_n diselesaikan dengan penjumlahan biasa S_n = S_0 + sum_{k=1}^{n} s_k*g(k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = ((n+1)/n) * a_{n-1} untuk n &gt;= 1 dengan a_0 = 2, substitusi memberi a_n = [(n+1)/n]*[n/(n-1)]*...*[2/1]*a_0 = 2(n+1) (cek n = 1: a_1 = (2/1)*2 = 4, cocok dengan 2(1+1) = 4). Latihan: Selesaikan a_n = n*a_{n-1} untuk n &gt;= 1 dengan a_0 = 3. Kunci: a_n = 3*n!.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rekursi orde pertama berkoefisien berubah; persamaan diferensial atau rekursi nonlinear berderajat tinggi di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk metode penjumlahan teleskop (Bab 6) dan rekursi berganda (Bab 3). Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2, hlm. 27-29.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyesuaikan pembagian penjumlahan sehingga faktor s_n tertinggal di ruas kiri saat mencari nilai akhir a_n.</p>
  </details>

  <details>
  <summary><h3>F. Rekursi nonlinear sederhana lewat substitusi variabel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan transformasi substitusi variabel (seperti logaritma atau kebalikan) agar relasi nonlinear kembali menjadi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali substitusi variabel b_n = log(a_n), b_n = 1/a_n, atau b_n = a_n^2 untuk mereduksi rekursi menjadi linear yang dapat diselesaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi b_n = log_c(a_n) untuk relasi perkalian atau perpangkatan a_n = a_{n-1}^p * c.</li>
    <li>Transformasi b_n = 1/a_n untuk relasi berbentuk pecahan a_n = a_{n-1}/(1 + k*a_{n-1}).</li>
    <li>Transformasi b_n = a_n^2 untuk relasi akar kuadrat seperti a_n = sqrt(a_{n-1} + c).</li>
    <li>Kewajiban mentransformasi nilai awal ke variabel baru b_{n_0}.</li>
    <li>Kewajiban mengembalikan hasil b_n ke variabel asli a_n di akhir langkah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi variabel adalah pemilihan fungsi bijektif phi pada domain nilai barisan sehingga b_n = phi(a_n) memenuhi relasi rekursi linear yang lebih sederhana untuk diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur empat tahap: (1) Pilih phi yang melinierkan operasi dominan; (2) Hitung b_0 = phi(a_0); (3) Selesaikan b_n dengan substitusi atau penjumlahan; (4) Balikkan a_n = phi^{-1}(b_n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1}^2 dengan a_0 = 3, ambil b_n = log_3(a_n) sehingga b_n = 2b_{n-1} dan b_0 = 1. Hasilnya b_n = 2^n, maka a_n = 3^{2^n}. Latihan: Selesaikan a_n = a_{n-1}/(1 + a_{n-1}) untuk n &gt;= 1 dengan a_0 = 1/2. Kunci: Ambil b_n = 1/a_n sehingga b_n = b_{n-1} + 1 dan b_0 = 2; maka b_n = n + 2 sehingga a_n = 1/(n + 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat transformasi variabel elementer satu langkah; analisis sistem dinamik diskrit dan rekursi Riccati umum di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan rekursi pembagian indeks pada Bab 7 yang memakai substitusi n = 2^k. Sumber: Rosen (2019), §8.1; Lehman, Leighton, &amp; Meyer (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menerapkan invers phi^{-1} pada tahap akhir sehingga menuliskan rumus b_n sebagai jawaban untuk a_n.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Substitusi pada rekursi berganda</h2></summary>
<p><strong>Catatan:</strong> Membahas substitusi bertahap pada rekursi dengan lebih dari satu suku pendahulu atau cabang rekursi untuk mengenali pertumbuhan dan pohon panggilan tanpa memakai akar karakteristik.</p>

  <details>
  <summary><h3>A. Rekursi dua suku pendahulu: struktur cabang substitusi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana membuka a_n = c_1 a_{n-1} + c_2 a_{n-2} menyebabkan jumlah suku membelah di tiap lapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspresikan dua sampai tiga langkah ekspansi pada rekursi dua suku dan mengidentifikasi lonjakan jumlah suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan rantai linear pada orde satu dibanding pohon biner pada orde dua.</li>
    <li>Penampilan koefisien binomial pada ekspansi a_n = a_{n-1} + a_{n-2}.</li>
    <li>Mengapa substitusi langsung menjadi berat bila suku tidak digabung secara sistematis.</li>
    <li>Penggunaan dua syarat awal a_0 dan a_1 sebagai daun penghenti ekspansi.</li>
    <li>Peran ekspansi ini sebagai intuisi pertumbuhan eksponensial sebelum Bab 16.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi berganda (multi-term recurrence) berorde k berbentuk a_n = G(a_{n-1}, a_{n-2}, ..., a_{n-k}, n) yang memerlukan k nilai awal agar barisan terdefinisi tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a_n = a_{n-1} + a_{n-2}: lapis 1 -&gt; a_{n-1} + a_{n-2}; lapis 2 -&gt; 2a_{n-2} + a_{n-3}; lapis 3 -&gt; 3a_{n-3} + 2a_{n-4}; lapis j -&gt; F_{j+1}*a_{n-j} + F_j*a_{n-j-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Fibonacci F_n = F_{n-1} + F_{n-2} dengan F_0 = 0, F_1 = 1, tiga langkah substitusi pada F_5 memberi F_5 = F_4 + F_3 = 2F_3 + F_2 = 3F_2 + 2F_1 = 5F_1 + 3F_0 = 5. Latihan: Ekspansikan a_n = 2a_{n-1} + a_{n-2} hingga tersisa suku a_{n-3} dan a_{n-4}. Kunci: a_n = 2(2a_{n-2}+a_{n-3})+a_{n-2} = 5a_{n-2} + 2a_{n-3} = 12a_{n-3} + 5a_{n-4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk ekspansi substitusi dan pengenalan pola; pencarian rumus tertutup dengan akar karakteristik menjadi milik Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi rekursi cabang pembagian indeks di Bab 7. Sumber: Graham, Knuth, &amp; Patashnik (1994), §6.6; Epp (2020), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti hanya suku pertama a_{n-1} dan membiarkan suku kedua tertinggal pada lapis indeks yang tidak seragam sehingga koefisien salah gabung.</p>
  </details>

  <details>
  <summary><h3>B. Membuka cabang kembar dengan faktor pengali seragam</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan kasus khusus ketika dua panggilan rekursif berukuran sama, seperti T(n) = 2T(n - 1) + c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan suku kembar pada setiap lapis substitusi agar pohon panggilan kembali terkompresi menjadi satu ekspresi linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan pola T(n) = T(n-1) + T(n-1) + g(n) sebagai 2T(n-1) + g(n).</li>
    <li>Pemetaan banyak daun pohon panggilan pada kedalaman k sebagai 2^k.</li>
    <li>Akumulasi biaya simpul internal di setiap tingkat pohon.</li>
    <li>Penggunaan induksi untuk memvalidasi jumlah total simpul pohon.</li>
    <li>Contoh klasik: teka-teki Menara Hanoi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi bercabang kembar berjarak seragam memiliki bentuk T(n) = b * T(n - d) + g(n) dengan b &gt;= 2 merupakan faktor percabangan dan d &gt;= 1 langkah pengurangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk T(n) = b*T(n - 1) + c: setelah k langkah diperoleh T(n) = b^k * T(n - k) + c*(b^k - 1)/(b - 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Menara Hanoi, T(n) = 2T(n - 1) + 1 dengan T(1) = 1. Ekspansi k = n - 1 memberi T(n) = 2^{n-1}*T(1) + (2^{n-1} - 1) = 2^n - 1. Latihan: Selesaikan T(n) = 3T(n - 1) + 2 dengan T(0) = 1. Kunci: T(n) = 3^n(1) + 2*(3^n - 1)/2 = 2*3^n - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk cabang dengan ukuran submasalah identik; kasus cabang tidak simetris dibahas dengan batas atas/bawah pada Subbab 3.D.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan contoh klasik Menara Hanoi di Buku 12 dan laju eksponensial di Bab 16. Sumber: Rosen (2019), §8.1; Cormen et al. (2022), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan biaya lapis sebagai k*c alih-alih mengalikan jumlah simpul b^j pada tiap kedalaman j.</p>
  </details>

  <details>
  <summary><h3>C. Rekursi bersistem dua barisan saling terhubung</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan substitusi eliminasi pada dua persamaan rekursi yang saling merujuk satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeliminasi satu variabel barisan dari sistem rekursi 2x2 menjadi satu persamaan rekursi tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum sistem a_n = p*a_{n-1} + q*b_{n-1} dan b_n = r*a_{n-1} + s*b_{n-1}.</li>
    <li>Teknik substitusi mundur satu langkah untuk mengeliminasi b_n.</li>
    <li>Metode penjumlahan dan pengurangan dua barisan untuk menghasilkan bentuk tertutup simetris.</li>
    <li>Pemisahan nilai awal a_0 dan b_0 saat mengembalikan variabel kedua.</li>
    <li>Contoh aplikasi pada pertumbuhan populasi dua kelas usia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem rekursi linear kopel dua barisan adalah pasangan relasi yang menyatakan suku a_n dan b_n secara bersama-sama dalam a_{n-1} dan b_{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sistem simetris a_n = p*a_{n-1} + q*b_{n-1} dan b_n = q*a_{n-1} + p*b_{n-1}: bentuk jumlah S_n = a_n + b_n = (p+q)*S_{n-1} dan selisih D_n = a_n - b_n = (p-q)*D_{n-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika a_n = 2a_{n-1} + b_{n-1} dan b_n = a_{n-1} + 2b_{n-1} dengan a_0 = 3, b_0 = 1, maka S_n = 3S_{n-1} (S_0 = 4 =&gt; S_n = 4*3^n) dan D_n = D_{n-1} (D_0 = 2 =&gt; D_n = 2). Diperoleh a_n = (S_n+D_n)/2 = 2*3^n + 1 dan b_n = 2*3^n - 1. Latihan: Tentukan S_n dan D_n bila a_n = 3a_{n-1} + b_{n-1} dan b_n = a_{n-1} + 3b_{n-1} dengan a_0 = 2, b_0 = 0. Kunci: S_n = 2*4^n, D_n = 2*2^n, sehingga a_n = 4^n + 2^n dan b_n = 4^n - 2^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada eliminasi substitusi dan kombinasi jumlah-selisih untuk sistem 2x2 simetris; diagonalisasi matriks umum berada di Aljabar Linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan pemodelan multi-kompartemen yang dirumuskan di Buku 12. Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 1; Lehman, Leighton, &amp; Meyer (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung S_n dan D_n dengan benar tetapi salah menuliskan a_n = S_n + D_n tanpa dibagi 2.</p>
  </details>

  <details>
  <summary><h3>D. Estimasi batas atas dan bawah pada rekursi cabang tak simetris</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menjepit rekursi berganda yang berbeda langkah indeks dengan fungsi pembatas yang lebih sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti suku berindeks berbeda dengan batas seragam untuk memperoleh taksiran atas dan bawah yang valid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa monotonisitas (a_n &gt;= a_{n-1}) memungkinkan substitusi pengapitan.</li>
    <li>Penetapan batas atas dengan mengganti indeks lebih kecil menjadi lebih besar.</li>
    <li>Penetapan batas bawah dengan mengganti indeks lebih besar menjadi lebih kecil.</li>
    <li>Penggunaan induksi untuk memverifikasi ketaksamaan hasil jepitan.</li>
    <li>Evaluasi seberapa ketat rentang antara batas bawah dan batas atas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan tak menurun a_n dengan relasi a_n = a_{n-1} + a_{n-2}, berlaku 2a_{n-2} &lt;= a_n &lt;= 2a_{n-1} sehingga laju pertumbuhan dapat dijepit di antara dua rekursi satu suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika a_n &gt;= a_{n-1} &gt;= ... &gt;= a_0 &gt;= 0: batas bawah diperoleh dari a_n &gt;= 2a_{n-2} dan batas atas dari a_n &lt;= 2a_{n-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Fibonacci F_n (n &gt;= 2), karena F_n &gt;= F_{n-1}, maka F_n &lt;= 2F_{n-1} memberi batas atas F_n &lt;= 2^{n-1} dan F_n &gt;= 2F_{n-2} memberi batas bawah F_n &gt;= 2^{floor((n-2)/2)} untuk n &gt;= 2. Latihan: Periksa apakah batas atas F_n &lt;= 2^{n-1} berlaku untuk n = 1, 2, 3, 4, 5. Kunci: F_1=1&lt;=1, F_2=1&lt;=2, F_3=2&lt;=4, F_4=3&lt;=8, F_5=5&lt;=16; seluruhnya benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi jepitan substitusi elementer; perhitungan asimtotik ketat memakai akar karakteristik menjadi milik Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar langsung untuk Bab 16 tentang taksiran laju pertumbuhan solusi. Sumber: Cormen et al. (2022), §4.3-4.4; Lehman, Leighton, &amp; Meyer (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pengapitan a_{n-2} &lt;= a_{n-1} tanpa memastikan terlebih dahulu bahwa barisan tersebut monoton tak menurun.</p>
  </details>

  <details>
  <summary><h3>E. Membuka rekursi berindeks loncatan (n - 2 dan n - d)</h3></summary>
  <p><strong>Catatan:</strong> Menangani rekursi satu suku tetapi berjarak d &gt; 1 sehingga barisan terpecah menjadi d sub-barisan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan barisan berindeks loncatan d menjadi d rantai paritas/kelas residu dan menyelesaikan tiap rantai dengan substitusi biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan indeks genap (n = 2m) dan ganjil (n = 2m + 1) untuk loncatan d = 2.</li>
    <li>Peran nilai awal terpisah a_0 untuk sub-barisan genap dan a_1 untuk sub-barisan ganjil.</li>
    <li>Generalisasi menjadi d sub-barisan menurut sisa pembagian n mod d.</li>
    <li>Penyatuan solusi sebagai fungsi bercabang (piecewise).</li>
    <li>Penggunaan fungsi floor/ceil bila hasil kedua cabang dapat diringkas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi berloncatan d memiliki bentuk a_n = r*a_{n-d} + g(n) untuk n &gt;= d dengan d buah nilai awal a_0, a_1, ..., a_{d-1}. Setiap kelas residu n ≡ j (mod d) membentuk rantai substitusi independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk j in {0, 1, ..., d-1}, tetapkan b_m^{(j)} = a_{dm + j}. Maka b_m^{(j)} = r*b_{m-1}^{(j)} + g(dm + j) dengan b_0^{(j)} = a_j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-2} + 3 dengan a_0 = 1 dan a_1 = 4: untuk n = 2m, a_{2m} = 1 + 3m; untuk n = 2m + 1, a_{2m+1} = 4 + 3m. Latihan: Tentukan rumus untuk a_n = 2a_{n-2} dengan a_0 = 1 dan a_1 = 3. Kunci: Untuk n = 2m, a_{2m} = 2^m; untuk n = 2m + 1, a_{2m+1} = 3*2^m.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rekursi loncatan satu suku pendahulu; loncatan dengan banyak suku seperti a_n = a_{n-2} + a_{n-3} berada di lingkup Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan aritmetika modulo dasar dan menjadi latihan penting di Bab 12. Sumber: Epp (2020), §5.7; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai awal a_0 ke sub-barisan ganjil atau menulis eksponen 2^n alih-alih 2^{n/2}.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Menghitung banyak langkah substitusi</h2></summary>
<p><strong>Catatan:</strong> Berfokus pada ketepatan menentukan parameter penghenti k (banyak langkah substitusi) agar berhenti persis di nilai awal a_{n_0} tanpa galat off-by-one.</p>

  <details>
  <summary><h3>A. Menentukan nilai k agar indeks berhenti tepat di n_0</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan persamaan penghenti sederhana untuk mencegah kesalahan satu langkah pada eksponen maupun jumlah suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan nilai k dari persamaan penghenti untuk rekursi pengurangan n - d dan pembagian n / b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan n - k = n_0 memberi k = n - n_0 untuk langkah satu.</li>
    <li>Persamaan n - k*d = n_0 memberi k = (n - n_0)/d untuk langkah d.</li>
    <li>Persamaan n / b^k = n_0 memberi k = log_b(n/n_0) untuk pembagian b.</li>
    <li>Pencocokan otomatis antara nilai awal n_0 = 0 dan n_0 = 1.</li>
    <li>Pemeriksaan cepat saat n = n_0 harus menghasilkan k = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak langkah substitusi k adalah bilangan bulat non-negatif sedemikian sehingga indeks suku rekursif tersisa setelah k ekspansi tepat sama dengan indeks nilai awal n_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan k: (1) Indeks n - k = n_0 =&gt; k = n - n_0; (2) Indeks n - kd = n_0 =&gt; k = (n - n_0)/d; (3) Indeks n/b^k = 1 =&gt; k = log_b(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika a_n = 2a_{n-1} + 3 berhenti di a_1 = 5, maka n - k = 1 =&gt; k = n - 1. Ekspansi memberi a_n = 2^{n-1}*a_1 + 3*(2^{n-1} - 1) = 5*2^{n-1} + 3*2^{n-1} - 3 = 8*2^{n-1} - 3 = 2^{n+2} - 3. Latihan: Tentukan k bila T(n) = T(n-3) + 2 berhenti di T(2). Kunci: n - 3k = 2 =&gt; k = (n - 2)/3 (untuk n ≡ 2 mod 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas ketepatan nilai k eksak; kasus n bukan pangkat bulat dari b dibahas dengan fungsi lantai/atap di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan sumber galat paling sering dari Bab 2 dan dipakai di seluruh bab berikutnya. Sumber: Rosen (2019), §8.1; Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Otomatis memakai k = n padahal nilai awal diberikan pada a_1 = c, bukan a_0 = c.</p>
  </details>

  <details>
  <summary><h3>B. Menyelaraskan batas atas sigma dan jumlah suku tambahan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan banyak suku tambahan yang terkumpul tepat sama dengan k, tidak lebih dan tidak kurang satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan batas bawah dan batas atas notasi sigma dari hasil substitusi k langkah serta menghitung jumlah sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah suku pada sum_{j=0}^{k-1} adalah k suku, bukan k - 1.</li>
    <li>Jumlah suku pada sum_{j=1}^{k} juga k suku.</li>
    <li>Perbedaan indeks dimulai dari 0 dibanding dimulai dari 1 pada deret geometri.</li>
    <li>Teknik uji cepat memakai k = 1 dan k = 2.</li>
    <li>Pencatatan suku g(n - j) pada batas j = 0 (suku pertama g(n)) dan j = k - 1 (suku terakhir g(n - k + 1)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat a &lt;= b, banyaknya suku dalam jumlah sum_{j=a}^{b} u_j adalah b - a + 1. Setelah k langkah substitusi, selalu terkumpul tepat k buah suku tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a_n = r*a_{n-1} + g(n): setelah k langkah, a_n = r^k*a_{n-k} + sum_{j=0}^{k-1} r^j * g(n - j). Uji k = 1: r*a_{n-1} + r^0*g(n) = r*a_{n-1} + g(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1} + n dengan a_1 = 1, k = n - 1 memberi a_n = a_1 + sum_{j=0}^{n-2} (n - j) = 1 + (2 + 3 + ... + n) = n(n+1)/2. Latihan: Hitung jumlah suku dalam sum_{j=2}^{n-1} r^j dan tuliskan batas ekuivalennya bila dimulai dari j = 0. Kunci: Banyak suku = (n-1) - 2 + 1 = n - 2; bentuk ekuivalen r^2 * sum_{m=0}^{n-3} r^m.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada manajemen indeks sigma dalam hasil substitusi; manipulasi lanjut pertukaran urutan sigma ada pada literatur kombinatorika.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib sebelum menerapkan penjumlahan teleskop pada Bab 5 dan Bab 6. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.1-2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sum_{j=0}^{k} sehingga terdapat k + 1 suku dan menyebabkan kelebihan satu suku g(n_0) di hasil akhir.</p>
  </details>

  <details>
  <summary><h3>C. Menghindari galat off-by-one dengan substitusi uji k = 0, 1, 2</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan verifikasi mekanis langsung pada ekspresi berparameter k sebelum memasang k akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap galat off-by-one di tengah jalan menggunakan uji konsistensi pada k = 0, 1, dan 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat k = 0 pada rumus antara harus mengembalikan identitas a_n = a_n.</li>
    <li>Syarat k = 1 harus mengembalikan persis persamaan rekursi asli.</li>
    <li>Syarat k = 2 harus cocok dengan dua kali substitusi manual.</li>
    <li>Keunggulan mendeteksi galat sebelum penyederhanaan panjang.</li>
    <li>Penerapan uji ini sebagai kebiasaan baku di kertas kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat off-by-one terjadi ketika eksponen, indeks batas, atau banyaknya suku meleset tepat satu satuan dari nilai seharusnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 3-titik untuk rumus antara A(n, k): (i) A(n, 0) = a_n; (ii) A(n, 1) = G(a_{n-1}, n); (iii) A(n, 2) = G(G(a_{n-2}, n-1), n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang siswa menulis a_n = 2^k a_{n-k} + 2^k - 1 untuk a_n = 2a_{n-1} + 1, cek k=0: 1*a_n + 0 = a_n (cocok); k=1: 2a_{n-1} + 1 (cocok); k=2: 4a_{n-2} + 3 = 2(2a_{n-2}+1)+1 (cocok). Latihan: Deteksi galat pada kandidat rumus antara a_n = 3^k a_{n-k} + 3^{k-1} - 1 untuk a_n = 3a_{n-1} + 2. Kunci: Saat k = 0 memberi a_n + (1/3 - 1) != a_n; perbaikan tepat adalah 3^k a_{n-k} + (3^k - 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup verifikasi formula antara; daftar kesalahan umum substitusi secara menyeluruh dibahas kembali di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja berdampingan dengan tabel substitusi di Bab 8 dan verifikasi nilai awal di Bab 10. Sumber: Epp (2020), §5.7, hlm. 348.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji k = 1 saja sehingga formula yang salah di suku pangkat tinggi (baru muncul saat k &gt;= 2) lolos pemeriksaan.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung langkah pada rekursi pembagian indeks</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas hubungan antara n = b^k, tinggi pohon rekursi, dan jumlah tingkat yang berkontribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedalaman substitusi k untuk T(n) = aT(n/b) + f(n) dan membedakan banyak lapis internal (k) dari total lapis termasuk daun (k + 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi awal n = b^k agar n/b^j selalu bilangan bulat.</li>
    <li>Jumlah lapis internal (yang memiliki biaya f) adalah j = 0, 1, ..., k - 1.</li>
    <li>Jumlah daun pada kedalaman k adalah a^k = n^{log_b(a)}.</li>
    <li>Identitas logaritma a^{log_b n} = n^{log_b a}.</li>
    <li>Perbedaan jelas antara total tinggi k dan total level k + 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rekursi T(n) = aT(n/b) + f(n) dengan T(1) = c dan n = b^k, indeks berurut adalah n, n/b, n/b^2, ..., n/b^k = 1. Banyak langkah pembagian adalah k = log_b n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T(n) = a^k * T(1) + sum_{j=0}^{k-1} a^j * f(n/b^j) = c * n^{log_b a} + sum_{j=0}^{log_b n - 1} a^j * f(n/b^j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Merge Sort T(n) = 2T(n/2) + n dengan T(1) = 1 dan n = 2^k: k = log_2 n. Diperoleh T(n) = 2^k(1) + sum_{j=0}^{k-1} 2^j(n/2^j) = n + k*n = n*(log_2 n + 1). Latihan: Hitung jumlah daun dan banyak lapis internal untuk T(n) = 4T(n/2) + n^2 dengan n = 16. Kunci: k = log_2 16 = 4 lapis internal; jumlah daun = 4^4 = 256 = 16^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci mengenai kasus f(n) berbeda dan Teorema Master informal didalami lebih lanjut di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk Bab 7 (Rekursi pembagian dua) dan Bab 14 (soal cerita biaya bertingkat). Sumber: Cormen et al. (2022), §4.4, hlm. 95-100; Rosen (2019), §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya f(1) sebagai bagian dari jumlah internal hingga j = k sekaligus tetap menambahkan c*a^k sehingga lapis daun terhitung dua kali.</p>
  </details>

  <details>
  <summary><h3>E. Menangani kondisi awal tergeser (n_0 sembarang)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan strategi pergeseran indeks m = n - n_0 untuk menyederhanakan rekursi dengan nilai awal bukan 0 atau 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser indeks rekursi sehingga kondisi awal berada di m = 0, menyelesaikan dalam m, lalu mengembalikan ke n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi variabel bantu b_m = a_{m + n_0}.</li>
    <li>Transformasi suku beban g(n) menjadi g(m + n_0).</li>
    <li>Penyelesaian standar dalam m menggunakan rumus a_0.</li>
    <li>Substitusi balik m = n - n_0 pada baris akhir.</li>
    <li>Pengujian langsung dengan nilai asli a_{n_0}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran indeks memetakan domain n &gt;= n_0 ke domain standar m &gt;= 0 lewat b_m = a_{m + n_0}, sehingga kondisi awal b_0 = a_{n_0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika a_n = r*a_{n-1} + g(n) untuk n &gt; n_0 dengan a_{n_0} = c, maka b_m = r*b_{m-1} + g(m + n_0) untuk m &gt;= 1 dengan b_0 = c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 2a_{n-1} + 3 untuk n &gt;= 4 dengan a_3 = 5, misalkan b_m = a_{m+3} sehingga b_0 = 5 dan b_m = 2b_{m-1} + 3. Diperoleh b_m = 5*2^m + 3(2^m - 1) = 8*2^m - 3. Kembalikan m = n - 3: a_n = 8*2^{n-3} - 3 = 2^n - 3. Cek n = 3: 8 - 3 = 5. Latihan: Gunakan pergeseran indeks untuk menyelesaikan a_n = a_{n-1} + 4 untuk n &gt;= 6 dengan a_5 = 12. Kunci: b_m = 12 + 4m; kembalikan m = n - 5 memberi a_n = 12 + 4(n - 5) = 4n - 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kondisi awal tunggal yang tergeser; penetapan multi-kondisi awal pada rekursi orde tinggi menjadi milik Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian ketepatan indeks di Bab 4 sebelum berpindah ke metode penjumlahan di Bab 5. Sumber: Epp (2020), §5.7; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser suku barisan b_m = a_{m+n_0} tetapi lupa menggeser argumen suku beban g(n) menjadi g(m + n_0).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Metode penjumlahan</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan penyelesaian rekursi selisih a_n - a_{n-1} = g(n) lewat penjumlahan langsung suku-suku g(k) menggunakan identitas sigma dasar.</p>

  <details>
  <summary><h3>A. Dari relasi selisih ke jumlah eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan antara persamaan selisih maju/mundur dan jumlahan parsial deret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah relasi rekursi berbentuk a_n = a_{n-1} + g(n) langsung menjadi bentuk penjumlahan a_n = a_{n_0} + sum g(k).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan ulang rekursi menjadi bentuk selisih pertama Delta a_{k-1} = a_k - a_{k-1} = g(k).</li>
    <li>Penjumlahan kedua ruas dari k = n_0 + 1 hingga n.</li>
    <li>Penggunaan linearitas sigma untuk memecah g(k) menjadi komponen sederhana.</li>
    <li>Identitas bahwa banyak suku g(k) sama dengan n - n_0.</li>
    <li>Interpretasi kumulatif: a_n adalah nilai awal ditambah seluruh perubahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan (a_n), operator selisih mundur didefinisikan nabla a_k = a_k - a_{k-1}. Bila nabla a_k = g(k) untuk k = n_0 + 1, ..., n, maka a_n = a_{n_0} + sum_{k=n_0+1}^{n} g(k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n_0 = 0: a_n = a_0 + sum_{k=1}^{n} g(k). Jika g(k) = alpha*u(k) + beta*v(k), maka sum g(k) = alpha*sum u(k) + beta*sum v(k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1} + (2n + 3) dengan a_0 = 5, maka a_n = 5 + sum_{k=1}^{n} (2k + 3) = 5 + 2*(n(n+1)/2) + 3n = n^2 + 4n + 5. Latihan: Selesaikan a_n = a_{n-1} + 6k - 1 (g(n) = 6n - 1) dengan a_0 = 2. Kunci: a_n = 2 + 6*(n(n+1)/2) - n = 3n^2 + 2n + 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku langsung bila koefisien a_{n-1} sama dengan 1; kasus koefisien r != 1 perlu penyesuaian faktor pengali sebelum dijumlahkan (Bab 5.D).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bentuk khusus dari metode penjumlahan teleskop umum pada Bab 6. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2-2.3; Rosen (2019), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku g(0) ke dalam penjumlahan dari k = 0 hingga n padahal relasi rekursi baru berlaku mulai k = 1.</p>
  </details>

  <details>
  <summary><h3>B. Identitas penjumlahan polinomial (pangkat 1, 2, dan 3)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus baku jumlahan bilangan bulat, kuadrat, dan kubik yang paling sering muncul pada g(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi sum k, sum k^2, dan sum k^3 serta menggabungkannya secara linear untuk menyelesaikan rekursi polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Gauss sum_{k=1}^{n} k = n(n+1)/2.</li>
    <li>Rumus jumlah kuadrat sum_{k=1}^{n} k^2 = n(n+1)(2n+1)/6.</li>
    <li>Rumus jumlah kubik sum_{k=1}^{n} k^3 = [n(n+1)/2]^2.</li>
    <li>Pemeriksaan derajat: jumlahan polinomial derajat d menghasilkan polinomial derajat d + 1.</li>
    <li>Penyederhanaan faktor persekutuan agar bentuk akhir ringkas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah pangkat ke-m dari n bilangan asli pertama didefinisikan S_m(n) = sum_{k=1}^{n} k^m untuk m in {0, 1, 2, 3}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_0(n) = n; S_1(n) = n(n+1)/2; S_2(n) = n(n+1)(2n+1)/6; S_3(n) = n^2(n+1)^2/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1} + n^2 - n dengan a_0 = 0, diperoleh a_n = n(n+1)(2n+1)/6 - n(n+1)/2 = [n(n+1)/6]*((2n+1)-3) = n(n+1)(n-1)/3. Cek n = 3: 3*4*2/3 = 8; manual: 0 + 0 + 2 + 6 = 8. Latihan: Selesaikan a_n = a_{n-1} + n^3 dengan a_0 = 1. Kunci: a_n = 1 + [n(n+1)/2]^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pangkat m &lt;= 3; rumus Bernoulli dan bilangan Stirling untuk pangkat tinggi berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong latihan penjumlahan di Bab 13 dan perbandingan efisiensi di Bab 15. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.5; Rosen (2019), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis penyebut S_2(n) sebagai 3 alih-alih 6 atau mengabaikan fakta bahwa S_0(n) = n saat n mulai dari 1.</p>
  </details>

  <details>
  <summary><h3>C. Penjumlahan untuk suku beban eksponensial dan campuran</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan rekursi selisih dengan g(n) = c^n atau g(n) = c^n + p(n) menggunakan gabungan sifat linear dan deret geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah g(n) eksponensial-polinomial menjadi jumlahan terpisah dan mengevaluasi masing-masing secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi sum_{k=1}^{n} c^k = c*(c^n - 1)/(c - 1) untuk c != 1.</li>
    <li>Perbedaan hasil sum mulai k = 0 versus mulai k = 1.</li>
    <li>Penanganan koefisien bergeser seperti 2^{k-1} yang menghemat satu langkah aljabar.</li>
    <li>Pemisahan suku campuran c^k + k menjadi dua penjumlahan bebas.</li>
    <li>Pengecekan batas bawah saat n = 0 pada rumus tertutup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk c != 1, jumlah geometri tergeser dimulai dari k = m hingga n dirumuskan sum_{k=m}^{n} c^k = c^m * (c^{n-m+1} - 1)/(c - 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a_n = a_{n-1} + A*c^n + B*n dengan a_0: a_n = a_0 + A*c*(c^n - 1)/(c - 1) + B*n(n+1)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1} + 2^{n-1} + 1 dengan a_0 = 3, maka a_n = 3 + sum_{k=1}^{n} 2^{k-1} + n = 3 + (2^n - 1) + n = 2^n + n + 2. Cek n = 2: 4+2+2=8; manual: a_1=3+1+1=5, a_2=5+2+1=8. Latihan: Selesaikan a_n = a_{n-1} + 3^n - 2n dengan a_0 = 1. Kunci: a_n = 1 + 3*(3^n - 1)/2 - n(n+1) = (3^{n+1} - 1)/2 - n(n+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rekursi selisih satu suku; penyelesaian kasus non-homogen umum menggunakan koefisien tak tentu menjadi milik Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan kasus suku beban eksponensial pada Bab 2.D. Sumber: Rosen (2019), §2.4 &amp; §8.1; Graham, Knuth, &amp; Patashnik (1994), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus (c^{n+1} - 1)/(c - 1) untuk penjumlahan yang dimulai dari k = 1 sehingga kelebihan suku pertama c^0 = 1.</p>
  </details>

  <details>
  <summary><h3>D. Normalisasi rekursi dengan pembagi pangkat r^n</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rekursi a_n = r*a_{n-1} + g(n) menjadi bentuk selisih murni b_n - b_{n-1} = g(n)/r^n agar metode penjumlahan berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi kedua ruas rekursi berkoefisien tetap r != 0 dengan r^n lalu menjumlahkannya secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi b_n = a_n / r^n sehingga a_{n-1} / r^{n-1} = b_{n-1}.</li>
    <li>Pengubahan persamaan menjadi b_n - b_{n-1} = g(n)/r^n.</li>
    <li>Penjumlahan kedua ruas dari k = 1 sampai n.</li>
    <li>Perkalian balik dengan r^n untuk memperoleh a_n.</li>
    <li>Keunggulan metode ini dibanding substitusi berulang ketika g(n) rumit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r != 0, pembagi normalisasi 1/r^n adalah faktor penjumlah sederhana yang mereduksi rekursi linear orde satu berkoefisien tetap menjadi penjumlahan murni.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_n / r^n = a_{n-1} / r^{n-1} + g(n)/r^n =&gt; a_n = r^n * (a_0 + sum_{k=1}^{n} g(k)/r^k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 2a_{n-1} + n*2^n dengan a_0 = 1, bagi dengan 2^n: b_n = b_{n-1} + n, b_0 = 1. Maka b_n = 1 + n(n+1)/2, sehingga a_n = 2^n * (1 + n(n+1)/2). Latihan: Selesaikan a_n = 3a_{n-1} + 3^n dengan a_0 = 2 memakai pembagi 3^n. Kunci: b_n = b_{n-1} + 1, b_0 = 2 =&gt; b_n = n + 2 =&gt; a_n = (n + 2)*3^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk r != 0; untuk kasus r = 0 persamaan langsung degeneratif menjadi a_n = g(n).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan antara metode substitusi (Bab 2) dan metode penjumlahan (Bab 5). Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2, hlm. 27-30.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi suku g(n) dengan r^{n-1} alih-alih r^n sehingga pangkat r di dalam sigma meleset satu tingkat.</p>
  </details>

  <details>
  <summary><h3>E. Faktor penjumlah untuk koefisien berubah</h3></summary>
  <p><strong>Catatan:</strong> Mengeneralisasi pembagi r^n menjadi faktor penjumlah s_n agar rekursi a_n = c_n*a_{n-1} + g(n) dapat dijumlahkan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor penjumlah s_n untuk relasi orde satu berkoefisien fungsi n (seperti c_n = n/(n-1) atau c_n = 2n) dan menyelesaikan jumlahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kesetaraan s_n * c_n = s_{n-1} agar kedua ruas membentuk selisih bersih.</li>
    <li>Penurunan eksplisit s_n = s_0 / prod_{k=1}^{n} c_k.</li>
    <li>Pembentukan variabel bantu b_n = s_n * a_n.</li>
    <li>Evaluasi b_n = b_0 + sum_{k=1}^{n} s_k * g(k).</li>
    <li>Pemulihan a_n = b_n / s_n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan tak nol (s_n) disebut faktor penjumlah bagi relasi a_n = c_n*a_{n-1} + g(n) jika s_n*c_n = s_{n-1} untuk seluruh n &gt;= 1 (atau n &gt;= n_0 + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan memilih s_0 = 1: s_n = 1 / (c_1 * c_2 * ... * c_n). Diperoleh s_n*a_n = a_0 + sum_{k=1}^{n} s_k*g(k), sehingga a_n = (1/s_n) * (a_0 + sum_{k=1}^{n} s_k*g(k)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = (n/(n+1))*a_{n-1} + 1/(n+1) dengan a_0 = 0 (n &gt;= 1): s_n = prod_{k=1}^{n} ((k+1)/k) = n + 1. Kalikan: (n+1)a_n = n*a_{n-1} + 1. Jumlahkan: (n+1)a_n = 0 + n, maka a_n = n/(n+1). Latihan: Tentukan faktor penjumlah untuk a_n = n*a_{n-1} + n! dengan a_0 = 1. Kunci: s_n = 1/n!, sehingga a_n/n! = a_{n-1}/(n-1)! + 1 =&gt; a_n/n! = n + 1 =&gt; a_n = (n+1)!.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada faktor penjumlah satu langkah untuk rekursi orde pertama; kasus non-homogen dengan koefisien tetap orde tinggi ditangani di Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani langsung ke teknik teleskop pada Bab 6 dan soal cerita biaya bertingkat di Bab 14. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2, hlm. 27-29.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membalik pecahan c_n saat menyusun s_n sehingga bukan membentuk selisih melainkan produk berantai baru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Penjumlahan teleskop</h2></summary>
<p><strong>Catatan:</strong> Bab enam subbab yang membahas pembatalan berantai (telescoping) baik untuk jumlah eksak pecahan parsial maupun pembuktian deret yang muncul dari rekursi.</p>

  <details>
  <summary><h3>A. Prinsip pembatalan berantai pada jumlah teleskop</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mekanisme suku tengah yang saling meniadakan sehingga hanya tersisa suku ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan mengevaluasi sum_{k=a}^{b} (h(k) - h(k-1)) maupun sum_{k=a}^{b} (h(k+1) - h(k)) secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku sum_{k=a}^{b} (h(k) - h(k-1)) = h(b) - h(a-1).</li>
    <li>Bentuk alternatif sum_{k=a}^{b} (h(k) - h(k+1)) = h(a) - h(b+1).</li>
    <li>Visualisasi ekspansi tiga suku pertama dan dua suku terakhir untuk memastikan pembatalan.</li>
    <li>Kesetaraan antara rumus teleskop dan teorema dasar kalkulus diskrit.</li>
    <li>Penggunaan teleskop pada penyelesaian relasi rekursi selisih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu penjumlahan disebut teleskop (telescoping sum) jika suku umumnya dapat ditulis sebagai selisih dua nilai berurutan dari fungsi pembantu h, yakni u_k = h(k) - h(k-1) atau u_k = h(k) - h(k+1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sum_{k=a}^{b} (h(k) - h(k-1)) = h(b) - h(a-1); sum_{k=a}^{b} (h(k) - h(k+1)) = h(a) - h(b+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = a_{n-1} + (sqrt(n) - sqrt(n-1)) dengan a_0 = 1, diperoleh a_n = 1 + sum_{k=1}^{n} (sqrt(k) - sqrt(k-1)) = 1 + (sqrt(n) - 0) = sqrt(n) + 1. Latihan: Evaluasi sum_{k=1}^{n} [ln(k+1) - ln(k)]. Kunci: ln(n+1) - ln(1) = ln(n+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas teleskop jarak satu langkah; teleskop jarak dua langkah dibahas di Subbab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Bentuk langsung dari metode penjumlahan di Bab 5.A. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2 &amp; §2.6; Rosen (2019), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis batas bawah h(a) alih-alih h(a-1) pada bentuk sum_{k=a}^{b} (h(k) - h(k-1)).</p>
  </details>

  <details>
  <summary><h3>B. Dekomposisi pecahan parsial untuk suku beban rasional</h3></summary>
  <p><strong>Catatan:</strong> Memecah fungsi rasional 1/(k(k+1)) atau 1/(k(k+2)) menjadi selisih yang langsung berteleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan dekomposisi pecahan parsial pada g(k) rasional dan menyelesaikan rekursi yang memuatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas dasar 1/(k(k+1)) = 1/k - 1/(k+1).</li>
    <li>Identitas umum 1/(k(k+d)) = (1/d) * (1/k - 1/(k+d)).</li>
    <li>Penentuan konstanta A dan B pada bentuk A/k + B/(k+d).</li>
    <li>Penghindaran pembagian nol pada batas bawah indeks.</li>
    <li>Penerapan pada rekursi peluang dan biaya rata-rata sederhana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi pecahan parsial menulis fungsi rasional P(k)/((k+p)(k+q)) (dengan p != q dan deg P &lt; 2) sebagai jumlah A/(k+p) + B/(k+q) sehingga selisihnya dapat dibatalkan berantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a_n = a_{n-1} + 1/(n(n+1)) dengan a_0 = 0: a_n = sum_{k=1}^{n} (1/k - 1/(k+1)) = 1 - 1/(n+1) = n/(n+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1} + 1/((2n-1)(2n+1)) dengan a_0 = 0, dekomposisi memberi (1/2)*(1/(2k-1) - 1/(2k+1)). Teleskop: a_n = (1/2)*(1 - 1/(2n+1)) = n/(2n+1). Latihan: Selesaikan a_n = a_{n-1} + 1/(n^2 + 3n + 2) dengan a_0 = 0. Kunci: n^2+3n+2 = (n+1)(n+2), sehingga a_n = sum_{k=1}^{n} (1/(k+1) - 1/(k+2)) = 1/2 - 1/(n+2) = n/(2(n+2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat penyebut faktor linear berbeda; integrasi fungsi rasional kontinu di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan latihan penjumlahan di Bab 13 dan perbandingan metode di Bab 15. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.6; Rosen (2019), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor koreksi 1/d ketika selisih kedua faktor penyebut lebih besar dari 1.</p>
  </details>

  <details>
  <summary><h3>C. Teleskop dengan faktorial dan koefisien binomial</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap identitas teleskop pada ekspresi k*k! dan identitas tongkat hoki koefisien binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanipulasi suku berbentuk k*k! atau C(k, r) menjadi selisih teleskop yang menghasilkan bentuk tertutup singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas k*k! = (k+1)! - k! untuk penjumlahan rekursi faktorial.</li>
    <li>Identitas k/(k+1)! = 1/k! - 1/(k+1)!.</li>
    <li>Identitas Pascal C(k, r) = C(k+1, r+1) - C(k, r+1).</li>
    <li>Penjumlahan kolom koefisien binomial (Hockey-Stick Identity).</li>
    <li>Verifikasi hasil untuk n = 1, 2, 3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat non-negatif k dan r, manipulasi teleskop faktorial dan binomial memanfaatkan hubungan rekursif dasar dari fungsi tersebut sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sum_{k=1}^{n} k*k! = (n+1)! - 1; sum_{k=1}^{n} k/(k+1)! = 1 - 1/(n+1)!; sum_{k=r}^{n} C(k, r) = C(n+1, r+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1} + n*n! dengan a_0 = 1, a_n = 1 + sum_{k=1}^{n} ((k+1)! - k!) = 1 + (n+1)! - 1 = (n+1)!. Latihan: Selesaikan a_n = a_{n-1} + C(n, 2) dengan a_1 = 0 (n &gt;= 2). Kunci: a_n = sum_{k=2}^{n} (C(k+1, 3) - C(k, 3)) = C(n+1, 3) - C(2, 3) = C(n+1, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk identitas teleskop dasar faktorial dan binomial; metode fungsi pembangkit untuk identitas kombinatorika lanjut menjadi milik Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan koefisien berubah faktorial di Bab 2.E dan Bab 5.E. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.6 &amp; §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis C(k, r) sebagai C(k+1, r+1) - C(k-1, r+1) yang melanggar identitas Pascal.</p>
  </details>

  <details>
  <summary><h3>D. Teleskop jarak dua langkah (dua suku ujung tersisa)</h3></summary>
  <p><strong>Catatan:</strong> Menangani jumlah seperti sum [1/(k(k+2))] yang menyisakan dua suku di awal dan dua suku di akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan suku awal dan suku akhir yang tidak saling membatalkan ketika selisih indeks fungsi h adalah dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pembatalan untuk sum_{k=a}^{b} (h(k) - h(k+2)).</li>
    <li>Suku tersisa di awal: h(a) + h(a+1); di akhir: -h(b+1) - h(b+2).</li>
    <li>Pengecekan syarat b - a &gt;= 2 agar pembatalan tengah terjadi.</li>
    <li>Penggunaan ulang pada selisih jarak d secara umum.</li>
    <li>Penyederhanaan hasil menjadi satu pecahan bila diminta.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teleskop jarak d berbentuk sum_{k=a}^{b} (h(k) - h(k+d)) akan menyisakan d suku awal positif dan d suku akhir negatif untuk b - a &gt;= d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sum_{k=a}^{b} (h(k) - h(k+2)) = [h(a) + h(a+1)] - [h(b+1) + h(b+2)] untuk b &gt;= a + 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = a_{n-1} + 1/(n(n+2)) dengan a_0 = 0 (n &gt;= 1): a_n = (1/2) * sum_{k=1}^{n} (1/k - 1/(k+2)) = (1/2) * (1 + 1/2 - 1/(n+1) - 1/(n+2)) = 3/4 - (2n+3)/(2(n+1)(n+2)). Cek n = 2: 3/4 - 7/24 = 11/24; manual: 1/3 + 1/8 = 11/24. Latihan: Evaluasi sum_{k=1}^{n} (k - (k+2)). Kunci: [1+2] - [(n+1)+(n+2)] = 3 - (2n+3) = -2n.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada jarak d tetap kecil; tidak membahas penjumlahan asimtotik deret harmonik tak hingga di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pecahan parsial Bab 6.B dan menajamkan kepekaan batas indeks Bab 4.B. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2 &amp; §2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyisakan satu suku awal h(a) dan satu suku akhir -h(b+2), sehingga kehilangan suku kedua h(a+1) dan -h(b+1).</p>
  </details>

  <details>
  <summary><h3>E. Rasionalisasi akar untuk memicu pembatalan teleskop</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik mengalikan sekawan pada suku beban berakar sehingga berubah menjadi selisih akar berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merasionalisasi penyebut seperti 1/(sqrt(k) + sqrt(k+1)) menjadi bentuk teleskop dan menyelesaikan rekursi terkait.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan identitas (a+b)(a-b) = a^2 - b^2 pada bentuk akar.</li>
    <li>Penghapusan penyebut akar untuk memunculkan selisih sqrt(k+1) - sqrt(k).</li>
    <li>Penanganan kasus selisih di dalam akar lebih dari 1 seperti sqrt(k) + sqrt(k+2).</li>
    <li>Penentuan batas bawah agar nilai dalam akar tidak negatif.</li>
    <li>Pengujian numerik untuk n kecil sebagai kontrol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasionalisasi sekawan mengubah suku u_k = 1/(sqrt(f(k)) + sqrt(g(k))) menjadi (sqrt(g(k)) - sqrt(f(k)))/(g(k) - f(k)). Bila g(k) - f(k) konstan dan g(k) = f(k+1), deret menjadi teleskop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a_n = a_{n-1} + 1/(sqrt(n) + sqrt(n-1)) dengan a_0 = 0: rasionalisasi memberi sqrt(k) - sqrt(k-1), sehingga a_n = sqrt(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika a_n = a_{n-1} + 2/(sqrt(2n+1) + sqrt(2n-1)) dengan a_0 = 1, kalikan sekawan memberi sqrt(2k+1) - sqrt(2k-1). Teleskop menghasilkan a_n = 1 + (sqrt(2n+1) - 1) = sqrt(2n+1). Latihan: Selesaikan a_n = a_{n-1} + 1/(sqrt(n+1) + sqrt(n)) dengan a_0 = 0. Kunci: a_n = sum_{k=1}^{n} (sqrt(k+1) - sqrt(k)) = sqrt(n+1) - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk ekspresi akar kuadrat dengan selisih linear konstan; akar pangkat tinggi di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup variasi trik aljabar penjumlahan teleskop sebelum masuk ke rekursi pembagian dua di Bab 7. Sumber: Rosen (2019), §2.4; Graham, Knuth, &amp; Patashnik (1994), §2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda selisih saat mengalikan sekawan sehingga memperoleh sqrt(k) - sqrt(k+1) yang bernilai negatif padahal semua suku asli positif.</p>
  </details>

  <details>
  <summary><h3>F. Membuktikan rumus jumlahan baku memakai teleskop</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan cara mendapatkan sendiri rumus sum k dan sum k^2 lewat identitas selisih (perturbation / telescoping) tanpa menghafal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kembali identitas Gauss dan jumlah kuadrat dengan menuliskan teleskop pangkat lebih tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan sum [(k+1)^2 - k^2] = (n+1)^2 - 1 untuk menemukan sum k.</li>
    <li>Menggunakan sum [(k+1)^3 - k^3] = (n+1)^3 - 1 untuk menemukan sum k^2.</li>
    <li>Pemisahan suku binomial di dalam sigma secara tertib.</li>
    <li>Generalisasi pola teleskop untuk menemukan sum k^m.</li>
    <li>Keunggulan metode ini sebagai cadangan saat lupa rumus di lapangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode teleskop pangkat menurunkan jumlahan S_m(n) = sum_{k=1}^{n} k^m dari identitas (k+1)^{m+1} - k^{m+1} = sum_{j=0}^{m} C(m+1, j)*k^j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk m = 1: (n+1)^2 - 1 = 2*S_1(n) + n =&gt; S_1(n) = (n^2 + n)/2. Untuk m = 2: (n+1)^3 - 1 = 3*S_2(n) + 3*S_1(n) + n =&gt; S_2(n) = n(n+1)(2n+1)/6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari (k+1)^2 - k^2 = 2k + 1, penjumlahan k = 1..n memberi (n+1)^2 - 1 = 2S_1(n) + n, sehingga 2S_1(n) = n^2 + n dan S_1(n) = n(n+1)/2. Latihan: Gunakan (k+1)^3 - k^3 = 3k^2 + 3k + 1 untuk memverifikasi S_2(3) = 14. Kunci: 4^3 - 1 = 63 = 3S_2(3) + 3(6) + 3 =&gt; 3S_2(3) = 42 =&gt; S_2(3) = 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada derivasi jumlahan pangkat dasar m &lt;= 3; metode perturbasi umum untuk deret geometri-polinomial ada pada Concrete Mathematics.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal rumus yang dipakai di Bab 5.B secara deduktif. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.6, hlm. 47-50.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis suku ujung kanan sebagai n^{m+1} - 1 alih-alih (n+1)^{m+1} - 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Rekursi pembagian dua</h2></summary>
<p><strong>Catatan:</strong> Membahas substitusi indeks n = 2^k untuk menyelesaikan rekursi bagi-dan-taklukkan (divide-and-conquer) seperti pencarian biner, pengurutan gabung, dan rekursi berpangkat dua.</p>

  <details>
  <summary><h3>A. Substitusi n = 2^k pada rekursi pembagian dua</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rekursi pembagian indeks T(n) menjadi rekursi pengurangan satu S(k) agar seluruh teknik Bab 2 dan Bab 5 dapat langsung diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah T(n) = aT(n/2) + f(n) (n = 2^k) menjadi S(k) = aS(k-1) + f(2^k) lalu mengembalikan k = log_2 n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi S(k) = T(2^k) sehingga T(n/2) = T(2^{k-1}) = S(k-1).</li>
    <li>Pemetaan nilai awal T(1) = c menjadi S(0) = c.</li>
    <li>Penyelesaian S(k) memakai substitusi atau faktor penjumlah.</li>
    <li>Pengembalian hasil ke variabel asli lewat k = log_2 n dan 2^k = n.</li>
    <li>Kegunaan khusus saat menganalisis algoritma pencarian biner dan pengurutan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n = 2^k (k &gt;= 0), substitusi perubahan indeks S(k) = T(2^k) memetakan rekursi pembagian dua T(n) = aT(n/2) + f(n) menjadi rekursi linear orde pertama S(k) = aS(k-1) + f(2^k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S(k) = a^k * S(0) + sum_{j=0}^{k-1} a^j * f(2^{k-j}). Dengan substitusi balik 2^k = n dan a^k = n^{log_2 a}: T(n) = c*n^{log_2 a} + sum_{j=0}^{log_2 n - 1} a^j * f(n/2^j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pencarian biner T(n) = T(n/2) + 1 dengan T(1) = 1 dan n = 2^k, diperoleh S(k) = S(k-1) + 1, S(0) = 1. Solusinya S(k) = k + 1, sehingga T(n) = log_2 n + 1. Latihan: Selesaikan T(n) = 2T(n/2) + 1 dengan T(1) = 1 untuk n = 2^k. Kunci: S(k) = 2S(k-1) + 1, S(0) = 1 memberi S(k) = 2^{k+1} - 1 = 2n - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada penyelesaian eksak saat n = 2^k; pembulatan floor/ceil untuk n umum dijelaskan di Subbab 7.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dengan perhitungan banyak langkah pembagian pada Bab 4.D. Sumber: Rosen (2019), §8.3; Cormen et al. (2022), §4.3-4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti n di dalam suku beban f(n) menjadi 2^k ketika menyusun persamaan untuk S(k).</p>
  </details>

  <details>
  <summary><h3>B. Kasus biaya konstan versus linear pada tiap lapis</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku T(n) = 2T(n/2) + c dengan T(n) = 2T(n/2) + c*n dan T(n) = T(n/2) + c*n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan apakah biaya total didominasi oleh daun, tersebar merata di seluruh lapis, atau didominasi oleh akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada T(n) = 2T(n/2) + c, biaya membesar secara geometri menuju daun sehingga T(n) = (1+c)n - c.</li>
    <li>Pada T(n) = 2T(n/2) + n, setiap lapis bernilai persis n sehingga T(n) = n(log_2 n + 1).</li>
    <li>Pada T(n) = T(n/2) + n, biaya menyusut geometri menuju daun sehingga T(n) = 2n - 1.</li>
    <li>Pembacaan rasio biaya antar lapis r = a/b^d.</li>
    <li>Penafsiran praktis untuk memilih algoritma yang lebih hemat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rekursi T(n) = aT(n/2) + c*n^d, rasio biaya antar lapis berturut-turut adalah rho = a / 2^d. Nilai rho menentukan apakah jumlah biaya per lapis membentuk deret naik, konstan, atau turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah biaya internal: sum_{j=0}^{k-1} a^j * c*(n/2^j)^d = c*n^d * sum_{j=0}^{k-1} (a/2^d)^j. Jika rho = 1, jumlahnya c*n^d*log_2 n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk T(n) = T(n/2) + n dengan T(1) = 1 (n = 2^k): T(n) = 1 + n*(1 + 1/2 + 1/4 + ... + 1/2^{k-1}) = 1 + n*(2 - 2/n) = 2n - 1. Latihan: Tentukan T(n) untuk T(n) = 4T(n/2) + n^2 dengan T(1) = 1 dan n = 2^k. Kunci: Setiap lapis bernilai 4^j*(n/2^j)^2 = n^2, sehingga T(n) = 4^k*1 + k*n^2 = n^2*(log_2 n + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyelesaikan lewat deret substitusi; pembuktian formal Teorema Master lengkap untuk sebarang fungsi reguler dipelajari di mata kuliah Analisis Algoritma.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi utama untuk taksiran laju pertumbuhan di Bab 16. Sumber: Cormen et al. (2022), §4.4-4.5; Lehman, Leighton, &amp; Meyer (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua rekursi pembagian dua otomatis memiliki suku log_2 n padahal T(n) = T(n/2) + n dan T(n) = 2T(n/2) + 1 keduanya murni linear.</p>
  </details>

  <details>
  <summary><h3>C. Rekursi pohon pembagian dua dengan biaya kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus ketika biaya penggabungan tumbuh lebih cepat daripada jumlah cabang, seperti T(n) = 2T(n/2) + n^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung solusi eksak T(n) = aT(n/2) + c*n^2 dengan deret geometri menurun dan memeriksa dominasi akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi T(n) = 2T(n/2) + n^2 menghasilkan rasio lapis 2/4 = 1/2.</li>
    <li>Penggunaan rumus jumlah deret geometri hingga untuk rasio pecahan.</li>
    <li>Penggabungan suku daun c_0*n^{log_2 a} dengan hasil penjumlahan internal.</li>
    <li>Konfirmasi bahwa suku dominan tetap n^2.</li>
    <li>Perbandingan hasil dengan T(n) = 4T(n/2) + n^2 dan T(n) = 8T(n/2) + n^2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat biaya lapis akar f(n) = c*n^2 dan rasio rho = a/4 &lt; 1, kontribusi total lapis internal dibatasi oleh deret geometri konvergen (4/(4-a))*c*n^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk T(n) = 2T(n/2) + n^2, T(1) = c_0, n = 2^k: T(n) = c_0*n + n^2 * sum_{j=0}^{k-1} (1/2)^j = c_0*n + n^2*(2 - 2/n) = 2n^2 + (c_0 - 2)n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan T(1) = 1, T(n) = 2T(n/2) + n^2 menghasilkan T(n) = 2n^2 - n. Uji n = 4: 2(16)-4 = 28; manual: T(2)=2(1)+4=6, T(4)=2(6)+16=28. Latihan: Selesaikan T(n) = 2T(n/2) + 3n^2 dengan T(1) = 2 untuk n = 2^k. Kunci: T(n) = 2n + 3n^2*(2 - 2/n) = 6n^2 - 4n.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk n pangkat dua dengan fungsi f(n) monomial; kombinasi f(n) tidak seragam seperti n log n di luar kasus dasar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.B dan memperkuat pemakaian deret geometri rasio pecahan dari Bab 2.C. Sumber: Cormen et al. (2022), §4.4, hlm. 95-99.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan rasio lapis sebagai 4/2 = 2 alih-alih 2/4 = 1/2 karena keliru membandingkan pembagi (n/2)^2 terhadap jumlah cabang 2.</p>
  </details>

  <details>
  <summary><h3>D. Membaca biaya lewat gambar pohon rekursi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan representasi visual pohon panggilan untuk memverifikasi aljabar substitusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pohon rekursi tiga lapis pertama, menghitung biaya per baris, dan menjumlahkannya menjadi rumus tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar memiliki 1 simpul berukuran n dan biaya lokal f(n).</li>
    <li>Lapis ke-j memiliki a^j simpul yang masing-masing berukuran n/2^j.</li>
    <li>Biaya total lapis ke-j adalah a^j * f(n/2^j).</li>
    <li>Lapis daun ke-k memiliki a^k simpul berukuran 1.</li>
    <li>Keunggulan verifikasi silang visual terhadap hasil substitusi aljabar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon rekursi adalah representasi berakar yang memetakan setiap pemanggilan rekursif menjadi satu simpul dengan label biaya non-rekursifnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total biaya = sum_{j=0}^{k-1} (jumlah simpul lapis j) * (biaya per simpul lapis j) + (jumlah daun) * T(1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk T(n) = 3T(n/2) + n: lapis 0 bernilai n, lapis 1 bernilai 3(n/2) = (3/2)n, lapis 2 bernilai 9(n/4) = (9/4)n. Total internal = n * sum_{j=0}^{k-1} (3/2)^j = 2n*((3/2)^k - 1) = 2(n^{log_2 3} - n). Latihan: Hitung biaya lapis ke-3 untuk T(n) = 2T(n/2) + n^3. Kunci: 2^3 * (n/2^3)^3 = 8 * n^3/512 = n^3/64.</p>
  <h4>Batas Cakupan</h4>
  <p>Berperan sebagai alat bantu penemuan dan cek visual; bukti sahih tetap memakai substitusi induktif (Subbab 1.E).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat membantu soal cerita biaya bertingkat di Bab 14 dan perbandingan metode di Bab 15. Sumber: Cormen et al. (2022), §4.4, hlm. 95-100.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan biaya simpul di lapis j sebagai f(n) alih-alih f(n/2^j) sehingga semua lapis terlihat terlalu besar.</p>
  </details>

  <details>
  <summary><h3>E. Rekursi pembagian dua untuk n bukan pangkat dua (floor/ceil)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan apa yang terjadi saat n ganjil sehingga muncul floor(n/2) atau ceil(n/2) pada persamaan rekursi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bentuk T(n) = T(floor(n/2)) + 1 serta menjepit T(n) untuk n sembarang memakai monotonisitas antara dua pangkat dua berdekatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan identitas panjang biner floor(n/2) menghapus satu bit paling kanan.</li>
    <li>Solusi eksak T(n) = T(floor(n/2)) + 1 dengan T(1) = 1 adalah floor(log_2 n) + 1.</li>
    <li>Pengapitan 2^k &lt;= n &lt; 2^{k+1} untuk fungsi tak menurun T(n).</li>
    <li>Pencegahan kesalahan dengan tidak mengabaikan floor saat membuktikan induksi eksak.</li>
    <li>Kapan asumsi n = 2^k cukup untuk taksiran pertumbuhan kasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat positif n, 2^{floor(log_2 n)} &lt;= n &lt; 2^{floor(log_2 n) + 1}. Jika T tak menurun, maka T(2^{floor(log_2 n)}) &lt;= T(n) &lt;= T(2^{ceil(log_2 n)}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika T(n) = T(floor(n/2)) + 1 dengan T(1) = 1, maka T(n) = floor(log_2 n) + 1 untuk setiap n &gt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji T(n) = T(floor(n/2)) + 1, T(1) = 1 pada n = 5: T(5) = T(2) + 1 = T(1) + 2 = 3; rumus floor(log_2 5) + 1 = 2 + 1 = 3. Latihan: Tentukan nilai T(10) untuk T(n) = T(ceil(n/2)) + 1 dengan T(1) = 0. Kunci: 10-&gt;5-&gt;3-&gt;2-&gt;1 membutuhkan 4 langkah, cocok dengan ceil(log_2 10) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat bentuk pembagian dua elementer; pembuktian umum batas asimtotik rekursi dengan floor/ceil (Akra-Bazzi) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum masuk ke alat bantu tabel di Bab 8. Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 3 (§3.1-3.2); Rosen (2019), §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai floor(log_2 n) pada kasus T(ceil(n/2)) + 1 sehingga meleset satu untuk semua n bukan pangkat dua.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Substitusi dengan tabel</h2></summary>
<p><strong>Catatan:</strong> Mengajarkan penyusunan tabel berkolom terstruktur untuk melacak suku, selisih, rasio, dan rumus sementara ketika pola tidak langsung terbaca dari aljabar.</p>

  <details>
  <summary><h3>A. Merancang tabel nilai dan selisih berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kolom n, a_n, selisih pertama Delta_1, dan selisih kedua Delta_2 untuk mendeteksi pertumbuhan linear maupun kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel selisih hingga tiga tingkat dan mengenali derajat polinomial dari baris selisih konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format minimal lima kolom: n, a_n, Delta_1 = a_n - a_{n-1}, Delta_2, dan ekspresi tak-tersederhana.</li>
    <li>Ciri barisan linear: selisih pertama konstan.</li>
    <li>Ciri barisan kuadrat: selisih kedua konstan c sehingga koefisien n^2 adalah c/2.</li>
    <li>Ciri barisan kubik: selisih ketiga konstan c sehingga koefisien n^3 adalah c/6.</li>
    <li>Pentingnya menghitung minimal 6 baris pertama agar pola tidak menipu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator selisih maju tingkat pertama didefinisikan Delta a_n = a_{n+1} - a_n, dan tingkat ke-m didefinisikan rekursif sebagai Delta^m a_n = Delta(Delta^{m-1} a_n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila Delta^d a_n = c (konstan tak nol) untuk semua n, maka a_n adalah polinomial berderajat d dengan koefisien suku tertinggi c / d!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = a_{n-1} + 2n + 1, a_0 = 2: nilai n=0..4 adalah 2, 5, 10, 17, 26. Selisih pertama: 3, 5, 7, 9. Selisih kedua: 2, 2, 2 (konstan!). Jadi koefisien n^2 adalah 2/2 = 1. Uji a_n - n^2 memberi 2, 4, 6, 8, 10 (= 2n + 2), maka a_n = n^2 + 2n + 2. Latihan: Tentukan derajat polinomial untuk barisan 1, 3, 7, 13, 21. Kunci: Delta_1 = 2, 4, 6, 8; Delta_2 = 2, 2, 2 (konstan) =&gt; derajat 2, rumus n^2 + n + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk deteksi pola polinomial dari tabel; teori interpolasi Newton secara umum berada di Analisis Numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik penemu dugaan untuk Bab 9 (Menebak lalu memeriksa). Sumber: Epp (2020), §5.6-5.7; Graham, Knuth, &amp; Patashnik (1994), §2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti hanya pada 3 titik data (yang selalu dapat dicocokkan oleh parabola) sehingga salah mengenali barisan eksponensial sebagai kuadrat.</p>
  </details>

  <details>
  <summary><h3>B. Kolom rasio dan selisih tergeser untuk pola eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rasio a_n / a_{n-1} serta rasio selisih Delta a_n / Delta a_{n-1} untuk mendeteksi bentuk A*r^n + B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali basis eksponensial r dari kolom rasio selisih pertama meskipun terdapat konstanta geser B.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada a_n = A*r^n murni, rasio a_n / a_{n-1} konstan bernilai r.</li>
    <li>Pada a_n = A*r^n + B (dengan B != 0), rasio a_n/a_{n-1} berubah tetapi rasio Delta a_n / Delta a_{n-1} tetap konstan r.</li>
    <li>Menghitung B lewat B = a_n - A*r^n setelah A dan r diperoleh.</li>
    <li>Penggunaan tabel saat suku g(n) konstan tidak segera tampak.</li>
    <li>Verifikasi tiga baris berturut-turut untuk membedakan r = 2 dari pola polinomial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan a_n = A*r^n + B dengan A != 0 dan r != 1, selisih pertamanya adalah Delta a_n = A*(r-1)*r^n sehingga rasio Delta a_{n+1} / Delta a_n = r selalu konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penemuan A, r, B dari tabel: (1) Hitung Delta a_n; (2) Ambil r = Delta a_2 / Delta a_1 (cek konsisten di Delta a_3 / Delta a_2); (3) Hitung A = Delta a_1 / (r*(r-1)) jika Delta a_1 = a_2 - a_1; (4) Hitung B = a_0 - A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 4, 7, 13, 25, 49 memiliki Delta a_n = 3, 6, 12, 24. Rasio Delta konstan r = 2. Karena Delta a_0 = a_1 - a_0 = 3 = A*(2-1)*2^0, maka A = 3 dan B = a_0 - A = 4 - 3 = 1. Rumus: a_n = 3*2^n + 1. Latihan: Tentukan rumus A*r^n + B untuk 1, 5, 17, 53, 161. Kunci: Delta = 4, 12, 36, 108 =&gt; r = 3. Delta a_0 = 4 = A*(3-1) =&gt; A = 2, B = 1 - 2 = -1; rumus a_n = 2*3^n - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk eksponensial tunggal dengan pergeseran konstan; bentuk A*r_1^n + B*r_2^n diselesaikan dengan akar karakteristik di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan substitusi berulang Bab 2.A dan menjadi inti gabungan metode di Bab 17. Sumber: Rosen (2019), §8.1; Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menguji rasio a_n / a_{n-1} pada barisan bergeser sehingga menyimpulkan barisan bukan eksponensial.</p>
  </details>

  <details>
  <summary><h3>C. Tabel dua kolom untuk melacak indeks dan ekspresi simbolik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hitungan simbolik dan hitungan numerik berdampingan agar pola rumus langsung terbaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel berdampingan (nilai numerik vs. ekspresi tak-tersederhana) untuk menjaga kejelasan pola dan akurasi hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom ekspresi simbolik menyimpan struktur perkalian dan penjumlahan asli.</li>
    <li>Kolom nilai numerik memudahkan pengecekan aritmetika langsung.</li>
    <li>Kolom 'dugaan f(n)' diisi saat pola terlihat dan diverifikasi pada baris berikutnya.</li>
    <li>Penggunaan warna atau garis bawah untuk menandai parameter k yang tumbuh.</li>
    <li>Sangat efektif ketika rekursi melibatkan kombinasi faktorial dan jumlah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel ekspresi-numerik adalah tabel kerja empat kolom (n, ekspresi tak-tersederhana, nilai numerik, uji dugaan) yang memisahkan penemuan pola dari penyederhanaan hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tiap baris n: (n) | (hasil substitusi a_{n-1} tanpa diringkas) | (nilai akhir bilangan) | (evaluasi kandidat f(n)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = n*a_{n-1} + 1, a_0 = 1: n=1 -&gt; 1*1+1 (2); n=2 -&gt; 2*1+2*1+1 = 2!+2!+1 (5); n=3 -&gt; 3!+3!+3+1 (16). Kolom numerik menunjukkan 1, 2, 5, 16; pola a_n = n! * sum_{j=0}^{n} 1/j!. Latihan: Buat dua baris berikutnya (n=3 dan n=4) untuk a_n = 2a_{n-1} + 3, a_0 = 1 dengan kolom ekspresi. Kunci: n=3 -&gt; 2^3*1 + 3*(2^2+2+1) = 29; n=4 -&gt; 2^4*1 + 3*(2^3+2^2+2+1) = 61.</p>
  <h4>Batas Cakupan</h4>
  <p>Alat bantu pengamatan pola untuk rekursi sederhana; tidak menggantikan bukti formal induksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyokong langsung teknik substitusi maju Bab 2.B dan Bab 17. Sumber: Epp (2020), §5.7, hlm. 341-343.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kolom ekspresi simbolik sehingga saat nilai numerik mencapai ratusan, bentuk rumus umum tidak lagi terbaca.</p>
  </details>

  <details>
  <summary><h3>D. Membaca suku pengganggu dengan tabel residu (a_n - dugaan)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan cara mengisolasi komponen sisa ketika dugaan utama hampir benar tetapi meleset oleh suku kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat kolom residu r_n = a_n - h_0(n) dan mengidentifikasi pola r_n untuk melengkapi rumus eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih tebakan utama h_0(n) dari laju pertumbuhan dominan.</li>
    <li>Hitung residu r_n = a_n - h_0(n) untuk lima sampai enam nilai awal.</li>
    <li>Periksa apakah r_n konstan, linear, atau eksponensial kecil.</li>
    <li>Tambahkan formula r_n ke h_0(n) untuk membentuk dugaan baru.</li>
    <li>Buktikan rumus lengkap memakai induksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu terhadap pendekatan h_0(n) didefinisikan sebagai r_n = a_n - h_0(n). Jika r_n membentuk barisan yang lebih sederhana, maka a_n = h_0(n) + r_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Iterasi koreksi residu: hitung r_n = a_n - h_0(n) -&gt; temukan rumus R(n) untuk r_n -&gt; tetapkan h_1(n) = h_0(n) + R(n) -&gt; uji r'_n = a_n - h_1(n) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan 2, 5, 11, 23, 47 jelas mendekati 2^n (1, 2, 4, 8, 16), bahkan mendekati 3*2^n (3, 6, 12, 24, 48). Kolom residu r_n = a_n - 3*2^n memberi -1, -1, -1, -1, -1. Maka a_n = 3*2^n - 1. Latihan: Gunakan residu terhadap n^2 untuk menemukan rumus barisan 3, 6, 11, 18, 27 (n=0..4). Kunci: r_n = a_n - n^2 = 3, 5, 7, 9, 11 = 2n + 3 =&gt; a_n = n^2 + 2n + 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya efektif untuk suku dominan tunggal yang mudah ditebak; suku campur banyak tetap sebaiknya dipecahkan langsung dengan penjumlahan atau metode Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna sebagai jembatan ke Bab 9 (Menebak lalu memeriksa). Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih faktor pengali h_0(n) (misal memakai 2^n padahal seharusnya 3*2^n) sehingga residu terus membesar bukannya menyederhana.</p>
  </details>

  <details>
  <summary><h3>E. Batas keandalan tabel: kapan pola awal menyesatkan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh klasik (seperti pembagian lingkaran oleh tali busur) ketika pola lima suku pertama patah di suku keenam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa tabel eksplorasi harus selalu ditutup dengan bukti aljabar atau induksi dan mampu mengenali pola kebetulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik daerah lingkaran: 1, 2, 4, 8, 16 lalu melompat ke 31 (bukan 32!).</li>
    <li>Mengapa n titik kecil tidak pernah cukup sebagai pembuktian umum.</li>
    <li>Peran hubungan rekursi asli dalam menyaring apakah sebuah rumus benar-benar cocok.</li>
    <li>Daftar cek: apakah rumus cocok secara simbolik ke persamaan rekursi?</li>
    <li>Kebiasaan mencurigai rumus yang terlalu kebetulan tanpa dasar mekanisme.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan ekstrapolasi tabel terjadi saat dua fungsi berbeda f(n) dan g(n) berimpit pada n = 0, 1, ..., M namun berbeda untuk n &gt; M.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: P_M(n) = 1 + C(n, 2) + C(n, 4) bernilai 1, 2, 4, 8, 16 untuk n = 1, 2, 3, 4, 5, tetapi P_M(6) = 31 != 2^5 = 32.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan a_n = 2^n + n(n-1)(n-2)(n-3) cocok persis dengan 2^n pada n = 0, 1, 2, 3, tetapi pada n = 4 bernilai 16 + 24 = 40 != 16. Latihan: Periksa apakah f(n) = n^2 + n + 41 selalu menghasilkan bilangan prima untuk semua n &gt;= 0. Kunci: Tidak; untuk n = 40 memberi 40*41 + 41 = 41^2 (komposit) dan untuk n = 41 memberi 41*43 (komposit).</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan prinsip validitas pembuktian dalam lingkup buku ini; pembahasan teori komputabilitas tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan filosofis langsung mengapa Bab 9 (Menebak lalu memeriksa) bersifat wajib. Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 1; Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan jawaban akhir langsung dari kolom pola tabel tanpa mengujinya ke persamaan rekursi asli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Menebak lalu memeriksa</h2></summary>
<p><strong>Catatan:</strong> Membahas metode tebak-dan-induksi (substitution method ala CLRS) baik untuk rumus eksak maupun batas atas/bawah berbentuk ketaksamaan.</p>

  <details>
  <summary><h3>A. Tahapan metode tebak-dan-induksi untuk rumus eksak</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan disiplin dua langkah: ajukan bentuk f(n) dengan alasan jelas lalu buktikan dengan induksi matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur tebak-lalu-periksa untuk mengesahkan kandidat solusi eksak dari rekursi linear maupun pembagian dua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber tebakan yang baik: substitusi mundur, tabel nilai, atau analogi rekursi dikenal.</li>
    <li>Penggunaan hipotesis induksi tepat sesuai indeks yang dibutuhkan (n-1 atau floor(n/2)).</li>
    <li>Manipulasi aljabar langkah induktif hingga persis cocok dengan bentuk kandidat.</li>
    <li>Verifikasi basis induksi yang sesuai dengan domain klaim.</li>
    <li>Penarikan kesimpulan formal yang mengikat seluruh n &gt;= n_0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode substitusi tebak-dan-periksa (guess-and-verify) terdiri dari (1) merumuskan hipotesis eksplisit f(n) untuk solusi rekursi, dan (2) membuktikan kebenaran f(n) dengan induksi matematika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk T(n) = G(T(m), n) dengan m &lt; n: asumsikan T(m) = f(m) bagi semua n_0 &lt;= m &lt; n (induksi kuat), lalu tunjukkan G(f(m), n) = f(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = 3a_{n-1} - 2, a_0 = 2, tebak a_n = 3^n + 1. Basis n = 0: 3^0 + 1 = 2 = a_0. Induksi: a_k = 3(3^{k-1} + 1) - 2 = 3^k + 3 - 2 = 3^k + 1. Terbukti. Latihan: Buktikan bahwa a_n = 2a_{n-1} + 3, a_0 = 0 memenuhi a_n = 3(2^n - 1). Kunci: Basis 3(1-1)=0; induksi 2*3(2^{k-1}-1)+3 = 3*2^k - 6 + 3 = 3(2^k - 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk verifikasi tebakan eksplisit maupun ketaksamaan; metode mencari tebakan dari akar karakteristik ada di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan standar pembuktian di Bab 1.E dan tabel eksplorasi di Bab 8. Sumber: Cormen et al. (2022), §4.3, hlm. 90-94; Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pernyataan yang sedang dibuktikan di dalam hipotesis induksi tanpa menurunkan indeks terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Menetapkan parameter tak tentu c pada tebakan batas atas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menebak bentuk seperti T(n) &lt;= c*n*log_2 n dengan konstanta c dibiarkan simbolik hingga langkah akhir induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rentang konstanta c yang sah sehingga langkah induktif maupun basis ketaksamaan keduanya terpenuhi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan menetapkan nilai numerik c di awal sebelum langkah induksi selesai.</li>
    <li>Penggunaan hipotesis induksi T(m) &lt;= c*m*log_2 m pada m = floor(n/2).</li>
    <li>Pemilihan c agar memenuhi syarat basis sekaligus ketaksamaan induktif.</li>
    <li>Mengapa syarat batas n &gt;= n_0 terkadang perlu digeser dari n = 1 ke n = 2.</li>
    <li>Penulisan akhir yang menyatakan secara eksplisit pasangan (c, n_0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan T(n) &lt;= c*h(n) bagi semua n &gt;= n_0, konstanta c &gt; 0 harus dipilih cukup besar sehingga (i) T(n_0) &lt;= c*h(n_0) (basis) dan (ii) langkah induktif menghasilkan batas &lt;= c*h(n) tanpa sisa positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk T(n) = 2T(floor(n/2)) + n: substitusi memberi &lt;= 2c*floor(n/2)*log_2(floor(n/2)) + n &lt;= c*n*(log_2 n - 1) + n = c*n*log_2 n + (1 - c)n &lt;= c*n*log_2 n bila c &gt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T(n) = 2T(floor(n/2)) + n dengan T(1) = 1, pada n = 1 nilai log_2 1 = 0 sehingga basis gagal di n = 1. Geser basis ke n = 2 (T(2)=4) dan n = 3 (T(3)=5). Karena 4 &lt;= c*2*1 =&gt; c &gt;= 2, dan 5 &lt;= c*3*log_2 3 (≈4,75c) =&gt; c &gt;= 2 juga cukup. Pilih c = 2, n_0 = 2. Latihan: Tentukan syarat minimal c agar T(n) = 2T(floor(n/2)) + 3n memenuhi T(n) &lt;= c*n*log_2 n. Kunci: Langkah induktif menuntut (3 - c)n &lt;= 0 =&gt; c &gt;= 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pembuktian batas atas/bawah induktif; tidak membahas manipulasi notasi asimtotik formal di luar kebutuhan dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke taksiran laju pertumbuhan di Bab 16. Sumber: Cormen et al. (2022), §4.3, hlm. 90-93.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih c = 1 tanpa memeriksa bahwa pada n = 1, c*1*log_2 1 = 0 tidak mungkin lebih besar atau sama dengan T(1) = 1.</p>
  </details>

  <details>
  <summary><h3>C. Trik mengurangi suku berorde rendah saat induksi macet</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik memperkuat hipotesis induksi (misalnya dari c*n menjadi c*n - d) ketika muncul sisa konstanta positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki tebakan batas atas yang gagal karena sisa konstanta +b dengan mengurangkan suku berorde lebih rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala macet: langkah induktif menghasilkan c*n + 1, bukan &lt;= c*n.</li>
    <li>Solusi paradoks: perkuat hipotesis menjadi T(n) &lt;= c*n - d dengan d &gt; 0.</li>
    <li>Pemilihan nilai d agar dapat menyerap konstanta +b.</li>
    <li>Syarat tambahan pada c agar basis tetap terpenuhi sesudah dikurangi d.</li>
    <li>Pencocokan ketaksamaan akhir secara ketat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan hipotesis induksi adalah penggantian klaim T(n) &lt;= c*h(n) menjadi T(n) &lt;= c*h(n) - d*l(n) dengan d &gt; 0 dan l(n) tumbuh lebih lambat dari h(n) agar suku pengganggu positif terhapus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk T(n) = T(floor(n/2)) + T(ceil(n/2)) + 1: tebakan T(n) &lt;= c*n - b memberi &lt;= c*n - 2b + 1 = (c*n - b) + (1 - b) &lt;= c*n - b bila b &gt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuktikan T(n) &lt;= c*n secara langsung pada T(n) = 2T(floor(n/2)) + 1 menghasilkan c*n + 1 (gagal). Dengan T(n) &lt;= c*n - 1 (n &gt;= 1, T(1) = 1): langkah induksi memberi &lt;= 2(c*floor(n/2) - 1) + 1 &lt;= c*n - 2 + 1 = c*n - 1. Basis T(1) = 1 &lt;= c - 1 =&gt; pilih c = 2. Terbukti T(n) &lt;= 2n - 1. Latihan: Cari nilai b minimal agar T(n) = 2T(floor(n/2)) + 5 memenuhi T(n) &lt;= c*n - b. Kunci: -2b + 5 &lt;= -b =&gt; b &gt;= 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk perbaikan induksi batas atas pada rekursi elementer; teknik fungsi Lyapunov di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi senjata utama saat verifikasi rekursi pohon bercabang di Bab 7 dan Bab 16. Sumber: Cormen et al. (2022), §4.3, hlm. 92-94.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan c untuk mencoba menghapus suku +1 pada c*n + 1, padahal menaikkan c tidak pernah menghilangkan konstanta +1 di luar c*n.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari jebakan konstanta berubah pada langkah induktif</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kesalahan halus saat menulis T(n) &lt;= c*n + n = (c+1)n lalu mengklaim terbukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bukti induktif yang sah (konstanta c tetap) dari bukti palsu di mana konstanta c membesar setiap langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan mutlak: konstanta c pada kesimpulan harus identik dengan c pada hipotesis.</li>
    <li>Kesalahan umum: menyamarkan O(n) sebagai 'c*n + n = O(n)' di tengah induksi.</li>
    <li>Alasan mengapa kesalahan ini bisa 'membuktikan' klaim salah seperti T(n) = O(n) untuk T(n) = 2T(n/2) + n.</li>
    <li>Penggunaan tanda ketaksamaan eksplisit tanpa notasi O-besar di dalam induksi.</li>
    <li>Prosedur audit singkat untuk memeriksa konsistensi simbol c.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jebakan konstanta bergeser (moving-target constant) terjadi bila bukti induksi menyimpulkan T(n) &lt;= c'*h(n) dengan c' &gt; c sementara hipotesis mengasumsikan T(m) &lt;= c*h(m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sah: T(n) &lt;= c*h(n) + (negatif/nol) &lt;= c*h(n). Tidak sah: T(n) &lt;= c*h(n) + positif = (c + delta)*h(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim palsu 'T(n) = O(n)' untuk Merge Sort T(n) = 2T(n/2) + n gagal karena T(n) &lt;= 2(c*n/2) + n = (c + 1)n; nilai c+1 tidak sama dengan c, sehingga klaim tidak terbukti. Latihan: Mengapa argumen 'a_n = a_{n-1} + 2 =&gt; a_n &lt;= c + 2 =&gt; a_n = O(1)' salah? Kunci: Karena konstanta bertambah +2 di setiap langkah, nilai akhirnya tumbuh 2n, bukan tetap O(1).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas ketepatan logika induksi pada batas rekursi; teori formal kelas kompleksitas P/NP berada di ranah lain.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan daftar kesalahan umum Bab 11 dan pembuktian formal Bab 1.E. Sumber: Cormen et al. (2022), §4.3, hlm. 93.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai notasi asimtotik O(...) secara langsung di dalam kalimat hipotesis induksi sehingga pertambahan konstanta tidak terlihat.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun kontra-contoh untuk menggugurkan tebakan keliru</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara cepat membuktikan sebuah rumus dugaan salah cukup dengan satu nilai n yang tidak cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan indeks n terkecil tempat rumus dugaan menyimpang dari definisi rekursi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa satu kontra-contoh sudah cukup untuk membatalkan klaim 'untuk semua n'.</li>
    <li>Strategi pengujian berurutan: n = n_0, n_0 + 1, n_0 + 2, hingga n_0 + 4.</li>
    <li>Perbandingan nilai langsung dari rekursi dengan nilai dari rumus dugaan.</li>
    <li>Penggunaan selisih kedua nilai untuk mendiagnosis apa yang keliru (nilai awal atau koefisien).</li>
    <li>Pemisahan antara rumus yang salah total dan rumus yang hanya perlu pergeseran indeks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk klaim universal 'a_n = f(n) untuk semua n &gt;= n_0', nilai m &gt;= n_0 disebut kontra-contoh apabila nilai aktual a_m dari rekursi memenuhi a_m != f(m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kontra-contoh berurutan: hitung e_m = a_m - f(m) untuk m = n_0, n_0+1, ...; jika e_m != 0, klaim gugur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dugaan bahwa a_n = 2a_{n-1} + 1 (a_0 = 1) memiliki solusi f(n) = 2^n + n gugur di n = 2: aktual a_1 = 3, a_2 = 7, sedangkan f(2) = 4 + 2 = 6 != 7. Latihan: Tentukan nilai n terkecil yang menggugurkan dugaan a_n = n^2 + 1 untuk rekursi a_n = a_{n-1} + 2n - 1 dengan a_0 = 1. Kunci: Tidak ada kontra-contoh; basis n = 0 memberi 1 = 1 dan langkah induksi memberi k^2 + 1 + 2(k+1) - 1 = (k+1)^2 + 1, sehingga dugaan sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pengujian keabsahan solusi rekursi diskrit; tidak membahas pengujian statistik hipotesis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 9 ke Bab 10 (Memeriksa solusi dengan nilai awal). Sumber: Epp (2020), §5.7, hlm. 347-349.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sebuah rumus salah tanpa menghitung ulang kedua ruas pada indeks yang persis sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Memeriksa solusi dengan nilai awal</h2></summary>
<p><strong>Catatan:</strong> Berfokus pada protokol audit akhir terhadap rumus tertutup memakai nilai awal, suku tetangga, kasus batas domain, serta pergeseran indeks.</p>

  <details>
  <summary><h3>A. Audit tiga lapis: nilai awal, suku kedua, dan suku ketiga</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol pemeriksaan cepat untuk memastikan hasil akhir bebas dari galat aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan audit tiga titik awal dan satu substitusi umum ke persamaan rekursi sebelum menyerahkan jawaban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapis 1: hitung f(n_0) dan cocokkan eksak dengan a_{n_0}.</li>
    <li>Lapis 2: hitung a_{n_0+1} dari rekursi lalu bandingkan dengan f(n_0+1).</li>
    <li>Lapis 3: hitung a_{n_0+2} dari rekursi lalu bandingkan dengan f(n_0+2).</li>
    <li>Lapis 4: substitusi simbolik f(n) dan f(n-1) ke persamaan rekursi asli.</li>
    <li>Jika keempat lapis cocok, solusi dijamin benar secara matematis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit kelengkapan solusi rekursi orde pertama mensyaratkan kesamaan nilai pada basis n_0 serta kesamaan aljabar G(f(n-1), n) = f(n) untuk semua n &gt; n_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: (1) f(n_0) == a_{n_0}; (2) f(n_0+1) == G(a_{n_0}, n_0+1); (3) f(n_0+2) == G(a_{n_0+1}, n_0+2); (4) f(n) - G(f(n-1), n) == 0 secara simbolik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = 2a_{n-1} + 3, a_0 = 1, kandidat f(n) = 4*2^n - 3. Audit: f(0)=1 (=a_0), f(1)=5 (=2(1)+3), f(2)=13 (=2(5)+3), simbolik: 2(4*2^{n-1}-3)+3 = 4*2^n - 3 = f(n). Lolos semua. Latihan: Audit kandidat f(n) = 3^n + 2 untuk a_n = 3a_{n-1} - 4 dengan a_0 = 3. Kunci: f(0)=3, f(1)=5 (=3*3-4), f(2)=11 (=3*5-4), simbolik 3(3^{n-1}+2)-4 = 3^n+2. Valid.</p>
  <h4>Batas Cakupan</h4>
  <p>Dikhususkan bagi rekursi orde satu; untuk orde dua atau lebih pemeriksaan wajib menyertakan seluruh nilai awal (a_0, a_1, ...).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti verifikasi standar dari Bab 1.C dan Bab 9.A. Sumber: Epp (2020), §5.7; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa f(0) = a_0 sehingga kesalahan koefisien pangkat atau tanda suku beban tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>B. Menangani ketidaksesuaian akibat indeks awal berbeda (0 vs 1)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan cara memperbaiki rumus yang sebenarnya sudah benar bentuknya tetapi meleset satu indeks karena beda konvensi n_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi solusi yang berbasis n_0 = 0 ke n_0 = 1 (dan sebaliknya) tanpa mengulang seluruh penurunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali gejala: deretan nilai cocok tetapi tergeser satu kolom ke kiri atau kanan.</li>
    <li>Aturan pergeseran: mengganti n menjadi n - 1 bila nilai awal pindah dari 0 ke 1.</li>
    <li>Memeriksa kembali apakah suku beban g(n) ikut bergeser atau tetap.</li>
    <li>Menyederhanakan eksponen r^{n-1} agar konsisten dengan nilai awal baru.</li>
    <li>Penulisan eksplisit domain berlaku di samping jawaban akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi indeks memetakan solusi f(n) untuk domain n &gt;= 0 menjadi f*(n) = f(n - n_0) bagi relasi identik berindeks geser yang dimulai pada n_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika a_n = r*a_{n-1} + c memiliki a_0 = A dengan solusi f(n), maka untuk a_1 = A (bila suku beban konstan), solusinya adalah f(n - 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menara Hanoi T(n) = 2T(n-1) + 1 memiliki T(1) = 1 =&gt; T(n) = 2^n - 1. Jika diindeks ulang mulai n = 0 (M(0) = 1), maka M(n) = 2^{n+1} - 1. Latihan: Jika a_n = 3a_{n-1} + 2 dengan a_0 = 1 memberi a_n = 2*3^n - 1, tentukan rumus bila kondisi awalnya diganti menjadi a_1 = 1. Kunci: Geser n ke n - 1 memberi a_n = 2*3^{n-1} - 1 (cek: a_1 = 2 - 1 = 1, a_2 = 5 = 3(1)+2).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan geser murni berlaku langsung saat suku beban g(n) konstan; bila g(n) bergantung n, tetap lakukan pergeseran lengkap Bab 4.E.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 4.E dan meminimalkan salah tafsir di soal cerita Bab 14. Sumber: Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan geseran n -&gt; n - 1 pada relasi dengan suku beban bergantung n seperti +n tanpa menghitung ulang suku beban.</p>
  </details>

  <details>
  <summary><h3>C. Menetapkan kembali parameter bebas saat nilai awal berubah</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan bentuk umum berparameter C untuk menghitung cepat dampak perubahan nilai awal tanpa mengulang penjumlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan bagian solusi yang bergantung pada a_0 dari bagian yang hanya bergantung pada suku beban g(n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur umum rekursi linear orde satu: a_n = C*r^n + a_n^{(p)}.</li>
    <li>Bagian C*r^n mengendalikan perubahan nilai awal a_0.</li>
    <li>Bagian khusus a_n^{(p)} tidak berubah selama g(n) tetap sama.</li>
    <li>Menghitung C baru langsung dari a_{n_0} - a_{n_0}^{(p)} dibagi r^{n_0}.</li>
    <li>Interpretasi stabilitas: bila |r| &lt; 1, pengaruh perubahan nilai awal meluruh menuju nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a_n = r*a_{n-1} + g(n), perubahan nilai awal sebesar Delta a_0 = a'_0 - a_0 mengubah seluruh barisan tepat sebesar r^n * Delta a_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a'_n = a_n + (a'_0 - a_0) * r^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 2a_{n-1} + 1, saat a_0 = 0 solusinya a_n = 2^n - 1. Jika a_0 diubah menjadi 5, maka tanpa mengulang substitusi, a'_n = (2^n - 1) + 5*2^n = 6*2^n - 1. Latihan: Jika a_n = (1/2)a_{n-1} + 4 dengan a_0 = 2 memberi 8 - 6*(1/2)^n, tentukan solusi saat a_0 = 10. Kunci: a'_n = 8 - 6*(1/2)^n + 8*(1/2)^n = 8 + 2*(1/2)^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada sensitivitas nilai awal rekursi orde satu; sistem orde tinggi dan kondisi awal simultan menjadi milik Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna pada kajian kasus pertumbuhan bakteri Bab 18 untuk membandingkan populasi awal berbeda. Sumber: Graham, Knuth, &amp; Patashnik (1994), Ch. 1; Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengganti nilai awal dari 0 ke 5 hanya menambahkan +5 pada hasil akhir tanpa mengalikan 5 dengan faktor r^n.</p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan kasus batas domain (r = 0, r = 1, dan n = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan rumus tertutup terhadap nilai parameter khusus yang dapat memicu pembagian nol atau bentuk tak tentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi parameter degeneratif (r = 1, r = 0, q = r) dan menyediakan cabang rumus terpisah yang terdefinisi baik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian nol (r - 1) saat r = 1 pada rumus deret geometri.</li>
    <li>Bentuk 0^0 pada r^n saat r = 0 dan n = 0.</li>
    <li>Kasus resonansi q = r pada suku beban eksponensial q^n.</li>
    <li>Penulisan syarat parameter di samping setiap rumus berparameter.</li>
    <li>Uji substitusi parameter tepat di titik batas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus degeneratif terjadi bila nilai parameter tertentu membuat rumus umum tidak terdefinisi (seperti penyebut nol) meskipun persamaan rekursinya sendiri tetap sah dan memiliki solusi tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a_n = r*a_{n-1} + c: pisahkan r = 1 =&gt; a_n = a_0 + c*n; r = 0 =&gt; a_n = c (untuk n &gt;= 1) dan a_0 tetap; r != 0, 1 =&gt; a_n = r^n*a_0 + c*(r^n - 1)/(r - 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = r*a_{n-1} + 5, jika r = 1, rumus 5(r^n-1)/(r-1) menjadi 0/0. Cabang khusus memberi a_n = a_0 + 5n. Latihan: Tentukan cabang khusus solusi a_n = r*a_{n-1} + 2^n (a_0 = 1) saat r = 2. Kunci: a_n = (n + 1)*2^n (terverifikasi n=0: 1, n=1: 4, n=2: 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk parameter riil elementer; studi limit kontinu seperti aturan L'Hôpital tidak diperlukan bila cabang diskrit dituliskan langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan kasus r = 1 di Bab 2.C dan resonansi di Bab 2.D. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2-2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai r = 1 ke rumus pecahan (r^n - 1)/(r - 1) alih-alih berpindah ke cabang linear a_0 + c*n.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi silang dengan kalkulator atau skrip pendek</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan perhitungan berulang sederhana untuk mengecek 10 suku pertama secara bebas dari galat hitung manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keluaran iteratif rekursi terhadap evaluasi rumus tertutup untuk n = 0 sampai n = 10 sebagai kontrol akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran komputasi numerik sebagai pemeriksa galat aljabar, bukan pengganti bukti.</li>
    <li>Menulis loop pendek yang membandingkan a_n (iteratif) dan f(n) (eksplisit).</li>
    <li>Kewaspadaan terhadap galat pembulatan titik mengambang (floating point) pada pecahan.</li>
    <li>Penggunaan pecahan eksak atau bilangan bulat bila r rasional.</li>
    <li>Catatan singkat saat memeriksa kasus n besar seperti n = 20.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi komputasional adalah pengujian kesamaan |a_n - f(n)| = 0 (aritmetika eksak) atau di bawah toleransi pembulatan untuk sejumlah indeks uji n_0 &lt;= n &lt;= N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek: inisialisasi a = a_0; untuk n = n_0+1..N perbarui a = G(a, n) dan periksa apakah a == f(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = 2a_{n-1} + n, a_0 = 1 dan kandidat f(n) = 3*2^n - n - 2: n=0: 1 vs 1; n=1: 3 vs 3; n=2: 8 vs 8; n=3: 19 vs 19; n=4: 42 vs 42. Seluruhnya cocok. Latihan: Periksa n = 0..4 secara manual untuk a_n = 3a_{n-1} + 1, a_0 = 0 dan kandidat f(n) = (3^n - 1)/2. Kunci: n=0: 0; n=1: 1; n=2: 4; n=3: 13; n=4: 40; keduanya cocok tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi numerik melengkapi pembuktian; tidak boleh dipakai sendirian untuk menyatakan solusi berlaku untuk seluruh n tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus penyelesaian dan pemeriksaan sebelum masuk ke diagnosis kesalahan umum di Bab 11. Sumber: Epp (2020), §5.7; Lehman, Leighton, &amp; Meyer (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai hasil floating-point seperti 0.9999999999999999 sebagai bukti bahwa rumus eksak salah tanpa memeriksa pembulatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum substitusi</h2></summary>
<p><strong>Catatan:</strong> Katalog diagnosis kesalahan yang paling sering terjadi saat menyelesaikan rekursi lewat substitusi dan penjumlahan beserta cara memperbaikinya.</p>

  <details>
  <summary><h3>A. Salah kurung saat mendistribusikan koefisien pengali</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kelalaian memberi tanda kurung ketika mengganti a_{n-1} dengan ekspresi majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki galat distribusi koefisien r*(r*a_{n-2} + c) + c yang sering berubah keliru menjadi r^2*a_{n-2} + c + c.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban membungkus ekspresi pengganti a_{n-1} dengan tanda kurung.</li>
    <li>Distribusi penuh r ke seluruh suku di dalam kurung.</li>
    <li>Gejala khas: koefisien suku c tidak membentuk deret pangkat r^j.</li>
    <li>Dampak besarnya: jawaban akhir menjadi linear padahal seharusnya eksponensial.</li>
    <li>Uji deteksi cepat memakai substitusi pada k = 2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat distribusi terjadi saat pengali luar r hanya dikalikan pada suku rekursif r*a_{n-2} dan tidak dikalikan pada suku tambahan c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Benar: r*(r*a_{n-2} + c) + c = r^2*a_{n-2} + r*c + c. Salah: r^2*a_{n-2} + c + c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 3a_{n-1} + 2, bentuk salah memberi 9a_{n-2} + 4, sehingga untuk a_0 = 1 menghasilkan a_2 = 13. Bentuk benar adalah 3(3a_{n-2}+2)+2 = 9a_{n-2} + 8, menghasilkan a_2 = 17. Latihan: Temukan galat pada ekspansi T(n) = 2T(n/2) + n =&gt; 2(2T(n/4) + n/2) + n = 4T(n/4) + n/2 + n. Kunci: 2*(n/2) = n (bukan n/2), sehingga baris benar adalah 4T(n/4) + 2n.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan aljabar saat substitusi; masalah desain model di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 2.A dan Bab 7.A. Sumber: Epp (2020), §5.7; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Terburu-buru menghilangkan tanda kurung ketika mengerjakan langkah substitusi lebih dari dua tingkat.</p>
  </details>

  <details>
  <summary><h3>B. Menyederhanakan bilangan terlalu dini sehingga pola tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menggabungkan hasil kali/tambah menjadi satu angka menghancurkan keterbacaan pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca terbiasa mempertahankan bentuk terfaktor (pangkat, perkalian, jumlah) selama proses substitusi sampai pola eksplisit jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan '3^2*a_{n-2} + 2*(3 + 1)' versus '9a_{n-2} + 8'.</li>
    <li>Penggunaan tanda kali eksplisit untuk membedakan koefisien dari indeks.</li>
    <li>Penyatuan suku baru dilakukan sesudah tiga sampai empat lapis selesai.</li>
    <li>Penghematan waktu saat berhadapan dengan suku beban non-konstan.</li>
    <li>Kemudahan melacak asal setiap konstanta ketika terjadi salah hitung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan prematur adalah reduksi aritmetika yang melebur struktur pangkat, faktorial, atau penjumlahan menjadi bilangan tunggal sebelum ekspresi umum langkah ke-k teridentifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan simpan struktur: biarkan suku sebagai sum r^j * g(n - j) atau prod c_i hingga langkah ke-k selesai ditulis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 2a_{n-1} + n, menulis 2(2a_{n-2}+(n-1))+n = 4a_{n-2} + 3n - 2 menyembunyikan pola. Menulis 2^2 a_{n-2} + 2(n-1) + n langsung memperlihatkan jumlah sum_{j=0}^{k-1} 2^j(n-j). Latihan: Tulis tiga langkah substitusi mundur untuk a_n = 2a_{n-1} + 3 tanpa melebur angka 3*(2+1). Kunci: a_n = 2^3 a_{n-3} + 3*(2^2 + 2^1 + 2^0).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan ini mengatur proses kerja substitusi; pada baris jawaban akhir ekspresi tetap harus disederhanakan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan tabel dua kolom Bab 8.C. Sumber: Epp (2020), §5.7, hlm. 340-342.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjumlahkan 2(n-1) + n menjadi 3n - 2 pada langkah kedua sehingga pola umum gagal ditemukan.</p>
  </details>

  <details>
  <summary><h3>C. Tertukar batas indeks n_0 = 0 dan n_0 = 1</h3></summary>
  <p><strong>Catatan:</strong> Membedah galat off-by-one akibat menganggap semua barisan dimulai pada indeks nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki kesalahan jumlah langkah k dan batas bawah sigma ketika kondisi awal diberikan pada n_0 = 1 atau n_0 = 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencocokkan persamaan berhenti n - k = n_0 terlebih dahulu.</li>
    <li>Jumlah suku selalu n - n_0, bukan selalu n.</li>
    <li>Pengujian langsung dengan memasang n = n_0 harus mengembalikan a_{n_0}.</li>
    <li>Kesalahan umum pada deret geometri saat indeks awal digeser.</li>
    <li>Kejelasan menuliskan domain berlaku di samping hasil akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat basis indeks terjadi saat rumus yang diturunkan dengan asumsi nilai awal a_0 dipakai langsung pada masalah yang menetapkan nilai awal a_1 atau a_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbaikan: gunakan k = n - n_0 dan substitusi a_{n_0} pada baris akhir; cek saat n = n_0 nilai r^{n-n_0} = r^0 = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1} + 3 dengan a_1 = 4, memakai rumus salah a_1 + 3n memberi a_1 = 7 (!= 4). Rumus benar a_1 + 3(n - 1) = 3n + 1 memberi a_1 = 4. Latihan: Koreksi solusi salah a_n = 2^n*a_1 + (2^n - 1) untuk a_n = 2a_{n-1} + 1, a_1 = 2. Kunci: Seharusnya k = n - 1: a_n = 2^{n-1}*2 + (2^{n-1} - 1) = 3*2^{n-1} - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup kesalahan indeks awal tunggal; penggabungan banyak kondisi awal ada pada Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali protokol Bab 4.A dan Bab 10.B. Sumber: Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis a_0 = 0 secara diam-diam saat soal hanya mendefinisikan barisan mulai n = 1.</p>
  </details>

  <details>
  <summary><h3>D. Salah menerapkan rumus deret geometri pada suku beban</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan kekeliruan memakai rumus deret geometri konstan untuk suku beban yang bergantung n atau saat r = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali syarat berlakunya rumus (r^k - 1)/(r - 1) dan menggantinya dengan metode tepat ketika syarat dilanggar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus c*(r^k - 1)/(r - 1) hanya sah bila r != 1 dan c konstan terhadap j.</li>
    <li>Tidak sah dipakai pada sum r^j * (n - j) karena faktor (n - j) berubah.</li>
    <li>Tidak sah dipakai saat r = 1 (menghasilkan pembagian nol).</li>
    <li>Kewajiban memeriksa tanda pembilang dan penyebut konsisten.</li>
    <li>Alternatif: gunakan deret aritmetika-geometri atau faktor penjumlah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyalahgunaan rumus deret geometri terjadi bila penjumlahan dengan suku non-geometri diperlakukan seolah-olah koefisien pengalinya tetap konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek rasio u_{j+1}/u_j: hanya boleh menggunakan rumus deret geometri apabila rasio tersebut konstan terhadap indeks jumlah j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sum_{j=0}^{k-1} 2^j * (n - j), rasio suku berurutan bukan 2 karena faktor (n - j) ikut berubah. Solusi benar memerlukan pemisahan n*sum 2^j - sum j*2^j. Latihan: Mengapa sum_{j=0}^{n-1} 3^j * 2^{n-j} tetap merupakan deret geometri? Kunci: Karena dapat ditulis 2^n * sum_{j=0}^{n-1} (3/2)^j dengan rasio konstan 3/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kesalahan penerapan deret hingga; uji konvergensi deret tak hingga berada di Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 2.C, Bab 2.D, dan Bab 5.C. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik keluar (n - j) dari tanda sigma seolah-olah ia konstanta bebas terhadap j.</p>
  </details>

  <details>
  <summary><h3>E. Menganggap substitusi berpola otomatis sah tanpa bukti</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kesalahan logika klasik melompat dari 'terlihat jelas polanya' langsung ke kesimpulan tanpa induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit draf penyelesaian sendiri untuk menemukan lompatan logika ('dan seterusnya') lalu menutupnya dengan bukti induksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola tiga langkah hanya menghasilkan dugaan (konjektur).</li>
    <li>Mengapa penulisan 'dst.' rawan menyembunyikan pengecualian di suku besar.</li>
    <li>Kewajiban menulis minimal kerangka induksi 4 baris setelah substitusi.</li>
    <li>Peran uji basis n_0 dan uji simbolik pada n = k + 1.</li>
    <li>Peningkatan kualitas argumen pada laporan dan ujian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lompatan deduktif adalah penarikan kesimpulan universal atas semua n &gt;= n_0 hanya berdasarkan sejumlah berhingga ekspansi atau contoh numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup setiap substitusi dengan: Basis (cek n_0) -&gt; Asumsi P(k) -&gt; Buktikan P(k+1) memakai rekursi -&gt; Simpulkan berlaku untuk semua n &gt;= n_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah menemukan dugaan a_n = 2^n - 1 untuk a_n = 2a_{n-1} + 1 (a_0 = 0), bukti resmi menutup dengan: a_0 = 0 = 2^0 - 1, dan jika a_k = 2^k - 1 maka a_{k+1} = 2(2^k - 1) + 1 = 2^{k+1} - 1. Latihan: Perbaiki draf 'a_1=2, a_2=4, a_3=8, dst., jadi a_n = 2^n' untuk a_n = 2a_{n-1}, a_1 = 2. Kunci: Tambahkan basis a_1 = 2^1 = 2 dan langkah induksi a_{k+1} = 2*a_k = 2*2^k = 2^{k+1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan standar pembuktian buku ini tanpa mengulas sistem aksiomatika logika formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menjadi standar disiplin selama mengerjakan Bab 12 dan Bab 13. Sumber: Epp (2020), §5.7; Lehman, Leighton, &amp; Meyer (2015), Ch. 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti tepat setelah menuliskan tanda sigma tertutup tanpa memverifikasi ulang hasil akhirnya ke persamaan asli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan substitusi</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertahap untuk mengasah ketangkasan substitusi mundur, maju, loncatan indeks, koefisien berubah, dan pembagian dua lengkap dengan kunci verifikasi.</p>

  <details>
  <summary><h3>A. Latihan tingkat dasar: koefisien tetap dan beban konstan</h3></summary>
  <p><strong>Catatan:</strong> Latihan penguatan mekanisme substitusi mundur dan maju untuk bentuk a_n = r*a_{n-1} + c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan enam soal rekursi linear orde satu berkoefisien tetap dengan tepat tanpa kesalahan tanda maupun indeks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi nilai r positif bulat, negatif, dan pecahan.</li>
    <li>Variasi nilai awal pada n_0 = 0 dan n_0 = 1.</li>
    <li>Kasus khusus r = 1 sebagai pembanding linear.</li>
    <li>Wajib mencantumkan uji tiga nilai awal.</li>
    <li>Wajib menulis kerangka induksi singkat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok soal tipe A mencakup relasi a_n = r*a_{n-1} + c dengan r in R dan c in R tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kontrol: jika a_0 diketahui dan r != 1, hasil akhir harus berbentuk A*r^n + B dengan B = c/(1 - r) dan A = a_0 - B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selesaikan a_n = 4a_{n-1} - 3 dengan a_0 = 2. Substitusi memberi a_n = 4^n*2 - 3*(4^n - 1)/3 = 4^n + 1. Latihan: (1) a_n = 2a_{n-1} - 1, a_0 = 3; (2) a_n = (1/3)a_{n-1} + 2, a_0 = 0; (3) a_n = -a_{n-1} + 4, a_0 = 1. Kunci: (1) 2*2^n + 1 = 2^{n+1} + 1; (2) 3 - 3*(1/3)^n = 3 - 3^{1-n}; (3) 2 - (-1)^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada orde satu koefisien tetap dengan suku beban konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 2.A-2.C dan Bab 4.A. Sumber: Epp (2020), §5.7 (Latihan); Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat c negatif (misal -3) sehingga menghasilkan 4^n - 1 alih-alih 4^n + 1.</p>
  </details>

  <details>
  <summary><h3>B. Latihan tingkat menengah: suku beban bergantung n</h3></summary>
  <p><strong>Catatan:</strong> Soal substitusi mundur untuk g(n) linear, eksponensial, dan kasus resonansi q = r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspresikan penjumlahan sigma yang muncul dari substitusi dan menyederhanakannya menjadi bentuk tertutup bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal berbentuk a_n = r*a_{n-1} + d*n.</li>
    <li>Soal berbentuk a_n = r*a_{n-1} + q^n dengan q != r.</li>
    <li>Soal resonansi a_n = r*a_{n-1} + r^n.</li>
    <li>Uji substitusi nilai awal n = 0, 1, 2, 3.</li>
    <li>Pemeriksaan konsistensi dengan metode faktor penjumlah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok soal tipe B mencakup relasi linear orde satu berkoefisien tetap dengan g(n) bukan konstanta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_n = r^n * a_0 + sum_{j=0}^{n-1} r^j * g(n - j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selesaikan a_n = 2a_{n-1} + n dengan a_0 = 0. Normalisasi atau substitusi memberi a_n = 2^{n+1} - n - 2. Uji: n=0: 0, n=1: 1, n=2: 4, n=3: 11; manual: 0, 1, 4, 11. Latihan: (1) a_n = 3a_{n-1} + 2^n, a_0 = 1; (2) a_n = 3a_{n-1} + 3^n, a_0 = 2. Kunci: (1) 3^{n+1} - 2^{n+1}; (2) (n + 2)*3^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada orde satu; kasus suku beban kompleks orde dua diselesaikan dengan metode Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan gabungan Bab 2.D dan Bab 5.D. Sumber: Rosen (2019), §8.1; Graham, Knuth, &amp; Patashnik (1994), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan rumus resonansi q = r dengan bentuk pecahan q != r.</p>
  </details>

  <details>
  <summary><h3>C. Latihan koefisien berubah dan substitusi variabel</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan soal yang melibatkan faktorial, pecahan berantai, serta transformasi logaritma atau kebalikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali transformasi paling ringkas (faktor penjumlah atau substitusi variabel) untuk soal nonlinear dan koefisien berubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal berbentuk a_n = c_n*a_{n-1} yang membentuk faktorial atau pembatalan pecahan.</li>
    <li>Soal perpangkatan a_n = a_{n-1}^p yang diselesaikan dengan logaritma.</li>
    <li>Soal pecahan a_n = a_{n-1}/(1 + d*a_{n-1}) yang diselesaikan dengan b_n = 1/a_n.</li>
    <li>Kewajiban membalikkan variabel ke a_n.</li>
    <li>Validasi bahwa penyebut tidak bernilai nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok soal tipe C menguji pemilihan transformasi linearisasi atau faktor penjumlah s_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek bentuk -&gt; pilih b_n = phi(a_n) atau s_n = 1/prod c_k -&gt; selesaikan -&gt; kembalikan ke a_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = 2n*a_{n-1} dengan a_0 = 1, substitusi memberi a_n = 2^n * n!. Latihan: (1) a_n = a_{n-1}/(1 + 2a_{n-1}), a_0 = 1; (2) a_n = a_{n-1}^3, a_0 = 2. Kunci: (1) b_n = 1/a_n = b_{n-1} + 2, b_0 = 1 =&gt; b_n = 2n + 1 =&gt; a_n = 1/(2n + 1); (2) log_2 a_n = 3*log_2 a_{n-1} =&gt; a_n = 2^{3^n}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat transformasi variabel satu langkah standar.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 2.E dan Bab 2.F. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menerapkan invers variabel sehingga jawaban berhenti di b_n.</p>
  </details>

  <details>
  <summary><h3>D. Latihan rekursi loncatan dan sistem kopel</h3></summary>
  <p><strong>Catatan:</strong> Soal berindeks loncatan d = 2 dan sistem dua persamaan simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah relasi berloncatan menjadi kelas residu paritas dan menyatukan/mengurangkan sistem kopel 2x2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan genap-ganjil untuk a_n = r*a_{n-2} + c.</li>
    <li>Penyatuan solusi sebagai fungsi bercabang (piecewise).</li>
    <li>Pembentukan S_n = a_n + b_n dan D_n = a_n - b_n pada sistem simetris.</li>
    <li>Pemulihan a_n = (S_n + D_n)/2 dan b_n = (S_n - D_n)/2.</li>
    <li>Uji dua nilai awal berurutan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok soal tipe D mencakup rekursi loncatan satu suku pendahulu dan sistem rekursi 2x2 simetris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sub-barisan genap memakai a_0, ganjil memakai a_1; sistem simetris diuraikan lewat jumlah dan selisih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = a_{n-2} + 5, a_0 = 2, a_1 = 3: a_{2m} = 2 + 5m dan a_{2m+1} = 3 + 5m. Latihan: (1) a_n = 3a_{n-2}, a_0 = 1, a_1 = 2; (2) a_n = 2a_{n-1} + 3b_{n-1}, b_n = 3a_{n-1} + 2b_{n-1} dengan a_0 = 1, b_0 = 1. Kunci: (1) a_{2m} = 3^m, a_{2m+1} = 2*3^m; (2) S_n = 2*5^n, D_n = 0 =&gt; a_n = b_n = 5^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada loncatan satu suku dan sistem 2x2 simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 3.C dan Bab 3.E. Sumber: Epp (2020), §5.7; Lehman, Leighton, &amp; Meyer (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatukan a_0 dan a_1 ke dalam satu rumus tunggal tanpa memeriksa paritas indeks.</p>
  </details>

  <details>
  <summary><h3>E. Latihan rekursi pembagian dua dan induksi batas atas</h3></summary>
  <p><strong>Catatan:</strong> Soal gabungan pembagian indeks n = 2^k dan pembuktian ketaksamaan induktif dengan konstanta c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi eksak untuk n = 2^k sekaligus membuktikan batas atas induktif untuk n sembarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi indeks S(k) = T(2^k) pada tiga variasi biaya f(n).</li>
    <li>Verifikasi visual menggunakan pohon rekursi tiga lapis.</li>
    <li>Pembuktian batas atas T(n) &lt;= c*n*log_2 n atau T(n) &lt;= c*n - d.</li>
    <li>Penetapan nilai numerik eksplisit untuk c dan n_0.</li>
    <li>Pemeriksaan kasus n bukan pangkat dua dengan floor/ceil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok soal tipe E melatih keterampilan analisis algoritma bagi-dan-taklukkan menggunakan substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eksak (n = 2^k): T(n) = c_0*n^{log_2 a} + sum_{j=0}^{k-1} a^j*f(n/2^j). Ketaksamaan: pilih (c, n_0) agar basis dan induksi serempak sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk T(n) = 2T(n/2) + 4n, T(1) = 1, n = 2^k diperoleh T(n) = n*(4*log_2 n + 1). Latihan: (1) T(n) = T(n/2) + n, T(1) = 2 (n=2^k); (2) T(n) = 4T(n/2) + n, T(1) = 1 (n=2^k). Kunci: (1) 2n (cek n=1: 2, n=2: 4, n=4: 8); (2) 2n^2 - n (cek n=1: 1, n=2: 6, n=4: 28).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pembagian b = 2; variasi pembagian tiga atau b umum mengikuti pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 7 dan Bab 9.B-9.C. Sumber: Cormen et al. (2022), §4.3-4.4; Rosen (2019), §8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan c = 0 atau lupa memeriksa kasus basis n = 2 saat muncul faktor log_2 n.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan penjumlahan</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertahap untuk mengasah penyelesaian rekursi lewat metode penjumlahan polinomial, eksponensial, faktor penjumlah, dan teleskop.</p>

  <details>
  <summary><h3>A. Latihan penjumlahan polinomial dan kombinasi linear</h3></summary>
  <p><strong>Catatan:</strong> Soal rekursi selisih dengan suku beban berbentuk kombinasi k, k^2, dan k^3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan identitas S_0, S_1, S_2, dan S_3 serta menyederhanakan bentuk akhir tanpa galat penyebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal a_n = a_{n-1} + p(n) dengan nilai awal a_0 dan a_1.</li>
    <li>Pemecahan linear suku demi suku.</li>
    <li>Faktorisasi hasil akhir menjadi bentuk perkalian ringkas.</li>
    <li>Uji konsistensi pada n = 0, 1, 2, 3.</li>
    <li>Penggunaan derajat polinomial sebagai cek cepat (deg(a_n) = deg(g) + 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe ini menguji keterampilan menggunakan S_0(n)=n, S_1(n)=n(n+1)/2, S_2(n)=n(n+1)(2n+1)/6, dan S_3(n)=[n(n+1)/2]^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_n = a_0 + sum_{k=1}^{n} (c_0 + c_1*k + c_2*k^2 + c_3*k^3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = a_{n-1} + 3n^2 - n + 2, a_0 = 1: a_n = 1 + n(n+1)(2n+1)/2 - n(n+1)/2 + 2n = 1 + n^2(n+1) + 2n = n^3 + n^2 + 2n + 1. Latihan: (1) a_n = a_{n-1} + 4n - 2, a_0 = 3; (2) a_n = a_{n-1} + 6n^2, a_0 = 0. Kunci: (1) 2n^2 + 3; (2) n(n+1)(2n+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk suku beban polinomial berderajat paling tinggi 3.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 5.A dan Bab 5.B. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.5; Rosen (2019), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan koefisien 3 dengan penyebut 6 pada S_2 sehingga menghasilkan n(n+1)(2n+1)/3 bukan /2.</p>
  </details>

  <details>
  <summary><h3>B. Latihan penjumlahan suku beban eksponensial dan campuran</h3></summary>
  <p><strong>Catatan:</strong> Soal gabungan penjumlahan geometri tergeser dan polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan suku eksponensial dari polinomial serta memakai batas penjumlahan yang benar (k = 1..n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal berbentuk a_n = a_{n-1} + A*c^n + B*n.</li>
    <li>Soal dengan eksponen tergeser seperti 2^{n-1} atau 3^{n-2}.</li>
    <li>Evaluasi tepat jumlah dimulai dari k = 1.</li>
    <li>Penyederhanaan suku konstanta akhir.</li>
    <li>Pengecekan nilai n = 0 dan n = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini melatih pemisahan linier antara penjumlahan geometri hingga dan penjumlahan polinomial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sum_{k=1}^{n} c^k = c*(c^n - 1)/(c - 1) untuk c != 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = a_{n-1} + 2^n + 2n, a_0 = 1: a_n = 1 + 2*(2^n - 1) + n(n+1) = 2^{n+1} + n^2 + n - 1. Latihan: (1) a_n = a_{n-1} + 4^{n-1} - 1, a_0 = 2; (2) a_n = a_{n-1} + 3^n + 1, a_0 = 0. Kunci: (1) 2 + (4^n - 1)/3 - n; (2) 3*(3^n - 1)/2 + n.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rekursi selisih orde satu dengan koefisien tetap 1.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 5.C. Sumber: Rosen (2019), §2.4 &amp; §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan 2^n dan 2n menjadi satu rumus deret geometri yang tidak valid.</p>
  </details>

  <details>
  <summary><h3>C. Latihan normalisasi pembagi pangkat dan faktor penjumlah</h3></summary>
  <p><strong>Catatan:</strong> Soal rekursi a_n = r*a_{n-1} + g(n) dan a_n = c_n*a_{n-1} + g(n) yang diselesaikan lewat reduksi ke bentuk selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor penjumlah s_n, mengalikan persamaan, menjumlahkan, lalu memulihkan a_n dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian r^n untuk r konstan dan g(n) berbentuk n*r^n atau r^n.</li>
    <li>Penyusunan s_n untuk koefisien rasional seperti n/(n+1) atau (n+2)/n.</li>
    <li>Penyusunan s_n = 1/n! untuk koefisien c_n = n.</li>
    <li>Kewajiban membagi kembali hasil jumlah dengan s_n.</li>
    <li>Pengujian nilai awal n_0 = 0 dan tiga suku berikutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor penjumlah s_n memenuhi s_n*c_n = s_{n-1} sehingga ruas kiri berubah menjadi selisih murni s_n*a_n - s_{n-1}*a_{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_n = (1/s_n) * (s_0*a_0 + sum_{k=1}^{n} s_k*g(k)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = 2a_{n-1} + 2^n, a_0 = 3, bagi 2^n: a_n/2^n = a_{n-1}/2^{n-1} + 1 =&gt; a_n/2^n = n + 3 =&gt; a_n = (n + 3)*2^n. Latihan: (1) a_n = 5a_{n-1} + 5^n, a_0 = 1; (2) a_n = (n/(n+1))*a_{n-1} + 2/(n+1), a_0 = 0. Kunci: (1) (n + 1)*5^n; (2) (n+1)a_n = 2n =&gt; a_n = 2n/(n + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rekursi orde satu berkoefisien tak nol pada domain.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 5.D dan Bab 5.E. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada rumus s_n*a_n dan lupa mengalikan balik dengan 1/s_n untuk mendapatkan a_n.</p>
  </details>

  <details>
  <summary><h3>D. Latihan teleskop pecahan parsial dan rasionalisasi akar</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan soal pembatalan berantai jarak satu maupun dua langkah serta bentuk akar sekawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah pecahan parsial dan merasionalisasi bentuk akar hingga suku tengah saling menghapus dengan bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecahan parsial jarak satu: 1/((k+1)(k+2)) dan 1/((2k-1)(2k+1)).</li>
    <li>Pecahan parsial jarak dua: 1/(k(k+2)).</li>
    <li>Rasionalisasi sekawan: 1/(sqrt(k+1) + sqrt(k)).</li>
    <li>Pemeriksaan sisa suku ujung awal dan akhir.</li>
    <li>Verifikasi numerik pada n = 1, 2, 3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini melatih manipulasi aljabar untuk menuliskan g(k) sebagai selisih h(k) - h(k-1) atau h(k) - h(k+d).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teleskop jarak satu menyisakan 1 suku awal dan 1 suku akhir; jarak dua menyisakan 2 suku awal dan 2 suku akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = a_{n-1} + 1/(n(n+1)), a_0 = 1: a_n = 1 + (1 - 1/(n+1)) = (2n+1)/(n+1). Latihan: (1) a_n = a_{n-1} + 1/((3n-2)(3n+1)), a_0 = 0; (2) a_n = a_{n-1} + 1/(sqrt(n+2) + sqrt(n+1)), a_0 = 0. Kunci: (1) (1/3)*(1 - 1/(3n+1)) = n/(3n+1); (2) sqrt(n+2) - sqrt(2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk jumlah hingga; tidak membahas uji kekonvergenan deret tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 6.B, 6.D, dan 6.E. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.6; Rosen (2019), §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 1/3 saat memecah 1/((3k-2)(3k+1)) menjadi (1/3)*(1/(3k-2) - 1/(3k+1)).</p>
  </details>

  <details>
  <summary><h3>E. Latihan teleskop faktorial dan identitas binomial</h3></summary>
  <p><strong>Catatan:</strong> Soal pembatalan berantai menggunakan k*k!, k/(k+1)!, dan identitas segitiga Pascal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan mengevaluasi jumlah faktorial dan binomial dalam relasi rekursi tanpa menghitung suku demi suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan k*k! = (k+1)! - k!.</li>
    <li>Penulisan k/(k+1)! = 1/k! - 1/(k+1)!.</li>
    <li>Penggunaan identitas tongkat hoki sum_{k=r}^{n} C(k, r) = C(n+1, r+1).</li>
    <li>Uji konsistensi pada n = 1, 2, 3.</li>
    <li>Kaitan dengan penghitungan jalur pada kisi diskrit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini memanfaatkan struktur rekursif internal dari faktorial dan koefisien binomial untuk memicu pembatalan teleskop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sum_{k=1}^{n} k*k! = (n+1)! - 1; sum_{k=r}^{n} C(k, r) = C(n+1, r+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi a_n = a_{n-1} + n/(n+1)! dengan a_0 = 0. Diperoleh a_n = sum_{k=1}^{n} (1/k! - 1/(k+1)!) = 1 - 1/(n+1)!. Latihan: (1) a_n = a_{n-1} + 2*n*n!, a_0 = 2; (2) a_n = a_{n-1} + C(n, 3), a_2 = 0 (n &gt;= 3). Kunci: (1) 2 + 2*((n+1)! - 1) = 2*(n+1)!; (2) C(n+1, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk identitas teleskop dasar faktorial dan binomial.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 6.C. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.6 &amp; §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah batas bawah pada identitas tongkat hoki sehingga melewatkan atau menduplikasi suku C(r, r) = 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita biaya bertingkat</h2></summary>
<p><strong>Catatan:</strong> Menerapkan metode substitusi dan penjumlahan pada konteks nyata: skema tarif bertingkat, penyusutan aset, cicilan bulanan, dan biaya koordinasi tim bertingkat.</p>

  <details>
  <summary><h3>A. Skema tarif pengiriman dan pemeliharaan bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan model biaya yang naik secara linear setiap tambahan satuan kapasitas atau usia pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak parameter rekursi dari deskripsi tarif bertingkat, menyelesaikannya dengan penjumlahan, dan menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan biaya tetap awal C_0 dari kenaikan tarif per tingkat.</li>
    <li>Penulisan biaya kumulatif sebagai rekursi selisih C_n = C_{n-1} + a + b*n.</li>
    <li>Evaluasi total biaya untuk N tingkat dengan metode penjumlahan.</li>
    <li>Perbandingan terhadap skema tarif rata (flat rate).</li>
    <li>Penentuan titik impas (break-even) antar dua skema tarif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya bertingkat linear memenuhi C_n = C_{n-1} + c_0 + d*n untuk n &gt;= 1 dengan biaya awal C_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_n = C_0 + c_0*n + d*n(n+1)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah layanan penyimpanan mengenakan biaya awal 50 ribu dan biaya tambahan tingkat ke-n sebesar 10 + 5n ribu. Maka C_n = 50 + 10n + 5n(n+1)/2. Untuk n = 4 tingkat: C_4 = 50 + 40 + 50 = 140 ribu. Latihan: Tentukan total biaya bila biaya awal 20 dan biaya tingkat ke-n adalah 4n untuk n = 5 tingkat. Kunci: C_5 = 20 + 4*(5*6/2) = 80.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyelesaikan relasi yang sudah teridentifikasi; pedoman umum perancangan model dari teks cerita kompleks menjadi milik Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 5.A-5.B dalam konteks ekonomi praktis. Sumber: Rosen (2019), §8.1; Epp (2020), §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan biaya tingkat terakhir dengan n alih-alih menjumlahkan seluruh tingkat dari 1 sampai n.</p>
  </details>

  <details>
  <summary><h3>B. Biaya berulang dengan bunga atau inflasi tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan model tabungan rutin dan saldo pinjaman memakai substitusi mundur deret geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung saldo akhir tabungan berkala maupun sisa pokok pinjaman setelah n periode menggunakan rumus substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model tabungan rutin: B_n = (1 + i)*B_{n-1} + D.</li>
    <li>Model cicilan pinjaman: B_n = (1 + i)*B_{n-1} - P.</li>
    <li>Identifikasi r = 1 + i dan suku konstan +D atau -P.</li>
    <li>Penyelesaian langsung lewat rumus deret geometri Bab 2.C.</li>
    <li>Menghitung besar cicilan P agar saldo B_N = 0 tepat di akhir periode.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk suku bunga periodik i &gt; 0, saldo diskrit berkembang menurut relasi linear orde satu B_n = (1+i)*B_{n-1} + A dengan A positif untuk setoran dan negatif untuk penarikan/cicilan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>B_n = (1+i)^n * B_0 + A * [((1+i)^n - 1) / i]. Agar B_N = 0 pada pinjaman (A = -P), maka P = B_0 * i*(1+i)^N / ((1+i)^N - 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabungan awal B_0 = 1 juta dengan bunga 10% per tahun dan setoran tahunan D = 500 ribu. Setelah n = 3 tahun: B_3 = (1,1)^3 * 1 + 0,5 * ((1,1)^3 - 1)/0,1 = 1,331 + 0,5*(3,31) = 2,986 juta. Latihan: Tentukan saldo B_2 jika B_0 = 0, bunga 10% per tahun, dan setoran D = 200 ribu per tahun. Kunci: B_2 = 0,2 * ((1,1)^2 - 1)/0,1 = 0,2 * 2,1 = 420 ribu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk suku bunga tetap periodik diskrit; bunga kontinu dan obligasi kompleks berada di Matematika Keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 2.C. Sumber: Rosen (2019), §8.1; Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persentase 10 langsung sebagai i = 10 alih-alih desimal i = 0,10.</p>
  </details>

  <details>
  <summary><h3>C. Penyusutan bertahap dan sisa nilai aset dengan tambahan perawatan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan nilai buku aset yang menyusut dengan rasio tetap r &lt; 1 disertai biaya pemeliharaan atau penambahan modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai aset jangka panjang serta titik kesetimbangan (steady state) saat n membesar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model V_n = r*V_{n-1} + K dengan 0 &lt; r &lt; 1.</li>
    <li>Penyelesaian eksak memakai substitusi mundur.</li>
    <li>Interpretasi suku K/(1 - r) sebagai nilai kesetimbangan saat r^n menuju 0.</li>
    <li>Perbandingan pengaruh nilai awal V_0 pada jangka pendek versus jangka panjang.</li>
    <li>Penerapan pada kapasitas obat dalam darah (dosis berulang).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem peluruhan-dengan-masukan konstan mengikuti V_n = r*V_{n-1} + K dengan 0 &lt; r &lt; 1 dan K &gt;= 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>V_n = r^n*V_0 + K*(1 - r^n)/(1 - r) = K/(1 - r) + (V_0 - K/(1 - r))*r^n. Limit saat n -&gt; tak hingga adalah K/(1 - r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah mesin kehilangan 20% nilainya tiap tahun (r = 0,8) tetapi mendapat peningkatan senilai 10 juta per tahun (K = 10). Bila V_0 = 100 juta, maka V_n = 50 + 50*(0,8)^n. Saat n = 2: 50 + 32 = 82 juta; dalam jangka panjang menuju 50 juta. Latihan: Tentukan batas jangka panjang kadar zat bila 50% tersisa tiap jam dan ditambah dosis 12 mg tiap jam. Kunci: r = 0,5, K = 12 =&gt; limit = 12/(1 - 0,5) = 24 mg.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada laju retensi konstan r; tidak membahas model stokastik acak.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan rasio pecahan Bab 2.C dan sensitivitas nilai awal Bab 10.C. Sumber: Epp (2020), §5.7; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tingkat peluruhan 20% sebagai r = 0,2 padahal faktor retensi yang tersisa adalah r = 1 - 0,2 = 0,8.</p>
  </details>

  <details>
  <summary><h3>D. Biaya koordinasi proyek berstruktur pohon</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pembagian tugas hierarkis satu manajer ke dua tim bawahan sebagai rekursi pembagian dua T(n) = 2T(n/2) + c*n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan dan menghitung total jam koordinasi proyek pada struktur organisasi biner setinggi log_2 n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan n pekerja sebagai ukuran masalah.</li>
    <li>Pembagian menjadi dua sub-tim berukuran n/2.</li>
    <li>Biaya pelaporan atau penggabungan hasil sebesar c*n per tingkat.</li>
    <li>Substitusi langsung menghasilkan c*n*log_2 n + d*n.</li>
    <li>Dampak membandingkan struktur hierarki biner terhadap komunikasi semua-ke-semua n(n-1)/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya koordinasi biner mengikuti T(n) = 2T(n/2) + c*n dengan T(1) = d untuk n = 2^k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T(n) = n*(c*log_2 n + d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan n = 8 anggota, biaya kerja individu d = 1 jam, dan biaya rapat sinkronisasi c = 0,5 jam per orang per lapis: T(8) = 8*(0,5*3 + 1) = 20 jam. Latihan: Bandingkan total jam koordinasi untuk n = 16 anggota jika d = 1, c = 1 memakai model biner versus komunikasi berpasangan C(16, 2) = 120. Kunci: Model biner memberi 16*(4 + 1) = 80 jam (lebih hemat dari 120 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk struktur seimbang biner; kasus organisasi tak seimbang tidak dibahas secara eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari Bab 7.B dan Bab 7.D. Sumber: Cormen et al. (2022), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tinggi pohon biner untuk n = 16 sebagai 8 (n/2) alih-alih 4 (log_2 16).</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi biaya kumulatif perangkat bertingkat dengan diskon</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan metode penjumlahan dengan suku beban bertipe n*r^n untuk menganalisis skema harga campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspresikan dan menyederhanakan total biaya bila jumlah unit bertambah linear sementara biaya per unit terdiskon persentase tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model suku ke-k: k unit dengan faktor diskon r^{k-1}.</li>
    <li>Evaluasi sum_{k=1}^{n} k*r^{k-1} dengan teknik pengali (1 - r).</li>
    <li>Verifikasi hasil untuk n = 1, 2, 3.</li>
    <li>Penggunaan faktor penjumlah bila dirumuskan sebagai rekursi.</li>
    <li>Interpretasi batas biaya total bila r &lt; 1 dan n sangat besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah aritmetika-geometri berhingga didefinisikan oleh S = sum_{k=1}^{n} k*r^{k-1} untuk r != 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S = [1 - (n+1)r^n + n*r^{n+1}] / (1 - r)^2 untuk r != 1; untuk |r| &lt; 1 dan n -&gt; tak hingga, S -&gt; 1/(1 - r)^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk r = 1/2 dan n = 3: S = 1 + 2(1/2) + 3(1/4) = 2,75. Rumus: [1 - 4(1/8) + 3(1/16)] / (1/4) = (11/16)*4 = 2,75. Latihan: Gunakan trik pengurangan S - r*S untuk membuktikan nilai S saat r = 1/2 dan n = 4. Kunci: S = 1 + 1 + 3/4 + 4/8 = 3,25; cek rumus: [1 - 5/16 + 4/32]/(1/4) = (26/32)*4 = 3,25.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pangkat k^1 dikali geometri; deret pangkat tinggi k^m*r^k berada di lingkup fungsi pembangkit (Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seri soal cerita Bab 14 dan memperkuat Bab 2.D serta Bab 5.C. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.3 &amp; §2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan eksponen suku terakhir saat mengalikan S dengan r pada pembuktian S - r*S.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Membandingkan dua metode</h2></summary>
<p><strong>Catatan:</strong> Membandingkan secara sistematis antara substitusi berulang, normalisasi/penjumlahan, teleskop, dan tabel berdasarkan jumlah langkah, kejelasan pola, serta kerawanan galat.</p>

  <details>
  <summary><h3>A. Substitusi berulang versus pembagian faktor penjumlah</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal yang sama persis dengan dua metode lalu membandingkan panjang langkah dan kejelasan aljabarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan substitusi mundur lebih cepat dan kapan faktor penjumlah lebih ringkas untuk rekursi orde satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk g(n) konstan, substitusi mundur dan faktor penjumlah hampir sama singkatnya.</li>
    <li>Untuk g(n) = n*r^n, faktor penjumlah 1/r^n langsung menghancurkan faktor eksponensial sehingga jauh lebih ringkas.</li>
    <li>Untuk koefisien berubah c_n = n/(n+1), faktor penjumlah menghindari ekspansi bertumpuk.</li>
    <li>Keunggulan substitusi mundur dalam memberi intuisi visual bagi pemula.</li>
    <li>Strategi verifikasi silang: selesaikan dengan satu metode, cek dengan metode kedua.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan efisiensi metode mengukur (1) jumlah baris aljabar yang diperlukan, (2) kerumitan manipulasi indeks sigma, dan (3) peluang munculnya galat distribusi atau off-by-one.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: bila g(n) berbagi faktor eksponensial r^n (atau faktorial dengan c_n), pilih faktor penjumlah s_n; bila g(n) konstan, pilih substitusi mundur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 3a_{n-1} + 2*3^n (a_0 = 1), pembagi 3^n langsung memberi b_n = b_{n-1} + 2 =&gt; b_n = 2n + 1 =&gt; a_n = (2n + 1)*3^n dalam 3 baris. Substitusi mundur memerlukan penulisan jumlah sum_{j=0}^{n-1} 3^j*2*3^{n-j} dulu. Latihan: Selesaikan a_n = 2a_{n-1} + 3 (a_0 = 1) dengan kedua metode dan cocokkan hasilnya. Kunci: Keduanya menghasilkan a_n = 4*2^n - 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan teknik dalam lingkup buku ini; perbandingan dengan akar karakteristik (Buku 14) dan fungsi pembangkit (Buku 16) hanya disinggung sebagai catatan arah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 2 dan Bab 5 menjadi keterampilan memilih taktik. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai metode yang sama untuk semua soal karena kebiasaan, meski bentuk persamaan sebenarnya langsung terbuka oleh metode lain.</p>
  </details>

  <details>
  <summary><h3>B. Penjumlahan langsung versus teleskop aljabar</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penggunaan identitas S_m terhadap derivasi langsung memakai dekomposisi teleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan sebuah jumlahan harus dipecah dengan teleskop daripada dicari rumus S_m-nya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk suku polinomial k, k^2, k^3: identitas baku S_m tercepat.</li>
    <li>Untuk pecahan rasional 1/(k(k+1)) atau akar: teleskop adalah satu-satunya jalan elementer.</li>
    <li>Untuk k*k! dan C(k, r): teleskop menghasilkan bentuk satu suku tanpa sigma.</li>
    <li>Kombinasi keduanya saat g(k) berbentuk polinomial + pecahan rasional.</li>
    <li>Pemeriksaan ujung awal dan ujung akhir sebagai jaminan akurasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi metode memisahkan suku beban g(k) = g_pol(k) + g_tel(k) agar masing-masing ditangani oleh alat paling ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_n = a_0 + sum g_pol(k) [rumus S_m] + sum g_tel(k) [teleskop].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = a_{n-1} + 2n + 1/(n(n+1)) dengan a_0 = 0, pecah menjadi S_1(n) dan teleskop: a_n = n(n+1) + (1 - 1/(n+1)) = n(n+1) + n/(n+1). Latihan: Tentukan cara tercepat untuk a_n = a_{n-1} + n^2 + n*n! dengan a_0 = 0. Kunci: Gunakan S_2(n) untuk n^2 dan teleskop (k+1)!-k! untuk n*n!: a_n = n(n+1)(2n+1)/6 + (n+1)! - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integral aproksimasi Euler-Maclaurin.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 5 dan Bab 6. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.5-2.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjumlahkan 1/(k(k+1)) dengan memecah pembilang/penyebut secara tidak sah seperti 1/sum k(k+1).</p>
  </details>

  <details>
  <summary><h3>C. Substitusi mundur versus substitusi maju dalam menemukan pola</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemudahan membaca indeks dan parameter pada ekspansi dari n ke bawah dibanding dari 0 ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arah ekspansi (mundur vs maju) yang paling memudahkan identifikasi pola berdasarkan bentuk g(n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi mundur unggul pada rekursi pembagian indeks T(n) = aT(n/2) + f(n).</li>
    <li>Substitusi maju unggul saat g(n) sederhana dan nilai awal a_0 = 0 menyederhanakan ekspresi.</li>
    <li>Substitusi mundur langsung menampakkan parameter k secara eksplisit.</li>
    <li>Substitusi maju meminimalkan pecahan bertingkat saat nilai awal diberikan eksplisit.</li>
    <li>Penggunaan keduanya bersama sebagai kontrol silang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah ekspansi mundur dimulai dari n dan berhenti di n_0; arah ekspansi maju dimulai dari n_0 dan bergerak naik ke n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mundur: a_n -&gt; a_{n-1} -&gt; ... -&gt; a_{n_0}. Maju: a_{n_0} -&gt; a_{n_0+1} -&gt; ... -&gt; a_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk T(n) = 2T(n/2) + n dengan T(1) = 1, substitusi mundur dari T(n) jauh lebih jernih karena langsung menyamakan lapis biaya menjadi n + n + ... + n. Latihan: Untuk a_n = a_{n-1} + 2n - 1 dengan a_0 = 0, bandingkan hasil maju (n=1,2,3) terhadap mundur. Kunci: Maju memberi 1, 1+3=4, 1+3+5=9 (langsung terbaca n^2); mundur memberi sum_{j=1}^{n}(2j-1) = n^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rekursi satu suku pendahulu atau pembagian simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 2.A dan Bab 2.B. Sumber: Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi maju numerik pada rekursi pembagian dua dengan nilai n besar.</p>
  </details>

  <details>
  <summary><h3>D. Aljabar langsung versus pohon rekursi untuk pembagian indeks</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kejelasan diagram pohon rekursi terhadap ekspansi substitusi teks satu baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan pohon rekursi untuk memandu penulisan jumlah sigma lalu menutupnya secara aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon rekursi mencegah galat lupa mengalikan jumlah simpul a^j.</li>
    <li>Aljabar langsung lebih ringkas untuk kasus biner sederhana tanpa percabangan.</li>
    <li>Pohon rekursi unggul untuk mendeteksi ketidakseimbangan kedalaman cabang.</li>
    <li>Aljabar langsung wajib digunakan untuk menulis bukti induksi akhir.</li>
    <li>Kombinasi efektif: gambar pohon 3 lapis -&gt; tulis sigma -&gt; buktikan induksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur hibrida menggabungkan visualisasi pohon rekursi (eksplorasi biaya lapis) dan substitusi aljabar (bukti formal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T(n) = sum_{j=0}^{k-1} (a^j * f(n/b^j)) + a^k * T(1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T(n) = 3T(n/4) + c*n^2, pohon rekursi segera menunjukkan biaya lapis ke-j adalah (3/16)^j * c*n^2 sehingga jelas didominasi oleh akar. Latihan: Gambarkan secara mental 3 lapis pertama pohon untuk T(n) = 2T(n/3) + n dan tulis rasio biaya antar lapis. Kunci: Lapis 0: n; lapis 1: (2/3)n; lapis 2: (4/9)n; rasio = 2/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rekursi pembagian tetap; cabang tidak seragam seperti T(n/3) + T(2n/3) + n dianalisis dengan kedalaman maksimum dan minimum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 7.A dan Bab 7.D. Sumber: Cormen et al. (2022), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menggambar pohon tanpa menjumlahkan dan menguji kembali rumus tertutupnya.</p>
  </details>

  <details>
  <summary><h3>E. Matriks keputusan ringkas dan batas cakupan buku</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh pohon keputusan buku ini serta menunjukkan kapan pembaca perlu beralih ke Buku 14, 15, atau 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode terbaik dalam 10 detik dan mengenali soal yang lebih tepat dibawa ke metode akar karakteristik atau fungsi pembangkit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde satu, koefisien 1 -&gt; Metode penjumlahan / teleskop (Bab 5–6).</li>
    <li>Orde satu, koefisien konstan r -&gt; Substitusi mundur atau pembagi r^n (Bab 2 &amp; 5.D).</li>
    <li>Orde satu, koefisien berubah c_n -&gt; Faktor penjumlah s_n (Bab 5.E).</li>
    <li>Pembagian indeks T(n) = aT(n/b) + f(n) -&gt; Substitusi n = b^k &amp; pohon (Bab 7).</li>
    <li>Kapan beralih: linear homogen orde &gt;= 2 -&gt; Buku 14; non-homogen orde &gt;= 2 -&gt; Buku 15; kombinatorika deret kuasa -&gt; Buku 16.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan metode mengklasifikasikan persamaan rekursi berdasarkan orde, koefisien, dan bentuk indeks pendahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek urutan: (1) Orde &gt; 1 koefisien tetap -&gt; rujuk Buku 14/15; (2) Pembagian indeks -&gt; Bab 7; (3) Koefisien 1 -&gt; Bab 5/6; (4) Koefisien r atau c_n -&gt; Bab 2/5.D/5.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = 5a_{n-1} - 6a_{n-2}, matriks langsung mengarahkan ke metode akar karakteristik di Buku 14 karena orde dua berkoefisien tetap. Latihan: Tentukan metode paling tepat untuk: (1) a_n = a_{n-1} + 1/(n(n+1)); (2) a_n = 2a_{n-1} + n*2^n; (3) T(n) = 2T(n/2) + n. Kunci: (1) Teleskop (Bab 6.B); (2) Pembagi 2^n (Bab 5.D); (3) Substitusi n=2^k / pohon (Bab 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi panduan navigasi akhir buku menuju buku-buku lanjutan di rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali Bab 1.D sekaligus membuka jembatan ke Buku 14, 15, dan 16. Sumber: Rosen (2019), §8.1-8.4; Graham, Knuth, &amp; Patashnik (1994), Ch. 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang waktu melakukan ekspansi manual panjang pada rekursi homogen orde dua berkoefisien tetap padahal akar karakteristik jauh lebih efisien.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir laju pertumbuhan solusi</h2></summary>
<p><strong>Catatan:</strong> Membahas cara membaca kecepatan tumbuh solusi bentuk tertutup (logaritmik, linear, n log n, kuadrat, eksponensial, faktorial) tanpa memerlukan analisis asimtotik formal yang berat.</p>

  <details>
  <summary><h3>A. Hierarki dasar laju pertumbuhan fungsi diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan enam kelas pertumbuhan yang muncul dari rekursi buku ini ke dalam satu tangga perbandingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan laju pertumbuhan log n, n, n log n, n^2, 2^n, dan n! untuk nilai n besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan konstan (c) dan logaritmik (log_2 n) yang sangat lambat.</li>
    <li>Pertumbuhan linear (n) dan linear-logaritmik (n log_2 n).</li>
    <li>Pertumbuhan polinomial (n^2, n^3) dari penjumlahan suku beban polinomial.</li>
    <li>Pertumbuhan eksponensial (2^n, 3^n) dari rekursi pengali tetap r &gt; 1.</li>
    <li>Pertumbuhan faktorial (n!) dan pangkat ganda (a^{2^n}) yang meledak sangat cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f tumbuh lebih cepat secara asimtotik dari g apabila rasio f(n) / g(n) membesar tanpa batas ketika n menuju tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan tumbuh naik: 1 &lt;&lt; log_2 n &lt;&lt; sqrt(n) &lt;&lt; n &lt;&lt; n*log_2 n &lt;&lt; n^2 &lt;&lt; n^3 &lt;&lt; 2^n &lt;&lt; 3^n &lt;&lt; n! &lt;&lt; 2^{2^n}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 16: log_2 n = 4, n = 16, n*log_2 n = 64, n^2 = 256, 2^n = 65.536. Latihan: Urutkan dari paling lambat ke paling cepat untuk n besar: T_1 = n^3, T_2 = 100*n*log_2 n, T_3 = (1,5)^n, T_4 = 1000*log_2 n. Kunci: T_4, T_2, T_1, T_3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan bersifat intuitif dan perbandingan rasio konkret; pembuktian formal notasi O, Omega, Theta dibahas lebih mendalam pada mata kuliah Analisis Algoritma.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan hasil eksak Bab 2, 5, dan 7 ke makna praktisnya. Sumber: Cormen et al. (2022), §3.1-3.3; Rosen (2019), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 1000*n selalu lebih besar dari n^2 karena tidak membandingkan melewati titik potong n = 1000.</p>
  </details>

  <details>
  <summary><h3>B. Membaca suku dominan pada solusi berbentuk jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengabaikan konstanta pengali kecil dan suku berorde rendah saat menaksir besarnya a_n untuk n besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak suku dominan dari rumus tertutup seperti 3*2^n - n^2 - 5 dan menilai kesalahan relatif bila suku kecil diabaikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi suku terbesar dalam urutan hierarki Bab 16.A.</li>
    <li>Pengamatan persentase kontribusi suku kecil pada n = 10 dan n = 20.</li>
    <li>Peran suku dominan saat membandingkan dua solusi berbeda.</li>
    <li>Peringatan: untuk n kecil, suku konstanta besar tetap relevan.</li>
    <li>Pemisahan antara nilai eksak dan taksiran kasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ekspresi a_n = u_1(n) + u_2(n) + ... + u_m(n), suku u_1(n) disebut suku dominan apabila u_j(n)/u_1(n) -&gt; 0 ketika n -&gt; tak hingga untuk semua j &gt;= 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran kasar: a_n ≈ u_1(n) untuk n cukup besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 2*3^n - 5n - 1, untuk n = 10 suku utama 2*3^{10} = 118.098, sedangkan suku sisa -51 hanya 0,04% dari nilai total. Latihan: Tentukan suku dominan dari: (1) a_n = n^2 + 100n + 5; (2) a_n = 2n*log_2 n + 10n; (3) a_n = 2^n + n^{10}. Kunci: (1) n^2; (2) 2n*log_2 n; (3) 2^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk analisis tren kualitatif dan numerik sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan pemisahan residu di Bab 8.D. Sumber: Cormen et al. (2022), §3.1; Lehman, Leighton, &amp; Meyer (2015), Ch. 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang suku n pada ekspresi n*(log_2 n + 1) dan mengira suku utamanya hanya log_2 n.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir pertumbuhan langsung dari bentuk rekursi tanpa rumus eksak</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pengamatan rasio lapis dan koefisien pengali untuk menebak apakah rekursi tumbuh linear, kuadrat, atau eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan kelas laju pertumbuhan sebuah relasi rekursi hanya dalam satu pandangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>a_n = a_{n-1} + c -&gt; linear; a_n = a_{n-1} + c*n^d -&gt; polinomial derajat d+1.</li>
    <li>a_n = r*a_{n-1} + c (r &gt; 1) -&gt; eksponensial r^n.</li>
    <li>a_n = r*a_{n-1} + c (0 &lt; r &lt; 1) -&gt; mendekati konstanta K/(1 - r).</li>
    <li>T(n) = aT(n/b) + c*n^d ditentukan oleh perbandingan a versus b^d.</li>
    <li>Berguna untuk membangun tebakan awal pada metode tebak-dan-induksi (Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi pertumbuhan adalah penaksiran cepat orde tumbuh solusi langsung dari struktur koefisien dan suku beban relasi rekursi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan cepat T(n) = aT(n/b) + n^d: (1) a &lt; b^d -&gt; tumbuh seperti n^d; (2) a = b^d -&gt; tumbuh seperti n^d * log_b n; (3) a &gt; b^d -&gt; tumbuh seperti n^{log_b a}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk T(n) = 4T(n/2) + n, karena a = 4 &gt; b^1 = 2, solusi tumbuh seperti n^{log_2 4} = n^2. Latihan: Taksir laju pertumbuhan untuk: (1) a_n = a_{n-1} + 3n^2; (2) T(n) = 2T(n/2) + n^2; (3) T(n) = 2T(n/2) + n. Kunci: (1) kubik (n^3); (2) kuadrat (n^2); (3) n*log_2 n.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran cepat berlaku untuk fungsi polinomial dan monomial reguler; pengecekan detail tetap lewat Bab 7 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan aturan rasio lapis Bab 7.B dan persiapan studi Kasus Bab 18. Sumber: Cormen et al. (2022), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan a = b^d dengan a &gt; b^d sehingga kehilangan faktor logaritma pada kasus seimbang.</p>
  </details>

  <details>
  <summary><h3>D. Dampak menggandakan ukuran masukan (n -&gt; 2n)</h3></summary>
  <p><strong>Catatan:</strong> Uji praktis yang paling mudah dipahami untuk membaca perbedaan laju log, linear, kuadrat, dan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perubahan nilai solusi ketika n digandakan dari n menjadi 2n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Logaritmik: f(2n) = f(n) + 1 (bertambah satu langkah konstan).</li>
    <li>Linear: f(2n) = 2*f(n) (berlipat dua).</li>
    <li>Kuadrat: f(2n) = 4*f(n) (berlipat empat).</li>
    <li>Kubik: f(2n) = 8*f(n) (berlipat delapan).</li>
    <li>Eksponensial 2^n: f(2n) = [f(n)]^2 (dikuadratkan!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor penggandaan masukan untuk fungsi dominan f(n) adalah rasio atau selisih antara f(2n) dan f(n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>log_2(2n) = log_2 n + 1; (2n)^d = 2^d * n^d; 2^{2n} = (2^n)^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika biaya kuadrat saat n = 100 adalah 5 detik, saat n = 200 biayanya menjadi sekitar 4 * 5 = 20 detik. Jika biaya log_2 n adalah 7 langkah, saat n = 200 hanya menjadi 8 langkah. Latihan: Bila algoritma membutuhkan 10 milidetik untuk n = 1000, perkirakan waktunya untuk n = 2000 pada laju tumbuh (1) linear, (2) kubik. Kunci: (1) 20 ms; (2) 80 ms.</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran berlaku pada suku dominan ketika suku konstanta atau berorde rendah kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani konsep matematika ke interpretasi rekayasa di Bab 14 dan Bab 18. Sumber: Rosen (2019), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira laju eksponensial 2^n juga sekadar berlipat dua saat n digandakan (padahal yang berlipat dua adalah saat n bertambah 1, bukan digandakan!).</p>
  </details>

  <details>
  <summary><h3>E. Titik potong dan perbandingan dua solusi berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menentukan mulai nilai n berapa solusi dengan laju tumbuh lebih rendah akhirnya mengalahkan solusi yang awalnya lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung atau mengestimasi titik potong n* antara dua solusi rekursi (misal n^2 vs 10n atau 2^n vs n^3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa algoritma linear 20n bisa kalah dari kuadrat n^2 saat n &lt; 20.</li>
    <li>Penyelesaian persamaan f(n) = g(n) secara aljabar atau tabel uji.</li>
    <li>Pencarian bilangan bulat terkecil n* ketika f(n) &lt; g(n) mulai konsisten.</li>
    <li>Penerapan pada pemilihan skema tarif atau algoritma sesuai ukuran masalah.</li>
    <li>Catatan bahwa titik potong dua kurva dapat terjadi lebih dari sekali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong (crossover point) antara dua barisan (f(n)) dan (g(n)) adalah bilangan bulat n* terkecil sehingga untuk semua n &gt;= n*, salah satu barisan selalu lebih kecil secara ketat dari yang lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan f(n) &lt;= g(n) dengan substitusi bertahap pada n bulat atau persamaan akar kuadrat/logaritma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan f(n) = 2^n dan g(n) = n^3: pada n = 9, 2^9 = 512 &lt; 729 = 9^3; pada n = 10, 2^{10} = 1024 &gt; 1000 = 10^3. Jadi mulai n* = 10, 2^n selalu melampaui n^3. Latihan: Tentukan n* terkecil sehingga 2^n &gt; n^2 untuk n &gt;= 1. Kunci: Cek n=1 (2&gt;1), n=2 (4=4), n=3 (8&lt;9), n=4 (16=16), n=5 (32&gt;25). Maka mulai n* = 5, 2^n &gt; n^2 selalu berlaku.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk perbandingan fungsi eksplisit dasar hasil penyelesaian rekursi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum beralih ke gabungan substitusi dan tabel di Bab 17. Sumber: Cormen et al. (2022), §1.2; Rosen (2019), §3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada n = 1 saat 2^1 &gt; 1^2 tanpa menyadari bahwa kurva masih bersilangan kembali di n = 2, 3, dan 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan substitusi dan tabel</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan alur kerja hibrida: eksplorasi tabel untuk mengendus pola, substitusi untuk melihat struktur umum, lalu induksi untuk mengunci bukti.</p>

  <details>
  <summary><h3>A. Alur kerja lima tahap: hitung, tabelkan, duga, sederhanakan, buktikan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan SOP kerja lima langkah ketika berhadapan dengan relasi rekursi baru yang bentuknya belum dikenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan alur kerja hibrida terstruktur pada soal rekursi tidak baku dari awal sampai bukti akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: hitung 6 suku pertama secara numerik dan simbolik.</li>
    <li>Tahap 2: susun tabel selisih, rasio, atau residu.</li>
    <li>Tahap 3: rumuskan kandidat bentuk tertutup f(n).</li>
    <li>Tahap 4: cocokkan dengan satu sampai dua langkah substitusi mundur.</li>
    <li>Tahap 5: sahkan dengan bukti induksi dan audit tiga titik awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja hibrida adalah strategi pemecahan masalah yang menggabungkan pengamatan data (tabel) dan penalaran struktur (substitusi + induksi) secara berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siklus: Data (n=0..5) -&gt; Tabel pola -&gt; Dugaan f(n) -&gt; Uji substitusi -&gt; Bukti induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada a_n = 2a_{n-1} + 2n - 1, a_0 = 1: tabel memberi 1, 3, 9, 23, 53, 115. Residu terhadap 4*2^n tidak rapi, namun periksa selisih: Delta = 2, 6, 14, 30, 62; Delta_2 = 4, 8, 16, 32 (= 2^{n+2}!). Maka Delta = 2^{n+2} - 2, sehingga a_n = 4*2^n - 2n - 3. Uji n=0: 4-0-3=1, n=1: 8-2-3=3, n=2: 16-4-3=9, n=3: 32-6-3=23. Bukti induksi: 2(4*2^{k-1}-2(k-1)-3)+2k-1 = 4*2^k - 2k - 3. Latihan: Gunakan alur 5 tahap untuk a_n = a_{n-1} + 2n + 3, a_0 = 0. Kunci: Tabel 0, 5, 12, 21, 32 =&gt; Delta_1 = 5, 7, 9, 11 =&gt; Delta_2 = 2 (konstan) =&gt; a_n = n^2 + 4n.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rekursi satu variabel berstruktur jelas; masalah multi-suku berorde tinggi lebih baik dialihkan ke Buku 14/15.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 2, 8, 9, dan 10 menjadi satu disiplin kerja. Sumber: Epp (2020), §5.7; Graham, Knuth, &amp; Patashnik (1994), Ch. 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan tahap 5 (bukti induksi) karena merasa tabel sudah sangat meyakinkan.</p>
  </details>

  <details>
  <summary><h3>B. Menemukan rumus Josephus sederhana lewat tabel dan substitusi</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji masalah klasik Josephus (setiap orang kedua tersingkir) sebagai demonstrasi puncak kekuatan tabel + substitusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi dan membuktikan rumus tertutup Josephus J(n) = 2*l + 1 untuk n = 2^m + l menggunakan tabel nilai dan substitusi biner.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel J(n) untuk n = 1 sampai 16.</li>
    <li>Pengamatan pola: J(n) selalu ganjil dan reset ke 1 tepat di pangkat dua n = 2^m.</li>
    <li>Penulisan rekursi paritas: J(2k) = 2J(k) - 1 dan J(2k+1) = 2J(k) + 1.</li>
    <li>Rumus dugaan: tulis n = 2^m + l (0 &lt;= l &lt; 2^m), maka J(n) = 2l + 1.</li>
    <li>Pembuktian dengan induksi kuat memisahkan kasus genap dan ganjil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Josephus J(n) menyatakan nomor posisi terakhir yang bertahan dari n orang melingkar ketika setiap orang kedua tersingkir berurutan (J(1) = 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>J(2k) = 2J(k) - 1; J(2k+1) = 2J(k) + 1; solusi tertutup: J(2^m + l) = 2l + 1 untuk m &gt;= 0 dan 0 &lt;= l &lt; 2^m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 13 = 2^3 + 5 (m = 3, l = 5), J(13) = 2(5) + 1 = 11. Cek dari J(13) = 2J(6)+1 = 2(2J(3)-1)+1 = 4J(3)-1 = 4(2J(1)+1)-1 = 4(3)-1 = 11. Latihan: Hitung J(20) dan J(31). Kunci: 20 = 16 + 4 =&gt; J(20) = 2(4)+1 = 9; 31 = 16 + 15 =&gt; J(31) = 2(15)+1 = 31.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada langkah eliminasi k = 2; variasi Josephus umum k &gt;= 3 tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan gabungan Bab 7 (pembagian dua), Bab 8 (tabel), dan Bab 9 (induksi). Sumber: Graham, Knuth, &amp; Patashnik (1994), §1.3, hlm. 8-12.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menetapkan m sehingga l &gt;= 2^m (misal menulis 13 = 4 + 9 alih-alih 8 + 5).</p>
  </details>

  <details>
  <summary><h3>C. Membaca suku pengali dan pergeseran saat tabel tampak acak</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan cara memakai selisih bertingkat untuk menyingkap pola eksponensial yang bercampur polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak basis eksponensial r dari barisan campuran A*r^n + p(n) menggunakan tabel selisih bertingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri unik: jika a_n = A*r^n + p(n) berderajat d, maka Delta^{d+1} a_n menjadi murni eksponensial.</li>
    <li>Penghapusan komponen polinomial dengan mengambil selisih berulang.</li>
    <li>Penemuan basis r dari rasio baris selisih yang telah bersih.</li>
    <li>Menghitung sisa residu a_n - A*r^n untuk menemukan p(n).</li>
    <li>Verifikasi akhir memakai persamaan rekursi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator selisih tingkat (d+1) memusnahkan seluruh polinomial berderajat &lt;= d sambil mempertahankan suku eksponensial A*r^n dengan faktor pengali (r - 1)^{d+1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika a_n = A*r^n + c_1*n + c_0, maka Delta^2 a_n = A*(r-1)^2 * r^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada barisan dari a_n = 2a_{n-1} - n + 1 (a_0 = 3), enam suku awalnya adalah 3, 6, 11, 20, 37, 70. Selisih pertama Delta_1 = 3, 5, 9, 17, 33; selisih kedua Delta_2 = 2, 4, 8, 16 (rasio tepat r = 2). Karena Delta_2(0) = A*(2-1)^2 = 2, diperoleh A = 2. Residu a_n - 2*2^n = 1, 2, 3, 4, 5, 6 = n + 1, sehingga a_n = 2^{n+1} + n + 1. Latihan: Jika barisan memenuhi Delta_2 = 1, 3, 9, 27, tentukan nilai r dan koefisien A untuk suku A*r^n. Kunci: r = 3, A*(3-1)^2 = 1 memberi 4A = 1, sehingga A = 1/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk eksponensial tunggal plus polinomial berderajat rendah (d &lt;= 2).</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan langsung dari Bab 8.A dan Bab 8.B. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.6; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung Delta_2 saat r = 2 sehingga keliru mengira hanya Delta_1 yang bisa dipakai untuk mencari rasio.</p>
  </details>

  <details>
  <summary><h3>D. Rekursi terpotong dan perubahan aturan di ambang n*</h3></summary>
  <p><strong>Catatan:</strong> Menangani rekursi yang memakai dua aturan berbeda sebelum dan sesudah ambang batas tertentu n*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah domain menjadi dua segmen (tabel untuk n &lt;= n* dan substitusi bergeser untuk n &gt; n*).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan tabel langsung untuk menghitung nilai hingga ambang a_{n*}.</li>
    <li>Gunakan a_{n*} sebagai kondisi awal baru bagi segmen kedua.</li>
    <li>Terapkan pergeseran indeks Bab 4.E pada domain n &gt; n*.</li>
    <li>Gabungkan solusi sebagai fungsi bercabang (piecewise).</li>
    <li>Periksa kontinuitas nilai tepat di batas n = n*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi bersegmen memiliki aturan a_n = G_1(a_{n-1}, n) untuk n &lt;= n* dan a_n = G_2(a_{n-1}, n) untuk n &gt; n*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan segmen 1 sampai memperoleh a_{n*}; kemudian selesaikan segmen 2 dengan kondisi awal baru a_{n*}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan a_0 = 1, untuk 1 &lt;= n &lt;= 3 berlaku a_n = a_{n-1} + 2, lalu untuk n &gt;= 4 berlaku a_n = 2a_{n-1}. Tabel segmen 1: a_1=3, a_2=5, a_3=7. Segmen 2: mulai a_3 = 7, maka a_n = 7*2^{n-3} untuk n &gt;= 3. Cek n = 3: 7*1 = 7; n = 4: 7*2 = 14. Latihan: Tentukan a_n bila a_0 = 2, a_n = 2a_{n-1} untuk n &lt;= 2, dan a_n = a_{n-1} + 5 untuk n &gt;= 3. Kunci: Segmen 1 memberi a_1 = 4, a_2 = 8; segmen 2 memberi a_n = 8 + 5(n - 2) = 5n - 2 untuk n &gt;= 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk dua segmen dengan satu titik pindah n* yang tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan gabungan Bab 4.E, Bab 8, dan Bab 10.B. Sumber: Epp (2020), §5.6-5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan nilai awal segmen 2 memakai a_0 = 1 alih-alih nilai jembatan a_{n*}.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun lembar kerja evaluasi mandiri untuk soal tak dikenal</h3></summary>
  <p><strong>Catatan:</strong> Memberikan format catatan kerja ringkas satu halaman agar penyelesaian tetap rapi dan mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengorganisasi pemecahan soal rekursi tak dikenal ke dalam lima kotak terpisah: spesifikasi, eksplorasi, metode, bukti, dan audit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kotak 1: tulis ulang relasi, nilai awal, dan domain secara persis.</li>
    <li>Kotak 2: hitung tabel 5–6 suku pertama tanpa menyederhanakan simbol.</li>
    <li>Kotak 3: catat pemilihan metode dan penurunan rumus kandidat.</li>
    <li>Kotak 4: tulis bukti induksi formal 4 baris.</li>
    <li>Kotak 5: lakukan uji silang 3 nilai awal dan 1 substitusi umum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar kerja evaluasi mandiri adalah templat terstruktur untuk mencegah galat proses saat menangani rekursi baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format: [Relasi &amp; Domain] -&gt; [Tabel] -&gt; [Metode &amp; Penurunan] -&gt; [Induksi] -&gt; [Audit].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terapkan templat pada a_n = 2a_{n-1} + 3, a_1 = 2: Kotak 1 (n&gt;=2, a_1=2); Kotak 2 (2, 7, 17, 37); Kotak 3 (substitusi k=n-1 -&gt; 2^{n-1}(2) + 3(2^{n-1}-1) = 5*2^{n-1} - 3); Kotak 4 (induksi); Kotak 5 (uji n=1: 5-3=2, n=2: 10-3=7, n=3: 20-3=17). Latihan: Terapkan format 5 kotak untuk menyelesaikan a_n = a_{n-1} + 2n, a_1 = 3. Kunci: a_n = 3 + sum_{k=2}^{n} 2k = 3 + n(n+1) - 2 = n^2 + n + 1 (cek: a_1=3, a_2=7, a_3=13).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat bantu disiplin kerja untuk seluruh materi buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi studi kasus utuh di Bab 18. Sumber: Epp (2020), §5.7; Rosen (2019), §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan coretan eksplorasi dengan langkah pembuktian akhir sehingga alur logika sulit diikuti ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembelahan bakteri</h2></summary>
<p><strong>Catatan:</strong> Bab penutup berjumlah enam subbab yang menerapkan seluruh perangkat substitusi, penjumlahan, tabel, dan taksiran laju pertumbuhan pada dinamika populasi pembelahan bakteri dari model ideal hingga model terbatas.</p>

  <details>
  <summary><h3>A. Model pembelahan ideal: substitusi eksponensial murni</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pertumbuhan bakteri yang membelah menjadi dua setiap siklus waktu tetap tanpa hambatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan model P_n = 2P_{n-1} dengan populasi awal P_0 serta membandingkan pengaruh perubahan P_0 terhadap waktu pencapaian ambang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan siklus waktu diskrit n sebagai banyaknya generasi.</li>
    <li>Penyelesaian substitusi mundur menghasilkan P_n = P_0 * 2^n.</li>
    <li>Perhitungan waktu t untuk mencapai ambang populasi M: n = ceil(log_2(M / P_0)).</li>
    <li>Evaluasi angka konkret pada n = 10, 20, dan 30 generasi.</li>
    <li>Catatan bahwa ukuran P_0 hanya menggeser waktu secara logaritmik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pembelahan biner ideal, setiap bakteri membelah tepat menjadi dua setiap satu generasi: P_n = 2P_{n-1} untuk n &gt;= 1 dengan P_0 &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_n = P_0 * 2^n. Untuk mencapai P_n &gt;= M diperlukan n &gt;= ceil(log_2(M / P_0)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika P_0 = 100 bakteri membelah setiap 20 menit, setelah 2 jam (n = 6 generasi) diperoleh P_6 = 100 * 2^6 = 6.400 bakteri. Untuk mencapai 100.000 bakteri dibutuhkan n = ceil(log_2 1000) = 10 generasi (200 menit). Latihan: Tentukan berapa generasi yang dibutuhkan agar P_0 = 50 tumbuh menjadi sedikitnya 51.200 bakteri. Kunci: 51.200/50 = 1.024 = 2^{10}, tepat n = 10 generasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis model diskrit ideal yang diberikan; pemodelan biologis kontinu dN/dt = kN berada di Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.A dan Bab 10.C. Sumber: Rosen (2019), §8.1; Epp (2020), §5.6-5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung banyak generasi dalam 2 jam (menulis n = 2 bukan 6 ketika satu generasi berdurasi 20 menit).</p>
  </details>

  <details>
  <summary><h3>B. Model pembelahan disertai pemanenan atau kematian tetap</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan pengurangan konstan -K di setiap siklus untuk memodelkan pengambilan sampel atau pemberian antibiotik dosis tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan P_n = 2P_{n-1} - K dan menentukan ambang kritis P_0 agar populasi tumbuh, tetap stabil, atau punah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian substitusi: P_n = 2^n * (P_0 - K) + K.</li>
    <li>Tiga rezim populasi: P_0 &gt; K (tumbuh eksponensial), P_0 = K (stabil), P_0 &lt; K (menyusut menuju punah).</li>
    <li>Perhitungan tepat generasi kepunahan ketika P_0 &lt; K.</li>
    <li>Validasi bahwa model hanya bermakna biologis selama P_n &gt;= 0.</li>
    <li>Penerapan prinsip sensitivitas nilai awal dari Bab 10.C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pembelahan dengan pemanenan tetap mengikuti P_n = 2P_{n-1} - K (K &gt; 0) untuk n &gt;= 1, dengan batasan domain fisik P_n &gt;= 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_n = K + (P_0 - K)*2^n. Bila P_0 &lt; K, populasi mencapai nol sekitar n ≈ log_2(K / (K - P_0)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika P_0 = 80 dan K = 100 bakteri dipanen tiap siklus, maka P_n = 100 - 20*2^n: P_1 = 60, P_2 = 20, P_3 = -60 (punah di siklus ke-3!). Jika P_0 = 100, populasi konstan 100 selamanya. Jika P_0 = 105, P_n = 100 + 5*2^n tumbuh pesat. Latihan: Tentukan nilai minimum P_0 agar populasi tidak punah bila P_n = 2P_{n-1} - 50. Kunci: P_0 &gt;= 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada nilai pemanenan tetap K; variasi pemanenan proporsional r*P_{n-1} masuk ke koefisien pengali.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.C dan Bab 10.C. Sumber: Rosen (2019), §8.1; Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan hitungan negatif seperti P_3 = -60 sebagai jumlah bakteri fisik tanpa mencatat titik kepunahan.</p>
  </details>

  <details>
  <summary><h3>C. Model pembelahan dengan persentase bertahan dan penambahan koloni</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan skenario kultur yang mengalami laju kelangsungan hidup s (0 &lt; s &lt; 1) sekaligus inokulasi baru D per siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung solusi tertutup dan kapasitas kesetimbangan jangka panjang dari P_n = r*P_{n-1} + D dengan 0 &lt; r &lt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Misal setiap siklus 60% bertahan (r = 0,6) lalu ditambah D = 200 sel.</li>
    <li>Penurunan P_n = D/(1 - r) + (P_0 - D/(1 - r))*r^n.</li>
    <li>Identifikasi daya dukung efektif P* = D/(1 - r).</li>
    <li>Analisis kecepatan pendekatan menuju P* memakai rasio r^n.</li>
    <li>Pembandingan hasil dari dua nilai awal berbeda P_0 &lt; P* dan P_0 &gt; P*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model bertahan-dan-inokulasi dinyatakan oleh P_n = r*P_{n-1} + D dengan faktor retensi bersih 0 &lt; r &lt; 1 dan laju pemasukan D &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_n = P* + (P_0 - P*)*r^n dengan P* = D/(1 - r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan r = 0,6, D = 200, dan P_0 = 100: titik setimbang P* = 200/0,4 = 500. Maka P_n = 500 - 400*(0,6)^n. Uji n = 1: 500 - 240 = 260 (= 0,6*100 + 200). Latihan: Tentukan titik setimbang dan P_2 bila r = 0,5, D = 120, dan P_0 = 400. Kunci: P* = 240; P_2 = 240 + 160*(0,5)^2 = 280.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk parameter r dan D konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 14.C pada biologi kultur. Sumber: Epp (2020), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan persentase kematian (0,4) sebagai nilai r alih-alih persentase bertahan (0,6).</p>
  </details>

  <details>
  <summary><h3>D. Model asupan nutrisi bertahap (suku beban linear dan eksponensial)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pertumbuhan bakteri saat jumlah koloni yang ditambahkan ke cawan meningkat setiap siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan P_n = 2P_{n-1} + c*2^n (kasus resonansi) dan P_n = P_{n-1} + d*n (penambahan murni bertingkat) memakai faktor penjumlah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus resonansi P_n = 2P_{n-1} + c*2^n diselesaikan lewat pembagi 2^n.</li>
    <li>Munculnya suku n*2^n yang tumbuh lebih cepat dari eksponensial murni.</li>
    <li>Perbandingan laju pertumbuhan P_n = P_0*2^n versus (P_0 + c*n)*2^n.</li>
    <li>Penggunaan tabel 5 generasi pertama untuk memverifikasi pola.</li>
    <li>Pembuktian induksi formal untuk kedua model.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus penambahan beresonansi terjadi ketika laju pertumbuhan input sebanding dengan faktor pembelahan intrinsik r = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk P_n = 2P_{n-1} + c*2^n: bagi dengan 2^n =&gt; P_n/2^n = P_{n-1}/2^{n-1} + c =&gt; P_n = (P_0 + c*n)*2^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika P_0 = 10 dan pada siklus ke-n ditambahkan 5*2^n sel baru, maka P_n = (10 + 5n)*2^n. Pada n = 3: (10 + 15)*8 = 200 sel; manual: P_1 = 20+10=30, P_2 = 60+20=80, P_3 = 160+40=200. Latihan: Selesaikan P_n = 3P_{n-1} + 2*3^n dengan P_0 = 4. Kunci: P_n = (4 + 2n)*3^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat kasus resonansi orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5.D dan Bab 13.C. Sumber: Graham, Knuth, &amp; Patashnik (1994), §2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor pengali n sehingga menulis jawaban keliru (P_0 + c)*2^n.</p>
  </details>

  <details>
  <summary><h3>E. Model dua fase: pertumbuhan bebas lalu fase melambat (bersegmen)</h3></summary>
  <p><strong>Catatan:</strong> Menyambungkan dua rezim pertumbuhan berbeda sebelum dan sesudah nutrisi cawan mulai terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan kultur dua fase menggunakan tabel hingga ambang generasi n* dan substitusi bergeser sesudah n*.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase 1 (n &lt;= n*): pembelahan ideal P_n = 2P_{n-1}.</li>
    <li>Fase 2 (n &gt; n*): melambat akibat keterbatasan ruang menjadi P_n = P_{n-1} + K.</li>
    <li>Penggunaan P_{n*} sebagai nilai awal jembatan.</li>
    <li>Penggabungan rumus bercabang dan pengecekan di n = n*.</li>
    <li>Interpretasi visual perubahan kurva eksponensial ke garis lurus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model populasi dua fase adalah rekursi bersegmen dengan aturan peralihan tepat pada generasi ambang n*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n &lt;= n*: P_n = P_0 * 2^n. Untuk n &gt;= n*: P_n = P_0*2^{n*} + K*(n - n*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan P_0 = 10, n* = 4 generasi, dan laju tambahan fase lambat K = 50 sel/siklus: pada fase 1, P_4 = 10*16 = 160. Pada fase 2, P_n = 160 + 50(n - 4) = 50n - 40. Uji n = 4: 160; n = 5: 210; n = 6: 260. Latihan: Hitung P_8 bila P_0 = 5, n* = 3 (P_n = 2P_{n-1}), dan fase 2 mengikuti P_n = P_{n-1} + 20. Kunci: P_3 = 40; P_8 = 40 + 20*(8 - 3) = 140.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada model peralihan diskrit dua segmen; persamaan logistik nonlinear kontinu tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 17.D. Sumber: Epp (2020), §5.6-5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai 50n alih-alih 50(n - 4) sehingga terjadi lonjakan artifisial 200 sel di titik peralihan n = 4.</p>
  </details>

  <details>
  <summary><h3>F. Evaluasi akhir kajian kasus dan perbandingan laju pertumbuhan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keempat model bakteri dalam satu tabel analisis dan menyusun kesimpulan terverifikasi dengan induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan seluruh model kajian kasus (ideal, panen, retensi-inokulasi, resonansi, dua fase) pada n = 1, 5, dan 10 serta memeriksa ketepatan masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan bentuk tertutup dan orde pertumbuhan setiap model.</li>
    <li>Penentuan kapan model ideal kehilangan validitas biologisnya.</li>
    <li>Penggunaan uji tiga lapis Bab 10.A pada seluruh rumus model.</li>
    <li>Penulisan rangkuman rekomendasi berdasarkan kondisi kultur.</li>
    <li>Pengantar menuju studi lanjutan di Buku 14 (akar karakteristik), Buku 15 (non-homogen), dan Buku 16 (fungsi pembangkit).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sintesis kajian kasus menilai perbedaan nilai prediksi, batas kesetimbangan, serta kepekaan terhadap nilai awal antar berbagai variasi relasi rekursi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek komprehensif: (1) Hitung P_1, P_5, P_{10} untuk tiap model; (2) Cocokkan terhadap iterasi tabel; (3) Nyatakan orde pertumbuhan dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan P_0 = 100 pada n = 5: model ideal 100*2^5 = 3.200; panen K = 50 memberi 50 + 50*32 = 1.650; resonansi c = 10 memberi (100 + 50)*32 = 4.800; retensi r = 0,6 dan D = 200 memberi 500 - 400*(0,6)^5 ≈ 468,9. Latihan: Tentukan model mana yang memiliki batas atas tetap saat n membesar tanpa batas dan hitung batasnya. Kunci: Model retensi-inokulasi (r &lt; 1), dengan batas P* = D/(1 - r) = 500.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 13; model dua spesies atau orde dua seperti kelinci Fibonacci dirujuk ke Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh materi Bab 1 hingga Bab 17 dan membuka gerbang menuju Buku 14–16. Sumber: Rosen (2019), §8.1-8.4; Graham, Knuth, &amp; Patashnik (1994), Ch. 1-2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan model dengan satuan waktu siklus berbeda tanpa menyamakan durasi satu generasi terlebih dahulu.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022). <em>Introduction to Algorithms</em>, ed. 4. MIT Press. ISBN 978-0-262-04630-5.</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em>, ed. 5. Cengage Learning. ISBN 978-0-357-11408-7.</li>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em>, ed. 2. Addison-Wesley. ISBN 978-0-201-55802-9.</li>
  <li>Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015). <em>Mathematics for Computer Science</em>. MIT OpenCourseWare (CC BY-NC-SA 3.0). https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em>, ed. 8. McGraw-Hill Education. ISBN 978-1-259-67651-2. https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</li>
</ul>

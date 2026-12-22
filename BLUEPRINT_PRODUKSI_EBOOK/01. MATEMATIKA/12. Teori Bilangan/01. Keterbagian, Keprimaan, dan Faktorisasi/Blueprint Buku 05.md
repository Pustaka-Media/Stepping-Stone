<h1>Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler</h1>

<p><strong>Identitas Berkas:</strong> Bidang 01. Matematika &mdash; Cabang 12. Teori Bilangan &mdash; Kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi &mdash; Blueprint Buku 05.</p>
<p><strong>Batas Cakupan:</strong> pseudoprime Fermat, bilangan Carmichael, kriteria Korselt, uji Fermat-Euler dasar, uji prima kuat (Miller-Rabin) beserta batas peluang salah simpulnya, dan algoritma pangkat modular cepat; pseudoprime kuadratik beserta kriteria Euler-Jacobi menjadi milik rumpun 04, uji keprimaan komputasional lanjutan menjadi milik cabang Ilmu Komputer, dan keamanan faktorisasi RSA menjadi milik cabang Aljabar Buku 35.</p>

<h2>Daftar Bab Buku 05</h2>

<details>
<summary><h2>Bab 1: Gagasan uji keprimaan berbasis Fermat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun intuisi mengapa Teorema Kecil Fermat menyediakan penyaring komposit yang cepat namun bukan bukti mutlak keprimaan.</p>

  <details>
  <summary><h3>A. Teorema Kecil Fermat sebagai syarat perlu keprimaan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan arah implikasi satu sisi pada Teorema Kecil Fermat untuk membedakan syarat perlu dari syarat cukup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa kegagalan kongruensi Fermat membuktikan bilangan komposit, sedangkan kelolosannya belum menjamin prima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pernyataan: bila $p$ prima dan $\gcd(a,p)=1$, maka $a^{p-1} \equiv 1 \pmod{p}$.</li><li>Arah kontrapositif: bila $a^{n-1} \not\equiv 1 \pmod{n}$, maka $n$ pasti komposit.</li><li>Mengapa kebalikan teorema tidak berlaku secara umum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat $n > 1$ dan basis $a$ dengan $\gcd(a,n)=1$, kongruensi $a^{n-1} \equiv 1 \pmod{n}$ adalah <em>syarat perlu</em> keprimaan $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) pastikan $\gcd(a,n)=1$; (2) hitung sisa $r = a^{n-1} \bmod n$; (3) jika $r \neq 1$, simpulkan $n$ komposit; jika $r = 1$, tandai 'mungkin prima'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=9$ dan $a=2$, diperoleh $2^8 = 256 \equiv 4 \not\equiv 1 \pmod{9}$ sehingga $9$ pasti komposit. Sebaliknya $n=17$ menghasilkan $2^{16} \equiv 1 \pmod{17}$. Latihan: uji $n=15$ dengan basis $a=2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan aljabar teori grup untuk Teorema Kecil Fermat (dibahas di rumpun 02).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan seluruh pengujian pada Bab 2–10. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap bilangan yang lolos $a^{n-1} \equiv 1 \pmod{n}$ pasti merupakan bilangan prima.</p>

  </details>

  <details>
  <summary><h3>B. Konsep saksi komposit dan pembohong Fermat</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan istilah <em>Fermat witness</em> dan <em>Fermat liar</em> untuk mengklasifikasikan perilaku basis terhadap bilangan komposit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan basis yang membongkar kekompositan $n$ dari basis yang kebetulan meloloskan $n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Saksi Fermat (<em>witness</em>): basis $a$ yang memenuhi $a^{n-1} \not\equiv 1 \pmod{n}$.</li><li>Pembohong Fermat (<em>liar</em>): basis $a$ yang memenuhi $a^{n-1} \equiv 1 \pmod{n}$ meski $n$ komposit.</li><li>Peran himpunan saksi terhadap peluang deteksi komposit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan komposit $n$, $a \in \{1,\dots,n-1\}$ dengan $\gcd(a,n)=1$ disebut <em>pembohong Fermat</em> bila $a^{n-1} \equiv 1 \pmod{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi basis: periksa $\gcd(a,n)$ terlebih dahulu; jika $>1$, $a$ langsung mengungkap faktor tak trivial; jika $=1$, periksa apakah $a^{n-1} \equiv 1 \pmod{n}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=15$, basis $a=4$ memenuhi $4^{14} \equiv 1 \pmod{15}$ (pembohong Fermat), sedangkan $a=2$ menghasilkan $2^{14} \equiv 4 \pmod{15}$ (saksi Fermat). Latihan: uji apakah $a=11$ merupakan pembohong bagi $n=15$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembohong kuat Miller-Rabin sebelum Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan definisi pseudoprime pada Bab 3 dan Bab 4. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4; Conrad (Catatan UConn), hlm. 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua bilangan komposit gagal pada basis $a=2$.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa uji Fermat jauh lebih cepat dari pembagian coba</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan efisiensi kerja antara mencoba pembagi hingga $\sqrt{n}$ dan melakukan pangkat modular cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan motivasi praktis penggunaan uji probabilistik pada bilangan bulat besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pembagian coba membutuhkan $O(\sqrt{n})$ langkah sehingga melambat eksponensial terhadap jumlah digit.</li><li>Pangkat modular cepat hanya membutuhkan $O(\log n)$ perkalian modular.</li><li>Keunggulan deteksi cepat bilangan komposit tanpa mencari faktornya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas jumlah operasi aritmetika dasar: pembagian coba $\approx \sqrt{n}$ langkah, sedangkan uji Fermat $O(\log n)$ langkah modular.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan: untuk $n$ berukuran $10^{12}$, pembagian coba perlu hingga $10^6$ pembagi, sedangkan pangkat modular cukup $\approx 40$ langkah kuadrat-dan-kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan $n=91$ komposit lewat uji basis 2 cukup lewat 7 langkah pemangkatan cepat untuk mendapat $2^{90} \equiv 64 \pmod{91}$, tanpa perlu mengetahui faktor $7 \times 13$. Latihan: hitung perkiraan jumlah langkah biner untuk eksponen $e=1000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian algoritma pembagian cepat dan optimasi perangkat keras menjadi milik cabang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 dengan penerapan pangkat modular cepat pada Bab 17. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Bab 1 &amp; 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira uji Fermat mampu menampilkan faktor prima dari $n$ ketika mengembalikan hasil komposit.</p>

  </details>

  <details>
  <summary><h3>D. Struktur asimetris kesalahan satu sisi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa uji Fermat memiliki kepastian 100% saat menyatakan komposit, namun menyimpan peluang galat saat menyatakan mungkin prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat <em>one-sided error</em> pada uji Monte Carlo ini dari kesimpulan heuristik tak terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Putusan <code>Komposit</code>: pasti benar secara matematis (tanpa galat).</li><li>Putusan <code>Mungkin Prima</code>: masih ada kemungkinan $n$ adalah pseudoprime atau bilangan Carmichael.</li><li>Istilah <em>probable prime</em> (PRP) pada literatur teori bilangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimetri putusan: $P(\text{output komposit} \mid n \text{ prima}) = 0$, tetapi $P(\text{output mungkin prima} \mid n \text{ komposit}) \ge 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan frasa 'kemungkinan prima terhadap basis $a$' (bukan 'terbukti prima') setiap kali kongruensi Fermat bernilai 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyatakan $n=341$ 'pasti prima' hanya karena $2^{340} \equiv 1 \pmod{341}$ adalah keliru karena $341 = 11 \times 31$. Latihan: rumuskan pernyataan status yang tepat untuk $n$ yang lolos basis 2 dan basis 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikat keprimaan deterministik (seperti AKS atau ECPP).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis peluang salah simpul di Bab 9 dan Bab 16. <em>Sumber rujukan:</em> Rabin (1980), hlm. 128–130.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetarakan keluaran 'lolos uji Fermat' dengan pembuktian keprimaan mutlak.</p>

  </details>

  <details>
  <summary><h3>E. Syarat koprima antara basis dan bilangan uji</h3></summary>

  <p><strong>Catatan:</strong> Menekankan pemeriksaan awal $\gcd(a,n)=1$ sebelum menginterpretasikan nilai sisa pangkat modular.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan apa yang terjadi bila basis tidak koprima dengan $n$ (langsung terdeteksi faktor tak trivial).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $1 < \gcd(a,n) < n$, bilangan $n$ langsung terbukti komposit.</li><li>Pemilihan basis lazim dalam selang $2 \le a \le n-2$.</li><li>Mengapa basis $a=1$ dan $a=n-1$ untuk $n$ ganjil tidak informatif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $d = \gcd(a,n)$ memenuhi $1 < d < n$, maka $d$ adalah faktor sejati $n$ sehingga uji pangkat tidak perlu dilanjutkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan: (1) pilih $2 \le a \le n-2$; (2) jalankan algoritma Euclid untuk $\gcd(a,n)$; (3) bila $>1$ berhenti (komposit); (4) bila $=1$ jalankan uji Fermat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji $n=341$ dengan $a=11$, $\gcd(11,341)=11$ langsung membuktikan $341$ komposit tanpa perlu menghitung $11^{340} \bmod 341$. Latihan: jelaskan mengapa basis $a=1$ tidak pernah berguna sebagai saksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma Euclid lengkap menjadi milik rumpun 01 Buku 01–02.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi protokol standar untuk Bab 2–4 dan Bab 13. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 1; Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan basis $a=11$ pada pengujian $n=341$ lalu bingung mengapa $11^{340} \not\equiv 1 \pmod{341}$.</p>

  </details>

  <details>
  <summary><h3>F. Batas cakupan Buku 05 di dalam Teori Bilangan</h3></summary>

  <p><strong>Catatan:</strong> Memetakan ruang lingkup Buku 05 terhadap rumpun 04, cabang Ilmu Komputer, dan Aljabar Buku 35.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar pembahasan tetap fokus pada pseudoprime Fermat, bilangan Carmichael, uji Euler, dan uji kuat dasar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Milik Buku 05: pseudoprime Fermat, Carmichael, kriteria Korselt, uji Euler dasar, uji prima kuat dasar, dan pangkat modular cepat.</li><li>Rumpun 04: pseudoprime kuadratik dan kriteria Euler-Jacobi lanjutan.</li><li>Ilmu Komputer: algoritma keprimaan komputasional lanjut; Aljabar Buku 35: keamanan faktorisasi RSA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta seri: <code>Rumpun 01 (Buku 05)</code> &rarr; dasar probabilistik menuju <code>Rumpun 02 (kongruensi)</code> dan <code>Rumpun 04 (residu kuadratik)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan buku ini untuk menguasai konsep serta contoh terhitung manual pseudoprime, Carmichael, dan uji Fermat-Euler-Miller-Rabin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan tentang pembuktian kriteria Korselt dibahas tuntas di Bab 6 buku ini, sedangkan analisis keamanan kunci RSA 2048-bit berada di Aljabar Buku 35. Latihan: tentukan batas cakupan untuk uji Solovay-Strassen berbasis simbol Jacobi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab navigasi seri; tidak membahas rincian kriptografi RSA.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup orientasi Bab 1 sebelum masuk ke Bab 2. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4–3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan uji keprimaan probabilistik dengan algoritma pemfaktoran RSA.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Basis uji dan sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji perilaku residu pangkat $a^{n-1} \bmod n$ dan bagaimana pemilihan basis memengaruhi keefektifan penyaringan.</p>

  <details>
  <summary><h3>A. Pengertian residu pangkat Fermat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan nilai sisa $r = a^{n-1} \bmod n$ sebagai indikator numerik perilaku basis $a$ terhadap $n$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca melihat hubungan antara pola sisa dan orde perkalian modulo $n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Definisi nilai sisa terkecil tak negatif $0 \le r < n$.</li><li>Sisa $r=1$ sebagai syarat lolos; $r \neq 1$ sebagai bukti komposit.</li><li>Contoh tabel sisa untuk berbagai basis pada satu bilangan komposit kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Didefinisikan $r_n(a) = a^{n-1} \bmod n \in \{0, 1, \dots, n-1\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan $\gcd(a,n)=1$; (2) reduksi basis modulo $n$; (3) hitung $a^{n-1} \bmod n$; (4) catat $r_n(a)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=9$, $r_9(2) = 2^8 \bmod 9 = 4$, $r_9(4) = 4^8 \bmod 9 = 7$, dan $r_9(8) = 8^8 \bmod 9 = 1$. Latihan: hitung $r_{15}(2)$ dan $r_{15}(4)$ secara manual menggunakan sifat kongruensi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan orde perkalian lengkap secara teoretis (milik rumpun 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan basis pada Bab 3 dan Bab 4. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya ada dua kemungkinan sisa ($0$ atau $1$), padahal bilangan komposit dapat menghasilkan sembarang sisa koprima.</p>

  </details>

  <details>
  <summary><h3>B. Subgrup pembohong Fermat dalam grup perkalian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan fakta struktural penting bahwa himpunan pembohong Fermat membentuk subgrup dari $(\mathbb{Z}/n\mathbb{Z})^*$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan ukuran subgrup pembohong dengan batas atas peluang kegagalan deteksi menurut Teorema Lagrange.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $a$ dan $b$ adalah pembohong Fermat, maka hasil kalinya $ab \bmod n$ juga pembohong.</li><li>Invers perkalian $a^{-1} \bmod n$ juga memenuhi $(a^{-1})^{n-1} \equiv 1 \pmod{n}$.</li><li>Jika ada minimal 1 saksi Fermat, maka paling banyak separuh basis koprima merupakan pembohong.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $L_F(n) = \{a \in (\mathbb{Z}/n\mathbb{Z})^* : a^{n-1} \equiv 1 \pmod{n}\}$ adalah subgrup dari $(\mathbb{Z}/n\mathbb{Z})^*$; bila $L_F(n) \neq (\mathbb{Z}/n\mathbb{Z})^*$, maka $|L_F(n)| \le \frac{1}{2}\varphi(n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Implikasi: kecuali $n$ adalah bilangan Carmichael, satu basis acak koprima memiliki peluang minimal $50\%$ untuk mengungkap kekompositan $n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=15$, $(\mathbb{Z}/15\mathbb{Z})^*$ memiliki $\varphi(15)=8$ elemen. Pembohong Fermatnya adalah $\{1, 4, 11, 14\}$ (berukuran $4 = 8/2$). Latihan: buktikan bahwa $4 \times 11 \equiv 14 \pmod{15}$ tetap berada di $L_F(15)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh sifat siklik dan Teorema Lagrange berada di rumpun aljabar abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara mendalam mengapa Bab 5 (Carmichael) menjadi pengecualian utama. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 1–2; Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jika $a=2$ dan $a=3$ keduanya lolos maka $a=6$ memberi bukti yang sepenuhnya independen.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa basis trivial 1 dan n-1 tidak dipilih</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi perilaku basis ujung $a=1$ dan $a=n-1$ yang selalu lolos uji Fermat pada bilangan ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca memilih rentang basis uji yang bermakna ($2 \le a \le n-2$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>$1^{n-1} \equiv 1 \pmod{n}$ selalu benar untuk semua $n$.</li><li>Untuk $n$ ganjil, $n-1$ genap sehingga $(n-1)^{n-1} \equiv (-1)^{n-1} \equiv 1 \pmod{n}$.</li><li>Sebaliknya, untuk $n > 2$ genap, $(-1)^{n-1} \equiv -1 \not\equiv 1 \pmod{n}$ membuktikan bilangan genap langsung komposit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang basis non-trivial untuk $n \ge 5$ ganjil adalah $a \in \{2, 3, \dots, n-2\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: singkirkan $n$ genap ($n>2$) sejak awal, lalu batasi pemilihan basis hanya pada $2 \le a \le n-2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=15$ (ganjil), $14^{14} \equiv (-1)^{14} = 1 \pmod{15}$ sehingga $a=14$ adalah pembohong trivial. Latihan: tunjukkan mengapa $a=n-1$ selalu menjadi saksi bagi setiap $n > 2$ genap.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas batas pemilihan basis dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan di Bab 13 dan implementasi Bab 17. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan $a=1$ atau $a=n-1$ saat menghitung rata-rata tingkat keandalan basis acak.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan basis komposit dan basis prima</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana kegagalan atau kelolosan basis kecil (mis. 2 dan 3) memengaruhi kelipatannya ($a=6$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan keterbatasan uji Fermat ketika hanya memakai basis yang saling bergantung secara perkalian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $2^{n-1} \equiv 1$ dan $3^{n-1} \equiv 1 \pmod{n}$, maka pasti $6^{n-1} \equiv 2^{n-1}\cdot 3^{n-1} \equiv 1 \pmod{n}$.</li><li>Uji tambahan dengan basis $6$ tidak memberi informasi baru bila basis $2$ dan $3$ sudah lolos.</li><li>Oleh sebab itu pengujian multi-basis sering memilih basis prima kecil (2, 3, 5, 7, ...).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat homomorfisme: $a, b \in L_F(n) \implies ab \bmod n \in L_F(n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pilih: hindari basis hasil perkalian basis yang sudah lolos; gunakan basis independen atau sampel acak merata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika suatu bilangan lolos basis 2 dan 3, mengujinya lagi dengan basis 4, 6, 8, 9, atau 12 pasti ikut lolos secara otomatis. Latihan: buktikan pernyataan yang sama untuk basis 10 bila basis 2 dan 5 lolos.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode generasi bilangan prima acak kriptografi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi pemilihan basis pada Bab 4 dan Bab 10. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menguji basis 2, 4, 8, dan 16 setara dengan menjalankan 4 uji independen.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan pola sisa antar-bilangan uji</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan perbedaan distribusi sisa $r_n(a)$ pada bilangan komposit biasa versus bilangan yang menyerupai prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih intuisi membaca tabel pengujian multi-basis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bilangan komposit umum gagal di hampir semua basis acak.</li><li>Bilangan pseudoprime hanya lolos pada segelintir basis tertentu.</li><li>Bilangan Carmichael lolos pada seluruh basis koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi saksi Fermat: $w_F(n) = \frac{|(\mathbb{Z}/n\mathbb{Z})^* \setminus L_F(n)|}{\varphi(n)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan: untuk komposit biasa $w_F(n) \ge 1/2$, untuk Carmichael $w_F(n) = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=91$ ($\varphi=72$), basis 2 memberi sisa $64$ (saksi) sedangkan basis 3 memberi sisa $1$ (pembohong). Latihan: hitung $r_{133}(2)$ dan $r_{133}(12)$ untuk membandingkan sifat saksi dan pembohong.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan lengkap proporsi saksi untuk semua $n$ dibantu komputasi pada literatur lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka studi spesifik Bab 3–4. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi keberhasilan basis 2 pada satu contoh menjadi jaminan keberhasilan pada semua bilangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pseudoprime basis dua</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara mendalam pseudoprime Fermat basis 2 (bilangan Poulet), termasuk contoh terkecil $341$ dan cara pembuktiannya.</p>

  <details>
  <summary><h3>A. Definisi pseudoprime Fermat basis dua (bilangan Poulet)</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan pengertian formal pseudoprime basis 2 ($psp(2)$) sebagai bilangan komposit ganjil yang lolos $2^{n-1} \equiv 1 \pmod{n}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konteks historis penamaan bilangan Poulet (Sarrus 1819, Poulet 1938).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Syarat: $n$ komposit ganjil dan $2^{n-1} \equiv 1 \pmod{n}$.</li><li>Dikenal juga sebagai <em>Sarrus number</em> atau <em>Poulet number</em>.</li><li>Urutan awal: $341, 561, 645, 1105, 1387, \dots$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat $n > 1$ disebut <em>pseudoprime basis 2</em> ($psp(2)$) jika $n$ komposit dan $2^{n-1} \equiv 1 \pmod{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek: (1) pastikan $n$ komposit (cari faktor atau uji basis lain); (2) hitung $2^{n-1} \bmod n$; (3) konfirmasi sisa $=1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=341 = 11 \times 31$ adalah $psp(2)$ terkecil; $n=645 = 3 \times 5 \times 43$ adalah $psp(2)$ ketiga. Latihan: verifikasi faktorisasi $341$ dan $645$ beserta fakta bahwa keduanya ganjil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi super-Poulet secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh prototipe bagi pseudoprime basis lain di Bab 4. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut bilangan prima $17$ atau $31$ sebagai pseudoprime basis 2.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian lengkap bahwa 341 adalah pseudoprime basis dua</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara aljabar sederhana dengan CRT bahwa $2^{340} \equiv 1 \pmod{341}$ tanpa menghitung $2^{340}$ langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih teknik pemecahan kongruensi ke faktor prima koprima ($11$ dan $31$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Faktorisasi: $341 = 11 \times 31$ dengan $\gcd(11, 31) = 1$.</li><li>Modulo 11: $2^{10} \equiv 1 \pmod{11} \implies 2^{340} = (2^{10})^{34} \equiv 1 \pmod{11}$.</li><li>Modulo 31: $2^5 = 32 \equiv 1 \pmod{31} \implies 2^{340} = (2^5)^{68} \equiv 1 \pmod{31}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan kongruensi: $2^{340} \equiv 1 \pmod{11}$ dan $2^{340} \equiv 1 \pmod{31} \implies 2^{340} \equiv 1 \pmod{341}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) faktorkan $n = pq$; (2) cari pangkat kecil $2^k \equiv 1$ modulo masing-masing faktor; (3) periksa apakah $k \mid (n-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $10 \mid 340$ dan $5 \mid 340$, maka $341$ lolos uji Fermat basis 2. Latihan: gunakan teknik yang sama untuk membuktikan $645 = 3 \times 5 \times 43$ adalah $psp(2)$ (petunjuk: $2^2\equiv 1\pmod 3$, $2^4\equiv 1\pmod 5$, $2^7\equiv -1\pmod{43}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Sisa Tiongkok penuh dibahas pada rumpun 02 (Buku 06–09).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola pembuktian latihan Bab 13. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4; Conrad (Catatan UConn), hlm. 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa $2^{340} \equiv 1 \pmod{341}$ berarti $2^{170} \equiv 1 \pmod{341}$ secara otomatis (pada kasus 341 kebetulan benar, namun tidak umum).</p>

  </details>

  <details>
  <summary><h3>C. Mengungkap kekompositan 341 dengan basis tiga</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu basis berbeda ($a=3$) segera membongkar sifat komposit pseudoprime basis 2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan nilai praktis menjalankan uji Fermat pada lebih dari satu basis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Hitung $3^{340} \bmod 341$.</li><li>Faktorisasi pangkat menunjukkan $3^{340} \equiv 56 \not\equiv 1 \pmod{341}$.</li><li>Basis 3 bertindak sebagai saksi Fermat bagi $341$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai terverifikasi: $3^{340} \bmod 341 = 56 \neq 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: bila basis 2 lolos, uji ulang dengan basis 3; jika sisa $\neq 1$, berhenti dan laporkan komposit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggunakan modulo $11$ dan $31$, $3^{340} = (3^{10})^{34} \equiv 1 \pmod{11}$ tetapi $3^{340} = (3^{30})^{11}\cdot 3^{10} \equiv 3^{10} \equiv 25 \pmod{31}$; gabungan keduanya memberi $56 \pmod{341}$. Latihan: periksa apakah $56 \equiv 1 \pmod{11}$ dan $56 \equiv 25 \pmod{31}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode mencari faktor dari saksi Fermat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 ke uji multi-basis Bab 4 dan Bab 10. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa pseudoprime basis 2 juga pasti lolos uji pada basis 3.</p>

  </details>

  <details>
  <summary><h3>D. Bukti tak berhingganya pseudoprime basis dua</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan konstruksi klasik Cipolla (1904) bahwa dari satu $psp(2)$ dapat dihasilkan $psp(2)$ baru yang lebih besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pseudoprime basis 2 bukan sekadar sedikit pengecualian kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Gunakan bilangan Mersenne $M_n = 2^n - 1$.</li><li>Jika $n$ adalah $psp(2)$ ganjil, maka $M_n = 2^n - 1$ juga komposit dan merupakan $psp(2)$ baru.</li><li>Iterasi menghasilkan barisan tak berhingga bilangan $psp(2)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Cipolla: $n \in psp(2) \implies M_n = 2^n - 1 \in psp(2)$ (karena $n \mid (2^n - 2) = M_n - 1$ sehingga $2^{M_n-1} \equiv 1 \pmod{2^n - 1}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) pastikan $M_n$ komposit karena $n$ komposit ($ab = n \implies (2^a-1) \mid (2^n-1)$); (2) tunjukkan $n \mid (M_n-1)$; (3) simpulkan $2^{M_n-1} \equiv 1 \pmod{M_n}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $n=341$ adalah $psp(2)$, bilangan raksasa $M_{341} = 2^{341}-1$ juga pasti $psp(2)$ dengan faktor $2^{11}-1 = 2047$. Latihan: terapkan prinsip yang sama pada faktorisasi $2^{15}-1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kepadatan asimtotik halus $P_2(x)$ secara analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan terhadap infinitas Carmichael di Bab 5E. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cukup menghafal sedikit daftar $psp(2)$ kecil untuk membuat uji basis 2 aman.</p>

  </details>

  <details>
  <summary><h3>E. Kelangkaan relatif pseudoprime basis dua</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan jumlah $psp(2)$ terhadap banyaknya bilangan prima di bawah batas $x$ yang besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa uji basis 2 secara praktis sudah menyaring sangat banyak bilangan komposit acak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Di bawah $10^6$, terdapat $78.498$ prima namun hanya sekitar $245$ bilangan $psp(2)$.</li><li>Rasio kelolosan palsu sangat kecil bagi bilangan acak biasa, namun tidak nol.</li><li>Bahaya serangan terarah (<em>adversarial</em>) bila hanya mengandalkan basis 2.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keperluan ilmiah atau keamanan, 'jarang terjadi pada bilangan acak' tidak cukup untuk menggantikan uji berlapis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi: bedakan antara risiko pada masukan acak dan risiko pada masukan yang sengaja dipilih untuk mengecoh basis 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah sistem hanya memakai uji Fermat basis 2, pihak lain dapat dengan mudah menyodorkan $341$ atau $M_{341}$ untuk lolos. Latihan: sebutkan alasan praktis mengapa uji tambahan di Bab 7–8 wajib dipakai.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas asimtotik Pomerance hanya dirujuk tanpa penurunan analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebelum meluas ke basis lain pada Bab 4. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghindari pengujian ulang hanya karena pseudoprime tergolong langka.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pseudoprime basis lain</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas konsep pseudoprime Fermat ke sebarang basis $a \ge 2$ beserta interaksi antar-basis.</p>

  <details>
  <summary><h3>A. Definisi pseudoprime Fermat basis a (psp(a))</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan syarat umum bilangan komposit $n$ yang lolos uji Fermat pada basis $a$ tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa sifat pseudoprime bersifat relatif terhadap basis yang dipilih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$n$ komposit, $\gcd(a,n)=1$, dan $a^{n-1} \equiv 1 \pmod{n}$.</li><li>Untuk $a=3$, contoh terkecil ialah $91 = 7 \times 13$.</li><li>Pseudoprime terkecil dapat berbeda drastis antar-basis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi: $n \in psp(a) \iff n \text{ komposit},\; \gcd(a,n)=1,\; a^{n-1} \equiv 1 \pmod{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek: (1) faktorkan atau pastikan $n$ komposit; (2) cek $\gcd(a,n)=1$; (3) evaluasi $a^{n-1} \bmod n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=91 = 7 \times 13$ lolos basis 3 karena $3^6 \equiv 1 \pmod 7$ dan $3^3 \equiv 1 \pmod{13}$ (keduanya membagi $90$). Latihan: verifikasi $n=121 = 11^2$ adalah $psp(3)$ menggunakan fakta $3^5 = 243 \equiv 1 \pmod{121}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pseudoprime Euler-Jacobi berbasis simbol kuadratik menjadi milik rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3 ke generalisasi basis. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $n=91$ juga pasti lolos basis 2 karena lolos basis 3 (padahal $2^{90} \equiv 64 \pmod{91}$).</p>

  </details>

  <details>
  <summary><h3>B. Pseudoprime kuadrat prima (Wieferich dan p^2)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan contoh khusus bilangan komposit berbentuk $p^2$ yang mampu lolos uji Fermat pada basis tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantah anggapan keliru bahwa hanya hasil kali prima berbeda yang bisa menjadi pseudoprime.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kasus $n=121=11^2$ untuk basis 3: $3^5 \equiv 1 \pmod{121}$ dan $5 \mid 120$.</li><li>Kaitan dengan syarat $a^{p-1} \equiv 1 \pmod{p^2}$ (bilangan prima Wieferich untuk $a=2$: $1093$ dan $3511$).</li><li>Perbedaan tajam dengan bilangan Carmichael yang wajib bebas kuadrat (Bab 6).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan $p^2$ adalah $psp(a)$ jika dan hanya jika $a^{p-1} \equiv 1 \pmod{p^2}$ (karena $p^2 - 1 = (p-1)(p+1)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: cek sisa $a^{p-1} \bmod p^2$; bila bernilai $1$, maka $p^2$ otomatis menjadi $psp(a)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=11$ dan $a=3$, $3^{10} = (3^5)^2 = 243^2 \equiv 1^2 = 1 \pmod{121}$, sehingga $121$ adalah $psp(3)$. Latihan: uji apakah $n=9=3^2$ lolos basis $2$ atau basis $8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencarian prima Wieferich lanjut berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding penting terhadap syarat bebas kuadrat di Bab 6A. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatakan 'semua pseudoprime Fermat harus bebas kuadrat' padahal syarat itu hanya berlaku bagi bilangan Carmichael.</p>

  </details>

  <details>
  <summary><h3>C. Uji multi-basis dan irisan psp(a) dengan psp(b)</h3></summary>

  <p><strong>Catatan:</strong> Mengamati bagaimana menguji beberapa basis secara bersamaan menyusutkan daftar pseudoprime yang lolos.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan bilangan yang lolos 2 basis sekaligus dari bilangan yang lolos seluruh basis koprima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan syarat basis 2 dan basis 3 menyaring $341$ dan $91$.</li><li>Contoh komposit yang lolos basis 2 dan basis 3 sekaligus (mis. $561, 1105, 1729$ — semua Carmichael).</li><li>Ide di balik pencarian bilangan komposit non-Carmichael yang lolos banyak basis kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan yang lolos dua basis sekaligus adalah irisan $psp(a) \cap psp(b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: jalankan uji basis $a$, dan hanya bila lolos, jalankan uji basis $b$; irisan himpunan selalu lebih kecil atau sama dengan masing-masing himpunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $341 \in psp(2) \setminus psp(3)$ dan $91 \in psp(3) \setminus psp(2)$, sehingga keduanya tersaring oleh pasangan uji $(2, 3)$. Latihan: periksa $n=133 = 7 \times 19$ terhadap basis 2 dan basis 12 ($12^{132} \equiv 1 \pmod{133}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma pencarian pseudoprime multi-basis besar masuk ke cabang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 5 (Bilangan Carmichael). <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa lolos pada basis 2, 3, dan 5 secara bersamaan pasti mustahil bagi bilangan komposit.</p>

  </details>

  <details>
  <summary><h3>D. Pseudoprime absolut sebagai batas akhir multi-basis</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pertanyaan alamiah: adakah bilangan komposit yang termasuk dalam irisan $psp(a)$ untuk <em>semua</em> basis koprima?</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempersiapkan transisi konseptual menuju definisi bilangan Carmichael di Bab 5.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Secara intuitif, menambah basis terus-menerus diharapkan akhirnya menangkap semua komposit.</li><li>Faktanya, terdapat bilangan komposit yang kebal terhadap seluruh basis koprima.</li><li>Keterbatasan fundamental uji Fermat murni.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan seluruh himpunan $\bigcap_{\gcd(a,n)=1} psp(a)$ ternyata tidak kosong (himpunan bilangan Carmichael).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Refleksi: uji Fermat saja tidak dapat dijadikan uji probabilistik seragam karena keberadaan bilangan kebal mutlak tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan bila Anda menguji $n=561$ dengan 50 basis koprima berbeda, seluruhnya akan mengembalikan nilai sisa $1$. Latihan: jelaskan mengapa masalah ini menuntut pengembangan uji Euler (Bab 7) dan uji kuat (Bab 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis formalnya menjadi inti Bab 5 dan Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian pengantar pseudoprime sebelum Bab 5. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 1; Alford, Granville &amp; Pomerance (1994), hlm. 703.</p>

  <h4>Kesalahan umum</h4>
  <p>Meyakini memperbanyak basis acak pada uji Fermat saja pasti menjamin peluang galat mendekati nol untuk semua bilangan.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan beberapa basis kecil</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan daftar kecil contoh pseudoprime terkenal lintas basis untuk rujukan latihan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca mengenali angka-angka ikonik teori bilangan dengan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Basis 2: $341, 561, 645, 1105$.</li><li>Basis 3: $91, 121, 286, 671, 703$.</li><li>Catatan bahwa bilangan Carmichael muncul di semua daftar basis koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format daftar: <code>Basis a</code> | <code>Contoh psp(a)</code> | <code>Faktorisasi</code> | <code>Status Carmichael</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel rujukan ini saat menyusun soal latihan dan memverifikasi kode pangkat modular cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri: Basis 2 | $341$ | $11 \times 31$ | Bukan; Basis 3 | $91$ | $7 \times 13$ | Bukan; Semua koprima | $561$ | $3 \times 11 \times 17$ | Ya. Latihan: tambahkan baris untuk $n=1729$ dan faktorisasinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memuat daftar ribuan bilangan pseudoprime.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi bekal Bab 5. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal daftar tanpa memahami cara membuktikan kelolosannya lewat faktor prima.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bilangan Carmichael</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas definisi, sejarah penemuan, contoh klasik ($561, 1105, 1729$), dan pembuktian tak berhingganya bilangan Carmichael.</p>

  <details>
  <summary><h3>A. Definisi formal bilangan Carmichael</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan pengertian bilangan Carmichael sebagai bilangan komposit yang lolos uji Fermat untuk seluruh basis koprima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dua rumusan ekuivalen: untuk semua basis koprima vs untuk semua bilangan bulat $a$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Rumusan 1: $n$ komposit dan $a^{n-1} \equiv 1 \pmod{n}$ untuk semua $a$ dengan $\gcd(a,n)=1$.</li><li>Rumusan 2 (ekuivalen): $n$ komposit dan $a^n \equiv a \pmod{n}$ untuk semua $a \in \mathbb{Z}$.</li><li>Disebut juga <em>absolute Fermat pseudoprime</em>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat komposit $n > 1$ adalah <em>bilangan Carmichael</em> jika dan hanya jika $\forall a \in \mathbb{Z},\; \gcd(a,n)=1 \implies a^{n-1} \equiv 1 \pmod{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi cepat: jangan uji semua basis satu per satu; gunakan kriteria Korselt pada Bab 6 sebagai jalan pintas yang ekuivalen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=561 = 3 \times 11 \times 17$ memenuhi $a^{560} \equiv 1 \pmod{561}$ untuk semua $a$ koprima dengan $561$. Latihan: jelaskan mengapa menguji $a=3$ pada $561$ tetap mengungkap faktor $3$ (karena $\gcd(3,561)=3>1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi bilangan Carmichael orde tinggi di lapangan aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 4D ke karakteristik struktural Bab 6. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 1; Alford, Granville &amp; Pomerance (1994), hlm. 703.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan Carmichael juga lolos pemeriksaan $\gcd(a,n)$ untuk basis yang membagi $n$.</p>

  </details>

  <details>
  <summary><h3>B. Jejak sejarah: Šimerka, Korselt, dan Carmichael</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan konteks sejarah penemuan bilangan Carmichael agar pembaca memahami evolusi teorinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghargai kontribusi Korselt (1899) yang menemukan cirinya dan Šimerka (1885) sebelum publikasi Carmichael (1910).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Václav Šimerka (1885) mencatat tujuh bilangan Carmichael pertama.</li><li>Alwin Korselt (1899) membuktikan kriteria faktorisasi tanpa memberi contoh.</li><li>Robert Carmichael (1910) menemukan ulang $561$ sebagai bilangan terkecilnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tujuh bilangan Carmichael pertama (OEIS A002997): $561, 1105, 1729, 2465, 2821, 6601, 8911$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kontekstualisasi: perhatikan bahwa seluruh tujuh contoh tersebut merupakan bilangan ganjil hasil kali tepat 3 bilangan prima berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh menarik: $1729 = 7 \times 13 \times 19$ adalah bilangan Carmichael ketiga sekaligus terkenal sebagai bilangan taksi Hardy-Ramanujan. Latihan: faktorkan $1105$ dan $2465$ menjadi tiga faktor prima.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus sejarah ringkas sebagai konteks teoretis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kriteria Korselt pada Bab 6. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2; Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka $561$ ditemukan oleh Korselt (padahal Korselt tidak mencantumkan satu pun contoh konkret).</p>

  </details>

  <details>
  <summary><h3>C. Pembuktian langsung bahwa 561 adalah bilangan Carmichael</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan cara membuktikan $a^{560} \equiv 1 \pmod{561}$ untuk sebarang basis koprima $a$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penerapan Teorema Kecil Fermat secara paralel pada setiap faktor prima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Faktorisasi: $561 = 3 \times 11 \times 17$.</li><li>Nilai $p-1$: $2, 10$, dan $16$ — ketiganya membagi habis $560$ ($560/2=280$, $560/10=56$, $560/16=35$).</li><li>Penggabungan modulo 3, 11, dan 17 menghasilkan modulo $561$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\gcd(a,561)=1$: $a^{560}=(a^2)^{280}\equiv 1\pmod 3$, $(a^{10})^{56}\equiv 1\pmod{11}$, $(a^{16})^{35}\equiv 1\pmod{17} \implies a^{560}\equiv 1\pmod{561}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) faktorkan $n$; (2) pastikan tak ada faktor kuadrat; (3) periksa $(p-1) \mid (n-1)$ untuk setiap faktor prima $p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi tambahan: $5^{560} \bmod 561 = 1$ dan $2^{560} \bmod 561 = 1$. Latihan: ulangi pembuktian yang sama untuk $1105 = 5 \times 13 \times 17$ (periksa $4, 12, 16$ membagi $1104$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pencacahan bilangan Carmichael di bawah $x$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke kriteria umum Korselt di Bab 6A. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat $\gcd(a,561)=1$ saat menulis pembagian pangkat $a^{560} \equiv 1$.</p>

  </details>

  <details>
  <summary><h3>D. Konstruksi Chernick untuk keluarga Carmichael 3-faktor</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan rumus pembangkit klasik $N_k = (6k+1)(12k+1)(18k+1)$ ketika ketiga faktornya sama-sama prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana merancang sendiri contoh bilangan Carmichael berukuran besar secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bentuk Chernick (1939): $N_k = (6k+1)(12k+1)(18k+1)$.</li><li>Syarat: $6k+1$, $12k+1$, dan $18k+1$ ketiganya bilangan prima.</li><li>Pembuktian aljabar bahwa $6k, 12k, 18k$ membagi $N_k - 1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$N_k - 1 = 1296k^3 + 396k^2 + 36k = 36k(36k^2 + 11k + 1)$, yang jelas habis dibagi $6k$, $12k$, dan $18k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: pilih $k$ positif, cek keprimaan ketiga faktor $6k+1, 12k+1, 18k+1$; jika semua prima, kalikan untuk memperoleh bilangan Carmichael.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $k=1$ menghasilkan $(7)(13)(19) = 1729$; $k=6$ menghasilkan $(37)(73)(109) = 294409$ (keduanya Carmichael). Latihan: uji apakah $k=2$ dan $k=3$ menghasilkan ketiga faktor prima.</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi Chernick untuk lebih dari 3 faktor hanya disebutkan sebagai latihan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan latihan pembangkitan Carmichael di Bab 14. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2–3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $(6k+1)(12k+1)(18k+1)$ untuk sebarang $k$ (mis. $k=2$: $13, 25, 37$) tanpa mengecek bahwa $25$ bukan prima.</p>

  </details>

  <details>
  <summary><h3>E. Teorema Alford-Granville-Pomerance (1994)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan pencapaian bersejarah bahwa terdapat tak berhingga banyaknya bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa masalah bilangan Carmichael tidak akan pernah hilang berapa pun besarnya rentang bilangan yang diuji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Terbukti pada tahun 1994 oleh W. R. Alford, A. Granville, dan C. Pomerance di <em>Annals of Mathematics</em>.</li><li>Batas bawah: untuk $x$ cukup besar, terdapat lebih dari $x^{2/7}$ bilangan Carmichael di bawah $x$.</li><li>Implikasi: uji Fermat tidak memiliki batas atas keamanan mutlak untuk semua bilangan besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema AGP (1994): $C(x) > x^{2/7}$ untuk $x$ cukup besar, sehingga $\lim_{x \to \infty} C(x) = \infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat implikasi konseptual: karena $C(x) \to \infty$, diperlukan uji yang lebih kuat daripada kongruensi Fermat semata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dampak: baik pada $10^{10}$ maupun $10^{1000}$, selalu akan ada bilangan Carmichael baru yang menipu seluruh basis koprima uji Fermat. Latihan: jelaskan mengapa teorema ini memotivasi penggunaan uji Miller-Rabin (Bab 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti analitik AGP menggunakan teori distribusi prima pada barisan aritmetika berada jauh di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup argumen teoretis tentang keterbatasan uji Fermat. <em>Sumber rujukan:</em> Alford, Granville &amp; Pomerance (1994), hlm. 703–722.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bilangan Carmichael hanyalah anomali terbatas yang berhenti muncul di atas $10^6$.</p>

  </details>

  <details>
  <summary><h3>F. Dampak bilangan Carmichael bagi uji Fermat praktis</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa rasio saksi Fermat nol ($w_F(n)=0$) mematahkan jaminan peluang kesalahan pada bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan teori dengan keputusan pemilihan algoritma pengujian pada Bab 7–10.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada komposit non-Carmichael, tiap basis acak koprima memberi peluang deteksi $\ge 1/2$.</li><li>Pada bilangan Carmichael, peluang deteksi dari pangkat Fermat adalah $0$ (kecuali kebetulan $\gcd(a,n)>1$).</li><li>Satu-satunya celah deteksi uji Fermat ialah menemukan faktor lewat $\gcd(a,n)$ — yang sangat kecil peluangnya untuk faktor prima besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan Carmichael $n = p_1 p_2 \cdots p_k$, peluang $a$ acak memberi $\gcd(a,n) > 1$ ialah $1 - \varphi(n)/n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi: bila $n$ memiliki faktor prima besar, mengandalkan $\gcd(a,n)$ tidak praktis; wajib beralih ke uji Euler atau uji prima kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $561 = 3 \times 11 \times 17$, $\varphi(561) = 320$, sehingga peluang $\gcd(a,561)>1$ masih besar ($241/561$); namun untuk Carmichael dengan faktor ratusan digit, peluang itu mendekati nol. Latihan: bandingkan dengan uji kuat pada Bab 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keamanan pembangkitan kunci kriptografi modern (milik Aljabar Buku 35).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju pembuktian ciri struktural di Bab 6. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 1; Rabin (1980), hlm. 129.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mengulang uji Fermat 100 kali dengan basis acak mampu menangkap bilangan Carmichael berukuran besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ciri bilangan Carmichael</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas kriteria Korselt serta konsekuensi-konsekuensi struktural wajib yang dimiliki oleh setiap bilangan Carmichael.</p>

  <details>
  <summary><h3>A. Kriteria Korselt: bebas kuadrat dan keterbagian p-1</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan syarat perlu dan cukup Korselt (1899) untuk mengidentifikasi bilangan Carmichael dari faktorisasinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghemat kerja pembuktian tanpa perlu memeriksa seluruh basis koprima satu per satu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Syarat (i): $n$ bebas kuadrat (<em>squarefree</em>), tidak ada prima $p$ dengan $p^2 \mid n$.</li><li>Syarat (ii): untuk setiap faktor prima $p \mid n$, berlaku $(p-1) \mid (n-1)$.</li><li>Korselt ekuivalen dua arah ($\iff$) dengan definisi bilangan Carmichael.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Korselt (1899): bilangan komposit $n>1$ adalah Carmichael $\iff$ (i) $n$ bebas kuadrat, dan (ii) $\forall p \mid n,\; (p-1) \mid (n-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek: (1) faktorkan $n$; (2) pastikan semua eksponen faktor prima tepat $1$; (3) uji apakah $(p-1)$ membagi $(n-1)$ untuk tiap faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1729 = 7 \times 13 \times 19$ bebas kuadrat, dan $6 \mid 1728$, $12 \mid 1728$, $18 \mid 1728$ &rarr; terbukti Carmichael. Sebaliknya $341 = 11 \times 31$ gagal karena $30 \nmid 340$. Latihan: cek apakah $2821 = 7 \times 13 \times 31$ memenuhi kriteria Korselt.</p>

  <h4>Batas Cakupan</h4>
  <p>Arah 'jika' dibuktikan langsung di sini; rincian CRT penuh dipelajari di rumpun 02.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama latihan Bab 14. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2; Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa $(p-1) \mid (n-1)$ namun lupa memastikan $n$ bebas kuadrat (mis. memeriksa eksponen 2).</p>

  </details>

  <details>
  <summary><h3>B. Bukti sifat wajib ganjil</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa tidak ada satu pun bilangan Carmichael yang genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan teknik pembuktian kontradiksi sederhana menggunakan basis $a = n - 1$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Andaikan $n > 2$ genap adalah Carmichael.</li><li>Karena $\gcd(n-1, n) = 1$, berlaku $(n-1)^{n-1} \equiv 1 \pmod{n}$.</li><li>Padahal $n-1$ ganjil sehingga $(-1)^{n-1} = -1 \not\equiv 1 \pmod{n}$ (kontradiksi).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akibat: setiap bilangan Carmichael memenuhi $n \equiv 1 \pmod{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan kriteria Korselt: bila $n$ genap, $2 \mid n$ sehingga seluruh faktor ganjil $p$ membuat $n-1$ ganjil, sementara $(p-1)$ genap (tak mungkin membagi ganjil).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=66$ atau $n=560$ langsung dapat disingkirkan sebagai bukan Carmichael tanpa faktorisasi. Latihan: tuliskan ulang bukti ganjil murni dari syarat (ii) kriteria Korselt.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sifat paritas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar sifat wajib di Subbab 6C–6E. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari bilangan Carmichael di antara bilangan genap kelipatan 2.</p>

  </details>

  <details>
  <summary><h3>C. Bukti wajib memiliki minimal tiga faktor prima berbeda</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan tidak mungkin ada bilangan Carmichael yang hanya tersusun dari dua faktor prima ($n=pq$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih teknik manipulasi kongruensi dasar $pq - 1 = p(q-1) + (p-1)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Misalkan $n = pq$ dengan $p < q$ prima.</li><li>Dari Korselt: $(q-1) \mid (pq-1)$, padahal $pq-1 = p(q-1) + (p-1)$.</li><li>Akibatnya $(q-1) \mid (p-1)$, kontradiksi karena $0 < p-1 < q-1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akibat: jika $n$ Carmichael, maka $\omega(n) \ge 3$ (minimal 3 faktor prima berbeda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: tulis $n-1$ dalam bentuk kelipatan $(q-1)$ ditambah sisa $(p-1)$, lalu simpulkan kontradiksi ukuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh bilangan semiprima seperti $341 = 11 \times 31$ atau $2047 = 23 \times 89$ mustahil menjadi bilangan Carmichael. Latihan: jelaskan mengapa $n = p^2$ juga langsung gugur dari syarat bebas kuadrat.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi bilangan Carmichael dengan 4, 5, atau lebih faktor tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan kandidat pada soal latihan Bab 14. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji semiprima $n=pq$ untuk mencari bilangan Carmichael.</p>

  </details>

  <details>
  <summary><h3>D. Batas atas faktor prima dan sifat koprima terhadap phi(n)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan dua konsekuensi lanjutan dari kriteria Korselt: setiap faktor $p < \sqrt{n}$ dan $\gcd(n, \varphi(n))=1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkaya pemahaman struktur aritmetika fungsi Euler pada bilangan Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Karena ada minimal 3 faktor prima berbeda, jika $p$ faktor terbesar maka $n = p \cdot q \cdot r > p^2$ bila faktor lain cukup besar — atau tepatnya $\gcd(p_i, p_j - 1) = 1$ untuk semua $i, j$.</li><li>Mengapa $\gcd(n, \varphi(n)) = 1$: jika $p_i \mid (p_j - 1)$ maka $p_i \mid (n-1)$, mustahil karena $p_i \mid n$.</li><li>Implikasi: bilangan dengan $\gcd(n, \varphi(n)) > 1$ (seperti kelipatan 3 dan 7 sekaligus, $3 \mid (7-1)$) tidak pernah Carmichael!</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat wajib: $\gcd(n, \varphi(n)) = 1$ (berarti $n$ tidak dapat dibagi dua prima $p_i, p_j$ sekaligus dengan $p_i \mid (p_j-1)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Filter cepat: untuk menyingkirkan kandidat $n$, cek apakah ada pasangan faktor prima $p_i \mid (p_j - 1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bilangan apa pun yang habis dibagi $21 = 3 \times 7$ tidak mungkin menjadi Carmichael karena $3 \mid (7-1)=6$. Latihan: tunjukkan mengapa tidak ada bilangan Carmichael yang habis dibagi $15 = 3 \times 5$? (Cek: $3 \nmid 4$ dan $5 \nmid 2$, jadi $15$ tidak dilarang — buktinya $645$ atau $2465$ habis dibagi $5$ dan $561$ habis dibagi $3$!).</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan penuh fungsi $\varphi(n)$ berada di rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung sifat Carmichael ke Bab 7 (uji Euler). <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $n$ habis dibagi $3$ dan $11$ selalu gagal (padahal $3 \nmid 10$ dan $11 \nmid 2$, buktinya $561$).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan sifat fungsi Carmichael lambda(n)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas fungsi eksponen universal $\lambda(n)$ untuk merangkum kriteria Korselt dalam satu baris.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi perspektif aljabar modern yang bersih terhadap definisi bilangan Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\lambda(n)$ adalah KPK dari $(p_i - 1)$ untuk bilangan bebas kuadrat $n = p_1\cdots p_k$.</li><li>Syarat Korselt $(p_i-1) \mid (n-1)$ untuk semua $i$ tepat setara dengan $\lambda(n) \mid (n-1)$.</li><li>Contoh perhitungan $\lambda(561) = \operatorname{kpk}(2, 10, 16) = 80$ dan $80 \mid 560$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n$ bebas kuadrat: $n$ Carmichael $\iff \lambda(n) \mid (n-1)$, di mana $\lambda(n) = \operatorname{kpk}(p_1-1, \dots, p_k-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftar semua $p_i - 1$; (2) hitung KPK-nya untuk memperoleh $\lambda(n)$; (3) uji apakah $\lambda(n)$ membagi $n-1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1105 = 5 \times 13 \times 17 \implies \lambda(1105) = \operatorname{kpk}(4, 12, 16) = 48$, dan $1104 / 48 = 23$ (habis!). Latihan: hitung $\lambda(1729)$ dan buktikan membagi $1728$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi lengkap $\lambda(n)$ untuk pangkat prima $p^e$ dipelajari pada rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat efisiensi pengerjaan soal latihan Bab 14. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi Euler $\varphi(n)$ alih-alih $\lambda(n)$ saat mengecek syarat bagi $n-1$.</p>

  </details>

  <details>
  <summary><h3>F. Contoh penyaringan cepat kandidat Carmichael</h3></summary>

  <p><strong>Catatan:</strong> Mempraktikkan gabungan seluruh filter Bab 6A–6E untuk memutuskan dengan cepat apakah suatu bilangan terfaktor adalah Carmichael.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kecepatan audit manual tanpa terjebak perhitungan pangkat panjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Filter 1: ganjil &amp; komposit?</li><li>Filter 2: bebas kuadrat &amp; minimal 3 faktor prima?</li><li>Filter 3: $\lambda(n) \mid (n-1)$?</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika salah satu dari ketiga filter bernilai <code>TIDAK</code>, kandidat langsung gugur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan secara berurutan dari filter termurah ke termahal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $n = 2465 = 5 \times 17 \times 29$: ganjil, bebas kuadrat, 3 faktor; $\lambda = \operatorname{kpk}(4, 16, 28) = 112$, dan $2464 / 112 = 22$ &rarr; ya, Carmichael! Latihan: saring $n = 105 = 3 \times 5 \times 7$ dengan ketiga filter tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bilangan yang faktorisasinya diberikan atau mudah dicari.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum pindah ke uji yang lebih kuat di Bab 7–8. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2–3.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung pangkat modular pada basis 2 sebelum memeriksa apakah kandidat bebas kuadrat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Euler dan kriteria terkait</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penguatan pertama di atas uji Fermat melalui pangkat setengah $a^{(n-1)/2} \bmod n$ dan Teorema Euler.</p>

  <details>
  <summary><h3>A. Teorema Euler sebagai perluasan Teorema Kecil Fermat</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan generalisasi $a^{\varphi(n)} \equiv 1 \pmod{n}$ untuk sebarang modulus $n > 1$ dengan $\gcd(a,n)=1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa Teorema Euler membutuhkan $\varphi(n)$ sehingga tidak langsung menjadi uji keprimaan tanpa faktorisasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pernyataan Teorema Euler: $\gcd(a,n)=1 \implies a^{\varphi(n)} \equiv 1 \pmod{n}$.</li><li>Untuk $n=p$ prima, $\varphi(p) = p-1$ sehingga kembali menjadi Fermat.</li><li>Kaitan konseptual mengapa pangkat $n-1$ gagal jika tidak sama dengan kelipatan $\lambda(n)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n$ komposit, lazimnya $\varphi(n) < n-1$ dan nilai $\varphi(n)$ sukar dihitung tanpa mengetahui faktor prima $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan: pada $n=15$, $\varphi(15)=8$, sehingga $2^8 \equiv 1 \pmod{15}$ pasti berlaku, sementara $2^{14} \equiv 4 \pmod{15}$ mengungkap kekompositan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=341$, $\varphi(341)=300$ sehingga $a^{300} \equiv 1 \pmod{341}$ untuk semua $a$ koprima, namun untuk $a=3$, $3^{340} \equiv 56 \not\equiv 1$. Latihan: hitung $\varphi(91)$ dan bandingkan dengan $91-1=90$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi Euler pada kriptografi RSA dibahas terpisah di Aljabar Buku 35.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pembeda bagi uji Fermat dan uji setengah pangkat. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka $\varphi(n)$ mudah dihitung langsung dari $n$ untuk bilangan ratusan digit.</p>

  </details>

  <details>
  <summary><h3>B. Akar kuadrat dari satu modulo prima (prinsip uji Euler)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fakta kunci bahwa pada modulo prima ganjil $p$, hanya $1$ dan $-1$ yang memiliki kuadrat kongruen $1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana membelah eksponen $n-1$ menjadi $(n-1)/2$ menambah ketajaman deteksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $p$ prima ganjil, persamaan $x^2 \equiv 1 \pmod{p}$ tepat memiliki dua solusi: $x \equiv \pm 1 \pmod{p}$.</li><li>Akibatnya $a^{(p-1)/2} \equiv \pm 1 \pmod{p}$ selalu berlaku bila $p$ prima.</li><li>Pada bilangan komposit, bisa muncul akar kuadrat non-trivial (mis. $32^2 \equiv 1 \pmod{341}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n$ ganjil dan $\gcd(a,n)=1$: jika $a^{(n-1)/2} \not\equiv \pm 1 \pmod{n}$, maka $n$ pasti komposit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan $n$ ganjil dan $\gcd(a,n)=1$; (2) hitung $u = a^{(n-1)/2} \bmod n$; (3) jika $u \notin \{1, n-1\}$, laporkan komposit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=9$ dan $a=8$, uji Fermat gagal ($8^8 \equiv 1 \pmod 9$) namun uji setengah pangkat memberi $8^4 \equiv 1$; coba pada $n=15, a=4$: $4^7 \equiv 4 \notin \{1, 14\} \pmod{15}$ &rarr; komposit! Latihan: hitung $2^{45} \bmod 91$.</p>

  <h4>Batas Cakupan</h4>
  <p>Simbol Legendre/Jacobi dan uji Euler-Jacobi (Solovay-Strassen) menjadi milik rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah antara langsung menuju uji prima kuat Bab 8. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima nilai sisa seperti $u = 4$ sebagai lolos uji hanya karena $4^2 \equiv 1 \pmod{15}$.</p>

  </details>

  <details>
  <summary><h3>C. Uji Euler pada pseudoprime 341 dan Carmichael 561</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan kasus ketika $a^{(n-1)/2}$ sendiri masih menghasilkan $1$, sehingga dibutuhkan pengulangan pembagian 2 (Bab 8).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa uji satu kali bagi dua saja belum selalu menangkap $341$ atau $561$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk $n=341, a=2$: $2^{170} \equiv 1 \pmod{341}$ (lolos!).</li><li>Untuk $n=561, a=2$: $2^{280} \equiv 1 \pmod{561}$ (lolos!).</li><li>Pentingnya terus membagi eksponen dengan 2 selama masih genap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai terverifikasi: $2^{170} \bmod 341 = 1$ dan $2^{280} \bmod 561 = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: bila $(n-1)/2$ masih genap, kita belum melihat seluruh rantai akar kuadrat menuju eksponen ganjil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $341$, $2^{170} \equiv 1$ padahal bila dibagi 2 sekali lagi menjadi $2^{85} \equiv 32 \notin \{1, 340\}$, kekompositan $341$ langsung terbongkar. Latihan: periksa apakah $280$ masih dapat dibagi 2 berapa kali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke perhitungan simbol Jacobi (rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi motivasi kuat bagi definisi uji prima kuat di Bab 8. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa setelah satu kali $a^{(n-1)/2} \equiv 1$ padahal eksponen masih genap.</p>

  </details>

  <details>
  <summary><h3>D. Batas cakupan uji Euler sederhana versus Euler-Jacobi</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan secara tegas uji $a^{(n-1)/2} \equiv \pm 1$ yang dibahas di sini dari kriteria $a^{(n-1)/2} \equiv (a/n)$ di rumpun 04.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga disiplin batas antar-rumpun sambil tetap memberi peta lengkap kepada pembaca.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Uji setengah pangkat dasar (Buku 05): hanya mengecek apakah hasilnya $\in \{1, -1\}$.</li><li>Uji Euler-Jacobi / Solovay-Strassen (Rumpun 04): mencocokkan tanda $+1/-1$ dengan simbol Jacobi $\left(\frac{a}{n}\right)$.</li><li>Keunggulan uji Solovay-Strassen: tidak memiliki 'bilangan Carmichael' yang kebal semua basis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan syarat: $\pm 1$ (Buku 05) vs $\left(\frac{a}{n}\right) \pmod{n}$ (Rumpun 04).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan buku ini untuk memahami mekanisme pembelahan eksponen; lanjutkan ke rumpun 04 bila memerlukan simbol kuadratik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^{170} \equiv 1 \pmod{341}$ lolos cek $\pm 1$ dasar, sementara evaluasi simbol Jacobi di rumpun 04 dapat mendeteksi ketidakcocokan tandanya. Latihan: sebutkan alasan praktis mempelajari uji Miller-Rabin langsung pada Bab 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian sifat dan hukum timbal balik kuadratik sepenuhnya milik rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 05 dengan rumpun 04. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira uji $a^{(n-1)/2} \equiv \pm 1$ sudah sama kuatnya dengan uji Solovay-Strassen.</p>

  </details>

  <details>
  <summary><h3>E. Efek membandingkan basis ganda pada uji Euler</h3></summary>

  <p><strong>Catatan:</strong> Mengamati peningkatan penyaringan saat beberapa basis diterapkan pada uji setengah pangkat dasar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempersiapkan transisi ke peluang salah simpul di Bab 9.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Walau beberapa bilangan lolos pada satu basis, mengganti basis memperbesar peluang menemukan saksi non-trivial.</li><li>Pada bilangan Carmichael tertentu, uji setengah pangkat berhasil menangkap faktor yang lolos uji Fermat.</li><li>Pembuktian penuh batas peluang $1/4$ akan dirangkai lewat uji kuat di Bab 8–9.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap akar kuadrat non-trivial $x$ dengan $x^2 \equiv 1 \pmod{n}$ langsung menghasilkan faktor sejati via $\gcd(x-1, n)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tindakan bonus: bila menemukan $x \not\equiv \pm 1$ dengan $x^2 \equiv 1 \pmod{n}$, hitung $\gcd(x-1, n)$ untuk melihat faktor pembentuk $n$!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $341$, $2^{85} \equiv 32$ memenuhi $32^2 \equiv 1 \pmod{341}$, dan $\gcd(32-1, 341) = \gcd(31, 341) = 31$ langsung mengungkap faktor $31$! Latihan: hitung $\gcd(67-1, 561)$ dari rantai uji kuat $561$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pemfaktoran lengkap seperti Quadratic Sieve.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan membuka pintu ke Bab 8 (Uji prima kuat). <em>Sumber rujukan:</em> Rabin (1980), hlm. 130; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kesempatan memeriksa $\gcd(x-1, n)$ saat menemukan akar kuadrat non-trivial dari 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Uji prima kuat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas uji prima kuat (Miller-Rabin) yang menyempurnakan uji Fermat dan Euler dengan memeriksa seluruh rantai kuadrat berulang.</p>

  <details>
  <summary><h3>A. Dekomposisi n - 1 = d kali 2^s</h3></summary>

  <p><strong>Catatan:</strong> Melatih langkah pembuka uji prima kuat: memisahkan faktor $2$ sebanyak mungkin dari bilangan genap $n - 1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan representasi $n-1 = 2^s d$ dengan $d$ ganjil akurat sebelum menghitung pangkat awal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk setiap $n > 2$ ganjil, $n-1$ genap sehingga dapat ditulis unik $n-1 = 2^s d$, $s \ge 1$, $d$ ganjil.</li><li>Cara memperolehnya: bagi $n-1$ dengan $2$ berulang kali sampai hasilnya ganjil.</li><li>Nilai $s$ menentukan panjang maksimum rantai pengkuadratan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$n - 1 = 2^s \cdot d$, dengan $s \in \mathbb{Z}^+$ dan $d \equiv 1 \pmod{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: set $d = n-1, s = 0$; selama $d$ genap, lakukan $d = d/2$ dan $s = s+1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=341$, $n-1 = 340 = 4 \times 85 = 2^2 \cdot 85$ ($s=2, d=85$). Untuk $n=561$, $n-1 = 560 = 16 \times 35 = 2^4 \cdot 35$ ($s=4, d=35$). Latihan: dekomposisi $n=2047$ dan $n=1729$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya untuk $n > 2$ ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama algoritma Bab 8B. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi habis seluruh faktor $2$ sehingga nilai $d$ masih genap.</p>

  </details>

  <details>
  <summary><h3>B. Aturan lolos uji prima kuat (strong probable prime)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan dua kondisi lolos uji Miller-Rabin untuk satu basis $a$ terhadap $n$ ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara jelas kapan basis $a$ menjadi saksi kuat versus pembohong kuat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Hitung $x_0 = a^d \bmod n$, lalu kuadratkan berulang $x_{i} = x_{i-1}^2 \bmod n$ untuk $i = 1, \dots, s-1$.</li><li>$n$ lolos (<em>strong probable prime</em> basis $a$, $spsp(a)$) jika $x_0 \equiv 1 \pmod{n}$, atau terdapat $0 \le i \le s-1$ sehingga $x_i \equiv -1 \pmod{n}$.</li><li>Jika kedua kondisi gagal, $a$ adalah saksi kuat (<em>strong witness</em>) dan $n$ pasti komposit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$n \in spsp(a) \iff a^d \equiv 1 \pmod{n} \text{ atau } \exists r \in \{0,\dots,s-1\},\; a^{2^r d} \equiv -1 \pmod{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tulis $n-1 = 2^s d$; (2) hitung $x = a^d \bmod n$; (3) jika $x=1$ atau $x=n-1$, lolos; (4) ulangi $s-1$ kali: $x = x^2 \bmod n$, jika $x=n-1$, lolos; (5) jika keluar loop, komposit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=341, a=2$ ($s=2, d=85$): $x_0 = 2^{85} \bmod 341 = 32$ (bukan 1 atau 340); $x_1 = 32^2 \bmod 341 = 1$ (bukan 340!). Karena tidak pernah menyentuh $340$, $341$ terbukti <strong>komposit</strong>! Latihan: periksa $n=2047$ dengan $a=2$ ($2046=2^1\cdot 1023$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian batas hipotesis Riemann (uji Miller deterministik) secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memperbaiki kelemahan Bab 7C pada pseudoprime 341. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131–133; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan lolos saat menemukan $x_1 = 1$ padahal nilai sebelumnya bukan $-1 \pmod{n}$.</p>

  </details>

  <details>
  <summary><h3>C. Mengungkap bilangan Carmichael 561 dengan uji kuat</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan secara konkret bagaimana bilangan Carmichael terkecil langsung gugur pada basis 2 di uji prima kuat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keunggulan drastis uji Miller-Rabin dibanding uji Fermat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$n=561$, $n-1 = 560 = 2^4 \cdot 35$ ($s=4, d=35$).</li><li>Rantai nilai basis 2 modulo 561: $2^{35} \equiv 263$, $2^{70} \equiv 166$, $2^{140} \equiv 67$, $2^{280} \equiv 1$.</li><li>Tidak ada satu pun suku yang bernilai $1$ di awal atau $560$ di sepanjang rantai!</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bonus: dari $67^2 \equiv 1 \pmod{561}$, $\gcd(67-1, 561) = \gcd(66, 561) = 33 = 3 \times 11$ mengungkap faktorisasi $561$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan urutan: selalu periksa apakah $x_i \equiv n-1$ sebelum menaikkan kuadrat berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena rantai $[263, 166, 67, 1]$ melompat langsung ke $1$ tanpa melewati $560$, $561$ langsung terbongkar komposit oleh basis 2. Latihan: periksa $n=561$ pada basis lain, atau hitung $263^2 \bmod 561$ untuk verifikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membedah contoh manual; implementasi besar menggunakan pustaka aritmetika multipresisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab keterbatasan Bab 5F secara langsung. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131–133.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa uji Fermat gagal pada 561 tetapi uji Miller-Rabin langsung berhasil pada basis 2.</p>

  </details>

  <details>
  <summary><h3>D. Pseudoprime kuat basis dua (contoh 2047)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa uji kuat pun masih memiliki pengecualian langka, yakni <em>strong pseudoprime</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan sifat probabilistik (bukan mutlak) bila hanya satu basis digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pseudoprime kuat terkecil basis 2 adalah $2047 = 23 \times 89$.</li><li>$2046 = 2^1 \cdot 1023$; karena $2^{11} = 2048 \equiv 1 \pmod{2047}$ dan $11 \mid 1023$, maka $2^{1023} \equiv 1 \pmod{2047}$.</li><li>Basis 3 segera membongkar $2047$ sebagai komposit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi: $n \in spsp(a)$. Nilai awal $spsp(2)$: $2047, 3277, 4033, \dots$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: bila lolos $spsp(2)$, ulangi uji kuat dengan basis 3, 5, dan seterusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2047 = 23 \times 89$ lolos uji kuat basis 2 pada langkah pertama ($x_0 = 2^{1023} \equiv 1 \pmod{2047}$), sehingga jauh lebih langka daripada $341$. Latihan: buktikan $11 \mid 1023$ secara aritmetika.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan daftar panjang semua $spsp(2)$ hingga $10^{18}$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis peluang galat Bab 9. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira uji Miller-Rabin basis 2 saja sudah deterministik 100% tanpa pengecualian.</p>

  </details>

  <details>
  <summary><h3>E. Teorema Rabin: paling banyak 1/4 basis adalah pembohong kuat</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan hasil paling terkenal bahwa tidak ada lagi analog bilangan Carmichael pada uji prima kuat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi jaminan matematis batas atas peluang gagal pada setiap bilangan komposit ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk setiap bilangan komposit ganjil $n > 9$, banyaknya pembohong kuat di $\{1,\dots,n-1\}$ tidak pernah melebihi $(n-1)/4$ (Rabin, 1980).</li><li>Secara tegas: paling sedikit $3/4$ basis merupakan saksi kuat.</li><li>Pengecualian praktis: $n=9$ hanya memiliki $a=1, 8$ ($2/8 = 1/4$) sebagai pembohong kuat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Rabin (1980): untuk komposit ganjil $n$, $|L_{MR}(n)| \le \frac{1}{4}\varphi(n) < \frac{n-1}{4}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Makna praktis: satu kali uji kuat dengan basis acak memberi peluang salah maksimum $25\%$, dan dapat ditekan eksponensial lewat pengulangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan pada bilangan Carmichael $561$ yang kebal 100% di uji Fermat, minimal $75\%$ basis koprimanya justru menjadi saksi kuat di uji Miller-Rabin! Latihan: hitung batas atas peluang salah setelah $k=5$ basis independen: $(1/4)^5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh menggunakan teori grup siklik dan CRT diringkas dalam literatur rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan Bab 9. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131–134; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka batas $1/4$ merupakan peluang tipikal rata-rata (padahal itu adalah batas <em>terburuk</em>!).</p>

  </details>

  <details>
  <summary><h3>F. Hubungan berjenjang: kuat imply Euler imply Fermat</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan inklusi tegas antar-tiga himpunan pseudoprime untuk satu basis yang sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi gambaran menyeluruh mengapa setiap peningkatan uji selalu mempersempit himpunan pengecoh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap pseudoprime kuat basis $a$ pasti pseudoprime Euler dasar basis $a$.</li><li>Setiap pseudoprime Euler dasar basis $a$ pasti pseudoprime Fermat basis $a$.</li><li>Kebalikannya tidak berlaku (mis. $341$ ada di Fermat &amp; Euler dasar basis 2, tetapi tidak di kuat).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inklusi himpunan: $spsp(a) \subset epsp_{\text{dasar}}(a) \subset psp(a)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kekuatan: Uji Kuat (Miller-Rabin) $\succ$ Uji Euler dasar $\succ$ Uji Fermat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh posisi pada basis 2: $341$ (lolos Fermat &amp; Euler dasar, gagal kuat); $2047$ (lolos ketiganya). Latihan: tempatkan $n=561$ pada diagram Venn tiga himpunan tersebut untuk basis 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pseudoprime Lucas atau Baillie-PSW (ranah Ilmu Komputer).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju analisis peluang Bab 9. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan kekuatan dengan menganggap lolos Fermat berarti otomatis lolos uji kuat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Peluang salah simpul pada uji berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perhitungan batas peluang kesalahan satu sisi ketika uji kuat diulang dengan $k$ basis acak independen.</p>

  <details>
  <summary><h3>A. Pengulangan independen dan peluruhan eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan rumus $(1/4)^k$ sebagai batas atas peluang bilangan komposit lolos $k$ ronde uji Miller-Rabin independen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan betapa cepatnya peluang salah menyusut seiring bertambahnya $k$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Satu ronde gagal paling besar dengan peluang $1/4$.</li><li>Dua ronde independen: $(1/4)^2 = 1/16 = 6,25\%$.</li><li>Lima ronde: $(1/4)^5 = 1/1024 < 0,1\%$; dua puluh ronde: $4^{-20} \approx 9,09 \times 10^{-13}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas peluang salah terburuk: $P(\text{lolos } k \text{ ronde} \mid n \text{ komposit}) \le 4^{-k}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan toleransi salah $\epsilon$; (2) selesaikan $4^{-k} \le \epsilon$; (3) ambil $k = \lceil -\log_4 \epsilon \rceil = \lceil \frac{1}{2}(-\log_2 \epsilon) \rceil$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menekan batas atas peluang salah di bawah $10^{-6}$, cukup gunakan $k = 10$ ronde karena $4^{-10} = 1/1.048.576 \approx 9,54 \times 10^{-7} < 10^{-6}$. Latihan: hitung $k$ minimum agar $4^{-k} \le 10^{-9}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis rata-rata Damgård-Landrock-Pomerance (yang jauh lebih kecil dari $4^{-k}$) hanya disebut sebagai catatan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Teorema Rabin Bab 8E. <em>Sumber rujukan:</em> Rabin (1980), hlm. 133; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan jumlah ronde dengan $1/4$ secara linear ($k \cdot 1/4$) alih-alih memangkatkannya.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa pengulangan tak bisa dilakukan tanpa batas pada uji Fermat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan perbedaan tajam antara mengulang uji kuat vs mengulang uji Fermat saat berhadapan dengan bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingat kembali bahwa $w_F(n)=0$ membuat rumus peluruhan $(1/2)^k$ hancur total.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk komposit biasa: uji Fermat berulang meluruh paling buruk $(1/2)^k$.</li><li>Untuk bilangan Carmichael: $(1)^k = 1$ (tidak pernah meluruh!).</li><li>Inilah alasan uji Miller-Rabin menjadi standar alih-alih Fermat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan batas terburuk: Fermat $= 1^k = 1$ (karena Carmichael); Miller-Rabin $\le (1/4)^k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah tidak ada keluarga pengecoh absolut sebelum menerapkan aturan perkalian peluang independen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 50 ronde uji Fermat pada bilangan Carmichael besar tetap memberi peluang salah hampir $100\%$, sedangkan 50 ronde uji Miller-Rabin memberi peluang salah $\le 4^{-50} < 10^{-30}$. Latihan: hitung selisih $k$ yang dibutuhkan antara $(1/2)^k$ dan $(1/4)^k$ untuk target $10^{-6}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Solovay-Strassen berbasis Jacobi secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan Bab 5F dengan Bab 9A. <em>Sumber rujukan:</em> Rabin (1980), hlm. 129–133.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $(1/2)^k$ pada uji Fermat tanpa menyisipkan peringatan bilangan Carmichael.</p>

  </details>

  <details>
  <summary><h3>C. Independensi pemilihan basis dan risiko basis tetap</h3></summary>

  <p><strong>Catatan:</strong> Membedakan peluang salah dengan basis acak murni dari pengujian menggunakan himpunan basis tetap (mis. $\{2,3,5,7\}$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ada bilangan komposit tertentu yang memang dirancang untuk mengecoh basis tetap kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Rumus $4^{-k}$ berlaku jika basis $a_1, \dots, a_k$ dipilih acak seragam dan independen.</li><li>Untuk basis tetap kecil $\{2, 3, 5\}$, ada bilangan komposit spesifik yang diketahui lolos ketiganya (mis. $25.326.001$).</li><li>Di rentang kecil tertentu, himpunan basis tetap kecil bisa deterministik bila terverifikasi habis!</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh terkenal: uji kuat basis $\{2, 3\}$ deterministik untuk semua $n < 1.373.653$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: jika $n$ berada di bawah batas terverifikasi literatur, basis tetap kecil dapat dipakai deterministik; bila di atas batas itu, gunakan basis acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menguji bilangan 6 digit ($n < 10^6$), cukup menguji kuat basis $2$ dan $3$ karena pseudoprime kuat pertama untuk keduanya adalah $1.373.653$. Latihan: jelaskan kapan basis tetap tidak lagi aman.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel batas deterministik penuh untuk 64-bit dibahas pada literatur Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan Bab 10 dan kajian kasus Bab 18. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan basis tetap $\{2, 3\}$ untuk bilangan sangat besar sambil mengklaim peluang salah $1/16$.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari salah tafsir peluang bersyarat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan perbedaan antara $P(\text{lolos} \mid n \text{ komposit})$ dan $P(n \text{ komposit} \mid \text{lolos})$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian nalar probabilitas agar tidak terjebak kekeliruan pembalikan syarat (<em>fallacy of the transposed conditional</em>).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Batas $4^{-k}$ adalah peluang lolos <em>bila diketahui $n$ komposit</em>.</li><li>Peluang sebuah bilangan yang lolos ternyata komposit juga dipengaruhi oleh seberapa sering bilangan prima muncul (prior, $\approx 1/\ln n$).</li><li>Untuk $k$ cukup besar, $4^{-k}$ jauh mengalahkan kelangkaan prima sehingga tetap sangat meyakinkan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Bayes kualitatif: makin besar $k$, makin dominan faktor $4^{-k}$ dalam menekan peluang salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pernyataan dengan presisi: 'Bila $n$ komposit, peluangnya lolos $k$ uji acak independen paling banyak $4^{-k}$.'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bilangan 100 digit, kepadatan prima sekitar $1/230$, namun dengan $k=20$ ronde ($4^{-20} < 10^{-12}$), peluang lolos komposit jauh lebih kecil daripada $1/230$. Latihan: perbaiki kalimat 'bilangan ini memiliki peluang 99% prima' agar selaras definisi batas $4^{-k}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan posterior Bayes lengkap berada pada rumpun Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 16 (Menaksir risiko salah simpul). <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca $4^{-k}$ sebagai probabilitas langsung bahwa bilangan tertentu yang telah lolos adalah komposit.</p>

  </details>

  <details>
  <summary><h3>E. Memilih nilai k sesuai tingkat risiko aplikasi</h3></summary>

  <p><strong>Catatan:</strong> Memberi pedoman praktis memilih jumlah pengulangan $k$ berdasarkan konteks penggunaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan biaya komputasi dan toleransi risiko salah simpul.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan/eksplorasi cepat: $k = 3$ s.d. $5$ ronde.</li><li>Validasi umum komputasi ilmiah: $k = 10$ s.d. $15$ ronde ($4^{-15} < 10^{-9}$).</li><li>Kriptografi/risiko sangat tinggi: biasanya $k \ge 40$ atau dipadukan uji lain.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya waktu tumbuh linear $O(k \log n)$, sedangkan keamanan membaik eksponensial $4^{-k}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: tetapkan batas galat dapat diterima $\epsilon$, hitung $k$, lalu evaluasi apakah waktu eksekusi masih sangat singkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaikkan $k$ dari $10$ ke $20$ hanya menggandakan waktu hitung 2 kali lipat, tetapi memangkas batas atas salah simpul satu juta kali lipat! Latihan: tentukan nilai $k$ untuk target $\epsilon = 10^{-12}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar FIPS 186-5 untuk pembangkitan kunci tidak dirinci pada buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar ke perbandingan menyeluruh Bab 10. <em>Sumber rujukan:</em> Rabin (1980), hlm. 133; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hanya $k=1$ pada aplikasi sensitif hanya demi menghemat beberapa milidetik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Membandingkan beberapa uji</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyandingkan empat strategi pengujian (pembagian coba, Fermat, Euler dasar, dan uji kuat Miller-Rabin) dari segi kecepatan, pengecoh, dan keandalan.</p>

  <details>
  <summary><h3>A. Matriks perbandingan kecepatan dan akurasi</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan perbandingan langsung empat metode uji keprimaan dasar berdasarkan kompleksitas dan tingkat kepastian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca memilih alat terbaik untuk rentang ukuran bilangan tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pembagian coba: $O(\sqrt{n})$, pasti benar (deterministik), hanya praktis untuk $n$ kecil.</li><li>Uji Fermat: $O(\log n)$, ada pengecoh absolut (Carmichael).</li><li>Uji kuat Miller-Rabin: $O(k \log n)$, batas salah $\le 4^{-k}$ untuk semua komposit ganjil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria perbandingan: <code>Metode</code> | <code>Kecepatan</code> | <code>Pengecoh Terburuk</code> | <code>Kepastian Prima</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pembagian coba untuk $n$ sangat kecil; gunakan uji kuat Miller-Rabin (atau gabungan saringan prima kecil + Miller-Rabin) untuk $n$ besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memeriksa $n = 997$, pembagian coba hingga $\sqrt{997} \approx 31$ cukup 11 bilangan prima. Untuk $n$ 30 digit, hanya uji probabilistik yang layak. Latihan: susun rekomendasi metode untuk $n=10^4$ dan $n=10^{20}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan AKS atau ECPP secara teknis (cabang Ilmu Komputer).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–9. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4–3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pembagian coba tetap realistis untuk bilangan 50 digit dengan komputer modern.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa saringan faktor prima kecil sangat membantu</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan keuntungan menggabungkan pembagian coba prima kecil (2, 3, 5, 7, ...) sebelum menjalankan uji Fermat/Miller-Rabin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghemat waktu karena sebagian besar bilangan acak langsung gugur pada pembagi kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setengah bilangan acak habis dibagi 2; sepertiga sisanya habis dibagi 3.</li><li>Saringan hingga 100 langsung menangkap mayoritas bilangan komposit tanpa pangkat modular.</li><li>Bilangan yang lolos baru dilanjutkan ke uji kuat Miller-Rabin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi bilangan yang tidak habis dibagi prima $2, 3, 5, 7$ hanyalah $\frac{1}{2}\cdot\frac{2}{3}\cdot\frac{4}{5}\cdot\frac{6}{7} = \frac{48}{210} \approx 22,9\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pipeline praktis: (1) saring faktor prima kecil; (2) bila tidak ada faktor, jalankan Miller-Rabin $k$ ronde.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji $n=561$, saringan pembagian coba oleh $3$ langsung menangkapnya pada langkah kedua sebelum satu pun pangkat modular dihitung. Latihan: hitung proporsi bilangan acak yang lolos saringan prima $\{2, 3, 5\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian saringan Eratosthenes dipelajari pada rumpun 01 awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi strategi kerja utama pada Bab 15 dan Bab 18. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan uji Miller-Rabin 20 ronde pada bilangan genap atau kelipatan 5.</p>

  </details>

  <details>
  <summary><h3>C. Uji Fermat versus uji kuat pada bilangan Carmichael</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan perilaku kedua uji secara berhadap-hadapan terhadap $561, 1105,$ dan $1729$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempertegas alasan mengapa uji Fermat saja tidak memadai pada teori dan praktik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada $561, 1105, 1729$: uji Fermat meloloskan semua basis koprima.</li><li>Uji kuat Miller-Rabin mengungkap ketiga bilangan sebagai komposit dengan peluang $\ge 75\%$ per basis.</li><li>Uji kuat hanya menambah pemeriksaan rantai pengkuadratan dengan biaya waktu hampir sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya komputasi uji kuat hampir identik dengan uji Fermat karena keduanya menghitung paling banyak $O(\log n)$ perkalian modular.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan: tidak ada alasan efisiensi kuat untuk memilih uji Fermat mentah bila uji Miller-Rabin sudah tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sama-sama memakai basis 2 pada $561$, uji Fermat menghasilkan $1$ (terkecoh), sedangkan uji kuat menghasilkan $[263, 166, 67, 1]$ (berhasil mendeteksi komposit). Latihan: jelaskan perbedaan jumlah perkalian modular keduanya untuk $561$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus komparatif konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan hasil Bab 8C. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131–133.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghindari uji Miller-Rabin karena mengira jauh lebih lambat dari uji Fermat.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari bias pembandingan tunggal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan dua uji berbeda yang sama-sama lolos tetap memiliki keterbatasan serupa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendorong pemilihan uji yang saling melengkapi alih-alih mengulang varian setara.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Uji Fermat basis 2 + uji Euler dasar basis 2 tidak saling memperkuat secara signifikan.</li><li>Menggabungkan saringan prima kecil + Miller-Rabin multi-basis jauh lebih tangguh.</li><li>Pemahaman bahwa kepastian mutlak membutuhkan metode pembuktian khusus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai tambah = independensi mekanisme deteksi antar-uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi: sebelum menambah tahap baru, tanyakan 'apakah pengecoh tahap pertama otomatis mengecoh tahap kedua?'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji $n=2047$ dengan Fermat basis 2 lalu Euler dasar basis 2 akan sama-sama gagal karena $spsp(2) \subset epsp_{\text{dasar}}(2) \subset psp(2)$. Latihan: usulkan kombinasi uji berbeda yang langsung menangkap $2047$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Baillie-PSW (Lucas) secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel uji Bab 11. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menjalankan Fermat + Euler pada basis yang sama menggandakan keamanan pengujian.</p>

  </details>

  <details>
  <summary><h3>E. Alur keputusan memilih uji yang paling efisien</h3></summary>

  <p><strong>Catatan:</strong> Merangkum pohon keputusan praktis untuk memilih uji berdasarkan ukuran dan konteks bilangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi pegangan cepat yang langsung dapat dipakai pembaca pada Bab 15 dan Bab 18.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$n$ kecil ($<10^4$): pembagian coba prima hingga $\sqrt{n}$.</li><li>$n$ menengah/eksplorasi: saringan kecil + Miller-Rabin basis $\{2,3\}$ atau $k=5$.</li><li>$n$ besar: saringan kecil + Miller-Rabin $k \ge 15$–$40$ basis acak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan sederhana: pilih metode tercepat yang menjamin tingkat kesalahan di bawah toleransi masalah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti alur: cek paritas/prima kecil &rarr; periksa batas ukuran $n$ &rarr; jalankan uji sesuai cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menyaring daftar bilangan 5 digit di kertas, pembagian coba hingga $\sqrt{n}$ lebih hemat tenaga dibanding pangkat modular besar; untuk bilangan 15 digit, Miller-Rabin jelas menang. Latihan: pilih alur paling hemat untuk daftar berisi $101, 341, 2047$, dan $10^9+7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi perangkat keras SIMD atau GPU.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju tabel referensi Bab 11. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji probabilistik untuk memeriksa apakah $n=49$ prima padahal pembagi 7 terlihat seketika.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel uji dan kelemahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan tabel rujukan ringkas perbandingan uji, daftar bilangan pengecoh ikonik, serta checklist evaluasi hasil pengujian.</p>

  <details>
  <summary><h3>A. Tabel ringkas empat uji keprimaan dasar</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan syarat masuk, kriteria lolos, pengecoh utama, dan kompleksitas dalam satu matriks terstruktur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memudahkan pembaca memverifikasi langkah setiap uji saat mengerjakan latihan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pembagian coba, Fermat, Euler dasar, dan Uji Kuat Miller-Rabin.</li><li>Kolom syarat koprima, keluaran pasti, dan kelemahan khas.</li><li>Catatan kapan hasil harus disebut 'mungkin prima'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur tabel: <code>Uji</code> | <code>Kondisi Lolos</code> | <code>Pengecoh Terkecil (a=2)</code> | <code>Batas Salah</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk tabel ini sebelum memilih rumus kongruensi agar tidak tertukar syarat lolos antar-uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: Uji Fermat ($a=2$) | $2^{n-1}\equiv 1 \pmod n$ | $341$ | $1$ (Carmichael). Uji Kuat ($a=2$) | $2^d\equiv 1$ atau $2^{2^r d}\equiv -1$ | $2047$ | $\le 1/4$ per basis acak. Latihan: lengkapi baris untuk pembagian coba.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan uji berbasis kurva eliptik (ECPP).</p>

  <h4>Keterkaitan</h4>
  <p>Meringkas Bab 1–10. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4–3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip batas salah $1/4$ untuk uji Fermat biasa.</p>

  </details>

  <details>
  <summary><h3>B. Tabel tujuh bilangan Carmichael pertama</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan faktorisasi, nilai $n-1$, dan $\lambda(n)$ untuk tujuh bilangan Carmichael klasik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadi bahan rujukan terverifikasi bagi latihan pembuktian kriteria Korselt.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$561, 1105, 1729, 2465, 2821, 6601, 8911$.</li><li>Seluruhnya ganjil, bebas kuadrat, dan memiliki tepat 3 faktor prima.</li><li>Pemeriksaan langsung $\lambda(n) \mid (n-1)$ untuk tiap entri.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi contoh: $561=3\cdot 11\cdot 17$ ($\lambda=80, 560/80=7$); $1105=5\cdot 13\cdot 17$ ($\lambda=48, 1104/48=23$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel untuk menguji algoritma pangkat modular atau mengecek jawaban latihan Bab 14.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri: $1729 = 7 \times 13 \times 19$, $n-1 = 1728$, $\lambda = \operatorname{kpk}(6,12,18) = 36$, $1728/36 = 48$. Latihan: lengkapi baris $2821 = 7 \times 13 \times 31$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memuat 7 contoh klasik pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 5B dan Bab 14. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2; Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis $1729 = 7 \times 13 \times 17$ saat menyalin tabel.</p>

  </details>

  <details>
  <summary><h3>C. Tabel kelemahan basis tetap kecil</h3></summary>

  <p><strong>Catatan:</strong> Merangkum batas atas keabsahan deterministik beberapa gabungan basis prima kecil pada uji kuat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekankan pentingnya batas rentang berlakunya hasil berbasis literatur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Basis $\{2\}$: gagal pertama di $2047$.</li><li>Basis $\{2, 3\}$: gagal pertama di $1.373.653$.</li><li>Peringatan: di luar batas yang terverifikasi, wajib menambah basis acak atau basis lebih besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin banyak basis prima kecil digabung, semakin besar bilangan pseudoprime kuat terkecilnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pakai: cek selalu apakah $n$ berada di bawah batas aman tabel sebelum menganggap uji bersifat deterministik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji $n=100.000$ cukup aman memakai uji kuat basis $\{2, 3\}$ karena $100.000 < 1.373.653$, sedangkan untuk $n=10^7$ basis tersebut tidak lagi menjamin determinisme. Latihan: sebutkan tindakan aman untuk $n=5 \times 10^6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas 64-bit penuh berada di ranah Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9C. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas atas $1.373.653$ saat mengklaim uji basis $\{2,3\}$ selalu akurat.</p>

  </details>

  <details>
  <summary><h3>D. Tabel langkah pangkat modular cepat</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan format kerja manual tabular untuk menghitung $a^e \bmod n$ dengan metode biner tanpa salah hitung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempermudah audit tiap bit eksponen saat mengerjakan soal di kertas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kolom: <code>Bit ke-i</code> | <code>Nilai Bit</code> | <code>Kuadrat (a^(2^i) mod n)</code> | <code>Hasil Kali Berjalan</code>.</li><li>Menghindari penulisan angka raksasa sebelum modulo.</li><li>Pengurangan modulo di setiap langkah perkalian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas langkah: $\lfloor \log_2 e \rfloor + 1$ baris tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel dari bit paling kanan (LSB) ke kiri; kalikan ke hasil berjalan hanya ketika nilai bit bernilai $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh untuk $3^{13} \bmod 17$ ($13 = 1101_2 = 8+4+1$): $3^1\equiv 3$, $3^2\equiv 9$, $3^4\equiv 13$, $3^8\equiv 16$; hasil = $3 \times 13 \times 16 \equiv 39 \times 16 \equiv 5 \times 16 = 80 \equiv 12 \pmod{17}$. Latihan: susun tabel untuk $2^{20} \bmod 341$.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail optimasi Montgomery multiplication bukan fokus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada Bab 17. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 1.1 &amp; 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $3^{13}$ penuh terlebih dahulu baru mengambil sisa bagi $17$.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa audit hasil uji keprimaan</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan 5 butir pemeriksaan mutu sebelum menyatakan suatu bilangan komposit atau kemungkinan prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi salah tafsir, lupa syarat $\gcd$, atau kesalahan tulis kongruensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cek 1: Apakah $n$ ganjil dan $>2$?</li><li>Cek 2: Apakah $\gcd(a,n)=1$ sudah diperiksa?</li><li>Cek 3–5: Apakah dekomposisi $n-1=2^sd$ benar, modulo dilakukan di tiap langkah, dan label kesimpulan jujur ('mungkin prima')?</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 5 butir: semua wajib terpenuhi agar putusan sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan pengecekan berurutan setiap kali menyelesaikan satu soal uji manual atau skrip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh temuan audit: pada jawaban mahasiswa untuk $n=341, a=2$, tertulis $340 = 2^1 \cdot 170$ lalu berhenti di $2^{170} \equiv 1$ dan menyimpulkan '341 prima'. Cek 3 dan Cek 5 langsung menangkap kedua kekeliruan. Latihan: audit satu contoh jawaban teman.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus audit konsep dasar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum katalog kesalahan Bab 12. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyatakan 'prima' tanpa mencatat basis dan metode uji yang digunakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum uji prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun enam kesalahan konseptual dan prosedural paling sering terjadi pada pengujian Fermat, Euler, dan Miller-Rabin.</p>

  <details>
  <summary><h3>A. Menyangka lolos uji Fermat berarti terbukti prima</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan kekeliruan membalik arah implikasi Teorema Kecil Fermat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan contoh tandingan klasik $341$ dan $561$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Arah benar: prima &rarr; lolos Fermat.</li><li>Arah salah: lolos Fermat &rarr; pasti prima.</li><li>Konsekuensi salah desain bila logika terbalik ini dipakai pada perangkat lunak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$(a^{n-1} \equiv 1 \pmod{n}) \not\Rightarrow (n \text{ prima})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebutkan status sebagai 'pseudoprime / mungkin prima basis $a$'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tandingan: $2^{340} \equiv 1 \pmod{341}$, namun $341 = 11 \times 31$ komposit. Latihan: berikan satu contoh tandingan lain untuk basis $a=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pembuktian prima deterministik lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan Bab 1A dan Bab 3. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'karena $2^{n-1} \equiv 1 \pmod n$, maka terbukti $n$ bilangan prima'.</p>

  </details>

  <details>
  <summary><h3>B. Melupakan syarat bebas kuadrat pada kriteria Korselt</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kesalahan memverifikasi $(p-1) \mid (n-1)$ tanpa memeriksa apakah ada faktor prima berpangkat $\ge 2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara aljabar mengapa kuadrat prima menggagalkan sifat Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Contoh: periksa $n=9=3^2$; di sini $p-1=2$ dan $n-1=8$, sehingga $2 \mid 8$ benar!</li><li>Namun $9$ jelas bukan Carmichael karena tidak bebas kuadrat ($2^8 \equiv 4 \not\equiv 1 \pmod 9$).</li><li>Syarat (i) bebas kuadrat wajib diperiksa berdampingan dengan syarat (ii).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua syarat Korselt bersifat konjungsi (DAN): <code>bebas kuadrat</code> $\wedge$ <code>(p-1) | (n-1)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis eksponen tiap faktor prima secara eksplisit saat menguji kriteria Korselt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh jebakan lain: $n=121=11^2$ memenuhi $(11-1)=10 \mid 120$, tetapi bukan Carmichael (uji basis 2 memberi $2^{120} \equiv 1$? Tidak, cek: $2^{10}=1024 \equiv 56 \pmod{121}$!). Latihan: buktikan $n=25=5^2$ juga memenuhi $4 \mid 24$ namun gagal uji basis 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bilangan <em>Carmichael</em> semu lainnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan Bab 6A. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $9$ atau $25$ bilangan Carmichael hanya karena $(p-1) \mid (n-1)$.</p>

  </details>

  <details>
  <summary><h3>C. Mengira ada bilangan Carmichael yang kebal uji kuat</h3></summary>

  <p><strong>Catatan:</strong> Membantah kekeliruan menyamakan kelemahan uji Fermat dengan uji prima kuat Miller-Rabin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa Teorema Rabin menghilangkan eksistensi bilangan kebal mutlak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada uji Fermat, bilangan Carmichael memiliki $0$ saksi koprima.</li><li>Pada uji kuat Miller-Rabin, setiap komposit ganjil memiliki minimal $75\%$ saksi kuat.</li><li>Jadi tidak ada istilah 'bilangan Carmichael kuat' untuk seluruh basis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada komposit ganjil $n$ yang berada di $spsp(a)$ untuk semua $a$ koprima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika menemukan soal yang menyatakan 'bilangan $n$ kebal uji Miller-Rabin di semua basis', simpulkan $n$ pasti prima (atau soal mengandung kesalahan premis).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $561$ yang kebal di uji Fermat langsung terdeteksi oleh basis $2$ di uji Miller-Rabin. Latihan: jelaskan perbedaan batas peluang salah keduanya setelah $k=10$ basis acak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Lucas atau Baillie-PSW.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan Bab 8E. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131–133.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghindari uji Miller-Rabin karena takut tertipu oleh bilangan Carmichael.</p>

  </details>

  <details>
  <summary><h3>D. Salah memotong eksponen ganjil pada dekomposisi n-1</h3></summary>

  <p><strong>Catatan:</strong> Memperbaiki kesalahan berhenti terlalu cepat saat membagi $n-1$ dengan $2$, sehingga nilai $d$ masih genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dampak langsung jika rantai kuadrat terpotong tidak lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Misal untuk $n=561$: menulis $560 = 2 \cdot 280$ padahal seharusnya $2^4 \cdot 35$.</li><li>Berhenti di $280$ membuat uji gagal melihat suku $2^{35}, 2^{70}, 2^{140}$ yang menjadi kunci deteksi!</li><li>Selalu ulangi pembagian 2 hingga $d \bmod 2 = 1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat akhir wajib: $d \equiv 1 \pmod{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menulis $n-1 = 2^s d$, selalu periksa digit terakhir $d$ untuk memastikan ganjil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $341$, berhenti di $340 = 2^1 \cdot 170$ memberi $2^{170} \equiv 1$ (gagal deteksi), padahal $340 = 2^2 \cdot 85$ memberi $2^{85} \equiv 32$ (terdeteksi komposit!). Latihan: betulkan dekomposisi $1728 = 2^2 \cdot 432$ menjadi bentuk benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada algoritma Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7C dan Bab 8A. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji kuat hanya satu langkah kuadrat meski $s > 1$.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan pemeriksaan faktor persekutuan gcd(a,n)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kekeliruan saat basis kebetulan membagi salah satu faktor prima $n$ dan langsung dimasukkan ke rumus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa $\gcd(a,n)>1$ sebenarnya berita baik karena langsung membuktikan komposit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $a$ tidak koprima dengan $n$, Teorema Kecil Fermat bahkan tidak berlaku bagi $a$.</li><li>Hasil $a^{n-1} \not\equiv 1 \pmod{n}$ tetap berarti komposit, tetapi bukan karena saksi Fermat sejati.</li><li>Periksa $\gcd(a,n)$ lebih dulu sebagai jalan pintas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prasyarat uji: $\gcd(a,n)=1$; jika $1 < \gcd(a,n) < n$, langsung berhenti dengan putusan komposit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan pemanggilan Euclid sebagai langkah 1 sebelum pangkat modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji $n=341$ dengan basis $a=11$, $\gcd(11,341)=11$ langsung menamatkan pemeriksaan. Latihan: identifikasi status basis $a=7$ terhadap $n=91$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori algoritma Euclid dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan Bab 1E. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan $a=11$ sebagai 'saksi Fermat' untuk $341$ tanpa menyebut bahwa $11$ langsung membagi $341$.</p>

  </details>

  <details>
  <summary><h3>F. Salah mengoperasikan pangkat modular dan meluap integer</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kekeliruan aritmetika menghitung $a^{n-1}$ utuh sebelum modulo, atau mencampur $a^{n-1} \bmod n$ dengan $a^{(n-1) \bmod n}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan salah kaprah besar bahwa eksponen boleh direduksi langsung modulo $n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Salah fatal: $2^{10} \bmod 7 \neq 2^{10 \bmod 7} = 2^3$.</li><li>Yang benar: eksponen hanya boleh direduksi modulo $p-1$ (untuk prima $p$) atau $\varphi(n)$, <em>bukan</em> modulo $n$!</li><li>Gunakan pangkat modular cepat agar angka antara selalu $< n^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas benar untuk prima $p$ ($\gcd(a,p)=1$): $a^e \equiv a^{e \bmod (p-1)} \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi: jangan pernah melakukan $e \bmod n$; gunakan reduksi $e \bmod (p-1)$ bila $p$ prima, atau metode kuadrat-dan-kali biner.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^6 \bmod 7 = 64 \bmod 7 = 1$, sedangkan $2^{10} \bmod 7 = 2^{10 \bmod 6} = 2^4 \equiv 2 \pmod 7$ (bukan $2^3 = 8 \equiv 1$). Latihan: hitung $3^{100} \bmod 11$ dengan reduksi eksponen yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian algoritma pangkat modular cepat berada di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebagai bekal latihan Bab 13–14. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan modulo $n$ pada bagian eksponen karena lupa sifat Teorema Kecil Fermat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan pseudoprime</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi latihan terstruktur untuk membuktikan, menyangkal, dan mengklasifikasikan pseudoprime Fermat pada beragam basis.</p>

  <details>
  <summary><h3>A. Latihan verifikasi pseudoprime basis dua dengan CRT</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembuktian $2^{n-1} \equiv 1 \pmod{n}$ menggunakan pemecahan faktor prima yang diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkuat penguasaan teknik modulo paralel tanpa menghitung pangkat besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan 1: buktikan $645 = 3 \times 5 \times 43$ adalah $psp(2)$.</li><li>Latihan 2: buktikan $1387 = 19 \times 73$ adalah $psp(2)$.</li><li>Latihan 3: tunjukkan mengapa $2^{14} \not\equiv 1 \pmod{15}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teknik kunci: cari orde kecil $2^k \equiv 1 \pmod p$ lalu cek apakah $k \mid (n-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) faktorkan $n$; (2) evaluasi $2^{n-1}$ modulo tiap faktor prima; (3) gabungkan hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh petunjuk $645$: $644 = 2 \times 322 = 4 \times 161 = 14 \times 46$; karena $2^2\equiv 1\pmod 3$, $2^4\equiv 1\pmod 5$, dan $2^{14}\equiv (-1)^2=1\pmod{43}$, maka $2^{644}\equiv 1\pmod{645}$. Latihan: lengkapi bukti untuk $1387$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada basis $a=2$.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3B secara praktis. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengalikan $2^{644}$ secara langsung di kalkulator biasa hingga meluap.</p>

  </details>

  <details>
  <summary><h3>B. Latihan verifikasi pseudoprime basis tiga dan basis lima</h3></summary>

  <p><strong>Catatan:</strong> Melatih pemeriksaan $psp(3)$ dan $psp(5)$ termasuk menguji silang apakah suatu bilangan lolos dua basis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menajamkan pembedaan antara sifat pseudoprime berbasis tunggal dan multi-basis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan $n=91=7\times 13$ pada basis 3 dan basis 2.</li><li>Latihan $n=121=11^2$ pada basis 3.</li><li>Latihan $n=133=7\times 19$ pada basis 12 ($12^{132}\equiv 1 \pmod{133}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pengujian wajib diawali pengecekan $\gcd(a,n)=1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan dengan memeriksa sisa $a^{n-1}$ modulo masing-masing faktor prima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: $91 = 7 \times 13$, $n-1=90$; modulo 7: $3^6 \equiv 1$ dan $6 \mid 90$; modulo 13: $3^3 = 27 \equiv 1$ dan $3 \mid 90$; jadi $91 \in psp(3)$. Latihan: cek apakah $91$ juga lolos basis $4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pseudoprime kuadratik (rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4A–4C. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek $\gcd(a,n)$ saat menguji basis 5 pada bilangan berakhiran 5.</p>

  </details>

  <details>
  <summary><h3>C. Latihan mencari saksi Fermat terkecil bagi komposit kecil</h3></summary>

  <p><strong>Catatan:</strong> Melatih pencarian basis $a \ge 2$ terkecil yang membongkar kekompositan suatu bilangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca melihat perbedaan antara komposit biasa (saksi 2) dan pseudoprime basis 2 (saksi 3).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk $n=9, 15, 21, 25$: periksa $a=2$.</li><li>Untuk $n=341$: periksa $a=2$ (gagal) lalu $a=3$ (berhasil!).</li><li>Untuk $n=91$: periksa $a=2$ langsung berhasil ($2^{90}\equiv 64$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saksi Fermat terkecil $w_{\min}(n) = \min\{a \ge 2 : \gcd(a,n)=1 \text{ dan } a^{n-1}\not\equiv 1 \pmod n\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji berurutan $a=2, 3, 5, \dots$ (lewati yang tidak koprima) hingga menemukan sisa $\neq 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $w_{\min}(341) = 3$ karena $2$ pembohong sedangkan $3^{340} \equiv 56 \not\equiv 1 \pmod{341}$. Latihan: tentukan $w_{\min}(121)$ dan $w_{\min}(645)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk bilangan Carmichael, tidak ada $w_{\min}(n)$ koprima.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 1B dan Bab 3C. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira saksi terkecil tidak boleh lebih besar dari 5.</p>

  </details>

  <details>
  <summary><h3>D. Latihan mengklasifikasikan bilangan: prima, psp, atau bukan</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketelitian pembaca memisahkan bilangan prima sejati, pseudoprime basis tertentu, dan komposit biasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kebiasaan verifikasi dua langkah (uji keprimaan + cek basis).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Campuran bilangan: $17, 91, 121, 341, 347, 561$.</li><li>Setiap jawaban wajib menyertakan alasan faktorisasi atau bukti kongruensi.</li><li>Penandaan khusus bila bilangan sekaligus merupakan Carmichael.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kategori keluaran: <code>Prima</code> | <code>Komposit biasa (gagal basis a)</code> | <code>psp(a) bukan Carmichael</code> | <code>Carmichael</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa faktor prima dulu; jika prima selesai; jika komposit, uji Fermat pada basis yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $341$ masuk <code>psp(2) bukan Carmichael</code>; $561$ masuk <code>Carmichael</code>; $91$ masuk <code>psp(3) bukan Carmichael</code>. Latihan: klasifikasikan seluruh himpunan $\{15, 29, 65, 133, 1105\}$ untuk basis 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus klasifikasi konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3–5. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan bilangan prima $29$ ke dalam kategori pseudoprime karena lolos uji basis 2.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pembuktian konstruksi Cipolla</h3></summary>

  <p><strong>Catatan:</strong> Melatih penerapan rumus $M_n = 2^n - 1$ guna membentuk contoh $psp(2)$ baru dari $psp(2)$ lama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih aljabar keterbagian pangkat secara rapi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Buktikan jika $d \mid n$, maka $(2^d - 1) \mid (2^n - 1)$.</li><li>Gunakan itu untuk membuktikan $M_{341}$ komposit.</li><li>Tunjukkan bahwa $341 \mid (M_{341} - 1)$ dan simpulkan $2^{M_{341}-1} \equiv 1 \pmod{M_{341}}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas faktorisasi: $2^{ab} - 1 = (2^a - 1)(2^{a(b-1)} + \dots + 1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan $M_n$ komposit; (2) manfaatkan $n \in psp(2) \implies n \mid (2^n - 2)$; (3) naikkan pangkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=341 = 11 \times 31$, $2^{11}-1 = 2047$ membagi $M_{341}$, sehingga $M_{341}$ pasti komposit dan tetap $psp(2)$. Latihan: cari satu faktor kecil dari $2^{15}-1$ dan cek sifat $2^{32766} \bmod 32767$? (Catatan: $15$ bukan $psp(2)$ sehingga bukan jaminan!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung angka desimal penuh dari $M_{341}$ (103 digit).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 menuju latihan Carmichael Bab 14. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $M_n = 2^n - 1$ pasti $psp(2)$ untuk <em>sembarang</em> bilangan komposit $n$ (padahal $n$ wajib $psp(2)$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Carmichael</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi rangkaian latihan terstruktur mengenai penerapan kriteria Korselt, pembangkitan Chernick, dan pembuktian sifat bilangan Carmichael.</p>

  <details>
  <summary><h3>A. Latihan uji kriteria Korselt pada bilangan terfaktor</h3></summary>

  <p><strong>Catatan:</strong> Melatih kecepatan dan ketelitian mengecek kedua syarat Korselt secara paralel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan melewatkan syarat bebas kuadrat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$2821 = 7 \times 13 \times 31$ (Carmichael).</li><li>$6601 = 7 \times 23 \times 41$ (Carmichael).</li><li>$105 = 3 \times 5 \times 7$ (gagal karena $6 \nmid 104$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat: (i) semua pangkat prima $= 1$; (ii) $\forall p \mid n,\; (p-1) \mid (n-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tabel kecil berisi kolom <code>p</code>, <code>p-1</code>, dan <code>(n-1)/(p-1)</code> untuk setiap faktor prima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh untuk $2821$: $n-1=2820$; $6$ membagi ($470$), $12$ membagi ($235$), $30$ membagi ($94$) &rarr; Carmichael! Latihan: lengkapi tabel serupa untuk $6601$ dan $8911 = 7 \times 19 \times 67$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bilangan dengan faktorisasi prima diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6A secara langsung. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $105$ adalah Carmichael hanya karena ia ganjil, bebas kuadrat, dan punya 3 faktor prima.</p>

  </details>

  <details>
  <summary><h3>B. Latihan menyingkirkan kandidat bukan Carmichael</h3></summary>

  <p><strong>Catatan:</strong> Melatih pemakaian filter cepat (paritas, kuadrat, jumlah faktor, $\gcd(n,\varphi(n))$) tanpa menghitung pembagian panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengasah intuisi struktural terhadap bilangan yang mustahil menjadi Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kandidat genap: $560, 1728$.</li><li>Kandidat kuadrat/berpangkat: $225, 343$.</li><li>Kandidat semiprima: $341, 2047$.</li><li>Kandidat melanggar $p_i \mid (p_j-1)$: $21, 63, 147$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cukup menemukan 1 sifat wajib yang dilanggar untuk menyingkirkan kandidat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan filter termurah terlebih dahulu: genap? &rarr; kuadrat? &rarr; hanya 2 faktor? &rarr; ada $p_i \mid (p_j-1)$?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=2100$ langsung gugur karena genap; $n=21k$ langsung gugur karena mengandung $3 \times 7$ dengan $3 \mid (7-1)$. Latihan: berikan alasan terpendek untuk menyingkirkan $n=49$, $n=399$ ($3\cdot 7\cdot 19$), dan $n=697$ ($17\cdot 41$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyingkirkan kandidat; tidak membuktikan keprimaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6B–6D dan 6F. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu memfaktorkan penuh bilangan genap sebelum sadar ia melanggar syarat paritas.</p>

  </details>

  <details>
  <summary><h3>C. Latihan menghitung fungsi Carmichael lambda(n)</h3></summary>

  <p><strong>Catatan:</strong> Melatih perhitungan KPK dari $(p_i-1)$ dan memverifikasi keterbagian $\lambda(n) \mid (n-1)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan cara ringkas membuktikan sekaligus meringkas kriteria Korselt.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Hitung $\lambda(561) = \operatorname{kpk}(2, 10, 16) = 80$.</li><li>Hitung $\lambda(1729) = \operatorname{kpk}(6, 12, 18) = 36$.</li><li>Hitung $\lambda(2465) = \operatorname{kpk}(4, 16, 28) = 112$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n$ bebas kuadrat: $n$ Carmichael $\iff \lambda(n) \mid (n-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: faktorkan tiap $p_i-1$ ke prima, ambil pangkat tertinggi untuk membentuk KPK, lalu bagi $n-1$ oleh $\lambda(n)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $2465 = 5 \times 17 \times 29$, $4=2^2, 16=2^4, 28=2^2\cdot 7 \implies \lambda = 2^4\cdot 7 = 112$; $2464 / 112 = 22$ (bulat!). Latihan: hitung $\lambda(8911)$ dan cek keterbagian $8910$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan $\lambda(2^e)$ untuk $e \ge 3$.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6E. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung FPB alih-alih KPK, atau mengalikan seluruh $(p_i-1)$ seperti $\varphi(n)$.</p>

  </details>

  <details>
  <summary><h3>D. Latihan pembangkitan Carmichael dengan rumus Chernick</h3></summary>

  <p><strong>Catatan:</strong> Melatih pencarian nilai $k$ pada $N_k = (6k+1)(12k+1)(18k+1)$ yang ketiganya menghasilkan prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan penerapan praktis rumus konstruksi pada pencarian bilangan Carmichael besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Uji $k = 1, 2, 3, 4, 5, 6$.</li><li>Identifikasi mengapa $k=2, 3, 4, 5$ gagal (salah satu faktornya komposit).</li><li>Konfirmasi keberhasilan $k=1$ ($1729$) dan $k=6$ ($294409$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk $N_k = (6k+1)(12k+1)(18k+1)$ selalu memenuhi syarat keterbagian otomatis apabila ketiga faktornya prima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: substitusikan $k$, periksa keprimaan ketiga bilangan hasil, lalu kalikan hanya jika ketiganya prima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $k=2 \implies (13, 25, 37)$ gagal karena $25=5^2$; $k=6 \implies (37, 73, 109)$ ketiganya prima sehingga $294409$ adalah Carmichael! Latihan: cari satu nilai $k > 6$ (mis. coba $k=11$ atau $k=12$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan konjektur tak berhingganya tripel prima Chernick (masih terbuka!).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5D. <em>Sumber rujukan:</em> Conrad (Catatan UConn), hlm. 2–3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan ketiga angka tanpa memastikan masing-masing bilangan prima.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membedakan sifat Fermat vs Miller-Rabin pada Carmichael</h3></summary>

  <p><strong>Catatan:</strong> Melatih pelaksanaan uji kuat pada bilangan Carmichael untuk melihat langsung kegagalan sistem Fermat teratasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkuat intuisi mengapa Teorema Rabin sangat penting.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jalankan uji kuat basis 2 pada $561$ ($560 = 2^4 \cdot 35$).</li><li>Ekstrak faktor prima tak trivial dari $\gcd(x-1, 561)$ bila menemukan $x^2 \equiv 1$.</li><li>Bandingkan hasil dengan uji Fermat basis 2 pada bilangan sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $x^2 \equiv 1 \pmod{n}$ dan $x \not\equiv \pm 1$, maka $\gcd(x-1, n)$ dan $\gcd(x+1, n)$ memberi faktor sejati $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: bangun rantai $a^d, a^{2d}, \dots \bmod n$; berhenti bila ketemu $1$ tanpa didahului $-1$; hitung FPB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada $561$: rantai $[263, 166, 67, 1]$ menunjukkan $67^2 \equiv 1 \pmod{561}$; $\gcd(67-1, 561) = 33$ dan $\gcd(67+1, 561) = 17$ langsung memecah $561 = 33 \times 17$! Latihan: uji $1105$ ($1104 = 2^4 \cdot 69$) pada basis $2$ atau periksa apakah $67^2 \equiv 1 \pmod{561}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode pemfaktoran Pollard rho.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita Bab 15. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131–133.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $\gcd(x-1, n)$ dapat menghasilkan faktor gabungan (seperti $33$) yang masih perlu dipecah lagi ($3\times 11$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita menyaring calon prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep saringan bertahap (prima kecil, Fermat, dan uji kuat) pada satu kasus nyata menyaring daftar kandidat bilangan.</p>

  <details>
  <summary><h3>A. Merancang pipa penyaringan tiga tahap</h3></summary>

  <p><strong>Catatan:</strong> Menyusun alur kerja terurut agar bilangan komposit murah tersaring lebih dahulu sebelum masuk uji berat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan waktu komputasi ketika memeriksa puluhan kandidat bilangan ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tahap 1: saringan pembagi prima kecil ($2, 3, 5, 7, 11$).</li><li>Tahap 2: uji Fermat basis 2 sebagai pengenalan awal.</li><li>Tahap 3: uji kuat Miller-Rabin untuk mengeliminasi pseudoprime &amp; Carmichael.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur kerja: <code>Kandidat n</code> &rarr; <code>Tahap 1 (saring)</code> &rarr; <code>Tahap 2 (Fermat)</code> &rarr; <code>Tahap 3 (Kuat)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tepat di tahap mana setiap kandidat gugur dan alasannya (faktor kecil atau saksi kuat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daftar kandidat $\{105, 341, 561, 2047, 1009\}$ langsung menyaring $105$ (habis dibagi 3) dan $561$ (habis dibagi 3) di Tahap 1, sehingga tidak perlu pangkat modular untuk keduanya. Latihan: tambahkan saringan $7$ dan $11$ untuk melihat siapa yang tersisa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi perangkat lunak paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10B dan Bab 10E ke praktik. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji Miller-Rabin sebelum membuang bilangan genap atau kelipatan 3 dan 5.</p>

  </details>

  <details>
  <summary><h3>B. Menyaring daftar kandidat dengan saringan prima kecil</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan Tahap 1 secara disiplin pada sekelompok bilangan uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan efisiensi dramatis pembagian coba awal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Gunakan aturan keterbagian cepat untuk $2, 3, 5$, dan pembagian langsung untuk $7, 11$.</li><li>Verifikasi apakah ada faktor prima kecil tepat sebelum menghentikan kandidat.</li><li>Kumpulkan sisa kandidat untuk Tahap 2.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $d \mid n$ dan $d < n$, langsung klasifikasikan sebagai <code>Komposit (faktor d)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cek digit terakhir (2, 5); (2) cek jumlah digit (3); (3) cek bagi $7$ dan $11$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\{215, 221, 341, 347, 561, 1729\}$: $215$ gugur (5), $341$ gugur (11), $561$ gugur (3), $1729$ gugur (7); tersisa $221$ ($13\times 17$) dan $347$ (prima). Latihan: uji keterbagian $13$ pada $221$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas prima saringan kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10B. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan angka $11$ sehingga $341$ masuk ke tahap lanjut tanpa sadar ia kelipatan $11$.</p>

  </details>

  <details>
  <summary><h3>C. Menerapkan uji Fermat basis 2 pada sisa kandidat</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan Tahap 2 bagi bilangan yang lolos saringan kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa beberapa komposit seperti $221$ langsung gugur, sementara $psp(2)$ lolos ke Tahap 3.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Hitung $2^{n-1} \bmod n$ untuk sisa kandidat.</li><li>Bila sisa $\neq 1$, kandidat dipastikan komposit.</li><li>Catat kandidat yang lolos sebagai 'kemungkinan prima basis 2'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji Tahap 2: $r = 2^{n-1} \bmod n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pangkat modular cepat untuk menghitung $r$ secara akurat tanpa meluap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=221$ ($13\times 17$) langsung gugur di Tahap 2 karena $2^{220} \bmod 221 = 16 \neq 1$ (cek: $2^{220}\equiv 2^4 \equiv 3 \pmod{13}$ dan $2^{220}\equiv 2^{12} \equiv 16 \pmod{17}$, sehingga menurut CRT bernilai $16 \bmod 221$). Latihan: verifikasi $2^{220} \bmod 221$ dengan Python atau CRT.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengingat keterbatasan Carmichael, Tahap 2 bukan titik berhenti akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan input untuk Tahap 3 pada Subbab 15D. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyatakan kandidat yang lolos Fermat basis 2 sebagai bilangan prima sejati.</p>

  </details>

  <details>
  <summary><h3>D. Menjalankan uji kuat Miller-Rabin pada kandidat tersisa</h3></summary>

  <p><strong>Catatan:</strong> Menuntaskan Tahap 3 dengan basis $\{2, 3\}$ (deterministik hingga $1.373.653$) untuk mendapatkan hasil akhir tepercaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan peran uji kuat sebagai penyaring terakhir yang menangkap $psp(2)$ dan Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pastikan kandidat di bawah batas $1.373.653$ agar basis $\{2, 3\}$ cukup.</li><li>Dekomposisi $n-1 = 2^s d$.</li><li>Jalankan rantai kuadrat untuk $a=2$ dan $a=3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kuat multi-basis: lolos hanya bila lolos pada seluruh basis uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat nilai $x_0$ dan rantai kuadrat agar proses dapat diaudit ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada daftar kecil, $347$ lolos $spsp(2)$ dan $spsp(3)$ (sehingga prima sejati karena $< 1.373.653$), sedangkan $2047$ lolos basis 2 namun langsung gugur oleh basis 3. Latihan: tuliskan dekomposisi $n-1$ untuk $n=347$ ($346 = 2^1 \cdot 173$).</p>

  <h4>Batas Cakupan</h4>
  <p>Bila kandidat melebihi $1.373.653$, tambah basis acak sesuai Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 8B dan Bab 11C. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131–133; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada basis 2 saja sehingga $2047$ lolos sebagai calon prima.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan penyaringan kandidat</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh hasil tiga tahap ke dalam satu tabel keputusan yang transparan dan mudah diperiksa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pelaporan presisi status matematis beserta bukti tahap gugurnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kolom: <code>n</code> | <code>Tahap Gugur</code> | <code>Bukti/Saksi</code> | <code>Status Akhir</code>.</li><li>Cantumkan batas determinisme basis bila status ditulis 'Prima'.</li><li>Bila tidak ada batas deterministik, tulis 'Mungkin Prima ($k$ ronde)'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integritas laporan: setiap klaim <code>Komposit</code> disertai pembagi atau saksi kuat; setiap klaim <code>Prima</code> disertai dasar pembuktiannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang tabel menggunakan checklist 5 butir Bab 11E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: <code>561 | Tahap 1 | faktor 3 | Komposit</code>; <code>2047 | Tahap 3 (a=3) | saksi kuat 3 | Komposit</code>; <code>347 | Lolos 1–3 | basis {2,3}, n&lt;1.373.653 | Prima</code>. Latihan: lengkapi tabel untuk 3 kandidat tambahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikat pembuktian prima ECPP.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 menuju taksiran risiko Bab 16. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'Lolos' tanpa mencantumkan berapa basis yang telah diuji.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir risiko salah simpul</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan perhitungan praktis dan intuisi untuk mengukur risiko salah simpul ketika memilih $k$ ronde uji kuat.</p>

  <details>
  <summary><h3>A. Menghitung batas atas 4^-k untuk berbagai k</h3></summary>

  <p><strong>Catatan:</strong> Melatih perhitungan langsung dan penafsiran orde besaran eksponensial dari $4^{-k}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca melihat perbandingan nyata antara $k=5, 10, 20, 40$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$k=5$: $4^{-5} = 1/1.024 \approx 9,77 \times 10^{-4}$.</li><li>$k=10$: $4^{-10} = 1/1.048.576 \approx 9,54 \times 10^{-7}$.</li><li>$k=20$: $4^{-20} \approx 9,09 \times 10^{-13}$.</li><li>$k=40$: $4^{-40} \approx 8,27 \times 10^{-25}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi cepat basis 2: $4^{-k} = 2^{-2k} \approx 10^{-0,602 k}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: kalikan $k$ dengan $0,602$ untuk mengetahui berapa banyak angka nol di belakang koma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $k=30$, $0,602 \times 30 \approx 18,06$, sehingga batas atas peluang salah $< 10^{-18}$. Latihan: hitung perkiraan pangkat sepuluh untuk $k=15$ dan $k=50$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis probabilitas rata-rata pada prima acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9A. <em>Sumber rujukan:</em> Rabin (1980), hlm. 133.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengonversi $2^{-2k}$ menjadi $10^{-k}$ (seolah-olah $\log_{10} 4 = 1$).</p>

  </details>

  <details>
  <summary><h3>B. Memilih k minimum untuk target toleransi galat</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyelesaian pertidaksamaan $4^{-k} \le \epsilon$ menggunakan logaritma.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pembulatan selalu dilakukan ke atas agar syarat keamanan terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tulis $k \ge -\frac{\log_{10} \epsilon}{\log_{10} 4} \approx -\frac{\log_{10} \epsilon}{0,602}$.</li><li>Bulatkan ke atas (<em>ceiling</em>) ke bilangan bulat terdekat.</li><li>Contoh target $10^{-6}, 10^{-12}, 10^{-20}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$k_{\min} = \left\lceil \frac{-\log_{10} \epsilon}{0,60206} \right\rceil$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: ambil nilai positif pangkat 10 dari $\epsilon$, bagi dengan $0,602$, lalu bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\epsilon = 10^{-12}$, $12 / 0,60206 = 19,93 \rightarrow k_{\min} = 20$ ronde. Latihan: cari $k_{\min}$ untuk $\epsilon = 10^{-9}$ dan $\epsilon = 10^{-15}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan batas terburuk Rabin.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9E. <em>Sumber rujukan:</em> Rabin (1980), hlm. 133; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan $19,93$ ke bawah atau lupa mengecek bahwa $4^{-19} > 10^{-12}$.</p>

  </details>

  <details>
  <summary><h3>C. Risiko kumulatif saat menguji ribuan kandidat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana peluang setidaknya satu salah simpul meningkat bila kita menguji $M$ bilangan komposit sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan batas gabungan (<em>union bound</em>) sederhana dalam skenario penyaringan massal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika satu kandidat punya risiko salah $\le \epsilon$, maka untuk $M$ kandidat risiko setidaknya satu salah $\le M \cdot \epsilon$.</li><li>Untuk $M=1.000$ kandidat dan target total $\le 10^{-6}$, setiap kandidat butuh $\epsilon \le 10^{-9}$.</li><li>Hanya membutuhkan sedikit tambahan $k$ ronde!</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas gabungan: $P(\text{minimal 1 salah dari } M \text{ uji}) \le M \cdot 4^{-k}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: bagi target risiko total dengan $M$ sebelum memasukkan ke rumus $k_{\min}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: agar $1.000$ pengujian memiliki risiko total $\le 10^{-6}$, tetapkan $\epsilon = 10^{-9}$ per uji &rarr; $k_{\min} = \lceil 9 / 0,602 \rceil = 15$ ronde (hanya tambah 5 ronde dari $k=10$!). Latihan: hitung $k_{\min}$ untuk $M=10^6$ dan target total $10^{-6}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi binomial penuh untuk banyak uji.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pertimbangan praktis skala besar. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan toleransi per-uji yang sama tanpa memperhitungkan jumlah total kandidat yang disaring.</p>

  </details>

  <details>
  <summary><h3>D. Menyeimbangkan biaya komputasi dan tingkat keyakinan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan efisiensi luar biasa peningkatan $k$ karena waktu tumbuh linear sementara galat turun eksponensial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantu pembaca menghindari ketakutan berlebih terhadap penambahan beberapa ronde Miller-Rabin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggandakan $k$ hanya menggandakan waktu hitung 2&times;.</li><li>Sebaliknya, batas atas galat turun menjadi kuadratnya (dari $10^{-6}$ ke $10^{-12}$).</li><li>Kapan cukup berhenti menambah $k$ (mis. melampaui risiko perangkat keras rusak).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trade-off optimal: <code>Biaya ~ k</code>, <code>Risiko ~ 4^(-k)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi: pilih $k$ yang membuat risiko salah jauh lebih kecil daripada risiko kesalahan sistem/perangkat lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $k=40$ ($4^{-40} < 10^{-24}$), kemungkinan salah simpul matematis sudah jauh lebih kecil daripada kemungkinan bit flip memori komputer akibat radiasi kosmik. Latihan: bandingkan tambahan waktu dan pengurangan risiko saat naik dari $k=10$ ke $k=25$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan keandalan perangkat keras komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan efisiensi Bab 1C ke keputusan praktis. <em>Sumber rujukan:</em> Rabin (1980), hlm. 133.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah $k$ hingga 10.000 ronde tanpa manfaat keamanan berarti yang sepadan.</p>

  </details>

  <details>
  <summary><h3>E. Kapan bukti deterministik tetap dibutuhkan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konteks ilmiah atau hukum tertentu ketika peluang salah sekecil $10^{-30}$ pun masih harus diganti pembuktian mutlak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup pembahasan risiko dengan kejujuran batas uji probabilistik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pembuktian rekor bilangan prima baru atau teorema teori bilangan murni.</li><li>Penggunaan uji deterministik (pembagian coba untuk $n$ kecil, batas basis tetap terverifikasi, atau ECPP/AKS).</li><li>Kejelasan pelabelan '<em>probable prime</em>' vs '<em>proven prime</em>'.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi ilmiah: <code>Probable Prime (PRP)</code> $\neq$ <code>Proven Prime</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan istilah di laporan akhir dengan jenis metode yang benar-benar dijalankan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rekor bilangan prima Mersenne terbesar harus dibuktikan deterministik (uji Lucas-Lehmer), tidak cukup dengan Miller-Rabin. Latihan: tentukan apakah proyek kriptografi kecil atau jurnal teori murni menuntut bukti deterministik.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan algoritma Lucas-Lehmer dan AKS menjadi milik cabang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju implementasi teknis Bab 17. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut bilangan lolos Miller-Rabin sebagai 'prima terbukti mutlak' di dalam naskah teori bilangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pangkat modular cepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan algoritma inti kuadrat-dan-kali (<em>binary exponentiation</em>) yang membuat uji Fermat, Euler, dan Miller-Rabin berjalan dalam waktu $O(\log n)$.</p>

  <details>
  <summary><h3>A. Gagasan representasi biner eksponen</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan cara memecah pangkat besar $e$ menjadi jumlah pangkat dua ($1, 2, 4, 8, \dots$) agar perkalian dipangkas drastis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan ketergantungan pada perkalian berulang $e-1$ kali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap bilangan bulat positif $e$ memiliki penulisan biner unik $e = \sum b_i 2^i$.</li><li>Oleh sebab itu $a^e = \prod_{b_i = 1} a^{2^i}$.</li><li>Suku $a^{2^i}$ diperoleh cukup dengan mengkuadratkan suku sebelumnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: $13 = 1101_2 = 8 + 4 + 1 \implies a^{13} = a^8 \cdot a^4 \cdot a^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: ubah $e$ ke biner melalui pembagian 2 berulang dan catat sisanya dari bawah ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $20 = 16 + 4 = 10100_2$, sehingga $2^{20} = 2^{16} \cdot 2^4$ (hanya butuh 4 pengkuadratan + 1 perkalian!). Latihan: uraikan $e=25$ dan $e=35$ ke bentuk jumlah pangkat dua.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas representasi biner dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan prosedur komputasi Bab 17B–17D. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 1.1 &amp; 9.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membaca urutan bit biner dari kanan ke kiri sehingga pangkat tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Algoritma kuadrat-dan-kali dengan modulo di tiap langkah</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan pseudokode bersih algoritma <em>modular exponentiation</em> yang menjaga seluruh nilai antara $< n^2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah luapan integer sekaligus memangkas waktu komputasi menjadi $O(\log e)$ langkah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inisialisasi <code>hasil = 1</code>, <code>basis = a mod n</code>.</li><li>Selama <code>e &gt; 0</code>: jika <code>e</code> ganjil, <code>hasil = (hasil * basis) mod n</code>; lalu <code>basis = (basis * basis) mod n</code> dan <code>e = e // 2</code>.</li><li>Saat <code>e = 0</code>, kembalikan <code>hasil</code>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Invarian loop: pada setiap awal iterasi, nilai <code>hasil &times; basis^e mod n</code> selalu konstan sama dengan $a^{e_{\text{awal}}} \bmod n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan penelusuran langkah demi langkah dalam tabel 4 kolom seperti pada Bab 11D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh penelusuran $3^{13} \bmod 17$: ($e=13$: hasil$=3$, basis$=9$, $e=6$); ($e=6$: hasil$=3$, basis$=13$, $e=3$); ($e=3$: hasil$=5$, basis$=16$, $e=1$); ($e=1$: hasil$=12$, basis$=1$, $e=0$). Keluaran akhir: $12$. Latihan: telusuri algoritma untuk $2^{10} \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi aritmetika multipresisi bahasa tingkat rendah tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 11D dan Bab 17A. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 1.1.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan operasi <code>mod n</code> sesudah <code>basis * basis</code> sehingga nilai meledak menjadi jutaan digit.</p>

  </details>

  <details>
  <summary><h3>C. Contoh lengkap menghitung 2^20 mod 341 di kertas</h3></summary>

  <p><strong>Catatan:</strong> Memperagakan perhitungan tangan yang rapi dan mudah diverifikasi untuk bilangan pseudoprime terkenal $341$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pembaca mampu menjalankan uji Fermat pada bilangan ratusan tanpa kalkulator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$20 = 10100_2 = 16 + 4$.</li><li>$2^1=2, 2^2=4, 2^4=16, 2^8=256, 2^{16}=256^2 \bmod 341$.</li><li>$256 \equiv -85 \pmod{341} \implies (-85)^2 = 7225 = 21\times 341 + 64 \equiv 64$.</li><li>Akhirnya $2^{20} = 2^{16}\cdot 2^4 \equiv 64 \times 16 = 1024 = 3 \times 341 + 1 \equiv 1 \pmod{341}$!</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemanfaatan residu negatif ($256 \equiv -85 \pmod{341}$) mempermudah hitungan tangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: bila sisa melebihi $n/2$, ubah ke negatif ($r - n$) sebelum dikuadratkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $2^{20} \equiv 1 \pmod{341}$ dan $20 \mid 340$, maka langsung terbukti $2^{340} = (2^{20})^{17} \equiv 1^{17} = 1 \pmod{341}$! Latihan: hitung $2^{11} \bmod 2047$ dan gunakan untuk membuktikan $2^{1023} \equiv 1 \pmod{2047}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyoroti teknik perhitungan tangan yang efisien.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pembuktian Bab 3B dengan komputasi langsung. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengurangkan kelipatan $341$ sehingga angka akhir bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kompleksitas langkah untuk bilangan besar</h3></summary>

  <p><strong>Catatan:</strong> Mengukur secara tepat banyaknya operasi kuadrat dan perkalian modular yang diperlukan pada eksponen $e$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa uji Fermat dan Miller-Rabin sanggup menangani bilangan ratusan digit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jumlah pengkuadratan = $\lfloor \log_2 e \rfloor$.</li><li>Jumlah perkalian tambahan = banyaknya bit '1' pada $e$ (maksimal $\lfloor \log_2 e \rfloor + 1$).</li><li>Untuk $n$ sebesar $10^{300}$ ($\approx 1000$ bit), total operasi hanya $\le 2000$ langkah modular!</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total perkalian modular $\le 2 \lfloor \log_2 e \rfloor$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pendekatan $\log_2 e \approx 3,32 \log_{10} e$ untuk memperkirakan jumlah bit eksponen desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bilangan 100 digit ($\log_{10} e \approx 100$), eksponen memiliki $\approx 332$ bit sehingga pangkat modular selesai dalam sekitar $500$ operasi modular saja. Latihan: perkirakan jumlah langkah biner untuk $n$ berukuran $10^{60}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kompleksitas perkalian bit Karatsuba/FFT berada di cabang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keunggulan Bab 1C secara terukur. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 1.1 &amp; 9.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan 100 digit membutuhkan $10^{100}$ langkah perkalian pada uji Fermat.</p>

  </details>

  <details>
  <summary><h3>E. Adaptasi untuk rantai pengkuadratan Miller-Rabin</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara menyambungkan fungsi pangkat modular cepat dengan loop pengkuadratan akhir uji kuat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar tidak terjadi perhitungan ulang pangkat yang memboroskan waktu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Langkah 1: panggil <code>modexp(a, d, n)</code> tepat satu kali untuk memperoleh $x_0$.</li><li>Langkah 2: kuadratkan $x$ di dalam loop sebanyak maksimal $s-1$ kali tanpa memanggil <code>modexp</code> lagi.</li><li>Keluaran: status <code>lolos</code> atau <code>komposit</code>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya satu ronde uji kuat = biaya <code>modexp(a, d, n)</code> + maksimal $(s-1)$ kuadrat modular.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: simpan hasil $x_0$, periksa kondisi awal ($1$ atau $n-1$), lalu lakukan $x = (x\cdot x)\bmod n$ berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=561$ ($s=4, d=35$), cukup panggil <code>modexp(2, 35, 561)</code> sekali (= $263$), lalu 3 kuadrat beruntun ($166, 67, 1$). Latihan: tuliskan alur panggilan fungsi yang sama untuk $n=341$ ($s=2, d=85$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus alur logika; tidak mengulas implementasi keamanan <em>side-channel</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai bekal eksekusi kajian kasus Bab 18. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131; Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil <code>modexp(a, 2^r * d, n)</code> berulang-ulang dari awal di setiap iterasi loop $r$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengujian sekumpulan bilangan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh keterampilan Buku 05 melalui satu proyek audit lengkap terhadap sekumpulan bilangan yang memuat prima sejati, pseudoprime Fermat, pseudoprime kuat, dan bilangan Carmichael.</p>

  <details>
  <summary><h3>A. Menyusun himpunan uji representatif</h3></summary>

  <p><strong>Catatan:</strong> Memilih enam bilangan uji yang mewakili seluruh kategori utama yang dipelajari dalam Buku 05.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kajian kasus menguji seluruh kekuatan dan kelemahan tiap metode.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kandidat: $341$ ($psp(2)$), $91$ ($psp(3)$), $561$ (Carmichael), $2047$ ($spsp(2)$), $1009$ (prima), dan $1729$ (Carmichael Hardy-Ramanujan).</li><li>Catat bahwa seluruh kandidat ganjil dan berada di bawah $1.373.653$.</li><li>Tetapkan protokol tiga tahap sebelum eksekusi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan uji $S = \{91, 341, 561, 1009, 1729, 2047\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan tidak ada bilangan genap; (2) susun lembar catat evaluasi paralel untuk tiap tahap uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan $1009$ penting agar kita melihat bagaimana perilaku bilangan prima sejati yang lolos sempurna di seluruh tahap. Latihan: tambahkan satu bilangan komposit biasa (mis. $221$) sebagai pembanding kontrol.</p>

  <h4>Batas Cakupan</h4>
  <p>Proyek kajian kasus pengantar; tidak mencakup bilangan ribuan digit.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1–17. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4–3.5; Conrad (Catatan UConn).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih hanya bilangan prima atau hanya bilangan komposit biasa sehingga perbedaan antar-uji tidak tampak.</p>

  </details>

  <details>
  <summary><h3>B. Hasil tahap uji Fermat basis dua dan basis tiga</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara langsung putusan uji Fermat satu basis dan dua basis terhadap seluruh anggota $S$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menampakkan kelemahan mencolok uji Fermat terhadap bilangan Carmichael.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Basis 2 menangkap $91$ ($2^{90}\equiv 64$), namun meloloskan $341, 561, 1009, 1729, 2047$.</li><li>Basis 3 menangkap $341$ ($3^{340}\equiv 56$), namun tetap meloloskan $561, 1009, 1729$!</li><li>Semua bilangan Carmichael lolos 100% dari uji Fermat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan: setelah basis 2 &amp; 3, masih ada dua bilangan komposit Carmichael ($561$ dan $1729$) yang menyamar sebagai prima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat sisa $a^{n-1} \bmod n$ untuk tiap pasangan $(a, n)$ pada tabel hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $561$ dan $1729$ tetap menunjukkan sisa $1$ pada basis 2 maupun basis 3, membuktikan kegagalan mendasar uji Fermat murni. Latihan: periksa apakah basis 5 mampu menangkap $561$ atau $1729$ (tidak, karena keduanya koprima dengan 5!).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjalankan dua basis kecil guna ilustrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3–5 secara berdampingan. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada uji Fermat dua basis dan menyimpulkan $561$ serta $1729$ prima.</p>

  </details>

  <details>
  <summary><h3>C. Hasil tahap uji kuat Miller-Rabin basis dua</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan uji kuat basis 2 pada keenam bilangan dan mengamati perubahan dramatis tingkat deteksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bagaimana uji kuat langsung meruntuhkan penyamaran $341, 561$, dan $1729$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$341$: $340=2^2\cdot 85$, rantai $[32, 1]$ &rarr; komposit!</li><li>$561$: $560=2^4\cdot 35$, rantai $[263, 166, 67, 1]$ &rarr; komposit!</li><li>$1729$: langsung tertangkap oleh uji kuat basis 2.</li><li>Yang masih lolos basis 2 saja: $1009$ (prima) dan $2047$ ($spsp(2)$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan uji kuat basis 2 pada $S$: menangkap 4 dari 5 bilangan komposit (hanya $2047$ yang lolos).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan <code>modexp(2, d, n)</code> lalu rantai kuadrat untuk setiap anggota $S$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbandingan paling mencolok terlihat pada $561$ dan $1729$ yang kebal seluruh basis koprima Fermat tetapi langsung tumbang pada basis 2 uji kuat. Latihan: cari dekomposisi $n-1 = 2^s d$ untuk $1729$ ($1728 = 2^6 \cdot 27$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembuktian manual terarah.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8B–8D. <em>Sumber rujukan:</em> Rabin (1980), hlm. 131–133.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek rantai kuadrat untuk $2047$ lalu keliru menganggap $2047$ tertangkap basis 2.</p>

  </details>

  <details>
  <summary><h3>D. Menuntaskan klasifikasi dengan uji kuat basis tiga</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan satu ronde uji kuat basis 3 untuk menyingkirkan $2047$ dan memisahkan prima sejati $1009$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan keabsahan batas deterministik $\{2, 3\}$ di bawah $1.373.653$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Uji kuat basis 3 pada $2047$ segera membongkar sifat kompositnya.</li><li>$1009$ lolos baik basis 2 maupun basis 3.</li><li>Karena $1009 < 1.373.653$, status $1009$ dapat ditegaskan sebagai <strong>prima sejati</strong>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil akhir $S$: <code>Komposit = {91, 341, 561, 1729, 2047}</code>; <code>Prima = {1009}</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi akhir: bandingkan seluruh putusan dengan faktorisasi prima aktual kelima bilangan komposit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $91=7\cdot 13$, $341=11\cdot 31$, $561=3\cdot 11\cdot 17$, $1729=7\cdot 13\cdot 19$, dan $2047=23\cdot 89$ — seluruhnya tertangkap tanpa satu pun salah simpul! Latihan: periksa apakah $1009$ memiliki pembagi prima hingga $\sqrt{1009} \approx 31$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim basis $\{2,3\}$ cukup untuk $n \ge 1.373.653$.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9C dan Bab 11C. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi batas $1.373.653$ saat menarik kesimpulan deterministik.</p>

  </details>

  <details>
  <summary><h3>E. Laporan ringkas audit keprimaan dan tabel akhir</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan format laporan akhir profesional yang merangkum hasil Fermat, uji kuat, faktorisasi, dan status masing-masing bilangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pelaporan matematika yang bersih, lengkap, dan dapat diaudit ulang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tabel perbandingan berisi: <code>n</code>, <code>Fermat (2,3)</code>, <code>Kuat (2,3)</code>, <code>Faktorisasi</code>, <code>Kategori</code>.</li><li>Penjelasan singkat mengapa setiap metode memberi hasil berbeda.</li><li>Catatan bahwa untuk bilangan acak ratusan digit, jumlah ronde ditingkatkan menjadi $k \ge 20$–$40$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip audit: selalu bedakan status 'terbukti prima' (batas terverifikasi/bukti deterministik) dari 'mungkin prima' (uji probabilistik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan checklist 5 butir Bab 11E untuk mengaudit seluruh baris tabel akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kesimpulan: 'Dari enam bilangan uji di $S$, uji Fermat basis $\{2,3\}$ menghasilkan 2 positif palsu (keduanya Carmichael), sedangkan uji kuat Miller-Rabin basis $\{2,3\}$ mengklasifikasikan 100% anggota $S$ dengan tepat.' Latihan: buat laporan serupa untuk himpunan baru berisi $1105, 1387$, dan $1013$.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup laporan kajian kasus Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke rumpun 02 (kongruensi &amp; teorema sisa). <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Seksi 3.4–3.5; Conrad (Catatan UConn).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur hasil uji Fermat dan uji kuat tanpa memisahkan kolomnya sehingga perbandingan menjadi kabur.</p>

  </details>

  <details>
  <summary><h3>F. Peta kelanjutan ke rumpun kongruensi, residu kuadratik, dan RSA</h3></summary>

  <p><strong>Catatan:</strong> Mengarahkan pembaca pada tiga jalur lanjutan yang berakar dari konsep Buku 05.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga disiplin batas seri agar transisi ke Buku 06 dan rumpun berikutnya mulus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Rumpun 02 (Buku 06–09): pendalaman aritmetika kongruensi dan Teorema Sisa Tiongkok.</li><li>Rumpun 04: simbol Legendre/Jacobi, pseudoprime kuadratik, dan uji Euler-Jacobi (Solovay-Strassen).</li><li>Ilmu Komputer &amp; Aljabar Buku 35: algoritma keprimaan lanjut (AKS/ECPP) dan keamanan faktorisasi RSA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta seri: <code>Buku 05</code> &rarr; <code>Rumpun 02 (kongruensi)</code> &rarr; <code>Rumpun 04 (Euler-Jacobi)</code> | <code>Aljabar Buku 35 (RSA)</code>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jalur berikutnya sesuai minat: teori kongruensi formal, uji kuadratik, atau aplikasi kriptografi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pertanyaan lanjutan ke rumpun 04: 'Bagaimana cara menyempurnakan uji Euler dasar (Bab 7) menggunakan simbol Jacobi agar bilangan Carmichael tertangkap dengan peluang minimal $1/2$?' Latihan: petakan satu topik lanjutan ke cabang dan buku yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab navigasi penutup; tidak mengulas teknis RSA maupun hukum resiprositas kuadratik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh Buku 05 dalam kelompok 01. Keterbagian, Keprimaan, dan Faktorisasi. <em>Sumber rujukan:</em> Crandall &amp; Pomerance (2005), Bab 3–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melanjutkan langsung ke kriptografi RSA tanpa menguasai teori kongruensi dan teorema sisa terlebih dahulu.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Alford, W. R., Granville, A., &amp; Pomerance, C. (1994). There are infinitely many Carmichael numbers. <em>Annals of Mathematics</em>, 139(3), 703&ndash;722. DOI: <a href="https://doi.org/10.2307/2118576">10.2307/2118576</a>.</li>
  <li>Conrad, K. <em>Carmichael numbers and Korselt&rsquo;s criterion</em>. Expository Notes, University of Connecticut. <a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/carmichaelkorselt.pdf">kconrad.math.uconn.edu</a>.</li>
  <li>Crandall, R., &amp; Pomerance, C. (2005). <em>Prime Numbers: A Computational Perspective</em> (2nd ed.). Springer. ISBN 0-387-25282-7.</li>
  <li>Rabin, M. O. (1980). Probabilistic algorithm for testing primality. <em>Journal of Number Theory</em>, 12(1), 128&ndash;138. DOI: <a href="https://doi.org/10.1016/0022-314X(80)90084-0">10.1016/0022-314X(80)90084-0</a>.</li>
</ul>

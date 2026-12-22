<h1>Teorema Fermat Kecil, Wilson, dan Euler</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Teorema Kecil Fermat, Teorema Wilson, Teorema Euler, serta konsekuensi kelasnya; fungsi Euler phi beserta sifatnya menjadi milik Buku 10, kriteria Euler kuadratiknya menjadi milik rumpun 04, bukti lanjutannya melalui akar primitif menjadi milik Buku 13.</p>

<details>
<summary><h2>Bab 1: Gagasan teorema Fermat kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas gagasan teorema fermat kecil secara runtut melalui pangkat modulo prima, mengamati permutasi himpunan s = {1,...,p-1}, pencoretan faktor (p-1)! dan arah kontrapositif, kasus $a \equiv 0 \pmod{p}$ dan bentuk universal $a^p \equiv a$, uji balik dan batas berlakunya pada modulus komposit, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Pangkat modulo prima</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengamati keteraturan $a^{p-1} \equiv 1 \pmod{p}$ untuk bilangan prima $p$ dalam rangkaian gagasan teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab pangkat modulo prima, pembaca mampu mengamati keteraturan $a^{p-1} \equiv 1 \pmod{p}$ untuk bilangan prima $p$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengamati keteraturan $a^{p-1} \equiv 1 \pmod{p}$ untuk bilangan prima $p$.</li><li>Prasyarat: definisi kongruensi modulo dan bilangan prima.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada pangkat modulo prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $p$ bilangan prima dan $a$ bukan kelipatan $p$, maka $a^{p-1} \equiv 1 \pmod{p}$. Pola ini menyamakan pangkat tinggi dari semua residu tak nol menjadi $1$ tepat saat eksponen mencapai $p-1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja pangkat modulo prima: (1) pastikan prasyarat (definisi kongruensi modulo dan bilangan prima) terpenuhi; (2) jalankan prosedur inti untuk mengamati keteraturan $a^{p-1} \equiv 1 \pmod{p}$ untuk bilangan prima $p$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=7$, $2^6 = 64 \equiv 1$, $3^6 = 729 \equiv 1$, dan $5^6 \equiv 1 \pmod{7}$. Latihan: periksa nilai $a^{10} \bmod 11$ untuk $a=2,3,4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi dan pernyataan dasar; bukti formal dibahas pada subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini membuka fondasi seluruh buku dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira teorema ini berlaku tanpa syarat $p$ prima.</p>

  </details>

  <details>
  <summary><h3>B. Mengamati permutasi himpunan S = {1,...,p-1}</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memahami bukti ivory (1806) melalui perkalian $as \pmod{p}$ dalam rangkaian gagasan teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mengamati permutasi himpunan s = {1,...,p-1}, pembaca mampu memahami bukti ivory (1806) melalui perkalian $as \pmod{p}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memahami bukti Ivory (1806) melalui perkalian $aS \pmod{p}$.</li><li>Prasyarat: sifat pencoretan modulo prima.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mengamati permutasi himpunan s = {1,...,p-1}.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan seluruh anggota $S = \{1, 2, \dots, p-1\}$ oleh $a \not\equiv 0 \pmod{p}$ menghasilkan himpunan residu yang sama dalam urutan berbeda. Oleh karena itu hasil kali semua elemennya kongruen modulo $p$: $(p-1)! \equiv a^{p-1}(p-1)! \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mengamati permutasi himpunan s = {1,...,p-1}: (1) pastikan prasyarat (sifat pencoretan modulo prima) terpenuhi; (2) jalankan prosedur inti untuk memahami bukti ivory (1806) melalui perkalian $as \pmod{p}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=7$ dan $a=3$, $S=\{1,2,3,4,5,6\}$ dan $3S \equiv \{3,6,2,5,1,4\} \pmod{7}$ (permutasi tepat!). Latihan: susun $2S \bmod 11$ dan cocokkan anggotanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti permutasi klasik; bukti induksi binomial disajikan pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan $a \not\equiv 0 \pmod{p}$ sebelum menyimpulkan $aS$ sebuah permutasi.</p>

  </details>

  <details>
  <summary><h3>C. Pencoretan faktor (p-1)! dan arah kontrapositif</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menyelesaikan bukti serta menarik uji komposit cepat dalam rangkaian gagasan teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab pencoretan faktor (p-1)! dan arah kontrapositif, pembaca mampu menyelesaikan bukti serta menarik uji komposit cepat secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menyelesaikan bukti serta menarik uji komposit cepat.</li><li>Prasyarat: koprima $\gcd((p-1)!, p) = 1$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada pencoretan faktor (p-1)! dan arah kontrapositif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap faktor $1,2,\dots,p-1$ koprima dengan prima $p$, faktor $(p-1)!$ dapat dicoret dari kedua sisi menghasilkan $a^{p-1} \equiv 1 \pmod{p}$. Kontrapositifnya: bila $a^{n-1} \not\equiv 1 \pmod{n}$, maka $n$ pasti komposit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja pencoretan faktor (p-1)! dan arah kontrapositif: (1) pastikan prasyarat (koprima $\gcd((p-1)!, p) = 1$) terpenuhi; (2) jalankan prosedur inti untuk menyelesaikan bukti serta menarik uji komposit cepat; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=15$ dan $a=2$, $2^{14} \equiv 4 \not\equiv 1 \pmod{15}$, membuktikan $15$ komposit tanpa memfaktorkannya. Latihan: gunakan $a=2$ untuk membuktikan $n=21$ komposit.</p>

  <h4>Batas Cakupan</h4>
  <p>Implikasi satu arah; kelolosan uji tidak menjamin keprimaan (dibahas pada Buku 05).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $a^{n-1} \equiv 1 \pmod{n}$ cukup untuk menyimpulkan $n$ prima.</p>

  </details>

  <details>
  <summary><h3>D. Kasus $a \equiv 0 \pmod{p}$ dan bentuk universal $a^p \equiv a$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghilangkan pembatasan $p \nmid a$ dengan mengalikan kedua sisi dengan $a$ dalam rangkaian gagasan teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab kasus $a \equiv 0 \pmod{p}$ dan bentuk universal $a^p \equiv a$, pembaca mampu menghilangkan pembatasan $p \nmid a$ dengan mengalikan kedua sisi dengan $a$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghilangkan pembatasan $p \nmid a$ dengan mengalikan kedua sisi dengan $a$.</li><li>Prasyarat: kongruensi dasar perkalian.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada kasus $a \equiv 0 \pmod{p}$ dan bentuk universal $a^p \equiv a$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk $a^p \equiv a \pmod{p}$ berlaku untuk SEMUA bilangan bulat $a \in \mathbb{Z}$ termasuk kelipatan $p$. Saat $p \mid a$, kedua sisi sama-sama bernilai $0 \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja kasus $a \equiv 0 \pmod{p}$ dan bentuk universal $a^p \equiv a$: (1) pastikan prasyarat (kongruensi dasar perkalian) terpenuhi; (2) jalankan prosedur inti untuk menghilangkan pembatasan $p \nmid a$ dengan mengalikan kedua sisi dengan $a$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=5$ dan $a=10$, $10^5 \equiv 0 \equiv 10 \pmod{5}$; untuk $a=3$, $3^5 = 243 \equiv 3 \pmod{5}$. Latihan: verifikasi $a^7 \equiv a \pmod{7}$ untuk $a=-2$ dan $a=14$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk tanpa syarat koprima; penerapan polinom dibahas pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret $a$ dari $a^p \equiv a \pmod{p}$ tanpa memeriksa apakah $p \nmid a$.</p>

  </details>

  <details>
  <summary><h3>E. Uji balik dan batas berlakunya pada modulus komposit</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membedakan kegagalan fermat pada modulus komposit biasa dari pengecualian semu dalam rangkaian gagasan teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab uji balik dan batas berlakunya pada modulus komposit, pembaca mampu membedakan kegagalan fermat pada modulus komposit biasa dari pengecualian semu secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membedakan kegagalan Fermat pada modulus komposit biasa dari pengecualian semu.</li><li>Prasyarat: konteks modulus komposit kecil.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada uji balik dan batas berlakunya pada modulus komposit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada modulus komposit $m$, hampir semua basis $a$ gagal memenuhi $a^{m-1} \equiv 1 \pmod{m}$. Pengenalan kontras ini menjelaskan mengapa generalisasi ke komposit memerlukan fungsi Euler $\varphi(m)$ di Bab 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja uji balik dan batas berlakunya pada modulus komposit: (1) pastikan prasyarat (konteks modulus komposit kecil) terpenuhi; (2) jalankan prosedur inti untuk membedakan kegagalan fermat pada modulus komposit biasa dari pengecualian semu; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=9$, $2^8 = 256 \equiv 4 \pmod{9}$ dan untuk $m=12$, $5^{11} \equiv 5 \pmod{12}$. Latihan: bandingkan $2^{m-1} \bmod m$ untuk $m=7, 8, 9, 10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Motivasi transisi ke Teorema Euler; pseudoprime detailnya menjadi milik Buku 05.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 2. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rumus $a^{m-1} \equiv 1 \pmod{m}$ gagal hanya karena $m$ genap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pemakaian teorema Fermat kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemakaian teorema fermat kecil secara runtut melalui mereduksi eksponen raksasa modulo p-1, mereduksi basis besar sebelum memangkatkan, menara pangkat (eksponen bertingkat), menentukan keterbagian ekspresi $a^p - a$ oleh p, menentukan periode desimal pecahan 1/p, menghitung invers modulo prima $a^{-1} \equiv a^{p-2}$, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Mereduksi eksponen raksasa modulo p-1</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghitung $a^n \bmod p$ lewat $n \bmod (p-1)$ dalam rangkaian pemakaian teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mereduksi eksponen raksasa modulo p-1, pembaca mampu menghitung $a^n \bmod p$ lewat $n \bmod (p-1)$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghitung $a^n \bmod p$ lewat $n \bmod (p-1)$.</li><li>Prasyarat: pembagian euclid pada eksponen.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mereduksi eksponen raksasa modulo p-1.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $p$ prima dan $p \nmid a$, tulis $n = q(p-1) + r$ dengan $0 \le r < p-1$. Maka $a^n = (a^{p-1})^q a^r \equiv 1^q \cdot a^r = a^r \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mereduksi eksponen raksasa modulo p-1: (1) pastikan prasyarat (pembagian euclid pada eksponen) terpenuhi; (2) jalankan prosedur inti untuk menghitung $a^n \bmod p$ lewat $n \bmod (p-1)$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $2^{100} \bmod 13$. Karena $p-1=12$ dan $100 = 8(12) + 4$, maka $2^{100} \equiv 2^4 = 16 \equiv 3 \pmod{13}$. Latihan: hitung $5^{2026} \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi eksponen satu lapis untuk modulus prima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 1 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen $n$ modulo $p$ alih-alih modulo $p-1$.</p>

  </details>

  <details>
  <summary><h3>B. Mereduksi basis besar sebelum memangkatkan</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggabungkan reduksi basis modulo $p$ dan eksponen modulo $p-1$ dalam rangkaian pemakaian teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mereduksi basis besar sebelum memangkatkan, pembaca mampu menggabungkan reduksi basis modulo $p$ dan eksponen modulo $p-1$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggabungkan reduksi basis modulo $p$ dan eksponen modulo $p-1$.</li><li>Prasyarat: aritmetik modulo dasar.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mereduksi basis besar sebelum memangkatkan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi dahulu basis $a \bmod p$ (termasuk memakai residu negatif kecil seperti $-1$ atau $-2$) sekaligus eksponen $n \bmod (p-1)$ agar kedua angka sekecil mungkin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mereduksi basis besar sebelum memangkatkan: (1) pastikan prasyarat (aritmetik modulo dasar) terpenuhi; (2) jalankan prosedur inti untuk menggabungkan reduksi basis modulo $p$ dan eksponen modulo $p-1$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $29^{1000} \bmod 17$: reduksi basis $29 \equiv 12 \equiv -5$ dan eksponen $1000 \bmod 16 = 8$, lalu hitung $(-5)^8 \bmod 17$. Bandingkan dengan $3^{1000} \bmod 17 = 16$. Latihan: hitung $37^{95} \bmod 13$.</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi kombinasi reduksi basis-eksponen.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mereduksi basis modulo $p-1$ dan eksponen modulo $p$ (terbalik!).</p>

  </details>

  <details>
  <summary><h3>C. Menara pangkat (eksponen bertingkat)</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mereduksi $a^{b^c} \bmod p$ dengan menghitung $b^c \bmod (p-1)$ dalam rangkaian pemakaian teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menara pangkat (eksponen bertingkat), pembaca mampu mereduksi $a^{b^c} \bmod p$ dengan menghitung $b^c \bmod (p-1)$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mereduksi $a^{b^c} \bmod p$ dengan menghitung $b^c \bmod (p-1)$.</li><li>Prasyarat: pembagian dua lapis eksponen.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menara pangkat (eksponen bertingkat).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menara pangkat $a^{b^c} \bmod p$ dengan $p \nmid a$, hitung dahulu $e = b^c \bmod (p-1)$ menggunakan Teorema Euler atau Fermat berulang, lalu hitung $a^e \bmod p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menara pangkat (eksponen bertingkat): (1) pastikan prasyarat (pembagian dua lapis eksponen) terpenuhi; (2) jalankan prosedur inti untuk mereduksi $a^{b^c} \bmod p$ dengan menghitung $b^c \bmod (p-1)$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $2^{3^{100}} \bmod 13$. Karena $p-1=12$, hitung $3^{100} \bmod 12$: $3^1=3, 3^2=9, 3^3=3$, sehingga pangkat genap selalu $9$; maka $2^9 = 512 \equiv 5 \pmod{13}$. Latihan: hitung $5^{2^{50}} \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan berulang untuk menara eksponen dua hingga tiga tingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mereduksi $b^c$ modulo $p$ padahal eksponen wajib direduksi modulo $p-1$.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan keterbagian ekspresi $a^p - a$ oleh p</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membuktikan sifat keterbagian berantai pada bilangan bulat dalam rangkaian pemakaian teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menentukan keterbagian ekspresi $a^p - a$ oleh p, pembaca mampu membuktikan sifat keterbagian berantai pada bilangan bulat secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membuktikan sifat keterbagian berantai pada bilangan bulat.</li><li>Prasyarat: bentuk $a^p \equiv a \pmod{p}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menentukan keterbagian ekspresi $a^p - a$ oleh p.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Fermat kecil kerap dipakai untuk membuktikan bahwa suatu bentuk aljabar seperti $n^5 - n$ habis dibagi $30 = 2 \cdot 3 \cdot 5$ atau $n^7 - n$ habis dibagi $42 = 2 \cdot 3 \cdot 7$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menentukan keterbagian ekspresi $a^p - a$ oleh p: (1) pastikan prasyarat (bentuk $a^p \equiv a \pmod{p}$) terpenuhi; (2) jalankan prosedur inti untuk membuktikan sifat keterbagian berantai pada bilangan bulat; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n^7 - n = n(n^6 - 1)$ habis dibagi $7$ (Fermat), habis dibagi $3$ (karena $n^7-n \equiv n^3-n \equiv 0$), dan habis dibagi $2$ (paritas sama). Karena $(2,3,7)$ koprima, $42 \mid (n^7 - n)$. Latihan: buktikan $30 \mid (n^5 - n)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi keterbagian polinom bilangan bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa faktor-faktor prima pembagi saling koprima saat menggabungkannya.</p>

  </details>

  <details>
  <summary><h3>E. Menentukan periode desimal pecahan 1/p</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengaitkan $10^{p-1} \equiv 1 \pmod{p}$ dengan panjang desimal berulang dalam rangkaian pemakaian teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menentukan periode desimal pecahan 1/p, pembaca mampu mengaitkan $10^{p-1} \equiv 1 \pmod{p}$ dengan panjang desimal berulang secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengaitkan $10^{p-1} \equiv 1 \pmod{p}$ dengan panjang desimal berulang.</li><li>Prasyarat: aritmetik pecahan basis $10$ dan $\gcd(10, p)=1$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menentukan periode desimal pecahan 1/p.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima $p \neq 2, 5$, berlaku $10^{p-1} \equiv 1 \pmod{p}$, sehingga panjang periode desimal berulang $1/p$ selalu membagi $p-1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menentukan periode desimal pecahan 1/p: (1) pastikan prasyarat (aritmetik pecahan basis $10$ dan $\gcd(10, p)=1$) terpenuhi; (2) jalankan prosedur inti untuk mengaitkan $10^{p-1} \equiv 1 \pmod{p}$ dengan panjang desimal berulang; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $10^6 \equiv 1 \pmod{7}$ dan panjang periode $1/7 = 0.\overline{142857}$ adalah $6$ (membagi $6$). Untuk $p=11$, panjang periode $1/11 = 0.\overline{09}$ adalah $2$ (membagi $10$). Latihan: uji pembagi $12$ untuk periode $1/13$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan awal dengan orde multiplikatif; kajian mendalam akar primitif menjadi milik Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira panjang periode selalu tepat sama dengan $p-1$ (kadang hanya pembagi sejatinya).</p>

  </details>

  <details>
  <summary><h3>F. Menghitung invers modulo prima $a^{-1} \equiv a^{p-2}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memanfaatkan $a \cdot a^{p-2} \equiv 1 \pmod{p}$ tanpa euclid diperluas dalam rangkaian pemakaian teorema fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menghitung invers modulo prima $a^{-1} \equiv a^{p-2}$, pembaca mampu memanfaatkan $a \cdot a^{p-2} \equiv 1 \pmod{p}$ tanpa euclid diperluas secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memanfaatkan $a \cdot a^{p-2} \equiv 1 \pmod{p}$ tanpa Euclid diperluas.</li><li>Prasyarat: eksponensiasi biner cepat.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menghitung invers modulo prima $a^{-1} \equiv a^{p-2}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima $p$ dan $a \not\equiv 0 \pmod{p}$, invers multiplikatif $a$ selalu diberikan oleh $a^{p-2} \bmod p$. Ini sangat praktis di dalam kode pemrograman ringkas maupun pembuktian aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menghitung invers modulo prima $a^{-1} \equiv a^{p-2}$: (1) pastikan prasyarat (eksponensiasi biner cepat) terpenuhi; (2) jalankan prosedur inti untuk memanfaatkan $a \cdot a^{p-2} \equiv 1 \pmod{p}$ tanpa euclid diperluas; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=13$ dan $a=5$, $5^{-1} \equiv 5^{11} \equiv 8 \pmod{13}$ (cek: $5 \cdot 8 = 40 \equiv 1$). Latihan: cari $4^{-1} \bmod 11$ melalui $4^9 \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Alternatif invers khusus modulus prima; rincian pangkat negatif dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 3. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $a^{m-2}$ untuk mencari invers pada modulus komposit $m$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bentuk ekuivalen teorema</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas bentuk ekuivalen teorema secara runtut melalui bentuk aditif-induktif $(a+1)^p \equiv a^p + 1$, bentuk jumlah dan selisih pangkat $(a+b)^p \equiv a^p + b^p$, bentuk faktorisasi polinom $x^p - x \equiv \prod_{k=0}^{p-1}(x-k)$, bentuk keterbagian $p \mid (a^{p-1} - 1)$ dan $p \mid (a^p - a)$, bentuk kombinatorika (kalung manik-manik berputar), dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Bentuk aditif-induktif $(a+1)^p \equiv a^p + 1$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membuktikan teorema fermat dengan induksi dan teorema binomial dalam rangkaian bentuk ekuivalen teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bentuk aditif-induktif $(a+1)^p \equiv a^p + 1$, pembaca mampu membuktikan teorema fermat dengan induksi dan teorema binomial secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membuktikan Teorema Fermat dengan induksi dan teorema binomial.</li><li>Prasyarat: koefisien binomial $\binom{p}{k}$ untuk prima $p$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bentuk aditif-induktif $(a+1)^p \equiv a^p + 1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima $p$ dan $1 \le k \le p-1$, $p \mid \binom{p}{k}$ karena $p$ ada di pembilang dan tidak terbatalkan oleh penyebut $k!(p-k)!$. Maka $(a+1)^p \equiv a^p + 1 \pmod{p}$, yang dengan induksi langsung memberi $a^p \equiv a \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bentuk aditif-induktif $(a+1)^p \equiv a^p + 1$: (1) pastikan prasyarat (koefisien binomial $\binom{p}{k}$ untuk prima $p$) terpenuhi; (2) jalankan prosedur inti untuk membuktikan teorema fermat dengan induksi dan teorema binomial; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=5$, $(a+1)^5 = a^5 + 5a^4 + 10a^3 + 10a^2 + 5a + 1 \equiv a^5 + 1 \pmod{5}$. Latihan: ekspansi $(a+1)^7 \bmod 7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti binomial klasik dan identitas Frobenius Freshman's Dream.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 2 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $p \mid \binom{p}{k}$ tetap berlaku untuk bilangan komposit $n$ (gagal pada $\binom{4}{2}=6$).</p>

  </details>

  <details>
  <summary><h3>B. Bentuk jumlah dan selisih pangkat $(a+b)^p \equiv a^p + b^p$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memperluas identitas freshman's dream pada dua variabel bulat dalam rangkaian bentuk ekuivalen teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bentuk jumlah dan selisih pangkat $(a+b)^p \equiv a^p + b^p$, pembaca mampu memperluas identitas freshman's dream pada dua variabel bulat secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memperluas identitas Freshman's Dream pada dua variabel bulat.</li><li>Prasyarat: koefisien binomial modulo prima.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bentuk jumlah dan selisih pangkat $(a+b)^p \equiv a^p + b^p$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam gelanggang $\mathbb{Z}/p\mathbb{Z}$ (karakteristik $p$), semua suku silang binomial hilang sehingga $(a+b)^p \equiv a^p + b^p \pmod{p}$ dan $(a-b)^p \equiv a^p - b^p \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bentuk jumlah dan selisih pangkat $(a+b)^p \equiv a^p + b^p$: (1) pastikan prasyarat (koefisien binomial modulo prima) terpenuhi; (2) jalankan prosedur inti untuk memperluas identitas freshman's dream pada dua variabel bulat; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=5$, $(2+3)^5 = 5^5 \equiv 0 \equiv 2^5 + 3^5 = 32 + 243 = 275 \equiv 0 \pmod{5}$. Latihan: buktikan $(a+b+c)^p \equiv a^p + b^p + c^p \pmod{p}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas aljabar modulo prima; teori lapangan hingga lengkap dibahas pada rumpun 07.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan $(a+b)^2 \equiv a^2+b^2 \pmod{p}$ untuk prima ganjil $p>2$.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk faktorisasi polinom $x^p - x \equiv \prod_{k=0}^{p-1}(x-k)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghubungkan teorema fermat dengan akar polinom di $\mathbb{z}/p\mathbb{z}$ dalam rangkaian bentuk ekuivalen teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bentuk faktorisasi polinom $x^p - x \equiv \prod_{k=0}^{p-1}(x-k)$, pembaca mampu menghubungkan teorema fermat dengan akar polinom di $\mathbb{z}/p\mathbb{z}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghubungkan Teorema Fermat dengan akar polinom di $\mathbb{Z}/p\mathbb{Z}$.</li><li>Prasyarat: teorema akar polinom atas lapangan $\mathbb{z}/p\mathbb{z}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bentuk faktorisasi polinom $x^p - x \equiv \prod_{k=0}^{p-1}(x-k)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap $k \in \{0,1,\dots,p-1\}$ merupakan akar dari $x^p - x \equiv 0 \pmod{p}$ dan polinom berderajat $p$ memiliki paling banyak $p$ akar di lapangan $\mathbb{Z}/p\mathbb{Z}$, polinom tersebut terfaktor sempurna menjadi $\prod_{k=0}^{p-1}(x-k)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bentuk faktorisasi polinom $x^p - x \equiv \prod_{k=0}^{p-1}(x-k)$: (1) pastikan prasyarat (teorema akar polinom atas lapangan $\mathbb{z}/p\mathbb{z}$) terpenuhi; (2) jalankan prosedur inti untuk menghubungkan teorema fermat dengan akar polinom di $\mathbb{z}/p\mathbb{z}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulo $5$, $x^5 - x \equiv x(x-1)(x-2)(x-3)(x-4) \pmod{5}$. Cek di $x=2$: $30 \equiv 0 \pmod{5}$. Latihan: verifikasi identitas faktorisasi ini untuk $p=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan menuju bukti alternatif Teorema Wilson melalui perbandingan koefisien.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira polinom derajat $n$ punya maksimal $n$ akar pada modulus komposit.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk keterbagian $p \mid (a^{p-1} - 1)$ dan $p \mid (a^p - a)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menulis ulang kongruensi dalam bahasa keterbagian klasik fermat dalam rangkaian bentuk ekuivalen teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bentuk keterbagian $p \mid (a^{p-1} - 1)$ dan $p \mid (a^p - a)$, pembaca mampu menulis ulang kongruensi dalam bahasa keterbagian klasik fermat secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menulis ulang kongruensi dalam bahasa keterbagian klasik Fermat.</li><li>Prasyarat: ekuivalensi $x \equiv y \pmod{p} \iff p \mid (x-y)$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bentuk keterbagian $p \mid (a^{p-1} - 1)$ dan $p \mid (a^p - a)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara historis Fermat menyatakan teoremanya tanpa notasi kongruensi Gauss: jika $p$ prima dan $p \nmid a$, maka $p$ membagi $a^{p-1}-1$. Versi modern mempermudah aljabar berantai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bentuk keterbagian $p \mid (a^{p-1} - 1)$ dan $p \mid (a^p - a)$: (1) pastikan prasyarat (ekuivalensi $x \equiv y \pmod{p} \iff p \mid (x-y)$) terpenuhi; (2) jalankan prosedur inti untuk menulis ulang kongruensi dalam bahasa keterbagian klasik fermat; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=7$ dan $a=3$, $3^6 - 1 = 728 = 7 \times 104$. Latihan: tunjukkan $11 \mid (2^{10} - 1)$ dengan faktorisasi $2^{10}-1 = (2^5-1)(2^5+1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi keterbagian historis versus notasi kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memfaktorkan $a^{p-1}-1$ tanpa memanfaatkan selisih kuadrat saat $p$ ganjil.</p>

  </details>

  <details>
  <summary><h3>E. Bentuk kombinatorika (kalung manik-manik berputar)</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada tafsir visual jumlah pola kalung $p$ manik dari $a$ warna dalam rangkaian bentuk ekuivalen teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bentuk kombinatorika (kalung manik-manik berputar), pembaca mampu tafsir visual jumlah pola kalung $p$ manik dari $a$ warna secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Tafsir visual jumlah pola kalung $p$ manik dari $a$ warna.</li><li>Prasyarat: aksi siklis grup berorde $p$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bentuk kombinatorika (kalung manik-manik berputar).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari $a^p$ untaian panjang $p$ dengan $a$ warna, tepat $a$ untaian berwarna seragam. Sisa $a^p - a$ untaian tak seragam terkelompok rapi dalam orbit rotasi berukuran tepat $p$ karena $p$ prima, sehingga $p \mid (a^p - a)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bentuk kombinatorika (kalung manik-manik berputar): (1) pastikan prasyarat (aksi siklis grup berorde $p$) terpenuhi; (2) jalankan prosedur inti untuk tafsir visual jumlah pola kalung $p$ manik dari $a$ warna; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=3, a=2$, ada $2^3=8$ untaian; $2$ seragam (AAA, BBB) dan $6$ sisanya membentuk $2$ orbit rotasi: $\{AAB, ABA, BAA\}$ dan $\{ABB, BBA, BAB\}$. Latihan: hitung banyaknya orbit untuk $p=5, a=2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tafsir kombinatoris untuk intuisi non-aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 4. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan argumen ukuran orbit tetap $p$ untuk panjang kalung komposit $n$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teorema Wilson</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teorema wilson secara runtut melalui pernyataan formal $(p-1)! \equiv -1 \pmod{p}$, bukti pemasangan setiap elemen dengan inversnya, menurunkan $(p-2)! \equiv 1 \pmod{p}$, menghitung faktorial lebih mundur $(p-3)!$ dan $(p-4)!$, kaitan setengah-faktorial $((p-1)/2)!^2 \equiv (-1)^{(p+1)/2}$, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Pernyataan formal $(p-1)! \equiv -1 \pmod{p}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghitung faktorial tepat sebelum bilangan prima $p$ dalam rangkaian teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab pernyataan formal $(p-1)! \equiv -1 \pmod{p}$, pembaca mampu menghitung faktorial tepat sebelum bilangan prima $p$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghitung faktorial tepat sebelum bilangan prima $p$.</li><li>Prasyarat: notasi faktorial dan residu negatif $-1 \equiv p-1$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada pernyataan formal $(p-1)! \equiv -1 \pmod{p}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat $p \ge 2$, berlaku $(p-1)! \equiv -1 \pmod{p}$ jika dan hanya jika $p$ merupakan bilangan prima. Berbeda dari Fermat kecil, Wilson adalah syarat perlu sekaligus cukup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja pernyataan formal $(p-1)! \equiv -1 \pmod{p}$: (1) pastikan prasyarat (notasi faktorial dan residu negatif $-1 \equiv p-1$) terpenuhi; (2) jalankan prosedur inti untuk menghitung faktorial tepat sebelum bilangan prima $p$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $p=2: 1!=1\equiv -1(2)$; $p=5: 4!=24\equiv -1(5)$; $p=7: 6!=720\equiv -1(7)$; $p=11: 10!\equiv 10 \equiv -1 \pmod{11}$. Latihan: periksa $p=3$ dan $p=13$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan resmi dua arah (bi-implikasi) Teorema Wilson.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 3 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $(p-1)! \equiv 1 \pmod{p}$ alih-alih $-1 \pmod{p}$.</p>

  </details>

  <details>
  <summary><h3>B. Bukti pemasangan setiap elemen dengan inversnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memasangkan residu $\{2, \dots, p-2\}$ menjadi pasangan berhasil kali $1$ dalam rangkaian teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bukti pemasangan setiap elemen dengan inversnya, pembaca mampu memasangkan residu $\{2, \dots, p-2\}$ menjadi pasangan berhasil kali $1$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memasangkan residu $\{2, \dots, p-2\}$ menjadi pasangan berhasil kali $1$.</li><li>Prasyarat: invers modular unik di lapangan $\mathbb{z}/p\mathbb{z}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bukti pemasangan setiap elemen dengan inversnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elemen yang sama dengan inversnya sendiri memenuhi $x^2 \equiv 1 \pmod{p} \iff p \mid (x-1)(x+1)$, sehingga hanya $x=1$ dan $x=p-1$. Seluruh $(p-3)$ elemen sisanya terpasang habis dalam pasangan $\{x, x^{-1}\}$ berhasil kali $1$, menyisakan $(p-1)! \equiv 1 \cdot (p-1) \equiv -1 \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bukti pemasangan setiap elemen dengan inversnya: (1) pastikan prasyarat (invers modular unik di lapangan $\mathbb{z}/p\mathbb{z}$) terpenuhi; (2) jalankan prosedur inti untuk memasangkan residu $\{2, \dots, p-2\}$ menjadi pasangan berhasil kali $1$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=11$, pasangan invers di $\{2,\dots,9\}$ adalah $(2,6), (3,4), (5,9), (7,8)$ (semua berhasil kali $\equiv 1 \pmod{11}$), tersisa $1 \cdot 10 = 10 \equiv -1 \pmod{11}$. Latihan: pasangkan elemen $\{2,\dots,11\}$ modulo $13$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti pemasangan invers standar.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> PlanetMath, <em>Proof of Wilson&rsquo;s Theorem</em> (<a href="https://planetmath.org/proofofwilsonstheorem">planetmath.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $x=1$ dan $x=p-1$ juga harus dipasangkan dengan elemen lain.</p>

  </details>

  <details>
  <summary><h3>C. Menurunkan $(p-2)! \equiv 1 \pmod{p}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mencoret faktor $(p-1) \equiv -1$ dari kedua sisi wilson dalam rangkaian teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menurunkan $(p-2)! \equiv 1 \pmod{p}$, pembaca mampu mencoret faktor $(p-1) \equiv -1$ dari kedua sisi wilson secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mencoret faktor $(p-1) \equiv -1$ dari kedua sisi Wilson.</li><li>Prasyarat: perkalian kedua sisi oleh $-1$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menurunkan $(p-2)! \equiv 1 \pmod{p}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari $(p-1)(p-2)! \equiv -1 \pmod{p}$ dan $(p-1) \equiv -1 \pmod{p}$, diperoleh $(-1)(p-2)! \equiv -1 \pmod{p}$, sehingga $(p-2)! \equiv 1 \pmod{p}$ untuk setiap prima $p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menurunkan $(p-2)! \equiv 1 \pmod{p}$: (1) pastikan prasyarat (perkalian kedua sisi oleh $-1$) terpenuhi; (2) jalankan prosedur inti untuk mencoret faktor $(p-1) \equiv -1$ dari kedua sisi wilson; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=13$, $11! \equiv 1 \pmod{13}$; untuk $p=17$, $15! \equiv 1 \pmod{17}$. Latihan: hitung $14! \bmod 17$ dari $(p-2)!$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk praktis untuk menghitung faktorial di dekat $p$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda $-1$ menjadi $+1$ saat mencoret $(p-1)$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung faktorial lebih mundur $(p-3)!$ dan $(p-4)!$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memanfaatkan invers faktor-faktor kecil modulo $p$ dalam rangkaian teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menghitung faktorial lebih mundur $(p-3)!$ dan $(p-4)!$, pembaca mampu memanfaatkan invers faktor-faktor kecil modulo $p$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memanfaatkan invers faktor-faktor kecil modulo $p$.</li><li>Prasyarat: kombinasi $(p-2)! \equiv 1$ dengan invers $(-2)^{-1}, (-3)^{-1}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menghitung faktorial lebih mundur $(p-3)!$ dan $(p-4)!$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari $(p-2)(p-3)! \equiv 1 \pmod{p}$ dan $(p-2) \equiv -2 \pmod{p}$, didapat $(p-3)! \equiv (-2)^{-1} \equiv (p-1)/2 \pmod{p}$ untuk setiap prima ganjil $p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menghitung faktorial lebih mundur $(p-3)!$ dan $(p-4)!$: (1) pastikan prasyarat (kombinasi $(p-2)! \equiv 1$ dengan invers $(-2)^{-1}, (-3)^{-1}$) terpenuhi; (2) jalankan prosedur inti untuk memanfaatkan invers faktor-faktor kecil modulo $p$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=13$, $10! \equiv (13-1)/2 = 6 \pmod{13}$ (cek: $11 \cdot 6 = 66 \equiv 1 \pmod{13}$). Untuk $p=17$, $14! \equiv 8 \pmod{17}$. Latihan: hitung $13! \bmod 17$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pola reduksi mundur untuk $(p-k)!$ dengan $k$ kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $(p-3)! \equiv -1/2$ tanpa mengubahnya menjadi residu bulat modulo $p$.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan setengah-faktorial $((p-1)/2)!^2 \equiv (-1)^{(p+1)/2}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengubah $(p-1)!$ menjadi kuadrat faktorial setengah dalam rangkaian teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab kaitan setengah-faktorial $((p-1)/2)!^2 \equiv (-1)^{(p+1)/2}$, pembaca mampu mengubah $(p-1)!$ menjadi kuadrat faktorial setengah secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengubah $(p-1)!$ menjadi kuadrat faktorial setengah.</li><li>Prasyarat: penggantian faktor $(p-k) \equiv -k \pmod{p}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada kaitan setengah-faktorial $((p-1)/2)!^2 \equiv (-1)^{(p+1)/2}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangkan separuh atas $\{p-1, \dots, (p+1)/2\}$ sebagai $\{-1, \dots, -(p-1)/2\}$. Ada $(p-1)/2$ tanda minus, sehingga $(p-1)! \equiv (-1)^{(p-1)/2} ((p-1)/2)!^2 \equiv -1 \pmod{p}$, memberi $((p-1)/2)!^2 \equiv (-1)^{(p+1)/2} \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja kaitan setengah-faktorial $((p-1)/2)!^2 \equiv (-1)^{(p+1)/2}$: (1) pastikan prasyarat (penggantian faktor $(p-k) \equiv -k \pmod{p}$) terpenuhi; (2) jalankan prosedur inti untuk mengubah $(p-1)!$ menjadi kuadrat faktorial setengah; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=13$ ($p \equiv 1 \pmod{4}$), $(p+1)/2=7$ (ganjil), sehingga $6!^2 \equiv -1 \pmod{13}$; cek $6! \bmod 13 = 5$ dan $5^2=25\equiv -1$. Latihan: uji untuk $p=17$ dan $p=11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Akibat terkenal Wilson yang mengonstruksi akar kuadrat dari $-1$ modulo $p \equiv 1 \pmod{4}$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 5. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda eksponen $(-1)^{(p-1)/2}$ vs $(-1)^{(p+1)/2}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Tafsiran balik teorema Wilson</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tafsiran balik teorema wilson secara runtut melalui bukti arah sebaliknya: jika komposit, $(n-1)! \not\equiv -1$, mengapa $n=4$ menjadi satu-satunya komposit bersisa tak nol, karakterisasi prima absolut secara teoretis, menguji $(n-1)! \bmod n$ pada tabel kecil $n=2$ hingga $15$, generalisasi gauss atas teorema wilson, bukti alternatif wilson dari perbandingan koefisien polinom, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Bukti arah sebaliknya: jika komposit, $(n-1)! \not\equiv -1$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membuktikan $n \mid (n-1)!$ atau kasus khusus $n=4$ dalam rangkaian tafsiran balik teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bukti arah sebaliknya: jika komposit, $(n-1)! \not\equiv -1$, pembaca mampu membuktikan $n \mid (n-1)!$ atau kasus khusus $n=4$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membuktikan $n \mid (n-1)!$ atau kasus khusus $n=4$.</li><li>Prasyarat: keterbagian faktor sejati $1 < d < n$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bukti arah sebaliknya: jika komposit, $(n-1)! \not\equiv -1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n$ komposit, ia punya faktor sejati $d$ dengan $1 < d < n$. Maka $d \mid (n-1)!$. Andaikan $(n-1)! \equiv -1 \pmod{n}$, maka $d \mid -1$, kontradiksi! Jadi untuk setiap komposit $n > 4$, $(n-1)! \equiv 0 \pmod{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bukti arah sebaliknya: jika komposit, $(n-1)! \not\equiv -1$: (1) pastikan prasyarat (keterbagian faktor sejati $1 < d < n$) terpenuhi; (2) jalankan prosedur inti untuk membuktikan $n \mid (n-1)!$ atau kasus khusus $n=4$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=6$, $5!=120 \equiv 0 \pmod{6}$; untuk $n=9$, $8!=40320 \equiv 0 \pmod{9}$. Latihan: periksa $n=8$ dan $n=10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti kebalikan Teorema Wilson untuk seluruh komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 4 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> PlanetMath, <em>Proof of Wilson&rsquo;s Theorem</em> (<a href="https://planetmath.org/proofofwilsonstheorem">planetmath.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $(n-1)! \equiv 0 \pmod{n}$ berlaku untuk semua bilangan komposit tanpa mengecualikan $n=4$.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa $n=4$ menjadi satu-satunya komposit bersisa tak nol</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menganalisis kasus kuadrat prima $n = p^2$ dalam rangkaian tafsiran balik teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mengapa $n=4$ menjadi satu-satunya komposit bersisa tak nol, pembaca mampu menganalisis kasus kuadrat prima $n = p^2$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menganalisis kasus kuadrat prima $n = p^2$.</li><li>Prasyarat: faktor $p$ dan $2p$ dalam $(n-1)!$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mengapa $n=4$ menjadi satu-satunya komposit bersisa tak nol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=p^2$ dengan $p \ge 3$, kedua kelipatan berbeda $p$ dan $2p$ sama-sama $< p^2$, sehingga $p^2 \mid (p^2-1)!$. Hanya pada $p=2$ ($n=4$) di mana $2p = 4$ tidak masuk $(3)!$, sehingga $3! = 6 \equiv 2 \pmod{4}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mengapa $n=4$ menjadi satu-satunya komposit bersisa tak nol: (1) pastikan prasyarat (faktor $p$ dan $2p$ dalam $(n-1)!$) terpenuhi; (2) jalankan prosedur inti untuk menganalisis kasus kuadrat prima $n = p^2$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=4 \implies 3! = 6 \equiv 2 \pmod{4}$; $n=9 \implies 8! = 40320 = 9 \times 4480 \equiv 0 \pmod{9}$. Latihan: tunjukkan $p$ dan $2p$ berbeda dan kurang dari $p^2$ untuk $p \ge 3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi lengkap nilai $(n-1)! \bmod n$ untuk seluruh $n \ge 2$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ada bilangan kuadrat prima lain selain $4$ yang tidak memenuhi $(n-1)! \equiv 0 \pmod{n}$.</p>

  </details>

  <details>
  <summary><h3>C. Karakterisasi prima absolut secara teoretis</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menilai mengapa wilson eksak tetapi tidak praktis secara komputasi dalam rangkaian tafsiran balik teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab karakterisasi prima absolut secara teoretis, pembaca mampu menilai mengapa wilson eksak tetapi tidak praktis secara komputasi secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menilai mengapa Wilson eksak tetapi tidak praktis secara komputasi.</li><li>Prasyarat: kompleksitas faktorial $o(n)$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada karakterisasi prima absolut secara teoretis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Wilson adalah satu-satunya uji keprimaan dasar yang 100% eksak tanpa pengecualian Carmichael. Namun menghitung $(n-1)! \bmod n$ membutuhkan $n-2$ perkalian, jauh lebih lambat dari pembagian percobaan $O(\sqrt{n})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja karakterisasi prima absolut secara teoretis: (1) pastikan prasyarat (kompleksitas faktorial $o(n)$) terpenuhi; (2) jalankan prosedur inti untuk menilai mengapa wilson eksak tetapi tidak praktis secara komputasi; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n \approx 10^{12}$, pembagian percobaan memerlukan maksimal $10^6$ uji, sedangkan Wilson menuntut $10^{12}$ perkalian. Latihan: bandingkan jumlah operasi Fermat vs Wilson untuk $n=1009$.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi kompleksitas komputasi uji Wilson.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyarankan implementasi Wilson langsung sebagai algoritma uji keprimaan aplikasi nyata.</p>

  </details>

  <details>
  <summary><h3>D. Menguji $(n-1)! \bmod n$ pada tabel kecil $n=2$ hingga $15$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memetakan pola $-1, 0,$ dan $2$ pada seluruh bilangan bulat awal dalam rangkaian tafsiran balik teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menguji $(n-1)! \bmod n$ pada tabel kecil $n=2$ hingga $15$, pembaca mampu memetakan pola $-1, 0,$ dan $2$ pada seluruh bilangan bulat awal secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memetakan pola $-1, 0,$ dan $2$ pada seluruh bilangan bulat awal.</li><li>Prasyarat: perhitungan faktorial bertahap modulo $n$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menguji $(n-1)! \bmod n$ pada tabel kecil $n=2$ hingga $15$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kemungkinan nilai $(n-1)! \bmod n$: bernilai $n-1$ ($\equiv -1$) tepat saat $n$ prima, bernilai $2$ tepat saat $n=4$, dan bernilai $0$ untuk seluruh bilangan komposit lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menguji $(n-1)! \bmod n$ pada tabel kecil $n=2$ hingga $15$: (1) pastikan prasyarat (perhitungan faktorial bertahap modulo $n$) terpenuhi; (2) jalankan prosedur inti untuk memetakan pola $-1, 0,$ dan $2$ pada seluruh bilangan bulat awal; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ringkasan nilai: $n=2\to 1, 3\to 2, 4\to 2, 5\to 4, 6\to 0, 7\to 6, 8\to 0, 9\to 0, 10\to 0, 11\to 10$. Latihan: lengkapi tabel untuk $n=12, 13, 14, 15$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel rujukan empiris nilai $(n-1)! \bmod n$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk $n=2$, $n-1 = 1 \equiv -1 \pmod{2}$.</p>

  </details>

  <details>
  <summary><h3>E. Generalisasi Gauss atas Teorema Wilson</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memahami hasil kali seluruh unit modulo $m$ untuk sembarang $m$ dalam rangkaian tafsiran balik teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab generalisasi gauss atas teorema wilson, pembaca mampu memahami hasil kali seluruh unit modulo $m$ untuk sembarang $m$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memahami hasil kali seluruh unit modulo $m$ untuk sembarang $m$.</li><li>Prasyarat: grup unit $(\mathbb{z}/m\mathbb{z})^\times$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada generalisasi gauss atas teorema wilson.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gauss membuktikan bahwa hasil kali seluruh bilangan $1 \le k \le m$ yang koprima dengan $m$ kongruen $-1 \pmod{m}$ bila $m \in \{4, p^k, 2p^k\}$ (dengan $p$ prima ganjil), dan kongruen $+1 \pmod{m}$ selain itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja generalisasi gauss atas teorema wilson: (1) pastikan prasyarat (grup unit $(\mathbb{z}/m\mathbb{z})^\times$) terpenuhi; (2) jalankan prosedur inti untuk memahami hasil kali seluruh unit modulo $m$ untuk sembarang $m$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=8$, unitnya $\{1,3,5,7\}$ dengan hasil kali $105 \equiv 1 \pmod{8}$; untuk $m=9$, unitnya $\{1,2,4,5,7,8\}$ dengan hasil kali $2240 \equiv -1 \pmod{9}$. Latihan: uji $m=10$ dan $m=12$.</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi struktural Wilson; bukti akar primitif dirujuk ke Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil kali unit selalu $-1$ untuk setiap modulus $m$.</p>

  </details>

  <details>
  <summary><h3>F. Bukti alternatif Wilson dari perbandingan koefisien polinom</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menurunkan $(p-1)! \equiv -1 \pmod{p}$ dari identitas bab 3c dalam rangkaian tafsiran balik teorema wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bukti alternatif wilson dari perbandingan koefisien polinom, pembaca mampu menurunkan $(p-1)! \equiv -1 \pmod{p}$ dari identitas bab 3c secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menurunkan $(p-1)! \equiv -1 \pmod{p}$ dari identitas Bab 3C.</li><li>Prasyarat: polinom $x^{p-1} - 1 \equiv \prod_{k=1}^{p-1}(x-k) \pmod{p}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bukti alternatif wilson dari perbandingan koefisien polinom.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi suku konstan ($x=0$) pada kedua sisi kongruensi polinom $x^{p-1}-1 \equiv \prod_{k=1}^{p-1}(x-k) \pmod{p}$ memberi $-1 \equiv (-1)^{p-1}(p-1)! \pmod{p}$. Untuk prima ganjil $p$, $(-1)^{p-1}=1$, langsung menghasilkan $(p-1)! \equiv -1 \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bukti alternatif wilson dari perbandingan koefisien polinom: (1) pastikan prasyarat (polinom $x^{p-1} - 1 \equiv \prod_{k=1}^{p-1}(x-k) \pmod{p}$) terpenuhi; (2) jalankan prosedur inti untuk menurunkan $(p-1)! \equiv -1 \pmod{p}$ dari identitas bab 3c; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=5$, $x^4-1 \equiv (x-1)(x-2)(x-3)(x-4) \pmod{5}$; di $x=0$: $-1 \equiv (-1)(-2)(-3)(-4) = 24 \equiv -1 \pmod{5}$. Latihan: cek di $x=0$ untuk $p=7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Koneksi langsung antara Teorema Fermat dan Teorema Wilson.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 6. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan kasus $p=2$ yang diperiksa terpisah ($1! \equiv -1 \pmod{2}$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema Euler</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teorema euler secara runtut melalui generalisasi dari prima ke modulus komposit m, bukti permutasi pada sistem residu tereduksi, menghitung $\varphi(m)$ yang dibutuhkan secara ringkas, kasus $\gcd(a, m) > 1$ dan pengantar reduksi aman, generalisasi conrad: $a^m \equiv a^{m-\varphi(m)} \pmod{m}$ untuk semua $a$, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Generalisasi dari prima ke modulus komposit m</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memahami transisi syarat $p \nmid a$ menjadi $\gcd(a, m) = 1$ dalam rangkaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab generalisasi dari prima ke modulus komposit m, pembaca mampu memahami transisi syarat $p \nmid a$ menjadi $\gcd(a, m) = 1$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memahami transisi syarat $p \nmid a$ menjadi $\gcd(a, m) = 1$.</li><li>Prasyarat: definisi grup unit dan fungsi totien euler $\varphi(m)$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada generalisasi dari prima ke modulus komposit m.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Euler menyatakan: untuk setiap bilangan bulat positif $m \ge 2$ dan $a$ dengan $\gcd(a, m) = 1$, berlaku $a^{\varphi(m)} \equiv 1 \pmod{m}$. Ketika $m = p$ prima, $\varphi(p) = p-1$, sehingga Teorema Fermat kecil adalah kasus khususnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja generalisasi dari prima ke modulus komposit m: (1) pastikan prasyarat (definisi grup unit dan fungsi totien euler $\varphi(m)$) terpenuhi; (2) jalankan prosedur inti untuk memahami transisi syarat $p \nmid a$ menjadi $\gcd(a, m) = 1$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=10$, $\varphi(10)=4$ (unit: $\{1,3,7,9\}$); maka $3^4 = 81 \equiv 1 \pmod{10}$ dan $7^4 = 2401 \equiv 1 \pmod{10}$. Latihan: periksa $a^{\varphi(12)} \bmod 12$ untuk $a=5$ dan $a=7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan dasar Teorema Euler; teori lengkap fungsi $\varphi$ menjadi milik Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 5 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan $a^{\varphi(m)} \equiv 1 \pmod{m}$ pada basis yang tidak koprima dengan $m$ (mis. $2^4 \equiv 6 \not\equiv 1 \pmod{10}$).</p>

  </details>

  <details>
  <summary><h3>B. Bukti permutasi pada sistem residu tereduksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengadaptasi bukti fermat dari $s=\{1,\dots,p-1\}$ ke $u_m$ dalam rangkaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab bukti permutasi pada sistem residu tereduksi, pembaca mampu mengadaptasi bukti fermat dari $s=\{1,\dots,p-1\}$ ke $u_m$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengadaptasi bukti Fermat dari $S=\{1,\dots,p-1\}$ ke $U_m$.</li><li>Prasyarat: sifat tertutup dan pencoretan elemen terbalikkan.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada bukti permutasi pada sistem residu tereduksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan $U_m = \{u_1, \dots, u_{\varphi(m)}\}$ adalah himpunan residu koprima dengan $m$. Jika $\gcd(a,m)=1$, himpunan $aU_m$ memetakan $U_m$ secara bijektif ke dirinya sendiri modulo $m$. Perkalian dan pencoretan $\prod u_i$ memberi $a^{\varphi(m)} \equiv 1 \pmod{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja bukti permutasi pada sistem residu tereduksi: (1) pastikan prasyarat (sifat tertutup dan pencoretan elemen terbalikkan) terpenuhi; (2) jalankan prosedur inti untuk mengadaptasi bukti fermat dari $s=\{1,\dots,p-1\}$ ke $u_m$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=12$, $U_{12}=\{1,5,7,11\}$; kali $a=5$: $5U_{12} \equiv \{5,1,11,7\} \pmod{12}$ (permutasi tepat!). Latihan: buktikan $7U_{12} \equiv U_{12} \pmod{12}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti permutasi langsung untuk Teorema Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil semua elemen $1 \dots m-1$ padahal elemen tak koprima tidak bisa dicoret.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung $\varphi(m)$ yang dibutuhkan secara ringkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggunakan rumus produk prima $\varphi(m) = m \prod_{p\mid m}(1 - 1/p)$ dalam rangkaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menghitung $\varphi(m)$ yang dibutuhkan secara ringkas, pembaca mampu menggunakan rumus produk prima $\varphi(m) = m \prod_{p\mid m}(1 - 1/p)$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggunakan rumus produk prima $\varphi(m) = m \prod_{p\mid m}(1 - 1/p)$.</li><li>Prasyarat: faktorisasi prima modulus $m$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menghitung $\varphi(m)$ yang dibutuhkan secara ringkas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menerapkan Teorema Euler pada modulus komposit, hitung $\varphi(p^k) = p^{k-1}(p-1)$ dan kalikan antar pangkat prima berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menghitung $\varphi(m)$ yang dibutuhkan secara ringkas: (1) pastikan prasyarat (faktorisasi prima modulus $m$) terpenuhi; (2) jalankan prosedur inti untuk menggunakan rumus produk prima $\varphi(m) = m \prod_{p\mid m}(1 - 1/p)$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\varphi(100) = \varphi(4)\varphi(25) = 2 \times 20 = 40$; $\varphi(36) = \varphi(4)\varphi(9) = 2 \times 6 = 12$. Latihan: hitung $\varphi(72)$ dan $\varphi(120)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional $\varphi(m)$; pembuktian sifat multiplikatifnya berada di Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung $\varphi(p^k)$ sebagai $(p-1)^k$ alih-alih $p^{k-1}(p-1)$.</p>

  </details>

  <details>
  <summary><h3>D. Kasus $\gcd(a, m) > 1$ dan pengantar reduksi aman</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengamati mengapa $a^{\varphi(m)} \not\equiv 1 \pmod{m}$ bila ada faktor bersama dalam rangkaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab kasus $\gcd(a, m) > 1$ dan pengantar reduksi aman, pembaca mampu mengamati mengapa $a^{\varphi(m)} \not\equiv 1 \pmod{m}$ bila ada faktor bersama secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengamati mengapa $a^{\varphi(m)} \not\equiv 1 \pmod{m}$ bila ada faktor bersama.</li><li>Prasyarat: sifat keterbagian $\gcd(a,m) \mid a^k$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada kasus $\gcd(a, m) > 1$ dan pengantar reduksi aman.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $d = \gcd(a,m) > 1$, maka untuk setiap $k \ge 1$, $d \mid a^k$ sehingga $a^k$ tidak pernah kongruen $1$ modulo $m$. Untuk kasus ini gunakan pemisahan faktorisasi CRT atau identitas $a^m \equiv a^{m-\varphi(m)} \pmod{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja kasus $\gcd(a, m) > 1$ dan pengantar reduksi aman: (1) pastikan prasyarat (sifat keterbagian $\gcd(a,m) \mid a^k$) terpenuhi; (2) jalankan prosedur inti untuk mengamati mengapa $a^{\varphi(m)} \not\equiv 1 \pmod{m}$ bila ada faktor bersama; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=10$ dan $a=2$, $\gcd(2,10)=2>1$; deret $2^k \bmod 10$ adalah $2,4,8,6,2,4,\dots$ yang tidak pernah menyentuh $1$. Latihan: amati siklus $6^k \bmod 15$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas tegas hipotesis Teorema Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap membagi eksponen modulo $\varphi(m)$ saat basis $a$ berbagi faktor dengan $m$.</p>

  </details>

  <details>
  <summary><h3>E. Generalisasi Conrad: $a^m \equiv a^{m-\varphi(m)} \pmod{m}$ untuk semua $a$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menangani kasus basis tidak koprima tanpa crt untuk eksponen besar dalam rangkaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab generalisasi conrad: $a^m \equiv a^{m-\varphi(m)} \pmod{m}$ untuk semua $a$, pembaca mampu menangani kasus basis tidak koprima tanpa crt untuk eksponen besar secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menangani kasus basis tidak koprima tanpa CRT untuk eksponen besar.</li><li>Prasyarat: faktorisasi $m$ dan pangkat prima.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada generalisasi conrad: $a^m \equiv a^{m-\varphi(m)} \pmod{m}$ untuk semua $a$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagaimana dicatat Keith Conrad, kongruensi $a^m \equiv a^{m-\varphi(m)} \pmod{m}$ berlaku untuk seluruh bilangan bulat $a$ tanpa syarat $\gcd(a,m)=1$, memperluas bentuk $a^p \equiv a \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja generalisasi conrad: $a^m \equiv a^{m-\varphi(m)} \pmod{m}$ untuk semua $a$: (1) pastikan prasyarat (faktorisasi $m$ dan pangkat prima) terpenuhi; (2) jalankan prosedur inti untuk menangani kasus basis tidak koprima tanpa crt untuk eksponen besar; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=12, \varphi(12)=4$ dan $a=2$ (tidak koprima!): $2^{12} = 4096 \equiv 4 \pmod{12}$ dan $2^{12-4} = 2^8 = 256 \equiv 4 \pmod{12}$ — tepat sama! Latihan: periksa $a=3, m=12$.</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi aman untuk basis sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 7. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan pengurangan $m \to m-\varphi(m)$ jika eksponen awal kurang dari $m-\varphi(m)$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pemakaian teorema Euler</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pemakaian teorema euler secara runtut melalui mencari dua digit terakhir bilangan berpangkat, mencari digit terakhir dengan $\varphi(10) = 4$, menghitung invers modulo komposit $a^{-1} \equiv a^{\varphi(m)-1}$, menangani eksponen besar saat $\gcd(a, m) > 1$ via crt, reduksi pangkat untuk modulus hasil kali dua prima, menentukan periode desimal pecahan a/b umum, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Mencari dua digit terakhir bilangan berpangkat</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggunakan $\varphi(100) = 40$ untuk menghitung $a^n \bmod 100$ dalam rangkaian pemakaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mencari dua digit terakhir bilangan berpangkat, pembaca mampu menggunakan $\varphi(100) = 40$ untuk menghitung $a^n \bmod 100$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggunakan $\varphi(100) = 40$ untuk menghitung $a^n \bmod 100$.</li><li>Prasyarat: sifat $\gcd(a, 100) = 1$ dan siklus pangkat.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mencari dua digit terakhir bilangan berpangkat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua digit terakhir dari $a^n$ tepat sama dengan residu $a^n \bmod 100$. Bila digit akhir $a$ adalah $1, 3, 7,$ atau $9$, maka $\gcd(a,100)=1$ sehingga eksponen cukup direduksi modulo $40$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mencari dua digit terakhir bilangan berpangkat: (1) pastikan prasyarat (sifat $\gcd(a, 100) = 1$ dan siklus pangkat) terpenuhi; (2) jalankan prosedur inti untuk menggunakan $\varphi(100) = 40$ untuk menghitung $a^n \bmod 100$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cari dua digit terakhir $3^{2026}$. Karena $\gcd(3,100)=1$ dan $2026 \equiv 26 \pmod{40}$, maka $3^{2026} \equiv 3^{26} \equiv 29 \pmod{100}$. Latihan: cari dua digit terakhir $7^{1003}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi paling populer Teorema Euler untuk basis $10$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 6 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $\varphi(100)=40$, bukan $50$ atau $99$.</p>

  </details>

  <details>
  <summary><h3>B. Mencari digit terakhir dengan $\varphi(10) = 4$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menentukan siklus digit satuan $a^n \bmod 10$ dalam rangkaian pemakaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mencari digit terakhir dengan $\varphi(10) = 4$, pembaca mampu menentukan siklus digit satuan $a^n \bmod 10$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menentukan siklus digit satuan $a^n \bmod 10$.</li><li>Prasyarat: kombinasi euler dan paritas.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mencari digit terakhir dengan $\varphi(10) = 4$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a \in \{1,3,7,9\}$, $\varphi(10)=4$ menjamin digit akhir $a^n$ berulang paling lama tiap $4$ langkah. Untuk basis genap ($2,4,6,8$) siklus juga berulang tiap $4$ (atau $1$ untuk $6$) sejak $n \ge 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mencari digit terakhir dengan $\varphi(10) = 4$: (1) pastikan prasyarat (kombinasi euler dan paritas) terpenuhi; (2) jalankan prosedur inti untuk menentukan siklus digit satuan $a^n \bmod 10$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $7^{222} \equiv 7^{222 \bmod 4} = 7^2 = 49 \equiv 9 \pmod{10}$. Latihan: tentukan digit terakhir $9^{999}$ dan $3^{405}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi satu digit berbasis $\varphi(10)=4$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $7^0 = 1$ saat $n$ kelipatan $4$ pada basis tak koprima seperti $2^4 \equiv 6 \neq 1$.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung invers modulo komposit $a^{-1} \equiv a^{\varphi(m)-1}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menerapkan $a \cdot a^{\varphi(m)-1} \equiv 1 \pmod{m}$ dalam rangkaian pemakaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menghitung invers modulo komposit $a^{-1} \equiv a^{\varphi(m)-1}$, pembaca mampu menerapkan $a \cdot a^{\varphi(m)-1} \equiv 1 \pmod{m}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menerapkan $a \cdot a^{\varphi(m)-1} \equiv 1 \pmod{m}$.</li><li>Prasyarat: syarat $\gcd(a, m) = 1$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menghitung invers modulo komposit $a^{-1} \equiv a^{\varphi(m)-1}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\gcd(a, m) = 1$, maka invers $a$ modulo $m$ diberikan oleh $a^{\varphi(m)-1} \bmod m$, menggeneralisasi rumus $a^{p-2}$ milik Fermat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menghitung invers modulo komposit $a^{-1} \equiv a^{\varphi(m)-1}$: (1) pastikan prasyarat (syarat $\gcd(a, m) = 1$) terpenuhi; (2) jalankan prosedur inti untuk menerapkan $a \cdot a^{\varphi(m)-1} \equiv 1 \pmod{m}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cari $7^{-1} \bmod 12$. Karena $\varphi(12)=4$, $7^{-1} \equiv 7^3 = 343 \equiv 7 \pmod{12}$ (cek: $7\cdot 7=49\equiv 1$). Latihan: cari $3^{-1} \bmod 10$ via Euler.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus invers langsung untuk modulus komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $\varphi(m)-1$ tanpa mengetahui faktorisasi $m$.</p>

  </details>

  <details>
  <summary><h3>D. Menangani eksponen besar saat $\gcd(a, m) > 1$ via CRT</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memecah $m$ menjadi pangkat prima agar basis terpisah rapi dalam rangkaian pemakaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menangani eksponen besar saat $\gcd(a, m) > 1$ via crt, pembaca mampu memecah $m$ menjadi pangkat prima agar basis terpisah rapi secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memecah $m$ menjadi pangkat prima agar basis terpisah rapi.</li><li>Prasyarat: teorema sisa cina dan teorema euler.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menangani eksponen besar saat $\gcd(a, m) > 1$ via crt.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menghitung $2^{1000} \bmod 100$ ($\gcd(2,100)=2>1$), pecah menjadi mod $4$ dan mod $25$: $2^{1000} \equiv 0 \pmod{4}$, dan karena $\gcd(2,25)=1, \varphi(25)=20$, maka $2^{1000} \equiv 2^0 = 1 \pmod{25}$. CRT memberi $2^{1000} \equiv 76 \pmod{100}$ (verifikasi: $76 = 19(4)$ dan $76 = 3(25)+1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menangani eksponen besar saat $\gcd(a, m) > 1$ via crt: (1) pastikan prasyarat (teorema sisa cina dan teorema euler) terpenuhi; (2) jalankan prosedur inti untuk memecah $m$ menjadi pangkat prima agar basis terpisah rapi; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: verifikasi komputasi memberi $2^{1000} \bmod 100 = 76$. Latihan: hitung $2^{500} \bmod 100$ dengan metode CRT yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur aman bebas error untuk basis tidak koprima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mereduksi $2^{1000} \bmod 100$ menjadi $2^{1000 \bmod 40} = 2^0 = 1$ (salah besar!).</p>

  </details>

  <details>
  <summary><h3>E. Reduksi pangkat untuk modulus hasil kali dua prima</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghitung $a^n \bmod pq$ menggunakan $\varphi(pq) = (p-1)(q-1)$ dalam rangkaian pemakaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab reduksi pangkat untuk modulus hasil kali dua prima, pembaca mampu menghitung $a^n \bmod pq$ menggunakan $\varphi(pq) = (p-1)(q-1)$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghitung $a^n \bmod pq$ menggunakan $\varphi(pq) = (p-1)(q-1)$.</li><li>Prasyarat: faktorisasi $m = pq$ dengan $p, q$ prima berbeda.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada reduksi pangkat untuk modulus hasil kali dua prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $m = pq$ dan $\gcd(a, m) = 1$, eksponen dapat direduksi modulo $(p-1)(q-1)$ (bahkan lebih ketat lagi modulo $\operatorname{kpk}(p-1, q-1)$!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja reduksi pangkat untuk modulus hasil kali dua prima: (1) pastikan prasyarat (faktorisasi $m = pq$ dengan $p, q$ prima berbeda) terpenuhi; (2) jalankan prosedur inti untuk menghitung $a^n \bmod pq$ menggunakan $\varphi(pq) = (p-1)(q-1)$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $5^{37} \bmod 21$ ($21=3\cdot 7, \varphi=12$). Karena $37 \equiv 1 \pmod{12}$, maka $5^{37} \equiv 5^1 = 5 \pmod{21}$. Latihan: hitung $2^{100} \bmod 35$ memakai $\varphi(35)=24$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar matematis pemrosesan modulo semiprima (keamanan RSA menjadi milik cabang Aljabar).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\varphi(pq) = pq - 1$ alih-alih $(p-1)(q-1)$.</p>

  </details>

  <details>
  <summary><h3>F. Menentukan periode desimal pecahan a/b umum</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memperluas aturan periode dari $1/p$ ke $a/b$ dengan $\gcd(10, b) = 1$ dalam rangkaian pemakaian teorema euler.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menentukan periode desimal pecahan a/b umum, pembaca mampu memperluas aturan periode dari $1/p$ ke $a/b$ dengan $\gcd(10, b) = 1$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memperluas aturan periode dari $1/p$ ke $a/b$ dengan $\gcd(10, b) = 1$.</li><li>Prasyarat: teorema euler untuk basis $10$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menentukan periode desimal pecahan a/b umum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Conrad, panjang periode desimal berulang dari pecahan tereduksi $a/b$ ($\gcd(10,b)=1$) adalah eksponen positif terkecil $d$ sehingga $10^d \equiv 1 \pmod{b}$, yang pasti membagi $\varphi(b)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menentukan periode desimal pecahan a/b umum: (1) pastikan prasyarat (teorema euler untuk basis $10$) terpenuhi; (2) jalankan prosedur inti untuk memperluas aturan periode dari $1/p$ ke $a/b$ dengan $\gcd(10, b) = 1$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $b=21$, $\varphi(21)=12$. Uji pembagi $12$: $10^6 \equiv 1 \pmod{21}$ ($1/21 = 0.\overline{047619}$), berperiode $6 \mid 12$. Latihan: tentukan panjang periode $1/27$ ($\varphi(27)=18$).</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan ekspansi desimal berulang dan Teorema Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 8. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap panjang periode bergantung pada pembilang $a$ pada pecahan tereduksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Hubungan ketiga teorema</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hubungan ketiga teorema secara runtut melalui fermat kecil sebagai kasus khusus euler, perbedaan kekuatan logis: perlu vs perlu-dan-cukup, menurunkan wilson dari fermat melalui selisih hingga, perbandingan kerja komputasi ketiga teorema, memilih teorema paling tepat untuk satu soal, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Fermat kecil sebagai kasus khusus Euler</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membandingkan hipotesis dan kesimpulan keduanya pada tabel sejajar dalam rangkaian hubungan ketiga teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab fermat kecil sebagai kasus khusus euler, pembaca mampu membandingkan hipotesis dan kesimpulan keduanya pada tabel sejajar secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membandingkan hipotesis dan kesimpulan keduanya pada tabel sejajar.</li><li>Prasyarat: rumus $\varphi(p) = p-1$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada fermat kecil sebagai kasus khusus euler.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat modulus $m=p$ adalah prima, setiap residu tak nol koprima dengan $p$ dan $\varphi(p)=p-1$, sehingga Teorema Euler $a^{\varphi(m)} \equiv 1 \pmod{m}$ mengerucut tepat menjadi Teorema Fermat kecil $a^{p-1} \equiv 1 \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja fermat kecil sebagai kasus khusus euler: (1) pastikan prasyarat (rumus $\varphi(p) = p-1$) terpenuhi; (2) jalankan prosedur inti untuk membandingkan hipotesis dan kesimpulan keduanya pada tabel sejajar; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=7$, $\varphi(7)=6$, kedua teorema memberikan pernyataan identik $a^6 \equiv 1 \pmod{7}$. Latihan: sebutkan dua sifat yang dimiliki Euler namun tidak dimiliki Fermat kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Hierarki inklusi antara Fermat kecil dan Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 7 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Euler lebih lemah daripada Fermat kecil untuk bilangan prima.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan kekuatan logis: perlu vs perlu-dan-cukup</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membedakan uji fermat (hanya perlu) dari uji wilson (perlu dan cukup) dalam rangkaian hubungan ketiga teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab perbedaan kekuatan logis: perlu vs perlu-dan-cukup, pembaca mampu membedakan uji fermat (hanya perlu) dari uji wilson (perlu dan cukup) secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membedakan uji Fermat (hanya perlu) dari uji Wilson (perlu dan cukup).</li><li>Prasyarat: logika implikasi dan bi-implikasi.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada perbedaan kekuatan logis: perlu vs perlu-dan-cukup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fermat kecil hanya memberikan syarat perlu (bisa tertipu oleh bilangan Carmichael), sedangkan Wilson memberikan syarat perlu dan cukup ($\iff$) yang tidak pernah tertipu oleh bilangan komposit apa pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja perbedaan kekuatan logis: perlu vs perlu-dan-cukup: (1) pastikan prasyarat (logika implikasi dan bi-implikasi) terpenuhi; (2) jalankan prosedur inti untuk membedakan uji fermat (hanya perlu) dari uji wilson (perlu dan cukup); (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $561$ lolos $a^{560} \equiv 1 \pmod{561}$ untuk semua $a$ koprima dengan $561$, tetapi gagal mutlak pada Wilson karena $560! \equiv 0 \not\equiv -1 \pmod{561}$. Latihan: jelaskan mengapa Euler juga bukan uji keprimaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kekuatan logis ketiga teorema.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kekuatan logis uji Fermat dan uji Wilson.</p>

  </details>

  <details>
  <summary><h3>C. Menurunkan Wilson dari Fermat melalui selisih hingga</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghubungkan $(p-1)!$ dengan jumlah selisih ke-$(p-1)$ dari $k^{p-1}$ dalam rangkaian hubungan ketiga teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menurunkan wilson dari fermat melalui selisih hingga, pembaca mampu menghubungkan $(p-1)!$ dengan jumlah selisih ke-$(p-1)$ dari $k^{p-1}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghubungkan $(p-1)!$ dengan jumlah selisih ke-$(p-1)$ dari $k^{p-1}$.</li><li>Prasyarat: teorema selisih hingga lagrange.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menurunkan wilson dari fermat melalui selisih hingga.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara aljabar, perbedaan tingkat ke-$n$ dari $x^n$ selalu konstan sama dengan $n!$. Menerapkannya pada $f(x) = x^{p-1}$ modulo $p$ dengan $f(0)=0$ dan $f(k) \equiv 1$ untuk $1\le k \le p-1$ menghasilkan $(p-1)! \equiv -1 \pmod{p}$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menurunkan wilson dari fermat melalui selisih hingga: (1) pastikan prasyarat (teorema selisih hingga lagrange) terpenuhi; (2) jalankan prosedur inti untuk menghubungkan $(p-1)!$ dengan jumlah selisih ke-$(p-1)$ dari $k^{p-1}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=3$, $\Delta^2(x^2) = (2^2 - 2\cdot 1^2 + 0^2) = 2 = 2!$. Modulo $3$: $1 - 2(1) + 0 = -1 \equiv 2 \pmod{3}$. Latihan: verifikasi identitas selisih hingga untuk $p=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan aljabar mendalam antara Fermat kecil dan Wilson.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis tanda selang-seling binomial $(-1)^j \binom{p-1}{j}$.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan kerja komputasi ketiga teorema</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membandingkan $o(\log n)$ vs $o(n)$ dalam penggunaan praktis dalam rangkaian hubungan ketiga teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab perbandingan kerja komputasi ketiga teorema, pembaca mampu membandingkan $o(\log n)$ vs $o(n)$ dalam penggunaan praktis secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membandingkan $O(\log n)$ vs $O(n)$ dalam penggunaan praktis.</li><li>Prasyarat: eksponensiasi biner dan perkalian faktorial.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada perbandingan kerja komputasi ketiga teorema.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fermat kecil dan Euler memanfaatkan eksponensiasi biner ($O(\log n)$ perkalian modular), sementara Wilson memerlukan $O(n)$ perkalian modular. Oleh karena itu Wilson bersinar di teori & bukti, sedangkan Fermat/Euler bersinar di komputasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja perbandingan kerja komputasi ketiga teorema: (1) pastikan prasyarat (eksponensiasi biner dan perkalian faktorial) terpenuhi; (2) jalankan prosedur inti untuk membandingkan $o(\log n)$ vs $o(n)$ dalam penggunaan praktis; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=10007$, $a^{p-1} \bmod p$ hanya perlu $\approx 14$ kuadrat-dan-kali, sedangkan $(p-1)! \bmod p$ memerlukan $10005$ perkalian. Latihan: pilih teorema paling tepat untuk tiga tugas berbeda (bukti, pangkat raksasa, invers mod prima).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan efisiensi algoritmik ketiga teorema.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap metode terpanjang selalu paling tepat untuk semua masalah.</p>

  </details>

  <details>
  <summary><h3>E. Memilih teorema paling tepat untuk satu soal</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada merancang pohon keputusan cepat fermat vs euler vs wilson dalam rangkaian hubungan ketiga teorema.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab memilih teorema paling tepat untuk satu soal, pembaca mampu merancang pohon keputusan cepat fermat vs euler vs wilson secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Merancang pohon keputusan cepat Fermat vs Euler vs Wilson.</li><li>Prasyarat: penguasaan syarat ketiga teorema.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada memilih teorema paling tepat untuk satu soal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanyakan tiga hal berurutan: (1) apakah soal memuat faktorial $(p-k)!$? Gunakan Wilson. (2) Apakah modulus prima? Gunakan Fermat kecil. (3) Apakah modulus komposit dengan basis koprima? Gunakan Euler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja memilih teorema paling tepat untuk satu soal: (1) pastikan prasyarat (penguasaan syarat ketiga teorema) terpenuhi; (2) jalankan prosedur inti untuk merancang pohon keputusan cepat fermat vs euler vs wilson; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $12! \bmod 13$ pilih Wilson ($12!\equiv 12$); untuk $7^{100} \bmod 13$ pilih Fermat kecil; untuk $7^{100} \bmod 12$ pilih Euler ($\varphi(12)=4 \implies 7^0 = 1$). Latihan: klasifikasikan 4 soal campuran ke teorema terbaiknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan seleksi teorema pada soal campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 9. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu teorema untuk semua soal tanpa memeriksa struktur modulus dan basis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pangkat negatif modulo</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pangkat negatif modulo secara runtut melalui makna $a^{-k} \pmod{m}$ sebagai $(a^{-1})^k$, mengubah eksponen negatif ke positif via fermat dan euler, hukum eksponen penuh untuk seluruh $r, s \in \mathbb{z}$, menyelesaikan kongruensi $a^k x \equiv b \pmod{m}$, eksponen pecahan sebagai konsep lanjutan, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Makna $a^{-k} \pmod{m}$ sebagai $(a^{-1})^k$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menafsirkan eksponen negatif hanya ketika $\gcd(a, m) = 1$ dalam rangkaian pangkat negatif modulo.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab makna $a^{-k} \pmod{m}$ sebagai $(a^{-1})^k$, pembaca mampu menafsirkan eksponen negatif hanya ketika $\gcd(a, m) = 1$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menafsirkan eksponen negatif hanya ketika $\gcd(a, m) = 1$.</li><li>Prasyarat: definisi invers modular.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada makna $a^{-k} \pmod{m}$ sebagai $(a^{-1})^k$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k > 0$ dan $\gcd(a, m) = 1$, $a^{-k} \pmod{m}$ didefinisikan sebagai kelas residu dari $(a^{-1})^k \bmod m$. Bila $\gcd(a,m)>1$, $a^{-k}$ tidak terdefinisi modulo $m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja makna $a^{-k} \pmod{m}$ sebagai $(a^{-1})^k$: (1) pastikan prasyarat (definisi invers modular) terpenuhi; (2) jalankan prosedur inti untuk menafsirkan eksponen negatif hanya ketika $\gcd(a, m) = 1$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulo $11$, $3^{-1} \equiv 4$, sehingga $3^{-2} \equiv 4^2 = 16 \equiv 5 \pmod{11}$ (cek: $3^2 \cdot 5 = 45 \equiv 1$). Latihan: hitung $2^{-3} \bmod 13$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi dan eksistensi pangkat negatif modulo.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 8 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $3^{-1} \equiv 1/3$ dalam aritmetik bulat tanpa mencari invers modulo $m$.</p>

  </details>

  <details>
  <summary><h3>B. Mengubah eksponen negatif ke positif via Fermat dan Euler</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggunakan $a^{-k} \equiv a^{\varphi(m) - k} \pmod{m}$ dalam rangkaian pangkat negatif modulo.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mengubah eksponen negatif ke positif via fermat dan euler, pembaca mampu menggunakan $a^{-k} \equiv a^{\varphi(m) - k} \pmod{m}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggunakan $a^{-k} \equiv a^{\varphi(m) - k} \pmod{m}$.</li><li>Prasyarat: sifat $a^{\varphi(m)} \equiv 1 \pmod{m}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mengubah eksponen negatif ke positif via fermat dan euler.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $a^{\varphi(m)} \equiv 1 \pmod{m}$, setiap eksponen negatif $-k$ cukup ditambah kelipatan positif $\varphi(m)$ (atau $p-1$ bila modulus prima) hingga menjadi positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mengubah eksponen negatif ke positif via fermat dan euler: (1) pastikan prasyarat (sifat $a^{\varphi(m)} \equiv 1 \pmod{m}$) terpenuhi; (2) jalankan prosedur inti untuk menggunakan $a^{-k} \equiv a^{\varphi(m) - k} \pmod{m}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $5^{-20} \bmod 13$: karena $p-1=12$, $-20 + 2(12) = 4$, sehingga $5^{-20} \equiv 5^4 = 625 \equiv 1 \pmod{13}$. Latihan: ubah $7^{-100} \bmod 11$ ke eksponen positif terkecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi eksponen negatif besar ke bentuk positif kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kelipatan $m$ alih-alih kelipatan $\varphi(m)$ ke eksponen.</p>

  </details>

  <details>
  <summary><h3>C. Hukum eksponen penuh untuk seluruh $r, s \in \mathbb{Z}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memvalidasi $a^r a^s \equiv a^{r+s}$ dan $(a^r)^s \equiv a^{rs} \pmod{m}$ dalam rangkaian pangkat negatif modulo.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab hukum eksponen penuh untuk seluruh $r, s \in \mathbb{z}$, pembaca mampu memvalidasi $a^r a^s \equiv a^{r+s}$ dan $(a^r)^s \equiv a^{rs} \pmod{m}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memvalidasi $a^r a^s \equiv a^{r+s}$ dan $(a^r)^s \equiv a^{rs} \pmod{m}$.</li><li>Prasyarat: sifat grup abelian $(\mathbb{z}/m\mathbb{z})^\times$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada hukum eksponen penuh untuk seluruh $r, s \in \mathbb{z}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama $\gcd(a, m) = 1$, seluruh hukum eksponen bulat biasa berlaku persis di $\mathbb{Z}/m\mathbb{Z}$, memungkinkan pembagian pangkat $a^r / a^s \equiv a^{r-s} \pmod{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja hukum eksponen penuh untuk seluruh $r, s \in \mathbb{z}$: (1) pastikan prasyarat (sifat grup abelian $(\mathbb{z}/m\mathbb{z})^\times$) terpenuhi; (2) jalankan prosedur inti untuk memvalidasi $a^r a^s \equiv a^{r+s}$ dan $(a^r)^s \equiv a^{rs} \pmod{m}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^{10} / 2^{13} \equiv 2^{-3} \equiv 2^{12-3} = 2^9 = 512 \equiv 5 \pmod{13}$ (cek: $8 \cdot 5 = 40 \equiv 1$). Latihan: sederhanakan $3^5 \cdot 3^{-11} \bmod 10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan aljabar eksponen pada grup unit.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor $a$ pada $a^r / a^s$ saat $\gcd(a, m) > 1$.</p>

  </details>

  <details>
  <summary><h3>D. Menyelesaikan kongruensi $a^k x \equiv b \pmod{m}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengalikan kedua sisi dengan $a^{-k}$ memakai fermat/euler dalam rangkaian pangkat negatif modulo.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menyelesaikan kongruensi $a^k x \equiv b \pmod{m}$, pembaca mampu mengalikan kedua sisi dengan $a^{-k}$ memakai fermat/euler secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengalikan kedua sisi dengan $a^{-k}$ memakai Fermat/Euler.</li><li>Prasyarat: penerapan invers pangkat.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menyelesaikan kongruensi $a^k x \equiv b \pmod{m}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $\gcd(a, m)=1$, solusi tunggal dari $a^k x \equiv b \pmod{m}$ adalah $x \equiv b \cdot a^{-k} \equiv b \cdot a^{\varphi(m) - (k \bmod \varphi(m))} \pmod{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menyelesaikan kongruensi $a^k x \equiv b \pmod{m}$: (1) pastikan prasyarat (penerapan invers pangkat) terpenuhi; (2) jalankan prosedur inti untuk mengalikan kedua sisi dengan $a^{-k}$ memakai fermat/euler; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selesaikan $3^5 x \equiv 2 \pmod{11}$. Karena $p-1=10$, $x \equiv 2 \cdot 3^5 \equiv 2 \cdot 243 \equiv 2 \cdot 1 = 2 \pmod{11}$. Cek: $3^5 \cdot 2 = 486 \equiv 2 \pmod{11}$. Latihan: selesaikan $2^7 x \equiv 3 \pmod{13}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian cepat kongruensi linear berpangkat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil kali $b \cdot a^{-k}$ kembali ke rentang $[0, m-1]$.</p>

  </details>

  <details>
  <summary><h3>E. Eksponen pecahan sebagai konsep lanjutan</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memperingatkan bahwa $a^{1/k}$ berbeda dari $a^{-k}$ dalam rangkaian pangkat negatif modulo.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab eksponen pecahan sebagai konsep lanjutan, pembaca mampu memperingatkan bahwa $a^{1/k}$ berbeda dari $a^{-k}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memperingatkan bahwa $a^{1/k}$ berbeda dari $a^{-k}$.</li><li>Prasyarat: distingsi invers perkalian vs akar ke-$k$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada eksponen pecahan sebagai konsep lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $a^{-k}$ selalu bermakna $(a^{-1})^k$ dan selalu ada bila $\gcd(a,m)=1$. Sebaliknya, $a^{1/k}$ bermakna mencari solusi $x^k \equiv a \pmod{m}$ yang bisa tidak ada atau memiliki banyak solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja eksponen pecahan sebagai konsep lanjutan: (1) pastikan prasyarat (distingsi invers perkalian vs akar ke-$k$) terpenuhi; (2) jalankan prosedur inti untuk memperingatkan bahwa $a^{1/k}$ berbeda dari $a^{-k}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulo $7$, $2^{-1} \equiv 4$ unik, tetapi $x^2 \equiv 2 \pmod{7}$ punya dua solusi ($3$ dan $4$), sedangkan $x^2 \equiv 3 \pmod{7}$ tidak punya solusi. Latihan: uji eksistensi akar $x^2 \equiv 5 \pmod{11}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas konseptual sebelum masuk ke Residu Kuadratik (rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 10. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengacaukan invers eksponen dengan akar kuadrat modulo.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Jumlah sisa berpangkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas jumlah sisa berpangkat secara runtut melalui jumlah pangkat ke-(p-1): $\sum_{k=1}^{p-1} k^{p-1} \equiv -1 \pmod{p}$, jumlah pangkat $d$ ketika $(p-1) \nmid d$: bernilai $0 \pmod{p}$, jumlah deret geometri berpangkat modulo p, jumlah pangkat pada blok panjang kelipatan $p$, jumlah pangkat tereduksi dengan teorema euler, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Jumlah pangkat ke-(p-1): $\sum_{k=1}^{p-1} k^{p-1} \equiv -1 \pmod{p}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengubah setiap suku tak nol menjadi $1$ melalui fermat kecil dalam rangkaian jumlah sisa berpangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab jumlah pangkat ke-(p-1): $\sum_{k=1}^{p-1} k^{p-1} \equiv -1 \pmod{p}$, pembaca mampu mengubah setiap suku tak nol menjadi $1$ melalui fermat kecil secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengubah setiap suku tak nol menjadi $1$ melalui Fermat kecil.</li><li>Prasyarat: teorema fermat kecil untuk tiap $k \in \{1,\dots,p-1\}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada jumlah pangkat ke-(p-1): $\sum_{k=1}^{p-1} k^{p-1} \equiv -1 \pmod{p}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap $k$ dari $1$ sampai $p-1$ koprima dengan prima $p$, maka $k^{p-1} \equiv 1 \pmod{p}$. Penjumlahan $(p-1)$ buah angka $1$ memberi $p-1 \equiv -1 \pmod{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja jumlah pangkat ke-(p-1): $\sum_{k=1}^{p-1} k^{p-1} \equiv -1 \pmod{p}$: (1) pastikan prasyarat (teorema fermat kecil untuk tiap $k \in \{1,\dots,p-1\}$) terpenuhi; (2) jalankan prosedur inti untuk mengubah setiap suku tak nol menjadi $1$ melalui fermat kecil; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=7$, $1^6 + 2^6 + \dots + 6^6 \equiv 1+1+1+1+1+1 = 6 \equiv 6 \pmod{7}$. Latihan: hitung $\sum_{k=1}^{10} k^{10} \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas jumlah pangkat khusus $d = p-1$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 9 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa suku $k=0$ bernilai $0$ dan suku $k=p$ juga bernilai $0$.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah pangkat $d$ ketika $(p-1) \nmid d$: bernilai $0 \pmod{p}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memanfaatkan perkalian dengan residu $a$ sehingga $a^d s \equiv s$ dalam rangkaian jumlah sisa berpangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab jumlah pangkat $d$ ketika $(p-1) \nmid d$: bernilai $0 \pmod{p}$, pembaca mampu memanfaatkan perkalian dengan residu $a$ sehingga $a^d s \equiv s$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memanfaatkan perkalian dengan residu $a$ sehingga $a^d S \equiv S$.</li><li>Prasyarat: bukti simetri perkalian modulo prima.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada jumlah pangkat $d$ ketika $(p-1) \nmid d$: bernilai $0 \pmod{p}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(p-1) \nmid d$, pilih $a$ (atau akar primitif) sehingga $a^d \not\equiv 1 \pmod{p}$. Karena $aS = S \pmod{p}$, maka $a^d S \equiv S \implies (a^d - 1)S \equiv 0 \pmod{p}$, sehingga $S \equiv 0 \pmod{p}$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja jumlah pangkat $d$ ketika $(p-1) \nmid d$: bernilai $0 \pmod{p}$: (1) pastikan prasyarat (bukti simetri perkalian modulo prima) terpenuhi; (2) jalankan prosedur inti untuk memanfaatkan perkalian dengan residu $a$ sehingga $a^d s \equiv s$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=7$ dan $d=4$ ($6 \nmid 4$), $1^4+2^4+3^4+4^4+5^4+6^4 \equiv 0 \pmod{7}$. Latihan: hitung $\sum_{k=1}^{6} k^2 \bmod 7$ dan bandingkan dengan rumus kuadrat.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema klasik jumlah pangkat di lapangan hingga $\mathbb{Z}/p\mathbb{Z}$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\sum k^d \equiv 0 \pmod{p}$ juga berlaku saat $(p-1) \mid d$.</p>

  </details>

  <details>
  <summary><h3>C. Jumlah deret geometri berpangkat modulo p</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menerapkan $(a^n - 1)/(a - 1) \equiv (a^n - 1)(a-1)^{-1} \pmod{p}$ dalam rangkaian jumlah sisa berpangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab jumlah deret geometri berpangkat modulo p, pembaca mampu menerapkan $(a^n - 1)/(a - 1) \equiv (a^n - 1)(a-1)^{-1} \pmod{p}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menerapkan $(a^n - 1)/(a - 1) \equiv (a^n - 1)(a-1)^{-1} \pmod{p}$.</li><li>Prasyarat: syarat $a \not\equiv 1 \pmod{p}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada jumlah deret geometri berpangkat modulo p.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menghitung $1 + a + a^2 + \dots + a^{n-1} \bmod p$ dengan $a \not\equiv 1$, gunakan rumus deret geometri dan ganti pembagian $(a-1)$ dengan invers modular $(a-1)^{-1} \bmod p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja jumlah deret geometri berpangkat modulo p: (1) pastikan prasyarat (syarat $a \not\equiv 1 \pmod{p}$) terpenuhi; (2) jalankan prosedur inti untuk menerapkan $(a^n - 1)/(a - 1) \equiv (a^n - 1)(a-1)^{-1} \pmod{p}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1 + 2 + 4 + \dots + 2^{11} \bmod 13$: karena $2^{12} \equiv 1 \pmod{13}$ dan $2-1=1$, jumlahnya $(1-1)\cdot 1^{-1} = 0 \pmod{13}$. Latihan: hitung $1 + 3 + 3^2 + \dots + 3^{10} \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjumlahan deret geometri modular.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus geometri saat $a \equiv 1 \pmod{p}$ (padahal jawabannya cukup $n \bmod p$).</p>

  </details>

  <details>
  <summary><h3>D. Jumlah pangkat pada blok panjang kelipatan $p$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mereduksi $\sum_{k=1}^{np} k^d \bmod p$ menjadi $n \sum_{k=1}^{p-1} k^d$ dalam rangkaian jumlah sisa berpangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab jumlah pangkat pada blok panjang kelipatan $p$, pembaca mampu mereduksi $\sum_{k=1}^{np} k^d \bmod p$ menjadi $n \sum_{k=1}^{p-1} k^d$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mereduksi $\sum_{k=1}^{Np} k^d \bmod p$ menjadi $N \sum_{k=1}^{p-1} k^d$.</li><li>Prasyarat: periodisitas sisa modulo $p$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada jumlah pangkat pada blok panjang kelipatan $p$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam rentang besar $[1, Np]$, terdapat $N$ blok residu lengkap $\{0, 1, \dots, p-1\}$. Karena itu jumlah pangkat cukup dihitung pada satu blok lalu dikalikan $N \bmod p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja jumlah pangkat pada blok panjang kelipatan $p$: (1) pastikan prasyarat (periodisitas sisa modulo $p$) terpenuhi; (2) jalankan prosedur inti untuk mereduksi $\sum_{k=1}^{np} k^d \bmod p$ menjadi $n \sum_{k=1}^{p-1} k^d$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sum_{k=1}^{100} k^6 \bmod 7$: ada $14$ blok lengkap ($14 \cdot 7 = 98$) ditambah $99^6 + 100^6 \equiv 1^6 + 2^6 \equiv 2$. Total $\equiv 14(6) + 2 \equiv 2 \pmod{7}$. Latihan: hitung $\sum_{k=1}^{50} k^{10} \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemecahan jumlah raksasa menjadi blok periodik.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung sisa suku di luar kelipatan $p$ terakhir.</p>

  </details>

  <details>
  <summary><h3>E. Jumlah pangkat tereduksi dengan Teorema Euler</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghitung $\sum_{k \in u_m} k^{\varphi(m)} \equiv \varphi(m) \pmod{m}$ dalam rangkaian jumlah sisa berpangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab jumlah pangkat tereduksi dengan teorema euler, pembaca mampu menghitung $\sum_{k \in u_m} k^{\varphi(m)} \equiv \varphi(m) \pmod{m}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghitung $\sum_{k \in U_m} k^{\varphi(m)} \equiv \varphi(m) \pmod{m}$.</li><li>Prasyarat: teorema euler pada himpunan unit $u_m$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada jumlah pangkat tereduksi dengan teorema euler.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap anggota $k \in U_m$ memenuhi $k^{\varphi(m)} \equiv 1 \pmod{m}$, sehingga penjumlahannya atas seluruh $|U_m| = \varphi(m)$ anggota selalu bernilai $\varphi(m) \pmod{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja jumlah pangkat tereduksi dengan teorema euler: (1) pastikan prasyarat (teorema euler pada himpunan unit $u_m$) terpenuhi; (2) jalankan prosedur inti untuk menghitung $\sum_{k \in u_m} k^{\varphi(m)} \equiv \varphi(m) \pmod{m}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=10$, $U_{10}=\{1,3,7,9\}$ dan $\varphi(10)=4$: $1^4+3^4+7^4+9^4 \equiv 1+1+1+1 = 4 \pmod{10}$. Latihan: uji identitas yang sama pada $m=12$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan jumlah pangkat dari Fermat ke Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 11. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengikutsertakan bilangan tak koprima dalam jumlah $\sum k^{\varphi(m)}$ lalu tetap menyamakan tiap suku ke $1$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel teorema dan syaratnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas tabel teorema dan syaratnya secara runtut melalui matriks perbandingan syarat, rumus, dan kekuatan, tabel nilai $\varphi(m)$ dan $\varphi(m)-1$ untuk $m=2$ hingga $24$, tabel siklus pangkat modulo $7$ dan modulo $10$, daftar cek cepat sebelum memakai reduksi eksponen, tabel rumus invers modular tiga cara, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Matriks perbandingan syarat, rumus, dan kekuatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menyajikan tabel ringkas fermat kecil, wilson, dan euler dalam rangkaian tabel teorema dan syaratnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab matriks perbandingan syarat, rumus, dan kekuatan, pembaca mampu menyajikan tabel ringkas fermat kecil, wilson, dan euler secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menyajikan tabel ringkas Fermat kecil, Wilson, dan Euler.</li><li>Prasyarat: seluruh pernyataan bab 1–8.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada matriks perbandingan syarat, rumus, dan kekuatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks pembanding mencatat: modulus ($p$ prima vs $m \ge 2$), syarat basis ($p \nmid a$, tidak ada, $\gcd(a,m)=1$), rumus utama, dan sifat implikasi ($\implies$ vs $\iff$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja matriks perbandingan syarat, rumus, dan kekuatan: (1) pastikan prasyarat (seluruh pernyataan bab 1–8) terpenuhi; (2) jalankan prosedur inti untuk menyajikan tabel ringkas fermat kecil, wilson, dan euler; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris Wilson mencatat modulus $p \ge 2$, tanpa basis $a$, rumus $(p-1)! \equiv -1 \pmod{p}$, sifat bi-implikasi ($\iff$). Latihan: lengkapi baris Fermat bentuk $a^p \equiv a$ dan Euler.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta konsep rujukan cepat satu halaman.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 10 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan syarat basis Fermat kecil dengan syarat basis Teorema Euler.</p>

  </details>

  <details>
  <summary><h3>B. Tabel nilai $\varphi(m)$ dan $\varphi(m)-1$ untuk $m=2$ hingga $24$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menyiapkan konstanta kerja untuk latihan cepat bab 13–15 dalam rangkaian tabel teorema dan syaratnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab tabel nilai $\varphi(m)$ dan $\varphi(m)-1$ untuk $m=2$ hingga $24$, pembaca mampu menyiapkan konstanta kerja untuk latihan cepat bab 13–15 secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menyiapkan konstanta kerja untuk latihan cepat Bab 13–15.</li><li>Prasyarat: rumus totien euler.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada tabel nilai $\varphi(m)$ dan $\varphi(m)-1$ untuk $m=2$ hingga $24$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memiliki rujukan cepat $\varphi(m)$ untuk modulus kecil mempercepat reduksi eksponen dan invers modular.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja tabel nilai $\varphi(m)$ dan $\varphi(m)-1$ untuk $m=2$ hingga $24$: (1) pastikan prasyarat (rumus totien euler) terpenuhi; (2) jalankan prosedur inti untuk menyiapkan konstanta kerja untuk latihan cepat bab 13–15; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\varphi(8)=4, \varphi(9)=6, \varphi(10)=4, \varphi(12)=4, \varphi(15)=8, \varphi(16)=8, \varphi(18)=6, \varphi(20)=8, \varphi(21)=12, \varphi(24)=8$. Latihan: hitung $\varphi(25)$ hingga $\varphi(30)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Lembar rujukan cepat totien kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar $\varphi(12)=4$ dengan $\varphi(12)=6$.</p>

  </details>

  <details>
  <summary><h3>C. Tabel siklus pangkat modulo $7$ dan modulo $10$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada melihat langsung titik kembali ke $1$ (periode) untuk tiap unit dalam rangkaian tabel teorema dan syaratnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab tabel siklus pangkat modulo $7$ dan modulo $10$, pembaca mampu melihat langsung titik kembali ke $1$ (periode) untuk tiap unit secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Melihat langsung titik kembali ke $1$ (periode) untuk tiap unit.</li><li>Prasyarat: definisi eksponen terkecil.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada tabel siklus pangkat modulo $7$ dan modulo $10$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel baris-basis dan kolom-eksponen memperlihatkan secara visual bahwa setiap siklus selalu membagi $p-1$ (atau $\varphi(m)$) dan tepat bernilai $1$ pada kolom $\varphi(m)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja tabel siklus pangkat modulo $7$ dan modulo $10$: (1) pastikan prasyarat (definisi eksponen terkecil) terpenuhi; (2) jalankan prosedur inti untuk melihat langsung titik kembali ke $1$ (periode) untuk tiap unit; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulo $7$, baris $a=2$ berpola $(2,4,1,2,4,1)$ berperiode $3 \mid 6$; baris $a=3$ berpola $(3,2,6,4,5,1)$ berperiode $6$. Latihan: lengkapi tabel siklus modulo $11$ untuk $a=2,3,5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi tabular siklus pangkat modular.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua basis memiliki periode penuh tepat sama dengan $\varphi(m)$.</p>

  </details>

  <details>
  <summary><h3>D. Daftar cek cepat sebelum memakai reduksi eksponen</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada empat pertanyaan wajib untuk mencegah kesalahan aplikasi dalam rangkaian tabel teorema dan syaratnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab daftar cek cepat sebelum memakai reduksi eksponen, pembaca mampu empat pertanyaan wajib untuk mencegah kesalahan aplikasi secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Empat pertanyaan wajib untuk mencegah kesalahan aplikasi.</li><li>Prasyarat: sintesis seluruh syarat ketiga teorema.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada daftar cek cepat sebelum memakai reduksi eksponen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek empat poin: (1) prima atau komposit? (2) $\gcd(a,m)=1$? (3) eksponen direduksi mod $\varphi(m)$ (bukan mod $m$)? (4) apakah hasil akhir sudah di rentang $[0, m-1]$?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja daftar cek cepat sebelum memakai reduksi eksponen: (1) pastikan prasyarat (sintesis seluruh syarat ketiga teorema) terpenuhi; (2) jalankan prosedur inti untuk empat pertanyaan wajib untuk mencegah kesalahan aplikasi; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum mereduksi $6^{50} \bmod 15$, cek nomor 2 langsung gagal ($\gcd(6,15)=3>1$) sehingga wajib dialihkan ke CRT (mod $3$ dan mod $5$). Latihan: jalankan 4 cek pada $7^{123} \bmod 20$.</p>

  <h4>Batas Cakupan</h4>
  <p>Checklist kendali mutu perhitungan eksponen.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati cek $\gcd(a,m)=1$ ketika angka $a$ dan $m$ terlihat kecil.</p>

  </details>

  <details>
  <summary><h3>E. Tabel rumus invers modular tiga cara</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membandingkan euclid diperluas, fermat, dan euler dalam rangkaian tabel teorema dan syaratnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab tabel rumus invers modular tiga cara, pembaca mampu membandingkan euclid diperluas, fermat, dan euler secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membandingkan Euclid diperluas, Fermat, dan Euler.</li><li>Prasyarat: prosedur invers bab 2f dan bab 7c.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada tabel rumus invers modular tiga cara.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Euclid diperluas bekerja untuk semua $\gcd(a,m)=1$ tanpa perlu memfaktorkan $m$; Fermat $a^{p-2}$ praktis untuk prima; Euler $a^{\varphi(m)-1}$ praktis bila faktorisasi $m$ sudah diketahui.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja tabel rumus invers modular tiga cara: (1) pastikan prasyarat (prosedur invers bab 2f dan bab 7c) terpenuhi; (2) jalankan prosedur inti untuk membandingkan euclid diperluas, fermat, dan euler; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mencari $5^{-1} \bmod 13$, Fermat ($5^{11}$) maupun Euclid sama-sama memberi $8$; untuk $7^{-1} \bmod 1000$, Euclid jauh lebih cepat daripada menghitung $7^{399} \bmod 1000$. Latihan: pilih metode invers terbaik untuk $19^{-1} \bmod 97$.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan metode invers modular.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 12. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Fermat untuk modulus komposit yang tampak ganjil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum teorema sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kesalahan umum teorema sisa secara runtut melalui mereduksi eksponen modulo m alih-alih modulo $\varphi(m)$, memakai euler saat $\gcd(a, m) > 1$, menganggap uji fermat cukup untuk membuktikan prima, lupa faktor tanda pada teorema wilson dan turunannya, reduksi salah pada menara pangkat $a^{b^c} \bmod p$, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Mereduksi eksponen modulo m alih-alih modulo $\varphi(m)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menganalisis mengapa $a^m \not\equiv 1 \pmod{m}$ dalam rangkaian kesalahan umum teorema sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mereduksi eksponen modulo m alih-alih modulo $\varphi(m)$, pembaca mampu menganalisis mengapa $a^m \not\equiv 1 \pmod{m}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menganalisis mengapa $a^m \not\equiv 1 \pmod{m}$.</li><li>Prasyarat: teorema euler dan fermat.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mereduksi eksponen modulo m alih-alih modulo $\varphi(m)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering dijumpai adalah menulis $2^{13} \equiv 1 \pmod{13}$ padahal yang benar $2^{12} \equiv 1 \pmod{13}$ dan $2^{13} \equiv 2 \pmod{13}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mereduksi eksponen modulo m alih-alih modulo $\varphi(m)$: (1) pastikan prasyarat (teorema euler dan fermat) terpenuhi; (2) jalankan prosedur inti untuk menganalisis mengapa $a^m \not\equiv 1 \pmod{m}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $3^{100} \bmod 10$, salah besar memakai $100 \bmod 10 = 0 \implies 3^0 = 1$ — kebetulan benar di sini! Uji di $3^{101} \bmod 10$: memakai mod $10$ memberi $3^1=3$, padahal $101 \bmod 4 = 1 \implies 3$; uji di $3^{102} \bmod 10$: mod $10$ memberi $9$, tetapi di $3^{105} \bmod 10$: mod $10$ memberi $3^5=3$, padahal di $3^{110} \bmod 10$: mod $10$ memberi $1$, padahal $110 \bmod 4 = 2 \implies 3^2 = 9$! Latihan: koreksi kesalahan $5^{23} \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis salah ruang reduksi eksponen.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 11 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $a^n \bmod m$ hanya bergantung pada $n \bmod m$.</p>

  </details>

  <details>
  <summary><h3>B. Memakai Euler saat $\gcd(a, m) > 1$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membuktikan kegagalan $a^{\varphi(m)} \equiv 1$ pada basis berbagi faktor dalam rangkaian kesalahan umum teorema sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab memakai euler saat $\gcd(a, m) > 1$, pembaca mampu membuktikan kegagalan $a^{\varphi(m)} \equiv 1$ pada basis berbagi faktor secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membuktikan kegagalan $a^{\varphi(m)} \equiv 1$ pada basis berbagi faktor.</li><li>Prasyarat: sifat $\gcd(a,m) \mid a^k$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada memakai euler saat $\gcd(a, m) > 1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\gcd(a, m) > 1$, mengganti $a^{\varphi(m)}$ dengan $1$ menghasilkan jawaban yang bahkan tidak habis dibagi faktor persekutuan $d$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja memakai euler saat $\gcd(a, m) > 1$: (1) pastikan prasyarat (sifat $\gcd(a,m) \mid a^k$) terpenuhi; (2) jalankan prosedur inti untuk membuktikan kegagalan $a^{\varphi(m)} \equiv 1$ pada basis berbagi faktor; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^{40} \bmod 100$ bila salah direduksi menjadi $2^0 = 1$ jelas mustahil karena $2^{40}$ genap! Jawaban benarnya $2^{40} \equiv 76 \pmod{100}$. Latihan: tunjukkan mengapa $6^{12} \bmod 21$ tidak mungkin bernilai $1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan kesalahan terfatal pada Teorema Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai eksponen mod $\varphi(m)$ tanpa mengecek $\gcd(a,m)$.</p>

  </details>

  <details>
  <summary><h3>C. Menganggap uji Fermat cukup untuk membuktikan prima</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menunjukkan jebakan bilangan carmichael seperti $561$ dalam rangkaian kesalahan umum teorema sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menganggap uji fermat cukup untuk membuktikan prima, pembaca mampu menunjukkan jebakan bilangan carmichael seperti $561$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menunjukkan jebakan bilangan Carmichael seperti $561$.</li><li>Prasyarat: kontrapositif fermat kecil.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menganggap uji fermat cukup untuk membuktikan prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan jika $p$ prima maka $a^{p-1} \equiv 1 \pmod{p}$ tidak bisa dibalik. Ada bilangan komposit $n$ (pseudoprime dan bilangan Carmichael) yang tetap lolos kongruensi tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menganggap uji fermat cukup untuk membuktikan prima: (1) pastikan prasyarat (kontrapositif fermat kecil) terpenuhi; (2) jalankan prosedur inti untuk menunjukkan jebakan bilangan carmichael seperti $561$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $341 = 11 \times 31$ lolos $2^{340} \equiv 1 \pmod{341}$, dan $561 = 3 \times 11 \times 17$ lolos untuk seluruh basis koprima! Latihan: uji apakah $561$ lolos Wilson.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjagaan arah implikasi logika.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis jadi $n$ prima hanya karena $2^{n-1} \equiv 1 \pmod{n}$.</p>

  </details>

  <details>
  <summary><h3>D. Lupa faktor tanda pada Teorema Wilson dan turunannya</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membedakan $-1, +1,$ dan invers pembagi saat mundur dalam rangkaian kesalahan umum teorema sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab lupa faktor tanda pada teorema wilson dan turunannya, pembaca mampu membedakan $-1, +1,$ dan invers pembagi saat mundur secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membedakan $-1, +1,$ dan invers pembagi saat mundur.</li><li>Prasyarat: manipulasi $(p-1)!$ di bab 4.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada lupa faktor tanda pada teorema wilson dan turunannya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat mundur dari $(p-1)! \equiv -1$ ke $(p-2)!$, banyak pembaca lupa mencoret $(-1)$ sehingga menulis $(p-2)! \equiv -1$ padahal yang benar $+1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja lupa faktor tanda pada teorema wilson dan turunannya: (1) pastikan prasyarat (manipulasi $(p-1)!$ di bab 4) terpenuhi; (2) jalankan prosedur inti untuk membedakan $-1, +1,$ dan invers pembagi saat mundur; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=7$, $6! = 720 \equiv -1 \pmod{7}$, tetapi $5! = 120 = 17(7) + 1 \equiv +1 \pmod{7}$. Latihan: periksa tanda $9! \bmod 11$ dan $10! \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketelitian tanda pada kongruensi faktorial.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif dari $p - k \equiv -k \pmod{p}$.</p>

  </details>

  <details>
  <summary><h3>E. Reduksi salah pada menara pangkat $a^{b^c} \bmod p$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menjelaskan mengapa $(a^b)^c \neq a^{(b^c)}$ dalam rangkaian kesalahan umum teorema sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab reduksi salah pada menara pangkat $a^{b^c} \bmod p$, pembaca mampu menjelaskan mengapa $(a^b)^c \neq a^{(b^c)}$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menjelaskan mengapa $(a^b)^c \neq a^{(b^c)}$.</li><li>Prasyarat: urutan evaluasi eksponen dari atas ke bawah.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada reduksi salah pada menara pangkat $a^{b^c} \bmod p$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam notasi $a^{b^c}$, pangkat dihitung dari atas: $a^{(b^c)}$, bukan $(a^b)^c$. Oleh karena itu $b^c$ wajib direduksi modulo $p-1$ dahulu, bukan direduksi lewat $a^b \bmod p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja reduksi salah pada menara pangkat $a^{b^c} \bmod p$: (1) pastikan prasyarat (urutan evaluasi eksponen dari atas ke bawah) terpenuhi; (2) jalankan prosedur inti untuk menjelaskan mengapa $(a^b)^c \neq a^{(b^c)}$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^{3^2} = 2^9 = 512$, berbeda jauh dari $(2^3)^2 = 8^2 = 64$. Modulo $13$: $2^9 \equiv 5$, sedangkan $8^2 \equiv 12$. Latihan: hitung $3^{2^4} \bmod 11$ dengan urutan yang benar.</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan prioritas operator eksponen bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 13. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat perkalian eksponen $(a^b)^c = a^{bc}$ pada menara pangkat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Fermat kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas latihan fermat kecil secara runtut melalui pangkat satu basis pada prima kecil ($p \le 19$), jumlah beberapa pangkat modulo prima, membuktikan keterbagian polinom oleh prima dan gabungan prima, latihan menara pangkat dua lapis, mencari invers modulo prima lewat $a^{p-2}$, menentukan apakah bilangan ganjil kecil komposit via fermat, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Pangkat satu basis pada prima kecil ($p \le 19$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada melatih refleks reduksi eksponen $n \bmod (p-1)$ dalam rangkaian latihan fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab pangkat satu basis pada prima kecil ($p \le 19$), pembaca mampu melatih refleks reduksi eksponen $n \bmod (p-1)$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Melatih refleks reduksi eksponen $n \bmod (p-1)$.</li><li>Prasyarat: prosedur bab 2a.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada pangkat satu basis pada prima kecil ($p \le 19$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerjakan bertahap tanpa kalkulator: reduksi basis mod $p$, reduksi eksponen mod $p-1$, lalu gunakan kuadrat berulang bila eksponen masih di atas $4$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja pangkat satu basis pada prima kecil ($p \le 19$): (1) pastikan prasyarat (prosedur bab 2a) terpenuhi; (2) jalankan prosedur inti untuk melatih refleks reduksi eksponen $n \bmod (p-1)$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $3^{50} \bmod 11$: $50 \bmod 10 = 0 \implies 3^0 = 1$. Untuk $4^{2026} \bmod 13$: $2026 \bmod 12 = 10$, maka $4^{10} = (4^2)^5 \equiv 3^5 = 243 \equiv 9 \pmod{13}$. Latihan: hitung $5^{123} \bmod 17$ dan $2^{200} \bmod 19$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan inti Fermat kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 12 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan kuadrat berulang dan malah mengalikan $3$ satu per satu puluhan kali.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah beberapa pangkat modulo prima</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menyederhanakan tiap suku sebelum menjumlahkannya dalam rangkaian latihan fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab jumlah beberapa pangkat modulo prima, pembaca mampu menyederhanakan tiap suku sebelum menjumlahkannya secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menyederhanakan tiap suku sebelum menjumlahkannya.</li><li>Prasyarat: reduksi independen per suku.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada jumlah beberapa pangkat modulo prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ekspresi seperti $2^{100} + 3^{100} + 5^{100} \bmod 13$, reduksi setiap eksponen modulo $12$ terlebih dahulu baru jumlahkan hasilnya modulo $13$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja jumlah beberapa pangkat modulo prima: (1) pastikan prasyarat (reduksi independen per suku) terpenuhi; (2) jalankan prosedur inti untuk menyederhanakan tiap suku sebelum menjumlahkannya; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulo $13$, $100 \equiv 4 \pmod{12}$, sehingga $2^{100}+3^{100}+5^{100} \equiv 2^4+3^4+5^4 \equiv 3+3+1 = 7 \pmod{13}$. Latihan: hitung $4^{55} - 2^{55} \bmod 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan ekspresi kombinasi linier berpangkat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan basis menjadi $(2+3+5)^{100}$ padahal penjumlahan pangkat tidak sama dengan pangkat jumlah.</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan keterbagian polinom oleh prima dan gabungan prima</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menerapkan fermat pada faktorisasi sederhana dalam rangkaian latihan fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab membuktikan keterbagian polinom oleh prima dan gabungan prima, pembaca mampu menerapkan fermat pada faktorisasi sederhana secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menerapkan Fermat pada faktorisasi sederhana.</li><li>Prasyarat: bentuk $a^p \equiv a \pmod{p}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada membuktikan keterbagian polinom oleh prima dan gabungan prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $n^p \equiv n \pmod{p}$ untuk menumbangkan pangkat tinggi menjadi pangkat kecil, lalu gabungkan beberapa prima koprima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja membuktikan keterbagian polinom oleh prima dan gabungan prima: (1) pastikan prasyarat (bentuk $a^p \equiv a \pmod{p}$) terpenuhi; (2) jalankan prosedur inti untuk menerapkan fermat pada faktorisasi sederhana; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $3 \mid (2^{2n} - 1)$ dan $7 \mid (3^{6n} - 1)$ untuk semua $n \ge 1$. Karena $2^2 = 4 \equiv 1 \pmod{3}$ dan $3^6 \equiv 1 \pmod{7}$, keduanya langsung terbukti! Latihan: buktikan $13 \mid (2^{12n+4} - 3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pembuktian keterbagian.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa $n$ harus bilangan bulat positif pada induksi atau substitusi.</p>

  </details>

  <details>
  <summary><h3>D. Latihan menara pangkat dua lapis</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghitung $a^{b^c} \bmod p$ secara disiplin dalam rangkaian latihan fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab latihan menara pangkat dua lapis, pembaca mampu menghitung $a^{b^c} \bmod p$ secara disiplin secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghitung $a^{b^c} \bmod p$ secara disiplin.</li><li>Prasyarat: menara pangkat (bab 2c).</li><li>Verifikasi hasil dan batasan berlakunya teorema pada latihan menara pangkat dua lapis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu tuliskan dua kotak terpisah: Kotak 1 menghitung $e = b^c \bmod (p-1)$; Kotak 2 menghitung $a^e \bmod p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja latihan menara pangkat dua lapis: (1) pastikan prasyarat (menara pangkat (bab 2c)) terpenuhi; (2) jalankan prosedur inti untuk menghitung $a^{b^c} \bmod p$ secara disiplin; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $5^{7^{100}} \bmod 11$. Kotak 1: $7^{100} \bmod 10$: $\varphi(10)=4 \implies 7^0 = 1$. Kotak 2: $5^1 = 5 \pmod{11}$. Latihan: hitung $3^{5^{2026}} \bmod 13$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan terstruktur eksponen bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan Kotak 1 dan Kotak 2 dalam satu modulus $p$.</p>

  </details>

  <details>
  <summary><h3>E. Mencari invers modulo prima lewat $a^{p-2}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada membandingkan hasil $a^{p-2} \bmod p$ dengan cek perkalian dalam rangkaian latihan fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mencari invers modulo prima lewat $a^{p-2}$, pembaca mampu membandingkan hasil $a^{p-2} \bmod p$ dengan cek perkalian secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Membandingkan hasil $a^{p-2} \bmod p$ dengan cek perkalian.</li><li>Prasyarat: bab 2f.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mencari invers modulo prima lewat $a^{p-2}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan kuadrat berulang untuk menghitung $a^{p-2} \bmod p$, lalu selalu cek $a \cdot x \bmod p = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mencari invers modulo prima lewat $a^{p-2}$: (1) pastikan prasyarat (bab 2f) terpenuhi; (2) jalankan prosedur inti untuk membandingkan hasil $a^{p-2} \bmod p$ dengan cek perkalian; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=17$ dan $a=3$, $3^{15} \equiv 6 \pmod{17}$ (cek: $3 \cdot 6 = 18 \equiv 1$). Latihan: cari $7^{-1} \bmod 19$ dan $4^{-1} \bmod 23$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan invers khusus prima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis $p-1$ alih-alih $p-2$ sebagai eksponen invers.</p>

  </details>

  <details>
  <summary><h3>F. Menentukan apakah bilangan ganjil kecil komposit via Fermat</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggunakan $2^{n-1} \bmod n$ sebagai saringan pertama dalam rangkaian latihan fermat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menentukan apakah bilangan ganjil kecil komposit via fermat, pembaca mampu menggunakan $2^{n-1} \bmod n$ sebagai saringan pertama secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggunakan $2^{n-1} \bmod n$ sebagai saringan pertama.</li><li>Prasyarat: arah kontrapositif fermat kecil.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menentukan apakah bilangan ganjil kecil komposit via fermat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung $2^{n-1} \bmod n$ dengan kuadrat berulang; jika hasilnya bukan $1$, nyatakan pasti komposit tanpa perlu memfaktorkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menentukan apakah bilangan ganjil kecil komposit via fermat: (1) pastikan prasyarat (arah kontrapositif fermat kecil) terpenuhi; (2) jalankan prosedur inti untuk menggunakan $2^{n-1} \bmod n$ sebagai saringan pertama; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $n=35$: $2^{34} \bmod 35$ dengan $2^5=32\equiv -3$: $2^{30}\equiv (-3)^6=729\equiv 29$, $2^{34}\equiv 29\cdot 16=464\equiv 9 \neq 1$, jadi $35$ komposit! Latihan: uji $n=33$ dan $n=65$ dengan basis $2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan uji komposit dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 14. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pengujian lalu menyatakan prima saat $2^{n-1} \equiv 1 \pmod{n}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Euler dan Wilson</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas latihan euler dan wilson secara runtut melalui eksponen besar dengan modulus komposit koprima, dua dan tiga digit terakhir via $\varphi(100)$ dan $\varphi(1000)$, latihan faktorial mundur dengan teorema wilson, latihan campuran euler + crt untuk basis tak koprima, latihan jumlah faktorial $(p-1)! + (p-2)! \bmod p$, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Eksponen besar dengan modulus komposit koprima</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada melatih alur hitung $\varphi(m)$ lalu reduksi eksponen dalam rangkaian latihan euler dan wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab eksponen besar dengan modulus komposit koprima, pembaca mampu melatih alur hitung $\varphi(m)$ lalu reduksi eksponen secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Melatih alur hitung $\varphi(m)$ lalu reduksi eksponen.</li><li>Prasyarat: teorema euler (bab 6a).</li><li>Verifikasi hasil dan batasan berlakunya teorema pada eksponen besar dengan modulus komposit koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tulis faktorisasi $m$, hitung $\varphi(m)$, cek $\gcd(a,m)=1$, reduksi $n \bmod \varphi(m)$, lalu evaluasi hasilnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja eksponen besar dengan modulus komposit koprima: (1) pastikan prasyarat (teorema euler (bab 6a)) terpenuhi; (2) jalankan prosedur inti untuk melatih alur hitung $\varphi(m)$ lalu reduksi eksponen; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $7^{1000} \bmod 15$: $\varphi(15)=8$, $\gcd(7,15)=1$, $1000 \equiv 0 \pmod{8} \implies 7^0 = 1 \pmod{15}$. Untuk $3^{101} \bmod 20$: $\varphi(20)=8$, $101 \equiv 5 \pmod{8} \implies 3^5 = 243 \equiv 3 \pmod{20}$. Latihan: hitung $11^{2026} \bmod 24$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan rutin Teorema Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 13 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung $\varphi(m)$ untuk modulus hasil kali tiga prima kecil.</p>

  </details>

  <details>
  <summary><h3>B. Dua dan tiga digit terakhir via $\varphi(100)$ dan $\varphi(1000)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghitung $a^n \bmod 100$ dan $\bmod 1000$ dalam rangkaian latihan euler dan wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab dua dan tiga digit terakhir via $\varphi(100)$ dan $\varphi(1000)$, pembaca mampu menghitung $a^n \bmod 100$ dan $\bmod 1000$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghitung $a^n \bmod 100$ dan $\bmod 1000$.</li><li>Prasyarat: $\varphi(100)=40, \varphi(1000)=400$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada dua dan tiga digit terakhir via $\varphi(100)$ dan $\varphi(1000)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua digit terakhir gunakan $\varphi(100)=40$; untuk tiga digit terakhir gunakan $\varphi(1000)=400$ (keduanya sah saat digit akhir $a$ adalah $1,3,7,9$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja dua dan tiga digit terakhir via $\varphi(100)$ dan $\varphi(1000)$: (1) pastikan prasyarat ($\varphi(100)=40, \varphi(1000)=400$) terpenuhi; (2) jalankan prosedur inti untuk menghitung $a^n \bmod 100$ dan $\bmod 1000$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua digit terakhir $7^{82}$ adalah $7^{82 \bmod 40} = 7^2 = 49$. Latihan: cari dua digit terakhir $9^{123}$ dan tiga digit terakhir $3^{402}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan aplikasi digit akhir basis sepuluh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan angka nol di depan bila hasil modulo $100$ bernilai satu digit (mis. $07$).</p>

  </details>

  <details>
  <summary><h3>C. Latihan faktorial mundur dengan Teorema Wilson</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghitung $(p-2)!, (p-3)!, (p-4)! \bmod p$ dalam rangkaian latihan euler dan wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab latihan faktorial mundur dengan teorema wilson, pembaca mampu menghitung $(p-2)!, (p-3)!, (p-4)! \bmod p$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghitung $(p-2)!, (p-3)!, (p-4)! \bmod p$.</li><li>Prasyarat: bab 4c–4d.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada latihan faktorial mundur dengan teorema wilson.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mulai dari $(p-1)! \equiv -1$, kupas satu faktor per langkah menggunakan invers kecil modulo $p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja latihan faktorial mundur dengan teorema wilson: (1) pastikan prasyarat (bab 4c–4d) terpenuhi; (2) jalankan prosedur inti untuk menghitung $(p-2)!, (p-3)!, (p-4)! \bmod p$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $14! \bmod 17$: $16!\equiv -1, 15!\equiv 1$, lalu $-2(14!)\equiv 1 \implies 14! \equiv 8 \pmod{17}$. Lanjut $13!$: $-3(13!)\equiv 8 \implies 13! \equiv 8 \cdot (-3)^{-1} \equiv 8 \cdot 11 = 88 \equiv 3 \pmod{17}$ (cek: $14\cdot 3 = 42 \equiv 8$). Latihan: hitung $15! \bmod 19$ dan $14! \bmod 19$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manipulatif Teorema Wilson.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan maju $1\cdot 2\cdot 3\cdots 14$ alih-alih mengupas mundur dari $16!$.</p>

  </details>

  <details>
  <summary><h3>D. Latihan campuran Euler + CRT untuk basis tak koprima</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menyelesaikan $a^n \bmod m$ ketika $\gcd(a, m) > 1$ dalam rangkaian latihan euler dan wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab latihan campuran euler + crt untuk basis tak koprima, pembaca mampu menyelesaikan $a^n \bmod m$ ketika $\gcd(a, m) > 1$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menyelesaikan $a^n \bmod m$ ketika $\gcd(a, m) > 1$.</li><li>Prasyarat: bab 7d.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada latihan campuran euler + crt untuk basis tak koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktorkan $m = \prod p_i^{e_i}$, evaluasi masing-masing pangkat modulo $p_i^{e_i}$ (langsung $0$ jika $p_i \mid a$ dan $n \ge e_i$, atau via Euler jika $p_i \nmid a$), lalu gabungkan dengan CRT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja latihan campuran euler + crt untuk basis tak koprima: (1) pastikan prasyarat (bab 7d) terpenuhi; (2) jalankan prosedur inti untuk menyelesaikan $a^n \bmod m$ ketika $\gcd(a, m) > 1$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $6^{50} \bmod 35$: $6 \equiv 1 \pmod{5} \implies 6^{50}\equiv 1(5)$; $6 \equiv -1 \pmod{7} \implies 6^{50}\equiv 1(7)$. CRT memberi $1 \pmod{35}$. Untuk $6^{50} \bmod 45$: $6^{50}\equiv 0(9)$ dan $1(5)$, CRT memberi $36 \pmod{45}$. Latihan: hitung $4^{100} \bmod 36$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan integrasi Euler dan CRT.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus Euler ketika ada faktor prima bersama antara $a$ dan $m$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan jumlah faktorial $(p-1)! + (p-2)! \bmod p$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggabungkan sifat wilson dan kongruensi faktorial dalam rangkaian latihan euler dan wilson.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab latihan jumlah faktorial $(p-1)! + (p-2)! \bmod p$, pembaca mampu menggabungkan sifat wilson dan kongruensi faktorial secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggabungkan sifat Wilson dan kongruensi faktorial.</li><li>Prasyarat: wilson dan turunannya.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada latihan jumlah faktorial $(p-1)! + (p-2)! \bmod p$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $(p-1)! \equiv -1$ dan $(p-2)! \equiv +1$ sehingga jumlah $(p-1)! + (p-2)! \equiv 0 \pmod{p}$ untuk seluruh prima $p$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja latihan jumlah faktorial $(p-1)! + (p-2)! \bmod p$: (1) pastikan prasyarat (wilson dan turunannya) terpenuhi; (2) jalankan prosedur inti untuk menggabungkan sifat wilson dan kongruensi faktorial; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=7$, $6! + 5! = 720 + 120 = 840 = 7 \times 120 \equiv 0 \pmod{7}$. Latihan: buktikan $p \mid ((p-1)! + (p-2)! + (p-3)!)$? Uji pada $p=5, 7, 11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pembuktian faktorial modular.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 15. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung faktorial mentah bernilai jutaan untuk prima $p>11$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita sisa pangkat raksasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas soal cerita sisa pangkat raksasa secara runtut melalui hari apa setelah $a^n$ hari berlalu?, posisi jarum jam setelah $a^n$ jam, kode cek digit terakhir transaksi raksasa, perluasan kotak waktu $24$ jam dengan $\varphi(24)=8$, evaluasi cepat masalah kompetisi (olimpiade dasar), dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Hari apa setelah $a^n$ hari berlalu?</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menerapkan $a^n \bmod 7$ memakai fermat kecil ($p-1=6$) dalam rangkaian soal cerita sisa pangkat raksasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab hari apa setelah $a^n$ hari berlalu?, pembaca mampu menerapkan $a^n \bmod 7$ memakai fermat kecil ($p-1=6$) secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menerapkan $a^n \bmod 7$ memakai Fermat kecil ($p-1=6$).</li><li>Prasyarat: sisa modulo $7$ dan pemetaan nama hari.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada hari apa setelah $a^n$ hari berlalu?.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena satu minggu berisi $7$ hari (bilangan prima!), mencari hari setelah $a^n$ hari cukup mereduksi $n \bmod 6$ lalu menambahkan sisanya ke indeks hari ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja hari apa setelah $a^n$ hari berlalu?: (1) pastikan prasyarat (sisa modulo $7$ dan pemetaan nama hari) terpenuhi; (2) jalankan prosedur inti untuk menerapkan $a^n \bmod 7$ memakai fermat kecil ($p-1=6$); (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika hari ini Senin, hari apa setelah $2^{100}$ hari? Karena $100 \equiv 4 \pmod{6}$, $2^{100} \equiv 2^4 = 16 \equiv 2 \pmod{7}$, sehingga $2$ hari setelah Senin adalah Rabu! Latihan: cari hari setelah $3^{2026}$ hari dari Jumat.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung Fermat kecil pada siklus pekan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 14 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen modulo $7$ alih-alih modulo $6$.</p>

  </details>

  <details>
  <summary><h3>B. Posisi jarum jam setelah $a^n$ jam</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menerapkan teorema euler dengan modulus $12$ ($\varphi(12)=4$) dalam rangkaian soal cerita sisa pangkat raksasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab posisi jarum jam setelah $a^n$ jam, pembaca mampu menerapkan teorema euler dengan modulus $12$ ($\varphi(12)=4$) secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menerapkan Teorema Euler dengan modulus $12$ ($\varphi(12)=4$).</li><li>Prasyarat: penanganan kasus koprima vs tak koprima mod $12$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada posisi jarum jam setelah $a^n$ jam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pergerakan $5^n$ atau $7^n$ jam, langsung gunakan $\varphi(12)=4$. Untuk $2^n$ atau $3^n$ jam, pisahkan faktor $4$ dan $3$ lalu satukan dengan CRT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja posisi jarum jam setelah $a^n$ jam: (1) pastikan prasyarat (penanganan kasus koprima vs tak koprima mod $12$) terpenuhi; (2) jalankan prosedur inti untuk menerapkan teorema euler dengan modulus $12$ ($\varphi(12)=4$); (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sekarang pukul $00.00$; pukul berapa setelah $5^{2025}$ jam? Karena $\gcd(5,12)=1$ dan $2025 \equiv 1 \pmod{4}$, maka $5^{2025} \equiv 5 \pmod{12}$ (pukul $05.00$). Latihan: cari posisi jam setelah $7^{1002}$ jam dari pukul $03.00$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi Euler pada siklus $12$-jam.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $2^{2025} \equiv 2^1 \pmod{12}$ tanpa mengecek $\gcd(2,12)>1$.</p>

  </details>

  <details>
  <summary><h3>C. Kode cek digit terakhir transaksi raksasa</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menemukan digit akhir atau dua digit akhir dari angka berformat $a^n$ dalam rangkaian soal cerita sisa pangkat raksasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab kode cek digit terakhir transaksi raksasa, pembaca mampu menemukan digit akhir atau dua digit akhir dari angka berformat $a^n$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menemukan digit akhir atau dua digit akhir dari angka berformat $a^n$.</li><li>Prasyarat: teorema euler modulo $10$ dan $100$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada kode cek digit terakhir transaksi raksasa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kode verifikasi berbasis pangkat besar, digit satuan dan puluhan diperoleh instan melalui $\varphi(10)=4$ dan $\varphi(100)=40$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja kode cek digit terakhir transaksi raksasa: (1) pastikan prasyarat (teorema euler modulo $10$ dan $100$) terpenuhi; (2) jalankan prosedur inti untuk menemukan digit akhir atau dua digit akhir dari angka berformat $a^n$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: suatu nomor referensi berformat $7^{4021}$. Dua digit akhirnya: $4021 \equiv 21 \pmod{40}$, maka $7^{21} = 7 \cdot (7^4)^5 \equiv 7 \cdot 1^5 = 07 \pmod{100}$. Latihan: tentukan dua digit akhir $9^{1003}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi verifikasi digit akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan angka nol di depan saat menjawab dua digit akhir.</p>

  </details>

  <details>
  <summary><h3>D. Perluasan kotak waktu $24$ jam dengan $\varphi(24)=8$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menerapkan euler pada siklus harian penuh $24$ jam dalam rangkaian soal cerita sisa pangkat raksasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab perluasan kotak waktu $24$ jam dengan $\varphi(24)=8$, pembaca mampu menerapkan euler pada siklus harian penuh $24$ jam secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menerapkan Euler pada siklus harian penuh $24$ jam.</li><li>Prasyarat: faktorisasi $24 = 8 \times 3$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada perluasan kotak waktu $24$ jam dengan $\varphi(24)=8$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bilangan ganjil yang bukan kelipatan $3$ bersifat koprima dengan $24$, sehingga pangkatnya berulang paling lambat setiap $8$ langkah (bahkan sebenarnya setiap $2$ langkah karena $\lambda(24)=2$!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja perluasan kotak waktu $24$ jam dengan $\varphi(24)=8$: (1) pastikan prasyarat (faktorisasi $24 = 8 \times 3$) terpenuhi; (2) jalankan prosedur inti untuk menerapkan euler pada siklus harian penuh $24$ jam; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $5^2=25\equiv 1, 7^2=49\equiv 1, 11^2=121\equiv 1 \pmod{24}$! Jadi setelah $11^{999}$ jam dari pukul $00.00$, jam menunjukkan pukul $11.00$. Latihan: buktikan $a^2 \equiv 1 \pmod{24}$ untuk semua $\gcd(a,24)=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus modulus $24$ yang lebih kuat dari $\varphi(24)=8$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menyadari bahwa beberapa bilangan punya orde jauh lebih kecil dari $\varphi(m)$.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi cepat masalah kompetisi (olimpiade dasar)</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggabungkan fermat, euler, dan crt dalam satu soal cerita dalam rangkaian soal cerita sisa pangkat raksasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab evaluasi cepat masalah kompetisi (olimpiade dasar), pembaca mampu menggabungkan fermat, euler, dan crt dalam satu soal cerita secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggabungkan Fermat, Euler, dan CRT dalam satu soal cerita.</li><li>Prasyarat: sintesis seluruh bab 1–14.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada evaluasi cepat masalah kompetisi (olimpiade dasar).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soal kompetisi sering menanyakan sisa $a^n + b^m$ saat dibagi $pq$ atau $p^2$. Pecah sesuai modulus koprima, selesaikan dengan Fermat/Euler, lalu rekonstruksi lewat CRT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja evaluasi cepat masalah kompetisi (olimpiade dasar): (1) pastikan prasyarat (sintesis seluruh bab 1–14) terpenuhi; (2) jalankan prosedur inti untuk menggabungkan fermat, euler, dan crt dalam satu soal cerita; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cari sisa $2^{2026} + 3^{2026}$ dibagi $15$. Mod $3$: $2^{2026}+0 \equiv (-1)^{2026}=1$. Mod $5$: $2^{2026} \equiv 2^2 = 4$ dan $3^{2026} \equiv 3^2 = 4$, jumlah $8 \equiv 3 \pmod{5}$. CRT $(1,3),(3,5)$ memberi $13 \pmod{15}$! Latihan: cari sisa $2^{1000} + 5^{1000}$ dibagi $21$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan menuju strategi olimpiade (rumpun 08).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 16. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung $\varphi(15)=8$ tanpa menyadari pemecahan per prima jauh lebih cepat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir kerja hitung yang dihemat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas menaksir kerja hitung yang dihemat secara runtut melalui perkiraan jumlah digit mentah $a^n$, membandingkan perkalian langsung vs kuadrat berulang, kapan faktorial kecil dihitung langsung vs lewat wilson, menghemat kerja lewat $\lambda(m)$ (orde universal carmichael) secara intuitif, estimasi waktu uji pada kalkulator vs skrip python, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Perkiraan jumlah digit mentah $a^n$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggunakan logaritma $\lfloor n \log_{10} a \rfloor + 1$ dalam rangkaian menaksir kerja hitung yang dihemat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab perkiraan jumlah digit mentah $a^n$, pembaca mampu menggunakan logaritma $\lfloor n \log_{10} a \rfloor + 1$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggunakan logaritma $\lfloor n \log_{10} a \rfloor + 1$.</li><li>Prasyarat: logaritma basis $10$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada perkiraan jumlah digit mentah $a^n$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui bahwa $3^{2026}$ memiliki $\lfloor 2026 \cdot 0{,}4771 \rfloor + 1 = 967$ digit menegaskan betapa mustahilnya perhitungan langsung tanpa Fermat atau Euler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja perkiraan jumlah digit mentah $a^n$: (1) pastikan prasyarat (logaritma basis $10$) terpenuhi; (2) jalankan prosedur inti untuk menggunakan logaritma $\lfloor n \log_{10} a \rfloor + 1$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $7^{1000}$ memiliki $\lfloor 1000 \cdot 0{,}8451 \rfloor + 1 = 846$ digit; dengan Euler mod $100$, kita cukup menghitung $7^0 = 1$! Latihan: taksir banyaknya digit $2^{10000}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Apresiasi kuantitatif penghematan kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 15 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma natural $\ln$ alih-alih $\log_{10}$ untuk menghitung digit desimal.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan perkalian langsung vs kuadrat berulang</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengukur penghematan dari $n$ langkah menjadi $\approx 1{,}5 \log_2 n$ dalam rangkaian menaksir kerja hitung yang dihemat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab membandingkan perkalian langsung vs kuadrat berulang, pembaca mampu mengukur penghematan dari $n$ langkah menjadi $\approx 1{,}5 \log_2 n$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengukur penghematan dari $n$ langkah menjadi $\approx 1{,}5 \log_2 n$.</li><li>Prasyarat: representasi biner eksponen.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada membandingkan perkalian langsung vs kuadrat berulang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksponensiasi langsung memerlukan $n-1$ perkalian. Kuadrat berulang memotongnya menjadi sekitar $1{,}5 \log_2 n$, dan reduksi Fermat/Euler memotong $n$ lebih dulu ke $r < \varphi(m)$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja membandingkan perkalian langsung vs kuadrat berulang: (1) pastikan prasyarat (representasi biner eksponen) terpenuhi; (2) jalankan prosedur inti untuk mengukur penghematan dari $n$ langkah menjadi $\approx 1{,}5 \log_2 n$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $3^{2026} \bmod 100$, langsung = $2025$ perkalian angka hingga $967$ digit; Euler + kuadrat berulang = hanya $\approx 6$ perkalian angka $2$-digit! Latihan: hitung perbandingan langkah untuk $5^{1000} \bmod 13$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis efisiensi algoritmik sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira reduksi eksponen $n \bmod \varphi(m)$ hanya menghemat memori tanpa menghemat waktu.</p>

  </details>

  <details>
  <summary><h3>C. Kapan faktorial kecil dihitung langsung vs lewat Wilson</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menentukan titik impas untuk $(p-k)! \bmod p$ dalam rangkaian menaksir kerja hitung yang dihemat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab kapan faktorial kecil dihitung langsung vs lewat wilson, pembaca mampu menentukan titik impas untuk $(p-k)! \bmod p$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menentukan titik impas untuk $(p-k)! \bmod p$.</li><li>Prasyarat: perbandingan $k$ vs $p-k$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada kapan faktorial kecil dihitung langsung vs lewat wilson.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $k < p/2$, menghitung $(p-k)!$ mundur dari Wilson $(p-1)! \equiv -1$ selalu lebih pendek daripada menghitung maju dari $1$. Titik impasnya tepat di $k = (p-1)/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja kapan faktorial kecil dihitung langsung vs lewat wilson: (1) pastikan prasyarat (perbandingan $k$ vs $p-k$) terpenuhi; (2) jalankan prosedur inti untuk menentukan titik impas untuk $(p-k)! \bmod p$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=19$, $15!$ ($k=4$) jauh lebih cepat dihitung mundur via Wilson ($4$ langkah) daripada maju ($14$ langkah). Sebaliknya $4!$ lebih cepat dihitung maju ($3$ langkah). Latihan: tentukan arah terbaik untuk $9! \bmod 17$ dan $14! \bmod 17$.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi arah perhitungan faktorial.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memaksa pakai Wilson bahkan untuk menghitung $3! \bmod 101$.</p>

  </details>

  <details>
  <summary><h3>D. Menghemat kerja lewat $\lambda(m)$ (orde universal Carmichael) secara intuitif</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengamati bahwa beberapa modulus punya periode bersama lebih kecil dari $\varphi(m)$ dalam rangkaian menaksir kerja hitung yang dihemat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menghemat kerja lewat $\lambda(m)$ (orde universal carmichael) secara intuitif, pembaca mampu mengamati bahwa beberapa modulus punya periode bersama lebih kecil dari $\varphi(m)$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengamati bahwa beberapa modulus punya periode bersama lebih kecil dari $\varphi(m)$.</li><li>Prasyarat: faktor $\operatorname{kpk}(p-1, q-1)$ vs $(p-1)(q-1)$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menghemat kerja lewat $\lambda(m)$ (orde universal carmichael) secara intuitif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $m = pq$ koprima, hasil kali $(p-1)(q-1)$ selalu mengandung faktor $2$ dua kali. Mengambil $\operatorname{kpk}(p-1, q-1)$ sering memotong periode eksponen hingga separuh atau lebih!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menghemat kerja lewat $\lambda(m)$ (orde universal carmichael) secara intuitif: (1) pastikan prasyarat (faktor $\operatorname{kpk}(p-1, q-1)$ vs $(p-1)(q-1)$) terpenuhi; (2) jalankan prosedur inti untuk mengamati bahwa beberapa modulus punya periode bersama lebih kecil dari $\varphi(m)$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=15=3\cdot 5$, $\varphi(15)=8$, namun $\operatorname{kpk}(2,4)=4$: seluruh unit $\{1,2,4,7,8,11,13,14\}$ memenuhi $a^4 \equiv 1 \pmod{15}$! Latihan: bandingkan $\varphi(24)$ dan $\operatorname{kpk}(4,2)$ untuk $24=8\cdot 3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan efisiensi lanjutan; definisi formal $\lambda(m)$ dibahas pada Buku 05 dan rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\operatorname{kpk}(p-1,q-1)$ padahal $m$ tidak bebas kuadrat tanpa menyesuaikan pangkat prima.</p>

  </details>

  <details>
  <summary><h3>E. Estimasi waktu uji pada kalkulator vs skrip Python</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menguji batas perhitungan manual yang realistis dalam rangkaian menaksir kerja hitung yang dihemat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab estimasi waktu uji pada kalkulator vs skrip python, pembaca mampu menguji batas perhitungan manual yang realistis secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menguji batas perhitungan manual yang realistis.</li><li>Prasyarat: penerapan <code>pow(a, n, m)</code> modular.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada estimasi waktu uji pada kalkulator vs skrip python.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di Python, fungsi bawaan <code>pow(a, n, m)</code> menjalankan eksponensiasi biner modular dalam waktu milidetik bahkan untuk $m$ ribuan digit. Secara manual, kombinasi Fermat/Euler menjaga semua angka tetap dua digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja estimasi waktu uji pada kalkulator vs skrip python: (1) pastikan prasyarat (penerapan <code>pow(a, n, m)</code> modular) terpenuhi; (2) jalankan prosedur inti untuk menguji batas perhitungan manual yang realistis; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhitungan $3^{2026} \bmod 100$ selesai dengan tangan dalam $30$ detik via Euler, sedangkan <code>pow(3, 2026, 100)</code> langsung mengeluarkan hasil $29$. Latihan: bandingkan kecepatan tangan Anda untuk $7^{1234} \bmod 17$.</p>

  <h4>Batas Cakupan</h4>
  <p>Keseimbangan keterampilan manual dan verifikasi komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 17. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung <code>(a ** n) % m</code> di Python (membangun bilangan raksasa dahulu) alih-alih <code>pow(a, n, m)</code>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teorema dan struktur sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teorema dan struktur sisa secara runtut melalui orde multiplikatif sebagai pembagi $\varphi(m)$, teorema lagrange versi aritmetik modular, pembagi sejati dari $a^p - 1$ dan pola prima mersenne, akar persamaan $x^2 \equiv 1 \pmod{p}$ dan bukti wilson, polinom fermat dan jumlah akar modulo prima, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Orde multiplikatif sebagai pembagi $\varphi(m)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memahami bahwa eksponen terkecil $d$ dengan $a^d \equiv 1$ pasti membagi $\varphi(m)$ dalam rangkaian teorema dan struktur sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab orde multiplikatif sebagai pembagi $\varphi(m)$, pembaca mampu memahami bahwa eksponen terkecil $d$ dengan $a^d \equiv 1$ pasti membagi $\varphi(m)$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memahami bahwa eksponen terkecil $d$ dengan $a^d \equiv 1$ pasti membagi $\varphi(m)$.</li><li>Prasyarat: algoritma pembagian pada eksponen.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada orde multiplikatif sebagai pembagi $\varphi(m)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $d$ adalah bilangan asli terkecil sehingga $a^d \equiv 1 \pmod{m}$, tulis $\varphi(m) = qd + r$. Maka $1 \equiv a^{\varphi(m)} \equiv a^r \pmod{m}$, sehingga $r=0$ dan $d \mid \varphi(m)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja orde multiplikatif sebagai pembagi $\varphi(m)$: (1) pastikan prasyarat (algoritma pembagian pada eksponen) terpenuhi; (2) jalankan prosedur inti untuk memahami bahwa eksponen terkecil $d$ dengan $a^d \equiv 1$ pasti membagi $\varphi(m)$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulo $13$, $\varphi(13)=12$. Orde dari $2$ adalah $12$, orde dari $3$ adalah $3$, orde dari $5$ adalah $4$, dan orde dari $12$ adalah $2$; semuanya membagi $12$! Latihan: cari orde semua unit modulo $9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fondasi teori grup siklis dan akar primitif (rumpun 03).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 16 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap pembagi $\varphi(m)$ otomatis harus menjadi orde dari suatu basis tanpa mengecek eksistensinya.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Lagrange versi aritmetik modular</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada melihat fermat dan euler sebagai wujud $|g|$ menghabiskan orde elemen dalam rangkaian teorema dan struktur sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab teorema lagrange versi aritmetik modular, pembaca mampu melihat fermat dan euler sebagai wujud $|g|$ menghabiskan orde elemen secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Melihat Fermat dan Euler sebagai wujud $|G|$ menghabiskan orde elemen.</li><li>Prasyarat: definisi grup hingga $(\mathbb{z}/m\mathbb{z})^\times$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada teorema lagrange versi aritmetik modular.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sembarang grup hingga $G$ berorde $|G|$, setiap elemen $a \in G$ memenuhi $a^{|G|} = e$. Untuk $G = (\mathbb{Z}/m\mathbb{Z})^\times$, $|G| = \varphi(m)$, langsung melahirkan Teorema Euler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja teorema lagrange versi aritmetik modular: (1) pastikan prasyarat (definisi grup hingga $(\mathbb{z}/m\mathbb{z})^\times$) terpenuhi; (2) jalankan prosedur inti untuk melihat fermat dan euler sebagai wujud $|g|$ menghabiskan orde elemen; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=8$, grup $G = \{1,3,5,7\}$ berorde $4$; setiap elemen bahkan memiliki orde $2$ ($a^2 \equiv 1$), sehingga pasti $a^4 \equiv 1 \pmod{8}$. Latihan: verifikasi orde semua elemen $U_{10}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perspektif teori grup tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $U_m$ selalu berupa grup siklis untuk setiap $m$ (gagal pada $U_8$).</p>

  </details>

  <details>
  <summary><h3>C. Pembagi sejati dari $a^p - 1$ dan pola prima Mersenne</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengamati bahwa faktor prima dari $2^p - 1$ berbentuk $2kp + 1$ dalam rangkaian teorema dan struktur sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab pembagi sejati dari $a^p - 1$ dan pola prima mersenne, pembaca mampu mengamati bahwa faktor prima dari $2^p - 1$ berbentuk $2kp + 1$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengamati bahwa faktor prima dari $2^p - 1$ berbentuk $2kp + 1$.</li><li>Prasyarat: orde $2$ modulo $q$ harus tepat $p$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada pembagi sejati dari $a^p - 1$ dan pola prima mersenne.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika prima ganjil $q$ membagi $2^p - 1$ ($p$ prima), maka $2^p \equiv 1 \pmod{q}$ dan $2 \not\equiv 1$, sehingga orde $2$ modulo $q$ tepat $p$. Oleh karena itu $p \mid (q-1)$, dan karena $q$ ganjil, $q = 2kp + 1$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja pembagi sejati dari $a^p - 1$ dan pola prima mersenne: (1) pastikan prasyarat (orde $2$ modulo $q$ harus tepat $p$) terpenuhi; (2) jalankan prosedur inti untuk mengamati bahwa faktor prima dari $2^p - 1$ berbentuk $2kp + 1$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=11$, $2^{11}-1 = 2047 = 23 \times 89$. Kedua faktornya tepat berbentuk $2k(11)+1$: $23 = 2(1)(11)+1$ dan $89 = 2(4)(11)+1$! Latihan: cari faktor prima berbentuk $2k(23)+1$ dari $2^{23}-1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung Fermat kecil pada bilangan Mersenne.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji pembagi sembarang prima kecil pada $2^p-1$ tanpa menyaring bentuk $2kp+1$.</p>

  </details>

  <details>
  <summary><h3>D. Akar persamaan $x^2 \equiv 1 \pmod{p}$ dan bukti Wilson</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghubungkan sifat lapangan $\mathbb{z}/p\mathbb{z}$ dengan pemasangan invers dalam rangkaian teorema dan struktur sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab akar persamaan $x^2 \equiv 1 \pmod{p}$ dan bukti wilson, pembaca mampu menghubungkan sifat lapangan $\mathbb{z}/p\mathbb{z}$ dengan pemasangan invers secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghubungkan sifat lapangan $\mathbb{Z}/p\mathbb{Z}$ dengan pemasangan invers.</li><li>Prasyarat: pemfaktoran $(x-1)(x+1) \equiv 0 \pmod{p}$.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada akar persamaan $x^2 \equiv 1 \pmod{p}$ dan bukti wilson.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam lapangan $\mathbb{Z}/p\mathbb{Z}$ tidak ada pembagi nol, sehingga $x^2 \equiv 1$ hanya memiliki tepat dua solusi ($1$ dan $-1$). Berbeda dari modulus komposit seperti $8$, di mana $x^2 \equiv 1$ punya $4$ solusi ($1,3,5,7$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja akar persamaan $x^2 \equiv 1 \pmod{p}$ dan bukti wilson: (1) pastikan prasyarat (pemfaktoran $(x-1)(x+1) \equiv 0 \pmod{p}$) terpenuhi; (2) jalankan prosedur inti untuk menghubungkan sifat lapangan $\mathbb{z}/p\mathbb{z}$ dengan pemasangan invers; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $\mathbb{Z}/15\mathbb{Z}$, $x^2 \equiv 1$ memiliki $4$ solusi: $1, 4, 11, 14$ ($4^2=16\equiv 1$). Itulah sebabnya pemasangan invers Wilson memberi $+1$, bukan $-1$, modulo $15$. Latihan: cari semua solusi $x^2 \equiv 1 \pmod{21}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan struktural antara modulus prima dan komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka $x^2 \equiv 1 \pmod{m}$ selalu hanya punya dua akar untuk semua $m$.</p>

  </details>

  <details>
  <summary><h3>E. Polinom Fermat dan jumlah akar modulo prima</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mengamati bahwa $x^d \equiv 1 \pmod{p}$ punya tepat $\gcd(d, p-1)$ akar dalam rangkaian teorema dan struktur sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab polinom fermat dan jumlah akar modulo prima, pembaca mampu mengamati bahwa $x^d \equiv 1 \pmod{p}$ punya tepat $\gcd(d, p-1)$ akar secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mengamati bahwa $x^d \equiv 1 \pmod{p}$ punya tepat $\gcd(d, p-1)$ akar.</li><li>Prasyarat: persiapan teori akar primitif (buku 13).</li><li>Verifikasi hasil dan batasan berlakunya teorema pada polinom fermat dan jumlah akar modulo prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima $p$, kongruensi $x^{p-1} \equiv 1 \pmod{p}$ dipenuhi oleh seluruh $p-1$ elemen tak nol. Lebih umum, $x^d \equiv 1 \pmod{p}$ selalu memiliki tepat $\gcd(d, p-1)$ solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja polinom fermat dan jumlah akar modulo prima: (1) pastikan prasyarat (persiapan teori akar primitif (buku 13)) terpenuhi; (2) jalankan prosedur inti untuk mengamati bahwa $x^d \equiv 1 \pmod{p}$ punya tepat $\gcd(d, p-1)$ akar; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulo $13$ ($p-1=12$), $x^4 \equiv 1$ punya tepat $\gcd(4,12)=4$ solusi ($1, 5, 8, 12$). Sedangkan $x^5 \equiv 1$ hanya punya $\gcd(5,12)=1$ solusi ($x=1$). Latihan: hitung banyaknya solusi $x^6 \equiv 1 \pmod{19}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan penghitungan akar polinom dengan Fermat kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan ke Bab 18. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung akar $x^d \equiv 1$ dengan menebak secara acak tanpa memakai $\gcd(d, p-1)$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penerapan pada sisa berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kajian kasus penerapan pada sisa berulang secara runtut melalui menentukan siklus penuh desimal $1/p$ dan $1/m$, memodelkan sistem siklus ganda dengan fermat + crt, mendeteksi sifat berulang dari pangkat faktorial dan pangkat tinggi, verifikasi anomali pada siklus komposit via perbandingan fermat-euler, menyusun protokol verifikasi ganda (manual + komputasi), sintesis penutup: peta jalan ke fungsi euler dan akar primitif, dengan setiap contoh numerik diverifikasi menggunakan komputasi modular Python.</p>

  <details>
  <summary><h3>A. Menentukan siklus penuh desimal $1/p$ dan $1/m$</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada memetakan panjang periode desimal untuk prima kecil dan komposit dalam rangkaian kajian kasus penerapan pada sisa berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menentukan siklus penuh desimal $1/p$ dan $1/m$, pembaca mampu memetakan panjang periode desimal untuk prima kecil dan komposit secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Memetakan panjang periode desimal untuk prima kecil dan komposit.</li><li>Prasyarat: teorema euler basis $10$ (bab 7f).</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menentukan siklus penuh desimal $1/p$ dan $1/m$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kajian kasus membandingkan panjang periode $d$ terhadap batas atas teoritis $\varphi(m)$ untuk $m = 7, 11, 13, 17, 19, 21,$ dan $27$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menentukan siklus penuh desimal $1/p$ dan $1/m$: (1) pastikan prasyarat (teorema euler basis $10$ (bab 7f)) terpenuhi; (2) jalankan prosedur inti untuk memetakan panjang periode desimal untuk prima kecil dan komposit; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $d(7)=6=\varphi(7)$, $d(11)=2 \mid 10$, $d(13)=6 \mid 12$, $d(17)=16=\varphi(17)$, $d(21)=6 \mid 12$. Semua periode membagi tepat $\varphi(m)$. Latihan: hitung $d(19)$ dengan menguji pembagi $18$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian empiris ekspansi desimal berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 17 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan $m$ yang lebih besar selalu memiliki periode desimal lebih panjang ($d(11)=2 < d(7)=6$).</p>

  </details>

  <details>
  <summary><h3>B. Memodelkan sistem siklus ganda dengan Fermat + CRT</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menggabungkan periode pangkat $a^n \bmod p_1$ dan $a^n \bmod p_2$ dalam rangkaian kajian kasus penerapan pada sisa berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab memodelkan sistem siklus ganda dengan fermat + crt, pembaca mampu menggabungkan periode pangkat $a^n \bmod p_1$ dan $a^n \bmod p_2$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menggabungkan periode pangkat $a^n \bmod p_1$ dan $a^n \bmod p_2$.</li><li>Prasyarat: integrasi fermat kecil dan teorema sisa cina.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada memodelkan sistem siklus ganda dengan fermat + crt.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah kejadian bergantung pada dua jam biologis atau astronomis dengan periode prima $p_1$ dan $p_2$, posisi serentaknya setelah $a^n$ satuan waktu dihitung terpisah lalu digabung lewat CRT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja memodelkan sistem siklus ganda dengan fermat + crt: (1) pastikan prasyarat (integrasi fermat kecil dan teorema sisa cina) terpenuhi; (2) jalankan prosedur inti untuk menggabungkan periode pangkat $a^n \bmod p_1$ dan $a^n \bmod p_2$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tentukan sisa $7^{2026}$ dibagi $77 = 7 \cdot 11$. Mod $7$: langsung $0$. Mod $11$: $2026 \bmod 10 = 6 \implies 7^6 \equiv (-4)^6 = 4096 \equiv 4 \pmod{11}$. CRT $(0,7),(4,11)$ memberi $70 \pmod{77}$ (cek: $70 \equiv 0(7), 4(11)$)! Latihan: hitung $5^{2026} \bmod 91$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian gabungan Fermat dan CRT.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung $7^{2026} \bmod 77$ memakai $\varphi(77)=60$ tanpa menyadari $7 \mid 77$.</p>

  </details>

  <details>
  <summary><h3>C. Mendeteksi sifat berulang dari pangkat faktorial dan pangkat tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menganalisis pola $(p-1)!^n \bmod p$ memakai wilson + fermat dalam rangkaian kajian kasus penerapan pada sisa berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab mendeteksi sifat berulang dari pangkat faktorial dan pangkat tinggi, pembaca mampu menganalisis pola $(p-1)!^n \bmod p$ memakai wilson + fermat secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menganalisis pola $(p-1)!^n \bmod p$ memakai Wilson + Fermat.</li><li>Prasyarat: kombinasi wilson dan paritas eksponen.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada mendeteksi sifat berulang dari pangkat faktorial dan pangkat tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $(p-1)! \equiv -1 \pmod{p}$, ekspresi raksasa $(p-1)!^n \bmod p$ langsung mengerucut menjadi $(-1)^n \bmod p$: bernilai $1$ bila $n$ genap dan $p-1$ bila $n$ ganjil!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja mendeteksi sifat berulang dari pangkat faktorial dan pangkat tinggi: (1) pastikan prasyarat (kombinasi wilson dan paritas eksponen) terpenuhi; (2) jalankan prosedur inti untuk menganalisis pola $(p-1)!^n \bmod p$ memakai wilson + fermat; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $12!^{2027} \bmod 13 \equiv (-1)^{2027} = -1 \equiv 12 \pmod{13}$. Sementara $10!^{2026} \bmod 11 \equiv 1 \pmod{11}$. Latihan: hitung $16!^{999} \cdot 15!^{999} \bmod 17$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan estetis gabungan Wilson dan eksponen.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Wilson&rsquo;s Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pangkat dari $(p-1)!$ perlu direduksi lewat $\varphi(p)$ padahal basisnya sendiri sudah $-1$.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi anomali pada siklus komposit via perbandingan Fermat-Euler</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menganalisis perbedaan $a^{m-1} \bmod m$ dengan $a^{\varphi(m)} \bmod m$ dalam rangkaian kajian kasus penerapan pada sisa berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab verifikasi anomali pada siklus komposit via perbandingan fermat-euler, pembaca mampu menganalisis perbedaan $a^{m-1} \bmod m$ dengan $a^{\varphi(m)} \bmod m$ secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menganalisis perbedaan $a^{m-1} \bmod m$ dengan $a^{\varphi(m)} \bmod m$.</li><li>Prasyarat: kriteria fermat vs euler.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada verifikasi anomali pada siklus komposit via perbandingan fermat-euler.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan keduanya pada $m=15, 21, 35, 91, 341$ menyingkap kapan suatu bilangan komposit berperilaku seperti prima pada satu basis tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja verifikasi anomali pada siklus komposit via perbandingan fermat-euler: (1) pastikan prasyarat (kriteria fermat vs euler) terpenuhi; (2) jalankan prosedur inti untuk menganalisis perbedaan $a^{m-1} \bmod m$ dengan $a^{\varphi(m)} \bmod m$; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $m=341$, $2^{340} \equiv 1 \pmod{341}$ (menipu Fermat!), sedangkan $\varphi(341)=10\cdot 30=300$ sehingga $2^{300} \equiv 1$ pasti berlaku untuk semua unit. Latihan: bandingkan $3^{90} \bmod 91$ dengan $3^{72} \bmod 91$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghubung kajian kasus menuju Buku 05 (pseudoprime).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Fermat&rsquo;s Little Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $a^{m-1} \equiv 1$ berarti $m-1 = \varphi(m)$ (salah, $m-1$ bahkan tidak harus kelipatan $\varphi(m)$!).</p>

  </details>

  <details>
  <summary><h3>E. Menyusun protokol verifikasi ganda (manual + komputasi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada mendokumentasikan standar pembuktian jawaban pangkat besar dalam rangkaian kajian kasus penerapan pada sisa berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab menyusun protokol verifikasi ganda (manual + komputasi), pembaca mampu mendokumentasikan standar pembuktian jawaban pangkat besar secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Mendokumentasikan standar pembuktian jawaban pangkat besar.</li><li>Prasyarat: seluruh checklist bab 11d.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada menyusun protokol verifikasi ganda (manual + komputasi).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kajian kasus yang selesai wajib memuat: (1) pernyataan modulus dan faktorisasi; (2) bukti $\gcd(a,m)=1$ atau alasan pemecahan CRT; (3) reduksi eksponen eksplisit; (4) hasil di $[0, m-1]$; (5) cek silang mandiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja menyusun protokol verifikasi ganda (manual + komputasi): (1) pastikan prasyarat (seluruh checklist bab 11d) terpenuhi; (2) jalankan prosedur inti untuk mendokumentasikan standar pembuktian jawaban pangkat besar; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: protokol pada $3^{2026} \bmod 100$: (1) $m=100=4\cdot 25, \varphi=40$; (2) $\gcd(3,100)=1$; (3) $2026 \equiv 26 \pmod{40}$; (4) $3^{26} \equiv 29 \pmod{100}$; (5) cek mod $4$: $3^{26}\equiv 1$, cocok! Latihan: tulis protokol lengkap untuk $7^{2026} \bmod 100$.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar laporan akhir kajian kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K., <em>Euler&rsquo;s Theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan angka akhir tanpa mendokumentasikan bukti syarat $\gcd(a,m)=1$.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis penutup: peta jalan ke fungsi Euler dan akar primitif</h3></summary>

  <p><strong>Catatan:</strong> Fokus utama pada menghubungkan buku 09 ke kelanjutan rumpun 03 dalam rangkaian kajian kasus penerapan pada sisa berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah mempelajari subbab sintesis penutup: peta jalan ke fungsi euler dan akar primitif, pembaca mampu menghubungkan buku 09 ke kelanjutan rumpun 03 secara tepat dan memverifikasinya pada contoh konkret.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti bahasan: Menghubungkan Buku 09 ke kelanjutan rumpun 03.</li><li>Prasyarat: keterkaitan antar-buku cabang teori bilangan.</li><li>Verifikasi hasil dan batasan berlakunya teorema pada sintesis penutup: peta jalan ke fungsi euler dan akar primitif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga teorema di Buku 09 membentuk mesin utama aritmetik modular. Buku 10 membedah fungsi aritmetik $\varphi, \tau, \sigma$, sedangkan Buku 13 memperkenalkan akar primitif untuk membuktikan struktur siklis $(\mathbb{Z}/p\mathbb{Z})^\times$ dan menyempurnakan bukti Teorema Wilson.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja sintesis penutup: peta jalan ke fungsi euler dan akar primitif: (1) pastikan prasyarat (keterkaitan antar-buku cabang teori bilangan) terpenuhi; (2) jalankan prosedur inti untuk menghubungkan buku 09 ke kelanjutan rumpun 03; (3) periksa konsistensi hasil dalam rentang kanonik modulo yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan akar primitif $g$ modulo $p$, setiap $x \in U_p$ ditulis $g^k$, sehingga Fermat ($g^{p-1}\equiv 1$) dan Wilson ($g^{0+1+\dots+(p-2)} \equiv g^{(p-1)(p-2)/2} \equiv -1$) terbukti serentak! Latihan: periksa rumus jumlah eksponen tersebut untuk $p=7, g=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Transisi penutup ke Buku 10 dan Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menutup seluruh sintesis buku. <em>Sumber:</em> Hardy, G. H., &amp; Wright, E. M. (2008), <em>An Introduction to the Theory of Numbers</em>, ed. ke-6, Oxford University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap materi ketiga teorema telah selesai tanpa menyadari struktur siklis yang mendasarinya.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Conrad, K. <em>Fermat&rsquo;s Little Theorem</em>. Expository Notes, University of Connecticut. <a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf">kconrad.math.uconn.edu</a>.</li>
  <li>Conrad, K. <em>Euler&rsquo;s Theorem</em>. Expository Notes, University of Connecticut. <a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/eulerthm.pdf">kconrad.math.uconn.edu</a>.</li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (6th ed.). Oxford University Press.</li>
  <li>Weisstein, E. W. <em>Wilson&rsquo;s Theorem</em>. Wolfram MathWorld. <a href="https://mathworld.wolfram.com/WilsonsTheorem.html">mathworld.wolfram.com</a>.</li>
  <li>PlanetMath. <em>Proof of Wilson&rsquo;s Theorem</em>. <a href="https://planetmath.org/proofofwilsonstheorem">planetmath.org</a>.</li>
</ul>

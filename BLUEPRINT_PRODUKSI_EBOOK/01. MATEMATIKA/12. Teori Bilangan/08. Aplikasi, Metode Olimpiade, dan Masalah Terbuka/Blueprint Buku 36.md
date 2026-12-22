<h1>Teknik Olimpiade Bilangan: LTE, Ordo, dan Pangkat</h1>

<h2>Daftar Bab Buku 36</h2>

<p><strong>Batas Cakupan:</strong> teknik kenaikan pangkat (Lifting The Exponent / LTE), ordo multiplikatif, valuasi p-adik, rumus Legendre, serta penurunan eksponen tingkat olimpiade; dasar ordo dan akar primitif menjadi milik Buku 13, persamaan Diophantine dasar menjadi milik Buku 20–23, dan kumpulan soal resmi menjadi milik cabang Aritmatika.</p>

<h2>Daftar Rujukan</h2>

<ul>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Edisi ke-7). McGraw-Hill.</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-5). Wiley.</li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-6). Oxford University Press.</li>
  <li>Andreescu, T., Andrica, D., &amp; Cucurezeanu, I. (2010). <em>An Introduction to Diophantine Equations</em>. Birkhäuser.</li>
  <li>Parvardi, A. H. (2011). <em>Lifting The Exponent Lemma (LTE)</em>. Monograf Olimpiade Teori Bilangan.</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan teknik kenaikan pangkat</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan valuasi p-adik serta intuisi mengapa faktor prima bertambah teratur pada selisih dan jumlah pangkat.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai gagasan teknik kenaikan pangkat.</p>

  <details>
  <summary><h3>A. Notasi valuasi p-adik dan sifat dasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas notasi valuasi p-adik dan sifat dasar dalam konteks bab 1: gagasan teknik kenaikan pangkat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(n) pada notasi valuasi p-adik dan sifat dasar secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(n) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(n) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(n)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung $v_3(5^9-2^9)=3$ lewat pemfaktoran bertingkat dan bandingkan dengan $v_3(5-2)+v_3(9)=1+2=3$. <strong>Latihan pembaca:</strong> Tentukan $v_5(750)$ dan $v_2(192)$, lalu periksa sifat aditif $v_p(ab)=v_p(a)+v_p(b)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada notasi valuasi p-adik dan sifat dasar; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 1: gagasan teknik kenaikan pangkat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(n)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Sifat ultrametrik pada penjumlahan dan pengurangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sifat ultrametrik pada penjumlahan dan pengurangan dalam konteks bab 1: gagasan teknik kenaikan pangkat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(a+b) pada sifat ultrametrik pada penjumlahan dan pengurangan secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(a+b) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(a+b) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(a+b)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $a=18$ ($v_3=2$) dan $b=24$ ($v_3=1$), diperoleh $v_3(a+b)=v_3(42)=1=\min(2,1)$ karena kedua valuasi berbeda. <strong>Latihan pembaca:</strong> Diberikan $v_2(a)=3$ dan $v_2(b)=3$, berikan contoh sehingga $v_2(a+b)=5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada sifat ultrametrik pada penjumlahan dan pengurangan; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 1: gagasan teknik kenaikan pangkat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(a+b)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Pemfaktoran selisih pangkat n dan suku siklik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemfaktoran selisih pangkat n dan suku siklik dalam konteks bab 1: gagasan teknik kenaikan pangkat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep x^n-y^n pada pemfaktoran selisih pangkat n dan suku siklik secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup x^n-y^n dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok x^n-y^n merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (x^n-y^n) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Faktorisasi $5^3-2^3=(5-2)(25+10+4)=3\times 39$, dengan $v_3(39)=1$, sehingga total $v_3(5^3-2^3)=2$. <strong>Latihan pembaca:</strong> Uraikan $7^3-4^3$ dan periksa berapa kali faktor 3 muncul di setiap faktor.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada pemfaktoran selisih pangkat n dan suku siklik; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 1: gagasan teknik kenaikan pangkat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (x^n-y^n) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Mengapa faktor p bertambah tepat satu per langkah prima</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mengapa faktor p bertambah tepat satu per langkah prima dalam konteks bab 1: gagasan teknik kenaikan pangkat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep p-1+1 pada mengapa faktor p bertambah tepat satu per langkah prima secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup p-1+1 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok p-1+1 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (p-1+1) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $x=5, y=2, p=3$, jumlah $x^2+xy+y^2=39\equiv 3\pmod 9$, sehingga menambah tepat satu faktor 3 ($v_3=1$). <strong>Latihan pembaca:</strong> Uji jumlah $\sum_{k=0}^{4} 7^k 2^{4-k}$ modulo 25 untuk melihat sisa 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada mengapa faktor p bertambah tepat satu per langkah prima; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 1: gagasan teknik kenaikan pangkat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (p-1+1) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Induksi pangkat p untuk membentuk pola LTE</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas induksi pangkat p untuk membentuk pola lte dalam konteks bab 1: gagasan teknik kenaikan pangkat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(x^{p^k}-y^{p^k}) pada induksi pangkat p untuk membentuk pola lte secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(x^{p^k}-y^{p^k}) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(x^{p^k}-y^{p^k}) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(x^{p^k}-y^{p^k})) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $x=5, y=2, p=3$, valuasi naik satu per langkah: $k=0\to 1$, $k=1\to 2$, $k=2\to 3$. <strong>Latihan pembaca:</strong> Verifikasi pola yang sama untuk $x=7, y=2, p=5$ pada $k=0,1,2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada induksi pangkat p untuk membentuk pola lte; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 1: gagasan teknik kenaikan pangkat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(x^{p^k}-y^{p^k})) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>F. Peta keputusan awal: valuasi langsung versus LTE</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas peta keputusan awal: valuasi langsung versus lte dalam konteks bab 1: gagasan teknik kenaikan pangkat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep strategi pada peta keputusan awal: valuasi langsung versus lte secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup strategi dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok strategi merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (strategi) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $v_3(5^9-2^9)=3$, pemfaktoran langsung sudah panjang, sedangkan LTE langsung memberi $1+2=3$. <strong>Latihan pembaca:</strong> Tentukan apakah $v_7(11^{14}-4^{14})$ lebih cepat dihitung dengan ekspansi atau LTE, lalu hitung nilainya.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada peta keputusan awal: valuasi langsung versus lte; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 1: gagasan teknik kenaikan pangkat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (strategi) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Syarat pemakaian teknik LTE</h2></summary>

<p><strong>Catatan:</strong> Mengunci syarat mutlak sebelum menerapkan LTE untuk prima ganjil maupun prima p = 2.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai syarat pemakaian teknik lte.</p>

  <details>
  <summary><h3>A. Syarat keterbagian dasar p membagi x dikurang y</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas syarat keterbagian dasar p membagi x dikurang y dalam konteks bab 2: syarat pemakaian teknik lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep p|(x-y) pada syarat keterbagian dasar p membagi x dikurang y secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup p|(x-y) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok p|(x-y) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (p|(x-y)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $5^6-2^6$, syarat $3\mid(5-2)$ terpenuhi sehingga LTE memberi $v_3=2$; sebaliknya untuk $5^6-1$, $3\nmid 4$. <strong>Latihan pembaca:</strong> Periksa apakah LTE berlaku untuk $v_5(8^5-3^5)$ dan $v_5(8^5-2^5)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada syarat keterbagian dasar p membagi x dikurang y; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 2: syarat pemakaian teknik lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (p|(x-y)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Syarat koprima p tidak membagi x dan y</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas syarat koprima p tidak membagi x dan y dalam konteks bab 2: syarat pemakaian teknik lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep p∤x, p∤y pada syarat koprima p tidak membagi x dan y secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup p∤x, p∤y dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok p∤x, p∤y merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (p∤x, p∤y) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $x=6, y=3, p=3$, rumus naif gagal karena $v_3(6^2-3^2)=v_3(27)=3$, bukan $v_3(3)+v_3(2)=1$. <strong>Latihan pembaca:</strong> Keluarkan faktor 3 terlebih dahulu untuk menghitung $v_3(6^5-3^5)$ secara benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada syarat koprima p tidak membagi x dan y; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 2: syarat pemakaian teknik lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (p∤x, p∤y) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Kasus p ganjil versus p sama dengan 2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus p ganjil versus p sama dengan 2 dalam konteks bab 2: syarat pemakaian teknik lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep p=2 pada kasus p ganjil versus p sama dengan 2 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup p=2 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok p=2 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (p=2) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $p=2$ dan $n=12$ genap, $v_2(5^{12}-3^{12})=5=v_2(2)+v_2(8)+v_2(12)-1=1+3+2-1=5$. <strong>Latihan pembaca:</strong> Hitung $v_2(7^8-1)$ memakai rumus genap lalu bandingkan dengan $v_2(7^5-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kasus p ganjil versus p sama dengan 2; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 2: syarat pemakaian teknik lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (p=2) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk jumlah x^n ditambah y^n untuk n ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bentuk jumlah x^n ditambah y^n untuk n ganjil dalam konteks bab 2: syarat pemakaian teknik lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep n ganjil pada bentuk jumlah x^n ditambah y^n untuk n ganjil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup n ganjil dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok n ganjil merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (n ganjil) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $n=15$ ganjil dan $3\mid(5+4)$, diperoleh $v_3(5^{15}+4^{15})=3=v_3(9)+v_3(15)=2+1=3$. <strong>Latihan pembaca:</strong> Buktikan mengapa substitusi $y\mapsto -y$ gagal untuk $n$ genap pada $x^n+y^n$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada bentuk jumlah x^n ditambah y^n untuk n ganjil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 2: syarat pemakaian teknik lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (n ganjil) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa pra-LTE untuk menghindari salah pakai</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas daftar periksa pra-lte untuk menghindari salah pakai dalam konteks bab 2: syarat pemakaian teknik lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep audit syarat pada daftar periksa pra-lte untuk menghindari salah pakai secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup audit syarat dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok audit syarat merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (audit syarat) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum menghitung $v_5(8^{25}+7^{25})$, cek tiga syarat: $p=5$ ganjil, $5\mid 15$, $5\nmid 8$, $n=25$ ganjil; hasilnya $1+2=3$. <strong>Latihan pembaca:</strong> Uji kelayakan syarat LTE pada tiga ekspresi: $v_3(4^6+1)$, $v_5(10^5-5^5)$, dan $v_7(11^{14}-4^{14})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada daftar periksa pra-lte untuk menghindari salah pakai; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 2: syarat pemakaian teknik lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (audit syarat) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menerapkan LTE pada selisih kuadrat dan kasus p = 2</h2></summary>

<p><strong>Catatan:</strong> Membahas teknik khusus prima p = 2 pada selisih pangkat genap, ganjil, dan kongruensi modulo 4.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai menerapkan lte pada selisih kuadrat dan kasus p = 2.</p>

  <details>
  <summary><h3>A. Selisih kuadrat bilangan ganjil dan keterbagian 8</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas selisih kuadrat bilangan ganjil dan keterbagian 8 dalam konteks bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep 8|(x^2-y^2) pada selisih kuadrat bilangan ganjil dan keterbagian 8 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup 8|(x^2-y^2) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok 8|(x^2-y^2) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (8|(x^2-y^2)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=5, y=3$, diperoleh $x^2-y^2=16$ ($v_2=4$); untuk $x=7, y=1$, diperoleh $x^2-y^2=48$ ($v_2=4$). <strong>Latihan pembaca:</strong> Tunjukkan bahwa untuk setiap bilangan ganjil $x$, $v_2(x^2-1)\ge 3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada selisih kuadrat bilangan ganjil dan keterbagian 8; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (8|(x^2-y^2)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Rumus LTE p = 2 untuk eksponen genap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas rumus lte p = 2 untuk eksponen genap dalam konteks bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_2(x^n-y^n) pada rumus lte p = 2 untuk eksponen genap secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_2(x^n-y^n) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_2(x^n-y^n) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_2(x^n-y^n)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $x=7, y=1, n=8$, didapat $v_2(7^8-1)=v_2(6)+v_2(8)+v_2(8)-1=1+3+3-1=6$. <strong>Latihan pembaca:</strong> Hitung $v_2(5^4-3^4)$ dan $v_2(11^6-5^6)$ dengan rumus LTE genap.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada rumus lte p = 2 untuk eksponen genap; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_2(x^n-y^n)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Kasus p = 2 bila x kongruen y modulo 4</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus p = 2 bila x kongruen y modulo 4 dalam konteks bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep 4|(x-y) pada kasus p = 2 bila x kongruen y modulo 4 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup 4|(x-y) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok 4|(x-y) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (4|(x-y)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=9, y=5$ ($9\equiv 5\pmod 4$) dan $n=6$, $v_2(9^6-5^6)=v_2(4)+v_2(6)=2+1=3$. <strong>Latihan pembaca:</strong> Hitung $v_2(13^{12}-5^{12})$ memakai penyederhanaan $4\mid(x-y)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kasus p = 2 bila x kongruen y modulo 4; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (4|(x-y)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Kasus p = 2 untuk eksponen n ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus p = 2 untuk eksponen n ganjil dalam konteks bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep n ganjil pada kasus p = 2 untuk eksponen n ganjil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup n ganjil dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok n ganjil merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (n ganjil) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=7$ ganjil, faktor kuadratik hilang: $v_2(5^7-1)=v_2(4)=2$ dan $v_2(5^7+3^7)=v_2(8)=3$. <strong>Latihan pembaca:</strong> Tentukan $v_2(9^9-1)$ dan $v_2(7^5+5^5)$ tanpa ekspansi penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kasus p = 2 untuk eksponen n ganjil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (n ganjil) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Tabel evaluasi v_2(3^n - 1) dan implikasi paritas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas tabel evaluasi v_2(3^n - 1) dan implikasi paritas dalam konteks bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep pola 3^n-1 pada tabel evaluasi v_2(3^n - 1) dan implikasi paritas secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup pola 3^n-1 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok pola 3^n-1 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (pola 3^n-1) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=1..8$, nilai $v_2(3^n-1)$ berturut-turut ialah $1, 3, 1, 4, 1, 3, 1, 5$; melonjak saat $n$ genap. <strong>Latihan pembaca:</strong> Tentukan semua $n$ bulat positif sehingga $2^6\mid(3^n-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada tabel evaluasi v_2(3^n - 1) dan implikasi paritas; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 3: menerapkan lte pada selisih kuadrat dan kasus p = 2 serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (pola 3^n-1) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Menerapkan LTE pada selisih pangkat tinggi</h2></summary>

<p><strong>Catatan:</strong> Menggunakan LTE prima ganjil pada berbagai bentuk pangkat tinggi, faktorisasi bertahap, dan persamaan eksponensial.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai menerapkan lte pada selisih pangkat tinggi.</p>

  <details>
  <summary><h3>A. Valuasi selisih pangkat prima ganjil p = 3</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas valuasi selisih pangkat prima ganjil p = 3 dalam konteks bab 4: menerapkan lte pada selisih pangkat tinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep p=3 pada valuasi selisih pangkat prima ganjil p = 3 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup p=3 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok p=3 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (p=3) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung $v_3(5^9-2^9)=v_3(3)+v_3(9)=1+2=3$. <strong>Latihan pembaca:</strong> Tentukan $v_3(7^{18}-1)$ dengan memecah terlebih dahulu $(7^2)^9-1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada valuasi selisih pangkat prima ganjil p = 3; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 4: menerapkan lte pada selisih pangkat tinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (p=3) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Valuasi selisih pangkat prima ganjil p = 5 dan p = 7</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas valuasi selisih pangkat prima ganjil p = 5 dan p = 7 dalam konteks bab 4: menerapkan lte pada selisih pangkat tinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep p=5,7 pada valuasi selisih pangkat prima ganjil p = 5 dan p = 7 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup p=5,7 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok p=5,7 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (p=5,7) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $p=5$: $v_5(7^{25}-2^{25})=1+2=3$; untuk $p=7$: $v_7(11^{14}-4^{14})=1+1=2$. <strong>Latihan pembaca:</strong> Hitung $v_5(11^{10}-1)$ dan $v_7(15^{21}-8^{21})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada valuasi selisih pangkat prima ganjil p = 5 dan p = 7; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 4: menerapkan lte pada selisih pangkat tinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (p=5,7) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah basis melalui pangkat k supaya p membagi selisih</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mengubah basis melalui pangkat k supaya p membagi selisih dalam konteks bab 4: menerapkan lte pada selisih pangkat tinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep a^n-1 pada mengubah basis melalui pangkat k supaya p membagi selisih secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup a^n-1 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok a^n-1 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (a^n-1) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $v_5(2^n-1)$: $2^4\equiv 1\pmod 5$, sehingga untuk $n=20=4\cdot 5$, $v_5(2^{20}-1)=v_5(16-1)+v_5(5)=1+1=2$. <strong>Latihan pembaca:</strong> Hitung $v_7(3^{18}-1)$ dengan memanfaatkan $3^6\equiv 1\pmod 7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada mengubah basis melalui pangkat k supaya p membagi selisih; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 4: menerapkan lte pada selisih pangkat tinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (a^n-1) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Memisahkan bagian eksponen yang koprima dengan p</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas memisahkan bagian eksponen yang koprima dengan p dalam konteks bab 4: menerapkan lte pada selisih pangkat tinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep n=p^k m pada memisahkan bagian eksponen yang koprima dengan p secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup n=p^k m dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok n=p^k m merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (n=p^k m) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $v_3(5^{15}-2^{15})$, karena $15=3\cdot 5$ dan $v_3(5)=0$, maka $v_3(5^{15}-2^{15})=1+1=2$. <strong>Latihan pembaca:</strong> Buktikan bahwa $v_5(6^{35}-1)=v_5(6^5-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada memisahkan bagian eksponen yang koprima dengan p; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 4: menerapkan lte pada selisih pangkat tinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (n=p^k m) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Jumlah pangkat ganjil dengan prima ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas jumlah pangkat ganjil dengan prima ganjil dalam konteks bab 4: menerapkan lte pada selisih pangkat tinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep x^n+y^n pada jumlah pangkat ganjil dengan prima ganjil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup x^n+y^n dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok x^n+y^n merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (x^n+y^n) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=9$ ganjil, $v_3(2^9+1)=v_3(3)+v_3(9)=1+2=3$. <strong>Latihan pembaca:</strong> Hitung $v_5(8^{25}+7^{25})$ dan periksa nilai $v_3(2^{27}+1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada jumlah pangkat ganjil dengan prima ganjil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 4: menerapkan lte pada selisih pangkat tinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (x^n+y^n) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>F. Latihan campuran eliminasi basis dan pemecahan faktorial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan campuran eliminasi basis dan pemecahan faktorial dalam konteks bab 4: menerapkan lte pada selisih pangkat tinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep kombinasi pada latihan campuran eliminasi basis dan pemecahan faktorial secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup kombinasi dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok kombinasi merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (kombinasi) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan $v_3(2^n+1)$ untuk $n=1,3,5,7,9$: hasilnya $1, 2, 1, 1, 3$ — meningkat saat $3\mid n$. <strong>Latihan pembaca:</strong> Tentukan bilangan bulat positif terkecil $n$ ganjil sehingga $3^4\mid(2^n+1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan campuran eliminasi basis dan pemecahan faktorial; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 4: menerapkan lte pada selisih pangkat tinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (kombinasi) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik ordo multiplikatif bilangan</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan ordo multiplikatif ord_m(a) serta teorema keterbagian eksponen dasarnya.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai teknik ordo multiplikatif bilangan.</p>

  <details>
  <summary><h3>A. Definisi ordo multiplikatif dan eksistensinya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas definisi ordo multiplikatif dan eksistensinya dalam konteks bab 5: teknik ordo multiplikatif bilangan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep ord_m(a) pada definisi ordo multiplikatif dan eksistensinya secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup ord_m(a) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok ord_m(a) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (ord_m(a)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $\gcd(2,7)=1$, $2^1\equiv 2$, $2^2\equiv 4$, $2^3\equiv 1\pmod 7$, sehingga $\operatorname{ord}_7(2)=3$. <strong>Latihan pembaca:</strong> Hitung $\operatorname{ord}_{11}(2)$ dan $\operatorname{ord}_{13}(2)$ secara berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada definisi ordo multiplikatif dan eksistensinya; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 5: teknik ordo multiplikatif bilangan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (ord_m(a)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Sifat dasar ordo membagi setiap eksponen kongruen satu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas sifat dasar ordo membagi setiap eksponen kongruen satu dalam konteks bab 5: teknik ordo multiplikatif bilangan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep ord|n pada sifat dasar ordo membagi setiap eksponen kongruen satu secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup ord|n dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok ord|n merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (ord|n) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $\operatorname{ord}_{13}(2)=12$, maka $13\mid(2^n-1)$ jika dan hanya jika $12\mid n$. <strong>Latihan pembaca:</strong> Tentukan semua $n\le 50$ sehingga $31\mid(2^n-1)$ (gunakan $\operatorname{ord}_{31}(2)=5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada sifat dasar ordo membagi setiap eksponen kongruen satu; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 5: teknik ordo multiplikatif bilangan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (ord|n) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan ordo dengan teorema Euler dan Fermat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hubungan ordo dengan teorema euler dan fermat dalam konteks bab 5: teknik ordo multiplikatif bilangan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep ord|phi(m) pada hubungan ordo dengan teorema euler dan fermat secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup ord|phi(m) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok ord|phi(m) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (ord|phi(m)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nilai $\operatorname{ord}_{17}(3)=16=\varphi(17)$ sehingga 3 merupakan akar primitif modulo 17. <strong>Latihan pembaca:</strong> Periksa pembagi $\varphi(19)=18$ untuk menentukan $\operatorname{ord}_{19}(2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada hubungan ordo dengan teorema euler dan fermat; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 5: teknik ordo multiplikatif bilangan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (ord|phi(m)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Ordo dari pangkat a^k dan invers a^{-1}</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ordo dari pangkat a^k dan invers a^{-1} dalam konteks bab 5: teknik ordo multiplikatif bilangan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep ord(a^k) pada ordo dari pangkat a^k dan invers a^{-1} secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup ord(a^k) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok ord(a^k) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (ord(a^k)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\operatorname{ord}_{13}(2)=12$, maka $\operatorname{ord}_{13}(2^4)=12/\gcd(12,4)=3$ (yakni $16\equiv 3$). <strong>Latihan pembaca:</strong> Hitung $\operatorname{ord}_{19}(4)$ dan $\operatorname{ord}_{19}(2^{-1})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada ordo dari pangkat a^k dan invers a^{-1}; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 5: teknik ordo multiplikatif bilangan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (ord(a^k)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Ordo terhadap modulus komposit dengan KPK</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ordo terhadap modulus komposit dengan kpk dalam konteks bab 5: teknik ordo multiplikatif bilangan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep lcm(ord) pada ordo terhadap modulus komposit dengan kpk secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup lcm(ord) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok lcm(ord) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (lcm(ord)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $m=21=3\times 7$, $\operatorname{ord}_3(2)=2$ dan $\operatorname{ord}_7(2)=3$, sehingga $\operatorname{ord}_{21}(2)=\operatorname{kpk}(2,3)=6$. <strong>Latihan pembaca:</strong> Hitung $\operatorname{ord}_{35}(2)$ dari faktorisasi $35=5\times 7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada ordo terhadap modulus komposit dengan kpk; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 5: teknik ordo multiplikatif bilangan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (lcm(ord)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Memakai ordo untuk membatasi kemungkinan</h2></summary>

<p><strong>Catatan:</strong> Memanfaatkan kendala ordo dan pembagi prima dari a^n - 1 untuk menyaring kandidat bilangan.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai memakai ordo untuk membatasi kemungkinan.</p>

  <details>
  <summary><h3>A. Pembagi prima dari bilangan Mersenne 2^p - 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembagi prima dari bilangan mersenne 2^p - 1 dalam konteks bab 6: memakai ordo untuk membatasi kemungkinan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep q=2kp+1 pada pembagi prima dari bilangan mersenne 2^p - 1 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup q=2kp+1 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok q=2kp+1 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (q=2kp+1) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $p=11$, $2^{11}-1=2047=23\times 89$; benar bahwa $\operatorname{ord}_{23}(2)=11=11$ dan $23=2(11)+1$. <strong>Latihan pembaca:</strong> Uji kandidat pembagi prima $q$ berbentuk $2k(7)+1$ untuk memeriksa keprimaan $2^7-1=127$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada pembagi prima dari bilangan mersenne 2^p - 1; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 6: memakai ordo untuk membatasi kemungkinan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (q=2kp+1) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Pembagi prima dari a^n + 1 lewat ordo genap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pembagi prima dari a^n + 1 lewat ordo genap dalam konteks bab 6: memakai ordo untuk membatasi kemungkinan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep ord=2n pada pembagi prima dari a^n + 1 lewat ordo genap secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup ord=2n dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok ord=2n merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (ord=2n) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $p\mid(2^4+1)=17$, maka $\operatorname{ord}_{17}(2)=8$, sehingga $8\mid(17-1)=16$. <strong>Latihan pembaca:</strong> Buktikan setiap pembagi prima ganjil dari $a^{2^k}+1$ kongruen $1\pmod{2^{k+1}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada pembagi prima dari a^n + 1 lewat ordo genap; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 6: memakai ordo untuk membatasi kemungkinan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (ord=2n) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Bukti ketakterhinggaan prima kongruen 1 mod n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bukti ketakterhinggaan prima kongruen 1 mod n dalam konteks bab 6: memakai ordo untuk membatasi kemungkinan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep p≡1(mod n) pada bukti ketakterhinggaan prima kongruen 1 mod n secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup p≡1(mod n) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok p≡1(mod n) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (p≡1(mod n)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mempertimbangkan pembagi prima dari $2^{11}-1$ atau polinomial siklotomik $\Phi_n(x)$, selalu lahir prima baru $\equiv 1\pmod n$. <strong>Latihan pembaca:</strong> Tentukan dua prima berbeda yang membagi $3^5-1=242$ dan cek sisanya modulo 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada bukti ketakterhinggaan prima kongruen 1 mod n; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 6: memakai ordo untuk membatasi kemungkinan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (p≡1(mod n)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Membatasi n pada keterbagian n membagi a^n - 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas membatasi n pada keterbagian n membagi a^n - 1 dalam konteks bab 6: memakai ordo untuk membatasi kemungkinan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep prima terkecil pada membatasi n pada keterbagian n membagi a^n - 1 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup prima terkecil dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok prima terkecil merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (prima terkecil) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n>1$ dengan $n\mid(2^n-1)$, misalkan $p$ prima terkecil pembagi $n$; maka $\operatorname{ord}_p(2)\mid\gcd(n,p-1)=1$, kontradiksi. <strong>Latihan pembaca:</strong> Tunjukkan tidak ada $n>1$ ganjil sehingga $n\mid(3^n-1)$ bila $p=2$ tidak terlibat.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada membatasi n pada keterbagian n membagi a^n - 1; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 6: memakai ordo untuk membatasi kemungkinan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (prima terkecil) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Kombinasi ordo dengan faktorisasi siklotomik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kombinasi ordo dengan faktorisasi siklotomik dalam konteks bab 6: memakai ordo untuk membatasi kemungkinan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep gcd(a^m-1,a^n-1) pada kombinasi ordo dengan faktorisasi siklotomik secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup gcd(a^m-1,a^n-1) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok gcd(a^m-1,a^n-1) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (gcd(a^m-1,a^n-1)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Identitas $\gcd(2^{12}-1,2^{18}-1)=2^{\gcd(12,18)}-1=2^6-1=63$ sangat memangkas pencarian faktor bersama. <strong>Latihan pembaca:</strong> Hitung $\gcd(3^{15}-1,3^{21}-1)$ tanpa menghitung nilai penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kombinasi ordo dengan faktorisasi siklotomik; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 6: memakai ordo untuk membatasi kemungkinan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (gcd(a^m-1,a^n-1)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Teknik eksponen menurun dan batas pertumbuhan</h2></summary>

<p><strong>Catatan:</strong> Menggabungkan penurunan tak hingga (infinite descent) dengan valuasi p-adik dan ketidaksamaan pertumbuhan.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai teknik eksponen menurun dan batas pertumbuhan.</p>

  <details>
  <summary><h3>A. Gagasan penurunan valuasi pada persamaan pangkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas gagasan penurunan valuasi pada persamaan pangkat dalam konteks bab 7: teknik eksponen menurun dan batas pertumbuhan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p turun pada gagasan penurunan valuasi pada persamaan pangkat secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p turun dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p turun merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p turun) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $x^2+y^2=3z^2$ di bilangan bulat, pengujian mod 3 memaksa $3\mid x, 3\mid y$, lalu $3\mid z$, sehingga solusi tak nol mustahil. <strong>Latihan pembaca:</strong> Terapkan argumen serupa untuk $x^2+y^2=7z^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada gagasan penurunan valuasi pada persamaan pangkat; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 7: teknik eksponen menurun dan batas pertumbuhan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p turun) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan eksponen menggunakan LTE pada a^n - b^n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penurunan eksponen menggunakan lte pada a^n - b^n dalam konteks bab 7: teknik eksponen menurun dan batas pertumbuhan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(n) pada penurunan eksponen menggunakan lte pada a^n - b^n secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(n) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(n) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(n)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $p$ ganjil dan $p^n\mid(a^n-b^n)$ dengan $p\mid(a-b)$, maka $v_p(a-b)+v_p(n)\ge n$, yang mustahil untuk $n$ besar. <strong>Latihan pembaca:</strong> Tentukan batas atas $n$ sehingga $3^n\mid(4^n-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada penurunan eksponen menggunakan lte pada a^n - b^n; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 7: teknik eksponen menurun dan batas pertumbuhan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(n)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Ketidaksamaan pertumbuhan linier versus eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ketidaksamaan pertumbuhan linier versus eksponensial dalam konteks bab 7: teknik eksponen menurun dan batas pertumbuhan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(n) < n pada ketidaksamaan pertumbuhan linier versus eksponensial secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(n) < n dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(n) < n merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(n) < n) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $v_p(n)\le \log_p(n)$, pertumbuhan $v_p(a^n-1)$ jauh lebih lambat dari $n$ ketika $a$ tetap. <strong>Latihan pembaca:</strong> Verifikasi bahwa $3^{v_3(n)}\le n$ selalu berlaku untuk setiap $n\ge 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada ketidaksamaan pertumbuhan linier versus eksponensial; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 7: teknik eksponen menurun dan batas pertumbuhan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(n) < n) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Membatasi solusi persamaan p^x + 1 = y^z</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas membatasi solusi persamaan p^x + 1 = y^z dalam konteks bab 7: teknik eksponen menurun dan batas pertumbuhan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep batas x pada membatasi solusi persamaan p^x + 1 = y^z secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup batas x dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok batas x merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (batas x) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan LTE pada $v_2(3^x+1)$, bila $x$ ganjil maka $v_2(3^x+1)=2$ sehingga $3^x+1=y^2$ mustahil untuk $x>1$. <strong>Latihan pembaca:</strong> Analisis $2^x+1=y^2$ dengan memfaktorkan $2^x=(y-1)(y+1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada membatasi solusi persamaan p^x + 1 = y^z; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 7: teknik eksponen menurun dan batas pertumbuhan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (batas x) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Membatasi pangkat prima pembagi faktorial (Legendre)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas membatasi pangkat prima pembagi faktorial (legendre) dalam konteks bab 7: teknik eksponen menurun dan batas pertumbuhan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(n!) pada membatasi pangkat prima pembagi faktorial (legendre) secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(n!) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(n!) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(n!)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rumus Legendre memberi $v_2(20!)=18$, $v_5(100!)=24$, dan $v_3(27!)=13$. <strong>Latihan pembaca:</strong> Hitung $v_2(32!)$ dan bandingkan dengan $32-s_2(32)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada membatasi pangkat prima pembagi faktorial (legendre); dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 7: teknik eksponen menurun dan batas pertumbuhan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(n!)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>F. Pertidaksamaan v_p(n!) terhadap n/(p-1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pertidaksamaan v_p(n!) terhadap n/(p-1) dalam konteks bab 7: teknik eksponen menurun dan batas pertumbuhan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep s_p(n) pada pertidaksamaan v_p(n!) terhadap n/(p-1) secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup s_p(n) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok s_p(n) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (s_p(n)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan $v_p(n!)=\frac{n-s_p(n)}{p-1}$, diperoleh $v_p(n!)<\frac{n}{p-1}$ selalu ketat untuk $n\ge 1$. <strong>Latihan pembaca:</strong> Gunakan identitas tersebut untuk membuktikan $v_2(n!)=n-1$ jika dan hanya jika $n$ pangkat dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada pertidaksamaan v_p(n!) terhadap n/(p-1); dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 7: teknik eksponen menurun dan batas pertumbuhan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (s_p(n)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Memilih teknik yang tepat</h2></summary>

<p><strong>Catatan:</strong> Menyusun matriks pemilihan cepat antara kongruensi, ordo, LTE, Legendre, dan penurunan.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai memilih teknik yang tepat.</p>

  <details>
  <summary><h3>A. Kapan cukup memakai kongruensi modulo kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kapan cukup memakai kongruensi modulo kecil dalam konteks bab 8: memilih teknik yang tepat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep mod 3,4,8 pada kapan cukup memakai kongruensi modulo kecil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup mod 3,4,8 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok mod 3,4,8 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (mod 3,4,8) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan $x^2+y^2=4z+3$ langsung gugur modulo 4 tanpa perlu LTE atau ordo. <strong>Latihan pembaca:</strong> Tentukan modulus terkecil untuk menggugurkan $x^3+y^3=9z+4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kapan cukup memakai kongruensi modulo kecil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 8: memilih teknik yang tepat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (mod 3,4,8) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Kapan berpindah ke ordo multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kapan berpindah ke ordo multiplikatif dalam konteks bab 8: memilih teknik yang tepat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep a^n≡1(mod p) pada kapan berpindah ke ordo multiplikatif secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup a^n≡1(mod p) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok a^n≡1(mod p) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (a^n≡1(mod p)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila soal berbentuk $p\mid(2^n-1)$, ordo langsung menyempitkan $n$ menjadi kelipatan $\operatorname{ord}_p(2)$. <strong>Latihan pembaca:</strong> Saring $n$ pada $13\mid(2^n+1)$ memakai ordo modulo 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kapan berpindah ke ordo multiplikatif; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 8: memilih teknik yang tepat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (a^n≡1(mod p)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Kapan LTE menjadi senjata utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kapan lte menjadi senjata utama dalam konteks bab 8: memilih teknik yang tepat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep p^k|(x^n±y^n) pada kapan lte menjadi senjata utama secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup p^k|(x^n±y^n) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok p^k|(x^n±y^n) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (p^k|(x^n±y^n)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setiap kali eksponen tinggi $p^k$ membagi selisih atau jumlah pangkat, LTE mereduksi pangkat eksponen menjadi $v_p(n)$. <strong>Latihan pembaca:</strong> Uji apakah soal $5^k\mid(6^{50}-1)$ cocok diselesaikan langsung dengan LTE.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kapan lte menjadi senjata utama; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 8: memilih teknik yang tepat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (p^k|(x^n±y^n)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Kapan rumus Legendre mendominasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kapan rumus legendre mendominasi dalam konteks bab 8: memilih teknik yang tepat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep n! dan C(n,k) pada kapan rumus legendre mendominasi secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup n! dan C(n,k) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok n! dan C(n,k) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (n! dan C(n,k)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal nol di ujung $100!$ cukup memakai $v_5(100!)=24$ daripada menghitung hasil kali. <strong>Latihan pembaca:</strong> Hitung banyaknya nol di akhir $50!$ menggunakan $v_5(50!)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kapan rumus legendre mendominasi; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 8: memilih teknik yang tepat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (n! dan C(n,k)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Alur penyaringan 4 langkah pada soal olimpiade baru</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas alur penyaringan 4 langkah pada soal olimpiade baru dalam konteks bab 8: memilih teknik yang tepat dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep checklist pada alur penyaringan 4 langkah pada soal olimpiade baru secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup checklist dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok checklist merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (checklist) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Urutan aman: (1) uji kasus kecil &amp; paritas, (2) faktorisasi &amp; GCD, (3) ordo/prima terkecil, (4) LTE atau penurunan. <strong>Latihan pembaca:</strong> Terapkan 4 langkah tersebut untuk menyusun strategi awal soal $2^n+3^n=z^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada alur penyaringan 4 langkah pada soal olimpiade baru; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 8: memilih teknik yang tepat serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (checklist) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Soal pangkat dengan sisa tetap</h2></summary>

<p><strong>Catatan:</strong> Menangani persamaan eksponensial dan kongruensi pangkat yang mempertahankan sisa tetap modulo p^k.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai soal pangkat dengan sisa tetap.</p>

  <details>
  <summary><h3>A. Memecah p^k membagi a^n - 1 lewat ordo dan LTE</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas memecah p^k membagi a^n - 1 lewat ordo dan lte dalam konteks bab 9: soal pangkat dengan sisa tetap dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep ord lalu LTE pada memecah p^k membagi a^n - 1 lewat ordo dan lte secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup ord lalu LTE dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok ord lalu LTE merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (ord lalu LTE) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari $n$ sehingga $5^2\mid(2^n-1)$, pertama $5\mid(2^n-1)\implies 4\mid n$; tulis $n=4m$, lalu LTE memberi $v_5(2^{4m}-1)=1+v_5(m)$, sehingga $20\mid n$. <strong>Latihan pembaca:</strong> Tentukan syarat $n$ sehingga $3^3\mid(2^n-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada memecah p^k membagi a^n - 1 lewat ordo dan lte; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 9: soal pangkat dengan sisa tetap serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (ord lalu LTE) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Solusi bilangan bulat a^n ≡ b (mod p^k)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas solusi bilangan bulat a^n ≡ b (mod p^k) dalam konteks bab 9: soal pangkat dengan sisa tetap dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep lifting akar pada solusi bilangan bulat a^n ≡ b (mod p^k) secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup lifting akar dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok lifting akar merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (lifting akar) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $2^n\equiv 1\pmod 7$ ($3\mid n$), periksa sisa $2^{3m}\equiv 8^m\pmod{49}$ untuk menentukan kelipatan $m$. <strong>Latihan pembaca:</strong> Hitung $\operatorname{ord}_{49}(2)$ menggunakan $\operatorname{ord}_7(2)=3$ dan LTE.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada solusi bilangan bulat a^n ≡ b (mod p^k); dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 9: soal pangkat dengan sisa tetap serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (lifting akar) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan periode digit akhir dari a^n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menentukan periode digit akhir dari a^n dalam konteks bab 9: soal pangkat dengan sisa tetap dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep mod 10^k pada menentukan periode digit akhir dari a^n secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup mod 10^k dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok mod 10^k merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (mod 10^k) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua digit terakhir $7^n$ berulang setiap 4 langkah karena $7^4=2401\equiv 1\pmod{100}$. <strong>Latihan pembaca:</strong> Hitung dua digit terakhir $3^{2026}$ memakai $\operatorname{ord}_{25}(3)=20$ dan mod 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menentukan periode digit akhir dari a^n; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 9: soal pangkat dengan sisa tetap serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (mod 10^k) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Persamaan eksponensial dengan sisa tetap modulo 8 dan 16</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas persamaan eksponensial dengan sisa tetap modulo 8 dan 16 dalam konteks bab 9: soal pangkat dengan sisa tetap dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep mod 2^k pada persamaan eksponensial dengan sisa tetap modulo 8 dan 16 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup mod 2^k dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok mod 2^k merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (mod 2^k) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $3^x+4^y=z^2$, uji mod 3 dan mod 4 cepat memisahkan paritas $x$ dan $y$. <strong>Latihan pembaca:</strong> Selesaikan $2^x+5^y=z^2$ untuk bilangan bulat tak negatif $x,y,z$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada persamaan eksponensial dengan sisa tetap modulo 8 dan 16; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 9: soal pangkat dengan sisa tetap serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (mod 2^k) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keperiodikan v_p(a^n - 1) secara analitik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas memeriksa keperiodikan v_p(a^n - 1) secara analitik dalam konteks bab 9: soal pangkat dengan sisa tetap dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep lonjakan p-adik pada memeriksa keperiodikan v_p(a^n - 1) secara analitik secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup lonjakan p-adik dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok lonjakan p-adik merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (lonjakan p-adik) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nilai $v_5(2^n-1)$ tetap 1 untuk setiap $n=4m$ dengan $5\nmid m$, lalu melompat ke $1+v_5(m)$ begitu $5\mid m$. <strong>Latihan pembaca:</strong> Buat tabel $v_3(4^n-1)$ untuk $n=1,2,3,6,9,12$ dan jelaskan polanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada memeriksa keperiodikan v_p(a^n - 1) secara analitik; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 9: soal pangkat dengan sisa tetap serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (lonjakan p-adik) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Menyusun pembuktian olimpiade yang rapi</h2></summary>

<p><strong>Catatan:</strong> Melatih struktur penulisan bukti lengkap agar bebas celah kasus khusus dan kesalahan logika.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai menyusun pembuktian olimpiade yang rapi.</p>

  <details>
  <summary><h3>A. Menuliskan verifikasi syarat lemma secara eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menuliskan verifikasi syarat lemma secara eksplisit dalam konteks bab 10: menyusun pembuktian olimpiade yang rapi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep pra-bukti pada menuliskan verifikasi syarat lemma secara eksplisit secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup pra-bukti dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok pra-bukti merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (pra-bukti) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setiap pemakaian LTE wajib mencantumkan kalimat: prima $p$ ganjil, $p\mid(x-y)$, serta $p\nmid x$ dan $p\nmid y$. <strong>Latihan pembaca:</strong> Lengkapi paragraf bukti untuk $v_5(7^{25}-2^{25})=3$ dengan seluruh syaratnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menuliskan verifikasi syarat lemma secara eksplisit; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 10: menyusun pembuktian olimpiade yang rapi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (pra-bukti) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Memisahkan kasus kecil n = 1, 2 dan prima p = 2</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas memisahkan kasus kecil n = 1, 2 dan prima p = 2 dalam konteks bab 10: menyusun pembuktian olimpiade yang rapi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep uji tepi pada memisahkan kasus kecil n = 1, 2 dan prima p = 2 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup uji tepi dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok uji tepi merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (uji tepi) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak klaim keterbagian gagal hanya pada $p=2$ atau $n=1$; pisahkan sejak awal agar bukti tidak bolong. <strong>Latihan pembaca:</strong> Tulis pemisahan kasus untuk klaim $v_2(x^n-y^n)$ saat $x,y$ ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada memisahkan kasus kecil n = 1, 2 dan prima p = 2; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 10: menyusun pembuktian olimpiade yang rapi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (uji tepi) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan kontradiksi prima terkecil secara bersih</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menggunakan kontradiksi prima terkecil secara bersih dalam konteks bab 10: menyusun pembuktian olimpiade yang rapi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep min p pada menggunakan kontradiksi prima terkecil secara bersih secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup min p dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok min p merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (min p) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengandaikan solusi minimum, nyatakan secara tepat himpunan terurut baik yang dipilih (misalnya $n$ positif terkecil). <strong>Latihan pembaca:</strong> Susun kerangka kontradiksi prima terkecil untuk membuktikan tidak ada $n>1$ dengan $n\mid(2^n-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menggunakan kontradiksi prima terkecil secara bersih; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 10: menyusun pembuktian olimpiade yang rapi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (min p) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari langkah tersembunyi pada aljabar valuasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghindari langkah tersembunyi pada aljabar valuasi dalam konteks bab 10: menyusun pembuktian olimpiade yang rapi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep rinci v_p pada menghindari langkah tersembunyi pada aljabar valuasi secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup rinci v_p dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok rinci v_p merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (rinci v_p) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jangan melompat dari $a\mid b$ ke $v_p(a)=v_p(b)$; tulis secara jujur $v_p(a)\le v_p(b)$. <strong>Latihan pembaca:</strong> Perbaiki langkah keliru: dari $2^k\mid(3^n-1)$ tidak boleh langsung ditulis $v_2(3^n-1)=k$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menghindari langkah tersembunyi pada aljabar valuasi; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 10: menyusun pembuktian olimpiade yang rapi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (rinci v_p) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Merangkum klaim pendukung sebagai lemma internal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas merangkum klaim pendukung sebagai lemma internal dalam konteks bab 10: menyusun pembuktian olimpiade yang rapi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep modularitas pada merangkum klaim pendukung sebagai lemma internal secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup modularitas dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok modularitas merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (modularitas) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pisahkan bukti $\operatorname{ord}_p(2)\mid d$ sebagai Lemma 1 sebelum memakainya dalam penurunan utama. <strong>Latihan pembaca:</strong> Rancang dua lemma singkat untuk membuktikan $v_3(2^{2^k}+1)=1$ bagi semua $k\ge 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada merangkum klaim pendukung sebagai lemma internal; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 10: menyusun pembuktian olimpiade yang rapi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (modularitas) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>F. Rubrik swa-audit sebelum mengumpulkan solusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas rubrik swa-audit sebelum mengumpulkan solusi dalam konteks bab 10: menyusun pembuktian olimpiade yang rapi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep audit bukti pada rubrik swa-audit sebelum mengumpulkan solusi secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup audit bukti dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok audit bukti merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (audit bukti) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa empat butir: syarat lemma, kasus $p=2$, tanda $\le$ vs $=$, dan verifikasi numerik kasus kecil. <strong>Latihan pembaca:</strong> Audit sebuah bukti singkat tentang $v_2(3^n-1)$ untuk mencari kemungkinan celah.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada rubrik swa-audit sebelum mengumpulkan solusi; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 10: menyusun pembuktian olimpiade yang rapi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (audit bukti) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel syarat dan perbandingan teknik</h2></summary>

<p><strong>Catatan:</strong> Menyediakan ringkasan komparatif syarat, rumus, dan jebakan antara LTE, ordo, dan Legendre.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai tabel syarat dan perbandingan teknik.</p>

  <details>
  <summary><h3>A. Ringkasan seluruh varian LTE dalam satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ringkasan seluruh varian lte dalam satu tabel dalam konteks bab 11: tabel syarat dan perbandingan teknik dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep matriks LTE pada ringkasan seluruh varian lte dalam satu tabel secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup matriks LTE dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok matriks LTE merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (matriks LTE) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan empat kasus: (1) $p$ ganjil selisih, (2) $p$ ganjil jumlah $n$ ganjil, (3) $p=2$ $n$ genap, (4) $p=2$ $n$ ganjil. <strong>Latihan pembaca:</strong> Gunakan matriks untuk mencocokkan $v_2(5^8-3^8)=4$ dan $v_2(5^7-3^7)=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada ringkasan seluruh varian lte dalam satu tabel; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 11: tabel syarat dan perbandingan teknik serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (matriks LTE) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan Fermat, Euler, dan ordo multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perbandingan fermat, euler, dan ordo multiplikatif dalam konteks bab 11: tabel syarat dan perbandingan teknik dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep tiga teorema pada perbandingan fermat, euler, dan ordo multiplikatif secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup tiga teorema dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok tiga teorema merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (tiga teorema) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fermat memberi eksponen $p-1$, Euler memberi $\varphi(m)$, sedangkan ordo memberi eksponen positif terkecil yang membagi keduanya. <strong>Latihan pembaca:</strong> Bandingkan hasil ketiga teorema untuk $a=2, m=31$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada perbandingan fermat, euler, dan ordo multiplikatif; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 11: tabel syarat dan perbandingan teknik serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (tiga teorema) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Matriks kaitan faktorisasi dengan valuasi p-adik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas matriks kaitan faktorisasi dengan valuasi p-adik dalam konteks bab 11: tabel syarat dan perbandingan teknik dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep faktorisasi pada matriks kaitan faktorisasi dengan valuasi p-adik secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup faktorisasi dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok faktorisasi merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (faktorisasi) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tampilkan kapan faktorisasi selisih kuadrat, Sophie Germain, atau siklotomik harus mendahului LTE. <strong>Latihan pembaca:</strong> Tentukan teknik pembuka terbaik untuk $4^{10}+1$ (identitas Sophie Germain).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada matriks kaitan faktorisasi dengan valuasi p-adik; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 11: tabel syarat dan perbandingan teknik serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (faktorisasi) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Peta tanda keterbagian pangkat dua hingga pangkat tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas peta tanda keterbagian pangkat dua hingga pangkat tinggi dalam konteks bab 11: tabel syarat dan perbandingan teknik dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep 2^k, p^k pada peta tanda keterbagian pangkat dua hingga pangkat tinggi secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup 2^k, p^k dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok 2^k, p^k merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (2^k, p^k) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan batas $v_2(n!)=n-s_2(n)$ terhadap $v_2(a^n-1)$ untuk melihat mana yang mendominasi saat $n$ besar. <strong>Latihan pembaca:</strong> Tentukan apakah $v_2(16!)=15$ lebih besar dari $v_2(3^{16}-1)=6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada peta tanda keterbagian pangkat dua hingga pangkat tinggi; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 11: tabel syarat dan perbandingan teknik serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (2^k, p^k) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Panduan cepat memilih rumus pada tekanan waktu ujian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas panduan cepat memilih rumus pada tekanan waktu ujian dalam konteks bab 11: tabel syarat dan perbandingan teknik dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep heuristik pada panduan cepat memilih rumus pada tekanan waktu ujian secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup heuristik dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok heuristik merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (heuristik) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 2 menit pertama, kenali apakah prima pembagi tetap (LTE), berubah (ordo), atau ada faktorial (Legendre). <strong>Latihan pembaca:</strong> Klasifikasikan tiga soal pendek ke dalam LTE, ordo, atau Legendre.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada panduan cepat memilih rumus pada tekanan waktu ujian; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 11: tabel syarat dan perbandingan teknik serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (heuristik) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum teknik olimpiade</h2></summary>

<p><strong>Catatan:</strong> Mengulas kekeliruan paling sering peserta saat menerapkan LTE, ordo, dan manipulasi pangkat.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai kesalahan umum teknik olimpiade.</p>

  <details>
  <summary><h3>A. Memakai LTE saat p membagi x atau y</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas memakai lte saat p membagi x atau y dalam konteks bab 12: kesalahan umum teknik olimpiade dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep jebakan koprima pada memakai lte saat p membagi x atau y secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup jebakan koprima dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok jebakan koprima merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (jebakan koprima) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Klaim keliru: $v_3(9^5-6^5)=v_3(3)+v_3(5)=1$. Benar: keluarkan $3^5$, jadi $v_3=5+v_3(3^5-2^5)=5+0=5$. <strong>Latihan pembaca:</strong> Tentukan $v_2(6^4-2^4)$ dengan benar setelah memfaktorkan $2^4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada memakai lte saat p membagi x atau y; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 12: kesalahan umum teknik olimpiade serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (jebakan koprima) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Menerapkan LTE ganjil pada p = 2 tanpa koreksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menerapkan lte ganjil pada p = 2 tanpa koreksi dalam konteks bab 12: kesalahan umum teknik olimpiade dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep jebakan p=2 pada menerapkan lte ganjil pada p = 2 tanpa koreksi secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup jebakan p=2 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok jebakan p=2 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (jebakan p=2) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rumus ganjil memberi $v_2(5^4-3^4)=1+2=3$, padahal nilai sebenarnya $v_2(544)=5=5$ karena suku $v_2(5+3)-1=2$. <strong>Latihan pembaca:</strong> Hitung selisih galat antara rumus ganjil dan rumus benar untuk $v_2(7^8-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menerapkan lte ganjil pada p = 2 tanpa koreksi; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 12: kesalahan umum teknik olimpiade serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (jebakan p=2) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Mengabaikan syarat n ganjil pada x^n + y^n</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas mengabaikan syarat n ganjil pada x^n + y^n dalam konteks bab 12: kesalahan umum teknik olimpiade dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep jebakan n genap pada mengabaikan syarat n ganjil pada x^n + y^n secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup jebakan n genap dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok jebakan n genap merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (jebakan n genap) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $v_3(2^2+1)=v_3(5)=0$, LTE tidak berlaku meski $n$ genap; untuk $v_3(2^4+1)=v_3(17)=0$ juga gagal. <strong>Latihan pembaca:</strong> Jelaskan mengapa $x^2+y^2$ tidak pernah habis dibagi 3 jika $3\nmid x$ dan $3\nmid y$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada mengabaikan syarat n ganjil pada x^n + y^n; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 12: kesalahan umum teknik olimpiade serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (jebakan n genap) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Menganggap ord_p(a) selalu sama dengan p - 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menganggap ord_p(a) selalu sama dengan p - 1 dalam konteks bab 12: kesalahan umum teknik olimpiade dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep jebakan ordo pada menganggap ord_p(a) selalu sama dengan p - 1 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup jebakan ordo dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok jebakan ordo merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (jebakan ordo) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $p=7, a=2$, $\operatorname{ord}_7(2)=3\neq 6$; menyimpulkan $6\mid n$ dari $7\mid(2^n-1)$ adalah keliru. <strong>Latihan pembaca:</strong> Berikan contoh lain dengan $p=11$ atau $p=13$ di mana $\operatorname{ord}_p(a)<p-1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menganggap ord_p(a) selalu sama dengan p - 1; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 12: kesalahan umum teknik olimpiade serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (jebakan ordo) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Salah memperlakukan pembulatan atau tanda sama dengan pada v_p</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas salah memperlakukan pembulatan atau tanda sama dengan pada v_p dalam konteks bab 12: kesalahan umum teknik olimpiade dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(a+b) pada salah memperlakukan pembulatan atau tanda sama dengan pada v_p secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(a+b) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(a+b) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(a+b)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menulis $v_p(a+b)=\min(v_p(a),v_p(b))$ tanpa memeriksa apakah $v_p(a)\neq v_p(b)$ dapat menghilangkan lonjakan p-adik. <strong>Latihan pembaca:</strong> Uji $a=5, b=3$ pada $p=2$: keduanya $v_2=0$, tetapi $v_2(a+b)=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada salah memperlakukan pembulatan atau tanda sama dengan pada v_p; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 12: kesalahan umum teknik olimpiade serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(a+b)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan terarah LTE</h2></summary>

<p><strong>Catatan:</strong> Kumpulan latihan berjenjang dari verifikasi dasar hingga kombinasi eksponensial dan divisibilitas.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai latihan terarah lte.</p>

  <details>
  <summary><h3>A. Latihan dasar LTE prima ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan dasar lte prima ganjil dalam konteks bab 13: latihan terarah lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep tingkat 1 pada latihan dasar lte prima ganjil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup tingkat 1 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok tingkat 1 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (tingkat 1) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: $v_3(4^9-1)=v_3(3)+v_3(9)=1+2=3$. <strong>Latihan pembaca:</strong> Hitung $v_5(6^{25}-1)$ dan $v_7(8^{49}-1)$ menggunakan LTE.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan dasar lte prima ganjil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 13: latihan terarah lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (tingkat 1) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Latihan LTE jumlah pangkat ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan lte jumlah pangkat ganjil dalam konteks bab 13: latihan terarah lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep tingkat 1 pada latihan lte jumlah pangkat ganjil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup tingkat 1 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok tingkat 1 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (tingkat 1) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: $v_3(2^{27}+1)=v_3(3)+v_3(27)=1+3=4$. <strong>Latihan pembaca:</strong> Hitung $v_5(4^{15}+1)$ dan $v_7(6^{21}+1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan lte jumlah pangkat ganjil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 13: latihan terarah lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (tingkat 1) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Latihan LTE prima p = 2 genap dan ganjil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan lte prima p = 2 genap dan ganjil dalam konteks bab 13: latihan terarah lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep tingkat 2 pada latihan lte prima p = 2 genap dan ganjil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup tingkat 2 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok tingkat 2 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (tingkat 2) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: $v_2(3^{16}-1)=v_2(2)+v_2(4)+v_2(16)-1=1+2+4-1=6$. <strong>Latihan pembaca:</strong> Hitung $v_2(5^{12}-1)$ dan $v_2(5^{11}-1)$ lalu jelaskan bedanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan lte prima p = 2 genap dan ganjil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 13: latihan terarah lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (tingkat 2) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Latihan mencari pangkat tertinggi pembagi ekspresi majemuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan mencari pangkat tertinggi pembagi ekspresi majemuk dalam konteks bab 13: latihan terarah lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep tingkat 2 pada latihan mencari pangkat tertinggi pembagi ekspresi majemuk secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup tingkat 2 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok tingkat 2 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (tingkat 2) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $v_3((4^6-1)(5^9-2^9))$, jumlahkan valuasi tiap faktor: $(1+1)+(1+2)=5$. <strong>Latihan pembaca:</strong> Hitung $v_5((6^{10}-1)(4^{15}+1))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan mencari pangkat tertinggi pembagi ekspresi majemuk; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 13: latihan terarah lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (tingkat 2) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan pembuktian keterbagian bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan pembuktian keterbagian bertingkat dalam konteks bab 13: latihan terarah lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep tingkat 3 pada latihan pembuktian keterbagian bertingkat secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup tingkat 3 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok tingkat 3 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (tingkat 3) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan induksi pada $k$, buktikan $3^{k+1}\mid(2^{2\cdot 3^k}-1)$ memakai $2^2-1=3$ dan LTE. <strong>Latihan pembaca:</strong> Buktikan $5^{k+1}\mid(2^{4\cdot 5^k}-1)$ untuk setiap $k\ge 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan pembuktian keterbagian bertingkat; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 13: latihan terarah lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (tingkat 3) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>F. Latihan soal gabungan ordo dan LTE</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan soal gabungan ordo dan lte dalam konteks bab 13: latihan terarah lte dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep tingkat 3 pada latihan soal gabungan ordo dan lte secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup tingkat 3 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok tingkat 3 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (tingkat 3) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $3^3\mid(2^n-1)$, ordo memberi $2\mid n$ dan LTE memberi $v_3(n)\ge 2$, sehingga $18\mid n$. <strong>Latihan pembaca:</strong> Tentukan bilangan bulat positif terkecil $n$ sehingga $5^3\mid(2^n-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan soal gabungan ordo dan lte; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 13: latihan terarah lte serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (tingkat 3) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan terarah ordo multiplikatif</h2></summary>

<p><strong>Catatan:</strong> Latihan terfokus pada perhitungan ordo, pencarian prima pembagi, dan pembatasan eksponen.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai latihan terarah ordo multiplikatif.</p>

  <details>
  <summary><h3>A. Latihan menghitung ordo modulo prima kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan menghitung ordo modulo prima kecil dalam konteks bab 14: latihan terarah ordo multiplikatif dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep ord_p(a) pada latihan menghitung ordo modulo prima kecil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup ord_p(a) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok ord_p(a) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (ord_p(a)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: $\operatorname{ord}_{11}(2)=10$ dan $\operatorname{ord}_{31}(2)=5$. <strong>Latihan pembaca:</strong> Tentukan $\operatorname{ord}_{17}(2)$ dan $\operatorname{ord}_{23}(2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan menghitung ordo modulo prima kecil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 14: latihan terarah ordo multiplikatif serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (ord_p(a)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Latihan menyaring pembagi prima dari a^p - 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan menyaring pembagi prima dari a^p - 1 dalam konteks bab 14: latihan terarah ordo multiplikatif dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep q≡1(mod p) pada latihan menyaring pembagi prima dari a^p - 1 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup q≡1(mod p) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok q≡1(mod p) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (q≡1(mod p)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Semua pembagi prima dari $2^{11}-1=2047$ harus kongruen $1\pmod{22}$, yaitu 23 dan 89. <strong>Latihan pembaca:</strong> Periksa kandidat prima pembagi $2^5-1$ dan $3^3-1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan menyaring pembagi prima dari a^p - 1; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 14: latihan terarah ordo multiplikatif serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (q≡1(mod p)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Latihan memakai ordo untuk persamaan pangkat sama dengan satu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan memakai ordo untuk persamaan pangkat sama dengan satu dalam konteks bab 14: latihan terarah ordo multiplikatif dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep a^n≡1 pada latihan memakai ordo untuk persamaan pangkat sama dengan satu secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup a^n≡1 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok a^n≡1 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (a^n≡1) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $13\mid(2^n+1)$, maka $2^{2n}\equiv 1\pmod{13}$ tetapi $2^n\not\equiv 1$, sehingga $n\equiv 6\pmod{12}$. <strong>Latihan pembaca:</strong> Tentukan semua $n$ bulat positif sehingga $17\mid(2^n+1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan memakai ordo untuk persamaan pangkat sama dengan satu; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 14: latihan terarah ordo multiplikatif serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (a^n≡1) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Latihan ordo pada modulus p^k</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan ordo pada modulus p^k dalam konteks bab 14: latihan terarah ordo multiplikatif dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep lifting ordo pada latihan ordo pada modulus p^k secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup lifting ordo dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok lifting ordo merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (lifting ordo) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $\operatorname{ord}_5(2)=4$ dan $v_5(2^4-1)=1$, maka $\operatorname{ord}_{25}(2)=4\cdot 5=20$. <strong>Latihan pembaca:</strong> Hitung $\operatorname{ord}_{27}(2)$ dari $\operatorname{ord}_3(2)=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan ordo pada modulus p^k; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 14: latihan terarah ordo multiplikatif serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (lifting ordo) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan pembatasan GCD dua ekspresi eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan pembatasan gcd dua ekspresi eksponensial dalam konteks bab 14: latihan terarah ordo multiplikatif dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep gcd pada latihan pembatasan gcd dua ekspresi eksponensial secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup gcd dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok gcd merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (gcd) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $a=2$, $\gcd(2^{10}-1,2^{15}-1)=2^5-1=31$. <strong>Latihan pembaca:</strong> Tentukan $\gcd(5^{12}-1,5^{18}-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan pembatasan gcd dua ekspresi eksponensial; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 14: latihan terarah ordo multiplikatif serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (gcd) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita menentukan pangkat tertinggi</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan masalah kontekstual pembagian berulang, siklus mesin, dan digit akhir ke model p-adik.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai soal cerita menentukan pangkat tertinggi.</p>

  <details>
  <summary><h3>A. Banyaknya pembagian habis berturut-turut oleh p</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas banyaknya pembagian habis berturut-turut oleh p dalam konteks bab 15: soal cerita menentukan pangkat tertinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(N) pada banyaknya pembagian habis berturut-turut oleh p secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(N) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(N) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(N)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah bilangan $N=7^{25}-2^{25}$ dibagi 5 berulang kali sampai tak habis dibagi 5, tepat 3 kali pembagian terjadi. <strong>Latihan pembaca:</strong> Berapa kali berturut-turut $3^{16}-1$ habis dibagi 2?</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada banyaknya pembagian habis berturut-turut oleh p; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 15: soal cerita menentukan pangkat tertinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(N)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung nol di ujung faktorial dan hasil kali</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghitung nol di ujung faktorial dan hasil kali dalam konteks bab 15: soal cerita menentukan pangkat tertinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_5 dan v_2 pada menghitung nol di ujung faktorial dan hasil kali secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_5 dan v_2 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_5 dan v_2 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_5 dan v_2) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $100!$, $v_5(100!)=24$ dan $v_2(100!)=97$, sehingga tepat ada 24 angka nol di ujung kanan. <strong>Latihan pembaca:</strong> Hitung banyaknya nol di ujung kanan $125!$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menghitung nol di ujung faktorial dan hasil kali; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 15: soal cerita menentukan pangkat tertinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_5 dan v_2) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Siklus sinkronisasi sinyal dan ordo modular</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas siklus sinkronisasi sinyal dan ordo modular dalam konteks bab 15: soal cerita menentukan pangkat tertinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep periode pada siklus sinkronisasi sinyal dan ordo modular secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup periode dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok periode merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (periode) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinyal berlipat ganda tiap langkah modulo 31, sinyal kembali ke posisi awal setiap $\operatorname{ord}_{31}(2)=5$ langkah. <strong>Latihan pembaca:</strong> Tentukan periode kembali jika modulus diubah menjadi 35.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada siklus sinkronisasi sinyal dan ordo modular; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 15: soal cerita menentukan pangkat tertinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (periode) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Memperkirakan ukuran pangkat terbesar dalam rancangan uji</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas memperkirakan ukuran pangkat terbesar dalam rancangan uji dalam konteks bab 15: soal cerita menentukan pangkat tertinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep k_max pada memperkirakan ukuran pangkat terbesar dalam rancangan uji secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup k_max dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok k_max merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (k_max) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menentukan $k$ maksimum sehingga $3^k\mid(4^9-1)$ menghasilkan $k=3$ secara instan tanpa menghitung nilai $262.143$. <strong>Latihan pembaca:</strong> Tentukan $k$ maksimum sehingga $2^k\mid(5^{12}-3^{12})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada memperkirakan ukuran pangkat terbesar dalam rancangan uji; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 15: soal cerita menentukan pangkat tertinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (k_max) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Menerjemahkan soal kata ke bentuk LTE atau Legendre</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menerjemahkan soal kata ke bentuk lte atau legendre dalam konteks bab 15: soal cerita menentukan pangkat tertinggi dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep pemodelan pada menerjemahkan soal kata ke bentuk lte atau legendre secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup pemodelan dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok pemodelan merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (pemodelan) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ubah frasa 'kelipatan terbesar dari 25 yang membagi...' menjadi perhitungan $\lfloor v_5(\cdot)/2\rfloor$. <strong>Latihan pembaca:</strong> Tentukan $k$ maksimum sehingga $9^k\mid(5^9-2^9)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menerjemahkan soal kata ke bentuk lte atau legendre; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 15: soal cerita menentukan pangkat tertinggi serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (pemodelan) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir hasil sebelum hitung penuh</h2></summary>

<p><strong>Catatan:</strong> Melatih estimasi cepat besar valuasi p-adik dan pemeriksaan kewajaran jawaban.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 6 subbab terstruktur mengenai menaksir hasil sebelum hitung penuh.</p>

  <details>
  <summary><h3>A. Batas atas logaritmik untuk v_p(n)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas batas atas logaritmik untuk v_p(n) dalam konteks bab 16: menaksir hasil sebelum hitung penuh dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep log_p(n) pada batas atas logaritmik untuk v_p(n) secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup log_p(n) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok log_p(n) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (log_p(n)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=1000$ dan $p=3$, karena $3^6=729\le 1000<2187=3^7$, pasti $v_3(n)\le 6$. <strong>Latihan pembaca:</strong> Tentukan batas atas $v_5(n)$ untuk setiap $n\le 10^6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada batas atas logaritmik untuk v_p(n); dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 16: menaksir hasil sebelum hitung penuh serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (log_p(n)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Menaksir orde besar v_p(a^n - 1) dari eksponen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menaksir orde besar v_p(a^n - 1) dari eksponen dalam konteks bab 16: menaksir hasil sebelum hitung penuh dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep v_p(n) pada menaksir orde besar v_p(a^n - 1) dari eksponen secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup v_p(n) dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok v_p(n) merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (v_p(n)) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $v_5(6^{250}-1)=1+v_5(250)=1+3=4$, nilai ini wajar karena $250=2\cdot 5^3$. <strong>Latihan pembaca:</strong> Perkirakan $v_3(4^{243}-1)$ dan periksa dengan rumus LTE.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menaksir orde besar v_p(a^n - 1) dari eksponen; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 16: menaksir hasil sebelum hitung penuh serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (v_p(n)) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa kewajaran hasil dengan nilai kasus kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas memeriksa kewajaran hasil dengan nilai kasus kecil dalam konteks bab 16: menaksir hasil sebelum hitung penuh dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep uji n=1,2 pada memeriksa kewajaran hasil dengan nilai kasus kecil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup uji n=1,2 dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok uji n=1,2 merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (uji n=1,2) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum mempercayai $v_2(3^{2k}-1)=k+2$? Uji $k=1$: $v_2(8)=3$, $k=2$: $v_2(80)=4$, $k=3$: $v_2(728)=3$ — pola dugaan gugur. <strong>Latihan pembaca:</strong> Uji dugaan $v_2(3^n-1)=v_2(n)+2$ untuk $n$ genap pada $n=2,4,6,8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada memeriksa kewajaran hasil dengan nilai kasus kecil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 16: menaksir hasil sebelum hitung penuh serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (uji n=1,2) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan laju pertumbuhan faktorial vs eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas membandingkan laju pertumbuhan faktorial vs eksponensial dalam konteks bab 16: menaksir hasil sebelum hitung penuh dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep n/(p-1) vs log_p pada membandingkan laju pertumbuhan faktorial vs eksponensial secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup n/(p-1) vs log_p dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok n/(p-1) vs log_p merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (n/(p-1) vs log_p) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=100$, $v_2(100!)=97$ jauh melampaui $v_2(3^{100}-1)=2+2=4$. <strong>Latihan pembaca:</strong> Bandingkan $v_5(25!)$ dengan $v_5(6^{25}-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada membandingkan laju pertumbuhan faktorial vs eksponensial; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 16: menaksir hasil sebelum hitung penuh serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (n/(p-1) vs log_p) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Deteksi cepat salah hitung lewat paritas dan sisa mod 4</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas deteksi cepat salah hitung lewat paritas dan sisa mod 4 dalam konteks bab 16: menaksir hasil sebelum hitung penuh dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep sanity check pada deteksi cepat salah hitung lewat paritas dan sisa mod 4 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup sanity check dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok sanity check merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (sanity check) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil $v_2(5^7-1)=5$ langsung terlihat mustahil karena $5^7-1\equiv 5-1\equiv 4\pmod 8$. <strong>Latihan pembaca:</strong> Tolak klaim $v_2(7^5+5^5)=2$ hanya dengan mengecek modulo 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada deteksi cepat salah hitung lewat paritas dan sisa mod 4; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 16: menaksir hasil sebelum hitung penuh serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (sanity check) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>F. Latihan estimasi cepat 30 detik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas latihan estimasi cepat 30 detik dalam konteks bab 16: menaksir hasil sebelum hitung penuh dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep drill pada latihan estimasi cepat 30 detik secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup drill dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok drill merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (drill) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Urutkan dari kecil ke besar: $v_3(4^6-1)=2$, $v_3(5^9-2^9)=3$, $v_3(2^{27}+1)=4$. <strong>Latihan pembaca:</strong> Urutkan $v_2(5^7-1)$, $v_2(5^{12}-3^{12})$, dan $v_2(7^8-1)$ tanpa menulis faktorisasi penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada latihan estimasi cepat 30 detik; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 16: menaksir hasil sebelum hitung penuh serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (drill) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Teknik olimpiade dan struktur sisa</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan LTE dan ordo dengan struktur kelas sisa, Z/p^k Z, dan pembagi prima dari polinomial.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai teknik olimpiade dan struktur sisa.</p>

  <details>
  <summary><h3>A. Pangkat prima sebagai jembatan dari mod p ke mod p^k</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pangkat prima sebagai jembatan dari mod p ke mod p^k dalam konteks bab 17: teknik olimpiade dan struktur sisa dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep lifting pada pangkat prima sebagai jembatan dari mod p ke mod p^k secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup lifting dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok lifting merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (lifting) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengetahui $x\equiv y\pmod p$ dan menaikkan ke $\pmod{p^k}$ adalah inti baik LTE maupun Lemma Hensel. <strong>Latihan pembaca:</strong> Tunjukkan bagaimana $2^4\equiv 1\pmod 5$ terangkat ke $2^{20}\equiv 1\pmod{25}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada pangkat prima sebagai jembatan dari mod p ke mod p^k; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 17: teknik olimpiade dan struktur sisa serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (lifting) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Struktur akar satuan di grup perkalian mod p^k</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas struktur akar satuan di grup perkalian mod p^k dalam konteks bab 17: teknik olimpiade dan struktur sisa dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep siklik pada struktur akar satuan di grup perkalian mod p^k secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup siklik dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok siklik merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (siklik) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk prima ganjil $p$, grup $(Z/p^k Z)^\times$ siklik berorde $p^{k-1}(p-1)$, menjelaskan keteraturan kenaikan ordo. <strong>Latihan pembaca:</strong> Hitung orde grup $(Z/25Z)^\times$ dan periksa pembaginya yang mungkin untuk $\operatorname{ord}_{25}(a)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada struktur akar satuan di grup perkalian mod p^k; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 17: teknik olimpiade dan struktur sisa serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (siklik) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Ketak-siklisan mod 2^k dan mengapa p = 2 istimewa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ketak-siklisan mod 2^k dan mengapa p = 2 istimewa dalam konteks bab 17: teknik olimpiade dan struktur sisa dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep 2^k pada ketak-siklisan mod 2^k dan mengapa p = 2 istimewa secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup 2^k dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok 2^k merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Niven dkk., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (2^k) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $(Z/2^k Z)^\times$ untuk $k\ge 3$ tak siklik (terpecah menjadi $\pm 5^j$), LTE untuk $p=2$ butuh syarat tambahan $n$ genap atau $4\mid(x-y)$. <strong>Latihan pembaca:</strong> Bandingkan $\operatorname{ord}_8(3)=2$, $\operatorname{ord}_8(5)=2$, dan $\operatorname{ord}_8(7)=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada ketak-siklisan mod 2^k dan mengapa p = 2 istimewa; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 17: teknik olimpiade dan struktur sisa serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (2^k) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Menghubungkan polinomial siklotomik dengan pembagi primitif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas menghubungkan polinomial siklotomik dengan pembagi primitif dalam konteks bab 17: teknik olimpiade dan struktur sisa dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep Phi_n pada menghubungkan polinomial siklotomik dengan pembagi primitif secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup Phi_n dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok Phi_n merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (Phi_n) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembagi prima dari $\Phi_n(a)$ biasanya memiliki $\operatorname{ord}_p(a)=n$, kecuali pembagi khusus $p\mid n$. <strong>Latihan pembaca:</strong> Faktorkan $\Phi_6(5)=5^2-5+1=21$ dan periksa $\operatorname{ord}_7(5)=6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada menghubungkan polinomial siklotomik dengan pembagi primitif; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 17: teknik olimpiade dan struktur sisa serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (Phi_n) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Batas cakupan menuju Buku 13 dan Buku 20–23</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas batas cakupan menuju buku 13 dan buku 20–23 dalam konteks bab 17: teknik olimpiade dan struktur sisa dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep jembatan pada batas cakupan menuju buku 13 dan buku 20–23 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup jembatan dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok jembatan merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (jembatan) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buku ini menekankan manipulasi eksponen dan valuasi tingkat kompetisi, sementara teori akar primitif penuh dibahas di Buku 13. <strong>Latihan pembaca:</strong> Petakan satu soal pilihan Anda ke prasyarat ordo Buku 13 dan lanjutan LTE di buku ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada batas cakupan menuju buku 13 dan buku 20–23; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 17: teknik olimpiade dan struktur sisa serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (jembatan) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus dua soal olimpiade terselesaikan</h2></summary>

<p><strong>Catatan:</strong> Mendemonstrasikan alur pemecahan lengkap dua soal tipe olimpiade menggunakan LTE, ordo, dan penurunan.</p>

<p><strong>Ringkasan Cakupan Bab:</strong> Bab ini memuat 5 subbab terstruktur mengenai kajian kasus dua soal olimpiade terselesaikan.</p>

  <details>
  <summary><h3>A. Kasus 1 — Merumuskan ulang soal keterbagian pangkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus 1 — merumuskan ulang soal keterbagian pangkat dalam konteks bab 18: kajian kasus dua soal olimpiade terselesaikan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep analisis pada kasus 1 — merumuskan ulang soal keterbagian pangkat secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup analisis dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok analisis merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Andreescu dkk., 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (analisis) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal model: Tentukan semua bilangan bulat positif $n$ sehingga $n\mid(2^n-1)$. <strong>Latihan pembaca:</strong> Tuliskan uji awal untuk $n=1,2,3,4,5$ dan catat pola yang muncul.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kasus 1 — merumuskan ulang soal keterbagian pangkat; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 18: kajian kasus dua soal olimpiade terselesaikan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (analisis) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 1 — Bukti lengkap dengan ordo dan prima terkecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus 1 — bukti lengkap dengan ordo dan prima terkecil dalam konteks bab 18: kajian kasus dua soal olimpiade terselesaikan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep solusi pada kasus 1 — bukti lengkap dengan ordo dan prima terkecil secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup solusi dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok solusi merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (solusi) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n>1$, ambil prima terkecil $p\mid n$. Jelas $p$ ganjil. Karena $p\mid(2^n-1)$, maka $d=\operatorname{ord}_p(2)$ membagi $n$ sekaligus $p-1$, sehingga $d\le p-1<p$ memaksa $d=1$ dan $p\mid 1$, kontradiksi. Jadi $n=1$. <strong>Latihan pembaca:</strong> Adaptasi argumen ini untuk soal: tentukan semua $n$ sehingga $n\mid(3^n-1)$ bila $n$ ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kasus 1 — bukti lengkap dengan ordo dan prima terkecil; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 18: kajian kasus dua soal olimpiade terselesaikan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (solusi) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 2 — Merumuskan ulang soal valuasi p-adik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus 2 — merumuskan ulang soal valuasi p-adik dalam konteks bab 18: kajian kasus dua soal olimpiade terselesaikan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep analisis pada kasus 2 — merumuskan ulang soal valuasi p-adik secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup analisis dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok analisis merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (analisis) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal model: Tentukan semua pasangan bilangan bulat positif $(n,k)$ sehingga $3^k=2^n+1$. <strong>Latihan pembaca:</strong> Uji nilai kecil $n=1,2,3,4,5$ dan identifikasi solusi $(1,1)$ serta $(3,2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kasus 2 — merumuskan ulang soal valuasi p-adik; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 18: kajian kasus dua soal olimpiade terselesaikan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (analisis) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>D. Kasus 2 — Bukti lengkap dengan LTE untuk p = 3</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kasus 2 — bukti lengkap dengan lte untuk p = 3 dalam konteks bab 18: kajian kasus dua soal olimpiade terselesaikan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep solusi pada kasus 2 — bukti lengkap dengan lte untuk p = 3 secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup solusi dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok solusi merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Parvardi, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (solusi) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $n$ genap, $2^n+1\equiv 2\pmod 3$ gagal. Jadi $n$ ganjil; LTE memberi $k=v_3(2^n+1)=v_3(3)+v_3(n)=1+v_3(n)$. Karena $3^k\le 3n$ sementara $2^n+1>3n$ untuk semua $n\ge 4$, hanya $n=1$ ($k=1$) dan $n=3$ ($k=2$) yang memenuhi. <strong>Latihan pembaca:</strong> Tunjukkan bahwa untuk $n\ge 4$, $2^n+1>3n$ menggunakan induksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kasus 2 — bukti lengkap dengan lte untuk p = 3; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 18: kajian kasus dua soal olimpiade terselesaikan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (solusi) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

  <details>
  <summary><h3>E. Refleksi lintas kasus dan peta latihan lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas refleksi lintas kasus dan peta latihan lanjutan dalam konteks bab 18: kajian kasus dua soal olimpiade terselesaikan dengan penekanan pada verifikasi syarat dan ketepatan valuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan konsep sintesis pada refleksi lintas kasus dan peta latihan lanjutan secara akurat tanpa melanggar syarat berlakunya lemma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan syarat dan ruang lingkup sintesis dalam pemecahan soal.</li>
    <li>Alur perhitungan bertahap serta verifikasi dengan contoh numerik terhitung.</li>
    <li>Batas pemakaian dan pembedaan terhadap teknik tetangga pada bab terkait.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi pokok sintesis merujuk pada definisi baku valuasi p-adik $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$ tak nol serta ordo multiplikatif $\operatorname{ord}_m(a)$ sebagai bilangan bulat positif terkecil $d$ dengan $a^d\equiv 1\pmod m$ (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Pastikan seluruh syarat pra-kondisi (sintesis) terpenuhi dan keluarkan faktor persekutuan bila ada. Langkah 2: Pilih varian rumus yang tepat sesuai paritas eksponen serta prima $p$. Langkah 3: Lakukan reduksi bertahap dan periksa ulang hasil terhadap kongruensi modulus kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kedua kasus menunjukkan pola utama buku ini: saring dengan modulo kecil/paritas, kunci lewat ordo atau LTE, lalu tutup dengan ketidaksamaan pertumbuhan. <strong>Latihan pembaca:</strong> Rancang satu variasi soal serupa dengan basis 5 dan selesaikan langkah demi langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada refleksi lintas kasus dan peta latihan lanjutan; dasar kongruensi umum berada di Buku 06–09, akar primitif penuh di Buku 13, dan Diophantine dasar di Buku 20–23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini membangun fondasi untuk subbab lanjutan dalam bab 18: kajian kasus dua soal olimpiade terselesaikan serta terhubung langsung dengan teknik pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan syarat pra-kondisi (sintesis) atau langsung menarik kesimpulan kesamaan pada valuasi tanpa menguji kasus tepi.</p>
  </details>

</details>

<h1>Proses Percabangan dan Konvergensi Kepunahan</h1>

<h2>Daftar Bab Buku 27</h2>
<p><strong>Batas Cakupan:</strong> proses percabangan: momen rantai, probabilitas kepunahan, dan hasil konvergensi. Rantai Markov menjadi milik Buku 23-24, fungsi pembangkit sebagai alatnya menjadi milik Buku 16, aplikasi kependudukan lanjut dirujuk ke cabang Matematika Terapan.</p>
<ol>
<li>Bab 1: Gagasan proses percabangan</li>
<li>Bab 2: Sebaran banyak keturunan</li>
<li>Bab 3: Harapan banyak keturunan</li>
<li>Bab 4: Harapan banyak individu generasi ke-n</li>
<li>Bab 5: Peluang kepunahan</li>
<li>Bab 6: Menyelesaikan persamaan kepunahan</li>
<li>Bab 7: Ambang kepunahan</li>
<li>Bab 8: Proses dengan keturunan maksimum dua</li>
<li>Bab 9: Fungsi pembangkit keturunan</li>
<li>Bab 10: Konvergensi banyak individu</li>
<li>Bab 11: Tabel sebaran keturunan</li>
<li>Bab 12: Kesalahan umum percabangan</li>
<li>Bab 13: Latihan harapan generasi</li>
<li>Bab 14: Latihan kepunahan</li>
<li>Bab 15: Soal cerita penyebaran populasi serangga</li>
<li>Bab 16: Menaksir peluang punah</li>
<li>Bab 17: Percabangan dan pengendalian populasi</li>
<li>Bab 18: Kajian kasus penyebaran berita berantai</li>
<li>Bab 19: Percabangan dengan dua jenis individu</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan proses percabangan</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan proses percabangan Galton-Watson {Z_n, n &gt;= 0}: setiap individu pada generasi n menghasilkan sejumlah keturunan acak yang saling bebas dan berdistribusi identik pada generasi n + 1.</p>
<details>
<summary><h3>A. Individu menghasilkan keturunan</h3></summary>
<p><strong>Catatan:</strong> Memahami definisi rekursif Z_{n+1} = sum_{i=1}^{Z_n} X_{n,i} dengan Z_0 &gt;= 1 dan X_{n,i} i.i.d. bernilai {0, 1, 2, ..}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa 0 merupakan status menyerap (kepunahan) dalam proses percabangan.</p>
<h4>Poin bahasan</h4><p>Z_{n+1} = X_{n,1} + X_{n,2} + .. + X_{n,Z_n}; bila Z_n = 0 maka Z_{n+1} = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Sifat kunci Galton-Watson: perilaku reproduksi satu individu tidak dipengaruhi oleh banyaknya individu lain (tanpa batas sumber daya).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat Z_0 (ukuran generasi awal) lalu tentukan sebaran keturunan p_k = P(X = k) untuk k = 0, 1, 2, ..</p>
<h4>Contoh &amp; latihan</h4><p>Bila 1 bakteri (Z_0 = 1) membelah menjadi 0 (mati, p_0 = 0,2), 1 (bertahan, p_1 = 0,3), atau 2 (membelah, p_2 = 0,5): bila Z_1 = 2, maka Z_2 adalah jumlah keturunan dua bakteri saling bebas sehingga bernilai di {0, 1, 2, 3, 4}. Latihan: Jika Z_1 = 0, berapa peluang Z_5 &gt; 0? Kunci: Tepat 0 (sekali punah, tidak pernah hidup kembali).</p>
<h4>Batas Cakupan</h4><p>Definisi formal dan sifat penyerapan di nol.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh kasus pohon generasi di Subbab B. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Mengira Z_2 = 2 * X (semua individu beranak sama banyak) alih-alih X_1 + X_2 saling bebas.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung distribusi lengkap Z_2 dari Z_0 = 1 saat setiap individu memiliki p_0 = 0,4 dan p_2 = 0,6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan peluang total dengan mengondisikan nilai Z_1.</p>
<h4>Poin bahasan</h4><p>P(Z_2 = k) = sum_m P(Z_1 = m) P(Z_2 = k | Z_1 = m).</p>
<h4>Definisi &amp; notasi</h4><p>Karena Z_1 hanya bernilai 0 (peluang 0,4) atau 2 (peluang 0,6), perhitungan Z_2 sangat bersih.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(Z_2 = 0), P(Z_2 = 2), dan P(Z_2 = 4).</p>
<h4>Contoh &amp; latihan</h4><p>P(Z_2 = 0) = 0,4(1) + 0,6(0,4^2) = 0,4 + 0,096 = 0,496. P(Z_2 = 2) = 0,6(2 * 0,4 * 0,6) = 0,6(0,48) = 0,288. P(Z_2 = 4) = 0,6(0,6^2) = 0,216. Jumlah: 0,496 + 0,288 + 0,216 = 1,000. Latihan: Berapa peluang Z_2 ganjil pada contoh ini? Kunci: 0 (setiap individu hanya beranak 0 atau 2).</p>
<h4>Batas Cakupan</h4><p>Perhitungan peluang total dua generasi.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Menulis P(Z_2 = 0 | Z_1 = 2) = 0,4 alih-alih (0,4)^2 = 0,16.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat monotonisitas peluang punah hingga generasi ke-n: q_n = P(Z_n = 0) selalu tak menurun (q_0 &lt;= q_1 &lt;= q_2 &lt;= ..).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami alasan kejadian {Z_n = 0} selalu termuat di dalam {Z_{n+1} = 0}.</p>
<h4>Poin bahasan</h4><p>q_n = P(Z_n = 0); 0 &lt;= q_1 &lt;= q_2 &lt;= .. &lt;= q_n &lt;= 1.</p>
<h4>Definisi &amp; notasi</h4><p>Karena himpunan {Z_n = 0} merupakan subset dari {Z_{n+1} = 0}, peluang punah pada generasi berikutnya tidak mungkin mengecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan q_0 = 0, q_1 = 0,400, dan q_2 = 0,496 pada Subbab B.</p>
<h4>Contoh &amp; latihan</h4><p>0 &lt;= 0,400 &lt;= 0,496 (naik monoton.). Barisan terbatas ini pasti memiliki limit q = lim q_n (peluang kepunahan akhir.). Latihan: Bila seorang siswa menghitung q_1 = 0,40 dan q_2 = 0,35, apa kesimpulan langsungnya? Kunci: Pasti terjadi salah hitung karena q_n tidak pernah turun.</p>
<h4>Batas Cakupan</h4><p>Uji monotonisitas barisan q_n.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan di Subbab D. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Mengira populasi dapat bangkit kembali dari status Z_n = 0.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan dikotomi nasib proses percabangan: seiring n -&gt; tak terhingga, Z_n pasti menuju 0 (punah) atau meledak ke tak terhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa tidak mungkin ukuran populasi bertahan selamanya di rentang tetap (misal antara 1 dan 100).</p>
<h4>Poin bahasan</h4><p>Untuk setiap p_0 &gt; 0: P(Z_n -&gt; 0 atau Z_n -&gt; inf) = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap status k &gt;= 1 bersifat transien (berpeluang kembali &lt; 1), hanya status 0 yang menyerap.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkum arti fisis dikotomi kepunahan vs pertumbuhan tak terbatas.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam rantai Markov tak berhingga {0, 1, 2, ..}, bila p_0 &gt; 0, setiap populasi berhingga k punya peluang p_0^k &gt; 0 langsung punah pada generasi berikut. Latihan: Apa satu-satunya kasus pengecualian di mana Z_n tetap bertahan konstan selamanya di Z_0 = 1? Kunci: Saat p_1 = 1 (setiap individu selalu melahirkan tepat 1 keturunan deterministik).</p>
<h4>Batas Cakupan</h4><p>Sifat dikotomi nasib 0 vs tak terhingga.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Mengira populasi stabil akan berayun abadi di sekitar E[Z_n] = 1.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih penyusunan ruang kemungkinan Z_2 dari Z_0 = 1 bila X bernilai 0 (0,2), 1 (0,5), atau 2 (0,3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menghitung P(Z_2 = 0) secara sistematis dari tiga cabang Z_1.</p>
<h4>Poin bahasan</h4><p>P(Z_2 = 0) = p_0 + p_1 p_0 + p_2 p_0^2.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ini adalah evaluasi komposisi PGF q_2 = G(q_1) = G(p_0).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan p_0 = 0,2, p_1 = 0,5, p_2 = 0,3.</p>
<h4>Contoh &amp; latihan</h4><p>P(Z_2 = 0) = 0,2 + 0,5(0,2) + 0,3(0,04) = 0,2 + 0,10 + 0,012 = 0,312 (31,2%.). Verifikasi: q_2 = 0,312 &gt;= q_1 = 0,200 (cocok.). Latihan: Berapa peluang tepat Z_2 = 1? Kunci: p_1(p_1) + p_2(2 p_0 p_1) = 0,25 + 0,3(0,20) = 0,31.</p>
<h4>Batas Cakupan</h4><p>Latihan evaluasi q_2 dari distribusi 3 cabang.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab F. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Lupa faktor kombinasi 2 pada cabang Z_1 = 2 menuju Z_2 = 1 (0,1 atau 1,0).</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa bila Z_0 = k individu awal yang saling bebas, peluang seluruh garis keturunan punah adalah tepat q^k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperluas hasil satu leluhur (q) ke k leluhur awal (q^k).</p>
<h4>Poin bahasan</h4><p>P(punah | Z_0 = k) = q^k.</p>
<h4>Definisi &amp; notasi</h4><p>Karena masing-masing dari k leluhur berkembang saling bebas, kepunahan total terjadi hanya jika SEMUA k cabang punah.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji untuk q = 0,5 dan Z_0 = 1, 2, 4.</p>
<h4>Contoh &amp; latihan</h4><p>Z_0=1: punah 50%. Z_0=2: punah 25%. Z_0=4: punah (0,5)^4 = 6,25%. Latihan: Bila satu leluhur memiliki peluang punah q = 0,8, berapa peluang punah populasi awal Z_0 = 3? Kunci: (0,8)^3 = 0,512 (51,2%).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju sebaran banyak keturunan di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju analisis sebaran keturunan di Bab 2. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Mengalikan q dengan k (misal 3 * 0,5 = 1,5.) alih-alih memangkatkan q^k.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Sebaran banyak keturunan</h2></summary>
<p><strong>Catatan:</strong> Bab 2 menganalisis empat distribusi keturunan X paling umum pada proses percabangan: Bernoulli, Binomial, Geometri, dan Poisson.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung rata-rata mu = E[X] dan varian sigma^2 = Var(X) untuk sebaran keturunan Binomial(2, 0,6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan parameter reproduksi terhadap mu dan sigma^2.</p>
<h4>Poin bahasan</h4><p>X ~ Bin(2, 0,6): p_0 = 0,16, p_1 = 0,48, p_2 = 0,36.</p>
<h4>Definisi &amp; notasi</h4><p>Sebaran Binomial(m, p) memodelkan setiap individu yang memiliki maksimal m calon anak independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu = m p dan sigma^2 = m p (1 - p).</p>
<h4>Contoh &amp; latihan</h4><p>mu = 2(0,6) = 1,2 (&gt; 1, superkritis.); sigma^2 = 2(0,6)(0,4) = 0,48. Verifikasi manual: E[X] = 0(0,16) + 1(0,48) + 2(0,36) = 1,20 (exact match.). Latihan: Bila p turun menjadi 0,5, berapa mu? Kunci: 2(0,5) = 1,0 (tepat di ambang kritis.).</p>
<h4>Batas Cakupan</h4><p>Parameter sebaran keturunan Binomial.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Lupa syarat jumlah seluruh p_k harus tepat 1.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat khusus p_0 = 0 vs p_0 &gt; 0 pada setiap sebaran keturunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa jika p_0 = 0, kepunahan mustahil terjadi (q = 0).</p>
<h4>Poin bahasan</h4><p>Jika p_0 = 0 maka setiap individu selalu menghasilkan minimal 1 anak sehingga Z_n tak pernah turun.</p>
<h4>Definisi &amp; notasi</h4><p>Sebaliknya, bila p_0 &gt; 0 selalu ada peluang kepunahan q &gt; 0 bahkan ketika mu = 10.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek nilai p_0 pada sebaran Poisson(lambda): p_0 = e^{-lambda} &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk X ~ Poisson(2): mu = 2, namun p_0 = e^{-2} ≈ 0,1353 (&gt; 0.), sehingga kepunahan pada Z_0 = 1 masih di atas 13,5%. Latihan: Berapa peluang punah generasi 1 pada X ~ Poisson(3)? Kunci: p_0 = e^{-3} ≈ 0,0498 (5,0%).</p>
<h4>Batas Cakupan</h4><p>Peran p_0 sebagai batas bawah peluang kepunahan q &gt;= p_0.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Mengira mu = 2 menjamin peluang punah q = 0.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan tiga profil sebaran keturunan berdasarkan p_0 dan mu: subkritis (mu &lt; 1), kritis (mu = 1), dan superkritis (mu &gt; 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung mengenali arah nasib populasi cukup dari nilai mu = E[X].</p>
<h4>Poin bahasan</h4><p>mu &lt; 1: subkritis. mu = 1: kritis. mu &gt; 1: superkritis.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai mu merupakan analog langsung dari angka reproduksi dasar R_0 dalam epidemiologi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu untuk setiap sebaran lalu klasifikasikan ke dalam salah satu dari tiga kategori.</p>
<h4>Contoh &amp; latihan</h4><p>X ~ Bernoulli(0,8): mu = 0,8 (&lt; 1, subkritis -&gt; pasti punah q = 1.). X ~ Poisson(1,5): mu = 1,5 (&gt; 1, superkritis -&gt; ada peluang bertahan &gt; 0.). Latihan: Apa syarat agar X ~ Bin(3, p) bersifat superkritis? Kunci: 3p &gt; 1 -&gt; p &gt; 1/3.</p>
<h4>Batas Cakupan</h4><p>Klasifikasi tiga rezim mu pada proses percabangan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Mengira X ~ Bernoulli(0,99) dapat bertahan hidup abadi (lupa mu = 0,99 &lt; 1.).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel ringkas empat sebaran keturunan umum: Bernoulli(p), Bin(2, p), Geom(p pada {0,1,2,..}), dan Poisson(lambda).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta cepat p_0, mu, dan sigma^2 untuk seluruh Bab 3 sampai 18.</p>
<h4>Poin bahasan</h4><p>Empat baris sebaran keturunan standar.</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan konvensi Geom pada {0, 1, 2, ..}: P(X = k) = p (1 - p)^k dengan mu = (1 - p)/p.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi p_0, mu, dan sigma^2 untuk keempat sebaran.</p>
<h4>Contoh &amp; latihan</h4><p>Bernoulli(p): p_0=1-p, mu=p, var=p(1-p). Bin(2,p): p_0=(1-p)^2, mu=2p, var=2p(1-p). Geom0(p): p_0=p, mu=(1-p)/p, var=(1-p)/p^2. Poisson(lam): p_0=e^{-lam}, mu=lam, var=lam. Latihan: Untuk Geom0(p), berapa p agar mu = 2? Kunci: (1-p)/p = 2 -&gt; p = 1/3.</p>
<h4>Batas Cakupan</h4><p>Tabel referensi empat distribusi keturunan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab E. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Tertukar memakai rumus Geom pada {1, 2, 3, ..} (yang p_0 = 0.) pada soal Geom mulai dari 0.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi batas bawah q &gt;= p_0 serta hubungan bahwa dua sebaran bermu sama tetapi varians berbeda memiliki q berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyadari varians keturunan memengaruhi peluang kepunahan secara nyata.</p>
<h4>Poin bahasan</h4><p>Dua sebaran dengan mu = 1,2 sama: Bin(2, 0,6) (p_0=0,16) vs {0 (0,4), 2 (0,6)} (p_0=0,40).</p>
<h4>Definisi &amp; notasi</h4><p>Sebaran yang lebih berisiko (lebih bervarians) cenderung memiliki peluang punah jauh lebih tinggi meski rata-rata mu identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan p_0 keduanya sebagai batas bawah cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Meski sama-sama mu = 1,2: Bin(2, 0,6) hanya punya p_0 = 16%, sedangkan {0 (0,4), 2 (0,6)} sudah punya p_0 = 40% di generasi pertama. Latihan: Mengapa varians tinggi merugikan kelangsungan hidup populasi awal? Kunci: Karena peluang semua individu bernasib buruk (beranak 0) membesar drastis.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju harapan banyak keturunan di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju perhitungan harapan keturunan di Bab 3. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Mengira dua distribusi dengan mu sama pasti memiliki peluang punah q sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Harapan banyak keturunan</h2></summary>
<p><strong>Catatan:</strong> Bab 3 membahas penurunan eksak E[Z_1] = Z_0 mu dan Var(Z_1) = Z_0 sigma^2 serta interpretasi parameter mu sebagai faktor pertumbuhan rata-rata per generasi.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung E[Z_1] dan Var(Z_1) ketika Z_0 = 5 individu dan tiap individu berketurunan p_0 = 0,2, p_1 = 0,3, p_2 = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung mu, E[X^2], sigma^2, lalu mengalikannya dengan Z_0 = 5.</p>
<h4>Poin bahasan</h4><p>mu = sum k p_k; sigma^2 = sum k^2 p_k - mu^2; E[Z_1] = Z_0 mu; Var(Z_1) = Z_0 sigma^2.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Z_0 tetap, Z_1 adalah jumlah Z_0 variabel independen sehingga baik rata-rata maupun varians dikali Z_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu dan sigma^2 untuk satu individu, lalu kalikan 5.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 0(0,2) + 1(0,3) + 2(0,5) = 1,3. E[X^2] = 0(0,2) + 1(0,3) + 4(0,5) = 2,3. sigma^2 = 2,3 - 1,69 = 0,61. Maka untuk Z_0 = 5: E[Z_1] = 5(1,3) = 6,5; Var(Z_1) = 5(0,61) = 3,05 (SD ≈ 1,75). Latihan: Berapa E[Z_1] dan SD(Z_1) bila Z_0 = 20? Kunci: E = 26, Var = 12,2 -&gt; SD ≈ 3,49.</p>
<h4>Batas Cakupan</h4><p>Perhitungan momen satu generasi dari Z_0 tetap.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7; Grimmett &amp; Stirzaker (2020), Ch. 5.4.</p>
<h4>Kesalahan umum</h4><p>Mengalikan sigma^2 dengan Z_0^2 alih-alih Z_0.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat rata-rata bersyarat E[Z_{n+1} | Z_n] = mu * Z_n (hukum iterasi ekspektasi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa rumus E[Z_{n+1} | Z_n] = mu Z_n tidak bergantung pada bentuk distribusi keturunan X.</p>
<h4>Poin bahasan</h4><p>E[Z_{n+1} | Z_n] = mu Z_n -&gt; E[Z_{n+1}] = mu E[Z_n].</p>
<h4>Definisi &amp; notasi</h4><p>Sifat ini langsung membuktikan bahwa barisan M_n = Z_n / mu^n adalah sebuah martingale.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji E[Z_2] pada Bab 1B (p_0 = 0,4, p_2 = 0,6, mu = 1,2, Z_0 = 1).</p>
<h4>Contoh &amp; latihan</h4><p>Dari distribusi Bab 1B: E[Z_2] = 0(0,496) + 2(0,288) + 4(0,216) = 0,576 + 0,864 = 1,440. Bandingkan dengan mu^2 = (1,2)^2 = 1,440 (exact match.). Latihan: Cek juga E[Z_1] = 0(0,4) + 2(0,6). Kunci: 1,20 = mu (eksak.).</p>
<h4>Batas Cakupan</h4><p>Uji silang E[Z_2] = mu^2 pada distribusi eksplisit.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira E[Z_2] hanya mendekati mu^2 (padahal selalu tepat sama.).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan makna CV(Z_1) = (sigma / mu) / sqrt(Z_0) sebagai pengukur kestabilan pertumbuhan satu generasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat bahwa populasi awal Z_0 besar membuat realisasi Z_1 jauh lebih dekat secara relatif ke E[Z_1].</p>
<h4>Poin bahasan</h4><p>CV(Z_1) = CV(X) / sqrt(Z_0).</p>
<h4>Definisi &amp; notasi</h4><p>Hal inilah yang menjelaskan mengapa hukum deterministik pertumbuhan eksponensial akurat untuk populasi jutaan, tetapi meleset jauh untuk Z_0 = 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan CV(Z_1) untuk Z_0 = 1 vs Z_0 = 100 pada contoh Subbab A (mu = 1,3, sigma = 0,781).</p>
<h4>Contoh &amp; latihan</h4><p>Z_0 = 1: CV = 0,781 / 1,3 = 60,1%. Z_0 = 100: CV = 6,0% saja. Latihan: Berapa Z_0 minimum agar CV satu generasi &lt;= 12%? Kunci: (60,1 / 12)^2 ≈ 25,1 -&gt; 26 individu.</p>
<h4>Batas Cakupan</h4><p>Peran ukuran awal Z_0 terhadap kestabilan relatif.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menerapkan model pertumbuhan deterministik pada Z_0 = 2 tanpa melihat CV 42%.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan parameter satu generasi untuk contoh Bab 3A: p_k | mu | sigma^2 | E[Z_1] | Var(Z_1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki format catatan terstandar untuk semua model keturunan.</p>
<h4>Poin bahasan</h4><p>Lima komponen wajib.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan selalu menyertakan ukuran awal Z_0 pada setiap baris catatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ringkasan untuk Z_0 = 5 dan Z_0 = 20.</p>
<h4>Contoh &amp; latihan</h4><p>p = [0,2; 0,3; 0,5] | mu = 1,3 | sigma^2 = 0,61 | Z_0=5: E=6,5, Var=3,05 | Z_0=20: E=26, Var=12,2. Latihan: Berapa rasio Var(Z_1) / E[Z_1] untuk kedua Z_0 tersebut? Kunci: Keduanya tepat sama sigma^2 / mu = 0,61 / 1,3 ≈ 0,469.</p>
<h4>Batas Cakupan</h4><p>Format catatan momen satu generasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Melupakan Z_0 sehingga angka E[Z_1] tidak bermakna.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih penghitungan mu dan sigma^2 untuk distribusi keturunan p_0 = 0,25, p_1 = 0,25, p_2 = 0,25, p_3 = 0,25 (seragam diskret).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung momen dari distribusi seragam {0, 1, 2, 3}.</p>
<h4>Poin bahasan</h4><p>mu = (0 + 1 + 2 + 3) / 4 = 1,5.</p>
<h4>Definisi &amp; notasi</h4><p>Sebaran seragam {0, 1, 2, 3} bersifat superkritis dengan mu = 1,5.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[X^2] = (0 + 1 + 4 + 9) / 4 lalu kurangi mu^2.</p>
<h4>Contoh &amp; latihan</h4><p>E[X^2] = 14 / 4 = 3,5. sigma^2 = 3,5 - 2,25 = 1,25 (SD ≈ 1,118). Latihan: Jika Z_0 = 4, berapa E[Z_1] dan Var(Z_1)? Kunci: E[Z_1] = 6,0; Var(Z_1) = 5,0.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju harapan generasi ke-n di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju rumus E[Z_n] dan Var(Z_n) di Bab 4. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung E[X^2] dengan menjumlahkan (0+1+2+3)^2.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Harapan banyak individu generasi ke-n</h2></summary>
<p><strong>Catatan:</strong> Bab 4 menurunkan rumus tertutup E[Z_n] = Z_0 mu^n dan Var(Z_n) untuk sebarang generasi n &gt;= 1 dengan menggunakan hukum varian total.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung E[Z_n] untuk n = 1, 2, 5, dan 10 pada Z_0 = 1 dengan tiga nilai mu: 0,8; 1,0; dan 1,2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengamati pertumbuhan/peluruhan eksponensial murni E[Z_n] = Z_0 mu^n.</p>
<h4>Poin bahasan</h4><p>E[Z_n] = Z_0 * mu^n.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kasus kritis mu = 1, rata-rata E[Z_n] selalu konstan sama dengan Z_0 di setiap generasi meski populasi menuju punah dengan peluang 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan ketiga nilai mu ke mu^n untuk n = 1, 2, 5, 10.</p>
<h4>Contoh &amp; latihan</h4><p>mu=0,8: 0,8; 0,64; 0,328; 0,107 (menuju 0). mu=1,0: 1; 1; 1; 1 (tetap.). mu=1,2: 1,2; 1,44; 2,488; 6,192 (meledak.). Latihan: Bila Z_0 = 10 dan mu = 1,2, berapa E[Z_10]? Kunci: 10 * 6,192 = 61,92 individu.</p>
<h4>Batas Cakupan</h4><p>Perilaku eksponensial E[Z_n] pada ketiga rezim mu.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira E[Z_n] = 1 konstan berarti populasi tidak akan punah.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menurunkan dan memverifikasi rumus varian generasi ke-n menggunakan hukum varian total (law of total variance).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih rumus tepat untuk mu = 1 vs mu != 1.</p>
<h4>Poin bahasan</h4><p>Untuk Z_0 = 1: jika mu = 1 -&gt; Var(Z_n) = n * sigma^2. Jika mu != 1 -&gt; Var(Z_n) = sigma^2 * mu^{n-1} * (mu^n - 1) / (mu - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Z_0 awal umum, kalikan seluruh rumus Var(Z_n) dengan Z_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji pada n = 1 (harus kembali ke sigma^2) dan pada n = 2 untuk mu = 1,2, sigma^2 = 0,48 (Bin(2, 0,6)).</p>
<h4>Contoh &amp; latihan</h4><p>n = 1: sigma^2 * 1 * 1 = sigma^2 (eksak.). n = 2: 0,48 * 1,2 * (1,44 - 1)/(0,2) = 0,576 * 2,2 = 1,2672. Bandingkan pada mu = 1, sigma^2 = 0,5, n = 10: Var(Z_10) = 10 * 0,5 = 5 (tumbuh linier meski rata-rata tetap 1.). Latihan: Hitung Var(Z_2) untuk mu = 0,5, sigma^2 = 0,25 (Z_0 = 1). Kunci: 0,25 * 0,5 * (0,25 - 1)/(-0,5) = 0,1875.</p>
<h4>Batas Cakupan</h4><p>Rumus eksak Var(Z_n) dari hukum varian total.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus mu != 1 untuk mu = 1 sehingga terjadi pembagian 0/0.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan mengapa pada kasus kritis mu = 1, E[Z_n] tetap 1 padahal P(Z_n = 0) mendekati 1: segelintir cabang beruntung tumbuh sangat besar sehingga menahan rata-rata tetap 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami paradoks distribusi super-miring pada proses kritis.</p>
<h4>Poin bahasan</h4><p>E[Z_n | Z_n &gt; 0] = E[Z_n] / P(Z_n &gt; 0) = 1 / (1 - q_n) -&gt; tak terhingga.</p>
<h4>Definisi &amp; notasi</h4><p>Saat P(Z_n &gt; 0) ≈ 2 / (n sigma^2) (teorema Kolmogorov), rata-rata ukuran populasi YANG MASIH HIDUP tumbuh linier sebanding n sigma^2 / 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[Z_n | Z_n &gt; 0] bila 90% populasi sudah punah (q_n = 0,90) dan mu = 1.</p>
<h4>Contoh &amp; latihan</h4><p>E[Z_n | Z_n &gt; 0] = 1 / (1 - 0,90) = 10 individu. Jika 99% sudah punah, 1% yang tersisa rata-rata berukuran 100 individu. Latihan: Mengapa rata-rata E[Z_n] menyesatkan jika dipakai untuk memperkirakan ukuran khas satu garis keturunan? Kunci: Karena sebagian besar sudah 0 dan rata-rata diseret naik oleh sangat sedikit raksasa.</p>
<h4>Batas Cakupan</h4><p>Paradoks nilai harapan bersyarat pada proses kritis.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menafsirkan E[Z_100] = 1 sebagai 'kemungkinan besar ada 1 individu hidup di generasi 100'.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel E[Z_n] dan Var(Z_n) untuk tiga rezim (mu &lt; 1, mu = 1, mu &gt; 1) saat n -&gt; tak terhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki gambaran asimtotik utuh momen generasi ke-n.</p>
<h4>Poin bahasan</h4><p>Subkritis: E -&gt; 0, Var -&gt; 0. Kritis: E = Z_0, Var -&gt; inf (linier n). Superkritis: E -&gt; inf, Var -&gt; inf (mu^{2n}).</p>
<h4>Definisi &amp; notasi</h4><p>Semua suku pada kasus subkritis meluruh geometris menuju nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi ketiga baris beserta tingkat pertumbuhan asimtotiknya.</p>
<h4>Contoh &amp; latihan</h4><p>mu=0,8: E~0,8^n, Var~0,8^n. mu=1,0: E=Z_0, Var~n. mu=1,2: E~1,2^n, Var~1,44^n. Latihan: Pada kasus superkritis, apakah CV = SD(Z_n) / E[Z_n] menuju 0? Kunci: Tidak. Karena SD ~ mu^n dan E ~ mu^n, CV konvergen ke konstanta positif sqrt(sigma^2 / (Z_0 mu (mu - 1))).</p>
<h4>Batas Cakupan</h4><p>Asimtotik momen ketiga rezim percabangan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira CV(Z_n) -&gt; 0 pada pertumbuhan superkritis Z_0 = 1.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan E[Z_3] dan Var(Z_3) untuk Z_0 = 1, X ~ Poisson(2) (mu = 2, sigma^2 = 2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih memakai rumus Var(Z_n) dengan angka bulat rapi.</p>
<h4>Poin bahasan</h4><p>mu = 2, sigma^2 = 2, n = 3.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Poisson(2), sigma^2 = mu = 2 menyederhanakan perhitungan secara dramatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[Z_3] = 2^3 dan Var(Z_3) = 2 * 2^2 * (2^3 - 1) / (2 - 1).</p>
<h4>Contoh &amp; latihan</h4><p>E[Z_3] = 8 individu. Var(Z_3) = 2 * 4 * 7 / 1 = 56 (SD = sqrt(56) ≈ 7,48). Perhatikan CV = 7,48 / 8 = 93,5% (sangat lebar.). Latihan: Hitung E[Z_3] dan Var(Z_3) jika Z_0 = 4. Kunci: E = 32; Var = 224 (SD ≈ 14,97, CV turun setengahnya ke 46,8%).</p>
<h4>Batas Cakupan</h4><p>Latihan momen generasi ke-3 untuk Poisson(2).</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab F. Sumber: Athreya &amp; Ney (1972), Ch. I.</p>
<h4>Kesalahan umum</h4><p>Lupa pangkat mu^{n-1} = 4 pada rumus Var(Z_3).</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsekuensi E[Z_n] -&gt; 0 pada kasus subkritis menggunakan ketidaksamaan Markov: P(Z_n &gt;= 1) &lt;= E[Z_n] = Z_0 mu^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memperoleh bukti 1 baris mengapa setiap proses subkritis (mu &lt; 1) pasti punah dengan peluang 1.</p>
<h4>Poin bahasan</h4><p>1 - q_n = P(Z_n &gt;= 1) &lt;= E[Z_n] = Z_0 mu^n -&gt; 0 saat n -&gt; inf.</p>
<h4>Definisi &amp; notasi</h4><p>Ketidaksamaan Markov membuktikan kepunahan pasti tanpa perlu menyelesaikan persamaan PGF sama sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung batas atas peluang bertahan P(Z_10 &gt;= 1) untuk Z_0 = 2, mu = 0,8.</p>
<h4>Contoh &amp; latihan</h4><p>P(Z_10 &gt;= 1) &lt;= 2 * (0,8)^{10} = 2 * 0,1074 = 0,2147 (21,5%). Jadi minimal 78,5% sudah punah di generasi ke-10. Latihan: Berapa batas atas P(Z_20 &gt;= 1)? Kunci: 2 * (0,8)^{20} ≈ 0,0231 (sudah &gt; 97,7% punah.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju teori peluang kepunahan di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju persamaan kepunahan fundamental di Bab 5. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan batas Markov Z_0 mu^n untuk kasus mu &gt; 1 (tidak informatif karena &gt; 1).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Peluang kepunahan</h2></summary>
<p><strong>Catatan:</strong> Bab 5 memperkenalkan teorema fundamental Galton-Watson: peluang kepunahan akhir q adalah akar terkecil non-negatif dari persamaan s = G(s).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menyusun persamaan kepunahan q = G(q) dengan mengondisikan banyaknya keturunan individu pertama Z_1 = k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami alasan langsung mengapa q = sum_{k=0}^inf p_k q^k.</p>
<h4>Poin bahasan</h4><p>q = G(q) = p_0 + p_1 q + p_2 q^2 + ..; dengan q = P(punah | Z_0 = 1).</p>
<h4>Definisi &amp; notasi</h4><p>Individu pertama menghasilkan k anak (peluang p_k), dan seluruh populasi punah hanya bila seluruh k sub-keluarga punah (peluang q^k).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis polinomial G(s) untuk p_0 = 0,4, p_2 = 0,6 lalu selesaikan s = 0,4 + 0,6 s^2.</p>
<h4>Contoh &amp; latihan</h4><p>0,6 s^2 - s + 0,4 = 0 -&gt; (0,6 s - 0,4)(s - 1) = 0 -&gt; akar s = 1 dan s = 0,4/0,6 = 2/3. Karena kita mengambil akar terkecil di [0, 1], maka q = 2/3 ≈ 66,7%. Latihan: Verifikasi q = 2/3 langsung ke 0,4 + 0,6 q^2. Kunci: 0,4 + 0,6(4/9) = 0,4 + 0,2667 = 0,6667 = 2/3 (exact match.).</p>
<h4>Batas Cakupan</h4><p>Penurunan dan contoh akar kuadratik q = G(q).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Langsung memilih akar s = 1 tanpa mengecek apakah ada akar lebih kecil di [0, 1).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali bahwa s = 1 selalu merupakan akar G(s) = s karena sum p_k = 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memanfaatkan pemfaktoran (s - 1) untuk menurunkan derajat polinomial G(s) - s.</p>
<h4>Poin bahasan</h4><p>G(1) = sum p_k = 1 -&gt; (s - 1) selalu membagi G(s) - s.</p>
<h4>Definisi &amp; notasi</h4><p>Kemiringan G'(1) tepat sama dengan mu = E[X], yang langsung menentukan ada tidaknya akar lain di [0, 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi G'(1) = mu pada contoh Subbab A: G'(s) = 1,2 s -&gt; G'(1) = 1,2 &gt; 1.</p>
<h4>Contoh &amp; latihan</h4><p>Karena G(0) = 0,4 &gt; 0, G(1) = 1, G''(s) = 1,2 &gt; 0 (cembung.), dan G'(1) = 1,2 &gt; 1, kurva G(s) pasti menembus garis diagonal y = s tepat satu kali di dalam (0, 1) (yaitu q = 2/3). Latihan: Mengapa bila G'(1) = mu &lt;= 1 tidak mungkin ada akar di [0, 1)? Kunci: Karena kurva cembung selalu berada di atas garis y = s untuk semua s &lt; 1.</p>
<h4>Batas Cakupan</h4><p>Geometri cembung kurva G(s) terhadap garis y = s.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa kecembungan G(s) saat menafsirkan akar s = G(s).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan teorema kepunahan penuh: q = 1 jika dan hanya jika mu &lt;= 1 (kecuali kasus p_1 = 1); dan 0 &lt;= q &lt; 1 jika dan hanya jika mu &gt; 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai syarat perlu dan cukup paling penting dalam seluruh teori percabangan.</p>
<h4>Poin bahasan</h4><p>mu &lt;= 1 (bukan p_1 = 1) =&gt; q = 1. mu &gt; 1 =&gt; q in [0, 1).</p>
<h4>Definisi &amp; notasi</h4><p>Meski rata-rata anak mu = 1,00 pas-pasan, kepunahan tetap pasti 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dulu nilai mu, baru cari akar di [0, 1) hanya jika mu &gt; 1.</p>
<h4>Contoh &amp; latihan</h4><p>Jika p_0 = 0,5, p_2 = 0,5: mu = 1,0 -&gt; langsung jawab q = 1 (tidak perlu mencari akar kedua.). Jika p_0 = 0,3, p_2 = 0,7: mu = 1,4 &gt; 1 -&gt; akar q = 0,3/0,7 = 3/7 ≈ 42,9%. Latihan: Pada kasus mu = 1,4 itu, berapa peluang garis keturunan bertahan abadi? Kunci: 1 - 3/7 = 4/7 ≈ 57,1%.</p>
<h4>Batas Cakupan</h4><p>Teorema kepunahan Galton-Watson (mu &lt;= 1 vs mu &gt; 1).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menjawab q &lt; 1 untuk kasus kritis mu = 1.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel peluang punah q untuk p_0 = 0,3; 0,4; 0,5; 0,6 dengan p_2 = 1 - p_0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat langsung perubahan tajam q dari 0,43 ke 1,00 saat p_0 naik dari 0,3 ke 0,5.</p>
<h4>Poin bahasan</h4><p>Untuk p_1 = 0, p_0 + p_2 = 1: q = min(1, p_0 / p_2).</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan pada p_0 = 0,45 (mu = 1,10), peluang punah masih sangat tinggi yaitu 81,8%.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keempat baris beserta nilai mu = 2 p_2.</p>
<h4>Contoh &amp; latihan</h4><p>p_0=0,3 (mu=1,4): q = 3/7 (42,9%). p_0=0,4 (mu=1,2): q = 2/3 (66,7%). p_0=0,45 (mu=1,1): q = 9/11 (81,8%). p_0=0,5 (mu=1,0): q = 1,00 (100%). Latihan: Pada p_0 berapa q tepat sama dengan 25% (0,25)? Kunci: p_0 / (1 - p_0) = 0,25 -&gt; p_0 = 0,20 (mu = 1,6).</p>
<h4>Batas Cakupan</h4><p>Tabel sensitivitas q terhadap p_0.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menghitung q = p_0 / p_2 = 0,6 / 0,4 = 1,5 (tidak sah karena peluang wajib &lt;= 1.).</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsistensi iterasi q_{n+1} = G(q_n) dimulai dari q_0 = 0 terhadap limit q = 2/3 pada Subbab A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyaksikan sendiri barisan q_n merangkak naik mendekati titik tetap q = 2/3.</p>
<h4>Poin bahasan</h4><p>q_0 = 0; q_{n+1} = 0,4 + 0,6 q_n^2.</p>
<h4>Definisi &amp; notasi</h4><p>Iterasi titik tetap selalu konvergen monoton dari bawah ke akar terkecil q.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung q_1, q_2, q_3, q_4 dan periksa jaraknya terhadap 0,6667.</p>
<h4>Contoh &amp; latihan</h4><p>q_0=0; q_1=0,4000; q_2=0,4960; q_3=0,5476; q_4=0,5799 (terus naik mendekati 0,6667.). Latihan: Hitung q_5 = 0,4 + 0,6(0,5799)^2. Kunci: 0,4 + 0,6(0,3363) = 0,6018.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju penyelesaian persamaan kepunahan di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju teknik menyelesaikan persamaan kepunahan di Bab 6. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Memulai iterasi dari q_0 = 0,9 (tetap menuju 2/3 karena q = 2/3 menarik dari kedua sisi.).</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Menyelesaikan persamaan kepunahan</h2></summary>
<p><strong>Catatan:</strong> Bab 6 melatih teknik aljabar menyelesaikan s = G(s) untuk polinomial derajat dua (maks 2 anak), derajat tiga (maks 3 anak), dan persamaan transendental Poisson.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan persamaan kepunahan derajat dua umum s = p_0 + p_1 s + p_2 s^2 dengan memfaktorkan (s - 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus luar biasa sederhana q = p_0 / p_2 untuk semua distribusi pada {0, 1, 2}.</p>
<h4>Poin bahasan</h4><p>p_2 s^2 + (p_1 - 1) s + p_0 = 0; karena p_1 - 1 = -(p_0 + p_2), maka (s - 1)(p_2 s - p_0) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Hasil universal: untuk SETIAP sebaran pada {0, 1, 2}, peluang punah q = min(1, p_0 / p_2), tidak bergantung pada p_1.</p>
<h4>Rumus &amp; prosedur</h4><p>Cukup bagi p_0 dengan p_2 (jika &lt; 1, itulah q; jika &gt;= 1, q = 1).</p>
<h4>Contoh &amp; latihan</h4><p>Misal p_0 = 0,2, p_1 = 0,5, p_2 = 0,3: mu = 1,1 &gt; 1 -&gt; langsung q = 0,2 / 0,3 = 2/3 ≈ 66,7%. (Bila p_1 diubah ke 0,0 dan p_0=0,4, p_2=0,6, tetap 2/3.). Latihan: Cek q = 2/3 pada 0,2 + 0,5 s + 0,3 s^2. Kunci: 0,2 + 0,3333 + 0,1333 = 0,6667 (eksak.).</p>
<h4>Batas Cakupan</h4><p>Rumus universal q = min(1, p_0 / p_2) untuk maks 2 anak.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus kuadrat rumit padahal (s - 1) selalu bisa difaktorkan.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan persamaan kubik (maks 3 anak) dengan membagi (s - 1) terlebih dulu agar turun menjadi kuadratik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil memakai pembagian polinomial/Horner untuk kasus p_0 + p_1 s + p_2 s^2 + p_3 s^3 = s.</p>
<h4>Poin bahasan</h4><p>Contoh: p_0 = 0,2, p_1 = 0,4, p_2 = 0,2, p_3 = 0,2 (mu = 1,4).</p>
<h4>Definisi &amp; notasi</h4><p>Karena (s - 1) pasti membagi G(s) - s, pembagian polinomial menurunkan derajat dari 3 ke 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 0,2 s^3 + 0,2 s^2 - 0,6 s + 0,2 = 0, bagi 0,2 -&gt; s^3 + s^2 - 3s + 1 = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Faktorkan (s - 1): s^3 + s^2 - 3s + 1 = (s - 1)(s^2 + 2s - 1) = 0. Akar positif s^2 + 2s - 1 = 0 adalah s = -1 + sqrt(2) ≈ 0,4142. Latihan: Uji balik s = 0,4142 pada G(s). Kunci: 0,2(1 + 2(0,4142) + 0,1716 + 0,0711) = 0,2(2,0711) = 0,4142 (eksak.).</p>
<h4>Batas Cakupan</h4><p>Reduksi polinomial kubik ke kuadratik via faktor (s - 1).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa tanda akar kuadratik (akar -1 - sqrt(2) negatif dibuang.).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan cara menyelesaikan persamaan transendental Poisson q = e^{lambda (q - 1)} memakai iterasi titik tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran numerik q yang akurat meski tidak ada rumus aljabar tertutup.</p>
<h4>Poin bahasan</h4><p>G(s) = e^{lambda (s - 1)}; iterasi q_{n+1} = e^{lambda (q_n - 1)} dari q_0 = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Karena konvergen monoton dari bawah, 4-5 iterasi biasanya sudah cukup memberi 2 desimal akurat (bila lambda &gt;= 2).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 4 iterasi untuk lambda = 2 (mu = 2 &gt; 1).</p>
<h4>Contoh &amp; latihan</h4><p>q_0 = 0. q_1 = e^{-2} = 0,1353. q_2 = e^{2(-0,8647)} = e^{-1,7293} = 0,1774. q_3 = e^{-1,6452} = 0,1930. q_4 = e^{-1,6140} = 0,1991 (nilai eksak q ≈ 0,2032.). Latihan: Bila lambda = 1,5, apakah q lebih besar atau lebih kecil dari 0,2032? Kunci: Lebih besar (eksak q ≈ 0,417) karena reproduksi rata-rata lebih lemah.</p>
<h4>Batas Cakupan</h4><p>Iterasi titik tetap untuk persamaan Poisson.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Memulai iterasi di q_0 = 1 (terjebak di titik tetap palsu s = 1.).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel peluang punah untuk X ~ Poisson(lambda) pada lambda = 1,0; 1,5; 2,0; dan 3,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki tabel acuan cepat akar persamaan q = e^{lambda(q-1)}.</p>
<h4>Poin bahasan</h4><p>lambda = 1,0 -&gt; 1,000; 1,5 -&gt; 0,417; 2,0 -&gt; 0,203; 3,0 -&gt; 0,0595.</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi tiap nilai dengan substitusi balik ke e^{lambda(q-1)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek lambda = 3, q = 0,0595: e^{3(-0,9405)} = e^{-2,8215} = 0,0595 (exact match.).</p>
<h4>Contoh &amp; latihan</h4><p>Pada lambda = 3: hampir 94,0% garis keturunan selamat. Latihan: Cek juga lambda = 2, q = 0,2032: e^{2(-0,7968)} = e^{-1,5936}. Kunci: 0,2032 (exact match.).</p>
<h4>Batas Cakupan</h4><p>Tabel terverifikasi peluang punah Poisson.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menjawab q = 0,5 untuk lambda = 1,5 tanpa verifikasi substitusi balik.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih penyelesaian persamaan q = p_0 + p_2 q^2 untuk kasus p_0 = 0,25 dan p_2 = 0,75.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh q = 1/3 secara instan lalu mengeceknya.</p>
<h4>Poin bahasan</h4><p>mu = 2(0,75) = 1,5 &gt; 1 -&gt; q = 0,25 / 0,75 = 1/3.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin kecil rasio p_0 / p_2, semakin kecil risiko kepunahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi balik q = 1/3 ke 0,25 + 0,75(1/9).</p>
<h4>Contoh &amp; latihan</h4><p>0,25 + 0,75/9 = 1/4 + 1/12 = 4/12 = 1/3 (eksak cocok.). Latihan: Bila Z_0 = 2, berapa peluang punah totalnya? Kunci: (1/3)^2 = 1/9 ≈ 11,1%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju ambang kepunahan di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju analisis ambang kepunahan (mu = 1) di Bab 7. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung q = 0,75 / 0,25 = 3.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Ambang kepunahan</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membedah perilaku kritis tepat di sekitar ambang mu = 1: bagaimana perubahan kecil parameter p menggeser sistem dari punah pasti ke bertahan hidup.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menganalisis hampiran peluang bertahan hidup 1 - q ≈ 2(mu - 1) / sigma^2 ketika mu sedikit di atas 1 (1 &lt; mu &lt;&lt; 2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir peluang bertahan hidup tanpa harus menyelesaikan persamaan derajat tinggi.</p>
<h4>Poin bahasan</h4><p>Ekspansi Taylor G(1 - eps) ≈ 1 - mu eps + (E[X(X-1)] / 2) eps^2 -&gt; eps = 1 - q ≈ 2(mu - 1) / sigma^2.</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan bahwa 1 - q tumbuh LINIER terhadap (mu - 1) tepat di atas ambang mu = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji pada p_0 = 0,45, p_2 = 0,55 (mu = 1,10, sigma^2 = 0,99).</p>
<h4>Contoh &amp; latihan</h4><p>Rumus hampiran: 1 - q ≈ 2(0,10) / 0,99 ≈ 0,202 (20,2%.). Nilai eksak: 1 - 9/11 = 2/11 = 0,182 (18,2%, sangat dekat.). Latihan: Untuk X ~ Poisson(1,1) (mu = 1,1, sigma^2 = 1,1), berapa taksiran peluang bertahan hidup 1 - q? Kunci: 2(0,1) / 1,1 ≈ 0,182 (18,2%.).</p>
<h4>Batas Cakupan</h4><p>Hampiran universal Haldane 1 - q ≈ 2(mu - 1)/sigma^2.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira pada mu = 1,1 peluang bertahan hidup sudah di atas 50%.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi ambang transkritikal antara q = 1 (untuk mu &lt;= 1) dan q &lt; 1 (untuk mu &gt; 1) terhadap materi bifurkasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat hubungan antara teori percabangan dan bifurkasi transkritikal.</p>
<h4>Poin bahasan</h4><p>mu = 1 adalah titik ambang kritis tempat akar q menyeberangi 1.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk mu &lt; 1 akar kedua berada di &gt; 1 (non-fisik); tepat di mu = 1 kedua akar berimpit di 1; untuk mu &gt; 1 akar kedua masuk ke dalam [0, 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Tinjau kembali p_0/p_2 untuk p_0 = 0,6 (mu = 0,8), p_0 = 0,5 (mu = 1,0), dan p_0 = 0,4 (mu = 1,2).</p>
<h4>Contoh &amp; latihan</h4><p>mu = 0,8: akar kedua 0,6/0,4 = 1,5 (&gt; 1, non-fisik -&gt; q = 1). mu = 1,0: akar ganda 1,0. mu = 1,2: akar kedua 2/3 (&lt; 1 -&gt; q = 2/3.). Latihan: Apakah fungsi q(mu) kontinu di mu = 1? Kunci: Ya, kontinu (mendekati 1 dari kiri dan kanan.), meski turunannya meloncat tajam.</p>
<h4>Batas Cakupan</h4><p>Sudut pandang bifurkasi transkritikal pada ambang mu = 1.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira fungsi q(mu) melompat putus (diskontinu) di mu = 1.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan implikasi pengendalian wabah atau hama: menekan laju reproduksi rata-rata mu di bawah 1 (misal dari 1,5 menjadi 0,9) menjamin kepunahan akhir 100%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi intervensi (misal vaksinasi f_v) minimum untuk menurunkan mu_eff = (1 - f_v) mu menjadi &lt;= 1.</p>
<h4>Poin bahasan</h4><p>f_v &gt;= 1 - 1 / mu.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ambang kekebalan kelompok (herd immunity threshold) 1 - 1/R_0 berasal langsung dari ambang percabangan mu_eff &lt;= 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi mu = 1,5 dan mu = 4,0 ke rumus 1 - 1 / mu.</p>
<h4>Contoh &amp; latihan</h4><p>Jika mu = 1,5: cukup tekan f_v &gt;= 1 - 1/1,5 = 33,3%. Jika mu = 4,0 (sangat menular): butuh f_v &gt;= 1 - 1/4 = 75%. Latihan: Berapa f_v minimum bila mu = 2,5? Kunci: 1 - 1/2,5 = 60%.</p>
<h4>Batas Cakupan</h4><p>Aplikasi langsung ambang percabangan ke vaksinasi / pengendalian.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira memangkas setengah penularan cukup untuk mu = 4 (padahal mu_eff masih 2 &gt; 1.).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel ambang intervensi f_v = 1 - 1/mu untuk mu = 1,25; 1,5; 2,0; 3,0; dan 4,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki acuan praktis pengendalian populasi.</p>
<h4>Poin bahasan</h4><p>Lima nilai mu pembanding.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin tinggi mu, semakin mahal dan sulit menekan populasi melewati ambang kritis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 1 - 1/mu untuk kelima baris.</p>
<h4>Contoh &amp; latihan</h4><p>mu=1,25 -&gt; 20%. mu=1,5 -&gt; 33,3%. mu=2,0 -&gt; 50%. mu=3,0 -&gt; 66,7%. mu=4,0 -&gt; 75%. Latihan: Apa yang terjadi bila intervensi hanya mencapai 40% saat mu = 2,0? Kunci: mu_eff = 0,6(2) = 1,2 &gt; 1 (masih superkritis -&gt; wabah belum berhenti.).</p>
<h4>Batas Cakupan</h4><p>Tabel fraksi intervensi ambang kepunahan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira intervensi 49% pada mu = 2 sama efektifnya dengan 51%.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih penentuan ambang parameter p_c pada distribusi keturunan Bin(3, p) agar proses berubah dari subkritis ke superkritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung p_c dan memeriksa nilai q di dekat p_c.</p>
<h4>Poin bahasan</h4><p>mu = 3 p = 1 -&gt; p_c = 1/3.</p>
<h4>Definisi &amp; notasi</h4><p>Pada p = 0,35 (sedikit di atas 1/3), mu = 1,05 sehingga q masih sangat dekat ke 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Taksir peluang bertahan 1 - q pada p = 0,35 memakai rumus Haldane 2(mu - 1)/sigma^2.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 1,05; sigma^2 = 3(0,35)(0,65) = 0,6825. Maka 1 - q ≈ 2(0,05) / 0,6825 ≈ 0,146 (14,6% bertahan, 85,4% punah.). Latihan: Berapa p_c untuk Bin(4, p)? Kunci: 4p = 1 -&gt; p_c = 0,25.</p>
<h4>Batas Cakupan</h4><p>Latihan penentuan ambang p_c dan hampiran Haldane.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab F. Sumber: Athreya &amp; Ney (1972), Ch. I.</p>
<h4>Kesalahan umum</h4><p>Menaksir 1 - q pada p = 0,35 tanpa membagi sigma^2 = 0,6825.</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan hampiran Haldane 2(mu - 1)/sigma^2 pada kasus mu besar (misal mu = 3): selalu gagal jika melebihi 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengenali bahwa rumus Haldane hanya akurat saat mu dekat 1 dari atas.</p>
<h4>Poin bahasan</h4><p>Bila Poisson(3): mu = 3, sigma^2 = 3 -&gt; Haldane memberi 2(2)/3 = 1,33 (&gt; 1, mustahil.).</p>
<h4>Definisi &amp; notasi</h4><p>Nilai eksak Poisson(3) adalah 1 - 0,0595 = 0,9405 (&lt; 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu periksa syarat (mu - 1) kecil sebelum memakai Haldane.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Poisson(1,1): Haldane 0,182 vs eksak ~0,176 (galat hanya 0,6 poin persen.). Untuk Poisson(3,0): Haldane gagal total (&gt; 1). Latihan: Mengapa Haldane meleset jauh di mu = 3? Kunci: Karena ekspansi Taylor orde 2 di sekitar s = 1 hanya akurat saat eps = 1 - q kecil.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju proses dengan keturunan maksimum dua di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju studi lengkap proses keturunan maksimum dua di Bab 8. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus Haldane untuk mu = 3 dan bingung mengapa hasilnya &gt; 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Proses dengan keturunan maksimum dua</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mendalami kelas paling sering muncul dalam pemodelan biner (pembelahan sel/informasi): setiap individu menghasilkan 0, 1, atau 2 keturunan.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pembelahan sel dengan p_0 = 0,25, p_1 = 0,25, p_2 = 0,50 (mu = 1,25).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih menghitung mu, sigma^2, q, dan peluang bertahan untuk populasi awal Z_0 = 1, 2, 3.</p>
<h4>Poin bahasan</h4><p>q = min(1, p_0 / p_2) = 0,25 / 0,50 = 0,50.</p>
<h4>Definisi &amp; notasi</h4><p>Karena q = 0,50, peluang punah turun setengah setiap kali jumlah sel awal ditambah 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung q^k dan 1 - q^k untuk Z_0 = 1, 2, 3.</p>
<h4>Contoh &amp; latihan</h4><p>Z_0=1: punah 50%, bertahan 50%. Z_0=2: punah 25%, bertahan 75%. Z_0=3: punah 12,5%, bertahan 87,5%. Latihan: Berapa banyak sel awal Z_0 agar peluang koloni bertahan &gt;= 99%? Kunci: (0,5)^{Z_0} &lt;= 0,01 -&gt; Z_0 &gt;= 7 sel awal (0,5^7 = 0,78%.).</p>
<h4>Batas Cakupan</h4><p>Analisis lengkap pembelahan sel biner {0, 1, 2}.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung q sebagai p_0 / (p_1 + p_2) = 0,25 / 0,75 = 1/3.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat unik q = p_0 / p_2 dengan membandingkan dua sebaran sah yang berbeda p_1: Kasus A [0,25; 0,25; 0,50] dan Kasus B [0,10; 0,70; 0,20].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi bahwa p_1 hanya memperlambat laju waktu menuju punah tanpa mengubah q.</p>
<h4>Poin bahasan</h4><p>Kasus A: [0,25; 0,25; 0,50] (mu=1,25). Kasus B: [0,10; 0,70; 0,20] (mu=1,10).</p>
<h4>Definisi &amp; notasi</h4><p>Keduanya memiliki rasio p_0 / p_2 = 0,50 sehingga q = 0,50 IDENTIK.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan q_1 dan q_2 kedua kasus untuk melihat efek p_1.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus A: q_1 = 0,25, q_2 = 0,25 + 0,25(0,25) + 0,50(0,0625) = 0,3438. Kasus B: q_1 = 0,10, q_2 = 0,10 + 0,70(0,10) + 0,20(0,01) = 0,1720. Limitnya tetap sama-sama 0,50, tetapi Kasus B berjalan jauh lebih lambat. Latihan: Mengapa p_1 besar memperlambat kepunahan? Kunci: Karena banyak individu hanya menggantikan dirinya sendiri (diam di tempat).</p>
<h4>Batas Cakupan</h4><p>Efek p_1: melambatkan dinamika tanpa mengubah q.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Mengira memperbesar p_1 (sel bertahan tanpa membelah) menurunkan peluang punah akhir q.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan syarat agar X pada {0, 1, 2} bersifat superkritis: cukup periksa apakah p_2 &gt; p_0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek status superkritis/kritis/subkritis hanya dalam 1 detik.</p>
<h4>Poin bahasan</h4><p>mu = p_1 + 2 p_2 = (1 - p_0 - p_2) + 2 p_2 = 1 + (p_2 - p_0).</p>
<h4>Definisi &amp; notasi</h4><p>Maka mu &gt; 1 &lt;=&gt; p_2 &gt; p_0; mu = 1 &lt;=&gt; p_2 = p_0; mu &lt; 1 &lt;=&gt; p_2 &lt; p_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan langsung p_2 dengan p_0 tanpa menghitung p_1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada [0,3; 0,2; 0,5]: p_2 (0,5) &gt; p_0 (0,3) -&gt; langsung superkritis dengan mu = 1,2 dan q = 0,3/0,5 = 0,6. Latihan: Apakah [0,4; 0,2; 0,4] subkritis, kritis, atau superkritis? Kunci: p_2 = p_0 = 0,4 -&gt; kritis (mu = 1, q = 1.).</p>
<h4>Batas Cakupan</h4><p>Trik cepat p_2 vs p_0 untuk keturunan maks dua.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Memakai syarat p_2 &gt; 0,5 sebagai syarat superkritis (lupa p_0 bisa &lt; 0,5.).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan dua kasus Bab 8B dalam tabel: p | mu | q | q_1 | q_2 | Laju.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki contoh nyata kontras antara laju konvergensi dan limit akhir q.</p>
<h4>Poin bahasan</h4><p>Dua baris perbandingan Kasus A dan B.</p>
<h4>Definisi &amp; notasi</h4><p>Kolom q_1 dan q_2 memperjelas efek penundaan oleh p_1.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keenam kolom untuk kedua kasus.</p>
<h4>Contoh &amp; latihan</h4><p>Kasus A: [0,25;0,25;0,50] | mu=1,25 | q=0,50 | q_1=0,25 | q_2=0,344 | cepat. Kasus B: [0,10;0,70;0,20] | mu=1,10 | q=0,50 | q_1=0,10 | q_2=0,172 | lambat. Latihan: Apa batas nilai p_0 bila p_2 = 0,3 dan diinginkan q &lt;= 0,5? Kunci: p_0 / 0,3 &lt;= 0,5 -&gt; p_0 &lt;= 0,15.</p>
<h4>Batas Cakupan</h4><p>Tabel perbandingan efek p_1 terhadap kecepatan punah.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Hanya melihat nilai q = 0,50 dan lupa mencatat bahwa Kasus B jauh lebih lambat.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa untuk kasus pembelahan biner murni (p_1 = 0), q_2 = p_0 + (1 - p_0) p_0^2 selalu lebih kecil dari q = p_0/(1 - p_0) bila p_0 &lt; 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada kesalahan perhitungan pada iterasi awal q_n.</p>
<h4>Poin bahasan</h4><p>Pada p_0 = 0,4, p_2 = 0,6: q_1 = 0,400 &lt; q_2 = 0,496 &lt; q = 0,667.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan ketat ini menegaskan konsistensi seluruh Bab 1 sampai Bab 8.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek juga bila p_0 = 0,5 (kritis): q_1 = 0,500, q_2 = 0,625, q_3 = 0,6953 (terus naik menuju 1.).</p>
<h4>Contoh &amp; latihan</h4><p>Pada p_0 = 0,5: q_3 = 0,5 + 0,5(0,625)^2 = 0,5 + 0,1953 = 0,6953. Latihan: Mengapa q_n naik amat lambat mendekati 1 pada kasus kritis p_0 = 0,5? Kunci: Karena selisih 1 - q_n ≈ 2 / n (meluruh sangat lambat sebanding 1/n.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju fungsi pembangkit keturunan di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju komposisi fungsi pembangkit generasi ke-n di Bab 9. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira q_n pada kasus kritis naik secepat eksponensial ke 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Fungsi pembangkit keturunan</h2></summary>
<p><strong>Catatan:</strong> Bab 9 menjelaskan kekuatan utama fungsi pembangkit peluang (PGF) G_n(s) = E[s^{Z_n}] yang memenuhi hukum komposisi rekursif G_{n+1}(s) = G(G_n(s)).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menurunkan G_2(s) = G(G(s)) secara eksplisit untuk G(s) = 0,4 + 0,6 s^2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membaca seluruh peluang P(Z_2 = k) langsung dari koefisien polinomial G_2(s).</p>
<h4>Poin bahasan</h4><p>G_n(s) = G(G_{n-1}(s)) = G_{n-1}(G(s)).</p>
<h4>Definisi &amp; notasi</h4><p>Penggantian variabel s dengan G(s) otomatis menjumlahkan semua kemungkinan cabang generasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi G(s) = 0,4 + 0,6 s^2 ke dalam dirinya sendiri lalu jabarkan.</p>
<h4>Contoh &amp; latihan</h4><p>G_2(s) = 0,4 + 0,6(0,4 + 0,6 s^2)^2 = 0,4 + 0,6(0,16 + 0,48 s^2 + 0,36 s^4) = 0,496 + 0,288 s^2 + 0,216 s^4. Cocok 100% dengan Bab 1B (0,496; 0,288; 0,216). Latihan: Berapa nilai G_2(1)? Kunci: 0,496 + 0,288 + 0,216 = 1,000.</p>
<h4>Batas Cakupan</h4><p>Hukum komposisi G_2(s) = G(G(s)).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengalikan G(s) * G(s) alih-alih mengomposisikan G(G(s)).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali bahwa G_n(0) = P(Z_n = 0) = q_n dan G'_n(1) = E[Z_n] = mu^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan sifat momen E[Z_n] langsung dengan aturan rantai.</p>
<h4>Poin bahasan</h4><p>G'_n(1) = G'(G_{n-1}(1)) * G'_{n-1}(1) = mu * G'_{n-1}(1) = mu^n.</p>
<h4>Definisi &amp; notasi</h4><p>Bukti aturan rantai ini adalah bukti paling singkat dan elegan dari E[Z_n] = mu^n.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji G_2(0) dan G'_2(1) pada polinomial Subbab A.</p>
<h4>Contoh &amp; latihan</h4><p>G_2(0) = 0,496 = q_2 (eksak.). G'_2(s) = 0,576 s + 0,864 s^3 -&gt; G'_2(1) = 1,440 = (1,2)^2 = mu^2 (eksak.). Latihan: Hitung G''_2(1) untuk mengecek Var(Z_2). Kunci: G''_2(1) = 0,576 + 2,592 = 3,168 -&gt; Var = 3,168 + 1,440 - 2,0736 = 2,5344.</p>
<h4>Batas Cakupan</h4><p>Uji turunan aturan rantai pada G_2(s).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan G'_2(1) saat menghitung Var dari G''_2(1).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan contoh ajaib PGF fraksional linier (linear fractional PGF) yang memiliki bentuk tertutup G_n(s) untuk SEMUA n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengenal satu-satunya kelas distribusi non-trivial (modifikasi Geometri) yang G_n(s)-nya bisa ditulis eksplisit.</p>
<h4>Poin bahasan</h4><p>G(s) = 1 - b/(1 - p) + b s / (1 - p s) dengan mu = b / (1 - p)^2.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kasus kritis mu = 1, peluang punah q_n = 1 - 1 / (1 + n p/(1 - p)) memperlihatkan peluruhan tepat 1/n.</p>
<h4>Rumus &amp; prosedur</h4><p>Pahami kegunaan praktis: contoh ini memvalidasi secara eksak teorema Kolmogorov 1 - q_n ~ c/n.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk b = 0,25, p = 0,5: mu = 0,25 / 0,25 = 1 (kritis.), dan q_n = n / (n + 1). Sehingga P(Z_n &gt; 0) = 1 / (n + 1) (n=9 -&gt; 10%; n=99 -&gt; 1%.). Latihan: Pada model ini, berapa ukuran rata-rata E[Z_n | Z_n &gt; 0]? Kunci: 1 / (1/(n+1)) = n + 1 individu.</p>
<h4>Batas Cakupan</h4><p>Contoh tertutup linear-fractional PGF.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira semua distribusi seperti Poisson juga memiliki rumus tertutup sederhana untuk G_n(s).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan empat identitas emas PGF percabangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki daftar rujukan utama PGF untuk seluruh soal analitik.</p>
<h4>Poin bahasan</h4><p>1. G_{n+1} = G o G_n. 2. q_n = G_n(0). 3. q = G(q). 4. G'_n(1) = mu^n.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat identitas ini merangkum inti Bab 1 sampai Bab 9 dalam empat baris.</p>
<h4>Rumus &amp; prosedur</h4><p>Sertakan pula catatan kesalahan paling umum: jangan tertukar G(G(s)) dengan [G(s)]^2.</p>
<h4>Contoh &amp; latihan</h4><p>Catatan kontras: [G(s)]^2 adalah PGF untuk Z_0 = 2 pada generasi 1; sedangkan G(G(s)) adalah PGF untuk Z_0 = 1 pada generasi 2. Latihan: Apa PGF untuk Z_0 = 3 pada generasi ke-2? Kunci: [G_2(s)]^3 = [G(G(s))]^3.</p>
<h4>Batas Cakupan</h4><p>Empat identitas emas dan kontras pangkat vs komposisi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Tertukar menulis PGF Z_0 = 2 generasi 1 sebagai G(G(s)).</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan nilai G_2(0,5) untuk G(s) = 0,4 + 0,6 s^2 memakai komposisi langsung tanpa menjabarkan polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi G_n(s) secara berantai pada satu titik s.</p>
<h4>Poin bahasan</h4><p>G_1(0,5) = 0,4 + 0,6(0,25) = 0,55; lalu G_2(0,5) = G(0,55).</p>
<h4>Definisi &amp; notasi</h4><p>Evaluasi numerik berantai jauh lebih cepat daripada menjabarkan polinomial derajat 2^n.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 0,4 + 0,6(0,55)^2 dan cocokkan dengan polinomial Bab 9A.</p>
<h4>Contoh &amp; latihan</h4><p>G_2(0,5) = 0,4 + 0,6(0,3025) = 0,4 + 0,1815 = 0,5815. Cek polinomial: 0,496 + 0,288(0,25) + 0,216(0,0625) = 0,496 + 0,072 + 0,0135 = 0,5815 (EXACT MATCH.). Latihan: Hitung G_3(0) dengan cara berantai. Kunci: G(0,496) = 0,4 + 0,6(0,2460) = 0,5476.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju konvergensi banyak individu di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju sifat konvergensi populasi Z_n / mu^n di Bab 10. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menjabarkan G_3(s) hingga derajat 8 hanya untuk mencari q_3 = G_3(0).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Konvergensi banyak individu</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membahas perilaku jangka panjang ukuran populasi ternormalisasi W_n = Z_n / mu^n sebagai martingale non-negatif pada proses superkritis (mu &gt; 1).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Memahami definisi W_n = Z_n / mu^n dan membuktikan sifat martingale E[W_{n+1} | Z_n] = W_n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan bahwa rata-rata W_n selalu konstan sama dengan Z_0 di setiap generasi.</p>
<h4>Poin bahasan</h4><p>W_n = Z_n / mu^n; E[W_{n+1} | Z_n] = E[Z_{n+1} | Z_n] / mu^{n+1} = (mu Z_n) / mu^{n+1} = W_n.</p>
<h4>Definisi &amp; notasi</h4><p>Karena W_n &gt;= 0 dan martingale, Teorema Konvergensi Martingale menjamin W_n -&gt; W hampir pasti.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai W_n pada contoh Z_0 = 1, mu = 1,2, Z_2 = 4 dan Z_2 = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Z_2 = 4: W_2 = 4 / 1,44 = 2,778. Jika Z_2 = 0: W_2 = 0. Rata-rata W_2 dari Bab 1B: 0(0,496) + (2/1,44)(0,288) + (4/1,44)(0,216) = 0,400 + 0,600 = 1,000. Latihan: Jika Z_3 = 6 pada mu = 1,5, berapa nilai W_3? Kunci: 6 / (1,5)^3 = 6 / 3,375 = 1,778.</p>
<h4>Batas Cakupan</h4><p>Martingale ternormalisasi W_n = Z_n / mu^n.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira W_n -&gt; 1 untuk setiap lintasan (padahal sebagian besar menuju 0 dan sisanya menuju variabel acak W &gt; 0.).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat varians W_n yang terbatas (bounded in L^2) ketika sigma^2 &lt; tak terhingga dan mu &gt; 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung limit Var(W) = sigma^2 / (mu (mu - 1)) untuk Z_0 = 1.</p>
<h4>Poin bahasan</h4><p>Var(W_n) = Var(Z_n) / mu^{2n} = [sigma^2 / (mu(mu - 1))] * (1 - mu^{-n}).</p>
<h4>Definisi &amp; notasi</h4><p>Saat n -&gt; inf, mu^{-n} -&gt; 0 sehingga Var(W_n) naik monoton menuju batas berhingga sigma^2 / (mu(mu - 1)).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Var(W) untuk Bin(2, 0,6) (mu = 1,2, sigma^2 = 0,48).</p>
<h4>Contoh &amp; latihan</h4><p>Var(W) = 0,48 / (1,2 * 0,2) = 0,48 / 0,24 = 2,00. SD(W) = sqrt(2) ≈ 1,414. Karena E[W] = 1,0, CV(W) = 141%. Latihan: Hitung Var(W) untuk Poisson(2) (mu = 2, sigma^2 = 2). Kunci: 2 / (2 * 1) = 1,00 (SD(W) = 1,00.).</p>
<h4>Batas Cakupan</h4><p>Batas varians L^2 dari W_n -&gt; W.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Salah menulis pembagi Var(W) sebagai mu^2(mu - 1) alih-alih mu(mu - 1).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan makna luar biasa dari W: P(W = 0) = q dan diberikan tidak punah (W &gt; 0), rata-rata E[W | W &gt; 0] = 1 / (1 - q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat bagaimana populasi yang berhasil lolos dari kepunahan awal tumbuh secara eksponensial murni Z_n ≈ W * mu^n.</p>
<h4>Poin bahasan</h4><p>E[W] = 1 = q * 0 + (1 - q) * E[W | W &gt; 0] -&gt; E[W | W &gt; 0] = 1 / (1 - q).</p>
<h4>Definisi &amp; notasi</h4><p>Faktor acak W ditentukan oleh nasib keberuntungan beberapa generasi paling awal saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[W | W &gt; 0] untuk contoh q = 2/3 dan mu = 1,2.</p>
<h4>Contoh &amp; latihan</h4><p>E[W | W &gt; 0] = 1 / (1 - 2/3) = 3,0. Jadi bila koloni tersebut lolos dari kepunahan, ukuran asimtotiknya rata-rata 3 kali lebih besar dari E[Z_n] = mu^n. Latihan: Hitung E[W | W &gt; 0] pada Poisson(2) (q = 0,2032). Kunci: 1 / 0,7968 ≈ 1,255.</p>
<h4>Batas Cakupan</h4><p>Distribusi bersyarat variabel acak limit W.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira E[W | W &gt; 0] tetap 1 meski peluang punah q = 0,8.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan sifat limit W pada tiga rezim (subkritis, kritis, superkritis).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta konvergensi menyeluruh seluruh Buku 27.</p>
<h4>Poin bahasan</h4><p>mu &lt; 1: W_n -&gt; 0. mu = 1: Z_n -&gt; 0 hampir pasti. mu &gt; 1: W_n -&gt; W dengan P(W=0) = q.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kasus superkritis dengan sigma^2 &lt; inf, konvergensi berlaku baik hampir pasti maupun dalam kuadrat rata-rata (L^2).</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan ketiga baris beserta nilai E[W] dan Var(W).</p>
<h4>Contoh &amp; latihan</h4><p>Superkritis Poisson(2): E[W] = 1 | Var(W) = 1 | P(W=0) = 0,203 | E[W|W&gt;0] = 1,255. Superkritis Bin(2, 0,6): E[W] = 1 | Var(W) = 2 | P(W=0) = 0,16/0,36 = 4/9 ≈ 0,444 -&gt; E[W|W&gt;0] = 1,80. Latihan: Verifikasi p_0/p_2 untuk Bin(2, 0,6). Kunci: 0,16 / 0,36 = 4/9.</p>
<h4>Batas Cakupan</h4><p>Tabel sifat limit W pada tiga rezim.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira P(W = 0) = 0 saat mu &gt; 1 dan p_0 &gt; 0.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan Var(W) untuk X pada {0, 1, 2} dengan p_0 = 0,2, p_1 = 0,3, p_2 = 0,5 (mu = 1,3, sigma^2 = 0,61).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih mengevaluasi sigma^2 / (mu(mu - 1)) dan E[W | W &gt; 0].</p>
<h4>Poin bahasan</h4><p>mu = 1,3, sigma^2 = 0,61, q = 0,2 / 0,5 = 0,40.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai q = 0,40 memberi peluang bertahan hidup 60%.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Var(W) dan E[W | W &gt; 0].</p>
<h4>Contoh &amp; latihan</h4><p>Var(W) = 0,61 / (1,3 * 0,3) = 0,61 / 0,39 ≈ 1,564 (SD ≈ 1,251). E[W | W &gt; 0] = 1 / 0,60 = 1,667. Latihan: Jika Z_0 = 10 individu independen, berapa Var(W_total / 10)? Kunci: 1,564 / 10 = 0,1564 (SD turun ke 0,395.).</p>
<h4>Batas Cakupan</h4><p>Latihan kuantitatif sifat W pada Z_0 = 1 dan Z_0 = 10.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab F. Sumber: Athreya &amp; Ney (1972), Ch. I.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi Var(W) dengan Z_0 saat melihat rata-rata per leluhur.</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsistensi P(W = 0) = q menggunakan fakta bahwa {W = 0} tepat sama dengan {ada n sehingga Z_n = 0} (kondisi Kesten-Stigum).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi bahwa populasi yang tidak punah benar-benar meledak sebanding mu^n (tidak mandek di angka tetap.).</p>
<h4>Poin bahasan</h4><p>P(Z_n -&gt; 0) = q dan P(Z_n -&gt; inf) = 1 - q.</p>
<h4>Definisi &amp; notasi</h4><p>Di bawah syarat varians berhingga, tidak ada celah probabilitas bagi Z_n untuk tumbuh lebih lambat dari mu^n.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek jumlah P(punah) + P(meledak ~ mu^n) = q + (1 - q) = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab E: 40% punah total, 60% meledak mengikuti W * (1,3)^n. Latihan: Kira-kira berapa ukuran populasi di generasi n = 20 bila W = 1,5 dan mu = 1,3? Kunci: 1,5 * (1,3)^{20} ≈ 1,5 * 190,05 = 285 individu.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju tabel sebaran keturunan di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju penyusunan tabel sebaran keturunan di Bab 11. Sumber: Athreya &amp; Ney (1972), Ch. I.</p>
<h4>Kesalahan umum</h4><p>Mengira Z_n bisa tetap terbatas di antara 10 dan 20 selamanya.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Tabel sebaran keturunan</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membangun tabel analisis baku satu model percabangan mulai dari kolom k, p_k, k p_k, k^2 p_k hingga parameter akhir mu, sigma^2, dan q.</p>
<details>
<summary><h3>A. Kolom banyak keturunan</h3></summary>
<p><strong>Catatan:</strong> Menetapkan kolom nilai keturunan k = 0, 1, 2, .., m yang mencakup seluruh kemungkinan berpeluang tak nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan k dimulai tepat dari 0 (bukan 1.).</p>
<h4>Poin bahasan</h4><p>Domain k in {0, 1, 2, .., m}.</p>
<h4>Definisi &amp; notasi</h4><p>Melewatkan baris k = 0 menyembunyikan informasi p_0 yang paling menentukan kepunahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis semua bilangan bulat berurutan dari 0 sampai jumlah anak maksimum m.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk model pembelahan maksimum 3 anak, kolom k wajib berisi 4 baris: 0, 1, 2, dan 3. Latihan: Apa dampak jika k = 0 dihilangkan padahal p_0 = 0,2? Kunci: Jumlah peluang menjadi 0,8 != 1 dan peluang punah tampak palsu 0.</p>
<h4>Batas Cakupan</h4><p>Desain kolom dasar k mulai dari 0.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju kolom peluang di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Memulai tabel keturunan dari k = 1.</p>
</details>
<details>
<summary><h3>B. Kolom peluang</h3></summary>
<p><strong>Catatan:</strong> Menetapkan kolom p_k, k p_k, dan k^2 p_k disertai baris jumlah total di bagian bawah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat langsung membaca tiga verifikasi kunci dari baris jumlah.</p>
<h4>Poin bahasan</h4><p>sum p_k = 1; sum k p_k = mu; sum k^2 p_k = E[X^2]; sigma^2 = E[X^2] - mu^2.</p>
<h4>Definisi &amp; notasi</h4><p>Uji sum p_k = 1 adalah pengaman wajib sebelum melangkah ke perhitungan q.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi ketiga kolom kali lalu jumlahkan ke baris total.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baris total, pastikan angka pertama tepat 1,0000; bila 0,99 atau 1,01 berarti ada salah ketik atau pembulatan kurang rapi. Latihan: Bila sum k p_k = 1,4 dan sum k^2 p_k = 2,6, berapa sigma^2? Kunci: 2,6 - 1,96 = 0,64 (SD = 0,80.).</p>
<h4>Batas Cakupan</h4><p>Struktur kolom perhitungan momen.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pengisian lengkap di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangkan mu^2 dari sum k^2 p_k saat menghitung sigma^2.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi penuh tabel 4 baris untuk model p_0 = 0,15, p_1 = 0,40, p_2 = 0,30, p_3 = 0,15.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih menurunkan mu, sigma^2, dan persamaan kepunahan langsung dari tabel.</p>
<h4>Poin bahasan</h4><p>Baris k = 0, 1, 2, 3.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap baris dihitung eksak hingga 2-3 desimal lalu dijumlahkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung k p_k dan k^2 p_k per baris dan jumlahkan.</p>
<h4>Contoh &amp; latihan</h4><p>k=0 (p=0,15): kp=0, k^2p=0. k=1 (p=0,40): kp=0,40, k^2p=0,40. k=2 (p=0,30): kp=0,60, k^2p=1,20. k=3 (p=0,15): kp=0,45, k^2p=1,35. Total: sum p = 1,00 | mu = 1,45 | E[X^2] = 2,95 | sigma^2 = 2,95 - 2,1025 = 0,8475. Latihan: Tulis persamaan kepunahan G(s) = s model ini. Kunci: 0,15 + 0,40 s + 0,30 s^2 + 0,15 s^3 = s.</p>
<h4>Batas Cakupan</h4><p>Contoh pengisian penuh tabel 4 baris.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan kolom p_k menjadi 1 lalu lupa mengkalikan k^2 dengan p_k.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi akar persamaan kepunahan Subbab C (0,15 s^3 + 0,30 s^2 - 0,60 s + 0,15 = 0) dengan membagi (s - 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi ketepatan nilai q yang diperoleh.</p>
<h4>Poin bahasan</h4><p>Bagi 0,15 -&gt; s^3 + 2 s^2 - 4 s + 1 = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pemfaktoran (s - 1) menghasilkan s^2 + 3 s - 1 = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rumus kuadrat pada s^2 + 3s - 1 = 0 lalu ambil akar positif di [0, 1).</p>
<h4>Contoh &amp; latihan</h4><p>s = (-3 + sqrt(9 + 4)) / 2 = (-3 + sqrt(13)) / 2 = (-3 + 3,6056) / 2 = 0,3028. Verifikasi: G(0,3028) = 0,15 + 0,1211 + 0,0275 + 0,0042 = 0,3028 (EXACT MATCH.). Latihan: Cek batas bawah q &gt;= p_0. Kunci: 0,3028 &gt;= 0,15 (lolos.).</p>
<h4>Batas Cakupan</h4><p>Verifikasi aljabar tertutup akar kubik tabel.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Salah memilih akar (-3 - sqrt(13))/2 yang bernilai negatif.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa peluang bertahan hidup 1 - q = 0,6972 cukup tinggi karena mu = 1,45 dan sigma^2 = 0,8475 tergolong kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membandingkan nilai eksak 0,6972 dengan hampiran Haldane (2*0,45/0,8475 = 1,06 -&gt; sudah melewati 1, tidak sah.).</p>
<h4>Poin bahasan</h4><p>Eksak: q = 0,3028, bertahan 69,7%.</p>
<h4>Definisi &amp; notasi</h4><p>Pengalaman ini kembali menegaskan mengapa rumus Haldane wajib dibatasi untuk mu dekat 1 saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek juga peluang punah untuk Z_0 = 2 dan Z_0 = 3.</p>
<h4>Contoh &amp; latihan</h4><p>Z_0=1: 30,3%; Z_0=2: 9,2%; Z_0=3: 2,8%. Latihan: Berapa Z_0 minimum agar peluang punah &lt; 1%? Kunci: (0,3028)^4 = 0,0084 (0,84% &lt; 1%) -&gt; minimal Z_0 = 4 individu.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju kesalahan umum percabangan di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju daftar kesalahan umum proses percabangan di Bab 12. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Tetap memakai rumus Haldane pada mu = 1,45.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum percabangan</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membedah tiga kekeliruan paling sering muncul: salah menafsirkan harapan sebagai peluang, lupa akar kepunahan terkecil, dan salah memakai fungsi pembangkit.</p>
<details>
<summary><h3>A. Salah menafsirkan harapan sebagai peluang</h3></summary>
<p><strong>Catatan:</strong> Mengoreksi kekeliruan mengira E[Z_n] = 1,5 berarti 'peluang tidak punah adalah 100%', atau E[Z_n] = 0,8 berarti 'peluang punah 80%'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan besaran rata-rata (tak terbatas di [0, inf)) dari peluang (terbatas di [0, 1]).</p>
<h4>Poin bahasan</h4><p>E[Z_n] in [0, inf) sedangkan P(Z_n = 0) in [0, 1].</p>
<h4>Definisi &amp; notasi</h4><p>Bila mu = 0,8, E[Z_1] = 0,8 tetapi peluang punah akhir q tetap tepat 100% (bukan 80%.).</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan selalu: 'apakah yang ditanya jumlah rata-rata atau peluang kejadian?'</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p_0 = 0,4, p_2 = 0,6: mu = 1,2 (&gt; 1.), namun peluang punah akhir tetap besar yaitu q = 66,7%. Latihan: Berapa E[Z_5] dan P(punah akhir) bila mu = 0,9? Kunci: E[Z_5] = 0,590 individu, namun P(punah akhir) = 100%.</p>
<h4>Batas Cakupan</h4><p>Pemisahan tegas nilai harapan vs peluang kepunahan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju lupa akar persamaan kepunahan di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menafsirkan mu = 0,9 sebagai '90% peluang bertahan hidup'.</p>
</details>
<details>
<summary><h3>B. Lupa akar persamaan kepunahan</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kesalahan berhenti di akar s = 1 (akar trivial) saat mu &gt; 1 atau memilih akar &gt; 1 saat mu &lt; 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca wajib selalu membagi G(s) - s dengan (s - 1) dan memilih akar TERKECIL di dalam [0, 1].</p>
<h4>Poin bahasan</h4><p>q = min{s in [0, 1] : G(s) = s}.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk polinomial derajat 2, akar kedua bisa &gt; 1 (bila mu &lt; 1, dibuang.) atau &lt; 1 (bila mu &gt; 1, inilah q.).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek kedua aturan: (1) q harus in [0, 1]; (2) bila mu &gt; 1, q wajib strictly &lt; 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada p_0 = 0,6, p_2 = 0,4: rumus p_0/p_2 memberi 1,5 (TIDAK SAH sebagai peluang.). Maka jawaban benar adalah q = 1,00. Latihan: Jika ada akar 0,4 dan 1,0 pada mu &gt; 1, mana yang wajib dipilih? Kunci: Akar terkecil q = 0,4.</p>
<h4>Batas Cakupan</h4><p>Audit rentang [0, 1] dan pilihan akar terkecil.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju salah pakai PGF di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menerima nilai q = 1,5 sebagai jawaban akhir.</p>
</details>
<details>
<summary><h3>C. Salah memakai fungsi pembangkit</h3></summary>
<p><strong>Catatan:</strong> Mengoreksi kekeliruan menukar pangkat [G(s)]^2 (dua leluhur di generasi 1) dengan komposisi G(G(s)) (satu leluhur di generasi 2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami tepat perbedaan arti fisik kedua operasi aljabar tersebut.</p>
<h4>Poin bahasan</h4><p>Z_0 = k di generasi 1: [G(s)]^k. Z_0 = 1 di generasi n: G^{(n)}(s) = G(G(..(s))).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Z_0 = k di generasi n, keduanya digabung menjadi [G^{(n)}(s)]^k.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji pada G(s) = 0,4 + 0,6 s^2 di s = 0.</p>
<h4>Contoh &amp; latihan</h4><p>[G(0)]^2 = (0,4)^2 = 0,16 (peluang 2 bakteri sama-sama mati di generasi 1.). G(G(0)) = 0,4 + 0,6(0,16) = 0,496 (peluang 1 bakteri mati paling lambat di generasi 2.). Sangat berbeda. Latihan: Apa rumus peluang 2 bakteri keduanya punah paling lambat di generasi 2? Kunci: [G_2(0)]^2 = (0,496)^2 = 0,2460.</p>
<h4>Batas Cakupan</h4><p>Pembedaan eksak [G(s)]^k vs komposisi G^{(n)}(s).</p>
<h4>Keterkaitan</h4><p>Menuju SOP perbaikan di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menghitung P(Z_2 = 0 | Z_0 = 1) sebagai [G(0)]^2 = 0,16.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menyusun ceklis 4 langkah wajib sebelum menyerahkan hasil setiap analisis proses percabangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi seluruh angka kunci secara cepat dan bebas salah.</p>
<h4>Poin bahasan</h4><p>Ceklis: (1) sum p_k = 1; (2) cek mu vs 1 terlebih dulu; (3) pastikan q in [p_0, 1]; (4) uji substitusi balik G(q) = q.</p>
<h4>Definisi &amp; notasi</h4><p>Uji substitusi balik G(q) = q menangkap hampir semua salah faktorkan atau salah akar kuadrat.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan keempat langkah berurutan pada setiap model baru.</p>
<h4>Contoh &amp; latihan</h4><p>Jika menemukan q = 0,3028 (Bab 11D): cek sum p = 1, mu = 1,45 &gt; 1, 0,3028 in [0,15; 1], dan G(0,3028) = 0,3028 -&gt; LULUS penuh. Latihan: Langkah mana yang langsung membongkar kesalahan jika q &lt; p_0? Kunci: Langkah (3), karena q &gt;= q_1 = p_0 selalu wajib berlaku.</p>
<h4>Batas Cakupan</h4><p>SOP validasi empat langkah proses percabangan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Tidak menjalankan uji substitusi balik G(q) = q.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan empat aturan pencegahan kesalahan beserta contoh pembuktiannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca siap memasuki paket latihan Bab 13 dan 14 dengan percaya diri penuh.</p>
<h4>Poin bahasan</h4><p>Empat pasang (Kesalahan -&gt; Koreksi Baku).</p>
<h4>Definisi &amp; notasi</h4><p>Selalu bedakan q (peluang) dari mu (harapan) dan G^k (banyak leluhur) dari G^{(n)} (banyak generasi).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun ringkasan pendek satu kalimat per poin.</p>
<h4>Contoh &amp; latihan</h4><p>1. E[Z_n] != peluang punah. 2. Bagi (s-1), ambil akar terkecil di [0,1]. 3. Komposisi != pangkat. 4. Wajib uji p_0 &lt;= q &lt;= 1 dan G(q) = q. Latihan: Bila mu = 0,95 dan Z_0 = 100, berapa nilai q akhirnya? Kunci: q = 1,00 (meski butuh waktu cukup lama, akhirnya tetap punah.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju latihan harapan generasi di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju paket latihan harapan generasi di Bab 13. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menyangka Z_0 = 100 bisa menyelamatkan proses subkritis mu = 0,95 dari kepunahan akhir.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan harapan generasi</h2></summary>
<p><strong>Catatan:</strong> Bab 13 menyediakan latihan menghitung E[Z_n] dan Var(Z_n) untuk proses dua keturunan, tiga keturunan, soal campuran, dan pembahasan.</p>
<details>
<summary><h3>A. Soal dua keturunan</h3></summary>
<p><strong>Catatan:</strong> Menghitung E[Z_4] dan Var(Z_4) untuk Z_0 = 2 dengan p_0 = 0,3, p_2 = 0,7.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih mengalikan rumus Z_0 = 1 dengan Z_0 = 2.</p>
<h4>Poin bahasan</h4><p>mu = 1,4; E[X^2] = 4(0,7) = 2,8; sigma^2 = 2,8 - 1,96 = 0,84.</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan pada distribusi dua titik {0, 2}, sigma^2 = 4 p_0 p_2 = 4(0,3)(0,7) = 0,84.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[Z_4] = 2 * (1,4)^4 dan Var(Z_4) = 2 * sigma^2 * mu^3 * (mu^4 - 1) / (mu - 1).</p>
<h4>Contoh &amp; latihan</h4><p>mu^3 = 2,744; mu^4 = 3,8416. E[Z_4] = 2(3,8416) = 7,683. Var(Z_4) = 2(0,84)(2,744)(2,8416/0,4) = 4,6099(7,104) = 32,75 (SD ≈ 5,72). Latihan: Hitung E[Z_4] bila p_0 = 0,5, p_2 = 0,5 (mu = 1). Kunci: Tetap tepat 2,00 (Var = 2 * 4 * 1 = 8,00).</p>
<h4>Batas Cakupan</h4><p>Latihan momen generasi ke-4 dengan Z_0 = 2.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju soal tiga keturunan di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan faktor Z_0 = 2 pada Var(Z_4).</p>
</details>
<details>
<summary><h3>B. Soal tiga keturunan</h3></summary>
<p><strong>Catatan:</strong> Menghitung mu, sigma^2, dan E[Z_3] untuk X ~ Bin(3, 0,5) (Z_0 = 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil memakai rumus momen Binomial m p dan m p (1 - p).</p>
<h4>Poin bahasan</h4><p>mu = 3(0,5) = 1,5; sigma^2 = 3(0,25) = 0,75.</p>
<h4>Definisi &amp; notasi</h4><p>Bin(3, 0,5) memiliki sebaran simetris {0 (1/8), 1 (3/8), 2 (3/8), 3 (1/8)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[Z_3] = (1,5)^3 dan Var(Z_3) = 0,75 * (1,5)^2 * ((1,5)^3 - 1) / 0,5.</p>
<h4>Contoh &amp; latihan</h4><p>E[Z_3] = 3,375 individu. Var(Z_3) = 0,75 * 2,25 * (2,375 / 0,5) = 1,6875 * 4,75 = 8,016 (SD ≈ 2,83). Latihan: Berapa E[Z_2] dan Var(Z_2)? Kunci: E = 2,25; Var = 0,75 * 1,5 * (1,25/0,5) = 2,8125.</p>
<h4>Batas Cakupan</h4><p>Latihan tiga keturunan Binomial.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung sigma^2 = 3(0,5) = 1,5 (lupa mengalikan (1 - p) = 0,5).</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Membandingkan E[Z_5] dan status punah akhir untuk tiga model: A (Bin(2, 0,4)), B (Geom0(0,5)), dan C (Poisson(1,5)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca langsung mengklasifikasi ketiga model dari nilai mu.</p>
<h4>Poin bahasan</h4><p>A: mu = 0,8. B: mu = (1 - 0,5)/0,5 = 1,0. C: mu = 1,5.</p>
<h4>Definisi &amp; notasi</h4><p>Hanya Model C yang berpeluang bertahan hidup abadi (q &lt; 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[Z_5] = mu^5 (Z_0 = 1) untuk ketiganya.</p>
<h4>Contoh &amp; latihan</h4><p>A: E[Z_5] = 0,328 (q = 1). B: E[Z_5] = 1,000 (q = 1). C: E[Z_5] = 7,594 (q ≈ 0,417). Latihan: Mana yang memiliki varians satu generasi sigma^2 terbesar di antara A, B, dan C? Kunci: A: 0,48; B: 0,5/0,25 = 2,00; C: 1,50 -&gt; Model B (sigma^2 = 2,00) terbesar.</p>
<h4>Batas Cakupan</h4><p>Perbandingan campuran tiga kelas distribusi.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menjawab Model B memiliki peluang bertahan &gt; 0 karena mu = 1.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali Var(Z_2) = 2,8125 pada Subbab 13B memakai rumus hukum varian total langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan rumus tertutup cocok 100% dengan Var(Z_2) = E[Var(Z_2|Z_1)] + Var(E[Z_2|Z_1]).</p>
<h4>Poin bahasan</h4><p>Var(Z_2) = sigma^2 * mu + mu^2 * sigma^2.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk dua suku ini sangat mudah dicek langsung tanpa menghafal rumus deret geometri.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi mu = 1,5 dan sigma^2 = 0,75.</p>
<h4>Contoh &amp; latihan</h4><p>Suku 1: 0,75 * 1,5 = 1,125. Suku 2: 2,25 * 0,75 = 1,6875. Jumlah: 1,125 + 1,6875 = 2,8125 (EXACT MATCH dengan Subbab 13B.). Latihan: Cek juga bentuk 2 suku untuk Var(Z_2) pada mu = 1, sigma^2 = 0,5. Kunci: 0,5(1) + 1(0,5) = 1,0 = 2 * 0,5.</p>
<h4>Batas Cakupan</h4><p>Audit silang via hukum varian total langsung.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menghilangkan suku pertama E[Var(Z_2 | Z_1)] saat menghitung Var(Z_2).</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan E[Z_2] dan Var(Z_2) pada kasus subkritis p_0 = 0,6, p_1 = 0,3, p_2 = 0,1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih memakai bentuk dua suku pada mu &lt; 1.</p>
<h4>Poin bahasan</h4><p>mu = 0,3 + 0,2 = 0,5; E[X^2] = 0,3 + 0,4 = 0,7; sigma^2 = 0,7 - 0,25 = 0,45.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kasus subkritis, baik E[Z_n] maupun Var(Z_n) menyusut cepat menuju nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E[Z_2] = 0,25 dan Var(Z_2) = 0,45(0,5) + 0,25(0,45).</p>
<h4>Contoh &amp; latihan</h4><p>Var(Z_2) = 0,225 + 0,1125 = 0,3375 (sudah turun dari 0,45 di generasi 1.). Latihan: Berapa E[Z_5] untuk model ini (Z_0 = 1)? Kunci: (0,5)^5 = 1/32 = 0,03125.</p>
<h4>Batas Cakupan</h4><p>Latihan momen pada proses subkritis.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab F. Sumber: Athreya &amp; Ney (1972), Ch. I.</p>
<h4>Kesalahan umum</h4><p>Mengira Var(Z_n) selalu naik seiring bertambahnya generasi n.</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa nilai batas atas peluang bertahan P(Z_2 &gt;= 1) &lt;= 0,25 pada Subbab 13E dan membandingkannya dengan q_2 eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan bahwa batas Markov selalu lebih besar dari nilai eksak 1 - q_2.</p>
<h4>Poin bahasan</h4><p>q_1 = 0,6; q_2 = 0,6 + 0,3(0,6) + 0,1(0,36) = 0,6 + 0,18 + 0,036 = 0,816.</p>
<h4>Definisi &amp; notasi</h4><p>Maka peluang bertahan eksak 1 - q_2 = 0,184, tepat berada di bawah batas Markov 0,25.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan 0,184 terhadap E[Z_2] = 0,25.</p>
<h4>Contoh &amp; latihan</h4><p>0,184 &lt;= 0,25 (cocok.). Latihan: Berapa nilai peluang punah akhir q untuk model subkritis ini? Kunci: q = 1,00 (karena mu = 0,5 &lt; 1).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju latihan kepunahan di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju paket latihan kepunahan di Bab 14. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menyamakan batas Markov 0,25 dengan peluang bertahan eksak 0,184.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan kepunahan</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyediakan latihan menyelesaikan q untuk sebaran sederhana, maks 2 keturunan, soal campuran, dan pembahasan uji balik.</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Dua soal menentukan q untuk p_0 = 0,2, p_2 = 0,8 dan p_0 = 0,3, p_3 = 0,7.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih pada polinomial biner dan kubik.</p>
<h4>Poin bahasan</h4><p>Soal 1: mu = 1,6 -&gt; q = 0,2/0,8. Soal 2: 0,7 s^3 - s + 0,3 = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Soal 2, (s - 1) membagi habis polinomial sehingga turun menjadi 7 s^2 + 7 s - 3 = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan kedua persamaan lalu cek q in [p_0, 1].</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: q = 0,25 (25%.). Soal 2: 7 s^2 + 7 s - 3 = 0 -&gt; s = (-7 + sqrt(49 + 84)) / 14 = (-7 + sqrt(133)) / 14 ≈ (-7 + 11,533)/14 = 0,3238. Latihan: Uji balik q = 0,3238 pada 0,3 + 0,7 q^3. Kunci: 0,3 + 0,7(0,03395) = 0,3238 (eksak cocok.).</p>
<h4>Batas Cakupan</h4><p>Latihan kepunahan derajat 2 dan derajat 3.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal maks 2 keturunan di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Salah memfaktorkan 0,7 s^3 - s + 0,3.</p>
</details>
<details>
<summary><h3>B. Soal dengan keturunan maksimum dua</h3></summary>
<p><strong>Catatan:</strong> Menghitung q untuk p = [0,1; 0,6; 0,3] dan p = [0,35; 0,40; 0,25] secara instan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menggunakan aturan cepat mu = 1 + (p_2 - p_0) dan q = min(1, p_0 / p_2).</p>
<h4>Poin bahasan</h4><p>Model 1: p_2 = 0,3 &gt; p_0 = 0,1. Model 2: p_2 = 0,25 &lt; p_0 = 0,35.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan p_0 / p_2 langsung menyelesaikan setiap model {0, 1, 2} dalam satu langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan mu dan q kedua model lalu uji q^2 untuk Z_0 = 2.</p>
<h4>Contoh &amp; latihan</h4><p>Model 1: mu = 1,2, q = 0,1/0,3 = 1/3 ≈ 33,3% (Z_0=2 -&gt; 11,1%). Model 2: mu = 0,9 &lt; 1 -&gt; q = 100% (Z_0=2 tetap 100%.). Latihan: Bila p_0 = 0,25 dan p_2 = 0,25 (p_1 = 0,50), berapa q? Kunci: Kritis (mu = 1) -&gt; q = 100%.</p>
<h4>Batas Cakupan</h4><p>Latihan cepat rumus q = min(1, p_0/p_2).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menghitung q = 0,35/0,25 = 1,4 pada Model 2.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menghitung q untuk distribusi Geometri0(p = 0,4): P(X = k) = 0,4 * (0,6)^k untuk k = 0, 1, 2, ..</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai PGF G(s) = p / (1 - (1 - p)s) untuk memperoleh akar tertutup q = p / (1 - p).</p>
<h4>Poin bahasan</h4><p>s = p / (1 - (1 - p) s) -&gt; (1 - p) s^2 - s + p = 0 -&gt; (s - 1)((1 - p) s - p) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Karena mu = (1 - p)/p, untuk p &lt; 0,5 berlaku mu &gt; 1 dan q = p / (1 - p) = 1 / mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi p = 0,4 ke rumus q = p / (1 - p).</p>
<h4>Contoh &amp; latihan</h4><p>mu = 0,6 / 0,4 = 1,5 &gt; 1 -&gt; q = 0,4 / 0,6 = 2/3 ≈ 66,7%. Latihan: Berapa q bila p = 0,6 (mu = 0,4/0,6 = 0,67 &lt; 1)? Kunci: q = 1,00.</p>
<h4>Batas Cakupan</h4><p>Rumus tertutup q = min(1, p/(1 - p)) untuk Geom0.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira Geom0 memiliki q = p (lupa penyebut 1 - p).</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali bahwa untuk Soal 14A-2 (0,3 + 0,7 s^3 = s), terdapat satu akar negatif yang wajib dibuang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melengkapi uji ketiga akar polinomial kubik.</p>
<h4>Poin bahasan</h4><p>7 s^2 + 7 s - 3 = 0 -&gt; s_1 ≈ +0,3238; s_2 ≈ -1,3238.</p>
<h4>Definisi &amp; notasi</h4><p>Dari s_1, s_2, dan s_3 = 1, hanya s_1 = 0,3238 yang merupakan akar terkecil di [0, 1].</p>
<h4>Rumus &amp; prosedur</h4><p>Uji jumlah akar s_1 + s_2 = -1 dan kali s_1 * s_2 = -3/7 (teorema Vieta).</p>
<h4>Contoh &amp; latihan</h4><p>0,3238 + (-1,3238) = -1,0000 (eksak.). 0,3238 * (-1,3238) = -0,4286 = -3/7 (eksak.). Latihan: Mengapa q tidak mungkin negatif atau &gt; 1? Kunci: Karena q menyatakan sebuah probabilitas.</p>
<h4>Batas Cakupan</h4><p>Uji Vieta untuk akar kuadratik sisa.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Tidak menjalankan cek Vieta saat menghitung akar kuadratik.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Membandingkan ketiga nilai q di Bab 14 (0,25; 0,324; 0,667) terhadap batas bawah p_0 masing-masing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan syarat mutlak p_0 &lt;= q &lt;= 1 selalu terpenuhi.</p>
<h4>Poin bahasan</h4><p>Cek p_0 &lt;= q pada ketiga model.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih q - p_0 menunjukkan peluang punah pada generasi ke-2 dan seterusnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan p_0 dari q untuk ketiga model.</p>
<h4>Contoh &amp; latihan</h4><p>14A-1: q=0,25 &gt;= p_0=0,20 (selisih +0,05). 14A-2: q=0,324 &gt;= p_0=0,30 (selisih +0,024). 14C: q=0,667 &gt;= p_0=0,40 (selisih +0,267.). Latihan: Mengapa selisih q - p_0 paling besar pada 14C (Geom0)? Kunci: Karena varians keturunan Geom0 paling besar sehingga banyak garis punah lambat di generasi lanjut.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju soal cerita populasi serangga di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju soal cerita penyebaran populasi serangga di Bab 15. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan makna selisih q - p_0.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita penyebaran populasi serangga</h2></summary>
<p><strong>Catatan:</strong> Bab 15 menerapkan proses percabangan pada ekologi invasi: menghitung peluang serangga hama punah sendiri vs membentuk koloni besar.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak data pengamatan 100 serangga betina awal: 25 tidak menghasilkan keturunan betina (k=0), 30 menghasilkan 1 (k=1), dan 45 menghasilkan 2 (k=2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah frekuensi sampel menjadi peluang empiris p_0, p_1, p_2.</p>
<h4>Poin bahasan</h4><p>p_0 = 25/100 = 0,25; p_1 = 30/100 = 0,30; p_2 = 45/100 = 0,45.</p>
<h4>Definisi &amp; notasi</h4><p>Data survei awal menentukan apakah koloni invasif bersifat superkritis atau akan punah sendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu = p_1 + 2 p_2 dan bandingkan p_2 terhadap p_0.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 0,30 + 2(0,45) = 1,20 (&gt; 1, superkritis.). Karena p_2 = 0,45 &gt; p_0 = 0,25, spesies ini berpotensi membentuk wabah. Latihan: Jika tiba 5 serangga betina sekaligus di pelabuhan, berapa Z_0? Kunci: Z_0 = 5.</p>
<h4>Batas Cakupan</h4><p>Ekstraksi data empiris ekologi serangga.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju perhitungan di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Melupakan uji sum p_k = 1 setelah menghitung frekuensi.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang punah q (untuk 1 serangga), q^5 (untuk 5 serangga tiba), dan ukuran harapan generasi ke-5 E[Z_5].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menggabungkan seluruh rumus pokok Buku 27 dalam satu kasus nyata.</p>
<h4>Poin bahasan</h4><p>q = p_0 / p_2; P(punah | Z_0 = 5) = q^5; E[Z_5] = 5 * mu^5.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin banyak serangga pendiri Z_0, semakin kecil peluang koloni punah secara alami.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung q = 0,25 / 0,45 = 5/9 ≈ 0,5556, lalu q^5 dan 5 * (1,2)^5.</p>
<h4>Contoh &amp; latihan</h4><p>q = 0,5556 (55,6% punah sendiri bila cuma 1 serangga.). Untuk Z_0 = 5: q^5 = (0,5556)^5 ≈ 0,0529 (hanya 5,3% punah -&gt; 94,7% berhasil menjadi wabah.). E[Z_5] = 5 * (2,488) = 12,44 serangga betina. Latihan: Berapa peluang bertahan bila cuma 2 serangga betina masuk? Kunci: 1 - (5/9)^2 = 1 - 0,3086 = 69,1%.</p>
<h4>Batas Cakupan</h4><p>Perhitungan peluang wabah dan ukuran generasi ke-5.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira karena q = 55,6%, 5 serangga juga tetap punya risiko punah &gt; 50%.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan rekomendasi karantina: pencegahan dini (menjaga Z_0 &lt;= 1) dan penurunan keberhasilan reproduksi sebesar &gt;= 17% (agar mu &lt;= 1) wajib dilakukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghitung ambang penurunan mu dari 1,20 ke &lt;= 1,00 memakai f_v = 1 - 1/1,20 = 16,7%.</p>
<h4>Poin bahasan</h4><p>f_v &gt;= 1 - 1 / 1,20 = 1/6 ≈ 16,7%.</p>
<h4>Definisi &amp; notasi</h4><p>Dua strategi saling melengkapi: kurangi masuknya serangga baru (Z_0 kecil) DAN tekan tingkat reproduksi di bawah 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan dampak memangkas Z_0 (5 -&gt; 1) terhadap dampak menekan mu (1,20 -&gt; 0,95).</p>
<h4>Contoh &amp; latihan</h4><p>Memangkas Z_0 dari 5 ke 1 menaikkan peluang punah alami dari 5,3% ke 55,6%. Menekan mu dari 1,20 ke 0,95 menaikkan peluang punah akhir menjadi 100%. Latihan: Mengapa menekan mu di bawah 1 lebih kuat dalam jangka panjang? Kunci: Karena ia mengubah sifat proses menjadi subkritis (kepunahan pasti terjamin).</p>
<h4>Batas Cakupan</h4><p>Evaluasi strategi karantina vs pengendalian reproduksi.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Hanya memfokuskan kebijakan pada Z_0 kecil tanpa menekan mu.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa batas asumsi model tanpa batas sumber daya (Galton-Watson ideal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyadari bahwa pertumbuhan eksponensial E[Z_n] = 5(1,2)^n tidak bisa berlanjut tanpa batas ketika ruang/makanan habis.</p>
<h4>Poin bahasan</h4><p>Model Galton-Watson paling akurat di fase awal invasi (Z_n &lt;&lt; daya dukung K).</p>
<h4>Definisi &amp; notasi</h4><p>Setelah populasi besar, model perlu beralih ke dinamika logistik (Buku 25 Persamaan Diferensial).</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai bahwa q = 5,3% sah untuk peluang gagal di fase awal invasi.</p>
<h4>Contoh &amp; latihan</h4><p>Karena kepunahan acak hampir selalu terjadi saat jumlah serangga masih sedikit (Z_n &lt; 20), asumsi tanpa batas sumber daya justru sangat sah untuk menaksir peluang gagal invasi. Latihan: Mengapa fase awal invasi cocok dimodelkan oleh Galton-Watson? Kunci: Karena saat Z_n kecil, ketersediaan makanan masih sangat melimpah dibanding jumlah individu.</p>
<h4>Batas Cakupan</h4><p>Batas asumsi kepadatan tak terbatas.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Memakai E[Z_100] = 5(1,2)^{100} sebagai prediksi jumlah serangga nyata di sebuah pulau kecil.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan studi serangga: p | mu | q (Z_0=1) | q^5 (Z_0=5) | f_v ambang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki laporan ringkas ekologi percabangan.</p>
<h4>Poin bahasan</h4><p>Lima indikator utama.</p>
<h4>Definisi &amp; notasi</h4><p>Angka 5,3% vs 55,6% menunjukkan pentingnya deteksi dini di pintu masuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun ringkasan dalam satu baris padat.</p>
<h4>Contoh &amp; latihan</h4><p>p=[0,25;0,30;0,45] | mu=1,20 | q=55,6% | q^5=5,3% | f_v&gt;=16,7%. Latihan: Hitung peluang punah jika Z_0 = 3. Kunci: (0,5556)^3 = 17,1%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju penaksiran peluang punah di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju teknik menaksir peluang punah di Bab 16. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Melupakan syarat f_v &gt;= 16,7% sebagai ambang keberhasilan pengendalian.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir peluang punah</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mengajarkan cara mengapit peluang punah q secara ketat (q_n &lt;= q &lt;= batas atas) ketika persamaan G(s) = s berderajat tinggi atau transendental.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Mengapit q untuk X ~ Poisson(1,5) memakai batas bawah iterasi q_n dan taksiran Haldane.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mempersempit selang lokasi q dalam 4 iterasi saja.</p>
<h4>Poin bahasan</h4><p>q_0 = 0; q_{n+1} = e^{1,5 (q_n - 1)}.</p>
<h4>Definisi &amp; notasi</h4><p>Karena q_n naik monoton dari bawah menuju q, nilai q_n SELALU merupakan batas bawah sah q_n &lt;= q.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung q_1 sampai q_5 dan bandingkan dengan nilai eksak q = 0,4172.</p>
<h4>Contoh &amp; latihan</h4><p>q_1 = e^{-1,5} = 0,2231; q_2 = e^{-1,1653} = 0,3118; q_3 = e^{-1,0322} = 0,3562; q_4 = e^{-0,9657} = 0,3807; q_5 = e^{-0,9290} = 0,3950. Seluruhnya selalu &lt;= 0,4172. Latihan: Uji apakah s = 0,45 merupakan batas atas sah? Kunci: G(0,45) = e^{1,5(-0,55)} = e^{-0,825} = 0,4382 &lt; 0,45 -&gt; YA, karena G(s) &lt; s berarti s &gt; q.</p>
<h4>Batas Cakupan</h4><p>Metode apit (bracketing) q lewat tanda G(s) - s.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju pemeriksaan kewajaran di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira iterasi q_5 = 0,3950 bisa sedikit di atas nilai eksak (padahal selalu dari bawah.).</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi aturan tanda G(s) - s: di s &lt; q berlaku G(s) &gt; s; di q &lt; s &lt; 1 berlaku G(s) &lt; s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki uji instan untuk memeriksa apakah suatu angka tebakan terlalu kecil atau terlalu besar.</p>
<h4>Poin bahasan</h4><p>s &lt; q &lt;=&gt; G(s) &gt; s; q &lt; s &lt; 1 &lt;=&gt; G(s) &lt; s.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan tanda ini berasal langsung dari kecembungan G(s) dan fakta G(0) &gt; 0, G(1) = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji s = 0,40 dan s = 0,45 pada Poisson(1,5).</p>
<h4>Contoh &amp; latihan</h4><p>Di s = 0,40: G(0,40) = e^{-0,9} = 0,4066 &gt; 0,40 -&gt; terlalu kecil (q &gt; 0,40.). Di s = 0,45: G(0,45) = 0,4382 &lt; 0,45 -&gt; terlalu besar (q &lt; 0,45.). Jadi 0,40 &lt; q &lt; 0,45. Latihan: Ujilah titik tengah s = 0,42. Kunci: G(0,42) = e^{-0,87} = 0,4190 &lt; 0,42 -&gt; maka 0,40 &lt; q &lt; 0,42.</p>
<h4>Batas Cakupan</h4><p>Uji biseksi cepat lokasi q.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Terbalik membaca G(0,42) &lt; 0,42 sebagai tanda q &gt; 0,42.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan keunggulan metode biseksi dibanding iterasi titik tetap lambat ketika mu sangat dekat dengan 1 (misal mu = 1,05).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memilih alat numerik paling cepat sesuai posisi mu terhadap 1.</p>
<h4>Poin bahasan</h4><p>Dekat mu = 1: iterasi titik tetap sangat lambat (turunan G'(q) ≈ 1). Biseksi memotong lebar selang tepat setengah tiap langkah.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam 10 langkah biseksi, lebar selang selalu menyusut 2^{10} = 1.024 kali lipat.</p>
<h4>Rumus &amp; prosedur</h4><p>Rekomendasikan: pakai Haldane untuk tebakan awal, lalu biseksi untuk 2-3 desimal presisi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Poisson(1,05): Haldane memberi 1 - q ≈ 2(0,05)/1,05 = 0,095 -&gt; tebak q ≈ 0,905. Uji biseksi di [0,88; 0,92] langsung mengunci q ≈ 0,906 dalam 2 langkah. Latihan: Berapa banyak langkah biseksi untuk menyusutkan selang [0,40; 0,42] menjadi &lt; 0,001? Kunci: 0,02 / 2^k &lt; 0,001 -&gt; 2^k &gt; 20 -&gt; k = 5 langkah.</p>
<h4>Batas Cakupan</h4><p>Pemilihan metode numerik (Haldane + biseksi).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Memakai iterasi titik tetap dari q_0 = 0 untuk mu = 1,05 (butuh ratusan iterasi.).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel uji apit untuk Poisson(1,5): s | G(s) | Tanda G(s)-s | Kesimpulan Posisi q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mendokumentasikan bukti pengapitan q secara transparan.</p>
<h4>Poin bahasan</h4><p>Empat kolom tabel biseksi.</p>
<h4>Definisi &amp; notasi</h4><p>Mencantumkan baris batas bawah (+) dan batas atas (-) membuktikan lokasi eksak q tanpa keraguan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis baris untuk s = 0,40; 0,42; dan 0,45.</p>
<h4>Contoh &amp; latihan</h4><p>0,40 | 0,4066 | + | q &gt; 0,40. 0,42 | 0,4190 | - | q &lt; 0,42. 0,45 | 0,4382 | - | q &lt; 0,45. Latihan: Apa simpulan akhir bila kita hanya punya ketiga baris itu? Kunci: 0,40 &lt; q &lt; 0,42 (titik tengah 0,41 +/- 0,01).</p>
<h4>Batas Cakupan</h4><p>Format catatan bukti pengapitan biseksi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan menyusun keturunan di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Melupakan kolom tanda G(s) - s.</p>
</details>
<details>
<summary><h3>E. Latihan menyusun keturunan</h3></summary>
<p><strong>Catatan:</strong> Melatih 1 langkah biseksi untuk Poisson(2,0) pada selang awal [0,18; 0,22].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil mengevaluasi e^{2(s - 1)} pada titik tengah s = 0,20.</p>
<h4>Poin bahasan</h4><p>Titik tengah s = 0,20 -&gt; G(0,20) = e^{2(-0,80)} = e^{-1,60}.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai e^{-1,60} ≈ 0,2019 &gt; 0,20.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan selang baru yang lebih sempit sesudah mengevaluasi s = 0,20.</p>
<h4>Contoh &amp; latihan</h4><p>Karena G(0,20) = 0,2019 &gt; 0,20, maka q &gt; 0,20 -&gt; selang menyempit menjadi [0,20; 0,22]. Latihan: Uji titik tengah s = 0,21 (e^{-1,58} ≈ 0,2060). Kunci: 0,2060 &lt; 0,21 -&gt; q &lt; 0,21, sehingga selang mengunci di [0,20; 0,21] (eksak 0,2032.).</p>
<h4>Batas Cakupan</h4><p>Latihan biseksi langsung pada Poisson(2,0).</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab F. Sumber: Athreya &amp; Ney (1972), Ch. I.</p>
<h4>Kesalahan umum</h4><p>Salah membuang paruh kanan [0,20; 0,22] padahal G(0,20) &gt; 0,20.</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa seluruh batas apit q untuk Poisson(2) tetap jauh di atas p_0 = e^{-2} ≈ 0,1353.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada kesalahan hitung eksponensial.</p>
<h4>Poin bahasan</h4><p>p_0 = 0,1353 &lt;= 0,20 &lt; q &lt; 0,21.</p>
<h4>Definisi &amp; notasi</h4><p>Kesesuaian p_0 &lt;= q mengonfirmasi kebenaran logika uji apit.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan batas bawah biseksi terhadap p_0.</p>
<h4>Contoh &amp; latihan</h4><p>0,20 &gt; 0,1353 (lolos.). Latihan: Bila mu = 4 pada Poisson(4), berapa nilai p_0 = e^{-4}? Kunci: 0,0183 (sehingga q pasti amat kecil di atas 1,83%, tepatnya ≈ 0,0198.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju percabangan dan pengendalian populasi di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju strategi pengendalian populasi di Bab 17. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Tidak membandingkan hasil akhir q terhadap nilai p_0.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Percabangan dan pengendalian populasi</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menjelaskan penggunaan parameter mu dan q untuk merancang kebijakan konservasi (menaikkan mu &amp; Z_0) maupun pengendalian hama/wabah (menekan mu &lt;= 1).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua strategi konservasi spesies langka (saat ini p_0 = 0,4, p_2 = 0,6; mu = 1,2; q = 2/3): (1) tambah jumlah pelepasliaran Z_0 dari 1 ke 4; (2) perbaiki habitat sehingga p_0 = 0,2, p_2 = 0,8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan peluang sukses bertahan hidup kedua strategi.</p>
<h4>Poin bahasan</h4><p>Strategi 1: 1 - (2/3)^4. Strategi 2: q_baru = 0,2/0,8 = 0,25 -&gt; 1 - 0,25 = 0,75.</p>
<h4>Definisi &amp; notasi</h4><p>Membandingkan angka konkret membantu mengalokasikan anggaran konservasi secara tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung peluang bertahan hidup untuk Strategi 1, Strategi 2, dan gabungannya (Z_0 = 2 di habitat baru).</p>
<h4>Contoh &amp; latihan</h4><p>Awal (Z_0=1, habitat lama): bertahan 33,3%. Strategi 1 (Z_0=4, lama): 1 - 16/81 = 80,2%. Strategi 2 (Z_0=1, baru): 75,0%. Gabungan (Z_0=2, baru): 1 - 0,0625 = 93,8%. Latihan: Berapa Z_0 minimum di habitat baru agar peluang punah &lt; 1%? Kunci: (0,25)^4 = 0,39% &lt; 1% -&gt; cukup 4 individu saja (di habitat lama butuh 12 individu.).</p>
<h4>Batas Cakupan</h4><p>Analisis efektivitas dua tuas konservasi (Z_0 vs mu).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira melepas 4 individu saja di habitat buruk (mu &lt; 1) dapat menyelamatkan spesies.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi mengapa Strategi 1 (tambah Z_0) sama sekali gagal dalam jangka panjang bila habitat memburuk menjadi mu &lt;= 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa q = 1 memaksa q^{Z_0} = 1^{Z_0} = 1 untuk Z_0 berapa pun.</p>
<h4>Poin bahasan</h4><p>Jika mu &lt;= 1: 1^{1000} = 1 (tetap punah 100%.).</p>
<h4>Definisi &amp; notasi</h4><p>Perbaikan kualitas habitat (mengangkat mu &gt; 1) adalah syarat mutlak sebelum pelepasliaran besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek Z_0 = 100 pada p_0 = 0,55, p_2 = 0,45 (mu = 0,9).</p>
<h4>Contoh &amp; latihan</h4><p>Peluang punah akhir tetap 100%. E[Z_50] = 100(0,9)^{50} = 0,515 individu. Latihan: Apa urutan kerja yang benar dalam program konservasi spesies? Kunci: (1) perbaiki habitat hingga mu &gt; 1, (2) baru lakukan pelepasliaran Z_0 yang cukup.</p>
<h4>Batas Cakupan</h4><p>Syarat mutlak mu &gt; 1 sebelum menambah Z_0.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Melepas ribuan hewan ke habitat subkritis (mu &lt; 1) tanpa memperbaiki lingkungannya.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan prinsip simetris untuk pengendalian hama/penyakit: pangkas mu &lt;= 1 terlebih dulu (karantina/vaksin) untuk menjamin kepunahan pasti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengerti mengapa pada wabah superkritis, isolasi dini sangat menentukan sebelum Z_n tumbuh besar.</p>
<h4>Poin bahasan</h4><p>Bila mu = 2, isolasi saat Z_0 = 1 masih memiliki peluang punah acak q = 0,20 (Poisson); saat Z_0 = 10 peluang punah acak jatuh ke 10^{-7}.</p>
<h4>Definisi &amp; notasi</h4><p>Satu kali lepas ke 10 kasus awal langsung melenyapkan bantuan keberuntungan stokastik.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan q^1 vs q^{10} untuk q = 0,20.</p>
<h4>Contoh &amp; latihan</h4><p>Z_0=1: punah alami 20%. Z_0=5: 0,032%. Z_0=10: 0,00001%. Latihan: Mengapa respon cepat saat kasus masih 1-2 sangat bernilai tinggi? Kunci: Karena peluang padam alami masih besar dan biaya intervensi jauh lebih murah.</p>
<h4>Batas Cakupan</h4><p>Prinsip simetris pengendalian wabah vs konservasi.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menunggu jumlah kasus besar baru bertindak menurunkan mu.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel dua tuas kebijakan: Tuas Z_0 | Tuas mu | Efektif jika mu &lt; 1? | Dampak Jangka Panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki kerangka pengambilan keputusan populasi yang utuh.</p>
<h4>Poin bahasan</h4><p>Dua baris perbandingan dua tuas.</p>
<h4>Definisi &amp; notasi</h4><p>Kolom 'Efektif jika mu &lt; 1?' langsung menegaskan keunggulan struktural tuas mu.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keempat kolom untuk Tuas Z_0 dan Tuas mu.</p>
<h4>Contoh &amp; latihan</h4><p>Tuas Z_0: menaikkan/menurunkan jumlah awal | tidak mengubah q=1 saat mu&lt;=1 | menunda waktu atau menurunkan risiko pangkat q^{Z_0}. Tuas mu: mengubah laju reproduksi | wajib untuk melintasi ambang 1 | menentukan apakah kepunahan pasti atau tidak. Latihan: Jika tujuan memberantas hama, arah perubahan apa yang dibutuhkan pada mu? Kunci: Tekan mu menjadi &lt;= 1.</p>
<h4>Batas Cakupan</h4><p>Kerangka keputusan dua tuas (Z_0 vs mu).</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menyamakan efektivitas dua tuas pada rezim mu &lt;= 1.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi angka Z_0 minimum 12 individu di habitat lama (q = 2/3) pada Subbab 17A untuk target risiko punah &lt; 1%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih memakai rumus Z_0 &gt;= ln(1/alpha) / ln(1/q).</p>
<h4>Poin bahasan</h4><p>alpha = 0,01 -&gt; ln(100) = 4,6052; ln(1,5) = 0,4055.</p>
<h4>Definisi &amp; notasi</h4><p>Hitung ceil(4,6052 / 0,4055) dan uji balik (2/3)^{12}.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi kedua logaritma dan bulatkan ke atas.</p>
<h4>Contoh &amp; latihan</h4><p>4,6052 / 0,4055 = 11,36 -&gt; bulatkan ke atas menjadi Z_0 = 12 individu. Cek balik: (2/3)^{12} = 0,0077 (0,77% &lt; 1%.). Latihan: Cek apakah Z_0 = 11 masih gagal? Kunci: (2/3)^{11} = 0,0116 (1,16% &gt; 1%, belum lolos.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus penyebaran berita berantai di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus terpadu penyebaran berita berantai di Bab 18. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Membulatkan 11,36 ke bawah menjadi 11.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus penyebaran berita berantai</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menerapkan seluruh konsep percabangan satu jenis pada kajian kasus nyata: penyebaran pesan berantai di media sosial dari satu pengunggah awal hingga peluang viral.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Membaca data sebaran penerusan ulang (share) dari 200 pengguna: 60 tidak meneruskan (k=0), 60 meneruskan ke 1 teman (k=1), dan 80 meneruskan ke 2 teman (k=2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonversi frekuensi sampel menjadi p_0, p_1, p_2 lalu menghitung mu dan sigma^2.</p>
<h4>Poin bahasan</h4><p>p_0 = 60/200 = 0,30; p_1 = 60/200 = 0,30; p_2 = 80/200 = 0,40.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam kajian ini, 'punah' berarti rantai berhenti menyebar, sedangkan 'tidak punah' berarti berita menjadi viral.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung mu = p_1 + 2 p_2 dan status superkritisnya.</p>
<h4>Contoh &amp; latihan</h4><p>mu = 0,30 + 2(0,40) = 1,10 (&gt; 1, berpotensi viral.). E[X^2] = 0,30 + 4(0,40) = 1,90; sigma^2 = 1,90 - 1,21 = 0,69. Latihan: Jika p_2 = 0,40 dan p_0 = 0,30, apa langsung kesimpulan kualitatifnya? Kunci: Karena p_2 &gt; p_0, rantai berpotensi viral (q &lt; 1).</p>
<h4>Batas Cakupan</h4><p>Ekstraksi data sebaran penerusan ulang berita.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju perhitungan lengkap di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengira 'berhenti di generasi ke-1' saja sama dengan total peluang tidak viral.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang rantai padam q (1 pengunggah), q^3 (3 pengunggah serentak), peluang viral, dan rata-rata pengguna terpapar di generasi ke-5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengintegrasikan q = p_0/p_2, q^k, dan E[Z_n] = Z_0 mu^n.</p>
<h4>Poin bahasan</h4><p>q = p_0 / p_2 = 0,30 / 0,40 = 0,75; mu = 1,10.</p>
<h4>Definisi &amp; notasi</h4><p>Menarik sekali: meski mu = 1,10 (&gt; 1), dari 1 pengunggah saja 75% pesan tetap mati sendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung q^3, 1 - q^3, dan E[Z_5] untuk Z_0 = 1 dan Z_0 = 3.</p>
<h4>Contoh &amp; latihan</h4><p>Z_0 = 1: padam 75,0%, viral 25,0%, E[Z_5] = (1,1)^5 = 1,61 orang. Z_0 = 3: padam (0,75)^3 = 42,2%, viral 57,8% (lebih dari dua kali lipat.), E[Z_5] = 3(1,61) = 4,83 orang. Latihan: Berapa banyak pengunggah awal Z_0 minimum agar peluang viral &gt;= 90%? Kunci: (0,75)^{Z_0} &lt;= 0,10 -&gt; Z_0 &gt;= ceil(ln 10 / ln(4/3)) = ceil(8,004) = 9 pengunggah.</p>
<h4>Batas Cakupan</h4><p>Perhitungan peluang viral dan efek seeding awal Z_0.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menjawab 8 pengunggah untuk target 90% (0,75^8 = 10,01% &gt; 10%.).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan implikasi dua arah: bagi pemasar (seeding Z_0 = 9 menembus 90% viral) dan bagi moderasi hoaks (menekan p_2 dari 0,40 ke &lt;= 0,30 menghentikan viralitas 100%).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghubungkan matematika percabangan langsung dengan kebijakan platform digital.</p>
<h4>Poin bahasan</h4><p>Target moderasi hoaks: tekan mu &lt;= 1 (atau p_2 &lt;= p_0).</p>
<h4>Definisi &amp; notasi</h4><p>Membatasi fitur tombol 'teruskan' sehingga p_2 turun dari 0,40 ke 0,25 menurunkan mu ke 0,95 -&gt; hoaks pasti padam 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan efisiensi penurunan p_2 sebesar 0,10 terhadap penghapusan beberapa akun pengunggah.</p>
<h4>Contoh &amp; latihan</h4><p>Menurunkan mu dari 1,10 menjadi &lt;= 1,00 cukup dengan memangkas penerusan rata-rata sebesar 1 - 1/1,10 = 9,1%. Latihan: Mengapa peringatan 'batasi forward' sangat efektif menahan hoaks di mu = 1,10? Kunci: Karena sedikit pengurangan saja langsung mendorong mu menembus ke bawah ambang 1.</p>
<h4>Batas Cakupan</h4><p>Implikasi strategis bagi pemasaran maupun moderasi hoaks.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan akhir di Subbab D. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan betapa kecilnya pemangkasan (9,1%) yang dibutuhkan di dekat mu = 1,10.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menulis laporan ringkas satu paragraf memuat data 200 pengguna, mu, q, skenario Z_0 = 1 vs 3 vs 9, dan ambang pemangkasan 9,1%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyajikan hasil kajian percabangan dalam bentuk laporan siap pakai.</p>
<h4>Poin bahasan</h4><p>Lima elemen lengkap laporan kasus.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan secara jujur menyebutkan keterbatasan asumsi bahwa jaringan tidak berjenuh (belum memperhitungkan orang yang sudah pernah menerima pesan yang sama).</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai seluruh hasil Subbab A sampai C dalam satu paragraf Bahasa Indonesia baku.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Dari survei 200 pengguna (p=[0,30; 0,30; 0,40]), diperoleh mu = 1,10 dan peluang padam q = 75,0%. Untuk 1 pengunggah awal peluang viral hanya 25,0%, naik menjadi 57,8% pada 3 pengunggah, dan menembus &gt;= 90% pada minimal 9 pengunggah. Dari sisi moderasi, memangkas tingkat penerusan &gt;= 9,1% sudah cukup menurunkan mu &lt;= 1 sehingga menghentikan viralitas secara pasti. Catatan: model belum memperhitungkan tumpang tindih penerima.' Latihan: Apa dampak tumpang tindih penerima pada jaringan nyata? Kunci: Menurunkan laju efektif mu saat pesan sudah tersebar luas.</p>
<h4>Batas Cakupan</h4><p>Laporan akhir kajian kasus Buku 27.</p>
<h4>Keterkaitan</h4><p>Menutup dengan jembatan menuju percabangan dua jenis individu di Bab 19. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan asumsi tidak ada tumpang tindih penerima dalam jaringan sosial.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan akhir kasus berita berantai: p | mu | q | Z_0(90%) | f_pangkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengarsipkan model satu jenis sebelum memperluas ke dua jenis individu di Bab 19.</p>
<h4>Poin bahasan</h4><p>Lima angka inti kasus.</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh angka ini siap dibandingkan dengan versi dua jenis (misal pengguna biasa vs influencer) di Bab 19.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kelima angka dalam satu baris referensi.</p>
<h4>Contoh &amp; latihan</h4><p>p=[0,30;0,30;0,40] | mu=1,10 | q=75,0% | Z_0(90%)=9 | f_pangkas&gt;=9,1%. Latihan: Sebutkan 1 contoh jenis individu kedua yang paling masuk akal ditambahkan ke model berita berantai ini. Kunci: Pengguna biasa (tipe 1) vs akun berpengaruh/influencer (tipe 2).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 18 menuju percabangan dua jenis individu di Bab 19.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 18 menuju perluasan dua jenis individu (multitype branching) di Bab 19. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menganggap seluruh pengguna media sosial memiliki distribusi penerusan yang sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Percabangan dengan dua jenis individu</h2></summary>
<p><strong>Catatan:</strong> Bab 19 menutup Buku 27 dan Rumpun 05 dengan perluasan percabangan multi-tipe (dua jenis individu): rata-rata keturunan digantikan matriks harapan M 2x2 dan ambang kepunahan ditentukan oleh nilai eigen terbesar (Perron-Frobenius) rho(M).</p>
<details>
<summary><h3>A. Dua jenis individu</h3></summary>
<p><strong>Catatan:</strong> Memahami definisi vektor populasi Z_n = (Z_{n,1}, Z_{n,2}) di mana individu tipe 1 dan tipe 2 dapat melahirkan keturunan tipe 1 maupun tipe 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan empat parameter rata-rata m_{ij} = rata-rata anak bertipe j dari 1 induk bertipe i.</p>
<h4>Poin bahasan</h4><p>M = [[m_{11}, m_{12}], [m_{21}, m_{22}]].</p>
<h4>Definisi &amp; notasi</h4><p>Peran skalar mu pada satu jenis kini digantikan secara tepat oleh matriks non-negatif M berukuran 2x2.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi keempat elemen m_{11}, m_{12}, m_{21}, m_{22} dari cerita sistem dua tipe.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh sel punca (tipe 1) dan sel biasa (tipe 2): 1 sel punca rata-rata menghasilkan 0,6 sel punca dan 0,8 sel biasa (m_{11}=0,6, m_{12}=0,8); 1 sel biasa menghasilkan 0,2 sel punca dan 0,5 sel biasa (m_{21}=0,2, m_{22}=0,5). Matriks M = [[0,6; 0,8], [0,2; 0,5]]. Latihan: Apa arti elemen m_{12} = 0,8? Kunci: Rata-rata jumlah keturunan bertipe 2 yang dilahirkan oleh satu induk bertipe 1.</p>
<h4>Batas Cakupan</h4><p>Perumusan matriks harapan M untuk dua jenis individu.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 19 menuju contoh perhitungan matriks harapan di Subbab B. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menukar baris dan kolom sehingga salah membaca m_{12} dan m_{21}.</p>
</details>
<details>
<summary><h3>B. Contoh matriks harapan keturunan</h3></summary>
<p><strong>Catatan:</strong> Menghitung E[Z_1] dan E[Z_2] menggunakan perkalian vektor baris E[Z_n] = E[Z_0] * M^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memprediksi pertumbuhan rata-rata kedua jenis individu sekaligus.</p>
<h4>Poin bahasan</h4><p>E[Z_{n+1}] = E[Z_n] * M (vektor baris x matriks M).</p>
<h4>Definisi &amp; notasi</h4><p>Karena M non-negatif, vektor E[Z_n] selalu non-negatif di setiap generasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji Z_0 = [10, 0] (10 individu tipe 1) pada M = [[0,6; 0,8], [0,2; 0,5]].</p>
<h4>Contoh &amp; latihan</h4><p>Generasi 1: E[Z_1] = [10, 0] * M = [6,0; 8,0] (total 14.). Generasi 2: E[Z_2] = [6, 8] * M = [3,6 + 1,6; 4,8 + 4,0] = [5,2; 8,8] (total 14,0.). Latihan: Hitung E[Z_1] bila Z_0 = [0, 10]. Kunci: [0, 10] * M = [2,0; 5,0] (total 7,0).</p>
<h4>Batas Cakupan</h4><p>Perkalian vektor-matriks E[Z_n] = Z_0 M^n.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan ambang kepunahan di Subbab C. Sumber: Athreya &amp; Ney (1972), Ch. V.</p>
<h4>Kesalahan umum</h4><p>Mengalikan M * Z_0 (kolom) sementara baris i masih menyatakan induk bertipe i.</p>
</details>
<details>
<summary><h3>C. Memeriksa ambang kepunahan</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai eigen terbesar (jari-jari spektral) rho(M) dari matriks M = [[0,6; 0,8], [0,2; 0,5]] untuk menentukan status subkritis/kritis/superkritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan kriteria ambang multi-tipe: q = (1, 1) &lt;=&gt; rho(M) &lt;= 1 (tak tereduksi, non-singular).</p>
<h4>Poin bahasan</h4><p>Persamaan karakteristik: lambda^2 - (tr M) lambda + det M = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Teorema Perron-Frobenius menjamin nilai eigen terbesar rho(M) bersifat riil positif dan menentukan nasib seluruh populasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tr M, det M, lalu akar terbesar lambda_maks = rho(M).</p>
<h4>Contoh &amp; latihan</h4><p>tr M = 0,6 + 0,5 = 1,10. det M = (0,6)(0,5) - (0,8)(0,2) = 0,30 - 0,16 = 0,14. Akar: lambda = (1,1 +/- sqrt(1,21 - 0,56)) / 2 = (1,1 +/- sqrt(0,65)) / 2 = (1,1 +/- 0,8062) / 2 -&gt; rho(M) = 0,9531 (&lt; 1, SUBKRITIS.). Latihan: Berapa akar eigen kedua yang lebih kecil? Kunci: (1,1 - 0,8062) / 2 = 0,1469.</p>
<h4>Batas Cakupan</h4><p>Kriteria ambang kepunahan Perron-Frobenius rho(M) &lt;= 1.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab B menuju kesimpulan pengaruh jenis di Subbab D. Sumber: Athreya &amp; Ney (1972), Ch. V.</p>
<h4>Kesalahan umum</h4><p>Mengira karena jumlah baris 1 adalah 0,6 + 0,8 = 1,4 (&gt; 1), populasi pasti superkritis. (Salah. Karena tipe 2 menarik turun sehingga rho(M) = 0,953 &lt; 1.).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan pengaruh jenis</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan mengapa jumlah baris 1 yang &gt; 1 tidak menjamin kelangsungan hidup bila tipe 1 terlalu banyak melahirkan tipe 2 yang lemah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami pentingnya melihat nilai eigen rho(M) seluruh sistem, bukan hanya satu tipe terpisah.</p>
<h4>Poin bahasan</h4><p>Baris 1: 1,4 (&gt; 1). Baris 2: 0,7 (&lt; 1). Nilai eigen sistem gabungan: rho(M) = 0,953 (&lt; 1 -&gt; PASTI PUNAH.).</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan bahwa di Bab 19B, total E[Z_1] dan E[Z_2] sempat naik ke 14 lalu bertahan di 14, namun setelah itu akan meluruh menuju 0 mengikuti (0,953)^n.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan efek menaikkan m_{21} dari 0,2 ke 0,3 terhadap rho(M).</p>
<h4>Contoh &amp; latihan</h4><p>Jika m_{21} naik menjadi 0,3: det M = 0,30 - 0,24 = 0,06 -&gt; lambda = (1,1 + sqrt(1,21 - 0,24)) / 2 = (1,1 + 0,9849) / 2 = 1,0424 (&gt; 1 -&gt; BERUBAH SUPERKRITIS.). Latihan: Berapa nilai ambang m_{21} tepat agar rho(M) = 1? Kunci: Substitusi lambda = 1 ke 1 - 1,1 + (0,30 - 0,8 m_{21}) = 0 -&gt; 0,20 = 0,8 m_{21} -&gt; m_{21} = 0,25.</p>
<h4>Batas Cakupan</h4><p>Efek kopling antar-tipe pada ambang kritis m_{21} = 0,25.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan akar ambang di Subbab E. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Menganalisis kelangsungan hidup dua tipe secara terpisah tanpa menghitung det M silang.</p>
</details>
<details>
<summary><h3>E. Mencatat akar ambang</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel perbandingan matriks M awal (m_{21}=0,20), ambang (0,25), dan superkritis (0,30).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mendokumentasikan pergeseran rezim multi-tipe secara jernih.</p>
<h4>Poin bahasan</h4><p>Tiga baris: m_{21} | det M | rho(M) | Status Kepunahan.</p>
<h4>Definisi &amp; notasi</h4><p>Menunjukkan perubahan tipis m_{21} (0,20 -&gt; 0,30) membalik total nasib jangka panjang sistem.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keempat kolom untuk ketiga nilai m_{21}.</p>
<h4>Contoh &amp; latihan</h4><p>m_{21}=0,20: det=0,14 | rho=0,953 | Subkritis (q=[1,1]). m_{21}=0,25: det=0,10 | rho=1,000 | Kritis (q=[1,1]). m_{21}=0,30: det=0,06 | rho=1,042 | Superkritis (q_1, q_2 &lt; 1). Latihan: Sebutkan syarat agar q_1 &lt; 1 dan q_2 &lt; 1 secara serentak. Kunci: rho(M) &gt; 1 (pada matriks tak tereduksi positif).</p>
<h4>Batas Cakupan</h4><p>Tabel transisi ambang kritis dua jenis individu.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang punah penutup di Subbab F. Sumber: Ross (2023), Ch. 4.7.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa apakah matriks M bersifat tak tereduksi (kedua tipe dapat saling melahirkan).</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang punah</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sistem dua persamaan kepunahan q_1 = G_1(q_1, q_2) dan q_2 = G_2(q_1, q_2) serta merangkum penutup seluruh Buku 27.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta utuh dari percabangan satu jenis (Buku 27 Bab 1-18) hingga multi-tipe (Bab 19).</p>
<h4>Poin bahasan</h4><p>q_1 = G_1(q_1, q_2); q_2 = G_2(q_1, q_2); untuk tipe tak tereduksi: q_1 = 1 &lt;=&gt; q_2 = 1 &lt;=&gt; rho(M) &lt;= 1.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam sistem tak tereduksi, satu tipe tidak mungkin selamat bila tipe lainnya punah.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkum seluruh formula emas Buku 27 (mu, Var, q = G(q), Haldane, W_n = Z_n/mu^n, dan rho(M)).</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 27: Satu jenis (mu &lt;= 1 -&gt; q = 1; mu &gt; 1 -&gt; q &lt; 1, akar terkecil di [0,1]); Dua jenis (rho(M) &lt;= 1 -&gt; q = [1, 1]; rho(M) &gt; 1 -&gt; q_1, q_2 &lt; 1). Latihan: Sebutkan perbedaan utama antara syarat bertahan satu jenis vs dua jenis. Kunci: Satu jenis memakai skalar mu &gt; 1, sedangkan dua jenis memakai nilai eigen terbesar Perron-Frobenius rho(M) &gt; 1.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 19 Buku 27.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 27 (Proses Percabangan dan Konvergensi Kepunahan) dan paket 3 berkas Rumpun 05 Probabilitas. Sumber: Ross (2023), Ch. 4.7; Norris (1997), Ch. 1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetika (m_{11} + m_{22})/2 alih-alih nilai eigen terbesar rho(M).</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks teori peluang dan proses stokastik resmi yang dipetakan sesuai topik setiap bab.</p>
<ul>
<li>Ross, S. M. (2023). <em>Introduction to Probability Models</em> (13th ed., Ch. 4 Markov Chains). Academic Press / Elsevier.</li>
<li>Norris, J. R. (1997). <em>Markov Chains</em> (Ch. 1 Discrete-time Markov chains). Cambridge University Press.</li>
<li>Athreya, K. B., &amp; Ney, P. E. (1972). <em>Branching Processes</em>. Springer.</li>
<li>Grimmett, G., &amp; Stirzaker, D. (2020). <em>Probability and Random Processes</em> (4th ed., Ch. 5.4). Oxford University Press.</li>
</ul>
</details>

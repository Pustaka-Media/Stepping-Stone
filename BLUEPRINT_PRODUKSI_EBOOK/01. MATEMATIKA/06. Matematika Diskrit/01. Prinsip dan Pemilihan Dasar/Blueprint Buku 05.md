<h1>Kombinasi dan Pemilihan dengan Pengulangan</h1>

<h2>Daftar Bab Buku 05</h2>
<p><strong>Batas Cakupan:</strong> kombinasi tanpa dan dengan pengulangan, teknik bintang-garis (stars and bars), multiset ringkas, serta syarat wajib/larangan. Permutasi berada di Buku 03-04, sedangkan sarang merpati di Buku 06.</p>
<ol>
<li>Bab 1: Gagasan kombinasi</li>
<li>Bab 2: Notasi kombinasi</li>
<li>Bab 3: Kombinasi dan permutasi</li>
<li>Bab 4: Kombinasi dengan pengulangan</li>
<li>Bab 5: Teknik bintang dan garis</li>
<li>Bab 6: Multiset ringkas</li>
<li>Bab 7: Kombinasi dengan pembatasan</li>
<li>Bab 8: Kombinasi pada pemilihan tim</li>
<li>Bab 9: Kombinasi dengan syarat wajib</li>
<li>Bab 10: Kombinasi dengan syarat larangan</li>
<li>Bab 11: Memilih dua kelompok sekaligus</li>
<li>Bab 12: Kesalahan umum kombinasi</li>
<li>Bab 13: Latihan kombinasi dasar</li>
<li>Bab 14: Latihan bintang garis</li>
<li>Bab 15: Soal cerita pemilihan anggota</li>
<li>Bab 16: Menaksir besar kombinasi</li>
<li>Bab 17: Gabungan kombinasi berlapis</li>
<li>Bab 18: Kajian kasus pemilihan pengurus</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan kombinasi</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan seleksi tanpa memedulikan urutan anggota terpilih.</p>
<details>
<summary><h3>A. Urutan tidak dihitung</h3></summary>
<p><strong>Catatan:</strong> Telaah urutan tidak dihitung memakai kafetaria.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi urutan tidak dihitung bagi menu di kafetaria (#1).</p>
<h4>Poin bahasan</h4><p>Kupas menu porsi pada gagasan kombinasi, simetri ke-1.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #1: C(n,r) memodelkan menu (kafetaria).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #1: tetapkan menu, hitung porsi efektif, uji 5&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario kafetaria: ambil 2 menu dari 5 opsi memberi C(5,2)=10. Uji 9 porsi pilih 2: jawab 36.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Gagasan kombinasi|kafetaria|0]: hanya porsi diskrit di kafetaria, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Buku 04 -&gt; Bab 1B (#1). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan #1: tertukar permutasi/sekat saat hitung menu kafetaria.</p>
</details>
<details>
<summary><h3>B. Contoh tiga dari lima</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh tiga dari lima memakai koper trip.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar sanggup menguji contoh tiga dari lima bagi busana di koper trip (#2).</p>
<h4>Poin bahasan</h4><p>Bedah busana helai pada gagasan kombinasi, batasan ke-2.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #2: binom(n,r) memodelkan busana (koper trip).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #2: tetapkan busana, hitung helai efektif, uji 6&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario koper trip: ambil 3 busana dari 6 opsi memberi C(6,3)=20. Uji 10 helai pilih 4: jawab 210.</p>
<h4>Batas Cakupan</h4><p>Batas [Gagasan kombinasi|koper trip|1]: hanya helai diskrit di koper trip, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 1A -&gt; Bab 1C (#2). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #2: tertukar permutasi/sekat saat hitung busana koper trip.</p>
</details>
<details>
<summary><h3>C. Rumusnya</h3></summary>
<p><strong>Catatan:</strong> Telaah rumusnya memakai kafetaria.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa bisa membandingkan rumusnya bagi menu di kafetaria (#3).</p>
<h4>Poin bahasan</h4><p>Sorot menu porsi pada gagasan kombinasi, kuota ke-3.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #3: H(n,r) memodelkan menu (kafetaria).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #3: tetapkan menu, hitung porsi efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario kafetaria: ambil 4 menu dari 7 opsi memberi C(7,4)=35. Uji 6 porsi pilih 3: jawab 20.</p>
<h4>Batas Cakupan</h4><p>Ranah [Gagasan kombinasi|kafetaria|2]: hanya porsi diskrit di kafetaria, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 1B -&gt; Bab 1D (#3). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Jebakan #3: tertukar permutasi/sekat saat hitung menu kafetaria.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai koper trip.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah cakap memeriksa memeriksa hasil bagi busana di koper trip (#4).</p>
<h4>Poin bahasan</h4><p>Ulas busana helai pada gagasan kombinasi, sekat ke-4.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #4: nCr memodelkan busana (koper trip).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #4: tetapkan busana, hitung helai efektif, uji 8&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario koper trip: ambil 2 busana dari 8 opsi memberi C(8,2)=28. Uji 7 helai pilih 2: jawab 21.</p>
<h4>Batas Cakupan</h4><p>Pagar [Gagasan kombinasi|koper trip|3]: hanya helai diskrit di koper trip, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 1C -&gt; Bab 1E (#4). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #4: tertukar permutasi/sekat saat hitung busana koper trip.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan memilih objek memakai kafetaria.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta terampil menentukan latihan memilih objek bagi menu di kafetaria (#5).</p>
<h4>Poin bahasan</h4><p>Tinjau menu porsi pada gagasan kombinasi, seleksi ke-5.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #5: C(n,r) memodelkan menu (kafetaria).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #5: tetapkan menu, hitung porsi efektif, uji 9&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario kafetaria: ambil 3 menu dari 9 opsi memberi C(9,3)=84. Uji 8 porsi pilih 4: jawab 70.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Gagasan kombinasi|kafetaria|4]: hanya porsi diskrit di kafetaria, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 1D -&gt; Bab 1F (#5). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Jebakan #5: tertukar permutasi/sekat saat hitung menu kafetaria.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai koper trip.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak mahir mengaplikasikan memeriksa urutan tak penting bagi busana di koper trip (#6).</p>
<h4>Poin bahasan</h4><p>Bahas busana helai pada gagasan kombinasi, simetri ke-6.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #6: binom(n,r) memodelkan busana (koper trip).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #6: tetapkan busana, hitung helai efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario koper trip: ambil 4 busana dari 5 opsi memberi C(5,4)=5. Uji 9 helai pilih 3: jawab 84.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Gagasan kombinasi|koper trip|5]: hanya helai diskrit di koper trip, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 1E -&gt; Bab 2 (#6). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #6: tertukar permutasi/sekat saat hitung busana koper trip.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Notasi kombinasi</h2></summary>
<p><strong>Catatan:</strong> Membakukan lambang binomial C(n,r) beserta sifat simetri dan nilai batas.</p>
<details>
<summary><h3>A. Lambang yang dipakai</h3></summary>
<p><strong>Catatan:</strong> Telaah lambang yang dipakai memakai penerbit.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembelajar mampu menentukan lambang yang dipakai bagi naskah di penerbit (#7).</p>
<h4>Poin bahasan</h4><p>Kupas naskah berkas pada notasi kombinasi, simetri ke-7.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #7: C(n,r) memodelkan naskah (penerbit).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #7: tetapkan naskah, hitung berkas efektif, uji 6&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario penerbit: ambil 3 naskah dari 6 opsi memberi C(6,3)=20. Uji 10 berkas pilih 2: jawab 45.</p>
<h4>Batas Cakupan</h4><p>Batas [Notasi kombinasi|penerbit|6]: hanya berkas diskrit di penerbit, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 1 -&gt; Bab 2B (#7). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #7: tertukar permutasi/sekat saat hitung naskah penerbit.</p>
</details>
<details>
<summary><h3>B. Sifat simetri koefisien</h3></summary>
<p><strong>Catatan:</strong> Telaah sifat simetri koefisien memakai skuad futsal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa sanggup mengaplikasikan sifat simetri koefisien bagi posisi di skuad futsal (#8).</p>
<h4>Poin bahasan</h4><p>Bedah posisi pemain pada notasi kombinasi, batasan ke-8.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #8: binom(n,r) memodelkan posisi (skuad futsal).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #8: tetapkan posisi, hitung pemain efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario skuad futsal: ambil 4 posisi dari 7 opsi memberi C(7,4)=35. Uji 6 pemain pilih 4: jawab 15.</p>
<h4>Batas Cakupan</h4><p>Ranah [Notasi kombinasi|skuad futs|7]: hanya pemain diskrit di skuad futsal, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 2A -&gt; Bab 2C (#8). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Khilaf #8: tertukar permutasi/sekat saat hitung posisi skuad futsal.</p>
</details>
<details>
<summary><h3>C. Nilai untuk bilangan kecil</h3></summary>
<p><strong>Catatan:</strong> Telaah nilai untuk bilangan kecil memakai penerbit.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji bisa mengklasifikasi nilai untuk bilangan kecil bagi naskah di penerbit (#9).</p>
<h4>Poin bahasan</h4><p>Sorot naskah berkas pada notasi kombinasi, kuota ke-9.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #9: H(n,r) memodelkan naskah (penerbit).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #9: tetapkan naskah, hitung berkas efektif, uji 8&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario penerbit: ambil 2 naskah dari 8 opsi memberi C(8,2)=28. Uji 7 berkas pilih 3: jawab 35.</p>
<h4>Batas Cakupan</h4><p>Pagar [Notasi kombinasi|penerbit|8]: hanya berkas diskrit di penerbit, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 2B -&gt; Bab 2D (#9). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #9: tertukar permutasi/sekat saat hitung naskah penerbit.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai skuad futsal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peneliti muda cakap menyusun memeriksa hasil bagi posisi di skuad futsal (#10).</p>
<h4>Poin bahasan</h4><p>Ulas posisi pemain pada notasi kombinasi, sekat ke-10.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #10: nCr memodelkan posisi (skuad futsal).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #10: tetapkan posisi, hitung pemain efektif, uji 9&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario skuad futsal: ambil 3 posisi dari 9 opsi memberi C(9,3)=84. Uji 8 pemain pilih 2: jawab 28.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Notasi kombinasi|skuad futs|9]: hanya pemain diskrit di skuad futsal, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 2C -&gt; Bab 2E (#10). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Khilaf #10: tertukar permutasi/sekat saat hitung posisi skuad futsal.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai penerbit.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Audiens terampil membedakan memeriksa urutan tak penting bagi naskah di penerbit (#11).</p>
<h4>Poin bahasan</h4><p>Tinjau naskah berkas pada notasi kombinasi, seleksi ke-11.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #11: C(n,r) memodelkan naskah (penerbit).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #11: tetapkan naskah, hitung berkas efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario penerbit: ambil 4 naskah dari 5 opsi memberi C(5,4)=5. Uji 9 berkas pilih 4: jawab 126.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Notasi kombinasi|penerbit|10]: hanya berkas diskrit di penerbit, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 2D -&gt; Bab 3 (#11). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #11: tertukar permutasi/sekat saat hitung naskah penerbit.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Kombinasi dan permutasi</h2></summary>
<p><strong>Catatan:</strong> Memisahkan kapan memakai permutasi dan kapan memakai kombinasi.</p>
<details>
<summary><h3>A. Membagi dengan faktorial urutan</h3></summary>
<p><strong>Catatan:</strong> Telaah membagi dengan faktorial urutan memakai studio film.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar mampu membedakan membagi dengan faktorial urutan bagi peran di studio film (#13).</p>
<h4>Poin bahasan</h4><p>Kupas peran aktor pada kombinasi dan permutasi, simetri ke-13.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #13: C(n,r) memodelkan peran (studio film).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #13: tetapkan peran, hitung aktor efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan studio film: P(7,4)=840 lawan C(7,4)=35. Soal 6 dan 2: kunci 30 lawan 15.</p>
<h4>Batas Cakupan</h4><p>Ranah [Kombinasi dan perm|studio fil|12]: hanya aktor diskrit di studio film, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 2 -&gt; Bab 3B (#13). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Bias #13: tertukar permutasi/sekat saat hitung peran studio film.</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh pembanding memakai dapur kue.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa sanggup menjabarkan contoh pembanding bagi loyang di dapur kue (#14).</p>
<h4>Poin bahasan</h4><p>Bedah loyang biskuit pada kombinasi dan permutasi, batasan ke-14.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #14: binom(n,r) memodelkan loyang (dapur kue).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #14: tetapkan loyang, hitung biskuit efektif, uji 8&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan dapur kue: P(8,2)=56 lawan C(8,2)=28. Soal 7 dan 4: kunci 840 lawan 35.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kombinasi dan perm|dapur kue|13]: hanya biskuit diskrit di dapur kue, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 3A -&gt; Bab 3C (#14). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Bias #14: tertukar permutasi/sekat saat hitung loyang dapur kue.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai studio film.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah bisa menghitung memeriksa hasil bagi peran di studio film (#15).</p>
<h4>Poin bahasan</h4><p>Sorot peran aktor pada kombinasi dan permutasi, kuota ke-15.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #15: H(n,r) memodelkan peran (studio film).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #15: tetapkan peran, hitung aktor efektif, uji 9&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan studio film: P(9,3)=504 lawan C(9,3)=84. Soal 8 dan 3: kunci 336 lawan 56.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kombinasi dan perm|studio fil|14]: hanya aktor diskrit di studio film, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 3B -&gt; Bab 3D (#15). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Bias #15: tertukar permutasi/sekat saat hitung peran studio film.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai dapur kue.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta cakap mengevaluasi menyimpulkan bagi loyang di dapur kue (#16).</p>
<h4>Poin bahasan</h4><p>Ulas loyang biskuit pada kombinasi dan permutasi, sekat ke-16.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #16: nCr memodelkan loyang (dapur kue).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #16: tetapkan loyang, hitung biskuit efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan dapur kue: P(5,4)=120 lawan C(5,4)=5. Soal 9 dan 2: kunci 72 lawan 36.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Kombinasi dan perm|dapur kue|15]: hanya biskuit diskrit di dapur kue, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 3C -&gt; Bab 3E (#16). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Bias #16: tertukar permutasi/sekat saat hitung loyang dapur kue.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil memakai studio film.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak terampil merumuskan mencatat hasil bagi peran di studio film (#17).</p>
<h4>Poin bahasan</h4><p>Tinjau peran aktor pada kombinasi dan permutasi, seleksi ke-17.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #17: C(n,r) memodelkan peran (studio film).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #17: tetapkan peran, hitung aktor efektif, uji 6&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Perbandingan studio film: P(6,2)=30 lawan C(6,2)=15. Soal 10 dan 4: kunci 5040 lawan 210.</p>
<h4>Batas Cakupan</h4><p>Batas [Kombinasi dan perm|studio fil|16]: hanya aktor diskrit di studio film, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 3D -&gt; Bab 4 (#17). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Bias #17: tertukar permutasi/sekat saat hitung peran studio film.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Kombinasi dengan pengulangan</h2></summary>
<p><strong>Catatan:</strong> Mengembangkan rumus kombinasi dengan pengulangan pada objek identik.</p>
<details>
<summary><h3>A. Boleh memilih ulang</h3></summary>
<p><strong>Catatan:</strong> Telaah boleh memilih ulang memakai kebun teh.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa mampu merumuskan boleh memilih ulang bagi daun di kebun teh (#19).</p>
<h4>Poin bahasan</h4><p>Kupas daun pucuk pada kombinasi dengan pengulangan, simetri ke-19.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #19: C(n,r) memodelkan daun (kebun teh).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #19: tetapkan daun, hitung pucuk efektif, uji 8&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Distribusi #19 (kebun teh): 6 pucuk -&amp;gt; 3 daun = C(8,2)=28. Tugas k=4,T=6: 84.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kombinasi dengan p|kebun teh|18]: hanya pucuk diskrit di kebun teh, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 3 -&gt; Bab 4B (#19). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Salah #19: tertukar permutasi/sekat saat hitung daun kebun teh.</p>
</details>
<details>
<summary><h3>B. Rumus bintang dan garis</h3></summary>
<p><strong>Catatan:</strong> Telaah rumus bintang dan garis memakai dewan redaksi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji sanggup mengidentifikasi rumus bintang dan garis bagi rubrik di dewan redaksi (#20).</p>
<h4>Poin bahasan</h4><p>Bedah rubrik artikel pada kombinasi dengan pengulangan, batasan ke-20.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #20: binom(n,r) memodelkan rubrik (dewan redaksi).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #20: tetapkan rubrik, hitung artikel efektif, uji 9&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Alokasi #20 (dewan redaksi): 7 artikel -&amp;gt; 4 rubrik = C(10,3)=120. Tugas k=3,T=7: 36.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kombinasi dengan p|dewan reda|19]: hanya artikel diskrit di dewan redaksi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 4A -&gt; Bab 4C (#20). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Salah #20: tertukar permutasi/sekat saat hitung rubrik dewan redaksi.</p>
</details>
<details>
<summary><h3>C. Contoh tiga rasa</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh tiga rasa memakai kebun teh.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peneliti muda bisa menguji contoh tiga rasa bagi daun di kebun teh (#21).</p>
<h4>Poin bahasan</h4><p>Sorot daun pucuk pada kombinasi dengan pengulangan, kuota ke-21.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #21: H(n,r) memodelkan daun (kebun teh).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #21: tetapkan daun, hitung pucuk efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Bagi #21 (kebun teh): 4 pucuk -&amp;gt; 3 daun = C(6,2)=15. Tugas k=4,T=5: 56.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Kombinasi dengan p|kebun teh|20]: hanya pucuk diskrit di kebun teh, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 4B -&gt; Bab 4D (#21). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Salah #21: tertukar permutasi/sekat saat hitung daun kebun teh.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai dewan redaksi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Audiens cakap membandingkan memeriksa hasil bagi rubrik di dewan redaksi (#22).</p>
<h4>Poin bahasan</h4><p>Ulas rubrik artikel pada kombinasi dengan pengulangan, sekat ke-22.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #22: nCr memodelkan rubrik (dewan redaksi).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #22: tetapkan rubrik, hitung artikel efektif, uji 6&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Sebar #22 (dewan redaksi): 5 artikel -&amp;gt; 4 rubrik = C(8,3)=56. Tugas k=3,T=6: 28.</p>
<h4>Batas Cakupan</h4><p>Batas [Kombinasi dengan p|dewan reda|21]: hanya artikel diskrit di dewan redaksi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 4C -&gt; Bab 4E (#22). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Salah #22: tertukar permutasi/sekat saat hitung rubrik dewan redaksi.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan memilih objek memakai kebun teh.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil memeriksa latihan memilih objek bagi daun di kebun teh (#23).</p>
<h4>Poin bahasan</h4><p>Tinjau daun pucuk pada kombinasi dengan pengulangan, seleksi ke-23.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #23: C(n,r) memodelkan daun (kebun teh).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #23: tetapkan daun, hitung pucuk efektif, uji 7&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Susun #23 (kebun teh): 6 pucuk -&amp;gt; 3 daun = C(8,2)=28. Tugas k=4,T=7: 120.</p>
<h4>Batas Cakupan</h4><p>Ranah [Kombinasi dengan p|kebun teh|22]: hanya pucuk diskrit di kebun teh, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 4D -&gt; Bab 4F (#23). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Salah #23: tertukar permutasi/sekat saat hitung daun kebun teh.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai dewan redaksi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar mahir menentukan memeriksa urutan tak penting bagi rubrik di dewan redaksi (#24).</p>
<h4>Poin bahasan</h4><p>Bahas rubrik artikel pada kombinasi dengan pengulangan, simetri ke-24.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #24: binom(n,r) memodelkan rubrik (dewan redaksi).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #24: tetapkan rubrik, hitung artikel efektif, uji 8&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Bintang-garis #24 (dewan redaksi): 7 artikel -&amp;gt; 4 rubrik = C(10,3)=120. Tugas k=3,T=5: 21.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kombinasi dengan p|dewan reda|23]: hanya artikel diskrit di dewan redaksi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 4E -&gt; Bab 5 (#24). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Salah #24: tertukar permutasi/sekat saat hitung rubrik dewan redaksi.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Teknik bintang dan garis</h2></summary>
<p><strong>Catatan:</strong> Memodelkan solusi bulat tak negatif lewat teknik bintang dan garis.</p>
<details>
<summary><h3>A. Bintang sebagai objek</h3></summary>
<p><strong>Catatan:</strong> Telaah bintang sebagai objek memakai kios buah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa mampu memeriksa bintang sebagai objek bagi keranjang di kios buah (#25).</p>
<h4>Poin bahasan</h4><p>Kupas keranjang buah pada teknik bintang dan garis, simetri ke-25.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #25: C(n,r) memodelkan keranjang (kios buah).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #25: tetapkan keranjang, hitung buah efektif, uji 9&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Distribusi #25 (kios buah): 4 buah -&amp;gt; 3 keranjang = C(6,2)=15. Uji k=4,T=6: 84.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Teknik bintang dan|kios buah|24]: hanya buah diskrit di kios buah, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 4 -&gt; Bab 5B (#25). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Keliru #25: tertukar permutasi/sekat saat hitung keranjang kios buah.</p>
</details>
<details>
<summary><h3>B. Garis sebagai pemisah jenis</h3></summary>
<p><strong>Catatan:</strong> Telaah garis sebagai pemisah jenis memakai sekolah tari.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah sanggup menentukan garis sebagai pemisah jenis bagi gerak di sekolah tari (#26).</p>
<h4>Poin bahasan</h4><p>Bedah gerak koreo pada teknik bintang dan garis, batasan ke-26.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #26: binom(n,r) memodelkan gerak (sekolah tari).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #26: tetapkan gerak, hitung koreo efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Alokasi #26 (sekolah tari): 5 koreo -&amp;gt; 4 gerak = C(8,3)=56. Uji k=3,T=7: 36.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Teknik bintang dan|sekolah ta|25]: hanya koreo diskrit di sekolah tari, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 5A -&gt; Bab 5C (#26). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Keliru #26: tertukar permutasi/sekat saat hitung gerak sekolah tari.</p>
</details>
<details>
<summary><h3>C. Contoh dua jenis</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh dua jenis memakai kios buah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta bisa mengaplikasikan contoh dua jenis bagi keranjang di kios buah (#27).</p>
<h4>Poin bahasan</h4><p>Sorot keranjang buah pada teknik bintang dan garis, kuota ke-27.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #27: H(n,r) memodelkan keranjang (kios buah).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #27: tetapkan keranjang, hitung buah efektif, uji 6&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Bagi #27 (kios buah): 6 buah -&amp;gt; 3 keranjang = C(8,2)=28. Uji k=4,T=5: 56.</p>
<h4>Batas Cakupan</h4><p>Batas [Teknik bintang dan|kios buah|26]: hanya buah diskrit di kios buah, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 5B -&gt; Bab 5D (#27). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Keliru #27: tertukar permutasi/sekat saat hitung keranjang kios buah.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai sekolah tari.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak cakap mengklasifikasi memeriksa hasil bagi gerak di sekolah tari (#28).</p>
<h4>Poin bahasan</h4><p>Ulas gerak koreo pada teknik bintang dan garis, sekat ke-28.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #28: nCr memodelkan gerak (sekolah tari).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #28: tetapkan gerak, hitung koreo efektif, uji 7&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Sebar #28 (sekolah tari): 7 koreo -&amp;gt; 4 gerak = C(10,3)=120. Uji k=3,T=6: 28.</p>
<h4>Batas Cakupan</h4><p>Ranah [Teknik bintang dan|sekolah ta|27]: hanya koreo diskrit di sekolah tari, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 5C -&gt; Bab 5E (#28). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Keliru #28: tertukar permutasi/sekat saat hitung gerak sekolah tari.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai kios buah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembelajar terampil menyusun memeriksa urutan tak penting bagi keranjang di kios buah (#29).</p>
<h4>Poin bahasan</h4><p>Tinjau keranjang buah pada teknik bintang dan garis, seleksi ke-29.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #29: C(n,r) memodelkan keranjang (kios buah).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #29: tetapkan keranjang, hitung buah efektif, uji 8&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Susun #29 (kios buah): 4 buah -&amp;gt; 3 keranjang = C(6,2)=15. Uji k=4,T=7: 120.</p>
<h4>Batas Cakupan</h4><p>Pagar [Teknik bintang dan|kios buah|28]: hanya buah diskrit di kios buah, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 5D -&gt; Bab 6 (#29). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Keliru #29: tertukar permutasi/sekat saat hitung keranjang kios buah.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Multiset ringkas</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan multiset ringkas serta kardinalitas pemilihannya.</p>
<details>
<summary><h3>A. Menghitung objek sejenis</h3></summary>
<p><strong>Catatan:</strong> Telaah menghitung objek sejenis memakai panitia lomba.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji mampu menyusun menghitung objek sejenis bagi medali di panitia lomba (#31).</p>
<h4>Poin bahasan</h4><p>Kupas medali pemenang pada multiset ringkas, simetri ke-31.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #31: C(n,r) memodelkan medali (panitia lomba).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #31: tetapkan medali, hitung pemenang efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Distribusi #31 (panitia lomba): 6 pemenang -&amp;gt; 3 medali = C(8,2)=28. Cek k=4,T=6: 84.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Multiset ringkas|panitia lo|30]: hanya pemenang diskrit di panitia lomba, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 5 -&gt; Bab 6B (#31). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #31: tertukar permutasi/sekat saat hitung medali panitia lomba.</p>
</details>
<details>
<summary><h3>B. Contoh kotak buah</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh kotak buah memakai arsip museum.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peneliti muda sanggup membedakan contoh kotak buah bagi koleksi di arsip museum (#32).</p>
<h4>Poin bahasan</h4><p>Bedah koleksi artefak pada multiset ringkas, batasan ke-32.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #32: binom(n,r) memodelkan koleksi (arsip museum).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #32: tetapkan koleksi, hitung artefak efektif, uji 6&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Alokasi #32 (arsip museum): 7 artefak -&amp;gt; 4 koleksi = C(10,3)=120. Cek k=3,T=7: 36.</p>
<h4>Batas Cakupan</h4><p>Batas [Multiset ringkas|arsip muse|31]: hanya artefak diskrit di arsip museum, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 6A -&gt; Bab 6C (#32). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan #32: tertukar permutasi/sekat saat hitung koleksi arsip museum.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai panitia lomba.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Audiens bisa menjabarkan memeriksa hasil bagi medali di panitia lomba (#33).</p>
<h4>Poin bahasan</h4><p>Sorot medali pemenang pada multiset ringkas, kuota ke-33.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #33: H(n,r) memodelkan medali (panitia lomba).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #33: tetapkan medali, hitung pemenang efektif, uji 7&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Bagi #33 (panitia lomba): 4 pemenang -&amp;gt; 3 medali = C(6,2)=15. Cek k=4,T=5: 56.</p>
<h4>Batas Cakupan</h4><p>Ranah [Multiset ringkas|panitia lo|32]: hanya pemenang diskrit di panitia lomba, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 6B -&gt; Bab 6D (#33). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #33: tertukar permutasi/sekat saat hitung medali panitia lomba.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai arsip museum.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca cakap menghitung menyimpulkan bagi koleksi di arsip museum (#34).</p>
<h4>Poin bahasan</h4><p>Ulas koleksi artefak pada multiset ringkas, sekat ke-34.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #34: nCr memodelkan koleksi (arsip museum).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #34: tetapkan koleksi, hitung artefak efektif, uji 8&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Sebar #34 (arsip museum): 5 artefak -&amp;gt; 4 koleksi = C(8,3)=56. Cek k=3,T=6: 28.</p>
<h4>Batas Cakupan</h4><p>Pagar [Multiset ringkas|arsip muse|33]: hanya artefak diskrit di arsip museum, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 6C -&gt; Bab 6E (#34). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Jebakan #34: tertukar permutasi/sekat saat hitung koleksi arsip museum.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil memakai panitia lomba.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar terampil mengevaluasi mencatat hasil bagi medali di panitia lomba (#35).</p>
<h4>Poin bahasan</h4><p>Tinjau medali pemenang pada multiset ringkas, seleksi ke-35.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #35: C(n,r) memodelkan medali (panitia lomba).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #35: tetapkan medali, hitung pemenang efektif, uji 9&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Susun #35 (panitia lomba): 6 pemenang -&amp;gt; 3 medali = C(8,2)=28. Cek k=4,T=7: 120.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Multiset ringkas|panitia lo|34]: hanya pemenang diskrit di panitia lomba, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 6D -&gt; Bab 7 (#35). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #35: tertukar permutasi/sekat saat hitung medali panitia lomba.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Kombinasi dengan pembatasan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan kendala bawah maupun atas pada persoalan kombinasi.</p>
<details>
<summary><h3>A. Batas maksimal per jenis</h3></summary>
<p><strong>Catatan:</strong> Telaah batas maksimal per jenis memakai paket tur.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah mampu mengevaluasi batas maksimal per jenis bagi destinasi di paket tur (#37).</p>
<h4>Poin bahasan</h4><p>Kupas destinasi lokasi pada kombinasi dengan pembatasan, simetri ke-37.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #37: C(n,r) memodelkan destinasi (paket tur).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #37: tetapkan destinasi, hitung lokasi efektif, uji 6&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 1 destinasi pada 6 pilihan kuota 3 (paket tur): C(5,2)=10. Uji nn=7: kunci 15.</p>
<h4>Batas Cakupan</h4><p>Batas [Kombinasi dengan p|paket tur|36]: hanya lokasi diskrit di paket tur, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 6 -&gt; Bab 7B (#37). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf #37: tertukar permutasi/sekat saat hitung destinasi paket tur.</p>
</details>
<details>
<summary><h3>B. Contoh tiga jenis</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh tiga jenis memakai tim debat.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta sanggup merumuskan contoh tiga jenis bagi regu di tim debat (#38).</p>
<h4>Poin bahasan</h4><p>Bedah regu anggota pada kombinasi dengan pembatasan, batasan ke-38.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #38: binom(n,r) memodelkan regu (tim debat).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #38: tetapkan regu, hitung anggota efektif, uji 7&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 2 regu pada 7 pilihan kuota 4 (tim debat): C(5,2)=10. Uji nn=8: kunci 15.</p>
<h4>Batas Cakupan</h4><p>Ranah [Kombinasi dengan p|tim debat|37]: hanya anggota diskrit di tim debat, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 7A -&gt; Bab 7C (#38). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #38: tertukar permutasi/sekat saat hitung regu tim debat.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai paket tur.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak bisa mengidentifikasi memeriksa hasil bagi destinasi di paket tur (#39).</p>
<h4>Poin bahasan</h4><p>Sorot destinasi lokasi pada kombinasi dengan pembatasan, kuota ke-39.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #39: H(n,r) memodelkan destinasi (paket tur).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #39: tetapkan destinasi, hitung lokasi efektif, uji 8&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 1 destinasi pada 8 pilihan kuota 3 (paket tur): C(7,2)=21. Uji nn=9: kunci 28.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kombinasi dengan p|paket tur|38]: hanya lokasi diskrit di paket tur, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 7B -&gt; Bab 7D (#39). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Khilaf #39: tertukar permutasi/sekat saat hitung destinasi paket tur.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai tim debat.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembelajar cakap menguji menyimpulkan bagi regu di tim debat (#40).</p>
<h4>Poin bahasan</h4><p>Ulas regu anggota pada kombinasi dengan pembatasan, sekat ke-40.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #40: nCr memodelkan regu (tim debat).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #40: tetapkan regu, hitung anggota efektif, uji 9&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 2 regu pada 6 pilihan kuota 4 (tim debat): C(4,2)=6. Uji nn=7: kunci 10.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kombinasi dengan p|tim debat|39]: hanya anggota diskrit di tim debat, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 7C -&gt; Bab 7E (#40). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #40: tertukar permutasi/sekat saat hitung regu tim debat.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan memilih objek memakai paket tur.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa terampil membandingkan latihan memilih objek bagi destinasi di paket tur (#41).</p>
<h4>Poin bahasan</h4><p>Tinjau destinasi lokasi pada kombinasi dengan pembatasan, seleksi ke-41.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #41: C(n,r) memodelkan destinasi (paket tur).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #41: tetapkan destinasi, hitung lokasi efektif, uji 5&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 1 destinasi pada 7 pilihan kuota 3 (paket tur): C(6,2)=15. Uji nn=8: kunci 21.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Kombinasi dengan p|paket tur|40]: hanya lokasi diskrit di paket tur, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 7D -&gt; Bab 7F (#41). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Khilaf #41: tertukar permutasi/sekat saat hitung destinasi paket tur.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai tim debat.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji mahir memeriksa memeriksa urutan tak penting bagi regu di tim debat (#42).</p>
<h4>Poin bahasan</h4><p>Bahas regu anggota pada kombinasi dengan pembatasan, simetri ke-42.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #42: binom(n,r) memodelkan regu (tim debat).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #42: tetapkan regu, hitung anggota efektif, uji 6&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 2 regu pada 8 pilihan kuota 4 (tim debat): C(6,2)=15. Uji nn=9: kunci 21.</p>
<h4>Batas Cakupan</h4><p>Batas [Kombinasi dengan p|tim debat|41]: hanya anggota diskrit di tim debat, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 7E -&gt; Bab 8 (#42). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #42: tertukar permutasi/sekat saat hitung regu tim debat.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Kombinasi pada pemilihan tim</h2></summary>
<p><strong>Catatan:</strong> Menghitung variasi pembentukan tim berjabatan setara.</p>
<details>
<summary><h3>A. Memilih anggota tim</h3></summary>
<p><strong>Catatan:</strong> Telaah memilih anggota tim memakai apotek herbal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peneliti muda mampu membandingkan memilih anggota tim bagi ramuan di apotek herbal (#43).</p>
<h4>Poin bahasan</h4><p>Kupas ramuan kapsul pada kombinasi pada pemilihan tim, simetri ke-43.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #43: C(n,r) memodelkan ramuan (apotek herbal).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #43: tetapkan ramuan, hitung kapsul efektif, uji 7&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Gabungan apotek herbal #43: C(3,1)xC(5,2)=30 (ramuan,kapsul). Tugas #43: 4 dan 6 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Ranah [Kombinasi pada pem|apotek her|42]: hanya kapsul diskrit di apotek herbal, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 7 -&gt; Bab 8B (#43). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Bias #43: tertukar permutasi/sekat saat hitung ramuan apotek herbal.</p>
</details>
<details>
<summary><h3>B. Contoh tim tiga orang</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh tim tiga orang memakai perpustakaan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Audiens sanggup memeriksa contoh tim tiga orang bagi jurnal di perpustakaan (#44).</p>
<h4>Poin bahasan</h4><p>Bedah jurnal jilid pada kombinasi pada pemilihan tim, batasan ke-44.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #44: binom(n,r) memodelkan jurnal (perpustakaan).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #44: tetapkan jurnal, hitung jilid efektif, uji 8&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Multi-grup perpustakaan #44: C(4,2)xC(6,2)=90 (jurnal,jilid). Tugas #44: 5 dan 7 kuota 1+2=105.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kombinasi pada pem|perpustaka|43]: hanya jilid diskrit di perpustakaan, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 8A -&gt; Bab 8C (#44). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Bias #44: tertukar permutasi/sekat saat hitung jurnal perpustakaan.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai apotek herbal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca bisa menentukan memeriksa hasil bagi ramuan di apotek herbal (#45).</p>
<h4>Poin bahasan</h4><p>Sorot ramuan kapsul pada kombinasi pada pemilihan tim, kuota ke-45.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #45: H(n,r) memodelkan ramuan (apotek herbal).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #45: tetapkan ramuan, hitung kapsul efektif, uji 9&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Skuad apotek herbal #45: C(5,1)xC(4,2)=30 (ramuan,kapsul). Tugas #45: 6 dan 5 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kombinasi pada pem|apotek her|44]: hanya kapsul diskrit di apotek herbal, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 8B -&gt; Bab 8D (#45). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Bias #45: tertukar permutasi/sekat saat hitung ramuan apotek herbal.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai perpustakaan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar cakap mengaplikasikan menyimpulkan bagi jurnal di perpustakaan (#46).</p>
<h4>Poin bahasan</h4><p>Ulas jurnal jilid pada kombinasi pada pemilihan tim, sekat ke-46.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #46: nCr memodelkan jurnal (perpustakaan).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #46: tetapkan jurnal, hitung jilid efektif, uji 5&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Tim perpustakaan #46: C(3,2)xC(5,2)=30 (jurnal,jilid). Tugas #46: 4 dan 6 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Kombinasi pada pem|perpustaka|45]: hanya jilid diskrit di perpustakaan, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 8C -&gt; Bab 8E (#46). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Bias #46: tertukar permutasi/sekat saat hitung jurnal perpustakaan.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai apotek herbal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa terampil mengklasifikasi memeriksa urutan tak penting bagi ramuan di apotek herbal (#47).</p>
<h4>Poin bahasan</h4><p>Tinjau ramuan kapsul pada kombinasi pada pemilihan tim, seleksi ke-47.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #47: C(n,r) memodelkan ramuan (apotek herbal).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #47: tetapkan ramuan, hitung kapsul efektif, uji 6&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Paket apotek herbal #47: C(4,1)xC(6,2)=60 (ramuan,kapsul). Tugas #47: 5 dan 7 kuota 1+2=105.</p>
<h4>Batas Cakupan</h4><p>Batas [Kombinasi pada pem|apotek her|46]: hanya kapsul diskrit di apotek herbal, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 8D -&gt; Bab 9 (#47). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Bias #47: tertukar permutasi/sekat saat hitung ramuan apotek herbal.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Kombinasi dengan syarat wajib</h2></summary>
<p><strong>Catatan:</strong> Mengunci anggota wajib terlebih dahulu sebelum memilih sisa kuota.</p>
<details>
<summary><h3>A. Satu anggota harus ikut</h3></summary>
<p><strong>Catatan:</strong> Telaah satu anggota harus ikut memakai toko mainan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mampu mengklasifikasi satu anggota harus ikut bagi balok di toko mainan (#49).</p>
<h4>Poin bahasan</h4><p>Kupas balok potong pada kombinasi dengan syarat wajib, simetri ke-49.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #49: C(n,r) memodelkan balok (toko mainan).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #49: tetapkan balok, hitung potong efektif, uji 8&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 1 balok pada 6 pilihan kuota 3 (toko mainan): C(5,2)=10. Uji nn=7: kunci 15.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kombinasi dengan s|toko maina|48]: hanya potong diskrit di toko mainan, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 8 -&gt; Bab 9B (#49). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Salah #49: tertukar permutasi/sekat saat hitung balok toko mainan.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai galeri foto.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak sanggup menyusun memeriksa hasil bagi bingkai di galeri foto (#50).</p>
<h4>Poin bahasan</h4><p>Bedah bingkai karya pada kombinasi dengan syarat wajib, batasan ke-50.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #50: binom(n,r) memodelkan bingkai (galeri foto).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #50: tetapkan bingkai, hitung karya efektif, uji 9&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 2 bingkai pada 7 pilihan kuota 4 (galeri foto): C(5,2)=10. Uji nn=8: kunci 15.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kombinasi dengan s|galeri fot|49]: hanya karya diskrit di galeri foto, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 9A -&gt; Bab 9C (#50). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Salah #50: tertukar permutasi/sekat saat hitung bingkai galeri foto.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai toko mainan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembelajar bisa membedakan menyimpulkan bagi balok di toko mainan (#51).</p>
<h4>Poin bahasan</h4><p>Sorot balok potong pada kombinasi dengan syarat wajib, kuota ke-51.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #51: H(n,r) memodelkan balok (toko mainan).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #51: tetapkan balok, hitung potong efektif, uji 5&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 1 balok pada 8 pilihan kuota 3 (toko mainan): C(7,2)=21. Uji nn=9: kunci 28.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Kombinasi dengan s|toko maina|50]: hanya potong diskrit di toko mainan, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 9B -&gt; Bab 9D (#51). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Salah #51: tertukar permutasi/sekat saat hitung balok toko mainan.</p>
</details>
<details>
<summary><h3>D. Menuliskan rapi</h3></summary>
<p><strong>Catatan:</strong> Telaah menuliskan rapi memakai galeri foto.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa cakap menjabarkan menuliskan rapi bagi bingkai di galeri foto (#52).</p>
<h4>Poin bahasan</h4><p>Ulas bingkai karya pada kombinasi dengan syarat wajib, sekat ke-52.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #52: nCr memodelkan bingkai (galeri foto).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #52: tetapkan bingkai, hitung karya efektif, uji 6&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 2 bingkai pada 6 pilihan kuota 4 (galeri foto): C(4,2)=6. Uji nn=7: kunci 10.</p>
<h4>Batas Cakupan</h4><p>Batas [Kombinasi dengan s|galeri fot|51]: hanya karya diskrit di galeri foto, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 9C -&gt; Bab 9E (#52). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Salah #52: tertukar permutasi/sekat saat hitung bingkai galeri foto.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil memakai toko mainan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji terampil menghitung mencatat hasil bagi balok di toko mainan (#53).</p>
<h4>Poin bahasan</h4><p>Tinjau balok potong pada kombinasi dengan syarat wajib, seleksi ke-53.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #53: C(n,r) memodelkan balok (toko mainan).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #53: tetapkan balok, hitung potong efektif, uji 7&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Syarat wajib 1 balok pada 7 pilihan kuota 3 (toko mainan): C(6,2)=15. Uji nn=8: kunci 21.</p>
<h4>Batas Cakupan</h4><p>Ranah [Kombinasi dengan s|toko maina|52]: hanya potong diskrit di toko mainan, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 9D -&gt; Bab 10 (#53). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Salah #53: tertukar permutasi/sekat saat hitung balok toko mainan.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Kombinasi dengan syarat larangan</h2></summary>
<p><strong>Catatan:</strong> Menyingkirkan anggota terlarang memakai komplemen atau reduksi semesta.</p>
<details>
<summary><h3>A. Satu anggota tak boleh ikut</h3></summary>
<p><strong>Catatan:</strong> Telaah satu anggota tak boleh ikut memakai komite sains.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Audiens mampu menghitung satu anggota tak boleh ikut bagi panel di komite sains (#55).</p>
<h4>Poin bahasan</h4><p>Kupas panel juri pada kombinasi dengan syarat larangan, simetri ke-55.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #55: C(n,r) memodelkan panel (komite sains).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #55: tetapkan panel, hitung juri efektif, uji 9&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Larang 1 panel dari 7 opsi kuota 3 di komite sains: 20. Soal nn=8: hasil 35.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kombinasi dengan s|komite sai|54]: hanya juri diskrit di komite sains, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 9 -&gt; Bab 10B (#55). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Keliru #55: tertukar permutasi/sekat saat hitung panel komite sains.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai pasar ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca sanggup mengevaluasi memeriksa hasil bagi peti di pasar ikan (#56).</p>
<h4>Poin bahasan</h4><p>Bedah peti ekor pada kombinasi dengan syarat larangan, batasan ke-56.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #56: binom(n,r) memodelkan peti (pasar ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #56: tetapkan peti, hitung ekor efektif, uji 5&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Larang 2 peti dari 8 opsi kuota 3 di pasar ikan: 20. Soal nn=9: hasil 35.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Kombinasi dengan s|pasar ikan|55]: hanya ekor diskrit di pasar ikan, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 10A -&gt; Bab 10C (#56). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Keliru #56: tertukar permutasi/sekat saat hitung peti pasar ikan.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai komite sains.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar bisa merumuskan menyimpulkan bagi panel di komite sains (#57).</p>
<h4>Poin bahasan</h4><p>Sorot panel juri pada kombinasi dengan syarat larangan, kuota ke-57.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #57: H(n,r) memodelkan panel (komite sains).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #57: tetapkan panel, hitung juri efektif, uji 6&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Larang 1 panel dari 9 opsi kuota 3 di komite sains: 56. Soal nn=10: hasil 84.</p>
<h4>Batas Cakupan</h4><p>Batas [Kombinasi dengan s|komite sai|56]: hanya juri diskrit di komite sains, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 10B -&gt; Bab 10D (#57). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Keliru #57: tertukar permutasi/sekat saat hitung panel komite sains.</p>
</details>
<details>
<summary><h3>D. Menuliskan rapi</h3></summary>
<p><strong>Catatan:</strong> Telaah menuliskan rapi memakai pasar ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa cakap mengidentifikasi menuliskan rapi bagi peti di pasar ikan (#58).</p>
<h4>Poin bahasan</h4><p>Ulas peti ekor pada kombinasi dengan syarat larangan, sekat ke-58.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #58: nCr memodelkan peti (pasar ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #58: tetapkan peti, hitung ekor efektif, uji 7&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Larang 2 peti dari 7 opsi kuota 3 di pasar ikan: 10. Soal nn=8: hasil 20.</p>
<h4>Batas Cakupan</h4><p>Ranah [Kombinasi dengan s|pasar ikan|57]: hanya ekor diskrit di pasar ikan, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 10C -&gt; Bab 10E (#58). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Keliru #58: tertukar permutasi/sekat saat hitung peti pasar ikan.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan memilih objek memakai komite sains.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah terampil menguji latihan memilih objek bagi panel di komite sains (#59).</p>
<h4>Poin bahasan</h4><p>Tinjau panel juri pada kombinasi dengan syarat larangan, seleksi ke-59.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #59: C(n,r) memodelkan panel (komite sains).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #59: tetapkan panel, hitung juri efektif, uji 8&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Larang 1 panel dari 8 opsi kuota 3 di komite sains: 35. Soal nn=9: hasil 56.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kombinasi dengan s|komite sai|58]: hanya juri diskrit di komite sains, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 10D -&gt; Bab 10F (#59). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Keliru #59: tertukar permutasi/sekat saat hitung panel komite sains.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai pasar ikan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta mahir membandingkan memeriksa urutan tak penting bagi peti di pasar ikan (#60).</p>
<h4>Poin bahasan</h4><p>Bahas peti ekor pada kombinasi dengan syarat larangan, simetri ke-60.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #60: binom(n,r) memodelkan peti (pasar ikan).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #60: tetapkan peti, hitung ekor efektif, uji 9&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Larang 2 peti dari 9 opsi kuota 3 di pasar ikan: 35. Soal nn=10: hasil 56.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kombinasi dengan s|pasar ikan|59]: hanya ekor diskrit di pasar ikan, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 10E -&gt; Bab 11 (#60). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Keliru #60: tertukar permutasi/sekat saat hitung peti pasar ikan.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Memilih dua kelompok sekaligus</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan dua pemilihan terpisah melalui kaidah perkalian.</p>
<details>
<summary><h3>A. Membagi menjadi dua tim</h3></summary>
<p><strong>Catatan:</strong> Telaah membagi menjadi dua tim memakai orkestra.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak mampu menguji membagi menjadi dua tim bagi alat di orkestra (#61).</p>
<h4>Poin bahasan</h4><p>Kupas alat musisi pada memilih dua kelompok sekaligus, simetri ke-61.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #61: C(n,r) memodelkan alat (orkestra).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #61: tetapkan alat, hitung musisi efektif, uji 5&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Gabungan orkestra #61: C(3,1)xC(5,2)=30 (alat,musisi). Soal #61: 4 dan 6 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Memilih dua kelomp|orkestra|60]: hanya musisi diskrit di orkestra, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 10 -&gt; Bab 11B (#61). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Jebakan #61: tertukar permutasi/sekat saat hitung alat orkestra.</p>
</details>
<details>
<summary><h3>B. Contoh enam orang</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh enam orang memakai lab kimia.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembelajar sanggup membandingkan contoh enam orang bagi reagen di lab kimia (#62).</p>
<h4>Poin bahasan</h4><p>Bedah reagen botol pada memilih dua kelompok sekaligus, batasan ke-62.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #62: binom(n,r) memodelkan reagen (lab kimia).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #62: tetapkan reagen, hitung botol efektif, uji 6&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Multi-grup lab kimia #62: C(4,2)xC(6,2)=90 (reagen,botol). Soal #62: 5 dan 7 kuota 1+2=105.</p>
<h4>Batas Cakupan</h4><p>Batas [Memilih dua kelomp|lab kimia|61]: hanya botol diskrit di lab kimia, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 11A -&gt; Bab 11C (#62). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #62: tertukar permutasi/sekat saat hitung reagen lab kimia.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai orkestra.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa bisa memeriksa memeriksa hasil bagi alat di orkestra (#63).</p>
<h4>Poin bahasan</h4><p>Sorot alat musisi pada memilih dua kelompok sekaligus, kuota ke-63.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #63: H(n,r) memodelkan alat (orkestra).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #63: tetapkan alat, hitung musisi efektif, uji 7&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Skuad orkestra #63: C(5,1)xC(4,2)=30 (alat,musisi). Soal #63: 6 dan 5 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Ranah [Memilih dua kelomp|orkestra|62]: hanya musisi diskrit di orkestra, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 11B -&gt; Bab 11D (#63). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan #63: tertukar permutasi/sekat saat hitung alat orkestra.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai lab kimia.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji cakap menentukan menyimpulkan bagi reagen di lab kimia (#64).</p>
<h4>Poin bahasan</h4><p>Ulas reagen botol pada memilih dua kelompok sekaligus, sekat ke-64.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #64: nCr memodelkan reagen (lab kimia).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #64: tetapkan reagen, hitung botol efektif, uji 8&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Tim lab kimia #64: C(3,2)xC(5,2)=30 (reagen,botol). Soal #64: 4 dan 6 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Pagar [Memilih dua kelomp|lab kimia|63]: hanya botol diskrit di lab kimia, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 11C -&gt; Bab 11E (#64). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #64: tertukar permutasi/sekat saat hitung reagen lab kimia.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai orkestra.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peneliti muda terampil mengaplikasikan memeriksa urutan tak penting bagi alat di orkestra (#65).</p>
<h4>Poin bahasan</h4><p>Tinjau alat musisi pada memilih dua kelompok sekaligus, seleksi ke-65.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #65: C(n,r) memodelkan alat (orkestra).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #65: tetapkan alat, hitung musisi efektif, uji 9&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Paket orkestra #65: C(4,1)xC(6,2)=60 (alat,musisi). Soal #65: 5 dan 7 kuota 1+2=105.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Memilih dua kelomp|orkestra|64]: hanya musisi diskrit di orkestra, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 11D -&gt; Bab 12 (#65). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Jebakan #65: tertukar permutasi/sekat saat hitung alat orkestra.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kombinasi</h2></summary>
<p><strong>Catatan:</strong> Mengurai kekeliruan klasik akibat memasukkan urutan atau salah sekat.</p>
<details>
<summary><h3>A. Memakai rumus permutasi</h3></summary>
<p><strong>Catatan:</strong> Telaah memakai rumus permutasi memakai kotak permen.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaplikasikan memakai rumus permutasi bagi rasa di kotak permen (#67).</p>
<h4>Poin bahasan</h4><p>Kupas rasa permen pada kesalahan umum kombinasi, simetri ke-67.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #67: C(n,r) memodelkan rasa (kotak permen).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #67: tetapkan rasa, hitung permen efektif, uji 6&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Koreksi kotak permen: klaim C(6,4)=360 salah; nilai sah 15. Tugas C(10,2): kunci 45.</p>
<h4>Batas Cakupan</h4><p>Batas [Kesalahan umum kom|kotak perm|66]: hanya permen diskrit di kotak permen, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 11 -&gt; Bab 12B (#67). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #67: tertukar permutasi/sekat saat hitung rasa kotak permen.</p>
</details>
<details>
<summary><h3>B. Salah menerapkan pengulangan</h3></summary>
<p><strong>Catatan:</strong> Telaah salah menerapkan pengulangan memakai gerai donat.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar sanggup mengklasifikasi salah menerapkan pengulangan bagi topping di gerai donat (#68).</p>
<h4>Poin bahasan</h4><p>Bedah topping keping pada kesalahan umum kombinasi, batasan ke-68.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #68: binom(n,r) memodelkan topping (gerai donat).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #68: tetapkan topping, hitung keping efektif, uji 7&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Koreksi gerai donat: klaim C(7,2)=42 salah; nilai sah 21. Tugas C(6,4): kunci 15.</p>
<h4>Batas Cakupan</h4><p>Ranah [Kesalahan umum kom|gerai dona|67]: hanya keping diskrit di gerai donat, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 12A -&gt; Bab 12C (#68). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf #68: tertukar permutasi/sekat saat hitung topping gerai donat.</p>
</details>
<details>
<summary><h3>C. Lupa pembatasan</h3></summary>
<p><strong>Catatan:</strong> Telaah lupa pembatasan memakai kotak permen.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa bisa menyusun lupa pembatasan bagi rasa di kotak permen (#69).</p>
<h4>Poin bahasan</h4><p>Sorot rasa permen pada kesalahan umum kombinasi, kuota ke-69.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #69: H(n,r) memodelkan rasa (kotak permen).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #69: tetapkan rasa, hitung permen efektif, uji 8&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Koreksi kotak permen: klaim C(8,3)=336 salah; nilai sah 56. Tugas C(7,3): kunci 35.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kesalahan umum kom|kotak perm|68]: hanya permen diskrit di kotak permen, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 12B -&gt; Bab 12D (#69). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #69: tertukar permutasi/sekat saat hitung rasa kotak permen.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Telaah cara memperbaiki memakai gerai donat.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah cakap membedakan cara memperbaiki bagi topping di gerai donat (#70).</p>
<h4>Poin bahasan</h4><p>Ulas topping keping pada kesalahan umum kombinasi, sekat ke-70.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #70: nCr memodelkan topping (gerai donat).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #70: tetapkan topping, hitung keping efektif, uji 9&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Koreksi gerai donat: klaim C(9,4)=3024 salah; nilai sah 126. Tugas C(8,2): kunci 28.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kesalahan umum kom|gerai dona|69]: hanya keping diskrit di gerai donat, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 12C -&gt; Bab 12E (#70). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Khilaf #70: tertukar permutasi/sekat saat hitung topping gerai donat.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil memakai kotak permen.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta terampil menjabarkan mencatat hasil bagi rasa di kotak permen (#71).</p>
<h4>Poin bahasan</h4><p>Tinjau rasa permen pada kesalahan umum kombinasi, seleksi ke-71.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #71: C(n,r) memodelkan rasa (kotak permen).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #71: tetapkan rasa, hitung permen efektif, uji 5&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Koreksi kotak permen: klaim C(5,2)=20 salah; nilai sah 10. Tugas C(9,4): kunci 126.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Kesalahan umum kom|kotak perm|70]: hanya permen diskrit di kotak permen, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 12D -&gt; Bab 13 (#71). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #71: tertukar permutasi/sekat saat hitung rasa kotak permen.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan kombinasi dasar</h2></summary>
<p><strong>Catatan:</strong> Melatih ketangkasan berhitung kombinasi dasar dengan berbagai n dan r.</p>
<details>
<summary><h3>A. Soal memilih r</h3></summary>
<p><strong>Catatan:</strong> Telaah soal memilih r memakai gudang buku.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembelajar mampu menjabarkan soal memilih r bagi rak di gudang buku (#73).</p>
<h4>Poin bahasan</h4><p>Kupas rak judul pada latihan kombinasi dasar, simetri ke-73.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #73: C(n,r) memodelkan rak (gudang buku).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #73: tetapkan rak, hitung judul efektif, uji 7&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario gudang buku: ambil 2 rak dari 7 opsi memberi C(7,2)=21. Uji 6 judul pilih 2: jawab 15.</p>
<h4>Batas Cakupan</h4><p>Ranah [Latihan kombinasi |gudang buk|72]: hanya judul diskrit di gudang buku, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 12 -&gt; Bab 13B (#73). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Bias #73: tertukar permutasi/sekat saat hitung rak gudang buku.</p>
</details>
<details>
<summary><h3>B. Soal pembanding dengan permutasi</h3></summary>
<p><strong>Catatan:</strong> Telaah soal pembanding dengan permutasi memakai bengkel kayu.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa sanggup menghitung soal pembanding dengan permutasi bagi perkakas di bengkel kayu (#74).</p>
<h4>Poin bahasan</h4><p>Bedah perkakas unit pada latihan kombinasi dasar, batasan ke-74.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #74: binom(n,r) memodelkan perkakas (bengkel kayu).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #74: tetapkan perkakas, hitung unit efektif, uji 8&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario bengkel kayu: ambil 3 perkakas dari 8 opsi memberi C(8,3)=56. Uji 7 unit pilih 4: jawab 35.</p>
<h4>Batas Cakupan</h4><p>Pagar [Latihan kombinasi |bengkel ka|73]: hanya unit diskrit di bengkel kayu, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 13A -&gt; Bab 13C (#74). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Bias #74: tertukar permutasi/sekat saat hitung perkakas bengkel kayu.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Telaah soal campuran memakai gudang buku.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji bisa mengevaluasi soal campuran bagi rak di gudang buku (#75).</p>
<h4>Poin bahasan</h4><p>Sorot rak judul pada latihan kombinasi dasar, kuota ke-75.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #75: H(n,r) memodelkan rak (gudang buku).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #75: tetapkan rak, hitung judul efektif, uji 9&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario gudang buku: ambil 4 rak dari 9 opsi memberi C(9,4)=126. Uji 8 judul pilih 3: jawab 56.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Latihan kombinasi |gudang buk|74]: hanya judul diskrit di gudang buku, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 13B -&gt; Bab 13D (#75). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Bias #75: tertukar permutasi/sekat saat hitung rak gudang buku.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Telaah pembahasan memakai bengkel kayu.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peneliti muda cakap merumuskan pembahasan bagi perkakas di bengkel kayu (#76).</p>
<h4>Poin bahasan</h4><p>Ulas perkakas unit pada latihan kombinasi dasar, sekat ke-76.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #76: nCr memodelkan perkakas (bengkel kayu).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #76: tetapkan perkakas, hitung unit efektif, uji 5&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario bengkel kayu: ambil 2 perkakas dari 5 opsi memberi C(5,2)=10. Uji 9 unit pilih 2: jawab 36.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Latihan kombinasi |bengkel ka|75]: hanya unit diskrit di bengkel kayu, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 13C -&gt; Bab 13E (#76). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Bias #76: tertukar permutasi/sekat saat hitung perkakas bengkel kayu.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan memilih objek memakai gudang buku.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Audiens terampil mengidentifikasi latihan memilih objek bagi rak di gudang buku (#77).</p>
<h4>Poin bahasan</h4><p>Tinjau rak judul pada latihan kombinasi dasar, seleksi ke-77.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #77: C(n,r) memodelkan rak (gudang buku).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #77: tetapkan rak, hitung judul efektif, uji 6&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario gudang buku: ambil 3 rak dari 6 opsi memberi C(6,3)=20. Uji 10 judul pilih 4: jawab 210.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan kombinasi |gudang buk|76]: hanya judul diskrit di gudang buku, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 13D -&gt; Bab 13F (#77). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Bias #77: tertukar permutasi/sekat saat hitung rak gudang buku.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai bengkel kayu.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mahir menguji memeriksa urutan tak penting bagi perkakas di bengkel kayu (#78).</p>
<h4>Poin bahasan</h4><p>Bahas perkakas unit pada latihan kombinasi dasar, simetri ke-78.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #78: binom(n,r) memodelkan perkakas (bengkel kayu).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #78: tetapkan perkakas, hitung unit efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario bengkel kayu: ambil 4 perkakas dari 7 opsi memberi C(7,4)=35. Uji 6 unit pilih 3: jawab 20.</p>
<h4>Batas Cakupan</h4><p>Ranah [Latihan kombinasi |bengkel ka|77]: hanya unit diskrit di bengkel kayu, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 13E -&gt; Bab 14 (#78). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Bias #78: tertukar permutasi/sekat saat hitung perkakas bengkel kayu.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan bintang garis</h2></summary>
<p><strong>Catatan:</strong> Melatih transformasi distribusi ke persamaan bintang dan garis.</p>
<details>
<summary><h3>A. Soal dua jenis</h3></summary>
<p><strong>Catatan:</strong> Telaah soal dua jenis memakai toko kopi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar mampu mengidentifikasi soal dua jenis bagi biji di toko kopi (#79).</p>
<h4>Poin bahasan</h4><p>Kupas biji kemasan pada latihan bintang garis, simetri ke-79.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #79: C(n,r) memodelkan biji (toko kopi).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #79: tetapkan biji, hitung kemasan efektif, uji 8&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Distribusi #79 (toko kopi): 6 kemasan -&amp;gt; 3 biji = C(8,2)=28. Cek k=4,T=6: 84.</p>
<h4>Batas Cakupan</h4><p>Pagar [Latihan bintang ga|toko kopi|78]: hanya kemasan diskrit di toko kopi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 13 -&gt; Bab 14B (#79). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Salah #79: tertukar permutasi/sekat saat hitung biji toko kopi.</p>
</details>
<details>
<summary><h3>B. Soal tiga jenis</h3></summary>
<p><strong>Catatan:</strong> Telaah soal tiga jenis memakai kebun bunga.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa sanggup menguji soal tiga jenis bagi varietas di kebun bunga (#80).</p>
<h4>Poin bahasan</h4><p>Bedah varietas bibit pada latihan bintang garis, batasan ke-80.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #80: binom(n,r) memodelkan varietas (kebun bunga).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #80: tetapkan varietas, hitung bibit efektif, uji 9&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Alokasi #80 (kebun bunga): 7 bibit -&amp;gt; 4 varietas = C(10,3)=120. Cek k=3,T=7: 36.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Latihan bintang ga|kebun bung|79]: hanya bibit diskrit di kebun bunga, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 14A -&gt; Bab 14C (#80). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Salah #80: tertukar permutasi/sekat saat hitung varietas kebun bunga.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Telaah soal campuran memakai toko kopi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah bisa membandingkan soal campuran bagi biji di toko kopi (#81).</p>
<h4>Poin bahasan</h4><p>Sorot biji kemasan pada latihan bintang garis, kuota ke-81.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #81: H(n,r) memodelkan biji (toko kopi).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #81: tetapkan biji, hitung kemasan efektif, uji 5&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Bagi #81 (toko kopi): 4 kemasan -&amp;gt; 3 biji = C(6,2)=15. Cek k=4,T=5: 56.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Latihan bintang ga|toko kopi|80]: hanya kemasan diskrit di toko kopi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 14B -&gt; Bab 14D (#81). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Salah #81: tertukar permutasi/sekat saat hitung biji toko kopi.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Telaah pembahasan memakai kebun bunga.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta cakap memeriksa pembahasan bagi varietas di kebun bunga (#82).</p>
<h4>Poin bahasan</h4><p>Ulas varietas bibit pada latihan bintang garis, sekat ke-82.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #82: nCr memodelkan varietas (kebun bunga).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #82: tetapkan varietas, hitung bibit efektif, uji 6&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Sebar #82 (kebun bunga): 5 bibit -&amp;gt; 4 varietas = C(8,3)=56. Cek k=3,T=6: 28.</p>
<h4>Batas Cakupan</h4><p>Batas [Latihan bintang ga|kebun bung|81]: hanya bibit diskrit di kebun bunga, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 14C -&gt; Bab 14E (#82). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Salah #82: tertukar permutasi/sekat saat hitung varietas kebun bunga.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai toko kopi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak terampil menentukan memeriksa urutan tak penting bagi biji di toko kopi (#83).</p>
<h4>Poin bahasan</h4><p>Tinjau biji kemasan pada latihan bintang garis, seleksi ke-83.</p>
<h4>Definisi &amp; notasi</h4><p>Kaidah #83: C(n,r) memodelkan biji (toko kopi).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #83: tetapkan biji, hitung kemasan efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Susun #83 (toko kopi): 6 kemasan -&amp;gt; 3 biji = C(8,2)=28. Cek k=4,T=7: 120.</p>
<h4>Batas Cakupan</h4><p>Ranah [Latihan bintang ga|toko kopi|82]: hanya kemasan diskrit di toko kopi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 14D -&gt; Bab 15 (#83). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Salah #83: tertukar permutasi/sekat saat hitung biji toko kopi.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita pemilihan anggota</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan soal cerita kepanitiaan dan logistik ke ekspresi C(n,r).</p>
<details>
<summary><h3>A. Membaca syarat</h3></summary>
<p><strong>Catatan:</strong> Telaah membaca syarat memakai regu pramuka.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa mampu menentukan membaca syarat bagi tenda di regu pramuka (#85).</p>
<h4>Poin bahasan</h4><p>Kupas tenda peserta pada soal cerita pemilihan anggota, simetri ke-85.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #85: C(n,r) memodelkan tenda (regu pramuka).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #85: tetapkan tenda, hitung peserta efektif, uji 9&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Gabungan regu pramuka #85: C(3,1)xC(6,2)=45 (tenda,peserta). Soal #85: 4 dan 7 kuota 1+2=84.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Soal cerita pemili|regu pramu|84]: hanya peserta diskrit di regu pramuka, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 14 -&gt; Bab 15B (#85). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Keliru #85: tertukar permutasi/sekat saat hitung tenda regu pramuka.</p>
</details>
<details>
<summary><h3>B. Memilih rumus</h3></summary>
<p><strong>Catatan:</strong> Telaah memilih rumus memakai kantor pos.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji sanggup mengaplikasikan memilih rumus bagi prangko di kantor pos (#86).</p>
<h4>Poin bahasan</h4><p>Bedah prangko lembar pada soal cerita pemilihan anggota, batasan ke-86.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #86: binom(n,r) memodelkan prangko (kantor pos).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #86: tetapkan prangko, hitung lembar efektif, uji 5&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Multi-grup kantor pos #86: C(4,2)xC(4,2)=36 (prangko,lembar). Soal #86: 5 dan 5 kuota 1+2=50.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Soal cerita pemili|kantor pos|85]: hanya lembar diskrit di kantor pos, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 15A -&gt; Bab 15C (#86). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Keliru #86: tertukar permutasi/sekat saat hitung prangko kantor pos.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Telaah menghitung memakai regu pramuka.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peneliti muda bisa mengklasifikasi menghitung bagi tenda di regu pramuka (#87).</p>
<h4>Poin bahasan</h4><p>Sorot tenda peserta pada soal cerita pemilihan anggota, kuota ke-87.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #87: H(n,r) memodelkan tenda (regu pramuka).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #87: tetapkan tenda, hitung peserta efektif, uji 6&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Skuad regu pramuka #87: C(5,1)xC(5,2)=50 (tenda,peserta). Soal #87: 6 dan 6 kuota 1+2=90.</p>
<h4>Batas Cakupan</h4><p>Batas [Soal cerita pemili|regu pramu|86]: hanya peserta diskrit di regu pramuka, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 15B -&gt; Bab 15D (#87). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Keliru #87: tertukar permutasi/sekat saat hitung tenda regu pramuka.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai kantor pos.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Audiens cakap menyusun menyimpulkan bagi prangko di kantor pos (#88).</p>
<h4>Poin bahasan</h4><p>Ulas prangko lembar pada soal cerita pemilihan anggota, sekat ke-88.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #88: nCr memodelkan prangko (kantor pos).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #88: tetapkan prangko, hitung lembar efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Tim kantor pos #88: C(3,2)xC(6,2)=45 (prangko,lembar). Soal #88: 4 dan 7 kuota 1+2=84.</p>
<h4>Batas Cakupan</h4><p>Ranah [Soal cerita pemili|kantor pos|87]: hanya lembar diskrit di kantor pos, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 15C -&gt; Bab 15E (#88). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Keliru #88: tertukar permutasi/sekat saat hitung prangko kantor pos.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil memakai regu pramuka.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil membedakan mencatat hasil bagi tenda di regu pramuka (#89).</p>
<h4>Poin bahasan</h4><p>Tinjau tenda peserta pada soal cerita pemilihan anggota, seleksi ke-89.</p>
<h4>Definisi &amp; notasi</h4><p>Notasi #89: C(n,r) memodelkan tenda (regu pramuka).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #89: tetapkan tenda, hitung peserta efektif, uji 8&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Paket regu pramuka #89: C(4,1)xC(4,2)=24 (tenda,peserta). Soal #89: 5 dan 5 kuota 1+2=50.</p>
<h4>Batas Cakupan</h4><p>Pagar [Soal cerita pemili|regu pramu|88]: hanya peserta diskrit di regu pramuka, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 15D -&gt; Bab 16 (#89). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Keliru #89: tertukar permutasi/sekat saat hitung tenda regu pramuka.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir besar kombinasi</h2></summary>
<p><strong>Catatan:</strong> Menaksir besaran nilai binomial tanpa menguraikan faktorial penuh.</p>
<details>
<summary><h3>A. Membandingkan dengan permutasi</h3></summary>
<p><strong>Catatan:</strong> Telaah membandingkan dengan permutasi memakai klinik gizi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mahasiswa mampu membedakan membandingkan dengan permutasi bagi suplemen di klinik gizi (#91).</p>
<h4>Poin bahasan</h4><p>Kupas suplemen tablet pada menaksir besar kombinasi, simetri ke-91.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #91: C(n,r) memodelkan suplemen (klinik gizi).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #91: tetapkan suplemen, hitung tablet efektif, uji 5&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Gabungan klinik gizi #91: C(3,1)xC(4,2)=18 (suplemen,tablet). Tugas #91: 4 dan 5 kuota 1+2=40.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Menaksir besar kom|klinik giz|90]: hanya tablet diskrit di klinik gizi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 15 -&gt; Bab 16B (#91). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #91: tertukar permutasi/sekat saat hitung suplemen klinik gizi.</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Telaah contoh pembanding memakai toko roti.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah sanggup menjabarkan contoh pembanding bagi varian di toko roti (#92).</p>
<h4>Poin bahasan</h4><p>Bedah varian roti pada menaksir besar kombinasi, batasan ke-92.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #92: binom(n,r) memodelkan varian (toko roti).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #92: tetapkan varian, hitung roti efektif, uji 6&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Multi-grup toko roti #92: C(4,2)xC(5,2)=60 (varian,roti). Tugas #92: 5 dan 6 kuota 1+2=75.</p>
<h4>Batas Cakupan</h4><p>Batas [Menaksir besar kom|toko roti|91]: hanya roti diskrit di toko roti, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 16A -&gt; Bab 16C (#92). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Jebakan #92: tertukar permutasi/sekat saat hitung varian toko roti.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa hasil memakai klinik gizi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta bisa menghitung memeriksa hasil bagi suplemen di klinik gizi (#93).</p>
<h4>Poin bahasan</h4><p>Sorot suplemen tablet pada menaksir besar kombinasi, kuota ke-93.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #93: H(n,r) memodelkan suplemen (klinik gizi).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #93: tetapkan suplemen, hitung tablet efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Skuad klinik gizi #93: C(5,1)xC(6,2)=75 (suplemen,tablet). Tugas #93: 6 dan 7 kuota 1+2=126.</p>
<h4>Batas Cakupan</h4><p>Ranah [Menaksir besar kom|klinik giz|92]: hanya tablet diskrit di klinik gizi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 16B -&gt; Bab 16D (#93). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #93: tertukar permutasi/sekat saat hitung suplemen klinik gizi.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai toko roti.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak cakap mengevaluasi menyimpulkan bagi varian di toko roti (#94).</p>
<h4>Poin bahasan</h4><p>Ulas varian roti pada menaksir besar kombinasi, sekat ke-94.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #94: nCr memodelkan varian (toko roti).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #94: tetapkan varian, hitung roti efektif, uji 8&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Tim toko roti #94: C(3,2)xC(4,2)=18 (varian,roti). Tugas #94: 4 dan 5 kuota 1+2=40.</p>
<h4>Batas Cakupan</h4><p>Pagar [Menaksir besar kom|toko roti|93]: hanya roti diskrit di toko roti, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 16C -&gt; Bab 16E (#94). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Jebakan #94: tertukar permutasi/sekat saat hitung varian toko roti.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Telaah latihan memilih objek memakai klinik gizi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembelajar terampil merumuskan latihan memilih objek bagi suplemen di klinik gizi (#95).</p>
<h4>Poin bahasan</h4><p>Tinjau suplemen tablet pada menaksir besar kombinasi, seleksi ke-95.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #95: C(n,r) memodelkan suplemen (klinik gizi).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #95: tetapkan suplemen, hitung tablet efektif, uji 9&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Paket klinik gizi #95: C(4,1)xC(5,2)=40 (suplemen,tablet). Tugas #95: 5 dan 6 kuota 1+2=75.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Menaksir besar kom|klinik giz|94]: hanya tablet diskrit di klinik gizi, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 16D -&gt; Bab 16F (#95). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Jebakan #95: tertukar permutasi/sekat saat hitung suplemen klinik gizi.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai toko roti.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa mahir mengidentifikasi memeriksa urutan tak penting bagi varian di toko roti (#96).</p>
<h4>Poin bahasan</h4><p>Bahas varian roti pada menaksir besar kombinasi, simetri ke-96.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus #96: binom(n,r) memodelkan varian (toko roti).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #96: tetapkan varian, hitung roti efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Koleksi toko roti #96: C(5,2)xC(6,2)=150 (varian,roti). Tugas #96: 6 dan 7 kuota 1+2=126.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Menaksir besar kom|toko roti|95]: hanya roti diskrit di toko roti, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 16E -&gt; Bab 17 (#96). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Jebakan #96: tertukar permutasi/sekat saat hitung varian toko roti.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan kombinasi berlapis</h2></summary>
<p><strong>Catatan:</strong> Menyusun solusi berlapis yang menggabungkan wajib, larangan, dan multi-grup.</p>
<details>
<summary><h3>A. Membaca soal</h3></summary>
<p><strong>Catatan:</strong> Telaah membaca soal memakai koper trip.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pengkaji mampu merumuskan membaca soal bagi busana di koper trip (#97).</p>
<h4>Poin bahasan</h4><p>Kupas busana helai pada gabungan kombinasi berlapis, simetri ke-97.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #97: C(n,r) memodelkan busana (koper trip).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #97: tetapkan busana, hitung helai efektif, uji 6&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Gabungan koper trip #97: C(3,1)xC(5,2)=30 (busana,helai). Uji #97: 4 dan 6 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Batas [Gabungan kombinasi|koper trip|96]: hanya helai diskrit di koper trip, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 16 -&gt; Bab 17B (#97). Sumber: Levin (2019) §1.2.</p>
<h4>Kesalahan umum</h4><p>Khilaf #97: tertukar permutasi/sekat saat hitung busana koper trip.</p>
</details>
<details>
<summary><h3>B. Memecah tahap</h3></summary>
<p><strong>Catatan:</strong> Telaah memecah tahap memakai kafetaria.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peneliti muda sanggup mengidentifikasi memecah tahap bagi menu di kafetaria (#98).</p>
<h4>Poin bahasan</h4><p>Bedah menu porsi pada gabungan kombinasi berlapis, batasan ke-98.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #98: binom(n,r) memodelkan menu (kafetaria).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #98: tetapkan menu, hitung porsi efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Multi-grup kafetaria #98: C(4,2)xC(6,2)=90 (menu,porsi). Uji #98: 5 dan 7 kuota 1+2=105.</p>
<h4>Batas Cakupan</h4><p>Ranah [Gabungan kombinasi|kafetaria|97]: hanya porsi diskrit di kafetaria, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 17A -&gt; Bab 17C (#98). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #98: tertukar permutasi/sekat saat hitung menu kafetaria.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Telaah menghitung memakai koper trip.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Audiens bisa menguji menghitung bagi busana di koper trip (#99).</p>
<h4>Poin bahasan</h4><p>Sorot busana helai pada gabungan kombinasi berlapis, kuota ke-99.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #99: H(n,r) memodelkan busana (koper trip).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #99: tetapkan busana, hitung helai efektif, uji 8&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Skuad koper trip #99: C(5,1)xC(4,2)=30 (busana,helai). Uji #99: 6 dan 5 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Pagar [Gabungan kombinasi|koper trip|98]: hanya helai diskrit di koper trip, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 17B -&gt; Bab 17D (#99). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Khilaf #99: tertukar permutasi/sekat saat hitung busana koper trip.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa memakai kafetaria.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca cakap membandingkan memeriksa bagi menu di kafetaria (#100).</p>
<h4>Poin bahasan</h4><p>Ulas menu porsi pada gabungan kombinasi berlapis, sekat ke-100.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #100: nCr memodelkan menu (kafetaria).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #100: tetapkan menu, hitung porsi efektif, uji 9&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Tim kafetaria #100: C(3,2)xC(5,2)=30 (menu,porsi). Uji #100: 4 dan 6 kuota 1+2=60.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Gabungan kombinasi|kafetaria|99]: hanya porsi diskrit di kafetaria, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 17C -&gt; Bab 17E (#100). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Khilaf #100: tertukar permutasi/sekat saat hitung menu kafetaria.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa urutan tak penting memakai koper trip.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pelajar terampil memeriksa memeriksa urutan tak penting bagi busana di koper trip (#101).</p>
<h4>Poin bahasan</h4><p>Tinjau busana helai pada gabungan kombinasi berlapis, seleksi ke-101.</p>
<h4>Definisi &amp; notasi</h4><p>Simbol #101: C(n,r) memodelkan busana (koper trip).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #101: tetapkan busana, hitung helai efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Paket koper trip #101: C(4,1)xC(6,2)=60 (busana,helai). Uji #101: 5 dan 7 kuota 1+2=105.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Gabungan kombinasi|koper trip|100]: hanya helai diskrit di koper trip, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 17D -&gt; Bab 18 (#101). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Khilaf #101: tertukar permutasi/sekat saat hitung busana koper trip.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pemilihan pengurus</h2></summary>
<p><strong>Catatan:</strong> Mensintesis seluruh teknik pada kajian kasus pemilihan pengurus organisasi.</p>
<details>
<summary><h3>A. Membaca syarat jabatan</h3></summary>
<p><strong>Catatan:</strong> Telaah membaca syarat jabatan memakai skuad futsal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Penelaah mampu memeriksa membaca syarat jabatan bagi posisi di skuad futsal (#103).</p>
<h4>Poin bahasan</h4><p>Kupas posisi pemain pada kajian kasus pemilihan pengurus, simetri ke-103.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #103: C(n,r) memodelkan posisi (skuad futsal).</p>
<h4>Rumus &amp; prosedur</h4><p>Tahap #103: tetapkan posisi, hitung pemain efektif, uji 7&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Gabungan skuad futsal #103: C(3,1)xC(6,2)=45 (posisi,pemain). Cek #103: 4 dan 7 kuota 1+2=84.</p>
<h4>Batas Cakupan</h4><p>Ranah [Kajian kasus pemil|skuad futs|102]: hanya pemain diskrit di skuad futsal, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 17 -&gt; Bab 18B (#103). Sumber: Levin (2019) §1.5.</p>
<h4>Kesalahan umum</h4><p>Bias #103: tertukar permutasi/sekat saat hitung posisi skuad futsal.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Telaah menghitung memakai penerbit.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Peserta sanggup menentukan menghitung bagi naskah di penerbit (#104).</p>
<h4>Poin bahasan</h4><p>Bedah naskah berkas pada kajian kasus pemilihan pengurus, batasan ke-104.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #104: binom(n,r) memodelkan naskah (penerbit).</p>
<h4>Rumus &amp; prosedur</h4><p>Alur #104: tetapkan naskah, hitung berkas efektif, uji 8&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Multi-grup penerbit #104: C(4,2)xC(4,2)=36 (naskah,berkas). Cek #104: 5 dan 5 kuota 1+2=50.</p>
<h4>Batas Cakupan</h4><p>Pagar [Kajian kasus pemil|penerbit|103]: hanya berkas diskrit di penerbit, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 18A -&gt; Bab 18C (#104). Sumber: Rosen (2019) §6.3.</p>
<h4>Kesalahan umum</h4><p>Bias #104: tertukar permutasi/sekat saat hitung naskah penerbit.</p>
</details>
<details>
<summary><h3>C. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Telaah memeriksa memakai skuad futsal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Khalayak bisa mengaplikasikan memeriksa bagi posisi di skuad futsal (#105).</p>
<h4>Poin bahasan</h4><p>Sorot posisi pemain pada kajian kasus pemilihan pengurus, kuota ke-105.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #105: H(n,r) memodelkan posisi (skuad futsal).</p>
<h4>Rumus &amp; prosedur</h4><p>Cara #105: tetapkan posisi, hitung pemain efektif, uji 9&gt;=3.</p>
<h4>Contoh &amp; latihan</h4><p>Skuad skuad futsal #105: C(5,1)xC(5,2)=50 (posisi,pemain). Cek #105: 6 dan 6 kuota 1+2=90.</p>
<h4>Batas Cakupan</h4><p>Cakupan [Kajian kasus pemil|skuad futs|104]: hanya pemain diskrit di skuad futsal, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 18B -&gt; Bab 18D (#105). Sumber: Rosen (2019) §6.5.</p>
<h4>Kesalahan umum</h4><p>Bias #105: tertukar permutasi/sekat saat hitung posisi skuad futsal.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Telaah menyimpulkan memakai penerbit.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembelajar cakap mengklasifikasi menyimpulkan bagi naskah di penerbit (#106).</p>
<h4>Poin bahasan</h4><p>Ulas naskah berkas pada kajian kasus pemilihan pengurus, sekat ke-106.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #106: nCr memodelkan naskah (penerbit).</p>
<h4>Rumus &amp; prosedur</h4><p>Skema #106: tetapkan naskah, hitung berkas efektif, uji 5&gt;=4.</p>
<h4>Contoh &amp; latihan</h4><p>Tim penerbit #106: C(3,2)xC(6,2)=45 (naskah,berkas). Cek #106: 4 dan 7 kuota 1+2=84.</p>
<h4>Batas Cakupan</h4><p>Lingkup [Kajian kasus pemil|penerbit|105]: hanya berkas diskrit di penerbit, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 18C -&gt; Bab 18E (#106). Sumber: Brualdi (2010) §2.4.</p>
<h4>Kesalahan umum</h4><p>Bias #106: tertukar permutasi/sekat saat hitung naskah penerbit.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Telaah mencatat hasil memakai skuad futsal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Siswa terampil menyusun mencatat hasil bagi posisi di skuad futsal (#107).</p>
<h4>Poin bahasan</h4><p>Tinjau posisi pemain pada kajian kasus pemilihan pengurus, seleksi ke-107.</p>
<h4>Definisi &amp; notasi</h4><p>Lambang #107: C(n,r) memodelkan posisi (skuad futsal).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah #107: tetapkan posisi, hitung pemain efektif, uji 6&gt;=2.</p>
<h4>Contoh &amp; latihan</h4><p>Paket skuad futsal #107: C(4,1)xC(4,2)=24 (posisi,pemain). Cek #107: 5 dan 5 kuota 1+2=50.</p>
<h4>Batas Cakupan</h4><p>Batas [Kajian kasus pemil|skuad futs|106]: hanya pemain diskrit di skuad futsal, bukan siklis/merpati.</p>
<h4>Keterkaitan</h4><p>Bab 18D -&gt; Buku 06 (#107). Sumber: Brualdi (2010) §2.5.</p>
<h4>Kesalahan umum</h4><p>Bias #107: tertukar permutasi/sekat saat hitung posisi skuad futsal.</p>
</details>
</details>

<details><summary><h2>Daftar Pustaka Utama</h2></summary><p><strong>Catatan:</strong> Rujukan kombinatorika resmi untuk Bab 1 hingga Bab 18 Buku 05.</p><ul>
<li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (5th ed., Ch. 2.4-2.5). Pearson Education.</li>
<li>Levin, O. (2019). <em>Discrete Mathematics: An Open Introduction</em> (§1.2 &amp; §1.5 Stars and Bars). University of Northern Colorado. <a href="https://discrete.openmathbooks.org/dmoi2/">https://discrete.openmathbooks.org/dmoi2/</a></li>
<li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., §6.3 &amp; §6.5). McGraw-Hill Education.</li></ul></details>

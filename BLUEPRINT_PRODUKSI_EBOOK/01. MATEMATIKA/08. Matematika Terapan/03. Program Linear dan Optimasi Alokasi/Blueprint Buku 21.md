<h1>Pemrograman Integer dan Keputusan Biner</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Buku 21 membahas pemrograman bilangan bulat murni, relaksasi linear, bahaya pembulatan naif, metode cabang dan batas beserta pohon dan tabelnya, peubah biner ya-tidak, kendala saling meniadakan, aktivasi Big-$M$, prasyarat urutan, model ransel biner 0-1, formulasi MILP, pengukuran celah integritas, serta kajian kasus lokasi gudang. Masalah penugasan berada pada Buku 20 dan optimasi nonlinier pada Buku 22.</p>

<p><strong>Catatan:</strong> Blueprint Buku 21 terdiri atas 18 bab dan 96 subbab (5–6 subbab per bab) sebagai panduan penulisan buku ajar Matematika Terapan dalam Bahasa Indonesia baku. Seluruh titik LP, solusi bulat, sisa kendala, kombinasi ransel biner, dan evaluasi biaya lokasi gudang telah dihitung dan diverifikasi eksak.</p>

<ul>
  <li>Bab 1: Gagasan peubah bilangan bulat (6 subbab)</li>
  <li>Bab 2: Relaksasi linear (5 subbab)</li>
  <li>Bab 3: Pembulatan biasa dan bahayanya (5 subbab)</li>
  <li>Bab 4: Metode cabang dan batas (6 subbab)</li>
  <li>Bab 5: Pohon pencabangan (5 subbab)</li>
  <li>Bab 6: Peubah biner untuk memilih (5 subbab)</li>
  <li>Bab 7: Kendala saling meniadakan (6 subbab)</li>
  <li>Bab 8: Kendala syarat pengaktifan (5 subbab)</li>
  <li>Bab 9: Kendala urutan pemilihan (5 subbab)</li>
  <li>Bab 10: Model pemilihan proyek terbatas anggaran (6 subbab)</li>
  <li>Bab 11: Tabel cabang dan batas (5 subbab)</li>
  <li>Bab 12: Kesalahan umum pemrograman integer (5 subbab)</li>
  <li>Bab 13: Latihan peubah bulat (6 subbab)</li>
  <li>Bab 14: Latihan peubah biner (5 subbab)</li>
  <li>Bab 15: Soal cerita pembelian armada (5 subbab)</li>
  <li>Bab 16: Menaksir biaya pembulatan (6 subbab)</li>
  <li>Bab 17: Gabungan bulat dan biner (5 subbab)</li>
  <li>Bab 18: Kajian kasus pemilihan lokasi gudang (5 subbab)</li>
</ul>

<details><summary><h2>Bab 1: Gagasan peubah bilangan bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa keputusan diskret seperti armada atau mesin menuntut peubah bulat.</p>

<details><summary><h3>A. Hasil harus utuh</h3></summary>
<p><strong>Brief:</strong> Membahas hasil harus utuh pada studi traktor dan ekskavator (kode 1A, plafon 11 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan hasil harus utuh untuk traktor dan ekskavator hingga optimum bulat (2, 2) bernilai 18.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (4; 5) bagi traktor dan ekskavator.</li><li>Dua kendala sumber daya ditulis $3x+2y\le 11$ serta $2x+3y\le 10$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}4$ ($2{,}22\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{1A}, y_{1A} \in \mathbb{Z}_{\ge 0}$ mencatat unit traktor dan ekskavator; vektor batas kanan $b_{1A}=(11,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=4x+5y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{1A}=18$; (4) Cek sisa (1; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1A): Model traktor dan ekskavator memberi titik LP $(2{,}6;\,1{,}6)\Rightarrow 18{,}4$ dan optimum bulat $(2,\,2)\Rightarrow 18$ (celah $0{,}4$ / $2{,}22\%$).</li><li>Latihan (1A): Bandingkan titik optimum $(2,\,2)$ dengan kandidat layak $(1,\,2)$. Kunci: nilai kandidat 14 (lebih rendah 4); sisa optimum (1; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 1A berada pada hasil harus utuh (gagasan peubah bilangan bulat); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Buku 20 dan mengantar ke Subbab 1.B; Sumber: Hillier & Lieberman (2021), Bab 12 (pengantar pemrograman integer).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}6;\,1{,}6)$ pada 1A sebagai solusi akhir tanpa uji kelayakan traktor dan ekskavator.</p>
</details>

<details><summary><h3>B. Contoh jumlah bus</h3></summary>
<p><strong>Brief:</strong> Model jumlah bus sebagai peubah bilangan bulat untuk memenuhi kebutuhan tempat duduk dengan biaya minimum; bandingkan hasil relaksasi program linear (LP) dan program integer (IP).</p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan jumlah bus kecil dan bus besar sebagai peubah, menerapkan kendala kapasitas penumpang, serta menjelaskan mengapa solusi LP dapat berbeda dari solusi IP.</p>
<h4>Poin bahasan</h4>
<ul><li>Jumlah bus harus berupa bilangan bulat tak negatif.</li><li>Kapasitas setiap jenis bus membentuk kendala pemenuhan kebutuhan tempat duduk.</li><li>Relaksasi LP mengizinkan nilai pecahan, sedangkan IP membatasi jumlah bus ke bilangan bulat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>x</em> menyatakan jumlah bus kecil berkapasitas 20 tempat duduk dan berbiaya 300 satuan per bus, sedangkan <em>y</em> menyatakan jumlah bus besar berkapasitas 50 tempat duduk dan berbiaya 700 satuan per bus. Untuk mengangkut sedikitnya 90 penumpang, kendalanya ialah 20<em>x</em> + 50<em>y</em> ≥ 90. Jumlah bus memenuhi <em>x</em>, <em>y</em> ∈ ℤ<sub>≥0</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Minimalkan biaya <em>C</em> = 300<em>x</em> + 700<em>y</em>, dengan kendala 20<em>x</em> + 50<em>y</em> ≥ 90 dan <em>x</em>, <em>y</em> ∈ ℤ<sub>≥0</sub>. Untuk relaksasi LP, lepaskan syarat bilangan bulat: solusi termurah ialah <em>x</em> = 0, <em>y</em> = 1,8, dengan kapasitas 50 × 1,8 = 90 dan biaya 700 × 1,8 = 1.260. Solusi itu tidak dapat dijalankan sebagai jumlah bus. Pada IP, <em>x</em> = 2 dan <em>y</em> = 1 memenuhi 20 × 2 + 50 × 1 = 90 dengan biaya 300 × 2 + 700 × 1 = 1.300; kombinasi ini berbiaya minimum di antara pasangan bilangan bulat yang memenuhi kendala.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk kebutuhan 90 tempat duduk, LP menghasilkan 1,8 bus besar dengan biaya 1.260 satuan, sedangkan IP memilih 2 bus kecil dan 1 bus besar dengan biaya 1.300 satuan.</li><li>Latihan: Jika kebutuhan naik menjadi 120 tempat duduk dengan kapasitas dan biaya yang sama, tentukan solusi IP berbiaya minimum. Kunci: 1 bus kecil dan 2 bus besar; kapasitas 20 + 100 = 120 tempat duduk, biaya 300 + 1.400 = 1.700 satuan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Model ini hanya mencakup kapasitas tempat duduk, biaya per bus, dan keharusan jumlah bus berupa bilangan bulat. Rute, jadwal, ketersediaan armada, serta kapasitas bagasi tidak dimodelkan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.A dan mengantar ke Subbab 1.C; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (pengantar pemrograman integer).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai pecahan dari LP sebagai jumlah bus yang dapat dioperasikan; menulis kapasitas total sebagai batas atas padahal kebutuhan dirumuskan sebagai batas bawah; atau menghilangkan syarat bilangan bulat pada model IP.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi traktor dan ekskavator (kode 1C, plafon 15 dan 16).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk traktor dan ekskavator hingga optimum bulat (2, 4) bernilai 40.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (6; 7) bagi traktor dan ekskavator.</li><li>Dua kendala sumber daya ditulis $3x+2y\le 15$ serta $2x+3y\le 16$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}8$ ($2\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{1C}, y_{1C} \in \mathbb{Z}_{\ge 0}$ mencatat unit traktor dan ekskavator; vektor batas kanan $b_{1C}=(15,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=6x+7y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{1C}=40$; (4) Cek sisa (1; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1C): Model traktor dan ekskavator memberi titik LP $(2{,}6;\,3{,}6)\Rightarrow 40{,}8$ dan optimum bulat $(2,\,4)\Rightarrow 40$ (celah $0{,}8$ / $2\%$).</li><li>Latihan (1C): Bandingkan titik optimum $(2,\,4)$ dengan kandidat layak $(1,\,4)$. Kunci: nilai kandidat 34 (lebih rendah 6); sisa optimum (1; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 1C berada pada memeriksa hasil (gagasan peubah bilangan bulat); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.B dan mengantar ke Subbab 1.D; Sumber: Hillier & Lieberman (2021), Bab 12 (pengantar pemrograman integer).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}6;\,3{,}6)$ pada 1C sebagai solusi akhir tanpa uji kelayakan traktor dan ekskavator.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum penerapan syarat keutuhan pada model produksi traktor dan ekskavator dengan batas sumber daya 17 dan 19.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan solusi bulat terbaik untuk model tersebut, yaitu produksi 2 traktor dan 5 ekskavator dengan nilai objektif 69.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontribusi traktor dan ekskavator terhadap fungsi tujuan masing-masing sebesar 7 dan 11.</li><li>Kapasitas sumber daya dimodelkan melalui kendala \(3x+2y\le17\) dan \(2x+3y\le19\).</li><li>Perbedaan nilai optimum relaksasi dan optimum bulat adalah \(0{,}6667\), setara sekitar \(0{,}97\%\) dari nilai relaksasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah \(x_{1D},y_{1D}\in\mathbb{Z}_{\ge0}\) menyatakan jumlah traktor dan ekskavator yang diproduksi. Batas kanan kendala dinyatakan dengan \(b_{1D}=(17,19)\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bangun model \(\max Z=7x+11y\) dengan kedua kendala sumber daya. Relaksasi kontinu menghasilkan titik optimum \((0;\,6{,}3333)\) dengan \(Z=69{,}6667\). Setelah \(x\) dan \(y\) diwajibkan bernilai bulat tak negatif, solusi terbaik adalah \((2,5)\), sehingga \(Z^*_{1D}=69\). Substitusi solusi ini ke kendala memberikan sisa kapasitas \((1;0)\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1D): Relaksasi model traktor–ekskavator mencapai \((0;\,6{,}3333)\) dengan nilai 69,6667. Dengan pembatasan bilangan bulat, optimum menjadi \((2,5)\) dengan nilai 69; celahnya \(0{,}6667\), atau sekitar \(0{,}97\%\).</li><li>Latihan (1D): Bandingkan \((2,5)\) dengan kandidat layak \((1,5)\). Kunci: nilai kandidat adalah 62, yakni 7 lebih rendah; sisa kapasitas pada solusi optimum adalah \((1;0)\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan Subbab 1.D dibatasi pada simpulan mengenai peubah bilangan bulat. Pemodelan nonlinier dibahas dalam Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.C dan mengantar ke Subbab 1.E; Sumber: Hillier & Lieberman (2021), Bab 12 (pengantar pemrograman integer).</p>
<h4>Kesalahan umum</h4>
<p>Menerima titik pecahan \((0;\,6{,}3333)\) sebagai solusi akhir model 1D. Titik itu hanya memenuhi relaksasi kontinu, bukan syarat bahwa jumlah traktor dan ekskavator harus berupa bilangan bulat.</p>
</details>

<details><summary><h3>E. Kendala biner pembelian mesin dan pelatihan</h3></summary>
<p><strong>Brief:</strong> Menyusun kendala biner dari keputusan pembelian mesin jahit industri dan paket pelatihan operator, dengan perhatian pada batas anggaran dan keterkaitan antar-keputusan.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyatakan keputusan ya/tidak dengan peubah biner, menerjemahkan batas sumber daya dan syarat keterkaitan ke dalam pertidaksamaan, serta memeriksa kelayakan kombinasi keputusan.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna nilai 0 dan 1 untuk keputusan pembelian unit mesin serta paket pelatihan.</li><li>Penyusunan kendala anggaran dan batas jumlah pembelian dari data kuantitatif.</li><li>Pemodelan syarat bahwa jumlah paket pelatihan mencukupi jumlah mesin yang dibeli.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan m₁ dan m₂ menyatakan keputusan membeli masing-masing unit mesin jahit industri pertama dan kedua; p₁, p₂, dan p₃ menyatakan keputusan membeli masing-masing paket pelatihan operator. Untuk setiap peubah tersebut, nilai 1 berarti dibeli dan nilai 0 berarti tidak dibeli. Seluruh peubah memenuhi m₁, m₂, p₁, p₂, p₃ ∈ {0, 1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika harga satu mesin Rp6.400.000 dan harga satu paket pelatihan Rp2.400.000, sedangkan anggaran paling banyak Rp18.400.000, kendala biaya ialah 6.400.000(m₁ + m₂) + 2.400.000(p₁ + p₂ + p₃) ≤ 18.400.000. Syarat satu paket untuk setiap mesin yang dibeli dinyatakan sebagai p₁ + p₂ + p₃ ≥ m₁ + m₂. Batas ketersediaan ditulis m₁ + m₂ ≤ 2 dan p₁ + p₂ + p₃ ≤ 3. Sebagai pemeriksaan, pembelian dua mesin dan dua paket memerlukan Rp12.800.000 + Rp4.800.000 = Rp17.600.000, sehingga masih berada Rp800.000 di bawah anggaran.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk m₁ = 1, m₂ = 1, p₁ = 1, p₂ = 1, dan p₃ = 0, periksa setiap kendala. Jumlah mesin 2, jumlah paket 2, dan biaya Rp17.600.000; kombinasi ini memenuhi batas jumlah, syarat pelatihan, dan anggaran.</li><li>Susun kendala untuk skenario dengan anggaran Rp15.200.000, harga mesin tetap Rp6.400.000 per unit, dan harga paket tetap Rp2.400.000 per paket. Sertakan syarat satu paket per mesin serta batas paling banyak dua mesin dan tiga paket.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas formulasi kendala untuk keputusan diskret ya/tidak dan pemeriksaan kelayakan sederhana. Optimasi fungsi tujuan, variabel bilangan bulat umum, serta metode penyelesaian pemrograman integer tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.D dan mengantar ke Subbab 1.F; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (pengantar pemrograman integer).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering muncul meliputi penggunaan pertidaksamaan terbalik pada syarat kecukupan paket, penghilangan batas domain {0, 1}, pencampuran satuan rupiah dengan jutaan rupiah, dan penggunaan kendala jumlah paket yang tidak sesuai dengan jumlah mesin. Periksa kembali arti setiap peubah, arah pertidaksamaan, serta total biaya sebelum menyatakan suatu kombinasi layak.</p>
</details>

<details><summary><h3>F. Uji batas percabangan jumlah kontainer</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperlihatkan cara memeriksa percabangan pada peubah jumlah kontainer agar batas cabang, kelayakan, dan solusi bilangan bulat dapat diverifikasi.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membentuk dua cabang dari nilai pecahan pada relaksasi kontinu, lalu menentukan kelayakan dan nilai terbaik yang dapat dicapai pada masing-masing cabang.</p>
<h4>Poin bahasan</h4>
<ul><li>Percabangan pada nilai peubah yang tidak bulat dengan batas bilangan bulat terdekat.</li><li>Pemeriksaan kelayakan cabang terhadap kapasitas dan batas domain.</li><li>Penggunaan solusi bilangan bulat terbaik sementara untuk menilai apakah cabang masih perlu diperiksa.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan K menyatakan jumlah kontainer yang ditangani di pelabuhan, dengan K bilangan bulat taknegatif. Nilai relaksasi kontinu boleh pecahan; jika nilainya K = 12,5, cabang dibentuk dengan batas K ≤ 12 dan K ≥ 13.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk nilai pecahan K* = m + f, dengan m bilangan bulat dan 0 &lt; f &lt; 1, bentuk cabang K ≤ m serta K ≥ m + 1. Periksa setiap cabang terhadap seluruh kendala. Cabang yang tidak layak dihentikan; cabang yang batas objektifnya tidak dapat mengungguli solusi bilangan bulat terbaik juga tidak perlu dikembangkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Pelabuhan memaksimalkan nilai penanganan sebesar 5 satuan per kontainer, dengan kapasitas 25 satuan ruang dan kebutuhan 2 satuan ruang per kontainer. Modelnya memaksimalkan 5K dengan kendala 2K ≤ 25 dan K bilangan bulat taknegatif. Relaksasi kontinu menghasilkan K = 12,5 dan nilai objektif 62,5. Percabangan memberi K ≤ 12 atau K ≥ 13. Cabang kedua tidak layak karena 2(13) = 26 &gt; 25. Pada cabang pertama, K = 12 layak, menggunakan 24 satuan ruang, dan bernilai 5(12) = 60. Jadi solusi bilangan bulat terbaik ialah K = 12.</li><li>Latihan: Jika kapasitas ruang berubah menjadi 27 satuan, tentukan nilai K pada relaksasi kontinu, batas kedua cabang, dan solusi bilangan bulat terbaik. Verifikasi setiap hasil dengan kendala kapasitas.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada percabangan satu peubah jumlah kontainer dan pemeriksaan kelayakan serta nilai objektif. Strategi pemilihan peubah cabang, struktur pohon pencarian yang besar, dan implementasi perangkat lunak tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.E dan mengantar ke Bab 2; Sumber: Hillier & Lieberman (2021), Bab 12 (pengantar pemrograman integer).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan batas pecahan, seperti K ≤ 12,5, pada cabang yang menuntut K bilangan bulat; mengabaikan pemeriksaan kendala kapasitas; atau menyatakan cabang K ≥ 13 layak tanpa menguji 2K ≤ 25.</p>
</details>

</details>

<details><summary><h2>Bab 2: Relaksasi linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini melonggarkan syarat bilangan bulat menjadi program linear kontinu untuk memperoleh batas atas awal.</p>

<details><summary><h3>A. Menyelesaikan tanpa syarat bulat</h3></summary>
<p><strong>Brief:</strong> Menghapus syarat bilangan bulat sementara guna membuktikan inklusi himpunan layak kontinu $P_{\mathrm{IP}} \subseteq P_{\mathrm{LP}}$.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami mengapa nilai optimum relaksasi linear selalu membatasi optimum bilangan bulat.</p>
<h4>Poin bahasan</h4>
<ul><li>Hapus domain $\mathbb{Z}$ dan ganti dengan bilangan real tak negatif $\mathbb{R}^2_{\ge 0}$.</li><li>Perlihatkan setiap titik bulat layak pasti berada di dalam polihedron kontinu $P_{\mathrm{LP}}$.</li><li>Simpulkan ketidaksamaan fundamental $Z_{\mathrm{IP}} \le Z_{\mathrm{LP}}$ untuk masalah maksimasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan $P_{\mathrm{LP}} = \{x \in \mathbb{R}^n_{\ge 0} \mid Ax \le b\}$ menampung seluruh solusi bulat $P_{\mathrm{IP}} = P_{\mathrm{LP}} \cap \mathbb{Z}^n$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Tulis model IP lengkap; (2) Longgarkan $x\in\mathbb{Z}$ menjadi $x\ge 0$; (3) Selesaikan LP untuk memperoleh batas atas $\overline{Z}=Z_{\mathrm{LP}}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2A): Pada kendala $x+y\le 4,\, x,y\ge 0$, himpunan $P_{\mathrm{LP}}$ berbentuk segitiga kontinu yang memuat 15 titik bulat $P_{\mathrm{IP}}$.</li><li>Latihan (2A): Untuk minimasi biaya, apakah $Z_{\mathrm{LP}}$ menjadi batas atas atau batas bawah $Z_{\mathrm{IP}}$? Kunci: batas bawah ($Z_{\mathrm{LP}} \le Z_{\mathrm{IP}}$).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 2A berada pada menyelesaikan tanpa syarat bulat (relaksasi linear); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 1 dan mengantar ke Subbab 2.B; Sumber: Taha (2017), Bab 9 (relaksasi linear).</p>
<h4>Kesalahan umum</h4>
<p>Menukar arah ketidaksamaan batas antara masalah maksimasi dan minimasi.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Membahas contoh kasus pada studi paket kayu dan baja (kode 2B, plafon 11 dan 11).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh kasus untuk paket kayu dan baja hingga optimum bulat (1, 3) bernilai 19.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (4; 5) bagi paket kayu dan baja.</li><li>Dua kendala sumber daya ditulis $2x+3y\le 11$ serta $3x+2y\le 11$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}8$ ($4{,}21\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{2B}, y_{2B} \in \mathbb{Z}_{\ge 0}$ mencatat unit paket kayu dan baja; vektor batas kanan $b_{2B}=(11,11)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=4x+5y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{2B}=19$; (4) Cek sisa (0; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2B): Model paket kayu dan baja memberi titik LP $(2{,}2;\,2{,}2)\Rightarrow 19{,}8$ dan optimum bulat $(1,\,3)\Rightarrow 19$ (celah $0{,}8$ / $4{,}21\%$).</li><li>Latihan (2B): Bandingkan titik optimum $(1,\,3)$ dengan kandidat layak $(0,\,3)$. Kunci: nilai kandidat 15 (lebih rendah 4); sisa optimum (0; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 2B berada pada contoh kasus (relaksasi linear); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.A dan mengantar ke Subbab 2.C; Sumber: Taha (2017), Bab 9 (relaksasi linear).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}2;\,2{,}2)$ pada 2B sebagai solusi akhir tanpa uji kelayakan paket kayu dan baja.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi paket kayu dan baja (kode 2C, plafon 15 dan 17).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk paket kayu dan baja hingga optimum bulat (3, 3) bernilai 39.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (6; 7) bagi paket kayu dan baja.</li><li>Dua kendala sumber daya ditulis $2x+3y\le 15$ serta $3x+2y\le 17$.</li><li>Evaluasi celah integritas menghasilkan selisih $1{,}6$ ($4{,}1\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{2C}, y_{2C} \in \mathbb{Z}_{\ge 0}$ mencatat unit paket kayu dan baja; vektor batas kanan $b_{2C}=(15,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=6x+7y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{2C}=39$; (4) Cek sisa (0; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2C): Model paket kayu dan baja memberi titik LP $(4{,}2;\,2{,}2)\Rightarrow 40{,}6$ dan optimum bulat $(3,\,3)\Rightarrow 39$ (celah $1{,}6$ / $4{,}1\%$).</li><li>Latihan (2C): Bandingkan titik optimum $(3,\,3)$ dengan kandidat layak $(2,\,3)$. Kunci: nilai kandidat 33 (lebih rendah 6); sisa optimum (0; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 2C berada pada memeriksa hasil (relaksasi linear); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.B dan mengantar ke Subbab 2.D; Sumber: Taha (2017), Bab 9 (relaksasi linear).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}2;\,2{,}2)$ pada 2C sebagai solusi akhir tanpa uji kelayakan paket kayu dan baja.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi paket kayu dan baja (kode 2D, plafon 17 dan 20).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk paket kayu dan baja hingga optimum bulat (1, 5) bernilai 62.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 11) bagi paket kayu dan baja.</li><li>Dua kendala sumber daya ditulis $2x+3y\le 17$ serta $3x+2y\le 20$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}3333$ ($0{,}54\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{2D}, y_{2D} \in \mathbb{Z}_{\ge 0}$ mencatat unit paket kayu dan baja; vektor batas kanan $b_{2D}=(17,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+11y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{2D}=62$; (4) Cek sisa (0; 7).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2D): Model paket kayu dan baja memberi titik LP $(0;\,5{,}6667)\Rightarrow 62{,}3333$ dan optimum bulat $(1,\,5)\Rightarrow 62$ (celah $0{,}3333$ / $0{,}54\%$).</li><li>Latihan (2D): Bandingkan titik optimum $(1,\,5)$ dengan kandidat layak $(0,\,5)$. Kunci: nilai kandidat 55 (lebih rendah 7); sisa optimum (0; 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 2D berada pada menyimpulkan (relaksasi linear); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.C dan mengantar ke Subbab 2.E; Sumber: Taha (2017), Bab 9 (relaksasi linear).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(0;\,5{,}6667)$ pada 2D sebagai solusi akhir tanpa uji kelayakan paket kayu dan baja.</p>
</details>

<details><summary><h3>E. Pemangkasan simpul relaksasi produksi furnitur</h3></summary>
<p><strong>Brief:</strong> Memeriksa batas simpul hasil pencabangan untuk menentukan apakah relaksasi linear masih dapat mengungguli solusi integer terbaik.</p>
<h4>Tujuan</h4>
<p>Menetapkan dasar pemangkasan simpul pada pencarian branch-and-bound dengan membandingkan batas relaksasi simpul terhadap nilai incumbent.</p>
<h4>Poin bahasan</h4>
<ul><li>Nilai optimum relaksasi linear menjadi batas atas bagi masalah maksimisasi pada simpul yang sama.</li><li>Simpul dapat dipangkas jika batas atasnya tidak melebihi nilai incumbent.</li><li>Perbandingan batas hanya sah bila relaksasi dan incumbent memakai fungsi tujuan serta kendala yang konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan M menyatakan jumlah meja dan K jumlah kursi yang diproduksi, dengan M,K bilangan bulat tak negatif. Nilai incumbent adalah nilai fungsi tujuan dari solusi integer layak terbaik yang telah ditemukan. Batas atas simpul adalah nilai optimum relaksasi linear pada simpul tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk maksimisasi, pangkas simpul apabila batas atas U memenuhi U ≤ Z, dengan Z nilai incumbent. Contoh: maksimalkan 5M + 4K dengan kendala 2M + K ≤ 8 dan M + 2K ≤ 8. Pada akar, relaksasi memberi M = K = 8/3 dan nilai 5(8/3) + 4(8/3) = 24. Cabang M ≤ 2 memiliki optimum relaksasi M = 2, K = 3, sehingga batas atasnya 5(2) + 4(3) = 22. Solusi integer M = 3, K = 2 layak karena 2(3) + 2 = 8 dan 3 + 2(2) = 7 ≤ 8; nilainya 5(3) + 4(2) = 23. Karena 22 ≤ 23, simpul M ≤ 2 dipangkas.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Verifikasi bahwa titik M = 2, K = 3 memenuhi kendala relaksasi pada simpul M ≤ 2 dan menghasilkan batas 22.</li><li>Periksa kelayakan solusi M = 3, K = 2 serta jelaskan mengapa nilainya cukup untuk memangkas simpul M ≤ 2.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemangkasan berdasarkan batas atas untuk masalah maksimisasi. Pemilihan variabel pencabangan, strategi penelusuran pohon, dan penanganan masalah minimisasi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.D dan mengantar ke Bab 3; Sumber: Taha (2017), Bab 9 (relaksasi linear).</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan batas simpul dengan nilai fungsi tujuan solusi yang belum layak dapat menghasilkan pemangkasan keliru. Pastikan incumbent memenuhi seluruh kendala dan batas relaksasi dihitung setelah semua syarat simpul diterapkan.</p>
</details>

</details>

<details><summary><h2>Bab 3: Pembulatan biasa dan bahayanya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara numerik bahwa pembulatan langsung dapat melanggar kendala atau jauh dari optimum.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Membahas contoh kasus pada studi mesin bubut dan bor (kode 3A, plafon 6 dan 45).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh kasus untuk mesin bubut dan bor hingga optimum bulat (0, 5) bernilai 40.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (5; 8) bagi mesin bubut dan bor.</li><li>Dua kendala sumber daya ditulis $1x+1y\le 6$ serta $5x+9y\le 45$.</li><li>Evaluasi celah integritas menghasilkan selisih $1{,}25$ ($3{,}12\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{3A}, y_{3A} \in \mathbb{Z}_{\ge 0}$ mencatat unit mesin bubut dan bor; vektor batas kanan $b_{3A}=(6,45)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=5x+8y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{3A}=40$; (4) Cek sisa (1; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (3A): Model mesin bubut dan bor memberi titik LP $(2{,}25;\,3{,}75)\Rightarrow 41{,}25$ dan optimum bulat $(0,\,5)\Rightarrow 40$ (celah $1{,}25$ / $3{,}12\%$).</li><li>Latihan (3A): Bandingkan titik optimum $(0,\,5)$ dengan kandidat layak $(0,\,4)$. Kunci: nilai kandidat 32 (lebih rendah 8); sisa optimum (1; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 3A berada pada contoh kasus (pembulatan biasa dan bahayanya); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 2 dan mengantar ke Subbab 3.B; Sumber: Winston (2004), Bab 9 (kegagalan pembulatan LP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}25;\,3{,}75)$ pada 3A sebagai solusi akhir tanpa uji kelayakan mesin bubut dan bor.</p>
</details>

<details><summary><h3>B. Memeriksa kelayakan</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguji kelayakan solusi untuk model produksi mesin bubut dan bor dengan batas sumber daya 8 dan 48, lalu membandingkan hasil kontinu dengan optimum bilangan bulat.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa kelayakan solusi mesin bubut dan bor serta menentukan solusi bulat terbaik, yaitu \((0,5)\) dengan nilai objektif 60.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontribusi objektif masing-masing produk adalah 6 untuk mesin bubut dan 12 untuk mesin bor.</li><li>Kapasitas sumber daya dinyatakan oleh \(x+y\le 8\) dan \(5x+9y\le 48\).</li><li>Nilai optimum kontinu 64 melebihi optimum bulat sebesar 4; selisih itu setara dengan 6,67% dari nilai bulat atau 6,25% dari nilai kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel \(x_{3B},y_{3B}\in\mathbb{Z}_{\ge 0}\) menyatakan jumlah unit mesin bubut dan mesin bor. Vektor kapasitasnya adalah \(b_{3B}=(8,48)\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan model \(\max Z=6x+12y\), dengan kendala \(x+y\le 8\), \(5x+9y\le 48\), serta \(x,y\in\mathbb{Z}_{\ge0}\). Relaksasi kontinu mencapai \((0,16/3)\) dengan \(Z=64\). Setelah syarat bulat diterapkan, diperoleh \(Z^*_{3B}=60\) pada \((0,5)\). Substitusi ke kendala menghasilkan sisa kapasitas \((3,3)\). Selisih nilai objektif adalah \(64-60=4\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh 3B: Relaksasi linear memberi \((0,5{,}3333)\) dengan nilai 64, tetapi titik tersebut tidak memenuhi syarat jumlah unit bulat. Solusi bulat terbaik adalah \((0,5)\), bernilai 60, dengan sisa kapasitas 3 dan 3.</li><li>Latihan 3B: Bandingkan solusi \((0,5)\) dengan kandidat layak \((0,4)\). Kunci: kandidat bernilai \(12(4)=48\), lebih rendah 12 daripada nilai optimum; sisa kapasitas pada optimum adalah \((3,3)\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan kelayakan solusi bulat dan risiko pembulatan biasa yang menghasilkan titik tidak layak. Model nonlinier dibahas dalam Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.A dan mengantar ke Subbab 3.C; Sumber: Winston (2004), Bab 9 (kegagalan pembulatan LP).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik pecahan \((0,5{,}3333)\) sebagai rencana produksi akhir tanpa memeriksa syarat jumlah unit bulat dan kelayakan terhadap seluruh kendala.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi mesin bubut dan bor (kode 3C, plafon 10 dan 51).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk mesin bubut dan bor hingga optimum bulat (10, 0) bernilai 70.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 10) bagi mesin bubut dan bor.</li><li>Dua kendala sumber daya ditulis $1x+1y\le 10$ serta $5x+9y\le 51$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}75$ ($1{,}07\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{3C}, y_{3C} \in \mathbb{Z}_{\ge 0}$ mencatat unit mesin bubut dan bor; vektor batas kanan $b_{3C}=(10,51)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+10y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{3C}=70$; (4) Cek sisa (0; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (3C): Model mesin bubut dan bor memberi titik LP $(9{,}75;\,0{,}25)\Rightarrow 70{,}75$ dan optimum bulat $(10,\,0)\Rightarrow 70$ (celah $0{,}75$ / $1{,}07\%$).</li><li>Latihan (3C): Bandingkan titik optimum $(10,\,0)$ dengan kandidat layak $(9,\,0)$. Kunci: nilai kandidat 63 (lebih rendah 7); sisa optimum (0; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 3C berada pada menyimpulkan (pembulatan biasa dan bahayanya); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.B dan mengantar ke Subbab 3.D; Sumber: Winston (2004), Bab 9 (kegagalan pembulatan LP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(9{,}75;\,0{,}25)$ pada 3C sebagai solusi akhir tanpa uji kelayakan mesin bubut dan bor.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Membahas mencatat hasil pada studi mesin bubut dan bor (kode 3D, plafon 12 dan 54).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan mencatat hasil untuk mesin bubut dan bor hingga optimum bulat (9, 1) bernilai 86.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (8; 14) bagi mesin bubut dan bor.</li><li>Dua kendala sumber daya ditulis $1x+1y\le 12$ serta $5x+9y\le 54$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}4$ ($0{,}47\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{3D}, y_{3D} \in \mathbb{Z}_{\ge 0}$ mencatat unit mesin bubut dan bor; vektor batas kanan $b_{3D}=(12,54)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=8x+14y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{3D}=86$; (4) Cek sisa (2; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (3D): Model mesin bubut dan bor memberi titik LP $(10{,}8;\,0)\Rightarrow 86{,}4$ dan optimum bulat $(9,\,1)\Rightarrow 86$ (celah $0{,}4$ / $0{,}47\%$).</li><li>Latihan (3D): Bandingkan titik optimum $(9,\,1)$ dengan kandidat layak $(8,\,1)$. Kunci: nilai kandidat 78 (lebih rendah 8); sisa optimum (2; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 3D berada pada mencatat hasil (pembulatan biasa dan bahayanya); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.C dan mengantar ke Subbab 3.E; Sumber: Winston (2004), Bab 9 (kegagalan pembulatan LP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(10{,}8;\,0)$ pada 3D sebagai solusi akhir tanpa uji kelayakan mesin bubut dan bor.</p>
</details>

<details><summary><h3>E. Kendala biner pilihan jalur distribusi</h3></summary>
<p><strong>Brief:</strong> Menulis kendala biner untuk menyatakan pilihan jalur distribusi darat atau laut, lalu membedakan solusi biner dari nilai pecahan yang dapat muncul pada relaksasi LP.</p>
<h4>Tujuan</h4>
<p>Merumuskan satu syarat pemilihan jalur sebagai persamaan biner dan menjelaskan mengapa pembulatan nilai relaksasi tidak selalu menghasilkan keputusan yang sah.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan dua pilihan jalur ke peubah bernilai 0 atau 1.</li><li>Representasi syarat memilih tepat satu jalur.</li><li>Perbedaan kelayakan kendala biner dan kelayakan setelah relaksasi atau pembulatan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pengiriman 18 kontainer, gunakan \(d\in\{0,1\}\) untuk jalur darat dan \(l\in\{0,1\}\) untuk jalur laut. Nilai 1 menandai jalur yang dipilih, sedangkan 0 menandai jalur yang tidak dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat memilih tepat satu jalur dinyatakan dengan \(d+l=1\), dengan \(d,l\in\{0,1\}\). Jika integritas biner dilonggarkan, pasangan \(d=0{,}5\) dan \(l=0{,}5\) memenuhi persamaan karena \(0{,}5+0{,}5=1\), tetapi tidak menyatakan pilihan jalur yang utuh. Pembulatan keduanya ke bawah memberi \(0+0=0\), sedangkan pembulatan ke atas memberi \(1+1=2\); keduanya melanggar kendala.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk pengiriman 18 kontainer yang harus memakai tepat satu jalur, pasangan \(d=1,l=0\) memenuhi kendala: \(1+0=1\). Pasangan \(d=0,l=1\) juga memenuhi: \(0+1=1\).</li><li>Latihan: periksa pasangan \((d,l)=(1,1)\) dan \((0,0)\) terhadap \(d+l=1\). Keduanya tidak memenuhi karena jumlahnya masing-masing 2 dan 0.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas satu syarat pemilihan tepat satu jalur. Biaya, kapasitas, waktu tempuh, pembagian muatan, dan kendala gabungan tidak dimodelkan; pembulatan solusi relaksasi dibahas hanya sebagai peringatan tentang kelayakan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.D dan mengantar ke Bab 4; Sumber: Winston (2004), Bab 9 (kegagalan pembulatan LP).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan \(d+l\leq1\) mengizinkan pengiriman tanpa jalur yang dipilih, sedangkan \(d+l\geq1\) mengizinkan kedua jalur dipilih sekaligus. Menghilangkan syarat \(d,l\in\{0,1\}\) juga membuka solusi pecahan yang bukan keputusan operasional.</p>
</details>

</details>

<details><summary><h2>Bab 4: Metode cabang dan batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemecahan ruang layak dan tiga aturan pemangkasan simpul (fathoming).</p>

<details><summary><h3>A. Memecah daerah layak</h3></summary>
<p><strong>Brief:</strong> Membahas memecah daerah layak pada studi meja lipat dan kursi (kode 4A, plafon 9 dan 11).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memecah daerah layak untuk meja lipat dan kursi hingga optimum bulat (4, 1) bernilai 34.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 6) bagi meja lipat dan kursi.</li><li>Dua kendala sumber daya ditulis $2x+1y\le 9$ serta $1x+3y\le 11$.</li><li>Evaluasi celah integritas menghasilkan selisih $4$ ($11{,}76\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{4A}, y_{4A} \in \mathbb{Z}_{\ge 0}$ mencatat unit meja lipat dan kursi; vektor batas kanan $b_{4A}=(9,11)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+6y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{4A}=34$; (4) Cek sisa (0; 4).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4A): Model meja lipat dan kursi memberi titik LP $(3{,}2;\,2{,}6)\Rightarrow 38$ dan optimum bulat $(4,\,1)\Rightarrow 34$ (celah $4$ / $11{,}76\%$).</li><li>Latihan (4A): Bandingkan titik optimum $(4,\,1)$ dengan kandidat layak $(3,\,1)$. Kunci: nilai kandidat 27 (lebih rendah 7); sisa optimum (0; 4).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 4A berada pada memecah daerah layak (metode cabang dan batas); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 3 dan mengantar ke Subbab 4.B; Sumber: Land & Doig (1960); Hillier & Lieberman (2021), Bab 12 (branch-and-bound).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}2;\,2{,}6)$ pada 4A sebagai solusi akhir tanpa uji kelayakan meja lipat dan kursi.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Membahas contoh kasus pada studi meja lipat dan kursi (kode 4B, plafon 11 dan 14).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh kasus untuk meja lipat dan kursi hingga optimum bulat (4, 3) bernilai 62.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (8; 10) bagi meja lipat dan kursi.</li><li>Dua kendala sumber daya ditulis $2x+1y\le 11$ serta $1x+3y\le 14$.</li><li>Evaluasi celah integritas menghasilkan selisih $2{,}4$ ($3{,}87\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{4B}, y_{4B} \in \mathbb{Z}_{\ge 0}$ mencatat unit meja lipat dan kursi; vektor batas kanan $b_{4B}=(11,14)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=8x+10y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{4B}=62$; (4) Cek sisa (0; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4B): Model meja lipat dan kursi memberi titik LP $(3{,}8;\,3{,}4)\Rightarrow 64{,}4$ dan optimum bulat $(4,\,3)\Rightarrow 62$ (celah $2{,}4$ / $3{,}87\%$).</li><li>Latihan (4B): Bandingkan titik optimum $(4,\,3)$ dengan kandidat layak $(3,\,3)$. Kunci: nilai kandidat 54 (lebih rendah 8); sisa optimum (0; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 4B berada pada contoh kasus (metode cabang dan batas); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.A dan mengantar ke Subbab 4.C; Sumber: Land & Doig (1960); Hillier & Lieberman (2021), Bab 12 (branch-and-bound).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}8;\,3{,}4)$ pada 4B sebagai solusi akhir tanpa uji kelayakan meja lipat dan kursi.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi meja lipat dan kursi (kode 4C, plafon 13 dan 17).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk meja lipat dan kursi hingga optimum bulat (5, 3) bernilai 69.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (9; 8) bagi meja lipat dan kursi.</li><li>Dua kendala sumber daya ditulis $2x+1y\le 13$ serta $1x+3y\le 17$.</li><li>Evaluasi celah integritas menghasilkan selisih $4{,}2$ ($6{,}09\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{4C}, y_{4C} \in \mathbb{Z}_{\ge 0}$ mencatat unit meja lipat dan kursi; vektor batas kanan $b_{4C}=(13,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=9x+8y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{4C}=69$; (4) Cek sisa (0; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4C): Model meja lipat dan kursi memberi titik LP $(4{,}4;\,4{,}2)\Rightarrow 73{,}2$ dan optimum bulat $(5,\,3)\Rightarrow 69$ (celah $4{,}2$ / $6{,}09\%$).</li><li>Latihan (4C): Bandingkan titik optimum $(5,\,3)$ dengan kandidat layak $(4,\,3)$. Kunci: nilai kandidat 60 (lebih rendah 9); sisa optimum (0; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 4C berada pada memeriksa hasil (metode cabang dan batas); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.B dan mengantar ke Subbab 4.D; Sumber: Land & Doig (1960); Hillier & Lieberman (2021), Bab 12 (branch-and-bound).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}4;\,4{,}2)$ pada 4C sebagai solusi akhir tanpa uji kelayakan meja lipat dan kursi.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi meja lipat dan kursi (kode 4D, plafon 15 dan 20).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk meja lipat dan kursi hingga optimum bulat (5, 5) bernilai 110.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (10; 12) bagi meja lipat dan kursi.</li><li>Dua kendala sumber daya ditulis $2x+1y\le 15$ serta $1x+3y\le 20$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{4D}, y_{4D} \in \mathbb{Z}_{\ge 0}$ mencatat unit meja lipat dan kursi; vektor batas kanan $b_{4D}=(15,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=10x+12y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{4D}=110$; (4) Cek sisa (0; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4D): Model meja lipat dan kursi memberi titik LP $(5;\,5)\Rightarrow 110$ dan optimum bulat $(5,\,5)\Rightarrow 110$ (celah $0$ / $0\%$).</li><li>Latihan (4D): Bandingkan titik optimum $(5,\,5)$ dengan kandidat layak $(4,\,5)$. Kunci: nilai kandidat 100 (lebih rendah 10); sisa optimum (0; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 4D berada pada menyimpulkan (metode cabang dan batas); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.C dan mengantar ke Subbab 4.E; Sumber: Land & Doig (1960); Hillier & Lieberman (2021), Bab 12 (branch-and-bound).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(5,\,5)$ pada 4D menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>E. Kendala aktivasi lini perakitan dan gudang</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih perumusan kendala biner untuk menghubungkan aktivasi lini perakitan dan gudang penyangga dengan kapasitas, produksi, serta hubungan operasional.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menerjemahkan keputusan aktivasi fasilitas menjadi kendala biner yang konsisten, mengaitkannya dengan peubah produksi dan persediaan, serta memeriksa kelayakan aritmetis suatu rancangan.</p>
<h4>Poin bahasan</h4>
<ul><li>Hubungan aktivasi lini dengan batas minimum dan maksimum produksi.</li><li>Hubungan aktivasi gudang dengan kapasitas serta jumlah persediaan penyangga.</li><li>Kendala logika yang mengaitkan operasi lini dengan ketersediaan gudang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>a</em> dan <em>b</em> bernilai biner untuk status operasi lini perakitan A dan B, sedangkan <em>g</em> bernilai biner untuk status gudang penyangga. Peubah <em>q</em><sub>A</sub> dan <em>q</em><sub>B</sub> menyatakan unit produksi masing-masing lini; <em>s</em> menyatakan unit persediaan di gudang. Nilai 1 berarti fasilitas aktif dan nilai 0 berarti tidak aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk kapasitas lini A sebesar 72 unit dan batas lot minimum 24 unit, gunakan 24<em>a</em> ≤ <em>q</em><sub>A</sub> ≤ 72<em>a</em>. Untuk lini B dengan batas 16 dan 48 unit, gunakan 16<em>b</em> ≤ <em>q</em><sub>B</sub> ≤ 48<em>b</em>. Gudang berkapasitas 40 unit dengan persediaan minimum 10 unit saat aktif dinyatakan sebagai 10<em>g</em> ≤ <em>s</em> ≤ 40<em>g</em>. Jika lini B hanya boleh beroperasi ketika gudang tersedia, tambahkan <em>b</em> ≤ <em>g</em>. Seluruh peubah aktivasi memenuhi <em>a</em>, <em>b</em>, <em>g</em> ∈ {0,1}; batas produksi dan persediaan harus sesuai dengan nilai aktivasi pada setiap kendala.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk memenuhi pesanan minimal 90 unit, periksa rancangan <em>a</em>=1, <em>b</em>=1, <em>g</em>=1, <em>q</em><sub>A</sub>=60, <em>q</em><sub>B</sub>=30, dan <em>s</em>=25. Produksi total 60+30=90; batas lini terpenuhi karena 24≤60≤72 dan 16≤30≤48; persediaan memenuhi 10≤25≤40; serta <em>b</em>≤<em>g</em> menjadi 1≤1.</li><li>Tuliskan kendala untuk pesanan minimal 100 unit dengan syarat lini B hanya dapat aktif jika gudang dibuka. Gunakan kapasitas dan batas lot pada subbab ini, lalu tentukan apakah <em>a</em>=1, <em>b</em>=1, <em>g</em>=1, <em>q</em><sub>A</sub>=72, <em>q</em><sub>B</sub>=28, dan <em>s</em>=10 layak. Produksi totalnya 72+28=100; verifikasi juga seluruh batas produksi, persediaan, dan kendala logika.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada perumusan dan pemeriksaan kendala aktivasi biner untuk dua lini dan satu gudang. Optimasi biaya, penjadwalan multi-periode, serta pengembangan pohon pencarian cabang dan batas tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.D dan mengantar ke Subbab 4.F; Sumber: Land & Doig (1960); Hillier & Lieberman (2021), Bab 12 (branch-and-bound).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering muncul meliputi penggunaan batas kapasitas tanpa mengalikannya dengan peubah aktivasi, penghilangan batas lot minimum saat fasilitas aktif, serta penulisan arah kendala logika yang terbalik. Pemeriksaan juga harus mencakup kasus fasilitas tidak aktif: jika <em>a</em>=0, kendala lini A memaksa <em>q</em><sub>A</sub>=0; jika <em>g</em>=0, kendala gudang memaksa <em>s</em>=0.</p>
</details>

<details><summary><h3>F. Batas atas branch-and-bound penjadwalan batch</h3></summary>
<p><strong>Brief:</strong> Menilai batas atas pada simpul pohon cabang-dan-batas melalui relaksasi linear, lalu membandingkannya dengan solusi terbaik yang telah ditemukan.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah suatu simpul masih mungkin menghasilkan solusi yang mengungguli incumbent. Penilaian ini menjadi dasar untuk melanjutkan percabangan atau memangkas simpul.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas atas diperoleh dari nilai optimum relaksasi linear pada simpul yang sedang diperiksa.</li><li>Untuk fungsi tujuan dan variabel bernilai bulat, batas atas pecahan dapat dibulatkan ke bawah tanpa kehilangan kemungkinan solusi bulat yang lebih baik.</li><li>Simpul dipangkas jika tidak layak atau batas atasnya tidak melampaui nilai incumbent.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan skenario penjadwalan batch pada satu mesin dengan horizon 10 jam. Peubah biner \(a,b,c,d\) menyatakan apakah batch A, B, C, dan D dijadwalkan. Durasi berturut-turut adalah 4, 3, 5, dan 2 jam; kontribusinya 20, 15, 24, dan 9 satuan. Model maksimumnya adalah \(20a+15b+24c+9d\), dengan kendala \(4a+3b+5c+2d\leq10\) dan \(a,b,c,d\in\{0,1\}\). Incumbent adalah nilai terbaik dari solusi bulat layak yang telah ditemukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada setiap simpul, selesaikan relaksasi dengan mengganti syarat keutuhan peubah bebas menjadi \(0\leq a,b,c,d\leq1\), sambil mempertahankan keputusan percabangan simpul tersebut. Nilai optimum relaksasi menjadi batas atas. Karena nilai tujuan bulat, batas atas 49,4 setara dengan batas bulat 49. Bandingkan batas itu dengan incumbent: jika batas tidak lebih besar daripada incumbent, simpul dapat dipangkas; jika lebih besar, percabangan masih mungkin diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Pada simpul akar, urutan rasio kontribusi per jam ialah A: \(20/4=5\), B: \(15/3=5\), C: \(24/5=4,8\), dan D: \(9/2=4,5\). Relaksasi mengambil A dan B penuh, lalu \(3/5\) dari C: durasi \(4+3+3=10\) jam dan nilai \(20+15+(3/5)(24)=49,4\). Maka batas atas bulatnya 49.</li><li>Misalkan percabangan menetapkan \(a=1\). Jika \(c=0\), batch B dan D dapat dijadwalkan bersama A: durasi \(4+3+2=9\) jam, nilai \(20+15+9=44\); ini memberi incumbent 44. Jika \(c=1\), sisa kapasitas hanya \(10-4-5=1\) jam. Relaksasi dapat mengisi sisa itu dengan \(1/3\) batch B, sehingga batas atasnya \(20+24+(1/3)(15)=49\), atau 49 setelah pembulatan ke bawah. Cabangkan pada \(b\): \(b=1\) tidak layak karena durasi \(4+5+3=12>10\); \(b=0\) menyisakan 1 jam, sehingga D tidak muat dan nilai layak tetap 44. Kedua anak tidak dapat mengungguli incumbent. Latihan: hitung batas atas pada simpul \(a=0\), lalu jelaskan apakah nilainya cukup untuk memangkas simpul jika incumbent bernilai 44.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada evaluasi batas atas untuk masalah maksimisasi dengan kontribusi dan durasi positif, kendala kapasitas tunggal, serta keputusan batch biner. Penjadwalan dengan urutan, waktu mulai, atau kendala antarb​​atch tidak dimodelkan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.E dan mengantar ke Bab 5; Sumber: Land &amp; Doig (1960); Hillier &amp; Lieberman (2021), Bab 12 (branch-and-bound).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai relaksasi sebagai solusi jadwal yang dapat langsung dijalankan; membulatkan batas atas ke atas, bukan ke bawah, untuk tujuan bulat; atau memangkas simpul hanya karena batasnya pecahan tanpa membandingkannya dengan incumbent.</p>
</details>

</details>

<details><summary><h2>Bab 5: Pohon pencabangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun hierarki simpul dari akar hingga daun dengan label aktif atau terpangkas.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Membahas contoh kasus pada studi kontainer pendingin (kode 5A, plafon 17 dan 9).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh kasus untuk kontainer pendingin hingga optimum bulat (3, 2) bernilai 27.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (5; 6) bagi kontainer pendingin.</li><li>Dua kendala sumber daya ditulis $3x+4y\le 17$ serta $2x+1y\le 9$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}4$ ($1{,}48\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{5A}, y_{5A} \in \mathbb{Z}_{\ge 0}$ mencatat unit kontainer pendingin; vektor batas kanan $b_{5A}=(17,9)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=5x+6y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{5A}=27$; (4) Cek sisa (0; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5A): Model kontainer pendingin memberi titik LP $(3{,}8;\,1{,}4)\Rightarrow 27{,}4$ dan optimum bulat $(3,\,2)\Rightarrow 27$ (celah $0{,}4$ / $1{,}48\%$).</li><li>Latihan (5A): Bandingkan titik optimum $(3,\,2)$ dengan kandidat layak $(2,\,2)$. Kunci: nilai kandidat 22 (lebih rendah 5); sisa optimum (0; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 5A berada pada contoh kasus (pohon pencabangan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 4 dan mengantar ke Subbab 5.B; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (pohon pencabangan).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}8;\,1{,}4)$ pada 5A sebagai solusi akhir tanpa uji kelayakan kontainer pendingin.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi kontainer pendingin (kode 5B, plafon 19 dan 12).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk kontainer pendingin hingga optimum bulat (1, 4) bernilai 46.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (6; 10) bagi kontainer pendingin.</li><li>Dua kendala sumber daya ditulis $3x+4y\le 19$ serta $2x+1y\le 12$.</li><li>Evaluasi celah integritas menghasilkan selisih $1{,}5$ ($3{,}26\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{5B}, y_{5B} \in \mathbb{Z}_{\ge 0}$ mencatat unit kontainer pendingin; vektor batas kanan $b_{5B}=(19,12)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=6x+10y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{5B}=46$; (4) Cek sisa (0; 6).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5B): Model kontainer pendingin memberi titik LP $(0;\,4{,}75)\Rightarrow 47{,}5$ dan optimum bulat $(1,\,4)\Rightarrow 46$ (celah $1{,}5$ / $3{,}26\%$).</li><li>Latihan (5B): Bandingkan titik optimum $(1,\,4)$ dengan kandidat layak $(0,\,4)$. Kunci: nilai kandidat 40 (lebih rendah 6); sisa optimum (0; 6).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 5B berada pada memeriksa hasil (pohon pencabangan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.A dan mengantar ke Subbab 5.C; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (pohon pencabangan).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(0;\,4{,}75)$ pada 5B sebagai solusi akhir tanpa uji kelayakan kontainer pendingin.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi kontainer pendingin (kode 5C, plafon 21 dan 15).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk kontainer pendingin hingga optimum bulat (7, 0) bernilai 49.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 8) bagi kontainer pendingin.</li><li>Dua kendala sumber daya ditulis $3x+4y\le 21$ serta $2x+1y\le 15$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{5C}, y_{5C} \in \mathbb{Z}_{\ge 0}$ mencatat unit kontainer pendingin; vektor batas kanan $b_{5C}=(21,15)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+8y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{5C}=49$; (4) Cek sisa (0; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5C): Model kontainer pendingin memberi titik LP $(7;\,0)\Rightarrow 49$ dan optimum bulat $(7,\,0)\Rightarrow 49$ (celah $0$ / $0\%$).</li><li>Latihan (5C): Bandingkan titik optimum $(7,\,0)$ dengan kandidat layak $(6,\,0)$. Kunci: nilai kandidat 42 (lebih rendah 7); sisa optimum (0; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 5C berada pada menyimpulkan (pohon pencabangan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.B dan mengantar ke Subbab 5.D; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (pohon pencabangan).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(7,\,0)$ pada 5C menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Membahas mencatat hasil pada studi kontainer pendingin (kode 5D, plafon 23 dan 18).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan mencatat hasil untuk kontainer pendingin hingga optimum bulat (1, 5) bernilai 68.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (8; 12) bagi kontainer pendingin.</li><li>Dua kendala sumber daya ditulis $3x+4y\le 23$ serta $2x+1y\le 18$.</li><li>Evaluasi celah integritas menghasilkan selisih $1$ ($1{,}47\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{5D}, y_{5D} \in \mathbb{Z}_{\ge 0}$ mencatat unit kontainer pendingin; vektor batas kanan $b_{5D}=(23,18)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=8x+12y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{5D}=68$; (4) Cek sisa (0; 11).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5D): Model kontainer pendingin memberi titik LP $(0;\,5{,}75)\Rightarrow 69$ dan optimum bulat $(1,\,5)\Rightarrow 68$ (celah $1$ / $1{,}47\%$).</li><li>Latihan (5D): Bandingkan titik optimum $(1,\,5)$ dengan kandidat layak $(0,\,5)$. Kunci: nilai kandidat 60 (lebih rendah 8); sisa optimum (0; 11).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 5D berada pada mencatat hasil (pohon pencabangan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.C dan mengantar ke Subbab 5.E; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (pohon pencabangan).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(0;\,5{,}75)$ pada 5D sebagai solusi akhir tanpa uji kelayakan kontainer pendingin.</p>
</details>

<details><summary><h3>E. Penelusuran simpul pohon biner tim inspeksi</h3></summary>
<p><strong>Brief:</strong> Subbab ini membahas pemeriksaan batas atas dan batas bawah pada simpul pohon pencabangan melalui contoh alokasi tim inspeksi.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah simpul perlu dicabangkan lebih lanjut atau dapat dihentikan berdasarkan batas relaksasi dan nilai solusi terbaik yang telah ditemukan.</p>
<h4>Poin bahasan</h4>
<ul><li>Perhitungan batas relaksasi pada simpul dengan keputusan yang belum bulat.</li><li>Perbandingan batas simpul dengan incumbent sebagai dasar pemangkasan cabang.</li><li>Pembaruan incumbent ketika simpul menghasilkan solusi layak yang lebih baik.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan a, b, dan c masing-masing bernilai 1 jika tim inspeksi menangani lokasi A, B, dan C, serta 0 jika tidak. Lokasi A memerlukan 4 hari-tim dan bernilai 9 poin risiko tertangani; lokasi B memerlukan 3 hari-tim dan bernilai 7 poin; lokasi C memerlukan 2 hari-tim dan bernilai 5 poin. Kapasitas tersedia 6 hari-tim. Incumbent adalah nilai objektif tertinggi dari solusi bulat layak yang sudah ditemukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya memaksimalkan 9a + 7b + 5c dengan kendala 4a + 3b + 2c ≤ 6 dan a, b, c ∈ {0,1}. Untuk menghitung batas atas, relaksasi pada simpul mengizinkan peubah yang belum diputuskan bernilai di antara 0 dan 1. Pada akar, pilihan c = 1 dan b = 1 memakai 5 hari-tim; sisa 1 hari-tim mengizinkan a = 1/4. Batas atasnya 5 + 7 + 9/4 = 14,25. Setelah cabang a = 1 diperiksa, c = 1 memberi nilai 14 dan memakai tepat 6 hari-tim, sehingga incumbent menjadi 14. Pada cabang a = 0, relaksasi terbaik adalah b = 1 dan c = 1, dengan batas atas 12. Karena 12 ≤ 14, cabang tersebut dipangkas.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Telusuri simpul akar dan cabang a = 1 pada alokasi di atas. Verifikasi kelayakan solusi a = 1, b = 0, c = 1 serta nilai objektifnya.</li><li>Ubah nilai lokasi B menjadi 11 poin. Hitung ulang batas relaksasi pada cabang a = 0 dan tentukan apakah batas itu cukup untuk memangkas cabang terhadap incumbent 14.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada model maksimisasi biner dengan kapasitas tunggal dan pemangkasan berdasarkan batas relaksasi. Strategi pemilihan peubah cabang, pembuktian konvergensi, serta masalah dengan banyak kendala tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.D dan mengantar ke Bab 6; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (pohon pencabangan).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai relaksasi sebagai solusi bulat, mencampur batas atas dengan incumbent, atau memangkas simpul tanpa membandingkan batasnya terhadap incumbent untuk masalah maksimisasi.</p>
</details>

</details>

<details><summary><h2>Bab 6: Peubah biner untuk memilih</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan peubah indikator nol-satu untuk mewakili keputusan ya atau tidak.</p>

<details><summary><h3>A. Satu berarti dipilih</h3></summary>
<p><strong>Brief:</strong> Subbab ini merumuskan keputusan memilih atau tidak memilih proyek maupun fasilitas dengan satu peubah biner: nilai 1 menyatakan dipilih, sedangkan nilai 0 menyatakan tidak dipilih.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menetapkan makna nilai peubah biner dalam konteks keputusan nyata, lalu menggunakannya untuk menyatakan fungsi tujuan dan kendala pemilihan.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna operasional nilai 0 dan 1 pada keputusan proyek atau fasilitas.</li><li>Representasi pilihan tunggal melalui peubah biner y ∈ {0,1}.</li><li>Penggunaan peubah biner dalam fungsi tujuan dan kendala sumber daya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah biner y hanya dapat bernilai 0 atau 1. Untuk proyek tertentu, y = 1 berarti proyek dipilih atau dilaksanakan; y = 0 berarti proyek tidak dipilih. Untuk fasilitas, nilai yang sama menyatakan apakah fasilitas dibuka atau tidak. Nilai tersebut adalah penanda keputusan, bukan jumlah proyek atau ukuran kapasitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan satu peubah biner y<sub>j</sub> untuk setiap proyek atau fasilitas j. Jika v<sub>j</sub> adalah manfaat dan c<sub>j</sub> adalah biaya, pemilihan dapat dirumuskan sebagai memaksimumkan ∑<sub>j</sub> v<sub>j</sub>y<sub>j</sub>, dengan kendala ∑<sub>j</sub> c<sub>j</sub>y<sub>j</sub> ≤ B dan y<sub>j</sub> ∈ {0,1}. Tentukan dahulu arti tiap peubah, susun tujuan dan kendala sesuai konteks, lalu periksa apakah setiap solusi memberi nilai 0 atau 1 pada setiap keputusan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dua proyek memiliki biaya 4 dan 6 satuan serta manfaat 7 dan 10 satuan. Anggaran tersedia 6 satuan. Definisikan y<sub>A</sub> dan y<sub>B</sub> sebagai penanda pemilihan masing-masing proyek. Modelnya memaksimumkan 7y<sub>A</sub> + 10y<sub>B</sub>, dengan 4y<sub>A</sub> + 6y<sub>B</sub> ≤ 6 dan y<sub>A</sub>, y<sub>B</sub> ∈ {0,1}. Pilihan proyek B memberi manfaat 10; proyek A memberi manfaat 7; keduanya tidak dapat dipilih bersama karena biayanya 10, melebihi anggaran.</li><li>Latihan: Sebuah fasilitas berbiaya 5 satuan untuk dibuka dan menyediakan manfaat 8 satuan. Anggaran untuk fasilitas itu paling banyak 5 satuan. Definisikan y sebagai peubah keputusan dan tulis model yang memaksimumkan manfaat. Kunci: Maksimumkan 8y dengan kendala 5y ≤ 5 dan y ∈ {0,1}; pilihan optimal y = 1, sehingga fasilitas dibuka.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas keputusan biner individual dan pemilihan sederhana dengan kendala sumber daya. Hubungan logis antarpilihan, syarat memilih tepat satu opsi, dan struktur keputusan biner yang lebih kompleks dibahas pada subbab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 5 dan mengantar ke Subbab 6.B; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan nilai selain 0 dan 1, menafsirkan 0 sebagai data yang hilang, atau membaca y sebagai jumlah unit yang dipilih. Kesalahan lain ialah tidak mengaitkan nilai 1 dengan tindakan nyata, seperti proyek dilaksanakan atau fasilitas dibuka.</p>
</details>

<details><summary><h3>B. Contoh dua pilihan</h3></summary>
<p><strong>Brief:</strong> Subbab ini memodelkan keputusan memilih dua mesin dengan peubah biner, batas anggaran, dan pemeriksaan seluruh kombinasi keputusan.</p>
<h4>Tujuan</h4>
<p>Merumuskan model pemilihan mesin A dan B menggunakan peubah biner, lalu menentukan kombinasi yang memenuhi anggaran dan menghasilkan kapasitas terbesar.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna peubah biner untuk keputusan memilih atau tidak memilih mesin.</li><li>Perumusan fungsi tujuan dan kendala anggaran dalam model dua pilihan.</li><li>Evaluasi kelayakan dan kapasitas untuk empat kombinasi nilai biner.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan y₁ menyatakan keputusan memilih mesin A dan y₂ menyatakan keputusan memilih mesin B; masing-masing bernilai 1 jika dipilih dan 0 jika tidak. Biaya mesin A adalah 4 satuan dan kapasitasnya 6 satuan; biaya mesin B adalah 7 satuan dan kapasitasnya 9 satuan. Anggaran tersedia sebesar 10 satuan. Kapasitas total merupakan jumlah kapasitas mesin yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Modelnya adalah memaksimalkan K = 6y₁ + 9y₂, dengan kendala anggaran 4y₁ + 7y₂ ≤ 10 dan y₁, y₂ ∈ {0,1}. Periksa pasangan (y₁,y₂): (0,0) memberi biaya 0 dan kapasitas 0, sehingga layak; (1,0) memberi biaya 4 dan kapasitas 6, sehingga layak; (0,1) memberi biaya 7 dan kapasitas 9, sehingga layak; (1,1) memberi biaya 11 dan kapasitas 15, sehingga tidak layak karena melampaui anggaran. Di antara kombinasi layak, pilihan (0,1) menghasilkan kapasitas terbesar, yaitu 9 satuan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk data mesin A dan B di atas, kombinasi (1,1) tidak dapat dipilih karena biaya totalnya 4 + 7 = 11, sedangkan anggaran hanya 10. Kombinasi terbaik yang layak adalah (0,1), dengan kapasitas 9.</li><li>Latihan: Jika anggaran dinaikkan menjadi 11 satuan, tentukan kombinasi berkapasitas terbesar yang layak. Kunci: (1,1), dengan biaya 11 dan kapasitas 15.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada dua keputusan biner, satu kendala anggaran, dan kapasitas yang dijumlahkan secara linear. Model ini belum mencakup biaya tetap, kapasitas yang saling bergantung, atau pilihan lebih dari dua mesin.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.A dan mengantar ke Subbab 6.C; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari ialah menganggap nilai biner dapat berupa pecahan, mengabaikan kendala anggaran saat membandingkan kapasitas, atau menyatakan kombinasi (1,1) layak tanpa memeriksa bahwa 4 + 7 = 11 melebihi batas 10.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa apakah kandidat peubah biner memenuhi batas kapasitas, menghitung nilai objektifnya, lalu membandingkan dua kandidat.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memverifikasi kelayakan solusi dengan memastikan setiap peubah bernilai 0 atau 1 dan total pemakaian kapasitas tidak melebihi batas, kemudian membandingkan nilai objektif kandidat.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemeriksaan domain peubah: yᵢ ∈ {0,1}.</li><li>Penghitungan total kapasitas dan pengujian terhadap batas.</li><li>Penghitungan serta perbandingan nilai objektif untuk dua kandidat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap objek i, yᵢ = 1 menyatakan objek dipilih dan yᵢ = 0 menyatakan objek tidak dipilih. Jika cᵢ adalah kebutuhan kapasitas, vᵢ nilai objektif, dan B kapasitas tersedia, kandidat y layak bila seluruh yᵢ ∈ {0,1} dan ∑cᵢyᵢ ≤ B. Nilai objektifnya ialah ∑vᵢyᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tiap kandidat, periksa domain semua yᵢ, hitung C = ∑cᵢyᵢ, lalu uji C ≤ B. Jika syarat terpenuhi, hitung V = ∑vᵢyᵢ. Untuk masalah maksimisasi, kandidat layak dengan V lebih besar lebih baik; kandidat yang melanggar kendala tidak dapat dipilih sebagai solusi layak. Contoh: kapasitas B = 8, kebutuhan c = (3, 5, 2), dan nilai v = (4, 7, 3). Kandidat A = (1, 0, 1) memakai kapasitas 3(1) + 5(0) + 2(1) = 5 ≤ 8 dan bernilai 4(1) + 7(0) + 3(1) = 7. Kandidat B = (0, 1, 1) memakai kapasitas 3(0) + 5(1) + 2(1) = 7 ≤ 8 dan bernilai 4(0) + 7(1) + 3(1) = 10. Keduanya layak; B memiliki nilai objektif lebih tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada data di atas, kedua kandidat memenuhi batas kapasitas, tetapi kandidat B unggul karena nilai objektifnya 10, dibandingkan 7 untuk kandidat A.</li><li>Latihan: Dengan B = 6, c = (2, 3, 4), dan v = (3, 5, 6), periksa kandidat P = (1, 1, 0) dan Q = (0, 0, 1). Tentukan kelayakan serta nilai objektif masing-masing. Kunci: P layak, kapasitas 5, nilai 8; Q layak, kapasitas 4, nilai 6; P lebih baik untuk maksimisasi.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemeriksaan domain biner, satu kendala kapasitas, dan perbandingan nilai objektif dua kandidat. Prosedur pencarian kandidat optimal tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.B dan mengantar ke Subbab 6.D; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai objektif tinggi cukup untuk menyatakan kandidat layak; melewatkan pemeriksaan yᵢ ∈ {0,1}; atau membandingkan nilai objektif sebelum menyingkirkan kandidat yang melanggar kapasitas.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum pemilihan proyek sebagai keputusan biner dan menetapkan solusi terbaik dengan memeriksa nilai tujuan, sisa anggaran, serta seluruh kendala.</p>
<h4>Tujuan</h4>
<p>Menentukan vektor keputusan optimal \(y^*\in\{0,1\}^n\), lalu membuktikan kelayakannya terhadap anggaran dan syarat pemilihan.</p>
<h4>Poin bahasan</h4>
<ul><li>Membaca nilai setiap komponen vektor biner sebagai keputusan menerima atau menolak proyek.</li><li>Membandingkan nilai tujuan dari kombinasi proyek yang layak untuk menetapkan pilihan terbaik.</li><li>Menghitung sisa anggaran dan memverifikasi setiap kendala pada solusi terpilih.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proyek \(i\), \(y_i=1\) berarti proyek dipilih dan \(y_i=0\) berarti tidak dipilih. Vektor \(y^*=(y_1^*,\ldots,y_n^*)\) adalah solusi optimal; \(c_i\) menyatakan biaya proyek, \(v_i\) nilainya, dan \(B\) batas anggaran. Sisa anggaran ialah \(B-\sum_i c_i y_i^*\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Maksimalkan \(V(y)=\sum_i v_i y_i\), dengan \(\sum_i c_i y_i\le B\), semua kendala tambahan yang ditetapkan, dan \(y_i\in\{0,1\}\). Bandingkan nilai \(V(y)\) untuk kombinasi yang layak, pilih nilai terbesar sebagai \(y^*\), kemudian hitung sisa anggaran dan substitusikan \(y^*\) ke setiap kendala. Contoh: tiga proyek memiliki biaya \((4,3,2)\), nilai \((7,5,3)\), anggaran \(B=6\), serta syarat \(y_1+y_2\le1\). Jika \(y_1=1\), syarat memaksa \(y_2=0\); pilihan terbaik yang tersisa ialah \(y_3=1\), dengan biaya \(4+2=6\) dan nilai \(7+3=10\). Jika \(y_1=0,y_2=1\), pilihan terbaik ialah \(y_3=1\), dengan biaya \(3+2=5\) dan nilai \(5+3=8\). Jika \(y_1=y_2=0\), nilai tertinggi hanya 3. Jadi, \(y^*=(1,0,1)\), nilai tujuan 10, dan sisa anggaran \(6-6=0\). Verifikasi: \(4(1)+3(0)+2(1)=6\le6\), \(1+0\le1\), dan setiap komponen \(y^*\) berada dalam \(\{0,1\}\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada data di atas, \(y^*=(1,0,1)\) memilih proyek 1 dan 3. Nilainya 10, biaya totalnya 6, sisa anggarannya 0, dan kedua kendala serta syarat biner terpenuhi.</li><li>Latihan: Biaya tiga proyek adalah \((3,2,2)\), nilainya \((6,5,4)\), anggaran 5, dengan syarat \(y_1+y_2\le1\). Tentukan pilihan optimal, sisa anggaran, dan verifikasi kendalanya. Kunci: \(y^*=(1,0,1)\), nilai 10, biaya \(3+2=5\), sisa anggaran 0; \(3(1)+2(0)+2(1)=5\le5\), \(1+0\le1\), dan semua komponen biner.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penarikan kesimpulan dari model pemilihan proyek berhingga dengan keputusan biner, kendala anggaran, dan syarat tambahan yang dinyatakan eksplisit; metode algoritmik untuk model berskala besar tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.C dan mengantar ke Subbab 6.E; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Menyebut kombinasi dengan nilai tujuan terbesar sebagai solusi tanpa menguji kelayakannya; mengabaikan kendala tambahan; menghitung sisa anggaran dari biaya yang tidak sesuai dengan \(y^*\); atau menafsirkan \(y_i\) sebagai besaran proyek, bukan indikator pilihan.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum cara mencatat keputusan biner terpilih, \(y^* \in \{0,1\}\), dalam tabel keputusan dan menerjemahkan nilainya menjadi tindakan manajerial.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menyajikan nilai optimal peubah biner secara ringkas, menghubungkannya dengan keputusan yang diwakili, dan menyampaikan implikasi hasil kepada pengelola.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencatatan nilai \(y^*=0\) atau \(y^*=1\) beserta arti operasionalnya.</li><li>Susunan tabel keputusan yang memuat peubah, alternatif, nilai terpilih, dan konsekuensi.</li><li>Penafsiran hasil sebagai dasar tindakan, dengan tetap merujuk pada model dan asumsi yang digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>\(y^*\) adalah nilai optimal peubah keputusan biner \(y\). Jika \(y=1\) menyatakan suatu tindakan dipilih, maka \(y^*=1\) berarti tindakan itu dijalankan; \(y^*=0\) berarti tindakan tidak dipilih. Arti angka bergantung pada definisi peubah dalam model, bukan pada angka itu sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat hasil dengan kolom: peubah keputusan, makna nilai 1, nilai optimal \(y^*\), dan implikasi manajerial. Prosedur: tetapkan arti 1 dan 0 dari model; salin nilai optimal; tuliskan keputusan yang bersesuaian; lalu nyatakan konsekuensinya tanpa mengubah batasan atau asumsi model. Contoh format: \(y\) | perluasan kapasitas | \(y^*=1\) | perluasan dijalankan. Untuk beberapa peubah, gunakan satu baris bagi setiap keputusan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: \(y=1\) berarti menyetujui proyek, sedangkan \(y=0\) berarti menolaknya. Jika hasil model \(y^*=1\), tabel keputusan mencatat: proyek | disetujui bila \(y=1\) | \(y^*=1\) | manajemen melanjutkan proyek sesuai asumsi dan batasan model.</li><li>Latihan: \(z=1\) berarti membuka giliran kerja tambahan. Jika solusi optimal menghasilkan \(z^*=0\), tuliskan keputusan dan interpretasi manajerialnya. Kunci: Tabel mencatat \(z^*=0\); giliran tambahan tidak dibuka.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pelaporan nilai keputusan biner dan interpretasinya. Pembentukan fungsi tujuan, penurunan kendala, serta analisis sensitivitas tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.D dan mengantar ke Bab 7; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Mengartikan 1 sebagai “dipilih” tanpa memeriksa definisi peubah; menghilangkan nilai \(y^*\) dari tabel; menyamakan keputusan model dengan hasil yang pasti terjadi; atau menambahkan rekomendasi yang tidak didukung oleh asumsi dan keluaran model.</p>
</details>

</details>

<details><summary><h2>Bab 7: Kendala saling meniadakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan pilihan eksklusif paling banyak satu maupun tepat satu opsi aktif.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Memodelkan pilihan yang saling meniadakan dengan peubah biner, untuk kasus paling banyak satu pilihan atau tepat satu pilihan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan kendala eksklusif paling banyak satu dari kendala tepat satu, lalu menuliskannya sebagai persamaan atau pertaksamaan linear.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna pilihan yang saling meniadakan.</li><li>Perumusan paling banyak satu pilihan.</li><li>Perumusan tepat satu pilihan dan perbedaannya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan terdapat n pilihan yang saling meniadakan dan y<sub>i</sub> ∈ {0,1} untuk i = 1, …, n. Nilai y<sub>i</sub> = 1 menyatakan pilihan ke-i diambil; y<sub>i</sub> = 0 menyatakan pilihan itu tidak diambil. Kendala eksklusif membatasi jumlah pilihan yang dapat diambil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk paling banyak satu pilihan, gunakan ∑<sub>i=1</sub><sup>n</sup> y<sub>i</sub> ≤ 1; semua pilihan boleh tidak diambil. Untuk tepat satu pilihan, gunakan ∑<sub>i=1</sub><sup>n</sup> y<sub>i</sub> = 1. Tetapkan satu peubah biner untuk setiap pilihan, lalu pilih pertaksamaan atau persamaan sesuai ketentuan kasus.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Tiga rancangan produk saling meniadakan. Jika perusahaan boleh tidak meluncurkan rancangan apa pun, rumusnya y<sub>1</sub> + y<sub>2</sub> + y<sub>3</sub> ≤ 1. Jika tepat satu rancangan wajib diluncurkan, rumusnya y<sub>1</sub> + y<sub>2</sub> + y<sub>3</sub> = 1.</li><li>Latihan: Dua lokasi saling meniadakan dan satu lokasi wajib dipilih. Tuliskan kendalanya. Kunci: y<sub>1</sub> + y<sub>2</sub> = 1, dengan y<sub>1</sub>, y<sub>2</sub> ∈ {0,1}.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas kendala pilihan biner yang saling meniadakan, tanpa menguraikan biaya, kapasitas, atau hubungan logis lain yang mungkin menyertai pilihan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 6 dan mengantar ke Subbab 7.B; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan persamaan jumlah sama dengan satu ketika pilihan boleh tidak diambil, atau memakai pertaksamaan jumlah kurang dari atau sama dengan satu ketika satu pilihan wajib diambil. Kedua rumusan hanya tepat jika sesuai dengan aturan kasus.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa kelayakan hasil model untuk tiga alternatif yang saling meniadakan dengan menguji seluruh kombinasi variabel biner pada kendala \(\sum_i y_i \leq 1\) dan \(\sum_i y_i = 1\).</p>
<h4>Tujuan</h4>
<p>Peserta mampu mengevaluasi hasil pemilihan tiga alternatif, membedakan kendala yang mengizinkan tidak ada alternatif terpilih dari kendala yang mewajibkan tepat satu alternatif terpilih, serta menolak kombinasi yang melanggar kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemeriksaan nilai biner \(y_i \in \{0,1\}\) dan makna nilai 1 sebagai alternatif terpilih.</li><li>Pengujian kendala \(\sum_i y_i \leq 1\) dan \(\sum_i y_i = 1\) terhadap seluruh kombinasi.</li><li>Penelusuran sumber kesalahan saat hasil model dianggap layak tanpa memeriksa kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk tiga alternatif, \(y_1,y_2,y_3\) adalah variabel biner: \(y_i=1\) jika alternatif ke-\(i\) dipilih dan \(y_i=0\) jika tidak. Kendala \(y_1+y_2+y_3\leq1\) membatasi pilihan paling banyak satu, sedangkan \(y_1+y_2+y_3=1\) menetapkan tepat satu pilihan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa hasil, hitung \(s=y_1+y_2+y_3\), lalu bandingkan \(s\) dengan ruas kanan kendala. Enumerasi seluruh kombinasi: 000 menghasilkan \(s=0\); 001, 010, dan 100 masing-masing menghasilkan \(s=1\); 011, 101, dan 110 masing-masing menghasilkan \(s=2\); 111 menghasilkan \(s=3\). Kendala \(\sum_i y_i\leq1\) menerima 000, 001, 010, dan 100, serta menolak 011, 101, 110, dan 111. Kendala \(\sum_i y_i=1\) menerima 001, 010, dan 100, serta menolak 000, 011, 101, 110, dan 111.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Tiga rute pengiriman dinyatakan dengan \(y_1,y_2,y_3\). Untuk hasil \((1,0,0)\), jumlahnya \(1+0+0=1\), sehingga hasil ini memenuhi kedua kendala. Untuk \((0,0,0)\), jumlahnya 0: memenuhi \(\sum_i y_i\leq1\), tetapi tidak memenuhi \(\sum_i y_i=1\). Untuk \((1,1,0)\), jumlahnya 2, sehingga melanggar kedua kendala.</li><li>Latihan: Uji hasil \((0,1,1)\) pada kedua kendala, lalu tentukan apakah hasil tersebut layak. Kunci: Jumlahnya \(0+1+1=2\); hasil tidak layak untuk \(\sum_i y_i\leq1\) maupun \(\sum_i y_i=1\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan kelayakan kombinasi tiga variabel biner untuk kendala pilihan paling banyak satu dan tepat satu. Penentuan nilai variabel melalui optimasi, kendala tambahan, serta kasus alternatif yang dapat dipilih bersama tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.A dan mengantar ke Subbab 7.C; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kedua kendala setara sehingga kombinasi 000 dinilai layak untuk kendala sama dengan satu; menjumlahkan variabel secara keliru; atau menerima kombinasi dengan dua atau lebih nilai 1 meskipun jumlahnya melampaui batas.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Simpulan kendala eksklusif ditentukan dengan menguji jumlah variabel biner, lalu membedakan pilihan paling banyak satu dari pilihan tepat satu.</p>
<h4>Tujuan</h4>
<p>Memeriksa kelayakan solusi terhadap kendala eksklusif dan menjelaskan perbedaan antara batas paling banyak satu pilihan dan kewajiban memilih tepat satu.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk kendala ∑ᵢ yᵢ ≤ 1, paling banyak satu variabel biner boleh bernilai 1; semua bernilai 0 tetap memenuhi kendala.</li><li>Untuk kendala ∑ᵢ yᵢ = 1, tepat satu variabel biner harus bernilai 1; solusi semua nol tidak memenuhi kendala.</li><li>Solusi (1,1,0) gagal pada kedua kendala karena jumlah komponennya 1 + 1 + 0 = 2.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan yᵢ ∈ {0,1} menyatakan apakah pilihan ke-i diambil. Untuk n pilihan, ∑ᵢ₌₁ⁿ yᵢ ≤ 1 membatasi jumlah pilihan yang diambil menjadi nol atau satu, sedangkan ∑ᵢ₌₁ⁿ yᵢ = 1 mewajibkan satu pilihan diambil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung S = ∑ᵢ₌₁ⁿ yᵢ. Terima solusi untuk kendala ≤ 1 jika S ≤ 1; terima solusi untuk kendala = 1 jika S = 1. Contohnya, (1,0,0) memberi S = 1 dan memenuhi keduanya; (0,0,0) memberi S = 0 dan hanya memenuhi kendala ≤ 1; (1,1,0) memberi S = 2 dan melanggar keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk (0,1,0), jumlahnya 0 + 1 + 0 = 1. Solusi ini memenuhi ∑ᵢ yᵢ ≤ 1 dan ∑ᵢ yᵢ = 1.</li><li>Latihan: Uji (0,0,0) terhadap kedua kendala tersebut. Kunci: Jumlahnya 0; memenuhi ≤ 1, tetapi tidak memenuhi = 1.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada verifikasi kendala eksklusif untuk variabel biner; pemodelan fungsi tujuan dan kendala lain tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.B dan mengantar ke Subbab 7.D; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kendala ≤ 1 dengan = 1 menyebabkan solusi semua nol keliru ditolak. Sebaliknya, mengabaikan jumlah pilihan dapat membuat (1,1,0) keliru diterima, padahal jumlahnya 2.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum pilihan bernilai tertinggi di antara opsi yang saling meniadakan dan mengukur perubahan nilai jika opsi terpilih tidak tersedia.</p>
<h4>Tujuan</h4>
<p>Menetapkan opsi terbaik yang memenuhi aturan eksklusivitas, mencatat nilai pilihannya, dan menghitung selisih terhadap alternatif terbaik ketika opsi pemenang gugur.</p>
<h4>Poin bahasan</h4>
<ul><li>Membandingkan nilai keuntungan hanya di antara pilihan yang layak secara bersamaan.</li><li>Mencatat opsi terpilih, nilai optimum, dan alternatif terbaik yang tersisa.</li><li>Mengukur sensitivitas hasil melalui selisih nilai optimum awal dan nilai pengganti.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan opsi ke-i memiliki keuntungan v_i dan variabel keputusan biner x_i, dengan x_i = 1 jika opsi dipilih dan x_i = 0 jika tidak. Untuk setiap pasangan opsi yang saling meniadakan, berlaku x_i + x_j ≤ 1. Nilai pilihan adalah jumlah keuntungan opsi terpilih; sensitivitas terhadap gugurnya pemenang adalah selisih antara nilai optimum awal dan nilai optimum setelah opsi tersebut dikeluarkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Maksimalkan Z = Σv_i x_i dengan kendala eksklusivitas yang berlaku. Catat nilai optimum Z* dan opsi pemenang. Setelah pemenang dikeluarkan, hitung kembali optimum Z′ dari opsi yang tersisa. Sensitivitas kehilangan pemenang adalah Δ = Z* − Z′. Jika hanya satu opsi boleh dipilih, prosedurnya ialah mengurutkan keuntungan, memilih nilai terbesar, lalu membandingkannya dengan nilai terbesar kedua.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Opsi A, B, dan C saling meniadakan, dengan keuntungan masing-masing 12, 9, dan 7. Pilihan terbaik adalah A dengan nilai 12. Jika A gugur, B menjadi pilihan terbaik dengan nilai 9; sensitivitasnya Δ = 12 − 9 = 3.</li><li>Latihan: Opsi P, Q, dan R saling meniadakan, dengan keuntungan 14, 11, dan 8. Tentukan pilihan terbaik dan sensitivitas jika pemenang gugur. Kunci: P dipilih dengan nilai 14; jika P gugur, Q menjadi pengganti dengan nilai 11, sehingga Δ = 14 − 11 = 3.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pencatatan pilihan dan perubahan nilai ketika opsi pemenang gugur. Model ini tidak membahas ketidakpastian keuntungan, perubahan nilai akibat banyak kendala lain, atau biaya pelaksanaan opsi.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.C dan mengantar ke Subbab 7.E; Sumber: Hillier & Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan opsi yang tidak layak secara bersamaan, menganggap nilai pemenang sebagai sensitivitas, atau menghitung selisih terhadap opsi yang bukan alternatif terbaik setelah pemenang gugur. Pastikan nilai pengganti berasal dari himpunan opsi tersisa yang memenuhi kendala.</p>
</details>

<details><summary><h3>E. Kendala eksklusif pilihan energi desa</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih perumusan kendala biner untuk pilihan teknologi energi surya, biomassa, atau diesel yang saling meniadakan di sebuah desa.</p>
<h4>Tujuan</h4>
<p>Menuliskan batasan pemilihan eksklusif dan syarat bersyarat sebagai kendala linear dengan peubah biner, lalu memeriksa kelayakan model terhadap data numerik.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemetaan pilihan teknologi ke peubah biner dengan indeks yang merujuk pada nama teknologi.</li><li>Perbedaan kendala paling banyak satu pilihan dan tepat satu pilihan.</li><li>Perumusan batas anggaran dan implikasi logis menggunakan pertidaksamaan linear.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan <em>s</em>, <em>b</em>, dan <em>d</em> untuk menandai pemilihan teknologi surya, biomassa, dan diesel. Masing-masing bernilai 1 jika teknologi tersebut dipilih dan 0 jika tidak dipilih. Ketiganya merupakan peubah biner.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilihan yang saling meniadakan dinyatakan dengan <em>s</em> + <em>b</em> + <em>d</em> ≤ 1; jika desa wajib memilih satu teknologi, gunakan <em>s</em> + <em>b</em> + <em>d</em> = 1. Untuk biaya investasi surya Rp18 juta, biomassa Rp24 juta, dan diesel Rp30 juta, batas anggaran Rp25 juta ditulis 18<em>s</em> + 24<em>b</em> + 30<em>d</em> ≤ 25, dengan semua nilai biaya dalam juta rupiah. Syarat bahwa diesel hanya boleh dipilih jika akses bahan bakar tersedia dapat ditulis <em>d</em> ≤ <em>f</em>, dengan <em>f</em> bernilai 1 jika akses tersedia dan 0 jika tidak.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Dengan syarat tepat satu teknologi dipilih dan anggaran Rp25 juta, kombinasi yang memenuhi batas biaya adalah surya (Rp18 juta) atau biomassa (Rp24 juta). Diesel melampaui anggaran sebesar Rp5 juta karena Rp30 juta − Rp25 juta = Rp5 juta.</li><li>Latihan: tulis kendala untuk desa yang boleh tidak memilih teknologi, tetapi hanya boleh memilih paling banyak satu; biaya surya Rp18 juta, biomassa Rp24 juta, diesel Rp30 juta, dan anggaran Rp25 juta. Nyatakan pula bahwa diesel tidak tersedia ketika <em>f</em> = 0.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pemilihan biner, eksklusivitas, batas anggaran, dan satu implikasi ketersediaan. Tidak dibahas ukuran kapasitas, biaya operasi lintas waktu, maupun pemodelan ketidakpastian pasokan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.D dan mengantar ke Subbab 7.F; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tanda ≤ ketika tepat satu teknologi wajib dipilih; memakai tanda = ketika opsi tidak memilih apa pun masih diperbolehkan; atau menulis biaya tanpa menyamakan satuan. Kendala <em>d</em> ≤ <em>f</em> juga harus dibaca dengan benar: jika <em>f</em> = 0, maka <em>d</em> wajib 0.</p>
</details>

<details><summary><h3>F. Pemangkasan cabang mesin saling meniadakan</h3></summary>
<p><strong>Brief:</strong> Pemangkasan cabang batas untuk dua alternatif mesin yang saling eksklusif, dengan pembandingan nilai objektif dan batas atas secara eksak.</p>
<h4>Tujuan</h4>
<p>Memeriksa kelayakan cabang dan menentukan apakah batas atasnya dapat mengungguli solusi integer terbaik yang telah ditemukan.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi pilihan dua mesin dengan peubah keputusan biner dan kendala eksklusivitas.</li><li>Evaluasi cabang setelah nilai salah satu peubah ditetapkan.</li><li>Pemangkasan cabang yang batas atasnya tidak melampaui nilai incumbent.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk mesin A dan B, gunakan peubah biner \(m_A,m_B\in\{0,1\}\), dengan nilai 1 berarti mesin dipilih. Kendala \(m_A+m_B\leq1\) melarang pengoperasian kedua mesin secara bersamaan. Nilai kontribusi bersih masing-masing mesin adalah 18 dan 13 satuan nilai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Maksimalkan \(Z=18m_A+13m_B\) dengan kendala \(m_A+m_B\leq1\). Pada cabang \(m_B=1\), kendala memaksa \(m_A=0\), sehingga batas atas cabang sekaligus nilainya adalah \(Z=13\). Jika incumbent dari cabang \(m_A=1,m_B=0\) bernilai \(18\), cabang \(m_B=1\) dipangkas karena \(13\leq18\). Pada cabang \(m_B=0\), pilihan \(m_A=1\) memberi \(Z=18\); solusi ini memenuhi kendala eksklusivitas dan mencapai nilai terbaik.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Mesin A menghasilkan pendapatan 30 dan biaya 12, sehingga kontribusi bersihnya \(30-12=18\). Mesin B menghasilkan pendapatan 25 dan biaya 12, sehingga kontribusi bersihnya \(25-12=13\). Bandingkan kedua cabang dengan incumbent 18.</li><li>Latihan: Jika kontribusi bersih mesin B berubah menjadi 19, hitung batas atas cabang \(m_B=1\) dan tentukan apakah pemangkasan berdasarkan incumbent 18 masih sah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada dua pilihan biner, satu kendala eksklusivitas, dan kontribusi bersih tetap. Tidak dibahas biaya tetap bertingkat, kapasitas produksi, atau relaksasi linear dengan kendala tambahan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.E dan mengantar ke Bab 8; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(m_A+m_B\leq1\) mengharuskan tepat satu mesin dipilih; kendala itu juga mengizinkan keduanya bernilai 0. Cabang hanya boleh dipangkas jika batas atasnya tidak melebihi incumbent untuk masalah maksimisasi.</p>
</details>

</details>

<details><summary><h2>Bab 8: Kendala syarat pengaktifan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan saklar biner Big-M untuk mengaitkan biaya tetap dengan batas produksi.</p>

<details><summary><h3>A. Peubah biner sebagai saklar</h3></summary>
<p><strong>Brief:</strong> Modelkan syarat pengaktifan dengan peubah biner: keputusan beroperasi membuka atau menutup batas bagi peubah aktivitas, sementara biaya tetap dikenakan saat operasi aktif.</p>
<h4>Tujuan</h4>
<p>Merumuskan kendala Big-M yang menghubungkan tingkat aktivitas dengan status pengaktifan, serta memasukkan biaya tetap ke fungsi tujuan secara konsisten.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna peubah biner sebagai saklar status operasi.</li><li>Kendala batas atas Big-M dan batas bawah minimum aktivitas.</li><li>Penerapan biaya tetap yang bergantung pada status pengaktifan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>x</em> adalah tingkat aktivitas nonnegatif dan <em>y</em> adalah peubah status dengan <em>y</em> ∈ {0, 1}. Nilai <em>y</em> = 0 menonaktifkan aktivitas, sedangkan <em>y</em> = 1 mengizinkannya. Parameter <em>M</em> merupakan batas atas sah bagi <em>x</em>; <em>x</em><sub>min</sub> adalah tingkat minimum saat aktif, dan <em>F</em> adalah biaya tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kendala pengaktifan Big-M <em>x</em> ≤ <em>M</em><em>y</em>. Saat <em>y</em> = 0, kendala memaksa <em>x</em> = 0; saat <em>y</em> = 1, kendala membatasi <em>x</em> hingga <em>M</em>. Jika operasi aktif harus mencapai tingkat minimum, tambahkan <em>x</em> ≥ <em>x</em><sub>min</sub><em>y</em>. Masukkan biaya tetap ke fungsi tujuan, misalnya minimalkan <em>c</em><em>x</em> + <em>F</em><em>y</em>. Pilih <em>M</em> sebagai batas atas valid sekecil mungkin agar formulasi tetap ketat.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Sebuah unit memenuhi kebutuhan <em>x</em> ≥ 30, memiliki kapasitas <em>M</em> = 100, dan biaya tetap 100. Dengan fungsi tujuan minimisasi <em>x</em> + 100<em>y</em> serta kendala <em>x</em> ≤ 100<em>y</em>, solusi adalah <em>x</em> = 30 dan <em>y</em> = 1, dengan biaya 30 + 100 = 130.</li><li>Latihan: Rumuskan batas pengaktifan untuk kapasitas 60 dan aktivitas minimum 10; biaya tetapnya 25. Jika <em>x</em> = 18, tentukan nilai <em>y</em> dan biaya tetap yang timbul. Kunci: <em>x</em> ≤ 60<em>y</em>, <em>x</em> ≥ 10<em>y</em>, biaya tetap 25<em>y</em>; untuk <em>x</em> = 18, <em>y</em> = 1 dan biaya tetap = 25.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada satu peubah aktivitas dan satu status biner. Penentuan nilai <em>M</em> dibahas sebagai pemilihan batas atas valid, bukan sebagai teknik khusus untuk memperoleh batas tersebut.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 7 dan mengantar ke Subbab 8.B; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Memilih <em>M</em> tanpa batas atas yang sah dapat mengubah himpunan solusi atau melemahkan model. Biaya tetap harus dikalikan dengan <em>y</em>, bukan dibebankan saat status nonaktif. Kendala minimum <em>x</em> ≥ <em>x</em><sub>min</sub><em>y</em> hanya sesuai jika aktivitas aktif memang wajib mencapai ambang tersebut.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Contoh aktivasi biaya tetap dengan saklar biner dan kendala Big-M, diperiksa pada keadaan mati dan aktif.</p>
<h4>Tujuan</h4>
<p>Memeriksa hubungan antara variabel keputusan kontinu, saklar biner, dan biaya tetap melalui contoh numerik yang menunjukkan batas kuantitas pada tiap keadaan saklar.</p>
<h4>Poin bahasan</h4>
<ul><li>Arti nilai biner 0 dan 1 dalam mengaktifkan keputusan.</li><li>Peran batas Big-M dalam mencegah kuantitas positif saat saklar mati.</li><li>Penghitungan biaya tetap ketika saklar aktif atau mati.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>x</em> adalah kuantitas produksi, dengan <em>x</em> ≥ 0; <em>y</em> adalah saklar biner, dengan <em>y</em> ∈ {0, 1}; <em>M</em> = 10 adalah batas atas kuantitas; dan <em>F</em> = 30 adalah biaya tetap. Biaya variabel per unit sebesar 2, sehingga biaya total ditulis 30<em>y</em> + 2<em>x</em>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kendala <em>x</em> ≤ 10<em>y</em>. Jika <em>y</em> = 0, maka <em>x</em> ≤ 0; bersama <em>x</em> ≥ 0, hasilnya <em>x</em> = 0 dan biaya tetap 30<em>y</em> = 0. Jika <em>y</em> = 1, kendala menjadi <em>x</em> ≤ 10; kuantitas positif, misalnya <em>x</em> = 4, memenuhi 0 &lt; <em>x</em> ≤ 10 dan biaya tetapnya 30. Dengan demikian, Big-M melarang produksi positif saat saklar mati dan mengizinkan kuantitas hingga 10 saat saklar aktif. Kendala tersebut juga mengizinkan <em>x</em> = 0 ketika <em>y</em> = 1.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk <em>y</em> = 0, kendala memberi <em>x</em> ≤ 0; karena <em>x</em> ≥ 0, diperoleh <em>x</em> = 0 dan biaya total 0. Untuk <em>y</em> = 1 dan <em>x</em> = 4, kendala 4 ≤ 10 terpenuhi; biaya total = 30(1) + 2(4) = 38.</li><li>Latihan: Jika <em>y</em> = 1 dan <em>x</em> = 8, apakah kendala terpenuhi dan berapa biaya total? Kunci: Terpenuhi karena 8 ≤ 10; biaya total = 30 + 16 = 46.</li></ul>
<h4>Batas Cakupan</h4>
<p>Contoh ini membahas satu keputusan produksi, satu biaya tetap, dan satu batas Big-M yang diketahui. Pemilihan nilai Big-M dan pemodelan beberapa periode atau fasilitas tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.A dan mengantar ke Subbab 8.C; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap <em>x</em> ≤ <em>My</em> memaksa produksi positif saat <em>y</em> = 1; kendala itu hanya membatasi kuantitas dari atas. Kesalahan lain ialah mengabaikan syarat <em>x</em> ≥ 0 atau tetap membebankan biaya tetap saat <em>y</em> = 0.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memeriksa validitas pasangan \((x,y)\) pada kendala \(x \le My\) dan menilai apakah konstanta \(M\) cukup ketat untuk menjaga relaksasi LP.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah suatu nilai \(M\) sah berdasarkan batas variabel, menguji pasangan \((x,y)\) terhadap kendala pengaktifan, dan mengenali dampak \(M\) yang terlalu besar pada relaksasi LP.</p>
<h4>Poin bahasan</h4>
<ul><li>Menurunkan batas atas valid bagi \(x\) dari kendala model, lalu memilih \(M\) sekecil mungkin yang tetap mencakup seluruh nilai \(x\) layak saat \(y=1\).</li><li>Memeriksa pasangan \((x,y)\) dengan menghitung \(My\) dan membandingkannya dengan \(x\); untuk \(y=0\), kendala memaksa \(x \le 0\).</li><li>Membandingkan kekuatan relaksasi LP: \(M\) yang berlebihan dapat mengizinkan nilai \(x\) lebih besar pada \(0<y<1\), sehingga batas relaksasi melemah.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam \(x \le My\), \(x\) adalah variabel yang diaktifkan, \(y\in\{0,1\}\) adalah variabel biner, dan \(M\ge0\) adalah konstanta pengikat. Nilai \(M\) valid jika tidak menyingkirkan solusi layak model ketika \(y=1\); nilai terkecil yang memenuhi syarat itu disebut ketat terhadap batas model yang digunakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan \(U=\max\{x:\text{kendala model selain }x\le My,\ y=1\}\), jika maksimum tersebut terbatas. Ambil \(M=U\), atau batas atas valid yang tidak lebih kecil dari \(U\). Untuk menguji pasangan, substitusikan nilainya dan periksa \(x\le My\). Dalam relaksasi LP, \(y\) dapat berada di antara 0 dan 1; makin besar \(M\), makin longgar batas \(x\le My\) pada nilai pecahan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika kendala lain memberi \(0\le x\le8\), maka \(M=8\) valid dan ketat. Pasangan \((x,y)=(6,0{,}5)\) memenuhi \(6\le8(0{,}5)=4\) adalah salah; pasangan itu tidak layak. Sebaliknya, \((x,y)=(4,0{,}5)\) memenuhi \(4\le4\). Dengan \(M=40\), relaksasi mengizinkan \((8,0{,}2)\), sebab \(8\le40(0{,}2)=8\), sedangkan \(M=8\) tidak mengizinkan pasangan tersebut.</li><li>Latihan: Diketahui \(0\le x\le12\), \(y\in\{0,1\}\), dan kendala \(x\le My\). Tentukan \(M\) ketat berdasarkan batas itu, lalu uji pasangan \((9,0{,}75)\). Kunci: \(M=12\); pasangan memenuhi karena \(9\le12(0{,}75)=9\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan mencakup pengujian kendala \(x\le My\), pemilihan \(M\) dari batas atas variabel, dan pengaruhnya pada relaksasi LP. Pembahasan tidak mencakup penurunan formulasi Big-M untuk kendala logika lain atau teknik penyelesaian model.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.B dan mengantar ke Subbab 8.D; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah menetapkan \(M\) tanpa menurunkannya dari batas model, menganggap nilai \(M\) yang lebih besar selalu aman tanpa konsekuensi, atau memeriksa pasangan hanya saat \(y\) bernilai biner dan mengabaikan nilai pecahan dalam relaksasi LP. Pastikan pula bahwa \(x\le My\) benar-benar terpenuhi, bukan sekadar bahwa \(x\) dan \(y\) berada dalam rentang masing-masing.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menetapkan keputusan buka atau tutup melalui perbandingan laba bersih, lalu melaporkan volume optimal yang konsisten dengan keputusan tersebut.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menentukan nilai optimal variabel pengaktifan \(y^*\) dan volume \(x^*\) dengan membandingkan laba bersih saat fasilitas dibuka dan saat ditutup.</p>
<h4>Poin bahasan</h4>
<ul><li>Laba bersih operasi terbuka setelah dikurangi biaya tetap.</li><li>Perbandingan laba bersih operasi terbuka dengan laba saat tutup.</li><li>Penafsiran pasangan keputusan optimal \((y^*,x^*)\).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(y\in\{0,1\}\) menyatakan status operasi, dengan \(y=1\) berarti buka dan \(y=0\) berarti tutup; \(x\) adalah volume produksi; \(p\) harga jual per unit; \(c\) biaya variabel per unit; \(F\) biaya tetap; dan \(U\) kapasitas maksimum. Kendala aktivasi \(0\le x\le Uy\) memaksa \(x=0\) saat tutup. Laba bersihnya \(\pi(x,y)=(p-c)x-Fy\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung laba terbaik saat buka, \(\pi_{\text{buka}}^*=\max_{0\le x\le U}\{(p-c)x-F\}\), lalu bandingkan dengan laba saat tutup, \(\pi_{\text{tutup}}=0\). Jika \(\pi_{\text{buka}}^*>0\), pilih \(y^*=1\) dan \(x^*\in\arg\max_{0\le x\le U}(p-c)x\). Jika \(\pi_{\text{buka}}^*<0\), pilih \(y^*=0,\ x^*=0\). Jika kedua laba sama, kedua keputusan sama-sama optimal; kebijakan pemecah seri dapat menetapkan tutup. Untuk \(p>c\), volume terbaik saat buka adalah \(U\); untuk \(p\le c\), volume terbaik saat buka adalah \(0\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: \(p=12,\ c=7,\ F=20,\ U=10\). Jika buka, volume terbaik \(x=10\) dan laba bersih \(=(12-7)(10)-20=30\). Jika tutup, laba \(0\). Maka \(y^*=1,\ x^*=10\).</li><li>Latihan: \(p=9,\ c=6,\ F=18,\ U=8\). Tentukan keputusan dan volume optimal dengan membandingkan laba bersih. Kunci: Laba buka \(=(9-6)(8)-18=6\), sedangkan laba tutup \(=0\); jadi \(y^*=1,\ x^*=8\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan mengasumsikan satu produk, parameter tetap, kapasitas \(U\), dan tidak ada kendala lain yang mengubah laba. Biaya tetap hanya timbul jika operasi dibuka.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.C dan mengantar ke Subbab 8.E; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan pendapatan dengan biaya tetap tanpa mengurangkan biaya variabel, mengabaikan laba tutup sebesar nol, atau menetapkan \(x>0\) saat \(y=0\). Volume optimal harus berasal dari optimasi laba operasi terbuka, bukan ditentukan terpisah dari keputusan aktivasi.</p>
</details>

<details><summary><h3>E. Batas bawah model biaya tetap sewa gedung</h3></summary>
<p><strong>Brief:</strong> Menilai batas dan kelayakan cabang pada model biaya tetap untuk kontrak sewa gedung cabang.</p>
<h4>Tujuan</h4>
<p>Menentukan bagaimana batas peubah aktivasi memengaruhi kelayakan cabang dan nilai solusi, serta membedakan batas relaksasi dari solusi yang memenuhi syarat biner.</p>
<h4>Poin bahasan</h4>
<ul><li>Relasi antara keputusan menyewa dan kapasitas gedung.</li><li>Pemeriksaan kelayakan ketika nilai peubah aktivasi dibatasi pada cabang tertentu.</li><li>Perbandingan batas bawah relaksasi dengan biaya solusi integer terbaik.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(s\in\{0,1\}\) menyatakan apakah gedung disewa dan \(d\ge 0\) menyatakan jumlah meja kerja yang disediakan. Kontrak menimbulkan biaya tetap Rp12.000 dan biaya Rp300 per meja. Kebutuhan minimum adalah 40 meja, sedangkan kapasitas gedung 60 meja. Modelnya meminimalkan \(C=12.000s+300d\), dengan \(d\ge40\) dan \(d\le60s\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada relaksasi akar, \(s\) boleh bernilai pecahan. Karena \(d\ge40\) dan \(d\le60s\), diperoleh \(s\ge40/60=2/3\). Biaya terendah relaksasi terjadi pada \(d=40\) dan \(s=2/3\), sehingga batas bawahnya \(12.000(2/3)+300(40)=8.000+12.000=\) Rp20.000. Pada cabang \(s=0\), kendala kapasitas memberi \(d\le0\), bertentangan dengan \(d\ge40\); cabang ini tidak layak. Pada cabang \(s=1\), biaya minimum tercapai pada \(d=40\), dengan \(d\le60\), sehingga biayanya \(12.000+300(40)=\) Rp24.000. Nilai Rp24.000 menjadi solusi integer terbaik; selisihnya dari batas bawah relaksasi adalah Rp4.000.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Verifikasi ketidaklayakan cabang \(s=0\) dengan menggabungkan batas \(d\le60s\) dan kebutuhan \(d\ge40\).</li><li>Jika kebutuhan naik menjadi 55 meja dan kapasitas tetap 60, hitung biaya cabang \(s=1\) dan tentukan apakah cabang \(s=0\) tetap tidak layak.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada satu gedung, satu keputusan sewa, biaya linear, dan satu batas kapasitas. Pajak, diskon kontrak, pilihan beberapa lokasi, serta ketidakpastian permintaan tidak dimodelkan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.D dan mengantar ke Bab 9; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai pecahan \(s=2/3\) sebagai keputusan kontrak yang sah mengabaikan syarat biner. Kesalahan lain ialah menilai cabang \(s=0\) hanya dari biaya tetap tanpa memeriksa pertentangan antara kebutuhan minimum dan kapasitas aktif.</p>
</details>

</details>

<details><summary><h2>Bab 9: Kendala urutan pemilihan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan syarat prasyarat logis antarproyek dalam bentuk pertaksamaan biner.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Contoh pemodelan prasyarat pemilihan: keputusan memilih B mensyaratkan keputusan memilih A.</p>
<h4>Tujuan</h4>
<p>Merumuskan hubungan urutan atau prasyarat logis antara dua pilihan biner sebagai kendala program linear biner.</p>
<h4>Poin bahasan</h4>
<ul><li>Arti implikasi: jika B dipilih, A harus dipilih.</li><li>Representasi keputusan dengan variabel biner.</li><li>Terjemahan implikasi menjadi pertaksamaan linear.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan y_A = 1 jika A dipilih dan y_A = 0 jika tidak; y_B didefinisikan serupa. Prasyarat “B hanya boleh dipilih jika A dipilih” berarti y_B = 1 mengharuskan y_A = 1, dengan y_A, y_B ∈ {0,1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Formulasikan kendala y_B ≤ y_A. Jika y_B = 1, kendala memaksa y_A = 1. Jika y_B = 0, kedua nilai y_A memenuhi kendala. Dengan demikian, pasangan (y_A, y_B) yang diizinkan adalah (0,0), (1,0), dan (1,1); pasangan (0,1) dilarang. Tetapkan variabel biner, identifikasi pilihan yang menjadi prasyarat, lalu tambahkan pertaksamaan tersebut ke model.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: A adalah studi kelayakan dan B adalah pembangunan fasilitas. Jika B dibangun, studi A harus dipilih. Modelkan dengan y_B ≤ y_A. Keputusan (y_A, y_B) = (0,1) tidak layak karena 1 ≤ 0 salah; keputusan (1,1) layak karena 1 ≤ 1 benar.</li><li>Latihan: C hanya boleh dipilih jika D dipilih. Gunakan y_C dan y_D sebagai variabel biner. Kunci: y_C ≤ y_D, dengan y_C, y_D ∈ {0,1}.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas satu prasyarat searah antara dua pilihan biner. Kendala biaya, kapasitas, dan hubungan logis yang lebih kompleks tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 8 dan mengantar ke Subbab 9.B; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Membalik pertaksamaan menjadi y_A ≤ y_B, yang justru menyatakan bahwa pemilihan A mensyaratkan B. Kendala y_B ≤ y_A tidak mewajibkan A dipilih setiap kali A tersedia; kendala itu hanya melarang B dipilih tanpa A.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan cara memeriksa hasil pemilihan fase proyek terhadap prasyarat urutan A → B → C menggunakan variabel biner dan uji kelayakan.</p>
<h4>Tujuan</h4>
<p>Peserta dapat menguji apakah kombinasi fase terpilih memenuhi prasyarat, membedakan hasil layak dari hasil yang melanggar, dan menelusuri kendala yang menyebabkan pelanggaran.</p>
<h4>Poin bahasan</h4>
<ul><li>Penerjemahan urutan fase menjadi kendala logis.</li><li>Pemeriksaan kombinasi nilai biner dan identifikasi pelanggaran prasyarat.</li><li>Validasi hasil terhadap seluruh hubungan berurutan dalam proyek.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(y_A,y_B,y_C\in\{0,1\}\), dengan nilai 1 menandakan fase dipilih dan 0 menandakan fase tidak dipilih. Urutan A → B → C berarti fase B hanya boleh dipilih jika A dipilih, sedangkan C hanya boleh dipilih jika B dipilih. Prasyarat tersebut ditulis \(y_B\leq y_A\) dan \(y_C\leq y_B\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa hasil, substitusikan nilai biner ke setiap kendala prasyarat. Hasil layak jika seluruh pertaksamaan terpenuhi; jika satu saja gagal, kombinasi itu melanggar urutan. Pada pasangan A dan B, uji \(y_B\leq y_A\) menghasilkan empat kemungkinan berikut: <table><thead><tr><th>\(y_A\)</th><th>\(y_B\)</th><th>Uji</th><th>Status</th></tr></thead><tbody><tr><td>0</td><td>0</td><td>0 ≤ 0</td><td>Sah</td></tr><tr><td>0</td><td>1</td><td>1 ≤ 0</td><td>Melanggar prasyarat</td></tr><tr><td>1</td><td>0</td><td>0 ≤ 1</td><td>Sah</td></tr><tr><td>1</td><td>1</td><td>1 ≤ 1</td><td>Sah</td></tr></tbody></table> Pemeriksaan fase C dilakukan terpisah dengan \(y_C\leq y_B\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Proyek memiliki fase A (perancangan), B (pembangunan), dan C (pengujian), dengan urutan A → B → C. Untuk hasil \((y_A,y_B,y_C)=(1,1,0)\), diperoleh \(1\leq1\) dan \(0\leq1\); kedua prasyarat terpenuhi, sehingga hasil sah. Jika hasilnya \((0,1,0)\), kendala \(y_B\leq y_A\) menjadi \(1\leq0\), sehingga hasil melanggar prasyarat.</li><li>Latihan: Periksa hasil \((y_A,y_B,y_C)=(1,0,1)\) terhadap urutan A → B → C. Kunci: Melanggar; \(y_C\leq y_B\) menjadi \(1\leq0\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada validasi kendala prasyarat deterministik dengan variabel biner. Biaya, durasi, kapasitas, ketidakpastian, dan optimasi jadwal tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.A dan mengantar ke Subbab 9.C; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(y_A\leq y_B\) sebagai kendala yang benar untuk urutan A sebelum B; pertaksamaan itu justru dapat mewajibkan B ketika A dipilih. Kekeliruan lain ialah memeriksa \(y_B\leq y_A\) tetapi melewatkan kendala \(y_C\leq y_B\).</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menutup analisis kendala urutan pemilihan dengan menguji solusi kandidat terhadap prasyarat dan ketergantungan ganda.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah solusi kandidat memenuhi kedua kendala logis sebelum solusi dinyatakan layak.</p>
<h4>Poin bahasan</h4>
<ul><li>Uji prasyarat B terhadap A melalui \(y_B \leq y_A\).</li><li>Uji ketergantungan C pada A dan B melalui \(y_C \leq y_A+y_B\).</li><li>Nyatakan kandidat layak hanya jika seluruh kendala terpenuhi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel biner \(y_A,y_B,y_C\in\{0,1\}\) bernilai 1 jika pilihan terkait diambil dan 0 jika tidak. Kendala \(y_B \leq y_A\) mensyaratkan A dipilih apabila B dipilih. Kendala \(y_C \leq y_A+y_B\) mensyaratkan sedikitnya satu dari A atau B dipilih apabila C dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap kandidat, substitusikan nilai variabel ke kedua pertaksamaan. Contoh, kandidat \((y_A,y_B,y_C)=(1,1,1)\) menghasilkan \(1\leq1\) dan \(1\leq1+1=2\); keduanya benar, sehingga kandidat layak terhadap kendala ini. Jika satu pertaksamaan saja tidak terpenuhi, kandidat tidak layak.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk \((y_A,y_B,y_C)=(1,1,1)\), kedua kendala terpenuhi: \(1\leq1\) dan \(1\leq2\).</li><li>Latihan: Uji kandidat \((y_A,y_B,y_C)=(0,1,1)\). Kunci: Tidak layak; \(y_B\leq y_A\) menjadi \(1\leq0\), yang salah, meskipun \(y_C\leq y_A+y_B\) menjadi \(1\leq1\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pemeriksaan pada dua kendala yang tercantum; kelayakan terhadap kendala lain dan optimalitas tujuan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.B dan mengantar ke Subbab 9.D; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(y_C\leq y_A+y_B\) mensyaratkan A dan B sekaligus. Untuk variabel biner, kendala tersebut hanya mensyaratkan sekurang-kurangnya satu dari keduanya dipilih saat C dipilih. Kesalahan lain ialah memeriksa satu pertaksamaan saja lalu menyatakan kandidat layak.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Mencatat dan memeriksa urutan proyek terpilih setelah kendala prasyarat dan anggaran diterapkan.</p>
<h4>Tujuan</h4>
<p>Menyimpulkan urutan pemilihan proyek optimal dengan memastikan setiap prasyarat dipenuhi dan jumlah biaya tidak melampaui anggaran.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencatatan proyek terpilih beserta urutannya, biaya, dan nilai manfaat.</li><li>Pemeriksaan prasyarat melalui posisi proyek pendahulu sebelum proyek yang bergantung padanya.</li><li>Verifikasi anggaran dan perbandingan nilai manfaat untuk menetapkan solusi optimal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proyek \(i\), \(c_i\) menyatakan biaya dan \(v_i\) menyatakan manfaat. Urutan terpilih ditulis \(\pi=(i_1,\ldots,i_k)\). Jika \(i\prec j\), proyek \(i\) wajib mendahului proyek \(j\). Anggaran maksimum dinyatakan dengan \(B\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat urutan \(\pi\), lalu hitung biaya total \(C(\pi)=\sum_{i\in\pi}c_i\) dan manfaat total \(V(\pi)=\sum_{i\in\pi}v_i\). Terima urutan hanya jika \(C(\pi)\le B\) dan setiap relasi prasyarat \(i\prec j\) dipenuhi. Di antara urutan yang layak, pilih yang memaksimalkan \(V(\pi)\); laporkan urutan, biaya total, manfaat total, serta pemeriksaan kendalanya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Anggaran \(B=8\). Proyek A berbiaya 3 dan bernilai 5; B berbiaya 2 dan bernilai 3; C berbiaya 4 dan bernilai 8 serta mensyaratkan A; D berbiaya 3 dan bernilai 6 serta mensyaratkan B. Urutan A, B, D memenuhi prasyarat, memakai biaya \(3+2+3=8\), dan menghasilkan manfaat \(5+3+6=14\). Kombinasi A, B, C berbiaya 9 sehingga tidak layak; A, C bernilai 13, B, D bernilai 9, dan A, B bernilai 8. Maka A, B, D optimal; urutan B, A, D memberi hasil setara.</li><li>Latihan: Dengan data contoh, catat biaya dan manfaat urutan B, D, lalu tentukan apakah urutan itu layak. Kunci: Layak; B mendahului D, biaya \(2+3=5\le8\), dan manfaat \(3+6=9\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada pencatatan dan verifikasi solusi proyek yang telah dibandingkan. Pemodelan prasyarat dan pencarian solusi dibahas pada subbab terkait, bukan dikembangkan sebagai algoritme optimasi tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.C dan mengantar ke Subbab 9.E; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Mencatat himpunan proyek tanpa urutan sehingga prasyarat tidak dapat diperiksa; menjumlahkan biaya atau manfaat secara keliru; serta menyebut solusi optimal tanpa membandingkannya dengan kombinasi layak lain.</p>
</details>

<details><summary><h3>E. Kendala urutan audit dan migrasi server</h3></summary>
<p><strong>Brief:</strong> Subbab 9.E melatih perumusan kendala biner untuk menyatakan urutan kegiatan dan mengaktifkan kegiatan bersyarat. Contoh utama mengatur audit fase A, audit fase B, lalu migrasi server.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menulis kendala logis dalam model biner, menghubungkan keputusan pelaksanaan dengan waktu mulai kegiatan, serta memilih konstanta relaksasi yang cukup besar tetapi terikat pada horizon jadwal.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi keputusan pelaksanaan menggunakan variabel biner.</li><li>Kendala presedensi untuk audit fase A sebelum audit fase B.</li><li>Pengaktifan migrasi server setelah audit fase B dengan formulasi konstanta besar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(s_A,s_B,s_M\) menyatakan waktu mulai audit fase A, audit fase B, dan migrasi server, dalam satuan hari. Durasi ketiganya berturut-turut 2, 3, dan 4 hari. Variabel \(m\in\{0,1\}\) bernilai 1 jika migrasi dilaksanakan dan 0 jika tidak. Semua kegiatan harus berada dalam horizon hari ke-0 sampai hari ke-9; audit A dan B wajib dilaksanakan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kendala jadwalnya adalah \(s_A+2\le s_B\), \(s_B+3\le9\), \(0\le s_A,s_B\le9\), dan \(0\le s_M\le9m\). Syarat bahwa migrasi, jika dipilih, dimulai setelah audit B selesai ditulis sebagai \(s_B+3\le s_M+9(1-m)\). Saat \(m=1\), kendala terakhir menjadi \(s_B+3\le s_M\); saat \(m=0\), batas \(s_B+3\le9\) membuat kendala itu terpenuhi, sedangkan \(s_M\le0\) menetapkan waktu mulai migrasi ke nol. Konstanta 9 memadai karena waktu selesai audit B tidak melebihi hari ke-9. Jika migrasi dipilih, jadwal \(s_A=0,\ s_B=2,\ s_M=5\) memenuhi urutan dan berakhir pada hari ke-9.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Periksa jadwal \(s_A=1,\ s_B=3,\ s_M=6,\ m=1\). Hitung waktu selesai tiap kegiatan dan tentukan apakah semua kendala dipenuhi.</li><li>Ubah syarat menjadi migrasi hanya boleh dilakukan jika audit fase B selesai paling lambat hari ke-5; nyatakan kendala yang mengaitkan waktu selesai audit B dengan \(m\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada presedensi deterministik, aktivasi satu kegiatan, dan horizon waktu tetap. Tidak dibahas sumber daya bersama, durasi tak pasti, maupun optimasi urutan dengan banyak kegiatan yang saling bersaing.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.D dan mengantar ke Bab 10; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Membalik arah pertidaksamaan presedensi sehingga kegiatan prasyarat justru dimulai belakangan; menggunakan konstanta relaksasi yang terlalu kecil sehingga pilihan \(m=0\) tetap membatasi audit; atau lupa mengikat \(s_M\) pada \(m\), sehingga waktu mulai migrasi dapat bernilai positif meskipun migrasi tidak dijalankan.</p>
</details>

</details>

<details><summary><h2>Bab 10: Model pemilihan proyek terbatas anggaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas masalah ransel biner 0-1 untuk portofolio proyek di bawah plafon dana.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Merumuskan dan menyelesaikan model ransel biner 0-1 untuk memilih 4 kandidat proyek di bawah anggaran 10.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi seluruh kombinasi biner layak untuk menemukan nilai portofolio maksimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisikan $y_i \in \{0,1\}$ untuk Proyek 1–4 dengan biaya $[4,5,3,6]$ dan manfaat $[40,48,28,55]$.</li><li>Susun kendala plafon dana $4y_1+5y_2+3y_3+6y_4 \le 10$.</li><li>Pilih kombinasi layak berjumlah manfaat tertinggi di antara $2^4=16$ vektor biner.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah biner $y_i = 1$ berarti proyek $i$ didanai; $y_i = 0$ berarti ditunda ($i=1,2,3,4$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) Hitung total biaya tiap kombinasi; (2) Buang yang $>10$; (3) Bandingkan manfaat total untuk memilih $y^*$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10A): Vektor optimal $y^*=(1,0,0,1)$ (Proyek 1 & 4) menghabiskan biaya $10$ dengan manfaat total **$95$**.</li><li>Latihan (10A): Bandingkan vektor heuristik $(1,1,0,0)$ terhadap $(1,0,0,1)$. Kunci: biaya $9$ layak, tetapi manfaat $88$ tertinggal $7$ poin.</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 10A berada pada contoh kasus (model pemilihan proyek terbatas anggaran); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 9 dan mengantar ke Subbab 10.B; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan urutan rasio manfaat/biaya secara serakah sehingga berhenti di $(1,1,0,0)$ bernilai $88$.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa kelayakan dan nilai solusi pada model ransel biner 0-1 dengan batas anggaran.</p>
<h4>Tujuan</h4>
<p>Menilai kandidat pilihan proyek dengan menguji batas anggaran dan menghitung nilai totalnya, lalu membandingkan kandidat yang layak.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi keputusan proyek menggunakan variabel biner.</li><li>Pengujian kelayakan berdasarkan total biaya dan anggaran.</li><li>Perbandingan nilai kandidat layak untuk memeriksa solusi terbaik.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proyek ke-i, y<sub>i</sub> = 1 berarti proyek dipilih dan y<sub>i</sub> = 0 berarti tidak dipilih. Biaya proyek adalah c = (4, 5, 3, 6), nilainya v = (40, 48, 28, 55), dan anggaran B = 10. Kandidat y layak jika ∑c<sub>i</sub>y<sub>i</sub> ≤ 10; nilai kandidat dihitung dengan ∑v<sub>i</sub>y<sub>i</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap kandidat biner, hitung C(y) = 4y<sub>1</sub> + 5y<sub>2</sub> + 3y<sub>3</sub> + 6y<sub>4</sub> dan V(y) = 40y<sub>1</sub> + 48y<sub>2</sub> + 28y<sub>3</sub> + 55y<sub>4</sub>. Terima kandidat sebagai layak hanya jika C(y) ≤ 10; bandingkan V(y) di antara kandidat layak. Misalnya, (1,0,0,1) memiliki C = 4 + 6 = 10 dan V = 40 + 55 = 95; (0,1,1,0) memiliki C = 5 + 3 = 8 dan V = 48 + 28 = 76; (1,1,0,0) memiliki C = 4 + 5 = 9 dan V = 40 + 48 = 88; sedangkan (0,1,0,1) memiliki C = 5 + 6 = 11 sehingga tidak layak. Di antara kandidat layak tersebut, (1,0,0,1) memberi nilai tertinggi, yaitu 95.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Kandidat (1,0,0,1) memenuhi anggaran tepat sebesar 10 dan menghasilkan nilai 95. Kandidat (0,1,0,1) bernilai 103, tetapi biayanya 11 sehingga harus ditolak.</li><li>Latihan: Periksa kandidat (0,1,1,0) dan (1,1,0,0). Tentukan biaya, nilai, dan kandidat yang lebih baik. Kunci: Biayanya berturut-turut 8 dan 9; nilainya 76 dan 88. Keduanya layak, dan (1,1,0,0) lebih baik.</li></ul>
<h4>Batas Cakupan</h4>
<p>Bahasan dibatasi pada pemeriksaan kandidat biner dengan biaya, nilai, dan anggaran yang telah ditetapkan. Pembuktian optimalitas melalui enumerasi seluruh kombinasi dan metode penyelesaian lain tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.A dan mengantar ke Subbab 10.C; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap nilai tinggi cukup untuk menerima kandidat tanpa menguji anggaran; menjumlahkan biaya atau nilai proyek yang tidak dipilih; dan memperlakukan variabel biner seolah-olah dapat mengambil nilai pecahan.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menutup pembahasan model ransel biner 0-1 dengan memeriksa kelayakan solusi, menghitung nilai total, dan membandingkan hasil optimasi dengan heuristik rasio nilai terhadap biaya.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi kendala anggaran dan nilai solusi, lalu menjelaskan mengapa pemilihan berdasarkan rasio belum tentu menghasilkan nilai maksimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Uji kelayakan pilihan proyek melalui kendala anggaran.</li><li>Hitung nilai total pilihan dan bandingkan dengan solusi optimal.</li><li>Evaluasi heuristik rasio nilai/biaya sebagai pembanding, bukan pengganti pembuktian optimalitas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proyek \(i=1,\ldots,4\), \(x_i\in\{0,1\}\) menyatakan apakah proyek dipilih. Biaya \(c=(4,5,3,6)\), nilai \(v=(40,48,28,55)\), dan anggaran \(B=10\). Model memaksimumkan \(\sum_i v_i x_i\) dengan kendala \(\sum_i c_i x_i\leq B\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap pilihan, hitung \(C=\sum_i c_i x_i\) dan \(V=\sum_i v_i x_i\); pilihan layak jika \(C\leq10\). Urutan rasio \(v_i/c_i\) ialah \(10,\ 9{,}6,\ 28/3\approx9{,}33,\ 55/6\approx9{,}17\). Heuristik yang memeriksa urutan tersebut dan mengambil proyek selama anggaran masih cukup memilih proyek 1 dan 2: \(C=4+5=9\leq10\), \(V=40+48=88\). Namun, proyek 1 dan 4 memberi \(C=4+6=10\) dan \(V=40+55=95\); pilihan ini layak dan lebih bernilai. Pemeriksaan seluruh pasangan menunjukkan nilai maksimum 95 dicapai oleh proyek 1 dan 4.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Vektor pilihan \((1,0,0,1)\) menghasilkan biaya \(4+6=10\) dan nilai \(40+55=95\). Karena biayanya tidak melebihi anggaran, pilihan ini layak.</li><li>Latihan: Uji pilihan proyek 2 dan 3 terhadap anggaran, lalu hitung nilainya. Kunci: Biaya \(5+3=8\leq10\), sehingga layak; nilainya \(48+28=76\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada verifikasi solusi contoh dan perbandingan dengan heuristik rasio; tidak membahas algoritma umum atau bukti formal optimalitas untuk semua instans.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.B dan mengantar ke Subbab 10.D; Sumber: Nemhauser &amp; Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap urutan rasio selalu menghasilkan solusi optimal, menerima pilihan yang melampaui anggaran, atau menghitung nilai tanpa menjumlahkan kontribusi setiap proyek terpilih.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan cara mencatat dan memeriksa keluaran model ransel biner, lalu membandingkan portofolio optimal dengan pilihan hasil heuristik serakah.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu menuliskan solusi optimal beserta nilai, pemakaian anggaran, dan sisa anggarannya, serta menjelaskan selisih hasilnya dari heuristik serakah.</p>
<h4>Poin bahasan</h4>
<ul><li>Format pencatatan vektor keputusan, nilai portofolio, biaya, dan sisa anggaran.</li><li>Portofolio optimal y*=(1,0,0,1), bernilai 95, dengan sisa anggaran 0.</li><li>Perbandingan dengan pilihan serakah y1+y2 yang berbiaya 9 dan bernilai 88.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proyek ke-i, y_i∈{0,1} menyatakan apakah proyek dipilih. Vektor y mencatat seluruh keputusan, V(y) menyatakan nilai portofolio, B anggaran, dan C(y) biaya total. Sisa anggaran dihitung sebagai B−C(y).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat solusi sebagai (y*, V(y*), C(y*), B−C(y*)). Untuk data pada subbab ini, y*=(1,0,0,1), V(y*)=95, dan B−C(y*)=0. Pilihan serakah y1+y2 menggunakan biaya 9 dan menghasilkan nilai 88; karena 95&gt;88, pilihan itu tertinggal 7 satuan nilai dari optimum. Perbandingan ini menunjukkan bahwa urutan pemilihan berdasarkan rasio atau nilai lokal tidak menjamin nilai total terbesar.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Catatan akhir model ialah y*=(1,0,0,1), nilai 95, dan sisa anggaran 0. Heuristik yang memilih y1+y2 memperoleh nilai 88 dengan biaya 9, sehingga selisih terhadap optimum adalah 95−88=7.</li><li>Latihan: Berapa selisih nilai portofolio optimal dan pilihan serakah? Kunci: 7.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada pencatatan dan interpretasi hasil. Pembuktian optimalitas, perancangan heuristik, dan analisis sensitivitas tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.C dan mengantar ke Subbab 10.E; Sumber: Nemhauser &amp; Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pilihan serakah pasti optimal, menyamakan biaya dengan nilai, atau mencatat sisa anggaran tanpa mengurangkan biaya dari anggaran. Periksa pula bahwa setiap komponen vektor keputusan biner dan bahwa nilai perbandingan menggunakan besaran yang sama.</p>
</details>

<details><summary><h3>E. Kendala biner portofolio riset pertanian</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih perumusan kendala biner melalui seleksi portofolio riset pupuk, irigasi, dan sensor lahan dengan anggaran terbatas.</p>
<h4>Tujuan</h4>
<p>Merumuskan batas anggaran, syarat minimum, dan hubungan kebergantungan proyek sebagai pertidaksamaan linear berbasis peubah biner.</p>
<h4>Poin bahasan</h4>
<ul><li>Portofolio mencakup riset pupuk berbiaya 12 juta rupiah, irigasi 18 juta rupiah, dan sensor lahan 9 juta rupiah; anggaran tersedia sebesar 30 juta rupiah.</li><li>Kendala anggaran membatasi biaya total, sedangkan syarat minimum menjamin riset pupuk atau irigasi terpilih.</li><li>Hubungan kebergantungan menyatakan bahwa sensor lahan hanya dapat dipilih jika proyek irigasi juga dipilih.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan peubah biner p untuk riset pupuk, i untuk irigasi, dan s untuk sensor lahan. Nilai 1 berarti proyek dipilih, sedangkan 0 berarti tidak dipilih; p, i, s ∈ {0,1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kendala anggaran adalah 12p + 18i + 9s ≤ 30. Syarat memilih sekurang-kurangnya satu dari proyek pupuk atau irigasi ditulis p + i ≥ 1. Kebergantungan sensor pada irigasi dinyatakan s ≤ i. Sebagai pemeriksaan, p = 1, i = 1, s = 0 menghasilkan biaya 12 + 18 = 30 juta rupiah dan memenuhi ketiga kendala.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Tuliskan kendala agar proyek riset pupuk dan sensor lahan tidak dapat dipilih bersamaan.</li><li>Tuliskan kendala yang mewajibkan irigasi dipilih apabila sensor lahan dipilih, lalu periksa apakah pilihan p = 0, i = 1, s = 1 memenuhi anggaran.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penerjemahan syarat pemilihan proyek menjadi kendala biner. Penentuan nilai manfaat, optimasi portofolio, dan analisis sensitivitas tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.D dan mengantar ke Subbab 10.F; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi memasukkan biaya proyek yang tidak dipilih, membalik arah pertidaksamaan anggaran, dan menulis kebergantungan sebagai i ≤ s sehingga irigasi justru diwajibkan setiap kali sensor tidak dipilih.</p>
</details>

<details><summary><h3>F. Pemangkasan cabang dengan ransel fraksional</h3></summary>
<p><strong>Brief:</strong> Menggunakan batas atas relaksasi knapsack fraksional untuk menilai apakah suatu cabang pencarian masih dapat mengungguli solusi bulat terbaik.</p>
<h4>Tujuan</h4>
<p>Menentukan kapan cabang pada model pemilihan proyek dapat dihentikan dengan membandingkan nilai maksimum relaksasinya dan nilai incumbent.</p>
<h4>Poin bahasan</h4>
<ul><li>Incumbent adalah solusi bulat layak dengan nilai objektif terbaik yang telah ditemukan.</li><li>Batas atas fraksional dihitung dengan mempertahankan keputusan cabang, lalu mengisi sisa anggaran menurut rasio nilai terhadap biaya.</li><li>Cabang untuk maksimisasi dapat dipangkas jika batas atasnya tidak melebihi nilai incumbent.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proyek \(i\), \(x_i\in\{0,1\}\) menyatakan keputusan pemilihan, \(c_i\) biaya, dan \(v_i\) nilai. Pada relaksasi fraksional, variabel proyek yang belum diputuskan boleh bernilai di antara 0 dan 1. Incumbent \(I\) ialah nilai objektif solusi bulat layak terbaik; \(UB\) menyatakan batas atas cabang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan proyek yang belum diputuskan menurut rasio \(v_i/c_i\) dari terbesar ke terkecil. Setelah keputusan cabang diterapkan, isi sisa anggaran dengan proyek dalam urutan tersebut; proyek terakhir boleh diambil sebagian. Jumlah nilai yang diperoleh, termasuk nilai proyek yang telah dipilih, menjadi \(UB\). Untuk masalah maksimisasi, pangkas cabang jika \(UB\le I\); jika \(UB>I\), batas ini saja belum cukup untuk memangkasnya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Anggaran 10. Proyek \(U\) berbiaya 10 dan bernilai 24; \(P\), berbiaya 3 dan bernilai 8; \(R\), berbiaya 4 dan bernilai 9; \(S\), berbiaya 5 dan bernilai 10; serta \(T\), berbiaya 6 dan bernilai 11. Pada cabang \(x_U=0,\ x_P=1\), sisa anggaran adalah \(10-3=7\). Rasio proyek tersisa: \(R=9/4=2{,}25\), \(S=10/5=2\), dan \(T=11/6\). Relaksasi mengambil seluruh \(R\) dan \(3/5\) bagian \(S\), sehingga \(UB=8+9+(3/5)(10)=23\). Solusi \(x_U=1\) menghasilkan incumbent \(I=24\) dengan biaya 10. Karena \(23\le24\), cabang tersebut dipangkas.</li><li>Latihan: jika incumbent berubah menjadi 22, tentukan apakah cabang pada contoh masih dapat dipangkas berdasarkan batas fraksionalnya. Jelaskan perbandingan \(UB\) dan \(I\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada knapsack biner dengan satu kendala anggaran dan batas atas dari relaksasi fraksional. Batas ini tidak selalu sama dengan nilai solusi bulat terbaik di dalam cabang.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.E dan mengantar ke Bab 11; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap solusi fraksional sebagai solusi proyek yang dapat dijalankan, mengurutkan proyek berdasarkan nilai tanpa membagi dengan biaya, atau memangkas cabang saat \(UB>I\). Pastikan pula biaya proyek yang sudah dipilih telah dikurangkan sebelum kapasitas sisa diisi.</p>
</details>

</details>

<details><summary><h2>Bab 11: Tabel cabang dan batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan format tabel iterasi simpul, batas LP, status bulat, dan nilai petahana.</p>

<details><summary><h3>A. Kolom simpul</h3></summary>
<p><strong>Brief:</strong> Subbab ini merinci kolom simpul dalam tabel cabang dan batas untuk mencatat relaksasi LP, batas nilai, status pemrosesan, dan nilai petahana.</p>
<h4>Tujuan</h4>
<p>Peserta mampu membaca dan mengisi kolom simpul secara konsisten saat menelusuri pohon cabang dan batas, serta membedakan nilai relaksasi LP dari nilai petahana.</p>
<h4>Poin bahasan</h4>
<ul><li><strong>ID Simpul</strong> mengidentifikasi simpul dan posisinya dalam pohon; ID anak dapat mencantumkan ID induk atau tingkat percabangan.</li><li><strong>Kendala Tambahan</strong> merekam syarat yang dibentuk oleh percabangan dan ditambahkan pada kendala model asal.</li><li><strong>Solusi LP</strong> berisi solusi relaksasi pada simpul; <strong>Batas LP</strong> berisi nilai fungsi tujuan relaksasi yang menjadi batas bagi solusi integer di simpul itu.</li><li><strong>Status</strong> mencatat simpul sebagai Aktif, Terpangkas, atau Optimal; <strong>Nilai Petahana (incumbent)</strong> mencatat nilai terbaik dari solusi integer layak yang sudah ditemukan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel cabang dan batas menata informasi tiap simpul dalam satu baris. Untuk maksimisasi, nilai relaksasi LP pada simpul \(i\), ditulis \(z_i^{LP}\), merupakan batas atas bagi nilai solusi integer di simpul tersebut. Nilai petahana \(z^*\) adalah nilai fungsi tujuan solusi integer layak terbaik yang telah ditemukan. Status Aktif berarti simpul belum diselesaikan; Terpangkas berarti simpul tidak perlu dikembangkan lagi; Optimal berarti solusi simpul telah memenuhi syarat optimalitas integer. Nilai petahana dapat diperbarui ketika ditemukan solusi integer yang lebih baik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap simpul, salin kendala model asal, tambahkan Kendala Tambahan, lalu selesaikan relaksasi LP untuk memperoleh Solusi LP dan Batas LP. Pada masalah maksimisasi, pangkas simpul jika relaksasinya tak layak, solusinya integer, atau \(z_i^{LP}\le z^*\). Jika belum terpenuhi salah satu kondisi tersebut, tandai Aktif dan cabangkan variabel integer yang bernilai pecahan. Untuk minimisasi, batas relaksasi menjadi batas bawah dan aturan pembandingan disesuaikan. Perbarui Nilai Petahana hanya dari solusi integer layak.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimalkan \(3x+2y\), dengan \(2x+y\le4\), \(x+2y\le4\), \(x,y\ge0\) dan integer. Pada relaksasi LP di simpul akar, solusi \((x,y)=(4/3,4/3)\) memberi Batas LP \(20/3\). Solusi integer layak \((2,0)\) memberi Nilai Petahana 6. Baris simpul dapat mencatat ID Simpul Akar, Kendala Tambahan “—”, Solusi LP \((4/3,4/3)\), Batas LP \(20/3\), Status Aktif, dan Nilai Petahana 6. Karena \(20/3>6\) dan solusi LP pecahan, simpul belum dapat dipangkas berdasarkan batas.</li><li>Latihan: Untuk simpul maksimisasi dengan Batas LP 8, solusi LP pecahan, dan Nilai Petahana 8, tentukan status simpul menurut aturan batas. Kunci: Terpangkas, sebab \(8\le8\); simpul tidak dapat menghasilkan nilai yang melampaui petahana.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas arti dan pengisian kolom tabel pada tiap simpul. Pemilihan variabel cabang, strategi penelusuran pohon, serta pembuktian optimalitas global dibahas di bagian lain.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 10 dan mengantar ke Subbab 11.B; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan Batas LP dengan Nilai Petahana, mencatat batas tanpa menyebut arah optimisasi, atau memperbarui petahana memakai solusi pecahan. Kesalahan lain ialah menandai simpul Terpangkas hanya karena solusi LP pecahan; simpul seperti itu tetap perlu diperiksa terhadap batas dan kondisi pemangkasan lainnya.</p>
</details>

<details><summary><h3>B. Kolom batas</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan pencatatan batas relaksasi LP dan nilai petahana dalam tabel cabang-batas untuk masalah maksimisasi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan batas LP dari nilai petahana, memperbarui keduanya pada simpul bertahap, dan menggunakan perbandingannya untuk menentukan apakah simpul perlu dicabangkan atau dapat dipangkas.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas LP diperoleh dengan menyelesaikan relaksasi linear pada simpul.</li><li>Nilai petahana berasal dari solusi bulat layak terbaik yang telah ditemukan.</li><li>Untuk maksimisasi, simpul dapat dipangkas jika batas LP-nya tidak melebihi nilai petahana.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><em>UB</em> menyatakan batas atas dari nilai objektif pada relaksasi LP simpul; <em>z<sub>inc</sub></em> menyatakan nilai petahana. Pada masalah maksimisasi, relaksasi LP memberikan batas atas karena wilayah layaknya mencakup seluruh solusi bulat layak. Petahana hanya diperbarui ketika ditemukan solusi bulat layak dengan nilai objektif lebih besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap simpul, selesaikan relaksasi LP dan catat nilai objektifnya sebagai UB. Jika solusi yang ditemukan bulat dan layak, bandingkan nilainya dengan z<sub>inc</sub> lalu perbarui petahana bila nilainya lebih besar. Jika UB ≤ z<sub>inc</sub>, pangkas simpul; jika tidak, simpul masih berpotensi menghasilkan solusi yang lebih baik dan dapat dicabangkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimalkan 5x + 4y dengan kendala 2x + y ≤ 4, x + 2y ≤ 4, x,y ≥ 0, dan x,y bilangan bulat. Akar relaksasi LP memiliki solusi (4/3, 4/3) dengan nilai 12. Pada simpul 1, tambahkan x ≤ 1; solusi LP-nya (1, 3/2), bernilai 11. Cabangkan akar pada x: simpul 2 memakai x ≥ 2 dan menghasilkan solusi bulat (2, 0), bernilai 10; petahana menjadi 10. Simpul 3 berasal dari simpul 1 dengan tambahan y ≤ 1; solusi LP-nya (1, 1), bernilai 9, sehingga simpul dipangkas karena batasnya tidak melampaui petahana.
<table><thead><tr><th>Simpul</th><th>Syarat cabang</th><th>Solusi relaksasi LP</th><th>Batas LP (UB)</th><th>Nilai petahana (z<sub>inc</sub>)</th><th>Tindakan</th></tr></thead><tbody><tr><td>0</td><td>Akar</td><td>(4/3, 4/3)</td><td>12</td><td>Belum ada</td><td>Cabangkan pada x</td></tr><tr><td>1</td><td>x ≤ 1</td><td>(1, 3/2)</td><td>11</td><td>Belum ada</td><td>Cabangkan pada y</td></tr><tr><td>2</td><td>x ≥ 2</td><td>(2, 0), bulat</td><td>10</td><td>10</td><td>Petahana diperbarui; simpul selesai</td></tr><tr><td>3</td><td>x ≤ 1, y ≤ 1</td><td>(1, 1), bulat</td><td>9</td><td>10</td><td>Pangkas karena 9 ≤ 10</td></tr></tbody></table></li><li>Latihan: Pada masalah maksimisasi, sebuah simpul memiliki UB = 14 dan nilai petahana 14. Apakah simpul perlu dicabangkan? Kunci: Tidak; pangkas simpul karena UB ≤ z<sub>inc</sub>.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pencatatan batas LP dan petahana untuk masalah maksimisasi. Pemilihan variabel cabang, teknik penyelesaian relaksasi LP, dan penanganan masalah minimisasi tidak diuraikan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.A dan mengantar ke Subbab 11.C; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan batas LP dengan nilai petahana, memperbarui petahana menggunakan solusi pecahan, atau memangkas simpul maksimisasi hanya karena UB lebih kecil daripada batas LP simpul lain tanpa membandingkannya dengan petahana.</p>
</details>

<details><summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Brief:</strong> Contoh ini memperagakan pengisian tabel iterasi cabang-batas untuk program linear bilangan bulat, dari relaksasi akar hingga pemangkasan simpul karena batas dan keutuhan solusi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mencatat batas atas, solusi relaksasi, keputusan pencabangan, incumbent, dan alasan penghentian setiap simpul dalam tabel yang dapat diaudit.</p>
<h4>Poin bahasan</h4>
<ul><li>Perhitungan relaksasi linear pada simpul akar dan simpul turunannya.</li><li>Pemilihan variabel pecahan untuk pencabangan serta pembaruan incumbent.</li><li>Pemangkasan berdasarkan batas, keutuhan solusi, dan infeasibilitas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah maksimisasi, UB menyatakan batas atas nilai tujuan pada relaksasi simpul, sedangkan LB adalah nilai incumbent—nilai terbaik dari solusi bilangan bulat layak yang telah ditemukan. Simpul disebut integral jika seluruh variabel keputusan bernilai bulat; simpul infeasible jika relaksasinya tidak memiliki solusi layak. Variabel \(x,y\) pada contoh adalah bilangan bulat nonnegatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh: Maksimalkan \(z=3x+2y\), dengan kendala \(2x+y\le4\), \(x+2y\le4\), dan \(x,y\ge0\) bilangan bulat. Relaksasi akar memberi \((x,y)=(4/3,4/3)\), \(UB=20/3\); cabangkan pada \(x\). Tabel di bawah menggunakan urutan eksplorasi yang menuntaskan cabang \(x\le1\) lebih dahulu. UB dihitung dari relaksasi LP setiap simpul.<br><br>
<table><thead><tr><th>Simpul</th><th>Syarat tambahan</th><th>Solusi LP; UB</th><th>Keputusan</th></tr></thead><tbody>
<tr><td>1</td><td>Tidak ada</td><td>\((4/3,4/3)\); \(20/3\)</td><td>Cabangkan: \(x\le1\) atau \(x\ge2\).</td></tr>
<tr><td>2</td><td>\(x\le1\)</td><td>\((1,3/2)\); \(13/2\)</td><td>Cabangkan: \(y\le1\) atau \(y\ge2\).</td></tr>
<tr><td>3</td><td>\(x\le1,\ y\le1\)</td><td>\((1,1)\); \(5\)</td><td>Integral; incumbent menjadi \(5\). Pangkas karena keutuhan.</td></tr>
<tr><td>4</td><td>\(x\le1,\ y\ge2\)</td><td>\((0,2)\); \(4\)</td><td>Integral; tidak memperbaiki incumbent. Pangkas karena keutuhan.</td></tr>
<tr><td>5</td><td>\(x\ge2\)</td><td>\((2,0)\); \(6\)</td><td>Integral; incumbent menjadi \(6\). Pangkas karena keutuhan.</td></tr>
</tbody></table>
Dengan incumbent \(6\), simpul lain yang masih terbuka dapat dipangkas berdasarkan batas bila \(UB\le6\). Simpul dipangkas karena infeasibilitas bila relaksasi LP-nya tidak layak; tidak ada simpul infeasible dalam tabel contoh ini. Prosedur: pilih simpul terbuka, selesaikan relaksasi, pangkas jika infeasible, integral, atau \(UB\le LB\); jika tidak, cabangkan pada variabel pecahan dan perbarui tabel serta incumbent.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dari tabel, solusi bilangan bulat terbaik adalah \((x,y)=(2,0)\) dengan \(z=6\). Simpul 4 memiliki nilai \(z=4\), sehingga tidak menggantikan incumbent. Aturan pemangkasan infeasibilitas tetap berlaku, meskipun tidak terpicu pada pohon ini.</li><li>Latihan: Hitung nilai tujuan pada simpul 3 dan 4, lalu tentukan incumbent akhir. Kunci: Simpul 3 bernilai \(3(1)+2(1)=5\); simpul 4 bernilai \(3(0)+2(2)=4\); incumbent akhir \(6\) pada \((2,0)\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada satu model maksimisasi dengan dua variabel dan pencabangan biner pada batas variabel. Pemilihan simpul, aturan pemutus seri, serta implementasi perangkat lunak tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.B dan mengantar ke Subbab 11.D; Sumber: Land &amp; Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan UB dan LB, memangkas simpul maksimisasi saat \(UB>LB\), mencatat nilai relaksasi sebagai solusi bulat, atau menyebut simpul infeasible tanpa memeriksa kelayakan relaksasinya.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menetapkan optimalitas dengan membaca status simpul dan batasnya: solusi incumbent menjadi kandidat terbaik, sedangkan batas simpul aktif diuji untuk memastikan tidak ada kandidat yang dapat mengunggulinya.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah solusi incumbent telah optimal dengan memeriksa semua simpul aktif dalam tabel cabang-batas dan membandingkan batas masing-masing dengan nilai incumbent.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengidentifikasi solusi incumbent, simpul aktif, dan batas atas atau batas bawah sesuai arah optimasi.</li><li>Menyimpulkan optimalitas ketika tidak ada simpul aktif yang dapat menghasilkan nilai lebih baik daripada incumbent.</li><li>Membedakan simpul yang dapat dipangkas dari simpul yang masih berpotensi memperbaiki nilai terbaik.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p><em>Incumbent</em> adalah solusi layak terbaik yang telah ditemukan, dengan nilai objektif \(z_I\). Untuk maksimisasi, \(U_j\) menyatakan batas atas pada simpul aktif \(j\); simpul itu tidak dapat memperbaiki incumbent jika \(U_j \le z_I\). Untuk minimisasi, \(L_j\) adalah batas bawah dan simpul tidak dapat memperbaiki incumbent jika \(L_j \ge z_I\). Simpul aktif ialah simpul yang belum ditutup atau dipangkas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk maksimisasi, hitung \(U_{\max}=\max_{j\in A} U_j\), dengan \(A\) himpunan simpul aktif. Jika \(U_{\max}\le z_I\), incumbent optimal; jika \(U_{\max}>z_I\), optimalitas belum terbukti dan pencarian dilanjutkan. Untuk minimisasi, gunakan \(L_{\min}=\min_{j\in A}L_j\): incumbent optimal jika \(L_{\min}\ge z_I\). Periksa pula bahwa setiap batas berasal dari relaksasi yang sah dan bahwa simpul yang ditandai selesai memang tidak lagi berpotensi memperbaiki solusi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dalam masalah maksimisasi, incumbent bernilai \(25\). Tiga simpul aktif memiliki batas atas \(24\), \(22\), dan \(25\). Karena batas terbesar adalah \(25\), tidak ada simpul aktif yang dapat melampaui incumbent; nilai \(25\) terbukti optimal, meskipun simpul terakhir masih mungkin menghasilkan solusi setara.</li><li>Latihan: Incumbent masalah maksimisasi bernilai \(31\); batas atas simpul aktif adalah \(29\), \(30\), dan \(32\). Apakah optimalitas telah terbukti? Kunci: Belum; batas \(32>31\) masih memungkinkan perbaikan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada verifikasi hasil dari tabel cabang-batas. Pemilihan variabel percabangan, pembentukan relaksasi, dan perhitungan batas tiap simpul tidak diuraikan. Kesimpulan optimalitas bergantung pada ketepatan batas serta kelengkapan pencatatan simpul aktif.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.C dan mengantar ke Subbab 11.E; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan optimalitas hanya karena incumbent layak, tanpa membandingkannya dengan seluruh simpul aktif; memakai batas bawah untuk menguji maksimisasi atau batas atas untuk minimisasi; serta menganggap batas yang sama dengan nilai incumbent sebagai bukti bahwa solusi lain yang setara tidak mungkin.</p>
</details>

<details><summary><h3>E. Audit status simpul pada tabel cabang-batas</h3></summary>
<p><strong>Brief:</strong> Menafsirkan status simpul dalam tabel cabang dan batas dengan memeriksa kelayakan, batas relaksasi, serta incumbent.</p>
<h4>Tujuan</h4>
<p>Membaca status simpul aktif, terpangkas, dan optimal secara konsisten, lalu memeriksa apakah alasan perubahan status sesuai dengan batas dan nilai solusi yang tercatat.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpul aktif masih menunggu pemrosesan dan memiliki relaksasi yang layak.</li><li>Simpul terpangkas tidak perlu dikembangkan lagi karena tidak layak, batasnya tidak dapat mengungguli incumbent, atau solusinya telah terbukti integral.</li><li>Simpul optimal memberi solusi layak terbaik setelah semua simpul yang berpotensi memperbaiki incumbent diselesaikan atau dipangkas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masalah maksimisasi, incumbent \(I\) adalah nilai terbaik dari solusi integer layak yang telah ditemukan. Batas atas \(U(N)\) pada simpul \(N\) berasal dari relaksasi dan tidak boleh lebih kecil daripada nilai integer terbaik di bawah simpul tersebut. Simpul aktif belum dipangkas; simpul terpangkas telah dikeluarkan dari pencarian; simpul optimal menandai solusi akhir yang telah terbukti terbaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa kelayakan relaksasi dan nilai batas setiap simpul. Pada maksimisasi, simpul layak dapat dipangkas berdasarkan batas jika \(U(N)\le I\). Jika relaksasi menghasilkan solusi integer layak, solusi itu dapat memperbarui incumbent; simpul tersebut tidak memerlukan percabangan lanjutan. Jika relaksasi tidak layak, simpul dipangkas tanpa membandingkan batasnya dengan incumbent. Pencarian berhenti ketika tidak ada lagi simpul aktif yang dapat memperbaiki incumbent.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Sebuah bengkel memaksimalkan \(9a+7b\), dengan \(5a+4b\le7\) dan \(a,b\in\{0,1\}\), untuk memilih dua jenis paket produksi. Relaksasi akar memiliki solusi \(a=1,\ b=0{,}5\), sehingga batas atasnya \(9+7(0{,}5)=12{,}5\). Setelah percabangan pada \(a\), simpul \(a=0\) memiliki batas atas \(7\), sedangkan simpul \(a=1\) memiliki batas atas \(12{,}5\); keduanya aktif jika incumbent saat itu \(I=0\). Pada simpul \(a=1\), cabang \(b=0\) memberi nilai \(9\) dan memperbarui incumbent menjadi \(I=9\). Cabang \(b=1\) tidak layak karena \(5+4=9>7\). Simpul \(a=0\) kemudian dipangkas berdasarkan batas karena \(7\le9\). Solusi \(a=1,\ b=0\) bernilai \(9\) dan optimal. Periksa apakah setiap status akhir—aktif, terpangkas, atau optimal—sesuai dengan catatan batas dan kelayakannya.</li><li>Buat tabel pemeriksaan untuk tiga catatan hipotetis pada masalah maksimisasi: \(U(N)=11\) dengan \(I=9\) dan relaksasi layak belum integral; relaksasi tidak layak; serta solusi integer layak bernilai \(10\) dengan \(I=9\). Tentukan status yang tepat dan jelaskan dasar pemeriksaannya.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada pemeriksaan status simpul dan validitas alasan pemangkasan dalam maksimisasi. Pemilihan variabel percabangan, strategi pemilihan simpul, serta penurunan relaksasi linear tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.D dan mengantar ke Bab 12; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap simpul aktif sebagai simpul yang pasti menghasilkan solusi lebih baik; membandingkan batas atas dengan incumbent menggunakan arah pertaksamaan yang keliru; memangkas simpul tidak layak seolah-olah batasnya mengalahkan incumbent; atau menyatakan solusi optimal sebelum semua simpul yang masih berpotensi memperbaikinya ditangani.</p>
</details>

</details>

<details><summary><h2>Bab 12: Kesalahan umum pemrograman integer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis jebakan pembulatan, salah tanda prasyarat, serta pemangkasan simpul keliru.</p>

<details><summary><h3>A. Membulatkan tanpa memeriksa kendala</h3></summary>
<p><strong>Brief:</strong> Mendiagnosis kegagalan pembulatan langsung atas solusi relaksasi linear dengan memeriksa kelayakan hasil terhadap seluruh kendala.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat membedakan solusi relaksasi linear dari solusi integer layak, menguji hasil pembulatan pada setiap kendala, lalu mencari perbaikan yang mempertahankan keutuhan variabel.</p>
<h4>Poin bahasan</h4>
<ul><li>Solusi optimum relaksasi linear dapat bernilai pecahan meskipun variabel keputusan diwajibkan integer.</li><li>Pembulatan tiap variabel secara terpisah tidak menjamin semua kendala tetap terpenuhi.</li><li>Perbaikan dilakukan dengan menguji kandidat integer terhadap kendala dan nilai fungsi tujuan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Relaksasi linear adalah model yang diperoleh dengan mengabaikan syarat keutuhan variabel. Solusi relaksasi dinyatakan sebagai <em>x</em><sup>LP</sup>; hasil pembulatannya sebagai <em>x</em><sup>bulat</sup>. Solusi integer layak harus memenuhi setiap kendala model dan syarat <em>x</em><sub>j</sub> ∈ ℤ, selain batas variabel yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model <em>max c</em><sup>T</sup><em>x</em> dengan kendala <em>Ax</em> ≤ <em>b</em>, hitung dahulu <em>x</em><sup>LP</sup>, lalu bulatkan komponennya untuk memperoleh kandidat <em>x</em><sup>bulat</sup>. Uji <em>Ax</em><sup>bulat</sup> ≤ <em>b</em> serta batas variabel. Jika ada kendala yang dilanggar, tolak kandidat tersebut; cari kandidat integer lain yang memenuhi seluruh kendala, lalu bandingkan nilai objektifnya.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan 3<em>x</em> + 2<em>y</em> dengan kendala 2<em>x</em> + <em>y</em> ≤ 7, <em>x</em> + 2<em>y</em> ≤ 6, <em>x</em>, <em>y</em> ≥ 0, dan <em>x</em>, <em>y</em> integer. Relaksasi linear mencapai optimum pada (<em>x</em>, <em>y</em>) = (8/3, 5/3), dengan nilai objektif 34/3. Pembulatan ke bilangan terdekat menghasilkan (3, 2), tetapi 2(3) + 2 = 8 &gt; 7 dan 3 + 2(2) = 7 &gt; 6; kandidat itu tidak layak. Perbaikan (2, 2) memenuhi kendala: 2(2) + 2 = 6 ≤ 7 dan 2 + 2(2) = 6 ≤ 6, dengan nilai objektif 10.</li><li>Latihan: Untuk model maksimumkan <em>x</em> + 2<em>y</em> dengan kendala 2<em>x</em> + <em>y</em> ≤ 5, <em>x</em> + 2<em>y</em> ≤ 5, serta <em>x</em>, <em>y</em> ≥ 0 dan integer, uji apakah pembulatan (2, 2) layak. Berikan satu perbaikan integer layak. Kunci: (2, 2) melanggar kendala pertama karena 2(2) + 2 = 6 &gt; 5; (1, 2) layak karena 4 ≤ 5 dan 5 ≤ 5.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada diagnosis ketidaklayakan akibat pembulatan dan pemeriksaan kandidat integer sederhana. Metode pencarian optimum integer berskala besar, seperti branch-and-bound, tidak diuraikan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 11 dan mengantar ke Subbab 12.B; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pembulatan solusi relaksasi otomatis menghasilkan solusi integer layak; hanya memeriksa satu kendala; atau menyebut kandidat sebagai perbaikan tanpa menguji seluruh kendala dan batas variabel.</p>
</details>

<details><summary><h3>B. Salah tanda kendala biner</h3></summary>
<p><strong>Brief:</strong> Subbab ini membahas diagnosis kendala biner yang arah tandanya terbalik, cara menemukan kombinasi ilegal yang tetap lolos, dan perbaikan modelnya.</p>
<h4>Tujuan</h4>
<p>Mampu menguji arah implikasi dalam kendala biner, menunjukkan penugasan ilegal yang diterima oleh kendala keliru, lalu menuliskan kendala pengganti yang tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna arah pertaksamaan pada kendala biner.</li><li>Uji kombinasi nilai biner terhadap aturan logis yang dimaksud.</li><li>Perbaikan tanda dan verifikasi ulang kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel biner \(y_A,y_B\in\{0,1\}\) masing-masing menandai apakah A dan B dipilih. Jika pemilihan B mensyaratkan A dipilih, aturan logisnya adalah \(y_B=1\Rightarrow y_A=1\), yang dinyatakan dengan \(y_B\le y_A\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Diagnosis: tuliskan aturan implikasi, uji seluruh kombinasi biner yang relevan, lalu bandingkan hasilnya dengan kendala model. Jika kendala keliru \(y_A\le y_B\), kombinasi \((y_A,y_B)=(0,1)\) lolos karena \(0\le1\), padahal melanggar aturan. Perbaikannya ialah \(y_B\le y_A\); kombinasi tersebut kemudian gagal karena \(1\not\le0\). Untuk syarat \(y\le1\), tanda \(y\ge1\) juga keliru: nilai \(y=0\) ditolak, sedangkan \(y=1\) diterima; gunakan \(y\le1\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: B hanya boleh dipilih jika A dipilih. Kendala yang benar adalah \(y_B\le y_A\). Kendala terbalik \(y_A\le y_B\) menerima \((0,1)\), sehingga pilihan B tanpa A lolos secara keliru.</li><li>Latihan: C hanya boleh dipilih jika D dipilih. Model memakai \(y_D\le y_C\). Tunjukkan kombinasi ilegal yang lolos dan perbaiki kendala. Kunci: \((y_C,y_D)=(0,1)\) lolos karena \(1\le0\) adalah salah—koreksi: kombinasi itu tidak lolos; kombinasi ilegal yang lolos adalah \((1,0)\), sebab \(0\le1\). Kendala yang benar: \(y_C\le y_D\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kendala logis biner dan pemeriksaan arah pertaksamaan; formulasi kendala big-M, relaksasi kontinu, serta penguatan model tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.A dan mengantar ke Subbab 12.C; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(y_A\le y_B\) setara dengan \(y_B\le y_A\), atau memeriksa kendala tanpa menguji penugasan biner. Tetapkan dahulu variabel yang menjadi syarat dan variabel yang bergantung padanya, lalu uji kombinasi yang melanggar aturan.</p>
</details>

<details><summary><h3>C. Salah memilih simpul</h3></summary>
<p><strong>Brief:</strong> Mendiagnosis dua kekeliruan dalam branch-and-bound: memilih simpul yang tidak semestinya diproses dan memangkas simpul sebelum batasnya membuktikan bahwa simpul itu tidak dapat memperbaiki incumbent.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu membedakan kesalahan strategi pemilihan simpul dari pemangkasan yang tidak sah, lalu memeriksa keputusan tersebut menggunakan batas optimistis dan incumbent.</p>
<h4>Poin bahasan</h4>
<ul><li>Peran simpul aktif, simpul terpilih, batas optimistis, dan incumbent dalam branch-and-bound.</li><li>Uji sah pemangkasan untuk masalah maksimisasi dan minimisasi, termasuk pengaruh keutuhan nilai objektif.</li><li>Diagnosis dampak pemilihan simpul yang keliru terhadap efisiensi dan ketepatan penyelesaian.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Simpul aktif adalah submasalah yang belum diproses atau dipangkas. Incumbent \(z^*\) ialah nilai solusi integer terbaik yang telah ditemukan. Untuk maksimisasi, \(U(N)\) menyatakan batas atas optimistis simpul \(N\); untuk minimisasi, \(L(N)\) menyatakan batas bawah optimistisnya. Pemilihan simpul menentukan urutan eksplorasi, sedangkan pemangkasan menghapus simpul dari eksplorasi dan wajib didukung bukti batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk maksimisasi, pangkas \(N\) bila \(U(N)\le z^*\); untuk minimisasi, pangkas bila \(L(N)\ge z^*\). Jika nilai objektif solusi integer hanya dapat berupa bilangan bulat, batas atas \(40{,}5\) pada maksimisasi menjamin nilai integer paling tinggi \(40\); simpul boleh dipangkas saat incumbent \(40\), sepanjang batas itu sah. Namun, bila nilai objektif integer dapat pecahan, misalnya kelipatan \(0{,}5\), batas \(40{,}5\) masih memungkinkan solusi bernilai \(40{,}5\), sehingga pemangkasan terhadap incumbent \(40\) terlalu dini. Prosedur diagnosis: periksa arah optimisasi dan validitas batas, tentukan nilai objektif terbaik yang masih mungkin pada simpul, bandingkan dengan incumbent, lalu pastikan simpul yang dipilih masih aktif.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada masalah maksimisasi dengan nilai objektif integer, simpul memiliki batas atas \(40{,}5\) dan incumbent \(40\). Karena nilai objektif integer tertinggi yang tidak melampaui \(40{,}5\) adalah \(40\), pemangkasan sah. Jika nilai objektif dapat berupa kelipatan \(0{,}5\), simpul belum boleh dipangkas karena masih mungkin menghasilkan \(40{,}5\).</li><li>Latihan: Pada maksimisasi dengan nilai objektif integer, batas atas suatu simpul adalah \(37{,}8\) dan incumbent \(37\). Apakah simpul boleh dipangkas? Kunci: Ya. Nilai integer tertinggi yang tidak melampaui \(37{,}8\) adalah \(37\), sehingga simpul tidak dapat memperbaiki incumbent.</li></ul>
<h4>Batas Cakupan</h4>
<p>Bahasan dibatasi pada diagnosis pemilihan dan pemangkasan simpul dalam branch-and-bound. Pembuktian validitas relaksasi, teknik branching, serta perbandingan strategi pencarian seperti best-bound dan depth-first tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.B dan mengantar ke Subbab 12.D; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap setiap batas pecahan otomatis membenarkan pemangkasan; mengabaikan arah optimisasi atau jenis nilai objektif; menyamakan urutan pemilihan simpul yang kurang efisien dengan pemangkasan yang salah; serta memilih kembali simpul yang sudah dipangkas atau tidak lagi aktif.</p>
</details>

<details><summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Brief:</strong> Diagnosis and repair of two modeling errors in integer programming: omitting a fixed activation cost and choosing an upper bound \(M\) that excludes valid optimal solutions.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan kedua kesalahan tersebut, menelusuri dampaknya pada model, lalu memperbaiki fungsi tujuan atau batas variabel tanpa mengubah himpunan solusi yang sah.</p>
<h4>Poin bahasan</h4>
<ul><li>Biaya tetap harus dikaitkan dengan variabel biner yang menandai apakah aktivitas atau fasilitas diaktifkan.</li><li>Kendala penghubung \(x\le My\) membatasi \(x\) ketika \(y=0\), tetapi nilai \(M\) yang terlalu kecil dapat menyingkirkan solusi layak.</li><li>Perbaikan memerlukan pemeriksaan satuan, logika aktivasi, dan batas atas yang terbukti sah serta cukup longgar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(x\) menyatakan tingkat aktivitas, \(y\in\{0,1\}\) menandai aktivasi, \(c\) biaya variabel per unit, dan \(F\) biaya tetap. Model minimisasi yang tepat memuat \(cx+Fy\) pada fungsi tujuan serta kendala \(x\le My\). Jika \(y=0\), kendala memaksa \(x=0\); jika \(y=1\), \(x\) dapat positif hingga batas sahnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan fungsi tujuan \(\min cx+Fy\), dengan \(x\le My\), \(y\in\{0,1\}\), dan kendala lain sesuai masalah. Untuk diagnosis, bandingkan model dengan struktur biaya asli: jika aktivasi menimbulkan biaya, pastikan suku \(Fy\) tercantum. Selanjutnya, turunkan batas atas \(U\) dari kendala masalah atau data; tetapkan \(M\ge U\) untuk memastikan seluruh nilai \(x\) yang sah tetap tercakup. Jangan memilih \(M\) lebih kecil dari nilai \(x\) pada solusi optimal yang mungkin.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Minimalkan biaya untuk memenuhi \(x\ge3\), dengan \(x\) bilangan bulat tak negatif dan \(y\in\{0,1\}\). Biaya sebenarnya \(8x+20y\), serta \(x\le10y\). Model yang melupakan biaya tetap memakai \(8x\) saja dan memberi biaya \(24\) pada \(x=3\). Model lengkap memberi \(8(3)+20(1)=44\). Jika \(M=2\), kendala \(x\le2y\) bertentangan dengan \(x\ge3\), sehingga solusi sah terpotong; \(M=10\) mencakup \(x=3\).</li><li>Latihan: Minimalkan \(4x+15y\), dengan \(x\ge4\), \(x\) bilangan bulat tak negatif, \(y\in\{0,1\}\), dan \(x\le My\). Tunjukkan akibat pemilihan \(M=3\), lalu tentukan nilai \(M\) yang cukup dan biaya minimum. Kunci: \(M=3\) membuat model tidak layak; \(M=4\) cukup, dengan \(x=4\), \(y=1\), dan biaya \(4(4)+15=31\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas diagnosis biaya tetap yang terlewat dan batas \(M\) yang terlalu kecil pada model aktivasi biner. Pembahasan tidak mencakup teknik umum penentuan batas ketat, relaksasi Lagrange, atau algoritme penyelesaian IP.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.C dan mengantar ke Subbab 12.E; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap \(M\) sebagai konstanta bebas tanpa membuktikan batasnya, menghilangkan \(Fy\) karena biaya variabel sudah tercantum, atau memperbaiki ketidaklayakan dengan memperbesar \(M\) tanpa memeriksa batas fisik dan kendala lain. Setiap perubahan harus mempertahankan logika aktivasi serta seluruh solusi yang sah.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Daftar periksa audit akhir untuk mencatat dan memeriksa formulasi pemrograman integer sebelum model diserahkan ke produksi atau dijalankan oleh solver.</p>
<h4>Tujuan</h4>
<p>Menetapkan rekaman audit yang dapat ditelusuri untuk memeriksa empat sumber kesalahan formulasi: domain variabel, fungsi tujuan, kendala, serta hubungan logis dan batas variabel. Audit dilakukan terhadap model tertulis, bukan terhadap kinerja solver.</p>
<h4>Poin bahasan</h4>
<ul><li>Verifikasi nama, indeks, satuan, domain, dan batas setiap variabel keputusan.</li><li>Cocokkan arah optimasi, koefisien, serta satuan fungsi tujuan dengan spesifikasi masalah.</li><li>Periksa koefisien, tanda pertidaksamaan, ruas kanan, indeks, dan implikasi logis pada setiap kendala.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Daftar periksa audit adalah catatan terstruktur tentang unsur model, hasil pemeriksaan, dan tindakan koreksi. Untuk model dengan variabel keputusan \(x\), fungsi tujuan \(c^\mathsf{T}x\), serta kendala \(Ax\leq b\), \(A\) menyatakan matriks koefisien, \(b\) ruas kanan, dan \(c\) koefisien tujuan. Domain \(x\) menetapkan apakah variabel kontinu, integer, atau biner beserta batasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat versi spesifikasi dan model, lalu periksa berurutan: (1) domain dan batas setiap variabel sesuai definisi keputusan; (2) arah optimasi dan setiap koefisien tujuan sesuai satuan serta kriteria; (3) setiap kendala sesuai indeks, koefisien, tanda, dan ruas kanannya; (4) hubungan logis, termasuk implikasi dan batas pengikat, sesuai kondisi yang dimaksud. Tandai tiap butir “lulus”, “gagal”, atau “belum diverifikasi”; koreksi semua butir gagal dan ulangi pemeriksaan sebelum produksi atau pemanggilan solver. Simpan pemeriksa, tanggal, versi, temuan, dan koreksi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk memaksimalkan \(3x+2y\), dengan \(x,y\in\{0,1\}\) dan \(x+y\leq1\), catatan audit menyatakan: domain biner—lulus; arah maksimisasi dan koefisien tujuan—lulus setelah dicocokkan dengan spesifikasi; kendala paling banyak satu pilihan—lulus; indeks dan batas—lulus.</li><li>Latihan: Audit model dengan tujuan meminimalkan \(4x+5y\), kendala \(2x+3y\leq7\), serta domain \(x,y\in\mathbb{Z}_{\geq0}\). Sebutkan satu pemeriksaan domain dan satu pemeriksaan kendala. Kunci: Pastikan \(x,y\) integer nonnegatif; pastikan koefisien \(2,3\), tanda \(\leq\), dan ruas kanan \(7\) sesuai spesifikasi.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pencatatan dan pemeriksaan formulasi sebelum solver dijalankan. Pembahasan tidak mencakup pemilihan algoritme, diagnosis status solver, analisis sensitivitas, atau penafsiran kualitas solusi.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.D dan mengantar ke Bab 13; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap label “integer” sudah cukup tanpa memeriksa batas variabel; menyalin arah optimasi atau tanda kendala secara keliru; melewatkan indeks dan satuan; serta mencatat “lulus” tanpa bukti pencocokan dengan spesifikasi.</p>
</details>

</details>

<details><summary><h2>Bab 13: Latihan peubah bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan soal latihan terhitung dua, tiga, dan campuran peubah bilangan bulat.</p>

<details><summary><h3>A. Soal dua peubah</h3></summary>
<p><strong>Brief:</strong> Membahas soal dua peubah pada studi genset dan lampu menara (kode 13A, plafon 10 dan 19).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan soal dua peubah untuk genset dan lampu menara hingga optimum bulat (2, 3) bernilai 34.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (8; 6) bagi genset dan lampu menara.</li><li>Dua kendala sumber daya ditulis $3x+1y\le 10$ serta $2x+5y\le 19$.</li><li>Evaluasi celah integritas menghasilkan selisih $2{,}1538$ ($6{,}33\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{13A}, y_{13A} \in \mathbb{Z}_{\ge 0}$ mencatat unit genset dan lampu menara; vektor batas kanan $b_{13A}=(10,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=8x+6y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{13A}=34$; (4) Cek sisa (1; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13A): Model genset dan lampu menara memberi titik LP $(2{,}3846;\,2{,}8462)\Rightarrow 36{,}1538$ dan optimum bulat $(2,\,3)\Rightarrow 34$ (celah $2{,}1538$ / $6{,}33\%$).</li><li>Latihan (13A): Bandingkan titik optimum $(2,\,3)$ dengan kandidat layak $(1,\,3)$. Kunci: nilai kandidat 26 (lebih rendah 8); sisa optimum (1; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 13A berada pada soal dua peubah (latihan peubah bulat); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 12 dan mengantar ke Subbab 13.B; Sumber: Hillier & Lieberman (2021), Bab 12 (latihan peubah bulat).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}3846;\,2{,}8462)$ pada 13A sebagai solusi akhir tanpa uji kelayakan genset dan lampu menara.</p>
</details>

<details><summary><h3>B. Soal tiga peubah</h3></summary>
<p><strong>Brief:</strong> Membahas soal tiga peubah pada studi genset dan lampu menara (kode 13B, plafon 12 dan 22).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan soal tiga peubah untuk genset dan lampu menara hingga optimum bulat (3, 3) bernilai 57.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (9; 10) bagi genset dan lampu menara.</li><li>Dua kendala sumber daya ditulis $3x+1y\le 12$ serta $2x+5y\le 22$.</li><li>Evaluasi celah integritas menghasilkan selisih $1{,}6154$ ($2{,}83\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{13B}, y_{13B} \in \mathbb{Z}_{\ge 0}$ mencatat unit genset dan lampu menara; vektor batas kanan $b_{13B}=(12,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=9x+10y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{13B}=57$; (4) Cek sisa (0; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13B): Model genset dan lampu menara memberi titik LP $(2{,}9231;\,3{,}2308)\Rightarrow 58{,}6154$ dan optimum bulat $(3,\,3)\Rightarrow 57$ (celah $1{,}6154$ / $2{,}83\%$).</li><li>Latihan (13B): Bandingkan titik optimum $(3,\,3)$ dengan kandidat layak $(2,\,3)$. Kunci: nilai kandidat 48 (lebih rendah 9); sisa optimum (0; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 13B berada pada soal tiga peubah (latihan peubah bulat); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.A dan mengantar ke Subbab 13.C; Sumber: Hillier & Lieberman (2021), Bab 12 (latihan peubah bulat).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}9231;\,3{,}2308)$ pada 13B sebagai solusi akhir tanpa uji kelayakan genset dan lampu menara.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Membahas soal campuran pada studi genset dan lampu menara (kode 13C, plafon 14 dan 25).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan soal campuran untuk genset dan lampu menara hingga optimum bulat (4, 2) bernilai 56.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (10; 8) bagi genset dan lampu menara.</li><li>Dua kendala sumber daya ditulis $3x+1y\le 14$ serta $2x+5y\le 25$.</li><li>Evaluasi celah integritas menghasilkan selisih $7{,}5385$ ($13{,}46\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{13C}, y_{13C} \in \mathbb{Z}_{\ge 0}$ mencatat unit genset dan lampu menara; vektor batas kanan $b_{13C}=(14,25)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=10x+8y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{13C}=56$; (4) Cek sisa (0; 7).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13C): Model genset dan lampu menara memberi titik LP $(3{,}4615;\,3{,}6154)\Rightarrow 63{,}5385$ dan optimum bulat $(4,\,2)\Rightarrow 56$ (celah $7{,}5385$ / $13{,}46\%$).</li><li>Latihan (13C): Bandingkan titik optimum $(4,\,2)$ dengan kandidat layak $(3,\,2)$. Kunci: nilai kandidat 46 (lebih rendah 10); sisa optimum (0; 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 13C berada pada soal campuran (latihan peubah bulat); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.B dan mengantar ke Subbab 13.D; Sumber: Hillier & Lieberman (2021), Bab 12 (latihan peubah bulat).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}4615;\,3{,}6154)$ pada 13C sebagai solusi akhir tanpa uji kelayakan genset dan lampu menara.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Membahas pembahasan pada studi genset dan lampu menara (kode 13D, plafon 16 dan 28).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan pembahasan untuk genset dan lampu menara hingga optimum bulat (4, 4) bernilai 92.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (11; 12) bagi genset dan lampu menara.</li><li>Dua kendala sumber daya ditulis $3x+1y\le 16$ serta $2x+5y\le 28$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{13D}, y_{13D} \in \mathbb{Z}_{\ge 0}$ mencatat unit genset dan lampu menara; vektor batas kanan $b_{13D}=(16,28)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=11x+12y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{13D}=92$; (4) Cek sisa (0; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13D): Model genset dan lampu menara memberi titik LP $(4;\,4)\Rightarrow 92$ dan optimum bulat $(4,\,4)\Rightarrow 92$ (celah $0$ / $0\%$).</li><li>Latihan (13D): Bandingkan titik optimum $(4,\,4)$ dengan kandidat layak $(3,\,4)$. Kunci: nilai kandidat 81 (lebih rendah 11); sisa optimum (0; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 13D berada pada pembahasan (latihan peubah bulat); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.C dan mengantar ke Subbab 13.E; Sumber: Hillier & Lieberman (2021), Bab 12 (latihan peubah bulat).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(4,\,4)$ pada 13D menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>E. Kendala biner shift malam dan lembur bengkel</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih perumusan kendala biner melalui keputusan menyewa shift malam dan memberlakukan lembur di bengkel bubut. Model mencakup target produksi, anggaran, dan ketergantungan operasional antar-keputusan.</p>
<h4>Tujuan</h4>
<p>Merumuskan keputusan ya/tidak sebagai peubah biner, menerjemahkan kebutuhan kapasitas dan batas biaya menjadi pertidaksamaan, serta menyatakan ketergantungan logis antarkeputusan secara tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Peubah biner untuk pilihan menyewa shift malam dan memberlakukan lembur.</li><li>Kendala kapasitas tambahan dan anggaran dalam satuan yang konsisten.</li><li>Kendala implikasi yang melarang lembur tanpa penyewaan shift malam.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>s</em> bernilai 1 jika bengkel menyewa shift malam dan 0 jika tidak; <em>l</em> bernilai 1 jika lembur diberlakukan dan 0 jika tidak. Produksi reguler sebesar 40 komponen, sedangkan target produksi 60 komponen. Penyewaan shift malam menambah kapasitas 24 komponen dan lembur menambah 8 komponen. Biaya masing-masing keputusan adalah Rp900.000 dan Rp250.000, dengan anggaran maksimum Rp1.100.000.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kebutuhan kapasitas tambahan sebesar 60 − 40 = 20 komponen dinyatakan sebagai 24<em>s</em> + 8<em>l</em> ≥ 20. Dengan biaya dalam satuan Rp100.000, batas anggaran menjadi 9<em>s</em> + 2,5<em>l</em> ≤ 11. Karena lembur hanya dapat diberlakukan pada shift malam, gunakan <em>l</em> ≤ <em>s</em>, disertai <em>s</em>, <em>l</em> ∈ {0, 1}. Jika tujuannya meminimalkan biaya, fungsi objektifnya adalah meminimalkan 9<em>s</em> + 2,5<em>l</em>. Nilai <em>s</em> = 1 dan <em>l</em> = 0 memenuhi kendala: kapasitas tambahan 24 ≥ 20, biaya 9 ≤ 11, dan 0 ≤ 1.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh terhitung: menyewa shift malam tanpa lembur menghasilkan kapasitas total 40 + 24 = 64 komponen dengan biaya Rp900.000. Kedua nilai tersebut memenuhi target 60 komponen dan anggaran Rp1.100.000.</li><li>Latihan: kapasitas reguler bengkel lain 52 komponen dengan target 70 komponen. Shift malam menambah 22 komponen dengan biaya Rp800.000, sedangkan lembur menambah 10 komponen dengan biaya Rp300.000. Anggaran maksimum Rp1.000.000. Rumuskan kendala kapasitas, anggaran, dan ketergantungan jika lembur hanya boleh dilakukan saat shift malam disewa.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada kendala linear dengan peubah keputusan biner untuk dua pilihan operasional. Penjadwalan rinci, biaya tetap bertingkat, ketidakpastian produksi, dan pembuktian optimalitas tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.D dan mengantar ke Subbab 13.F; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (latihan peubah bulat).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi mencampur satuan rupiah dengan satuan Rp100.000 dalam satu pertidaksamaan, memakai tanda pertidaksamaan yang keliru untuk target minimum, dan menulis implikasi lembur mengharuskan shift malam sebagai <em>s</em> ≤ <em>l</em>. Bentuk yang benar untuk ketergantungan tersebut ialah <em>l</em> ≤ <em>s</em>.</p>
</details>

<details><summary><h3>F. Pemeriksaan petahana bulat pengadaan genset</h3></summary>
<p><strong>Brief:</strong> Audit dua cabang batas dalam pencarian solusi bulat sementara untuk pengadaan genset, dengan membandingkan batas relaksasi terhadap incumbent.</p>
<h4>Tujuan</h4>
<p>Menilai apakah incumbent memenuhi kendala pengadaan dan apakah batas pada cabang yang diperiksa cukup untuk menyingkirkan cabang atau membuktikan keoptimalan.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna batas atas relaksasi pada masalah maksimisasi.</li><li>Pemeriksaan kelayakan dan nilai objektif solusi bulat sementara.</li><li>Keputusan mempertahankan atau menutup cabang berdasarkan batasnya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>a</em> menyatakan jumlah genset model A berkapasitas 8 kW dengan harga 4 juta rupiah per unit, dan <em>b</em> jumlah genset model B berkapasitas 13 kW dengan harga 6 juta rupiah per unit. Model memaksimalkan kapasitas total, <em>8a + 13b</em>, dengan anggaran paling banyak 19 juta rupiah serta <em>a, b</em> bilangan bulat tak negatif. Incumbent adalah solusi bulat layak terbaik yang telah ditemukan; batas atas cabang berasal dari relaksasi yang mengizinkan nilai pecahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk incumbent <em>(a,b) = (0,3)</em>, biaya adalah <em>4(0) + 6(3) = 18</em> juta rupiah dan kapasitasnya <em>8(0) + 13(3) = 39</em> kW. Relaksasi awal memilih <em>a = 0, b = 19/6</em>, dengan batas atas <em>13(19/6) = 247/6 = 41 1/6</em> kW. Percabangan pada <em>b</em> menghasilkan cabang <em>b ≤ 3</em> dan <em>b ≥ 4</em>. Pada cabang pertama, relaksasi terbaik adalah <em>b = 3, a = 1/4</em>: biayanya <em>6(3) + 4(1/4) = 19</em> juta rupiah dan batas atasnya <em>13(3) + 8(1/4) = 41</em> kW. Karena 41 melebihi incumbent 39, cabang ini belum dapat ditutup berdasarkan batas tersebut. Cabang kedua tidak layak karena <em>b ≥ 4</em> memerlukan biaya minimal <em>6(4) = 24</em> juta rupiah, melampaui anggaran.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Verifikasi bahwa incumbent <em>(0,3)</em> memenuhi kendala anggaran dan bahwa kapasitasnya 39 kW.</li><li>Periksa cabang <em>b ≤ 3</em>: tentukan apakah batas atas 41 kW cukup untuk membuktikan incumbent optimal, lalu jelaskan status cabang tersebut.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada audit incumbent dan dua cabang yang terbentuk dari percabangan pada <em>b</em>. Tidak dibahas strategi pemilihan peubah cabang, pemotongan, atau pembuktian optimalitas melalui penelusuran cabang lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.E dan mengantar ke Bab 14; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (latihan peubah bulat).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap batas relaksasi 41 kW sebagai solusi bulat atau sebagai bukti bahwa incumbent 39 kW optimal. Batas itu hanya menunjukkan bahwa cabang <em>b ≤ 3</em> belum tertutup; nilai relaksasinya masih pecahan dan lebih besar daripada incumbent. Cabang <em>b ≥ 4</em> dapat ditutup karena kendala anggaran membuatnya tidak layak.</p>
</details>

</details>

<details><summary><h2>Bab 14: Latihan peubah biner</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perumusan pilihan eksklusif, prasyarat, dan anggaran pada peubah 0-1.</p>

<details><summary><h3>A. Soal dua pilihan</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pemodelan dan penyelesaian soal dua pilihan dengan peubah biner, fungsi tujuan, serta batas anggaran atau kapasitas.</p>
<h4>Tujuan</h4>
<p>Menetapkan peubah biner untuk dua keputusan, merumuskan kendala sumber daya, dan menentukan solusi optimal beserta nilai fungsi tujuannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Makna peubah keputusan biner untuk pilihan diambil atau tidak diambil.</li><li>Pemodelan fungsi tujuan dan kendala anggaran atau kapasitas.</li><li>Pemeriksaan kelayakan dan penentuan solusi optimal melalui enumerasi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan \(y_1,y_2\in\{0,1\}\), dengan \(y_i=1\) jika pilihan \(i\) diambil dan \(y_i=0\) jika tidak. Jika pilihan \(i\) memakai sumber daya sebanyak \(a_i\), memberi nilai \(v_i\), dan kapasitas tersedia sebesar \(B\), model maksimumnya ialah \(\max v_1y_1+v_2y_2\), dengan kendala \(a_1y_1+a_2y_2\le B\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi empat pasangan \((y_1,y_2)\in\{(0,0),(1,0),(0,1),(1,1)\}\). Untuk tiap pasangan, hitung pemakaian sumber daya dan nilai tujuan. Tolak pasangan yang melanggar kendala; di antara pasangan layak, pilih nilai tujuan terbesar untuk masalah maksimum atau terkecil untuk masalah minimum.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimalkan \(4y_1+7y_2\) dengan kendala \(3y_1+5y_2\le7\) dan \(y_1,y_2\in\{0,1\}\). Pasangan \((0,0),(1,0),(0,1)\) layak, sedangkan \((1,1)\) memakai \(8>7\). Nilai tujuan pasangan layak berturut-turut \(0,4,7\); jadi solusi optimalnya \((y_1,y_2)=(0,1)\), dengan nilai \(7\).</li><li>Latihan: Maksimalkan \(3y_1+5y_2\) dengan kendala \(2y_1+4y_2\le6\) dan \(y_1,y_2\in\{0,1\}\). Kunci: Keempat pasangan layak; nilai tujuannya untuk \((0,0),(1,0),(0,1),(1,1)\) berturut-turut \(0,3,5,8\). Solusi optimal \((1,1)\), dengan nilai \(8\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada dua peubah biner, satu kendala anggaran atau kapasitas, dan evaluasi enumeratif; tidak mencakup banyak pilihan, banyak kendala, atau algoritme optimasi umum.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 13 dan mengantar ke Subbab 14.B; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan nilai peubah selain 0 atau 1, membalik tanda kendala kapasitas, menganggap pasangan tak layak sebagai kandidat solusi, atau memilih nilai tujuan tanpa membandingkan seluruh pasangan layak.</p>
</details>

<details><summary><h3>B. Soal empat pilihan</h3></summary>
<p><strong>Brief:</strong> Latihan ransel biner 0–1 dengan empat pilihan, kapasitas terbatas, dan kunci optimasi eksak.</p>
<h4>Tujuan</h4>
<p>Merumuskan dan menyelesaikan soal pemilihan empat objek ketika setiap objek hanya dapat diambil atau ditolak dan total bobot tidak boleh melampaui kapasitas.</p>
<h4>Poin bahasan</h4>
<ul><li>Peubah keputusan biner untuk tiap objek.</li><li>Fungsi tujuan yang memaksimalkan nilai total dengan kendala kapasitas.</li><li>Pemeriksaan kombinasi layak untuk memastikan solusi optimal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk empat objek, tetapkan bobot \(w_i\), nilai \(v_i\), kapasitas \(B\), dan peubah \(x_i\in\{0,1\}\), untuk \(i=1,2,3,4\). Nilai \(x_i=1\) berarti objek ke-\(i\) dipilih; \(x_i=0\) berarti tidak dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Maksimalkan \(\sum_{i=1}^{4}v_i x_i\) dengan kendala \(\sum_{i=1}^{4}w_i x_i\le B\) dan \(x_i\in\{0,1\}\). Uji kombinasi pilihan yang memenuhi kapasitas, hitung nilai masing-masing, lalu pilih nilai terbesar.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika empat objek berbobot \(1,2,3,4\) memiliki nilai \(2,3,5,6\) dan kapasitas \(5\), modelnya memaksimalkan \(2x_1+3x_2+5x_3+6x_4\), dengan \(x_1+2x_2+3x_3+4x_4\le5\) dan \(x_i\in\{0,1\}\).</li><li>Latihan: Empat objek memiliki bobot berturut-turut \(2,3,4,5\) dan nilai \(3,4,5,7\). Kapasitas ransel adalah \(7\). Tentukan pilihan dengan nilai total maksimum. Kunci: Pilih objek 1 dan 4; bobot total \(2+5=7\), nilai total \(3+7=10\). Kombinasi layak lainnya dengan lebih dari satu objek ialah \(\{1,2\}\) (bobot 5, nilai 7), \(\{1,3\}\) (bobot 6, nilai 8), dan \(\{2,3\}\) (bobot 7, nilai 9); objek tunggal bernilai paling tinggi 7. Jadi nilai maksimum 10.</li></ul>
<h4>Batas Cakupan</h4>
<p>Bahasan dibatasi pada satu kendala kapasitas, empat objek, dan keputusan biner tanpa pengambilan parsial. Tidak dibahas algoritme umum untuk instans berukuran besar.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.A dan mengantar ke Subbab 14.C; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Mengizinkan \(x_i\) bernilai pecahan, melampaui kapasitas, atau membandingkan kombinasi hanya berdasarkan nilai tanpa memeriksa bobot total.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Subbab ini memadukan kendala saling meniadakan, prasyarat, dan anggaran dalam model optimasi peubah biner, lalu menguji kelayakan serta nilai solusi secara eksak.</p>
<h4>Tujuan</h4>
<p>Merumuskan model peubah biner dengan beberapa jenis kendala sekaligus, memeriksa kelayakan kombinasi keputusan, dan menentukan solusi optimal beserta nilai objektifnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Kendala saling meniadakan membatasi agar paling banyak satu dari dua keputusan dipilih.</li><li>Kendala prasyarat mewajibkan suatu keputusan dipilih hanya jika keputusan lain juga dipilih.</li><li>Kendala anggaran membatasi total biaya keputusan terpilih; semua kendala harus dipenuhi serentak.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk keputusan ke-i, gunakan peubah biner \(x_i\in\{0,1\}\), dengan \(x_i=1\) jika keputusan dipilih dan \(x_i=0\) jika tidak. Kendala saling meniadakan untuk keputusan i dan j ditulis \(x_i+x_j\leq 1\). Jika keputusan i mensyaratkan keputusan j, tulis \(x_i\leq x_j\). Dengan biaya \(c_i\) dan anggaran \(B\), kendala anggaran berbentuk \(\sum_i c_i x_i\leq B\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan fungsi tujuan sebagai \(\max \sum_i v_i x_i\), dengan \(v_i\) nilai keputusan i. Tetapkan domain biner, lalu tulis kendala saling meniadakan, prasyarat, dan anggaran. Untuk soal berukuran kecil, enumerasikan vektor biner, gugurkan setiap vektor yang melanggar sekurang-kurangnya satu kendala, hitung nilai fungsi tujuan bagi vektor yang tersisa, kemudian pilih nilai terbesar.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika keputusan 1 dan 2 saling meniadakan, sedangkan keputusan 3 mensyaratkan keputusan 2, kendalanya ialah \(x_1+x_2\leq1\) dan \(x_3\leq x_2\). Kombinasi \((1,0,0)\) memenuhi kedua kendala; \((0,0,1)\) melanggar prasyarat.</li><li>Latihan: Tiga keputusan memiliki nilai \(v=(7,4,3)\) dan biaya \(c=(4,3,2)\), dengan anggaran \(B=5\). Keputusan 1 dan 2 saling meniadakan; keputusan 3 mensyaratkan keputusan 2. Formulasikan model dan tentukan semua solusi optimal. Kunci: Modelnya \(\max 7x_1+4x_2+3x_3\), dengan \(x_1+x_2\leq1\), \(x_3\leq x_2\), \(4x_1+3x_2+2x_3\leq5\), dan \(x_i\in\{0,1\}\). Vektor layak \((x_1,x_2,x_3)\) beserta biaya dan nilainya: \((0,0,0)\): \(0,0\); \((1,0,0)\): \(4,7\); \((0,1,0)\): \(3,4\); \((0,1,1)\): \(5,7\). Vektor lain tidak layak karena melanggar sekurang-kurangnya satu kendala. Nilai optimum \(7\), dicapai oleh \((1,0,0)\) dan \((0,1,1)\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada model berukuran kecil dengan peubah biner, kendala saling meniadakan berpasangan, prasyarat tunggal, dan satu kendala anggaran. Metode enumerasi digunakan untuk pemeriksaan dan penyelesaian latihan; algoritme optimasi skala besar tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.B dan mengantar ke Subbab 14.D; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Mengubah arah prasyarat menjadi \(x_j\leq x_i\), memakai \(x_i+x_j=1\) padahal cukup membatasi paling banyak satu pilihan, atau memeriksa anggaran tanpa menguji kendala lain. Kesalahan lain ialah menyatakan satu solusi optimal ketika beberapa vektor memiliki nilai objektif maksimum yang sama.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa jawaban latihan peubah biner 14A–14C melalui uji domain, kelayakan, nilai tujuan, dan optimalitas, disertai rubrik penilaian yang konsisten.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu memvalidasi solusi, menunjukkan langkah pemeriksaan yang dapat ditelusuri, dan menerapkan rubrik untuk menilai ketepatan model serta hasil latihan.</p>
<h4>Poin bahasan</h4>
<ul><li>Uji domain setiap peubah dan substitusi solusi ke seluruh kendala.</li><li>Hitung ulang nilai fungsi tujuan, lalu bandingkan dengan solusi layak lain atau batas yang tersedia untuk menguji optimalitas.</li><li>Terapkan rubrik: formulasi dan domain (30%), kelayakan (30%), perhitungan nilai tujuan (20%), serta bukti optimalitas dan penyajian (20%).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah biner memenuhi \(x_i\in\{0,1\}\). Solusi layak memenuhi domain dan semua kendala; solusi optimal ialah solusi layak dengan nilai fungsi tujuan terbaik menurut arah optimasi. Untuk maksimisasi, nilai tujuan solusi optimal tidak lebih kecil daripada nilai solusi layak lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap jawaban 14A–14C, periksa berurutan: (1) pastikan setiap \(x_i\in\{0,1\}\); (2) substitusikan nilai peubah ke semua kendala; (3) hitung ulang \(z=c^\mathsf{T}x\); (4) uji optimalitas dengan enumerasi kasus yang relevan atau argumen batas; (5) cocokkan tiap tahap dengan rubrik. Kesalahan domain atau kendala menggugurkan klaim kelayakan, sedangkan kesalahan nilai tujuan atau bukti optimalitas dinilai pada komponen terkait.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Maksimumkan \(z=3x_1+2x_2\), dengan \(x_1+x_2=1\) dan \(x_1,x_2\in\{0,1\}\). Pasangan yang memenuhi kendala ialah \((1,0)\) dan \((0,1)\), dengan nilai tujuan masing-masing 3 dan 2. Jadi, \((1,0)\) optimal.</li><li>Latihan: Maksimumkan \(z=4x+3y\), dengan \(x+y\leq1\) dan \(x,y\in\{0,1\}\). Kunci: Solusi optimal \((x,y)=(1,0)\), dengan \(z=4\); solusi layak lain memberi \(z=0\) atau \(z=3\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada verifikasi dan penilaian jawaban latihan 14A–14C. Subbab ini tidak memperkenalkan teknik pemodelan atau algoritme optimasi baru; penilaian mengikuti data, kendala, dan tujuan yang tercantum pada latihan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.C dan mengantar ke Subbab 14.E; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Menerima nilai peubah di luar \(\{0,1\}\), memeriksa sebagian kendala saja, salah menghitung fungsi tujuan, atau menyatakan suatu solusi optimal tanpa membandingkannya dengan alternatif layak maupun memberikan argumen batas.</p>
</details>

<details><summary><h3>E. Batas bawah pada latihan penugasan biner</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa kelayakan cabang dan batas bawah pada masalah penugasan biner melalui pembatasan satu keputusan dan perbandingan biaya.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah suatu cabang memiliki solusi penugasan yang memenuhi seluruh kendala, menghitung batas bawah biayanya, lalu membandingkan batas tersebut dengan solusi terbaik yang telah diketahui.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi penugasan pekerja ke tugas dengan peubah biner.</li><li>Pemeriksaan kelayakan setelah satu keputusan penugasan dikunci.</li><li>Penghitungan batas bawah dan pemangkasan cabang berdasarkan incumbent.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan pekerja A, B, dan C harus ditugaskan masing-masing ke tepat satu dari tugas 1, 2, dan 3, dengan setiap tugas menerima tepat satu pekerja. Peubah \(a_{ij}\in\{0,1\}\) bernilai 1 jika pekerja \(i\) menerima tugas \(j\), dan 0 jika tidak. Biaya penugasan \(c_{ij}\) dinyatakan dalam satuan biaya; incumbent adalah biaya solusi layak terbaik yang telah ditemukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Model meminimumkan \(\sum_i\sum_j c_{ij}a_{ij}\), dengan kendala \(\sum_j a_{ij}=1\) untuk setiap pekerja dan \(\sum_i a_{ij}=1\) untuk setiap tugas. Setelah cabang mengunci penugasan tertentu, hitung batas bawah dengan menjumlahkan biaya minimum yang masih tersedia bagi setiap pekerja, tanpa menganggap batas ini selalu menghasilkan penugasan layak. Jika batas bawah cabang melebihi incumbent, cabang tidak dapat memperbaiki solusi terbaik dan boleh dipangkas.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Biaya penugasan dalam urutan tugas 1, 2, 3 adalah A: \((4,1,5)\), B: \((2,6,3)\), dan C: \((7,4,2)\). Cabang yang mengunci \(a_{A1}=1\) menyisakan tugas 2 dan 3 untuk B dan C. Penugasan B ke tugas 3 dan C ke tugas 2 layak, dengan biaya \(4+3+4=11\); alternatif B ke tugas 2 dan C ke tugas 3 berbiaya \(4+6+2=12\). Batas bawah dari minimum biaya per pekerja pada cabang ini adalah \(4+3+2=9\), sehingga batas tersebut tidak melebihi biaya layak 11. Di luar cabang itu, penugasan A ke tugas 2, B ke tugas 1, dan C ke tugas 3 memiliki biaya \(1+2+2=5\), sehingga incumbent 5 memang lebih kecil daripada batas bawah 9; cabang \(a_{A1}=1\) dapat dipangkas.</li><li>Latihan: untuk biaya yang sama, kunci \(a_{B2}=1\). Tentukan apakah cabang layak, cari penugasan berbiaya minimum di dalam cabang, hitung batas bawah dengan minimum biaya yang tersisa per pekerja, lalu bandingkan hasilnya dengan incumbent 5.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penugasan satu-ke-satu berukuran kecil dan batas bawah berbasis minimum biaya per pekerja. Tidak dibahas relaksasi program linear, penguatan batas dengan algoritme pencocokan, atau strategi pemilihan cabang.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.D dan mengantar ke Bab 15; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap batas bawah sebagai biaya solusi yang pasti layak, padahal pekerja berbeda dapat memilih tugas minimum yang sama. Kesalahan lain ialah memangkas cabang saat batas bawah sama dengan incumbent pada kasus yang masih mungkin memiliki solusi optimal lain, atau membandingkan batas bawah dengan solusi yang belum memenuhi seluruh kendala penugasan.</p>
</details>

</details>

<details><summary><h2>Bab 15: Soal cerita pembelian armada</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan pengadaan bus kecil dan bus besar dengan anggaran dan lahan garasi terbatas.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Mengekstrak tabel spesifikasi harga beli, kapasitas angkut penumpang, dan tapak garasi sebelum menyusun persamaan armada.</p>
<h4>Tujuan</h4>
<p>Pembaca sanggup memetakan data mentah pengadaan armada ke satuan yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul><li>Catat kapasitas kursi per unit: bus kecil 30, bus besar 50 penumpang.</li><li>Verifikasi anggaran per unit: bus kecil 2 miliar, bus besar 4 miliar (plafon total 15 miliar).</li><li>Ukur kebutuhan ruang parkir: bus kecil 3 petak, bus besar 2 petak (tersedia 14 petak).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Data mentah armada memakai satuan kursi, miliar rupiah, dan petak garasi untuk dua tipe bus ($x$ kecil, $y$ besar).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah ekstraksi: (1) Pilah parameter tujuan vs sumber daya; (2) Seragamkan satuan uang dan luas; (3) Pastikan seluruh konstanta nonnegatif.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15A): Tabel input ringkas — Tipe Kecil: (30 kursi; 2 miliar; 3 petak); Tipe Besar: (50 kursi; 4 miliar; 2 petak).</li><li>Latihan (15A): Berapa total kursi jika membeli 2 bus kecil dan 1 bus besar? Kunci: $2(30)+1(50)=110$ kursi.</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 15A berada pada membaca data (soal cerita pembelian armada); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 14 dan mengantar ke Subbab 15.B; Sumber: Taha (2017), Bab 9 (aplikasi pengadaan armada).</p>
<h4>Kesalahan umum</h4>
<p>Mencampur satuan ratusan juta dan miliar dalam satu pertaksamaan anggaran.</p>
</details>

<details><summary><h3>B. Menyusun model</h3></summary>
<p><strong>Brief:</strong> Membahas menyusun model pada studi armada bus kota (kode 15B, plafon 17 dan 17).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyusun model untuk armada bus kota hingga optimum bulat (4, 2) bernilai 232.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (31; 54) bagi armada bus kota.</li><li>Dua kendala sumber daya ditulis $2x+4y\le 17$ serta $3x+2y\le 17$.</li><li>Evaluasi celah integritas menghasilkan selisih $14{,}5$ ($6{,}25\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{15B}, y_{15B} \in \mathbb{Z}_{\ge 0}$ mencatat unit armada bus kota; vektor batas kanan $b_{15B}=(17,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=31x+54y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{15B}=232$; (4) Cek sisa (1; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15B): Model armada bus kota memberi titik LP $(4{,}25;\,2{,}125)\Rightarrow 246{,}5$ dan optimum bulat $(4,\,2)\Rightarrow 232$ (celah $14{,}5$ / $6{,}25\%$).</li><li>Latihan (15B): Bandingkan titik optimum $(4,\,2)$ dengan kandidat layak $(3,\,2)$. Kunci: nilai kandidat 201 (lebih rendah 31); sisa optimum (1; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 15B berada pada menyusun model (soal cerita pembelian armada); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.A dan mengantar ke Subbab 15.C; Sumber: Taha (2017), Bab 9 (aplikasi pengadaan armada).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}25;\,2{,}125)$ pada 15B sebagai solusi akhir tanpa uji kelayakan armada bus kota.</p>
</details>

<details><summary><h3>C. Menyelesaikan</h3></summary>
<p><strong>Brief:</strong> Membahas menyelesaikan pada studi armada bus kota (kode 15C, plafon 15 dan 14).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyelesaikan untuk armada bus kota hingga optimum bulat (3, 2) bernilai 190.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (30; 50) bagi armada bus kota.</li><li>Dua kendala sumber daya ditulis $2x+4y\le 15$ serta $3x+2y\le 14$.</li><li>Evaluasi celah integritas menghasilkan selisih $13{,}75$ ($7{,}24\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{15C}, y_{15C} \in \mathbb{Z}_{\ge 0}$ mencatat unit armada bus kota; vektor batas kanan $b_{15C}=(15,14)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=30x+50y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{15C}=190$; (4) Cek sisa (1; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15C): Model armada bus kota memberi titik LP $(3{,}25;\,2{,}125)\Rightarrow 203{,}75$ dan optimum bulat $(3,\,2)\Rightarrow 190$ (celah $13{,}75$ / $7{,}24\%$).</li><li>Latihan (15C): Bandingkan titik optimum $(3,\,2)$ dengan kandidat layak $(2,\,2)$. Kunci: nilai kandidat 160 (lebih rendah 30); sisa optimum (1; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 15C berada pada menyelesaikan (soal cerita pembelian armada); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.B dan mengantar ke Subbab 15.D; Sumber: Taha (2017), Bab 9 (aplikasi pengadaan armada).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}25;\,2{,}125)$ pada 15C sebagai solusi akhir tanpa uji kelayakan armada bus kota.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi armada bus kota (kode 15D, plafon 21 dan 23).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk armada bus kota hingga optimum bulat (6, 2) bernilai 310.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (33; 56) bagi armada bus kota.</li><li>Dua kendala sumber daya ditulis $2x+4y\le 21$ serta $3x+2y\le 23$.</li><li>Evaluasi celah integritas menghasilkan selisih $15{,}25$ ($4{,}92\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{15D}, y_{15D} \in \mathbb{Z}_{\ge 0}$ mencatat unit armada bus kota; vektor batas kanan $b_{15D}=(21,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=33x+56y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{15D}=310$; (4) Cek sisa (1; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15D): Model armada bus kota memberi titik LP $(6{,}25;\,2{,}125)\Rightarrow 325{,}25$ dan optimum bulat $(6,\,2)\Rightarrow 310$ (celah $15{,}25$ / $4{,}92\%$).</li><li>Latihan (15D): Bandingkan titik optimum $(6,\,2)$ dengan kandidat layak $(5,\,2)$. Kunci: nilai kandidat 277 (lebih rendah 33); sisa optimum (1; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 15D berada pada menyimpulkan (soal cerita pembelian armada); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.C dan mengantar ke Subbab 15.E; Sumber: Taha (2017), Bab 9 (aplikasi pengadaan armada).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(6{,}25;\,2{,}125)$ pada 15D sebagai solusi akhir tanpa uji kelayakan armada bus kota.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Membahas mencatat hasil pada studi armada bus kota (kode 15E, plafon 23 dan 26).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan mencatat hasil untuk armada bus kota hingga optimum bulat (7, 2) bernilai 346.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (34; 54) bagi armada bus kota.</li><li>Dua kendala sumber daya ditulis $2x+4y\le 23$ serta $3x+2y\le 26$.</li><li>Evaluasi celah integritas menghasilkan selisih $15{,}25$ ($4{,}41\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{15E}, y_{15E} \in \mathbb{Z}_{\ge 0}$ mencatat unit armada bus kota; vektor batas kanan $b_{15E}=(23,26)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=34x+54y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{15E}=346$; (4) Cek sisa (1; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15E): Model armada bus kota memberi titik LP $(7{,}25;\,2{,}125)\Rightarrow 361{,}25$ dan optimum bulat $(7,\,2)\Rightarrow 346$ (celah $15{,}25$ / $4{,}41\%$).</li><li>Latihan (15E): Bandingkan titik optimum $(7,\,2)$ dengan kandidat layak $(6,\,2)$. Kunci: nilai kandidat 312 (lebih rendah 34); sisa optimum (1; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 15E berada pada mencatat hasil (soal cerita pembelian armada); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.D dan mengantar ke Bab 16; Sumber: Taha (2017), Bab 9 (aplikasi pengadaan armada).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(7{,}25;\,2{,}125)$ pada 15E sebagai solusi akhir tanpa uji kelayakan armada bus kota.</p>
</details>

</details>

<details><summary><h2>Bab 16: Menaksir biaya pembulatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengukur celah integritas absolut dan relatif antara solusi LP dan IP.</p>

<details><summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Brief:</strong> Membahas contoh pembanding pada studi truk boks dan pikap (kode 16A, plafon 13 dan 11).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh pembanding untuk truk boks dan pikap hingga optimum bulat (3, 2) bernilai 190.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (40; 35) bagi truk boks dan pikap.</li><li>Dua kendala sumber daya ditulis $3x+2y\le 13$ serta $1x+3y\le 11$.</li><li>Evaluasi celah integritas menghasilkan selisih $7{,}1429$ ($3{,}76\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{16A}, y_{16A} \in \mathbb{Z}_{\ge 0}$ mencatat unit truk boks dan pikap; vektor batas kanan $b_{16A}=(13,11)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=40x+35y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{16A}=190$; (4) Cek sisa (0; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (16A): Model truk boks dan pikap memberi titik LP $(2{,}4286;\,2{,}8571)\Rightarrow 197{,}1429$ dan optimum bulat $(3,\,2)\Rightarrow 190$ (celah $7{,}1429$ / $3{,}76\%$).</li><li>Latihan (16A): Bandingkan titik optimum $(3,\,2)$ dengan kandidat layak $(2,\,2)$. Kunci: nilai kandidat 150 (lebih rendah 40); sisa optimum (0; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 16A berada pada contoh pembanding (menaksir biaya pembulatan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 15 dan mengantar ke Subbab 16.B; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (celah integritas).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}4286;\,2{,}8571)$ pada 16A sebagai solusi akhir tanpa uji kelayakan truk boks dan pikap.</p>
</details>

<details><summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Brief:</strong> Menilai kewajaran hasil pembulatan pada model pengangkutan truk boks dan pikap berkode 16B, dengan batas sumber daya 15 dan 14.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan nilai relaksasi linear dengan solusi bulat yang layak, lalu mengukur selisihnya untuk memperoleh optimum bulat \((3,3)\) dengan nilai objektif 240.</p>
<h4>Poin bahasan</h4>
<ul><li>Nilai kontribusi per unit truk boks dan pikap berturut-turut adalah 41 dan 39.</li><li>Ketersediaan sumber daya membatasi produksi melalui \(3x+2y\le 15\) dan \(x+3y\le 14\).</li><li>Selisih nilai relaksasi dan optimum bulat adalah 10, setara dengan sekitar \(4{,}17\%\) dari nilai optimum bulat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel \(x_{16B},y_{16B}\in\mathbb{Z}_{\ge 0}\) menyatakan jumlah truk boks dan pikap. Vektor kapasitas sumber daya ditulis \(b_{16B}=(15,14)\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Formulasikan \(\max Z=41x+39y\) dengan kedua kendala sumber daya, lalu cari optimum relaksasi linear. Setelah itu, batasi variabel pada bilangan bulat tak negatif dan tentukan solusi layak terbaik. Periksa sisa kapasitas pada solusi tersebut. Untuk model ini, titik relaksasi ialah \((2{,}4286;\,3{,}8571)\) dengan \(Z=250\), sedangkan optimum bulatnya \(Z^*_{16B}=240\) pada \((3,3)\). Selisih nilainya 10 atau \(4{,}17\%\); sisa sumber daya pada optimum bulat adalah \((0,2)\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh 16B: Relaksasi linear menghasilkan \((2{,}4286;\,3{,}8571)\) dengan nilai 250. Setelah syarat keutuhan diterapkan, solusi terbaik adalah \((3,3)\) dengan nilai 240; celahnya 10 atau \(4{,}17\%\).</li><li>Latihan 16B: Bandingkan optimum \((3,3)\) dengan kandidat layak \((2,3)\). Kunci: nilai kandidat adalah 199, yakni 41 lebih rendah; sisa kapasitas pada optimum ialah \((0,2)\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab 16.B membatasi pembahasan pada penaksiran dampak pembulatan dalam model 16B. Pemodelan nonlinier dibahas di Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.A dan mengantar ke Subbab 16.C; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (celah integritas).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik pecahan \((2{,}4286;\,3{,}8571)\) sebagai keputusan akhir, padahal jumlah kendaraan harus bulat dan titik tersebut bukan solusi layak bagi model truk boks dan pikap.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab 16.C menafsirkan hasil model truk boks dan pikap dengan membandingkan optimum relaksasi linear terhadap optimum bilangan bulat.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan solusi bulat terbaik untuk truk boks dan pikap, memperoleh nilai objektif 274 pada titik (3, 4), serta menilai selisihnya dari hasil relaksasi linear.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontribusi tiap unit truk boks dan pikap terhadap fungsi objektif masing-masing 42 dan 37.</li><li>Ketersediaan sumber daya membatasi pilihan melalui kendala 3x + 2y ≤ 17 dan x + 3y ≤ 17.</li><li>Celah antara nilai relaksasi dan optimum bulat adalah 7,7143, setara 2,82% jika dihitung relatif terhadap nilai optimum bulat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah bilangan bulat tak negatif x<sub>16C</sub> dan y<sub>16C</sub> menyatakan jumlah truk boks dan pikap. Batas sumber daya ditulis sebagai vektor b<sub>16C</sub> = (17, 17).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Maksimalkan Z = 42x + 37y dengan kendala 3x + 2y ≤ 17, x + 3y ≤ 17, serta x, y ∈ ℤ<sub>≥0</sub>. Pertama, cari optimum relaksasi linear; titiknya (17/7, 34/7) ≈ (2,4286; 4,8571), dengan Z = 1972/7 ≈ 281,7143. Selanjutnya, periksa titik-titik layak yang koordinatnya bulat. Optimum diperoleh pada (3, 4), sehingga Z*<sub>16C</sub> = 274. Sisa kapasitas kedua sumber daya pada titik tersebut adalah (0, 2). Celah integritasnya 281,7143 − 274 = 7,7143, atau sekitar 2,82% dari 274.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (16C): Relaksasi linear menghasilkan nilai 281,7143 pada (2,4286; 4,8571), tetapi titik itu tidak memenuhi syarat keutuhan. Pemeriksaan solusi bulat memberikan optimum (3, 4) dengan nilai 274; celahnya 7,7143 atau 2,82% terhadap nilai optimum bulat.</li><li>Latihan (16C): Bandingkan optimum (3, 4) dengan kandidat layak (2, 4). Kunci: kandidat bernilai 42(2) + 37(4) = 232, lebih rendah 42 daripada optimum. Sisa kapasitas pada optimum adalah (0, 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan 16.C terbatas pada penafsiran celah akibat syarat bilangan bulat dalam model ini. Model nonlinier dibahas dalam Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.B dan mengantar ke Subbab 16.D; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (celah integritas).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik relaksasi (2,4286; 4,8571) sebagai solusi akhir. Koordinat pecahan tersebut tidak memenuhi syarat keutuhan, sehingga solusi harus dicari di antara titik layak dengan koordinat bulat.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab 16.D, “Mencatat hasil”, merangkum hasil optimasi jumlah truk boks dan pikap serta biaya akibat pembatasan jumlah unit ke bilangan bulat.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan optimum relaksasi linear dengan solusi bilangan bulat dan memperoleh hasil terbaik, yaitu 3 truk boks dan 5 pikap dengan nilai objektif 334.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontribusi objektif per unit truk boks dan pikap masing-masing 43 dan 41.</li><li>Batas sumber daya dinyatakan oleh $3x+2y\le 19$ dan $x+3y\le 20$.</li><li>Selisih nilai relaksasi linear dan optimum bulat adalah 10,5714, atau 3,17% jika dibandingkan dengan nilai optimum bulat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan $x_{16D},y_{16D}\in\mathbb{Z}_{\ge 0}$ untuk menyatakan jumlah truk boks dan pikap. Vektor kapasitas sumber daya adalah $b_{16D}=(19,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Maksimalkan $Z=43x+41y$ dengan kendala $3x+2y\le19$, $x+3y\le20$, serta $x,y\in\mathbb{Z}_{\ge0}$. Tentukan titik optimum relaksasi linear, lalu bandingkan solusi-solusi layak bulat. Solusi terbaik memberikan $Z^*_{16D}=334$ pada $(x,y)=(3,5)$. Substitusi ke kendala menghasilkan sisa kapasitas $(0,2)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk model 16D, optimum relaksasi linear berada di $(2{,}4286;\,5{,}8571)$ dengan nilai $344{,}5714$. Setelah syarat bilangan bulat diterapkan, diperoleh $(3,5)$ dengan nilai 334; selisihnya 10,5714 atau 3,17% dari nilai bulat.</li><li>Bandingkan solusi optimum $(3,5)$ dengan kandidat layak $(2,5)$. Nilai kandidat adalah 291, yakni 43 lebih rendah. Sisa kapasitas pada solusi optimum ialah $(0,2)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab 16.D membatasi pembahasan pada pencatatan hasil dan penaksiran biaya pembulatan; pemodelan nonlinier dibahas dalam Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.C dan mengantar ke Subbab 16.E; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (celah integritas).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik pecahan $(2{,}4286;\,5{,}8571)$ sebagai solusi akhir tanpa memeriksa syarat bahwa jumlah truk boks dan pikap harus berupa bilangan bulat tak negatif.</p>
</details>

<details><summary><h3>E. Kendala biner penalti kelebihan muatan truk</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih perumusan kendala biner untuk mengaktifkan biaya penalti tetap saat muatan truk melampaui kapasitas, dengan batas muatan dan satuan yang dinyatakan eksplisit.</p>
<h4>Tujuan</h4>
<p>Mahasiswa dapat menghubungkan peubah biner dengan kondisi kapasitas terlampaui, memastikan kondisi tersebut terwakili tepat, lalu memasukkan penalti tetap ke fungsi tujuan.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi kondisi melampaui kapasitas menggunakan peubah biner.</li><li>Peran batas atas muatan dan satuan bilangan bulat dalam membedakan muatan tepat pada kapasitas dari muatan yang melebihinya.</li><li>Pengaruh penalti tetap terhadap biaya total tanpa mengubah besaran muatan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(q\) adalah muatan truk dalam kilogram, dengan \(q\in\mathbb{Z}\) dan \(0\le q\le 10.000\). Kapasitas truk adalah \(C=8.000\) kg. Peubah \(s\in\{0,1\}\) bernilai 1 jika muatan melampaui kapasitas dan 0 jika tidak. Penalti tetap sebesar \(P=\text{Rp}125.000\) dikenakan ketika \(s=1\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan kendala \(q\le 8.000+2.000s\) dan \(q\ge 8.001s\). Jika \(s=0\), kendala pertama membatasi muatan hingga 8.000 kg dan kendala kedua menjadi \(q\ge0\). Jika \(s=1\), kedua kendala membatasi muatan pada rentang 8.001–10.000 kg. Tambahkan \(125.000s\) pada fungsi biaya. Dengan demikian, \(q=8.000\) mengharuskan \(s=0\), sedangkan \(q=8.001\) mengharuskan \(s=1\).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Untuk \(q=7.600\), nilai \(s=0\) memenuhi \(7.600\le8.000\) dan \(7.600\ge0\); penalti yang ditambahkan adalah Rp0. Untuk \(q=9.200\), nilai \(s=1\) memenuhi \(9.200\le10.000\) dan \(9.200\ge8.001\); penalti yang ditambahkan adalah Rp125.000.</li><li>Latihan: tulis kendala untuk truk berkapasitas 6.500 kg, muatan bilangan bulat antara 0 dan 9.000 kg, serta penalti tetap Rp90.000 saat kapasitas terlampaui. Verifikasi nilai peubah biner pada muatan 6.500 kg dan 6.501 kg.</li></ul>
<h4>Batas Cakupan</h4>
<p>Model ini mengasumsikan muatan dicatat dalam kilogram bulat dan memiliki batas atas 10.000 kg. Untuk muatan kontinu, kondisi melampaui kapasitas tidak dapat dibedakan dari kapasitas tepat dengan selisih satu satuan; diperlukan batas resolusi atau formulasi lain. Subbab ini tidak membahas pemilihan rute maupun penjadwalan armada.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.D dan mengantar ke Subbab 16.F; Sumber: Nemhauser &amp; Wolsey (1999), Bab I.1 (celah integritas).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan \(q\le8.000+Ms\) saja tidak menjamin bahwa \(s=1\) hanya ketika kapasitas terlampaui: nilai \(s=1\) masih mungkin untuk muatan di bawah kapasitas. Kendala \(q\ge8.001s\) melengkapi hubungan tersebut karena muatan dinyatakan dalam kilogram bulat. Batas \(2.000\) pada kendala pertama juga harus sesuai dengan selisih antara batas muatan maksimum dan kapasitas.</p>
</details>

<details><summary><h3>F. Celah optimalitas LP dan cabang bulat</h3></summary>
<p><strong>Brief:</strong> Mengukur celah optimalitas antara relaksasi LP dan solusi bulat melalui batas cabang pada model produksi paket sensor.</p>
<h4>Tujuan</h4>
<p>Menghitung selisih nilai relaksasi LP dan nilai optimal bulat, lalu menggunakan batas atas cabang untuk menilai apakah cabang masih dapat memperbaiki incumbent.</p>
<h4>Poin bahasan</h4>
<ul><li>Relaksasi LP memberi batas atas bagi masalah maksimisasi dengan peubah bulat.</li><li>Cabang dibentuk dari nilai pecahan peubah; batas cabang dibandingkan dengan incumbent.</li><li>Celah absolut dan relatif menyatakan jarak antara batas relaksasi dan solusi bulat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>p</em> dan <em>q</em> menyatakan jumlah paket sensor tipe P dan Q yang diproduksi, masing-masing bilangan bulat tak negatif. Nilai relaksasi LP, <em>z</em><sub>LP</sub>, diperoleh dengan mengizinkan nilai pecahan; nilai solusi bulat terbaik yang diketahui disebut incumbent, <em>z</em><sub>I</sub>. Untuk maksimisasi, batas atas cabang adalah nilai optimum relaksasi LP pada cabang tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk model maksimisasi, celah absolut adalah <em>z</em><sub>LP</sub> − <em>z</em><sub>I</sub>, sedangkan celah relatif terhadap batas LP adalah (<em>z</em><sub>LP</sub> − <em>z</em><sub>I</sub>)/<em>z</em><sub>LP</sub> × 100%. Cabang dapat dihentikan bila batas atasnya tidak melebihi incumbent. Contoh: maksimalkan 7<em>p</em> + 5<em>q</em>, dengan 2<em>p</em> + <em>q</em> ≤ 8 dan <em>p</em> + 2<em>q</em> ≤ 8. Relaksasi mencapai <em>p</em> = <em>q</em> = 8/3 dengan nilai 32. Solusi bulat terbaik adalah (<em>p</em>, <em>q</em>) = (4, 0), bernilai 28; kandidat lain pada <em>p</em> = 0, 1, 2, 3 memberi nilai terbaik berturut-turut 20, 22, 24, 26. Celahnya 32 − 28 = 4, atau 4/32 × 100% = 12,5%. Cabang <em>p</em> ≥ 3 memiliki batas LP 28: pada <em>p</em> = 3, syarat kapasitas mengharuskan <em>q</em> ≤ 1, sehingga nilai maksimum 26; pada <em>p</em> = 4, <em>q</em> = 0 dan nilainya 28. Cabang ini tidak dapat mengungguli incumbent 28.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Verifikasi titik relaksasi (8/3, 8/3) memenuhi kedua batas kapasitas dan menghasilkan nilai objektif 32.</li><li>Untuk cabang <em>p</em> ≤ 2, hitung batas atas relaksasi LP dan tentukan apakah incumbent 28 cukup untuk memangkas cabang tersebut.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada model maksimisasi linear dengan dua peubah bilangan bulat tak negatif. Tidak dibahas pemilihan strategi pencabangan, penguatan relaksasi, atau model dengan kendala nonlinier.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.E dan mengantar ke Bab 17; Sumber: Nemhauser &amp; Wolsey (1999), Bab I.1 (celah integritas).</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan incumbent dengan nilai relaksasi tanpa memastikan arah batas; pada maksimisasi, batas LP adalah batas atas. Celah relatif juga harus memakai penyebut yang dinyatakan secara konsisten. Nilai cabang yang lebih kecil daripada incumbent memang dapat dipangkas, tetapi batas yang masih lebih besar belum membuktikan adanya solusi bulat yang lebih baik.</p>
</details>

</details>

<details><summary><h2>Bab 17: Gabungan bulat dan biner</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan peubah jumlah unit bulat dan indikator pembukaan fasilitas (MILP).</p>

<details><summary><h3>A. Membaca soal</h3></summary>
<p><strong>Brief:</strong> Membaca soal MILP dengan membedakan keputusan jumlah unit dan keputusan membuka fasilitas, lalu menerjemahkan hubungan keduanya ke dalam kendala linear.</p>
<h4>Tujuan</h4>
<p>Mahasiswa mampu mengenali peubah bulat dan biner dalam narasi, menentukan makna serta satuan tiap peubah, dan menyusun kendala penghubung \(x \leq My\) yang konsisten dengan kondisi fasilitas dibuka atau ditutup.</p>
<h4>Poin bahasan</h4>
<ul><li>Menafsirkan keputusan jumlah unit sebagai peubah bulat taknegatif dan keputusan buka fasilitas sebagai peubah biner.</li><li>Mengubah aturan operasional dalam soal menjadi batas kapasitas yang menghubungkan kedua peubah.</li><li>Menentukan nilai \(M\) yang sah dari batas maksimum jumlah unit, bukan memilih konstanta tanpa dasar.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan \(x\in\mathbb{Z}_{\geq 0}\) menyatakan jumlah unit yang diproses atau diproduksi, sedangkan \(y\in\{0,1\}\) menyatakan status fasilitas: \(y=1\) jika dibuka dan \(y=0\) jika ditutup. Parameter \(M\) adalah batas atas valid bagi \(x\). Kendala \(x\leq My\) memaksa \(x=0\) saat \(y=0\), dan mengizinkan \(x\) bernilai hingga \(M\) saat \(y=1\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dengan menandai kata yang menyatakan jumlah, status, kapasitas, dan syarat operasi. Tetapkan \(x\in\mathbb{Z}_{\geq 0}\) untuk jumlah unit serta \(y\in\{0,1\}\) untuk status fasilitas. Jika fasilitas hanya dapat beroperasi ketika dibuka dan kapasitasnya paling banyak \(M\) unit, tulis \(x\leq My\). Contohnya, dengan \(M=80\), kendala \(x\leq80y\) memberi \(x=0\) ketika \(y=0\) dan \(x\leq80\) ketika \(y=1\). Gabungkan kendala ini dengan batas permintaan atau kapasitas lain yang disebutkan dalam soal.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Sebuah fasilitas dapat memproses paling banyak 60 unit. Tetapkan \(x\in\mathbb{Z}_{\geq0}\) sebagai jumlah unit dan \(y\in\{0,1\}\) sebagai status buka. Model penghubungnya adalah \(x\leq60y\). Jika \(y=0\), maka \(x=0\); jika \(y=1\), maka \(0\leq x\leq60\).</li><li>Latihan: Kapasitas fasilitas paling banyak 45 unit. Tuliskan kendala yang menghubungkan jumlah unit \(x\) dan status buka \(y\), lalu tentukan nilai maksimum \(x\) saat \(y=1\). Kunci: \(x\leq45y\), dengan \(x\in\mathbb{Z}_{\geq0}\), \(y\in\{0,1\}\); maksimum \(x=45\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada pembacaan narasi dan pembentukan peubah serta kendala penghubung MILP. Pembahasan belum mencakup pemilihan fungsi tujuan, penyelesaian model, atau teknik komputasi untuk optimasi integer.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 16 dan mengantar ke Subbab 17.B; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi meliputi memperlakukan \(x\) sebagai peubah kontinu, membatasi \(y\) hanya dengan \(y\geq0\) tanpa menetapkan sifat biner, membalik hubungan menjadi \(y\leq Mx\), serta memilih \(M\) yang lebih kecil daripada kapasitas sebenarnya atau terlalu besar tanpa alasan. Pastikan \(M\) berasal dari batas atas yang valid dan satuan \(x\) konsisten dengan data soal.</p>
</details>

<details><summary><h3>B. Menyusun</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyusun model program linear bilangan bulat campuran (MILP) dengan variabel keputusan biner untuk pembukaan fasilitas dan variabel bulat untuk jumlah pengiriman.</p>
<h4>Tujuan</h4>
<p>Merumuskan keputusan pembukaan depot dan alokasi pengiriman dalam satu model, lalu membandingkan biaya dua skenario pembukaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Menentukan variabel biner dan variabel bulat nonnegatif sesuai keputusan yang dimodelkan.</li><li>Menghubungkan status pembukaan depot dengan jumlah pengiriman melalui kendala logis.</li><li>Menyusun fungsi biaya dan mengevaluasi total biaya untuk dua skenario.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk depot i ∈ {1, 2}, yᵢ ∈ {0, 1} bernilai 1 jika depot dibuka dan 0 jika tidak; xᵢ ∈ ℤ≥0 menyatakan jumlah unit yang dikirim dari depot i. Biaya tetap pembukaan depot adalah fᵢ, biaya per unit kiriman adalah cᵢ, dan kebutuhan total adalah D. Batas pengiriman Mᵢ dipilih agar xᵢ ≤ Mᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Minimalkan Z = ∑ᵢ(fᵢyᵢ + cᵢxᵢ), dengan kendala ∑ᵢxᵢ = D dan 0 ≤ xᵢ ≤ Mᵢyᵢ; yᵢ ∈ {0, 1}, xᵢ ∈ ℤ≥0. Kendala penghubung memastikan depot yang tidak dibuka tidak mengirim barang. Prosedur penyusunan: tetapkan keputusan, tulis biaya tetap dan biaya variabel, rumuskan pemenuhan kebutuhan, lalu tambahkan kendala penghubung serta domain variabel.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Kebutuhan D = 8 unit. Depot 1 memiliki biaya tetap 30 dan biaya kirim 4 per unit; depot 2 memiliki biaya tetap 20 dan biaya kirim 6 per unit. Ambil M₁ = M₂ = 8. Skenario 1 membuka depot 1 saja: y₁ = 1, y₂ = 0, x₁ = 8, x₂ = 0, sehingga biaya = 30 + 4(8) = 62. Skenario 2 membuka depot 2 saja: y₁ = 0, y₂ = 1, x₁ = 0, x₂ = 8, sehingga biaya = 20 + 6(8) = 68. Model memilih skenario 1 karena biayanya lebih rendah.</li><li>Latihan: Kebutuhan 6 unit dipenuhi dari satu depot. Depot A berbiaya tetap 18 dan biaya kirim 3 per unit; depot B berbiaya tetap 10 dan biaya kirim 5 per unit. Hitung biaya jika masing-masing depot dibuka sendiri. Kunci: A = 18 + 3(6) = 36; B = 10 + 5(6) = 40; depot A lebih murah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Model dibatasi pada dua depot, satu jenis barang, kebutuhan yang diketahui, biaya tetap pembukaan, dan biaya kirim linear. Biaya kapasitas, biaya persediaan, serta ketidakpastian permintaan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.A dan mengantar ke Subbab 17.C; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan variabel kontinu untuk jumlah unit ketika pengiriman harus bulat; membebankan biaya tetap tanpa mengaitkannya dengan yᵢ; atau menghilangkan kendala xᵢ ≤ Mᵢyᵢ sehingga depot tertutup masih dapat mengirim.</p>
</details>

<details><summary><h3>C. Menyelesaikan</h3></summary>
<p><strong>Brief:</strong> Memeriksa kelayakan solusi MILP dengan menguji konsistensi kapasitas, variabel biner, dan pemenuhan permintaan.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah nilai variabel memenuhi kendala penghubung kapasitas \(x_i \leq C_i y_i\) dan kendala permintaan, sebelum solusi dinyatakan layak.</p>
<h4>Poin bahasan</h4>
<ul><li>Memeriksa domain variabel kontinu dan biner.</li><li>Menguji hubungan antara tingkat aktivitas \(x_i\) dan keputusan operasi \(y_i\).</li><li>Membandingkan kapasitas yang tersedia dengan kebutuhan permintaan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>\(x_i \geq 0\) menyatakan jumlah yang diproduksi atau dialirkan pada fasilitas \(i\); \(y_i \in \{0,1\}\) menandai apakah fasilitas tersebut beroperasi; \(C_i \geq 0\) adalah kapasitas maksimumnya; dan \(D\) adalah permintaan yang harus dipenuhi. Kendala \(x_i \leq C_i y_i\) mengharuskan \(x_i=0\) ketika \(y_i=0\), serta membatasi \(x_i\) hingga \(C_i\) ketika \(y_i=1\).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap fasilitas, periksa \(x_i \geq 0\), \(y_i \in \{0,1\}\), dan \(x_i \leq C_i y_i\). Lalu uji syarat permintaan, misalnya \(\sum_i x_i \geq D\) untuk pemenuhan minimum atau \(\sum_i x_i=D\) untuk pemenuhan tepat. Jika permintaan minimum, syarat awal kelayakan kapasitas adalah \(D \leq \sum_i C_i\); jika sejumlah fasilitas wajib beroperasi atau ada kendala lain, periksa pula batas-batas tersebut. Kandidat solusi layak hanya jika seluruh kendala terpenuhi bersamaan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Dua fasilitas memiliki kapasitas \(C_1=8\) dan \(C_2=7\), dengan permintaan minimum \(D=10\). Kandidat \(x_1=6, y_1=0, x_2=4, y_2=1\) tidak layak karena \(6 \nleq 8(0)=0\). Kandidat \(x_1=8, y_1=1, x_2=2, y_2=1\) layak: \(8 \leq 8\), \(2 \leq 7\), dan \(8+2=10 \geq 10\).</li><li>Latihan: Dengan kapasitas \(C_1=5\), \(C_2=6\), permintaan minimum \(D=12\), tentukan apakah model layak berdasarkan kapasitas total. Kunci: Tidak layak, sebab \(5+6=11<12\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada verifikasi kelayakan kendala penghubung kapasitas dan permintaan. Pemilihan algoritme MILP, pembuktian optimalitas, serta penentuan nilai fungsi tujuan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.B dan mengantar ke Subbab 17.D; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Menerima solusi hanya karena jumlah \(x_i\) memenuhi permintaan, tanpa menguji kendala penghubung; memperlakukan \(y_i\) sebagai variabel kontinu; atau menyimpulkan model layak dari kapasitas total tanpa memeriksa kendala lain yang berlaku.</p>
</details>

<details><summary><h3>D. Memeriksa</h3></summary>
<p><strong>Brief:</strong> Subbab ini memeriksa hasil model MILP melalui nilai optimum, kelayakan alokasi, dan perbandingan dengan skenario semua fasilitas dibuka.</p>
<h4>Tujuan</h4>
<p>Menentukan apakah kombinasi keputusan biner pembukaan fasilitas dan alokasi unit bulat menghasilkan biaya minimum yang memenuhi seluruh kendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Memeriksa keterkaitan antara variabel pembukaan fasilitas dan kapasitas alokasinya.</li><li>Menghitung nilai fungsi tujuan untuk solusi MILP dan skenario semua fasilitas dibuka.</li><li>Memastikan alokasi memenuhi permintaan, kapasitas, dan syarat keutuhan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fasilitas \(i\), \(y_i\in\{0,1\}\) menyatakan status buka, sedangkan \(x_i\in\mathbb{Z}_{\ge 0}\) menyatakan jumlah unit yang dialokasikan. Biaya tetap pembukaan adalah \(f_i\), biaya per unit \(c_i\), kapasitas \(u_i\), dan permintaan total \(d\). Kendala \(x_i\le u_i y_i\) melarang alokasi pada fasilitas tertutup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Minimalkan \(Z=\sum_i(f_i y_i+c_i x_i)\), dengan \(\sum_i x_i=d\), \(x_i\le u_i y_i\), \(y_i\in\{0,1\}\), dan \(x_i\in\mathbb{Z}_{\ge0}\). Periksa solusi \((y^*,x^*)\) terhadap seluruh kendala, hitung \(Z^*\), lalu hitung ulang biaya ketika semua \(y_i=1\) dan alokasi terbaik untuk status tersebut. Contoh: dua fasilitas melayani permintaan \(d=4\). Fasilitas A memiliki \(f_A=5\), \(c_A=1\), \(u_A=4\); fasilitas B memiliki \(f_B=2\), \(c_B=3\), \(u_B=4\). Solusi optimum adalah \(y^*=(1,0)\), \(x^*=(4,0)\), dengan biaya \(Z^*=5+4=9\). Jika semua fasilitas dibuka, alokasi termurah tetap \(x=(4,0)\), tetapi biayanya \(5+2+4=11\). Jadi, membuka B tidak menurunkan biaya dan menambah biaya tetap sebesar 2.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada data di atas, permintaan terpenuhi karena \(4+0=4\); kapasitas A tidak terlampaui karena \(4\le4(1)\), dan B tidak menerima alokasi karena \(0\le4(0)\). Biaya solusi MILP adalah 9, lebih rendah daripada biaya 11 saat semua fasilitas dibuka.</li><li>Latihan: Gunakan data contoh dan tetapkan \(y_A=0, y_B=1\). Tentukan alokasi termurah yang memenuhi permintaan serta biayanya. Kunci: \(x_A=0, x_B=4\); biaya \(2+3(4)=14\).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan dibatasi pada kelayakan, perhitungan biaya, dan perbandingan dengan skenario semua fasilitas dibuka. Pembahasan tidak mencakup metode pencarian solusi, relaksasi linear, atau analisis sensitivitas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.C dan mengantar ke Subbab 17.E; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung biaya variabel tanpa biaya tetap, mengalokasikan unit pada fasilitas dengan \(y_i=0\), mengabaikan batas kapasitas, atau membandingkan solusi MILP dengan skenario semua fasilitas dibuka tanpa mengoptimalkan alokasinya.</p>
</details>

<details><summary><h3>E. Evaluasi cabang MILP armada dan depot</h3></summary>
<p><strong>Brief:</strong> Menelusuri batas cabang pada MILP yang menghubungkan jumlah armada dengan keputusan pembukaan depot, lalu memeriksa kelayakan dan batas objektif setiap cabang.</p>
<h4>Tujuan</h4>
<p>Menafsirkan batas relaksasi dan solusi incumbent saat percabangan dilakukan pada peubah bulat maupun biner, serta menentukan cabang yang dapat ditutup karena tidak layak atau tidak berpotensi memperbaiki incumbent.</p>
<h4>Poin bahasan</h4>
<ul><li>Relaksasi linear sebagai batas bawah bagi masalah minimisasi.</li><li>Percabangan peubah bulat pada nilai lantai dan plafon, disertai pemeriksaan kelayakan.</li><li>Pemangkasan cabang berdasarkan ketidaklayakan atau batas objektif relatif terhadap incumbent.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan <em>n</em> adalah jumlah kendaraan armada, dengan <em>n</em> bilangan bulat nonnegatif, dan <em>d</em> adalah indikator pembukaan depot, dengan <em>d</em> biner. Nilai fungsi tujuan terbaik yang telah ditemukan disebut incumbent; pada masalah minimisasi, nilai relaksasi suatu simpul menjadi batas bawah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk contoh, minimalkan <em>z</em> = 7<em>n</em> + 11<em>d</em>, dengan syarat 5<em>n</em> ≥ 17 dan <em>n</em> ≤ 6<em>d</em>. Dalam relaksasi akar, <em>n</em> = 17/5 dan <em>d</em> = 17/30, sehingga batas bawahnya 7(17/5) + 11(17/30) = 901/30. Percabangan pada <em>n</em> menghasilkan <em>n</em> ≤ 3, yang tidak layak karena 5(3) = 15 &lt; 17, serta <em>n</em> ≥ 4. Pada cabang kedua, relaksasi memberi <em>n</em> = 4 dan <em>d</em> = 2/3, dengan batas bawah 106/3. Solusi layak <em>n</em> = 4, <em>d</em> = 1 memiliki nilai 39 dan menjadi incumbent. Percabangan pada <em>d</em> menutup <em>d</em> = 0 karena syarat <em>n</em> ≤ 0 bertentangan dengan 5<em>n</em> ≥ 17; cabang <em>d</em> = 1 memberi <em>n</em> = 4 dan nilai 39. Karena 106/3 &lt; 39, batas simpul itu sendiri belum cukup untuk memangkas cabang sebelum integritas <em>d</em> diperiksa.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Verifikasi bahwa <em>n</em> = 4 dan <em>d</em> = 1 memenuhi kedua kendala, lalu hitung nilai objektifnya.</li><li>Jika biaya kendaraan berubah menjadi 8, hitung ulang batas bawah pada simpul <em>n</em> ≥ 4 dan bandingkan dengan incumbent yang sesuai.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada evaluasi cabang untuk satu model dua peubah, tanpa pengembangan aturan pemilihan peubah, teknik pemotongan, atau implementasi perangkat lunak.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.D dan mengantar ke Bab 18; Sumber: Hillier &amp; Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap solusi relaksasi sebagai solusi MILP, menyebut batas bawah sebagai nilai incumbent, atau memangkas simpul hanya karena batasnya lebih kecil daripada incumbent pada masalah minimisasi. Kelayakan setiap cabang dan arah perbandingan batas harus diperiksa sesuai jenis optimasi.</p>
</details>

</details>

<details><summary><h2>Bab 18: Kajian kasus pemilihan lokasi gudang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengevaluasi penuh 7 konfigurasi pembukaan tiga calon gudang distribusi.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyajikan cara membaca data biaya untuk kasus pemilihan satu lokasi gudang di antara G1, G2, dan G3, yang melayani pasar P1, P2, dan P3. Data memuat biaya tetap setiap gudang dan biaya pengiriman dari tiap gudang ke tiap pasar.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi arti indeks, satuan, dan nilai pada data biaya, lalu membedakan biaya tetap gudang dari biaya pengiriman ke pasar.</p>
<h4>Poin bahasan</h4>
<ul><li>Biaya tetap pembukaan atau pengoperasian gudang: G1 sebesar 120 juta, G2 sebesar 100 juta, dan G3 sebesar 140 juta.</li><li>Biaya pengiriman dalam juta: dari G1 ke P1, P2, P3 berturut-turut 25, 45, 70; dari G2 berturut-turut 50, 20, 40; dari G3 berturut-turut 65, 35, 18.</li><li>Baris menyatakan calon gudang, sedangkan kolom menyatakan pasar; nilai pada perpotongannya adalah biaya pengiriman dari gudang tersebut ke pasar terkait.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks gudang \(i\in\{1,2,3\}\) mewakili G1, G2, G3, dan indeks pasar \(j\in\{1,2,3\}\) mewakili P1, P2, P3. Biaya tetap gudang \(f_i\), dalam juta, adalah \(f=(120,100,140)\). Biaya pengiriman \(c_{ij}\), juga dalam juta, diberikan oleh matriks \(C=\begin{bmatrix}25&45&70\\50&20&40\\65&35&18\end{bmatrix}\); baris matriks berurutan G1–G3 dan kolomnya P1–P3. Data ini menyatakan biaya per rute, bukan jumlah barang yang dikirim.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membaca data, tentukan dahulu gudang \(G_i\), kemudian pasar \(P_j\), lalu ambil nilai \(c_{ij}\) pada baris \(i\) dan kolom \(j\). Jika satu gudang melayani ketiga pasar dan seluruh nilai biaya dijumlahkan, biaya tercatatnya adalah \(f_i+\sum_{j=1}^{3}c_{ij}\). Perhitungan ini hanya menjumlahkan data yang tersedia; tidak memasukkan volume permintaan atau keputusan alokasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika G2 melayani P1, P2, dan P3, jumlah biaya pengirimannya ialah \(50+20+40=110\) juta. Setelah biaya tetap G2 sebesar 100 juta ditambahkan, total biaya tercatat menjadi \(100+110=210\) juta.</li><li>Latihan: Berapa biaya pengiriman dari G3 ke P3, dan berapa total biaya tercatat jika G3 melayani ketiga pasar? Kunci: Biaya G3 ke P3 adalah 18 juta; totalnya \(140+(65+35+18)=258\) juta.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pembacaan dan pengelompokan data biaya saja. Volume permintaan, kapasitas gudang, jumlah gudang yang dibuka, serta metode penentuan lokasi belum dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 17 dan mengantar ke Subbab 18.B; Sumber: Wolsey (2020), Bab 1; Winston (2004), Bab 9 (lokasi fasilitas gudang).</p>
<h4>Kesalahan umum</h4>
<p>Mengambil nilai dari baris atau kolom yang keliru, mencampur biaya tetap dengan biaya pengiriman, atau menafsirkan biaya rute sebagai biaya per unit tanpa keterangan volume.</p>
</details>

<details><summary><h3>B. Menyusun model biner</h3></summary>
<p><strong>Brief:</strong> Subbab ini merumuskan pemilihan lokasi gudang sebagai model optimasi biner: keputusan membuka gudang dan penugasan setiap titik permintaan dinyatakan dengan variabel 0–1.</p>
<h4>Tujuan</h4>
<p>Menerjemahkan pilihan lokasi gudang G1, G2, G3 dan penugasan titik P1, P2, P3 ke dalam fungsi tujuan serta kendala biner yang konsisten.</p>
<h4>Poin bahasan</h4>
<ul><li>Variabel biner untuk keputusan membuka gudang dan menetapkan penugasan.</li><li>Fungsi tujuan yang menggabungkan biaya tetap pembukaan dan biaya penugasan.</li><li>Kendala satu gudang per titik permintaan serta larangan menugaskan titik ke gudang yang tidak dibuka.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks gudang j ∈ {1, 2, 3} mewakili G1, G2, G3; indeks titik permintaan i ∈ {1, 2, 3} mewakili P1, P2, P3. Biaya tetap pembukaan gudang adalah f₁ = 120, f₂ = 100, dan f₃ = 140. Parameter cᵢⱼ menyatakan biaya melayani titik Pᵢ dari gudang Gⱼ, sesuai data biaya penugasan. Variabel yⱼ bernilai 1 jika Gⱼ dibuka dan 0 jika tidak; xᵢⱼ bernilai 1 jika Pᵢ ditugaskan ke Gⱼ dan 0 jika tidak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Minimalkan Z = ∑ᵢ₌₁³∑ⱼ₌₁³ cᵢⱼxᵢⱼ + 120y₁ + 100y₂ + 140y₃, dengan kendala ∑ⱼ₌₁³ xᵢⱼ = 1 untuk setiap i = 1, 2, 3; xᵢⱼ ≤ yⱼ untuk setiap i, j; dan xᵢⱼ, yⱼ ∈ {0, 1}. Kendala pertama menetapkan tepat satu gudang bagi setiap titik permintaan. Kendala kedua mengizinkan penugasan hanya ke gudang yang dibuka. Masukkan biaya cᵢⱼ dari dataset, lalu cari nilai variabel yang meminimalkan Z.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika G1 dan G3 dibuka, maka y = (1, 0, 1). Penugasan P1→G1, P2→G3, P3→G1 memenuhi kendala tepat satu penugasan dan xᵢⱼ ≤ yⱼ. Biaya tetapnya 120 + 140 = 260; biaya totalnya 260 + c₁₁ + c₂₃ + c₃₁. Ini merupakan solusi layak, bukan klaim solusi optimal.</li><li>Latihan: Jika hanya G2 dibuka dan ketiga titik ditugaskan ke G2, tentukan biaya tetap serta biaya total. Kunci: Biaya tetap = 100; biaya total = 100 + c₁₂ + c₂₂ + c₃₂.</li></ul>
<h4>Batas Cakupan</h4>
<p>Model ini mencakup biaya tetap pembukaan, biaya penugasan, dan kelayakan penugasan. Kapasitas gudang, batas anggaran, jumlah minimum gudang, serta ketidakpastian biaya tidak dimodelkan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.A dan mengantar ke Subbab 18.C; Sumber: Wolsey (2020), Bab 1; Winston (2004), Bab 9 (lokasi fasilitas gudang).</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan biaya tetap dari fungsi tujuan, memakai kendala ∑ⱼ xᵢⱼ ≤ 1 sehingga titik boleh tidak dilayani, atau tidak menghubungkan xᵢⱼ dengan yⱼ. Variabel xᵢⱼ dan yⱼ juga harus dinyatakan biner, bukan sekadar tak negatif.</p>
</details>

<details><summary><h3>C. Menghitung</h3></summary>
<p><strong>Brief:</strong> Menghitung seluruh tujuh konfigurasi pembukaan tiga calon gudang distribusi beserta alokasi pasar termurah.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi biaya tetap plus biaya kirim untuk setiap himpunan gudang aktif.</p>
<h4>Poin bahasan</h4>
<ul><li>Biaya tetap pembukaan: G1=$120$, G2=$100$, G3=$140$ juta rupiah.</li><li>Biaya layanan ke pasar P1–P3: G1=$[25,45,70]$, G2=$[50,20,40]$, G3=$[65,35,18]$.</li><li>Uji seluruh $2^3-1=7$ konfigurasi minimal satu gudang terbuka.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Indikator $y_i \in \{0,1\}$ menandai gudang $i$ buka; $x_{ij} \in \{0,1\}$ menugaskan pasar $j$ ke gudang $i$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) Tetapkan himpunan gudang buka; (2) Kirim tiap pasar ke gudang terbuka termurah; (3) Jumlahkan biaya tetap + kirim.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18C): Hasil 7 konfigurasi — G2 saja=$210$ juta (terendah); G3 saja=$258$; G1 saja=$260$; G1+G2=$305$; G2+G3=$328$; G1+G3=$338$; ketiganya=$423$ juta.</li><li>Latihan (18C): Verifikasi biaya G1+G2. Kunci: tetap $120+100=220$ plus kirim $25+20+40=85$, total $305$ juta.</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 18C berada pada menghitung (kajian kasus pemilihan lokasi gudang); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.B dan mengantar ke Subbab 18.D; Sumber: Wolsey (2020), Bab 1; Winston (2004), Bab 9 (lokasi fasilitas gudang).</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan biaya pengiriman minimum tanpa memasukkan biaya tetap pembukaan gudang.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menyimpulkan keputusan tunggal pembukaan Gudang G2 berdasarkan perbandingan efisiensi seluruh konfigurasi.</p>
<h4>Tujuan</h4>
<p>Pembaca menyajikan rekomendasi lokasi gudang yang terukur dan mudah dipertanggungjawabkan.</p>
<h4>Poin bahasan</h4>
<ul><li>Bandingkan G2 tunggal ($210$ juta) terhadap peringkat kedua G3 ($258$ juta).</li><li>Tunjukkan penghematan $48$ juta dibanding G3 dan $213$ juta dibanding membuka seluruh gudang.</li><li>Evaluasi risiko ketergantungan pada satu fasilitas distribusi utama.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Selisih biaya $\Delta C$ mengukur keunggulan konfigurasi optimal G2 terhadap alternatif terbuka lainnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) Urutkan konfigurasi dari termurah; (2) Hitung margin penghematan; (3) Catat catatan operasional satu lokasi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18D): Membuka ketiganya menekan biaya kirim ke $63$ juta tetapi biaya tetap melonjak $360$ juta (total $423$ juta), sehingga G2 tunggal menghemat $213$ juta.</li><li>Latihan (18D): Berapa persen penghematan G2 terhadap G1 tunggal ($260$ juta)? Kunci: $50/260 \times 100\% \approx 19{,}23\%$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 18D berada pada menyimpulkan (kajian kasus pemilihan lokasi gudang); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.C dan mengantar ke Subbab 18.E; Sumber: Wolsey (2020), Bab 1; Winston (2004), Bab 9 (lokasi fasilitas gudang).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap biaya pengiriman terendah ($63$ juta) otomatis berarti solusi total termurah.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum hasil kajian lokasi gudang: konfigurasi G2 = (0,1,0) menghasilkan total biaya 210 juta, terdiri atas biaya tetap 100 juta dan biaya pengiriman 110 juta. Hasil tersebut menjadi dasar rekomendasi manajerial dan pemeriksaan sensitivitas biaya.</p>
<h4>Tujuan</h4>
<p>Mencatat keputusan lokasi terpilih, memeriksa kembali komponen biaya, dan menyajikan implikasi keputusan bagi pengelolaan gudang.</p>
<h4>Poin bahasan</h4>
<ul><li>Konfigurasi G2 = (0,1,0) menandai lokasi gudang yang dipilih dalam kajian.</li><li>Total biaya 210 juta diperoleh dari biaya tetap 100 juta ditambah biaya pengiriman 50 juta, 20 juta, dan 40 juta.</li><li>Rekomendasi manajerial dan sensitivitas perlu mempertimbangkan perubahan biaya serta membandingkannya dengan hasil alternatif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>G2 = (0,1,0) adalah vektor keputusan biner yang menunjukkan pilihan lokasi gudang kedua; angka 1 menandai lokasi terpilih, sedangkan angka 0 menandai lokasi yang tidak dipilih. Biaya tetap adalah biaya pembukaan atau pengoperasian lokasi, dan biaya pengiriman adalah jumlah biaya untuk melayani tujuan-tujuan yang dikaji. Semua nilai biaya dinyatakan dalam juta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total biaya G2 = biaya tetap + biaya pengiriman = 100 + (50 + 20 + 40) = 100 + 110 = 210 juta. Catat konfigurasi dan setiap komponen biaya, verifikasi jumlahnya, lalu rekomendasikan G2 sesuai hasil kajian. Untuk analisis sensitivitas, ubah satu atau beberapa biaya masukan, hitung ulang total biaya, dan bandingkan hasilnya dengan biaya alternatif; tanpa data alternatif, ambang perubahan yang membalik pilihan tidak dapat ditetapkan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: G2 = (0,1,0) memiliki biaya tetap 100 juta dan biaya pengiriman 50 + 20 + 40 = 110 juta. Total biaya adalah 100 + 110 = 210 juta. Rekomendasi: gunakan G2 sebagai lokasi terpilih berdasarkan hasil kajian, lalu pantau tarif pengiriman dan biaya operasi. Jika salah satu biaya berubah, hitung ulang total dan evaluasi kembali terhadap alternatif.</li><li>Latihan: Jika biaya pengiriman sebesar 20 juta naik menjadi 25 juta, berapakah total biaya G2? Kunci: 100 + 50 + 25 + 40 = 215 juta.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencatat hasil akhir dan memberi pemeriksaan sensitivitas sederhana. Perhitungan ulang seluruh alternatif, estimasi perubahan permintaan, serta analisis risiko operasional berada di luar cakupan karena data pendukungnya tidak disediakan.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.D dan mengantar ke Buku 22; Sumber: Wolsey (2020), Bab 1; Winston (2004), Bab 9 (lokasi fasilitas gudang).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang perlu dihindari meliputi mengabaikan biaya tetap, salah menjumlahkan biaya pengiriman, mencampur satuan biaya, serta menyatakan G2 tetap unggul setelah perubahan biaya tanpa membandingkannya dengan alternatif.</p>
</details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (11th ed.). McGraw-Hill.</li>
  <li>Land, A. H., &amp; Doig, A. G. (1960). An automatic method of solving discrete programming problems. <em>Econometrica</em>, 28(3), 497–520.</li>
  <li>Nemhauser, G. L., &amp; Wolsey, L. A. (1999). <em>Integer and Combinatorial Optimization</em>. Wiley.</li>
  <li>Taha, H. A. (2017). <em>Operations Research: An Introduction</em> (10th ed.). Pearson.</li>
  <li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (4th ed.). Thomson Brooks/Cole.</li>
  <li>Wolsey, L. A. (2020). <em>Integer Programming</em> (2nd ed.). Wiley.</li>
</ul>

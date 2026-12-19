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
<p><strong>Brief:</strong> Membahas contoh jumlah bus pada studi traktor dan ekskavator (kode 1B, plafon 13 dan 13).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh jumlah bus untuk traktor dan ekskavator hingga optimum bulat (2, 3) bernilai 37.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (5; 9) bagi traktor dan ekskavator.</li><li>Dua kendala sumber daya ditulis $3x+2y\le 13$ serta $2x+3y\le 13$.</li><li>Evaluasi celah integritas menghasilkan selisih $2$ ($5{,}41\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{1B}, y_{1B} \in \mathbb{Z}_{\ge 0}$ mencatat unit traktor dan ekskavator; vektor batas kanan $b_{1B}=(13,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=5x+9y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{1B}=37$; (4) Cek sisa (1; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1B): Model traktor dan ekskavator memberi titik LP $(0;\,4{,}3333)\Rightarrow 39$ dan optimum bulat $(2,\,3)\Rightarrow 37$ (celah $2$ / $5{,}41\%$).</li><li>Latihan (1B): Bandingkan titik optimum $(2,\,3)$ dengan kandidat layak $(1,\,3)$. Kunci: nilai kandidat 32 (lebih rendah 5); sisa optimum (1; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 1B berada pada contoh jumlah bus (gagasan peubah bilangan bulat); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.A dan mengantar ke Subbab 1.C; Sumber: Hillier & Lieberman (2021), Bab 12 (pengantar pemrograman integer).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(0;\,4{,}3333)$ pada 1B sebagai solusi akhir tanpa uji kelayakan traktor dan ekskavator.</p>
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

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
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

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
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

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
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

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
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

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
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

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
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

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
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
<p><strong>Brief:</strong> Membahas satu berarti dipilih pada studi kabel serat dan tembaga (kode 6A, plafon 7 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan satu berarti dipilih untuk kabel serat dan tembaga hingga optimum bulat (3, 1) bernilai 23.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (6; 5) bagi kabel serat dan tembaga.</li><li>Dua kendala sumber daya ditulis $1x+2y\le 7$ serta $3x+1y\le 10$.</li><li>Evaluasi celah integritas menghasilkan selisih $3{,}6$ ($15{,}65\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{6A}, y_{6A} \in \mathbb{Z}_{\ge 0}$ mencatat unit kabel serat dan tembaga; vektor batas kanan $b_{6A}=(7,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=6x+5y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{6A}=23$; (4) Cek sisa (2; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6A): Model kabel serat dan tembaga memberi titik LP $(2{,}6;\,2{,}2)\Rightarrow 26{,}6$ dan optimum bulat $(3,\,1)\Rightarrow 23$ (celah $3{,}6$ / $15{,}65\%$).</li><li>Latihan (6A): Bandingkan titik optimum $(3,\,1)$ dengan kandidat layak $(2,\,1)$. Kunci: nilai kandidat 17 (lebih rendah 6); sisa optimum (2; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 6A berada pada satu berarti dipilih (peubah biner untuk memilih); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 5 dan mengantar ke Subbab 6.B; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}6;\,2{,}2)$ pada 6A sebagai solusi akhir tanpa uji kelayakan kabel serat dan tembaga.</p>
</details>

<details><summary><h3>B. Contoh dua pilihan</h3></summary>
<p><strong>Brief:</strong> Membahas contoh dua pilihan pada studi kabel serat dan tembaga (kode 6B, plafon 9 dan 13).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh dua pilihan untuk kabel serat dan tembaga hingga optimum bulat (3, 3) bernilai 48.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 9) bagi kabel serat dan tembaga.</li><li>Dua kendala sumber daya ditulis $1x+2y\le 9$ serta $3x+1y\le 13$.</li><li>Evaluasi celah integritas menghasilkan selisih $1$ ($2{,}08\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{6B}, y_{6B} \in \mathbb{Z}_{\ge 0}$ mencatat unit kabel serat dan tembaga; vektor batas kanan $b_{6B}=(9,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+9y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{6B}=48$; (4) Cek sisa (0; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6B): Model kabel serat dan tembaga memberi titik LP $(3{,}4;\,2{,}8)\Rightarrow 49$ dan optimum bulat $(3,\,3)\Rightarrow 48$ (celah $1$ / $2{,}08\%$).</li><li>Latihan (6B): Bandingkan titik optimum $(3,\,3)$ dengan kandidat layak $(2,\,3)$. Kunci: nilai kandidat 41 (lebih rendah 7); sisa optimum (0; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 6B berada pada contoh dua pilihan (peubah biner untuk memilih); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.A dan mengantar ke Subbab 6.C; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}4;\,2{,}8)$ pada 6B sebagai solusi akhir tanpa uji kelayakan kabel serat dan tembaga.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi kabel serat dan tembaga (kode 6C, plafon 11 dan 16).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk kabel serat dan tembaga hingga optimum bulat (4, 3) bernilai 53.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (8; 7) bagi kabel serat dan tembaga.</li><li>Dua kendala sumber daya ditulis $1x+2y\le 11$ serta $3x+1y\le 16$.</li><li>Evaluasi celah integritas menghasilkan selisih $4{,}4$ ($8{,}3\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{6C}, y_{6C} \in \mathbb{Z}_{\ge 0}$ mencatat unit kabel serat dan tembaga; vektor batas kanan $b_{6C}=(11,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=8x+7y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{6C}=53$; (4) Cek sisa (1; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6C): Model kabel serat dan tembaga memberi titik LP $(4{,}2;\,3{,}4)\Rightarrow 57{,}4$ dan optimum bulat $(4,\,3)\Rightarrow 53$ (celah $4{,}4$ / $8{,}3\%$).</li><li>Latihan (6C): Bandingkan titik optimum $(4,\,3)$ dengan kandidat layak $(3,\,3)$. Kunci: nilai kandidat 45 (lebih rendah 8); sisa optimum (1; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 6C berada pada memeriksa hasil (peubah biner untuk memilih); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.B dan mengantar ke Subbab 6.D; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}2;\,3{,}4)$ pada 6C sebagai solusi akhir tanpa uji kelayakan kabel serat dan tembaga.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi kabel serat dan tembaga (kode 6D, plafon 13 dan 19).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk kabel serat dan tembaga hingga optimum bulat (5, 4) bernilai 89.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (9; 11) bagi kabel serat dan tembaga.</li><li>Dua kendala sumber daya ditulis $1x+2y\le 13$ serta $3x+1y\le 19$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{6D}, y_{6D} \in \mathbb{Z}_{\ge 0}$ mencatat unit kabel serat dan tembaga; vektor batas kanan $b_{6D}=(13,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=9x+11y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{6D}=89$; (4) Cek sisa (0; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6D): Model kabel serat dan tembaga memberi titik LP $(5;\,4)\Rightarrow 89$ dan optimum bulat $(5,\,4)\Rightarrow 89$ (celah $0$ / $0\%$).</li><li>Latihan (6D): Bandingkan titik optimum $(5,\,4)$ dengan kandidat layak $(4,\,4)$. Kunci: nilai kandidat 80 (lebih rendah 9); sisa optimum (0; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 6D berada pada menyimpulkan (peubah biner untuk memilih); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.C dan mengantar ke Subbab 6.E; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(5,\,4)$ pada 6D menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Membahas mencatat hasil pada studi kabel serat dan tembaga (kode 6E, plafon 15 dan 22).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan mencatat hasil untuk kabel serat dan tembaga hingga optimum bulat (6, 4) bernilai 96.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (10; 9) bagi kabel serat dan tembaga.</li><li>Dua kendala sumber daya ditulis $1x+2y\le 15$ serta $3x+1y\le 22$.</li><li>Evaluasi celah integritas menghasilkan selisih $3{,}4$ ($3{,}54\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{6E}, y_{6E} \in \mathbb{Z}_{\ge 0}$ mencatat unit kabel serat dan tembaga; vektor batas kanan $b_{6E}=(15,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=10x+9y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{6E}=96$; (4) Cek sisa (1; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6E): Model kabel serat dan tembaga memberi titik LP $(5{,}8;\,4{,}6)\Rightarrow 99{,}4$ dan optimum bulat $(6,\,4)\Rightarrow 96$ (celah $3{,}4$ / $3{,}54\%$).</li><li>Latihan (6E): Bandingkan titik optimum $(6,\,4)$ dengan kandidat layak $(5,\,4)$. Kunci: nilai kandidat 86 (lebih rendah 10); sisa optimum (1; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 6E berada pada mencatat hasil (peubah biner untuk memilih); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.D dan mengantar ke Bab 7; Sumber: Wolsey (2020), Bab 1 (pemodelan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(5{,}8;\,4{,}6)$ pada 6E sebagai solusi akhir tanpa uji kelayakan kabel serat dan tembaga.</p>
</details>

</details>

<details><summary><h2>Bab 7: Kendala saling meniadakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan pilihan eksklusif paling banyak satu maupun tepat satu opsi aktif.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Membahas contoh kasus pada studi modul surya dan aki (kode 7A, plafon 16 dan 13).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh kasus untuk modul surya dan aki hingga optimum bulat (2, 2) bernilai 34.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (8; 9) bagi modul surya dan aki.</li><li>Dua kendala sumber daya ditulis $2x+5y\le 16$ serta $4x+1y\le 13$.</li><li>Evaluasi celah integritas menghasilkan selisih $6{,}7778$ ($19{,}93\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{7A}, y_{7A} \in \mathbb{Z}_{\ge 0}$ mencatat unit modul surya dan aki; vektor batas kanan $b_{7A}=(16,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=8x+9y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{7A}=34$; (4) Cek sisa (2; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7A): Model modul surya dan aki memberi titik LP $(2{,}7222;\,2{,}1111)\Rightarrow 40{,}7778$ dan optimum bulat $(2,\,2)\Rightarrow 34$ (celah $6{,}7778$ / $19{,}93\%$).</li><li>Latihan (7A): Bandingkan titik optimum $(2,\,2)$ dengan kandidat layak $(1,\,2)$. Kunci: nilai kandidat 26 (lebih rendah 8); sisa optimum (2; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 7A berada pada contoh kasus (kendala saling meniadakan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 6 dan mengantar ke Subbab 7.B; Sumber: Hillier & Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}7222;\,2{,}1111)$ pada 7A sebagai solusi akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi modul surya dan aki (kode 7B, plafon 18 dan 16).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk modul surya dan aki hingga optimum bulat (3, 2) bernilai 53.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (9; 13) bagi modul surya dan aki.</li><li>Dua kendala sumber daya ditulis $2x+5y\le 18$ serta $4x+1y\le 16$.</li><li>Evaluasi celah integritas menghasilkan selisih $6{,}8889$ ($13\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{7B}, y_{7B} \in \mathbb{Z}_{\ge 0}$ mencatat unit modul surya dan aki; vektor batas kanan $b_{7B}=(18,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=9x+13y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{7B}=53$; (4) Cek sisa (2; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7B): Model modul surya dan aki memberi titik LP $(3{,}4444;\,2{,}2222)\Rightarrow 59{,}8889$ dan optimum bulat $(3,\,2)\Rightarrow 53$ (celah $6{,}8889$ / $13\%$).</li><li>Latihan (7B): Bandingkan titik optimum $(3,\,2)$ dengan kandidat layak $(2,\,2)$. Kunci: nilai kandidat 44 (lebih rendah 9); sisa optimum (2; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 7B berada pada memeriksa hasil (kendala saling meniadakan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.A dan mengantar ke Subbab 7.C; Sumber: Hillier & Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}4444;\,2{,}2222)$ pada 7B sebagai solusi akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi modul surya dan aki (kode 7C, plafon 20 dan 19).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk modul surya dan aki hingga optimum bulat (4, 2) bernilai 62.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (10; 11) bagi modul surya dan aki.</li><li>Dua kendala sumber daya ditulis $2x+5y\le 20$ serta $4x+1y\le 19$.</li><li>Evaluasi celah integritas menghasilkan selisih $5{,}3333$ ($8{,}6\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{7C}, y_{7C} \in \mathbb{Z}_{\ge 0}$ mencatat unit modul surya dan aki; vektor batas kanan $b_{7C}=(20,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=10x+11y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{7C}=62$; (4) Cek sisa (2; 1).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7C): Model modul surya dan aki memberi titik LP $(4{,}1667;\,2{,}3333)\Rightarrow 67{,}3333$ dan optimum bulat $(4,\,2)\Rightarrow 62$ (celah $5{,}3333$ / $8{,}6\%$).</li><li>Latihan (7C): Bandingkan titik optimum $(4,\,2)$ dengan kandidat layak $(3,\,2)$. Kunci: nilai kandidat 52 (lebih rendah 10); sisa optimum (2; 1).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 7C berada pada menyimpulkan (kendala saling meniadakan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.B dan mengantar ke Subbab 7.D; Sumber: Hillier & Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}1667;\,2{,}3333)$ pada 7C sebagai solusi akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Membahas mencatat hasil pada studi modul surya dan aki (kode 7D, plafon 22 dan 22).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan mencatat hasil untuk modul surya dan aki hingga optimum bulat (5, 2) bernilai 85.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (11; 15) bagi modul surya dan aki.</li><li>Dua kendala sumber daya ditulis $2x+5y\le 22$ serta $4x+1y\le 22$.</li><li>Evaluasi celah integritas menghasilkan selisih $5{,}4444$ ($6{,}41\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{7D}, y_{7D} \in \mathbb{Z}_{\ge 0}$ mencatat unit modul surya dan aki; vektor batas kanan $b_{7D}=(22,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=11x+15y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{7D}=85$; (4) Cek sisa (2; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7D): Model modul surya dan aki memberi titik LP $(4{,}8889;\,2{,}4444)\Rightarrow 90{,}4444$ dan optimum bulat $(5,\,2)\Rightarrow 85$ (celah $5{,}4444$ / $6{,}41\%$).</li><li>Latihan (7D): Bandingkan titik optimum $(5,\,2)$ dengan kandidat layak $(4,\,2)$. Kunci: nilai kandidat 74 (lebih rendah 11); sisa optimum (2; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 7D berada pada mencatat hasil (kendala saling meniadakan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.C dan mengantar ke Subbab 7.E; Sumber: Hillier & Lieberman (2021), Bab 12 (kendala eksklusif).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}8889;\,2{,}4444)$ pada 7D sebagai solusi akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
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

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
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
<p><strong>Brief:</strong> Membahas peubah biner sebagai saklar pada studi rak arsip dan lemari (kode 8A, plafon 15 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan peubah biner sebagai saklar untuk rak arsip dan lemari hingga optimum bulat (3, 1) bernilai 25.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 4) bagi rak arsip dan lemari.</li><li>Dua kendala sumber daya ditulis $4x+2y\le 15$ serta $1x+3y\le 10$.</li><li>Evaluasi celah integritas menghasilkan selisih $2{,}5$ ($10\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{8A}, y_{8A} \in \mathbb{Z}_{\ge 0}$ mencatat unit rak arsip dan lemari; vektor batas kanan $b_{8A}=(15,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+4y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{8A}=25$; (4) Cek sisa (1; 4).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (8A): Model rak arsip dan lemari memberi titik LP $(2{,}5;\,2{,}5)\Rightarrow 27{,}5$ dan optimum bulat $(3,\,1)\Rightarrow 25$ (celah $2{,}5$ / $10\%$).</li><li>Latihan (8A): Bandingkan titik optimum $(3,\,1)$ dengan kandidat layak $(2,\,1)$. Kunci: nilai kandidat 18 (lebih rendah 7); sisa optimum (1; 4).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 8A berada pada peubah biner sebagai saklar (kendala syarat pengaktifan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 7 dan mengantar ke Subbab 8.B; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}5;\,2{,}5)$ pada 8A sebagai solusi akhir tanpa uji kelayakan rak arsip dan lemari.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Membahas contoh kasus pada studi rak arsip dan lemari (kode 8B, plafon 17 dan 13).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh kasus untuk rak arsip dan lemari hingga optimum bulat (1, 4) bernilai 40.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (8; 8) bagi rak arsip dan lemari.</li><li>Dua kendala sumber daya ditulis $4x+2y\le 17$ serta $1x+3y\le 13$.</li><li>Evaluasi celah integritas menghasilkan selisih $8$ ($20\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{8B}, y_{8B} \in \mathbb{Z}_{\ge 0}$ mencatat unit rak arsip dan lemari; vektor batas kanan $b_{8B}=(17,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=8x+8y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{8B}=40$; (4) Cek sisa (5; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (8B): Model rak arsip dan lemari memberi titik LP $(2{,}5;\,3{,}5)\Rightarrow 48$ dan optimum bulat $(1,\,4)\Rightarrow 40$ (celah $8$ / $20\%$).</li><li>Latihan (8B): Bandingkan titik optimum $(1,\,4)$ dengan kandidat layak $(0,\,4)$. Kunci: nilai kandidat 32 (lebih rendah 8); sisa optimum (5; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 8B berada pada contoh kasus (kendala syarat pengaktifan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.A dan mengantar ke Subbab 8.C; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}5;\,3{,}5)$ pada 8B sebagai solusi akhir tanpa uji kelayakan rak arsip dan lemari.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Subbab ini menguji hasil model rak arsip dan lemari pada 8C dengan memastikan kelayakan terhadap kedua batas sumber daya dan syarat jumlah unit bulat.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa solusi rak arsip dan lemari, membedakan optimum relaksasi linear dari optimum bulat, serta memverifikasi bahwa solusi bulat terbaik adalah (3, 3) dengan nilai objektif 45.</p>
<h4>Poin bahasan</h4>
<ul><li>Nilai kontribusi tiap unit rak arsip dan lemari berturut-turut adalah 9 dan 6, sehingga fungsi objektifnya memaksimumkan $9x+6y$.</li><li>Batas sumber daya dinyatakan oleh $4x+2y\le 19$ dan $x+3y\le 16$.</li><li>Nilai relaksasi linear melampaui optimum bulat sebesar 4,5; jika dihitung relatif terhadap nilai optimum bulat 45, celah tersebut adalah 10%.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{8C},y_{8C}\in\mathbb{Z}_{\ge 0}$ menyatakan jumlah rak arsip dan lemari. Vektor batas kanan kedua kendala adalah $b_{8C}=(19,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Formulasikan $\max Z=9x+6y$ dengan kendala $4x+2y\le19$, $x+3y\le16$, dan $x,y\in\mathbb{Z}_{\ge0}$. Relaksasi tanpa syarat bulat memiliki titik optimum $(2{,}5;\,4{,}5)$ dengan $Z=49{,}5$. Setelah syarat bulat diterapkan, optimum adalah $(3,3)$ dengan $Z^*_{8C}=45$. Pada titik ini, sisa kapasitas kedua sumber daya berturut-turut $19-(4\cdot3+2\cdot3)=1$ dan $16-(3+3\cdot3)=4$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh 8C: Titik relaksasi $(2{,}5;\,4{,}5)$ menghasilkan nilai 49,5, tetapi tidak memenuhi syarat jumlah unit bulat. Solusi bulat $(3,3)$ bernilai 45; selisih nilainya 4,5 atau 10% dari optimum bulat.</li><li>Latihan 8C: Bandingkan $(3,3)$ dengan kandidat layak $(2,3)$. Nilai kandidat adalah $9\cdot2+6\cdot3=36$, yakni 9 lebih rendah; sisa kapasitas pada optimum $(3,3)$ adalah $(1,4)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan 8C terbatas pada pemeriksaan solusi dalam model kendala syarat pengaktifan. Formulasi nonlinier berada di luar cakupan dan dibahas dalam Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.B dan mengantar ke Subbab 8.D; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik relaksasi $(2{,}5;\,4{,}5)$ sebagai solusi akhir tanpa memeriksa syarat integritas. Titik itu memenuhi batas sumber daya, tetapi bukan solusi yang layak ketika jumlah rak arsip dan lemari harus berupa bilangan bulat.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Subbab ini merangkum analisis produksi rak arsip dan lemari dengan batas sumber daya 21 dan 19, lalu membandingkan hasil kontinu dengan solusi yang memenuhi syarat bilangan bulat.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai solusi model rak arsip dan lemari setelah syarat keutuhan unit diterapkan, termasuk mengenali solusi optimal bernilai 70, yang salah satunya dicapai pada pasangan (1, 6).</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap unit rak arsip maupun lemari menyumbang 10 pada fungsi objektif.</li><li>Batas penggunaan sumber daya dinyatakan oleh $4x+2y\le 21$ dan $x+3y\le 19$.</li><li>Selisih nilai optimum kontinu dan bulat adalah 10, atau 14,29% jika dihitung terhadap nilai optimum bulat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel $x_{8D},y_{8D}\in\mathbb{Z}_{\ge 0}$ menyatakan jumlah rak arsip dan lemari. Batas kanan kendala dirangkum dalam $b_{8D}=(21,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Maksimalkan $Z=10x+10y$ dengan kedua kendala sumber daya tersebut. Relaksasi kontinu mencapai $(2{,}5;\,5{,}5)$ dengan $Z=80$. Setelah nilai variabel dibatasi pada bilangan bulat tak negatif, solusi optimal bernilai $Z^*_{8D}=70$; pasangan $(1,6)$ merupakan salah satu pencapainya. Pada pasangan ini, sisa kapasitas masing-masing sumber daya adalah $(5,0)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (8D): Titik relaksasi $(2{,}5;\,5{,}5)$ menghasilkan nilai 80, tetapi jumlah unit pecahan tidak memenuhi syarat integritas. Pasangan bulat $(1,6)$ layak dan bernilai 70; selisih kedua nilai itu 10 atau 14,29% dari 70.</li><li>Latihan (8D): Bandingkan $(1,6)$ dengan kandidat layak $(0,6)$. Kunci: kandidat bernilai 60, lebih rendah 10; pada $(1,6)$, sisa kapasitas adalah $(5,0)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan 8D dibatasi pada penarikan kesimpulan untuk kendala syarat pengaktifan. Formulasi nonlinier dibahas dalam Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.C dan mengantar ke Subbab 8.E; Sumber: Wolsey (2020), Bab 1 (aktivasi biaya tetap Big-M).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap $(2{,}5;\,5{,}5)$ sebagai jawaban akhir tanpa memeriksa bahwa jumlah rak arsip dan lemari harus berupa bilangan bulat tak negatif.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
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
<p><strong>Brief:</strong> Membahas contoh kasus pada studi tenda posko dan meja (kode 9A, plafon 19 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh kasus untuk tenda posko dan meja hingga optimum bulat (3, 2) bernilai 32.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (6; 7) bagi tenda posko dan meja.</li><li>Dua kendala sumber daya ditulis $3x+5y\le 19$ serta $2x+2y\le 10$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{9A}, y_{9A} \in \mathbb{Z}_{\ge 0}$ mencatat unit tenda posko dan meja; vektor batas kanan $b_{9A}=(19,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=6x+7y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{9A}=32$; (4) Cek sisa (0; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9A): Model tenda posko dan meja memberi titik LP $(3;\,2)\Rightarrow 32$ dan optimum bulat $(3,\,2)\Rightarrow 32$ (celah $0$ / $0\%$).</li><li>Latihan (9A): Bandingkan titik optimum $(3,\,2)$ dengan kandidat layak $(2,\,2)$. Kunci: nilai kandidat 26 (lebih rendah 6); sisa optimum (0; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 9A berada pada contoh kasus (kendala urutan pemilihan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 8 dan mengantar ke Subbab 9.B; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(3,\,2)$ pada 9A menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi tenda posko dan meja (kode 9B, plafon 21 dan 13).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk tenda posko dan meja hingga optimum bulat (2, 3) bernilai 47.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 11) bagi tenda posko dan meja.</li><li>Dua kendala sumber daya ditulis $3x+5y\le 21$ serta $2x+2y\le 13$.</li><li>Evaluasi celah integritas menghasilkan selisih $1{,}5$ ($3{,}19\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{9B}, y_{9B} \in \mathbb{Z}_{\ge 0}$ mencatat unit tenda posko dan meja; vektor batas kanan $b_{9B}=(21,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+11y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{9B}=47$; (4) Cek sisa (0; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9B): Model tenda posko dan meja memberi titik LP $(5{,}75;\,0{,}75)\Rightarrow 48{,}5$ dan optimum bulat $(2,\,3)\Rightarrow 47$ (celah $1{,}5$ / $3{,}19\%$).</li><li>Latihan (9B): Bandingkan titik optimum $(2,\,3)$ dengan kandidat layak $(1,\,3)$. Kunci: nilai kandidat 40 (lebih rendah 7); sisa optimum (0; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 9B berada pada memeriksa hasil (kendala urutan pemilihan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.A dan mengantar ke Subbab 9.C; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(5{,}75;\,0{,}75)$ pada 9B sebagai solusi akhir tanpa uji kelayakan tenda posko dan meja.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi tenda posko dan meja (kode 9C, plafon 23 dan 16).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk tenda posko dan meja hingga optimum bulat (6, 1) bernilai 57.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (8; 9) bagi tenda posko dan meja.</li><li>Dua kendala sumber daya ditulis $3x+5y\le 23$ serta $2x+2y\le 16$.</li><li>Evaluasi celah integritas menghasilkan selisih $4{,}3333$ ($7{,}6\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{9C}, y_{9C} \in \mathbb{Z}_{\ge 0}$ mencatat unit tenda posko dan meja; vektor batas kanan $b_{9C}=(23,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=8x+9y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{9C}=57$; (4) Cek sisa (0; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9C): Model tenda posko dan meja memberi titik LP $(7{,}6667;\,0)\Rightarrow 61{,}3333$ dan optimum bulat $(6,\,1)\Rightarrow 57$ (celah $4{,}3333$ / $7{,}6\%$).</li><li>Latihan (9C): Bandingkan titik optimum $(6,\,1)$ dengan kandidat layak $(5,\,1)$. Kunci: nilai kandidat 49 (lebih rendah 8); sisa optimum (0; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 9C berada pada menyimpulkan (kendala urutan pemilihan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.B dan mengantar ke Subbab 9.D; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(7{,}6667;\,0)$ pada 9C sebagai solusi akhir tanpa uji kelayakan tenda posko dan meja.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Membahas mencatat hasil pada studi tenda posko dan meja (kode 9D, plafon 25 dan 19).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan mencatat hasil untuk tenda posko dan meja hingga optimum bulat (8, 0) bernilai 72.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (9; 13) bagi tenda posko dan meja.</li><li>Dua kendala sumber daya ditulis $3x+5y\le 25$ serta $2x+2y\le 19$.</li><li>Evaluasi celah integritas menghasilkan selisih $3$ ($4{,}17\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{9D}, y_{9D} \in \mathbb{Z}_{\ge 0}$ mencatat unit tenda posko dan meja; vektor batas kanan $b_{9D}=(25,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=9x+13y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{9D}=72$; (4) Cek sisa (1; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9D): Model tenda posko dan meja memberi titik LP $(8{,}3333;\,0)\Rightarrow 75$ dan optimum bulat $(8,\,0)\Rightarrow 72$ (celah $3$ / $4{,}17\%$).</li><li>Latihan (9D): Bandingkan titik optimum $(8,\,0)$ dengan kandidat layak $(7,\,0)$. Kunci: nilai kandidat 63 (lebih rendah 9); sisa optimum (1; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 9D berada pada mencatat hasil (kendala urutan pemilihan); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.C dan mengantar ke Subbab 9.E; Sumber: Winston (2004), Bab 9 (kendala prasyarat logis).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(8{,}3333;\,0)$ pada 9D sebagai solusi akhir tanpa uji kelayakan tenda posko dan meja.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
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
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi portofolio proyek TI (kode 10B, plafon 10 dan 20).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk portofolio proyek TI hingga optimum bulat (0, 5) bernilai 60.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (6; 12) bagi portofolio proyek TI.</li><li>Dua kendala sumber daya ditulis $2x+1y\le 10$ serta $3x+4y\le 20$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{10B}, y_{10B} \in \mathbb{Z}_{\ge 0}$ mencatat unit portofolio proyek TI; vektor batas kanan $b_{10B}=(10,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=6x+12y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{10B}=60$; (4) Cek sisa (5; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10B): Model portofolio proyek TI memberi titik LP $(0;\,5)\Rightarrow 60$ dan optimum bulat $(0,\,5)\Rightarrow 60$ (celah $0$ / $0\%$).</li><li>Latihan (10B): Bandingkan titik optimum $(0,\,5)$ dengan kandidat layak $(0,\,4)$. Kunci: nilai kandidat 48 (lebih rendah 12); sisa optimum (5; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 10B berada pada memeriksa hasil (model pemilihan proyek terbatas anggaran); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.A dan mengantar ke Subbab 10.C; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(0,\,5)$ pada 10B menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membahas menyimpulkan pada studi portofolio proyek TI (kode 10C, plafon 12 dan 23).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyimpulkan untuk portofolio proyek TI hingga optimum bulat (1, 5) bernilai 57.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 10) bagi portofolio proyek TI.</li><li>Dua kendala sumber daya ditulis $2x+1y\le 12$ serta $3x+4y\le 23$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}5$ ($0{,}88\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{10C}, y_{10C} \in \mathbb{Z}_{\ge 0}$ mencatat unit portofolio proyek TI; vektor batas kanan $b_{10C}=(12,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+10y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{10C}=57$; (4) Cek sisa (5; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10C): Model portofolio proyek TI memberi titik LP $(0;\,5{,}75)\Rightarrow 57{,}5$ dan optimum bulat $(1,\,5)\Rightarrow 57$ (celah $0{,}5$ / $0{,}88\%$).</li><li>Latihan (10C): Bandingkan titik optimum $(1,\,5)$ dengan kandidat layak $(0,\,5)$. Kunci: nilai kandidat 50 (lebih rendah 7); sisa optimum (5; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 10C berada pada menyimpulkan (model pemilihan proyek terbatas anggaran); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.B dan mengantar ke Subbab 10.D; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(0;\,5{,}75)$ pada 10C sebagai solusi akhir tanpa uji kelayakan portofolio proyek TI.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Subbab 10.D mencatat hasil model portofolio proyek TI berkode 10D dengan batas sumber daya 14 dan 26, termasuk perbandingan solusi relaksasi dan solusi bulat.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan dan melaporkan solusi bulat terbaik untuk portofolio proyek TI, yaitu $(x,y)=(2,5)$ dengan nilai objektif 86.</p>
<h4>Poin bahasan</h4>
<ul><li>Kontribusi objektif setiap unit proyek dinyatakan dengan koefisien 8 untuk $x$ dan 14 untuk $y$.</li><li>Pemakaian sumber daya dibatasi oleh $2x+y\le 14$ dan $3x+4y\le 26$.</li><li>Selisih nilai relaksasi linear dan solusi bulat adalah 5, setara dengan sekitar 5,81% dari nilai solusi bulat.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel $x_{10D},y_{10D}\in\mathbb{Z}_{\ge 0}$ menyatakan jumlah unit proyek dalam portofolio TI. Batas sumber daya ditulis sebagai vektor $b_{10D}=(14,26)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Formulasikan $\max Z=8x+14y$ dengan kendala $2x+y\le14$, $3x+4y\le26$, serta $x,y\in\mathbb{Z}_{\ge0}$. Tentukan titik optimum relaksasi linear, lalu bandingkan kandidat yang memenuhi syarat bilangan bulat untuk memperoleh $Z^*_{10D}=86$ pada $(2,5)$. Selisih nilai terhadap relaksasi adalah $91-86=5$; jika dibagi nilai bulat 86, persentasenya sekitar $5{,}81\%$. Sisa sumber daya pada solusi optimum ialah $(5,0)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh 10D: Relaksasi linear mencapai $(0;6{,}5)$ dengan nilai 91, sedangkan solusi bulat terbaik adalah $(2,5)$ dengan nilai 86. Selisihnya 5 atau sekitar $5{,}81\%$ jika dinormalisasi terhadap nilai bulat.</li><li>Latihan 10D: Bandingkan solusi optimum $(2,5)$ dengan kandidat layak $(1,5)$. Nilai kandidat adalah 78, lebih rendah 8; sisa sumber daya pada solusi optimum adalah $(5,0)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan 10D terbatas pada pencatatan hasil model pemilihan proyek dengan anggaran terbatas. Model nonlinier berada di luar cakupan dan dibahas dalam Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.C dan mengantar ke Subbab 10.E; Sumber: Nemhauser & Wolsey (1999), Bab I.1 (model ransel biner 0-1).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik pecahan $(0;6{,}5)$ sebagai pilihan portofolio akhir, padahal jumlah proyek harus bulat dan titik tersebut tidak memenuhi syarat integritas.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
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

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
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
<p><strong>Brief:</strong> Membahas kolom simpul pada studi pompa irigasi dan pipa (kode 11A, plafon 21 dan 9).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan kolom simpul untuk pompa irigasi dan pipa hingga optimum bulat (3, 2) bernilai 37.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (9; 5) bagi pompa irigasi dan pipa.</li><li>Dua kendala sumber daya ditulis $5x+3y\le 21$ serta $1x+2y\le 9$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}8$ ($2{,}16\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{11A}, y_{11A} \in \mathbb{Z}_{\ge 0}$ mencatat unit pompa irigasi dan pipa; vektor batas kanan $b_{11A}=(21,9)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=9x+5y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{11A}=37$; (4) Cek sisa (0; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11A): Model pompa irigasi dan pipa memberi titik LP $(4{,}2;\,0)\Rightarrow 37{,}8$ dan optimum bulat $(3,\,2)\Rightarrow 37$ (celah $0{,}8$ / $2{,}16\%$).</li><li>Latihan (11A): Bandingkan titik optimum $(3,\,2)$ dengan kandidat layak $(2,\,2)$. Kunci: nilai kandidat 28 (lebih rendah 9); sisa optimum (0; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 11A berada pada kolom simpul (tabel cabang dan batas); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 10 dan mengantar ke Subbab 11.B; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}2;\,0)$ pada 11A sebagai solusi akhir tanpa uji kelayakan pompa irigasi dan pipa.</p>
</details>

<details><summary><h3>B. Kolom batas</h3></summary>
<p><strong>Brief:</strong> Membahas kolom batas pada studi pompa irigasi dan pipa (kode 11B, plafon 23 dan 12).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan kolom batas untuk pompa irigasi dan pipa hingga optimum bulat (2, 4) bernilai 56.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (10; 9) bagi pompa irigasi dan pipa.</li><li>Dua kendala sumber daya ditulis $5x+3y\le 23$ serta $1x+2y\le 12$.</li><li>Evaluasi celah integritas menghasilkan selisih $5{,}8571$ ($10{,}46\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{11B}, y_{11B} \in \mathbb{Z}_{\ge 0}$ mencatat unit pompa irigasi dan pipa; vektor batas kanan $b_{11B}=(23,12)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=10x+9y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{11B}=56$; (4) Cek sisa (1; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11B): Model pompa irigasi dan pipa memberi titik LP $(1{,}4286;\,5{,}2857)\Rightarrow 61{,}8571$ dan optimum bulat $(2,\,4)\Rightarrow 56$ (celah $5{,}8571$ / $10{,}46\%$).</li><li>Latihan (11B): Bandingkan titik optimum $(2,\,4)$ dengan kandidat layak $(1,\,4)$. Kunci: nilai kandidat 46 (lebih rendah 10); sisa optimum (1; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 11B berada pada kolom batas (tabel cabang dan batas); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.A dan mengantar ke Subbab 11.C; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(1{,}4286;\,5{,}2857)$ pada 11B sebagai solusi akhir tanpa uji kelayakan pompa irigasi dan pipa.</p>
</details>

<details><summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Brief:</strong> Membahas contoh pengisian pada studi pompa irigasi dan pipa (kode 11C, plafon 25 dan 15).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan contoh pengisian untuk pompa irigasi dan pipa hingga optimum bulat (2, 5) bernilai 57.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (11; 7) bagi pompa irigasi dan pipa.</li><li>Dua kendala sumber daya ditulis $5x+3y\le 25$ serta $1x+2y\le 15$.</li><li>Evaluasi celah integritas menghasilkan selisih $0{,}8571$ ($1{,}5\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{11C}, y_{11C} \in \mathbb{Z}_{\ge 0}$ mencatat unit pompa irigasi dan pipa; vektor batas kanan $b_{11C}=(25,15)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=11x+7y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{11C}=57$; (4) Cek sisa (0; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11C): Model pompa irigasi dan pipa memberi titik LP $(0{,}7143;\,7{,}1429)\Rightarrow 57{,}8571$ dan optimum bulat $(2,\,5)\Rightarrow 57$ (celah $0{,}8571$ / $1{,}5\%$).</li><li>Latihan (11C): Bandingkan titik optimum $(2,\,5)$ dengan kandidat layak $(1,\,5)$. Kunci: nilai kandidat 46 (lebih rendah 11); sisa optimum (0; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 11C berada pada contoh pengisian (tabel cabang dan batas); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.B dan mengantar ke Subbab 11.D; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(0{,}7143;\,7{,}1429)$ pada 11C sebagai solusi akhir tanpa uji kelayakan pompa irigasi dan pipa.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa hasil pada studi pompa irigasi dan pipa (kode 11D, plafon 27 dan 18).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa hasil untuk pompa irigasi dan pipa hingga optimum bulat (0, 9) bernilai 99.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (12; 11) bagi pompa irigasi dan pipa.</li><li>Dua kendala sumber daya ditulis $5x+3y\le 27$ serta $1x+2y\le 18$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{11D}, y_{11D} \in \mathbb{Z}_{\ge 0}$ mencatat unit pompa irigasi dan pipa; vektor batas kanan $b_{11D}=(27,18)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=12x+11y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{11D}=99$; (4) Cek sisa (0; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11D): Model pompa irigasi dan pipa memberi titik LP $(0;\,9)\Rightarrow 99$ dan optimum bulat $(0,\,9)\Rightarrow 99$ (celah $0$ / $0\%$).</li><li>Latihan (11D): Bandingkan titik optimum $(0,\,9)$ dengan kandidat layak $(0,\,8)$. Kunci: nilai kandidat 88 (lebih rendah 11); sisa optimum (0; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 11D berada pada memeriksa hasil (tabel cabang dan batas); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.C dan mengantar ke Subbab 11.E; Sumber: Land & Doig (1960); Taha (2017), Bab 9 (tabel iterasi cabang-batas).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(0,\,9)$ pada 11D menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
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
<p><strong>Brief:</strong> Membahas membulatkan tanpa memeriksa kendala pada studi kotak obat dan tandu (kode 12A, plafon 13 dan 18).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan membulatkan tanpa memeriksa kendala untuk kotak obat dan tandu hingga optimum bulat (1, 3) bernilai 24.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (3; 7) bagi kotak obat dan tandu.</li><li>Dua kendala sumber daya ditulis $1x+4y\le 13$ serta $4x+3y\le 18$.</li><li>Evaluasi celah integritas menghasilkan selisih $1{,}9231$ ($8{,}01\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{12A}, y_{12A} \in \mathbb{Z}_{\ge 0}$ mencatat unit kotak obat dan tandu; vektor batas kanan $b_{12A}=(13,18)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=3x+7y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{12A}=24$; (4) Cek sisa (0; 5).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12A): Model kotak obat dan tandu memberi titik LP $(2{,}5385;\,2{,}6154)\Rightarrow 25{,}9231$ dan optimum bulat $(1,\,3)\Rightarrow 24$ (celah $1{,}9231$ / $8{,}01\%$).</li><li>Latihan (12A): Bandingkan titik optimum $(1,\,3)$ dengan kandidat layak $(0,\,3)$. Kunci: nilai kandidat 21 (lebih rendah 3); sisa optimum (0; 5).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 12A berada pada membulatkan tanpa memeriksa kendala (kesalahan umum pemrograman integer); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 11 dan mengantar ke Subbab 12.B; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}5385;\,2{,}6154)$ pada 12A sebagai solusi akhir tanpa uji kelayakan kotak obat dan tandu.</p>
</details>

<details><summary><h3>B. Salah tanda kendala biner</h3></summary>
<p><strong>Brief:</strong> Membahas salah tanda kendala biner pada studi kotak obat dan tandu (kode 12B, plafon 15 dan 21).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan salah tanda kendala biner untuk kotak obat dan tandu hingga optimum bulat (3, 3) bernilai 45.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (4; 11) bagi kotak obat dan tandu.</li><li>Dua kendala sumber daya ditulis $1x+4y\le 15$ serta $4x+3y\le 21$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{12B}, y_{12B} \in \mathbb{Z}_{\ge 0}$ mencatat unit kotak obat dan tandu; vektor batas kanan $b_{12B}=(15,21)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=4x+11y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{12B}=45$; (4) Cek sisa (0; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12B): Model kotak obat dan tandu memberi titik LP $(3;\,3)\Rightarrow 45$ dan optimum bulat $(3,\,3)\Rightarrow 45$ (celah $0$ / $0\%$).</li><li>Latihan (12B): Bandingkan titik optimum $(3,\,3)$ dengan kandidat layak $(2,\,3)$. Kunci: nilai kandidat 41 (lebih rendah 4); sisa optimum (0; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 12B berada pada salah tanda kendala biner (kesalahan umum pemrograman integer); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.A dan mengantar ke Subbab 12.C; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(3,\,3)$ pada 12B menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>C. Salah memilih simpul</h3></summary>
<p><strong>Brief:</strong> Membahas salah memilih simpul pada studi kotak obat dan tandu (kode 12C, plafon 17 dan 24).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan salah memilih simpul untuk kotak obat dan tandu hingga optimum bulat (3, 3) bernilai 42.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (5; 9) bagi kotak obat dan tandu.</li><li>Dua kendala sumber daya ditulis $1x+4y\le 17$ serta $4x+3y\le 24$.</li><li>Evaluasi celah integritas menghasilkan selisih $5{,}7692$ ($13{,}74\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{12C}, y_{12C} \in \mathbb{Z}_{\ge 0}$ mencatat unit kotak obat dan tandu; vektor batas kanan $b_{12C}=(17,24)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=5x+9y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{12C}=42$; (4) Cek sisa (2; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12C): Model kotak obat dan tandu memberi titik LP $(3{,}4615;\,3{,}3846)\Rightarrow 47{,}7692$ dan optimum bulat $(3,\,3)\Rightarrow 42$ (celah $5{,}7692$ / $13{,}74\%$).</li><li>Latihan (12C): Bandingkan titik optimum $(3,\,3)$ dengan kandidat layak $(2,\,3)$. Kunci: nilai kandidat 37 (lebih rendah 5); sisa optimum (2; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 12C berada pada salah memilih simpul (kesalahan umum pemrograman integer); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.B dan mengantar ke Subbab 12.D; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}4615;\,3{,}3846)$ pada 12C sebagai solusi akhir tanpa uji kelayakan kotak obat dan tandu.</p>
</details>

<details><summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Brief:</strong> Membahas cara memperbaiki pada studi kotak obat dan tandu (kode 12D, plafon 19 dan 27).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan cara memperbaiki untuk kotak obat dan tandu hingga optimum bulat (3, 4) bernilai 70.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (6; 13) bagi kotak obat dan tandu.</li><li>Dua kendala sumber daya ditulis $1x+4y\le 19$ serta $4x+3y\le 27$.</li><li>Evaluasi celah integritas menghasilkan selisih $2{,}5385$ ($3{,}63\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{12D}, y_{12D} \in \mathbb{Z}_{\ge 0}$ mencatat unit kotak obat dan tandu; vektor batas kanan $b_{12D}=(19,27)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=6x+13y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{12D}=70$; (4) Cek sisa (0; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12D): Model kotak obat dan tandu memberi titik LP $(3{,}9231;\,3{,}7692)\Rightarrow 72{,}5385$ dan optimum bulat $(3,\,4)\Rightarrow 70$ (celah $2{,}5385$ / $3{,}63\%$).</li><li>Latihan (12D): Bandingkan titik optimum $(3,\,4)$ dengan kandidat layak $(2,\,4)$. Kunci: nilai kandidat 64 (lebih rendah 6); sisa optimum (0; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 12D berada pada cara memperbaiki (kesalahan umum pemrograman integer); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.C dan mengantar ke Subbab 12.E; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}9231;\,3{,}7692)$ pada 12D sebagai solusi akhir tanpa uji kelayakan kotak obat dan tandu.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Membahas mencatat hasil pada studi kotak obat dan tandu (kode 12E, plafon 21 dan 30).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan mencatat hasil untuk kotak obat dan tandu hingga optimum bulat (4, 4) bernilai 72.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (7; 11) bagi kotak obat dan tandu.</li><li>Dua kendala sumber daya ditulis $1x+4y\le 21$ serta $4x+3y\le 30$.</li><li>Evaluasi celah integritas menghasilkan selisih $4{,}3846$ ($6{,}09\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{12E}, y_{12E} \in \mathbb{Z}_{\ge 0}$ mencatat unit kotak obat dan tandu; vektor batas kanan $b_{12E}=(21,30)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=7x+11y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{12E}=72$; (4) Cek sisa (1; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12E): Model kotak obat dan tandu memberi titik LP $(4{,}3846;\,4{,}1538)\Rightarrow 76{,}3846$ dan optimum bulat $(4,\,4)\Rightarrow 72$ (celah $4{,}3846$ / $6{,}09\%$).</li><li>Latihan (12E): Bandingkan titik optimum $(4,\,4)$ dengan kandidat layak $(3,\,4)$. Kunci: nilai kandidat 65 (lebih rendah 7); sisa optimum (1; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 12E berada pada mencatat hasil (kesalahan umum pemrograman integer); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.D dan mengantar ke Bab 13; Sumber: Taha (2017), Bab 9 (diagnosis kesalahan IP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}3846;\,4{,}1538)$ pada 12E sebagai solusi akhir tanpa uji kelayakan kotak obat dan tandu.</p>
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

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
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

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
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
<p><strong>Brief:</strong> Membahas soal dua pilihan pada studi server rak dan switch (kode 14A, plafon 19 dan 9).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan soal dua pilihan untuk server rak dan switch hingga optimum bulat (4, 1) bernilai 46.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (10; 6) bagi server rak dan switch.</li><li>Dua kendala sumber daya ditulis $4x+3y\le 19$ serta $1x+2y\le 9$.</li><li>Evaluasi celah integritas menghasilkan selisih $1{,}5$ ($3{,}26\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{14A}, y_{14A} \in \mathbb{Z}_{\ge 0}$ mencatat unit server rak dan switch; vektor batas kanan $b_{14A}=(19,9)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=10x+6y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{14A}=46$; (4) Cek sisa (0; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14A): Model server rak dan switch memberi titik LP $(4{,}75;\,0)\Rightarrow 47{,}5$ dan optimum bulat $(4,\,1)\Rightarrow 46$ (celah $1{,}5$ / $3{,}26\%$).</li><li>Latihan (14A): Bandingkan titik optimum $(4,\,1)$ dengan kandidat layak $(3,\,1)$. Kunci: nilai kandidat 36 (lebih rendah 10); sisa optimum (0; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 14A berada pada soal dua pilihan (latihan peubah biner); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 13 dan mengantar ke Subbab 14.B; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(4{,}75;\,0)$ pada 14A sebagai solusi akhir tanpa uji kelayakan server rak dan switch.</p>
</details>

<details><summary><h3>B. Soal empat pilihan</h3></summary>
<p><strong>Brief:</strong> Membahas soal empat pilihan pada studi server rak dan switch (kode 14B, plafon 21 dan 12).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan soal empat pilihan untuk server rak dan switch hingga optimum bulat (3, 3) bernilai 63.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (11; 10) bagi server rak dan switch.</li><li>Dua kendala sumber daya ditulis $4x+3y\le 21$ serta $1x+2y\le 12$.</li><li>Evaluasi celah integritas menghasilkan selisih $4{,}2$ ($6{,}67\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{14B}, y_{14B} \in \mathbb{Z}_{\ge 0}$ mencatat unit server rak dan switch; vektor batas kanan $b_{14B}=(21,12)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=11x+10y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{14B}=63$; (4) Cek sisa (0; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14B): Model server rak dan switch memberi titik LP $(1{,}2;\,5{,}4)\Rightarrow 67{,}2$ dan optimum bulat $(3,\,3)\Rightarrow 63$ (celah $4{,}2$ / $6{,}67\%$).</li><li>Latihan (14B): Bandingkan titik optimum $(3,\,3)$ dengan kandidat layak $(2,\,3)$. Kunci: nilai kandidat 52 (lebih rendah 11); sisa optimum (0; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 14B berada pada soal empat pilihan (latihan peubah biner); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.A dan mengantar ke Subbab 14.C; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(1{,}2;\,5{,}4)$ pada 14B sebagai solusi akhir tanpa uji kelayakan server rak dan switch.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Membahas soal campuran pada studi server rak dan switch (kode 14C, plafon 23 dan 15).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan soal campuran untuk server rak dan switch hingga optimum bulat (5, 1) bernilai 68.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (12; 8) bagi server rak dan switch.</li><li>Dua kendala sumber daya ditulis $4x+3y\le 23$ serta $1x+2y\le 15$.</li><li>Evaluasi celah integritas menghasilkan selisih $1$ ($1{,}47\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{14C}, y_{14C} \in \mathbb{Z}_{\ge 0}$ mencatat unit server rak dan switch; vektor batas kanan $b_{14C}=(23,15)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=12x+8y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{14C}=68$; (4) Cek sisa (0; 8).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14C): Model server rak dan switch memberi titik LP $(5{,}75;\,0)\Rightarrow 69$ dan optimum bulat $(5,\,1)\Rightarrow 68$ (celah $1$ / $1{,}47\%$).</li><li>Latihan (14C): Bandingkan titik optimum $(5,\,1)$ dengan kandidat layak $(4,\,1)$. Kunci: nilai kandidat 56 (lebih rendah 12); sisa optimum (0; 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 14C berada pada soal campuran (latihan peubah biner); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.B dan mengantar ke Subbab 14.D; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(5{,}75;\,0)$ pada 14C sebagai solusi akhir tanpa uji kelayakan server rak dan switch.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Membahas pembahasan pada studi server rak dan switch (kode 14D, plafon 25 dan 18).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan pembahasan untuk server rak dan switch hingga optimum bulat (1, 7) bernilai 97.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (13; 12) bagi server rak dan switch.</li><li>Dua kendala sumber daya ditulis $4x+3y\le 25$ serta $1x+2y\le 18$.</li><li>Evaluasi celah integritas menghasilkan selisih $3$ ($3{,}09\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{14D}, y_{14D} \in \mathbb{Z}_{\ge 0}$ mencatat unit server rak dan switch; vektor batas kanan $b_{14D}=(25,18)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=13x+12y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{14D}=97$; (4) Cek sisa (0; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14D): Model server rak dan switch memberi titik LP $(0;\,8{,}3333)\Rightarrow 100$ dan optimum bulat $(1,\,7)\Rightarrow 97$ (celah $3$ / $3{,}09\%$).</li><li>Latihan (14D): Bandingkan titik optimum $(1,\,7)$ dengan kandidat layak $(0,\,7)$. Kunci: nilai kandidat 84 (lebih rendah 13); sisa optimum (0; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 14D berada pada pembahasan (latihan peubah biner); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.C dan mengantar ke Subbab 14.E; Sumber: Wolsey (2020), Bab 1 (latihan peubah biner).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(0;\,8{,}3333)$ pada 14D sebagai solusi akhir tanpa uji kelayakan server rak dan switch.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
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

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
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

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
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
<p><strong>Brief:</strong> Membahas membaca soal pada studi lini perakitan A dan B (kode 17A, plafon 12 dan 17).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan membaca soal untuk lini perakitan A dan B hingga optimum bulat (3, 1) bernilai 41.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (11; 8) bagi lini perakitan A dan B.</li><li>Dua kendala sumber daya ditulis $2x+3y\le 12$ serta $5x+2y\le 17$.</li><li>Evaluasi celah integritas menghasilkan selisih $4{,}9091$ ($11{,}97\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{17A}, y_{17A} \in \mathbb{Z}_{\ge 0}$ mencatat unit lini perakitan A dan B; vektor batas kanan $b_{17A}=(12,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=11x+8y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{17A}=41$; (4) Cek sisa (3; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17A): Model lini perakitan A dan B memberi titik LP $(2{,}4545;\,2{,}3636)\Rightarrow 45{,}9091$ dan optimum bulat $(3,\,1)\Rightarrow 41$ (celah $4{,}9091$ / $11{,}97\%$).</li><li>Latihan (17A): Bandingkan titik optimum $(3,\,1)$ dengan kandidat layak $(2,\,1)$. Kunci: nilai kandidat 30 (lebih rendah 11); sisa optimum (3; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 17A berada pada membaca soal (gabungan bulat dan biner); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 16 dan mengantar ke Subbab 17.B; Sumber: Hillier & Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}4545;\,2{,}3636)$ pada 17A sebagai solusi akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

<details><summary><h3>B. Menyusun</h3></summary>
<p><strong>Brief:</strong> Membahas menyusun pada studi lini perakitan A dan B (kode 17B, plafon 14 dan 20).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyusun untuk lini perakitan A dan B hingga optimum bulat (1, 4) bernilai 60.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (12; 12) bagi lini perakitan A dan B.</li><li>Dua kendala sumber daya ditulis $2x+3y\le 14$ serta $5x+2y\le 20$.</li><li>Evaluasi celah integritas menghasilkan selisih $7{,}6364$ ($12{,}73\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{17B}, y_{17B} \in \mathbb{Z}_{\ge 0}$ mencatat unit lini perakitan A dan B; vektor batas kanan $b_{17B}=(14,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=12x+12y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{17B}=60$; (4) Cek sisa (0; 7).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17B): Model lini perakitan A dan B memberi titik LP $(2{,}9091;\,2{,}7273)\Rightarrow 67{,}6364$ dan optimum bulat $(1,\,4)\Rightarrow 60$ (celah $7{,}6364$ / $12{,}73\%$).</li><li>Latihan (17B): Bandingkan titik optimum $(1,\,4)$ dengan kandidat layak $(0,\,4)$. Kunci: nilai kandidat 48 (lebih rendah 12); sisa optimum (0; 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 17B berada pada menyusun (gabungan bulat dan biner); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.A dan mengantar ke Subbab 17.C; Sumber: Hillier & Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(2{,}9091;\,2{,}7273)$ pada 17B sebagai solusi akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

<details><summary><h3>C. Menyelesaikan</h3></summary>
<p><strong>Brief:</strong> Membahas menyelesaikan pada studi lini perakitan A dan B (kode 17C, plafon 16 dan 23).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyelesaikan untuk lini perakitan A dan B hingga optimum bulat (3, 3) bernilai 69.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (13; 10) bagi lini perakitan A dan B.</li><li>Dua kendala sumber daya ditulis $2x+3y\le 16$ serta $5x+2y\le 23$.</li><li>Evaluasi celah integritas menghasilkan selisih $5{,}6364$ ($8{,}17\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{17C}, y_{17C} \in \mathbb{Z}_{\ge 0}$ mencatat unit lini perakitan A dan B; vektor batas kanan $b_{17C}=(16,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=13x+10y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{17C}=69$; (4) Cek sisa (1; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17C): Model lini perakitan A dan B memberi titik LP $(3{,}3636;\,3{,}0909)\Rightarrow 74{,}6364$ dan optimum bulat $(3,\,3)\Rightarrow 69$ (celah $5{,}6364$ / $8{,}17\%$).</li><li>Latihan (17C): Bandingkan titik optimum $(3,\,3)$ dengan kandidat layak $(2,\,3)$. Kunci: nilai kandidat 56 (lebih rendah 13); sisa optimum (1; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 17C berada pada menyelesaikan (gabungan bulat dan biner); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.B dan mengantar ke Subbab 17.D; Sumber: Hillier & Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}3636;\,3{,}0909)$ pada 17C sebagai solusi akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

<details><summary><h3>D. Memeriksa</h3></summary>
<p><strong>Brief:</strong> Membahas memeriksa pada studi lini perakitan A dan B (kode 17D, plafon 18 dan 26).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan memeriksa untuk lini perakitan A dan B hingga optimum bulat (3, 4) bernilai 98.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (14; 14) bagi lini perakitan A dan B.</li><li>Dua kendala sumber daya ditulis $2x+3y\le 18$ serta $5x+2y\le 26$.</li><li>Evaluasi celah integritas menghasilkan selisih $3{,}8182$ ($3{,}9\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{17D}, y_{17D} \in \mathbb{Z}_{\ge 0}$ mencatat unit lini perakitan A dan B; vektor batas kanan $b_{17D}=(18,26)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=14x+14y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{17D}=98$; (4) Cek sisa (0; 3).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17D): Model lini perakitan A dan B memberi titik LP $(3{,}8182;\,3{,}4545)\Rightarrow 101{,}8182$ dan optimum bulat $(3,\,4)\Rightarrow 98$ (celah $3{,}8182$ / $3{,}9\%$).</li><li>Latihan (17D): Bandingkan titik optimum $(3,\,4)$ dengan kandidat layak $(2,\,4)$. Kunci: nilai kandidat 84 (lebih rendah 14); sisa optimum (0; 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 17D berada pada memeriksa (gabungan bulat dan biner); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.C dan mengantar ke Subbab 17.E; Sumber: Hillier & Lieberman (2021), Bab 12 (model integer campuran MILP).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}8182;\,3{,}4545)$ pada 17D sebagai solusi akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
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
<p><strong>Brief:</strong> Membahas membaca data pada studi calon gudang distribusi (kode 18A, plafon 8 dan 7).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan membaca data untuk calon gudang distribusi hingga optimum bulat (2, 3) bernilai 54.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (9; 12) bagi calon gudang distribusi.</li><li>Dua kendala sumber daya ditulis $1x+2y\le 8$ serta $2x+1y\le 7$.</li><li>Evaluasi celah integritas menghasilkan selisih $0$ ($0\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{18A}, y_{18A} \in \mathbb{Z}_{\ge 0}$ mencatat unit calon gudang distribusi; vektor batas kanan $b_{18A}=(8,7)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=9x+12y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{18A}=54$; (4) Cek sisa (0; 0).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18A): Model calon gudang distribusi memberi titik LP $(2;\,3)\Rightarrow 54$ dan optimum bulat $(2,\,3)\Rightarrow 54$ (celah $0$ / $0\%$).</li><li>Latihan (18A): Bandingkan titik optimum $(2,\,3)$ dengan kandidat layak $(1,\,3)$. Kunci: nilai kandidat 45 (lebih rendah 9); sisa optimum (0; 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 18A berada pada membaca data (kajian kasus pemilihan lokasi gudang); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Bab 17 dan mengantar ke Subbab 18.B; Sumber: Wolsey (2020), Bab 1; Winston (2004), Bab 9 (lokasi fasilitas gudang).</p>
<h4>Kesalahan umum</h4>
<p>Mengira titik LP yang kebetulan bulat $(2,\,3)$ pada 18A menjamin pembulatan selalu sah saat batas $b$ berubah.</p>
</details>

<details><summary><h3>B. Menyusun model biner</h3></summary>
<p><strong>Brief:</strong> Membahas menyusun model biner pada studi calon gudang distribusi (kode 18B, plafon 10 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan menyusun model biner untuk calon gudang distribusi hingga optimum bulat (2, 4) bernilai 84.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (10; 16) bagi calon gudang distribusi.</li><li>Dua kendala sumber daya ditulis $1x+2y\le 10$ serta $2x+1y\le 10$.</li><li>Evaluasi celah integritas menghasilkan selisih $2{,}6667$ ($3{,}17\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{18B}, y_{18B} \in \mathbb{Z}_{\ge 0}$ mencatat unit calon gudang distribusi; vektor batas kanan $b_{18B}=(10,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=10x+16y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{18B}=84$; (4) Cek sisa (0; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18B): Model calon gudang distribusi memberi titik LP $(3{,}3333;\,3{,}3333)\Rightarrow 86{,}6667$ dan optimum bulat $(2,\,4)\Rightarrow 84$ (celah $2{,}6667$ / $3{,}17\%$).</li><li>Latihan (18B): Bandingkan titik optimum $(2,\,4)$ dengan kandidat layak $(1,\,4)$. Kunci: nilai kandidat 74 (lebih rendah 10); sisa optimum (0; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 18B berada pada menyusun model biner (kajian kasus pemilihan lokasi gudang); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.A dan mengantar ke Subbab 18.C; Sumber: Wolsey (2020), Bab 1; Winston (2004), Bab 9 (lokasi fasilitas gudang).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(3{,}3333;\,3{,}3333)$ pada 18B sebagai solusi akhir tanpa uji kelayakan calon gudang distribusi.</p>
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
<p><strong>Brief:</strong> Membahas mencatat hasil pada studi calon gudang distribusi (kode 18E, plafon 16 dan 19).</p>
<h4>Tujuan</h4>
<p>Pembaca menyelesaikan mencatat hasil untuk calon gudang distribusi hingga optimum bulat (6, 5) bernilai 158.</p>
<h4>Poin bahasan</h4>
<ul><li>Koefisien kontribusi objektif ditetapkan (13; 16) bagi calon gudang distribusi.</li><li>Dua kendala sumber daya ditulis $1x+2y\le 16$ serta $2x+1y\le 19$.</li><li>Evaluasi celah integritas menghasilkan selisih $6{,}6667$ ($4{,}22\%$).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah $x_{18E}, y_{18E} \in \mathbb{Z}_{\ge 0}$ mencatat unit calon gudang distribusi; vektor batas kanan $b_{18E}=(16,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) Susun $\max Z=13x+16y$; (2) Hitung titik LP; (3) Terapkan syarat bulat hingga $Z^*_{18E}=158$; (4) Cek sisa (0; 2).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18E): Model calon gudang distribusi memberi titik LP $(7{,}3333;\,4{,}3333)\Rightarrow 164{,}6667$ dan optimum bulat $(6,\,5)\Rightarrow 158$ (celah $6{,}6667$ / $4{,}22\%$).</li><li>Latihan (18E): Bandingkan titik optimum $(6,\,5)$ dengan kandidat layak $(5,\,5)$. Kunci: nilai kandidat 145 (lebih rendah 13); sisa optimum (0; 2).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus 18E berada pada mencatat hasil (kajian kasus pemilihan lokasi gudang); model nonlinier dibahas pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.D dan mengantar ke Buku 22; Sumber: Wolsey (2020), Bab 1; Winston (2004), Bab 9 (lokasi fasilitas gudang).</p>
<h4>Kesalahan umum</h4>
<p>Memilih titik pecahan $(7{,}3333;\,4{,}3333)$ pada 18E sebagai solusi akhir tanpa uji kelayakan calon gudang distribusi.</p>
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

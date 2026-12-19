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
<p><strong>Brief:</strong> Menetapkan rumusan hasil harus utuh bagi unit traktor dan ekskavator (kode 1A, plafon 11 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 1A untuk unit traktor dan ekskavator berbatas (11, 10).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (4, 5) untuk unit traktor dan ekskavator.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 11$ dan $2x+3y\le 10$.</li><li>Pengecekan awal meninjau selisih 0{,}4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{1A}, y_{1A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi unit traktor dan ekskavator; plafon sumber daya ditandai $b_{1A}=(11,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{1A} = \max\{4x+5y \mid 3x+2y\le 11,\, 2x+3y\le 10,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 1.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1A): Kasus unit traktor dan ekskavator, $\max Z_{1A}=4x+5y$ dengan $3x+2y\le 11$ serta $2x+3y\le 10$. Optimum kontinu $(2{,}6;\,1{,}6)\Rightarrow 18{,}4$; bulat $(2,\,2)\Rightarrow 18$ (selisih $0{,}4$ / $2{,}22\%$).</li><li>Latihan (1A): Audit sisa sumber daya di $(2,\,2)$ dan uji $(1,\,2)$. Kunci: sisa (1; 0); nilai uji 14 (selisih 4).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 1A terbatas pada hasil harus utuh (gagasan peubah bilangan bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 1A dengan tahap lanjutan Bab 1; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 1A: memakai nilai pecahan $(2{,}6;\,1{,}6)$ sebagai keputusan akhir tanpa uji kelayakan unit traktor dan ekskavator.</p>
</details>

<details><summary><h3>B. Contoh jumlah bus</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi contoh jumlah bus pada unit traktor dan ekskavator berkontribusi (5; 9) di unit 2.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 39 serta optimum bulat 37.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (5, 9) untuk unit traktor dan ekskavator.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 13$ dan $2x+3y\le 13$.</li><li>Validasi angka meninjau selisih 2 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{1B}, y_{1B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi unit traktor dan ekskavator; plafon sumber daya ditandai $b_{1B}=(13,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{1B} = \max\{5x+9y \mid 3x+2y\le 13,\, 2x+3y\le 13,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 2.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1B): Kasus unit traktor dan ekskavator, $\max Z_{1B}=5x+9y$ dengan $3x+2y\le 13$ serta $2x+3y\le 13$. Optimum kontinu $(0;\,4{,}3333)\Rightarrow 39$; bulat $(2,\,3)\Rightarrow 37$ (selisih $2$ / $5{,}41\%$).</li><li>Latihan (1B): Audit sisa sumber daya di $(2,\,3)$ dan uji $(1,\,3)$. Kunci: sisa (1; 0); nilai uji 32 (selisih 5).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 1B terbatas pada contoh jumlah bus (gagasan peubah bilangan bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 1B dengan tahap lanjutan Bab 1; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 1B: memakai nilai pecahan $(0;\,4{,}3333)$ sebagai keputusan akhir tanpa uji kelayakan unit traktor dan ekskavator.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan memeriksa hasil untuk opsi unit traktor dan ekskavator hingga sisa (1; 0) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (15; 16).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (6, 7) untuk unit traktor dan ekskavator.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 15$ dan $2x+3y\le 16$.</li><li>Sisa kapasitas meninjau selisih 0{,}8 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{1C}, y_{1C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi unit traktor dan ekskavator; plafon sumber daya ditandai $b_{1C}=(15,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{1C} = \max\{6x+7y \mid 3x+2y\le 15,\, 2x+3y\le 16,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 3.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1C): Kasus unit traktor dan ekskavator, $\max Z_{1C}=6x+7y$ dengan $3x+2y\le 15$ serta $2x+3y\le 16$. Optimum kontinu $(2{,}6;\,3{,}6)\Rightarrow 40{,}8$; bulat $(2,\,4)\Rightarrow 40$ (selisih $0{,}8$ / $2\%$).</li><li>Latihan (1C): Audit sisa sumber daya di $(2,\,4)$ dan uji $(1,\,4)$. Kunci: sisa (1; 0); nilai uji 34 (selisih 6).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 1C terbatas pada memeriksa hasil (gagasan peubah bilangan bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 1C dengan tahap lanjutan Bab 1; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 1C: memakai nilai pecahan $(2{,}6;\,3{,}6)$ sebagai keputusan akhir tanpa uji kelayakan unit traktor dan ekskavator.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi menyimpulkan dari perbandingan kontinu 69{,}6667 vs bulat 69.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 0{,}6667 (0{,}97\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (7, 11) untuk unit traktor dan ekskavator.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 17$ dan $2x+3y\le 19$.</li><li>Ringkasan keputusan meninjau selisih 0{,}6667 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{1D}, y_{1D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi unit traktor dan ekskavator; plafon sumber daya ditandai $b_{1D}=(17,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{1D} = \max\{7x+11y \mid 3x+2y\le 17,\, 2x+3y\le 19,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 4.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1D): Kasus unit traktor dan ekskavator, $\max Z_{1D}=7x+11y$ dengan $3x+2y\le 17$ serta $2x+3y\le 19$. Optimum kontinu $(0;\,6{,}3333)\Rightarrow 69{,}6667$; bulat $(2,\,5)\Rightarrow 69$ (selisih $0{,}6667$ / $0{,}97\%$).</li><li>Latihan (1D): Audit sisa sumber daya di $(2,\,5)$ dan uji $(1,\,5)$. Kunci: sisa (1; 0); nilai uji 62 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 1D terbatas pada menyimpulkan (gagasan peubah bilangan bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 1D dengan tahap lanjutan Bab 1; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 1D: memakai nilai pecahan $(0;\,6{,}3333)$ sebagai keputusan akhir tanpa uji kelayakan unit traktor dan ekskavator.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner latihan menulis kendala biner ke pertaksamaan saklar indikator $y_{1E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 1E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (8, 9) untuk unit traktor dan ekskavator.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 19$ dan $2x+3y\le 22$.</li><li>Kombinasi sah meninjau selisih 1{,}2 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{1E}, y_{1E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi unit traktor dan ekskavator; plafon sumber daya ditandai $b_{1E}=(19,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{1E} = \max\{8x+9y \mid 3x+2y\le 19,\, 2x+3y\le 22,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 5.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1E): Kasus unit traktor dan ekskavator, $\max Z_{1E}=8x+9y$ dengan $3x+2y\le 19$ serta $2x+3y\le 22$. Optimum kontinu $(2{,}6;\,5{,}6)\Rightarrow 71{,}2$; bulat $(2,\,6)\Rightarrow 70$ (selisih $1{,}2$ / $1{,}71\%$).</li><li>Latihan (1E): Audit sisa sumber daya di $(2,\,6)$ dan uji $(1,\,6)$. Kunci: sisa (1; 0); nilai uji 62 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 1E terbatas pada latihan menulis kendala biner (gagasan peubah bilangan bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 1E dengan tahap lanjutan Bab 1; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 1E: memakai nilai pecahan $(2{,}6;\,5{,}6)$ sebagai keputusan akhir tanpa uji kelayakan unit traktor dan ekskavator.</p>
</details>

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menilai kelayakan pangkas memeriksa cabang batas berdasarkan batas atas 109{,}2 dan petahana 109.</p>
<h4>Tujuan</h4>
<p>Pembaca menentukan status cabang aktif atau terpangkas tanpa melewatkan optimum 109.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas atas LP memetakan bobot (9, 13) untuk unit traktor dan ekskavator.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 21$ dan $2x+3y\le 25$.</li><li>Keputusan cabang meninjau selisih 0{,}2 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{1F}, y_{1F} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi unit traktor dan ekskavator; plafon sumber daya ditandai $b_{1F}=(21,25)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{1F} = \max\{9x+13y \mid 3x+2y\le 21,\, 2x+3y\le 25,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 6.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (1F): Kasus unit traktor dan ekskavator, $\max Z_{1F}=9x+13y$ dengan $3x+2y\le 21$ serta $2x+3y\le 25$. Optimum kontinu $(2{,}6;\,6{,}6)\Rightarrow 109{,}2$; bulat $(2,\,7)\Rightarrow 109$ (selisih $0{,}2$ / $0{,}18\%$).</li><li>Latihan (1F): Audit sisa sumber daya di $(2,\,7)$ dan uji $(1,\,7)$. Kunci: sisa (1; 0); nilai uji 100 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 1F terbatas pada memeriksa cabang batas (gagasan peubah bilangan bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 1F dengan tahap lanjutan Bab 1; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 1F: memakai nilai pecahan $(2{,}6;\,6{,}6)$ sebagai keputusan akhir tanpa uji kelayakan unit traktor dan ekskavator.</p>
</details>

</details>

<details><summary><h2>Bab 2: Relaksasi linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini melonggarkan syarat bilangan bulat menjadi program linear kontinu untuk memperoleh batas atas awal.</p>

<details><summary><h3>A. Menyelesaikan tanpa syarat bulat</h3></summary>
<p><strong>Brief:</strong> Menghilangkan kendala diskret sementara agar titik sudut optimum kontinu paket kayu-baja terbaca.</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 2A untuk paket kayu dan baja berbatas (11, 11).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (4, 5) untuk paket kayu dan baja.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 11$ dan $3x+2y\le 11$.</li><li>Pengecekan awal meninjau selisih 0{,}8 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan relaksasi $P_{\mathrm{LP}} = \{x \in \mathbb{R}^2_{\ge 0} \mid Ax \le b\}$ memuat seluruh titik bulat layak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tahap relaksasi LP: selesaikan $\max c^\top x$ dengan $Ax\le b,\, x\ge 0$ memakai domain kontinu $\mathbb{R}^n$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2A): Pelanggaran awal kayu-baja memakai domain real $x,y\ge 0$ sebelum syarat bulat diberlakukan di Subbab B. Optimum kontinu $(2{,}2;\,2{,}2)\Rightarrow 19{,}8$; bulat $(1,\,3)\Rightarrow 19$ (selisih $0{,}8$ / $4{,}21\%$).</li><li>Latihan (2A): Audit sisa sumber daya di $(1,\,3)$ dan uji $(0,\,3)$. Kunci: sisa (0; 2); nilai uji 15 (selisih 4).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 2A terbatas pada menyelesaikan tanpa syarat bulat (relaksasi linear); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 2A dengan tahap lanjutan Bab 2; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 2A: memakai nilai pecahan $(2{,}2;\,2{,}2)$ sebagai keputusan akhir tanpa uji kelayakan paket kayu dan baja.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi contoh kasus pada paket kayu dan baja berkontribusi (4; 5) di unit 8.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 19{,}8 serta optimum bulat 19.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (4, 5) untuk paket kayu dan baja.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 11$ dan $3x+2y\le 11$.</li><li>Validasi angka meninjau selisih 0{,}8 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{2B}, y_{2B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi paket kayu dan baja; plafon sumber daya ditandai $b_{2B}=(11,11)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{2B} = \max\{4x+5y \mid 2x+3y\le 11,\, 3x+2y\le 11,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 8.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2B): Kasus paket kayu dan baja, $\max Z_{2B}=4x+5y$ dengan $2x+3y\le 11$ serta $3x+2y\le 11$. Optimum kontinu $(2{,}2;\,2{,}2)\Rightarrow 19{,}8$; bulat $(1,\,3)\Rightarrow 19$ (selisih $0{,}8$ / $4{,}21\%$).</li><li>Latihan (2B): Audit sisa sumber daya di $(1,\,3)$ dan uji $(0,\,3)$. Kunci: sisa (0; 2); nilai uji 15 (selisih 4).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 2B terbatas pada contoh kasus (relaksasi linear); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 2B dengan tahap lanjutan Bab 2; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 2B: memakai nilai pecahan $(2{,}2;\,2{,}2)$ sebagai keputusan akhir tanpa uji kelayakan paket kayu dan baja.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan memeriksa hasil untuk opsi paket kayu dan baja hingga sisa (0; 2) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (15; 17).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (6, 7) untuk paket kayu dan baja.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 15$ dan $3x+2y\le 17$.</li><li>Sisa kapasitas meninjau selisih 1{,}6 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{2C}, y_{2C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi paket kayu dan baja; plafon sumber daya ditandai $b_{2C}=(15,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{2C} = \max\{6x+7y \mid 2x+3y\le 15,\, 3x+2y\le 17,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 9.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2C): Kasus paket kayu dan baja, $\max Z_{2C}=6x+7y$ dengan $2x+3y\le 15$ serta $3x+2y\le 17$. Optimum kontinu $(4{,}2;\,2{,}2)\Rightarrow 40{,}6$; bulat $(3,\,3)\Rightarrow 39$ (selisih $1{,}6$ / $4{,}1\%$).</li><li>Latihan (2C): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (0; 2); nilai uji 33 (selisih 6).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 2C terbatas pada memeriksa hasil (relaksasi linear); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 2C dengan tahap lanjutan Bab 2; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 2C: memakai nilai pecahan $(4{,}2;\,2{,}2)$ sebagai keputusan akhir tanpa uji kelayakan paket kayu dan baja.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi menyimpulkan dari perbandingan kontinu 62{,}3333 vs bulat 62.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 0{,}3333 (0{,}54\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (7, 11) untuk paket kayu dan baja.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 17$ dan $3x+2y\le 20$.</li><li>Ringkasan keputusan meninjau selisih 0{,}3333 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{2D}, y_{2D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi paket kayu dan baja; plafon sumber daya ditandai $b_{2D}=(17,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{2D} = \max\{7x+11y \mid 2x+3y\le 17,\, 3x+2y\le 20,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 10.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2D): Kasus paket kayu dan baja, $\max Z_{2D}=7x+11y$ dengan $2x+3y\le 17$ serta $3x+2y\le 20$. Optimum kontinu $(0;\,5{,}6667)\Rightarrow 62{,}3333$; bulat $(1,\,5)\Rightarrow 62$ (selisih $0{,}3333$ / $0{,}54\%$).</li><li>Latihan (2D): Audit sisa sumber daya di $(1,\,5)$ dan uji $(0,\,5)$. Kunci: sisa (0; 7); nilai uji 55 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 2D terbatas pada menyimpulkan (relaksasi linear); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 2D dengan tahap lanjutan Bab 2; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 2D: memakai nilai pecahan $(0;\,5{,}6667)$ sebagai keputusan akhir tanpa uji kelayakan paket kayu dan baja.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner memeriksa cabang batas ke pertaksamaan saklar indikator $y_{2E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 2E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (8, 9) untuk paket kayu dan baja.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 19$ dan $3x+2y\le 23$.</li><li>Kombinasi sah meninjau selisih 2{,}4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{2E}, y_{2E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi paket kayu dan baja; plafon sumber daya ditandai $b_{2E}=(19,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{2E} = \max\{8x+9y \mid 2x+3y\le 19,\, 3x+2y\le 23,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 11.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (2E): Kasus paket kayu dan baja, $\max Z_{2E}=8x+9y$ dengan $2x+3y\le 19$ serta $3x+2y\le 23$. Optimum kontinu $(6{,}2;\,2{,}2)\Rightarrow 69{,}4$; bulat $(5,\,3)\Rightarrow 67$ (selisih $2{,}4$ / $3{,}58\%$).</li><li>Latihan (2E): Audit sisa sumber daya di $(5,\,3)$ dan uji $(4,\,3)$. Kunci: sisa (0; 2); nilai uji 59 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 2E terbatas pada memeriksa cabang batas (relaksasi linear); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 2E dengan tahap lanjutan Bab 2; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 2E: memakai nilai pecahan $(6{,}2;\,2{,}2)$ sebagai keputusan akhir tanpa uji kelayakan paket kayu dan baja.</p>
</details>

</details>

<details><summary><h2>Bab 3: Pembulatan biasa dan bahayanya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara numerik bahwa pembulatan langsung dapat melanggar kendala atau jauh dari optimum.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan contoh kasus bagi mesin bubut dan bor (kode 3A, plafon 6 dan 45).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 3A untuk mesin bubut dan bor berbatas (6, 45).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (5, 8) untuk mesin bubut dan bor.</li><li>Batas teknis dirumuskan sebagai $1x+1y\le 6$ dan $5x+9y\le 45$.</li><li>Pengecekan awal meninjau selisih 1{,}25 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{3A}, y_{3A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi mesin bubut dan bor; plafon sumber daya ditandai $b_{3A}=(6,45)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{3A} = \max\{5x+8y \mid 1x+1y\le 6,\, 5x+9y\le 45,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 12.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (3A): Kasus mesin bubut dan bor, $\max Z_{3A}=5x+8y$ dengan $1x+1y\le 6$ serta $5x+9y\le 45$. Optimum kontinu $(2{,}25;\,3{,}75)\Rightarrow 41{,}25$; bulat $(0,\,5)\Rightarrow 40$ (selisih $1{,}25$ / $3{,}12\%$).</li><li>Latihan (3A): Audit sisa sumber daya di $(0,\,5)$ dan uji $(0,\,5)$. Kunci: sisa (1; 0); nilai uji 40 (selisih 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 3A terbatas pada contoh kasus (pembulatan biasa dan bahayanya); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 3A dengan tahap lanjutan Bab 3; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 3A: memakai nilai pecahan $(2{,}25;\,3{,}75)$ sebagai keputusan akhir tanpa uji kelayakan mesin bubut dan bor.</p>
</details>

<details><summary><h3>B. Memeriksa kelayakan</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi memeriksa kelayakan pada mesin bubut dan bor berkontribusi (6; 12) di unit 13.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 64 serta optimum bulat 60.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (6, 12) untuk mesin bubut dan bor.</li><li>Batas teknis dirumuskan sebagai $1x+1y\le 8$ dan $5x+9y\le 48$.</li><li>Validasi angka meninjau selisih 4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{3B}, y_{3B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi mesin bubut dan bor; plafon sumber daya ditandai $b_{3B}=(8,48)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{3B} = \max\{6x+12y \mid 1x+1y\le 8,\, 5x+9y\le 48,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 13.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (3B): Kasus mesin bubut dan bor, $\max Z_{3B}=6x+12y$ dengan $1x+1y\le 8$ serta $5x+9y\le 48$. Optimum kontinu $(0;\,5{,}3333)\Rightarrow 64$; bulat $(0,\,5)\Rightarrow 60$ (selisih $4$ / $6{,}67\%$).</li><li>Latihan (3B): Audit sisa sumber daya di $(0,\,5)$ dan uji $(0,\,5)$. Kunci: sisa (3; 3); nilai uji 60 (selisih 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 3B terbatas pada memeriksa kelayakan (pembulatan biasa dan bahayanya); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 3B dengan tahap lanjutan Bab 3; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 3B: memakai nilai pecahan $(0;\,5{,}3333)$ sebagai keputusan akhir tanpa uji kelayakan mesin bubut dan bor.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menyimpulkan untuk opsi mesin bubut dan bor hingga sisa (0; 1) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (10; 51).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (7, 10) untuk mesin bubut dan bor.</li><li>Batas teknis dirumuskan sebagai $1x+1y\le 10$ dan $5x+9y\le 51$.</li><li>Sisa kapasitas meninjau selisih 0{,}75 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{3C}, y_{3C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi mesin bubut dan bor; plafon sumber daya ditandai $b_{3C}=(10,51)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{3C} = \max\{7x+10y \mid 1x+1y\le 10,\, 5x+9y\le 51,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 14.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (3C): Kasus mesin bubut dan bor, $\max Z_{3C}=7x+10y$ dengan $1x+1y\le 10$ serta $5x+9y\le 51$. Optimum kontinu $(9{,}75;\,0{,}25)\Rightarrow 70{,}75$; bulat $(10,\,0)\Rightarrow 70$ (selisih $0{,}75$ / $1{,}07\%$).</li><li>Latihan (3C): Audit sisa sumber daya di $(10,\,0)$ dan uji $(9,\,0)$. Kunci: sisa (0; 1); nilai uji 63 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 3C terbatas pada menyimpulkan (pembulatan biasa dan bahayanya); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 3C dengan tahap lanjutan Bab 3; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 3C: memakai nilai pecahan $(9{,}75;\,0{,}25)$ sebagai keputusan akhir tanpa uji kelayakan mesin bubut dan bor.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi mencatat hasil dari perbandingan kontinu 86{,}4 vs bulat 86.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 0{,}4 (0{,}47\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (8, 14) untuk mesin bubut dan bor.</li><li>Batas teknis dirumuskan sebagai $1x+1y\le 12$ dan $5x+9y\le 54$.</li><li>Ringkasan keputusan meninjau selisih 0{,}4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{3D}, y_{3D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi mesin bubut dan bor; plafon sumber daya ditandai $b_{3D}=(12,54)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{3D} = \max\{8x+14y \mid 1x+1y\le 12,\, 5x+9y\le 54,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 15.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (3D): Kasus mesin bubut dan bor, $\max Z_{3D}=8x+14y$ dengan $1x+1y\le 12$ serta $5x+9y\le 54$. Optimum kontinu $(10{,}8;\,0)\Rightarrow 86{,}4$; bulat $(9,\,1)\Rightarrow 86$ (selisih $0{,}4$ / $0{,}47\%$).</li><li>Latihan (3D): Audit sisa sumber daya di $(9,\,1)$ dan uji $(8,\,1)$. Kunci: sisa (2; 0); nilai uji 78 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 3D terbatas pada mencatat hasil (pembulatan biasa dan bahayanya); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 3D dengan tahap lanjutan Bab 3; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 3D: memakai nilai pecahan $(10{,}8;\,0)$ sebagai keputusan akhir tanpa uji kelayakan mesin bubut dan bor.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner latihan menulis kendala biner ke pertaksamaan saklar indikator $y_{3E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 3E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (9, 12) untuk mesin bubut dan bor.</li><li>Batas teknis dirumuskan sebagai $1x+1y\le 14$ dan $5x+9y\le 57$.</li><li>Kombinasi sah meninjau selisih 3{,}6 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{3E}, y_{3E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi mesin bubut dan bor; plafon sumber daya ditandai $b_{3E}=(14,57)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{3E} = \max\{9x+12y \mid 1x+1y\le 14,\, 5x+9y\le 57,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 16.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (3E): Kasus mesin bubut dan bor, $\max Z_{3E}=9x+12y$ dengan $1x+1y\le 14$ serta $5x+9y\le 57$. Optimum kontinu $(11{,}4;\,0)\Rightarrow 102{,}6$; bulat $(11,\,0)\Rightarrow 99$ (selisih $3{,}6$ / $3{,}64\%$).</li><li>Latihan (3E): Audit sisa sumber daya di $(11,\,0)$ dan uji $(10,\,0)$. Kunci: sisa (3; 2); nilai uji 90 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 3E terbatas pada latihan menulis kendala biner (pembulatan biasa dan bahayanya); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 3E dengan tahap lanjutan Bab 3; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 3E: memakai nilai pecahan $(11{,}4;\,0)$ sebagai keputusan akhir tanpa uji kelayakan mesin bubut dan bor.</p>
</details>

</details>

<details><summary><h2>Bab 4: Metode cabang dan batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemecahan ruang layak dan tiga aturan pemangkasan simpul (fathoming).</p>

<details><summary><h3>A. Memecah daerah layak</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan memecah daerah layak bagi meja lipat dan kursi kerja (kode 4A, plafon 9 dan 11).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 4A untuk meja lipat dan kursi kerja berbatas (9, 11).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (7, 6) untuk meja lipat dan kursi kerja.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 9$ dan $1x+3y\le 11$.</li><li>Pengecekan awal meninjau selisih 4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{4A}, y_{4A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi meja lipat dan kursi kerja; plafon sumber daya ditandai $b_{4A}=(9,11)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{4A} = \max\{7x+6y \mid 2x+1y\le 9,\, 1x+3y\le 11,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 17.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4A): Kasus meja lipat dan kursi kerja, $\max Z_{4A}=7x+6y$ dengan $2x+1y\le 9$ serta $1x+3y\le 11$. Optimum kontinu $(3{,}2;\,2{,}6)\Rightarrow 38$; bulat $(4,\,1)\Rightarrow 34$ (selisih $4$ / $11{,}76\%$).</li><li>Latihan (4A): Audit sisa sumber daya di $(4,\,1)$ dan uji $(3,\,1)$. Kunci: sisa (0; 4); nilai uji 27 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 4A terbatas pada memecah daerah layak (metode cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 4A dengan tahap lanjutan Bab 4; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 4A: memakai nilai pecahan $(3{,}2;\,2{,}6)$ sebagai keputusan akhir tanpa uji kelayakan meja lipat dan kursi kerja.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi contoh kasus pada meja lipat dan kursi kerja berkontribusi (8; 10) di unit 18.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 64{,}4 serta optimum bulat 62.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (8, 10) untuk meja lipat dan kursi kerja.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 11$ dan $1x+3y\le 14$.</li><li>Validasi angka meninjau selisih 2{,}4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{4B}, y_{4B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi meja lipat dan kursi kerja; plafon sumber daya ditandai $b_{4B}=(11,14)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{4B} = \max\{8x+10y \mid 2x+1y\le 11,\, 1x+3y\le 14,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 18.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4B): Kasus meja lipat dan kursi kerja, $\max Z_{4B}=8x+10y$ dengan $2x+1y\le 11$ serta $1x+3y\le 14$. Optimum kontinu $(3{,}8;\,3{,}4)\Rightarrow 64{,}4$; bulat $(4,\,3)\Rightarrow 62$ (selisih $2{,}4$ / $3{,}87\%$).</li><li>Latihan (4B): Audit sisa sumber daya di $(4,\,3)$ dan uji $(3,\,3)$. Kunci: sisa (0; 1); nilai uji 54 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 4B terbatas pada contoh kasus (metode cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 4B dengan tahap lanjutan Bab 4; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 4B: memakai nilai pecahan $(3{,}8;\,3{,}4)$ sebagai keputusan akhir tanpa uji kelayakan meja lipat dan kursi kerja.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan memeriksa hasil untuk opsi meja lipat dan kursi kerja hingga sisa (0; 3) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (13; 17).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (9, 8) untuk meja lipat dan kursi kerja.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 13$ dan $1x+3y\le 17$.</li><li>Sisa kapasitas meninjau selisih 4{,}2 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{4C}, y_{4C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi meja lipat dan kursi kerja; plafon sumber daya ditandai $b_{4C}=(13,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{4C} = \max\{9x+8y \mid 2x+1y\le 13,\, 1x+3y\le 17,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 19.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4C): Kasus meja lipat dan kursi kerja, $\max Z_{4C}=9x+8y$ dengan $2x+1y\le 13$ serta $1x+3y\le 17$. Optimum kontinu $(4{,}4;\,4{,}2)\Rightarrow 73{,}2$; bulat $(5,\,3)\Rightarrow 69$ (selisih $4{,}2$ / $6{,}09\%$).</li><li>Latihan (4C): Audit sisa sumber daya di $(5,\,3)$ dan uji $(4,\,3)$. Kunci: sisa (0; 3); nilai uji 60 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 4C terbatas pada memeriksa hasil (metode cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 4C dengan tahap lanjutan Bab 4; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 4C: memakai nilai pecahan $(4{,}4;\,4{,}2)$ sebagai keputusan akhir tanpa uji kelayakan meja lipat dan kursi kerja.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi menyimpulkan dari perbandingan kontinu 110 vs bulat 110.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 0 (0\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (10, 12) untuk meja lipat dan kursi kerja.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 15$ dan $1x+3y\le 20$.</li><li>Ringkasan keputusan meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{4D}, y_{4D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi meja lipat dan kursi kerja; plafon sumber daya ditandai $b_{4D}=(15,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{4D} = \max\{10x+12y \mid 2x+1y\le 15,\, 1x+3y\le 20,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 20.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4D): Kasus meja lipat dan kursi kerja, $\max Z_{4D}=10x+12y$ dengan $2x+1y\le 15$ serta $1x+3y\le 20$. Optimum kontinu $(5;\,5)\Rightarrow 110$; bulat $(5,\,5)\Rightarrow 110$ (selisih $0$ / $0\%$).</li><li>Latihan (4D): Audit sisa sumber daya di $(5,\,5)$ dan uji $(4,\,5)$. Kunci: sisa (0; 0); nilai uji 100 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 4D terbatas pada menyimpulkan (metode cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 4D dengan tahap lanjutan Bab 4; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 4D: memakai nilai pecahan $(5;\,5)$ sebagai keputusan akhir tanpa uji kelayakan meja lipat dan kursi kerja.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner latihan menulis kendala biner ke pertaksamaan saklar indikator $y_{4E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 4E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (11, 10) untuk meja lipat dan kursi kerja.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 17$ dan $1x+3y\le 23$.</li><li>Kombinasi sah meninjau selisih 3{,}6 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{4E}, y_{4E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi meja lipat dan kursi kerja; plafon sumber daya ditandai $b_{4E}=(17,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{4E} = \max\{11x+10y \mid 2x+1y\le 17,\, 1x+3y\le 23,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 21.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4E): Kasus meja lipat dan kursi kerja, $\max Z_{4E}=11x+10y$ dengan $2x+1y\le 17$ serta $1x+3y\le 23$. Optimum kontinu $(5{,}6;\,5{,}8)\Rightarrow 119{,}6$; bulat $(6,\,5)\Rightarrow 116$ (selisih $3{,}6$ / $3{,}1\%$).</li><li>Latihan (4E): Audit sisa sumber daya di $(6,\,5)$ dan uji $(5,\,5)$. Kunci: sisa (0; 2); nilai uji 105 (selisih 11).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 4E terbatas pada latihan menulis kendala biner (metode cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 4E dengan tahap lanjutan Bab 4; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 4E: memakai nilai pecahan $(5{,}6;\,5{,}8)$ sebagai keputusan akhir tanpa uji kelayakan meja lipat dan kursi kerja.</p>
</details>

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menilai kelayakan pangkas memeriksa cabang batas berdasarkan batas atas 166{,}8 dan petahana 158.</p>
<h4>Tujuan</h4>
<p>Pembaca menentukan status cabang aktif atau terpangkas tanpa melewatkan optimum 158.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas atas LP memetakan bobot (12, 14) untuk meja lipat dan kursi kerja.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 19$ dan $1x+3y\le 26$.</li><li>Keputusan cabang meninjau selisih 8{,}8 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{4F}, y_{4F} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi meja lipat dan kursi kerja; plafon sumber daya ditandai $b_{4F}=(19,26)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{4F} = \max\{12x+14y \mid 2x+1y\le 19,\, 1x+3y\le 26,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 22.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (4F): Kasus meja lipat dan kursi kerja, $\max Z_{4F}=12x+14y$ dengan $2x+1y\le 19$ serta $1x+3y\le 26$. Optimum kontinu $(6{,}2;\,6{,}6)\Rightarrow 166{,}8$; bulat $(5,\,7)\Rightarrow 158$ (selisih $8{,}8$ / $5{,}57\%$).</li><li>Latihan (4F): Audit sisa sumber daya di $(5,\,7)$ dan uji $(4,\,7)$. Kunci: sisa (2; 0); nilai uji 146 (selisih 12).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 4F terbatas pada memeriksa cabang batas (metode cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 4F dengan tahap lanjutan Bab 4; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 4F: memakai nilai pecahan $(6{,}2;\,6{,}6)$ sebagai keputusan akhir tanpa uji kelayakan meja lipat dan kursi kerja.</p>
</details>

</details>

<details><summary><h2>Bab 5: Pohon pencabangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun hierarki simpul dari akar hingga daun dengan label aktif atau terpangkas.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan contoh kasus bagi kontainer pendingin dan kargo (kode 5A, plafon 17 dan 9).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 5A untuk kontainer pendingin dan kargo berbatas (17, 9).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (5, 6) untuk kontainer pendingin dan kargo.</li><li>Batas teknis dirumuskan sebagai $3x+4y\le 17$ dan $2x+1y\le 9$.</li><li>Pengecekan awal meninjau selisih 0{,}4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{5A}, y_{5A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kontainer pendingin dan kargo; plafon sumber daya ditandai $b_{5A}=(17,9)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{5A} = \max\{5x+6y \mid 3x+4y\le 17,\, 2x+1y\le 9,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 23.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5A): Kasus kontainer pendingin dan kargo, $\max Z_{5A}=5x+6y$ dengan $3x+4y\le 17$ serta $2x+1y\le 9$. Optimum kontinu $(3{,}8;\,1{,}4)\Rightarrow 27{,}4$; bulat $(3,\,2)\Rightarrow 27$ (selisih $0{,}4$ / $1{,}48\%$).</li><li>Latihan (5A): Audit sisa sumber daya di $(3,\,2)$ dan uji $(2,\,2)$. Kunci: sisa (0; 1); nilai uji 22 (selisih 5).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 5A terbatas pada contoh kasus (pohon pencabangan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 5A dengan tahap lanjutan Bab 5; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 5A: memakai nilai pecahan $(3{,}8;\,1{,}4)$ sebagai keputusan akhir tanpa uji kelayakan kontainer pendingin dan kargo.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi memeriksa hasil pada kontainer pendingin dan kargo berkontribusi (6; 10) di unit 24.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 47{,}5 serta optimum bulat 46.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (6, 10) untuk kontainer pendingin dan kargo.</li><li>Batas teknis dirumuskan sebagai $3x+4y\le 19$ dan $2x+1y\le 12$.</li><li>Validasi angka meninjau selisih 1{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{5B}, y_{5B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kontainer pendingin dan kargo; plafon sumber daya ditandai $b_{5B}=(19,12)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{5B} = \max\{6x+10y \mid 3x+4y\le 19,\, 2x+1y\le 12,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 24.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5B): Kasus kontainer pendingin dan kargo, $\max Z_{5B}=6x+10y$ dengan $3x+4y\le 19$ serta $2x+1y\le 12$. Optimum kontinu $(0;\,4{,}75)\Rightarrow 47{,}5$; bulat $(1,\,4)\Rightarrow 46$ (selisih $1{,}5$ / $3{,}26\%$).</li><li>Latihan (5B): Audit sisa sumber daya di $(1,\,4)$ dan uji $(0,\,4)$. Kunci: sisa (0; 6); nilai uji 40 (selisih 6).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 5B terbatas pada memeriksa hasil (pohon pencabangan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 5B dengan tahap lanjutan Bab 5; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 5B: memakai nilai pecahan $(0;\,4{,}75)$ sebagai keputusan akhir tanpa uji kelayakan kontainer pendingin dan kargo.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menyimpulkan untuk opsi kontainer pendingin dan kargo hingga sisa (0; 1) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (21; 15).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (7, 8) untuk kontainer pendingin dan kargo.</li><li>Batas teknis dirumuskan sebagai $3x+4y\le 21$ dan $2x+1y\le 15$.</li><li>Sisa kapasitas meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{5C}, y_{5C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kontainer pendingin dan kargo; plafon sumber daya ditandai $b_{5C}=(21,15)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{5C} = \max\{7x+8y \mid 3x+4y\le 21,\, 2x+1y\le 15,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 25.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5C): Kasus kontainer pendingin dan kargo, $\max Z_{5C}=7x+8y$ dengan $3x+4y\le 21$ serta $2x+1y\le 15$. Optimum kontinu $(7;\,0)\Rightarrow 49$; bulat $(7,\,0)\Rightarrow 49$ (selisih $0$ / $0\%$).</li><li>Latihan (5C): Audit sisa sumber daya di $(7,\,0)$ dan uji $(6,\,0)$. Kunci: sisa (0; 1); nilai uji 42 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 5C terbatas pada menyimpulkan (pohon pencabangan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 5C dengan tahap lanjutan Bab 5; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 5C: memakai nilai pecahan $(7;\,0)$ sebagai keputusan akhir tanpa uji kelayakan kontainer pendingin dan kargo.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi mencatat hasil dari perbandingan kontinu 69 vs bulat 68.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 1 (1{,}47\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (8, 12) untuk kontainer pendingin dan kargo.</li><li>Batas teknis dirumuskan sebagai $3x+4y\le 23$ dan $2x+1y\le 18$.</li><li>Ringkasan keputusan meninjau selisih 1 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{5D}, y_{5D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kontainer pendingin dan kargo; plafon sumber daya ditandai $b_{5D}=(23,18)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{5D} = \max\{8x+12y \mid 3x+4y\le 23,\, 2x+1y\le 18,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 26.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5D): Kasus kontainer pendingin dan kargo, $\max Z_{5D}=8x+12y$ dengan $3x+4y\le 23$ serta $2x+1y\le 18$. Optimum kontinu $(0;\,5{,}75)\Rightarrow 69$; bulat $(1,\,5)\Rightarrow 68$ (selisih $1$ / $1{,}47\%$).</li><li>Latihan (5D): Audit sisa sumber daya di $(1,\,5)$ dan uji $(0,\,5)$. Kunci: sisa (0; 11); nilai uji 60 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 5D terbatas pada mencatat hasil (pohon pencabangan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 5D dengan tahap lanjutan Bab 5; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 5D: memakai nilai pecahan $(0;\,5{,}75)$ sebagai keputusan akhir tanpa uji kelayakan kontainer pendingin dan kargo.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner memeriksa cabang batas ke pertaksamaan saklar indikator $y_{5E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 5E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (9, 10) untuk kontainer pendingin dan kargo.</li><li>Batas teknis dirumuskan sebagai $3x+4y\le 25$ dan $2x+1y\le 21$.</li><li>Kombinasi sah meninjau selisih 2 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{5E}, y_{5E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kontainer pendingin dan kargo; plafon sumber daya ditandai $b_{5E}=(25,21)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{5E} = \max\{9x+10y \mid 3x+4y\le 25,\, 2x+1y\le 21,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 27.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (5E): Kasus kontainer pendingin dan kargo, $\max Z_{5E}=9x+10y$ dengan $3x+4y\le 25$ serta $2x+1y\le 21$. Optimum kontinu $(8{,}3333;\,0)\Rightarrow 75$; bulat $(7,\,1)\Rightarrow 73$ (selisih $2$ / $2{,}74\%$).</li><li>Latihan (5E): Audit sisa sumber daya di $(7,\,1)$ dan uji $(6,\,1)$. Kunci: sisa (0; 6); nilai uji 64 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 5E terbatas pada memeriksa cabang batas (pohon pencabangan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 5E dengan tahap lanjutan Bab 5; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 5E: memakai nilai pecahan $(8{,}3333;\,0)$ sebagai keputusan akhir tanpa uji kelayakan kontainer pendingin dan kargo.</p>
</details>

</details>

<details><summary><h2>Bab 6: Peubah biner untuk memilih</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan peubah indikator nol-satu untuk mewakili keputusan ya atau tidak.</p>

<details><summary><h3>A. Satu berarti dipilih</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan satu berarti dipilih bagi jalur kabel serat dan tembaga (kode 6A, plafon 7 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 6A untuk jalur kabel serat dan tembaga berbatas (7, 10).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (6, 5) untuk jalur kabel serat dan tembaga.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 7$ dan $3x+1y\le 10$.</li><li>Pengecekan awal meninjau selisih 3{,}6 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{6A}, y_{6A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi jalur kabel serat dan tembaga; plafon sumber daya ditandai $b_{6A}=(7,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{6A} = \max\{6x+5y \mid 1x+2y\le 7,\, 3x+1y\le 10,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 28.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6A): Kasus jalur kabel serat dan tembaga, $\max Z_{6A}=6x+5y$ dengan $1x+2y\le 7$ serta $3x+1y\le 10$. Optimum kontinu $(2{,}6;\,2{,}2)\Rightarrow 26{,}6$; bulat $(3,\,1)\Rightarrow 23$ (selisih $3{,}6$ / $15{,}65\%$).</li><li>Latihan (6A): Audit sisa sumber daya di $(3,\,1)$ dan uji $(2,\,1)$. Kunci: sisa (2; 0); nilai uji 17 (selisih 6).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 6A terbatas pada satu berarti dipilih (peubah biner untuk memilih); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 6A dengan tahap lanjutan Bab 6; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 6A: memakai nilai pecahan $(2{,}6;\,2{,}2)$ sebagai keputusan akhir tanpa uji kelayakan jalur kabel serat dan tembaga.</p>
</details>

<details><summary><h3>B. Contoh dua pilihan</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi contoh dua pilihan pada jalur kabel serat dan tembaga berkontribusi (7; 9) di unit 29.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 49 serta optimum bulat 48.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (7, 9) untuk jalur kabel serat dan tembaga.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 9$ dan $3x+1y\le 13$.</li><li>Validasi angka meninjau selisih 1 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{6B}, y_{6B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi jalur kabel serat dan tembaga; plafon sumber daya ditandai $b_{6B}=(9,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{6B} = \max\{7x+9y \mid 1x+2y\le 9,\, 3x+1y\le 13,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 29.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6B): Kasus jalur kabel serat dan tembaga, $\max Z_{6B}=7x+9y$ dengan $1x+2y\le 9$ serta $3x+1y\le 13$. Optimum kontinu $(3{,}4;\,2{,}8)\Rightarrow 49$; bulat $(3,\,3)\Rightarrow 48$ (selisih $1$ / $2{,}08\%$).</li><li>Latihan (6B): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (0; 1); nilai uji 41 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 6B terbatas pada contoh dua pilihan (peubah biner untuk memilih); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 6B dengan tahap lanjutan Bab 6; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 6B: memakai nilai pecahan $(3{,}4;\,2{,}8)$ sebagai keputusan akhir tanpa uji kelayakan jalur kabel serat dan tembaga.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan memeriksa hasil untuk opsi jalur kabel serat dan tembaga hingga sisa (1; 1) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (11; 16).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (8, 7) untuk jalur kabel serat dan tembaga.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 11$ dan $3x+1y\le 16$.</li><li>Sisa kapasitas meninjau selisih 4{,}4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{6C}, y_{6C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi jalur kabel serat dan tembaga; plafon sumber daya ditandai $b_{6C}=(11,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{6C} = \max\{8x+7y \mid 1x+2y\le 11,\, 3x+1y\le 16,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 30.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6C): Kasus jalur kabel serat dan tembaga, $\max Z_{6C}=8x+7y$ dengan $1x+2y\le 11$ serta $3x+1y\le 16$. Optimum kontinu $(4{,}2;\,3{,}4)\Rightarrow 57{,}4$; bulat $(4,\,3)\Rightarrow 53$ (selisih $4{,}4$ / $8{,}3\%$).</li><li>Latihan (6C): Audit sisa sumber daya di $(4,\,3)$ dan uji $(3,\,3)$. Kunci: sisa (1; 1); nilai uji 45 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 6C terbatas pada memeriksa hasil (peubah biner untuk memilih); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 6C dengan tahap lanjutan Bab 6; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 6C: memakai nilai pecahan $(4{,}2;\,3{,}4)$ sebagai keputusan akhir tanpa uji kelayakan jalur kabel serat dan tembaga.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi menyimpulkan dari perbandingan kontinu 89 vs bulat 89.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 0 (0\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (9, 11) untuk jalur kabel serat dan tembaga.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 13$ dan $3x+1y\le 19$.</li><li>Ringkasan keputusan meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{6D}, y_{6D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi jalur kabel serat dan tembaga; plafon sumber daya ditandai $b_{6D}=(13,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{6D} = \max\{9x+11y \mid 1x+2y\le 13,\, 3x+1y\le 19,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 31.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6D): Kasus jalur kabel serat dan tembaga, $\max Z_{6D}=9x+11y$ dengan $1x+2y\le 13$ serta $3x+1y\le 19$. Optimum kontinu $(5;\,4)\Rightarrow 89$; bulat $(5,\,4)\Rightarrow 89$ (selisih $0$ / $0\%$).</li><li>Latihan (6D): Audit sisa sumber daya di $(5,\,4)$ dan uji $(4,\,4)$. Kunci: sisa (0; 0); nilai uji 80 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 6D terbatas pada menyimpulkan (peubah biner untuk memilih); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 6D dengan tahap lanjutan Bab 6; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 6D: memakai nilai pecahan $(5;\,4)$ sebagai keputusan akhir tanpa uji kelayakan jalur kabel serat dan tembaga.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner mencatat hasil ke pertaksamaan saklar indikator $y_{6E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 6E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (10, 9) untuk jalur kabel serat dan tembaga.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 15$ dan $3x+1y\le 22$.</li><li>Kombinasi sah meninjau selisih 3{,}4 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{6E}, y_{6E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi jalur kabel serat dan tembaga; plafon sumber daya ditandai $b_{6E}=(15,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{6E} = \max\{10x+9y \mid 1x+2y\le 15,\, 3x+1y\le 22,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 32.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (6E): Kasus jalur kabel serat dan tembaga, $\max Z_{6E}=10x+9y$ dengan $1x+2y\le 15$ serta $3x+1y\le 22$. Optimum kontinu $(5{,}8;\,4{,}6)\Rightarrow 99{,}4$; bulat $(6,\,4)\Rightarrow 96$ (selisih $3{,}4$ / $3{,}54\%$).</li><li>Latihan (6E): Audit sisa sumber daya di $(6,\,4)$ dan uji $(5,\,4)$. Kunci: sisa (1; 0); nilai uji 86 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 6E terbatas pada mencatat hasil (peubah biner untuk memilih); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 6E dengan tahap lanjutan Bab 6; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 6E: memakai nilai pecahan $(5{,}8;\,4{,}6)$ sebagai keputusan akhir tanpa uji kelayakan jalur kabel serat dan tembaga.</p>
</details>

</details>

<details><summary><h2>Bab 7: Kendala saling meniadakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan pilihan eksklusif paling banyak satu maupun tepat satu opsi aktif.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan contoh kasus bagi modul surya dan aki (kode 7A, plafon 16 dan 13).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 7A untuk modul surya dan aki berbatas (16, 13).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (8, 9) untuk modul surya dan aki.</li><li>Batas teknis dirumuskan sebagai $2x+5y\le 16$ dan $4x+1y\le 13$.</li><li>Pengecekan awal meninjau selisih 6{,}7778 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{7A}, y_{7A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi modul surya dan aki; plafon sumber daya ditandai $b_{7A}=(16,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{7A} = \max\{8x+9y \mid 2x+5y\le 16,\, 4x+1y\le 13,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 33.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7A): Kasus modul surya dan aki, $\max Z_{7A}=8x+9y$ dengan $2x+5y\le 16$ serta $4x+1y\le 13$. Optimum kontinu $(2{,}7222;\,2{,}1111)\Rightarrow 40{,}7778$; bulat $(2,\,2)\Rightarrow 34$ (selisih $6{,}7778$ / $19{,}93\%$).</li><li>Latihan (7A): Audit sisa sumber daya di $(2,\,2)$ dan uji $(1,\,2)$. Kunci: sisa (2; 3); nilai uji 26 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 7A terbatas pada contoh kasus (kendala saling meniadakan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 7A dengan tahap lanjutan Bab 7; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 7A: memakai nilai pecahan $(2{,}7222;\,2{,}1111)$ sebagai keputusan akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi memeriksa hasil pada modul surya dan aki berkontribusi (9; 13) di unit 34.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 59{,}8889 serta optimum bulat 53.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (9, 13) untuk modul surya dan aki.</li><li>Batas teknis dirumuskan sebagai $2x+5y\le 18$ dan $4x+1y\le 16$.</li><li>Validasi angka meninjau selisih 6{,}8889 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{7B}, y_{7B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi modul surya dan aki; plafon sumber daya ditandai $b_{7B}=(18,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{7B} = \max\{9x+13y \mid 2x+5y\le 18,\, 4x+1y\le 16,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 34.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7B): Kasus modul surya dan aki, $\max Z_{7B}=9x+13y$ dengan $2x+5y\le 18$ serta $4x+1y\le 16$. Optimum kontinu $(3{,}4444;\,2{,}2222)\Rightarrow 59{,}8889$; bulat $(3,\,2)\Rightarrow 53$ (selisih $6{,}8889$ / $13\%$).</li><li>Latihan (7B): Audit sisa sumber daya di $(3,\,2)$ dan uji $(2,\,2)$. Kunci: sisa (2; 2); nilai uji 44 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 7B terbatas pada memeriksa hasil (kendala saling meniadakan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 7B dengan tahap lanjutan Bab 7; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 7B: memakai nilai pecahan $(3{,}4444;\,2{,}2222)$ sebagai keputusan akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menyimpulkan untuk opsi modul surya dan aki hingga sisa (2; 1) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (20; 19).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (10, 11) untuk modul surya dan aki.</li><li>Batas teknis dirumuskan sebagai $2x+5y\le 20$ dan $4x+1y\le 19$.</li><li>Sisa kapasitas meninjau selisih 5{,}3333 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{7C}, y_{7C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi modul surya dan aki; plafon sumber daya ditandai $b_{7C}=(20,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{7C} = \max\{10x+11y \mid 2x+5y\le 20,\, 4x+1y\le 19,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 35.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7C): Kasus modul surya dan aki, $\max Z_{7C}=10x+11y$ dengan $2x+5y\le 20$ serta $4x+1y\le 19$. Optimum kontinu $(4{,}1667;\,2{,}3333)\Rightarrow 67{,}3333$; bulat $(4,\,2)\Rightarrow 62$ (selisih $5{,}3333$ / $8{,}6\%$).</li><li>Latihan (7C): Audit sisa sumber daya di $(4,\,2)$ dan uji $(3,\,2)$. Kunci: sisa (2; 1); nilai uji 52 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 7C terbatas pada menyimpulkan (kendala saling meniadakan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 7C dengan tahap lanjutan Bab 7; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 7C: memakai nilai pecahan $(4{,}1667;\,2{,}3333)$ sebagai keputusan akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi mencatat hasil dari perbandingan kontinu 90{,}4444 vs bulat 85.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 5{,}4444 (6{,}41\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (11, 15) untuk modul surya dan aki.</li><li>Batas teknis dirumuskan sebagai $2x+5y\le 22$ dan $4x+1y\le 22$.</li><li>Ringkasan keputusan meninjau selisih 5{,}4444 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{7D}, y_{7D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi modul surya dan aki; plafon sumber daya ditandai $b_{7D}=(22,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{7D} = \max\{11x+15y \mid 2x+5y\le 22,\, 4x+1y\le 22,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 36.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7D): Kasus modul surya dan aki, $\max Z_{7D}=11x+15y$ dengan $2x+5y\le 22$ serta $4x+1y\le 22$. Optimum kontinu $(4{,}8889;\,2{,}4444)\Rightarrow 90{,}4444$; bulat $(5,\,2)\Rightarrow 85$ (selisih $5{,}4444$ / $6{,}41\%$).</li><li>Latihan (7D): Audit sisa sumber daya di $(5,\,2)$ dan uji $(4,\,2)$. Kunci: sisa (2; 0); nilai uji 74 (selisih 11).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 7D terbatas pada mencatat hasil (kendala saling meniadakan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 7D dengan tahap lanjutan Bab 7; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 7D: memakai nilai pecahan $(4{,}8889;\,2{,}4444)$ sebagai keputusan akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner latihan menulis kendala biner ke pertaksamaan saklar indikator $y_{7E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 7E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (12, 13) untuk modul surya dan aki.</li><li>Batas teknis dirumuskan sebagai $2x+5y\le 24$ dan $4x+1y\le 25$.</li><li>Kombinasi sah meninjau selisih 13{,}5556 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{7E}, y_{7E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi modul surya dan aki; plafon sumber daya ditandai $b_{7E}=(24,25)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{7E} = \max\{12x+13y \mid 2x+5y\le 24,\, 4x+1y\le 25,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 37.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7E): Kasus modul surya dan aki, $\max Z_{7E}=12x+13y$ dengan $2x+5y\le 24$ serta $4x+1y\le 25$. Optimum kontinu $(5{,}6111;\,2{,}5556)\Rightarrow 100{,}5556$; bulat $(4,\,3)\Rightarrow 87$ (selisih $13{,}5556$ / $15{,}58\%$).</li><li>Latihan (7E): Audit sisa sumber daya di $(4,\,3)$ dan uji $(3,\,3)$. Kunci: sisa (1; 6); nilai uji 75 (selisih 12).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 7E terbatas pada latihan menulis kendala biner (kendala saling meniadakan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 7E dengan tahap lanjutan Bab 7; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 7E: memakai nilai pecahan $(5{,}6111;\,2{,}5556)$ sebagai keputusan akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menilai kelayakan pangkas memeriksa cabang batas berdasarkan batas atas 127{,}6667 dan petahana 116.</p>
<h4>Tujuan</h4>
<p>Pembaca menentukan status cabang aktif atau terpangkas tanpa melewatkan optimum 116.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas atas LP memetakan bobot (13, 17) untuk modul surya dan aki.</li><li>Batas teknis dirumuskan sebagai $2x+5y\le 26$ dan $4x+1y\le 28$.</li><li>Keputusan cabang meninjau selisih 11{,}6667 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{7F}, y_{7F} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi modul surya dan aki; plafon sumber daya ditandai $b_{7F}=(26,28)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{7F} = \max\{13x+17y \mid 2x+5y\le 26,\, 4x+1y\le 28,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 38.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (7F): Kasus modul surya dan aki, $\max Z_{7F}=13x+17y$ dengan $2x+5y\le 26$ serta $4x+1y\le 28$. Optimum kontinu $(6{,}3333;\,2{,}6667)\Rightarrow 127{,}6667$; bulat $(5,\,3)\Rightarrow 116$ (selisih $11{,}6667$ / $10{,}06\%$).</li><li>Latihan (7F): Audit sisa sumber daya di $(5,\,3)$ dan uji $(4,\,3)$. Kunci: sisa (1; 5); nilai uji 103 (selisih 13).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 7F terbatas pada memeriksa cabang batas (kendala saling meniadakan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 7F dengan tahap lanjutan Bab 7; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 7F: memakai nilai pecahan $(6{,}3333;\,2{,}6667)$ sebagai keputusan akhir tanpa uji kelayakan modul surya dan aki.</p>
</details>

</details>

<details><summary><h2>Bab 8: Kendala syarat pengaktifan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan saklar biner Big-M untuk mengaitkan biaya tetap dengan batas produksi.</p>

<details><summary><h3>A. Peubah biner sebagai saklar</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan peubah biner sebagai saklar bagi rak arsip dan lemari besi (kode 8A, plafon 15 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 8A untuk rak arsip dan lemari besi berbatas (15, 10).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (7, 4) untuk rak arsip dan lemari besi.</li><li>Batas teknis dirumuskan sebagai $4x+2y\le 15$ dan $1x+3y\le 10$.</li><li>Pengecekan awal meninjau selisih 2{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{8A}, y_{8A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi rak arsip dan lemari besi; plafon sumber daya ditandai $b_{8A}=(15,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{8A} = \max\{7x+4y \mid 4x+2y\le 15,\, 1x+3y\le 10,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 39.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (8A): Kasus rak arsip dan lemari besi, $\max Z_{8A}=7x+4y$ dengan $4x+2y\le 15$ serta $1x+3y\le 10$. Optimum kontinu $(2{,}5;\,2{,}5)\Rightarrow 27{,}5$; bulat $(3,\,1)\Rightarrow 25$ (selisih $2{,}5$ / $10\%$).</li><li>Latihan (8A): Audit sisa sumber daya di $(3,\,1)$ dan uji $(2,\,1)$. Kunci: sisa (1; 4); nilai uji 18 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 8A terbatas pada peubah biner sebagai saklar (kendala syarat pengaktifan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 8A dengan tahap lanjutan Bab 8; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 8A: memakai nilai pecahan $(2{,}5;\,2{,}5)$ sebagai keputusan akhir tanpa uji kelayakan rak arsip dan lemari besi.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi contoh kasus pada rak arsip dan lemari besi berkontribusi (8; 8) di unit 40.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 48 serta optimum bulat 40.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (8, 8) untuk rak arsip dan lemari besi.</li><li>Batas teknis dirumuskan sebagai $4x+2y\le 17$ dan $1x+3y\le 13$.</li><li>Validasi angka meninjau selisih 8 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{8B}, y_{8B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi rak arsip dan lemari besi; plafon sumber daya ditandai $b_{8B}=(17,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{8B} = \max\{8x+8y \mid 4x+2y\le 17,\, 1x+3y\le 13,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 40.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (8B): Kasus rak arsip dan lemari besi, $\max Z_{8B}=8x+8y$ dengan $4x+2y\le 17$ serta $1x+3y\le 13$. Optimum kontinu $(2{,}5;\,3{,}5)\Rightarrow 48$; bulat $(1,\,4)\Rightarrow 40$ (selisih $8$ / $20\%$).</li><li>Latihan (8B): Audit sisa sumber daya di $(1,\,4)$ dan uji $(0,\,4)$. Kunci: sisa (5; 0); nilai uji 32 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 8B terbatas pada contoh kasus (kendala syarat pengaktifan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 8B dengan tahap lanjutan Bab 8; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 8B: memakai nilai pecahan $(2{,}5;\,3{,}5)$ sebagai keputusan akhir tanpa uji kelayakan rak arsip dan lemari besi.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan memeriksa hasil untuk opsi rak arsip dan lemari besi hingga sisa (1; 4) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (19; 16).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (9, 6) untuk rak arsip dan lemari besi.</li><li>Batas teknis dirumuskan sebagai $4x+2y\le 19$ dan $1x+3y\le 16$.</li><li>Sisa kapasitas meninjau selisih 4{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{8C}, y_{8C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi rak arsip dan lemari besi; plafon sumber daya ditandai $b_{8C}=(19,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{8C} = \max\{9x+6y \mid 4x+2y\le 19,\, 1x+3y\le 16,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 41.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (8C): Kasus rak arsip dan lemari besi, $\max Z_{8C}=9x+6y$ dengan $4x+2y\le 19$ serta $1x+3y\le 16$. Optimum kontinu $(2{,}5;\,4{,}5)\Rightarrow 49{,}5$; bulat $(3,\,3)\Rightarrow 45$ (selisih $4{,}5$ / $10\%$).</li><li>Latihan (8C): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (1; 4); nilai uji 36 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 8C terbatas pada memeriksa hasil (kendala syarat pengaktifan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 8C dengan tahap lanjutan Bab 8; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 8C: memakai nilai pecahan $(2{,}5;\,4{,}5)$ sebagai keputusan akhir tanpa uji kelayakan rak arsip dan lemari besi.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi menyimpulkan dari perbandingan kontinu 80 vs bulat 70.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 10 (14{,}29\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (10, 10) untuk rak arsip dan lemari besi.</li><li>Batas teknis dirumuskan sebagai $4x+2y\le 21$ dan $1x+3y\le 19$.</li><li>Ringkasan keputusan meninjau selisih 10 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{8D}, y_{8D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi rak arsip dan lemari besi; plafon sumber daya ditandai $b_{8D}=(21,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{8D} = \max\{10x+10y \mid 4x+2y\le 21,\, 1x+3y\le 19,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 42.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (8D): Kasus rak arsip dan lemari besi, $\max Z_{8D}=10x+10y$ dengan $4x+2y\le 21$ serta $1x+3y\le 19$. Optimum kontinu $(2{,}5;\,5{,}5)\Rightarrow 80$; bulat $(1,\,6)\Rightarrow 70$ (selisih $10$ / $14{,}29\%$).</li><li>Latihan (8D): Audit sisa sumber daya di $(1,\,6)$ dan uji $(0,\,6)$. Kunci: sisa (5; 0); nilai uji 60 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 8D terbatas pada menyimpulkan (kendala syarat pengaktifan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 8D dengan tahap lanjutan Bab 8; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 8D: memakai nilai pecahan $(2{,}5;\,5{,}5)$ sebagai keputusan akhir tanpa uji kelayakan rak arsip dan lemari besi.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner memeriksa cabang batas ke pertaksamaan saklar indikator $y_{8E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 8E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (11, 8) untuk rak arsip dan lemari besi.</li><li>Batas teknis dirumuskan sebagai $4x+2y\le 23$ dan $1x+3y\le 22$.</li><li>Kombinasi sah meninjau selisih 6{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{8E}, y_{8E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi rak arsip dan lemari besi; plafon sumber daya ditandai $b_{8E}=(23,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{8E} = \max\{11x+8y \mid 4x+2y\le 23,\, 1x+3y\le 22,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 43.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (8E): Kasus rak arsip dan lemari besi, $\max Z_{8E}=11x+8y$ dengan $4x+2y\le 23$ serta $1x+3y\le 22$. Optimum kontinu $(2{,}5;\,6{,}5)\Rightarrow 79{,}5$; bulat $(3,\,5)\Rightarrow 73$ (selisih $6{,}5$ / $8{,}9\%$).</li><li>Latihan (8E): Audit sisa sumber daya di $(3,\,5)$ dan uji $(2,\,5)$. Kunci: sisa (1; 4); nilai uji 62 (selisih 11).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 8E terbatas pada memeriksa cabang batas (kendala syarat pengaktifan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 8E dengan tahap lanjutan Bab 8; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 8E: memakai nilai pecahan $(2{,}5;\,6{,}5)$ sebagai keputusan akhir tanpa uji kelayakan rak arsip dan lemari besi.</p>
</details>

</details>

<details><summary><h2>Bab 9: Kendala urutan pemilihan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan syarat prasyarat logis antarproyek dalam bentuk pertaksamaan biner.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan contoh kasus bagi tenda posko dan meja darurat (kode 9A, plafon 19 dan 10).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 9A untuk tenda posko dan meja darurat berbatas (19, 10).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (6, 7) untuk tenda posko dan meja darurat.</li><li>Batas teknis dirumuskan sebagai $3x+5y\le 19$ dan $2x+2y\le 10$.</li><li>Pengecekan awal meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{9A}, y_{9A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi tenda posko dan meja darurat; plafon sumber daya ditandai $b_{9A}=(19,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{9A} = \max\{6x+7y \mid 3x+5y\le 19,\, 2x+2y\le 10,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 44.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9A): Kasus tenda posko dan meja darurat, $\max Z_{9A}=6x+7y$ dengan $3x+5y\le 19$ serta $2x+2y\le 10$. Optimum kontinu $(3;\,2)\Rightarrow 32$; bulat $(3,\,2)\Rightarrow 32$ (selisih $0$ / $0\%$).</li><li>Latihan (9A): Audit sisa sumber daya di $(3,\,2)$ dan uji $(2,\,2)$. Kunci: sisa (0; 0); nilai uji 26 (selisih 6).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 9A terbatas pada contoh kasus (kendala urutan pemilihan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 9A dengan tahap lanjutan Bab 9; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 9A: memakai nilai pecahan $(3;\,2)$ sebagai keputusan akhir tanpa uji kelayakan tenda posko dan meja darurat.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi memeriksa hasil pada tenda posko dan meja darurat berkontribusi (7; 11) di unit 45.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 48{,}5 serta optimum bulat 47.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (7, 11) untuk tenda posko dan meja darurat.</li><li>Batas teknis dirumuskan sebagai $3x+5y\le 21$ dan $2x+2y\le 13$.</li><li>Validasi angka meninjau selisih 1{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{9B}, y_{9B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi tenda posko dan meja darurat; plafon sumber daya ditandai $b_{9B}=(21,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{9B} = \max\{7x+11y \mid 3x+5y\le 21,\, 2x+2y\le 13,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 45.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9B): Kasus tenda posko dan meja darurat, $\max Z_{9B}=7x+11y$ dengan $3x+5y\le 21$ serta $2x+2y\le 13$. Optimum kontinu $(5{,}75;\,0{,}75)\Rightarrow 48{,}5$; bulat $(2,\,3)\Rightarrow 47$ (selisih $1{,}5$ / $3{,}19\%$).</li><li>Latihan (9B): Audit sisa sumber daya di $(2,\,3)$ dan uji $(1,\,3)$. Kunci: sisa (0; 3); nilai uji 40 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 9B terbatas pada memeriksa hasil (kendala urutan pemilihan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 9B dengan tahap lanjutan Bab 9; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 9B: memakai nilai pecahan $(5{,}75;\,0{,}75)$ sebagai keputusan akhir tanpa uji kelayakan tenda posko dan meja darurat.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menyimpulkan untuk opsi tenda posko dan meja darurat hingga sisa (0; 2) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (23; 16).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (8, 9) untuk tenda posko dan meja darurat.</li><li>Batas teknis dirumuskan sebagai $3x+5y\le 23$ dan $2x+2y\le 16$.</li><li>Sisa kapasitas meninjau selisih 4{,}3333 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{9C}, y_{9C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi tenda posko dan meja darurat; plafon sumber daya ditandai $b_{9C}=(23,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{9C} = \max\{8x+9y \mid 3x+5y\le 23,\, 2x+2y\le 16,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 46.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9C): Kasus tenda posko dan meja darurat, $\max Z_{9C}=8x+9y$ dengan $3x+5y\le 23$ serta $2x+2y\le 16$. Optimum kontinu $(7{,}6667;\,0)\Rightarrow 61{,}3333$; bulat $(6,\,1)\Rightarrow 57$ (selisih $4{,}3333$ / $7{,}6\%$).</li><li>Latihan (9C): Audit sisa sumber daya di $(6,\,1)$ dan uji $(5,\,1)$. Kunci: sisa (0; 2); nilai uji 49 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 9C terbatas pada menyimpulkan (kendala urutan pemilihan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 9C dengan tahap lanjutan Bab 9; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 9C: memakai nilai pecahan $(7{,}6667;\,0)$ sebagai keputusan akhir tanpa uji kelayakan tenda posko dan meja darurat.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi mencatat hasil dari perbandingan kontinu 75 vs bulat 72.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 3 (4{,}17\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (9, 13) untuk tenda posko dan meja darurat.</li><li>Batas teknis dirumuskan sebagai $3x+5y\le 25$ dan $2x+2y\le 19$.</li><li>Ringkasan keputusan meninjau selisih 3 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{9D}, y_{9D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi tenda posko dan meja darurat; plafon sumber daya ditandai $b_{9D}=(25,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{9D} = \max\{9x+13y \mid 3x+5y\le 25,\, 2x+2y\le 19,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 47.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9D): Kasus tenda posko dan meja darurat, $\max Z_{9D}=9x+13y$ dengan $3x+5y\le 25$ serta $2x+2y\le 19$. Optimum kontinu $(8{,}3333;\,0)\Rightarrow 75$; bulat $(8,\,0)\Rightarrow 72$ (selisih $3$ / $4{,}17\%$).</li><li>Latihan (9D): Audit sisa sumber daya di $(8,\,0)$ dan uji $(7,\,0)$. Kunci: sisa (1; 3); nilai uji 63 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 9D terbatas pada mencatat hasil (kendala urutan pemilihan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 9D dengan tahap lanjutan Bab 9; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 9D: memakai nilai pecahan $(8{,}3333;\,0)$ sebagai keputusan akhir tanpa uji kelayakan tenda posko dan meja darurat.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner latihan menulis kendala biner ke pertaksamaan saklar indikator $y_{9E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 9E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (10, 11) untuk tenda posko dan meja darurat.</li><li>Batas teknis dirumuskan sebagai $3x+5y\le 27$ dan $2x+2y\le 22$.</li><li>Kombinasi sah meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{9E}, y_{9E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi tenda posko dan meja darurat; plafon sumber daya ditandai $b_{9E}=(27,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{9E} = \max\{10x+11y \mid 3x+5y\le 27,\, 2x+2y\le 22,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 48.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (9E): Kasus tenda posko dan meja darurat, $\max Z_{9E}=10x+11y$ dengan $3x+5y\le 27$ serta $2x+2y\le 22$. Optimum kontinu $(9;\,0)\Rightarrow 90$; bulat $(9,\,0)\Rightarrow 90$ (selisih $0$ / $0\%$).</li><li>Latihan (9E): Audit sisa sumber daya di $(9,\,0)$ dan uji $(8,\,0)$. Kunci: sisa (0; 4); nilai uji 80 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 9E terbatas pada latihan menulis kendala biner (kendala urutan pemilihan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 9E dengan tahap lanjutan Bab 9; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 9E: memakai nilai pecahan $(9;\,0)$ sebagai keputusan akhir tanpa uji kelayakan tenda posko dan meja darurat.</p>
</details>

</details>

<details><summary><h2>Bab 10: Model pemilihan proyek terbatas anggaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas masalah ransel biner 0-1 untuk portofolio proyek di bawah plafon dana.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan contoh kasus bagi printer termal dan pemindai (kode 10A, plafon 8 dan 17).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 10A untuk printer termal dan pemindai berbatas (8, 17).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (5, 8) untuk printer termal dan pemindai.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 8$ dan $3x+4y\le 17$.</li><li>Pengecekan awal meninjau selisih 2 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{10A}, y_{10A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi printer termal dan pemindai; plafon sumber daya ditandai $b_{10A}=(8,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{10A} = \max\{5x+8y \mid 2x+1y\le 8,\, 3x+4y\le 17,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 49.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10A): Portofolio 4 proyek berbiaya [4, 5, 3, 6] dan bernilai [40, 48, 28, 55] pada anggaran 10 mencapai puncak di vektor biner (1, 0, 0, 1) dengan nilai total 95.</li><li>Latihan (10A): Bandingkan vektor (1, 1, 0, 0) terhadap (1, 0, 0, 1). Kunci: biaya 9 layak, tetapi nilainya hanya 88 (tertinggal 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 10A terbatas pada contoh kasus (model pemilihan proyek terbatas anggaran); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 10A dengan tahap lanjutan Bab 10; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 10A: memakai nilai pecahan $(0;\,4{,}25)$ sebagai keputusan akhir tanpa uji kelayakan printer termal dan pemindai.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi memeriksa hasil pada printer termal dan pemindai berkontribusi (6; 12) di unit 50.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 60 serta optimum bulat 60.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (6, 12) untuk printer termal dan pemindai.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 10$ dan $3x+4y\le 20$.</li><li>Validasi angka meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{10B}, y_{10B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi printer termal dan pemindai; plafon sumber daya ditandai $b_{10B}=(10,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{10B} = \max\{6x+12y \mid 2x+1y\le 10,\, 3x+4y\le 20,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 50.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10B): Kasus printer termal dan pemindai, $\max Z_{10B}=6x+12y$ dengan $2x+1y\le 10$ serta $3x+4y\le 20$. Optimum kontinu $(0;\,5)\Rightarrow 60$; bulat $(0,\,5)\Rightarrow 60$ (selisih $0$ / $0\%$).</li><li>Latihan (10B): Audit sisa sumber daya di $(0,\,5)$ dan uji $(0,\,5)$. Kunci: sisa (5; 0); nilai uji 60 (selisih 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 10B terbatas pada memeriksa hasil (model pemilihan proyek terbatas anggaran); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 10B dengan tahap lanjutan Bab 10; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 10B: memakai nilai pecahan $(0;\,5)$ sebagai keputusan akhir tanpa uji kelayakan printer termal dan pemindai.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menyimpulkan untuk opsi printer termal dan pemindai hingga sisa (5; 0) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (12; 23).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (7, 10) untuk printer termal dan pemindai.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 12$ dan $3x+4y\le 23$.</li><li>Sisa kapasitas meninjau selisih 0{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{10C}, y_{10C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi printer termal dan pemindai; plafon sumber daya ditandai $b_{10C}=(12,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{10C} = \max\{7x+10y \mid 2x+1y\le 12,\, 3x+4y\le 23,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 51.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10C): Kasus printer termal dan pemindai, $\max Z_{10C}=7x+10y$ dengan $2x+1y\le 12$ serta $3x+4y\le 23$. Optimum kontinu $(0;\,5{,}75)\Rightarrow 57{,}5$; bulat $(1,\,5)\Rightarrow 57$ (selisih $0{,}5$ / $0{,}88\%$).</li><li>Latihan (10C): Audit sisa sumber daya di $(1,\,5)$ dan uji $(0,\,5)$. Kunci: sisa (5; 0); nilai uji 50 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 10C terbatas pada menyimpulkan (model pemilihan proyek terbatas anggaran); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 10C dengan tahap lanjutan Bab 10; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 10C: memakai nilai pecahan $(0;\,5{,}75)$ sebagai keputusan akhir tanpa uji kelayakan printer termal dan pemindai.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi mencatat hasil dari perbandingan kontinu 91 vs bulat 86.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 5 (5{,}81\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (8, 14) untuk printer termal dan pemindai.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 14$ dan $3x+4y\le 26$.</li><li>Ringkasan keputusan meninjau selisih 5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{10D}, y_{10D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi printer termal dan pemindai; plafon sumber daya ditandai $b_{10D}=(14,26)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{10D} = \max\{8x+14y \mid 2x+1y\le 14,\, 3x+4y\le 26,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 52.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10D): Kasus printer termal dan pemindai, $\max Z_{10D}=8x+14y$ dengan $2x+1y\le 14$ serta $3x+4y\le 26$. Optimum kontinu $(0;\,6{,}5)\Rightarrow 91$; bulat $(2,\,5)\Rightarrow 86$ (selisih $5$ / $5{,}81\%$).</li><li>Latihan (10D): Audit sisa sumber daya di $(2,\,5)$ dan uji $(1,\,5)$. Kunci: sisa (5; 0); nilai uji 78 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 10D terbatas pada mencatat hasil (model pemilihan proyek terbatas anggaran); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 10D dengan tahap lanjutan Bab 10; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 10D: memakai nilai pecahan $(0;\,6{,}5)$ sebagai keputusan akhir tanpa uji kelayakan printer termal dan pemindai.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner latihan menulis kendala biner ke pertaksamaan saklar indikator $y_{10E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 10E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (9, 12) untuk printer termal dan pemindai.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 16$ dan $3x+4y\le 29$.</li><li>Kombinasi sah meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{10E}, y_{10E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi printer termal dan pemindai; plafon sumber daya ditandai $b_{10E}=(16,29)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{10E} = \max\{9x+12y \mid 2x+1y\le 16,\, 3x+4y\le 29,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 53.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10E): Kasus printer termal dan pemindai, $\max Z_{10E}=9x+12y$ dengan $2x+1y\le 16$ serta $3x+4y\le 29$. Optimum kontinu $(7;\,2)\Rightarrow 87$; bulat $(3,\,5)\Rightarrow 87$ (selisih $0$ / $0\%$).</li><li>Latihan (10E): Audit sisa sumber daya di $(3,\,5)$ dan uji $(2,\,5)$. Kunci: sisa (5; 0); nilai uji 78 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 10E terbatas pada latihan menulis kendala biner (model pemilihan proyek terbatas anggaran); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 10E dengan tahap lanjutan Bab 10; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 10E: memakai nilai pecahan $(7;\,2)$ sebagai keputusan akhir tanpa uji kelayakan printer termal dan pemindai.</p>
</details>

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menilai kelayakan pangkas memeriksa cabang batas berdasarkan batas atas 128 dan petahana 128.</p>
<h4>Tujuan</h4>
<p>Pembaca menentukan status cabang aktif atau terpangkas tanpa melewatkan optimum 128.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas atas LP memetakan bobot (10, 16) untuk printer termal dan pemindai.</li><li>Batas teknis dirumuskan sebagai $2x+1y\le 18$ dan $3x+4y\le 32$.</li><li>Keputusan cabang meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{10F}, y_{10F} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi printer termal dan pemindai; plafon sumber daya ditandai $b_{10F}=(18,32)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{10F} = \max\{10x+16y \mid 2x+1y\le 18,\, 3x+4y\le 32,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 54.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (10F): Kasus printer termal dan pemindai, $\max Z_{10F}=10x+16y$ dengan $2x+1y\le 18$ serta $3x+4y\le 32$. Optimum kontinu $(0;\,8)\Rightarrow 128$; bulat $(0,\,8)\Rightarrow 128$ (selisih $0$ / $0\%$).</li><li>Latihan (10F): Audit sisa sumber daya di $(0,\,8)$ dan uji $(0,\,8)$. Kunci: sisa (10; 0); nilai uji 128 (selisih 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 10F terbatas pada memeriksa cabang batas (model pemilihan proyek terbatas anggaran); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 10F dengan tahap lanjutan Bab 10; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 10F: memakai nilai pecahan $(0;\,8)$ sebagai keputusan akhir tanpa uji kelayakan printer termal dan pemindai.</p>
</details>

</details>

<details><summary><h2>Bab 11: Tabel cabang dan batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan format tabel iterasi simpul, batas LP, status bulat, dan nilai petahana.</p>

<details><summary><h3>A. Kolom simpul</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan kolom simpul bagi pompa irigasi dan selang (kode 11A, plafon 21 dan 9).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 11A untuk pompa irigasi dan selang berbatas (21, 9).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (9, 5) untuk pompa irigasi dan selang.</li><li>Batas teknis dirumuskan sebagai $5x+3y\le 21$ dan $1x+2y\le 9$.</li><li>Pengecekan awal meninjau selisih 0{,}8 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{11A}, y_{11A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi pompa irigasi dan selang; plafon sumber daya ditandai $b_{11A}=(21,9)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{11A} = \max\{9x+5y \mid 5x+3y\le 21,\, 1x+2y\le 9,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 55.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11A): Kasus pompa irigasi dan selang, $\max Z_{11A}=9x+5y$ dengan $5x+3y\le 21$ serta $1x+2y\le 9$. Optimum kontinu $(4{,}2;\,0)\Rightarrow 37{,}8$; bulat $(3,\,2)\Rightarrow 37$ (selisih $0{,}8$ / $2{,}16\%$).</li><li>Latihan (11A): Audit sisa sumber daya di $(3,\,2)$ dan uji $(2,\,2)$. Kunci: sisa (0; 2); nilai uji 28 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 11A terbatas pada kolom simpul (tabel cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 11A dengan tahap lanjutan Bab 11; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 11A: memakai nilai pecahan $(4{,}2;\,0)$ sebagai keputusan akhir tanpa uji kelayakan pompa irigasi dan selang.</p>
</details>

<details><summary><h3>B. Kolom batas</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi kolom batas pada pompa irigasi dan selang berkontribusi (10; 9) di unit 56.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 61{,}8571 serta optimum bulat 56.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (10, 9) untuk pompa irigasi dan selang.</li><li>Batas teknis dirumuskan sebagai $5x+3y\le 23$ dan $1x+2y\le 12$.</li><li>Validasi angka meninjau selisih 5{,}8571 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{11B}, y_{11B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi pompa irigasi dan selang; plafon sumber daya ditandai $b_{11B}=(23,12)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{11B} = \max\{10x+9y \mid 5x+3y\le 23,\, 1x+2y\le 12,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 56.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11B): Kasus pompa irigasi dan selang, $\max Z_{11B}=10x+9y$ dengan $5x+3y\le 23$ serta $1x+2y\le 12$. Optimum kontinu $(1{,}4286;\,5{,}2857)\Rightarrow 61{,}8571$; bulat $(2,\,4)\Rightarrow 56$ (selisih $5{,}8571$ / $10{,}46\%$).</li><li>Latihan (11B): Audit sisa sumber daya di $(2,\,4)$ dan uji $(1,\,4)$. Kunci: sisa (1; 2); nilai uji 46 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 11B terbatas pada kolom batas (tabel cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 11B dengan tahap lanjutan Bab 11; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 11B: memakai nilai pecahan $(1{,}4286;\,5{,}2857)$ sebagai keputusan akhir tanpa uji kelayakan pompa irigasi dan selang.</p>
</details>

<details><summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan contoh pengisian untuk opsi pompa irigasi dan selang hingga sisa (0; 3) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (25; 15).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (11, 7) untuk pompa irigasi dan selang.</li><li>Batas teknis dirumuskan sebagai $5x+3y\le 25$ dan $1x+2y\le 15$.</li><li>Sisa kapasitas meninjau selisih 0{,}8571 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{11C}, y_{11C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi pompa irigasi dan selang; plafon sumber daya ditandai $b_{11C}=(25,15)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{11C} = \max\{11x+7y \mid 5x+3y\le 25,\, 1x+2y\le 15,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 57.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11C): Kasus pompa irigasi dan selang, $\max Z_{11C}=11x+7y$ dengan $5x+3y\le 25$ serta $1x+2y\le 15$. Optimum kontinu $(0{,}7143;\,7{,}1429)\Rightarrow 57{,}8571$; bulat $(2,\,5)\Rightarrow 57$ (selisih $0{,}8571$ / $1{,}5\%$).</li><li>Latihan (11C): Audit sisa sumber daya di $(2,\,5)$ dan uji $(1,\,5)$. Kunci: sisa (0; 3); nilai uji 46 (selisih 11).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 11C terbatas pada contoh pengisian (tabel cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 11C dengan tahap lanjutan Bab 11; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 11C: memakai nilai pecahan $(0{,}7143;\,7{,}1429)$ sebagai keputusan akhir tanpa uji kelayakan pompa irigasi dan selang.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi memeriksa hasil dari perbandingan kontinu 99 vs bulat 99.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 0 (0\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (12, 11) untuk pompa irigasi dan selang.</li><li>Batas teknis dirumuskan sebagai $5x+3y\le 27$ dan $1x+2y\le 18$.</li><li>Ringkasan keputusan meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{11D}, y_{11D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi pompa irigasi dan selang; plafon sumber daya ditandai $b_{11D}=(27,18)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{11D} = \max\{12x+11y \mid 5x+3y\le 27,\, 1x+2y\le 18,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 58.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11D): Kasus pompa irigasi dan selang, $\max Z_{11D}=12x+11y$ dengan $5x+3y\le 27$ serta $1x+2y\le 18$. Optimum kontinu $(0;\,9)\Rightarrow 99$; bulat $(0,\,9)\Rightarrow 99$ (selisih $0$ / $0\%$).</li><li>Latihan (11D): Audit sisa sumber daya di $(0,\,9)$ dan uji $(0,\,9)$. Kunci: sisa (0; 0); nilai uji 99 (selisih 0).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 11D terbatas pada memeriksa hasil (tabel cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 11D dengan tahap lanjutan Bab 11; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 11D: memakai nilai pecahan $(0;\,9)$ sebagai keputusan akhir tanpa uji kelayakan pompa irigasi dan selang.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner memeriksa cabang batas ke pertaksamaan saklar indikator $y_{11E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 11E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (13, 9) untuk pompa irigasi dan selang.</li><li>Batas teknis dirumuskan sebagai $5x+3y\le 29$ dan $1x+2y\le 21$.</li><li>Kombinasi sah meninjau selisih 2 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{11E}, y_{11E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi pompa irigasi dan selang; plafon sumber daya ditandai $b_{11E}=(29,21)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{11E} = \max\{13x+9y \mid 5x+3y\le 29,\, 1x+2y\le 21,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 59.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (11E): Kasus pompa irigasi dan selang, $\max Z_{11E}=13x+9y$ dengan $5x+3y\le 29$ serta $1x+2y\le 21$. Optimum kontinu $(0;\,9{,}6667)\Rightarrow 87$; bulat $(1,\,8)\Rightarrow 85$ (selisih $2$ / $2{,}35\%$).</li><li>Latihan (11E): Audit sisa sumber daya di $(1,\,8)$ dan uji $(0,\,8)$. Kunci: sisa (0; 4); nilai uji 72 (selisih 13).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 11E terbatas pada memeriksa cabang batas (tabel cabang dan batas); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 11E dengan tahap lanjutan Bab 11; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 11E: memakai nilai pecahan $(0;\,9{,}6667)$ sebagai keputusan akhir tanpa uji kelayakan pompa irigasi dan selang.</p>
</details>

</details>

<details><summary><h2>Bab 12: Kesalahan umum pemrograman integer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis jebakan pembulatan, salah tanda prasyarat, serta pemangkasan simpul keliru.</p>

<details><summary><h3>A. Membulatkan tanpa memeriksa kendala</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan membulatkan tanpa memeriksa kendala bagi kotak obat dan tandu (kode 12A, plafon 13 dan 18).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 12A untuk kotak obat dan tandu berbatas (13, 18).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (3, 7) untuk kotak obat dan tandu.</li><li>Batas teknis dirumuskan sebagai $1x+4y\le 13$ dan $4x+3y\le 18$.</li><li>Pengecekan awal meninjau selisih 1{,}9231 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{12A}, y_{12A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kotak obat dan tandu; plafon sumber daya ditandai $b_{12A}=(13,18)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{12A} = \max\{3x+7y \mid 1x+4y\le 13,\, 4x+3y\le 18,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 60.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12A): Kasus kotak obat dan tandu, $\max Z_{12A}=3x+7y$ dengan $1x+4y\le 13$ serta $4x+3y\le 18$. Optimum kontinu $(2{,}5385;\,2{,}6154)\Rightarrow 25{,}9231$; bulat $(1,\,3)\Rightarrow 24$ (selisih $1{,}9231$ / $8{,}01\%$).</li><li>Latihan (12A): Audit sisa sumber daya di $(1,\,3)$ dan uji $(0,\,3)$. Kunci: sisa (0; 5); nilai uji 21 (selisih 3).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 12A terbatas pada membulatkan tanpa memeriksa kendala (kesalahan umum pemrograman integer); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 12A dengan tahap lanjutan Bab 12; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 12A: memakai nilai pecahan $(2{,}5385;\,2{,}6154)$ sebagai keputusan akhir tanpa uji kelayakan kotak obat dan tandu.</p>
</details>

<details><summary><h3>B. Salah tanda kendala biner</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi salah tanda kendala biner pada kotak obat dan tandu berkontribusi (4; 11) di unit 61.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 45 serta optimum bulat 45.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (4, 11) untuk kotak obat dan tandu.</li><li>Batas teknis dirumuskan sebagai $1x+4y\le 15$ dan $4x+3y\le 21$.</li><li>Validasi angka meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{12B}, y_{12B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kotak obat dan tandu; plafon sumber daya ditandai $b_{12B}=(15,21)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{12B} = \max\{4x+11y \mid 1x+4y\le 15,\, 4x+3y\le 21,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 61.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12B): Kasus kotak obat dan tandu, $\max Z_{12B}=4x+11y$ dengan $1x+4y\le 15$ serta $4x+3y\le 21$. Optimum kontinu $(3;\,3)\Rightarrow 45$; bulat $(3,\,3)\Rightarrow 45$ (selisih $0$ / $0\%$).</li><li>Latihan (12B): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (0; 0); nilai uji 41 (selisih 4).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 12B terbatas pada salah tanda kendala biner (kesalahan umum pemrograman integer); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 12B dengan tahap lanjutan Bab 12; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 12B: memakai nilai pecahan $(3;\,3)$ sebagai keputusan akhir tanpa uji kelayakan kotak obat dan tandu.</p>
</details>

<details><summary><h3>C. Salah memilih simpul</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan salah memilih simpul untuk opsi kotak obat dan tandu hingga sisa (2; 3) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (17; 24).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (5, 9) untuk kotak obat dan tandu.</li><li>Batas teknis dirumuskan sebagai $1x+4y\le 17$ dan $4x+3y\le 24$.</li><li>Sisa kapasitas meninjau selisih 5{,}7692 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{12C}, y_{12C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kotak obat dan tandu; plafon sumber daya ditandai $b_{12C}=(17,24)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{12C} = \max\{5x+9y \mid 1x+4y\le 17,\, 4x+3y\le 24,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 62.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12C): Kasus kotak obat dan tandu, $\max Z_{12C}=5x+9y$ dengan $1x+4y\le 17$ serta $4x+3y\le 24$. Optimum kontinu $(3{,}4615;\,3{,}3846)\Rightarrow 47{,}7692$; bulat $(3,\,3)\Rightarrow 42$ (selisih $5{,}7692$ / $13{,}74\%$).</li><li>Latihan (12C): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (2; 3); nilai uji 37 (selisih 5).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 12C terbatas pada salah memilih simpul (kesalahan umum pemrograman integer); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 12C dengan tahap lanjutan Bab 12; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 12C: memakai nilai pecahan $(3{,}4615;\,3{,}3846)$ sebagai keputusan akhir tanpa uji kelayakan kotak obat dan tandu.</p>
</details>

<details><summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi cara memperbaiki dari perbandingan kontinu 72{,}5385 vs bulat 70.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 2{,}5385 (3{,}63\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (6, 13) untuk kotak obat dan tandu.</li><li>Batas teknis dirumuskan sebagai $1x+4y\le 19$ dan $4x+3y\le 27$.</li><li>Ringkasan keputusan meninjau selisih 2{,}5385 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{12D}, y_{12D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kotak obat dan tandu; plafon sumber daya ditandai $b_{12D}=(19,27)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{12D} = \max\{6x+13y \mid 1x+4y\le 19,\, 4x+3y\le 27,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 63.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12D): Kasus kotak obat dan tandu, $\max Z_{12D}=6x+13y$ dengan $1x+4y\le 19$ serta $4x+3y\le 27$. Optimum kontinu $(3{,}9231;\,3{,}7692)\Rightarrow 72{,}5385$; bulat $(3,\,4)\Rightarrow 70$ (selisih $2{,}5385$ / $3{,}63\%$).</li><li>Latihan (12D): Audit sisa sumber daya di $(3,\,4)$ dan uji $(2,\,4)$. Kunci: sisa (0; 3); nilai uji 64 (selisih 6).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 12D terbatas pada cara memperbaiki (kesalahan umum pemrograman integer); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 12D dengan tahap lanjutan Bab 12; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 12D: memakai nilai pecahan $(3{,}9231;\,3{,}7692)$ sebagai keputusan akhir tanpa uji kelayakan kotak obat dan tandu.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner mencatat hasil ke pertaksamaan saklar indikator $y_{12E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 12E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (7, 11) untuk kotak obat dan tandu.</li><li>Batas teknis dirumuskan sebagai $1x+4y\le 21$ dan $4x+3y\le 30$.</li><li>Kombinasi sah meninjau selisih 4{,}3846 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{12E}, y_{12E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi kotak obat dan tandu; plafon sumber daya ditandai $b_{12E}=(21,30)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{12E} = \max\{7x+11y \mid 1x+4y\le 21,\, 4x+3y\le 30,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 64.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (12E): Kasus kotak obat dan tandu, $\max Z_{12E}=7x+11y$ dengan $1x+4y\le 21$ serta $4x+3y\le 30$. Optimum kontinu $(4{,}3846;\,4{,}1538)\Rightarrow 76{,}3846$; bulat $(4,\,4)\Rightarrow 72$ (selisih $4{,}3846$ / $6{,}09\%$).</li><li>Latihan (12E): Audit sisa sumber daya di $(4,\,4)$ dan uji $(3,\,4)$. Kunci: sisa (1; 2); nilai uji 65 (selisih 7).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 12E terbatas pada mencatat hasil (kesalahan umum pemrograman integer); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 12E dengan tahap lanjutan Bab 12; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 12E: memakai nilai pecahan $(4{,}3846;\,4{,}1538)$ sebagai keputusan akhir tanpa uji kelayakan kotak obat dan tandu.</p>
</details>

</details>

<details><summary><h2>Bab 13: Latihan peubah bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan soal latihan terhitung dua, tiga, dan campuran peubah bilangan bulat.</p>

<details><summary><h3>A. Soal dua peubah</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan soal dua peubah bagi genset mini dan lampu menara (kode 13A, plafon 10 dan 19).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 13A untuk genset mini dan lampu menara berbatas (10, 19).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (8, 6) untuk genset mini dan lampu menara.</li><li>Batas teknis dirumuskan sebagai $3x+1y\le 10$ dan $2x+5y\le 19$.</li><li>Pengecekan awal meninjau selisih 2{,}1538 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{13A}, y_{13A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi genset mini dan lampu menara; plafon sumber daya ditandai $b_{13A}=(10,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{13A} = \max\{8x+6y \mid 3x+1y\le 10,\, 2x+5y\le 19,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 65.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13A): Kasus genset mini dan lampu menara, $\max Z_{13A}=8x+6y$ dengan $3x+1y\le 10$ serta $2x+5y\le 19$. Optimum kontinu $(2{,}3846;\,2{,}8462)\Rightarrow 36{,}1538$; bulat $(2,\,3)\Rightarrow 34$ (selisih $2{,}1538$ / $6{,}33\%$).</li><li>Latihan (13A): Audit sisa sumber daya di $(2,\,3)$ dan uji $(1,\,3)$. Kunci: sisa (1; 0); nilai uji 26 (selisih 8).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 13A terbatas pada soal dua peubah (latihan peubah bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 13A dengan tahap lanjutan Bab 13; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 13A: memakai nilai pecahan $(2{,}3846;\,2{,}8462)$ sebagai keputusan akhir tanpa uji kelayakan genset mini dan lampu menara.</p>
</details>

<details><summary><h3>B. Soal tiga peubah</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi soal tiga peubah pada genset mini dan lampu menara berkontribusi (9; 10) di unit 66.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 58{,}6154 serta optimum bulat 57.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (9, 10) untuk genset mini dan lampu menara.</li><li>Batas teknis dirumuskan sebagai $3x+1y\le 12$ dan $2x+5y\le 22$.</li><li>Validasi angka meninjau selisih 1{,}6154 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{13B}, y_{13B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi genset mini dan lampu menara; plafon sumber daya ditandai $b_{13B}=(12,22)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{13B} = \max\{9x+10y \mid 3x+1y\le 12,\, 2x+5y\le 22,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 66.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13B): Kasus genset mini dan lampu menara, $\max Z_{13B}=9x+10y$ dengan $3x+1y\le 12$ serta $2x+5y\le 22$. Optimum kontinu $(2{,}9231;\,3{,}2308)\Rightarrow 58{,}6154$; bulat $(3,\,3)\Rightarrow 57$ (selisih $1{,}6154$ / $2{,}83\%$).</li><li>Latihan (13B): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (0; 1); nilai uji 48 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 13B terbatas pada soal tiga peubah (latihan peubah bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 13B dengan tahap lanjutan Bab 13; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 13B: memakai nilai pecahan $(2{,}9231;\,3{,}2308)$ sebagai keputusan akhir tanpa uji kelayakan genset mini dan lampu menara.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan soal campuran untuk opsi genset mini dan lampu menara hingga sisa (0; 7) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (14; 25).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (10, 8) untuk genset mini dan lampu menara.</li><li>Batas teknis dirumuskan sebagai $3x+1y\le 14$ dan $2x+5y\le 25$.</li><li>Sisa kapasitas meninjau selisih 7{,}5385 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{13C}, y_{13C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi genset mini dan lampu menara; plafon sumber daya ditandai $b_{13C}=(14,25)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{13C} = \max\{10x+8y \mid 3x+1y\le 14,\, 2x+5y\le 25,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 67.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13C): Kasus genset mini dan lampu menara, $\max Z_{13C}=10x+8y$ dengan $3x+1y\le 14$ serta $2x+5y\le 25$. Optimum kontinu $(3{,}4615;\,3{,}6154)\Rightarrow 63{,}5385$; bulat $(4,\,2)\Rightarrow 56$ (selisih $7{,}5385$ / $13{,}46\%$).</li><li>Latihan (13C): Audit sisa sumber daya di $(4,\,2)$ dan uji $(3,\,2)$. Kunci: sisa (0; 7); nilai uji 46 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 13C terbatas pada soal campuran (latihan peubah bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 13C dengan tahap lanjutan Bab 13; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 13C: memakai nilai pecahan $(3{,}4615;\,3{,}6154)$ sebagai keputusan akhir tanpa uji kelayakan genset mini dan lampu menara.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi pembahasan dari perbandingan kontinu 92 vs bulat 92.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 0 (0\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (11, 12) untuk genset mini dan lampu menara.</li><li>Batas teknis dirumuskan sebagai $3x+1y\le 16$ dan $2x+5y\le 28$.</li><li>Ringkasan keputusan meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{13D}, y_{13D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi genset mini dan lampu menara; plafon sumber daya ditandai $b_{13D}=(16,28)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{13D} = \max\{11x+12y \mid 3x+1y\le 16,\, 2x+5y\le 28,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 68.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13D): Kasus genset mini dan lampu menara, $\max Z_{13D}=11x+12y$ dengan $3x+1y\le 16$ serta $2x+5y\le 28$. Optimum kontinu $(4;\,4)\Rightarrow 92$; bulat $(4,\,4)\Rightarrow 92$ (selisih $0$ / $0\%$).</li><li>Latihan (13D): Audit sisa sumber daya di $(4,\,4)$ dan uji $(3,\,4)$. Kunci: sisa (0; 0); nilai uji 81 (selisih 11).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 13D terbatas pada pembahasan (latihan peubah bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 13D dengan tahap lanjutan Bab 13; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 13D: memakai nilai pecahan $(4;\,4)$ sebagai keputusan akhir tanpa uji kelayakan genset mini dan lampu menara.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner latihan menulis kendala biner ke pertaksamaan saklar indikator $y_{13E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 13E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (12, 10) untuk genset mini dan lampu menara.</li><li>Batas teknis dirumuskan sebagai $3x+1y\le 18$ dan $2x+5y\le 31$.</li><li>Kombinasi sah meninjau selisih 8{,}3077 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{13E}, y_{13E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi genset mini dan lampu menara; plafon sumber daya ditandai $b_{13E}=(18,31)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{13E} = \max\{12x+10y \mid 3x+1y\le 18,\, 2x+5y\le 31,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 69.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13E): Kasus genset mini dan lampu menara, $\max Z_{13E}=12x+10y$ dengan $3x+1y\le 18$ serta $2x+5y\le 31$. Optimum kontinu $(4{,}5385;\,4{,}3846)\Rightarrow 98{,}3077$; bulat $(5,\,3)\Rightarrow 90$ (selisih $8{,}3077$ / $9{,}23\%$).</li><li>Latihan (13E): Audit sisa sumber daya di $(5,\,3)$ dan uji $(4,\,3)$. Kunci: sisa (0; 6); nilai uji 78 (selisih 12).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 13E terbatas pada latihan menulis kendala biner (latihan peubah bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 13E dengan tahap lanjutan Bab 13; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 13E: memakai nilai pecahan $(4{,}5385;\,4{,}3846)$ sebagai keputusan akhir tanpa uji kelayakan genset mini dan lampu menara.</p>
</details>

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menilai kelayakan pangkas memeriksa cabang batas berdasarkan batas atas 132{,}7692 dan petahana 122.</p>
<h4>Tujuan</h4>
<p>Pembaca menentukan status cabang aktif atau terpangkas tanpa melewatkan optimum 122.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas atas LP memetakan bobot (13, 14) untuk genset mini dan lampu menara.</li><li>Batas teknis dirumuskan sebagai $3x+1y\le 20$ dan $2x+5y\le 34$.</li><li>Keputusan cabang meninjau selisih 10{,}7692 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{13F}, y_{13F} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi genset mini dan lampu menara; plafon sumber daya ditandai $b_{13F}=(20,34)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{13F} = \max\{13x+14y \mid 3x+1y\le 20,\, 2x+5y\le 34,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 70.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (13F): Kasus genset mini dan lampu menara, $\max Z_{13F}=13x+14y$ dengan $3x+1y\le 20$ serta $2x+5y\le 34$. Optimum kontinu $(5{,}0769;\,4{,}7692)\Rightarrow 132{,}7692$; bulat $(4,\,5)\Rightarrow 122$ (selisih $10{,}7692$ / $8{,}83\%$).</li><li>Latihan (13F): Audit sisa sumber daya di $(4,\,5)$ dan uji $(3,\,5)$. Kunci: sisa (3; 1); nilai uji 109 (selisih 13).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 13F terbatas pada memeriksa cabang batas (latihan peubah bulat); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 13F dengan tahap lanjutan Bab 13; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 13F: memakai nilai pecahan $(5{,}0769;\,4{,}7692)$ sebagai keputusan akhir tanpa uji kelayakan genset mini dan lampu menara.</p>
</details>

</details>

<details><summary><h2>Bab 14: Latihan peubah biner</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perumusan pilihan eksklusif, prasyarat, dan anggaran pada peubah 0-1.</p>

<details><summary><h3>A. Soal dua pilihan</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan soal dua pilihan bagi server rak dan switch jaringan (kode 14A, plafon 19 dan 9).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 14A untuk server rak dan switch jaringan berbatas (19, 9).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (10, 6) untuk server rak dan switch jaringan.</li><li>Batas teknis dirumuskan sebagai $4x+3y\le 19$ dan $1x+2y\le 9$.</li><li>Pengecekan awal meninjau selisih 1{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{14A}, y_{14A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi server rak dan switch jaringan; plafon sumber daya ditandai $b_{14A}=(19,9)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{14A} = \max\{10x+6y \mid 4x+3y\le 19,\, 1x+2y\le 9,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 71.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14A): Kasus server rak dan switch jaringan, $\max Z_{14A}=10x+6y$ dengan $4x+3y\le 19$ serta $1x+2y\le 9$. Optimum kontinu $(4{,}75;\,0)\Rightarrow 47{,}5$; bulat $(4,\,1)\Rightarrow 46$ (selisih $1{,}5$ / $3{,}26\%$).</li><li>Latihan (14A): Audit sisa sumber daya di $(4,\,1)$ dan uji $(3,\,1)$. Kunci: sisa (0; 3); nilai uji 36 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 14A terbatas pada soal dua pilihan (latihan peubah biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 14A dengan tahap lanjutan Bab 14; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 14A: memakai nilai pecahan $(4{,}75;\,0)$ sebagai keputusan akhir tanpa uji kelayakan server rak dan switch jaringan.</p>
</details>

<details><summary><h3>B. Soal empat pilihan</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi soal empat pilihan pada server rak dan switch jaringan berkontribusi (11; 10) di unit 72.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 67{,}2 serta optimum bulat 63.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (11, 10) untuk server rak dan switch jaringan.</li><li>Batas teknis dirumuskan sebagai $4x+3y\le 21$ dan $1x+2y\le 12$.</li><li>Validasi angka meninjau selisih 4{,}2 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{14B}, y_{14B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi server rak dan switch jaringan; plafon sumber daya ditandai $b_{14B}=(21,12)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{14B} = \max\{11x+10y \mid 4x+3y\le 21,\, 1x+2y\le 12,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 72.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14B): Kasus server rak dan switch jaringan, $\max Z_{14B}=11x+10y$ dengan $4x+3y\le 21$ serta $1x+2y\le 12$. Optimum kontinu $(1{,}2;\,5{,}4)\Rightarrow 67{,}2$; bulat $(3,\,3)\Rightarrow 63$ (selisih $4{,}2$ / $6{,}67\%$).</li><li>Latihan (14B): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (0; 3); nilai uji 52 (selisih 11).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 14B terbatas pada soal empat pilihan (latihan peubah biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 14B dengan tahap lanjutan Bab 14; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 14B: memakai nilai pecahan $(1{,}2;\,5{,}4)$ sebagai keputusan akhir tanpa uji kelayakan server rak dan switch jaringan.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan soal campuran untuk opsi server rak dan switch jaringan hingga sisa (0; 8) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (23; 15).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (12, 8) untuk server rak dan switch jaringan.</li><li>Batas teknis dirumuskan sebagai $4x+3y\le 23$ dan $1x+2y\le 15$.</li><li>Sisa kapasitas meninjau selisih 1 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{14C}, y_{14C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi server rak dan switch jaringan; plafon sumber daya ditandai $b_{14C}=(23,15)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{14C} = \max\{12x+8y \mid 4x+3y\le 23,\, 1x+2y\le 15,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 73.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14C): Kasus server rak dan switch jaringan, $\max Z_{14C}=12x+8y$ dengan $4x+3y\le 23$ serta $1x+2y\le 15$. Optimum kontinu $(5{,}75;\,0)\Rightarrow 69$; bulat $(5,\,1)\Rightarrow 68$ (selisih $1$ / $1{,}47\%$).</li><li>Latihan (14C): Audit sisa sumber daya di $(5,\,1)$ dan uji $(4,\,1)$. Kunci: sisa (0; 8); nilai uji 56 (selisih 12).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 14C terbatas pada soal campuran (latihan peubah biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 14C dengan tahap lanjutan Bab 14; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 14C: memakai nilai pecahan $(5{,}75;\,0)$ sebagai keputusan akhir tanpa uji kelayakan server rak dan switch jaringan.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi pembahasan dari perbandingan kontinu 100 vs bulat 97.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 3 (3{,}09\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (13, 12) untuk server rak dan switch jaringan.</li><li>Batas teknis dirumuskan sebagai $4x+3y\le 25$ dan $1x+2y\le 18$.</li><li>Ringkasan keputusan meninjau selisih 3 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{14D}, y_{14D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi server rak dan switch jaringan; plafon sumber daya ditandai $b_{14D}=(25,18)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{14D} = \max\{13x+12y \mid 4x+3y\le 25,\, 1x+2y\le 18,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 74.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14D): Kasus server rak dan switch jaringan, $\max Z_{14D}=13x+12y$ dengan $4x+3y\le 25$ serta $1x+2y\le 18$. Optimum kontinu $(0;\,8{,}3333)\Rightarrow 100$; bulat $(1,\,7)\Rightarrow 97$ (selisih $3$ / $3{,}09\%$).</li><li>Latihan (14D): Audit sisa sumber daya di $(1,\,7)$ dan uji $(0,\,7)$. Kunci: sisa (0; 3); nilai uji 84 (selisih 13).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 14D terbatas pada pembahasan (latihan peubah biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 14D dengan tahap lanjutan Bab 14; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 14D: memakai nilai pecahan $(0;\,8{,}3333)$ sebagai keputusan akhir tanpa uji kelayakan server rak dan switch jaringan.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner memeriksa cabang batas ke pertaksamaan saklar indikator $y_{14E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 14E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (14, 10) untuk server rak dan switch jaringan.</li><li>Batas teknis dirumuskan sebagai $4x+3y\le 27$ dan $1x+2y\le 21$.</li><li>Kombinasi sah meninjau selisih 0{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{14E}, y_{14E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi server rak dan switch jaringan; plafon sumber daya ditandai $b_{14E}=(27,21)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{14E} = \max\{14x+10y \mid 4x+3y\le 27,\, 1x+2y\le 21,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 75.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (14E): Kasus server rak dan switch jaringan, $\max Z_{14E}=14x+10y$ dengan $4x+3y\le 27$ serta $1x+2y\le 21$. Optimum kontinu $(6{,}75;\,0)\Rightarrow 94{,}5$; bulat $(6,\,1)\Rightarrow 94$ (selisih $0{,}5$ / $0{,}53\%$).</li><li>Latihan (14E): Audit sisa sumber daya di $(6,\,1)$ dan uji $(5,\,1)$. Kunci: sisa (0; 13); nilai uji 80 (selisih 14).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 14E terbatas pada memeriksa cabang batas (latihan peubah biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 14E dengan tahap lanjutan Bab 14; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 14E: memakai nilai pecahan $(6{,}75;\,0)$ sebagai keputusan akhir tanpa uji kelayakan server rak dan switch jaringan.</p>
</details>

</details>

<details><summary><h2>Bab 15: Soal cerita pembelian armada</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan pengadaan bus kecil dan bus besar dengan anggaran dan lahan garasi terbatas.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Mengekstrak tabel spesifikasi harga beli, daya angkut penumpang, serta luas lahan garasi armada.</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 15A untuk bus kecil dan bus besar berbatas (15, 14).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (30, 50) untuk bus kecil dan bus besar.</li><li>Batas teknis dirumuskan sebagai $2x+4y\le 15$ dan $3x+2y\le 14$.</li><li>Pengecekan awal meninjau selisih 13{,}75 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel data mentah mencatat harga per unit, daya angkut kursi, serta tapak parkir tiap tipe armada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{15A} = \max\{30x+50y \mid 2x+4y\le 15,\, 3x+2y\le 14,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 76.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15A): Inventarisasi awal armada: bus kecil (daya 30, biaya 2 miliar, garasi 3 petak) dan bus besar (daya 50, biaya 4 miliar, garasi 2 petak); dana 15 miliar, garasi 14 petak. Optimum kontinu $(3{,}25;\,2{,}125)\Rightarrow 203{,}75$; bulat $(3,\,2)\Rightarrow 190$ (selisih $13{,}75$ / $7{,}24\%$).</li><li>Latihan (15A): Audit sisa sumber daya di $(3,\,2)$ dan uji $(2,\,2)$. Kunci: sisa (1; 1); nilai uji 160 (selisih 30).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 15A terbatas pada membaca data (soal cerita pembelian armada); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 15A dengan tahap lanjutan Bab 15; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 15A: memakai nilai pecahan $(3{,}25;\,2{,}125)$ sebagai keputusan akhir tanpa uji kelayakan bus kecil dan bus besar.</p>
</details>

<details><summary><h3>B. Menyusun model</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi menyusun model pada bus kecil dan bus besar berkontribusi (31; 54) di unit 77.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 246{,}5 serta optimum bulat 232.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (31, 54) untuk bus kecil dan bus besar.</li><li>Batas teknis dirumuskan sebagai $2x+4y\le 17$ dan $3x+2y\le 17$.</li><li>Validasi angka meninjau selisih 14{,}5 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{15B}, y_{15B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi bus kecil dan bus besar; plafon sumber daya ditandai $b_{15B}=(17,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{15B} = \max\{31x+54y \mid 2x+4y\le 17,\, 3x+2y\le 17,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 77.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15B): Kasus bus kecil dan bus besar, $\max Z_{15B}=31x+54y$ dengan $2x+4y\le 17$ serta $3x+2y\le 17$. Optimum kontinu $(4{,}25;\,2{,}125)\Rightarrow 246{,}5$; bulat $(4,\,2)\Rightarrow 232$ (selisih $14{,}5$ / $6{,}25\%$).</li><li>Latihan (15B): Audit sisa sumber daya di $(4,\,2)$ dan uji $(3,\,2)$. Kunci: sisa (1; 1); nilai uji 201 (selisih 31).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 15B terbatas pada menyusun model (soal cerita pembelian armada); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 15B dengan tahap lanjutan Bab 15; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 15B: memakai nilai pecahan $(4{,}25;\,2{,}125)$ sebagai keputusan akhir tanpa uji kelayakan bus kecil dan bus besar.</p>
</details>

<details><summary><h3>C. Menyelesaikan</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menyelesaikan untuk opsi bus kecil dan bus besar hingga sisa (1; 1) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (15; 14).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (30, 50) untuk bus kecil dan bus besar.</li><li>Batas teknis dirumuskan sebagai $2x+4y\le 15$ dan $3x+2y\le 14$.</li><li>Sisa kapasitas meninjau selisih 13{,}75 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{15C}, y_{15C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi bus kecil dan bus besar; plafon sumber daya ditandai $b_{15C}=(15,14)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{15C} = \max\{30x+50y \mid 2x+4y\le 15,\, 3x+2y\le 14,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 78.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15C): Kasus bus kecil dan bus besar, $\max Z_{15C}=30x+50y$ dengan $2x+4y\le 15$ serta $3x+2y\le 14$. Optimum kontinu $(3{,}25;\,2{,}125)\Rightarrow 203{,}75$; bulat $(3,\,2)\Rightarrow 190$ (selisih $13{,}75$ / $7{,}24\%$).</li><li>Latihan (15C): Audit sisa sumber daya di $(3,\,2)$ dan uji $(2,\,2)$. Kunci: sisa (1; 1); nilai uji 160 (selisih 30).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 15C terbatas pada menyelesaikan (soal cerita pembelian armada); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 15C dengan tahap lanjutan Bab 15; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 15C: memakai nilai pecahan $(3{,}25;\,2{,}125)$ sebagai keputusan akhir tanpa uji kelayakan bus kecil dan bus besar.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi menyimpulkan dari perbandingan kontinu 325{,}25 vs bulat 310.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 15{,}25 (4{,}92\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (33, 56) untuk bus kecil dan bus besar.</li><li>Batas teknis dirumuskan sebagai $2x+4y\le 21$ dan $3x+2y\le 23$.</li><li>Ringkasan keputusan meninjau selisih 15{,}25 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{15D}, y_{15D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi bus kecil dan bus besar; plafon sumber daya ditandai $b_{15D}=(21,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{15D} = \max\{33x+56y \mid 2x+4y\le 21,\, 3x+2y\le 23,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 79.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15D): Kasus bus kecil dan bus besar, $\max Z_{15D}=33x+56y$ dengan $2x+4y\le 21$ serta $3x+2y\le 23$. Optimum kontinu $(6{,}25;\,2{,}125)\Rightarrow 325{,}25$; bulat $(6,\,2)\Rightarrow 310$ (selisih $15{,}25$ / $4{,}92\%$).</li><li>Latihan (15D): Audit sisa sumber daya di $(6,\,2)$ dan uji $(5,\,2)$. Kunci: sisa (1; 1); nilai uji 277 (selisih 33).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 15D terbatas pada menyimpulkan (soal cerita pembelian armada); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 15D dengan tahap lanjutan Bab 15; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 15D: memakai nilai pecahan $(6{,}25;\,2{,}125)$ sebagai keputusan akhir tanpa uji kelayakan bus kecil dan bus besar.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner mencatat hasil ke pertaksamaan saklar indikator $y_{15E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 15E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (34, 54) untuk bus kecil dan bus besar.</li><li>Batas teknis dirumuskan sebagai $2x+4y\le 23$ dan $3x+2y\le 26$.</li><li>Kombinasi sah meninjau selisih 15{,}25 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{15E}, y_{15E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi bus kecil dan bus besar; plafon sumber daya ditandai $b_{15E}=(23,26)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{15E} = \max\{34x+54y \mid 2x+4y\le 23,\, 3x+2y\le 26,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 80.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (15E): Kasus bus kecil dan bus besar, $\max Z_{15E}=34x+54y$ dengan $2x+4y\le 23$ serta $3x+2y\le 26$. Optimum kontinu $(7{,}25;\,2{,}125)\Rightarrow 361{,}25$; bulat $(7,\,2)\Rightarrow 346$ (selisih $15{,}25$ / $4{,}41\%$).</li><li>Latihan (15E): Audit sisa sumber daya di $(7,\,2)$ dan uji $(6,\,2)$. Kunci: sisa (1; 1); nilai uji 312 (selisih 34).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 15E terbatas pada mencatat hasil (soal cerita pembelian armada); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 15E dengan tahap lanjutan Bab 15; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 15E: memakai nilai pecahan $(7{,}25;\,2{,}125)$ sebagai keputusan akhir tanpa uji kelayakan bus kecil dan bus besar.</p>
</details>

</details>

<details><summary><h2>Bab 16: Menaksir biaya pembulatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengukur celah integritas absolut dan relatif antara solusi LP dan IP.</p>

<details><summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan contoh pembanding bagi truk boks dan pikap (kode 16A, plafon 13 dan 11).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 16A untuk truk boks dan pikap berbatas (13, 11).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (40, 35) untuk truk boks dan pikap.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 13$ dan $1x+3y\le 11$.</li><li>Pengecekan awal meninjau selisih 7{,}1429 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{16A}, y_{16A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi truk boks dan pikap; plafon sumber daya ditandai $b_{16A}=(13,11)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{16A} = \max\{40x+35y \mid 3x+2y\le 13,\, 1x+3y\le 11,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 81.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (16A): Kasus truk boks dan pikap, $\max Z_{16A}=40x+35y$ dengan $3x+2y\le 13$ serta $1x+3y\le 11$. Optimum kontinu $(2{,}4286;\,2{,}8571)\Rightarrow 197{,}1429$; bulat $(3,\,2)\Rightarrow 190$ (selisih $7{,}1429$ / $3{,}76\%$).</li><li>Latihan (16A): Audit sisa sumber daya di $(3,\,2)$ dan uji $(2,\,2)$. Kunci: sisa (0; 2); nilai uji 150 (selisih 40).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 16A terbatas pada contoh pembanding (menaksir biaya pembulatan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 16A dengan tahap lanjutan Bab 16; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 16A: memakai nilai pecahan $(2{,}4286;\,2{,}8571)$ sebagai keputusan akhir tanpa uji kelayakan truk boks dan pikap.</p>
</details>

<details><summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi memeriksa kewajaran pada truk boks dan pikap berkontribusi (41; 39) di unit 82.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 250 serta optimum bulat 240.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (41, 39) untuk truk boks dan pikap.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 15$ dan $1x+3y\le 14$.</li><li>Validasi angka meninjau selisih 10 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{16B}, y_{16B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi truk boks dan pikap; plafon sumber daya ditandai $b_{16B}=(15,14)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{16B} = \max\{41x+39y \mid 3x+2y\le 15,\, 1x+3y\le 14,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 82.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (16B): Kasus truk boks dan pikap, $\max Z_{16B}=41x+39y$ dengan $3x+2y\le 15$ serta $1x+3y\le 14$. Optimum kontinu $(2{,}4286;\,3{,}8571)\Rightarrow 250$; bulat $(3,\,3)\Rightarrow 240$ (selisih $10$ / $4{,}17\%$).</li><li>Latihan (16B): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (0; 2); nilai uji 199 (selisih 41).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 16B terbatas pada memeriksa kewajaran (menaksir biaya pembulatan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 16B dengan tahap lanjutan Bab 16; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 16B: memakai nilai pecahan $(2{,}4286;\,3{,}8571)$ sebagai keputusan akhir tanpa uji kelayakan truk boks dan pikap.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menyimpulkan untuk opsi truk boks dan pikap hingga sisa (0; 2) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (17; 17).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (42, 37) untuk truk boks dan pikap.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 17$ dan $1x+3y\le 17$.</li><li>Sisa kapasitas meninjau selisih 7{,}7143 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{16C}, y_{16C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi truk boks dan pikap; plafon sumber daya ditandai $b_{16C}=(17,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{16C} = \max\{42x+37y \mid 3x+2y\le 17,\, 1x+3y\le 17,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 83.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (16C): Kasus truk boks dan pikap, $\max Z_{16C}=42x+37y$ dengan $3x+2y\le 17$ serta $1x+3y\le 17$. Optimum kontinu $(2{,}4286;\,4{,}8571)\Rightarrow 281{,}7143$; bulat $(3,\,4)\Rightarrow 274$ (selisih $7{,}7143$ / $2{,}82\%$).</li><li>Latihan (16C): Audit sisa sumber daya di $(3,\,4)$ dan uji $(2,\,4)$. Kunci: sisa (0; 2); nilai uji 232 (selisih 42).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 16C terbatas pada menyimpulkan (menaksir biaya pembulatan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 16C dengan tahap lanjutan Bab 16; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 16C: memakai nilai pecahan $(2{,}4286;\,4{,}8571)$ sebagai keputusan akhir tanpa uji kelayakan truk boks dan pikap.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi mencatat hasil dari perbandingan kontinu 344{,}5714 vs bulat 334.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 10{,}5714 (3{,}17\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (43, 41) untuk truk boks dan pikap.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 19$ dan $1x+3y\le 20$.</li><li>Ringkasan keputusan meninjau selisih 10{,}5714 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{16D}, y_{16D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi truk boks dan pikap; plafon sumber daya ditandai $b_{16D}=(19,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{16D} = \max\{43x+41y \mid 3x+2y\le 19,\, 1x+3y\le 20,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 84.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (16D): Kasus truk boks dan pikap, $\max Z_{16D}=43x+41y$ dengan $3x+2y\le 19$ serta $1x+3y\le 20$. Optimum kontinu $(2{,}4286;\,5{,}8571)\Rightarrow 344{,}5714$; bulat $(3,\,5)\Rightarrow 334$ (selisih $10{,}5714$ / $3{,}17\%$).</li><li>Latihan (16D): Audit sisa sumber daya di $(3,\,5)$ dan uji $(2,\,5)$. Kunci: sisa (0; 2); nilai uji 291 (selisih 43).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 16D terbatas pada mencatat hasil (menaksir biaya pembulatan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 16D dengan tahap lanjutan Bab 16; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 16D: memakai nilai pecahan $(2{,}4286;\,5{,}8571)$ sebagai keputusan akhir tanpa uji kelayakan truk boks dan pikap.</p>
</details>

<details><summary><h3>E. Latihan menulis kendala biner</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner latihan menulis kendala biner ke pertaksamaan saklar indikator $y_{16E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 16E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (44, 39) untuk truk boks dan pikap.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 21$ dan $1x+3y\le 23$.</li><li>Kombinasi sah meninjau selisih 8{,}2857 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{16E}, y_{16E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi truk boks dan pikap; plafon sumber daya ditandai $b_{16E}=(21,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{16E} = \max\{44x+39y \mid 3x+2y\le 21,\, 1x+3y\le 23,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 85.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (16E): Kasus truk boks dan pikap, $\max Z_{16E}=44x+39y$ dengan $3x+2y\le 21$ serta $1x+3y\le 23$. Optimum kontinu $(2{,}4286;\,6{,}8571)\Rightarrow 374{,}2857$; bulat $(3,\,6)\Rightarrow 366$ (selisih $8{,}2857$ / $2{,}26\%$).</li><li>Latihan (16E): Audit sisa sumber daya di $(3,\,6)$ dan uji $(2,\,6)$. Kunci: sisa (0; 2); nilai uji 322 (selisih 44).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 16E terbatas pada latihan menulis kendala biner (menaksir biaya pembulatan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 16E dengan tahap lanjutan Bab 16; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 16E: memakai nilai pecahan $(2{,}4286;\,6{,}8571)$ sebagai keputusan akhir tanpa uji kelayakan truk boks dan pikap.</p>
</details>

<details><summary><h3>F. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menilai kelayakan pangkas memeriksa cabang batas berdasarkan batas atas 447{,}1429 dan petahana 436.</p>
<h4>Tujuan</h4>
<p>Pembaca menentukan status cabang aktif atau terpangkas tanpa melewatkan optimum 436.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas atas LP memetakan bobot (45, 43) untuk truk boks dan pikap.</li><li>Batas teknis dirumuskan sebagai $3x+2y\le 23$ dan $1x+3y\le 26$.</li><li>Keputusan cabang meninjau selisih 11{,}1429 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{16F}, y_{16F} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi truk boks dan pikap; plafon sumber daya ditandai $b_{16F}=(23,26)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{16F} = \max\{45x+43y \mid 3x+2y\le 23,\, 1x+3y\le 26,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 86.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (16F): Kasus truk boks dan pikap, $\max Z_{16F}=45x+43y$ dengan $3x+2y\le 23$ serta $1x+3y\le 26$. Optimum kontinu $(2{,}4286;\,7{,}8571)\Rightarrow 447{,}1429$; bulat $(3,\,7)\Rightarrow 436$ (selisih $11{,}1429$ / $2{,}56\%$).</li><li>Latihan (16F): Audit sisa sumber daya di $(3,\,7)$ dan uji $(2,\,7)$. Kunci: sisa (0; 2); nilai uji 391 (selisih 45).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 16F terbatas pada memeriksa cabang batas (menaksir biaya pembulatan); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 16F dengan tahap lanjutan Bab 16; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 16F: memakai nilai pecahan $(2{,}4286;\,7{,}8571)$ sebagai keputusan akhir tanpa uji kelayakan truk boks dan pikap.</p>
</details>

</details>

<details><summary><h2>Bab 17: Gabungan bulat dan biner</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan peubah jumlah unit bulat dan indikator pembukaan fasilitas (MILP).</p>

<details><summary><h3>A. Membaca soal</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan membaca soal bagi lini perakitan A dan B (kode 17A, plafon 12 dan 17).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 17A untuk lini perakitan A dan B berbatas (12, 17).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (11, 8) untuk lini perakitan A dan B.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 12$ dan $5x+2y\le 17$.</li><li>Pengecekan awal meninjau selisih 4{,}9091 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{17A}, y_{17A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi lini perakitan A dan B; plafon sumber daya ditandai $b_{17A}=(12,17)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{17A} = \max\{11x+8y \mid 2x+3y\le 12,\, 5x+2y\le 17,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 87.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17A): Kasus lini perakitan A dan B, $\max Z_{17A}=11x+8y$ dengan $2x+3y\le 12$ serta $5x+2y\le 17$. Optimum kontinu $(2{,}4545;\,2{,}3636)\Rightarrow 45{,}9091$; bulat $(3,\,1)\Rightarrow 41$ (selisih $4{,}9091$ / $11{,}97\%$).</li><li>Latihan (17A): Audit sisa sumber daya di $(3,\,1)$ dan uji $(2,\,1)$. Kunci: sisa (3; 0); nilai uji 30 (selisih 11).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 17A terbatas pada membaca soal (gabungan bulat dan biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 17A dengan tahap lanjutan Bab 17; Sumber: Land & Doig (1960).</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 17A: memakai nilai pecahan $(2{,}4545;\,2{,}3636)$ sebagai keputusan akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

<details><summary><h3>B. Menyusun</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi menyusun pada lini perakitan A dan B berkontribusi (12; 12) di unit 88.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 67{,}6364 serta optimum bulat 60.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (12, 12) untuk lini perakitan A dan B.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 14$ dan $5x+2y\le 20$.</li><li>Validasi angka meninjau selisih 7{,}6364 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{17B}, y_{17B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi lini perakitan A dan B; plafon sumber daya ditandai $b_{17B}=(14,20)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{17B} = \max\{12x+12y \mid 2x+3y\le 14,\, 5x+2y\le 20,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 88.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17B): Kasus lini perakitan A dan B, $\max Z_{17B}=12x+12y$ dengan $2x+3y\le 14$ serta $5x+2y\le 20$. Optimum kontinu $(2{,}9091;\,2{,}7273)\Rightarrow 67{,}6364$; bulat $(1,\,4)\Rightarrow 60$ (selisih $7{,}6364$ / $12{,}73\%$).</li><li>Latihan (17B): Audit sisa sumber daya di $(1,\,4)$ dan uji $(0,\,4)$. Kunci: sisa (0; 7); nilai uji 48 (selisih 12).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 17B terbatas pada menyusun (gabungan bulat dan biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 17B dengan tahap lanjutan Bab 17; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 17B: memakai nilai pecahan $(2{,}9091;\,2{,}7273)$ sebagai keputusan akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

<details><summary><h3>C. Menyelesaikan</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menyelesaikan untuk opsi lini perakitan A dan B hingga sisa (1; 2) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (16; 23).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (13, 10) untuk lini perakitan A dan B.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 16$ dan $5x+2y\le 23$.</li><li>Sisa kapasitas meninjau selisih 5{,}6364 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{17C}, y_{17C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi lini perakitan A dan B; plafon sumber daya ditandai $b_{17C}=(16,23)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{17C} = \max\{13x+10y \mid 2x+3y\le 16,\, 5x+2y\le 23,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 89.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17C): Kasus lini perakitan A dan B, $\max Z_{17C}=13x+10y$ dengan $2x+3y\le 16$ serta $5x+2y\le 23$. Optimum kontinu $(3{,}3636;\,3{,}0909)\Rightarrow 74{,}6364$; bulat $(3,\,3)\Rightarrow 69$ (selisih $5{,}6364$ / $8{,}17\%$).</li><li>Latihan (17C): Audit sisa sumber daya di $(3,\,3)$ dan uji $(2,\,3)$. Kunci: sisa (1; 2); nilai uji 56 (selisih 13).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 17C terbatas pada menyelesaikan (gabungan bulat dan biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 17C dengan tahap lanjutan Bab 17; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 17C: memakai nilai pecahan $(3{,}3636;\,3{,}0909)$ sebagai keputusan akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

<details><summary><h3>D. Memeriksa</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi memeriksa dari perbandingan kontinu 101{,}8182 vs bulat 98.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 3{,}8182 (3{,}9\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (14, 14) untuk lini perakitan A dan B.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 18$ dan $5x+2y\le 26$.</li><li>Ringkasan keputusan meninjau selisih 3{,}8182 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{17D}, y_{17D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi lini perakitan A dan B; plafon sumber daya ditandai $b_{17D}=(18,26)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{17D} = \max\{14x+14y \mid 2x+3y\le 18,\, 5x+2y\le 26,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 90.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17D): Kasus lini perakitan A dan B, $\max Z_{17D}=14x+14y$ dengan $2x+3y\le 18$ serta $5x+2y\le 26$. Optimum kontinu $(3{,}8182;\,3{,}4545)\Rightarrow 101{,}8182$; bulat $(3,\,4)\Rightarrow 98$ (selisih $3{,}8182$ / $3{,}9\%$).</li><li>Latihan (17D): Audit sisa sumber daya di $(3,\,4)$ dan uji $(2,\,4)$. Kunci: sisa (0; 3); nilai uji 84 (selisih 14).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 17D terbatas pada memeriksa (gabungan bulat dan biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 17D dengan tahap lanjutan Bab 17; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 17D: memakai nilai pecahan $(3{,}8182;\,3{,}4545)$ sebagai keputusan akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

<details><summary><h3>E. Memeriksa cabang batas</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner memeriksa cabang batas ke pertaksamaan saklar indikator $y_{17E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 17E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (15, 12) untuk lini perakitan A dan B.</li><li>Batas teknis dirumuskan sebagai $2x+3y\le 20$ dan $5x+2y\le 29$.</li><li>Kombinasi sah meninjau selisih 1{,}9091 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{17E}, y_{17E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi lini perakitan A dan B; plafon sumber daya ditandai $b_{17E}=(20,29)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{17E} = \max\{15x+12y \mid 2x+3y\le 20,\, 5x+2y\le 29,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 91.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (17E): Kasus lini perakitan A dan B, $\max Z_{17E}=15x+12y$ dengan $2x+3y\le 20$ serta $5x+2y\le 29$. Optimum kontinu $(4{,}2727;\,3{,}8182)\Rightarrow 109{,}9091$; bulat $(4,\,4)\Rightarrow 108$ (selisih $1{,}9091$ / $1{,}77\%$).</li><li>Latihan (17E): Audit sisa sumber daya di $(4,\,4)$ dan uji $(3,\,4)$. Kunci: sisa (0; 1); nilai uji 93 (selisih 15).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 17E terbatas pada memeriksa cabang batas (gabungan bulat dan biner); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 17E dengan tahap lanjutan Bab 17; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 17E: memakai nilai pecahan $(4{,}2727;\,3{,}8182)$ sebagai keputusan akhir tanpa uji kelayakan lini perakitan A dan B.</p>
</details>

</details>

<details><summary><h2>Bab 18: Kajian kasus pemilihan lokasi gudang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengevaluasi penuh 7 konfigurasi pembukaan tiga calon gudang distribusi.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Menetapkan rumusan membaca data bagi gudang timur dan barat (kode 18A, plafon 8 dan 7).</p>
<h4>Tujuan</h4>
<p>Pembaca menyusun model utuh 18A untuk gudang timur dan barat berbatas (8, 7).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat keutuhan memetakan bobot (9, 12) untuk gudang timur dan barat.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 8$ dan $2x+1y\le 7$.</li><li>Pengecekan awal meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{18A}, y_{18A} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi gudang timur dan barat; plafon sumber daya ditandai $b_{18A}=(8,7)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{18A} = \max\{9x+12y \mid 1x+2y\le 8,\, 2x+1y\le 7,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 92.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18A): Kasus gudang timur dan barat, $\max Z_{18A}=9x+12y$ dengan $1x+2y\le 8$ serta $2x+1y\le 7$. Optimum kontinu $(2;\,3)\Rightarrow 54$; bulat $(2,\,3)\Rightarrow 54$ (selisih $0$ / $0\%$).</li><li>Latihan (18A): Audit sisa sumber daya di $(2,\,3)$ dan uji $(1,\,3)$. Kunci: sisa (0; 0); nilai uji 45 (selisih 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 18A terbatas pada membaca data (kajian kasus pemilihan lokasi gudang); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 18A dengan tahap lanjutan Bab 18; Sumber: Nemhauser & Wolsey (1999), Bab I.1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 18A: memakai nilai pecahan $(2;\,3)$ sebagai keputusan akhir tanpa uji kelayakan gudang timur dan barat.</p>
</details>

<details><summary><h3>B. Menyusun model biner</h3></summary>
<p><strong>Brief:</strong> Menjalankan kalkulasi menyusun model biner pada gudang timur dan barat berkontribusi (10; 16) di unit 93.</p>
<h4>Tujuan</h4>
<p>Pembaca menuntaskan hitungan titik LP 86{,}6667 serta optimum bulat 84.</p>
<h4>Poin bahasan</h4>
<ul><li>Skenario terhitung memetakan bobot (10, 16) untuk gudang timur dan barat.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 10$ dan $2x+1y\le 10$.</li><li>Validasi angka meninjau selisih 2{,}6667 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{18B}, y_{18B} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi gudang timur dan barat; plafon sumber daya ditandai $b_{18B}=(10,10)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{18B} = \max\{10x+16y \mid 1x+2y\le 10,\, 2x+1y\le 10,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 93.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18B): Kasus gudang timur dan barat, $\max Z_{18B}=10x+16y$ dengan $1x+2y\le 10$ serta $2x+1y\le 10$. Optimum kontinu $(3{,}3333;\,3{,}3333)\Rightarrow 86{,}6667$; bulat $(2,\,4)\Rightarrow 84$ (selisih $2{,}6667$ / $3{,}17\%$).</li><li>Latihan (18B): Audit sisa sumber daya di $(2,\,4)$ dan uji $(1,\,4)$. Kunci: sisa (0; 2); nilai uji 74 (selisih 10).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 18B terbatas pada menyusun model biner (kajian kasus pemilihan lokasi gudang); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 18B dengan tahap lanjutan Bab 18; Sumber: Hillier & Lieberman (2021), Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 18B: memakai nilai pecahan $(3{,}3333;\,3{,}3333)$ sebagai keputusan akhir tanpa uji kelayakan gudang timur dan barat.</p>
</details>

<details><summary><h3>C. Menghitung</h3></summary>
<p><strong>Brief:</strong> Menguji kepatuhan menghitung untuk opsi gudang timur dan barat hingga sisa (0; 1) terverifikasi.</p>
<h4>Tujuan</h4>
<p>Pembaca memverifikasi ketepatan kendala kiri terhadap angka (12; 13).</p>
<h4>Poin bahasan</h4>
<ul><li>Kepatuhan batas memetakan bobot (11, 14) untuk gudang timur dan barat.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 12$ dan $2x+1y\le 13$.</li><li>Sisa kapasitas meninjau selisih 2{,}6667 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{18C}, y_{18C} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi gudang timur dan barat; plafon sumber daya ditandai $b_{18C}=(12,13)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{18C} = \max\{11x+14y \mid 1x+2y\le 12,\, 2x+1y\le 13,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 94.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18C): Biaya tetap G1=120, G2=100, G3=140 juta; matriks kirim P1–P3: G1=[25,45,70], G2=[50,20,40], G3=[65,35,18]. Ketujuh kombinasi aktif dihitung eksak; termurah G2 tunggal (100+110=210 juta).</li><li>Latihan (18C): Cek biaya membuka G1 sekaligus G2. Kunci: biaya tetap 220 + kirim (25+20+40=85) = 305 juta.</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 18C terbatas pada menghitung (kajian kasus pemilihan lokasi gudang); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 18C dengan tahap lanjutan Bab 18; Sumber: Taha (2017), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 18C: memakai nilai pecahan $(4{,}6667;\,3{,}6667)$ sebagai keputusan akhir tanpa uji kelayakan gudang timur dan barat.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum implikasi menyimpulkan dari perbandingan kontinu 144 vs bulat 144.</p>
<h4>Tujuan</h4>
<p>Pembaca menafsirkan celah 0 (0\%) secara operasional.</p>
<h4>Poin bahasan</h4>
<ul><li>Evaluasi selisih memetakan bobot (12, 18) untuk gudang timur dan barat.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 14$ dan $2x+1y\le 16$.</li><li>Ringkasan keputusan meninjau selisih 0 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{18D}, y_{18D} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi gudang timur dan barat; plafon sumber daya ditandai $b_{18D}=(14,16)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{18D} = \max\{12x+18y \mid 1x+2y\le 14,\, 2x+1y\le 16,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 95.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18D): Membuka seluruh gudang menekan biaya kirim menjadi 63 juta, tetapi biaya tetap melonjak 360 juta sehingga total 423 juta — jauh lebih boros daripada G2 tunggal (210 juta).</li><li>Latihan (18D): Hitung penghematan G2 terhadap G3 tunggal (total 258 juta). Kunci: 258 - 210 = 48 juta.</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 18D terbatas pada menyimpulkan (kajian kasus pemilihan lokasi gudang); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 18D dengan tahap lanjutan Bab 18; Sumber: Winston (2004), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 18D: memakai nilai pecahan $(6;\,4)$ sebagai keputusan akhir tanpa uji kelayakan gudang timur dan barat.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan syarat biner mencatat hasil ke pertaksamaan saklar indikator $y_{18E}$ bernilai 0 atau 1.</p>
<h4>Tujuan</h4>
<p>Pembaca merangkai logika biner eksklusif maupun prasyarat pada kasus 18E.</p>
<h4>Poin bahasan</h4>
<ul><li>Logika nol-satu memetakan bobot (13, 16) untuk gudang timur dan barat.</li><li>Batas teknis dirumuskan sebagai $1x+2y\le 16$ dan $2x+1y\le 19$.</li><li>Kombinasi sah meninjau selisih 6{,}6667 terhadap solusi kontinu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bulat $x_{18E}, y_{18E} \in \mathbb{Z}_{\ge 0}$ mencatat alokasi gudang timur dan barat; plafon sumber daya ditandai $b_{18E}=(16,19)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{18E} = \max\{13x+16y \mid 1x+2y\le 16,\, 2x+1y\le 19,\, x,y\in\mathbb{Z}_{\ge 0}\}$, indeks 96.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh (18E): Kasus gudang timur dan barat, $\max Z_{18E}=13x+16y$ dengan $1x+2y\le 16$ serta $2x+1y\le 19$. Optimum kontinu $(7{,}3333;\,4{,}3333)\Rightarrow 164{,}6667$; bulat $(6,\,5)\Rightarrow 158$ (selisih $6{,}6667$ / $4{,}22\%$).</li><li>Latihan (18E): Audit sisa sumber daya di $(6,\,5)$ dan uji $(5,\,5)$. Kunci: sisa (0; 2); nilai uji 145 (selisih 13).</li></ul>
<h4>Batas Cakupan</h4>
<p>Cakupan 18E terbatas pada mencatat hasil (kajian kasus pemilihan lokasi gudang); model lengkung nonlinier dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan temuan 18E dengan tahap lanjutan Bab 18; Sumber: Wolsey (2020), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Kekeliruan kode 18E: memakai nilai pecahan $(7{,}3333;\,4{,}3333)$ sebagai keputusan akhir tanpa uji kelayakan gudang timur dan barat.</p>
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

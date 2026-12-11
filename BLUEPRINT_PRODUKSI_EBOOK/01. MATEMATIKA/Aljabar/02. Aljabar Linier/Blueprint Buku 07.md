<h1>Sistem Persamaan Linear: Eliminasi Gauss, Ruang Solusi, dan Konsistensi</h1>

<h2>Daftar Bab Buku 07</h2>

<details><summary><h2>Bab 1: Persamaan linear dan himpunan solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan SPL, koefisien, variabel, dan pemenuhan persamaan serentak. Jumlah persamaan belum tentu sama dengan jumlah kendala bebas; eliminasi membantu mengklasifikasikan solusi.</p>
<details><summary><h3>A. Linearitas terhadap variabel yang dicari</h3></summary>
<p><strong>Catatan:</strong> Linearitas bergantung pada variabel yang dicari. Besaran tetap dapat menjadi koefisien; klasifikasi berubah jika besaran itu ikut dicari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji linearitas terhadap variabel tertentu, membedakan variabel dan parameter, serta menjelaskan pangkat dan hasil kali antarvariabel.</p>
<h4>Poin bahasan</h4><p>Persamaan linear adalah jumlah suku aᵢxᵢ berkoefisien tetap: variabel berpangkat satu dan tidak saling dikalikan. xy, sin x, 1/x, dan x² nonlinear terhadap variabel terkait. Parameter tetap boleh menjadi koefisien, tetapi bukan jika ikut dicari.</p>
<h4>Definisi &amp; notasi</h4><p>Terhadap x₁,…,xₙ, bentuk linear ialah a₁x₁ + ⋯ + aₙxₙ = b, dengan a₁,…,aₙ,b ∈ ℝ tetap; koefisien boleh nol. α adalah koefisien tetap hanya jika tidak dicari bersama x₁,…,xₙ.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan variabel; kumpulkan suku variabel dan konstanta. Pastikan setiap variabel berpangkat satu, bukan di penyebut atau fungsi nonlinear, tidak dikalikan variabel lain, dan pengalinya tetap. Jika semua terpenuhi, persamaan linear.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Uji 3u − 2v = 7 terhadap u,v dan (3,1). Koefisien tetap, pangkat satu; substitusi: 3(3) − 2(1) = 9 − 2 = 7. Hasil akhir: linear dan (3,1) memenuhi. Latihan: Apakah 4p + 5q − 2 = 0 linear terhadap p,q? Bagaimana rs + 2r = 6 terhadap r,s?</p>
<h4>Batas Cakupan</h4><p>Hanya skalar real dan variabel yang disebutkan; koefisien berparameter tetap diperbolehkan. Analisis kasus parameter tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Pembedaan variabel-parameter mendasari koefisien di B dan sistem berparameter Bab 12; bentuk ini menyiapkan sistem Bab 4. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1.</p>
</details>
<details><summary><h3>B. Urutan variabel dan koefisien nol</h3></summary>
<p><strong>Catatan:</strong> Koefisien salah tempat, termasuk nol yang dihilangkan, mengubah representasi. Urutan variabel harus tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun persamaan dalam urutan variabel tetap, menentukan koefisien, dan menempatkan konstanta di kanan tanpa mengubah persamaan.</p>
<h4>Poin bahasan</h4><p>Urutan x₁,…,xₙ menentukan posisi koefisien di semua persamaan. Variabel yang tidak muncul berkoefisien nol. Gabungkan suku sejenis, pindahkan konstanta dengan tanda benar, lalu tulis baris (aᵢ₁,…,aᵢₙ | bᵢ).</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan ke-i: aᵢ₁x₁ + ⋯ + aᵢₙxₙ = bᵢ. aᵢⱼ adalah pengali xⱼ, atau nol jika variabel tak muncul. Baris (aᵢ₁,…,aᵢₙ | bᵢ) memuat koefisien dan ruas kanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan urutan; susun dan sederhanakan tiap persamaan; pindahkan konstanta; tulis semua koefisien, termasuk nol, lalu ruas kanan. Baca ulang tiap baris untuk memeriksa.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Urutan x,y,z. 2x + z = 7 memberi (2,0,1 | 7); y − 2z = −1 memberi (0,1,−2 | −1); x + y + z = 6 memberi (1,1,1 | 6). Hasil akhir: [[2,0,1 | 7],[0,1,−2 | −1],[1,1,1 | 6]]; setiap baris merekonstruksi persamaan asal. Latihan: Dengan urutan a,b,c, tulis baris untuk 3a − c = 8 dan 2b + 4c = 5.</p>
<h4>Batas Cakupan</h4><p>Urutan menetapkan posisi, bukan menukar identitas variabel. Ini representasi, bukan operasi baris atau penyelesaian; semua baris harus sama panjang.</p>
<h4>Keterkaitan</h4><p>Urutan menjadi acuan kolom matriks diperbesar Bab 4, komponen jawaban Bab 6D, dan masukan eliminasi Bab 5. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1.</p>
</details>
<details><summary><h3>C. Solusi sebagai tupel serentak</h3></summary>
<p><strong>Catatan:</strong> Solusi ialah tupel yang memenuhi semua persamaan sekaligus; uji setiap persamaan, termasuk yang terakhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan solusi sebagai tupel terurut, menguji kandidat pada semua persamaan, dan membedakan verifikasi dari bukti kelengkapan.</p>
<h4>Poin bahasan</h4><p>Komponen tupel mengikuti urutan variabel. Kandidat solusi jika semua persamaan benar; memenuhi sebagian tidak cukup. Satu kandidat membuktikan keberadaan, bukan keunikan atau kelengkapan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk variabel x₁,…,xₙ, S = {x ∈ ℝⁿ : x memenuhi setiap persamaan}. Tupel x = (x₁,…,xₙ) mengikuti urutan variabel; sistem punya solusi jika S ≠ ∅.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat urutan dan kandidat; substitusikan ke setiap persamaan dan hitung kedua ruas. Kandidat diterima jika semua benar; satu kegagalan menolaknya. Uji ini tidak membuktikan kelengkapan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Uji (2,−1) dan (1,1) pada x + 2y = 0, 3x − y = 7. Untuk (2,−1): 2 − 2 = 0 dan 6 + 1 = 7; lolos. Untuk (1,1): 3 ≠ 0 dan 2 ≠ 7; gagal. Hasil akhir: hanya (2,−1) solusi. Latihan: Uji (3,−2) dan (0,1) pada 2u + v = 4, u − 3v = 9.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menguji kandidat, bukan mencari seluruh solusi. Kandidat sah tak membuktikan keunikan; kandidat gagal tak membuktikan sistem kosong.</p>
<h4>Keterkaitan</h4><p>Substitusi memeriksa eliminasi Bab 5 dan jawaban Bab 18F; solusi sebagai vektor menyiapkan matriks Bab 4. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1.</p>
</details>
<details><summary><h3>D. Konsisten dan tidak konsisten</h3></summary>
<p><strong>Catatan:</strong> Satu solusi membuktikan konsistensi. Ketidakkonsistenan terbukti bila tak ada tupel yang memenuhi semua persamaan, misalnya ruas kiri sama dituntut bernilai berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan konsistensi dari metode penyelesaian, memakai saksi konsistensi, dan mengenali kontradiksi.</p>
<h4>Poin bahasan</h4><p>Sistem konsisten jika punya setidaknya satu solusi; selain itu tidak konsisten. Tupel yang memenuhi semua persamaan adalah saksi. Ruas kiri sama dengan ruas kanan berbeda menimbulkan kontradiksi; kelipatan sama pada kedua ruas redundan. Sistem konsisten dapat memiliki satu atau tak hingga solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk himpunan solusi S, konsisten berarti S ≠ ∅ dan tidak konsisten berarti S = ∅. Sistem ekuivalen memiliki himpunan solusi sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Buktikan konsistensi dengan substitusi satu tupel ke semua persamaan. Untuk membuktikan ketidakkonsistenan, cari persamaan atau kombinasi yang memaksa ungkapan sama bernilai berbeda. Eliminasi menghasilkan 0 = c, c ≠ 0, berarti tidak konsisten. Persamaan berulang saja belum menentukan klasifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: I: p + q = 4, p + q = 9. Pengurangan memberi 0 = 5; tidak konsisten. II: p + q = 4, 2p + 2q = 8. (1,3) memberi 4 dan 8; konsisten. Hasil akhir: I tak punya solusi, II konsisten. Latihan: Tentukan konsistensi r − s = 2, 2r − 2s = 5; dan a + 2b = 7, 3a + 6b = 21.</p>
<h4>Batas Cakupan</h4><p>Saksi dan kontradiksi adalah kriteria dasar, bukan prosedur umum untuk semua sistem. Tak terlihatnya kontradiksi bukan bukti konsistensi. Banyak solusi berbeda dari keberadaan solusi.</p>
<h4>Keterkaitan</h4><p>Kontradiksi menjadi baris kontradiksi Bab 4E dan kriteria rank Bab 10B; eliminasi Bab 5 membantu menemukannya atau menentukan keberadaan solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>
</details>
<details><summary><h3>E. Jumlah persamaan bukan jumlah kendala bebas</h3></summary>
<p><strong>Catatan:</strong> Jumlah persamaan dan variabel tak menentukan konsistensi atau banyaknya solusi. Sistem seukuran dapat memuat redundansi, kontradiksi, atau kendala berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa ukuran sistem tak menentukan banyaknya solusi dan membedakan redundansi dari kontradiksi.</p>
<h4>Poin bahasan</h4><p>m persamaan dan n variabel memberi ukuran (m,n), bukan klasifikasi solusi. Persamaan redundan dapat diturunkan dari persamaan lain. Jika ruas kiri kelipatan tetapi ruas kanan tidak mengikuti faktor yang sama, timbul kontradiksi. Kendala bebas berkaitan dengan ketergantungan linear baris koefisien, bukan jumlah baris saja.</p>
<h4>Definisi &amp; notasi</h4><p>Ukuran sistem m × n; koefisien A ∈ ℝᵐˣⁿ, ruas kanan b, sehingga Ax = b. Matriks diperbesar [A | b]. Persamaan redundan jika dihapus tanpa mengubah himpunan solusi; kendala bebas tak dapat diturunkan dari syarat lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat m,n tanpa menyimpulkan jumlah solusi. Bandingkan baris koefisien dan ruas kanan untuk mengenali kelipatan atau kombinasi; pastikan hubungan yang sama berlaku di ruas kanan. Uji dengan saksi atau kontradiksi. Eliminasi matriks diperbesar menentukan kendala bebas dan klasifikasi umum.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua sistem 3 × 2. I: x + 2y = 5, 2x + 4y = 10, 3x + 6y = 15. Dua persamaan terakhir kelipatan pertama; (1,2) memberi 5,10,15, jadi konsisten dengan satu kendala bebas. II: x + 2y = 5, 2x + 4y = 10, 3x + 6y = 16. Tiga kali persamaan pertama memberi 3x + 6y = 15; dibandingkan persamaan ketiga, hasilnya 0 = 1. Hasil akhir: I konsisten, II tidak konsisten. Latihan: Bandingkan u + v = 6, 2u + 2v = 12, 3u + 3v = 18 dengan r − 2s = 4, 2r − 4s = 8, 3r − 6s = 13. Tentukan redundansi atau kontradiksi.</p>
<h4>Batas Cakupan</h4><p>Ukuran m × n tidak menentukan rank, konsistensi, atau jumlah solusi. Kendala bebas ditentukan sistematis melalui eliminasi atau rank.</p>
<h4>Keterkaitan</h4><p>Redundansi ditafsirkan geometris pada Bab 2D dan aljabar melalui rank Bab 10A. Eliminasi Bab 5 mengembangkan hubungan variabel, kendala independen, dan solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Geometri sistem dua dan tiga variabel</h2></summary>

<p><strong>Catatan:</strong> Tafsirkan solusi sebagai irisan geometris dan pastikan hasilnya secara aljabar.</p>

<details>
<summary><h3>A. Garis berpotongan dan titik solusi</h3></summary>

<p><strong>Catatan:</strong> Gambar membantu melihat titik potong, tetapi tidak membuktikan koordinat eksak.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Hubungkan solusi tunggal dua persamaan dengan titik potong garis; tentukan dan periksa koordinatnya secara aljabar.</p>

<h4>Poin bahasan</h4>
<p>Persamaan ax+by=c, dengan (a,b) ≠ (0,0), menyatakan garis di ℝ². Solusi sistem adalah titik yang memenuhi semua persamaan. Dua garis berpotongan tepat sekali jika solusi tunggal; eliminasi atau substitusi memberi koordinat eksak.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk a,b,c ∈ ℝ dan (a,b) ≠ (0,0), solusi ax+by=c ialah {(x,y) ∈ ℝ² : ax+by=c}. Titik solusi bersama memenuhi kedua persamaan; jika hanya ada satu, garis berpotongan di titik itu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk a₁x+b₁y=c₁ dan a₂x+b₂y=c₂, kalikan persamaan seperlunya, lalu jumlahkan atau kurangkan untuk mengeliminasi variabel. Selesaikan variabel tersisa, substitusikan, dan periksa hasil pada kedua persamaan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Cari titik potong x+y=3 dan x−y=1. Jumlahkan: 2x=4, jadi x=2. Substitusi: 2+y=3, jadi y=1. Titiknya (2,1); pemeriksaan: 2+1=3 dan 2−1=1. <strong>Latihan:</strong> Cari titik potong 2x+y=7 dan x−y=2, lalu periksa.</p>

<h4>Batas Cakupan</h4>
<p>Koordinat eksak ditentukan secara aljabar, bukan dari gambar. Fokusnya dua garis yang berpotongan; garis sejajar dan berhimpit dibahas berikutnya.</p>

<h4>Keterkaitan</h4>
<p>Ini kasus solusi tunggal dalam klasifikasi rank dan konsistensi (Bab 10C). Eliminasi mendasari operasi baris (Bab 3); kombinasi kolom dibahas pada Bab 11. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

<details>
<summary><h3>B. Garis sejajar dan garis berhimpit</h3></summary>

<p><strong>Catatan:</strong> Bandingkan semua koefisien dan konstanta, termasuk untuk garis vertikal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Bedakan sistem dua garis tanpa solusi dari sistem dengan tak hingga banyak solusi lewat perbandingan persamaan lengkap.</p>

<h4>Poin bahasan</h4>
<p>Jika koefisien dan konstanta sebanding dengan faktor sama, garis berhimpit. Jika koefisien variabel sebanding tetapi konstanta tidak, garis berbeda dan sejajar: sistem tidak konsisten. Eliminasi menghasilkan 0=0 untuk ketergantungan, atau 0=d, d ≠ 0, untuk kontradiksi. Cara ini juga mencakup garis vertikal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Garis berhimpit memiliki titik-titik yang sama dan tak hingga banyak solusi; garis sejajar berbeda tidak memiliki titik bersama. Tripel persamaan a₁x+b₁y=c₁ dan a₂x+b₂y=c₂ sebanding jika (a₂,b₂,c₂)=λ(a₁,b₁,c₁) untuk λ ≠ 0.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan tripel (a₁,b₁,c₁) dan (a₂,b₂,c₂). Jika koefisien x dan y memiliki faktor λ yang sama, c₂=λc₁ berarti berhimpit; c₂ ≠ λc₁ berarti sejajar berbeda. Atau eliminasi: 0=0 berarti tak hingga banyak solusi; 0=d, d ≠ 0, berarti tidak ada solusi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Klasifikasikan 3x−2y=5 dan 6x−4y=10. Kalikan persamaan pertama dengan 2: 6x−4y=10. Pengurangan menghasilkan 0=0; garis berhimpit dan ada tak hingga banyak solusi. <strong>Latihan:</strong> Klasifikasikan 4x+6y=8 dan 2x+3y=5; tentukan konsistensi dan banyak solusi.</p>

<h4>Batas Cakupan</h4>
<p>Jangan membagi dengan koefisien nol; garis vertikal tetap tercakup. Klasifikasi berdasarkan persamaan, bukan ukuran kemiringan pada gambar.</p>

<h4>Keterkaitan</h4>
<p>Hasil 0=0 dan 0=d, d ≠ 0, memperkenalkan konsistensi (Bab 10C) dan tafsir baris inkonsisten dalam bentuk eselon (Bab 4E). Operasi terkait dibahas pada Bab 3. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

<details>
<summary><h3>C. Bidang dan garis irisan di ruang tiga</h3></summary>

<p><strong>Catatan:</strong> Parameter menyatakan gerak pada garis; nyatakan ketiga koordinat sebagai fungsi parameter.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Tafsirkan dua persamaan tiga variabel sebagai bidang dan nyatakan irisan garis secara parametrik jika kendalanya independen.</p>

<h4>Poin bahasan</h4>
<p>Persamaan ax+by+cz=d, dengan (a,b,c) ≠ (0,0,0), menyatakan bidang di ℝ³. Dua bidang berbeda dapat beririsan pada garis, dengan satu derajat kebebasan. Jadikan variabel bebas parameter t, lalu nyatakan semua koordinat sebagai fungsi t.</p>

<h4>Definisi &amp; notasi</h4>
<p>Garis parametrik berbentuk (x,y,z)=(x₀,y₀,z₀)+t(u,v,w), t ∈ ℝ. Titik (x₀,y₀,z₀) berada pada garis dan (u,v,w) menyatakan arahnya; setara dengan menuliskan x(t), y(t), z(t).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi hingga dua variabel dinyatakan melalui satu variabel bebas. Tetapkan variabel itu t ∈ ℝ, tulis ketiga koordinat sebagai fungsi t, lalu substitusikan ke kedua persamaan. Keduanya harus menjadi identitas untuk setiap t.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Cari irisan x+y+z=5 dan x−y=1. Tetapkan z=t. Dari persamaan kedua, x=y+1. Substitusi memberi 2y+1+t=5, jadi y=2−t/2 dan x=3−t/2. Maka (x,y,z)=(3−t/2, 2−t/2, t), t ∈ ℝ. Pemeriksaan: x+y+z=5 dan x−y=1. <strong>Latihan:</strong> Nyatakan irisan 2x+y+z=4 dan x−z=1 secara parametrik, lalu periksa.</p>

<h4>Batas Cakupan</h4>
<p>Fokusnya dua bidang independen beririsan pada garis. Teori normal, hasil kali silang, bidang berhimpit, dan bidang sejajar berbeda tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Parameter menunjukkan variabel bebas pada sistem dengan tak hingga banyak solusi (Bab 10C). Eliminasi memakai operasi baris (Bab 3); hubungan solusi dan kolom dibahas pada Bab 11. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

<details>
<summary><h3>D. Tiga bidang dengan garis bersama</h3></summary>

<p><strong>Catatan:</strong> Persamaan ketiga mungkin mengikuti dua persamaan lain tanpa mengubah irisan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Kenali persamaan ketiga sebagai kombinasi linear dua persamaan lain dan tentukan garis solusi dengan satu parameter.</p>

<h4>Poin bahasan</h4>
<p>Tiga persamaan tiga variabel tidak selalu menentukan satu titik. Persamaan ketiga bisa menjadi akibat dua persamaan pertama; dua kendala independen dapat menentukan garis. Hubungan linear harus mencakup koefisien variabel dan konstanta.</p>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan redundan adalah kombinasi linear persamaan lain yang tidak menambah kendala. Tiga bidang memiliki garis bersama jika titik yang memenuhi ketiganya membentuk garis irisan dua kendala independen.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji apakah koefisien dan konstanta persamaan ketiga merupakan kombinasi linear persamaan sebelumnya. Jika ya, selesaikan dua persamaan independen, tetapkan variabel bebas t, dan nyatakan koordinat sebagai fungsi t. Substitusikan ke semua persamaan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan solusi bersama x+y+z=6, x−y=2, dan 2x+z=8. Jumlahkan dua persamaan pertama: 2x+z=8, yaitu persamaan ketiga. Tetapkan y=t; x=t+2. Persamaan pertama memberi z=4−2t. Jadi, (x,y,z)=(t+2,t,4−2t), t ∈ ℝ. Pemeriksaan memenuhi ketiga persamaan. <strong>Latihan:</strong> Tentukan solusi bersama x+y+z=7, 2x−y=1, dan 3x+z=8; periksa apakah persamaan ketiga menambah kendala.</p>

<h4>Batas Cakupan</h4>
<p>Redundansi tidak berarti sistem kosong atau semua persamaan identik. Fokusnya persamaan ketiga yang mengikuti dua kendala; irisan satu titik atau kosong tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Kendala turunan menunjukkan jumlah persamaan tidak selalu sama dengan jumlah kendala independen. Eliminasi mendeteksi ketergantungan (Bab 3), konsistensi dan rank dibahas pada Bab 10C, serta kombinasi kolom pada Bab 11. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

<details>
<summary><h3>E. Persamaan degenerat dan ruang seluruhnya</h3></summary>

<p><strong>Catatan:</strong> Pastikan persamaan mendefinisikan garis atau bidang sebelum menafsirkannya secara geometris.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Bedakan garis atau bidang dari persamaan degenerat yang solusinya seluruh ruang atau himpunan kosong, serta tentukan dampaknya pada irisan.</p>

<h4>Poin bahasan</h4>
<p>Jika semua koefisien variabel dan konstanta nol, persamaan berlaku di seluruh ruang. Jika koefisien variabel nol tetapi konstanta tidak nol, tidak ada solusi. Jadi, 0x+0y=0 bukan garis, sedangkan 0x+0y=1 memiliki solusi ∅. Irisan dengan 0=0 mempertahankan kendala lain; irisan dengan 0=c, c ≠ 0, kosong.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk ax+by=c, jika a=b=0 dan c=0, semua (x,y) ∈ ℝ² memenuhi persamaan; jika c ≠ 0, tidak ada solusi. Aturan serupa di ℝ³: 0x+0y+0z=0 menyatakan ℝ³, sedangkan 0x+0y+0z=c, c ≠ 0, menyatakan ∅.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa koefisien variabel. Jika ada yang tidak nol, persamaan menyatakan garis di ℝ² atau bidang di ℝ³. Jika semuanya nol, konstanta nol berarti seluruh ruang; konstanta tak nol berarti ∅. Gabungkan dengan kendala lain untuk menentukan irisan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Irisan x+2y=5 dengan 0x+0y=0 tetap garis x+2y=5. Tetapkan y=t; x=5−2t, sehingga irisan {(5−2t,t): t ∈ ℝ}. Pemeriksaan: (5−2t)+2t=5. Jika persamaan kedua menjadi 0x+0y=1, diperoleh 0=1 dan irisan ∅. <strong>Latihan:</strong> Tentukan solusi 3x−y=4 bersama 0x+0y=0, lalu jika persamaan kedua menjadi 0x+0y=−2.</p>

<h4>Batas Cakupan</h4>
<p>Tidak setiap persamaan linear menyatakan garis atau bidang. Fokusnya koefisien variabel yang semuanya nol dan dampaknya pada solusi.</p>

<h4>Keterkaitan</h4>
<p>Kasus 0=0 dan 0=c, c ≠ 0, memberi tafsir geometris baris nol: yang pertama tidak menambah kendala, yang kedua menunjukkan ketidakkonsistenan. Bentuk eselon dan baris inkonsisten dibahas pada Bab 4E; konsistensi sistem pada Bab 10C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

</details>
<details>
<summary><h2>Bab 3: Operasi baris yang mempertahankan solusi</h2></summary>

<p><strong>Catatan:</strong> Tiga operasi baris elementer mempertahankan solusi karena dapat dibatalkan. Operasikan seluruh baris, termasuk ruas kanan.</p>

<details>
<summary><h3>A. Menukar dua persamaan</h3></summary>
<p><strong>Catatan:</strong> Menukar urutan persamaan tidak mengubah syarat yang dipenuhi bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan pertukaran persamaan mempertahankan solusi dan menentukan inversnya.</p>
<h4>Poin bahasan</h4>
<p>Tukar seluruh baris, termasuk ruas kanan. Pertukaran yang sama membatalkan dirinya; pertukaran kolom berbeda karena kolom terkait dengan variabel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rᵢ ↔ Rⱼ menukar seluruh entri baris ke-i dan ke-j pada matriks diperbesar. Solusi adalah tupel yang memenuhi setiap persamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan Rᵢ ↔ Rⱼ pada baris lengkap. Mengulanginya mengembalikan susunan semula, sehingga solusi tetap sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tukar 3x + y = 7 dan x − y = 1: [3, 1 | 7], [1, −1 | 1] menjadi [1, −1 | 1], [3, 1 | 7]. Dari x − y = 1, x = 1 + y; substitusi memberi 3(1 + y) + y = 7, jadi y = 1 dan x = 2. Pemeriksaan: 3(2) + 1 = 7 dan 2 − 1 = 1. Menukar kembali memulihkan urutan awal, bukan mengubah solusi.</p>
<p>Latihan: Tukar urutan 2x + 3y = 13 dan x − 2y = −1. Tentukan solusi dan jelaskan mengapa pertukaran tidak mengubahnya.</p>
<h4>Batas Cakupan</h4>
<p>Pertukaran baris hanya mengubah urutan persamaan; pertukaran kolom dapat mengubah koefisien variabel berlabel tetap. Strategi memilih pivot dibahas kemudian.</p>
<h4>Keterkaitan</h4>
<p>Pertukaran berguna saat calon pivot bernilai nol; kesamaan solusi menjadi dasar eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Mengalikan seluruh baris dengan skalar tak nol</h3></summary>
<p><strong>Catatan:</strong> Pengali nol menghapus informasi; skalar tak nol menjamin operasi dapat dibatalkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan penskalaan baris, menjelaskan syarat skalar tak nol, dan membedakannya dari pengalian dengan nol.</p>
<h4>Poin bahasan</h4>
<p>Kalikan semua koefisien dan ruas kanan dengan skalar yang sama. Jika c ≠ 0, kalikan balik dengan 1/c. Pengalian dengan nol menghasilkan 0 = 0 dan dapat menghapus syarat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rᵢ ← cRᵢ mengganti setiap entri baris ke-i dengan c kali entri itu. Jika c ≠ 0, inversnya Rᵢ ← (1/c)Rᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>a₁x₁ + ⋯ + aₙxₙ = b menjadi ca₁x₁ + ⋯ + caₙxₙ = cb. Untuk c ≠ 0, kalikan hasilnya dengan 1/c; jangan mengubah satu sisi saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: R₁ ← (1/5)R₁ pada 5x − 10y = 15 mengubah [5, −10 | 15] menjadi [1, −2 | 3], yaitu x − 2y = 3. Invers R₁ ← 5R₁ memulihkan baris awal. Jika dikalikan nol, persamaan menjadi 0 = 0, yang dipenuhi (0, 0), tetapi pasangan itu tidak memenuhi persamaan awal. Jadi pengalian dengan nol tidak ekuivalen.</p>
<p>Latihan: Kalikan 6x + 9y = 12 dengan −1/3. Tuliskan baris hasil dan inversnya; jelaskan mengapa pengalian dengan nol tidak dapat dibatalkan.</p>
<h4>Batas Cakupan</h4>
<p>Skalar dapat positif, negatif, bulat, atau pecahan, tetapi harus tak nol. Skalakan seluruh baris, bukan satu koefisien.</p>
<h4>Keterkaitan</h4>
<p>Larangan membagi dengan nol penting saat parameter menentukan sahnya eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>C. Menambahkan kelipatan baris lain</h3></summary>
<p><strong>Catatan:</strong> Baris sumber tidak berubah, sehingga invers dapat diterapkan langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghilangkan koefisien dengan kelipatan baris lain, mengubah seluruh baris sasaran, dan membuktikan operasi dapat dibatalkan.</p>
<h4>Poin bahasan</h4>
<p>Untuk i ≠ j, baris sumber Rⱼ tetap. Pilih c agar aᵢₖ + caⱼₖ = 0; inversnya memakai −c. c boleh nol. Sumber dan sasaran yang sama merupakan kasus berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rᵢ ← Rᵢ + cRⱼ, i ≠ j, mengganti baris sasaran dengan jumlah baris itu dan c kali baris sumber. Inversnya Rᵢ ← Rᵢ − cRⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghilangkan aᵢₖ, jika aⱼₖ ≠ 0, pilih c = −aᵢₖ/aⱼₖ. Hitung seluruh entri baris sasaran, termasuk ruas kanan; biarkan sumber tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan 6x + 2y = 14 dan 3x − 4y = 1. Terapkan R₂ ← R₂ − (1/2)R₁: [3, −4 | 1] − [3, 1 | 7] = [0, −5 | −6]. Maka y = 6/5; persamaan pertama memberi 6x + 12/5 = 14, jadi x = 29/15. Pemeriksaan: 6(29/15) + 2(6/5) = 14 dan 3(29/15) − 4(6/5) = 1. Inversnya R₂ ← R₂ + (1/2)R₁.</p>
<p>Latihan: Untuk 5x + 3y = 16 dan 10x − y = 8, hilangkan koefisien x pada baris kedua, lalu tentukan dan periksa solusi.</p>
<h4>Batas Cakupan</h4>
<p>Untuk i ≠ j, operasi selalu reversibel. Jika i = j, hasilnya (1 + c)Rᵢ dan tidak reversibel saat c = −1. Penskalaan berbeda dan mensyaratkan c ≠ 0.</p>
<h4>Keterkaitan</h4>
<p>Memilih kelipatan baris untuk meniadakan entri menjadi langkah eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>D. Ruas kanan mengikuti operasi yang sama</h3></summary>
<p><strong>Catatan:</strong> Kolom konstanta bagian dari persamaan, bukan catatan terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengoperasikan matriks diperbesar secara konsisten, menghitung perubahan ruas kanan, dan mengenali kesalahan mengabaikannya.</p>
<h4>Poin bahasan</h4>
<p>Baris mewakili persamaan lengkap; operasi berlaku pada seluruh entri baris sasaran. Mengubah koefisien tanpa memperbarui ruas kanan umumnya menghasilkan sistem berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks diperbesar [A | b] memuat matriks koefisien A dan ruas kanan b. Baris [aᵢ₁, …, aᵢₙ | bᵢ] menyatakan aᵢ₁x₁ + ⋯ + aᵢₙxₙ = bᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Rᵢ ← Rᵢ + cRⱼ, koefisien menjadi aᵢₖ + caⱼₖ dan ruas kanan bᵢ + cbⱼ. Baca baris hasil sebagai persamaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sistem 2x + 3y = 8 dan 5x − y = 4 memiliki baris [2, 3 | 8], [5, −1 | 4]. Terapkan R₂ ← R₂ − 2R₁: [5, −1 | 4] − [4, 6 | 16] = [1, −7 | −12], yakni x − 7y = −12. Dengan x = 7y − 12, persamaan pertama memberi 17y = 32, jadi y = 32/17 dan x = 20/17. Pemeriksaan: 2(20/17) + 3(32/17) = 8 dan 5(20/17) − 32/17 = 4.</p>
<p>Latihan: Pada 3x + 2y = 7 dan 4x − 3y = 6, lakukan R₂ ← R₂ − R₁. Tuliskan baris dan persamaan baru, termasuk ruas kanan.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya membaca persamaan dari matriks diperbesar, bukan merepresentasikan operasi dengan matriks elementer. Garis [A | b] tidak membatasi operasi baris.</p>
<h4>Keterkaitan</h4>
<p>Memperbarui ruas kanan penting dalam setiap jejak eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>E. Membatalkan operasi untuk membuktikan kesetaraan</h3></summary>
<p><strong>Catatan:</strong> Operasi maju dan invers membuktikan tidak ada solusi yang hilang atau bertambah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kesetaraan dua sistem dengan inklusi himpunan solusi dalam dua arah.</p>
<h4>Poin bahasan</h4>
<p>Sistem ekuivalen jika himpunan solusinya sama, bukan hanya memiliki satu solusi bersama. Setiap operasi baris elementer mempunyai invers sah; menguji satu tupel hanya memeriksa satu contoh.</p>
<h4>Definisi &amp; notasi</h4>
<p>S(A, b) = {x : Ax = b}. Dua sistem ekuivalen jika S(A, b) = S(A′, b′), yakni masing-masing himpunan terkandung dalam yang lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk S → S′, tunjukkan setiap solusi S memenuhi S′. Gunakan invers untuk menunjukkan setiap solusi S′ memenuhi S. Kedua inklusi membuktikan kesamaan; saat penskalaan, pastikan c ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada x + 2y = 9 dan 4x − y = 3, lakukan R₂ ← R₂ − 4R₁: [4, −1 | 3] − 4[1, 2 | 9] = [0, −9 | −33]. Maka y = 11/3 dan x = 5/3. Inversnya R₂ ← R₂ + 4R₁. Setiap solusi awal memenuhi persamaan hasil karena persamaan kedua dikurangi empat kali persamaan pertama; invers memulihkan persamaan kedua. Pemeriksaan: 5/3 + 2(11/3) = 9 dan 4(5/3) − 11/3 = 3.</p>
<p>Latihan: Pada 2x − y = 1 dan 3x + 4y = 18, lakukan R₂ ← R₂ − (3/2)R₁. Tuliskan invers dan jelaskan kedua inklusi himpunan solusi.</p>
<h4>Batas Cakupan</h4>
<p>Bukti berlaku untuk operasi reversibel. Memeriksa beberapa tupel tidak menggantikan argumen bagi setiap solusi.</p>
<h4>Keterkaitan</h4>
<p>Kesetaraan sistem menjamin eliminasi mempertahankan semua solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>F. Mengapa operasi kolom bukan operasi baris</h3></summary>
<p><strong>Catatan:</strong> Kolom koefisien terikat pada urutan variabel; menukarnya tanpa mengubah label dapat mengubah sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan perubahan urutan persamaan dan variabel serta menjelaskan dampak pertukaran kolom pada koordinat solusi.</p>
<h4>Poin bahasan</h4>
<p>Baris mewakili persamaan, kolom variabel. Menukar baris hanya menyusun ulang persamaan; menukar kolom mengubah koefisien yang melekat pada variabel. Jika label ikut ditukar, tafsirkan ulang koordinat solusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam urutan x₁, …, xₙ, kolom ke-j berisi koefisien xⱼ. Pertukaran kolom menukar koefisien variabel pada setiap persamaan; pelabelan ulang juga menukar makna koordinat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan urutan variabel, tulis sistem sebelum dan sesudah pertukaran dengan label tetap, lalu hitung solusi. Bedakan perubahan himpunan solusi dari pertukaran koordinat akibat pelabelan ulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sistem 2x + y = 6 dan 3x + 2y = 11 memiliki solusi (x, y) = (1, 4). Setelah kolom ditukar dengan label tetap, sistem menjadi x + 2y = 6 dan 2x + 3y = 11. Solusi baru (4, 1), sebab 4 + 2 = 6 dan 8 + 3 = 11. Himpunan solusi berlabel tetap berubah; koordinat tampak bertukar karena koefisien x dan y ikut bertukar.</p>
<p>Latihan: Sistem 3x + 2y = 12 dan x + 4y = 14 memiliki solusi x = 2 dan y = 3. Tukar kolom koefisien dengan label tetap, tentukan solusi baru, dan jelaskan hubungannya dengan solusi semula.</p>
<h4>Batas Cakupan</h4>
<p>Metode utama memakai operasi baris elementer. Subbab ini membedakan makna pertukaran kolom tanpa mengembangkan teori transformasi kolom.</p>
<h4>Keterkaitan</h4>
<p>Makna kolom mengikuti urutan variabel yang ditetapkan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Matriks diperbesar dan bentuk eselon</h2></summary>
<p><strong>Catatan:</strong> REF memperlihatkan ukuran sistem, pivot, dan baris terakhir. Periksa matriks diperbesar agar koefisien dan konstanta tetap terlihat.</p>
<details>
<summary><h3>A. Membaca ukuran matriks diperbesar</h3></summary>
<p><strong>Catatan:</strong> Cocokkan kolom koefisien dengan urutan variabel; kolom konstanta bukan variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan m persamaan dan n variabel dengan ukuran A, b, dan matriks diperbesar; tiap baris mewakili satu persamaan.</p>
<h4>Poin bahasan</h4><p>m persamaan memberi m baris, n variabel memberi n kolom koefisien, dan b memiliki m entri. [A | b] berukuran m×(n+1); kolom terakhir memuat konstanta.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Ax=b, A ∈ ℝ<sup>m×n</sup>, b ∈ ℝ<sup>m</sup>, dan x ∈ ℝ<sup>n</sup>. Matriks diperbesar [A | b] ∈ ℝ<sup>m×(n+1)</sup>; baris ke-i memuat koefisien dan konstanta persamaan ke-i.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan m, n, dan urutan variabel; susun A dan b menurut urutan itu, lalu bentuk [A | b]. Periksa ukuran A m×n, b dengan m entri, dan [A | b] m×(n+1). Isi 0 jika variabel tidak muncul.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sistem 2x−y+3z=7 dan x+4y−z=−2, dengan urutan x,y,z, memberi A=[[2,−1,3],[1,4,−1]] (2×3), b=[7,−2]ᵀ (2×1), dan [A | b]=[[2,−1,3,7],[1,4,−1,−2]] (2×4). Ada 2 baris persamaan dan 1 kolom konstanta. Latihan: Tuliskan A, b, [A | b], serta ukurannya untuk 3u+2v=5, −u+4v=6, 2u−v=−1.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas penyimpanan koefisien, konstanta, dan ukuran; operasi baris serta solusi dibahas kemudian.</p>
<h4>Keterkaitan</h4><p>Ukuran A menunjukkan Ax memetakan ℝⁿ ke ℝᵐ, landasan transformasi linear (Bab 11A); Ax=b menjadi landasan operasi baris (Bab 5). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>
<details>
<summary><h3>B. Entri pemimpin dan baris nol</h3></summary>
<p><strong>Catatan:</strong> Pindai hingga kolom konstanta agar kontradiksi terlihat. Entri pemimpin ialah entri tak nol paling kiri; belum tentu pivot variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan entri tak nol pertama, mengenali baris nol, dan menafsirkan pemimpin di kolom konstanta.</p>
<h4>Poin bahasan</h4><p>Pindai dari kiri ke kanan. Baris nol tidak memiliki pemimpin; pemimpin di kolom koefisien dapat menjadi pivot variabel, sedangkan di kolom konstanta menandakan kontradiksi. Pivot ialah posisi utama dalam hasil eliminasi.</p>
<h4>Definisi &amp; notasi</h4><p>Pada baris (a₁,…,aₙ;c), pemimpin koefisien ialah aⱼ dengan indeks terkecil j dan aⱼ≠0, jika ada. Jika semua aⱼ=0 tetapi c≠0, baris menyatakan 0=c dengan pemimpin di kolom konstanta. Jika c=0 juga, baris itu baris nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa [A | b] sampai kolom terakhir. Catat kolom entri tak nol pertama atau tandai baris nol. Pemimpin di kolom n+1 berarti 0=c, c≠0; kolom konstanta bukan variabel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: (0,−3,5;8) berpemimpin −3 di kolom 2 dan menyatakan −3x₂+5x₃=8. (0,0,0;−6) menyatakan 0=−6, kontradiksi; (0,0,0;0) menyatakan 0=0 dan tidak punya pemimpin. Latihan: Tentukan pemimpin atau status baris dan persamaannya: (4,0,−2;1), (0,0,7;−3), (0,0,0;0).</p>
<h4>Batas Cakupan</h4><p>Pemimpin di kolom konstanta bukan variabel baru, melainkan tanda sistem tidak konsisten. Banyak solusi dibahas bersama rank dan ruang solusi.</p>
<h4>Keterkaitan</h4><p>Pemindaian baris membantu membaca eliminasi. Pivot di kolom konstanta menjelaskan kemungkinan rank matriks diperbesar melebihi rank matriks koefisien (Bab 10B). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details>
<summary><h3>C. Syarat bentuk eselon baris</h3></summary>
<p><strong>Catatan:</strong> REF memenuhi syarat tertentu, bukan harus diagonal; pivot tidak harus 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji REF dari urutan baris, pergeseran pivot, dan entri di bawah pivot; pivot tak harus 1 dan entri di atasnya tak harus nol.</p>
<h4>Poin bahasan</h4><p>Baris nol berada di bawah baris tak nol; pivot tiap baris bergeser ke kanan; entri di bawah pivot nol. Pivot boleh bukan 1 dan entri di atasnya boleh tak nol; RREF lebih ketat.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks berada dalam REF jika baris nol berada di bawah baris tak nol, posisi pivot baris tak nol bergeser ke kanan, dan entri di bawah pivot nol. Pivot 1 serta nol di atasnya bukan syarat REF, tetapi syarat RREF.</p>
<h4>Rumus &amp; prosedur</h4><p>Temukan pemimpin tiap baris tak nol. Pastikan baris nol di bawahnya, posisi pivot p₁&lt;p₂&lt;…, dan semua entri di bawah pivot nol. Catat syarat yang gagal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: [[3,−2,5],[0,−4,1],[0,0,0]] punya pivot 3 di kolom 1 dan −4 di kolom 2; baris nol di bawahnya dan entri di bawah pivot nol. Ini REF meski pivot bukan 1 dan ada entri tak nol di atas pivot kolom 2. [[0,2,1],[5,0,3]] bukan REF: pivot bergeser dari kolom 2 ke 1, bukan ke kanan. Latihan: Uji [[2,1,0],[0,0,−5],[0,0,0]] dan [[1,4,2],[0,3,−1],[0,2,6]].</p>
<h4>Batas Cakupan</h4><p>REF tidak mewajibkan pivot 1 atau nol di atas pivot. Eliminasi maju dapat menghasilkan REF; eliminasi balik dapat menghasilkan RREF.</p>
<h4>Keterkaitan</h4><p>Eliminasi Gauss menghasilkan REF (Bab 5), yang dapat dilanjutkan dengan eliminasi balik (Bab 6A); RREF memudahkan pembacaan solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details>
<summary><h3>D. Kolom yang dilewati saat mencari pivot</h3></summary>
<p><strong>Catatan:</strong> Pivot tak harus di diagonal. Kolom tanpa pivot tetap memuat informasi variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melanjutkan eliminasi saat kolom kandidat tak memiliki pivot, mengenali kolom bebas, dan membedakan kolom variabel dari konstanta.</p>
<h4>Poin bahasan</h4><p>Cari pivot pada atau di bawah baris aktif. Jika semua entri bagian aktif kolom nol, lewati kolom. Setelah memilih pivot, nolkan entri di bawahnya dan majukan baris aktif. Kolom variabel tanpa pivot menjadi bebas jika sistem konsisten; kolom konstanta tetap diperiksa untuk kontradiksi.</p>
<h4>Definisi &amp; notasi</h4><p>Baris aktif ialah baris pertama yang belum memiliki pivot. Kolom dilewati bila semua entri pada atau di bawahnya nol. Kolom variabel tanpa pivot dalam REF disebut kolom bebas; ini tidak menjamin konsistensi.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai r=1, j=1 pada [A | b]. Jika kolom j punya entri tak nol pada atau di bawah r, pilih pivot, tukar baris bila perlu, lalu gunakan Rᵢ←Rᵢ−(aᵢⱼ/aᵣⱼ)Rᵣ untuk meniadakan entri di bawahnya; majukan r dan j. Jika tidak, lewati j tanpa memajukan r. Sesudah kolom variabel, periksa baris kontradiksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: [[0,2,1,5],[0,4,3,11]] melewati kolom variabel 1. Pivot pertama 2 di kolom 2; R₂←R₂−2R₁ memberi baris kedua (0,0,1;1), sehingga REF [[0,2,1,5],[0,0,1,1]], dengan pivot kolom 2 dan 3 serta tanpa kontradiksi. Latihan: Eliminasi maju [[0,3,−1,4],[0,6,2,10]]; tentukan kolom terlewati, pivot, dan kontradiksi.</p>
<h4>Batas Cakupan</h4><p>Kolom nol pertama tidak berarti sistem tanpa solusi; konsistensi ditentukan oleh baris berkoefisien nol dan konstanta tak nol.</p>
<h4>Keterkaitan</h4><p>Kolom variabel tanpa pivot menjadi variabel bebas dalam parameterisasi jika sistem konsisten (Bab 7A). Melewati kolom adalah bagian eliminasi Gauss (Bab 5). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>
<details>
<summary><h3>E. Baris kontradiksi dan baris identitas</h3></summary>
<p><strong>Catatan:</strong> Baris berkoefisien nol dapat menyatakan identitas atau kontradiksi; periksa konstanta untuk membedakannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan identitas 0=0 dari kontradiksi 0=c, c≠0, dan menyimpulkan bahwa satu kontradiksi membuat sistem tidak konsisten.</p>
<h4>Poin bahasan</h4><p>Baris (0,…,0;0) ialah identitas, tak menambah kendala; (0,…,0;c), c≠0, ialah kontradiksi. Identitas dapat diabaikan saat membaca kendala baru, tetapi kontradiksi meniadakan solusi, berapa pun variabel bebasnya.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam [A | b], (0,…,0;c) mewakili 0=c. c=0 memberi identitas atau baris nol; c≠0 memberi kontradiksi. Sistem konsisten jika dan hanya jika bentuk eselon ekuivalen baris tidak memuat kontradiksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah eliminasi, periksa tiap baris. Koefisien tak semuanya nol berarti masih ada kendala; jika semua nol, c=0 memberi identitas dan c≠0 memberi kontradiksi, jadi tak ada solusi. Tentukan pivot dan variabel bebas setelah memastikan konsistensi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x+y=2, 2x+2y=4, 3x+3y=7 memberi matriks diperbesar 3×3, [[1,1,2],[2,2,4],[3,3,7]]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−3R₁, lalu tukar baris 2 dan 3: REF [[1,1,2],[0,0,1],[0,0,0]]. Baris kedua 0=1 kontradiksi; baris ketiga 0=0 identitas. Sistem tidak konsisten. Latihan: Eliminasi baris 2p−q=1, 4p−2q=2, 6p−3q=5; tentukan baris akhir dan konsistensinya.</p>
<h4>Batas Cakupan</h4><p>Baris kontradiksi membuat seluruh sistem tak punya solusi, meski baris lain menyisakan variabel bebas. Dimensi ruang solusi dan parameterisasi lengkap dibahas tersendiri.</p>
<h4>Keterkaitan</h4><p>Periksa kontradiksi sebelum menghitung parameter (Bab 10D) dan saat mengaudit konsistensi (Bab 18C). Kriterianya berkaitan dengan perbandingan rank A dan [A | b] (Bab 10B). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>
</details>
<details><summary><h2>Bab 5: Eliminasi Gauss dan substitusi balik</h2></summary>
<p><strong>Catatan:</strong> Eliminasi maju mengubah sistem ke bentuk eselon baris (REF); substitusi balik menentukan variabel dari bawah ke atas. Catat operasi dan hasil antara.</p>
<details><summary><h3>A. Memilih pivot tak nol</h3></summary>
<p><strong>Catatan:</strong> Pertukaran baris memungkinkan eliminasi saat calon pivot nol tanpa mengubah himpunan solusi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan pivot tak nol dan memilih baris yang dipindah; membedakan pertukaran baris dari kolom.</p>
<h4>Poin bahasan</h4><p>Pivot dicari pada blok aktif. Jika entri calon pivot nol, periksa baris di bawahnya; jika semuanya nol, lanjut ke kolom koefisien berikutnya. Pertukaran baris mempertahankan solusi, tetapi pertukaran kolom mengubah urutan variabel. Pertahankan pecahan eksak.</p>
<h4>Definisi &amp; notasi</h4><p>Pada matriks diperbesar [A | b], pivot p = aᵢⱼ ≠ 0. Rᵢ ↔ Rₖ berarti menukar baris i dan k. Kolom konstanta bukan kolom pivot variabel.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa aᵢⱼ. Jika nol, cari k &gt; i dengan aₖⱼ ≠ 0 dan tukar Rᵢ ↔ Rₖ. Jika tak ada, jangan membagi dengan nol; lanjut ke kolom koefisien berikutnya. Catat pertukaran; jangan menukar kolom.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> [[0, 2 | 4], [1, 3 | 7]]. Karena entri pertama kolom pertama nol dan entri di bawahnya 1, tukar R₁ ↔ R₂, menghasilkan [[1, 3 | 7], [0, 2 | 4]]. Dari 2y = 4, y = 2; dari x + 3(2) = 7, x = 1. Jawaban akhir: (x, y) = (1, 2).<br><strong>Latihan:</strong> Pada [[0, −2 | 6], [4, 1 | 9]], tentukan operasi untuk memperoleh pivot pertama tak nol dan matriks hasilnya. Perlukah menukar kolom?</p>
<h4>Batas Cakupan</h4><p>Dibahas pivot dalam eliminasi eksak; pivot parsial untuk mengurangi galat pembulatan dibahas pada bab numerik. Kolom tanpa entri tak nol pada baris tersedia dilewati.</p>
<h4>Keterkaitan</h4><p>Pertukaran baris ialah operasi elementer (Bab 3A). Sistem berparameter yang memerlukan pertukaran dibahas pada Bab 12E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>
</details>
<details><summary><h3>B. Menghilangkan entri di bawah pivot</h3></summary>
<p><strong>Catatan:</strong> Pengali eliminasi dipilih agar entri sasaran menjadi nol.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pengali, menerapkannya pada seluruh baris augmented, dan memeriksa hasil.</p>
<h4>Poin bahasan</h4><p>Pengali ialah entri sasaran dibagi pivot. Operasi mencakup seluruh baris, termasuk kolom konstanta; baris pivot tetap. Periksa entri sasaran dan ruas kanan, serta pertahankan pecahan eksak.</p>
<h4>Definisi &amp; notasi</h4><p>Jika p = aᵢⱼ ≠ 0 dan entri sasaran aₖⱼ, mₖᵢ = aₖⱼ/p. Operasi Rₖ ← Rₖ − mₖᵢRᵢ memberi aₖⱼ − mₖᵢp = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan p ≠ 0. Untuk setiap baris k di bawah pivot, hitung mₖᵢ = aₖⱼ/p; lakukan Rₖ ← Rₖ − mₖᵢRᵢ pada seluruh kolom. Verifikasi nol di kolom pivot.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada [[3, 2 | 7], [6, −1 | 8]], m = 6/3 = 2. R₂ ← R₂ − 2R₁ memberi (0, −5, −6), jadi matriks [[3, 2 | 7], [0, −5 | −6]]. Maka y = 6/5 dan 3x + 12/5 = 7, sehingga x = 23/15. Jawaban akhir: (x, y) = (23/15, 6/5).<br><strong>Latihan:</strong> Pada [[4, −3 | 5], [−8, 2 | −10]], hitung pengali dan matriks hasil satu operasi eliminasi.</p>
<h4>Batas Cakupan</h4><p>Hitungan memakai aritmetika eksak; pembulatan dan analisis galat tidak dibahas. Operasi diterapkan pada seluruh baris.</p>
<h4>Keterkaitan</h4><p>Operasi baris elementer dapat dibalik (Bab 3C); eliminasi berulang pada blok tersisa dibahas pada Bab 5C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details><summary><h3>C. Mengulang proses pada blok tersisa</h3></summary>
<p><strong>Catatan:</strong> Eliminasi berulang pada blok aktif yang mengecil; nol yang terbentuk harus tetap terjaga.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melaksanakan eliminasi maju bertahap, memperbarui blok aktif, mempertahankan nol, dan mengenali REF untuk substitusi balik.</p>
<h4>Poin bahasan</h4><p>Hilangkan entri di bawah tiap pivot. Blok aktif berikutnya berada di baris bawah dan kolom kanan pivot; pertukaran baris mungkin diperlukan. Letakkan baris nol di bawah baris tak nol. Berhenti saat tak ada pivot yang dapat dipilih.</p>
<h4>Definisi &amp; notasi</h4><p>Blok aktif ialah bagian belum diproses: baris di bawah pivot terakhir dan kolom koefisien di kanannya. REF memiliki baris nol di bawah baris tak nol, pivot bergeser ke kanan pada baris berikutnya, serta nol di bawah setiap pivot.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih pivot tak nol; jika perlu, tukar baris. Hilangkan entri di bawahnya dengan Rₖ ← Rₖ − (aₖⱼ/p)Rᵢ. Majukan blok aktif dan lanjutkan di kolom kanan pivot. Pada REF, mulai dari baris tak nol terbawah: xᵢ = (bᵢ − ∑ⱼ&gt;ᵢ aᵢⱼxⱼ)/aᵢᵢ jika aᵢᵢ ≠ 0.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Selesaikan x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2. Matriks awal [[1, 1, 1 | 6], [2, −1, 1 | 3], [1, 2, −1 | 2]]. R₂ ← R₂ − 2R₁ dan R₃ ← R₃ − R₁ memberi [[1, 1, 1 | 6], [0, −3, −1 | −9], [0, 1, −2 | −4]]. Lalu R₃ ← R₃ + (1/3)R₂ memberi REF [[1, 1, 1 | 6], [0, −3, −1 | −9], [0, 0, −7/3 | −7]]. Substitusi balik: z = 3, y = 2, x = 1. Jawaban akhir: (x, y, z) = (1, 2, 3); ruas kiri sistem asal menjadi 6, 3, 2.<br><strong>Latihan:</strong> Selesaikan x + y + z = 5, 2x − y = 1, x + 2y + z = 6. Tuliskan REF sebelum substitusi balik.</p>
<h4>Batas Cakupan</h4><p>Eliminasi tidak selalu memberi pivot untuk setiap variabel. Dapat muncul baris nol, variabel bebas, atau baris yang menunjukkan ketidakkonsistenan; penentuan seluruh himpunan solusi dibahas pada topik konsistensi dan ruang solusi.</p>
<h4>Keterkaitan</h4><p>Proses ini menerapkan bentuk eselon pada Bab 4C dan menyiapkan substitusi balik pada Bab 5D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details><summary><h3>D. Substitusi balik pada sistem segitiga</h3></summary>
<p><strong>Catatan:</strong> Baca persamaan dari bawah ke atas agar variabel yang diperlukan sudah diketahui.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan sistem segitiga atas dari baris terbawah dan mengenali baris dengan variabel bebas.</p>
<h4>Poin bahasan</h4><p>Baris terbawah menentukan variabel paling kanan jika koefisiennya tak nol. Substitusikan nilainya ke baris di atas, kurangi kontribusi variabel diketahui dari ruas kanan, lalu bagi dengan pivot. Pivot nol bukan pembagi; nyatakan variabel bebas sebagai parameter.</p>
<h4>Definisi &amp; notasi</h4><p>Sistem segitiga atas: aᵢᵢxᵢ + ∑ⱼ&gt;ᵢ aᵢⱼxⱼ = bᵢ, i = 1, …, n. Jika setiap aᵢᵢ ≠ 0, xₙ, xₙ₋₁, …, x₁ dihitung dengan xᵢ = (bᵢ − ∑ⱼ&gt;ᵢ aᵢⱼxⱼ)/aᵢᵢ.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung xₙ = bₙ/aₙₙ. Untuk i = n − 1, …, 1, kurangi bᵢ dengan ∑ⱼ&gt;ᵢ aᵢⱼxⱼ, lalu bagi dengan aᵢᵢ. Jika koefisien diagonal nol, periksa konsistensi atau variabel bebas; jangan membaginya.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Selesaikan x + 2y − z = 4, y + 3z = 10, 2z = 6. Dari bawah, z = 3; y + 9 = 10 memberi y = 1; x + 2 − 3 = 4 memberi x = 5. Jawaban akhir: (x, y, z) = (5, 1, 3). Pemeriksaan ruas kiri: 4, 10, 6.<br><strong>Latihan:</strong> Selesaikan 2x − y + z = 1, 3y + 2z = 11, 4z = 8. Tuliskan nilai dalam urutan z, y, x sebelum tupel solusi.</p>
<h4>Batas Cakupan</h4><p>Rumus pembagian langsung berlaku untuk pivot tak nol. Jika ada variabel bebas, nyatakan variabel pivot sebagai fungsi parameter; jangan menetapkan nilainya tanpa syarat tambahan.</p>
<h4>Keterkaitan</h4><p>Substitusi balik mengikuti eliminasi maju pada Bab 5C. Periksa kandidat pada sistem asal seperti dibahas pada Bab 5E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details><summary><h3>E. Memeriksa solusi pada sistem asal</h3></summary>
<p><strong>Catatan:</strong> Uji kandidat pada sistem asal, bukan hanya matriks antara, untuk menemukan kesalahan hitung, tanda, atau penyalinan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kandidat pada setiap persamaan, menghitung residu, dan membedakan verifikasi solusi dari pembuktian kelengkapan.</p>
<h4>Poin bahasan</h4><p>Residu ialah ruas kiri dikurangi ruas kanan. Semua residu nol berarti kandidat memenuhi sistem; satu residu tak nol menolaknya. Pemeriksaan mendeteksi kesalahan, tetapi tidak membuktikan semua solusi telah ditemukan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A𝑥 = b dan kandidat 𝑥̂, residu r = A𝑥̂ − b. Komponen rᵢ ialah ruas kiri persamaan ke-i dikurangi ruas kanan. Kandidat solusi tepat jika dan hanya jika r = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan kandidat ke tiap persamaan asal. Hitung rᵢ = ruas kiri − ruas kanan, lalu susun r = (r₁, …, rₘ). Jika semua rᵢ = 0, kandidat solusi; jika ada rᵢ ≠ 0, bukan solusi. Gunakan eliminasi untuk menentukan solusi lain.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Uji (x, y) = (3, 2) pada 2x + y = 8 dan x − y = 1. Residu: 2(3) + 2 − 8 = 0 dan 3 − 2 − 1 = 0; jadi r = (0, 0), dan kandidat solusi. Ini tidak membuktikan solusi tunggal.<br><strong>Latihan:</strong> Hitung residu (u, v) = (2, −1) pada 3u + 2v = 4 dan u − 4v = 6. Apakah kandidat solusi?</p>
<h4>Batas Cakupan</h4><p>Residu nol membuktikan kandidat memenuhi sistem, bukan bahwa solusi tunggal atau seluruh solusi ditemukan. Kelengkapan ditentukan dari eliminasi, variabel pivot, dan variabel bebas.</p>
<h4>Keterkaitan</h4><p>Uji substitusi menerapkan pemeriksaan tupel solusi pada Bab 1C dan digunakan kembali pada Bab 19A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>
<details><summary><h3>F. Membandingkan urutan eliminasi</h3></summary>
<p><strong>Catatan:</strong> Urutan eliminasi dapat memberi matriks antara berbeda; operasi yang sah tetap mempertahankan himpunan solusi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan urutan eliminasi, menjelaskan perbedaan hasil antara, dan memastikan jalur memberi solusi sama.</p>
<h4>Poin bahasan</h4><p>Pilihan pivot dan pertukaran baris dapat mengubah koefisien antara serta pecahan. Operasi baris elementer mempertahankan solusi. REF tidak harus tunggal, sedangkan RREF suatu matriks tunggal. Pengaruh pivot pada galat pembulatan ialah persoalan numerik.</p>
<h4>Definisi &amp; notasi</h4><p>Dua matriks diperbesar ekuivalen baris jika terkait oleh operasi baris elementer; himpunan solusinya sama. REF dapat berbeda menurut urutan operasi, sedangkan RREF suatu matriks bersifat tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari matriks diperbesar sama. Pilih dua urutan eliminasi yang sah, catat operasi dan pastikan pivot tak nol. Selesaikan hasilnya lalu bandingkan himpunan solusi. Jika bentuk antara berbeda, gunakan ekuivalensi baris dan substitusi balik untuk memeriksa hasil.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Selesaikan 3x + y = 7 dan x + 2y = 4. Dengan baris pertama sebagai pivot, [[3, 1 | 7], [1, 2 | 4]] melalui R₂ ← R₂ − (1/3)R₁ menjadi [[3, 1 | 7], [0, 5/3 | 5/3]], sehingga y = 1, x = 2. Dengan baris kedua sebagai pivot, tukar baris lalu R₂ ← R₂ − 3R₁: [[1, 2 | 4], [0, −5 | −5]], sehingga y = 1, x = 2. Jawaban akhir kedua jalur: (x, y) = (2, 1). Pemeriksaan: 3(2) + 1 = 7 dan 2 + 2(1) = 4.<br><strong>Latihan:</strong> Untuk 2p + q = 8 dan p − 3q = −7, selesaikan dengan dua pilihan baris pivot pertama. Catat matriks antara dan bandingkan solusi.</p>
<h4>Batas Cakupan</h4><p>Perbandingan memakai aljabar eksak. Faktorisasi LU dan pengaruh pivot pada stabilitas, pembulatan, serta galat komputasi tidak dibahas terperinci.</p>
<h4>Keterkaitan</h4><p>Perbedaan REF dikontraskan dengan keunikan RREF pada Bab 6E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details></details>
<details>
<summary><h2>Bab 6: Gauss–Jordan dan eselon tereduksi</h2></summary>
<p><strong>Catatan:</strong> Gauss–Jordan menghasilkan bentuk eselon baris tereduksi (RREF) untuk membaca relasi variabel. Banyaknya solusi ditentukan sistem, bukan jalur reduksi.</p>

<details>
<summary><h3>A. Menormalkan pivot menjadi satu</h3></summary>
<p><strong>Catatan:</strong> Normalisasi membuat pivot satu; REF tidak mensyaratkannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membagi seluruh baris, termasuk ruas kanan, dengan pivot tak nol tanpa mengubah solusi.</p>
<h4>Poin bahasan</h4><p>Skala Rᵢ ← cRᵢ sah jika c ≠ 0. Untuk pivot p ≠ 0, gunakan Rᵢ ← Rᵢ/p pada semua entri. Persamaan tetap ekuivalen karena kedua ruas dibagi faktor sama yang tak nol.</p>
<h4>Definisi &amp; notasi</h4><p>Normalisasi pivot p di baris i: Rᵢ ← Rᵢ/p. Pada matriks diperbesar [A | b], operasi mencakup A dan b. Pivot ialah entri pemimpin tak nol pada baris tak nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi semua entri baris dengan p; pivot menjadi 1 dan ruas kanan ikut dibagi: (a₁,…,p,…,aₙ | d) → (a₁/p,…,1,…,aₙ/p | d/p).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: (0, −3 | −6), pivot −3. Bagi baris dengan −3: (0, 1 | 2), jadi y = 2. Pemeriksaan: mengalikan hasil dengan −3 mengembalikan baris awal. Latihan: Normalisasikan (4, 0, −8 | 12) dengan pivot pertama; tulis baris hasil dan persamaannya.</p>
<h4>Batas Cakupan</h4><p>Pivot satu wajib di RREF, bukan REF. Normalisasi saja belum cukup: entri lain pada kolom pivot harus dihilangkan dan urutan baris diperiksa.</p>
<h4>Keterkaitan</h4><p>Normalisasi menyiapkan eliminasi ke atas pada Bab 6B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.3.</p>
</details>

<details>
<summary><h3>B. Menghilangkan entri di atas pivot</h3></summary>
<p><strong>Catatan:</strong> Kolom pivot dibersihkan; kolom tanpa pivot boleh berisi entri tak nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melanjutkan REF ke RREF agar persamaan terbaca tanpa substitusi balik terpisah.</p>
<h4>Poin bahasan</h4><p>Di RREF, pivot satu-satunya entri tak nol pada kolomnya. Kerjakan dari pivot terbawah ke atas dan sertakan kolom konstanta. Kolom tanpa pivot mungkin menunjukkan variabel bebas.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk pivot satu di (k, j), hilangkan aᵢⱼ di atasnya dengan Rᵢ ← Rᵢ − aᵢⱼRₖ. Kolom pivot memuat pivot.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari REF, normalkan pivot bila perlu, lalu dari bawah ke atas lakukan Rᵢ ← Rᵢ − aᵢⱼRₖ untuk setiap entri tak nol di atas pivot. Periksa kolom pivot dan baris nol.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: [[1, 2, 5], [0, 1, 3]], kolom terakhir ruas kanan. Hilangkan 2 di atas pivot kedua: R₁ ← R₁ − 2R₂ memberi (1, 0 | −1). Hasil [[1, 0, −1], [0, 1, 3]] memberi x = −1, y = 3. Cek: −1 + 2(3) = 5 dan 3 = 3. Latihan: Terapkan eliminasi ke atas pada [[1, −3, 4], [0, 1, −2]]; tentukan kedua variabel.</p>
<h4>Batas Cakupan</h4><p>Kolom tanpa pivot tak harus nol; variabelnya dapat bebas, sehingga RREF tidak selalu memberi nilai tunggal.</p>
<h4>Keterkaitan</h4><p>Kolom pivot bersih memudahkan pembacaan variabel pivot; variabel bebas dibahas pada Bab 7A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.3, §1.5.</p>
</details>

<details>
<summary><h3>C. Menguji seluruh syarat RREF</h3></summary>
<p><strong>Catatan:</strong> Pivot satu atau bentuk diagonal saja tidak membuktikan RREF; periksa semua syarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji baris nol, urutan dan nilai pivot, serta entri lain pada kolom pivot.</p>
<h4>Poin bahasan</h4><p>Baris nol di bawah baris tak nol; posisi pivot bergerak ke kanan; tiap pivot satu dan satu-satunya entri tak nol di kolomnya. Entri pada kolom tanpa pivot boleh tak nol.</p>
<h4>Definisi &amp; notasi</h4><p>RREF memenuhi syarat REF, ditambah pivot satu dan satu-satunya entri tak nol di kolomnya. Pada matriks diperbesar, periksa kolom konstanta juga.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa baris nol, urutan pivot, nilai pivot, lalu semua entri lain di kolom pivot. Jika syarat gagal, reduksi belum selesai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: [[1, 2, 0, 4], [0, 1, 3, 2]], kolom terakhir ruas kanan. Pivot satu dan urut, tetapi 2 di atas pivot kedua tidak nol. R₁ ← R₁ − 2R₂ memberi [[1, 0, −6, 0], [0, 1, 3, 2]], RREF karena kolom ketiga tanpa pivot boleh berisi −6 dan 3. Latihan: Apakah [[1, 0, 2, 3], [0, 1, −1, 0], [0, 0, 0, 0]] RREF? Jelaskan menurut semua syarat.</p>
<h4>Batas Cakupan</h4><p>Audit RREF tidak menentukan konsistensi atau banyaknya solusi. Jangan menyimpulkan RREF hanya dari pivot satu atau tampilan mirip diagonal.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan lengkap mendahului pembacaan variabel pada Bab 6D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.3.</p>
</details>

<details>
<summary><h3>D. Membaca variabel dari baris tereduksi</h3></summary>
<p><strong>Catatan:</strong> Gunakan urutan variabel semula; kolom konstanta bukan kolom variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan baris RREF dan mengenali variabel pivot serta bebas.</p>
<h4>Poin bahasan</h4><p>Urutan kolom koefisien mengikuti urutan variabel. Baris (r₁,…,rₙ | d) menyatakan r₁x₁ + ⋯ + rₙxₙ = d. Kolom pivot menentukan variabel pivot; kolom tanpa pivot menentukan variabel bebas. Baris nol menyatakan 0 = 0; (0,…,0 | d), d ≠ 0, kontradiksi.</p>
<h4>Definisi &amp; notasi</h4><p>Pada [A | b], kolom j di A berpadanan dengan xⱼ dan b memuat ruas kanan. Variabel pivot memiliki kolom pivot; variabel bebas tidak.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan urutan variabel, ubah baris menjadi persamaan, cari pivot pada kolom koefisien, tandai variabel bebas, lalu periksa kontradiksi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Urutan x, y, z; [[1, 0, 2, −1], [0, 1, −3, 4]], kolom terakhir ruas kanan. Persamaannya x + 2z = −1 dan y − 3z = 4. Pivot pada x, y; z bebas. Latihan: Untuk urutan u, v, w, terjemahkan [[1, −2, 0, 5], [0, 0, 1, −3]]; tentukan variabel pivot dan bebas.</p>
<h4>Batas Cakupan</h4><p>Menandai variabel bebas belum menuliskan solusi parametrik lengkap, yang dibahas pada Bab 7. Kontradiksi membedakan sistem konsisten dan tidak konsisten.</p>
<h4>Keterkaitan</h4><p>Relasi RREF menjadi dasar parameterisasi variabel bebas pada Bab 7B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

<details>
<summary><h3>E. Keunikan RREF dan pemeriksaan dua jalur</h3></summary>
<p><strong>Catatan:</strong> Matriks ekuivalen baris memiliki RREF sama; ini tidak berarti sistem hanya punya satu solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa reduksi dari jalur berbeda dan membedakan keunikan RREF dari keunikan solusi.</p>
<h4>Poin bahasan</h4><p>Operasi baris elementer reversibel mempertahankan ekuivalensi baris dan himpunan solusi matriks diperbesar. REF dapat berbeda ant jalur, tetapi RREF unik. Variabel bebas memungkinkan banyak solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks ekuivalen baris jika saling diperoleh melalui operasi baris elementer. Jika R dan S adalah RREF yang ekuivalen baris dengan A, maka R = S.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksikan matriks yang sama melalui urutan berbeda hingga RREF; bandingkan semua entri, termasuk ruas kanan. Hasil harus sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: [[2, 1, 5], [1, −1, 1]], kolom terakhir ruas kanan. Jalur 1: R₁ ← R₁/2; R₂ ← R₂ − R₁ memberi (0, −3/2 | −3/2); R₂ ← −2R₂/3, lalu R₁ ← R₁ − R₂/2. Hasil [[1, 0, 2], [0, 1, 1]]. Jalur 2: tukar baris; R₂ ← R₂ − 2R₁ memberi (0, 3 | 3); bagi R₂ dengan 3, lalu R₁ ← R₁ + R₂. Hasil sama: x = 2, y = 1. Cek: 2(2) + 1 = 5 dan 2 − 1 = 1. Latihan: Reduksikan [[3, 2, 8], [1, −2, −2]] dengan dua urutan operasi; bandingkan RREF.</p>
<h4>Batas Cakupan</h4><p>Keunikan berlaku bagi matriks ekuivalen baris, bukan semata-mata sistem dengan solusi sama. Operasi reversibel mempertahankan ruang baris dan himpunan solusi, termasuk himpunan kosong. Keunikan RREF tak menjamin konsistensi atau solusi tunggal.</p>
<h4>Keterkaitan</h4><p>Ekuivalensi baris dibahas pada Bab 3E; banyaknya solusi ditentukan terpisah. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Variabel bebas dan bentuk parametrik</h2></summary>
<p><strong>Catatan:</strong> Parameterisasi lengkap mempertahankan koordinat dan derajat kebebasan sistem.</p>
<details>
<summary><h3>A. Menentukan variabel pivot dan bebas</h3></summary>
<p><strong>Catatan:</strong> Periksa konsistensi dahulu; variabel bebas berada pada kolom tanpa pivot matriks koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan variabel pivot dan bebas dari RREF matriks diperbesar.</p>
<h4>Poin bahasan</h4><p>Pivot kolom koefisien menentukan variabel pivot; kolom koefisien tanpa pivot menentukan variabel bebas. Kolom ruas kanan bukan variabel. Baris [0,…,0 | c], c ≠ 0, menandakan ketidakkonsistenan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Ax = b, A berukuran m × n. xⱼ pivot jika kolom ke-j A memuat pivot di RREF [A | b]; selainnya bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi [A | b], uji baris [0,…,0 | c], c ≠ 0. Jika konsisten, klasifikasikan hanya n kolom A.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x + 2y + z = 5, 2x + 4y + 3z = 8 memberi [A | b] = [[1,2,1 | 5],[2,4,3 | 8]]. R₂ ← R₂ − 2R₁: [[1,2,1 | 5],[0,0,1 | −2]]. R₁ ← R₁ − R₂: [[1,2,0 | 7],[0,0,1 | −2]]. Pivot kolom 1 dan 3; x,z pivot, y bebas. Sistem konsisten: x + 2y = 7, z = −2.</p><p>Latihan: Tentukan konsistensi, variabel pivot/bebas, dan bentuk eselon untuk 3u + v − 2w = 1, 6u + 2v − 3w = 0.</p>
<h4>Batas Cakupan</h4><p>Kolom tanpa pivot tidak menjamin konsistensi; sistem tak konsisten tak memiliki solusi untuk diparameterkan.</p>
<h4>Keterkaitan</h4><p>Memakai eliminasi dan pivot, menyiapkan nullitas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details>
<summary><h3>B. Satu parameter dan tiga koordinat</h3></summary>
<p><strong>Catatan:</strong> Variabel bebas tetap dicantumkan dalam tupel; parameter bukan variabel tambahan sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menulis semua koordinat solusi tiga variabel dengan satu parameter real.</p>
<h4>Poin bahasan</h4><p>Jika z bebas, tetapkan z = t, t ∈ ℝ; cari variabel pivot, susun tupel menurut urutan semula, lalu verifikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk lengkap: (x,y,z) = (f(t),g(t),t), t ∈ ℝ, kecuali domain dibatasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan konsistensi, parameterkan variabel bebas, cari pivot, tulis semua koordinat dan uji substitusi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x − y = 2, y + 2z = 5. Kolom x,y pivot; tetapkan z = t. Maka y = 5 − 2t, x = 2 + y = 7 − 2t. Jadi (x,y,z) = (7 − 2t, 5 − 2t, t), t ∈ ℝ. Cek: selisih koordinat pertama-kedua = 2; (5 − 2t) + 2t = 5.</p><p>Latihan: Parameterkan p + 3q − r = 4, 2q + r = 1; tulis ketiga koordinat dan verifikasi.</p>
<h4>Batas Cakupan</h4><p>t = 0 hanya memberi satu solusi; domain mengikuti domain variabel dan pembatasan soal.</p>
<h4>Keterkaitan</h4><p>Memakai klasifikasi Subbab A dan menyiapkan bentuk vektor Subbab D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details>
<summary><h3>C. Dua parameter yang independen</h3></summary>
<p><strong>Catatan:</strong> Variabel bebas dapat berubah independen; menyamakan parameter menghilangkan solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menuliskan semua koordinat sebagai fungsi dua parameter independen.</p>
<h4>Poin bahasan</h4><p>Dua kolom tanpa pivot pada sistem konsisten memberi dua variabel bebas. Tetapkan nilainya s,t ∈ ℝ²; pivot menjadi fungsi keduanya. Jumlah parameter sama dengan variabel bebas.</p>
<h4>Definisi &amp; notasi</h4><p>Jika y,z bebas, gunakan y = s, z = t, dengan s,t dipilih independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi, uji konsistensi, parameterkan variabel bebas, cari pivot, tulis tupel lengkap dan verifikasi; jangan mensyaratkan s = t.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x + 2y − z = 4 hanya memiliki pivot x. Ambil y = s, z = t; x = 4 − 2s + t. Maka (x,y,z) = (4 − 2s + t,s,t), s,t ∈ ℝ. Substitusi memberi 4. Solusi (5,0,1) termasuk keluarga, tetapi hilang jika s = t.</p><p>Latihan: Parameterkan 2a − b + 3c = 7 dengan dua parameter independen; tulis tupel dan satu solusi yang hilang jika parameter disamakan.</p>
<h4>Batas Cakupan</h4><p>Jumlah parameter ditentukan variabel bebas, bukan persamaan; jangan hubungkan parameter tanpa kendala.</p>
<h4>Keterkaitan</h4><p>Memperluas klasifikasi Subbab A dan menyiapkan bentuk vektor parametrik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details>
<summary><h3>D. Bentuk vektor parametrik</h3></summary>
<p><strong>Catatan:</strong> Pisahkan bagian tetap dan koefisien parameter untuk membaca titik pangkal serta arah solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah parameterisasi koordinat menjadi vektor pangkal dan vektor arah.</p>
<h4>Poin bahasan</h4><p>x = xₚ + t₁v₁ + ⋯ + tₖvₖ; Axₚ = b dan Avⱼ = 0. Pangkal memenuhi sistem nonhomogen; arah memenuhi sistem homogen.</p>
<h4>Definisi &amp; notasi</h4><p>xₚ solusi partikular, vⱼ vektor arah; tⱼ berada pada domain yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kumpulkan konstanta sebagai xₚ dan koefisien parameter sebagai vⱼ. Periksa Axₚ = b dan Avⱼ = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: r + s = 4, s − 2q = 1. Ambil q = t; s = 1 + 2t, r = 3 − 2t. Jadi (r,s,q) = (3,1,0) + t(−2,2,1). Pangkal memberi 3 + 1 = 4 dan 1 − 2(0) = 1; arah memberi −2 + 2 = 0 dan 2 − 2(1) = 0.</p><p>Latihan: Ubah (m,n,p) = (2 + 3u − v, −1 + 2u + 4v, 5 − u + 2v) ke bentuk vektor; identifikasi pangkal, arah, dan independensi arah.</p>
<h4>Batas Cakupan</h4><p>Arah harus memenuhi Av = 0; pangkal harus memenuhi Axₚ = b.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan sistem homogen dan translasi ruang null. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5–§1.6.</p>
</details>
<details>
<summary><h3>E. Memastikan seluruh solusi terwakili</h3></summary>
<p><strong>Catatan:</strong> Kelengkapan perlu dua inklusi; menguji beberapa parameter tidak cukup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan parameterisasi menghasilkan solusi dan mencakup semua solusi.</p>
<h4>Poin bahasan</h4><p>Buktikan tiap pilihan parameter memberi solusi, lalu tunjukkan solusi sembarang diperoleh dari parameterisasi. Kedua arah membuktikan kesamaan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika S himpunan solusi dan P hasil parameterisasi, lengkap berarti P = S, yakni P ⊆ S dan S ⊆ P.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk P ⊆ S, substitusikan parameter sembarang. Untuk S ⊆ P, ambil solusi sembarang, tetapkan parameter dari koordinat bebas, lalu gunakan persamaan bagi pivot.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 2x − y + z = 3, x + y − 2z = 0. Ambil z = t. Persamaan kedua memberi y = 2t − x; substitusi pertama: 2x − (2t − x) + t = 3, jadi 3x = 3 + t dan x = 1 + t/3. Maka y = −1 + 5t/3. Solusi: (x,y,z) = (1 + t/3, −1 + 5t/3, t), t ∈ ℝ. Cek: persamaan pertama memberi 3, kedua 0. Sebaliknya, setiap solusi punya t = z; persamaan kedua menentukan y = 2t − x, dan pertama memaksa x = 1 + t/3, y = −1 + 5t/3. Jadi lengkap.</p><p>Latihan: Buktikan dengan dua inklusi parameterisasi solusi a + 2b + c = 5, 2a + b − c = 1 dengan c sebagai parameter.</p>
<h4>Batas Cakupan</h4><p>Substitusi hanya membuktikan hasil parameterisasi solusi; kelengkapan perlu argumen bagi solusi sembarang.</p>
<h4>Keterkaitan</h4><p>Dasar deskripsi S = xₚ + N(A), melengkapi Subbab B–D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.5.</p>
</details>
<details>
<summary><h3>F. Parameterisasi berbeda untuk himpunan sama</h3></summary>
<p><strong>Catatan:</strong> Bandingkan himpunan, domain, dan hubungan parameter, bukan namanya saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa apakah dua parameterisasi menghasilkan himpunan sama.</p>
<h4>Poin bahasan</h4><p>Pergeseran atau penskalaan bijektif dapat mempertahankan keluarga. Arah sama saja tak cukup: periksa pangkal dan domain. Transformasi yang tak menjangkau semua parameter hanya memberi sebagian keluarga.</p>
<h4>Definisi &amp; notasi</h4><p>x = f(t), t ∈ T, dan x = g(u), u ∈ U, sama jika {f(t):t ∈ T} = {g(u):u ∈ U}. Bijeksi parameter membuktikannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Samakan koordinat, nyatakan parameter melalui parameter lain, cek semua koordinat, kebalikan hubungan, dan seluruh domain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bandingkan (x,y) = (2 + 3t, −1 − 2t), t ∈ ℝ, dengan (8 + 6u, −5 − 4u), u ∈ ℝ. Koordinat pertama memberi t = 2 + 2u; koordinat kedua menjadi −1 − 2(2 + 2u) = −5 − 4u. Hubungan bijektif, sebab u = (t − 2)/2 untuk setiap t. Jadi keluarga sama; u = 0, t = 2 memberi (8,−5).</p><p>Latihan: Apakah (a,b) = (1 − 4r, 3 + 2r), r ∈ ℝ, dan (−7 + 8s, 7 − 4s), s ∈ ℝ, menghasilkan himpunan sama? Berikan bijeksi jika ya.</p>
<h4>Batas Cakupan</h4><p>t = u², u ∈ ℝ, hanya memberi t ≥ 0, bukan seluruh ℝ. Kesamaan sebagian parameter tak membuktikan kesamaan himpunan.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan keluarga solusi dan perubahan parameter. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5–§1.6.</p>
</details>
</details>
<details><summary><h2>Bab 8: Sistem homogen dan ruang nol</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi Ax = 0. Eliminasi baris mengenali variabel pivot dan bebas agar semua solusi dapat ditulis sebagai kombinasi linear vektor ruang nol A.</p>
<details><summary><h3>A. Mengapa solusi nol selalu ada</h3></summary>
<p><strong>Catatan:</strong> Vektor nol menjamin konsistensi, bukan keunikan solusi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan sistem homogen konsisten dan membedakan solusi trivial dari solusi tunggal.</p>
<h4>Poin bahasan</h4><p>Untuk ruas kanan nol di ℝᵐ, A0ₙ = 0ₘ; solusi trivial selalu ada, sedangkan solusi nontrivial mungkin ada atau tidak. Masukan berukuran n (jumlah kolom), keluaran m (jumlah baris).</p>
<h4>Definisi &amp; notasi</h4><p>Sistem homogen Ax = 0 memiliki A ∈ ℝᵐˣⁿ, x ∈ ℝⁿ, 0 ∈ ℝᵐ. Vektor 0ₙ adalah solusi trivial karena A0ₙ = 0ₘ. Konsisten berarti memiliki setidaknya satu solusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih x = 0ₙ; A0ₙ = 0ₘ, sehingga semua persamaan terpenuhi. Untuk menguji keunikan, eliminasi baris dan periksa variabel bebas.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Pada 2x − y + z = 0 dan x + 3y − 2z = 0, substitusi (0, 0, 0) memberi 0 dan 0. Jadi sistem konsisten dan (0, 0, 0) solusi trivial. Matriksnya [[2, −1, 1], [1, 3, −2]][[0], [0], [0]] = [[0], [0]].</p><p><strong>Latihan:</strong> Substitusikan vektor nol ke 3u + v − 2w = 0 dan u − 4v + 5w = 0. Nyatakan ukuran masukan dan keluaran.</p>
<h4>Batas Cakupan</h4><p>Ini menjamin solusi trivial, bukan keunikan atau solusi nontrivial. Untuk A ∈ ℝᵐˣⁿ, masukan nol di ℝⁿ dan ruas kanan nol di ℝᵐ; ukurannya berbeda jika m ≠ n.</p>
<h4>Keterkaitan</h4><p>Solusi trivial mendasari Bab 8B; eliminasi untuk menguji keunikan dibahas dalam sistem linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>
<details><summary><h3>B. Solusi nontrivial dan kolom bebas</h3></summary>
<p><strong>Catatan:</strong> Variabel bebas memungkinkan solusi nontrivial. Penentunya jumlah kolom pivot dibanding jumlah kolom, bukan sekadar banyak persamaan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan dari eselon baris apakah ada solusi nontrivial dan menghubungkan variabel bebas dengan parameter.</p>
<h4>Poin bahasan</h4><p>Solusi nontrivial memenuhi x ≠ 0. Kolom pivot menentukan variabel pivot; kolom tanpa pivot menentukan variabel bebas. Ada solusi nontrivial tepat bila ada variabel bebas, setara dengan r = rank(A) &lt; n. Banyak persamaan tidak menentukan rank karena dapat bergantung.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A ∈ ℝᵐˣⁿ, solusi memenuhi Ax = 0. Rank r ialah jumlah pivot; variabel bebas berjumlah n − r. Solusi nontrivial ada jika dan hanya jika n − r &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi A atau [A | 0] ke eselon, hitung pivot dan kolom tanpa pivot. Jika ada kolom bebas, pilih nilai bebas yang tidak semuanya nol, lalu hitung variabel pivot.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk x + 2y − z = 0 dan 2x + 4y − 2z = 0, matriks diperbesar [[1, 2, −1 | 0], [2, 4, −2 | 0]]. R₂ ← R₂ − 2R₁ memberi [[1, 2, −1 | 0], [0, 0, 0 | 0]]. Hanya kolom pertama pivot; y,z bebas. Ambil y = 0, z = 1, maka x = 1. Solusi nontrivial (1, 0, 1); kedua ruas kiri bernilai nol.</p><p><strong>Latihan:</strong> Eliminasi a − b + 2c = 0, 2a − 2b + 4c = 0, 3a − 3b + 6c = 0. Tentukan apakah ada solusi nontrivial dan berikan jika ada.</p>
<h4>Batas Cakupan</h4><p>Kriteria r &lt; n berlaku untuk Ax = 0 dengan n variabel. Jangan simpulkan dari banyak persamaan dan variabel tanpa menghitung rank. Matriks real.</p>
<h4>Keterkaitan</h4><p>Setiap variabel bebas memberi arah solusi khusus (Bab 8C); pivot, kolom bebas, dan konsistensi terkait eliminasi sistem linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p>
</details>
<details><summary><h3>C. Membangun solusi khusus homogen</h3></summary>
<p><strong>Catatan:</strong> Mengaktifkan satu variabel bebas tiap kali menunjukkan pengaruh parameter; koordinat pivot dihitung dari persamaan hasil eliminasi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun satu vektor solusi khusus per variabel bebas dan menyatakan semua solusi sebagai kombinasi linearnya.</p>
<h4>Poin bahasan</h4><p>Jadikan variabel bebas parameter. Aktifkan satu parameter bernilai 1 dan lainnya 0, lalu hitung variabel pivot. Semua solusi ialah kombinasi vektor khusus dengan koefisien parameter.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk variabel bebas xⱼ₁, …, xⱼₖ dengan parameter t₁, …, tₖ, vᵢ diperoleh dengan tᵢ = 1 dan tₗ = 0 (l ≠ i), lalu menghitung pivot. Solusi x = t₁v₁ + ··· + tₖvₖ.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi A, identifikasi pivot dan variabel bebas, lalu tulis pivot sebagai fungsi parameter. Aktifkan parameter bergantian untuk vᵢ dan verifikasi Avᵢ = 0. Maka x = ∑ᵢ₌₁ᵏ tᵢvᵢ.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Selesaikan x₁ + x₃ + 2x₄ = 0, x₂ − x₃ + x₄ = 0. Kolom 1, 2 pivot; tetapkan x₃ = s, x₄ = t. Maka x₁ = −s − 2t, x₂ = s − t, sehingga x = s(−1, 1, 1, 0) + t(−2, −1, 0, 1). Substitusi tiap vektor khusus memberi nol pada kedua persamaan.</p><p><strong>Latihan:</strong> Untuk p + 2r − s = 0 dan q − r + 3s = 0, tulis solusi umum dan satu vektor khusus per parameter.</p>
<h4>Batas Cakupan</h4><p>Koordinat pivot harus mengikuti persamaan pivot, bukan dipilih sembarang. Prosedur membangun pembangkit ruang solusi; independensi dibuktikan pada Bab 8E.</p>
<h4>Keterkaitan</h4><p>Kombinasi linear mendasari Bab 8D dan independensi Bab 8E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5.</p>
</details>
<details><summary><h3>D. Kombinasi linear solusi homogen</h3></summary>
<p><strong>Catatan:</strong> Linearitas perkalian matriks memastikan kombinasi linear solusi homogen tetap solusi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan kombinasi linear berhingga solusi homogen tetap solusi sistem yang sama.</p>
<h4>Poin bahasan</h4><p>Jika Au = Av = 0, maka A(su + tv) = 0 untuk skalar s,t. Himpunan N(A) tertutup terhadap penjumlahan dan perkalian skalar; kombinasi vektor khusus Bab 8C tetap di N(A).</p>
<h4>Definisi &amp; notasi</h4><p>Ruang nol/kernel A ialah N(A) = {x ∈ ℝⁿ: Ax = 0}. Kombinasi linear u₁, …, uₖ ialah c₁u₁ + ··· + cₖuₖ, cᵢ ∈ ℝ. Tertutup berarti hasilnya tetap di N(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika Auᵢ = 0, maka A(∑ᵢ₌₁ᵏ cᵢuᵢ) = ∑ᵢ₌₁ᵏ cᵢAuᵢ = 0. Jadi kombinasi tersebut anggota N(A).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk x + 2y − z = 0 dan 2x − y + z = 0, penjumlahan memberi y = −3x; persamaan pertama memberi z = −5x. Solusi t(1, −3, −5). Ambil u = (1, −3, −5), v = (−2, 6, 10) = −2u. Maka 3u + v = (1, −3, −5); persamaan memberi 1 − 6 + 5 = 0 dan 2 + 3 − 5 = 0.</p><p><strong>Latihan:</strong> Verifikasi (1, −5, −3) dan (−2, 10, 6) sebagai solusi 2a + b − c = 0, a − b + 2c = 0. Periksa apakah 2(1, −5, −3) − 3(−2, 10, 6) juga solusi.</p>
<h4>Batas Cakupan</h4><p>Bukti memakai linearitas dan berlaku bagi kombinasi berhingga. Sifat tertutup dibuktikan untuk Ax = 0; aksioma ruang vektor abstrak di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Sifat tertutup memastikan pilihan parameter Bab 8C sah. Untuk sistem nonhomogen, solusi tertentu dan ruang nol dibahas Bab 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1–§3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>
<details><summary><h3>E. Independensi solusi khusus</h3></summary>
<p><strong>Catatan:</strong> Pada vektor khusus yang mengaktifkan satu variabel bebas tiap kali, koordinat bebas menunjukkan koefisien kombinasi. Ini membuktikan independensi tanpa determinan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan independensi vektor khusus dengan memeriksa koordinat bebas dalam kombinasi yang sama dengan nol.</p>
<h4>Poin bahasan</h4><p>Independen berarti kombinasi yang menghasilkan nol hanya memiliki semua koefisien nol. Tiap vektor khusus bernilai 1 pada koordinat bebas aktif dan 0 pada koordinat bebas lainnya; koordinat itu memaksa koefisiennya nol.</p>
<h4>Definisi &amp; notasi</h4><p>v₁, …, vₖ independen linear jika c₁v₁ + ··· + cₖvₖ = 0 hanya saat c₁ = ··· = cₖ = 0. Untuk vektor Bab 8C, koordinat bebas ke-j bernilai 1 pada vⱼ dan 0 pada vektor lainnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Andaikan c₁v₁ + ··· + cₖvₖ = 0. Koordinat bebas aktif pada vⱼ memberi cⱼ = 0. Ulangi untuk setiap j; semua koefisien nol, jadi vektor independen.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk x₁ + 2x₃ − x₄ = 0 dan x₂ − x₃ + 3x₄ = 0, variabel bebas x₃,x₄. Mengambil (x₃,x₄) = (1,0) memberi v₁ = (−2,1,1,0); (0,1) memberi v₂ = (1,−3,0,1). Jika c₁v₁ + c₂v₂ = 0, koordinat ketiga memberi c₁ = 0 dan keempat c₂ = 0. Verifikasi: v₁ memberi −2 + 2 = 0, 1 − 1 = 0; v₂ memberi 1 − 1 = 0, −3 + 3 = 0.</p><p><strong>Latihan:</strong> Untuk r + 2s − t + u = 0 dan s + 3t − 2u = 0, bangun vektor khusus dengan mengaktifkan t,u bergantian dan buktikan independensinya lewat koordinat bebas.</p>
<h4>Batas Cakupan</h4><p>Argumen berlaku langsung bagi vektor khusus dengan satu parameter aktif tiap kali. Ini membuktikan independensi vektor hasil eliminasi; teori umum basis dan dimensi di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Jumlah variabel bebas menentukan banyak vektor khusus independen Bab 8C. Hubungan rank dan dimensi ruang nol dikembangkan pada Bab 9F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.7, §2.8–§2.9.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Solusi partikular dan himpunan afin</h2></summary>

<p><strong>Catatan:</strong> Jika Ax = b konsisten, satu solusi partikular xₚ menghasilkan semua solusi dengan translasi N(A). Himpunannya umumnya afin, bukan subruang.</p>

<details>
<summary><h3>A. Memilih satu solusi partikular</h3></summary>
<p><strong>Catatan:</strong> Menetapkan variabel bebas nol praktis, tetapi bukan syarat solusi tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencari xₚ, mengenali variabel pivot dan bebas, serta memeriksa hasil.</p>
<h4>Poin bahasan</h4>
<p>Solusi partikular memenuhi Axₚ = b. Reduksi [A | b] menemukan pivot dan variabel bebas. Tetapkan nilai variabel bebas, lalu hitung variabel pivot. Sistem konsisten dapat memiliki satu atau tak terhingga banyak solusi; xₚ bukan seluruh keluarga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ ℝᵐˣⁿ dan b ∈ ℝᵐ, xₚ ∈ ℝⁿ adalah solusi partikular jika Axₚ = b. Kolom pivot menentukan variabel pivot; sisanya bebas. Sistem tidak konsisten tidak memiliki xₚ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi [A | b]. Baris [0, …, 0 | c], c ≠ 0, menandakan ketidakkonsistenan. Jika konsisten, tetapkan variabel bebas, hitung pivot, susun xₚ, lalu verifikasi Axₚ = b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: x + 2z = 5 dan y − z = 1. Ambil z = 0; x = 5, y = 1, jadi xₚ = (5, 1, 0)ᵀ. Cek: 5 + 2(0) = 5 dan 1 − 0 = 1.<br />Latihan: Cari xₚ dengan variabel bebas nol untuk 2u − v + w = 4 dan v + 3w = 2.</p>
<h4>Batas Cakupan</h4>
<p>Hasilnya satu solusi, bukan seluruh keluarga. Sistem tak konsisten tidak memiliki solusi partikular.</p>
<h4>Keterkaitan</h4>
<p>Variabel bebas bertumpu pada eliminasi baris dan mendasari rumus 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3, §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

<details>
<summary><h3>B. Selisih dua solusi berada di ruang nol</h3></summary>
<p><strong>Catatan:</strong> Mengurangkan persamaan dengan ruas kanan sama menghasilkan vektor ruang nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan selisih dua solusi sistem nonhomogen yang sama memenuhi sistem homogen terkait.</p>
<h4>Poin bahasan</h4>
<p>Jika Au = Av = b, maka A(u − v) = 0, sehingga u − v ∈ N(A), termasuk saat u = v. Sebaliknya, jika u solusi dan w ∈ N(A), u + w juga solusi. Jumlah dua solusi umumnya memberi 2b, bukan b.</p>
<h4>Definisi &amp; notasi</h4>
<p>N(A) = {w ∈ ℝⁿ : Aw = 0}. Untuk u, v yang memenuhi Ax = b, u − v ∈ N(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kurangkan Au = b dan Av = b: A(u − v) = b − b = 0. Pada contoh, cek Au, Av, lalu A(u − v).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[1, 1, 1], [1, −1, 0]], b = (6, 2)ᵀ, u = (4, 2, 0)ᵀ, v = (3, 1, 2)ᵀ. Au = Av = (6, 2)ᵀ. Selisih (1, 1, −2)ᵀ memenuhi A(u − v) = (1 + 1 − 2, 1 − 1)ᵀ = (0, 0)ᵀ; jadi di N(A).<br />Latihan: Untuk p + q + r = 7 dan p − q = 1, cek s = (4, 3, 0)ᵀ dan t = (5, 4, −2)ᵀ; hitung selisih dan verifikasi di N(A).</p>
<h4>Batas Cakupan</h4>
<p>Kedua vektor harus solusi sistem yang sama, dengan A dan b sama. Selisih solusi dengan ruas kanan berbeda belum tentu di N(A).</p>
<h4>Keterkaitan</h4>
<p>Sifat ini mendasari rumus seluruh solusi di 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5.</p>
</details>

<details>
<summary><h3>C. Menurunkan rumus seluruh solusi</h3></summary>
<p><strong>Catatan:</strong> Tambahkan semua arah homogen ke satu solusi partikular. Pembuktian menunjukkan rumus menghasilkan dan mencakup semua solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa jika Ax = b konsisten dan xₚ solusinya, himpunan solusi ialah xₚ + N(A).</p>
<h4>Poin bahasan</h4>
<p>Untuk v ∈ N(A), A(xₚ + v) = b. Sebaliknya, setiap solusi x memberi v = x − xₚ ∈ N(A); jadi kedua himpunan sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>xₚ + N(A) = {xₚ + v : v ∈ N(A)}. Jika Axₚ = b, {x ∈ ℝⁿ : Ax = b} = xₚ + N(A), translasi ruang nol atau himpunan afin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari xₚ dan selesaikan Av = 0. Jika N(A) dibentang v₁, …, vₖ, tulis x = xₚ + t₁v₁ + … + tₖvₖ. Substitusi membuktikan arah pertama; untuk setiap solusi x, v = x − xₚ memenuhi Av = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: x + 2y − z = 4; pilih xₚ = (4, 0, 0)ᵀ. Untuk sistem homogen, y = s, z = t memberi x = −2s + t. Maka N(A) = {s(−2, 1, 0)ᵀ + t(1, 0, 1)ᵀ : s, t ∈ ℝ}, dan semua solusi ialah (4, 0, 0)ᵀ + s(−2, 1, 0)ᵀ + t(1, 0, 1)ᵀ. Cek: (4 − 2s + t) + 2s − t = 4. Sebaliknya, x = 4 − 2y + z, sehingga s = y, t = z mencakup setiap solusi.<br />Latihan: Nyatakan seluruh solusi 2a − b + 3c = 5 sebagai xₚ ditambah kombinasi basis ruang nol.</p>
<h4>Batas Cakupan</h4>
<p>Rumus mensyaratkan sistem konsisten dan xₚ solusinya. Jika tidak konsisten, himpunan solusi kosong.</p>
<h4>Keterkaitan</h4>
<p>Rumus menyatukan solusi partikular, sifat selisih solusi, dan parameterisasi ruang nol. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>D. Mengapa garis tidak melalui nol bukan subruang</h3></summary>
<p><strong>Catatan:</strong> Satu syarat gagal cukup membuktikan bukan subruang. Jika b ≠ 0, Ax = b tidak memuat nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan subruang linear dan himpunan afin dengan menguji vektor nol.</p>
<h4>Poin bahasan</h4>
<p>Subruang memuat nol. Jika b ≠ 0, A0 = 0 ≠ b, sehingga himpunan solusi bukan subruang, meski dapat berupa translasi N(A). Untuk dua solusi x₁, x₂, A(x₁ + x₂) = 2b, umumnya bukan b.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang memuat nol dan tertutup terhadap penjumlahan serta perkalian skalar. Himpunan afin berbentuk xₚ + W, W subruang; untuk Ax = b konsisten, W = N(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk S = {x : Ax = b}, uji 0 ∈ S: benar tepat jika b = 0. Jika b ≠ 0, syarat subruang gagal. Uji tambahan: jumlahkan dua solusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Garis x + 3y = 6 memuat (6, 0) dan (0, 2), bukan (0, 0), sebab 0 ≠ 6. Jumlah kedua titik (6, 2) juga bukan solusi: 6 + 3(2) = 12. Jadi bukan subruang; arah homogennya dibentang (−3, 1).<br />Latihan: Uji apakah 2r − s = 5 membentuk subruang; gunakan uji nol dan dua solusi yang jumlahnya bukan solusi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak semua himpunan afin bukan subruang: jika pangkalnya nol, ia subruang. Untuk b = 0, solusi Ax = 0 ialah N(A).</p>
<h4>Keterkaitan</h4>
<p>Perbandingan memakai sifat ruang nol dan representasi 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1–§3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.5.</p>
</details>

<details>
<summary><h3>E. Mengganti titik pangkal tanpa mengubah keluarga</h3></summary>
<p><strong>Catatan:</strong> Titik pangkal tidak tunggal: setiap solusi sistem yang sama dapat dipakai, dengan arah N(A) tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dua solusi partikular sistem yang sama menghasilkan keluarga solusi identik.</p>
<h4>Poin bahasan</h4>
<p>Jika Axₚ = Axq = b, xq − xₚ ∈ N(A). Pergeseran pangkal terserap ke parameter ruang nol; arah dan dimensi keluarga tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>xₚ + N(A) = xq + N(A). Dengan v₀ = xq − xₚ, v₀ ∈ N(A) dan xq = xₚ + v₀.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Av₀ = Axq − Axₚ = 0. Maka xq + v = xₚ + (v₀ + v), dan sebaliknya xₚ + w = xq + (w − v₀). Kedua kurung berada di N(A), jadi himpunan sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: u + v = 4; pilih xₚ = (4, 0)ᵀ dan xq = (1, 3)ᵀ. Selisih (−3, 3)ᵀ berada di ruang nol yang dibentang (−1, 1)ᵀ. Keluarga dari pangkal pertama: (4, 0)ᵀ + t(−1, 1)ᵀ; dari pangkal kedua: (1, 3)ᵀ + s(−1, 1)ᵀ. Karena (1, 3) = (4, 0) + 3(−1, 1), keduanya garis sama; jumlah koordinat selalu 4.<br />Latihan: Untuk 2m + n = 7, pakai pangkal (3, 1)ᵀ dan (1, 5)ᵀ. Hitung selisih dan jelaskan kesamaan keluarga solusi.</p>
<h4>Batas Cakupan</h4>
<p>Pangkal pengganti harus solusi sistem yang sama; jika bukan, selisihnya belum tentu di N(A).</p>
<h4>Keterkaitan</h4>
<p>Hasil mengikuti sifat selisih solusi di 9B dan menegaskan representasi 9C tidak bergantung pada pangkal. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>F. Dimensi arah dan jumlah parameter</h3></summary>
<p><strong>Catatan:</strong> Jumlah parameter bebas menghitung arah keluarga dan ditentukan banyak variabel serta rank matriks koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan parameter bebas dan dimensi solusi sistem konsisten dengan teorema rank-nullitas.</p>
<h4>Poin bahasan</h4>
<p>Jika A memiliki n kolom dan rank r, dim N(A) = n − r; jumlah parameter bebas juga n − r. Jika Ax = b konsisten, dimensi solusi n − r; jika tidak, solusi kosong.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rank A ialah jumlah pivot; nullitas A ialah dimensi N(A). Untuk A ∈ ℝᵐˣⁿ, rank(A) + nullity(A) = n. Dimensi solusi konsisten sama dengan nullity(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi A untuk memperoleh pivot r; dengan n kolom, variabel bebas n − r. Periksa konsistensi [A | b] terpisah; hanya sistem konsisten memiliki dimensi solusi n − r.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: x + y + z + w = 3 dan x − y + z − w = 1. Reduksi matriks diperbesar dengan R₂ ← R₂ − R₁, R₂ ← −½R₂, lalu R₁ ← R₁ − R₂, menghasilkan [[1, 0, 1, 0 | 2], [0, 1, 0, 1 | 1]]. Dua pivot dari empat kolom: rank(A) = 2, dua variabel bebas. Ambil z = s, w = t; x = 2 − s, y = 1 − t. Cek: jumlah pertama 3 dan kedua 1. Dimensi solusi = 4 − 2 = 2.<br />Latihan: Tentukan rank, parameter bebas, dan dimensi solusi untuk a + b + c = 2 dan 2a + 2b + 2c = 4.</p>
<h4>Batas Cakupan</h4>
<p>n − r adalah dimensi solusi nonhomogen hanya jika konsisten. Saat ketidakkonsistenan, solusi kosong, meski nullity(A) tetap n − r.</p>
<h4>Keterkaitan</h4>
<p>Penghitungan memakai pivot dan variabel bebas dari eliminasi Gauss, serta menghubungkan nullitas dengan arah keluarga solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3, §3.3, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.9.</p>
</details>

</details>
<details>
<summary><h2>Bab 10: Rank dan kriteria konsistensi</h2></summary>
<p><strong>Catatan:</strong> Rank menghitung kendala linear independen. Perbandingan rank koefisien dan matriks diperbesar menentukan konsistensi; rank terhadap banyak variabel menentukan jumlah solusi.</p>

<details>
<summary><h3>A. Rank sebagai banyak pivot koefisien</h3></summary>
<p><strong>Catatan:</strong> Baris tak nol pada matriks asal belum tentu independen; hitung rank setelah eliminasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan rank dengan eliminasi dan menghubungkannya dengan pivot serta ukuran matriks.</p>
<h4>Poin bahasan</h4>
<p>Rank adalah banyak pivot atau baris tak nol dalam bentuk eselon. Operasi baris elementer mempertahankan rank. Untuk A berukuran m×n, 0≤rank(A)≤min(m,n); bentuk eselon tereduksi tidak diperlukan.</p>
<h4>Definisi &amp; notasi</h4>
<p>rank(A) adalah dimensi ruang baris A, sama dengan banyak pivot pada bentuk eselon. Bentuk eselon boleh berbeda, tetapi banyak pivot tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi dengan pertukaran baris, perkalian baris dengan skalar tak nol, dan penambahan kelipatan baris lain. Susun baris nol di bawah; hitung pivot dan pastikan rank≤min(m,n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,2,−1],[2,4,−2],[1,1,0]]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−R₁, lalu tukar R₂↔R₃ dan kalikan R₂ dengan −1. Hasilnya [[1,2,−1],[0,1,−1],[0,0,0]], dengan dua pivot; rank(A)=2≤3. Latihan: Tentukan rank [[1,0,2],[0,1,−1],[2,1,3]].</p>
<h4>Batas Cakupan</h4>
<p>Baris tak nol pada matriks asal tidak langsung menentukan rank. Di sini rank dihitung dengan eliminasi, bukan determinan atau dekomposisi.</p>
<h4>Keterkaitan</h4>
<p>Pivot dari eliminasi Gauss mengukur kendala independen dan menunjukkan redundansi baris. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>B. Membandingkan rank A dan rank diperbesar</h3></summary>
<p><strong>Catatan:</strong> Kolom ruas kanan menunjukkan apakah b dapat dibentuk dari kolom A. Pivot hanya pada kolom itu menghasilkan kontradiksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membentuk matriks diperbesar dan memakai perbandingan rank untuk mengenali ketidakkonsistenan.</p>
<h4>Poin bahasan</h4>
<p>[A | b] menambahkan kolom b pada A, dengan rank(A)≤rank([A | b])≤rank(A)+1. Jika rank([A | b])&gt;rank(A), muncul baris [0,…,0 | c], c≠0, yang menyatakan 0=c. Kolom b bukan kolom variabel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam Ax=b, A adalah matriks koefisien, b vektor konstanta, dan [A | b] matriks diperbesar. Sistem konsisten tepat ketika kedua rank sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi [A | b] dengan operasi pada seluruh kolom. Hitung pivot di kolom A untuk rank(A), lalu di seluruh matriks untuk rank([A | b]); baris [0,…,0 | c], c≠0, menandakan kontradiksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: x+y=4 dan 2x+2y=9 memberi [[1,1 | 4],[2,2 | 9]]. R₂←R₂−2R₁ menghasilkan [[1,1 | 4],[0,0 | 1]]. Jadi rank(A)=1 dan rank([A | b])=2; 0=1, sehingga tidak konsisten (persamaan meminta x+y=4 dan 4,5). Latihan: Bandingkan kedua rank untuk 3x−y=2 dan 6x−2y=4.</p>
<h4>Batas Cakupan</h4>
<p>Kolom b tidak menambah variabel. Subbab ini menguji konsistensi, belum jumlah solusi sistem konsisten.</p>
<h4>Keterkaitan</h4>
<p>Baris kontradiksi berarti b tidak berada dalam ruang kolom A. Kriteria ini mendahului penentuan solusi unik atau tak hingga. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>C. Kriteria rank untuk solusi unik</h3></summary>
<p><strong>Catatan:</strong> Banyak persamaan tidak menentukan keunikan; yang penting ialah konsistensi dan pivot di setiap kolom variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji solusi tunggal dengan rank, termasuk pada matriks koefisien persegi panjang.</p>
<h4>Poin bahasan</h4>
<p>Untuk n variabel, solusi unik tepat ketika rank(A)=rank([A | b])=n. Kesamaan rank menjamin konsistensi, sedangkan n pivot menghilangkan variabel bebas. Maka m≥n, tetapi m tidak harus sama dengan n.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ax=b memiliki tepat satu solusi jika dan hanya jika rank(A)=rank([A | b])=n; kolom A independen dan tidak ada kontradiksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi [A | b], periksa kontradiksi, lalu hitung pivot pada kolom A. Jika tidak ada kontradiksi dan ada n pivot, substitusi balik menentukan variabel; verifikasi pada persamaan asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: x+y=5, x−y=1, 3x+y=11. Matriks diperbesar [[1,1 | 5],[1,−1 | 1],[3,1 | 11]]. Lakukan R₂←R₂−R₁ dan R₃←R₃−3R₁, lalu R₃←R₃−R₂; hasil [[1,1 | 5],[0,−2 | −4],[0,0 | 0]]. Ada dua pivot untuk n=2 tanpa kontradiksi, jadi kedua rank 2. Diperoleh y=2, x=3; solusi tunggal (3,2), yang memenuhi ketiga persamaan. Latihan: Tentukan apakah 2u+v=7, u−v=2, 3u=9 memiliki solusi unik; jika ya, tentukan solusinya.</p>
<h4>Batas Cakupan</h4>
<p>Matriks koefisien tidak harus persegi. Solusi unik memerlukan sedikitnya n persamaan dan pivot di setiap kolom variabel.</p>
<h4>Keterkaitan</h4>
<p>Kriteria ini menggabungkan uji konsistensi dan pivot; persamaan tambahan harus konsisten dengan lainnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.4.</p>
</details>

<details>
<summary><h3>D. Kriteria rank untuk tak hingga solusi</h3></summary>
<p><strong>Catatan:</strong> Parameter bebas memberi solusi hanya setelah konsistensi dipastikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan konsistensi dari jumlah solusi dan menyatakan keluarga solusi dengan parameter bebas.</p>
<h4>Poin bahasan</h4>
<p>Jika rank(A)=rank([A | b])=r&lt;n, sistem konsisten dan memiliki n−r variabel bebas, sehingga solusinya tak hingga. Jumlah parameter sama dengan nullitas A; syarat r&lt;n saja tidak cukup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk sistem konsisten Ax=b, tulis x=xₚ+z, dengan Axₚ=b dan Az=0. Jika rank(A)=r&lt;n, ruang solusi homogen berdimensi n−r.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi [A | b] dan periksa kontradiksi. Jika konsisten, hitung r dari pivot kolom A; tetapkan n−r variabel bebas sebagai parameter, lalu nyatakan variabel pivot dengan substitusi balik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: x+2y−z=3 dan 2x+4y−2z=6 memberi [[1,2,−1 | 3],[2,4,−2 | 6]]. R₂←R₂−2R₁ menghasilkan [[1,2,−1 | 3],[0,0,0 | 0]]. Tidak ada kontradiksi, r=1, n=3; ada dua parameter. Ambil y=s, z=t, maka x=3−2s+t. Semua solusi ialah (x,y,z)=(3−2s+t,s,t), s,t∈ℝ; persamaan kedua adalah dua kali persamaan pertama. Latihan: Nyatakan semua solusi a−b+2c=4 dan 2a−2b+4c=8 dengan parameter bebas.</p>
<h4>Batas Cakupan</h4>
<p>Rank(A)&lt;n tidak menjamin solusi jika rank([A | b])&gt;rank(A). Keluarga solusi diperoleh melalui eliminasi.</p>
<h4>Keterkaitan</h4>
<p>Banyak parameter adalah nullitas A, n−rank(A); arah bebasnya merupakan solusi sistem homogen. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>E. Klasifikasi sistem dari data rank</h3></summary>
<p><strong>Catatan:</strong> Klasifikasi memeriksa batas ukuran dan hubungan rank koefisien dengan rank diperbesar. SPL real memiliki nol, satu, atau tak hingga banyak solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan SPL dari rank(A), rank([A | b]), dan banyak variabel, serta menguji kemungkinan data rank.</p>
<h4>Poin bahasan</h4>
<p>Misalkan r=rank(A), rₐ=rank([A | b]). Jika r&lt;rₐ, tidak ada solusi; jika r=rₐ=n, solusi tunggal; jika r=rₐ&lt;n, solusi tak hingga dengan n−r parameter. Untuk A berukuran m×n, 0≤r≤min(m,n), r≤rₐ≤min(m,n+1), dan rₐ≤r+1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk m persamaan dan n variabel, r&lt;rₐ berarti tidak konsisten; r=rₐ=n berarti solusi tunggal; r=rₐ&lt;n berarti tak hingga solusi. Dua solusi berbeda memberi solusi homogen tak nol melalui selisihnya, sehingga solusi berhingga lebih dari satu tidak mungkin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat m,n,r,rₐ dan periksa batas rank. Data yang melanggar batas mustahil. Jika r&lt;rₐ, tidak konsisten; jika sama, r=n memberi solusi tunggal dan r&lt;n memberi solusi tak hingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk m=3,n=4, sistem x₁+x₃=2, x₂+x₄=3, x₁+x₂+x₃+x₄=5 memberi matriks [[1,0,1,0 | 2],[0,1,0,1 | 3],[1,1,1,1 | 5]]. R₃←R₃−R₁−R₂ menghasilkan baris nol; r=rₐ=2&lt;4, jadi solusi tak hingga dengan dua parameter. Jika konstanta persamaan ketiga 6, baris terakhir menjadi [0,0,0,0 | 1], sehingga r=2, rₐ=3 dan tidak ada solusi. Rank(A)=5 mustahil karena rank(A)≤3. Latihan: Klasifikasikan m=4,n=3,r=rₐ=3. Apakah r=2,rₐ=4 mungkin?</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi berlaku atas ℝ dan bertumpu pada rank. Banyak persamaan tidak menjamin konsistensi; periksa batas ukuran.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini merangkum rank, konsistensi, dan banyak variabel bebas melalui ruang kolom dan nullitas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>
</details>
</details>
<details><summary><h2>Bab 11: Persamaan vektor dan ruang kolom</h2></summary>
<p><strong>Catatan:</strong> Ax=b mencari bobot kolom A. Eliminasi menguji konsistensi dan menunjukkan kolom pivot, tetapi operasi baris umumnya mengubah ruang kolom.</p>
<details><summary><h3>A. Perkalian matriks dengan vektor dari persamaan</h3></summary>
<p><strong>Catatan:</strong> Setiap baris A menghasilkan satu komponen Ax; jumlah baris menentukan banyaknya komponen keluaran.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Ax, memeriksa ukuran, dan menghubungkan Ax=b dengan sistem persamaan.</p>
<h4>Poin bahasan</h4><p>Jika A berukuran m×n, x∈ℝⁿ dan Ax∈ℝᵐ. Komponen ke-i ialah hasil kali titik baris ke-i dengan x. Ax=b menyatakan semua persamaan terpenuhi; Ax tidak terdefinisi jika x bukan vektor n komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A=(aᵢⱼ) berukuran m×n dan x=(x₁,…,xₙ)ᵀ∈ℝⁿ, (Ax)ᵢ=Σⱼ₌₁ⁿaᵢⱼxⱼ, i=1,…,m. Jadi A memetakan ℝⁿ ke ℝᵐ.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ukuran A dan x; hitung yᵢ=aᵢ₁x₁+…+aᵢₙxₙ untuk tiap baris, susun y=Ax, lalu samakan yᵢ dengan bᵢ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[2,−1],[1,3],[0,4]], x=(3,−2)ᵀ. Komponennya 2(3)−(−2)=8, 3−6=−3, dan 4(−2)=−8; jadi Ax=(8,−3,−8)ᵀ∈ℝ³. Latihan: Hitung Ax untuk A=[[-1,2],[3,0],[2,−2]], x=(4,−1)ᵀ; tuliskan persamaan komponennya dengan b=Ax.</p>
<h4>Batas Cakupan</h4><p>Dibahas perkalian matriks dengan satu vektor dan sistem terkait, bukan perkalian matriks umum atau komposisi pemetaan.</p>
<h4>Keterkaitan</h4><p>Koefisien mengikuti sistem linear Bab 1B; pembacaan Ax sebagai sistem mendasari pembacaan kolom di B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>
<details><summary><h3>B. Kombinasi linear kolom</h3></summary>
<p><strong>Catatan:</strong> Komponen x menjadi bobot kolom A.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan Ax sebagai kombinasi kolom dan Ax=b sebagai pencarian bobot yang menghasilkan b.</p>
<h4>Poin bahasan</h4><p>Untuk A berukuran m×n, kolom aⱼ∈ℝᵐ. Jumlah kolom berbobot xⱼ menghasilkan vektor di ℝᵐ; solusi Ax=b adalah representasi b, tunggal atau tidak.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A=[a₁ … aₙ] dan x=(x₁,…,xₙ)ᵀ∈ℝⁿ, Ax=x₁a₁+…+xₙaₙ. Jadi Ax=b berarti b kombinasi linear kolom A dengan bobot xⱼ.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan tiap kolom aⱼ dengan xⱼ lalu jumlahkan. Untuk Ax=b, cari bobot yang menghasilkan b dan verifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: a₁=(1,2,−1)ᵀ, a₂=(3,0,2)ᵀ, A=[a₁ a₂], x=(−2,1)ᵀ. Ax=−2a₁+a₂=(−2,−4,2)ᵀ+(3,0,2)ᵀ=(1,−4,4)ᵀ. Latihan: Untuk a₁=(2,−1,0)ᵀ, a₂=(−1,3,2)ᵀ, hitung 3a₁−2a₂ dan tulis sebagai perkalian matriks-vektor bobot.</p>
<h4>Batas Cakupan</h4><p>Kolom A berada di ℝᵐ, bobot di ℝⁿ; keduanya berbeda. Dibahas sejumlah kolom berhingga.</p>
<h4>Keterkaitan</h4><p>Kombinasi kolom mendasari ruang kolom dan uji konsistensi di C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.1, §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3–§1.4.</p>
</details>
<details><summary><h3>C. Konsistensi sebagai keanggotaan ruang kolom</h3></summary>
<p><strong>Catatan:</strong> Konsistensi menanyakan apakah b dapat dicapai sebagai keluaran A; x adalah bobot yang dicari.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan konsistensi Ax=b dengan b∈Col(A), membedakannya dari himpunan solusi, dan menafsirkan syarat pada b.</p>
<h4>Poin bahasan</h4><p>Col(A) adalah semua keluaran Ax, subruang ℝᵐ. Ax=b konsisten tepat ketika b∈Col(A). Baris [0 … 0|c], c≠0, pada matriks diperbesar tereduksi menandakan ketidakkonsistenan. Col(A) berisi b, bukan solusi x.</p>
<h4>Definisi &amp; notasi</h4><p>Col(A)={Ax:x∈ℝⁿ}={x₁a₁+…+xₙaₙ:xⱼ∈ℝ}⊆ℝᵐ. Ax=b konsisten jika dan hanya jika ada x∈ℝⁿ dengan Ax=b, setara dengan b∈Col(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi [A|b]. Baris [0 … 0|c], c≠0, berarti tidak konsisten; jika tak ada, konsisten. Untuk b simbolis, eliminasi memberi syarat komponennya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1,1],[2,−1],[3,0]], b=(p,q,r)ᵀ. Matriks diperbesarnya [[1,1|p],[2,−1|q],[3,0|r]]. Lakukan R₂←R₂−2R₁, R₃←R₃−3R₁, lalu R₃←R₃−R₂; hasil [[1,1|p],[0,−3|q−2p],[0,0|r−p−q]]. Konsisten tepat jika r=p+q, jadi Col(A)={(p,q,r)ᵀ:r=p+q}. Saat syarat berlaku, x=(p+q)/3, y=(2p−q)/3 memenuhi sistem. Latihan: Untuk C=[[1,0],[0,1],[1,1]], tentukan syarat agar Cx=(u,v,w)ᵀ konsisten.</p>
<h4>Batas Cakupan</h4><p>Col(A)⊆ℝᵐ berbeda dari solusi {x∈ℝⁿ:Ax=b}; bahkan ruangnya dapat berdimensi berbeda. Tidak dibahas teori semua subruang.</p>
<h4>Keterkaitan</h4><p>Memakai pembacaan kolom B dan membedakan Col(A) dari N(A), dibahas di Bab 8D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1, §3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.4, §2.8.</p>
</details>
<details><summary><h3>D. Pivot kolom asli dan pembangkit minimal</h3></summary>
<p><strong>Catatan:</strong> Eliminasi menentukan posisi pivot, tetapi pembangkit Col(A) diambil dari A semula karena operasi baris dapat mengubah ruang kolom.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan indeks pivot dan kolom asli terkait, serta alasan kolom matriks tereduksi bukan penggantinya.</p>
<h4>Poin bahasan</h4><p>Indeks pivot pada bentuk eselon merujuk urutan kolom A. Kolom asli pada indeks pivot membentuk basis Col(A): bebas linear dan membangkitkan semua kolom A; kolom nonpivot merupakan kombinasinya.</p>
<h4>Definisi &amp; notasi</h4><p>Jika indeks pivot j₁,…,jᵣ, maka aⱼ₁,…,aⱼᵣ dari A semula adalah basis Col(A). Bentuk eselon menunjukkan indeks, bukan vektor basis.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan A, reduksi salinan, catat indeks pivot, lalu ambil kolom berindeks sama dari A semula. Jangan gunakan kolom hasil reduksi untuk membangkitkan Col(A).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1,2,1],[0,1,1],[1,3,2]]. R₃←R₃−R₁, lalu R₃←R₃−R₂ menghasilkan [[1,2,1],[0,1,1],[0,0,0]]; pivot kolom 1 dan 2. Ambil a₁=(1,0,1)ᵀ, a₂=(2,1,3)ᵀ dari A. Kolom ketiga a₃=(1,1,2)ᵀ=a₂−a₁. Jadi Col(A)=span{a₁,a₂}; keduanya bebas karena komponen kedua memaksa koefisien a₂ nol, lalu komponen pertama memaksa koefisien a₁ nol. Latihan: Tentukan indeks pivot dan kolom asli pembangkit Col(D), D=[[1,0,2],[2,1,5],[0,1,1]].</p>
<h4>Batas Cakupan</h4><p>Basis dipakai sebagai kumpulan bebas linear yang membangkitkan ruang kolom. Teori umum basis dan dimensi di Buku 09.</p>
<h4>Keterkaitan</h4><p>Melengkapi C dan menjelaskan dampak operasi baris di F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.4–§3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.8.</p>
</details>
<details><summary><h3>E. Dependensi kolom dan ketidakunikan bobot</h3></summary>
<p><strong>Catatan:</strong> Jika kolom bergantung dan b tercapai, perubahan bobot tertentu mempertahankan Ax=b.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan dependensi dengan Ac=0, membuktikan ketidakunikan bobot untuk b yang tercapai, dan menyatakan semua bobotnya.</p>
<h4>Poin bahasan</h4><p>Kolom bergantung tepat ketika Ac=0 untuk c≠0. Jika Ax₀=b, A(x₀+tc)=b untuk semua t∈ℝ. Selisih bobot solusi berada di N(A). Dependensi tidak berarti semua b tercapai.</p>
<h4>Definisi &amp; notasi</h4><p>Kolom a₁,…,aₙ bergantung jika c₁a₁+…+cₙaₙ=0 dengan koefisien tak semuanya nol; setara Ac=0, c≠0. N(A)={c∈ℝⁿ:Ac=0}.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan Ac=0. Jika c≠0 dan Ax₀=b, A(x₀+tc)=Ax₀+tAc=b. Semua bobot ialah x=x₀+z, z∈N(A); jika b∉Col(A), bobot tidak ada.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: a₁=(1,1,0)ᵀ, a₂=(0,1,1)ᵀ, a₃=(1,2,1)ᵀ=a₁+a₂. c=(−1,−1,1)ᵀ≠0 memenuhi Ac=0. Untuk b=(2,3,1)ᵀ, x₀=(2,1,0)ᵀ memberi Ax₀=b. Maka x(t)=x₀+tc=(2−t,1−t,t)ᵀ menghasilkan b untuk semua t∈ℝ. Latihan: Untuk a₁=(1,0)ᵀ, a₂=(1,1)ᵀ, a₃=(2,1)ᵀ, cari relasi tak trivial dan keluarga bobot yang menghasilkan b=(3,2)ᵀ.</p>
<h4>Batas Cakupan</h4><p>Ketidakunikan hanya untuk b∈Col(A). Klasifikasi umum solusi dan dimensi ruang nol dibahas di bab terkait.</p>
<h4>Keterkaitan</h4><p>Menafsirkan bobot Ax=b dan memakai ruang nol, bukan sekadar mengulang selisih solusi A(u−v)=0 dari Bab 9B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>
<details><summary><h3>F. Baris tereduksi tidak menjaga ruang kolom sebagai himpunan</h3></summary>
<p><strong>Catatan:</strong> Operasi baris mempertahankan rank dan ruang nol, tetapi umumnya mengubah Col(A). Rank sama tidak berarti ruang kolom sama.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan invariansi rank dan ruang nol dari perubahan ruang kolom, serta menjelaskan Col(R)=E Col(A).</p>
<h4>Poin bahasan</h4><p>Jika R diperoleh dengan operasi baris, R=EA untuk E invertibel. Maka Col(R)=E Col(A), umumnya berbeda dari Col(A). E invertibel membuat Rx=0 setara Ax=0, sehingga N(R)=N(A) dan rank tetap.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk R=EA, kolom R adalah transformasi E atas kolom A; Col(R)={Ey:y∈Col(A)}. E umumnya mengubah vektor, sehingga Col(R)≠Col(A), meski rank sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kombinasi kolom di ruang keluaran yang sama dan, bila mungkin, cari vektor yang hanya berada di salah satu ruang. Rank sama tak membuktikan ruang kolom sama. Untuk basis Col(A), gunakan indeks pivot R dan kolom asli A.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1,2],[3,6]], Col(A)={t(1,3)ᵀ:t∈ℝ}. R₂←R₂−3R₁ memberi R=[[1,2],[0,0]], Col(R)={t(1,0)ᵀ:t∈ℝ}. Keduanya ber-rank 1 tetapi berbeda: (1,3)ᵀ∈Col(A) bukan Col(R), sedangkan (1,0)ᵀ∈Col(R) bukan Col(A). Latihan: Untuk B=[[2,1],[4,2]], lakukan R₂←R₂−2R₁, nyatakan kedua ruang kolom dan berikan vektor pembeda.</p>
<h4>Batas Cakupan</h4><p>Dijelaskan dampak operasi baris; matriks elementer dibahas formal di Buku 08. Untuk basis Col(A), gunakan kolom pivot asli di D.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa kolom pivot harus diambil dari A semula. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details></details>
<details>
<summary><h2>Bab 12: Koefisien berparameter dan pembagian kasus</h2></summary>
<p><strong>Catatan:</strong> Parameter dapat menolkan pivot. Periksa kasus nol sebelum membagi agar ketidakkonsistenan atau solusi tak hingga tidak terlewat.</p>
<details>
<summary><h3>A. Parameter tetap dan variabel solusi</h3></summary>
<p><strong>Catatan:</strong> Tetapkan parameter sebelum mencari variabel solusi; klasifikasikan semua nilainya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan parameter dan variabel solusi serta menjelaskan perubahan jumlah solusi.</p>
<h4>Poin bahasan</h4><p>Parameter a menentukan koefisien; x,y dicari melalui eliminasi. Perubahan a dapat mengubah pivot atau determinan, sehingga semua nilai a harus diklasifikasikan.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam A(a)u=c(a), a∈ℝ adalah parameter dan u=(x,y,…)ᵀ variabel solusi. Analisis A(a₀)u=c(a₀) setelah menetapkan a=a₀; parameter bukan variabel tambahan kecuali diminta.</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk [A(a) | c(a)], eliminasi simbolik, lalu pisahkan setiap calon pembagi g(a)=0 dan g(a)≠0 sebelum membagi. Tentukan konsistensi dan jumlah solusi tiap cabang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x+2y=5, 3x+ay=8. Matriks diperbesar [[1, 2 | 5], [3, a | 8]]; R₂←R₂−3R₁ memberi [[1, 2 | 5], [0, a−6 | −7]]. Jika a≠6, y=−7/(a−6), x=5+14/(a−6). Jika a=6, 0=−7, tidak ada solusi. Untuk a=7, (x,y)=(19,−7); 19−14=5 dan 57−49=8.<br>Latihan: Klasifikasikan 2x+y=6, x+ay=4 untuk semua a; tentukan kapan matriks koefisien singular.</p>
<h4>Batas Cakupan</h4><p>Parameter adalah data tetap dalam tiap sistem; tidak dibahas sebagai variabel solusi atau objek optimasi.</p>
<h4>Keterkaitan</h4><p>Membedakan koefisien dan variabel, sebagai dasar percabangan pivot. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>
<details>
<summary><h3>B. Memisahkan kasus sebelum membagi</h3></summary>
<p><strong>Catatan:</strong> Uji calon pembagi berparameter sebagai nol dan tak nol sebelum membagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membagi kasus dengan benar agar tak ada solusi yang hilang.</p>
<h4>Poin bahasan</h4><p>Untuk pivot a−1, cabang a≠1 mengizinkan pembagian; pada a=1, selesaikan baris tanpa membagi. Baris 0=0 adalah identitas, sedangkan 0=c≠0 kontradiksi. Periksa sistem asal.</p>
<h4>Definisi &amp; notasi</h4><p>Pada (a−1)y=2, pembagian sah hanya jika a≠1. Jika a=1, 0=2, jadi tidak ada solusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Eliminasi tanpa membagi ekspresi parameter; catat g(a), pisahkan g(a)=0 dan g(a)≠0, selesaikan cabang tak nol, lalu substitusikan nilai pada cabang nol dan klasifikasikan barisnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x+y=3, x+ay=5. Matriks [[1, 1 | 3], [1, a | 5]]; R₂←R₂−R₁ menghasilkan [[1, 1 | 3], [0, a−1 | 2]]. Jika a≠1, y=2/(a−1), x=(3a−5)/(a−1). Jika a=1, 0=2, tidak ada solusi. Untuk a=3, (x,y)=(2,1): 2+1=3 dan 2+3=5.<br>Latihan: Analisis 2x+y=7, 2x+ay=9; pisahkan nilai a yang menolkan koefisien hasil eliminasi.</p>
<h4>Batas Cakupan</h4><p>Menandai penyebut nol saja tidak cukup; analisis cabang itu dari baris hasil eliminasi atau sistem asal.</p>
<h4>Keterkaitan</h4><p>Memakai operasi baris elementer yang sah untuk memeriksa kasus. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details>
<summary><h3>C. Parameter yang mengubah unik menjadi tak hingga</h3></summary>
<p><strong>Catatan:</strong> Saat pivot hilang, periksa apakah baris tersisa identitas, kontradiksi, atau kendala dengan variabel bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan hilangnya pivot yang memberi solusi tak hingga dari sistem tidak konsisten, menggunakan rank.</p>
<h4>Poin bahasan</h4><p>Baris [0, 0 | 0] dapat menyisakan variabel bebas; [0, 0 | c], c≠0, kontradiksi. Rank(A) dan rank([A | c]) menentukan konsistensi serta jumlah solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Konsisten jika rank(A)=rank([A | c]). Untuk n variabel, solusi tunggal jika rank(A)=n; jika konsisten dan rank(A)&lt;n, solusinya tak hingga banyak.</p>
<h4>Rumus &amp; prosedur</h4><p>Eliminasi simbolik; cari nilai yang menolkan pivot; substitusikan sebelum membagi; identifikasi identitas, kontradiksi, atau variabel bebas; klasifikasikan cabang lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x+y=4, 2x+ay=8. R₂←R₂−2R₁ memberi [[1, 1 | 4], [0, a−2 | 0]]. Jika a≠2, y=0, x=4: solusi tunggal. Jika a=2, baris kedua 0=0 dan x+y=4, sehingga (x,y)=(4−t,t), t∈ℝ: tak hingga banyak solusi. Untuk a=0, (4,0) memenuhi sistem.<br>Latihan: Klasifikasikan 3x−y=2, 6x+ay=4 untuk semua a.</p>
<h4>Batas Cakupan</h4><p>Tak hingga banyak solusi memerlukan konsistensi dan rank(A) kurang dari jumlah variabel. Jangan mencoret faktor nol; substitusikan nilainya dahulu.</p>
<h4>Keterkaitan</h4><p>Melengkapi kontradiksi pada Bab 12B dengan rank, variabel pivot, dan variabel bebas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2, §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>
</details>
<details>
<summary><h3>D. Dua parameter dan syarat kompatibilitas</h3></summary>
<p><strong>Catatan:</strong> Periksa kompatibilitas ruas kanan saat parameter koefisien menolkan pivot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan pasangan parameter yang memberi sistem konsisten, solusi tunggal, tak hingga banyak, atau tanpa solusi.</p>
<h4>Poin bahasan</h4><p>Parameter koefisien menentukan pivot; parameter ruas kanan menentukan kompatibilitas. Nyatakan kondisi pada pasangan (a,b).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A(a)u=c(b), konsisten jika rank(A(a))=rank([A(a) | c(b)]). Jika koefisien baris menjadi nol, ruas kanannya harus nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Eliminasi dengan parameter; pisahkan pivot nol dan tak nol. Pada pivot nol, syarat ruas kanan nol menentukan kompatibilitas; lalu periksa variabel bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x+2y=5, 3x+ay=b. R₂←R₂−3R₁ memberi [[1, 2 | 5], [0, a−6 | b−15]]. Jika a≠6, solusi tunggal y=(b−15)/(a−6), x=5−2(b−15)/(a−6). Jika a=6,b=15, baris kedua 0=0 dan (x,y)=(5−2t,t), t∈ℝ; jika a=6,b≠15, tidak ada solusi. Untuk (a,b)=(7,16), (x,y)=(3,1): 3+2=5 dan 9+7=16.<br>Latihan: Untuk 2x−y=3, 4x+ay=b, klasifikasikan pasangan (a,b).</p>
<h4>Batas Cakupan</h4><p>Klasifikasikan semua pasangan parameter yang diizinkan dan terapkan batasan domain tambahan, misalnya a&gt;0.</p>
<h4>Keterkaitan</h4><p>Memperluas percabangan dengan syarat kompatibilitas ruas kanan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3, §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>
</details>
<details>
<summary><h3>E. Pivot nol yang dapat ditukar</h3></summary>
<p><strong>Catatan:</strong> Pivot nol dapat diatasi dengan pertukaran baris jika kolom itu masih memiliki entri tak nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan pivot nol akibat pilihan baris dari singularitas dan melanjutkan eliminasi dengan pertukaran baris.</p>
<h4>Poin bahasan</h4><p>Periksa entri di bawah pivot nol. Jika ada yang tak nol, tukar baris; jika semuanya nol, lanjutkan ke kolom berikutnya dan periksa konsistensi.</p>
<h4>Definisi &amp; notasi</h4><p>Rᵢ↔Rⱼ menukar baris matriks diperbesar tanpa mengubah solusi. Pivot sementara nol tidak membuktikan matriks singular.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih kolom pivot; cari entri tak nol pada baris aktif atau di bawahnya dan tukar bila perlu. Jika tidak ada, lewati kolom; setelah eliminasi, periksa jumlah solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk a=0, ax+y=3, 2x+y=5 menjadi matriks [[0, 1 | 3], [2, 1 | 5]]. Tukar R₁↔R₂: [[2, 1 | 5], [0, 1 | 3]]. Maka y=3, 2x+3=5, x=1. Cek: 0(1)+3=3 dan 2(1)+3=5.<br>Latihan: Selesaikan 0x+2y=6, 3x+y=7; tunjukkan pertukaran baris dan cek solusi.</p>
<h4>Batas Cakupan</h4><p>Pertukaran mengatasi pivot nol secara aljabar. Pemilihan pivot demi kestabilan numerik dan galat pembulatan berbeda.</p>
<h4>Keterkaitan</h4><p>Pertukaran baris adalah operasi baris elementer; pivot nol berbeda dari pivot kecil yang menimbulkan galat pembulatan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details>
<summary><h3>F. Memeriksa cabang parameter pada sistem asal</h3></summary>
<p><strong>Catatan:</strong> Pastikan cabang mencakup seluruh domain parameter dan substitusikan solusi ke setiap persamaan asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kelengkapan cabang, rumus solusi, dan nilai khusus yang mungkin hilang akibat pembagian.</p>
<h4>Poin bahasan</h4><p>Cabang g(a)=0 dan g(a)≠0 harus saling lepas dan mencakup domain. Solusi harus memenuhi semua persamaan asal; uji numerik bukan bukti umum.</p>
<h4>Definisi &amp; notasi</h4><p>Klasifikasi lengkap bila gabungan cabang mencakup domain dan irisannya kosong. Verifikasi berarti substitusi ke setiap persamaan awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan syarat pembagian; bentuk cabang nol dan tak nol; nyatakan solusi atau ketidakkonsistenan; substitusikan solusi ke sistem asal dan uji nilai wakil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 2x−y=1, ax+y=4. R₂←2R₂−aR₁ memberi [[2, −1 | 1], [0, a+2 | 8−a]]. Jika a≠−2, y=(8−a)/(a+2), x=5/(a+2). Cek: 2x−y=[10−(8−a)]/(a+2)=1 dan ax+y=[5a+8−a]/(a+2)=4. Jika a=−2, 0=10, tidak ada solusi. Untuk a=0, (x,y)=(5/2,4) memenuhi kedua persamaan; pada a=−2, persamaan asal menuntut −2x+y=−1 dan 4.<br>Latihan: Analisis 3x+y=8, ax−2y=1; tentukan nilai yang perlu dipisahkan dan uji satu nilai pada tiap cabang.</p>
<h4>Batas Cakupan</h4><p>Uji numerik bukan bukti untuk semua parameter. Gunakan eliminasi simbolik, periksa semua cabang, lalu substitusikan rumus ke sistem asal.</p>
<h4>Keterkaitan</h4><p>Menyatukan percabangan parameter dan pemeriksaan substitusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3, §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.5, §2.8.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Banyak ruas kanan dengan koefisien yang sama</h2></summary>
<p><strong>Catatan:</strong> Eliminasi dapat digunakan kembali saat A tetap, tetapi konsistensi dan solusi diperiksa untuk setiap ruas kanan.</p>

<details>
<summary><h3>A. Memisahkan masalah A yang sama</h3></summary>
<p><strong>Catatan:</strong> Dua ruas kanan menyatakan dua sistem, bukan satu sistem dengan solusi yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali Axⱼ=bⱼ sebagai sistem berkoefisien sama dengan solusi tersendiri.</p>
<h4>Poin bahasan</h4>
<p>A menetapkan koefisien; tiap bⱼ menetapkan tugas dan solusi xⱼ. Jejak eliminasi dapat digunakan kembali. Satu x memenuhi Ax=b₁ dan Ax=b₂ sekaligus hanya jika b₁=b₂.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A∈ℝᵐˣⁿ dan b₁,…,bₖ∈ℝᵐ, tiap Axⱼ=bⱼ dapat tidak konsisten, memiliki satu solusi, atau banyak solusi. Keluarga ini bukan satu sistem dengan x yang sama untuk semua bⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan A dan tiap bⱼ; reduksi A dengan operasi baris; terapkan jejak yang sama pada tiap ruas kanan; selesaikan dan periksa Axⱼ=bⱼ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan 2x+y=5, x−y=1 dan 2x+y=4, x−y=2. Sistem pertama: kalikan persamaan kedua dengan 2 dan kurangkan dari pertama, sehingga 3y=3; y=1, x=2. Jadi x₁=(2,1), yang memberi ruas kanan 5 dan 1. Sistem kedua dengan operasi sama memberi 3y=0; y=0, x=2. Jadi x₂=(2,0), yang memberi 4 dan 2.<br />Latihan: Selesaikan terpisah 3x+y=8, x−y=0 dan 3x+y=7, x−y=1. Verifikasi tiap solusi.</p>
<h4>Batas Cakupan</h4>
<p>Beberapa bⱼ bukan persamaan bagi satu x. Jangan asumsikan konsistensi atau solusi tunggal; periksa tiap sistem.</p>
<h4>Keterkaitan</h4>
<p>Pemisahan A dan b menyiapkan pencatatan ruas kanan pada Bab 13B dan membedakan sifat A dari pasangan A,b. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Menerapkan operasi pada semua kolom ruas kanan</h3></summary>
<p><strong>Catatan:</strong> Satu jejak operasi dapat digunakan bersama, tetapi tiap kolom ruas kanan tetap tugas tersendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun sistem dalam satu matriks diperbesar, menerapkan operasi pada semua kolom kanan, lalu membaca tiap sistem terpisah.</p>
<h4>Poin bahasan</h4>
<p>Susun [A|b₁ … bₖ]. Operasi baris berlaku pada seluruh entri baris; pivot digunakan bersama, tetapi konsistensi dan solusi diperiksa per kolom. Hasil eliminasi bukan otomatis invers A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A∈ℝᵐˣⁿ dan B=[b₁ … bₖ]∈ℝᵐˣᵏ, [A|B]=[A|b₁ … bₖ]. Operasi baris menghasilkan [EA|EB]; E menyatakan efek operasi, bukan otomatis invers A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk [A|B], pilih pivot di A, lalu terapkan setiap operasi pada seluruh matriks. Periksa kendala tiap kolom, baca solusi, dan verifikasi Axⱼ=bⱼ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan x+2y=5, 3x+y=7 serta x+2y=0, 3x+y=5. Matriks gabungan [[1, 2 | 5, 0], [3, 1 | 7, 5]]. R₂←R₂−3R₁ memberi [[1, 2 | 5, 0], [0, −5 | −8, 5]]. Kolom pertama: y=8/5, x=5−16/5=9/5. Kolom kedua: y=−1, x=2. Jadi x₁=(9/5,8/5), x₂=(2,−1); substitusi memberi ruas kanan (5,7) dan (0,5).<br />Latihan: Bentuk matriks diperbesar gabungan dan selesaikan 2x+y=7, x−y=2 serta 2x+y=1, x−y=−2. Tampilkan operasi dan verifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Operasi harus diterapkan ke seluruh baris agar sistem setara. Bagian kanan hasil reduksi bukan otomatis A⁻¹; invers memerlukan konstruksi dan syarat khusus.</p>
<h4>Keterkaitan</h4>
<p>Prosedur ini menerapkan operasi baris pada matriks diperbesar dan mengembangkan pemisahan sistem pada Bab 13A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>C. Ruas kanan kompatibel pada A singular</h3></summary>
<p><strong>Catatan:</strong> A yang sama dapat menerima satu ruas kanan dan menolak yang lain; uji tiap kolom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan konsistensi tiap ruas kanan dari baris nol hasil eliminasi dan menyatakan solusi sistem konsisten.</p>
<h4>Poin bahasan</h4>
<p>Baris [0 … 0|c], c≠0, adalah kontradiksi; [0 … 0|0] tidak menambah kendala. Ax=b konsisten tepat ketika b∈Col(A). Jika konsisten, nyatakan peubah bebas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ax=b konsisten jika ada x yang memenuhi persamaan, ekuivalen dengan b∈Col(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi [A|b] atau [A|b₁ … bₖ]; catat baris berkoefisien nol dan periksa tiap kolom. Jika muncul 0=c, c≠0, sistem tidak konsisten. Jika tidak, tentukan peubah pivot dan bebas, lalu tulis semua solusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan sistem berkoefisien 2x−y, 4x−2y untuk dua vektor ruas kanan (3, 6)ᵀ dan (2, 5)ᵀ. Matriks [[2, −1 | 3, 2], [4, −2 | 6, 5]]. R₂←R₂−2R₁ memberi [[2, −1 | 3, 2], [0, 0 | 0, 1]]. Kolom pertama konsisten: y=t, x=(3+t)/2; seluruh solusi ((3+t)/2,t), t∈ℝ. Kolom kedua memberi 0=1, jadi tidak konsisten.<br />Latihan: Untuk A dengan baris (1,3) dan (2,6), uji ruas kanan (4,8) dan (4,9). Nyatakan solusi yang ada dengan satu parameter.</p>
<h4>Batas Cakupan</h4>
<p>A singular tidak membuat semua ruas kanan tidak konsisten: sebagian berada di Col(A). Konsistensi tidak menjamin solusi tunggal.</p>
<h4>Keterkaitan</h4>
<p>Uji ini menghubungkan keanggotaan Col(A) dengan baris kontradiksi hasil eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4, §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p>
</details>

<details>
<summary><h3>D. Superposisi untuk solusi yang diketahui</h3></summary>
<p><strong>Catatan:</strong> Kombinasi solusi menghasilkan kombinasi ruas kanan yang sama; solusi untuk ruas kanan tetap belum tentu tertutup terhadap penjumlahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan linearitas untuk membangun solusi bagi kombinasi ruas kanan tanpa menganggap solusi satu ruas kanan sebagai ruang vektor.</p>
<h4>Poin bahasan</h4>
<p>Jika Au=b₁ dan Av=b₂, maka A(su+tv)=sb₁+tb₂. Hasilnya solusi bagi ruas kanan gabungan, belum tentu seluruh solusi. Untuk b tetap tak nol, penjumlahan dua solusi umumnya memberi 2b, bukan b.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk s,t∈ℝ, A(su+tv)=sAu+tAv=sb₁+tb₂.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan Au=b₁ dan Av=b₂; hitung x=su+tv dan b=sb₁+tb₂; verifikasi Ax=b. Untuk semua solusi, tambahkan ruang nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,2],[2,1]], u=(1,2), v=(2,−1). Au=(5,4), Av=(0,3). Maka w=2u−v=(0,5), dengan ruas kanan 2(5,4)−(0,3)=(10,5). Aw=(10,5), jadi w solusi.<br />Latihan: Untuk A=[[2,1],[1,3]], u=(1,0), v=(0,2), hitung b₁=Au, b₂=Av, lalu solusi bagi 3b₁−2b₂ dengan kombinasi sama pada u,v. Verifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Superposisi mengombinasikan solusi dan ruas kanannya. Untuk b tetap tak nol, himpunan solusi Ax=b umumnya bukan ruang vektor.</p>
<h4>Keterkaitan</h4>
<p>Linearitas memperluas sifat sistem homogen dan menunjukkan bahwa solusi harus dikombinasikan bersama ruas kanan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5–§1.6.</p>
</details>

<details>
<summary><h3>E. Informasi rank yang dapat dipakai ulang</h3></summary>
<p><strong>Catatan:</strong> Rank dan ruang nol ditentukan oleh A; konsistensi dan solusi khusus bergantung pada ruas kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan informasi yang bergantung pada A dari yang bergantung pada A,b, serta menentukan jumlah parameter solusi.</p>
<h4>Poin bahasan</h4>
<p>Untuk A tetap dengan rank r, ruang nol N(A) dan nullitas n−r tetap. Ax=b konsisten tepat ketika rank(A)=rank([A|b]). Jika konsisten, semua solusi xₚ+N(A), dengan n−r parameter bebas; xₚ dapat berbeda bagi tiap ruas kanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A∈ℝᵐˣⁿ, rank r memberi dim N(A)=n−r. Jika Axₚ=b, seluruh solusi ialah xₚ+N(A)={xₚ+z:z∈N(A)}. Uji rank dilakukan untuk tiap [A|bⱼ].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi A untuk mendapat rank dan peubah bebas; selesaikan Ax=0 untuk N(A); uji tiap bⱼ melalui baris akhir atau rank. Untuk bⱼ konsisten, cari xₚ,ⱼ dan tulis xₚ,ⱼ+N(A). Jangan gunakan solusi khusus lama tanpa verifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,1,0],[0,1,1],[1,2,1]]. Baris ketiga jumlah dua baris pertama, jadi rank=2, nullitas=3−2=1. Persamaan memberi x+y=b₁, y+z=b₂ dan syarat b₃=b₁+b₂. Untuk b=(2,3,5), tetapkan y=t; x=2−t, z=3−t. Semua solusi (2−t,t,3−t), t∈ℝ. Untuk b′=(1,4,6), 6≠1+4, jadi tidak konsisten. Rank dan ruang nol A tetap sama.<br />Latihan: Untuk A=[[1,0,1],[0,1,1],[1,1,2]], tentukan rank dan nullitas; uji b=(3,2,5) dan b=(3,2,6), lalu tulis solusi yang ada sebagai xₚ+N(A).</p>
<h4>Batas Cakupan</h4>
<p>Rank dan ruang nol tidak menentukan konsistensi ruas kanan baru atau solusi khususnya. Uji setiap b dan verifikasi solusi khusus.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menggabungkan bentuk solusi x=xₚ+N(A), uji kompatibilitas, dan hubungan rank-nullitas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.8–§2.9.</p>
</details>

</details>
<details>
<summary><h2>Bab 14: Model campuran dan neraca linear</h2></summary>
<p><strong>Catatan:</strong> Neraca menerjemahkan konservasi dan komposisi menjadi persamaan linear. Tetapkan arti variabel, satuan, dan syarat fisik; periksa solusi secara aljabar dan kontekstual.</p>
<details>
<summary><h3>A. Variabel besaran dan satuan dalam model</h3></summary>
<p><strong>Catatan:</strong> Tetapkan arti dan satuan sebelum memilih koefisien agar persamaan konsisten dan dapat ditafsirkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan variabel terukur, satuan konsisten, dan membedakan besaran tak diketahui dari data tetap.</p>
<h4>Poin bahasan</h4><p>Bedakan massa, volume, jumlah benda, kadar, dan massa zat; samakan satuan suku yang dijumlahkan; nyatakan kadar sebagai fraksi. Koefisien tetap hanya jika proses mempertahankannya.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x,y massa bahan (kg), c₁,c₂ fraksi massa tanpa satuan, massa zat ialah c₁x+c₂y kg. Contoh: 20%=0,20.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan variabel, satuan, target, ubah persen menjadi fraksi, lalu bentuk neraca, misalnya x+y=M kg dan c₁x+c₂y=K kg. Samakan satuan tiap suku; kadar yang berubah mungkin memerlukan model lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bahan 10% dan 40% dicampur menjadi 12 kg dengan 3 kg zat. x+y=12; 0,1x+0,4y=3. Kali persamaan kedua dengan 10: x+4y=30. Kurangi persamaan pertama: 3y=18, y=6 kg; x=12−6=6 kg. Cek: 6+6=12; 0,6+2,4=3. Jawaban: masing-masing 6 kg. Latihan: Bahan 15% dan 35% membentuk 20 kg campuran dengan 5 kg zat. Tentukan massanya dan cek neraca.</p>
<h4>Batas Cakupan</h4><p>Diandaikan kadar tetap serta tidak ada reaksi, penguapan, penyusutan, atau kehilangan; jika tidak, perluas neraca.</p>
<h4>Keterkaitan</h4><p>Variabel menjadi dasar neraca Bab 14B; penyelesaian memakai sistem linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>
<details>
<summary><h3>B. Neraca total dan neraca komponen</h3></summary>
<p><strong>Catatan:</strong> Neraca total dan komponen menyatakan informasi berbeda, tidak otomatis saling menggantikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan neraca dari informasi fisik, menyatakan satuannya, dan memakai kendala yang cukup.</p>
<h4>Poin bahasan</h4><p>Neraca total menjumlahkan massa bahan; neraca komponen menjumlahkan massa zat. Solusi tunggal perlu dua persamaan independen; substitusi memeriksa keduanya.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk x,y (kg), kadar c₁,c₂, total M kg dan zat K kg: x+y=M; c₁x+c₂y=K. Kadar campuran K/M jika M≠0.</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk dua neraca, selesaikan dengan eliminasi atau substitusi, lalu cek persamaan semula, satuan, x,y≥0. Jika kadar sama, sistem dapat bergantung atau tidak konsisten, menurut M dan K.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kadar 20% dan 60%; target 15 kg dan 6,2 kg zat. x+y=15; 0,2x+0,6y=6,2. Kali kedua dengan 5: x+3y=31. Kurangi pertama: 2y=16, y=8 kg, x=7 kg. Cek: 7+8=15; 1,4+4,8=6,2. Jawaban: 7 kg dan 8 kg. Latihan: Kadar 10% dan 50% menghasilkan 18 kg campuran dengan 5,4 kg zat. Tentukan massa dan verifikasi neraca.</p>
<h4>Batas Cakupan</h4><p>Diandaikan bahan dan komponen tidak hilang atau terbentuk. Ubah persen menjadi fraksi; kehilangan atau perubahan kadar perlu model tambahan.</p>
<h4>Keterkaitan</h4><p>Eliminasi Gauss menyelesaikan neraca; Bab 14C membahas kelayakan fisik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>
<details>
<summary><h3>C. Kelayakan fisik setelah solusi aljabar</h3></summary>
<p><strong>Catatan:</strong> Solusi persamaan belum tentu dapat diwujudkan. Massa negatif dapat menandakan target tak layak, bukan kesalahan eliminasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kebenaran aljabar dari kelayakan fisik dan mengenali kendala yang dilanggar.</p>
<h4>Poin bahasan</h4><p>Massa harus memenuhi x,y≥0; uji pula batas stok, misalnya x≤S. Ketidaklayakan fisik berbeda dari ketidakkonsistenan sistem.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi layak memenuhi persamaan dan syarat fisik; solusi tunggal pun dapat melanggar nonnegativitas atau batas stok.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan sistem, cek substitusi dan satuan, lalu uji pertidaksamaan. Laporkan terpisah konsistensi dan kelayakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kadar 15% dan 45%, target 12 kg dan 6,6 kg zat. x+y=12; 0,15x+0,45y=6,6. Kali kedua dengan 20: 3x+9y=132, jadi x+3y=44. Kurangi pertama: 2y=32, y=16 kg, x=−4 kg. Cek: −4+16=12; −0,6+7,2=6,6. Sistem konsisten, tetapi tidak layak karena x&lt;0. Kadar target 6,6/12=55%, di luar 15%–45%. Latihan: Kadar 20% dan 50% ditargetkan menghasilkan 10 kg campuran dengan 3 kg zat. Tentukan solusi aljabar dan kelayakannya.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan mencakup kendala yang dinyatakan, bukan optimasi biaya atau pencarian solusi terbaik.</p>
<h4>Keterkaitan</h4><p>Pembedaan ini dipakai pada model aliran Bab 15B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>
<details>
<summary><h3>D. Model produksi dengan tiga produk</h3></summary>
<p><strong>Catatan:</strong> Tetapkan urutan variabel dan arti koefisien: baris mewakili sumber daya, kolom produk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun dan menyelesaikan sistem tiga variabel dari kebutuhan sumber daya serta memeriksa neraca.</p>
<h4>Poin bahasan</h4><p>Gunakan urutan x₁,x₂,x₃ tetap; koefisien ialah sumber daya per unit produk. Reduksi sistem, cek satuan, dan uji terpisah apakah jumlah produk harus bulat.</p>
<h4>Definisi &amp; notasi</h4><p>Jika produk i memakai aⱼᵢ unit sumber daya j per unit, dengan bⱼ tepat terpakai, neracanya aⱼ₁x₁+aⱼ₂x₂+aⱼ₃x₃=bⱼ. Tiga sumber daya memberi tiga persamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk A x=b, x=(x₁,x₂,x₃)ᵀ. Reduksi matriks diperbesar [A | b] dengan operasi baris elementer, substitusi balik, lalu cek semua persamaan dan syarat bilangan bulat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 2x+y+z=8; x+3y+2z=11; 3x+2y+z=11. Matriks [[2,1,1 | 8],[1,3,2 | 11],[3,2,1 | 11]]. Tukar R₁↔R₂; R₂←R₂−2R₁; R₃←R₃−3R₁: [[1,3,2 | 11],[0,−5,−3 | −14],[0,−7,−5 | −22]]. R₃←5R₃−7R₂ memberi [0,0,−4 | −12], jadi z=3. −5y−9=−14 memberi y=1; x+3+6=11 memberi x=2. Cek: 4+1+3=8; 2+3+6=11; 6+2+3=11. Jawaban: (2,1,3). Latihan: Selesaikan x+2y+z=9, 2x+y+3z=13, 3x+y+2z=13; cek ketiga neraca.</p>
<h4>Batas Cakupan</h4><p>Contoh mengandaikan sumber daya tepat habis. Kapasitas maksimum umumnya berupa pertidaksamaan; biaya dan optimasi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Model memperluas neraca dua variabel dan memakai eliminasi sistem tiga variabel. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>
<details>
<summary><h3>E. Pengukuran redundan dan data bertentangan</h3></summary>
<p><strong>Catatan:</strong> Pengukuran tambahan menguji konsistensi: data redundan tak mengubah solusi, data bertentangan dapat meniadakan solusi bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan persamaan redundan dan bertentangan dengan menguji persamaan baru pada solusi lama.</p>
<h4>Poin bahasan</h4><p>Persamaan redundan dipenuhi semua solusi lama. Baris 0=0 menandakan redundansi; 0=c, c≠0, menandakan ketidakkonsistenan. Jangan membuang data bertentangan tanpa alasan pemodelan.</p>
<h4>Definisi &amp; notasi</h4><p>Jika S himpunan solusi awal, persamaan tambahan redundan bila semua anggota S memenuhinya. Sistem gabungan tidak konsisten bila tak ada solusi lama yang memenuhinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Uraikan solusi awal dan substitusikan ke persamaan baru: solusi tetap atau himpunan kosong. Dalam eliminasi, periksa [0 … 0 | 0] dan [0 … 0 | c], c≠0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: x+y=9; 0,2x+0,5y=3,3. Kali kedua dengan 10: 2x+5y=33; kurangi 2(x+y=9): 3y=15, y=5, x=4. Persamaan 3x+3y=27 dipenuhi: 12+15=27; itu tiga kali neraca total, jadi redundan. Jika ruas kanannya 28, tidak konsisten: tiga kali neraca total memberi 27. Cek awal: 4+5=9; 0,8+2,5=3,3. Latihan: Untuk x+2y=14 dan 3x−y=7, uji 4x+5y=35; lalu uji ruas kanan 36.</p>
<h4>Batas Cakupan</h4><p>Uji menentukan konsistensi persamaan tepat, bukan data mana yang benar. Data bergalat perlu metode yang memodelkan galat.</p>
<h4>Keterkaitan</h4><p>Redundansi dan konsistensi berkaitan dengan eliminasi Gauss serta rank. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>
<details>
<summary><h3>F. Mengembalikan jawaban ke pertanyaan model</h3></summary>
<p><strong>Catatan:</strong> Jawaban menyebut makna dan satuan, bukan hanya tupel angka; kaitkan hasil dengan neraca dan batas fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan solusi dalam konteks asal, memvalidasi kendala, dan menyatakan kelayakannya.</p>
<h4>Poin bahasan</h4><p>Jelaskan arti variabel dan satuan; cek neraca, nonnegativitas, dan stok; bedakan solusi tunggal, banyak, atau tidak ada. Jangan simpulkan hal di luar model.</p>
<h4>Definisi &amp; notasi</h4><p>Jawaban model menafsirkan solusi aljabar dengan satuan, pemeriksaan kendala, dan status kelayakan. (x,y)=(5,5), misalnya, berarti 5 kg masing-masing dan harus diuji terhadap target.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis nilai dan satuan, hitung ulang ruas kiri semua persamaan, uji syarat fisik, lalu simpulkan sesuai pertanyaan dan asumsi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kadar 30% dan 70%, target 11 kg campuran dan 5,5 kg zat. x+y=11; 0,3x+0,7y=5,5. Kali kedua dengan 10: 3x+7y=55; kurangi 3(x+y=11): 4y=22, y=5,5 kg dan x=5,5 kg. Cek: total 11 kg; zat 1,65+3,85=5,5 kg. Jawaban: gunakan 5,5 kg masing-masing; target terpenuhi dan massa nonnegatif. Latihan: Kadar 25% dan 65% membentuk 16 kg campuran dengan 7,2 kg zat. Tentukan massa, simpulkan dengan satuan, dan cek neraca.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan dibatasi variabel, data, dan asumsi; biaya, mutu lain, ketidakpastian, dan perubahan bahan tidak otomatis tercakup.</p>
<h4>Keterkaitan</h4><p>Pelaporan menggabungkan verifikasi solusi dan kelayakan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Aliran jaringan dan persamaan simpul</h2></summary>
<p><strong>Catatan:</strong> Hukum konservasi pada simpul membentuk sistem linear. Redundansi, variabel bebas, dan solusi homogen menjelaskan kebebasan pembagian serta sirkulasi aliran.</p>
<details>
<summary><h3>A. Arah aliran dan konvensi tanda</h3></summary>
<p><strong>Catatan:</strong> Tetapkan orientasi sebelum menulis neraca. Aliran negatif berlawanan arah aktual, bukan kesalahan aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan orientasi sisi, menyusun neraca konsisten, dan menafsirkan tanda serta syarat fisik aliran.</p>
<h4>Poin bahasan</h4><p>Orientasi sisi adalah acuan, bukan klaim arah aktual. Tandai suplai dan permintaan menurut konvensi. Aliran negatif berlawanan orientasi; nonnegativitas adalah pembatas tambahan, bukan bagian otomatis persamaan linear.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk sisi berarah i, fᵢ positif searah orientasi. Pada simpul v, bᵥ adalah suplai bersih: bᵥ&gt;0 berarti masuk dari luar dan bᵥ&lt;0 berarti permintaan. Dengan tanda + untuk sisi masuk dan − untuk sisi keluar, neraca: jumlah masuk − jumlah keluar + bᵥ = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar simpul dan orientasi; tetapkan variabel serta satuan; catat sisi masuk, keluar, dan bᵥ; tulis Σᵢ masuk v fᵢ − Σᵢ keluar v fᵢ + bᵥ = 0, lalu susun Af = −b. Jika aliran wajib searah orientasi, periksa fᵢ≥0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Suplai luar 12 dan aliran masuk 4 diimbangi aliran keluar x dan y. Neraca 12+4=x+y, jadi x+y=16. Matriks diperbesar [[1,1] | 16] memberi x=16−y. Verifikasi: total masuk dan keluar 16; jika keduanya nonnegatif, 0≤y≤16. Latihan: Suplai luar 9 dan aliran masuk 3 diimbangi p dan q. Tuliskan neraca dan semua solusi dengan satu parameter.</p>
<h4>Batas Cakupan</h4><p>Model keadaan tunak ini tidak mencakup perubahan simpanan, kehilangan, atau reaksi. Periksa fᵢ≥0 terpisah jika aliran hanya boleh searah orientasi.</p>
<h4>Keterkaitan</h4><p>Neraca menerapkan konservasi dan menyediakan persamaan simpul bagi sistem linear serta eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>
<details>
<summary><h3>B. Dua jalur paralel dan satu parameter</h3></summary>
<p><strong>Catatan:</strong> Konservasi menentukan jumlah aliran paralel, belum tentu pembagiannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memparameterkan aliran paralel, membedakan total dari pembagian, dan menerapkan batas fisik.</p>
<h4>Poin bahasan</h4><p>Satu persamaan dengan dua variabel dapat menyisakan satu derajat kebebasan. Parameter menyatakan pembagian, bukan ketidakpastian total. Nonnegativitas membatasinya; informasi tambahan diperlukan untuk menentukan satu pembagian.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk aliran x,y dengan total suplai S, x+y=S. Dengan x=t, semua solusi (x,y)=(t,S−t). Jika S≥0 dan keduanya nonnegatif, 0≤t≤S.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis x+y=S dan matriks diperbesar [[1,1] | S]. Tetapkan x=t, peroleh y=S−t, lalu untuk S≥0 terapkan 0≤t≤S. Periksa dengan menjumlahkan aliran.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Suplai 18 memberi x+y=18 dan matriks diperbesar [[1,1] | 18]. Tetapkan x=t; maka (x,y)=(t,18−t), dengan 0≤t≤18 agar x,y≥0. Untuk t=5 diperoleh (5,13); untuk t=11, (11,7). Verifikasi: kedua pasangan berjumlah 18 dan komponennya nonnegatif. Latihan: Suplai 23 dibagi ke u dan v. Nyatakan solusi dengan satu parameter dan tentukan interval nonnegativitasnya.</p>
<h4>Batas Cakupan</h4><p>Konservasi saja tidak menentukan pembagian aktual atau terbaik. Kapasitas, hubungan tekanan-aliran, atau fungsi tujuan memberi informasi tambahan; optimasi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Parameterisasi menerapkan variabel bebas dan solusi umum; himpunan solusi persamaan dapat lebih luas daripada aliran layak secara fisik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>
<details>
<summary><h3>C. Neraca simpul yang redundan</h3></summary>
<p><strong>Catatan:</strong> Penjumlahan neraca menghapus aliran internal karena tiap aliran muncul sekali dengan tanda positif dan sekali negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pembatalan aliran internal, mengenali redundansi melalui eliminasi, dan membedakannya dari ketidakmungkinan.</p>
<h4>Poin bahasan</h4><p>Kolom sisi internal pada matriks insidensi memiliki +1 dan −1; jumlah baris matriks nol, sehingga jumlah suplai bersih harus nol. Baris [0 … 0 | 0] menunjukkan persamaan redundan; polanya bergantung pada jaringan.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam matriks insidensi A, setiap sisi internal menghubungkan dua simpul dengan tanda berlawanan, sehingga jumlah baris A adalah vektor nol. Untuk Af=b, syarat perlu konsistensi ialah jumlah komponen b nol. Persamaan redundan merupakan kombinasi linear persamaan lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis neraca tiap simpul dengan konvensi sama; jumlahkan agar aliran internal terhapus; periksa jumlah suplai bersih; eliminasi matriks diperbesar. Baris [0 … 0 | 0] berarti redundansi, sedangkan [0 … 0 | c], c≠0, berarti konflik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rantai tiga simpul memiliki suplai 8 di simpul pertama dan permintaan 8 di simpul ketiga. Untuk x,y, neracanya x=8, y−x=0, −y=−8. Matriks diperbesar [[1, 0 | 8], [−1, 1 | 0], [0, −1 | −8]]. Lakukan R₂←R₂+R₁, lalu R₃←R₃+R₂: [[1, 0 | 8], [0, 1 | 8], [0, 0 | 0]]. Jadi x=y=8 dan baris ketiga redundan. Verifikasi: y−x=0 dan −y=−8. Latihan: Rantai tiga simpul memiliki suplai 15 di simpul pertama dan permintaan 15 di simpul ketiga. Tuliskan neraca untuk a,b dan identifikasi persamaan redundan dengan eliminasi.</p>
<h4>Batas Cakupan</h4><p>Pembatalan berlaku jika sisi internal tercatat pada kedua ujung dengan tanda berlawanan. Jumlah persamaan redundan bergantung pada struktur jaringan dan susunan model.</p>
<h4>Keterkaitan</h4><p>Analisis ini menghubungkan kombinasi linear baris, rank, dan redundansi serta membantu memilih neraca independen. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §1.6.</p>
</details>
<details>
<summary><h3>D. Ketidakseimbangan suplai sebagai sertifikat konflik</h3></summary>
<p><strong>Catatan:</strong> Jumlah neraca dapat membuktikan ketidakmungkinan tanpa menghitung aliran. Ketidakseimbangan suplai bersih menjadi sertifikat konflik bagi model keadaan tunak tanpa penyimpanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi ketidakmungkinan dari suplai bersih, menghubungkannya dengan eliminasi Gauss, dan membatasi kesimpulan sesuai asumsi model.</p>
<h4>Poin bahasan</h4><p>Suplai bersih positif menambah besaran; permintaan bernilai negatif. Konservasi keadaan tunak menuntut jumlahnya nol. Penjumlahan neraca menghapus aliran internal; baris [0 … 0 | c], c≠0, membuktikan ketidakkonsistenan. Penyimpanan, kehilangan, atau sumber terlewat harus dimodelkan.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan bᵥ positif untuk suplai dan negatif untuk permintaan, syarat perlu konsistensi tanpa penyimpanan atau kehilangan ialah Σᵥbᵥ=0. Jika tidak, neraca gabungan berkontradiksi dan eliminasi menghasilkan [0 … 0 | c], c≠0.</p>
<h4>Rumus &amp; prosedur</h4><p>Beri tanda konsisten; susun Af=b; jumlahkan neraca. Jika Σᵥbᵥ≠0, model tidak memiliki solusi. Eliminasi menampilkan kontradiksi sebagai 0=c, c≠0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sumber memasok 11 dan tujuan meminta 13; x mengalir dari sumber ke tujuan. Neracanya x=11 dan −x=−13, dengan matriks diperbesar [[1 | 11], [−1 | −13]]. Operasi R₂←R₂+R₁ memberi [[1 | 11], [0 | −2]], yakni 0=−2. Jadi sistem tidak konsisten. Pemeriksaan global: 11−13=−2≠0. Latihan: Model tunak tanpa penyimpanan memiliki suplai 17 dan permintaan 20. Jelaskan konflik dengan menjumlahkan neraca dan nyatakan baris kontradiksi setelah eliminasi.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan berlaku jika semua suplai, permintaan, kehilangan, dan pertukaran lingkungan telah dimasukkan. Perubahan simpanan harus tercantum; ketidakseimbangan dapat menandakan model tidak lengkap.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini menggunakan kombinasi persamaan dan baris eselon sebagai sertifikat konflik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.3, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.6.</p>
</details>
<details>
<summary><h3>E. Siklus dan keluarga aliran</h3></summary>
<p><strong>Catatan:</strong> Menambahkan aliran sama pada tiap sisi siklus searah mempertahankan neraca simpul. Kebebasan ini merupakan solusi homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan sirkulasi dengan solusi homogen, menyatakan solusi umum sebagai solusi partikular ditambah solusi homogen, dan mengenali batas fisik parameter.</p>
<h4>Poin bahasan</h4><p>Tambahan aliran sama pada siklus searah menyeimbangkan aliran masuk dan keluar di tiap simpul. Vektor tambahan berada di ruang nol matriks insidensi. Jika f₀ solusi partikular, semua solusi f=f₀+z dengan Az=0. Siklus independen dapat memberi beberapa parameter; nonnegativitas dapat membatasinya.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Af=b, solusi homogen z memenuhi Az=0. Pada siklus berarah, z sama pada sisi siklus dan nol pada sisi lain. Jika Af₀=b, maka f₀+z juga solusi; z mengubah aliran tanpa mengubah neraca simpul.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan orientasi dan A; selesaikan Az=0; eliminasi dan parameterkan solusi homogen; tulis f=f₀+z bila solusi partikular ada; verifikasi Az=0 dan, bila perlu, f≥0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tiga sisi membentuk siklus berarah dengan aliran x₁,x₂,x₃. Neracanya x₁−x₃=0, −x₁+x₂=0, −x₂+x₃=0. Matriks diperbesar [[1, 0, −1 | 0], [−1, 1, 0 | 0], [0, −1, 1 | 0]]. Lakukan R₂←R₂+R₁ dan R₃←R₃+R₂: [[1, 0, −1 | 0], [0, 1, −1 | 0], [0, 0, 0 | 0]]. Maka x₁=x₂=x₃=t. Verifikasi: di tiap simpul aliran masuk sama dengan aliran keluar; untuk nonnegativitas t≥0. Latihan: Empat sisi searah membentuk siklus tanpa suplai luar. Tuliskan sistem homogen dan keluarga solusi dengan satu parameter.</p>
<h4>Batas Cakupan</h4><p>Pembahasan berfokus pada siklus kecil dan ruang nol; kapasitas, dinamika, optimasi, dan teori graf lengkap tidak dibahas. Banyak parameter jaringan umum ditentukan hubungan linear, bukan sekadar jumlah sisi.</p>
<h4>Keterkaitan</h4><p>Sirkulasi merupakan arah homogen; seluruh solusi diperoleh dengan menambahkan elemen ruang nol pada solusi partikular. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §1.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Interpolasi sebagai pencarian koefisien linear</h2></summary>
<p><strong>Catatan:</strong> Interpolasi linear terhadap koefisien yang dicari, walau memuat pangkat input. Input berulang, terlalu sedikit, atau berlebih memengaruhi konsistensi dan keunikan.</p>

<details>
<summary><h3>A. Koefisien polinomial sebagai variabel</h3></summary>
<p><strong>Catatan:</strong> Input adalah data tetap. Setelah disubstitusikan, pangkatnya menjadi konstanta sehingga persamaan linear terhadap koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah data fungsi menjadi sistem linear dalam koefisien; menjelaskan mengapa t² tidak membuat sistem nonlinear terhadap koefisien.</p>
<h4>Poin bahasan</h4>
<p>Untuk p(t)=a+bt+ct², variabelnya a,b,c. Input tetap tᵢ memberi a+btᵢ+ctᵢ²=yᵢ dan baris koefisien (1,tᵢ,tᵢ²). Banyak data menentukan banyak persamaan, bukan otomatis konsistensi atau solusi tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk a,b,c∈ℝ dan data (tᵢ,yᵢ), p(tᵢ)=yᵢ. Dengan n data, A x=y, x=(a,b,c)ᵀ, dan baris ke-i A adalah (1,tᵢ,tᵢ²).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan model dan koefisien; hitung tᵢ² sebagai konstanta; susun a+btᵢ+ctᵢ²=yᵢ; bentuk A x=y; eliminasi baris dan periksa data asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Cari p(t)=a+bt+ct² jika p(0)=2, p(1)=5, p(3)=23. Persamaan: a=2, a+b+c=5, a+3b+9c=23. Matriks diperbesar [1 0 0 | 2; 1 1 1 | 5; 1 3 9 | 23]. R₂←R₂−R₁, R₃←R₃−R₁, lalu R₃←R₃−3R₂ memberi [1 0 0 | 2; 0 1 1 | 3; 0 0 6 | 12]. Jadi a=2, c=2, b=1; p(t)=2+t+2t². Cek: p(0)=2, p(1)=5, p(3)=23. Latihan: Susun dan selesaikan sistem untuk p(−1)=4, p(1)=2, p(2)=11.</p>
<h4>Batas Cakupan</h4>
<p>Input t bukan variabel solusi. “Derajat paling tinggi dua” mengizinkan c=0, sehingga polinomial dapat berderajat satu atau nol.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan sistem linear pada koefisien, serta menyiapkan eliminasi dan analisis konsistensi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.6.</p>
</details>

<details>
<summary><h3>B. Menentukan polinomial derajat paling tinggi dua</h3></summary>
<p><strong>Catatan:</strong> Substitusi koefisien ke seluruh input asal memastikan polinomial memenuhi data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan sistem koefisien dengan eliminasi, membaca koefisien, dan memverifikasi polinomial terhadap data.</p>
<h4>Poin bahasan</h4>
<p>Tetapkan urutan variabel, misalnya (a,b,c), agar kolom tetap bermakna. Eliminasi baris elementer mempertahankan solusi. Tiga input berbeda memberi tiga persamaan, tetapi keunikan ditentukan oleh sistem. Uji p(tᵢ)=yᵢ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk p(t)=a+bt+ct², x=(a,b,c)ᵀ dan A x=y, dengan baris A berupa (1,tᵢ,tᵢ²). Sistem konsisten dengan solusi tunggal jika tepat satu vektor koefisien memenuhi data; variabel bebas berarti lebih dari satu solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis persamaan dalam urutan a,b,c; bentuk [A | y]; eliminasi ke bentuk eselon atau RREF; baca koefisien atau substitusi balik; susun p(t) dan verifikasi tiap data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan p jika p(−1)=4, p(0)=1, p(2)=7. Persamaan: a−b+c=4, a=1, a+2b+4c=7. Matriks [1 0 0 | 1; 1 −1 1 | 4; 1 2 4 | 7]. Kurangi R₁ dari R₂ dan R₃, lalu R₃←R₃+2R₂: [1 0 0 | 1; 0 −1 1 | 3; 0 0 6 | 12]. Jadi c=2, b=−1, a=1, sehingga p(t)=1−t+2t². Cek: p(−1)=4, p(0)=1, p(2)=7. Latihan: Tentukan p untuk p(−2)=9, p(1)=3, p(3)=11; gunakan urutan (a,b,c) dan verifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Gunakan eliminasi dan substitusi, bukan rumus determinan Vandermonde. Keberadaan dan keunikan ditentukan oleh sistem.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan eliminasi koefisien dan menyiapkan analisis variabel bebas serta data tambahan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.6.</p>
</details>

<details>
<summary><h3>C. Titik berulang dengan nilai sama atau berbeda</h3></summary>
<p><strong>Catatan:</strong> Input berulang dengan keluaran sama memberi kendala redundan; keluaran berbeda membuat sistem tidak konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali kendala redundan dan ketidakkonsistenan melalui baris nol atau kontradiksi hasil eliminasi.</p>
<h4>Poin bahasan</h4>
<p>Input t₀ yang sama menghasilkan ruas kiri sama. Keluaran sama mengulang kendala; keluaran berbeda menghasilkan 0=k, k≠0. Kendala redundan tidak menambah informasi independen dan bukan input baru.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kendala p(t₀)=u dan p(t₀)=v kompatibel jika dan hanya jika u=v. Pengurangan persamaannya memberi 0=u−v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan input, lalu keluarannya. Keluaran sama berarti redundan; berbeda berarti ketidakkonsistenan. Pada matriks diperbesar, kontradiksi berupa [0 0 0 | k], k≠0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: p(2)=5 dan p(2)=5 memberi dua persamaan a+2b+4c=5. Matriks [1 2 4 | 5; 1 2 4 | 5]; R₂←R₂−R₁ memberi [1 2 4 | 5; 0 0 0 | 0], jadi data kedua redundan. Jika data kedua p(2)=6, pengurangan memberi 0=1 atau baris [0 0 0 | 1], sehingga sistem tidak konsisten. Latihan: Klasifikasikan pasangan p(−3)=8, p(−3)=8 dan p(−3)=8, p(−3)=10.</p>
<h4>Batas Cakupan</h4>
<p>Data berulang bukan input independen; fokusnya kompatibilitas keluaran pada input sama.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan redundansi dan konsistensi dengan baris identitas serta kontradiksi dalam eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.6.</p>
</details>

<details>
<summary><h3>D. Terlalu sedikit titik untuk koefisien</h3></summary>
<p><strong>Catatan:</strong> Jika kendala independen belum cukup menentukan semua koefisien, sistem dapat memiliki keluarga solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali variabel bebas, menyatakan semua solusi dengan parameter, dan menuliskan keluarga polinomial yang memenuhi data.</p>
<h4>Poin bahasan</h4>
<p>Model memiliki tiga koefisien, tetapi jumlah persamaan saja tidak menentukan variabel bebas karena persamaan dapat bergantung. Parameterisasi harus mencakup seluruh solusi dan tiap anggotanya memenuhi data.</p>
<h4>Definisi &amp; notasi</h4>
<p>Variabel bebas berada pada kolom tanpa pivot setelah eliminasi. Namai parameter s∈ℝ dan nyatakan variabel pivot sebagai fungsi s. Data p(−2)=4 dan p(1)=7 memberi dua kendala untuk tiga koefisien.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk A(a,b,c)ᵀ=y; eliminasi; identifikasi kolom pivot dan bebas; beri parameter pada variabel bebas; nyatakan variabel pivot; substitusikan ke p(t) dan periksa data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Cari semua p(t)=a+bt+ct² dengan p(−2)=4 dan p(1)=7. Persamaan a−2b+4c=4 dan a+b+c=7 memberi matriks [1 −2 4 | 4; 1 1 1 | 7]. R₂←R₂−R₁ memberi [1 −2 4 | 4; 0 3 −3 | 3]. Maka b−c=1, b=1+c, dan a=6−2c. Ambil c=s∈ℝ: p(t)=6−2s+(1+s)t+st². Cek: p(−2)=4 dan p(1)=7 untuk setiap s. Latihan: Tuliskan semua polinomial derajat paling tinggi dua yang memenuhi p(−1)=2 dan p(2)=8 dengan parameter bebas, lalu verifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Jangan menyatakan solusi tunggal jika masih ada parameter bebas. Cakupan terbatas pada parameterisasi sistem interpolasi kuadrat.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan variabel bebas dengan seluruh solusi dan menyiapkan pengujian data tambahan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.6.</p>
</details>

<details>
<summary><h3>E. Data tambahan yang menguji model derajat</h3></summary>
<p><strong>Catatan:</strong> Data tambahan menguji model berderajat paling tinggi dua. Ketidakcocokan menolak model itu untuk seluruh data, bukan menentukan pengganti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji data tambahan terhadap polinomial kandidat dan membedakan kecocokan dari ketidakcocokan.</p>
<h4>Poin bahasan</h4>
<p>Tiga data belum tentu cocok dengan data lain. Hitung prediksi kandidat; jika sama dengan keluaran tambahan, data cocok. Jika tiga data awal menentukan kandidat tunggal dan prediksi berbeda, tak ada polinomial dalam model yang memenuhi semua data.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kandidat p(t)=a+bt+ct² dan data tambahan (t₄,y₄), cocok jika p(t₄)=y₄; jika p(t₄)≠y₄, kandidat tidak memenuhi seluruh data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan data awal dan tentukan apakah kandidat tunggal; hitung p(t₄); bandingkan dengan y₄; simpulkan konsistensi atau ketidakkonsistenan. Ulangi untuk tiap data tambahan tanpa mengubah model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Data p(0)=2, p(1)=0, p(2)=0 memberi a=2, b+c=−2, 2b+4c=−2. Kurangi dua kali persamaan b+c=−2 dari persamaan terakhir: 2c=2, jadi c=1, b=−3. Kandidat p(t)=2−3t+t². Prediksi p(4)=2−12+16=6. Maka p(4)=6 cocok, sedangkan p(4)=7 tidak cocok karena menuntut 6=7. Karena tiga data awal menentukan kandidat tunggal, pada kasus kedua tidak ada polinomial derajat paling tinggi dua yang memenuhi keempat data. Latihan: Uji konsistensi p(−2)=3, p(0)=−1, p(1)=0, p(3)=14 dengan menyelesaikan tiga data pertama lalu menguji data keempat.</p>
<h4>Batas Cakupan</h4>
<p>Model tidak dinaikkan derajatnya atau diganti dengan regresi. Perubahan model adalah masalah baru yang harus dinyatakan eksplisit.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan sistem koefisien dan memperluas pemeriksaan konsistensi ke data yang tidak dipakai membentuk kandidat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.6.</p>
</details>
</details>
<details><summary><h2>Bab 17: Hitungan eksak, pembulatan, dan residu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan hitungan eksak dari data atau hasil hampiran, menjaga makna angka selama eliminasi, menafsirkan residu, dan mengenali sistem tanpa solusi eksak. Ini bukan analisis numerik tentang galat pembulatan, kestabilan, atau toleransi.</p>
<details><summary><h3>A. Pecahan rasional dan persamaan eksak</h3></summary>
<p><strong>Catatan:</strong> Tetapkan apakah angka eksak atau hampiran sebelum menghitung. Desimal berhingga dapat bermakna eksak atau hampiran.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan eliminasi dengan pecahan rasional, membedakan nilai eksak dari hampiran, dan memeriksa hasil dengan substitusi.</p>
<h4>Poin bahasan</h4><p>Bilangan rasional berbentuk p/q, p,q∈ℤ, q≠0; sederhanakan dengan membagi faktor persekutuan terbesar. Desimal 0,5 dapat tepat sama dengan 1/2. Jika eksak, 0,333=333/1000, bukan 1/3; selisihnya 1/3000. Pembulatan di tengah eliminasi dapat mengubah koefisien, solusi, atau residu.</p>
<h4>Definisi &amp; notasi</h4><p>Bilangan rasional eksak ditulis p/q, p,q∈ℤ, q≠0. 1/3 menyatakan nilai tepat; 0,333 menyatakan 333/1000 bila eksak, atau hampiran 1/3 bila dinyatakan demikian.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan status data; pertahankan pecahan dalam operasi baris, misalnya Rᵢ←Rᵢ−cRⱼ; sederhanakan dan substitusikan hasil ke persamaan awal. Bulatkan hanya di akhir jika diminta, dengan aturan yang dinyatakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Selesaikan 2x+y=1 dan x−y=1/3. Matriks diperbesar [2, 1 | 1; 1, −1 | 1/3]. Tukar baris, lalu R₂←R₂−2R₁: [1, −1 | 1/3; 0, 3 | 1/3]. Jadi y=1/9 dan x=1/3+y=4/9. Jawaban: (x,y)=(4/9,1/9); pemeriksaan memberi 2x+y=1 dan x−y=1/3.<br>Latihan: Selesaikan eksak 3u−v=2 dan u+2v=1/2; verifikasi keduanya.</p>
<h4>Batas Cakupan</h4><p>Dibahas aritmetika eksak dan bedanya dari hampiran, bukan semua galat pembulatan komputasi. Desimal berhingga tidak otomatis hampiran; maknanya bergantung konteks.</p>
<h4>Keterkaitan</h4><p>Operasi baris dan pemeriksaan solusi menjadi dasar menafsirkan residu pada B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>
<details><summary><h3>B. Residu bukan galat solusi</h3></summary>
<p><strong>Catatan:</strong> Residu berada di ruang persamaan, galat di ruang variabel; kecilnya salah satu tidak otomatis menjamin kecilnya yang lain.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung residu kandidat, membedakannya dari galat solusi, dan menjelaskan perbedaannya.</p>
<h4>Poin bahasan</h4><p>Untuk Ax=b dan kandidat x̂, residu r=Ax̂−b. Jika solusi eksak x diketahui, galat e=x̂−x. Untuk A berukuran m×n, r∈ℝᵐ dan e∈ℝⁿ. Residu mengukur ketidakcocokan persamaan, galat mengukur perbedaan solusi; besar-kecil residu perlu ditafsirkan menurut skala data.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A∈ℝᵐˣⁿ, b∈ℝᵐ, x̂∈ℝⁿ, maka r=Ax̂−b∈ℝᵐ. Bila Ax=b, r=A(x̂−x)=Ae, dengan e=x̂−x∈ℝⁿ. Keduanya dapat berdimensi berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung y=Ax̂, lalu r=y−b. Jika x tersedia, hitung e=x̂−x secara terpisah. Laporkan komponen atau norma yang dipakai; jangan simpulkan besar galat dari residu saja tanpa informasi A dan skalanya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[2, 1], [1, 1]], b=[5; 3], x=[2; 1], x̂=[2; 0,8]. Ax̂=[4,8; 2,8], sehingga r=[−0,2; −0,2] dan e=[0; −0,2]. Pemeriksaan: Ae=r.<br>Latihan: Untuk A=[[1, 2], [3, −1]], b=[4; 2], x=[8/7; 10/7], x̂=[1; 1,5], hitung r dan e, lalu periksa r=Ae.</p>
<h4>Batas Cakupan</h4><p>Dibedakan residu dan galat, bukan dikembangkan analisis bilangan kondisi yang menghubungkan keduanya. Residu kecil ditafsirkan menurut skala persamaan dan konteks pengukuran.</p>
<h4>Keterkaitan</h4><p>Ax−b berkaitan dengan perkalian matriks-vektor dan pemeriksaan solusi; ini menjadi dasar membedakan solusi eksak dan pendekatan pada E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.3, §11.1–§11.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.5.</p>
</details>
<details><summary><h3>C. Pivot kecil dan kebutuhan pertukaran numerik</h3></summary>
<p><strong>Catatan:</strong> Dalam hitungan eksak, pivot tak nol dapat dipakai. Pada data hampiran, membagi dengan pivot sangat kecil dapat memperbesar dampak pembulatan; pertukaran baris dapat membantu tanpa mengubah solusi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan pivot kecil dari nol dan menjelaskan pertukaran baris pada hitungan hampiran.</p>
<h4>Poin bahasan</h4><p>Pivot tak nol sah dalam eliminasi eksak; pivot nol memerlukan baris lain jika tersedia. Pivot kecil bukan bukti singularitas, tetapi pembagian dengannya dapat menghasilkan pengali besar dan memperkuat pembulatan. Pertukaran baris mempertahankan solusi; pemilihan pivot numerik mempertimbangkan ukuran relatif elemen kolom.</p>
<h4>Definisi &amp; notasi</h4><p>Pivot adalah elemen utama untuk meniadakan elemen lain dalam kolomnya. “Kecil” berarti kecil relatif terhadap skala terkait, tanpa ambang universal. Pivot nol tak dapat menjadi pembagi; pivot kecil tetap dapat dipakai eksak.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika aₖₖ=0, tukar baris k dengan baris yang memiliki elemen tak nol pada kolom itu, jika ada. Jika relatif kecil, pertimbangkan pertukaran. Setelah memilih pivot, hitung mᵢ=aᵢₖ/aₖₖ dan lakukan Rᵢ←Rᵢ−mᵢRₖ. Jangan simpulkan singularitas hanya dari nilai kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Selesaikan 0,002x+y=1 dan x+2y=4. Matriks diperbesar [[1/500, 1 | 1], [1, 2 | 4]]. Tanpa pertukaran, m=1/0,002=500; R₂←R₂−500R₁ memberi [0,002, 1 | 1; 0, −498 | −496]. Jadi y=248/249 dan x=500/249. Dengan pertukaran: [1, 2 | 4; 0,002, 1 | 1] → [1, 2 | 4; 0, 0,996 | 0,992], menghasilkan y=248/249 dan x=500/249. Jawaban sama; pertukaran menghindari pengali 500 pada langkah awal.<br>Latihan: Untuk 0,004u+v=1 dan u−v=2, eliminasi dengan dan tanpa pertukaran; bandingkan pengali dan solusi.</p>
<h4>Batas Cakupan</h4><p>Diberi alasan dasar pertukaran baris, bukan analisis kestabilan menyeluruh atau algoritme perangkat lunak. Penilaian pivot kecil bergantung pada skala dan ketelitian data.</p>
<h4>Keterkaitan</h4><p>Pertukaran baris adalah operasi baris elementer yang mempertahankan solusi. Pemilihan pivot numerik berbeda dari struktur pivot dalam eliminasi eksak. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2, §11.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §2.3.</p>
</details>
<details><summary><h3>D. Data hampir redundan berbeda dari data identik</h3></summary>
<p><strong>Catatan:</strong> Dalam sistem eksak, setiap selisih tak nol tetap berarti. Menyamakan dua data memerlukan informasi ketidakpastian atau aturan toleransi yang dinyatakan terpisah.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan persamaan redundan eksak dari yang hampir kelipatan, serta memahami bahwa perubahan koefisien dapat mengubah solusi.</p>
<h4>Poin bahasan</h4><p>Persamaan redundan bila satu merupakan kelipatan tepat yang lain, termasuk ruas kanan. Koefisien hampir sebanding tidak membuat persamaan identik. Pengurangan baris menampilkan selisih; selisih eksak tak nol tidak boleh dibuang karena kecil. Penggabungan data ukur memerlukan aturan dan ketidakpastian.</p>
<h4>Definisi &amp; notasi</h4><p>Baris aᵀx=c dan dᵀx=f redundan bila ada λ sehingga d=λa dan f=λc. Kedekatan d dengan λa bukan kesamaan eksak; rank ditentukan oleh hubungan linear tepat antarbaris.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun matriks diperbesar [A|b], uji apakah seluruh baris termasuk ruas kanan merupakan kelipatan tepat. Untuk baris hampir sebanding, kalikan dengan faktor sesuai lalu kurangkan. Pertahankan selisih tak nol secara eksak; untuk data ukur nyatakan ketidakpastian atau toleransi sebelum mengabaikannya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Selesaikan x+z=3 dan 2x+2,002z=6,004. Matriks diperbesar [1, 1 | 3; 2, 2,002 | 6,004]. R₂←R₂−2R₁ memberi [1, 1 | 3; 0, 0,002 | 0,004], sehingga z=2, x=1. Jawaban: (x,z)=(1,2). Baris kedua bukan dua kali baris pertama karena selisih koefisien 0,002 tak nol.<br>Latihan: Uji apakah 3p−q=5 dan 6p−2,004q=10,006 redundan eksak; kurangkan kelipatan yang sesuai dan tentukan solusi.</p>
<h4>Batas Cakupan</h4><p>Dibedakan kesamaan eksak dari kedekatan numerik, tanpa menetapkan toleransi data ukur. Nyatakan ketidakpastian sebelum menggabungkan persamaan atau mengabaikan selisih.</p>
<h4>Keterkaitan</h4><p>Hubungan tepat antarbaris berkaitan dengan operasi baris, pivot, dan rank. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §11.1–§11.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §2.3.</p>
</details>
<details><summary><h3>E. Ketidakcocokan data dan batas solusi eksak</h3></summary>
<p><strong>Catatan:</strong> Mengganti solusi eksak dengan pencarian pendekatan berarti merumuskan masalah berbeda. Nilai kompromi bukan solusi sistem semula tanpa perubahan tujuan yang dinyatakan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji konsistensi, menyatakan ketiadaan solusi eksak, dan membedakannya dari pendekatan yang memerlukan tujuan tambahan.</p>
<h4>Poin bahasan</h4><p>Sistem konsisten jika ada x yang memenuhi Ax=b. Baris [0 … 0 | c], c≠0, menunjukkan kontradiksi. Data bising dapat tak punya solusi bersama secara eksak. Pendekatan memerlukan kriteria, misalnya norma residu yang diminimalkan; nilai kompromi bukan solusi eksak. Keadaan tanpa solusi bersama disebut ketidakkonsistenan.</p>
<h4>Definisi &amp; notasi</h4><p>Ax=b konsisten bila ada x yang memenuhi semua persamaan. Untuk x̂, r=Ax̂−b. Masalah pendekatan dapat meminimalkan ‖Ax̂−b‖₂; hasilnya belum tentu memenuhi Ax̂=b.</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk [A|b] dan eliminasi. Baris [0 … 0 | c], c≠0, berarti sistem tak konsisten. Jika tidak muncul, tentukan solusi atau keluarga solusi dari variabel pivot dan bebas. Untuk pendekatan, nyatakan fungsi tujuan serta ukuran residu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Uji x+y=2 dan x+y=2,3. Matriks diperbesar [1, 1 | 2; 1, 1 | 2,3]. R₂←R₂−R₁ memberi [1, 1 | 2; 0, 0 | 0,3], yaitu 0=0,3. Jadi tak ada solusi eksak; x=y=1 memenuhi persamaan pertama, bukan kedua.<br>Latihan: Uji konsistensi 2a−b=1, 4a−2b=2, 6a−3b=3,5 dengan eliminasi. Tunjukkan kontradiksi jika ada dan jelaskan perlunya tujuan tambahan untuk nilai kompromi.</p>
<h4>Batas Cakupan</h4><p>Dibahas konsistensi dan beda solusi eksak dengan pendekatan. Kuadrat terkecil, proyeksi, dan pemilihan tujuan untuk data bising memerlukan pembahasan tersendiri.</p>
<h4>Keterkaitan</h4><p>Baris kontradiksi dalam matriks diperbesar berkaitan dengan eliminasi dan ruang kolom; beda solusi eksak dan pendekatan melanjutkan pembahasan residu pada B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.3, §11.1–§11.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.5.</p>
</details>
</details>
<details><summary><h2>Bab 18: Diagnosis eliminasi dan kelengkapan jawaban</h2></summary>
<p><strong>Catatan:</strong> Audit jejak kerja yang memuat kesalahan: temukan langkah pertama yang tidak sah, bedakan solusi benar dari jawaban lengkap, lalu perbaiki klaimnya.</p>
<details><summary><h3>A. Operasi baris yang kehilangan konstanta</h3></summary>
<p><strong>Catatan:</strong> Operasi baris berlaku pada seluruh entri, termasuk ruas kanan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan operasi pertama yang keliru, menjelaskan peran konstanta, dan memperbaiki hasil tanpa mengubah sistem.</p>
<h4>Poin bahasan</h4><p>Matriks diperbesar mewakili seluruh persamaan. Kesalahan pada kolom konstanta dapat mengubah himpunan solusi; koreksi operasi pertama yang salah, lanjutkan eliminasi, lalu uji hasil pada sistem awal.</p>
<h4>Definisi &amp; notasi</h4><p>Ax = b, dengan matriks diperbesar [A | b]. Operasi Rᵢ ← Rᵢ + cRⱼ berlaku pada setiap entri baris i, termasuk konstanta.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa setiap entri: rᵢₖ baru = rᵢₖ lama + c rⱼₖ. Koreksi operasi salah dari baris sebelumnya, lanjutkan eliminasi, lalu substitusikan solusi ke sistem awal.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> x + y = 4, 2x − y = 2 memberi [[1, 1 | 4], [2, −1 | 2]]. Jejak salah: R₂ ← R₂ − 2R₁ diklaim memberi [0, −3 | 2]. Audit: konstanta juga berubah, 2 − 2(4) = −6, jadi baris benar [0, −3 | −6]. Maka y = 2 dan x = 2. Jawaban akhir: (x, y) = (2, 2); substitusi memberi 4 dan 2. <strong>Latihan:</strong> Untuk x + 2y = 7, 3x − y = 5, hitung baris benar dari R₂ ← R₂ − 3R₁ dan tentukan solusi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konstanta yang tak ikut dioperasikan; tiga operasi baris elementer tidak dibuktikan ulang.</p>
<h4>Keterkaitan</h4><p>Aturan operasi baris dan substitusi membedakan transformasi ekuivalen dari yang mengubah solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
<details><summary><h3>B. Variabel bebas yang dipaksa nol</h3></summary>
<p><strong>Catatan:</strong> Solusi benar belum tentu mencakup semua solusi. Pertahankan peubah bebas sebagai parameter.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan solusi partikular dari keluarga lengkap dan membantah klaim tunggal dengan solusi tandingan.</p>
<h4>Poin bahasan</h4><p>Peubah tanpa pivot bebas; menetapkannya nol hanya memilih satu anggota keluarga. Parameterisasi lengkap harus mencakup setiap solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Ax = b konsisten, S = {x : Ax = b}. Solusi partikular xₚ ∈ S; keluarga solusi x = xₚ + v, v ∈ N(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Temukan pivot dan peubah bebas melalui eliminasi. Beri parameter pada peubah bebas dan nyatakan peubah pivot dengannya. Sistem homogen: x = Σtⱼvⱼ; sistem tak homogen konsisten: x = xₚ + Σtⱼvⱼ, dengan vⱼ basis N(A).</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> 2x + y = 5 dipenuhi (2, 1), tetapi bukan hanya pasangan itu. Ambil y = t ∈ ℝ, maka x = (5 − t)/2. Jawaban akhir: (x, y) = ((5 − t)/2, t), t ∈ ℝ; substitusi memberi 2((5 − t)/2) + t = 5. Untuk t = 3, solusi lain ialah (1, 3). <strong>Latihan:</strong> Parameterisasikan semua solusi 3u − v = 8 dan jelaskan mengapa (3, 1) bukan satu-satunya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada jawaban tidak lengkap dan parameterisasi; eliminasi terperinci serta teori basis ruang nol dibahas di bagian lain.</p>
<h4>Keterkaitan</h4><p>Keluarga solusi menghubungkan bentuk eselon, ruang nol, dan solusi partikular. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5–§1.6, §2.8.</p>
</details>
<details><summary><h3>C. Baris kontradiksi yang dibuang</h3></summary>
<p><strong>Catatan:</strong> Jangan menghapus baris kontradiksi; baris itu dapat menolak semua kandidat.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kontradiksi pada bentuk eselon, menentukan konsistensi, dan menolak klaim solusi yang mengabaikannya.</p>
<h4>Poin bahasan</h4><p>[0, …, 0 | c], c ≠ 0, menyatakan 0 = c; peubah bebas tak dapat mengatasinya. Baris [0, …, 0 | 0] hanya menyatakan 0 = 0. Semua baris menentukan konsistensi.</p>
<h4>Definisi &amp; notasi</h4><p>Ax = b konsisten bila ada x yang memenuhi semua persamaan. Baris kontradiksi [0, …, 0 | c], c ≠ 0, memberi S = ∅.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca setiap baris hasil eliminasi sebagai persamaan. Jika muncul 0 = c, c ≠ 0, simpulkan tak konsisten; jangan hapus baris atau memilih peubah bebas. Baris 0 = 0 tidak menambah syarat.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> x + 2y = 3, 2x + 4y = 8 memberi [[1, 2 | 3], [2, 4 | 8]]. R₂ ← R₂ − 2R₁ menghasilkan [0, 0 | 2], yakni 0 = 2. Jejak salah: mengabaikan baris itu dan menyatakan solusi tak hingga. Audit: operasi ekuivalen mempertahankan kontradiksi; persamaan pertama dikali 2 memberi 2x + 4y = 6, bertentangan dengan 8. Jawaban akhir: tak konsisten, S = ∅. <strong>Latihan:</strong> Eliminasi 2p − q = 1 dan 4p − 2q = 3; tulis baris akhir dan simpulkan konsistensinya.</p>
<h4>Batas Cakupan</h4><p>Membedakan [0, 0 | 1] dari [0, 0 | 0] dan dampaknya, bukan mengulang klasifikasi semua sistem.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan kontradiksi mendahului penghitungan peubah bebas dan parameter. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.5.</p>
</details>
<details><summary><h3>D. Kasus parameter yang hilang saat pembagian</h3></summary>
<p><strong>Catatan:</strong> Setiap pembagian dengan ekspresi berparameter mengharuskan pemeriksaan kasus saat ekspresi itu nol.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan pembagi berparameter, memisahkan kasus nol dan tak nol, serta menganalisis cabang singular.</p>
<h4>Poin bahasan</h4><p>Pembagian dengan g(a) sah hanya jika g(a) ≠ 0. Cabang g(a) = 0 dapat redundan, kontradiktif, atau tetap menentukan solusi; klasifikasi harus mencakup semua nilai parameter.</p>
<h4>Definisi &amp; notasi</h4><p>Jika eliminasi menghasilkan g(a)u = h(a), rumus u = h(a)/g(a) berlaku hanya saat g(a) ≠ 0. Periksa g(a) = 0 pada sistem asal atau baris sebelum pembagian.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat setiap faktor yang menjadi penyebut. Selesaikan cabang tak nol, lalu analisis cabang nol tanpa membagi. Periksa konsistensi dan jumlah solusi tiap cabang; nyatakan klasifikasi lengkap.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> x + y = 2, x + ay = a. Pengurangan memberi (a − 1)y = a − 2. Jejak salah: membagi dengan a − 1 untuk semua a. Jika a ≠ 1, y = (a − 2)/(a − 1) dan x = a/(a − 1); substitusi memenuhi kedua persamaan. Jika a = 1, sistem menjadi x + y = 2 dan x + y = 1, kontradiksi. Jawaban akhir: solusi tunggal untuk a ≠ 1; tak ada solusi untuk a = 1. <strong>Latihan:</strong> Klasifikasikan r + s = 3, r + bs = 2; tentukan nilai b yang tak boleh menjadi pembagi dan analisis cabangnya.</p>
<h4>Batas Cakupan</h4><p>Semua nilai parameter dalam domain soal harus dicakup; nilai di luar domain tidak perlu dianalisis.</p>
<h4>Keterkaitan</h4><p>Pembagian kasus memakai kriteria konsistensi dan mencegah hilangnya cabang singular. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.5.</p>
</details>
<details><summary><h3>E. Ruang kolom yang diambil dari matriks salah</h3></summary>
<p><strong>Catatan:</strong> Operasi baris mempertahankan rank dan indeks pivot, tetapi umumnya mengubah ruang kolom. Basis Col(A) diambil dari kolom matriks asal.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan invariansi rank dari ruang kolom, menemukan indeks pivot, dan mengambil kolom yang benar.</p>
<h4>Poin bahasan</h4><p>Indeks kolom pivot dibaca dari bentuk eselon; basis Col(A) memakai kolom asli pada indeks itu. Kolom RREF belum tentu berada di Col(A). Uji v ∈ Col(A) dengan konsistensi Az = v.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A ∈ ℝᵐˣⁿ, Col(A) = {Ax : x ∈ ℝⁿ} ⊆ ℝᵐ. Jika indeks pivot j₁, …, jᵣ, kolom asli Aⱼ₁, …, Aⱼᵣ membentuk basis.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi A, catat indeks pivot, ambil kolom bersesuaian dari A asal, lalu tulis Col(A) = span{Aⱼ₁, …, Aⱼᵣ}. Uji keanggotaan dengan menyelesaikan Az = v.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> A = [[1, 2, 3], [2, 4, 6], [1, 3, 4]]. R₂ ← R₂ − 2R₁ dan R₃ ← R₃ − R₁ menghasilkan [[1, 2, 3], [0, 0, 0], [0, 1, 1]]. Tukar baris 2–3 lalu R₁ ← R₁ − 2R₂; RREF = [[1, 0, 1], [0, 1, 1], [0, 0, 0]]. Pivot kolom 1 dan 2, rank 2. Jejak salah: memakai e₁, e₂ dari RREF sebagai basis Col(A). Audit: jika α(1,2,1) + β(2,4,3) = e₁, koordinat pertama dan ketiga memberi α + 2β = 1, α + 3β = 0, jadi β = −1, α = 3; koordinat kedua bernilai 2, bukan 0. Maka e₁ ∉ Col(A). Kolom asal (1,2,1) dan (2,4,3) bebas linear. Jawaban akhir: basis Col(A) = {(1,2,1), (2,4,3)}. <strong>Latihan:</strong> Untuk C = [[1, 2, 0], [3, 6, 1], [−1, −2, 2]] dengan RREF R = [[1, 2, 0], [0, 0, 1], [0, 0, 0]], uji Cx = e₁ untuk menunjukkan e₁ ∉ Col(C), lalu tentukan basis Col(C) dari kolom asli 1 dan 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembangkit ruang kolom, indeks pivot, dan uji keanggotaan; teori umum basis abstrak tidak diulang.</p>
<h4>Keterkaitan</h4><p>Rank dan kolom pivot menghubungkan empat subruang; ruang kolom asal dapat berbeda dari ruang kolom hasil reduksi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1–§3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.8–§2.9.</p>
</details>
<details><summary><h3>F. Audit solusi dan audit kelengkapan secara terpisah</h3></summary>
<p><strong>Catatan:</strong> Kebenaran satu solusi, kelengkapan keluarga, dan kelengkapan cabang parameter adalah pertanyaan berbeda.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji apakah kandidat memenuhi sistem, keluarga mencakup semua solusi, dan semua nilai parameter telah dianalisis.</p>
<h4>Poin bahasan</h4><p>Substitusi menguji keanggotaan, bukan kelengkapan. Untuk sistem konsisten dengan n peubah dan rank r, ada n − r peubah bebas. Nilai parameter yang dikecualikan saat pembagian harus diperiksa tersendiri.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi partikular memenuhi Ax = b; jawaban lengkap mendeskripsikan S = {x : Ax = b}. Jika rank(A) = r, teorema rank–nullity memberi dim N(A) = n − r; ini menghitung peubah bebas, bukan jumlah solusi hingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kontradiksi dan konsistensi; substitusikan kandidat; hitung rank dan n − r; uji seluruh parameter keluarga serta tunjukkan bahwa setiap solusi tercakup. Audit anggota bertanya “apakah memenuhi?”, audit kelengkapan bertanya “apakah semua solusi tercakup?”. Periksa tiap cabang parameter.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Untuk 3x + y = 9, klaim (1, 3) gagal: 3(1) + 3 = 6 ≠ 9. Ambil y = t ∈ ℝ, maka x = (9 − t)/3. Jawaban akhir: seluruh solusi ((9 − t)/3, t), t ∈ ℝ; substitusi memberi 9. Matriks [[3, 1]] punya satu pivot, sehingga n = 2, rank = 1, n − r = 1 parameter. <strong>Latihan:</strong> Untuk 2m + n = 7, uji (2, 3), tentukan apakah jawaban itu lengkap, lalu tulis keluarga solusi dan cocokkan jumlah parameternya dengan n − r.</p>
<h4>Batas Cakupan</h4><p>Memeriksa kebenaran, kelengkapan, dan cakupan kasus pada sistem linear; bukan pengganti pembahasan metode penyelesaian.</p>
<h4>Keterkaitan</h4><p>Substitusi mengaudit anggota; ruang nol dan peubah bebas mengaudit keluarga; pembagian kasus mengaudit cabang. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3, §3.1–§3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.6, §2.8–§2.9.</p>
</details>
</details>
<details><summary><h2>Bab 19: Tugas integratif sistem linear</h2></summary>
<p><strong>Catatan:</strong> Bedakan kesimpulan aljabar dari syarat model; periksa konsistensi dan verifikasi hasil.</p>
<details><summary><h3>A. Sistem tinggi dengan solusi unik yang terverifikasi</h3></summary>
<p><strong>Catatan:</strong> Banyak persamaan melebihi variabel tidak otomatis membuat sistem tidak konsisten.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan sistem m&gt;n, menguji persamaan tambahan, dan menjelaskan keunikan melalui rank atau eselon.</p>
<h4>Poin bahasan</h4><p>Tulis Ax=b; bedakan m dari rank(A). Rank(A)=n menjamin paling banyak satu solusi; jika konsisten, solusinya unik. Baris kontradiksi berarti tak ada solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Rank(A) adalah jumlah pivot. Jika rank(A)=n, kolom A bebas linear dan N(A)={0}. Matriks [A | b] tidak konsisten jika memuat [0 ⋯ 0 | c], c≠0.</p>
<h4>Rumus &amp; prosedur</h4><p>Eliminasi [A | b], periksa kontradiksi, lalu cari solusi dan uji semua persamaan asal. Pivot di setiap kolom variabel membuktikan keunikan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> x+y=4, 2x−y=2, 3x=6. Dari [1 1 | 4; 2 −1 | 2; 3 0 | 6], R₂←R₂−2R₁ dan R₃←R₃−3R₁ menghasilkan [1 1 | 4; 0 −3 | −6; 0 −3 | −6]. Lalu R₃←R₃−R₂ memberi [1 1 | 4; 0 −3 | −6; 0 0 | 0], jadi y=2, x=2. Ketiganya terpenuhi dan kedua kolom berpivot: solusi unik (2,2). Jika persamaan ketiga 3x=7, dua pertama memberi x=2, sehingga sistem tak konsisten.</p><p><strong>Latihan:</strong> Klasifikasikan u+v=5, 2u−v=4, 3u+v=9; ulangi jika persamaan ketiga 3u+v=10.</p>
<h4>Batas Cakupan</h4><p>Jangan simpulkan konflik hanya dari m&gt;n; gunakan eliminasi atau uji langsung. Kuadrat terkecil tak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan sistem tinggi, persamaan ekstra, dan verifikasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p></details>
<details><summary><h3>B. Sistem lebar dengan dua arah bebas</h3></summary>
<p><strong>Catatan:</strong> Nyatakan seluruh keluarga solusi, bukan hanya beberapa titik.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Nyatakan lengkap solusi sistem dengan variabel lebih banyak daripada persamaan, memakai parameter bebas.</p>
<h4>Poin bahasan</h4><p>Bedakan variabel pivot dan bebas; jumlah variabel bebas n−rank(A). Solusi ialah solusi khusus ditambah arah di N(A); verifikasi arah tersebut.</p>
<h4>Definisi &amp; notasi</h4><p>Jika Ax=b konsisten dan rank(A)=r, dimensi N(A)=n−r. Untuk dua parameter s,t∈ℝ, x=x₀+s v₁+t v₂, dengan Ax₀=b dan Av₁=Av₂=0.</p>
<h4>Rumus &amp; prosedur</h4><p>Eliminasi [A | b], tetapkan variabel bebas s,t∈ℝ, lalu selesaikan variabel pivot. Verifikasi persamaan dan cakupan semua solusi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> x+2z=5, y−w=1 memberi [1 0 2 0 | 5; 0 1 0 −1 | 1]. Pivot x,y; tetapkan z=s, w=t. Maka x=5−2s, y=1+t, sehingga (x,y,z,w)=(5,1,0,0)+s(−2,0,1,0)+t(0,1,0,1), s,t∈ℝ. Substitusi memenuhi kedua persamaan; setiap s,t memberi solusi.</p><p><strong>Latihan:</strong> Parametrisasikan a−b+2c=3, d+2e=−1; tentukan rank dan jumlah parameter bebas.</p>
<h4>Batas Cakupan</h4><p>Parameter harus real dan independen. Beberapa contoh bukan seluruh keluarga; kendala tambahan hanya berlaku jika dinyatakan.</p>
<h4>Keterkaitan</h4><p>Mengaitkan parametrisasinya dengan rank, nullitas, dan basis ruang null. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3, §3.1–§3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8–§2.9.</p></details>
<details><summary><h3>C. Keluarga dua parameter dengan tiga jenis solusi</h3></summary>
<p><strong>Catatan:</strong> Klasifikasikan seluruh bidang parameter; periksa kasus koefisien pivot nol.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Klasifikasikan semua pasangan parameter dan buktikan cabang kasus lengkap serta saling lepas.</p>
<h4>Poin bahasan</h4><p>Eliminasi memberi syarat: koefisien tak nol memberi solusi unik; koefisien dan ruas kanan nol memberi variabel bebas; koefisien nol dengan ruas kanan tak nol memberi kontradiksi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk ay=b−2, a≠0 memberi solusi tunggal; jika a=0, konsistensi bergantung pada b−2.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada x+y=2, x+(1+a)y=b, kurangkan persamaan pertama: ay=b−2. Jika a≠0, y=(b−2)/a dan x=2−y. Jika a=0,b=2, ada variabel bebas; jika a=0,b≠2, kontradiksi. Cabang mencakup semua (a,b)∈ℝ².</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> (a,b)=(1,3) memberi y=1,x=1; persamaan kedua memberi 1+2=3. Untuk (0,2), (x,y)=(2−t,t), t∈ℝ. Untuk (0,3), 0=1, tak ada solusi. Jadi a≠0: unik; a=0,b=2: tak hingga; a=0,b≠2: tidak ada. Cabang lengkap dan saling lepas.</p><p><strong>Latihan:</strong> Klasifikasikan x+2y=5, x+(2+c)y=d untuk semua c,d; uji (0,5), (0,8), (−2,1).</p>
<h4>Batas Cakupan</h4><p>Gunakan syarat eliminasi, bukan sekadar contoh; cakup seluruh ℝ².</p>
<h4>Keterkaitan</h4><p>Klasifikasi mengikuti perubahan rank dan konsistensi saat koefisien pivot berubah. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p></details>
<details><summary><h3>D. Neraca aliran dengan larangan nilai negatif</h3></summary>
<p><strong>Catatan:</strong> Bedakan solusi aljabar dari solusi layak menurut syarat nonnegativitas.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Selesaikan neraca, tulis keluarga aljabar, lalu terapkan kendala nonnegativitas.</p>
<h4>Poin bahasan</h4><p>Jelaskan variabel, pilih parameter bebas, dan tentukan rentang agar semua aliran tak negatif. Jangan pilih solusi tanpa kriteria tambahan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk f₁+f₂=12 dan f₂−f₃=5, solusi aljabar memenuhi persamaan; solusi layak juga memenuhi f₁,f₂,f₃≥0.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil f₃=t; maka f₂=5+t, f₁=7−t. Syarat nonnegativitas memberi t≥−5, t≤7, t≥0, jadi 0≤t≤7.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> Dengan t=f₃, f₂=5+t dan f₁=7−t. Solusi aljabar (f₁,f₂,f₃)=(7−t,5+t,t), t∈ℝ. Pemeriksaan: (7−t)+(5+t)=12 dan (5+t)−t=5. Syarat f₁,f₂,f₃≥0 memberi 0≤t≤7; itulah keluarga layak.</p><p><strong>Latihan:</strong> Cari keluarga aljabar dan rentang layak untuk g₁+g₂=15, g₂−g₃=4; lalu h₁+h₂=9, h₂−h₃=−2.</p>
<h4>Batas Cakupan</h4><p>Tanpa fungsi objektif, tak ada satu t terbaik. Nonnegativitas ialah syarat model, bukan sifat otomatis solusi aljabar.</p>
<h4>Keterkaitan</h4>
<p>Memisahkan persamaan dari kendala pertidaksamaan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2, §1.5.</p></details>
<details><summary><h3>E. Interpolasi dan satu pengukuran pemeriksa</h3></summary>
<p><strong>Catatan:</strong> Prediksi pada titik baru menguji kecocokan polinom dengan data tambahan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Bentuk sistem linear dari data interpolasi, tentukan polinom, prediksi nilai baru, dan uji konsistensi.</p>
<h4>Poin bahasan</h4><p>Polinom berderajat paling tinggi dua memiliki tiga koefisien. Selesaikan data awal, lalu bandingkan prediksi dengan pengukuran pemeriksa.</p>
<h4>Definisi &amp; notasi</h4><p>Ambil p(t)=a+bt+ct², a,b,c∈ℝ. Data p(tᵢ)=yᵢ memberi a+btᵢ+ctᵢ²=yᵢ; data pemeriksa konsisten jika prediksi sama dengan pengukuran.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan sistem koefisien dari data awal; hitung p(t₄) dan bandingkan dengan y₄. Jika berbeda, tak ada polinom berderajat paling tinggi dua yang memenuhi semua data eksak.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> p(0)=2, p(1)=4, p(2)=8 memberi a=2, b+c=2, b+2c=3. Maka c=1,b=1 dan p(t)=2+t+t². Prediksi p(3)=2+3+9=14; pengukuran y₄=15 menghasilkan residu tak nol r₄=15−14=1 dan sertifikat konflik kombinasi baris E₁−3E₂+3E₃−E₄: ruas kiri 0, sedangkan ruas kanan 2−3(4)+3(8)−15=−1≠0, membuktikan tak ada polinom kuadrat yang memenuhi keempat titik.</p><p><strong>Latihan:</strong> Cari q berderajat paling tinggi dua dari q(0)=1,q(1)=3,q(2)=9; uji q(3)=19. Untuk r(−1)=4,r(0)=1,r(1)=2, prediksi r(2) dan uji 9.</p>
<h4>Batas Cakupan</h4><p>Jangan ubah batas derajat atau rata-ratakan data eksak. Ketidakcocokan tak menentukan model alternatif atau galat pengukuran.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan sistem interpolasi Bab 16E, residu Bab 17B, dan sertifikat kombinasi baris Bab 19F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.3.</p></details>
<details><summary><h3>F. Sertifikat konflik dari kombinasi persamaan</h3></summary>
<p><strong>Catatan:</strong> Kombinasi linear dapat memberi sertifikat ketidakkonsistenan yang langsung diperiksa.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Buktikan sistem tak konsisten melalui kombinasi persamaan dengan ruas kiri nol dan ruas kanan tak nol.</p>
<h4>Poin bahasan</h4><p>Kalikan persamaan dengan skalar dan jumlahkan hingga 0=c, c≠0. Setiap solusi harus memenuhi kombinasi itu; kontradiksi meniadakan solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Jika Ax=b punya solusi x, maka yᵀAx=yᵀb. Jika yᵀA=0 tetapi yᵀb≠0, timbul kontradiksi; y adalah sertifikat ketidakkonsistenan.</p>
<h4>Rumus &amp; prosedur</h4><p>Cari λ₁,…,λₘ sehingga λ₁A₁+⋯+λₘAₘ=0; hitung λ₁b₁+⋯+λₘbₘ. Jika hasilnya c≠0, tulis 0=c dan simpulkan solusi kosong.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> x+y+z=1, x−y+z=2, 2x+2z=4. Pengali (−1,−1,1) menghasilkan ruas kiri 0 dan ruas kanan −1−2+4=1, yakni 0=1. Sistem tak memiliki solusi.</p><p><strong>Latihan:</strong> Buktikan r+s=2, 2r−s=1, 3r=4 tak konsisten dengan kombinasi linear. Uji m+n=5, 2m+2n=10, m−n=1; jika konsisten, selesaikan dan jelaskan mengapa dua persamaan pertama bukan sertifikat konflik.</p>
<h4>Batas Cakupan</h4><p>Sertifikat membuktikan sistem kosong, bukan semua persamaan independen. Ketergantungan baris saja bukan konflik; ruas kanan juga harus bertentangan.</p>
<h4>Keterkaitan</h4><p>Baris kontradiksi membuktikan solusi mustahil. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p></details></details>
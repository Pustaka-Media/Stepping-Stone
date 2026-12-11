<h1>Sistem Persamaan Linear: Eliminasi Gauss, Ruang Solusi, dan Konsistensi</h1>

<h2>Daftar Bab Buku 07</h2>

<details>
<summary><h2>Bab 1: Persamaan linear dan himpunan solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan sistem persamaan linear (SPL), koefisien, variabel, dan pemenuhan semua persamaan secara serentak. Jumlah persamaan tidak selalu sama dengan jumlah kendala bebas; pembedaan ini menyiapkan klasifikasi solusi melalui eliminasi.</p>

<details>
<summary><h3>A. Linearitas terhadap variabel yang dicari</h3></summary>

<p><strong>Catatan:</strong> Linearitas ditentukan relatif terhadap variabel yang dicari. Besaran tetap dapat menjadi koefisien, tetapi klasifikasinya berubah jika besaran itu turut dijadikan variabel.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menguji linearitas terhadap variabel tertentu, membedakan variabel dari parameter, dan menjelaskan peran pangkat serta hasil kali antarvariabel.</p>

<h4>Poin bahasan</h4>
<p>Persamaan linear merupakan jumlah suku aᵢxᵢ dengan koefisien tetap; variabel berpangkat satu dan tidak saling dikalikan. Suku xy, sin x, 1/x, dan x² bersifat nonlinear terhadap variabel terkait. Parameter yang nilainya ditetapkan dapat menjadi koefisien, tetapi tidak jika turut dicari sebagai variabel.</p>

<h4>Definisi &amp; notasi</h4>
<p>Terhadap variabel x₁,…,xₙ, persamaan linear berbentuk a₁x₁ + ⋯ + aₙxₙ = b, dengan a₁,…,aₙ,b ∈ ℝ tetap. Koefisien boleh nol. Parameter α termasuk koefisien tetap hanya jika nilainya tidak dicari bersama x₁,…,xₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan variabel yang dicari; kumpulkan suku variabel di satu ruas dan konstanta di ruas lain. Periksa bahwa setiap variabel berpangkat satu, tidak berada di penyebut atau fungsi nonlinear, dan tidak dikalikan variabel lain. Pastikan pengalinya tetap. Jika semua syarat terpenuhi, persamaan linear; jika tidak, nonlinear terhadap variabel yang ditetapkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uji 3u − 2v = 7 terhadap u,v, lalu periksa (u,v) = (3,1). Langkah 1: koefisien 3 dan −2 tetap, dan pangkat u,v masing-masing satu, jadi persamaan linear. Langkah 2: substitusi memberi 3(3) − 2(1) = 9 − 2 = 7. Hasil akhir: persamaan linear dan (3,1) memenuhi persamaan. Verifikasi: ruas kiri sama dengan ruas kanan, yaitu 7. Latihan: Tentukan apakah 4p + 5q − 2 = 0 linear terhadap p,q dan apakah rs + 2r = 6 linear terhadap r,s.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan skalar real dan menguji linearitas hanya terhadap variabel yang disebutkan. Koefisien berparameter tetap diperbolehkan; analisis kasus berdasarkan nilai parameter tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Pembedaan variabel dan parameter mendasari pembacaan koefisien pada subbab B serta sistem berparameter pada Bab 12. Bentuk persamaan ini menyiapkan penyusunan sistem pada Bab 4. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1.</p>

</details>

<details>
<summary><h3>B. Urutan variabel dan koefisien nol</h3></summary>

<p><strong>Catatan:</strong> Koefisien yang salah tempat, termasuk koefisien nol yang dihilangkan, mengubah representasi sistem. Urutan variabel harus tetap pada setiap persamaan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun persamaan dalam urutan variabel tetap, menentukan setiap koefisien, dan menempatkan konstanta di ruas kanan tanpa mengubah persamaan.</p>

<h4>Poin bahasan</h4>
<p>Urutan x₁,…,xₙ menentukan posisi koefisien dan harus sama di seluruh persamaan. Variabel yang tidak muncul diberi koefisien nol. Gabungkan suku sejenis dan pindahkan konstanta dengan memperhatikan tanda. Baris koefisien beserta ruas kanan ditulis (aᵢ₁,…,aᵢₙ | bᵢ).</p>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan ke-i dalam urutan variabel x₁,…,xₙ berbentuk aᵢ₁x₁ + ⋯ + aᵢₙxₙ = bᵢ. Koefisien aᵢⱼ adalah pengali xⱼ; jika xⱼ tidak muncul, aᵢⱼ = 0. Baris (aᵢ₁,…,aᵢₙ | bᵢ) menyimpan koefisien dan ruas kanan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan urutan variabel; susun setiap persamaan mengikutinya; gabungkan suku sejenis dan pindahkan konstanta. Tulis semua koefisien, termasuk nol untuk variabel yang tidak muncul, lalu tambahkan pemisah dan ruas kanan. Baca kembali setiap baris sebagai persamaan untuk memeriksa hasil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Susun 2x + z = 7, y − 2z = −1, dan x + y + z = 6 dalam urutan x,y,z. Persamaan pertama menjadi 2x + 0y + z = 7, sehingga barisnya (2,0,1 | 7). Persamaan kedua menjadi 0x + y − 2z = −1, sehingga (0,1,−2 | −1). Persamaan ketiga memberi (1,1,1 | 6). Hasil akhir: [[2, 0, 1 | 7], [0, 1, −2 | −1], [1, 1, 1 | 6]]. Verifikasi: setiap baris, dibaca sebagai persamaan, sama dengan persamaan asal. Latihan: Dengan urutan a,b,c, tuliskan baris koefisien dan ruas kanan untuk 3a − c = 8 dan 2b + 4c = 5.</p>

<h4>Batas Cakupan</h4>
<p>Pengurutan hanya menetapkan posisi koefisien, bukan menukar identitas variabel. Subbab ini membahas representasi, bukan operasi baris atau penyelesaian sistem. Setiap baris harus memiliki jumlah entri yang sama.</p>

<h4>Keterkaitan</h4>
<p>Urutan ini menjadi acuan kolom matriks diperbesar pada Bab 4, komponen jawaban pada Bab 6D, dan masukan eliminasi pada Bab 5. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1.</p>

</details>

<details>
<summary><h3>C. Solusi sebagai tupel serentak</h3></summary>

<p><strong>Catatan:</strong> Solusi adalah tupel nilai yang memenuhi semua persamaan sekaligus. Kandidat harus diuji terhadap setiap persamaan, termasuk persamaan terakhir.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan solusi sebagai tupel terurut, menguji kandidat pada seluruh persamaan, dan membedakan verifikasi kandidat dari pembuktian bahwa semua solusi telah ditemukan.</p>

<h4>Poin bahasan</h4>
<p>Komponen tupel berkorespondensi dengan variabel menurut urutan yang ditetapkan. Kandidat adalah solusi hanya jika semua persamaan benar setelah substitusi. Memenuhi sebagian persamaan tidak cukup. Satu kandidat yang lolos membuktikan adanya solusi, tetapi tidak membuktikan keunikan ataupun kelengkapan daftar solusi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk sistem dalam variabel x₁,…,xₙ, himpunan solusi ialah S = {x ∈ ℝⁿ : x memenuhi setiap persamaan}. Tupel x = (x₁,…,xₙ) mengikuti urutan variabel. Sistem memiliki solusi jika S ≠ ∅.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Catat urutan variabel dan tupel kandidat; substitusikan komponennya ke setiap persamaan; hitung kedua ruas dan catat hasilnya. Terima kandidat jika dan hanya jika semua persamaan benar; satu persamaan yang salah cukup untuk menolaknya. Pemeriksaan ini tidak membuktikan bahwa semua solusi telah ditemukan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uji (2,−1) dan (1,1) pada x + 2y = 0 dan 3x − y = 7. Untuk (2,−1), persamaan pertama memberi 2 + 2(−1) = 0 dan kedua memberi 3(2) − (−1) = 7; keduanya benar. Untuk (1,1), persamaan pertama memberi 1 + 2 = 3 ≠ 0, dan kedua memberi 3 − 1 = 2 ≠ 7. Hasil akhir: (2,−1) adalah solusi, sedangkan (1,1) bukan. Verifikasi: kedua persamaan terpenuhi oleh (2,−1), tetapi tidak oleh (1,1). Latihan: Uji apakah (3,−2) dan (0,1) merupakan solusi 2u + v = 4 dan u − 3v = 9.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menguji kandidat yang diberikan, bukan mencari seluruh himpunan solusi. Satu kandidat sah tidak membuktikan keunikan; kandidat yang gagal tidak membuktikan sistem tidak memiliki solusi.</p>

<h4>Keterkaitan</h4>
<p>Substitusi dapat memeriksa hasil eliminasi pada Bab 5 dan mengaudit jawaban pada Bab 18F. Tafsir solusi sebagai vektor menyiapkan bentuk matriks sistem pada Bab 4. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1.</p>

</details>

<details>
<summary><h3>D. Konsisten dan tidak konsisten</h3></summary>

<p><strong>Catatan:</strong> Satu solusi membuktikan konsistensi. Untuk membuktikan ketidakkonsistenan, tunjukkan bahwa tidak mungkin ada tupel yang memenuhi semua persamaan, misalnya ketika ruas kiri yang sama dituntut bernilai berbeda.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan konsistensi dari metode penyelesaian, menunjukkan konsistensi dengan saksi, dan mengenali kontradiksi yang membuktikan ketidakkonsistenan.</p>

<h4>Poin bahasan</h4>
<p>Sistem konsisten jika memiliki setidaknya satu solusi; jika tidak, sistem tidak konsisten. Tupel yang memenuhi semua persamaan menjadi saksi konsistensi. Persamaan dengan ruas kiri sama tetapi ruas kanan berbeda menimbulkan kontradiksi. Persamaan yang merupakan kelipatan dengan faktor sama pada kedua ruas bersifat redundan. Sistem konsisten dapat memiliki satu atau tak hingga banyak solusi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika S adalah himpunan solusi, sistem konsisten apabila S ≠ ∅ dan tidak konsisten apabila S = ∅. Sistem ekuivalen jika himpunan solusinya sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan konsistensi, substitusikan satu tupel ke semua persamaan. Untuk membuktikan ketidakkonsistenan, cari persamaan atau kombinasi persamaan yang menuntut nilai berbeda bagi ungkapan yang sama. Jika eliminasi menghasilkan 0 = c dengan c ≠ 0, sistem tidak konsisten. Persamaan berulang tanpa kontradiksi saja belum menentukan klasifikasi seluruh sistem.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sistem I, p + q = 4 dan p + q = 9. Kurangkan persamaan pertama dari kedua: 0 = 5, kontradiksi; sistem tidak konsisten. Sistem II, p + q = 4 dan 2p + 2q = 8. Persamaan kedua adalah dua kali persamaan pertama. Pasangan (1,3) memberi 1 + 3 = 4 dan 2(1) + 2(3) = 8. Hasil akhir: sistem I tidak memiliki solusi, sedangkan sistem II konsisten. Verifikasi: 0 = 5 membuktikan kontradiksi pada sistem I; substitusi (1,3) membuktikan konsistensi sistem II. Latihan: Tentukan konsistensi r − s = 2, 2r − 2s = 5; lalu tentukan konsistensi a + 2b = 7, 3a + 6b = 21.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini memakai saksi dan kontradiksi sebagai kriteria dasar, bukan prosedur umum untuk setiap sistem. Tidak adanya kontradiksi yang langsung terlihat bukan bukti konsistensi. Banyaknya solusi dibedakan dari keberadaan solusi.</p>

<h4>Keterkaitan</h4>
<p>Kontradiksi menjadi baris kontradiksi pada Bab 4E dan kriteria rank pada Bab 10B. Eliminasi pada Bab 5 menyediakan prosedur untuk mencari kontradiksi atau menentukan keberadaan solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>

</details>

<details>
<summary><h3>E. Jumlah persamaan bukan jumlah kendala bebas</h3></summary>

<p><strong>Catatan:</strong> Banyaknya persamaan dan variabel tidak dengan sendirinya menentukan konsistensi atau banyaknya solusi. Sistem berukuran sama dapat memuat persamaan redundan, kontradiksi, atau kendala yang berbeda.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa jumlah persamaan dan variabel saja tidak menentukan banyaknya solusi serta membedakan redundansi dari kontradiksi.</p>

<h4>Poin bahasan</h4>
<p>m menyatakan banyaknya persamaan dan n banyaknya variabel, tetapi ukuran (m,n) tidak menentukan konsistensi. Persamaan redundan tidak menambah kendala jika dapat diturunkan dari persamaan lain. Jika ruas kiri merupakan kelipatan persamaan lain tetapi ruas kanan tidak mengikuti faktor yang sama, dapat timbul kontradiksi. Jumlah kendala bebas berkaitan dengan ketergantungan linear antarbaris koefisien, bukan sekadar jumlah baris. Sistem berukuran sama dapat memiliki himpunan solusi berbeda.</p>

<h4>Definisi &amp; notasi</h4>
<p>Ukuran sistem ialah m × n. Koefisien membentuk matriks A ∈ ℝᵐˣⁿ dan ruas kanan vektor b, sehingga sistem ditulis Ax = b. Matriks diperbesar ditulis [A | b]. Persamaan redundan jika penghapusannya tidak mengubah himpunan solusi. Kendala bebas adalah syarat yang tidak dapat diturunkan dari syarat lain.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Catat m dan n tanpa menyimpulkan banyaknya solusi. Bandingkan baris koefisien dan ruas kanan untuk mengenali kelipatan atau kombinasi persamaan; periksa apakah hubungan yang sama berlaku pada ruas kanan. Uji konsistensi dengan saksi atau kontradiksi. Untuk menentukan kendala bebas dan klasifikasi umum, eliminasi matriks diperbesar dan periksa baris yang tersisa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan dua sistem 3 × 2, masing-masing dengan tiga persamaan dan dua variabel. Sistem I: x + 2y = 5, 2x + 4y = 10, dan 3x + 6y = 15. Langkah 1: persamaan kedua dan ketiga masing-masing dua dan tiga kali persamaan pertama, jadi keduanya redundan. Langkah 2: (1,2) memenuhi ketiganya: 1 + 4 = 5, 2 + 8 = 10, dan 3 + 12 = 15. Sistem II: x + 2y = 5, 2x + 4y = 10, dan 3x + 6y = 16. Langkah 1: ruas kiri persamaan ketiga tiga kali ruas kiri persamaan pertama, tetapi ruas kanannya seharusnya 15, bukan 16. Langkah 2: tiga kali persamaan pertama memberi 3x + 6y = 15; dibandingkan persamaan ketiga, pengurangan menghasilkan 0 = 1. Hasil akhir: Sistem I konsisten dengan satu kendala bebas di antara tiga persamaan; Sistem II tidak konsisten. Verifikasi: substitusi (1,2) memenuhi seluruh persamaan Sistem I, sedangkan kontradiksi 0 = 1 menolak Sistem II. Latihan: Bandingkan sistem 3 × 2 berikut: u + v = 6, 2u + 2v = 12, 3u + 3v = 18; dan r − 2s = 4, 2r − 4s = 8, 3r − 6s = 13. Tentukan persamaan redundan atau kontradiksi pada masing-masing sistem.</p>

<h4>Batas Cakupan</h4>
<p>Ukuran m × n tidak cukup untuk menentukan rank, konsistensi, atau banyaknya solusi. Penentuan kendala bebas secara sistematis memerlukan eliminasi atau konsep rank. Contoh menunjukkan bahwa jumlah persamaan yang sama tidak menjamin perilaku solusi yang sama.</p>

<h4>Keterkaitan</h4>
<p>Redundansi mendapat tafsir geometris pada Bab 2D dan ukuran aljabar melalui rank pada Bab 10A. Hubungan variabel, kendala independen, dan solusi dikembangkan melalui eliminasi pada Bab 5. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>

</details>

</details>
<details>
<summary><h2>Bab 2: Geometri sistem dua dan tiga variabel</h2></summary>

<p><strong>Catatan:</strong> Tafsirkan solusi sebagai irisan geometris, lalu gunakan aljabar untuk memastikan hasilnya.</p>

<details>
<summary><h3>A. Garis berpotongan dan titik solusi</h3></summary>

<p><strong>Catatan:</strong> Gambar membantu memaknai titik potong, tetapi tidak membuktikan koordinat eksaknya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghubungkan solusi tunggal sistem dua persamaan dua variabel dengan titik potong garis, menentukan koordinatnya secara aljabar, dan memeriksanya pada kedua persamaan.</p>

<h4>Poin bahasan</h4>
<p>Persamaan ax+by=c, dengan (a,b) ≠ (0,0), menyatakan garis di ℝ². Solusi sistem adalah titik yang terletak pada semua garisnya. Dua garis berpotongan tepat satu kali jika sistem memiliki solusi tunggal. Eliminasi atau substitusi menentukan koordinat eksak; gambar hanya memberi perkiraan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk a,b,c ∈ ℝ dan (a,b) ≠ (0,0), himpunan solusi ax+by=c adalah {(x,y) ∈ ℝ² : ax+by=c}. Titik solusi bersama dua persamaan memenuhi keduanya. Jika hanya ada satu titik demikian, kedua garis berpotongan di satu titik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis sistem a₁x+b₁y=c₁ dan a₂x+b₂y=c₂. Kalikan persamaan dengan konstanta yang sesuai, lalu jumlahkan atau kurangkan untuk mengeliminasi variabel. Selesaikan variabel tersisa, substitusikan nilainya, dan periksa pasangan hasil pada kedua persamaan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan titik potong x+y=3 dan x−y=1. Jumlahkan persamaan: 2x=4, sehingga x=2. Substitusi ke x+y=3 memberi 2+y=3, jadi y=1. Titik potongnya (2,1). Pemeriksaan: 2+1=3 dan 2−1=1. <strong>Latihan:</strong> Tentukan titik potong 2x+y=7 dan x−y=2, lalu periksa kedua persamaan.</p>

<h4>Batas Cakupan</h4>
<p>Koordinat eksak ditentukan dengan aljabar, bukan dari gambar. Fokusnya dua garis yang berpotongan di satu titik; garis sejajar dan berhimpit dibahas pada subbab berikutnya.</p>

<h4>Keterkaitan</h4>
<p>Kasus ini merupakan solusi tunggal dalam klasifikasi rank dan konsistensi (Bab 10C). Eliminasi menjadi dasar operasi baris (Bab 3), sedangkan keterkaitan solusi dengan kombinasi kolom dibahas pada Bab 11. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

<details>
<summary><h3>B. Garis sejajar dan garis berhimpit</h3></summary>

<p><strong>Catatan:</strong> Bandingkan seluruh koefisien dan konstanta agar garis vertikal juga tercakup.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan sistem dua garis tanpa solusi dari sistem dengan tak hingga banyak solusi melalui perbandingan koefisien dan konstanta pada persamaan lengkap.</p>

<h4>Poin bahasan</h4>
<p>Jika semua koefisien dan konstanta sebanding dengan faktor yang sama, persamaan menyatakan garis berhimpit. Jika koefisien variabel sebanding tetapi konstanta tidak, garis berbeda dan sejajar, sehingga sistem tidak konsisten. Hasil eliminasi 0=0 menandakan ketergantungan; 0=d, d ≠ 0, menandakan kontradiksi. Cara ini mencakup garis vertikal tanpa membagi dengan koefisien yang mungkin nol.</p>

<h4>Definisi &amp; notasi</h4>
<p>Garis berhimpit memiliki himpunan titik yang sama dan sistemnya memiliki tak hingga banyak solusi. Garis sejajar berbeda tidak memiliki titik bersama. Untuk persamaan a₁x+b₁y=c₁ dan a₂x+b₂y=c₂, tripelnya sebanding jika ada λ ≠ 0 sehingga (a₂,b₂,c₂)=λ(a₁,b₁,c₁).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan tripel (a₁,b₁,c₁) dan (a₂,b₂,c₂). Jika koefisien x dan y memiliki faktor λ yang sama, periksa konstanta: c₂=λc₁ berarti garis berhimpit; c₂ ≠ λc₁ berarti garis sejajar berbeda. Sebagai alternatif, eliminasi variabel: 0=0 berarti tak hingga banyak solusi, sedangkan 0=d dengan d ≠ 0 berarti tidak ada solusi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Klasifikasikan 3x−2y=5 dan 6x−4y=10. Kalikan persamaan pertama dengan 2, sehingga diperoleh 6x−4y=10. Kurangkan persamaan pertama yang telah dikalikan dari persamaan kedua: 0=0. Jadi, garis berhimpit dan sistem memiliki tak hingga banyak solusi. <strong>Latihan:</strong> Klasifikasikan 4x+6y=8 dan 2x+3y=5; tentukan konsistensi dan banyak solusinya.</p>

<h4>Batas Cakupan</h4>
<p>Jangan membagi dengan koefisien yang nol; garis vertikal tetap tercakup. Klasifikasi ini berdasarkan persamaan, bukan pengukuran kemiringan pada gambar.</p>

<h4>Keterkaitan</h4>
<p>Hasil 0=0 dan 0=d, d ≠ 0, memperkenalkan konsistensi sistem (Bab 10C) dan tafsir baris inkonsisten dalam bentuk eselon (Bab 4E). Operasi yang menghasilkan bentuk tersebut dipelajari pada Bab 3. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

<details>
<summary><h3>C. Bidang dan garis irisan di ruang tiga</h3></summary>

<p><strong>Catatan:</strong> Parameter menyatakan gerak titik pada garis; tulis ketiga koordinat sebagai fungsi parameter.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menafsirkan dua persamaan tiga variabel sebagai bidang dan menyatakan irisan berupa garis secara parametrik ketika kedua kendala independen.</p>

<h4>Poin bahasan</h4>
<p>Persamaan ax+by+cz=d, dengan (a,b,c) ≠ (0,0,0), menyatakan bidang di ℝ³. Dua bidang berbeda yang beririsan pada garis memberi satu derajat kebebasan. Variabel bebas menjadi parameter t; ketiga koordinat dinyatakan sebagai fungsi t dan harus memenuhi kedua persamaan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Bentuk parametrik garis dapat ditulis (x,y,z)=(x₀,y₀,z₀)+t(u,v,w), dengan t ∈ ℝ. Titik (x₀,y₀,z₀) terletak pada garis dan (u,v,w) menyatakan arah garis. Secara setara, tulis x(t), y(t), dan z(t).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi hingga dua variabel dinyatakan melalui satu variabel bebas. Tetapkan variabel itu sama dengan t ∈ ℝ, tulis ketiga koordinat sebagai fungsi t, lalu substitusikan ke kedua persamaan. Hasilnya harus menjadi identitas untuk setiap t.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Cari irisan x+y+z=5 dan x−y=1. Tetapkan z=t. Dari persamaan kedua, x=y+1. Substitusi ke persamaan pertama memberi 2y+1+t=5, sehingga y=2−t/2 dan x=3−t/2. Jadi, (x,y,z)=(3−t/2, 2−t/2, t), t ∈ ℝ. Pemeriksaan: x+y+z=5 dan x−y=1. <strong>Latihan:</strong> Nyatakan irisan 2x+y+z=4 dan x−z=1 secara parametrik, lalu periksa kedua persamaan.</p>

<h4>Batas Cakupan</h4>
<p>Fokusnya dua bidang independen yang beririsan pada garis. Teori normal dan hasil kali silang, serta kasus bidang berhimpit atau sejajar berbeda, tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Parameter pada garis menunjukkan variabel bebas dalam sistem dengan tak hingga banyak solusi (Bab 10C). Eliminasi untuk memperoleh bentuk parametrik memakai operasi baris (Bab 3); hubungan solusi dengan kolom dibahas pada Bab 11. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

<details>
<summary><h3>D. Tiga bidang dengan garis bersama</h3></summary>

<p><strong>Catatan:</strong> Persamaan ketiga dapat mengikuti dua persamaan lain tanpa menyusutkan irisan yang sudah ada.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali persamaan ketiga yang merupakan kombinasi linear dua persamaan lain, lalu menentukan garis solusi bersama dengan satu parameter.</p>

<h4>Poin bahasan</h4>
<p>Tiga persamaan dalam tiga variabel tidak selalu menentukan satu titik. Persamaan ketiga dapat merupakan akibat dua persamaan pertama. Jika demikian, dua kendala independen dapat menentukan garis. Hubungan linear harus mencakup koefisien variabel dan konstanta.</p>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan redundan merupakan kombinasi linear persamaan lain dan tidak menambahkan kendala pada himpunan solusi. Tiga bidang memiliki garis bersama jika titik yang memenuhi ketiganya membentuk garis irisan dari dua kendala independen.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji apakah koefisien dan konstanta persamaan ketiga merupakan kombinasi linear dari persamaan sebelumnya. Jika ya, selesaikan dua persamaan independen, tetapkan variabel bebas t, lalu tulis ketiga koordinat sebagai fungsi t. Substitusi ke semua persamaan memastikan persamaan redundan juga terpenuhi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan solusi bersama x+y+z=6, x−y=2, dan 2x+z=8. Jumlahkan dua persamaan pertama: 2x+z=8, tepat persamaan ketiga. Tetapkan y=t; maka x=t+2. Substitusi ke persamaan pertama memberi z=4−2t. Jadi, (x,y,z)=(t+2,t,4−2t), t ∈ ℝ. Pemeriksaan memberi x+y+z=6, x−y=2, dan 2x+z=8. <strong>Latihan:</strong> Tentukan solusi bersama x+y+z=7, 2x−y=1, dan 3x+z=8; periksa apakah persamaan ketiga menambah kendala.</p>

<h4>Batas Cakupan</h4>
<p>Redundansi tidak berarti sistem kosong atau semua persamaan identik. Fokusnya persamaan ketiga yang mengikuti dua kendala; kasus irisan berupa satu titik atau himpunan kosong tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Kendala turunan menjelaskan mengapa jumlah persamaan tidak selalu sama dengan jumlah kendala independen. Eliminasi untuk mendeteksi ketergantungan dibahas pada Bab 3, konsistensi dan rank pada Bab 10C, serta kombinasi kolom pada Bab 11. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

<details>
<summary><h3>E. Persamaan degenerat dan ruang seluruhnya</h3></summary>

<p><strong>Catatan:</strong> Pastikan persamaan mendefinisikan garis atau bidang sebelum menafsirkannya secara geometris.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan persamaan garis atau bidang dari persamaan degenerat yang himpunan solusinya seluruh ruang atau himpunan kosong, serta menentukan dampaknya pada irisan.</p>

<h4>Poin bahasan</h4>
<p>Jika semua koefisien variabel dan konstanta nol, persamaan berlaku di seluruh ruang. Jika semua koefisien variabel nol tetapi konstanta tidak nol, persamaan tidak memiliki solusi. Jadi, 0x+0y=0 bukan garis, sedangkan 0x+0y=1 memiliki himpunan solusi ∅. Irisan dengan 0=0 mempertahankan solusi kendala lain; irisan dengan 0=c, c ≠ 0, kosong.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk ax+by=c, jika a=b=0 dan c=0, semua (x,y) ∈ ℝ² memenuhi persamaan. Jika a=b=0 dan c ≠ 0, tidak ada solusi. Aturan yang sama berlaku di ℝ³: 0x+0y+0z=0 menyatakan seluruh ℝ³, sedangkan 0x+0y+0z=c, c ≠ 0, menyatakan ∅.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa koefisien variabel sebelum menafsirkan persamaan sebagai garis atau bidang. Jika setidaknya satu koefisien tidak nol, persamaan menyatakan garis di ℝ² atau bidang di ℝ³. Jika semua koefisien nol, konstanta nol berarti seluruh ruang; konstanta tidak nol berarti ∅. Gabungkan hasilnya dengan kendala lain untuk menentukan irisan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Irisan x+2y=5 dengan 0x+0y=0 sama dengan garis x+2y=5, sebab persamaan kedua setara dengan 0=0. Tetapkan y=t; maka x=5−2t dan irisan ialah {(5−2t,t): t ∈ ℝ}. Pemeriksaan: (5−2t)+2t=5. Jika persamaan kedua diganti 0x+0y=1, diperoleh 0=1, sehingga irisannya ∅. <strong>Latihan:</strong> Tentukan solusi 3x−y=4 bersama 0x+0y=0, lalu tentukan solusi jika persamaan kedua diganti 0x+0y=−2.</p>

<h4>Batas Cakupan</h4>
<p>Tidak setiap persamaan linear menyatakan garis atau bidang. Pembahasan ini terbatas pada koefisien variabel yang semuanya nol dan dampaknya terhadap solusi.</p>

<h4>Keterkaitan</h4>
<p>Kasus 0=0 dan 0=c, c ≠ 0, memberi tafsir geometris baris nol: yang pertama tidak menambah kendala, sedangkan yang kedua menunjukkan ketidakkonsistenan. Bentuk eselon dan baris inkonsisten dibahas pada Bab 4E; konsistensi sistem dibahas pada Bab 10C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>

</details>

</details>
<details>
<summary><h2>Bab 3: Operasi baris yang mempertahankan solusi</h2></summary>

<p><strong>Catatan:</strong> Tiga operasi baris elementer mempertahankan himpunan solusi karena dapat dibatalkan. Terapkan setiap operasi pada seluruh baris, termasuk ruas kanan.</p>

<details>
<summary><h3>A. Menukar dua persamaan</h3></summary>
<p><strong>Catatan:</strong> Menukar persamaan mengubah urutannya, bukan syarat yang dipenuhi bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan pertukaran persamaan mempertahankan solusi dan menentukan inversnya.</p>
<h4>Poin bahasan</h4>
<p>Baris mewakili persamaan lengkap, sehingga koefisien dan ruas kanan ditukar bersama. Pertukaran yang sama membatalkan dirinya sendiri. Pertukaran kolom berbeda karena kolom terkait dengan variabel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rᵢ ↔ Rⱼ menukar seluruh entri baris ke-i dan ke-j pada matriks diperluas. Himpunan solusi memuat semua tupel variabel yang memenuhi setiap persamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan Rᵢ ↔ Rⱼ pada baris lengkap. Karena pertukaran yang sama mengembalikan susunan semula, solusi sebelum dan sesudah pertukaran sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tukar 3x + y = 7 dan x − y = 1. Baris [3, 1 | 7], [1, −1 | 1] menjadi [1, −1 | 1], [3, 1 | 7]. Dari persamaan pertama, x = 1 + y. Substitusi memberi 3(1 + y) + y = 7, sehingga y = 1 dan x = 2. Pemeriksaan: 3(2) + 1 = 7 dan 2 − 1 = 1. Pertukaran kembali mengembalikan urutan awal, tanpa mengubah solusi.</p>
<p>Latihan: Tukar urutan 2x + 3y = 13 dan x − 2y = −1. Tentukan solusi dan jelaskan mengapa pertukaran tidak mengubahnya.</p>
<h4>Batas Cakupan</h4>
<p>Pertukaran baris hanya mengubah urutan persamaan. Pertukaran kolom dapat mengubah koefisien variabel berlabel tetap. Strategi pemilihan pivot dibahas kemudian.</p>
<h4>Keterkaitan</h4>
<p>Pertukaran baris berguna saat calon pivot bernilai nol. Kesamaan himpunan solusi menjadi dasar eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Mengalikan seluruh baris dengan skalar tak nol</h3></summary>
<p><strong>Catatan:</strong> Pengali nol menghapus informasi; skalar tak nol menjamin operasi dapat dibatalkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan penskalaan seluruh baris, menjelaskan syarat skalar tak nol, dan membedakan pengalian dengan nol.</p>
<h4>Poin bahasan</h4>
<p>Kalikan semua koefisien dan ruas kanan dengan skalar yang sama. Jika c ≠ 0, penskalaan balik dengan 1/c memulihkan persamaan. Pengalian dengan nol menghasilkan 0 = 0 dan dapat menghapus syarat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rᵢ ← cRᵢ mengganti setiap entri baris ke-i dengan c kali entri tersebut. Jika c ≠ 0, inversnya Rᵢ ← (1/c)Rᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Persamaan a₁x₁ + ⋯ + aₙxₙ = b menjadi ca₁x₁ + ⋯ + caₙxₙ = cb. Untuk c ≠ 0, kalikan hasilnya dengan 1/c. Jangan mengubah satu sisi saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Terapkan R₁ ← (1/5)R₁ pada 5x − 10y = 15. Baris [5, −10 | 15] menjadi [1, −2 | 3], yaitu x − 2y = 3. Operasi balik R₁ ← 5R₁ memulihkan baris awal. Jika dikalikan nol, persamaan menjadi 0 = 0, yang dipenuhi (0, 0); pasangan itu tidak memenuhi persamaan awal. Jadi, pengalian dengan nol tidak ekuivalen.</p>
<p>Latihan: Kalikan 6x + 9y = 12 dengan −1/3. Tuliskan baris hasil dan inversnya; jelaskan mengapa pengalian dengan nol tidak dapat dibatalkan.</p>
<h4>Batas Cakupan</h4>
<p>Skalar boleh positif, negatif, bulat, atau pecahan, tetapi harus tak nol. Skalakan seluruh baris, bukan satu koefisien saja.</p>
<h4>Keterkaitan</h4>
<p>Larangan membagi dengan nol penting saat parameter menentukan sahnya langkah eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>C. Menambahkan kelipatan baris lain</h3></summary>
<p><strong>Catatan:</strong> Baris sumber tidak berubah, sehingga invers dapat diterapkan langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghilangkan koefisien dengan menambahkan kelipatan baris lain, mengubah seluruh baris, dan membuktikan operasi dapat dibatalkan.</p>
<h4>Poin bahasan</h4>
<p>Untuk i ≠ j, baris sumber Rⱼ tetap. Pilih c agar aᵢₖ + caⱼₖ = 0; inversnya mengganti c dengan −c. Nilai c boleh nol. Menggunakan baris yang sama sebagai sumber dan sasaran merupakan kasus berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rᵢ ← Rᵢ + cRⱼ, dengan i ≠ j, mengganti baris sasaran dengan jumlah baris itu dan c kali baris sumber. Inversnya Rᵢ ← Rᵢ − cRⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghilangkan aᵢₖ, jika aⱼₖ ≠ 0, pilih c = −aᵢₖ/aⱼₖ. Hitung semua entri baris sasaran, termasuk ruas kanan, dan biarkan baris sumber tetap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan 6x + 2y = 14 dan 3x − 4y = 1. Barisnya [6, 2 | 14] dan [3, −4 | 1]. Terapkan R₂ ← R₂ − (1/2)R₁: [3, −4 | 1] − [3, 1 | 7] = [0, −5 | −6]. Maka y = 6/5; persamaan pertama memberi 6x + 12/5 = 14, sehingga x = 29/15. Pemeriksaan: 6(29/15) + 2(6/5) = 14 dan 3(29/15) − 4(6/5) = 1. Inversnya R₂ ← R₂ + (1/2)R₁.</p>
<p>Latihan: Untuk 5x + 3y = 16 dan 10x − y = 8, hilangkan koefisien x pada baris kedua, lalu tentukan dan periksa solusinya.</p>
<h4>Batas Cakupan</h4>
<p>Untuk i ≠ j, operasi selalu reversibel. Jika i = j, hasilnya (1 + c)Rᵢ dan tidak reversibel saat c = −1. Penskalaan baris berbeda dan mensyaratkan c ≠ 0.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan kelipatan baris untuk meniadakan entri menjadi langkah sistematis eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>D. Ruas kanan mengikuti operasi yang sama</h3></summary>
<p><strong>Catatan:</strong> Kolom konstanta merupakan bagian dari persamaan, bukan catatan terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengoperasikan matriks diperluas secara konsisten, menghitung perubahan ruas kanan, dan mengenali kesalahan saat kolom konstanta diabaikan.</p>
<h4>Poin bahasan</h4>
<p>Setiap baris mewakili persamaan lengkap. Operasi berlaku pada seluruh entri baris sasaran. Mengubah koefisien tanpa memperbarui ruas kanan sesuai aturan umumnya menghasilkan sistem berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks diperluas [A | b] memuat matriks koefisien A dan kolom ruas kanan b. Baris [aᵢ₁, …, aᵢₙ | bᵢ] menyatakan aᵢ₁x₁ + ⋯ + aᵢₙxₙ = bᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Rᵢ ← Rᵢ + cRⱼ, koefisien menjadi aᵢₖ + caⱼₖ dan ruas kanan menjadi bᵢ + cbⱼ. Baca baris hasil sebagai persamaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sistem 2x + 3y = 8 dan 5x − y = 4 memiliki baris [2, 3 | 8], [5, −1 | 4]. Terapkan R₂ ← R₂ − 2R₁. Karena 2R₁ = [4, 6 | 16], baris baru [1, −7 | −12] menyatakan x − 7y = −12. Bersama persamaan pertama, x = 7y − 12 memberi 17y = 32, sehingga y = 32/17 dan x = 20/17. Pemeriksaan: 2(20/17) + 3(32/17) = 8 dan 5(20/17) − 32/17 = 4.</p>
<p>Latihan: Pada 3x + 2y = 7 dan 4x − 3y = 6, lakukan R₂ ← R₂ − R₁. Tuliskan baris dan persamaan baru, termasuk perubahan ruas kanan.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya membaca persamaan dari matriks diperluas, bukan merepresentasikan operasi dengan matriks elementer. Garis pemisah [A | b] tidak membatasi operasi baris.</p>
<h4>Keterkaitan</h4>
<p>Memperbarui ruas kanan dengan benar penting dalam setiap jejak eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>E. Membatalkan operasi untuk membuktikan kesetaraan</h3></summary>
<p><strong>Catatan:</strong> Operasi maju dan inversnya membuktikan bahwa tidak ada solusi yang hilang atau bertambah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kesetaraan dua sistem dengan menunjukkan inklusi himpunan solusi dalam dua arah.</p>
<h4>Poin bahasan</h4>
<p>Sistem ekuivalen jika himpunan solusinya sama, bukan sekadar memiliki satu solusi bersama. Setiap operasi baris elementer mempunyai invers yang sah. Menguji satu tupel hanya memeriksa satu contoh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis S(A, b) = {x : Ax = b}. Dua sistem ekuivalen jika S(A, b) = S(A′, b′), yakni setiap himpunan terkandung dalam yang lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk langkah S → S′, tunjukkan setiap solusi S memenuhi S′. Gunakan operasi invers untuk menunjukkan setiap solusi S′ memenuhi S. Kedua inklusi membuktikan kesamaan himpunan; pada penskalaan, pastikan c ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada x + 2y = 9 dan 4x − y = 3, lakukan R₂ ← R₂ − 4R₁. Baris [4, −1 | 3] − 4[1, 2 | 9] = [0, −9 | −33], sehingga y = 11/3 dan x = 5/3. Inversnya R₂ ← R₂ + 4R₁. Setiap solusi awal memenuhi persamaan hasil karena persamaan kedua dikurangi empat kali persamaan pertama; operasi invers memulihkan persamaan kedua. Pemeriksaan: 5/3 + 2(11/3) = 9 dan 4(5/3) − 11/3 = 3.</p>
<p>Latihan: Pada 2x − y = 1 dan 3x + 4y = 18, lakukan R₂ ← R₂ − (3/2)R₁. Tuliskan inversnya dan jelaskan kedua inklusi himpunan solusi.</p>
<h4>Batas Cakupan</h4>
<p>Bukti berlaku untuk operasi reversibel. Memeriksa beberapa tupel tidak menggantikan argumen yang berlaku bagi setiap solusi.</p>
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
<p>Baris mewakili persamaan, kolom mewakili variabel. Menukar baris hanya menyusun ulang persamaan. Menukar kolom mengubah koefisien yang melekat pada variabel; jika label ikut ditukar, koordinat solusi harus ditafsirkan ulang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam urutan x₁, …, xₙ, kolom ke-j berisi koefisien xⱼ. Pertukaran kolom menukar koefisien variabel pada setiap persamaan; pelabelan ulang juga menukar makna koordinat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan urutan variabel, tulis sistem sebelum dan sesudah pertukaran dengan label tetap, lalu hitung solusinya. Bedakan perubahan himpunan solusi dari pertukaran koordinat akibat pelabelan ulang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sistem 2x + y = 6 dan 3x + 2y = 11 memiliki solusi (x, y) = (1, 4). Setelah kolom ditukar dengan label tetap, sistemnya x + 2y = 6 dan 2x + 3y = 11. Solusi baru (4, 1), sebab 4 + 2 = 6 dan 8 + 3 = 11. Jadi himpunan solusi dengan label tetap berubah; koordinatnya tampak bertukar karena koefisien x dan y ikut bertukar.</p>
<p>Latihan: Sistem 3x + 2y = 12 dan x + 4y = 14 memiliki solusi x = 2 dan y = 3. Tukar kedua kolom koefisien dengan label tetap, tentukan solusi baru, dan jelaskan hubungannya dengan solusi semula.</p>
<h4>Batas Cakupan</h4>
<p>Metode utama memakai operasi baris elementer. Subbab ini membedakan makna pertukaran kolom tanpa mengembangkan teori transformasi kolom.</p>
<h4>Keterkaitan</h4>
<p>Makna kolom mengikuti urutan variabel yang ditetapkan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Matriks diperbesar dan bentuk eselon</h2></summary>

<p><strong>Catatan:</strong> Bentuk eselon baris (REF) membantu membaca ukuran sistem, posisi pivot, dan baris terakhir. Periksa matriks diperbesar agar koefisien dan konstanta tetap terlihat.</p>

<details>
<summary><h3>A. Membaca ukuran matriks diperbesar</h3></summary>
<p><strong>Catatan:</strong> Cocokkan kolom koefisien dengan urutan variabel; kolom konstanta bukan variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan m persamaan dan n variabel dengan ukuran matriks koefisien, vektor konstanta, dan matriks diperbesar; setiap baris mewakili satu persamaan.</p>
<h4>Poin bahasan</h4>
<p>m persamaan memberi m baris; n variabel memberi n kolom koefisien; b memiliki m entri; [A | b] berukuran m×(n+1). Kolom terakhir memuat konstanta pada sistem persegi maupun persegi panjang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk sistem linear, A ∈ ℝ<sup>m×n</sup>, b ∈ ℝ<sup>m</sup>, x ∈ ℝ<sup>n</sup>, dan Ax = b. Matriks diperbesar [A | b] ∈ ℝ<sup>m×(n+1)</sup>; baris ke-i memuat koefisien serta konstanta persamaan ke-i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan m, n, dan urutan variabel. Susun A dari koefisien dan b dari konstanta sesuai urutan; bentuk [A | b]. Periksa ukurannya: A m×n, b memiliki m entri, [A | b] m×(n+1). Isi 0 untuk variabel yang tidak muncul.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sistem 2x−y+3z=7 dan x+4y−z=−2, dengan urutan x,y,z, memberi A=[[2,−1,3],[1,4,−1]], berukuran 2×3; b=[7,−2]ᵀ, berukuran 2×1; dan [A | b]=[[2,−1,3,7],[1,4,−1,−2]], berukuran 2×4. Ada dua baris persamaan dan satu kolom konstanta tambahan. Latihan: Tuliskan A, b, dan [A | b], beserta ukurannya, untuk 3u+2v=5, −u+4v=6, 2u−v=−1.</p>
<h4>Batas Cakupan</h4>
<p>Matriks menyimpan koefisien dan konstanta. Bagian ini membahas pembentukan dan ukuran; operasi baris serta himpunan solusi dibahas kemudian.</p>
<h4>Keterkaitan</h4>
<p>Ukuran A menunjukkan Ax menerima vektor di ℝⁿ dan menghasilkan vektor di ℝᵐ, landasan transformasi linear (Bab 11A). Ax=b menjadi landasan operasi baris (Bab 5). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Entri pemimpin dan baris nol</h3></summary>
<p><strong>Catatan:</strong> Pindai hingga kolom konstanta agar kontradiksi terlihat. Entri pemimpin ialah entri tak nol paling kiri; posisinya belum tentu pivot variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan entri tak nol pertama tiap baris, mengenali baris nol, dan menafsirkan pemimpin di kolom konstanta.</p>
<h4>Poin bahasan</h4>
<p>Pindai baris dari kiri ke kanan. Baris semua nol tidak memiliki pemimpin. Pemimpin di kolom koefisien dapat menjadi pivot variabel; di kolom konstanta menandakan kontradiksi. Pivot ialah posisi utama dalam susunan hasil eliminasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada baris (a₁,…,aₙ;c), pemimpin bagian koefisien ialah aⱼ untuk indeks terkecil j dengan aⱼ≠0, jika ada. Jika semua aⱼ=0 tetapi c≠0, baris menyatakan 0=c dan pemimpinnya di kolom konstanta. Jika c=0 juga, baris itu baris nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa setiap entri [A | b] hingga kolom terakhir. Catat kolom entri tak nol pertama atau tandai baris nol. Jika pemimpin di kolom n+1, tulis 0=c dengan c≠0; kolom konstanta bukan variabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Baris (0,−3,5;8) memiliki pemimpin −3 di kolom 2 dan menyatakan −3x₂+5x₃=8. Baris (0,0,0;−6) menyatakan 0=−6, kontradiksi dengan pemimpin di kolom konstanta. Baris (0,0,0;0) tidak memiliki pemimpin dan menyatakan 0=0. Latihan: Tentukan pemimpin atau status baris, lalu tulis persamaannya, untuk (4,0,−2;1), (0,0,7;−3), dan (0,0,0;0).</p>
<h4>Batas Cakupan</h4>
<p>Pemimpin di kolom konstanta bukan variabel baru; baris itu membuat sistem tidak konsisten. Banyaknya solusi dan kriteria konsistensi dibahas bersama rank dan ruang solusi.</p>
<h4>Keterkaitan</h4>
<p>Pemindaian seluruh baris mendukung pembacaan hasil eliminasi. Pivot pada kolom konstanta menjelaskan kemungkinan rank matriks diperbesar melebihi rank matriks koefisien (Bab 10B). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>C. Syarat bentuk eselon baris</h3></summary>
<p><strong>Catatan:</strong> REF memenuhi syarat tertentu, bukan harus diagonal; pivot tidak harus 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji REF melalui urutan baris, pergeseran pivot, dan entri di bawah pivot, tanpa mensyaratkan pivot 1 atau nol di atasnya.</p>
<h4>Poin bahasan</h4>
<p>Baris nol berada di bawah baris tak nol; posisi pivot bergeser ke kanan; entri di bawah pivot nol. Pivot boleh bukan 1 dan entri di atasnya boleh tak nol dalam REF; RREF lebih ketat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks berada dalam REF jika baris nol berada di bawah baris tak nol, posisi pivot tiap baris tak nol bergeser ke kanan, dan entri di bawah pivot nol. REF tidak mengharuskan pivot 1 atau entri di atasnya nol; syarat terakhir berlaku pada RREF.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Temukan pemimpin tiap baris tak nol. Pastikan baris nol tidak di atas baris tak nol; untuk posisi pivot p₁,p₂,…, pastikan p₁&lt;p₂&lt;…; lalu periksa entri di bawah tiap pivot. Catat letak syarat yang gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada [[3,−2,5],[0,−4,1],[0,0,0]], pivot 3 di kolom 1 dan −4 di kolom 2; baris nol berada di bawahnya dan entri di bawah kedua pivot nol. Matriks ini REF, meski pivot bukan 1 dan ada entri tak nol di atas pivot kolom 2. Sebaliknya, [[0,2,1],[5,0,3]] bukan REF: posisi pivot bergeser dari kolom 2 ke kolom 1, bukan ke kanan. Latihan: Uji [[2,1,0],[0,0,−5],[0,0,0]] dan [[1,4,2],[0,3,−1],[0,2,6]] terhadap syarat REF.</p>
<h4>Batas Cakupan</h4>
<p>REF tidak mewajibkan pivot 1 ataupun nol di atas pivot. Eliminasi maju dapat berhenti pada REF; eliminasi balik dapat menghasilkan RREF.</p>
<h4>Keterkaitan</h4>
<p>REF lazim dihasilkan eliminasi Gauss (Bab 5) dan dapat dilanjutkan dengan eliminasi balik (Bab 6A); RREF memudahkan pembacaan solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>D. Kolom yang dilewati saat mencari pivot</h3></summary>
<p><strong>Catatan:</strong> Pivot tidak harus di diagonal. Kolom tanpa pivot tetap memuat informasi tentang variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melanjutkan eliminasi saat kolom kandidat tidak memiliki pivot, mengenali kolom bebas, dan membedakan kolom variabel dari kolom konstanta.</p>
<h4>Poin bahasan</h4>
<p>Cari pivot pada atau di bawah baris aktif. Jika semua entri bagian aktif suatu kolom nol, lewati kolom. Setelah memilih pivot, nolkan entri di bawahnya dan majukan baris aktif. Kolom variabel tanpa pivot menjadi kolom bebas jika sistem konsisten; kolom konstanta tetap diperiksa untuk kontradiksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Baris aktif ialah baris pertama yang belum memiliki pivot. Kolom kandidat dilewati bila semua entri pada atau di bawah baris aktif nol. Kolom variabel tanpa pivot disebut kolom bebas setelah matriks mencapai REF; ini tidak menjamin sistem konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari baris r=1 dan kolom j=1 pada [A | b]. Jika kolom j memiliki entri tak nol pada atau di bawah r, pilih pivot, tukar baris bila perlu, lalu gunakan Rᵢ←Rᵢ−(aᵢⱼ/aᵣⱼ)Rᵣ untuk meniadakan entri di bawahnya. Majukan r dan j. Jika tidak ada entri tak nol, lewati j tanpa memajukan r. Setelah kolom variabel diperiksa, cari baris kontradiksi di kolom konstanta.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk [[0,2,1,5],[0,4,3,11]], kolom variabel 1 dilewati. Pivot pertama bernilai 2 di kolom 2. Dengan R₂←R₂−2R₁, baris kedua menjadi (0,0,1;1), sehingga hasilnya [[0,2,1,5],[0,0,1,1]]. Matriks berada dalam REF, dengan pivot di kolom 2 dan 3, tanpa baris kontradiksi. Latihan: Lakukan eliminasi maju pada [[0,3,−1,4],[0,6,2,10]]; tentukan kolom yang dilewati, posisi pivot, dan apakah ada baris kontradiksi.</p>
<h4>Batas Cakupan</h4>
<p>Kolom nol pertama tidak berarti sistem tanpa solusi; konsistensi ditentukan dengan memeriksa baris berkoefisien nol dan konstanta tak nol.</p>
<h4>Keterkaitan</h4>
<p>Kolom variabel tanpa pivot menjadi variabel bebas dalam parameterisasi solusi jika sistem konsisten (Bab 7A). Melewati kolom untuk mencari pivot berikutnya merupakan bagian eliminasi Gauss (Bab 5). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

<details>
<summary><h3>E. Baris kontradiksi dan baris identitas</h3></summary>
<p><strong>Catatan:</strong> Baris berkoefisien nol dapat menyatakan identitas atau kontradiksi; periksa kolom konstanta untuk membedakannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan identitas 0=0 dari kontradiksi 0=c dengan c≠0, serta menyimpulkan bahwa satu kontradiksi membuat sistem tidak konsisten.</p>
<h4>Poin bahasan</h4>
<p>Baris (0,…,0;0) menyatakan identitas dan tidak menambah kendala; baris (0,…,0;c), c≠0, menyatakan kontradiksi. Identitas dapat diabaikan saat membaca kendala baru, tetapi kontradiksi meniadakan solusi sistem, berapa pun banyaknya variabel bebas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam [A | b], baris (0,…,0;c) mewakili 0=c. Jika c=0, baris itu identitas atau baris nol; jika c≠0, baris itu kontradiksi. Sistem konsisten jika dan hanya jika bentuk eselon yang ekuivalen baris dengannya tidak memuat kontradiksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setelah eliminasi, periksa tiap baris. Jika koefisien variabel tidak semuanya nol, baris masih membatasi variabel. Jika semuanya nol, c=0 memberi identitas, sedangkan c≠0 memberi kontradiksi dan berarti tidak ada solusi. Tentukan pivot dan variabel bebas hanya setelah memastikan tidak ada kontradiksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sistem x+y=2, 2x+2y=4, dan 3x+3y=7 memiliki matriks diperbesar 3×3, [[1,1,2],[2,2,4],[3,3,7]]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−3R₁, lalu tukar baris 2 dan 3. Hasil REF ialah [[1,1,2],[0,0,1],[0,0,0]]. Baris kedua menyatakan 0=1 (kontradiksi); baris ketiga menyatakan 0=0 (identitas). Jadi sistem tidak konsisten. Latihan: Eliminasi baris pada 2p−q=1, 4p−2q=2, dan 6p−3q=5; tentukan baris akhir serta konsistensinya.</p>
<h4>Batas Cakupan</h4>
<p>Baris kontradiksi membuat seluruh sistem tidak mempunyai solusi, meskipun baris lain menyisakan variabel bebas. Dimensi ruang solusi dan parameterisasi lengkap dibahas tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Periksa kontradiksi sebelum menghitung parameter (Bab 10D) dan saat mengaudit konsistensi (Bab 18C). Kriterianya berkaitan dengan perbandingan rank A dan [A | b] (Bab 10B). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

</details>
<details>
<summary><h2>Bab 5: Eliminasi Gauss dan substitusi balik</h2></summary>
<p><strong>Catatan:</strong> Eliminasi maju mengubah sistem menjadi bentuk eselon baris (REF); substitusi balik menentukan variabel dari baris terbawah ke atas. Catat operasi dan hasil antara agar dapat ditelusuri.</p>

<details>
<summary><h3>A. Memilih pivot tak nol</h3></summary>
<p><strong>Catatan:</strong> Pertukaran baris memungkinkan eliminasi saat calon pivot nol dan tidak mengubah himpunan solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pivot tak nol dalam blok aktif, memilih baris yang dipindah, dan membedakan pertukaran baris dari kolom.</p>
<h4>Poin bahasan</h4>
<p>Calon pivot berada pada perpotongan baris dan kolom aktif. Jika nol, periksa baris di bawahnya pada kolom yang sama. Jika semua nol, lanjutkan ke kolom koefisien berikutnya. Pertukaran baris mempertahankan solusi; pertukaran kolom mengubah urutan variabel. Pertahankan pecahan eksak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada matriks diperbesar [A | b], pivot ialah p = aᵢⱼ ≠ 0. Rᵢ ↔ Rₖ menyatakan pertukaran baris i dan k. Kolom konstanta bukan kolom pivot variabel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa aᵢⱼ. Jika tak nol, tetapkan p = aᵢⱼ. Jika nol, cari k &gt; i dengan aₖⱼ ≠ 0 dan lakukan Rᵢ ↔ Rₖ. Jika tidak ada, jangan membagi dengan nol; lanjutkan ke kolom koefisien berikutnya. Catat pertukaran; jangan menukar kolom.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk [[0, 2 | 4], [1, 3 | 7]], entri pertama kolom pertama nol, tetapi entri di bawahnya 1. Lakukan R₁ ↔ R₂: [[1, 3 | 7], [0, 2 | 4]]. Pivot pertama 1 pada posisi (1,1). Sistem memberi 2y = 4, jadi y = 2; lalu x + 3(2) = 7, jadi x = 1. Jawaban akhir: (x, y) = (1, 2).<br><strong>Latihan:</strong> Pada [[0, −2 | 6], [4, 1 | 9]], tentukan operasi untuk memperoleh pivot pertama tak nol dan matriks hasilnya. Apakah pertukaran kolom diperlukan?</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pivot dalam eliminasi eksak; pivot parsial untuk mengurangi galat pembulatan dibahas pada bab numerik. Kolom tanpa entri tak nol pada baris tersedia dilewati.</p>
<h4>Keterkaitan</h4>
<p>Pertukaran baris ialah operasi elementer (Bab 3A). Sistem berparameter yang memerlukan pertukaran dibahas pada Bab 12E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2.</p>
</details>

<details>
<summary><h3>B. Menghilangkan entri di bawah pivot</h3></summary>
<p><strong>Catatan:</strong> Pengali eliminasi ditentukan agar entri sasaran menjadi nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pengali, menerapkannya pada seluruh baris augmented, dan memeriksa hasil.</p>
<h4>Poin bahasan</h4>
<p>Pengali ialah entri sasaran dibagi pivot. Operasi berlaku pada seluruh baris, termasuk kolom konstanta; baris pivot tetap. Periksa entri sasaran dan ruas kanan, serta pertahankan pecahan eksak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika p = aᵢⱼ ≠ 0 dan entri sasaran aₖⱼ, pengali mₖᵢ = aₖⱼ/p. Operasi Rₖ ← Rₖ − mₖᵢRᵢ memberi aₖⱼ − mₖᵢp = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan p ≠ 0. Untuk setiap baris k di bawah pivot, hitung mₖᵢ = aₖⱼ/p dan lakukan Rₖ ← Rₖ − mₖᵢRᵢ pada seluruh kolom. Verifikasi nol di kolom pivot.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Hilangkan 6 di bawah pivot 3 pada [[3, 2 | 7], [6, −1 | 8]]. Pengali m = 6/3 = 2. Lakukan R₂ ← R₂ − 2R₁: (6, −1, 8) − 2(3, 2, 7) = (0, −5, −6). Hasilnya [[3, 2 | 7], [0, −5 | −6]]. Dari −5y = −6 diperoleh y = 6/5; kemudian 3x + 2(6/5) = 7, sehingga x = 23/15. Jawaban akhir: (x, y) = (23/15, 6/5).<br><strong>Latihan:</strong> Pada [[4, −3 | 5], [−8, 2 | −10]], hitung pengali eliminasi, lakukan satu operasi untuk menghilangkan entri di bawah pivot, dan tuliskan matriks hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Hitungan memakai aritmetika eksak; pembulatan dan analisis galat tidak dibahas. Operasi diterapkan pada seluruh baris, bukan hanya kolom pivot.</p>
<h4>Keterkaitan</h4>
<p>Operasi baris elementer dapat dibalik (Bab 3C); eliminasi berulang pada blok tersisa dibahas pada Bab 5C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>C. Mengulang proses pada blok tersisa</h3></summary>
<p><strong>Catatan:</strong> Eliminasi beberapa variabel mengulang proses pada blok aktif yang makin kecil; nol yang terbentuk harus tetap terjaga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melaksanakan eliminasi maju bertahap, memperbarui blok aktif, mempertahankan nol, dan mengenali REF yang siap diselesaikan dengan substitusi balik.</p>
<h4>Poin bahasan</h4>
<p>Hilangkan entri di bawah setiap pivot. Blok aktif berikutnya berada di baris bawah dan kolom kanan pivot. Pertukaran baris mungkin diperlukan lagi. Tempatkan baris nol di bawah baris tak nol. Berhenti saat tak ada pivot yang dapat dipilih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Blok aktif ialah bagian yang belum diproses: baris di bawah pivot terakhir dan kolom koefisien di kanannya. REF memiliki baris nol di bawah baris tak nol, pivot bergeser ke kanan pada tiap baris berikutnya, dan nol di bawah setiap pivot.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih pivot tak nol dalam blok aktif; jika perlu, tukar baris. Hilangkan entri di bawahnya dengan Rₖ ← Rₖ − (aₖⱼ/p)Rᵢ. Majukan baris aktif dan lanjutkan di kolom kanan pivot. Setelah mencapai REF, mulai dari baris tak nol terbawah dan gunakan xᵢ = (bᵢ − ∑ⱼ&gt;ᵢ aᵢⱼxⱼ)/aᵢᵢ jika aᵢᵢ ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Selesaikan x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2. Matriks awal [[1, 1, 1 | 6], [2, −1, 1 | 3], [1, 2, −1 | 2]]. Lakukan R₂ ← R₂ − 2R₁ dan R₃ ← R₃ − R₁, menghasilkan [[1, 1, 1 | 6], [0, −3, −1 | −9], [0, 1, −2 | −4]]. Lalu R₃ ← R₃ + (1/3)R₂, menghasilkan REF [[1, 1, 1 | 6], [0, −3, −1 | −9], [0, 0, −7/3 | −7]]. Substitusi balik: z = 3, −3y − 3 = −9 sehingga y = 2, dan x + 2 + 3 = 6 sehingga x = 1. Jawaban akhir: (x, y, z) = (1, 2, 3); substitusi ke sistem asal memberi ruas kiri 6, 3, dan 2.<br><strong>Latihan:</strong> Selesaikan x + y + z = 5, 2x − y = 1, x + 2y + z = 6. Tuliskan REF sebelum substitusi balik.</p>
<h4>Batas Cakupan</h4>
<p>Eliminasi tidak selalu menghasilkan pivot pada setiap variabel. Dapat muncul baris nol, variabel bebas, atau baris yang menunjukkan ketidakkonsistenan; penentuan seluruh himpunan solusi dibahas pada topik konsistensi dan ruang solusi.</p>
<h4>Keterkaitan</h4>
<p>Proses ini menerapkan bentuk eselon pada Bab 4C dan menyiapkan substitusi balik pada Bab 5D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>D. Substitusi balik pada sistem segitiga</h3></summary>
<p><strong>Catatan:</strong> Baca persamaan dari bawah ke atas agar variabel yang diperlukan sudah diketahui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan sistem segitiga atas mulai dari baris terbawah dan mengenali baris yang memuat variabel bebas.</p>
<h4>Poin bahasan</h4>
<p>Baris terbawah menentukan variabel paling kanan jika koefisiennya tak nol. Gunakan nilainya pada baris di atas, kurangi ruas kanan dengan kontribusi variabel yang diketahui, lalu bagi dengan pivot. Pivot nol bukan pembagi; nyatakan variabel bebas sebagai parameter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sistem segitiga atas berbentuk aᵢᵢxᵢ + ∑ⱼ&gt;ᵢ aᵢⱼxⱼ = bᵢ, untuk i = 1, …, n. Jika setiap aᵢᵢ ≠ 0, substitusi balik menghitung xₙ, xₙ₋₁, …, x₁ dengan xᵢ = (bᵢ − ∑ⱼ&gt;ᵢ aᵢⱼxⱼ)/aᵢᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung xₙ = bₙ/aₙₙ. Untuk i = n − 1, …, 1, kurangi bᵢ dengan ∑ⱼ&gt;ᵢ aᵢⱼxⱼ, lalu bagi dengan aᵢᵢ. Jika koefisien diagonal nol, periksa konsistensi atau variabel bebas; jangan membaginya.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Selesaikan x + 2y − z = 4, y + 3z = 10, 2z = 6. Dari baris terbawah, z = 3; lalu y + 9 = 10, sehingga y = 1; akhirnya x + 2 − 3 = 4, sehingga x = 5. Jawaban akhir: (x, y, z) = (5, 1, 3). Pemeriksaan memberi 4, 10, dan 6 pada ruas kiri.<br><strong>Latihan:</strong> Selesaikan 2x − y + z = 1, 3y + 2z = 11, 4z = 8. Tuliskan nilai variabel dalam urutan z, y, x sebelum menyatakan tupel solusi.</p>
<h4>Batas Cakupan</h4>
<p>Rumus pembagian langsung berlaku untuk pivot tak nol. Jika ada variabel bebas, nyatakan variabel pivot sebagai fungsi parameter; jangan menetapkan nilai variabel bebas tanpa syarat tambahan.</p>
<h4>Keterkaitan</h4>
<p>Substitusi balik mengikuti eliminasi maju pada Bab 5C. Periksa kandidat pada sistem asal seperti dibahas pada Bab 5E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>E. Memeriksa solusi pada sistem asal</h3></summary>
<p><strong>Catatan:</strong> Periksa kandidat pada sistem asal, bukan hanya matriks antara, untuk menemukan kesalahan hitung, tanda, atau penyalinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji kandidat pada setiap persamaan, menghitung residu, dan membedakan verifikasi satu solusi dari pembuktian bahwa semua solusi telah ditemukan.</p>
<h4>Poin bahasan</h4>
<p>Residu ialah selisih ruas kiri dan kanan. Semua residu nol berarti kandidat memenuhi sistem; satu residu tak nol menolaknya. Pemeriksaan mendeteksi kesalahan, tetapi kandidat yang lolos belum membuktikan kelengkapan solusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A𝑥 = b dan kandidat 𝑥̂, residu r = A𝑥̂ − b. Komponen rᵢ ialah ruas kiri persamaan ke-i setelah substitusi dikurangi ruas kanannya. Kandidat merupakan solusi tepat jika dan hanya jika r = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan semua komponen kandidat ke setiap persamaan asal. Hitung rᵢ = ruas kiri − ruas kanan, lalu susun r = (r₁, …, rₘ). Jika semua rᵢ = 0, kandidat solusi; jika ada rᵢ ≠ 0, bukan solusi. Gunakan eliminasi untuk menentukan apakah ada solusi lain.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Uji (x, y) = (3, 2) pada 2x + y = 8 dan x − y = 1. Residu pertama: 2(3) + 2 − 8 = 0. Residu kedua: 3 − 2 − 1 = 0. Jadi r = (0, 0), dan kandidat adalah solusi. Ini tidak membuktikan bahwa solusi tersebut tunggal.<br><strong>Latihan:</strong> Hitung vektor residu untuk (u, v) = (2, −1) pada 3u + 2v = 4 dan u − 4v = 6. Tentukan apakah kandidat solusi.</p>
<h4>Batas Cakupan</h4>
<p>Residu nol membuktikan kandidat memenuhi sistem, bukan bahwa solusi tunggal atau seluruh solusi ditemukan. Kelengkapan ditentukan dari hasil eliminasi, variabel pivot, dan variabel bebas.</p>
<h4>Keterkaitan</h4>
<p>Uji substitusi menerapkan pemeriksaan tupel solusi pada Bab 1C dan digunakan kembali pada Bab 19A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>F. Membandingkan urutan eliminasi</h3></summary>
<p><strong>Catatan:</strong> Urutan eliminasi berbeda dapat menghasilkan matriks antara berbeda. Operasi yang sah tetap mempertahankan himpunan solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan dua urutan eliminasi, menjelaskan perbedaan hasil antara, dan memastikan kedua jalur memberi solusi sama.</p>
<h4>Poin bahasan</h4>
<p>Pilihan pivot dan pertukaran baris dapat mengubah koefisien antara serta pecahan. Operasi baris elementer mempertahankan solusi. REF tidak harus tunggal, sedangkan RREF suatu matriks tunggal. Bandingkan jejak dan hasil akhir; pengaruh pivot terhadap galat pembulatan ialah persoalan numerik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua matriks diperbesar ekuivalen baris jika salah satunya diperoleh dari yang lain melalui operasi baris elementer; keduanya memiliki himpunan solusi sama. REF dapat berbeda menurut urutan operasi, sedangkan RREF suatu matriks bersifat tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari matriks diperbesar sama. Pilih dua urutan eliminasi yang sah, misalnya dengan pertukaran baris. Catat operasi dan pastikan pivot tak nol. Lanjutkan hingga sistem dapat diselesaikan, lalu bandingkan himpunan solusi. Jika bentuk antara berbeda, gunakan ekuivalensi baris dan substitusi balik untuk memeriksa hasil.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Bandingkan eliminasi untuk 3x + y = 7 dan x + 2y = 4. Dengan baris pertama sebagai pivot, [[3, 1 | 7], [1, 2 | 4]] menjadi [[3, 1 | 7], [0, 5/3 | 5/3]] melalui R₂ ← R₂ − (1/3)R₁. Maka y = 1 dan x = 2. Dengan baris kedua sebagai pivot, tukar baris menjadi [[1, 2 | 4], [3, 1 | 7]], lalu R₂ ← R₂ − 3R₁ menghasilkan [[1, 2 | 4], [0, −5 | −5]]. Maka y = 1 dan x = 2. Jawaban akhir kedua jalur: (x, y) = (2, 1). Pemeriksaan: 3(2) + 1 = 7 dan 2 + 2(1) = 4.<br><strong>Latihan:</strong> Untuk 2p + q = 8 dan p − 3q = −7, selesaikan dengan dua pilihan baris pivot pertama yang berbeda. Catat matriks antara dan bandingkan solusi akhir.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan memakai aljabar eksak. Faktorisasi LU serta pengaruh pemilihan pivot terhadap stabilitas, pembulatan, dan galat komputasi tidak dibahas terperinci.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan REF dikontraskan dengan keunikan RREF pada Bab 6E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Gauss–Jordan dan eselon tereduksi</h2></summary>

<p><strong>Catatan:</strong> Reduksi Gauss–Jordan menghasilkan bentuk eselon baris tereduksi (RREF), yang memudahkan pembacaan relasi antarvariabel. Banyaknya solusi ditentukan oleh sistem, bukan jalur reduksinya.</p>

<details>
<summary><h3>A. Menormalkan pivot menjadi satu</h3></summary>
<p><strong>Catatan:</strong> Normalisasi membuat pivot bernilai satu; langkah ini berbeda dari eliminasi yang cukup menghasilkan bentuk eselon baris (REF).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah pivot tak nol menjadi satu dengan membagi seluruh entri baris, termasuk ruas kanan, serta menjelaskan mengapa solusi tidak berubah.</p>
<h4>Poin bahasan</h4>
<p>Operasi skala Rᵢ ← cRᵢ hanya sah jika c ≠ 0. Jika pivot p ≠ 0, gunakan Rᵢ ← Rᵢ/p. Skalakan semua entri baris, termasuk kolom konstanta. Nilai entri lain berubah, tetapi persamaan tetap ekuivalen karena kedua ruas dikalikan faktor tak nol yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Normalisasi pivot p pada baris i ditulis Rᵢ ← Rᵢ/p dan membagi setiap entri baris itu dengan p. Pada matriks diperbesar [A | b], operasi berlaku pada bagian A maupun b. Pivot adalah entri pemimpin tak nol pada baris tak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Temukan p ≠ 0, bagi setiap entri baris dengan p, lalu pastikan pivot menjadi p/p = 1 dan ruas kanan ikut dibagi. Secara umum, (a₁,…,p,…,aₙ | d) → (a₁/p,…,1,…,aₙ/p | d/p).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Normalisasikan (0, −3 | −6). Pivotnya −3, sehingga R₁ ← R₁/(−3). Entri hasilnya 0/(−3) = 0, (−3)/(−3) = 1, dan (−6)/(−3) = 2. Jadi (0, 1 | 2), atau y = 2. Pemeriksaan: mengalikan baris hasil dengan −3 mengembalikan (0, −3 | −6). Latihan: Normalisasikan (4, 0, −8 | 12) dengan pivot pertamanya; tulis baris hasil dan persamaannya.</p>
<h4>Batas Cakupan</h4>
<p>Pivot satu tidak diwajibkan dalam REF, tetapi setiap pivot RREF harus satu. Normalisasi saja belum menghasilkan RREF: entri lain pada kolom pivot perlu dihilangkan dan urutan baris tetap diperiksa.</p>
<h4>Keterkaitan</h4>
<p>Operasi skala baris menyiapkan pivot untuk eliminasi ke atas pada Bab 6B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.3.</p>
</details>

<details>
<summary><h3>B. Menghilangkan entri di atas pivot</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan entri di atas pivot menyelesaikan kolom pivot. Kolom tanpa pivot tetap boleh memuat entri tak nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melanjutkan REF menuju RREF dengan menghilangkan entri di atas setiap pivot, sehingga persamaan dapat dibaca tanpa substitusi balik terpisah.</p>
<h4>Poin bahasan</h4>
<p>Dalam RREF, pivot satu adalah satu-satunya entri tak nol di kolomnya. Kerjakan dari pivot terbawah ke teratas dan skalakan seluruh baris, termasuk kolom konstanta. Kolom tanpa pivot tidak perlu dibersihkan; variabel pada kolom itu mungkin bebas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika pivot satu berada di posisi (k, j), untuk menghilangkan entri aᵢⱼ di atasnya gunakan Rᵢ ← Rᵢ − aᵢⱼRₖ. Kolom pivot adalah kolom yang memuat pivot.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari REF dan normalkan pivot bila perlu. Pilih pivot terbawah; untuk setiap entri aᵢⱼ tak nol di atasnya, lakukan Rᵢ ← Rᵢ − aᵢⱼRₖ. Ulangi ke atas, lalu periksa kolom pivot, nilai pivot, dan posisi baris nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada [[1, 2, 5], [0, 1, 3]], kolom terakhir menyatakan ruas kanan. Entri di atas pivot kedua adalah 2. Lakukan R₁ ← R₁ − 2R₂: (1, 2 | 5) − 2(0, 1 | 3) = (1, 0 | −1). Hasilnya [[1, 0, −1], [0, 1, 3]], sehingga x = −1 dan y = 3. Pemeriksaan: −1 + 2(3) = 5 dan 3 = 3. Latihan: Terapkan eliminasi ke atas pada [[1, −3, 4], [0, 1, −2]]; tentukan nilai kedua variabel.</p>
<h4>Batas Cakupan</h4>
<p>Kolom tanpa pivot tidak harus nol. Kolom variabel tanpa pivot dapat menunjukkan variabel bebas, jadi RREF tidak selalu memberi nilai tunggal untuk setiap variabel.</p>
<h4>Keterkaitan</h4>
<p>Kolom pivot yang bersih memudahkan pembacaan variabel pivot; variabel bebas dibahas pada Bab 7A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.3, §1.5.</p>
</details>

<details>
<summary><h3>C. Menguji seluruh syarat RREF</h3></summary>
<p><strong>Catatan:</strong> Pivot satu atau tampilan diagonal saja tidak cukup untuk memastikan RREF. Periksa seluruh syarat eselon dan kebersihan kolom pivot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan apakah matriks berada dalam RREF dengan memeriksa baris nol, urutan pivot, nilai pivot, dan entri lain pada kolom pivot.</p>
<h4>Poin bahasan</h4>
<p>Baris nol harus berada di bawah baris tak nol. Posisi pivot bergerak ke kanan dari baris ke baris; setiap pivot bernilai satu dan menjadi satu-satunya entri tak nol pada kolomnya. Entri tak nol pada kolom tanpa pivot tidak menggagalkan RREF.</p>
<h4>Definisi &amp; notasi</h4>
<p>RREF (bentuk eselon baris tereduksi) memenuhi semua syarat REF, dengan tambahan bahwa setiap pivot bernilai satu dan merupakan satu-satunya entri tak nol di kolomnya. Pada matriks diperbesar, periksa juga kolom konstanta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa dari atas ke bawah: letak baris nol; pergeseran posisi pivot ke kanan; nilai setiap pivot; lalu semua entri lain pada kolom pivot. Jika satu syarat gagal, matriks belum RREF dan perlu direduksi lagi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uji [[1, 2, 0, 4], [0, 1, 3, 2]], dengan kolom terakhir sebagai ruas kanan. Pivot bergerak dari kolom pertama ke kedua dan keduanya satu, tetapi entri 2 di atas pivot kedua tidak nol. Lakukan R₁ ← R₁ − 2R₂: baris pertama menjadi (1, 0, −6 | 0). Hasil [[1, 0, −6, 0], [0, 1, 3, 2]] adalah RREF; kolom ketiga bukan kolom pivot sehingga boleh memuat −6 dan 3. Pemeriksaan: kolom pivot pertama dan kedua masing-masing hanya berisi satu pivot. Latihan: Tentukan apakah [[1, 0, 2, 3], [0, 1, −1, 0], [0, 0, 0, 0]] merupakan RREF; jelaskan menurut semua syarat.</p>
<h4>Batas Cakupan</h4>
<p>Audit RREF tidak menentukan konsistensi atau banyaknya solusi. Jangan menyimpulkan RREF hanya dari pivot satu atau tampilan matriks yang menyerupai diagonal.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan lengkap diperlukan sebelum membaca variabel pada Bab 6D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.3.</p>
</details>

<details>
<summary><h3>D. Membaca variabel dari baris tereduksi</h3></summary>
<p><strong>Catatan:</strong> Terjemahkan baris menurut urutan variabel semula. Kolom konstanta bukan kolom variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan baris RREF menjadi persamaan, mencocokkan kolom dengan variabel, serta mengenali variabel pivot dan variabel bebas.</p>
<h4>Poin bahasan</h4>
<p>Urutan kolom koefisien sama dengan urutan variabel sistem. Baris (r₁,…,rₙ | d) menyatakan r₁x₁ + ⋯ + rₙxₙ = d. Kolom koefisien pivot menentukan variabel pivot; kolom tanpa pivot menentukan variabel bebas. Baris nol menyatakan 0 = 0, sedangkan (0,…,0 | d), d ≠ 0, menyatakan kontradiksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada [A | b], kolom j di A berpadanan dengan xⱼ, sedangkan b berisi ruas kanan. Variabel pivot memiliki kolom pivot pada A; variabel bebas memiliki kolom koefisien tanpa pivot.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan urutan variabel; ubah setiap baris tak nol menjadi persamaan; cari pivot hanya pada kolom koefisien; tandai variabel bebas; lalu periksa baris kontradiksi. Jika diperlukan, tetapkan parameter setelah variabel bebas dikenali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk urutan x, y, z, baca [[1, 0, 2, −1], [0, 1, −3, 4]], dengan kolom terakhir sebagai ruas kanan. Baris pertama memberi x + 2z = −1; baris kedua memberi y − 3z = 4. Pivot berada pada kolom x dan y, sehingga z bebas. Pemeriksaan: koefisien dan ruas kanan tiap baris sesuai dengan persamaan tersebut. Latihan: Untuk urutan u, v, w, terjemahkan [[1, −2, 0, 5], [0, 0, 1, −3]]; tentukan variabel pivot dan bebas.</p>
<h4>Batas Cakupan</h4>
<p>Menandai variabel bebas belum sama dengan menuliskan seluruh solusi parametrik. Parameterisasi lengkap dibahas pada Bab 7; pemeriksaan kontradiksi membedakan sistem konsisten dan tidak konsisten.</p>
<h4>Keterkaitan</h4>
<p>Relasi dalam RREF menjadi dasar parameterisasi variabel bebas pada Bab 7B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

<details>
<summary><h3>E. Keunikan RREF dan pemeriksaan dua jalur</h3></summary>
<p><strong>Catatan:</strong> Matriks-matriks yang ekuivalen baris memiliki RREF sama. Keunikan bentuk matriks ini tidak berarti sistem hanya memiliki satu solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan keunikan RREF untuk memeriksa reduksi dari urutan operasi berbeda dan membedakannya dari keunikan solusi.</p>
<h4>Poin bahasan</h4>
<p>Operasi baris elementer reversibel mempertahankan ekuivalensi baris dan, pada matriks diperbesar, himpunan solusi. REF dapat berbeda menurut jalur reduksi, tetapi tiap kelas ekuivalensi baris memiliki satu RREF. Sistem dengan variabel bebas tetap dapat memiliki banyak solusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua matriks ekuivalen baris jika salah satunya diperoleh dari yang lain melalui operasi baris elementer. Jika R dan S adalah RREF yang ekuivalen baris dengan A, keunikan RREF menyatakan R = S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari matriks yang sama, gunakan urutan operasi berbeda dan selesaikan tiap jalur hingga RREF. Bandingkan semua entri, termasuk ruas kanan. Hasil harus sama: operasi baris mempertahankan ruang baris, dan RREF yang mewakili ruang baris sama memiliki pivot serta baris tak nol yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Reduksikan [[2, 1, 5], [1, −1, 1]], dengan kolom terakhir sebagai ruas kanan. Jalur pertama: R₁ ← R₁/2 memberi (1, 1/2 | 5/2); R₂ ← R₂ − R₁ memberi (0, −3/2 | −3/2); R₂ ← −2R₂/3 memberi (0, 1 | 1); R₁ ← R₁ − R₂/2 memberi RREF [[1, 0, 2], [0, 1, 1]]. Jalur kedua: tukar baris, lalu R₂ ← R₂ − 2R₁, sehingga baris kedua (0, 3 | 3); bagi baris kedua dengan 3, lalu R₁ ← R₁ + R₂. Hasilnya sama, [[1, 0, 2], [0, 1, 1]], yakni x = 2, y = 1. Pemeriksaan: 2(2) + 1 = 5 dan 2 − 1 = 1. Latihan: Reduksikan [[3, 2, 8], [1, −2, −2]] melalui dua urutan operasi berbeda; bandingkan RREF-nya.</p>
<h4>Batas Cakupan</h4>
<p>Keunikan RREF berlaku bagi matriks yang ekuivalen baris, bukan semata-mata karena dua sistem memiliki solusi sama. Operasi reversibel mempertahankan ruang baris dan himpunan solusi, bahkan jika himpunan solusi kosong. Keunikan RREF tidak menjamin konsistensi atau solusi tunggal.</p>
<h4>Keterkaitan</h4>
<p>Ekuivalensi baris dibahas pada Bab 3E; banyaknya solusi ditentukan secara terpisah. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.6.</p>
</details>

</details>
<details>
<summary><h2>Bab 7: Variabel bebas dan bentuk parametrik</h2></summary>
<p><strong>Catatan:</strong> Parameterisasi lengkap mempertahankan semua koordinat dan derajat kebebasan sistem.</p>

<details>
<summary><h3>A. Menentukan variabel pivot dan bebas</h3></summary>
<p><strong>Catatan:</strong> Periksa konsistensi dahulu. Variabel bebas berada pada kolom tanpa pivot matriks koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan variabel pivot dan bebas dari RREF matriks diperbesar untuk sistem konsisten.</p>
<h4>Poin bahasan</h4>
<p>Pivot pada kolom koefisien menentukan variabel pivot; kolom koefisien tanpa pivot menentukan variabel bebas. Kolom ruas kanan bukan kolom variabel. Baris [0, …, 0 | c], c ≠ 0, menandakan ketidakkonsistenan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Ax = b, A berukuran m × n. xⱼ pivot jika kolom ke-j A memuat pivot dalam RREF [A | b]; selain itu xⱼ bebas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi [A | b]. Baris [0, …, 0 | c], c ≠ 0, berarti sistem tidak konsisten. Jika konsisten, klasifikasikan n kolom A saja; kolom b bukan variabel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x + 2y + z = 5 dan 2x + 4y + 3z = 8, [A | b] = [[1, 2, 1 | 5], [2, 4, 3 | 8]]. R₂ ← R₂ − 2R₁ menghasilkan [[1, 2, 1 | 5], [0, 0, 1 | −2]]. Lalu R₁ ← R₁ − R₂ menghasilkan [[1, 2, 0 | 7], [0, 0, 1 | −2]]. Pivot di kolom 1 dan 3; x dan z pivot, y bebas. Sistem konsisten, setara dengan x + 2y = 7 dan z = −2.</p>
<p>Latihan: Tentukan konsistensi, variabel pivot dan bebas untuk 3u + v − 2w = 1, 6u + 2v − 3w = 0. Tuliskan bentuk eselonnya.</p>
<h4>Batas Cakupan</h4>
<p>Kolom tanpa pivot tidak menjamin konsistensi. Jika sistem tak konsisten, tidak ada solusi untuk diparameterkan.</p>
<h4>Keterkaitan</h4>
<p>Memakai eliminasi dan pivot serta menyiapkan nullitas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>B. Satu parameter dan tiga koordinat</h3></summary>
<p><strong>Catatan:</strong> Variabel bebas tetap dicantumkan dalam tupel; parameter bukan variabel tambahan sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis semua koordinat solusi tiga variabel sebagai fungsi satu parameter real.</p>
<h4>Poin bahasan</h4>
<p>Jika satu variabel bebas, misalnya z, tetapkan z = t, t ∈ ℝ. Cari variabel pivot, tulis tupel menurut urutan variabel semula, lalu verifikasi persamaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk lengkap: (x, y, z) = (f(t), g(t), t), t ∈ ℝ, kecuali domain dibatasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan sistem konsisten, jadikan variabel bebas parameter, substitusikan ke persamaan pivot, susun semua koordinat, dan uji substitusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x − y = 2 dan y + 2z = 5, kolom x dan y pivot sehingga z bebas. Tetapkan z = t. Maka y = 5 − 2t dan x = 2 + y = 7 − 2t. Jadi (x, y, z) = (7 − 2t, 5 − 2t, t), t ∈ ℝ. Verifikasi: (7 − 2t) − (5 − 2t) = 2 dan (5 − 2t) + 2t = 5.</p>
<p>Latihan: Nyatakan solusi p + 3q − r = 4 dan 2q + r = 1 secara parametrik. Gunakan variabel bebas yang sesuai, tulis ketiga koordinat, dan verifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Memilih t = 0 hanya memberi satu solusi. Domain parameter mengikuti domain variabel dan pembatasan soal.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan klasifikasi Subbab A dan menyiapkan bentuk vektor pada Subbab D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>C. Dua parameter yang independen</h3></summary>
<p><strong>Catatan:</strong> Dua variabel bebas dapat berubah independen; menyamakan parameter tanpa alasan menghilangkan solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan semua koordinat sebagai fungsi dua parameter independen.</p>
<h4>Poin bahasan</h4>
<p>Dua kolom tanpa pivot pada sistem konsisten memberi dua variabel bebas. Tetapkan nilainya s dan t, (s, t) ∈ ℝ²; variabel pivot menjadi fungsi keduanya. Jumlah parameter sama dengan jumlah variabel bebas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika y dan z bebas, gunakan y = s dan z = t, dengan s, t ∈ ℝ dipilih independen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi dan periksa konsistensi, jadikan variabel bebas parameter, cari variabel pivot, lalu tulis tupel lengkap dan verifikasi. Jangan menambahkan syarat seperti s = t.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x + 2y − z = 4, hanya x pivot. Tetapkan y = s dan z = t. Maka x = 4 − 2s + t, sehingga (x, y, z) = (4 − 2s + t, s, t), s, t ∈ ℝ. Substitusi memberi (4 − 2s + t) + 2s − t = 4. Solusi (5, 0, 1) termasuk keluarga, tetapi hilang jika disyaratkan s = t.</p>
<p>Latihan: Parameterkan 2a − b + 3c = 7 dengan dua parameter independen. Tuliskan (a, b, c) dan satu solusi yang terlewat jika parameter disamakan.</p>
<h4>Batas Cakupan</h4>
<p>Jumlah parameter ditentukan jumlah variabel bebas, bukan jumlah persamaan. Jangan menghubungkan parameter tanpa kendala sistem.</p>
<h4>Keterkaitan</h4>
<p>Memperluas klasifikasi Subbab A dan menyiapkan bentuk vektor parametrik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>D. Bentuk vektor parametrik</h3></summary>
<p><strong>Catatan:</strong> Pisahkan bagian tetap dan koefisien tiap parameter untuk membaca titik pangkal serta arah keluarga solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah parameterisasi koordinat menjadi jumlah vektor pangkal dan vektor arah.</p>
<h4>Poin bahasan</h4>
<p>x = xₚ + t₁v₁ + ⋯ + tₖvₖ; Axₚ = b dan Avⱼ = 0. Vektor pangkal memenuhi sistem nonhomogen; setiap arah memenuhi sistem homogen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Ax = b, xₚ adalah solusi partikular dan vⱼ vektor arah. Parameter tⱼ berada pada domain yang ditentukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kumpulkan suku konstan sebagai xₚ dan koefisien tiap parameter sebagai vⱼ. Periksa Axₚ = b serta Avⱼ = 0, lalu kembangkan untuk memeriksa koordinat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk r + s = 4 dan s − 2q = 1, tetapkan q = t. Maka s = 1 + 2t dan r = 3 − 2t. Jadi (r, s, q) = (3 − 2t, 1 + 2t, t) = (3, 1, 0) + t(−2, 2, 1). Vektor pangkal memberi 3 + 1 = 4 dan 1 − 2(0) = 1; arah memberi −2 + 2 = 0 dan 2 − 2(1) = 0.</p>
<p>Latihan: Ubah (m, n, p) = (2 + 3u − v, −1 + 2u + 4v, 5 − u + 2v) menjadi bentuk vektor. Identifikasi pangkal dan arah, lalu periksa apakah kedua arah independen.</p>
<h4>Batas Cakupan</h4>
<p>Vektor arah bukan solusi sistem nonhomogen: harus memenuhi Av = 0. Vektor pangkal harus memenuhi Axₚ = b.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan sistem homogen dan solusi sebagai translasi ruang null. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5–§1.6.</p>
</details>

<details>
<summary><h3>E. Memastikan seluruh solusi terwakili</h3></summary>
<p><strong>Catatan:</strong> Kelengkapan perlu dua inklusi; menguji beberapa nilai parameter tidak cukup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan parameterisasi menghasilkan solusi dan mencakup setiap solusi sistem.</p>
<h4>Poin bahasan</h4>
<p>Buktikan setiap pilihan parameter memberi solusi; lalu ambil solusi sembarang dan cari parameter yang menghasilkan koordinatnya. Kedua arah membuktikan kesamaan himpunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika S himpunan solusi dan P hasil parameterisasi, representasi lengkap berarti P = S, yakni P ⊆ S dan S ⊆ P.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk P ⊆ S, substitusikan parameter sembarang ke semua persamaan. Untuk S ⊆ P, ambil solusi sembarang, tentukan parameter dari koordinat bebas, lalu gunakan persamaan untuk memperoleh koordinat pivot.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk 2x − y + z = 3 dan x + y − 2z = 0, tetapkan z = t. Dari persamaan kedua, y = 2t − x. Substitusi ke persamaan pertama memberi 2x − (2t − x) + t = 3, sehingga 3x = 3 + t → x = 1 + t/3. Maka y = 2t − x = −1 + 5t/3. Jadi (x, y, z) = (1 + t/3, −1 + 5t/3, t), t ∈ ℝ. Verifikasi: 2(1 + t/3) − (−1 + 5t/3) + t = 3 dan (1 + t/3) + (−1 + 5t/3) − 2t = 0. Sebaliknya, setiap solusi memiliki t = z; persamaan kedua memberi y = 2t − x, dan persamaan pertama memaksa x = 1 + t/3 serta y = −1 + 5t/3. Jadi parameterisasi lengkap.</p>
<p>Latihan: Buktikan dengan dua inklusi bahwa solusi a + 2b + c = 5 dan 2a + b − c = 1 diberikan oleh parameterisasi dengan c sebagai parameter. Jangan hanya menguji nilai tertentu.</p>
<h4>Batas Cakupan</h4>
<p>Substitusi langsung hanya membuktikan setiap hasil parameterisasi adalah solusi. Kelengkapan perlu argumen untuk solusi sembarang.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar deskripsi S = xₚ + N(A) dan melengkapi parameterisasi Subbab B–D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.5.</p>
</details>

<details>
<summary><h3>F. Parameterisasi berbeda untuk himpunan sama</h3></summary>
<p><strong>Catatan:</strong> Bandingkan himpunan, domain, dan hubungan parameter, bukan hanya nama parameter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa apakah dua parameterisasi menghasilkan himpunan yang sama.</p>
<h4>Poin bahasan</h4>
<p>Pergeseran atau penskalaan bijektif dapat mempertahankan keluarga. Arah yang sama saja tidak cukup: periksa titik pangkal dan domain. Transformasi yang tidak menjangkau semua parameter hanya memberi sebagian keluarga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Parameterisasi x = f(t), t ∈ T, dan x = g(u), u ∈ U, sama jika {f(t) : t ∈ T} = {g(u) : u ∈ U}. Bijeksi parameter dapat membuktikan kesamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Samakan koordinat, nyatakan satu parameter sebagai fungsi parameter lain, lalu periksa semua koordinat. Pastikan hubungan dapat dibalik dan memetakan seluruh domain ke seluruh domain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan (x, y) = (2 + 3t, −1 − 2t), t ∈ ℝ, dan (x, y) = (8 + 6u, −5 − 4u), u ∈ ℝ. Dari koordinat pertama, 2 + 3t = 8 + 6u, sehingga t = 2 + 2u. Koordinat kedua menjadi −1 − 2(2 + 2u) = −5 − 4u. Hubungan bijektif karena u = (t − 2)/2 untuk setiap t ∈ ℝ; kedua keluarga sama. Misalnya u = 0 berpadanan dengan t = 2 dan memberi (8, −5); kesamaan seluruh keluarga berasal dari bijeksi itu.</p>
<p>Latihan: Tentukan apakah (a, b) = (1 − 4r, 3 + 2r), r ∈ ℝ, dan (a, b) = (−7 + 8s, 7 − 4s), s ∈ ℝ, menghasilkan himpunan sama. Jika ya, berikan hubungan parameter bijektif.</p>
<h4>Batas Cakupan</h4>
<p>Transformasi t = u² dengan u ∈ ℝ hanya menghasilkan t ≥ 0, bukan seluruh ℝ. Kesamaan pada sebagian parameter tidak membuktikan kesamaan himpunan.</p>
<h4>Keterkaitan</h4>
<p>Terhubung dengan keluarga solusi dan perubahan parameter. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5–§1.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Sistem homogen dan ruang nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas solusi sistem homogen Ax = 0. Eliminasi baris menunjukkan variabel pivot dan bebas, sehingga semua solusi dapat dinyatakan sebagai kombinasi linear vektor-vektor dalam ruang nol matriks A.</p>

<details>
<summary><h3>A. Mengapa solusi nol selalu ada</h3></summary>
<p><strong>Catatan:</strong> Vektor nol membuktikan bahwa setiap sistem homogen konsisten, tetapi tidak bahwa solusinya tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa setiap sistem homogen Ax = 0 konsisten dan membedakan keberadaan solusi trivial dari keunikan solusi.</p>
<h4>Poin bahasan</h4>
<p>Sistem homogen memiliki ruas kanan nol di ℝᵐ. Karena A0ₙ = 0ₘ, solusi trivial selalu ada; solusi nontrivial mungkin ada atau tidak. Vektor masukan berukuran n, sesuai jumlah kolom, sedangkan keluaran berukuran m, sesuai jumlah baris.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sistem homogen berbentuk Ax = 0, dengan A ∈ ℝᵐˣⁿ, x ∈ ℝⁿ, dan 0 ∈ ℝᵐ. Vektor 0ₙ ∈ ℝⁿ disebut solusi trivial karena A0ₙ = 0ₘ. Sistem konsisten jika memiliki setidaknya satu solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis Ax = 0, pilih x = 0ₙ, lalu hitung A0ₙ = 0ₘ. Jadi, x = 0ₙ memenuhi semua persamaan. Untuk menguji keunikan, lakukan eliminasi baris dan periksa apakah ada variabel bebas.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Periksa 2x − y + z = 0 dan x + 3y − 2z = 0. Substitusi (x, y, z) = (0, 0, 0) memberi 2(0) − 0 + 0 = 0 dan 0 + 3(0) − 2(0) = 0. Jadi, sistem konsisten dan (0, 0, 0) adalah solusi trivial. Dalam notasi matriks, [[2, −1, 1], [1, 3, −2]][[0], [0], [0]] = [[0], [0]].</p>
<p><strong>Latihan:</strong> Tunjukkan dengan substitusi bahwa vektor nol memenuhi 3u + v − 2w = 0 dan u − 4v + 5w = 0. Nyatakan ukuran vektor masukan dan keluaran.</p>
<h4>Batas Cakupan</h4>
<p>Argumen ini menjamin keberadaan solusi trivial, bukan keunikan atau keberadaan solusi nontrivial. Jika A ∈ ℝᵐˣⁿ, vektor masukan nol berada di ℝⁿ dan ruas kanan nol berada di ℝᵐ; ukurannya berbeda jika m ≠ n.</p>
<h4>Keterkaitan</h4>
<p>Solusi trivial menjadi dasar pembahasan solusi nontrivial dan variabel bebas pada Bab 8B. Eliminasi untuk menguji keunikan dibahas dalam materi sistem persamaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Solusi nontrivial dan kolom bebas</h3></summary>
<p><strong>Catatan:</strong> Variabel bebas memungkinkan solusi homogen selain solusi trivial. Hal ini ditentukan oleh jumlah kolom pivot dibandingkan jumlah kolom matriks, bukan semata-mata oleh banyaknya persamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan dari bentuk eselon baris apakah sistem homogen mempunyai solusi nontrivial dan menghubungkan variabel bebas dengan parameter solusi.</p>
<h4>Poin bahasan</h4>
<p>Solusi nontrivial memenuhi x ≠ 0. Kolom pivot menentukan variabel pivot; kolom tanpa pivot menentukan variabel bebas. Sistem homogen mempunyai solusi nontrivial tepat ketika ada variabel bebas. Jika r = rank(A), kondisi ini setara dengan r &lt; n. Banyak persamaan saja tidak menentukan rank karena persamaan dapat saling bergantung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ ℝᵐˣⁿ, solusi sistem homogen adalah x ∈ ℝⁿ yang memenuhi Ax = 0. Rank r adalah jumlah pivot dalam bentuk eselon; jumlah variabel bebas ialah n − r. Maka Ax = 0 mempunyai solusi nontrivial jika dan hanya jika n − r &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk A atau [A | 0], lalu lakukan eliminasi baris hingga bentuk eselon. Hitung pivot dan identifikasi kolom tanpa pivot. Jika ada, pilih nilai variabel bebas yang tidak semuanya nol, lalu hitung variabel pivot untuk memperoleh solusi nontrivial.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Tentukan apakah x + 2y − z = 0 dan 2x + 4y − 2z = 0 mempunyai solusi nontrivial. Matriks diperbesar ialah [[1, 2, −1 | 0], [2, 4, −2 | 0]]. Operasi R₂ ← R₂ − 2R₁ menghasilkan [[1, 2, −1 | 0], [0, 0, 0 | 0]]. Hanya kolom pertama yang pivot, sehingga y dan z bebas. Ambil y = 0 dan z = 1; persamaan pivot memberi x − 1 = 0, jadi x = 1. Solusi nontrivialnya (1, 0, 1); substitusi memberi nol pada kedua ruas kiri.</p>
<p><strong>Latihan:</strong> Gunakan eliminasi baris untuk menentukan apakah a − b + 2c = 0, 2a − 2b + 4c = 0, dan 3a − 3b + 6c = 0 mempunyai solusi nontrivial. Jika ada, berikan contohnya.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria r &lt; n berlaku untuk Ax = 0 dengan n variabel. Jangan menyimpulkan keberadaan solusi nontrivial hanya dengan membandingkan banyak persamaan dan variabel tanpa menghitung rank. Pembahasan ini menggunakan matriks real.</p>
<h4>Keterkaitan</h4>
<p>Setiap variabel bebas menghasilkan satu arah solusi khusus, yang dibangun pada Bab 8C. Hubungan pivot, kolom bebas, dan konsistensi terkait dengan eliminasi sistem linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p>
</details>

<details>
<summary><h3>C. Membangun solusi khusus homogen</h3></summary>
<p><strong>Catatan:</strong> Mengaktifkan satu variabel bebas pada satu waktu menghasilkan vektor-vektor yang menunjukkan pengaruh setiap parameter. Koordinat pivot dihitung dari persamaan hasil eliminasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperoleh satu vektor solusi khusus untuk setiap variabel bebas dan menyatakan seluruh solusi homogen sebagai kombinasi linear vektor-vektor tersebut.</p>
<h4>Poin bahasan</h4>
<p>Variabel bebas menjadi parameter. Untuk memperoleh vektor khusus, tetapkan satu parameter sama dengan 1 dan parameter lainnya sama dengan 0, lalu hitung variabel pivot. Semua solusi merupakan kombinasi linear vektor-vektor khusus dengan koefisien berupa parameter bebas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan variabel bebasnya xⱼ₁, …, xⱼₖ dengan parameter t₁, …, tₖ. Vektor vᵢ diperoleh dengan menetapkan tᵢ = 1 dan tₗ = 0 untuk l ≠ i, lalu menghitung variabel pivot. Setiap solusi berbentuk x = t₁v₁ + ··· + tₖvₖ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi A ke bentuk eselon, identifikasi variabel pivot dan bebas, lalu tulis variabel pivot sebagai fungsi parameter. Aktifkan satu parameter pada satu waktu untuk memperoleh vᵢ dan verifikasi Avᵢ = 0. Dengan linearitas, semua solusi berbentuk x = ∑ᵢ₌₁ᵏ tᵢvᵢ.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Selesaikan x₁ + x₃ + 2x₄ = 0 dan x₂ − x₃ + x₄ = 0. Kolom pertama dan kedua pivot; tetapkan x₃ = s dan x₄ = t. Maka x₁ = −s − 2t dan x₂ = s − t, sehingga x = (−s − 2t, s − t, s, t) = s(−1, 1, 1, 0) + t(−2, −1, 0, 1). Vektor khususnya v₁ = (−1, 1, 1, 0) dan v₂ = (−2, −1, 0, 1). Substitusi masing-masing ke persamaan memberi nol pada kedua ruas kiri.</p>
<p><strong>Latihan:</strong> Untuk p + 2r − s = 0 dan q − r + 3s = 0, nyatakan solusi umum dengan parameter bebas dan tentukan satu vektor khusus untuk setiap parameter.</p>
<h4>Batas Cakupan</h4>
<p>Vektor khusus harus dihitung dari semua persamaan pivot; koordinat pivot tidak dapat ditetapkan sembarang tanpa memeriksa hubungannya dengan parameter. Prosedur ini membangun vektor pembangkit ruang solusi; independensinya dibuktikan pada Bab 8E.</p>
<h4>Keterkaitan</h4>
<p>Representasi sebagai kombinasi linear menjadi dasar pembahasan kombinasi solusi pada Bab 8D dan independensi pada Bab 8E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5.</p>
</details>

<details>
<summary><h3>D. Kombinasi linear solusi homogen</h3></summary>
<p><strong>Catatan:</strong> Sifat distributif perkalian matriks terhadap penjumlahan dan perkalian skalar menjamin bahwa kombinasi linear solusi homogen tetap merupakan solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa kombinasi linear berhingga solusi homogen tetap merupakan solusi sistem yang sama.</p>
<h4>Poin bahasan</h4>
<p>Jika Au = 0 dan Av = 0, maka A(su + tv) = 0 untuk setiap skalar s dan t. Himpunan solusi N(A) tertutup terhadap penjumlahan dan perkalian skalar; karena itu, kombinasi vektor solusi khusus dari Bab 8C tetap berada di N(A).</p>
<h4>Definisi &amp; notasi</h4>
<p>Ruang nol atau kernel A adalah N(A) = {x ∈ ℝⁿ: Ax = 0}. Kombinasi linear berhingga u₁, …, uₖ ialah c₁u₁ + ··· + cₖuₖ, dengan cᵢ ∈ ℝ. Sifat tertutup berarti hasil operasi itu tetap anggota N(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil u₁, …, uₖ ∈ N(A), sehingga Auᵢ = 0. Untuk skalar c₁, …, cₖ, linearitas memberi A(∑ᵢ₌₁ᵏ cᵢuᵢ) = ∑ᵢ₌₁ᵏ cᵢAuᵢ = 0. Jadi, ∑ᵢ₌₁ᵏ cᵢuᵢ ∈ N(A).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk x + 2y − z = 0 dan 2x − y + z = 0, penjumlahan memberi 3x + y = 0, jadi y = −3x. Persamaan pertama lalu memberi z = −5x. Semua solusi berbentuk t(1, −3, −5). Ambil u = (1, −3, −5), v = (−2, 6, 10) = −2u, serta skalar 3 dan 1. Maka 3u + v = (1, −3, −5), yang memenuhi persamaan: 1 − 6 + 5 = 0 dan 2 + 3 − 5 = 0.</p>
<p><strong>Latihan:</strong> Untuk 2a + b − c = 0 dan a − b + 2c = 0, verifikasi bahwa (1, −5, −3) dan (−2, 10, 6) merupakan solusi. Tentukan apakah 2(1, −5, −3) − 3(−2, 10, 6) juga solusi, lalu periksa kedua persamaan.</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian menggunakan linearitas perkalian matriks dan berlaku bagi kombinasi linear berhingga. Sifat tertutup dibuktikan langsung untuk himpunan solusi Ax = 0; pembahasan abstrak aksioma ruang vektor berada di luar cakupan ini.</p>
<h4>Keterkaitan</h4>
<p>Sifat tertutup menjelaskan mengapa setiap pilihan parameter pada Bab 8C menghasilkan solusi yang sah. Untuk sistem nonhomogen, perbedaan antara solusi tertentu dan solusi ruang nol dibahas pada Bab 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1–§3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>E. Independensi solusi khusus</h3></summary>
<p><strong>Catatan:</strong> Pada vektor khusus yang dibangun dengan mengaktifkan satu variabel bebas pada satu waktu, koordinat bebas menunjukkan koefisien kombinasi linear. Cara ini membuktikan independensi tanpa determinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa vektor khusus yang berkaitan dengan variabel bebas berbeda bersifat independen dengan memeriksa koordinat bebas dalam kombinasi linear yang sama dengan nol.</p>
<h4>Poin bahasan</h4>
<p>Independensi berarti kombinasi linear yang menghasilkan vektor nol hanya mungkin jika semua koefisien nol. Setiap vektor khusus bernilai 1 pada koordinat bebas yang diaktifkan dan 0 pada koordinat bebas lainnya. Karena itu, koordinat tersebut memaksa setiap koefisien menjadi nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Vektor v₁, …, vₖ independen linear jika c₁v₁ + ··· + cₖvₖ = 0 hanya mungkin ketika c₁ = ··· = cₖ = 0. Untuk vektor khusus dari Bab 8C, koordinat bebas ke-j bernilai 1 pada vⱼ dan 0 pada vektor khusus lainnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Misalkan c₁v₁ + ··· + cₖvₖ = 0. Periksa koordinat bebas yang diaktifkan pada vⱼ. Nilainya 1 pada vⱼ dan 0 pada vektor lainnya, sehingga koordinat itu memberi cⱼ = 0. Ulangi untuk setiap j; semua koefisien nol, jadi vektor-vektor tersebut independen.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk x₁ + 2x₃ − x₄ = 0 dan x₂ − x₃ + 3x₄ = 0, variabel bebasnya x₃ dan x₄. Jika x₃ = 1, x₄ = 0, diperoleh v₁ = (−2, 1, 1, 0). Jika x₃ = 0, x₄ = 1, diperoleh v₂ = (1, −3, 0, 1). Misalkan c₁v₁ + c₂v₂ = 0. Koordinat ketiga memberi c₁ = 0, sedangkan koordinat keempat memberi c₂ = 0; jadi keduanya independen. Verifikasi: v₁ memberi −2 + 2 = 0 dan 1 − 1 = 0; v₂ memberi 1 − 1 = 0 dan −3 + 3 = 0.</p>
<p><strong>Latihan:</strong> Untuk r + 2s − t + u = 0 dan s + 3t − 2u = 0, tentukan vektor khusus dengan mengaktifkan t dan u secara bergantian. Gunakan koordinat bebas untuk membuktikan bahwa kedua vektor independen.</p>
<h4>Batas Cakupan</h4>
<p>Argumen koordinat bebas berlaku langsung bagi vektor khusus yang dibangun dengan satu parameter aktif pada satu waktu. Pembahasan ini membuktikan independensi vektor konkret hasil eliminasi; teori umum basis dan dimensi dibahas dalam materi ruang vektor.</p>
<h4>Keterkaitan</h4>
<p>Jumlah variabel bebas menentukan banyaknya vektor khusus independen yang dibangun pada Bab 8C. Hubungan rank dan dimensi ruang nol dikembangkan lebih lanjut pada Bab 9F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §3.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.7, §2.8–§2.9.</p>
</details>

</details>
<details>
<summary><h2>Bab 9: Solusi partikular dan himpunan afin</h2></summary>

<p><strong>Catatan:</strong> Jika Ax = b konsisten, satu solusi partikular xₚ menghasilkan seluruh solusi melalui translasi ruang nol N(A). Himpunan ini umumnya afin, bukan subruang.</p>

<details>
<summary><h3>A. Memilih satu solusi partikular</h3></summary>
<p><strong>Catatan:</strong> Menetapkan variabel bebas sama dengan nol praktis untuk mencari satu solusi, tetapi bukan syarat solusi tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan solusi partikular xₚ, mengenali variabel pivot dan bebas, serta memeriksa hasilnya.</p>
<h4>Poin bahasan</h4>
<p>Solusi partikular memenuhi Axₚ = b. Reduksi [A | b] mengungkap variabel pivot dan bebas. Pilih nilai variabel bebas, lalu hitung variabel pivot. Sistem konsisten dapat memiliki satu atau tak terhingga banyak solusi; satu solusi bukan seluruh keluarga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ ℝᵐˣⁿ dan b ∈ ℝᵐ, xₚ ∈ ℝⁿ disebut solusi partikular jika Axₚ = b. Kolom pivot menentukan variabel pivot; sisanya bebas. Sistem tidak konsisten tidak memiliki solusi partikular.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi [A | b]. Baris [0, …, 0 | c], c ≠ 0, menandakan ketidakkonsistenan. Jika konsisten, tetapkan variabel bebas, hitung variabel pivot, susun xₚ, lalu verifikasi Axₚ = b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x + 2z = 5 dan y − z = 1, ambil z = 0. Maka x = 5, y = 1, dan xₚ = (5, 1, 0)ᵀ. Verifikasi: 5 + 2(0) = 5 dan 1 − 0 = 1.<br />Latihan: Cari satu solusi partikular dengan variabel bebas nol untuk 2u − v + w = 4 dan v + 3w = 2.</p>
<h4>Batas Cakupan</h4>
<p>Hasilnya satu solusi, bukan seluruh keluarga. Sistem tidak konsisten tidak memiliki solusi partikular.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan variabel bebas bertumpu pada eliminasi baris dan menjadi dasar rumus seluruh solusi di 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3, §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

<details>
<summary><h3>B. Selisih dua solusi berada di ruang nol</h3></summary>
<p><strong>Catatan:</strong> Mengurangkan persamaan dengan ruas kanan sama menghilangkan ruas kanan dan menghasilkan vektor ruang nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan selisih dua solusi sistem nonhomogen yang sama memenuhi sistem homogen terkait.</p>
<h4>Poin bahasan</h4>
<p>Jika Au = b dan Av = b, maka A(u − v) = 0, sehingga u − v ∈ N(A). Berlaku untuk setiap pasangan solusi, termasuk u = v. Penjumlahan dua solusi umumnya memberi ruas kanan 2b, bukan b.</p>
<h4>Definisi &amp; notasi</h4>
<p>N(A) = {w ∈ ℝⁿ : Aw = 0}. Jika u dan v memenuhi Ax = b, u − v ∈ N(A). Sebaliknya, jika u solusi dan w ∈ N(A), u + w juga solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kurangkan Au = b dan Av = b: A(u − v) = b − b = 0. Untuk contoh, periksa Au, Av, lalu A(u − v).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[1, 1, 1], [1, −1, 0]], b = (6, 2)ᵀ, u = (4, 2, 0)ᵀ, v = (3, 1, 2)ᵀ. Au = Av = (6, 2)ᵀ. Selisihnya (1, 1, −2)ᵀ dan A(u − v) = (1 + 1 − 2, 1 − 1)ᵀ = (0, 0)ᵀ. Jadi u − v ∈ N(A).<br />Latihan: Untuk p + q + r = 7 dan p − q = 1, periksa s = (4, 3, 0)ᵀ dan t = (5, 4, −2)ᵀ. Jika keduanya solusi, hitung selisih dan verifikasi bahwa selisihnya berada di ruang nol.</p>
<h4>Batas Cakupan</h4>
<p>Kedua vektor harus solusi sistem yang sama, dengan A dan b sama. Selisih solusi dengan ruas kanan berbeda belum tentu berada di N(A).</p>
<h4>Keterkaitan</h4>
<p>Sifat ini menjadi dasar rumus seluruh solusi di 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5.</p>
</details>

<details>
<summary><h3>C. Menurunkan rumus seluruh solusi</h3></summary>
<p><strong>Catatan:</strong> Tambahkan semua arah homogen kepada satu solusi partikular. Pembuktian memastikan rumus menghasilkan solusi dan mencakup semuanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan dan membuktikan bahwa jika Ax = b konsisten dan xₚ solusinya, himpunan solusi ialah xₚ + N(A).</p>
<h4>Poin bahasan</h4>
<p>Untuk v ∈ N(A), A(xₚ + v) = b. Sebaliknya, setiap solusi x memberi v = x − xₚ ∈ N(A). Keduanya membuktikan kesamaan himpunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>xₚ + N(A) = {xₚ + v : v ∈ N(A)}. Jika Axₚ = b, maka {x ∈ ℝⁿ : Ax = b} = xₚ + N(A), translasi ruang nol atau himpunan afin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Temukan xₚ, lalu selesaikan Av = 0. Jika N(A) dibentang v₁, …, vₖ, tulis x = xₚ + t₁v₁ + … + tₖvₖ. Substitusi menunjukkan setiap vektor rumus adalah solusi. Sebaliknya, untuk solusi x, v = x − xₚ memenuhi Av = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x + 2y − z = 4, pilih xₚ = (4, 0, 0)ᵀ. Pada sistem homogen, ambil y = s dan z = t, sehingga x = −2s + t. Jadi N(A) = {s(−2, 1, 0)ᵀ + t(1, 0, 1)ᵀ : s, t ∈ ℝ}, dan seluruh solusi ialah (4, 0, 0)ᵀ + s(−2, 1, 0)ᵀ + t(1, 0, 1)ᵀ. Verifikasi: (4 − 2s + t) + 2s − t = 4. Sebaliknya, setiap solusi memenuhi x = 4 − 2y + z, sehingga tercakup dengan s = y dan t = z.<br />Latihan: Nyatakan seluruh solusi 2a − b + 3c = 5 sebagai satu solusi partikular ditambah kombinasi vektor basis ruang nolnya.</p>
<h4>Batas Cakupan</h4>
<p>Rumus mensyaratkan sistem konsisten dan xₚ solusinya. Jika tidak konsisten, himpunan solusi kosong.</p>
<h4>Keterkaitan</h4>
<p>Rumus menggabungkan solusi partikular, sifat selisih solusi, dan parameterisasi ruang nol. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>D. Mengapa garis tidak melalui nol bukan subruang</h3></summary>
<p><strong>Catatan:</strong> Satu syarat yang gagal cukup membuktikan himpunan bukan subruang. Jika b ≠ 0, himpunan solusi Ax = b tidak memuat nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan subruang linear dari himpunan afin dengan menguji keanggotaan vektor nol.</p>
<h4>Poin bahasan</h4>
<p>Setiap subruang memuat nol. Jika b ≠ 0, A0 = 0 ≠ b, sehingga nol bukan solusi. Himpunan solusi dapat berupa translasi ruang nol, tetapi bukan subruang. Jika x₁ dan x₂ solusi, A(x₁ + x₂) = 2b, umumnya bukan b.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang memuat nol dan tertutup terhadap penjumlahan serta perkalian skalar. Himpunan afin berbentuk xₚ + W, dengan W subruang. Untuk Ax = b konsisten, W = N(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk S = {x : Ax = b}, uji 0 ∈ S; ini benar tepat jika b = 0. Jika b ≠ 0, syarat subruang gagal. Sebagai uji tambahan, jumlahkan dua solusi dan periksa ruas kanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Garis x + 3y = 6 memuat (6, 0) dan (0, 2), tetapi tidak (0, 0), sebab 0 ≠ 6. Jumlah kedua titik, (6, 2), juga bukan solusi, sebab 6 + 3(2) = 12. Jadi garis bukan subruang; arah homogennya dibentang (−3, 1).<br />Latihan: Uji apakah himpunan solusi 2r − s = 5 merupakan subruang. Gunakan uji nol dan berikan dua solusi yang jumlahnya bukan solusi.</p>
<h4>Batas Cakupan</h4>
<p>Tidak semua himpunan afin bukan subruang: translasi berpangkal nol adalah subruang. Jika b = 0, himpunan solusi Ax = 0 ialah N(A), sebuah subruang.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan ini memakai sifat ruang nol dan representasi solusi di 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1–§3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.5.</p>
</details>

<details>
<summary><h3>E. Mengganti titik pangkal tanpa mengubah keluarga</h3></summary>
<p><strong>Catatan:</strong> Titik pangkal himpunan afin tidak tunggal. Setiap solusi sistem yang sama dapat dipakai; arah N(A) tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dua solusi partikular sistem yang sama menghasilkan himpunan solusi identik.</p>
<h4>Poin bahasan</h4>
<p>Jika Axₚ = Axq = b, maka xq − xₚ ∈ N(A). Pergeseran pangkal terserap ke parameter ruang nol; dimensi dan arah keluarga tidak berubah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kesamaan representasi: xₚ + N(A) = xq + N(A). Dengan v₀ = xq − xₚ, v₀ ∈ N(A) dan xq = xₚ + v₀.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Av₀ = Axq − Axₚ = 0. Maka xq + v = xₚ + (v₀ + v), dengan v₀ + v ∈ N(A). Sebaliknya, xₚ + w = xq + (w − v₀), dengan w − v₀ ∈ N(A). Jadi kedua himpunan sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk u + v = 4, ambil xₚ = (4, 0)ᵀ dan xq = (1, 3)ᵀ. Selisihnya (−3, 3)ᵀ berada di ruang nol yang dibentang (−1, 1)ᵀ. Dengan pangkal pertama, solusi (4, 0)ᵀ + t(−1, 1)ᵀ; dengan pangkal kedua, (1, 3)ᵀ + s(−1, 1)ᵀ. Karena (1, 3) = (4, 0) + 3(−1, 1), kedua rumus menghasilkan garis sama; jumlah koordinatnya selalu 4.<br />Latihan: Untuk 2m + n = 7, gunakan pangkal (3, 1)ᵀ dan (1, 5)ᵀ. Hitung selisih, verifikasi bahwa selisih berada di ruang nol, dan jelaskan kesamaan keluarga solusi.</p>
<h4>Batas Cakupan</h4>
<p>Pangkal pengganti harus solusi sistem yang sama. Jika bukan, selisihnya belum tentu di N(A) dan representasinya dapat berbeda.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini mengikuti sifat selisih solusi di 9B dan menegaskan representasi 9C tidak bergantung pada pangkal. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>F. Dimensi arah dan jumlah parameter</h3></summary>
<p><strong>Catatan:</strong> Jumlah parameter bebas menghitung arah bebas keluarga solusi dan ditentukan banyak variabel serta rank matriks koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan jumlah parameter bebas dan dimensi solusi sistem konsisten dengan teorema rank-nullitas.</p>
<h4>Poin bahasan</h4>
<p>Jika A memiliki n kolom dan rank r, dim N(A) = n − r. Jumlah parameter bebas juga n − r. Untuk Ax = b konsisten, dimensi himpunan solusinya n − r; jika tidak konsisten, himpunannya kosong.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rank A adalah jumlah pivot; nullitas A adalah dimensi N(A). Untuk A ∈ ℝᵐˣⁿ, rank(A) + nullity(A) = n. Jika Ax = b konsisten, dimensi himpunan solusi sama dengan nullity(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi A dan hitung pivot r; untuk n kolom, variabel bebas berjumlah n − r. Periksa konsistensi [A | b] secara terpisah. Hanya jika konsisten, dimensi keluarga solusi n − r.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x + y + z + w = 3 dan x − y + z − w = 1, reduksi matriks diperbesar dengan R₂ ← R₂ − R₁, lalu R₂ ← −½R₂ dan R₁ ← R₁ − R₂. RREF-nya [[1, 0, 1, 0 | 2], [0, 1, 0, 1 | 1]]. Ada dua pivot dari empat kolom, jadi rank(A) = 2 dan terdapat dua variabel bebas. Dengan z = s dan w = t, diperoleh x = 2 − s dan y = 1 − t. Verifikasi: (2 − s) + (1 − t) + s + t = 3 dan (2 − s) − (1 − t) + s − t = 1. Jadi dimensi keluarga solusi 4 − 2 = 2.<br />Latihan: Tentukan rank matriks koefisien, jumlah parameter bebas, dan dimensi solusi untuk a + b + c = 2 dan 2a + 2b + 2c = 4.</p>
<h4>Batas Cakupan</h4>
<p>n − r adalah dimensi himpunan solusi nonhomogen hanya jika sistem konsisten. Jika terjadi ketidakkonsistenan, himpunan solusi kosong, walaupun nullity(A) tetap n − r.</p>
<h4>Keterkaitan</h4>
<p>Penghitungan memakai pivot dan variabel bebas dari eliminasi Gauss serta menghubungkan nullitas dengan arah keluarga solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3, §3.3, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.9.</p>
</details>

</details>
<details>
<summary><h2>Bab 10: Rank dan kriteria konsistensi</h2></summary>
<p><strong>Catatan:</strong> Rank mengukur banyaknya kendala linear independen. Perbandingan rank matriks koefisien dan diperbesar menentukan konsistensi SPL; rank terhadap banyak variabel menentukan jumlah solusi.</p>

<details>
<summary><h3>A. Rank sebagai banyak pivot koefisien</h3></summary>
<p><strong>Catatan:</strong> Baris tak nol pada matriks asal belum tentu independen. Hitung rank setelah eliminasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan rank dengan eliminasi, menghubungkannya dengan pivot dan baris tak nol, serta memeriksa batas ukuran matriks.</p>
<h4>Poin bahasan</h4>
<p>Rank sama dengan banyak pivot atau baris tak nol dalam bentuk eselon. Operasi baris elementer mempertahankan rank; baris bergantung dapat menjadi baris nol. Untuk A berukuran m×n, 0≤rank(A)≤min(m,n). Bentuk eselon tereduksi tidak wajib.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rank(A)=r adalah dimensi ruang baris A dan banyak pivot pada bentuk eselon A. Bentuk eselon boleh berbeda, tetapi banyak pivot tetap sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi A dengan pertukaran baris, perkalian baris dengan skalar tak nol, dan penambahan kelipatan baris lain. Susun baris nol di bawah; hitung pivot pada bentuk eselon U. Tetapkan r=rank(A)=banyak pivot=baris tak nol dan periksa r≤min(m,n).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan rank A=[[1,2,−1],[2,4,−2],[1,1,0]]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−R₁: [[1,2,−1],[0,0,0],[0,−1,1]]. Tukar R₂↔R₃, lalu R₂←−R₂: [[1,2,−1],[0,1,−1],[0,0,0]]. Ada dua pivot, jadi rank(A)=2; batas rank(A)≤3 terpenuhi. Latihan: Tentukan rank [[1,0,2],[0,1,−1],[2,1,3]].</p>
<h4>Batas Cakupan</h4>
<p>Baris tak nol pada matriks asal tidak langsung menentukan rank. Di sini rank dihitung dengan eliminasi, bukan determinan atau dekomposisi.</p>
<h4>Keterkaitan</h4>
<p>Eliminasi Gauss menghasilkan pivot yang mengukur kendala independen dan mengungkap redundansi baris. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>B. Membandingkan rank A dan rank diperbesar</h3></summary>
<p><strong>Catatan:</strong> Kolom ruas kanan menunjukkan apakah b dapat dibentuk dari kolom A. Pivot hanya pada kolom itu menghasilkan kontradiksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membentuk matriks diperbesar, membandingkan rank, dan mengenali baris kontradiksi sebagai tanda ketidakkonsistenan.</p>
<h4>Poin bahasan</h4>
<p>Matriks diperbesar [A | b] menambahkan kolom b pada A. Berlaku rank(A)≤rank([A | b])≤rank(A)+1. Jika rank([A | b])&gt;rank(A), eliminasi menghasilkan [0,…,0 | c], c≠0, yakni 0=c. Kolom b bukan kolom variabel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam Ax=b, A matriks koefisien, b vektor konstanta, dan [A | b] matriks diperbesar. Sistem konsisten tepat ketika rank(A)=rank([A | b]); jika berbeda, tidak ada solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk [A | b], lalu lakukan operasi baris pada seluruh matriks, termasuk kolom b. Cari baris [0,…,0 | c], c≠0. Hitung pivot pada kolom A untuk rank(A), dan pada seluruh matriks untuk rank([A | b]); bandingkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Klasifikasikan x+y=4 dan 2x+2y=9. Matriks diperbesar [[1,1 | 4],[2,2 | 9]]. Lakukan R₂←R₂−2R₁: [[1,1 | 4],[0,0 | 1]]. Maka rank(A)=1 dan rank([A | b])=2; baris kedua menyatakan 0=1, jadi sistem tidak konsisten. Persamaan pertama menuntut x+y=4, sedangkan kedua menuntut x+y=4,5. Latihan: Bandingkan rank A dan rank([A | b]) untuk 3x−y=2 dan 6x−2y=4.</p>
<h4>Batas Cakupan</h4>
<p>Kolom b tidak menambah variabel. Subbab ini menguji konsistensi, belum jumlah solusi sistem konsisten.</p>
<h4>Keterkaitan</h4>
<p>Baris kontradiksi berarti b tidak berada dalam ruang kolom A. Kriteria rank ini mendahului penentuan solusi unik atau tak hingga. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>C. Kriteria rank untuk solusi unik</h3></summary>
<p><strong>Catatan:</strong> Sistem dengan lebih banyak persamaan daripada variabel dapat memiliki solusi unik. Keunikan ditentukan oleh konsistensi dan pivot pada setiap kolom variabel, bukan jumlah persamaan saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan rank untuk membuktikan sistem konsisten dan memiliki tepat satu solusi, termasuk pada matriks koefisien persegi panjang.</p>
<h4>Poin bahasan</h4>
<p>Untuk n variabel, solusi unik ada tepat ketika rank(A)=rank([A | b])=n. Kesamaan rank menjamin konsistensi; rank(A)=n memberi pivot pada setiap kolom variabel dan menghilangkan variabel bebas. Syaratnya m≥n, tetapi m tidak harus sama dengan n.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Ax=b memiliki n variabel, solusi tunggal ada tepat ketika rank(A)=rank([A | b])=n. Kolom A independen dan ruas kanan tidak menimbulkan kontradiksi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi [A | b], periksa baris kontradiksi, lalu hitung pivot pada kolom A. Jika tidak ada kontradiksi dan ada n pivot, substitusi balik menentukan semua variabel tunggal. Verifikasi pada persamaan asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan x+y=5, x−y=1, 3x+y=11. Matriks diperbesar [[1,1 | 5],[1,−1 | 1],[3,1 | 11]]. Lakukan R₂←R₂−R₁ dan R₃←R₃−3R₁, menghasilkan [[1,1 | 5],[0,−2 | −4],[0,−2 | −4]]. Lalu R₃←R₃−R₂: [[1,1 | 5],[0,−2 | −4],[0,0 | 0]]. Ada dua pivot untuk n=2 dan tidak ada kontradiksi, jadi rank(A)=rank([A | b])=2. Diperoleh y=2 dan x=3. Solusi tunggal (x,y)=(3,2); ketiga persamaan terpenuhi. Latihan: Tentukan apakah 2u+v=7, u−v=2, 3u=9 memiliki solusi unik; jika ya, tentukan solusinya.</p>
<h4>Batas Cakupan</h4>
<p>Matriks koefisien tidak harus persegi. Solusi unik memerlukan sedikitnya n persamaan dan pivot di setiap kolom variabel.</p>
<h4>Keterkaitan</h4>
<p>Kriteria ini menggabungkan uji konsistensi dan pivot. Persamaan tambahan tetap harus konsisten dengan persamaan lainnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.4.</p>
</details>

<details>
<summary><h3>D. Kriteria rank untuk tak hingga solusi</h3></summary>
<p><strong>Catatan:</strong> Parameter bebas memberi solusi hanya setelah konsistensi dipastikan. Sistem tidak konsisten tidak memiliki keluarga solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan konsistensi dari jumlah solusi, menghitung parameter bebas, dan menyatakan keluarga solusi konsisten tanpa pivot pada setiap kolom variabel.</p>
<h4>Poin bahasan</h4>
<p>Jika rank(A)=rank([A | b])=r&lt;n, sistem konsisten dan memiliki n−r variabel bebas, sehingga solusinya tak hingga. Jumlah parameter sama dengan nullitas A. Syarat r&lt;n saja tidak cukup: kedua rank harus sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk sistem konsisten Ax=b dengan n variabel dan rank(A)=r&lt;n, tulis x=xₚ+z, dengan Axₚ=b dan Az=0. Ruang solusi homogen berdimensi n−r; setiap solusi khusus ditambah solusi homogen memberi solusi sistem.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi [A | b] dan periksa kontradiksi lebih dahulu. Jika konsisten, hitung r dari pivot kolom A, lalu n−r variabel bebas. Jadikan variabel bebas parameter, nyatakan variabel pivot dengan substitusi balik, dan tulis seluruh keluarga solusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan x+2y−z=3 dan 2x+4y−2z=6. Matriks diperbesar [[1,2,−1 | 3],[2,4,−2 | 6]]. Lakukan R₂←R₂−2R₁: [[1,2,−1 | 3],[0,0,0 | 0]]. Tidak ada kontradiksi dan r=1. Dengan n=3, ada 3−1=2 parameter. Ambil y=s dan z=t; baris pertama memberi x=3−2s+t. Jadi (x,y,z)=(3−2s+t,s,t), s,t∈ℝ. Substitusi memenuhi persamaan pertama dan, karena persamaan kedua kelipatannya, juga persamaan kedua. Latihan: Nyatakan semua solusi a−b+2c=4 dan 2a−2b+4c=8 dengan parameter bebas.</p>
<h4>Batas Cakupan</h4>
<p>Rank(A)&lt;n tidak menjamin solusi jika rank([A | b])&gt;rank(A). Keluarga solusi di sini diperoleh melalui eliminasi.</p>
<h4>Keterkaitan</h4>
<p>Banyak parameter adalah nullitas A, n−rank(A); arah bebasnya merupakan solusi sistem homogen. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>E. Klasifikasi sistem dari data rank</h3></summary>
<p><strong>Catatan:</strong> Klasifikasi lengkap memeriksa batas rank dari ukuran matriks serta hubungan rank koefisien dan rank diperbesar. SPL real memiliki nol, satu, atau tak hingga banyak solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan SPL dari rank(A), rank([A | b]), dan banyak variabel, serta memeriksa kemungkinan data rank.</p>
<h4>Poin bahasan</h4>
<p>Tulis r=rank(A), rₐ=rank([A | b]). Jika r&lt;rₐ, tidak ada solusi. Jika r=rₐ=n, solusi tunggal; jika r=rₐ&lt;n, solusi tak hingga dengan n−r parameter. Untuk A berukuran m×n, wajib 0≤r≤min(m,n), r≤rₐ≤min(m,n+1), dan rₐ≤r+1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Ax=b dengan m persamaan dan n variabel, r=rank(A) dan rₐ=rank([A | b]). Sistem tidak konsisten jika r&lt;rₐ; solusi tunggal jika r=rₐ=n; solusi tak hingga jika r=rₐ&lt;n. Dua solusi berbeda menghasilkan solusi homogen tak nol melalui selisihnya, sehingga solusi berhingga lebih dari satu tidak mungkin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat m,n,r,rₐ dan periksa semua batas rank. Jika ada batas dilanggar, data mustahil. Jika r&lt;rₐ, sistem tidak konsisten. Jika r=rₐ, bandingkan r dengan n: r=n berarti solusi tunggal; r&lt;n berarti solusi tak hingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk m=3,n=4, tinjau x₁+x₃=2, x₂+x₄=3, x₁+x₂+x₃+x₄=5. Matriks diperbesar [[1,0,1,0 | 2],[0,1,0,1 | 3],[1,1,1,1 | 5]]. Lakukan R₃←R₃−R₁−R₂: [[1,0,1,0 | 2],[0,1,0,1 | 3],[0,0,0,0 | 0]]. Maka r=rₐ=2&lt;4: solusi tak hingga dengan dua parameter. Jika konstanta persamaan ketiga menjadi 6, baris terakhir menjadi [0,0,0,0 | 1]; r=2 dan rₐ=3, jadi tidak ada solusi. Kedua pasangan memenuhi batas ukuran. Sebaliknya, rank(A)=5 mustahil karena rank(A)≤3. Latihan: Klasifikasikan sistem dengan m=4,n=3,r=rₐ=3. Apakah r=2 dan rₐ=4 mungkin untuk ukuran itu?</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi berlaku atas ℝ dan bertumpu pada rank. Banyak persamaan tidak menjamin konsistensi; periksa batas ukuran sebelum menafsirkan data.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini merangkum rank, konsistensi, dan banyak variabel bebas. Kriteria utamanya menghubungkan ruang kolom, solusi, dan nullitas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Persamaan vektor dan ruang kolom</h2></summary>

<p><strong>Catatan:</strong> Bab ini menafsirkan Ax=b sebagai pencarian bobot kombinasi kolom A. Eliminasi menguji konsistensi dan menunjukkan kolom pivot, tetapi operasi baris umumnya mengubah ruang kolom sebagai himpunan.</p>

<details>
<summary><h3>A. Perkalian matriks dengan vektor dari persamaan</h3></summary>
<p><strong>Catatan:</strong> Setiap baris A menghasilkan satu komponen Ax; banyaknya baris menentukan banyaknya komponen keluaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung Ax, menentukan ukuran masukan dan keluaran, serta menghubungkan Ax=b dengan sistem persamaan.</p>
<h4>Poin bahasan</h4>
<p>Jika A berukuran m×n, maka x∈ℝⁿ dan Ax∈ℝᵐ. Komponen ke-i Ax adalah hasil kali titik baris ke-i A dengan x. Persamaan Ax=b menyatakan semua m persamaan terpenuhi; Ax tidak terdefinisi jika x bukan vektor dengan n komponen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A=(aᵢⱼ) berukuran m×n dan x=(x₁,…,xₙ)ᵀ∈ℝⁿ, (Ax)ᵢ=Σⱼ₌₁ⁿaᵢⱼxⱼ, i=1,…,m. Jadi A memetakan ℝⁿ ke ℝᵐ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa ukuran A dan x. Untuk setiap baris, hitung yᵢ=aᵢ₁x₁+…+aᵢₙxₙ, lalu susun y=Ax. Untuk memperoleh sistem Ax=b, samakan setiap yᵢ dengan bᵢ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2,−1],[1,3],[0,4]] dan x=(3,−2)ᵀ. Hasil tiap baris adalah 2(3)−(−2)=8, 3−6=−3, dan 4(−2)=−8. Jadi Ax=(8,−3,−8)ᵀ∈ℝ³. Latihan: Hitung Ax untuk A=[[-1,2],[3,0],[2,−2]] dan x=(4,−1)ᵀ; tuliskan persamaan komponennya dengan b=Ax.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas perkalian matriks dengan satu vektor dan sistem yang bersesuaian, bukan perkalian matriks umum atau komposisi pemetaan.</p>
<h4>Keterkaitan</h4>
<p>Susunan koefisien mengikuti sistem persamaan linear di Bab 1B. Pembacaan Ax sebagai sistem menjadi dasar pembacaan kolom pada Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Kombinasi linear kolom</h3></summary>
<p><strong>Catatan:</strong> Dalam pembacaan kolom, komponen x menjadi bobot untuk kolom A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan Ax sebagai kombinasi kolom A dan menafsirkan Ax=b sebagai pencarian bobot yang menghasilkan b.</p>
<h4>Poin bahasan</h4>
<p>Jika A berukuran m×n, setiap kolom aⱼ∈ℝᵐ. Bobot xⱼ mengalikan aⱼ; jumlah berbobot menghasilkan vektor di ℝᵐ. Solusi Ax=b adalah representasi b, yang dapat tunggal atau tidak tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A=[a₁ … aₙ] dan x=(x₁,…,xₙ)ᵀ∈ℝⁿ, Ax=x₁a₁+…+xₙaₙ. Maka Ax=b berarti b adalah kombinasi linear kolom A dengan bobot x₁,…,xₙ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan kolom A, kalikan aⱼ dengan xⱼ, lalu jumlahkan. Untuk menyelesaikan Ax=b, cari bobot yang membuat jumlah tersebut sama dengan b dan verifikasi hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: a₁=(1,2,−1)ᵀ, a₂=(3,0,2)ᵀ, A=[a₁ a₂], dan x=(−2,1)ᵀ. Maka Ax=−2a₁+a₂=(−2,−4,2)ᵀ+(3,0,2)ᵀ=(1,−4,4)ᵀ. Latihan: Untuk a₁=(2,−1,0)ᵀ dan a₂=(−1,3,2)ᵀ, hitung 3a₁−2a₂ dan tuliskan sebagai perkalian matriks dengan vektor bobot.</p>
<h4>Batas Cakupan</h4>
<p>Kolom A berada di ℝᵐ, sedangkan vektor bobot berada di ℝⁿ; keduanya tidak sama. Pembahasan dibatasi pada sejumlah kolom berhingga.</p>
<h4>Keterkaitan</h4>
<p>Kombinasi kolom menjadi dasar ruang kolom dan uji konsistensi pada Subbab C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5.</p>
</details>

<details>
<summary><h3>C. Konsistensi sebagai keanggotaan ruang kolom</h3></summary>
<p><strong>Catatan:</strong> Konsistensi menanyakan apakah b dapat dicapai sebagai keluaran A; x adalah bobot yang dicari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan konsistensi Ax=b dengan b∈Col(A), membedakan ruang kolom dari himpunan solusi, dan menafsirkan syarat pada b.</p>
<h4>Poin bahasan</h4>
<p>Col(A) memuat semua keluaran Ax dan merupakan subruang ℝᵐ. Ax=b konsisten tepat ketika b∈Col(A). Baris [0 … 0|c], c≠0, pada matriks diperbesar tereduksi menandakan ketidakkonsistenan. Col(A) berisi vektor b, bukan vektor solusi x.</p>
<h4>Definisi &amp; notasi</h4>
<p>Col(A)={Ax:x∈ℝⁿ}={x₁a₁+…+xₙaₙ:xⱼ∈ℝ}⊆ℝᵐ. Sistem Ax=b konsisten jika dan hanya jika terdapat x∈ℝⁿ dengan Ax=b, atau setara dengan b∈Col(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Reduksi [A|b] dengan operasi baris. Baris [0 … 0|c], c≠0, berarti sistem tidak konsisten; jika tidak ada, sistem konsisten. Untuk b simbolis, eliminasi memberi syarat pada komponennya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,1],[2,−1],[3,0]] dan b=(p,q,r)ᵀ. Matriks diperbesarnya [[1,1|p],[2,−1|q],[3,0|r]]. Lakukan R₂←R₂−2R₁ dan R₃←R₃−3R₁, lalu R₃←R₃−R₂. Hasilnya [[1,1|p],[0,−3|q−2p],[0,0|r−p−q]]. Jadi sistem konsisten tepat ketika r=p+q, sehingga Col(A)={(p,q,r)ᵀ:r=p+q}. Jika syarat berlaku, x=(p+q)/3 dan y=(2p−q)/3 memenuhi sistem. Latihan: Untuk C=[[1,0],[0,1],[1,1]], tentukan syarat pada (u,v,w)ᵀ agar Cx=(u,v,w)ᵀ konsisten.</p>
<h4>Batas Cakupan</h4>
<p>Col(A)⊆ℝᵐ tidak sama dengan himpunan solusi {x∈ℝⁿ:Ax=b}; keduanya bahkan dapat berada di ruang berdimensi berbeda. Subbab ini tidak mengembangkan teori semua subruang.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memakai pembacaan kolom B dan membedakan Col(A) dari N(A), yang dibahas pada Bab 8D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5.</p>
</details>

<details>
<summary><h3>D. Pivot kolom asli dan pembangkit minimal</h3></summary>
<p><strong>Catatan:</strong> Eliminasi menentukan posisi pivot, tetapi kolom pembangkit Col(A) harus diambil dari A semula karena operasi baris dapat mengubah ruang kolom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan indeks kolom pivot, memilih kolom asli yang bersesuaian, dan menjelaskan mengapa kolom matriks tereduksi bukan penggantinya.</p>
<h4>Poin bahasan</h4>
<p>Indeks pivot pada bentuk eselon merujuk pada urutan kolom A. Kolom asli pada indeks pivot membentuk basis Col(A): bebas linear dan membangkitkan semua kolom A. Kolom nonpivot merupakan kombinasi kolom pivot.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika indeks kolom pivot ialah j₁,…,jᵣ, maka aⱼ₁,…,aⱼᵣ dari A semula adalah basis Col(A). Kolom pivot pada bentuk eselon menunjukkan indeksnya, bukan vektor basis yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Simpan A, reduksi salinannya, catat indeks kolom pivot, lalu ambil kolom berindeks sama dari A semula. Jangan gunakan kolom hasil reduksi sebagai pembangkit Col(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,2,1],[0,1,1],[1,3,2]]. Lakukan R₃←R₃−R₁, lalu R₃←R₃−R₂, sehingga diperoleh [[1,2,1],[0,1,1],[0,0,0]]. Pivot berada di kolom 1 dan 2. Ambil a₁=(1,0,1)ᵀ dan a₂=(2,1,3)ᵀ dari A semula. Kolom ketiga a₃=(1,1,2)ᵀ=a₂−a₁. Jadi Col(A)=span{a₁,a₂}; keduanya bebas linear karena komponen kedua memaksa koefisien a₂ nol, lalu komponen pertama memaksa koefisien a₁ nol. Latihan: Tentukan indeks pivot dan kolom asli pembangkit Col(D) untuk D=[[1,0,2],[2,1,5],[0,1,1]].</p>
<h4>Batas Cakupan</h4>
<p>Basis digunakan secara operasional sebagai kumpulan vektor bebas linear yang membangkitkan ruang kolom. Teori umum basis dan dimensi dibahas di Buku 09.</p>
<h4>Keterkaitan</h4>
<p>Prosedur ini melengkapi Subbab C dan menjelaskan dampak operasi baris pada Subbab F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>

<details>
<summary><h3>E. Dependensi kolom dan ketidakunikan bobot</h3></summary>
<p><strong>Catatan:</strong> Jika kolom bergantung dan b dapat dicapai, perubahan bobot tertentu mempertahankan hasil Ax=b.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan ketergantungan kolom dengan Ac=0, membuktikan ketidakunikan bobot untuk b yang tercapai, dan menyatakan semua bobot yang menghasilkan b.</p>
<h4>Poin bahasan</h4>
<p>Kolom bergantung tepat ketika Ac=0 untuk suatu c≠0. Jika Ax₀=b, maka A(x₀+tc)=b untuk semua t∈ℝ. Selisih dua bobot yang menghasilkan b berada di N(A). Ketergantungan tidak berarti semua b dapat dicapai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kolom a₁,…,aₙ bergantung linear jika c₁a₁+…+cₙaₙ=0 untuk koefisien yang tidak semuanya nol. Ini setara dengan Ac=0, c≠0. N(A)={c∈ℝⁿ:Ac=0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan Ac=0 untuk menguji ketergantungan. Jika c≠0 dan Ax₀=b, maka A(x₀+tc)=Ax₀+tAc=b. Semua bobot yang menghasilkan b berbentuk x=x₀+z, z∈N(A); bila b∉Col(A), bobot tidak ada.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: a₁=(1,1,0)ᵀ, a₂=(0,1,1)ᵀ, dan a₃=(1,2,1)ᵀ=a₁+a₂. Maka c=(−1,−1,1)ᵀ≠0 memenuhi Ac=0. Untuk b=(2,3,1)ᵀ, x₀=(2,1,0)ᵀ memberi Ax₀=2a₁+a₂=b. Jadi x(t)=x₀+tc=(2−t,1−t,t)ᵀ menghasilkan b untuk setiap t∈ℝ karena −a₁−a₂+a₃=0. Latihan: Untuk a₁=(1,0)ᵀ, a₂=(1,1)ᵀ, a₃=(2,1)ᵀ, cari relasi ketergantungan tak trivial dan satu keluarga bobot yang menghasilkan b=(3,2)ᵀ.</p>
<h4>Batas Cakupan</h4>
<p>Ketidakunikan dibahas hanya untuk b∈Col(A). Klasifikasi umum solusi dan dimensi ruang nol dibahas di bab terkait.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menafsirkan bobot kombinasi kolom Ax=b dan menggunakan ruang nol, bukan sekadar mengulang selisih solusi A(u−v)=0 dari Bab 9B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>

<details>
<summary><h3>F. Baris tereduksi tidak menjaga ruang kolom sebagai himpunan</h3></summary>
<p><strong>Catatan:</strong> Operasi baris mempertahankan rank dan ruang nol, tetapi umumnya mengubah Col(A). Rank yang sama tidak berarti ruang kolom sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan invariansi rank dan ruang nol dari perubahan ruang kolom serta menjelaskan hubungan Col(R)=E Col(A).</p>
<h4>Poin bahasan</h4>
<p>Jika R diperoleh melalui operasi baris, R=EA untuk E invertibel. Maka Col(R)=E Col(A), yang umumnya berbeda dari Col(A). Karena E invertibel, Rx=0 setara dengan Ax=0, sehingga N(R)=N(A) dan rank tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk R=EA, setiap kolom R adalah transformasi E terhadap kolom A; Col(R)={Ey:y∈Col(A)}. E umumnya mengubah vektor, sehingga Col(R)≠Col(A), meskipun rank(R)=rank(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan kombinasi kolom A dan R di ruang keluaran yang sama; jika mungkin, temukan vektor yang hanya berada di salah satu ruang. Jangan simpulkan kesamaan ruang kolom dari rank yang sama. Untuk basis Col(A), gunakan indeks pivot dari R dan kolom asli A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,2],[3,6]], sehingga Col(A)={t(1,3)ᵀ:t∈ℝ}. Operasi R₂←R₂−3R₁ memberi R=[[1,2],[0,0]], sehingga Col(R)={t(1,0)ᵀ:t∈ℝ}. Keduanya ber-rank 1, tetapi berbeda: (1,3)ᵀ∈Col(A) dan bukan Col(R), sedangkan (1,0)ᵀ∈Col(R) dan bukan Col(A). Latihan: Untuk B=[[2,1],[4,2]], lakukan R₂←R₂−2R₁, nyatakan kedua ruang kolom, dan berikan satu vektor pembeda.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menjelaskan dampak operasi baris; sifat matriks elementer secara formal dibahas di Buku 08. Untuk basis Col(A), gunakan prosedur kolom pivot asli pada Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjelaskan mengapa kolom pivot harus diambil dari A semula. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1, §3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §2.8.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Koefisien berparameter dan pembagian kasus</h2></summary>

<p><strong>Catatan:</strong> Parameter dapat menolkan pivot. Periksa kasus nol sebelum membagi agar ketidakkonsistenan atau solusi tak hingga tidak terlewat.</p>

<details>
<summary><h3>A. Parameter tetap dan variabel solusi</h3></summary>
<p><strong>Catatan:</strong> Tetapkan nilai parameter sebelum mencari variabel solusi; klasifikasikan semua nilai parameter yang mungkin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan parameter dari variabel solusi, menulis keluarga sistem dengan jelas, dan menjelaskan perubahan jumlah solusi saat parameter berubah.</p>
<h4>Poin bahasan</h4>
<p>Parameter a ditetapkan terlebih dahulu dan menentukan koefisien sistem. Variabel solusi, seperti x dan y, dicari melalui eliminasi. Parameter dapat mengubah pivot atau determinan; klasifikasi harus mencakup semua nilai parameter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam A(a)u=c(a), a∈ℝ adalah parameter dan u=(x,y,…)ᵀ adalah vektor variabel solusi. Untuk a=a₀, analisis A(a₀)u=c(a₀). Parameter bukan kolom variabel tambahan, kecuali soal memintanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan u dan tandai parameter. 2. Bentuk [A(a) | c(a)]. 3. Lakukan eliminasi simbolik dan catat calon pembagi g(a). 4. Pisahkan g(a)=0 dan g(a)≠0 sebelum membagi. 5. Tentukan konsistensi dan banyaknya solusi pada tiap cabang, misalnya dengan rank(A) dan rank([A | c]).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan x+2y=5 dan 3x+ay=8. Matriks diperbesar [[1, 2 | 5], [3, a | 8]]. Dengan R₂←R₂−3R₁ diperoleh [[1, 2 | 5], [0, a−6 | −7]]. Jika a≠6, y=−7/(a−6) dan x=5+14/(a−6). Jika a=6, baris kedua menyatakan 0=−7, jadi sistem tidak konsisten. Untuk a=7, (x,y)=(19,−7); pemeriksaan memberi 19+2(−7)=5 dan 3(19)+7(−7)=8.<br>Latihan: Klasifikasikan 2x+y=6 dan x+ay=4 untuk semua a∈ℝ. Tentukan nilai a yang membuat matriks koefisien singular dan periksa konsistensinya.</p>
<h4>Batas Cakupan</h4>
<p>Parameter adalah data tetap saat sistem untuk nilai tertentu dianalisis. Pembahasan ini tidak menjadikannya variabel solusi atau membahas optimasi terhadapnya.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini membedakan koefisien dan variabel, lalu menjadi dasar percabangan pivot. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.1, §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Memisahkan kasus sebelum membagi</h3></summary>
<p><strong>Catatan:</strong> Uji setiap calon pembagi berparameter sebagai nol dan tak nol sebelum melakukan pembagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali faktor yang mungkin nol, membagi kasus sebelum pembagian, dan mengklasifikasikan setiap cabang tanpa kehilangan solusi.</p>
<h4>Poin bahasan</h4>
<p>Ekspresi pivot seperti a−1 harus diuji. Jika a−1≠0, pembagian sah; jika a−1=0, selesaikan baris tanpa pembagian. Baris 0=0 adalah identitas, sedangkan 0=c dengan c≠0 adalah kontradiksi. Periksa hasil pada sistem asal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dari (a−1)y=2, pembagian dengan a−1 hanya sah untuk a≠1. Pada a=1 diperoleh 0=2, sehingga sistem tidak memiliki solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Eliminasi tanpa membagi dengan ekspresi berparameter. 2. Catat faktor calon pembagi g(a). 3. Bentuk cabang g(a)=0 dan g(a)≠0. 4. Selesaikan cabang tak nol. 5. Pada cabang nol, substitusikan nilai parameter dan klasifikasikan barisnya. 6. Cocokkan kesimpulan dengan sistem asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan x+y=3 dan x+ay=5. Matriks [[1, 1 | 3], [1, a | 5]]. Dengan R₂←R₂−R₁ diperoleh [[1, 1 | 3], [0, a−1 | 2]]. Jika a≠1, y=2/(a−1) dan x=(3a−5)/(a−1). Jika a=1, 0=2, jadi tidak ada solusi. Untuk a=3, (x,y)=(2,1), dan kedua persamaan terpenuhi: 2+1=3 serta 2+3=5.<br>Latihan: Analisis 2x+y=7 dan 2x+ay=9. Pisahkan nilai a yang membuat koefisien y hasil eliminasi nol, lalu tentukan solusi atau ketidakkonsistenannya.</p>
<h4>Batas Cakupan</h4>
<p>Menandai penyebut nol setelah memperoleh rumus tidak cukup; kasus itu harus dianalisis tersendiri dari baris hasil eliminasi atau sistem asal.</p>
<h4>Keterkaitan</h4>
<p>Prosedur ini memakai operasi baris elementer yang sah dan melengkapi pemeriksaan kasus. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>C. Parameter yang mengubah unik menjadi tak hingga</h3></summary>
<p><strong>Catatan:</strong> Saat pivot hilang, periksa apakah baris tersisa menjadi identitas, kontradiksi, atau kendala dengan variabel bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan hilangnya pivot yang menghasilkan tak hingga banyak solusi dari yang menghasilkan sistem tidak konsisten, serta mengaitkan jumlah solusi dengan rank.</p>
<h4>Poin bahasan</h4>
<p>Baris [0, 0 | 0] tidak menambah kendala dan dapat menyisakan variabel bebas. Baris [0, 0 | c], c≠0, adalah kontradiksi. Rank matriks koefisien dan matriks diperbesar menentukan konsistensi serta jumlah solusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sistem konsisten jika rank(A)=rank([A | c]). Untuk n variabel, solusi tunggal terjadi jika rank(A)=n; jika konsisten dan rank(A)&lt;n, solusinya tak hingga banyak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Eliminasi dengan parameter tetap simbolik. 2. Cari nilai yang menolkan pivot. 3. Substitusikan nilai itu ke seluruh baris sebelum membagi. 4. Identifikasi identitas, kontradiksi, atau variabel bebas. 5. Selesaikan cabang pivot tak nol dan klasifikasikan solusinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x+y=4 dan 2x+ay=8, matriks [[1, 1 | 4], [2, a | 8]]. R₂←R₂−2R₁ memberi [[1, 1 | 4], [0, a−2 | 0]]. Jika a≠2, y=0 dan x=4, jadi solusi tunggal (4,0). Jika a=2, baris kedua menjadi 0=0 dan x+y=4; maka (x,y)=(4−t,t), t∈ℝ, memberi tak hingga banyak solusi. Pada a=0, (4,0) memenuhi kedua persamaan.<br>Latihan: Klasifikasikan 3x−y=2 dan 6x+ay=4 untuk semua a∈ℝ; tentukan apakah solusinya tunggal, tak hingga banyak, atau tidak ada.</p>
<h4>Batas Cakupan</h4>
<p>Tak hingga banyak solusi memerlukan konsistensi dan rank(A) lebih kecil daripada jumlah variabel. Jangan mencoret faktor yang bernilai nol; substitusikan nilai parameternya terlebih dahulu.</p>
<h4>Keterkaitan</h4>
<p>Kasus ini melengkapi kontradiksi pada Bab 12B dan memakai konsep rank, variabel pivot, serta variabel bebas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2, §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>
</details>

<details>
<summary><h3>D. Dua parameter dan syarat kompatibilitas</h3></summary>
<p><strong>Catatan:</strong> Periksa kompatibilitas ruas kanan khususnya saat parameter koefisien menolkan pivot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan pasangan parameter yang menghasilkan sistem konsisten, lalu membedakan solusi tunggal, tak hingga banyak, dan tidak ada solusi.</p>
<h4>Poin bahasan</h4>
<p>Parameter pada koefisien menentukan kapan pivot hilang; parameter ruas kanan menentukan kompatibilitas. Klasifikasi harus berupa kondisi pada pasangan (a,b), bukan hanya pada a.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A(a)u=c(b), sistem konsisten jika rank(A(a))=rank([A(a) | c(b)]). Jika koefisien suatu baris hasil eliminasi nol, ruas kanannya juga harus nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Eliminasi sambil mempertahankan parameter. 2. Catat pivot yang dapat nol. 3. Selesaikan cabang pivot tak nol. 4. Pada cabang pivot nol, samakan ruas kanan baris terkait dengan nol. 5. Jika syarat terpenuhi, tentukan apakah masih ada variabel bebas; jika tidak, sistem tidak konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Analisis x+2y=5 dan 3x+ay=b. Matriks [[1, 2 | 5], [3, a | b]]. R₂←R₂−3R₁ memberi [[1, 2 | 5], [0, a−6 | b−15]]. Jika a≠6, solusi tunggal ialah y=(b−15)/(a−6) dan x=5−2(b−15)/(a−6). Jika a=6, baris kedua menjadi 0=b−15: untuk b=15 ada tak hingga banyak solusi (x,y)=(5−2t,t), t∈ℝ; untuk b≠15 tidak ada solusi. Untuk (a,b)=(7,16), y=1 dan x=3; pemeriksaan memberi 3+2=5 dan 9+7=16.<br>Latihan: Untuk 2x−y=3 dan 4x+ay=b, tentukan pasangan (a,b) yang memberi solusi tunggal, tak hingga banyak solusi, atau tidak ada solusi.</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi mencakup semua pasangan parameter yang diizinkan. Terapkan pula batasan domain tambahan, jika ada, seperti a&gt;0.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memperluas percabangan satu parameter dengan syarat kompatibilitas ruas kanan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3, §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8.</p>
</details>

<details>
<summary><h3>E. Pivot nol yang dapat ditukar</h3></summary>
<p><strong>Catatan:</strong> Pivot nol pada posisi tertentu dapat diatasi dengan pertukaran baris jika kolom itu masih memiliki entri tak nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan pivot nol akibat pilihan baris dari singularitas matriks, serta memakai pertukaran baris untuk melanjutkan eliminasi.</p>
<h4>Poin bahasan</h4>
<p>Jika posisi pivot nol, periksa entri di bawahnya pada kolom yang sama. Entri tak nol dapat dipindahkan dengan pertukaran baris. Jika semua entri tersisa nol, lanjutkan ke kolom berikutnya dan tetap periksa konsistensi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rᵢ↔Rⱼ menukar dua baris matriks diperbesar tanpa mengubah himpunan solusi. Pivot adalah entri tak nol yang digunakan untuk eliminasi; pivot sementara nol tidak membuktikan bahwa matriks singular.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih kolom pivot dan periksa baris aktif. 2. Jika entrinya nol, cari entri tak nol di bawahnya. 3. Tukar baris jika ditemukan, lalu lanjutkan eliminasi. 4. Jika tidak ditemukan, lewati kolom itu. 5. Setelah eliminasi, periksa konsistensi dan jumlah solusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk a=0, sistem ax+y=3 dan 2x+y=5 menjadi 0x+y=3 dan 2x+y=5. Matriks [[0, 1 | 3], [2, 1 | 5]]. Tukar R₁↔R₂ untuk memperoleh [[2, 1 | 5], [0, 1 | 3]]. Substitusi balik memberi y=3, lalu 2x+3=5 ⇒ x=1. Verifikasi: 0(1)+3=3 dan 2(1)+3=5.<br>Latihan: Selesaikan 0x+2y=6 dan 3x+y=7. Tunjukkan matriks setelah pertukaran baris yang diperlukan dan periksa solusi pada sistem asal.</p>
<h4>Batas Cakupan</h4>
<p>Di sini pertukaran baris mengatasi pivot nol secara aljabar. Pemilihan pivot untuk kestabilan numerik dan galat pembulatan merupakan persoalan berbeda.</p>
<h4>Keterkaitan</h4>
<p>Pertukaran baris adalah operasi baris elementer; pivot nol berbeda dari pivot kecil yang dapat menimbulkan galat pembulatan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>F. Memeriksa cabang parameter pada sistem asal</h3></summary>
<p><strong>Catatan:</strong> Pastikan cabang mencakup seluruh domain parameter dan substitusikan solusi ke setiap persamaan asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa kelengkapan cabang, memverifikasi rumus solusi pada persamaan asal, dan memastikan nilai khusus tidak hilang akibat pembagian.</p>
<h4>Poin bahasan</h4>
<p>Cabang g(a)=0 dan g(a)≠0 harus saling lepas dan mencakup domain parameter. Rumus solusi harus memenuhi semua persamaan asal. Uji numerik membantu menemukan kesalahan, tetapi bukan bukti untuk seluruh nilai parameter.</p>
<h4>Definisi &amp; notasi</h4>
<p>Klasifikasi lengkap jika gabungan domain cabang mencakup seluruh domain parameter dan irisan cabang kosong. Verifikasi berarti memasukkan solusi ke setiap persamaan awal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Daftarkan faktor yang menjadi syarat pembagian. 2. Bentuk cabang nol dan tak nol. 3. Nyatakan solusi atau alasan ketidakkonsistenan pada tiap cabang. 4. Substitusikan solusi ke semua persamaan asal. 5. Uji nilai wakil tiap cabang sebagai pemeriksaan tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Analisis 2x−y=1 dan ax+y=4. Matriks [[2, −1 | 1], [a, 1 | 4]]. R₂←2R₂−aR₁ memberi [[2, −1 | 1], [0, a+2 | 8−a]]. Jika a≠−2, y=(8−a)/(a+2) dan x=5/(a+2). Substitusi memberi 2x−y=[10−(8−a)]/(a+2)=1 dan ax+y=[5a+8−a]/(a+2)=4. Jika a=−2, baris kedua menjadi 0=10, jadi sistem tidak konsisten. Untuk a=0, (x,y)=(5/2,4), yang memenuhi kedua persamaan; untuk a=−2, persamaan asal menuntut −2x+y sekaligus −1 dan 4.<br>Latihan: Periksa secara simbolik dan dengan substitusi 3x+y=8 dan ax−2y=1. Tentukan nilai parameter yang perlu dipisahkan, lalu uji satu nilai pada tiap cabang.</p>
<h4>Batas Cakupan</h4>
<p>Uji numerik tidak membuktikan hasil untuk semua parameter. Pembuktian umum memerlukan eliminasi simbolik, pemeriksaan seluruh cabang, dan substitusi rumus solusi ke sistem asal.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan percabangan parameter dan pemeriksaan substitusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3, §3.2–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.5, §2.8.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Banyak ruas kanan dengan koefisien yang sama</h2></summary>

<p><strong>Catatan:</strong> Eliminasi dapat digunakan kembali saat matriks koefisien tetap. Tiap ruas kanan tetap tugas tersendiri; konsistensi dan solusi diperiksa per tugas.</p>

<details>
<summary><h3>A. Memisahkan masalah A yang sama</h3></summary>
<p><strong>Catatan:</strong> Dua ruas kanan menyatakan dua sistem, bukan persamaan tambahan bagi satu solusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali Axⱼ=bⱼ sebagai sistem berkoefisien sama dengan solusi yang dapat berbeda, bukan satu x yang harus memenuhi semua ruas kanan.</p>
<h4>Poin bahasan</h4>
<p>A menetapkan koefisien dan ukuran; tiap bⱼ menetapkan satu tugas, dengan solusi xⱼ tersendiri. Jejak eliminasi dapat digunakan kembali, tetapi hasil dibaca per ruas kanan. Satu x memenuhi Ax=b₁ dan Ax=b₂ sekaligus hanya jika b₁=b₂.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan A∈ℝᵐˣⁿ dan b₁,…,bₖ∈ℝᵐ. Keluarga Axⱼ=bⱼ, xⱼ∈ℝⁿ, memiliki koefisien sama. Tiap sistem dapat tidak konsisten, memiliki satu solusi, atau banyak solusi; keluarga ini bukan satu sistem dengan x yang sama untuk semua bⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan A dan tulis tiap bⱼ. 2. Perlakukan Ax₁=b₁,…,Axₖ=bₖ sebagai tugas terpisah. 3. Pilih operasi baris untuk menyederhanakan A. 4. Terapkan jejak yang sama pada tiap bⱼ, lalu selesaikan setiap sistem. 5. Periksa Axⱼ=bⱼ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan 2x+y=5, x−y=1 dan 2x+y=4, x−y=2. Sistem pertama: kalikan persamaan kedua dengan 2, lalu kurangkan dari persamaan pertama; 3y=3, jadi y=1 dan x=2. Maka x₁=(2,1); pemeriksaan memberi 5 dan 1. Sistem kedua: operasi sama memberi 3y=0, jadi y=0 dan x=2. Maka x₂=(2,0); pemeriksaan memberi 4 dan 2. Koefisien sama, tetapi ruas kanan dan solusi berbeda.<br />Latihan: Selesaikan terpisah 3x+y=8, x−y=0 dan 3x+y=7, x−y=1. Verifikasi tiap solusi pada kedua persamaan yang bersesuaian.</p>
<h4>Batas Cakupan</h4>
<p>Beberapa bⱼ bukan persamaan bagi satu x. Konsistensi dan ketunggalan solusi tidak diasumsikan; periksa tiap ruas kanan.</p>
<h4>Keterkaitan</h4>
<p>Pemisahan A dan b menyiapkan pencatatan beberapa ruas kanan pada Bab 13B serta membedakan sifat A dari pasangan A,b. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Menerapkan operasi pada semua kolom ruas kanan</h3></summary>
<p><strong>Catatan:</strong> Satu jejak operasi baris dapat digunakan bersama, tetapi tiap kolom ruas kanan tetap tugas tersendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun sistem berkoefisien sama dalam satu matriks diperbesar, menerapkan operasi pada semua kolom ruas kanan, lalu membaca tiap sistem terpisah.</p>
<h4>Poin bahasan</h4>
<p>Untuk k ruas kanan, susun [A|b₁ … bₖ]. Tiap operasi baris berlaku pada seluruh entri baris, termasuk semua kolom kanan. Pivot digunakan bersama, tetapi konsistensi dan solusi diperiksa per kolom. Hasil eliminasi bukan otomatis invers A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A∈ℝᵐˣⁿ dan B=[b₁ … bₖ]∈ℝᵐˣᵏ, [A|B]=[A|b₁ … bₖ]. Operasi baris menghasilkan [EA|EB]; E menyatakan efek komposisi operasi, bukan otomatis invers A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Susun B dari kolom bⱼ. 2. Bentuk [A|B]. 3. Pilih pivot di bagian A. 4. Terapkan operasi pada seluruh matriks. 5. Periksa kendala tiap kolom dan baca solusi terkait. 6. Verifikasi Axⱼ=bⱼ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan x+2y=5, 3x+y=7 serta x+2y=0, 3x+y=5. Matriks gabungan [[1, 2 | 5, 0], [3, 1 | 7, 5]]. Operasi R₂←R₂−3R₁ memberi [[1, 2 | 5, 0], [0, −5 | −8, 5]]. Kolom pertama: y=8/5, x=5−16/5=9/5. Kolom kedua: y=−1, x=2. Jadi x₁=(9/5,8/5) dan x₂=(2,−1); substitusi menghasilkan ruas kanan masing-masing (5,7) dan (0,5).<br />Latihan: Bentuk matriks diperbesar gabungan dan selesaikan 2x+y=7, x−y=2 serta 2x+y=1, x−y=−2. Tampilkan operasi pada semua kolom dan verifikasi solusi.</p>
<h4>Batas Cakupan</h4>
<p>Operasi pada [A|B] mempertahankan kesetaraan sistem hanya jika diterapkan ke seluruh baris. Bagian kanan hasil reduksi bukan otomatis A⁻¹; invers memerlukan konstruksi dan syarat khusus.</p>
<h4>Keterkaitan</h4>
<p>Prosedur ini menerapkan operasi baris pada matriks diperbesar dan mengembangkan pemisahan sistem pada Bab 13A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>C. Ruas kanan kompatibel pada A singular</h3></summary>
<p><strong>Catatan:</strong> A yang sama dapat menerima satu ruas kanan dan menolak yang lain; uji kompatibilitas dilakukan per kolom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan syarat konsistensi dari baris nol pada bagian koefisien setelah eliminasi, memeriksanya untuk tiap ruas kanan, dan menyatakan solusi sistem yang konsisten.</p>
<h4>Poin bahasan</h4>
<p>Baris berkoefisien nol memberi syarat pada ruas kanan. Baris [0 … 0|c], c≠0, adalah kontradiksi. Periksa syarat per kolom: Ax=b konsisten tepat ketika b∈Col(A). Jika konsisten, nyatakan peubah bebas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ax=b konsisten jika ada x yang memenuhi persamaan; ekuivalen dengan b∈Col(A). Baris [0 … 0|0] tidak menambah kendala pada peubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Eliminasi [A|b] atau [A|b₁ … bₖ]. 2. Catat baris berkoefisien nol. 3. Untuk tiap kolom, periksa entri pada baris tersebut. 4. Jika muncul 0=c dengan c≠0, sistem tidak konsisten. 5. Jika tidak, tentukan peubah pivot dan bebas, lalu tulis semua solusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan 2x−y=3, 4x−2y=6 dengan tugas berkoefisien sama tetapi ruas kanan 2 dan 5. Matriks gabungan [[2, −1 | 3, 2], [4, −2 | 6, 5]]. R₂←R₂−2R₁ memberi [[2, −1 | 3, 2], [0, 0 | 0, 1]]. Kolom pertama konsisten: tetapkan y=t, maka x=(3+t)/2. Seluruh solusi ialah ((3+t)/2,t), t∈ℝ. Kolom kedua memberi 0=1, sehingga tidak konsisten.<br />Latihan: Untuk A dengan baris (1,3) dan (2,6), uji ruas kanan (4,8) dan (4,9). Nyatakan seluruh solusi yang ada dengan satu parameter.</p>
<h4>Batas Cakupan</h4>
<p>A singular tidak membuat semua ruas kanan tidak konsisten: sebagian berada di Col(A). Konsistensi juga tidak menjamin solusi tunggal; jumlah solusi bergantung pada peubah bebas.</p>
<h4>Keterkaitan</h4>
<p>Uji ini menghubungkan keanggotaan Col(A) dengan baris kontradiksi hasil eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4, §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p>
</details>

<details>
<summary><h3>D. Superposisi untuk solusi yang diketahui</h3></summary>
<p><strong>Catatan:</strong> Kombinasi solusi menghasilkan kombinasi ruas kanan yang sama; solusi bagi satu ruas kanan tetap belum tentu tertutup terhadap penjumlahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan linearitas perkalian matriks untuk membangun solusi bagi kombinasi ruas kanan dan membedakannya dari klaim bahwa solusi satu ruas kanan membentuk ruang vektor.</p>
<h4>Poin bahasan</h4>
<p>Jika Au=b₁ dan Av=b₂, maka A(su+tv)=sb₁+tb₂ untuk s,t∈ℝ. Kombinasi ini memberi solusi bagi ruas kanan gabungan, belum tentu seluruh solusi. Untuk b tetap tak nol, penjumlahan dua solusi umumnya memberi 2b, bukan b.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A∈ℝᵐˣⁿ, Au=b₁, Av=b₂, dan s,t∈ℝ, A(su+tv)=sAu+tAv=sb₁+tb₂. Jadi su+tv solusi bagi ruas kanan sb₁+tb₂.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan Au=b₁ dan Av=b₂. 2. Tentukan s,t. 3. Hitung x=su+tv dan b=sb₁+tb₂. 4. Verifikasi Ax=b. 5. Jika diminta semua solusi, tambahkan ruang nol; solusi yang dibangun belum tentu tunggal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil A=[[1,2],[2,1]], u=(1,2), dan v=(2,−1). Au=(5,4), sedangkan Av=(0,3). Maka w=2u−v=(0,5) dan ruas kanan gabungannya 2(5,4)−(0,3)=(10,5). Pemeriksaan: Aw=(10,5), jadi w solusi bagi ruas kanan tersebut.<br />Latihan: Untuk A=[[2,1],[1,3]], ambil u=(1,0) dan v=(0,2). Hitung b₁=Au dan b₂=Av, lalu tentukan solusi bagi 3b₁−2b₂ dengan kombinasi sama pada u dan v. Verifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Superposisi mengombinasikan solusi dan ruas kanannya. Untuk b tetap tak nol, himpunan solusi Ax=b umumnya bukan ruang vektor dan tidak otomatis tertutup terhadap penjumlahan atau perkalian skalar.</p>
<h4>Keterkaitan</h4>
<p>Linearitas memperluas sifat sistem homogen dan menjelaskan perlunya mengombinasikan ruas kanan bersama solusi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5–§1.6.</p>
</details>

<details>
<summary><h3>E. Informasi rank yang dapat dipakai ulang</h3></summary>
<p><strong>Catatan:</strong> Rank dan ruang nol ditentukan oleh A; konsistensi dan solusi khusus bergantung pada ruas kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan informasi yang bergantung hanya pada A dari yang bergantung pada A,b, serta memakai rank dan nullitas untuk menentukan jumlah parameter solusi.</p>
<h4>Poin bahasan</h4>
<p>Untuk A tetap, rank r, ruang nol N(A), dan nullitas n−r tetap. Ax=b konsisten tepat ketika rank(A)=rank([A|b]). Jika konsisten, semua solusi berbentuk xₚ+N(A), dengan xₚ satu solusi khusus. Ada n−r parameter bebas; xₚ dapat berbeda untuk tiap ruas kanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A∈ℝᵐˣⁿ dengan rank r, dim N(A)=n−r. Jika Ax=b konsisten dan Axₚ=b, seluruh solusi ialah xₚ+N(A)={xₚ+z:z∈N(A)}. Uji rank dilakukan untuk tiap [A|bⱼ].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Reduksi A untuk memperoleh rank dan peubah bebas. 2. Selesaikan Ax=0 untuk N(A), yang berlaku bagi semua ruas kanan. 3. Uji konsistensi tiap bⱼ melalui baris akhir atau rank. 4. Untuk bⱼ konsisten, cari xₚ,ⱼ. 5. Tulis xₚ,ⱼ+N(A), dengan n−r parameter bebas. 6. Jangan gunakan solusi khusus lama untuk ruas kanan baru tanpa verifikasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil A=[[1,1,0],[0,1,1],[1,2,1]]. Baris ketiga jumlah dua baris pertama, sehingga rank(A)=2 dan nullitas=3−2=1. Persamaan memberi x+y=b₁, y+z=b₂, dengan syarat b₃=b₁+b₂. Untuk b=(2,3,5), syarat terpenuhi. Tetapkan y=t; maka x=2−t dan z=3−t. Seluruh solusi ialah (2−t,t,3−t), t∈ℝ. Untuk b′=(1,4,6), syarat gagal karena 6≠1+4; sistem tidak konsisten. Rank dan ruang nol A tetap sama.<br />Latihan: Untuk A=[[1,0,1],[0,1,1],[1,1,2]], tentukan rank dan nullitas. Uji b=(3,2,5) dan b=(3,2,6); tulis seluruh solusi yang ada sebagai xₚ+N(A).</p>
<h4>Batas Cakupan</h4>
<p>Rank dan ruang nol tidak menentukan konsistensi ruas kanan baru atau solusi khususnya. Uji setiap b; solusi khusus lama tidak dapat disalin tanpa pemeriksaan.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menggabungkan bentuk seluruh solusi x=xₚ+N(A), uji kompatibilitas, dan hubungan rank-nullitas. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2–§3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.8–§2.9.</p>
</details>

</details>
<details>
<summary><h2>Bab 14: Model campuran dan neraca linear</h2></summary>
<p><strong>Catatan:</strong> Model neraca menerjemahkan konservasi dan komposisi menjadi persamaan linear. Tetapkan arti variabel, satuan, dan syarat fisik; periksa solusi secara aljabar dan kontekstual.</p>

<details>
<summary><h3>A. Variabel besaran dan satuan dalam model</h3></summary>
<p><strong>Catatan:</strong> Tetapkan arti dan satuan besaran sebelum memilih koefisien agar persamaan dapat ditafsirkan dan satuannya konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan variabel sebagai besaran terukur, memakai satuan konsisten, dan membedakan besaran tak diketahui dari data tetap.</p>
<h4>Poin bahasan</h4>
<p>Bedakan massa, volume, jumlah benda, kadar, dan massa zat; samakan satuan suku yang dijumlahkan; nyatakan kadar sebagai fraksi; anggap koefisien tetap hanya jika proses mempertahankannya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika x dan y adalah massa bahan dalam kg, sedangkan c₁ dan c₂ fraksi massa zat tanpa satuan, massa zat dalam campuran ialah c₁x+c₂y kg. Contoh: 20%=0,20.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan variabel dan satuannya, tulis target, ubah persen menjadi fraksi, lalu bentuk neraca seperti x+y=M kg dan c₁x+c₂y=K kg. Pastikan satuan semua suku dalam persamaan sama. Kadar yang berubah selama proses mungkin memerlukan model lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bahan berkadar 10% dan 40% dicampur menjadi 12 kg dengan 3 kg zat. Sistem: x+y=12 dan 0,1x+0,4y=3. Kalikan persamaan kedua dengan 10: x+4y=30. Kurangi persamaan pertama: 3y=18, jadi y=6 kg; x=12−6=6 kg. Pemeriksaan: 6+6=12 dan 0,1(6)+0,4(6)=3. Jawaban: masing-masing 6 kg. Latihan: Bahan berkadar 15% dan 35% membentuk 20 kg campuran dengan 5 kg zat. Tentukan massa masing-masing dan periksa kedua neraca.</p>
<h4>Batas Cakupan</h4>
<p>Model mengandaikan kadar tetap serta tidak ada reaksi, penguapan, penyusutan, atau kehilangan. Jika asumsi ini tidak berlaku, perluas neraca.</p>
<h4>Keterkaitan</h4>
<p>Penetapan variabel menjadi dasar neraca pada Bab 14B; penyelesaian mengikuti sistem linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>

<details>
<summary><h3>B. Neraca total dan neraca komponen</h3></summary>
<p><strong>Catatan:</strong> Neraca total dan neraca komponen menyatakan informasi berbeda; keduanya tidak otomatis saling menggantikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan neraca dari informasi fisik, menyatakan satuannya, dan menggunakan kendala yang cukup untuk menentukan besaran tak diketahui.</p>
<h4>Poin bahasan</h4>
<p>Neraca total menjumlahkan massa bahan; neraca komponen menjumlahkan massa zat. Dua persamaan menghasilkan solusi tunggal hanya jika independen. Substitusi memeriksa kedua neraca.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk massa x,y dalam kg, kadar c₁,c₂, massa total M kg, dan massa zat K kg, neracanya x+y=M dan c₁x+c₂y=K. Kadar campuran ialah K/M jika M≠0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk kedua neraca, selesaikan dengan eliminasi atau substitusi, lalu substitusikan hasil ke persamaan semula. Periksa satuan dan, untuk massa, x≥0 serta y≥0. Jika kadar sama, sistem dapat bergantung atau tidak konsisten, bergantung pada M dan K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Kadar bahan 20% dan 60%; target 15 kg dan 6,2 kg zat. Sistem: x+y=15, 0,2x+0,6y=6,2. Kalikan persamaan kedua dengan 5: x+3y=31. Kurangi persamaan pertama: 2y=16, sehingga y=8 kg dan x=7 kg. Pemeriksaan: 7+8=15; 0,2(7)+0,6(8)=6,2. Jawaban: 7 kg dan 8 kg. Latihan: Kadar 10% dan 50% menghasilkan 18 kg campuran dengan 5,4 kg zat. Tentukan massa kedua bahan dan verifikasi neracanya.</p>
<h4>Batas Cakupan</h4>
<p>Neraca mengandaikan tidak ada bahan atau komponen yang hilang maupun terbentuk. Ubah persen menjadi fraksi sebelum menghitung; kehilangan atau perubahan kadar memerlukan model tambahan.</p>
<h4>Keterkaitan</h4>
<p>Eliminasi Gauss menyelesaikan kedua neraca; Bab 14C membahas kelayakan fisik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>

<details>
<summary><h3>C. Kelayakan fisik setelah solusi aljabar</h3></summary>
<p><strong>Catatan:</strong> Solusi persamaan belum tentu dapat diwujudkan. Massa negatif dapat menunjukkan target yang tidak layak, bukan kesalahan eliminasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kebenaran aljabar dari kelayakan fisik dan menjelaskan kendala yang dilanggar.</p>
<h4>Poin bahasan</h4>
<p>Massa memenuhi x≥0 dan y≥0; batas stok, misalnya x≤S, juga harus diuji. Ketidaklayakan fisik berbeda dari ketidakkonsistenan sistem.</p>
<h4>Definisi &amp; notasi</h4>
<p>Solusi layak memenuhi persamaan dan semua syarat fisik. Sistem dapat memiliki solusi tunggal yang melanggar nonnegativitas atau batas stok.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan sistem, periksa substitusi dan satuan, lalu uji setiap pertidaksamaan. Laporkan secara terpisah apakah sistem konsisten dan apakah solusinya layak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Kadar 15% dan 45%, target 12 kg dan 6,6 kg zat. Sistem: x+y=12, 0,15x+0,45y=6,6. Kalikan persamaan kedua dengan 20: 3x+9y=132; bagi 3: x+3y=44. Kurangi x+y=12: 2y=32, jadi y=16 kg dan x=−4 kg. Pemeriksaan: −4+16=12; 0,15(−4)+0,45(16)=6,6. Sistem konsisten, tetapi tidak layak karena x&lt;0. Kadar sasaran 6,6/12=55% juga di luar rentang 15%–45%. Latihan: Kadar 20% dan 50% ditargetkan menghasilkan 10 kg campuran dengan 3 kg zat. Tentukan solusi aljabar dan apakah massanya layak.</p>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan mencakup kendala yang dinyatakan, bukan optimasi biaya atau pencarian solusi terbaik di antara banyak solusi layak.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini digunakan pada model aliran Bab 15B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>

<details>
<summary><h3>D. Model produksi dengan tiga produk</h3></summary>
<p><strong>Catatan:</strong> Dalam model tiga produk, tetapkan urutan variabel dan arti koefisien. Baris mewakili sumber daya; kolom mewakili produk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dan menyelesaikan sistem tiga variabel dari kebutuhan sumber daya, lalu memeriksa setiap neraca.</p>
<h4>Poin bahasan</h4>
<p>Gunakan urutan x₁,x₂,x₃ yang sama; setiap koefisien menyatakan kebutuhan sumber daya per unit produk. Eliminasi dapat mereduksi sistem; periksa satuan dan apakah jumlah produk harus bulat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika produk i menggunakan aⱼᵢ unit sumber daya j per unit, dan sumber daya j tepat terpakai sebanyak bⱼ, neracanya aⱼ₁x₁+aⱼ₂x₂+aⱼ₃x₃=bⱼ. Tiga sumber daya memberi tiga persamaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk A x=b dengan x=(x₁,x₂,x₃)ᵀ. Reduksi matriks diperbesar [A | b] memakai operasi baris elementer, lakukan substitusi balik, lalu periksa semua persamaan. Uji syarat bilangan bulat secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Neraca 2x+y+z=8, x+3y+2z=11, 3x+2y+z=11. Matriks awal [[2,1,1 | 8],[1,3,2 | 11],[3,2,1 | 11]]. Tukar R₁↔R₂, lalu R₂←R₂−2R₁ dan R₃←R₃−3R₁: [[1,3,2 | 11],[0,−5,−3 | −14],[0,−7,−5 | −22]]. Lakukan R₃←5R₃−7R₂: baris ketiga [0,0,−4 | −12]. Maka z=3; −5y−9=−14 memberi y=1; x+3+6=11 memberi x=2. Pemeriksaan: 4+1+3=8; 2+3+6=11; 6+2+3=11. Jawaban: (x,y,z)=(2,1,3). Latihan: Selesaikan x+2y+z=9, 2x+y+3z=13, 3x+y+2z=13; periksa ketiga neraca.</p>
<h4>Batas Cakupan</h4>
<p>Contoh mengandaikan sumber daya tepat habis. Kapasitas maksimum umumnya dinyatakan sebagai pertidaksamaan; biaya dan optimasi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Model ini memperluas neraca dua variabel dan memakai eliminasi sistem tiga variabel. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>

<details>
<summary><h3>E. Pengukuran redundan dan data bertentangan</h3></summary>
<p><strong>Catatan:</strong> Pengukuran tambahan dapat menguji konsistensi. Data redundan tidak mengubah solusi; data bertentangan dapat menghilangkan solusi bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan persamaan redundan dan bertentangan dengan menguji persamaan baru terhadap solusi sistem lama.</p>
<h4>Poin bahasan</h4>
<p>Persamaan redundan dipenuhi semua solusi lama. Baris 0=0 menandakan redundansi; 0=c, c≠0, menandakan ketidakkonsistenan. Jangan membuang data bertentangan tanpa alasan pemodelan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika S adalah himpunan solusi awal, persamaan tambahan redundan bila semua anggota S memenuhinya. Sistem gabungan tidak konsisten bila tidak ada solusi lama yang memenuhi persamaan tambahan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uraikan solusi awal, substitusikan ke persamaan baru, lalu tentukan apakah himpunan solusi tetap atau menjadi kosong. Dalam eliminasi, periksa baris [0 … 0 | 0] dan [0 … 0 | c], c≠0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: x+y=9 dan 0,2x+0,5y=3,3. Kalikan persamaan kedua dengan 10: 2x+5y=33; kalikan persamaan pertama dengan 2: 2x+2y=18. Selisihnya 3y=15, jadi y=5 dan x=4. Persamaan tambahan 3x+3y=27 dipenuhi karena 3(4)+3(5)=27; persamaan itu tiga kali neraca total, jadi redundan. Jika ruas kanannya 28, sistem tidak konsisten: tiga kali neraca total memberi 27, bukan 28. Pemeriksaan awal: 4+5=9 dan 0,8+2,5=3,3. Latihan: Untuk x+2y=14 dan 3x−y=7, uji apakah 4x+5y=35 redundan; lalu uji apakah persamaan dengan ruas kanan 36 konsisten.</p>
<h4>Batas Cakupan</h4>
<p>Uji ini menentukan konsistensi persamaan tepat, bukan pengukuran mana yang benar. Data bergalat memerlukan metode yang memodelkan galat.</p>
<h4>Keterkaitan</h4>
<p>Redundansi dan konsistensi berkaitan dengan eliminasi Gauss serta rank. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>

<details>
<summary><h3>F. Mengembalikan jawaban ke pertanyaan model</h3></summary>
<p><strong>Catatan:</strong> Jawaban akhir menyebut makna dan satuan besaran, bukan hanya tupel angka. Kaitkan hasil dengan neraca dan batas fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan solusi dalam konteks asal, memvalidasi kendala, dan menyatakan kelayakan hasil.</p>
<h4>Poin bahasan</h4>
<p>Jelaskan arti variabel dan satuannya; periksa semua neraca, nonnegativitas, serta stok; bedakan solusi tunggal, banyak solusi, dan tidak ada solusi. Jangan menyimpulkan hal yang tidak dimuat dalam model.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jawaban model ialah interpretasi solusi aljabar beserta satuan, pemeriksaan kendala, dan status kelayakan. Untuk massa, (x,y)=(5,5) perlu dijelaskan sebagai 5 kg masing-masing dan diuji terhadap target.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis nilai dan satuan setiap variabel, hitung kembali ruas kiri semua persamaan, uji syarat fisik, lalu simpulkan dengan kalimat yang menjawab pertanyaan. Batasi kesimpulan pada asumsi dan data model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Kadar 30% dan 70%, target 11 kg campuran dan 5,5 kg zat. Sistem: x+y=11, 0,3x+0,7y=5,5. Kalikan persamaan kedua dengan 10: 3x+7y=55; kalikan persamaan pertama dengan 3: 3x+3y=33. Selisih memberi 4y=22, jadi y=5,5 kg dan x=5,5 kg. Pemeriksaan: massa total 11 kg; zat 1,65+3,85=5,5 kg. Jawaban: gunakan masing-masing 5,5 kg; kedua target terpenuhi dan massanya nonnegatif. Latihan: Kadar 25% dan 65% membentuk 16 kg campuran dengan 7,2 kg zat. Tentukan massa masing-masing, simpulkan dengan satuan, dan periksa kedua neraca.</p>
<h4>Batas Cakupan</h4>
<p>Interpretasi hanya mendukung kesimpulan yang tercakup oleh variabel, data, dan asumsi. Biaya, mutu lain, ketidakpastian, dan perubahan bahan tidak otomatis tercakup.</p>
<h4>Keterkaitan</h4>
<p>Pelaporan menggabungkan verifikasi solusi dan pemeriksaan kelayakan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Aliran jaringan dan persamaan simpul</h2></summary>

<p><strong>Catatan:</strong> Hukum konservasi pada simpul membentuk sistem linear. Redundansi, variabel bebas, dan solusi homogen menjelaskan kebebasan pembagian serta sirkulasi aliran.</p>

<details>
<summary><h3>A. Arah aliran dan konvensi tanda</h3></summary>
<p><strong>Catatan:</strong> Tetapkan orientasi sebelum menulis neraca. Aliran negatif menunjukkan arah aktual berlawanan, bukan kesalahan aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan orientasi sisi, membedakan aliran masuk dan keluar, menyusun neraca konsisten, serta menafsirkan tanda dan syarat fisik aliran.</p>
<h4>Poin bahasan</h4>
<p>Orientasi sisi adalah acuan, bukan klaim arah aktual. Tandai suplai dan permintaan menurut konvensi yang dinyatakan. Aliran negatif berlawanan dengan orientasi. Nonnegativitas merupakan pembatas tambahan, bukan bagian otomatis dari persamaan linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk sisi berarah i, fᵢ positif searah orientasi. Pada simpul v, bᵥ adalah suplai bersih: bᵥ&gt;0 berarti masuk dari luar jaringan dan bᵥ&lt;0 berarti permintaan. Dengan tanda + untuk sisi masuk dan − untuk sisi keluar, neraca ialah jumlah aliran masuk dikurangi jumlah aliran keluar ditambah bᵥ sama dengan nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: gambar simpul dan orientasi sisi. Langkah 2: tetapkan variabel dan satuan. Langkah 3: catat sisi masuk, sisi keluar, dan bᵥ. Langkah 4: tulis Σᵢ masuk v fᵢ − Σᵢ keluar v fᵢ + bᵥ = 0. Langkah 5: susun Af = −b. Jika aliran wajib searah orientasi, periksa fᵢ≥0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Suplai luar 12 dan aliran masuk 4 satuan diimbangi aliran keluar x dan y. Neraca: 12+4=x+y, sehingga x+y=16. Matriks diperbesar [[1,1] | 16] memberi x=16−y. Verifikasi: aliran masuk dan keluar sama-sama 16. Jika keduanya nonnegatif, 0≤y≤16. Latihan: Suplai luar 9 dan aliran masuk 3 satuan diimbangi aliran keluar p dan q. Tuliskan neraca dan semua solusi dengan satu parameter.</p>
<h4>Batas Cakupan</h4>
<p>Model menganggap keadaan tunak dan tidak mencakup perubahan simpanan, kehilangan, atau reaksi. Jika aliran hanya boleh searah orientasi, periksa fᵢ≥0 secara terpisah.</p>
<h4>Keterkaitan</h4>
<p>Neraca menerapkan konservasi dan menyediakan persamaan simpul untuk model jaringan. Matriksnya menghubungkan aliran dengan sistem linear dan eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2.</p>
</details>

<details>
<summary><h3>B. Dua jalur paralel dan satu parameter</h3></summary>
<p><strong>Catatan:</strong> Konservasi menentukan jumlah aliran pada dua jalur paralel, tetapi belum tentu pembagiannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memparameterkan aliran paralel, membedakan jumlah total dari pembagian, dan menerapkan batas fisik pada parameter.</p>
<h4>Poin bahasan</h4>
<p>Satu persamaan dengan dua variabel dapat menyisakan satu derajat kebebasan. Parameter menyatakan pembagian, bukan ketidakpastian jumlah total. Nonnegativitas membatasi parameter; informasi tambahan diperlukan untuk menentukan satu pembagian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk aliran x dan y dengan total suplai S, neracanya x+y=S. Dengan x=t, semua solusi ialah (x,y)=(t,S−t). Jika S≥0 dan keduanya nonnegatif, 0≤t≤S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: tulis x+y=S. Langkah 2: bentuk matriks diperbesar [[1,1] | S]. Langkah 3: tetapkan x=t dan peroleh y=S−t. Langkah 4: untuk S≥0, terapkan 0≤t≤S. Langkah 5: jumlahkan kembali aliran sebagai pemeriksaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Suplai 18 satuan memberi x+y=18 dan matriks diperbesar [[1,1] | 18]. Tetapkan x=t; maka (x,y)=(t,18−t). Syarat x,y≥0 memberi 0≤t≤18. Untuk t=5 diperoleh (5,13); untuk t=11 diperoleh (11,7). Verifikasi: kedua pasangan berjumlah 18 dan komponennya nonnegatif. Latihan: Suplai 23 satuan dibagi ke aliran u dan v. Nyatakan solusi dengan satu parameter dan tentukan interval agar keduanya nonnegatif.</p>
<h4>Batas Cakupan</h4>
<p>Konservasi saja tidak menentukan pembagian yang terjadi atau terbaik. Kapasitas, hubungan tekanan-aliran, atau fungsi tujuan dapat memberi informasi tambahan; optimasi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Parameterisasi menerapkan variabel bebas dan solusi umum. Himpunan solusi persamaan dapat lebih besar daripada himpunan aliran yang layak secara fisik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

<details>
<summary><h3>C. Neraca simpul yang redundan</h3></summary>
<p><strong>Catatan:</strong> Penjumlahan semua neraca menghapus aliran internal: tiap aliran muncul sekali dengan tanda positif dan sekali dengan tanda negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pembatalan aliran internal, mengenali redundansi melalui eliminasi, dan membedakan redundansi dari ketidakmungkinan.</p>
<h4>Poin bahasan</h4>
<p>Kolom sisi internal pada matriks insidensi memiliki satu +1 dan satu −1. Jumlah baris matriks itu nol, sehingga jumlah suplai bersih harus nol. Baris [0 … 0 | 0] menunjukkan persamaan redundan; polanya bergantung pada jaringan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk matriks insidensi A, setiap sisi internal menghubungkan dua simpul dengan tanda berlawanan. Maka jumlah baris A adalah vektor nol. Dalam Af=b, syarat perlu konsistensi ialah jumlah komponen b sama dengan nol. Persamaan redundan merupakan kombinasi linear persamaan lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: tulis satu neraca per simpul dengan konvensi sama. Langkah 2: jumlahkan neraca agar aliran internal terhapus. Langkah 3: periksa jumlah suplai bersih. Langkah 4: eliminasi matriks diperbesar; [0 … 0 | 0] menyatakan redundansi. Langkah 5: [0 … 0 | c], c≠0, menyatakan konflik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tiga simpul berantai memiliki suplai 8 pada simpul pertama dan permintaan 8 pada simpul ketiga. Untuk aliran x,y, neracanya x=8, y−x=0, −y=−8. Matriks diperbesar [[1,0;−1,1;0,−1] | [8,0,−8]]. Lakukan R₂←R₂+R₁, lalu R₃←R₃+R₂: [[1,0;0,1;0,0] | [8,8,0]]. Jadi x=y=8 dan baris ketiga redundan. Verifikasi: y−x=0 dan −y=−8. Latihan: Rantai tiga simpul memiliki suplai 15 di simpul pertama dan permintaan 15 di simpul ketiga. Tuliskan tiga neraca untuk aliran a,b dan gunakan eliminasi untuk mengidentifikasi persamaan redundan.</p>
<h4>Batas Cakupan</h4>
<p>Pembatalan berlaku bagi sisi internal yang tercatat pada kedua ujung dengan tanda berlawanan. Jumlah persamaan redundan bergantung pada struktur jaringan dan susunan model.</p>
<h4>Keterkaitan</h4>
<p>Analisis ini menghubungkan kombinasi linear baris, rank, dan redundansi serta membantu memilih neraca independen. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.5, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.3, §1.5.</p>
</details>

<details>
<summary><h3>D. Ketidakseimbangan suplai sebagai sertifikat konflik</h3></summary>
<p><strong>Catatan:</strong> Jumlah neraca dapat membuktikan ketidakmungkinan tanpa menghitung setiap aliran. Ketidakseimbangan suplai bersih menjadi sertifikat konflik untuk model keadaan tunak tanpa penyimpanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeteksi ketidakmungkinan dari suplai bersih, menghubungkannya dengan eliminasi Gauss, dan membatasi kesimpulan sesuai asumsi model.</p>
<h4>Poin bahasan</h4>
<p>Suplai bersih positif menambah besaran ke jaringan; permintaan bernilai negatif. Konservasi keadaan tunak menuntut jumlahnya nol. Penjumlahan neraca menghapus aliran internal. Baris [0 … 0 | c], c≠0, membuktikan ketidakkonsistenan. Penyimpanan, kehilangan, atau sumber yang terlewat harus dimodelkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan bᵥ positif untuk suplai dan negatif untuk permintaan, syarat perlu konsistensi tanpa penyimpanan atau kehilangan ialah Σᵥbᵥ=0. Jika jumlahnya bukan nol, neraca gabungan berkontradiksi dan eliminasi dapat menghasilkan [0 … 0 | c], c≠0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: beri tanda konsisten pada suplai dan permintaan. Langkah 2: susun Af=b. Langkah 3: jumlahkan neraca. Langkah 4: jika Σᵥbᵥ≠0, model tidak memiliki solusi. Langkah 5: eliminasi dapat menampilkan kontradiksi sebagai 0=c, c≠0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sumber memasok 11 dan tujuan meminta 13 satuan; x mengalir dari sumber ke tujuan. Neracanya x=11 dan −x=−13, dengan matriks diperbesar [[1;−1] | [11,−13]]. Operasi R₂←R₂+R₁ memberi [[1;0] | [11,−2]], yakni 0=−2. Jadi sistem tidak konsisten. Pemeriksaan global memberi 11−13=−2≠0. Latihan: Model tunak tanpa penyimpanan memiliki suplai 17 dan permintaan 20. Jelaskan konflik dengan menjumlahkan neraca dan nyatakan bentuk baris kontradiksi setelah eliminasi.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku hanya jika semua suplai, permintaan, kehilangan, dan pertukaran dengan lingkungan telah dimasukkan. Perubahan simpanan harus tercantum dalam neraca; ketidakseimbangan dapat menandakan model tidak lengkap.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan ini menggunakan kombinasi persamaan dan baris eselon sebagai sertifikat konflik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3–§2.4, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

<details>
<summary><h3>E. Siklus dan keluarga aliran</h3></summary>
<p><strong>Catatan:</strong> Menambahkan aliran yang sama pada setiap sisi siklus searah mempertahankan neraca simpul. Kebebasan ini merupakan solusi homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan sirkulasi dengan solusi homogen, menyatakan solusi umum sebagai solusi partikular ditambah solusi homogen, dan mengenali batas fisik parameter.</p>
<h4>Poin bahasan</h4>
<p>Tambahan aliran sama pada siklus searah menyeimbangkan aliran masuk dan keluar di tiap simpul. Vektor tambahan berada di ruang nol matriks insidensi. Jika f₀ solusi partikular, semua solusi berbentuk f=f₀+z dengan Az=0. Siklus independen dapat memberi beberapa parameter; nonnegativitas dapat membatasinya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Af=b, solusi homogen z memenuhi Az=0. Pada siklus berarah, z bernilai sama pada sisi siklus dan nol pada sisi lain. Jika Af₀=b, maka f₀+z juga solusi. z menyatakan perubahan aliran yang tidak mengubah neraca simpul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: tetapkan orientasi dan matriks A. Langkah 2: selesaikan Az=0. Langkah 3: eliminasi dan parameterkan solusi homogen. Langkah 4: tulis f=f₀+z jika solusi partikular ada. Langkah 5: verifikasi Az=0 dan, bila perlu, periksa f≥0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tiga sisi membentuk siklus berarah, dengan aliran x₁,x₂,x₃ berurutan. Neracanya x₁−x₃=0, −x₁+x₂=0, −x₂+x₃=0. Matriks diperbesar [[1,0,−1;−1,1,0;0,−1,1] | [0,0,0]]. Lakukan R₂←R₂+R₁ dan R₃←R₃+R₂: [[1,0,−1;0,1,−1;0,0,0] | [0,0,0]]. Maka x₁=x₂=x₃=t. Verifikasi: di setiap simpul, aliran masuk sama dengan aliran keluar; untuk nonnegativitas, t≥0. Latihan: Empat sisi searah membentuk siklus tanpa suplai luar. Tuliskan sistem homogen dan nyatakan keluarga solusi dengan satu parameter.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada siklus kecil dan ruang nol; kapasitas, dinamika, optimasi, dan teori graf lengkap tidak dibahas. Banyak parameter pada jaringan umum ditentukan oleh hubungan linear, bukan sekadar jumlah sisi.</p>
<h4>Keterkaitan</h4>
<p>Sirkulasi merupakan arah homogen; seluruh solusi diperoleh dengan menambahkan elemen ruang nol pada solusi partikular. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.2, §10.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5, §1.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Interpolasi sebagai pencarian koefisien linear</h2></summary>
<p><strong>Catatan:</strong> Interpolasi linear terhadap koefisien yang dicari, meski memuat pangkat input. Input berulang, terlalu sedikit, atau berlebih memengaruhi konsistensi dan keunikan.</p>

<details>
<summary><h3>A. Koefisien polinomial sebagai variabel</h3></summary>
<p><strong>Catatan:</strong> Input adalah data tetap. Setelah disubstitusikan, pangkat input menjadi konstanta sehingga persamaan linear terhadap koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah data fungsi menjadi sistem linear dalam koefisien dan menjelaskan mengapa t² tidak membuat sistem nonlinear terhadap koefisien.</p>
<h4>Poin bahasan</h4>
<p>Untuk p(t)=a+bt+ct², variabelnya a,b,c. Input tetap tᵢ memberi persamaan a+btᵢ+ctᵢ²=yᵢ dan baris koefisien (1,tᵢ,tᵢ²). Banyak data menentukan banyak persamaan, bukan otomatis konsistensi atau solusi tunggal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil a,b,c∈ℝ dan data (tᵢ,yᵢ), dengan p(tᵢ)=yᵢ. Untuk n data, A x=y, x=(a,b,c)ᵀ, dan baris ke-i A adalah (1,tᵢ,tᵢ²).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan model dan koefisien; hitung tᵢ² sebagai konstanta; susun a+btᵢ+ctᵢ²=yᵢ untuk tiap data; bentuk A x=y; eliminasi baris dan periksa hasil pada data asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Cari p(t)=a+bt+ct² jika p(0)=2, p(1)=5, p(3)=23. Persamaan: a=2, a+b+c=5, a+3b+9c=23. Matriks diperbesar [1 0 0 | 2; 1 1 1 | 5; 1 3 9 | 23]. Lakukan R₂←R₂−R₁ dan R₃←R₃−R₁, lalu R₃←R₃−3R₂: [1 0 0 | 2; 0 1 1 | 3; 0 0 6 | 12]. Maka c=2, b=1, a=2 dan p(t)=2+t+2t². Pemeriksaan: p(0)=2, p(1)=5, p(3)=23. Latihan: Susun dan selesaikan sistem untuk p(−1)=4, p(1)=2, p(2)=11.</p>
<h4>Batas Cakupan</h4>
<p>Input t bukan variabel solusi. “Derajat paling tinggi dua” mengizinkan c=0, sehingga polinomial dapat berderajat satu atau nol.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan sistem linear pada koefisien dan menyiapkan eliminasi serta analisis konsistensi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.6.</p>
</details>

<details>
<summary><h3>B. Menentukan polinomial derajat paling tinggi dua</h3></summary>
<p><strong>Catatan:</strong> Substitusi koefisien ke seluruh input asal memastikan polinomial memenuhi data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan sistem koefisien dengan eliminasi, membaca koefisien, dan memverifikasi polinomial terhadap semua data.</p>
<h4>Poin bahasan</h4>
<p>Tetapkan urutan variabel, misalnya (a,b,c), agar kolom tetap bermakna. Eliminasi baris elementer mempertahankan solusi. Tiga input berbeda memberi tiga persamaan, tetapi keunikan ditentukan oleh sistem. Uji p(tᵢ)=yᵢ setelah memperoleh koefisien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk p(t)=a+bt+ct², x=(a,b,c)ᵀ dan A x=y, dengan baris A berupa (1,tᵢ,tᵢ²). Sistem konsisten dengan solusi tunggal jika tepat satu vektor koefisien memenuhi data; variabel bebas berarti lebih dari satu solusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis persamaan berurutan a,b,c; bentuk [A | y]; eliminasi ke bentuk eselon atau RREF; tentukan koefisien dengan substitusi balik atau pembacaan langsung; susun p(t) dan verifikasi tiap data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan p jika p(−1)=4, p(0)=1, p(2)=7. Persamaan: a−b+c=4, a=1, a+2b+4c=7. Urutkan sebagai a=1, a−b+c=4, a+2b+4c=7. Matriks [1 0 0 | 1; 1 −1 1 | 4; 1 2 4 | 7]. Kurangi R₁ dari R₂ dan R₃, lalu lakukan R₃←R₃+2R₂: [1 0 0 | 1; 0 −1 1 | 3; 0 0 6 | 12]. Jadi c=2, b=−1, a=1, sehingga p(t)=1−t+2t². Pemeriksaan: p(−1)=4, p(0)=1, p(2)=7. Latihan: Tentukan p untuk p(−2)=9, p(1)=3, p(3)=11; gunakan urutan (a,b,c) dan verifikasi.</p>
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
<p>Kendala p(t₀)=u dan p(t₀)=v kompatibel jika dan hanya jika u=v. Dalam model kuadrat, pengurangan a+bt₀+ct₀²=u dan a+bt₀+ct₀²=v memberi 0=u−v.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan input, lalu keluarannya. Keluaran sama berarti redundan; keluaran berbeda berarti ketidakkonsistenan. Pada matriks diperbesar, kontradiksi tampak sebagai [0 0 0 | k], k≠0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Data p(2)=5 dan p(2)=5 memberi dua persamaan a+2b+4c=5. Matriks [1 2 4 | 5; 1 2 4 | 5] dengan R₂←R₂−R₁ menjadi [1 2 4 | 5; 0 0 0 | 0]; data kedua redundan. Jika data kedua p(2)=6, pengurangan persamaan menghasilkan 0=1, atau baris [0 0 0 | 1], sehingga sistem tidak konsisten. Latihan: Klasifikasikan pasangan p(−3)=8, p(−3)=8 dan pasangan p(−3)=8, p(−3)=10.</p>
<h4>Batas Cakupan</h4>
<p>Data berulang bukan input independen; fokusnya kompatibilitas keluaran pada input yang sama.</p>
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
<p>Variabel bebas berada pada kolom tanpa pivot setelah eliminasi. Namai parameter bebas s∈ℝ dan nyatakan variabel pivot sebagai fungsi s. Data p(−2)=4 dan p(1)=7 memberi dua kendala untuk tiga koefisien.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk A(a,b,c)ᵀ=y; eliminasi; identifikasi kolom pivot dan bebas; beri parameter pada variabel bebas; nyatakan variabel pivot melaluinya; substitusikan ke p(t) dan periksa setiap data.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Cari semua p(t)=a+bt+ct² dengan p(−2)=4 dan p(1)=7. Persamaan a−2b+4c=4 dan a+b+c=7 memberi matriks [1 −2 4 | 4; 1 1 1 | 7]. R₂←R₂−R₁ menghasilkan [1 −2 4 | 4; 0 3 −3 | 3]. Maka b−c=1, jadi b=1+c; substitusi memberi a=6−2c. Ambil c=s∈ℝ: p(t)=6−2s+(1+s)t+st². Pemeriksaan: p(−2)=4 dan p(1)=7 untuk setiap s. Latihan: Tuliskan semua polinomial derajat paling tinggi dua yang memenuhi p(−1)=2 dan p(2)=8 dengan parameter bebas, lalu verifikasi.</p>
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
<p>Untuk kandidat p(t)=a+bt+ct² dan data tambahan (t₄,y₄), data cocok jika p(t₄)=y₄; jika p(t₄)≠y₄, kandidat tidak memenuhi seluruh data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan data awal dan tentukan apakah kandidat tunggal; hitung p(t₄); bandingkan dengan y₄; simpulkan konsistensi atau ketidakkonsistenan. Ulangi untuk setiap data tambahan tanpa mengubah model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Data p(0)=2, p(1)=0, p(2)=0 memberi a=2, b+c=−2, dan 2b+4c=−2. Kurangi dua kali persamaan b+c=−2 dari persamaan terakhir: 2c=2, jadi c=1 dan b=−3. Kandidatnya p(t)=2−3t+t². Prediksi p(4)=2−12+16=6. Maka p(4)=6 cocok, sedangkan p(4)=7 tidak cocok: substitusi data terakhir menuntut 6=7. Karena tiga data awal menentukan kandidat tunggal, tidak ada polinomial derajat paling tinggi dua yang memenuhi keempat data pada kasus kedua. Latihan: Uji konsistensi data p(−2)=3, p(0)=−1, p(1)=0, p(3)=14 dengan menyelesaikan tiga data pertama lalu menguji data keempat.</p>
<h4>Batas Cakupan</h4>
<p>Model tidak dinaikkan derajatnya atau diganti dengan regresi. Perubahan model adalah masalah baru yang harus dinyatakan eksplisit.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan sistem koefisien dan memperluas pemeriksaan konsistensi ke data yang tidak dipakai membentuk kandidat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Hitungan eksak, pembulatan, dan residu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan perhitungan eksak dari perhitungan dengan data atau hasil hampiran. Fokusnya menjaga makna angka selama eliminasi, menafsirkan residu, dan mengenali sistem tanpa solusi eksak. Pembahasan ini bukan pengganti analisis numerik tentang galat pembulatan, kestabilan, atau pemilihan toleransi.</p>

<details>
<summary><h3>A. Pecahan rasional dan persamaan eksak</h3></summary>

<p><strong>Catatan:</strong> Tetapkan apakah setiap angka merupakan nilai eksak atau hampiran sebelum menghitung. Desimal berhingga dapat menjadi bilangan rasional eksak atau digunakan sebagai hampiran terhadap bilangan lain.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu melakukan eliminasi dengan pecahan rasional, membedakan nilai eksak dari hampiran, dan memeriksa hasil melalui substitusi.</p>

<h4>Poin bahasan</h4>
<p>Bilangan rasional ditulis p/q dengan p,q∈ℤ dan q≠0; pecahan dapat disederhanakan dengan membagi pembilang dan penyebut oleh faktor persekutuan terbesar. Desimal berhingga 0,5 dapat berarti tepat 1/2. Sebaliknya, 0,333 yang dianggap eksak sama dengan 333/1000, bukan 1/3; selisihnya dari 1/3 adalah 1/3000. Pembulatan di tengah eliminasi dapat mengubah koefisien, solusi, atau residu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan rasional eksak dapat ditulis p/q dengan p,q∈ℤ dan q≠0. Notasi 1/3 menyatakan nilai tepat. Notasi 0,333 menyatakan 333/1000 jika dianggap eksak; jika dipakai sebagai hampiran 1/3, makna penggunaannya harus dinyatakan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan status setiap data; pertahankan pecahan selama operasi baris, misalnya Rᵢ←Rᵢ−cRⱼ; sederhanakan pecahan; lalu substitusikan hasil ke persamaan semula. Bulatkan hanya pada tahap akhir jika diminta, dan nyatakan aturan pembulatannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan 2x+y=1 dan x−y=1/3. Matriks augmentasinya [2, 1 | 1; 1, −1 | 1/3]. Tukar baris, lalu lakukan R₂←R₂−2R₁: [1, −1 | 1/3; 0, 3 | 1/3]. Maka y=1/9 dan, dari x−y=1/3, x=4/9. Jawaban: (x,y)=(4/9,1/9). Pemeriksaan: 2(4/9)+1/9=1 dan 4/9−1/9=1/3.<br>Latihan: Selesaikan secara eksak 3u−v=2 dan u+2v=1/2. Pertahankan pecahan selama eliminasi dan verifikasi kedua persamaan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas aritmetika eksak dan perbedaan nilai eksak dengan hampiran, bukan semua bentuk galat pembulatan dalam komputasi. Desimal berhingga tidak otomatis merupakan hampiran; maknanya bergantung pada data dan konteks.</p>

<h4>Keterkaitan</h4>
<p>Operasi baris dan pemeriksaan solusi menjadi dasar untuk menafsirkan residu pada Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5.</p>
</details>

<details>
<summary><h3>B. Residu bukan galat solusi</h3></summary>

<p><strong>Catatan:</strong> Residu dan galat solusi adalah besaran berbeda. Residu berada di ruang persamaan, sedangkan galat berada di ruang variabel; kecilnya salah satu tidak dengan sendirinya menjamin kecilnya yang lain.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung residu kandidat, membedakannya dari galat solusi, dan menjelaskan mengapa keduanya tidak boleh disamakan.</p>

<h4>Poin bahasan</h4>
<p>Untuk Ax=b dan kandidat x̂, residu r=Ax̂−b. Jika solusi eksak x diketahui, galat e=x̂−x. Untuk A berukuran m×n, r∈ℝᵐ dan e∈ℝⁿ. Residu mengukur ketidakcocokan terhadap persamaan; galat mengukur perbedaan dari solusi. Tafsiran besar-kecilnya residu perlu mempertimbangkan skala data.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan A∈ℝᵐˣⁿ, b∈ℝᵐ, dan x̂∈ℝⁿ. Residu r=Ax̂−b∈ℝᵐ. Jika Ax=b, maka r=A(x̂−x)=Ae, dengan e=x̂−x∈ℝⁿ. Residu dan galat bahkan dapat berada di ruang berdimensi berbeda.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung y=Ax̂, lalu r=y−b. Jika solusi eksak tersedia, hitung e=x̂−x secara terpisah. Laporkan komponen atau norma yang digunakan. Jangan menyimpulkan besar galat hanya dari residu tanpa informasi tambahan tentang A dan skalanya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, 1], [1, 1]], b=[5; 3], x=[2; 1], dan x̂=[2; 0,8]. Maka Ax̂=[4,8; 2,8], sehingga r=[−0,2; −0,2]. Galatnya e=[0; −0,2]. Pemeriksaan: Ae=[−0,2; −0,2]=r.<br>Latihan: Untuk A=[[1, 2], [3, −1]], b=[4; 2], x=[8/7; 10/7], dan x̂=[1; 1,5], hitung r=Ax̂−b dan e=x̂−x, lalu periksa r=Ae.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membedakan residu dan galat secara konseptual, bukan mengembangkan analisis bilangan kondisi yang menghubungkan keduanya. Residu kecil harus ditafsirkan menurut skala persamaan dan konteks pengukuran.</p>

<h4>Keterkaitan</h4>
<p>Perhitungan Ax−b berkaitan dengan perkalian matriks-vektor dan pemeriksaan kandidat solusi; pembahasan ini menjadi dasar untuk membedakan solusi eksak dari pendekatan pada Subbab E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.3, §11.1–§11.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.5.</p>
</details>

<details>
<summary><h3>C. Pivot kecil dan kebutuhan pertukaran numerik</h3></summary>

<p><strong>Catatan:</strong> Dalam aritmetika eksak, setiap pivot tak nol dapat digunakan. Pada data hampiran, pembagian oleh pivot sangat kecil dapat memperbesar dampak pembulatan. Pertukaran baris dapat membantu tanpa mengubah solusi sistem.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan pivot kecil dari pivot nol dan menjelaskan alasan pertukaran baris saat menghitung dengan data hampiran.</p>

<h4>Poin bahasan</h4>
<p>Pivot tak nol sah untuk eliminasi eksak; pivot nol memerlukan baris lain jika tersedia. Pivot kecil bukan bukti bahwa matriks singular. Pembagian dengannya dapat menghasilkan pengali besar dan memperkuat dampak pembulatan. Pertukaran baris mempertahankan himpunan solusi. Dalam perhitungan numerik, pemilihan pivot mempertimbangkan ukuran relatif elemen kolom.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pivot adalah elemen utama yang digunakan untuk meniadakan elemen lain dalam kolomnya. Pivot kecil berarti nilai tak nol yang kecil relatif terhadap skala terkait; tanpa konteks tidak ada ambang universal. Pivot nol tidak dapat menjadi pembagi, sedangkan pivot kecil tetap dapat digunakan secara eksak.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pada kolom pivot k, jika aₖₖ=0, tukar baris k dengan baris yang memiliki elemen tak nol pada kolom itu, jika ada. Jika aₖₖ kecil relatif terhadap elemen lain, pertimbangkan pertukaran. Setelah memilih pivot, hitung mᵢ=aᵢₖ/aₖₖ dan lakukan Rᵢ←Rᵢ−mᵢRₖ. Nilai kecil tidak boleh dijadikan dasar kesimpulan singularitas tanpa analisis yang sesuai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan 0,002x+y=1 dan x+2y=4. Tanpa pertukaran, matriks augmentasi [0,002, 1 | 1; 1, 2 | 4]. Pengalinya m=1/0,002=500. Setelah R₂←R₂−500R₁ diperoleh [0,002, 1 | 1; 0, −498 | −496], sehingga y=248/249 dan x=500/249. Dengan pertukaran baris, [1, 2 | 4; 0,002, 1 | 1] → [1, 2 | 4; 0, 0,996 | 0,992]. Maka y=248/249 dan x=500/249. Kedua cara memberi jawaban yang sama; pertukaran menghindari pengali 500 pada langkah pertama.<br>Latihan: Untuk 0,004u+v=1 dan u−v=2, lakukan eliminasi dengan dan tanpa pertukaran baris. Bandingkan pengali serta solusi yang diperoleh.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini memberi alasan dasar untuk pertukaran baris, bukan analisis kestabilan menyeluruh atau algoritme pivot perangkat lunak. Penilaian pivot kecil bergantung pada skala dan ketelitian data.</p>

<h4>Keterkaitan</h4>
<p>Pertukaran baris adalah operasi baris elementer yang mempertahankan solusi. Pertimbangan numerik dalam memilih pivot berbeda dari struktur pivot pada eliminasi eksak. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.2, §11.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §2.3.</p>
</details>

<details>
<summary><h3>D. Data hampir redundan berbeda dari data identik</h3></summary>

<p><strong>Catatan:</strong> Dalam sistem eksak, setiap selisih tak nol tetap merupakan selisih. Menganggap dua data setara memerlukan informasi ketidakpastian atau aturan toleransi yang dinyatakan secara terpisah.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan persamaan yang redundan secara eksak dari persamaan yang hanya hampir merupakan kelipatan persamaan lain, serta memahami bahwa perubahan koefisien dapat mengubah solusi.</p>

<h4>Poin bahasan</h4>
<p>Dua persamaan redundan jika satu persamaan merupakan kelipatan tepat dari yang lain, termasuk ruas kanannya. Koefisien yang hampir sebanding tidak menjadikan persamaan identik. Pengurangan baris menampilkan selisih; dalam analisis eksak, selisih tak nol tidak boleh dibuang hanya karena kecil. Penggabungan data pengukuran memerlukan aturan dan ketidakpastian yang dinyatakan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Baris aᵀx=c dan dᵀx=f saling sebanding secara redundan jika ada skalar λ sehingga d=λa dan f=λc. Kedekatan numerik d dengan λa bukan kesamaan eksak. Rank sistem eksak ditentukan oleh hubungan linear tepat di antara baris.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Susun matriks augmentasi [A|b]. Uji apakah satu baris, termasuk ruas kanannya, merupakan kelipatan tepat baris lain. Untuk baris yang hampir sebanding, kalikan dengan faktor yang sesuai lalu kurangkan. Pertahankan selisih tak nol dalam analisis eksak; untuk data pengukuran, nyatakan ketidakpastian atau toleransi sebelum mengabaikannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan x+z=3 dan 2x+2,002z=6,004. Matriks augmentasi [1, 1 | 3; 2, 2,002 | 6,004]. Operasi R₂←R₂−2R₁ menghasilkan [1, 1 | 3; 0, 0,002 | 0,004]. Maka z=2 dan x=1. Jawaban: (x,z)=(1,2). Baris kedua bukan dua kali baris pertama, karena selisihnya memuat koefisien tak nol 0,002.<br>Latihan: Tentukan apakah 3p−q=5 dan 6p−2,004q=10,006 redundan secara eksak. Kurangkan kelipatan yang sesuai dari persamaan kedua, lalu tentukan solusi sistem.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membedakan kesamaan eksak dari kedekatan numerik, tetapi tidak menetapkan toleransi untuk data pengukuran. Ketidakpastian perlu disertakan sebelum persamaan digabungkan atau selisih dianggap dapat diabaikan.</p>

<h4>Keterkaitan</h4>
<p>Pengujian hubungan tepat di antara baris berkaitan dengan operasi baris, pivot, dan rank. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3, §11.1–§11.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §2.3.</p>
</details>

<details>
<summary><h3>E. Ketidakcocokan data dan batas solusi eksak</h3></summary>

<p><strong>Catatan:</strong> Mengganti tuntutan solusi eksak dengan pencarian pendekatan berarti merumuskan masalah berbeda. Nilai kompromi tidak boleh disebut solusi sistem semula tanpa menyatakan perubahan tujuan.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menguji konsistensi, menyatakan ketika tidak ada solusi eksak, dan membedakan kesimpulan itu dari pencarian pendekatan yang memerlukan tujuan tambahan.</p>

<h4>Poin bahasan</h4>
<p>Sistem konsisten jika ada x yang memenuhi Ax=b. Baris [0 … 0 | c] dengan c≠0 menunjukkan kontradiksi. Data bising dapat menghasilkan persamaan yang tidak memiliki solusi bersama secara eksak. Pencarian pendekatan memerlukan kriteria, misalnya norma residu yang hendak diminimalkan; nilai kompromi bukan solusi eksak. Keadaan tanpa solusi bersama disebut ketidakkonsistenan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sistem Ax=b konsisten jika ada x yang memenuhi semua persamaan. Untuk kandidat x̂, residu r=Ax̂−b. Masalah pendekatan dapat, misalnya, meminimalkan ‖Ax̂−b‖₂; hasilnya tidak harus memenuhi Ax̂=b.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bentuk [A|b] dan lakukan eliminasi. Jika muncul baris [0 … 0 | c] dengan c≠0, simpulkan sistem tidak konsisten. Jika tidak, tentukan solusi atau keluarga solusi berdasarkan variabel pivot dan variabel bebas. Jika diperlukan pendekatan, nyatakan fungsi tujuan dan ukuran residu yang dipilih.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Periksa x+y=2 dan x+y=2,3. Matriks augmentasi [1, 1 | 2; 1, 1 | 2,3]. Setelah R₂←R₂−R₁ diperoleh [1, 1 | 2; 0, 0 | 0,3], yang menyatakan 0=0,3. Jadi tidak ada solusi eksak. x=1 dan y=1 memenuhi persamaan pertama, tetapi tidak memenuhi persamaan kedua.<br>Latihan: Uji konsistensi 2a−b=1, 4a−2b=2, dan 6a−3b=3,5 dengan eliminasi. Tunjukkan baris kontradiksi jika ada, lalu jelaskan mengapa nilai kompromi memerlukan tujuan tambahan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas konsistensi dan perbedaan solusi eksak dengan pendekatan. Penurunan metode kuadrat terkecil, proyeksi, dan pemilihan fungsi tujuan untuk data bising memerlukan pembahasan tersendiri.</p>

<h4>Keterkaitan</h4>
<p>Baris kontradiksi dalam matriks augmentasi berkaitan dengan eliminasi dan ruang kolom; pembedaan solusi eksak dengan pendekatan melanjutkan pembahasan residu pada Subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §4.3, §11.1–§11.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.5.</p>
</details>

</details>
<details>
<summary><h2>Bab 18: Diagnosis eliminasi dan kelengkapan jawaban</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji jejak kerja yang sengaja memuat kesalahan. Temukan sumber kesalahan, perbaiki klaim yang tidak sah, dan bedakan solusi yang benar dari jawaban yang lengkap.</p>

<details>
<summary><h3>A. Operasi baris yang kehilangan konstanta</h3></summary>

<p><strong>Catatan:</strong> Temukan langkah pertama yang tidak ekuivalen. Operasi baris harus diterapkan pada seluruh entri, termasuk ruas kanan.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menemukan operasi pertama yang keliru, menjelaskan mengapa konstanta harus ikut dioperasikan, dan memperbaiki hasil tanpa mengubah sistem secara tidak sah.</p>

<h4>Poin bahasan</h4>
<p>Audit dimulai dari sistem awal. Matriks diperbesar mewakili seluruh persamaan, sehingga operasi pada koefisien juga berlaku pada konstanta. Kesalahan konstanta dapat mengubah himpunan solusi. Koreksi dilakukan pada langkah pertama yang salah, lalu eliminasi diteruskan dan hasil diuji dengan substitusi ke sistem awal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sistem dengan matriks koefisien A, peubah x, dan ruas kanan b ditulis Ax = b. Matriks diperbesarnya ialah [A | b]. Operasi Rᵢ ← Rᵢ + cRⱼ mengganti setiap entri baris i dengan entri lama ditambah c kali entri baris j, termasuk kolom konstanta.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis [A | b], lalu periksa setiap operasi dengan menghitung semua entri baris hasil. Tandai operasi pertama yang salah, hitung ulang dari baris sebelumnya, dan lanjutkan eliminasi dari matriks yang telah dikoreksi. Untuk setiap kolom k, rᵢₖ baru = rᵢₖ lama + c rⱼₖ. Baca solusi dan substitusikan ke sistem awal.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk x + y = 4 dan 2x − y = 2, matriksnya [[1, 1 | 4], [2, −1 | 2]]. <strong>Jejak salah:</strong> klaim R₂ ← R₂ − 2R₁ menghasilkan [0, −3 | 2] karena konstanta dianggap tidak berubah. <strong>Audit:</strong> entri pertama menjadi 2 − 2(1) = 0; entri kedua menjadi −1 − 2(1) = −3; konstanta juga harus dihitung, yaitu 2 − 2(4) = −6. Jadi baris yang benar ialah [0, −3 | −6], bukan [0, −3 | 2]. Dari −3y = −6 diperoleh y = 2, lalu x + 2 = 4 memberi x = 2. Jawaban akhir: (x, y) = (2, 2). Verifikasi: 2 + 2 = 4 dan 2(2) − 2 = 2.<br><strong>Latihan:</strong> Untuk x + 2y = 7 dan 3x − y = 5, seseorang mengklaim R₂ ← R₂ − 3R₁ menghasilkan [0, −7 | 5]. Hitung baris yang benar, tentukan solusi, dan verifikasi dengan substitusi.</p>

<h4>Batas Cakupan</h4>
<p>Fokusnya diagnosis ketika operasi baris tidak diterapkan pada konstanta. Tiga jenis operasi baris elementer tidak dibuktikan ulang.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memakai aturan operasi baris dan verifikasi terhadap sistem awal. Diagnosis membedakan transformasi yang mempertahankan himpunan solusi dari transformasi yang mengubahnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.3.</p>
</details>

<details>
<summary><h3>B. Variabel bebas yang dipaksa nol</h3></summary>

<p><strong>Catatan:</strong> Solusi yang benar belum tentu merupakan seluruh solusi. Pertahankan peubah bebas sebagai parameter, kecuali persamaan memang membatasinya.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan solusi partikular dari seluruh himpunan solusi, membantah klaim kelengkapan dengan solusi tandingan, dan menuliskan keluarga solusi lengkap.</p>

<h4>Poin bahasan</h4>
<p>Solusi partikular xₚ hanyalah satu anggota himpunan solusi. Peubah tanpa pivot merupakan peubah bebas; menetapkannya nol hanya memilih satu anggota keluarga. Satu solusi tandingan membantah klaim keunikan, sedangkan parameterisasi lengkap harus mencakup setiap solusi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk sistem konsisten Ax = b, himpunan solusinya S = {x : Ax = b}. Solusi partikular ialah xₚ ∈ S. Keluarga solusi dapat ditulis x = xₚ + v, dengan v ∈ N(A), dan parameter v mencakup semua nilai yang diizinkan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji jawaban tunggal dengan substitusi; lakukan eliminasi untuk menemukan kolom pivot dan peubah bebas; beri parameter pada peubah bebas, lalu nyatakan peubah pivot dengannya. Uji nilai parameter berbeda dan tuliskan keluarga lengkap. Untuk sistem homogen, x = Σtⱼvⱼ dengan vⱼ basis N(A); untuk sistem tak homogen konsisten, x = xₚ + Σtⱼvⱼ.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Sistem 2x + y = 5 dipenuhi oleh (2, 1), tetapi pasangan itu bukan satu-satunya solusi. Tetapkan y = t ∈ ℝ; maka x = (5 − t)/2. Seluruh solusi ialah (x, y) = ((5 − t)/2, t), t ∈ ℝ. Untuk t = 3 diperoleh (1, 3), solusi berbeda. Secara umum, 2((5 − t)/2) + t = 5. Jawaban akhir: keluarga tersebut mencakup semua t ∈ ℝ.<br><strong>Latihan:</strong> Tentukan seluruh solusi 3u − v = 8 dengan parameter. Jelaskan mengapa (3, 1) bukan satu-satunya solusi.</p>

<h4>Batas Cakupan</h4>
<p>Fokusnya jawaban tidak lengkap dan parameterisasi. Prosedur eliminasi terperinci serta teori basis ruang nol dibahas di bagian lain.</p>

<h4>Keterkaitan</h4>
<p>Keluarga solusi menghubungkan bentuk eselon, ruang nol, dan solusi partikular. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1–§3.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.5–§1.6, §2.8.</p>
</details>

<details>
<summary><h3>C. Baris kontradiksi yang dibuang</h3></summary>

<p><strong>Catatan:</strong> Baris yang tampak mengganggu dapat membuktikan bahwa semua kandidat harus ditolak. Jangan menghapus baris kontradiksi.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali persamaan kontradiktif pada bentuk eselon, menjelaskan akibatnya bagi konsistensi, dan menolak klaim solusi jika baris itu dibuang.</p>

<h4>Poin bahasan</h4>
<p>Baris [0, …, 0 | c] dengan c ≠ 0 menyatakan 0 = c. Peubah bebas tidak dapat mengatasinya, dan menghapus baris mengubah sistem. Baris [0, …, 0 | 0] hanya menyatakan 0 = 0. Konsistensi ditentukan oleh semua baris.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sistem Ax = b konsisten jika ada x yang memenuhi semua persamaan. Baris [0, …, 0 | c], c ≠ 0, ialah baris kontradiksi dan membuat himpunan solusi kosong, S = ∅. Baris [0, …, 0 | 0] bukan kontradiksi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Baca setiap baris hasil eliminasi sebagai persamaan, termasuk baris tanpa koefisien peubah. Jika muncul 0 = c dengan c ≠ 0, simpulkan sistem tak konsisten dan hentikan pencarian solusi. Jangan menghapus baris atau memilih peubah bebas untuk mengatasinya. Baris 0 = 0 tidak menambah syarat.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk x + 2y = 3 dan 2x + 4y = 8, matriksnya [[1, 2 | 3], [2, 4 | 8]]. Operasi R₂ ← R₂ − 2R₁ memberi [0, 0 | 8 − 2(3)] = [0, 0 | 2], yakni 0 = 2. <strong>Jejak salah:</strong> klaim bahwa sistem memiliki tak hingga solusi muncul ketika baris [0, 0 | 2] diabaikan lalu peubah bebas dipilih. <strong>Audit:</strong> baris tersebut tetap bagian dari sistem hasil operasi ekuivalen dan menyatakan kontradiksi; tidak ada pilihan x atau y yang dapat membuat 0 = 2. Pemeriksaan langsung menguatkan hasil: menggandakan persamaan pertama memberi 2x + 4y = 6, bertentangan dengan persamaan kedua 2x + 4y = 8. Jawaban akhir: sistem tak konsisten, S = ∅.<br><strong>Latihan:</strong> Eliminasi 2p − q = 1 dan 4p − 2q = 3. Nyatakan baris akhir dan simpulkan apakah sistem konsisten.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membedakan baris [0, 0 | 1] dari [0, 0 | 0] dan menjelaskan dampaknya pada konsistensi, bukan mengulang klasifikasi semua sistem konsisten.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan kontradiksi mendahului penghitungan peubah bebas dan parameter. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.5.</p>
</details>

<details>
<summary><h3>D. Kasus parameter yang hilang saat pembagian</h3></summary>

<p><strong>Catatan:</strong> Rumus yang benar pada satu cabang belum mengklasifikasi seluruh sistem berparameter. Setiap pembagian dengan ekspresi berparameter menuntut pemeriksaan kasus ketika ekspresi itu nol.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menemukan pembagi yang bergantung pada parameter, memisahkan kasus nol dan tidak nol, serta menganalisis cabang singular sebelum menyimpulkan solusi.</p>

<h4>Poin bahasan</h4>
<p>Pembagian dengan g(a) sah hanya jika g(a) ≠ 0; nilai yang membuatnya nol harus dianalisis tersendiri. Cabang singular dapat redundan, kontradiktif, atau tetap menentukan solusi. Rumus berpenyebut hanya berlaku pada domain yang dinyatakan. Klasifikasi harus mencakup semua nilai parameter yang diizinkan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sistem berparameter memiliki koefisien atau ruas kanan yang bergantung pada parameter a. Jika eliminasi menghasilkan g(a)u = h(a), rumus u = h(a)/g(a) hanya sah saat g(a) ≠ 0. Kasus g(a) = 0 harus diperiksa pada sistem asal atau baris sebelum pembagian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Catat setiap faktor parameter yang menjadi penyebut. Analisis cabang g(a) ≠ 0 dengan pembagian yang sah, lalu cabang g(a) = 0 tanpa membagi dengan nol. Periksa konsistensi dan jumlah solusi pada masing-masing cabang, kemudian nyatakan klasifikasi lengkap. Rumus tidak berlaku pada nilai yang membuat pivot atau determinan yang digunakan menjadi nol.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk x + y = 2 dan x + ay = a, <strong>jejak salah</strong> ialah langsung membagi (a − 1)y = a − 2 dengan a − 1, lalu menyatakan y = (a − 2)/(a − 1) berlaku untuk semua a. <strong>Audit:</strong> dari persamaan kedua dikurangi persamaan pertama memang diperoleh (a − 1)y = a − 2, tetapi pembagian hanya sah jika a ≠ 1. Pada cabang itu, y = (a − 2)/(a − 1), dan x = 2 − y = a/(a − 1); solusi tunggalnya (a/(a − 1), (a − 2)/(a − 1)). Substitusi ke persamaan pertama memberi 2, dan ke persamaan kedua memberi a. Pada cabang yang terlewat, a = 1, sistem asal menjadi x + y = 2 dan x + y = 1. Ini kontradiksi, jadi sistem tak konsisten. Jawaban akhir: solusi tunggal untuk a ≠ 1, tak ada solusi untuk a = 1.<br><strong>Latihan:</strong> Klasifikasikan r + s = 3 dan r + bs = 2 untuk semua b. Tunjukkan nilai b yang membuat pembagian tidak sah dan tentukan konsistensi cabang itu.</p>

<h4>Batas Cakupan</h4>
<p>Setiap nilai parameter dalam domain soal harus tercakup. Nilai di luar domain yang ditentukan tidak perlu dianalisis.</p>

<h4>Keterkaitan</h4>
<p>Pembagian kasus memakai kriteria konsistensi dan mencegah hilangnya cabang singular. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.5.</p>
</details>

<details>
<summary><h3>E. Ruang kolom yang diambil dari matriks salah</h3></summary>

<p><strong>Catatan:</strong> Operasi baris mempertahankan rank dan informasi indeks pivot, tetapi umumnya mengubah ruang kolom sebagai himpunan vektor. Basis ruang kolom harus dibentuk dari kolom matriks asal.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan invariansi rank dari invariansi ruang kolom, menemukan indeks kolom pivot, dan mengambil kolom yang tepat dari matriks asal.</p>

<h4>Poin bahasan</h4>
<p>Operasi baris mempertahankan rank dan indeks kolom pivot, bukan umumnya vektor kolom. Indeks pivot dibaca dari bentuk eselon; basis Col(A) memakai kolom asli pada indeks tersebut. Kolom RREF belum tentu berada dalam Col(A). Uji v ∈ Col(A) dengan memeriksa konsistensi Az = v.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ ℝᵐˣⁿ, Col(A) = {Ax : x ∈ ℝⁿ} ⊆ ℝᵐ. Jika indeks pivot ialah j₁, …, jᵣ, kolom asli Aⱼ₁, …, Aⱼᵣ membentuk basis Col(A). Reduksi menemukan indeksnya, bukan langsung vektor basisnya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Reduksi A, catat indeks kolom pivot, lalu ambil kolom dengan indeks tersebut dari A asal. Nyatakan Col(A) = span{Aⱼ₁, …, Aⱼᵣ}. Untuk menguji vektor v, selesaikan Az = v dan periksa konsistensinya.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Ambil A = [[1, 2, 3], [2, 4, 6], [1, 3, 4]]. Operasi R₂ ← R₂ − 2R₁ dan R₃ ← R₃ − R₁ memberi [[1, 2, 3], [0, 0, 0], [0, 1, 1]]. Tukar baris kedua dan ketiga, lalu R₁ ← R₁ − 2R₂; bentuk eselon tereduksi ialah [[1, 0, 1], [0, 1, 1], [0, 0, 0]]. Pivot berada pada kolom 1 dan 2, sehingga rank(A) = 2. <strong>Jejak salah:</strong> mengambil kolom RREF e₁ = (1, 0, 0) dan e₂ = (0, 1, 0) sebagai basis Col(A). <strong>Audit:</strong> kandidat e₁ bahkan bukan anggota Col(A). Jika α(1, 2, 1) + β(2, 4, 3) = e₁, koordinat pertama dan ketiga memberi α + 2β = 1 dan α + 3β = 0, sehingga β = −1 dan α = 3; tetapi koordinat kedua menjadi 2α + 4β = 2, bukan 0. Jadi e₁ ∉ Col(A), dan pasangan e₁, e₂ tidak dapat menjadi basis Col(A). Ambil kolom asal pada indeks pivot: (1, 2, 1) dan (2, 4, 3). Keduanya bebas linear karena persamaan α(1, 2, 1) + β(2, 4, 3) = 0 memaksa α = β = 0. Jawaban akhir: basis Col(A) = {(1, 2, 1), (2, 4, 3)}.<br><strong>Latihan: Diberikan C = [[1, 2, 0], [3, 6, 1], [−1, −2, 2]] dengan RREF R = [[1, 2, 0], [0, 0, 1], [0, 0, 0]]. Tunjukkan dengan pemeriksaan sistem Cx = r₁ bahwa kolom pertama R, yaitu e₁ = (1, 0, 0)ᵀ, bukan anggota Col(C), lalu tentukan basis Col(C) yang benar dari kolom asli C (kolom 1 dan 3).</p>

<h4>Batas Cakupan</h4>
<p>Fokusnya pembangkit ruang kolom, indeks pivot, dan uji keanggotaan; teori umum basis abstrak tidak diulang.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan rank, kolom pivot, dan empat subruang; ruang kolom asal dapat berbeda dari ruang kolom hasil reduksi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §3.1–§3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.8–§2.9.</p>
</details>

<details>
<summary><h3>F. Audit solusi dan audit kelengkapan secara terpisah</h3></summary>

<p><strong>Catatan:</strong> Pisahkan pemeriksaan kebenaran satu solusi, kelengkapan keluarga solusi, dan kelengkapan cabang parameter. Ketiganya menjawab pertanyaan berbeda.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menguji apakah kandidat memenuhi sistem, apakah keluarga mencakup semua solusi, dan apakah semua nilai parameter yang diizinkan telah dianalisis.</p>

<h4>Poin bahasan</h4>
<p>Substitusi menguji keanggotaan; satu kandidat benar tidak membuktikan kelengkapan. Untuk sistem konsisten dengan n peubah dan rank r, banyaknya peubah bebas n − r. Kelengkapan ditunjukkan dengan mencakup setiap solusi. Nilai parameter yang dikecualikan saat pembagian harus diperiksa tersendiri.</p>

<h4>Definisi &amp; notasi</h4>
<p>Solusi partikular ialah satu vektor yang memenuhi Ax = b; jawaban lengkap mendeskripsikan S = {x : Ax = b}. Jika sistem konsisten dan rank(A) = r, teorema rank–nullity memberi dim N(A) = n − r. Nilai ini menghitung peubah bebas, bukan jumlah solusi sebagai bilangan hingga.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa konsistensi dan baris kontradiksi; substitusikan kandidat ke sistem awal; hitung r dan bandingkan jumlah peubah bebas dengan n − r; uji keluarga untuk semua nilai parameternya; tunjukkan bahwa setiap solusi dapat ditulis dalam parameterisasi itu. Untuk sistem berparameter, verifikasi setiap cabang secara terpisah. Audit anggota bertanya “apakah memenuhi?”, sedangkan audit kelengkapan bertanya “apakah semua solusi tercakup?”.</p>

<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk 3x + y = 9, klaim {(1, 3)} gagal karena 3(1) + 3 = 6 ≠ 9. Tetapkan y = t ∈ ℝ; maka x = (9 − t)/3 dan seluruh solusi ialah ((9 − t)/3, t), t ∈ ℝ. Verifikasi: 3((9 − t)/3) + t = 9. Matriks koefisien [[3, 1]] memiliki satu pivot, jadi n = 2, rank = 1, dan n − r = 1 peubah bebas, sesuai parameter t. Jawaban akhir: keluarga solusi tersebut lengkap, sedangkan kandidat (1, 3) bukan solusi.<br><strong>Latihan:</strong> Untuk 2m + n = 7, uji apakah (m, n) = (2, 3) memenuhi sistem dan apakah jawaban itu lengkap. Tuliskan keluarga solusi dan cocokkan jumlah parameternya dengan n − r.</p>

<h4>Batas Cakupan</h4>
<p>Audit ini memeriksa kebenaran, kelengkapan, dan cakupan kasus pada sistem linear; bukan pengganti pembahasan metode penyelesaian.</p>

<h4>Keterkaitan</h4>
<p>Audit anggota memakai substitusi; keluarga solusi menghubungkan ruang nol dan peubah bebas; audit cabang menerapkan pembagian kasus. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3, §3.1–§3.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.6, §2.8–§2.9.</p>
</details>

</details>
<details>
<summary><h2>Bab 19: Tugas integratif sistem linear</h2></summary>
<p><strong>Catatan:</strong> Bedakan kesimpulan aljabar dari syarat model. Periksa konsistensi dan verifikasi hasil.</p>

<details>
<summary><h3>A. Sistem tinggi dengan solusi unik yang terverifikasi</h3></summary>
<p><strong>Catatan:</strong> Banyak persamaan melebihi variabel tidak otomatis membuat sistem tidak konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan sistem m&gt;n, menguji persamaan tambahan, dan menjelaskan keunikan dengan rank atau eselon.</p>
<h4>Poin bahasan</h4>
<p>Tulis Ax=b dan bedakan m dari rank(A). Rank(A)=n menjamin paling banyak satu solusi; jika konsisten, solusinya unik. Baris kontradiksi berarti tidak ada solusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rank(A) adalah jumlah pivot. Jika rank(A)=n, kolom A bebas linear dan N(A)={0}. Matriks [A | b] tidak konsisten jika memuat [0 ⋯ 0 | c], c≠0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk [A | b], eliminasi, lalu periksa kontradiksi. Jika konsisten, cari solusi dan uji pada semua persamaan asal. Pivot di setiap kolom variabel membuktikan keunikan.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Selesaikan x+y=4, 2x−y=2, 3x=6. Dari [1 1 | 4; 2 −1 | 2; 3 0 | 6], lakukan R₂←R₂−2R₁ dan R₃←R₃−3R₁: [1 1 | 4; 0 −3 | −6; 0 −3 | −6]. Lalu R₃←R₃−R₂: [1 1 | 4; 0 −3 | −6; 0 0 | 0]. Jadi y=2, x=2. Ketiga persamaan terpenuhi dan kedua kolom variabel berpivot; solusi unik (2,2). Jika ruas kanan persamaan ketiga menjadi 7, persamaan pertama dan kedua memberi x=2, bertentangan dengan 3x=7; sistem tidak konsisten.</p>
<p><strong>Latihan:</strong> (1) Klasifikasikan u+v=5, 2u−v=4, 3u+v=9. (2) Ganti persamaan ketiga dengan 3u+v=10 dan uji konsistensi.</p>
<h4>Batas Cakupan</h4>
<p>Jangan simpulkan konflik hanya dari m&gt;n; gunakan eliminasi atau uji langsung. Metode kuadrat terkecil untuk data tak konsisten tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sistem tinggi, persamaan ekstra, dan verifikasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p>
</details>

<details>
<summary><h3>B. Sistem lebar dengan dua arah bebas</h3></summary>
<p><strong>Catatan:</strong> Nyatakan seluruh keluarga solusi, bukan hanya beberapa titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan solusi lengkap sistem dengan variabel lebih banyak daripada persamaan, memakai parameter bebas secara eksplisit.</p>
<h4>Poin bahasan</h4>
<p>Bedakan variabel pivot dan bebas; jumlah variabel bebas n−rank(A). Tulis solusi sebagai solusi khusus ditambah kombinasi arah di N(A), lalu verifikasi arah tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Ax=b konsisten dengan rank(A)=r, dimensi N(A) adalah n−r. Jika ada dua parameter s,t∈ℝ, x=x₀+s v₁+t v₂, dengan Ax₀=b dan Av₁=Av₂=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi [A | b], tetapkan variabel bebas s,t∈ℝ, lalu selesaikan variabel pivot. Verifikasi persamaan dan tunjukkan tiap pilihan s,t menentukan satu solusi.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Untuk x+2z=5 dan y−w=1, matriksnya [1 0 2 0 | 5; 0 1 0 −1 | 1]. Pivot pada x,y; tetapkan z=s dan w=t. Maka x=5−2s, y=1+t, sehingga (x,y,z,w)=(5,1,0,0)+s(−2,0,1,0)+t(0,1,0,1), s,t∈ℝ. Pemeriksaan memberi x+2z=5 dan y−w=1. Parameter bebas menentukan x,y, sehingga semua solusi tercakup.</p>
<p><strong>Latihan:</strong> (1) Nyatakan solusi a−b+2c=3, d+2e=−1 dengan parameter bebas. (2) Tentukan rank matriks koefisien dan jumlah parameter bebas.</p>
<h4>Batas Cakupan</h4>
<p>Nyatakan parameter real dan independen. Beberapa solusi contoh bukan seluruh keluarga; kendala tambahan hanya berlaku jika dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan parametrisasinya dengan rank, nullitas, dan basis ruang null. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3, §3.1–§3.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2, §1.5, §2.8–§2.9.</p>
</details>

<details>
<summary><h3>C. Keluarga dua parameter dengan tiga jenis solusi</h3></summary>
<p><strong>Catatan:</strong> Klasifikasikan seluruh bidang parameter; periksa kasus koefisien pivot nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan semua pasangan parameter dan membuktikan cabang kasus lengkap serta saling lepas.</p>
<h4>Poin bahasan</h4>
<p>Eliminasi memberi syarat parameter. Koefisien tak nol memberi solusi unik; koefisien dan ruas kanan nol memberi variabel bebas; koefisien nol dengan ruas kanan tak nol memberi kontradiksi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Parameter a,b∈ℝ menentukan sistem. Persamaan ay=b−2 punya solusi tunggal bila a≠0; bila a=0, konsistensi bergantung pada b−2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk x+y=2 dan x+(1+a)y=b, kurangkan persamaan pertama dari kedua: ay=b−2. Jika a≠0, y=(b−2)/a dan x=2−y. Jika a=0,b=2, ada satu variabel bebas; jika a=0,b≠2, terjadi kontradiksi. Cabang ini mencakup semua (a,b)∈ℝ².</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Pada sistem itu, (a,b)=(1,3) memberi y=1 dan x=1; persamaan kedua terpenuhi karena 1+2(1)=3. Untuk (0,2), kedua persamaan menjadi x+y=2, sehingga (x,y)=(2−t,t), t∈ℝ. Untuk (0,3), eliminasi memberi 0=1, jadi tidak ada solusi. Umumnya: a≠0 unik; a=0,b=2 tak hingga; a=0,b≠2 tidak ada. Cabang saling lepas dan lengkap.</p>
<p><strong>Latihan:</strong> (1) Klasifikasikan x+2y=5 dan x+(2+c)y=d untuk semua c,d∈ℝ. (2) Tentukan jenis solusi saat (c,d)=(0,5), (0,8), dan (−2,1).</p>
<h4>Batas Cakupan</h4>
<p>Gunakan syarat hasil eliminasi, bukan hanya contoh; klasifikasi harus mencakup seluruh ℝ².</p>
<h4>Keterkaitan</h4>
<p>Klasifikasi mengikuti perubahan rank dan konsistensi saat koefisien pivot berubah. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p>
</details>

<details>
<summary><h3>D. Neraca aliran dengan larangan nilai negatif</h3></summary>
<p><strong>Catatan:</strong> Bedakan solusi aljabar dari solusi layak menurut syarat nonnegativitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyelesaikan neraca, menulis keluarga aljabar, lalu menerapkan kendala nonnegativitas.</p>
<h4>Poin bahasan</h4>
<p>Jelaskan makna variabel, pilih parameter bebas, dan tentukan rentang agar semua aliran tak negatif. Jangan pilih satu solusi tanpa kriteria tambahan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f₁+f₂=12 dan f₂−f₃=5. Solusi aljabar memenuhi persamaan; solusi layak juga memenuhi f₁,f₂,f₃≥0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil f₃=t. Maka f₂=5+t dan f₁=7−t. Nonnegativitas memberi t≥−5, t≤7, t≥0; irisannya 0≤t≤7.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Dari f₂−f₃=5, f₂=5+t; substitusi ke f₁+f₂=12 memberi f₁=7−t. Jadi solusi aljabar (f₁,f₂,f₃)=(7−t,5+t,t), t∈ℝ. Pemeriksaan: (7−t)+(5+t)=12 dan (5+t)−t=5. Syarat f₁,f₂,f₃≥0 menghasilkan 0≤t≤7. Keluarga layak memiliki bentuk sama dengan rentang tersebut.</p>
<p><strong>Latihan:</strong> (1) Untuk g₁+g₂=15 dan g₂−g₃=4, cari keluarga aljabar dan rentang layak. (2) Lakukan hal sama untuk h₁+h₂=9 dan h₂−h₃=−2.</p>
<h4>Batas Cakupan</h4>
<p>Tanpa fungsi objektif, tidak ada satu nilai t terbaik. Nonnegativitas adalah syarat model, bukan sifat otomatis solusi aljabar.</p>
<h4>Keterkaitan</h4>
<p>Memisahkan penyelesaian persamaan dari kendala pertidaksamaan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.2, §1.5.</p>
</details>

<details>
<summary><h3>E. Interpolasi dan satu pengukuran pemeriksa</h3></summary>
<p><strong>Catatan:</strong> Prediksi pada titik baru menguji kecocokan satu polinom dengan data tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membentuk sistem linear dari data interpolasi, menentukan polinom, memprediksi nilai baru, dan menguji konsistensi.</p>
<h4>Poin bahasan</h4>
<p>Untuk derajat paling tinggi dua, gunakan tiga koefisien. Tiap data memberi persamaan linear; selesaikan data awal, lalu bandingkan prediksi dengan pengukuran pemeriksa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil p(t)=a+bt+ct², a,b,c∈ℝ. Data p(tᵢ)=yᵢ memberi a+btᵢ+ctᵢ²=yᵢ. Data pemeriksa konsisten jika prediksi sama dengan pengukuran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk dan selesaikan sistem koefisien dari data awal; hitung p(t₄) dan bandingkan dengan y₄. Jika berbeda, tak ada polinom berderajat paling tinggi dua yang memenuhi semua data eksak.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Cari p(t)=a+bt+ct² dengan p(0)=2, p(1)=4, p(2)=8. Persamaan pertama memberi a=2; berikutnya b+c=2 dan 2b+4c=6, atau b+2c=3. Pengurangan memberi c=1, lalu b=1. Jadi p(t)=2+t+t² dan p(3)=2+3+9=14. Pengukuran p(3)=15 tidak konsisten dengan tiga data awal untuk model ini.</p>
<p><strong>Latihan:</strong> (1) Cari q berderajat paling tinggi dua dengan q(0)=1, q(1)=3, q(2)=9; uji q(3)=19. (2) Untuk r(−1)=4, r(0)=1, r(1)=2, cari prediksi r(2) dan uji pengukuran r(2)=9.</p>
<h4>Batas Cakupan</h4>
<p>Jangan ubah batas derajat atau rata-ratakan data pada soal eksak. Ketidakcocokan tidak menentukan model alternatif atau galat pengukuran.</p>
<h4>Keterkaitan</h4>
<p>Koefisien polinom menjadi variabel sistem linear; data tambahan menguji konsistensi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.1–§1.3.</p>
</details>

<details>
<summary><h3>F. Sertifikat konflik dari kombinasi persamaan</h3></summary>
<p><strong>Catatan:</strong> Kombinasi linear dapat memberi sertifikat ketidakkonsistenan yang dapat diperiksa langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan sistem tidak konsisten melalui kombinasi persamaan yang menghasilkan ruas kiri nol dan ruas kanan tak nol.</p>
<h4>Poin bahasan</h4>
<p>Kalikan persamaan dengan skalar dan jumlahkan hingga diperoleh 0=c, c≠0. Tiap solusi harus memenuhi kombinasi persamaan itu, sehingga kontradiksi meniadakan solusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Ax=b punya solusi x, untuk setiap y berlaku yᵀAx=yᵀb. Jika yᵀA=0 tetapi yᵀb≠0, timbul kontradiksi; y adalah sertifikat ketidakkonsistenan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari pengali λ₁,…,λₘ sehingga λ₁A₁+⋯+λₘAₘ=0, lalu hitung λ₁b₁+⋯+λₘbₘ. Jika hasilnya c≠0, tulis 0=c dan simpulkan himpunan solusi kosong.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Tinjau x+y+z=1, x−y+z=2, dan 2x+2z=4. Jumlah dua persamaan pertama memberi 2x+2z=3, sedangkan persamaan ketiga memberi 2x+2z=4. Pengali (−1,−1,1) menghasilkan ruas kiri 0 dan ruas kanan −1−2+4=1, yaitu 0=1. Sistem tidak memiliki solusi.</p>
<p><strong>Latihan:</strong> (1) Buktikan r+s=2, 2r−s=1, 3r=4 tidak konsisten dengan kombinasi linear. (2) Uji m+n=5, 2m+2n=10, m−n=1; jika konsisten, selesaikan dan jelaskan mengapa dua persamaan pertama bukan sertifikat konflik.</p>
<h4>Batas Cakupan</h4>
<p>Sertifikat membuktikan sistem kosong, bukan bahwa semua persamaan independen. Ketergantungan baris saja bukan ketidakkonsistenan; ruas kanan juga harus bertentangan.</p>
<h4>Keterkaitan</h4>
<p>Baris kontradiksi memberi bukti langsung bahwa solusi mustahil. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.1–§2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §1.2–§1.4.</p>
</details>
</details>
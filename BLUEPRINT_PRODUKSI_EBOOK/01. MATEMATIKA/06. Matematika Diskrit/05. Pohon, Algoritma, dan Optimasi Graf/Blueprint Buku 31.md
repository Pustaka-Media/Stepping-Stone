<h1>Aliran Jaringan dan Optimasi Graf</h1>
<h2>Daftar Bab Buku 31</h2>
<p><strong>Batas Cakupan:</strong> Aliran jaringan sebagai konsep dasar dan algoritma optimasi graf (sumber, sink, kapasitas, syarat aliran sah, potongan s-t, Teorema Max-Flow Min-Cut, metode Ford-Fulkerson dan Edmonds-Karp BFS, serta pemodelan pipa air, lalu lintas, dan distribusi barang). Masalah klasik graf menjadi milik Buku 29, optimasi rute menjadi milik Buku 27, serta formulasi lanjut aliran maksimum dan biaya minimum menjadi milik cabang Matematika Terapan Buku 24.</p>

<details>
<summary><h2>Bab 1: Gagasan aliran jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan model dasar jaringan aliran sebagai graf berarah berbobot kapasitas dengan satu simpul sumber (s) dan satu simpul tujuan (t), lalu melatih pembaca mengenali arah aliran serta memeriksa kelayakan kapasitas awal.</p>
  <details>
  <summary><h3>A. Sumber dan tujuan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan peran simpul sumber (s), simpul tujuan atau sink (t), serta simpul perantara pada sebuah jaringan aliran berarah.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi simpul sumber (s) sebagai titik masuk tunggal aliran bersih dari luar sistem.</li><li>Identifikasi simpul tujuan (t) sebagai titik keluar tunggal aliran bersih ke luar sistem.</li><li>Perbedaan simpul perantara (v selain s dan t) yang hanya meneruskan aliran tanpa menimbun atau mencipta.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jaringan aliran adalah graf berarah G = (V, E) dengan himpunan simpul V, himpunan busur berarah E, sumber s di V, dan sink t di V (s != t). Derajat masuk s bernilai 0 pada model dasar tanpa umpan balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) daftar seluruh simpul V, (2) tandai simpul tanpa busur masuk sebagai kandidat s, (3) tandai simpul tanpa busur keluar sebagai kandidat t, dan (4) kelompokkan simpul sisanya sebagai simpul transisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada jaringan distribusi air dengan busur (s,a), (s,b), (a,c), (b,c), (c,t): sumber s memiliki nol busur masuk, sink t memiliki nol busur keluar, sedangkan a, b, c adalah simpul transisi.<br><strong>Latihan:</strong> Tentukan sumber, sink, dan simpul transisi pada graf (p,q), (p,r), (q,s), (r,s), (q,r). <strong>Kunci:</strong> Sumber p, sink s, simpul transisi q dan r.</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada jaringan satu sumber dan satu sink (single-source single-sink). Jaringan multi-sumber dan multi-sink tidak dibahas pada bab pembuka ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan untuk menetapkan kapasitas sisi pada Bab 1B dan memahami syarat aliran sah pada Bab 2. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menukar posisi s dan t karena hanya membaca urutan abjad nama simpul, bukan arah panah busur.</p>
    </details>
  <details>
  <summary><h3>B. Kapasitas tiap sisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan fungsi kapasitas c(u,v) sebagai batas maksimum aliran yang dapat melewati setiap busur berarah (u,v).</p>
  <h4>Poin bahasan</h4><ul><li>Konsep kapasitas c(u,v) &gt;= 0 sebagai batas atas fisik atau logis pada tiap sisi berarah.</li><li>Konvensi c(u,v) = 0 bila busur (u,v) tidak ada di himpunan E.</li><li>Pembedaan antara kapasitas busur c(u,v) dan aliran aktual f(u,v).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kapasitas didefinisikan sebagai c: V x V -&gt; R_ge_0 dengan c(u,v) &gt; 0 untuk setiap (u,v) di E dan c(u,v) = 0 jika (u,v) tidak ada di E. Notasi umum label busur ditulis sebagai f(u,v)/c(u,v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan kapasitas: (1) periksa satuan kapasitas (misalnya liter/detik atau unit/jam), (2) catat c(u,v) untuk tiap arah secara terpisah karena c(u,v) tidak wajib sama dengan c(v,u), (3) tandai busur berkapasitas terkecil sebagai kandidat leher botol awal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pipa (s,a) memiliki c(s,a)=10 liter/detik dan pipa (a,t) memiliki c(a,t)=6 liter/detik. Jika dialirkan 5 liter/detik, label ditulis 5/10 dan 5/6.<br><strong>Latihan:</strong> Berapa sisa kapasitas pada busur (b,c) berlabel 7/12? <strong>Kunci:</strong> 12 - 7 = 5 unit.</p>
  <h4>Batas Cakupan</h4><p>Hanya kapasitas bernilai bilangan bulat atau rasional non-negatif statis yang dibahas; kapasitas bergantung waktu (dynamic capacity) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan identifikasi s dan t pada Bab 1A dan menjadi dasar pemeriksaan kendala kapasitas pada Bab 2A. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Pembaca kerap menyamakan kapasitas dua arah sehingga menganggap c(u,v) selalu sama dengan c(v,u), padahal jaringan aliran bersifat berarah.</p>
  </details>
  <details>
  <summary><h3>C. Contoh jaringan kecil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model jaringan aliran kecil berjumlah empat simpul lengkap dengan kapasitas dan contoh aliran awal yang valid.</p>
  <h4>Poin bahasan</h4><ul><li>Representasi jaringan empat simpul (s, a, b, t) dalam bentuk daftar busur berkapasitas.</li><li>Pemilihan jalur sederhana s -&gt; a -&gt; t dan s -&gt; b -&gt; t serta penentuan besar aliran awal.</li><li>Perhitungan jumlah aliran yang mencapai simpul tujuan t.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada graf empat simpul G1 = ({s,a,b,t}, E1) dengan lima busur: c(s,a)=8, c(s,b)=5, c(a,b)=3, c(a,t)=6, c(b,t)=7. Setiap busur e di E1 memuat nilai aliran f(e) dengan 0 &lt;= f(e) &lt;= c(e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi: (1) gambar simpul s di kiri dan t di kanan, (2) letakkan a dan b di tengah, (3) hubungkan busur berarah sesuai daftar E1 dan tulis kapasitasnya, (4) masukkan aliran 4 pada jalur s-&gt;a-&gt;t dan 3 pada jalur s-&gt;b-&gt;t.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan f(s,a)=4, f(a,t)=4, f(s,b)=3, f(b,t)=3, f(a,b)=0: tidak ada busur melampaui kapasitas (4&lt;=8, 4&lt;=6, 3&lt;=5, 3&lt;=7, 0&lt;=3), dan total tiba di t adalah 4 + 3 = 7.<br><strong>Latihan:</strong> Tambahkan 2 unit lagi lewat s-&gt;a-&gt;t. Apakah masih sah? <strong>Kunci:</strong> Sah: f(s,a)=6&lt;=8, f(a,t)=6&lt;=6, total aliran menjadi 9.</p>
  <h4>Batas Cakupan</h4><p>Contoh awal menggunakan graf asiklik kecil tanpa busur antiparalel agar intuisi fisik aliran mudah diamati.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1A-1B dalam satu jaringan utuh dan menyiapkan data untuk pengecekan hasil pada Bab 1D. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi saat menggambar busur (a,b) tanpa panah sehingga arah transfer antara simpul a dan b menjadi kabur.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa sisa kapasitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa kapasitas (residual capacity) pada setiap busur maju setelah aliran awal dimasukkan ke jaringan.</p>
  <h4>Poin bahasan</h4><ul><li>Pengertian sisa kapasitas c_f(u,v) = c(u,v) - f(u,v) untuk busur maju.</li><li>Pengenalan busur jenuh (saturated edge) ketika c_f(u,v) = 0.</li><li>Pembaruan tabel busur pasca-penambahan aliran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk busur asli (u,v) di E, kapasitas sisa maju adalah c_f(u,v) = c(u,v) - f(u,v). Busur disebut jenuh bila f(u,v) = c(u,v), sehingga tidak dapat menerima tambahan aliran searah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) susun tiga kolom tabel: Busur, Kapasitas c, Aliran f, dan Sisa c-f; (2) hitung c-f untuk setiap baris; (3) tandai baris bernilai 0 sebagai busur jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf G1 dengan f(s,a)=6, f(a,t)=6, f(s,b)=3, f(b,t)=3, f(a,b)=0: sisa kapasitasnya adalah c_f(s,a)=2, c_f(a,t)=0 (jenuh), c_f(s,b)=2, c_f(b,t)=4, c_f(a,b)=3.<br><strong>Latihan:</strong> Busur mana yang jenuh jika aliran dinaikkan lewat s-&gt;a-&gt;b-&gt;t sebesar 2 unit? <strong>Kunci:</strong> Busur (s,a) menjadi 8/8 (jenuh), (a,b)=2/3, (b,t)=5/7.</p>
  <h4>Batas Cakupan</h4><p>Bab ini baru memperkenalkan kapasitas sisa arah maju; kapasitas sisa arah balik (pembatalan aliran) akan dibahas formal pada Bab 8A.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan contoh Bab 1C ke latihan penambahan aliran bertahap pada Bab 1E. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah lupa mengurangi kapasitas pada busur pertama (s,a) sehingga masih mengira s-&gt;a-&gt;b-&gt;t bisa membawa lebih dari 2 unit tambahan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menambah aliran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai maksimum tambahan aliran (bottleneck) sepanjang satu jalur berarah yang diberikan pada jaringan.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi sisi dengan sisa kapasitas terkecil pada suatu jalur s-t.</li><li>Pembaruan nilai f(u,v) pada seluruh busur di jalur tersebut secara serempak.</li><li>Verifikasi tidak ada sisi yang melampaui kapasitas setelah pembaruan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk jalur P = (v_0, v_1, ..., v_k) dengan v_0=s dan v_k=t, tambahan aliran maksimum searah jalur P adalah delta(P) = min{c_f(v_i, v_{i+1}) : 0 &lt;= i &lt; k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tuliskan seluruh busur pada jalur P beserta sisa kapasitasnya, (2) ambil nilai minimum sebagai delta(P), (3) tambahkan delta(P) ke nilai aliran setiap busur di P.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf G1 setelah f(s,a)=6, f(a,t)=6, f(s,b)=3, f(b,t)=3, f(a,b)=0, jalur P1 = s-&gt;a-&gt;b-&gt;t memiliki sisa kapasitas min(2, 3, 4) = 2. Aliran baru: f(s,a)=8, f(a,b)=2, f(b,t)=5.<br><strong>Latihan:</strong> Pada kondisi tersebut, hitung delta untuk jalur P2 = s-&gt;b-&gt;t. <strong>Kunci:</strong> Sisa c_f(s,b)=2 dan c_f(b,t)=2, jadi delta(P2)=2; total aliran menjadi 13.</p>
  <h4>Batas Cakupan</h4><p>Latihan pada bab ini hanya melibatkan jalur maju berurutan tanpa pengalihan balik aliran.</p>
  <h4>Keterkaitan</h4><p>Melatih intuisi penambahan aliran sebelum memasuki aturan formal kekekalan di Bab 2 dan jalur sisa di Bab 8. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Pembaca sering menambahkan nilai delta yang berbeda-beda pada busur dalam satu jalur, sehingga melanggar keseimbangan aliran di simpul tengah.</p>
  </details>
  <details>
  <summary><h3>F. Merangkum notasi aliran dan kapasitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membakukan penggunaan simbol G, V, E, s, t, c(u,v), f(u,v), dan c_f(u,v) agar konsisten di seluruh bab buku.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan antara fungsi kapasitas statis c(u,v) dan fungsi aliran dinamis f(u,v).</li><li>Cara membaca label busur f(u,v)/c(u,v) tanpa tertukar penyebut dan pembilang.</li><li>Penulisan himpunan simpul V dan daftar busur berarah E secara rapi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Notasi standar: graf berarah G = (V, E), sumber s, sink t, kapasitas c(u,v) &gt;= 0, aliran f(u,v) &gt;= 0, dan kapasitas sisa maju c_f(u,v) = c(u,v) - f(u,v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan notasi: (1) pastikan setiap busur ditulis sebagai pasangan terurut (u,v), (2) tulis aliran di sebelah kiri garis miring dan kapasitas di sebelah kanan (f/c), (3) sertakan satuan pada judul tabel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Label 3/8 pada busur (a,b) berarti kapasitas pipa 8 unit, aliran saat ini 3 unit, dan sisa kapasitas maju 5 unit.<br><strong>Latihan:</strong> Artikan label 9/9 pada busur (c,t). <strong>Kunci:</strong> Kapasitas 9 unit, aliran saat ini 9 unit, sisa kapasitas 0 (jenuh).</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum notasi dasar Bab 1; notasi busur balik residual diperkenalkan pada Bab 8A.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dengan keseragaman lambang yang langsung digunakan pada syarat aliran sah Bab 2. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menulis kapasitas di sebelah kiri garis miring (8/3) sehingga nilai aliran tampak melampaui kapasitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Syarat aliran sah</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan dua syarat matematis utama sebuah fungsi aliran sah (feasible flow): kendala kapasitas non-negatif dan kekekalan aliran di seluruh simpul perantara, lalu mengujinya pada jaringan berarah.</p>
  <details>
  <summary><h3>A. Tak melebihi kapasitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sebuah fungsi aliran memenuhi kendala kapasitas dan syarat non-negatif pada setiap busur berarah.</p>
  <h4>Poin bahasan</h4><ul><li>Batas bawah non-negatif: f(u,v) &gt;= 0 untuk semua (u,v) di E.</li><li>Batas atas kapasitas: f(u,v) &lt;= c(u,v) untuk semua (u,v) di E.</li><li>Deteksi langsung pelanggaran kelebihan beban (overflow) pada busur.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kendala kapasitas menyatakan bahwa untuk setiap (u,v) di V x V berlaku 0 &lt;= f(u,v) &lt;= c(u,v). Jika satu saja busur melanggar pertidaksamaan ini, fungsi f bukan aliran sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) uji apakah ada angka negatif pada nilai aliran f, (2) bandingkan f(u,v) dengan c(u,v) pada setiap busur, (3) tandai setiap busur dengan f(u,v) &gt; c(u,v) atau f(u,v) &lt; 0 sebagai pelanggaran.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Diberikan busur (s,x): c=7, f=5; (x,t): c=4, f=5. Busur (x,t) melanggar kapasitas karena 5 &gt; 4.<br><strong>Latihan:</strong> Periksa f(a,b)=0 pada c(a,b)=6 dan f(b,c)=9 pada c(b,c)=9. <strong>Kunci:</strong> Keduanya sah karena 0 &lt;= 0 &lt;= 6 dan 0 &lt;= 9 &lt;= 9.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas bawah aliran positif (lower bound l(u,v) &gt; 0) yang termasuk perluasan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep kapasitas pada Bab 1B dan berpasangan langsung dengan hukum kekekalan pada Bab 2B. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim adalah menganggap aliran bernilai 0 atau sama persis dengan c(u,v) tidak diperbolehkan, padahal tanda pertidaksamaannya inklusif (&lt;=).</p>
  </details>
  <details>
  <summary><h3>B. Kekekalan di simpul tengah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip kekekalan aliran (flow conservation) bahwa total aliran masuk sama dengan total aliran keluar di setiap simpul perantara.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus keseimbangan aliran masuk dan keluar pada setiap simpul v di V selain {s, t}.</li><li>Interpretasi fisik sebagai tidak adanya kebocoran atau penimbunan di simpul tengah.</li><li>Identifikasi selisih aliran (excess/deficit) bila keseimbangan gagal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap u di V \ {s, t}, berlaku sum_{v in V} f(v,u) = sum_{v in V} f(u,v). Selisih ex(u) = sum f(v,u) - sum f(u,v) harus bernilai tepat 0 pada aliran sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) pilih satu simpul u selain s dan t, (2) jumlahkan semua aliran pada busur yang mengarah masuk ke u, (3) jumlahkan semua aliran pada busur yang mengarah keluar dari u, (4) pastikan kedua jumlah sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Simpul a menerima f(s,a)=6 dan f(b,a)=2 (total masuk 8), serta mengeluarkan f(a,c)=5 dan f(a,t)=3 (total keluar 8). Kekekalan terpenuhi.<br><strong>Latihan:</strong> Simpul b menerima 4 dari s dan 3 dari a, lalu mengirim 5 ke t. Berapa aliran yang harus keluar ke c agar kekekalan sah? <strong>Kunci:</strong> (4+3) - 5 = 2 unit ke c.</p>
  <h4>Batas Cakupan</h4><p>Model tidak memasukkan simpul penyimpanan antar-periode (inventory node) atau kehilangan aliran akibat kebocoran pipa.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan wajib Bab 2A dan prasyarat pembuktian nilai aliran pada Bab 3A. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Pembaca sering keliru mencoba menerapkan rumus kekekalan aliran masuk = keluar pada simpul s dan t, padahal s adalah penghasil dan t adalah penerima.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus jaringan berlian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji keabsahan aliran pada jaringan berbentuk berlian empat simpul lengkap dengan busur silang antar simpul tengah.</p>
  <h4>Poin bahasan</h4><ul><li>Pemeriksaan menyeluruh dua syarat aliran sah sekaligus pada seluruh busur dan simpul tengah.</li><li>Perhitungan tabel masuk-keluar untuk simpul x dan simpul y.</li><li>Penentuan apakah konfigurasi f yang diberikan sah atau tidak sah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Graf berlian G2: busur (s,x) c=10, (s,y) c=8, (x,y) c=4, (x,t) c=6, (y,t) c=11. Konfigurasi uji: f(s,x)=9, f(s,y)=6, f(x,y)=3, f(x,t)=6, f(y,t)=9.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) cek f &lt;= c di kelima busur, (2) cek kekekalan di x: masuk f(s,x) vs keluar f(x,y)+f(x,t), (3) cek kekekalan di y: masuk f(s,y)+f(x,y) vs keluar f(y,t).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kapasitas: 9&lt;=10, 6&lt;=8, 3&lt;=4, 6&lt;=6, 9&lt;=11 (semua sah). Simpul x: masuk 9, keluar 3+6=9 (sah). Simpul y: masuk 6+3=9, keluar 9 (sah). Maka f adalah aliran sah bernilai 15.<br><strong>Latihan:</strong> Ubah f(s,x)=10 dan f(x,y)=4 tanpa mengubah busur lain. Apa yang terjadi di simpul y? <strong>Kunci:</strong> Masuk y menjadi 6+4=10 sedangkan keluar y tetap 9 (tidak sah).</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya menggunakan bilangan bulat kecil agar fokus pada pengecekan syarat, belum mencari nilai aliran maksimum.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2A dan 2B serta menjadi pola evaluasi untuk Bab 13. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah hanya mengecek kendala kapasitas tiap busur tanpa memverifikasi ulang neraca masuk-keluar di simpul perantara y.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil dengan tabel simpul</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel audit aliran per simpul guna mempercepat deteksi ketidakseimbangan pada jaringan dengan banyak busur.</p>
  <h4>Poin bahasan</h4><ul><li>Format tabel kolom: Simpul, Total Masuk, Total Keluar, Selisih (Masuk-Keluar), Status.</li><li>Pengecekan konsistensi global bahwa jumlah seluruh aliran masuk sama dengan jumlah keluar.</li><li>Interpretasi tanda selisih pada s (negatif), t (positif), dan simpul tengah (nol).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap aliran sah, berlaku sum_{v} ex(v) = 0, dengan ex(s) = -|f|, ex(t) = +|f|, dan ex(u) = 0 untuk setiap u selain s dan t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit tabel: (1) tulis satu baris per simpul, (2) isi Total Masuk dan Total Keluar dari label busur, (3) hitung Selisih = Masuk - Keluar, (4) pastikan hanya s dan t yang berselisih tak nol dan nilainya berlawanan tanda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf berlian G2 (Bab 2C): s (0, 15, -15), x (9, 9, 0), y (9, 9, 0), t (15, 0, +15). Jumlah kolom Selisih = -15 + 0 + 0 + 15 = 0 (sah).<br><strong>Latihan:</strong> Jika pada tabel muncul s (-12), a (0), b (+2), t (+10), apakah aliran sah? <strong>Kunci:</strong> Tidak sah karena simpul b menimbun +2 unit.</p>
  <h4>Batas Cakupan</h4><p>Tabel audit difokuskan pada pengecekan aliran statis tunggal, bukan pencatatan iterasi (dibahas di Bab 11).</p>
  <h4>Keterkaitan</h4><p>Mempermudah verifikasi Bab 2C dan menyiapkan perhitungan nilai aliran pada Bab 3. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Pembaca kadang lupa menjumlahkan baris s dan t secara terpisah sehingga salah mengartikan tanda negatif pada sumber s sebagai pelanggaran.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kapasitas dua arah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani pemeriksaan kapasitas pada jaringan yang memiliki pasangan busur berlawanan arah (u,v) dan (v,u).</p>
  <h4>Poin bahasan</h4><ul><li>Pembedaan dua busur berlawanan arah yang masing-masing memiliki kapasitas tersendiri.</li><li>Aturan menghindari aliran berlawanan arah yang saling meniadakan (cancellation).</li><li>Konsep aliran bersih (net flow) vs aliran positif terpisah pada dua busur antiparalel.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada model aliran non-negatif CLRS tanpa antiparalel, jika kedua busur (u,v) dan (v,u) ada, masing-masing memenuhi 0 &lt;= f(u,v) &lt;= c(u,v) dan 0 &lt;= f(v,u) &lt;= c(v,u). Aliran efektif dari u ke v adalah f(u,v) - f(v,u).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah reduksi aliran berlawanan: (1) bandingkan f(u,v) dan f(v,u), (2) ambil m = min(f(u,v), f(v,u)), (3) kurangi kedua aliran sebesar m agar salah satu bernilai 0 tanpa mengubah nilai aliran total atau kekekalan simpul.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika f(a,b)=5 (c=8) dan f(b,a)=2 (c=6), maka m = 2. Setelah pembatalan, f'(a,b)=3 dan f'(b,a)=0; kapasitas tetap sah dan aliran bersih dari a ke b tetap 3.<br><strong>Latihan:</strong> Sederhanakan f(x,y)=4 dan f(y,x)=4 menjadi aliran tanpa perputaran sia-sia. <strong>Kunci:</strong> f'(x,y)=0 dan f'(y,x)=0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi simpul bantu untuk membuang busur antiparalel dalam implementasi kode komputer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat aliran sah sebelum masuk ke definisi nilai aliran global di Bab 3. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menjumlahkan c(a,b) + c(b,a) seolah-olah kapasitas satu arah bertambah saat terdapat jalan balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Nilai aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan nilai aliran global |f| sebagai aliran bersih yang keluar dari sumber s dan membuktikan kesetaraannya dengan aliran bersih yang masuk ke sink t.</p>
  <details>
  <summary><h3>A. Jumlah yang keluar dari sumber</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai aliran |f| menggunakan definisi aliran bersih yang meninggalkan simpul sumber s.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus nilai aliran |f| = sum_{v in V} f(s,v) - sum_{v in V} f(v,s).</li><li>Penyederhanaan rumus saat tidak ada busur masuk ke sumber s.</li><li>Perbedaan antara nilai aliran |f| dan total seluruh angka aliran di dalam graf.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai sebuah aliran f didefinisikan sebagai |f| = sum_{v in V} f(s,v) - sum_{v in V} f(v,s). Bila tidak terdapat busur yang masuk ke s, maka |f| = sum_{v in V} f(s,v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) identifikasi semua busur yang bertitik awal di s, (2) jumlahkan alirannya, (3) identifikasi busur yang bertitik akhir di s (jika ada) dan kurangkan nilainya dari jumlah langkah 2.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada jaringan dengan f(s,a)=7, f(s,b)=4, dan tidak ada busur masuk ke s, nilai aliran |f| = 7 + 4 = 11.<br><strong>Latihan:</strong> Jika terdapat busur balik f(c,s)=2 selain f(s,a)=9 dan f(s,b)=5, berapa nilai |f|? <strong>Kunci:</strong> |f| = (9 + 5) - 2 = 12.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung nilai aliran pada jaringan dengan satu simpul sumber s.</p>
  <h4>Keterkaitan</h4><p>Membangun dari syarat aliran sah Bab 2 dan digunakan untuk membandingkan besar aliran menuju maksimum di Bab 4. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan fatal yang sering muncul adalah menjumlahkan seluruh angka f(e) di semua busur jaringan sebagai |f|, padahal aliran yang melewati simpul tengah akan terhitung berulang kali.</p>
  </details>
  <details>
  <summary><h3>B. Kesetaraan dengan aliran masuk ke sink</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan memverifikasi bahwa aliran bersih yang keluar dari sumber s selalu sama dengan aliran bersih yang masuk ke sink t.</p>
  <h4>Poin bahasan</h4><ul><li>Penjumlahan persamaan kekekalan aliran atas seluruh simpul V.</li><li>Pembatalan setiap suku f(u,v) karena muncul sekali sebagai keluar dan sekali sebagai masuk.</li><li>Pemanfaatan kesetaraan ini sebagai uji silang cepat perhitungan manual.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena sum_{u in V} (sum_{v} f(u,v) - sum_{v} f(v,u)) = 0 dan seluruh suku u selain s, t bernilai 0, diperoleh sum_{v} f(s,v) - sum_{v} f(v,s) = sum_{v} f(v,t) - sum_{v} f(t,v) = |f|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji silang: (1) hitung aliran bersih keluar dari s, (2) hitung aliran bersih masuk ke t secara terpisah, (3) bandingkan kedua angka; bila berbeda, pasti ada simpul tengah yang melanggar kekekalan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf dengan f(s,a)=5, f(s,b)=6, f(a,t)=3, f(a,b)=2, f(b,t)=8: keluar s = 5+6=11, masuk t = 3+8=11 (cocok).<br><strong>Latihan:</strong> Suatu jaringan menunjukkan keluar s = 14 dan masuk t = 13. Apa kesimpulan Anda? <strong>Kunci:</strong> Aliran tidak sah; ada kekurangan keluar (atau penimbunan) sebesar 1 unit di salah satu simpul perantara.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bukti aljabar untuk jaringan multi-komoditas yang memiliki pasangan sumber-tujuan majemuk.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2B dan 3A serta menjadi fondasi pembuktian batas atas potongan di Bab 5. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Pembaca terkadang mengira aliran masuk ke t bisa lebih kecil dari aliran keluar s secara sah bila jaraknya panjang.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus dengan busur balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai aliran |f| pada jaringan yang mengandung busur balik menuju simpul sumber atau keluar dari sink.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa busur balik (v,s) mengurangi aliran bersih yang meninggalkan sumber.</li><li>Menjaga tanda positif dan negatif secara konsisten pada perhitungan s dan t.</li><li>Pemangkasan aliran sirkular murni yang tidak menyumbang pada |f|.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika ada aliran sirkular f(s,a)=3, f(a,s)=3, kontribusi bersihnya terhadap |f| adalah 3 - 3 = 0, meskipun kedua busur membawa aliran positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) pisahkan busur keluar dari s dan busur masuk ke s dalam dua daftar terpisah, (2) kurangkan total masuk dari total keluar, (3) cocokkan dengan selisih masuk dikurangi keluar pada simpul t.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> f(s,a)=8, f(s,b)=5, f(b,s)=1, f(a,t)=8, f(b,t)=4. Nilai aliran dari sisi s: (8+5) - 1 = 12. Dari sisi t: 8 + 4 = 12.<br><strong>Latihan:</strong> Hitung |f| jika f(s,x)=10, f(x,t)=12, f(t,x)=2 (dan tidak ada busur lain). <strong>Kunci:</strong> Dari s: 10; dari t: 12 - 2 = 10.</p>
  <h4>Batas Cakupan</h4><p>Kasus dibatasi pada graf sederhana dengan satu pasang sumber-tujuan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman definisi Bab 3A agar tidak terpaku pada asumsi busur satu arah semata. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan khas adalah menambahkan f(b,s)=1 ke total aliran keluar s sehingga mendapatkan 14 alih-alih 12.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan nilai aliran bersih</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menarik kesimpulan kuantitatif dari perbandingan dua konfigurasi aliran berbeda pada graf berkapasitas sama.</p>
  <h4>Poin bahasan</h4><ul><li>Menyusun kesimpulan komparatif antara aliran f1 dan f2 berdasarkan |f1| dan |f2|.</li><li>Menilai apakah suatu aliran sah masih memiliki ruang peningkatan sebelum disebut optimum.</li><li>Menuliskan satuan fisik nilai aliran secara tepat sesuai konteks masalah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aliran f2 dikatakan lebih baik daripada f1 bila keduanya sah dan |f2| &gt; |f1|. Selisih peningkatan dinyatakan sebagai delta = |f2| - |f1|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyimpulan: (1) pastikan f1 dan f2 sama-sama sah, (2) bandingkan nilai |f1| dan |f2|, (3) hitung persentase peningkatan relatif bila diminta, (4) sertakan satuan (unit/jam, liter/detik, kendaraan/menit).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada jaringan distribusi air yang sama, f1 sah bernilai 12 liter/detik dan f2 sah bernilai 15 liter/detik. Jadi f2 lebih efisien sebesar 3 liter/detik (naik 25%).<br><strong>Latihan:</strong> Mengapa f3 bernilai 18 liter/detik tidak otomatis mengalahkan f2 bila satu pipa pada f3 melampaui kapasitas? <strong>Kunci:</strong> Karena f3 tidak memenuhi syarat aliran sah sehingga tidak dapat dipilih sebagai solusi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan hanya menggunakan kriteria besar nilai aliran |f|, belum memasukkan biaya pengaliran per unit.</p>
  <h4>Keterkaitan</h4><p>Menjembatani perhitungan Bab 3A-3C menuju pencarian nilai maksimum di Bab 4. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah memilih aliran bernilai numerik terbesar tanpa memeriksa kembali apakah aliran tersebut sah.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat nilai aliran secara rapi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan hasil perhitungan nilai aliran dalam format ringkas yang siap diaudit dan dibandingkan antar-iterasi.</p>
  <h4>Poin bahasan</h4><ul><li>Penyusunan ringkasan nilai aliran: himpunan busur sumber, busur sink, total keluar s, total masuk t, dan status sah.</li><li>Pembedaan notasi |f| (nilai total) dan f(u,v) (aliran pada satu busur).</li><li>Konsistensi pencatatan satuan dan pembulatan jika data berbentuk desimal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format pencatatan standar: |f| = sum f(s,.) - sum f(.,s) = sum f(.,t) - sum f(t,.) [satuan], dengan status SAH/TIDAK SAH.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencatatan: (1) tulis tanggal atau nomor iterasi, (2) cantumkan pasangan busur sumber dan nilainya, (3) tulis persamaan jumlah di s dan t, (4) beri tanda bintang atau catatan jika terdapat busur jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Catatan iterasi 2: keluar s = f(s,a)+f(s,b) = 8+4 = 12; masuk t = f(a,t)+f(b,t) = 6+6 = 12; |f| = 12 unit/jam (SAH; busur jenuh: (s,a)).<br><strong>Latihan:</strong> Perbaiki catatan salah: “f = 8, 4, 6, 6 jadi |f| = 24”. <strong>Kunci:</strong> Salah; nilai |f| adalah aliran bersih keluar s (atau masuk t) yaitu 12, bukan jumlah seluruh busur.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengatur format pencatatan manual sederhana, bukan tabel iterasi algoritma lengkap (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar dokumentasi untuk seluruh bab perhitungan aliran berikutnya (Bab 4 sampai Bab 18). <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menulis simbol f tanpa tanda nilai mutlak |f| saat menyatakan total aliran sering menimbulkan kebingungan antara fungsi aliran dan skalar nilainya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Aliran maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan masalah aliran maksimum (maximum flow problem), yaitu mencari aliran sah f* yang memaksimumkan nilai |f| pada sebuah jaringan berkapasitas.</p>
  <details>
  <summary><h3>A. Nilai terbesar yang mungkin</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan tujuan masalah aliran maksimum dan menghitung batas atas naif dari total kapasitas keluar sumber serta masuk sink.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi aliran maksimum f* sehingga |f*| &gt;= |f| untuk seluruh aliran sah f pada G.</li><li>Batas atas naif pertama: jumlah kapasitas seluruh busur keluar dari s.</li><li>Batas atas naif kedua: jumlah kapasitas seluruh busur masuk ke t.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas atas sederhana untuk setiap aliran sah f adalah |f| &lt;= min(sum_{v} c(s,v), sum_{v} c(v,t)). Nilai ini belum tentu dapat dicapai bila ada leher botol di tengah jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan batas awal: (1) jumlahkan c(s,v) untuk semua busur keluar dari s, (2) jumlahkan c(v,t) untuk semua busur masuk ke t, (3) ambil nilai yang lebih kecil sebagai batas atas pertama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika kapasitas keluar s adalah 10+8 = 18 dan kapasitas masuk t adalah 6+9 = 15, maka aliran maksimum pasti tidak lebih dari 15.<br><strong>Latihan:</strong> Jika s-&gt;a (c=10), a-&gt;b (c=3), b-&gt;t (c=12), berapa batas atas naif dan berapa aliran maksimum sebenarnya? <strong>Kunci:</strong> Batas naif min(10,12)=10, namun aliran maksimum sebenarnya 3 karena leher botol (a,b).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas eksistensi solusi pada graf tak hingga atau kapasitas irasional (difokuskan pada graf berhingga berkapasitas bulat/rasional).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep nilai aliran Bab 3 dan menjadi pengantar kebutuhan potongan jaringan di Bab 5. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah langsung menyimpulkan nilai min(kapasitas keluar s, kapasitas masuk t) selalu sama dengan aliran maksimum tanpa memeriksa busur tengah.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kecil dua jalur paralel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aliran maksimum pada jaringan paralel sederhana serta membandingkan sifat dua konfigurasi maksimum yang berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Penyelesaian graf dengan dua jalur tak saling bersilangan dan satu busur penghubung.</li><li>Fakta bahwa aliran maksimum bersifat unik nilainya, namun konfigurasi f*(u,v) bisa lebih dari satu.</li><li>Pemeriksaan ruang sisa pasca-optimasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai optimum |f*| selalu tunggal untuk suatu jaringan G, tetapi dapat terdapat beberapa fungsi aliran sah f1*, f2* berbeda yang sama-sama menghasilkan |f1*| = |f2*| = |f*|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) alirkan kapasitas penuh sepanjang jalur terpisah, (2) periksa apakah busur silang dapat membuka kapasitas tambahan, (3) verifikasi kedua syarat aliran sah dan batas atasnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf: s-&gt;a (5), s-&gt;b (5), a-&gt;t (5), b-&gt;t (5), a-&gt;b (2). Maksimum |f*|=10 dengan f(s,a)=5, f(a,t)=5, f(s,b)=5, f(b,t)=5, f(a,b)=0. Jika f(s,a)=5, f(a,t)=3, f(a,b)=2, f(s,b)=3, f(b,t)=5, nilainya tetap |f*|=8 (tidak maksimum).<br><strong>Latihan:</strong> Ubah c(s,a)=6, c(a,t)=4, c(s,b)=4, c(b,t)=6, c(a,b)=3. Hitung |f*|! <strong>Kunci:</strong> |f*| = 10: alirkan 4 lewat s-&gt;a-&gt;t, 4 lewat s-&gt;b-&gt;t, dan 2 lewat s-&gt;a-&gt;b-&gt;t.</p>
  <h4>Batas Cakupan</h4><p>Belum memperkenalkan teorema formal Max-Flow Min-Cut (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Membangun intuisi keoptimalan sebelum masuk ke metode potongan jaringan di Bab 5. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Pembaca kerap mengira setiap jaringan hanya memiliki satu susunan angka f(u,v) yang menghasilkan aliran maksimum.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa kejenuhan semua jalur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa sekadar tidak ada jalur maju yang tersisa belum tentu menjamin aliran sudah mencapai maksimum.</p>
  <h4>Poin bahasan</h4><ul><li>Pengertian aliran maksimal (maximal/blocking flow) versus aliran maksimum (maximum flow).</li><li>Contoh konkret di mana pemilihan jalur pertama yang buruk membuat jalur maju habis tetapi nilai aliran belum optimum.</li><li>Kebutuhan mekanisme pembatalan aliran (disiapkan untuk Bab 8).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Suatu aliran sah disebut maksimal (blocking) jika tidak ada jalur s-&gt;t pada busur maju yang memiliki sisa kapasitas positif. Kondisi ini diperlukan, tetapi belum cukup, untuk menjadi aliran maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) uji pemilihan jalur s-&gt;a-&gt;b-&gt;t yang memakai busur tengah lebih dulu, (2) tunjukkan seluruh jalur maju terblokir, (3) bandingkan nilainya dengan aliran yang tidak memakai busur tengah secara berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf G3: c(s,a)=10, c(s,b)=10, c(a,b)=10, c(a,t)=10, c(b,t)=10. Jika jalur s-&gt;a-&gt;b-&gt;t dialiri 10 sekaligus, (s,a), (a,b), (b,t) jenuh; tidak ada jalur maju tersisa sehingga |f|=10. Padahal aliran maksimumnya 20 (lewat s-&gt;a-&gt;t = 10 dan s-&gt;b-&gt;t = 10).<br><strong>Latihan:</strong> Busur mana yang perlu dikurangi alirannya untuk mengubah |f|=10 menjadi 20? <strong>Kunci:</strong> Kurangi f(a,b) dari 10 menjadi 0 lalu alihkan 10 ke (a,t) dan 10 ke (s,b).</p>
  <h4>Batas Cakupan</h4><p>Solusi sistematis pengalihan balik menggunakan graf residual dibahas tuntas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa pendekatan serakah tanpa jalur sisa bisa gagal dalam mencari aliran maksimum. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan klasik pemula adalah berhenti mencari begitu tidak menemukan jalur lurus berkapasitas sisa positif dari s ke t.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan bukti keoptimalan sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun argumen bahwa suatu aliran sah sudah pasti maksimum apabila nilainya berhasil mencapai salah satu batas atas jaringan.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip sertifikat keoptimalan: jika |f| = U dan U adalah batas atas seluruh aliran sah, maka f optimum.</li><li>Penerapan pada batas sumber, batas sink, dan batas leher botol tengah.</li><li>Pentingnya menyertakan alasan batas atas dalam kesimpulan tertulis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap batas atas sah U (berarti |f| &lt;= U bagi seluruh aliran sah f), menemukan satu aliran sah f0 dengan |f0| = U membuktikan secara mutlak bahwa f0 adalah aliran maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian: (1) tunjukkan f0 memenuhi kapasitas dan kekekalan, (2) hitung |f0|, (3) identifikasi himpunan busur penghambat berkapasitas total U = |f0|, (4) simpulkan tidak mungkin ada aliran sah bernilai lebih besar dari U.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf dengan dua busur masuk ke t berkapasitas 7 dan 8 (jumlah 15), bila kita menemukan aliran sah bernilai 15, maka terbukti mutlak |f*| = 15.<br><strong>Latihan:</strong> Pada graf G3 (c(s,a)=10, c(s,b)=10, c(a,b)=10, c(a,t)=10, c(b,t)=10), buktikan |f|=20 optimum! <strong>Kunci:</strong> Aliran sah s-&gt;a-&gt;t=10 dan s-&gt;b-&gt;t=10 mencapai total kapasitas keluar s (10+10=20), sehingga mustahil melebihi 20.</p>
  <h4>Batas Cakupan</h4><p>Sertifikat keoptimalan umum melalui potongan minimum diperluas secara menyeluruh pada Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan logika pembuktian dua arah (batas bawah &lt;= batas atas) yang mendasari Teorema Max-Flow Min-Cut. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan “sudah dicoba semua jalur dan tidak bisa ditambah lagi” bukan bukti matematis keoptimalan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mencapai aliran maksimum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan latihan penentuan aliran maksimum pada jaringan lima simpul dengan beberapa busur penghubung.</p>
  <h4>Poin bahasan</h4><ul><li>Analisis kapasitas keluar dari s, masuk ke t, dan busur penghubung tengah.</li><li>Pengujian beberapa alokasi jalur agar tidak terperangkap aliran maksimal lokal.</li><li>Verifikasi keoptimalan dengan menunjukkan batas atas yang tercapai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada graf lima simpul G4 ({s,a,b,c,t}), setiap jalur dari s ke t harus melewati batas potongan pemisah s dari t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) gambar graf G4, (2) alokasikan aliran pada jalur terpendek terlebih dahulu, (3) cari ruang sisa di simpul tengah, (4) hitung total |f| dan cari leher botol yang membatasinya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf G4: s-&gt;a (8), s-&gt;b (6), a-&gt;c (5), b-&gt;c (4), a-&gt;t (4), c-&gt;t (7). Alirkan: s-&gt;a-&gt;t = 4, s-&gt;a-&gt;c-&gt;t = 4 (busur (s,a) penuh 8/8), s-&gt;b-&gt;c-&gt;t = 3 (busur (c,t) penuh 7/7). Total |f| = 11, mencapai kapasitas masuk t (4+7=11) sehingga terbukti maksimum.<br><strong>Latihan:</strong> Jika kapasitas (c,t) dinaikkan dari 7 menjadi 10, berapa |f*| baru? <strong>Kunci:</strong> Aliran s-&gt;b-&gt;c-&gt;t bisa naik 1 lagi (menjadi 4) karena c(b,c)=4; total |f*| = 12 (terbatas oleh c(a,t)+c(a,c)+c(b,c)=4+5+4=13 vs c(s,a)+c(b,c)=8+4=12).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Push-Relabel atau Dinic yang masuk ranah optimasi komputasi lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan langsung pembaca ke definisi formal potongan jaringan pada Bab 5. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Pada latihan menaikkan kapasitas (c,t), pembaca sering keliru menaikkan aliran s-&gt;b-&gt;c-&gt;t menjadi 6 padahal busur (b,c) hanya berkapasitas 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Potongan jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan potongan s-t (s-t cut) sebagai partisi simpul menjadi dua himpunan terpisah (S, T) serta cara menghitung kapasitas potongannya dengan benar.</p>
  <details>
  <summary><h3>A. Membagi simpul menjadi dua bagian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk partisi potongan s-t yang sah dengan memisahkan simpul sumber s di himpunan S dan sink t di himpunan T.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat partisi: S gabungan T = V, dan S irisan T = himpunan kosong.</li><li>Syarat pemisahan: s berada di S dan t berada di T.</li><li>Menghitung banyak potongan s-t yang mungkin pada graf berjumlah n simpul (2^{n-2}).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Potongan s-t adalah partisi (S, T) atas himpunan simpul V sedemikian rupa sehingga s in S, t in T, S union T = V, dan S cap T = empty. Untuk |V| = n &gt;= 2, jumlah potongan s-t yang mungkin adalah 2^{n-2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membentuk potongan: (1) kunci s di dalam S dan t di dalam T, (2) untuk setiap simpul perantara v, pilih memasukkannya ke S atau ke T, (3) pastikan tidak ada simpul yang tertinggal atau masuk ke kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf empat simpul {s, a, b, t}, terdapat 2^{4-2} = 4 potongan s-t: ({s},{a,b,t}), ({s,a},{b,t}), ({s,b},{a,t}), dan ({s,a,b},{t}).<br><strong>Latihan:</strong> Berapa banyak potongan s-t pada jaringan dengan 6 simpul? <strong>Kunci:</strong> 2^{6-2} = 2^4 = 16 potongan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas potongan s-t berarah (memisahkan sumber dari sink), bukan potongan minimum global tanpa sumber-tujuan.</p>
  <h4>Keterkaitan</h4><p>Menjadi definisi awal untuk menghitung kapasitas potongan pada Bab 5B. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim adalah memasukkan t ke dalam S atau membiarkan satu simpul perantara tidak tercantum di himpunan S maupun T.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas potongan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas potongan c(S, T) hanya dengan menjumlahkan busur yang mengarah maju dari himpunan S ke himpunan T.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan krusial: hanya busur dengan ujung awal u di S dan ujung akhir v di T yang dihitung.</li><li>Busur berarah balik (dari T ke S) memiliki kontribusi kapasitas 0 dalam c(S, T).</li><li>Busur internal di dalam S atau di dalam T diabaikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas potongan (S, T) didefinisikan sebagai c(S, T) = sum_{u in S} sum_{v in T} c(u,v). Perhatikan bahwa kapasitas hanya dijumlahkan searah dari S menuju T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) daftar semua busur (u,v) di E, (2) tandai busur yang memiliki u di S dan v di T (busur maju lintas potongan), (3) abaikan busur T-&gt;S, S-&gt;S, dan T-&gt;T, (4) jumlahkan kapasitas busur bertanda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf: (s,a)=8, (s,b)=5, (a,b)=3, (b,a)=4, (a,t)=6, (b,t)=7. Untuk S={s,b}, T={a,t}: busur S-&gt;T adalah (s,a)=8, (b,a)=4, (b,t)=7. Busur (a,b)=3 mengarah T-&gt;S sehingga diabaikan. Jadi c(S,T) = 8 + 4 + 7 = 19.<br><strong>Latihan:</strong> Hitung c(S,T) untuk S={s,a}, T={b,t} pada graf yang sama. <strong>Kunci:</strong> Busur S-&gt;T adalah (s,b)=5, (a,b)=3, (a,t)=6; total c(S,T) = 14.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencampurkan definisi kapasitas potongan c(S,T) dengan aliran bersih melintasi potongan f(S,T) (dibedakan khusus di Bab 5C).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan partisi simpul Bab 5A dan menyiapkan analisis aliran lintas potongan di Bab 5C. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan paling sering dijumpai ialah ikut menjumlahkan kapasitas busur dari T ke S ke dalam kapasitas potongan c(S,T).</p>
  </details>
  <details>
  <summary><h3>C. Aliran bersih melintasi potongan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung aliran bersih f(S, T) yang melintasi potongan dan memahami bedanya dari kapasitas potongan c(S, T).</p>
  <h4>Poin bahasan</h4><ul><li>Rumus aliran bersih: f(S, T) = aliran keluar dari S ke T dikurangi aliran balik dari T ke S.</li><li>Ketidaksamaan fundamental: f(S, T) &lt;= c(S, T) untuk semua potongan s-t.</li><li>Fakta bahwa untuk setiap aliran sah f, nilai f(S, T) selalu sama dengan |f|.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aliran bersih lintas potongan didefinisikan sebagai f(S, T) = sum_{u in S, v in T} f(u,v) - sum_{u in S, v in T} f(v,u). Karena f(u,v) &lt;= c(u,v) dan f(v,u) &gt;= 0, diperoleh f(S, T) &lt;= c(S, T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) identifikasi busur maju (S-&gt;T) dan jumlahkan f-nya, (2) identifikasi busur balik (T-&gt;S) dan jumlahkan f-nya, (3) kurangkan total balik dari total maju untuk memperoleh f(S,T), (4) bandingkan dengan |f|.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf Bab 5B dengan aliran sah f(s,a)=6, f(a,t)=6, f(s,b)=5, f(b,t)=5, f(a,b)=0, f(b,a)=0 (|f|=11). Untuk S={s,a}, T={b,t}: busur S-&gt;T membawa 5+0+6=11, busur T-&gt;S membawa 0. Maka f(S,T) = 11 - 0 = 11 = |f| &lt;= 14.<br><strong>Latihan:</strong> Jika f(a,b)=2 dan f(b,a)=0 dengan f(s,a)=6, f(a,t)=4, f(s,b)=5, f(b,t)=7, hitung f(S,T) untuk S={s,b}, T={a,t}. <strong>Kunci:</strong> Maju (s,a)=6, (b,t)=7 (jumlah 13); balik (a,b)=2; maka f(S,T) = 13 - 2 = 11.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perumusan dual pemrograman linear untuk aliran bersih.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3A-3B dengan Bab 5B untuk membangun Teorema Max-Flow Min-Cut di Bab 6. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Pembaca sering lupa mengurangi aliran yang mengalir dari T kembali ke S saat menghitung f(S,T), padahal hal itu berbeda dari perhitungan kapasitas c(S,T).</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa seluruh potongan pada graf kecil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar lengkap kapasitas semua potongan s-t pada jaringan empat simpul untuk menemukan potongan minimum.</p>
  <h4>Poin bahasan</h4><ul><li>Enumerasi sistematis 2^{n-2} potongan untuk n=4 atau n=5.</li><li>Pembandingan kapasitas tiap potongan dalam tabel rapi.</li><li>Penentuan potongan minimum (minimum cut) yang memiliki c(S,T) terkecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Potongan minimum adalah potongan s-t (S*, T*) yang meminimumkan c(S, T) di antara seluruh partisi s-t yang mungkin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis seluruh kombinasi himpunan S yang memuat s dan tidak memuat t, (2) daftar busur S-&gt;T untuk tiap kombinasi, (3) hitung c(S,T), (4) tandai baris dengan nilai c(S,T) paling kecil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf: (s,a)=8, (s,b)=5, (a,b)=3, (a,t)=6, (b,t)=7. Empat potongan:<br>1. S={s}: 8+5=13<br>2. S={s,a}: 5+3+6=14<br>3. S={s,b}: 8+7=15<br>4. S={s,a,b}: 6+7=13.<br>Potongan minimum bernilai 13 (ada dua: {s} dan {s,a,b}).<br><strong>Latihan:</strong> Jika c(a,b) diubah menjadi 1 dan c(a,t)=4, mana potongan minimumnya? <strong>Kunci:</strong> S={s,a} memberi 5+1+4=10 dan S={s,a,b} memberi 4+7=11; minimum baru adalah 10 pada S={s,a}.</p>
  <h4>Batas Cakupan</h4><p>Enumerasi penuh hanya layak untuk graf kecil (n &lt;= 6); graf besar menggunakan hasil aliran maksimum (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menciptakan bahan perbandingan langsung terhadap nilai aliran maksimum pada Bab 6. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pada enumerasi adalah melewatkan salah satu kombinasi S atau mengira potongan minimum selalu harus berupa {s} atau V\{t}.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kapasitas potongan bernilai nol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus khusus graf tidak terhubung di mana terdapat potongan s-t berkapasitas nol sehingga tidak ada aliran positif yang mungkin.</p>
  <h4>Poin bahasan</h4><ul><li>Kondisi graf terputus: terdapat potongan (S, T) tanpa satu pun busur dari S ke T.</li><li>Implikasi langsung c(S, T) = 0 terhadap |f*| = 0.</li><li>Pentingnya membedakan jalur dari T ke S yang ada dari ketiadaan jalur S ke T.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat partisi s-t (S, T) sehingga tidak ada (u,v) di E dengan u in S dan v in T, maka c(S, T) = 0. Akibatnya untuk semua aliran sah f berlaku 0 &lt;= |f| &lt;= 0, jadi |f*| = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) mulai penelusuran BFS/DFS dari sumber s mengikuti arah panah busur, (2) bila t tidak terjangkau, tetapkan S sebagai himpunan simpul terjangkau dan T = V \ S, (3) simpulkan c(S,T) = 0 dan |f*| = 0.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf: (s,a)=5, (b,a)=4, (b,t)=6. Dari s hanya a yang terjangkau, jadi S={s,a} dan T={b,t}. Tidak ada busur dari S ke T (hanya (b,a) dari T ke S), maka c(S,T)=0 dan aliran maksimum 0.<br><strong>Latihan:</strong> Tentukan potongan berkapasitas 0 pada graf (s,x)=3, (y,x)=2, (y,z)=4, (z,t)=5. <strong>Kunci:</strong> S={s,x}, T={y,z,t}; c(S,T)=0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pencarian komponen terhubung kuat (SCC) secara umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman tentang kasus tepi potongan sebelum memasuki Teorema Max-Flow Min-Cut di Bab 6. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah melihat graf tampak terhubung jika panah diabaikan, lalu mencoba mengalirkan unit melawan arah busur (b,a).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Hubungan aliran dan potongan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan dan menerapkan Teorema Max-Flow Min-Cut (Ford-Fulkerson), yaitu kesamaan nilai aliran maksimum dan kapasitas potongan minimum pada setiap jaringan aliran.</p>
  <details>
  <summary><h3>A. Aliran maksimum sama potongan minimum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan Teorema Max-Flow Min-Cut beserta tiga pernyataan ekuivalennya pada suatu jaringan aliran berarah.</p>
  <h4>Poin bahasan</h4><ul><li>Bagian batas lemah: untuk setiap aliran sah f dan potongan (S,T), berlaku |f| &lt;= c(S,T).</li><li>Tiga kondisi ekuivalen: (1) f adalah aliran maksimum, (2) graf residual tidak memuat jalur penambah s-t, (3) ada potongan (S,T) dengan |f| = c(S,T).</li><li>Peran potongan (S,T) sebagai sertifikat verifikasi aliran maksimum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema Max-Flow Min-Cut (Ford &amp; Fulkerson, 1956): Nilai aliran maksimum dalam jaringan aliran G sama dengan kapasitas minimum dari seluruh potongan s-t pada G, yaitu max |f| = min_{(S,T)} c(S,T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian terapan: (1) bangun aliran sah f, (2) bangun potongan sah (S,T) dari simpul yang masih dapat dijangkau dari s di graf residual, (3) hitung |f| dan c(S,T), (4) pastikan keduanya sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf: (s,a)=10, (s,b)=5, (a,b)=2, (a,t)=4, (b,t)=9. Aliran sah: f(s,a)=6, f(a,t)=4, f(a,b)=2, f(s,b)=5, f(b,t)=7 memberi |f|=11. Potongan S={s,a}, T={b,t} memiliki c(S,T) = c(s,b)+c(a,b)+c(a,t) = 5+2+4 = 11. Karena |f|=c(S,T)=11, keduanya optimum.<br><strong>Latihan:</strong> Jika s-&gt;a (c=7), a-&gt;t (c=3), berapa aliran maksimum dan potongan minimumnya? <strong>Kunci:</strong> |f*| = 3, potongan minimum S={s,a}, T={t} dengan c(S,T)=3.</p>
  <h4>Batas Cakupan</h4><p>Bukti abstrak teori dualitas pemrograman linear tidak dibahas pada buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 4 (aliran maksimum) dan Bab 5 (potongan jaringan) serta menjadi dasar penghentian algoritma di Bab 7 dan 8. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Pembaca kadang mengira teorema ini hanya berlaku bila kapasitas busur semuanya berbeda atau graf tidak memiliki busur silang.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus verifikasi silang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan potongan minimum langsung dari sebuah aliran maksimum dan membuktikan kejenuhan seluruh busur maju lintas potongan.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat busur maju pada potongan minimum: selalu jenuh penuh (f(u,v) = c(u,v)).</li><li>Sifat busur balik pada potongan minimum: selalu kosong (f(v,u) = 0).</li><li>Cara cepat membaca S dari kondisi akhir jaringan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika |f| = c(S, T), maka untuk setiap (u,v) dengan u in S dan v in T berlaku f(u,v) = c(u,v), dan untuk setiap (v,u) dengan v in T dan u in S berlaku f(v,u) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi potongan minimum: (1) mulai dari S={s}, (2) tambahkan simpul v ke S bila ada busur maju dari S yang belum jenuh atau busur balik ke S yang beraliran &gt; 0, (3) ulangi hingga tidak ada simpul baru, (4) tetapkan T = V \ S.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf Bab 6A dengan |f|=11: (s,a) memiliki 6/10 (belum jenuh), maka a masuk ke S. Dari {s,a}, busur keluar ke b adalah (s,b)=5/5 dan (a,b)=2/2 (jenuh), ke t adalah (a,t)=4/4 (jenuh). Jadi S={s,a} dan T={b,t}.<br><strong>Latihan:</strong> Pada potongan minimum, bolehkah sebuah busur dari T ke S membawa aliran 2? <strong>Kunci:</strong> Tidak boleh; jika membawa aliran positif, kita dapat membatalkannya sehingga ada jalur residual dari S ke T.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya untuk jaringan berkapasitas bulat agar proses pencarian S berhenti dalam jumlah langkah berhingga.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teorema Bab 6A dan menjadi jembatan langsung menuju graf residual pada Bab 8. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah hanya melihat busur maju belum jenuh dan melupakan busur balik beraliran positif saat membentuk himpunan S.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil dengan dualitas lemah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ketidaksamaan |f| &lt;= c(S,T) untuk menolak jawaban keliru baik dari sisi aliran maupun dari sisi potongan.</p>
  <h4>Poin bahasan</h4><ul><li>Deteksi otomatis jika seseorang mengklaim |f| = 18 sementara ada potongan berkapasitas 15.</li><li>Penentuan rentang nilai aliran maksimum yang mungkin bila baru diketahui satu aliran sah dan satu potongan.</li><li>Klasifikasi kesenjangan (duality gap) = c(S,T) - |f|.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang aliran sah f dan sembarang potongan s-t (S,T), nilai optimum |f*| pasti memenuhi |f| &lt;= |f*| &lt;= c(S,T). Bila gap = c(S,T) - |f| &gt; 0, masih mungkin menambah aliran atau memperkecil potongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji kewajaran: (1) pastikan f sah dan (S,T) memisahkan s dan t, (2) bandingkan |f| terhadap c(S,T), (3) bila |f| &gt; c(S,T) tandai pasti ada kesalahan hitung, (4) bila |f| &lt; c(S,T) cari lagi jalur sisa atau potongan lebih sempit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Siswa melaporkan aliran sah |f|=12 dan potongan berkapasitas 14. Rentang optimum: 12 &lt;= |f*| &lt;= 14 (selisih 2). Kita harus mengecek apakah aliran bisa dinaikkan atau potongan bisa diperkecil.<br><strong>Latihan:</strong> Seorang teknisi mengklaim mampu mengalirkan 25 unit melewati potongan berkapasitas 22. Apa keputusan audit? <strong>Kunci:</strong> Ditolak; mustahil aliran sah melebihi kapasitas potongan mana pun.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemanfaatan praktis ketidaksamaan dualitas lemah untuk kendali mutu hitungan.</p>
  <h4>Keterkaitan</h4><p>Melatih verifikasi cepat hasil kerja sebelum masuk ke soal cerita dan studi kasus pada Bab 15-18. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Pembaca terkadang mengira selisih c(S,T) - |f| &gt; 0 membuktikan aliran f belum optimum, padahal bisa jadi f sudah optimum tetapi (S,T) yang dipilih bukan potongan minimum.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan leher botol sistem</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan busur-busur penyusun potongan minimum sebagai leher botol utama yang membatasi kapasitas seluruh jaringan.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa menaikkan kapasitas busur di luar potongan minimum tidak akan menambah |f*|.</li><li>Strategi investasi perbaikan kapasitas berdasarkan himpunan potongan minimum.</li><li>Kasus banyak potongan minimum yang mengharuskan perbaikan lebih dari satu titik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika (S*, T*) adalah satu-satunya potongan minimum pada G, menaikkan kapasitas busur (u,v) di luar E(S*, T*) sebesar k &gt; 0 tidak menaikkan nilai aliran maksimum |f*|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis manajerial: (1) identifikasi semua busur jenuh yang melintas dari S* ke T*, (2) uji apakah ada busur non-potongan yang diusulkan untuk diperbesar, (3) prioritaskan penambahan kapasitas pada busur di E(S*, T*).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf Bab 6A dengan potongan minimum unik S*={s,a}, T*={b,t} (c=11), busur (s,a) hanya terpakai 6/10 dan (b,t) 7/9. Menaikkan kapasitas (s,a) dari 10 menjadi 20 tetap membuat |f*|=11; menaikkan (a,t) dari 4 menjadi 5 dapat menaikkan |f*| menjadi 12.<br><strong>Latihan:</strong> Manakah yang lebih berguna diperbesar pada kasus Bab 6A: (s,a) atau (a,b)? <strong>Kunci:</strong> (a,b), karena (a,b) berada di potongan minimum S*={s,a} -&gt; T*={b,t} dan (b,t) masih memiliki sisa 2 unit.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan analisis biaya per unit penambahan kapasitas (masuk ranah optimasi jaringan lanjut).</p>
  <h4>Keterkaitan</h4><p>Memberikan makna praktis pada Teorema Max-Flow Min-Cut untuk aplikasi pipa air (Bab 9) dan lalu lintas (Bab 10). <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum pengambil keputusan adalah memperlebar busur terbesar atau busur awal dekat sumber yang sebenarnya bukan leher botol sistem.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat pasangan aliran-potongan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan ringkas pasangan aliran maksimum dan potongan minimum sebagai bukti akhir penyelesaian soal.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen wajib laporan: daftar f*(u,v), nilai |f*|, himpunan S* dan T*, busur S*-&gt;T*, serta c(S*, T*).</li><li>Verifikasi visual kesamaan |f*| dan c(S*, T*) pada baris kesimpulan.</li><li>Penulisan daftar busur leher botol secara tegas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sertifikat lengkap dinyatakan sebagai pasangan (f*, (S*, T*)) dengan verifikasi |f*| = c(S*, T*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencatatan: (1) tulis nilai f*(u,v)/c(u,v) seluruh busur, (2) jumlahkan |f*| dari s dan t, (3) tulis partisi S* dan T*, (4) daftar busur S*-&gt;T* beserta total c(S*,T*), (5) nyatakan status TERBUKTI OPTIMUM.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ringkasan G: |f*| = 11 (dari s: 6+5; ke t: 4+7). Potongan S*={s,a}, T*={b,t}. Busur lintas: (s,b)=5, (a,b)=2, (a,t)=4. Total c(S*,T*)=11. Karena |f*|=c(S*,T*)=11, aliran terbukti maksimum.<br><strong>Latihan:</strong> Lengkapi bagian yang hilang pada catatan: |f*|=10, S*={s}, T*={a,b,t}, busur keluar s=(s,a) c=6 dan (s,b) c=4. <strong>Kunci:</strong> c(S*,T*)=6+4=10, sama dengan |f*|=10, maka terbukti optimum.</p>
  <h4>Batas Cakupan</h4><p>Format difokuskan pada penyajian laporan manual untuk graf berukuran kecil hingga menengah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan standar laporan pada Bab 17 (gabungan aliran dan potongan) serta kajian kasus Bab 18. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Mencatat c(S*,T*) tanpa merinci busur mana saja yang termasuk dari S* ke T* membuat hasil sulit diperiksa ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Mencari aliran maksimum bertahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan metode iteratif Ford-Fulkerson dalam mencari aliran maksimum dengan menambahkan aliran jalur demi jalur hingga tidak ada jalur tersisa.</p>
  <details>
  <summary><h3>A. Menambah aliran per jalur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan iterasi dasar metode penambahan aliran bertahap mulai dari aliran nol hingga iterasi berhenti.</p>
  <h4>Poin bahasan</h4><ul><li>Inisialisasi aliran nol f(u,v) = 0 untuk seluruh busur di E.</li><li>Pemilihan jalur dari s ke t dan pembaruan nilai aliran sebesar nilai bottleneck jalur.</li><li>Pencatatan kenaikan kumulatif |f| pada setiap langkah iterasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Inisialisasi: f(u,v) = 0, |f| = 0. Pada setiap iterasi ke-i, pilih jalur penambah P_i dengan kapasitas sisa bottleneck delta_i = min_{e in P_i} c_f(e) &gt; 0, lalu perbarui |f| &lt;- |f| + delta_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) set semua aliran 0, (2) cari satu jalur s-&gt;t dengan sisa kapasitas &gt; 0, (3) hitung delta_i, (4) perbarui aliran di sepanjang jalur P_i, (5) ulangi hingga tidak ada jalur penambah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf: (s,a)=10, (s,b)=6, (a,t)=7, (b,t)=8, (a,b)=4. Mulai |f|=0.<br>Iterasi 1: P1 = s-&gt;a-&gt;t, delta=min(10,7)=7; |f|=7.<br>Iterasi 2: P2 = s-&gt;b-&gt;t, delta=min(6,8)=6; |f|=13.<br>Iterasi 3: P3 = s-&gt;a-&gt;b-&gt;t, delta=min(3,4,2)=2; |f|=15.<br><strong>Latihan:</strong> Pada kondisi akhir tersebut, apakah masih ada jalur sisa? <strong>Kunci:</strong> Tidak: (a,t), (s,b), dan (b,t) semuanya jenuh; |f*|=15.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan kasus umum yang membutuhkan busur balik residual dijelaskan terperinci pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menerapkan intuisi Bab 1E secara algoritmik sesuai kerangka Ford-Fulkerson. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah tidak memperbarui sisa kapasitas busur (b,t) dari 8 menjadi 2 setelah Iterasi 2 sehingga pada Iterasi 3 salah mengambil delta=3.</p>
  </details>
  <details>
  <summary><h3>B. Memilih jalur terpendek (Edmonds-Karp)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan pemilihan jalur dengan jumlah busur paling sedikit (menggunakan penelusuran BFS) untuk menjamin efisiensi iterasi.</p>
  <h4>Poin bahasan</h4><ul><li>Pengertian jalur terpendek menurut banyak sisi (hop count), bukan besar kapasitas.</li><li>Mengapa pemilihan jalur BFS menghindarkan iterasi berulang yang sangat banyak pada jaringan berkapasitas besar.</li><li>Kompleksitas waktu polinomial O(V E^2) pada varian Edmonds-Karp.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Algoritma Edmonds-Karp memilih jalur penambah P_i dengan jumlah busur minimum menggunakan Breadth-First Search (BFS) pada graf residual. Jumlah iterasi maksimum dibatasi oleh O(V E), dengan waktu total O(V E^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah BFS dari s: (1) kunjungi seluruh tetangga langsung s dengan c_f &gt; 0 (jarak 1), (2) lanjutkan ke simpul jarak 2, dst., (3) berhenti saat mencapai t dan telusuri balik jalur terpendeknya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf Bab 7A, jalur jarak-2 adalah s-&gt;a-&gt;t dan s-&gt;b-&gt;t, sedangkan jalur jarak-3 adalah s-&gt;a-&gt;b-&gt;t. Edmonds-Karp memilih s-&gt;a-&gt;t (7) dan s-&gt;b-&gt;t (6) sebelum s-&gt;a-&gt;b-&gt;t (2), selesai dalam tepat 3 iterasi.<br><strong>Latihan:</strong> Mengapa jalur jarak-2 diprioritaskan atas s-&gt;a-&gt;b-&gt;t pada iterasi pertama? <strong>Kunci:</strong> Karena panjangnya 2 busur &lt; 3 busur pada aturan BFS.</p>
  <h4>Batas Cakupan</h4><p>Analisis pembuktian monotonisitas jarak BFS hanya disinggung secara konseptual, bukan penurunan lema penuh.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan strategi pemilihan jalur Bab 7A agar konvergen cepat. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Pembaca sering keliru memilih jalur dengan kapasitas sisa terbesar padahal instruksi meminta jalur terpendek menurut banyak sisi (BFS).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa konsistensi setiap iterasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa setiap pembaruan aliran sebesar delta tetap mempertahankan kendala kapasitas dan kekekalan simpul.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa penambahan nilai sama +delta pada seluruh busur di jalur s-t menjaga kekekalan di simpul tengah.</li><li>Pengecekan batas kapasitas setelah setiap pembaruan iterasi.</li><li>Verifikasi |f_baru| = |f_lama| + delta.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap simpul perantara v pada jalur sederhana P, satu busur masuk ke v bertambah +delta dan satu busur keluar dari v bertambah +delta, sehingga net perubahan ex(v) = delta - delta = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) setelah iterasi i, pastikan semua busur di P masih memenuhi f &lt;= c, (2) periksa satu simpul tengah yang dilewati P untuk melihat masuk dan keluar sama-sama naik delta, (3) cocokkan nilai |f| baru.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada Iterasi 3 Bab 7A (P3 = s-&gt;a-&gt;b-&gt;t, delta=2): simpul a mendapat tambahan masuk +2 dari (s,a) dan keluar +2 ke (a,b); simpul b mendapat masuk +2 dari (a,b) dan keluar +2 ke (b,t). Kekekalan tetap 0.<br><strong>Latihan:</strong> Jika P melewati busur (a,t) tanpa melalui b, apakah aliran di simpul b berubah? <strong>Kunci:</strong> Tidak berubah.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dilakukan pada jalur sederhana (tanpa simpul berulang).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan syarat sah Bab 2 dengan pembaruan bertahap Bab 7A. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan fatal ialah memakai jalur yang mengunjungi satu simpul dua kali atau lupa menambah nilai f pada salah satu busur tengah jalur.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan kondisi berhenti</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kondisi terminasi metode bertahap dengan membentuk himpunan S yang masih dapat dijangkau dari s.</p>
  <h4>Poin bahasan</h4><ul><li>Pembangunan himpunan S = {simpul terjangkau dari s dengan sisa kapasitas positif}.</li><li>Pengujian apakah simpul t berada di luar S.</li><li>Penghitungan c(S, V\S) untuk memastikan nilainya tepat sama dengan |f|.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Algoritma berhenti tepat ketika tidak ada jalur dari s ke t pada graf sisa G_f. Pada titik itu, S adalah himpunan simpul yang dapat dicapai dari s pada G_f, dan T = V \ S memuat t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: (1) lakukan penelusuran dari s hanya melewati busur bersisa &gt; 0, (2) kumpulkan simpul yang dikunjungi ke S, (3) pastikan t tidak masuk S, (4) hitung kapasitas potongan c(S,T) dan bandingkan dengan |f|.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada akhir Bab 7A (|f|=15), dari s hanya (s,a) bersisa 1 (b tetap terjangkau lewat (a,b) yang masih bersisa 2). Maka b juga terjangkau! Cek lagi dari b: (b,t) 8/8 (jenuh). Jadi S={s,a,b} dan T={t}. Kapasitas potongan c(S,T) = c(a,t)+c(b,t) = 7+8 = 15 = |f|.<br><strong>Latihan:</strong> Bila dari s hanya S={s} yang dapat dicapai, di mana letak leher botol? <strong>Kunci:</strong> Seluruh busur yang keluar langsung dari sumber s sudah jenuh penuh.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh kapasitas bernilai bilangan bulat sehingga algoritma pasti berhenti dalam paling banyak |f*| iterasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara operasional metode bertahap Bab 7 dengan Teorema Max-Flow Min-Cut Bab 6. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Pada contoh di atas, pembaca pemula sering lupa menelusuri busur (a,b) yang masih bersisa sehingga salah menulis S={s,a} padahal seharusnya S={s,a,b}.</p>
  </details>
  <details>
  <summary><h3>E. Latihan penuh Ford-Fulkerson tanpa balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan pencarian aliran maksimum bertahap dari nol sampai terbukti optimum pada jaringan enam simpul.</p>
  <h4>Poin bahasan</h4><ul><li>Pelaksanaan minimal tiga iterasi jalur penambah berurutan.</li><li>Pembaruan tabel sisa kapasitas pada setiap iterasi.</li><li>Penyusunan sertifikat keoptimalan berupa potongan minimum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jaringan G5 memiliki 6 simpul {s, a, b, c, d, t} dengan seluruh busur searah dari kiri ke kanan (DAG).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) catat kapasitas seluruh busur, (2) lakukan BFS mencari jalur terpendek satu per satu, (3) kurangi sisa kapasitas sebesar delta di sepanjang jalur, (4) berhenti saat t tidak terjangkau dan verifikasi |f| = c(S,T).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf G5: s-&gt;a(9), s-&gt;b(7), a-&gt;c(6), b-&gt;c(4), b-&gt;d(5), c-&gt;t(8), d-&gt;t(6).<br>1. s-&gt;a-&gt;c-&gt;t: delta=6 (|f|=6).<br>2. s-&gt;b-&gt;d-&gt;t: delta=5 (|f|=11).<br>3. s-&gt;b-&gt;c-&gt;t: delta=min(2,4,2)=2 (|f|=13).<br>Cek dari s: a(sisa 3), c(jenuh dari a), b(jenuh dari s). Jadi S={s,a}, T={b,c,d,t}. c(S,T)=c(s,b)+c(a,c)=7+6=13=|f*|.<br><strong>Latihan:</strong> Berapa sisa kapasitas busur (d,t) pada kondisi akhir? <strong>Kunci:</strong> 6 - 5 = 1 unit.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan kasus yang memerlukan pengalihan balik aliran (dibahas di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Mengkonsolidasikan seluruh keterampilan Bab 7 sebelum melangkah ke graf residual pada Bab 8. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa (a,c) sudah jenuh saat mencari himpunan S dapat menghasilkan potongan salah yang kapasitasnya tidak sama dengan |f*|.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Jalur penambah aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan graf residual G_f lengkap dengan busur maju dan busur balik sehingga algoritma Ford-Fulkerson selalu menemukan aliran maksimum sejati.</p>
  <details>
  <summary><h3>A. Mencari jalur sisa dan busur balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun graf residual G_f dari jaringan G dan aliran sah f, termasuk busur balik pembatalan aliran.</p>
  <h4>Poin bahasan</h4><ul><li>Busur maju (u,v) memiliki kapasitas sisa c_f(u,v) = c(u,v) - f(u,v) jika &gt; 0.</li><li>Busur balik (v,u) memiliki kapasitas sisa c_f(v,u) = f(u,v) jika f(u,v) &gt; 0.</li><li>Makna busur balik sebagai izin untuk mengurangi atau membatalkan aliran yang sudah terlanjur dikirim.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas sisa didefinisikan sebagai: c_f(u,v) = c(u,v) - f(u,v) bila (u,v) in E; c_f(u,v) = f(v,u) bila (v,u) in E; dan 0 selainnya. Graf residual adalah G_f = (V, E_f) dengan E_f = {(u,v) : c_f(u,v) &gt; 0}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah membangun G_f: (1) untuk setiap busur asli (u,v) berlabel f/c, gambar busur maju (u,v) berbobot c-f bila c-f &gt; 0; (2) gambar busur balik (v,u) berbobot f bila f &gt; 0; (3) cari jalur s-&gt;t di G_f.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika busur asli (a,b) berlabel 4/10, maka di graf residual G_f muncul dua busur: maju (a,b) berbobot 6 dan balik (b,a) berbobot 4.<br><strong>Latihan:</strong> Apa yang muncul di G_f untuk busur (x,y) berlabel 7/7 dan busur (p,q) berlabel 0/5? <strong>Kunci:</strong> Untuk (x,y): hanya busur balik (y,x) berbobot 7. Untuk (p,q): hanya busur maju (p,q) berbobot 5.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan graf G tidak memiliki pasangan busur antiparalel sekaligus agar aturan c_f(u,v) tetap sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan konsep sisa maju Bab 1D menjadi graf residual penuh untuk algoritma Ford-Fulkerson. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan paling sering terjadi ialah lupa menambahkan busur balik (v,u) berbobot f(u,v) ketika busur asli (u,v) sudah jenuh.</p>
    </details>
  <details>
  <summary><h3>B. Contoh kasus perbaikan jalur buruk</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan penambahan aliran melalui busur balik residual untuk memperbaiki pemilihan jalur pertama yang kurang tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Mekanisme pembaruan: +delta pada busur maju dan -delta pada busur asli yang dilalui lewat busur balik.</li><li>Mengapa busur balik dapat menaikkan total |f| dari solusi lokal yang terblokir.</li><li>Verifikasi ulang syarat aliran sah pasca-pembatalan sebagian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila jalur penambah P pada G_f memuat busur balik (v,u), maka aliran pada busur asli (u,v) dikurangi: f(u,v) &lt;- f(u,v) - delta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembaruan: (1) temukan jalur P di G_f, (2) tentukan delta = min c_f pada P, (3) untuk tiap busur maju di P tambahkan f sebesar delta, (4) untuk tiap busur balik (v,u) di P kurangi f(u,v) sebesar delta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf berlian: s-&gt;a(10), s-&gt;b(10), a-&gt;b(1), a-&gt;t(10), b-&gt;t(10). Iterasi 1 memilih jalur buruk s-&gt;a-&gt;b-&gt;t dengan delta=1 (|f|=1). Di G_f, muncul busur balik (b,a) berbobot 1. Iterasi 2 memilih P2 = s-&gt;b-&gt;a-&gt;t dengan delta=min(10,1,10)=1. Pembaruan: f(s,b)=1, f(a,b)=1-1=0, f(a,t)=1, f(s,a)=1, f(b,t)=1; total |f|=2.<br><strong>Latihan:</strong> Lanjutkan hingga optimum pada graf tersebut! <strong>Kunci:</strong> Tambah 9 lewat s-&gt;a-&gt;t dan 9 lewat s-&gt;b-&gt;t; hasil akhir |f*|=20.</p>
  <h4>Batas Cakupan</h4><p>Contoh fokus pada satu busur balik di tengah untuk memperjelas mekanisme koreksi aliran.</p>
  <h4>Keterkaitan</h4><p>Menjawab tuntas masalah kebuntuan lokal yang sebelumnya diperlihatkan pada Bab 4C. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menambah f(a,b) bukannya mengurangi f(a,b) saat jalur penambah melewati busur balik (b,a).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil di graf residual</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada lagi jalur penambah s-t yang tersisa pada graf residual G_f setelah pembaruan.</p>
  <h4>Poin bahasan</h4><ul><li>Pemeriksaan ulang seluruh busur maju bersisa &gt; 0 dan busur balik beraliran &gt; 0.</li><li>Pencarian jalur zigzag yang mungkin tersembunyi melalui busur balik.</li><li>Pemastian akurasi nilai delta sebelum menyatakan berhenti.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Suatu aliran sah f dijamin maksimum jika dan hanya jika pada G_f himpunan simpul yang dapat dijangkau dari s tidak memuat simpul t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) perbarui seluruh label maju dan balik pada G_f, (2) jalankan BFS dari s di G_f, (3) pastikan setiap simpul dalam S sudah diperiksa semua tetangga keluarnya, (4) bila t tak terjangkau, hitung c(S, V\S).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setelah f(s,a)=10, f(a,t)=10, f(s,b)=10, f(b,t)=10, f(a,b)=0 pada graf Bab 8B: dari s tidak ada busur maju bersisa (&gt;0) dan tidak ada busur balik ke s yang mengarah keluar. Maka S={s}, T={a,b,t}, c(S,T)=20=|f*|.<br><strong>Latihan:</strong> Bila f(s,a)=10, f(s,b)=9, f(a,t)=9, f(a,b)=1, f(b,t)=10 (|f|=19), jalur residual apa yang masih ada? <strong>Kunci:</strong> s-&gt;b(sisa 1)-&gt;a(balik 1)-&gt;t(sisa 1) dengan delta=1.</p>
  <h4>Batas Cakupan</h4><p>Hanya memeriksa keterjangkauan BFS pada graf residual akhir tanpa membandingkan kinerja struktur data.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung ekuivalensi kedua Teorema Max-Flow Min-Cut Bab 6A. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Sering kali pembaca menghentikan BFS terlalu cepat tanpa memeriksa busur balik dari b ke a pada latihan di atas.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan peran jalur penambah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bagaimana jalur penambah pada graf residual menjamin pencapaian aliran maksimum untuk kapasitas bulat.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap jalur penambah pada kapasitas bulat menaikkan |f| minimal sebesar 1 unit.</li><li>Batas jumlah iterasi naif paling banyak |f*| ketika kapasitas seluruhnya bulat.</li><li>Alasan pentingnya memilih jalur pendek (BFS) untuk menghindari kasus terburuk kapasitas raksasa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk kapasitas bulat c(u,v) di Z_ge_0, Ford-Fulkerson berakhir dalam paling banyak |f*| iterasi, dengan tiap iterasi memerlukan O(E) langkah penelusuran sehingga kompleksitas total O(E |f*|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) bandingkan besar kapasitas busur terhadap jumlah simpul, (2) jika kapasitas sangat besar (misalnya jutaan), gunakan Edmonds-Karp BFS O(V E^2) alih-alih pencarian jalur sembarang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf berlian dengan kapasitas sisi luar 1.000.000 dan busur tengah 1, pemilihan jalur sembarang yang bolak-balik lewat busur tengah memerlukan 2.000.000 iterasi, sedangkan BFS Edmonds-Karp hanya butuh 2 iterasi.<br><strong>Latihan:</strong> Berapa banyak iterasi Edmonds-Karp jika kapasitas sisi luar 10^9 dan busur tengah 1? <strong>Kunci:</strong> Tetap hanya 2 iterasi (s-&gt;a-&gt;t dan s-&gt;b-&gt;t).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus kapasitas irasional yang dapat menyebabkan Ford-Fulkerson naif gagal konvergen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7B dan 8B untuk memilih strategi algoritma tepat guna. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan algoritma Ford-Fulkerson selalu bergantung hanya pada jumlah simpul tanpa memperhatikan besar nilai kapasitas maksimum |f*|.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kapasitas setelah pembatalan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kembali bahwa pembatalan aliran sebesar delta tidak pernah menghasilkan aliran negatif pada busur asli.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat delta &lt;= c_f(v,u) = f(u,v) menjamin f(u,v) - delta &gt;= 0.</li><li>Pemeriksaan busur yang menjadi 0 setelah pembatalan.</li><li>Audit menyeluruh seluruh busur di sekitar simpul transisi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Karena delta = min_{(x,y) in P} c_f(x,y) &lt;= c_f(v,u) = f(u,v), maka setelah pembaruan f'(u,v) = f(u,v) - delta pasti memenuhi f'(u,v) &gt;= 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) tandai setiap busur yang dikurangi karena dilalui busur balik, (2) pastikan nilai baru &gt;= 0, (3) pastikan busur maju pasangannya tidak melebihi kapasitas c.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika f(a,b)=3 dan jalur residual memakai busur balik (b,a) dengan delta=2, maka f'(a,b) = 3 - 2 = 1 &gt;= 0 (sah).<br><strong>Latihan:</strong> Mengapa delta=4 tidak diizinkan jika kapasitas sisa busur balik (b,a) hanya 3? <strong>Kunci:</strong> Karena akan menghasilkan f'(a,b) = 3 - 4 = -1 (melanggar syarat non-negatif).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemeliharaan invarian non-negatif saat pembaruan busur balik.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan teoretis Bab 1-8 sebelum masuk ke pemodelan dunia nyata pada Bab 9-10. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas atas kapasitas busur balik menyebabkan aliran terbalik negatif yang merusak neraca simpul.</p>
  </details>
  <details>
  <summary><h3>F. Contoh graf berkapasitas besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jumlah iterasi pemilihan jalur sembarang versus jalur terpendek BFS (Edmonds-Karp) pada graf berkapasitas besar.</p>
  <h4>Poin bahasan</h4><ul><li>Mengapa kapasitas sangat besar dapat memperlambat Ford-Fulkerson naif bila jalur dipilih bolak-balik.</li><li>Keunggulan pemilihan jalur dengan jumlah busur minimum (BFS).</li><li>Pengecekan batas iterasi O(V E) pada Edmonds-Karp.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas iterasi naif adalah O(E |f*|), sedangkan Edmonds-Karp BFS menjamin batas atas O(V E^2) yang tidak bergantung pada besar nilai |f*|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) periksa nilai |f*| terhadap V dan E, (2) jalankan BFS dari s untuk memilih jalur terpendek menurut banyak busur, (3) bandingkan jumlah iterasi hingga t tak terjangkau.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf berlian: s-&gt;a(500), s-&gt;b(500), a-&gt;t(500), b-&gt;t(500), a-&gt;b(1). BFS memilih s-&gt;a-&gt;t (delta=500) dan s-&gt;b-&gt;t (delta=500), tuntas dalam 2 iterasi (|f*|=1.000).<br><strong>Latihan:</strong> Jika kapasitas luar dinaikkan menjadi 5.000, berapa iterasi BFS yang diperlukan? <strong>Kunci:</strong> Tetap tepat 2 iterasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perbandingan jumlah iterasi konseptual, bukan optimasi memori implementasi kode.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7B dan 8D sebelum masuk ke aplikasi pipa air (Bab 9). <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitas angka besar otomatis membuat waktu eksekusi Edmonds-Karp bertambah proporsional terhadap besar kapasitas tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Jaringan pipa air</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep jaringan aliran dan potongan minimum untuk memodelkan serta mengoptimalkan debit air bersih pada jaringan pipa antar desa.</p>
  <details>
  <summary><h3>A. Pemodelan pipa antar desa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan peta jaringan distribusi air antar desa menjadi graf berarah berkapasitas lengkap dengan sumber waduk dan tujuan bak penampung.</p>
  <h4>Poin bahasan</h4><ul><li>Pemetaan waduk utama sebagai sumber s, desa/bak akhir sebagai sink t, dan persimpangan pompa sebagai simpul perantara.</li><li>Konversi diameter/debit pipa menjadi kapasitas c(u,v) dalam satuan liter/detik.</li><li>Penanganan pipa satu arah (gravitasi) versus pipa dua arah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruas pipa antar simpul u dan v dengan debit maksimum Q_{uv} liter/detik dimodelkan sebagai busur (u,v) berkapasitas c(u,v) = Q_{uv}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) tetapkan sumber waduk s dan tujuan penampung utama t, (2) beri kode simpul untuk tiap simpang/desa, (3) catat kapasitas debit dalam satu satuan seragam (misalnya L/detik), (4) tandai arah aliran pipa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Waduk s mengalir ke Desa A (40 L/d) dan Desa B (30 L/d); A ke B (15 L/d); A ke t (35 L/d); B ke t (45 L/d). Jalur s-&gt;A-&gt;t = 35, s-&gt;B-&gt;t = 30, s-&gt;A-&gt;B-&gt;t = 5. Total aliran = 70 L/d.<br><strong>Latihan:</strong> Bila satuan salah satu pipa tertulis 1,8 m^3/menit, konversikan ke L/detik! <strong>Kunci:</strong> 1,8 x 1000 / 60 = 30 L/detik.</p>
  <h4>Batas Cakupan</h4><p>Model hanya meninjau batas debit maksimum tanpa menghitung kehilangan tekanan hidrolis (persamaan Hazen-Williams).</p>
  <h4>Keterkaitan</h4><p>Menerapkan teori aliran maksimum Bab 4-8 pada konteks nyata rekayasa air minum. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah mencampur satuan liter/detik dengan meter kubik/jam dalam satu graf tanpa konversi lebih dulu.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil debit pompa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan operasional hasil aliran maksimum pada setiap ruas pipa dan titik persimpangan desa.</p>
  <h4>Poin bahasan</h4><ul><li>Verifikasi tidak ada pipa yang dipaksa melewati debit maksimumnya.</li><li>Verifikasi kekekalan debit pada setiap bak pembagi atau simpang pipa.</li><li>Identifikasi pipa yang bekerja 100% jenuh dan rawan tekanan berlebih.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap simpang desa v, debit air masuk harus tepat sama dengan debit air keluar: sum Q_{masuk}(v) = sum Q_{keluar}(v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan: (1) daftar semua pipa dan bandingkan debit rencana vs kapasitas, (2) cek neraca simpang Desa A dan Desa B, (3) beri tanda siaga pada pipa dengan utilisasi 100%.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada hasil Bab 9A (70 L/d): Desa A menerima 40 L/d dari s dan mengirim 35 L/d ke t + 5 L/d ke B (40=40). Desa B menerima 30+5=35 L/d dan mengirim 35 L/d ke t. Pipa jenuh: (s,A)=40/40, (s,B)=30/30, (A,t)=35/35.<br><strong>Latihan:</strong> Berapa cadangan kapasitas yang masih tersisa pada pipa (B,t)? <strong>Kunci:</strong> 45 - 35 = 10 L/detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung jadwal pengoperasian pompa secara bergilir.</p>
  <h4>Keterkaitan</h4><p>Menggunakan audit tabel Bab 2D dalam konteks pemeliharaan jaringan pipa. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pipa (B,t) berkapasitas 45 L/d otomatis terpakai penuh padahal suplai gabungan menuju B hanya 35 L/d.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan titik rawan dan leher botol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ruas pipa kritis yang menjadi potongan minimum agar rencana pelebaran pipa tepat sasaran.</p>
  <h4>Poin bahasan</h4><ul><li>Penentuan himpunan potongan minimum pada jaringan pipa antar desa.</li><li>Evaluasi dampak penutupan sementara (gangguan/perbaikan) satu ruas pipa kritis.</li><li>Prioritas peremajaan pipa berdasarkan kontribusinya pada potongan minimum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila satu pipa e in E(S*, T*) mengalami penutupan total (kapasitas menjadi 0), maka kapasitas maksimum sistem turun paling sedikit hingga c(S*, T*) - c(e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) identifikasi potongan minimum, (2) uji skenario gangguan pada tiap pipa di potongan tersebut, (3) bandingkan penurunan debit sistem.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada Bab 9A, potongan minimum S={s}, T={A,B,t} berkapasitas 40+30=70 L/d. Jika pipa (s,A) rusak total, debit maksimum turun drastis menjadi paling tinggi 30 L/d (kehilangan 57% suplai).<br><strong>Latihan:</strong> Apakah memperbesar pipa (B,t) dari 45 menjadi 60 L/d menambah debit maksimum ke kota? <strong>Kunci:</strong> Tidak, karena (B,t) tidak berada pada potongan minimum S={s}.</p>
  <h4>Batas Cakupan</h4><p>Belum memodelkan keandalan probabilistik kerusakan pipa.</p>
  <h4>Keterkaitan</h4><p>Menerapkan analisis leher botol Bab 6D pada infrastruktur air bersih. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan perencanaan yang lazim adalah memperbesar pipa utama dekat t padahal hambatan sebenarnya berada di pipa suplai keluar waduk s.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil rekomendasi jaringan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkasan debit distribusi dan rekomendasi perawatan untuk pengelola jaringan air.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom wajib: Ruas Pipa, Kapasitas (L/d), Debit Rencana (L/d), Sisa (L/d), Utilisasi (%).</li><li>Penandaan ruas pipa prioritas peningkatan kapasitas.</li><li>Ringkasan total pasokan waduk dan total diterima penampung akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi ruas pipa dihitung sebagai U(u,v) = (f(u,v) / c(u,v)) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaporan: (1) lengkapi tabel utilisasi kelima ruas pipa, (2) urutkan ruas dengan utilisasi 100%, (3) tuliskan rekomendasi teknis satu kalimat yang merujuk potongan minimum.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ruas (s,A): 40/40 (100%); (s,B): 30/30 (100%); (A,B): 5/15 (33%); (A,t): 35/35 (100%); (B,t): 35/45 (78%). Rekomendasi: tambah kapasitas (s,A) dan (s,B) terlebih dulu.<br><strong>Latihan:</strong> Ruas mana yang paling longgar untuk jalur cadangan saat darurat? <strong>Kunci:</strong> (A,B) dengan sisa 10 L/d dan (B,t) dengan sisa 10 L/d.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan ringkasan teknis satu skenario beban puncak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pola pelaporan studi kasus penuh pada Bab 18. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Mencatat angka utilisasi tanpa menyertakan satuan atau nilai sisa debit absolut dapat menyamarkan kapasitas cadangan sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat nilai aliran harian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi debit aliran maksimum dalam satuan liter/detik menjadi volume harian total dalam meter kubik.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus konversi volume: V = |f*| x durasi operasi.</li><li>Konsistensi konversi 1 m^3 = 1000 liter dan 1 hari = 86.400 detik.</li><li>Perhitungan kecukupan suplai terhadap kebutuhan harian warga.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk debit konstan Q (liter/detik) selama T detik, volume total adalah V (m^3) = (Q x T) / 1000.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) kalikan debit maksimum |f*| dengan lama pompa beroperasi dalam detik, (2) bagi 1000 untuk mengubah liter ke meter kubik, (3) bandingkan terhadap target kebutuhan harian.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Debit 70 L/d yang mengalir 10 jam (36.000 detik) menghasilkan V = (70 x 36.000) / 1000 = 2.520 m^3/hari.<br><strong>Latihan:</strong> Jika kebutuhan warga 3.000 m^3/hari dengan debit 70 L/d, minimal berapa jam pompa harus aktif? <strong>Kunci:</strong> 3.000.000 / 70 = 42.857 detik atau sekitar 11,9 jam (dibulatkan 12 jam).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan debit tetap konstan sepanjang jam operasi pompa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil graf abstrak dengan perencanaan volume operasional harian di Bab 18. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah mengalikan L/d langsung dengan jumlah jam (70 x 10 = 700) tanpa mengonversi jam ke detik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Jaringan lalu lintas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aliran jaringan untuk memodelkan kapasitas koridor jalan raya, menemukan titik kemacetan melalui potongan minimum, dan merencanakan pengalihan arus lalu lintas.</p>
  <details>
  <summary><h3>A. Pemodelan koridor jalan raya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah peta ruas jalan satu arah dan simpang menjadi jaringan berkapasitas dalam satuan kendaraan per jam.</p>
  <h4>Poin bahasan</h4><ul><li>Zona asal kendaraan sebagai sumber s dan kawasan tujuan (pusat kota/pelabuhan) sebagai sink t.</li><li>Kapasitas lajur jalan raya dinyatakan dalam kendaraan/jam (kend/jam).</li><li>Pencatatan jalan satu arah versus jalan dua lajur berlawanan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruas jalan (u,v) berkapasitas Q_{uv} kend/jam dimodelkan sebagai busur berarah dengan c(u,v) = Q_{uv}. Untuk jalan dua arah yang memiliki k lajur tiap arah, masing-masing arah dimodelkan sebagai busur terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) tetapkan sumber s dan tujuan t, (2) tandai simpang besar sebagai simpul perantara, (3) tulis kapasitas kendaraan/jam tiap arah ruas jalan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Koridor tol dan arteri: s-&gt;U (1200 kend/jam), s-&gt;V (900), U-&gt;V (400), U-&gt;t (800), V-&gt;t (1400). Aliran maksimum: s-&gt;U-&gt;t = 800, s-&gt;U-&gt;V-&gt;t = 400, s-&gt;V-&gt;t = 900; total 2.100 kend/jam.<br><strong>Latihan:</strong> Bila kapasitas ruas (V,t) turun menjadi 1.000 akibat perbaikan jalan, berapa arus maksimum baru? <strong>Kunci:</strong> s-&gt;U-&gt;t = 800, s-&gt;V-&gt;t = 900, s-&gt;U-&gt;V-&gt;t = 100; total 1.800 kend/jam.</p>
  <h4>Batas Cakupan</h4><p>Model bersifat statis (arus puncak rata-rata) tanpa memasukkan dinamika antrean lampu lalu lintas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kerangka Bab 4-6 pada transportasi jalan raya. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menjumlahkan kapasitas jalan dua arah ke satu busur searah saat memodelkan ruas jalan raya.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil kapasitas simpang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan distribusi arus di setiap simpang agar tidak terjadi penumpukan kendaraan tak terkelola.</p>
  <h4>Poin bahasan</h4><ul><li>Pengecekan batas kapasitas tiap ruas jalan keluar dari simpang.</li><li>Verifikasi keseimbangan kendaraan masuk dan keluar simpang.</li><li>Deteksi arus balik atau putaran berlebih yang membuang kapasitas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap simpang perantara v, total kendaraan masuk sama dengan total kendaraan keluar: sum f_{masuk}(v) = sum f_{keluar}(v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) periksa seluruh ruas agar f &lt;= c, (2) hitung neraca tiap simpang, (3) pastikan tidak ada ruas paralel yang mengangkut arus berlawanan arah secara bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada hasil 2.100 kend/jam di Bab 10A: Simpul U menerima 1.200 dan mengirim 800 (ke t) + 400 (ke V) = 1.200. Simpul V menerima 900 + 400 = 1.300 dan mengirim 1.300 ke t (sisa 100 di V-&gt;t).<br><strong>Latihan:</strong> Pada simpang V, berapa persen kapasitas ruas (V,t) yang terpakai? <strong>Kunci:</strong> (1.300 / 1.400) x 100% = 92,9%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kapasitas belok kiri/kanan terpisah pada lampu lalu lintas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan audit simpul Bab 2D dalam evaluasi rekayasa lalu lintas. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kapasitas jalan (V,t) pasti penuh 100% tanpa memeriksa pasokan kendaraan dari s-&gt;V dan U-&gt;V.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan titik macet utama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan potongan minimum untuk mengidentifikasi ruas jalan mana yang menjadi penyebab utama kemacetan koridor.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi himpunan ruas jalan dalam potongan minimum.</li><li>Evaluasi dampak penutupan satu lajur akibat kecelakaan atau pekerjaan jalan.</li><li>Prioritas pelebaran ruas jalan untuk efek pengurangan macet maksimum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika arus maksimum dibatasi oleh potongan minimum (S*, T*), maka setiap pelebaran di luar busur S*-&gt;T* tidak menambah daya tampung koridor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) ekstrak himpunan S* dari graf sisa, (2) daftar seluruh ruas S*-&gt;T*, (3) uji usulan pelebaran jalan terhadap himpunan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada Bab 10A (2.100 kend/jam), S*={s} dengan ruas (s,U)=1200 dan (s,V)=900. Pelebaran ruas (V,t) dari 1400 ke 2000 tidak menambah arus total; pelebaran (s,V) sebesar 100 langsung menaikkan arus maksimum menjadi 2.200.<br><strong>Latihan:</strong> Jika (V,t) dipersempit jadi 1.000 (kasus latihan 10A), potongan minimum berpindah ke mana? <strong>Kunci:</strong> Berpindah ke S*={s,U,V}, T*={t}: c(U,t)+c(V,t)=800+1000=1.800 (tepat sama dengan |f*|).</p>
  <h4>Batas Cakupan</h4><p>Belum memodelkan paradoks Braess (efek pilihan rute individu pengemudi).</p>
  <h4>Keterkaitan</h4><p>Menerapkan interpretasi potongan minimum Bab 6D pada transportasi perkotaan. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan kebijakan yang umum ialah melebarkan jalan akhir di dekat tujuan padahal sumbatan berada di jalan akses awal keluar sumber s.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil skenario pengalihan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perbandingan terstruktur antara kondisi lalu lintas normal dan kondisi pengalihan arus akibat penutupan ruas.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel perbandingan skenario: Ruas, Normal, Pengalihan, Perubahan (+/-).</li><li>Pencatatan persentase penurunan daya tampung koridor.</li><li>Rekomendasi ruas alternatif untuk menyerap arus limpahan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penurunan daya tampung dihitung dengan Persentase Turun = ((|f_normal| - |f_alihan|) / |f_normal|) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencatatan: (1) selesaikan aliran maksimum kondisi normal, (2) ubah kapasitas ruas tertutup menjadi 0 lalu hitung ulang |f_alihan|, (3) sajikan selisih dan persentase penurunan dalam satu tabel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika ruas (U,V)=400 ditutup total pada jaringan Bab 10A: aliran menjadi s-&gt;U-&gt;t = 800 dan s-&gt;V-&gt;t = 900, total 1.700 kend/jam. Penurunan = (2.100 - 1.700) / 2.100 = 19,0%.<br><strong>Latihan:</strong> Hitung penurunan persen jika (V,t) hanya turun dari 1.400 ke 1.000 (|f|=1.800). <strong>Kunci:</strong> (2.100 - 1.800) / 2.100 = 14,3%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung waktu tempuh rata-rata kendaraan (hanya daya tampung arus).</p>
  <h4>Keterkaitan</h4><p>Menyediakan format dokumentasi komparatif skenario untuk Bab 15 dan 18. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan persentase penurunan tanpa mencantumkan angka absolut kendaraan/jam dapat menyembunyikan besarnya antrean yang muncul.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menambah kapasitas jalur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tambahan arus maksimum yang diperoleh saat beberapa opsi pelebaran ruas jalan diusulkan dengan anggaran terbatas.</p>
  <h4>Poin bahasan</h4><ul><li>Evaluasi marginal setiap usulan penambahan kapasitas ruas.</li><li>Perbandingan efektivitas penambahan kapasitas pada busur di dalam vs di luar potongan minimum.</li><li>Pengecekan pergeseran potongan minimum setelah kapasitas diperbesar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Efek marginal satu ruas e sebesar +k adalah delta |f*| = |f*(c + k*1_e)| - |f*(c)|, dengan batas atas delta |f*| &lt;= k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) uji opsi A (+300 di ruas pertama), (2) uji opsi B (+300 di ruas kedua), (3) hitung |f*| baru masing-masing, (4) pilih opsi dengan kenaikan |f*| terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf Bab 10A dengan (V,t)=1.000 (|f*|=1.800): Opsi A menambah +300 pada (s,V) -&gt; |f*| tetap 1.800 karena (V,t) tetap jenuh 1.000. Opsi B menambah +300 pada (U,t) -&gt; |f*| naik menjadi 2.100 (s-&gt;U-&gt;t=1100, s-&gt;U-&gt;V-&gt;t=100, s-&gt;V-&gt;t=900).<br><strong>Latihan:</strong> Bila dana cukup untuk menambah +300 pada (V,t) saja, berapa |f*|? <strong>Kunci:</strong> Naik menjadi 2.100 kend/jam karena s-&gt;U-&gt;V-&gt;t naik dari 100 ke 400.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas pemrograman bilangan bulat untuk pemilihan kombinasi ruas dengan biaya berbeda.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sensitivitas potongan minimum Bab 6D pada latihan terhitung. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Pembaca sering mengira menambah +300 pada ruas potongan minimum selalu menaikkan |f*| penuh sebesar +300, padahal bisa terhenti di potongan minimum kedua yang lebih kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel langkah aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan format tabel pelacakan iterasi Ford-Fulkerson / Edmonds-Karp agar setiap langkah penambahan aliran, pembaruan residual, dan pembuktian potongan dapat diaudit tanpa salah hitung.</p>
  <details>
  <summary><h3>A. Kolom langkah dan jalur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kolom identitas iterasi, jalur penambah pada graf residual, serta penandaan busur maju atau balik.</p>
  <h4>Poin bahasan</h4><ul><li>Kolom wajib: No. Langkah, Jalur Penambah P, Jenis Busur (Maju/Balik), Nilai Bottleneck delta.</li><li>Notasi tanda (+) untuk busur maju dan (-) untuk busur balik pada jalur.</li><li>Pencatatan metode pemilihan jalur (misalnya BFS).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris iterasi mencatat pasangan (i, P_i, delta_i) dengan delta_i = min_{e in P_i} c_f(e) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain: (1) buat kolom Langkah dimulai dari 0 (inisialisasi), (2) tulis jalur lengkap dari s hingga t memakai panah -&gt;, (3) tandai busur balik dengan label (balik) agar jelas arah pengurangannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Langkah 1 | s -&gt; a -&gt; b -&gt; t | semua maju | delta = 4. Langkah 2 | s -&gt; b -&gt; a (balik) -&gt; t | (b,a) balik | delta = 2.<br><strong>Latihan:</strong> Mengapa menuliskan label “(balik)” pada busur (b,a) sangat penting? <strong>Kunci:</strong> Agar saat memperbarui aliran asli, nilai f(a,b) dikurangi 2, bukan ditambah 2.</p>
  <h4>Batas Cakupan</h4><p>Tabel dirancang untuk pelacakan manual pada graf kecil-menengah (hingga 10 simpul).</p>
  <h4>Keterkaitan</h4><p>Membakukan catatan iterasi dari algoritma Bab 7 dan 8. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Tidak menuliskan simpul perantara secara berurutan pada kolom jalur membuat proses pelacakan pembaruan kapasitas mudah melompati satu busur.</p>
  </details>
  <details>
  <summary><h3>B. Kolom nilai aliran kumulatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan kolom nilai aliran sebelum, tambahan delta, dan nilai aliran kumulatif sesudah setiap iterasi.</p>
  <h4>Poin bahasan</h4><ul><li>Invarian penjumlahan: |f|_sesudah = |f|_sebelum + delta.</li><li>Pencocokan silang kolom kumulatif dengan total aliran keluar s di akhir baris.</li><li>Pemantauan tren kenaikan dan deteksi dini konvergensi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai aliran kumulatif pada baris ke-i memenuhi |f_i| = sum_{j=1}^{i} delta_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengisian: (1) mulai |f_0| = 0, (2) pada tiap baris tambahkan delta_i ke |f_{i-1}|, (3) di baris akhir tuliskan jumlah seluruh kolom delta untuk verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Baris 1: delta=7, |f|=7. Baris 2: delta=6, |f|=13. Baris 3: delta=2, |f|=15. Cek jumlah delta: 7+6+2 = 15 (cocok).<br><strong>Latihan:</strong> Jika baris 1-4 mencatat delta: 5, 3, 4, 2, berapa |f_4|? <strong>Kunci:</strong> 5 + 3 + 4 + 2 = 14.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tabel pelacakan untuk algoritma Push-Relabel berbasis tinggi simpul.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kolom langkah Bab 11A dengan pengendalian angka kumulatif. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah lupa menambahkan delta ke total kumulatif saat terjadi pembatalan busur balik (mengira pembatalan mengurangi |f|, padahal tetap menaikkan |f| sebesar +delta).</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian tabel lengkap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi satu tabel iterasi lengkap dari kondisi awal nol sampai terminasi beserta daftar busur yang diperbarui.</p>
  <h4>Poin bahasan</h4><ul><li>Integrasi kolom iterasi, jalur, delta, pembaruan busur, dan |f| kumulatif.</li><li>Pencatatan kondisi akhir graf residual (tidak ada jalur tersisa).</li><li>Lampiran baris sertifikat potongan minimum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Graf G6: s-&gt;a(8), s-&gt;b(7), a-&gt;b(3), a-&gt;t(5), b-&gt;t(9). Iterasi BFS: P1 = s-&gt;a-&gt;t (5), P2 = s-&gt;b-&gt;t (7), P3 = s-&gt;a-&gt;b-&gt;t (2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengisian: (1) tulis kondisi awal 0 pada seluruh busur, (2) isi P1..P3 satu per satu, (3) cantumkan baris akhir “Selesai: S={s,a}, T={b,t}, c(S,T)=14”.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong><br>0 | Init | - | |f|=0<br>1 | s-&gt;a-&gt;t | delta=5 | (s,a)=5/8, (a,t)=5/5 | |f|=5<br>2 | s-&gt;b-&gt;t | delta=7 | (s,b)=7/7, (b,t)=7/9 | |f|=12<br>3 | s-&gt;a-&gt;b-&gt;t | delta=2 | (s,a)=7/8, (a,b)=2/3, (b,t)=9/9 | |f|=14<br>4 | Berhenti | S={s,a,b}, T={t} | c(S,T)=5+9=14 | |f*|=14.<br><strong>Latihan:</strong> Mengapa himpunan S akhir berisi {s,a,b} bukan {s,a}? <strong>Kunci:</strong> Karena (s,a)=7/8 (sisa 1) dan (a,b)=2/3 (sisa 1), sehingga b masih terjangkau dari s lewat a.</p>
  <h4>Batas Cakupan</h4><p>Hanya mempraktikkan satu graf penuh untuk kejelasan format tabel.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh baku pengisian tabel untuk latihan di Bab 13, 14, dan studi kasus Bab 18. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan penelusuran S tanpa memeriksa busur (a,b) akan membuat penulis salah mencatat potongan minimum {s,a} dengan kapasitas 7+3+5=15 != 14.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa konsistensi tabel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa audit pada tabel iterasi yang sudah terisi untuk menangkap kesalahan pembaruan angka sejak dini.</p>
  <h4>Poin bahasan</h4><ul><li>Tiga cek wajib: (1) sum delta = |f| akhir, (2) f(u,v) &lt;= c(u,v) di setiap baris, (3) |f| akhir = c(S*, T*).</li><li>Deteksi baris yang melompati pembaruan salah satu busur.</li><li>Verifikasi bahwa busur jenuh tidak muncul lagi sebagai busur maju pada baris sesudahnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel dinyatakan bebas cacat apabila memenuhi: |f_akhir| = sum delta_i = sum f(s,.) - sum f(.,s) = c(S*, T*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) jumlahkan kolom delta secara vertikal, (2) cocokkan dengan nilai keluar s di kolom pembaruan terakhir, (3) cocokkan dengan kapasitas potongan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada tabel Bab 11C: sum delta = 5+7+2 = 14; keluar s akhir = f(s,a)+f(s,b) = 7+7 = 14; masuk t akhir = 5+9 = 14; c({s,a,b},{t}) = 5+9 = 14. Semua cocok.<br><strong>Latihan:</strong> Bila ditemukan baris ke-3 memakai delta=3 pada graf Bab 11C, busur mana yang langsung melanggar kapasitas? <strong>Kunci:</strong> (b,t) menjadi 7+3=10 &gt; 9 (melanggar kapasitas).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi aritmatika tabel iterasi manual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11C ke pencegahan kesalahan Bab 12. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Melakukan koreksi di baris akhir tanpa memperbaiki nilai sisa kapasitas di baris sebelumnya menyebabkan kesalahan merambat.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kapasitas pada setiap baris</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kolom bantu sisa kapasitas c_f untuk busur kritis agar pembacaan bottleneck tidak pernah salah.</p>
  <h4>Poin bahasan</h4><ul><li>Penulisan status c_f = c - f dalam tanda kurung di sebelah label f/c.</li><li>Penyorotan otomatis busur yang baru saja mencapai sisa 0.</li><li>Pemanfaatan catatan c_f untuk mempercepat penulisan baris berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap pembaruan baris memastikan c_f(u,v) &gt;= 0 untuk semua (u,v) di E dan c_f(v,u) = f(u,v) &gt;= 0 untuk busur balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bantu: (1) tulis sisa kapasitas tiap busur tepat di akhir baris iterasi, (2) coret atau beri tanda [J] untuk busur yang sisa majunya 0, (3) ambil delta langsung dari angka minimum di kolom bantu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Sesudah Iterasi 2 Bab 11C: (s,a) sisa 3, (s,b) [J], (a,b) sisa 3, (a,t) [J], (b,t) sisa 2. Maka pada Iterasi 3 jelas terlihat jalur s-&gt;a-&gt;b-&gt;t dibatasi oleh min(3,3,2)=2.<br><strong>Latihan:</strong> Sesudah Iterasi 3, busur mana saja yang berstatus [J]? <strong>Kunci:</strong> (s,b), (a,t), dan (b,t).</p>
  <h4>Batas Cakupan</h4><p>Tidak mensyaratkan penulisan ulang seluruh matriks ketetanggaan pada setiap baris.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan pencatatan iterasi sebelum masuk ke katalog kesalahan umum Bab 12. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sisa kapasitas secara mental di tengah iterasi panjang sering memicu kesalahan pengurangan pada busur yang dipakai ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkatalogkan kesalahan paling sering dalam penyelesaian masalah aliran jaringan beserta contoh penyanggah konkret dan prosedur perbaikannya.</p>
  <details>
  <summary><h3>A. Melebihi kapasitas sisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dan memperbaiki kesalahan pembaruan aliran yang melanggar batas kapasitas c(u,v) atau menghasilkan aliran negatif.</p>
  <h4>Poin bahasan</h4><ul><li>Penyebab utama: lupa mengurangi aliran sebelumnya saat menghitung sisa kapasitas.</li><li>Kasus salah mengambil delta dari kapasitas awal c bukan sisa kapasitas c - f.</li><li>Dampak domino terhadap seluruh simpul setelahnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pelanggaran terjadi setiap kali f_lama(u,v) + delta &gt; c(u,v), atau pada busur balik saat f_lama(u,v) - delta &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbaikan: (1) identifikasi iterasi pertama tempat f &gt; c, (2) hitung ulang delta menggunakan c_f = c - f yang aktual, (3) perbarui ulang seluruh baris iterasi setelahnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Busur (a,t) memiliki c=10 dan sudah membawa f=6. Jika seorang siswa memilih jalur melewati (a,t) dan mengambil delta=5 (salah karena mengira sisa masih &gt;=5), hasilnya 11/10 (melanggar). Perbaikan: delta dibatasi c_f(a,t)=4.<br><strong>Latihan:</strong> Mengapa delta pada busur balik (b,a) dengan f(a,b)=3 tidak boleh 4? <strong>Kunci:</strong> Menghasilkan f(a,b)=-1, melanggar syarat non-negatif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan kapasitas numerik pada metode manual.</p>
  <h4>Keterkaitan</h4><p>Merangkum kesalahan terkait Bab 2A dan 11E. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan paling halus muncul ketika siswa lupa bahwa kapasitas dua arah (u,v) dan (v,u) harus diperiksa secara terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Melupakan kekekalan aliran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan penambahan nilai aliran yang tidak seragam sepanjang jalur sehingga melanggar neraca simpul perantara.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus memotong aliran di tengah jalur tanpa meneruskannya sampai sink t.</li><li>Kasus menjumlahkan busur masuk tanpa mengurangi atau menyesuaikan busur keluar.</li><li>Penggunaan audit selisih ex(u) untuk menemukan lokasi kebocoran angka.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kekekalan rusak bila ditemukan satu simpul u selain s, t dengan ex(u) = sum f(v,u) - sum f(u,v) != 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah deteksi dan koreksi: (1) hitung nilai |f| di s dan di t, (2) jika berbeda, hitung ex(u) pada setiap simpul tengah, (3) lacak jalur iterasi mana yang hanya ter-update sebagian pada simpul dengan ex(u) != 0.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Aliran pada s-&gt;a=6, a-&gt;b=4, a-&gt;t=2, b-&gt;t=3. Cek simpul b: masuk 4, keluar 3 (ex(b)=+1). Keluar s = 6 sedangkan masuk t = 5.<br><strong>Latihan:</strong> Jika kapasitas (b,t) adalah 5, bagaimana memperbaiki kesalahan tersebut? <strong>Kunci:</strong> Naikkan f(b,t) dari 3 menjadi 4 sehingga ex(b)=0 dan |f|=6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelanggaran kekekalan akibat pemodelan jaringan yang memang memiliki kebocoran fisik.</p>
  <h4>Keterkaitan</h4><p>Merangkum kesalahan terkait Bab 2B dan 2D. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Siswa sering memperbarui hanya s dan t saat terburu-buru, melewatkan satu busur penghubung di tengah.</p>
  </details>
  <details>
  <summary><h3>C. Salah menghitung potongan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kesalahan klasik dalam menghitung kapasitas potongan c(S,T), terutama ikut memasukkan busur balik T-&gt;S.</p>
  <h4>Poin bahasan</h4><ul><li>Kekeliruan memasukkan busur arah balik (dari T ke S) ke c(S,T).</li><li>Kekeliruan memasukkan busur internal di dalam S atau di dalam T.</li><li>Kekeliruan menyamakan c(S,T) dengan f(S,T) ketika busur lintas belum jenuh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas potongan hanya menjumlahkan c(u,v) dengan (u in S dan v in T). Busur (v,u) dengan (v in T dan u in S) TIDAK dihitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) beri warna atau tanda panah tebal pada garis batas pemisah S dan T, (2) cek satu per satu: hanya busur yang panahnya menusuk dari sisi S ke sisi T yang dijumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> S={s,b}, T={a,t}, busur (s,a)=6, (b,t)=5, (a,b)=4. Kesalahan siswa: menghitung 6+5+4=15. Koreksi: busur (a,b) mengarah dari T ke S sehingga harus dibuang; c(S,T) = 6 + 5 = 11.<br><strong>Latihan:</strong> Pada potongan yang sama, apakah busur (s,b)=8 ikut dihitung dalam c(S,T)? <strong>Kunci:</strong> Tidak, karena s dan b sama-sama berada di dalam himpunan S.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada potongan s-t berarah sesuai definisi Bab 5B.</p>
  <h4>Keterkaitan</h4><p>Merangkum kesalahan paling umum dari Bab 5 dan Bab 6. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Pada graf yang digambar padat, panah busur silang sering terbaca terbalik arah sehingga c(S,T) melambung palsu.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki kesalahan iterasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur mundur (rollback) sistematis untuk memulihkan tabel aliran yang sudah telanjur mengandung kesalahan.</p>
  <h4>Poin bahasan</h4><ul><li>Mengidentifikasi titik cabang kesalahan (baris iterasi paling awal yang salah).</li><li>Mempertahankan baris sebelumnya yang masih valid dan membuang baris sesudahnya.</li><li>Melakukan verifikasi ulang syarat sah dan dualitas lemah pasca-perbaikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap perbaikan iterasi harus kembali menghasilkan pasangan (f_valid, G_f) yang memenuhi kapasitas, kekekalan, dan |f_valid| &lt;= c(S,T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah rollback: (1) periksa tabel dari baris 1 ke bawah untuk mencari baris pertama yang gagal uji kapasitas atau kekekalan, (2) kembalikan kondisi graf ke baris valid terakhir, (3) ulangi pemilihan jalur BFS dari titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Baris 1 (delta=5) dan baris 2 (delta=4) sah (|f|=9), tetapi baris 3 melanggar kapasitas. Lakukan rollback ke |f|=9, hitung ulang c_f aktual, lalu cari jalur baru yang benar (misalnya delta=2 sehingga |f|=11).<br><strong>Latihan:</strong> Mengapa lebih aman rollback ke baris valid terakhir daripada menambal angka satu busur di baris akhir? <strong>Kunci:</strong> Karena satu kesalahan kapasitas biasanya telah memengaruhi nilai sisa kapasitas dan pilihan jalur di beberapa baris berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Prosedur difokuskan pada pemulihan perhitungan manual di lembar kerja.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketahanan analitis sebelum mengerjakan paket latihan terpadu di Bab 13 dan 14. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menghapus busur bermasalah tanpa menghitung ulang |f| kumulatif sering meninggalkan selisih tersembunyi antara total delta dan aliran keluar s.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat verifikasi akhir bebas cacat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup setiap perbaikan kesalahan dengan catatan audit singkat yang membuktikan bahwa versi perbaikan sudah lolos seluruh uji.</p>
  <h4>Poin bahasan</h4><ul><li>Pencantuman tiga cek: kapasitas sah, kekekalan sah, dan kesamaan |f*| = c(S*, T*).</li><li>Ringkasan singkat kesalahan awal dan koreksi yang dilakukan.</li><li>Pencegahan terulangnya kesalahan serupa pada soal berikutnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Catatan verifikasi menyatakan: Kapasitas OK (semua 0 &lt;= f &lt;= c), Kekekalan OK (semua ex(u)=0 kecuali s dan t), Dualitas OK (|f*| = c(S*,T*)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: (1) beri tanda cek pada tiap syarat, (2) tuliskan nilai akhir |f*| dan potongan minimumnya, (3) catat satu baris pelajaran utama dari kesalahan yang diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Koreksi Bab 12C: busur (a,b)=4 dibuang dari c(S,T) karena mengarah T-&gt;S. Hasil baru c(S,T)=11 = |f*|=11. Kapasitas OK, Kekekalan OK, Dualitas OK.<br><strong>Latihan:</strong> Lengkapi cek akhir bila |f*|=12 dan c(S*,T*)=14. <strong>Kunci:</strong> Dualitas belum cocok (selisih 2); perlu periksa apakah ada jalur sisa di G_f atau potongan yang lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku sebagai lembar kendali mutu internal pengerjaan soal.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup standar bagi seluruh rangkaian latihan Bab 13-14. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan cek dualitas membuat kesalahan kecil pada potongan minimum tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan aliran sah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan berjenjang untuk menguji pemahaman syarat aliran sah, mulai dari graf kecil, graf sedang berbusur silang, hingga kasus campuran dengan busur balik.</p>
  <details>
  <summary><h3>A. Soal kecil identifikasi aliran sah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keabsahan konfigurasi aliran pada tiga graf kecil empat simpul dengan cepat dan akurat.</p>
  <h4>Poin bahasan</h4><ul><li>Pengujian kendala kapasitas non-negatif pada setiap busur.</li><li>Pengujian keseimbangan di simpul tengah.</li><li>Identifikasi jenis pelanggaran bila tidak sah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kedua syarat inti: 0 &lt;= f(u,v) &lt;= c(u,v) dan sum f(v,u) = sum f(u,v) untuk u selain s, t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) cek angka negatif, (2) cek f &lt;= c, (3) cek masuk = keluar di setiap simpul tengah, (4) tulis kesimpulan SAH atau TIDAK SAH beserta alasannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf s-&gt;a(5), s-&gt;b(4), a-&gt;t(5), b-&gt;t(4). Uji f: s-&gt;a=4, s-&gt;b=3, a-&gt;t=4, b-&gt;t=3. Semua f&lt;=c, a: 4=4, b: 3=3. Status: SAH, |f|=7.<br><strong>Latihan:</strong> Pada graf yang sama, uji f: s-&gt;a=6, s-&gt;b=2, a-&gt;t=6, b-&gt;t=2. <strong>Kunci:</strong> TIDAK SAH karena busur (s,a) dan (a,t) bernilai 6 &gt; 5.</p>
  <h4>Batas Cakupan</h4><p>Tingkat kesulitan terbatas pada jaringan 4 simpul tanpa busur silang.</p>
  <h4>Keterkaitan</h4><p>Melatih ulang teori Bab 2A-2B dalam format evaluasi mandiri. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyatakan SAH hanya karena total keluar s sama dengan total masuk t tanpa mengecek kapasitas satu per satu busur.</p>
  </details>
  <details>
  <summary><h3>B. Soal sedang graf berbusur silang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji keabsahan aliran pada jaringan lima simpul yang memuat busur silang antar simpul tengah.</p>
  <h4>Poin bahasan</h4><ul><li>Audit aliran pada graf 5 simpul {s, a, b, c, t}.</li><li>Perhitungan tabel masuk-keluar untuk tiga simpul perantara sekaligus.</li><li>Menghitung nilai aliran bersih |f| bila konfigurasi terbukti sah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Graf L1: s-&gt;a(9), s-&gt;b(6), a-&gt;b(3), a-&gt;c(5), b-&gt;c(4), b-&gt;t(5), c-&gt;t(10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) buat tabel kapasitas vs aliran untuk 7 busur, (2) buat tabel neraca untuk a, b, c, (3) verifikasi keluar s = masuk t.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Uji f pada L1: (s,a)=8, (s,b)=5, (a,b)=3, (a,c)=5, (b,c)=4, (b,t)=4, (c,t)=9. Kapasitas semua sah. Simpul a: 8=3+5. Simpul b: 5+3=4+4. Simpul c: 5+4=9. Keluar s=13, masuk t=13. Status: SAH, |f|=13.<br><strong>Latihan:</strong> Jika (b,t) dinaikkan menjadi 5 dan (b,c) diturunkan menjadi 3, bagaimana (c,t) harus disesuaikan? <strong>Kunci:</strong> (c,t) harus turun menjadi 5+3=8 agar kekekalan di c terpenuhi; |f| tetap 13.</p>
  <h4>Batas Cakupan</h4><p>Belum meminta pencarian aliran maksimum, hanya verifikasi aliran sah.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kompleksitas dari Bab 13A menuju soal campuran Bab 13C. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Pada simpul b yang memiliki 2 busur masuk dan 2 busur keluar, pembaca kerap salah menjumlahkan salah satu busur silang.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran dengan busur balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi aliran sah yang melibatkan siklus aliran antar simpul tengah atau busur balik menuju sumber.</p>
  <h4>Poin bahasan</h4><ul><li>Pemeriksaan dampak aliran sirkular terhadap syarat sah dan nilai |f|.</li><li>Pembersihan aliran siklus tak berguna tanpa mengubah |f|.</li><li>Verifikasi keseimbangan tanda bersih di s dan t.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sebuah siklus berarah C dengan aliran minimum m &gt; 0 dapat dikurangi sebesar m pada tiap busurnya tanpa melanggar kekekalan ataupun mengubah |f|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) cek kapasitas dan kekekalan seluruh busur termasuk busur balik, (2) hitung |f| = keluar s - masuk s, (3) cari siklus aliran penuh dan sederhanakan bila diminta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf memiliki busur (s,a)=10, (a,b)=6, (b,a)=4, (b,t)=10. Aliran: f(s,a)=7, f(a,b)=5, f(b,a)=2, f(b,t)=7? Cek a: masuk 7+2=9, keluar 5 (tidak sah!). Perbaikan: f(a,b)=9 (melanggar c=6). Jika f(a,b)=6 dan f(b,a)=2, maka f(s,a)=4, f(b,t)=4 (sah, |f|=4).<br><strong>Latihan:</strong> Sederhanakan f(a,b)=6 dan f(b,a)=2 pada solusi sah tersebut! <strong>Kunci:</strong> Kurangi keduanya sebesar 2: f'(a,b)=4, f'(b,a)=0; nilai |f| tetap 4.</p>
  <h4>Batas Cakupan</h4><p>Kasus dibatasi pada satu siklus dua-busur agar fokus pada inti kekekalan.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman Bab 2E dan Bab 3C secara terpadu. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan busur balik (b,a) ke kolom “masuk” simpul a saat memeriksa kekekalan.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan sistematis soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kunci pembahasan terstruktur untuk setiap variasi soal aliran sah di Bab 13A-13C.</p>
  <h4>Poin bahasan</h4><ul><li>Pola penulisan pembahasan: (1) Tabel cek kapasitas, (2) Tabel neraca simpul, (3) Perhitungan |f|, (4) Putusan akhir.</li><li>Penjelasan mengapa suatu pelanggaran membuat aliran tidak sah.</li><li>Tips perbaikan cepat untuk mengubah aliran tidak sah menjadi sah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kunci jawaban harus dapat diverifikasi ulang oleh pembaca tanpa menebak langkah yang dilewati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan pembahasan: (1) sajikan angka asli dan angka batas secara berdampingan, (2) soroti baris yang melanggar dengan kalimat singkat, (3) beri satu contoh penyesuaian yang sah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pembahasan uji L1 modifikasi: s-&gt;a=9, s-&gt;b=6, a-&gt;b=3, a-&gt;c=6 (GAGAL: 6&gt;5). Perbaikan: kurangi (s,a) ke 8 dan (a,c) ke 5 sehingga seluruh syarat terpenuhi dengan |f|=14.<br><strong>Latihan:</strong> Periksa perbaikan tersebut di simpul c bila (b,c)=4 dan (c,t)=9! <strong>Kunci:</strong> Masuk c = 5+4=9, keluar c = 9 (SAH).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas soal menjadi optimasi biaya minimum.</p>
  <h4>Keterkaitan</h4><p>Memberi umpan balik analitis sebelum siswa melakukan latihan mandiri lanjutan di Bab 13E. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan hanya label “Salah” tanpa menunjuk simpul atau busur spesifik tidak membantu pembaca memperbaiki kesalahan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menambah aliran dari kondisi sah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengembangkan aliran sah yang telah diverifikasi pada graf sedang hingga mencapai nilai lebih besar.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi jalur maju tersisa dari kondisi aliran sah (bukan dari nol).</li><li>Pembaruan nilai f tanpa merusak kekekalan yang sudah sah.</li><li>Verifikasi akhir apakah |f| sudah optimum atau masih bisa ditambah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Mulai dari aliran sah f_0 dengan |f_0| &gt; 0, tambahkan aliran sepanjang jalur P di G_f sebesar delta &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) gunakan hasil sah L1 (|f|=13) pada Bab 13B, (2) cari sisa kapasitas tiap busur, (3) temukan jalur residual s-&gt;t dan tambahkan delta.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada L1 Bab 13B (|f|=13): sisa (s,a)=1, (s,b)=1, (a,b)=0, (a,c)=0, (b,c)=0, (b,t)=1, (c,t)=1. Jalur s-&gt;b-&gt;t memiliki delta=1. Nilai baru: f(s,b)=6, f(b,t)=5, total |f|=14.<br><strong>Latihan:</strong> Setelah |f|=14, buktikan aliran tersebut maksimum dengan mencari potongan minimum! <strong>Kunci:</strong> Dari s hanya a yang terjangkau (sisa 1). Busur keluar dari S={s,a} adalah (s,b)=6, (a,b)=3, (a,c)=5; total c(S,T) = 6+3+5 = 14 = |f*|.</p>
  <h4>Batas Cakupan</h4><p>Hanya melanjutkan satu langkah penambahan aliran dari kondisi sah menuju maksimum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan latihan aliran sah Bab 13 ke latihan potongan Bab 14. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum saat memeriksa potongan akhir adalah mengira (b,t)=5 harus ikut dihitung dalam S={s,a}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan potongan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan membentuk partisi potongan s-t, menghitung kapasitasnya secara cermat, menemukan potongan minimum, dan menggunakannya untuk membuktikan aliran maksimum.</p>
  <details>
  <summary><h3>A. Soal kecil kapasitas potongan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas seluruh potongan s-t pada jaringan empat simpul untuk mengasah ketelitian arah busur.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi semua kombinasi (S, T) dengan s in S dan t in T.</li><li>Pemilahan busur S-&gt;T dari busur T-&gt;S dan busur internal.</li><li>Penentuan potongan minimum dari hasil daftar lengkap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>c(S, T) = sum_{u in S, v in T} c(u,v) untuk seluruh busur berarah dari S ke T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tulis keempat partisi graf 4 simpul, (2) daftar busur lintas maju tiap partisi, (3) jumlahkan kapasitasnya, (4) lingkari kapasitas terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf P1: s-&gt;x(7), s-&gt;y(6), x-&gt;y(2), y-&gt;x(4), x-&gt;t(5), y-&gt;t(8).<br>S={s}: 7+6=13.<br>S={s,x}: 6+2+5=13.<br>S={s,y}: 7+4+8=19.<br>S={s,x,y}: 5+8=13.<br>Minimum c=13 (ada tiga potongan minimum berbeda).<br><strong>Latihan:</strong> Bila busur (x,t) diperbesar jadi 9, mana saja yang masih menjadi potongan minimum? <strong>Kunci:</strong> Hanya S={s} dengan c=13 (S={s,x} menjadi 17, S={s,x,y} menjadi 17).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada graf 4 simpul untuk penguasaan dasar tanpa bantuan algoritma.</p>
  <h4>Keterkaitan</h4><p>Melatih ulang definisi Bab 5A-5B secara intensif. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan busur balik (y,x)=4 saat menghitung S={s,y} atau justru memasukkannya saat menghitung S={s,x}.</p>
  </details>
  <details>
  <summary><h3>B. Soal sedang potongan graf lima simpul</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan potongan minimum pada graf lima simpul tanpa melakukan enumerasi penuh seluruh 8 partisi secara acak.</p>
  <h4>Poin bahasan</h4><ul><li>Penerapan pendekatan aliran maksimum lalu ekstraksi himpunan S dari graf residual.</li><li>Verifikasi bahwa busur lintas S-&gt;T seluruhnya jenuh.</li><li>Pengecekan kapasitas potongan pembanding lainnya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada graf 5 simpul, terdapat 2^{5-2} = 8 potongan s-t yang mungkin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah efisien: (1) cari aliran maksimum lebih dulu dengan Ford-Fulkerson, (2) jalankan BFS dari s pada graf sisa G_f untuk mendapatkan S*, (3) hitung c(S*, T*) dan pastikan sama dengan |f*|.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf P2: s-&gt;a(10), s-&gt;b(4), a-&gt;c(6), b-&gt;c(3), a-&gt;t(2), c-&gt;t(12). Aliran: s-&gt;a-&gt;t=2, s-&gt;a-&gt;c-&gt;t=6, s-&gt;b-&gt;c-&gt;t=3 (|f|=11). Dari s di G_f: a terjangkau (sisa 2), b terjangkau (sisa 1). Dari {a,b}, semua keluar ke c dan t jenuh. Jadi S*={s,a,b}, T*={c,t}. c(S*,T*)=c(a,c)+c(a,t)+c(b,c)=6+2+3=11=|f*|.<br><strong>Latihan:</strong> Berapa kapasitas potongan S={s,a,b,c}, T={t}? <strong>Kunci:</strong> 2 + 12 = 14 (bukan potongan minimum).</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut enumerasi manual kedelapan potongan bila sudah dibuktikan lewat sertifikat aliran.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ekstraksi Bab 6B dengan soal berukuran sedang. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Membaca potongan minimum hanya dari S={s} atau T={t} pada graf P2 akan memberikan nilai keliru (14).</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran banyak potongan minimum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan seluruh potongan minimum yang berbeda ketika sebuah jaringan memiliki lebih dari satu potongan bernilai sama.</p>
  <h4>Poin bahasan</h4><ul><li>Fakta bahwa potongan minimum tidak selalu tunggal meskipun nilainya unik.</li><li>Membedakan potongan minimum “paling dekat sumber” (S_min) dan “paling dekat sink” (S_max).</li><li>Implikasi adanya banyak potongan minimum terhadap strategi pelebaran kapasitas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila (S_1, T_1) dan (S_2, T_2) keduanya potongan minimum, maka (S_1 cap S_2, T_1 union T_2) dan (S_1 union S_2, T_1 cap T_2) juga merupakan potongan minimum (sifat submodular).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) cari potongan S_min dari simpul terjangkau dari s di G_f, (2) cari potongan T_min dari simpul yang masih bisa mencapai t di G_f (sehingga S_max = V \ T_min), (3) bandingkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf rantai seri: s-&gt;a(5), a-&gt;b(5), b-&gt;t(5). Ketiga potongan S={s}, S={s,a}, dan S={s,a,b} semuanya memiliki c=5. Di sini S_min={s} dan S_max={s,a,b}.<br><strong>Latihan:</strong> Pada rantai seri tersebut, jika Anda hanya menaikkan c(s,a) menjadi 8, berapa |f*| baru? <strong>Kunci:</strong> Tetap 5, karena potongan S={s,a} dan S={s,a,b} masih berkapasitas 5.</p>
  <h4>Batas Cakupan</h4><p>Sifat submodular dijelaskan secara operasional lewat contoh, tanpa bukti aljabar penuh.</p>
  <h4>Keterkaitan</h4><p>Menambah kedalaman analisis potongan di atas Bab 6D dan 14B. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan strategi desain ialah mengira menaikkan satu ruas pada salah satu potongan minimum otomatis meningkatkan aliran sistem.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan dan uji silang potongan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kembali jawaban potongan yang diberikan dengan mengonfirmasi arah setiap busur dan mencocokkannya ke aliran.</p>
  <h4>Poin bahasan</h4><ul><li>Verifikasi silang c(S,T) &gt;= |f| untuk setiap potongan kandidat.</li><li>Pengecekan busur ganda dan busur berlawanan arah di sekitar batas potongan.</li><li>Koreksi bila ditemukan busur yang keliru dihitung dua kali.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Satu busur (u,v) berkontribusi ke c(S,T) hanya jika indikator [u in S] * [v in T] = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) buat dua kolom S dan T, (2) tulis seluruh busur dan ganti u, v dengan huruf S atau T, (3) jumlahkan hanya baris berpola “S -&gt; T”.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf P2 (Bab 14B) dengan S*={s,a,b} dan T*={c,t}: (s,a)=S-&gt;S, (s,b)=S-&gt;S, (a,c)=S-&gt;T (6), (b,c)=S-&gt;T (3), (a,t)=S-&gt;T (2), (c,t)=T-&gt;T. Jumlah baris S-&gt;T = 6+3+2=11.<br><strong>Latihan:</strong> Pada metode substitusi S/T, apa arti baris berpola “T -&gt; S”? <strong>Kunci:</strong> Busur balik lintas potongan; diabaikan saat menghitung kapasitas c(S,T), tetapi dikurangkan saat menghitung aliran bersih f(S,T).</p>
  <h4>Batas Cakupan</h4><p>Metode tabel substitusi S/T difokuskan pada pengecekan manual agar bebas salah baca gambar.</p>
  <h4>Keterkaitan</h4><p>Menyediakan teknik audit potongan cepat untuk Bab 17 dan 18. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Menghitung busur dari gambar graf yang garisnya saling bersilangan tanpa tabel substitusi S/T sangat rentan salah arah.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kapasitas potongan dalam soal cerita</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan potongan minimum abstrak kembali menjadi himpunan jembatan, gerbang, atau pipa nyata yang membatasi sistem.</p>
  <h4>Poin bahasan</h4><ul><li>Interpretasi praktis himpunan S sebagai wilayah hulu dan T sebagai wilayah hilir.</li><li>Penerjemahan tiap busur S-&gt;T ke nama fasilitas fisik.</li><li>Penyusunan kalimat rekomendasi yang jelas bagi non-matematikawan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap busur e in E(S*, T*) mewakili satu fasilitas pembatas kritis yang bila ditambah kapasitasnya berpotensi memperbesar output sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah terjemahan: (1) daftar semua busur S*-&gt;T*, (2) ganti kode simpul dengan nama lokasi sebenarnya, (3) tuliskan kesimpulan total kapasitas kritis dan rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika S*={Gudang Utama, Depo A} dan T*={Depo B, Pasar Induk} dengan busur lintas Truk Depo A-&gt;Depo B (20 ton) dan Gudang-&gt;Depo B (15 ton), maka hambatan utama pengiriman menuju wilayah pasar adalah dua jalur menuju Depo B berkapasitas total 35 ton/hari.<br><strong>Latihan:</strong> Mengapa memperbesar jalur Gudang Utama-&gt;Depo A tidak akan menaikkan kiriman ke Pasar Induk? <strong>Kunci:</strong> Karena keduanya berada di sisi hulu S*, bukan lintas batas S*-&gt;T*.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemaknaan potongan minimum tanpa menghitung biaya investasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk pemodelan soal cerita penuh di Bab 15. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan jawaban akhir hanya berupa himpunan simbol {s,a} tanpa menjelaskan artinya dalam konteks soal cerita.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita distribusi barang</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih alur lengkap pemodelan soal cerita logistik dan distribusi barang dari teks deskriptif menjadi jaringan aliran, mencari aliran maksimum, dan menyajikan kesimpulan operasional.</p>
  <details>
  <summary><h3>A. Membaca data jalur distribusi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak informasi asal, tujuan, simpul transit, kapasitas angkut, dan satuan waktu dari deskripsi soal cerita.</p>
  <h4>Poin bahasan</h4><ul><li>Memilah informasi relevan (rute, arah, kapasitas) dari narasi tambahan.</li><li>Penyeragaman satuan (ton/hari, boks/jam, palet/shift).</li><li>Identifikasi rute dua arah yang harus dipecah menjadi dua busur berarah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap keterangan rute “dari lokasi u ke v maksimal K unit per satuan waktu” diterjemahkan menjadi busur berarah (u,v) dengan c(u,v) = K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi: (1) garis bawahi seluruh nama lokasi, (2) tandai asal tunggal s dan tujuan tunggal t, (3) tulis tabel daftar rute dan kapasitas, (4) samakan satuan waktu bila berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Soal: Pabrik P mengirim produk ke Gudang A (50 boks/jam) dan B (40 boks/jam). Antar A ke B tersedia kurir satu arah (15 boks/jam). Dari A ke Toko T maksimal 45 boks/jam dan dari B ke T maksimal 60 boks/jam.<br><strong>Latihan:</strong> Jika rute B ke T tertulis “1.200 boks/hari” dengan jam kerja 20 jam/hari, berapa kapasitas per jamnya? <strong>Kunci:</strong> 1.200 / 20 = 60 boks/jam.</p>
  <h4>Batas Cakupan</h4><p>Model hanya menampung satu jenis barang homogen (single-commodity flow).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang awal pemodelan logistik dari teori Bab 1-8. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan fatal ialah langsung memasukkan angka kapasitas harian bersama angka kapasitas per jam ke dalam graf yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun jaringan logistik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan mengodekan graf berarah dari tabel rute distribusi yang telah diekstrak, termasuk penanganan batas kapasitas gudang transit.</p>
  <h4>Poin bahasan</h4><ul><li>Penggambaran bersih simpul dari kiri (s) ke kanan (t) untuk meminimalkan perpotongan garis.</li><li>Teknik pemecahan simpul (vertex splitting) jika sebuah gudang transit memiliki batas kapasitas olah.</li><li>Penulisan label kapasitas pada seluruh busur.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bila gudang v hanya mampu memproses maksimum K_v unit/jam, pecah simpul v menjadi v_in dan v_out dengan busur internal (v_in, v_out) berkapasitas K_v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) tempatkan s di kiri dan t di kanan, (2) bagi simpul transit dalam kolom sesuai jarak dari s, (3) bila ada batas kapasitas simpul, lakukan vertex splitting sebelum menulis busur masuk/keluar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bila Gudang A pada Bab 15A hanya sanggup menyortir maksimum 40 boks/jam, pecah A menjadi A_in -&gt; A_out (c=40); busur masuk (P, A_in)=50, busur keluar (A_out, B)=15 dan (A_out, T)=45.<br><strong>Latihan:</strong> Dengan batas sortir Gudang A=40 tersebut, berapa kapasitas maksimum sistem P ke T? <strong>Kunci:</strong> Maksimum lewat A turun menjadi 40 (P-&gt;A_in-&gt;A_out-&gt;T = 40), lewat B tetap 40; total aliran maksimum = 80 boks/jam.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan teknik vertex splitting sederhana untuk satu gudang kendala.</p>
  <h4>Keterkaitan</h4><p>Memperkaya keterampilan pemodelan dengan teknik klasik jaringan aliran. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Lupa menerapkan vertex splitting menyebabkan kapasitas gudang transit terabaikan sehingga aliran terhitung lebih besar dari batas fisik.</p>
  </details>
  <details>
  <summary><h3>C. Mencari aliran distribusi maksimum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan jaringan distribusi yang telah dimodelkan menggunakan langkah Edmonds-Karp BFS hingga terbukti optimum.</p>
  <h4>Poin bahasan</h4><ul><li>Pelaksanaan iterasi BFS dengan tabel langkah standar Bab 11.</li><li>Pembaruan sisa kapasitas armada di tiap jalur.</li><li>Pembuktian keoptimalan dengan potongan minimum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Terapkan iterasi BFS dari sumber P ke tujuan T hingga tidak ada jalur tersisa pada graf residual G_f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) gunakan model dasar Bab 15A, (2) jalankan BFS: P-&gt;A-&gt;T, P-&gt;B-&gt;T, lalu P-&gt;A-&gt;B-&gt;T, (3) verifikasi dengan potongan minimum.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Model Bab 15A: P-&gt;A(50), P-&gt;B(40), A-&gt;B(15), A-&gt;T(45), B-&gt;T(60).<br>1. P-&gt;A-&gt;T: delta=45 (|f|=45).<br>2. P-&gt;B-&gt;T: delta=40 (|f|=85).<br>3. P-&gt;A-&gt;B-&gt;T: delta=min(5,15,20)=5 (|f|=90).<br>Potongan minimum S*={P}, T*={A,B,T}: c(S*,T*)=50+40=90=|f*|.<br><strong>Latihan:</strong> Bila jalur P-&gt;A-&gt;B-&gt;T tidak dipakai, berapa pengiriman yang hilang? <strong>Kunci:</strong> Kehilangan 5 boks/jam (hanya tercapai 85 boks/jam).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan biaya pengiriman per kilometer atau jadwal keberangkatan truk.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh prosedur Bab 7, 8, dan 11 pada masalah logistik nyata. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada angka 85 karena mengira rute P-&gt;A-&gt;T dan P-&gt;B-&gt;T yang sudah jenuh menutup seluruh peluang pengiriman.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan kecukupan armada</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kapasitas maksimum jaringan |f*| terhadap target permintaan pelanggan untuk menilai kecukupan sistem distribusi.</p>
  <h4>Poin bahasan</h4><ul><li>Klasifikasi status: mencukupi (|f*| &gt;= target) atau kurang (|f*| &lt; target).</li><li>Perhitungan defisit pengiriman (target - |f*|).</li><li>Penunjukan jalur leher botol sebagai lokasi penambahan armada.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Defisit pengiriman adalah D = max(0, Target - |f*|). Bila D &gt; 0, diperlukan penambahan kapasitas sekurang-kurangnya D pada potongan minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) bandingkan |f*| dengan target pasar, (2) bila kurang, hitung selisih defisit, (3) tulis rekomendasi jalur mana yang paling efektif ditambah armadanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada hasil Bab 15C (|f*|=90 boks/jam), bila target Toko T adalah 100 boks/jam, terjadi defisit 10 boks/jam. Karena potongan minimum adalah S*={P}, tambahkan kapasitas armada keluar pabrik P ke A atau B minimal 10 boks/jam.<br><strong>Latihan:</strong> Jika target hanya 80 boks/jam, berapa cadangan kapasitas jaringan? <strong>Kunci:</strong> 90 - 80 = 10 boks/jam.</p>
  <h4>Batas Cakupan</h4><p>Keputusan dibatasi pada kelayakan volume angkut tanpa analisis biaya sewa truk.</p>
  <h4>Keterkaitan</h4><p>Memberikan nilai keputusan bisnis langsung dari hasil matematis Bab 15C. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Menambah armada pada rute (B,T) yang masih tersisa 15 boks/jam tidak akan menutup defisit menuju Toko T.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat nilai aliran dan jadwal rute</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan rencana pengiriman akhir dalam format tabel alokasi armada per rute lengkap dengan status keterpenuhan target.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel alokasi: Rute, Kapasitas, Alokasi Rencana, Sisa, Status.</li><li>Ringkasan total keluar pabrik dan total diterima toko.</li><li>Catatan jalur prioritas pemantauan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format verifikasi akhir memastikan sum alokasi keluar P = sum alokasi masuk T = |f*|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan: (1) isi tabel alokasi 5 rute, (2) tuliskan total |f*| dan satuan, (3) sertakan satu kalimat rekomendasi penutup mengenai leher botol.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Alokasi Bab 15C: P-&gt;A 50/50 (Penuh), P-&gt;B 40/40 (Penuh), A-&gt;B 5/15 (Sisa 10), A-&gt;T 45/45 (Penuh), B-&gt;T 45/60 (Sisa 15). Total terangkut: 90 boks/jam.<br><strong>Latihan:</strong> Rute mana yang menjadi opsi terbaik untuk menampung tambahan 10 boks dari pabrik P-&gt;B bila (P,B) diperbesar jadi 50? <strong>Kunci:</strong> (B,T), karena masih memiliki sisa 15 boks/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan urutan jam berangkat armada.</p>
  <h4>Keterkaitan</h4><p>Menutup alur penyelesaian soal cerita secara rapi sebelum masuk ke teknik estimasi Bab 16. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencantumkan satuan per jam/per hari pada tabel alokasi akhir membuat rencana operasional rawan salah tafsir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir aliran maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan memperkirakan rentang nilai aliran maksimum secara cepat menggunakan batas bawah (aliran serakah sederhana) dan batas atas (beberapa potongan mudah).</p>
  <details>
  <summary><h3>A. Contoh pembanding batas atas dan bawah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengapit nilai aliran maksimum yang belum diketahui di antara satu aliran sah mudah dan satu potongan sederhana.</p>
  <h4>Poin bahasan</h4><ul><li>Batas bawah L = |f_0| dari satu atau dua jalur jelas.</li><li>Batas atas U = min c(potongan cepat) dari potongan sekitar s, tengah, dan t.</li><li>Pemahaman interval jepitan L &lt;= |f*| &lt;= U.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap aliran sah f_0 dan himpunan potongan K = {C_1, ..., C_k}, berlaku |f_0| &lt;= |f*| &lt;= min_{C in K} c(C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah taksiran cepat: (1) hitung total kapasitas keluar s dan masuk t, (2) periksa satu potongan tengah yang jelas sempit, (3) ambil nilai U terkecil, (4) masukkan satu jalur jelas untuk mendapatkan L.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf: keluar s = 18, masuk t = 20, potongan tengah terlihat = 14. Maka batas atas U = min(18, 20, 14) = 14. Dua jalur jelas memberi L = 11. Jadi 11 &lt;= |f*| &lt;= 14.<br><strong>Latihan:</strong> Bila jalur ketiga berhasil menambah 3 unit lagi, apa yang terjadi pada interval jepitan? <strong>Kunci:</strong> L menjadi 14 = U, sehingga jepitan tertutup dan |f*|=14 terbukti eksak.</p>
  <h4>Batas Cakupan</h4><p>Digunakan untuk estimasi cepat dan uji kewajaran, bukan pengganti algoritma eksak bila L &lt; U.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat dualitas lemah Bab 6C secara praktis untuk jaringan lebih besar. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengambil angka batas atas U dari satu potongan yang besar tanpa memeriksa potongan di dekat sumber atau sink.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa ketajaman taksiran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur selisih (gap) antara batas atas dan batas bawah untuk menilai apakah taksiran sudah cukup tajam.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan gap absolut (U - L) dan gap relatif ((U - L) / U) x 100%.</li><li>Menentukan apakah masih perlu iterasi tambahan untuk mempersempit rentang.</li><li>Strategi memilih antara mencari jalur baru atau mencari potongan lebih sempit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gap relatif dinyatakan sebagai G_rel = ((U - L) / U) x 100% (untuk U &gt; 0). Nilai G_rel = 0% berarti solusi sudah optimum eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung U - L, (2) bagi dengan U lalu kali 100%, (3) bila gap besar, prioritaskan menelusuri potongan tengah baru yang lebih sempit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan L=11 dan U=14, gap absolut = 3 dan gap relatif = (3/14) x 100% = 21,4%. Jika ditemukan aliran 13, gap turun menjadi 1 (7,1%).<br><strong>Latihan:</strong> Bila L=45 dan U=50, berapa gap relatifnya? <strong>Kunci:</strong> (5/50) x 100% = 10%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metrik sederhana gap absolut dan relatif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik jepitan Bab 16A agar keputusan berhenti berdasar ukuran kuantitatif. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih absolut 3 selalu kecil padahal bila U=6 artinya ketidakpastian mencapai 50%.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan rentang keputusan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil keputusan operasional sementara secara aman berdasarkan batas bawah L dan batas atas U.</p>
  <h4>Poin bahasan</h4><ul><li>Bila target &lt;= L: proyek dipastikan layak tanpa perlu menghitung eksak lebih lanjut.</li><li>Bila target &gt; U: proyek dipastikan tidak layak (mustahil tercapai).</li><li>Bila L &lt; target &lt;= U: perhitungan eksak wajib dijalankan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan keputusan tiga wilayah terhadap target Q: Layak pasti jika Q &lt;= L; Gagal pasti jika Q &gt; U; Perlu hitungan eksak jika L &lt; Q &lt;= U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keputusan: (1) bandingkan target Q dengan L, (2) jika di atas L bandingkan dengan U, (3) tentukan tindakan tanpa membuang waktu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jaringan diketahui memenuhi 110 &lt;= |f*| &lt;= 140 unit/jam. Untuk target 100 unit/jam: LAYAK PASTI. Untuk target 150 unit/jam: GAGAL PASTI. Untuk target 125 unit/jam: wajib hitung eksak.<br><strong>Latihan:</strong> Bila rentang 40 &lt;= |f*| &lt;= 55, bagaimana keputusan untuk target 42 unit/jam? <strong>Kunci:</strong> Perlu hitungan eksak karena 40 &lt; 42 &lt;= 55.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tidak ada fluktuasi kapasitas selama jam layanan.</p>
  <h4>Keterkaitan</h4><p>Memberikan alat penyaringan cepat dalam pengambilan keputusan teknik. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum adalah menyetujui target 125 hanya karena nilai tengah rentang (110+140)/2 kebetulan sama dengan 125.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil estimasi awal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan dasar pembentukan nilai L dan U agar siap diperiksa atau diperketat pada tahap berikutnya.</p>
  <h4>Poin bahasan</h4><ul><li>Pencantuman jalur penyusun L beserta verifikasi tidak melanggar kapasitas.</li><li>Pencantuman partisi (S, T) penyusun U beserta busur lintasnya.</li><li>Pencatatan gap dan status keputusan awal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format ringkas: Rentang [L, U] = [|f_0|, min c(S,T)], Gap = U - L (G_rel%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dokumentasi: (1) tulis L dan jalur pembentuknya, (2) tulis U dan potongan pembentuknya, (3) tulis kesimpulan kelayakan terhadap target.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Estimasi awal: L=12 (jalur s-&gt;a-&gt;t=7, s-&gt;b-&gt;t=5), U=15 (potongan S={s}, c=8+7=15). Rentang [12, 15], Gap=3 (20%).<br><strong>Latihan:</strong> Mengapa mencatat nama jalur penyusun L sama pentingnya dengan mencatat angka 12? <strong>Kunci:</strong> Agar tim lain dapat memverifikasi keabsahan L dan melanjutkan iterasi dari aliran tersebut.</p>
  <h4>Batas Cakupan</h4><p>Format berlaku untuk tahap pra-analisis cepat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 16 dengan pelaporan terpadu Bab 17. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Menulis rentang taksiran tanpa dasar potongan atau jalur yang jelas menjadikannya tebakan subjektif.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mempersempit rentang hingga tepat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan langkah iterasi tambahan dari estimasi awal [L, U] hingga L bertemu U dan nilai eksak tercapai.</p>
  <h4>Poin bahasan</h4><ul><li>Memilih apakah memperbaiki L (lewat jalur penambah) atau memperbaiki U (lewat potongan baru).</li><li>Pelacakan perubahan nilai gap pada setiap langkah.</li><li>Verifikasi akhir ketika L = U.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Setiap langkah memperbarui [L_i, U_i] secara monoton: L_{i+1} &gt;= L_i dan U_{i+1} &lt;= U_i hingga L = U = |f*|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah latihan: (1) mulai dari [12, 15] pada graf s-&gt;a(8), s-&gt;b(7), a-&gt;b(2), a-&gt;t(7), b-&gt;t(5), (2) coba tambah aliran L, (3) bila mentok, bentuk potongan S baru untuk menurunkan U.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Awal: f(s,a)=7, f(a,t)=7, f(s,b)=5, f(b,t)=5 (L=12). U awal dari S={s} ialah 8+7=15. Cek G_f: s-&gt;a(sisa 1), a-&gt;b(sisa 2), b-&gt;t(jenuh), s-&gt;b(sisa 2). Tidak ada jalur ke t! Bentuk S*={s,a,b}, T*={t}. U baru = c(a,t)+c(b,t) = 7+5 = 12. Sekarang [12,12], gap=0, terbukti |f*|=12.<br><strong>Latihan:</strong> Bila c(b,t) diperbesar jadi 6, berapa L dan U baru? <strong>Kunci:</strong> Tambah 1 lewat s-&gt;b-&gt;t sehingga L=13; potongan S*={s,a,b} memberi U=7+6=13.</p>
  <h4>Batas Cakupan</h4><p>Menyelesaikan konvergensi penuh pada graf kecil-sedang.</p>
  <h4>Keterkaitan</h4><p>Menutup bab estimasi dan menjembatani ke latihan gabungan Bab 17. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Hanya berusaha menambah L terus-menerus tanpa menyadari bahwa U yang harus diturunkan lewat potongan yang lebih tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan aliran dan potongan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh alur kerja dari membaca jaringan, menghitung aliran maksimum dan potongan minimum secara bersamaan, hingga menyajikan laporan matematis yang rapi.</p>
  <details>
  <summary><h3>A. Membaca jaringan terpadu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis struktur lengkap sebuah jaringan enam simpul sebelum memulai perhitungan aliran maupun potongan.</p>
  <h4>Poin bahasan</h4><ul><li>Inventarisasi simpul V, busur E, sumber s, sink t, dan satuan kapasitas.</li><li>Identifikasi batas atas naif di sisi s dan sisi t.</li><li>Pemetaan potensi jalur terpendek BFS pertama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Langkah pra-hitung pada G=(V,E) mencatat |V|, |E|, batas atas min(sum c(s,.), sum c(.,t)), dan keberadaan busur silang atau balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baca: (1) pastikan semua busur berarah dan berkapasitas positif, (2) hitung |V| dan |E|, (3) catat 2 jalur BFS awal dengan sisa kapasitas terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf G7 (6 simpul, 8 busur): s-&gt;a(12), s-&gt;b(8), a-&gt;c(9), b-&gt;c(5), b-&gt;d(6), a-&gt;b(3), c-&gt;t(10), d-&gt;t(8). Batas atas naif: keluar s = 20, masuk t = 18; jadi U_0 = 18.<br><strong>Latihan:</strong> Tentukan dua jalur terpendek (jarak 3 busur) dari s ke t pada graf G7! <strong>Kunci:</strong> s-&gt;a-&gt;c-&gt;t, s-&gt;b-&gt;c-&gt;t, dan s-&gt;b-&gt;d-&gt;t.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah fitur kapasitas negatif atau biaya busur.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan keterampilan pembacaan awal Bab 1, 4, dan 5. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung iterasi tanpa mencatat jumlah busur |E| kerap menyebabkan satu busur terlewat saat memperbarui kapasitas.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung aliran dan potongan sekaligus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan metode Edmonds-Karp BFS hingga tuntas pada jaringan terpadu lalu mengekstrak potongan minimumnya.</p>
  <h4>Poin bahasan</h4><ul><li>Eksekusi berurutan iterasi BFS hingga t tak terjangkau di graf residual.</li><li>Ekstraksi himpunan S* dan T* langsung dari BFS terakhir.</li><li>Verifikasi kesamaan numerik |f*| = c(S*, T*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada terminasi Edmonds-Karp, S* adalah himpunan simpul yang masih dikunjungi BFS dari s pada G_f, dan T* = V \ S*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) mulai dari aliran nol, (2) pilih jalur terpendek BFS satu per satu, (3) catat delta dan perbarui G_f, (4) ekstrak S* dan hitung c(S*, T*).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf G7 (Bab 17A):<br>1. s-&gt;a-&gt;c-&gt;t: delta=min(12,9,10)=9 (|f|=9).<br>2. s-&gt;b-&gt;d-&gt;t: delta=min(8,6,8)=6 (|f|=15).<br>3. s-&gt;b-&gt;c-&gt;t: delta=min(2,5,1)=1 (|f|=16).<br>Cek dari s di G_f: a (sisa 3), b (sisa 1 dari s, atau sisa 3 dari a), c (sisa 4 dari b). Dari c: (c,t) 10/10 jenuh, (c,a) balik 9, (c,b) balik 1. Dari b: (b,d) 6/6 jenuh. Maka S*={s,a,b,c}, T*={d,t}.<br>Busur S*-&gt;T*: (b,d)=6 dan (c,t)=10. Total c(S*,T*)=6+10=16=|f*|.<br><strong>Latihan:</strong> Berapa sisa kapasitas pada busur (s,a) dan (d,t) pada kondisi optimum? <strong>Kunci:</strong> (s,a) sisa 12-9=3; (d,t) sisa 8-6=2.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya untuk graf G7 berkapasitas bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan teknis Teorema Max-Flow Min-Cut Bab 6 dan tabel Bab 11. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan fatal ialah berhenti pada S*={s,a,b} tanpa memasukkan simpul c yang masih terjangkau lewat busur (b,c)=1/5 (sisa 4).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan keoptimalan dan sensitivitas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai ketahanan solusi optimum G7 terhadap perubahan kapasitas pada satu busur kritis atau non-kritis.</p>
  <h4>Poin bahasan</h4><ul><li>Uji sensitivitas kenaikan kapasitas pada busur (b,d) dan (c,t).</li><li>Uji dampak kerusakan satu busur non-potongan (s,a).</li><li>Penjelasan naratif hasil analisis sensitivitas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada G7 dengan potongan minimum unik S*={s,a,b,c}, T*={d,t} (c=16), busur kritis adalah (b,d) dan (c,t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) uji +2 pada (c,t) dan cek apakah jalur s-&gt;b-&gt;c-&gt;t masih punya sisa di hulu, (2) uji +2 pada (b,d) dan cek (d,t) serta (s,b).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada G7: menaikkan (c,t) dari 10 menjadi 12 membuka sisa +1 lewat s-&gt;b-&gt;c-&gt;t (karena sisa (s,b)=1) dan +1 lagi lewat s-&gt;a-&gt;b-&gt;c-&gt;t (karena sisa (s,a)=3, (a,b)=3, (b,c)=3), sehingga |f*| naik menjadi 18 (batas masuk t).<br><strong>Latihan:</strong> Apakah menaikkan (b,d) dari 6 menjadi 9 juga menaikkan |f*| menjadi 18? <strong>Kunci:</strong> Ya: (d,t) masih sisa 2, (s,b) sisa 1 dan (a,b) sisa 3, sehingga bisa mengalir +2 tambahan ke d lalu t (total 18).</p>
  <h4>Batas Cakupan</h4><p>Uji sensitivitas dilakukan satu busur per skenario.</p>
  <h4>Keterkaitan</h4><p>Menguji kedalaman pemahaman pembaca atas dampak perubahan kapasitas terhadap potongan minimum. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena sisa (s,b) hanya 1, arus tambahan tidak dapat datang melalui jalur s-&gt;a-&gt;b.</p>
  </details>
  <details>
  <summary><h3>D. Menuliskan laporan akhir yang rapi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas seluruh temuan perhitungan graf G7 menjadi satu laporan teknis ringkas berformat siap saji.</p>
  <h4>Poin bahasan</h4><ul><li>Struktur laporan: Identitas Graf, Tabel Iterasi, Alokasi Akhir, Potongan Minimum, Uji Sensitivitas, dan Kesimpulan.</li><li>Kejelasan simbol, satuan, dan verifikasi dualitas.</li><li>Pemisahan tegas antara data masukan dan hasil olahan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laporan dinyatakan lengkap bila pembaca dapat memverifikasi |f*| = c(S*, T*) dan semua syarat aliran sah tanpa mengulang seluruh proses dari nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan: (1) tuliskan ringkasan angka kunci di awal, (2) sisipkan tabel iterasi 3 langkah Bab 17B, (3) lampirkan tabel status akhir 8 busur, (4) tutup dengan rekomendasi 2 kalimat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ringkasan G7: |f*| = 16 unit (3 iterasi BFS). Potongan minimum S*={s,a,b,c}, T*={d,t} dengan busur lintas (b,d)=6 dan (c,t)=10 (total 16). Rekomendasi: perbesar (b,d) atau (c,t) sebesar 2 unit untuk mencapai batas penuh sink t (18).<br><strong>Latihan:</strong> Mengapa menaikkan (c,t) sebesar 5 unit (menjadi 15) tidak lebih baik daripada menaikkannya sebesar 2 unit? <strong>Kunci:</strong> Karena kapasitas masuk t dari (d,t) hanya 8 dan (c,t)=12 sudah mencapai total keluar s (20) atau tertahan oleh kapasitas (a,c)+(b,c)=14.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas visualisasi diagram otomatis dengan perangkat lunak graf.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan format langsung untuk kajian kasus penutup pada Bab 18. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk narasi panjang tanpa tabel pemisah antara kapasitas, aliran akhir, dan sisa kapasitas menyulitkan pembacaan teknis.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kapasitas dengan audit menyeluruh</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa akhir atas seluruh angka pada laporan terpadu Bab 17D sebelum dipublikasikan.</p>
  <h4>Poin bahasan</h4><ul><li>Pemeriksaan 8 busur untuk 0 &lt;= f &lt;= c.</li><li>Pemeriksaan neraca simpul a, b, c, d.</li><li>Pemeriksaan total keluar s = masuk t = sum delta = c(S*, T*).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Empat kesetaraan audit: sum delta_i = sum f(s,.) = sum f(.,t) = c(S*, T*) = 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) cek f &lt;= c tiap busur, (2) cek ex(a)=ex(b)=ex(c)=ex(d)=0, (3) cek keempat angka kesetaraan bernilai 16.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada G7 akhir: a (masuk 9, keluar 9), b (masuk 7, keluar 6+1=7), c (masuk 9+1=10, keluar 10), d (masuk 6, keluar 6). Keluar s = 9+7=16, masuk t = 10+6=16. Cocok.<br><strong>Latihan:</strong> Bila pada audit ditemukan keluar s=16 tapi masuk t=15, langkah perbaikan pertama apa yang harus dilakukan? <strong>Kunci:</strong> Hitung ex(v) untuk setiap simpul a, b, c, d guna menemukan simpul yang menahan 1 unit aliran.</p>
  <h4>Batas Cakupan</h4><p>Audit dilakukan secara analitis tanpa kode komputer.</p>
  <h4>Keterkaitan</h4><p>Menjamin nol kekeliruan perhitungan sebelum melangkah ke kajian kasus penuh Bab 18. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan simpul d hanya karena hanya punya satu busur masuk dan satu busur keluar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus jaringan distribusi air</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan satu kajian kasus menyeluruh dari data pipa mentah sebuah kawasan pemukiman, pemodelan jaringan, perhitungan aliran maksimum dan potongan minimum, hingga rekomendasi peningkatan debit.</p>
  <details>
  <summary><h3>A. Membaca data pipa kawasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan tabel data jaringan pipa distribusi air bersih sebuah kawasan dari instalasi pengolahan (IPA) menuju reservoir kota.</p>
  <h4>Poin bahasan</h4><ul><li>Pengenalan 7 simpul: IPA (s), Empat Simpang Pompa (P1, P2, P3, P4), Reservoir Kota (t), serta jalur penghubung.</li><li>Verifikasi satuan seragam liter/detik (L/d) pada seluruh ruas.</li><li>Pencatatan kondisi operasional dan target debit puncak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Target debit puncak layanan kawasan adalah Q_target = 100 L/d dari IPA (s) menuju Reservoir Kota (t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan: (1) periksa seluruh 9 ruas pipa dalam daftar inventaris, (2) konversi bila ada satuan non-L/d, (3) tandai arah aliran gravitasi/pompa masing-masing ruas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Data pipa (L/d): s-&gt;P1(55), s-&gt;P2(45), P1-&gt;P2(15), P1-&gt;P3(40), P2-&gt;P3(20), P2-&gt;P4(35), P3-&gt;P4(10), P3-&gt;t(45), P4-&gt;t(50). Total kapasitas keluar IPA = 100 L/d; kapasitas masuk Reservoir = 95 L/d.<br><strong>Latihan:</strong> Tanpa menghitung iterasi, berapa batas atas pertama untuk debit maksimum? <strong>Kunci:</strong> min(100, 95) = 95 L/d (artinya target 100 L/d pasti belum tercapai).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus mengasumsikan pipa bekerja pada kondisi tunak tanpa memperhitungkan kebocoran minor atau kehilangan tinggi tekan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan keterampilan pemodelan Bab 9 dan 15 dalam satu kasus penutup. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas atas masuk Reservoir (95 L/d) dan berharap debit bisa mencapai 100 L/d hanya karena kapasitas keluar IPA 100 L/d.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun jaringan dan batas operasional</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar struktur graf kawasan pemukiman yang rapi lengkap dengan batas atas awal serta rencana rute BFS.</p>
  <h4>Poin bahasan</h4><ul><li>Tata letak graf berlapis: s di kolom 1, P1 &amp; P2 di kolom 2, P3 &amp; P4 di kolom 3, t di kolom 4.</li><li>Pelabelan setiap ruas dengan format f/c awal (0/c).</li><li>Penyiapan tabel iterasi kosong sesuai standar Bab 11.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Graf K = ({s, P1, P2, P3, P4, t}, E_K) dengan |V| = 6 dan |E_K| = 9.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi: (1) tempatkan simpul berlapis agar tidak ada garis bertabrakan, (2) gambar seluruh 9 busur berarah beserta kapasitasnya, (3) pastikan tidak ada ruas terlewat dengan menghitung tepat 9 panah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kolom 1: s. Kolom 2: P1, P2 (terhubung P1-&gt;P2=15). Kolom 3: P3, P4 (terhubung P3-&gt;P4=10). Kolom 4: t. Busur antar-kolom: s-&gt;P1(55), s-&gt;P2(45), P1-&gt;P3(40), P2-&gt;P3(20), P2-&gt;P4(35), P3-&gt;t(45), P4-&gt;t(50).<br><strong>Latihan:</strong> Hitung jumlah busur keluar dari setiap simpul untuk memastikan tak ada yang terlewat! <strong>Kunci:</strong> s(2), P1(2), P2(2), P3(2), P4(1), t(0); total = 9 busur.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah pompa balik atau pipa bypass darurat yang belum tersedia di data lapangan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip visualisasi graf terstruktur dari Bab 15B dan 17A. <strong>Sumber:</strong> Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan menggambar arah panah P1-&gt;P2 menjadi P2-&gt;P1 akan mengubah hasil aliran secara drastis.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung aliran maksimum kawasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan aliran maksimum kasus kawasan air menggunakan iterasi Edmonds-Karp BFS hingga terbukti optimum.</p>
  <h4>Poin bahasan</h4><ul><li>Pelaksanaan empat iterasi jalur BFS secara terurut.</li><li>Pembaruan tabel sisa kapasitas pada seluruh 9 ruas.</li><li>Ekstraksi potongan minimum untuk membuktikan keoptimalan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Iterasi berhenti tepat saat tidak ada jalur residual dari IPA (s) ke Reservoir (t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) jalankan BFS dari s berulang kali, (2) catat nilai delta tiap langkah, (3) verifikasi potongan minimum S*-&gt;T* di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong><br>1. s-&gt;P1-&gt;P3-&gt;t: delta=min(55,40,45)=40 (|f|=40).<br>2. s-&gt;P2-&gt;P4-&gt;t: delta=min(45,35,50)=35 (|f|=75).<br>3. s-&gt;P2-&gt;P3-&gt;t: delta=min(10,20,5)=5 (|f|=80).<br>4. s-&gt;P2-&gt;P3-&gt;P4-&gt;t: delta=min(5,15,10,15)=5 (|f|=85).<br>5. s-&gt;P1-&gt;P2-&gt;P3-&gt;P4-&gt;t: delta=min(15,15,10,5,10)=5 (|f|=90).<br>Cek dari s di G_f: P1(sisa 10), P2(sisa 10 lewat P1-&gt;P2), P3(sisa 5 lewat P2-&gt;P3). Dari P3: (P3,t) 45/45 jenuh, (P3,P4) 10/10 jenuh. Dari P2: (P2,P4) 35/35 jenuh. Jadi S*={s,P1,P2,P3}, T*={P4,t}.<br>Busur S*-&gt;T*: (P2,P4)=35, (P3,P4)=10, (P3,t)=45. Total c(S*,T*)=35+10+45=90=|f*|.<br><strong>Latihan:</strong> Berapa sisa debit pada ruas (P4,t) di kondisi akhir? <strong>Kunci:</strong> Aliran masuk P4 = 35+10=45 L/d, sehingga sisa (P4,t) = 50 - 45 = 5 L/d.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menggunakan satuan liter/detik bulat untuk kejelasan langkah.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan penuh metode Edmonds-Karp Bab 7-8 dalam studi kasus nyata. <strong>Sumber:</strong> Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404.</p>
  <h4>Kesalahan umum</h4><p>Banyak pembaca berhenti di 85 L/d karena melewatkan jalur 5-busur s-&gt;P1-&gt;P2-&gt;P3-&gt;P4-&gt;t yang membawa 5 L/d terakhir.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan rekomendasi investasi pipa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rekomendasi teknis penambahan kapasitas pipa agar target debit puncak 100 L/d dapat tercapai secara efisien.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi defisit sebesar 10 L/d terhadap target 100 L/d.</li><li>Prioritas peningkatan pada tiga busur potongan minimum: (P2,P4), (P3,P4), dan (P3,t).</li><li>Evaluasi kebutuhan pelebaran sekunder pada (P4,t) yang hanya tersisa 5 L/d.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk menaikkan |f*| dari 90 ke 100 L/d (defisit 10 L/d), kapasitas potongan minimum S*={s,P1,P2,P3} ke T*={P4,t} wajib naik sekurang-kurangnya +10 L/d, sekaligus kapasitas masuk t (95 L/d) wajib naik sekurang-kurangnya +5 L/d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis rekomendasi: (1) bandingkan |f*|=90 dengan target 100, (2) periksa batas masuk t=95 (kurang 5 dari 100), (3) rancang kombinasi peningkatan pipa minimal untuk mencapai 100 L/d.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Opsi efisien: perbesar (P3,t) sebesar +10 L/d (dari 45 menjadi 55). Cek kapasitas masuk t: 55+50=105 &gt;= 100. Cek keluar s: 55+45=100. Cek P1-&gt;P3(40) dan P2-&gt;P3(20): jalur s-&gt;P1-&gt;P2-&gt;P3-&gt;t hanya memiliki sisa +5 pada (P2,P3), sehingga menaikkan (P3,t) sebesar +10 hanya menaikkan aliran menjadi 95 L/d; diperlukan tambahan +5 pada (P2,P3) atau (P1,P3) agar mencapai 100 L/d.<br><strong>Latihan:</strong> Bila (P3,t) ditambah +5 (jadi 50) dan (P2,P4) ditambah +5 (jadi 40) serta (P4,t) tidak diubah (50), berapa debit maksimum? <strong>Kunci:</strong> P2-&gt;P4 masuk 40, P3-&gt;P4 masuk 10 -> total P4=50 (penuh); P3-&gt;t=50 (penuh). Total |f*|=100 L/d!</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan harga material pipa per meter dalam pemilihan opsi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan analisis sensitivitas dan potongan minimum Bab 6D, 9C, dan 17C. <strong>Sumber:</strong> Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan perencanaan fatal ialah memperbesar hanya (P3,t) +10 tanpa mengecek kembali bahwa sisa suplai (P2,P3) dan (P1,P3) hanya mampu menambah 5 L/d.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat nilai aliran dan penutup buku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan ringkasan akhir studi kasus beserta peta jalan pengembangan pengetahuan pembaca ke buku lanjutan.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel status akhir seluruh 9 ruas pipa kawasan (Kapasitas, Debit, Sisa, Utilisasi).</li><li>Verifikasi akhir volume harian untuk operasi 24 jam.</li><li>Arah studi lanjut ke Matematika Terapan Buku 24 (aliran biaya minimum).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Volume harian pada debit optimum 90 L/d selama 24 jam (86.400 detik) adalah V = (90 x 86.400) / 1000 = 7.776 m^3/hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: (1) verifikasi ulang tabel utilisasi 9 ruas pipa, (2) konversi debit akhir ke volume harian m^3, (3) simpulkan status ketercapaian target dan langkah lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ringkasan akhir kondisi eksisting: |f*|=90 L/d (7.776 m^3/hari), memenuhi 90% dari target 100 L/d. Ruas jenuh 100%: (P1,P3), (P2,P3), (P2,P4), (P3,P4), (P3,t). Ruas belum jenuh: (s,P1) 45/55, (s,P2) 45/45 (jenuh!), (P1,P2) 5/15, (P4,t) 45/50.<br><strong>Latihan:</strong> Periksa kembali (s,P2): pada 5 iterasi Bab 18C, total lewat (s,P2) adalah 35+5+5 = 45/45 (100% jenuh). Bagaimana dengan (s,P1)? <strong>Kunci:</strong> 40+5 = 45/55 (81,8%, sisa 10 L/d).</p>
  <h4>Batas Cakupan</h4><p>Menandai batas akhir Buku 31; topik optimasi aliran biaya minimum (min-cost flow) dan multi-komoditas dilanjutkan pada cabang Matematika Terapan Buku 24.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri rangkaian 18 bab Buku 31 secara utuh dan terverifikasi. <strong>Sumber:</strong> Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall.</p>
  <h4>Kesalahan umum</h4><p>Menutup laporan studi kasus tanpa menguji ulang jumlah aliran pada busur awal (s,P1) dan (s,P2) dapat menyembunyikan kekeliruan penjumlahan iterasi.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Rujukan Utama</h2>
<ul>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed., Bab 24). MIT Press. ISBN 978-0-262-04630-5.</li>
  <li>Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>. Prentice Hall. ISBN 978-0-13-617549-0.</li>
  <li>Ford, L. R., Jr., &amp; Fulkerson, D. R. (1956), Maximal flow through a network, <em>Canadian Journal of Mathematics</em>, 8, 399-404. DOI: 10.4153/CJM-1956-045-5.</li>
  <li>Kleinberg, J., &amp; Tardos, E. (2005), <em>Algorithm Design</em> (Bab 7). Addison-Wesley.</li>
</ul>

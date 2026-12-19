<h1>Masalah Penugasan</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Buku 20 membahas masalah penugasan satu-ke-satu ($n$ pekerja ke $n$ tugas), matriks biaya, pencacahan sederhana, algoritma Hungarian (reduksi baris, reduksi kolom, garis penutup minimum, pembaruan matriks), varian maksimasi, tak seimbang, dan terlarang, serta kajian kasus operasional dan akademik. Rumusan program linear dasar berada pada Buku 15, masalah transportasi pada Buku 19, dan pemrograman integer umum pada Buku 21.</p>

<p><strong>Catatan:</strong> Blueprint Buku 20 terdiri atas 18 bab dan 96 subbab (5–6 subbab per bab) sebagai panduan penulisan naskah buku ajar Matematika Terapan dalam Bahasa Indonesia baku. Seluruh matriks biaya, pengurangan baris/kolom, penugasan optimal, dan total biaya telah dihitung dan diverifikasi eksak.</p>

<ul>
  <li>Bab 1: Gagasan masalah penugasan (6 subbab)</li>
  <li>Bab 2: Matriks biaya penugasan (5 subbab)</li>
  <li>Bab 3: Penyelesaian dengan pencacahan sederhana (5 subbab)</li>
  <li>Bab 4: Langkah awal metode Hungarian (6 subbab)</li>
  <li>Bab 5: Mengurangi nilai kolom (5 subbab)</li>
  <li>Bab 6: Menutup angka nol dengan garis (5 subbab)</li>
  <li>Bab 7: Memperbaiki matriks (6 subbab)</li>
  <li>Bab 8: Membaca penugasan akhir (5 subbab)</li>
  <li>Bab 9: Penugasan memaksimalkan (5 subbab)</li>
  <li>Bab 10: Penugasan tak seimbang (6 subbab)</li>
  <li>Bab 11: Penugasan terlarang (5 subbab)</li>
  <li>Bab 12: Kesalahan umum penugasan (5 subbab)</li>
  <li>Bab 13: Latihan tiga pekerja (6 subbab)</li>
  <li>Bab 14: Latihan empat pekerja (5 subbab)</li>
  <li>Bab 15: Soal cerita penempatan teknisi (5 subbab)</li>
  <li>Bab 16: Menaksir penghematan penugasan (6 subbab)</li>
  <li>Bab 17: Gabungan penugasan (5 subbab)</li>
  <li>Bab 18: Kajian kasus pembagian kelas mengajar (5 subbab)</li>
</ul>

<details><summary><h2>Bab 1: Gagasan masalah penugasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan struktur dasar masalah penugasan satu-ke-satu ($n$ pekerja ke $n$ tugas) serta biaya total minimum sebagai dasar metode Hungarian pada bab-bab selanjutnya.</p>

<details><summary><h3>A. Satu orang satu pekerjaan</h3></summary>
<p><strong>Brief:</strong> Merumuskan syarat bijeksi dalam penugasan sehingga setiap pekerja menerima tepat satu pekerjaan dan sebaliknya.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan syarat penugasan satu-ke-satu menggunakan peubah biner $x_{ij} \in \{0,1\}$.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap pekerja $i \in \{1,\dots,n\}$ hanya boleh mengambil satu tugas.</li><li>Setiap tugas $j \in \{1,\dots,n\}$ hanya dikerjakan satu pekerja.</li><li>Nilai $x_{ij}=1$ menandakan penugasan aktif; $x_{ij}=0$ sebaliknya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Peubah keputusan $x_{ij} \in \{0,1\}$ menunjukkan status penugasan pekerja $i$ ke tugas $j$, dan $n$ adalah ukuran matriks persegi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\sum_{j=1}^n x_{ij}=1$ untuk tiap $i$, dan $\sum_{i=1}^n x_{ij}=1$ untuk tiap $j$, dengan fungsi tujuan $\min Z = \sum_{i=1}^n\sum_{j=1}^n c_{ij}x_{ij}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $n=3$, susunan $(P1\to T2, P2\to T3, P3\to T1)$ sah karena tiap baris dan kolom berisi tepat satu angka $1$.</li><li>Latihan: Apakah $(P1\to T1, P2\to T1, P3\to T2)$ sah? Kunci: Tidak sah karena $T1$ ditugaskan ganda dan $T3$ kosong.</li></ul>
<h4>Batas Cakupan</h4>
<p>Konsep dasar bijeksi satu-ke-satu; perluasan matriks tak seimbang dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan penyusunan contoh tiga pekerja di Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menugaskan pekerja terbaik ke dua tugas sekaligus karena hanya melihat biaya satuan terkecil.</p>
</details>

<details><summary><h3>B. Contoh tiga pekerja</h3></summary>
<p><strong>Brief:</strong> Menghitung seluruh kemungkinan biaya penugasan pada kasus kecil tiga pekerja dan tiga pekerjaan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan dua kandidat penugasan dan menemukan biaya total terendah pada matriks $3\times 3$.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga pekerja menghasilkan $3! = 6$ susunan sah.</li><li>Biaya total adalah penjumlahan tiga entri dari baris dan kolom berbeda.</li><li>Pasangan terendah per baris belum tentu membentuk solusi sah.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya satuan $c_{ij}$ menyatakan ongkos menugaskan pekerja $i$ ke tugas $j$ dalam satuan jam kerja atau juta rupiah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z(\pi) = c_{1,\pi(1)} + c_{2,\pi(2)} + c_{3,\pi(3)}$ untuk permutasi $\pi \in S_3$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{1B}$: [9, 2, 7]; [6, 4, 3]; [5, 8, 1]. Penugasan optimal: P1→T2, P2→T1, P3→T3 dengan biaya minimum $Z^* = 9$. Semua 6 permutasi: P1→T1, P2→T2, P3→T3=14, P1→T1, P2→T3, P3→T2=20, P1→T2, P2→T1, P3→T3=9, P1→T2, P2→T3, P3→T1=10, P1→T3, P2→T1, P3→T2=21, P1→T3, P2→T2, P3→T1=16.</li><li>Latihan: Hitung biaya susunan $(P1\to T1, P2\to T2, P3\to T3)$ pada $M_{1B}$. Kunci: $9+4+1=14$, lebih mahal $5$ dibanding optimum.</li></ul>
<h4>Batas Cakupan</h4>
<p>Kasus numerik kecil $n=3$ untuk membangun intuisi.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan syarat sah dari Subbab A menuju pemeriksaan di Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan minimum tiap baris ($2+3+1=6$) lalu mengira nilai itu selalu dapat dicapai tanpa benturan kolom.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memverifikasi keabsahan dan keoptimalan solusi penugasan melalui cek baris, kolom, serta penjumlahan ulang biaya.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi benturan kolom atau salah jumlah biaya pada kandidat jawaban.</p>
<h4>Poin bahasan</h4>
<ul><li>Pastikan indeks baris memuat seluruh $\{1,2,3\}$ tanpa duplikasi.</li><li>Pastikan indeks kolom memuat seluruh $\{1,2,3\}$ tanpa duplikasi.</li><li>Jumlahkan kembali nilai asli $c_{ij}$ dari matriks awal, bukan matriks tereduksi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks permutasi $\pi(i)$ menunjuk kolom tugas milik pekerja $i$; $Z^*$ menandai nilai biaya minimum global.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek sah: $\{\pi(1),\dots,\pi(n)\} = \{1,\dots,n\}$. Cek biaya: $Z = \sum_{i=1}^n c_{i,\pi(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{1C}$: [12, 9, 11]; [8, 14, 10]; [15, 7, 13]. Penugasan optimal: P1→T3, P2→T1, P3→T2 dengan biaya minimum $Z^* = 26$.</li><li>Latihan: Cek susunan $(P1\to T2, P2\to T1, P3\to T2)$. Kunci: Gagal uji kolom karena $T2$ dipilih dua kali.</li></ul>
<h4>Batas Cakupan</h4>
<p>Validasi dasar solusi penugasan manual.</p>
<h4>Keterkaitan</h4>
<p>Menguji jawaban Subbab B sebelum menyimpulkan sifat umum di Subbab D; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Membaca biaya akhir dari matriks yang sudah dikurangi sehingga memperoleh angka semu lebih kecil.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum mengapa penugasan memerlukan pendekatan matriks menyeluruh, bukan pilihan rakus (greedy) per baris.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan trade-off antara biaya satuan murah dan kelayakan penugasan global.</p>
<h4>Poin bahasan</h4>
<ul><li>Pilihan serakah lokal sering memaksa pekerja terakhir mengambil tugas termahal.</li><li>Optimasi global mengevaluasi biaya peluang (opportunity cost) antar-pekerja.</li><li>Struktur unik penugasan memungkinkannya diselesaikan efisien dengan algoritma Hungarian.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya peluang $\Delta c$ adalah selisih biaya antara tugas terbaik dan alternatif berikutnya bagi satu pekerja.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\Delta Z = Z_{\mathrm{greedy}} - Z^* \ge 0$ mengukur penghematan akibat optimasi global.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{1B}$, greedy baris-pertama memberi $P1\to T2 (2), P2\to T3 (3), P3\to T1 (5)$ dengan total $10$, sedangkan optimum $P1\to T2 (2), P2\to T1 (6), P3\to T3 (1)$ bernilai $9$ (hemat $1$).</li><li>Latihan: Mengapa solusi optimum kadang memakai entri yang bukan terkecil di barisnya? Kunci: Agar pekerja lain dapat mengisi tugas dengan selisih penghematan yang jauh lebih besar.</li></ul>
<h4>Batas Cakupan</h4>
<p>Interpretasi konseptual perbandingan greedy dan optimal.</p>
<h4>Keterkaitan</h4>
<p>Menutup pengantar konseptual sebelum latihan penyusunan di Subbab E; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap strategi greedy selalu menghasilkan solusi optimal untuk matriks biaya simetris maupun asimetris.</p>
</details>

<details><summary><h3>E. Latihan menyusun matriks biaya</h3></summary>
<p><strong>Brief:</strong> Mengubah narasi tabel kerja sederhana menjadi matriks biaya persegi yang siap diolah.</p>
<h4>Tujuan</h4>
<p>Pembaca terampil memetakan entitas pekerja ke baris, tugas ke kolom, dan biaya ke sel $c_{ij}$.</p>
<h4>Poin bahasan</h4>
<ul><li>Tetapkan satuan seragam (menit, jam, atau rupiah) di seluruh entri matriks.</li><li>Beri label baris dan kolom yang jelas agar pembacaan akhir tidak tertukar.</li><li>Periksa kesesuaian dimensi ($n$ baris dan $n$ kolom).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel biaya $C = [c_{ij}]_{n\times n}$ menghimpun seluruh ongkos penugasan berpasangan dalam satuan tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Entri ke-$(i,j)$ dari matriks $C$ selalu memuat biaya bila pekerja baris $i$ mengerjakan tugas kolom $j$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{1E}$: [14, 10, 12]; [11, 8, 15]; [9, 13, 10]. Penugasan optimal: P1→T3, P2→T2, P3→T1 dengan biaya minimum $Z^* = 29$.</li><li>Latihan: Jika biaya baris 1 ditulis dalam menit ($60$) sementara baris 2 dalam jam ($1$), apakah valid? Kunci: Tidak; ubah semua ke satuan yang sama terlebih dahulu.</li></ul>
<h4>Batas Cakupan</h4>
<p>Penyusunan matriks persegi dasar; matriks tak persegi dibahas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan ke pembahasan struktur matriks pada Bab 2; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mencampur satuan waktu atau mata uang berbeda di dalam satu matriks biaya.</p>
</details>

<details><summary><h3>F. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Menyusun daftar periksa verifikasi cepat terhadap matriks dan hasil penugasan tiga pekerja.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengaudit apakah dimensi, satuan, kelayakan bijeksi, dan total biaya sudah benar.</p>
<h4>Poin bahasan</h4>
<ul><li>Konfirmasi jumlah pekerja sama dengan jumlah tugas.</li><li>Pastikan setiap pekerja menerima tepat satu tanda penugasan.</li><li>Verifikasi kembali penjumlahan biaya pada tabel awal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanda cek kelayakan $\mathcal{F}$ menyatakan himpunan permutasi yang memenuhi kendala baris dan kolom.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji akhir: $|\text{baris}| = |\text{kolom}| = n$ dan $Z^* = \sum_{i=1}^n c_{i,\pi^*(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Cek optimum $M_{1E}$ (P1→T3, P2→T2, P3→T1): total $= 29$.</li><li>Latihan: Apakah menambah konstanta $k=5$ ke seluruh entri mengubah pasangan optimal? Kunci: Tidak, hanya menaikkan $Z^*$ sebesar $nk = 15$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Daftar periksa penutup Bab 1.</p>
<h4>Keterkaitan</h4>
<p>Mengantar pembaca ke pendalaman matriks biaya di Bab 2; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan matriks berbeda dimensi dapat langsung dihitung tanpa baris/kolom semu.</p>
</details>

</details>

<details><summary><h2>Bab 2: Matriks biaya penugasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan anatomi matriks biaya persegi: peran baris pekerja, kolom pekerjaan, konsistensi satuan, serta pemeriksaan awal kelengkapan data.</p>

<details><summary><h3>A. Baris pekerja</h3></summary>
<p><strong>Brief:</strong> Menjelaskan penataan setiap sumber daya (pekerja, mesin, atau kendaraan) sebagai baris unik matriks.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengidentifikasi himpunan baris $I=\{1,\dots,n\}$ secara tepat tanpa duplikasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Satu baris merepresentasikan satu unit pekerja yang dapat bekerja independen.</li><li>Urutan baris tidak mengubah nilai biaya optimal global.</li><li>Label baris memudahkan pelacakan saat melakukan reduksi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks baris $i$ menunjuk elemen sumber daya $P_i$ dalam himpunan pekerja $I$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kendala baris: $\sum_{j=1}^n x_{ij} = 1$ untuk setiap $i \in I$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Tiga teknisi (Ani, Budi, Citra) ditempatkan pada Baris 1, 2, dan 3.</li><li>Latihan: Jika urutan Baris 1 dan Baris 2 ditukar, apakah $Z^*$ berubah? Kunci: Tidak; nilai optimal tetap sama.</li></ul>
<h4>Batas Cakupan</h4>
<p>Struktur baris matriks biaya seimbang.</p>
<h4>Keterkaitan</h4>
<p>Dipasangkan dengan struktur kolom pada Subbab B; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan dua pekerja berbeda ke dalam satu baris sehingga melanggar aturan satu orang satu tugas.</p>
</details>

<details><summary><h3>B. Kolom pekerjaan</h3></summary>
<p><strong>Brief:</strong> Menjelaskan penataan setiap tugas, lokasi, atau proyek sebagai kolom unik matriks.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menetapkan himpunan kolom $J=\{1,\dots,n\}$ yang sepadan dengan jumlah baris.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap kolom mewakili satu tugas yang wajib diselesaikan satu pekerja.</li><li>Pastikan definisi tugas saling lepas (tidak tumpang tindih).</li><li>Pertukaran urutan kolom hanya memengaruhi posisi visual, bukan solusi optimal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Indeks kolom $j$ menunjuk tugas $T_j$ dalam himpunan pekerjaan $J$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kendala kolom: $\sum_{i=1}^n x_{ij} = 1$ untuk setiap $j \in J$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Proyek Audit, Desain, dan Migrasi menjadi Kolom $T1, T2, T3$.</li><li>Latihan: Jika satu tugas harus dikerjakan dua orang, bagaimana memodelkannya? Kunci: Pecah tugas tersebut menjadi dua kolom identik agar tetap satu-ke-satu.</li></ul>
<h4>Batas Cakupan</h4>
<p>Struktur kolom matriks persegi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab A menuju contoh pengisian di Subbab C; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh variabel waktu sebagai kolom sementara unit lain berupa biaya rupiah.</p>
</details>

<details><summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Brief:</strong> Mengisi matriks biaya $3\times 3$ lengkap dari deskripsi tarif kerja per pasangan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengisi seluruh $n^2$ sel matriks secara akurat dan bebas ketidaksesuaian indeks.</p>
<h4>Poin bahasan</h4>
<ul><li>Baca data secara berurutan per pekerja untuk menghindari pertukaran baris-kolom.</li><li>Gunakan format angka seragam (seluruhnya bilangan bulat atau satu presisi desimal).</li><li>Periksa sel diagonal dan sel di luar diagonal satu per satu.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Entri $c_{ij}$ di perpotongan baris $i$ dan kolom $j$ merekam biaya pasangan $(P_i, T_j)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Matriks lengkap $C = (c_{ij})$ memiliki tepat $n^2$ entri numerik terdefinisi.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{2C}$: [15, 10, 9]; [9, 15, 10]; [10, 12, 8]. Penugasan optimal: P1→T2, P2→T1, P3→T3 dengan biaya minimum $Z^* = 27$.</li><li>Latihan: Sebutkan nilai $c_{23}$ dan $c_{32}$ pada $M_{2C}$. Kunci: $c_{23}=10$ dan $c_{32}=12$ (berbeda karena matriks tidak simetris).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pengisian matriks biaya dasar tanpa elemen terlarang.</p>
<h4>Keterkaitan</h4>
<p>Dasar validasi pada Subbab D; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menukar indeks $c_{ij}$ menjadi $c_{ji}$ pada matriks biaya asimetris.</p>
</details>

<details><summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Melakukan audit konsistensi entri, tanda bilangan, dan kelengkapan matriks biaya.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangkap sel kosong, salah ketik satuan, atau ketidaksinkronan arah tujuan (biaya vs laba).</p>
<h4>Poin bahasan</h4>
<ul><li>Pastikan seluruh sel terisi angka valid (bukan tanda hubung).</li><li>Konfirmasi apakah angka kecil berarti lebih baik (biaya) atau lebih buruk (laba).</li><li>Catat nilai minimum dan maksimum matriks untuk mendeteksi pencilan input.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rentang entri matriks $[c_{\min}, c_{\max}]$ membantu mendeteksi galat skala seperti nol berlebih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat validitas matriks biaya standar: $c_{ij} \ge 0$ untuk seluruh $(i,j) \in I \times J$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{2C}$, $c_{\min}=8$ dan $c_{\max}=15$, rasio wajar tanpa pencilan satuan.</li><li>Latihan: Jika satu entri tertulis $900$ sementara lainnya $8$–$15$, apa dugaan utama? Kunci: Kemungkinan salah satuan (mis. menit alih-alih jam) atau entri larangan yang belum ditandai $M$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pemeriksaan kualitas data matriks sebelum algoritma dijalankan.</p>
<h4>Keterkaitan</h4>
<p>Mendukung peninjauan akhir di Subbab E; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menjalankan reduksi baris ketika terdapat satu sel kosong atau berbeda satuan.</p>
</details>

<details><summary><h3>E. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Mengevaluasi satu kandidat penugasan langsung di atas matriks biaya lengkap.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan total biaya beberapa kandidat pada matriks $M_{2C}$.</p>
<h4>Poin bahasan</h4>
<ul><li>Tandai sel terpilih dengan tanda kurung siku atau tebal.</li><li>Hitung jumlah baris terpilih dan kolom terpilih secara terpisah.</li><li>Hitung selisih kandidat terhadap biaya minimum.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Selisih efisiensi $Z - Z^*$ mengukur kelebihan biaya dibanding solusi terbaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Evaluasi kandidat: $Z = \sum_{i=1}^n c_{i,\pi(i)}$ dibandingkan terhadap $Z^*$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{2C}$, solusi optimal adalah P1→T2, P2→T1, P3→T3 ($Z^* = 27$).</li><li>Latihan: Hitung biaya diagonal $(P1\to T1, P2\to T2, P3\to T3)$ pada $M_{2C}$. Kunci: $15+15+8=38$, selisih $+11$ di atas optimum.</li></ul>
<h4>Batas Cakupan</h4>
<p>Verifikasi pembacaan kandidat pada matriks $3\times 3$.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 sebelum masuk ke pencacahan penuh Bab 3; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan salah satu entri saat menjumlahkan biaya diagonal atau anti-diagonal.</p>
</details>

</details>

<details><summary><h2>Bab 3: Penyelesaian dengan pencacahan sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendemonstrasikan metode pencacahan semua permutasi ($n!$) untuk ukuran kecil serta menunjukkan mengapa metode ini gagal secara komputasi pada $n$ besar.</p>

<details><summary><h3>A. Mencoba semua susunan</h3></summary>
<p><strong>Brief:</strong> Menyusun daftar seluruh permutasi $n!$ secara sistematis untuk menjamin solusi optimum global.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangkitkan keenam permutasi matriks $3\times 3$ tanpa ada yang terlewat.</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan pohon keputusan atau urutan leksikografis agar tidak ada susunan ganda.</li><li>Untuk $n=3$, terdapat $3!=6$ susunan sah.</li><li>Pencacahan pasti menemukan optimum global untuk ukuran kecil.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan permutasi $S_n$ berisi seluruh $n!$ susunan bijeksi dari $n$ pekerja ke $n$ tugas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah kandidat sah: $|S_n| = n! = n\times(n-1)\times\dots\times 1$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{3A}$: [8, 6, 5]; [7, 4, 9]; [6, 8, 7]. Penugasan optimal: P1→T3, P2→T2, P3→T1 dengan biaya minimum $Z^* = 15$.</li><li>Latihan: Daftar keenam susunan biaya pada $M_{3A}$. Kunci: P1→T1, P2→T2, P3→T3=19, P1→T1, P2→T3, P3→T2=25, P1→T2, P2→T1, P3→T3=20, P1→T2, P2→T3, P3→T1=21, P1→T3, P2→T1, P3→T2=20, P1→T3, P2→T2, P3→T1=15.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pencacahan eksplisit khusus $n \le 3$ (maksimal $n=4$ sebagai batas manual).</p>
<h4>Keterkaitan</h4>
<p>Diperdalam dengan contoh terhitung di Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan pencacahan lebih awal setelah menemukan satu susunan bernilai rendah.</p>
</details>

<details><summary><h3>B. Contoh tiga pekerja</h3></summary>
<p><strong>Brief:</strong> Menghitung lengkap keenam nilai biaya dan menentukan satu atau lebih susunan optimum.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuat tabel rekap pencacahan dan menarik nilai minimum secara eksak.</p>
<h4>Poin bahasan</h4>
<ul><li>Catat tiap permutasi dalam satu baris tabel beserta rincian tiga biayanya.</li><li>Tandai baris dengan biaya terkecil sebagai optimum.</li><li>Periksa apakah ada optimum alternatif (nilai minimum muncul lebih dari sekali).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimum alternatif terjadi bila dua permutasi berbeda $\pi_1 \ne \pi_2$ sama-sama mencapai $Z^*$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* = \min_{\pi \in S_3} \sum_{i=1}^3 c_{i,\pi(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{3B}$ ([10, 12, 9]; [14, 11, 13]; [8, 15, 12]), nilai seluruh permutasi: P1→T1, P2→T2, P3→T3=33, P1→T1, P2→T3, P3→T2=38, P1→T2, P2→T1, P3→T3=38, P1→T2, P2→T3, P3→T1=33, P1→T3, P2→T1, P3→T2=38, P1→T3, P2→T2, P3→T1=28. Minimum: P1→T3, P2→T2, P3→T1 dengan $Z^* = 28$.</li><li>Latihan: Berapa selisih antara susunan termahal dan termurah pada $M_{3B}$? Kunci: $38 - 28 = 10$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Studi pencacahan penuh matriks $3\times 3$.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan batas komputasi yang dibahas pada Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan nilai yang salah karena baris tabel permutasi tidak rapi.</p>
</details>

<details><summary><h3>C. Batas cara ini</h3></summary>
<p><strong>Brief:</strong> Menghitung ledakan faktorial $n!$ untuk menjelaskan ketidakpraktisan pencacahan pada masalah dunia nyata.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pertumbuhan $n!$ dan memahami kebutuhan algoritma polinomial seperti Hungarian.</p>
<h4>Poin bahasan</h4>
<ul><li>$3!=6$, $4!=24$, $5!=120$, $6!=720$, dan $10!=3.628.800$.</li><li>Pada $n=20$, jumlah permutasi melampaui $2,43\times 10^{18}$.</li><li>Algoritma Hungarian berjalan dalam waktu polinomial $O(n^3)$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompleksitas faktorial $O(n!)$ berarti penambahan satu pekerja mengalikan waktu hitung sebesar $n$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perbandingan langkah: pencacahan $O(n!)$ vs metode Hungarian $O(n^3)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $n=10$, pencacahan butuh $3.628.800$ evaluasi, sedangkan $n^3 = 1.000$ operasi skala dasar.</li><li>Latihan: Berapa rasio jumlah susunan $n=6$ dibanding $n=4$? Kunci: $720/24 = 30$ kali lipat.</li></ul>
<h4>Batas Cakupan</h4>
<p>Motivasi efisiensi algoritma; pembuktian kompleksitas formal dibahas di Matematika Diskrit.</p>
<h4>Keterkaitan</h4>
<p>Memotivasi peralihan ke metode Hungarian di Bab 4; Sumber: Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira komputer biasa mampu mencacah semua susunan hingga $n=30$ dalam hitungan detik.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menetapkan kapan pencacahan sederhana masih layak dipakai (validasi kecil) dan kapan wajib memakai Hungarian.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memilih metode penyelesaian sesuai ukuran $n$ matriks.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencacahan berguna untuk $n \le 3$ dan sebagai alat verifikasi kunci jawaban.</li><li>Untuk $n \ge 4$, metode Hungarian jauh lebih cepat dan minim galat hitung manual.</li><li>Kedua metode wajib memberi nilai $Z^*$ yang sama persis pada masalah yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesepadanan solusi menjamin $Z^*_{\mathrm{cacah}} = Z^*_{\mathrm{Hungarian}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambang praktis manual: $n \le 3$ (pencacahan), $n \ge 4$ (Hungarian).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Memverifikasi hasil Hungarian $M_{3A}$ ($Z^*=15$) menggunakan 6 permutasi.</li><li>Latihan: Untuk $n=5$ ($120$ permutasi), metode mana lebih efisien? Kunci: Metode Hungarian ($O(n^3)$).</li></ul>
<h4>Batas Cakupan</h4>
<p>Kriteria pemilihan metode kerja.</p>
<h4>Keterkaitan</h4>
<p>Menutup analisis pencacahan sebelum langkah teknis pencatatan di Subbab E; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pencacahan untuk soal $n=5$ saat ujian atau kerja lapangan manual.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menyajikan hasil pencacahan dalam format laporan ringkas yang mudah diaudit.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mendokumentasikan daftar kandidat, peringkat biaya, dan keputusan final.</p>
<h4>Poin bahasan</h4>
<ul><li>Cantumkan matriks awal sebagai acuan tetap.</li><li>Tulis pasangan terpilih beserta biaya per pasangan dan totalnya.</li><li>Sertakan margin penghematan dibanding rata-rata semua susunan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya rata-rata permutasi $\bar{Z}$ sama dengan jumlah seluruh entri matriks dibagi $n$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\bar{Z} = \frac{1}{n}\sum_{i=1}^n\sum_{j=1}^n c_{ij}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{3A}$, jumlah semua entri $= 60$, sehingga $\bar{Z} = 60/3 = 20$. Optimum $Z^* = 15$ menghemat $5$ dibanding rata-rata.</li><li>Latihan: Cek rata-rata biaya 6 permutasi $M_{3B}$ dari rumus cepat. Kunci: Jumlah entri $= 104$, maka $\bar{Z} = 104/3 = 34{,}67$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Dokumentasi pencacahan dan rumus cepat rata-rata.</p>
<h4>Keterkaitan</h4>
<p>Penutup Bab 3 sebelum memasuki Bab 4 (Metode Hungarian); Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan bahwa rata-rata semua permutasi selalu tepat sama dengan $\frac{1}{n}\sum c_{ij}$.</p>
</details>

</details>

<details><summary><h2>Bab 4: Langkah awal metode Hungarian</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai algoritma Hungarian (Kuhn–Munkres) dengan langkah reduksi baris untuk menciptakan minimal satu angka nol di setiap baris tanpa mengubah penugasan optimal.</p>

<details><summary><h3>A. Mengurangi nilai baris</h3></summary>
<p><strong>Brief:</strong> Menjelaskan prinsip invarian solusi optimal ketika setiap entri baris dikurangi konstanta $r_i$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung $r_i = \min_j c_{ij}$ dan menyusun matriks reduksi baris $C'$.</p>
<h4>Poin bahasan</h4>
<ul><li>Pengurangan konstanta per baris menurunkan total biaya semua permutasi sebesar $r_i$ yang sama.</li><li>Karena setiap permutasi memilih tepat satu sel di baris $i$, urutan peringkat solusi tidak berubah.</li><li>Setiap baris hasil reduksi pasti memuat minimal satu nol dan tidak memiliki entri negatif.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Minimum baris $r_i = \min_j c_{ij}$ dan entri tereduksi baris $c'_{ij} = c_{ij} - r_i \ge 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$c'_{ij} = c_{ij} - \min_{1\le k\le n} c_{ik}$, dengan $Z(C) = Z(C') + \sum_{i=1}^n r_i$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{4A}$: [14, 5, 8, 7]; [2, 12, 6, 5]; [7, 8, 3, 9]; [2, 4, 6, 10]. Minimum baris $r_i = [5, 2, 3, 2]$ menghasilkan [9, 0, 3, 2]; [0, 10, 4, 3]; [4, 5, 0, 6]; [0, 2, 4, 8]. Minimum kolom $k_j = [0, 0, 0, 2]$ menghasilkan [9, 0, 3, 0]; [0, 10, 4, 1]; [4, 5, 0, 4]; [0, 2, 4, 6]. Optimum asli: P1→T2, P2→T4, P3→T3, P4→T1 ($Z^* = 15$).</li><li>Latihan: Hitung jumlah reduksi baris $\sum r_i$ untuk $M_{4A}$. Kunci: $5+2+3+2=12$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Tahap reduksi baris saja; reduksi kolom dilanjutkan pada Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada contoh lengkap di Subbab B; Sumber: Kuhn (1955); Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangi baris dengan nilai maksimum alih-alih nilai minimum baris.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Mengerjakan reduksi baris langkah demi langkah pada matriks biaya $4\times 4$.</p>
<h4>Tujuan</h4>
<p>Pembaca terampil mengurangi seluruh elemen baris secara konsisten tanpa salah hitung.</p>
<h4>Poin bahasan</h4>
<ul><li>Catat nilai $r_i$ di samping kanan setiap baris sebelum melakukan pengurangan.</li><li>Periksa ulang agar setiap baris memiliki paling sedikit satu nol.</li><li>Pastikan seluruh entri $c'_{ij} \ge 0$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Vektor reduksi baris $\mathbf{r}=(r_1,r_2,r_3,r_4)$ menjadi batas bawah awal biaya total.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* \ge \sum_{i=1}^n r_i$ karena seluruh biaya sisa $c'_{ij} \ge 0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{4B}$: [8, 10, 17, 9]; [13, 14, 16, 12]; [11, 13, 15, 10]; [9, 12, 18, 11]. Minimum baris $r_i = [8, 12, 10, 9]$ menghasilkan [0, 2, 9, 1]; [1, 2, 4, 0]; [1, 3, 5, 0]; [0, 3, 9, 2]. Minimum kolom $k_j = [0, 2, 4, 0]$ menghasilkan [0, 0, 5, 1]; [1, 0, 0, 0]; [1, 1, 1, 0]; [0, 1, 5, 2]. Optimum asli: P1→T2, P2→T3, P3→T4, P4→T1 ($Z^* = 45$).</li><li>Latihan: Berapakah batas bawah awal dari reduksi baris $M_{4B}$? Kunci: $8+12+10+9=39$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Reduksi baris $4\times 4$ sebagai langkah pertama Hungarian.</p>
<h4>Keterkaitan</h4>
<p>Divalidasi keabsahannya pada Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperbarui satu sel di ujung kanan baris saat mengurangi nilai $r_i$.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memverifikasi invariansi selisih entri antar-kolom setelah reduksi baris.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengecek apakah reduksi baris dijalankan benar tanpa salah aritmetika.</p>
<h4>Poin bahasan</h4>
<ul><li>Cek $c'_{ij} \ge 0$ untuk seluruh $n^2$ sel.</li><li>Cek tiap baris memuat minimal satu angka $0$.</li><li>Uji selisih: $c'_{i,a} - c'_{i,b}$ wajib sama dengan $c_{i,a} - c_{i,b}$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas bawah reduksi $L_r = \sum_{i=1}^n r_i$ tidak boleh melebihi biaya optimum asli $Z^*$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi: $\min_j c'_{ij} = 0$ untuk setiap $i \in \{1,\dots,n\}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{4B}$ baris 1 ($[8,10,17,9]$ dikurangi $8$): $[0,2,9,1]$. Selisih kolom 2–1 tetap $10-8=2$.</li><li>Latihan: Jika suatu baris sesudah reduksi berisi $[2,4,6,3]$, apa kesalahannya? Kunci: Belum dikurangi minimum sebenarnya ($2$).</li></ul>
<h4>Batas Cakupan</h4>
<p>Verifikasi aritmetika tahap reduksi baris.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan kesimpulan sebelum Bab 5; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan muncul angka negatif di matriks reduksi baris.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menjelaskan mengapa reduksi baris belum cukup untuk menjamin ketersediaan nol di setiap kolom.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi kolom tanpa angka nol pasca reduksi baris.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika semua minimum baris terletak pada kolom yang sama, kolom lain tetap positif.</li><li>Angka nol di baris menunjukkan pilihan termurah bagi pekerja, tetapi bukan tentu bebas benturan.</li><li>Oleh karena itu, reduksi kolom mutlak diperlukan sebagai tahap kedua.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kolom tanpa nol memiliki minimum kolom $k_j = \min_i c'_{ij} > 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika terdapat $j$ dengan $k_j > 0$, lanjutkan ke tahap reduksi kolom $c''_{ij} = c'_{ij} - k_j$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{4A}$, pasca reduksi baris $[9,0,3,2; 0,10,4,3; 4,5,0,6; 0,2,4,8]$, kolom 4 tidak memiliki nol ($k_4=2$).</li><li>Latihan: Berapakah nilai $k_j$ pada $M_{4B}$ setelah reduksi baris? Kunci: $k_1=0, k_2=2, k_3=4, k_4=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Penjelasan transisi dari reduksi baris ke reduksi kolom.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung ke Bab 5; Sumber: Munkres (1957); Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mencari garis penutup nol sebelum seluruh kolom memiliki minimal satu nol.</p>
</details>

<details><summary><h3>E. Latihan menyusun matriks biaya</h3></summary>
<p><strong>Brief:</strong> Latihan menyiapkan matriks $4\times 4$ baru dan melakukan reduksi baris awal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengerjakan reduksi baris secara mandiri dari nol hingga batas bawah $L_r$.</p>
<h4>Poin bahasan</h4>
<ul><li>Tulis ulang matriks rapi dengan jarak antar-kolom yang jelas.</li><li>Hitung dan catat $r_1$ hingga $r_4$.</li><li>Tandai setiap nol yang terbentuk dengan lingkaran tipis atau warna.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas bawah baris $L_r = \sum r_i$ akan dijumlahkan dengan batas bawah kolom $L_c = \sum k_j$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$L_{\mathrm{total}} = \sum r_i + \sum k_j \le Z^*$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{5A}$ ([11, 7, 10, 17]; [13, 21, 7, 11]; [13, 13, 15, 13]; [18, 10, 13, 16]), $r = [7, 7, 13, 10]$ sehingga $L_r = 37$.</li><li>Latihan: Tulis baris 1 hasil reduksi $M_{5A}$. Kunci: $[4, 0, 3, 10]$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan mandiri reduksi baris.</p>
<h4>Keterkaitan</h4>
<p>Menguatkan penguasaan sebelum Subbab F; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menjumlahkan seluruh $r_i$ untuk cek batas bawah biaya.</p>
</details>

<details><summary><h3>F. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Menguji apakah setelah reduksi baris saja sudah terdapat penugasan nol independen (jarang terjadi).</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menilai apakah matriks sudah memiliki tepat $n$ nol di baris dan kolom berbeda.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika sudah ada $n$ nol independen pasca reduksi baris, solusi langsung optimal.</li><li>Cek biaya totalnya terhadap matriks asli untuk memastikan $Z^* = L_r$.</li><li>Bila belum ada $n$ nol independen, lanjutkan ke reduksi kolom (Bab 5).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Nol independen berarti dua nol terpilih tidak berbagi baris maupun kolom yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat berhenti awal: ada permutasi $\pi$ sehingga $c'_{i,\pi(i)} = 0$ untuk semua $i$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{4A}$, tidak ada nol di kolom 4 sehingga belum mungkin berhenti pasca reduksi baris.</li><li>Latihan: Kapan reduksi kolom menghasilkan vektor nol $[0,0,0,0]$? Kunci: Ketika setiap kolom sudah memiliki minimal satu nol setelah reduksi baris.</li></ul>
<h4>Batas Cakupan</h4>
<p>Uji berhenti dini pasca reduksi baris.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 4 menuju Bab 5; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira adanya $n$ nol total di matriks selalu menjamin adanya $n$ nol independen.</p>
</details>

</details>

<details><summary><h2>Bab 5: Mengurangi nilai kolom</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntaskan pembentukan matriks biaya tereduksi penuh (biaya peluang) dengan mengurangi setiap kolom matriks hasil Bab 4 oleh nilai minimum kolomnya.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Melaksanakan reduksi kolom berurutan setelah reduksi baris pada matriks $4\times 4$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung $k_j = \min_i c'_{ij}$ dan menyusun matriks $C''$.</p>
<h4>Poin bahasan</h4>
<ul><li>Ambil matriks $C'$ (bukan matriks asli $C$).</li><li>Cari minimum tiap kolom $j=1,\dots,n$.</li><li>Kurangkan seluruh elemen kolom $j$ dengan $k_j$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Minimum kolom $k_j = \min_i c'_{ij}$ dan matriks biaya peluang $c''_{ij} = c'_{ij} - k_j \ge 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$c''_{ij} = c'_{ij} - \min_{1\le p\le n} c'_{pj}$; batas bawah baru $L = \sum r_i + \sum k_j$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{5A}$: [11, 7, 10, 17]; [13, 21, 7, 11]; [13, 13, 15, 13]; [18, 10, 13, 16]. Minimum baris $r_i = [7, 7, 13, 10]$ menghasilkan [4, 0, 3, 10]; [6, 14, 0, 4]; [0, 0, 2, 0]; [8, 0, 3, 6]. Minimum kolom $k_j = [0, 0, 0, 0]$ menghasilkan [4, 0, 3, 10]; [6, 14, 0, 4]; [0, 0, 2, 0]; [8, 0, 3, 6]. Optimum asli: P1→T1, P2→T3, P3→T4, P4→T2 ($Z^* = 41$).</li><li>Latihan: Berapakah batas bawah total $L = L_r + L_c$ pada $M_{5A}$? Kunci: $L_r=37$, $L_c=0+0+0+0=0$, sehingga $L=37$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Tahap reduksi kolom dari matriks hasil reduksi baris.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan langsung prosedur Bab 4; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil nilai minimum kolom dari matriks asli $C$ alih-alih matriks reduksi baris $C'$.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memverifikasi sifat bahwa setiap baris dan setiap kolom kini memuat setidaknya satu nol.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji keutuhan matriks tereduksi penuh sebelum menutup garis.</p>
<h4>Poin bahasan</h4>
<ul><li>Pastikan seluruh elemen $c''_{ij} \ge 0$.</li><li>Pastikan tiap baris punya $\ge 1$ nol.</li><li>Pastikan tiap kolom punya $\ge 1$ nol.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks tereduksi penuh $C''$ memuat biaya peluang non-negatif untuk seluruh pasangan $(i,j)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian total: $Z(C) = Z(C'') + \sum_{i=1}^n r_i + \sum_{j=1}^n k_j$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{5A}$, semua 4 baris dan 4 kolom terkonfirmasi memiliki minimal satu nol.</li><li>Latihan: Apakah reduksi kolom dapat menghilangkan nol di baris? Kunci: Tidak, sebab $k_j = 0$ untuk setiap kolom yang sudah punya nol.</li></ul>
<h4>Batas Cakupan</h4>
<p>Audit matriks pasca reduksi kolom.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan uji garis penutup di Bab 6; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangi kolom yang sudah memiliki nol dengan nilai selain nol sehingga muncul negatif.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menginterpretasikan arti angka nol pada matriks $C''$ sebagai pasangan tanpa biaya peluang tambahan.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami bahwa nol berarti pasangan tersebut bernilai optimal relatif terhadap batas bawah $L$.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika $n$ nol independen dapat dipilih, maka $Z(C'') = 0$ sehingga $Z^* = L$.</li><li>Nilai positif $c''_{ij} > 0$ adalah penalti minimum bila pasangan $(i,j)$ terpaksa dipakai.</li><li>Jika nol belum cukup untuk penugasan penuh, masuk ke Bab 6 (garis penutup).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penalti relatif $c''_{ij}$ menyatakan tambahan biaya di atas batas bawah $L$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* = L$ jika dan hanya jika ada penugasan sah seluruhnya pada entri bernilai $0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{5A}$, $Z^* = 41$ dibanding $L=37$, menunjukkan selisih penalti $4$ yang perlu diselesaikan dengan perbaikan matriks.</li><li>Latihan: Pada $M_{4A}$, $L_r=12, L_c=2$ ($L=14$) sedangkan $Z^*=15$; apakah reduksi awal langsung optimal? Kunci: Tidak, perlu iterasi penutupan garis dan perbaikan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Interpretasi biaya peluang matriks tereduksi.</p>
<h4>Keterkaitan</h4>
<p>Menutup logika dasar reduksi awal; Sumber: Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira $L = \sum r_i + \sum k_j$ selalu tepat sama dengan $Z^*$.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Mendokumentasikan matriks $C''$ dan daftar angka $r_i, k_j$ secara rapi untuk iterasi berikutnya.</p>
<h4>Tujuan</h4>
<p>Pembaca terbiasa mencatat matriks antara dengan rapi sehingga bebas salah baca.</p>
<h4>Poin bahasan</h4>
<ul><li>Tulis angka reduksi $r_i$ di tepi kanan dan $k_j$ di tepi bawah.</li><li>Lingkari seluruh nol yang tersedia agar mudah dihitung saat menutup garis.</li><li>Simpan matriks asli $C$ di halaman terpisah untuk menghitung $Z^*$ akhir.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Catatan kerja terstruktur memuat $(C, \mathbf{r}, \mathbf{k}, C'')$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rekonsiliasi batas bawah: $L = \mathbf{1}^T \mathbf{r} + \mathbf{1}^T \mathbf{k}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $M_{4B}$: $L_r = 39$, $L_c = 6$, sehingga $L = 45$ dicatat sebagai referensi batas bawah.</li><li>Latihan: Mengapa matriks asli $C$ tidak boleh dicoret atau dihapus? Kunci: Diperlukan untuk menjumlahkan biaya penugasan akhir.</li></ul>
<h4>Batas Cakupan</h4>
<p>Standar kerapian kertas kerja metode Hungarian.</p>
<h4>Keterkaitan</h4>
<p>Memudahkan proses penutupan garis di Bab 6; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menimpa angka asli matriks $C$ sehingga biaya total final tidak bisa dihitung ulang.</p>
</details>

<details><summary><h3>E. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Mengecek keberadaan $n$ nol independen langsung dari matriks tereduksi penuh.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan matriks yang langsung selesai dari matriks yang butuh penutupan garis.</p>
<h4>Poin bahasan</h4>
<ul><li>Pilih baris dengan jumlah nol paling sedikit terlebih dahulu.</li><li>Coret baris dan kolom nol yang dipilih lalu ulangi.</li><li>Jika berhasil memilih $n$ nol, penugasan selesai dan optimal.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah maksimum nol independen $\nu$ dibandingkan terhadap dimensi matriks $n$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Berhenti jika $\nu = n$; lanjut ke Bab 6 jika $\nu < n$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{4B}$, periksa apakah 4 nol independen sudah ada. Optimum aslinya P1→T2, P2→T3, P3→T4, P4→T1 ($Z^* = 45$).</li><li>Latihan: Jika pada matriks $4\times 4$ maksimal hanya 3 nol independen bisa dipilih, apa langkah berikutnya? Kunci: Tutup semua nol dengan garis minimum (Bab 6).</li></ul>
<h4>Batas Cakupan</h4>
<p>Uji kecukupan nol pasca reduksi baris–kolom.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 5 menuju Bab 6; Sumber: Kuhn (1955).</p>
<h4>Kesalahan umum</h4>
<p>Memilih nol yang bertabrakan kolom sehingga mengira solusi sudah lengkap.</p>
</details>

</details>

<details><summary><h2>Bab 6: Menutup angka nol dengan garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teorema König tentang jumlah garis lurus minimum (horizontal/vertikal) untuk menutup seluruh angka nol pada matriks tereduksi.</p>

<details><summary><h3>A. Jumlah garis minimum</h3></summary>
<p><strong>Brief:</strong> Menyatakan kriteria keoptimalan berdasarkan kesamaan jumlah garis penutup minimum dengan dimensi $n$.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami teorema König: jumlah garis minimum sama dengan ukuran penugasan nol maksimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Tarik garis lurus horizontal atau vertikal seminimal mungkin hingga tidak ada nol terbuka.</li><li>Jika jumlah garis $k = n$, maka pasti terdapat penugasan optimal penuh pada angka nol.</li><li>Jika $k < n$, matriks wajib diperbaiki (Bab 7).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Parameter $k$ menyatakan banyaknya garis horizontal dan vertikal minimum yang menutup semua nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kriteria optimal (Teorema König): $k = n \iff$ penugasan optimal telah tercapai.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{6A}$: [250, 400, 350]; [400, 600, 350]; [200, 400, 250]. Minimum baris $r_i = [250, 350, 200]$ menghasilkan [0, 150, 100]; [50, 250, 0]; [0, 200, 50]. Minimum kolom $k_j = [0, 150, 0]$ menghasilkan [0, 0, 100]; [50, 100, 0]; [0, 50, 50]. Optimum asli: P1→T2, P2→T3, P3→T1 ($Z^* = 950$). Setelah reduksi baris dan kolom, periksa apakah 3 garis diperlukan.</li><li>Latihan: Pada matriks $4\times 4$, jika semua nol tertutup oleh $k=3$ garis, sudah optimalkah? Kunci: Belum ($k=3<4$); lanjutkan ke perbaikan matriks.</li></ul>
<h4>Batas Cakupan</h4>
<p>Konsep jumlah garis minimum; prosedur koreksi dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada contoh nyata di Subbab B; Sumber: König (1931); Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menarik garis secara serampangan hingga jumlah garis berlebih ($k=n$) padahal seharusnya bisa $k<n$.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Memperagakan algoritma penandaan (ticking) untuk menjamin garis yang ditarik benar-benar minimum.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan prosedur penandaan baris–kolom secara mekanis tanpa mengandalkan tebakan visual.</p>
<h4>Poin bahasan</h4>
<ul><li>Tandai setiap baris yang tidak memiliki nol terpilih.</li><li>Tandai setiap kolom yang memuat nol pada baris bertanda.</li><li>Tandai setiap baris yang memiliki nol terpilih pada kolom bertanda; ulangi hingga berhenti.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis penutup minimum terdiri atas **baris tidak bertanda** dan **kolom bertanda**.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah garis $k = |\text{baris tak bertanda}| + |\text{kolom bertanda}|$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{6B}$: [14, 11, 7]; [10, 16, 12]; [13, 9, 15]. Minimum baris $r_i = [7, 10, 9]$ menghasilkan [7, 4, 0]; [0, 6, 2]; [4, 0, 6]. Minimum kolom $k_j = [0, 0, 0]$ sehingga matriks sudah siap. Optimum asli: P1→T3, P2→T1, P3→T2 ($Z^* = 26$).</li><li>Latihan: Mengapa garis ditarik pada baris yang *tidak* bertanda? Kunci: Karena seluruh nol di baris bertanda pasti berada pada kolom bertanda sehingga tidak ada nol tersisa terbuka.</li></ul>
<h4>Batas Cakupan</h4>
<p>Prosedur penandaan sistematis Munkres.</p>
<h4>Keterkaitan</h4>
<p>Diverifikasi pada Subbab C; Sumber: Munkres (1957); Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menarik garis pada baris bertanda dan kolom tak bertanda (terbalik dari aturan).</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memverifikasi dua syarat penutup garis valid: lengkap (semua nol tertutup) dan benar-benar minimum.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan tidak ada nol yang tertinggal maupun garis yang mubazir.</p>
<h4>Poin bahasan</h4>
<ul><li>Pindai baris demi baris: pastikan setiap nol dilalui minimal satu garis.</li><li>Cek tiap garis: apakah menghapusnya menyisakan nol terbuka? Bila tidak, garis itu berlebih.</li><li>Pastikan jumlah garis $k$ sama persis dengan jumlah nol independen maksimum $\nu$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dualisme penugasan menyatakan $\nu = k$ selalu berlaku untuk setiap matriks biner.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Validasi: (1) nol terbuka $= 0$, (2) $\nu = k$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika ditemukan 3 nol independen dan seluruh nol tertutup 3 garis, terbukti $\nu = k = 3$ (optimal untuk $3\times 3$).</li><li>Latihan: Bila ada 4 garis dipakai pada matriks $4\times 4$ tetapi hanya 3 nol independen ditemukan, apa kesimpulannya? Kunci: Penutupan belum minimum; gunakan metode penandaan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Validasi kelengkapan dan keminimalan garis penutup.</p>
<h4>Keterkaitan</h4>
<p>Menopang kesimpulan Bab 6; Sumber: Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan satu nol terpencil di sudut matriks saat menarik garis.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum keputusan cabang algoritma setelah nilai $k$ diketahui.</p>
<h4>Tujuan</h4>
<p>Pembaca tahu tindakan eksak untuk kedua kasus ($k=n$ dan $k<n$).</p>
<h4>Poin bahasan</h4>
<ul><li>Kasus $k=n$: hentikan iterasi dan baca penugasan nol (Bab 8).</li><li>Kasus $k<n$: cari elemen terkecil tak tertutup $\theta$ untuk memperbaiki matriks (Bab 7).</li><li>Tidak boleh menarik garis diagonal karena melanggar struktur baris–kolom.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai ambang keputusan adalah $n - k$, yakni kekurangan nol independen saat ini.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kekurangan penugasan $= n - k \ge 0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada matriks $4\times 4$ dengan $k=3$, kekurangan $4-3=1$ nol independen harus diciptakan.</li><li>Latihan: Bolehkah menarik garis diagonal untuk menghemat garis? Kunci: Tidak boleh; hanya garis horizontal dan vertikal yang sah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Keputusan alur algoritma Hungarian.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 6 ke perbaikan matriks Bab 7; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menarik garis diagonal sehingga jumlah garis tampak lebih kecil dari sebenarnya.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Mencatat posisi garis horizontal, garis vertikal, serta elemen yang belum tertutup garis.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan tiga kategori sel: tak tertutup, tertutup 1 garis, dan perpotongan 2 garis.</p>
<h4>Poin bahasan</h4>
<ul><li>Catat indeks baris/kolom yang dilalui garis.</li><li>Pisahkan sel tak tertutup sebagai kandidat pencarian $\theta$.</li><li>Tandai sel perpotongan garis karena akan ditambah $\theta$ pada Bab 7.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tiga himpunan sel: $U$ (0 garis), $S_1$ (1 garis), dan $S_2$ (perpotongan 2 garis).</p>
<h4>Rumus &amp; prosedur</h4>
<p>$|U| + |S_1| + |S_2| = n^2$ mencakup seluruh matriks.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika 2 garis horizontal dan 1 garis vertikal ditarik pada matriks $4\times 4$, maka $|U|=2\times 3=6$, $|S_2|=2\times 1=2$, dan $|S_1|=16-6-2=8$.</li><li>Latihan: Cek $|U|, |S_1|, |S_2|$ bila 1 baris dan 1 kolom digaris pada matriks $3\times 3$. Kunci: $|U|=4, |S_2|=1, |S_1|=4$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Klasifikasi sel matriks pasca penutupan garis.</p>
<h4>Keterkaitan</h4>
<p>Menjadi input langsung Bab 7; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Salah menggolongkan sel perpotongan sebagai sel tertutup satu garis.</p>
</details>

</details>

<details><summary><h2>Bab 7: Memperbaiki matriks</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan langkah pembaruan matriks Hungarian ketika $k < n$ menggunakan elemen terkecil tak tertutup $\theta$ hingga tercipta nol baru tanpa menghasilkan nilai negatif.</p>

<details><summary><h3>A. Mengurangi dan menambah nilai</h3></summary>
<p><strong>Brief:</strong> Merumuskan aturan pembaruan tiga kategori sel matriks dengan nilai $\theta > 0$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan operasi $-\theta$, tetap, dan $+\theta$ secara tepat pada ketiga himpunan sel.</p>
<h4>Poin bahasan</h4>
<ul><li>Cari $\theta = \min_{(i,j)\in U} c_{ij} > 0$ dari seluruh sel tak tertutup.</li><li>Kurangkan $\theta$ pada semua sel tak tertutup ($U$).</li><li>Tambahkan $\theta$ pada sel perpotongan dua garis ($S_2$); biarkan sel satu garis ($S_1$) tetap.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai penyesuaian $\theta$ adalah biaya sisa positif terkecil di luar garis penutup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$c^{\mathrm{baru}}_{ij} = c_{ij}-\theta$ untuk $(i,j)\in U$; $c_{ij}$ untuk $S_1$; $c_{ij}+\theta$ untuk $S_2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{7A}$: [10, 19, 8, 15]; [10, 18, 7, 17]; [13, 16, 9, 14]; [12, 19, 8, 18]. Minimum baris $r_i = [8, 7, 9, 8]$ menghasilkan [2, 11, 0, 7]; [3, 11, 0, 10]; [4, 7, 0, 5]; [4, 11, 0, 10]. Minimum kolom $k_j = [2, 7, 0, 5]$ menghasilkan [0, 4, 0, 2]; [1, 4, 0, 5]; [2, 0, 0, 0]; [2, 4, 0, 5]. Optimum asli: P1→T4, P2→T1, P3→T2, P4→T3 ($Z^* = 49$).</li><li>Latihan: Mengapa $\theta$ wajib bernilai positif? Kunci: Karena seluruh nol telah tertutup garis, sehingga semua sel di $U$ bernilai $>0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Langkah pembaruan matriks Hungarian; penentuan penugasan akhir di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan klasifikasi sel Bab 6E; Sumber: Munkres (1957); Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangi sel yang tertutup satu garis atau lupa menambahkan $\theta$ pada sel perpotongan.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menerapkan perbaikan matriks secara lengkap pada contoh $4\times 4$ hingga mencapai kondisi optimal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu melaksanakan satu siklus penuh perbaikan dan menarik ulang garis penutup.</p>
<h4>Poin bahasan</h4>
<ul><li>Selesaikan reduksi baris–kolom lalu identifikasi $k < n$.</li><li>Hitung $\theta$, terapkan pembaruan ke seluruh $n^2$ sel.</li><li>Tarik ulang garis penutup minimum untuk mengecek apakah $k=n$ sudah tercapai.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kenaikan batas bawah setiap iterasi tepat sebesar $(n - k)\theta > 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$L_{\mathrm{baru}} = L_{\mathrm{lama}} + (n - k)\theta$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{7B}$: [90, 75, 75, 80]; [35, 85, 55, 65]; [125, 95, 90, 105]; [45, 110, 95, 115]. Minimum baris $r_i = [75, 35, 90, 45]$ menghasilkan [15, 0, 0, 5]; [0, 50, 20, 30]; [35, 5, 0, 15]; [0, 65, 50, 70]. Minimum kolom $k_j = [0, 0, 0, 5]$ menghasilkan [15, 0, 0, 0]; [0, 50, 20, 25]; [35, 5, 0, 10]; [0, 65, 50, 65]. Optimum asli: P1→T2, P2→T4, P3→T3, P4→T1 ($Z^* = 275$).</li><li>Latihan: Jika $n=4, k=3$ dan $\theta=15$, berapa kenaikan batas bawah biaya? Kunci: $(4-3)\times 15 = 15$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Iterasi penuh perbaikan matriks $4\times 4$.</p>
<h4>Keterkaitan</h4>
<p>Diperiksa konsistensinya pada Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menarik kesimpulan dari garis lama alih-alih menarik ulang garis pada matriks baru.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memverifikasi keutuhan matriks pasca perbaikan agar bebas entri negatif dan tetap ekuivalen.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji apakah operasi $-\theta / +\theta$ tidak merusak kesepadanan solusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Pastikan seluruh sel tetap $\ge 0$ (nilai $-\theta$ dilakukan hanya terhadap sel $\ge \theta$).</li><li>Pastikan muncul minimal satu nol baru di himpunan $U$.</li><li>Pastikan tidak ada nol pada sel $S_1$ yang berubah menjadi non-nol.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Operasi ini setara dengan mengurangi semua baris tak tertutup sebesar $\theta$ lalu menambah semua kolom tertutup sebesar $\theta$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total perubahan biaya tiap permutasi sah adalah konstan sebesar $(n-k)\theta$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Bila 1 nol berada di perpotongan $S_2$, nilainya naik menjadi $\theta$, membuka peluang nol baru di $U$.</li><li>Latihan: Apa pertanda pasti ada kesalahan hitung jika muncul angka negatif? Kunci: Kemungkinan $\theta$ bukan nilai terkecil atau sel tertutup ikut dikurangi.</li></ul>
<h4>Batas Cakupan</h4>
<p>Audit aritmetika pembaruan matriks.</p>
<h4>Keterkaitan</h4>
<p>Menuju kesimpulan Bab 7; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan nilai $\theta$ yang bukan minimum sehingga memunculkan angka negatif di $U$.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menjelaskan jaminan konvergensi metode Hungarian dalam jumlah iterasi berhingga.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami mengapa setiap iterasi selalu mendekatkan batas bawah menuju $Z^*$.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada matriks bilangan bulat, $(n-k)\theta \ge 1$ di setiap iterasi.</li><li>Batas bawah tidak mungkin melampaui $Z^*$ yang berhingga.</li><li>Oleh sebab itu, algoritma wajib berhenti di $k=n$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kenaikan monoton batas bawah menjamin algoritma tidak terjebak dalam lingkaran tak berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$L^{(0)} < L^{(1)} < \dots < L^{(t)} = Z^*$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika selisih $Z^* - L^{(0)} = 10$ dan biaya bulat, perbaikan berhenti maksimal dalam 10 iterasi.</li><li>Latihan: Apa yang harus dilakukan jika sesudah satu kali perbaikan ternyata masih $k < n$? Kunci: Ulangi penutupan garis dan perbaikan matriks sampai $k=n$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Intuisi konvergensi iterasi Hungarian.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan latihan mandiri Subbab E; Sumber: Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti setelah satu kali perbaikan walaupun jumlah garis masih kurang dari $n$.</p>
</details>

<details><summary><h3>E. Latihan menyusun matriks biaya</h3></summary>
<p><strong>Brief:</strong> Latihan mandiri mengidentifikasi $\theta$ dan menulis ulang matriks terbarui dengan rapi.</p>
<h4>Tujuan</h4>
<p>Pembaca terbiasa menghitung ulang semua $n^2$ sel secara teliti.</p>
<h4>Poin bahasan</h4>
<ul><li>Beri tanda * pada sel $U$ dan tanda + pada sel $S_2$ sebelum mengubah angka.</li><li>Ubah hanya sel bertanda * dan +; salin persis sel tanpa tanda.</li><li>Periksa ulang agar total nol baru bertambah di area terbuka.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penandaan visual $(-, 0, +)$ menekan risiko salah edit sel perpotongan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Operasi: $c_{ij}^* = c_{ij}-\theta$; $c_{ij}^+ = c_{ij}+\theta$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks kecil $[[0,2,5],[0,4,3],[3,6,8]]$ dengan garis di kolom 1 dan baris 3: sel $U$ adalah $[2,5;4,3]$ sehingga $\theta=2$. Sel perpotongan $(3,1)$ menjadi $3+2=5$.</li><li>Latihan: Tulis baris 1 hasil pembaruan contoh tersebut. Kunci: $[0, 0, 3]$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan prosedural penyesuaian $\theta$.</p>
<h4>Keterkaitan</h4>
<p>Menguatkan kesiapan membaca hasil di Bab 8; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menaikkan elemen di $(3,1)$ pada contoh di atas.</p>
</details>

<details><summary><h3>F. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Mengecek apakah nol baru setelah perbaikan sudah membentuk penugasan sah $n$ pasangan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memastikan matriks siap berpindah ke tahap pembacaan akhir (Bab 8).</p>
<h4>Poin bahasan</h4>
<ul><li>Tarik ulang garis penutup dari awal (abaikan garis lama).</li><li>Verifikasi apakah sudah terbentuk $k=n$.</li><li>Pastikan jumlah seluruh biaya asli pasangan terpilih sama dengan batas bawah $L_{\mathrm{akhir}}$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Syarat optimality tercapai bila $Z(C) = L_{\mathrm{akhir}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\sum_{i=1}^n c_{i,\pi^*(i)} = L_{\mathrm{akhir}}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada matriks latihan Subbab E sesudah $\theta=2$, baris 1 menjadi $[0,0,3]$ dan baris 2 menjadi $[0,2,1]$, tetap perlu satu iterasi lagi hingga 3 nol independen tercapai.</li><li>Latihan: Apakah menambah $\theta$ di $S_2$ boleh membuat nol lama menghilang? Kunci: Boleh, itu bagian alami agar nol berpindah ke pasangan yang lebih murah secara global.</li></ul>
<h4>Batas Cakupan</h4>
<p>Uji akhir kesiapan menuju Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Penutup Bab 7 sebelum pembacaan penugasan Bab 8; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Panik saat melihat satu nol di perpotongan berubah menjadi positif.</p>
</details>

</details>

<details><summary><h2>Bab 8: Membaca penugasan akhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntun pembaca memilih tepat $n$ nol independen saat $k=n$, menangani optimum alternatif, serta mengembalikan hasil ke matriks biaya asli.</p>

<details><summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Memilih $n$ nol independen dengan aturan baris/kolom paling sedikit nol terlebih dahulu.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengekstrak pasangan optimal $(P_i, T_j)$ secara sistematis tanpa benturan.</p>
<h4>Poin bahasan</h4>
<ul><li>Cari baris yang hanya memiliki tepat satu nol; pilih nol tersebut dan coret kolomnya.</li><li>Jika tidak ada baris ber-nol tunggal, cari kolom ber-nol tunggal.</li><li>Ulangi hingga tepat $n$ pasangan terpilih.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penugasan nol independen membentuk matriks permutasi $X^* = [x^*_{ij}]$ dengan $c^{\mathrm{akhir}}_{ij}=0$ bila $x^*_{ij}=1$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Solusi akhir: $\pi^*(i) = j$ jika $x^*_{ij} = 1$, dengan biaya total $Z^* = \sum_{i=1}^n c_{i,\pi^*(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{8A}$: [16, 10, 14, 11]; [14, 11, 15, 15]; [15, 15, 13, 12]; [13, 12, 14, 15]. Penugasan optimal: P1→T4, P2→T2, P3→T3, P4→T1 dengan biaya minimum $Z^* = 48$.</li><li>Latihan: Verifikasi apakah total biaya asli $M_{8A}$ benar $48$. Kunci: Jumlahkan tepat 4 sel sesuai pasangan optimal pada matriks asli.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembacaan satu solusi optimal pada matriks $k=n$.</p>
<h4>Keterkaitan</h4>
<p>Diuji dengan prosedur audit di Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memilih nol dari baris yang punya banyak nol terlebih dahulu sehingga mengunci baris lain tanpa nol tersisa.</p>
</details>

<details><summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memvalidasi keoptimalan akhir melalui kesesuaian biaya asli dan batas bawah akumulasi reduksi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan secara aritmetika bahwa tidak ada solusi yang lebih murah.</p>
<h4>Poin bahasan</h4>
<ul><li>Cek tiap baris berisi tepat 1 pilihan dan tiap kolom berisi tepat 1 pilihan.</li><li>Hitung biaya dari matriks asli $C$.</li><li>Bandingkan dengan $L_{\mathrm{akhir}} = \sum r_i + \sum k_j + \sum (n-k)\theta$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sertifikat keoptimalan tercapai bila biaya solusi asli sama persis dengan batas bawah dual $L_{\mathrm{akhir}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* = \sum_{i=1}^n c_{i,\pi^*(i)} = L_{\mathrm{akhir}}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika penjumlahan asli memberi $50$ dan batas bawah akhir $50$, solusi terbukti optimal global.</li><li>Latihan: Apa artinya jika biaya asli $52$ padahal batas bawah akhir $50$? Kunci: Terjadi salah aritmetika pada reduksi atau salah pilih entri nol.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembuktian numerik keoptimalan solusi.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat kesimpulan di Subbab C; Sumber: Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan cek silang antara biaya asli dan jumlah konstanta reduksi.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menjelaskan penanganan optimum alternatif ketika semua baris dan kolom sisa memiliki minimal dua nol.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami kebebasan memilih salah satu siklus nol saat ada lebih dari satu solusi optimal.</p>
<h4>Poin bahasan</h4>
<ul><li>Terkadang tidak ada baris/kolom ber-nol tunggal karena terjadi simetri.</li><li>Pilih satu nol bebas secara sementara lalu lanjutkan pencoretan untuk mendapat satu solusi sah.</li><li>Pilihan lain akan menghasilkan biaya total $Z^*$ yang sama persis.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Optimum majemuk memberikan fleksibilitas manajerial tanpa menambah biaya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $\pi_1^*, \pi_2^*$ keduanya hanya memakai sel nol, maka $Z(\pi_1^*) = Z(\pi_2^*) = Z^*$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada sub-matriks $[[0,0],[0,0]]$, diagonal maupun anti-diagonal sama-sama sah dan optimal.</li><li>Latihan: Dalam kondisi optimum alternatif, faktor apa yang dipakai pengambil keputusan? Kunci: Preferensi kualitatif, jadwal, atau keseimbangan beban kerja.</li></ul>
<h4>Batas Cakupan</h4>
<p>Penanganan solusi optimal majemuk.</p>
<h4>Keterkaitan</h4>
<p>Diikuti format dokumentasi di Subbab D; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap soal cacat karena ada lebih dari satu pasangan nol yang valid.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menyajikan hasil akhir dalam tabel keputusan siap pakai bagi pengambil keputusan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menulis laporan penugasan yang memuat nama pekerja, tugas, biaya individu, dan total.</p>
<h4>Poin bahasan</h4>
<ul><li>Tulis ulang nama asli (bukan sekadar indeks $i,j$).</li><li>Cantumkan biaya masing-masing pasangan.</li><li>Tampilkan baris Total Biaya Minimum $Z^*$ secara tegas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel keputusan merangkum $\{(P_i, T_{\pi^*(i)}, c_{i,\pi^*(i)})\}_{i=1}^n$ beserta $Z^*$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* = \sum_{i=1}^n c_{i,\pi^*(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: P1→T4, P2→T2, P3→T3, P4→T1; total biaya $= 48$.</li><li>Latihan: Komponen apa yang wajib ada agar tabel bisa langsung dieksekusi? Kunci: Nama pekerja, nama tugas, biaya satuan, dan total biaya.</li></ul>
<h4>Batas Cakupan</h4>
<p>Standar pelaporan akhir penugasan.</p>
<h4>Keterkaitan</h4>
<p>Ditutup oleh pemeriksaan akhir di Subbab E; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menuliskan angka $Z^*$ tanpa menyebutkan siapa mengerjakan tugas apa.</p>
</details>

<details><summary><h3>E. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Daftar periksa penutup sebelum beralih ke varian penugasan (maksimasi, tak seimbang, terlarang).</p>
<h4>Tujuan</h4>
<p>Pembaca mengonfirmasi penguasaan alur Hungarian penuh dari awal hingga akhir.</p>
<h4>Poin bahasan</h4>
<ul><li>Uji satu-ke-satu terpenuhi.</li><li>Seluruh nilai $c_{i,\pi^*(i)}$ dikutip dari tabel asli.</li><li>Semua langkah reduksi dan pembaruan konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Alur utuh: $C \to C' \to C'' \to$ tutup garis $\to$ perbaiki $\to X^* \to Z^*$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi final: $|\{x^*_{ij}=1\}| = n$ dan biaya asli cocok.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Seluruh 8 bab pertama membentuk mesin inti pemecah minimasi persegi.</li><li>Latihan: Bagaimana cara memakai mesin yang sama untuk *memaksimalkan* laba? Kunci: Transformasikan matriks menjadi biaya peluang (Bab 9).</li></ul>
<h4>Batas Cakupan</h4>
<p>Penutup inti algoritma Hungarian minimasi.</p>
<h4>Keterkaitan</h4>
<p>Jembatan ke Bab 9 (Penugasan Memaksimalkan); Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengganti simbol $\min$ menjadi $\max$ tanpa mengubah nilai matriks.</p>
</details>

</details>

<details><summary><h2>Bab 9: Penugasan memaksimalkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyesuaikan metode Hungarian untuk tujuan maksimasi (laba, skor kinerja, atau output) dengan mengubah matriks nilai menjadi matriks kehilangan peluang (regret).</p>

<details><summary><h3>A. Mengubah tanda nilai</h3></summary>
<p><strong>Brief:</strong> Mengubah masalah maksimasi menjadi minimasi menggunakan transformasi $c_{ij} = M_{\max} - v_{ij}$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun matriks biaya peluang non-negatif dari matriks keuntungan $V = [v_{ij}]$.</p>
<h4>Poin bahasan</h4>
<ul><li>Cari nilai maksimum global $M_{\max} = \max_{i,j} v_{ij}$ (atau maksimum tiap baris).</li><li>Bentuk $c_{ij} = M_{\max} - v_{ij} \ge 0$ agar semua entri tetap non-negatif.</li><li>Jalankan metode Hungarian minimasi pada $C = [c_{ij}]$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai keuntungan $v_{ij}$ ditransformasikan menjadi kerugian peluang $c_{ij} = M_{\max} - v_{ij}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\max \sum v_{ij}x_{ij} \iff \min \sum (M_{\max} - v_{ij})x_{ij}$ dengan $Z_V^* = nM_{\max} - Z_C^*$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks nilai $M_{9A}$: [40, 60, 55]; [50, 45, 65]; [35, 55, 50]. Penugasan optimal: P1→T1, P2→T3, P3→T2 dengan total maksimum $Z^* = 160$. Dengan $M_{\max}=65$, matriks biaya peluang menjadi $[[25,5,10],[15,20,0],[30,10,15]]$.</li><li>Latihan: Cek hubungan $nM_{\max} - Z_C^*$. Kunci: $3(65) - 35 = 160$ (tepat sama dengan $Z_V^*$!).</li></ul>
<h4>Batas Cakupan</h4>
<p>Transformasi maksimasi ke minimasi; syarat tak seimbang ada di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada matriks $4\times 4$ di Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil nilai optimum langsung dari matriks regret $Z_C^*$ dan lupa mengembalikannya ke matriks keuntungan asli $V$.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menyelesaikan kasus penugasan maksimasi keuntungan $4\times 4$ secara lengkap.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mentransformasikan, mereduksi, dan mengembalikan nilai total keuntungan maksimum.</p>
<h4>Poin bahasan</h4>
<ul><li>Tentukan $M_{\max} = 35$ pada $M_{9B}$.</li><li>Bentuk $c_{ij} = 35 - v_{ij}$ untuk ke-16 sel.</li><li>Pilih pasangan optimal dari $C$ lalu jumlahkan nilai aslinya pada $V$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi per baris ($c_{ij} = r_{\max,i} - v_{ij}$) juga sah dan menghemat langkah reduksi baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z_V^* = \sum_{i=1}^n v_{i,\pi^*(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks nilai $M_{9B}$: [20, 30, 25, 15]; [35, 25, 20, 30]; [28, 32, 22, 24]; [18, 26, 34, 28]. Penugasan optimal: P1→T2, P2→T1, P3→T4, P4→T3 dengan total maksimum $Z^* = 123$.</li><li>Latihan: Hitung $4(35) - Z_V^*$ untuk mendapatkan biaya peluang minimum $Z_C^*$. Kunci: $140 - 123 = 17$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Kasus numerik maksimasi $4\times 4$.</p>
<h4>Keterkaitan</h4>
<p>Diverifikasi keoptimalannya pada Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangkan $v_{ij}$ dengan $M_{\max}$ secara terbalik ($v_{ij}-M_{\max}$) sehingga semua bernilai negatif.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memverifikasi keoptimalan solusi maksimasi dengan uji identitas $Z_V^* + Z_C^* = nM_{\max}$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengecek cepat apakah transformasi dan penjumlahan keuntungan benar.</p>
<h4>Poin bahasan</h4>
<ul><li>Pastikan semua entri $c_{ij} = M_{\max} - v_{ij} \ge 0$.</li><li>Jumlahkan keuntungan asli dari pasangan terpilih.</li><li>Verifikasi identitas $Z_V^* + Z_C^* = nM_{\max}$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Identitas pelengkap memastikan tidak ada sel yang salah transformasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji tepat: $\sum v_{i,\pi^*(i)} + \sum c_{i,\pi^*(i)} = nM_{\max}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{9A}$, $160 + 35 = 195 = 3 \times 65$ (seimbang).</li><li>Latihan: Jika pada $M_{9B}$ tertulis keuntungan total $130$, cek apakah mungkin. Kunci: Cek dengan $M_{\max}$ per baris: $30+35+32+34=131$; $130$ tidak tercapai oleh satu permutasi sah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Validasi khusus transformasi maksimasi.</p>
<h4>Keterkaitan</h4>
<p>Menuju kesimpulan Bab 9; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai nilai maksimum kolom pada satu baris dan maksimum global pada baris lain secara tidak konsisten.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Membandingkan transformasi $M_{\max} - v_{ij}$ dengan transformasi negatif $-v_{ij}$.</p>
<h4>Tujuan</h4>
<p>Pembaca mengetahui alasan praktis lebih memilih $M_{\max}-v_{ij}$ saat mengerjakan manual.</p>
<h4>Poin bahasan</h4>
<ul><li>Secara matematis, $\min(-v_{ij})$ setara dengan $\max v_{ij}$.</li><li>Namun, transformasi $-v_{ij}$ menghasilkan angka negatif yang rawan salah tanda saat reduksi.</li><li>Transformasi $M_{\max}-v_{ij}$ menjaga semua nilai tetap $\ge 0$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kedua transformasi memiliki himpunan permutasi optimal yang identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\arg\max_{\pi} \sum v_{i,\pi(i)} = \arg\min_{\pi} \sum (M_{\max}-v_{i,\pi(i)})$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{9A}$, entri $65$ berubah menjadi $0$ (kehilangan peluang nol) di matriks $C$.</li><li>Latihan: Jika nilai keuntungan asli mengandung angka negatif (rugi), apakah $M_{\max}-v_{ij}$ tetap bekerja? Kunci: Ya, tetap menghasilkan $c_{ij} \ge 0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Perbandingan teknis dua cara transformasi.</p>
<h4>Keterkaitan</h4>
<p>Dilanjutkan dokumentasi hasil di Subbab E; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Takut memakai $M_{\max}-v_{ij}$ ketika terdapat nilai keuntungan negatif.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menyusun tabel pelaporan akhir penugasan maksimasi dengan mencantumkan nilai asli keuntungan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyajikan keputusan akhir tanpa membingungkan pembaca dengan angka regret.</p>
<h4>Poin bahasan</h4>
<ul><li>Tulis label satuan keuntungan/skor dengan jelas.</li><li>Sembunyikan atau pisahkan kolom regret di lampiran perhitungan.</li><li>Sorot total nilai maksimum $Z_V^*$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Nilai pelaporan akhir selalu berupa keuntungan/output asli $v_{i,\pi^*(i)}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z_V^* = \sum_{i=1}^n v_{i,\pi^*(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks nilai $M_{9A}$: [40, 60, 55]; [50, 45, 65]; [35, 55, 50]. Penugasan optimal: P1→T1, P2→T3, P3→T2 dengan total maksimum $Z^* = 160$.</li><li>Latihan: Apakah entri $v_{ij}$ tertinggi di matriks wajib terpilih dalam solusi maksimum? Kunci: Tidak selalu; sama seperti minimasi, optimasi global menyeimbangkan seluruh baris.</li></ul>
<h4>Batas Cakupan</h4>
<p>Dokumentasi akhir kasus maksimasi.</p>
<h4>Keterkaitan</h4>
<p>Penutup Bab 9 sebelum Bab 10 (Penugasan Tak Seimbang); Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan $Z_C^*$ sebagai laba maksimum kepada manajemen.</p>
</details>

</details>

<details><summary><h2>Bab 10: Penugasan tak seimbang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani situasi nyata saat jumlah pekerja tidak sama dengan jumlah tugas ($m \ne n$) dengan menambahkan baris atau kolom semu (dummy) bernilai nol.</p>

<details><summary><h3>A. Menambah baris atau kolom semu</h3></summary>
<p><strong>Brief:</strong> Menyeimbangkan matriks persegi panjang berukuran $m\times n$ menjadi $\max(m,n)\times\max(m,n)$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan apakah perlu menambah baris semu atau kolom semu serta jumlahnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika jumlah pekerja $m <$ jumlah tugas $n$, tambahkan $n-m$ baris semu (tugas tak terkerjakan).</li><li>Jika jumlah pekerja $m >$ jumlah tugas $n$, tambahkan $m-n$ kolom semu (pekerja menganggur).</li><li>Isi seluruh sel baris/kolom semu dengan biaya $0$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Entri semu (dummy) $c_{\mathrm{dummy}} = 0$ tidak memengaruhi biaya total nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dimensi persegi baru: $k = \max(m, n)$; jumlah entri semu $= |m - n|$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $3\times 4$ $M_{10A}$: [12, 10, 14, 15]; [9, 13, 16, 11]; [15, 14, 12, 17], ditambah 1 baris semu $[0,0,0,0]$ menjadi $4\times 4$. Optimum: P1→T2 ($10$), P2→T1 ($9$), P3→T3 ($12$), Dummy→T4 ($0$) ($Z^* = 31$).</li><li>Latihan: Jika ada 5 pekerja dan 3 tugas, apa yang ditambahkan? Kunci: 2 kolom semu bernilai nol.</li></ul>
<h4>Batas Cakupan</h4>
<p>Penyeimbangan matriks dengan biaya menganggur nol.</p>
<h4>Keterkaitan</h4>
<p>Diterapkan pada kasus $4\times 3$ di Subbab B; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengisi baris atau kolom semu dengan angka sangat besar ($M$) padahal seharusnya $0$.</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menyelesaikan matriks $4\times 3$ (lebih banyak pekerja daripada tugas) secara eksak.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjalankan Hungarian pada matriks yang telah ditambah kolom semu dan menafsirkan pekerja menganggur.</p>
<h4>Poin bahasan</h4>
<ul><li>Tambahkan 1 kolom semu `Dummy` berisi seluruhnya nol.</li><li>Selesaikan masalah $4\times 4$ seperti biasa.</li><li>Pekerja yang dipasangkan ke kolom `Dummy` berarti tidak ditugaskan (siaga).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penugasan ke elemen semu mengartikan pekerja siaga atau tugas tertunda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* = \sum_{i \text{ nyata}} c_{i,\pi^*(i)}$ karena kontribusi `Dummy` bernilai $0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $4\times 3$ $M_{10B}$: [7, 11, 10]; [12, 10, 8]; [9, 8, 13]; [14, 12, 15], ditambah 1 kolom semu [0; 0; 0; 0] menjadi $4\times 4$. Optimum: P1→T1 ($7$), P2→T3 ($8$), P3→T2 ($8$), P4→Dummy ($0$) dengan $Z^* = 23$.</li><li>Latihan: Pada hasil $M_{10B}$, siapa yang siaga/tidak mendapat tugas? Kunci: Pekerja yang dipasangkan ke kolom `Dummy`.</li></ul>
<h4>Batas Cakupan</h4>
<p>Kasus numerik $m > n$ dengan kolom semu.</p>
<h4>Keterkaitan</h4>
<p>Diverifikasi pada Subbab C; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan baris atau kolom secara sepihak alih-alih menambahkan dummy.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Memastikan kombinasi transformasi maksimasi dan penyeimbangan dilakukan dengan urutan yang benar.</p>
<h4>Tujuan</h4>
<p>Pembaca tahu bahwa dummy ditambahkan *sebelum* transformasi maksimasi (atau diberi nilai nol *sesudah* transformasi).</p>
<h4>Poin bahasan</h4>
<ul><li>Pada masalah **minimasi**, dummy bernilai $0$ langsung ditambahkan.</li><li>Pada masalah **maksimasi**, dummy bernilai keuntungan $0$ sehingga setelah transformasi $M_{\max}-0$ menjadi $M_{\max}$ (pilihan terburuk untuk dikosongkan).</li><li>Alternatif aman: tambahkan dummy nol langsung ke matriks biaya regret.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesalahan urutan dummy pada maksimasi dapat membuat tugas bernilai tinggi sengaja dibiarkan kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk maksimasi tak seimbang: $v_{\mathrm{dummy}} = 0 \implies c_{\mathrm{dummy}} = M_{\max} - 0 = M_{\max}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika 3 pekerja berebut 4 tugas laba, pekerja dummy bernilai $0$ sehingga tugas laba *terkecil* yang dibiarkan kosong.</li><li>Latihan: Bila dummy diisi $0$ *sesudah* berubah jadi regret pada maksimasi, apa dampaknya? Kunci: Tugas bernilai tinggi berisiko dipasangkan ke dummy!</li></ul>
<h4>Batas Cakupan</h4>
<p>Urutan kritis dummy pada kasus maksimasi.</p>
<h4>Keterkaitan</h4>
<p>Menopang kesimpulan Subbab D; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengisi dummy nol di matriks regret pada soal maksimasi.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum dampak tak seimbang pada keputusan operasional (lembur vs pekerja siaga).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan arti `Dummy` menjadi bahasa manajerial yang jelas.</p>
<h4>Poin bahasan</h4>
<ul><li>Saat $m > n$, pekerja yang masuk kolom dummy dapat dijadwalkan untuk pemeliharaan atau cadangan.</li><li>Saat $m < n$, tugas yang masuk baris dummy perlu dialihkan ke vendor luar atau jadwal berikutnya.</li><li>Jika terdapat biaya penalti nyata saat tugas tertunda, masukkan penalti tersebut menggantikan $0$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya penalti penundaan $p_j > 0$ menggantikan nilai nol pada baris dummy.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Baris dummy berpenalti: $c_{\mathrm{dummy}, j} = p_j$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{10A}$, 1 tugas jatuh ke baris dummy dengan biaya penugasan internal $0$.</li><li>Latihan: Jika menunda tugas $T3$ dikenai denda $100$, berapa isi sel `(Dummy, T3)`? Kunci: $100$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Interpretasi operasional tugas/pekerja dummy.</p>
<h4>Keterkaitan</h4>
<p>Dilengkapi latihan mandiri Subbab E; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melaporkan tugas mana yang belum terkerjakan kepada manajemen.</p>
</details>

<details><summary><h3>E. Latihan menyusun matriks biaya</h3></summary>
<p><strong>Brief:</strong> Menyusun matriks persegi dari studi kasus 3 mesin dan 4 pesanan (atau sebaliknya).</p>
<h4>Tujuan</h4>
<p>Pembaca terampil menghitung selisih $|m-n|$ dan melengkapi dimensi persegi.</p>
<h4>Poin bahasan</h4>
<ul><li>Identifikasi jumlah sumber daya $m$ dan jumlah kebutuhan $n$.</li><li>Tambahkan $|m-n|$ baris/kolom berlabel `Dummy`.</li><li>Pastikan ukuran akhir berbentuk persegi $k\times k$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Selisih dimensi $d = |m-n|$ menentukan banyaknya baris atau kolom dummy.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $m=3, n=4 \implies d=1$ baris dummy; jika $m=4, n=3 \implies d=1$ kolom dummy.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: 2 kurir dan 5 paket memerlukan $5-2=3$ baris dummy agar menjadi $5\times 5$.</li><li>Latihan: Berapa sel total matriks $5\times 5$ yang bernilai dummy pada kasus 2 kurir–5 paket? Kunci: $3\times 5 = 15$ sel dummy.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan penyiapan matriks tak seimbang.</p>
<h4>Keterkaitan</h4>
<p>Ditutup oleh pemeriksaan akhir di Subbab F; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Salah menukar baris dummy dan kolom dummy sehingga ukuran justru menjadi $3\times 5$.</p>
</details>

<details><summary><h3>F. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Memverifikasi hasil akhir matriks tak seimbang dengan menghitung hanya penugasan nyata.</p>
<h4>Tujuan</h4>
<p>Pembaca memastikan tidak ada pekerja/tugas nyata yang hilang dan total biaya akurat.</p>
<h4>Poin bahasan</h4>
<ul><li>Jumlah pasangan nyata harus tepat $\min(m, n)$.</li><li>Jumlah pasangan dummy harus tepat $|m - n|$.</li><li>Biaya dummy nol tidak menambah total biaya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemisahan tegas antara $\min(m,n)$ pasangan nyata dan $|m-n|$ pasangan semu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\text{Pasangan nyata} + \text{pasangan dummy} = \max(m, n)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{10A}$, 3 pasangan nyata berjumlah $31$ dan 1 pasangan dummy bernilai $0$.</li><li>Latihan: Pada kasus 4 pekerja dan 3 tugas, berapa pekerja yang menerima tugas nyata? Kunci: $3$ pekerja.</li></ul>
<h4>Batas Cakupan</h4>
<p>Audit akhir penugasan tak seimbang.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 10 sebelum Bab 11 (Penugasan Terlarang); Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung pasangan dummy sebagai bagian dari penugasan operasional nyata.</p>
</details>

</details>

<details><summary><h2>Bab 11: Penugasan terlarang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani kendala kualifikasi, sertifikasi, atau batasan fisik saat pekerja tertentu tidak boleh ditempatkan pada tugas tertentu menggunakan penalti sangat besar $M$ (Big-M).</p>

<details><summary><h3>A. Memberi nilai sangat besar</h3></summary>
<p><strong>Brief:</strong> Menetapkan biaya penalti $M$ yang jauh melampaui semua biaya wajar pada pasangan terlarang.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memasang nilai $M$ dengan tepat pada masalah minimasi maupun maksimasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Untuk **minimasi**, isi sel terlarang dengan $+M$ (misalnya $999$ atau $\infty$).</li><li>Untuk **maksimasi**, isi sel terlarang dengan $-M$ pada matriks keuntungan (yang menjadi $+M$ di matriks regret).</li><li>Pastikan $M$ lebih besar daripada jumlah seluruh biaya wajar agar tidak pernah terpilih bila solusi layak ada.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstanta Big-$M$ melarang pasangan $(i,j)$ dari solusi optimal selama alternatif layak tersedia.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat aman: $M > \sum_{(i,j)\text{ layak}} c_{ij}$ (atau simbol $\infty$).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{11A}$ ([12, 999, 8]; [10, 14, 9]; [15, 11, 12]), sel $(P1,T2)$ dilarang ($999$). Optimum: P1→T3, P2→T1, P3→T2 ($Z^* = 29$).</li><li>Latihan: Jika biaya wajar berkisar $10$–$20$, apakah $M=25$ cukup aman? Kunci: Tidak; pilih $M$ jauh lebih besar (mis. $999$) atau $\infty$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Konsep Big-$M$ untuk sel terlarang.</p>
<h4>Keterkaitan</h4>
<p>Diperluas ke matriks $4\times 4$ di Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengisi sel terlarang dengan angka $0$ sehingga algoritma justru memprioritaskan sel terlarang tersebut!</p>
</details>

<details><summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Brief:</strong> Menyelesaikan matriks $4\times 4$ dengan tiga sel terlarang menggunakan metode Hungarian.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat melacak pemrosesan sel $M$ selama reduksi baris, kolom, dan penentuan $\theta$.</p>
<h4>Poin bahasan</h4>
<ul><li>Perlakukan $M$ sebagai angka sangat besar yang tidak pernah menjadi minimum baris/kolom.</li><li>Jangan pilih $M$ sebagai $\theta$ selama masih ada sel layak tak tertutup.</li><li>Pastikan hasil akhir tidak memuat satu pun pasangan bernilai $M$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Aritmetika simbolik $\infty$: $\infty - k = \infty$ dan $\infty + \theta = \infty$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sel terlarang tidak pernah berubah menjadi nol selama ada solusi layak.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{11B}$ ([22, 18, 999, 20]; [16, 20, 19, 999]; [24, 999, 17, 21]; [19, 22, 18, 20]), optimum layak adalah P1→T2, P2→T1, P3→T3, P4→T4 dengan $Z^* = 71$.</li><li>Latihan: Cek apakah ada sel bernilai $999$ pada solusi optimal $M_{11B}$. Kunci: Tidak ada; seluruh pasangan layak.</li></ul>
<h4>Batas Cakupan</h4>
<p>Kasus numerik penugasan terlarang $4\times 4$.</p>
<h4>Keterkaitan</h4>
<p>Diuji kelayakannya pada Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangkan $999$ dalam operasi $-\theta$ secara keliru sehingga mengaburkan status larangan.</p>
</details>

<details><summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Brief:</strong> Mendeteksi masalah tak layak (infeasible) bila solusi akhir tetap terpaksa memilih sel $M$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali bahwa kendala larangan terlalu ketat sehingga tidak ada penugasan penuh yang sah.</p>
<h4>Poin bahasan</h4>
<ul><li>Periksa satu per satu biaya pasangan terpilih pada matriks asli.</li><li>Bila satu saja bernilai $M$, berarti masalah **tidak memiliki solusi layak**.</li><li>Penyebab umum: dua pekerja sama-sama hanya boleh mengerjakan satu tugas yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kondisi tak layak (infeasible): $Z^* \ge M$ meskipun seluruh langkah Hungarian dijalankan benar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji kelayakan akhir: solusi sah $\iff c_{i,\pi^*(i)} < M$ untuk semua $i$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika P1 dan P2 keduanya dilarang ke T2 dan T3 (hanya boleh T1), tidak ada solusi bijeksi layak.</li><li>Latihan: Apa rekomendasi bagi manajemen bila hasil akhir memuat $M$? Kunci: Longgarkan kendala kualifikasi, tambah pekerja cadangan, atau ubah aturan penugasan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Deteksi ketidaklayakan (infeasibility).</p>
<h4>Keterkaitan</h4>
<p>Diperjelas maknanya pada Subbab D; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan total biaya $Z^* = 1.032$ sebagai solusi valid padahal memuat satu penalti $M=999$.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menghubungkan teknik Big-$M$ dengan aturan bisnis nyata (izin kerja, jarak batas, dan jadwal bentrok).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan batasan kualitatif menjadi sel larangan matriks.</p>
<h4>Poin bahasan</h4>
<ul><li>Batasan mutlak (hard constraint) dimodelkan dengan $M$ atau $\infty$.</li><li>Preferensi lunak (soft constraint) dimodelkan dengan biaya tambahan moderat (bukan $M$).</li><li>Penggunaan simbol $\infty$ lebih bersih untuk kerja manual karena terhindar dari perhitungan $999-k$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pembedaan tegas antara larangan mutlak ($\infty$) dan ketidaknyamanan berbiaya ($+\Delta c$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika melanggar syarat mutlak: $c_{ij} = \infty$; jika hanya kurang disukai: $c_{ij} + \Delta c$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Teknisi tanpa sertifikat listrik tegangan tinggi wajib diberi $\infty$ pada tugas gardu.</li><li>Latihan: Pekerja yang hanya *kurang menyukai* shift malam sebaiknya diberi $\infty$ atau penalti moderat? Kunci: Penalti moderat agar tetap bisa dipakai bila mendesak.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pemodelan batasan mutlak vs preferensi.</p>
<h4>Keterkaitan</h4>
<p>Menutup pembahasan teori sebelum ringkasan akhir Subbab E; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Memberi nilai $\infty$ pada preferensi lunak sehingga sistem gagal menemukan jadwal yang sebenarnya mungkin.</p>
</details>

<details><summary><h3>E. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Daftar periksa akhir untuk setiap soal yang memuat sel terlarang maupun kombinasi dengan dummy.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi bahwa solusi final 100% bebas pelanggaran aturan.</p>
<h4>Poin bahasan</h4>
<ul><li>Cocokkan setiap pasangan akhir terhadap daftar larangan asli di soal.</li><li>Pastikan simbol $\infty$ atau $M$ tidak pernah ikut dijumlahkan dalam total biaya.</li><li>Jika ada dummy, sel `(Dummy, Tugas)` boleh sah bernilai $0$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Solusi akhir valid wajib memenuhi $\pi^*(i) \notin F_i$ untuk setiap pekerja $i$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi: $\forall i,\; (i, \pi^*(i)) \notin \mathcal{B}$ (himpunan pasangan terlarang).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{11A}$, larangan $\mathcal{B}={(P1,T2)}$. Solusi P1→T3, P2→T1, P3→T2 tidak memuat $(P1,T2)$.</li><li>Latihan: Apakah larangan boleh muncul pada matriks maksimasi? Kunci: Boleh, pasang $-M$ pada matriks laba sehingga menjadi $+M$ di matriks regret.</li></ul>
<h4>Batas Cakupan</h4>
<p>Audit kelayakan akhir sel terlarang.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 11 menuju Bab 12 (Kesalahan Umum); Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan verifikasi ulang terhadap teks larangan setelah selesai menghitung matriks.</p>
</details>

</details>

<details><summary><h2>Bab 12: Kesalahan umum penugasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tiga kesalahan prosedural paling sering terjadi dalam metode Hungarian beserta langkah perbaikan dan daftar periksa pencegahan.</p>

<details><summary><h3>A. Lupa mengurangi kolom</h3></summary>
<p><strong>Brief:</strong> Menunjukkan dampak melewatkan tahap reduksi kolom terhadap kegagalan mencapai batas bawah benar.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali gejala kolom tanpa nol dan memperbaikinya sebelum menarik garis.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika ada satu kolom tanpa angka nol, reduksi awal belum selesai.</li><li>Menutup garis terlalu dini akan salah menghitung $k$ dan $\theta$.</li><li>Solusi: pindai setiap kolom setelah reduksi baris sebelum melangkah ke Bab 6.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kolom tanpa nol memiliki $k_j = \min_i c'_{ij} > 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Syarat wajib masuk Bab 6: $\forall j,\; \min_i c''_{ij} = 0$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada matriks $[[0,3,5],[0,2,4],[1,4,0]]$, kolom 2 belum punya nol ($k_2=2$).</li><li>Latihan: Berapakah matriks benar setelah reduksi kolom 2? Kunci: $[[0,1,5],[0,0,4],[1,2,0]]$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Diagnosis lupa reduksi kolom.</p>
<h4>Keterkaitan</h4>
<p>Dilengkapi kesalahan berikutnya di Subbab B; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mencari nol independen segera setelah reduksi baris selesai.</p>
</details>

<details><summary><h3>B. Salah menghitung garis penutup</h3></summary>
<p><strong>Brief:</strong> Memperagakan bagaimana menarik garis berlebih membuat algoritma berhenti prematur pada solusi suboptimal.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami bahaya garis tidak minimum dan cara memverifikasinya dengan metode penandaan.</p>
<h4>Poin bahasan</h4>
<ul><li>Contoh klasik: menarik 4 garis pada matriks $4\times 4$ padahal cukup 3 garis.</li><li>Berhenti prematur menghasilkan penugasan tanpa nol lengkap atau biaya lebih tinggi dari $Z^*$.</li><li>Solusi: selalu gunakan prosedur penandaan baris–kolom (Bab 6.B).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penutupan berlebih menyebabkan $k_{\mathrm{semu}} = n > k_{\mathrm{min}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji tepat: $k_{\mathrm{min}}$ harus sama dengan banyaknya nol independen $\nu$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika hanya 2 nol independen dapat dipilih pada matriks $3\times 3$, maka pasti ada cara menutup seluruh nol hanya dengan 2 garis.</li><li>Latihan: Apa tanda paling mudah bahwa penutupan garis Anda salah? Kunci: Anda menyatakan $k=n$, tetapi gagal memilih $n$ nol independen.</li></ul>
<h4>Batas Cakupan</h4>
<p>Diagnosis kesalahan garis penutup.</p>
<h4>Keterkaitan</h4>
<p>Diikuti kesalahan perhitungan $\theta$ di Subbab C; Sumber: Munkres (1957).</p>
<h4>Kesalahan umum</h4>
<p>Mengira *sembarang* susunan garis yang menutup nol sudah sah menjadi uji keoptimalan.</p>
</details>

<details><summary><h3>C. Salah menambah nilai</h3></summary>
<p><strong>Brief:</strong> Mengidentifikasi kesalahan tanda ketika memodifikasi sel perpotongan $S_2$ atau sel satu garis $S_1$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangkap galat aritmetika $+\theta$ vs $-\theta$ seketika.</p>
<h4>Poin bahasan</h4>
<ul><li>Kesalahan 1: mengurangi sel $S_1$ (tertutup 1 garis) sebesar $\theta$.</li><li>Kesalahan 2: lupa menambah sel perpotongan $S_2$ sebesar $\theta$ (atau malah menguranginya).</li><li>Akibat: identitas invarian biaya rusak sehingga solusi optimal bergeser.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Aturan tanda tepat: $U \mapsto -\theta$, $S_1 \mapsto 0$, $S_2 \mapsto +\theta$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian periksa: perubahan selisih baris/kolom tetap konsisten di luar area tertutup.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada perpotongan baris 3 dan kolom 1 dengan nilai $3$ dan $\theta=2$, hasil benar adalah $5$, bukan $1$ atau $3$.</li><li>Latihan: Mengapa sel perpotongan wajib *ditambah* $\theta$? Kunci: Karena sel itu terkurangi oleh efek virtual pengurangan baris tak tertutup dan pengurangan kolom tak tertutup.</li></ul>
<h4>Batas Cakupan</h4>
<p>Diagnosis kesalahan pembaruan $\theta$.</p>
<h4>Keterkaitan</h4>
<p>Dirangkum dalam prosedur perbaikan di Subbab D; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menyalin nilai sel perpotongan apa adanya tanpa menambahkan $\theta$.</p>
</details>

<details><summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Brief:</strong> Menyajikan protokol pemulihan cepat jika hasil akhir gagal melewati uji keoptimalan.</p>
<h4>Tujuan</h4>
<p>Pembaca memiliki langkah diagnostik berurutan untuk menemukan dan memperbaiki galat di mana pun letaknya.</p>
<h4>Poin bahasan</h4>
<ul><li>Cek matriks awal (dimensi, satuan, dummy, Big-$M$).</li><li>Uji keberadaan minimal satu nol di tiap baris dan tiap kolom.</li><li>Hitung ulang biaya dari matriks asli dan bandingkan terhadap batas bawah $L_{\mathrm{akhir}}$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesalahan beruntun paling cepat dilacak dengan membandingkan $Z_{\mathrm{asli}}$ terhadap $L_{\mathrm{akhir}}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $Z_{\mathrm{asli}} \ne L_{\mathrm{akhir}}$, mundur satu iterasi dan periksa kembali $U, S_1, S_2$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Untuk $n=3$, validasi balik cepat dengan 6 permutasi langsung membuktikan kebenaran.</li><li>Latihan: Langkah pertama apa yang harus dicek bila $Z_{\mathrm{asli}} > L_{\mathrm{akhir}}$? Kunci: Cek apakah semua nol independen dipilih dengan benar dan apakah nilai $r_i, k_j, \theta$ dijumlahkan tepat.</li></ul>
<h4>Batas Cakupan</h4>
<p>Prosedur perbaikan terstruktur.</p>
<h4>Keterkaitan</h4>
<p>Ditutup daftar periksa permanen di Subbab E; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menghapus seluruh perhitungan dari awal padahal cukup mengecek satu baris penjumlahan batas bawah.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menyusun daftar periksa pencegahan kesalahan satu halaman untuk digunakan selama pengerjaan.</p>
<h4>Tujuan</h4>
<p>Pembaca memiliki panduan ringkas bebas galat untuk seluruh bab latihan berikutnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Tandai $r_i$ di kanan, $k_j$ di bawah, dan $\theta$ di tepi tiap iterasi.</li><li>Beri lingkaran tegas pada nol terpilih dan tanda silang pada nol dicoret.</li><li>Verifikasi akhir selalu menggunakan tabel biaya asli.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Catatan audit jejak memuat status tiap iterasi $(t, k^{(t)}, \theta^{(t)}, L^{(t)})$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rekam jejak konvergensi: $L^{(t)} = L^{(t-1)} + (n - k^{(t-1)})\theta^{(t-1)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Format baris log: `Iter 1: k=3<4, theta=2, L=41→43`.</li><li>Latihan: Mengapa menuliskan nilai $\theta$ tiap iterasi membantu? Kunci: Memudahkan audit balik batas bawah tanpa mengulang seluruh tabel.</li></ul>
<h4>Batas Cakupan</h4>
<p>Checklist pencegahan kesalahan Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembaca memasuki rangkaian latihan Bab 13–14; Sumber: Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Tidak menuliskan angka batas bawah di setiap iterasi.</p>
</details>

</details>

<details><summary><h2>Bab 13: Latihan tiga pekerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan terhitung untuk matriks $3\times 3$: minimasi, maksimasi, campuran kendala, pembahasan penuh, penyusunan matriks, dan pemeriksaan akhir.</p>

<details><summary><h3>A. Soal meminimalkan</h3></summary>
<p><strong>Brief:</strong> Latihan mandiri minimasi biaya penugasan tiga pekerja dan tiga tugas.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyelesaikan soal minimasi $3\times 3$ dengan tepat baik via pencacahan maupun Hungarian.</p>
<h4>Poin bahasan</h4>
<ul><li>Reduksi baris dan kolom matriks $M_{13A}$.</li><li>Tarik garis minimum untuk memvalidasi $k=3$.</li><li>Hitung biaya asli $Z^*$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya minimum global $Z^*$ diperoleh dari tiga sel unik pada matriks $M_{13A}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* = \min_{\pi \in S_3} \sum_{i=1}^3 c_{i,\pi(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh/Soal: Matriks $M_{13A}$: [18, 14, 22]; [15, 19, 16]; [20, 13, 17]. Penugasan optimal: P1→T2, P2→T1, P3→T3 dengan biaya minimum $Z^* = 46$.</li><li>Latihan: Hitung selisih antara penugasan optimum dan diagonal $(18+19+17=54)$? Kunci: Diagonal $= 18+19+17=54$; optimum $= 46$; selisih $= 8$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan dasar minimasi $3\times 3$.</p>
<h4>Keterkaitan</h4>
<p>Dilengkapi soal maksimasi pada Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan nilai dari matriks tereduksi alih-alih matriks $M_{13A}$ asli.</p>
</details>

<details><summary><h3>B. Soal memaksimalkan</h3></summary>
<p><strong>Brief:</strong> Latihan mandiri maksimasi skor kinerja tiga pekerja.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan transformasi $M_{\max} - v_{ij}$ dan mengembalikan nilai keuntungan asli.</p>
<h4>Poin bahasan</h4>
<ul><li>Tentukan $M_{\max} = 80$ dari $M_{13B}$.</li><li>Bentuk matriks regret $C = 80 - V$.</li><li>Temukan optimum dan hitung skor total asli.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks skor $V = [v_{ij}]$ dimaksimalkan lewat minimasi regret $C = M_{\max} - V$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z_V^* = 3M_{\max} - Z_C^*$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh/Soal: Matriks nilai $M_{13B}$: [72, 64, 80]; [68, 76, 70]; [74, 66, 78]. Penugasan optimal: P1→T3, P2→T2, P3→T1 dengan total maksimum $Z^* = 230$.</li><li>Latihan: Berapakah nilai regret minimum $Z_C^*$ pada $M_{13B}$? Kunci: $3(80) - 230 = 10$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan dasar maksimasi $3\times 3$.</p>
<h4>Keterkaitan</h4>
<p>Dilanjutkan soal campuran di Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melakukan pengurangan $M_{\max} - v_{ij}$ sebelum mereduksi baris.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Latihan kasus $3\times 3$ yang menggabungkan pengecekan biaya satuan dan larangan satu pasangan.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menangani perubahan keputusan optimum saat satu sel dilarang.</p>
<h4>Poin bahasan</h4>
<ul><li>Selesaikan $M_{13C}$ tanpa larangan terlebih dahulu.</li><li>Tambahkan larangan pada sel $(P2, T3)$ dengan nilai $\infty$.</li><li>Bandingkan kenaikan biaya akibat larangan tersebut.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya kendala $\Delta Z_{\mathrm{larangan}} = Z^*_{\mathrm{baru}} - Z^*_{\mathrm{awal}} \ge 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika pasangan optimal terkena larangan, solusi baru wajib bernilai $\ge Z^*_{\mathrm{awal}}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh/Soal: Tanpa larangan pada $M_{13C}$: Matriks $M_{13C}$: [25, 18, 21]; [22, 24, 19]; [20, 17, 23]. Penugasan optimal: P1→T2, P2→T3, P3→T1 dengan biaya minimum $Z^* = 57$.</li><li>Latihan: Bila $(P2,T3)$ dilarang ($999$), berapakah optimum barunya? Kunci: P1→T3, P2→T1, P3→T2 ($Z^* = 60$).</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan sensitivitas larangan pada $3\times 3$.</p>
<h4>Keterkaitan</h4>
<p>Dibahas lengkap pada Subbab D; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pelarangan satu sel selalu menurunkan atau tidak mungkin menaikkan biaya total.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Menyajikan rekonsiliasi nilai batas bawah dan hasil pencacahan penuh untuk ketiga soal A–C.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan kecepatan kerja dan keakuratan ketiga kasus latihan.</p>
<h4>Poin bahasan</h4>
<ul><li>Soal A ($M_{13A}$): optimum diperoleh setelah reduksi baris–kolom.</li><li>Soal B ($M_{13B}$): identitas $Z_V^* + Z_C^* = 240$ terpenuhi eksak.</li><li>Soal C ($M_{13C}$): pelarangan sel optimal $(P2,T3)$ mengubah total biaya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rekapitulasi nilai optimal $Z^*_A, Z^*_B, Z^*_C$ untuk audit mandiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji silang: seluruh hasil Hungarian cocok 100\% dengan 6 permutasi $S_3$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Ringkasan Kunci: A = $46$; B = $230$; C (awal) = $57$.</li><li>Latihan: Verifikasi ulang seluruh kunci jawaban menggunakan permutasi lain. Kunci: Tidak ada permutasi sah yang lebih baik.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terpadu Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Diperkuat dengan latihan konstruksi di Subbab E; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Tidak mengecek ulang sel-sel non-optimal saat merasa ragu.</p>
</details>

<details><summary><h3>E. Latihan menyusun matriks biaya</h3></summary>
<p><strong>Brief:</strong> Menyusun sendiri matriks biaya $3\times 3$ dari cerita tarif kerja tiga pekerja toko.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang matriks biaya konsisten dan menghitung optimumnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Buat 3 baris pekerja dan 3 kolom peran (Kasir, Gudang, Layanan).</li><li>Isi 9 tarif biaya dalam satuan jam atau ribu rupiah.</li><li>Hitung solusi optimalnya dengan dua metode berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Validasi silang internal memastikan soal buatan sendiri memiliki satu atau lebih optimum terverifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^*_{\mathrm{Hungarian}} = Z^*_{\mathrm{cacah}}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Jika semua entri baris 1 bernilai konstan $10$, maka pemilihan kolom untuk $P1$ hanya ditentukan oleh sisa matriks $2\times 2$ untuk $P2, P3$.</li><li>Latihan: Apakah menambah $5$ pada seluruh entri kolom 2 mengubah urutan pasangan optimal? Kunci: Tidak, hanya menaikkan $Z^*$ sebesar $5$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan mandiri menyusun kasus $3\times 3$.</p>
<h4>Keterkaitan</h4>
<p>Ditutup oleh pemeriksaan akhir di Subbab F; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Membuat angka acak dengan satuan tidak seragam.</p>
</details>

<details><summary><h3>F. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Uji tuntas seluruh kriteria kualitas pada jawaban latihan $3\times 3$.</p>
<h4>Tujuan</h4>
<p>Pembaca terbiasa menuntaskan cek bijeksi, satuan, dan total biaya sebelum beralih ke $4\times 4$.</p>
<h4>Poin bahasan</h4>
<ul><li>Pastikan 3 pekerja terpetakan ke 3 tugas berbeda.</li><li>Pastikan total biaya terverifikasi ulang dari tabel awal.</li><li>Pastikan penjelasan kesimpulan singkat dan tegas.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Standar ketuntasan Bab 13: akurasi $100\%$ pada ketiga soal $3\times 3$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kesesuaian penuh: $\pi^*$ sah dan $Z^*$ eksak.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Seluruh latihan $M_{13A}, M_{13B}, M_{13C}$ terkonfirmasi optimal.</li><li>Latihan: Jika $n$ naik dari $3$ ke $4$, berapa kali lipat jumlah permutasi meningkat? Kunci: $24/6 = 4$ kali lipat.</li></ul>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 13 menuju Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Jembatan ke latihan empat pekerja (Bab 14); Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Melewatkan pengecekan selisih satu satuan saat menjumlahkan 3 biaya.</p>
</details>

</details>

<details><summary><h2>Bab 14: Latihan empat pekerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini meningkatkan skala ke matriks $4\times 4$ (24 permutasi) di mana pencacahan manual tidak lagi praktis sehingga metode Hungarian wajib dikuasai penuh.</p>

<details><summary><h3>A. Soal meminimalkan</h3></summary>
<p><strong>Brief:</strong> Latihan penuh minimasi biaya pada matriks $4\times 4$ ($M_{14A}$).</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengeksekusi reduksi baris, reduksi kolom, garis penutup, dan perbaikan hingga optimal.</p>
<h4>Poin bahasan</h4>
<ul><li>Hitung $r_i$ dan $k_j$ secara berurutan.</li><li>Pastikan semua nol tertutup garis minimum.</li><li>Tarik 4 pasangan optimal bebas benturan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ruang pencarian $4! = 24$ permutasi diselesaikan efisien melalui reduksi matriks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* = \min_{\pi \in S_4} \sum_{i=1}^4 c_{i,\pi(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh/Soal: Matriks $M_{14A}$: [24, 18, 22, 20]; [19, 25, 21, 17]; [23, 20, 18, 24]; [21, 19, 23, 22]. Penugasan optimal: P1→T2, P2→T4, P3→T3, P4→T1 dengan biaya minimum $Z^* = 74$.</li><li>Latihan: Berapakah batas bawah awal dari reduksi baris $M_{14A}$? Kunci: $18+17+18+19=72$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan minimasi $4\times 4$.</p>
<h4>Keterkaitan</h4>
<p>Dilengkapi maksimasi $4\times 4$ di Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Salah menyalin satu angka saat menulis ulang matriks $4\times 4$ antar-iterasi.</p>
</details>

<details><summary><h3>B. Soal memaksimalkan</h3></summary>
<p><strong>Brief:</strong> Latihan penuh maksimasi output pada matriks $4\times 4$ ($M_{14B}$).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengelola transformasi regret pada matriks berukuran 16 sel.</p>
<h4>Poin bahasan</h4>
<ul><li>Tentukan $M_{\max} = 92$ pada $M_{14B}$.</li><li>Bentuk $c_{ij} = 92 - v_{ij}$.</li><li>Verifikasi hasil akhir dengan identitas $Z_V^* + Z_C^* = 4(92) = 368$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Skala pelengkap $nM_{\max} = 4 \times 92 = 368$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z_V^* = 368 - Z_C^*$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh/Soal: Matriks nilai $M_{14B}$: [85, 78, 92, 80]; [76, 88, 84, 90]; [82, 79, 86, 84]; [89, 83, 77, 81]. Penugasan optimal: P1→T3, P2→T2, P3→T4, P4→T1 dengan total maksimum $Z^* = 353$.</li><li>Latihan: Hitung $Z_C^*$ pada $M_{14B}$. Kunci: $368 - 353 = 15$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan maksimasi $4\times 4$.</p>
<h4>Keterkaitan</h4>
<p>Diikuti soal campuran dengan sel terlarang di Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Salah mengurangkan satu baris dengan $90$ alih-alih $92$.</p>
</details>

<details><summary><h3>C. Soal campuran</h3></summary>
<p><strong>Brief:</strong> Latihan minimasi $4\times 4$ dengan dua sel terlarang ($999$) sekaligus.</p>
<h4>Tujuan</h4>
<p>Pembaca terampil menjaga sel terlarang tetap di luar penugasan optimal pada matriks menengah.</p>
<h4>Poin bahasan</h4>
<ul><li>Abaikan $999$ saat mencari minimum baris dan kolom.</li><li>Lakukan perbaikan $\theta$ bila $k < 4$.</li><li>Verifikasi tidak ada sel $999$ dalam solusi.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan terlarang $\mathcal{B} = \{(P1, T3), (P3, T1)\}$ pada $M_{14C}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Solusi sah wajib memenuhi $c_{i,\pi^*(i)} < 999$ untuk $i=1,\dots,4$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh/Soal: Matriks $M_{14C}$: [30, 22, 999, 26]; [25, 28, 24, 27]; [999, 23, 29, 25]; [27, 24, 22, 28]. Penugasan optimal: P1→T2, P2→T1, P3→T4, P4→T3 dengan biaya minimum $Z^* = 94$.</li><li>Latihan: Cek apakah $(P1,T3)$ atau $(P3,T1)$ muncul dalam jawaban. Kunci: Tidak; seluruh 4 pasangan layak.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan $4\times 4$ dengan kendala ganda.</p>
<h4>Keterkaitan</h4>
<p>Dibahas lengkap pada Subbab D; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira sel terlarang berubah menjadi layak setelah reduksi matriks.</p>
</details>

<details><summary><h3>D. Pembahasan</h3></summary>
<p><strong>Brief:</strong> Merangkum titik kritis iterasi dan verifikasi biaya pada ketiga soal $4\times 4$.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan strategi pencegahan galat pada matriks 16 sel.</p>
<h4>Poin bahasan</h4>
<ul><li>Pada $M_{14A}$, periksa kesamaan $Z^*$ terhadap akumulasi $L_{\mathrm{akhir}}$.</li><li>Pada $M_{14B}$, cek identitas pelengkap $368$.</li><li>Pada $M_{14C}$, cek seluruh pasangan bebas dari $(1,3)$ dan $(3,1)$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tiga kunci verifikasi cepat untuk mengaudit jawaban tanpa mencacah 24 permutasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rekapitulasi: $Z^*_A = 74$, $Z^*_B = 353$, $Z^*_C = 94$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Ringkasan: A (P1→T2, P2→T4, P3→T3, P4→T1), B (P1→T3, P2→T2, P3→T4, P4→T1), C (P1→T2, P2→T1, P3→T4, P4→T3).</li><li>Latihan: Manakah dari ketiga soal yang menggunakan transformasi $M_{\max}-v_{ij}$? Kunci: Soal B ($M_{14B}$).</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan terpadu Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Ditutup oleh pemeriksaan akhir di Subbab E; Sumber: Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Berhenti memeriksa setelah dua pasangan pertama benar tanpa mengecek pasangan ketiga dan keempat.</p>
</details>

<details><summary><h3>E. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Audit akhir kelayakan dan ketepatan angka pada latihan empat pekerja.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memvalidasi jawaban $4\times 4$ secara independen dan cepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Cek himpunan baris = $\{P1,P2,P3,P4\}$.</li><li>Cek himpunan kolom = $\{T1,T2,T3,T4\}$.</li><li>Jumlahkan kembali 4 biaya dari matriks asli dengan hati-hati.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tiga uji akhir: kelayakan baris, kelayakan kolom, dan kecocokan jumlah asli.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\sum_{i=1}^4 x^*_{ij} = 1$ dan $\sum_{j=1}^4 x^*_{ij} = 1$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{14A}$, jumlahkan 4 angka biaya optimal untuk memastikan tepat $74$.</li><li>Latihan: Apa langkah utama sebelum masuk ke soal cerita lapangan (Bab 15)? Kunci: Pastikan keterampilan membaca narasi menjadi matriks sudah lancar.</li></ul>
<h4>Batas Cakupan</h4>
<p>Penutup latihan murni $4\times 4$.</p>
<h4>Keterkaitan</h4>
<p>Jembatan ke soal cerita lapangan Bab 15; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan matriks $4\times 4$ selalu selesai dalam tepat satu iterasi perbaikan.</p>
</details>

</details>

<details><summary><h2>Bab 15: Soal cerita penempatan teknisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan masalah penugasan pada skenario operasional nyata: meminimalkan total jarak tempuh empat teknisi lapangan menuju empat lokasi perbaikan.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Mengekstrak informasi jarak tempuh, entitas teknisi, lokasi, dan batasan waktu dari narasi soal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilah angka relevan dari informasi pengalih dalam soal cerita.</p>
<h4>Poin bahasan</h4>
<ul><li>Identifikasi 4 teknisi (baris) dan 4 lokasi gangguan (kolom).</li><li>Pastikan seluruh jarak dinyatakan dalam satuan kilometer (km).</li><li>Catat bila ada syarat mutlak seperti teknisi tanpa kendaraan khusus.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Data jarak $d_{ij}$ (km) berperan sebagai biaya $c_{ij}$ yang harus diminimalkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tujuan: $\min D = \sum_{i=1}^4\sum_{j=1}^4 d_{ij}x_{ij}$ (satuan km).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Empat teknisi ditempatkan ke empat titik perbaikan dengan jarak berkisar $28$–$44$ km.</li><li>Latihan: Jika satu lokasi diberikan dalam satuan meter ($30.000$ m), apa yang wajib dilakukan? Kunci: Ubah menjadi $30$ km sebelum dimasukkan ke matriks.</li></ul>
<h4>Batas Cakupan</h4>
<p>Tahap ekstraksi narasi ke parameter numerik.</p>
<h4>Keterkaitan</h4>
<p>Menuju pembentukan matriks di Subbab B; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan angka jarak dengan satuan campuran (km dan meter) ke dalam satu tabel.</p>
</details>

<details><summary><h3>B. Menyusun matriks</h3></summary>
<p><strong>Brief:</strong> Mengubah data narasi menjadi matriks jarak persegi $4\times 4$ berlabel lengkap.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun matriks $M_{15}$ secara akurat beserta label baris dan kolom.</p>
<h4>Poin bahasan</h4>
<ul><li>Label baris: Tek1, Tek2, Tek3, Tek4.</li><li>Label kolom: LokA, LokB, LokC, LokD.</li><li>Periksa kesesuaian setiap angka dengan tabel sumber cerita.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks jarak $M_{15}$ ($4\times 4$) merepresentasikan seluruh rute penempatan tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$M_{15} = [d_{ij}]_{4\times 4}$ dalam km.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: $M_{15}$ = [42, 35, 28, 39]; [36, 44, 31, 33]; [40, 32, 38, 35]; [34, 37, 41, 30].</li><li>Latihan: Lokasi mana yang paling dekat dengan Tek1? Kunci: LokC ($28$ km).</li></ul>
<h4>Batas Cakupan</h4>
<p>Konstruksi matriks cerita lapangan.</p>
<h4>Keterkaitan</h4>
<p>Diselesaikan pada Subbab C; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menukar baris Tek2 dan Tek3 saat memindahkan angka dari paragraf cerita.</p>
</details>

<details><summary><h3>C. Menyelesaikan</h3></summary>
<p><strong>Brief:</strong> Menjalankan algoritma Hungarian penuh pada matriks jarak $M_{15}$.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperoleh penempatan teknisi dengan total jarak tempuh minimum eksak.</p>
<h4>Poin bahasan</h4>
<ul><li>Reduksi baris: $r = [28, 31, 32, 30]$ ($L_r = 121$).</li><li>Reduksi kolom dan penutupan garis minimum hingga $k=4$.</li><li>Tarik 4 pasangan teknisi–lokasi independen.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Total jarak tempuh minimum $D^*$ dinyatakan dalam kilometer.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$D^* = \sum_{i=1}^4 d_{i,\pi^*(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{15}$: [42, 35, 28, 39]; [36, 44, 31, 33]; [40, 32, 38, 35]; [34, 37, 41, 30]. Penugasan optimal: Tek1→LokC, Tek2→LokA, Tek3→LokB, Tek4→LokD dengan biaya minimum $Z^* = 126$.</li><li>Latihan: Berapakah selisih antara $D^*$ dan batas bawah reduksi baris ($121$)? Kunci: $5$ km.</li></ul>
<h4>Batas Cakupan</h4>
<p>Penyelesaian penuh kasus penempatan teknisi.</p>
<h4>Keterkaitan</h4>
<p>Ditafsirkan ke bahasa operasional pada Subbab D; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Tek1 harus mengambil LokC semata karena bernilai terkecil di baris pertama.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan solusi matematis menjadi instruksi pengiriman teknisi yang hemat bahan bakar dan waktu.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengomunikasikan dampak operasional solusi optimal kepada koordinator lapangan.</p>
<h4>Poin bahasan</h4>
<ul><li>Laporkan pasangan penempatan spesifik dalam bentuk daftar tugas.</li><li>Sertakan estimasi penghematan jarak dibanding penugasan manual acak/diagonal.</li><li>Catat bila ada potensi rute balik atau ketersediaan suku cadang.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi operasional diukur dari pengurangan kilometer tempuh $\Delta D = D_{\mathrm{manual}} - D^*$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika biaya BBM Rp2.000/km, penghematan rupiah $= 2.000\,\Delta D$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Diagonal $(42+44+38+30=154\text{ km})$ vs optimum ($126\text{ km}$) menghemat $28$ km.</li><li>Latihan: Dengan tarif Rp2.000/km, berapa penghematan biaya BBM? Kunci: Rp56.000.</li></ul>
<h4>Batas Cakupan</h4>
<p>Interpretasi biaya transportasi lapangan.</p>
<h4>Keterkaitan</h4>
<p>Didokumentasikan pada Subbab E; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Menyajikan indeks abstrak `(1,3)` tanpa menyebut nama teknisi dan nama lokasi.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menyusun memo ringkas penugasan teknisi lapangan yang siap dibagikan ke tim.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun format surat perintah penugasan yang rapi dan bebas ambiguitas.</p>
<h4>Poin bahasan</h4>
<ul><li>Cantumkan tanggal pelaksanaan dan nama masing-masing teknisi.</li><li>Sebutkan lokasi tujuan dan jarak estimasi.</li><li>Cantumkan total jarak seluruh tim sebagai KPI harian.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Surat tugas memetakan setiap `Tek_i` ke tepat satu `Lok_j` dan jarak tempuhnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ringkasan KPI: $\text{Total Jarak} = D^*$ km; rata-rata per teknisi $= D^*/4$ km.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Rata-rata jarak tempuh optimal per teknisi $= 126/4 = 31{,}50$ km.</li><li>Latihan: Apa pemeriksaan akhir sebelum memo dikirim? Kunci: Pastikan setiap lokasi ditangani tepat satu teknisi.</li></ul>
<h4>Batas Cakupan</h4>
<p>Dokumentasi memo lapangan Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 15 menuju Bab 16 (Menaksir Penghematan); Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan pemeriksaan apakah satu teknisi secara tak sengaja tercantum pada dua memo.</p>
</details>

</details>

<details><summary><h2>Bab 16: Menaksir penghematan penugasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara mengukur nilai ekonomi optimasi dengan membandingkan biaya penugasan optimal terhadap pembanding manual (rata-rata, diagonal, atau greedy).</p>

<details><summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Brief:</strong> Membandingkan solusi optimal Hungarian terhadap dua tolok ukur sederhana: penugasan acak rata-rata dan diagonal.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung penghematan absolut dan persentase dari optimasi penugasan.</p>
<h4>Poin bahasan</h4>
<ul><li>Hitung rata-rata semua permutasi $\bar{Z} = \frac{1}{n}\sum\sum c_{ij}$.</li><li>Hitung satu skenario manual baseline $Z_{\mathrm{base}}$.</li><li>Bandingkan selisih $\bar{Z} - Z^*$ dan $Z_{\mathrm{base}} - Z^*$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan relatif $\eta = \frac{Z_{\mathrm{base}} - Z^*}{Z_{\mathrm{base}}} \times 100\%$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\Delta Z = Z_{\mathrm{base}} - Z^*$ dan $\bar{Z} = \frac{1}{n}\sum_{i=1}^n\sum_{j=1}^n c_{ij}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada matriks $M_{16}$: [120, 150, 110, 135]; [140, 115, 130, 125]; [130, 145, 105, 140]; [115, 135, 125, 110]. Penugasan optimal: P1→T1, P2→T2, P3→T3, P4→T4 dengan biaya minimum $Z^* = 450$. Rata-rata semua 24 permutasi $\bar{Z} = 2030/4 = 507{,}50$. Hemat rata-rata $= 57{,}50$.</li><li>Latihan: Hitung persentase penghematan terhadap rata-rata $\bar{Z}$! Kunci: $11{,}33\%$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pengukuran nilai tambah optimasi terhadap baseline.</p>
<h4>Keterkaitan</h4>
<p>Diperiksa kewajarannya pada Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Memakai baseline terburuk ($Z_{\max}$) secara tidak jujur untuk membesar-besarkan klaim penghematan.</p>
</details>

<details><summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Brief:</strong> Menguji apakah klaim penghematan masuk akal dengan melihat sebaran biaya dalam matriks.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai kapan optimasi memberi dampak besar vs kecil.</p>
<h4>Poin bahasan</h4>
<ul><li>Jika semua entri matriks hampir sama, variasi biaya rendah sehingga penghematan kecil.</li><li>Jika selisih antar-pekerja lebar (spesialisasi kuat), penghematan melonjak tinggi.</li><li>Cek batas bawah teoretis: $Z^*$ tidak mungkin melampaui $n \cdot c_{\min}$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rentang teoretis penugasan: $n \cdot c_{\min} \le Z^* \le \bar{Z} \le n \cdot c_{\max}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika $\Delta Z > \bar{Z} - n\cdot c_{\min}$, maka klaim penghematan pasti mengandung galat hitung.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{16}$, $c_{\min}=105$ sehingga $4(105)=420 \le Z^*=450 \le \bar{Z}=507{,}50$.</li><li>Latihan: Mengapa klaim hemat $150$ dari $\bar{Z}$ pada $M_{16}$ pasti salah? Kunci: Karena batas bawah mutlak $420$ hanya berselisih $87{,}50$ dari $\bar{Z}=507{,}50$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Audit kewajaran angka penghematan.</p>
<h4>Keterkaitan</h4>
<p>Menopang kesimpulan ekonomi di Subbab C; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim penghematan melebihi selisih antara baseline dan batas bawah absolut.</p>
</details>

<details><summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Merangkum argumen bisnis untuk mengadopsi metode optimasi penugasan secara rutin.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan penghematan satu siklus terhadap proyeksi penghematan tahunan.</p>
<h4>Poin bahasan</h4>
<ul><li>Kalikan penghematan per siklus dengan frekuensi penjadwalan per tahun.</li><li>Bandingkan terhadap biaya waktu/perangkat lunak penerapan.</li><li>Optimasi makin menguntungkan seiring membesarnya ukuran tim $n$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penghematan tahunan $\Delta Z_{\mathrm{thn}} = f \cdot \Delta Z$ untuk $f$ siklus per tahun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\Delta Z_{\mathrm{thn}} = f \cdot (Z_{\mathrm{base}} - Z^*)$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Penghematan Rp50 juta per bulan menghasilkan Rp600 juta per tahun ($f=12$).</li><li>Latihan: Apakah penghematan akan bertambah jika semua pekerja memiliki keahlian identik? Kunci: Tidak; jika biaya sama persis, seluruh permutasi bernilai sama.</li></ul>
<h4>Batas Cakupan</h4>
<p>Proyeksi nilai ekonomi operasional.</p>
<h4>Keterkaitan</h4>
<p>Dilengkapi pencatatan di Subbab D; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung penghematan tanpa menyertakan pembanding baseline yang transparan.</p>
</details>

<details><summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menyajikan laporan perbandingan baseline vs optimal dalam satu tabel ringkas.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuat ringkasan eksekutif yang menampilkan $Z_{\mathrm{base}}, Z^*, \Delta Z,$ dan $\eta$.</p>
<h4>Poin bahasan</h4>
<ul><li>Tulis sumber angka baseline (rata-rata, diagonal, atau jadwal bulan lalu).</li><li>Tampilkan penghematan nominal maupun persentase.</li><li>Jelaskan asumsi kestabilan tarif biaya.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel perbandingan memuat metrik $(Z_{\mathrm{base}}, Z^*, \Delta Z, \eta)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\eta = \frac{\Delta Z}{Z_{\mathrm{base}}} \times 100\%$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Pada $M_{16}$ terhadap diagonal $(120+115+105+110=450)$ vs $Z^*=450$: $\Delta Z = 0$ ($0{,}00\%$).</li><li>Latihan: Mengapa tetap berguna mengecek baseline diagonal? Kunci: Sebagai pembanding cepat sebelum menghitung rata-rata seluruh matriks.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pelaporan dampak penghematan.</p>
<h4>Keterkaitan</h4>
<p>Dilanjutkan latihan di Subbab E; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mencantumkan persentase penghematan tanpa menyebut angka nominal dan basis pembaginya.</p>
</details>

<details><summary><h3>E. Latihan menyusun matriks biaya</h3></summary>
<p><strong>Brief:</strong> Latihan memodifikasi satu sel biaya untuk melihat efeknya terhadap besaran penghematan.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami konsep sensitivitas lokal nilai penghematan.</p>
<h4>Poin bahasan</h4>
<ul><li>Pilih satu matriks $4\times 4$ acuan.</li><li>Turunkan satu entri non-optimal sebesar $10$–$20$ satuan.</li><li>Amati apakah pasangan optimal dan $\Delta Z$ berubah.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sensitivitas biaya menentukan batas kenaikan/penurunan sebelum solusi optimal bergeser.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika sel bukan optimal diturunkan terlalu besar, ia dapat menggantikan pasangan optimal lama.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Menurunkan biaya sel `(P1,T2)` dari $150$ ke $100$ pada $M_{16}$ memicu evaluasi ulang apakah $(P1,T2)$ layak masuk.</li><li>Latihan: Apakah menaikkan biaya sel non-optimal mengubah $Z^*$? Kunci: Tidak pernah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Latihan sensitivitas penghematan.</p>
<h4>Keterkaitan</h4>
<p>Ditutup oleh pemeriksaan akhir di Subbab F; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira perubahan biaya pada sel yang tidak dipilih ikut menggeser $Z^*$.</p>
</details>

<details><summary><h3>F. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Memastikan perbandingan penghematan bersifat adil (apple-to-apple).</p>
<h4>Tujuan</h4>
<p>Pembaca memvalidasi bahwa baseline dan solusi optimal memakai matriks biaya yang sama persis.</p>
<h4>Poin bahasan</h4>
<ul><li>Pastikan kedua solusi memenuhi seluruh kendala larangan yang sama.</li><li>Pastikan satuan biaya konsisten.</li><li>Pastikan tidak ada angka yang terhapus saat membandingkan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Validitas pembanding mensyaratkan $\pi_{\mathrm{base}}, \pi^* \in \mathcal{F}$ (sama-sama layak).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji adil: $c_{i,\pi_{\mathrm{base}}(i)} < M$ dan $c_{i,\pi^*(i)} < M$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Membandingkan jadwal optimal yang bebas larangan dengan jadwal manual yang melanggar aturan tidak sah.</li><li>Latihan: Apa langkah tepat jika jadwal manual lama ternyata tak layak? Kunci: Gunakan rata-rata permutasi layak sebagai pembanding.</li></ul>
<h4>Batas Cakupan</h4>
<p>Audit akhir perbandingan penghematan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 menuju Bab 17 (Gabungan Penugasan); Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan dua solusi dengan kendala berbeda.</p>
</details>

</details>

<details><summary><h2>Bab 17: Gabungan penugasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh konsep Buku 20 dalam satu soal komprehensif: matriks biaya, cek kelayakan, penyelesaian Hungarian, verifikasi batas bawah, dan estimasi penghematan.</p>

<details><summary><h3>A. Membaca soal</h3></summary>
<p><strong>Brief:</strong> Menganalisis spesifikasi soal gabungan yang memuat persyaratan satuan, arah tujuan, dan efisiensi.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merangkum semua syarat soal gabungan dalam daftar singkat.</p>
<h4>Poin bahasan</h4>
<ul><li>Identifikasi tujuan (minimasi vs maksimasi).</li><li>Periksa dimensi ($m$ vs $n$) dan keberadaan sel terlarang.</li><li>Tentukan baseline pembanding untuk laporan akhir.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Checklist identifikasi soal: (tujuan, dimensi, kendala larangan, baseline).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Klasifikasi model menentukan apakah perlu dummy dan/atau Big-$M$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks gabungan $M_{17}$ ([14, 18, 12, 16]; [17, 15, 19, 13]; [16, 14, 15, 18]; [13, 17, 14, 15]) bertujuan minimasi $4\times 4$ seimbang tanpa larangan.</li><li>Latihan: Urutan langkah mana yang dilakukan lebih dulu jika soal maksimasi sekaligus tak seimbang? Kunci: Tambahkan dummy bernilai keuntungan $0$, lalu ubah ke regret.</li></ul>
<h4>Batas Cakupan</h4>
<p>Analisis persyaratan masalah gabungan.</p>
<h4>Keterkaitan</h4>
<p>Menuju penyelesaian penuh di Subbab B; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mereduksi angka tanpa memastikan apakah soal bertujuan minimasi atau maksimasi.</p>
</details>

<details><summary><h3>B. Menyelesaikan</h3></summary>
<p><strong>Brief:</strong> Mengerjakan penyelesaian penuh matriks $M_{17}$ dari reduksi awal hingga penugasan optimal.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuntaskan seluruh tahapan Hungarian tanpa bantuan langkah antara.</p>
<h4>Poin bahasan</h4>
<ul><li>Reduksi baris lalu reduksi kolom.</li><li>Tarik garis minimum dan lakukan perbaikan $\theta$ bila $k<4$.</li><li>Ekstrak 4 pasangan optimal independen.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Proses lengkap dari matriks asli $M_{17}$ menuju pasangan optimal $\pi^*$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$Z^* = \sum_{i=1}^4 c_{i,\pi^*(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{17}$: [14, 18, 12, 16]; [17, 15, 19, 13]; [16, 14, 15, 18]; [13, 17, 14, 15]. Penugasan optimal: P1→T3, P2→T4, P3→T2, P4→T1 dengan biaya minimum $Z^* = 52$.</li><li>Latihan: Hitung jumlah batas bawah reduksi baris $M_{17}$. Kunci: $12+13+14+13=52$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Penyelesaian gabungan terpadu.</p>
<h4>Keterkaitan</h4>
<p>Diperiksa menyeluruh pada Subbab C; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan pembaruan batas bawah setelah menarik ulang garis.</p>
</details>

<details><summary><h3>C. Memeriksa</h3></summary>
<p><strong>Brief:</strong> Melakukan audit berlapis (kelayakan bijeksi, biaya asli, dan perbandingan batas bawah).</p>
<h4>Tujuan</h4>
<p>Pembaca mampu memastikan tidak ada celah galat pada solusi gabungan.</p>
<h4>Poin bahasan</h4>
<ul><li>Cek keunikan baris dan kolom.</li><li>Hitung ulang jumlah dari matriks $M_{17}$ asli.</li><li>Bandingkan dengan batas bawah akhir dan rata-rata $\bar{Z}$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rata-rata permutasi $M_{17}$ adalah $\bar{Z} = \frac{1}{4}\sum\sum c_{ij}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\bar{Z}(M_{17}) = 246/4 = 61{,}50$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: $Z^* = 52 \le \bar{Z} = 61{,}50$ (konsisten).</li><li>Latihan: Hitung persentase penghematan terhadap $\bar{Z}$. Kunci: $15{,}45\%$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Audit terpadu hasil gabungan.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan kesimpulan akhir di Subbab D; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan uji batas bawah karena mengira jawaban sudah pasti benar.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Menyajikan rekomendasi keputusan final beserta perbandingan efisiensi dan keterbatasan asumsi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun kesimpulan manajerial yang ringkas, terukur, dan transparan.</p>
<h4>Poin bahasan</h4>
<ul><li>Nyatakan pasangan optimal dengan jelas.</li><li>Sebutkan penghematan terhadap rata-rata maupun baseline.</li><li>Cantumkan catatan asumsi bahwa biaya satuan bersifat konstan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesimpulan manajerial mengikat angka optimal dengan tindakan operasional nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rekomendasi: terapkan $\pi^*$ dengan penghematan $\Delta Z$ per siklus.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Penerapan $\pi^*$ pada $M_{17}$ memberi biaya $52$, menghemat $9{,}50$ dibanding rata-rata.</li><li>Latihan: Kapan hasil ini harus dihitung ulang? Kunci: Bila ada pekerja absen, tugas baru, atau perubahan tarif biaya.</li></ul>
<h4>Batas Cakupan</h4>
<p>Sintesis keputusan gabungan.</p>
<h4>Keterkaitan</h4>
<p>Ditutup oleh pemeriksaan akhir di Subbab E; Sumber: Burkard dkk. (2009), Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu hasil penugasan berlaku selamanya tanpa evaluasi ulang.</p>
</details>

<details><summary><h3>E. Memeriksa penugasan</h3></summary>
<p><strong>Brief:</strong> Uji akhir penguasaan menyeluruh sebelum kajian kasus penutup (Bab 18).</p>
<h4>Tujuan</h4>
<p>Pembaca memastikan seluruh 17 bab telah terhubung menjadi satu alur pemecahan masalah utuh.</p>
<h4>Poin bahasan</h4>
<ul><li>Pastikan seluruh konsep (maksimasi, tak seimbang, terlarang) terkuasai.</li><li>Pastikan kemampuan membaca matriks asli dan menyusun laporan terjaga.</li><li>Siap menerapkan model pada kasus nyata akademik di Bab 18.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kesiapan penuh mencakup ketepatan hitung, validasi, dan komunikasi hasil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur terintegrasi: data $\to$ model $\to$ Hungarian $\to$ audit $\to$ laporan.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Seluruh teknik Bab 1–16 diuji berhasil pada $M_{17}$.</li><li>Latihan: Sebutkan perbedaan utama masalah penugasan (Buku 20) dengan masalah transportasi (Buku 19). Kunci: Penugasan mensyaratkan pasokan dan permintaan bernilai tepat $1$ (satu-ke-satu).</li></ul>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 17 menuju Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Jembatan ke Kajian Kasus Pembagian Kelas Mengajar (Bab 18); Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan kapasitas umum transportasi ke dalam penugasan biner.</p>
</details>

</details>

<details><summary><h2>Bab 18: Kajian kasus pembagian kelas mengajar</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh kerangka Buku 20 pada kajian kasus akademik nyata: menugaskan empat dosen untuk mengampu empat kelas mata kuliah agar total waktu persiapan minimum.</p>

<details><summary><h3>A. Membaca data</h3></summary>
<p><strong>Brief:</strong> Memetakan data jam persiapan mengajar dari empat dosen terhadap empat kelas mata kuliah.</p>
<h4>Tujuan</h4>
<p>Pembaca mampu merumuskan tujuan minimasi beban persiapan dalam konteks penjadwalan akademik.</p>
<h4>Poin bahasan</h4>
<ul><li>Empat dosen: Dosen A, B, C, D.</li><li>Empat kelas: K1, K2, K3, K4.</li><li>Nilai sel $c_{ij}$ adalah estimasi jam persiapan mingguan.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Beban persiapan $c_{ij}$ (jam/minggu) ingin diminimalkan agar beban kerja total paling ringan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$\min T = \sum_{i=1}^4\sum_{j=1}^4 c_{ij}x_{ij}$ (jam/minggu).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Nilai jam persiapan berkisar antara $6$ hingga $9$ jam per minggu.</li><li>Latihan: Jika satu dosen memiliki keahlian sangat kuat pada dua kelas sekaligus, aturan apa yang tetap mengikat? Kunci: Satu dosen mengampu tepat satu kelas pada skema dasar ini.</li></ul>
<h4>Batas Cakupan</h4>
<p>Ekstraksi data kasus akademik.</p>
<h4>Keterkaitan</h4>
<p>Menuju penyusunan matriks di Subbab B; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengubah nilai jam persiapan menjadi maksimasi tanpa alasan yang jelas.</p>
</details>

<details><summary><h3>B. Menyusun matriks</h3></summary>
<p><strong>Brief:</strong> Membentuk matriks biaya persiapan $M_{18}$ berukuran $4\times 4$ secara rapi.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuliskan matriks jam persiapan lengkap dengan label dosen dan kelas.</p>
<h4>Poin bahasan</h4>
<ul><li>Baris: Dosen A, B, C, D.</li><li>Kolom: K1, K2, K3, K4.</li><li>Verifikasi kembali dimensi persegi $4\times 4$.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks persiapan $M_{18} = [c_{ij}]_{4\times 4}$ dalam satuan jam/minggu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$M_{18}$ = [8, 6, 9, 7]; [7, 8, 6, 9]; [9, 7, 8, 6]; [6, 9, 7, 8].</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{18}$ memiliki nilai minimum baris $r = [6,6,6,6]$ (batas bawah $24$ jam).</li><li>Latihan: Apakah terdapat optimum alternatif pada $M_{18}$? Kunci: Cek apakah semua diagonal/siklus bernilai $6$ dapat dipilih bersama.</li></ul>
<h4>Batas Cakupan</h4>
<p>Konstruksi matriks kajian kasus.</p>
<h4>Keterkaitan</h4>
<p>Diselesaikan pada Subbab C; Sumber: Winston (2004), Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Salah menuliskan salah satu baris sehingga matriks kehilangan simetri data asli.</p>
</details>

<details><summary><h3>C. Menyelesaikan</h3></summary>
<p><strong>Brief:</strong> Menjalankan metode Hungarian hingga menemukan pembagian kelas dengan total jam persiapan minimum.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyelesaikan kajian kasus akademik penuh secara akurat.</p>
<h4>Poin bahasan</h4>
<ul><li>Reduksi baris mengurangi seluruh entri dengan $6$.</li><li>Periksa ketersediaan 4 nol independen pasca reduksi baris.</li><li>Tentukan pembagian kelas yang menghasilkan total jam terendah.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Total jam persiapan optimal $T^*$ merupakan batas bawah mutlak beban departemen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>$T^* = \sum_{i=1}^4 c_{i,\pi^*(i)}$.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Matriks $M_{18}$: [8, 6, 9, 7]; [7, 8, 6, 9]; [9, 7, 8, 6]; [6, 9, 7, 8]. Penugasan optimal: Dosen A→K2, Dosen B→K3, Dosen C→K4, Dosen D→K1 dengan biaya minimum $Z^* = 24$.</li><li>Latihan: Berapakah selisih $T^*$ terhadap batas bawah reduksi baris $24$ jam? Kunci: $0$ jam (tepat nol!).</li></ul>
<h4>Batas Cakupan</h4>
<p>Penyelesaian penuh kajian kasus Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Ditafsirkan dalam kesimpulan akademik pada Subbab D; Sumber: Hillier &amp; Lieberman (2021), Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Melanjutkan perbaikan matriks padahal $k=4$ nol independen sudah tercapai.</p>
</details>

<details><summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Brief:</strong> Mengevaluasi manfaat praktis dan batas cakupan model penugasan satu-ke-satu bagi ketua program studi.</p>
<h4>Tujuan</h4>
<p>Pembaca memahami kapan model ini cukup dan kapan harus beralih ke pemrograman integer (Buku 21).</p>
<h4>Poin bahasan</h4>
<ul><li>Total jam persiapan departemen tertekan hingga minimum mutlak $24$ jam/minggu.</li><li>Setiap dosen memperoleh beban tepat satu kelas sehingga distribusi adil.</li><li>Bila satu dosen wajib mengajar 2 kelas atau ada syarat bentrok ruang waktu, gunakan Pemrograman Integer (Buku 21).</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas transisi: Buku 20 (satu-ke-satu murni) menuju Buku 21 (kendala majemuk/biner umum).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Efisiensi vs diagonal $(8+8+8+8=32\text{ jam})$: hemat $8$ jam/minggu ($25\%$).</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Penghematan $8$ jam/minggu selama 14 minggu perkuliahan setara dengan $112$ jam kerja dosen per semester.</li><li>Latihan: Mengapa kasus bentrok jadwal antar-kelas memerlukan Buku 21? Kunci: Karena memerlukan kendala biner tambahan di luar struktur bijeksi dasar.</li></ul>
<h4>Batas Cakupan</h4>
<p>Evaluasi kebijakan akademik &amp; transisi ke Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Menutup kajian kasus menuju format dokumentasi Subbab E; Sumber: Burkard dkk. (2009), Bab 1.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan kendala kuota multi-kelas ke dalam matriks $4\times 4$ tanpa memodifikasi model.</p>
</details>

<details><summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Brief:</strong> Menyusun surat keputusan pembagian tugas mengajar yang ringkas, adil, dan siap disahkan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendokumentasikan hasil akhir penjadwalan dalam format resmi departemen.</p>
<h4>Poin bahasan</h4>
<ul><li>Cantumkan tabel final Dosen → Kelas → Jam Persiapan.</li><li>Sertakan total jam persiapan minimum dan perbandingan terhadap rata-rata.</li><li>Lampirkan matriks sumber $M_{18}$ untuk transparansi akademik.</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dokumen keputusan akademik merangkum jadwal $\pi^*$, total jam $T^*$, dan efisiensi $25\%$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi final: 4 dosen terpetakan ke 4 kelas unik dengan total $24$ jam/minggu.</p>
<h4>Contoh &amp; latihan</h4>
<ul><li>Contoh: Rata-rata seluruh 24 permutasi $M_{18}$ adalah $30$ jam; optimum $24$ jam menghemat $6$ jam/minggu ($20\%$).</li><li>Latihan: Bagaimana mengaudit surat keputusan sebelum tanda tangan? Kunci: Pastikan tiap kelas muncul tepat satu kali dan tiap dosen mendapat tepat satu kelas.</li></ul>
<h4>Batas Cakupan</h4>
<p>Dokumentasi akhir kajian kasus penutup Buku 20.</p>
<h4>Keterkaitan</h4>
<p>Penutup keseluruhan Buku 20; kelanjutan ke Pemrograman Integer ada di Buku 21; Sumber: Taha (2017), Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menerbitkan jadwal tanpa mencantumkan matriks sumber dan verifikasi keadilan beban.</p>
</details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Burkard, R., Dell'Amico, M., &amp; Martello, S. (2009). <em>Assignment Problems</em>. SIAM.</li>
  <li>Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (11th ed.). McGraw-Hill.</li>
  <li>König, D. (1931). Gráfok és mátrixok. <em>Matematikai és Fizikai Lapok</em>, 38, 116–119.</li>
  <li>Kuhn, H. W. (1955). The Hungarian method for the assignment problem. <em>Naval Research Logistics Quarterly</em>, 2(1–2), 83–97.</li>
  <li>Munkres, J. (1957). Algorithms for the assignment and transportation problems. <em>Journal of the Society for Industrial and Applied Mathematics</em>, 5(1), 32–38.</li>
  <li>Taha, H. A. (2017). <em>Operations Research: An Introduction</em> (10th ed.). Pearson.</li>
  <li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (4th ed.). Thomson Brooks/Cole.</li>
</ul>

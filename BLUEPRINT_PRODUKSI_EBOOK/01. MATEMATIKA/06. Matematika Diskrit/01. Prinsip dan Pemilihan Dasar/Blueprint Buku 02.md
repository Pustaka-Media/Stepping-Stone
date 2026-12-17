<h1>Klasifikasi Objek dan Penghindaran Hitung Ganda</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 06. Matematika Diskrit | Rumpun 01. Prinsip dan Pemilihan Dasar | Berkas: Blueprint Buku 02.md | Sasaran Pembaca: Mahasiswa tahun pertama matematika, ilmu komputer, dan pembelajar mandiri setelah Buku 01 | Prasyarat: Aturan jumlah, aturan kali, prinsip komplemen, dan aturan pengurangan dua himpunan (Buku 01).</p>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas klasifikasi objek bertanda (berbeda) versus objek serupa (identik), metode slot kosong untuk menghindari hitung ganda, prinsip pembagian seragam dan tak seragam, teknik penandaan berlebih lalu pembagian (*overcounting and division*), pemartisian berdasarkan sifat dan tabel klasifikasi, serta kajian kasus penyusunan tim dan pembagian kelompok. Aturan jumlah dan kali dasar menjadi milik Buku 01; permutasi linear menjadi milik Buku 03; permutasi lingkaran dan bersyarat menjadi milik Buku 04; kombinasi formal, *stars and bars*, dan multiset menjadi milik Buku 05; serta prinsip sarang merpati menjadi milik Buku 06.</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>[S1] Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill, Bab 6 (§6.1 Division Rule &amp; §6.5 Indistinguishable Objects). <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</a></li>
<li>[S2] Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015). <em>Mathematics for Computer Science</em> (MIT 6.042J, Spring 2015), Bab 14 (§14.4 Division Rule &amp; §14.7 Counting Subsets). <a href="https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf">https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</a></li>
<li>[S3] Levin, O. (2016). <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-2), §1.1–§1.3 Counting &amp; Combinations. <a href="https://discrete.openmathbooks.org/dmoi2/sec_counting-addmult.html">https://discrete.openmathbooks.org/dmoi2/sec_counting-addmult.html</a></li>
<li>[S4] Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2018). <em>Mathematics for Computer Science</em> (MIT 6.042J, Spring 2018). <a href="https://courses.csail.mit.edu/6.042/spring18/mcs.pdf">https://courses.csail.mit.edu/6.042/spring18/mcs.pdf</a></li>
</ul>

<details>
<summary><h2>Bab 1: Objek bertanda dan objek serupa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan pembedaan fundamental antara objek yang dapat dibedakan (*distinguishable*) dan objek identik (*indistinguishable*) sebagai kunci menghindari salah model dalam kombinatorika [S1] [S2].</p>

  <details>
  <summary><h3>A. Pengertian objek bertanda (berbeda)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kriteria objek yang masing-masing memiliki identitas unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan elemen-elemen dalam soal harus dianggap berbeda satu sama lain.</p>
  <h4>Poin bahasan</h4>
  <p>Label alami (nama orang, nomor seri, warna berbeda) dan uji pertukaran dua objek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan objek bertanda $A = \{a_1, a_2, \dots, a_n\}$ di mana $a_i \ne a_j$ untuk $i \ne j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan uji tukar: bila menukar posisi objek $x$ dan $y$ menghasilkan konfigurasi yang dapat dibedakan pengamat, maka $x$ dan $y$ bertanda. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 mahasiswa (`Rina, Tono, Dika, Sari`) selalu bertanda sehingga menukar dua mahasiswa di kursi berbeda mengubah hasil. Latihan: Tentukan apakah 3 buku berbeda judul di rak termasuk objek bertanda (kunci: ya, judul berbeda).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menghitung banyak susunan faktorial (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka seluruh klasifikasi objek di Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua orang berbeda sebagai objek serupa hanya karena memiliki peran atau tugas yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Pengertian objek serupa (identik)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan situasi ketika objek tidak dapat dibedakan satu sama lain secara fungsional atau visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali objek identik dan akibatnya terhadap berkurangnya jumlah konfigurasi unik.</p>
  <h4>Poin bahasan</h4>
  <p>Uji ketidakberbedaan (*indistinguishability*): pertukaran dua objek serupa menghasilkan susunan yang tampak sama persis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Multiset berisi $k$ salinan identik ditulis $\{k \cdot x\}$; menukar dua salinan $x$ adalah transformasi identitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: apakah soal hanya peduli *berapa banyak* objek dari suatu jenis yang diterima tiap kotak, bukan *objek yang mana*? [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 koin seribuan baru yang identik dibagikan ke 2 celengan; memindahkan koin pertama ke celengan A dan koin kedua ke B sama saja dengan sebaliknya. Latihan: Identifikasi objek serupa pada susunan huruf `KAKAK` (kunci: tiga `K` identik, dua `A` identik).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus distribusi umum *stars and bars* dibahas di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 1.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memperlakukan koin identik seperti koin bernomor unik sehingga jumlah distribusi melambung jauh melebihi kenyataan.</p>
  </details>

  <details>
  <summary><h3>C. Matriks empat kombinasi objek dan wadah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun klasifikasi empat kuadran (*distinguishable/indistinguishable objects* vs *boxes*) sebagai peta konseptual (*Twelvefold Way* awal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan setiap soal penempatan ke salah satu dari empat kotak klasifikasi dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Objek berbeda/serupa $\times$ wadah berbeda/serupa; perubahan metode hitung antar-kuadran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat pasangan dasar: (B,B) = fungsi; (S,B) = distribusi multiset; (B,S) = partisi himpunan; (S,S) = partisi bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai pada kertas kerja: 'Objek: B/S' dan 'Wadah: B/S' sebelum memilih strategi hitung. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaruh 3 surat berbeda ke 2 kotak pos berbeda adalah (B,B) ($2^3=8$). Menaruh 3 bola identik ke 2 kotak berbeda adalah (S,B) (4 cara: `3+0, 2+1, 1+2, 0+3`). Latihan: Klasifikasikan 'membagi 4 peserta berbeda ke 2 kamar identik' (kunci: (B,S)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan peta klasifikasi; rumus Stirling/partisi bilangan berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta acuan lintas bab 1–18 Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kasus wadah bernama (Kota A, Kota B) dengan wadah tanpa nama (dua kardus identik).</p>
  </details>

  <details>
  <summary><h3>D. Wadah berlabel vs wadah tanpa label</h3></summary>
  <p><strong>Catatan:</strong> Menekankan dampak pemberian nama pada kotak atau kelompok terhadap faktor simetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jumlah pembagian kelompok berlabel (mis. Tim A dan Tim B) dari kelompok tak berlabel.</p>
  <h4>Poin bahasan</h4>
  <p>Simetri pertukaran wadah: membagi ke dua kelompok tak bernama menyatukan pasangan $(X,Y)$ dan $(Y,X)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua wadah berukuran sama tidak diberi label, setiap pembagian tak kosong terhitung tepat 2 kali saat wadah sementara dilabeli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: apakah hasil `{Ani, Budi} | {Citra, Dedi}` berbeda dari `{Citra, Dedi} | {Ani, Budi}`? [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 4 siswa ke 2 proyek berbeda (P1, P2) masing-masing 2 orang memberi 6 cara. Bila hanya membentuk '2 pasang diskusi setara', hasilnya $6/2=3$ cara. Latihan: Tentukan apakah pembagian ke 'shift pagi' dan 'shift malam' berlabel atau tidak (kunci: berlabel).</p>
  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke $k$ kelompok berukuran sama dibahas di Bab 7 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $2!$ ketika soal meminta membentuk dua tim tanpa nama atau jabatan khusus.</p>
  </details>

  <details>
  <summary><h3>E. Uji pertukaran sebagai penentu identitas</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prosedur praktis satu langkah untuk menentukan apakah suatu entitas dihitung sebagai bertanda atau serupa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji pertukaran mental pada setiap soal cerita ambigu.</p>
  <h4>Poin bahasan</h4>
  <p>Operasi transposisi $\tau(x,y)$ dan penilaian apakah pengamat mampu membedakan kondisi sebelum dan sesudah $\tau$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi $c$ ekuivalen dengan $\tau(c)$ ($c \sim \tau(c)$) jika dan hanya jika keduanya tak terbedakan menurut spesifikasi soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua elemen dalam contoh konkret, tukar keduanya, lalu baca ulang teks soal untuk memastikan apakah hasilnya dianggap baru. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kode biner `101`, menukar bit pertama dan ketiga menghasilkan `101` (sama persis -> bit `1` serupa). Menukar posisi 1 dan 2 menghasilkan `011` (berbeda -> posisi slot bertanda). Latihan: Lakukan uji pertukaran pada dua kartu `AS hati` dan `AS wajik` (kunci: berbeda/bertanda).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi grup formal atau lemma Burnside.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengalir ke penggunaan slot kosong di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya dari tampilan fisik objek tanpa memperhatikan apakah *soal* membedakannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Slot kosong</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan metode slot kosong sebagai alat konkret untuk memodelkan objek bertanda, mengurangi pilihan secara bertahap, serta memisahkan slot berbatas dan slot bebas [S1] [S3].</p>

  <details>
  <summary><h3>A. Representasi slot sebagai wadah berlabel urutan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan setiap posisi keputusan sebagai satu kotak slot berindeks $1, 2, \dots, k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan syarat susunan menjadi deretan kotak slot kosong yang jelas batasnya.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks slot selalu bertanda ($1, 2, \dots, k$); setiap slot menampung tepat satu objek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi slot $S = (\square_1, \square_2, \dots, \square_k)$ dengan domain pilihan $D_i$ di atas kotak ke-$i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar $k$ garis bawah atau kotak. Tulis label peran di bawahnya dan syarat himpunan di atasnya sebelum memasukkan angka. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Susunan 3 juara (Emas, Perak, Perunggu) dari 5 pelari digambarkan sebagai 3 slot berbeda dengan pilihan `5 | 4 | 3`, menghasilkan $60$. Latihan: Gambar model slot untuk kode 4 warna berurutan dari 6 warna boleh berulang (kunci: `6 | 6 | 6 | 6`, total $1.296$).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan notasi faktorial $P(n,r)$ dipelajari khusus di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan kali Buku 01 dengan klasifikasi objek Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai metode slot untuk memilih tim setara tanpa langkah koreksi pembagian urutan.</p>
  </details>

  <details>
  <summary><h3>B. Menempatkan slot berkapasitas terbatas</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan syarat subset elemen yang sah langsung pada slot yang bersangkutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi anotasi syarat (mis. vokal, genap, bukan 0) tepat di atas kotak slot yang relevan.</p>
  <h4>Poin bahasan</h4>
  <p>Slot bebas vs slot bersyarat; prinsip pengisian berurutan dari syarat paling sempit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kardinalitas domain $|D_i|$ wajib diperbarui setelah slot lain yang beririsan dengannya terisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis himpunan kandidat kecil di atas tiap slot agar pengurangan saat elemen dipakai ulang terlihat kasat mata. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 3 huruf berbeda dari `{A,E,B,C,D}` dengan slot tengah wajib vokal (`A,E`): isi tengah (2), lalu kiri (4), lalu kanan (3), total $2\times 4\times 3=24$. Latihan: Kode 3 digit berbeda dari `{0,1,2,3}` dengan slot pertama tak nol (kunci: `3 | 3 | 2`, total $18$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dua slot bersyarat yang saling beririsan kuat membutuhkan pemecahan kasus (Bab 4 dan Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Subbab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi slot kiri ke kanan secara kaku sehingga salah menghitung sisa pilihan di slot tengah yang bersyarat.</p>
  </details>

  <details>
  <summary><h3>C. Slot tetap (terkunci) dan penghapusan derajat bebas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa elemen dengan posisi tetap langsung memiliki faktor 1 dan menyederhanakan sisa slot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengunci posisi tetap lalu menghitung sisa susunan pada slot kosong yang tersisa saja.</p>
  <h4>Poin bahasan</h4>
  <p>Slot terkunci ($|D_i|=1$) mengurangi jumlah objek sekaligus jumlah slot aktif sebesar 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $m$ posisi dari $k$ slot dikunci oleh $m$ objek tertentu, masalah tereduksi menjadi $k-m$ slot dengan $n-m$ objek sisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coret objek yang sudah dikunci dari daftar kandidat, tandai kotaknya angka `1`, lalu fokus pada kotak kosong tersisa. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun 5 buku berbeda dengan buku Matematika wajib di tengah (slot 3): slot 3 = `1`, 4 slot lain = `4 | 3 | 1 | 2 | 1` = $24$. Latihan: Susun 4 kartu berbeda dengan As di slot terakhir (kunci: `3 | 2 | 1 | 1` = $6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus objek tetap yang boleh memilih satu dari *dua* posisi memakai faktor 2 di awal, bukan 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan pemodelan sebelum masuk ke slot dengan kekosongan opsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghapus objek yang sudah dikunci dari daftar pilihan slot bebas di sekitarnya.</p>
  </details>

  <details>
  <summary><h3>D. Slot opsional dan penghitungan posisi tak terpakai</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan keadaan di mana beberapa slot boleh dibiarkan kosong (*empty slot marker*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan simbol khusus `∅` (kosong) untuk menghitung penempatan ketika objek lebih sedikit daripada kotak.</p>
  <h4>Poin bahasan</h4>
  <p>Penambahan satu simbol semu 'kosong' ke dalam himpunan pilihan tiap slot yang boleh tak terisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menempatkan 1 objek opsional atau pilihan di masing-masing $k$ kotak dengan $t$ jenis warna: $(t+1)^k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah setiap slot boleh kosong secara independen. Jika ya, tambahkan opsi `∅` ke daftar kandidat slot tersebut. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 lampu yang masing-masing bisa mati (`∅`), merah, atau hijau, terdapat $3^4 = 81$ pola nyala lampu. Latihan: Jika paling sedikit 1 lampu wajib menyala, kurangkan pola semua mati (kunci: $81 - 1 = 80$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penempatan $n$ bola identik ke $k$ kotak dengan batas slot kosong tertentu (*stars and bars* di Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani slot fisik dengan representasi keadaan biner/terner.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi semua slot kosong saat soal mengatakan 'minimal satu terisi'.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan model 'memilih objek untuk slot' vs 'memilih slot untuk objek'</h3></summary>
  <p><strong>Catatan:</strong> Melatih fleksibilitas perspektif ganda antara sudut pandang slot dan sudut pandang objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arah pemetaan yang paling mudah dihitung (objek $\to$ slot atau slot $\to$ objek).</p>
  <h4>Poin bahasan</h4>
  <p>Dualisme pemetaan: setiap konfigurasi dapat dibangun dengan mengisi kotak satu per satu *atau* menempatkan objek satu per satu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada $k$ objek dan $n$ kotak (boleh lebih dari satu objek per kotak), memetakan objek $\to$ kotak memberi $n^k$ (bukan $k^n$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kedua arah pada soal kecil ($k=1, n=3$): satu objek masuk ke salah satu dari 3 kotak jelas memberi 3 cara, sehingga yang berpangkat adalah $k$ (banyak objek). [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaruh 2 surat berbeda ke 5 kotak pos berbeda: tiap surat memilih 1 dari 5 kotak -> $5^2 = 25$ (bukan $2^5=32$). Latihan: Menaruh 3 buku berbeda ke 4 rak berbeda yang cukup muat (kunci: $4^3 = 64$).</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat kapasitas maksimum 1 objek per kotak dibahas sebagai permutasi di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah galat klasik pembalikan basis dan pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'setiap kotak memilih 1 surat' saat satu kotak pos sebenarnya boleh menerima beberapa surat sekaligus.</p>
  </details>

  <details>
  <summary><h3>F. Uji keunikan setiap hasil slot</h3></summary>
  <p><strong>Catatan:</strong> Memastikan apakah dua isian slot berbeda benar-benar menghasilkan konfigurasi akhir berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ketika label slot yang dibuat hanya bersifat artifisial sehingga memicu hitung ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Slot bermakna nyata (juara 1, 2) vs slot buatan (tangan kiri/kanan saat memilih dua kartu yang nanti disatukan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika label slot bersifat buatan dan dapat ditukar tanpa mengubah objek akhir, wajib dilakukan pembagian simetri (Bab 7–8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua hasil isian slot yang sama isinya tetapi beda urutannya, lalu evaluasi apakah keduanya sama menurut tujuan soal. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Slot `[Tim 1 | Tim 2]` untuk memilih 2 anggota panitia *setara* menghasilkan `[Ali | Budi]` dan `[Budi | Ali]` yang sebenarnya sama. Latihan: Tentukan apakah slot `[Ketu | Bend]` bersifat nyata atau buatan (kunci: nyata).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 2 dan membuka klasifikasi saling lepas di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kontrol mutu sebelum lanjut ke Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua kotak yang digambar di kertas kerja otomatis membedakan hasil akhir soal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Klasifikasi saling lepas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan teknik mengelompokkan objek dan kasus menjadi kelas-kelas ekuivalensi yang saling lepas agar setiap elemen terhitung tepat satu kali [S1] [S2].</p>

  <details>
  <summary><h3>A. Membentuk kelas klasifikasi yang bersih</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan semesta masalah menjadi kelas-kelas terpisah menurut satu sifat diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kelas klasifikasi yang memenuhi syarat tidak beririsan dan menyeluruh.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat diskriminator tunggal (mis. jumlah objek bertipe A, paritas, ukuran kelompok).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas $K_1,\dots,K_m$ membentuk partisi: $K_i \cap K_j = \emptyset$ dan $\bigsqcup_i K_i = S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu variabel bulat $x$ yang nilainya unik untuk setiap objek di $S$, lalu bentuk kelas $K_v = \{s \in S \mid x(s) = v\}$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengklasifikasikan 3 lemparan koin menurut *jumlah* Angka (`0, 1, 2, 3`): masing-masing 1, 3, 3, 1 hasil; total $1+3+3+1=8$. Latihan: Klasifikasikan string biner panjang 4 menurut jumlah bit '1' (kunci: 0:'1', 1:'4', 2:'6', 3:'4', 4:'1'; total 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan rumus koefisien binomial umum $\binom{n}{k}$ (milik Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan jumlah Buku 01 dengan analisis klasifikasi Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua sifat yang tidak eksklusif sebagai label kelas sehingga elemen tertentu masuk dua kelas.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi berdasarkan pola sebaran (komposisi)</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan pembagian objek serupa ke wadah berbeda berdasarkan pola angka sebaran (mis. `3-0`, `2-1`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendata semua pola distribusi ukuran secara terurut turun agar tidak ada pola terlewat.</p>
  <h4>Poin bahasan</h4>
  <p>Pola distribusi terurut turun $c_1 \ge c_2 \ge \dots \ge c_r$ dengan $\sum c_i = n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mendaftar pola distribusi dari yang paling timpang (mis. `4,0,0`) hingga paling merata (mis. `2,1,1`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan urutan menurun ($c_1 \ge c_2 \ge \dots$) saat mendaftar pola, lalu hitung banyak permutasi wadah untuk tiap pola. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 4 bola identik ke 2 kotak *berbeda*: pola `(4,0)` ada 2 cara (`4+0, 0+4`), pola `(3,1)` ada 2 cara, pola `(2,2)` ada 1 cara; total 5 cara. Latihan: Daftarkan pola menurun untuk membagi 5 bola identik ke 3 kotak *identik* (kunci: `(5,0,0), (4,1,0), (3,2,0), (3,1,1), (2,2,1)` -> 5 cara).</p>
  <h4>Batas Cakupan</h4>
  <p>Formula tertutup fungsi partisi $p(n)$ di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 1.C dengan penghitungan terstruktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendaftarkan pola `(2,1)` dan `(1,2)` sebagai dua pola terpisah saat kotak sebenarnya identik.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi menurut kasus batas dan kasus normal</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan konfigurasi ekstrem (nol elemen, semua elemen sama) dari konfigurasi campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisolasi kasus tepi agar perhitungan kelas utama tetap seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Isolasi kasus khusus (*edge-case isolation*) untuk mempertahankan simetri kelas reguler.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= |K_{\text{tepi}}| + |K_{\text{normal}}|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah elemen ekstrem (mis. angka 0, elemen kembar, atau tim kosong) merusak faktor pembagian simetri. Jika ya, pisahkan lebih dulu. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung urutan 3 kotak yang boleh menampung bola identik dengan minimal 2 kotak terisi. Pisahkan pola '(3,0,0)' (3 cara) dari seluruh $10$ cara, tersisa $7$ cara. Latihan: Hitung pola membagi 4 bola identik ke 2 kotak berbeda tanpa kotak kosong (kunci: `(3,1),(2,2),(1,3)` -> 3 cara).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan pembagian bilangan besar masuk kombinatorika lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan aturan pembagian saat faktor simetri tidak seragam (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mencampur kasus tepi ke dalam rumus simetri sehingga menghasilkan angka pecahan (bukan bilangan bulat).</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi kelengkapan dengan penjumlahan semesta</h3></summary>
  <p><strong>Catatan:</strong> Mengecek apakah jumlah ukuran seluruh kelas klasifikasi cocok dengan total semesta yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan ukuran semesta $|S|$ sebagai penguji kebenaran partisi.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas konservasi hitung: $\sum_{i=1}^m |K_i| = |S|$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika hasil penjumlahan kelas $< |S|$, ada elemen terlewat; jika $> |S|$, pasti ada elemen terhitung ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $|S|$ dengan cara bebas (mis. aturan kali polos), lalu bandingkan dengan jumlah seluruh kelas klasifikasi. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Total pasangan dua dadu 6 sisi adalah 36. Klasifikasi selisih mutlak mata dadu: selisih 0 (6), 1 (10), 2 (8), 3 (6), 4 (4), 5 (2). Cek: $6+10+8+6+4+2 = 36$ (cocok!). Latihan: Verifikasi klasifikasi jumlah dua dadu 4 sisi menurut genap vs ganjil (kunci: genap 8, ganjil 8, total 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji statistik chi-kuadrat.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin verifikasi silang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima tabel klasifikasi tanpa pernah menjumlahkan kembali total seluruh kelas terhadap semesta.</p>
  </details>

  <details>
  <summary><h3>E. Transisi dari daftar kecil ke klasifikasi umum</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan eksperimen klasifikasi pada $n=2,3,4$ untuk melihat pola jumlah kelas yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak aturan umum pemisahan kelas dari uji eksplisit berukuran kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Induksi empiris untuk menemukan invariansi klasifikasi sebelum pembuktian analitis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catat tabel `(ukuran n, daftar kelas, total)` untuk minimal 3 nilai kecil berturut-turut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah setiap kelas memiliki pola perhitungan serupa ketika $n$ dinaikkan satu satuan. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembagian $n$ bola identik ke 2 kotak berbeda: $n=1$ (2), $n=2$ (3), $n=3$ (4), pola umum $n+1$. Latihan: Lakukan uji serupa untuk pembagian $n$ koin identik ke 2 kotak berbeda tanpa kotak kosong (kunci: $n=2\to 1, n=3\to 2, n=4\to 3$, pola $n-1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai alat bantu intuisi, bukan pengganti bukti matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 menuju analisis tumpang tindih di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan rumus umum hanya dari 1 atau 2 nilai kecil yang kebetulan cocok.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kasus yang tumpang tindih</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik mengurai tumpang tindih antar-kelas melalui identifikasi irisan, pemisahan eksklusif, dan pengurangan korektif [S1] [S3].</p>

  <details>
  <summary><h3>A. Mengenali tumpang tindih tersembunyi pada klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih deteksi irisan yang tidak terlihat jelas pada rumusan kalimat soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan elemen yang diam-diam memenuhi lebih dari satu kategori klasifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Overlap implisit (mis. kata 'minimal satu huruf A' dan 'minimal satu angka 1').</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas $C_1$ dan $C_2$ tumpang tindih jika $\exists s \in S$ sehingga $s \in C_1 \land s \in C_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba bangun satu objek konkret yang secara bersamaan mematuhi syarat kategori 1 *dan* syarat kategori 2. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam membagi 4 objek ke 2 kotak, kategori 'Kotak 1 berisi minimal 1 objek' dan 'Kotak 2 berisi minimal 1 objek' beririsan (semua pembagian tak kosong ada di keduanya). Latihan: Cari satu saksi irisan antara kategori 'bilangan habis dibagi 4' dan 'bilangan berakhir 0' (kunci: `20` atau `40`).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus umum inklusi-eksklusi untuk $\ge 3$ sifat di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3 dengan pemeriksaan kerawanan tumpang tindih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua kategori tak beririsan hanya karena kalimat deskripsinya berfokus pada sisi berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung koreksi irisan pada kasus klasifikasi ganda</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan $|C_1 \cup C_2| = |C_1| + |C_2| - |C_1 \cap C_2|$ pada kelas klasifikasi terapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $|C_1 \cap C_2|$ secara langsung lalu mengoreksi total gabungan.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi langsung syarat ganda: objek harus memenuhi sifat 1 **dan** sifat 2 sekaligus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi $= |C_1 \cap C_2|$ dihitung dengan menempatkan kedua syarat ke slot secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah kata 'atau' menjadi 'dan', bentuk spesifikasi slot tunggal yang memenuhi keduanya, hitung $|C_1 \cap C_2|$, lalu kurangkan. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 52 kartu bridge, kartu bernilai genap (`2,4,6,8,10`: 20 kartu) atau kartu berwarna hitam (26 kartu). Irisan (genap dan hitam) $=10$. Total $=20+26-10=36$. Latihan: String 3 huruf dari `{A,B,C}` yang mulai `A` (9) atau berakhir `C` (9) (kunci: irisan mulai `A` akhir `C` = 3; total $9+9-3=15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengulangan contoh dasar Buku 01 dihindari; fokus pada pemodelan irisan klasifikasi objek.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi sebelum memakai metode pembagian Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung irisan karena menukar syarat 'dan' dengan perkalian $|C_1|\cdot |C_2|$.</p>
  </details>

  <details>
  <summary><h3>C. Memecah tumpang tindih menggunakan sifat eksklusif baru</h3></summary>
  <p><strong>Catatan:</strong> Mengganti dua kelas beririsan menjadi tiga kelas yang benar-benar terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi dua syarat menjadi `$A$ saja`, `$B$ saja`, dan `$A$ & $B$`.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi blok eksklusif: $A\setminus B$, $B\setminus A$, $A\cap B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|A\cup B| = |A\setminus B| + |B\setminus A| + |A\cap B|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung elemen yang memenuhi kedua syarat dulu ($A\cap B$), lalu isi dua blok eksklusif dengan pengurangan. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Anggota panitia dari 30 siswa: 16 menguasai desain, 12 menguasai video, 5 keduanya. Pecah eksklusif: hanya desain (11), hanya video (7), keduanya (5); total 23. Latihan: Dari 1–50, pecah kelipatan 5 dan kelipatan 2 menjadi tiga blok eksklusif (kunci: hanya-5: 5, hanya-2: 20, keduanya: 5; total 30).</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram Venn 3 lingkaran di luar bahasan utama buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keteraturan struktur untuk tabel klasifikasi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan nilai `keduanya` ke luar atau mengabaikannya saat sudah menghitung blok `hanya desain` dan `hanya video`.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari tumpang tindih lewat urutan posisi dominan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan 'hitung suatu objek pada kelas kategori terkecil/terawal yang dipenuhinya'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan penanda prioritas untuk memaksa setiap objek memilih tepat satu kelas.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan pemecah seri (*tie-breaking rule*): misalnya 'berdasarkan cacat *terkecil* atau posisi *paling kiri*'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu objek cocok pada indeks $i_1 < i_2$, aturan prioritas memasukkannya hanya ke kelas $i_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan syarat $P_1, P_2, P_3$. Kelas $k$ didefinisikan sebagai: memenuhi $P_k$ **dan gagal** $P_1,\dots,P_{k-1}$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 3 huruf dari `{X,Y,Z}` yang memuat `X`: bagi menurut posisi `X` paling kiri: pos 1 ($9$), pos 2 (bukan X di 1 -> $2\times 3=6$), pos 3 ($2\times 2=4$). Total $9+6+4=19$ (cek komplemen: $27-8=19$). Latihan: Lakukan hal serupa untuk kode 2 digit (`0–9`) yang memuat minimal satu `8` (kunci: pos 1: 10, pos 2 bukan pos 1: 9; total 19).</p>
  <h4>Batas Cakupan</h4>
  <p>Skala banyak syarat ($k \ge 5$) umumnya lebih ringkas dengan metode komplemen.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan teknik profesional penghindaran tumpang tindih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan aturan prioritas di awal tetapi lupa memasukkan syarat 'gagal pada syarat sebelumnya' saat menghitung kelas ke-2 dan ke-3.</p>
  </details>

  <details>
  <summary><h3>E. Mengaudit kasus tumpang tindih pada pembagian grup</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi mengapa pembagian objek ke beberapa kelompok dengan syarat 'minimal satu orang ahli' rawan hitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi double-count saat memilih orang berkeahlian tertentu lebih dulu lalu memilih sisa secara bebas.</p>
  <h4>Poin bahasan</h4>
  <p>Jebakan 'pilih 1 ahli dulu, lalu pilih 2 bebas dari sisa': kasus dengan 2 ahli terhitung dua kali!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih *tepat* 1 ahli (bukan minimal 1), lalu *tepat* 2 ahli, dst.; atau pakai komplemen (total - tanpa ahli).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tanya: jika sebuah tim kebetulan berisi 2 ahli (`A1, A2`), berapa kali tim itu muncul dalam prosedur pemilihan saya? [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 2 ahli (`A1, A2`) dan 3 pemula (`P1, P2, P3`), memilih 2 orang yang memuat minimal 1 ahli. Cara salah: '1 ahli (2) $\times$ 1 sisa (4) = 8' (menghitung `{A1,A2}` dua kali!). Benar (komplemen): total 10 pasang - tanpa ahli (3 pasang `P1P2,P1P3,P2P3`) = 7. Latihan: Cek jumlah cara tepat 1 ahli + tepat 2 ahli pada contoh di atas (kunci: $(2\times 3) + 1 = 7$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kombinasi formal $\binom{n}{r}$ dibahas mendalam di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan kuat menuju Bab 18 (kajian kasus penyusunan tim).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pemilihan '1 wajib + sisa bebas' selalu saling lepas padahal sisa bebas dapat mengandung anggota kelompok wajib kedua.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menghitung dengan slot berlabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kasus penempatan objek ke slot/posisi yang memiliki identitas jelas (nama jabatan, warna kotak, urutan waktu) untuk melatih ketelitian perhitungan berstruktur [S1] [S2].</p>

  <details>
  <summary><h3>A. Slot jabatan dan peran unik dalam organisasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemilihan untuk slot peran berlabel (`Ketua, Sekretaris, Bendahara`) dari tim homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak pengisian struktur jabatan yang tiap slotnya berbeda tanggung jawab.</p>
  <h4>Poin bahasan</h4>
  <p>Peran berlabel unik berarti menukar dua orang selalu menghasilkan struktur organisasi berbeda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $r$ jabatan unik dari $n$ kandidat berbeda (satu orang maksimal 1 jabatan): $n(n-1)\cdots(n-r+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi slot jabatan satu per satu dari syarat paling ketat ke paling longgar. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 9 kandidat, mengisi 3 jabatan berbeda (ketua, wakil, bendahara): $9\times 8\times 7 = 504$. Latihan: Jika seorang kandidat boleh memegang maksimal 1 jabatan tetapi ketua harus dari 4 anggota senior (kunci: $4\times 8\times 7 = 224$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika satu orang boleh merangkap dua jabatan, faktor tiap slot kembali penuh $n^r$ (Subbab 5.B).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 2 dalam domain organisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hasil dengan $3!$ padahal tiap posisi memiliki jabatan dan wewenang yang berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Rangkap jabatan dan pemetaan bebas ke slot berlabel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penugasan ketika satu objek boleh mengisi lebih dari satu slot berlabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan aturan pengisian slot dengan rangkap versus tanpa rangkap.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi total dari himpunan slot $J$ ke himpunan kandidat $K$ memiliki $|K|^{|J|}$ cara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|J|=r$ slot dan $|K|=n$ kandidat (boleh rangkap bebas), total $= n^r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan secara eksplisit: apakah dua slot berlabel boleh diisi oleh orang/elemen yang sama? [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 5 dosen, memilih pembimbing untuk 3 tugas akhir berbeda (satu dosen boleh membimbing lebih dari satu tugas): $5^3 = 125$. Latihan: Hitung jika syaratnya satu dosen paling banyak membimbing satu tugas (kunci: $5\times 4\times 3 = 60$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas maksimum beban kerja (mis. maksimal 2 tugas per dosen) masuk ke topik pembatasan distribusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep fungsi berhingga ke penugasan slot.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $5\times 4\times 3$ ketika soal jelas mengizinkan seseorang memegang beberapa slot.</p>
  </details>

  <details>
  <summary><h3>C. Slot waktu berurutan pada eksperimen bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan jadwal atau urutan pengamatan sebagai slot berlabel waktu (`Hari 1, Hari 2, ...`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengamatan berurutan berlabel waktu dari kumpulan hasil tak berurut.</p>
  <h4>Poin bahasan</h4>
  <p>Label waktu selalu bertanda: hasil `(A di Hari 1, B di Hari 2)` berbeda dari `(B di Hari 1, A di Hari 2)`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total rencana $d$ hari dengan $k_t$ pilihan pada hari ke-$t$ adalah $\prod_{t=1}^d k_t$ (bila konstan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan label hari/sesi sebagai judul kotak slot dan periksa apakah opsi hari berikutnya berkurang. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 percobaan berbeda dijadwalkan tepat satu per hari pada Senin–Kamis: $4\times 3\times 2\times 1 = 24$. Latihan: Jika ada 6 percobaan tersedia dan hanya dipilih 2 untuk Senin dan Selasa (kunci: $6\times 5 = 30$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas batas bentrok waktu kompleks (lihat Buku 01 Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterhubungan dengan permutasi linear di Buku 03.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap urutan waktu tak penting hanya karena semua percobaan akhirnya selesai dikerjakan.</p>
  </details>

  <details>
  <summary><h3>D. Menempatkan objek bertanda ke wadah berlabel dengan kuota tetap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pembagian objek berbeda ke kotak berbeda ketika ukuran masing-masing kotak ditentukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai prinsip 'pilih untuk kotak 1, lalu sisa untuk kotak 2, dst.' secara berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Kuota tetap $(n_1, n_2, \dots, n_k)$ dengan $\sum n_i = n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= \frac{n!}{n_1! n_2! \cdots n_k!}$ (diperkenalkan lewat aturan kali bertahap dan koreksi urutan dalam tiap kotak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di dalam setiap kotak berlabel, urutan penempatan objek tidak dipedulikan sehingga ukuran $n_i$ membagi $n_i!$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 4 buku berbeda ke Tas Merah (2 buku) dan Tas Biru (2 buku). Mengisi 4 slot memberi $4!=24$, tetapi urutan 2 buku di Tas Merah ($2!$) dan 2 buku di Tas Biru ($2!$) tak penting -> $\frac{24}{2\times 2}=6$. Latihan: Membagi 3 surat berbeda ke Laci A (2 surat) dan Laci B (1 surat) (kunci: $\frac{6}{2\times 1}=3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi penuh koefisien multinomial dipelajari di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari slot berlabel ke prinsip pembagian Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $n_i!$ untuk urutan internal di dalam masing-masing kotak berlabel.</p>
  </details>

  <details>
  <summary><h3>E. Menguji label semu pada slot yang diberi nama</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan kewaspadaan ketika nama slot hanya bersifat sementara sehingga bisa ditukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan antara kotak berlabel permanen vs kotak yang sebenarnya simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: `Kotak Kiri` dan `Kotak Kanan` permanen berbeda; `Kelompok 1` dan `Kelompok 2` tanpa peran tambahan bersifat simetris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $k$ kotak berukuran sama hanya diberi nomor sementara $1..k$, bagi hasil dengan $k!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: apakah isi Kotak 1 dipindahkan ke Kotak 2 mengubah makna hasil di dunia nyata? [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasukkan 2 siswa ke Kamar 101 dan 2 siswa ke Kamar 102 (nomor berbeda -> tak dibagi 2). Membentuk 2 pasangan ganda tenis dari 4 siswa (tak ada nomor kamar -> dibagi $2!$). Latihan: Apakah pembagian 6 orang menjadi 3 pasangan sparring simetris? (kunci: ya, bagi $3!$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5 dan beralih ke objek serupa di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan Subbab 1.D dengan contoh operasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu membagi $k!$ untuk setiap kelompok walaupun kotak-kotaknya memiliki nama fungsi yang jelas berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Menghitung objek serupa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari dampak kemiripan objek terhadap berkurangnya susunan unik serta cara memodelkannya lewat pengisian posisi dan pola distribusi [S1] [S2].</p>

  <details>
  <summary><h3>A. Pengenalan susunan dengan satu jenis objek berulang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung susunan ketika sebagian objek identik dan sisanya berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat bagaimana mengidentifikasi dua objek serupa langsung memangkas banyak susunan menjadi setengahnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pola $k$ objek sama di antara $n$ slot menghasilkan faktor penyusutan tepat $k!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dari $n$ objek ada tepat $k$ yang identik (sisanya unik): $\frac{n!}{k!}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label sementara pada objek identik (`A1, A2`), hitung total $n!$, lalu hapus indeks label dengan membagi $k!$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun huruf `BUKU` (ada dua `U` identik): jika dilabeli `U1, U2` ada $4!=24$, tetapi menukar `U1` dan `U2` menghasilkan kata sama -> $24/2! = 12$. Latihan: Hitung susunan unik kata `SAYA` (kunci: $4!/2! = 12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum seluruh kata berhuruf sama multi-kelompok dikupas lanjut di Buku 03 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan mekanisme penghindaran hitung ganda oleh objek serupa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kata `BUKU` dengan $4!=24$ atau menguranginya dengan 2 ($24-2=22$) alih-alih membaginya dengan $2!$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung objek serupa dengan beberapa kelompok kembar</h3></summary>
  <p><strong>Catatan:</strong> Memperluas koreksi pembagian ke beberapa jenis objek yang masing-masing muncul beberapa kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi $n!$ dengan hasil kali faktorial ukuran setiap kelompok objek identik [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kelompok identik berukuran $n_1, n_2, \dots, n_m$ dengan $\sum n_i = n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak susunan linear unik $= \frac{n!}{n_1!\, n_2!\, \cdots\, n_m!}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung total objek $n$. 2) Hitung frekuensi tiap jenis unik $n_1,\dots,n_m$. 3) Evaluasi $\frac{n!}{\prod n_i!}$ (sederhanakan pencoretan sebelum mengalikan). [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun 2 bendera merah, 2 biru, dan 1 kuning dalam satu baris: $\frac{5!}{2!\,2!\,1!} = \frac{120}{4} = 30$. Latihan: Hitung susunan unik huruf kata `MAMA` (kunci: $\frac{4!}{2!\,2!} = 6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk permutasi melingkar dari objek identik tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan Subbab 6.A ke bentuk multi-kelompok.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan faktorial di penyebut ($n_1! + n_2!$) alih-alih mengalikannya ($n_1! \cdot n_2!$).</p>
  </details>

  <details>
  <summary><h3>C. Objek identik dalam wadah berbeda (enumerasi pola)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cara membagi sejumlah kecil objek identik ke 2 atau 3 wadah berbeda secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan semua vektor kapasitas $(x_1,\dots,x_k)$ dengan $\sum x_i = n$ untuk $n$ kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi bilangan bulat taknegatif $x_1 + x_2 + \dots + x_k = n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k=2$ wadah berbeda, banyak solusi adalah $n+1$. Untuk $k=3$, jumlahkan menurut nilai $x_1$: $\sum_{x_1=0}^n (n - x_1 + 1) = \frac{(n+1)(n+2)}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan penulisan vektor secara leksikografis agar tidak ada tupel yang terlewat atau tertulis ganda. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 3 koin identik ke 2 kotak berbeda: `(3,0), (2,1), (1,2), (0,3)` -> 4 cara. Membagi 3 koin identik ke 3 kotak berbeda: jika $x_1=0$ (4), $x_1=1$ (3), $x_1=2$ (2), $x_1=3$ (1); total $10$ cara. Latihan: Hitung cara membagi 4 bola identik ke 3 kotak berbeda (kunci: $5+4+3+2+1=15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian umum dengan metode bintang-garis (*stars and bars*) $\binom{n+k-1}{k-1}$ adalah fokus Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan terhadap Buku 05.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan kali $k^n$ untuk bola identik (padahal $k^n$ hanya sah bila bola bertanda).</p>
  </details>

  <details>
  <summary><h3>D. Syarat minimal satu objek serupa di tiap wadah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sebaran objek identik ke wadah berbeda tanpa menyisakan wadah kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan teknik 'pre-alokasi 1 objek per wadah' untuk menyederhanakan syarat wadah tak kosong.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi variabel $y_i = x_i - 1 \ge 0$ sehingga $\sum y_i = n - k$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n \ge k$, beri 1 objek ke tiap kotak dulu, lalu bagikan sisa $n-k$ objek secara bebas [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $n \ge k$ (jika $n < k$, jawabannya 0). 2) Distribusikan 1 ke tiap wadah. 3) Hitung sebaran bebas sisa $n-k$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 5 apel identik ke 3 piring berbeda agar tidak ada piring kosong. Taruh 1 apel di tiap piring (sisa 2). Bagi 2 apel sisa ke 3 piring berbeda: $3+2+1 = 6$ cara. Latihan: Membagi 6 buku identik ke 2 rak berbeda tanpa rak kosong (kunci: sisa 4 ke 2 rak -> $4+1 = 5$ cara).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas atas kapasitas tiap wadah (membutuhkan PIE).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan jumlah kotak kosong secara manual untuk 3 kotak tanpa menyadari satu kasus bisa punya 2 kotak kosong sekaligus.</p>
  </details>

  <details>
  <summary><h3>E. Objek serupa ke wadah serupa (pengenalan partisi kecil)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hasil akhir distribusi ketika kotak juga tak dapat dibedakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar partisi bilangan bulat kecil secara menurun untuk mencegah duplikasi urutan kotak.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat urutan kanonik $x_1 \ge x_2 \ge \dots \ge x_k \ge 0$ dengan $\sum x_i = n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap partisi bilangan ditulis dalam tepat satu urutan non-naik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis vektor kapasitas dari angka terbesar ke terkecil; jangan mengizinkan angka kanan lebih besar dari angka kiri. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menaruh 4 koin identik ke 2 kantong identik: `(4,0), (3,1), (2,2)` -> hanya 3 cara (bukan 5). Latihan: Menaruh 4 koin identik ke 3 kantong identik (kunci: `(4,0,0), (3,1,0), (2,2,0), (2,1,1)` -> 4 cara).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori partisi bilangan bulat $p(n)$ lanjutan di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi empat kuadran Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hasil `(S,B)` dengan $k!$ begitu saja, padahal untuk kotak identik faktor pembagian tidak seragam akibat kasus seperti `(2,2)` vs `(3,1)`!</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Prinsip pembagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini meresmikan *Division Rule* dari teori himpunan dan fungsi $k$-ke-1 serta menjelaskan secara tegas kapan pembagian menghasilkan angka eksak dan kapan gagal [S1] [S2].</p>

  <details>
  <summary><h3>A. Formulasi formal Aturan Pembagian (Division Rule)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat pemetaan surjektif $k$-ke-1 secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi pemetaan $k$-ke-1 dan menurunkan $|B| = |A|/k$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan terhitung berlebih $A$, himpunan sasaran $B$, dan fungsi $f: A \to B$ yang setiap serat (*fiber*) $f^{-1}(b)$ berukuran tepat $k$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f: A \to B$ bersifat $k$-ke-1 (untuk setiap $b \in B$, $|f^{-1}(b)| = k$), maka $|B| = |A|/k$ [S1] [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan $A$ yang mudah dihitung. 2) Definisikan pemetaan 'melupakan label/urutan' $f: A \to B$. 3) Buktikan setiap $b\in B$ memiliki *tepat* $k$ prapeta di $A$. 4) Bagi $|A|$ dengan $k$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berapa cara menempatkan 4 orang duduk mengelilingi meja bundar (hanya urutan relatif tetangga yang penting)? Ada $4!=24$ barisan lurus; tiap susunan bundar muncul tepat 4 kali akibat rotasi -> $24/4 = 6$ [S1]. Latihan: Dari 6 titik pada lingkaran, berapa banyak segitiga yang dapat dibentuk? (kunci: $6\times 5\times 4 / 3! = 20$).</p>
  <h4>Batas Cakupan</h4>
  <p>Permutasi lingkaran dengan syarat lanjutan dikupas pada Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Merumuskan versi formal dari Subbab 4.C Buku 01.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membagi $|A|$ dengan $k$ tanpa membuktikan bahwa ukuran serat sama untuk seluruh elemen $B$.</p>
  </details>

  <details>
  <summary><h3>B. Membuktikan keseragaman serat (fiber size)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bahwa tidak ada elemen $B$ yang memiliki prapeta lebih sedikit atau lebih banyak daripada $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keseragaman serat menggunakan contoh tepi sebelum membagi.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran serat $|f^{-1}(b)|$ harus konstan; bila ada $b_1, b_2$ dengan $|f^{-1}(b_1)| \ne |f^{-1}(b_2)|$, aturan pembagian polos gagal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $B$ terpartisi menjadi $B_1$ (serat $k_1$) dan $B_2$ (serat $k_2$), maka $|B| = \frac{|f^{-1}(B_1)|}{k_1} + \frac{|f^{-1}(B_2)|}{k_2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji minimal satu kasus paling simetris dan satu kasus paling tidak simetris di $B$; hitung ukuran serat keduanya. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 3 koin identik ke 2 kotak identik. Jika kotak sementara dilabeli (4 hasil: `30,21,12,03`), kita *tidak boleh* membagi $4/2=2$ secara polos karena kasus `30` (2 prapeta: `30,03`) punya serat 2, sedangkan jika $n=4$ ada `22` yang hanya punya serat 1 (`22`)! Latihan: Uji apakah $5/2$ adalah bilangan bulat saat membagi 4 bola identik ke 2 kotak identik (kunci: bukan, bukti langsung keseragaman gagal).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan Lemma Burnside untuk rata-rata titik tetap di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan terbesar dalam penerapan *Division Rule*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bila $|A|$ habis dibagi $k$ maka pembagian pasti sah (padahal bisa saja dua jenis serat tidak seragam kebetulan berjumlah kelipatan $k$).</p>
  </details>

  <details>
  <summary><h3>C. Pembagian karena faktor urutan objek ($r!$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembagian $r!$ untuk menghilangkan urutan pada pemilihan $r$ objek berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tepat $r!$ urutan menghasilkan himpunan bagian berukuran $r$ yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap subhimpunan berukuran $r$ dapat diurutkan dalam tepat $r!$ cara berbeda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|B| = \frac{P(n,r)}{r!} = \frac{n(n-1)\cdots(n-r+1)}{r!}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung banyak susunan berurut berukuran $r$ dengan aturan kali, lalu bagi dengan $r!$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 3 pemain inti dari 7 pelamar (posisi bebas/setara): $\frac{7\times 6\times 5}{3\times 2\times 1} = 35$. Latihan: Memilih 2 soal dari 9 soal ujian untuk dikerjakan (kunci: $\frac{9\times 8}{2} = 36$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan sifat aljabar identitas $\binom{n}{r}$ menjadi bahasan Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan kali dengan kombinasi dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $r$ alih-alih $r!$ (mis. membagi 3 urutan dengan 3, bukan $3!=6$).</p>
  </details>

  <details>
  <summary><h3>D. Pembagian karena simetri refleksi (cermin)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pembagian faktor 2 ketika susunan yang dicerminkan dianggap identik (seperti gelang/kalung sederhana).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan simetri rotasi saja dari simetri rotasi sekaligus refleksi.</p>
  <h4>Poin bahasan</h4>
  <p>Balikan gelang mengubah urutan searah jarum jam menjadi berlawanan arah jarum jam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \ge 3$ manik berbeda pada gelang yang boleh dibalik: $\frac{(n-1)!}{2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah objek dapat diangkat dan dibalik di ruang tiga dimensi (gelang) atau tertempel di bidang/meja (duduk di meja makan). [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 manik berbeda warna dirangkai menjadi gelang yang dapat dibalik: $\frac{(5-1)!}{2} = \frac{24}{2} = 12$. Latihan: 4 kunci berbeda dipasang pada ring gantungan kunci yang dapat dibalik (kunci: $\frac{3!}{2} = 3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $n=1$ atau $n=2$, refleksi sama dengan identitas sehingga tidak dibagi 2 (kasus tepi!).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembedaan halus untuk Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $(n-1)!$ dengan 2 untuk kasus duduk di meja bundar (orang duduk tidak bisa dibalik seperti gelang!).</p>
  </details>

  <details>
  <summary><h3>E. Pembagian bertahap untuk beberapa simetri independen</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua atau lebih sumber hitung ganda independen ke dalam satu pembagian gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa dua faktor simetri tidak saling tumpang tindih sebelum mengalikan pembaginya.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor pembagian total $k_{\text{total}} = k_1 \cdot k_2$ bila transformasi simetri 1 dan 2 independen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hitung $|A|$, periksa urutan dalam grup ($k_1$) dan urutan antar-grup ($k_2$), pastikan $k_1 \times k_2$ adalah ukuran serat sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan kedua transformasi pada satu konfigurasi konkret dan pastikan menghasilkan tepat $k_1 k_2$ gambar berbeda. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 6 siswa ke 2 tim basket tak bernama masing-masing 3 orang. Mengurutkan 6 siswa: $6!=720$. Urutan dalam tiap tim ($3!\times 3! = 36$) dan pertukaran 2 tim ($2! = 2$). Total: $\frac{720}{36\times 2} = 10$. Latihan: Membagi 4 siswa menjadi 2 pasangan tak bernama (kunci: $\frac{4!}{2!\,2!\,2!} = 3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian penuh penyusunan tim dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dengan teknik penandaan berlebih di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hanya dengan urutan internal tim ($3!\times 3!$) dan melupakan pembagian $2!$ antar-tim berukuran sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Penandaan berlebih lalu pembagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan strategi *label-then-divide*: sengaja menambahkan label buatan untuk memudahkan pencacahan awal, lalu menghapus label tersebut secara eksak [S2].</p>

  <details>
  <summary><h3>A. Filosofi metode 'beri label sementara, lalu hapus'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa masalah rumit menjadi sangat mudah saat semua objek sementara dianggap berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan alur tiga langkah: label sementara $\to$ hitung $\to$ hapus label dengan pembagian.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi sementara `(S, ...)` menjadi `(B, ...)` agar aturan kali/faktorial dapat bekerja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika penambahan label memperbanyak tiap objek unik tepat $k$ kali, maka hasil akhir $= \frac{\text{hasil berlabel}}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri nomor subskrip sementara (`1, 2, ...`) pada objek identik, hitung semua susunan dengan aturan kali, lalu bagi dengan banyak cara memberi subskrip yang sama. [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah subhimpunan berukuran 2 dari 5 buku. Beri slot 'Buku 1' dan 'Buku 2' -> $5\times 4=20$. Hapus label slot dengan membagi $2!=2$ -> $10$. Latihan: Hitung jumlah diagonal segi-5 dengan memberi label titik awal-akhir lalu menghapus label (kunci: $\frac{5\times 2}{2} = 5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah bila faktor $k$ seragam di seluruh ruang hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Memperoperasionalkan teori Bab 7 menjadi resep kerja harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan langkah terakhir (menghapus label) sehingga jawaban akhir tetap merupakan angka berlabel yang terlalu besar.</p>
  </details>

  <details>
  <summary><h3>B. Penghapusan label pada objek identik dalam barisan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan penandaan sementara pada string atau barisan yang memuat elemen kembar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan faktor pembagi $\prod n_i!$ melalui argumen pelepasan subskrip.</p>
  <h4>Poin bahasan</h4>
  <p>Subskrip pada $n_i$ objek identik dapat dipermutasikan dalam $n_i!$ cara tanpa mengubah tampilan string.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kata sepanjang $n$ dengan frekuensi huruf $n_1,\dots,n_m$: $\frac{n!}{n_1!\cdots n_m!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kata dengan subskrip (`A1 A2 B1 B2 B3`), hitung berapa cara menukar subskrip sambil menjaga huruf tetap sama. [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kode biner 2 bit `1` dan 2 bit `0` (`1_1, 1_2, 0_1, 0_2`), ada $4!=24$ susunan berlabel. Melepas subskrip pada `1` ($2!$) dan `0` ($2!$) memberi $24/4=6$ string unik. Latihan: Tunjukkan faktor pelepas subskrip untuk susunan 3 bola merah dan 1 putih (kunci: $3!\times 1!=6$; total $24/6=4$).</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Subbab 6.B dengan pemahaman pembuktian yang lebih dalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan kali dengan argumen pelepasan label.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membagi dengan salah satu kelompok subskrip dan lupa menghapus subskrip kelompok lainnya.</p>
  </details>

  <details>
  <summary><h3>C. Penghapusan label pada grup berukuran sama</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan label sementara (`Grup A, Grup B`) saat membagi anggota ke kelompok setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor pelepas label grup $k!$ ketika terdapat tepat $k$ grup berukuran identik.</p>
  <h4>Poin bahasan</h4>
  <p>Jika ada $g_1$ grup berukuran $s_1$ dan $g_2$ grup berukuran $s_2$, faktor pelepas label grup adalah $g_1! \cdot g_2!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= \frac{n!}{(s_1!)^{g_1} (s_2!)^{g_2} \cdot g_1! g_2!}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya grup yang **ukurannya sama persis** yang dapat saling bertukar label tanpa terdeteksi. [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 5 siswa menjadi kelompok ukuran `(2, 2, 1)` tak bernama. Label sementara `G1(2), G2(2), G3(1)` -> $\frac{5!}{2!2!1!}=30$. Hanya `G1` dan `G2` berukuran sama ($2!=2$); `G3` unik ukuran 1. Hasil: $30/2 = 15$. Latihan: Bagi 6 siswa ke kelompok ukuran `(3, 2, 1)` tak bernama (kunci: semua ukuran berbeda, tidak dibagi antar-grup: $\frac{6!}{3!2!1!}=60$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan jebakan: membagi $3!$ untuk `(2,2,1)` adalah salah karena grup ukuran 1 tak bisa bertukar dengan grup ukuran 2!</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus inti untuk kajian kasus Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $m!$ (banyak grup total) walaupun ukuran tiap grupnya berbeda-beda.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung pasangan dalam turnamen dengan penandaan berlebih</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode *overcount-and-divide* pada pertandingan ganda, jabat tangan, dan jejaring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah koneksi antar-objek menggunakan sudut pandang 'derajat tiap simpul dibagi 2'.</p>
  <h4>Poin bahasan</h4>
  <p>Lema Jabat Tangan awal: jumlah total derajat = $2 \times$ jumlah sisi [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n$ orang masing-masing terhubung ke tepat $d$ orang lain, banyak koneksi $= \frac{n \cdot d}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total 'ujung garis' dari setiap titik ($n \times d$), lalu bagi 2 karena setiap garis memiliki tepat 2 ujung. [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 10 tim bermain dalam turnamen di mana setiap tim bertanding melawan tepat 4 tim lain. Total pertandingan $= \frac{10 \times 4}{2} = 20$. Latihan: Jika ada 8 kota dan setiap kota terhubung jalan langsung ke tepat 3 kota lain, hitung jumlah ruas jalan (kunci: $\frac{8\times 3}{2} = 12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal Lema Jabat Tangan untuk derajat tak seragam dibahas di cabang Teori Graf (Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Mengenalkan *double counting* terstruktur dalam satu rumus ringan.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi 2 sehingga setiap pertandingan antara Tim A dan Tim B terhitung dua kali.</p>
  </details>

  <details>
  <summary><h3>E. Kapan metode penandaan berlebih harus dihindari</h3></summary>
  <p><strong>Catatan:</strong> Mengenali soal yang memiliki simetri patah (*broken symmetry*) sehingga pemisahan kasus lebih aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghentikan pemakaian pembagian seragam ketika satu syarat khusus merusak kesimetrian.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh simetri patah: salah satu bola kembar ditandai khusus, atau satu wadah memiliki syarat unik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecah dahulu kasus yang merusak simetri sebelum memakai *label-then-divide* pada sisa elemen simetris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah setiap transformasi pelepasan label tetap mempertahankan seluruh syarat soal. [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada soal 'kata dari `AAAB` yang tidak diawali `B`', membagi $4!/3!$ tetap sah karena syarat larangan berlaku pada huruf `B` yang unik; tetapi pada 'susun 2 merah dan 2 putih agar 2 kotak beda isi', ukuran serat tidak seragam jika kotak tak berlabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 dan mengalir ke teknik penghindaran hitung ganda berbasis kasus di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kehati-hatian pemodelan kombinatorial.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap melakukan pembagian naif di atas hasil yang sudah disaring oleh syarat tak simetris.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Menghindari hitung ganda pada kasus</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kasus berisiko tinggi tempat hitung ganda kerap muncul diam-diam serta strategi pembasmiannya [S1] [S3].</p>

  <details>
  <summary><h3>A. Hitung ganda dari pemilihan berurutan pada syarat 'minimal'</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan klasik 'pilih anggota wajib dahulu, lalu pilih sisanya bebas'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan mengapa metode tersebut menghitung berlebih dan menggantinya dengan partisi 'tepat' atau komplemen.</p>
  <h4>Poin bahasan</h4>
  <p>Saksi hitung ganda: anggota berstatus wajib yang ikut terambil di tahap 'pilihan bebas'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komplemen: $|\text{minimal 1 } X| = |\text{semua}| - |\text{tanpa } X|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menggabungkan 'pilih 1 dari grup A' dengan 'pilih sisa dari gabungan A dan B' tanpa pemisahan kasus. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 3 dokter (`D1..D3`) dan 3 perawat (`P1..P3`), membentuk panitia 2 orang (peran sama) yang berisi minimal 1 dokter. Cara salah: $3\times 5 = 15$ (atau $15/2=7,5$, pecahan!). Benar: total $\frac{6\times 5}{2}=15$ dikurangi tanpa dokter $\frac{3\times 2}{2}=3$, hasil $12$. Latihan: Verifikasi dengan partisi tepat 1 dokter + tepat 2 dokter (kunci: $3\times 3 + 3 = 12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip serupa dalam skala besar ditangani lewat identitas Vandermonde di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4.E dengan bukti pecahan yang sangat meyakinkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hasil salah $15$ dengan $2$ lalu membulatkannya saat mendapat angka pecahan $7,5$.</p>
  </details>

  <details>
  <summary><h3>B. Hitung ganda akibat tumpang tindih dua peran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penugasan ketika satu kandidat dapat sekaligus masuk kategori syarat A dan kategori syarat B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah kandidat menjadi empat kelompok terpisah: hanya A, hanya B, keduanya, dan bukan keduanya.</p>
  <h4>Poin bahasan</h4>
  <p>Pola pemartisian kandidat serbaguna (*multi-skilled candidates*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kasus $= \text{kasus(kandidat hanya A)} + \text{kasus(kandidat serbaguna)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah himpunan syarat kandidat A dan kandidat B saling lepas. Jika beririsan, pisahkan elemen irisan sebagai kategori tersendiri. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ada 2 orang bisa Python saja, 2 bisa R saja, dan 1 bisa keduanya (`Z`). Memilih 1 analis Python dan 1 analis R (dua orang berbeda): kasus tanpa `Z` ($2\times 2=4$), `Z` pegang Python ($1\times 2=2$), `Z` pegang R ($2\times 1=2$). Total $4+2+2=8$. Latihan: Hitung dengan komplemen dari semua pasangan (kunci: $3\times 3 - 1$ pasangan `(Z,Z)` $=8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah pencocokan graf bipartit umum (*matching*) dikupas pada Buku 21–23.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan klasifikasi ke penugasan peran nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $(2+1)\times (2+1) = 9$ dan lupa membuang kasus saat `Z` dipilih menjadi dua orang sekaligus.</p>
  </details>

  <details>
  <summary><h3>C. Hitung ganda pada pemecahan urutan berulang</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi ketika dua pemotongan cabang urutan menghasilkan string atau angka identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong pengulangan dengan aturan 'potong pada batas kemunculan pertama'.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: menghitung kode yang mengandung 'AB' dengan menempelkan 'AB' di berbagai posisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kode 4 huruf dari `{A,B,C}` yang memuat `AB`: posisi 1–2 (`AB__`: 9), posisi 2–3 (`_AB_`: 9), posisi 3–4 (`__AB`: 9). Waspada `'ABAB'` terhitung dua kali di pos 1–2 dan 3–4!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah pola bisa muncul dua kali dalam satu string dengan panjang yang diizinkan. Jika ya, kurangkan irisannya. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 4 huruf dari `{A,B}` memuat `AB`. Pos 1–2 (`AB__`: 4), pos 2–3 (`_AB_`: 4), pos 3–4 (`__AB`: 4). Irisan pos 1–2 & 3–4 adalah `ABAB` (1). Total: $4+4+4-1 = 11$. Latihan: Hitung untuk `{A,B,C}` panjang 4 memuat `AB` (kunci: $9+9+9-1=26$).</p>
  <h4>Batas Cakupan</h4>
  <p>Automata berhingga untuk menghitung substring terlarang dikaji di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan sisi halus irisan pada string pendek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan posisi kemunculan substring secara polos tanpa menguji apakah substring itu bisa muncul ganda tanpa saling menimpa.</p>
  </details>

  <details>
  <summary><h3>D. Strategi pencegahan dengan pencacahan kanonik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan satu bentuk baku (*canonical representation*) bagi setiap objek agar tak ada representasi ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan baku (mis. terurut naik) untuk menyingkirkan duplikasi representasi.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk kanonik: mis. setiap segitiga ditulis dengan indeks titik $i \lt j \lt k$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu objek memiliki tepat 1 representasi kanonik; tidak diperlukan pembagian akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan ketaksamaan ketat ($x_1 \lt x_2 \lt \dots \lt x_r$) saat mendaftar himpunan. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mendaftar subhimpunan 3 elemen dari `{1,2,3,4}` hanya dengan urutan naik: `123, 124, 134, 234` (4 subhimpunan, langsung bebas duplikat). Latihan: Daftarkan pasangan tak terurut dari `{A,B,C,D}` dalam bentuk kanonik alfabet (kunci: `AB, AC, AD, BC, BD, CD`).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat cocok untuk verifikasi kasus kecil dan desain algoritma rekursif pembangkit kombinasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani penghindaran hitung ganda dengan pemrograman.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendaftar tanpa aturan urutan sehingga mudah menulis `AC` lalu belakangan menulis `CA`.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa pencegahan hitung ganda sebelum finalisasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum empat tanda bahaya hitung ganda yang wajib dicek pada setiap solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis solusi yang berpotensi berhitung ganda hanya dari strukturnya.</p>
  <h4>Poin bahasan</h4>
  <p>Empat bendera merah: (1) kata 'minimal' tanpa komplemen/partisi tepat, (2) label wadah buatan, (3) faktor pecahan saat dibagi simetri, (4) hasil melebihi semesta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu bendera merah muncul, hentikan dan bangun ulang partisi atau gunakan uji kasus kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan cek 4 bendera merah di akhir setiap halaman coretan soal. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menghitung jumlah tim beranggotakan 2 orang dari 5 pemain dan muncul rumus `5×4=20`, bendera merah (2) aktif karena tidak ada peran berbeda di dalam tim. Koreksi menjadi $20/2=10$. Latihan: Tentukan bendera merah pada rumus 'total sandi 3 bit dengan minimal satu 1 adalah $3 \times 2^2 = 12$' (kunci: bendera merah (1) dan (4), melebihi $2^3=8$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 sebelum beralih ke klasifikasi menurut sifat di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi audit cepat lintas seluruh Paruh Pertama Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa operasi perkalian/pembagian angka akhir tanpa memeriksa bendera merah logika model.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Klasifikasi menurut sifat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan teknik mengelompokkan objek berdasarkan sifat aritmetika, paritas, dan keanggotaan kategori agar klasifikasi tetap konsisten dan mudah dihitung [S1] [S3].</p>

  <details>
  <summary><h3>A. Klasifikasi berdasarkan paritas (genap dan ganjil)</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan bilangan atau jumlah kejadian menjadi kelas genap ($2k$) dan ganjil ($2k+1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan aturan aritmetika paritas untuk memecah masalah penjumlahan dan perkalian diskret.</p>
  <h4>Poin bahasan</h4>
  <p>Genap + genap = genap; ganjil + ganjil = genap; genap + ganjil = ganjil; hasil kali genap $\iff$ minimal satu faktor genap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan $(a,b)$ dari $G$ (genap) dan $O$ (ganjil): jumlah genap $= |G|^2 + |O|^2$; hasil kali genap $= (|G|+|O|)^2 - |O|^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah himpunan sumber menjadi himpunan genap $G$ dan ganjil $O$, lalu terapkan aturan jumlah dan kali pada ukuran $|G|, |O|$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari `{1,2,3,4,5}` ($|G|=2, |O|=3$), banyak pasangan berurut $(a,b)$ dengan $a+b$ genap: $2^2 + 3^2 = 4+9 = 13$. Latihan: Hitung pasangan berurut dari `{1,2,3,4,5}` dengan hasil kali $a\cdot b$ ganjil (kunci: $3^2 = 9$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aritmetika modular umum ($mod m$) menjadi materi Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan klasifikasi sifat pertama yang paling sering dijumpai di kombinatorika.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa pasangan $(2,2)$ dan $(1,1)$ juga menghasilkan jumlah genap jika pengulangan diizinkan.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi menurut sisa pembagian (kongruensi kecil)</h3></summary>
  <p><strong>Catatan:</strong> Memecah himpunan bilangan menurut residu modulo 3 atau modulo 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pasangan atau tripel kecil dengan syarat jumlah habis dibagi 3.</p>
  <h4>Poin bahasan</h4>
  <p>Kelas residu $R_0, R_1, R_2$ untuk pembagian 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah $a+b \equiv 0 \pmod 3$ terjadi tepat pada tiga kasus saling lepas: $(R_0,R_0)$, $(R_1,R_2)$, atau $(R_2,R_1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan elemen ke $R_0, R_1, R_2$. 2) Daftarkan pasangan kelas yang residunya berjumlah 0 atau 3. 3) Jumlahkan hasil kali ukurannya. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari `{1,2,3,4,5,6}` ($|R_0|=|R_1|=|R_2|=2$), banyak pasangan berurut $(a,b)$ dengan $a+b$ habis dibagi 3: $(2\times 2) + (2\times 2) + (2\times 2) = 12$. Latihan: Hitung untuk himpunan `{1,2,3,4,5}` (kunci: $R_0=\{3\}, R_1=\{1,4\}, R_2=\{2,5\}$; total $1^2 + 2\times 2 + 2\times 2 = 9$).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori grup siklik dan residu lanjut di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 10.A dari modulo 2 ke modulo 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pasangan $(R_1, R_2)$ sama dengan $(R_2, R_1)$ pada pencacahan pasangan *berurut*.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi menurut nilai batas (ambang minimum/maksimum)</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan objek berdasarkan ambang seperti 'di atas rata-rata' atau 'kurang dari batas'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi himpunan nilai di sekitar satu nilai ambang $T$ tanpa celah atau irisan.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kelas trikotomi: $<T$, $=T$, dan $>T$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak elemen $= |\{x < T\}| + |\{x = T\}| + |\{x > T\}|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan titik tepat sama dengan $T$ terlebih dahulu bila syarat soal memakai tanda ketat ($<$ atau $>$). [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada skor `{60, 65, 70, 70, 75, 80}` dengan ambang 70: $<70$ (2), $=70$ (2), $>70$ (2). Latihan: Jika syarat lulus adalah skor $\ge 70$ dan remedi $<70$, tentukan ukuran kedua kelas (kunci: lulus 4, remedi 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan distribusi normal kontinu berada di Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik rentang numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai tepat sama dengan ambang ke dalam kelas '$<T$' sekaligus kelas '$>T$' atau membuangnya sama sekali.</p>
  </details>

  <details>
  <summary><h3>D. Klasifikasi objek menurut kepemilikan sifat ganda</h3></summary>
  <p><strong>Catatan:</strong> Memetakan objek berdasarkan vektor sifat biner `(P, Q)` ke empat kelas kuadran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan setiap elemen secara tunggal menggunakan tanda `(ya/tidak, ya/tidak)`.</p>
  <h4>Poin bahasan</h4>
  <p>Empat kuadran: `(1,1), (1,0), (0,1), (0,0)`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap elemen di semesta $U$ tepat memiliki 1 vektor sifat dari 4 kemungkinan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tabel mini 4 baris sesuai vektor biner dan distribusikan seluruh objek ke dalamnya. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan 1–10 diklasifikasi oleh sifat `(genap, >5)`: `(1,1)={6,8,10}` (3), `(1,0)={2,4}` (2), `(0,1)={7,9}` (2), `(0,0)={1,3,5}` (3); total 10. Latihan: Klasifikasikan 1–12 berdasarkan `(kelipatan 3, ganjil)` (kunci: `(1,1)=2`, `(1,0)=2`, `(0,1)=4`, `(0,0)=4`).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi jembatan langsung ke tabel klasifikasi dua arah di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan logika proposisional dengan penghitungan diskret.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuat kelas `(0,0)` (tidak memenuhi kedua sifat) sehingga jumlah seluruh kelas kurang dari semesta.</p>
  </details>

  <details>
  <summary><h3>E. Klasifikasi bilangan prima, komposit, dan unit 1</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan umum yang memasukkan angka `1` ke kelompok prima maupun komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi bilangan asli positif menjadi tepat tiga kategori eksklusif.</p>
  <h4>Poin bahasan</h4>
  <p>Partisi $\mathbb{N}^+ = \{1\} \sqcup \text{Prima} \sqcup \text{Komposit}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam $\{1,\dots,20\}$: unit `{1}` (1), prima `{2,3,5,7,11,13,17,19}` (8), komposit (11); total $1+8+11=20$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pisahkan angka `1` sebagai kelas tersendiri ketika soal menyebut 'prima' dan 'bukan prima' vs 'komposit'. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1 hingga 15, bilangan bukan prima adalah `{1}` ditambah komposit (8) = 9, karena prima ada 6 (`2,3,5,7,11,13`). Latihan: Hitung bilangan *komposit* antara 1 dan 15 inklusif (kunci: 8, jangan hitung `1`).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji primalitas lanjut dan kriptografi menjadi bahasan Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan ketelitian definisi matematika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bilangan `1` sebagai bilangan komposit (atau bahkan prima) saat membagi semesta.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini meresmikan tabel klasifikasi dua dimensi sebagai alat audit visual untuk memastikan tiap objek jatuh ke tepat satu sel dan subtotal marginal saling cocok [S3] [S4].</p>

  <details>
  <summary><h3>A. Merancang baris dan kolom yang saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Memilih dua sumbu klasifikasi yang masing-masing membentuk partisi bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun kerangka tabel klasifikasi kosong dari deskripsi sifat dua dimensi.</p>
  <h4>Poin bahasan</h4>
  <p>Sumbu baris = partisi menurut sifat $X$; sumbu kolom = partisi menurut sifat $Y$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total sel isi = $r \times c$; setiap objek dalam semesta masuk ke tepat satu sel $(i,j)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi secara terpisah bahwa judul baris saling lepas dan lengkap, lalu ulangi untuk judul kolom. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengklasifikasikan 52 kartu bridge dengan baris = 4 jenis (`Hati, Wajik, Keriting, Sekop`) dan kolom = 3 kelompok nilai (`As`, `Angka 2–10`, `Wajah J/Q/K`). Total sel $=4\times 3=12$, jumlah kartu $=4\times(1+9+3)=52$. Latihan: Rancang tabel klasifikasi untuk bilangan 1–20 berdasarkan paritas dan 'lebih dari 10 vs $\le 10$' (kunci: 4 sel masing-masing berisi 5 bilangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji independensi statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat klasifikasi Bab 10 dengan bentuk matriks.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan dua sifat beririsan pada satu sumbu (mis. kolom 'genap' dan 'kelipatan 3') sehingga jumlah baris tidak sama dengan total sebenarnya.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung sel terisi dari total baris dan kolom</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan persamaan jumlah baris/kolom untuk mengisi sel yang tidak disebutkan langsung di soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi seluruh isi tabel $2\times 2$ maupun $2\times 3$ dari informasi parsial.</p>
  <h4>Poin bahasan</h4>
  <p>Sistem persamaan linier sederhana dari marginal baris dan kolom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_i = \sum_j n_{i,j}$, $C_j = \sum_i n_{i,j}$, $\sum_i R_i = \sum_j C_j = N$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi terlebih dahulu baris atau kolom yang hanya memiliki tepat satu sel kosong menggunakan pengurangan langsung. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel siswa ikut lomba: total laki-laki 20, perempuan 25 (N=45). Ikut Matematika total 22, Fisika 23. Bila laki-laki ikut Fisika ada 12, maka laki-laki Matematika $=8$, perempuan Matematika $=14$, perempuan Fisika $=11$. Latihan: Cek apakah marginal perempuan benar ($14+11=25$ -> kunci: cocok).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel frekuensi berkelompok untuk data kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 6.D Buku 01 dengan variasi $2\times 3$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi satu arah marginal sisa setelah seluruh sel kosong terisi.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan tabel untuk melacak objek bertanda vs serupa</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pencatatan cacah per sel (*counts*) dari pencatatan daftar identitas (*labels*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan isi sel cukup berupa bilangan bulat dan kapan harus berupa daftar label.</p>
  <h4>Poin bahasan</h4>
  <p>Sel berisi label unik (objek bertanda) vs sel berisi bilangan cacah (objek serupa).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel klasifikasi distribusi bola identik ke dua wadah, setiap sel hanya berisi pasangan angka $(x_1, x_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan nama label bila soal menanyakan *objek spesifik mana*; gunakan cacah angka bila soal hanya menanyakan *berapa banyak*. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel warna $\times$ ukuran kaos berisi cacah stok (`Merah-M: 4`), sedangkan tabel penempatan pembicara $\times$ sesi berisi nama (`Pagi-R1: Dr. Adi`). Latihan: Tentukan jenis isi sel yang cocok untuk tabel 3 kotak $\times$ 2 bola merah identik (kunci: cacah).</p>
  <h4>Batas Cakupan</h4>
  <p>Memperjelas representasi Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan transisi ke penghitungan soal cerita.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendaftar label terpisah untuk objek serupa sehingga memunculkan baris-baris duplikat.</p>
  </details>

  <details>
  <summary><h3>D. Tabel silang untuk mendeteksi kelas kosong (mustahil)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sel yang secara logis bernilai 0 akibat kontradiksi antara sifat baris dan sifat kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai sel mustahil lebih awal agar perhitungan tidak memasukkannya ke perkalian polos.</p>
  <h4>Poin bahasan</h4>
  <p>Sel struktural nol (*structural zero*): sel $(i,j)$ yang tidak mungkin ditempati karena syarat baris $i$ bertentangan dengan kolom $j$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total sel layak $= (r \cdot c) - |\text{sel nol struktural}|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap sel perpotongan untuk kontradiksi logika sebelum menggunakan aturan kali. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bilangan 1–20, tabel silang `[prima / komposit]` $\times$ `[genap / ganjil]`: sel `(prima, genap)` hanya berisi `{2}` (bukan 0), sedangkan untuk bilangan $>10$, sel `(prima, genap)` adalah nol struktural! Latihan: Tentukan sel nol struktural pada `[habis dibagi 4 / ganjil]` (kunci: sel `(habis dibagi 4, ganjil)` = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep *structural zero* juga berguna dalam analisis pemodelan graf.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan menganggap semua kombinasi sifat selalu tak kosong.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sel nol struktural ketika memakai rumus kali rata-rata.</p>
  </details>

  <details>
  <summary><h3>E. Validasi akhir tabel dengan pemeriksaan ganda diagonal</h3></summary>
  <p><strong>Catatan:</strong> Menjumlah ulang seluruh sel isi dengan urutan terbalik (bawah ke atas, kanan ke kiri) dan menguji konsistensi grand total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap kesalahan hitung aritmetika dalam tabel klasifikasi besar.</p>
  <h4>Poin bahasan</h4>
  <p>Konservasi jumlah marginal: $\sum R_i = \sum C_j = N$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lakukan cek silang 3 titik: total kolom, total baris, dan total seluruh sel langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai satu lingkaran kecil di sudut kanan bawah hanya jika kedua penjumlahan menghasilkan angka identik. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika baris memberi `12+15+13 = 40` dan kolom memberi `18+23 = 41`, pasti ada salah jumlah atau salah tempat di salah satu sel. Latihan: Perbaiki tabel 2x2 dengan sel `[[5,7],[8,6]]`, marginal baris `[12,15]`, kolom `[13,13]` (kunci: baris 2 harus `8+6=14`, grand total 26).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 dan membuka rangkuman kesalahan klasifikasi di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin kendali mutu matematis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi grand total langsung dari soal tanpa mengecek apakah jumlah sel isi benar-benar sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas jebakan umum ketika mengklasifikasikan objek, mulai dari tertukar objek identik/berbeda hingga kesalahan membagi kelompok yang tidak simetris [S1] [S2].</p>

  <details>
  <summary><h3>A. Menganggap objek berbeda sebagai identik (atau sebaliknya)</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis galat pemodelan paling fatal di Buku 02 akibat salah menilai status identitas objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu segera mendeteksi apakah kesalahan berasal dari memperlakukan objek identik sebagai berbeda atau kebalikannya.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak rasio kesalahan: bisa meleset sebesar $n!$ atau berganti dari $k^n$ ke $\binom{n+k-1}{n}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan jawaban siswa terhadap daftar lengkap ukuran $n=2$ atau $n=3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan satu baris kalimat 'Objek bersifat [bertanda/serupa], wadah bersifat [berlabel/tak berlabel]' di awal pengerjaan. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ada 3 koin identik dimasukkan ke 2 kotak berbeda'. Jawaban $2^3=8$ salah karena memperlakukan koin seolah bernomor 1,2,3 (benar: 4). Sebaliknya, '3 siswa berbeda masuk 2 kamar berbeda' yang dijawab 4 salah (benar: $2^3=8$). Latihan: Sebutkan status objek/wadah pada 'membagi 4 kartu unik ke 2 tangan' (kunci: bertanda/berlabel).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguatkan Bab 1 dan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi audit pertama pada daftar kesalahan Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak menuliskan status objek/wadah di awal sehingga di tengah perhitungan konsistensinya bergeser.</p>
  </details>

  <details>
  <summary><h3>B. Membagi faktor urutan pada slot yang perannya berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki refleks keliru yang selalu membagi $r!$ setiap kali melihat angka $r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pemilihan anggota panitia homogen dari pengisian jabatan bertingkat.</p>
  <h4>Poin bahasan</h4>
  <p>Peran unik $\implies$ tidak dibagi $r!$; peran setara $\implies$ dibagi $r!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji tukar jabatan: bila menukar 'Ketua' dan 'Sekretaris' mengubah susunan, **jangan** dibagi 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar dua kotak slot dengan label di bawahnya. Jika labelnya berbeda, pertahankan hasil kali; jika labelnya kosong/sama, bagi $r!$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 8 orang dipilih 1 koordinator dan 1 wakil koordinator: $8\times 7=56$. Kesalahan umum: membaginya dengan $2!=2$ menjadi $28$. Latihan: Tentukan apakah memilih 2 juara (Juara 1 dan Juara 2) dari 10 peserta dibagi $2!$ (kunci: tidak, hasil $90$).</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Subbab 5.A.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah refleks menghafal tanpa konteks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua soal yang mengandung frasa 'memilih 2 orang dari $n$' pasti harus dibagi $2!$.</p>
  </details>

  <details>
  <summary><h3>C. Lupa membagi faktor pertukaran grup berukuran sama</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi *overcount* $k!$ ketika $k$ kelompok setara secara diam-diam dilabeli sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan apakah dua grup memiliki ukuran dan peran identik sehingga labelnya wajib dihapus.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor pembagian antar-grup hanya berlaku pada grup yang berukuran sama *dan* tanpa nama peran berbeda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 6 orang dibagi ke 3 pasang tanpa nama: $\frac{6!}{(2!)^3 \cdot 3!} = 15$, bukan $\frac{6!}{(2!)^3} = 90$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tukarkan isi dua grup secara menyeluruh pada contoh konkret; bila hasilnya sama persis, artinya Anda lupa membagi $k!$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 4 kartu unik ke 2 tumpukan tak bernama masing-masing 2 kartu: `{AS,2}` & `{3,4}` sama dengan `{3,4}` & `{AS,2}` -> hanya $6/2=3$ cara, bukan 6. Latihan: Tentukan apakah membagi 5 orang ke kelompok ukuran `(3,2)` tak bernama perlu dibagi $2!$ (kunci: tidak, ukuran berbeda!).</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan Subbab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan besar pada Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi semua pembagian grup tanpa memeriksa apakah ukuran grupnya benar-benar sama.</p>
  </details>

  <details>
  <summary><h3>D. Salah menggabungkan dua objek yang sebenarnya tidak sepenuhnya identik</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa kesamaan pada satu atribut (mis. sama-sama warna merah) belum tentu membuat dua objek identik bila atribut lain (mis. ukuran/nomor) berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa seluruh atribut pembeda sebelum menyatakan dua objek serupa.</p>
  <h4>Poin bahasan</h4>
  <p>Dua objek disebut identik hanya jika *semua* atribut yang diperhatikan soal bernilai sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar atribut relevan dari teks soal (warna, ukuran, nomor, bahan) dan bandingkan pasangan demi pasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan berasumsi '2 bola merah' selalu serupa bila satu bertulis angka `1` dan lainnya bertulis `2`. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 bola merah bernomor `M1, M2` dan 1 bola biru `B1`: susunan linearnya $3! = 6$, bukan $3!/2! = 3$. Latihan: Tentukan banyak susunan unik dari 2 koin Rp500 dan 1 koin Rp1000 jika nomor seri tahun cetak *diabaikan* (kunci: $3!/2! = 3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Subbab 1.B.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketelitian membaca spesifikasi soal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kata 'berbeda ukuran' atau 'bernomor' yang terselip di kalimat soal.</p>
  </details>

  <details>
  <summary><h3>E. Mengabaikan klasifikasi yang tidak lengkap pada pembuktian kasus</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki galat kekurangan hitung akibat melupakan satu kelas kecil yang tampak tidak penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kelengkapan kelas menggunakan pemeriksaan jumlah semesta $|S|$.</p>
  <h4>Poin bahasan</h4>
  <p>Kelas yang paling sering terlupakan: kasus nol, kasus semua elemen sama, dan kasus campuran tak ekstrem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan $\sum |K_i|$ dengan ukuran semesta teoretis sebelum menyimpulkan jawaban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis secara khusus pertanyaan: 'bagaimana jika salah satu kotak bernilai 0?' dan 'bagaimana jika semua elemen bertipe sama?' [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika membagi 3 bola identik ke 2 kotak berbeda, seseorang mendaftar `(2,1)` dan `(1,2)` lalu menjawab 2, padahal kasus `(3,0)` dan `(0,3)` terlupakan (benar: 4). Latihan: Sebutkan kasus terlewat pada daftar distribusi 2 bola identik ke 3 kotak berbeda `{(1,1,0), (1,0,1), (0,1,1)}` (kunci: `(2,0,0), (0,2,0), (0,0,2)`).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 sebelum rangkaian latihan intensif Bab 13–14.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke Subbab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengingat kasus pembagian merata dan melupakan kasus ekstrem kosong.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan bertingkat untuk memantapkan pembedaan objek bertanda/serupa, klasifikasi saling lepas, dan tabel dua arah.</p>

  <details>
  <summary><h3>A. Latihan mengklasifikasikan status objek dan wadah</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi cepat keempat kuadran `(B/S, B/S)` dari kalimat soal nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melabeli status objek dan wadah dengan benar sebelum melakukan perhitungan apa pun.</p>
  <h4>Poin bahasan</h4>
  <p>Uji identitas objek dan uji label wadah secara berpasangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tulis pasangan `(Objek, Wadah)` untuk tiap soal sebelum memilih rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu pertukaran objek dan satu pertukaran wadah pada setiap skenario. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: 'Membagikan 5 lembar kupon bernomor seri berbeda ke 3 kotak undian bernama A, B, C' $\to$ `(B, B)`. Latihan mandiri: Klasifikasikan (a) 'memasukkan 4 kelereng identik ke 2 kaleng berbeda', (b) 'membagi 6 peserta berbeda ke 3 regu tanpa nama' (kunci: (a) `(S,B)`, (b) `(B,S)`).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menghitung rumus umum partisi bilangan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 1 secara langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Tergesa-gesa menghitung angka tanpa menuliskan status `(Objek, Wadah)` terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Latihan klasifikasi sifat aritmetika dan paritas</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemartisian himpunan bilangan menurut paritas, residu, dan batas nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak pasangan/tupel dengan syarat aritmetika memakai kelas klasifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pemecahan ke kelas genap/ganjil atau residu mod 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlahkan hasil kali pasangan kelas yang memenuhi syarat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ukuran setiap kelas berjumlah sama dengan ukuran himpunan asal. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: Dari `{2,4,5,7,8}` (3 genap, 2 ganjil), pasangan *berbeda* $(a,b)$ dengan $a+b$ ganjil: $(3\times 2) + (2\times 3) = 12$. Latihan mandiri: Hitung pasangan berurut (boleh sama) dari `{1,2,3,4}` dengan $a\cdot b$ genap (kunci: $16 - 2^2 = 12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguatkan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih pemecahan masalah terstruktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa apakah pasangan `(a,a)` diperbolehkan dalam soal.</p>
  </details>

  <details>
  <summary><h3>C. Latihan tabel klasifikasi 2×2 dan 2×3</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengisian tabel kontingensi dari data soal sebagian serta uji marginal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi sel kosong dan memverifikasi kedua arah marginal.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan baris dan kolom.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tandai sel yang diketahui, kurangkan marginal untuk sel kosong, cek total akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji silang minimal 2 baris dan 2 kolom. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: Dari 32 siswa, 18 suka kopi susu, 14 suka teh; 10 siswa kelas pagi suka kopi susu dan 6 siswa kelas malam suka teh. Maka kelas malam kopi susu $=8$, kelas pagi teh $=8$. Latihan mandiri: Verifikasi total kelas pagi dan kelas malam (kunci: pagi 18, malam 14; total 32).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan data tabel dengan klasifikasi diskret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi sel diagonal dengan angka total baris sehingga marginal membengkak.</p>
  </details>

  <details>
  <summary><h3>D. Latihan mendeteksi tumpang tindih dan merancang kelas eksklusif</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengubahan dua sifat umum menjadi tiga kelas saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan elemen di tiap blok eksklusif serta mengecek total gabungannya.</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi $A\setminus B$, $B\setminus A$, dan $A\cap B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cari $A\cap B$ lebih dahulu sebelum mengisi kedua blok eksklusif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis minimal satu elemen contoh di setiap blok untuk membuktikan tidak ada elemen ganda. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: Pada kata dari `{A,B,C,D}` panjang 2, klasifikasi 'memuat A' (7) dan 'memuat B' (7). Irisan (`AB, BA`: 2). Blok eksklusif: hanya-A (5), hanya-B (5), keduanya (2); total 12. Latihan mandiri: Lakukan pada `{1,2,3}` panjang 2 untuk sifat 'memuat 1' dan 'memuat 2' (kunci: hanya-1: 3, hanya-2: 3, keduanya: 2; total 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi irisan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan nilai blok irisan dua kali saat menjumlah blok eksklusif.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi mandiri klasifikasi Bab 13</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rubrik pengecekan akhir untuk seluruh latihan klasifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit solusi sendiri terhadap 3 pilar: tidak beririsan, lengkap, dan sesuai status objek.</p>
  <h4>Poin bahasan</h4>
  <p>Rubrik tiga cek: (1) status B/S jelas, (2) jumlah kelas = semesta, (3) tak ada saksi duplikat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tulis status Lulus/Ulang di samping tiap latihan berdasarkan 3 cek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika hasil tidak lolos satu cek, ulangi dari langkah pendefinisian kelas. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: Tinjau ulang jawaban '3 cara membagi 3 bola identik ke 2 kotak identik' -> `(3,0), (2,1)` hanya 2 cara! Cek kelengkapan mendeteksi salah klaim. Latihan mandiri: Buat 1 soal klasifikasi 2 sifat untuk 20 angka dan selesaikan lengkap dengan tabel (kunci: jumlah 4 sel = 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 sebelum latihan slot kosong di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kualitas pengerjaan mandiri.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mencocokkan angka akhir tanpa menguji ketiga pilar rubrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan slot kosong</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan latihan pada pemodelan slot berlabel, slot terkunci, slot bersyarat, dan slot opsional beserta pembagian simetri bila perlu.</p>

  <details>
  <summary><h3>A. Latihan pengisian slot berlabel tanpa pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengisian kotak slot dengan urutan prioritas syarat paling ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar deretan slot, mengurutkan prioritas pengisian, dan menghitung hasil kali tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Label kotak slot + jumlah kandidat di atas tiap kotak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutkan pengisian dari slot dengan $|D_i|$ terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis daftar elemen yang sudah terpakai untuk menghindari pengurangan ganda. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: Kode 3 huruf berbeda dari `{P,Q,R,S,T}` dengan slot kedua wajib `P` atau `Q`. Isi slot 2 (2), slot 1 (4), slot 3 (3): $2\times 4\times 3 = 24$. Latihan mandiri: Kode 4 huruf berbeda dari `{A,B,C,D,E}` dengan huruf terakhir vokal (`A,E`) (kunci: $2\times 4\times 3\times 2 = 48$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji Bab 2 dan Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih alur visual kotak slot.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi slot pertama terlebih dahulu sebelum menangani slot bersyarat di posisi tengah atau akhir.</p>
  </details>

  <details>
  <summary><h3>B. Latihan slot terkunci dan penghapusan derajat bebas</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyederhanaan masalah ketika beberapa objek langsung ditetapkan posisinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi jumlah objek sekaligus slot aktif secara benar.</p>
  <h4>Poin bahasan</h4>
  <p>Slot terkunci berfaktor 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selesaikan hanya sisa $k-m$ slot dari $n-m$ objek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandakan silang pada elemen terkunci sebelum menghitung slot lainnya. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: Menyusun 6 buku berbeda di rak dengan buku Kimia di ujung kiri dan buku Biologi di ujung kanan: `1 | 4 | 3 | 2 | 1 | 1` = $24$. Latihan mandiri: Susun 5 warna berbeda berderet dengan Merah selalu di tengah (kunci: $4\times 3\times 1\times 2\times 1 = 24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji Subbab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar posisi tetap Buku 03.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menghitung objek yang sudah dikunci sebagai kandidat di slot kosong lain.</p>
  </details>

  <details>
  <summary><h3>C. Latihan slot opsional dan penanda kosong</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyertaan opsi kosong `∅` untuk slot yang boleh tidak diisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan secara akurat kapan faktor pilihan bertambah 1 akibat opsi kosong.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor $(t + 1)$ per slot opsional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek apakah setiap slot dapat kosong secara independen; jika tidak boleh semua kosong, kurangkan 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis secara eksplisit `∅` di daftar opsi slot untuk memastikan tidak terlupa. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: 3 panel iklan masing-masing bisa menampilkan 1 dari 4 poster berbeda (boleh sama antar panel) atau dibiarkan kosong. Total: $5^3 = 125$. Jika minimal 1 panel wajib terisi: $125 - 1 = 124$. Latihan mandiri: 5 sakelar kecil masing-masing punya posisi mati, rendah, atau tinggi; hitung total konfigurasi dengan minimal 1 sakelar aktif (kunci: $3^5 - 1 = 242$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji Subbab 2.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan model keadaan sistem nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan kasus seluruh slot kosong saat syarat menyatakan 'minimal satu terisi'.</p>
  </details>

  <details>
  <summary><h3>D. Latihan dualitas slot vs objek</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan basis dan pangkat pada penempatan objek ke kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pemetaan yang tepat (`objek → kotak` atau `kotak → objek`) dan mengujinya pada $k=1$.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil $= (\text{banyak pilihan bebas per keputusan})^{\text{banyak keputusan}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan uji $1$ objek masuk $n$ kotak $\to n$ cara untuk mengunci posisi basis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan kalimat: 'Setiap [objek] memilih 1 dari [n kotak]'. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: 4 file berbeda diunggah ke salah satu dari 3 folder penyimpanan: tiap file punya 3 pilihan -> $3^4 = 81$. Latihan mandiri: 2 hadiah berbeda dibagikan kepada 6 peserta (boleh orang sama menerima keduanya) (kunci: $6^2 = 36$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji Subbab 2.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan kebingungan basis-pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $4^3 = 64$ pada soal 4 file ke 3 folder.</p>
  </details>

  <details>
  <summary><h3>E. Latihan deteksi label slot buatan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengenalan kapan pembagian $k!$ wajib ditambahkan karena slot yang digambar tidak bermakna di dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan slot permanen dari slot sementara.</p>
  <h4>Poin bahasan</h4>
  <p>Uji tukar isi antar-slot pada contoh konkret.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika isi slot ditukar dan makna soal tetap sama, bagi hasil sementara dengan banyak permutasi slot buatan ($k!$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua skenario isian slot berbeda untuk satu hasil akhir dan hitung total perubahannya. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu: Menggambar 3 slot `[S1 | S2 | S3]` untuk memilih 3 soal yang *harus dikerjakan* dari 6 soal: karena urutan mengerjakan tidak mengubah soal mana yang dipilih, bagi $3!=6$: $\frac{6\times 5\times 4}{6}=20$. Latihan mandiri: Bandingkan dengan memilih 3 soal untuk urutan `Nomor 1, 2, 3` (kunci: tidak dibagi $3!$, hasil $120$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji Subbab 2.F dan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita pembagian kelompok di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi semua hasil slot dengan $r!$ atau tidak pernah membaginya sama sekali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita pembagian kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi penerapan terpadu teknik pembagian kelompok berlabel dan tak berlabel dengan ukuran sama maupun berbeda [S1] [S2].</p>

  <details>
  <summary><h3>A. Pembagian ke kelompok berlabel berukuran berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi orang ke proyek atau divisi berbeda dengan kuota masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai $\frac{n!}{n_1! n_2! \cdots n_k!}$ secara akurat untuk wadah berlabel.</p>
  <h4>Poin bahasan</h4>
  <p>Kuota $(n_1, n_2, \dots, n_k)$ pada grup bernama unik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena tiap grup bernama unik, tidak ada pembagian antar-grup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kuota tiap grup bernama terlebih dahulu, verifikasi $\sum n_i = n$, lalu bagi $n!$ oleh $\prod n_i!$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 relawan dibagi ke Meja Registrasi (3 orang), Konsumsi (2 orang), dan Dokumentasi (1 orang): $\frac{6!}{3!\,2!\,1!} = 60$. Latihan: 7 barang berbeda masuk ke Kotak A (4), Kotak B (2), Kotak C (1) (kunci: $\frac{7!}{4!\,2!\,1!} = 105$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguatkan Subbab 5.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sebelum masuk grup tak berlabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hasil $60$ dengan $3!$ padahal nama ketiga meja jelas berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Pembagian ke kelompok tak berlabel berukuran sama</h3></summary>
  <p><strong>Catatan:</strong> Menghitung partisi anggota menjadi $k$ tim setara berukuran sama persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyertakan faktor pelepas label grup $k!$ dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Total $= \frac{n!}{(s!)^k \cdot k!}$ untuk $n = k \cdot s$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1) Bagi sementara ke $k$ grup berlabel. 2) Bagi dengan $k!$ karena seluruh $k$ grup dapat saling bertukar label.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dengan $n=4, k=2, s=2$: rumus memberi $\frac{24}{4\times 2}=3$, cocok dengan daftar pasangan `{AB|CD, AC|BD, AD|BC}`. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 8 pemain catur dipasangkan menjadi 4 pasang tanding serentak (tanpa nomor meja): $\frac{8!}{(2!)^4 \cdot 4!} = \frac{40.320}{16 \times 24} = 105$. Latihan: 6 kartu unik dibagi menjadi 3 tumpukan tak bernama masing-masing 2 kartu (kunci: $\frac{6!}{(2!)^3 \cdot 3!} = 15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menguji Subbab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat relevan untuk soal turnamen dan diskusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membagi dengan $(s!)^k$ dan lupa membagi dengan $k!$.</p>
  </details>

  <details>
  <summary><h3>C. Pembagian ke kelompok campuran (sebagian sama, sebagian beda)</h3></summary>
  <p><strong>Catatan:</strong> Menangani pola ukuran seperti `(3, 2, 2)` atau `(4, 2, 2, 1)` tak berlabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor pelepas label grup hanya untuk ukuran yang berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk pola ukuran dengan multiplisitas $g_1, g_2, \dots$: bagi oleh $\prod g_j!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompokkan ukuran grup yang kembar terlebih dahulu sebelum menulis penyebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah memasukkan grup berukuran unik ke dalam faktor pertukaran grup kembar. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 7 siswa ke tiga regu tak bernama berukuran `(3, 2, 2)`: $\frac{7!}{3!\,2!\,2!\cdot 2!} = \frac{5.040}{24 \times 2} = 105$. Latihan: Bagi 8 siswa ke grup ukuran `(4, 2, 2)` tak bernama (kunci: $\frac{8!}{4!\,2!\,2!\cdot 2!} = 210$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan peringatan Subbab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan membagi $3!$ saat hanya 2 grup yang sama ukuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $3!$ pada pola `(3,2,2)` sehingga hasil menjadi pecahan atau terlalu kecil.</p>
  </details>

  <details>
  <summary><h3>D. Pembagian kelompok dengan satu atau dua pasangan wajib terpisah/bersama</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan metode pembagian grup dengan syarat khusus pada dua anggota tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan anggota bersyarat lebih dulu sebelum membagi sisa anggota.</p>
  <h4>Poin bahasan</h4>
  <p>Teknik 'tempatkan si pembuat syarat dulu' untuk menjaga kesederhanaan sisa perhitungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecah atau kunci posisi anggota A dan B di awal (masuk grup sama atau beda), lalu bagi sisa $n-2$ orang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis secara jelas sisa kuota setiap grup sesudah A dan B ditempatkan. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 6 orang (termasuk A dan B), bagi ke 2 tim tak bernama masing-masing 3 orang agar A dan B **tidak satu tim**. Taruh A di satu tim dan B di tim lain (1 cara karena tim tak bernama!). Kini kedua tim jadi terbedakan ('timnya A' dan 'timnya B'). Pilih 2 dari 4 sisa untuk timnya A: $\frac{4\times 3}{2}=6$. Latihan: Hitung jika A dan B **wajib satu tim** (kunci: pilih 1 dari 4 sisa untuk menemani AB -> $4$ cara; cek total $6+4=10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan betapa indahnya cek total $6+4 = \frac{6!}{3!3!2!}=10$!</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan pemecahan simetri dengan penempatan bersyarat.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap membagi 2 pada sisa setelah 'timnya A' dan 'timnya B' sudah dibedakan oleh keberadaan A dan B!</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tabel rumus pembagian kelompok</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga skenario pembagian kelompok dalam satu tabel rujukan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus pembagian kelompok secara instan sesuai label dan ukuran.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga baris utama: berlabel, tak berlabel sama ukuran, tak berlabel campuran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan: Berlabel $\frac{n!}{\prod n_i!}$; Tak berlabel $k$ sama $\frac{n!}{(s!)^k k!}$; Campuran $\frac{n!}{\prod n_i! \prod g_j!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan apakah hasil dari rumus campuran selalu lebih kecil dari berlabel dan selalu berupa bilangan bulat. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 4 orang dibagi `(2,2)`: berlabel = 6, tak berlabel = 3. Latihan: Untuk 6 orang dibagi `(2,2,2)`, hitung selisih antara versi berlabel dan tak berlabel (kunci: berlabel $90$, tak berlabel $15$, selisih $75$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum pemeriksaan kewajaran hasil di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji bilangan bulat setelah membagi faktorial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Memeriksa kewajaran hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan kebiasaan profesional mengaudit angka akhir kombinatorika lewat batas bawah/atas, paritas, uji kasus kecil, dan uji sifat bilangan bulat [S2] [S4].</p>

  <details>
  <summary><h3>A. Uji bilangan bulat pada hasil aturan pembagian</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap penerapan *Division Rule* selalu menghasilkan bilangan bulat positif eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu segera membatalkan model pembagian ketika menemukan sisa pecahan.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat mutlak: $|B| = |A|/k \in \mathbb{Z}^+$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $k \nmid |A|$, maka pemetaan dipastikan **bukan** $k$-ke-1 seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah membulatkan hasil pembagian kombinatorika. Bila pecahan, periksa ulang apakah serat tidak seragam. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 5 bola identik ke 2 kotak identik. Seseorang mencoba rumus kotak berbeda ($6$) dibagi $2! = 3$ (kebetulan bulat!), namun untuk 4 bola identik: $5/2 = 2,5$ (pecahan -> bukti nyata bahwa metode gagal!). Latihan: Gunakan uji ini untuk menguji klaim membagi 5 bola ke 3 kotak identik dengan rumus $\frac{21}{6}$ (kunci: $3,5$, gagal).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi detektor kesalahan paling tajam di Bab 7–8.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan angka pecahan seperti `2,5` ke `2` atau `3` untuk memaksa hasil terlihat masuk akal.</p>
  </details>

  <details>
  <summary><h3>B. Uji orde besaran dan batas monoton</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jawaban bersyarat terhadap jawaban tanpa syarat serta batas trivial lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi jawaban yang terlalu besar atau terlalu kecil lewat ketidaksamaan monoton.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $A \subseteq U$, wajib $0 \le |A| \le |U|$; menambah syarat hanya dapat mengecilkan atau mempertahankan jumlah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tulis secara berdampingan `|tanpa syarat| = ...` dan `|dengan syarat| = ...` untuk dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap penambahan larangan baru tidak membuat angka melonjak naik. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak kode 4 digit tanpa pengulangan ($5.040$) harus lebih kecil dari boleh ulang ($10.000$), dan versi genap tanpa pengulangan ($2.296$) harus lebih kecil dari $5.040$ serta mendekati setengahnya. Latihan: Jika suatu jawaban untuk string biner panjang 5 dengan syarat 'tanpa 00' menghasilkan `34`, mengapa pasti salah? (kunci: $34 > 2^5=32$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mendeteksi kesalahan rumus yang menghasilkan ledakan angka.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas himpunan Buku 01 dengan audit Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya terpaku pada langkah hitung tanpa menaksir perbandingan terhadap ukuran semesta.</p>
  </details>

  <details>
  <summary><h3>C. Uji ekstrem pada parameter kecil ($n=0,1,2,3$)</h3></summary>
  <p><strong>Catatan:</strong> Menguji rumus umum yang diturunkan menggunakan nilai parameter terkecil yang dapat dihitung manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menvalidasi rumus kombinatorika sebelum mempercayainya untuk nilai $n$ besar.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip falsifikasi: satu nilai kecil saja yang meleset sudah cukup membuktikan rumus salah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar semua konfigurasi manual untuk $n=2$ atau $n=3$, lalu cocokkan dengan nilai rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji minimal dua nilai kecil berbeda (mis. $n=2$ dan $n=3$) karena satu nilai bisa saja kebetulan cocok. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang mengusulkan rumus banyak pembagian $n$ orang menjadi pasangan (untuk $n$ genap) adalah $n!/2$. Uji $n=2$: $2!/2=1$ (cocok). Uji $n=4$: $4!/2=12$ (salah! daftar manual hanya 3). Latihan: Uji rumus $(n-1)!$ untuk jabat tangan $n=3$ dan $n=4$ (kunci: $n=3\to 2$ salah, harusnya $3$; $n=4\to 6$ kebetulan cocok).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat ampuh mencegah salah hafal rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan utama di seluruh matematika diskret.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji rumus pada $n=1$ atau $n=2$ lalu langsung menganggapnya terbukti umum.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi silang dengan dua metode independen</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan satu masalah memakai dua sudut pandang (mis. langsung vs komplemen, atau slot vs klasifikasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keyakinan hasil tanpa mengandalkan kunci jawaban.</p>
  <h4>Poin bahasan</h4>
  <p>Konvergensi hasil dua metode bebas meminimalkan peluang galat konseptual maupun aritmetika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode 1 (mis. partisi kasus) harus menghasilkan angka persis sama dengan Metode 2 (mis. komplemen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Usahakan menggunakan teknik yang *berbeda* strukturnya agar kesalahan yang sama tidak ikut terbawa. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 5 orang (termasuk X), memilih 2 orang tak berurut yang memuat X. Metode langsung (X pasti masuk, pilih 1 dari 4 sisa): $4$. Metode komplemen (semua 10 pasang - tanpa X $\frac{4\times 3}{2}=6$): $10-6=4$. Cocok! Latihan: Verifikasi banyak string 3 bit memuat minimal satu `0` dengan partisi posisi pertama vs komplemen (kunci: $4+2+1=7$ vs $8-1=7$).</p>
  <h4>Batas Cakupan</h4>
  <p>Meneruskan disiplin *double counting* Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum masuk sintesis Bab 17–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang perhitungan yang *sama persis* lalu menyebutnya verifikasi silang.</p>
  </details>

  <details>
  <summary><h3>E. Uji konsistensi satuan dan arti objek</h3></summary>
  <p><strong>Catatan:</strong> Memastikan apakah angka akhir benar-benar menjawab objek yang ditanyakan soal (bukan himpunan antara).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek kesesuaian antara objek di pertanyaan dan objek di ekspresi akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Sering terjadi salah sasaran: yang ditanya 'berapa banyak *bukan* A', yang dijawab justru '$|A|$'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baca ulang **kalimat tanya terakhir** pada soal segera setelah menemukan angka akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan satu kalimat kesimpulan lengkap: 'Jadi, terdapat ... [objek persis sesuai soal]'. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika soal bertanya 'berapa banyak bilangan 3 digit yang memuat minimal satu digit sama', dan perhitungan berhenti pada `$9\times 9\times 8 = 648$`, itu adalah komplemen (semua berbeda), bukan jawaban akhir ($900-648=252$). Latihan: Cek ulang apakah kalimat jawaban untuk 'total cara membagi 6 orang ke 2 tim' menuliskan kata 'pembagian tim' (kunci: ya).</p>
  <h4>Batas Cakupan</h4>
  <p>Sederhana tetapi menyelamatkan banyak nilai ujian dan audit.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perangkat audit mandiri Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan angka telanjang di akhir tanpa kalimat simpulan yang menautkannya ke pertanyaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan slot dan klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan metode slot kosong (objek bertanda) dengan pemisahan kelas (saling lepas) untuk menyelesaikan soal multi-kendala yang tidak dapat diselesaikan satu metode saja.</p>

  <details>
  <summary><h3>A. Pecah kelas terlebih dahulu, baru isi slot</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan arsitektur 'klasifikasi luar $\to$ pengisian slot dalam' (*classify-then-slot*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan soal bersyarat bertingkat menjadi beberapa diagram slot sederhana yang masing-masing mudah dihitung.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram slot berbeda panjang atau berbeda syarat disimpan di cabang kelas terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= \sum_{\text{kelas } c} (\text{hasil kali slot pada kelas } c)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi faktor yang membuat jumlah opsi slot berubah-ubah; jadikan faktor itu sebagai pemisah kelas di luar. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 3 huruf berbeda dari `{A,E,B,C,D}` yang memuat *tepat* 1 vokal. Klasifikasi posisi vokal: pos 1 (`2|3|2 = 12`), pos 2 (`3|2|2 = 12`), pos 3 (`3|2|2 = 12`). Total $12+12+12=36$. Latihan: Hitung untuk kode 3 huruf *boleh berulang* dengan tepat 1 vokal (kunci: $3\times (2\times 3\times 3) = 54$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menerapkan teknik Bab 2 dan Bab 3 secara terpadu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pola kerja utama untuk Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memadatkan beberapa syarat posisi yang saling bergantung ke satu baris slot tunggal.</p>
  </details>

  <details>
  <summary><h3>B. Menempatkan objek serupa pada slot yang sudah diklasifikasikan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal yang mencampur objek identik dan objek berbeda dengan menaruh objek serupa terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengombinasikan penentuan posisi objek serupa dengan pengisian slot sisa oleh objek berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Pola dua tahap: (1) pilih pola posisi untuk objek serupa, (2) isi slot sisa dengan objek berbeda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= (\text{banyak pola posisi objek serupa}) \times (\text{banyak pengisian slot sisa})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung posisi objek identik sebagai satu klasifikasi terpisah; tiap pola menyisakan tepat $k$ slot bertanda untuk diisi objek unik. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun 2 buku identik (`X,X`) dan 2 buku berbeda (`A,B`) di satu rak berisi 4 tempat. Pola posisi `(X,X)` ada $\frac{4!}{2!2!}=6$ cara; sisa 2 tempat diisi `A,B` dalam $2!=2$ cara. Total $6\times 2=12$ (cek rumus langsung: $\frac{4!}{2!}=12$). Latihan: Hitung susunan 3 koin identik dan 2 koin berbeda (kunci: $\frac{5!}{3!}=20$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan Bab 6 dan Bab 2 dalam satu prosedur rapi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi untuk multinomial Buku 05.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hasil akhir dengan faktorial objek berbeda yang sebenarnya memang unik.</p>
  </details>

  <details>
  <summary><h3>C. Mengisi slot dengan syarat dua kategori saling beririsan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan klasifikasi eksklusif (Subbab 4.C) ke dalam diagram slot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kandidat beririsan sebelum mengisi slot-slot berbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Pecah slot 1 menurut apakah ia mengambil kandidat eksklusif atau kandidat irisan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= N(\text{slot 1 eksklusif}) + N(\text{slot 1 irisan})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek sisa kandidat slot 2 pada kedua cabang untuk memastikan faktor cabangnya sudah konstan. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 1 ketua dari `{A,B,C}` dan 1 bendahara dari `{C,D,E}` (orang berbeda). `C` adalah irisan. Kasus ketua $\in \{A,B\}$: $2\times 3=6$. Kasus ketua `C`: $1\times 2=2$. Total $6+2=8$. Latihan: Jika ketua dari `{A,B,C,D}` dan bendahara dari `{C,D,E}` (irisan 2 orang) (kunci: $2\times 3 + 2\times 2 = 10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Subbab 9.B dengan format diagram slot.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi pengajaran lintas bab.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan ukuran kedua himpunan tanpa membuang kasus saat elemen irisan terpilih di kedua jabatan sekaligus.</p>
  </details>

  <details>
  <summary><h3>D. Menggabungkan metode slot dengan pembagian simetri di dalam tiap kelas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung soal di mana beberapa kelas membutuhkan pembagian simetri dan kelas lainnya tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan *Division Rule* hanya pada kelas yang memiliki serat $>1$.</p>
  <h4>Poin bahasan</h4>
  <p>Total $= \sum_c \frac{|A_c|}{k_c}$ dengan faktor pembagi $k_c$ yang dapat berbeda per kelas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangan membawa satu pembagi keluar dari tanda sigma apabila $k_c$ tidak sama untuk semua kelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung setiap kelas sampai tuntas menjadi jumlah uniknya terlebih dahulu, baru jumlahkan. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 4 siswa (`A,B,C,D`) menjadi 2 grup tak kosong tanpa nama. Kelas `(3,1)`: ukuran beda -> $\frac{4!}{3!1!}=4$ cara (tak dibagi 2!). Kelas `(2,2)`: ukuran sama -> $\frac{4!}{2!2!2!}=3$ cara (dibagi 2!). Total $4+3=7$ cara (Bilangan Stirling jenis kedua $S(4,2)=7$). Latihan: Hitung banyak pembagian 5 siswa ke 2 grup tak kosong tanpa nama (kunci: `(4,1)=5` + `(3,2)=10` = `15`).</p>
  <h4>Batas Cakupan</h4>
  <p>Bilangan Stirling jenis kedua formal berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan tertinggi klasifikasi + pembagian simetri.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah gabungan berlabel ($2^4 - 2 = 14$... tunggu: $14/2 = 7$ kebetulan cocok untuk $k=2$!).</p>
  </details>

  <details>
  <summary><h3>E. Alur terpadu untuk soal gabungan kompleks</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagan alir keputusan untuk memilih kombinasi teknik Buku 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rencana penyelesaian tertulis 3 langkah sebelum mulai menghitung.</p>
  <h4>Poin bahasan</h4>
  <p>Rencana: (1) status objek/wadah, (2) pemicu pemisahan kelas, (3) kebutuhan pembagian simetri tiap kelas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ikuti urutan tersebut agar pemodelan tidak pernah melompat-lompat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kejelasan rencana dengan melihat apakah orang lain dapat menghitung angka yang sama hanya dari membaca 3 poin rencana Anda. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Membagi 5 bola identik ke 3 kotak berbeda tanpa kotak kosong' -> (1) S, B; (2) pre-alokasi 1 per kotak; (3) tak perlu bagi -> sisa 2 ke 3 kotak = 6 cara. Latihan: Susun rencana 3 langkah untuk 'membagi 6 orang ke 3 pasang tanding tak bernama' (kunci: (1) B, S; (2) satu kelas `(2,2,2)`; (3) bagi $(2!)^3 \cdot 3!$ -> 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 sebelum dua kajian kasus penutup (Bab 18–19).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis seluruh Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Mulai menghitung sebelum menuliskan keputusan status objek/wadah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penyusunan tim</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara utuh berbagai skenario penyusunan tim kerja, proyek, dan olahraga menggunakan seluruh teknik klasifikasi dan penghindaran hitung ganda Buku 02.</p>

  <details>
  <summary><h3>A. Tim homogen tanpa jabatan vs tim berjabatan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara berdampingan kedua skenario pada kumpulan kandidat yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan rasio tepat $r!$ antara jumlah tim berjabatan dan tim homogen.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk 3 peran dari 8 orang: berjabatan $= 8\times 7\times 6 = 336$; homogen $= 336/3! = 56$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio selalu tepat $r!$ selama seluruh $r$ peran saling berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua versi pada satu lembar untuk melatih kepekaan membedakan kata 'memilih 3 pengurus' vs 'memilih ketua, wakil, bendahara'. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 7 mahasiswa, tim 2 orang homogen $= \frac{7\times 6}{2}=21$; tim 2 peran (lead, QA) $= 7\times 6=42$. Latihan: Jika ada 10 pelamar dipilih 3 orang: tentukan selisih antara versi berjabatan dan homogen (kunci: $720 - 120 = 600$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menerapkan Bab 5 dan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menghadirkan kontras konkret yang mudah diingat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab $336$ ketika soal menanyakan tim kerja setara.</p>
  </details>

  <details>
  <summary><h3>B. Tim dengan kuota keahlian (divisi terpisah)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tim lintas disiplin dengan syarat tepat $a$ dari divisi A dan $b$ dari divisi B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pemilihan dari dua kelompok saling lepas menggunakan aturan kali.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan independen antar-divisi: $N(\text{A}) \times N(\text{B})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hitung banyak subkelompok ukuran $a$ dari divisi A, kalikan dengan ukuran $b$ dari divisi B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa tidak ada anggota yang merangkap keanggotaan kedua divisi. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 4 programmer dan 5 desainer, membentuk tim berisi tepat 2 programmer dan 1 desainer: $\left(\frac{4\times 3}{2}\right) \times 5 = 6 \times 5 = 30$. Latihan: Bentuk tim berisi tepat 1 programmer dan 2 desainer (kunci: $4 \times \frac{5\times 4}{2} = 40$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan konsep pemilihan tak berurut dasar sebelum notasi $\binom{n}{r}$ di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $6 + 5 = 11$ alih-alih mengalikan $6 \times 5 = 30$.</p>
  </details>

  <details>
  <summary><h3>C. Tim dengan syarat minimal satu perwakilan kelompok</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tim campuran dengan syarat 'paling sedikit satu' menggunakan kedua metode (komplemen dan partisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara metode komplemen dan partisi jumlah 'tepat' lalu melakukan verifikasi silang.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen: $|\text{total tim}| - |\text{tim seluruhnya dari kelompok lain}|$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek terlebih dahulu berapa kasus pada partisi langsung vs komplemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua angka akhir; keduanya wajib cocok. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 3 manajer dan 4 analis, memilih tim 3 orang (homogen) dengan minimal 1 manajer. Komplemen: total $\frac{7\times 6\times 5}{6}=35$ dikurangi semua analis $\frac{4\times 3\times 2}{6}=4$, hasil $31$. Partisi: 1M+2A ($3\times 6=18$) + 2M+1A ($3\times 4=12$) + 3M ($1$) = $31$. Latihan: Hitung untuk tim 2 orang minimal 1 manajer (kunci: $21 - 6 = 15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah jebakan hitung ganda Subbab 9.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan pembuktian konsistensi dua jalur.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil 1 manajer ($3$) lalu 2 dari sisa 6 ($15$) dan mengalikannya menjadi $45$ (melampaui total $35$!).</p>
  </details>

  <details>
  <summary><h3>D. Tim dengan pasangan konflik (tak boleh satu tim)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung susunan tim ketika dua orang tertentu tidak boleh bekerja bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan metode komplemen (total tim - tim yang memuat kedua orang konflik sekaligus).</p>
  <h4>Poin bahasan</h4>
  <p>Jika dua orang X dan Y dilarang bersama di tim berukuran $r$: kurangkan banyak tim yang pasti memuat X dan Y (memilih $r-2$ dari sisa $n-2$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total valid $= N_{\text{total}} - N_{\text{X dan Y bersama}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan untuk mengecek apakah masih ada ruang ($r \ge 2$) agar pasangan konflik memang bisa terpilih bersama. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 6 karyawan (termasuk Ali dan Beni), memilih tim 3 orang homogen tanpa Ali dan Beni bersama. Total: $\frac{6\times 5\times 4}{6}=20$. Tim memuat keduanya: pilih 1 dari 4 sisa = $4$. Valid: $20 - 4 = 16$. Latihan: Hitung jika ada syarat tambahan 'Ali wajib ikut, Beni tidak boleh ikut' (kunci: pilih 2 dari 4 sisa $= 6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Konflik tiga pasangan atau lebih menggunakan PIE lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan komplemen pada skenario kerja nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan jumlah tim yang memuat Ali ditambah tim yang memuat Beni, padahal tim yang hanya memuat salah satu dari mereka tetap sah.</p>
  </details>

  <details>
  <summary><h3>E. Pembagian seluruh peserta menjadi dua atau tiga tim tanding</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan seluruh aturan pembagian grup (Bab 15) untuk jadwal liga atau diskusi kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak skema pembagian penuh sekaligus mencatat syarat ukuran dan label tim.</p>
  <h4>Poin bahasan</h4>
  <p>Uji apakah tim memiliki nama pembeda (mis. Tim Biru vs Tim Merah) atau tidak bernama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sesuaikan penyebut dengan faktor pertukaran grup berukuran sama bila tak berlabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek kasus kecil ($n=4$) untuk mengonfirmasi tidak ada pembagian berlebih. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 siswa dibagi menjadi 2 tim debat tak bernama (3 vs 3), lalu masing-masing tim memilih 1 kapten. Pembagian 2 tim: $\frac{6!}{3!3!2!}=10$. Memilih 1 kapten per tim: $3\times 3 = 9$. Total: $10\times 9 = 90$. Latihan: Bagaimana jika kedua tim diberi nama `Pro` dan `Kontra`? (kunci: $20\times 9 = 180$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 18 sebelum sintesis akhir dan jembatan ke Buku 03 di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan *division rule* dengan aturan kali pemilihan peran internal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan pembagian tim dengan pemilihan kapten setelah salah membagi faktor $2!$ pada kasus bernama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis klasifikasi dan jembatan ke permutasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh kerangka kerja klasifikasi objek dan penghindaran hitung ganda (Buku 02) sekaligus menyiapkan fondasi formal bagi Buku 03 (*Permutasi Linear*).</p>

  <details>
  <summary><h3>A. Matriks evaluasi akhir empat kuadran</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kembali seluruh metode Buku 02 ke dalam satu peta keputusan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau empat kuadran `(B/S, B/S)` beserta rumus inti dan jebakan utamanya masing-masing.</p>
  <h4>Poin bahasan</h4>
  <p>Kuadran (B,B), (S,B), (B,S), dan (S,S) beserta status label dan syarat tak kosong.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan matriks keputusan untuk mengarahkan setiap soal baru ke bab yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca keempat kuadran dari soal kecil hingga sedang untuk memantapkan refleks. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penempatan 4 surat berbeda ke 2 kotak berbeda = (B,B) ($2^4=16$); 4 koin identik ke 2 kotak berbeda = (S,B) (5); 4 orang berbeda ke 2 grup identik tak kosong = (B,S) (7); 4 koin identik ke 2 kantong identik = (S,S) (3). Latihan: Sebutkan 1 perbedaan kunci antara (B,S) dan (S,S) (kunci: pada (B,S) anggota tiap grup dibedakan, pada (S,S) hanya ukuran grup yang dihitung).</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum seluruh Buku 02 dalam satu kerangka jernih.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur rumus dari kuadran (B,B) ke dalam kuadran (S,B).</p>
  </details>

  <details>
  <summary><h3>B. Protokol audit tiga lapis sebelum menulis jawaban final</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur cek akhir: status objek, keseragaman serat pembagian, dan uji parameter kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit solusi sendiri maupun solusi rekan dengan prosedur baku.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga lapis audit: (1) validasi pemodelan, (2) validasi simetri/serat, (3) validasi numerik kasus kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap lapis harus lulus sebelum jawaban dinyatakan tuntas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai di kertas kerja `[1:OK] [2:OK] [3:OK]` untuk menjaga kedisiplinan audit. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada soal 'menyusun 4 huruf `A,A,B,C`', lapis 1 (2 A serupa, slot berlabel), lapis 2 (serat berukuran $2!=2$ seragam), lapis 3 (total $24/2=12$). Latihan: Temukan kegagalan lapis 2 pada klaim membagi 4 bola identik ke 2 kotak identik dengan $5/2$ (kunci: serat tak seragam, hasil pecahan).</p>
  <h4>Batas Cakupan</h4>
  <p>Memadukan Subbab 9.E dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin bukti formal untuk Buku 03–06.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan lapis 2 dan mengasumsikan pembagian selalu aman dilakukan.</p>
  </details>

  <details>
  <summary><h3>C. Dari slot kosong ke notasi faktorial dan $P(n,r)$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh latihan slot Buku 02 langsung terformalisasi menjadi notasi permutasi di Buku 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat hubungan langsung antara $n(n-1)\cdots(n-r+1)$ dan $\frac{n!}{(n-r)!}$.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi faktorial $n! = n(n-1)\cdots 1$ dengan konvensi $0! = 1$; permutasi $r$-elemen dari $n$: $P(n,r)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $0 \le r \le n$: $P(n,r) = \frac{n!}{(n-r)!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan secara ringkas dengan mencoret ekor $(n-r)(n-r-1)\cdots 1$ dari pembilang dan penyebut. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Slot 3 juara dari 8 pelari menghasilkan $8\times 7\times 6 = 336$, yang tepat sama dengan $\frac{8!}{5!}$. Latihan: Tulis $7\times 6\times 5\times 4$ dalam bentuk rasio dua faktorial (kunci: $\frac{7!}{3!}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam sifat permutasi linear menjadi milik penuh Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan eksplisit antara Buku 02 dan Buku 03.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa konvensi $0! = 1$ saat menghitung kasus $r = n$ ($P(n,n) = n!/0! = n!$).</p>
  </details>

  <details>
  <summary><h3>D. Dari penghapusan label ke permutasi objek berulang</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan teknik penandaan berlebih Bab 8 dengan rumus permutasi multiset di Buku 03 Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa pembagian $\frac{n!}{n_1!\cdots n_m!}$ adalah kasus khusus dari prinsip pembagian seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Anagram dan susunan linear objek berulang sebagai perluasan langsung pelepasan subskrip.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jenis objek ke-$i$ memiliki $n_i!$ cara menukar label internal yang sama sekali tak mengubah tampilan urutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pastikan $\sum n_i = n$ agar tidak ada objek tersisa yang lupa masuk penyebut. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kata `DATA` ($n=4$, dua `A`, satu `D`, satu `T`), pelepasan label `A1,A2` memberi $\frac{4!}{2!1!1!}=12$. Latihan: Hitung banyak anagram kata `BUAT` vs `BATA` (kunci: `BUAT` = 24, `BATA` = 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan lengkap kata berhuruf sama panjang berada di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan antara Bab 6–8 Buku 02 dengan Buku 03.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembagian hanya diperlukan saat ada 3 atau lebih objek identik.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa kesiapan menuju Buku 03</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prasyarat yang harus dikuasai sebelum memulai *Permutasi Linear: Dengan dan Tanpa Pengulangan*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai sendiri apakah fondasi klasifikasi dan penghindaran hitung ganda telah kokoh.</p>
  <h4>Poin bahasan</h4>
  <p>Lima indikator siap: (1) membedakan objek B/S, (2) membedakan wadah berlabel/tak berlabel, (3) lancar memakai slot, (4) paham syarat *Division Rule*, (5) terbiasa mengaudit kasus kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Centang kelima indikator; bila ada yang belum mantap, ulangi latihan terkait di Bab 13–14.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu soal diagnostik kecil (campuran B/S dan pembagian) sebagai penutup buku. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh diagnostik akhir: 'Berapa cara menyusun 2 buku berbeda dan 2 buku identik berderet jika urutan penting?' (kunci: $\frac{4!}{2!}=12$). Latihan refleksi: Bedakan peran Buku 01 (aturan dasar), Buku 02 (klasifikasi & hindari hitung ganda), dan Buku 03 (permutasi linear) dalam satu paragraf singkat (kunci: aturan $\to$ pemodelan bebas duplikat $\to$ formalisasi urutan linear).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh cakupan Blueprint Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 01, Buku 02, dan Buku 03 dalam satu alur belajar utuh di Rumpun 01.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke rumus cepat permutasi dan kombinasi tanpa memahami alasan mengapa kita membagi atau tidak membagi.</p>
  </details>

</details>


<h1>Sequencing Multimesin dan Jadwal Produksi</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / 08. Matematika Terapan / 04. Jaringan, Proyek, dan Pemrograman Dinamis / Buku 28</p>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> Buku 28 membahas penjadwalan <em>permutation flow shop</em> multimesin ($F_m \parallel C_{\max}$): kompleksitas NP-hard, batas bawah per mesin, heuristik konstruktif Palmer (1965), Campbell–Dudek–Smith / CDS (1970), dan Nawaz–Enscore–Ham / NEH (1983), pencarian lokal (swap/insertion), serta diagram Gantt multimesin. Pemrograman dinamis umum dibahas di Buku 26 dan aturan eksak dua mesin Johnson di Buku 27.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Campbell, H. G., Dudek, R. A., &amp; Smith, M. L. (1970). A heuristic algorithm for the n job, m machine sequencing problem. <em>Management Science</em>, 16(10), B630–B637.</li>
  <li><strong>[S2]</strong> Nawaz, M., Enscore, E. E., Jr., &amp; Ham, I. (1983). A heuristic algorithm for the m-machine, n-job flow-shop sequencing problem. <em>OMEGA</em>, 11(1), 91–95.</li>
  <li><strong>[S3]</strong> Pinedo, M. <em>Scheduling: Theory, Algorithms, and Systems</em>; Baker, K. R. (1974). <em>Introduction to Sequencing and Scheduling</em>.</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Urutan Banyak Mesin</h2></summary>
<p><strong>Catatan:</strong> Mengenal lompatan kompleksitas dari 2 mesin (Buku 27) menuju $m \ge 3$ mesin serta ukuran ruang solusi.</p>

  <details>
  <summary><h3>A. Aliran pekerjaan berderet</h3></summary>
  <p><strong>Catatan:</strong> Subbab Aliran pekerjaan berderet pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menjelaskan struktur <em>permutation flow shop</em> untuk $n$ pekerjaan di $m$ mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan struktur <em>permutation flow shop</em> untuk $n$ pekerjaan di $m$ mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Rute seragam $M_1 \to M_2 \to \dots \to M_m$; kode Graham $F_m \mid \text{perm} \mid C_{\max}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>permutation flow shop</em>, seluruh pekerjaan diproses dengan urutan mesin yang identik dan urutan antrean pekerjaan yang sama di setiap mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Ruang permutasi} = n!, \qquad \text{Ruang umum non-permutasi} = (n!)^m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus utama 4 mesin dan 5 pekerjaan {'J1': (5, 4, 6, 3), 'J2': (2, 6, 3, 7), 'J3': (8, 2, 5, 6), 'J4': (4, 7, 4, 5), 'J5': (6, 3, 7, 4)}, terdapat $5!=120$ jadwal permutasi dibanding $(5!)^4 = 207.360.000$ jadwal non-permutasi. <strong>Latihan:</strong> Hitung jumlah jadwal permutasi untuk $n=8$ pekerjaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada <em>permutation flow shop</em> (PFSP); <em>job shop</em> umum berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan model $F2$ pada Buku 27 ke dimensi $m$ mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jadwal permutasi selalu menjamin optimum mutlak untuk $m \ge 4$.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa $m \ge 3$ menjadi NP-hard</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mengapa $m \ge 3$ menjadi NP-hard pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami alasan tidak adanya aturan tertutup $O(n \log n)$ seperti Johnson untuk $m \ge 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami alasan tidak adanya aturan tertutup $O(n \log n)$ seperti Johnson untuk $m \ge 3$.</p>
  <h4>Poin bahasan</h4>
  <p>Ledakan kombinatorial $n!$; kebutuhan beralih ke heuristik konstruktif dan pencarian lokal. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah $F_m \parallel C_{\max}$ untuk $m \ge 3$ terbukti NP-hard (Garey et al., 1976), sehingga waktu pencarian eksak tumbuh eksponensial terhadap $n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>10! = 3.628.800, \quad 15! \approx 1,31 \times 10^{12}, \quad 20! \approx 2,43 \times 10^{18}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $n=15$ pekerjaan, jumlah permutasi mencapai 1.307.674.368.000, jauh melampaui batas komputasi langsung sehingga heuristik seperti CDS dan NEH mutlak dibutuhkan. <strong>Latihan:</strong> Berapa tahun waktu yang dibutuhkan bila komputer mengevaluasi 1 miliar permutasi per detik untuk $n=20$?</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi ekspektasi: heuristik mencari solusi <em>mendekati optimal</em> dalam milidetik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama arsitektur Buku 28 berpusat pada Palmer, CDS, dan NEH.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji seluruh permutasi secara manual pada kasus 10 pekerjaan.</p>
  </details>

  <details>
  <summary><h3>C. Parameter matriks waktu proses</h3></summary>
  <p><strong>Catatan:</strong> Subbab Parameter matriks waktu proses pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menyusun tabel data waktu proses $P = [p_{j,i}]$ berukuran $n \times m$ dengan rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel data waktu proses $P = [p_{j,i}]$ berukuran $n \times m$ dengan rapi.</p>
  <h4>Poin bahasan</h4>
  <p>Total beban per mesin $L_i = \sum_j p_{j,i}$ dan total beban per pekerjaan $T_j = \sum_i p_{j,i}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks waktu proses merangkum seluruh durasi operasi deterministik dari setiap pasangan pekerjaan $j$ dan mesin $i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>L_i = \sum_{j=1}^n p_{j,i}, \qquad T_j = \sum_{i=1}^m p_{j,i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus 4 mesin: total beban mesin $L = [25, 22, 25, 25]$ jam, dengan mesin terberat pada $M_{1}$ (25 jam). <strong>Latihan:</strong> Hitung total beban kerja per pekerjaan $T_j$ untuk $J_1$ sampai $J_5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Waktu setup dianggap sudah menyatu dalam $p_{j,i}$.</p>
  <h4>Keterkaitan</h4>
  <p>Total $T_j$ dipakai langsung sebagai kunci urut awal pada NEH (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar indeks baris (pekerjaan) dan kolom (mesin) saat menghitung total beban.</p>
  </details>

  <details>
  <summary><h3>D. Rekursi waktu selesai multimesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Rekursi waktu selesai multimesin pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung tabel waktu selesai $C_{i,k}$ pada $m$ mesin secara baris demi baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tabel waktu selesai $C_{i,k}$ pada $m$ mesin secara baris demi baris.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $C_{i,k} = \max(C_{i-1,k}, C_{i,k-1}) + p_{[k],i}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi pekerjaan ke-$k$ pada mesin ke-$i$ baru dapat dimulai setelah pekerjaan tersebut selesai di mesin $i-1$ <strong>dan</strong> mesin $i$ kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{i,k} = \max(C_{i-1,k}, C_{i,k-1}) + p_{[k],i}, \quad C_{\max} = C_{m,n}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada urutan FCFS <code>J1-J2-J3-J4-J5</code>, evaluasi rekursi 4 mesin menghasilkan makespan $C_{\max} = 41$ jam. <strong>Latihan:</strong> Hitung nilai $C_{2,2}$ untuk urutan <code>J1-J2</code> dari data {'J1': (5, 4, 6, 3), 'J2': (2, 6, 3, 7), 'J3': (8, 2, 5, 6), 'J4': (4, 7, 4, 5), 'J5': (6, 3, 7, 4)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi penyangga antar-mesin tak terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan di seluruh evaluasi heuristik Palmer, CDS, dan NEH.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $C_{i,k-1}$ saja tanpa memeriksa kapan pekerjaan tiba dari mesin sebelumnya $C_{i-1,k}$.</p>
  </details>

  <details>
  <summary><h3>E. Batas bawah per mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Batas bawah per mesin pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung batas bawah teoretis ($LB$) sebagai pembanding kualitas heuristik saat optimum eksak tak diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas bawah teoretis ($LB$) sebagai pembanding kualitas heuristik saat optimum eksak tak diketahui.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus kepala + beban mesin + ekor terkecil pada tiap mesin $i=1..m$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah mesin ke-$i$ menjumlahkan waktu datang tercepat ke mesin $i$, seluruh beban kerja mesin $i$, dan waktu keluar tercepat menuju mesin $m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LB = \max_{1 \le i \le m} \left( \min_j \sum_{r=1}^{i-1} p_{j,r} + \sum_{j=1}^n p_{j,i} + \min_j \sum_{r=i+1}^{m} p_{j,r} \right).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus 4 mesin, batas bawah tiap mesin adalah $LB_i = [38, 33, 36, 36]$ sehingga batas bawah global $LB = 38$ jam. <strong>Latihan:</strong> Jelaskan mengapa makespan jadwal mana pun tidak mungkin lebih kecil dari 38 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Semakin dekat makespan heuristik ke $LB$, semakin tinggi jaminan kualitasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menghitung <em>gap</em> di Bab 12 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\max_j$ (bukan $\min_j$) pada komponen kepala dan ekor sehingga batas bawah menjadi tidak sah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Asumsi dan Metrik Kinerja PFSP</h2></summary>
<p><strong>Catatan:</strong> Asumsi operasional dan ragam metrik evaluasi untuk lantai produksi multimesin.</p>

  <details>
  <summary><h3>A. Tujuh asumsi dasar PFSP</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tujuh asumsi dasar PFSP pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memverifikasi syarat berlakunya model <em>permutation flow shop</em> klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi syarat berlakunya model <em>permutation flow shop</em> klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Siap di $t=0$, deterministik, tanpa interupsi, buffer tak terbatas, tanpa kerusakan mesin, satu job per mesin, urutan sama. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan terhadap tujuh asumsi klasik memastikan persamaan rekursi makespan dapat dihitung secara pasti tanpa koreksi stokastik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{PFSP klasik} \iff \text{deterministik} \land \text{non-preemptive} \land (B=\infty) \land (r_j=0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Lini perakitan elektronik yang memindahkan papan melalui stasiun cetak pasta, pasang komponen, oven, dan inspeksi umumnya memenuhi PFSP klasik. <strong>Latihan:</strong> Identifikasi satu asumsi yang paling sering dilanggar pada bengkel bubut kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi khusus seperti <em>blocking</em> dan <em>no-wait</em> dibahas singkat di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi asumsi dengan Buku 27.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan algoritma PFSP pada data bengkel yang memperbolehkan rute balik mesin.</p>
  </details>

  <details>
  <summary><h3>B. Waktu menganggur (<em>idle time</em>) dan penundaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Waktu menganggur (<em>idle time</em>) dan penundaan pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: membedakan <em>front delay</em>, <em>internal idle time</em>, dan <em>back delay</em> pada setiap mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan <em>front delay</em>, <em>internal idle time</em>, dan <em>back delay</em> pada setiap mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Total idle pada mesin akhir: $I_m = C_{\max} - L_m$; efisiensi mesin $U_i = L_i / C_{\max}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan makespan pada PFSP selalu identik dengan pemangkasan <em>front delay</em> dan <em>internal idle time</em> pada mesin terakhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max} = L_m + \text{front delay}_m + \text{idle internal}_m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Beban mesin 4 adalah $L_4 = 25$ jam. Pada FCFS ($C_{\max}=41$), total waktu menganggur $M_4$ adalah 16 jam. <strong>Latihan:</strong> Bandingkan utilisasi $M_4$ pada FCFS dibanding NEH ($C_{\max}=38$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengukur efisiensi operasional per mesin dengan jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait analisis <em>bottleneck</em> visual pada diagram Gantt (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung <em>idle</em> internal dan melupakan waktu tunggu awal (<em>front delay</em>) mesin akhir.</p>
  </details>

  <details>
  <summary><h3>C. Rata-rata waktu alir dan WIP</h3></summary>
  <p><strong>Catatan:</strong> Subbab Rata-rata waktu alir dan WIP pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung $\bar{F}$ dan estimasi persediaan setengah jadi untuk melengkapi makespan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{F}$ dan estimasi persediaan setengah jadi untuk melengkapi makespan.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $\bar{F} = \frac{1}{n} \sum C_{m,j}$ dan $\overline{\text{WIP}} = \frac{\sum C_{m,j}}{C_{\max}}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua jadwal multimesin dengan makespan sama dapat memiliki total waktu tunggu antrean dan tingkat WIP yang jauh berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\bar{F} = \frac{1}{n}\sum_{k=1}^n C_{m,k}, \qquad \overline{\text{WIP}} = \frac{\sum_{k=1}^n C_{m,k}}{C_{\max}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Memilih jadwal pemecah seri yang punya $\bar{F}$ lebih kecil langsung menurunkan beban rak antrean tanpa memperpanjang makespan. <strong>Latihan:</strong> Jelaskan mengapa industri dengan ruang lantai sempit memprioritaskan $\overline{\text{WIP}}$ rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan sebagai kriteria sekunder (<em>tie-breaker</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke prinsip kriteria ganda di Buku 27 Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi total waktu selesai dengan $m$ alih-alih $n$ saat menghitung $\bar{F}$.</p>
  </details>

  <details>
  <summary><h3>D. Indeks ketidakseimbangan beban</h3></summary>
  <p><strong>Catatan:</strong> Subbab Indeks ketidakseimbangan beban pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengukur seberapa merata beban kerja tersebar di antara $m$ mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur seberapa merata beban kerja tersebar di antara $m$ mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio beban tertinggi terhadap rata-rata beban per mesin. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakseimbangan beban yang tajam membuat satu mesin selalu sibuk sementara mesin lainnya memiliki banyak waktu menganggur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Rasio puncak} = \frac{\max_i L_i}{\frac{1}{m}\sum_i L_i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Beban $L = [25, 22, 25, 25]$ memiliki rata-rata 24,25 jam dan puncak 25 jam, sehingga rasio puncaknya 1,03 (cukup seimbang). <strong>Latihan:</strong> Hitung rasio puncak bila beban mesin 2 mendadak melonjak menjadi 40 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu membaca karakter instans sebelum memilih heuristik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar strategi penanganan <em>bottleneck</em> di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memfokuskan perbaikan jadwal pada mesin berbeban paling ringan.</p>
  </details>

  <details>
  <summary><h3>E. Standar perbandingan <em>gap</em></h3></summary>
  <p><strong>Catatan:</strong> Subbab Standar perbandingan <em>gap</em> pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mendefinisikan metrik persen selisih terhadap optimum eksak maupun batas bawah $LB$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan metrik persen selisih terhadap optimum eksak maupun batas bawah $LB$.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $\text{{Gap}}_{\text{{opt}}}$ dan $\text{{Gap}}_{\text{LB}}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persentase <em>gap</em> menstandarkan penilaian akurasi antar-heuristik di berbagai ukuran instans.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{{Gap}}_{LB}(\%) = \frac{C_{\max}^H - LB}{LB} \times 100\%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk NEH ($C_{\max}=38$) terhadap $LB=38$, $\text{Gap}_{LB} = 0,0\%$, sedangkan terhadap optimum eksak ($C_{\max}^*=38$), $\text{Gap}_{\text{opt}} = 0,0\%$. <strong>Latihan:</strong> Hitung $\text{Gap}_{\text{opt}}$ untuk FCFS (41).</p>
  <h4>Batas Cakupan</h4>
  <p>Ketika optimum eksak belum diketahui, selalu laporkan $\text{{Gap}}_{LB}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format tabel evaluasi pemenang di Bab 7 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim <em>gap</em> 0% padahal hanya membandingkan terhadap heuristik lain yang lebih buruk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Evaluasi Baseline FCFS dan Heuristik Awal</h2></summary>
<p><strong>Catatan:</strong> Membangun jadwal pembanding sederhana (FCFS, SPT, LPT) sebelum menjalankan algoritma multimesin khusus.</p>

  <details>
  <summary><h3>A. Jadwal dasar FCFS</h3></summary>
  <p><strong>Catatan:</strong> Subbab Jadwal dasar FCFS pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung kinerja urutan kedatangan asli sebagai acuan awal perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kinerja urutan kedatangan asli sebagai acuan awal perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Tanpa optimasi; langsung memakai urutan <code>J1-J2-...-Jn</code>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FCFS merepresentasikan kinerja lantai produksi yang belum menggunakan metode pengurutan matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi_{\text{FCFS}} = (1, 2, \dots, n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus 4 mesin, FCFS <code>J1-J2-J3-J4-J5</code> memberi makespan 41 jam — 3 jam lebih lambat daripada optimum 38 jam. <strong>Latihan:</strong> Hitung persen pemborosan FCFS terhadap optimum eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib disajikan agar dampak metode baru terukur jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi baris pertama tabel perbandingan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati baseline sehingga manajemen tidak tahu seberapa besar perbaikan dicapai.</p>
  </details>

  <details>
  <summary><h3>B. Urutan total kerja (SPT-Total vs LPT-Total)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Urutan total kerja (SPT-Total vs LPT-Total) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menguji efek mengurutkan total durasi $T_j = \sum p_{j,i}$ naik vs turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji efek mengurutkan total durasi $T_j = \sum p_{j,i}$ naik vs turun.</p>
  <h4>Poin bahasan</h4>
  <p>LPT-Total menjadi langkah pertama pada algoritma NEH (Bab 6). Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada PFSP, mendahulukan pekerjaan berbeban besar (LPT-Total) cenderung lebih efektif mengisi celah jadwal awal dibanding SPT-Total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{LPT-Total}: T_{[1]} \ge T_{[2]} \ge \dots \ge T_{[n]}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Total beban per pekerjaan adalah {'J1': 18, 'J2': 18, 'J3': 21, 'J4': 20, 'J5': 20}; urutan LPT-Total menjadi <code>J3-J4-J5-J1-J2</code>. <strong>Latihan:</strong> Hitung makespan urutan LPT-Total murni dan bandingkan terhadap FCFS (41).</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dari mesin tunggal di mana SPT justru meminimalkan waktu alir.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai sebagai daftar masukan awal untuk NEH di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan daftar awal NEH secara menaik (SPT) alih-alih menurun (LPT).</p>
  </details>

  <details>
  <summary><h3>C. Urutan mesin pertama vs mesin terakhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab Urutan mesin pertama vs mesin terakhir pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengamati kelemahan aturan yang hanya melihat satu ujung mesin saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati kelemahan aturan yang hanya melihat satu ujung mesin saja.</p>
  <h4>Poin bahasan</h4>
  <p>SPT pada $M_1$ mempercepat start awal; LPT pada $M_m$ memperkecil ekor. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan satu mesin mengabaikan interaksi mesin tengah sehingga performanya sangat fluktuatif pada $m \ge 3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{SPT-}M_1 \text{ vs LPT-}M_m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika satu pekerjaan cepat di $M_1$ ternyata lambat di $M_2$–$M_3$ lalu cepat di $M_4$, aturan SPT-$M_1$ tetap menempatkannya di depan tanpa menyadari hambatan di tengah. <strong>Latihan:</strong> Sebutkan kondisi ekstrem saat LPT-$M_m$ kebetulan cukup baik.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan perlunya metode yang membaca seluruh $m$ mesin sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi indeks kemiringan Palmer di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai SPT-$M_1$ sebagai jadwal final untuk lini 5 mesin.</p>
  </details>

  <details>
  <summary><h3>D. Enumerasi mini sebagai uji kebenaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab Enumerasi mini sebagai uji kebenaran pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menggunakan pencarian seluruh $n!$ permutasi hanya untuk kasus uji kecil ($n \le 6$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan pencarian seluruh $n!$ permutasi hanya untuk kasus uji kecil ($n \le 6$).</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi <code>itertools.permutations</code> untuk menemukan $C_{\max}^*$ sesungguhnya. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui optimum eksak pada instans kecil memungkinkan kita mengukur mutu sebenarnya dari Palmer, CDS, dan NEH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}^* = \min_{\pi \in S_n} C_{\max}(\pi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dari $5!=120$ permutasi kasus utama, optimum eksak adalah $C_{\max}^* = 38$ jam pada urutan <code>J2-J5-J4-J3-J1</code>. <strong>Latihan:</strong> Mengapa enumerasi langsung tidak dapat dipakai untuk $n=20$?</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas hanya untuk validasi laboratorium skala kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu memverifikasi keakuratan kode evaluator <code>eval_fm</code>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan skrip enumerasi $n!$ pada $n=14$ tanpa memperkirakan waktu tunggu.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria kapan heuristik sudah cukup</h3></summary>
  <p><strong>Catatan:</strong> Subbab Kriteria kapan heuristik sudah cukup pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menetapkan ambang batas <em>gap</em> dan waktu eksekusi untuk kebutuhan produksi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan ambang batas <em>gap</em> dan waktu eksekusi untuk kebutuhan produksi nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh ambang: <em>gap</em> $\le 3\%$ dalam waktu $\lt  1$ detik. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam operasi harian, jadwal yang selisih 1–2% dari optimum tetapi siap dalam milidetik jauh lebih berharga daripada jadwal eksak yang baru keluar esok hari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Heuristik memadai bila } \text{{Gap}} \le \epsilon_{\text{bisnis}} \text{ dan waktu} \ll \text{jeda shift}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika NEH selesai dalam 1 ms dengan selisih 0–1% dari optimum, tidak diperlukan pencarian eksak <em>branch and bound</em> untuk jadwal harian. <strong>Latihan:</strong> Usulkan ambang waktu eksekusi untuk pabrik dengan pesanan berulang tiap jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyeimbangkan ketelitian matematis terhadap kebutuhan operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar pembahasan tiga algoritma inti di Bab 4–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu komputasi berjam-jam demi memangkas 1 menit dari total shift.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Heuristik Indeks Kemiringan Palmer (1965)</h2></summary>
<p><strong>Catatan:</strong> Metode analitis tercepat berbasis bobot linier dari mesin pertama ke mesin terakhir.</p>

  <details>
  <summary><h3>A. Rumus indeks kemiringan Palmer</h3></summary>
  <p><strong>Catatan:</strong> Subbab Rumus indeks kemiringan Palmer pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung skor kemiringan $S_j$ bagi setiap pekerjaan di $m$ mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor kemiringan $S_j$ bagi setiap pekerjaan di $m$ mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot simetris $w_i = 2i - m - 1$ yang negatif di mesin awal dan positif di mesin akhir. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks Palmer memberi nilai tinggi kepada pekerjaan yang waktunya cenderung membesar dari mesin awal ke mesin akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_j = \sum_{i=1}^{m} (2i - m - 1)\, p_{j,i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $m=4$, vektor bobotnya adalah $(-3, -1, +1, +3)$. Skor Palmer kasus utama: {'J1': -4, 'J2': 12, 'J3': -3, 'J4': 0, 'J5': -2}. <strong>Latihan:</strong> Tuliskan vektor bobot $(2i-m-1)$ untuk $m=3$ dan $m=5$ mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat dihitung langsung di selembar kertas dalam hitungan menit.</p>
  <h4>Keterkaitan</h4>
  <p>Generalisasi alami dari selisih $p_2 - p_1$ pada Buku 27 Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda bobot sehingga pekerjaan berat di awal justru mendapat skor tertinggi.</p>
  </details>

  <details>
  <summary><h3>B. Pengurutan dan evaluasi makespan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pengurutan dan evaluasi makespan pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengurutkan pekerjaan menurut $S_j$ menurun lalu mengevaluasi makespan sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan pekerjaan menurut $S_j$ menurun lalu mengevaluasi makespan sejati.</p>
  <h4>Poin bahasan</h4>
  <p>Pekerjaan dengan $S_j$ terbesar ditaruh paling depan. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip dasarnya sama dengan aturan Johnson: pekerjaan cepat-awal/lambat-akhir ditempatkan di awal agar mesin hilir cepat bekerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{[1]} \ge S_{[2]} \ge \dots \ge S_{[n]}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Mengurutkan skor Palmer secara menurun menghasilkan urutan <code>J2-J4-J5-J3-J1</code> dengan makespan $C_{\max}=40$ jam (hemat 1 jam vs FCFS). <strong>Latihan:</strong> Periksa apakah ada dua pekerjaan yang memiliki skor $S_j$ sama (seri).</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat cepat ($O(nm + n \log n)$) namun belum sekuat CDS atau NEH.</p>
  <h4>Keterkaitan</h4>
  <p>Dapat digunakan sebagai solusi awal untuk perbaikan lokal di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa skor Palmer tinggi tidak boleh langsung dipakai menggantikan evaluasi <code>eval_fm</code>.</p>
  </details>

  <details>
  <summary><h3>C. Keunggulan dan kelemahan Palmer</h3></summary>
  <p><strong>Catatan:</strong> Subbab Keunggulan dan kelemahan Palmer pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menilai kapan indeks kemiringan efektif dan kapan ia melewatkan struktur <em>bottleneck</em> tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kapan indeks kemiringan efektif dan kapan ia melewatkan struktur <em>bottleneck</em> tengah.</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan: satu lintasan hitung, super cepat; kelemahan: mesin tengah berbobot mendekati nol. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada jumlah mesin ganjil, bobot mesin tengah $(m+1)/2$ tepat bernilai <strong>nol</strong>, sehingga Palmer buta terhadap kemacetan di tengah lini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>m \text{ ganjil},\; i = \frac{m+1}{2} \implies w_i = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $m=5$, bobotnya $(-4, -2, 0, +2, +4)$; durasi sebesar apa pun pada $M_3$ sama sekali tidak memengaruhi skor Palmer! <strong>Latihan:</strong> Berikan contoh kasus di mana dua pekerjaan punya skor Palmer sama padahal $p_3$ berbeda drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbaikan bobot non-linear dibahas di literatur Gupta (1971) & Hundal–Rajgopal (1988).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa CDS (Bab 5) sering mengungguli Palmer.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan Palmer murni ketika mesin tengah merupakan <em>bottleneck</em> utama.</p>
  </details>

  <details>
  <summary><h3>D. Kompleksitas komputasi linear-log</h3></summary>
  <p><strong>Catatan:</strong> Subbab Kompleksitas komputasi linear-log pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung biaya komputasi Palmer untuk instans berukuran sangat besar ($n=1.000$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya komputasi Palmer untuk instans berukuran sangat besar ($n=1.000$).</p>
  <h4>Poin bahasan</h4>
  <p>Total operasi $O(nm + n \log n)$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor dihitung sekali per pekerjaan dalam waktu $O(nm)$, lalu diurutkan sekali dalam $O(n \log n)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_{\text{Palmer}} = O(nm + n \log n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=1.000$ dan $m=20$, Palmer hanya melakukan 20.000 perkalian dan satu kali <em>sort</em>—selesai dalam hitungan milidetik. <strong>Latihan:</strong> Bandingkan kecepatan tersebut dengan waktu evaluasi CDS yang memanggil Johnson $m-1$ kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Ideal untuk penyaringan awal <em>real-time</em> berskala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding kecepatan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan ulang matriks di dalam loop mesin sehingga kompleksitas membengkak.</p>
  </details>

  <details>
  <summary><h3>E. Contoh pembanding variasi bobot</h3></summary>
  <p><strong>Catatan:</strong> Subbab Contoh pembanding variasi bobot pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: membandingkan hasil Palmer asli terhadap bobot simetris saat $m$ bernilai genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil Palmer asli terhadap bobot simetris saat $m$ bernilai genap.</p>
  <h4>Poin bahasan</h4>
  <p>Uji perubahan skor jika semua bobot dikalikan konstanta positif (urutan tetap sama). Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan seluruh bobot Palmer dengan konstanta positif tidak mengubah peringkat relatif pekerjaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Urutan}(\alpha S_j) = \text{Urutan}(S_j) \quad (\alpha \gt 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $m=4$, membagi vektor $(-3,-1,1,3)$ dengan 2 menghasilkan $(-1,5; -0,5; +0,5; +1,5)$ dan urutan <code>{'-'.join(seq_palmer)}</code> tetap identik. <strong>Latihan:</strong> Verifikasi sifat invarian skala tersebut untuk $J_1$ dan $J_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memudahkan pemahaman rumus Palmer versi literatur berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan Palmer sebelum beralih ke CDS di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perbedaan skala konstanta mengubah peringkat urutan optimal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Algoritma Campbell–Dudek–Smith (CDS, 1970)</h2></summary>
<p><strong>Catatan:</strong> Memperluas aturan Johnson menjadi $m-1$ masalah dua mesin maya dan memilih urutan terbaik.</p>

  <details>
  <summary><h3>A. Gagasan agregasi $m-1$ tahap</h3></summary>
  <p><strong>Catatan:</strong> Subbab Gagasan agregasi $m-1$ tahap pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami bagaimana CDS membentuk $m-1$ pasangan mesin maya $(T_{j,1}^{(z)}, T_{j,2}^{(z)})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana CDS membentuk $m-1$ pasangan mesin maya $(T_{j,1}^{(z)}, T_{j,2}^{(z)})$.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap $z=1..m-1$: gabungkan $z$ mesin pertama vs $z$ mesin terakhir. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CDS mengadaptasi aturan Johnson (1954) ke $m$ mesin dengan menyusun $m-1$ masalah dua mesin bantu lalu mengambil urutan dengan makespan asli terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_{j,1}^{(z)} = \sum_{i=1}^{z} p_{j,i}, \qquad T_{j,2}^{(z)} = \sum_{i=m+1-z}^{m} p_{j,i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $m=4$ mesin, CDS membentuk 3 masalah bantu: $z=1$ $(M_1 \text{ vs } M_4)$, $z=2$ $(M_1+M_2 \text{ vs } M_3+M_4)$, dan $z=3$ $(M_1+M_2+M_3 \text{ vs } M_2+M_3+M_4)$. <strong>Latihan:</strong> Tuliskan pasangan agregasi untuk $m=5$ mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap masalah bantu diselesaikan secara eksak oleh aturan Johnson (Buku 27).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan perluasan langsung konsep mesin maya $(G,H)$ pada Buku 27 Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan tahap $z=m-1$ dan melewatkan tahap $z=1..m-2$.</p>
  </details>

  <details>
  <summary><h3>B. Eksekusi tahap $z=1, 2, 3$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Eksekusi tahap $z=1, 2, 3$ pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menjalankan ketiga submasalah Johnson pada kasus 4 mesin dan mencatat makespan aslinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan ketiga submasalah Johnson pada kasus 4 mesin dan mencatat makespan aslinya.</p>
  <h4>Poin bahasan</h4>
  <p>Wajib mengevaluasi ulang tiap urutan $\pi^{(z)}$ pada keempat mesin asli. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai makespan mesin maya tidak dapat dibandingkan lintas tahap karena jumlah mesin yang dijumlahkan berbeda di tiap $z$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi_{\text{CDS}} = \arg\min_{z=1..m-1} C_{\max}\big(\pi^{(z)};\; P_{\text{asli}}\big).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hasil 3 tahap CDS pada kasus 4 mesin: $z=1 \to$ <code>J2-J4-J3-J5-J1</code> ($C_{\max}=40$), $z=2 \to$ <code>J2-J1-J5-J3-J4</code> ($C_{\max}=41$), $z=3 \to$ <code>J2-J4-J5-J1-J3</code> ($C_{\max}=43$). <strong>Latihan:</strong> Pilih tahap pemenang terbaik.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat mudah dijalankan dalam spreadsheet maupun Python.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin hasil CDS selalu tidak lebih buruk daripada aturan Johnson ujung-ke-ujung ($z=1$).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan makespan dari mesin maya antar-tahap $z$ alih-alih mengevaluasi pada $m$ mesin asli.</p>
  </details>

  <details>
  <summary><h3>C. Memilih jadwal pemenang CDS</h3></summary>
  <p><strong>Catatan:</strong> Subbab Memilih jadwal pemenang CDS pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menentukan urutan final serta mencatat tahap $z^*$ yang menghasilkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan urutan final serta mencatat tahap $z^*$ yang menghasilkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Pengambilan minimum dari $m-1$ kandidat; penanganan seri menggunakan $\bar{F}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CDS mengembalikan urutan dengan makespan asli terkecil di antara seluruh $m-1$ kandidat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}^{\text{CDS}} = \min_{z=1..m-1} C_{\max}^{(z)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pemenang CDS adalah tahap $z=1$ dengan urutan <code>J2-J4-J3-J5-J1</code> dan makespan $C_{\max}=40$ jam (selisih 2 jam dari optimum 38). <strong>Latihan:</strong> Bandingkan hasil CDS ini terhadap Palmer (40) dan FCFS (41).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $m=2$, CDS otomatis tereduksi tepat menjadi aturan Johnson optimal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi solusi awal unggulan sebelum perbaikan <em>insertion</em>/<em>swap</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tahap $z=m-1$ selalu menjadi pemenang pada setiap data.</p>
  </details>

  <details>
  <summary><h3>D. Kompleksitas waktu CDS</h3></summary>
  <p><strong>Catatan:</strong> Subbab Kompleksitas waktu CDS pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung biaya eksekusi algoritma CDS terhadap jumlah pekerjaan $n$ dan mesin $m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya eksekusi algoritma CDS terhadap jumlah pekerjaan $n$ dan mesin $m$.</p>
  <h4>Poin bahasan</h4>
  <p>Memanggil Johnson ($O(n \log n)$) dan evaluasi ($O(nm)$) sebanyak $m-1$ kali. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kompleksitas CDS adalah polinomial rendah sehingga sanggup menyelesaikan ratusan pekerjaan sekejap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_{\text{CDS}} = O\big(m(n \log n + nm)\big).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $n=100$ pekerjaan dan $m=10$ mesin, CDS hanya menghasilkan 9 kandidat urutan lalu memilih yang terbaik dalam waktu di bawah 5 milidetik. <strong>Latihan:</strong> Bandingkan jumlah evaluasi kandidat CDS (9) terhadap jumlah permutasi $100!$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tepat di tengah antara kecepatan Palmer dan akurasi NEH.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan utama terhadap NEH di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang jumlah total semua mesin dari nol alih-alih memakai <em>prefix sum</em>.</p>
  </details>

  <details>
  <summary><h3>E. Kapan CDS lebih kuat dari Palmer</h3></summary>
  <p><strong>Catatan:</strong> Subbab Kapan CDS lebih kuat dari Palmer pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menjelaskan mengapa CDS berhasil menangkap pengaruh mesin tengah pada kasus tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa CDS berhasil menangkap pengaruh mesin tengah pada kasus tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tahap tengah $z \approx m/2$, semua mesin ikut teragregasi merata tanpa bobot nol. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena mengevaluasi $m-1$ sudut pandang sekaligus, CDS tidak buta terhadap <em>bottleneck</em> di tengah seperti Palmer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{CDS selalu menguji } m-1 \text{ profil agregasi berbeda.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $M_2$ atau $M_3$ memiliki beban tinggi, tahap $z=2$ dan $z=3$ pada CDS langsung menyerap informasi tersebut ke mesin maya. <strong>Latihan:</strong> Jelaskan satu kelemahan CDS ketika terdapat satu mesin tunggal super lambat di tengah lini.</p>
  <h4>Batas Cakupan</h4>
  <p>Acuan praktis pemilihan heuristik bagi lini produksi 3–10 mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke heuristik konstruktif terkuat: NEH pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti hanya pada tahap $z=1$ saat sebenarnya ada 4 atau 5 mesin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Algoritma Nawaz–Enscore–Ham (NEH, 1983)</h2></summary>
<p><strong>Catatan:</strong> Heuristik konstruktif klasik paling akurat untuk <em>permutation flow shop</em> dengan penyisipan bertahap.</p>

  <details>
  <summary><h3>A. Tahap 1: pengurutan prioritas beban</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tahap 1: pengurutan prioritas beban pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung total waktu proses tiap pekerjaan $T_j$ dan mengurutkannya menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total waktu proses tiap pekerjaan $T_j$ dan mengurutkannya menurun.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi dasar NEH: pekerjaan berbeban terbesar diprioritaskan agar tidak merusak ujung jadwal. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama NEH membentuk daftar prioritas dengan mengurutkan $T_j = \sum_{i=1}^m p_{j,i}$ dari terbesar ke terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_{\pi_1} \ge T_{\pi_2} \ge \dots \ge T_{\pi_n}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Total waktu proses kasus utama: {'J1': 18, 'J2': 18, 'J3': 21, 'J4': 20, 'J5': 20}. Urutan prioritas awal NEH adalah <code>J3-J4-J5-J1-J2</code>. <strong>Latihan:</strong> Verifikasi penjumlahan $T_j$ untuk pekerjaan <code>J1</code> dan <code>J3</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Identik dengan urutan LPT-Total dari Bab 3.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan masukan penyisipan bertahap pada subbab 6.B–6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan urutan menaik (SPT) pada tahap 1 sehingga pekerjaan berat menumpuk di akhir.</p>
  </details>

  <details>
  <summary><h3>B. Tahap 2: pasangan terbaik pertama</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tahap 2: pasangan terbaik pertama pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: membandingkan kedua urutan dua pekerjaan teratas lalu memilih makespan parsial terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua urutan dua pekerjaan teratas lalu memilih makespan parsial terkecil.</p>
  <h4>Poin bahasan</h4>
  <p>Uji $(j_1, j_2)$ vs $(j_2, j_1)$; kunci urutan pemenang sebagai jadwal parsial awal. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pekerjaan terberat ditempatkan lebih dulu agar posisi relatifnya menjadi fondasi paling efisien bagi pekerjaan selanjutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi_{\text{parsial}} = \arg\min\{ C_{\max}(j_1, j_2),\; C_{\max}(j_2, j_1) \}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dua pekerjaan terberat adalah <code>J3</code> dan <code>J4</code>. Evaluasi kedua urutan parsial menentukan pasangan terbaik yang dikunci untuk langkah 3. <strong>Latihan:</strong> Hitung manual makespan kedua pasangan tersebut pada 4 mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya ada 2 kandidat pada langkah $k=2$.</p>
  <h4>Keterkaitan</h4>
  <p>Pondasi iterasi $k=3..n$ pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pengurutan ulang dari nol saat pekerjaan ke-3 tiba alih-alih mempertahankan posisi relatif.</p>
  </details>

  <details>
  <summary><h3>C. Tahap 3: penyisipan terbaik $k=3..n$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tahap 3: penyisipan terbaik $k=3..n$ pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menyisipkan pekerjaan ke-$k$ ke seluruh $k$ celah posisi yang tersedia tanpa mengubah urutan relatif pekerjaan sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisipkan pekerjaan ke-$k$ ke seluruh $k$ celah posisi yang tersedia tanpa mengubah urutan relatif pekerjaan sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk $k=3$: coba posisi 1, 2, 3; pilih $C_{\max}$ parsial terkecil; ulangi hingga $k=n$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inti keunggulan NEH adalah penyisipan selektif (<em>best insertion</em>) yang mengevaluasi $k$ posisi pada langkah ke-$k$ dan langsung memilih penempatan terbaik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Jumlah jadwal parsial dievaluasi} = \sum_{k=2}^{n} k = \frac{n(n+1)}{2} - 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=5$ pekerjaan, NEH hanya mengevaluasi $2+3+4+5 = 14$ jadwal parsial (dibanding $5!=120$ permutasi penuh) dan menghasilkan urutan <code>J2-J5-J4-J3-J1</code> dengan makespan $C_{\max}=38$ jam! <strong>Latihan:</strong> Hitung jumlah jadwal parsial yang dievaluasi NEH untuk $n=10$ dan $n=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Total evaluasi hanya $O(n^2)$ jadwal parsial (percepatan Taillard mencapai $O(n^2 m)$).</p>
  <h4>Keterkaitan</h4>
  <p>Secara konsisten mengungguli Palmer dan CDS pada mayoritas benchmark Taillard.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser urutan relatif pekerjaan lama ketika menyisipkan pekerjaan baru.</p>
  </details>

  <details>
  <summary><h3>D. Aturan pemecah seri pada NEH</h3></summary>
  <p><strong>Catatan:</strong> Subbab Aturan pemecah seri pada NEH pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menangani kasus dua posisi penyisipan yang menghasilkan makespan parsial sama persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kasus dua posisi penyisipan yang menghasilkan makespan parsial sama persis.</p>
  <h4>Poin bahasan</h4>
  <p>Opsi umum: ambil posisi paling kiri, paling kanan, atau pilih <em>mean flow time</em> / <em>idle time</em> terkecil. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan <em>tie-breaking</em> yang baik (mis. NEHKK1 atau minimasi <em>idle time</em>) meningkatkan kualitas akhir jadwal tanpa menambah kompleksitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Jika } C_{\max}(p_1) = C_{\max}(p_2): \text{ pilih yang memiliki idle time mesin akhir terkecil}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Saat menyisipkan pekerjaan ke posisi 1 dan 3 sama-sama memberi makespan parsial 25, memilih posisi yang menyisakan <em>idle time</em> terkecil di $M_4$ memberi ruang lebih baik untuk pekerjaan berikutnya. <strong>Latihan:</strong> Jelaskan perbedaan hasil bila <em>tie-breaker</em> selalu memilih posisi pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Inovasi <em>tie-breaking</em> menjadi topik penelitian lanjutan PFSP hingga kini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya pemahaman variasi modern NEH tanpa mengubah algoritma inti.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan seri dan tidak mendokumentasikan aturan pemilihannya.</p>
  </details>

  <details>
  <summary><h3>E. Efisiensi evaluasi NEH</h3></summary>
  <p><strong>Catatan:</strong> Subbab Efisiensi evaluasi NEH pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: membandingkan pertumbuhan jumlah evaluasi NEH $\frac{n(n+1)}{2}-1$ terhadap faktorial $n!$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pertumbuhan jumlah evaluasi NEH $\frac{n(n+1)}{2}-1$ terhadap faktorial $n!$.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan $n=5, 10, 20$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertumbuhan kuadratik NEH membuat masalah ratusan pekerjaan dapat dipecahkan sangat cepat dengan kualitas sangat tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n=10: 54 \text{ evaluasi vs } 3.628.800; \quad n=20: 209 \text{ evaluasi vs } 2,43\times 10^{18}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=10$, NEH cukup memeriksa 54 jadwal parsial; untuk $n=20$, cukup 209 jadwal parsial! <strong>Latihan:</strong> Berapa banyak jadwal parsial yang dievaluasi NEH untuk $n=50$?</p>
  <h4>Batas Cakupan</h4>
  <p>Percepatan Taillard (1990) memangkas biaya evaluasi tiap posisi menjadi $O(m)$ sehingga total tetap $O(n^2 m)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi algoritma utama pilihan dalam studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengimplementasikan evaluasi penuh berulang tanpa caching saat $n$ mencapai ribuan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Perbandingan Palmer, CDS, NEH, dan Eksak</h2></summary>
<p><strong>Catatan:</strong> Membandingkan akurasi, waktu hitung, dan karakter ketiga heuristik pada satu data yang sama.</p>

  <details>
  <summary><h3>A. Tabel skor empat metode</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tabel skor empat metode pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menyajikan hasil FCFS, Palmer, CDS, NEH, dan Eksak secara berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan hasil FCFS, Palmer, CDS, NEH, dan Eksak secara berdampingan.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: metode, urutan, $C_{\max}$, <em>gap</em> ke optimum, <em>gap</em> ke $LB$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan langsung pada instans identik memperlihatkan keunggulan relatif masing-masing metode secara objektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{{Gap}}_{\text{{opt}}}(\%) = \frac{C_{\max}^H - C_{\max}^<em>}{C_{\max}^</em>} \times 100\%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 4 mesin 5 pekerjaan: FCFS=41, Palmer=40, CDS=40, NEH=38, Eksak=38, dan $LB=38$. <strong>Latihan:</strong> Urutkan keempat metode tersebut dari makespan terkecil hingga terbesar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada satu instans kecil, dua metode bisa kebetulan seri; uji banyak instans untuk tren statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti laporan komparatif Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan umum hanya dari satu instans berukuran kecil.</p>
  </details>

  <details>
  <summary><h3>B. Analisis akurasi vs kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Analisis akurasi vs kecepatan pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memetakan <em>trade-off</em> waktu komputasi terhadap kedekatan optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan <em>trade-off</em> waktu komputasi terhadap kedekatan optimum.</p>
  <h4>Poin bahasan</h4>
  <p>Palmer (tercepat) $\to$ CDS (menengah) $\to$ NEH (paling akurat). Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada heuristik konstruktif tunggal yang selalu terbaik pada setiap instans, namun NEH unggul secara rata-rata pada studi benchmark luas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Kecepatan: Palmer} \gt \text{CDS} \gt \text{NEH}; \quad \text{Akurasi umum: NEH} \gtrsim \text{CDS} \gtrsim \text{Palmer}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Menjalankan ketiganya sekaligus (Palmer + CDS + NEH) lalu mengambil <code>min</code> adalah strategi praktis yang hampir gratis secara waktu komputasi! <strong>Latihan:</strong> Jelaskan mengapa mengambil hasil terbaik dari ketiga heuristik selalu lebih aman daripada memilih satu saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi portofolio heuristik standar pada perangkat lunak penjadwalan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah langsung ke tahap penyempurnaan pencarian lokal di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang waktu memilih satu heuristik padahal ketiga metode selesai dalam milidetik.</p>
  </details>

  <details>
  <summary><h3>C. Uji multi-instans sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab Uji multi-instans sederhana pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: merancang protokol uji dengan 10–30 dataset acak untuk menilai konsistensi algoritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang protokol uji dengan 10–30 dataset acak untuk menilai konsistensi algoritma.</p>
  <h4>Poin bahasan</h4>
  <p>Metrik rata-rata <em>gap</em>, <em>gap</em> maksimum, dan frekuensi menang. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian rata-rata di banyak dataset menghilangkan faktor keberuntungan pada satu kasus tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\overline{\text{{Gap}}} = \frac{1}{R} \sum_{r=1}^{R} \text{{Gap}}_r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada pengujian 20 dataset acak berukuran $10\times 5$, kita dapat mencatat persentase berapa kali NEH mengalahkan CDS dan berapa rata-rata selisihnya terhadap $LB$. <strong>Latihan:</strong> Usulkan rentang distribusi seragam waktu proses untuk simulasi uji mandiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Benchmark akademik klasik yang sering dipakai adalah Taillard (1993).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga rigor evaluasi algoritmik.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil terbaik saja tanpa menampilkan rata-rata dan kasus terburuk.</p>
  </details>

  <details>
  <summary><h3>D. Menilai jarak terhadap batas bawah $LB$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menilai jarak terhadap batas bawah $LB$ pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menginterpretasi kasus ketika <em>gap</em> ke $LB$ tampak masih besar meski jadwal sudah optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasi kasus ketika <em>gap</em> ke $LB$ tampak masih besar meski jadwal sudah optimal.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor kelonggaran intrinsik (<em>integrality/combinatorial gap</em>) pada batas bawah. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahkan optimum eksak $C_{\max}^*$ pada PFSP jarang tepat sama dengan $LB$, sehingga selisih kecil terhadap $LB$ tidak otomatis berarti heuristik buruk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}^* - LB \ge 0 \quad (\text{sering } \gt 0 \text{ untuk } m \ge 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus utama kita, batas bawah $LB=38$ jam sedangkan optimum eksak dari 120 permutasi adalah 38 jam (selisih intrinsik 0 jam!). <strong>Latihan:</strong> Jelaskan mengapa selisih terhadap $LB$ tetap berguna walau tidak selalu nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah kesalahan menuduh algoritma kurang akurat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke subbab 1.E dan 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar jadwal dengan makespan tepat sama dengan $LB$ padahal tidak mungkin secara fisik.</p>
  </details>

  <details>
  <summary><h3>E. Rekomendasi strategi portofolio</h3></summary>
  <p><strong>Catatan:</strong> Subbab Rekomendasi strategi portofolio pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menyusun prosedur praktis 3-tahap untuk produksi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun prosedur praktis 3-tahap untuk produksi nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Jalankan Palmer + CDS + NEH $\to$ ambil terbaik $\to$ perbaiki dengan <em>local search</em>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan beberapa heuristik cepat lalu menyempurnakan pemenangnya dengan pencarian lokal memberikan hasil sangat kokoh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi_{\text{awal}} = \arg\min \{ \text{Palmer}, \text{CDS}, \text{NEH} \}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Mengambil terbaik dari Palmer (40), CDS (40), dan NEH (38) langsung mengunci jadwal awal terbaik sebelum iterasi perbaikan Bab 8. <strong>Latihan:</strong> Tambahkan satu langkah uji apakah urutan <em>FCFS</em> kebetulan menang pada kasus ekstrem.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar industri untuk jadwal <em>batch</em> harian.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi mulus ke topik pencarian lokal di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jadwal acak sebagai titik awal pencarian lokal ketika NEH tersedia gratis.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan perbandingan kompleksitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab Ringkasan perbandingan kompleksitas pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: merangkum notasi Big-O waktu dan ruang bagi Palmer, CDS, NEH, dan <em>brute force</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum notasi Big-O waktu dan ruang bagi Palmer, CDS, NEH, dan <em>brute force</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel notasi asimtotik lengkap. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan kompleksitas memudahkan estimasi skalabilitas saat jumlah pesanan pabrik melonjak sepuluh kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Palmer: } O(nm + n\log n);\; \text{CDS: } O(nm^2 + mn\log n);\; \text{NEH: } O(n^3 m) \text{ naif / } O(n^2 m) \text{ Taillard}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $n$ naik 2 kali lipat, waktu Palmer hampir naik 2 kali lipat sedangkan NEH naif naik sekitar 8 kali lipat (atau 4 kali lipat dengan percepatan Taillard). <strong>Latihan:</strong> Perkirakan rasio kenaikan waktu CDS saat $m$ naik dari 4 menjadi 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Acuan cepat sebelum membangun modul kode di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok konstruktif sebelum masuk blok perbaikan iteratif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kompleksitas Big-O menggantikan pengukuran waktu nyata untuk $n$ kecil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pencarian Lokal (Local Search)</h2></summary>
<p><strong>Catatan:</strong> Memperbaiki hasil heuristik konstruktif menggunakan lingkungan <em>swap</em> dan <em>insertion</em>.</p>

  <details>
  <summary><h3>A. Operator tukar (<em>adjacent & general swap</em>)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Operator tukar (<em>adjacent & general swap</em>) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menukar posisi dua pekerjaan dalam jadwal untuk mencari penurunan makespan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menukar posisi dua pekerjaan dalam jadwal untuk mencari penurunan makespan.</p>
  <h4>Poin bahasan</h4>
  <p>Adjacent swap ($n-1$ tetangga) vs general swap ($\binom{n}{2}$ tetangga). Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator <em>swap</em> menguji pertukaran sepasang pekerjaan dan menerima perubahan segera bila makespan turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|N_{\text{swap}}(n)| = \frac{n(n-1)}{2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=5$ pekerjaan, terdapat $5(4)/2 = 10$ pasangan <em>swap</em> yang dapat diuji dalam satu lintasan. <strong>Latihan:</strong> Hitung jumlah tetangga <em>swap</em> untuk $n=10$ dan $n=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian lokal berhenti pada <em>local optimum</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Kombinasi <em>swap</em> dan <em>insertion</em> menjadi inti metaheuristik modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbolehkan pertukaran tanpa menyimpan jadwal terbaik sementara (<em>incumbent</em>).</p>
  </details>

  <details>
  <summary><h3>B. Operator sisip (<em>insertion move</em>)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Operator sisip (<em>insertion move</em>) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengangkat satu pekerjaan dan menyisipkannya ke posisi lain yang memberi makespan lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengangkat satu pekerjaan dan menyisipkannya ke posisi lain yang memberi makespan lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Umumnya lebih efektif daripada <em>swap</em> untuk PFSP; $(n-1)^2$ tetangga. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator <em>insertion</em> memindahkan satu elemen secara bebas sehingga dapat menggeser sekumpulan pekerjaan lain satu posisi sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>|N_{\text{insert}}(n)| = (n-1)^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada $n=5$, terdapat $4^2 = 16$ kandidat perpindahan <em>insertion</em> (mengambil 1 dari 5 pekerjaan lalu menaruhnya di 4 posisi baru). <strong>Latihan:</strong> Mengapa jumlahnya $(n-1)^2$ bukan $n(n-1)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Perbaikan lokal <em>insertion</em> adalah operator standar pada algoritma <em>Iterated Greedy</em> (Ruiz & Stützle).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi algoritma NEH pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kembali pekerjaan ke posisi asalnya lalu menghitungnya sebagai tetangga baru.</p>
  </details>

  <details>
  <summary><h3>C. First improvement vs best improvement</h3></summary>
  <p><strong>Catatan:</strong> Subbab First improvement vs best improvement pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: membedakan strategi menerima perbaikan pertama dibanding mengevaluasi seluruh tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan strategi menerima perbaikan pertama dibanding mengevaluasi seluruh tetangga.</p>
  <h4>Poin bahasan</h4>
  <p><em>First improvement</em> lebih cepat per langkah; <em>best improvement</em> mengambil penurunan terbesar. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi <em>first improvement</em> langsung berpindah begitu menemukan satu tetangga lebih baik, sedangkan <em>best improvement</em> memeriksa seluruh lingkungan sebelum berpindah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Berhenti saat } \forall \pi' \in N(\pi): C_{\max}(\pi') \ge C_{\max}(\pi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika dari 16 kandidat <em>insertion</em> kandidat ke-3 sudah memangkas makespan 2 jam, <em>first improvement</em> langsung menerimanya tanpa mengecek sisa 13 kandidat. <strong>Latihan:</strong> Kapan <em>best improvement</em> lebih disukai meski lebih lambat?</p>
  <h4>Batas Cakupan</h4>
  <p>Keduanya tetap dijamin konvergen ke minimum lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga waktu eksekusi terkendali saat $n$ besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan kondisi berhenti sehingga program terus berputar tanpa kemajuan.</p>
  </details>

  <details>
  <summary><h3>D. Masalah optimum lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab Masalah optimum lokal pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menjelaskan mengapa <em>local search</em> biasa dapat terjebak dan cara keluar darinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa <em>local search</em> biasa dapat terjebak dan cara keluar darinya.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep lembah lokal vs lembah global; pengenalan <em>multi-start</em> dan <em>perturbation</em>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal disebut minimum lokal apabila tidak ada satu pun tetangga tunggal yang memiliki makespan lebih kecil, meskipun ada jadwal lebih baik yang berjarak beberapa langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi_{\text{lokal}} \text{ optimal di } N(\pi), \text{ namun } C_{\max}(\pi_{\text{lokal}}) \gt C_{\max}^*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila butuh menukar 2 pasangan sekaligus untuk mencapai optimum, <em>swap</em> tunggal tidak akan menemukannya dari posisi itu. <strong>Latihan:</strong> Berikan satu ide sederhana untuk melompat keluar dari optimum lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar ringan menuju metaheuristik tanpa membahas seluruh detail GA/SA/TS.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan singkat dalam <em>multi-start</em> di subbab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim hasil pencarian lokal sebagai optimum global sejati.</p>
  </details>

  <details>
  <summary><h3>E. Gagasan Iterated Greedy ringkas</h3></summary>
  <p><strong>Catatan:</strong> Subbab Gagasan Iterated Greedy ringkas pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengenal pola <em>destroy–reconstruct–local search</em> yang sangat populer untuk PFSP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal pola <em>destroy–reconstruct–local search</em> yang sangat populer untuk PFSP.</p>
  <h4>Poin bahasan</h4>
  <p>Buang $d$ pekerjaan acak $\to$ sisip ulang gaya NEH $\to$ jalankan <em>local search</em>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Iterated Greedy</em> (IG) merupakan salah satu algoritma terbaik untuk PFSP karena hanya menggunakan sedikit parameter dan sangat mudah diimplementasikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Siklus IG: destruksi } (d) \to \text{rekonstruksi (NEH)} \to \text{perbaikan lokal}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan $d=2$ pada 5 pekerjaan, buang 2 pekerjaan acak, sisipkan kembali satu per satu ke posisi terbaik, lalu terima bila makespan membaik atau sama. <strong>Latihan:</strong> Mengapa IG jauh lebih sederhana dibanding Algoritma Genetika?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengayaan lanjutan di luar fokus inti Palmer/CDS/NEH.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 28 dengan literatur mutakhir PFSP.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel $d$ terlalu besar (seperti $d=n$) yang membuat IG sekadar <em>restart</em> acak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Diagram Gantt Multimesin</h2></summary>
<p><strong>Catatan:</strong> Membangun dan membaca diagram Gantt $m$ baris untuk memverifikasi kelayakan jadwal dan melihat <em>bottleneck</em>.</p>

  <details>
  <summary><h3>A. Menyusun $m$ baris sumbu waktu</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menyusun $m$ baris sumbu waktu pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menggambar baris $M_1, M_2, \dots, M_m$ dengan skala horizontal seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar baris $M_1, M_2, \dots, M_m$ dengan skala horizontal seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Warna atau label berbeda per pekerjaan untuk pelacakan lintas mesin. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Gantt multimesin memetakan secara visual perjalanan setiap pekerjaan menuruni seluruh stasiun dari $M_1$ ke $M_m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Baris } i=1..m; \quad \text{batang } (i, j) = [S_{i,j}, C_{i,j}].</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 4 mesin 5 pekerjaan, siapkan 4 baris sejajar dari jam 0 sampai jam 35 dengan label <code>J1</code>–<code>J5</code> pada tiap batang. <strong>Latihan:</strong> Jelaskan mengapa warna konsisten per pekerjaan jauh lebih mudah dibaca daripada warna per mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib dipakai untuk audit visual jadwal final sebelum rilis ke produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan langsung dari Gantt dua baris di Buku 27 Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sumbu waktu berbeda untuk mesin 1 dan mesin 4.</p>
  </details>

  <details>
  <summary><h3>B. Melacak jalur kritis multimesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Melacak jalur kritis multimesin pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menelusuri rantai operasi tanpa jeda dari sudut kiri atas $(M_1, t=0)$ ke sudut kanan bawah $(M_m, C_{\max})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri rantai operasi tanpa jeda dari sudut kiri atas $(M_1, t=0)$ ke sudut kanan bawah $(M_m, C_{\max})$.</p>
  <h4>Poin bahasan</h4>
  <p>Pindah vertikal (pindah mesin) saat $C_{i-1,k} \ge C_{i,k-1}$; pindah horizontal saat $C_{i,k-1} \gt C_{i-1,k}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur kritis menunjukkan operasi mana yang tidak memiliki kelonggaran sama sekali sehingga menentukan panjang makespan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Tandai dari } (m,n) \text{ mundur: pilih sumber } \max(C_{i-1,k}, C_{i,k-1}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Mulai dari akhir pekerjaan terakhir di $M_4$, mundur ke kiri (mesin 4) atau ke atas (mesin 3) sesuai mana yang menjadi penentu <code>max</code> saat menghitung $S_{i,k}$. <strong>Latihan:</strong> Sebutkan implikasi manajerial dari operasi yang <em>tidak</em> berada di jalur kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Identik dengan penelusuran mundur jalur terpanjang pada DAG (Buku 26).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar prioritas pengawasan di lantai produksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai semua operasi pada mesin terberat sebagai kritis tanpa mengecek rantai waktu.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali pola tangga awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mengenali pola tangga awal pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami <em>front delay</em> berjenjang yang tak terhindarkan saat batch dimulai dari kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami <em>front delay</em> berjenjang yang tak terhindarkan saat batch dimulai dari kosong.</p>
  <h4>Poin bahasan</h4>
  <p>Jeda minimum masuk ke $M_m$ minimal $\min_j \sum_{i=1}^{m-1} p_{j,i}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk tangga kosong di sudut kiri bawah Gantt terjadi karena mesin akhir wajib menunggu pekerjaan pertama menyelesaikan semua mesin sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{m,[1]} = \sum_{i=1}^{m-1} p_{[1], i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika <code>J2</code> ditaruh pertama pada 4 mesin $(2,6,3,7)$, maka $M_4$ tidak mungkin mulai sebelum jam $2+6+3 = 11$! <strong>Latihan:</strong> Cari pekerjaan mana dari {jobs_m4} yang memberi waktu mulai $M_4$ paling dini.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara visual mengapa pekerjaan berdurasi awal pendek sangat bagus untuk pembuka.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi di balik bagian kiri aturan Johnson dan CDS.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghilangkan tangga awal secara fisik tanpa mengizinkan <em>lot streaming</em>.</p>
  </details>

  <details>
  <summary><h3>D. Mendeteksi rongga kosong internal</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mendeteksi rongga kosong internal pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: membedakan jeda di tengah produksi yang bisa diperbaiki oleh pengurutan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jeda di tengah produksi yang bisa diperbaiki oleh pengurutan ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Rongga kosong (<em>internal idle</em>) adalah target utama pemangkasan heuristik. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari tangga awal, rongga kosong di tengah baris mesin $M_m$ menandakan ketidakcocokan ritme antar-pekerjaan yang dapat dipersempit lewat urutan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_{i,k} = \max(0,\; C_{i-1,k} - C_{i,k-1}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Membandingkan Gantt FCFS terhadap NEH biasanya memperlihatkan penyusutan rongga putih di tengah baris $M_3$ dan $M_4$. <strong>Latihan:</strong> Hitung total rongga internal pada $M_4$ di jadwal akhir studi kasus Bab 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi umpan balik visual untuk perbaikan jadwal manual.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel metrik Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang putih di akhir baris mesin adalah kesalahan jadwal.</p>
  </details>

  <details>
  <summary><h3>E. Validasi visual presedensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab Validasi visual presedensi pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memastikan tidak ada satu pun batang pekerjaan yang tumpang tindih atau mulai terlalu dini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada satu pun batang pekerjaan yang tumpang tindih atau mulai terlalu dini.</p>
  <h4>Poin bahasan</h4>
  <p>Cek horizontal (tidak tumpang tindih dalam 1 mesin) dan vertikal (selesai mesin atas $\le$ mulai mesin bawah). Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan dua arah ini menjamin 100% kelayakan fisik jadwal di lantai pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\forall i,k: S_{i,k} \ge C_{i-1,k} \;\land\; S_{i,k} \ge C_{i,k-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila batang <code>J3</code> di $M_2$ digambar mulai jam 10 padahal di $M_1$ selesai jam 12, jadwal langsung dinyatakan tidak sah secara visual. <strong>Latihan:</strong> Periksa 2 baris terakhir tabel studi kasus Bab 18 untuk memastikan kedua syarat terpenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Langkah kendali mutu wajib sebelum membagikan Gantt ke operator.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok visualisasi sebelum masuk topik cabang dan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan software gambar tanpa mengaitkannya ke rumus waktu selesai otomatis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pengantar Branch and Bound Multimesin</h2></summary>
<p><strong>Catatan:</strong> Gambaran konseptual metode eksak <em>Branch and Bound</em> (B&B) saat skala masih kecil.</p>

  <details>
  <summary><h3>A. Pohon pencarian jadwal parsial</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pohon pencarian jadwal parsial pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami bagaimana B&B membangun jadwal lengkap secara bercabang dari posisi pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana B&B membangun jadwal lengkap secara bercabang dari posisi pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Tingkat 0 = kosong; tingkat $k$ = $k$ pekerjaan sudah terkunci; cabang daun = permutasi penuh. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B&B menjelajahi pohon permutasi tetapi memangkas cabang yang batas bawahnya sudah tidak mungkin mengalahkan solusi terbaik saat ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Pangkas cabang bila } LB(\text{node}) \ge UB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika NEH sudah memberi batas atas $UB={cmax_neh}$ jam, cabang parsial mana pun dengan batas bawah $LB \ge {cmax_neh}$ langsung dibuang tanpa dievaluasi hingga daun. <strong>Latihan:</strong> Jelaskan mengapa nilai awal $UB$ yang bagus (dari NEH) mempercepat B&B secara drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; implementasi B&B penuh melampaui skala pengantar Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana Buku 28 Bab 6 (NEH) mempercepat algoritma eksak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memangkas cabang saat $LB \lt UB$ karena salah arah ketaksamaan.</p>
  </details>

  <details>
  <summary><h3>B. Batas bawah berbasis sisa pekerjaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Batas bawah berbasis sisa pekerjaan pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung batas bawah untuk simpul parsial berisi subset $S$ yang sudah terjadwal dan $U$ yang belum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas bawah untuk simpul parsial berisi subset $S$ yang sudah terjadwal dan $U$ yang belum.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $LB_i(S) = C_{i}(S) + \sum_{j \in U} p_{j,i} + \min_{j \in U} \sum_{r=i+1}^m p_{j,r}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah cabang mengukur waktu paling dini mesin $i$ dapat menuntaskan seluruh sisa pekerjaan $U$ ditambah ekor terpendeknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LB(S) = \max_{1 \le i \le m} LB_i(S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada node awal <code>['J2']</code>, <code>C_4(J2) = 18</code>, ditambah sisa beban <code>M_4</code> untuk 4 pekerjaan lain $3+6+5+4=18$, sehingga $LB_4 = 36$ (langsung lebih besar dari $UB$, aman dipangkas!). <strong>Latihan:</strong> Hitung $LB_1(S)$ untuk node awal yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Makin ketat rumus $LB$, makin sedikit simpul yang perlu dibuka.</p>
  <h4>Keterkaitan</h4>
  <p>Generalisasi alami batas bawah global di Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kembali pekerjaan di $S$ ke dalam penjumlahan sisa beban $U$.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa B&B tetap melambat saat $n$ besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mengapa B&B tetap melambat saat $n$ besar pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami batas praktis B&B terhadap ukuran pekerjaan $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batas praktis B&B terhadap ukuran pekerjaan $n$.</p>
  <h4>Poin bahasan</h4>
  <p>Worst-case tetap $O(n!)$ bila banyak cabang punya $LB$ tipis di bawah $UB$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Walau sangat efektif untuk $n \le 15$, waktu lari B&B sangat bervariasi dan dapat melonjak tiba-tiba pada instans sulit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{B&B cocok untuk } n \le 15\text{–}20; \quad \text{NEH/IG untuk } n \gt 20.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dua dataset berbeda sama-sama berukuran $n=15$ bisa selesai dalam 0,1 detik pada satu kasus dan melampaui 10 menit pada kasus lain. <strong>Latihan:</strong> Sebutkan satu alasan pabrik tidak mengandalkan B&B murni tanpa batas waktu (<em>timeout</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Standar praktis: beri batas waktu (mis. 60 detik) lalu kembalikan $UB$ terbaik.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan dominasi heuristik pada operasional nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu B&B tanpa batas waktu saat jadwal shift pagi sudah harus dirilis.</p>
  </details>

  <details>
  <summary><h3>D. Peran solusi heuristik sebagai <em>incumbent</em></h3></summary>
  <p><strong>Catatan:</strong> Subbab Peran solusi heuristik sebagai <em>incumbent</em> pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menempatkan hasil NEH/CDS sebagai batas atas awal ($UB_0$) terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan hasil NEH/CDS sebagai batas atas awal ($UB_0$) terbaik.</p>
  <h4>Poin bahasan</h4>
  <p>Semakin kecil $UB_0$, semakin cepat pemangkasan cabang bekerja. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Memulai B&B dengan $UB_0 = \infty$ membuat pemangkasan nol di awal, sedangkan $UB_0 = C_{\max}^{\text{NEH}}$ langsung memangkas sebagian besar pohon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>UB_0 = \min(C_{\max}^{\text{Palmer}}, C_{\max}^{\text{CDS}}, C_{\max}^{\text{NEH}}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika NEH langsung menemukan solusi optimal, B&B cukup membuktikan tidak ada cabang lebih baik (<em>proof of optimality</em>). <strong>Latihan:</strong> Apa dampaknya bila $UB_0$ diset dari FCFS yang buruk?</p>
  <h4>Batas Cakupan</h4>
  <p>Kolaborasi ideal antara metode konstruktif dan metode eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teori eksak dengan rapi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira B&B wajib selalu mulai dari solusi acak.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan B&B vs NEH</h3></summary>
  <p><strong>Catatan:</strong> Subbab Ringkasan perbandingan B&B vs NEH pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menyajikan kapan memilih kepastian eksak vs kecepatan heuristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan kapan memilih kepastian eksak vs kecepatan heuristik.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran kecil & nilai strategis tinggi $\to$ B&B; harian & besar $\to$ NEH + <em>local search</em>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode ditentukan oleh biaya komputasi yang tersedia dibandingkan nilai ekonomi dari 1–2% penghematan makespan tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Pilih B&B bila } n \le 15 \text{ dan waktu memadai.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk jadwal kampanye pengecoran bernilai ratusan juta per jam, menjalankan B&B 1 menit sangat sepadan; untuk jadwal 100 order cetak kecil, NEH 10 ms jauh lebih ideal. <strong>Latihan:</strong> Tentukan metode tepat untuk penjadwalan 80 pesanan tekstil di 6 mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Menumbuhkan pertimbangan rekayasa (<em>engineering judgment</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan keputusan di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih algoritma paling rumit tanpa menilai nilai tambah nyatanya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kriteria Ganda: Makespan dan Idle Time</h2></summary>
<p><strong>Catatan:</strong> Menilai jadwal multimesin menggunakan lebih dari satu metrik kinerja produksi.</p>

  <details>
  <summary><h3>A. Trade-off makespan vs waktu alir</h3></summary>
  <p><strong>Catatan:</strong> Subbab Trade-off makespan vs waktu alir pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengamati perbedaan prioritas antara selesai secepat mungkin seluruh batch vs rata-rata pesanan cepat selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati perbedaan prioritas antara selesai secepat mungkin seluruh batch vs rata-rata pesanan cepat selesai.</p>
  <h4>Poin bahasan</h4>
  <p>Kombinasi KPI $(C_{\max}, \bar{F})$ pada multimesin. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimasi makespan menonjolkan efisiensi mesin, sedangkan optimasi $\bar{F}$ menonjolkan perputaran modal kerja dan waktu tunggu pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Z = w_1 C_{\max} + w_2 \bar{F}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dua kandidat jadwal dengan makespan sama-sama 35 jam dipilih yang memiliki $\bar{F}$ lebih rendah untuk memangkas biaya WIP. <strong>Latihan:</strong> Kapan bobot $w_2$ sebaiknya dibuat lebih besar daripada $w_1$?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembobotan linear memerlukan normalisasi satuan yang jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan analisis kriteria ganda Buku 27 Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung $C_{\max}$ dan $\sum C_j$ tanpa menyadari skala $\sum C_j$ jauh lebih besar.</p>
  </details>

  <details>
  <summary><h3>B. Meminimalkan idle time mesin akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab Meminimalkan idle time mesin akhir pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengonfirmasi kesetaraan matematis antara minimasi $C_{\max}$ dan minimasi total <em>idle</em> $M_m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfirmasi kesetaraan matematis antara minimasi $C_{\max}$ dan minimasi total <em>idle</em> $M_m$.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas $I_m = C_{\max} - L_m$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $L_m$ konstan terhadap permutasi, memangkas 1 jam waktu menganggur $M_m$ selalu tepat memangkas 1 jam makespan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\Delta I_m = \Delta C_{\max}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus 4 mesin ($L_4=25$), menurunkan $C_{\max}$ dari 41 (FCFS) ke 38 (NEH) tepat memangkas 3 jam waktu menganggur $M_4$. <strong>Latihan:</strong> Periksa apakah hubungan sama berlaku pada mesin 1 ($M_1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk mesin terakhir ($M_m$) jika tanpa <em>blocking</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menerangkan penghematan kepada supervisor lini akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memangkas <em>idle</em> mesin 2 otomatis memangkas makespan akhir.</p>
  </details>

  <details>
  <summary><h3>C. Memantau keterlambatan (<em>tardiness</em>)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Memantau keterlambatan (<em>tardiness</em>) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menambahkan kolom tenggat $d_j$ pada tabel evaluasi jadwal multimesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan kolom tenggat $d_j$ pada tabel evaluasi jadwal multimesin.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung $T_j = \max(0, C_{m,j} - d_j)$ dan $\sum T_j$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelacakan keterlambatan mencegah jadwal yang sangat efisien bagi mesin tetapi gagal memenuhi janji kirim pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Total tardiness} = \sum_{j=1}^n \max(0, C_{m,j} - d_j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika semua pesanan dijanjikan selesai maksimal jam 30, jadwal $C_{\max}=34$ pasti memiliki paling sedikit 1 pekerjaan terlambat minimal 4 jam. <strong>Latihan:</strong> Sebutkan satu perubahan urutan yang bisa menurunkan total tardiness meski menaikkan makespan 1 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga keseimbangan antara efisiensi internal dan SLA pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan diskusi negosiasi tenggat di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan <em>on-time delivery</em> hanya dari nilai rata-rata tanpa mengecek pekerjaan paling telat.</p>
  </details>

  <details>
  <summary><h3>D. Indeks utilisasi seluruh lini</h3></summary>
  <p><strong>Catatan:</strong> Subbab Indeks utilisasi seluruh lini pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung rata-rata utilisasi di seluruh $m$ mesin untuk laporan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata utilisasi di seluruh $m$ mesin untuk laporan manajemen.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $\bar{U} = \frac{\sum L_i}{m \cdot C_{\max}}$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Utilisasi rata-rata mengukur seberapa penuh seluruh kapasitas lini produksi terpakai selama pelaksanaan satu batch.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\bar{U} = \frac{\sum_{i=1}^m L_i}{m \cdot C_{\max}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Total kerja seluruh 4 mesin adalah 97 jam. Pada NEH ($C_{\max}=38$), $\bar{U} = 97/(4\times 38) = 63,8\%$. <strong>Latihan:</strong> Bandingkan nilai tersebut terhadap utilisasi rata-rata pada FCFS (41).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggabungkan pandangan lintas stasiun dalam satu persentase ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Cocok ditampilkan pada papan KPI produksi harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan jadwal atas rendahnya $\bar{U}$ padahal penyebabnya adalah ketidakseimbangan desain mesin.</p>
  </details>

  <details>
  <summary><h3>E. Matriks keputusan multi-metrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab Matriks keputusan multi-metrik pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menggabungkan $C_{\max}, I_m, \bar{U},$ dan $\bar{F}$ dalam satu tabel evaluasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan $C_{\max}, I_m, \bar{U},$ dan $\bar{F}$ dalam satu tabel evaluasi akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Format kompak 4–5 kolom tanpa rumus rumit. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel terpadu memungkinkan manajer pabrik menimbang keuntungan efisiensi terhadap risiko keterlambatan secara langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Keputusan} = \text{bandingkan baris (FCFS, Palmer, CDS, NEH)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pilih jadwal yang memangkas makespan terbesar sekaligus menjaga <em>total tardiness</em> tetap di bawah batas kontrak. <strong>Latihan:</strong> Lengkapi satu kolom evaluasi <em>tardiness</em> pada studi kasus Bab 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Format baku penyajian hasil penjadwalan profesional.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali dalam Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua jadwal menggunakan metrik berbeda untuk masing-masing jadwal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Heuristik Tambahan dan Variasi Klasik</h2></summary>
<p><strong>Catatan:</strong> Mengenal ringkas pengembangan klasik seperti Gupta (1971) dan Dannenbring (1977) sebagai pelengkap.</p>

  <details>
  <summary><h3>A. Gagasan indeks Gupta (1971)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Gagasan indeks Gupta (1971) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami variasi indeks kemiringan yang menggantikan bobot linear Palmer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami variasi indeks kemiringan yang menggantikan bobot linear Palmer.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $s_j = \frac{e_j}{\min_{k=1..m-1} (p_{j,k} + p_{j,k+1})}$ dengan $e_j = +1$ jika $p_{j,1} \lt p_{j,m}$ dan $-1$ sebaliknya. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gupta menekankan pasangan mesin berurutan paling ringan (<em>minimum adjacent pair</em>) untuk memperbaiki kelemahan bobot nol Palmer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>s_j = \frac{\text{sgn}(p_{j,m} - p_{j,1})}{\min_{k} (p_{j,k} + p_{j,k+1})}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pekerjaan yang membesar dari $M_1$ ke $M_m$ ($e_j=+1$) dengan pasangan mesin bersebelahan kecil mendapat nilai positif besar sehingga diletakkan di awal. <strong>Latihan:</strong> Sebutkan satu perbedaan utama antara filosofi bobot Palmer dan Gupta.</p>
  <h4>Batas Cakupan</h4>
  <p>Kompleksitas identik dengan Palmer: sangat cepat $O(nm + n \log n)$.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap wawasan historis literatur flow shop [S1], [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembagian nol mungkin terjadi bila dua mesin berurutan keduanya bernilai nol.</p>
  </details>

  <details>
  <summary><h3>B. Metode Rapid Access Dannenbring (1977)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Metode Rapid Access Dannenbring (1977) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengenal gagasan menggabungkan kekuatan CDS dan Palmer dalam satu instans 2 mesin maya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal gagasan menggabungkan kekuatan CDS dan Palmer dalam satu instans 2 mesin maya.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot linear terbalik untuk mesin maya 1 dan bobot linear menaik untuk mesin maya 2, lalu jalankan Johnson. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dannenbring (RA) menghindari keharusan menyelesaikan $m-1$ masalah seperti CDS dengan memadatkan seluruh bobot ke satu pasangan mesin maya saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>p'_{j,1} = \sum_{i=1}^m (m - i + 1) p_{j,i}, \quad p'_{j,2} = \sum_{i=1}^m i\, p_{j,i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $m=4$: bobot mesin maya 1 adalah $(4,3,2,1)$ dan bobot mesin maya 2 adalah $(1,2,3,4)$; cukup jalankan Johnson sekali! <strong>Latihan:</strong> Bandingkan kecepatan RA terhadap CDS saat $m=20$ mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Opsi cepat sebelum beralih ke CDS penuh atau NEH.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan evolusi pemikiran dari Johnson (1954) ke NEH (1983).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa makespan akhir tetap wajib dievaluasi pada $m$ mesin asli.</p>
  </details>

  <details>
  <summary><h3>C. Uji banding keluarga heuristik</h3></summary>
  <p><strong>Catatan:</strong> Subbab Uji banding keluarga heuristik pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memetakan posisi historis Palmer, Gupta, CDS, Dannenbring, dan NEH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan posisi historis Palmer, Gupta, CDS, Dannenbring, dan NEH.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan waktu lahir dan kecenderungan performa pada PFSP klasik. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemahaman evolusi membantu pembaca memilih algoritma tepat tanpa terjebak mengimplementasikan metode kuno yang kalah efisien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Johnson (1954)} \to \text{Palmer (1965)} \to \text{CDS (1970)} \to \text{NEH (1983)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk kebanyakan proyek akademik dan industri masa kini, kombinasi <strong>CDS + NEH + Insertion</strong> sudah cukup mencakup kualitas tertinggi di kelas konstruktif. <strong>Latihan:</strong> Tuliskan dua kalimat alasan mengapa NEH masih menjadi benchmark utama hingga 40 tahun kemudian.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga fokus pada algoritma utama yang relevan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke pembahasan implementasi kode di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengimplementasikan 10 heuristik lawas sebelum menguji NEH.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari bias dataset kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menghindari bias dataset kecil pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami mengapa algoritma yang menang di 5 pekerjaan bisa kalah di 50 pekerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa algoritma yang menang di 5 pekerjaan bisa kalah di 50 pekerjaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh variansi distribusi dan rasio $n/m$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan heuristik sangat dipengaruhi oleh ukuran $n$, jumlah mesin $m$, dan sebaran durasi operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Uji variasi: } n \in \{10, 20, 50\},\; m \in \{4, 10\}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada dataset 5 pekerjaan, selisih antara CDS dan NEH sering hanya 0–1 jam, tetapi pada 50 pekerjaan NEH dapat unggul jauh lebih konsisten. <strong>Latihan:</strong> Mengapa pengujian wajib memakai <em>seed</em> acak tetap agar dapat diulang?</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip dasar eksperimen komputasi yang dapat direproduksi.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kredibilitas laporan evaluasi algoritma.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah <em>seed</em> acak sampai algoritma favorit tampak menang.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tabel referensi cepat</h3></summary>
  <p><strong>Catatan:</strong> Subbab Ringkasan tabel referensi cepat pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menyatukan rumus inti Palmer, Gupta, CDS, RA, dan NEH dalam satu panduan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan rumus inti Palmer, Gupta, CDS, RA, dan NEH dalam satu panduan ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Peta satu baris per algoritma: ide utama, kecepatan, kualitas. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panduan ringkas ini memudahkan pengambilan keputusan teknis di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Cepat: Palmer/RA} \mid \text{Seimbang: CDS} \mid \text{Terbaik: NEH}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Gunakan Palmer bila Anda hanya memiliki 2 menit dengan kalkulator; gunakan NEH bila tersedia Python atau spreadsheet terotomatisasi. <strong>Latihan:</strong> Pilih satu algoritma favorit Anda dan sebutkan satu syarat penggunaannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan variasi heuristik konstruktif.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan ke varian kendala khusus di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan algoritma berat tanpa memanfaatkan waktu evaluasi cepat dari CDS.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kendala Khusus Lantai Produksi</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan evaluasi jadwal multimesin saat menghadapi <em>blocking</em>, <em>no-wait</em>, dan <em>setup</em> bergantung urutan.</p>

  <details>
  <summary><h3>A. Blocking flow shop multimesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Blocking flow shop multimesin pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memperbarui persamaan waktu lepas saat ruang penyangga di antara seluruh $m$ mesin nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbarui persamaan waktu lepas saat ruang penyangga di antara seluruh $m$ mesin nol.</p>
  <h4>Poin bahasan</h4>
  <p>Mesin $i$ baru bebas ketika pekerjaan selesai di mesin $i$ <strong>dan</strong> mesin $i+1$ kosong. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiadaan penyangga menciptakan efek domino penguncian ke belakang sehingga mesin hulu tidak bisa memulai pekerjaan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>D_{i,k} = \max(C_{i,k}, D_{i+1,k-1}) \quad (i \lt m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $M_3$ masih sibuk hingga jam 20, pekerjaan yang selesai di $M_2$ jam 17 harus tetap berada di $M_2$ sampai jam 20 (<em>blocked</em> 3 jam). <strong>Latihan:</strong> Jelaskan perbedaan formula <code>eval_fm</code> biasa vs versi <em>blocking</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Umum di industri manufaktur berat dan jalur konveyor tanpa meja transit.</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan multimesin dari Buku 27 Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penguncian mundur saat menghitung kapasitas lini konveyor.</p>
  </details>

  <details>
  <summary><h3>B. No-wait flow shop multimesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab No-wait flow shop multimesin pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung waktu mulai di $M_1$ agar pekerjaan meluncur tanpa jeda dari $M_1$ sampai $M_m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu mulai di $M_1$ agar pekerjaan meluncur tanpa jeda dari $M_1$ sampai $M_m$.</p>
  <h4>Poin bahasan</h4>
  <p>Penggeseran start $S_{1,k}$ mundur sebesar selisih maksimum antar-mesin. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>no-wait</em>, seluruh selisih waktu mulai dua pekerjaan berurutan $(j_{k-1}, j_k)$ ditentukan oleh rumus jarak <em>completion-time</em> konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>d(a, b) = \max_{1 \le i \le m} \left( \sum_{r=1}^i p_{a,r} - \sum_{r=1}^{i-1} p_{b,r} \right).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jarak minimum $d(a,b)$ dapat dihitung sekali di awal menjadi matriks $n\times n$, sehingga NEH pun dapat langsung berjalan di atas matriks jarak tersebut! <strong>Latihan:</strong> Sebutkan satu industri pangan yang wajib menerapkan <em>no-wait</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada proses sensitif waktu/suhu seperti baja, keramik, atau pengalengan.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan struktur jarak TSP pada Buku 26.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menjadwalkan <em>no-wait</em> memakai evaluator <code>max(fin[i], fin[i-1])</code> biasa.</p>
  </details>

  <details>
  <summary><h3>C. Setup bergantung urutan (SDST)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Setup bergantung urutan (SDST) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memasukkan matriks waktu ganti cetakan $s_{i,a,b}$ ke dalam rumus waktu selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan matriks waktu ganti cetakan $s_{i,a,b}$ ke dalam rumus waktu selesai.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $S_{i,k} = \max(C_{i-1,k}, C_{i,k-1} + s_{i,[k-1],[k]})$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pembersihan atau penggantian cetakan bergantung pada urutan pasangan produk $(a \to b)$ sehingga harus ditambahkan di antara dua operasi mesin yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{i,k} = \max\big(C_{i-1,k},\; C_{i,k-1} + s_{i,[k-1],[k]}\big) + p_{[k],i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika ganti warna cat di $M_3$ butuh 2 jam setelah warna gelap tetapi hanya 0,5 jam setelah warna terang, urutan terang-ke-gelap menghemat 1,5 jam langsung. <strong>Latihan:</strong> Kapan pengelompokan warna (<em>batching</em>) jauh lebih penting daripada aturan Johnson/NEH murni?</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus SDST sangat umum di percetakan, cat, kimia, dan farmasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga relevansi buku pada lantai produksi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan waktu setup ke $p_{j,i}$ padahal nilainya berubah sesuai urutan.</p>
  </details>

  <details>
  <summary><h3>D. Waktu istirahat dan pergantian shift</h3></summary>
  <p><strong>Catatan:</strong> Subbab Waktu istirahat dan pergantian shift pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menyesuaikan waktu mulai-selesai terhadap kalender kerja pabrik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan waktu mulai-selesai terhadap kalender kerja pabrik nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Memetakan waktu produksi kontinu ke jam kalender (mis. 08.00–12.00, 13.00–17.00). Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjadwalan matematis dihitung dalam <em>jam kerja bersih</em>, lalu diterjemahkan ke jam dinding dengan melompati jam istirahat atau akhir pekan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>t_{\text{dinding}} = \text{petaKalender}(t_{\text{bersih}}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Operasi 6 jam bersih yang mulai pukul 08.00 (istirahat 12.00–13.00) baru selesai pukul 15.00 jam dinding. <strong>Latihan:</strong> Terjemahkan makespan bersih 34 jam ke dalam jumlah shift 8 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah salah janji tanggal pengiriman akibat melupakan jam istirahat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi penyajian kartu kerja Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjumlahkan $C_{\max}$ ke pukul 08.00 tanpa melompati jam libur.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa adaptasi kendala</h3></summary>
  <p><strong>Catatan:</strong> Subbab Daftar periksa adaptasi kendala pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memilih modifikasi evaluator <code>eval_fm</code> yang sesuai sebelum menjalankan heuristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih modifikasi evaluator <code>eval_fm</code> yang sesuai sebelum menjalankan heuristik.</p>
  <h4>Poin bahasan</h4>
  <p>Tanya 4 hal: ada buffer? boleh tunggu? ada setup ganti? ada libur shift? Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Memastikan evaluator akurat adalah langkah terpenting karena heuristik apa pun (Palmer, CDS, NEH) hanya sebaik fungsi evaluasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Evaluator salah} \implies \text{jadwal optimal palsu}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> NEH dengan evaluator SDST otomatis akan menyusun urutan yang meminimalkan gabungan makespan <em>dan</em> waktu ganti cetakan! <strong>Latihan:</strong> Sebutkan modifikasi yang paling penting untuk pabrik pengolahan susu.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjembatani teori buku teks dengan realitas pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung menuju bab penjadwalan ulang dinamis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan optimasi dengan fungsi evaluasi yang tidak mencerminkan kendala lantai produksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Hybrid Flow Shop dan Mesin Paralel</h2></summary>
<p><strong>Catatan:</strong> Pengantar singkat perluasan ketika satu tahap memiliki lebih dari satu mesin identik paralel.</p>

  <details>
  <summary><h3>A. Pengertian hybrid flow shop (HFS)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pengertian hybrid flow shop (HFS) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengenali lini produksi di mana tahap <em>bottleneck</em> memiliki 2 atau lebih mesin paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali lini produksi di mana tahap <em>bottleneck</em> memiliki 2 atau lebih mesin paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: 1 mesin potong $\to$ 2 mesin oven paralel $\to$ 1 mesin packing. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada HFS (<em>flexible flow shop</em>), pabrik menambah unit duplikat di stasiun terlambat untuk meningkatkan kapasitas keluaran keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Tahap } i \text{ memiliki } m_i \ge 1 \text{ mesin identik paralel.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika beban oven 40 jam sedangkan tahap lain 20 jam, menambah 1 oven paralel memangkas beban rata-rata per oven menjadi 20 jam sehingga lini kembali seimbang. <strong>Latihan:</strong> Mengapa menambah mesin di tahap non-bottleneck tidak mempercepat keluaran?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; optimasi HFS penuh berada di luar fokus PFSP murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 28 dengan keputusan investasi kapasitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan beban tanpa membagi dengan jumlah mesin paralel $m_i$ pada batas bawah.</p>
  </details>

  <details>
  <summary><h3>B. Aturan penugasan mesin paling cepat bebas</h3></summary>
  <p><strong>Catatan:</strong> Subbab Aturan penugasan mesin paling cepat bebas pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami aturan <em>First Available Machine</em> (FAM) saat menempatkan pekerjaan di tahap paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami aturan <em>First Available Machine</em> (FAM) saat menempatkan pekerjaan di tahap paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Pekerjaan diberikan ke mesin di tahap $i$ yang memiliki waktu selesai terdahulu paling awal. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan FAM menjaga beban antar-mesin paralel tetap merata secara otomatis saat urutan pekerjaan sudah ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{i,j} = \max\big(C_{i-1,j},\; \min_{u=1..m_i} \text{free}_{i,u}\big).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila oven A bebas jam 10 dan oven B bebas jam 14, pekerjaan berikutnya yang tiba jam 11 langsung masuk oven A jam 11 (bukan menunggu oven B). <strong>Latihan:</strong> Hitung waktu selesai pekerjaan berdurasi 5 jam pada skenario tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar praktis dalam evaluasi heuristik HFS sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi fungsi evaluator <code>eval_fm</code> dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu menugaskan pekerjaan secara bergilir kaku (<em>round-robin</em>) meski satu mesin jauh lebih sibuk.</p>
  </details>

  <details>
  <summary><h3>C. Menyeimbangkan jalur (line balancing)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menyeimbangkan jalur (line balancing) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengukur apakah penambahan satu mesin paralel benar-benar sebanding dengan biayanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur apakah penambahan satu mesin paralel benar-benar sebanding dengan biayanya.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan penurunan makespan terhadap biaya sewa/depresiasi mesin baru. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan jam kerja dari mesin paralel harus melampaui biaya modal mesin agar keputusan layak secara finansial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Manfaat} = (C_{\max}^{\text{lama}} - C_{\max}^{\text{baru}}) \times \text{nilai per jam}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Memangkas makespan batch dari 34 jam ke 26 jam menghemat 8 jam per batch; kalikan jumlah batch per tahun untuk menguji <em>payback period</em>. <strong>Latihan:</strong> Sebutkan satu dampak sampingan jika ruang listrik pabrik tidak cukup untuk mesin tambahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyambungkan pemodelan jadwal dengan analisis investasi.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait analisis <em>capital budgeting</em> pada cabang Matematika Keuangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah mesin paralel hanya untuk menaikkan angka utilisasi mesin lain tanpa menghitung biaya.</p>
  </details>

  <details>
  <summary><h3>D. Menangani <em>bottleneck</em> tunggal tanpa beli mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menangani <em>bottleneck</em> tunggal tanpa beli mesin pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengevaluasi alternatif operasional seperti lembur selektif hanya pada mesin <em>bottleneck</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi alternatif operasional seperti lembur selektif hanya pada mesin <em>bottleneck</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus jam lembur pada mesin dengan $L_i$ terbesar. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika pembelian mesin baru terlalu mahal, menambah shift atau lembur khusus pada stasiun terberat langsung meningkatkan kapasitas seluruh lini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>L_i^{\text{efektif}} = \frac{L_i}{\text{jam aktif mesin } i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus utama $L=[25, 22, 25, 25]$, menambah 2 jam kapasitas ekstra khusus di $M_{1}$ jauh lebih hemat daripada melemburkan keempat mesin sekaligus. <strong>Latihan:</strong> Jelaskan kapan solusi lembur harus dihentikan dan diganti penambahan mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip <em>Theory of Constraints</em> (Goldratt) dalam bentuk kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait analisis rasio beban di Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan lembur merata di seluruh stasiun sehingga WIP hanya menumpuk di depan <em>bottleneck</em>.</p>
  </details>

  <details>
  <summary><h3>E. Transisi dari PFSP ke penjadwalan umum</h3></summary>
  <p><strong>Catatan:</strong> Subbab Transisi dari PFSP ke penjadwalan umum pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memahami posisi PFSP terhadap <em>Job Shop</em> ($J_m$) dan <em>Open Shop</em> ($O_m$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami posisi PFSP terhadap <em>Job Shop</em> ($J_m$) dan <em>Open Shop</em> ($O_m$).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan rute: PFSP seragam, <em>Job Shop</em> unik per pekerjaan, <em>Open Shop</em> bebas urutan mesin. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan taksonomi ini membantu pembaca mengenali kapan alat Buku 28 dapat langsung dipakai dan kapan perlu pemodelan <em>Job Shop</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>F_m \subset J_m \text{ (urutan mesin sama untuk semua job)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Rumah sakit (pasien punya rute pemeriksaan berbeda-beda) adalah <em>job shop</em>, sedangkan lini pengepakan botol adalah <em>flow shop</em>. <strong>Latihan:</strong> Klasifikasikan bengkel cat mobil dan lini perakitan sepeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kejernihan ruang lingkup keilmuan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi notasi Graham yang diperkenalkan di Buku 27 Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa rumus PFSP untuk menjadwalkan pesanan dengan rute yang saling berkebalikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Stabilitas Jadwal dan Penjadwalan Ulang</h2></summary>
<p><strong>Catatan:</strong> Menjaga ketertiban lantai produksi saat terjadi kerusakan mesin, keterlambatan bahan, atau pesanan mendadak.</p>

  <details>
  <summary><h3>A. Pemicu penjadwalan ulang (<em>rescheduling</em>)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pemicu penjadwalan ulang (<em>rescheduling</em>) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menetapkan ambang batas jelas kapan jadwal aktif wajib dihitung ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan ambang batas jelas kapan jadwal aktif wajib dihitung ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Pemicu: <em>breakdown</em> mesin $\gt 30$ menit, pesanan darurat, atau bahan baku terlambat. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menetapkan pemicu objektif mencegah perubahan jadwal terlalu sering (<em>schedule nervousness</em>) yang membingungkan operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Reschedule hanya jika deviasi } \Delta t \gt \tau_{\text{ambang}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Keterlambatan 5 menit diserap oleh <em>buffer</em> minor; kerusakan mesin 2 jam langsung memicu penjadwalan ulang sisa pekerjaan. <strong>Latihan:</strong> Tuliskan dua dampak buruk jika jadwal terus diubah setiap 10 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik terbaik manajemen perubahan di lantai produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan multimesin dari Buku 27 Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan gangguan besar dan tetap memaksa operator memakai jadwal pagi yang sudah tidak sah.</p>
  </details>

  <details>
  <summary><h3>B. Menangani sisa pekerjaan aktif</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menangani sisa pekerjaan aktif pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengunci pekerjaan yang sudah berjalan dan hanya mengurutkan ulang pekerjaan yang belum masuk $M_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengunci pekerjaan yang sudah berjalan dan hanya mengurutkan ulang pekerjaan yang belum masuk $M_1$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbarui waktu bebas awal tiap mesin $(t_1^0, \dots, t_m^0)$ lalu jalankan ulang NEH/CDS. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi ulang pada sisa pekerjaan menggunakan kondisi awal mesin yang tidak nol menjaga kesesuaian real-time dengan keadaan pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{free}_i = t_i^0 \quad (i=1..m) \text{ sebelum mengevaluasi sisa antrean.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika <code>J1</code> dan <code>J2</code> sudah melintas di $M_1$, cukup ambil sisa <code>['J3','J4','J5']</code> dan jalankan ulang NEH di atas waktu bebas terkini <code>(t1,t2,t3,t4)</code>. <strong>Latihan:</strong> Mengapa pekerjaan yang sedang diproses di $M_2$ tidak boleh diinterupsi?</p>
  <h4>Batas Cakupan</h4>
  <p>Mendukung pelaksanaan <em>rolling horizon</em> berkelanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan fleksibilitas kode <code>eval_fm</code>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang seluruh jadwal dari nol seolah pekerjaan yang sudah lewat belum dikerjakan.</p>
  </details>

  <details>
  <summary><h3>C. Mengukur kestabilan urutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mengukur kestabilan urutan pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menghitung seberapa banyak posisi pekerjaan berubah antara jadwal lama dan jadwal baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seberapa banyak posisi pekerjaan berubah antara jadwal lama dan jadwal baru.</p>
  <h4>Poin bahasan</h4>
  <p>Deviasi perpindahan posisi rata-rata per pekerjaan. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di antara dua jadwal revisi dengan makespan hampir sama, pilih jadwal yang paling sedikit mengubah urutan semula agar persiapan bahan tetap aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Instabilitas} = \sum_{j \in U} |\text{pos}_{\text{baru}}(j) - \text{pos}_{\text{lama}}(j)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika jadwal A memangkas 1 jam dengan mengubah 10 posisi sedangkan jadwal B memangkas 0,9 jam dengan hanya mengubah 2 posisi, jadwal B sering lebih dipilih di lapangan. <strong>Latihan:</strong> Sebutkan satu biaya tersembunyi dari terlalu banyak perubahan urutan kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkenalkan konsep <em>schedule stability</em> di samping <em>makespan</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kriteria ganda Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat selisih menit makespan dan mengorbankan ketertiban persiapan bahan baku.</p>
  </details>

  <details>
  <summary><h3>D. Menyisipkan satu pesanan darurat (<em>rush order</em>)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menyisipkan satu pesanan darurat (<em>rush order</em>) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menemukan posisi sisip terbaik untuk pesanan baru menggunakan logika penyisipan NEH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan posisi sisip terbaik untuk pesanan baru menggunakan logika penyisipan NEH.</p>
  <h4>Poin bahasan</h4>
  <p>Coba seluruh posisi penyisipan $1..|U|+1$ bagi pesanan darurat tersebut. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah penyisipan NEH secara alami menyelesaikan masalah <em>rush order</em>: cukup sisipkan pesanan baru ke celah yang paling sedikit menaikkan makespan total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{pos}^* = \arg\min_{p} C_{\max}(\text{insert}(U, j_{\text{baru}}, p)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Saat ada 1 pesanan mendadak tiba di antrean berisi 5 pekerjaan, cukup uji 6 posisi sisip dalam 1 ms tanpa membongkar ulang jadwal lama. <strong>Latihan:</strong> Jelaskan syarat tambahan bila pesanan darurat memiliki tenggat super ketat.</p>
  <h4>Batas Cakupan</h4>
  <p>Salah satu aplikasi paling berguna dari algoritma NEH di pekerjaan sehari-hari.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali logika Bab 6.C secara langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu menaruh pesanan darurat di posisi 1 tanpa mengecek dampaknya pada seluruh batch.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi pasca-shift (<em>plan vs actual</em>)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Evaluasi pasca-shift (<em>plan vs actual</em>) pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: membandingkan waktu selesai rencana terhadap waktu aktual untuk memperbaiki taksiran $p_{j,i}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan waktu selesai rencana terhadap waktu aktual untuk memperbaiki taksiran $p_{j,i}$.</p>
  <h4>Poin bahasan</h4>
  <p>Catat selisih aktual minus rencana; perbarui rata-rata durasi operasi. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjadwalan multimesin yang akurat bergantung pada umpan balik data durasi nyata agar model makin presisi dari minggu ke minggu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Bias taksiran} = \frac{1}{n} \sum (p_{j,i}^{\text{aktual}} - p_{j,i}^{\text{rencana}}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila proses $M_3$ ternyata rata-rata 15% lebih lambat dari catatan lama, perbarui matriks $P$ minggu depan agar tidak memicu penumpukan WIP berulang. <strong>Latihan:</strong> Sebutkan satu alasan manusiawi mengapa waktu aktual di lapangan sering lebih lama dari waktu ideal.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup siklus perencanaan–eksekusi–evaluasi (PDCA).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar peningkatan mutu berkelanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan data waktu standar usang selama bertahun-tahun tanpa kalibrasi ulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Implementasi Python dan Validasi Kode</h2></summary>
<p><strong>Catatan:</strong> Struktur kode modular Python yang bersih untuk menjalankan <code>eval_fm</code>, Palmer, CDS, NEH, dan uji otomatis.</p>

  <details>
  <summary><h3>A. Fungsi evaluator <code>eval_fm</code></h3></summary>
  <p><strong>Catatan:</strong> Subbab Fungsi evaluator <code>eval_fm</code> pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menulis fungsi evaluasi makespan yang mendukung sembarang $n$ dan $m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis fungsi evaluasi makespan yang mendukung sembarang $n$ dan $m$.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan larik <code>fin = [0]*m</code> untuk melacak waktu bebas tiap mesin. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Larik 1D <code>fin</code> cukup menyimpan waktu selesai terakhir di tiap mesin sehingga memori sangat hemat dan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{fin}[i] = \max(\text{fin}[i], \text{fin}[i-1]) + p_{j,i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $m=4$ dan urutan FCFS, <code>eval_fm(jobs_m4, seq_fcfs)</code> mengembalikan $C_{\max}=41$ jam secara instan. <strong>Latihan:</strong> Tambahkan argumen opsional <code>init_free</code> untuk mendukung penjadwalan ulang di Bab 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai Python standar tanpa pustaka eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi bagi seluruh fungsi Palmer, CDS, NEH, dan <em>local search</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereset <code>fin = [0]*m</code> di awal fungsi sehingga hasil panggilan berikutnya tercemar.</p>
  </details>

  <details>
  <summary><h3>B. Modul Palmer dan CDS</h3></summary>
  <p><strong>Catatan:</strong> Subbab Modul Palmer dan CDS pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mengimplementasikan kedua algoritma klasik hanya dalam beberapa baris Python bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengimplementasikan kedua algoritma klasik hanya dalam beberapa baris Python bersih.</p>
  <h4>Poin bahasan</h4>
  <p>Panggil kembali fungsi <code>johnson2</code> dari Buku 27 sebagai subrutin CDS. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Modularisasi memungkinkan kode Buku 27 dipakai ulang langsung oleh Buku 28 tanpa duplikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{for } k \text{ in range}(1, M):\; \text{virt} = (\sum p[:k], \sum p[M-k:]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hasil uji otomatis Python: Palmer = 40 jam, CDS terbaik = 40 jam (tahap $z=1$). <strong>Latihan:</strong> Tambahkan pencatatan waktu eksekusi (<code>time.perf_counter()</code>) pada kedua fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Cepat, ringkas, dan mudah dipelihara.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keterkaitan kode antar-buku dalam Cabang 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan irisan array <code>ps[M-k:]</code> menjadi <code>ps[k:]</code> saat membangun mesin maya ke-2 CDS.</p>
  </details>

  <details>
  <summary><h3>C. Modul NEH dan Insertion</h3></summary>
  <p><strong>Catatan:</strong> Subbab Modul NEH dan Insertion pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menulis loop penyisipan bertahap NEH beserta fungsi perbaikan lokal <em>insertion</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis loop penyisipan bertahap NEH beserta fungsi perbaikan lokal <em>insertion</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Urutkan total <code>sum(ps)</code> menurun $\to$ sisip <code>trial = seq[:pos] + [nxt] + seq[pos:]</code>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode NEH yang bersih mudah ditambah <em>tie-breaker</em> maupun pembatasan waktu lari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{best} = \min(\text{eval\_fm}(trial) \text{ for } pos \text{ in range}(len(seq)+1)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Fungsi <code>neh</code> pada kasus utama menghasilkan <code>J2-J5-J4-J3-J1</code> dengan makespan 38 jam dalam kurang dari 1 ms. <strong>Latihan:</strong> Ubah fungsi agar mengembalikan urutan semua <em>tie</em> yang sama-sama optimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $n \gt 200$, terapkan percepatan matriks kepala–ekor Taillard.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan solusi awal terkuat bagi seluruh instans PFSP.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>range(len(seq))</code> tanpa <code>+1</code> sehingga posisi paling belakang tidak pernah dicoba.</p>
  </details>

  <details>
  <summary><h3>D. Validasi otomatis terhadap batas bawah</h3></summary>
  <p><strong>Catatan:</strong> Subbab Validasi otomatis terhadap batas bawah pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memasang <code>assert</code> pengaman agar tidak ada hasil kode melanggar fisika atau $LB$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang <code>assert</code> pengaman agar tidak ada hasil kode melanggar fisika atau $LB$.</p>
  <h4>Poin bahasan</h4>
  <p>Cek <code>assert cmax >= lb_global</code> dan <code>assert len(seq) == len(jobs)</code>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian invariants otomatis menangkap <em>bug</em> indeks seketika sebelum angka masuk ke laporan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\forall \pi: C_{\max}(\pi) \ge LB \;\land\; \text{set}(\pi) = J.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus utama, seluruh hasil FCFS (41), Palmer (40), CDS (40), NEH (38) lulus <code>assert cmax >= 38</code>. <strong>Latihan:</strong> Tambahkan uji permutasi lengkap untuk 10 kasus acak berukuran $n=5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar disiplin penjaminan mutu skrip analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan penyajian angka mustahil.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan duplikasi nama pekerjaan dalam urutan keluaran.</p>
  </details>

  <details>
  <summary><h3>E. Ekspor tabel ke CSV/Sheets</h3></summary>
  <p><strong>Catatan:</strong> Subbab Ekspor tabel ke CSV/Sheets pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menyimpan jadwal akhir lengkap dengan jam mulai dan selesai ke format lembar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpan jadwal akhir lengkap dengan jam mulai dan selesai ke format lembar kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom ekspor: Urutan, Job, S1, C1, ..., Sm, Cm. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspor otomatis menghubungkan perhitungan optimasi Python dengan papan kerja operator di Google Sheets atau Excel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Format keluaran seragam dengan pemisah desimal lokal.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Setiap baris mewakili satu pekerjaan berurutan sehingga supervisor dapat langsung mencetaknya sebagai instruksi shift. <strong>Latihan:</strong> Tambahkan baris ringkasan paling bawah berisi <code>Makespan</code>, <code>Utilisasi</code>, dan <code>Gap ke LB</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menuntaskan rantai kerja dari matematika hingga operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab implementasi perangkat lunak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak angka pecahan mentah 15 digit tanpa pembulatan rapi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pelaporan dan Keputusan Jadwal Produksi</h2></summary>
<p><strong>Catatan:</strong> Merangkum perbandingan algoritma dan rekomendasi eksekusi yang mudah dipahami manajemen pabrik.</p>

  <details>
  <summary><h3>A. Ringkasan eksekutif penghematan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Ringkasan eksekutif penghematan pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menonjolkan penghematan jam, persen, dan pengurangan waktu menganggur dibanding metode lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menonjolkan penghematan jam, persen, dan pengurangan waktu menganggur dibanding metode lama.</p>
  <h4>Poin bahasan</h4>
  <p>Satu paragraf pembuka + satu tabel 4 kolom tanpa jargon kompleks. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengambil keputusan ingin melihat nilai bisnis nyata sebelum membaca detail algoritma CDS atau NEH.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Penghematan} = C_{\max}(\text{FCFS}) - C_{\max}(\text{terbaik}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan beralih dari FCFS (41 jam) ke jadwal NEH (38 jam), pabrik menghemat 3 jam (7,9% lebih efisien terhadap NEH) pada satu batch saja! <strong>Latihan:</strong> Hitung potensi penghematan jam per bulan bila jadwal ini dijalankan 20 batch sebulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dampak nyata tanpa memamerkan kerumitan matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan komunikasi dari Buku 26 dan 27.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan pseudokode di halaman pertama laporan eksekutif.</p>
  </details>

  <details>
  <summary><h3>B. Menyajikan kartu kerja operator</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menyajikan kartu kerja operator pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: membuat lembar jadwal berurutan per stasiun $M_1..M_m$ yang siap ditempel di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat lembar jadwal berurutan per stasiun $M_1..M_m$ yang siap ditempel di lantai produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan pekerjaan + jam target mulai/selesai per mesin. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator hanya butuh kejelasan urutan kerja dan jadwal serah terima antar-mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Stasiun } i: \text{ daftar } (j, S_{i,j}, C_{i,j}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Setiap supervisor stasiun menerima satu daftar ringkas 5 baris lengkap dengan batas waktu penyelesaian. <strong>Latihan:</strong> Konversikan 3 jadwal awal dari hasil <code>tl_neh</code> ke format jam dinding mulai pukul 08.00.</p>
  <h4>Batas Cakupan</h4>
  <p>Meminimalkan salah paham saat pergantian shift.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup jarak antara teori riset operasi dan praktik pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan urutan tanpa mencantumkan target waktu mulai pada tiap mesin.</p>
  </details>

  <details>
  <summary><h3>C. Menyampaikan risiko dan asumsi</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menyampaikan risiko dan asumsi pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: mencatat tiga asumsi utama yang wajib dijaga selama eksekusi jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat tiga asumsi utama yang wajib dijaga selama eksekusi jadwal.</p>
  <h4>Poin bahasan</h4>
  <p>Ketersediaan bahan di awal, kestabilan durasi, dan ketiadaan kerusakan besar. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transparansi asumsi menjaga kredibilitas analis bila terjadi keterlambatan tak terduga di luar model.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Rencana kontinjensi: jalankan rescheduling (Bab 15) jika deviasi } \gt 30 \text{ menit}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cantumkan peringatan jelas bahwa seluruh bahan baku ke-5 pekerjaan wajib siap di $M_1$ sebelum batch dimulai. <strong>Latihan:</strong> Susun satu kalimat mitigasi bila <em>bottleneck</em> $M_3$ melambat 15%.</p>
  <h4>Batas Cakupan</h4>
  <p>Bagian wajib pada laporan profesional.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan protokol Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan jadwal tanpa menyebutkan satu pun syarat berlakunya.</p>
  </details>

  <details>
  <summary><h3>D. Menjelaskan batas bawah $LB$ ke manajemen</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menjelaskan batas bawah $LB$ ke manajemen pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memakai $LB$ sebagai argumen objektif ketika target selesai melampaui kapasitas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai $LB$ sebagai argumen objektif ketika target selesai melampaui kapasitas fisik.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan jelas antara optimum teoretis ($LB$) dan target yang diminta. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah membuktikan kapan jadwal sudah maksimal secara urutan dan perbaikan lebih lanjut membutuhkan kapasitas tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Target } \lt LB \implies \text{mustahil dicapai hanya dengan mengubah urutan}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika manajemen menuntut 5 pekerjaan selesai dalam 25 jam padahal $LB=38$ jam, tunjukkan bahwa secara matematis tidak ada urutan mana pun yang mampu menembus angka tersebut. <strong>Latihan:</strong> Sebutkan dua opsi kapasitas nyata jika target 25 jam memang wajib dipenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari revisi jadwal sia-sia yang tidak mungkin berhasil.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kembali hasil Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan angka $LB$ seolah dijamin ada jadwal yang tepat sama dengannya.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tuntas Cabang 04</h3></summary>
  <p><strong>Catatan:</strong> Subbab Ringkasan tuntas Cabang 04 pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menutup seluruh perjalanan belajar dari pemrograman dinamis hingga penjadwalan multimesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup seluruh perjalanan belajar dari pemrograman dinamis hingga penjadwalan multimesin.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 26 (PD umum) $\to$ Buku 27 ($F2$ eksak Johnson) $\to$ Buku 28 ($F_m$ heuristik). Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga buku membentuk satu rangkaian utuh pemodelan optimasi bertahap dan penjadwalan produksi yang saling melengkapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Cabang 04 lengkap: Jaringan, Proyek, PD, } F2, \text{ dan } F_m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Masalah skala kecil berstruktur tahap diselesaikan PD (Buku 26), dua mesin diselesaikan eksak Johnson (Buku 27), dan $m$ mesin diselesaikan Palmer/CDS/NEH (Buku 28). <strong>Latihan:</strong> Pilih satu persoalan kerja nyata Anda dan tentukan buku mana dari Cabang 04 yang paling tepat dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengakhiri rangkaian metodologi sebelum studi kasus akhir Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kesinambungan narasi seluruh seri Matematika Terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih algoritma paling rumit ketika solusi lebih sederhana sudah menjamin optimum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Multimesin (4 Mesin, 5 Pekerjaan)</h2></summary>
<p><strong>Catatan:</strong> Eksekusi menyeluruh kasus 4 mesin dari data mentah, Palmer, CDS, NEH, eksak, hingga rekomendasi operasional.</p>

  <details>
  <summary><h3>A. Data mentah dan batas bawah</h3></summary>
  <p><strong>Catatan:</strong> Subbab Data mentah dan batas bawah pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: memaparkan matriks waktu proses 4 mesin × 5 pekerjaan serta perhitungan beban dan $LB$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaparkan matriks waktu proses 4 mesin × 5 pekerjaan serta perhitungan beban dan $LB$.</p>
  <h4>Poin bahasan</h4>
  <p>Data terverifikasi Python; total beban per mesin dan per pekerjaan. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus ini menguji seluruh algoritma Buku 28 pada satu dataset yang konsisten dan mudah diaudit ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>L = [25, 22, 25, 25], \qquad LB = 38.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dataset {'J1': (5, 4, 6, 3), 'J2': (2, 6, 3, 7), 'J3': (8, 2, 5, 6), 'J4': (4, 7, 4, 5), 'J5': (6, 3, 7, 4)} memiliki beban mesin $L = [25, 22, 25, 25]$ jam dan batas bawah tiap mesin $[38, 33, 36, 36]$, sehingga batas bawah global $LB = 38$ jam. <strong>Latihan:</strong> Periksa kembali nilai $LB_1$ dan $LB_4$ secara manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Semua nilai angka pada bab ini disinkronkan langsung dari skrip Python.</p>
  <h4>Keterkaitan</h4>
  <p>Titik awal bagi perbandingan keempat metode pada subbab 18.B–18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati pengecekan beban mesin sebelum menjalankan heuristik.</p>
  </details>

  <details>
  <summary><h3>B. Hasil Palmer dan CDS</h3></summary>
  <p><strong>Catatan:</strong> Subbab Hasil Palmer dan CDS pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: merangkum skor kemiringan Palmer serta ketiga tahap mesin maya CDS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum skor kemiringan Palmer serta ketiga tahap mesin maya CDS.</p>
  <h4>Poin bahasan</h4>
  <p>Palmer 1 urutan; CDS 3 kandidat ($z=1,2,3$) dengan evaluasi mesin asli. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan keduanya menunjukkan kekuatan evaluasi multi-agregasi CDS terhadap bobot tunggal Palmer.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}^{\text{Palmer}} \text{ vs } C_{\max}^{\text{CDS}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Palmer menghasilkan urutan <code>J2-J4-J5-J3-J1</code> ($C_{\max}=40$ jam). CDS menghasilkan tahap 1=40, tahap 2=41, tahap 3=43; pemenang tahap $z=1$: <code>J2-J4-J3-J5-J1</code> ($C_{\max}=40$ jam). <strong>Latihan:</strong> Verifikasi perhitungan skor Palmer untuk pekerjaan <code>J2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga keterlacakan setiap kandidat CDS.</p>
  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan NEH pada subbab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan hasil tahap CDS yang kalah.</p>
  </details>

  <details>
  <summary><h3>C. Hasil NEH dan validasi eksak</h3></summary>
  <p><strong>Catatan:</strong> Subbab Hasil NEH dan validasi eksak pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menjalankan penyisipan bertahap NEH lalu membandingkannya dengan optimum eksak dari 120 permutasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan penyisipan bertahap NEH lalu membandingkannya dengan optimum eksak dari 120 permutasi.</p>
  <h4>Poin bahasan</h4>
  <p>Total evaluasi NEH hanya 14 jadwal parsial dibanding 120 permutasi penuh. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji banding eksak memastikan berapa persen akurasi sebenarnya yang dicapai NEH pada studi kasus ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}^{\text{NEH}} \text{ vs } C_{\max}^* \text{ (brute force)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> NEH menghasilkan <code>J2-J5-J4-J3-J1</code> dengan makespan $C_{\max}=38$ jam. Pencarian eksak dari seluruh 120 permutasi memberi optimum $C_{\max}^*=38$ jam pada urutan <code>J2-J5-J4-J3-J1</code> (selisih NEH ke optimum: 0 jam / 0,0%). <strong>Latihan:</strong> Jalankan satu langkah <em>insertion</em> dari urutan NEH untuk melihat apakah bisa menyentuh optimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperlihatkan keandalan NEH hanya dengan sebagian kecil waktu hitung.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti konkret untuk rekomendasi portofolio di subbab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil NEH pasti selalu sama dengan eksak di setiap kasus.</p>
  </details>

  <details>
  <summary><h3>D. Tabel rekap perbandingan akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tabel rekap perbandingan akhir pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menampilkan seluruh hasil FCFS, Palmer, CDS, NEH, Eksak, dan $LB$ dalam satu perbandingan rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menampilkan seluruh hasil FCFS, Palmer, CDS, NEH, Eksak, dan $LB$ dalam satu perbandingan rapi.</p>
  <h4>Poin bahasan</h4>
  <p>Metrik: urutan, $C_{\max}$, selisih ke optimum, <em>gap</em> ke $LB$. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekap akhir memudahkan pembaca melihat secara seketika berapa jam yang berhasil dihemat oleh setiap tingkat kecanggihan metode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Hemat terbesar vs FCFS} = C_{\max}^{\text{FCFS}} - C_{\max}^*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> FCFS <code>J1-J2-J3-J4-J5</code>=41 | Palmer <code>J2-J4-J5-J3-J1</code>=40 | CDS <code>J2-J4-J3-J5-J1</code>=40 | NEH <code>J2-J5-J4-J3-J1</code>=38 | Eksak <code>J2-J5-J4-J3-J1</code>=38 | $LB=38$. <strong>Latihan:</strong> Hitung utilisasi rata-rata lini $\bar{U}$ untuk jadwal terbaik tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Disajikan dalam format laporan siap pakai.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung rekomendasi tindakan pada subbab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan urutan pemenang tanpa menyertakan <em>baseline</em> FCFS.</p>
  </details>

  <details>
  <summary><h3>E. Jadwal rilis lantai produksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab Jadwal rilis lantai produksi pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menerjemahkan urutan NEH menjadi tabel waktu mulai–selesai lengkap untuk ke-4 mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan urutan NEH menjadi tabel waktu mulai–selesai lengkap untuk ke-4 mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar terverifikasi dari <code>tl_neh</code>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar rilis final memuat waktu pasti bagi setiap pekerjaan di tiap stasiun sehingga siap dieksekusi tanpa tafsir ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Rilis final: } \pi_{\text{NEH}} = (\text{terverifikasi bebas tumpang tindih}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cuplikan <code>tl_neh</code>: J2 berakhir di $M_4$ jam 18; J5 berakhir jam 22; pekerjaan terakhir J1 selesai tepat di jam 38. <strong>Latihan:</strong> Lengkapi seluruh 4 pasangan <code>[S, C]</code> bagi pekerjaan pertama dan terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh waktu mulai-selesai terverifikasi otomatis Python.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format baku penyampaian jadwal kepada kepala shift.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas jadwal tanpa mengecek kesiapan bahan baku sebelum jam 0.</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa akhir dan penutup</h3></summary>
  <p><strong>Catatan:</strong> Subbab Daftar periksa akhir dan penutup pada <em>Sequencing Multimesin dan Jadwal Produksi</em>: menutup Buku 28 sekaligus meresmikan selesainya seluruh Cabang 04.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup Buku 28 sekaligus meresmikan selesainya seluruh Cabang 04.</p>
  <h4>Poin bahasan</h4>
  <p>Cek 4 hal: asumsi, akurasi kode, evaluasi $LB$, dan rencana <em>rescheduling</em>. Rujukan: [S1] Campbell, Dudek, & Smith (1970), [S2] Nawaz, Enscore, & Ham (1983), [S3] Pinedo / Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan selesainya Buku 28, seluruh cakupan Cabang 04 (<em>Jaringan, Proyek, dan Pemrograman Dinamis</em>) dari Buku 23 hingga 28 telah tuntas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Buku 26 + Buku 27 + Buku 28} \implies \text{Cabang 04 Tuntas 100\%}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Ringkasan terverifikasi Python Buku 28: FCFS=41, Palmer=40, CDS=40, NEH=38, Eksak=38, dan $LB=38$. <strong>Latihan:</strong> Simpan skrip <code>eval_fm</code>, <code>palmer</code>, <code>cds</code>, dan <code>neh</code> sebagai pustaka kerja Anda untuk kasus penjadwalan berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh seri Cabang 04 Matematika Terapan.</p>
  <h4>Keterkaitan</h4>
  <p>Siap melangkah ke cabang berikutnya (<em>05. Model Antrean, Simulasi, dan Inventori</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan evaluasi pasca-shift untuk memperbarui matriks waktu proses nyata.</p>
  </details>

</details>

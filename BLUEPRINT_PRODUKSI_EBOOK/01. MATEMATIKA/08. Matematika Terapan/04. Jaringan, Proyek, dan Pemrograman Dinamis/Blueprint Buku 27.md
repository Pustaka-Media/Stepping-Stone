<h1>Sequencing Dua Mesin dan Urutan Optimal</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / 08. Matematika Terapan / 04. Jaringan, Proyek, dan Pemrograman Dinamis / Buku 27</p>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Buku 27 membahas penjadwalan dan pengurutan pekerjaan pada sistem dua mesin (flow shop $F2 \parallel C_{\max}$), aturan Johnson (1954), minimasi makespan dan waktu menganggur mesin, perluasan khusus tiga mesin yang dapat direduksi, serta aturan dasar mesin tunggal sebagai pembanding. Pemrograman dinamis umum dibahas pada Buku 26, sedangkan penjadwalan multimesin umum (Palmer, CDS, NEH, Gantt) menjadi cakupan Buku 28.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Johnson, S. M. (1954). Optimal two- and three-stage production schedules with setup times included. <em>Naval Research Logistics Quarterly</em>, 1, 61–68.</li>
  <li><strong>[S2]</strong> Pinedo, M. <em>Scheduling: Theory, Algorithms, and Systems</em> (bab Flow Shop &amp; Single Machine).</li>
  <li><strong>[S3]</strong> Baker, K. R. (1974). <em>Introduction to Sequencing and Scheduling</em>. John Wiley &amp; Sons.</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Urutan Pekerjaan</h2></summary>
<p><strong>Catatan:</strong> Pengenalan masalah pengurutan (sequencing), ukuran kinerja jadwal, dan hubungan antara urutan dan total waktu penyelesaian.</p>

  <details>
  <summary><h3>A. Pekerjaan menunggu mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pekerjaan menunggu mesin pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: membedakan istilah sequencing, penjadwalan (scheduling), dan aliran pekerjaan pada dua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan istilah sequencing, penjadwalan (scheduling), dan aliran pekerjaan pada dua mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan urutan relatif (sequencing) terhadap penentuan waktu mulai-selesai (scheduling); konsep antrean antar-mesin. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sequencing menetapkan permutasi urutan proses pekerjaan $\pi$, sedangkan scheduling memetakan waktu mulai $S_{i,j}$ dan selesai $C_{i,j}$ tiap operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi = (j_1, j_2, \dots, j_n), \quad C_{2, j_k} = \max(C_{1, j_k}, C_{2, j_{k-1}}) + p_{2, j_k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 5 pekerjaan {'J1': (5, 2), 'J2': (1, 6), 'J3': (9, 7), 'J4': (3, 8), 'J5': (10, 4)}, urutan FCFS menghasilkan makespan $C_{\max}=34$ jam dengan waktu menganggur $M_2$ sebesar 7 jam. <strong>Latihan:</strong> Hitung waktu selesai $J_1$ di $M_1$ dan $M_2$ bila mulai pada $t=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aliran searah M1 ke M2 tanpa lompat mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar konsep aliran dua mesin yang menjadi inti Bab 2 dan aturan Johnson di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap urutan tercepat di M1 selalu menghasilkan waktu selesai total tercepat.</p>
  </details>

  <details>
  <summary><h3>B. Waktu proses dan kesiapan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Waktu proses dan kesiapan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mendaftar parameter waktu proses deterministik, waktu datang, dan asumsi kesiapan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar parameter waktu proses deterministik, waktu datang, dan asumsi kesiapan mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu proses $p_{1,j}$ dan $p_{2,j}$; asumsi siap di $t=0$; waktu setup terserap dalam waktu proses. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu proses $p_{i,j} \gt 0$ menyatakan durasi pengerjaan pekerjaan $j$ pada mesin $i$ tanpa interupsi (<em>non-preemption</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\sum_{j=1}^n p_{1,j} = P_1, \qquad \sum_{j=1}^n p_{2,j} = P_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus 5 pekerjaan utama, total beban kerja $M_1$ adalah $P_1=28$ jam dan $M_2$ adalah $P_2=27$ jam. <strong>Latihan:</strong> Hitung selisih total beban kerja antara $M_1$ dan $M_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi waktu deterministik tetap; ketidakpastian stokastik tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi data dasar bagi perhitungan <em>lower bound</em> makespan di subbab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa waktu setup yang bergantung urutan memerlukan model berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Pengertian makespan $C_{\max}$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pengertian makespan $C_{\max}$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mendefinisikan makespan serta membedakannya dari rata-rata waktu alir dan keterlambatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan makespan serta membedakannya dari rata-rata waktu alir dan keterlambatan.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $C_{\max} = \max_j C_{2,j}$; tujuan pemanfaatan mesin tinggi. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Makespan adalah saat selesainya seluruh pekerjaan pada mesin terakhir, yaitu $C_{\max} = C_{2, [n]}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max} = \sum_{j=1}^n p_{2,j} + \sum_{k=1}^n I_{2,k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada urutan Johnson <code>J2-J4-J3-J5-J1</code>, $C_{\max} = 27 + 3 = 30$ jam. <strong>Latihan:</strong> Verifikasi hubungan $C_{\max} = P_2 + I_2$ pada urutan FCFS (34 vs 27+7).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kriteria $C_{\max}$; kriteria tardiness penuh dibahas sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung minimasi makespan dengan minimasi waktu menganggur $M_2$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan pengurangan makespan dengan pengurangan waktu menganggur mesin pertama ($M_1$).</p>
  </details>

  <details>
  <summary><h3>D. Batas bawah makespan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Batas bawah makespan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menghitung batas bawah teoretis (<em>lower bound</em>) untuk menilai seberapa dekat suatu jadwal terhadap ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas bawah teoretis (<em>lower bound</em>) untuk menilai seberapa dekat suatu jadwal terhadap ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Dua batas bawah alami: dari beban $M_1$ ditambah $p_2$ terkecil, dan dari $p_1$ terkecil ditambah beban $M_2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada urutan pada $F2$ yang mungkin menghasilkan makespan lebih kecil dari batas bawah teoretis berikut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LB = \max\left( P_1 + \min_j p_{2,j},\; \min_j p_{1,j} + P_2 \right).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 5 pekerjaan: $P_1 + \min p_2 = 28 + 2 = 30$, $\min p_1 + P_2 = 1 + 27 = 28$, sehingga $LB = 30$ jam. <strong>Latihan:</strong> Bandingkan hasil Johnson (30) terhadap batas bawah tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bawah berlaku untuk semua jadwal permutasi $F2 \parallel C_{\max}$.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada pengujian kualitas jadwal di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap masalah pasti memiliki jadwal yang tepat sama dengan $LB$.</p>
  </details>

  <details>
  <summary><h3>E. Notasi tiga bidang Graham</h3></summary>
  <p><strong>Catatan:</strong> Subbab Notasi tiga bidang Graham pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: membaca dan menulis klasifikasi baku masalah penjadwalan $\alpha \mid \beta \mid \gamma$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menulis klasifikasi baku masalah penjadwalan $\alpha \mid \beta \mid \gamma$.</p>
  <h4>Poin bahasan</h4>
  <p>Makna $F2 \parallel C_{\max}$, $1 \parallel \sum F_j$, dan $F_m \parallel C_{\max}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi Graham memadatkan lingkungan mesin ($\alpha$), kendala khusus ($\beta$), dan kriteria optimasi ($\gamma$) dalam satu kode baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>F2 \parallel C_{\max}: \text{ flow shop 2 mesin, tanpa kendala khusus, minimasi makespan}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kode $F2 \mid \text{perm} \mid C_{\max}$ menyatakan flow shop dua mesin dengan urutan pekerjaan identik pada kedua mesin dan sasaran minimasi makespan. <strong>Latihan:</strong> Tuliskan kode Graham untuk 1 mesin yang meminimalkan keterlambatan maksimum $L_{\max}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada notasi standar flow shop dan mesin tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah rujukan silang ke Buku 28 ($F_m \parallel C_{\max}$).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi kriteria optimasi $\gamma$ dengan kendala $\beta$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Asumsi Flow Shop Dua Mesin</h2></summary>
<p><strong>Catatan:</strong> Tujuh asumsi klasik Johnson agar solusi optimal terjamin dalam waktu $O(n \log n)$.</p>

  <details>
  <summary><h3>A. Aliran teknologi searah</h3></summary>
  <p><strong>Catatan:</strong> Subbab Aliran teknologi searah pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memeriksa syarat bahwa setiap pekerjaan wajib melewati $M_1$ lebih dulu lalu $M_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat bahwa setiap pekerjaan wajib melewati $M_1$ lebih dulu lalu $M_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Larangan pembalikan arah ($M_2 \to M_1$) pada model flow shop murni; pembedaan dengan job shop. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada flow shop murni, rute teknologi seluruh pekerjaan identik: $M_1 \to M_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Rute}(j) = (M_1, M_2) \quad \forall j \in \{1,\dots,n\}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bengkel bubut ($M_1$) diikuti gerinda ($M_2$) memenuhi aliran searah. Bila 1 dari 5 pekerjaan masuk gerinda lebih dulu, model berubah menjadi <em>job shop</em>. <strong>Latihan:</strong> Berikan satu contoh lini pengemasan yang memenuhi aliran $M_1 \to M_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>re-entrant flow shop</em> maupun <em>open shop</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat utama validitas aturan Johnson pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan Johnson secara langsung pada data bengkel yang rutenya bercampur.</p>
  </details>

  <details>
  <summary><h3>B. Penyangga antar-mesin tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Subbab Penyangga antar-mesin tak terbatas pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menjelaskan peran antrean antara $M_1$ dan $M_2$ serta arti kondisi <em>no-blocking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran antrean antara $M_1$ dan $M_2$ serta arti kondisi <em>no-blocking</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas buffer $B=\infty$; perbandingan dengan <em>blocking flow shop</em> ($B=0$). Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyangga tak terbatas memastikan pekerjaan yang selesai di $M_1$ langsung meninggalkan $M_1$ meskipun $M_2$ masih sibuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{1, j_{k+1}} = C_{1, j_k} \text{ selalu layak tanpa menunggu } M_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada urutan Johnson <code>J2-J4-J3-J5-J1</code>, waktu selesai $J_2$ di $M_1$ adalah 1 dan langsung masuk $M_2$, sementara antrean terjadi ketika $M_1$ selesai lebih cepat dari $M_2$. <strong>Latihan:</strong> Jelaskan apa yang terjadi pada $M_1$ bila buffer bernilai 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Buffer terbatas ($B \lt \infty$) mengubah kompleksitas masalah secara signifikan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait analisis waktu tunggu pekerjaan (WIP) pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan jadwal tanpa buffer selalu memiliki makespan sama dengan jadwal ber-buffer.</p>
  </details>

  <details>
  <summary><h3>C. Tanpa interupsi pekerjaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tanpa interupsi pekerjaan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menegaskan aturan <em>non-preemption</em> pada setiap mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegaskan aturan <em>non-preemption</em> pada setiap mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Operasi yang sudah dimulai wajib tuntas sebelum mesin menerima pekerjaan lain. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-preemption berarti selisih waktu selesai dan waktu mulai tepat sama dengan waktu proses: $C_{i,j} - S_{i,j} = p_{i,j}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{i,j} = S_{i,j} + p_{i,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pekerjaan $J_3$ dengan $p_{1,3}=9$ jam tidak boleh dihentikan di jam ke-4 demi mendahulukan $J_2$. <strong>Latihan:</strong> Sebutkan satu alasan teknis di lantai produksi yang melarang interupsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Model <em>preemptive</em> tidak dibahas pada buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin struktur matriks waktu selesai pada Bab 4 tetap sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Membelah waktu proses besar menjadi dua potongan kecil untuk memangkas waktu tunggu.</p>
  </details>

  <details>
  <summary><h3>D. Ketersediaan mesin terus-menerus</h3></summary>
  <p><strong>Catatan:</strong> Subbab Ketersediaan mesin terus-menerus pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami asumsi bahwa kedua mesin tersedia penuh tanpa kerusakan atau jeda istirahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami asumsi bahwa kedua mesin tersedia penuh tanpa kerusakan atau jeda istirahat.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak ada <em>breakdown</em>; kapasitas satu pekerjaan per mesin pada satu saat. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiap mesin hanya dapat mengerjakan paling banyak satu pekerjaan secara simultan di sepanjang horizon jadwal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Jumlah pekerjaan aktif pada } M_i(t) \le 1 \quad \forall t \ge 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $M_1$ sedang memproses $J_4$ selama jam 1–4, pekerjaan berikutnya paling cepat dimulai tepat pada $t=4$. <strong>Latihan:</strong> Bagaimana cara menyesuaikan jadwal bila ada jadwal perawatan rutin 1 jam di $M_2$?</p>
  <h4>Batas Cakupan</h4>
  <p>Perawatan terencana dan gangguan acak tidak masuk dalam teorema dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan jadwal dengan model keandalan pada Cabang 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar dua batang pekerjaan saling tumpang tindih pada baris mesin yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Jadwal permutasi optimal</h3></summary>
  <p><strong>Catatan:</strong> Subbab Jadwal permutasi optimal pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menjelaskan mengapa pada $F2 \parallel C_{\max}$ selalu terdapat jadwal optimal yang urutannya sama di kedua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pada $F2 \parallel C_{\max}$ selalu terdapat jadwal optimal yang urutannya sama di kedua mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang pencarian permutasi $n!$ vs jadwal umum $(n!)^2$; kecukupan permutasi untuk $m=2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada flow shop dua mesin, membiarkan urutan di $M_2$ sama persis dengan urutan di $M_1$ tidak pernah memperburuk makespan optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi_{M_1}^<em> = \pi_{M_2}^</em> \implies \text{ruang solusi cukup } n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=10$ pekerjaan, jumlah jadwal permutasi adalah $10! = 3.628.800$ (dibanding $(10!)^2$), namun aturan Johnson menemukan yang optimal dalam beberapa perbandingan saja. <strong>Latihan:</strong> Hitung nilai $n!$ untuk $n=12$ dan bandingkan terhadap $10!$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat cukup permutasi ini hanya selalu berlaku untuk $m=2$ dan $m=3$ pada kriteria $C_{\max}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sah bagi representasi urutan tunggal $\pi$ sepanjang buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jadwal permutasi juga selalu optimal untuk 4 mesin atau lebih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Algoritma dan Aturan Johnson</h2></summary>
<p><strong>Catatan:</strong> Derivasi, dua bentuk algoritma Johnson (1954), penanganan seri, dan kompleksitas $O(n \log n)$.</p>

  <details>
  <summary><h3>A. Bentuk 1: pemilihan waktu terkecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab Bentuk 1: pemilihan waktu terkecil pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menjalankan prosedur klasik pengisian slot dari ujung kiri dan ujung kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur klasik pengisian slot dari ujung kiri dan ujung kanan.</p>
  <h4>Poin bahasan</h4>
  <p>Cari $\min_{i,j} p_{i,j}$; jika di $M_1$ taruh paling awal, jika di $M_2$ taruh paling akhir. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk 1 menempatkan pekerjaan bermesin-1 cepat di depan dan bermesin-2 cepat di belakang untuk mencegah <em>starvation</em> $M_2$ di awal dan <em>tail</em> panjang di akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{min } p_{1,j} \to \text{slot kiri}; \qquad \text{min } p_{2,j} \to \text{slot kanan}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 5 pekerjaan {'J1': (5, 2), 'J2': (1, 6), 'J3': (9, 7), 'J4': (3, 8), 'J5': (10, 4)}, waktu terkecil adalah $p_{1,2}=1$ ($J_2$ ke slot 1), lalu $p_{2,1}=2$ ($J_1$ ke slot 5), $p_{1,4}=3$ ($J_4$ ke slot 2), $p_{2,5}=4$ ($J_5$ ke slot 4), tersisa $J_3$ di slot 3: urutan <code>J2-J4-J3-J5-J1</code>. <strong>Latihan:</strong> Terapkan Bentuk 1 pada data 4 pekerjaan {'A': (4, 5), 'B': (2, 1), 'C': (6, 4), 'D': (3, 7)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk $F2 \parallel C_{\max}$.</p>
  <h4>Keterkaitan</h4>
  <p>Bentuk 2 di subbab berikutnya menghasilkan jadwal yang setara secara optimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menaruh pekerjaan bermesin-2 terkecil ke ujung kiri alih-alih ujung kanan.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk 2: partisi himpunan A dan B</h3></summary>
  <p><strong>Catatan:</strong> Subbab Bentuk 2: partisi himpunan A dan B pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengurutkan pekerjaan melalui pemisahan dua himpunan $A=\{p_1 \le p_2\}$ dan $B=\{p_1 \gt p_2\}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan pekerjaan melalui pemisahan dua himpunan $A=\{p_1 \le p_2\}$ dan $B=\{p_1 \gt p_2\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Urutkan $A$ menaik menurut $p_1$; urutkan $B$ menurun menurut $p_2$; gabungkan $A$ diikuti $B$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk 2 membagi pekerjaan berdasarkan perbandingan internal waktu proses kedua mesin sehingga mudah diprogram dalam $O(n \log n)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>A = \{j : p_{1,j} \le p_{2,j}\} \uparrow p_{1,j}, \quad B = \{j : p_{1,j} \gt p_{2,j}\} \downarrow p_{2,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 5 pekerjaan: $A=\{J_2(1,6), J_4(3,8)\}$ (urut $p_1$: $J_2, J_4$) dan $B=\{J_3(9,7), J_5(10,4), J_1(5,2)\}$ (urut $p_2$ turun: $J_3, J_5, J_1$). Hasil gabung <code>J2-J4-J3-J5-J1</code> persis sama! <strong>Latihan:</strong> Terapkan Bentuk 2 pada {'A': (4, 5), 'B': (2, 1), 'C': (6, 4), 'D': (3, 7)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Kedua bentuk memiliki jaminan optimalitas yang identik.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan secara luas pada perangkat lunak penjadwalan dan analisis teoretis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan himpunan $B$ secara menaik (bukan menurun) menurut $p_2$.</p>
  </details>

  <details>
  <summary><h3>C. Aturan pemecah seri (tie-breaking)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Aturan pemecah seri (tie-breaking) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menangani kondisi dua waktu proses bernilai sama tanpa mengorbankan makespan optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kondisi dua waktu proses bernilai sama tanpa mengorbankan makespan optimal.</p>
  <h4>Poin bahasan</h4>
  <p>Seri antar-pekerjaan di $M_1$, seri di $M_2$, maupun seri $p_{1,j} = p_{2,j}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila terjadi nilai seri, penempatan bebas ke salah satu sisi sah secara makespan optimal, tetapi jadwal berbeda dapat memiliki rata-rata waktu alir berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>p_{1,i} = p_{2,i} \implies i \text{ boleh ditempatkan di } A \text{ maupun } B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika ada $J_x(4,4)$ dan $J_y(4,2)$, menaruh $J_x$ di $A$ menghasilkan slot lebih awal dibanding menaruhnya di $B$, tetapi $C_{\max}$ tetap optimal. <strong>Latihan:</strong> Jelaskan bagaimana memilih urutan terbaik di antara dua jadwal optimal seri menggunakan kriteria <em>mean flow time</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kesetaraan makespan sambil membuka peluang optimasi kriteria kedua.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait evaluasi multi-kriteria pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nilai seri membuat algoritma Johnson kehilangan jaminan optimalitas.</p>
  </details>

  <details>
  <summary><h3>D. Kompleksitas waktu $O(n \log n)$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Kompleksitas waktu $O(n \log n)$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menganalisis mengapa algoritma Johnson sangat cepat dibanding enumerasi faktorial $n!$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis mengapa algoritma Johnson sangat cepat dibanding enumerasi faktorial $n!$.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya pengurutan dua partisi $O(n \log n)$; bandingkan dengan $n!$ untuk $n=10, 12, 20$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk 2 Johnson didominasi oleh proses pengurutan (<em>sorting</em>), sehingga kompleksitas waktunya adalah $O(n \log n)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T(n) = O(n) + O(|A| \log |A|) + O(|B| \log |B|) = O(n \log n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $n=12$, enumerasi penuh butuh $12! = 479.001.600$ evaluasi, sedangkan Johnson cukup melakukan sekitar $12 \log_2 12 \approx 43$ perbandingan. <strong>Latihan:</strong> Perkirakan rasio perbandingan Johnson dibanding enumerasi pada $n=15$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kompleksitas polinomial ini tidak berlaku lagi begitu mesin menjadi 3 buah secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa Buku 28 beralih ke heuristik untuk $m \ge 3$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan iterasi pencarian $\min$ naif $O(n^2)$ tanpa sadar bisa dibuat $O(n \log n)$.</p>
  </details>

  <details>
  <summary><h3>E. Contoh komparasi Johnson vs FCFS</h3></summary>
  <p><strong>Catatan:</strong> Subbab Contoh komparasi Johnson vs FCFS pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menghitung penghematan makespan dan waktu menganggur dari penggunaan aturan Johnson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan makespan dan waktu menganggur dari penggunaan aturan Johnson.</p>
  <h4>Poin bahasan</h4>
  <p>Selisih absolut dan persentase penurunan $C_{\max}$ dan $I_2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan terhadap urutan datang pertama dilayani pertama (FCFS) menunjukkan nilai ekonomi langsung dari pengurutan optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\Delta C_{\max} = C_{\max}(\text{FCFS}) - C_{\max}(\text{Johnson}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> FCFS <code>J1-J2-J3-J4-J5</code> memberi $C_{\max}=34$ jam ($I_2=7$), sedangkan Johnson <code>J2-J4-J3-J5-J1</code> memberi $C_{\max}=30$ jam ($I_2=3$): hemat 4 jam atau 11,8%. <strong>Latihan:</strong> Hitung efisiensi pemanfaatan $M_2$ ($P_2/C_{\max}$) pada kedua urutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penghematan riil bergantung pada sebaran waktu proses tiap kumpulan pesanan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar teknik tabel evaluasi lengkap di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur efisiensi dari $P_1/C_{\max}$ alih-alih $P_2/C_{\max}$ saat menganalisis $M_2$.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan pseudokode Johnson</h3></summary>
  <p><strong>Catatan:</strong> Subbab Ringkasan pseudokode Johnson pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menuliskan algoritma Bentuk 2 dalam langkah terstruktur siap implementasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan algoritma Bentuk 2 dalam langkah terstruktur siap implementasi.</p>
  <h4>Poin bahasan</h4>
  <p>Masukan daftar tuple $(j, p_{1,j}, p_{2,j})$; keluaran urutan optimal $\pi^*$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pseudokode yang bersih mencegah kesalahan indeks dan memudahkan pengujian otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{return } \text{sort}(A, p_1\uparrow) + \text{sort}(B, p_2\downarrow).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan 3 baris Python <code>A = sorted(...)</code>, <code>B = sorted(..., reverse=True)</code>, <code>seq = A + B</code>, waktu eksekusi untuk 10.000 pekerjaan selesai di bawah 10 milidetik. <strong>Latihan:</strong> Tambahkan satu baris pemeriksaan untuk memastikan tidak ada waktu proses bernilai negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada logika algoritma inti tanpa antarmuka grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung sebagai subrutin dalam algoritma CDS pada Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyimpan urutan pemetaan nama pekerjaan asli setelah pengurutan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Tabel Waktu Selesai dan Idle Time</h2></summary>
<p><strong>Catatan:</strong> Perhitungan baris demi baris waktu masuk, waktu keluar, dan waktu menganggur di kedua mesin.</p>

  <details>
  <summary><h3>A. Rumus rekursif $C_{1,k}$ dan $C_{2,k}$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Rumus rekursif $C_{1,k}$ dan $C_{2,k}$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menghitung waktu selesai kumulatif pada kedua mesin tanpa gambar Gantt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu selesai kumulatif pada kedua mesin tanpa gambar Gantt.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $C_{1,k} = C_{1,k-1} + p_{1,[k]}$ dan $C_{2,k} = \max(C_{1,k}, C_{2,k-1}) + p_{2,[k]}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pekerjaan ke-$k$ baru dapat masuk ke mesin 2 apabila ia sudah selesai di mesin 1 <strong>dan</strong> mesin 2 sudah kosong dari pekerjaan sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{2,k} = \max(C_{1,k}, C_{2,k-1}), \quad C_{2,k} = S_{2,k} + p_{2,[k]}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada awal urutan Johnson: $J_2(1,6)$ selesai di $M_1$ jam 1 lalu $M_2$ jam $1+6=7$; berikutnya $J_4(3,8)$ selesai di $M_1$ jam $4$ lalu masuk $M_2$ jam $\max(4,7)=7$ dan selesai jam $15$. <strong>Latihan:</strong> Lanjutkan perhitungan untuk $J_3, J_5,$ dan $J_1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada jadwal tanpa buffer terbatas dan tanpa jeda istirahat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format tabel audit utama di seluruh contoh Bab 4–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $C_{2,k-1}$ saja tanpa mengecek apakah $C_{1,k} \gt C_{2,k-1}$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung waktu menganggur $M_2$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menghitung waktu menganggur $M_2$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mendeteksi seluruh selisih jeda waktu tunggu pada mesin kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi seluruh selisih jeda waktu tunggu pada mesin kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $I_{2,k} = \max(0, C_{1,k} - C_{2,k-1})$ termasuk jeda awal $I_{2,1} = p_{1,[1]}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu menganggur mesin kedua adalah penjumlahan seluruh celah ketika $M_2$ menunggu pekerjaan berikutnya dari $M_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_2 = \sum_{k=1}^n I_{2,k} = C_{\max} - \sum_{j=1}^n p_{2,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada <code>J2-J4-J3-J5-J1</code>, jeda awal $I_{2,1} = p_{1,2} = 1$ jam dan tidak ada jeda lagi setelahnya, sehingga total $I_2=3$ jam. <strong>Latihan:</strong> Verifikasi jumlah $I_2$ pada urutan FCFS (7 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan jeda pasca-selesai ($C_{\max} - C_{1,[n]}$) pada $M_1$ sebagai $I_2$.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan secara aljabar bahwa meminimalkan $C_{\max}$ ekuivalen dengan meminimalkan $I_2$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung waktu menganggur awal $M_2$ sebelum pekerjaan pertama selesai di $M_1$.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung waktu tunggu WIP</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menghitung waktu tunggu WIP pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menghitung durasi pekerjaan menunggu di penyangga antara $M_1$ dan $M_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung durasi pekerjaan menunggu di penyangga antara $M_1$ dan $M_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $W_k = S_{2,k} - C_{1,k} = \max(0, C_{2,k-1} - C_{1,k})$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $C_{2,k-1} \gt C_{1,k}$, pekerjaan selesai lebih awal di $M_1$ dan menunggu sebagai persediaan setengah jadi (<em>work-in-process</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W_k = \max(0, C_{2,k-1} - C_{1,k}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $J_4$ pada urutan Johnson, $C_{1,4}=4$ dan $S_{2,4}=7$, sehingga $J_4$ menunggu selama 3 jam di antrean penyangga. <strong>Latihan:</strong> Hitung total waktu tunggu seluruh 5 pekerjaan pada urutan Johnson.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi kapasitas antrean cukup menampung seluruh WIP puncak.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pengendalian biaya simpan antar-stasiun.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan waktu menganggur mesin $I_2$ dengan waktu tunggu pekerjaan $W_k$.</p>
  </details>

  <details>
  <summary><h3>D. Tingkat utilisasi mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tingkat utilisasi mesin pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengukur persentase waktu produktif kedua mesin sepanjang makespan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur persentase waktu produktif kedua mesin sepanjang makespan.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $U_1 = P_1/C_{\max}$ dan $U_2 = P_2/C_{\max}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Utilisasi menilai efisiensi aset; semakin dekat ke 100%, semakin sedikit waktu mesin yang terbuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>U_1 = \frac{P_1}{C_{\max}}, \qquad U_2 = \frac{P_2}{C_{\max}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada urutan Johnson <code>J2-J4-J3-J5-J1</code> ($C_{\max}=30$): $U_1 = 28/30 = 93,3\%$ dan $U_2 = 27/30 = 90,0\%$. <strong>Latihan:</strong> Bandingkan utilisasi $M_2$ tersebut terhadap FCFS.</p>
  <h4>Batas Cakupan</h4>
  <p>Utilisasi dihitung terhadap total makespan jadwal, bukan jam kerja harian penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menyajikan KPI di laporan eksekutif Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan utilisasi lebih dari 100% akibat salah pembagi.</p>
  </details>

  <details>
  <summary><h3>E. Cek silang konsistensi tabel</h3></summary>
  <p><strong>Catatan:</strong> Subbab Cek silang konsistensi tabel pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memverifikasi bahwa tidak ada angka salah hitung pada baris mana pun dalam tabel jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa tidak ada angka salah hitung pada baris mana pun dalam tabel jadwal.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga uji wajib: $C_{1,[n]}=P_1$, $C_{2,[n]}=P_2+I_2$, dan $S_{2,k} \ge C_{1,k}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit tiga persamaan identitas menjamin tabel waktu selesai sah secara fisik dan matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{1,[n]} = P_1 \;\land\; C_{2,[n]} = P_2 + I_2 \;\land\; \forall k: S_{2,k} \ge C_{1,k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cek akhir <code>J2-J4-J3-J5-J1</code>: $C_{1,[5]}=28$ (cocok $P_1$), $C_{2,[5]}=30 = 27+3$ (cocok $P_2+I_2$). <strong>Latihan:</strong> Lakukan uji silang yang sama pada kasus 4 pekerjaan <code>D-A-C-B</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit dasar untuk jadwal deterministik $F2$.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi akurasi sebelum menggambar diagram Gantt di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan pembuatan laporan tanpa memverifikasi identitas $P_2+I_2=C_{\max}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Diagram Gantt Dua Mesin</h2></summary>
<p><strong>Catatan:</strong> Visualisasi jadwal secara horizontal untuk mendeteksi bottleneck, jeda menganggur, dan jalur kritis.</p>

  <details>
  <summary><h3>A. Anatomi Gantt dua baris</h3></summary>
  <p><strong>Catatan:</strong> Subbab Anatomi Gantt dua baris pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menyusun sumbu waktu horizontal dengan baris $M_1$ di atas dan $M_2$ di bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sumbu waktu horizontal dengan baris $M_1$ di atas dan $M_2$ di bawah.</p>
  <h4>Poin bahasan</h4>
  <p>Batang operasi sepanjang $p_{i,j}$; arsiran blok untuk waktu menganggur $I_2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Gantt menampilkan mulai, durasi, selesai, dan jeda antar-mesin dalam satu pandangan visual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Lebar batang}(i, j) = C_{i,j} - S_{i,j} = p_{i,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada skala 1 kotak = 1 jam, baris $M_1$ terisi rapat dari jam 0 sampai 28, sedangkan baris $M_2$ memiliki kotak kosong di jam 0–1 lalu terisi penuh sampai jam 30. <strong>Latihan:</strong> Gambar sketsa Gantt untuk 4 pekerjaan kasus {jobs4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Visualisasi terbaik untuk $n \le 15$ pekerjaan pada satu halaman.</p>
  <h4>Keterkaitan</h4>
  <p>Diperluas ke $m$ baris mesin pada Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memberi tanda waktu jeda kosong sehingga $M_2$ tampak seolah mulai di $t=0$.</p>
  </details>

  <details>
  <summary><h3>B. Membaca jalur kritis Gantt</h3></summary>
  <p><strong>Catatan:</strong> Subbab Membaca jalur kritis Gantt pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menelusuri rantai operasi tanpa jeda dari $t=0$ di $M_1$ hingga $t=C_{\max}$ di $M_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri rantai operasi tanpa jeda dari $t=0$ di $M_1$ hingga $t=C_{\max}$ di $M_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Titik transisi kritis di mana $C_{1,k} = S_{2,k}$; pengaruh keterlambatan pada titik kritis. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur kritis pada Gantt adalah rangkaian operasi yang penundaannya 1 jam langsung menambah $C_{\max}$ sebesar 1 jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Transfer kritis terjadi bila } C_{1,k} \ge C_{2,k-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada <code>J2-J4-J3-J5-J1</code>, transfer kritis terjadi tepat pada pekerjaan pertama $J_2$ (jam 1 di $M_1$ langsung masuk jam 1 di $M_2$), sehingga keterlambatan $J_2$ di $M_1$ otomatis memperpanjang $C_{\max}$. <strong>Latihan:</strong> Identifikasi operasi mana pada $M_1$ yang memiliki kelonggaran (<em>slack</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Identifikasi jalur kritis spesifik untuk satu jadwal permutasi.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan konsep lintasan terpanjang pada DAG di Buku 26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap operasi di $M_1$ selalu kritis terhadap makespan.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi kemacetan (bottleneck)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Deteksi kemacetan (bottleneck) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengenali mesin mana yang membatasi laju keluaran sistem berdasarkan pola ruang kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mesin mana yang membatasi laju keluaran sistem berdasarkan pola ruang kosong.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $M_2$ sering menunggu, $M_1$ adalah <em>bottleneck</em>; jika WIP menumpuk, $M_2$ adalah <em>bottleneck</em>. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mesin <em>bottleneck</em> memiliki beban kerja lebih besar sehingga menjadi penentu utama durasi makespan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_1 \gt P_2 \implies M_1 \text{ cenderung bottleneck}; \quad P_2 \gt P_1 \implies M_2 \text{ cenderung bottleneck}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 5 pekerjaan ($P_1=28$, $P_2=27$), $M_1$ memiliki total kerja 7 jam lebih lama daripada $M_2$, sehingga perhatian perbaikan proses difokuskan ke $M_1$. <strong>Latihan:</strong> Apa dampak mempercepat $J_3$ di $M_2$ sebesar 2 jam terhadap makespan?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rata-rata beban jangka pendek per batch.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu keputusan investasi kapasitas pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginvestasikan lembur di mesin non-bottleneck yang tidak memangkas makespan.</p>
  </details>

  <details>
  <summary><h3>D. Menandai titik handover</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menandai titik handover pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menambahkan panah penghubung antara akhir batang $M_1$ dan awal batang $M_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan panah penghubung antara akhir batang $M_1$ dan awal batang $M_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Pencegahan kesalahan visual $S_{2,j} \lt C_{1,j}$; kejelasan antrean. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panah <em>handover</em> menegaskan kendala presedensi fisik bahwa operasi 2 tidak boleh mulai sebelum operasi 1 tuntas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Panah } (M_1, j) \to (M_2, j) \text{ wajib mengarah ke kanan atau vertikal.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $J_4$, panah berangkat dari $t=4$ ($M_1$) ke kanan menuju $t=7$ ($M_2$), menandakan antrean selama 3 jam. <strong>Latihan:</strong> Periksa apakah ada panah mengarah ke kiri (mustahil secara fisik).</p>
  <h4>Batas Cakupan</h4>
  <p>Berguna saat memeriksa jadwal hasil susunan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel audit pada subbab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan $M_2$ mulai bersamaan dengan $M_1$ tanpa proses <em>lot-streaming</em>.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan dua Gantt sejajar</h3></summary>
  <p><strong>Catatan:</strong> Subbab Membandingkan dua Gantt sejajar pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menumpuk diagram Gantt FCFS dan Johnson dengan skala sumbu waktu identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menumpuk diagram Gantt FCFS dan Johnson dengan skala sumbu waktu identik.</p>
  <h4>Poin bahasan</h4>
  <p>Skala sumbu harus sama persis agar penghematan visual akurat dan tidak menyesatkan. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan visual berdampingan memperjelas di mana waktu menganggur berhasil dihilangkan oleh pengurutan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Skala sumbu } t \in [0, \max(C_{\max}^{\text{FCFS}}, C_{\max}^{\text{Johnson}})].</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dengan sumbu sama 0–34 jam, batang terakhir <code>J2-J4-J3-J5-J1</code> berhenti lebih awal di 30 jam, menyisakan ruang kosong 4 jam di ujung kanan untuk menerima batch berikutnya. <strong>Latihan:</strong> Tuliskan satu kalimat narasi eksekutif dari perbandingan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan untuk presentasi perbaikan operasi ke manajemen.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk perbandingan metode di Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan skala otomatis berbeda untuk dua grafik pembanding.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti Optimalitas Aturan Johnson</h2></summary>
<p><strong>Catatan:</strong> Argumen pertukaran berdekatan (<em>adjacent pairwise interchange</em>) yang membuktikan keoptimalan aturan Johnson.</p>

  <details>
  <summary><h3>A. Metode pertukaran berdekatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Metode pertukaran berdekatan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami teknik bukti <em>exchange argument</em> pada dua pekerjaan berurutan $i$ dan $j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami teknik bukti <em>exchange argument</em> pada dua pekerjaan berurutan $i$ dan $j$.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan jadwal $S = (\dots, i, j, \dots)$ dan $S' = (\dots, j, i, \dots)$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika menukar dua pekerjaan bersebelahan yang melanggar urutan Johnson tidak pernah menambah waktu selesai akhir, maka urutan Johnson pasti optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}(S') \le C_{\max}(S) \text{ bila } \min(p_{1,j}, p_{2,i}) \le \min(p_{1,i}, p_{2,j}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $i=(5,2)$ dan $j=(1,6)$ bersebelahan sebagai $(i,j)$, maka $\min(1,2)=1 \le \min(5,6)=5$, sehingga menukar menjadi $(j,i)$ memperbaiki atau mempertahankan makespan. <strong>Latihan:</strong> Uji ketaksamaan Johnson untuk pasangan $i=(3,8)$ dan $j=(9,7)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti berlaku khusus untuk fungsi tujuan $C_{\max}$ pada $F2$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin hasil Johnson bukan sekadar heuristik melainkan optimum global.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketaksamaan pertukaran cukup dicek pada rata-rata waktu proses.</p>
  </details>

  <details>
  <summary><h3>B. Syarat tidak merusak sisa jadwal</h3></summary>
  <p><strong>Catatan:</strong> Subbab Syarat tidak merusak sisa jadwal pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menunjukkan mengapa waktu selesai sub-pasangan $(i,j)$ menentukan dampaknya ke pekerjaan selanjutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan mengapa waktu selesai sub-pasangan $(i,j)$ menentukan dampaknya ke pekerjaan selanjutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu mulai pekerjaan setelah pasangan di $M_1$ tetap ($p_{1,i}+p_{1,j}$); di $M_2$ hanya bergantung pada $C_{2}$ pasangan. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total beban di $M_1$ bersifat komutatif sehingga seluruh efek pertukaran hanya terjadi pada $C_{2}$ pekerjaan kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{2}(i, j) = t_1 + p_{1,i} + p_{1,j} + p_{2,j} + \max(0,\; t_2 - t_1 - p_{1,i},\; p_{2,i} - p_{1,j}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $(i,j)$ memiliki $C_2=14$ dan setelah ditukar $(j,i)$ memiliki $C_2=12$, seluruh pekerjaan sesudahnya mulai paling tidak sama cepat atau 2 jam lebih awal. <strong>Latihan:</strong> Jelaskan mengapa $C_1$ pekerjaan ketiga tidak pernah berubah akibat pertukaran dua pekerjaan sebelumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk sistem tanpa kendala <em>due date</em> maupun biaya simpan spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti penurunan rumus Johnson (1954).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku $t_2 - t_1$ ketika membandingkan pasangan di tengah jadwal.</p>
  </details>

  <details>
  <summary><h3>C. Tiga kasus analisis pasangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tiga kasus analisis pasangan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memeriksa tiga kasus partisi $(A,A)$, $(B,B)$, dan $(A,B)$ pada Bentuk 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tiga kasus partisi $(A,A)$, $(B,B)$, dan $(A,B)$ pada Bentuk 2.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus 1: keduanya di $A$; Kasus 2: keduanya di $B$; Kasus 3: satu di $A$ satu di $B$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ketiga kasus, ketaksamaan Johnson $\min(p_{1,i}, p_{2,j}) \le \min(p_{1,j}, p_{2,i})$ selalu terpenuhi saat mengikuti aturan partisi Bentuk 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Di } A: p_{1,i} \le p_{1,j} \le p_{2,j}; \quad \text{Di } B: p_{2,j} \le p_{2,i} \lt p_{1,i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $i=J_2(1,6) \in A$ dan $j=J_4(3,8) \in A$: $p_{1,i}=1 \le 3=p_{1,j}$, maka $\min(1,8)=1 \le \min(3,6)=3$ (sah!). <strong>Latihan:</strong> Uji ketaksamaan untuk kasus $i \in A$ dan $j \in B$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecekan transitif mencegah siklus preferensi.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan kesetaraan penuh Bentuk 1 dan Bentuk 2 Johnson.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi elemen $B$ mendahului $A$ pada akhir urutan.</p>
  </details>

  <details>
  <summary><h3>D. Konsep pekerjaan komposit</h3></summary>
  <p><strong>Catatan:</strong> Subbab Konsep pekerjaan komposit pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menggabungkan dua pekerjaan berurutan menjadi satu pekerjaan ekuivalen (<em>composite job</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan dua pekerjaan berurutan menjadi satu pekerjaan ekuivalen (<em>composite job</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $p_{[1:2]} = p_1 + \max(0, p_2 - q_1)$ dan $q_{[1:2]} = \max(0, q_1 - p_2) + q_2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pekerjaan berurutan menghasilkan waktu menganggur identik terhadap sisa jadwal dengan satu pekerjaan komposit tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>p_{[1:2]} = p_{1,1} + \max(0, p_{1,2} - p_{2,1}), \quad q_{[1:2]} = \max(0, p_{2,1} - p_{1,2}) + p_{2,2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Menggabungkan $J_2(1,6)$ dan $J_4(3,8)$ memberi $p=1+\max(0,3-6)=1$ dan $q=\max(0,6-3)+8=11$, jadi komposit $(1,11)$! <strong>Latihan:</strong> Gabungkan komposit $(1,11)$ tersebut dengan $J_3(9,7)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan pada pembuktian dan analisis sensitivitas jadwal.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan ke analisis relokasi sumber daya pada literatur lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Sekadar menjumlahkan $(p_1+p_2, q_1+q_2)$ saat menghitung komposit.</p>
  </details>

  <details>
  <summary><h3>E. Kapan aturan Johnson batal</h3></summary>
  <p><strong>Catatan:</strong> Subbab Kapan aturan Johnson batal pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengenali pelanggaran asumsi yang membuat aturan Johnson tidak lagi menjamin optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pelanggaran asumsi yang membuat aturan Johnson tidak lagi menjamin optimum.</p>
  <h4>Poin bahasan</h4>
  <p>Penambahan mesin ke-3 umum; tujuan meminimalkan <em>mean flow time</em> atau <em>tardiness</em>. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Johnson hanya menjamin optimal untuk kriteria $C_{\max}$ pada dua mesin (atau reduksi khusus tiga mesin).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>F2 \parallel \sum C_j \text{ dan } F3 \parallel C_{\max} \text{ bersifat NP-hard (bukan } O(n\log n)\text{)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila sasaran diganti menjadi meminimalkan keterlambatan maksimum $L_{\max}$ dengan tenggat ketat, urutan Johnson bisa melanggar tenggat pekerjaan mendesak. <strong>Latihan:</strong> Sebutkan satu modifikasi nyata di pabrik yang membatalkan keoptimalan Johnson.</p>
  <h4>Batas Cakupan</h4>
  <p>Peringatan batas guna mencegah penerapan aturan secara membabi buta.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan kuat mempelajari metode multimesin di Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan Johnson untuk mengurutkan tenggat pelanggan (EDD).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kasus Khusus Tiga Mesin (Reduksi Johnson)</h2></summary>
<p><strong>Catatan:</strong> Syarat dominasi mesin tengah yang memungkinkan masalah 3 mesin diselesaikan persis oleh aturan Johnson.</p>

  <details>
  <summary><h3>A. Syarat dominasi mesin tengah</h3></summary>
  <p><strong>Catatan:</strong> Subbab Syarat dominasi mesin tengah pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memeriksa apakah mesin kedua $M_2$ didominasi oleh $M_1$ atau $M_3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah mesin kedua $M_2$ didominasi oleh $M_1$ atau $M_3$.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat cukup: $\min_j p_{1,j} \ge \max_j p_{2,j}$ <strong>atau</strong> $\min_j p_{3,j} \ge \max_j p_{2,j}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila salah satu syarat dominasi terpenuhi, $M_2$ tidak pernah menjadi <em>bottleneck</em> sehingga tiga mesin dapat dipadatkan menjadi dua mesin maya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\min_j p_{1,j} \ge \max_j p_{2,j} \quad \text{atau} \quad \min_j p_{3,j} \ge \max_j p_{2,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada data 4 pekerjaan {'P1': (6, 2, 5), 'P2': (8, 3, 4), 'P3': (5, 1, 7), 'P4': (7, 2, 6)}: $\min p_1 = 5 \ge \max p_2 = 3$, sehingga syarat dominasi terpenuhi! <strong>Latihan:</strong> Periksa apakah $\min p_3 \ge \max p_2$ juga terpenuhi pada data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merupakan syarat cukup (bukan syarat perlu).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 27 langsung ke masalah multimesin Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Mereduksi 3 mesin menjadi 2 mesin maya tanpa memeriksa syarat dominasi terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi mesin maya G dan H</h3></summary>
  <p><strong>Catatan:</strong> Subbab Konstruksi mesin maya G dan H pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: membentuk waktu proses baru $G_j = p_{1,j} + p_{2,j}$ dan $H_j = p_{2,j} + p_{3,j}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk waktu proses baru $G_j = p_{1,j} + p_{2,j}$ dan $H_j = p_{2,j} + p_{3,j}$.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan pasangan bersebelahan $(M_1+M_2)$ dan $(M_2+M_3)$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mesin maya menggabungkan beban awal dan akhir sambil menyertakan pengaruh mesin tengah yang tidak dominan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>G_j = p_{1,j} + p_{2,j}, \qquad H_j = p_{2,j} + p_{3,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk $P_1(6,2,5)$ diperoleh $(G_1, H_1) = (8, 7)$; $P_2(8,3,4) \to (11,7)$; $P_3(5,1,7) \to (6,8)$; $P_4(7,2,6) \to (9,8)$. <strong>Latihan:</strong> Terapkan aturan Johnson pada keempat pasangan $(G_j, H_j)$ tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tepat digunakan hanya setelah syarat subbab 7.A lulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cikal bakal gagasan agregasi mesin pada algoritma CDS di Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Membentuk $(p_1, p_3)$ saja dengan membuang $p_2$ seluruhnya.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi makespan asli 3 mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Evaluasi makespan asli 3 mesin pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menghitung ulang makespan sesungguhnya menggunakan waktu proses asli $(p_1, p_2, p_3)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ulang makespan sesungguhnya menggunakan waktu proses asli $(p_1, p_2, p_3)$.</p>
  <h4>Poin bahasan</h4>
  <p>Jangan memakai makespan mesin maya sebagai jawaban akhir. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan optimal diambil dari mesin maya, tetapi nilai makespan sejati wajib dievaluasi kembali pada ketiga mesin asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{3,k} = \max(C_{2,k}, C_{3,k-1}) + p_{3,[k]}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Urutan Johnson maya menghasilkan <code>P3-P4-P1-P2</code>. Evaluasi pada 3 mesin asli memberikan makespan sejati $C_{\max} = 33$ jam. <strong>Latihan:</strong> Bandingkan nilai ini terhadap makespan urutan <code>P1-P2-P3-P4</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib dilakukan agar angka $p_2$ tidak terhitung dua kali di hasil akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Aturan yang sama juga berlaku pada heuristik CDS di Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan makespan dari tabel $(G,H)$ yang lebih besar karena menghitung $M_2$ ganda.</p>
  </details>

  <details>
  <summary><h3>D. Mengapa reduksi tetap sah</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mengapa reduksi tetap sah pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami secara intuitif bahwa $M_2$ tidak menciptakan antrean penyumbat tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami secara intuitif bahwa $M_2$ tidak menciptakan antrean penyumbat tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap pekerjaan yang keluar dari $M_1$ langsung selesai di $M_2$ sebelum pekerjaan berikutnya tiba (atau sebaliknya terhadap $M_3$). Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $\min p_1 \ge \max p_2$, $M_2$ selalu sempat menyelesaikan pekerjaannya sebelum $M_1$ selesai memproses pekerjaan berikut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Selalu } p_{1,[k+1]} \ge p_{2,[k]} \implies \text{bebas antrean di } M_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Durasi terpendek $M_1$ (5 jam) masih lebih lama daripada durasi terpanjang $M_2$ (3 jam), sehingga tidak pernah ada penumpukan sebelum $M_2$. <strong>Latihan:</strong> Jelaskan logika serupa untuk kasus $\min p_3 \ge \max p_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila hanya rata-rata $p_1$ yang lebih besar dari rata-rata $p_2$.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat wajib perbandingan nilai ekstrem ($\min$ vs $\max$), bukan rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\bar{p}_1 \ge \bar{p}_2$ sebagai pengganti $\min p_1 \ge \max p_2$.</p>
  </details>

  <details>
  <summary><h3>E. Gagal dominasi dan alternatifnya</h3></summary>
  <p><strong>Catatan:</strong> Subbab Gagal dominasi dan alternatifnya pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menentukan langkah saat kedua syarat dominasi 3 mesin sama-sama gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan langkah saat kedua syarat dominasi 3 mesin sama-sama gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Beralih ke <em>branch and bound</em> (kecil) atau heuristik CDS/Palmer/NEH (besar). Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $M_2$ berpotensi menjadi <em>bottleneck</em>, tidak ada lagi aturan urutan tertutup $O(n \log n)$ yang menjamin optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\min p_1 \lt \max p_2 \;\land\; \min p_3 \lt \max p_2 \implies \text{gunakan CDS/NEH atau B&B}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $P_2$ memiliki $p_2=7$ (lebih besar dari $\min p_1=5$ dan $\min p_3=4$), syarat gagal dan jadwal wajib diuji dengan heuristik CDS (2 masalah maya) atau <em>branch and bound</em>. <strong>Latihan:</strong> Sebutkan satu risiko jika tetap memaksakan reduksi tunggal pada data gagal dominasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Jembatan langsung menuju pembahasan utama Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas batas wewenang Buku 27 terhadap Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil reduksi tunggal selalu optimal meski syarat gagal.</p>
  </details>

  <details>
  <summary><h3>F. Analogi pada 3 stasiun layanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Analogi pada 3 stasiun layanan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menerapkan uji dominasi pada contoh praktis tiga stasiun dapur, bengkel, atau cetak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji dominasi pada contoh praktis tiga stasiun dapur, bengkel, atau cetak.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh nyata: potong ($M_1$) $\to$ inspeksi cepat ($M_2$) $\to$ pengepakan ($M_3$). Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stasiun inspeksi atau pengeringan singkat sering memenuhi kondisi dominasi sehingga jadwal produksi 3 tahap tetap bisa dioptimalkan dengan Johnson.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Operasi inspeksi singkat di tengah } \implies \text{reduksi Johnson layak diuji.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila waktu potong 10–20 menit, inspeksi 2–4 menit, dan pengepakan 8–15 menit, maka $\min M_1=10 \ge \max M_2=4$ lulus sempurna! <strong>Latihan:</strong> Berikan satu contoh lini industri makanan yang tidak lulus dominasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu pembaca memindai kelayakan aturan Johnson di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan 3 mesin sebelum beralih ke mesin tunggal pembanding.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan waktu perpindahan fisik antar-stasiun jika nilainya setara durasi inspeksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pembanding Aturan Mesin Tunggal</h2></summary>
<p><strong>Catatan:</strong> Meninjau aturan SPT, EDD, dan LPT pada 1 mesin agar pembaca tidak mencampuradukkan kriteria $F2$ dengan $1 \parallel \gamma$.</p>

  <details>
  <summary><h3>A. Aturan SPT (Shortest Processing Time)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Aturan SPT (Shortest Processing Time) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengurutkan pekerjaan berdasarkan waktu proses terpendek untuk meminimalkan rata-rata waktu alir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan pekerjaan berdasarkan waktu proses terpendek untuk meminimalkan rata-rata waktu alir.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus rata-rata waktu alir $\bar{F} = \frac{1}{n} \sum C_j$; SPT optimal untuk $1 \parallel \bar{F}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SPT mendahulukan pekerjaan terpendek sehingga banyak pekerjaan selesai cepat dan rata-rata antrean turun minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>p_{[1]} \le p_{[2]} \le \dots \le p_{[n]} \implies \min \bar{F}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 4 pekerjaan tunggal [('A', 4, 9), ('B', 2, 6), ('C', 6, 12), ('D', 3, 7)]: SPT (<code>B-D-A-C</code>) menghasilkan $\bar{F}=7,75$ jam, mengalahkan EDD (7,75) dan LPT (11,00). <strong>Latihan:</strong> Hitung rata-rata waktu tunggu $\bar{W} = \bar{F} - \bar{p}$ untuk SPT.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku optimal untuk 1 mesin tanpa bobot prioritas.</p>
  <h4>Keterkaitan</h4>
  <p>Sering dipakai sebagai <em>tie-breaker</em> pada jadwal flow shop.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira SPT selalu meminimalkan keterlambatan maksimum ($L_{\max}$).</p>
  </details>

  <details>
  <summary><h3>B. Aturan EDD (Earliest Due Date)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Aturan EDD (Earliest Due Date) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengurutkan pekerjaan menurut tenggat paling awal untuk meminimalkan keterlambatan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan pekerjaan menurut tenggat paling awal untuk meminimalkan keterlambatan maksimum.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $L_j = C_j - d_j$ dan $L_{\max} = \max_j L_j$; EDD optimal untuk $1 \parallel L_{\max}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EDD mendahulukan pekerjaan bertenggat paling dekat sehingga keterlambatan terburuk selalu paling kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>d_{[1]} \le d_{[2]} \le \dots \le d_{[n]} \implies \min L_{\max}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada data 4 pekerjaan, EDD menghasilkan $L_{\max}=3$ jam (total tardiness 3), sama atau lebih baik daripada LPT ($L_{\max}=9$). <strong>Latihan:</strong> Periksa apakah urutan SPT juga kebetulan memiliki $L_{\max}=3$ pada data ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak selalu meminimalkan <em>jumlah</em> pekerjaan terlambat (gunakan algoritma Moore-Hodgson).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu perbandingan ketika pelanggan menetapkan tenggat ketat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan <em>lateness</em> negatif (lebih cepat dari tenggat) dengan <em>tardiness</em>.</p>
  </details>

  <details>
  <summary><h3>C. Aturan LPT (Longest Processing Time)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Aturan LPT (Longest Processing Time) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengenal peran LPT untuk menyeimbangkan beban pada mesin paralel identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal peran LPT untuk menyeimbangkan beban pada mesin paralel identik.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa LPT buruk untuk rata-rata waktu alir di 1 mesin namun bagus untuk <em>load balancing</em>. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LPT menaruh pekerjaan terlama di awal agar pekerjaan kecil dapat mengisi celah kosong di akhir jadwal paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>p_{[1]} \ge p_{[2]} \ge \dots \ge p_{[n]}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Di 1 mesin, LPT memberi $\bar{F}=11,00$ jam (terburuk di antara ketiganya!), jauh lebih tinggi dari SPT (7,75). <strong>Latihan:</strong> Jelaskan mengapa LPT justru membantu saat tersedia 2 mesin identik paralel.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembanding penting untuk menghindari kesalahan urutan.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu membedakan mesin paralel terhadap mesin seri ($F2$).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai LPT untuk meminimalkan antrean rata-rata pada satu kasir.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan dengan bobot (WSPT)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Hubungan dengan bobot (WSPT) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memperkenalkan aturan rasio $p_j/w_j$ ketika pekerjaan memiliki nilai prioritas berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkenalkan aturan rasio $p_j/w_j$ ketika pekerjaan memiliki nilai prioritas berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Mengurutkan menaik menurut $p_j/w_j$ meminimalkan $\sum w_j C_j$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WSPT (<em>Weighted SPT</em>) memberi prioritas lebih tinggi kepada pekerjaan cepat yang bernilai atau berbiaya tunda besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\frac{p_{[1]}}{w_{[1]}} \le \frac{p_{[2]}}{w_{[2]}} \le \dots \le \frac{p_{[n]}}{w_{[n]}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $A$ butuh 4 jam dengan bobot 4 ($p/w=1$) dan $B$ butuh 2 jam dengan bobot 1 ($p/w=2$), maka WSPT mendahulukan $A$ sebelum $B$. <strong>Latihan:</strong> Hitung $\sum w_j C_j$ untuk urutan $(A,B)$ dibanding $(B,A)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada 1 mesin tanpa <em>release date</em> berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan bila perusahaan menerapkan denda keterlambatan harian berbeda.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan menurut bobot $w_j$ terbesar tanpa membagi dengan durasi $p_j$.</p>
  </details>

  <details>
  <summary><h3>E. Matriks pemilihan aturan dasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab Matriks pemilihan aturan dasar pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: merangkum aturan optimal satu mesin vs dua mesin seri dalam satu panduan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum aturan optimal satu mesin vs dua mesin seri dalam satu panduan cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan kriteria $\to$ algoritma optimal. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu aturan urutan tunggal yang mengoptimalkan semua metrik sekaligus; pilih sesuai kriteria bisnis utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Pilih aturan berdasar } (\alpha, \gamma): F2\|C_{\max} \to \text{Johnson};\; 1\|\bar{F} \to \text{SPT};\; 1\|L_{\max} \to \text{EDD}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 4 pekerjaan tunggal di atas, $C_{\max}=15$ konstan untuk <em>semua</em> urutan di 1 mesin, namun $\bar{F}$ bervariasi dari {idn(spt_avg,2)} sampai {idn(lpt_avg,2)} jam! <strong>Latihan:</strong> Jelaskan mengapa makespan selalu konstan pada 1 mesin tanpa setup bergantung urutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Acuan cepat sebelum melangkah ke kasus khusus dua mesin lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi istilah metrik di Bab 9–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengurutan 1 mesin dapat memperkecil makespan total $P$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat Khusus dan Percepatan Johnson</h2></summary>
<p><strong>Catatan:</strong> Kondisi cukup kapan pengurutan penuh tidak perlu dilakukan dan kasus ekstrem dua mesin.</p>

  <details>
  <summary><h3>A. Dominasi total $M_1$ atas $M_2$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Dominasi total $M_1$ atas $M_2$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengenali situasi ketika hampir seluruh waktu kerja berada pada mesin pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi ketika hampir seluruh waktu kerja berada pada mesin pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $P_2 \le P_1 - p_{\max}$, antrean $M_2$ sering kosong; fokus cukup di ekor jadwal. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika beban $M_1$ jauh melampaui $M_2$, hanya beberapa pekerjaan terakhir di himpunan $B$ yang memengaruhi makespan akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_2 \le P_1 - \max_j p_{2,j} \implies \text{sebagian besar urutan awal bebas.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $M_1$ memproses setiap barang 10 jam dan $M_2$ hanya 1–2 jam, maka urutan apa pun memberi makespan mendekati $P_1 + \min p_2$. <strong>Latihan:</strong> Hitung selisih makespan maksimum dan minimum pada 3 pekerjaan $(10,1),(10,2),(10,2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Meningkatkan kecepatan penjadwalan saat satu mesin sangat dominan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sifat keluwesan (<em>flexibility</em>) jadwal di sekitar optimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pekerjaan terakhir yang bisa menentukan ekor $p_2$.</p>
  </details>

  <details>
  <summary><h3>B. Dominasi total $M_2$ atas $M_1$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Dominasi total $M_2$ atas $M_1$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengenali situasi cermin di mana $M_2$ jauh lebih berat dibanding $M_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi cermin di mana $M_2$ jauh lebih berat dibanding $M_1$.</p>
  <h4>Poin bahasan</h4>
  <p>Fokus cukup pada pekerjaan awal di himpunan $A$ agar $M_2$ mulai secepat mungkin. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $M_2$ adalah <em>bottleneck</em> berat, kunci optimasi terletak pada memilih pekerjaan pembuka ber-$p_1$ terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>P_1 \le P_2 - \max_j p_{1,j} \implies \text{fokus urutan di awal himpunan } A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $p_1$ semua 1–2 jam dan $p_2$ semua 10 jam, cukup letakkan pekerjaan ber-$p_1=1$ di slot 1 dan urutan sisanya tidak mengubah makespan akhir. <strong>Latihan:</strong> Buktikan klaim tersebut untuk 3 pekerjaan $(2,10),(1,10),(2,10)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memberi ruang kebebasan untuk mengoptimalkan <em>due date</em> pada pekerjaan sisanya.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi simetri maju-mundur pada Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menghabiskan waktu mengurutkan ekor jadwal padahal $M_2$ tak pernah menganggur lagi.</p>
  </details>

  <details>
  <summary><h3>C. Simetri pembalikan (reversibility)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Simetri pembalikan (reversibility) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami bahwa membalik mesin dan membalik urutan menghasilkan makespan sama persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bahwa membalik mesin dan membalik urutan menghasilkan makespan sama persis.</p>
  <h4>Poin bahasan</h4>
  <p>Tukar $(p_{1,j}, p_{2,j}) \to (p_{2,j}, p_{1,j})$ dan balik urutan $\pi \to \pi^R$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat pembalikan (<em>reversibility</em>) pada $F2 \parallel C_{\max}$ menyatakan makespan urutan $\pi$ pada $(M_1,M_2)$ sama dengan makespan urutan terbalik $\pi^R$ pada $(M_2,M_1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}(\pi; M_1, M_2) = C_{\max}(\pi^R; M_2, M_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Urutan Johnson <code>J2-J4-J3-J5-J1</code> pada 5 pekerjaan memberi makespan 30; membalik mesin dan urutan menjadi <code>J1-J5-J3-J4-J2</code> juga menghasilkan 30 jam persis. <strong>Latihan:</strong> Verifikasi sifat pembalikan untuk kasus 4 pekerjaan {'A': (4, 5), 'B': (2, 1), 'C': (6, 4), 'D': (3, 7)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat berguna untuk membuktikan teorema batas dan simetri jadwal.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada penurunan sifat cepat aturan Johnson terbaru.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik mesin tanpa ikut membalik urutan pekerjaan.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung waktu bebas ubah urutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menghitung waktu bebas ubah urutan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memanfaatkan kebebasan urutan di bagian tengah jadwal untuk memenuhi preferensi pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan kebebasan urutan di bagian tengah jadwal untuk memenuhi preferensi pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>Penempatan pekerjaan bernilai $p_1$ dan $p_2$ seimbang tanpa merusak $C_{\max}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi optimal ganda pada $F2$ memberi kesempatan memenuhi target lain (seperti <em>due date</em> atau warna cat serupa) secara gratis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Cek } C_{\max}(\pi') = C_{\max}(\pi^*) \text{ setelah penukaran lokal.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika menukar dua pekerjaan berdekatan di tengah tidak menambah jeda $I_2$, makespan tetap optimal sambil mendahulukan pelanggan prioritas. <strong>Latihan:</strong> Periksa apakah menukar $J_4$ dan $J_3$ pada <code>{'-'.join(seq_j5)}</code> mengubah $C_{\max}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan lokal wajib diuji ulang pada tabel waktu selesai.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung optimasi sekunder pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pertukaran lokal tanpa mengecek ulang batas $C_{\max}$.</p>
  </details>

  <details>
  <summary><h3>E. Contoh waktu proses nol ($p_{i,j}=0$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Contoh waktu proses nol ($p_{i,j}=0$) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menangani pekerjaan yang melewati salah satu mesin saja ($p_1=0$ atau $p_2=0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani pekerjaan yang melewati salah satu mesin saja ($p_1=0$ atau $p_2=0$).</p>
  <h4>Poin bahasan</h4>
  <p>Pekerjaan dengan $p_1=0$ masuk paling depan; pekerjaan dengan $p_2=0$ masuk paling belakang. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Johnson tetap bekerja mulus terhadap nilai nol karena otomatis menempatkannya di ujung ekstrem jadwal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>p_{1,j}=0 \implies j \text{ pertama}; \qquad p_{2,j}=0 \implies j \text{ terakhir}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pekerjaan inspeksi saja $(0, 5)$ langsung ditaruh di posisi 1 sehingga $M_2$ bekerja tanpa jeda awal $I_{2,1}=0$! <strong>Latihan:</strong> Di mana posisi optimal untuk pekerjaan pengepakan tanpa $M_2$ yaitu $(4, 0)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada lingkungan flow shop fleksibel sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keluwesan algoritma Johnson pada data bengkel nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang pekerjaan ber-$p=0$ sebelum penjadwalan lalu lupa memasukkannya kembali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Waktu Setup Terpisah dan Transportasi</h2></summary>
<p><strong>Catatan:</strong> Perluasan praktis ketika waktu setel (<em>setup</em>) terpisah dari waktu proses atau ada waktu angkut (<em>transfer time</em>).</p>

  <details>
  <summary><h3>A. Setup tak bergantung urutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Setup tak bergantung urutan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menambahkan waktu setel tetap (<em>sequence-independent setup</em>) ke dalam waktu proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan waktu setel tetap (<em>sequence-independent setup</em>) ke dalam waktu proses.</p>
  <h4>Poin bahasan</h4>
  <p>Cukup definisikan $p'_{i,j} = s_{i,j} + p_{i,j}$ lalu jalankan Johnson. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama waktu setup tidak bergantung pada pekerjaan sebelumnya, setup dapat diserap langsung ke waktu proses tanpa merusak keoptimalan Johnson.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>p'_{i,j} = s_{i,j} + p_{i,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $J_1$ butuh proses 5 jam dan setup 1 jam di $M_1$, gunakan $p'_{1,1}=6$ jam. <strong>Latihan:</strong> Jelaskan apakah <em>anticipated setup</em> (setup sebelum barang datang) juga dapat ditangani sama persis.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah bila setup bersifat <em>attached</em> (tidak bisa dikerjakan saat mesin kosong menunggu barang).</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan menuju kasus <em>time lag</em> pada subbab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyerap setup yang bergantung urutan (<em>changeover</em> warna) ke dalam $p'_{i,j}$.</p>
  </details>

  <details>
  <summary><h3>B. Waktu tunda transportasi (time lag)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Waktu tunda transportasi (time lag) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memasukkan durasi pengangkutan $t_j$ dari $M_1$ ke $M_2$ ke dalam model Johnson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan durasi pengangkutan $t_j$ dari $M_1$ ke $M_2$ ke dalam model Johnson.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi $p'_{1,j} = p_{1,j} + t_j$ dan $p'_{2,j} = p_{2,j} + t_j$ untuk urutan. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model Mitten (1959) menunjukkan <em>time lag</em> deterministik antar-mesin dapat diolah lewat pasangan waktu proses bayangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{2,j} \ge C_{1,j} + t_j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila perpindahan $M_1 \to M_2$ butuh 1 jam untuk semua barang, tambahkan $t_j=1$ ke kedua kolom waktu saat mencari urutan, lalu evaluasi makespan asli dengan jeda +1 jam. <strong>Latihan:</strong> Apa dampaknya terhadap makespan bila $t_j$ bertambah 2 jam seragam?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada waktu transfer yang independen dari kapasitas troli.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan cara konstruksi mesin maya di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $t_j$ berlebih saat mengevaluasi waktu selesai akhir.</p>
  </details>

  <details>
  <summary><h3>C. Waktu datang berbeda (release date)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Waktu datang berbeda (release date) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menjelaskan mengapa kedatangan pekerjaan tak serentak ($r_j \gt 0$) menyulitkan model $F2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kedatangan pekerjaan tak serentak ($r_j \gt 0$) menyulitkan model $F2$.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $S_{1,j} = \max(r_j, C_{1,k-1})$;Johnson tidak lagi selalu optimal. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran tanggal rilis berbeda membuat $F2 \mid r_j \mid C_{\max}$ menjadi NP-hard.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{1,k} = \max(r_{[k]}, C_{1,k-1}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $J_2(1,6)$ baru tiba jam 5 ($r_2=5$), menaruhnya di slot 1 justru membuat $M_1$ dan $M_2$ menganggur 5 jam di awal! <strong>Latihan:</strong> Usulkan satu heuristik sederhana untuk mengurutkan pekerjaan saat $r_j$ berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkenalkan batas nyata pemakaian Johnson di pabrik <em>make-to-order</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan dibutuhkannya penjadwalan ulang dinamis (<em>rolling horizon</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa $J_2$ di posisi 1 walau bahan bakunya baru tiba sore hari.</p>
  </details>

  <details>
  <summary><h3>D. Setup bergantung urutan (<em>changeover</em>)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Setup bergantung urutan (<em>changeover</em>) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengenali dampak biaya/waktu ganti jenis produk terhadap urutan optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dampak biaya/waktu ganti jenis produk terhadap urutan optimal.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan batch sejenis (<em>family scheduling</em>) sebelum atau sesudah Johnson. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila pergantian produk merah ke putih butuh pembersihan 2 jam, mengurutkan hanya dengan Johnson dapat memicu terlalu banyak pembersihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{i,k} = S_{i,k} + s_{[k-1],[k]} + p_{i,[k]}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dua kali pembersihan ekstra sebesar 2 jam langsung menambah 4 jam, jauh lebih besar daripada selisih 1 jam antar-urutan. <strong>Latihan:</strong> Kapan lebih baik mengelompokkan produk sejenis daripada menjalankan Johnson murni?</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus umum <em>sequence-dependent setup</em> bersifat NP-hard.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk industri cat, makanan, dan farmasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan matriks waktu ganti cetakan (<em>die changeover</em>) di lapangan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa kesiapan data lapangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Daftar periksa kesiapan data lapangan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memvalidasi apakah data pabrik nyata layak diolah oleh aturan Johnson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi apakah data pabrik nyata layak diolah oleh aturan Johnson.</p>
  <h4>Poin bahasan</h4>
  <p>Cek 4 hal: aliran searah, waktu tetap, siap di $t=0$, setup independen. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi asumsi mencegah rekomendasi jadwal yang secara teoretis indah tetapi gagal dijalankan di lantai produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Layak Johnson} \iff \text{searah} \land \text{deterministik} \land (r_j=0) \land \text{independen}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika 3 dari 4 syarat lulus dan hanya ada transfer konstan 15 menit, model masih sangat akurat memakai penyesuaian <em>time lag</em>. <strong>Latihan:</strong> Evaluasi kesiapan data satu bengkel lokal pilihan Anda memakai daftar periksa ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai gerbang kendali mutu sebelum eksekusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi sebelum membahas masalah multi-kriteria di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan data mentah tanpa memeriksa waktu rilis bahan baku.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kriteria Ganda dan Trade-Off Jadwal</h2></summary>
<p><strong>Catatan:</strong> Menilai jadwal Johnson tidak hanya dari makespan, tetapi juga <em>mean flow time</em>, WIP, dan keterlambatan.</p>

  <details>
  <summary><h3>A. Makespan vs rata-rata waktu alir</h3></summary>
  <p><strong>Catatan:</strong> Subbab Makespan vs rata-rata waktu alir pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menunjukkan bahwa urutan terbaik untuk $C_{\max}$ belum tentu terbaik untuk $\bar{F}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa urutan terbaik untuk $C_{\max}$ belum tentu terbaik untuk $\bar{F}$.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian $F_j = C_{2,j}$ dan $\bar{F} = \frac{1}{n} \sum C_{2,j}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Meminimalkan rata-rata waktu alir mengurangi waktu tinggal pekerjaan di pabrik, tetapi kadang menaikkan makespan total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\bar{F} = \frac{1}{n} \sum_{j=1}^n C_{2,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada <code>J2-J4-J3-J5-J1</code>, pekerjaan panjang $J_3(9,7)$ berada di tengah. Memindahkannya lebih belakang mungkin menurunkan $\bar{F}$, meski berisiko menaikkan $C_{\max}$ di atas 30. <strong>Latihan:</strong> Hitung $\bar{F}$ untuk jadwal Johnson <code>J2-J4-J3-J5-J1</code> dari tabel waktu selesai.</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu menyeimbangkan efisiensi mesin terhadap kepuasan pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait konsep <em>bicriteria scheduling</em> dalam literatur Pinedo [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan satu urutan tunggal selalu mengoptimalkan $C_{\max}$ dan $\bar{F}$ bersamaan.</p>
  </details>

  <details>
  <summary><h3>B. Memantau jumlah pekerjaan terlambat</h3></summary>
  <p><strong>Catatan:</strong> Subbab Memantau jumlah pekerjaan terlambat pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menghitung <em>lateness</em> ($L_j$), <em>tardiness</em> ($T_j$), dan jumlah terlambat ($n_T$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>lateness</em> ($L_j$), <em>tardiness</em> ($T_j$), dan jumlah terlambat ($n_T$).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $T_j = \max(0, C_{2,j} - d_j)$ dan $n_T = \sum \mathbf{1}_{T_j \gt 0}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator ketepatan waktu pengiriman sangat krusial bila kontrak pelanggan memuat penalti keterlambatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>T_j = \max(0, C_{2,j} - d_j), \qquad L_{\max} = \max_j (C_{2,j} - d_j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika tenggat $J_2$ adalah jam 10 dan selesai jam 7, maka $L_2=-3$ (lebih awal 3 jam) dan $T_2=0$. <strong>Latihan:</strong> Hitung total tardiness jika semua 5 pekerjaan memiliki tenggat seragam jam 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk optimasi tardiness murni di $F2$, diperlukan heuristik atau <em>branch and bound</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan diskusi layanan pelanggan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai <em>lateness</em> negatif untuk menutupi keterlambatan pekerjaan lain.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan jadwal optimal sekunder</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pemilihan jadwal optimal sekunder pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menggunakan kriteria kedua ($ar{F}$ atau $L_{\max}$) sebagai pemecah seri antar-jadwal Johnson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan kriteria kedua ($ar{F}$ atau $L_{\max}$) sebagai pemecah seri antar-jadwal Johnson.</p>
  <h4>Poin bahasan</h4>
  <p>Hanya membandingkan urutan yang sama-sama menghasilkan $C_{\max}^*$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi leksikografis menjaga makespan tetap minimum sambil memperbaiki metrik layanan sebagai prioritas kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi^<em> = \arg\min_{\pi: C_{\max}(\pi) = C_{\max}^</em>} \bar{F}(\pi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika dua jadwal seri sama-sama memberi $C_{\max}=29$ jam tetapi jadwal A memberi $\bar{F}=17,2$ jam vs jadwal B memberi $\bar{F}=18,4$ jam, pilih jadwal A. <strong>Latihan:</strong> Jelaskan kapan prioritas utama sebaiknya dibalik ke $L_{\max}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sederhana diterapkan saat muncul nilai seri di aturan Johnson.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan penanganan seri pada subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai metrik sekunder sebelum memastikan makespan tidak melambung.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung inventori setengah jadi (WIP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menghitung inventori setengah jadi (WIP) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menghubungkan total waktu alir terhadap rata-rata jumlah pekerjaan di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan total waktu alir terhadap rata-rata jumlah pekerjaan di lantai produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Aplikasi Hukum Little: $\overline{\text{WIP}} = \frac{\sum F_j}{C_{\max}}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Little mengaitkan langsung rata-rata stok setengah jadi dengan durasi tinggal setiap pekerjaan di sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\overline{\text{WIP}} = \frac{\sum_{j=1}^n C_{2,j}}{C_{\max}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila total waktu selesai 5 pekerjaan sebesar 90 jam dalam makespan 30 jam, rata-rata terdapat $90/30 = 3,0$ pekerjaan aktif di lantai produksi. <strong>Latihan:</strong> Hitung nilai $\overline{\text{WIP}}$ untuk jadwal Johnson <code>{'-'.join(seq_j5)}</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan deterministik per batch untuk evaluasi relatif antar-jadwal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke teori antrean pada Cabang 05.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $\sum C_{2,j}$ dengan $n$ alih-alih $C_{\max}$ ketika mencari WIP rata-rata.</p>
  </details>

  <details>
  <summary><h3>E. Matriks skor pembandingan jadwal</h3></summary>
  <p><strong>Catatan:</strong> Subbab Matriks skor pembandingan jadwal pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menyajikan ringkasan perbandingan FCFS, Johnson, SPT-$M_1$, dan EDD dalam satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan ringkasan perbandingan FCFS, Johnson, SPT-$M_1$, dan EDD dalam satu tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom wajib: urutan, $C_{\max}$, $I_2$, $\bar{F}$, $U_2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel komparasi multi-metrik membuat pertukaran manfaat antar-aturan terlihat objektif dan transparan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Skor} = \{ C_{\max},\; I_2,\; \bar{F},\; U_2 \}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> FCFS mencatat $C_{\max}=34, I_2=7$ sedangkan Johnson mencatat $C_{\max}=30, I_2=3$. <strong>Latihan:</strong> Tambahkan baris aturan SPT-$M_1$ ke dalam tabel perbandingan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyarankan satu skor bobot sembarangan tanpa persetujuan manajemen.</p>
  <h4>Keterkaitan</h4>
  <p>Siap dimasukkan ke laporan akhir Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai satu jadwal hanya dari satu angka tanpa memperhatikan efek sampingnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Heuristik Pembanding dan Uji Error</h2></summary>
<p><strong>Catatan:</strong> Menguji seberapa besar kesalahan heuristik sederhana (SPT, LPT, rasio) dibanding optimum Johnson pada $F2$.</p>

  <details>
  <summary><h3>A. Pengurutan SPT berdasarkan $M_1$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pengurutan SPT berdasarkan $M_1$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menguji kinerja heuristik mendahulukan $p_1$ terkecil pada sistem dua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kinerja heuristik mendahulukan $p_1$ terkecil pada sistem dua mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan: $M_2$ mulai cepat; kelemahan: bisa menaruh pekerjaan ber-$p_2$ kecil di awal. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SPT-$M_1$ meniru setengah aturan Johnson tetapi mengabaikan urutan menurun $p_2$ di bagian akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi_{\text{SPT1}}: p_{1,[1]} \le p_{1,[2]} \le \dots \le p_{1,[n]}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada 5 pekerjaan {'J1': (5, 2), 'J2': (1, 6), 'J3': (9, 7), 'J4': (3, 8), 'J5': (10, 4)}, SPT-$M_1$ memberi urutan <code>J2-J4-J1-J3-J5</code> (menaruh $J_1(5,2)$ terlalu cepat dan $J_5(10,4)$ paling akhir!). <strong>Latihan:</strong> Hitung makespan urutan SPT-$M_1$ dan selisihnya terhadap Johnson (30).</p>
  <h4>Batas Cakupan</h4>
  <p>Berguna sebagai batas atas awal (<em>incumbent</em>) cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan pentingnya bagian kedua aturan Johnson (himpunan $B$).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira SPT-$M_1$ cukup optimal karena $M_2$ segera bekerja di awal.</p>
  </details>

  <details>
  <summary><h3>B. Pengurutan LPT berdasarkan $M_2$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pengurutan LPT berdasarkan $M_2$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menguji kinerja mendahulukan $p_2$ terbesar pada sistem dua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kinerja mendahulukan $p_2$ terbesar pada sistem dua mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Kelebihan: ekor $M_2$ kecil; kelemahan: pekerjaan ber-$p_1$ besar di awal membuat $M_2$ menunggu lama. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LPT-$M_2$ meniru separuh belakang aturan Johnson tetapi melupakan pengosongan cepat di awal $M_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi_{\text{LPT2}}: p_{2,[1]} \ge p_{2,[2]} \ge \dots \ge p_{2,[n]}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Menaruh $J_4(3,8)$ lalu $J_3(9,7)$ sebelum $J_2(1,6)$ membuat $M_2$ menganggur 3 jam di awal (3 kali lebih lama dari Johnson). <strong>Latihan:</strong> Hitung total waktu menganggur $M_2$ pada urutan LPT-$M_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bermanfaat hanya ketika $p_1$ semua hampir seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat alasan kombinasi $(p_1\uparrow, p_2\downarrow)$ pada Johnson.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pekerjaan terlama di $M_2$ tanpa memedulikan beban awalnya di $M_1$.</p>
  </details>

  <details>
  <summary><h3>C. Indeks selisih $p_2 - p_1$</h3></summary>
  <p><strong>Catatan:</strong> Subbab Indeks selisih $p_2 - p_1$ pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengevaluasi heuristik kemiringan (<em>slope index</em>) versi 2 mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi heuristik kemiringan (<em>slope index</em>) versi 2 mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Mengurutkan menurun berdasarkan $s_j = p_{2,j} - p_{1,j}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pekerjaan dengan $p_2$ jauh lebih besar dari $p_1$ ditaruh di awal, sedangkan kebalikannya ditaruh di akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>s_j = p_{2,j} - p_{1,j} \quad (\text{urut menurun}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk {jobs5}: $J_2(+5), J_4(+5), J_3(-2), J_1(-3), J_5(-6)$. Terlihat sangat mirip Johnson kecuali posisi akhir $J_1$ dan $J_5$ tertukar! <strong>Latihan:</strong> Bandingkan makespan indeks kemiringan ini terhadap Johnson.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk sederhana 2 mesin dari heuristik Palmer (1965) yang dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani intuisi aturan Johnson dengan heuristik multimesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap indeks kemiringan selalu menjamin makespan optimal pada 2 mesin.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung persen kesalahan (gap)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menghitung persen kesalahan (gap) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengukur seberapa jauh suatu heuristik meleset dari optimum Johnson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur seberapa jauh suatu heuristik meleset dari optimum Johnson.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $\text{Gap}(\%) = \frac{C_{\max}^{\text{H}} - C_{\max}^*}{C_{\max}^*} \times 100\%$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik <em>relative optimality gap</em> menjadi tolok ukur standar dalam pengujian algoritma penjadwalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Gap}(\%) = \frac{C_{\max}^H - C_{\max}^<em>}{C_{\max}^</em>} \times 100\%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Selisih FCFS (34) terhadap optimum Johnson (30) adalah $\frac{34-30}{30} \times 100\% = 13,3\%$. <strong>Latihan:</strong> Hitung persen <em>gap</em> untuk urutan <code>C-B-A-D</code> (24) terhadap Johnson (20) pada kasus 4 pekerjaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $F2$ gunakan $C_{\max}^*$ Johnson sebagai penyebut eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Pada Buku 28 penyebut diganti batas bawah $LB$ karena optimum eksak sulit dicari.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih dengan $C_{\max}^H$ alih-alih $C_{\max}^*$ sehingga persen tampak lebih kecil.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi acak sebagai batas atas</h3></summary>
  <p><strong>Catatan:</strong> Subbab Evaluasi acak sebagai batas atas pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami nilai jadwal acak atau jadwal terbalik sebagai pembanding terburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami nilai jadwal acak atau jadwal terbalik sebagai pembanding terburuk.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan terhadap <em>reverse Johnson</em> untuk melihat rentang sensitivitas. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan jadwal terbaik terhadap jadwal terburuk mengungkap seberapa besar dampak pemilihan urutan pada suatu data.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Rentang} = C_{\max}(\pi_{\text{terburuk}}) - C_{\max}(\pi^*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus 4 pekerjaan {'A': (4, 5), 'B': (2, 1), 'C': (6, 4), 'D': (3, 7)}, Johnson memberi $C_{\max}=20$ jam sedangkan urutan terbalik/buruk <code>C-B-A-D</code> memberi $C_{\max}=24$ jam (selisih 4 jam). <strong>Latihan:</strong> Hitung persentase pemborosan jika jadwal terburuk tidak sengaja dijalankan.</p>
  <h4>Batas Cakupan</h4>
  <p>Membantu mengukur risiko penjadwalan tanpa metode.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan saat menyusun <em>business case</em> perangkat lunak penjadwalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur efisiensi tanpa menampilkan pembanding baseline yang jelas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: No-Wait dan Blocking Flow Shop</h2></summary>
<p><strong>Catatan:</strong> Mengenal dua varian industri penting di mana buffer antar-mesin bernilai nol.</p>

  <details>
  <summary><h3>A. Arti kondisi blocking ($B=0$)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Arti kondisi blocking ($B=0$) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami situasi di mana pekerjaan tertahan di $M_1$ jika $M_2$ belum kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami situasi di mana pekerjaan tertahan di $M_1$ jika $M_2$ belum kosong.</p>
  <h4>Poin bahasan</h4>
  <p>Pekerjaan tidak dapat meninggalkan $M_1$ sampai $M_2$ selesai memproses pekerjaan sebelumnya. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>blocking flow shop</em>, tidak tersedia ruang penyangga antara kedua mesin sehingga $M_1$ ikut terkunci (<em>blocked</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>D_{1,k} = \max(C_{1,k}, D_{2,k-1}) \quad (\text{waktu lepas } M_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Di pengecoran logam panas, tungku ($M_1$) tidak bisa menuang cetakan baru jika mesin cetak ($M_2$) masih penuh. <strong>Latihan:</strong> Jelaskan perbedaan waktu menganggur $M_2$ dengan waktu terblokir $M_1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Varian 2 mesin ini dapat direduksi menjadi kasus khusus masalah TSP (Gilmore-Gomory).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa asumsi buffer $\infty$ di Bab 2 sangat penting.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menghitung $C_{1,k} = C_{1,k-1} + p_{1,k}$ saat buffer fisik sebenarnya nol.</p>
  </details>

  <details>
  <summary><h3>B. Arti kondisi no-wait</h3></summary>
  <p><strong>Catatan:</strong> Subbab Arti kondisi no-wait pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami syarat pekerjaan harus langsung pindah ke $M_2$ begitu selesai di $M_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami syarat pekerjaan harus langsung pindah ke $M_2$ begitu selesai di $M_1$.</p>
  <h4>Poin bahasan</h4>
  <p>Zero wait time: $S_{2,j} = C_{1,j}$ selalu terpenuhi tanpa toleransi tunggu. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>no-wait flow shop</em> (mis. baja panas atau makanan sensitif suhu), penundaan antar-mesin merusak mutu produk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{2,k} = C_{1,k} \;\land\; S_{2,k} \ge C_{2,k-1} \implies S_{1,k} = \max(C_{1,k-1}, C_{2,k-1} - p_{1,k}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $J_4(3,8)$ harus segera masuk $M_2$ tanpa menunggu, start $J_4$ di $M_1$ digeser mundur ke jam $7-3=4$ agar tepat selesai jam 7 saat $M_2$ kosong! <strong>Latihan:</strong> Hitung berapa jam $M_1$ menganggur saat pergeseran tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh praktis: industri baja, roti/panggang, dan reaksi kimia tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan jadwal yang melanggar batas kedaluwarsa antar-proses.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>no-wait</em> dapat diselesaikan sekadar menggeser jadwal Johnson tanpa menghitung jarak antar-pekerjaan.</p>
  </details>

  <details>
  <summary><h3>C. Dampak pada makespan akhir</h3></summary>
  <p><strong>Catatan:</strong> Subbab Dampak pada makespan akhir pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: membandingkan makespan jadwal buffer tak terbatas terhadap jadwal <em>blocking</em>/<em>no-wait</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan makespan jadwal buffer tak terbatas terhadap jadwal <em>blocking</em>/<em>no-wait</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Secara umum $C_{\max}^{\infty} \le C_{\max}^{\text{blocking}} \le C_{\max}^{\text{no-wait}}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembatasan antrean selalu menyempitkan ruang layak sehingga makespan optimal tidak pernah membaik dibanding buffer tak terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}(B=\infty) \le C_{\max}(B=0) \le C_{\max}(\text{no-wait}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika jadwal $B=\infty$ memberi makespan 30 jam dengan WIP 3 jam, memaksakan <em>no-wait</em> dapat menambah durasi hingga beberapa jam akibat jeda awal $M_1$. <strong>Latihan:</strong> Jelaskan mengapa penambahan ruang penyangga fisik sering memangkas makespan pabrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi dasar evaluasi biaya penambahan rak penyangga antar-mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan tata letak pabrik dengan pemodelan matematis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>blocking</em> selalu menghasilkan makespan persis sama dengan <em>no-wait</em>.</p>
  </details>

  <details>
  <summary><h3>D. Jarak transisi antar-pekerjaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Jarak transisi antar-pekerjaan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengamati hubungan <em>no-wait</em> 2 mesin dengan matriks jarak TSP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati hubungan <em>no-wait</em> 2 mesin dengan matriks jarak TSP.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak efektif $d(i, j) = \max(p_{1,j}, p_{2,i})$ (dengan penyederhanaan start). Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>no-wait flow shop</em> 2 mesin, selisih waktu mulai dua pekerjaan berurutan hanya ditentukan oleh pasangan $(i, j)$ tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>S_{1,j} - S_{1,i} = \max(p_{1,i}, p_{2,i} + p_{1,i} - p_{1,j}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Hubungan ini memungkinkan masalah <em>no-wait</em> diselesaikan persis menggunakan algoritma Gilmore-Gomory dalam waktu $O(n \log n)$! <strong>Latihan:</strong> Cari tahu satu contoh industri kimia yang menerapkan <em>no-wait</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual tanpa penurunan lengkap Gilmore-Gomory.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan cabang penjadwalan ke masalah TSP pada Buku 26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan <em>no-wait</em> hanya dengan mengubah tanda ketaksamaan Johnson.</p>
  </details>

  <details>
  <summary><h3>E. Kapan menambah buffer kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab Kapan menambah buffer kecil pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menilai manfaat satu slot penyangga ($B=1$) untuk memutus efek <em>blocking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai manfaat satu slot penyangga ($B=1$) untuk memutus efek <em>blocking</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Trade-off biaya ruang lantai terhadap pengurangan waktu terblokir. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan 1–2 ruang penyangga kecil sering menyerap sebagian besar lonjakan makespan akibat variasi waktu proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Manfaat buffer} = C_{\max}(B=0) - C_{\max}(B=1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Menaruh meja transit berkapasitas 1 keranjang di antara mesin cuci dan mesin kering segera memutus penguncian $M_1$. <strong>Latihan:</strong> Sebutkan satu kendala fisik yang membatasi penambahan buffer pada pabrik sempit.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkaya wawasan manajerial penjadwalan dua mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke topik simulasi antrean berkapasitas terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya kerusakan barang sensitif saat menyimpan terlalu lama di buffer.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Penjadwalan Berulang dan Batch Kecil</h2></summary>
<p><strong>Catatan:</strong> Mengelola dua batch berurutan serta teknik pemecahan batch (<em>lot streaming</em> sederhana).</p>

  <details>
  <summary><h3>A. Pengaruh pemecahan batch</h3></summary>
  <p><strong>Catatan:</strong> Subbab Pengaruh pemecahan batch pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami konsep <em>lot streaming</em> ketika satu batch besar dipecah menjadi dua sub-batch identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami konsep <em>lot streaming</em> ketika satu batch besar dipecah menjadi dua sub-batch identik.</p>
  <h4>Poin bahasan</h4>
  <p>Sub-batch pertama dapat langsung masuk $M_2$ selagi sub-batch kedua masih diproses di $M_1$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Lot streaming</em> memampatkan <em>makespan</em> dengan mengizinkan tumpang tindih (<em>overlapping</em>) sebagian pekerjaan antara $M_1$ dan $M_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}(\text{2 sub-batch}) \approx \frac{p_1}{2} + p_2 \text{ (jika } p_1 \le p_2\text{)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk satu batch $J(10, 10)$, tanpa dipecah $C_{\max}=10+10=20$ jam; dipecah menjadi dua sub-batch $(5,5)$ memberi $C_{\max}=5+5+5=15$ jam (hemat 5 jam / 25%!). <strong>Latihan:</strong> Hitung makespan jika batch $(10,10)$ dipecah menjadi 4 sub-batch $(2,5; 2,5)$ tanpa setup tambahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi biaya pemindahan dan setup antar sub-batch kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan cara memotong $C_{\max}$ melampaui batas jadwal non-overlapping.</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah batch terlalu kecil tanpa menghitung tambahan waktu angkut.</p>
  </details>

  <details>
  <summary><h3>B. Menjadwalkan dua gelombang pesanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menjadwalkan dua gelombang pesanan pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menangani gelombang pesanan baru yang tiba saat gelombang pertama masih berjalan di $M_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani gelombang pesanan baru yang tiba saat gelombang pertama masih berjalan di $M_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu mulai tersedia $M_1$ dan $M_2$ awal bukan lagi $(0, 0)$ melainkan $(t_1^0, t_2^0)$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memperbarui waktu awal mesin menjadi $(t_1^0, t_2^0)$, aturan Johnson tetap dapat dijalankan untuk gelombang pesanan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{1,k} = t_1^0 + \sum_{r=1}^k p_{1,[r]}, \quad S_{2,k} = \max(C_{1,k}, C_{2,k-1}) \text{ dengan } C_{2,0} = t_2^0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika gelombang pertama meninggalkan $M_1$ bebas di jam 28 dan $M_2$ bebas di jam 30, cukup jalankan Johnson pada gelombang kedua mulai kondisi awal $(28, 30)$. <strong>Latihan:</strong> Hitung dampak terhadap jeda awal $M_2$ bila $t_2^0 - t_1^0 = 3$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar penerapan praktis <em>rolling horizon</em> mingguan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori statis dengan operasi harian berkelanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu seluruh pabrik kosong dulu baru memulai penjadwalan gelombang berikutnya.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan jadwal harian</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menggabungkan jadwal harian pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: membangun rutinitas penjadwalan <em>end-of-day</em> untuk batch pesanan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun rutinitas penjadwalan <em>end-of-day</em> untuk batch pesanan baru.</p>
  <h4>Poin bahasan</h4>
  <p>Penutupan daftar pesanan harian (<em>cut-off time</em>), jalankan Johnson, lalu rilis urutan ke operator. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan <em>cut-off</em> harian menstabilkan urutan di lantai produksi agar operator tidak bingung akibat perubahan terus-menerus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Siklus: kumpulkan pesanan} \to \text{Johnson} \to \text{kunci jadwal shift}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pesanan yang masuk sebelum pukul 17.00 dikunci dalam satu jadwal Johnson untuk shift pagi esok hari. <strong>Latihan:</strong> Sebutkan satu dampak negatif jika pesanan mendadak terus disisipkan setiap 30 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar operasional sederhana bagi UKM maupun pabrik menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan implementasi Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah urutan kerja aktif saat mesin sudah berjalan.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung ukuran sub-batch optimal</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menghitung ukuran sub-batch optimal pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menyeimbangkan penghematan makespan dari <em>lot streaming</em> terhadap waktu transfer ekstra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan penghematan makespan dari <em>lot streaming</em> terhadap waktu transfer ekstra.</p>
  <h4>Poin bahasan</h4>
  <p>Semakin banyak pecahan $k$, waktu tunggu turun tetapi total transfer $k \cdot \tau$ naik. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat jumlah sub-batch optimal $k^*$ sebelum biaya pemindahan melampaui penghematan waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}(k) \approx \frac{P}{k} + P + (k-1)\tau \quad (p_1 = p_2 = P).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $P=12$ jam dan transfer $\tau=1$ jam: $k=1 \to 24$; $k=2 \to 19$; $k=3 \to 18$; $k=4 \to 18$; $k=6 \to 19$. Titik hemat terbaik di $k=3$ atau 4! <strong>Latihan:</strong> Hitung $k^*$ bila $\tau$ turun menjadi 0,5 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Model sederhana satu produk seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep optimasi kalkulus dasar dengan penjadwalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan makin banyak pecahan sub-batch selalu makin cepat tanpa batas.</p>
  </details>

  <details>
  <summary><h3>E. Contoh efisiensi shift malam</h3></summary>
  <p><strong>Catatan:</strong> Subbab Contoh efisiensi shift malam pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengilustrasikan pemanfaatan penghematan makespan untuk mencegah lembur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengilustrasikan pemanfaatan penghematan makespan untuk mencegah lembur.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan $C_{\max}$ terhadap batas jam kerja 8 jam per shift. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan makespan sebesar beberapa jam sering langsung memangkas biaya lembur operator dan listrik puncak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Lembur} = \max(0, C_{\max} - H_{\text{shift}}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada skala 30 jam batas kerja, jadwal FCFS (34 jam) memicu lembur 4 jam, sedangkan Johnson (30 jam) selesai tepat tanpa lembur! <strong>Latihan:</strong> Hitung penghematan biaya lembur bila tarif Rp100.000/jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan dampak finansial langsung dari matematika urutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan penyusunan ringkasan eksekutif di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan satuan jam tanpa menerjemahkannya ke biaya lembur nyata.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Penanganan Ketidakpastian Sederhana</h2></summary>
<p><strong>Catatan:</strong> Uji sensitivitas waktu proses terhadap guncangan kecil ($\pm 10\%$) dan cara menjaga buffer waktu.</p>

  <details>
  <summary><h3>A. Variasi waktu proses di sekitar taksiran</h3></summary>
  <p><strong>Catatan:</strong> Subbab Variasi waktu proses di sekitar taksiran pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menilai apakah urutan Johnson tetap optimal ketika satu waktu proses bergeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah urutan Johnson tetap optimal ketika satu waktu proses bergeser.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang kestabilan $p_{1,j}$ dan $p_{2,j}$ sebelum urutan himpunan $A/B$ berubah. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan Johnson stabil selama perubahan waktu proses tidak membalik posisi relatif dalam partisi $A$ atau $B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Stabil bila tidak ada } p_{1,i} \text{ melampaui } p_{1,j} \text{ yang semula lebih besar.}</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Dalam himpunan $A=\{J_2(1,6), J_4(3,8)\}$, $p_{1,2}$ boleh naik hingga 3 jam tanpa mengubah urutan <code>J2-J4</code>. <strong>Latihan:</strong> Berapa batas turun maksimum $p_{2,3}$ sebelum $J_3(9,7)$ tertukar dengan $J_5(10,4)$?</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan deterministik lokal sebelum simulasi Monte Carlo.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna ketika estimasi waktu operator kurang presisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap perubahan 1% waktu proses mengharuskan jadwal dibongkar ulang.</p>
  </details>

  <details>
  <summary><h3>B. Skenario terburuk (pessimistic)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Skenario terburuk (pessimistic) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menguji makespan jadwal Johnson bila seluruh durasi naik 10% atau 15%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji makespan jadwal Johnson bila seluruh durasi naik 10% atau 15%.</p>
  <h4>Poin bahasan</h4>
  <p>Skala seragam $\alpha C_{\max}$ untuk evaluasi keamanan tenggat. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh waktu proses melambat sebesar faktor $\alpha$, makespan ikut membesar tepat sebesar faktor $\alpha$ tanpa mengubah urutan optimal Johnson.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}(\alpha p) = \alpha \cdot C_{\max}(p) \quad (\alpha \gt 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila semua durasi 5 pekerjaan naik 10% ($\alpha=1,1$), urutan <code>J2-J4-J3-J5-J1</code> tetap optimal dan makespan naik dari 30 menjadi 33,0 jam. <strong>Latihan:</strong> Berapa <em>buffer</em> waktu yang perlu dijanjikan ke pelanggan agar aman terhadap deviasi +10%?</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat homogenitas linear ini berlaku khusus pada pengali seragam $\alpha$.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pembuatan janji pengiriman konservatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan hanya satu mesin saja lalu mengira faktor pengalinya berlaku seragam.</p>
  </details>

  <details>
  <summary><h3>C. Mengukur ketangguhan (<em>robustness</em>)</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mengukur ketangguhan (<em>robustness</em>) pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: membandingkan selisih <em>buffer</em> antar-operasi terhadap kemungkinan gangguan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan selisih <em>buffer</em> antar-operasi terhadap kemungkinan gangguan acak.</p>
  <h4>Poin bahasan</h4>
  <p>Stabilitas jadwal terhadap penundaan satu pekerjaan kritis. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal disebut <em>robust</em> bila gangguan kecil pada satu mesin tidak menimbulkan efek domino parah ke seluruh tenggat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Margin aman} = \min_j (d_j - C_{2,j}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pekerjaan dengan <em>margin</em> 5 jam tetap tepat waktu meski terlambat 3 jam, tetapi pekerjaan ber-<em>margin</em> 0 jam langsung gagal. <strong>Latihan:</strong> Di mana posisi terbaik menaruh <em>time buffer</em> kecil untuk melindungi jadwal dari kerusakan minor?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar ringan menuju penjadwalan stokastik.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan konsep margin keselamatan pada manajemen proyek.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan tanpa satu pun cadangan waktu pada kontrak berpenalti berat.</p>
  </details>

  <details>
  <summary><h3>D. Simulasi dua skenario cepat</h3></summary>
  <p><strong>Catatan:</strong> Subbab Simulasi dua skenario cepat pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengevaluasi urutan Johnson di bawah kondisi normal dan kondisi mesin melambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi urutan Johnson di bawah kondisi normal dan kondisi mesin melambat.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan kinerja jadwal saat satu mesin 20% lebih lambat. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji dua skenario membantu memilih apakah urutan tetap aman apabila <em>bottleneck</em> berpindah sementara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Skenario 1: } (p_1, p_2); \qquad \text{Skenario 2: } (1,2 p_1, p_2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Jika $M_1$ melambat 20%, waktu tunggu $M_2$ melebar sehingga beberapa pekerjaan mungkin berpindah dari himpunan $A$ ke $B$. <strong>Latihan:</strong> Periksa apakah $J_2(1,6)$ dan $J_4(3,8)$ berpindah himpunan bila $p_1$ naik 20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Cepat dikerjakan di lembar kerja sebelum beralih ke simulasi ribuan iterasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis sensitivitas pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji skenario ekstrem tanpa mengecek ulang keanggotaan himpunan $A$ dan $B$.</p>
  </details>

  <details>
  <summary><h3>E. Protokol penjadwalan ulang</h3></summary>
  <p><strong>Catatan:</strong> Subbab Protokol penjadwalan ulang pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menetapkan ambang kapan urutan Johnson perlu dihitung ulang di tengah hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan ambang kapan urutan Johnson perlu dihitung ulang di tengah hari.</p>
  <h4>Poin bahasan</h4>
  <p>Kejadian pemicu: mesin rusak $\gt 1$ jam, bahan baku batal, atau pesanan darurat. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjadwalan ulang (<em>rescheduling</em>) dijalankan hanya atas sisa pekerjaan yang belum dimulai di $M_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Pekerjaan tersisa} = \{ j : S_{1,j} \gt t_{\text{sekarang}} \}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila $J_2$ dan $J_4$ sudah selesai atau sedang diproses, cukup jalankan ulang Johnson untuk sisa $\{J_3, J_5, J_1\}$. <strong>Latihan:</strong> Jelaskan mengapa pekerjaan yang sedang berjalan di $M_1$ tidak diikutkan dalam pengurutan ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga ketertiban lantai produksi saat perubahan tak terhindarkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan konsep <em>rolling horizon</em> di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang seluruh pekerjaan termasuk yang sudah selesai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Implementasi Lembar Kerja dan Python</h2></summary>
<p><strong>Catatan:</strong> Menyusun templat siap pakai di Excel/Sheets maupun skrip Python ringkas untuk menghitung jadwal Johnson.</p>

  <details>
  <summary><h3>A. Struktur tabel lembar kerja</h3></summary>
  <p><strong>Catatan:</strong> Subbab Struktur tabel lembar kerja pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: merancang kolom standar untuk menghitung aturan Johnson dan waktu selesai di spreadsheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kolom standar untuk menghitung aturan Johnson dan waktu selesai di spreadsheet.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: Pekerjaan, $p_1$, $p_2$, Grup (<code>IF(p1<=p2,"A","B")</code>), Kunci Urut, $C_1$, $S_2$, $C_2$, $I_2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan kolom input, klasifikasi grup, dan evaluasi waktu selesai membuat templat mudah dipakai ulang oleh operator.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Rumus } S_{2,k}: \texttt{=MAX(C1\_k, C2\_(k-1))}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk baris pertama ($k=1$), set <code>S2 = C1</code> dan <code>I2 = C1</code>. Untuk baris berikutnya ($k \ge 2$), gunakan <code>MAX(C1_k, C2_{k-1})</code> dan <code>MAX(0, C1_k - C2_{k-1})</code>. <strong>Latihan:</strong> Bangun templat ini di Google Sheets untuk 5 pekerjaan {jobs5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Bebas makro sehingga aman dibagikan antar-tim.</p>
  <h4>Keterkaitan</h4>
  <p>Mudah diadaptasi ke Buku 28 dengan menambah kolom $M_3..M_m$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengunci kasus khusus baris pertama ($k=1$) di rumus spreadsheet.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi Johnson dalam Python</h3></summary>
  <p><strong>Catatan:</strong> Subbab Fungsi Johnson dalam Python pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: membaca dan menjalankan fungsi <code>johnson_rule</code> 5 baris yang bersih dan teruji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menjalankan fungsi <code>johnson_rule</code> 5 baris yang bersih dan teruji.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan partisi <code>A</code> dan <code>B</code>, fungsi <code>sorted</code>, dan fungsi evaluator <code>eval_f2</code>. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Implementasi Python memampukan pengujian ribuan kasus acak dan perbandingan cepat terhadap heuristik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{A = sorted([j for j if p1<=p2], key=p1); B = sorted([j for j if p1>p2], key=p2, reverse=True)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Menjalankan fungsi <code>johnson_rule(jobs5)</code> langsung mengembalikan <code>J2-J4-J3-J5-J1</code> dengan makespan 30 jam dan idle time 3 jam. <strong>Latihan:</strong> Tambahkan argumen opsional untuk mencetak daftar waktu mulai dan selesai tiap pekerjaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membutuhkan pustaka standar Python tanpa paket eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Dapat dipakai langsung sebagai subrutin untuk algoritma CDS pada Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memakai <code>reverse=True</code> saat mengurutkan himpunan <code>B</code>.</p>
  </details>

  <details>
  <summary><h3>C. Uji validasi otomatis</h3></summary>
  <p><strong>Catatan:</strong> Subbab Uji validasi otomatis pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: membandingkan hasil <code>johnson_rule</code> terhadap <em>brute force</em> semua permutasi untuk $n \le 7$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil <code>johnson_rule</code> terhadap <em>brute force</em> semua permutasi untuk $n \le 7$.</p>
  <h4>Poin bahasan</h4>
  <p>Pustaka <code>itertools.permutations</code> untuk membuktikan <code>cmax_j == cmax_bf</code>. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian <em>brute force</em> pada data acak kecil memberikan keyakinan mutlak bahwa implementasi bebas dari <em>bug</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\forall \text{ sampel acak}: C_{\max}(\text{Johnson}) = \min_{\pi \in S_n} C_{\max}(\pi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Untuk 5 pekerjaan ($5!=120$ permutasi), pemeriksaan memastikan tidak ada satu pun permutasi yang memiliki makespan di bawah 30 jam. <strong>Latihan:</strong> Jalankan uji serupa pada 100 instans acak berukuran $n=6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dijalankan untuk $n \le 8$ karena pertumbuhan faktorial.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik baku rekayasa perangkat lunak optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memercayai hasil kode tanpa satu pun uji pembanding.</p>
  </details>

  <details>
  <summary><h3>D. Mencetak laporan Gantt teks</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mencetak laporan Gantt teks pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menghasilkan ringkasan waktu mulai-selesai terformat untuk dibagikan di laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan ringkasan waktu mulai-selesai terformat untuk dibagikan di laporan.</p>
  <h4>Poin bahasan</h4>
  <p>Format tuple <code>(job, s1, c1, s2, c2)</code> untuk setiap baris tabel. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran terstruktur memudahkan ekspor ke grafik batang horizontal atau laporan Markdown.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Format: } J_k: M_1[S_1..C_1],\; M_2[S_2..C_2],\; I_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada urutan <code>J2-J4-J3-J5-J1</code>: <code>J2</code> ($M_1: 0-1, M_2: 1-7$), <code>J4</code> ($M_1: 1-4, M_2: 7-15$). <strong>Latihan:</strong> Format baris keluaran yang sama untuk 3 pekerjaan sisanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga keterlacakan antara kode dan narasi dokumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang otomatisasi pelaporan operasi harian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan format desimal campuran titik dan koma di keluaran Bahasa Indonesia.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan kode paling sering</h3></summary>
  <p><strong>Catatan:</strong> Subbab Kesalahan kode paling sering pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengenali tiga kekeliruan pemrograman Johnson yang kerap lolos tanpa <em>error</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tiga kekeliruan pemrograman Johnson yang kerap lolos tanpa <em>error</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Salah urut <code>B</code>, salah rumus <code>t2 = max(c1, t2) + p2</code>, dan salah inisialisasi <code>t1, t2</code>. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan logika tidak memicu pesan <em>crash</em>, tetapi diam-diam menghasilkan makespan suboptimal atau tidak layak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Cek selalu: } s_2 \ge c_1 \text{ dan } s_2 \ge c_{2,\text{prev}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Menulis <code>t2 = t2 + p2</code> lupa memperhitungkan saat $M_2$ harus menunggu $M_1$ sehingga menghasilkan $C_{\max}$ palsu yang terlalu kecil. <strong>Latihan:</strong> Tuliskan satu baris <code>assert s2 >= c1</code> sebagai pengaman dalam <code>eval_f2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkuat keandalan implementasi mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri bab alat bantu sebelum sintesis pelaporan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya satu kasus di mana $M_2$ kebetulan selalu sibuk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pelaporan Eksekutif dan Keputusan Operasi</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan hasil optimal Johnson menjadi rekomendasi tindakan jelas bagi manajer pabrik.</p>

  <details>
  <summary><h3>A. KPI utama untuk manajemen</h3></summary>
  <p><strong>Catatan:</strong> Subbab KPI utama untuk manajemen pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memilih tiga sampai empat angka kunci yang langsung menggambarkan kinerja jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tiga sampai empat angka kunci yang langsung menggambarkan kinerja jadwal.</p>
  <h4>Poin bahasan</h4>
  <p>KPI: makespan, waktu menganggur $M_2$, utilisasi mesin, dan penghematan jam/biaya vs FCFS. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Manajemen lebih mudah menyetujui perubahan aturan urutan jika manfaatnya disajikan dalam jam lembur atau persen utilisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Hemat} = C_{\max}(\text{lama}) - C_{\max}(\text{Johnson}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Mengganti FCFS ke Johnson memangkas makespan dari 34 menjadi 30 jam (hemat 4 jam / 11,8%) dan menurunkan waktu menganggur $M_2$ dari 7 ke 3 jam. <strong>Latihan:</strong> Konversikan penghematan tersebut ke nilai rupiah dengan tarif lembur pilihan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkas dalam satu kartu metrik tanpa menumpuk rumus teoretis.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip komunikasi eksekutif dari Buku 26.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan tabel perhitungan perantara panjang di halaman pertama laporan.</p>
  </details>

  <details>
  <summary><h3>B. Menyajikan urutan siap eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menyajikan urutan siap eksekusi pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menampilkan kartu kerja berurutan lengkap dengan target waktu selesai per pekerjaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menampilkan kartu kerja berurutan lengkap dengan target waktu selesai per pekerjaan.</p>
  <h4>Poin bahasan</h4>
  <p>Format daftar berurut: No, Kode Pekerjaan, Jam Mulai–Selesai $M_1$, Jam Mulai–Selesai $M_2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator lantai produksi membutuhkan instruksi waktu pasti, bukan notasi himpunan $A/B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Urutan cetak: } 1.\; J_2 \to 2.\; J_4 \to 3.\; J_3 \to 4.\; J_5 \to 5.\; J_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Kartu kerja menyatakan $J_2$ dimulai pukul 08.00 di $M_1$, pindah ke $M_2$ pukul 09.00, dan selesai pukul 15.00. <strong>Latihan:</strong> Terjemahkan hasil 5 pekerjaan mulai pukul 08.00 menjadi jadwal jam dinding.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari salah baca di area kerja yang sibuk.</p>
  <h4>Keterkaitan</h4>
  <p>Memenuhi syarat praktik terbaik penjadwalan operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberikan urutan tanpa mencantumkan target waktu serah terima antar-mesin.</p>
  </details>

  <details>
  <summary><h3>C. Mengkomunikasikan batasan model</h3></summary>
  <p><strong>Catatan:</strong> Subbab Mengkomunikasikan batasan model pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menyatakan secara jujur asumsi apa yang harus dipenuhi agar jadwal tetap berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan secara jujur asumsi apa yang harus dipenuhi agar jadwal tetap berlaku.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi siap di $t=0$, tanpa kerusakan mesin, tanpa sisipan mendadak. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbukaan mengenai batasan meningkatkan kepercayaan tim operasi terhadap rekomendasi analitis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Peringatan: perubahan urutan sepihak dapat menambah } I_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Cantumkan catatan: *jadwal berlaku selama seluruh 5 bahan baku sudah tersedia di stasiun $M_1$ sebelum pukul 08.00*. <strong>Latihan:</strong> Tuliskan dua kalimat risiko utama bila mesin $M_1$ terlambat dinyalakan 1 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari ekspektasi keliru ketika ada hambatan di luar jadwal.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan daftar periksa subbab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim jadwal dijamin selesai tepat jam meski bahan belum tiba.</p>
  </details>

  <details>
  <summary><h3>D. Menilai kedekatan ke batas bawah</h3></summary>
  <p><strong>Catatan:</strong> Subbab Menilai kedekatan ke batas bawah pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menjelaskan kepada manajemen mengapa jadwal sudah tidak dapat dipercepat lagi tanpa lembur/mesin baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kepada manajemen mengapa jadwal sudah tidak dapat dipercepat lagi tanpa lembur/mesin baru.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan $C_{\max}^*$ terhadap $LB$ dari Bab 1.D. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih tipis atau nol terhadap batas bawah membuktikan bahwa seluruh potensi pengurutan sudah terpakai habis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Selisih ke } LB = C_{\max}^* - LB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pada kasus 5 pekerjaan, $LB = 30$ jam dan Johnson mencapai 30 jam (selisih 0 jam terhadap batas bawah teoretis). <strong>Latihan:</strong> Jelaskan apa implikasinya bila perusahaan tetap menuntut selesai dalam 26 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti matematis kuat untuk menolak target tidak realistis.</p>
  <h4>Keterkaitan</h4>
  <p>Memisahkan masalah <em>urutan</em> dari masalah <em>kapasitas fisik</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memodifikasi urutan padahal $C_{\max}^*$ sudah menyentuh batas bawah $LB$.</p>
  </details>

  <details>
  <summary><h3>E. Transisi ke penjadwalan multimesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab Transisi ke penjadwalan multimesin pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengenalkan kebutuhan Buku 28 ketika lini produksi bertambah menjadi 3, 4, atau lebih mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenalkan kebutuhan Buku 28 ketika lini produksi bertambah menjadi 3, 4, atau lebih mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan Johnson berhenti cukup; pengantar singkat CDS, Palmer, dan NEH. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 27 menuntaskan optimalitas dua mesin; Buku 28 memperluasnya ke lini $m$ mesin nyata dengan algoritma heuristik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Buku 26 (PD)} \longrightarrow \text{Buku 27 (}F2\text{ Johnson)} \longrightarrow \text{Buku 28 (}F_m\text{ CDS/NEH)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Bila pabrik menambah stasiun pengecatan ($M_3$) dan pengeringan ($M_4$) yang sama beratnya dengan $M_1$ dan $M_2$, masalah menjadi $F4 \parallel C_{\max}$ dan beralih ke Buku 28. <strong>Latihan:</strong> Identifikasi berapa banyak masalah 2 mesin maya yang dibuat algoritma CDS saat $m=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kesinambungan narasi seluruh Cabang 04.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar studi kasus penutup di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mereduksi 5 mesin menjadi 2 mesin tanpa memahami kehilangan informasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Flow Shop Dua Mesin</h2></summary>
<p><strong>Catatan:</strong> Aplikasi penuh dari data mentah, aturan Johnson, Gantt, reduksi 3 mesin, hingga rekomendasi akhir.</p>

  <details>
  <summary><h3>A. Profil kasus bengkel manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Subbab Profil kasus bengkel manufaktur pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: memahami konteks 5 pekerjaan utama dan satu perluasan 3 mesin pada bengkel pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami konteks 5 pekerjaan utama dan satu perluasan 3 mesin pada bengkel pemesinan.</p>
  <h4>Poin bahasan</h4>
  <p>Stasiun Bubut ($M_1$) dan Gerinda Presisi ($M_2$); jam kerja terukur deterministik. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus ini menyatukan seluruh teknik Buku 27 pada satu rangkaian keputusan yang terverifikasi Python.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Model utama: } F2 \parallel C_{\max}, \quad n = 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Data beban: $J_1(5,2), J_2(1,6), J_3(9,7), J_4(3,8), J_5(10,4)$ dengan $P_1=28$ jam, $P_2=27$ jam, dan $LB=30$ jam. <strong>Latihan:</strong> Daftarkan asumsi apa saja yang perlu dikonfirmasi ke kepala bengkel.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada urutan satu batch penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh rumus Bab 1–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjadwalkan sebelum mengecek nilai $P_1, P_2$, dan $LB$.</p>
  </details>

  <details>
  <summary><h3>B. Eksekusi aturan Johnson</h3></summary>
  <p><strong>Catatan:</strong> Subbab Eksekusi aturan Johnson pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menjalankan Bentuk 1 maupun Bentuk 2 untuk memperoleh urutan optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan Bentuk 1 maupun Bentuk 2 untuk memperoleh urutan optimal.</p>
  <h4>Poin bahasan</h4>
  <p>Partisi $A=\{J_2, J_4\}$ dan $B=\{J_3, J_5, J_1\}$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk algoritma menghasilkan urutan optimal yang persis sama dalam hitungan detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\pi^* = (J_2, J_4, J_3, J_5, J_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Pengurutan $A$ menurut $p_1$ naik memberi $(J_2, J_4)$; pengurutan $B$ menurut $p_2$ turun memberi $(J_3, J_5, J_1)$; gabungan <code>J2-J4-J3-J5-J1</code>. <strong>Latihan:</strong> Buktikan tidak ada pasangan bersebelahan pada <code>J2-J4-J3-J5-J1</code> yang melanggar syarat Johnson.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi silang dilakukan otomatis melalui pengujian Python.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil diteruskan ke pembuatan tabel waktu selesai.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pengurutan ulang himpunan $B$ secara menurun.</p>
  </details>

  <details>
  <summary><h3>C. Tabel waktu selesai dan KPI</h3></summary>
  <p><strong>Catatan:</strong> Subbab Tabel waktu selesai dan KPI pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: melengkapi seluruh waktu mulai-selesai, waktu menganggur $I_2$, dan utilisasi kedua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi seluruh waktu mulai-selesai, waktu menganggur $I_2$, dan utilisasi kedua mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Rekap baris demi baris untuk seluruh 5 pekerjaan. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel lengkap menyajikan bukti matematis bahwa jadwal memenuhi seluruh kendala presedensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>C_{\max}^* = 30, \quad I_2 = 3, \quad U_1 = 93,3\%, \quad U_2 = 90,0\%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Rincian terverifikasi Python: J2[0–1; 1–7], J4[1–4; 7–15], J3[4–13; 15–22], J5[13–23; 23–27], J1[23–28; 28–30]; total $C_{\max}=30$ jam dan $I_2=3$ jam. <strong>Latihan:</strong> Periksa apakah terdapat selisih $S_{2,k} - C_{2,k-1} \gt 0$ pada setiap pergantian pekerjaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh angka disinkronkan dari variabel Python <code>tl_j5</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi penghematan vs FCFS.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak angka waktu mulai tanpa membandingkan $C_{1,k}$ dan $C_{2,k-1}$.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan terhadap FCFS dan batas bawah</h3></summary>
  <p><strong>Catatan:</strong> Subbab Perbandingan terhadap FCFS dan batas bawah pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: mengukur keuntungan nyata urutan optimal terhadap kebiasaan lama bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur keuntungan nyata urutan optimal terhadap kebiasaan lama bengkel.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan FCFS (<code>J1-J2-J3-J4-J5</code>) vs Johnson (<code>J2-J4-J3-J5-J1</code>) vs $LB$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menunjukkan jarak terhadap batas bawah melengkapi argumen bahwa tidak ada urutan lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\Delta C_{\max} = C_{\max}^{\text{FCFS}} - C_{\max}^{\text{Johnson}}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> FCFS menghasilkan $C_{\max}=34$ jam ($I_2=7$), sedangkan Johnson menghasilkan $C_{\max}=30$ jam ($I_2=3$) dengan jarak ke batas bawah $LB=30$ sebesar 0 jam. <strong>Latihan:</strong> Hitung berapa persen penurunan waktu menganggur $M_2$ dari FCFS ke Johnson.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi deterministik batch tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas nilai tambah penjadwalan matematis.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan persen penurunan $C_{\max}$ saja tanpa menyebut efisiensi waktu menganggur.</p>
  </details>

  <details>
  <summary><h3>E. Perluasan ke 3 mesin tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab Perluasan ke 3 mesin tereduksi pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: menguji penambahan stasiun inspeksi tengah yang memenuhi syarat dominasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji penambahan stasiun inspeksi tengah yang memenuhi syarat dominasi.</p>
  <h4>Poin bahasan</h4>
  <p>Data 4 pekerjaan {jobs3_red}; cek $\min p_1 \ge \max p_2$. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus tambahan ini mendemonstrasikan bagaimana aturan Johnson tetap dapat menuntaskan sistem 3 tahap yang memenuhi syarat dominasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>G_j = p_{1,j} + p_{2,j}, \qquad H_j = p_{2,j} + p_{3,j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Karena $\min p_1=5 \ge \max p_2=3$, urutan Johnson mesin maya menghasilkan <code>P3-P4-P1-P2</code> dengan makespan asli 3 mesin sebesar 33 jam. <strong>Latihan:</strong> Verifikasi nilai $C_{3,4}$ langsung dari waktu proses asli $(p_1,p_2,p_3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup jangkauan reduksi sebelum kasus multimesin umum.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung ke Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan evaluasi makespan ke 3 mesin asli.</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa akhir Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Subbab Daftar periksa akhir Buku 27 pada <em>Sequencing Dua Mesin dan Urutan Optimal</em>: merangkum prinsip utama dan kesiapan melangkah ke penjadwalan multimesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum prinsip utama dan kesiapan melangkah ke penjadwalan multimesin.</p>
  <h4>Poin bahasan</h4>
  <p>Validasi 7 asumsi, ketepatan tabel, kesamaan $LB$, dan kejelasan laporan. Rujukan: [S1] Johnson (1954), [S2] Pinedo, [S3] Baker (1974).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir memastikan setiap solusi flow shop dua mesin dapat dipertanggungjawabkan secara teoretis dan praktis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>\text{Buku 27 tuntas} \implies \text{lanjut ke Buku 28 (Palmer, CDS, NEH)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p><strong>Contoh terhitung:</strong> Seluruh kasus Buku 27 telah diverifikasi otomatis Python: <code>J2-J4-J3-J5-J1</code> ($C_{\max}=30, LB=30$), kasus 4 pekerjaan <code>D-A-C-B</code> ($C_{\max}=20$), dan 3 mesin tereduksi <code>P3-P4-P1-P2</code> ($C_{\max}=33$). <strong>Latihan:</strong> Buat ringkasan satu halaman berisi aturan Johnson dan rumus <em>lower bound</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Siap menjadi acuan cepat lantai produksi maupun kuliah riset operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 27.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup proyek tanpa menyimpan log perhitungan waktu selesai untuk audit.</p>
  </details>

</details>

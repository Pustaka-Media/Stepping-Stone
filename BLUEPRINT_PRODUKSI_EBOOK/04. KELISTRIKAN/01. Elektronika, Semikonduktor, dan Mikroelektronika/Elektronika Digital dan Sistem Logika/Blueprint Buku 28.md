<h1>Flip-Flop: SR, JK, dan D</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> SR latch (NAND/NOR); D flip-flop; JK flip-flop; T flip-flop; clock edge (rising/falling); setup/hold time. TIDAK membahas metastability (dibahas di bidang 04 KELISTRIKAN, rumpun Desain IC Digital, VLSI, dan FPGA).</p>

<p><strong>Sumber Rujukan Primer Buku:</strong></p>
<ul>
  <li>Mano, M. Morris &amp; Ciletti, Michael D. (2018). <em>Digital Design: With an Introduction to the Verilog HDL, VHDL, and SystemVerilog</em> (6th ed.). Pearson Education. ISBN 978-0-13-454989-7.</li>
  <li>Harris, David Money &amp; Harris, Sarah L. (2007). <em>Digital Design and Computer Architecture</em>. Morgan Kaufmann / Elsevier (bab Sequential Logic Design).</li>
  <li>Texas Instruments (2021). <em>SNx4HC74 Dual D-Type Positive-Edge-Triggered Flip-Flops With Clear and Preset</em>, Rev. F (SCLS094F, June 2021).</li>
  <li>Texas Instruments (2022). <em>SN74HCT74 Dual D-Type Positive-Edge-Triggered Flip-Flops With Clear and Preset</em>, Rev. G (SCLS169G, October 2022).</li>
  <li>Texas Instruments (1988). <em>SN54LS74A, SN74LS74A, SN54S74, SN74S74 Dual D-Type Positive-Edge-Triggered Flip-Flops With Preset and Clear</em> (SDLS119, March 1988).</li>
  <li>Texas Instruments (1988). <em>SN54LS76A, SN74LS76A Dual J-K Flip-Flops With Preset and Clear</em> (SDLS121, March 1988).</li>
  <li>Nexperia (2024). <em>74HC74; 74HCT74 Dual D-type flip-flop with set and reset; positive-edge trigger</em>, Rev. 9 (2 April 2024).</li>
  <li>IEEE Std 91/91a-1984 (dan IEC 60617). <em>Graphic Symbols for Logic Functions</em>.</li>
</ul>

<details>
<summary><h2>Bab 1: Dari Logika Kombinasional ke Elemen Memori Sekuensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan perbedaan struktural antara rangkaian kombinasional dan sekuensial serta memperkenalkan umpan balik bistabil sebagai syarat lahirnya memori satu bit.</p>
  <details>
  <summary><h3>A. Keterbatasan rangkaian kombinasional tanpa memori</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi mengapa keluaran gerbang kombinasional tidak dapat bergantung pada riwayat masukan sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi kombinasional Y(t) = f(X(t)) tanpa jalur umpan balik</li>
    <li>contoh pembanding terhadap kebutuhan penahanan tombol start-stop dan penghitungan pulsa</li>
    <li>keterkaitan waktu kini t terhadap riwayat masukan X(tau) untuk tau kurang dari t</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian kombinasional: Y(t) hanya ditentukan vektor masukan saat ini X(t). Rangkaian sekuensial: Y(t) = f(X(t), Q(t)) dengan Q(t) sebagai variabel keadaan internal (present state) berdimensi 1 bit untuk satu sel memori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dua skenario masukan yang sama: (1) X = (0,0) setelah riwayat S=1 harus menghasilkan Q=1; (2) X = (0,0) setelah riwayat R=1 harus menghasilkan Q=0. Uji mengapa fungsi Boolean kombinasional murni tidak mungkin memetakan X=(0,0) ke dua keluaran berbeda secara simultan. Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rancang tabel kebenaran untuk tombol sesaat (momentary push button) pengendali lampu. Tunjukkan kontradiksi saat kedua tombol dilepas (0,0) bila tidak ada variabel keadaan Q. Latihan: klasifikasikan lima rangkaian (adder, multiplexer, sakelar lampu toggle, debouncer, pembagi frekuensi) ke dalam kombinasional atau sekuensial beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan sifat masukan-keluaran kombinasional dan sekuensial secara konseptual. Perancangan rangkaian kombinasional murni merujuk pada Buku 26 dan Buku 27. Tidak membahas metastability atau analisis probabilistik MTBF (ranah rumpun Desain IC Digital, VLSI, dan FPGA).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: gerbang dasar AND, OR, NOT, NAND, dan NOR dari Buku 26. Dilanjutkan ke Subbab 1.B tentang konsep umpan balik bistabil sebagai mekanisme penyimpanan fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka bahwa delay propagasi gerbang combinational sudah cukup disebut memori fungsional, padahal tanpa lintasan umpan balik tertutup nilai lama segera hilang begitu masukan berubah.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip umpan balik positif dan elemen bistabil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana dua inverter yang dihubungkan silang menghasilkan dua titik stabil logika (0 dan 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan inverter cross-coupled</li>
    <li>konsep umpan balik regeneratif positif</li>
    <li>dua titik kesetimbangan stabil pada rel tegangan logika GND dan VCC</li>
    <li>perbedaan antara keadaan stabil (Q=0 atau Q=1) dengan keadaan tidak stabil transisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Prinsip umpan balik positif dan elemen bistabil meliputi: Pasangan inverter cross-coupled; konsep umpan balik regeneratif positif; dua titik kesetimbangan stabil pada rel tegangan logika GND dan VCC. Rujukan kuantitatif dan satuan mengikuti konvensi perbedaan antara keadaan stabil (Q=0 atau Q=1) dengan keadaan tidak stabil transisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika keluaran inverter 1 adalah Q = NOT(Qbar) dan keluaran inverter 2 adalah Qbar = NOT(Q), maka sistem memenuhi Q = NOT(NOT(Q)) = Q. Dua solusi tetap (fixed point) biner yang konsisten adalah (Q, Qbar) = (0, 1) dan (1, 0). Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri iterasi logika untuk gangguan awal kecil: mulai dari asumsi V_Q = 0,2 V (rendah) menuju inverter 2 menghasilkan Qbar tinggi mendekati 5,0 V, lalu umpan balik ke inverter 1 menekan V_Q makin dekat ke 0 V (regenerasi). Latihan: gambarkan kurva transfer tegangan (VTC) dua inverter identik 5 V CMOS dan tandai dua titik perpotongan stabil.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas mekanisme bistabil dua inverter secara statis logika. Tidak menurunkan persamaan diferensial transien RC maupun probabilitas peluruhan metastability (dibahas di rumpun Desain IC Digital, VLSI, dan FPGA). Penambahan input kendali S dan R dibahas di Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.A. Menjadi landasan langsung bagi Subbab 1.C mengenai variabel keadaan saat ini dan keadaan berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pasangan dua inverter tanpa masukan eksternal dapat diubah nilainya secara teratur. Tanpa gerbang kendali seperti NOR atau NAND, keadaan awal saat penyalaan daya tidak dapat ditentukan.</p>
  </details>
  <details>
  <summary><h3>C. Konsep keadaan saat ini (Q) dan keadaan berikutnya (Q+)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan notasi waktu diskrit Q(t) dan Q(t+1) untuk membedakan keadaan tersimpan sebelum dan sesudah transisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan saat ini Q atau Q(t)</li>
    <li>keadaan berikutnya Q+ atau Q(t+1)</li>
    <li>keluaran komplementer Qbar (notasi Q dengan garis atas)</li>
    <li>tabel kebenaran diperluas menjadi tabel karakteristik</li>
    <li>konsep transisi keadaan 0 ke 0, 0 ke 1, 1 ke 0, dan 1 ke 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Konsep keadaan saat ini (Q) dan keadaan berikutnya (Q+) meliputi: Keadaan saat ini Q atau Q(t); keadaan berikutnya Q+ atau Q(t+1); keluaran komplementer Qbar (notasi Q dengan garis atas). Rujukan kuantitatif dan satuan mengikuti konvensi konsep transisi keadaan 0 ke 0, 0 ke 1, 1 ke 0, dan 1 ke 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Notasi baku: Q(t+1) = f(masukan saat t, Q(t)). Pada diagram waktu digital, t menyatakan indeks sebelum pulsa aktif dan t+1 menyatakan indeks sesudah transisi keluaran menetap melampaui waktu propagasi t_pd (Mano &amp; Ciletti, 2018). Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan urutan transisi Q(t) = 0, 1, 1, 0 pada empat siklus waktu diskrit: tentukan nilai Q(t+1) pada setiap langkah beserta jenis aksinya (tahan 0, set 0 ke 1, tahan 1, reset 1 ke 0). Latihan: susun daftar empat kemungkinan transisi biner (0 ke 0, 0 ke 1, 1 ke 0, 1 ke 1) dan beri label fungsional masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi dan konsistensi notasi keadaan diskrit. Tabel eksitasi formal dan persamaan aljabar lengkap semua flip-flop dibahas sistematis pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.B. Dipakai pada seluruh analisis SR, D, JK, dan T mulai Bab 2 hingga Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan nilai Q sebelum tepi clock dengan nilai Q sesudah tepi clock dalam satu persamaan tanpa indeks waktu atau tanda bintang/plus, sehingga menyebabkan kesalahan analisis umpan balik.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi dasar: latch level-sensitive versus flip-flop edge-triggered</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan elemen memori transparan berbasis level (latch) dari elemen memori pemicu tepi (flip-flop).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Latch (pemicu level atau transparan selama sinyal enable aktif)</li>
    <li>flip-flop (pemicu tepi naik rising edge atau tepi turun falling edge)</li>
    <li>perbedaan respon terhadap perubahan sinyal data D saat clock bertahan HIGH</li>
    <li>konvensi penamaan IEEE Std 91 dan Harris &amp; Harris (2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Taksonomi dasar: latch level-sensitive versus flip-flop edge-triggered meliputi: Latch (pemicu level atau transparan selama sinyal enable aktif); flip-flop (pemicu tepi naik rising edge atau tepi turun falling edge); perbedaan respon terhadap perubahan sinyal data D saat clock bertahan HIGH. Rujukan kuantitatif dan satuan mengikuti konvensi konvensi penamaan IEEE Std 91 dan Harris &amp; Harris (2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria klasifikasi: pada latch aktif-HIGH, jika EN = 1 maka Q(t) mengikuti masukan secara kontinu (transparan); pada flip-flop edge-triggered, Q hanya berubah pada tepi transisi clock (0 ke 1 untuk rising edge, 1 ke 0 untuk falling edge) sesuai simbol segitiga dinamis. Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan keluaran Q dari D latch dan D flip-flop rising-edge saat CLK = 1 selama 40 ns dan sinyal D berubah 0 → 1 → 0 di tengah jendela CLK HIGH: D latch akan meloloskan pulsa sempit ke Q, sedangkan D flip-flop menahan nilai saat tepi naik terjadi. Latihan: identifikasi tiga simbol skematik berbeda (tanpa segitiga, segitiga polos, segitiga dengan bubble).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan taksonomi konseptual dan simbol dasar. Analisis mendalam D latch transparan dibahas di Bab 5 dan pemicuan tepi di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.C. Menjadi peta jalan untuk membedakan Bab 2–5 (kelompok latch) dan Bab 6–11 (kelompok flip-flop).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah latch dan flip-flop secara bergantian dalam dokumen desain profesional, sehingga memicu ambiguitas apakah rangkaian sensitif terhadap level atau tepi.</p>
  </details>
  <details>
  <summary><h3>E. Standar simbol logika IEEE Std 91 dan konvensi dokumen buku</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan standar penggambaran simbol gerbang, bubble aktif-LOW, dan penanda tepi clock sesuai IEEE Std 91/IEC 60617.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol segitiga input clock (dynamic input indicator)</li>
    <li>lingkaran kecil (inversion bubble) untuk input aktif-LOW seperti PREbar, CLRbar, Sbar, Rbar</li>
    <li>garis miring atau tanda apostrof dalam teks datar</li>
    <li>penamaan pin IC keluarga 74LS/74HC (Texas Instruments, 1988, 2021)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Standar simbol logika IEEE Std 91 dan konvensi dokumen buku meliputi: Simbol segitiga input clock (dynamic input indicator); lingkaran kecil (inversion bubble) untuk input aktif-LOW seperti PREbar, CLRbar, Sbar, Rbar; garis miring atau tanda apostrof dalam teks datar. Rujukan kuantitatif dan satuan mengikuti konvensi penamaan pin IC keluarga 74LS/74HC (Texas Instruments, 1988, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konvensi penulisan dalam buku ini: sinyal aktif-LOW ditandai akhiran 'bar' atau garis atas pada gambar skematik (misal Sbar, Rbar, PREbar, CLRbar); tepi naik ditulis CLK naik (panah ke atas) dan tepi turun ditulis CLK turun (panah ke bawah). Sumber acuan: IEEE Std 91/91a-1984 dan datasheet Texas Instruments SCLS094F (2021). Rujukan: (Mano &amp; Ciletti, 2018; IEEE Std 91/91a-1984).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terjemahkan simbol IC SN74HC74 dengan label PREbar, CLRbar, D, CLK (segitiga tanpa bubble), Q, dan Qbar menjadi deskripsi fungsional satu paragraf yang akurat. Latihan: ubah spesifikasi lisan flip-flop aktif tepi turun dengan reset asinkron aktif-LOW menjadi daftar pin lengkap beserta notasi bubble-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konvensi simbol dan pembacaan datasheet seri 74xx. Perbandingan kelistrikan antar-keluarga IC (LS, S, HC, HCT) dibahas khusus pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.D. Menutup Bab 1 dan mempersiapkan pembaca memasuki perancangan rangkaian konkret SR latch NOR pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar bubble pada input clock untuk flip-flop rising-edge atau mengabaikan bubble pada pin PREbar/CLRbar sehingga logika aktif-LOW tertukar menjadi aktif-HIGH saat perakitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: SR Latch Berbasis Gerbang NOR (Aktif-HIGH)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis konstruksi, tabel karakteristik, diagram waktu, serta kondisi terlarang pada SR latch berbasis dua gerbang NOR yang disilang.</p>
  <details>
  <summary><h3>A. Topologi dan mekanisme kerja SR latch NOR</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkai dua gerbang NOR 2-masukan secara cross-coupled dan menurunkan fungsi SET, RESET, dan HOLD.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input Set (S) aktif-HIGH</li>
    <li>input Reset (R) aktif-HIGH</li>
    <li>keluaran Q dan Qbar</li>
    <li>topologi NOR-1 dengan masukan R dan Qbar menghasilkan Q</li>
    <li>topologi NOR-2 dengan masukan S dan Q menghasilkan Qbar (Mano &amp; Ciletti, 2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Topologi dan mekanisme kerja SR latch NOR meliputi: Input Set (S) aktif-HIGH; input Reset (R) aktif-HIGH; keluaran Q dan Qbar. Rujukan kuantitatif dan satuan mengikuti konvensi topologi NOR-2 dengan masukan S dan Q menghasilkan Qbar (Mano &amp; Ciletti, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan aljabar pasangan NOR: Q+ = NOR(R, Qbar) = NOT(R + Qbar) dan Qbar+ = NOR(S, Q) = NOT(S + Q). Saat R = 1, Q+ dipaksa menjadi 0; saat S = 1, Qbar+ dipaksa menjadi 0 sehingga Q+ = 1. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri langkah demi langkah saat kondisi awal Q = 0, Qbar = 1 lalu S diubah ke 1 (R = 0): NOR-2 menerima (1,0) menghasilkan Qbar = 0; umpan balik ke NOR-1 memberi (0,0) menghasilkan Q = 1. Latihan: buktikan kondisi stabil ketika S kembali ke 0 (R = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas SR latch NOR tanpa sinyal enable. Varian NAND aktif-LOW dibahas pada Bab 3 dan penambahan sinyal enable pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 1.E dan gerbang NOR. Dilanjutkan ke Subbab 2.B untuk penyusunan tabel karakteristik lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi terminal S dan R pada skematik NOR sehingga input R justru mengaktifkan Q=1 dan S mengosongkan Q=0.</p>
  </details>
  <details>
  <summary><h3>B. Tabel karakteristik dan persamaan keadaan berikutnya Q+</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan tabel kebenaran 8 baris dan persamaan Boolean karakteristik Q+ = S + NOT(R) Q dengan syarat S R = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga variabel masukan peta (S, R, Q)</li>
    <li>kolom Q+</li>
    <li>tanda X atau larangan (indeterminate/forbidden) pada S = R = 1</li>
    <li>kendala operasional S R = 0 (Harris &amp; Harris, 2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Tabel karakteristik dan persamaan keadaan berikutnya Q+ meliputi: Tiga variabel masukan peta (S, R, Q); kolom Q+; tanda X atau larangan (indeterminate/forbidden) pada S = R = 1. Rujukan kuantitatif dan satuan mengikuti konvensi kendala operasional S R = 0 (Harris &amp; Harris, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan karakteristik tereduksi: Q+ = S + (NOT(R) · Q) dengan kendala wajib S · R = 0. Keadaan S=0, R=0 mempertahankan Q; S=0, R=1 menghasilkan 0; S=1, R=0 menghasilkan 1. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun peta Karnaugh 3 variabel (S, R, Q) dengan memasukkan don't-care pada sel S=1, R=1 (minterm 6 dan 7). Kelompokkan pasangan untuk mendapatkan Q+ = S + R'Q. Latihan: uji persamaan tersebut pada keenam kombinasi sah (S,R,Q) dan cocokkan dengan simulasi tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan peta Karnaugh dasar merujuk Buku 27; di sini K-map dipakai khusus untuk menurunkan persamaan Q+ SR latch NOR.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.A. Menjadi acuan analisis diagram waktu di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis persamaan Q+ = S + R'Q tanpa mencantumkan kendala S · R = 0, sehingga orang keliru menganggap keluaran valid saat S = R = 1.</p>
  </details>
  <details>
  <summary><h3>C. Analisis kondisi terlarang S = R = 1 dan transisi menuju (0, 0)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa S = R = 1 melanggar sifat komplementer Q = NOT(Qbar) dan memicu keadaan keluaran tak tentu ketika dilepas bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi terlarang (invalid/forbidden state) S = 1, R = 1</li>
    <li>pelanggaran relasi Q = NOT(Qbar) menjadi Q = Qbar = 0</li>
    <li>balapan gerbang (race) saat S dan R turun dari 1 ke 0 secara serentak</li>
    <li>pengaruh perbedaan delay propagasi t_pd1 dan t_pd2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Analisis kondisi terlarang S = R = 1 dan transisi menuju (0, 0) meliputi: Kondisi terlarang (invalid/forbidden state) S = 1, R = 1; pelanggaran relasi Q = NOT(Qbar) menjadi Q = Qbar = 0; balapan gerbang (race) saat S dan R turun dari 1 ke 0 secara serentak. Rujukan kuantitatif dan satuan mengikuti konvensi pengaruh perbedaan delay propagasi t_pd1 dan t_pd2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika t_pd(NOR-1) kurang dari t_pd(NOR-2) saat S, R turun serentak 1 → 0, NOR-1 lebih dahulu naik ke Q = 1 sehingga mengunci NOR-2 di Qbar = 0. Sebaliknya, jika t_pd(NOR-2) kurang dari t_pd(NOR-1), hasil akhir stabil pada Q = 0, Qbar = 1. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji kasus numerik: t_pd1 = 9 ns dan t_pd2 = 12 ns, keduanya berawal dari Q=0, Qbar=0 saat S=R=1, lalu S dan R jatuh ke 0 pada t = 0 ns. Pada t = 9 ns, Q menjadi 1; sinyal itu tiba di input NOR-2 pada t = 9 ns sehingga Qbar tertahan di 0. Latihan: ulangi jika t_pd1 = 14 ns dan t_pd2 = 8 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas ketaktertentuan deterministik akibat asimetri delay propagasi. Tidak membahas model statistik waktu peluruhan metastability (dialihkan ke rumpun Desain IC Digital, VLSI, dan FPGA).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.B. Dilanjutkan ke Subbab 2.D tentang diagram waktu multi-pulsa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan Q = Qbar = 0 saat S = R = 1 akan otomatis memilih Q = 0 ketika kembali ke (0,0); kenyataannya pemenang ditentukan oleh deviasi delay fisik dan derau.</p>
  </details>
  <details>
  <summary><h3>D. Analisis diagram waktu SR latch NOR dengan glitch dan pulsa sempit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar dan membaca gelombang keluaran Q dan Qbar terhadap deret pulsa S dan R termasuk kasus pulsa beririsan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu propagasi gerbang tunggal t_pd (sekitar 9–15 ns pada SN74LS02 / SN74HC02)</li>
    <li>durasi pulsa minimum t_w(min)</li>
    <li>efek pulsa R singkat yang menginterupsi S</li>
    <li>perubahan Q yang terjadi asinkron terhadap sinyal acuan apa pun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Analisis diagram waktu SR latch NOR dengan glitch dan pulsa sempit meliputi: Waktu propagasi gerbang tunggal t_pd (sekitar 9–15 ns pada SN74LS02 / SN74HC02); durasi pulsa minimum t_w(min); efek pulsa R singkat yang menginterupsi S. Rujukan kuantitatif dan satuan mengikuti konvensi perubahan Q yang terjadi asinkron terhadap sinyal acuan apa pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluaran Q(t) dihitung ulang setiap kali ada tepi masukan S atau R ditambah keterlambatan propagasi 1 atau 2 tingkat gerbang: respon langsung dari R ke Q membutuhkan 1×t_pd, sedangkan dari S ke Q melalui Qbar membutuhkan 2×t_pd (Mano &amp; Ciletti, 2018). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan pulsa S = 1 pada t = 10–30 ns dan R = 1 pada t = 50–70 ns, kondisi awal Q = 0, serta t_pd = 10 ns per gerbang NOR. Tentukan kapan Q naik (sekitar t = 30 ns karena 2×t_pd) dan kapan Q turun (t = 60 ns karena 1×t_pd). Latihan: selesaikan deret 6 transisi pulsa dengan kasus S dan R bertumpang tindih 5 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan respon waktu ideal dan delay tetap pada SR latch NOR. Karakteristik switching terperinci IC CMOS dan TTL dibahas di Bab 15 dan Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.C. Menjadi dasar perbandingan langsung dengan topologi NAND aktif-LOW di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar transisi naik Q dari S pada waktu yang persis sama dengan transisi turun Q dari R (mengabaikan perbedaan jumlah tingkat gerbang 2×t_pd dibanding 1×t_pd).</p>
  </details>
  <details>
  <summary><h3>E. Contoh implementasi praktis dengan IC gerbang NOR SN74LS02 / SN74HC02</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun panduan perakitan SR latch menggunakan dua gerbang NOR diskrit dan verifikasi tegangan keluaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IC SN74LS02 (quad 2-input NOR, VCC = 5 V) atau SN74HC02 (VCC = 2–6 V)</li>
    <li>resistor pull-down 10 kOhm pada input S dan R agar tidak mengambang (floating)</li>
    <li>kapasitor decoupling 100 nF pada pin daya VCC-GND</li>
    <li>indikator LED dengan resistor seri 330 Ohm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Contoh implementasi praktis dengan IC gerbang NOR SN74LS02 / SN74HC02 meliputi: IC SN74LS02 (quad 2-input NOR, VCC = 5 V) atau SN74HC02 (VCC = 2–6 V); resistor pull-down 10 kOhm pada input S dan R agar tidak mengambang (floating); kapasitor decoupling 100 nF pada pin daya VCC-GND. Rujukan kuantitatif dan satuan mengikuti konvensi indikator LED dengan resistor seri 330 Ohm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus LED pada VCC = 5 V dan V_F = 2,0 V dengan V_OL = 0,35 V: I_LED = (5 - 2,0 - 0,35) / 330 ≈ 8,0 mA (batas aman I_OL SN74LS02 adalah 8 mA). Untuk input mengambang TTL, pull-down tidak boleh terlalu besar agar tegangan rendah tetap ≤ 0,8 V (batas I_IL = -0,4 mA → R ≤ 2 kOhm untuk LS-TTL, atau 10 kOhm untuk CMOS HC). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai resistor pull-down maksimum untuk input S pada SN74LS02 bila V_IL(max) = 0,8 V dan I_IL(max) = 0,4 mA: R_max = 0,8 / 0,0004 = 2.000 Ohm (gunakan 1 kOhm atau 1,5 kOhm agar aman). Bandingkan dengan SN74HC02 (I_I = 1 uA) yang leluasa memakai 10 kOhm. Latihan: rancang skema pin lengkap memakai gerbang 1 dan 2 dari SN74HC02.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup perakitan verifikasi SR latch NOR diskrit. Aplikasi debouncer sakelar SPDT lengkap dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 2.D. Menutup Bab 2 dan mengantar ke varian SR latch NAND aktif-LOW pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang resistor pull-down 10 kOhm atau 100 kOhm pada keluarga Bipolar LS-TTL sehingga tegangan jatuh akibat arus I_IL mengangkat input di atas V_IL(max) = 0,8 V dan memicu reset palsu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: S'R' Latch Berbasis Gerbang NAND (Aktif-LOW)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi SR latch aktif-LOW memakai dua gerbang NAND silang, perbedaannya terhadap NOR, dan penggunaannya sebagai dasar latch tergerbang.</p>
  <details>
  <summary><h3>A. Topologi SbarRbar latch berbasis gerbang NAND silang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkonstruksi SbarRbar latch dengan dua gerbang NAND 2-masukan dan menjelaskan mengapa kedua input bekerja aktif-LOW.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input Sbar (Set aktif-LOW) dan Rbar (Reset aktif-LOW)</li>
    <li>NAND-1 menerima Sbar dan Qbar menghasilkan Q</li>
    <li>NAND-2 menerima Rbar dan Q menghasilkan Qbar</li>
    <li>sifat dominan input 0 pada gerbang NAND (Mano &amp; Ciletti, 2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Topologi SbarRbar latch berbasis gerbang NAND silang meliputi: Input Sbar (Set aktif-LOW) dan Rbar (Reset aktif-LOW); NAND-1 menerima Sbar dan Qbar menghasilkan Q; NAND-2 menerima Rbar dan Q menghasilkan Qbar. Rujukan kuantitatif dan satuan mengikuti konvensi sifat dominan input 0 pada gerbang NAND (Mano &amp; Ciletti, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan aljabar: Q+ = NAND(Sbar, Qbar) = NOT(Sbar · Qbar) dan Qbar+ = NAND(Rbar, Q) = NOT(Rbar · Q). Nilai Sbar = 0 memaksa Q+ = 1; nilai Rbar = 0 memaksa Qbar+ = 1 sehingga Q+ = 0 (ketika Sbar = 1). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri saat kondisi awal Q = 0, Qbar = 1, lalu Sbar turun ke 0 (Rbar = 1): NAND-1 menerima (0,1) menghasilkan Q = 1; lalu NAND-2 menerima (1,1) menghasilkan Qbar = 0. Latihan: buktikan apa yang terjadi ketika Sbar kembali ke 1 (HOLD).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada topologi aktif-LOW murni. Penambahan inverter depan atau gerbang kontrol enable dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2. Dilanjutkan ke Subbab 3.B mengenai tabel fungsi lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan tombol pull-down ke GND sambil mengira keadaan diam (0,0) adalah HOLD; pada NAND aktif-LOW keadaan HOLD justru (1,1).</p>
  </details>
  <details>
  <summary><h3>B. Tabel karakteristik aktif-LOW dan persamaan Q+</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel fungsi 4 baris dan persamaan Boolean karakteristik Q+ = NOT(Sbar) + Rbar · Q dengan kendala Sbar + Rbar ≥ 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi HOLD: Sbar = 1, Rbar = 1</li>
    <li>kondisi SET: Sbar = 0, Rbar = 1 → Q = 1</li>
    <li>kondisi RESET: Sbar = 1, Rbar = 0 → Q = 0</li>
    <li>kondisi terlarang: Sbar = 0, Rbar = 0 → Q = Qbar = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Tabel karakteristik aktif-LOW dan persamaan Q+ meliputi: Kondisi HOLD: Sbar = 1, Rbar = 1; kondisi SET: Sbar = 0, Rbar = 1 → Q = 1; kondisi RESET: Sbar = 1, Rbar = 0 → Q = 0. Rujukan kuantitatif dan satuan mengikuti konvensi kondisi terlarang: Sbar = 0, Rbar = 0 → Q = Qbar = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan S = NOT(Sbar) dan R = NOT(Rbar), persamaan tereduksi menjadi Q+ = NOT(Sbar) + Rbar · Q, dengan syarat sah NOT(Sbar) · NOT(Rbar) = 0 (artinya Sbar dan Rbar tidak boleh sama-sama bernilai 0). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bangun tabel kebenaran 8 baris (Sbar, Rbar, Q → Q+) dan tunjukkan dua baris terlarang (0,0,0) serta (0,0,1). Konfirmasi bahwa pada (1,1,0) hasilnya 0 dan (1,1,1) hasilnya 1. Latihan: ubah ekspresi Q+ = Sbar' + Rbar·Q menjadi bentuk kanonik SOP.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembahasan detail K-map (merujuk Buku 27). Analisis perbandingan langsung dengan NOR dirinci pada Subbab 3.C.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.A. Dilanjutkan ke Subbab 3.C untuk perbandingan ekuivalensi De Morgan NOR versus NAND.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara output terlarang NOR (Q=Qbar=0) dan output terlarang NAND (Q=Qbar=1) saat menganalisis gelombang logika dengan penganalisis logika.</p>
  </details>
  <details>
  <summary><h3>C. Kesetaraan dualitas De Morgan antara latch NOR dan NAND</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bagaimana dua gerbang NAND dengan input terinversi identik dengan SR latch NOR aktif-HIGH.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum De Morgan: NOT(A + B) = NOT(A) · NOT(B) dan NOT(A · B) = NOT(A) + NOT(B)</li>
    <li>simbol gerbang bubbled-OR ekuivalen dengan NAND</li>
    <li>hubungan input (S, R) aktif-HIGH dengan (Sbar, Rbar) aktif-LOW</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Kesetaraan dualitas De Morgan antara latch NOR dan NAND meliputi: Hukum De Morgan: NOT(A + B) = NOT(A) · NOT(B) dan NOT(A · B) = NOT(A) + NOT(B); simbol gerbang bubbled-OR ekuivalen dengan NAND; hubungan input (S, R) aktif-HIGH dengan (Sbar, Rbar) aktif-LOW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika Sbar = NOT(S) dan Rbar = NOT(R), maka Q+ = NOT(Sbar · Qbar) = NOT(Sbar) + NOT(Qbar) = S + Q (untuk kondisi perantara), dan bentuk keseluruhan mempertahankan tabel kebenaran IDENTIK dengan NOR latch aktif-HIGH (Harris &amp; Harris, 2007). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan dengan substitusi aljabar bahwa mengubah gerbang NAND menjadi bentuk bubble-input OR langsung menunjukkan fungsi Set/Reset aktif-LOW. Latihan: gambarkan skematik konversi SR latch aktif-HIGH memakai 1 IC SN74HC00 (4 gerbang NAND: 2 sebagai inverter input, 2 sebagai latch inti).</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi gerbang universal umum dibahas mendalam di Buku 26; subbab ini hanya memfokuskan dualitas pada pasangan umpan balik bistabil.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.B dan Buku 26. Menjadi jembatan logis ke rangkaian gated SR latch pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan inverter di keluaran alih-alih di masukan saat mencoba mengubah SbarRbar latch menjadi SR aktif-HIGH, yang justru menukar label Q dan Qbar.</p>
  </details>
  <details>
  <summary><h3>D. Analisis diagram waktu SbarRbar latch dan kondisi transisi (0, 0) ke (1, 1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis urutan perubahan Q dan Qbar terhadap pulsa negatif Sbar dan Rbar, termasuk latensi jalur 1 gerbang dan 2 gerbang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pulsa aktif-LOW (negatif)</li>
    <li>latensi propagasi langsung Sbar → Q (1×t_pd) berbanding Rbar → Qbar → Q (2×t_pd)</li>
    <li>keadaan sementara Q = Qbar = 1 saat Sbar = Rbar = 0</li>
    <li>lomba sinyal saat keduanya naik serentak ke 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Analisis diagram waktu SbarRbar latch dan kondisi transisi (0, 0) ke (1, 1) meliputi: Pulsa aktif-LOW (negatif); latensi propagasi langsung Sbar → Q (1×t_pd) berbanding Rbar → Qbar → Q (2×t_pd); keadaan sementara Q = Qbar = 1 saat Sbar = Rbar = 0. Rujukan kuantitatif dan satuan mengikuti konvensi lomba sinyal saat keduanya naik serentak ke 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan t_pd = 8 ns per gerbang NAND (kelas SN74HC00 pada 5 V): respon SET pada Q terjadi 8 ns setelah Sbar turun ke 0, sedangkan respon RESET pada Q terjadi 16 ns setelah Rbar turun ke 0 (melalui Qbar terlebih dahulu). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan kondisi awal Q = 1, Qbar = 0, Sbar = Rbar = 1. Pada t = 10 ns, Rbar turun menjadi 0 selama 40 ns lalu kembali ke 1. Tentukan waktu berubahnya Qbar (18 ns) dan Q (26 ns). Latihan: gambarkan diagram waktu jika Sbar dan Rbar sama-sama 0 pada t = 80–100 ns lalu naik serentak.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada respon waktu latch NAND tanpa clock. Analisis timing setup/hold edge-triggered dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.C. Menjadi dasar analisis debouncer sakelar aktif-LOW pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi sementara Q = Qbar = 1 saat menyambung ke rangkaian hilir, yang dapat memicu lonjakan glitch pada gerbang logika berikutnya.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan antara latch NOR dan latch NAND dalam desain rangkaian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi jumlah gerbang, kompatibilitas tombol pull-up, dan ketersediaan IC seri 74xx antara kedua topologi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan NAND dalam jumlah transistor CMOS (area lebih kecil pada IC)</li>
    <li>kecocokan input aktif-LOW dengan konfigurasi resistor pull-up + sakelar ke GND (lebih tahan derau EMI)</li>
    <li>konsistensi dengan pin PREbar/CLRbar IC standar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Pemilihan antara latch NOR dan latch NAND dalam desain rangkaian meliputi: Keunggulan NAND dalam jumlah transistor CMOS (area lebih kecil pada IC); kecocokan input aktif-LOW dengan konfigurasi resistor pull-up + sakelar ke GND (lebih tahan derau EMI); konsistensi dengan pin PREbar/CLRbar IC standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan 4 kriteria: (1) polaritas sinyal kendali dari modul sebelumnya, (2) ketersediaan gerbang sisa pada PCB (74HC00 vs 74HC02), (3) kebutuhan input aktif-LOW pada tombol fisik, (4) kompatibilitas ke blok gated latch (Bab 4). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Studi kasus: sebuah PCB memiliki 2 gerbang NAND kosong pada IC 74HC00 dan satu sakelar SPDT menuju ground. Pilih topologi SbarRbar latch NAND agar nol penambahan IC baru dan komponen pull-up standar 10 kOhm. Latihan: evaluasilah kasus kedua di mana sinyal kontrol berasal dari komparator aktif-HIGH.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis tata letak PCB frekuensi tinggi. Pembahasan debouncer sakelar SPDT terperinci ada di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 3.D. Menutup Bab 3 dan membuka perancangan latch terkendali sinyal enable di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih NOR latch saat semua sinyal sistem bersifat aktif-LOW hanya karena terbiasa dengan bentuk buku teks, sehingga membuang dua gerbang inverter tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Gated SR Latch dengan Sinyal Enable</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gerbang kontrol (enable/gate) pada SR latch untuk membatasi kapan perubahan masukan boleh memengaruhi keadaan tersimpan.</p>
  <details>
  <summary><h3>A. Kebutuhan sinyal kontrol enable dan struktur gated SR latch</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa latch asinkron murni sulit disinkronkan dalam sistem multi-tahap serta peran input Enable (EN atau G).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input Enable (EN atau C/G)</li>
    <li>arsitektur dua gerbang NAND (atau AND) pengontrol di depan inti SbarRbar latch (atau NOR latch)</li>
    <li>perbedaan fungsional antara mode terkunci (EN = 0) dan mode terbuka/transparan (EN = 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Kebutuhan sinyal kontrol enable dan struktur gated SR latch meliputi: Input Enable (EN atau C/G); arsitektur dua gerbang NAND (atau AND) pengontrol di depan inti SbarRbar latch (atau NOR latch); perbedaan fungsional antara mode terkunci (EN = 0) dan mode terbuka/transparan (EN = 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gated SR latch berbasis 4 gerbang NAND: Sbar_int = NAND(S, EN) dan Rbar_int = NAND(R, EN). Jika EN = 0, maka Sbar_int = Rbar_int = 1 sehingga inti latch selalu dalam mode HOLD terlepas dari perubahan S dan R (Mano &amp; Ciletti, 2018). Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan keluaran Sbar_int dan Rbar_int untuk semua 4 kombinasi (S, R) saat EN = 0 (hasil selalu 1,1 → HOLD) dan saat EN = 1 (hasil Sbar_int = NOT(S), Rbar_int = NOT(R) → aktif-HIGH). Latihan: rancang varian menggunakan 2 gerbang AND di depan inti SR latch NOR.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas gated SR latch berbasis level saja. Eliminasi kondisi terlarang S=R=1 menjadi D latch dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2 dan Bab 3. Dilanjutkan ke Subbab 4.B mengenai tabel karakteristik gated SR latch.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira input EN pada gated SR latch bekerja seperti clock edge-triggered; kenyataannya selama EN = 1 setiap perubahan S atau R langsung tembus ke Q.</p>
  </details>
  <details>
  <summary><h3>B. Tabel karakteristik dan persamaan keadaan gated SR latch</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan tabel kebenaran 4-input (EN, S, R, Q) dan persamaan aljabar tereduksi untuk kondisi sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode HOLD paksa saat EN = 0 (don't care X pada S dan R)</li>
    <li>mode operasional normal saat EN = 1</li>
    <li>kondisi terlarang EN = 1, S = 1, R = 1</li>
    <li>notasi X (don't care) pada tabel fungsi datasheet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Tabel karakteristik dan persamaan keadaan gated SR latch meliputi: Mode HOLD paksa saat EN = 0 (don't care X pada S dan R); mode operasional normal saat EN = 1; kondisi terlarang EN = 1, S = 1, R = 1. Rujukan kuantitatif dan satuan mengikuti konvensi notasi X (don't care) pada tabel fungsi datasheet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan karakteristik: Q+ = (EN · S) + (NOT(EN) + NOT(R)) · Q, atau ditulis bersyarat: jika EN = 0 maka Q+ = Q; jika EN = 1 maka Q+ = S + NOT(R) · Q dengan syarat S · R = 0. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi kasus EN = 1, S = 1, R = 1 lalu EN turun menjadi 0 secara mendadak (sementara S dan R tetap 1): kedua input inti NAND Sbar_int dan Rbar_int melonjak dari (0,0) ke (1,1) serentak, memicu balapan keluaran yang tidak deterministik. Latihan: lengkapi tabel kebenaran 16 baris menjadi tabel ringkas 5 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembahasan teori metastability; fokus pada mekanisme deterministik balapan jalur gerbang.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.A. Dilanjutkan ke Subbab 4.C tentang analisis transparansi dan gangguan glitch.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penutupan EN = 0 aman dilakukan ketika S = R = 1; justru transisi EN 1 → 0 saat itulah yang membekukan kondisi balapan.</p>
  </details>
  <details>
  <summary><h3>C. Masalah transparansi level dan kerentanan terhadap glitch saat EN = 1</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana derau atau glitch pada sinyal S dan R langsung terpropagasi ke Q selama pulsa EN masih aktif HIGH.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jendela transparansi (transparency window) sebesar lebar pulsa EN tinggi t_w(EN)</li>
    <li>glitch kombinasional akibat beda jalur propagasi gerbang hulu</li>
    <li>perbedaan waktu propagasi jalur S ke Q versus EN ke Q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Masalah transparansi level dan kerentanan terhadap glitch saat EN = 1 meliputi: Jendela transparansi (transparency window) sebesar lebar pulsa EN tinggi t_w(EN); glitch kombinasional akibat beda jalur propagasi gerbang hulu; perbedaan waktu propagasi jalur S ke Q versus EN ke Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah gerbang pada jalur EN → Q sama dengan jalur S → Q yaitu 3 tingkat gerbang NAND (atau 2 tingkat sebelum Qbar → 3 tingkat ke Q). Jika t_pd tiap gerbang 10 ns, delay total t_pd(EN→Q) ≈ 20–30 ns. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan pulsa EN = 1 selama t = 20–80 ns, kondisi awal Q = 0, S = 0, R = 0. Pada t = 40 ns muncul glitch positif sempit pada S selebar 18 ns. Tunjukkan bahwa Q akan berbalik ke 1 dan tetap terkunci 1 bahkan setelah glitch hilang dan EN turun ke 0! Latihan: tentukan lebar glitch minimum yang mampu memicu latch.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kerentanan praktis level-sensitive SR latch. Solusi master-slave dan pemicuan tepi dibahas pada Bab 6 dan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.B. Menjadi motivasi utama mengapa sistem sekuensial sinkron beralih ke D latch (Bab 5) dan flip-flop tepi (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sinyal hasil decoding alamat yang rentan glitch langsung ke input S/R tanpa memastikan sinyal sudah stabil sebelum EN naik.</p>
  </details>
  <details>
  <summary><h3>D. Analisis diagram waktu gated SR latch dengan urutan pulsa EN</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun diagram waktu presisi untuk membedakan perubahan S/R saat EN = 0 (diabaikan) dan saat EN = 1 (ditangkap).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas awal dan akhir jendela sampling EN</li>
    <li>propagasi dua fase (gerbang kendali lalu inti latch)</li>
    <li>perubahan keluaran Q yang terjadi berkali-kali dalam satu periode EN = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Analisis diagram waktu gated SR latch dengan urutan pulsa EN meliputi: Batas awal dan akhir jendela sampling EN; propagasi dua fase (gerbang kendali lalu inti latch); perubahan keluaran Q yang terjadi berkali-kali dalam satu periode EN = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan evaluasi per segmen waktu: (1) identifikasi interval EN = 1, (2) di dalam interval tersebut terapkan aturan SR latch aktif-HIGH dengan penundaan propagasi, (3) di luar interval tahan nilai Q terakhir sebelum EN turun ke 0. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun tabel kronologis 8 langkah waktu untuk sinyal EN aktif pada [10,50] ns dan [90,130] ns, sementara S berdenyut pada [0,20] ns dan R berdenyut pada [35,45] ns serta [70,80] ns. Tunjukkan mengapa pulsa R pada [70,80] ns sama sekali diabaikan. Latihan: gambar gelombang Q untuk sinyal S/R berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penelusuran diagram waktu ideal dan delay tetap. Parameter setup/hold datasheet formal dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.C. Dilanjutkan ke Subbab 4.E mengenai implementasi menggunakan IC SN74HC00.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek nilai S dan R tepat pada saat EN naik saja seolah-olah rangkaian adalah edge-triggered, padahal perubahan S/R di akhir pulsa EN tetap mengubah Q.</p>
  </details>
  <details>
  <summary><h3>E. Implementasi 1 paket IC SN74HC00 dan pengamatan logika</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan keempat gerbang NAND di dalam satu IC SN74HC00 untuk membentuk satu unit gated SR latch lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>IC quad 2-input NAND SN74HC00 (PDIP-14, pin 14 VCC, pin 7 GND)</li>
    <li>alokasi gerbang 1 &amp; 2 sebagai pengendali EN, gerbang 3 &amp; 4 sebagai inti SbarRbar latch</li>
    <li>pengujian empat mode fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Implementasi 1 paket IC SN74HC00 dan pengamatan logika meliputi: IC quad 2-input NAND SN74HC00 (PDIP-14, pin 14 VCC, pin 7 GND); alokasi gerbang 1 &amp; 2 sebagai pengendali EN, gerbang 3 &amp; 4 sebagai inti SbarRbar latch; pengujian empat mode fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan pin: G1 (pin 1=S, pin 2=EN, pin 3=Sbar_int); G2 (pin 4=R, pin 5=EN, pin 6=Rbar_int); G3 (pin 9=Sbar_int, pin 10=Qbar, pin 8=Q); G4 (pin 12=Rbar_int, pin 13=Q, pin 11=Qbar). Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun prosedur uji 5 langkah: (1) EN=0 ubah S,R pastikan Q tidak berubah; (2) EN=1, S=1, R=0 pastikan Q=1; (3) EN=0 lepas S ke 0 pastikan Q tetap 1; (4) EN=1, S=0, R=1 pastikan Q=0; (5) ukur tegangan V_OH dan V_OL. Latihan: hitung total konsumsi arus statis maksimum SN74HC00 pada VCC=5 V (data keluarga HC mikroampere).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan satu IC quad NAND standar tanpa komponen tambahan khusus. Aplikasi lanjut dalam register buffer dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 4.D. Menutup Bab 4 dan mengantar ke eliminasi kondisi terlarang pada Gated D Latch di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyambungkan kapasitor bypass 100 nF atau membiarkan input yang sedang tidak dipakai mengambang pada CMOS HC sehingga IC memanas dan berosilasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gated D Latch dan Sifat Transparan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana penambahan inverter tunggal pada gated SR latch menghilangkan kondisi terlarang dan menghasilkan D latch yang paling luas digunakan dalam sistem digital.</p>
  <details>
  <summary><h3>A. Eliminasi kondisi terlarang melalui input tunggal Data (D)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan modifikasi R = NOT(S) = NOT(D) yang menjamin S dan R tidak pernah sama-sama bernilai 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input Data (D)</li>
    <li>input Enable/Gate (EN atau LE)</li>
    <li>penghubung inverter dari D ke terminal R</li>
    <li>eliminasi total kondisi terlarang S=R=1 serta kondisi HOLD eksplisit saat EN=1 (Harris &amp; Harris, 2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Eliminasi kondisi terlarang melalui input tunggal Data (D) meliputi: Input Data (D); input Enable/Gate (EN atau LE); penghubung inverter dari D ke terminal R. Rujukan kuantitatif dan satuan mengikuti konvensi eliminasi total kondisi terlarang S=R=1 serta kondisi HOLD eksplisit saat EN=1 (Harris &amp; Harris, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari Q+ = S + NOT(R) · Q dengan S = D dan R = NOT(D), diperoleh Q+ = D + D · Q = D (saat EN = 1). Saat EN = 0, kedua input inti NAND bernilai 1 sehingga Q+ = Q. Rujukan: (Harris &amp; Harris, 2007; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan secara aljabar Boolean bahwa S · R = D · NOT(D) = 0 selalu terpenuhi sehingga keadaan terlarang secara struktural mustahil terjadi (selama inverter memiliki delay yang wajar). Latihan: rancang variasi 4 gerbang NAND murni di mana inverter dibuat dari satu gerbang NAND pengendali kedua yang menerima Sbar_int dan EN.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas D latch pemicu level. Pemicuan tepi D flip-flop dibahas pada Bab 6 sampai Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 4. Dilanjutkan ke Subbab 5.B tentang tabel fungsi dan persamaan karakteristik D latch.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa inverter tambahan menambah beda delay antara jalur S dan jalur R, yang dapat menimbulkan pulsa singkat transisi (static hazard) di dalam inti latch.</p>
  </details>
  <details>
  <summary><h3>B. Tabel karakteristik dan analisis jalur delay internal D latch</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum tabel fungsi ringkas D latch dan membandingkan jalur propagasi D ke Q terhadap EN ke Q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode HOLD (EN = 0, D = X → Q+ = Q)</li>
    <li>mode transparan (EN = 1, D = 0 → Q+ = 0</li>
    <li>EN = 1, D = 1 → Q+ = 1)</li>
    <li>perbedaan t_pd(D→Q) dan t_pd(EN→Q)</li>
    <li>spesifikasi khas IC latch modern seperti SN74HC373 / SN74HC573</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Tabel karakteristik dan analisis jalur delay internal D latch meliputi: Mode HOLD (EN = 0, D = X → Q+ = Q); mode transparan (EN = 1, D = 0 → Q+ = 0; EN = 1, D = 1 → Q+ = 1). Rujukan kuantitatif dan satuan mengikuti konvensi spesifikasi khas IC latch modern seperti SN74HC373 / SN74HC573.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan karakteristik lengkap: Q+ = (EN · D) + (NOT(EN) · Q). Jika t_pd_inv = 7 ns dan t_pd_nand = 8 ns, jalur D → Q melalui Qbar dapat mencapai 4 tingkat gerbang (~31 ns), sementara EN → Q lebih pendek (~24 ns). Rujukan: (Harris &amp; Harris, 2007; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung selisih waktu propagasi dari D menuju Q saat D berubah 0 → 1 dibanding saat D berubah 1 → 0 pada arsitektur 4-NAND + 1-inverter. Latihan: susun tabel kebenaran 8 baris (EN, D, Q → Q+) dan konfirmasi lewat peta Karnaugh.</p>
  <h4>Batas Cakupan</h4>
  <p>Datasheet seri 74HC373/573 disebutkan sebagai referensi konteks industri latch 8-bit; tidak menguraikan pinout seluruh IC oktal.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.A. Dilanjutkan ke Subbab 5.C mengenai sifat transparan dan konsep race-through.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka D latch 100% bebas glitch saat D berubah di dekat waktu penutupan EN; padahal melanggar setup/hold di sekitar tepi turun EN tetap dapat menangkap nilai yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Sifat transparan dan bahaya race-through dalam jalur umpan balik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendemonstrasikan mengapa D latch tidak dapat langsung dihubungkan melingkar (Q kembali ke input D) untuk membuat rangkaian pembagi frekuensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat transparan saat EN = 1</li>
    <li>fenomena race-through (sinyal memutari loop umpan balik berkali-kali selama satu pulsa EN aktif)</li>
    <li>osilasi tidak terkendali pada jalur Qbar → D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Sifat transparan dan bahaya race-through dalam jalur umpan balik meliputi: Sifat transparan saat EN = 1; fenomena race-through (sinyal memutari loop umpan balik berkali-kali selama satu pulsa EN aktif); osilasi tidak terkendali pada jalur Qbar → D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat terjadinya osilasi race-through: lebar pulsa aktif t_w(EN) lebih dari t_pd(D→Qbar). Karena pulsa clock sistem umumnya jauh lebih lebar daripada satu t_pd latch, keluaran Q akan bolak-balik (toggle) berulang kali dalam satu siklus clock. Rujukan: (Harris &amp; Harris, 2007; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji numerik: sebuah D latch memiliki t_pd(D→Qbar) = 15 ns dan input Qbar disambung langsung ke D. Jika diberi pulsa EN = 1 selebar 100 ns, berapa kali kira-kira Q berubah keadaan? Taksiran kasar: floor(100 / 15) ≈ 6 transisi (tidak menentu saat EN turun). Latihan: tentukan syarat lebar pulsa maksimum agar hanya terjadi 1 kali toggle (praktis sulit dijamin).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas keterbatasan race-through secara fungsional untuk mendorong kebutuhan desain Master-Slave (Bab 7) dan Edge-Triggered (Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.B. Dilanjutkan ke Subbab 5.D tentang konstruksi CMOS berbasis transmission gate.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa semua elemen penyimpanan 1-bit yang diberi nama 'D' dapat dirangkai sebagai pembagi frekuensi ÷2 dengan menyambung Qbar ke D; ini hanya benar pada D flip-flop tepi, BUKAN D latch.</p>
  </details>
  <details>
  <summary><h3>D. Implementasi D latch berbasis CMOS transmission gate</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan struktur hemat-transistor D latch modern pada chip CMOS menggunakan dua transmission gate (TG) dan dua inverter.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transmission gate (pasangan paralel NMOS dan PMOS)</li>
    <li>inverter umpan balik</li>
    <li>keadaan EN = 1 (TG-1 terbuka/ON meneruskan D, TG-2 mati/OFF memutus loop)</li>
    <li>keadaan EN = 0 (TG-1 mati, TG-2 hidup mengunci Q) (Harris &amp; Harris, 2007)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Implementasi D latch berbasis CMOS transmission gate meliputi: Transmission gate (pasangan paralel NMOS dan PMOS); inverter umpan balik; keadaan EN = 1 (TG-1 terbuka/ON meneruskan D, TG-2 mati/OFF memutus loop). Rujukan kuantitatif dan satuan mengikuti konvensi keadaan EN = 0 (TG-1 mati, TG-2 hidup mengunci Q) (Harris &amp; Harris, 2007).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan transistor: topologi gerbang logika klasik membutuhkan sekitar 20 transistor, sedangkan D latch transmission gate hanya butuh sekitar 8–10 transistor (termasuk inverter pembalik EN) dengan delay lebih rendah dan konsumsi daya statis mikroampere. Rujukan: (Harris &amp; Harris, 2007; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri jalur sinyal saat EN = 1 (ENbar = 0) dan D = 1: TG-1 menghantarkan logika 1 ke node internal X, inverter pertama menghasilkan Qbar = 0, inverter kedua menghasilkan Q = 1; sementara TG-2 terbuka sehingga tidak terjadi konflik tegangan (contention). Latihan: gambarkan keadaan kedua TG saat EN turun ke 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip fungsional topologi tingkat switch CMOS. Fisika transistor MOSFET, ukuran W/L, dan kurva kapasitansi parasitik merujuk pada rumpun Perangkat Semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.C. Menjadi jembatan penting menuju arsitektur Master-Slave CMOS pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kedua transmission gate hidup bersamaan akibat skew antara sinyal EN dan ENbar, yang menimbulkan hubung singkat sementara antara keluaran D dan umpan balik Q.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan sah D latch dalam desain digital (time borrowing &amp; buffer alamat)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan di mana D latch justru lebih unggul daripada flip-flop, seperti pada demultipleksing bus alamat/data dan penahan daya rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep demultipleksing bus alamat-data (misal sinyal ALE pada mikrokontroler klasik)</li>
    <li>penahanan nilai sementara saat bus berpindah fase</li>
    <li>konsep singkat time borrowing antar tahap logika</li>
    <li>perbandingan daya dengan flip-flop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Penggunaan sah D latch dalam desain digital (time borrowing &amp; buffer alamat) meliputi: Konsep demultipleksing bus alamat-data (misal sinyal ALE pada mikrokontroler klasik); penahanan nilai sementara saat bus berpindah fase; konsep singkat time borrowing antar tahap logika. Rujukan kuantitatif dan satuan mengikuti konvensi perbandingan daya dengan flip-flop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam demultipleksing bus: saat ALE = 1, D latch transparan meloloskan alamat A0–A7; sebelum bus berganti menjadi data D0–D7, ALE turun ke 0 untuk mengunci alamat selama sisa siklus baca/tulis. Rujukan: (Harris &amp; Harris, 2007; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analisis urutan waktu siklus baca memori: t = 0–50 ns bus berisi alamat, ALE = 1 (t = 10–40 ns), t = 50–100 ns bus berisi data. Verifikasi bahwa data pada t = 50–100 ns tidak merusak alamat yang sudah dikunci oleh D latch. Latihan: identifikasi apakah sinyal tulis SRAM lebih cocok dikendalikan latch transparan atau flip-flop tepi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi gambaran aplikasi sistem pada level blok. Protokol bus mikroprosesor penuh merujuk pada rumpun sistem tertanam dan arsitektur komputer (Bidang 08).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 5.D. Menutup kelompok latch (Bab 2–5) dan mempersiapkan transisi menuju pemicuan tepi clock pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghindari D latch secara dogmatis di semua keadaan padahal pada antarmuka bus alamat/data tertentu D latch menghemat area gerbang dan daya secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Prinsip Pemicuan Tepi Clock (Rising dan Falling Edge)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi titik balik dari elemen memori level-sensitive menuju elemen memori sinkron edge-triggered yang menjadi tulang punggung sistem digital modern.</p>
  <details>
  <summary><h3>A. Karakteristik sinyal clock digital dan parameter dasar gelombang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan parameter kunci sinyal clock: periode T, frekuensi f, duty cycle, rise time t_r, dan fall time t_f.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode clock T (detik/ns)</li>
    <li>frekuensi f = 1/T (Hz/MHz)</li>
    <li>lebar pulsa tinggi t_H dan rendah t_L</li>
    <li>duty cycle D_c = (t_H / T) × 100%</li>
    <li>waktu naik t_r (10% ke 90%) dan waktu turun t_f (90% ke 10%)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Karakteristik sinyal clock digital dan parameter dasar gelombang meliputi: Periode clock T (detik/ns); frekuensi f = 1/T (Hz/MHz); lebar pulsa tinggi t_H dan rendah t_L. Rujukan kuantitatif dan satuan mengikuti konvensi waktu naik t_r (10% ke 90%) dan waktu turun t_f (90% ke 10%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan dasar: f = 1 / T, T = t_H + t_L, D_c = (t_H / T) × 100%. Standar datasheet CMOS seperti SN74HC74 (Texas Instruments, 2021) mensyaratkan t_r dan t_f maksimum (misal ~500 ns pada VCC = 4,5 V) agar transisi tidak memicu osilasi ganda. Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung periode, t_H, dan t_L untuk sinyal clock 25 MHz dengan duty cycle 40%: T = 1/(25×10^6) = 40 ns, t_H = 0,4 × 40 = 16 ns, t_L = 24 ns. Latihan: tentukan frekuensi maksimum yang masih aman bila t_H(min) = t_L(min) = 16 ns pada duty cycle 50% (T_min = 32 ns → 31,25 MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas parameter geometri dan batas waktu sinyal clock digital. Perancangan osilator kristal analog dan PLL dibahas pada cabang Elektronika Analog.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5. Dilanjutkan ke Subbab 6.B tentang perbedaan pemicuan tepi naik dan tepi turun.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira clock 20 MHz dengan duty cycle 20% aman dipakai pada IC dengan t_H(min) = 16 ns; faktanya t_H hanya 10 ns sehingga melanggar batas lebar pulsa minimum.</p>
  </details>
  <details>
  <summary><h3>B. Pemicuan tepi naik (rising edge) versus tepi turun (falling edge)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan respon flip-flop positif edge-triggered dan negatif edge-triggered terhadap satu siklus clock lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Positive-edge-triggered (rising edge, 0 ke 1, ditandai panah atas)</li>
    <li>negative-edge-triggered (falling edge, 1 ke 0, ditandai bubble + panah bawah)</li>
    <li>jendela sampling sangat sempit di sekitar ambang tegangan V_T (~VCC/2 untuk CMOS, ~1,4 V untuk TTL)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Pemicuan tepi naik (rising edge) versus tepi turun (falling edge) meliputi: Positive-edge-triggered (rising edge, 0 ke 1, ditandai panah atas); negative-edge-triggered (falling edge, 1 ke 0, ditandai bubble + panah bawah); jendela sampling sangat sempit di sekitar ambang tegangan V_T (~VCC/2 untuk CMOS, ~1,4 V untuk TTL).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluaran Q hanya berubah mengikuti persamaan karakteristik tepat setelah kejadian tepi aktif (CLK naik atau turun) ditambah t_pd(CLK→Q). Di luar transisi tepi tersebut, perubahan pada masukan D, J, K, atau T sepenuhnya diabaikan. Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan keluaran dua D flip-flop (satu rising-edge seperti SN74HC74 dan satu falling-edge) yang diberi sinyal clock 1 MHz yang sama dan sinyal data D yang berubah di pertengahan fase HIGH dan LOW. Tunjukkan bahwa keluaran keduanya bergeser setengah periode (500 ns). Latihan: gambarkan simbol IEEE Std 91 untuk keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku ideal pada tepi aktif. Mekanisme sirkuit internal pembentuk pulsa tepi dibahas pada Subbab 6.C dan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.A. Dilanjutkan ke Subbab 6.C tentang teknik deteksi tepi RC dan delay gerbang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan flip-flop rising-edge dan falling-edge dalam satu rantai tanpa memperhitungkan bahwa waktu yang tersedia untuk logika kombinasional berkurang menjadi setengah periode clock (T/2).</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme pembangkitan pulsa tepi: jaringan RC versus delay gerbang (pulse-narrowing)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep klasik pembuatan pemicu tepi singkat menggunakan gerbang AND dengan salah satu input terinversi yang terlambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian edge detector (AND antara CLK dan NOT(CLK_delayed))</li>
    <li>lebar pulsa sempit t_pulse ≈ t_pd(inverter)</li>
    <li>perbedaan terhadap rangkaian diferensiator RC pasif</li>
    <li>kelemahan metode RC pada CMOS modern (tidak disarankan untuk sinyal lambat)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Mekanisme pembangkitan pulsa tepi: jaringan RC versus delay gerbang (pulse-narrowing) meliputi: Rangkaian edge detector (AND antara CLK dan NOT(CLK_delayed)); lebar pulsa sempit t_pulse ≈ t_pd(inverter); perbedaan terhadap rangkaian diferensiator RC pasif. Rujukan kuantitatif dan satuan mengikuti konvensi kelemahan metode RC pada CMOS modern (tidak disarankan untuk sinyal lambat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gerbang AND 2-masukan dengan input A = CLK dan B = NOT(CLK) yang dilewatkan rantai 3 inverter (delay 3×t_pd): saat CLK naik 0 → 1, input B masih bertahan 1 selama 3×t_pd sehingga keluaran menghasilkan pulsa positif berdurasi ≈ 3×t_pd (Mano &amp; Ciletti, 2018). Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung lebar pulsa pemicu yang dihasilkan jika tiap inverter memiliki t_pd = 6 ns dan digunakan 3 inverter: t_pulse ≈ 18 ns. Evaluasi apakah pulsa 18 ns terlalu sempit jika latch di belakangnya membutuhkan t_w(min) = 20 ns. Latihan: gambarkan versi deteksi tepi turun (menggunakan gerbang NOR atau AND dengan input CLK terinversi).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan konsep deteksi tepi untuk pemahaman pedagogis; IC komersial SN74HC74 menggunakan arsitektur 6-NAND edge-triggered sejati (dibahas di Bab 8) dan master-slave CMOS (Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.B. Dilanjutkan ke Subbab 6.D mengenai konsep jendela aperture waktu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rangkaian RC diferensiator sederhana di breadboard dengan tombol manual tanpa Schmitt trigger, sehingga menghasilkan banyak tepi palsu.</p>
  </details>
  <details>
  <summary><h3>D. Konsep jendela aperture: pengantar setup time dan hold time</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan secara intuitif mengapa data harus stabil sesaat sebelum dan sesaat sesudah tepi aktif clock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu persiapan (setup time, t_su)</li>
    <li>waktu tahan (hold time, t_h)</li>
    <li>jendela aperture sampling total = t_su + t_h</li>
    <li>arti fisik pengisian kapasitansi node internal sebelum sakelar/gerbang ditutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Konsep jendela aperture: pengantar setup time dan hold time meliputi: Waktu persiapan (setup time, t_su); waktu tahan (hold time, t_h); jendela aperture sampling total = t_su + t_h. Rujukan kuantitatif dan satuan mengikuti konvensi arti fisik pengisian kapasitansi node internal sebelum sakelar/gerbang ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jendela aperture berada di rentang [t_edge - t_su, t_edge + t_h]. Contoh nilai terukur SN74LS74A: t_su = 20 ns, t_h = 5 ns → jendela terlarang perubahan data total selebar 25 ns (Texas Instruments, 1988). Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tepi naik clock tiba tepat pada t = 100 ns dan IC adalah SN74LS74A (t_su=20 ns, t_h=5 ns), tentukan interval waktu di mana input D dilarang berubah: [80 ns, 105 ns]. Ulangi untuk SN74S74 (t_su=3 ns, t_h=2 ns): [97 ns, 102 ns]. Latihan: interpretasikan arti t_h = 0 ns pada SN74HC74 (4,5 V, 25 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini bersifat pengantar konseptual; analisis persamaan ketaksamaan waktu sistem dan margin slack lengkap dibahas khusus pada Bab 15 dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.C. Dilanjutkan ke Subbab 6.E tentang clock skew dan derau tepi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira data hanya perlu stabil 'tepat satu detik/nanodetik pada saat tepi clock' dan bebas berubah tepat 1 ns sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Efek rise/fall time lambat, ringing, dan false triggering pada input clock</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi masalah sinyal clock yang tidak ideal di laboratorium dan pencegahannya dengan Schmitt trigger.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu transisi lambat (slow edge) yang menyebabkan osilasi di sekitar ambang V_T</li>
    <li>ringing/overshoot akibat kabel jumper panjang</li>
    <li>double-clocking pada sinyal mekanis (contact bounce)</li>
    <li>solusi buffer Schmitt trigger seperti SN74HC14</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Efek rise/fall time lambat, ringing, dan false triggering pada input clock meliputi: Waktu transisi lambat (slow edge) yang menyebabkan osilasi di sekitar ambang V_T; ringing/overshoot akibat kabel jumper panjang; double-clocking pada sinyal mekanis (contact bounce). Rujukan kuantitatif dan satuan mengikuti konvensi solusi buffer Schmitt trigger seperti SN74HC14.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Histeresis Schmitt trigger delta_V_T = V_T+ - V_T-. Pada SN74HC14 (VCC = 4,5 V), ambang positif dan negatif terpisah ratusan milivolt sehingga derau kecil pada lereng clock lambat tidak menghasilkan tepi tambahan. Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sinyal sinus 1 kHz (t_r sangat lambat, ~300 us) disambung langsung ke pin CLK SN74HC74 yang mensyaratkan t_r(max) = 500 ns. Jelaskan mengapa flip-flop dapat menghitung beberapa kali dalam satu siklus, dan tunjukkan perbaikan dengan menyisipkan gerbang SN74HC14 di depannya. Latihan: rancang checklist inspeksi sinyal clock di osiloskop.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis derau pantulan saluran transmisi (impedance matching PCB) dibahas pada cabang Teknik Telekomunikasi dan Desain IC Kecepatan Tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.D. Dilanjutkan ke Subbab 6.F mengenai contoh pembacaan gelombang sinkron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan tombol mekanis atau sinyal keluaran RC lambat langsung ke input CLK flip-flop tanpa debouncing atau Schmitt trigger.</p>
  </details>
  <details>
  <summary><h3>F. Latihan membaca dan memprediksi diagram waktu flip-flop pemicu tepi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pembacaan sistematis gelombang data D dan clock pada beberapa siklus berturut-turut untuk memverifikasi nilai keluaran Q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode garis vertikal bantu di setiap tepi aktif</li>
    <li>pengecekan kondisi D sesaat sebelum tepi naik</li>
    <li>penambahan offset propagasi t_pd pada gambar keluaran</li>
    <li>identifikasi perubahan D yang diabaikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Latihan membaca dan memprediksi diagram waktu flip-flop pemicu tepi meliputi: Metode garis vertikal bantu di setiap tepi aktif; pengecekan kondisi D sesaat sebelum tepi naik; penambahan offset propagasi t_pd pada gambar keluaran. Rujukan kuantitatif dan satuan mengikuti konvensi identifikasi perubahan D yang diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) tarik garis vertikal putus-putus pada setiap tepi aktif clock, (2) baca nilai D di sebelah kiri garis (sepanjang t_su), (3) pindahkan nilai tersebut ke Q dimulai pada t_edge + t_pd, (4) tarik garis datar mendatar hingga garis tepi aktif berikutnya. Rujukan: (Texas Instruments, 2021; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan clock periodik 20 ns (tepi naik pada 10, 30, 50, 70, 90 ns), t_pd = 5 ns, Q awal = 0, dan perubahan D acak di 5, 18, 25, 42, 68, 72 ns. Tentukan nilai Q setelah tiap tepi naik (pada t = 15, 35, 55, 75, 95 ns). Latihan: kerjakan ulang untuk flip-flop pemicu tepi turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada D flip-flop sederhana. Diagram waktu JK dan T flip-flop dibahas pada Bab 9 dan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 6.E. Menutup Bab 6 dan mengantar ke arsitektur Master-Slave pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca nilai D tepat di sebelah kanan garis tepi aktif clock (setelah tepi lewat), yang menyebabkan seluruh urutan bit Q tampak bergeser satu siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Arsitektur Master-Slave Flip-Flop</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi klasik dua-tahap Master-Slave yang memutus sifat transparan dengan memisahkan fase penangkapan data dan fase pembaruan keluaran.</p>
  <details>
  <summary><h3>A. Prinsip dua tahap seri: latch Master dan latch Slave</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana dua latch yang dikendalikan oleh sinyal clock komplementer mencegah jalur transparan langsung dari input ke output.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap Master (menerima input eksternal, diaktifkan CLK)</li>
    <li>tahap Slave (menggerakkan keluaran Q/Qbar, diaktifkan NOT(CLK))</li>
    <li>sifat isolasi penuh karena Master dan Slave tidak pernah aktif bersamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Prinsip dua tahap seri: latch Master dan latch Slave meliputi: Tahap Master (menerima input eksternal, diaktifkan CLK); tahap Slave (menggerakkan keluaran Q/Qbar, diaktifkan NOT(CLK)); sifat isolasi penuh karena Master dan Slave tidak pernah aktif bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada konfigurasi Master-Slave D flip-flop (negative-edge): saat CLK = 1, Master transparan dan Slave terkunci (mempertahankan Q lama). Saat CLK turun 1 → 0, Master terkunci tepat terlebih dahulu lalu Slave menjadi transparan menampilkan data yang tersimpan di Master (Harris &amp; Harris, 2007). Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri data D = 1 yang berubah menjadi 0 sebelum tepi turun CLK: selama CLK = 1, Q_master mengikuti 1 → 0, sementara Q_slave (Q) tidak bergerak sama sekali. Begitu CLK turun ke 0, Q berubah ke 0. Latihan: modifikasi inverter clock untuk menghasilkan positive-edge-triggered D flip-flop.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas prinsip umum dua tahap seri. Implementasi IC spesifik 6-NAND positive-edge SN74HC74 dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 5 dan Bab 6. Dilanjutkan ke Subbab 7.B mengenai Master-Slave JK dan masalah ones-catching.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Master dan Slave memiliki satu jalur sinyal clock tanpa inverter; hal itu hanya menciptakan latch ganda yang tetap transparan.</p>
  </details>
  <details>
  <summary><h3>B. Analisis waktu internal dan peran inverter clock pada Master-Slave</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa keterlambatan propagasi inverter antara CLK dan CLKbar serta risiko tumpang tindih singkat (clock overlap).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>CLK dan CLKbar komplementer</li>
    <li>waktu tunda inverter t_pd(inv)</li>
    <li>risiko sesaat saat CLK dan CLKbar sama-sama HIGH selama durasi t_pd(inv)</li>
    <li>skema non-overlapping clock dalam desain IC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Analisis waktu internal dan peran inverter clock pada Master-Slave meliputi: CLK dan CLKbar komplementer; waktu tunda inverter t_pd(inv); risiko sesaat saat CLK dan CLKbar sama-sama HIGH selama durasi t_pd(inv). Rujukan kuantitatif dan satuan mengikuti konvensi skema non-overlapping clock dalam desain IC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada D flip-flop Master-Slave berbasis transmission gate: untuk menghindari kebocoran data (shoot-through) saat CLK naik/turun, delay jalur inverter harus lebih kecil daripada delay propagasi tahap Master t_pd(Master) sehingga data baru tidak sempat menembus ke Slave. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji kasus: t_pd(inv) = 10 ns dan t_pd(Master) = 6 ns. Pada saat tepi turun terjadi, Slave sempat terbuka selama jendela overlap 4 ns sementara Master belum terkunci penuh, memicu kegagalan hold. Hitung t_pd(inv) maksimum agar aman (&lt; 6 ns). Latihan: bandingkan jumlah gerbang Master-Slave CMOS vs gerbang NAND.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batasan timing antar-tahap Master dan Slave. Perancangan generator clock non-overlapping penuh dibahas pada rumpun Desain IC Digital, VLSI, dan FPGA.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.A. Dilanjutkan ke Subbab 7.C mengenai fenomena ones-catching pada Master-Slave JK.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan buffer atau inverter lambat pada cabang clock menuju Slave tanpa mempertimbangkan waktu tumpang tindih antar-fase.</p>
  </details>
  <details>
  <summary><h3>C. Master-Slave SR dan JK Flip-Flop serta fenomena ones-catching</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan anomali klasik pulse-triggered JK flip-flop (seperti SN7476 lama) ketika glitch terjadi saat clock bernilai HIGH.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pulse-triggered (Master-Slave klasik) vs pure edge-triggered (SN74LS76A)</li>
    <li>fenomena ones-catching (ketika J=1 sesaat saat CLK=1 sementara Q=0 maka Master langsung mengunci 1 dan tidak dapat turun lagi sampai Q berubah)</li>
    <li>fenomena zeros-catching</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Master-Slave SR dan JK Flip-Flop serta fenomena ones-catching meliputi: Perbedaan pulse-triggered (Master-Slave klasik) vs pure edge-triggered (SN74LS76A); fenomena ones-catching (ketika J=1 sesaat saat CLK=1 sementara Q=0 maka Master langsung mengunci 1 dan tidak dapat turun lagi sampai Q berubah); fenomena zeros-catching.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena Master pada JK tipe pulse-triggered menggunakan umpan balik dari keluaran Slave Qbar ke gerbang input J (J·Qbar·CLK) dan Q ke gerbang K (K·Q·CLK): jika Q=0 dan muncul glitch J=1 selebar ≥ t_w(glitch) saat CLK=1, Master ter-SET ke 1. Meski J kembali ke 0 sebelum CLK turun, nilai 1 tetap terkunci di Master dan dipindahkan ke Q saat CLK turun (Texas Instruments, 1988). Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri skenario konkret: kondisi awal Q = 0, J = 0, K = 0. CLK naik ke 1 pada t = 0–50 ns. Pada t = 15 ns muncul glitch positif J = 1 selama 8 ns. Tunjukkan bahwa saat CLK turun di t = 50 ns, Q berubah menjadi 1 padahal saat t = 50 ns nilai J = 0! Latihan: susun skenario zeros-catching untuk kondisi awal Q = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang perbandingan lengkap karakteristik SN7476 vs SN74LS76A (diperdalam pada Bab 10 dan Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.B. Menjadi alasan penting mengapa desain modern beralih ke true edge-triggered.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka semua IC flip-flop bertanda panah turun pada clock tahan terhadap glitch selama CLK = 1; pada IC Master-Slave pulse-triggered lama (SN7476 tanpa akhiran LS/A), glitch tetap tertangkap!</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Master-Slave CMOS transmission gate versus arsitektur 6-NAND</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kompleksitas transistor, delay propagasi, dan ketahanan glitch antara dua arsitektur flip-flop paling populer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsitektur CMOS TG Master-Slave (sekitar 16–20 transistor untuk D flip-flop dasar tanpa preset/clear)</li>
    <li>arsitektur 6-NAND edge-triggered (dipakai pada SN74LS74A/SN74HC74)</li>
    <li>parameter perbandingan t_su, t_h, t_pd, dan sensitivitas clock slope</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Perbandingan Master-Slave CMOS transmission gate versus arsitektur 6-NAND meliputi: Arsitektur CMOS TG Master-Slave (sekitar 16–20 transistor untuk D flip-flop dasar tanpa preset/clear); arsitektur 6-NAND edge-triggered (dipakai pada SN74LS74A/SN74HC74); parameter perbandingan t_su, t_h, t_pd, dan sensitivitas clock slope.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada arsitektur CMOS TG: D hanya perlu stabil terhadap tepi penutupan TG Master (t_su kecil, sensitif terhadap overlap clock). Pada arsitektur 6-NAND (Bab 8): tiga pasangan SR latch saling mengunci saat tepi naik sehingga tahan penuh terhadap ones-catching dan tidak butuh clock non-overlapping. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun tabel perbandingan 4 kolom (Parameter, CMOS TG Master-Slave, 6-NAND Edge-Triggered, Pulse-Triggered JK Lama) untuk aspek: jumlah gerbang/transistor, kerentanan ones-catching, kebutuhan non-overlapping clock, dan kesesuaian untuk IC diskrit 74xx. Latihan: pilih arsitektur terbaik untuk register prosesor VLSI vs rangkaian PCB TTL.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan sifat arsitektur logika pada tingkat blok. Layout fisik silikon berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.C. Dilanjutkan ke Subbab 7.E mengenai prosedur verifikasi sinyal antara node Master dan Slave.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arsitektur CMOS TG Master-Slave tidak bisa dipakai pada kecepatan tinggi; justru di dalam prosesor dan FPGA modern, variasi dinamis/statis TG flip-flop sangat dominan.</p>
  </details>
  <details>
  <summary><h3>E. Pemodelan diagram waktu dua node internal (Q_master dan Q_slave)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pelacakan perubahan keadaan secara simultan pada node Q_master dan Q_slave untuk mendiagnosis anomali rangkaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Node tersembunyi Q_master (internal)</li>
    <li>keluaran teramati Q_slave (Q)</li>
    <li>pemisahan waktu berubahnya Q_master (saat CLK aktif Master) dan Q_slave (saat transisi CLK tepi aktif)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Pemodelan diagram waktu dua node internal (Q_master dan Q_slave) meliputi: Node tersembunyi Q_master (internal); keluaran teramati Q_slave (Q); pemisahan waktu berubahnya Q_master (saat CLK aktif Master) dan Q_slave (saat transisi CLK tepi aktif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pelacakan ganda: buat dua baris gelombang terpisah, satu untuk Q_master dan satu untuk Q_slave. Saat fase Master aktif, Q_master mengikuti input sementara Q_slave ditahan datar. Saat tepi transfer terjadi, salin nilai akhir Q_master ke Q_slave ditambah t_pd(Slave). Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan rangkaian D Master-Slave negative-edge (CLK tinggi pada [10,40] ns dan [60,90] ns). D berubah 0 → 1 pada t=20 ns, 1 → 0 pada t=35 ns, dan 0 → 1 pada t=75 ns. Gambar gelombang Q_master dan Q_slave lengkap serta buktikan nilai Q_slave pada t=45 ns (0) dan t=95 ns (1). Latihan: lakukan hal yang sama untuk varian JK Master-Slave dengan satu glitch J.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada simulasi diagram waktu konseptual. Pengukuran langsung osiloskop pada node Q_master fisik di dalam IC tertutup tidak dimungkinkan kecuali pada rangkaian diskrit 2-IC.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 7.D. Menutup Bab 7 dan mengantar ke analisis mendalam D flip-flop sejati pemicu tepi pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggambar Q_slave tanpa melacak Q_master terlebih dahulu pada soal JK Master-Slave, sehingga efek ones-catching terlewat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: D Flip-Flop Pemicu Tepi Positif (Studi SN74HC74 dan SN74LS74A)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh flip-flop terpenting dalam elektronika digital modern melalui bedah logika 6 gerbang NAND dan datasheet resmi seri 7474.</p>
  <details>
  <summary><h3>A. Topologi 6 gerbang NAND positive-edge-triggered D flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan peran tiga pasangan latch NAND internal pada topologi 6-NAND standar industri (seri 7474).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan latch masukan atas (mengontrol Sbar_out)</li>
    <li>pasangan latch masukan bawah (mengontrol Rbar_out)</li>
    <li>pasangan latch keluaran SbarRbar (menghasilkan Q dan Qbar)</li>
    <li>mekanisme penguncian input begitu CLK naik ke 1 (Mano &amp; Ciletti, 2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Topologi 6 gerbang NAND positive-edge-triggered D flip-flop meliputi: Pasangan latch masukan atas (mengontrol Sbar_out); pasangan latch masukan bawah (mengontrol Rbar_out); pasangan latch keluaran SbarRbar (menghasilkan Q dan Qbar). Rujukan kuantitatif dan satuan mengikuti konvensi mekanisme penguncian input begitu CLK naik ke 1 (Mano &amp; Ciletti, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat CLK = 0: kedua gerbang input mengunci Sbar_out = 1 dan Rbar_out = 1 (HOLD pada output), sementara data D telah mengkondisikan simpul internal. Saat CLK naik 0 → 1: tepat satu dari Sbar_out atau Rbar_out turun ke 0 berdasarkan nilai D sebelum tepi naik, lalu mengunci jalur input sehingga perubahan D setelahnya ditolak sepenuhnya. Rujukan: (Texas Instruments, 2021; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri dua kondisi: (1) D = 1 sebelum CLK naik → Sbar_out turun ke 0, memaksa Q = 1; lalu ubah D ke 0 saat CLK tetap 1 dan buktikan Sbar_out serta Rbar_out tidak berubah. (2) D = 0 sebelum CLK naik → Rbar_out turun ke 0, memaksa Q = 0. Latihan: beri label jalur umpan balik pengunci di skematik 6-NAND.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis inti 6-NAND tanpa tambahan pin preset/clear asinkron (penambahan pin PREbar dan CLRbar dibahas khusus pada Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 7. Dilanjutkan ke Subbab 8.B mengenai tabel fungsi dan karakteristik SN74HC74.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka 6-NAND membutuhkan sinyal clock terinversi seperti Master-Slave; kenyataannya semua 6 gerbang bekerja langsung dari satu pin CLK tanpa inverter.</p>
  </details>
  <details>
  <summary><h3>B. Tabel karakteristik, tabel kebenaran, dan persamaan D flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan perilaku formal D flip-flop untuk semua keadaan sinkron serta verifikasi aturan Q+ = D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol panah atas (rising edge) pada CLK</li>
    <li>status tidak ada tepi (CLK = 0, CLK = 1, atau tepi turun → HOLD)</li>
    <li>persamaan karakteristik paling sederhana Q+ = D</li>
    <li>sifat delay satu siklus clock (unit delay operator z^-1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Tabel karakteristik, tabel kebenaran, dan persamaan D flip-flop meliputi: Simbol panah atas (rising edge) pada CLK; status tidak ada tepi (CLK = 0, CLK = 1, atau tepi turun → HOLD); persamaan karakteristik paling sederhana Q+ = D. Rujukan kuantitatif dan satuan mengikuti konvensi sifat delay satu siklus clock (unit delay operator z^-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan karakteristik: Q(t+1) = D(t) pada setiap tepi naik CLK. Secara fungsional, sebuah D flip-flop dapat dipandang sebagai elemen penunda sinyal digital sebesar tepat 1 periode clock T (register 1 bit). Rujukan: (Texas Instruments, 2021; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan aliran data serial D = 1, 0, 1, 1, 0 yang disampel oleh D flip-flop pada 5 tepi naik clock berurutan. Tulis urutan keluaran Q beserta selisih waktunya terhadap D. Latihan: rangkai 3 D flip-flop secara kaskade (Q0 → D1, Q1 → D2) untuk menunda sinyal selama 3 siklus clock dan verifikasi isi masing-masing pada siklus ke-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian shift register multi-bit dan aplikasi komunikasi serial dibahas pada rumpun register dan counter, tidak diperluas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.A. Dilanjutkan ke Subbab 8.C tentang pembacaan spesifikasi pin dan kelistrikan SN74HC74 vs SN74LS74A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis persamaan Q+ = D tanpa membedakan bahwa persamaan hanya berlaku tepat pada tepi aktif clock (bukan persamaan kombinasional kawat lurus Q = D).</p>
  </details>
  <details>
  <summary><h3>C. Bedah datasheet: SN74HC74 (Rev. F, 2021) dan SN74LS74A (SDLS119, 1988)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengekstrak parameter arus, tegangan, waktu, dan pinout dari dua IC dual D flip-flop paling banyak dipakai di dunia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket PDIP-14 / SOIC-14</li>
    <li>dua unit D flip-flop independen dalam satu IC (kanal 1: CLR1 pin 1, D1 pin 2, CLK1 pin 3, PRE1 pin 4, Q1 pin 5, Q1bar pin 6</li>
    <li>GND pin 7</li>
    <li>VCC pin 14)</li>
    <li>perbandingan SN74HC74 (CMOS) vs SN74LS74A (LS-TTL)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Bedah datasheet: SN74HC74 (Rev. F, 2021) dan SN74LS74A (SDLS119, 1988) meliputi: Paket PDIP-14 / SOIC-14; dua unit D flip-flop independen dalam satu IC (kanal 1: CLR1 pin 1, D1 pin 2, CLK1 pin 3, PRE1 pin 4, Q1 pin 5, Q1bar pin 6; GND pin 7. Rujukan kuantitatif dan satuan mengikuti konvensi perbandingan SN74HC74 (CMOS) vs SN74LS74A (LS-TTL).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Data terverifikasi: SN74LS74A (VCC = 4,75–5,25 V, 5 V, 25 °C, R_L=2 kOhm, C_L=15 pF): t_su = 20 ns min, t_h = 5 ns min, t_PLH = 13 ns typ / 25 ns max, t_PHL = 25 ns typ / 40 ns max, f_max = 25 MHz min / 33 MHz typ, I_CC = 4 mA typ / 8 mA max. SN74HC74 (VCC = 4,5 V, 25 °C, C_L=50 pF): t_su = 20 ns min, t_h = 0 ns min, t_pd = 20 ns typ / 35 ns max, f_max = 31 MHz min / 50 MHz typ, I_CC = 4 uA max (25 °C) / 40 uA max (-40 s.d. +85 °C) (Texas Instruments, 1988, 2021). Rujukan: (Texas Instruments, 2021; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan daya diam (quiescent) kedua IC pada VCC = 5 V: SN74LS74A = 5 V × 4 mA = 20 mW (typ), sedangkan SN74HC74 ≤ 5 V × 4 uA = 0,02 mW (1.000 kali lebih hemat saat diam). Latihan: tentukan apakah SN74HC74 boleh dipakai pada sistem baterai 3,3 V (ya, rentang 2–6 V) sedangkan SN74LS74A tidak boleh (wajib 4,75–5,25 V).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka switching dari datasheet diambil pada kondisi uji standar pabrikan (15 pF untuk LS, 50 pF untuk HC); beban kapasitif lebih besar di breadboard akan meningkatkan delay t_pd.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.B. Dilanjutkan ke Subbab 8.D tentang konfigurasi D flip-flop dengan sinyal Enable (muxed D flip-flop).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti langsung IC SN74LS74A dengan SN74HC74 pada papan TTL 5 V lama tanpa memeriksa ambang V_IH (CMOS HC butuh ~3,15 V saat VCC=4,5 V, sedangkan TTL hanya menjamin V_OH = 2,7 V — solusi sebenarnya adalah SN74HCT74).</p>
  </details>
  <details>
  <summary><h3>D. D flip-flop dengan sinyal Enable (EN) berbasis multiplexer 2:1</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang D flip-flop sinkron yang mampu menahan nilai lama ketika EN = 0 tanpa memutus jalur clock (menghindari clock gating).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Multiplexer 2:1 di depan input D</li>
    <li>input EN memilih antara Q lama (EN = 0) dan D_in baru (EN = 1)</li>
    <li>bahaya clock gating (menghubungkan CLK melalui gerbang AND)</li>
    <li>konvensi desain sinkron FPGA/ASIC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada D flip-flop dengan sinyal Enable (EN) berbasis multiplexer 2:1 meliputi: Multiplexer 2:1 di depan input D; input EN memilih antara Q lama (EN = 0) dan D_in baru (EN = 1); bahaya clock gating (menghubungkan CLK melalui gerbang AND). Rujukan kuantitatif dan satuan mengikuti konvensi konvensi desain sinkron FPGA/ASIC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan input D internal: D_ff = (NOT(EN) · Q) + (EN · D_in). Sehingga saat tepi naik CLK tiba: Q+ = Q jika EN = 0, dan Q+ = D_in jika EN = 1. Clock tetap terhubung langsung ke pin CLK semua flip-flop (Harris &amp; Harris, 2007). Rujukan: (Texas Instruments, 2021; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rancang rangkaian memakai 1 D flip-flop dan 1 multiplexer 2:1 (atau 2 AND + 1 OR + 1 NOT). Verifikasi tabel kebenaran untuk (EN, D_in, Q) = (0,1,0) → Q+ = 0 dan (1,0,1) → Q+ = 0. Latihan: jelaskan mengapa menonaktifkan CLK memakai gerbang AND (CLK_gated = CLK · EN) berbahaya dan menyebabkan glitch serta clock skew.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas konsep enable sinkron tingkat blok. Optimasi power-gating IC dan integrated clock gating cell dibahas di rumpun Desain IC Digital, VLSI, dan FPGA.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.C. Dilanjutkan ke Subbab 8.E mengenai konfigurasi toggle / pembagi frekuensi menggunakan Qbar → D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan clock gating kasar (AND gate pada jalur CLK) pada rangkaian breadboard atau HDL pemula yang memicu tepi palsu saat EN berubah sewaktu CLK bernilai HIGH.</p>
  </details>
  <details>
  <summary><h3>E. Konfigurasi feedback Qbar ke D untuk pembagi frekuensi bagi-dua (divide-by-2)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merakit D flip-flop tunggal menjadi pembagi frekuensi simetris 50% duty cycle dan memverifikasi batas frekuensi kerjanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sambungan umpan balik Qbar → D</li>
    <li>perubahan Q setiap tepi naik CLK</li>
    <li>frekuensi keluaran f_out = f_clk / 2</li>
    <li>duty cycle keluaran 50% meskipun duty cycle clock masukan tidak simetris</li>
    <li>batasan jalur kritis t_pd + t_su ≤ T_clk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Konfigurasi feedback Qbar ke D untuk pembagi frekuensi bagi-dua (divide-by-2) meliputi: Sambungan umpan balik Qbar → D; perubahan Q setiap tepi naik CLK; frekuensi keluaran f_out = f_clk / 2. Rujukan kuantitatif dan satuan mengikuti konvensi batasan jalur kritis t_pd + t_su ≤ T_clk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika D = Qbar, maka pada setiap tepi naik CLK: Q(t+1) = NOT(Q(t)). Periode keluaran T_out = 2 × T_clk sehingga f_out = f_clk / 2. Syarat operasi: T_clk ≥ t_pd(CLK→Qbar) + t_su + t_skew. Rujukan: (Texas Instruments, 2021; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji batas maksimum pada SN74LS74A (t_PHL max = 40 ns, t_su = 20 ns, t_skew = 0 ns): T_clk(min) = 40 + 20 = 60 ns → f_clk(max) ≈ 16,67 MHz untuk kasus terburuk semua-suhu di atas kertas (datasheet menguji tipikal lebih tinggi). Jika input 10 Hz clock masuk ke pin 3, Q (pin 5) bergetar pada 5 Hz dengan duty cycle persis 50%. Latihan: hitung f_out untuk 3 D flip-flop bagi-dua yang dihubungkan kaskade.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagi frekuensi asinkron multi-bit dibahas ringkas sebagai contoh penerapan; desain counter sinkron penuh termasuk di rumpun lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 8.D. Menutup Bab 8 dan mempersiapkan perbandingan dengan JK flip-flop pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan Q (bukan Qbar) ke D saat merancang pembagi frekuensi sehingga keluaran hanya mengunci tetap di satu nilai dan tidak pernah toggle.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: JK Flip-Flop dan Eliminasi Kondisi Terlarang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas JK flip-flop sebagai flip-flop paling fleksibel karena menggabungkan mode HOLD, RESET, SET, dan TOGGLE tanpa satupun kombinasi input yang terlarang.</p>
  <details>
  <summary><h3>A. Evolusi dari SR ke JK flip-flop melalui umpan balik Q dan Qbar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana penambahan dua gerbang AND umpan balik pada SR flip-flop mengubah keadaan terlarang (1,1) menjadi aksi TOGGLE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input J (analog Set) dan K (analog Reset)</li>
    <li>umpan balik Qbar ke gerbang input J dan Q ke gerbang input K</li>
    <li>empat mode operasi sah: 00 (HOLD), 01 (RESET), 10 (SET), 11 (TOGGLE) (Mano &amp; Ciletti, 2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Evolusi dari SR ke JK flip-flop melalui umpan balik Q dan Qbar meliputi: Input J (analog Set) dan K (analog Reset); umpan balik Qbar ke gerbang input J dan Q ke gerbang input K; empat mode operasi sah: 00 (HOLD), 01 (RESET), 10 (SET), 11 (TOGGLE) (Mano &amp; Ciletti, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kendali masukan menuju inti SR: S_int = J · Qbar dan R_int = K · Q. Jika J = 1 dan K = 1, maka (S_int, R_int) = (Qbar, Q), sehingga tidak mungkin bernilai (1,1) secara bersamaan dan memaksa Q+ = NOT(Q). Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi keempat kasus (J,K) = (0,0), (0,1), (1,0), (1,1) untuk kedua kondisi awal Q = 0 dan Q = 1. Buktikan hasil J=K=1 selalu membalik Q menjadi Qbar. Latihan: gambarkan skematik konversi sebuah D flip-flop menjadi JK flip-flop dengan gerbang AND, NOT, dan OR.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi formal antarjenis flip-flop menggunakan tabel eksitasi diperdalam pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8. Dilanjutkan ke Subbab 9.B mengenai persamaan karakteristik JK flip-flop.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira J dan K dapat langsung dihubungkan ke S dan R tanpa umpan balik Q/Qbar untuk mendapatkan aksi toggle.</p>
  </details>
  <details>
  <summary><h3>B. Tabel karakteristik dan persamaan keadaan Q+ = J Qbar + Kbar Q</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan karakteristik JK flip-flop melalui tabel kebenaran 8 baris dan peta Karnaugh 3 variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Delapan kombinasi (J, K, Q)</li>
    <li>kolom Q+</li>
    <li>identifikasi pola minterm Q+</li>
    <li>persamaan karakteristik baku JK flip-flop</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Tabel karakteristik dan persamaan keadaan Q+ = J Qbar + Kbar Q meliputi: Delapan kombinasi (J, K, Q); kolom Q+; identifikasi pola minterm Q+. Rujukan kuantitatif dan satuan mengikuti konvensi persamaan karakteristik baku JK flip-flop.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan karakteristik JK flip-flop: Q+ = (J · NOT(Q)) + (NOT(K) · Q), berlaku tepat pada tepi aktif clock. Pada (J,K)=(1,1), persamaan menyederhana menjadi Q+ = NOT(Q) (toggle). Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Masukkan semua 8 baris (J,K,Q → Q+) ke peta Karnaugh 3 variabel: minterm Q+ = 1 berada pada m1(001), m4(100), m5(101), m6(110). Kelompokkan (m4,m6) = J·Qbar dan (m1,m5) = Kbar·Q. Latihan: uji persamaan pada kondisi J=1, K=0, Q=1 untuk memastikan hasilnya tetap 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel eksitasi JK flip-flop disajikan bersama semua flip-flop lain pada Bab 12 untuk perbandingan sejajar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.A. Dilanjutkan ke Subbab 9.C tentang pembacaan datasheet SN74LS76A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis persamaan sebagai Q+ = J + Kbar·Q (melupakan faktor Qbar pada suku J), yang menyebabkan salah prediksi saat J=1, K=1, Q=1.</p>
  </details>
  <details>
  <summary><h3>C. Studi datasheet IC SN74LS76A (Dual Negative-Edge-Triggered JK Flip-Flop)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis spesifikasi pinout tak-lazim (non-corner power) dan parameter timing resmi SN74LS76A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket PDIP-16 SN74LS76AN</li>
    <li>dual JK flip-flop pemicu tepi turun (falling edge)</li>
    <li>pin daya di tengah (VCC pin 5, GND pin 13 — bukan pin 16 dan 8!)</li>
    <li>pin kontrol asinkron aktif-LOW PREbar dan CLRbar (Texas Instruments, 1988)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Studi datasheet IC SN74LS76A (Dual Negative-Edge-Triggered JK Flip-Flop) meliputi: Paket PDIP-16 SN74LS76AN; dual JK flip-flop pemicu tepi turun (falling edge); pin daya di tengah (VCC pin 5, GND pin 13 — bukan pin 16 dan 8!). Rujukan kuantitatif dan satuan mengikuti konvensi pin kontrol asinkron aktif-LOW PREbar dan CLRbar (Texas Instruments, 1988).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Spesifikasi SN74LS76A (SDLS121, March 1988, VCC = 5 V, 25 °C, R_L = 2 kOhm, C_L = 15 pF): t_su(J,K) = 20 ns min, t_h(J,K) = 0 ns min, t_w(PRE/CLR) = 25 ns min, t_PLH/t_PHL = 15 ns typ / 20 ns max, f_max = 30 MHz min / 45 MHz typ, I_CC = 4 mA typ / 6 mA max. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa tata letak kabel breadboard pada PDIP-16 SN74LS76AN: kanal 1 menggunakan CLK1(1), PREbar1(2), CLRbar1(3), J1(4), K1(16), Q1(15), Q1bar(14); VCC(5), GND(13). Latihan: rancang uji toggle pada 10 Hz clock (J1=K1=+5 V) dan hitung frekuensi keluaran (5 Hz, periode 200 ms).</p>
  <h4>Batas Cakupan</h4>
  <p>Varian SN7476 lama (tanpa akhiran LS/A) adalah pulse-triggered Master-Slave; jangan mencampur datasheet keduanya (bandingkan di Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.B. Dilanjutkan ke Subbab 9.D mengenai diagram waktu JK termasuk mode toggle beruntun.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang kabel +5 V ke pin 16 dan GND ke pin 8 pada SN74LS76AN karena kebiasaan IC PDIP-16 standar (seperti 74LS161/74LS47), yang langsung merusak IC atau menyebabkan arus hubung singkat.</p>
  </details>
  <details>
  <summary><h3>D. Analisis diagram waktu JK flip-flop dengan transisi campuran 4 mode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca urutan gelombang masukan J dan K yang berubah di antara siklus clock untuk memprediksi keluaran Q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan nilai (J,K) tepat sebelum tepi turun aktif</li>
    <li>penerapan tabel karakteristik 4 mode</li>
    <li>contoh urutan HOLD → SET → TOGGLE → RESET → TOGGLE</li>
    <li>perbedaan respon terhadap tepi naik (diabaikan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Analisis diagram waktu JK flip-flop dengan transisi campuran 4 mode meliputi: Pengecekan nilai (J,K) tepat sebelum tepi turun aktif; penerapan tabel karakteristik 4 mode; contoh urutan HOLD → SET → TOGGLE → RESET → TOGGLE. Rujukan kuantitatif dan satuan mengikuti konvensi perbedaan respon terhadap tepi naik (diabaikan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembacaan SN74LS76A: tandai setiap tepi turun CLK (1 → 0). Evaluasi nilai (J, K) selama 20 ns sebelum tepi tersebut (t_su = 20 ns) dan perbarui Q sebesar 15–20 ns setelah tepi turun. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan Q awal = 0 pada SN74LS76A. Pada 5 tepi turun berturut-turut, pasangan (J,K) adalah: (0,0), (1,0), (1,1), (1,1), (0,1). Tentukan deret nilai Q sesudah tiap tepi: 0, 1, 0, 1, 0. Latihan: tambahkan pulsa perubahan J pada saat tepi naik dan buktikan tidak ada pengaruh pada Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan interupsi pin PREbar dan CLRbar (diasumsikan aktif HIGH diam). Efek asinkron penuh dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.C. Dilanjutkan ke Subbab 9.E tentang perbandingan efisiensi desain D vs JK.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai J atau K terlalu dekat dengan tepi turun clock (&lt; 20 ns) yang dapat memicu pelanggaran setup time dan kegagalan toggle.</p>
  </details>
  <details>
  <summary><h3>E. Relevansi JK flip-flop di era desain diskrit versus FPGA modern</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kapan JK flip-flop efisien dipakai (rangkaian TTL/CMOS diskrit) dan mengapa sintesis FPGA modern lebih menyukai D flip-flop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efisiensi gerbang JK pada desain counter klasik berbasis IC 74LS76A/74HC109</li>
    <li>keterbatasan ketersediaan sel JK primitif pada arsitektur FPGA modern (LUT + D-FF)</li>
    <li>cara synthesizer memetakan JK menjadi LUT + D-FF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Relevansi JK flip-flop di era desain diskrit versus FPGA modern meliputi: Efisiensi gerbang JK pada desain counter klasik berbasis IC 74LS76A/74HC109; keterbatasan ketersediaan sel JK primitif pada arsitektur FPGA modern (LUT + D-FF); cara synthesizer memetakan JK menjadi LUT + D-FF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Implementasi JK di dalam FPGA membutuhkan 1 D-FF + 1 buah LUT 3-masukan untuk menghitung D = J·Qbar + Kbar·Q. Sementara dalam perakitan PCB diskrit, satu paket IC 74LS76A sudah mencakup umpan balik toggle tanpa tambahan gerbang luar. Rujukan: (Texas Instruments, 1988; Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan jumlah IC untuk membuat pembagi frekuensi 2-bit modulo-4: memakai SN74LS76A cukup 1 IC (2 JK flip-flop), memakai SN74LS74A juga cukup 1 IC (2 D flip-flop), tetapi untuk counter sinkron 3-bit dengan kontrol arah, JK kadang menyederhanakan gerbang kombinasional eksternal. Latihan: nilai kelayakan JK pada modul praktikum mahasiswa versus proyek mikrokontroler/FPGA.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan sintesis FPGA bersifat konseptual; kode Verilog/VHDL lanjutan dibahas pada rumpun Desain IC Digital, VLSI, dan FPGA.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 9.D. Menutup Bab 9 dan membuka analisis race-around pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa mencari komponen JK flip-flop asli pada pustaka primitif FPGA modern, padahal semua HDL modern menulis perilaku fungsional yang disintesis ke D flip-flop.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kondisi Race-Around pada JK Latch dan Solusi Edge-Triggering</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas secara tajam fenomena race-around pada level-triggered JK latch yang menjadikannya tidak stabil secara fungsional tanpa teknik Master-Slave atau pemicuan tepi.</p>
  <details>
  <summary><h3>A. Asal-usul fisik fenomena race-around saat J = K = 1 dan CLK = 1</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan kondisi matematis yang memicu keluaran Q berosilasi liar (racing) pada level-triggered JK latch.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>JK latch transparan (level-sensitive, bukan edge-triggered)</li>
    <li>umpan balik Qbar → J dan Q → K selama CLK = 1</li>
    <li>ketaksamaan pemicu osilasi t_w(CLK) lebih dari t_pd(FF)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Asal-usul fisik fenomena race-around saat J = K = 1 dan CLK = 1 meliputi: JK latch transparan (level-sensitive, bukan edge-triggered); umpan balik Qbar → J dan Q → K selama CLK = 1; ketaksamaan pemicu osilasi t_w(CLK) lebih dari t_pd(FF).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kondisi race-around terjadi bila ketiga syarat terpenuhi sekaligus: (1) J = 1 dan K = 1, (2) CLK = 1 aktif level, dan (3) lebar pulsa tinggi clock t_w(CLK) lebih besar daripada waktu propagasi internal flip-flop t_pd(FF), yaitu t_w(CLK) lebih dari t_pd(FF) (Mano &amp; Ciletti, 2018). Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah JK latch ideal memiliki t_pd = 12 ns dan diberi clock 10 MHz dengan duty cycle 50% (t_w = 50 ns). Karena 50 ns lebih dari 12 ns, sinyal akan membalik sekitar floor(50/12) = 4 kali selama satu pulsa HIGH. Nilai akhir Q saat CLK turun sangat bergantung pada suhu dan variasi kecil t_pd. Latihan: hitung frekuensi maksimum teoritis agar t_w ≤ t_pd (tidak realistis di lapangan).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada race-around level-triggered. Tidak membahas metastability atau timing recovery asinkron.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 9. Dilanjutkan ke Subbab 10.B tentang pembandingan lebar pulsa clock versus t_pd.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka masalah race-around identik dengan kondisi terlarang SR (1,1); keduanya berbeda karena pada SR (1,1) Q dan Qbar sama-sama dipaksa 0/1, sedangkan pada JK latch (1,1) Q dan Qbar tetap berlawanan namun berosilasi bolak-balik.</p>
  </details>
  <details>
  <summary><h3>B. Analisis batas t_w(CLK) kurang dari t_pd(FF) dan ketidakpraktisannya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa sekadar mempersempit lebar pulsa clock bukan solusi rekayasa yang andal untuk menghilangkan race-around.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi fabrikasi silikon (Process-Voltage-Temperature / PVT)</li>
    <li>sebaran t_pd min vs max (bisa berbeda 3× lipat)</li>
    <li>ketidakstabilan jika clock terlalu sempit (gagal toggle) atau terlalu lebar (toggle ganda)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Analisis batas t_w(CLK) kurang dari t_pd(FF) dan ketidakpraktisannya meliputi: Toleransi fabrikasi silikon (Process-Voltage-Temperature / PVT); sebaran t_pd min vs max (bisa berbeda 3× lipat); ketidakstabilan jika clock terlalu sempit (gagal toggle) atau terlalu lebar (toggle ganda).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jendela pulsa yang diharapkan secara teoritis adalah t_w(min_operasional) ≤ t_w(CLK) kurang dari t_pd(FF,min). Pada kenyataannya untuk keluarga IC diskrit, t_pd(min) sering lebih kecil daripada lebar pulsa minimum yang dibutuhkan latch untuk stabil, sehingga rentang tersebut kosong. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji numerik hipotetis: jika t_pd(typ) = 20 ns namun rentang PVT menyebabkan t_pd(min) = 8 ns dan t_pd(max) = 32 ns, sementara latch butuh pulsa minimal 12 ns untuk berubah mantap. Buktikan tidak ada satu pun angka t_w(CLK) tetap yang selalu memenuhi 12 ≤ t_w kurang dari 8. Latihan: jelaskan konsekuensi saat rangkaian dibawa dari ruang ber-AC (20 °C) ke panel industri (60 °C).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis PVT tingkat transistor (corner SS/FF) dibahas di rumpun Desain IC Digital; di sini cukup menggunakan batas min/max datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.A. Dilanjutkan ke Subbab 10.C tentang solusi Master-Slave pada SN7476.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan delay kabel tambahan atau kapasitor luar pada breadboard untuk mengatur t_w agar pas di bawah t_pd; rangkaian pasti gagal saat pindah komponen atau suhu.</p>
  </details>
  <details>
  <summary><h3>C. Solusi pertama: Master-Slave JK Flip-Flop dan batasannya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana memisahkan tahap Master dan Slave menghentikan race-around karena keluaran Slave Q tidak berubah selama CLK = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Umpan balik ke gerbang J/K diambil dari keluaran Slave (bukan Master)</li>
    <li>pembekuan nilai Q_slave selama CLK = 1</li>
    <li>transfer tunggal ke Q_slave saat CLK turun</li>
    <li>sisa kelemahan berupa ones-catching (merujuk Bab 7.C)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Solusi pertama: Master-Slave JK Flip-Flop dan batasannya meliputi: Umpan balik ke gerbang J/K diambil dari keluaran Slave (bukan Master); pembekuan nilai Q_slave selama CLK = 1; transfer tunggal ke Q_slave saat CLK turun. Rujukan kuantitatif dan satuan mengikuti konvensi sisa kelemahan berupa ones-catching (merujuk Bab 7.C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena Q_slave ditahan konstan sepanjang pulsa CLK = 1, pasangan (J·Qbar_slave, K·Q_slave) bernilai tetap dan tidak bisa berbalik arah berulang kali. Jadi meskipun t_w(CLK) = 1 detik, Master hanya toggle maksimum 1 kali per siklus clock. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri skenario J = K = 1, Q_slave awal = 0, CLK = 1 selama 10 ms. Master menerima (1·1, 1·0) = (1,0) sehingga Q_master menjadi 1 dan bertahan 1 selama 10 ms penuh. Baru saat CLK turun ke 0, Q_slave berpindah ke 1. Latihan: jelaskan mengapa J=K=1 pada Master-Slave tetap aman dari race-around meski clock sangat lambat (0,5 Hz).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan dengan ones-catching merujuk ulang Bab 7.C secara ringkas tanpa mengulang seluruh skenario glitch.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.B dan Bab 7.C. Dilanjutkan ke Subbab 10.D tentang solusi final pemicuan tepi sejati.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Master-Slave JK menghilangkan kewajiban menjaga J dan K tetap stabil selama CLK = 1 (pada tipe SN7476 non-LS, datasheet tetap mewajibkan J dan K stabil saat CLK HIGH).</p>
  </details>
  <details>
  <summary><h3>D. Solusi kedua: True Edge-Triggered JK Flip-Flop (SN74LS76A)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan pemicuan tepi sejati yang menyelesaikan sekaligus race-around dan ones-catching.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi transisi tepi turun clock (falling edge)</li>
    <li>penghilangan kewajiban menahan J dan K sepanjang setengah periode HIGH</li>
    <li>kepatuhan cukup pada jendela sempit t_su (20 ns) dan t_h (0 ns) di sekitar tepi turun (Texas Instruments, 1988)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Solusi kedua: True Edge-Triggered JK Flip-Flop (SN74LS76A) meliputi: Deteksi transisi tepi turun clock (falling edge); penghilangan kewajiban menahan J dan K sepanjang setengah periode HIGH; kepatuhan cukup pada jendela sempit t_su (20 ns) dan t_h (0 ns) di sekitar tepi turun (Texas Instruments, 1988).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada SN74LS76A, selama CLK tinggi maupun rendah, perubahan J dan K termasuk glitch berulang kali tidak dapat mengubah keluaran Q maupun status internal selama J dan K telah stabil minimal 20 ns sebelum tepi turun CLK tiba. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan SN7476 (pulse-triggered) vs SN74LS76A (edge-triggered): sebuah glitch J = 1 muncul pada t = 15 ns di tengah pulsa CLK HIGH (lebar 100 ns) lalu kembali ke 0 di t = 25 ns. Pada SN7476 keluaran Q ikut berubah ke 1 di t = 100 ns, sedangkan pada SN74LS76A keluaran Q tetap 0. Latihan: rangkum 3 syarat yang harus diperiksa saat mengganti 7476 dengan 74LS76A di PCB lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggantian antar-keluarga IC 74xx lebih lanjut dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.C. Dilanjutkan ke Subbab 10.E tentang verifikasi eksperimen osiloskop.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan setup time SN7476 (harus stabil selama seluruh durasi CLK HIGH) dengan SN74LS76A (hanya 20 ns sebelum tepi turun).</p>
  </details>
  <details>
  <summary><h3>E. Deteksi gejala osilasi tak terduga dan verifikasi perbaikan di laboratorium</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan prosedur diagnostik praktis ketika flip-flop tampak toggle ganda atau acak saat pengujian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan apakah IC adalah latch vs pulse-triggered vs edge-triggered</li>
    <li>inspeksi tepi clock di osiloskop dengan mode single-shot</li>
    <li>pengecekan decoupling 100 nF dan ground bounce</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Deteksi gejala osilasi tak terduga dan verifikasi perbaikan di laboratorium meliputi: Pengecekan apakah IC adalah latch vs pulse-triggered vs edge-triggered; inspeksi tepi clock di osiloskop dengan mode single-shot; pengecekan decoupling 100 nF dan ground bounce.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi berurutan: (1) pastikan akhiran kode IC pada bodi chip (misal 'LS76A' vs '76'), (2) ukur t_r/t_f sinyal clock (pastikan kurang dari 50 ns untuk TTL cepat), (3) pasang pemicu tunggal osiloskop pada tepi turun CLK dan cari pantulan/ringing di atas V_IL(max) = 0,8 V, (4) uji frekuensi 1 Hz dan 1 MHz untuk memastikan perbandingan tetap persis ÷2. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 1988).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus: sebuah rangkaian pembagi frekuensi dengan tombol manual sesekali melompat 2 atau 4 kali per klik. Tunjukkan apakah itu race-around internal atau contact bounce tombol eksternal (gunakan osiloskop single-shot pada pin CLK untuk membuktikannya). Latihan: tulis tabel diagnosis 4 gejala umum beserta akar masalahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan debounce mekanis rinci ada di Bab 18 dan praktikum lengkap di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 10.D. Menutup Bab 10 dan mengantar ke T flip-flop pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan cacat IC baru saat pembagi frekuensi meloncat acak, padahal akar masalah sebenarnya adalah bouncing sakelar mekanis atau kabel GND yang terlalu panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: T Flip-Flop dan Pembagian Frekuensi Clock</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas T (Toggle) flip-flop sebagai kasus khusus JK flip-flop dengan satu masukan kendali yang sangat penting untuk pencacah biner dan pembagi frekuensi.</p>
  <details>
  <summary><h3>A. Konstruksi T flip-flop dari JK dan D flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkai T flip-flop dengan menghubungkan J dan K menjadi satu input T atau menggunakan gerbang XOR bersama D flip-flop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input Toggle (T)</li>
    <li>sambungan T = J = K pada JK flip-flop</li>
    <li>persamaan D = T XOR Q pada D flip-flop</li>
    <li>dua mode operasi saja: T = 0 (HOLD) dan T = 1 (TOGGLE) (Mano &amp; Ciletti, 2018)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Konstruksi T flip-flop dari JK dan D flip-flop meliputi: Input Toggle (T); sambungan T = J = K pada JK flip-flop; persamaan D = T XOR Q pada D flip-flop. Rujukan kuantitatif dan satuan mengikuti konvensi dua mode operasi saja: T = 0 (HOLD) dan T = 1 (TOGGLE) (Mano &amp; Ciletti, 2018).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari Q+ = J·NOT(Q) + NOT(K)·Q dengan substitusi J = K = T, diperoleh persamaan karakteristik T flip-flop: Q+ = T·NOT(Q) + NOT(T)·Q = T XOR Q. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa ketika T = 0, Q+ = 0 XOR Q = Q (tahan); ketika T = 1, Q+ = 1 XOR Q = NOT(Q) (balik). Latihan: gambar dua skematik berbeda untuk membentuk 1 T flip-flop, pertama dari SN74LS76A (nol gerbang tambahan) dan kedua dari SN74HC74 + 1 gerbang XOR SN74HC86.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis tabel eksitasi umum dibahas terpadu pada Bab 12; perancangan counter sinkron multi-bit lengkap berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8 dan Bab 9. Dilanjutkan ke Subbab 11.B mengenai tabel fungsi dan diagram waktu T flip-flop.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang input T = 1 ke D flip-flop tanpa gerbang XOR sambil berharap Q akan toggle; hasilnya Q hanya terkunci terus pada logika 1.</p>
  </details>
  <details>
  <summary><h3>B. Tabel karakteristik, tabel eksitasi, dan diagram waktu T flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan hubungan antara T, Q, dan Q+ serta melatih pelacakan gelombang waktu sinyal T yang berubah-ubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel karakteristik 4 baris (T, Q → Q+)</li>
    <li>sifat simetris perubahan keadaan (T = 1 bila Q != Q+, T = 0 bila Q = Q+)</li>
    <li>pembacaan T hanya pada tepi aktif clock</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Tabel karakteristik, tabel eksitasi, dan diagram waktu T flip-flop meliputi: Tabel karakteristik 4 baris (T, Q → Q+); sifat simetris perubahan keadaan (T = 1 bila Q != Q+, T = 0 bila Q = Q+); pembacaan T hanya pada tepi aktif clock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan transisi balik (eksitasi): T = Q(t) XOR Q(t+1). Contoh: untuk berpindah 0 → 1 atau 1 → 0 dibutuhkan T = 1; untuk mempertahankan 0 → 0 atau 1 → 1 dibutuhkan T = 0. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan T flip-flop rising-edge dengan Q awal = 0 dan deret input T pada 6 tepi naik berturut-turut: 1, 1, 0, 1, 0, 1. Tentukan deret keluaran Q: 1, 0, 0, 1, 1, 0. Latihan: gambar diagram waktu lengkap dengan menandai saat Q bertahan meskipun ada pulsa T di antara dua tepi naik.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perilaku tunggal 1-bit T flip-flop. Perbandingan lengkap tabel eksitasi keempat jenis flip-flop ada di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.A. Dilanjutkan ke Subbab 11.C tentang pembagian frekuensi biner bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sinyal T = 1 berarti Q berubah dua kali dalam satu siklus clock (naik dan turun); perubahan tetap terjadi tepat satu kali per tepi aktif.</p>
  </details>
  <details>
  <summary><h3>C. Pembagi frekuensi biner bertingkat (÷2, ÷4, ÷8, ..., ÷2^n)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi keluaran, periode, dan duty cycle dari rantai kaskade n buah T flip-flop dengan T = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap pembagi bagi-2 tunggal</li>
    <li>kaskade asinkron (keluaran Q_i menggerakkan CLK_{i+1})</li>
    <li>rasio pembagian total 2^n</li>
    <li>sifat penyamarataan duty cycle menjadi 50% pada tiap tingkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Pembagi frekuensi biner bertingkat (÷2, ÷4, ÷8, ..., ÷2^n) meliputi: Tahap pembagi bagi-2 tunggal; kaskade asinkron (keluaran Q_i menggerakkan CLK_{i+1}); rasio pembagian total 2^n. Rujukan kuantitatif dan satuan mengikuti konvensi sifat penyamarataan duty cycle menjadi 50% pada tiap tingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika frekuensi clock masukan adalah f_in dan digunakan n tahap T flip-flop (T = 1), maka frekuensi keluaran tahap ke-n adalah f_n = f_in / 2^n dan periodenya T_n = 2^n · T_in. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah osilator kristal menghasilkan 32.768 Hz (standar jam digital). Berapa tahap T flip-flop yang dibutuhkan untuk memperoleh pulsa akurat 1 Hz? Penyelesaian: 2^n = 32.768 → n = log2(32.768) = 15 tahap. Latihan: hitung frekuensi tiap tahap dari Q0 hingga Q4 bila f_in = 16 MHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas konsep dasar pembagi frekuensi biner sebagai aplikasi langsung T flip-flop. Desain counter sinkron modulo-N non-pangkat-2 (misal BCD ÷10) merujuk pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.B. Dilanjutkan ke Subbab 11.D mengenai keterbatasan ripple delay pada kaskade asinkron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai T = 1 pada pembagi kaskade namun lupa bahwa clock masuk ke tahap berikutnya harus dari Q (bukan Qbar) bila menginginkan arah hitung tertentu.</p>
  </details>
  <details>
  <summary><h3>D. Efek kumulatif propagation delay (ripple delay) pada rantai pembagi asinkron</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung akumulasi keterlambatan propagasi dan menentukan frekuensi input maksimum yang dapat ditangani rantai n-bit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ripple delay t_total = n × t_pd</li>
    <li>pergeseran fase antara Q0, Q1, ..., Q_{n-1}</li>
    <li>glitch sesaat pada keluaran decoder kombinasi yang membaca semua bit serentak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Efek kumulatif propagation delay (ripple delay) pada rantai pembagi asinkron meliputi: Ripple delay t_total = n × t_pd; pergeseran fase antara Q0, Q1, ..., Q_{n-1}; glitch sesaat pada keluaran decoder kombinasi yang membaca semua bit serentak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kaskade asinkron n flip-flop identik dengan t_pd per tahap, waktu penundaan terburuk dari tepi CLK_in sampai bit tertinggi Q_{n-1} stabil adalah t_ripple = n · t_pd. Syarat agar seluruh bit stabil dalam satu periode clock masukan: T_clk ≥ n · t_pd + t_decode. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung delay kumulatif pada rantai 4 buah SN74LS76A (t_pd max = 20 ns per flip-flop): t_ripple = 4 × 20 = 80 ns. Jika seluruh bit harus selesai stabil sebelum tepi clock berikutnya tiba, frekuensi maksimumnya turun dari 50 MHz (satu tahap) menjadi 1/80 ns = 12,5 MHz. Latihan: ulangi perhitungan untuk 8 tahap menggunakan SN74HC74 (t_pd max = 35 ns).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada efek timing kaskade flip-flop. Pembahasan rinci komparator/decoder counter sinkron berada di buku counter.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.C. Dilanjutkan ke Subbab 11.E tentang perbandingan T flip-flop untuk aplikasi tombol toggle.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis frekuensi kerja rantai pembagi 8-bit seolah-olah sama dengan f_max satu buah flip-flop di datasheet.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan T flip-flop pada pengendali tombol tunggal (push-on push-off)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan penerapan sehari-hari T flip-flop untuk mengubah tombol tekan sesaat menjadi sakelar pengunci hidup-mati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tombol sesaat (momentary push button)</li>
    <li>kebutuhan debouncing di depan input CLK</li>
    <li>sambungan T = 1 (atau J = K = VCC)</li>
    <li>penggunaan LED indikator atau driver beban transistor di keluaran Q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Penerapan T flip-flop pada pengendali tombol tunggal (push-on push-off) meliputi: Tombol sesaat (momentary push button); kebutuhan debouncing di depan input CLK; sambungan T = 1 (atau J = K = VCC). Rujukan kuantitatif dan satuan mengikuti konvensi penggunaan LED indikator atau driver beban transistor di keluaran Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur sinyal: Tombol → Rangkaian Debouncer → Pin CLK T flip-flop (T = 1) → Q → Driver Transistor/MOSFET → Beban. Setiap penekanan bersih membalik status Q (0→1→0). Pin CLRbar dipakai untuk memastikan lampu selalu mati (Q=0) saat daya baru menyala (Power-On Reset RC). Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung arus basis transistor NPN 2N2222 bila keluaran Q dari SN74HC74 (VCC=5 V, V_OH ≈ 4,9 V) menggerakkan beban LED 15 mA melalui R_B = 4,7 kOhm: I_B = (4,9 - 0,7) / 4.700 ≈ 0,89 mA (cukup untuk saturasi pada beta_forced ~17). Latihan: rancang nilai R-C pada pin CLRbar untuk pulsa reset awal ~50 ms saat daya dinyalakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian driver relay/AC tegangan jala-jala tidak dibahas di sini; fokus tetap pada antarmuka logika tegangan rendah 5 V / 3,3 V.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 11.D. Menutup Bab 11 dan mengantar ke sintesis tabel karakteristik &amp; eksitasi lengkap pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan relay induktif atau beban LED berarus lebih dari 20 mA langsung ke pin Q IC SN74HC74 (batas arus keluaran kontinu hanya +-4 mA pada 5 V).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel Karakteristik, Tabel Eksitasi, dan Persamaan Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan keempat jenis flip-flop (SR, D, JK, T) ke dalam satu kerangka matematis formal agar pembaca lancar membaca analisis dan merancang transisi keadaan.</p>
  <details>
  <summary><h3>A. Perbandingan sejajar tabel karakteristik SR, D, JK, dan T</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyandingkan perilaku masukan-keluaran keempat flip-flop dalam satu matriks acuan yang seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan kontrol masing-masing jenis</li>
    <li>kondisi HOLD, RESET, SET, TOGGLE, dan TERLARANG</li>
    <li>kolom ringkas Q(t+1) sebagai fungsi masukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Perbandingan sejajar tabel karakteristik SR, D, JK, dan T meliputi: Masukan kontrol masing-masing jenis; kondisi HOLD, RESET, SET, TOGGLE, dan TERLARANG; kolom ringkas Q(t+1) sebagai fungsi masukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan persamaan: SR: Q+ = S + Rbar·Q (syarat S·R=0); D: Q+ = D; JK: Q+ = J·Qbar + Kbar·Q; T: Q+ = T XOR Q (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007). Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan nilai Q = 1 dan pasangan masukan bernilai (1,0) untuk SR/JK atau 1 untuk D/T: hitung Q+ masing-masing (SR=1, D=1, JK=1, T=0). Latihan: ulangi untuk Q = 1 dan masukan (0,1) atau 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perilaku latch level-sensitive di luar referensi ringkas. Fokus pada flip-flop sinkron pemicu tepi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 2–11. Dilanjutkan ke Subbab 12.B mengenai tabel eksitasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kondisi (S,R)=(1,1) sebagai toggle pada tabel analisis seperti JK flip-flop.</p>
  </details>
  <details>
  <summary><h3>B. Penyusunan tabel eksitasi dari tabel karakteristik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan aturan balik: masukan apa yang harus diberikan agar Q(t) berpindah ke nilai target Q(t+1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tabel eksitasi (excitation table)</li>
    <li>empat transisi wajib (0→0, 0→1, 1→0, 1→1)</li>
    <li>penggunaan simbol don't care (X) yang sangat menyederhanakan rangkaian kombinasional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Penyusunan tabel eksitasi dari tabel karakteristik meliputi: Definisi tabel eksitasi (excitation table); empat transisi wajib (0→0, 0→1, 1→0, 1→1); penggunaan simbol don't care (X) yang sangat menyederhanakan rangkaian kombinasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel eksitasi baku: Transisi 0→0: SR=(0,X), D=0, JK=(0,X), T=0. Transisi 0→1: SR=(1,0), D=1, JK=(1,X), T=1. Transisi 1→0: SR=(0,1), D=0, JK=(X,1), T=1. Transisi 1→1: SR=(X,0), D=1, JK=(X,0), T=0. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan mengapa pada transisi 0→1 nilai K pada JK adalah X (don't care): baik (J,K)=(1,0) maupun (1,1) sama-sama mengubah Q=0 menjadi Q+=1. Latihan: turunkan pula keempat baris don't care untuk SR flip-flop.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan tabel eksitasi pada konversi antarjenis flip-flop dibahas langsung pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.A. Dilanjutkan ke Subbab 12.C mengenai prosedur analisis rangkaian sekuensial sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi X (don't care) dengan angka 0 tetap saat merancang, sehingga kehilangan kesempatan besar menyederhanakan gerbang kombinasional dengan peta Karnaugh.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan masukan (input equations) dan persamaan keadaan (state equations)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan ekspresi Boolean untuk input D/J/K/T suatu rangkaian dan menyubstitusikannya ke persamaan karakteristik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan masukan flip-flop (flip-flop input equations)</li>
    <li>persamaan keadaan (state equation)</li>
    <li>diagram blok rangkaian dengan umpan balik kombinasional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Persamaan masukan (input equations) dan persamaan keadaan (state equations) meliputi: Persamaan masukan flip-flop (flip-flop input equations); persamaan keadaan (state equation); diagram blok rangkaian dengan umpan balik kombinasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah derivasi: (1) baca gerbang kombinasional yang menggerakkan setiap input flip-flop (misal D_A = A·X + B·X), (2) substitusikan ke persamaan karakteristik (untuk D: A(t+1) = D_A), (3) bentuk persamaan keadaan penuh. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan sebuah JK flip-flop dengan J = X·Ybar dan K = Xbar + Y. Substitusikan ke Q+ = J·Qbar + Kbar·Q sehingga diperoleh Q+ = X·Ybar·Qbar + X·Ybar·Q = X·Ybar! Analisis mengapa flip-flop ini ternyata berperilaku seperti D flip-flop sederhana dengan D = X·Ybar. Latihan: kerjakan kasus dua flip-flop A dan B saling terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada 1 hingga 2 flip-flop sebagai contoh analisis struktur; sintesis Finite State Machine (FSM) Mealy/Moore lengkap dibahas di rumpun lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.B. Dilanjutkan ke Subbab 12.D tentang penyusunan state table.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sifat komplementer Qbar saat melakukan substitusi aljabar dari persamaan K ke Kbar.</p>
  </details>
  <details>
  <summary><h3>D. Pembentukan tabel keadaan (state table) untuk 1 dan 2 flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah persamaan keadaan menjadi tabel transisi lengkap dari present state + input ke next state.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Present state (Q atau A,B)</li>
    <li>input eksternal (X)</li>
    <li>next state (Q+ atau A+,B+)</li>
    <li>keluaran opsional (Y)</li>
    <li>pengecekan keteraturan seluruh 2^(n+m) baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Pembentukan tabel keadaan (state table) untuk 1 dan 2 flip-flop meliputi: Present state (Q atau A,B); input eksternal (X); next state (Q+ atau A+,B+). Rujukan kuantitatif dan satuan mengikuti konvensi pengecekan keteraturan seluruh 2^(n+m) baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah baris state table biner adalah 2^(n+m), di mana n adalah jumlah flip-flop dan m adalah jumlah masukan eksternal. Untuk 2 flip-flop dan 1 masukan, dibutuhkan 2^3 = 8 baris evaluasi. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun state table 8 baris untuk rangkaian 2 D flip-flop dengan A+ = A·X + B·X dan B+ = NOT(A)·X. Identifikasi keadaan mana saja yang menuju (0,0) saat X = 0 (reset sinkron). Latihan: verifikasi isi tabel dengan mensimulasikan urutan input X = 1, 1, 0, 1 dari keadaan awal (0,0).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterlacakan mekanis state table; reduksi keadaan (state minimization) berada di buku FSM/Sistem Sekuensial.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.C. Dilanjutkan ke Subbab 12.E tentang representasi diagram keadaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan beberapa kombinasi input-state pada saat menyusun state table sehingga ada transisi yang tidak terdefinisi.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar diagram keadaan (state diagram) 1-bit dan 2-bit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvisualisasikan state table menjadi graf berarah berisi simpul keadaan dan panah transisi berlabel input.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul lingkaran (state, misal 0 dan 1 atau 00, 01, 10, 11)</li>
    <li>panah berarah (transisi pada tepi aktif clock)</li>
    <li>label X atau X/Y pada panah</li>
    <li>konsep self-loop saat keadaan bertahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Pengantar diagram keadaan (state diagram) 1-bit dan 2-bit meliputi: Simpul lingkaran (state, misal 0 dan 1 atau 00, 01, 10, 11); panah berarah (transisi pada tepi aktif clock); label X atau X/Y pada panah. Rujukan kuantitatif dan satuan mengikuti konvensi konsep self-loop saat keadaan bertahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap simpul memiliki tepat 2^m panah keluar (satu untuk setiap kombinasi input eksternal). Pastikan tidak ada simpul tanpa panah keluar atau dua panah keluar dengan label input yang persis sama. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambar state diagram 2-simpul (0 dan 1) untuk sebuah JK flip-flop yang berfungsi sebagai toggle terkendali (J=K=EN): pada simpul 0, label EN=0 berputar ke diri sendiri dan EN=1 menuju simpul 1; pada simpul 1, label EN=0 berputar ke diri sendiri dan EN=1 menuju simpul 0. Latihan: gambar state diagram untuk D flip-flop.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup state diagram dasar untuk memvisualisasikan flip-flop tunggal atau pasangan. Optimasi encoding one-hot vs Gray code merujuk ke rumpun Desain IC Digital.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.D. Dilanjutkan ke Subbab 12.F tentang verifikasi aljabar silang dengan tabel kebenaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar dua panah keluar dari satu simpul dengan label input yang sama (non-deterministik).</p>
  </details>
  <details>
  <summary><h3>F. Latihan terpadu: dari persamaan ke tabel, diagram, dan gelombang waktu</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji konsistensi menyeluruh keempat representasi (skematik, persamaan, state table, diagram) pada satu studi kasus flip-flop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang (cross-check) antara prediksi persamaan Q+ dan pembacaan graf</li>
    <li>verifikasi urutan transisi terhadap deret pulsa clock</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Latihan terpadu: dari persamaan ke tabel, diagram, dan gelombang waktu meliputi: Pemeriksaan silang (cross-check) antara prediksi persamaan Q+ dan pembacaan graf; verifikasi urutan transisi terhadap deret pulsa clock.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur validasi: (1) bangun state table dari skematik, (2) gambar state diagram dari state table, (3) simulasikan 6 siklus input pada state diagram dan catat urutan Q, (4) hitung ulang Q dari persamaan karakteristik langsung — kedua urutan wajib identik. Rujukan: (Mano &amp; Ciletti, 2018; Harris &amp; Harris, 2007).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan rangkaian T flip-flop dengan T = X + Qbar (kondisi awal Q = 0) dan deret X = 0, 1, 0, 0, 1, 1. Prediksi deret Q menggunakan state diagram maupun persamaan T XOR Q = (X+Qbar) XOR Q. Buktikan keduanya memberi Q+ = 1 pada saat Q = 0 dan Q+ = Xbar saat Q = 1. Latihan: rancang variasi dengan keluaran tambahan Y = Q·X.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup sintesis teori formal Bab 12 dan menjadi bekal langsung untuk melakukan konversi fisik antarjenis flip-flop pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 12.E. Menuju Bab 13 tentang konversi antarjenis flip-flop.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung menggambar gelombang waktu tanpa menulis persamaan input terlebih dahulu, yang rentan menghasilkan kesalahan propagasi satu siklus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Konversi Antarjenis Flip-Flop (D, JK, T, dan SR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur sistematis 4 langkah untuk mewujudkan satu jenis flip-flop menggunakan flip-flop jenis lain yang tersedia di papan rangkaian atau pustaka IC.</p>
  <details>
  <summary><h3>A. Prosedur umum 4 langkah konversi flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai algoritma universal konversi flip-flop dari sumber (available FF) ke target (desired FF).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target FF (masukan yang diinginkan)</li>
    <li>Sumber FF (IC yang tersedia secara fisik)</li>
    <li>tabel konversi gabungan (masukan target, Q → Q+ → masukan sumber)</li>
    <li>minimisasi K-map</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Prosedur umum 4 langkah konversi flip-flop meliputi: Target FF (masukan yang diinginkan); Sumber FF (IC yang tersedia secara fisik); tabel konversi gabungan (masukan target, Q → Q+ → masukan sumber). Rujukan kuantitatif dan satuan mengikuti konvensi minimisasi K-map.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Algoritma 4 langkah (Mano &amp; Ciletti, 2018): (1) tulis tabel karakteristik target FF (masukan target, Q → Q+); (2) tempelkan kolom masukan sumber FF berdasarkan tabel eksitasi sumber untuk transisi Q → Q+; (3) sederhanakan setiap masukan sumber menggunakan peta Karnaugh dalam variabel (masukan target, Q); (4) gambar skematik hasil. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan kerangka 4 langkah untuk daftar semua 12 pasangan konversi yang mungkin di antara {SR, D, JK, T}. Identifikasi mana yang tidak membutuhkan gerbang luar sama sekali (misal JK ke T dengan J=K=T, JK ke D dengan J=D dan K=Dbar). Latihan: susun tabel referensi ukuran minimal gerbang luar.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prosedur desain logis. Optimasi jumlah transistor dalam silikon tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 12. Dilanjutkan ke Subbab 13.B mengenai konversi D ke JK dan D ke T.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tabel eksitasi target FF alih-alih tabel eksitasi sumber FF pada langkah ke-2, yang menghasilkan rangkaian terbalik total.</p>
  </details>
  <details>
  <summary><h3>B. Mengubah D Flip-Flop menjadi JK, T, dan SR Flip-Flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang rangkaian konversi dari IC D flip-flop standar (seperti SN74HC74) menjadi ketiga jenis flip-flop lainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>D menjadi JK (D = J·Qbar + Kbar·Q)</li>
    <li>D menjadi T (D = T XOR Q)</li>
    <li>D menjadi SR (D = S + Rbar·Q dengan syarat S·R = 0)</li>
    <li>kesesuaian tinggi pada implementasi FPGA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Mengubah D Flip-Flop menjadi JK, T, dan SR Flip-Flop meliputi: D menjadi JK (D = J·Qbar + Kbar·Q); D menjadi T (D = T XOR Q); D menjadi SR (D = S + Rbar·Q dengan syarat S·R = 0). Rujukan kuantitatif dan satuan mengikuti konvensi kesesuaian tinggi pada implementasi FPGA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan hasil: (1) D_from_JK = J·Qbar + Kbar·Q (2 AND, 1 OR, 1 NOT bila Qbar tak tersedia); (2) D_from_T = T XOR Q (1 gerbang XOR); (3) D_from_SR = S + Rbar·Q (1 AND, 1 OR, 1 NOT). Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi rangkaian D menjadi JK: uji 4 kombinasi (J,K) saat Q=0 → D = J; saat Q=1 → D = Kbar. Cocokkan dengan perilaku JK pada (1,1): saat Q=0, D=1 (set), saat Q=1, D=0 (reset) → toggle. Latihan: rancang D menjadi SR memakai K-map dengan menaruh don't-care X pada S=R=1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan gerbang kombinasional luar; pengaruh delay tambahan gerbang konversi terhadap t_su dan f_max dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.A. Dilanjutkan ke Subbab 13.C tentang konversi JK menjadi D, T, dan SR.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan delay propagasi gerbang XOR/AND tambahan di depan pin D ketika menghitung frekuensi clock maksimum sistem.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah JK Flip-Flop menjadi D, T, dan SR Flip-Flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan fleksibilitas tinggi JK flip-flop yang dapat meniru D, T, maupun SR hampir tanpa gerbang tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>JK menjadi T (sambung langsung J = K = T)</li>
    <li>JK menjadi D (J = D, K = NOT(D))</li>
    <li>JK menjadi SR (sambung langsung J = S, K = R dengan larangan S=R=1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Mengubah JK Flip-Flop menjadi D, T, dan SR Flip-Flop meliputi: JK menjadi T (sambung langsung J = K = T); JK menjadi D (J = D, K = NOT(D)); JK menjadi SR (sambung langsung J = S, K = R dengan larangan S=R=1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemanfaatan kolom don't-care X pada tabel eksitasi JK: menghasilkan J = D, K = NOT(D) (hanya 1 inverter); J = K = T (0 gerbang tambahan); J = S, K = R (0 gerbang tambahan selama S·R = 0). Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan melalui K-map 3 variabel (D, Q → J, K) bahwa kelompok yang mencakup minterm 1 dan don't care menghasilkan J = D dan K = Dbar. Latihan: gambarkan skematik mengubah IC SN74LS76A (kanal 1) menjadi D flip-flop menggunakan satu inverter dari SN74LS04.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan jalur input tambahan menambah beban arus I_IL/I_IH pada sinyal T atau D yang harus dicek terhadap batas fan-out.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.B. Dilanjutkan ke Subbab 13.D tentang konversi SR dan T ke jenis lain.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan D langsung ke J dan K (bukan K = NOT(D)), sehingga menghasilkan T flip-flop alih-alih D flip-flop.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah SR dan T Flip-Flop menjadi jenis lain</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan kasus konversi yang kurang lazim namun penting untuk analisis konseptual (misal T menjadi D atau SR menjadi JK).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>T menjadi D (T = D XOR Q)</li>
    <li>T menjadi JK (T = J·Qbar + K·Q)</li>
    <li>SR menjadi D (S = D, R = NOT(D))</li>
    <li>SR menjadi T (S = T·Qbar, R = T·Q)</li>
    <li>SR menjadi JK (S = J·Qbar, R = K·Q)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Mengubah SR dan T Flip-Flop menjadi jenis lain meliputi: T menjadi D (T = D XOR Q); T menjadi JK (T = J·Qbar + K·Q); SR menjadi D (S = D, R = NOT(D)). Rujukan kuantitatif dan satuan mengikuti konvensi SR menjadi JK (S = J·Qbar, R = K·Q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari tabel konversi T → JK: (J,K,Q)=(1,0,0) → T=1; (1,1,0) → T=1; (0,1,1) → T=1; (1,1,1) → T=1. Peta Karnaugh menghasilkan T = J·Qbar + K·Q (perhatikan K bukan Kbar pada suku kedua!). Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji persamaan T = J·Qbar + K·Q pada kasus (J,K)=(1,1): T = Qbar + Q = 1 (selalu toggle). Uji pada (J,K)=(0,0): T = 0 (selalu hold). Uji pada (J,K)=(1,0) dan Q=1: T = 0 (tahan 1). Latihan: buktikan S = T·Qbar dan R = T·Q tidak pernah sama-sama bernilai 1 untuk konversi SR menjadi T.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada validasi logika kombinasional di depan input sinkron; tidak mengulas varian latch asinkron.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.C. Dilanjutkan ke Subbab 13.E mengenai dampak delay konversi terhadap margin waktu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan T dari JK sama dengan persamaan D dari JK (menulis Kbar alih-alih K), sehingga gagal mempertahankan nilai Q=1 saat J=0, K=0.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penalti timing dan biaya gerbang akibat konversi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis penambahan delay jalur kritis t_pd(comb) dan trade-off jumlah IC saat memilih konversi dibandingkan mengganti tipe IC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tambahan satu paket gerbang (misal SN74HC00/HC86)</li>
    <li>penalti setup time efektif t_su(eff) = t_su(FF) + t_pd(comb)</li>
    <li>konsumsi arus tambahan dan luas PCB</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Evaluasi penalti timing dan biaya gerbang akibat konversi meliputi: Biaya tambahan satu paket gerbang (misal SN74HC00/HC86); penalti setup time efektif t_su(eff) = t_su(FF) + t_pd(comb); konsumsi arus tambahan dan luas PCB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila rangkaian D menjadi JK memakai gerbang 2×t_pd(comb) (AND + OR), maka periode clock minimum naik dari T_min = t_pd(FF) + t_su menjadi T_min = t_pd(FF) + t_pd(AND) + t_pd(OR) + t_su. Rujukan: (Mano &amp; Ciletti, 2018).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung penurunan frekuensi maksimum pada SN74HC74 (t_pd max = 35 ns, t_su = 20 ns) bila diubah menjadi T flip-flop dengan gerbang XOR SN74HC86 (t_pd max = 25 ns): tanpa konversi f_max teoritis = 1/55 ns ≈ 18,2 MHz; dengan XOR f_max teoritis = 1/80 ns = 12,5 MHz (turun ~31%). Latihan: tentukan kapan lebih ekonomis memakai IC dual JK asli dibanding dual D + gerbang luar.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka datasheet dipakai sebagai ilustrasi orde besar; perhitungan jalur kritis sistem penuh dirinci pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 13.D. Menutup Bab 13 dan membuka pembahasan input asinkron PREbar/CLRbar pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan konversi bertingkat di PCB kecepatan tinggi tanpa memperhitungkan bahwa gerbang luar menurunkan frekuensi clock maksimum sekaligus memakan area PCB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Input Asinkron Preset (PRE') dan Clear (CLR')</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas input kendali langsung (direct/asynchronous) Preset dan Clear yang memaksa keadaan flip-flop tanpa menunggu tepi clock untuk keperluan inisialisasi daya dan reset darurat.</p>
  <details>
  <summary><h3>A. Fungsi asinkron PREbar dan CLRbar serta prioritas atas sinyal clock</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa input asinkron mengesampingkan (override) clock dan masukan sinkron D/J/K/T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input Preset/Set asinkron aktif-LOW (PREbar)</li>
    <li>input Clear/Reset asinkron aktif-LOW (CLRbar)</li>
    <li>sifat segera (immediate effect) tanpa menunggu tepi clock</li>
    <li>keadaan diam normal keduanya HIGH (1,1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Fungsi asinkron PREbar dan CLRbar serta prioritas atas sinyal clock meliputi: Input Preset/Set asinkron aktif-LOW (PREbar); input Clear/Reset asinkron aktif-LOW (CLRbar); sifat segera (immediate effect) tanpa menunggu tepi clock. Rujukan kuantitatif dan satuan mengikuti konvensi keadaan diam normal keduanya HIGH (1,1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada SN74HC74 dan SN74LS74A: PREbar=0, CLRbar=1 → Q=1, Qbar=0 seketika (setelah t_pd(PRE→Q)). PREbar=1, CLRbar=0 → Q=0, Qbar=1 seketika. PREbar=1, CLRbar=1 → operasi sinkron normal mengikuti CLK dan D (Texas Instruments, 1988, 2021). Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri tabel fungsi penuh SN74LS74A: tunjukkan apa yang terjadi bila CLK naik sementara CLRbar = 0 (hasil tetap Q = 0 karena CLRbar mendominasi). Latihan: gambarkan skematik internal modifikasi 6-NAND dengan menyuntikkan PREbar dan CLRbar langsung ke latch keluaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reset sinkron khusus FPGA secara mendalam; perbedaan pokok dengan reset asinkron dirinci pada Subbab 14.D.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 8 dan Bab 9. Dilanjutkan ke Subbab 14.B mengenai keadaan terlarang PREbar = CLRbar = 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin PREbar atau CLRbar tidak terhubung (floating) di papan CMOS karena mengira tidak dipakai; tegangan mengambang dapat memicu reset acak terus-menerus.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi terlarang asinkron PREbar = CLRbar = 0 dan pemulihannya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hasil tidak stabil Q = Qbar = 1 saat kedua pin aktif-LOW ditekan serentak serta bahaya saat dilepas bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelanggaran komplemen Q = Qbar = 1 pada kedua IC 7474 dan 74LS76A</li>
    <li>catatan datasheet bahwa kondisi ini tidak stabil (non-stable state) — tidak bertahan saat PREbar dan CLRbar kembali ke HIGH</li>
    <li>risiko race antar keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Kondisi terlarang asinkron PREbar = CLRbar = 0 dan pemulihannya meliputi: Pelanggaran komplemen Q = Qbar = 1 pada kedua IC 7474 dan 74LS76A; catatan datasheet bahwa kondisi ini tidak stabil (non-stable state) — tidak bertahan saat PREbar dan CLRbar kembali ke HIGH; risiko race antar keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel fungsi resmi TI SN74LS74A: untuk PREbar = L dan CLRbar = L, Q = H dan Qbar = H (non-stable). Bila keduanya dilepas ke H secara serentak, keluaran akhir tidak dapat dipastikan sebelum tepi clock aktif berikutnya tiba. Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji skenario tombol manual SET (PREbar) dan RESET (CLRbar) ditekan bersamaan selama 100 ms lalu dilepas hampir bersamaan (selisih 5 ns). Jelaskan mengapa hasil Q bergantung pada tombol mana yang paling akhir dilepas ke HIGH. Latihan: rancang perlindungan dengan dua gerbang untuk mencegah keduanya aktif bersamaan bila diperlukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan peluruhan metastability akibat pelepasan bersamaan; fokus pada pencegahan desain dan kepatuhan datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.A. Dilanjutkan ke Subbab 14.C mengenai recovery time dan removal time.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanfaatkan kondisi PREbar = CLRbar = 0 sebagai fitur 'keduanya HIGH' untuk menggerakkan rangkaian lain; padahal status ini dilarang oleh datasheet.</p>
  </details>
  <details>
  <summary><h3>C. Parameter waktu asinkron: minimum pulse width, recovery time, dan removal time</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan parameter pelepasan sinyal reset agar flip-flop tidak salah menangkap data tepat saat reset dicabut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar pulsa minimum aktif t_w(PRE/CLR)</li>
    <li>recovery time (t_rec, jarak minimum antara dilepasnya reset ke tepi aktif clock berikutnya)</li>
    <li>removal time (t_rem, jarak minimum setelah tepi aktif clock sebelum reset boleh dilepas)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Parameter waktu asinkron: minimum pulse width, recovery time, dan removal time meliputi: Lebar pulsa minimum aktif t_w(PRE/CLR); recovery time (t_rec, jarak minimum antara dilepasnya reset ke tepi aktif clock berikutnya); removal time (t_rem, jarak minimum setelah tepi aktif clock sebelum reset boleh dilepas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh angka datasheet TI SN74LS76A (SDLS121): t_w(PRE/CLR LOW) = 25 ns min; inactive clear before falling CLK = 20 ns min; inactive preset before falling CLK = 25 ns min. Pada SN74LS74A: t_w(PRE/CLR LOW) = 25 ns min. Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tepi naik clock pada SN74LS76A (falling-edge aktif) terjadi pada t = 100 ns, dan pin CLRbar sedang aktif LOW, kapan selambat-lambatnya CLRbar harus sudah naik kembali ke HIGH agar tepi t = 100 ns bekerja normal? Jawab: t ≤ 100 - 20 = 80 ns. Latihan: hitung ulang untuk pelepasan PREbar (t ≤ 75 ns).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka merujuk langsung ke kondisi uji standar 5 V, 25 °C pabrikan; untuk suhu ekstrem beri margin pengaman tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.B. Dilanjutkan ke Subbab 14.D mengenai perbandingan reset asinkron vs reset sinkron.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencabut sinyal reset asinkron tepat pada waktu yang sama dengan tepi aktif clock (melanggar t_rec), yang menyebabkan satu flip-flop keluar dari reset sementara flip-flop tetangganya terlambat satu siklus.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan reset asinkron versus reset sinkron dalam sistem digital</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menimbang keuntungan dan kerugian reset asinkron terhadap reset sinkron pada keandalan sistem multi-flip-flop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reset asinkron (bekerja meski clock mati, butuh kontrol pelepasan/synchronizer, rentan glitch pada jalur reset)</li>
    <li>reset sinkron (kebal glitch di antara tepi clock, mudah dianalisis timing statis, butuh clock aktif agar reset terjadi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Perbandingan reset asinkron versus reset sinkron dalam sistem digital meliputi: Reset asinkron (bekerja meski clock mati, butuh kontrol pelepasan/synchronizer, rentan glitch pada jalur reset); reset sinkron (kebal glitch di antara tepi clock, mudah dianalisis timing statis, butuh clock aktif agar reset terjadi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks keputusan 4 aspek: (1) respons saat clock berhenti/mati (asinkron unggul), (2) kekebalan terhadap glitch jalur reset (sinkron unggul), (3) beban gerbang tambahan (asinkron internal pada 7474 vs mux/AND pada sinkron), (4) pelepasan reset aman (deassertion). Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus: sebuah mesin industri membutuhkan sakelar darurat yang mematikan aktuator seketika bahkan bila osilator clock rusak. Tentukan jenis reset yang wajib dipakai (asinkron) dan jelaskan pengamanan RC/Schmitt trigger pada jalurnya. Latihan: rancang sebuah D flip-flop dengan reset sinkron aktif-LOW memakai SN74HC74 + 1 gerbang AND.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi skema 'asynchronous assert, synchronous deassert' (reset synchronizer) penuh merupakan bagian dari domain Desain IC Digital dan FPGA; di sini hanya dikenalkan prinsipnya.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.C. Dilanjutkan ke Subbab 14.E tentang rangkaian Power-On Reset (POR) RC praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan reset asinkron hasil dekoding logika kombinasional langsung tanpa filter/registrasi sehingga glitch singkat langsung me-reset seluruh sistem.</p>
  </details>
  <details>
  <summary><h3>E. Perancangan rangkaian Power-On Reset (POR) RC sederhana untuk inisialisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai resistor R dan kapasitor C untuk memastikan flip-flop berada di Q = 0 saat tegangan catu daya baru menyala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkaian seri R (ke VCC) dan C (ke GND) dengan titik tengah ke pin CLRbar</li>
    <li>konstanta waktu tau = R × C</li>
    <li>waktu tegangan mencapai ambang HIGH V_IH</li>
    <li>dioda paralel resistor untuk pengosongan cepat saat daya dimatikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Perancangan rangkaian Power-On Reset (POR) RC sederhana untuk inisialisasi meliputi: Rangkaian seri R (ke VCC) dan C (ke GND) dengan titik tengah ke pin CLRbar; konstanta waktu tau = R × C; waktu tegangan mencapai ambang HIGH V_IH. Rujukan kuantitatif dan satuan mengikuti konvensi dioda paralel resistor untuk pengosongan cepat saat daya dimatikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk catu VCC = 5 V dan ambang input CMOS V_IH ≈ 0,7·VCC (3,5 V) atau TTL V_IH = 2,0 V: tegangan kapasitor naik mengikuti V_C(t) = VCC · (1 - exp(-t/(R·C))). Untuk mencapai 3,5 V (70% VCC), dibutuhkan t ≈ 1,204 · R · C. Untuk mencapai 2,0 V (40% VCC), dibutuhkan t ≈ 0,511 · R · C. Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung durasi reset aktif-LOW pada SN74HC74 (VCC = 5 V, V_IH = 3,5 V) jika dipilih R = 10 kOhm dan C = 1 uF: tau = 10 ms → t_reset ≈ 1,204 × 10 ms ≈ 12,0 ms. Tambahkan catatan bahwa rise time lambat ini idealnya dilewatkan Schmitt trigger SN74HC14 sebelum masuk pin CLRbar. Latihan: hitung ulang untuk R = 47 kOhm dan C = 100 nF.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk produk komersial kritis, IC supervisor reset khusus (seperti MCP100/TPS3823) lebih disarankan dibanding RC sederhana karena memiliki ambang tegangan presisi dan brown-out detection.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 14.D. Menutup Bab 14 dan mengantar ke analisis presisi timing parameter setup/hold/t_pd pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan rangkaian RC lambat langsung ke pin CLK atau menggunakan R terlalu besar pada TTL LS (arus I_IL menarik tegangan turun sehingga reset tidak pernah lepas).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Parameter Waktu Kritis: Setup Time, Hold Time, dan Propagation Delay</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan seluruh definisi waktu switching datasheet agar pembaca mampu membedakan pelanggaran setup dari pelanggaran hold dan memprediksi perilakunya.</p>
  <details>
  <summary><h3>A. Definisi presisi setup time (t_su) dan kondisi pelanggarannya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur t_su dari perubahan terakhir input D/J/K/T terhadap titik ambang 50% (atau 1,3 V/1,5 V) tepi aktif clock.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu persiapan minimum t_su</li>
    <li>titik referensi pengukuran tegangan (TTL 1,3 V atau 1,5 V</li>
    <li>CMOS 50% VCC)</li>
    <li>gejala pelanggaran setup (data baru terlambat tiba sehingga nilai lama yang tertangkap atau keluaran gagal menetap)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Definisi presisi setup time (t_su) dan kondisi pelanggarannya meliputi: Waktu persiapan minimum t_su; titik referensi pengukuran tegangan (TTL 1,3 V atau 1,5 V; CMOS 50% VCC). Rujukan kuantitatif dan satuan mengikuti konvensi gejala pelanggaran setup (data baru terlambat tiba sehingga nilai lama yang tertangkap atau keluaran gagal menetap).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan patuh setup pada satu flip-flop: t_edge - t_data_stable ≥ t_su. Jika data tiba lebih lambat daripada t_edge - t_su, maka slack setup bernilai negatif (setup violation). Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada SN74LS74A (t_su = 20 ns), sebuah tepi naik CLK terjadi pada t = 50 ns. Data D baru stabil dari 0 ke 1 pada t = 35 ns. Hitung waktu tersedia sebelum tepi: 50 - 35 = 15 ns. Karena 15 ns kurang dari 20 ns, terjadi pelanggaran setup sebesar 5 ns (slack = -5 ns). Latihan: tentukan batas paling lambat D harus stabil (t ≤ 30 ns).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan model probabilistik jendela kegagalan metastability; fokus pada pemeriksaan deterministik batas datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 6 dan Bab 14. Dilanjutkan ke Subbab 15.B tentang hold time.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur t_su terhadap awal lereng clock (0%) bukan titik ambang 50% sebagaimana didefinisikan dalam diagram Measurement Information datasheet TI.</p>
  </details>
  <details>
  <summary><h3>B. Definisi presisi hold time (t_h) dan mengapa t_h tidak bergantung frekuensi clock</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan syarat kestabilan data sesudah tepi aktif clock serta membuktikan mengapa menurunkan frekuensi clock tidak pernah memperbaiki pelanggaran hold.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu tahan minimum t_h</li>
    <li>makna fisik t_h = 0 ns (seperti pada SN74HC74 pada 4,5 V, 25 °C)</li>
    <li>perbandingan sifat independen terhadap periode T_clk (berbeda dari setup!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Definisi presisi hold time (t_h) dan mengapa t_h tidak bergantung frekuensi clock meliputi: Waktu tahan minimum t_h; makna fisik t_h = 0 ns (seperti pada SN74HC74 pada 4,5 V, 25 °C); perbandingan sifat independen terhadap periode T_clk (berbeda dari setup!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan patuh hold: t_data_change_after_edge - t_edge ≥ t_h. Pada jalur antar dua flip-flop (FF1 → FF2) tanpa delay logika besar: t_cd(FF1) + t_cd(comb) ≥ t_h(FF2) + t_skew. Perhatikan variabel T_clk TIDAK muncul dalam ketaksamaan ini! Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua SN74LS74A (t_h = 5 ns) dihubungkan seri (Q1 langsung ke D2). Jika diuji dengan clock sangat lambat (1 Hz) namun ada clock skew positif sehingga CLK2 tiba 8 ns lebih lambat dari CLK1, sementara t_cd(FF1) = 10 ns: periksa 10 ≥ 5 + 8 (10 ≥ 13 → SALAH!). Pelanggaran hold terjadi sebesar 3 ns bahkan pada clock 1 Hz! Latihan: berapa delay buffer minimum yang diperlukan untuk menyelamatkan jalur tersebut?</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis clock skew kompleks multi-domain dan CTS (Clock Tree Synthesis) berada di rumpun Desain IC Digital, VLSI, dan FPGA.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.A. Dilanjutkan ke Subbab 15.C tentang waktu propagasi t_PLH dan t_PHL.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memperbaiki error hold time dengan memperlambat frekuensi osilator clock; langkah itu hanya memperbesar margin setup, tidak berpengaruh sedikit pun pada hold violation.</p>
  </details>
  <details>
  <summary><h3>C. Propagation delay (t_PLH, t_PHL) dan contamination delay (t_cd)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan waktu tunda maksimum untuk analisis setup (t_pd) dari waktu tunda minimum untuk analisis hold (t_cd).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>t_PLH (transisi keluaran LOW ke HIGH)</li>
    <li>t_PHL (transisi keluaran HIGH ke LOW)</li>
    <li>t_pd = max(t_PLH, t_PHL)</li>
    <li>contamination delay t_cd (waktu tercepat output mulai berubah setelah tepi clock)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Propagation delay (t_PLH, t_PHL) dan contamination delay (t_cd) meliputi: t_PLH (transisi keluaran LOW ke HIGH); t_PHL (transisi keluaran HIGH ke LOW); t_pd = max(t_PLH, t_PHL). Rujukan kuantitatif dan satuan mengikuti konvensi contamination delay t_cd (waktu tercepat output mulai berubah setelah tepi clock).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbedaan asimetris khas TTL: SN74LS74A memiliki t_PLH = 13 ns typ / 25 ns max dan t_PHL = 25 ns typ / 40 ns max (Texas Instruments, 1988). Jadi t_pd(worst-case) = 40 ns. Pada SN74HC74 (4,5 V, 25 °C, C_L=50 pF), pabrikan melaporkan satu angka gabungan t_pd = 20 ns typ / 35 ns max. Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sinyal 0 → 1 → 0 melewati 3 tahap D flip-flop SN74LS74A (masing-masing t_PLH max = 25 ns, t_PHL max = 40 ns). Hitung waktu respon terburuk saat keluaran terakhir berubah dari HIGH ke LOW (40 ns per tahap jika perubahan berurutan tepi clock, atau 40 ns dari tepi terakhir). Latihan: jelaskan mengapa datasheet jarang mencantumkan angka minimum t_cd secara eksplisit pada seri 74LS lama (biasanya diambil konservatif 0 atau estimasi lab).</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter transisi output t_TLH dan t_THL bergantung langsung pada kapasitansi beban C_L; di sini mengacu beban standar uji datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.B. Dilanjutkan ke Subbab 15.D mengenai pengaruh suhu dan tegangan catu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai tipikal (typ) datasheet alih-alih nilai maksimum (max) saat menghitung batas aman rancangan produksi massal.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh tegangan catu (VCC), suhu (T_A), dan kapasitansi beban (C_L) pada timing</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana perubahan kondisi lingkungan nyata menggeser angka t_pd, t_su, dan f_max secara drastis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan t_pd terhadap VCC pada CMOS (misal SN74HC74 pada 2 V jauh lebih lambat dibanding 4,5 V atau 6 V)</li>
    <li>derating suhu (-40 °C s.d. +85 °C vs 25 °C)</li>
    <li>peningkatan t_pd akibat beban kapasitif C_L lebih besar (breadboard/kabel panjang)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Pengaruh tegangan catu (VCC), suhu (T_A), dan kapasitansi beban (C_L) pada timing meliputi: Ketergantungan t_pd terhadap VCC pada CMOS (misal SN74HC74 pada 2 V jauh lebih lambat dibanding 4,5 V atau 6 V); derating suhu (-40 °C s.d. +85 °C vs 25 °C); peningkatan t_pd akibat beban kapasitif C_L lebih besar (breadboard/kabel panjang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada SN74HC74 (Texas Instruments, 2021): di 4,5 V dan 25 °C, t_pd max = 35 ns dan f_max min = 31 MHz; namun pada rentang suhu penuh -40 s.d. +85 °C (4,5 V), t_pd max naik menjadi 44 ns dan f_max min turun menjadi 25 MHz, sedangkan t_su naik dari 20 ns ke 25 ns! Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan margin waktu bila rangkaian SN74HC74 yang dirancang tepat batas 31 MHz di ruang ber-AC (25 °C) dipasang di dalam kotak panel outdoor bersuhu 75 °C (batas f_max turun ke 25 MHz): rangkaian mengalami pelanggaran setup sebesar ~6–10 ns dan gagal beroperasi. Latihan: rangkum aturan derating aman 20% untuk desain laboratorium ke lapangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Data kuantitatif spesifik terbatas pada kondisi yang dipublikasikan pada datasheet resmi TI/Nexperia.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.C. Dilanjutkan ke Subbab 15.E tentang cara membaca grafik/tabel timing datasheet.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji rangkaian pada 5,0 V di suhu ruang lalu mengasumsikan kinerjanya identik pada sistem baterai yang mulai melemah ke 3,0 V.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca seksi Timing Requirements &amp; Switching Characteristics datasheet</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membimbing pembaca menemukan dan memverifikasi keempat angka timing kunci langsung dari dokumen resmi pabrikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seksi 6.6 Timing Requirements (f_clock, t_w, t_su, t_h)</li>
    <li>Seksi 6.7 Switching Characteristics (t_pd, t_t)</li>
    <li>catatan kaki kondisi uji (C_L, R_L, V_CC, T_A)</li>
    <li>revisi dokumen datasheet</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Latihan membaca seksi Timing Requirements &amp; Switching Characteristics datasheet meliputi: Seksi 6.6 Timing Requirements (f_clock, t_w, t_su, t_h); Seksi 6.7 Switching Characteristics (t_pd, t_t); catatan kaki kondisi uji (C_L, R_L, V_CC, T_A). Rujukan kuantitatif dan satuan mengikuti konvensi revisi dokumen datasheet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi 5 langkah: (1) periksa nomor revisi dokumen dan seri tepat (misal SN74HC74 vs SN74HCT74), (2) pilih kolom tegangan VCC terdekat, (3) baca kolom -40 s.d. +85 °C (bukan hanya 25 °C), (4) catat beban kapasitif uji C_L, (5) pisahkan batasan input (Timing Requirements) dari respon output (Switching Characteristics). Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun kartu ringkasan parameter resmi untuk 2 IC berbeda (SN74LS74A dan SN74HC74 pada 4,5 V) mencakup: V_CC, T_A, t_su(min), t_h(min), t_w(min), t_pd(max), dan f_max(min). Latihan: verifikasi apakah satu sinyal clock 20 MHz duty cycle 50% (t_H=25 ns) memenuhi seluruh Timing Requirements SN74LS74A (t_w min = 25 ns → tepat di ambang batas tanpa margin!).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 dan menjadi input langsung bagi perhitungan jalur kritis dan f_max sistem pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 15.D. Menuju Bab 16 tentang analisis jalur kritis dan f_max.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca angka t_pd di baris 6 V pada datasheet HC lalu menerapkannya untuk sistem 3,3 V.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Analisis Jalur Kritis dan Frekuensi Clock Maksimum (f_max)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan semua parameter timing ke dalam analisis jalur register-ke-register untuk menghitung frekuensi clock maksimum dan memperbaiki pelanggaran waktu.</p>
  <details>
  <summary><h3>A. Model jalur register-ke-register dengan logika kombinasional</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan seluruh komponen keterlambatan di antara flip-flop peluncur (launch FF) dan flip-flop penangkap (capture FF).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Flip-flop peluncur (FF1)</li>
    <li>logika kombinasional perantara (t_pd(comb) maks dan t_cd(comb) min)</li>
    <li>flip-flop penangkap (FF2)</li>
    <li>clock skew (t_skew = t_CLK2 - t_CLK1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Model jalur register-ke-register dengan logika kombinasional meliputi: Flip-flop peluncur (FF1); logika kombinasional perantara (t_pd(comb) maks dan t_cd(comb) min); flip-flop penangkap (FF2). Rujukan kuantitatif dan satuan mengikuti konvensi clock skew (t_skew = t_CLK2 - t_CLK1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu kedatangan data maksimum (arrival time): t_arr(max) = t_pd(FF1) + t_pd(comb). Waktu yang diwajibkan (required time) agar setup aman: t_req = T_clk + t_skew - t_su(FF2) (Harris &amp; Harris, 2007). Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambaran sistem: FF1 meluncurkan data pada t = 0 ns (t_pd = 20 ns), melewati tiga gerbang kombinasional (masing-masing 10 ns → total 30 ns), dan masuk ke D milik FF2 (t_su = 15 ns). Hitung waktu kedatangan data (50 ns) dan periode clock minimum tanpa skew (50 + 15 = 65 ns). Latihan: beri label seluruh komponen pada skematik blok.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada jalur sinkron satu domain clock. Penyeberangan antar domain clock (CDC) dan synchronizer dua-flip-flop dibahas di rumpun Desain IC Digital, VLSI, dan FPGA.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 15. Dilanjutkan ke Subbab 16.B mengenai rumus lengkap T_min dan f_max.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung frekuensi maksimum sistem hanya dari t_pd flip-flop datasheet tanpa menambahkan waktu propagasi gerbang kombinasional di antara dua flip-flop.</p>
  </details>
  <details>
  <summary><h3>B. Derivasi persamaan periode minimum (T_min) dan frekuensi maksimum (f_max)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus standar setup constraint dan hold constraint secara lengkap dengan menyertakan clock skew.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setup constraint: T_clk ≥ t_pd(FF) + t_pd(comb) + t_su - t_skew</li>
    <li>Hold constraint: t_cd(FF) + t_cd(comb) ≥ t_h + t_skew</li>
    <li>hubungan f_max = 1 / T_min</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Derivasi persamaan periode minimum (T_min) dan frekuensi maksimum (f_max) meliputi: Setup constraint: T_clk ≥ t_pd(FF) + t_pd(comb) + t_su - t_skew; Hold constraint: t_cd(FF) + t_cd(comb) ≥ t_h + t_skew; hubungan f_max = 1 / T_min.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kasus terburuk tanpa skew positif menguntungkan (skew = 0 atau negatif terhadap setup): T_min = t_pd(FF1) + t_pd(comb) + t_su(FF2) + |t_skew|; sehingga f_max = 1 / T_min. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung f_max sistem berbasis SN74HC74 (-40 s.d. +85 °C, 4,5 V: t_pd max = 44 ns, t_su = 25 ns) dengan logika kombinasional 3 gerbang NAND (total 36 ns) dan ketidakpastian skew 5 ns (negatif): T_min = 44 + 36 + 25 + 5 = 110 ns → f_max = 1/(110×10^-9) ≈ 9,09 MHz. Bandingkan dengan angka datasheet f_max satu IC (25 MHz)! Latihan: hitung ulang jika jumlah gerbang dikurangi menjadi 1 gerbang (12 ns).</p>
  <h4>Batas Cakupan</h4>
  <p>Variasi ketidakpastian clock jitter (t_jitter) dapat diperlakukan sebagai pengurang langsung T_clk (sama seperti skew negatif).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16.A. Dilanjutkan ke Subbab 16.C mengenai perhitungan setup slack dan hold slack.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda (+ atau -) saat memasukkan clock skew ke dalam persamaan setup; aturan praktisnya, skew positif (CLK2 tiba lebih lambat) membantu setup tetapi memperburuk hold.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan setup slack dan hold slack pada multi-jalur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi jalur kritis (critical path) dan jalur terpendek (short path) dalam sistem dengan beberapa cabang kombinasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setup slack S_setup = T_clk - (t_pd(FF) + t_pd(comb) + t_su - t_skew)</li>
    <li>Hold slack S_hold = (t_cd(FF) + t_cd(comb)) - (t_h + t_skew)</li>
    <li>nilai slack ≥ 0 berarti LULUS</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Perhitungan setup slack dan hold slack pada multi-jalur meliputi: Setup slack S_setup = T_clk - (t_pd(FF) + t_pd(comb) + t_su - t_skew); Hold slack S_hold = (t_cd(FF) + t_cd(comb)) - (t_h + t_skew); nilai slack ≥ 0 berarti LULUS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur kritis adalah jalur dengan S_setup paling kecil (atau paling negatif). Jalur terpendek adalah jalur dengan S_hold paling kecil (atau paling negatif). Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rangkaian 10 MHz (T_clk = 100 ns, skew = 0, t_pd(FF) = 20 ns, t_cd(FF) = 5 ns, t_su = 15 ns, t_h = 5 ns) memiliki dua cabang: Jalur A (t_pd(comb)=70 ns, t_cd(comb)=40 ns) dan Jalur B (t_pd(comb)=10 ns, t_cd(comb)=0 ns). Hitung: Jalur A → S_setup = 100 - (20+70+15) = -5 ns (GAGAL setup!), Jalur B → S_hold = (5+0) - 5 = 0 ns (batas kritis hold!). Latihan: modifikasi agar kedua slack minimal +5 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menangani analisis jalur diskrit kecil secara manual; analisis statis jutaan jalur memakai perangkat lunak EDA (OpenSTA/PrimeTime).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16.B. Dilanjutkan ke Subbab 16.D tentang teknik perbaikan pelanggaran setup.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa jalur terpanjang (setup) dan melupakan pemeriksaan jalur terpendek (hold) pada koneksi langsung antar flip-flop.</p>
  </details>
  <details>
  <summary><h3>D. Strategi perbaikan pelanggaran setup (pipelining &amp; simplifikasi logika)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan metode rekayasa untuk menghilangkan setup slack negatif: menurunkan frekuensi, menyederhanakan gerbang, atau menyisipkan tahap pipeline.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan kedalaman gerbang (logic restructuring)</li>
    <li>penggunaan keluarga IC lebih cepat (misal dari LS ke S atau HC ke AHC/AC)</li>
    <li>penyisipan register perantara (pipelining) dengan konsekuensi penambahan latensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Strategi perbaikan pelanggaran setup (pipelining &amp; simplifikasi logika) meliputi: Pengurangan kedalaman gerbang (logic restructuring); penggunaan keluarga IC lebih cepat (misal dari LS ke S atau HC ke AHC/AC); penyisipan register perantara (pipelining) dengan konsekuensi penambahan latensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada pipelining: membagi satu jalur kombinasional t_pd(comb) = 60 ns menjadi dua tahap masing-masing 30 ns memangkas T_min hampir setengahnya (menaikkan f_max mendekati 2× lipat), tetapi menambah latensi total dari 1 menjadi 2 siklus clock. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Jalur A (Subbab 16.C, T_min = 105 ns → gagal di 10 MHz), sisipkan 1 D flip-flop pipeline tepat di tengah logika 70 ns (menjadi 35 ns + 35 ns). Hitung T_min baru: 20 + 35 + 15 = 70 ns → S_setup baru = 100 - 70 = +30 ns (LULUS!). Latihan: bandingkan trade-off antara pipelining (tetap 10 MHz) vs menurunkan clock ke 8 MHz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup retiming otomatis algoritma sintesis EDA.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16.C. Dilanjutkan ke Subbab 16.E tentang teknik perbaikan pelanggaran hold.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan buffer pada jalur data untuk mengatasi setup violation; penambahan delay pada jalur data justru memperparah setup violation!</p>
  </details>
  <details>
  <summary><h3>E. Strategi perbaikan pelanggaran hold dan mitigasi clock skew</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan cara memperbaiki hold slack negatif tanpa mengorbankan frekuensi kerja sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyeimbangan panjang jalur clock (star routing / zero-skew)</li>
    <li>penyisipan delay kecil (pasangan inverter / buffer) pada jalur terpendek (short path)</li>
    <li>memastikan tidak menimbulkan pelanggaran setup baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Strategi perbaikan pelanggaran hold dan mitigasi clock skew meliputi: Penyeimbangan panjang jalur clock (star routing / zero-skew); penyisipan delay kecil (pasangan inverter / buffer) pada jalur terpendek (short path); memastikan tidak menimbulkan pelanggaran setup baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan perbaikan hold aman: tambahkan t_delay pada jalur data sebesar S_hold_kekurangan + margin, lalu verifikasi ulang bahwa t_pd(jalur_terpendek) + t_delay tetap jauh di bawah batas setup (T_clk - t_pd(FF) - t_su). Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus: jalur langsung FF1 → FF2 mengalami hold violation sebesar 3 ns (t_cd(FF)=10 ns, t_h=5 ns, t_skew=+8 ns), namun memiliki setup slack +60 ns. Sisipkan 1 buffer dengan t_cd = 6 ns, t_pd = 10 ns. Hitung S_hold baru = (10+6)-(5+8) = +3 ns (LULUS) dan S_setup baru = 60 - 10 = +50 ns (LULUS). Latihan: evaluasi kapan perbaikan routing clock lebih baik daripada menambah buffer.</p>
  <h4>Batas Cakupan</h4>
  <p>Routing PCB impedansi terkontrol penuh dibahas di rumpun teknik PCB frekuensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16.D. Dilanjutkan ke Subbab 16.F tentang contoh analisis lengkap sistem 3 flip-flop.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah delay terlalu besar pada short path saat memperbaiki hold hingga tanpa sengaja menciptakan pelanggaran setup baru.</p>
  </details>
  <details>
  <summary><h3>F. Studi kasus terpadu: verifikasi timing sistem pembagi &amp; shifter 3 flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan audit timing ujung-ke-ujung pada satu sistem mini 3 flip-flop lengkap dari datasheet hingga keputusan lulus/gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit tabel jalur semua koneksi (FF1→FF2, FF2→FF3, FF3→FF1)</li>
    <li>perbandingan kecepatan teoritis vs target clock 10 MHz dan 20 MHz</li>
    <li>dokumen keputusan desain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Studi kasus terpadu: verifikasi timing sistem pembagi &amp; shifter 3 flip-flop meliputi: Audit tabel jalur semua koneksi (FF1→FF2, FF2→FF3, FF3→FF1); perbandingan kecepatan teoritis vs target clock 10 MHz dan 20 MHz; dokumen keputusan desain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format tabel audit 5 kolom: Jalur | t_pd(total)+t_su | S_setup (@10 MHz) | t_cd(total) | S_hold. Seluruh baris wajib bernilai slack ≥ 0 agar rancangan dinyatakan sah. Rujukan: (Harris &amp; Harris, 2007; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan IC SN74LS74A (t_pd max = 40 ns, t_cd est = 10 ns, t_su = 20 ns, t_h = 5 ns) dengan logika umpan balik 1 gerbang NAND SN74LS00 (t_pd max = 15 ns, t_cd = 3 ns) dan asumsi skew terburuk +-2 ns. Buktikan apakah sistem berjalan aman pada 10 MHz (T=100 ns → T_min=40+15+20+2=77 ns → LULUS!) atau 15 MHz (T=66,7 ns → GAGAL setup!). Latihan: cari frekuensi aman tertinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 dan menyiapkan transisi ke pemilihan keluarga IC fisik pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 16.E. Menuju Bab 17 tentang perbandingan keluarga IC flip-flop.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi setiap jalur hanya menggunakan satu arah skew yang menguntungkan; dalam audit terburuk, gunakan skew negatif untuk setup dan skew positif untuk hold.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Perbandingan Keluarga IC Flip-Flop: TTL LS, S, CMOS HC, dan HCT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu perancang memilih varian keluarga logika yang tepat berdasarkan tegangan catu, kompatibilitas ambang logika, konsumsi daya, dan kecepatan.</p>
  <details>
  <summary><h3>A. Perbandingan tegangan suplai dan ambang logika (V_IH, V_IL, V_OH, V_OL)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis kecocokan antarmuka tegangan ketika mencampur keluarga TTL (LS/S) dengan CMOS (HC/HCT).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang VCC (LS/S/HCT: 4,75–5,25 V</li>
    <li>HC: 2–6 V)</li>
    <li>ambang TTL/HCT (V_IH ≥ 2,0 V, V_IL ≤ 0,8 V)</li>
    <li>ambang CMOS HC (~70%/30% VCC yaitu ~3,15 V / 1,35 V pada 4,5 V)</li>
    <li>margin derau statis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Perbandingan tegangan suplai dan ambang logika (V_IH, V_IL, V_OH, V_OL) meliputi: Rentang VCC (LS/S/HCT: 4,75–5,25 V; HC: 2–6 V); ambang TTL/HCT (V_IH ≥ 2,0 V, V_IL ≤ 0,8 V). Rujukan kuantitatif dan satuan mengikuti konvensi margin derau statis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat koneksi langsung aman dari penggerak ke penerima: V_OH(min, penggerak) ≥ V_IH(min, penerima) DAN V_OL(max, penggerak) ≤ V_IL(max, penerima). Cek TTL ke HC (5 V): V_OH(min) = 2,7 V kurang dari V_IH(min) ≈ 3,15–3,5 V → TIDAK AMAN! (Texas Instruments, 1988, 2021). Rujukan: (Texas Instruments, 2021; Texas Instruments, 2022; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung margin derau tinggi (NM_H = V_OH,min - V_IH,min) untuk tiga pasangan: (1) SN74LS74A → SN74LS74A: 2,7 - 2,0 = +0,7 V (aman); (2) SN74LS74A → SN74HC74 (pada 4,5 V): 2,7 - 3,15 = -0,45 V (GAGAL!); (3) SN74LS74A → SN74HCT74: 2,7 - 2,0 = +0,7 V (aman!). Latihan: buktikan mengapa arah sebaliknya (HC 5 V ke LS 5 V) aman secara tegangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada seri 74LS, 74S, 74HC, dan 74HCT untuk komponen flip-flop dual standar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 16. Dilanjutkan ke Subbab 17.B tentang perbandingan kecepatan dan konsumsi daya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur IC 74LS dan 74HC secara bebas pada papan 5 V tanpa menggunakan 74HCT atau resistor pull-up pengangkat tegangan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan kecepatan (t_pd, f_max) dan konsumsi daya diam (I_CC)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan trade-off klasik bipolar kecepatan/arus versus CMOS hemat daya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan t_pd, t_su, t_h, f_max, dan I_CC dari datasheet resmi TI/Nexperia</li>
    <li>daya dinamis switching P_dyn = C_L · V_CC^2 · f</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Perbandingan kecepatan (t_pd, f_max) dan konsumsi daya diam (I_CC) meliputi: Perbandingan t_pd, t_su, t_h, f_max, dan I_CC dari datasheet resmi TI/Nexperia; daya dinamis switching P_dyn = C_L · V_CC^2 · f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Data terverifikasi: SN74LS74A (I_CC 4 mA typ / 8 mA max, f_max 25 MHz min / 33 MHz typ, t_pd max 40 ns); SN74S74 (I_CC 15 mA typ / 25 mA max per flip-flop, t_su 3 ns min, t_h 2 ns min); SN74HC74 (4,5 V, 25 °C: I_CC 4 uA max, 40 uA max suhu penuh, f_max 31 MHz min / 50 MHz typ, t_pd max 35 ns); SN74HCT74 (I_CC 4 uA max / 40 uA max) (Texas Instruments, 1988, 2021, 2022). Rujukan: (Texas Instruments, 2021; Texas Instruments, 2022; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung total daya statis papan berisi 10 paket dual D flip-flop pada 5 V: dengan SN74LS74A = 10 × 5 V × 4 mA = 200 mW (typ); dengan SN74HC74 = 10 × 5 V × 4 uA = 0,2 mW (max, 25 °C). Latihan: hitung tambahan daya dinamis 1 kanal SN74HC74 yang beralih pada 10 MHz dengan C_L = 50 pF (P = 50 pF × 25 × 10^7 = 12,5 mW).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka daya dinamis memakai rumus ideal beban kapasitif murni tanpa komponen arus hubung singkat internal (C_pd).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.A. Dilanjutkan ke Subbab 17.C tentang kemampuan arus keluaran dan fan-out.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira IC CMOS selalu berdaya nol pada semua frekuensi; pada puluhan MHz daya dinamis C·V^2·f CMOS dapat menyamai atau melebihi TTL.</p>
  </details>
  <details>
  <summary><h3>C. Kemampuan drive arus (I_OH, I_OL) dan perhitungan fan-out</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan keluaran flip-flop mampu menyuplai dan menyerap arus semua input yang terhubung padanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus sumber I_OH (tanda minus keluar chip) dan arus serap I_OL (masuk chip)</li>
    <li>beban arus TTL I_IL (-0,4 mA untuk LS) vs arus bocor CMOS (1 uA)</li>
    <li>aturan perhitungan fan-out</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Kemampuan drive arus (I_OH, I_OL) dan perhitungan fan-out meliputi: Arus sumber I_OH (tanda minus keluar chip) dan arus serap I_OL (masuk chip); beban arus TTL I_IL (-0,4 mA untuk LS) vs arus bocor CMOS (1 uA); aturan perhitungan fan-out.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fan-out = min(floor(|I_OH,max / I_IH,max|), floor(|I_OL,max / I_IL,max|)). Pada SN74LS74A: I_OL = 8 mA, I_IL = 0,4 mA → fan-out = 8 / 0,4 = 20 beban LS standar. Pada SN74HC74 (5 V): I_O = +-4 mA → dapat menggerakkan hingga 10 beban LSTTL (4 / 0,4 = 10) (Texas Instruments, 1988, 2021). Rujukan: (Texas Instruments, 2021; Texas Instruments, 2022; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung berapa maksimum input SN74LS74A (I_IL = 0,4 mA) yang dapat dikendalikan oleh 1 output Q SN74HC74 (I_OL = 4 mA pada 5 V): 4 / 0,4 = 10 input. Bagaimana jika disambungkan ke 15 input SN74HC74 lain (I_I = 1 uA)? Arus statis hanya 15 uA (sangat aman), namun beban kapasitif (15 × ~5 pF) akan memperlambat t_pd. Latihan: cek arus input tinggi I_IH SN74S74 bila digerakkan oleh output SN74HC74.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada rangkaian CMOS ke CMOS frekuensi tinggi, batas fan-out praktis ditentukan oleh beban kapasitif C_L, bukan arus statis DC.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.B. Dilanjutkan ke Subbab 17.D mengenai penanganan pin tidak terpakai dan decoupling.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas arus I_IL besar pada keluarga Schottky cepat SN74S74 (2–6 mA per input) sehingga output CMOS lemah gagal menarik tegangan ke bawah 0,8 V.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan pin yang tidak terpakai dan teknik decoupling catu daya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan praktik baku PCB dan breadboard untuk mencegah osilasi, panas berlebih, dan ground bounce.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pin input tak terpakai pada flip-flop kedua dalam paket dual</li>
    <li>kewajiban kapasitor keramik decoupling 100 nF sedekat mungkin dengan pin VCC-GND</li>
    <li>aturan tidak pernah menghubungkan langsung pin output tak terpakai ke VCC/GND</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Penanganan pin yang tidak terpakai dan teknik decoupling catu daya meliputi: Aturan pin input tak terpakai pada flip-flop kedua dalam paket dual; kewajiban kapasitor keramik decoupling 100 nF sedekat mungkin dengan pin VCC-GND; aturan tidak pernah menghubungkan langsung pin output tak terpakai ke VCC/GND.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Praktik baku SN74HC74 / SN74LS74A kanal tak terpakai: D dan CLK hubungkan ke GND (atau VCC); PREbar dan CLRbar hubungkan ke VCC (atau melalui resistor 1 kOhm–10 kOhm); keluaran Q dan Qbar biarkan TERBUKA (open/no-connect). Rujukan: (Texas Instruments, 2021; Texas Instruments, 2022; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebutkan 3 akibat jika pin input CMOS HC dibiarkan mengambang: (1) tegangan melayang di tengah ambang sehingga NMOS dan PMOS konduksi bersamaan (arus bocor tinggi &amp; IC panas), (2) osilasi liar yang memicu derau ke kanal sebelah, (3) kegagalan uji EMC/ESD. Latihan: periksa skematik board contoh untuk menemukan 4 kesalahan terminasi pin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas tata letak bidang daya (power plane) PCB multilayer.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.C. Dilanjutkan ke Subbab 17.E mengenai panduan pemilihan IC cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin keluaran Q yang tidak terpakai langsung ke GND atau VCC, yang langsung menimbulkan arus hubung singkat ketika status flip-flop berlawanan.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan cepat keluarga IC flip-flop untuk proyek nyata</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan panduan keputusan praktis memilih 74LS74A, 74S74, 74HC74, 74HCT74, atau 74LS76A sesuai skenario proyek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat skenario umum: sistem baterai 3,3 V, antarmuka TTL lama 5 V, pembelajaran laboratorium breadboard, dan pencacah frekuensi tinggi TTL</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Matriks pemilihan cepat keluarga IC flip-flop untuk proyek nyata meliputi: Empat skenario umum: sistem baterai 3,3 V, antarmuka TTL lama 5 V, pembelajaran laboratorium breadboard, dan pencacah frekuensi tinggi TTL.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan ringkas: (1) proyek 3,3 V / baterai hemat daya → SN74HC74 (2–6 V); (2) upgrade hemat daya pada papan TTL 5 V → SN74HCT74; (3) praktikum JK dual klasik → SN74LS76A; (4) jalur TTL cepat 5 V yang siap konsumsi daya tinggi → SN74S74. Rujukan: (Texas Instruments, 2021; Texas Instruments, 2022; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan 3 kasus proyek: (a) sensor portabel 3,6 V Li-ion, (b) perbaikan papan arcade klasik berbasis TTL 5 V, (c) pembagi clock 10 MHz dari mikrokontroler 5 V dengan tombol reset manual. Tentukan IC terbaik untuk masing-masing beserta alasan parameter spesifiknya. Latihan: tambahkan pertimbangan ketersediaan paket PDIP-14 vs SOIC-14.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada seri 74xx standar industri; tidak mencakup keluarga super-cepat LVDS/ECL maupun sub-1,8 V modern.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 17.D. Menutup Bab 17 dan membuka aplikasi praktis rangkaian lengkap pada Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih SN74S74 untuk proyek bertenaga baterai hanya karena angka t_su kecil (3 ns), padahal arus diam 15–25 mA cepat menguras baterai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Aplikasi Praktis: Debouncer Sakelar, Pembagi Frekuensi, dan Latch Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan teori latch dan flip-flop menjadi empat rangkaian aplikasi fungsional yang paling sering dirakit di dunia nyata.</p>
  <details>
  <summary><h3>A. Debouncer sakelar mekanis SPDT berbasis SbarRbar latch NAND</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghilangkan pantulan kontak mekanis (contact bounce 1–10 ms) menggunakan dua gerbang NAND silang dan sakelar SPDT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sakelar Single-Pole Double-Throw (SPDT: kontak NO, NC, Common ke GND)</li>
    <li>dua resistor pull-up R (10 kOhm CMOS atau 1–2 kOhm LS-TTL)</li>
    <li>inti SbarRbar latch NAND</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Debouncer sakelar mekanis SPDT berbasis SbarRbar latch NAND meliputi: Sakelar Single-Pole Double-Throw (SPDT: kontak NO, NC, Common ke GND); dua resistor pull-up R (10 kOhm CMOS atau 1–2 kOhm LS-TTL); inti SbarRbar latch NAND.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Begitu lengan sakelar lepas dari NC, lengan mengambang di tengah selama beberapa ms (Sbar=1, Rbar=1 → latch HOLD mempertahankan nilai lama). Saat pertama kali menyentuh NO (Sbar=0), latch langsung berpindah dan terkunci meskipun kontak memantul berulang kali di NO. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan keluaran tombol SPDT tanpa debouncer (menghasilkan 8 pulsa acak dalam 4 ms yang membuat counter melompat dari 0 ke 8) dengan keluaran setelah melewati debouncer SbarRbar NAND (tepat 1 transisi bersih). Latihan: hitung arus yang mengalir melalui resistor pull-up 10 kOhm saat sakelar terhubung ke GND pada VCC = 5 V (I = 0,5 mA).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode debouncing SPDT memerlukan sakelar 3-pin; debouncing tombol SPST 2-pin memakai RC + Schmitt trigger atau pewaktuan mikrokontroler hanya disinggung singkat sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 3 dan Bab 17. Dilanjutkan ke Subbab 18.B tentang pembagi frekuensi &amp; detektor tepi sinkron.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tombol SPST biasa untuk merakit debouncer SR latch tanpa mekanisme perpindahan kutub, sehingga tidak pernah bisa melakukan reset dan set secara bergantian.</p>
  </details>
  <details>
  <summary><h3>B. Detektor tepi sinkron (rising-edge pulse detector) dengan 2 D flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang rangkaian sinkron yang menghasilkan pulsa selebar persis 1 siklus clock setiap kali sinyal masukan berubah dari 0 ke 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua D flip-flop kaskade (FF1 menangkap sinyal masukan X → Q1</li>
    <li>FF2 menunda satu siklus lagi → Q2)</li>
    <li>gerbang AND dengan keluaran P = Q1 · NOT(Q2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Detektor tepi sinkron (rising-edge pulse detector) dengan 2 D flip-flop meliputi: Dua D flip-flop kaskade (FF1 menangkap sinyal masukan X → Q1; FF2 menunda satu siklus lagi → Q2); gerbang AND dengan keluaran P = Q1 · NOT(Q2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika X naik 0 → 1: pada tepi clock pertama, Q1 = 1 sementara Q2 masih 0 → keluaran P = 1 · NOT(0) = 1. Pada tepi clock kedua, Q2 menjadi 1 → keluaran P = 1 · NOT(1) = 0. Lebar pulsa P tepat 1 periode clock T_clk. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada sinyal X yang ditahan HIGH selama 5 siklus clock: buktikan bahwa P hanya bernilai 1 tepat satu siklus saja, lalu kembali ke 0 sampai X turun ke 0 dan naik lagi. Latihan: modifikasi gerbang AND untuk mendeteksi tepi turun (P_fall = NOT(Q1) · Q2) dan kedua tepi sekaligus (P_both = Q1 XOR Q2).</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan keamanan asinkron: pada sinyal eksternal benar-benar tak tersinkronisasi, FF1 dalam sistem kritis perlu memperhatikan risiko metastability (dibahas pada rumpun Desain IC Digital, VLSI, dan FPGA).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 18.A dan Bab 8. Dilanjutkan ke Subbab 18.C mengenai penyelarasan fasa dan pembagi clock presisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai detektor tepi RC analog (Bab 6.C) di dalam sistem sinkron penuh alih-alih detektor tepi berbasis D flip-flop yang menghasilkan pulsa terukur tepat 1 siklus clock.</p>
  </details>
  <details>
  <summary><h3>C. Pembagi frekuensi bertingkat untuk pewaktuan LED dan buzzer 1 Hz</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengimplementasikan blok prescaler digital menggunakan IC dual flip-flop kaskade untuk menurunkan clock referensi tinggi menjadi pulsa lambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi bagi-4 dari 1 IC SN74HC74 (2 D flip-flop kaskade Q1bar→D1, Q1→CLK2, Q2bar→D2)</li>
    <li>duty cycle tepat 50%</li>
    <li>perbandingan dengan IC counter khusus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Pembagi frekuensi bertingkat untuk pewaktuan LED dan buzzer 1 Hz meliputi: Pembagi bagi-4 dari 1 IC SN74HC74 (2 D flip-flop kaskade Q1bar→D1, Q1→CLK2, Q2bar→D2); duty cycle tepat 50%; perbandingan dengan IC counter khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio pembagian total pada 1 paket SN74HC74 = 2 × 2 = 4. Untuk dua paket SN74HC74 (4 D flip-flop) = 2^4 = 16. Frekuensi keluaran f_out = f_in / 2^n. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan clock input 16 Hz dari timer 555: setelah 4 tahap D flip-flop (2 IC SN74HC74), diperoleh keluaran 1 Hz bersih ber-duty cycle 50% (0,5 s HIGH, 0,5 s LOW) meskipun duty cycle timer 555 awalnya 65%. Latihan: rancang skema pin lengkap dua SN74HC74 beserta resistor LED dan kapasitor bypass.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perancangan timer 555 analog secara terperinci (merujuk cabang Elektronika Analog).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 18.B dan Bab 11.C. Dilanjutkan ke Subbab 18.D tentang register penahan data 2-bit sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan keluaran tetap simetris 50% bila kita merangkai umpan balik reset asinkron untuk pembagian ganjil seperti ÷3 tanpa rangkaian kompensasi.</p>
  </details>
  <details>
  <summary><h3>D. Register penahan data (data latch) dan buffer bus 2-bit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pasangan flip-flop dalam satu paket IC dengan clock bersama untuk menyampel dan membekukan dua bit data paralel secara serempak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sambungan clock paralel (CLK1 = CLK2 = LOAD)</li>
    <li>pin D1 dan D2 sebagai masukan paralel</li>
    <li>pin Q1 dan Q2 sebagai keluaran tersimpan</li>
    <li>perbedaan terhadap mode transparan latch</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Register penahan data (data latch) dan buffer bus 2-bit meliputi: Sambungan clock paralel (CLK1 = CLK2 = LOAD); pin D1 dan D2 sebagai masukan paralel; pin Q1 dan Q2 sebagai keluaran tersimpan. Rujukan kuantitatif dan satuan mengikuti konvensi perbedaan terhadap mode transparan latch.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat sinyal LOAD naik (tepi aktif), kedua nilai (D1, D2) disampel serentak dan terkunci pada (Q1, Q2) sepanjang sisa waktu hingga tepi naik LOAD berikutnya tiba. Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Studi kasus: menangkap status 2 sensor batas (limit switch) secara tepat ketika mesin melewati tanda indeks optik (sinyal LOAD). Buktikan bahwa getaran atau perubahan sensor setelah tepi naik LOAD tidak merusak nilai terbekukan. Latihan: perluas konsep menjadi buffer 4-bit memakai 2 IC SN74HC74.</p>
  <h4>Batas Cakupan</h4>
  <p>Rancangan register file kompleks dan bus multi-bit (74HC573/574/374) berada di cakupan rumpun register dan sistem komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 18.C. Dilanjutkan ke Subbab 18.E tentang rangkaian antarmuka deteksi urutan sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kabel LOAD ke pin CLK tiap IC secara acak tanpa memperhatikan perbedaan panjang kabel ekstrem (skew) bila frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Detektor arah putaran quadrature encoder sederhana (1×) berbasis D flip-flop</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperlihatkan aplikasi nyata D flip-flop yang cerdik: membaca arah putaran poros motor atau rotary encoder dari dua sinyal beda fasa 90 derajat (A dan B).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal quadrature A dan B (beda fasa 90°)</li>
    <li>A dihubungkan ke CLK dan B dihubungkan ke D pada 1 buah D flip-flop</li>
    <li>nilai keluaran Q menyatakan arah (CW = 1, CCW = 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Detektor arah putaran quadrature encoder sederhana (1×) berbasis D flip-flop meliputi: Sinyal quadrature A dan B (beda fasa 90°); A dihubungkan ke CLK dan B dihubungkan ke D pada 1 buah D flip-flop; nilai keluaran Q menyatakan arah (CW = 1, CCW = 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika A mendahului B sebesar 90°, pada setiap tepi naik A nilai B selalu 0 (atau 1 tergantung konvensi). Jika arah putaran berbalik sehingga B mendahului A, tepat saat A naik nilai B justru bernilai kebalikannya. Dengan demikian Q = DIR secara langsung! Rujukan: (Mano &amp; Ciletti, 2018; Texas Instruments, 2021).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Telusuri diagram gelombang: (1) CW: A naik saat B = 0 → Q terkunci 0; (2) CCW: A naik saat B = 1 → Q terkunci 1. Tambahkan debouncing/Schmitt trigger SN74HC14 pada kedua sinyal mekanis encoder agar tidak salah baca. Latihan: tunjukkan apa yang terjadi jika motor berhenti dan bergetar di dekat tepi A.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengkodean 4× quadrature penuh dan penghitung posisi 32-bit merujuk pada sistem kendali motor dan mikrokontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 18.D. Menutup Bab 18 dan mengantar ke verifikasi pengukuran &amp; praktikum penuh pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rotary encoder mekanis murah tanpa filter RC + Schmitt trigger langsung ke pin CLK/D, sehingga getaran kontak menghasilkan nilai arah yang berkedip acak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Verifikasi Pengukuran, Diagnosis Kesalahan, dan Praktikum Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum prosedur pengukuran osiloskop, tabel diagnosis gangguan praktis, serta tiga modul praktikum terstruktur yang menguji penguasaan seluruh materi buku.</p>
  <details>
  <summary><h3>A. Teknik pengukuran parameter waktu (t_pd, t_su, t_h) dengan osiloskop dual-channel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun setup pengukuran presisi menggunakan osiloskop dua kanal dan probe 10× untuk memverifikasi kinerja nyata IC di breadboard.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Probe pasif 10× terkompensasi (kapasitansi beban jauh lebih kecil ~10–15 pF dibanding probe 1×)</li>
    <li>kawat ground pendek (ground spring)</li>
    <li>pengukuran delta-t pada titik ambang 50% (CMOS) atau 1,4 V (TTL)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Teknik pengukuran parameter waktu (t_pd, t_su, t_h) dengan osiloskop dual-channel meliputi: Probe pasif 10× terkompensasi (kapasitansi beban jauh lebih kecil ~10–15 pF dibanding probe 1×); kawat ground pendek (ground spring); pengukuran delta-t pada titik ambang 50% (CMOS) atau 1,4 V (TTL).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setup t_pd: Kanal 1 pada pin CLK, Kanal 2 pada pin Q. Pasang kursor horizontal pada 50% amplitudo, kursor vertikal pada tepi CLK dan tepi Q yang bersesuaian. Selisih waktu adalah t_pd terukur (bandingkan terhadap spesifikasi max datasheet pada suhu ruang). Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh data lab SN74HC74 (VCC = 5 V, beban probe 12 pF): t_pd terukur ≈ 14 ns (lebih cepat dari 20 ns typ pada 50 pF karena beban kapasitif lebih ringan). Hitung estimasi waktu naik sinyal t_r jika bandwidth osiloskop 100 MHz (t_r_scope ≈ 0,35/100 MHz = 3,5 ns). Latihan: rangkai rumus koreksi t_r_aktual = sqrt(t_r_ukur^2 - t_r_scope^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran presisi sub-nanodetik menggunakan probe aktif diferensial di luar cakupan laboratorium elektronika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Bab 15 dan Bab 18. Dilanjutkan ke Subbab 19.B tentang tabel diagnosis kesalahan umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan probe 1× dengan kabel ground buaya panjang yang menambah kapasitansi beban &gt;100 pF dan induktansi besar sehingga menimbulkan ringing palsu dan menggelembungkan nilai t_pd.</p>
  </details>
  <details>
  <summary><h3>B. Matriks diagnosis kesalahan rangkaian flip-flop di breadboard</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan gejala kerusakan atau anomali paling sering terjadi di laboratorium beserta langkah pengecekan dan perbaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam gejala klasik: Q macet di 0/1, toggle ganda per pulsa, tidak merespon sama sekali, IC cepat panas, hasil berbeda antar-IC, dan sinyal derau tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Matriks diagnosis kesalahan rangkaian flip-flop di breadboard meliputi: Enam gejala klasik: Q macet di 0/1, toggle ganda per pulsa, tidak merespon sama sekali, IC cepat panas, hasil berbeda antar-IC, dan sinyal derau tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah isolasi sistematis: (1) ukur VCC langsung di pin daya IC (jangan hanya di rel breadboard), (2) cek tegangan pin PREbar dan CLRbar (wajib HIGH saat operasi normal), (3) cek sinyal CLK di osiloskop untuk bounce/ringing, (4) cek pin input tak terpakai, (5) konfirmasi jenis paket dan pinout (terutama SN74LS76A VCC=5, GND=13). Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skenario: mahasiswa merakit SN74LS76A sebagai pembagi ÷2 namun LED mati total dan multimeter menunjukkan VCC = 0,8 V (drop besar). Dugaan utama: catu daya terbalik atau pin VCC=16/GND=8 terpasang karena kebiasaan IC lain. Latihan: lengkapi tabel diagnosis 6 baris untuk semua gejala yang tercantum.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnosis kerusakan silikon internal (ESD latch-up permanen) hanya dideteksi melalui penggantian unit pembanding yang diketahui baik (known-good IC).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 19.A. Dilanjutkan ke Subbab 19.C mengenai Modul Praktikum 1 (SR Latch &amp; Debouncer).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti IC saat rangkaian gagal bekerja sebelum memeriksa pin PREbar/CLRbar dan kontinuitas jalur ground breadboard.</p>
  </details>
  <details>
  <summary><h3>C. Modul Praktikum 1: Konstruksi SR Latch NOR/NAND dan Uji Debouncer Sakelar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan lembar kerja eksperimen lengkap untuk menguji tabel fungsi SR latch dan membandingkan sinyal tombol mentah versus ter-debounce.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alat &amp; bahan: SN74HC00, sakelar SPDT, tombol SPST, resistor 10 kOhm (×2), 330 Ohm (×2), LED (×2), kapasitor 100 nF, osiloskop 2-kanal, catu 5 V</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Modul Praktikum 1: Konstruksi SR Latch NOR/NAND dan Uji Debouncer Sakelar meliputi: Alat &amp; bahan: SN74HC00, sakelar SPDT, tombol SPST, resistor 10 kOhm (×2), 330 Ohm (×2), LED (×2), kapasitor 100 nF, osiloskop 2-kanal, catu 5 V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 tahap: (1) rakit SbarRbar latch dari 2 gerbang NAND, (2) verifikasi 4 kombinasi input (1,1), (0,1), (1,0), dan catat perilaku terlarang (0,0), (3) hubungkan sakelar SPDT, (4) tangkap sinyal bouncing sebelum latch (CH1) dan sinyal bersih sesudah latch (CH2) dengan osiloskop mode single-shot. Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target hasil pengamatan: durasi bouncing sakelar mentah terukur pada CH1 (umumnya 0,5–8 ms) dengan beberapa pulsa bolak-balik, sementara CH2 hanya menampilkan 1 tepi bersih. Latihan laporan: hitung arus LED dan jelaskan mengapa kondisi terlarang (0,0) tidak boleh terjadi pada sakelar SPDT.</p>
  <h4>Batas Cakupan</h4>
  <p>Memastikan tegangan catu tidak melebihi 6 V untuk SN74HC00; selalu matikan catu sebelum mencabut/memasang IC.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 19.B. Dilanjutkan ke Subbab 19.D mengenai Modul Praktikum 2 (D &amp; JK Flip-Flop).</p>
  <h4>Kesalahan umum</h4>
  <p>Merekam sinyal bouncing menggunakan mode AUTO trigger alih-alih SINGLE-SHOT sehingga pulsa transien terlalu cepat untuk diamati.</p>
  </details>
  <details>
  <summary><h3>D. Modul Praktikum 2: Uji D Flip-Flop (SN74HC74), JK Flip-Flop (SN74LS76A), dan Pembagi ÷4</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi perbedaan pemicuan tepi naik vs tepi turun serta menguji fungsi PREbar/CLRbar dan pembagian frekuensi bertingkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alat &amp; bahan: SN74HC74, SN74LS76A, generator sinyal (10 Hz–1 MHz gelombang kotak 0–5 V), osiloskop 2-kanal, kapasitor 100 nF (×2), resistor 1 kOhm/10 kOhm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Modul Praktikum 2: Uji D Flip-Flop (SN74HC74), JK Flip-Flop (SN74LS76A), dan Pembagi ÷4 meliputi: Alat &amp; bahan: SN74HC74, SN74LS76A, generator sinyal (10 Hz–1 MHz gelombang kotak 0–5 V), osiloskop 2-kanal, kapasitor 100 nF (×2), resistor 1 kOhm/10 kOhm.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) rangkai pembagi ÷2 dengan SN74HC74 (Qbar→D, pin PREbar/CLRbar ke VCC), amati tepi naik CLK vs perubahan Q, (2) rangkai ÷2 dengan SN74LS76A (VCC pin 5, GND pin 13, J=K=VCC), amati tepi turun CLK vs perubahan Q, (3) kaskade kedua kanal menjadi ÷4 dan ukur t_pd tiap tahap pada frekuensi 1 MHz. Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target verifikasi: pada input 1 MHz (periode 1 us), keluaran tahap 1 adalah 500 kHz (duty cycle 50%) dan tahap 2 adalah 250 kHz. Selisih fase awal mengonfirmasi respon rising-edge (HC74) vs falling-edge (LS76A). Latihan: uji penekanan singkat pin CLRbar saat clock berjalan dan catat bahwa Q langsung turun ke 0 tanpa menunggu tepi clock.</p>
  <h4>Batas Cakupan</h4>
  <p>Saat mencampur SN74HC74 (CMOS) dengan SN74LS76A (TTL), gunakan urutan SN74HC74 menggerakkan SN74LS76A (aman tegangan!), bukan sebaliknya tanpa pull-up.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 19.C. Dilanjutkan ke Subbab 19.E mengenai Modul Praktikum 3 (Uji Batas &amp; Penutup).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran SN74LS76A langsung ke input SN74HC74 saat sinyal 5 V tanpa resistor pull-up, yang dapat memicu ketidakstabilan ambang tegangan V_IH.</p>
  </details>
  <details>
  <summary><h3>E. Modul Praktikum 3: Pengujian Power-On Reset, T-Flip-Flop Toggle, dan Evaluasi Akhir</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengintegrasikan debouncer, Schmitt trigger, reset RC, dan flip-flop menjadi satu sistem tombol kendali lampu 1-bit yang andal dan teruji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alat &amp; bahan: SN74HC00, SN74HC14, SN74HC74, R=10 kOhm, C=1 uF, sakelar SPDT, LED+330 Ohm, catu 5 V</li>
    <li>daftar pustaka primer rujukan penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah dan notasi inti pada Modul Praktikum 3: Pengujian Power-On Reset, T-Flip-Flop Toggle, dan Evaluasi Akhir meliputi: Alat &amp; bahan: SN74HC00, SN74HC14, SN74HC74, R=10 kOhm, C=1 uF, sakelar SPDT, LED+330 Ohm, catu 5 V; daftar pustaka primer rujukan penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur integrasi: (1) rangkai Power-On Reset RC (tau = 10 ms) → Schmitt trigger SN74HC14 → pin CLRbar, (2) rangkai debouncer SPDT → pin CLK, (3) konfigurasi D = Qbar pada SN74HC74 untuk aksi toggle, (4) uji menyalakan/mematikan daya 10 kali berturut-turut untuk memverifikasi Q selalu mulai di 0, (5) tekan tombol 20 kali dan verifikasi status LED berganti tepat 20 kali tanpa gagal. Rujukan: (Texas Instruments, 1988; Texas Instruments, 2021; Nexperia, 2024).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rubrik keberhasilan: 10/10 start-up selalu Q=0, 20/20 penekanan tombol tepat toggle 1 kali, dan konsumsi arus diam terukur di bawah 1 mA (dengan LED mati). Daftar pustaka kunci yang digunakan lintas buku: Mano &amp; Ciletti (2018) Digital Design (6th ed., Pearson); Harris &amp; Harris (2007) Digital Design and Computer Architecture (Elsevier); Texas Instruments SN74HC74 (SCLS094F, 2021), SN74HCT74 (SCLS169G, 2022), SN74LS74A (SDLS119, 1988), SN74LS76A (SDLS121, 1988); Nexperia 74HC74/74HCT74 (Rev. 9, 2024); IEEE Std 91/91a-1984.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 28. Materi lanjutan (metastability, synchronizer CDC, counter sinkron penuh, dan FSM berbasis HDL) dialihkan ke buku selanjutnya dan rumpun Desain IC Digital, VLSI, dan FPGA.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: Subbab 19.D. Menandai penyelesaian penuh Blueprint Buku 28: Flip-Flop: SR, JK, dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji siklus penyalaan daya berulang (power-cycle test) sehingga mengira rangkaian sudah stabil hanya karena kebetulan menyala di keadaan 0 pada percobaan pertama.</p>
  </details>
</details>

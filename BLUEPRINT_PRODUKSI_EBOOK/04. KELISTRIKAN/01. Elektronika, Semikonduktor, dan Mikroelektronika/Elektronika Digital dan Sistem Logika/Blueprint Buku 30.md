<h1>Multiplexer dan Demultiplexer: Data Selection</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Multiplexer (MUX) 2:1 hingga 16:1; demultiplexer (DEMUX) 1:2 hingga 1:16 dan kaitannya dengan dekoder; perutean data (<em>data routing</em>) jalur tunggal dan bus multi-bit; generator fungsi kombinasional berbasis MUX (ekspansi Shannon dan <em>variable-entered mapping</em>); serta arsitektur pohon (<em>tree structure</em>) bertingkat. <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas <em>switch matrix</em> (kandidat buku baru yang belum dialokasikan), tidak mengulang sistem bilangan (Buku 25), tidak membahas ulang aljabar Boolean dan universalitas gerbang dasar (Buku 26), tidak menguraikan algoritma tabulasi Quine-McCluskey (Buku 27), dan tidak membahas rancangan internal flip-flop maupun register sekuensial (Buku 28).</p>
<p><strong>Rujukan Utama:</strong> Mano, M. M., &amp; Ciletti, M. D. (2018), <em>Digital Design</em> (6th ed., ISBN 978-0-13-454989-7, Pearson); Roth, C. H., Jr., &amp; Kinney, L. L. (2014), <em>Fundamentals of Logic Design</em> (7th ed., ISBN 978-1-133-62847-7, Cengage Learning); Floyd, T. L. (2015), <em>Digital Fundamentals</em> (11th ed., ISBN 978-0-13-273796-8, Pearson); Harris, S., &amp; Harris, D. (2021), <em>Digital Design and Computer Architecture, RISC-V Edition</em> (ISBN 978-0-12-820064-3, Morgan Kaufmann); Texas Instruments <em>SN74LS151</em> (8-Input Multiplexer, Rev. 6); Texas Instruments <em>SN74LS153</em> (Dual 4-Line to 1-Line Data Selectors/Multiplexers); Texas Instruments <em>SN74LS157</em> (Quad 2-Input Multiplexer); Texas Instruments <em>SN74LS139</em> (Dual 1-of-4 Decoder/Demultiplexer); Texas Instruments <em>SN74LS138</em> (3-Line to 8-Line Decoders/Demultiplexers).</p>

<details>
<summary><h2>Bab 1: Konsep Dasar Seleksi Data dan Peran MUX/DEMUX</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi dasar pemilih data (multiplexer) dan penyebar data (demultiplexer) dalam sistem digital kombinasional beserta batasan cakupannya terhadap switch matrix dan rangkaian sekuensial.</p>

  <details>
  <summary><h3>A. Prinsip banyak-ke-satu dan satu-ke-banyak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan fungsional antara multiplexer (banyak masukan ke satu keluaran) dan demultiplexer (satu masukan ke banyak keluaran).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan fungsional antara multiplexer (banyak masukan ke satu keluaran) dan demultiplexer (satu masukan ke banyak keluaran).</p>
  <h4>Poin bahasan</h4>
  <p>Analogi sakelar putar satu kutub banyak posisi (SPnT); arah aliran sinyal data; peran jalur kendali selektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MUX <code>n:1</code> memiliki <code>n</code> masukan data (<code>D_0..D_{n-1}</code>), <code>k</code> jalur selektor (<code>S_0..S_{k-1}</code>), dan 1 keluaran <code>Y</code>. DEMUX <code>1:n</code> memiliki 1 masukan data <code>D</code>, <code>k</code> selektor, dan <code>n</code> keluaran <code>Y_0..Y_{n-1}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan jumlah masukan dan lebar alamat selektor: <code>n = 2^k</code> sehingga <code>k = ceil(log_2(n))</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 1 dari 8 kanal sensor suhu membutuhkan MUX <code>8:1</code> dengan <code>k = log_2(8) = 3</code> pin selektor (<code>S_2, S_1, S_0</code>). Latihan: Tentukan jumlah pin selektor minimum untuk MUX <code>12:1</code> dan jelaskan mengapa 4 alamat tidak terpakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada pemilihan sinyal digital biner kombinasional; tidak membahas multiplexing frekuensi (FDM) atau switch matrix crossbar. Sumber: Mano &amp; Ciletti (2018), Bab 4.11; Floyd (2015), Bab 6.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan prasyarat Buku 25, Buku 26, dan Buku 27; mengarah ke Bab 1.B (Pemetaan biner jalur selektor ke indeks kanal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah jalur data dengan jumlah jalur selektor atau menganggap MUX dapat mengalirkan dua sinyal data berbeda secara simultan pada satu keluaran.</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan biner jalur selektor ke indeks kanal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kombinasi biner pada jalur selektor ke nomor kanal masukan atau keluaran secara konsisten (MSB hingga LSB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan kombinasi biner pada jalur selektor ke nomor kanal masukan atau keluaran secara konsisten (MSB hingga LSB).</p>
  <h4>Poin bahasan</h4>
  <p>Urutan bobot biner selektor; tabel fungsi ringkas berbasis simbol <code>D_i</code>; konvensi indeks nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor alamat selektor <code>S = (S_{k-1} ... S_1 S_0)_2</code> menghasilkan indeks desimal <code>i = sum_{j=0}^{k-1} S_j * 2^j</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemetaan: pada MUX, <code>Y = D_i</code>; pada DEMUX aktif-tinggi, <code>Y_i = D</code> dan <code>Y_m = 0</code> untuk semua <code>m != i</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>S_2 S_1 S_0 = 101_2</code>, nilai desimal <code>i = 4 + 0 + 1 = 5</code> sehingga MUX memilih <code>D_5</code>. Latihan: Tulis indeks kanal untuk <code>S = 0110_2</code> pada MUX <code>16:1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi pengkodean biner alami tanpa Gray code atau one-hot. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.A (Prinsip banyak-ke-satu dan satu-ke-banyak); mengarah ke Bab 1.C (Fungsi pin Enable (Strobe) aktif-tinggi dan aktif-rendah).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi MSB (<code>S_{k-1}</code>) dan LSB (<code>S_0</code>) saat menyambungkan bus alamat sehingga urutan kanal terbalik.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi pin Enable (Strobe) aktif-tinggi dan aktif-rendah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh pin <code>E</code> atau <code>G'</code> terhadap keadaan keluaran saat modul tidak dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh pin <code>E</code> atau <code>G'</code> terhadap keadaan keluaran saat modul tidak dipilih.</p>
  <h4>Poin bahasan</h4>
  <p>Pin enable sebagai sakelar master; simbol gelembung (bubble) untuk aktif-rendah; keluaran paksa saat nonaktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>E</code> menandakan enable aktif-tinggi; <code>E'</code> (atau <code>G'</code> pada datasheet TI) menandakan enable aktif-rendah (<em>active-LOW</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk enable aktif-rendah: <code>Y = E' * sum(m_i(S) * D_i)</code>. Jika <code>E' = 1</code>, maka <code>Y = 0</code> untuk keluaran sejati dan <code>Y' = 1</code> untuk keluaran komplemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IC <code>SN74LS151</code>, jika pin 7 (<code>E'</code>) diberi logika 1 (HIGH), maka keluaran <code>Z = 0</code> dan <code>Z' = 1</code> terlepas dari nilai <code>D_0..D_7</code>. Latihan: Tentukan keluaran jika <code>E' = 0</code> dan <code>S = 010_2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas enable logika dua keadaan (0/1); keluaran tiga keadaan (tri-state <code>Hi-Z</code>) hanya disinggung sebagai catatan perbandingan. Sumber: Texas Instruments SN74LS151 (Rev. 6), Functional Description.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.B (Pemetaan biner jalur selektor ke indeks kanal); mengarah ke Bab 1.D (Simbol logika standar IEEE/ANSI dan representasi blok).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin enable aktif-rendah mengambang (floating) pada IC TTL sehingga terbaca sebagai HIGH dan melumpuhkan seluruh jalur data.</p>
  </details>

  <details>
  <summary><h3>D. Simbol logika standar IEEE/ANSI dan representasi blok</h3></summary>
  <p><strong>Catatan:</strong> Membaca dan menggambar simbol blok MUX dan DEMUX secara tepat pada skema rangkaian digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan menggambar simbol blok MUX dan DEMUX secara tepat pada skema rangkaian digital.</p>
  <h4>Poin bahasan</h4>
  <p>Simbol trapesium umum MUX/DEMUX; penandaan bobot <code>0..n-1</code>; notasi ketergantungan IEEE Std 91.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisi lebar trapesium menampung banyak sinyal data (masukan pada MUX, keluaran pada DEMUX); sisi sempit menampung 1 sinyal tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi skema: pastikan setiap pin memiliki label arah sinyal, polaritas enable, dan urutan bit selektor <code>S_0..S_{k-1}</code> yang tidak ambigu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada blok <code>MUX 4:1</code> dengan selektor di sisi bawah, sisi kiri memuat <code>I_0..I_3</code> dan sisi kanan memuat <code>Y</code>. Latihan: Gambarkan sketsa blok <code>DEMUX 1:8</code> lengkap dengan label polaritas aktif-rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada skema tingkat blok dan logika fungsional, bukan tata letak fisik PCB atau footprint DIP/SOIC. Sumber: Floyd (2015), Bab 6.8 dan 6.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.C (Fungsi pin Enable (Strobe) aktif-tinggi dan aktif-rendah); mengarah ke Bab 1.E (Klasifikasi cakupan: MUX/DEMUX vs switch matrix).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar arah trapesium terbalik sehingga pembaca skema mengira DEMUX sedang menggabungkan sinyal.</p>
  </details>

  <details>
  <summary><h3>E. Klasifikasi cakupan: MUX/DEMUX vs switch matrix</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perutean banyak-ke-satu/satu-ke-banyak terhadap arsitektur switch matrix banyak-ke-banyak yang berada di luar cakupan buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan perutean banyak-ke-satu/satu-ke-banyak terhadap arsitektur switch matrix banyak-ke-banyak yang berada di luar cakupan buku.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan jumlah koneksi simultan; biaya perangkat keras <code>O(n)</code> vs <code>O(n*m)</code>; pemetaan batas buku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Switch matrix <code>n x m</code> memungkinkan pemetaan simultan dari banyak masukan ke banyak keluaran secara independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist batas: jika kebutuhan sistem menuntut 2 jalur masukan berbeda aktif ke 2 keluaran berbeda secara serentak tanpa duplikasi blok, gunakan dua MUX independen atau eskalasi ke kajian switch matrix.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengirim sinyal audio mikrofon ke 1 dari 4 speaker cukup dengan DEMUX <code>1:4</code>; menghubungkan 4 mikrofon ke 4 speaker secara bebas bersamaan memerlukan switch matrix <code>4x4</code>. Latihan: Klasifikasikan 3 skenario perutean industri ke kategori MUX, DEMUX, atau switch matrix.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menetapkan batas cakupan buku; perancangan switch matrix tidak dibahas karena dialokasikan ke kandidat buku terpisah. Sumber: Harris &amp; Harris (2021), Bab 2.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.D (Simbol logika standar IEEE/ANSI dan representasi blok); mengarah ke Bab 2.A (Persamaan Boolean dan tabel kebenaran MUX 2:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa satu IC MUX/DEMUX tunggal untuk menangani komunikasi dua arah penuh secara serentak pada kanal berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Multiplexer 2:1 (Struktur Gerbang, Persamaan, dan Timing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah blok bangunan terkecil seleksi data yaitu MUX 2:1 dari tingkat gerbang dasar hingga representasi Boolean ringkas.</p>

  <details>
  <summary><h3>A. Persamaan Boolean dan tabel kebenaran MUX 2:1</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan SOP kanonik dan tabel kebenaran 8 baris untuk MUX 2:1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan SOP kanonik dan tabel kebenaran 8 baris untuk MUX 2:1.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga variabel masukan (<code>S, D_0, D_1</code>); penyederhanaan tabel menjadi bentuk ringkas 2 baris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>S</code> adalah pin selektor tunggal; <code>D_0</code> dan <code>D_1</code> adalah masukan data; <code>Y</code> adalah keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>Y = S' * D_0 + S * D_1</code>. Jika <code>S = 0</code> maka <code>Y = D_0</code>; jika <code>S = 1</code> maka <code>Y = D_1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi <code>Y</code> saat <code>S=1, D_0=0, D_1=1</code> menghasilkan <code>Y = 0*0 + 1*1 = 1</code>. Latihan: Susun tabel kebenaran 8 baris lengkap dan buktikan kesamaan dengan tabel ringkas 2 baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas MUX 2:1 biner satu bit; perluasan multi-bit dibahas pada Bab 6. Sumber: Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.E (Klasifikasi cakupan: MUX/DEMUX vs switch matrix); mengarah ke Bab 2.B (Implementasi dua tingkat AND-OR dan NAND-NAND).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan <code>Y = S*D_0 + S'*D_1</code> yang menukar fungsi kanal 0 dan kanal 1.</p>
  </details>

  <details>
  <summary><h3>B. Implementasi dua tingkat AND-OR dan NAND-NAND</h3></summary>
  <p><strong>Catatan:</strong> Mewujudkan rangkaian MUX 2:1 menggunakan gerbang AND-OR standar dan versi universal NAND-NAND.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mewujudkan rangkaian MUX 2:1 menggunakan gerbang AND-OR standar dan versi universal NAND-NAND.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi De Morgan untuk menghilangkan gerbang AND/OR; jumlah total gerbang termasuk inverter selektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Implementasi AND-OR memerlukan 1 inverter (NOT), 2 gerbang AND 2-masukan, dan 1 gerbang OR 2-masukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi NAND-NAND: <code>Y = ((S'*D_0)' * (S*D_1)')'</code> menggunakan 4 gerbang NAND 2-masukan (termasuk 1 NAND terhubung sebagai inverter untuk <code>S'</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu paket IC <code>SN74LS00</code> (4 gerbang NAND) tepat cukup untuk membangun 1 buah MUX 2:1 penuh tanpa IC tambahan. Latihan: Verifikasi keluaran rangkaian NAND-NAND untuk kombinasi <code>S=0, D_0=1, D_1=0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada topologi dua tingkat standar; optimasi CMOS transmission gate dibahas pada subbab 2.C. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.A (Persamaan Boolean dan tabel kebenaran MUX 2:1); mengarah ke Bab 2.C (Konstruksi MUX 2:1 berbasis transmission gate CMOS).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan inverter pada jalur <code>S</code> atau salah menghitung jumlah gerbang dalam satu paket IC 14-pin.</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi MUX 2:1 berbasis transmission gate CMOS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gerbang transmisi CMOS mengimplementasikan MUX 2:1 dengan jumlah transistor lebih sedikit dibanding gerbang logika statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana gerbang transmisi CMOS mengimplementasikan MUX 2:1 dengan jumlah transistor lebih sedikit dibanding gerbang logika statis.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan transistor NMOS dan PMOS paralel; sakelar dua arah bermuatan rendah; tegangan ambang penuh tanpa rugi <code>V_th</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transmission gate (TG) menghubungkan node masukan dan keluaran ketika sinyal kontrol <code>C=1</code> dan <code>C'=0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua buah TG dikendalikan berlawanan oleh <code>S</code> dan <code>S'</code> dengan keluaran diikat bersama ke node <code>Y</code>. Total: 4 transistor TG + 2 transistor inverter = 6 transistor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dibandingkan implementasi CMOS AND-OR statis (12+ transistor), MUX 2:1 berbasis TG memangkas hampir setengah jumlah transistor. Latihan: Jelaskan mengapa kedua TG tidak boleh aktif bersamaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis tingkat konsep sakelar; tidak melakukan simulasi SPICE arus bocor maupun kapasitansi parasitik. Sumber: Harris &amp; Harris (2021), Bab 1.7 dan 2.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.B (Implementasi dua tingkat AND-OR dan NAND-NAND); mengarah ke Bab 2.D (Jalur kritis propagasi pada MUX 2:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kedua sinyal kontrol TG ke sinyal <code>S</code> yang sama tanpa inverter sehingga terjadi hubung singkat logika (contention).</p>
  </details>

  <details>
  <summary><h3>D. Jalur kritis propagasi pada MUX 2:1</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tunda propagasi maksimum dari masukan data maupun selektor menuju keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tunda propagasi maksimum dari masukan data maupun selektor menuju keluaran.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan jalur <code>D_0/D_1 -> Y</code> (2 gerbang) dan jalur <code>S -> Y</code> (3 gerbang melalui inverter).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>t_{pd(D->Y)}</code> adalah tunda dari perubahan data ke keluaran; <code>t_{pd(S->Y)}</code> adalah tunda dari perubahan selektor ke keluaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model penjumlahan gerbang: <code>t_{pd(D1->Y)} = t_{AND} + t_{OR}</code>; <code>t_{pd(S->Y)} = t_{NOT} + t_{AND} + t_{OR}</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>t_{NOT}=5 ns</code>, <code>t_{AND}=8 ns</code>, dan <code>t_{OR}=7 ns</code>, maka <code>t_{pd(D->Y)}=15 ns</code> sedangkan <code>t_{pd(S->Y)}=20 ns</code>. Latihan: Hitung jalur kritis untuk implementasi NAND-NAND jika <code>t_{NAND}=6 ns</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan penjumlahan waktu tunda statis tingkat gerbang; analisis glitch dan static hazard dikecualikan dari buku ini. Sumber: Mano &amp; Ciletti (2018), Bab 4.11; Harris &amp; Harris (2021), Bab 2.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.C (Konstruksi MUX 2:1 berbasis transmission gate CMOS); mengarah ke Bab 2.E (Pemakaian MUX 2:1 sebagai gerbang logika dasar).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan semua jalur masukan MUX 2:1 memiliki waktu tunda propagasi yang identik.</p>
  </details>

  <details>
  <summary><h3>E. Pemakaian MUX 2:1 sebagai gerbang logika dasar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu MUX 2:1 dapat mewujudkan fungsi NOT, AND, OR, dan XOR dengan penyambungan masukan data yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa satu MUX 2:1 dapat mewujudkan fungsi NOT, AND, OR, dan XOR dengan penyambungan masukan data yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan input konstan <code>0</code>, <code>1</code>, dan variabel <code>B</code> ke <code>D_0, D_1</code>; fleksibilitas konfigurasi ulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <code>S = A</code>, keluaran <code>Y = A'*D_0 + A*D_1</code> menjadi fungsi 2 variabel berdasarkan pemilihan <code>D_0</code> dan <code>D_1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel konfigurasi: AND (<code>D_0=0, D_1=B</code>), OR (<code>D_0=B, D_1=1</code>), NOT (<code>D_0=1, D_1=0</code>), XOR (<code>D_0=B, D_1=B'</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasukkan <code>A</code> ke <code>S</code>, <code>B</code> ke <code>D_0</code>, dan <code>B'</code> ke <code>D_1</code> menghasilkan <code>Y = A'B + AB' = A xor B</code>. Latihan: Tentukan pasangan <code>(D_0, D_1)</code> untuk menghasilkan fungsi NOR dan NAND.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup fungsi 1 hingga 2 variabel; perancangan umum n-variabel dibahas pada Bab 11 dan 12. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.D (Jalur kritis propagasi pada MUX 2:1); mengarah ke Bab 3.A (Persamaan kanonik dan minterm selektor MUX 4:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai tetap terbalik sehingga fungsi AND berubah menjadi <code>A'B</code>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Multiplexer 4:1 dan Pemetaan Alamat Selektor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep MUX 2:1 menjadi MUX 4:1, menguraikan struktur AND-OR 4-suku, serta membandingkannya dengan susunan bertingkat tiga buah MUX 2:1.</p>

  <details>
  <summary><h3>A. Persamaan kanonik dan minterm selektor MUX 4:1</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan persamaan Boolean MUX 4:1 sebagai penjumlahan empat hasil kali antara minterm selektor dan masukan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan persamaan Boolean MUX 4:1 sebagai penjumlahan empat hasil kali antara minterm selektor dan masukan data.</p>
  <h4>Poin bahasan</h4>
  <p>Empat kanal <code>D_0..D_3</code>; dua jalur selektor <code>S_1, S_0</code>; sifat saling lepas (mutually exclusive) minterm selektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>m_0 = S_1'S_0'</code>, <code>m_1 = S_1'S_0</code>, <code>m_2 = S_1 S_0'</code>, dan <code>m_3 = S_1 S_0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>Y = S_1'S_0'D_0 + S_1'S_0D_1 + S_1S_0'D_2 + S_1S_0D_3</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat <code>S_1=1, S_0=0</code>, hanya <code>m_2 = 1</code> sehingga <code>Y = D_2</code>. Latihan: Tulis persamaan lengkap apabila ditambahkan pin enable aktif-rendah <code>E'</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk MUX 4:1 saluran tunggal 1-bit tanpa keluaran komplemen. Sumber: Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.E (Pemakaian MUX 2:1 sebagai gerbang logika dasar); mengarah ke Bab 3.B (Implementasi dua tingkat dengan dekoder internal 2:4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa melengkapi seluruh suku minterm dengan dua variabel selektor sehingga dua masukan data aktif bersamaan.</p>
  </details>

  <details>
  <summary><h3>B. Implementasi dua tingkat dengan dekoder internal 2:4</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur internal MUX 4:1 sebagai gabungan dekoder alamat 2:4 dan jaringan AND-OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan struktur internal MUX 4:1 sebagai gabungan dekoder alamat 2:4 dan jaringan AND-OR.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan blok pengkode alamat dan gerbang gerbang data; perbandingan dengan gerbang AND 3-masukan langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekoder 2:4 membangkitkan empat jalur pemilihan <code>m_0..m_3</code> yang masing-masing di-AND-kan dengan <code>D_i</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluaran akhir <code>Y = sum_{i=0}^{3} (m_i * D_i)</code> memakai 4 gerbang AND 2-masukan dan 1 gerbang OR 4-masukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dekoder internal memudahkan penambahan satu pin enable global <code>E'</code> ke keempat jalur minterm sekaligus. Latihan: Hitung jumlah total input gerbang (gate input cost) kedua pendekatan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak silikon CMOS tingkat transistor. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.A (Persamaan kanonik dan minterm selektor MUX 4:1); mengarah ke Bab 3.C (Konstruksi MUX 4:1 dari tiga buah MUX 2:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan beban fan-out jalur <code>S_1</code> dan <code>S_0</code> saat menyambungkannya ke 4 gerbang AND sekaligus.</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi MUX 4:1 dari tiga buah MUX 2:1</h3></summary>
  <p><strong>Catatan:</strong> Membangun MUX 4:1 secara modular menggunakan dua MUX 2:1 tahap pertama dan satu MUX 2:1 tahap kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun MUX 4:1 secara modular menggunakan dua MUX 2:1 tahap pertama dan satu MUX 2:1 tahap kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan prinsip dekomposisi hirarkis; alokasi bit selektor LSB di tahap 1 dan MSB di tahap 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap 1 menggunakan <code>S_0</code> untuk memilih antara <code>(D_0, D_1)</code> dan <code>(D_2, D_3)</code>; tahap 2 menggunakan <code>S_1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>Y = S_1'*(S_0'D_0 + S_0D_1) + S_1*(S_0'D_2 + S_0D_3)</code>, identik dengan persamaan kanonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila <code>S_1=0, S_0=1</code>, MUX atas memilih <code>D_1</code> dan MUX tahap 2 meneruskannya ke <code>Y</code>. Latihan: Buktikan bahwa menukar <code>S_1</code> ke tahap 1 dan <code>S_0</code> ke tahap 2 tetap sah jika pasangan masukan ditata ulang menjadi <code>(D_0, D_2)</code> dan <code>(D_1, D_3)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan pengantar langsung menuju arsitektur pohon umum pada Bab 9. Sumber: Harris &amp; Harris (2021), Bab 2.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.B (Implementasi dua tingkat dengan dekoder internal 2:4); mengarah ke Bab 3.D (Perbandingan tunda propagasi: datar vs bertingkat).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan <code>S_0</code> pada kedua tahap secara keliru sehingga kanal <code>D_1</code> dan <code>D_2</code> tidak pernah terjangkau.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan tunda propagasi: datar vs bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off jumlah gerbang, kipas-masuk (fan-in), dan tunda propagasi antara MUX 4:1 datar dan bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan trade-off jumlah gerbang, kipas-masuk (fan-in), dan tunda propagasi antara MUX 4:1 datar dan bertingkat.</p>
  <h4>Poin bahasan</h4>
  <p>Kipas-masuk gerbang OR 4-masukan vs OR 2-masukan; tunda total dua tingkat vs empat tingkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi datar memiliki lebih sedikit tingkat logika namun membutuhkan gerbang ber-fan-in lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda datar = <code>t_{AND3} + t_{OR4}</code> (+ <code>t_{NOT}</code> untuk selektor). Tunda bertingkat = <code>2 * t_{MUX2:1}</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>t_{AND3}=9 ns</code>, <code>t_{OR4}=10 ns</code> (datar: 19 ns) dan satu <code>MUX 2:1</code> bernilai 14 ns (bertingkat: 28 ns), maka topologi datar 9 ns lebih cepat untuk jalur data. Latihan: Evaluasi perbandingan pada batas kipas-masuk maksimum 2 input.</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter tunda diasumsikan tipikal untuk ilustrasi perhitungan perbandingan. Sumber: Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.C (Konstruksi MUX 4:1 dari tiga buah MUX 2:1); mengarah ke Bab 3.E (Tabel kebenaran terkompresi dan uji fungsi cepat).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa jumlah gerbang yang lebih sederhana selalu menghasilkan tunda propagasi yang lebih singkat.</p>
  </details>

  <details>
  <summary><h3>E. Tabel kebenaran terkompresi dan uji fungsi cepat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel uji ringkas untuk memverifikasi seluruh jalur data MUX 4:1 tanpa harus menguji <code>2^6 = 64</code> baris penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel uji ringkas untuk memverifikasi seluruh jalur data MUX 4:1 tanpa harus menguji <code>2^6 = 64</code> baris penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Pola uji walking-1 dan walking-0 pada jalur data; verifikasi isolasi antar-kanal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isolasi kanal teruji bila perubahan data pada kanal non-aktif <code>D_j (j != i)</code> tidak mengubah <code>Y</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji 8 vektor minimum: untuk setiap alamat <code>i in {0,1,2,3}</code>, uji (a) <code>D_i = 1</code> dengan semua <code>D_{j!=i} = 0</code> (harus <code>Y=1</code>), dan (b) <code>D_i = 0</code> dengan semua <code>D_{j!=i} = 1</code> (harus <code>Y=0</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>i = 2</code> (<code>S_1S_0 = 10</code>), vektor <code>D_3D_2D_1D_0 = 0100</code> wajib menghasilkan <code>Y=1</code> dan <code>1011</code> wajib menghasilkan <code>Y=0</code>. Latihan: Lengkapi tabel 8 vektor untuk seluruh 4 alamat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian fungsional logika statis; verifikasi timing dinamik diuraikan pada Bab 17. Sumber: Floyd (2015), Bab 6.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.D (Perbandingan tunda propagasi: datar vs bertingkat); mengarah ke Bab 4.A (Arsitektur dan pemetaan pin IC SN74LS151).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya kondisi semua kanal 1 atau semua kanal 0 sehingga kegagalan pengalamatan selektor tidak terdeteksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Multiplexer 8:1 dan Studi Kasus IC SN74LS151</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan teori MUX 8:1 dengan spesifikasi kelistrikan dan fungsional IC komersial Texas Instruments SN74LS151 (kemasan 16-pin DIP/SOIC).</p>

  <details>
  <summary><h3>A. Arsitektur dan pemetaan pin IC SN74LS151</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi fungsi seluruh 16 pin IC <code>SN74LS151</code> beserta polaritas keluaran sejati dan komplemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi fungsi seluruh 16 pin IC <code>SN74LS151</code> beserta polaritas keluaran sejati dan komplemen.</p>
  <h4>Poin bahasan</h4>
  <p>8 masukan data <code>I_0..I_7</code>; 3 selektor <code>S_0..S_2</code>; enable aktif-rendah <code>E'</code>; keluaran <code>Z</code> dan <code>Z'</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemasan 16-pin DIP/SOIC: <code>VCC = pin 16</code>, <code>GND = pin 8</code>, <code>E' = pin 7</code>, <code>Z = pin 5</code>, <code>Z' = pin 6</code>, <code>S_0..S_2 = pin 11, 10, 9</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan datasheet: <code>Z = E' * sum_{i=0}^{7} (m_i(S_2,S_1,S_0) * I_i)</code> dan <code>Z' = (Z)'</code> (aktif komplemen saat enable rendah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila <code>E'=0</code>, <code>S_2S_1S_0 = 110_2</code>, dan <code>I_6 = 1</code>, maka <code>Z = 1</code> (pin 5) dan <code>Z' = 0</code> (pin 6). Latihan: Sebutkan nomor pin data <code>I_0..I_7</code> pada diagram koneksi DIP-16 SN74LS151.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada revisi dokumen SN74LS151/D (1999) dan datasheet TI; variasi seri CMOS <code>74HC151</code> memiliki perbedaan level tegangan. Sumber: Texas Instruments / ON Semiconductor SN74LS151/D (Rev. 6), Connection Diagram.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.E (Tabel kebenaran terkompresi dan uji fungsi cepat); mengarah ke Bab 4.B (Rentang catu daya dan batas operasi dijamin).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara pin keluaran <code>Z</code> (pin 5) dan komplemennya <code>Z'</code> (pin 6) saat merakit pada breadboard.</p>
  </details>

  <details>
  <summary><h3>B. Rentang catu daya dan batas operasi dijamin</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas tegangan catu daya <code>V_CC</code> dan suhu kerja aman untuk keluarga komersial <code>SN74LS151</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas tegangan catu daya <code>V_CC</code> dan suhu kerja aman untuk keluarga komersial <code>SN74LS151</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Tegangan nominal 5 V; toleransi plus/minus 5%; rentang suhu komersial 0 sampai 70 derajat Celsius.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>V_CC</code>: min <code>4,75 V</code>, typ <code>5,0 V</code>, max <code>5,25 V</code>. <code>T_A</code>: <code>0</code> sampai <code>70 °C</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi catu: pastikan regulator 5 V tetap dalam selang <code>[4,75 V; 5,25 V]</code> pada arus beban puncak agar margin derau logika terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Catu daya yang turun ke <code>4,4 V</code> keluar dari spesifikasi operasi terjamin SN74LS151 dan berisiko menurunkan tegangan keluaran HIGH di bawah 2,7 V. Latihan: Hitung toleransi persen deviasi tegangan antara 5,0 V dan 4,75 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus seri komersial 74LS; seri militer 54LS memiliki rentang suhu dan tegangan berbeda. Sumber: Texas Instruments SN74LS151/D (Rev. 6), Guaranteed Operating Ranges.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.A (Arsitektur dan pemetaan pin IC SN74LS151); mengarah ke Bab 4.C (Parameter arus keluaran I_OH, I_OL, dan fan-out TTL).</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi catu 3,3 V atau 6 V langsung ke IC 5 V TTL tanpa penyesuaian level tegangan.</p>
  </details>

  <details>
  <summary><h3>C. Parameter arus keluaran I_OH, I_OL, dan fan-out TTL</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah beban masukan TTL maksimum yang aman dihubungkan ke keluaran <code>Z</code> atau <code>Z'</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah beban masukan TTL maksimum yang aman dihubungkan ke keluaran <code>Z</code> atau <code>Z'</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Beban unit (Unit Load) LS-TTL; kemampuan <em>sourcing</em> (HIGH) vs <em>sinking</em> (LOW); tegangan <code>V_OH</code> dan <code>V_OL</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>I_OH = -0,4 mA</code> (HIGH, <code>V_OH min = 2,7 V</code>); <code>I_OL = 8,0 mA</code> (LOW, <code>V_OL max = 0,5 V</code>). Satu U.L. standar = <code>40 uA</code> HIGH / <code>1,6 mA</code> LOW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>Fan-out = min(I_OH / I_IH(beban), I_OL / I_IL(beban))</code>. Untuk beban SN74LS sejenis (<code>0,5 U.L.</code> / <code>0,25 U.L.</code>), faktor dorong LOW komersial = <code>5 U.L.</code> standar (= 20 input LS).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika keluaran <code>Z</code> menggerakkan 10 input SN74LS151 lain (masing-masing <code>I_IL = -0,4 mA</code>), arus sink total = <code>4,0 mA</code> &lt;= <code>8,0 mA</code> sehingga aman. Latihan: Hitung batas maksimum input SN74LS yang dapat didorong oleh pin <code>Z</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk kondisi DC tunak; efek kapasitansi beban frekuensi tinggi tidak dihitung di sini. Sumber: Texas Instruments SN74LS151/D (Rev. 6), DC Characteristics &amp; Loading.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.B (Rentang catu daya dan batas operasi dijamin); mengarah ke Bab 4.D (Penerapan keluaran komplemen Z dan Z&#x27; untuk antarmuka aktif-rendah).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan LED berarus 20 mA langsung ke keluaran <code>Z</code> tanpa transistor penyangga sehingga melampaui batas <code>I_OL = 8,0 mA</code>.</p>
  </details>

  <details>
  <summary><h3>D. Penerapan keluaran komplemen Z dan Z&#x27; untuk antarmuka aktif-rendah</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan keluaran ganda <code>Z</code> dan <code>Z'</code> untuk menghemat gerbang inverter eksternal pada rangkaian lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan keluaran ganda <code>Z</code> dan <code>Z'</code> untuk menghemat gerbang inverter eksternal pada rangkaian lanjutan.</p>
  <h4>Poin bahasan</h4>
  <p>Eliminasi inverter eksternal; penggerak langsung pin enable aktif-rendah IC lain; kesetaraan logika fungsi terbalik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika <code>E' = 0</code>, <code>Z'</code> adalah negasi murni dari data terpilih; ketika <code>E' = 1</code>, <code>Z = 0</code> dan <code>Z' = 1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sambungan langsung: jika tahap berikutnya membutuhkan enable aktif-rendah ketika kondisi MUX terpenuhi, hubungkan pin <code>Z'</code> langsung ke <code>E'_next</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam pengawasan alarm suhu aktif-rendah, <code>Z'</code> langsung menyalakan indikator tanpa IC 74LS04 tambahan. Latihan: Tunjukkan kondisi keluaran <code>Z</code> dan <code>Z'</code> ketika sistem dinonaktifkan oleh <code>E' = 1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan bahwa saat <code>E' = 1</code>, keluaran <code>Z'</code> tetap HIGH sehingga aman mengunci beban aktif-rendah agar mati. Sumber: Texas Instruments SN74LS151/D (Rev. 6), Functional Description.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.C (Parameter arus keluaran I_OH, I_OL, dan fan-out TTL); mengarah ke Bab 4.E (Kapasitas bawaan SN74LS151 sebagai generator fungsi 4 variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap <code>Z'</code> berstatus LOW saat <code>E' = 1</code>, padahal kondisi nonaktif memaksa <code>Z' = HIGH</code>.</p>
  </details>

  <details>
  <summary><h3>E. Kapasitas bawaan SN74LS151 sebagai generator fungsi 4 variabel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara ringkas mengapa satu IC MUX 8:1 mampu membangkitkan sembarang fungsi Boolean hingga 4 variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara ringkas mengapa satu IC MUX 8:1 mampu membangkitkan sembarang fungsi Boolean hingga 4 variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga variabel pada <code>S_2, S_1, S_0</code>; variabel keempat <code>W</code> (dan <code>W'</code>, <code>0</code>, <code>1</code>) pada <code>I_0..I_7</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kanal <code>I_i</code> mewakili kofaktor 1-variabel terhadap pasangan <code>(S_2, S_1, S_0)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang <code>I_i in {0, 1, W, W'}</code> untuk setiap baris pasangan <code>(S_2,S_1,S_0)</code> dari tabel kebenaran 16 baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi mayoritas 3 variabel dapat langsung memakai <code>I_0..I_7</code> bernilai konstan 0/1; fungsi 4 variabel cukup menambahkan maksimal 1 inverter untuk <code>W'</code>. Latihan: Rancang fungsi paritas ganjil 4 variabel pada satu SN74LS151.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjabaran algoritma umum dan reduksi lanjutan dibahas mendalam pada Bab 11 dan Bab 12. Sumber: Texas Instruments SN74LS151/D (Rev. 6), Application Note; Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.D (Penerapan keluaran komplemen Z dan Z&#x27; untuk antarmuka aktif-rendah); mengarah ke Bab 5.A (Spesifikasi fungsional dan persamaan MUX 16:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan konstanta pada <code>S_0..S_2</code> alih-alih memanfaatkan ketiga selektor untuk tiga variabel bebas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Multiplexer 16:1 dan Batas Kipas-Masuk Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan MUX 16:1 beserta tantangan jumlah pin, kipas-masuk gerbang besar, dan motivasi peralihan ke struktur pohon bertingkat.</p>

  <details>
  <summary><h3>A. Spesifikasi fungsional dan persamaan MUX 16:1</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan spesifikasi kanal, jumlah selektor, dan persamaan Boolean lengkap untuk MUX 16:1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan spesifikasi kanal, jumlah selektor, dan persamaan Boolean lengkap untuk MUX 16:1.</p>
  <h4>Poin bahasan</h4>
  <p>16 masukan data <code>I_0..I_{15}</code>; 4 selektor <code>S_3, S_2, S_1, S_0</code>; kemasan 24-pin klasik seperti <code>74150</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alamat 4-bit <code>S in {0000_2 .. 1111_2}</code> menghasilkan 16 minterm selektor saling lepas <code>m_0..m_{15}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>Y = E' * sum_{i=0}^{15} (m_i(S_3,S_2,S_1,S_0) * I_i)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada alamat <code>S_3S_2S_1S_0 = 1011_2</code> (desimal 11), keluaran mengikuti <code>I_{11}</code>. Latihan: Hitung jumlah total pin minimum untuk MUX 16:1 lengkap dengan VCC, GND, E', dan 1 keluaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada fungsi 16:1 bit tunggal; realisasi bertingkat dari dua 8:1 dijelaskan di Bab 9. Sumber: Roth &amp; Kinney (2014), Unit 9.1; Floyd (2015), Bab 6.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.E (Kapasitas bawaan SN74LS151 sebagai generator fungsi 4 variabel); mengarah ke Bab 5.B (Analisis beban fan-in gerbang OR 16-masukan).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira MUX 16:1 muat dalam kemasan standar DIP-16 (padahal 16 data + 4 selektor + 1 output + 1 E' + VCC + GND = 24 pin).</p>
  </details>

  <details>
  <summary><h3>B. Analisis beban fan-in gerbang OR 16-masukan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan fisik gerbang AND 5-masukan dan OR 16-masukan dalam implementasi datar satu lapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keterbatasan fisik gerbang AND 5-masukan dan OR 16-masukan dalam implementasi datar satu lapis.</p>
  <h4>Poin bahasan</h4>
  <p>Peningkatan kapasitansi parasitik pada gerbang ber-fan-in besar; degradasi waktu naik/turun (rise/fall time); keterbatasan teknologi CMOS/TTL.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fan-in maksimum praktis dalam pustaka sel standar ASIC/CMOS biasanya dibatasi hingga 4 input per gerbang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dekomposisi gerbang OR 16-masukan menjadi pohon OR 4-masukan memerlukan <code>4 + 1 = 5</code> gerbang OR-4 dan 2 tingkat logika tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih 16 gerbang AND-5 + 1 OR-16 yang lambat, pemecahan pohon menjaga setiap gerbang pada fan-in &lt;= 4. Latihan: Hitung jumlah tingkat gerbang bila OR-16 dipecah memakai gerbang OR-2.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis struktural kualitatif dan hitungan jumlah tingkat; parameter silikon lanjutan di luar cakupan. Sumber: Harris &amp; Harris (2021), Bab 2.8 dan 2.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.A (Spesifikasi fungsional dan persamaan MUX 16:1); mengarah ke Bab 5.C (Daya dorong dan pembebanan jalur alamat selektor).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar satu gerbang OR 16-masukan pada rancangan ASIC tanpa memeriksa batas fan-in pustaka sel.</p>
  </details>

  <details>
  <summary><h3>C. Daya dorong dan pembebanan jalur alamat selektor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban arus DC yang ditanggung oleh penggerak selektor <code>S_0..S_3</code> pada arsitektur 16:1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung beban arus DC yang ditanggung oleh penggerak selektor <code>S_0..S_3</code> pada arsitektur 16:1.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap selektor (dan komplemennya) menggerakkan 8 gerbang AND sekaligus; pentingnya buffer internal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila 16 gerbang AND disusun datar, separuh (8 buah) memakai <code>S_j</code> dan separuh (8 buah) memakai <code>S_j'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arus beban selektor = <code>8 * I_{input(AND)}</code>. Tanpa buffer internal, satu sumber luar harus menanggung seluruh beban 8 gerbang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IC MUX modern, setiap pin selektor memiliki inverter/buffer ganda di dalam chip sehingga beban ke luar hanya 1 beban unit standar (<code>0,5 U.L.</code> pada LS-TTL). Latihan: Bandingkan beban luar 16:1 ber-buffer vs tanpa buffer.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada beban input DC; tunda skew antar-pin alamat tidak diukur di sini. Sumber: Texas Instruments SN74LS151/D (Rev. 6), Loading Notes.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.B (Analisis beban fan-in gerbang OR 16-masukan); mengarah ke Bab 5.D (Penggunaan MUX 16:1 untuk fungsi 5 variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin selektor dari dua IC 8:1 tanpa memeriksa apakah penggerak memiliki cukup arus fan-out.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan MUX 16:1 untuk fungsi 5 variabel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode ekspansi Shannon untuk memetakan fungsi Boolean 5 variabel ke satu buah MUX 16:1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode ekspansi Shannon untuk memetakan fungsi Boolean 5 variabel ke satu buah MUX 16:1.</p>
  <h4>Poin bahasan</h4>
  <p>Empat variabel alamat pada <code>S_3..S_0</code>; variabel kelima <code>V</code> pada masukan data <code>I_0..I_{15}</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi <code>F(A,B,C,D,E)</code> dipartisi menjadi 16 kofaktor terhadap <code>(A,B,C,D)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap kombinasi <code>i</code> dari <code>(A,B,C,D)</code>, tetapkan <code>I_i</code> = <code>0</code>, <code>1</code>, <code>E</code>, atau <code>E'</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila <code>F=1</code> untuk minterm <code>(1,0,1,0,0)</code> dan <code>F=0</code> untuk <code>(1,0,1,0,1)</code>, maka <code>I_{10} = E'</code>. Latihan: Tentukan nilai <code>I_3</code> jika <code>m_6 = 1</code> dan <code>m_7 = 1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar skala besar sebelum algoritma formal Bab 11. Sumber: Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.C (Daya dorong dan pembebanan jalur alamat selektor); mengarah ke Bab 5.E (Pertimbangan kemasan DIP-24 vs dua buah DIP-16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai indeks minterm yang salah karena menganggap <code>E</code> sebagai MSB ketika <code>E</code> dipasang pada masukan data.</p>
  </details>

  <details>
  <summary><h3>E. Pertimbangan kemasan DIP-24 vs dua buah DIP-16</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan luas papan (board footprint), ketersediaan komponen, dan fleksibilitas antara satu IC 16:1 dan dua IC 8:1 + OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan luas papan (board footprint), ketersediaan komponen, dan fleksibilitas antara satu IC 16:1 dan dua IC 8:1 + OR.</p>
  <h4>Poin bahasan</h4>
  <p>Ketersediaan stok pasar; kemudahan routing PCB; konsumsi daya gabungan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>IC <code>SN74150</code> memakai kemasan 24-pin besar (lebar 0,6 inci); dua buah <code>SN74LS151</code> memakai 16-pin (lebar 0,3 inci).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi trade-off: hitung total luas papan <code>A_total</code>, jumlah pin daya/ground, dan ketersediaan pin keluaran komplemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggunaan dua <code>SN74LS151</code> ditambah 1 gerbang OR (atau wired/NAND) lebih mudah dicari dan memungkinkan ekspansi selektor lebih rapi. Latihan: Susun tabel perbandingan 3 parameter antara 1x MUX 16:1 tunggal dan 2x SN74LS151.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi perbandingan perancangan praktis; biaya harga pasar tidak dibahas secara spesifik. Sumber: Floyd (2015), Bab 6.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.D (Penggunaan MUX 16:1 untuk fungsi 5 variabel); mengarah ke Bab 6.A (Konsep pemilih data paralel (ganged multiplexers)).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kemasan 24-pin langka pada prototipe padahal solusi 2x 16-pin lebih fleksibel dan mudah diuji per blok.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Keluarga Multiplexer Multi-Bit (SN74LS153 &amp; SN74LS157)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas MUX paralel multi-bit dalam satu paket IC yang berbagi sinyal selektor bersama untuk pengalihan bus data.</p>

  <details>
  <summary><h3>A. Konsep pemilih data paralel (ganged multiplexers)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan menggabungkan beberapa MUX independen dengan satu set pin selektor bersama dalam satu paket.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan menggabungkan beberapa MUX independen dengan satu set pin selektor bersama dalam satu paket.</p>
  <h4>Poin bahasan</h4>
  <p>Penghematan pin selektor; sinkronisasi pengalihan seluruh bit kata data (nibble/byte); analogi sakelar banyak kutub.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MUX <code>k-kanal x b-bit</code> memiliki <code>b</code> buah MUX <code>k:1</code> yang berbagi <code>log_2(k)</code> jalur selektor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total masukan data = <code>k * b</code> pin; total keluaran = <code>b</code> pin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengalihkan satu dari 2 register 8-bit ke bus keluaran 8-bit menggunakan dua buah Quad 2:1 (<code>SN74LS157</code>) yang berbagi satu pin selektor <code>S</code>. Latihan: Hitung jumlah IC <code>SN74LS157</code> yang dibutuhkan untuk bus selebar 16-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas keluarga MUX paralel TTL/LS; crossbar matriks tidak termasuk. Sumber: Texas Instruments SN74LS157/D, Functional Description.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.E (Pertimbangan kemasan DIP-24 vs dua buah DIP-16); mengarah ke Bab 6.B (Studi kasus IC SN74LS157 (Quad 2-Input Multiplexer)).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin selektor bus 16-bit ke sumber berbeda antar-chip sehingga sebagian bit berasal dari register A dan sebagian dari register B.</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus IC SN74LS157 (Quad 2-Input Multiplexer)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis persamaan logika, arus catu daya, dan aplikasi pengalihan register 4-bit menggunakan <code>SN74LS157</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis persamaan logika, arus catu daya, dan aplikasi pengalihan register 4-bit menggunakan <code>SN74LS157</code>.</p>
  <h4>Poin bahasan</h4>
  <p>4 kutub 2 posisi (4-pole, 2-position); enable aktif-rendah bersama <code>E'</code>; keluaran sejati non-inverting.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat persamaan keluaran: <code>Z_x = E' * (I_{1x}*S + I_{0x}*S')</code> untuk <code>x in {a,b,c,d}</code>. Arus catu maks <code>I_CC = 16 mA</code> pada <code>V_CC max</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daya statis maksimum paket: <code>P_max = V_CC(max) * I_CC(max) = 5,25 V * 16 mA = 84 mW</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila <code>E'=0, S=0</code>, bus keluaran <code>Z_d Z_c Z_b Z_a</code> menyalin seluruh 4-bit dari sumber <code>I_0</code>. Latihan: Hitung daya disipasi total bila 4 buah <code>SN74LS157</code> aktif untuk bus 16-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Spesifikasi mengacu pada datasheet ON/TI SN74LS157/D; varian inverting adalah <code>SN74LS158</code>. Sumber: Texas Instruments / ON Semiconductor SN74LS157/D.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.A (Konsep pemilih data paralel (ganged multiplexers)); mengarah ke Bab 6.C (Studi kasus IC SN74LS153 (Dual 4-Input Multiplexer)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keluaran <code>SN74LS157</code> bersifat membalik (inverting) seperti <code>SN74LS158</code>.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus IC SN74LS153 (Dual 4-Input Multiplexer)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan dua buah MUX 4:1 ber-selektor bersama dalam satu paket 16-pin <code>SN74LS153</code> untuk bus 2-bit atau fungsi ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan dua buah MUX 4:1 ber-selektor bersama dalam satu paket 16-pin <code>SN74LS153</code> untuk bus 2-bit atau fungsi ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Selektor bersama <code>S_1, S_0</code>; pin enable terpisah <code>1G'</code> dan <code>2G'</code> untuk fleksibilitas ekspansi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masing-masing paruh (1 dan 2) menerima 4 masukan data (<code>C_0..C_3</code>) dengan enable independen aktif-rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keunggulan enable terpisah: hubungkan <code>1Y</code> dan <code>2Y</code> lewat gerbang OR dengan <code>S_2</code> dihubungkan ke <code>1G'</code> dan <code>S_2'</code> ke <code>2G'</code> untuk langsung membentuk satu MUX 8:1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu <code>SN74LS153</code> dapat mengimplementasikan baik penjumlah penuh (Full Adder) keluaran <code>Sum</code> dan <code>Carry</code> sekaligus! Latihan: Tentukan masukan data paruh 1 dan 2 untuk rangkaian Full Adder (<code>S_1=A, S_0=B</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada fitur dual 4:1 dan pemisahan enable; versi tri-state <code>SN74LS253</code> hanya dicatat sebagai perbandingan. Sumber: Texas Instruments SN74LS153 datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.B (Studi kasus IC SN74LS157 (Quad 2-Input Multiplexer)); mengarah ke Bab 6.D (Penggunaan SN74LS157 untuk membangkitkan empat fungsi 2 variabel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kedua pin enable <code>1G'</code> dan <code>2G'</code> secara langsung tanpa inverter saat mencoba menggabungkannya menjadi MUX 8:1.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan SN74LS157 untuk membangkitkan empat fungsi 2 variabel</h3></summary>
  <p><strong>Catatan:</strong> Merancang hingga 4 fungsi logika 2-variabel independen dalam satu IC <code>SN74LS157</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang hingga 4 fungsi logika 2-variabel independen dalam satu IC <code>SN74LS157</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Variabel pertama pada selektor bersama <code>S</code>; variabel kedua (atau konstanta) pada pasangan <code>I_{0x}, I_{1x}</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat keluaran <code>Z_a..Z_d</code> berbagi variabel <code>S = A</code> namun bebas memilih fungsi dari variabel <code>B</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap kanal <code>x</code>: petakan <code>(I_{0x}, I_{1x})</code> sesuai tabel kebenaran fungsi <code>F_x(A,B)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu <code>SN74LS157</code> dapat membangkitkan sekaligus AND (<code>0, B</code>), OR (<code>B, 1</code>), XOR (<code>B, B'</code>), dan XNOR (<code>B', B</code>) dengan <code>S=A</code>. Latihan: Tentukan pasangan <code>(I_0, I_1)</code> untuk fungsi <code>A + B'</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada fungsi yang memiliki satu variabel bersama. Sumber: Texas Instruments / ON Semiconductor SN74LS157/D, Functional Description.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.C (Studi kasus IC SN74LS153 (Dual 4-Input Multiplexer)); mengarah ke Bab 6.E (Perbandingan multi-bit TTL: SN74LS151 vs 153 vs 157).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan dua variabel berbeda pada pin <code>I_0</code> tanpa kesamaan selektor <code>S</code>.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan multi-bit TTL: SN74LS151 vs 153 vs 157</h3></summary>
  <p><strong>Catatan:</strong> Memilih IC keluarga MUX LS-TTL yang paling efisien pin dan daya sesuai lebar bus dan rasio seleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih IC keluarga MUX LS-TTL yang paling efisien pin dan daya sesuai lebar bus dan rasio seleksi.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks perbandingan rasio kanal, jumlah bit paralel, polaritas keluaran, dan pemisahan pin enable.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan didasarkan pada kecocokan <code>(k, b)</code>: 151 = <code>(8:1, 1-bit)</code>; 153 = <code>(4:1, 2-bit)</code>; 157 = <code>(2:1, 4-bit)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria efisiensi: minimalkan jumlah paket IC sekaligus pastikan jumlah pin enable mencukupi kebutuhan cascading.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memilih 1 dari 2 sumber byte (8-bit), pakai 2x <code>SN74LS157</code> (total 2 IC), bukan 8x <code>SN74LS151</code> (8 IC). Latihan: Tentukan paket IC paling hemat untuk memilih 1 dari 4 sumber data 4-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan khusus pada keluarga seri LS-TTL standar 16-pin. Sumber: Texas Instruments SN74LS151, SN74LS153, SN74LS157 datasheets.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.D (Penggunaan SN74LS157 untuk membangkitkan empat fungsi 2 variabel); mengarah ke Bab 7.A (Persamaan Boolean dan tabel kebenaran DEMUX 1:2 dan 1:4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan IC MUX 8:1 hanya untuk pemilihan 2:1 karena mengabaikan alternatif Quad 2:1 yang jauh lebih hemat papan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Demultiplexer 1:2 dan 1:4 serta Konversi dari Dekoder</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik arah seleksi data menjadi distribusi sinyal satu-ke-banyak serta menunjukkan kesetaraan struktural antara DEMUX dan dekoder ber-enable.</p>

  <details>
  <summary><h3>A. Persamaan Boolean dan tabel kebenaran DEMUX 1:2 dan 1:4</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan keluaran aktif-tinggi dan aktif-rendah untuk DEMUX 1:2 dan 1:4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan keluaran aktif-tinggi dan aktif-rendah untuk DEMUX 1:2 dan 1:4.</p>
  <h4>Poin bahasan</h4>
  <p>Satu masukan data <code>D</code>; jalur selektor <code>S</code> (atau <code>S_1,S_0</code>); isolasi seluruh keluaran tak terpilih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DEMUX 1:2: <code>Y_0 = S'*D</code>, <code>Y_1 = S*D</code>. DEMUX 1:4: <code>Y_i = m_i(S_1,S_0) * D</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk versi aktif-rendah: <code>Y_i' = (m_i(S_1,S_0) * D)'</code> sehingga hanya satu jalur yang mengikuti <code>D'</code> dan sisanya terkunci HIGH (1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada DEMUX 1:4 aktif-tinggi dengan <code>D=1, S_1S_0=10_2</code>, keluarannya <code>Y_3Y_2Y_1Y_0 = 0100</code>. Latihan: Tulis vektor keluaran <code>Y_3'Y_2'Y_1'Y_0'</code> untuk DEMUX 1:4 aktif-rendah pada kondisi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup distribusi satu bit tunggal; bus paralel dibahas di Bab 14. Sumber: Mano &amp; Ciletti (2018), Bab 4.9; Floyd (2015), Bab 6.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.E (Perbandingan multi-bit TTL: SN74LS151 vs 153 vs 157); mengarah ke Bab 7.B (Kesetaraan fungsional antara dekoder ber-enable dan DEMUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keluaran yang tidak dipilih pada DEMUX aktif-rendah bernilai 0 (LOW), padahal terkunci di 1 (HIGH).</p>
  </details>

  <details>
  <summary><h3>B. Kesetaraan fungsional antara dekoder ber-enable dan DEMUX</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap dekoder biner dengan pin enable dapat difungsikan langsung sebagai demultiplexer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap dekoder biner dengan pin enable dapat difungsikan langsung sebagai demultiplexer.</p>
  <h4>Poin bahasan</h4>
  <p>Pengalihan peran pin: masukan alamat dekoder menjadi selektor; pin enable dekoder menjadi masukan data <code>D</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dekoder <code>k:2^k</code> dengan enable aktif-tinggi <code>E</code> memenuhi <code>Y_i = E * m_i(A)</code>, identik dengan DEMUX <code>1:2^k</code> bila <code>E = D</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi: (1) Hubungkan jalur selektor ke pin alamat dekoder, (2) Hubungkan sinyal data ke pin enable (perhatikan polaritas aktif-tinggi vs aktif-rendah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika data masuk ke enable aktif-rendah <code>G'</code>, maka keluaran aktif hanya turun ke LOW saat <code>D = 0</code> (data terinversi pada jalur aktif). Latihan: Rancang konversi dekoder 2:4 aktif-rendah menjadi DEMUX 1:4 non-inverting.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan bahwa dalam katalog IC komersial, kedua fungsi biasanya dijual dalam satu part number (Decoder/Demultiplexer). Sumber: Roth &amp; Kinney (2014), Unit 9.2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.A (Persamaan Boolean dan tabel kebenaran DEMUX 1:2 dan 1:4); mengarah ke Bab 7.C (Implementasi DEMUX 1:4 tingkat gerbang AND/NAND).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan sinyal data <code>D</code> ke pin alamat <code>A_0</code> dekoder alih-alih ke pin enable.</p>
  </details>

  <details>
  <summary><h3>C. Implementasi DEMUX 1:4 tingkat gerbang AND/NAND</h3></summary>
  <p><strong>Catatan:</strong> Merakit DEMUX 1:4 menggunakan gerbang dasar AND 3-masukan atau NAND 3-masukan beserta inverter alamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merakit DEMUX 1:4 menggunakan gerbang dasar AND 3-masukan atau NAND 3-masukan beserta inverter alamat.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan dua inverter untuk <code>S_1', S_0'</code>; empat gerbang AND/NAND; keseragaman beban sinyal data <code>D</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap keluaran memakai 1 gerbang AND-3 (aktif-tinggi) atau NAND-3 (aktif-rendah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah beban pada jalur data <code>D</code> = 4 gerbang paralel; pastikan sumber sinyal <code>D</code> sanggup menggerakkan 4 beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan 2 IC <code>SN74LS10</code> (triple 3-input NAND) ditambah 1 inverter menghasilkan DEMUX 1:4 aktif-rendah siap pakai. Latihan: Tulis persamaan NAND-3 untuk jalur <code>Y_2'</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup gerbang tiga keadaan atau buffer saluran transmisi. Sumber: Floyd (2015), Bab 6.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.B (Kesetaraan fungsional antara dekoder ber-enable dan DEMUX); mengarah ke Bab 7.D (Mengatasi polaritas terbalik pada jalur data DEMUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan gerbang AND 2-masukan dengan lupa menyertakan sinyal data <code>D</code> sehingga rangkaian berubah menjadi dekoder murni.</p>
  </details>

  <details>
  <summary><h3>D. Mengatasi polaritas terbalik pada jalur data DEMUX</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah perlu membalik sinyal masukan data <code>D</code> agar keluaran kanal terpilih sesuai polaritas beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah perlu membalik sinyal masukan data <code>D</code> agar keluaran kanal terpilih sesuai polaritas beban.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis tabel empat kombinasi <code>(D, aktif/nonaktif)</code> untuk beban aktif-tinggi vs aktif-rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika keluaran DEMUX aktif-rendah dan enable juga aktif-rendah (<code>G'</code>): ketika alamat terpilih, <code>Y_i' = G'</code> (non-inverting terhadap <code>G'</code>!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dengan aljabar: <code>Y_i' = (G' * m_i)'</code>? Tidak! Untuk aktif-rendah: <code>Y_i' = G + m_i'</code>. Saat <code>m_i = 1</code>, <code>Y_i' = G</code> sehingga langsung mengikuti <code>G</code>!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada IC <code>SN74LS139</code>, bila data <code>D</code> dimasukkan ke <code>G'</code>, kanal terpilih menyalin <code>D</code> secara sejati sementara kanal lain terkunci di <code>1</code>. Latihan: Verifikasi keluaran saat <code>D=0</code> dan <code>D=1</code> pada kanal terpilih.</p>
  <h4>Batas Cakupan</h4>
  <p>Periksa polaritas LED/relay beban eksternal agar kondisi istirahat (HIGH) tidak memicu beban secara tidak sengaja. Sumber: Texas Instruments SN74LS139 datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.C (Implementasi DEMUX 1:4 tingkat gerbang AND/NAND); mengarah ke Bab 7.E (Distribusi sinyal clock dan strobe kendali terbatas).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan inverter ekstra yang tidak perlu di keluaran karena keliru menganggap keluaran aktif-rendah selalu membalik sinyal enable aktif-rendah.</p>
  </details>

  <details>
  <summary><h3>E. Distribusi sinyal clock dan strobe kendali terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan DEMUX 1:4 untuk mengarahkan pulsa tulis (write-enable / strobe) ke satu dari empat blok tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan DEMUX 1:4 untuk mengarahkan pulsa tulis (write-enable / strobe) ke satu dari empat blok tujuan.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan sinyal <code>WR'</code> sebagai masukan <code>G'</code>; pengalamatan register/modul tujuan; disiplin bebas-glitch saat pindah alamat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem ber-alamat, pulsa tulis <code>WR'</code> hanya boleh diturunkan ke LOW setelah sinyal alamat <code>S_1, S_0</code> stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan waktu: (1) Ubah <code>S_1, S_0</code> saat <code>WR' = 1</code>, (2) Tunggu waktu tunda dekode <code>t_{setup}</code>, (3) Turunkan <code>WR' = 0</code> untuk mengirim pulsa, (4) Naikkan <code>WR' = 1</code> kembali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 1 dari 4 latch untuk menerima pembaruan data dari bus bersama menggunakan satu <code>DEMUX 1:4</code>. Latihan: Jelaskan bahaya mengubah <code>S_0</code> ketika <code>WR'</code> masih berada di level LOW.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prosedur pengendalian antarmuka; perancangan internal latch berada di Buku 28. Sumber: Mano &amp; Ciletti (2018), Bab 4.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.D (Mengatasi polaritas terbalik pada jalur data DEMUX); mengarah ke Bab 8.A (Arsitektur dan spesifikasi IC SN74LS139 (Dual 1:4)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah alamat tujuan di tengah berlangsungnya pulsa tulis sehingga data tertulis ke blok yang salah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Demultiplexer 1:8 dan 1:16 serta Studi Kasus SN74LS138/SN74LS139</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji IC Decoder/Demultiplexer komersial standar industri Texas Instruments SN74LS139 (dual 1:4) dan SN74LS138 (1:8) lengkap dengan konfigurasi enable majemuknya.</p>

  <details>
  <summary><h3>A. Arsitektur dan spesifikasi IC SN74LS139 (Dual 1:4)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pin, karakter kelistrikan, dan kemandirian dua unit DEMUX 1:4 dalam satu IC <code>SN74LS139</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pin, karakter kelistrikan, dan kemandirian dua unit DEMUX 1:4 dalam satu IC <code>SN74LS139</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Dua dekoder 1:4 sepenuhnya independen; masing-masing memiliki <code>A_0, A_1, G'</code> dan 4 keluaran aktif-rendah <code>Y_0'..Y_3'</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus catu <code>I_CC = 11 mA</code> max pada <code>V_CC max</code>; arus keluaran <code>I_OH = -0,4 mA</code>, <code>I_OL = 8,0 mA</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap paruh chip beroperasi seperti satu <code>DEMUX 1:4</code> aktif-rendah tanpa saling memengaruhi antar-paruh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paruh A merutekan pulsa tulis ke 4 bank memori, sementara paruh B membangkitkan 4 sinyal chip-select periferal. Latihan: Hitung daya disipasi statis maksimum paket <code>SN74LS139</code> pada <code>V_CC = 5,25 V</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada lembar data LSTTL <code>SN74LS139</code>. Sumber: Texas Instruments SN74LS139 datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.E (Distribusi sinyal clock dan strobe kendali terbatas); mengarah ke Bab 8.B (Arsitektur dan logika enable majemuk SN74LS138 (1:8)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua paruh <code>SN74LS139</code> berbagi jalur alamat <code>A_0, A_1</code> seperti halnya <code>SN74LS153</code>.</p>
  </details>

  <details>
  <summary><h3>B. Arsitektur dan logika enable majemuk SN74LS138 (1:8)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tiga pin enable (<code>G_1</code>, <code>G_{2A}'</code>, <code>G_{2B}'</code>) pada IC <code>SN74LS138</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis tiga pin enable (<code>G_1</code>, <code>G_{2A}'</code>, <code>G_{2B}'</code>) pada IC <code>SN74LS138</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Satu enable aktif-tinggi <code>G_1</code> dan dua enable aktif-rendah <code>G_{2A}', G_{2B}'</code>; 8 keluaran aktif-rendah <code>Y_0'..Y_7'</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat chip aktif: <code>EN = G_1 * (G_{2A}')' * (G_{2B}')' = 1</code>, yaitu <code>G_1 = HIGH</code> dan <code>G_{2A}' = G_{2B}' = LOW</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fungsi DEMUX 1:8: ikat <code>G_{2A}' = G_{2B}' = 0</code> lalu masukkan data ke <code>G_1</code>, atau ikat <code>G_1 = 1, G_{2B}' = 0</code> lalu masukkan data ke <code>G_{2A}'</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah <code>G_1 = 1</code> dan mengumpankan data serial ke <code>G_{2A}'</code> membuat kanal terpilih mengikuti sinyal data tanpa gerbang eksternal. Latihan: Sebutkan 8 kombinasi pin enable dan tandai kombinasi mana yang mengaktifkan chip.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada datasheet Texas Instruments SN74LS138. Sumber: Texas Instruments SN74LS138 datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.A (Arsitektur dan spesifikasi IC SN74LS139 (Dual 1:4)); mengarah ke Bab 8.C (Konversi dua buah SN74LS138 menjadi DEMUX 1:16).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan salah satu pin enable aktif-rendah tidak terhubung atau terhubung ke HIGH sehingga seluruh 8 keluaran selalu HIGH.</p>
  </details>

  <details>
  <summary><h3>C. Konversi dua buah SN74LS138 menjadi DEMUX 1:16</h3></summary>
  <p><strong>Catatan:</strong> Merangkai dua IC <code>SN74LS138</code> memanfaatkan enable majemuknya untuk membentuk satu DEMUX 1:16 tanpa gerbang tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkai dua IC <code>SN74LS138</code> memanfaatkan enable majemuknya untuk membentuk satu DEMUX 1:16 tanpa gerbang tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Pin alamat <code>A_3</code> (MSB) dihubungkan ke <code>G_{2A}'</code> chip bawah dan <code>G_1</code> chip atas secara langsung!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Chip atas (<code>Y_8'..Y_{15}'</code>) aktif saat <code>A_3 = 1</code>; chip bawah (<code>Y_0'..Y_7'</code>) aktif saat <code>A_3 = 0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sambungan data tunggal <code>D</code> masuk ke <code>G_{2B}'</code> kedua chip secara paralel (dengan <code>G_1</code> chip bawah = 1 dan <code>G_{2A}'</code> chip atas = 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika <code>A_3A_2A_1A_0 = 1001_2</code> (9), chip atas aktif pada kanal <code>Y_1'</code> (= <code>Y_9'</code> global) dan chip bawah terkunci seluruhnya di HIGH. Latihan: Verifikasi sambungan pin untuk alamat <code>0111_2</code> (7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan inverter tambahan sama sekali berkat kombinasi enable aktif-tinggi dan aktif-rendah. Sumber: Mano &amp; Ciletti (2018), Bab 4.9; Texas Instruments SN74LS138.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.B (Arsitektur dan logika enable majemuk SN74LS138 (1:8)); mengarah ke Bab 8.D (Penggunaan DEMUX 1:8 sebagai generator minterm aktif-rendah).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin data <code>D</code> ke enable aktif-tinggi di satu chip dan aktif-rendah di chip lain sehingga polaritas data paruh atas dan bawah terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan DEMUX 1:8 sebagai generator minterm aktif-rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara memanfaatkan keluaran <code>Y_0'..Y_7'</code> <code>SN74LS138</code> untuk mengimplementasikan fungsi 3 variabel secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara memanfaatkan keluaran <code>Y_0'..Y_7'</code> <code>SN74LS138</code> untuk mengimplementasikan fungsi 3 variabel secara ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Penggabungan minterm aktif-rendah dengan satu gerbang NAND (ekuivalen OR menurut De Morgan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap keluaran <code>Y_i' = (m_i)'</code> bila chip aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Menurut De Morgan: <code>(m_a' * m_b' * m_c')' = m_a + m_b + m_c = Sigma m(a, b, c)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>F = Sigma m(1, 4, 7)</code> direalisasikan hanya dengan 1 IC <code>SN74LS138</code> dan 1 gerbang NAND 3-masukan yang menyambung <code>Y_1', Y_4', Y_7'</code>. Latihan: Rancang <code>F = Sigma m(0, 2, 5, 6)</code> menggunakan <code>SN74LS138</code> + 1 NAND-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan komplementer terhadap realisasi berbasis MUX pada Bab 11. Sumber: Roth &amp; Kinney (2014), Unit 9.2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.C (Konversi dua buah SN74LS138 menjadi DEMUX 1:16); mengarah ke Bab 8.E (Perbandingan penggunaan DEMUX tunggal 74154 vs 2x 74LS138).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan gerbang AND alih-alih NAND untuk menggabungkan minterm aktif-rendah sehingga justru menghasilkan komplemen fungsi.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan penggunaan DEMUX tunggal 74154 vs 2x 74LS138</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pilihan perangkat keras untuk sistem 1:16 antara IC tunggal 24-pin <code>74154</code> dan pasangan 16-pin <code>SN74LS138</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi pilihan perangkat keras untuk sistem 1:16 antara IC tunggal 24-pin <code>74154</code> dan pasangan 16-pin <code>SN74LS138</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran paket DIP-24 vs 2x DIP-16; jumlah enable; konsumsi arus dan kemudahan pengkabelan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>SN74154</code> menyediakan 16 keluaran aktif-rendah dalam satu paket DIP-24 dengan 2 pin enable aktif-rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keunggulan pasangan <code>SN74LS138</code>: ketersediaan luas, 3 enable bawaan yang langsung mendukung cascading 1:32, dan jejak lebar papan lebih ramping.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam rancangan rak kartu berjajar, dua <code>SN74LS138</code> lebih mudah disebar di dekat masing-masing kelompok 8 beban dibanding satu <code>74154</code> terpusat. Latihan: Sebutkan 2 situasi ketika satu paket <code>74154</code> lebih menguntungkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan teknis tingkat papan tanpa estimasi harga ritel. Sumber: Floyd (2015), Bab 6.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.D (Penggunaan DEMUX 1:8 sebagai generator minterm aktif-rendah); mengarah ke Bab 9.A (Rumus umum jumlah blok pada pohon MUX simetris).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan panjang jalur sinyal antar-modul ketika membandingkan arsitektur terpusat vs terdistribusi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Arsitektur Pohon (Tree Structure) Multiplexer Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan metode sistematis membangun MUX berukuran besar dari blok MUX kecil secara bertingkat (tree structure).</p>

  <details>
  <summary><h3>A. Rumus umum jumlah blok pada pohon MUX simetris</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara eksak jumlah total blok MUX <code>k:1</code> yang dibutuhkan untuk membangun MUX <code>N:1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung secara eksak jumlah total blok MUX <code>k:1</code> yang dibutuhkan untuk membangun MUX <code>N:1</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Deret geometri jumlah blok per tahap dari daun ke akar; pembagian alamat selektor berjenjang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membangun <code>N:1</code> dari blok dasar <code>k:1</code> (dengan <code>N = k^L</code>), dibutuhkan <code>L</code> tingkat pohon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah blok total <code>M = (N - 1) / (k - 1)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membangun MUX <code>16:1</code> dari blok <code>4:1</code> membutuhkan <code>M = (16 - 1)/(4 - 1) = 5</code> blok (4 di tahap 1 + 1 di tahap 2). Untuk <code>64:1</code> dari <code>4:1</code>: <code>M = 63/3 = 21</code> blok (16+4+1). Latihan: Hitung jumlah blok <code>2:1</code> untuk membangun <code>16:1</code> dan <code>32:1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pohon simetris penuh ketika <code>N</code> kelipatan pangkat dari <code>k</code>. Sumber: Harris &amp; Harris (2021), Bab 2.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.E (Perbandingan penggunaan DEMUX tunggal 74154 vs 2x 74LS138); mengarah ke Bab 9.B (Membangun MUX 8:1 dari blok 4:1 dan 2:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya jumlah blok pada tahap pertama dan melupakan blok penggabung pada tahap akar.</p>
  </details>

  <details>
  <summary><h3>B. Membangun MUX 8:1 dari blok 4:1 dan 2:1</h3></summary>
  <p><strong>Catatan:</strong> Merancang MUX 8:1 secara hibrida menggunakan dua MUX 4:1 (atau satu IC <code>SN74LS153</code>) dan satu MUX 2:1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang MUX 8:1 secara hibrida menggunakan dua MUX 4:1 (atau satu IC <code>SN74LS153</code>) dan satu MUX 2:1.</p>
  <h4>Poin bahasan</h4>
  <p>Pengalokasian <code>S_1, S_0</code> ke tahap 1 dan <code>S_2</code> ke tahap 2; penyambungan langsung tanpa gerbang ekstra.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MUX 4:1 atas menangani <code>I_0..I_3</code>; MUX 4:1 bawah menangani <code>I_4..I_7</code>; MUX 2:1 memilih antara kedua keluarannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>Y = S_2' * Y_A + S_2 * Y_B</code> dengan <code>Y_A</code> dan <code>Y_B</code> dikendalikan <code>(S_1, S_0)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika <code>S_2S_1S_0 = 101_2</code>, kedua blok tahap 1 memilih posisi ke-1 (<code>I_1</code> dan <code>I_5</code>), lalu MUX 2:1 memilih <code>Y_B = I_5</code>. Latihan: Tunjukkan cara memakai <code>SN74LS153</code> + <code>SN74LS157</code> untuk menghasilkan 1 MUX 8:1.</p>
  <h4>Batas Cakupan</h4>
  <p>Alternatif praktis ketika satu IC <code>SN74LS151</code> tidak tersedia. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.A (Rumus umum jumlah blok pada pohon MUX simetris); mengarah ke Bab 9.C (Membangun MUX 16:1 dari dua SN74LS151 dan gerbang OR/enable).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar <code>S_2</code> dan <code>S_0</code> tanpa menyesuaikan pengelompokan masukan <code>I_0..I_7</code>.</p>
  </details>

  <details>
  <summary><h3>C. Membangun MUX 16:1 dari dua SN74LS151 dan gerbang OR/enable</h3></summary>
  <p><strong>Catatan:</strong> Mengimplementasikan MUX 16:1 memakai dua IC <code>SN74LS151</code> dengan memanfaatkan pin enable aktif-rendah dan gerbang OR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengimplementasikan MUX 16:1 memakai dua IC <code>SN74LS151</code> dengan memanfaatkan pin enable aktif-rendah dan gerbang OR.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian <code>S_3</code> untuk memilih chip aktif melalui <code>E'</code>; penggabungan keluaran <code>Z_A</code> dan <code>Z_B</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Chip A (<code>I_0..I_7</code>) memakai <code>E_A' = S_3</code>; Chip B (<code>I_8..I_{15}</code>) memakai <code>E_B' = S_3'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluaran total <code>Z_{16:1} = Z_A + Z_B</code> (OR 2-masukan). Karena chip nonaktif memaksa <code>Z = 0</code>, kedua keluaran aman digabung lewat OR!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alternatif tanpa gerbang OR adalah menyambungkan kedua keluaran komplemen <code>Z_A'</code> dan <code>Z_B'</code> ke satu gerbang NAND-2 (<code>(Z_A'*Z_B')' = Z_A + Z_B</code>). Latihan: Verifikasi nilai <code>Z_A, Z_B, Z_{16:1}</code> untuk <code>S = 1101_2</code> dengan <code>I_{13} = 1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan pernah menyambung langsung (wired-tie) dua keluaran totem-pole TTL <code>Z_A</code> dan <code>Z_B</code> tanpa gerbang OR/NAND! Sumber: Texas Instruments SN74LS151/D (Rev. 6), Application Note.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.B (Membangun MUX 8:1 dari blok 4:1 dan 2:1); mengarah ke Bab 9.D (Pohon MUX tidak simetris untuk jumlah masukan non-pangkat-dua).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin <code>Z_A</code> dan <code>Z_B</code> secara langsung dalam satu kawat (bus contention) yang dapat merusak transistor keluaran TTL.</p>
  </details>

  <details>
  <summary><h3>D. Pohon MUX tidak simetris untuk jumlah masukan non-pangkat-dua</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan struktur pohon MUX ketika jumlah masukan bukan pangkat dua (misalnya 6:1, 10:1, atau 12:1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoptimalkan struktur pohon MUX ketika jumlah masukan bukan pangkat dua (misalnya 6:1, 10:1, atau 12:1).</p>
  <h4>Poin bahasan</h4>
  <p>Menghilangkan blok mubazir pada cabang kosong; pengikatan masukan tidak terpakai ke logika 0 tetap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada MUX <code>12:1</code>, 4 alamat terakhir (12..15) bernilai <em>don't care</em> atau diikat ke <code>GND</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi: gunakan satu blok <code>8:1</code> (<code>I_0..I_7</code>) dan satu blok <code>4:1</code> (<code>I_8..I_{11}</code>), lalu gabungkan memakai MUX <code>2:1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih memakai dua <code>8:1</code> untuk <code>12:1</code>, kombinasi <code>8:1 + 4:1 + 2:1</code> memangkas 4 kanal kosong. Latihan: Rancang pohon paling ringkas untuk MUX <code>10:1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi blok dasar; verifikasi agar alamat tak terpakai tidak pernah menghasilkan nilai mengambang. Sumber: Harris &amp; Harris (2021), Bab 2.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.C (Membangun MUX 16:1 dari dua SN74LS151 dan gerbang OR/enable); mengarah ke Bab 9.E (Analisis kedalaman pohon dan pertumbuhan tunda logaritmik).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan masukan data yang tidak terpakai mengambang sehingga memicu derau ketika alamat kosong sempat terakses.</p>
  </details>

  <details>
  <summary><h3>E. Analisis kedalaman pohon dan pertumbuhan tunda logaritmik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa tunda propagasi pohon MUX tumbuh secara logaritmik terhadap jumlah masukan <code>N</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tunda propagasi pohon MUX tumbuh secara logaritmik terhadap jumlah masukan <code>N</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Kedalaman pohon <code>L = ceil(log_k(N))</code>; pengaruh fan-out alamat pada tingkat dasar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk blok dasar <code>k:1</code> ber-tunda <code>t_k</code>, tunda data total pohon adalah <code>L * t_k</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>T_{data}(N) = ceil(log_k(N)) * t_k</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meningkatkan ukuran dari <code>4:1</code> ke <code>64:1</code> (16 kali lebih banyak input) memakai blok 4:1 hanya meningkatkan kedalaman dari 1 menjadi 3 tingkat (3x tunda). Latihan: Bandingkan jumlah tingkat pohon <code>256:1</code> berbasis blok <code>2:1</code> vs blok <code>4:1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan tunda kawat interkoneksi antar-chip pada papan besar. Sumber: Harris &amp; Harris (2021), Bab 2.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.D (Pohon MUX tidak simetris untuk jumlah masukan non-pangkat-dua); mengarah ke Bab 10.A (Rumus umum ekspansi pohon DEMUX simetris).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka penggandaan jumlah masukan MUX juga menggandakan waktu tunda propagasinya secara linear.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Arsitektur Pohon Demultiplexer Bertingkat dan Cascading Enable</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun metode ekspansi DEMUX secara bertingkat (tree structure) untuk skala 1:16 hingga 1:64 memanfaatkan pin enable sebagai pengarah cabang.</p>

  <details>
  <summary><h3>A. Rumus umum ekspansi pohon DEMUX simetris</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah modul DEMUX kecil <code>1:k</code> yang diperlukan untuk membentuk DEMUX besar <code>1:N</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah modul DEMUX kecil <code>1:k</code> yang diperlukan untuk membentuk DEMUX besar <code>1:N</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur cabang dari akar (1 chip) ke daun (<code>N/k</code> chip); hubungan dualitas dengan pohon MUX.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon DEMUX <code>1:N</code> berbasis modul <code>1:k</code> (<code>N = k^L</code>) memiliki <code>L</code> tingkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah modul total <code>M = (N - 1) / (k - 1)</code>, sama persis dengan rumus pohon MUX.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membangun DEMUX <code>1:64</code> dari modul <code>1:8</code> (seperti <code>SN74LS138</code>) membutuhkan <code>M = (64-1)/(8-1) = 9</code> chip (1 chip akar + 8 chip daun). Latihan: Hitung jumlah chip <code>1:4</code> untuk membentuk <code>1:64</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pohon simetris penuh ketika <code>N = k^L</code>. Sumber: Roth &amp; Kinney (2014), Unit 9.2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.E (Analisis kedalaman pohon dan pertumbuhan tunda logaritmik); mengarah ke Bab 10.B (Pemetaan pin alamat MSB ke akar dan LSB ke daun).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung 1 modul akar yang mendistribusikan sinyal enable ke modul daun.</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan pin alamat MSB ke akar dan LSB ke daun</h3></summary>
  <p><strong>Catatan:</strong> Mengatur urutan bit alamat selektor pada pohon DEMUX agar indeks keluaran <code>Y_0..Y_{N-1}</code> berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengatur urutan bit alamat selektor pada pohon DEMUX agar indeks keluaran <code>Y_0..Y_{N-1}</code> berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>MSB mengendalikan tahap akar untuk memilih modul daun; LSB bersama mengendalikan kanal lokal di dalam setiap modul daun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <code>1:64</code> berbasis <code>1:8</code>: <code>A_5, A_4, A_3</code> masuk ke chip akar; <code>A_2, A_1, A_0</code> diparalelkan ke kedelapan chip daun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indeks keluaran global = <code>(kode_akar) * k + (kode_daun)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat <code>A_5..A_0 = 101011_2</code> (43), akar mengaktifkan modul daun ke-5 (<code>101_2</code>) dan daun mengaktifkan kanal lokal ke-3 (<code>011_2</code>): <code>5*8 + 3 = 43</code>. Latihan: Tentukan pasangan (modul, kanal lokal) untuk alamat desimal 29.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengalamatan memori non-kontigu atau address aliasing. Sumber: Mano &amp; Ciletti (2018), Bab 4.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.A (Rumus umum ekspansi pohon DEMUX simetris); mengarah ke Bab 10.C (Rancangan pohon DEMUX 1:32 dari empat SN74LS138 + SN74LS139).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan LSB ke akar dan MSB ke daun sehingga urutan keluaran melompat-lompat tidak berurutan.</p>
  </details>

  <details>
  <summary><h3>C. Rancangan pohon DEMUX 1:32 dari empat SN74LS138 + SN74LS139</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan satu <code>SN74LS139</code> (paruh A) sebagai akar dan empat <code>SN74LS138</code> sebagai daun untuk membangun <code>DEMUX 1:32</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengintegrasikan satu <code>SN74LS139</code> (paruh A) sebagai akar dan empat <code>SN74LS138</code> sebagai daun untuk membangun <code>DEMUX 1:32</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Penyelarasan aktif-rendah antar-tingkat; penghematan inverter berkat pin enable <code>G_{2A}'</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran aktif-rendah <code>Y_0'..Y_3'</code> dari <code>SN74LS139</code> langsung dihubungkan ke pin <code>G_{2A}'</code> keempat <code>SN74LS138</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alamat <code>A_4, A_3</code> masuk ke akar <code>SN74LS139</code>; <code>A_2, A_1, A_0</code> ke seluruh <code>SN74LS138</code>; sinyal data <code>D</code> masuk ke <code>G_{2B}'</code> seluruh <code>SN74LS138</code> (atau ke <code>G'</code> akar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>D</code> dimasukkan ke <code>G'</code> akar, hanya 1 modul daun yang aktif pada satu waktu dan meneruskan sinyal data tersebut ke kanal terpilih. Latihan: Periksa nilai logika seluruh 32 keluaran saat <code>A_4..A_0 = 10010_2</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Kombinasi 5 chip 16-pin yang ringkas dan umum dijumpai pada dekode alamat periferal. Sumber: Texas Instruments SN74LS138 &amp; SN74LS139 datasheets.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.B (Pemetaan pin alamat MSB ke akar dan LSB ke daun); mengarah ke Bab 10.D (Beban fan-out bus alamat pada tahap daun).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan keluaran aktif-rendah akar ke pin enable aktif-tinggi <code>G_1</code> daun sehingga justru 3 modul daun aktif sekaligus dan 1 modul mati.</p>
  </details>

  <details>
  <summary><h3>D. Beban fan-out bus alamat pada tahap daun</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sinyal selektor bersama pada tahap daun mampu menggerakkan seluruh modul daun tanpa degradasi level tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan sinyal selektor bersama pada tahap daun mampu menggerakkan seluruh modul daun tanpa degradasi level tegangan.</p>
  <h4>Poin bahasan</h4>
  <p>Akumulasi arus input pada bus <code>A_0, A_1, A_2</code>; perhitungan ambang fan-out TTL.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <code>DEMUX 1:64</code> (8 modul daun <code>SN74LS138</code>), setiap jalur LSB menggerakkan 8 input secara paralel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: <code>8 * I_{IL(LS138)} = 8 * 0,4 mA = 3,2 mA</code>. Pastikan driver bus sanggup mengalirkan arus minimal <code>3,2 mA</code> (aman bagi output LS-TTL ber-<code>I_OL = 8,0 mA</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila sistem diperluas menjadi 32 modul daun (<code>1:256</code>), beban mencapai <code>12,8 mA</code> yang melampaui batas <code>8,0 mA</code> sehingga wajib diberi buffer. Latihan: Hitung jumlah maksimum chip daun LS138 yang boleh didorong langsung oleh satu output standar LS-TTL.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan DC tunak; kapasitansi jalur panjang tidak dibahas. Sumber: Texas Instruments SN74LS138 datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.C (Rancangan pohon DEMUX 1:32 dari empat SN74LS138 + SN74LS139); mengarah ke Bab 10.E (Perbandingan tunda pohon DEMUX vs beban aktif tunggal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk puluhan chip dekoder paralel pada satu bus mikrokontroler tanpa menghitung total arus fan-out.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan tunda pohon DEMUX vs beban aktif tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi tunda propagasi sinyal data <code>D</code> ketika dimasukkan di akar dibanding langsung diparalelkan ke seluruh daun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi tunda propagasi sinyal data <code>D</code> ketika dimasukkan di akar dibanding langsung diparalelkan ke seluruh daun.</p>
  <h4>Poin bahasan</h4>
  <p>Injeksi data di akar (tunda = <code>t_{akar} + t_{daun}</code>) vs injeksi data langsung di daun (tunda = <code>t_{daun}</code> setelah alamat stabil).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>t_{pd(root->out)}</code> umumnya lebih lama sekitar satu kali tunda gerbang dibanding <code>t_{pd(leaf->out)}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekomendasi: apabila alamat berubah jauh sebelum sinyal data/strobe tiba, masukkan strobe di pin enable daun untuk jalur respon tercepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada decodering tulis bus prosesor, alamat <code>A_0..A_5</code> stabil lebih awal; sinyal <code>WR'</code> diinjeksikan di daun sehingga respons lebih singkat sekitar 15 ns. Latihan: Bandingkan kedua skema untuk kebutuhan distribusi pulsa berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan titik injeksi sinyal enable/data. Sumber: Mano &amp; Ciletti (2018), Bab 4.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.D (Beban fan-out bus alamat pada tahap daun); mengarah ke Bab 11.A (Teorema Ekspansi Shannon untuk sintesis MUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pulsa data cepat di akar sambil mengabaikan penjumlahan tunda dua chip berurutan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Realisasi Fungsi Logika dengan MUX (Ekspansi Shannon Langsung)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metode sistematis merealisasikan sembarang fungsi Boolean n-variabel menggunakan MUX 2^n:1 atau MUX 2^{n-1}:1 berdasarkan Teorema Ekspansi Shannon.</p>

  <details>
  <summary><h3>A. Teorema Ekspansi Shannon untuk sintesis MUX</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus ekspansi Shannon terhadap satu hingga <code>k</code> variabel selektor sebagai dasar matematis generator fungsi MUX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus ekspansi Shannon terhadap satu hingga <code>k</code> variabel selektor sebagai dasar matematis generator fungsi MUX.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kofaktor positif <code>F_x</code> dan kofaktor negatif <code>F_{x'}</code>; perumuman untuk banyak variabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>F(x_1, x_2, ..., x_n) = x_1' * F(0, x_2, ..., x_n) + x_1 * F(1, x_2, ..., x_n)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi penuh terhadap <code>k</code> variabel selektor menghasilkan <code>2^k</code> kofaktor yang langsung menjadi masukan data <code>I_0..I_{2^k-1}</code> MUX <code>2^k:1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspansi <code>F(A,B,C) = A'B + AC'</code> terhadap <code>A</code> memberi <code>F(0,B,C)=B</code> dan <code>F(1,B,C)=C'</code>, langsung cocok untuk MUX 2:1 (<code>S=A, I_0=B, I_1=C'</code>). Latihan: Ekspansikan <code>F = AB + BC' + A'C</code> terhadap variabel <code>B</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penerapan konstruktif di MUX; teori pembuktian formal terdapat pada Buku 27. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10.E (Perbandingan tunda pohon DEMUX vs beban aktif tunggal); mengarah ke Bab 11.B (Pemetaan langsung fungsi n-variabel ke MUX 2^n:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai variabel sisa menjadi 0 atau 1 secara keliru saat menyusun kofaktor terhadap <code>x_1</code>.</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan langsung fungsi n-variabel ke MUX 2^n:1</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh kolom tabel kebenaran fungsi ke masukan data MUX <code>2^n:1</code> tanpa gerbang tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan seluruh kolom tabel kebenaran fungsi ke masukan data MUX <code>2^n:1</code> tanpa gerbang tambahan.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan satu-ke-satu antara minterm <code>m_i</code> dan nilai konstanta <code>I_i in {0, 1}</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris <code>i</code> pada tabel kebenaran fungsi menentukan logika tetap <code>I_i = F(i)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: pasang <code>n</code> variabel ke <code>S_{n-1}..S_0</code>; ikat <code>I_i</code> ke <code>VCC</code> bila <code>i in ON(F)</code> dan ke <code>GND</code> bila <code>i not in ON(F)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi mayoritas 3 variabel <code>Sigma m(3,5,6,7)</code> menggunakan MUX 8:1 dengan <code>I_3=I_5=I_6=I_7=1</code> dan sisanya <code>0</code>. Latihan: Tentukan koneksi pin <code>I_0..I_7</code> untuk fungsi <code>Sigma m(1,2,4,7)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Paling mudah diprogram ulang namun boros ukuran MUX dibandingkan metode reduksi <code>2^{n-1}:1</code>. Sumber: Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.A (Teorema Ekspansi Shannon untuk sintesis MUX); mengarah ke Bab 11.C (Reduksi satu variabel: fungsi n-variabel ke MUX 2^{n-1}:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengikat urutan masukan sehingga <code>m_1</code> terpasang ke <code>I_4</code> akibat kebingungan urutan MSB/LSB.</p>
  </details>

  <details>
  <summary><h3>C. Reduksi satu variabel: fungsi n-variabel ke MUX 2^{n-1}:1</h3></summary>
  <p><strong>Catatan:</strong> Menghemat separuh ukuran MUX dengan meletakkan <code>n-1</code> variabel pada selektor dan 1 variabel sisa pada masukan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghemat separuh ukuran MUX dengan meletakkan <code>n-1</code> variabel pada selektor dan 1 variabel sisa pada masukan data.</p>
  <h4>Poin bahasan</h4>
  <p>Empat nilai mungkin untuk setiap pasangan baris: <code>0, 1, X, X'</code>; tabel pencocokan cepat (implementation table).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misal <code>X = LSB</code>. Untuk tiap pasangan <code>(2i, 2i+1)</code>: (0,0) -> <code>0</code>; (1,1) -> <code>1</code>; (0,1) -> <code>X</code>; (1,0) -> <code>X'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan metode ini, fungsi 3 variabel cukup memakai MUX <code>4:1</code>; fungsi 4 variabel cukup memakai MUX <code>8:1</code> (<code>SN74LS151</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>F(A,B,C) = Sigma m(1,2,6,7)</code> dengan <code>S_1=A, S_0=B</code>: pasangan <code>(0,1)</code> memberi <code>I_0=C</code>; <code>(2,3)</code> memberi <code>I_1=C'</code>; <code>(4,5)</code> memberi <code>I_2=0</code>; <code>(6,7)</code> memberi <code>I_3=1</code>. Latihan: Rancang <code>Sigma m(0,1,3,4,6,7)</code> pada MUX 4:1.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan variabel sisa adalah LSB agar pengelompokan baris berpasangan berurutan. Sumber: Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.B (Pemetaan langsung fungsi n-variabel ke MUX 2^n:1); mengarah ke Bab 11.D (Penggunaan tabel implementasi (implementation table) untuk variabel bukan LSB).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar aturan <code>X</code> dan <code>X'</code> sehingga keluaran untuk pasangan <code>(1,0)</code> diberi nilai <code>X</code>.</p>
  </details>

  <details>
  <summary><h3>D. Penggunaan tabel implementasi (implementation table) untuk variabel bukan LSB</h3></summary>
  <p><strong>Catatan:</strong> Menentukan masukan data MUX ketika variabel yang dipindahkan ke sisi data adalah MSB atau variabel tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan masukan data MUX ketika variabel yang dipindahkan ke sisi data adalah MSB atau variabel tengah.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks 2 baris (<code>V'</code> dan <code>V</code>) dan <code>2^{n-1}</code> kolom; penandaan minterm fungsi di dalam matriks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris atas memuat semua minterm saat <code>V=0</code>; baris bawah memuat semua minterm saat <code>V=1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap kolom: tidak ada dilingkari -> <code>0</code>; keduanya dilingkari -> <code>1</code>; hanya atas -> <code>V'</code>; hanya bawah -> <code>V</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>F(A,B,C) = Sigma m(1,3,5,6)</code> dengan <code>A</code> di masukan data (<code>S_1=B, S_0=C</code>): kolom <code>00:(0,4)</code>=kosong (<code>0</code>); <code>01:(1,5)</code>=keduanya (<code>1</code>); <code>10:(2,6)</code>=bawah (<code>A</code>); <code>11:(3,7)</code>=atas (<code>A'</code>). Latihan: Ulangi untuk <code>B</code> di masukan data.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik Mano klasik yang menghilangkan keharusan menulis ulang tabel kebenaran penuh. Sumber: Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.C (Reduksi satu variabel: fungsi n-variabel ke MUX 2^{n-1}:1); mengarah ke Bab 11.E (Pemilihan variabel sisa untuk meminimalkan gerbang eksternal).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan indeks minterm ke kolom yang salah akibat lupa menukar urutan bobot bit selektor.</p>
  </details>

  <details>
  <summary><h3>E. Pemilihan variabel sisa untuk meminimalkan gerbang eksternal</h3></summary>
  <p><strong>Catatan:</strong> Memilih variabel mana yang diletakkan di masukan data agar kebutuhan inverter eksternal paling sedikit (bahkan nol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih variabel mana yang diletakkan di masukan data agar kebutuhan inverter eksternal paling sedikit (bahkan nol).</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan jumlah kemunculan <code>V'</code> pada tiap kandidat variabel sisa; pemanfaatan kondisi <em>don't care</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi ideal memiliki semua masukan <code>I_i in {0, 1, V}</code> tanpa membutuhkan <code>V'</code> sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketiga/keempat kandidat variabel menggunakan tabel implementasi lalu pilih yang memiliki jumlah <code>V'</code> (atau jumlah gerbang sisa) terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk <code>F(A,B,C) = Sigma m(1,3,5,6)</code>, memindahkan <code>A</code> memberi satu <code>A'</code>, sementara memindahkan <code>C</code> perlu diperiksa apakah menghasilkan <code>C'</code> lebih banyak atau lebih sedikit. Latihan: Cari variabel sisa terbaik untuk <code>Sigma m(0,1,2,5,7)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penghematan 1 inverter atau pengurangan ukuran MUX. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.D (Penggunaan tabel implementasi (implementation table) untuk variabel bukan LSB); mengarah ke Bab 12.A (Konsep Variable-Entered Map (VEM) sebagai masukan MUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memindahkan LSB secara otomatis tanpa memeriksa apakah memilih MSB menghilangkan inverter eksternal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Reduksi Ukuran MUX untuk Fungsi Logika (Variable-Entered Mapping)</h2></summary>
<p><strong>Catatan:</strong> Bab ini melampaui reduksi 1 variabel dengan menggunakan Variable-Entered Mapping (VEM) agar fungsi 4–5 variabel dapat diwujudkan dengan MUX yang jauh lebih kecil.</p>

  <details>
  <summary><h3>A. Konsep Variable-Entered Map (VEM) sebagai masukan MUX</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan ekspresi Boolean 2 variabel (bukan hanya 0/1/X/X') sebagai entri sel peta untuk menggerakkan masukan MUX <code>2^{n-2}:1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan ekspresi Boolean 2 variabel (bukan hanya 0/1/X/X') sebagai entri sel peta untuk menggerakkan masukan MUX <code>2^{n-2}:1</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: fungsi 4 variabel <code>F(A,B,C,D)</code> dipetakan ke MUX <code>4:1</code> dengan <code>S_1=A, S_0=B</code> dan entri <code>I_i(C,D)</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kanal <code>I_i</code> menjadi fungsi Boolean 2 variabel dari <code>(C, D)</code> yang disederhanakan secara mandiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: kelompokkan tabel kebenaran 16 baris menjadi 4 blok masing-masing 4 baris; sederhanakan setiap blok 4 baris menjadi SOP minimum <code>I_i(C,D)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok <code>AB=00</code> berisi <code>m_1, m_3</code> -> <code>I_0 = D</code>; blok <code>AB=01</code> berisi <code>m_4, m_5, m_7</code> -> <code>I_1 = C' + D</code>. Latihan: Hitung <code>I_2</code> dan <code>I_3</code> untuk <code>Sigma m(1,3,4,5,7,8,10,12,13,14,15)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada penggabungan hingga 2 variabel sisa di sisi data agar rangkaian tambahan tetap sederhana. Sumber: Floyd (2015), Bab 4 &amp; 6; Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11.E (Pemilihan variabel sisa untuk meminimalkan gerbang eksternal); mengarah ke Bab 12.B (Berbagi gerbang prapemrosesan antar-kanal masukan MUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan penyederhanaan kofaktor <code>I_i(C,D)</code> sehingga merakit terlalu banyak gerbang eksternal di depan MUX.</p>
  </details>

  <details>
  <summary><h3>B. Berbagi gerbang prapemrosesan antar-kanal masukan MUX</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi total jumlah gerbang di depan MUX dengan menggunakan kembali hasil ekspresi <code>C'D</code> atau <code>C+D</code> di lebih dari satu kanal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengurangi total jumlah gerbang di depan MUX dengan menggunakan kembali hasil ekspresi <code>C'D</code> atau <code>C+D</code> di lebih dari satu kanal.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi suku bersama (common subexpression) di antara <code>I_0..I_{k-1}</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <code>I_0 = C + D</code> dan <code>I_2 = (C + D)'</code>, cukup satu gerbang OR dan satu inverter (NOR).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit daftar <code>I_i</code>: tandai ekspresi duplikat dan negasi langsung antar-kanal sebelum menggambar skema.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi paritas 4 variabel <code>A xor B xor C xor D</code> pada MUX 4:1 hanya butuh <code>I_0 = I_3 = C xor D</code> dan <code>I_1 = I_2 = (C xor D)'</code> (total 1 XOR + 1 NOT!). Latihan: Terapkan pembagian ekspresi pada fungsi 4 variabel pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memanfaatkan gerbang logika dasar sebelum MUX. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.A (Konsep Variable-Entered Map (VEM) sebagai masukan MUX); mengarah ke Bab 12.C (Pemanfaatan kondisi don&#x27;t care pada entri masukan MUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun empat gerbang XOR terpisah untuk masing-masing kanal paritas padahal cukup satu buah.</p>
  </details>

  <details>
  <summary><h3>C. Pemanfaatan kondisi don&#x27;t care pada entri masukan MUX</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan minterm <em>don't care</em> (<code>d</code>) di dalam masing-masing kofaktor untuk memaksa masukan menjadi konstanta 0, 1, atau satu variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan minterm <em>don't care</em> (<code>d</code>) di dalam masing-masing kofaktor untuk memaksa masukan menjadi konstanta 0, 1, atau satu variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan <code>d</code> sebagai 0 atau 1 secara independen pada tiap kolom blok masukan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi <code>d</code> yang tepat dapat menghilangkan gerbang eksternal seluruhnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan: pada blok <code>(V, d)</code>, tetapkan <code>d = 1</code> jika ingin entri menjadi <code>1</code> (bila pasangan satu lagi = <code>1</code>), atau <code>d = 0</code> bila ingin menjadi <code>0</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok <code>(m_8=1, m_9=d)</code> langsung disederhanakan menjadi <code>I_4 = 1</code> tanpa perlu kabel ke variabel <code>D</code>. Latihan: Sederhanakan pasangan <code>(d, 0)</code> dan <code>(1, d)</code> menjadi konstanta paling ringkas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan nilai yang dipilih untuk <code>d</code> tidak melanggar syarat sistem luar. Sumber: Mano &amp; Ciletti (2018), Bab 3.6 &amp; 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.B (Berbagi gerbang prapemrosesan antar-kanal masukan MUX); mengarah ke Bab 12.D (Analisis titik impas: MUX kecil + gerbang vs MUX besar tanpa gerbang).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan semua kondisi <code>d</code> menjadi 0 secara seragam sehingga melewatkan peluang penyederhanaan menjadi konstanta 1 atau variabel tunggal.</p>
  </details>

  <details>
  <summary><h3>D. Analisis titik impas: MUX kecil + gerbang vs MUX besar tanpa gerbang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jumlah IC dan tunda propagasi antara menggunakan MUX 4:1 + gerbang luar vs satu MUX 8:1 atau 16:1 murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jumlah IC dan tunda propagasi antara menggunakan MUX 4:1 + gerbang luar vs satu MUX 8:1 atau 16:1 murni.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria total jumlah paket IC, total biaya pin, dan kemudahan modifikasi di lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gerbang eksternal menuntut lebih dari 1 IC tambahan, sering kali satu IC MUX lebih besar justru lebih ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <code>N_{IC}</code> dan <code>t_{pd,total}</code> kedua alternatif pada tabel perbandingan 2 opsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi 4 variabel acak yang butuh 2 gerbang OR + 1 AND + 1 NOT di depan MUX 4:1 (total 3 IC) jauh lebih ringkas memakai 1 IC <code>SN74LS151</code> (total 1 IC). Latihan: Evaluasi titik impas pada fungsi paritas 4 variabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan fokus pada metrik rekayasa fisik dan waktu tunda. Sumber: Harris &amp; Harris (2021), Bab 2.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.C (Pemanfaatan kondisi don&#x27;t care pada entri masukan MUX); mengarah ke Bab 12.E (Sintesis fungsi simetris dan paritas dengan MUX bertingkat).</p>
  <h4>Kesalahan umum</h4>
  <p>Terobsesi mengecilkan ukuran MUX hingga jumlah IC gerbang eksternal menjadi lebih banyak daripada memakai MUX lebih besar.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis fungsi simetris dan paritas dengan MUX bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Merancang fungsi paritas dan mayoritas secara rapi dengan memanfaatkan keteraturan masukan MUX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang fungsi paritas dan mayoritas secara rapi dengan memanfaatkan keteraturan masukan MUX.</p>
  <h4>Poin bahasan</h4>
  <p>Keterkaitan kuat antara fungsi paritas dan pembalikan sinyal pada pasangan kanal berurutan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada paritas ganjil/genap, tiap blok masukan hanya berupa <code>X</code> atau <code>X'</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun selektor dari variabel berurutan; isi kanal menurut paritas bobot Hamming indeks alamat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi paritas genap 4 variabel pada <code>SN74LS151</code> (<code>S = A,B,C</code>) cukup menghubungkan <code>D</code> ke <code>I_0, I_3, I_5, I_6</code> dan <code>D'</code> ke <code>I_1, I_2, I_4, I_7</code>. Latihan: Susun koneksi untuk paritas ganjil 4 variabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung untuk pemeriksa paritas (parity generator/checker) skala kecil. Sumber: Floyd (2015), Bab 6.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.D (Analisis titik impas: MUX kecil + gerbang vs MUX besar tanpa gerbang); mengarah ke Bab 13.A (Implementasi fungsi multi-keluaran dengan MUX ganda (SN74LS153)).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengklasifikasikan bobot Hamming alamat indeks 3 (<code>011_2</code> = genap, 2 angka satu) sebagai ganjil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Realisasi Fungsi Multi-Keluaran dan Pembandingan dengan ROM/PLA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan MUX paralel untuk fungsi multi-keluaran sekaligus menetapkan batas ketika perancangan beralih ke ROM atau PLA/PAL.</p>

  <details>
  <summary><h3>A. Implementasi fungsi multi-keluaran dengan MUX ganda (SN74LS153)</h3></summary>
  <p><strong>Catatan:</strong> Membangun dua fungsi 3-variabel yang berbagi variabel masukan menggunakan satu IC <code>SN74LS153</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun dua fungsi 3-variabel yang berbagi variabel masukan menggunakan satu IC <code>SN74LS153</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh klasik: penjumlah penuh (Full Adder) dengan keluaran <code>Sum</code> dan <code>Carry-out</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <code>S_1 = A, S_0 = B</code>, variabel sisa <code>C_{in}</code> dihubungkan ke masukan kedua paruh 4:1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>Sum</code>: <code>I_0=C_{in}, I_1=C_{in}', I_2=C_{in}', I_3=C_{in}</code>. <code>C_{out}</code>: <code>I_0=0, I_1=C_{in}, I_2=C_{in}, I_3=1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu <code>SN74LS153</code> ditambah 1 inverter menghasilkan Full Adder lengkap tanpa gerbang XOR/AND/OR terpisah. Latihan: Rancang pengurang penuh (Full Subtractor: <code>Diff</code> dan <code>Borrow</code>) pada satu <code>SN74LS153</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada 2 fungsi 3-variabel per paket; skala lebih besar beralih ke ROM/PLA. Sumber: Roth &amp; Kinney (2014), Unit 9.1.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12.E (Sintesis fungsi simetris dan paritas dengan MUX bertingkat); mengarah ke Bab 13.B (Generator fungsi terprogram (configurable lookup) berbasis MUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara koneksi kanal <code>I_0</code> dan <code>I_3</code> pada fungsi <code>Carry-out</code> sehingga hasil <code>1+1+1</code> bernilai 0.</p>
  </details>

  <details>
  <summary><h3>B. Generator fungsi terprogram (configurable lookup) berbasis MUX</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep LUT (Look-Up Table) pada FPGA modern yang secara logika bekerja identik dengan pohon MUX berbasis sel SRAM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep LUT (Look-Up Table) pada FPGA modern yang secara logika bekerja identik dengan pohon MUX berbasis sel SRAM.</p>
  <h4>Poin bahasan</h4>
  <p>Bit konfigurasi disimpan pada <code>I_0..I_{2^k-1}</code>; masukan variabel bertindak sebagai alamat selektor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>k-LUT</code> = MUX <code>2^k:1</code> dengan <code>2^k</code> bit memori konfigurasi (contoh: 4-LUT = MUX 16:1 + 16 sel memori).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengubah fungsi logika, cukup muat ulang vektor kebenaran <code>2^k</code> bit ke pin data tanpa mengubah pengkabelan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu 4-LUT mampu mewujudkan sembarang satu dari <code>2^{16} = 65.536</code> fungsi Boolean 4 variabel. Latihan: Hitung jumlah fungsi berbeda yang mampu diwujudkan oleh satu 3-LUT.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar arsitektur kombinasional LUT saja; routing interkoneksi FPGA tidak dibahas. Sumber: Harris &amp; Harris (2021), Bab 5.6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.A (Implementasi fungsi multi-keluaran dengan MUX ganda (SN74LS153)); mengarah ke Bab 13.C (Perbandingan teknis: MUX vs Dekoder+OR vs ROM).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran tabel konfigurasi tumbuh linear terhadap jumlah input, padahal tumbuh eksponensial <code>2^k</code>.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan teknis: MUX vs Dekoder+OR vs ROM</h3></summary>
  <p><strong>Catatan:</strong> Memilih blok kombinasional paling efisien antara MUX, dekoder eksternal, dan ROM sesuai jumlah keluaran <code>m</code> dan input <code>n</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih blok kombinasional paling efisien antara MUX, dekoder eksternal, dan ROM sesuai jumlah keluaran <code>m</code> dan input <code>n</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan jumlah IC, konsumsi daya, skalabilitas keluaran, dan fleksibilitas pembaruan fungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <code>m = 1</code> keluaran, MUX biasanya paling ringkas; untuk <code>m >= 4</code> keluaran yang sama-sama padat, ROM jauh lebih efisien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel keputusan: 1–2 keluaran &amp; <code>n &lt;= 4</code> -> MUX; 2–4 keluaran renggang -> Dekoder+NAND; <code>m >= 4</code> atau <code>n >= 5</code> padat -> ROM/PLA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah kode BCD 4-bit ke 7-segmen (<code>n=4, m=7</code>) jauh lebih efisien dengan satu dekoder khusus (<code>SN74LS47</code>) atau ROM kecil daripada 7 buah <code>SN74LS151</code>. Latihan: Tentukan pilihan terbaik untuk tabel konversi Gray-to-Binary 4-bit (<code>n=4, m=4</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam ROM ada di Buku 31 dan PLA/PAL di Buku 32. Sumber: Mano &amp; Ciletti (2018), Bab 7.5–7.7.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.B (Generator fungsi terprogram (configurable lookup) berbasis MUX); mengarah ke Bab 13.D (Mekanisme pemilihan fungsi ALU sederhana menggunakan MUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun dekoder 7-segmen dengan 7 IC MUX terpisah padahal satu IC khusus sudah tersedia.</p>
  </details>

  <details>
  <summary><h3>D. Mekanisme pemilihan fungsi ALU sederhana menggunakan MUX</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan MUX sebagai pemilih keluaran operasi (AND, OR, XOR, penjumlahan) pada satu irisan bit ALU (1-bit ALU slice).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan MUX sebagai pemilih keluaran operasi (AND, OR, XOR, penjumlahan) pada satu irisan bit ALU (1-bit ALU slice).</p>
  <h4>Poin bahasan</h4>
  <p>Seluruh unit operasi menghitung secara paralel; MUX 4:1 memilih satu hasil berdasarkan kode <code>OpCode[1:0]</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>OpCode = 00</code> (AND), <code>01</code> (OR), <code>10</code> (XOR), <code>11</code> (Sum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsitektur paralel: tunda ALU = <code>max(t_{unit}) + t_{MUX4:1}</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan <code>A=1, B=1</code> dan <code>OpCode=10</code>, meskipun gerbang AND menghasilkan 1 dan OR menghasilkan 1, MUX hanya meloloskan hasil XOR (= 0). Latihan: Rancang pemilihan 8 operasi dengan <code>OpCode[2:0]</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada blok pemilih MUX; perancangan carry-lookahead adder di luar cakupan buku ini. Sumber: Harris &amp; Harris (2021), Bab 5.2.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.C (Perbandingan teknis: MUX vs Dekoder+OR vs ROM); mengarah ke Bab 13.E (Batas perancangan kombinasi MUX menuju PLA/PAL/CPLD).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira MUX mematikan daya unit operasi yang tidak dipilih secara otomatis; kenyataannya unit tetap aktif kecuali di-gating.</p>
  </details>

  <details>
  <summary><h3>E. Batas perancangan kombinasi MUX menuju PLA/PAL/CPLD</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria transisi desain ketika kerumitan fungsi logika melampaui kelayakan solusi MUX diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan kriteria transisi desain ketika kerumitan fungsi logika melampaui kelayakan solusi MUX diskret.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator kelelahan desain: &gt; 4 IC MUX, &gt; 6 variabel input, kebutuhan banyak produk bersama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria eskalasi: beralih ke logika terprogram (Buku 32) saat kepadatan gerbang, daya, atau biaya routing PCB meningkat tajam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist evaluasi: (1) jumlah input <code>n</code>, (2) jumlah output <code>m</code>, (3) frekuensi perubahan spesifikasi logika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem kontrol industri dengan 10 sensor masukan dan 6 keluaran aktuator langsung diarahkan ke CPLD/mikrokontroler daripada merangkai pohon MUX 1024:1. Latihan: Identifikasi 2 proyek yang wajib bermigrasi dari MUX ke ROM/PLA.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan batas akhir fungsi MUX dengan buku lanjutan Buku 31 dan 32. Sumber: Roth &amp; Kinney (2014), Unit 9.6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.D (Mekanisme pemilihan fungsi ALU sederhana menggunakan MUX); mengarah ke Bab 14.A (Perutean bus 8-bit dan 16-bit menggunakan MUX paralel).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rancangan 8-variabel pada puluhan IC TTL diskret yang rentan kegagalan solder dan tunda tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Data Routing, Bus Lebar-Kata, dan Seleksi Jalur Komunikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan MUX dan DEMUX secara praktis pada perutean data (data routing) bus paralel, pemilihan sumber register, dan arbitrase jalur tunggal.</p>

  <details>
  <summary><h3>A. Perutean bus 8-bit dan 16-bit menggunakan MUX paralel</h3></summary>
  <p><strong>Catatan:</strong> Menyusun beberapa IC <code>SN74LS157</code> untuk memilih satu dari dua sumber bus kata lebar (8-bit atau 16-bit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun beberapa IC <code>SN74LS157</code> untuk memilih satu dari dua sumber bus kata lebar (8-bit atau 16-bit).</p>
  <h4>Poin bahasan</h4>
  <p>Penyelarasan jalur selektor <code>S</code> dan enable <code>E'</code> bersama; pemisahan warna/label bus pada skema.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bus selebar <code>W</code> bit dari 2 sumber, dibutuhkan <code>ceil(W / 4)</code> IC <code>SN74LS157</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beban jalur selektor <code>S</code> = jumlah chip dikali arus input selektor tiap chip (<code>0,4 mA</code> LS-TTL).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bus 16-bit menggunakan 4 buah <code>SN74LS157</code>; beban total jalur <code>S</code> = <code>1,6 mA</code> (sangat aman untuk 1 driver standar LS). Latihan: Hitung jumlah chip dan beban arus selektor untuk bus 32-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengalihan searah (unidirectional); bus dua arah (bidirectional) membutuhkan transceiver. Sumber: Floyd (2015), Bab 6.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13.E (Batas perancangan kombinasi MUX menuju PLA/PAL/CPLD); mengarah ke Bab 14.B (Pemilihan sumber tampilan 7-segmen berbasis multiplexing waktu).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan beban arus selektor atau enable ketika jumlah chip paralel bertambah menjadi puluhan.</p>
  </details>

  <details>
  <summary><h3>B. Pemilihan sumber tampilan 7-segmen berbasis multiplexing waktu</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan MUX 4:1 paralel dan DEMUX 1:4 untuk bergantian menampilkan 4 digit angka menggunakan satu dekoder tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan MUX 4:1 paralel dan DEMUX 1:4 untuk bergantian menampilkan 4 digit angka menggunakan satu dekoder tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Skema hemat pin: 4 digit BCD masuk ke MUX 4:1 (4-bit), keluaran ke satu dekoder 7-segmen, dan DEMUX 1:4 menyalakan anoda/katoda digit aktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur alamat 2-bit <code>SEL[1:0]</code> menyinkronkan MUX (sumber data) dan DEMUX (digit aktif) secara serentak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Frekuensi pemindaian minimum agar bebas kedip (flicker-free): <code>f_{scan} >= 50 Hz</code> per digit (<code>>= 200 Hz</code> clock selektor untuk 4 digit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada alamat <code>01_2</code>, data BCD puluhan dipilih MUX dan hanya transistor penggerak digit puluhan yang diaktifkan DEMUX. Latihan: Hitung frekuensi clock pemindaian minimum untuk tampilan 8 digit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang rangkaian transistor penggerak daya maupun resistor pembatas arus segmen LED secara mendalam. Sumber: Floyd (2015), Bab 6.8; Texas Instruments SN74LS47 datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.A (Perutean bus 8-bit dan 16-bit menggunakan MUX paralel); mengarah ke Bab 14.C (Penggunaan MUX sebagai pemilih jalur uji dan loopback diagnostik).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalakan dua digit berbeda pada waktu bersamaan karena ketidakcocokan urutan alamat MUX dan DEMUX (ghosting).</p>
  </details>

  <details>
  <summary><h3>C. Penggunaan MUX sebagai pemilih jalur uji dan loopback diagnostik</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan MUX 2:1 di antara blok pengirim dan penerima untuk mengalihkan sistem antara mode operasi normal dan mode uji diri (loopback).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan MUX 2:1 di antara blok pengirim dan penerima untuk mengalihkan sistem antara mode operasi normal dan mode uji diri (loopback).</p>
  <h4>Poin bahasan</h4>
  <p>Isolasi sinyal luar saat pengujian; penyuntikan pola uji terkendali melalui kanal cadangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>TEST = 0</code> -> jalur data normal (<code>I_0</code>); <code>TEST = 1</code> -> jalur sinyal diagnostik (<code>I_1</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: pasang MUX 2:1 di titik masukan subsistem; pastikan sinyal <code>TEST</code> di-pull-down agar default sistem selalu ke mode normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada antarmuka sensor kritis, mode <code>TEST=1</code> menyambungkan tegangan logika uji tetap untuk memeriksa respons jalur penerima. Latihan: Rancang blok bypass untuk 4 jalur komunikasi sekaligus memakai satu <code>SN74LS157</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perutean logika digital 2-level. Sumber: Harris &amp; Harris (2021), Bab 2.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.B (Pemilihan sumber tampilan 7-segmen berbasis multiplexing waktu); mengarah ke Bab 14.D (Arsitektur perutean ganda MUX-ke-DEMUX (saluran tunggal berbagi)).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin <code>TEST</code> mengambang saat beroperasi di lapangan sehingga perangkat berpindah ke mode uji secara acak.</p>
  </details>

  <details>
  <summary><h3>D. Arsitektur perutean ganda MUX-ke-DEMUX (saluran tunggal berbagi)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan <code>n</code> sumber data di sisi kirim ke <code>n</code> tujuan di sisi terima melalui hanya satu kawat jalur data tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan <code>n</code> sumber data di sisi kirim ke <code>n</code> tujuan di sisi terima melalui hanya satu kawat jalur data tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Sinkronisasi alamat bersama antara MUX pengirim dan DEMUX penerima; pengurangan jumlah kabel jarak pendek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan sinkron: <code>S_{MUX} = S_{DEMUX}</code> sehingga kanal <code>i</code> pengirim selalu terhubung ke kanal <code>i</code> penerima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total kabel minimum = 1 kabel data + <code>ceil(log_2(n))</code> kabel alamat (+ kabel referensi <code>GND</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengirim 8 kanal sinyal digital melewati celah sempit hanya membutuhkan 1 kawat data + 3 kawat alamat + GND = 5 kawat, bukan 9 kawat. Latihan: Hitung penghematan kabel untuk 16 kanal.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi jalur paralel berjarak dekat dalam satu papan/sasis agar skew kabel alamat terkendali. Sumber: Floyd (2015), Bab 6.8 &amp; 6.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.C (Penggunaan MUX sebagai pemilih jalur uji dan loopback diagnostik); mengarah ke Bab 14.E (Proteksi bus dari kondisi konflik dan sinyal mengambang).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jalur kabel alamat tanpa menyambungkan referensi GND bersama antara sisi pengirim dan penerima.</p>
  </details>

  <details>
  <summary><h3>E. Proteksi bus dari kondisi konflik dan sinyal mengambang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan praktik aman perutean agar tidak ada keluaran yang saling bertubrukan atau masukan yang mengambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan praktik aman perutean agar tidak ada keluaran yang saling bertubrukan atau masukan yang mengambang.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan resistor pull-up/pull-down pada jalur selektor; penegasan aturan satu penggerak aktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada TTL LS, masukan mengambang cenderung terbaca sebagai HIGH namun rentan terhadap gangguan elektromagnetik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist keamanan jalur: (1) setiap kanal tak terpakai diikat ke GND/VCC, (2) dua output totem-pole tidak pernah disatukan, (3) batas tegangan dan arus keluaran tidak terlampaui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengikat pin <code>E'</code> ke VCC lewat resistor pull-up <code>4,7 kOhm</code> menjaga bus tetap mati saat mikrokontroler sedang dalam kondisi reset. Latihan: Identifikasi 2 potensi konflik bus pada skema DEMUX ber-enable.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar keselamatan dasar tingkat tegangan rendah 5 V TTL/CMOS. Sumber: Texas Instruments SN74LS151/157/138 datasheets.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.D (Arsitektur perutean ganda MUX-ke-DEMUX (saluran tunggal berbagi)); mengarah ke Bab 15.A (Konversi paralel-ke-seri menggunakan MUX 8:1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung keluaran dua MUX secara langsung untuk menghemat gerbang OR karena salah mengira keluarannya bersifat open-collector.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Konversi Paralel-ke-Seri dan Seri-ke-Paralel Berbasis MUX/DEMUX</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan pasangan MUX dan DEMUX untuk mengubah kata data paralel menjadi aliran bit seri dan merekonstruksinya kembali.</p>

  <details>
  <summary><h3>A. Konversi paralel-ke-seri menggunakan MUX 8:1</h3></summary>
  <p><strong>Catatan:</strong> Mengubah satu byte data paralel (8 bit) menjadi satu aliran bit serial berurutan menggunakan <code>SN74LS151</code> dan pencacah alamat eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah satu byte data paralel (8 bit) menjadi satu aliran bit serial berurutan menggunakan <code>SN74LS151</code> dan pencacah alamat eksternal.</p>
  <h4>Poin bahasan</h4>
  <p>Data paralel <code>D_0..D_7</code> dihubungkan ke <code>I_0..I_7</code>; keluaran pencacah biner 3-bit masuk ke <code>S_0..S_2</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap periode clock <code>T_{clk}</code>, satu bit baru keluar pada pin <code>Z</code> berurutan dari <code>D_0</code> hingga <code>D_7</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu transmisi satu byte = <code>8 * T_{clk} = 8 / f_{clk}</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>f_{clk} = 10 kHz</code>, satu periode bit adalah <code>100 us</code> sehingga 1 byte dikirim dalam <code>800 us</code>. Latihan: Hitung laju bit (bps) jika 1 byte harus selesai terkirim dalam <code>1 ms</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencacah biner (counter) diperlakukan sebagai blok eksternal hitam (lihat Buku 28 untuk rancangan flip-flop internalnya). Sumber: Floyd (2015), Bab 6.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14.E (Proteksi bus dari kondisi konflik dan sinyal mengambang); mengarah ke Bab 15.B (Rekonstruksi seri-ke-paralel dengan DEMUX 1:8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan keluaran data paralel terbalik (MSB ke <code>I_0</code>) sehingga urutan bit serial tidak sesuai protokol LSB-first yang diharapkan.</p>
  </details>

  <details>
  <summary><h3>B. Rekonstruksi seri-ke-paralel dengan DEMUX 1:8</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan kembali setiap bit dari aliran serial ke satu dari delapan jalur tujuan menggunakan <code>SN74LS138</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengarahkan kembali setiap bit dari aliran serial ke satu dari delapan jalur tujuan menggunakan <code>SN74LS138</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Aliran bit serial masuk ke pin data/enable <code>G_1</code>; pencacah penerima sinkron memicu <code>A_0..A_2</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perlu elemen penyimpan (latch/flip-flop eksternal) pada masing-masing keluaran <code>Y_0'..Y_7'</code> agar data paralel tetap bertahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>DEMUX murni hanya mengaktifkan 1 jalur sesaat; tanpa latch penahan, 7 jalur lainnya kembali ke kondisi nonaktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah 1 latch per kanal memungkinkan seluruh 8 bit paralel dibaca stabil setelah 8 pulsa clock selesai. Latihan: Jelaskan apa yang terjadi bila tidak ada elemen penyimpan di keluaran DEMUX.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas kombinasi vs sekuensial: penyimpanan bit membutuhkan latch eksternal. Sumber: Floyd (2015), Bab 6.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.A (Konversi paralel-ke-seri menggunakan MUX 8:1); mengarah ke Bab 15.C (Persyaratan sinkronisasi bingkai (frame) dan urutan bit).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca keluaran DEMUX 1:8 secara langsung sebagai kata paralel 8-bit statis tanpa rangkaian latch penahan.</p>
  </details>

  <details>
  <summary><h3>C. Persyaratan sinkronisasi bingkai (frame) dan urutan bit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlunya sinyal reset/start untuk menjaga agar pencacah pengirim dan penerima berada pada indeks alamat yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perlunya sinyal reset/start untuk menjaga agar pencacah pengirim dan penerima berada pada indeks alamat yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah pergeseran bit (bit slip); penggunaan pulsa sinkronisasi start-of-frame.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika alamat penerima tertinggal 1 indeks (<code>S_{RX} = S_{TX} - 1</code>), seluruh byte akan terputar (rotated) dan salah dibaca.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: kirim pulsa reset bersama sebelum bit <code>D_0</code> dimulai, atau sisipkan bit penanda awal (start bit) untuk memicu pencacah penerima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila pengirim di <code>I_3</code> sementara penerima di <code>Y_2'</code>, data <code>00001000_2</code> terbaca sebagai <code>00000100_2</code>. Latihan: Hitung kesalahan nilai desimal byte jika terjadi pergeseran 1 bit ke kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tingkat sistem tanpa protokol UART/SPI penuh. Sumber: Harris &amp; Harris (2021), Bab 7 &amp; 8 (konsep antarmuka serial).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.B (Rekonstruksi seri-ke-paralel dengan DEMUX 1:8); mengarah ke Bab 15.D (Perbandingan metode MUX/DEMUX vs shift register).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan dua osilator clock terpisah tanpa reset sinkronisasi bingkai sehingga kedua alamat perlahan bergeser.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan metode MUX/DEMUX vs shift register</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan dan kekurangan konversi paralel-seri berbasis MUX/DEMUX terhadap shift register standar (<code>74LS165/164</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan dan kekurangan konversi paralel-seri berbasis MUX/DEMUX terhadap shift register standar (<code>74LS165/164</code>).</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah komponen, kebutuhan jalur sinkronisasi, kemudahan akses bit acak (random access).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MUX/DEMUX unggul bila sistem juga membutuhkan akses acak ke bit tertentu; shift register unggul untuk aliran serial murni berbiaya kabel minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah pin antarmuka: MUX+counter butuh kabel alamat tambahan atau osilator lokal sinkron; shift register hanya butuh <code>Data + Clock</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila hanya ingin memperluas pin LED keluaran dari mikrokontroler, shift register <code>74HC595</code> lebih hemat kabel daripada DEMUX+latch. Latihan: Sebutkan 1 kasus ketika pendekatan berbasis MUX tetap lebih unggul.</p>
  <h4>Batas Cakupan</h4>
  <p>Memberikan panduan pemilihan komponen yang objektif tanpa bias. Sumber: Floyd (2015), Bab 6.8 &amp; 9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.C (Persyaratan sinkronisasi bingkai (frame) dan urutan bit); mengarah ke Bab 15.E (Penyisipan bit paritas sederhana pada akhir bingkai serial).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih arsitektur MUX+counter untuk pengiriman jarak jauh antargedung yang justru jauh lebih efisien memakai shift register atau UART.</p>
  </details>

  <details>
  <summary><h3>E. Penyisipan bit paritas sederhana pada akhir bingkai serial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menambahkan satu bit pemeriksaan kesalahan (paritas) pada kanal ke-8 transmisi data 7-bit menggunakan MUX 8:1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara menambahkan satu bit pemeriksaan kesalahan (paritas) pada kanal ke-8 transmisi data 7-bit menggunakan MUX 8:1.</p>
  <h4>Poin bahasan</h4>
  <p><code>I_0..I_6</code> memuat 7 bit data; <code>I_7</code> memuat keluaran gerbang paritas XOR 7-bit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paritas genap memastikan jumlah total angka <code>1</code> pada 8 bit (data + paritas) selalu genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><code>P = D_0 xor D_1 xor D_2 xor D_3 xor D_4 xor D_5 xor D_6</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk data 7-bit <code>1010011</code> (empat angka 1), bit paritas genap <code>I_7 = 0</code> sehingga bingkai 8-bit menjadi <code>10100110</code>. Latihan: Hitung <code>I_7</code> untuk data <code>1100101</code> (paritas genap).</p>
  <h4>Batas Cakupan</h4>
  <p>Mendeteksi kesalahan 1-bit tunggal; tidak mampu mengoreksi bit salah. Sumber: Mano &amp; Ciletti (2018), Bab 3.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.D (Perbandingan metode MUX/DEMUX vs shift register); mengarah ke Bab 16.A (Parameter tunda propagasi t_PLH dan t_PHL pada datasheet).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi paritas ganjil di pengirim dan pemeriksa paritas genap di penerima sehingga setiap bingkai valid selalu ditolak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis Delay Propagasi, Beban Keluaran, dan Konsumsi Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kinerja fisik sistem seleksi data meliputi tunda propagasi, anggaran daya DC, margin derau, dan kecepatan maksimum.</p>

  <details>
  <summary><h3>A. Parameter tunda propagasi t_PLH dan t_PHL pada datasheet</h3></summary>
  <p><strong>Catatan:</strong> Membaca tabel karakteristik AC datasheet MUX/DEMUX untuk membedakan tunda naik dan turun pada jalur data, selektor, dan enable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca tabel karakteristik AC datasheet MUX/DEMUX untuk membedakan tunda naik dan turun pada jalur data, selektor, dan enable.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi titik referensi <code>1,3 V</code> (TTL LS) atau <code>50% V_CC</code> (CMOS); jalur tercepat vs jalur terlama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>t_{PLH}</code>: tunda transisi keluaran LOW ke HIGH. <code>t_{PHL}</code>: tunda transisi HIGH ke LOW. <code>t_{pd} = max(t_{PLH}, t_{PHL})</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada MUX <code>SN74LS151</code>, perhatikan 3 kategori jalur: (1) <code>D -> Z/Z'</code>, (2) <code>S -> Z/Z'</code>, dan (3) <code>E' -> Z/Z'</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika spesifikasi menunjukkan jalur data <code>12 ns</code>, enable <code>18 ns</code>, dan selektor <code>22 ns</code>, maka batas frekuensi perubahan maksimum dihitung dari jalur terlama yaitu <code>22 ns</code>. Latihan: Tentukan waktu siklus minimum jika tunda logika eksternal di belakang MUX adalah <code>15 ns</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka contoh bersifat ilustratif bila tidak dikutip dari kondisi uji spesifik <code>C_L = 15 pF, R_L = 2 kOhm</code>. Sumber: Texas Instruments SN74LS151/D (Rev. 6), AC Characteristics.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15.E (Penyisipan bit paritas sederhana pada akhir bingkai serial); mengarah ke Bab 16.B (Perhitungan total tunda propagasi pada pohon MUX/DEMUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai tipikal (typ) bukan nilai maksimum (max) saat merancang batas waktu sistem kritis.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan total tunda propagasi pada pohon MUX/DEMUX</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jalur kritis maksimum pada struktur bertingkat dua atau tiga tingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jalur kritis maksimum pada struktur bertingkat dua atau tiga tingkat.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan tunda jalur selektor tahap 1 (via pin data tahap 2) vs tunda selektor tahap akar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>T_{crit} = max(t_{S1} + t_{D2}, t_{S2})</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi seluruh jalur dari setiap input hingga output akhir; ambil nilai penjumlahan paling besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada MUX 16:1 dari 2x <code>8:1</code> (<code>t_S=22 ns, t_D=12 ns, t_E=18 ns</code>) + 1 gerbang OR (<code>t_OR=10 ns</code>): jalur <code>S_0..S_2</code> = <code>22 + 10 = 32 ns</code>; jalur <code>S_3</code> (ke enable) = <code>18 + 10 = 28 ns</code>. Jalur kritis = <code>32 ns</code>. Latihan: Hitung jalur kritis untuk pohon 2 tingkat dari MUX 4:1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan analisis static/dynamic hazard pada transisi selektor. Sumber: Harris &amp; Harris (2021), Bab 2.9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.A (Parameter tunda propagasi t_PLH dan t_PHL pada datasheet); mengarah ke Bab 16.C (Anggaran daya statis dan konsumsi arus I_CC sistem).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan tunda enable dan tunda selektor padahal keduanya berjalan secara paralel menuju gerbang akhir.</p>
  </details>

  <details>
  <summary><h3>C. Anggaran daya statis dan konsumsi arus I_CC sistem</h3></summary>
  <p><strong>Catatan:</strong> Menghitung total konsumsi daya DC dan kebutuhan arus regulator catu daya pada papan yang memuat banyak IC MUX/DEMUX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung total konsumsi daya DC dan kebutuhan arus regulator catu daya pada papan yang memuat banyak IC MUX/DEMUX.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan <code>I_{CC(max)}</code> seluruh IC; faktor keamanan catu daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>P_{total} = V_{CC} * sum(I_{CC,i})</code>. Misalnya <code>SN74LS157</code> (16 mA max) dan <code>SN74LS139</code> (11 mA max).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk daya maksimum terburuk, gunakan <code>V_{CC} = 5,25 V</code> dan nilai <code>I_{CC(max)}</code> masing-masing datasheet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan berisi 4x <code>SN74LS157</code> (64 mA) dan 2x <code>SN74LS139</code> (22 mA) menarik arus maksimum <code>86 mA</code>; daya = <code>5,25 V * 0,086 A = 451,5 mW</code>. Latihan: Tambahkan margin aman 25% untuk memilih spesifikasi minimum regulator 5 V.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung daya statis DC LS-TTL; daya dinamis pensaklaran CMOS (<code>C*V^2*f</code>) tidak dihitung. Sumber: Texas Instruments SN74LS157 &amp; SN74LS139 datasheets.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.B (Perhitungan total tunda propagasi pada pohon MUX/DEMUX); mengarah ke Bab 16.D (Margin derau (noise margin) dan integritas level logika).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan arus khas (typical) tanpa margin keamanan saat merancang catu daya sehingga regulator mengalami panas berlebih.</p>
  </details>

  <details>
  <summary><h3>D. Margin derau (noise margin) dan integritas level logika</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kecocokan antarmuka level tegangan antara sumber penggerak (misalnya CMOS 3,3 V atau TTL 5 V) dan masukan MUX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kecocokan antarmuka level tegangan antara sumber penggerak (misalnya CMOS 3,3 V atau TTL 5 V) dan masukan MUX.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter <code>V_OH, V_OL, V_IH, V_IL</code>; margin derau HIGH dan LOW.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>NM_H = V_{OH(min)} - V_{IH(min)}</code>; <code>NM_L = V_{IL(max)} - V_{OL(max)}</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk keluarga <code>SN74LS151</code>: <code>V_{OH(min)} = 2,7 V</code>, <code>V_{IH(min)} = 2,0 V</code> -> <code>NM_H = 0,7 V</code>. <code>V_{IL(max)} = 0,8 V</code>, <code>V_{OL(max)} = 0,5 V</code> -> <code>NM_L = 0,3 V</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggerak CMOS 3,3 V menghasilkan <code>V_{OH} >= 2,4 V</code> sehingga masih di atas <code>V_{IH(min)} = 2,0 V</code> TTL (tetap terbaca HIGH dengan margin 0,4 V). Namun keluaran TTL 5 V tidak boleh langsung masuk ke input CMOS 3,3 V! Latihan: Hitung <code>NM_H</code> dan <code>NM_L</code> antara dua IC LS-TTL.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kompatibilitas DC; refleksi saluran transmisi frekuensi tinggi tidak dibahas. Sumber: Texas Instruments SN74LS151/D (Rev. 6), DC Characteristics.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.C (Anggaran daya statis dan konsumsi arus I_CC sistem); mengarah ke Bab 16.E (Kapasitor decoupling untuk meredam lonjakan arus transisi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambungkan keluaran MUX 5 V TTL langsung ke pin input mikrokontroler 3,3 V tanpa pembagi tegangan atau level shifter.</p>
  </details>

  <details>
  <summary><h3>E. Kapasitor decoupling untuk meredam lonjakan arus transisi</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan kapasitor decoupling lokal secara tepat di dekat pin daya setiap IC MUX/DEMUX.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan kapasitor decoupling lokal secara tepat di dekat pin daya setiap IC MUX/DEMUX.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitor keramik <code>0,1 uF (100 nF)</code> sedekat mungkin antara <code>VCC</code> dan <code>GND</code>; meredam penurunan tegangan sesaat saat banyak pin keluaran beralih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi jalur papan menimbulkan lonjakan <code>Delta V = L * dI/dt</code> bila arus transisi ditarik langsung dari catu utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan desain praktis: 1 kapasitor keramik <code>100 nF</code> untuk setiap 1–2 IC logika TTL/CMOS, plus 1 kapasitor bulk <code>10–47 uF</code> per modul papan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat IC <code>SN74LS157</code> pada bus 16-bit yang beralih serentak wajib dilengkapi masing-masing <code>100 nF</code> antara pin 16 dan pin 8. Latihan: Jelaskan dampak meletakkan kapasitor decoupling 10 cm jauhnya dari pin <code>VCC</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pedoman tata letak PCB umum untuk keandalan sinyal digital. Sumber: Floyd (2015), Bab 15 (Integrated Circuit Technologies).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.D (Margin derau (noise margin) dan integritas level logika); mengarah ke Bab 17.A (Vektor uji lengkap untuk memverifikasi isolasi kanal MUX).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu kapasitor besar di dekat adaptor daya dan melupakan kapasitor keramik lokal di tiap IC.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Strategi Pengujian, Verifikasi Tabel Kebenaran, dan Pemecahan Masalah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan sistematis untuk memverifikasi fungsi MUX/DEMUX di meja uji maupun simulasi serta mendiagnosis kegagalan perakitan umum.</p>

  <details>
  <summary><h3>A. Vektor uji lengkap untuk memverifikasi isolasi kanal MUX</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan pengujian yang menjamin setiap kanal hanya merespons alamatnya sendiri dan terisolasi dari kanal lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun urutan pengujian yang menjamin setiap kanal hanya merespons alamatnya sendiri dan terisolasi dari kanal lain.</p>
  <h4>Poin bahasan</h4>
  <p>Uji walking-1 dan walking-0; verifikasi fungsi pin enable nonaktif; pengujian kedua keluaran <code>Z</code> dan <code>Z'</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu set uji komprehensif untuk MUX <code>n:1</code> membutuhkan <code>2n</code> vektor aktif ditambah 1 vektor <code>E' = 1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap alamat <code>i</code>: (1) set <code>I_i = 1</code> dan sisanya <code>0</code> -> pastikan <code>Z=1, Z'=0</code>; (2) set <code>I_i = 0</code> dan sisanya <code>1</code> -> pastikan <code>Z=0, Z'=1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian penuh <code>SN74LS151</code> cukup menggunakan 16 vektor aktif + 2 vektor enable nonaktif (18 vektor), jauh lebih cepat dibanding <code>2^{12} = 4096</code> kombinasi penuh. Latihan: Buat tabel 18 vektor uji untuk SN74LS151.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengujian fungsional DC. Sumber: Floyd (2015), Bab 6.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16.E (Kapasitor decoupling untuk meredam lonjakan arus transisi); mengarah ke Bab 17.B (Prosedur pengujian fungsional DEMUX dan polaritas aktif-rendah).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji dengan semua kanal data bernilai <code>1</code> sehingga hubung singkat antar-kanal atau salah pengalamatan tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur pengujian fungsional DEMUX dan polaritas aktif-rendah</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa setiap keluaran DEMUX tepat mengaktifkan satu jalur yang dituju sementara seluruh jalur lainnya tetap nonaktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa setiap keluaran DEMUX tepat mengaktifkan satu jalur yang dituju sementara seluruh jalur lainnya tetap nonaktif.</p>
  <h4>Poin bahasan</h4>
  <p>Pengecekan satu-aktif (one-cold pada aktif-rendah); pemeriksaan saat data masukan berubah antara 0 dan 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada DEMUX aktif-rendah, selalu harus tepat 1 jalur bernilai LOW saat data aktif dan 0 jalur bernilai LOW saat data nonaktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) putar alamat <code>0..n-1</code> saat input aktif -> catat indeks output LOW; (2) matikan input aktif -> verifikasi seluruh output HIGH.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>SN74LS138</code>, saat <code>A_2A_1A_0 = 011_2</code> dan enable aktif, hanya pin <code>Y_3'</code> yang membaca <code>&lt; 0,5 V</code> sementara 7 pin lain membaca <code>&gt;= 2,7 V</code>. Latihan: Jelaskan gejala jika dua pin keluaran bernilai LOW bersamaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran menggunakan probe logika atau multimeter digital. Sumber: Texas Instruments SN74LS138 datasheet.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.A (Vektor uji lengkap untuk memverifikasi isolasi kanal MUX); mengarah ke Bab 17.C (Daftar periksa diagnosis kesalahan perakitan breadboard/PCB).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur tegangan keluaran tanpa menghubungkan ground multimeter ke ground papan rangkaian.</p>
  </details>

  <details>
  <summary><h3>C. Daftar periksa diagnosis kesalahan perakitan breadboard/PCB</h3></summary>
  <p><strong>Catatan:</strong> Melokalisasi lima penyebab utama kegagalan MUX/DEMUX fisik secara cepat dan terurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melokalisasi lima penyebab utama kegagalan MUX/DEMUX fisik secara cepat dan terurut.</p>
  <h4>Poin bahasan</h4>
  <p>Pin catu/ground terbalik; pin enable mengambang; urutan MSB/LSB tertukar; beban berlebih; solder dingin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan berurut dimulai dari daya (<code>V_CC, GND</code>), kontrol (<code>E', S</code>), lalu data (<code>D, Y</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 5 langkah: (1) Ukur <code>V_CC</code> di pin 16 terhadap pin 8 (4,75–5,25 V); (2) Pastikan pin enable berada di level aktif; (3) Uji alamat <code>000</code> lalu <code>111</code>; (4) Lepas beban luar sementara untuk menguji overload; (5) Cek kontinuitas kabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seluruh keluaran <code>SN74LS151</code> terkunci di <code>Z=0, Z'=1</code>, tersangka pertama selalu pin 7 (<code>E'</code>) yang terbuka atau terhubung ke HIGH. Latihan: Buat bagan diagnosis singkat jika keluaran <code>Z</code> selalu sama dengan <code>I_0</code> untuk setiap nilai selektor.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan praktis pemecahan masalah perangkat keras TTL/CMOS. Sumber: Floyd (2015), Bab 6.10 (Troubleshooting).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.B (Prosedur pengujian fungsional DEMUX dan polaritas aktif-rendah); mengarah ke Bab 17.D (Pencegahan dan deteksi kesalahan sambungan pin selektor).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti IC dengan yang baru sebelum memeriksa tegangan catu dan posisi pin enable.</p>
  </details>

  <details>
  <summary><h3>D. Pencegahan dan deteksi kesalahan sambungan pin selektor</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola kerusakan khas ketika dua pin selektor terhubung silang (swapped) atau satu pin putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola kerusakan khas ketika dua pin selektor terhubung silang (swapped) atau satu pin putus.</p>
  <h4>Poin bahasan</h4>
  <p>Gejala pin <code>S_0</code> putus (stuck-at-1 pada TTL): hanya kanal ganjil yang pernah terpilih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola uji identifikasi: jika alamat <code>010_2</code> (2) justru membaca kanal 4 (<code>100_2</code>), maka pin <code>S_1</code> dan <code>S_2</code> tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji alamat satu-panas (one-hot): <code>001</code>, <code>010</code>, dan <code>100</code>. Ketiga indeks ini harus mengaktifkan tepat kanal 1, 2, dan 4 berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pin <code>S_0</code> melayang pada <code>SN74LS151</code>, memasukkan alamat <code>000</code> tetap membaca <code>I_1</code> dan <code>010</code> membaca <code>I_3</code>. Latihan: Tentukan kerusakan bila uji one-hot menghasilkan kanal (1, 4, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Mempercepat debugging tanpa perlu memeriksa seluruh 8/16 kanal satu per satu. Sumber: Roth &amp; Kinney (2014), Unit 9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.C (Daftar periksa diagnosis kesalahan perakitan breadboard/PCB); mengarah ke Bab 17.E (Simulasi tabel kebenaran dan verifikasi otomatis HDL sederhana).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencurigai kerusakan internal IC ketika pola keluaran sebenarnya hanya menunjukkan dua kabel selektor tertukar.</p>
  </details>

  <details>
  <summary><h3>E. Simulasi tabel kebenaran dan verifikasi otomatis HDL sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi rancangan pohon MUX/DEMUX secara otomatis menggunakan testbench HDL ringkas sebelum perakitan fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi rancangan pohon MUX/DEMUX secara otomatis menggunakan testbench HDL ringkas sebelum perakitan fisik.</p>
  <h4>Poin bahasan</h4>
  <p>Pola verifikasi sweep seluruh alamat menggunakan perulangan <code>for</code>; pemeriksaan assertion otomatis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Testbench membandingkan keluaran rangkaian struktural (<code>Y_dut</code>) terhadap model perilaku referensi (<code>Y_ref = I[S]</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: iterasikan <code>S</code> dari <code>0</code> sampai <code>N-1</code>; untuk tiap <code>S</code>, uji <code>I = (1 &lt;&lt; S)</code> dan <code>I = ~(1 &lt;&lt; S)</code>, lalu catat bila <code>Y_dut != Y_ref</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada skrip Verilog/Python, <code>assert mux16(I, s) == I[s]</code> segera menangkap kesalahan sambungan pin pada pohon bertingkat. Latihan: Tulis pseudocode loop pengujian otomatis untuk DEMUX 1:16.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memanfaatkan verifikasi logika fungsional; tidak membahas sintesis FPGA penuh. Sumber: Harris &amp; Harris (2021), Bab 4 (Hardware Description Languages).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.D (Pencegahan dan deteksi kesalahan sambungan pin selektor); mengarah ke Bab 18.A (Proyek 1: Sistem selektor dan pemantau 8 sensor digital).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengamati gelombang simulasi pada 2 nilai selektor awal lalu menyimpulkan seluruh pohon bebas bug.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Perancangan Terpadu dan Daftar Periksa Kesiapan Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep seleksi data, arsitektur pohon, generator fungsi, dan verifikasi ke dalam studi kasus terpadu beserta daftar periksa akhir.</p>

  <details>
  <summary><h3>A. Proyek 1: Sistem selektor dan pemantau 8 sensor digital</h3></summary>
  <p><strong>Catatan:</strong> Merancang sistem pemilihan 1 dari 8 kanal sensor digital ke satu saluran pemroses menggunakan <code>SN74LS151</code> dan indikator kanal aktif via <code>SN74LS138</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang sistem pemilihan 1 dari 8 kanal sensor digital ke satu saluran pemroses menggunakan <code>SN74LS151</code> dan indikator kanal aktif via <code>SN74LS138</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Berbagi alamat <code>S_0..S_2</code> antara MUX pembaca dan DEMUX indikator; pengamanan enable dan decoupling.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MUX <code>SN74LS151</code> membaca status sensor <code>i</code>; DEMUX <code>SN74LS138</code> menyalakan LED indikator nomor <code>i</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Susun diagram blok terhubung; (2) Verifikasi arus sink LED terhadap batas <code>I_OL = 8,0 mA</code> (gunakan resistor pembatas &gt;= <code>470 Ohm</code>); (3) Pasang kapasitor <code>100 nF</code> di kedua IC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan LED merah (<code>V_f = 2,0 V</code>) dan <code>V_CC = 5 V</code>, resistor <code>470 Ohm</code> membatasi arus ke sekitar <code>(5 - 2 - 0,35)/470 = 5,6 mA</code> (&lt; <code>8,0 mA</code> aman!). Latihan: Hitung nilai resistor minimum jika memakai LED hijau (<code>V_f = 2,2 V</code>) agar arus &lt;= <code>6 mA</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi tingkat papan 5 V LS-TTL tanpa mikrokontroler. Sumber: Texas Instruments SN74LS151 &amp; SN74LS138 datasheets.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17.E (Simulasi tabel kebenaran dan verifikasi otomatis HDL sederhana); mengarah ke Bab 18.B (Proyek 2: Generator fungsi 4 variabel ganda pada papan uji).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang LED tanpa resistor pembatas arus sehingga membebani keluaran <code>SN74LS138</code> melampaui 8,0 mA.</p>
  </details>

  <details>
  <summary><h3>B. Proyek 2: Generator fungsi 4 variabel ganda pada papan uji</h3></summary>
  <p><strong>Catatan:</strong> Mengimplementasikan dua fungsi Boolean 4 variabel berbeda secara berdampingan memakai dua IC <code>SN74LS151</code> ber-selektor bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengimplementasikan dua fungsi Boolean 4 variabel berbeda secara berdampingan memakai dua IC <code>SN74LS151</code> ber-selektor bersama.</p>
  <h4>Poin bahasan</h4>
  <p>Berbagi variabel <code>A, B, C</code> pada bus selektor <code>S_2, S_1, S_0</code>; variabel <code>D</code> dan <code>D'</code> diumpankan ke pin data sesuai tabel implementasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu gerbang inverter (<code>SN74LS04</code>) menghasilkan <code>D'</code> yang dapat dibagi oleh kedua IC MUX.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: buat tabel implementasi untuk <code>F_1</code> dan <code>F_2</code>; susun pengkabelan jumper untuk <code>0, 1, D, D'</code>; uji ke-16 vektor kebenaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>F_1</code> (paritas 4-bit) dan <code>F_2</code> (mayoritas 4-bit) berbagi 4 jalur masukan yang sama dalam satu papan kompak 3 IC. Latihan: Susun tabel koneksi <code>I_0..I_7</code> untuk fungsi <code>F_2 = Sigma m(7,11,13,14,15)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan praktis dari Bab 4 dan Bab 11. Sumber: Mano &amp; Ciletti (2018), Bab 4.11.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 18.A (Proyek 1: Sistem selektor dan pemantau 8 sensor digital); mengarah ke Bab 18.C (Proyek 3: Pengalih bus dua-arah 8-bit ke dua tujuan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan dua set sakelar masukan terpisah padahal kedua fungsi memakai empat variabel input yang identik.</p>
  </details>

  <details>
  <summary><h3>C. Proyek 3: Pengalih bus dua-arah 8-bit ke dua tujuan</h3></summary>
  <p><strong>Catatan:</strong> Merancang pemilih bus kata 8-bit dari 2 sumber masukan ke 2 jalur keluaran (menggunakan <code>SN74LS157</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang pemilih bus kata 8-bit dari 2 sumber masukan ke 2 jalur keluaran (menggunakan <code>SN74LS157</code>).</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan selektor sumber (<code>SEL_SRC</code>) dan kendali tujuan; evaluasi kebutuhan enable terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Membutuhkan 2 IC <code>SN74LS157</code> untuk membentuk MUX 2:1 selebar 8-bit; keluaran dikirim ke dua modul tujuan dengan gerbang enable masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi batas: pastikan sistem ini hanya mengaktifkan 1 jalur sumber ke tujuan terpilih pada satu waktu (bukan switch matrix bebas!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih antara bus data RAM atau bus data ROM untuk dikirim ke register layar. Latihan: Hitung konsumsi daya statis maksimum untuk 2 IC <code>SN74LS157</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas cakupan buku terhadap switch matrix penuh. Sumber: Texas Instruments SN74LS157 datasheet; Harris &amp; Harris (2021), Bab 2.8.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 18.B (Proyek 2: Generator fungsi 4 variabel ganda pada papan uji); mengarah ke Bab 18.D (Audit akhir kelengkapan dokumentasi dan skema).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut rangkaian pemilih bus dua-sumber sederhana sebagai switch matrix penuh.</p>
  </details>

  <details>
  <summary><h3>D. Audit akhir kelengkapan dokumentasi dan skema</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkapan label pin, polaritas aktif-rendah, daya/ground, serta tabel kebenaran pada dokumen desain akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan label pin, polaritas aktif-rendah, daya/ground, serta tabel kebenaran pada dokumen desain akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Konsistensi penamaan MSB/LSB; pencantuman referensi datasheet revisi terkini; pemetaan batas keselamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap simbol blok wajib memiliki nomor pin, nama fungsi, tanda gelembung aktif-rendah, dan sumber catu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist dokumen: (1) Judul &amp; tujuan proyek; (2) Skema pin-lengkap; (3) Daftar komponen (BOM); (4) Tabel uji verifikasi; (5) Catatan batas tegangan/arus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: BOM wajib menulis kode lengkap <code>SN74LS151N</code> (bukan sekadar <code>151</code>) agar jenis kemasan DIP-16 dan tegangan operasi 5 V jelas. Latihan: Audit satu skema MUX 16:1 terhadap 5 butir checklist di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterlacakan rekayasa sebelum fabrikasi atau perakitan. Sumber: Roth &amp; Kinney (2014), Unit 9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 18.C (Proyek 3: Pengalih bus dua-arah 8-bit ke dua tujuan); mengarah ke Bab 18.E (Daftar rujukan terverifikasi dan konsistensi sitasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencantuman pin VCC/GND dan kapasitor decoupling pada skema kerja sehingga terlupa saat merakit.</p>
  </details>

  <details>
  <summary><h3>E. Daftar rujukan terverifikasi dan konsistensi sitasi</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan seluruh sitasi bab/unit dan nomor dokumen IC pada buku dengan daftar pustaka utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan seluruh sitasi bab/unit dan nomor dokumen IC pada buku dengan daftar pustaka utama.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar buku teks baku digital dan lembar data resmi Texas Instruments yang terverifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karya primer dan datasheet dipakai sebagai satu-satunya acuan spesifikasi listrik dan algoritma desain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar sumber inti: (1) Mano &amp; Ciletti (2018), <em>Digital Design</em> 6th ed., ISBN 978-0-13-454989-7; (2) Roth &amp; Kinney (2014), <em>Fundamentals of Logic Design</em> 7th ed., ISBN 978-1-133-62847-7; (3) Floyd (2015), <em>Digital Fundamentals</em> 11th ed., ISBN 978-0-13-273796-8; (4) Harris &amp; Harris (2021), <em>DDCA RISC-V Ed.</em>, ISBN 978-0-12-820064-3; (5) TI/ON Datasheets <code>SN74LS151</code>, <code>SN74LS153</code>, <code>SN74LS157</code>, <code>SN74LS139</code>, <code>SN74LS138</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap klaim angka <code>V_CC</code>, <code>I_OH</code>, <code>I_OL</code>, dan <code>I_CC</code> di Bab 4, 6, 8, dan 16 langsung merujuk ke datasheet resmi terkait. Latihan: Cocokkan 3 angka kelistrikan di Bab 4 dengan sumber di daftar rujukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjamin tidak ada sitasi fiktif atau angka tanpa sumber. Sumber: Seluruh rujukan utama Buku 30 (terverifikasi).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 18.D (Audit akhir kelengkapan dokumentasi dan skema); mengarah ke Bab 18.F (Jembatan transisi menuju Buku 31 (ROM) dan Buku 32 (PLA/PAL/CPLD)).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan angka datasheet seri CMOS <code>74HC</code> dengan TTL <code>74LS</code> tanpa menyebut perbedaan keluarga IC.</p>
  </details>

  <details>
  <summary><h3>F. Jembatan transisi menuju Buku 31 (ROM) dan Buku 32 (PLA/PAL/CPLD)</h3></summary>
  <p><strong>Catatan:</strong> Menutup cakupan Buku 30 secara tegas dan menjelaskan keterhubungannya dengan arsitektur memori kombinasional serta logika terprogram berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup cakupan Buku 30 secara tegas dan menjelaskan keterhubungannya dengan arsitektur memori kombinasional serta logika terprogram berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Rekap batas buku: MUX/DEMUX selesai; ROM (Buku 31) memperluas konsep dekoder+LUT ke banyak keluaran; PLA/PAL (Buku 32) memperumum array AND-OR terprogram.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transisi skala: dari seleksi data diskret (1–2 keluaran) menuju tabel pandang padat (<code>m >= 4</code> keluaran) dan array terprogram.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta kesiapan pembaca: pembaca yang menguasai ekspansi Shannon, pohon MUX/DEMUX, dan parameter daya siap melanjutkan ke perancangan ROM dan CPLD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengetahuan bahwa <code>SN74LS138</code> (dekoder) + gerbang OR/NAND mewujudkan SOP langsung menjadi fondasi array AND-OR tetap pada ROM (Buku 31). Latihan: Sebutkan 2 keunggulan ROM dibanding pohon MUX ketika jumlah keluaran fungsi mencapai 8 bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memulai pembahasan pemrograman fuse/EEPROM atau bahasa sintesis FPGA. Sumber: Mano &amp; Ciletti (2018), Bab 7.5–7.7; Roth &amp; Kinney (2014), Unit 9.5–9.6.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 30: Multiplexer dan Demultiplexer: Data Selection; menjadi acuan serah terima menuju Buku 31 (ROM dan memori kombinasional) serta Buku 32 (PLA/PAL/CPLD).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pemahaman MUX tidak lagi relevan di era FPGA modern, padahal blok LUT FPGA tersusun langsung dari arsitektur pohon MUX.</p>
  </details>

</details>

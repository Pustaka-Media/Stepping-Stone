<h1>Sistem Bilangan: Biner, Hexadecimal, dan BCD</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Konversi biner-desimal-hex; BCD (8421); one's/two's complement; overflow detection; hexadecimal arithmetic. TIDAK membahas floating point (dibahas di bidang 08 ILMU KOMPUTER, rumpun Organisasi dan Arsitektur Komputer).</p>

<p><strong>Rujukan Utama:</strong> Mano &amp; Ciletti (2018), <em>Digital Design</em> (6th ed., ISBN 978-0-13-454989-7); Floyd (2015), <em>Digital Fundamentals</em> (11th ed., ISBN 978-0-13-273796-8); Harris &amp; Harris (2021), <em>Digital Design and Computer Architecture, RISC-V Edition</em> (ISBN 978-0-12-820064-3); Roth &amp; Kinney (2014), <em>Fundamentals of Logic Design</em> (7th ed., ISBN 978-1-133-62847-7); Texas Instruments <code>SDYZ001A</code> (IEEE Std 91-1984), <code>SN74LS283</code>, dan <code>SN74LS47</code>; IEC 60027-2:2005 / ISO/IEC 80000-13:2008.</p>

<details>
<summary><h2>Bab 1: Peta Konsep Sistem Bilangan dan Posisi Buku dalam Elektronika Digital</h2></summary>
<p><strong>Catatan:</strong> Memetakan ruang lingkup sistem bilangan biner, heksadesimal, dan BCD serta batas tegas terhadap floating point dan gerbang logika.</p>
  <details>
  <summary><h3>A. Peran Representasi Bilangan dalam Sistem Digital Modern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa perangkat keras digital menggunakan dua aras tegangan dan bagaimana bilangan manusia dikodekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan antara aras tegangan diskret dan pengodean bilangan biner pada rangkaian digital.</p>
  <h4>Poin bahasan</h4>
  <p>Margin derau (noise margin) pada teknologi CMOS/TTL; keandalan dua keadaan logika (0 dan 1) dibanding sepuluh aras tegangan desimal; alur abstraksi dari bit fisik menuju register, bus data, dan tampilan manusia.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit (<em>binary digit</em>): satuan informasi terkecil bernilai 0 atau 1; logika positif: $1 = H$ (tegangan tinggi), $0 = L$ (tegangan rendah); <em>noise margin</em>: selisih tegangan aman antara keluaran pengirim dan ambang penerima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan sinyal fisik ke angka: (1) tetapkan konvensi logika positif atau negatif sesuai lembar data IC; (2) sampling tegangan terhadap ambang $V_{IH}$ dan $V_{IL}$; (3) susun urutan bit menjadi kata data $n$-bit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keluarga TTL 5 V, $V_{OL,\max} = 0{,}4\text{ V}$ dan $V_{IL,\max} = 0{,}8\text{ V}$ sehingga margin derau rendah sebesar $0{,}4\text{ V}$. Latihan: Hitung margin derau tinggi jika $V_{OH,\min} = 2{,}4\text{ V}$ dan $V_{IH,\min} = 2{,}0\text{ V}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur transistor CMOS maupun margin derau lanjutan antar-keluarga IC. Sumber: Mano &amp; Ciletti (2018); Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi seluruh bab konversi dan aritmetika pada Buku 25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa nilai logika 1 selalu identik dengan tegangan +5 V tanpa memeriksa spesifikasi logika 3,3 V atau 1,8 V.</p>
  </details>
  <details>
  <summary><h3>B. Peta Cakupan Konversi, Komplemen, Overflow, dan BCD</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan belajar dari notasi posisional hingga aritmetika desimal terkode biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lima pilar materi Buku 25 beserta keterkaitan prasyaratnya.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pilar utama: konversi biner-desimal-heksadesimal, aritmetika heksadesimal, representasi <em>one's</em>/<em>two's complement</em>, deteksi <em>overflow</em>, dan kode BCD 8421 beserta koreksi penjumlahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radiks ($r$): basis sistem bilangan; <em>radix point</em>: pemisah bagian bulat dan pecahan; kode biner terbobot vs kode desimal terkode biner (BCD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur belajar berurutan: Bab 2 hingga Bab 8 (representasi &amp; konversi), Bab 9 hingga Bab 13 (aritmetika biner, komplemen, dan <em>overflow</em>), Bab 14 (aritmetika heksadesimal), Bab 15 hingga Bab 17 (BCD dan kode terkait), serta Bab 18 (sintesis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data sensor suhu 25 °C disimpan dalam ALU sebagai biner $00011001_2$ (hex $\text{19}_{16}$) atau dikirim ke penampil 7-segmen sebagai BCD $0010\ 0101_{\mathrm{BCD}}$. Latihan: Identifikasi bab rujukan jika terjadi salah baca penjumlahan bertanda 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur Buku 25 tanpa membahas detail implementasi gerbang penjumlah. Sumber: Roth &amp; Kinney (2014); Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.A ke Bab 2 (Notasi Posisional).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempelajari penjumlahan heksadesimal atau BCD sebelum menguasai pengelompokan 4-bit dan konsep <em>carry</em>.</p>
  </details>
  <details>
  <summary><h3>C. Batas Cakupan terhadap Floating Point (Bidang 08 Ilmu Komputer)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan materi bilangan bulat/fixed-point sederhana dari standar floating point IEEE 754.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cakupan representasi bilangan bulat pada Buku 25 dari <em>floating point</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan pemisahan kurikulum: IEEE 754 melibatkan eksponen terbias, mantisa ternormalisasi, bilangan subnormal, NaN, dan pembulatan yang dibahas khusus pada rumpun Organisasi dan Arsitektur Komputer (Bidang 08).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Integer</em>: bilangan bulat tanpa koma mengambang; <em>fixed-point</em>: posisi koma biner tetap; <em>floating-point</em>: representasi $(-1)^s \times M \times 2^{E-B}$ di luar cakupan buku ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur klasifikasi kebutuhan representasi: (1) periksa apakah rentang nilai dan resolusi konstan; (2) jika konstan, gunakan <em>integer</em> atau <em>fixed-point</em>; (3) jika mencakup orde magnitudo sangat lebar (mis. $10^{-30}$ hingga $10^{30}$), rujuk pustaka Bidang 08.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pencacah pulsa encoder 16-bit ($0$ hingga $65.535$) cukup memakai biner tak bertanda 16-bit tanpa <em>floating point</em>. Latihan: Tentukan apakah nilai waktu milidetik $0$ hingga $10.000\text{ ms}$ memerlukan <em>floating point</em> atau cukup <em>unsigned 16-bit</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format IEEE 754 binary32/binary64, pembulatan <em>round-to-nearest-even</em>, atau unit FPU. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk keluar ke Bidang 08 ILMU KOMPUTER dan menjaga fokus Buku 25.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penggunaan notasi IEEE 754 pada sistem mikrokontroler 8-bit yang tidak memiliki FPU perangkat keras.</p>
  </details>
  <details>
  <summary><h3>D. Batas Cakupan terhadap Buku Tetangga di Rumpun Elektronika Digital</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketajaman batas materi terhadap Buku 26 hingga Buku 32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi topik yang diserahkan ke buku lain dalam rumpun Elektronika Digital dan Sistem Logika.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan tegas: gerbang logika dan NAND universal (Buku 26); bentuk kanonik SOP/POS (Buku 27); flip-flop SR/JK/D (Buku 28); counter dan shift register (Buku 29); MUX/DEMUX (Buku 30); memori RAM/ROM/Flash (Buku 31); PLA/PAL/CPLD (Buku 32).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi data (tingkat kode dan aritmetika) vs rangkaian kombinasional/sekuensial (tingkat implementasi perangkat keras).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur rujuk silang: gunakan tabel simbol dari Buku 25 saat membaca alamat memori pada Buku 31 atau keluaran pencacah biner pada Buku 29 tanpa mengulang teori perancangan gerbangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menelaah IC SN74LS283 pada Bab 9, pembaca cukup memakai fungsi masukan/keluaran penjumlah 4-bit tanpa menurunkan minimisasi peta Karnaugh internalnya. Latihan: Sebutkan nomor buku yang tepat untuk mempelajari flip-flop D.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan batas antar-buku dalam rumpun Elektronika Digital dan Sistem Logika. Sumber: dokumen kurikulum bidang 04. KELISTRIKAN (2026).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah tumpang tindih lintas berkas pada seluruh seri Elektronika Digital.</p>
  <h4>Kesalahan umum</h4>
  <p>Membahas penyederhanaan Boolean SOP/POS secara panjang di dalam bab sistem bilangan.</p>
  </details>
  <details>
  <summary><h3>E. Standar Simbol dan Notasi Buku 25 (IEEE Std 91-1984 &amp; Subskrip Radiks)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konvensi penulisan basis bilangan, bit paling/paling tidak berarti, dan penandaan sinyal aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dan membaca notasi basis bilangan serta simbol blok fungsi secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Subskrip basis ($1010_2$, $25_{10}$, $1\text{A}_{16}$, $17_8$); awalan bahasa pemrograman (<code>0b</code>, <code>0x</code>, <code>0o</code>); urutan MSB-ke-LSB; pengantar simbol pengelompokan biner IEEE Std 91-1984.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MSB (<em>Most Significant Bit</em>): bit berbobot terbesar di sisi kiri; LSB (<em>Least Significant Bit</em>): bit berbobot terkecil di sisi kanan; <code>0x</code>: awalan heksadesimal standar C/embedded.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penulisan buku: (1) cantumkan subskrip basis pada setiap bilangan yang berpotensi ambigu (misalnya $10_2$ vs $10_{10}$); (2) pisahkan byte atau nibble dengan spasi tipis untuk keterbacaan (mis. $1011\ 0100_2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penulisan <code>0x3F</code> setara dengan $3\text{F}_{16} = 0011\ 1111_2 = 63_{10}$. Latihan: Tulis ulang deretan bit <code>11001010</code> dalam format nibble terpisah, notasi subskrip 2, dan awalan <code>0x</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail simbol gerbang ANSI/IEEE vs IEC 60617-12 diserahkan ke Buku 26. Sumber: Texas Instruments SDYZ001A (1984).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar notasi tunggal dari Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka <code>1011</code> tanpa subskrip sehingga pembaca bingung apakah bernilai seribu sebelas desimal atau sebelas biner.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Notasi Posisional, Radiks, dan Sistem Bilangan Desimal</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi matematis polinomial posisional yang berlaku seragam untuk semua basis bilangan bulat.</p>
  <details>
  <summary><h3>A. Prinsip Nilai Tempat dan Bobot Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana posisi digit menentukan bobot pangkat radiks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan sembarang bilangan posisional ke dalam bentuk deret pangkat radiks $r$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan sistem non-posisional (angka Romawi) dan posisional (Hindu-Arab); peran vital digit nol sebagai penahan tempat (<em>placeholder</em>); bobot positif di kiri koma dan bobot negatif di kanan koma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Radiks ($r$): bilangan bulat $\ge 2$ yang menyatakan jumlah simbol digit berbeda ($0$ hingga $r-1$); indeks posisi $i$ dimulai dari $0$ di kiri titik radiks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi polinomial umum: $(d_{n-1}\dots d_1 d_0 . d_{-1}\dots d_{-m})_r = \sum_{i=-m}^{n-1} d_i \cdot r^i$, dengan $0 \le d_i < r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $405{,}2_{10} = 4\times 10^2 + 0\times 10^1 + 5\times 10^0 + 2\times 10^{-1} = 400 + 0 + 5 + 0{,}2$. Latihan: Uraikan $7308{,}45_{10}$ ke dalam bentuk deret pangkat 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas radiks bilangan bulat positif $r \ge 2$; basis negatif atau kompleks berada di luar cakupan. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar universal bagi biner ($r=2$), oktal ($r=8$), dan heksadesimal ($r=16$).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai indeks pangkat dari $1$ alih-alih $0$ pada digit satuan sehingga seluruh hasil konversi meleset sebesar faktor $r$.</p>
  </details>
  <details>
  <summary><h3>B. Simbol Digit dan Rentang Nilai untuk n Digit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas representasi dan nilai maksimum suatu bilangan dengan panjang $n$ digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah kombinasi berbeda dan nilai maksimum bilangan tak bertanda sepanjang $n$ digit pada basis $r$.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah kombinasi total $r^n$; nilai minimum $0$; nilai maksimum $r^n - 1$; implikasi desain lebar bus alamat dan register pada perangkat keras.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas kode ($N_{\text{kode}}$): $r^n$; <em>unsigned range</em>: $[0, r^n - 1]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus rentang tak bertanda: $\text{Min} = 0$, $\text{Max} = r^n - 1$. Untuk mengetahui jumlah digit minimum $n$ guna mewakili bilangan $M$: $n = \lceil \log_r(M+1) \rceil$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 3 digit desimal ($r=10, n=3$), tersedia $10^3 = 1000$ kombinasi dari $0$ hingga $999$. Untuk 8 bit biner ($r=2, n=8$), tersedia $2^8 = 256$ kombinasi dari $0$ hingga $255$. Latihan: Berapa digit heksadesimal minimum yang dibutuhkan untuk menampung nilai $100.000_{10}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi seluruh digit digunakan untuk magnitudo tak bertanda (tanpa bit tanda). Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat perhitungan rentang alamat memori (Bab 14) dan <em>overflow</em> (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut nilai maksimum 8-bit tak bertanda sebagai 256 alih-alih 255 karena lupa bahwa hitungan dimulai dari nol.</p>
  </details>
  <details>
  <summary><h3>C. Skema Horner untuk Evaluasi Polinomial Cepat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode evaluasi bersarang agar konversi manual maupun algoritma mikrokontroler efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan skema Horner untuk menghitung nilai desimal dari bilangan basis $r$ tanpa menghitung pangkat besar secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan jumlah operasi perkalian dari $O(n^2)$ menjadi $O(n)$; kesesuaian dengan algoritma parsing string ASCII ke integer dalam <em>firmware</em> C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulator ($A$): penyimpan nilai sementara selama iterasi pembacaan digit dari kiri (MSD) ke kanan (LSD).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Horner: (1) mulai dari $A = d_{n-1}$; (2) untuk setiap digit berikutnya $d_k$ dari kiri ke kanan, hitung $A \leftarrow A \cdot r + d_k$; (3) nilai akhir $A$ adalah bilangan desimalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi $1101_2$: mulai $A=1$; $1\cdot 2 + 1 = 3$; $3\cdot 2 + 0 = 6$; $6\cdot 2 + 1 = 13_{10}$. Latihan: Hitung nilai desimal $2\text{A}4_{16}$ menggunakan skema Horner.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk bagian bilangan bulat; bagian pecahan menggunakan pembagian berulang. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 5 (konversi biner) dan Bab 8 (konversi heksadesimal).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca digit dari kanan ke kiri saat menjalankan skema Horner sehingga urutan bobot terbalik.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Desimal ke Basis r dengan Pembagian Berulang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan algoritma pembagian Euclidean untuk mengubah bilangan bulat desimal ke sembarang basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah bilangan bulat desimal ke basis $r$ menggunakan metode sisa bagi berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme pemisahan sisa ($d_0 = N \bmod r$) dan hasil bagi ($\lfloor N/r \rfloor$); urutan penulisan sisa dari bawah (MSD) ke atas (LSD); kondisi berhenti ketika hasil bagi bernilai nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quotient</em> ($q$): hasil bagi bulat; <em>remainder</em> ($s$): sisa pembagian dengan $0 \le s < r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: ulangi $s_k = q_k \bmod r$ dan $q_{k+1} = \lfloor q_k / r \rfloor$ hingga $q_{k+1} = 0$, kemudian baca digit hasil secara terbalik: $(s_m \dots s_1 s_0)_r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $45_{10}$ ke basis 8: $45 \div 8 = 5$ sisa $5$; $5 \div 8 = 0$ sisa $5$; hasil $55_8$. Cek: $5\times 8 + 5 = 45$. Latihan: Ubah $219_{10}$ ke basis 16 dengan pembagian berulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk bilangan bulat tak negatif $N \ge 0$. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan secara spesifik pada Bab 5 (biner), Bab 7 (oktal), dan Bab 8 (heksadesimal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan sisa pembagian dari atas ke bawah sehingga digit paling berarti dan paling tidak berarti tertukar.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Silang dan Estimasi Orde Magnitudo Antar-Basis</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan teknik cek cepat agar kesalahan konversi manual segera terdeteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan jumlah digit hasil konversi dan memverifikasi hasil melalui uji paritas serta digit terakhir.</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi panjang digit $\approx n_1 \log_{r_2}(r_1)$; uji paritas cepat untuk basis genap (biner dan heksadesimal selalu berakhir digit genap untuk nilai genap); uji balik (<em>round-trip check</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio panjang digit: $\log_2(10) \approx 3{,}322$ bit per digit desimal; $\log_{16}(10) \approx 0{,}830$ digit hex per digit desimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek cepat: (1) pastikan bilangan desimal genap menghasilkan bit LSB $= 0$ di biner; (2) periksa jumlah digit biner mendekati $\lceil 3{,}322 \cdot n_{10} \rceil$; (3) konversi balik ke basis asal untuk memastikan kecocokan eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai $1.000_{10}$ memiliki 4 digit desimal sehingga butuh tepat $\lceil \log_2(1001) \rceil = 10$ bit ($11\ 1110\ 1000_2$). Latihan: Periksa apakah hasil klaim $99_{10} = 1100\ 0110_2$ valid dengan uji paritas.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan paritas LSB hanya berlaku bila basis sumber dan tujuan sama-sama genap. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai kontrol mutu di seluruh latihan konversi Buku 25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji balik sehingga kesalahan satu digit di tengah deretan biner lolos tanpa disadari.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sistem Bilangan Biner dan Representasi Bit, Nibble, Byte, serta Word</h2></summary>
<p><strong>Catatan:</strong> Mempelajari struktur satuan data biner mulai dari bit tunggal hingga word 64-bit serta konsep urutan byte (endianness).</p>
  <details>
  <summary><h3>A. Tabel Pangkat Dua dan Pengenalan Pola Nilai 2^n</h3></summary>
  <p><strong>Catatan:</strong> Membekali pembaca dengan hafalan kerja pangkat dua hingga $2^{16}$ serta patokan $2^{20}, 2^{30}, 2^{32}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan nilai eksak pangkat dua $2^0$ sampai $2^{16}$ dan menggunakan patokan $2^{10} = 1.024$ untuk estimasi cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Nilai $2^0$ hingga $2^{16}$ dalam sistem digital; pendekatan cepat $2^{10} \approx 10^3$, $2^{20} \approx 10^6$, $2^{30} \approx 10^9$; selisih galat pendekatan desimal vs biner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai biner murni: $2^n$ dengan tepat satu bit <code>1</code> diikuti $n$ buah bit <code>0</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi: pecah eksponen $n = 10q + p$ sehingga $2^n = 2^p \cdot (2^{10})^q \approx 2^p \cdot 10^{3q}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2^{14} = 2^4 \cdot 2^{10} = 16 \times 1.024 = 16.384$ (pendekatan kasar $16.000$). Latihan: Hitung nilai eksak $2^{12}$ dan $2^{16}$ beserta persentase selisih terhadap $4.000$ dan $64.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan $2^{10} \approx 10^3$ hanya untuk estimasi cepat, bukan pengganti perhitungan alamat memori eksak. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat konversi pada Bab 5 dan perhitungan kapasitas pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $2^{10}$ sebagai $1.000$ dalam perancangan ukuran bus alamat atau buffer DMA.</p>
  </details>
  <details>
  <summary><h3>B. Bit, Nibble, Byte, Half-Word, Word, dan Double-Word</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan pengelompokan bit yang dipakai pada mikrokontroler 8/16/32/64-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ukuran bit, nibble, byte, serta istilah <em>word</em> sesuai konteks arsitektur prosesor.</p>
  <h4>Poin bahasan</h4>
  <p>1 nibble = 4 bit (1 digit hex); 1 byte = 8 bit (2 digit hex, rentang unsigned 0 hingga 255); ketergantungan definisi <em>word</em> pada arsitektur (16-bit pada x86 klasik/MSP430, 32-bit pada ARM Cortex-M/RISC-V RV32, 64-bit pada x86-64).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Byte</em> (B): 8 bit (kadang disebut <em>octet</em> dalam standar telekomunikasi); <em>nibble</em>: 4 bit; <em>word</em>: lebar alami register CPU.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi kapasitas: jumlah kombinasi untuk $k$ byte adalah $2^{8k}$. Untuk $k=2$ byte (16-bit): $2^{16} = 65.536$ keadaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Register status <code>0xA5</code> memiliki ukuran 1 byte (8 bit), terdiri dari nibble tinggi <code>0xA</code> ($1010_2$) dan nibble rendah <code>0x5</code> ($0101_2$). Latihan: Tentukan jumlah byte dan rentang nilai tak bertanda untuk kata data 32-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur pipeline atau set instruksi prosesor. Sumber: Harris &amp; Harris (2021); Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengelompokan 4-bit menuju heksadesimal pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan istilah <em>word</em> selalu berarti 16 bit pada dokumentasi prosesor 32-bit ARM atau RISC-V.</p>
  </details>
  <details>
  <summary><h3>C. Indeks Bit, Bit Masking, dan Ekstraksi Field Register</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan posisi bit terhadap penulisan mask biner untuk akses register perangkat keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca notasi rentang bit <code>[MSB:LSB]</code> dan membangun nilai biner untuk ekstraksi atau pengesetan field tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Penomoran bit mulai dari bit 0 (LSB); notasi rentang seperti <code>REG[7:4]</code>; operasi logika dasar pada level bit (<em>AND</em> untuk <em>masking</em>, <em>OR</em> untuk <em>set</em>, <em>XOR</em> untuk <em>toggle</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Bitmask</em>: pola bit yang menempatkan <code>1</code> pada posisi target yang dipertahankan atau diubah; <em>shift left</em> (<code><< k</code>): menggeser bit $k$ posisi ke kiri (setara kali $2^k$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ekstraksi field <code>[hi:lo]</code>: (1) hitung lebar $w = hi - lo + 1$; (2) bentuk mask $(2^w - 1)$; (3) geser kanan $lo$ posisi lalu lakukan AND dengan mask: <code>(val >> lo) &amp; ((1 << w) - 1)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada nilai 8-bit <code>0b1011_0110</code>, field <code>[6:4]</code> diperoleh dengan menggeser kanan 4 bit menjadi <code>0b1011</code> lalu AND dengan <code>0b111</code> menghasilkan <code>0b011</code> ($3_{10}$). Latihan: Ekstrak field <code>[3:1]</code> dari nilai <code>0x9E</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi gerbang logika fisik tidak diturunkan; fokus pada representasi posisi bit. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar analisis alamat dan <em>offset</em> heksadesimal pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung lebar field <code>[7:4]</code> sebagai $7-4=3$ bit alih-alih $7-4+1=4$ bit.</p>
  </details>
  <details>
  <summary><h3>D. Urutan Byte: Little-Endian versus Big-Endian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tata letak byte ganda (multi-byte) pada memori dan bingkai komunikasi serial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi urutan penyimpanan data 16-bit dan 32-bit antara format <em>little-endian</em> dan <em>big-endian</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan lokasi penyimpanan MSB dan LSB; ARM Cortex-M dan x86 umumnya <em>little-endian</em>; protokol jaringan TCP/IP (<em>network byte order</em>) dan Modbus memakai <em>big-endian</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Little-endian</em>: byte LSB berada di alamat memori terendah; <em>big-endian</em>: byte MSB berada di alamat memori terendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan 32-bit <code>0xB3 B2 B1 B0</code> mulai alamat $A$: pada <em>big-endian</em>, $(A, A+1, A+2, A+3) = (B_3, B_2, B_1, B_0)$; pada <em>little-endian</em>, $(A, A+1, A+2, A+3) = (B_0, B_1, B_2, B_3)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai 32-bit <code>0x12345678</code> di alamat <code>0x2000</code> pada sistem <em>little-endian</em> disimpan berturut-turut sebagai <code>78</code>, <code>56</code>, <code>34</code>, <code>12</code>. Latihan: Urutkan byte nilai <code>0xABCD</code> pada alamat <code>0x10</code> dan <code>0x11</code> untuk sistem <em>big-endian</em> dan <em>little-endian</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah urutan bit di dalam satu byte (fokus pada urutan antar-byte). Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan saat membaca <em>hex dump</em> dan bingkai protokol pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan nibble dalam satu byte (mis. menulis <code>87</code> alih-alih <code>78</code>) saat mengonversi ke <em>little-endian</em>.</p>
  </details>
  <details>
  <summary><h3>E. Paritas Bit dan Pengenalan Deteksi Galat Satu Bit Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bit paritas genap dan ganjil sebagai aplikasi langsung pencacahan bit <code>1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai bit paritas genap dan ganjil untuk deretan data 7-bit atau 8-bit.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>even parity</em> dan <em>odd parity</em>; pemakaian pada komunikasi UART klasik; keterbatasan hanya mampu mendeteksi jumlah bit galat ganjil (1, 3, ...) tanpa koreksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit paritas ($P$): bit tambahan yang membuat jumlah total bit <code>1</code> dalam bingkai bernilai genap (paritas genap) atau ganjil (paritas ganjil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: hitung jumlah bit <code>1</code> ($c$) pada data; untuk paritas genap, $P = c \bmod 2$; untuk paritas ganjil, $P = 1 - (c \bmod 2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data 7-bit <code>1011001</code> memiliki $c = 4$ buah bit <code>1</code>. Maka $P_{\text{genap}} = 0$ (total 4 bit <code>1</code>) dan $P_{\text{ganjil}} = 1$ (total 5 bit <code>1</code>). Latihan: Tentukan bit paritas genap dan ganjil untuk byte <code>0x5B</code> (<code>0101 1011</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode Hamming, CRC, maupun checksum kriptografis (ranah telekomunikasi dan ilmu komputer). Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman struktur bingkai biner sebelum beralih ke prefiks IEC pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bit paritas dapat memperbaiki bit yang rusak atau mendeteksi dua bit yang berubah bersamaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Prefiks Biner IEC 60027-2 dan Konvensi Satuan Kapasitas Data</h2></summary>
<p><strong>Catatan:</strong> Memisahkan secara tegas prefiks desimal SI (kB, MB, GB) dari prefiks biner IEC (KiB, MiB, GiB) agar tidak terjadi selisih kapasitas dalam desain sistem.</p>
  <details>
  <summary><h3>A. Latar Belakang Standar IEC 60027-2 dan ISO/IEC 80000-13</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sejarah ketidakpastian arti KB dan MB serta lahirnya standar prefiks biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan dibedakannya prefiks SI berbasis $10^3$ dan prefiks IEC berbasis $2^{10}$.</p>
  <h4>Poin bahasan</h4>
  <p>Ambiguitas historis penggunaan huruf <code>k</code>/<code>K</code>, <code>M</code>, <code>G</code> pada RAM vs media penyimpanan; publikasi IEC 60027-2 (1999, edisi ke-3 tahun 2005) dan harmonisasinya menjadi ISO/IEC 80000-13:2008.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prefiks SI: <code>k</code> ($10^3$), <code>M</code> ($10^6$), <code>G</code> ($10^9$), <code>T</code> ($10^{12}$). Prefiks biner IEC: <code>Ki</code> ($2^{10}$), <code>Mi</code> ($2^{20}$), <code>Gi</code> ($2^{30}$), <code>Ti</code> ($2^{40}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit dokumen spesifikasi: periksa apakah satuan ditulis dengan <code>i</code> (mis. <code>MiB</code>, <code>GiB</code>) untuk kelipatan 1.024 atau tanpa <code>i</code> (<code>MB</code>, <code>GB</code>) untuk kelipatan 1.000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapasitas $1\text{ KiB} = 1.024\text{ B}$, sedangkan $1\text{ kB} = 1.000\text{ B}$ (selisih tepat 24 B atau 2,4%). Latihan: Tentukan nilai eksak byte untuk $4\text{ MiB}$ dan $4\text{ MB}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada satuan kapasitas bit dan byte; tidak membahas dinamika industri penyimpanan secara luas. Sumber: IEC 60027-2 (2005); ISO/IEC 80000-13 (2008).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan nilai $2^{10}$ dari Bab 3.A dengan standar internasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <code>KB</code> saat sebenarnya menghitung kelipatan <code>1.024</code> byte dalam dokumen teknis resmi.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Selisih Persentase Antara SI dan IEC</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kesenjangan kapasitas yang semakin melebar pada orde Mega, Giga, dan Tera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio konversi eksak antara kapasitas SI (GB/TB) dan pelaporan sistem operasi berbasis IEC (GiB/TiB).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus rasio $(1000/1024)^k$; mengapa media 1 TB terbaca sekitar 931 GiB pada perangkat lunak berbasis biner; selisih relatif terhadap SI ($\delta_k$): 2,34% (Ki vs k), 4,63% (Mi vs M), 6,87% (Gi vs G), dan 9,05% (Ti vs T).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konversi tingkat $k$: $R_k = (1000 / 1024)^k$, dengan $k=1$ (kilo/kibi), $k=2$ (mega/mebi), $k=3$ (giga/gibi), $k=4$ (tera/tebi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi dari $X$ satuan SI ke IEC: $X_{\text{IEC}} = X_{\text{SI}} \times (1000/1024)^k$. Persentase selisih relatif terhadap SI: $\delta_k = (1 - (1000/1024)^k) \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Media $500\text{ GB} = 500 \times 10^9\text{ B}$ setara dengan $500 \times (1000/1024)^3 \approx 465{,}66\text{ GiB}$. Latihan: Hitung nilai eksak dalam TiB untuk kapasitas $2\text{ TB}$ ($2 \times 10^{12}\text{ B}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan ruang tambahan yang dipakai oleh tabel partisi dan sistem berkas. Sumber: ISO/IEC 80000-13 (2008).</p>
  <h4>Keterkaitan</h4>
  <p>Berguna saat menghitung ukuran peta memori dan kapasitas dump pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih kapasitas 1 TB menjadi 931 GiB sebagai kerusakan media penyimpanan.</p>
  </details>
  <details>
  <summary><h3>C. Bit per Detik (bps) versus Byte per Detik (B/s)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerancuan huruf kecil <code>b</code> (bit) dan huruf besar <code>B</code> (byte) pada laju komunikasi data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi laju transfer serial dan jaringan antara <code>bps</code> dan <code>B/s</code> secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Standar telekomunikasi selalu memakai prefiks SI untuk laju data (<code>kbps</code> $= 1.000$ bit/s, <code>Mbps</code> $= 1.000.000$ bit/s); faktor pembagi 8 untuk muatan bersih atau 10 untuk bingkai UART 8N1 (1 <em>start</em>, 8 data, 1 <em>stop</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>b</code>: bit; <code>B</code>: byte (8 bit); laju baud vs laju muatan byte bersih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus konversi ideal: $L_{\text{B/s}} = L_{\text{bps}} / 8$. Untuk UART 8N1 (10 bit per byte): $L_{\text{B/s}} = \text{Baud} / 10$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kanal 115.200 baud UART 8N1 mentransfer maksimum $115.200 / 10 = 11.520\text{ B/s} = 11{,}25\text{ KiB/s}$. Latihan: Berapa waktu minimum untuk mengirim berkas $64\text{ KiB}$ ($65.536\text{ B}$) pada laju bersih $1\text{ Mbps}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan <em>overhead</em> protokol lapisan atas seperti header IP/TCP. Sumber: IEC 60027-2 (2005).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi perhitungan ukuran bingkai dan waktu transfer dump biner/hex.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi laju <code>100 Mbps</code> dengan <code>1024</code> alih-alih <code>8</code> ketika menghitung laju <code>MB/s</code>.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Jumlah Bit Alamat dari Kapasitas Memori IEC</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran memori dalam KiB/MiB dengan jumlah jalur alamat biner dan rentang heksadesimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah bit alamat $n$ yang dibutuhkan untuk mengalamatkan memori biner $C$ byte.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan $C = 2^n$ byte; pemetaan <code>1 KiB</code> = 10 bit alamat, <code>64 KiB</code> = 16 bit alamat, <code>1 MiB</code> = 20 bit alamat, <code>4 GiB</code> = 32 bit alamat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar bus alamat ($n$): $n = \log_2(C)$ untuk sistem beralamat per byte (<em>byte-addressable</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: nyatakan $C$ sebagai $m \times 2^p$; maka $n = \log_2(m) + p$. Alamat tertinggi adalah $C - 1$ dalam heksadesimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memori $64\text{ KiB} = 2^6 \times 2^{10} = 2^{16}\text{ B}$ memerlukan 16 bit alamat dengan rentang <code>0x0000</code> hingga <code>0xFFFF</code>. Latihan: Tentukan jumlah bit alamat dan alamat akhir (mulai <code>0x00000</code>) untuk memori $256\text{ KiB}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur internal sel SRAM/DRAM maupun <em>chip select</em> (dibahas di Buku 31). Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke aritmetika alamat heksadesimal pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis alamat akhir memori 64 KiB sebagai <code>0x10000</code> (berarti 65.537 byte jika dimulai dari <code>0x0000</code>).</p>
  </details>
  <details>
  <summary><h3>E. Tabel Referensi Cepat Prefiks Biner dan Studi Kasus Lembar Data</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan latihan pembacaan spesifikasi komponen agar pembaca terbiasa membedakan satuan SI, IEC, dan organisasi bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan penamaan kapasitas chip memori seperti <code>64 Mbit</code> vs <code>8 MiB</code> dengan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi pabrikan semikonduktor memakai <code>Mbit</code> / <code>Mb</code> (megabit) dan organisasi <code>8M × 8</code>; konversi bit ke byte membagi 8; verifikasi kapasitas efektif untuk penyimpanan log.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>Mb</code> / <code>Mbit</code>: megabit ($10^6$ atau $2^{20}$ bit tergantung konteks lembar data); <code>MB</code> / <code>MiB</code>: satuan dalam byte.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengecekan: (1) pastikan apakah satuan pada judul lembar data adalah bit (<code>b</code>) atau byte (<code>B</code>); (2) periksa baris organisasi memori (mis. <code>8.388.608 words × 8 bits</code>); (3) hitung kapasitas byte eksak dari hasil perkalian organisasi tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memori Flash berlabel <code>64-Mbit</code> dengan organisasi <code>8M × 8</code> menyimpan tepat $8 \times 2^{20} = 8.388.608\text{ byte} = 8\text{ MiB}$. Latihan: Berapa KiB data yang dapat disimpan oleh chip EEPROM berlabel <code>256-Kbit</code> ($32\text{K} \times 8$)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan teknologi die atau daya tahan tulis Flash (ranah Buku 31). Sumber: IEC 60027-2 (2005); Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan satuan data sebelum memasuki teknik konversi penuh di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca label <code>64-Mbit</code> pada chip Flash sebagai <code>64 MB</code> sehingga salah memperkirakan kapasitas sebesar 8 kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konversi Biner ke Desimal dan Desimal ke Biner (Bilangan Bulat)</h2></summary>
<p><strong>Catatan:</strong> Menguasai seluruh teknik konversi bilangan bulat antara basis 2 dan basis 10 secara cepat, tepat, dan dapat diverifikasi.</p>
  <details>
  <summary><h3>A. Konversi Biner ke Desimal dengan Metode Bobot Posisi</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan nilai bobot $2^i$ hanya pada posisi bit bernilai <code>1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah bilangan biner 8-bit hingga 16-bit menjadi nilai desimal tanpa kalkulator.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan langsung deret pangkat dua; cara menulis baris bobot di atas deretan bit; pengabaian suku berbobot <code>0</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai desimal: $D = \sum_{i=0}^{n-1} b_i \cdot 2^i$, dengan $b_i \in \{0, 1\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tuliskan bit dari kiri ke kanan; (2) beri label bobot $2^0, 2^1, \dots, 2^{n-1}$ dari kanan ke kiri; (3) jumlahkan semua bobot yang memiliki bit <code>1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1011\ 0101_2 = 128 + 32 + 16 + 4 + 1 = 181_{10}$. Latihan: Konversikan $1101\ 1010_2$ dan $0110\ 0111_2$ ke desimal dengan metode bobot posisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus bilangan biner tak bertanda (<em>unsigned</em>). Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.A dan Bab 3.A menuju bilangan pecahan di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bobot mulai dari $2^1$ pada bit paling kanan sehingga nilai desimal berlipat dua.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Biner ke Desimal dengan Metode Horner (Double-and-Add)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alternatif berurutan dari kiri ke kanan yang mudah diprogram dan dihafal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai desimal dari deretan bit panjang secara berurutan tanpa harus menghafal pangkat dua tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Operasi ganda-dan-tambah (<code>2 * acc + bit</code>); ideal untuk membaca aliran bit serial satu demi satu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulator awal $A_0 = 0$; pembaruan pada bit ke-$k$ (dari MSB ke LSB): $A_{k} = 2 A_{k-1} + b_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: mulai dari MSB, kalikan hasil sebelumnya dengan 2 lalu tambahkan bit saat ini; ulangi sampai LSB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $110010_2$: $0\to 1\to 3\to 6\to 12\to 25\to 50_{10}$. Cek bobot: $32+16+2=50$. Latihan: Terapkan metode <em>double-and-add</em> pada $1011011_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Efisien untuk input <em>unsigned</em>; untuk input bertanda gunakan dua's complement (Bab 11). Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Mengkhususkan skema Horner umum dari Bab 2.C ke basis 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan 2 pada langkah yang bitnya bernilai <code>0</code>.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Desimal ke Biner dengan Pembagian 2 Berulang</h3></summary>
  <p><strong>Catatan:</strong> Metode algoritmis baku untuk mengubah sembarang bilangan bulat desimal ke biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bilangan desimal hingga ribuan ke biner memakai tabel bagi-2 dan sisa.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur tabel tiga kolom (Bilangan, Hasil Bagi, Sisa); pembacaan sisa dari bawah ke atas; penambahan <em>leading zero</em> agar pas 8-bit atau 16-bit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa pembagian $s_k = q_k \bmod 2 \in \{0, 1\}$ langsung menjadi bit ke-$k$ mulai dari LSB.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: bagi bilangan bulat dengan 2 berulang kali hingga hasil bagi sama dengan 0; baca kolom sisa dari bawah (MSB) ke atas (LSB); tambahkan bit <code>0</code> di depan bila perlu menyelaraskan ke kelipatan 4/8 bit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $156_{10}$: $156\to 78$ s$0$; $78\to 39$ s$0$; $39\to 19$ s$1$; $19\to 9$ s$1$; $9\to 4$ s$1$; $4\to 2$ s$0$; $2\to 1$ s$0$; $1\to 0$ s$1$. Hasil: $1001\ 1100_2$. Latihan: Konversikan $213_{10}$ ke biner 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus bilangan bulat tak negatif. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Mengkhususkan algoritma Bab 2.D ke basis 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pembagian ketika hasil bagi masih 1 tanpa mencatat sisa <code>1</code> terakhir sebagai MSB.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Desimal ke Biner dengan Pengurangan Pangkat Dua Terbesar</h3></summary>
  <p><strong>Catatan:</strong> Metode cepat yang disukai praktisi untuk bilangan hingga 8 atau 12 bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah bilangan desimal menjadi biner secara mental dengan mengurangkan bobot pangkat dua terbesar yang muat.</p>
  <h4>Poin bahasan</h4>
  <p>Seleksi rakus (<em>greedy</em>) bobot $2^i \le N$; pengisian <code>1</code> untuk bobot yang dipakai dan <code>0</code> untuk bobot yang dilewati; lebih cepat dari pembagian berulang untuk nilai seperti $192$ atau $240$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa berjalan $R$ dimulai dari $N$; jika $2^i \le R$, tetapkan $b_i = 1$ dan $R \leftarrow R - 2^i$, selain itu $b_i = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cari $2^k \le N < 2^{k+1}$; (2) uji berurutan dari $i=k$ turun ke $0$; (3) pastikan sisa akhir $R = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $197_{10}$: kurangi $128$ (sisa $69$), kurangi $64$ (sisa $5$), lewati $32,16,8$, kurangi $4$ (sisa $1$), lewati $2$, kurangi $1$ (sisa $0$). Hasil: $1100\ 0101_2$. Latihan: Ubah $170_{10}$ dan $245_{10}$ menggunakan metode pengurangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Rawan kesalahan jika melompati satu kolom bobot pangkat dua yang tidak dipakai. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Saling melengkapi dengan metode bagi-2 pada Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menulis bit <code>0</code> untuk bobot yang lebih besar daripada sisa berjalan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Terpadu dan Teknik Verifikasi Melalui Nilai Desimal Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketepatan konversi memakai identitas $2^n - 1$ dan komplemen bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan patokan <code>0xFF</code> ($255$) dan pola bergantian (<code>10101010</code>, <code>01010101</code>) untuk mempercepat verifikasi konversi.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas nilai mendekati $2^n$: misalnya $254 = 255 - 1 = 1111\ 1110_2$; pola simetri nibble; pengecekan paritas dan batas atas/bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai penuh $n$-bit: $(11\dots 1)_2 = 2^n - 1$; jika $N$ dekat dengan $2^n - 1$, hitung selisihnya $d = (2^n - 1) - N$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cepat dekat batas atas: (1) konversi selisih $d$ ke biner $n$-bit; (2) balik seluruh bit (<code>0</code> menjadi <code>1</code>, <code>1</code> menjadi <code>0</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $248_{10}$ berjarak $255 - 248 = 7 = 0000\ 0111_2$; membalik semua bit langsung memberi $1111\ 1000_2$. Latihan: Gunakan metode selisih dari $255$ untuk mengubah $237_{10}$ dan $251_{10}$ ke biner 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode selisih ini hanya akurat untuk rentang $0 \le N \le 2^n - 1$. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju konsep komplemen satu pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih dari $256$ alih-alih $255$ sebelum membalik seluruh bit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konversi Pecahan Biner dan Batas Ketelitian Fixed-Point Sederhana</h2></summary>
<p><strong>Catatan:</strong> Mempelajari konversi bilangan biner di kanan titik radiks, galat representasi desimal, serta notasi fixed-point tanpa masuk ke IEEE 754.</p>
  <details>
  <summary><h3>A. Bobot Negatif di Kanan Titik Radiks Biner</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan nilai tempat $2^{-1}, 2^{-2}, 2^{-3}, \dots$ untuk pecahan biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi pecahan biner hingga 6 digit di belakang koma menjadi pecahan desimal eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot $1/2 = 0{,}5$, $1/4 = 0{,}25$, $1/8 = 0{,}125$, $1/16 = 0{,}0625$, $1/32 = 0{,}03125$, $1/64 = 0{,}015625$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pecahan biner: $F = \sum_{j=1}^{m} b_{-j} \cdot 2^{-j}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: kalikan tiap bit di kanan titik radiks dengan bobot $2^{-j}$ lalu jumlahkan seluruh suku yang bitnya bernilai <code>1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $0{,}1011_2 = 0{,}5 + 0 + 0{,}125 + 0{,}0625 = 0{,}6875_{10}$. Latihan: Konversikan $101{,}01101_2$ ke desimal eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas representasi titik tetap (<em>fixed-point</em>); tidak membahas normalisasi eksponen IEEE 754. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5 ke wilayah pecahan non-negatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $0{,}101_2$ bernilai $0{,}101_{10}$ atau mengabaikan urutan bobot dari kiri ke kanan di kanan titik radiks.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Pecahan Desimal ke Biner dengan Perkalian 2 Berulang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah perkalian dua berulang dan memisahkan bagian bulat sebagai digit biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi pecahan desimal $0 < f < 1$ ke biner hingga ketelitian $m$ bit.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan ambil bit bulat (MSB pecahan terlebih dahulu); kondisi berhenti saat sisa pecahan tepat 0 atau saat batas $m$ bit tercapai; urutan baca dari atas ke bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk iterasi $j$: $p_j = 2 f_{j-1}$; bit $b_{-j} = \lfloor p_j \rfloor$; sisa baru $f_j = p_j - b_{-j}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: kalikan bagian pecahan dengan 2, catat bagian bulat (0 atau 1), simpan sisa pecahan untuk iterasi berikutnya; tulis bit hasil dari atas ke bawah di kanan koma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $0{,}625_{10}$: $0{,}625\times 2 = 1{,}25$ (bit <code>1</code>), $0{,}25\times 2 = 0{,}50$ (bit <code>0</code>), $0{,}50\times 2 = 1{,}00$ (bit <code>1</code>). Hasil: $0{,}101_2$. Latihan: Ubah $0{,}3125_{10}$ dan $0{,}8125_{10}$ ke biner.</p>
  <h4>Batas Cakupan</h4>
  <p>Bilangan bulat dan pecahan harus dipisahkan serta dikonversi dengan dua prosedur berbeda. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Berlawanan arah dengan Bab 6.A dan melengkapi Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca bit hasil perkalian berulang dari bawah ke atas (kebiasaan dari pembagian berulang).</p>
  </details>
  <details>
  <summary><h3>C. Pecahan Berulang Tak Berhingga dan Galat Pemotongan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa $0{,}1_{10}$ tidak dapat direpresentasikan secara eksak dalam biner berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi pola berulang pada konversi pecahan desimal dan menghitung galat pemotongan (<em>truncation error</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Syarat pecahan berakhir dalam biner: penyebut bentuk sederhana harus murni pangkat dua ($2^k$); kasus klasik $0{,}1_{10} = 0{,}0001100110011\dots_2$; batas galat pemotongan $< 2^{-m}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat absolut: $|\epsilon| = |f_{\text{eksak}} - f_{\text{biner}}|$; resolusi $m$ bit pecahan: $\Delta = 2^{-m}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: jalankan perkalian 2 hingga sisa pecahan pernah muncul sebelumnya untuk menandai periode berulang; bila dipotong pada $m$ bit, hitung selisihnya terhadap nilai asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pemotongan 8 bit, $0{,}1_{10} \approx 0{,}00011001_2 = 25/256 = 0{,}09765625_{10}$ sehingga galat absolutnya $0{,}00234375$ (atau $2{,}34\%$). Latihan: Hitung galat absolut jika $0{,}2_{10}$ dipotong menjadi 6 bit pecahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembulatan IEEE 754 (<em>round-to-nearest-even</em>) tidak dibahas di buku ini. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan munculnya BCD pada sistem keuangan/pengukuran di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $0{,}1_{10}$ dapat disimpan tanpa galat dalam format biner murni hanya dengan menambah beberapa bit.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Q-Format Fixed-Point Sederhana (Qm.n)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan notasi fixed-point yang umum dipakai pada DSP dan mikrokontroler tanpa FPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resolusi dan rentang bilangan tak bertanda dalam format <code>UQm.n</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan $m$ bit bulat dan $n$ bit pecahan pada kata $(m+n)$-bit; faktor skala $2^n$; keuntungan kecepatan operasi integer murni di ALU.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>UQm.n</code>: bilangan tak bertanda dengan $m$ bit bulat dan $n$ bit pecahan; resolusi $\Delta = 2^{-n}$; rentang $[0, 2^m - 2^{-n}]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi integer tersimpan $K$ ke nilai riil: $x = K \cdot 2^{-n}$. Kebalikannya: $K = \text{round}(x \cdot 2^n)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada format <code>UQ4.4</code> (8-bit total), resolusinya $2^{-4} = 0{,}0625$ dan nilai maksimumnya $16 - 0{,}0625 = 15{,}9375$. Nilai byte <code>0x2A</code> ($42_{10}$) mewakili $42 / 16 = 2{,}625$. Latihan: Hitung nilai riil yang diwakili oleh <code>0x6C</code> dalam format <code>UQ4.4</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Format <em>signed</em> <code>Qm.n</code> dan <em>saturation arithmetic</em> lanjutan dibahas di DSP/Bidang 08; di sini hanya fondasi konversi. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan aplikasi praktis Bab 6.A sampai 6.C pada perangkat keras tertanam.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi integer hasil penjumlahan dengan $2^n$ atau mencampur dua operan dengan nilai $n$ berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Perbandingan Representasi Pecahan: Biner Fixed-Point vs Desimal</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab pecahan dengan kriteria pemilihan representasi bagi pengukuran dan aritmetika uang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan <em>fixed-point</em> biner memadai dan kapan representasi desimal (BCD/skala 10) lebih aman.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan galat akumulasi untuk langkah <code>0,1</code> (uang/desimal) vs langkah <code>1/16</code> (sensor/ADC); dampak pemilihan faktor skala $100$ (sen) vs $2^8$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulasi galat linear: $N$ penjumlahan dengan galat satuan $\epsilon$ menghasilkan galat hingga $N \cdot \epsilon$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keputusan: (1) jika domain menuntut kelipatan eksak $0{,}1$ atau $0{,}01$, hindari biner pecahan; (2) gunakan bilangan bulat berskala desimal atau BCD; (3) jika domain berbasis rasio $2^n$ (ADC/DAC), gunakan <em>fixed-point</em> biner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penjumlahan $0{,}1$ sebanyak 1.000 kali menggunakan aproksimasi 8-bit <code>0,09765625</code> menghasilkan <code>97,65625</code> (meleset <code>2,34375</code>). Latihan: Tentukan berapa bit pecahan minimum agar galat tunggal $0{,}1_{10}$ kurang dari $0{,}0001$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau aspek representasi angka, bukan desain ADC/DAC. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks mengapa BCD dipelajari pada Bab 15 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi biner 8-bit untuk perhitungan moneter desimal lalu mengharapkan saldo akhir nol persis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sistem Bilangan Oktal dan Konversi Biner-Oktal</h2></summary>
<p><strong>Catatan:</strong> Mempelajari basis 8 sebagai pengelompokan 3-bit dan memahami pemakaiannya pada dokumentasi klasik serta izin sistem.</p>
  <details>
  <summary><h3>A. Struktur Basis 8 dan Pengelompokan 3-Bit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan eksak $8 = 2^3$ yang membuat konversi biner-oktal bebas pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan delapan simbol oktal (<code>0</code> sampai <code>7</code>) ke kombinasi biner 3-bit secara langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan $8^1 = 2^3$; ketiadaan digit <code>8</code> dan <code>9</code> dalam oktal; tabel padanan 3-bit dari <code>000</code> (<code>0</code>) hingga <code>111</code> (<code>7</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Digit oktal ($d_8$): anggota himpunan $\{0, 1, 2, 3, 4, 5, 6, 7\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan: setiap 1 digit oktal diganti langsung dengan 3 bit biner yang setara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $527_8 = (101)(010)(111)_2 = 101010111_2$. Latihan: Terjemahkan $743_8$ dan $106_8$ ke biner.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas representasi angka oktal; bukan arsitektur komputer lama. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan pengantar bagi pengelompokan 4-bit heksadesimal pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka seperti <code>489</code> dengan subskrip 8 padahal digit <code>8</code> dan <code>9</code> tidak sah dalam basis 8.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Biner ke Oktal (Bulat dan Pecahan)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan pengelompokan 3-bit mulai dari titik radiks ke kiri dan ke kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan deretan biner bulat maupun pecahan menjadi oktal dengan penambahan nol yang benar.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan <em>padding</em> nol di ujung kiri untuk bagian bulat dan di ujung kanan untuk bagian pecahan; konsistensi titik radiks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup 3-bit bulat: dimulai dari LSB ke kiri; grup 3-bit pecahan: dimulai dari $2^{-1}$ ke kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bagi bagian bulat per 3 bit dari kanan ke kiri, lengkapi <code>0</code> di kiri jika kurang; (2) bagi bagian pecahan per 3 bit dari kiri ke kanan, lengkapi <code>0</code> di kanan jika kurang; (3) ubah tiap grup ke digit oktal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $10110{,}11_2$ dipisah menjadi $(010)(110) . (110)_2 = 26{,}6_8$. Latihan: Konversikan $1101011{,}0101_2$ ke oktal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggabungkan digit melintasi titik radiks. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.A menuju perbandingan konversi oktal-desimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan nol di sebelah kiri untuk bagian pecahan (sehingga nilai pecahan mengecil faktor 2 atau 4).</p>
  </details>
  <details>
  <summary><h3>C. Konversi Oktal ke Desimal dan Desimal ke Oktal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan polinomial pangkat 8 dan pembagian berulang 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah nilai antara basis 8 dan basis 10 secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot $8^0=1$, $8^1=8$, $8^2=64$, $8^3=512$; pembagian berulang dengan 8; verifikasi silang lewat biner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai desimal: $D = \sum d_i \cdot 8^i$; sisa bagi $s_k = q_k \bmod 8$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desimal ke oktal: bagi dengan 8 berulang kali hingga hasil bagi 0, lalu baca sisa dari bawah ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $345_8 = 3(64) + 4(8) + 5(1) = 192 + 32 + 5 = 229_{10}$. Balik: $229 \div 8 = 28$ s$5$; $28 \div 8 = 3$ s$4$; $3 \div 8 = 0$ s$3 \Rightarrow 345_8$. Latihan: Ubah $500_{10}$ ke oktal.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada bilangan bulat tak negatif. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Mengkhususkan metode Bab 2.A dan Bab 2.D pada basis 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengonversi oktal ke desimal lalu salah mengalikan digit puluhan dengan 10 alih-alih 8.</p>
  </details>
  <details>
  <summary><h3>D. Konversi Oktal ke Heksadesimal Melalui Jembatan Biner</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan rute paling aman dan minim kesalahan saat berpindah antara basis 8 dan basis 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bilangan oktal ke heksadesimal (dan sebaliknya) tanpa melewati basis 10.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa $8$ dan $16$ tidak berkelipatan eksak satu tingkat namun keduanya pangkat dua; biner sebagai perantara cepat; penyesuaian <em>leading zero</em> dari kelipatan 3 ke kelipatan 4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jembatan biner: $\text{Oktal} \xrightarrow{\text{grup 3}} \text{Biner} \xrightarrow{\text{grup 4}} \text{Hex}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ekspansikan setiap digit oktal menjadi tepat 3 bit; (2) kelompokkan ulang deretan bit menjadi 4-bit dari kanan ke kiri; (3) ubah setiap nibble ke digit hex.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $372_8 \to (011)(111)(010)_2 = 0\ 1111\ 1010_2 \to \text{0FA}_{16} = \text{FA}_{16}$. Latihan: Ubah $654_8$ ke heksadesimal melalui jembatan biner.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk bagian pecahan, pengelompokan ulang dimulai dari kanan titik radiks. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dengan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan nol di tengah hasil ekspansi 3-bit sehingga pergeseran posisi bit merusak seluruh konversi.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Nyata Oktal: Pengelompokan 3-Bit pada Sistem Modern</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alasan mengapa oktal tetap dipakai di beberapa domain meski heksadesimal mendominasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kode oktal 3-bit seperti izin berkas POSIX (<code>rwx</code>) dan kode instruksi klasik tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Pola 3-bit <code>rwx</code> (4=baca, 2=tulis, 1=eksekusi) pada sistem operasi Unix/Linux; perbandingan dengan heksadesimal untuk bus 8/16/32-bit modern.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bit izin: <code>r</code> ($100_2 = 4$), <code>w</code> ($010_2 = 2$), <code>x</code> ($001_2 = 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur baca: ubah masing-masing digit oktal ke 3 bit lalu cocokkan ke posisi (<code>r</code>, <code>w</code>, <code>x</code>) untuk pemilik, grup, dan lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai oktal <code>0755</code> berarti pemilik <code>111</code> (<code>rwx</code>), grup <code>101</code> (<code>r-x</code>), lainnya <code>101</code> (<code>r-x</code>). Latihan: Tuliskan kode oktal untuk pola izin <code>rw-r-----</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas representasi bitnya, bukan administrasi sistem operasi. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan relevansi praktis sebelum beralih ke basis 16 di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira awalan <code>0</code> pada literal angka bahasa C (<code>010</code>) bernilai sepuluh desimal padahal dibaca sebagai delapan oktal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sistem Bilangan Heksadesimal dan Pengelompokan 4-Bit</h2></summary>
<p><strong>Catatan:</strong> Menguasai basis 16 sebagai bahasa kerja utama insinyur elektronika digital untuk membaca register, warna, dan alamat memori.</p>
  <details>
  <summary><h3>A. Enam Belas Simbol (0-9, A-F) dan Pemetaan Nibble</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan korespondensi satu-ke-satu antara 16 nilai 4-bit dan simbol heksadesimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghafal dan menggunakan pemetaan <code>0x0</code> hingga <code>0xF</code> ke biner 4-bit secara instan.</p>
  <h4>Poin bahasan</h4>
  <p>Simbol <code>A</code>=10 (<code>1010</code>), <code>B</code>=11 (<code>1011</code>), <code>C</code>=12 (<code>1100</code>), <code>D</code>=13 (<code>1101</code>), <code>E</code>=14 (<code>1110</code>), <code>F</code>=15 (<code>1111</code>); ketidakpekaan huruf besar/kecil (<code>0xaf</code> = <code>0xAF</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Heksadesimal: sistem basis $16 = 2^4$; 1 digit hex mewakili tepat 1 nibble (4 bit); 2 digit hex mewakili 1 byte (8 bit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cepat: gunakan patokan <code>A</code> = 10 (<code>8+2</code>), <code>C</code> = 12 (<code>8+4</code>), <code>F</code> = 15 (<code>8+4+2+1</code>) untuk menurunkan simbol lain dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Byte <code>0xC9</code> langsung diterjemahkan menjadi nibble <code>1100</code> (<code>C</code>) dan <code>1001</code> (<code>9</code>), yakni <code>1100 1001_2</code>. Latihan: Terjemahkan <code>0x3E</code>, <code>0xB4</code>, dan <code>0x7A</code> ke biner 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada representasi biner-hex tak bertanda. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi aritmetika heksadesimal pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar nilai <code>D</code> (13) dengan <code>E</code> (14) atau <code>B</code> (11) dengan <code>C</code> (12) saat tergesa-gesa.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Biner ke Heksadesimal (Bulat dan Pecahan)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun teknik kompresi deretan biner panjang menjadi bentuk hex yang ringkas dan bebas galat baca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah deretan biner hingga 32 bit dan pecahan biner menjadi notasi heksadesimal.</p>
  <h4>Poin bahasan</h4>
  <p>Pengelompokan 4-bit dari titik radiks ke kiri (bagian bulat) dan ke kanan (bagian pecahan); pengisian nol padding di tepi luar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup 4-bit (nibble): selalu berawal dari titik radiks sehingga bobot bit tetap sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bagi bagian bulat per 4 bit dari kanan ke kiri (tambah <code>0</code> di kiri bila kurang); (2) bagi bagian pecahan per 4 bit dari kiri ke kanan (tambah <code>0</code> di kanan bila kurang); (3) ganti tiap nibble dengan simbol hex.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $110110{,}101_2 \to (0011)(0110).(1010)_2 = 36{,}\text{A}_{16}$. Latihan: Konversikan $1011110101{,}01101_2$ ke heksadesimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh menggeser kelompok melintasi titik radiks. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8.A dan sejajar dengan Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca 4-bit pecahan <code>0.101</code> sebagai <code>0.5</code> alih-alih melengkapi nol di kanan menjadi <code>0.1010</code> (<code>0.A</code>).</p>
  </details>
  <details>
  <summary><h3>C. Konversi Heksadesimal ke Desimal dan Desimal ke Heksadesimal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan bobot pangkat 16 dan metode pembagian 16 berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi nilai hingga 4 digit heksadesimal (<code>0xFFFF</code>) ke desimal dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot $16^0=1$, $16^1=16$, $16^2=256$, $16^3=4.096$; pembagian berulang 16 dengan sisa <code>10..15</code> diubah ke <code>A..F</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai desimal: $D = \sum_{i=0}^{n-1} h_i \cdot 16^i$, dengan $h_i \in \{0,\dots,15\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desimal ke hex: bagi bilangan dengan 16 berulang kali, ubah setiap sisa 10–15 ke huruf <code>A</code>–<code>F</code>, baca sisa dari bawah ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\text{2F}_{16} = 2(16) + 15(1) = 47_{10}$. Balik untuk $427_{10}$: $427 \div 16 = 26$ sisa $11$ (<code>B</code>); $26 \div 16 = 1$ sisa $10$ (<code>A</code>); $1 \div 16 = 0$ sisa $1 \Rightarrow \text{1AB}_{16}$. Latihan: Konversikan <code>0x1F4</code> ke desimal dan $1.000_{10}$ ke heksadesimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus bilangan bulat tak bertanda. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Mengkhususkan metode Bab 2.A dan Bab 2.D pada basis 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sisa 11 sebagai dua digit <code>11</code> alih-alih huruf <code>B</code> sehingga hasil menjadi <code>11011</code>.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Efisiensi Notasi: Biner, Oktal, Desimal, dan Heksadesimal</h3></summary>
  <p><strong>Catatan:</strong> Menilai panjang karakter dan keterbacaan keempat basis pada dokumentasi teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih basis notasi paling tepat saat menyajikan data pada tabel register, logika, atau antarmuka pengguna.</p>
  <h4>Poin bahasan</h4>
  <p>Biner untuk visibilitas bit individual; hex untuk pengelompokan byte padat (4× lebih ringkas dari biner); desimal untuk tampilan manusia dan perhitungan besaran fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kompresi karakter: biner 1:1 bit, oktal 1:3 bit, heksadesimal 1:4 bit, desimal $\approx 1:3{,}322$ bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) jika memeriksa satu pin/bendera, tampilkan biner; (2) jika memeriksa kata 16/32/64-bit, tampilkan hex; (3) jika menampilkan hasil ukur bagi operator, konversi ke desimal atau BCD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kata 16-bit <code>1010110001011111</code> (16 karakter) diringkas menjadi <code>0xAC5F</code> (4 karakter hex) tanpa kehilangan satu bit pun. Latihan: Hitung jumlah digit yang diperlukan dalam biner, oktal, desimal, dan hex untuk nilai $65.535_{10}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompresi data kehilangan/tanpa kehilangan (entropi). Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan gaya penyajian pada Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai notasi biner 32 karakter dalam log sistem tertanam sehingga rawan salah salin manusia.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Representasi Warna RGB dan Konstanta Register</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pemakaian nyata pengemasan beberapa field 8-bit dalam satu kata heksadesimal 24-bit atau 32-bit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah kata hex 24-bit <code>#RRGGBB</code> dan konfigurasi register 32-bit menjadi komponen byte individual.</p>
  <h4>Poin bahasan</h4>
  <p>Format warna web/display <code>#RRGGBB</code> (3 byte); nilai persentase intensitas 0–255; konstanta mask <code>0x00FF00</code> untuk mengisolasi kanal hijau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kata gabungan 24-bit: $W = (R \ll 16) + (G \ll 8) + B$, dengan $R, G, B \in [0, 255]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemisahan: ambil 2 digit hex teratas untuk $R$, tengah untuk $G$, dan terbawah untuk $B$, lalu konversi masing-masing ke desimal 0–255.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>#2A7FC0</code> memiliki $R = \text{2A}_{16} = 42$, $G = \text{7F}_{16} = 127$, dan $B = \text{C0}_{16} = 192$. Latihan: Pecah nilai warna <code>#E05418</code> menjadi tiga nilai desimal (R, G, B).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas representasi numeriknya, bukan ruang warna sRGB atau gamma. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan keterampilan baca hex sebelum memasuki aritmetika biner pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kanal <code>#80</code> bernilai 80% padahal $128/255 \approx 50{,}2\%$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aritmetika Biner Tak Bertanda: Penjumlahan, Pengurangan, dan Carry</h2></summary>
<p><strong>Catatan:</strong> Mempelajari aturan dasar penjumlahan dan pengurangan biner, propagasi carry/borrow, serta referensi perangkat keras SN74LS283.</p>
  <details>
  <summary><h3>A. Empat Aturan Penjumlahan Biner dan Propagasi Carry</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tabel kebenaran penjumlahan bit tunggal beserta masukan carry.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan dua bilangan biner 8-bit hingga 16-bit secara manual dengan pelacakan <em>carry</em> per kolom.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan $0+0=0$, $0+1=1$, $1+0=1$, $1+1=10_2$ (sum 0, carry 1), dan $1+1+1=11_2$ (sum 1, carry 1); istilah <em>half-adder</em> vs <em>full-adder</em> secara fungsional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kolom ke-$i$: $S_i = A_i \oplus B_i \oplus C_i$, dan $C_{i+1} = (A_i \land B_i) \lor (C_i \land (A_i \oplus B_i))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penjumlahan $n$-bit: (1) sejajarkan LSB; (2) mulai dengan $C_0 = 0$; (3) hitung $S_i$ dan $C_{i+1}$ kolom demi kolom ke kiri; (4) simpan $C_n$ sebagai <em>carry-out</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1011_2 (11) + 0110_2 (6) = 1\ 0001_2 (17)$ dengan $C_4 = 1$. Latihan: Jumlahkan $1101\ 0110_2$ dan $0111\ 1011_2$ serta verifikasi hasilnya dalam desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan rangkaian gerbang fisik penjumlah diserahkan ke Buku 26 dan Buku 27. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi penjumlahan <em>two's complement</em> (Bab 12) dan <em>carry</em>/<em>overflow</em> (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan <em>carry-in</em> $1$ pada kasus $1+1+1$ sehingga menulis <code>10</code> alih-alih <code>11</code>.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan Tak Bertanda dan Makna Carry-Out (C_n)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan keluaran $C_n = 1$ menandakan luapan pada aritmetika tak bertanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah hasil penjumlahan biner tak bertanda $n$-bit muat di dalam lebar register atau meluap.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas maksimum $2^n - 1$; ekuivalensi antara luapan <em>unsigned</em> dan $C_n = 1$; pemanfaatan $C_n$ untuk penjumlahan multi-kata (<em>multi-precision addition</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Carry-out</em> ($C_n$): bit ke-$(n+1)$ yang dihasilkan dari kolom MSB; <em>unsigned overflow</em> terjadi tepat saat $C_n = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek: jumlahkan dua kata $n$-bit; jika $A + B \ge 2^n$, maka $C_n = 1$ dan nilai register terpotong menjadi $(A + B) \bmod 2^n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit tak bertanda, $200 + 100 = 300 > 255$; biner <code>1100 1000</code> + <code>0110 0100</code> menghasilkan <code>0010 1100</code> ($44_{10}$) dengan $C_8 = 1$. Latihan: Uji apakah $145 + 110$ menimbulkan $C_8 = 1$ pada 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan $C_n = 1$ hanya berlaku sebagai indikator luapan untuk bilangan <em>unsigned</em> (lihat Bab 13 untuk <em>signed</em>). Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembedaan tajam antara bendera <code>C</code> dan <code>V</code> pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil terpotong <code>44</code> sebagai nilai benar tanpa memeriksa bendera carry-out.</p>
  </details>
  <details>
  <summary><h3>C. Pengurangan Biner Langsung dengan Metode Borrow</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari aturan pinjam (<em>borrow</em>) antar-kolom pada pengurangan $A - B$ dengan $A \ge B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pengurangan biner langsung menggunakan konsep <em>borrow</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan $0-0=0$, $1-0=1$, $1-1=0$, $0-1=1$ dengan pinjam 1 dari kolom lebih kiri (bernilai 2 di kolom saat ini); keterbatasan saat $A < B$ (membutuhkan representasi bertanda).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Borrow</em> ($B_i$): pinjaman bernilai 2 dari bobot $2^{i+1}$ menuju bobot $2^i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan $A \ge B$ untuk hasil tak negatif; (2) mulai dari LSB; (3) jika $A_i - B_i - \text{borrow} < 0$, tambahkan 2 pada kolom tersebut dan naikkan pinjaman 1 ke kolom kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1010_2 (10) - 0111_2 (7) = 0011_2 (3)$. Latihan: Hitung $1100\ 0100_2 - 0101\ 1010_2$ menggunakan metode <em>borrow</em> dan cek dalam desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Perangkat keras ALU umumnya tidak memakai rangkaian <em>subtractor</em> terpisah melainkan <em>two's complement</em> (Bab 12). Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan praktis mengapa industri beralih ke komplemen dua pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai nilai pinjaman 1 dari kolom kiri sebagai 10 desimal alih-alih 2.</p>
  </details>
  <details>
  <summary><h3>D. Perkalian Biner dengan Pergeseran dan Penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kesederhanaan perkalian biner karena pengali hanya bernilai 0 atau 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan dua bilangan biner tak bertanda 4-bit hingga 6-bit menggunakan metode <em>shift-and-add</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil kali parsial hanya berupa salinan <em>multiplicand</em> tergeser atau nol; lebar maksimum hasil perkalian dua bilangan $n$-bit adalah $2n$ bit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $A$ ($n$-bit) dan $B$ ($m$-bit): $P = A \times B = \sum_{j=0}^{m-1} b_j \cdot (A \ll j)$, dengan lebar maksimum $n+m$ bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) periksa setiap bit pengali $b_j$ dari LSB ke MSB; (2) jika $b_j = 1$, tambahkan $A$ yang digeser kiri $j$ bit ke akumulator; (3) jika $b_j = 0$, lewati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $1011_2 (11) \times 101_2 (5) = 1011 + (101100) = 110111_2 (55)$. Latihan: Hitung $1101_2 \times 1010_2$ dan pastikan lebar hasil tidak melebihi 8 bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus perkalian tak bertanda; algoritma Booth untuk bertanda berada di luar cakupan dasar. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan keterampilan penjumlahan berulang dari Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan nol penahan geser saat melompati bit pengali bernilai <code>0</code>.</p>
  </details>
  <details>
  <summary><h3>E. Pembagian Biner Panjang (Long Division) Tak Bertanda</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah dasar pembagian biner yang menghasilkan hasil bagi ($Q$) dan sisa ($R$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi bilangan biner 8-bit oleh 4-bit secara manual dengan verifikasi $A = B \cdot Q + R$.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas pembagian Euclidean; syarat $0 \le R < B$; larangan pembagian dengan nol ($B = 0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Dividend</em> ($A$), <em>divisor</em> ($B > 0$), <em>quotient</em> ($Q$), dan <em>remainder</em> ($R$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ambil bit MSB <em>dividend</em> secukupnya; (2) jika sisa parsial $\ge B$, tulis bit hasil bagi <code>1</code> dan kurangkan $B$, jika tidak tulis <code>0</code>; (3) turunkan bit berikutnya dan ulangi hingga semua bit habis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $11010_2 (26) \div 101_2 (5)$ menghasilkan $Q = 101_2 (5)$ dan $R = 1_2 (1)$. Cek: $5\times 5 + 1 = 26$. Latihan: Hitung hasil bagi dan sisa dari $101101_2 \div 110_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pembagian bilangan bulat tak bertanda. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup operasi aritmetika biner tak bertanda sebelum referensi IC pada subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan bit <code>0</code> pada hasil bagi saat sisa parsial masih lebih kecil daripada pembagi.</p>
  </details>
  <details>
  <summary><h3>F. Studi Lembar Data IC Penjumlah 4-Bit Texas Instruments SN74LS283</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori aritmetika biner tak bertanda ke parameter nyata perangkat keras TTL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca fungsi pin, persamaan bobot, dan parameter tunda propagasi pada IC SN74LS283.</p>
  <h4>Poin bahasan</h4>
  <p>Dua operan 4-bit (<code>A1..A4</code>, <code>B1..B4</code>), <em>carry-in</em> (<code>C0</code>), keluaran jumlah (<code>Σ1..Σ4</code>) dan <em>carry-out</em> (<code>C4</code>); spesifikasi $V_{CC} = 4{,}75$ hingga $5{,}25\text{ V}$; tunda tipikal <code>C0</code> ke <code>C4</code> sekitar 11 ns (maks 17 ns) pada $C_L = 15\text{ pF}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan fungsional SN74LS283: $C_0 + (A_1+B_1) + 2(A_2+B_2) + 4(A_3+B_3) + 8(A_4+B_4) = \Sigma_1 + 2\Sigma_2 + 4\Sigma_3 + 8\Sigma_4 + 16C_4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kaskade 8-bit: hubungkan keluaran <code>C4</code> dari chip pertama (nibble rendah) langsung ke masukan <code>C0</code> chip kedua (nibble tinggi); tetapkan <code>C0</code> chip pertama ke GND (<code>0</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Masukan aktif-tinggi <code>A = 1010</code> (10), <code>B = 1001</code> (9), <code>C0 = 0</code> menghasilkan <code>C4 = 1</code>, <code>Σ = 0011</code> (total $16 + 3 = 19$). Latihan: Hitung tunda maksimum jalur <em>carry</em> saat dua IC SN74LS283 dikaskade menjadi penjumlah 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau perilaku fungsional dan parameter waktu dasar sesuai lembar data TI (1988). Sumber: Texas Instruments SN74LS283 Datasheet (1988).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali saat merancang rangkaian koreksi penjumlahan BCD pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pin <code>C0</code> mengambang (<em>floating</em>) pada TTL yang cenderung terbaca sebagai logika <code>1</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Representasi Bilangan Bertanda: Sign-Magnitude dan One's Complement</h2></summary>
<p><strong>Catatan:</strong> Mengkaji dua skema awal representasi bilangan negatif biner beserta keterbatasannya sebelum beralih ke two's complement.</p>
  <details>
  <summary><h3>A. Format Sign-Magnitude dan Alokasi Bit Tanda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan MSB sebagai bit tanda dan $(n-1)$ bit sisanya sebagai magnitudo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bilangan bulat bertanda dalam format <em>sign-magnitude</em> $n$-bit ke desimal dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi MSB <code>0</code> untuk positif dan <code>1</code> untuk negatif; simetri rentang $[-(2^{n-1}-1), +(2^{n-1}-1)]$; munculnya dua representasi nol (<code>+0</code> dan <code>-0</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai <em>sign-magnitude</em>: $V = (-1)^{b_{n-1}} \sum_{i=0}^{n-2} b_i 2^i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengodean $n$-bit: (1) tulis magnitudo $|x|$ dalam $(n-1)$ bit; (2) letakkan <code>0</code> di MSB jika $x \ge 0$ atau <code>1</code> jika $x < 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit <em>sign-magnitude</em>, $+25 = 0001\ 1001_2$ dan $-25 = 1001\ 1001_2$; <code>+0</code> = <code>0000 0000</code> dan <code>-0</code> = <code>1000 0000</code>. Latihan: Nyatakan $-92_{10}$ dan $+92_{10}$ dalam 8-bit <em>sign-magnitude</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak umum dipakai di ALU integer modern karena kerumitan rangkaian pembanding tanda. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung bagi <em>one's complement</em> dan <em>two's complement</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>-25</code> di <em>sign-magnitude</em> cukup diperoleh dengan membalik semua bit dari <code>+25</code>.</p>
  </details>
  <details>
  <summary><h3>B. Definisi One's Complement (Komplemen Satu / Diminished Radix Complement)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan representasi bilangan negatif dengan membalik setiap bit bilangan positifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>one's complement</em> $n$-bit dan menentukan rentang nilainya.</p>
  <h4>Poin bahasan</h4>
  <p>Inversi bitwise (NOT) pada seluruh $n$ bit; rumus matematis $(2^n - 1) - x$; keberadaan dua representasi nol (<code>00000000</code> dan <code>11111111</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>One's complement</em> dari $x$ pada $n$ bit: $\overline{x} = (2^n - 1) - x$. Rentang simetris: $[-(2^{n-1}-1), +(2^{n-1}-1)]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tulis bilangan positif dalam $n$ bit penuh (termasuk MSB <code>0</code>); (2) balik setiap <code>0</code> menjadi <code>1</code> dan setiap <code>1</code> menjadi <code>0</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, $+45 = 0010\ 1101_2$, sehingga $-45$ dalam <em>one's complement</em> adalah $1101\ 0010_2$. Cek rumus: $255 - 45 = 210_{10} = 1101\ 0010_2$. Latihan: Hitung representasi $-18_{10}$ dan $-0_{10}$ dalam 8-bit <em>one's complement</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Jarang dipakai sebagai format ALU utama saat ini, tetapi prinsipnya tetap hidup pada <em>checksum</em> IP/TCP (RFC 1071). Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan langkah perantara langsung menuju <em>two's complement</em> (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik bit tanpa memperluas panjang bit terlebih dahulu sehingga bit tanda <code>0</code> hilang.</p>
  </details>
  <details>
  <summary><h3>C. Aritmetika One's Complement dan Aturan End-Around Carry</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara melakukan penjumlahan dan pengurangan pada sistem komplemen satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan bilangan bertanda <em>one's complement</em> termasuk menangani <em>end-around carry</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa <em>carry-out</em> MSB harus ditambahkan kembali ke LSB; penanganan kasus jumlah sama dengan nol negatif (<code>1111...1</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>End-around carry</em>: penambahan $C_n$ ke posisi bit $0$ (LSB) pada hasil antara penjumlahan <em>one's complement</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ubah bilangan negatif ke <em>one's complement</em>; (2) jumlahkan kedua kata $n$-bit; (3) jika $C_n = 1$, tambahkan <code>1</code> ke LSB hasil tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, $+12$ (<code>0000 1100</code>) + $(-7)$ (<code>1111 1000</code>) = <code>0000 0100</code> dengan $C_8 = 1$; tambahkan <em>end-around carry</em> <code>1</code> menjadi <code>0000 0101</code> ($+5$). Latihan: Hitung $+20 + (-20)$ dan $+15 + (-25)$ dalam 8-bit <em>one's complement</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila tidak terjadi <em>overflow</em> melampaui rentang $[-127, +127]$ pada 8-bit. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan eliminasi <em>end-around carry</em> oleh <em>two's complement</em> pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang <em>carry-out</em> $C_8 = 1$ seperti pada <em>two's complement</em> sehingga hasil meleset 1.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Nol Ganda (Dual Zero) pada Perangkat Keras</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konsekuensi uji kesamaan nol dan perbandingan magnitudo akibat <code>+0</code> dan <code>-0</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dua kerugian perangkat keras utama dari representasi nol ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Perangkat keras pembanding harus mengenali <code>00000000 == 11111111</code> sebagai kondisi nol; berkurangnya satu kombinasi bilangan unik dibanding <em>two's complement</em>; kebutuhan normalisasi hasil pengurangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nol positif (<code>+0</code>): seluruh bit <code>0</code>; nol negatif (<code>-0</code>): <code>100...0</code> (<em>sign-magnitude</em>) atau <code>111...1</code> (<em>one's complement</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit perbandingan: hitung jumlah pola bit unik ($2^n$) dikurangi jumlah kode nol (1 atau 2) untuk mendapatkan jumlah nilai bilangan berbeda yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, <em>sign-magnitude</em> dan <em>one's complement</em> hanya mewakili $255$ nilai unik ($-127$ sampai $+127$), sedangkan <em>two's complement</em> mewakili $256$ nilai unik ($-128$ sampai $+127$). Latihan: Tentukan jumlah nilai unik untuk format 4-bit pada ketiga representasi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat aritmetika integer, bukan nol bertanda pada IEEE 754. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi utama adopsi <em>two's complement</em> di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan uji <code>x == 0</code> hanya memeriksa apakah seluruh bit bernilai nol pada format <em>one's complement</em>.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Ringkas Tiga Skema Bilangan Bertanda</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan matriks evaluasi sebelum fokus penuh ke <em>two's complement</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan <em>sign-magnitude</em>, <em>one's complement</em>, dan <em>two's complement</em> berdasarkan rentang, kode nol, dan kompleksitas ALU.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi kode <code>-1</code>, <code>-0</code>, nilai minimum, nilai maksimum, dan keberadaan <em>end-around carry</em>; alasan historis dominasi <em>two's complement</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria evaluasi: rentang, keunikan nol, bobot MSB, dan kesederhanaan penjumlah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi: gunakan <em>sign-magnitude</em> hanya bila keluaran terhubung langsung ke penampil tanda-magnitudo; gunakan <em>one's complement</em> untuk kompatibilitas <em>checksum</em> tertentu; gunakan <em>two's complement</em> untuk semua komputasi ALU umum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4-bit, nilai <code>-1</code> ditulis <code>1001</code> (<em>sign-magnitude</em>), <code>1110</code> (<em>one's complement</em>), dan <code>1111</code> (<em>two's complement</em>). Latihan: Buat tabel kode 4-bit untuk nilai <code>-7</code>, <code>-1</code>, <code>0</code>, dan <code>+7</code> pada ketiga format.</p>
  <h4>Batas Cakupan</h4>
  <p>Membandingkan format panjang tetap $n$-bit. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca langsung ke Bab 11 (Two's Complement).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kode <code>-1</code> (<code>1111</code>) milik <em>two's complement</em> dengan <code>1110</code> milik <em>one's complement</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Two's Complement: Definisi, Rentang, dan Ekstensi Tanda</h2></summary>
<p><strong>Catatan:</strong> Menguasai representasi bilangan bulat bertanda standar industri komputer dan mikrokontroler modern.</p>
  <details>
  <summary><h3>A. Definisi Matematis dan Bobot Negatif pada MSB</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat unik <em>two's complement</em> di mana MSB memiliki bobot $-2^{n-1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai desimal dari sembarang pola <em>two's complement</em> $n$-bit secara langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot MSB $-2^{n-1}$ dan bobot positif $2^i$ untuk $i < n-1$; kesatuan representasi nol (<code>000...0</code>); representasi <code>-1</code> selalu berupa seluruh bit <code>1</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai <em>two's complement</em>: $V = -b_{n-1} \cdot 2^{n-1} + \sum_{i=0}^{n-2} b_i \cdot 2^i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur baca langsung: beri bobot $-2^{n-1}$ pada bit paling kiri (MSB) dan bobot positif biasa pada bit sisanya, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit <em>two's complement</em>, <code>1110 1101</code> bernilai $-128 + 64 + 32 + 8 + 4 + 1 = -19_{10}$. Latihan: Hitung nilai desimal dari <code>1011 0100</code> dan <code>1111 1010</code> sebagai bilangan 8-bit <em>two's complement</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Harus selalu menyebutkan lebar bit $n$ karena posisi MSB bergantung pada $n$. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10 menuju aritmetika pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan bobot $-128$ pada pola 8-bit yang seharusnya dibaca sebagai <em>unsigned</em> ($237_{10}$).</p>
  </details>
  <details>
  <summary><h3>B. Dua Metode Pembentukan Negasi (-x) Two's Complement</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metode 'balik bit + 1' dan metode pintas 'salin dari kanan sampai 1 pertama'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menegasi sembarang bilangan <em>two's complement</em> dengan dua metode berbeda dan memeriksa konsistensinya.</p>
  <h4>Poin bahasan</h4>
  <p>Metode A: <em>one's complement</em> ditambah 1 (<code>~x + 1</code>); Metode B: salin bit dari LSB sampai ketemu bit <code>1</code> pertama (inklusif), lalu balik seluruh bit sisanya di kiri; definisi $2^n - x$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi <em>two's complement</em>: $-x \equiv (2^n - x) \bmod 2^n = \overline{x} + 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pintas kanan-ke-kiri: (1) bergerak dari LSB ke kiri sambil menyalin semua <code>0</code> hingga bit <code>1</code> pertama ikut disalin; (2) inversi semua bit di sebelah kirinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $+44 = 0010\ 1100_2$: salin <code>100</code> dari kanan, lalu balik <code>00101</code> menjadi <code>11010</code>, hasil $-44 = 1101\ 0100_2$. Cek Metode A: <code>1101 0011</code> + <code>1</code> = <code>1101 0100</code>. Latihan: Cari representasi $-76_{10}$ dan $-120_{10}$ dalam 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan kasus tepi $-2^{n-1}$ (lihat Bab 11.C). Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah inti pengurangan pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan <code>1</code> ke bit paling kiri (MSB) alih-alih ke LSB saat memakai metode <code>~x + 1</code>.</p>
  </details>
  <details>
  <summary><h3>C. Asimetri Rentang [-2^(n-1), 2^(n-1)-1] dan Kasus Khusus Nilai Minimum</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa tidak ada pasangan positif bagi <code>-128</code> (8-bit) atau <code>-32.768</code> (16-bit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rentang eksak <em>two's complement</em> 8/16/32-bit dan menjelaskan perilaku negasi nilai minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang 8-bit <code>[-128, +127]</code>, 16-bit <code>[-32.768, +32.767]</code>, 32-bit <code>[-2.147.483.648, +2.147.483.647]</code>; mengapa <code>~(-128) + 1</code> kembali menghasilkan <code>-128</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai minimum: $T_{\min} = -2^{n-1}$ (<code>100...0</code>); nilai maksimum: $T_{\max} = 2^{n-1} - 1$ (<code>011...1</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek negasi: sebelum menghitung <code>-x</code> pada kata $n$-bit, pastikan $x \ne -2^{n-1}$; jika $x = -2^{n-1}$, hasilnya akan meluap (<em>overflow</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, $-128 = 1000\ 0000_2$. Jika dibalik bitnya menjadi <code>0111 1111</code> lalu ditambah <code>1</code>, hasilnya kembali <code>1000 0000</code> ($-128$). Latihan: Hitung rentang eksak dan kode hex $T_{\min}$ serta $T_{\max}$ untuk 12-bit <em>two's complement</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan sifat fundamental aritmetika modulo $2^n$. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sumber kasus uji penting bagi deteksi <em>overflow</em> pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi <code>abs(-128)</code> pada tipe <code>int8_t</code> pasti mengembalikan <code>+128</code>.</p>
  </details>
  <details>
  <summary><h3>D. Ekstensi Tanda (Sign Extension) vs Ekstensi Nol (Zero Extension)</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari cara memperlebar kata data dari $n$ bit ke $m$ bit ($m > n$) tanpa mengubah nilai numeriknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperluas bilangan <em>signed</em> 8-bit ke 16-bit dan membedakannya dari perluasan <em>unsigned</em>.</p>
  <h4>Poin bahasan</h4>
  <p><em>Sign extension</em> menggandakan MSB ke seluruh bit baru di kiri; <em>zero extension</em> mengisi seluruh bit baru di kiri dengan <code>0</code>; contoh pada instruksi pemuatan byte memori (<code>lb</code> vs <code>lbu</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika MSB asal $b_{n-1} = 1$, pengisian <code>1</code> menambahkan $\sum_{i=n}^{m-1} 2^i = 2^m - 2^n$, sehingga bobot negatif baru tepat mengompensasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ekstensi $n \to m$ bit: (1) untuk <em>unsigned</em>, tambahkan $(m-n)$ buah <code>0</code> di kiri; (2) untuk <em>signed</em>, salin nilai MSB $b_{n-1}$ sebanyak $(m-n)$ kali di kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Byte <code>0xF6</code> ($-10$ sebagai <em>signed</em>) diperluas ke 16-bit menjadi <code>0xFFF6</code> (tetap $-10$); jika diperluas dengan <em>zero extension</em> menjadi <code>0x00F6</code> ($+246$). Latihan: Perluas nilai <code>0x8A</code> dan <code>0x5C</code> dari 8-bit ke 16-bit dengan <em>sign extension</em> dan <em>zero extension</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah urutan byte <em>endianness</em> di memori (lihat Bab 3.D). Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Diperlukan sebelum menjumlahkan dua operan dengan lebar bit berbeda di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>zero extension</em> pada bilangan negatif sehingga nilainya berubah menjadi bilangan positif besar.</p>
  </details>
  <details>
  <summary><h3>E. Pemotongan Lebar Bit (Truncation) dan Syarat Pelestarian Nilai</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan penyempitan dari $m$ bit menjadi $n$ bit ($n < m$) tetap mempertahankan nilai asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah suatu kata 16-bit <em>two's complement</em> dapat dipotong menjadi 8-bit tanpa kehilangan makna.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat aman <em>signed truncation</em>: seluruh bit teratas dari bit $(m-1)$ hingga bit $(n-1)$ harus seragam (semua <code>0</code> atau semua <code>1</code>); jika berbeda, terjadi kehilangan data.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang aman pemotongan <em>signed</em> ke $n$ bit: $-2^{n-1} \le x \le 2^{n-1} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: periksa $(m-n+1)$ bit paling kiri; bila semuanya sama (<code>00...0</code> atau <code>11...1</code>), pemotongan ke $n$ bit mempertahankan nilai numerik tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>0xFFFB</code> ($-5$ pada 16-bit) dipotong ke 8-bit menjadi <code>0xFB</code> (tetap $-5$, aman karena 9 bit teratas semuanya <code>1</code>). Sebaliknya <code>0xFF70</code> ($-144$) dipotong ke <code>0x70</code> ($+112$, rusak). Latihan: Uji apakah <code>0xFF80</code> dan <code>0x0080</code> aman dipotong menjadi 8-bit <em>signed</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kehilangan bit tinggi integer; tidak membahas <em>saturation clamping</em> lanjutan. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman <em>sign extension</em> pada Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa byte atas (<code>0xFF</code>) tanpa memeriksa MSB byte bawah (<code>bit 7</code>) sehingga <code>0xFF70</code> keliru dianggap aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aritmetika Two's Complement dan Konversi Pengurangan menjadi Penjumlahan</h2></summary>
<p><strong>Catatan:</strong> Memperlihatkan bagaimana satu rangkaian penjumlah biner dapat menangani penjumlahan dan pengurangan bilangan bertanda.</p>
  <details>
  <summary><h3>A. Aturan Penjumlahan Two's Complement dan Pengabaian Carry-Out</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa penjumlahan dua bilangan bertanda memakai aturan bit identik dengan penjumlahan tak bertanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan pasangan bilangan (+,+), (+,-), (-,+), dan (-,-) dalam <em>two's complement</em> 8-bit.</p>
  <h4>Poin bahasan</h4>
  <p>Pengabaian $C_n$ (tidak ada <em>end-around carry</em>); konvergensi otomatis pada aritmetika modulo $2^n$; verifikasi hasil dalam desimal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil register: $S = (A + B) \bmod 2^n$, dengan $C_n$ diabaikan untuk nilai bertanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan kedua operan bertanda memiliki lebar bit sama; (2) jumlahkan bit demi bit mulai LSB; (3) buang <em>carry-out</em> $C_n$ (namun simpan untuk uji luapan pada Bab 13).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, $+25$ (<code>0001 1001</code>) + $(-37)$ (<code>1101 1011</code>) = <code>1111 0100</code> ($-12_{10}$, $C_8 = 0$). Latihan: Hitung $(-19) + (+30)$ dan $(-15) + (-27)$ dalam 8-bit <em>two's complement</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Valid selama hasil matematis berada dalam rentang $[-2^{n-1}, 2^{n-1}-1]$. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan representasi Bab 11 dan mendahului analisis luapan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan <em>end-around carry</em> seperti pada <em>one's complement</em> sehingga hasil selalu meleset +1.</p>
  </details>
  <details>
  <summary><h3>B. Pengurangan sebagai Penjumlahan Negasi: A - B = A + (~B) + 1</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan mekanisme <em>adder-subtractor</em> terpadu yang menjadi standar ALU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah operasi pengurangan $A - B$ menjadi penjumlahan dengan <em>carry-in</em> awal $C_0 = 1$.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan gerbang kontrol untuk membalik bit $B$ (secara fungsional <code>~B</code>) dan menetapkan $C_0 = 1$; efisiensi perangkat keras tanpa rangkaian pengurang terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: $A - B \equiv A + (-B) \equiv A + \overline{B} + 1 \pmod{2^n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bentuk inversi bitwise $\overline{B}$; (2) jumlahkan $A + \overline{B}$ dengan $C_0 = 1$; (3) baca $n$ bit terbawah sebagai hasil bertanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, $18 - 30$: $A = 0001\ 0010$, $B = 0001\ 1110$, $\overline{B} = 1110\ 0001$. Hitung $A + \overline{B} + 1 = 1111\ 0100_2 = -12_{10}$. Latihan: Hitung $45 - 62$ dan $(-14) - (-25)$ dalam 8-bit dengan metode ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema gerbang XOR pengendali penuh pada tingkat IC dibahas pada Buku 26/27. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kesatuan operasional penjumlahan dan pengurangan pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan <code>1</code> (set $C_0 = 1$) setelah membalik bit $B$ sehingga hasil menjadi kurang 1.</p>
  </details>
  <details>
  <summary><h3>C. Perkalian Bilangan Bertanda dengan Ekstensi Tanda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa perkalian bertanda langsung tidak boleh mengabaikan bit tanda dan cara melakukannya dengan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan dua bilangan <em>two's complement</em> kecil menggunakan konversi magnitudo-tanda atau ekstensi tanda.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan pola bit <code>1111</code> ($-1$ signed vs $15$ unsigned); metode konversi magnitudo: hitung tanda akhir (<code>s1 XOR s2</code>), kalikan magnitudo, lalu terapkan tanda; verifikasi lebar $2n$ bit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $A, B$ bertanda $n$-bit, hasil eksak selalu muat dalam $2n$ bit (termasuk kasus ekstrem $(-2^{n-1}) \times (-2^{n-1}) = +2^{2n-2}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aman: (1) catat tanda masing-masing operan; (2) ubah operan negatif menjadi positif (cek kasus $T_{\min}$); (3) kalikan secara tak bertanda; (4) negasikan hasil jika tanda operan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4-bit, $(-3) \times (+5)$: magnitudo $3 \times 5 = 15 = 0000\ 1111_2$ (8-bit); tanda berbeda sehingga dinegasikan menjadi <code>1111 0001_2</code> ($-15_{10}$). Latihan: Hitung $(-6) \times (-7)$ dalam hasil 8-bit <em>two's complement</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma Booth <em>radix-2/radix-4</em> berada di luar cakupan pengantar Buku 25. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan perkalian tak bertanda pada Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan pola 4-bit <code>1101</code> ($-3$) dengan <code>0101</code> ($+5$) tanpa ekstensi tanda dan mendapat <code>0100 0001</code> ($+65$).</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Aritmetika Kanan (Arithmetic Shift Right) vs Logika Kanan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan geser kanan yang mempertahankan tanda (<code>ASR</code>) dari geser kanan yang menyisipkan nol (<code>LSR</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi hasil pembagian dengan $2^k$ menggunakan <em>arithmetic shift right</em> serta memahami pembulatannya.</p>
  <h4>Poin bahasan</h4>
  <p>Perilaku penyisipan MSB pada <code>ASR</code> vs penyisipan <code>0</code> pada <code>LSR</code>; mengapa <code>ASR</code> pada bilangan negatif membulatkan ke arah $-\infty$ (bukan ke nol).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $x$ <em>two's complement</em>: $\text{ASR}(x, k) = \lfloor x / 2^k \rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: geser seluruh bit ke kanan $k$ posisi, buang $k$ bit LSB, dan isi $k$ posisi MSB baru dengan salinan MSB semula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, $-5 = 1111\ 1011_2$. <code>ASR(-5, 1)</code> menghasilkan <code>1111 1101_2</code> ($-3$, yaitu $\lfloor -2{,}5 \rfloor$ bukan $-2$). Sebaliknya <code>LSR</code> menghasilkan <code>0111 1101_2</code> ($+125$). Latihan: Hitung <code>ASR(-13, 2)</code> dan <code>ASR(+13, 2)</code> pada 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas instruksi rotasi bit melingkar (<em>rotate</em>). Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan <em>sign extension</em> pada Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>-5 >> 1</code> dengan <em>arithmetic shift</em> selalu memberi <code>-2</code> seperti pembagian integer C.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kasus Uji Penjumlahan dan Pengurangan 8-Bit</h3></summary>
  <p><strong>Catatan:</strong> Memberikan rangkaian kasus uji sistematis yang mencakup nol, batas rentang, dan pasangan berlawanan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun set uji terukur untuk memverifikasi implementasi aritmetika <em>two's complement</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus uji minimum: <code>0 + 0</code>, <code>1 + (-1)</code>, <code>127 + 0</code>, <code>-128 + 0</code>, <code>127 + 1</code> (overflow), <code>-128 - 1</code> (overflow), <code>(-128) + (+127)</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas uji batas (<em>boundary testing</em>): menguji titik tepat di batas $T_{\min}$, $T_{\max}$, dan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: hitung nilai desimal ekspektasi, terjemahkan ke hex/biner 8-bit, bandingkan bit hasil, lalu catat $C_8$ dan $C_7$ untuk dipakai pada Bab 13.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(-128) + (+127) = 1000\ 0000 + 0111\ 1111 = 1111\ 1111_2$ ($-1$, aman tanpa luapan). Latihan: Lengkapi tabel hasil 8-bit untuk <code>127 + 1</code> dan <code>-128 + (-1)</code> beserta nilai $C_8$ dan $C_7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji level aritmetika integer 8-bit. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju analisis bendera <code>C</code> dan <code>V</code> pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji pasangan angka kecil (seperti <code>3 + 4</code>) sehingga cacat di sekitar batas <code>-128</code> dan <code>+127</code> tidak pernah terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Deteksi Overflow dan Carry pada Aritmetika Bertanda dan Tak Bertanda</h2></summary>
<p><strong>Catatan:</strong> Memisahkan secara tegas konsep Carry (C) untuk unsigned dan Overflow (V) untuk signed beserta seluruh rumus deteksinya.</p>
  <details>
  <summary><h3>A. Perbedaan Mendasar antara Carry (C) dan Signed Overflow (V)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan kebingungan paling umum dalam pemrograman dan elektronika digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dan memberi contoh kasus ketika <code>C=1, V=0</code> serta <code>C=0, V=1</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Arti <code>C</code> (keluarnya bit dari lebar register $n$ bit / <em>unsigned overflow</em>); arti <code>V</code> (rusaknya tanda hasil pada <em>signed arithmetic</em>); empat kombinasi (<code>C, V</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>C</code>: <em>carry-out</em> MSB ($C_n$); <code>V</code>: <em>signed overflow</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemisahan: perlakukan pola bit yang sama secara paralel; periksa <code>C</code> bila interpretasinya <em>unsigned</em>, dan periksa <code>V</code> bila interpretasinya <em>signed</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>0111 1111</code> ($+127$) + <code>0000 0001</code> ($+1$) = <code>1000 0000</code> ($128$ unsigned, $-128$ signed). Di sini <code>C = 0</code> (aman secara <em>unsigned</em>), namun <code>V = 1</code> (luapan secara <em>signed</em>). Latihan: Cari pasangan byte yang menghasilkan <code>C = 1</code> dan <code>V = 0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ALU integer $n$-bit; bendera <code>Z</code> (Zero) dan <code>N</code> (Negative) disinggung seperlunya. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan terbuka dari Bab 9.B dan Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetarakan bendera <code>C</code> dengan luapan bilangan bertanda pada kode mikrokontroler.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Tanda untuk Deteksi Signed Overflow pada Penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi logika paling intuitif untuk mendeteksi luapan bilangan bertanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan terjadinya <em>signed overflow</em> hanya dengan membandingkan tanda $A$, $B$, dan hasil $S$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa penjumlahan dua bilangan berlawanan tanda tidak pernah mengalami <em>overflow</em>; kondisi <code>pos + pos = neg</code> dan <code>neg + neg = pos</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan bendera <em>overflow</em> berbasis tanda MSB: $V = (\overline{A_{n-1}} \land \overline{B_{n-1}} \land S_{n-1}) \lor (A_{n-1} \land B_{n-1} \land \overline{S_{n-1}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) jika $A_{n-1} \ne B_{n-1}$, langsung simpulkan $V = 0$; (2) jika $A_{n-1} = B_{n-1}$ tetapi $S_{n-1} \ne A_{n-1}$, simpulkan $V = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, $(-100) + (-50)$: <code>1001 1100</code> + <code>1100 1110</code> = <code>0110 1010</code> ($+106$). Tanda <code>neg + neg = pos</code>, maka $V = 1$. Latihan: Uji apakah <code>(+80) + (+50)</code> dan <code>(-100) + (+80)</code> menyebabkan $V = 1$ pada 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk operasi penjumlahan $A + B$; untuk pengurangan perhatikan tanda $-B$ (lihat Bab 13.D). Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Ekuivalen dengan metode XOR carry pada Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan <code>(-50) + (+10) = -40</code> bisa mengalami <em>overflow</em> karena kedua operan berbeda tanda.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Carry Masuk dan Keluar MSB: V = C_n XOR C_(n-1)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan rumus satu gerbang yang dipakai langsung di dalam perangkat keras ALU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menghitung $V = C_n \oplus C_{n-1}$ pada penjumlahan biner $n$-bit.</p>
  <h4>Poin bahasan</h4>
  <p>Arti $C_{n-1}$ (carry masuk ke MSB) dan $C_n$ (carry keluar dari MSB); ekuivalensi penuh dengan persamaan tiga suku pada Bab 13.B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus perangkat keras ALU: $V = C_n \oplus C_{n-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: saat menjumlahkan kolom MSB (indeks $n-1$), catat carry yang masuk ke kolom tersebut ($C_{n-1}$) dan carry yang keluar ($C_n$). Jika keduanya berbeda ($0,1$ atau $1,0$), maka $V = 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>0100 0000</code> ($+64$) + <code>0100 0000</code> ($+64$) = <code>1000 0000</code> ($-128$): carry masuk ke bit 7 adalah $C_7 = 1$, sedangkan carry keluar adalah $C_8 = 0$, maka $V = 0 \oplus 1 = 1$. Latihan: Hitung $C_7$, $C_8$, dan $V$ untuk <code>(-128) + (-1)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membutuhkan akses ke carry internal $C_{n-1}$ (tersedia di ALU, tidak selalu tampak dari luar chip tunggal seperti SN74LS283). Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 13.B dengan perspektif implementasi perangkat keras.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara <code>C_n</code> dan <code>C_0</code> saat menghitung XOR untuk bendera overflow.</p>
  </details>
  <details>
  <summary><h3>D. Deteksi Overflow pada Pengurangan Bertanda dan Taktik Perluasan Bit</h3></summary>
  <p><strong>Catatan:</strong> Menangani kondisi <code>A - B</code> (termasuk kasus <code>x - (-128)</code>) dan pencegahan melalui <em>widening</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi <em>overflow</em> pada pengurangan <em>two's complement</em> tanpa terjebak oleh tanda operan asli.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi <code>pos - neg = neg</code> dan <code>neg - pos = pos</code>; ekuivalensi dengan penjumlahan <code>A + (~B) + 1</code>; taktik pencegahan dengan menaikkan lebar kata dari $n$-bit ke $2n$-bit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tanda pengurangan: $V_{\text{sub}} = 1$ jika $A_{n-1} \ne B_{n-1}$ dan $S_{n-1} \ne A_{n-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencegahan: sebelum menjumlahkan/mengurangkan dua operan 8-bit yang rawan meluap, lakukan <em>sign extension</em> ke 16-bit terlebih dahulu sehingga seluruh rentang <code>[-256, +255]</code> aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 8-bit, <code>(+10) - (-120) = +130 > 127</code>. Secara biner: <code>0000 1010</code> + <code>0111 1000</code> = <code>1000 0010</code> ($-126$, <code>pos - neg = neg</code>), sehingga $V = 1$. Latihan: Uji apakah <code>(-120) - (+15)</code> menimbulkan <em>overflow</em> pada 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan <em>saturating arithmetic</em> tidak diuraikan mendalam di sini. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke <em>sign extension</em> pada Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus penjumlahan langsung pada tanda $A$ dan $B$ asli saat melakukan pengurangan $A - B$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Diagnosis Status Bendera (N, Z, C, V) pada 8-Bit</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan keempat bendera status ALU klasik pada satu tabel latihan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi status bendera <code>N</code>, <code>Z</code>, <code>C</code>, dan <code>V</code> untuk sembarang operasi penjumlahan atau pengurangan 8-bit.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <code>N = S[7]</code> (hasil negatif), <code>Z = (S == 0)</code>, <code>C = C_8</code>, dan <code>V = C_8 XOR C_7</code>; contoh pengoperasian flag pada cabang kondisional tingkat bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat bendera utama: <em>Negative</em> (<code>N</code>), <em>Zero</em> (<code>Z</code>), <em>Carry</em> (<code>C</code>), dan <em>Overflow</em> (<code>V</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung hasil 8-bit $S$ dan carry $C_7, C_8$; (2) tetapkan <code>N</code> dari MSB hasil; (3) tetapkan <code>Z = 1</code> jika semua 8 bit nol; (4) catat <code>C</code> dan <code>V</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>0xFF + 0x01 = 0x00</code> menghasilkan <code>N=0, Z=1, C=1, V=0</code> (nol dalam <em>signed</em> <code>-1 + 1 = 0</code>, meluap dalam <em>unsigned</em> <code>255 + 1 = 256</code>). Latihan: Tentukan <code>(N, Z, C, V)</code> untuk <code>0x7F + 0x01</code> dan <code>0x80 + 0x80</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan definisi bendera generik ALU (konvensi <code>borrow</code> pada pengurangan berbeda antar-arsitektur ARM vs x86). Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok aritmetika biner sebelum memasuki aritmetika heksadesimal pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <code>Z = 1</code> tidak mungkin terjadi bersamaan dengan <code>C = 1</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aritmetika Heksadesimal untuk Analisis Alamat, Offset, dan Dump Data</h2></summary>
<p><strong>Catatan:</strong> Melatih perhitungan penjumlahan, pengurangan, dan selisih alamat langsung dalam basis 16 tanpa konversi berulang ke desimal.</p>
  <details>
  <summary><h3>A. Penjumlahan Heksadesimal Langsung dan Carry Basis 16</h3></summary>
  <p><strong>Catatan:</strong> Melakukan penjumlahan kolom demi kolom dalam basis 16 dengan ambang <em>carry</em> tepat 16 (<code>0x10</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan dua bilangan heksadesimal 4-digit hingga 8-digit secara langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan: jika jumlah digit kolom $s \ge 16$, tulis $(s - 16)$ dan teruskan <em>carry</em> <code>1</code> ke kolom kiri; teknik cepat pengurangan 16 tanpa konversi penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kolom ke-$i$: $S_i = (A_i + B_i + C_i) \bmod 16$, $C_{i+1} = \lfloor (A_i + B_i + C_i)/16 \rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) sejajarkan digit dari kanan; (2) ubah huruf <code>A</code>–<code>F</code> secara mental ke 10–15; (3) jika jumlah $\ge 16$, kurangi 16 dan teruskan <code>1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>0x3A7 + 0x2B9</code>: kolom 0 ($7+9=16 \to$ <code>0</code> c<code>1</code>); kolom 1 ($10+11+1=22 \to$ <code>6</code> c<code>1</code>); kolom 2 ($3+2+1=6$). Hasil: <code>0x660</code>. Latihan: Hitung <code>0x1F8C + 0x0A77</code> secara langsung dalam hex.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus aritmetika heksadesimal tak bertanda. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan penguasaan simbol Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan carry ketika jumlah mencapai 10 (<code>0xA</code>) alih-alih 16 (<code>0x10</code>).</p>
  </details>
  <details>
  <summary><h3>B. Pengurangan Heksadesimal dan Aturan Pinjam (Borrow) 16</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih alamat dan ukuran blok memori langsung di basis 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangkan dua alamat heksadesimal untuk mendapatkan panjang offset yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan pinjam: satu unit <em>borrow</em> dari kolom kiri bernilai <code>16</code> (<code>0x10</code>); kasus pinjam berantai melewati digit <code>0</code> (menjadi <code>F</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $A_i - B_i - \text{borrow} < 0$, tambahkan $16$ pada kolom $i$ dan naikkan borrow kolom kiri sebesar 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan alamat akhir $\ge$ alamat awal; (2) kurangi kolom demi kolom dari kanan; (3) saat meminjam dari digit <code>0</code>, ubah <code>0</code> menjadi <code>F</code> (15) dan lanjutkan pinjam ke kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>0x4020 - 0x1A50</code>: kolom 0 (<code>0</code>); kolom 1 ($2-5$, pinjam 16 $\to 18-5=13=$<code>D</code>); kolom 2 (pinjam dari <code>4</code> membuat <code>0</code> jadi <code>F</code>, $15-10=5$); kolom 3 ($3-1=2$). Hasil: <code>0x25D0</code>. Latihan: Hitung <code>0x8000 - 0x3C48</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan untuk rentang alamat tak bertanda. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan perhitungan ukuran blok pada Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai nilai satu pinjaman (<em>borrow</em>) hex sebagai 10 alih-alih 16.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Ukuran Blok Memori Inklusif dan Offset Relatif</h3></summary>
  <p><strong>Catatan:</strong> Menangani perbedaan penting antara rumus selisih eksklusif dan inklusif pada peta memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran blok memori dalam byte serta KiB dari alamat awal dan alamat akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus inklusif <code>(End - Start) + 1</code>; contoh rentang 1 KiB (<code>0x0000</code> sampai <code>0x03FF</code>); menghitung alamat akhir dari <code>Start + Size - 1</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran blok inklusif (byte): $N_{\text{B}} = (A_{\text{akhir}} - A_{\text{awal}}) + 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kurangkan alamat akhir dengan alamat awal dalam hex; (2) tambahkan <code>1</code>; (3) konversi ke KiB dengan membagi <code>0x400</code> ($1.024$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang <code>0x2000</code> sampai <code>0x2FFF</code> memiliki ukuran <code>(0x2FFF - 0x2000) + 1 = 0x1000 = 4.096 byte = 4 KiB</code>. Latihan: Tentukan alamat akhir blok sebesar <code>16 KiB</code> (<code>0x4000</code> B) yang dimulai pada <code>0x08000000</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas aritmetika alamat linier; tidak membahas <em>paging</em> atau MMU. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 4.D ke dalam perhitungan alamat hex nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan <code>+1</code> saat menghitung ukuran rentang inklusif sehingga memperoleh <code>4.095</code> alih-alih <code>4.096</code>.</p>
  </details>
  <details>
  <summary><h3>D. Komplemen Lima Belas (F's) dan Komplemen Enam Belas (16's)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan padanan <em>one's</em> dan <em>two's complement</em> langsung dalam notasi heksadesimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan negasi heksadesimal sebuah kata 16-bit atau 32-bit tanpa mengubahnya ke biner dahulu.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen-15 (kurangkan tiap digit hex dari <code>F</code>); komplemen-16 (komplemen-15 ditambah <code>1</code>); ekuivalensi mutlak dengan <em>two's complement</em> biner.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kata $k$ digit hex: $C_{15}(x) = (16^k - 1) - x$; $C_{16}(x) = (16^k - x) \bmod 16^k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kurangi masing-masing digit dari 15 (<code>F</code>); (2) tambahkan <code>1</code> pada digit paling kanan (kelola carry ke kiri bila terjadi <code>F + 1 = 10</code>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kata 16-bit <code>0x002A</code> ($+42$): komplemen-15 adalah <code>0xFFD5</code>; tambah <code>1</code> menjadi <code>0xFFD6</code> ($-42$ dalam <em>two's complement</em>). Latihan: Hitung komplemen-16 dari <code>0x0100</code> dan <code>0x007F</code> (16-bit).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk interpretasi bertanda, lebar kata $k$ digit hex wajib tetap. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat pembacaan bilangan negatif pada <em>memory dump</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih digit dari <code>9</code> (komplemen sembilan desimal) alih-alih <code>15</code> (<code>F</code>).</p>
  </details>
  <details>
  <summary><h3>E. Membaca Hex Dump, Alignment Batas Alamat, dan Verifikasi Byte</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan praktis membaca keluaran debugger atau penganalisis logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan alamat tepat suatu byte di dalam baris <em>hex dump</em> 16-byte serta memeriksa perataan alamat (<em>alignment</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Struktur baris <code>ADDR: B0 B1 ... BF</code> (16 byte per baris); syarat <em>4-byte alignment</em> (digit hex terakhir <code>0, 4, 8, C</code>); identifikasi <em>word</em> 32-bit <em>little-endian</em> dari baris dump.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alamat byte pada baris <code>Base</code> di kolom <code>offset</code> (<code>0x0..0xF</code>): $\text{Addr} = \text{Base} + \text{offset}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cari baris alamat dasar kelipatan <code>0x10</code>; (2) hitung indeks byte ke kanan mulai dari <code>0</code>; (3) periksa 2 bit LSB alamat (<code>00</code> untuk 4-byte aligned, <code>0000</code> untuk 16-byte aligned).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris <code>0x1000: 12 34 56 78 9A BC DE F0</code>, byte pada alamat <code>0x1005</code> adalah <code>BC</code>, dan alamat <code>0x1004</code> memenuhi <em>4-byte alignment</em>. Latihan: Dari baris tersebut, baca nilai 32-bit <em>little-endian</em> yang dimulai di <code>0x1000</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas decoding set instruksi CPU dari byte dump. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan <em>endianness</em> (Bab 3.D) dan aritmetika hex (Bab 14.A–B).</p>
  <h4>Kesalahan umum</h4>
  <p>Mulai menghitung indeks kolom pertama pada baris hex dump dari <code>1</code> alih-alih <code>0</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Binary-Coded Decimal (BCD 8421) dan Perbandingan dengan Biner Murni</h2></summary>
<p><strong>Catatan:</strong> Mempelajari pengodean desimal berbasis 4-bit per digit, kode tidak valid, serta trade-off efisiensi penyimpanan dibanding biner murni.</p>
  <details>
  <summary><h3>A. Pengertian BCD 8421 dan Tabel Kode Desimal (0-9)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan representasi satu digit desimal menggunakan satu nibble berbobot <code>8-4-2-1</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bilangan desimal multi-digit ke BCD 8421 dan sebaliknya secara langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot posisi nibble <code>8, 4, 2, 1</code>; alasan mengapa BCD mudah diantarmukakan ke tampilan 7-segmen dan keypad; perbedaan tajam antara nilai <code>12_10</code> dalam biner (<code>1100</code>) vs BCD (<code>0001 0010</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>BCD 8421: setiap digit desimal $d \in \{0,\dots,9\}$ dikodekan secara independen ke 4 bit (<code>0000</code> sampai <code>1001</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: pecah bilangan desimal per digit tunggal, lalu ganti setiap digit dengan representasi biner 4-bitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $592_{10} = (0101)(1001)(0010)_{\mathrm{BCD}}$ (memakai 12 bit), sedangkan dalam biner murni $592_{10} = 10\ 0101\ 0000_2$ (10 bit). Latihan: Ubah $708_{10}$ dan $1.945_{10}$ ke format BCD 8421.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas BCD 8421 baku; kode 2421/5421 disinggung sebagai pembanding pada Bab 17. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan alasan menghindari galat pecahan desimal dari Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengonversi seluruh angka $25_{10}$ menjadi satu byte <code>0001 1001</code> (biner) padahal BCD-nya <code>0010 0101</code>.</p>
  </details>
  <details>
  <summary><h3>B. Enam Kombinasi Tidak Valid (Invalid States: 1010-1111)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi keenam pola 4-bit yang tidak memiliki pasangan digit desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kode BCD tidak sah dan menjelaskan pengaruhnya pada deteksi kesalahan masukan.</p>
  <h4>Poin bahasan</h4>
  <p>Kode terlarang <code>1010</code> (10) sampai <code>1111</code> (15); pemanfaatan <em>don't care</em> dalam penyederhanaan logika dekoder (lihat Buku 27); penanganan khusus pada chip dekoder 7-segmen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan kode valid: $[0000, 1001]$ (10 kode); himpunan kode tidak valid: $[1010, 1111]$ (6 kode).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji validitas nibble $N$: nibble sah dalam BCD jika dan hanya jika $N \le 9$ (atau secara logika bit: $b_3 = 0$ atau ($b_2 = 0$ dan $b_1 = 0$)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pola <code>0110 1101</code> tidak valid sebagai BCD karena nibble rendah bernilai <code>1101</code> (13). Latihan: Periksa validitas tiga kata BCD berikut: <code>1001 0100</code>, <code>1010 0011</code>, dan <code>0111 1000</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi minimisasi peta Karnaugh dari kondisi <em>don't care</em> (ranah Buku 27). Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan munculnya koreksi <code>+6</code> pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua nilai byte <code>0x00</code> sampai <code>0xFF</code> adalah bilangan BCD yang sah.</p>
  </details>
  <details>
  <summary><h3>C. Packed BCD versus Unpacked BCD</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua cara mengemas digit BCD di dalam byte memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran memori dan melakukan pemisahan digit dari format <em>packed</em> maupun <em>unpacked</em> BCD.</p>
  <h4>Poin bahasan</h4>
  <p><em>Packed BCD</em>: dua digit desimal per byte (00–99); <em>unpacked BCD</em>: satu digit per byte (nibble atas umumnya <code>0000</code> atau <code>0011</code> untuk ASCII <code>'0'..'9'</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan: <em>packed BCD</em> menyimpan 2 digit/byte; <em>unpacked BCD</em> menyimpan 1 digit/byte.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi <em>unpacked</em> ke ASCII: lakukan OR bitwise dengan <code>0x30</code> pada setiap byte digit <code>0x00..0x09</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan <code>47</code> dalam <em>packed BCD</em> disimpan sebagai 1 byte <code>0x47</code>, dalam <em>unpacked BCD</em> sebagai 2 byte <code>0x04, 0x07</code>, dan dalam ASCII sebagai <code>0x34, 0x37</code>. Latihan: Tulis bilangan <code>839</code> dalam format <em>packed BCD</em>, <em>unpacked BCD</em>, dan ASCII.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengodean karakter UTF-8 atau ASCII huruf di luar rentang angka. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada komunikasi dengan chip RTC (<em>Real-Time Clock</em>) dan tampilan karakter.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan langsung byte <em>packed BCD</em> <code>0x47</code> ke terminal ASCII sehingga yang tercetak adalah huruf <code>'G'</code>.</p>
  </details>
  <details>
  <summary><h3>D. Efisiensi Penyimpanan: BCD versus Biner Murni</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pemborosan bit pada BCD dibandingkan biner murni untuk rentang besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio efisiensi bit antara BCD 8421 dan biner murni untuk $d$ digit desimal.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap digit desimal memakai 4 bit di BCD, padahal nilai informasinya $\log_2(10) \approx 3{,}322$ bit; efisiensi asimtotik BCD sebesar $3{,}322/4 \approx 83{,}05\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan bit BCD: $4d$ bit; kebutuhan bit biner murni: $\lceil d \log_2(10) \rceil$ bit; efisiensi kode $\eta_{\text{BCD}} = \frac{\log_2(10)}{4} \approx 83{,}05\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur banding: (1) hitung total kombinasi $10^d$; (2) bandingkan jumlah bit biner $\lceil \log_2(10^d) \rceil$ dengan $4d$ bit BCD; (3) hitung persentase kapasitas terbuang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyimpan angka 0 hingga 999 ($d=3$), biner butuh 10 bit (1.024 keadaan, terbuang 24) sedangkan BCD butuh 12 bit (4.096 keadaan, terbuang 3.072). Latihan: Bandingkan jumlah bit biner vs BCD untuk rentang 6 digit desimal (0 hingga 999.999).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi ruang simpan bit, bukan kompleksitas sirkuit konversi ke layar. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis pemilihan format pada Bab 18.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira BCD selalu lebih hemat karena memiliki lebih sedikit digit ketika ditulis dalam bentuk teks.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Nyata BCD: RTC, Instrumentasi, dan Konversi Cepat ke Layar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan BCD tetap menjadi pilihan utama di sistem tertanam modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi contoh penggunaan register BCD pada IC pewaktu dan antarmuka penampil digital.</p>
  <h4>Poin bahasan</h4>
  <p>Format register waktu <code>jam:menit:detik</code> pada RTC (mis. <code>0x23:0x59:0x45</code> dalam <em>packed BCD</em>); kemudahan memisahkan puluhan/satuan tanpa operasi pembagian 10 pada CPU sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masking puluhan dan satuan dari byte packed BCD <code>x</code>: $\text{puluhan} = (x \gg 4)$, $\text{satuan} = x \mathbin{\&amp;} \text{0x0F}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi byte <em>packed BCD</em> ke integer biner: $D = (x \gg 4) \times 10 + (x \mathbin{\&amp;} \text{0x0F})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Byte waktu RTC <code>0x59</code> berarti $5 \times 10 + 9 = 59$ detik. Latihan: Ubah pembacaan register RTC <code>[0x14, 0x38, 0x09]</code> ke nilai integer jam, menit, dan detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas representasi data register RTC, bukan protokol I2C/SPI. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 16 (Aritmetika BCD) dan Bab 17 (Antarmuka SN74LS47).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca register RTC <code>0x59</code> langsung sebagai integer desimal sehingga memperoleh nilai 89 detik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aritmetika BCD dan Aturan Koreksi (+6) pada Penjumlahan Desimal</h2></summary>
<p><strong>Catatan:</strong> Mempelajari mengapa penjumlah biner gagal pada hasil BCD > 9 dan cara memperbaikinya secara algoritmis maupun perangkat keras.</p>
  <details>
  <summary><h3>A. Asal Usul Aturan Koreksi +6 (0110) pada Penjumlahan BCD</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan alasan matematis penambahan 6 ketika jumlah nibble melebihi 9 atau menghasilkan carry.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa loncatan 6 keadaan tidak valid (<code>1010..1111</code>) harus dikoreksi dengan menambahkan <code>0110</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan modulus 16 (biner 4-bit) dengan modulus 10 (desimal); selisih $16 - 10 = 6$; kondisi koreksi <code>S > 9</code> atau <code>C_out = 1</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi BCD 1 digit: jika $S_{\text{bin}} > 9$ atau $K = 1$, maka $S_{\text{BCD}} = S_{\text{bin}} + 0110_2$ dengan carry desimal $C_{\text{dec}} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) jumlahkan dua digit BCD seperti biner biasa; (2) periksa apakah hasil $> 9$ (<code>1010..1111</code>) atau menghasilkan carry biner (<code>10000..10010</code>); (3) jika ya, tambahkan <code>0110</code> (<code>+6</code>) dan teruskan carry <code>1</code> ke digit desimal berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $8 + 5 = 13$: biner <code>1000 + 0101 = 1101</code> (13 > 9, tidak valid). Tambah <code>0110</code>: <code>1101 + 0110 = 1 0011</code> (carry <code>1</code>, digit <code>3</code> $\Rightarrow 13_{\mathrm{BCD}}$). Latihan: Hitung $9 + 9$ dan $7 + 6$ dengan langkah koreksi <code>+6</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk BCD 8421; kode BCD lain (seperti Excess-3) memiliki aturan koreksi berbeda. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab masalah enam kode terlarang dari Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan koreksi <code>+6</code> hanya saat <code>S > 9</code> namun lupa melakukannya saat <code>S <= 9</code> dengan carry biner <code>C = 1</code> (seperti <code>8 + 9 = 17</code> $\to$ <code>1 0001</code>).</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan BCD Multi-Digit dan Propagasi Carry Desimal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan koreksi <code>+6</code> secara berurutan dari digit satuan menuju puluhan dan ratusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan dua bilangan BCD 2-digit hingga 3-digit secara tepat termasuk carry berantai.</p>
  <h4>Poin bahasan</h4>
  <p>Pentingnya meneruskan carry desimal ke nibble berikutnya sebelum memeriksa kondisi <code>> 9</code> pada nibble tersebut; contoh penjumlahan <code>99 + 01</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus pendeteksi carry desimal pada satu tahap 4-bit: $C_{\text{dec}} = K \lor (Z_3 \land Z_2) \lor (Z_3 \land Z_1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur multi-digit: selesaikan penjumlahan dan koreksi <code>+6</code> satu digit desimal penuh dahulu, lalu bawa $C_{\text{dec}}$ sebagai carry-in ke digit berikutnya di kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $58 + 67$: satuan <code>1000 + 0111 = 1111</code> (15 > 9), tambah <code>0110</code> $\to$ <code>0101</code> (5) dengan carry <code>1</code>. Puluhan <code>0101 + 0110 + 1 = 1100</code> (12 > 9), tambah <code>0110</code> $\to$ <code>0010</code> (2) dengan carry <code>1</code>. Hasil: <code>0001 0010 0101_BCD</code> ($125$). Latihan: Hitung $189 + 247$ dalam BCD.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjumlah 4-bit berantai berbasis IC SN74LS283 dibahas pada Bab 16.E. Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 16.A ke angka desimal realistis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan semua nibble terlebih dahulu dan baru mengoreksi <code>+6</code> sekaligus tanpa merambatkan carry baru.</p>
  </details>
  <details>
  <summary><h3>C. Pengurangan BCD dengan Komplemen Sembilan dan Komplemen Sepuluh</h3></summary>
  <p><strong>Catatan:</strong> Mengganti pinjam desimal manual dengan konsep komplemen-9 (<code>9 - d</code>) dan komplemen-10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan pengurangan BCD menggunakan metode komplemen-10 yang seragam dengan penjumlah BCD.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi komplemen-9 (digit <code>0..9</code> menjadi <code>9..0</code>) dan komplemen-10 (komplemen-9 ditambah <code>1</code>); cara mendeteksi hasil negatif jika tidak ada carry keluar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan $k$ digit desimal: $C_9(x) = (10^k - 1) - x$; $C_{10}(x) = 10^k - x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur $A - B$: (1) hitung komplemen-10 dari $B$; (2) jumlahkan $A + C_{10}(B)$ memakai penjumlahan BCD; (3) jika $C_{\text{dec}} = 1$, abaikan carry dan hasil positif; jika $C_{\text{dec}} = 0$, hasil negatif bernilai $-C_{10}(\text{hasil})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $72 - 38$ (2 digit): $C_{10}(38) = 100 - 38 = 62$. Jumlah BCD: $72 + 62 = 134$ (carry <code>1</code> dibuang) $\Rightarrow +34$. Latihan: Hitung $45 - 68$ menggunakan komplemen-10 BCD.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas aritmetika desimal berdigit tetap $k$. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan konsep <em>one's</em> dan <em>two's complement</em> pada Bab 10 hingga Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil komplemen-9 dengan mengurangkan dari <code>15</code> (<code>F</code>) alih-alih <code>9</code>.</p>
  </details>
  <details>
  <summary><h3>D. Algoritma Double Dabble (Shift-and-Add-3) untuk Biner ke BCD</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari algoritma perangkat keras/firmware standar untuk mengubah bilangan biner menjadi BCD tanpa pembagian 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan langkah <em>double dabble</em> secara manual pada bilangan biner 8-bit.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan 'jika nibble BCD $\ge 5$, tambah <code>3</code> sebelum geser kiri 1 bit'; mengapa <code>tambah 3 lalu kali 2</code> identik dengan <code>tambah 6 setelah kali 2</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prasyarat: <code>shift left</code> 1 bit menggandakan nilai nibble; jika nibble $\ge 5$, nilai sesudah digeser akan $\ge 10$, sehingga menambah 3 sebelum geser tepat setara dengan koreksi +6 sesudah geser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur untuk biner $n$-bit: (1) siapkan register BCD kosong di kiri dan bilangan biner di kanan; (2) ulangi $n$ kali: cek setiap nibble BCD, jika $\ge 5$ tambahkan <code>3</code>, lalu geser kiri seluruh register 1 bit; (3) hentikan tepat sesudah geser ke-$n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah $1101_2 (13)$: mulai <code>0000 1101</code> $\to$ geser 1: <code>0001 1010</code> $\to$ geser 2: <code>0011 0100</code> $\to$ geser 3: <code>0110 1000</code> (nibble <code>6 >= 5</code>, tambah <code>3</code> $\to$ <code>1001 1000</code>) $\to$ geser 4: <code>0001 0011</code> (<code>13_BCD</code>). Latihan: Ubah $1101\ 1011_2$ ($219$) menjadi 3 digit BCD dengan <em>double dabble</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan gerbang pembagi perangkat keras. Sumber: Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konversi biner (Bab 5) dengan tampilan desimal BCD (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menambahkan <code>3</code> sesudah pergeseran ke-$n$ terakhir sehingga merusak digit hasil akhir.</p>
  </details>
  <details>
  <summary><h3>E. Arsitektur Blok Penjumlah BCD Menggunakan Dua IC SN74LS283</h3></summary>
  <p><strong>Catatan:</strong> Merancang blok penjumlah BCD 1-digit secara fungsional memakai penjumlah biner 4-bit standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan jalur sinyal dari penjumlah 4-bit pertama, detektor <code>> 9</code>, hingga penjumlah koreksi <code>+6</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1 menjumlahkan $A, B, C_{\text{in}}$ menghasilkan $(K, Z_3 Z_2 Z_1 Z_0)$; logika koreksi $C_{\text{out}} = K + Z_3 Z_2 + Z_3 Z_1$; tahap 2 menambahkan <code>0110</code> bila $C_{\text{out}} = 1$ (atau <code>0000</code> bila <code>0</code>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masukan tahap koreksi: $B_{\text{corr}} = (0, C_{\text{out}}, C_{\text{out}}, 0)_2$, yaitu bernilai <code>6</code> saat $C_{\text{out}} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi blok: uji nilai batas $(9+0)$, $(9+1)$, $(8+8)$, dan $(9+9+1)$ dengan melacak nilai $K$, $Z$, dan $C_{\text{out}}$ pada kedua chip SN74LS283.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Masukan <code>A = 1001 (9)</code>, <code>B = 1001 (9)</code>, <code>C_in = 1</code>: tahap 1 menghasilkan <code>K=1, Z=0011</code> ($19$); $C_{\text{out}}=1$; tahap 2 menambahkan <code>0110</code> pada <code>0011</code> menghasilkan <code>1001</code> (<code>9</code>, carry desimal <code>1</code>, total $19$). Latihan: Telusuri keluaran kedua chip untuk <code>A = 0111 (7)</code>, <code>B = 0100 (4)</code>, <code>C_in = 0</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian pengawatan gerbang diskret AND/OR diserahkan ke Buku 26 dan Buku 27. Sumber: Texas Instruments SN74LS283 Datasheet (1988); Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kembali SN74LS283 dari Bab 9.F ke domain aritmetika desimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kembali keluaran carry dari tahap 2 alih-alih $C_{\text{out}}$ detektor sebagai carry desimal ke tahap puluhan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kode Terkait (Excess-3, Gray Code, dan Antarmuka Dekoder SN74LS47)</h2></summary>
<p><strong>Catatan:</strong> Mempelajari kode biner khusus yang berkerabat dekat dengan BCD dan biner murni untuk keandalan transisi serta penggerak tampilan.</p>
  <details>
  <summary><h3>A. Kode Excess-3 (XS-3) dan Sifat Self-Complementing</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kode desimal tak terbobot yang mempermudah perhitungan komplemen-9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi digit desimal ke kode Excess-3 dan membuktikan sifat komplemen-dirinya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <code>XS-3 = BCD + 3</code> (<code>0011</code> sampai <code>1100</code>); inversi bitwise langsung menghasilkan komplemen-9; bebas dari pola seluruh bit <code>0</code> maupun seluruh bit <code>1</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode XS-3 digit $d$: $\text{XS3}(d) = (d + 3)_2$. Sifat: $\overline{\text{XS3}(d)} = \text{XS3}(9 - d)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi: tambahkan <code>3</code> (<code>0011</code>) ke setiap digit desimal 0–9, lalu ubah ke biner 4-bit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Digit <code>2</code> memiliki XS-3 <code>0101</code> (<code>5</code>). Membalik semua bit memberi <code>1010</code> (<code>10</code>), yaitu XS-3 untuk $9 - 2 = 7$. Latihan: Susun tabel XS-3 lengkap untuk $d = 0, 3, 5, 8, 9$ dan uji sifat <em>self-complementing</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat representasi kode, bukan implementasi aritmetika XS-3 penuh. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alternatif bagi BCD 8421 pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan kode XS-3 sebagai kode berbobot <code>8-4-2-1</code> ketika membaca nilai desimalnya.</p>
  </details>
  <details>
  <summary><h3>B. Gray Code (Reflected Binary Code) dan Prinsip Jarak Hamming 1</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari kode yang hanya mengubah satu bit di antara dua keadaan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bilangan biner murni ke Gray code (dan sebaliknya) serta menjelaskan manfaatnya pada encoder putar.</p>
  <h4>Poin bahasan</h4>
  <p>Penghindaran keadaan transisi palsu (<em>glitch</em>) saat membaca sensor posisi mekanis; konstruksi cermin (<em>reflected</em>); perbandingan dengan biner murni pada transisi <code>0111 -> 1000</code> (4 bit berubah sekaligus).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus konversi: Biner ke Gray $G_i = B_{i+1} \oplus B_i$ (dengan $G_{n-1} = B_{n-1}$); Gray ke Biner $B_i = B_{i+1} \oplus G_i$ (dari MSB ke LSB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur Biner $\to$ Gray: (1) salin MSB; (2) setiap bit Gray berikutnya adalah XOR antara dua bit biner bersebelahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Biner <code>1011</code> $\to$ Gray: $G_3=1$, $G_2=1\oplus 0=1$, $G_1=0\oplus 1=1$, $G_0=1\oplus 1=0 \Rightarrow 1110_G$. Balik ke biner: $B_3=1$, $B_2=1\oplus 1=0$, $B_1=0\oplus 1=1$, $B_0=1\oplus 0=1 \Rightarrow 1011_2$. Latihan: Ubah <code>0110</code> dan <code>1100</code> ke Gray code.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan Gray code pada sumbu peta Karnaugh dipelajari terpisah pada Buku 27. Sumber: Floyd (2015); Roth &amp; Kinney (2014).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keluarga kode non-aritmetika sebelum membahas antarmuka tampilan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Gray code langsung untuk penjumlahan aritmetika tanpa mengonversinya kembali ke biner.</p>
  </details>
  <details>
  <summary><h3>C. Studi Komparatif: Biner Murni, BCD 8421, Excess-3, dan Gray Code</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri, bobot, dan aplikasi tepat keempat kode utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kode yang sesuai berdasarkan kebutuhan aritmetika, kompleksitas dekoder, atau keandalan transisi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan bobot (terbobot vs tak terbobot), efisiensi ruang, kemudahan aritmetika, dan sifat transisi satu-bit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat kode: terbobot (<em>weighted</em>) memiliki bobot tetap per posisi bit; jarak Hamming 1 (<em>unit-distance</em>) meminimalkan galat pembacaan transisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keputusan: gunakan biner murni untuk ALU; BCD 8421 untuk tampilan dan RTC; Excess-3 untuk kebutuhan komplemen-9 langsung; Gray code untuk <em>rotary encoder</em> dan sinyal kontrol asinkron.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai desimal <code>7</code> ditulis <code>0111</code> (biner), <code>0111</code> (BCD 8421), <code>1010</code> (Excess-3), dan <code>0100</code> (Gray). Latihan: Bandingkan jumlah bit yang berubah antara angka <code>7</code> dan <code>8</code> pada keempat kode tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode koreksi galat seperti Hamming atau Reed-Solomon. Sumber: Mano &amp; Ciletti (2018).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pengambilan keputusan cepat pada Bab 18.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan istilah 'kode desimal' (BCD) dengan 'kode transisi satu-bit' (Gray).</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka BCD ke Penampil 7-Segmen (TI SN74LS47)</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari bagaimana nibble BCD 8421 mengendalikan tujuh segmen LED <code>a</code> hingga <code>g</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca masukan/keluaran fungsional, pin kontrol (<code>LT</code>, <code>RBI</code>, <code>BI/RBO</code>), dan pola keluaran aktif-rendah pada IC SN74LS47.</p>
  <h4>Poin bahasan</h4>
  <p>Keluaran <em>open-collector</em> aktif-LOW untuk penampil anoda bersama (<em>common anode</em>); fungsi uji lampu (<code>LT</code>), pemadaman nol depan (<code>RBI</code>/<code>RBO</code>), dan pola otentikasi unik untuk masukan BCD <code>1010..1111</code>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masukan <code>D, C, B, A</code> (bobot <code>8, 4, 2, 1</code>); keluaran segmen aktif rendah $\overline{a}\dots\overline{g}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi tampilan: (1) pastikan tipe penampil <em>common anode</em> untuk SN74LS47 (atau <em>common cathode</em> untuk SN74LS48); (2) pasang resistor pembatas arus pada tiap segmen; (3) hubungkan <code>LT</code> dan <code>BI/RBO</code> ke logika HIGH saat operasi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Masukan BCD <code>0100</code> (<code>4</code>) mengaktifkan segmen <code>b, c, f, g</code> (LOW) dan mematikan <code>a, d, e</code> (HIGH) sehingga muncul angka <code>4</code>. Latihan: Tentukan segmen mana yang aktif (LOW) pada SN74LS47 untuk masukan BCD <code>0111</code> (<code>7</code>) dan <code>1000</code> (<code>8</code>).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas antarmuka logika sesuai lembar data TI (1999); tidak membahas perancangan PCB. Sumber: Texas Instruments SN74LS47 Datasheet (1999).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rantai dari aritmetika BCD (Bab 16) menuju keluaran visual nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan keluaran aktif-rendah <em>open-collector</em> SN74LS47 ke penampil <em>common cathode</em> tanpa inverter.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Verifikasi Rantai Representasi: Input hingga Tampilan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh materi konversi dari sensor/tombol hingga tampilan manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri satu nilai melalui alur BCD $\to$ biner $\to$ aritmetika <em>two's complement</em> $\to$ hex debug $\to$ tampilan BCD.</p>
  <h4>Poin bahasan</h4>
  <p>Validasi setiap tahap konversi: cek rentang masukan, lebar bit, deteksi <em>overflow</em>, ekstensi tanda, dan validitas BCD sebelum dikirim ke dekoder.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip keterlacakan ujung-ke-ujung: setiap representasi antara harus memiliki padanan nilai desimal eksak yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ubah input BCD ke biner; (2) proses aritmetika dengan pemantauan bendera <code>C</code>/<code>V</code>; (3) catat snapshot register dalam heksadesimal; (4) konversi kembali ke BCD memakai <em>double dabble</em> untuk penampil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Masukan <code>28_BCD</code> (<code>0010 1000</code>) $\to$ <code>28_10</code> (<code>0x1C</code>) $\to$ dikurang <code>35</code> dalam 8-bit <em>two's complement</em> menjadi <code>-7</code> (<code>0xF9</code>, <code>N=1, V=0</code>) $\to$ tampilan tanda <code>-</code> dan <code>0111_BCD</code>. Latihan: Telusuri alur serupa untuk masukan <code>42_BCD</code> ditambah <code>69_BCD</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan kode assembly atau VHDL penuh (ranah Buku 32 dan Bidang 08). Sumber: Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan integrasi akhir sebelum Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim hasil biner <code>0x1C</code> langsung ke pin <code>DCBA</code> SN74LS47 tanpa mengonversinya kembali ke BCD <code>0x28</code>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Panduan Seleksi Representasi, Glosarium, dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Menghimpun panduan keputusan cepat, batas cakupan akhir, glosarium istilah inti, dan daftar pustaka primer terverifikasi.</p>
  <details>
  <summary><h3>A. Panduan Keputusan Cepat Memilih Format Representasi Bilangan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pohon keputusan praktis untuk memilih tipe bilangan pada proyek elektronika digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih format bilangan paling tepat (unsigned, two's complement, hex, fixed-point, BCD, atau Gray) dari spesifikasi masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria: adanya nilai negatif, kebutuhan pecahan, antarmuka tampilan desimal, sensitivitas transisi bit, dan lebar rentang magnitudo.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter seleksi: tipe tanda (<code>signed</code>/<code>unsigned</code>), lebar kata ($n$ bit), ketelitian ($2^{-n}$ atau desimal), dan jenis kode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi: (1) jika butuh rentang eksponen sangat lebar, rujuk IEEE 754 di Bidang 08; (2) jika hanya bilangan bulat non-negatif, pakai <em>unsigned</em>; (3) jika ada bilangan negatif, pakai <em>two's complement</em>; (4) jika langsung ke 7-segmen/RTC, pakai BCD; (5) jika posisi mekanis, pakai Gray code.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembacaan pencacah pulsa sudut poros putar absolut paling aman memakai Gray code sebelum dikonversi ke biner. Latihan: Tentukan format ideal untuk (a) saldo desimal eksak tanpa galat 0,01, (b) offset alamat memori 32-bit, dan (c) selisih suhu bertanda -40 hingga +125 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi kompilator maupun arsitektur FPU. Sumber: Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 1 hingga Bab 17 menjadi alat kerja satu halaman.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>two's complement</em> saat lebar bit belum ditetapkan atau memakai <em>unsigned</em> untuk perhitungan selisih suhu.</p>
  </details>
  <details>
  <summary><h3>B. Penegasan Batas Cakupan Akhir dan Peta Lanjut ke Buku 26-32</h3></summary>
  <p><strong>Catatan:</strong> Memastikan transisi bersih menuju buku-buku lanjutan di rumpun Elektronika Digital dan Sistem Logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kebutuhan belajar lanjut ke nomor buku yang tepat tanpa kebingungan cakupan.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan pengecualian: <em>floating point</em> (Bidang 08); gerbang logika dan NAND universal (Buku 26); kanonik SOP/POS (Buku 27); flip-flop (Buku 28); counter dan shift register (Buku 29); MUX/DEMUX (Buku 30); memori RAM/ROM/Flash (Buku 31); PLA/PAL/CPLD (Buku 32).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta transisi: dari representasi data abstrak (Buku 25) menuju blok gerbang kombinasional dan sekuensial (Buku 26–32).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi: bawa tabel konversi biner/hex/BCD dan kaidah MSB/LSB dari Buku 25 sebagai prasyarat saat mulai membaca tabel kebenaran Buku 26.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat merancang dekoder BCD ke 7-segmen dari nol pada Buku 27, pembaca menggunakan tabel valid/tidak valid Bab 15.B sebagai kondisi <em>don't care</em> peta Karnaugh. Latihan: Sebutkan buku lanjutan untuk mempelajari counter sinkron biner dan dekade.</p>
  <h4>Batas Cakupan</h4>
  <p>Berdasarkan struktur kurikulum resmi bidang 04. KELISTRIKAN (2026).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas lintas seluruh berkas rumpun Elektronika Digital.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan penjelasan peta Karnaugh atau rangkaian flip-flop ditemukan di dalam Buku 25.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Kesalahan Teknis Paling Sering Terjadi</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun sepuluh kekeliruan kritis yang wajib dihindari sebelum naskah diproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit hasil perhitungan dan rancangan sistem bilangan sendiri menggunakan daftar periksa 10 poin.</p>
  <h4>Poin bahasan</h4>
  <p>1) Subskrip basis hilang; 2) salah mulai indeks pangkat dari 1; 3) salah arah baca sisa bagi atau hasil kali pecahan; 4) tertukar <code>C</code> dan <code>V</code>; 5) lupa <code>+1</code> pada <em>two's complement</em>; 6) salah <em>sign extension</em>; 7) lupa koreksi <code>+6</code> saat carry biner 1; 8) mencampur <code>kB</code> dan <code>KiB</code>; 9) lupa <code>+1</code> ukuran blok inklusif; 10) salah membaca <em>endianness</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit mandiri: verifikasi silang antar-basis (<em>round-trip check</em>) pada setiap contoh hitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: sebelum menetapkan angka akhir pada spesifikasi atau latihan, periksa satu per satu terhadap 10 poin daftar periksa ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mengklaim rentang memori <code>0x2000–0x2FFF</code> sebesar <code>4.095 B</code>, poin (9) segera mendeteksi kekurangan <code>+1</code> sehingga ukuran dikoreksi menjadi <code>4.096 B</code> (<code>4 KiB</code>). Latihan: Audit satu halaman catatan konversi Anda terhadap seluruh 10 poin daftar periksa.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar periksa berfokus pada aritmetika dan pengodean bilangan Buku 25. Sumber: sintesis Mano &amp; Ciletti (2018); Floyd (2015).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan poin kesalahan umum dari Bab 2 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah uji balik ke desimal pada latihan pengurangan bertanda atau hex.</p>
  </details>
  <details>
  <summary><h3>D. Glosarium Istilah Inti Elektronika Digital dan Sistem Bilangan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan definisi ringkas yang konsisten bagi istilah teknis utama di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merujuk arti tepat istilah baku Indonesia dan padanan Inggrisnya dalam satu tempat.</p>
  <h4>Poin bahasan</h4>
  <p>BCD (<em>Binary-Coded Decimal</em>); bit; byte; <em>carry</em>; <em>double dabble</em>; <em>endianness</em>; Gray code; <em>hexadecimal</em>; MSB/LSB; nibble; <em>one's complement</em>; <em>overflow</em>; <em>packed/unpacked BCD</em>; radiks; <em>sign extension</em>; <em>two's complement</em>; word.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format glosarium: Istilah (Padanan Asing): definisi teknis satu kalimat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemakaian: gunakan definisi tunggal pada glosarium ini saat menyusun naskah bab agar istilah teknis tidak bergeser maknanya antara bab awal dan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Sign extension</em>: perluasan lebar bit bilangan bertanda dengan menyalin MSB ke seluruh posisi bit baru di kiri. Latihan: Jelaskan perbedaan definisi <em>overflow</em> dan <em>carry</em> tanpa merujuk kembali ke Bab 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kosakata yang benar-benar muncul pada Buku 25. Sumber: Mano &amp; Ciletti (2018); Harris &amp; Harris (2021).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi terminologi dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan istilah 'overflow' untuk kedua kondisi bertanda dan tak bertanda tanpa keterangan pembeda.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer, Standar Resmi, dan Lembar Data Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun seluruh rujukan akademik, standar internasional, dan lembar data pabrikan yang menopang Buku 25.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh definisi, parameter IC, dan standar prefiks dalam Buku 25 dapat ditelusuri ke sumber primer resmi.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar pustaka utama Buku 25: 1. Mano, M. M. R., &amp; Ciletti, M. D. (2018). <em>Digital Design: With an Introduction to the Verilog HDL, VHDL, and SystemVerilog</em> (6th ed., ISBN 978-0-13-454989-7). Pearson. 2. Floyd, T. L. (2015). <em>Digital Fundamentals</em> (11th ed., ISBN 978-0-13-273796-8). Pearson. 3. Harris, S., &amp; Harris, D. (2021). <em>Digital Design and Computer Architecture, RISC-V Edition</em> (ISBN 978-0-12-820064-3). Morgan Kaufmann. 4. Roth, C. H., &amp; Kinney, L. L. (2014). <em>Fundamentals of Logic Design</em> (7th ed., ISBN 978-1-133-62847-7). Cengage Learning. 5. Texas Instruments (1984). <em>Overview of IEEE Std 91-1984, Explanation of Logic Symbols</em> (Application Note SDYZ001A). 6. Texas Instruments (1988). <em>SN74LS283: 4-Bit Binary Full Adders with Fast Carry</em> (Datasheet). 7. Texas Instruments (1999). <em>SN74LS47 / SN54LS47: BCD-to-Seven-Segment Decoders/Drivers</em> (Datasheet). 8. IEC 60027-2 (2005) &amp; ISO/IEC 80000-13 (2008). <em>Quantities and units, Part 13: Information science and technology</em> (Binary prefixes Ki, Mi, Gi, Ti).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format sitasi: Penulis/Lembaga (Tahun). <em>Judul</em> (Edisi/Nomor Dokumen). Penerbit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi pustaka: (1) cocokkan ISBN buku teks dengan katalog penerbit resmi; (2) periksa nomor revisi lembar data Texas Instruments (<code>SDYZ001A</code>, <code>SN74LS283</code>, <code>SN74LS47</code>) pada portal resmi TI; (3) pastikan edisi standar ISO/IEC 80000-13 aktif sebelum kutipan final dicetak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi parameter tunda propagasi SN74LS283 (<code>C0</code> ke <code>C4</code> tipikal 11 ns pada $C_L = 15\text{ pF}$) mengarah langsung ke tabel karakteristik AC lembar data TI/ON revisi 1988. Latihan: Periksa situs resmi IEC untuk memastikan apakah terdapat amandemen baru atas ISO/IEC 80000-13:2008 dan catat tahun berlakunya.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh rujukan fokus pada sumber primer resmi dan buku teks baku. Sumber: daftar terverifikasi proyek Pustaka-Media.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 25: Sistem Bilangan: Biner, Hexadecimal, dan BCD.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip parameter tegangan atau tunda propagasi IC tanpa mencantumkan nama seri lengkap dan tahun lembar data.</p>
  </details>
</details>


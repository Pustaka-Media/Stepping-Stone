<h1>Prinsip Superposisi dan Ruang Hilbert</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Superposisi state kuantum; notasi Dirac bra-ket; ruang Hilbert dimensi tak hingga; orthogonalitas eigenstate; completeness relation; operator Hermitian, teorema spektral, dan CSCO; basis kontinu delta Dirac dan L^2; ruang qubit bola Bloch; matriks rapat; prinsip ketidakpastian Robertson; serta ruang produk tensor. TIDAK membahas fondasi matematis analisis fungsional penuh (teori ukuran Lebesgue dan ruang Banach umum berada pada bidang 01 Matematika).</p>

<p><strong>Daftar Rujukan Utama:</strong> Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (ed. ke-3). Cambridge University Press. | Sakurai, J. J., &amp; Napolitano, J. (2020). <em>Modern Quantum Mechanics</em> (ed. ke-3). Cambridge University Press. | Shankar, R. (1994). <em>Principles of Quantum Mechanics</em> (ed. ke-2). Plenum Press / Springer.</p>

<details>
<summary><h2>Bab 1: Prinsip Superposisi Kuantum dan Keadaan Fisik</h2></summary>
<p><strong>Catatan:</strong> Membangun intuisi interferensi kuantum, superposisi linear, dan representasi vektor keadaan.</p>
  <details>
  <summary><h3>A. Superposisi Linear vs Campuran Klasik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan koherensi fase antar-amplitudo dari distribusi probabilitas klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan superposisi kuantum murni dari campuran statistik klasik melalui suku interferensi.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan amplitudo kompleks; peran fase relatif; efek penghilangan suku silang dalam campuran statistik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|psi&gt; = c_1|1&gt; + c_2|2&gt; dengan |c_1|^2 + |c_2|^2 = 1; matriks rapat murni rho = |psi&gt;&lt;psi| vs campuran rho = p_1|1&gt;&lt;1| + p_2|2&gt;&lt;2|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tuliskan probabilitas P(x) = |c_1 psi_1(x) + c_2 psi_2(x)|^2; (2) uraikan suku interferensi 2 Re(c_1* c_2 psi_1* psi_2); (3) bandingkan dengan p_1|psi_1|^2 + p_2|psi_2|^2 tanpa suku silang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika c_1 = c_2 = 1/sqrt(2) dan pada suatu titik psi_1 = psi_2 = 1, maka superposisi memberi P = |2/sqrt(2)|^2 = 2, sedangkan campuran klasik memberi P = 0,5(1) + 0,5(1) = 1. Latihan: Berapa P pada superposisi jika psi_1 = 1 dan psi_2 = -1? Jawaban: P = |(1-1)/sqrt(2)|^2 = 0 (interferensi destruktif total).</p>
  <h4>Batas Cakupan</h4>
  <p>Formalisme matriks rapat penuh untuk sistem terbuka dibahas ringkas di Bab 15 dan lebih dalam di buku Dekoherensi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.2 dan Bab 3.1; Sakurai dan Napolitano (2020), Bab 1.1; lanjut ke Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan |+&gt; = (|0&gt;+|1&gt;)/sqrt(2) identik dengan lemparan koin klasik 50:50.</p>
  </details>
  <details>
  <summary><h3>B. Peran Fase Global dan Fase Relatif</h3></summary>
  <p><strong>Catatan:</strong> Menentukan fase mana yang tidak teramati dan fase mana yang menghasilkan interferensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa fase global tidak mengubah nilai ekspektasi maupun probabilitas, sedangkan fase relatif sangat teramati.</p>
  <h4>Poin bahasan</h4>
  <p>Invariansi e^(i alpha)|psi&gt;; ruang sinar proyeksi (ray); pergeseran pola interferensi oleh fase relatif phi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|psi'&gt; = e^(i alpha)|psi&gt;; |psi&gt; = |c_1||1&gt; + |c_2|e^(i phi)|2&gt; dengan phi dalam [0, 2pi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan vektor keadaan dengan e^(i alpha); (2) evaluasi &lt;a|psi'&gt; dan |&lt;a|psi'&gt;|^2; (3) faktorkan fase c_1 agar tersisa fase relatif phi = arg(c_2) - arg(c_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |psi&gt; = (e^(i pi/3)|0&gt; + e^(i 5pi/6)|1&gt;)/sqrt(2), faktorkan fase global e^(i pi/3) sehingga fase relatifnya phi = 5pi/6 - pi/3 = pi/2, menghasilkan (|0&gt; + i|1&gt;)/sqrt(2). Latihan: Apakah |0&gt; - |1&gt; sama secara fisik dengan |1&gt; - |0&gt;? Jawaban: Ya, berbeda faktor fase global -1 = e^(i pi).</p>
  <h4>Batas Cakupan</h4>
  <p>Fase geometris Berry adiabatik tidak dibahas mendalam di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.2; Shankar (1994), Bab 4.1; dari Bab 1.A ke Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan fase relatif phi saat menghitung probabilitas di basis yang berbeda seperti basis-X.</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi Keadaan dan Konservasi Probabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jumlah total probabilitas sama dengan satu pada setiap titik waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan syarat normalisasi pada vektor keadaan berdimensi hingga maupun fungsi gelombang kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung konstanta normalisasi N; syarat kuadrat-terintegralkan L^2; batas tak hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;psi|psi&gt; = sum_n |c_n|^2 = 1; integral |psi(x)|^2 dx = 1; |psi_norm&gt; = |psi&gt; / sqrt(&lt;psi|psi&gt;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung hasil kali dalam &lt;psi|psi&gt;; (2) pastikan konvergen dan positif; (3) bagi vektor dengan akar kuadratnya sqrt(&lt;psi|psi&gt;).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vektor tak ternormalisasi |v&gt; = 3|0&gt; + 4i|1&gt; memiliki &lt;v|v&gt; = 9 + 16 = 25, sehingga N = 1/5 dan |psi&gt; = (3/5)|0&gt; + (4i/5)|1&gt;. Latihan: Hitung probabilitas mengukur |1&gt; setelah normalisasi. Jawaban: |4i/5|^2 = 16/25 = 0,64.</p>
  <h4>Batas Cakupan</h4>
  <p>Normalisasi gelombang bidang delta Dirac dibahas terpisah pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.4; dari Bab 1.B ke Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan modulus atau lupa mengambil konjugat kompleks saat menghitung &lt;v|v&gt;.</p>
  </details>
  <details>
  <summary><h3>D. Interferensi Dua Celah dan Eksperimen Stern-Gerlach</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan prinsip superposisi ke dua percobaan tonggak fisika kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hasil eksperimen dua celah dan Stern-Gerlach berurutan menggunakan superposisi linear.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan amplitudo jalur; pemisahan spin-z dan spin-x; pemulihan interferensi oleh penghapusan informasi jalur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|S_x; +&gt; = (|S_z; +&gt; + |S_z; -&gt;)/sqrt(2); |psi_total&gt; = (|jalur 1&gt; + |jalur 2&gt;)/sqrt(2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Siapkan keadaan |S_z; +&gt; dari aparatus pertama; (2) ukur pada sumbu-x dengan probabilitas |&lt;S_x; +-|S_z; +&gt;|^2 = 1/2; (3) ukur kembali pada sumbu-z dan verifikasi kembalinya komponen |S_z; -&gt; dengan peluang 50%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam urutan SGz(+) -&gt; SGx(+) -&gt; SGz(-), probabilitas keluar di SGz(-) adalah |(1/sqrt(2))|^2 x |(1/sqrt(2))|^2 = 1/4 = 25% dari berkas awal SGz(+). Latihan: Berapa peluang keluar di SGz(-) jika berkas SGx(-) tidak diblokir dan kedua cabang digabung secara koheren? Jawaban: 0% (kembali murni ke |S_z; +&gt;).</p>
  <h4>Batas Cakupan</h4>
  <p>Detail sudut ruang spinor Bloch dan rotasi SU(2) dikembangkan pada Bab 14 dan buku Momentum Sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.1; dari Bab 1.C ke Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengukuran SGx hanya menyaring tanpa memproyeksikan ulang keadaan spin.</p>
  </details>
  <details>
  <summary><h3>E. Ruang Vektor Linear Kompleks sebagai Arena Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aksioma dasar ruang vektor kompleks atas medan bilangan kompleks C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi aksioma penjumlahan vektor dan perkalian skalar kompleks pada sistem keadaan kuantum.</p>
  <h4>Poin bahasan</h4>
  <p>Komutativitas, asosiatif, vektor nol, invers aditif, dan distributivitas skalar kompleks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ket |u&gt;, |v&gt; in V; skalar a, b in C; kombinasi linear a|u&gt; + b|v&gt; in V.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa ketertutupan terhadap penjumlahan dan perkalian skalar C; (2) identifikasi vektor nol |0_vec&gt; yang berbeda dari ket basis |0&gt;; (3) pastikan tidak ada syarat fisis yang membatasi koefisien menjadi bilangan real.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan semua polinomial derajat &lt;= 2 dengan koefisien kompleks membentuk ruang vektor dimensi 3 dengan basis {1, x, x^2}. Latihan: Apakah himpunan fungsi dengan integral |psi(x)|^2 dx = 1 merupakan ruang vektor? Jawaban: Tidak, karena tidak tertutup terhadap penjumlahan maupun perkalian skalar (tidak memuat vektor nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan murni aksiomatik aljabar abstrak dan kategori ruang vektor dirujuk ke bidang Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.1; dari Bab 1.D ke Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan vektor nol ruang Hilbert 0 dengan keadaan vakum atau keadaan spin |0&gt;.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 25</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur navigasi 4 blok dari superposisi hingga ruang Hilbert kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan keterkaitan logis 18 bab dan 91 subbab beserta posisi buku ini terhadap rumpun Matematika.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Superposisi &amp; Notasi Dirac (Bab 1-5, 26 subbab); Blok II Ruang Hilbert &amp; Basis Orthonormal (Bab 6-9, 20 subbab); Blok III Dimensi Tak Hingga &amp; Distribusi (Bab 10-14, 25 subbab); Blok IV Aplikasi, Matriks Rapat, &amp; Sintesis (Bab 15-18, 20 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>18 bab total, 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kuasai superposisi dan aljabar bra-ket di Blok I; (2) perdalam inner product, Cauchy-Schwarz, dan Gram-Schmidt di Blok II; (3) tangani basis kontinu, delta Dirac, dan L^2 di Blok III; (4) terapkan pada representasi matriks, qubit, dan sintesis di Blok IV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang membutuhkan konstruksi basis orthonormal dari vektor bebas linear dapat langsung menuju Blok II (Bab 7). Latihan: Di blok mana kelengkapan L^2 dan deret Fourier kuantum dikaji? Jawaban: Blok III (Bab 10-13).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema analisis fungsional murni seperti ruang Banach umum atau teori ukuran Lebesgue formal.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3; Sakurai dan Napolitano (2020), Bab 1.2-1.6; Shankar (1994), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memanipulasi basis kontinu |x&gt; tanpa memahami perbedaan ruang L^2 dengan ruang berdimensi hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Notasi Dirac: Ket, Bra, dan Dualitas</h2></summary>
<p><strong>Catatan:</strong> Menguasai bahasa aljabar standar mekanika kuantum antara ruang ket dan ruang bra dualnya.</p>
  <details>
  <summary><h3>A. Ket |psi&gt; dan Ruang Vektor Dual Bra &lt;psi|</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pemetaan antilinear dari ruang ket ke ruang fungsional linear bra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan setiap ket |psi&gt; dengan bra pasangannya &lt;psi| melalui korespondensi dual Dirac.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi dual space V*; fungsional linear &lt;phi|(|psi&gt;); korespondensi konjugat-linear (c|psi&gt;) -&gt; c*&lt;psi|.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ket |psi&gt; in H; Bra &lt;psi| in H*; (a|u&gt; + b|v&gt;)dagger = a*&lt;u| + b*&lt;v|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk vektor kolom [c_1, c_2, ...]^T untuk |psi&gt;; (2) lakukan transpos matriks; (3) ambil konjugat kompleks setiap elemen untuk memperoleh vektor baris &lt;psi|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika |psi&gt; = (2 - i)|0&gt; + 3i|1&gt;, maka &lt;psi| = (2 + i)&lt;0| - 3i&lt;1|. Latihan: Tentukan bra pasangan dari |chi&gt; = i(|0&gt; - 2|1&gt;). Jawaban: &lt;chi| = -i&lt;0| + 2i&lt;1|.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan ruang dual aljabar vs dual topologis (Riesz) dijelaskan ringkas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.2; Griffiths dan Schroeter (2018), Bab 3.6; lanjut ke Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonjugasikan skalar kompleks c saat mengubah ket c|psi&gt; menjadi bra.</p>
  </details>
  <details>
  <summary><h3>B. Hasil Kali Dalam (Inner Product) &lt;phi|psi&gt;</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aksioma simetri konjugat, linearitas kanan, dan positif-definit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bracket Dirac &lt;phi|psi&gt; dan memverifikasi keempat aksioma hasil kali dalam.</p>
  <h4>Poin bahasan</h4>
  <p>Linearitas di argumen kanan; antilinearitas di argumen kiri; simetri Hermitian; ketaknegatifan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;phi|psi&gt;* = &lt;psi|phi&gt;; &lt;phi|(a|u&gt;+b|v&gt;) = a&lt;phi|u&gt; + b&lt;phi|v&gt;; &lt;psi|psi&gt; &gt;= 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pasangkan bra &lt;phi| dengan ket |psi&gt;; (2) kalikan komponen sepadan phi_n* psi_n; (3) jumlahkan (atau integralkan) di seluruh indeks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |phi&gt; = [1, i]^T dan |psi&gt; = [2, 1 - i]^T, &lt;phi|psi&gt; = 1(2) + (-i)(1 - i) = 2 - i - 1 = 1 - i. Latihan: Hitung &lt;psi|phi&gt;. Jawaban: Konjugat kompleksnya, yaitu 1 + i.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi fisika (linear kanan) digunakan di seluruh buku ini; berbeda dari konvensi matematika (linear kiri).</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.2; dari Bab 2.A ke Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvensi matematika dan fisika sehingga salah menempatkan tanda konjugat kompleks.</p>
  </details>
  <details>
  <summary><h3>C. Operator Proyeksi dan Hasil Kali Luar |psi&gt;&lt;phi|</h3></summary>
  <p><strong>Catatan:</strong> Mengkonstruksi operator linear peringkat-satu dari hasil kali luar ket dan bra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan skalar &lt;phi|psi&gt; dari operator |psi&gt;&lt;phi| dan memverifikasi sifat Hermiticity serta idempotensi.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi (|a&gt;&lt;b|)|c&gt; = &lt;b|c&gt;|a&gt;; adjoin (|a&gt;&lt;b|)dagger = |b&gt;&lt;a|; proyektor P = |u&gt;&lt;u|.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P = |u&gt;&lt;u| dengan &lt;u|u&gt; = 1; P^2 = P dan P^dagger = P; tr(|a&gt;&lt;b|) = &lt;b|a&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan vektor kolom |a&gt; dengan vektor baris &lt;b| untuk membentuk matriks; (2) periksa aksi pada |c&gt; dengan asosiatif Dirac; (3) hitung jejak matriks sebagai &lt;b|a&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |0&gt; = [1,0]^T dan |1&gt; = [0,1]^T, operator |0&gt;&lt;1| = [[0,1],[0,0]] yang memetakan |1&gt; ke |0&gt; dan memusnahkan |0&gt;. Latihan: Apakah |0&gt;&lt;1| Hermitian? Jawaban: Tidak, adjoinnya adalah |1&gt;&lt;0|.</p>
  <h4>Batas Cakupan</h4>
  <p>Dekomposisi spektral operator umum dikaji pada Bab 4 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3; dari Bab 2.B ke Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan ket dan bra pada outer product seolah-olah bersifat komutatif.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Asosiatif dalam Manipulasi Bra-Ket</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan asosiatif perkalian bra, ket, dan operator untuk menyederhanakan aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ekspresi berantai seperti |a&gt;&lt;b|A|c&gt;&lt;d| tanpa kebingungan urutan evaluasi.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan pengelompokan skalar vs operator; perpindahan skalar bebas melintasi simbol Dirac; ketakboleh-pindahan urutan operator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(&lt;a|b&gt;)|c&gt; = |c&gt;&lt;a|b&gt;; (&lt;a|A)|b&gt; = &lt;a|(A|b&gt;); &lt;a|A|b&gt; in C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kenali bagian yang berupa skalar kompleks (&lt;u|v&gt; atau &lt;u|A|v&gt;); (2) geser skalar ke luar; (3) biarkan pasangan operator |u&gt;&lt;v| tetap terurut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi (|0&gt;&lt;1|)(|1&gt;&lt;0|) = |0&gt;(&lt;1|1&gt;)&lt;0| = |0&gt;&lt;0| = P_0 karena &lt;1|1&gt; = 1. Latihan: Sederhanakan (|0&gt;&lt;1|)(|0&gt;&lt;1|). Jawaban: |0&gt;(&lt;1|0&gt;)&lt;1| = 0 karena orthogonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Asosiatif berlaku untuk operator terbatas; kasus domain operator tak terbatas diperiksa di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3; dari Bab 2.C ke Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap &lt;a|b&gt; dapat dipecah di antara tanda kurung ketika operator A berada di antaranya.</p>
  </details>
  <details>
  <summary><h3>E. Notasi Komponen dan Konjugat Kompleks dari Elemen Matriks</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan elemen matriks &lt;m|A|n&gt; dan hubungan transposisi konjugatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan identitas &lt;m|A^dagger|n&gt; = &lt;n|A|m&gt;* dan menggunakannya untuk menguji sifat Hermitian.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi matriks operator A_{mn} = &lt;m|A|n&gt;; identitas adjoin (AB)^dagger = B^dagger A^dagger; elemen diagonal Hermitian real.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A_{mn} = &lt;m|A|n&gt;; (A^dagger)_{mn} = A_{nm}* = &lt;n|A|m&gt;*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi A|n&gt; dan ambil hasil kali dalam dengan &lt;m|; (2) untuk adjoin, tukar indeks baris dan kolom lalu ambil konjugat kompleks; (3) bandingkan dengan matriks awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika A_{12} = 3 - 4i dan A Hermitian, maka A_{21} = A_{12}* = 3 + 4i, dan elemen diagonal A_{11}, A_{22} wajib real. Latihan: Jika B = |u&gt;&lt;v| dan |u&gt;, |v&gt; bebas, bagaimana rumus (B^dagger)_{mn}? Jawaban: v_m u_n*.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori representasi matriks tak hingga dibahas lebih rinci pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.6; Shankar (1994), Bab 1.6; dari Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis (AB)^dagger = A^dagger B^dagger tanpa membalik urutan perkalian operator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Orthogonalitas dan Ketidaksamaan Dasar</h2></summary>
<p><strong>Catatan:</strong> Menguji hubungan sudut antar-vektor dan membuktikan ketidaksamaan geometri ruang Hilbert.</p>
  <details>
  <summary><h3>A. Orthogonalitas dan Norma Vektor Keadaan</h3></summary>
  <p><strong>Catatan:</strong> Mengukur panjang vektor dan kondisi tegak lurus dalam ruang kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung norma ||psi|| dan mengidentifikasi pasangan keadaan yang saling eksklusif secara pengukuran.</p>
  <h4>Poin bahasan</h4>
  <p>Norma terinduksi ||psi|| = sqrt(&lt;psi|psi&gt;); sudut efektif dalam ruang kompleks; probabilitas transisi nol untuk vektor orthogonal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>||psi|| = sqrt(&lt;psi|psi&gt;); |u&gt; perp |v&gt; iff &lt;u|v&gt; = 0; jarak d(u,v) = ||u - v||.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung &lt;u|v&gt;; (2) periksa apakah bagian real maupun imajinernya tepat nol; (3) jika nol, kedua vektor orthogonal dan tidak pernah menghasilkan klik detektor bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |+&gt; = (|0&gt;+|1&gt;)/sqrt(2) dan |-&gt; = (|0&gt;-|1&gt;)/sqrt(2), &lt;+|-&gt; = (1 - 1)/2 = 0 sehingga keduanya orthogonal. Latihan: Apakah |0&gt; + i|1&gt; orthogonal terhadap |0&gt; - i|1&gt;? Jawaban: &lt;u|v&gt; = 1 + (-i)(-i) = 1 - 1 = 0, ya orthogonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Orthogonalitas dalam L^2 menggunakan integral dan dibahas mendalam di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.2; lanjut ke Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bagian imajiner saat menguji &lt;u|v&gt; = 0.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Pythagoras Umum di Ruang Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Memperluas teorema Pythagoras untuk penjumlahan dua atau lebih vektor orthogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ||u + v||^2 = ||u||^2 + ||v||^2 ketika &lt;u|v&gt; = 0 dan menganalisis suku interferensi ketika tidak orthogonal.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi ||u + v||^2; hukum jajaran genjang; interpretasi konservasi probabilitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>||u + v||^2 = ||u||^2 + ||v||^2 + 2 Re&lt;u|v&gt;; jika &lt;u|v&gt; = 0 maka ||sum c_n|n&gt;||^2 = sum |c_n|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tuliskan &lt;u+v|u+v&gt;; (2) ekspansi menjadi empat suku; (3) gabungkan &lt;u|v&gt; + &lt;v|u&gt; = 2 Re&lt;u|v&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika |u&gt; = 2|0&gt; dan |v&gt; = 3i|1&gt; (orthogonal), ||u+v||^2 = 4 + 9 = 13. Latihan: Hitung ||u+v||^2 jika |u&gt; = |0&gt; dan |v&gt; = e^(i pi/3)|0&gt;. Jawaban: 1 + 1 + 2 cos(pi/3) = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus deret tak hingga (identitas Parseval) dikaji di Bab 7 dan Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.2; dari Bab 3.A ke Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku 2 Re&lt;u|v&gt; ketika dua vektor tidak orthogonal.</p>
  </details>
  <details>
  <summary><h3>C. Ketidaksamaan Cauchy-Schwarz dan Kondisi Kesamaan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas atas modulus hasil kali dalam dan aplikasinya pada probabilitas transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan |&lt;u|v&gt;| &lt;= ||u|| ||v|| beserta syarat kesamaan ketika kedua vektor sejajar secara kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti aljabar memakai vektor bantu |w&gt; = |u&gt; - (&lt;v|u&gt;/||v||^2)|v&gt;; batas probabilitas |&lt;phi|psi&gt;|^2 &lt;= 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|&lt;u|v&gt;|^2 &lt;= &lt;u|u&gt;&lt;v|v&gt;; kesamaan iff |u&gt; = c|v&gt; untuk suatu c in C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan proyeksi |u&gt; sepanjang |v&gt;; (2) gunakan sifat ||w||^2 &gt;= 0; (3) sederhanakan hingga diperoleh |&lt;u|v&gt;|^2 &lt;= ||u||^2 ||v||^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |u&gt; = [1, 2]^T (||u||^2 = 5) dan |v&gt; = [2, -1]^T (||v||^2 = 5), |&lt;u|v&gt;|^2 = 0 &lt;= 25. Latihan: Untuk fungsi f(x)=1 dan g(x)=x pada [0,1], cek Cauchy-Schwarz. Jawaban: (1/2)^2 = 1/4 &lt;= (1)(1/3) = 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi penuh ke prinsip ketidakpastian Heisenberg-Robertson dikaji di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.5; Shankar (1994), Bab 1.2; dari Bab 3.B ke Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menguji syarat ||v|| = 0 secara terpisah saat membagi dengan &lt;v|v&gt; dalam pembuktian.</p>
  </details>
  <details>
  <summary><h3>D. Ketidaksamaan Segitiga dan Geometri Jarak</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketidaksamaan segitiga dari Cauchy-Schwarz untuk mengukur jarak keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ||u + v|| &lt;= ||u|| + ||v|| dan menghubungkannya ke konvergensi barisan fungsi gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak metrik d(u,v) = ||u - v||; aksioma metrik ruang Hilbert; ketidaksamaan segitiga terbalik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>||u + v|| &lt;= ||u|| + ||v||; | ||u|| - ||v|| | &lt;= ||u - v||.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kuadratkan ||u+v||; (2) batasi Re&lt;u|v&gt; &lt;= |&lt;u|v&gt;| &lt;= ||u|| ||v||; (3) tarik akar kuadrat kedua ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ||u|| = 3 dan ||v|| = 4, nilai ||u+v|| selalu berada di rentang [1, 7]. Latihan: Kapankah ||u+v|| mencapai nilai tepat 7? Jawaban: Saat &lt;u|v&gt; real positif sama dengan ||u|| ||v|| = 12 (searah tanpa beda fase).</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi metrik ruang Banach umum tidak menjadi fokus utama buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.2; dari Bab 3.C ke Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ||u + v|| = ||u|| + ||v|| saat |u&gt; = -|v&gt;.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Jajaran Genjang dan Keterkaitan dengan Inner Product</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ciri khas norma Hilbert yang membedakannya dari norma L^p lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan hukum jajaran genjang dan identitas polarisasi untuk memulihkan inner product dari norma.</p>
  <h4>Poin bahasan</h4>
  <p>||u+v||^2 + ||u-v||^2 = 2(||u||^2 + ||v||^2); identitas polarisasi kompleks; alasan ruang L^1 dan L^infinity bukan ruang Hilbert.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;u|v&gt; = (1/4)(||u+v||^2 - ||u-v||^2 - i||u+iv||^2 + i||u-iv||^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jumlahkan ekspansi ||u+v||^2 dan ||u-v||^2; (2) pastikan suku silang 2 Re&lt;u|v&gt; saling meniadakan; (3) gunakan identitas polarisasi untuk merekonstruksi &lt;u|v&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C^2 dengan norma Euclidean, u=(1,0), v=(0,1) memberi ||u+v||^2 + ||u-v||^2 = 2 + 2 = 4 = 2(1+1). Latihan: Apakah norma maksimum ||x||_inf = max(|x_1|, |x_2|) memenuhi hukum jajaran genjang untuk (1,0) dan (0,1)? Jawaban: Tidak, 1^2 + 1^2 = 2 != 2(1+1) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Jordan-von Neumann penuh cukup disebut secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.2; dari Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda imajiner pada identitas polarisasi antara konvensi linear-kanan dan linear-kiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Relasi Kelengkapan (Completeness Relation)</h2></summary>
<p><strong>Catatan:</strong> Menyusun resolusi identitas dari basis orthonormal dan mengekspansi sembarang keadaan.</p>
  <details>
  <summary><h3>A. Resolusi Identitas sum |n&gt;&lt;n| = I</h3></summary>
  <p><strong>Catatan:</strong> Memahami operator identitas sebagai jumlah seluruh proyektor basis orthonormal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan dan memverifikasi relasi kelengkapan untuk basis diskrit berdimensi hingga maupun tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi operator identitas pada vektor |psi&gt;; ekspansi Fourier umum; keunikan koefisien ekspansi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sum_n |n&gt;&lt;n| = I; c_n = &lt;n|psi&gt;; |psi&gt; = sum_n &lt;n|psi&gt;|n&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan |psi&gt; dari kiri dengan I = sum |n&gt;&lt;n|; (2) identifikasi skalar c_n = &lt;n|psi&gt;; (3) verifikasi bahwa jumlah proyektor menghasilkan matriks identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada basis spin-X {|+&gt;, |-&gt;}, P_+ + P_- = 0,5[[1,1],[1,1]] + 0,5[[1,-1],[-1,1]] = [[1,0],[0,1]] = I. Latihan: Ekspansi |0&gt; dalam basis {|+&gt;, |-&gt;}. Jawaban: |0&gt; = (|+&gt; + |-&gt;)/sqrt(2).</p>
  <h4>Batas Cakupan</h4>
  <p>Kelengkapan integral basis kontinu dikaji di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3; Griffiths dan Schroeter (2018), Bab 3.6; lanjut ke Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisipkan sum |n&gt;&lt;n| untuk himpunan vektor yang orthonormal tetapi belum lengkap (hilang satu dimensi).</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Vektor dan Identitas Parseval</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan norma kuadrat keadaan dengan jumlah kuadrat modulus amplitudo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sum |c_n|^2 = ||psi||^2 dengan menyisipkan resolusi identitas ke dalam &lt;psi|psi&gt;.</p>
  <h4>Poin bahasan</h4>
  <p>Interpretasi probabilitas |c_n|^2 = P(n); kekekalan panjang vektor di bawah perubahan basis orthonormal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;psi|psi&gt; = &lt;psi|(sum_n |n&gt;&lt;n|)|psi&gt; = sum_n |&lt;n|psi&gt;|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Sisipkan sum |n&gt;&lt;n| di antara &lt;psi| dan |psi&gt;; (2) gunakan &lt;psi|n&gt; = &lt;n|psi&gt;*; (3) pastikan hasil sama dengan 1 untuk keadaan ternormalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |psi&gt; = (1/sqrt(3))|0&gt; + (i/sqrt(3))|1&gt; + (1/sqrt(3))|2&gt;, sum |c_n|^2 = 1/3 + 1/3 + 1/3 = 1. Latihan: Jika |psi&gt; = 0,6|0&gt; + b|1&gt; ternormalisasi, tentukan |b|. Jawaban: sqrt(1 - 0,36) = 0,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus deret Fourier tak hingga dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.3; dari Bab 4.A ke Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sum |c_n|^2 = 1 tetap berlaku pada basis non-orthogonal.</p>
  </details>
  <details>
  <summary><h3>C. Menyisipkan Identitas untuk Mengubah Basis</h3></summary>
  <p><strong>Catatan:</strong> Melakukan transformasi vektor dan matriks operator antar-basis orthonormal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan aturan transformasi c'_m = sum_n U_{mn} c_n dan A' = U A U^dagger menggunakan dua resolusi identitas.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks perubahan basis uniter U_{mn} = &lt;m'|n&gt;; sifat U^dagger U = U U^dagger = I; invariansi nilai ekspektasi dan jejak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;m'|psi&gt; = sum_n &lt;m'|n&gt;&lt;n|psi&gt;; &lt;m'|A|k'&gt; = sum_{n,l} &lt;m'|n&gt;&lt;n|A|l&gt;&lt;l|k'&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Sisipkan I = sum |n&gt;&lt;n| di sebelah kiri |psi&gt;; (2) untuk operator, sisipkan dua identitas di kiri dan kanan A; (3) identifikasi matriks uniter U.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sigma_z = [[1,0],[0,-1]] dan basis Hadamard H = (1/sqrt(2))[[1,1],[1,-1]], H sigma_z H^dagger = [[0,1],[1,0]] = sigma_x. Latihan: Berapa tr(sigma_x) dibanding tr(sigma_z)? Jawaban: Keduanya sama dengan 0 (invarian uniter).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori grup Lie kontinu SU(2) dibahas terpisah di buku Momentum Sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.5; dari Bab 4.B ke Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik meletakkan U dan U^dagger dalam transformasi A' = U A U^dagger.</p>
  </details>
  <details>
  <summary><h3>D. Jejak Operator (Trace) dan Invariansi Basis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan relasi kelengkapan untuk membuktikan ketidaktergantungan trace terhadap basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung Tr(A) dan membuktikan sifat siklik Tr(ABC) = Tr(CAB).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Tr(A) = sum_n &lt;n|A|n&gt;; linearitas; invariansi uniter; aplikasi pada matriks rapat dan ekspektasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tr(A) = sum_n &lt;n|A|n&gt;; Tr(AB) = Tr(BA); &lt;A&gt; = Tr(rho A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tuliskan Tr(A) = sum_n &lt;n|A|n&gt;; (2) sisipkan sum_m |m'&gt;&lt;m'|; (3) tukar urutan penjumlahan dan terapkan sum_n |n&gt;&lt;n| = I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk operator |u&gt;&lt;v|, Tr(|u&gt;&lt;v|) = sum_n &lt;n|u&gt;&lt;v|n&gt; = &lt;v|(sum |n&gt;&lt;n|)|u&gt; = &lt;v|u&gt;. Latihan: Hitung Tr(P_0 rho) untuk sembarang matriks rapat rho. Jawaban: &lt;0|rho|0&gt; = rho_{00}.</p>
  <h4>Batas Cakupan</h4>
  <p>Kelas trace-class untuk ruang dimensi tak hingga dirujuk ke bidang Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.5; Shankar (1994), Bab 1.8; dari Bab 4.C ke Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat siklik Tr(ABC) = Tr(BAC) yang tidak valid (hanya pergeseran siklik yang valid).</p>
  </details>
  <details>
  <summary><h3>E. Relasi Kelengkapan pada Basis Tak Sempurna dan Subruang</h3></summary>
  <p><strong>Catatan:</strong> Memproyeksikan keadaan ke subruang target saat basis tidak mencakup seluruh ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan operator proyeksi subruang P_S dari identitas I dan menghitung residu orthogonal.</p>
  <h4>Poin bahasan</h4>
  <p>Proyektor subruang P_S = sum_{k in S} |k&gt;&lt;k|; komplemen orthogonal Q_S = I - P_S; probabilitas berada di subruang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_S + Q_S = I; P_S Q_S = 0; P(S) = &lt;psi|P_S|psi&gt; = ||P_S|psi&gt;||^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih himpunan orthonormal basis subruang S; (2) bentuk P_S; (3) hitung vektor residu |r&gt; = (I - P_S)|psi&gt; dan normanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di C^3, subruang S direntang {|0&gt;, |1&gt;}. Untuk |psi&gt; = (|0&gt; + 2|1&gt; + 2|2&gt;)/3, P_S|psi&gt; = (|0&gt; + 2|1&gt;)/3 dengan probabilitas P(S) = (1+4)/9 = 5/9. Latihan: Berapa peluang berada di komplemen Q_S? Jawaban: 4/9.</p>
  <h4>Batas Cakupan</h4>
  <p>Dekomposisi ruang Fock multi-partikel dibahas pada buku Mekanika Kuantum Lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.3; dari Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sum_{k=1}^M |k&gt;&lt;k| selalu sama dengan I tanpa mengecek apakah M = dim(H).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kebebasan Linear, Dimensi, dan Koordinat</h2></summary>
<p><strong>Catatan:</strong> Menguji kebebasan linear, menemukan dimensi ruang keadaan, dan mengonversi vektor ke kolom koordinat.</p>
  <details>
  <summary><h3>A. Kebebasan Linear dan Span</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah sekumpulan ket saling bebas atau redundan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kebebasan linear menggunakan sistem persamaan homogen dan determinan.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kombinasi linear nol; rentang (span); kriteria determinan Gram.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sum_k c_k |v_k&gt; = 0 =&gt; semua c_k = 0; span(S) = {sum c_k |v_k&gt;}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk matriks dengan vektor kolom; (2) hitung rank atau determinan; (3) jika det != 0 (untuk persegi), vektor bebas linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vektor |0&gt;, |+&gt; = (|0&gt;+|1&gt;)/sqrt(2) memiliki det [[1, 1/sqrt(2)],[0, 1/sqrt(2)]] = 1/sqrt(2) != 0 sehingga bebas linear. Latihan: Apakah {|0&gt;, |1&gt;, |+&gt;} bebas linear? Jawaban: Tidak, karena 3 vektor di C^2 pasti bergantung linear.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori basis Hamel vs basis Schauder dianalisis singkat di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.1; lanjut ke Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan vektor tidak orthogonal berarti bergantung linear.</p>
  </details>
  <details>
  <summary><h3>B. Basis dan Dimensi Ruang Keadaan</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan jumlah maksimum vektor bebas linear dengan derajat kebebasan kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dimensi ruang Hilbert untuk spin-s, qubit, dan sistem komposit.</p>
  <h4>Poin bahasan</h4>
  <p>Dimensi spin-s adalah 2s+1; ruang komposit N qubit berdimensi 2^N; invariansi kardinalitas basis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dim(H_{spin-s}) = 2s + 1; dim(H_A otimes H_B) = dim(H_A) dim(H_B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi sistem tunggal dan jumlah keadaan dasar d; (2) kalikan dimensi tiap subsistem untuk sistem komposit; (3) verifikasi jumlah vektor basis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem spin-1 memiliki dimensi 2(1)+1 = 3, sedangkan 4 qubit memiliki dimensi 2^4 = 16. Latihan: Berapa dimensi ruang keadaan gabungan satu spin-1/2 dan satu spin-1? Jawaban: 2 x 3 = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang dimensi tak hingga dibahas pada Bab 6 dan Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.1; dari Bab 5.A ke Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dimensi (2+2=4) alih-alih mengalikan (2x2=4) pada ruang tensor komposit N &gt;= 3.</p>
  </details>
  <details>
  <summary><h3>C. Representasi Kolom Koordinat dalam Basis Tertentu</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi objek abstrak |psi&gt; menjadi vektor kolom C^n yang dapat dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan vektor koordinat [|psi&gt;]_B dan melakukan operasi linear langsung pada komponen.</p>
  <h4>Poin bahasan</h4>
  <p>Isomorfisme H -&gt; C^n; perbedaan vektor abstrak dan representasinya; konjugat transpos untuk bra.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>[|psi&gt;]_B = [&lt;e_1|psi&gt;, &lt;e_2|psi&gt;, ..., &lt;e_n|psi&gt;]^T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih basis orthonormal terurut B = {|e_1&gt;, ..., |e_n&gt;}; (2) hitung setiap c_k = &lt;e_k|psi&gt;; (3) susun ke vektor kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vektor |0&gt; dalam basis komputasi Z adalah [1, 0]^T, tetapi dalam basis X {|+&gt;, |-&gt;} menjadi [1/sqrt(2), 1/sqrt(2)]^T. Latihan: Tulis [|1&gt;]_X. Jawaban: [1/sqrt(2), -1/sqrt(2)]^T.</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi kontinu psi(x) = &lt;x|psi&gt; dikaji di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3; dari Bab 5.B ke Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan basis saat membentuk vektor kolom sehingga tanda komponen tertukar.</p>
  </details>
  <details>
  <summary><h3>D. Basis Dual dan Matriks Gram untuk Basis Non-Orthogonal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien ekspansi ketika basis bebas linear tidak saling orthogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun matriks Gram G_{ij} = &lt;v_i|v_j&gt; dan membalikkan untuk menemukan koefisien ekspansi.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat Hermitian positif-definit matriks Gram; basis resiprokal &lt;w^i|v_j&gt; = delta^i_j.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G_{ij} = &lt;v_i|v_j&gt;; c = G^(-1) b dengan b_i = &lt;v_i|psi&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung semua elemen overlap G_{ij}; (2) hitung vektor proyeksi b_i = &lt;v_i|psi&gt;; (3) selesaikan sistem linear G c = b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |v_1&gt; = |0&gt; dan |v_2&gt; = |+&gt;, G = [[1, 1/sqrt(2)],[1/sqrt(2), 1]] dengan det(G) = 1/2. Untuk |psi&gt; = |1&gt;, b = [0, 1/sqrt(2)]^T memberi c = [-1, sqrt(2)]^T. Latihan: Cek apakah -|0&gt; + sqrt(2)|+&gt; = |1&gt;. Jawaban: Ya, -|0&gt; + |0&gt; + |1&gt; = |1&gt;.</p>
  <h4>Batas Cakupan</h4>
  <p>Basis non-orthogonal overcomplete (coherent states) dibahas di Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.3; dari Bab 5.C ke Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koefisien c_i = &lt;v_i|psi&gt; langsung pada basis yang tidak orthogonal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Operasional Blok I: Aljabar Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Menguji seluruh keterampilan manipulasi ket, bra, orthogonalitas, dan koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengintegrasikan langkah normalisasi, proyeksi, dan perubahan basis dalam satu masalah terpadu.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist manipulasi Dirac; alur dari vektor tak ternormalisasi ke probabilitas pada basis kedua.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P(m') = |&lt;m'|psi_norm&gt;|^2 = |sum_n &lt;m'|n&gt; c_n|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Normalisasi ket |psi&gt;; (2) bentuk vektor kolom pada basis asal; (3) terapkan matriks perubahan basis uniter; (4) kuadratkan modulus komponen target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |v&gt; = 3|0&gt; + 4|1&gt;, norma 5, sehingga |psi&gt; = 0,6|0&gt; + 0,8|1&gt;. Peluang mengukur |+&gt; adalah |(0,6 + 0,8)/sqrt(2)|^2 = 1,96/2 = 0,98. Latihan: Hitung peluang mengukur |-&gt;. Jawaban: |(0,6 - 0,8)/sqrt(2)|^2 = 0,04/2 = 0,02 (jumlah 1,00).</p>
  <h4>Batas Cakupan</h4>
  <p>Topik kelengkapan topologis ruang Hilbert dimulai di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.6; Sakurai dan Napolitano (2020), Bab 1.2-1.5; dari Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa apakah jumlah seluruh probabilitas pada basis baru tepat 1 sebagai uji konsistensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Struktur Ruang Hilbert</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan kelengkapan topologis Cauchy dan keterpisahan ruang Hilbert kuantum.</p>
  <details>
  <summary><h3>A. Barisan Cauchy dan Kelengkapan Topologis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ruang pre-Hilbert dari ruang Hilbert yang lengkap terhadap norma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah setiap barisan Cauchy di ruang keadaan memiliki limit yang tetap berada di dalam ruang.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi barisan Cauchy; contoh ruang tak lengkap (polinomial pada [0,1]); kebutuhan kelengkapan untuk deret eigenstate.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiap eps &gt; 0, ada N sehingga ||psi_m - psi_n|| &lt; eps untuk m, n &gt;= N; lengkap iff lim |psi_n&gt; in H.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung jarak ||psi_m - psi_n||; (2) tunjukkan menuju nol saat m, n -&gt; inf; (3) verifikasi bahwa fungsi limit tetap berhingga dalam norma ||.||.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jumlah parsial deret Fourier untuk fungsi gelombang persegi diskontinu membentuk barisan Cauchy di L^2([0,L]) yang konvergen dalam norma L^2 meski tidak konvergen seragam secara titik. Latihan: Apakah ruang polinomial dengan norma L^2([0,1]) lengkap? Jawaban: Tidak, limit e^x bukan polinomial.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal kelengkapan L^2 via teori ukuran Lebesgue dirujuk ke bidang Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.10; Griffiths dan Schroeter (2018), Bab 3.1; lanjut ke Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan konvergensi norma L^2 dengan konvergensi titik demi titik.</p>
  </details>
  <details>
  <summary><h3>B. Ruang Hilbert Terpisah (Separable Hilbert Space)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa sistem kuantum standar selalu memiliki basis terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan separabilitas melalui keberadaan himpunan padat terhitung dan basis orthonormal terhitung.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan padat terhitung; contoh L^2(R) dengan basis osilator harmonik; arti fisis indeks diskrit n = 0, 1, 2, ...</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ada S terhitung dengan closure(S) = H; setiap basis orthonormal berhingga atau terhitung tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tunjukkan kombinasi linear rasional-kompleks dari basis {|n&gt;} membentuk himpunan terhitung; (2) pastikan setiap vektor H dapat dihampiri hingga galat eps &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang L^2(R) bersifat separable karena fungsi Hermite-Gaussian {|n&gt;} dengan n in N_0 membentuk basis orthonormal terhitung. Latihan: Berapa banyak elemen dalam basis posisi {|x&gt;}? Jawaban: Tak terhitung (kontinu), sehingga bukan elemen L^2 murni.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang Hilbert tak separable hanya muncul di teori kuantum lanjutan tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.6; dari Bab 6.A ke Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keberadaan basis {|x&gt;} kontinu membuat L^2(R) menjadi tidak separable.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Representasi Riesz dan Dualitas Kuat</h3></summary>
  <p><strong>Catatan:</strong> Mengungkapkan hubungan isometrik antara ruang Hilbert H dan dual topologisnya H*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan justifikasi rigor di balik korespondensi bra-ket Dirac untuk fungsional linear kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsional linear terbatas; norma operator fungsional; isomorfisme antilinear H &lt;-&gt; H*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiap f in H*, terdapat unik |phi_f&gt; in H sehingga f(|psi&gt;) = &lt;phi_f|psi&gt; dan ||f|| = ||phi_f||.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa linearitas dan keterbatasan |f(psi)| &lt;= M||psi||; (2) cari vektor ortogonal kernel ker(f); (3) normalisasi untuk memperoleh |phi_f&gt; unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsional evaluasi f(psi) = psi(0) pada L^2(R) tidak terbatas sehingga tidak terwakili oleh vektor L^2 murni (melainkan distribusi delta_0). Latihan: Apakah f(psi) = &lt;0|psi&gt; terbatas di L^2? Jawaban: Ya, dengan konstanta M = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti rigor menggunakan proyeksi subruang tertutup dirujuk ke Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.10; dari Bab 6.B ke Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap fungsional linear pada fungsi gelombang pasti berupa &lt;phi|psi&gt; dengan phi in L^2.</p>
  </details>
  <details>
  <summary><h3>D. Ruang Hilbert Berpita / Rigged Hilbert Space (Gelfand Triple)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan gelombang bidang dan eigenket posisi ke dalam kerangka yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan triplet Phi subset H subset Phi* untuk menaungi fungsi uji Schwartz dan distribusi Dirac.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang fungsi uji Schwartz S(R); ruang distribusi tempered S*(R); posisi legal ket |x&gt; dan |p&gt;.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Phi subset H subset Phi*, contoh S(R) subset L^2(R) subset S*(R).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan fungsi uji halus yang meluruh cepat di Phi; (2) biarkan H = L^2 sebagai inti; (3) definisikan |x&gt;, |p&gt; sebagai elemen Phi* yang dipasangkan dengan phi in Phi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang bidang e^(ikx) tidak di L^2(R) karena integral |e^(ikx)|^2 = inf, tetapi sah sebagai distribusi tempered di S*(R). Latihan: Apakah fungsi Gaussian e^(-x^2) berada di ruang Schwartz S(R)? Jawaban: Ya, halus dan semua turunannya meluruh lebih cepat dari polinomial.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori topologi nuklir formal berada di luar cakupan Fisika Dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.6; dari Bab 6.C ke Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengkuadrat-integralkan eigenket |x&gt; di dalam L^2(R) tanpa kerangka distribusi.</p>
  </details>
  <details>
  <summary><h3>E. Isomorfisme L^2 dan l^2 (Ekuivalensi Schrödinger-Heisenberg)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan antara mekanika gelombang dan mekanika matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pemetaan psi(x) -&gt; {c_n = &lt;n|psi&gt;} adalah isometri bijektif antara L^2 dan l^2.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ruang deret kuadrat-terjumlahkan l^2; kesetaraan norma dan inner product; makna historis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>l^2 = {(c_n): sum |c_n|^2 &lt; inf}; U: L^2 -&gt; l^2 sehingga &lt;phi|psi&gt;_{L^2} = sum c_n* d_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih basis orthonormal terhitung {|n&gt;} di L^2; (2) hitung c_n = integral phi_n*(x) psi(x) dx; (3) verifikasi sum |c_n|^2 = integral |psi|^2 dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi gelombang psi(x) pada sumur tak hingga [0,L] dapat direpresentasikan secara eksak sebagai deret l^2 dari koefisien Fourier sinusnya. Latihan: Apakah barisan c_n = 1/n berada di l^2? Jawaban: Ya, karena sum 1/n^2 = pi^2/6 &lt; inf.</p>
  <h4>Batas Cakupan</h4>
  <p>Isomorfisme ini tidak berarti setiap operator tak terbatas memiliki domain matriks sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.10; Griffiths dan Schroeter (2018), Bab 3.1; dari Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira barisan c_n = 1/sqrt(n) berada di l^2 (padahal deret harmonik divergen).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Orthonormalisasi Gram-Schmidt dan Proyeksi</h2></summary>
<p><strong>Catatan:</strong> Mengubah himpunan vektor bebas linear menjadi basis orthonormal yang siap dipakai.</p>
  <details>
  <summary><h3>A. Algoritma Gram-Schmidt Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Membangun basis orthonormal secara iteratif dari himpunan bebas linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus proyeksi bertahap Gram-Schmidt pada vektor kolom dan fungsi polinomial.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan komponen paralel; normalisasi tiap vektor baru; pelestarian span subruang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|u_1&gt; = |v_1&gt;; |u_k&gt; = |v_k&gt; - sum_{j=1}^{k-1} (&lt;e_j|v_k&gt;)|e_j&gt;; |e_k&gt; = |u_k&gt;/||u_k||.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Normalisasi |v_1&gt; menjadi |e_1&gt;; (2) kurangi proyeksi |v_2&gt; pada |e_1&gt; lalu normalisasi; (3) ulangi untuk k = 3, ..., n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari |v_1&gt; = [1, 1]^T dan |v_2&gt; = [1, 0]^T, |e_1&gt; = [1, 1]^T/sqrt(2); proyeksi |v_2&gt; pada |e_1&gt; adalah (1/2)[1,1]^T, jadi |u_2&gt; = [1/2, -1/2]^T dan |e_2&gt; = [1, -1]^T/sqrt(2). Latihan: Verifikasi &lt;e_1|e_2&gt;. Jawaban: (1 - 1)/2 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Stabilitas numerik Modified Gram-Schmidt dibahas pada subbab 7.E.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.3; Griffiths dan Schroeter (2018), Bab 3.6; lanjut ke Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi |e_j&gt; sebelum menghitung koefisien proyeksi &lt;e_j|v_k&gt;.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi Polinomial Legendre via Gram-Schmidt</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan polinomial ortogonal klasik dari basis monomial {1, x, x^2, ...}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Gram-Schmidt dengan inner product L^2([-1,1]) untuk menurunkan P_0, P_1, P_2.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot integral w(x)=1; konvensi normalisasi P_l(1)=1; simetri paritas genap/ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;f|g&gt; = integral_{-1}^{1} f*(x) g(x) dx; ||P_l||^2 = 2/(2l+1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Mulai dari u_0 = 1; (2) kurangi proyeksi x pada 1 sehingga u_1 = x; (3) kurangi proyeksi x^2 pada 1 dan x untuk mendapat x^2 - 1/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyeksi x^2 pada P_0 = 1 adalah (&lt;1|x^2&gt;/&lt;1|1&gt;) = (2/3)/2 = 1/3, jadi u_2 = x^2 - 1/3; diskalakan agar P_2(1)=1 memberi P_2(x) = (3x^2 - 1)/2. Latihan: Hitung ||P_2||^2. Jawaban: 2/(2(2)+1) = 2/5.</p>
  <h4>Batas Cakupan</h4>
  <p>Harmonik bola penuh Y_l^m dibahas pada buku Momentum Sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.1; dari Bab 7.A ke Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan konvensi normalisasi ||P_l||=1 padahal konvensi fisika standar adalah P_l(1)=1.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Terbaik dan Aproksimasi Kuadrat Terkecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan proyeksi orthonormal meminimalkan jarak L^2 ke suatu subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema aproksimasi terbaik ||psi - sum c_k|e_k&gt;||^2 minimum tepat saat c_k = &lt;e_k|psi&gt;.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat minimalisasi galat; ketegaklurusan vektor residu terhadap subruang; hubungan ke ketidaksamaan Bessel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>sum_{k=1}^M |&lt;e_k|psi&gt;|^2 &lt;= ||psi||^2 (ketidaksamaan Bessel).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tuliskan ||psi - sum a_k|e_k&gt;||^2; (2) lengkapi kuadrat menjadi ||psi||^2 - sum |c_k|^2 + sum |a_k - c_k|^2; (3) minimum dicapai saat a_k = c_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk psi(x) = x(1-x) pada [0,1] (norma^2 = 1/30 = 0,03333), koefisien terhadap mode dasar sumur tak hingga sqrt(2) sin(pi x) adalah c_1 = 8 sqrt(2)/pi^3 = 0,3649, sehingga |c_1|^2 / ||psi||^2 = 99,86%. Latihan: Apa terjadi pada sum |c_k|^2 saat M -&gt; inf pada basis lengkap? Jawaban: Menjadi kesamaan Parseval ||psi||^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan variasional Ritz untuk energi dasar dikaji di buku Metode Hampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.3; dari Bab 7.B ke Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketidaksamaan Bessel berlaku hanya untuk basis lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi QR dari Sudut Pandang Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan Gram-Schmidt ke faktorisasi matriks A = Q R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis hubungan antara basis awal, basis orthonormal Q, dan matriks segitiga atas R.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks uniter Q; elemen diagonal R_{kk} = ||u_k|| &gt; 0; aplikasi ortogonalisasi keadaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A = Q R dengan Q^dagger Q = I dan R_{jk} = &lt;e_j|v_k&gt; (j &lt;= k).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun |v_k&gt; sebagai kolom A; (2) jalankan Gram-Schmidt untuk memperoleh kolom |e_k&gt; pada Q; (3) simpan koefisien proyeksi di R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A = [[1,1],[1,0]], Q = (1/sqrt(2))[[1,1],[1,-1]] dan R = (1/sqrt(2))[[2,1],[0,1]]. Latihan: Cek hasil kali Q R. Jawaban: (1/2)[[2,2],[2,0]] = [[1,1],[1,0]] = A.</p>
  <h4>Batas Cakupan</h4>
  <p>Reflektor Householder untuk QR skala besar dirujuk ke analisis numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.3; dari Bab 7.C ke Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan R bersifat diagonal ketika vektor awal tidak saling orthogonal.</p>
  </details>
  <details>
  <summary><h3>E. Modified Gram-Schmidt dan Stabilitas Numerik</h3></summary>
  <p><strong>Catatan:</strong> Mencegah hilangnya orthogonalitas akibat galat pembulatan titik-ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan Classical Gram-Schmidt (CGS) dengan Modified Gram-Schmidt (MGS) pada vektor hampir sejajar.</p>
  <h4>Poin bahasan</h4>
  <p>Pembaruan vektor residu secara bertahap; hilangnya ortogonalitas ||Q^dagger Q - I||; re-ortogonalisasi ganda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>MGS: |w&gt; &lt;- |w&gt; - &lt;e_j|w&gt;|e_j&gt; berurutan untuk j = 1, ..., k-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Salin |w&gt; = |v_k&gt;; (2) untuk tiap j &lt; k, kurangi proyeksi dari |w&gt; terbaru (bukan |v_k&gt; awal); (3) normalisasi |w&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tiga vektor berdekatan dengan eps = 1e-8 dalam presisi float64, CGS kehilangan ortogonalitas hingga ~1, sedangkan MGS menjaga error ~1e-8 (jauh lebih stabil). Latihan: Mengapa MGS tetap ekuivalen dengan CGS secara aljabar eksak? Jawaban: Karena &lt;e_j|e_m&gt; = 0 sehingga proyeksi pada basis sebelumnya bernilai nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi kode penuh di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3; dari Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap CGS dan MGS identik dalam komputasi presisi terbatas IEEE 754.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Orthogonalitas Eigenstate dan Teorema Spektral</h2></summary>
<p><strong>Catatan:</strong> Membuktikan realitas nilai eigen dan orthogonalitas eigenstate operator Hermitian.</p>
  <details>
  <summary><h3>A. Operator Hermitian dan Realitas Nilai Eigen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hasil pengukuran observable kuantum selalu bernilai real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa semua nilai eigen operator Hermitian adalah bilangan real.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi operator self-adjoint A = A^dagger; elemen matriks &lt;a|A|a&gt; = a&lt;a|a&gt;; implikasi fisis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A|a&gt; = a|a&gt; dengan A = A^dagger =&gt; a* = a (a in R).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil inner product A|a&gt; = a|a&gt; dengan &lt;a|; (2) evaluasi adjoin &lt;a|A^dagger|a&gt; = a*&lt;a|a&gt;; (3) kurangkan kedua persamaan sehingga (a - a*)||a||^2 = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks Pauli sigma_y = [[0, -i],[i, 0]] memenuhi sigma_y^dagger = sigma_y dan nilai eigennya +1 serta -1 (keduanya real). Latihan: Apakah operator i sigma_y Hermitian? Jawaban: Tidak, nilai eigennya +i dan -i (anti-Hermitian).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan Hermitian (simetris) vs self-adjoint pada domain tak terbatas dirujuk ke Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.3; Sakurai dan Napolitano (2020), Bab 1.3; lanjut ke Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap matriks yang semua elemennya real otomatis Hermitian (hanya benar jika simetris).</p>
  </details>
  <details>
  <summary><h3>B. Orthogonalitas Eigenstate dengan Nilai Eigen Berbeda</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua keadaan eigen dari observable dengan nilai eigen berbeda selalu orthogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan (a - a')&lt;a'|a&gt; = 0 untuk membuktikan orthogonalitas eigenstate non-degenerat.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan dua hasil ukur berbeda saling eksklusif; kegagalan argumen ketika a = a'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A|a&gt; = a|a&gt;, A|a'&gt; = a'|a'&gt;, a != a' =&gt; &lt;a'|a&gt; = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi &lt;a'|A|a&gt; dengan A bekerja ke kanan -&gt; a&lt;a'|a&gt;; (2) evaluasi A bekerja ke kiri -&gt; a'&lt;a'|a&gt;; (3) kurangkan untuk memperoleh (a - a')&lt;a'|a&gt; = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sigma_y, eigenstate |+i&gt; = [1, i]^T/sqrt(2) (a=+1) dan |-i&gt; = [1, -i]^T/sqrt(2) (a=-1) memiliki overlap (1 + (-i)(-i))/2 = 0. Latihan: Jika a = a', apakah dua eigenstate berbeda pasti orthogonal? Jawaban: Tidak otomatis, dapat dibuat orthogonal via Gram-Schmidt.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus operator normal umum dirujuk ke Bab 8.E.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.3; Sakurai dan Napolitano (2020), Bab 1.3; dari Bab 8.A ke Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua eigenstate operator Hermitian otomatis orthogonal tanpa memilih basis orthonormal di subruang degenerat.</p>
  </details>
  <details>
  <summary><h3>C. Degenerasi dan Kebebasan Memilih Basis Subruang Eigen</h3></summary>
  <p><strong>Catatan:</strong> Menangani nilai eigen berulang dan memilih basis orthonormal yang nyaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kebebasan rotasi uniter di dalam subruang degenerat tanpa mengubah persamaan nilai eigen.</p>
  <h4>Poin bahasan</h4>
  <p>Multiplisitas aljabar vs geometris; ortogonalisasi subruang degenerat; penghilangan degenerasi oleh operator kedua.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>dim(E_a) = g_a &gt; 1; jika |u&gt;, |v&gt; in E_a maka c_1|u&gt; + c_2|v&gt; in E_a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan seluruh vektor bebas linear di E_a; (2) terapkan Gram-Schmidt di dalam E_a; (3) jika ada observable B yang komut dengan A, diagonalisasi B di dalam E_a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada matriks I_2, semua vektor adalah eigenstate dengan nilai eigen 1; baik {|0&gt;, |1&gt;} maupun {|+&gt;, |-&gt;} adalah basis eigen orthonormal yang sah. Latihan: Apa multiplisitas E_1 pada diag(1, 1, -1)? Jawaban: g_1 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Himpunan Lengkap Observable Saling Komut (CSCO) dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.8; dari Bab 8.B ke Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan superposisi dua eigenstate dengan nilai eigen berbeda tetap merupakan eigenstate.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Spektral untuk Operator Hermitian</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan dekomposisi spektral A = sum a_n P_n sebagai fondasi pengukuran kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis operator Hermitian sebagai kombinasi linear proyektor eigenstate dan menghitung fungsi operator f(A).</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi spektral non-degenerat dan degenerat; fungsi analitik f(A) = sum f(a_n) P_n; eksponensial operator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A = sum_n a_n |a_n&gt;&lt;a_n|; f(A) = sum_n f(a_n) |a_n&gt;&lt;a_n|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cari semua nilai eigen a_n dan eigenstate orthonormal |a_n&gt;; (2) bentuk proyektor P_n = |a_n&gt;&lt;a_n|; (3) evaluasi f(A) dengan menerapkan f pada tiap a_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sigma_z = P_0 - P_1, operator exp(i theta sigma_z) = e^(i theta) P_0 + e^(-i theta) P_1 = diag(e^(i theta), e^(-i theta)). Latihan: Hitung sqrt(I + sigma_x) menggunakan spektral. Jawaban: sqrt(2) P_+ + 0 P_- = (I + sigma_x)/sqrt(2).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema spektral untuk operator tak terbatas dengan ukuran proyeksi dibahas di Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.3; Shankar (1994), Bab 1.8; dari Bab 8.C ke Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ekspansi A = sum a_n |a_n&gt;&lt;a_n| berlaku untuk matriks non-normal seperti Jordan block [[0,1],[0,0]].</p>
  </details>
  <details>
  <summary><h3>E. Operator Uniter dan Normal</h3></summary>
  <p><strong>Catatan:</strong> Memperluas teorema spektral ke operator yang memenuhi A^dagger A = A A^dagger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa operator uniter memiliki nilai eigen ber-modulus 1 dan eigenstate yang dapat dipilih orthonormal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi operator normal dan uniter; kekekalan hasil kali dalam &lt;Uphi|Upsi&gt; = &lt;phi|psi&gt;; spektrum pada lingkaran satuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U^dagger U = U U^dagger = I =&gt; U|u&gt; = e^(i theta)|u&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa U^dagger U = I; (2) ambil norma ||U|u&gt;|| = |lambda| ||u|| = ||u||; (3) simpulkan |lambda| = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gerbang Hadamard H = (1/sqrt(2))[[1,1],[1,-1]] adalah Hermitian sekaligus uniter dengan nilai eigen +1 dan -1. Latihan: Apa nilai eigen matriks gerbang fase S = diag(1, i)? Jawaban: 1 dan i (keduanya ber-modulus 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Evolusi waktu uniter U(t) = exp(-iHt/hbar) dikaji singkat pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.8; dari Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap matriks dengan |det(U)| = 1 bersifat uniter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Komutator, Diagonalisasi Simultan, dan CSCO</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kapan dua observable dapat memiliki basis eigen bersama secara eksak.</p>
  <details>
  <summary><h3>A. Aljabar Komutator dan Antikomutator</h3></summary>
  <p><strong>Catatan:</strong> Menguasai aturan manipulasi [A, B] = AB - BA untuk operator kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung komutator menggunakan sifat linearitas, antisimetri, aturan Leibniz, dan identitas Jacobi.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas [A, BC] = B[A, C] + [A, B]C; identitas Jacobi; komutator kanonik [x, p] = i hbar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>[A, B] = AB - BA; {A, B} = AB + BA; [A, B]^dagger = [B^dagger, A^dagger].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Uraikan operator majemuk menggunakan aturan produk Leibniz; (2) gunakan komutator dasar yang diketahui; (3) sederhanakan hingga bentuk ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [x, p^2] = p[x, p] + [x, p]p = 2 i hbar p. Latihan: Hitung [sigma_x, sigma_y]. Jawaban: 2 i sigma_z.</p>
  <h4>Batas Cakupan</h4>
  <p>Aljabar Lie angular momentum dikaji penuh di buku Momentum Sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.4; Griffiths dan Schroeter (2018), Bab 3.5; lanjut ke Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa [A, B]^dagger = -[A, B] untuk dua operator Hermitian (jadi i[A,B] Hermitian).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Diagonalisasi Simultan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa [A, B] = 0 merupakan syarat perlu dan cukup keberadaan basis eigen bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dua arah teorema diagonalisasi simultan untuk operator Hermitian berdimensi hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Arah (=&gt;) mudah via basis bersama; arah (&lt;=) melalui pengawetan subruang eigen E_a oleh B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>[A, B] = 0 iff ada basis orthonormal {|a, b&gt;} yang mendiagonalisasi A dan B sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika A|a&gt; = a|a&gt;, tunjukkan A(B|a&gt;) = B(A|a&gt;) = a(B|a&gt;); (2) simpulkan B memetakan E_a ke E_a; (3) diagonalisasi B di dalam setiap E_a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator parity Pi dan Hamiltonian sumur simetris memenuhi [H, Pi] = 0, sehingga semua eigenstate energi dapat dipilih genap atau ganjil. Latihan: Dapatkah sigma_x dan sigma_z didiagonalisasi simultan? Jawaban: Tidak, karena [sigma_x, sigma_z] = -2i sigma_y != 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan komutativitas formal vs komutativitas spektral operator tak terbatas hanya disebut singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.4; Shankar (1994), Bab 1.8; dari Bab 9.A ke Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira [A, B] != 0 berarti tidak boleh ada satu pun eigenstate bersama (bisa ada di kasus tertentu seperti l=0).</p>
  </details>
  <details>
  <summary><h3>C. Himpunan Lengkap Observable Saling Komut (CSCO)</h3></summary>
  <p><strong>Catatan:</strong> Memberi label unik pada setiap vektor basis ruang Hilbert melalui angka kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami definisi CSCO sebagai himpunan minimal observable saling komut yang menghilangkan seluruh degenerasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pelabelan ket |a, b, c&gt;; contoh {H, L^2, L_z} pada atom hidrogen; keunikan satu dimensi tiap subruang bersama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CSCO {A, B, ...}: semua pasangan komut, dan dim(E_a cap E_b cap ...) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Diagonalisasi observable pertama A; (2) periksa apakah ada subruang degenerat; (3) tambahkan observable B yang komut dengan A hingga tiap subruang bersama berdimensi 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2 qubit, {Z_1} memiliki degenerasi 2 untuk tiap nilai eigen, tetapi {Z_1, Z_2} merupakan CSCO dengan 4 eigenstate unik |00&gt;, |01&gt;, |10&gt;, |11&gt;. Latihan: Apakah {L^2, L_z} cukup menjadi CSCO untuk elektron atom hidrogen (abaikan spin)? Jawaban: Tidak, masih perlu H (bilangan kuantum utama n).</p>
  <h4>Batas Cakupan</h4>
  <p>Interaksi spin-orbit yang mengubah CSCO menjadi {H, L^2, S^2, J^2, J_z} dibahas di buku Metode Hampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.4; dari Bab 9.B ke Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih observable tambahan yang tidak komut dengan himpunan sebelumnya.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Kompatibel dan Ketidakpastian Nol Bersama</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat kompatibel [A,B]=0 ke urutan pengukuran yang tidak saling mengganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa urutan pengukuran A lalu B memberi statistik yang sama dengan B lalu A jika [A,B] = 0.</p>
  <h4>Poin bahasan</h4>
  <p>Proyektor saling komut P_a P_b = P_b P_a; kolaps ganda P_a P_b|psi&gt;; perbandingan dengan kasus tak kompatibel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>[A, B] = 0 =&gt; P(a, b) = |&lt;a,b|psi&gt;|^2 independen urutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ukur A dan proyeksikan ke P_a|psi&gt;; (2) ukur B dan proyeksikan ke P_b P_a|psi&gt;; (3) bandingkan peluangnya dengan P_a P_b|psi&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran Z_1 lalu Z_2 pada |Phi+&gt; = (|00&gt;+|11&gt;)/sqrt(2) memberi peluang (0,0) = 1/2 dan (1,1) = 1/2, identik dengan urutan Z_2 lalu Z_1. Latihan: Apakah urutan pengukuran sigma_z lalu sigma_x pada |0&gt; memberi distribusi marginal sigma_z yang sama dengan sigma_x lalu sigma_z? Jawaban: Tidak, mengukur sigma_x terlebih dulu mengacak sigma_z menjadi 50:50.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Bell dan non-lokalitas dibahas pada buku Keterkaitan Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.4; dari Bab 9.C ke Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat kompatibel membuat hasil pengukuran A dan B tidak berkorelasi statistik.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Operasional Blok II: Penguasaan Ruang Hilbert</h3></summary>
  <p><strong>Catatan:</strong> Menguji sintesis kelengkapan, Gram-Schmidt, teorema spektral, dan CSCO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan analisis lengkap sebuah operator Hermitian dan ruang vektor yang direntang eigenstate-nya.</p>
  <h4>Poin bahasan</h4>
  <p>Alur dari matriks Hermitian ke dekomposisi spektral, normalisasi degenerat, dan pemilihan CSCO.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A = sum a_n P_n; sum P_n = I; [A, B] = 0 =&gt; basis bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Uji sifat Hermitian A; (2) cari nilai eigen dan ruang eigen; (3) orthonormalisasi ruang degenerat dengan Gram-Schmidt; (4) verifikasi resolusi identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A = [[2, 0, 0],[0, 1, 1],[0, 1, 1]], nilai eigennya adalah 2 (g=2) dan 0 (g=1); subruang E_2 direntang [1,0,0]^T dan [0,1,1]^T/sqrt(2), sedangkan E_0 direntang [0,1,-1]^T/sqrt(2). Latihan: Cek jumlah proyektor P_2 + P_0. Jawaban: I_3.</p>
  <h4>Batas Cakupan</h4>
  <p>Peralihan ke dimensi tak hingga kontinu dimulai di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.8; Sakurai dan Napolitano (2020), Bab 1.4; dari Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi sum P_n = I sebagai pemeriksaan akhir dekomposisi spektral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Basis Kontinu, Delta Dirac, dan Spektrum Posisi</h2></summary>
<p><strong>Catatan:</strong> Menangani transisi dari indeks diskrit ke indeks kontinu menggunakan distribusi delta Dirac.</p>
  <details>
  <summary><h3>A. Normalisasi Delta Dirac &lt;x'|x&gt; = delta(x'-x)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti Kronecker delta dengan delta Dirac pada basis posisi kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan normalisasi |n&gt; diskrit dan |x&gt; kontinu beserta dimensi fisiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat penyaringan delta(x'-x); dimensi [|x&gt;] = L^(-1/2); resolusi identitas integral.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;x'|x&gt; = delta(x' - x); integral_{-inf}^{inf} |x&gt;&lt;x| dx = I.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ubah sum_n -&gt; integral dx; (2) ubah delta_{mn} -&gt; delta(x'-x); (3) periksa konsistensi dimensi agar integral dx |x&gt;&lt;x| tak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan [dx] = L dan [I] = 1, maka [|x&gt;&lt;x|] = L^(-1), sehingga [|x&gt;] = L^(-1/2) dan [psi(x)] = [&lt;x|psi&gt;] = L^(-1/2). Latihan: Berapa dimensi [|p&gt;] dalam 1D? Jawaban: [dp]^(-1/2) = (momentum)^(-1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori distribusi Schwartz formal dirujuk ke bidang Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.6; Griffiths dan Schroeter (2018), Bab 3.4; lanjut ke Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis &lt;x|x&gt; = 1 seolah-olah |x&gt; bernorma satu di L^2.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Gelombang sebagai Komponen Basis Posisi</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan psi(x) = &lt;x|psi&gt; sebagai koefisien ekspansi keadaan abstrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi ekspansi Dirac abstrak menjadi integral fungsi gelombang dan probabilitas posisi.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi psi(x) = &lt;x|psi&gt;; inner product &lt;phi|psi&gt; = integral phi*(x) psi(x) dx; peluang interval [a,b].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>psi(x) = &lt;x|psi&gt;; |psi&gt; = integral psi(x)|x&gt; dx; P(a &lt;= x &lt;= b) = integral_a^b |psi(x)|^2 dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Proyeksi |psi&gt; pada bra &lt;x|; (2) sisipkan integral |x&gt;&lt;x| dx ke &lt;phi|psi&gt;; (3) evaluasi integral probabilitas pada interval target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk psi(x) = (2/L)^(1/2) sin(pi x/L) pada [0,L], peluang menemukan partikel di separuh kiri [0, L/2] adalah integral_0^{L/2} (2/L) sin^2(pi x/L) dx = 0,5. Latihan: Berapa peluang menemukan partikel tepat di titik x = L/2? Jawaban: 0 (kerapatan probabilitas berhingga di titik ukuran nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi momentum dibahas di Bab 10.C dan 13.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.6; Sakurai dan Napolitano (2020), Bab 1.6; dari Bab 10.A ke Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kerapatan probabilitas |psi(x)|^2 dengan probabilitas tak berdimensi tanpa faktor dx.</p>
  </details>
  <details>
  <summary><h3>C. Basis Momentum dan Elemen Transformasi &lt;x|p&gt;</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan gelombang bidang ternormalisasi sebagai kernel transformasi Fourier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan &lt;x|p&gt; = (2 pi hbar)^(-1/2) exp(i p x / hbar) dari aksi generator translasi.</p>
  <h4>Poin bahasan</h4>
  <p>Normalisasi delta momentum &lt;p'|p&gt; = delta(p'-p); hubungan konjugat &lt;p|x&gt; = &lt;x|p&gt;*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;x|p&gt; = (1/sqrt(2 pi hbar)) e^(i p x / hbar); integral e^(i(p-p')x/hbar) dx = 2 pi hbar delta(p-p').</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan p_hat -&gt; -i hbar d/dx pada &lt;x|p&gt;; (2) selesaikan persamaan diferensial orde pertama; (3) tentukan konstanta normalisasi dari integral delta Dirac.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 3D, faktor normalisasi menjadi (2 pi hbar)^(-3/2) sehingga &lt;r|p&gt; = (2 pi hbar)^(-3/2) exp(i p.r/hbar). Latihan: Hitung &lt;p|x&gt; dalam 1D. Jawaban: (2 pi hbar)^(-1/2) exp(-i p x / hbar).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi penuh paket gelombang Gaussian dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.7; dari Bab 10.B ke Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus pada konjugat kompleks saat beralih dari &lt;x|p&gt; ke &lt;p|x&gt;.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Basis Posisi ke Momentum (Transformasi Fourier)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan keadaan yang sama antara representasi ruang nyata dan ruang momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan pasangan transformasi Fourier kuantum dan memverifikasi teorema Plancherel.</p>
  <h4>Poin bahasan</h4>
  <p>phi(p) = &lt;p|psi&gt;; invers psi(x) = &lt;x|psi&gt;; kekekalan norma integral |phi(p)|^2 dp = integral |psi(x)|^2 dx.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>phi(p) = (1/sqrt(2 pi hbar)) integral psi(x) e^(-i p x / hbar) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Sisipkan I = integral |x&gt;&lt;x| dx ke &lt;p|psi&gt;; (2) substitusikan &lt;p|x&gt;; (3) gunakan Plancherel untuk memeriksa normalisasi phi(p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk psi(x) = (pi a^2)^(-1/4) exp(-x^2/(2a^2)), transformasinya adalah phi(p) = (a^2/(pi hbar^2))^(1/4) exp(-p^2 a^2/(2 hbar^2)), dengan integral |phi(p)|^2 dp = 1. Latihan: Jika lebar posisi a diperkecil menjadi a/2, bagaimana lebar momentum? Jawaban: Menjadi dua kali lebih lebar (delta p berbanding terbalik dengan a).</p>
  <h4>Batas Cakupan</h4>
  <p>Konvolusi dan filter spektral dikaji lebih lanjut di buku Pemrosesan Sinyal atau Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.4; dari Bab 10.C ke Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan faktor 2 pi hbar (misalnya menaruh 1/(2 pi hbar) pada kedua arah transformasi).</p>
  </details>
  <details>
  <summary><h3>E. Sifat Penyaringan dan Identitas Distribusi Delta</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan identitas operasional delta(a x) dan turunan delta'(x) dalam mekanika kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung integral yang memuat delta(g(x)) dan delta'(x) secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas delta(a x) = delta(x)/|a|; delta(g(x)) = sum delta(x-x_i)/|g'(x_i)|; integral f(x) delta'(x) dx = -f'(0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>integral f(x) delta(x - a) dx = f(a); integral f(x) delta'(x - a) dx = -f'(a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cari seluruh akar sederhana x_i dari g(x) = 0; (2) bagi dengan |g'(x_i)|; (3) untuk delta', lakukan integrasi parsial dengan batas lenyap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Integral_{-inf}^{inf} e^(-x) delta(2x - 4) dx = (1/2) e^(-2) = 0,0677. Latihan: Hitung integral_{-1}^{1} x^3 delta'(x) dx. Jawaban: -d/dx(x^3)|_{x=0} = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi potensial delta Dirac untuk sumur terikat dirujuk ke buku Fisika Kuantum Dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.5; dari Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda nilai mutlak |a| pada delta(a x) ketika a bernilai negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Ruang L^2, Operator Tak Terbatas, dan Domain</h2></summary>
<p><strong>Catatan:</strong> Memahami kehati-hatian domain diferensial pada operator posisi, momentum, dan Hamiltonian.</p>
  <details>
  <summary><h3>A. Definisi Ruang Fungsi L^2(R) dan Kelas Ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti kuadrat-terintegralkan hampir di mana-mana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah sebuah fungsi kandidat termasuk dalam L^2(R) berdasarkan perilaku di singularitas dan tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat konvergensi di x -&gt; +-inf; singularitas lemah x^(-alpha) dengan alpha &lt; 1/2; fungsi sama hampir di mana-mana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L^2(R) = {psi: integral_{-inf}^{inf} |psi(x)|^2 dx &lt; inf} modulo himpunan ukuran nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa titik singular lokal (misalnya x=0) apakah |psi|^2 terintegralkan; (2) periksa peluruhan di x -&gt; +-inf; (3) jika keduanya konvergen, fungsi di L^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi psi(x) = 1/(1 + x^2) berada di L^2(R) karena integral dx/(1+x^2)^2 = pi/2 &lt; inf. Latihan: Apakah psi(x) = x^(-1/2) pada (0,1] berada di L^2((0,1])? Jawaban: Tidak, karena integral_0^1 dx/x divergen secara logaritmik.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi integral Lebesgue penuh dirujuk ke bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.10; lanjut ke Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi yang tak terbatas di satu titik seperti x^(-1/4) di (0,1] otomatis di luar L^2 (padahal |psi|^2 = x^(-1/2) masih konvergen).</p>
  </details>
  <details>
  <summary><h3>B. Operator Tak Terbatas dan Keharusan Domain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa operator x_hat dan p_hat tidak dapat didefinisikan di seluruh L^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh fungsi di L^2 yang keluar dari L^2 saat dikenai operator posisi atau momentum.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi operator tak terbatas; domain D(x) dan D(p); keharusan peluruhan cepat untuk nilai ekspektasi berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D(x) = {psi in L^2: integral x^2 |psi|^2 dx &lt; inf}; D(p) = {psi in L^2: psi' in L^2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil psi in L^2; (2) hitung A psi; (3) periksa apakah ||A psi|| &lt; inf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: psi(x) = (1 + x^2)^(-1/2) berada di L^2(R) (integral = pi), tetapi x psi(x) -&gt; 1 saat x -&gt; inf sehingga tidak di L^2; jadi psi tidak berada di D(x). Latihan: Apakah fungsi tangga Heaviside terpotong berada di D(p)? Jawaban: Tidak, karena turunannya memuat delta Dirac yang bukan di L^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori ekstensi self-adjoint von Neumann dirujuk ke fisika matematis lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 1.10; dari Bab 11.A ke Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan komutator [x, p] = i hbar tanpa memeriksa apakah psi in D(xp) cap D(px).</p>
  </details>
  <details>
  <summary><h3>C. Operator Simetris vs Self-Adjoint dan Syarat Batas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat self-adjoint dengan lenyapnya suku batas pada integrasi parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung suku batas [phi*(x) psi(x)]_a^b untuk menguji apakah p = -i hbar d/dx self-adjoint pada interval [a,b].</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan operator simetris (Hermitian fisika) vs self-adjoint sejati D(A) = D(A^dagger); syarat batas periodik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;phi|p|psi&gt; - &lt;p phi|psi&gt; = -i hbar [phi*(x) psi(x)]_a^b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lakukan integrasi parsial pada integral_a^b phi*(-i hbar psi') dx; (2) evaluasi suku batas; (3) tentukan syarat batas agar D(p^dagger) = D(p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada interval [0,L] dengan syarat batas periodik psi(0) = psi(L), suku batas lenyap dan p self-adjoint dengan eigenstate e^(i 2 pi n x / L)/sqrt(L). Latihan: Apakah p self-adjoint pada [0,L] dengan syarat Dirichlet psi(0) = psi(L) = 0? Jawaban: Tidak, karena D(p^dagger) lebih besar dari D(p) (tidak ada fungsi eigen).</p>
  <h4>Batas Cakupan</h4>
  <p>Indeks defisiensi Weyl tidak dibahas teknis di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.3; dari Bab 11.B ke Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat Dirichlet psi(0)=psi(L)=0 membuat operator momentum p menjadi self-adjoint.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Parsial dan Sifat Self-Adjoint Energi Kinetik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan operator T = -hbar^2/(2m) d^2/dx^2 Hermitian pada syarat batas fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan &lt;phi|T|psi&gt; = &lt;T phi|psi&gt; melalui dua kali integrasi parsial dan syarat kontinuitas.</p>
  <h4>Poin bahasan</h4>
  <p>Hilangnya suku Wronskian phi* psi' - phi'* psi; syarat batas Dirichlet, Neumann, dan Robin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;phi|(-d^2/dx^2)|psi&gt; = integral phi'* psi' dx - [phi* psi']_a^b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Integrasi parsial pertama memunculkan -[phi* psi']_a^b; (2) integrasi parsial kedua memunculkan +[phi'* psi]_a^b; (3) periksa bahwa gabungan keduanya nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur potensial tak hingga [0,L] dengan psi(0)=psi(L)=0, kedua suku batas nol sehingga T self-adjoint dan &lt;T&gt; = (hbar^2/(2m)) integral |psi'|^2 dx &gt;= 0. Latihan: Dapatkah fungsi dengan sudut tajam (turunan diskontinu) di dalam sumur menjadi eigenstate T? Jawaban: Tidak, kecuali ada potensial delta Dirac.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus potensial singular Coulomb 3D dibahas pada buku Atom Hidrogen.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2; dari Bab 11.C ke Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku batas kedua +[phi'* psi]_a^b saat menguji Hermiticity Hamiltonian.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Sistem Tak Terduga: Masalah Komutator di Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Memahami kegagalan naif ketidaksamaan Heisenberg pada koordinat sudut periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa [phi, L_z] = i hbar tidak berlaku naif pada fungsi gelombang periodik di lingkaran.</p>
  <h4>Poin bahasan</h4>
  <p>Diskontinuitas fungsi sudut phi di 2 pi; syarat periodisitas; formulasi ulang yang benar memakai cos(phi), sin(phi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;m|[phi, L_z]|m&gt; = 0 != i hbar karena phi|m&gt; tidak periodik di 0 dan 2 pi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi ekspektasi [phi, L_z] pada eigenstate |m&gt; dari L_z; (2) catat bahwa L_z|m&gt; = m hbar|m&gt; memberi ruas kiri nol; (3) identifikasi pelanggaran domain karena phi psi(2pi) != phi psi(0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada eigenstate |m&gt; = e^(i m phi)/sqrt(2 pi), ketidakpastian delta L_z = 0, namun delta phi berhingga (pi/sqrt(3) untuk distribusi seragam) tanpa melanggar batas fisis. Latihan: Operator sudut periodik apa yang bebas masalah domain? Jawaban: Operator uniter e^(i phi) atau cos(phi) dan sin(phi).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman sudut fase kuantum dibahas di buku Optika Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.6; dari Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan delta phi * delta L_z &gt;= hbar/2 mentah-mentah hingga menyimpulkan delta phi &gt; 2 pi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Representasi Matriks Dimensi Tak Hingga</h2></summary>
<p><strong>Catatan:</strong> Mengonversi persamaan eigen diferensial menjadi masalah matriks pada basis diskrit.</p>
  <details>
  <summary><h3>A. Elemen Matriks Operator dalam Basis Energi Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Membangun matriks tak hingga H_{mn} dan x_{mn} pada basis osilator harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung elemen matriks &lt;m|x|n&gt; dan &lt;m|p|n&gt; menggunakan operator tangga a dan a^dagger.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur pita matriks tridiagonal x dan p; sifat simetri dan antisimetri; hubungan komutasi terpotong.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x_{mn} = sqrt(hbar/(2 m omega)) [sqrt(n+1) delta_{m,n+1} + sqrt(n) delta_{m,n-1}].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Nyatakan x dalam (a + a^dagger); (2) gunakan a|n&gt; = sqrt(n)|n-1&gt;; (3) kumpulkan elemen pada diagonal atas dan bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada submatriks 3x3 pertama (n=0,1,2) dalam satuan sqrt(hbar/(2m omega)), x = [[0, 1, 0],[1, 0, sqrt(2)],[0, sqrt(2), 0]]. Latihan: Hitung elemen (0,0) dari matriks [x, p] pada ruang terpotong N=2. Jawaban: i hbar (benar di baris awal), tetapi elemen terakhir (N-1, N-1) melanggar karena Tr([x,p]) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvergensi truncating matriks untuk potensial anharmonik dikaji pada buku Metode Hampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3; lanjut ke Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Berharap Tr([x, p]) != 0 pada matriks berdimensi hingga (jejak komutator hingga selalu nol).</p>
  </details>
  <details>
  <summary><h3>B. Representasi Operator Diferensial di Basis Fourier</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi matriks p dan T dalam basis sinus sumur potensial tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung elemen matriks T_{mn} dan x_{mn} untuk fungsi basis sqrt(2/L) sin(n pi x/L).</p>
  <h4>Poin bahasan</h4>
  <p>Diagonalitas T dalam basis sumur; aturan seleksi paritas pada elemen x_{mn}; struktur matriks padat vs jarang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_{mn} = (n^2 pi^2 hbar^2 / (2 m L^2)) delta_{mn}; x_{mn} = 0 jika m+n genap (m != n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan sifat ortogonalitas untuk T_{mn}; (2) untuk x_{mn}, evaluasi paritas relatif terhadap pusat x = L/2; (3) hitung integral sinus untuk m+n ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sumur [0, L], elemen diagonal x_{nn} = L/2 karena simetri |psi_n|^2 terhadap pusat sumur. Latihan: Berapa nilai x_{13}? Jawaban: 0, karena 1+3 = 4 (genap) dan m != n.</p>
  <h4>Batas Cakupan</h4>
  <p>Beda hingga spasi grid dirinci pada Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2; dari Bab 12.A ke Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengasumsikan semua elemen x_{mn} bernilai nol kecuali diagonal pertama.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan Basis (Basis Truncation) dan Uji Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketelitian nilai eigen saat ruang Hilbert tak hingga dipotong ke N fungsi basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan metode Rayleigh-Ritz pada matriks terpotong N x N dan memantau konvergensi energi.</p>
  <h4>Poin bahasan</h4>
  <p>Monotonisitas penurunan batas atas E_0^(N); kriteria galat |E^(N+1) - E^(N)| &lt; tol; pemilihan basis yang sesuai simetri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_0 &lt;= E_0^(N+1) &lt;= E_0^(N) (teorema Hylleraas-Undheim).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih basis terurut {|phi_1&gt;, ..., |phi_N&gt;}; (2) bentuk matriks H^(N); (3) diagonalisasi dan naikkan N hingga nilai eigen stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Osilator harmonik dalam basis sumur tak hingga yang cukup lebar (L=10 a) mencapai galat energi dasar &lt; 0,01% pada N = 15 fungsi basis ganjil-genap. Latihan: Apakah energi dasar aproksimasi dapat lebih rendah dari energi eksak? Jawaban: Tidak, teorema variasional menjamin batas atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemotongan basis numerik mendalam dikaji di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 16.2; dari Bab 12.B ke Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi basis berparitas genap saja saat ada suku perturbasi ganjil seperti lambda x.</p>
  </details>
  <details>
  <summary><h3>D. Operator Non-Diagonal dan Kekuatan Transformasi Uniter</h3></summary>
  <p><strong>Catatan:</strong> Mencari matriks transformasi U yang mendiagonalisasi Hamiltonian terkopel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mentransformasi sistem N keadaan terkopel ke mode normal orthonormal.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks Hamiltonian blok-diagonal; sudut pencampuran (mixing angle) sistem dua tingkat; nilai eigen terhindar (avoided crossing).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H = [[E_1, V],[V*, E_2]] =&gt; E_+- = (E_1+E_2)/2 +- sqrt(((E_1-E_2)/2)^2 + |V|^2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung nilai eigen E_+- dari det(H - E I) = 0; (2) temukan sudut pencampuran tan(2 theta) = 2|V|/(E_1 - E_2); (3) susun kolom matriks uniter U.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika E_1 = E_2 = 0 dan V = 1 eV, nilai eigennya -1 eV dan +1 eV dengan eigenstate (|1&gt;-|2&gt;)/sqrt(2) dan (|1&gt;+|2&gt;)/sqrt(2) (theta = 45 derajat). Latihan: Berapa celah energi minimum antara E_+ dan E_- saat E_1 = E_2? Jawaban: 2|V|.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori perturbasi degenerat dirinci pada buku Metode Hampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.5; dari Bab 12.C ke Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis celah energi minimum sama dengan |V| alih-alih 2|V|.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Praktik: Diagonalisasi Matriks Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis pemilihan basis, simetri paritas, dan interpretasi probabilitas pasca-diagonalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi evolusi dan pengukuran pada sistem 2 atau 3 tingkat yang ditulis dalam basis tak diagonal.</p>
  <h4>Poin bahasan</h4>
  <p>Alur lengkap dari Hamiltonian -&gt; basis eigen -&gt; ekspansi keadaan awal -&gt; ekspektasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|psi(t)&gt; = sum_n &lt;E_n|psi(0)&gt; e^(-i E_n t / hbar) |E_n&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Diagonalisasi H untuk mendapat E_n dan |E_n&gt;; (2) proyeksikan |psi(0)&gt; ke |E_n&gt;; (3) pasang faktor fase waktu e^(-i E_n t/hbar) dan proyeksi kembali ke basis ukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sistem E_1=E_2=0, V=hbar omega/2, jika |psi(0)&gt; = |1&gt;, peluang berada di |2&gt; pada waktu t adalah sin^2(omega t/2), mencapai 100% pada t = pi/omega. Latihan: Kapan sistem kembali 100% ke |1&gt;? Jawaban: Pada t = 2 pi / omega.</p>
  <h4>Batas Cakupan</h4>
  <p>Dinamika sistem terbuka dengan peluruhan dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.1; dari Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan keadaan |1&gt; langsung dengan e^(-i H_{11} t/hbar) padahal |1&gt; bukan eigenstate H.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Deret Fourier, Paket Gelombang, dan Ruang Konjugat</h2></summary>
<p><strong>Catatan:</strong> Menggunakan alat spektral untuk menganalisis kelengkapan fungsi sinus dan paket gelombang Gaussian.</p>
  <details>
  <summary><h3>A. Kelengkapan Basis Fourier pada [0, L]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa fungsi sinus orthonormal membentuk basis lengkap di L^2([0,L]).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengekspansi fungsi sembarang pada [0,L] ke dalam eigenstate sumur potensial tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus koefisien Fourier c_n; identitas Parseval sum |c_n|^2 = 1; kecepatan peluruhan koefisien terhadap kehalusan fungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>phi_n(x) = sqrt(2/L) sin(n pi x / L); c_n = integral_0^L phi_n(x) psi(x) dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa normalisasi psi(x); (2) hitung integral c_n untuk n = 1, 2, 3, ...; (3) uji ketepatan sum_{n=1}^M |c_n|^2 -&gt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsi segitiga simetris pada [0, L], koefisien genap nol karena simetri dan c_n ~ 1/n^2, sehingga 99,9% norma sudah tertangkap oleh n = 1 saja. Latihan: Mengapa fungsi tangga diskontinu meluruh lebih lambat (~1/n)? Jawaban: Karena lompatan diskontinuitas memerlukan komponen frekuensi tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fenomena Gibbs hanya dibahas sekilas secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.2; lanjut ke Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa peluruhan c_n ~ 1/n^2 memberi |c_n|^2 ~ 1/n^4 yang sangat cepat konvergen.</p>
  </details>
  <details>
  <summary><h3>B. Paket Gelombang Gaussian dan Ketidakpastian Minimum</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa paket Gaussian memiliki hasil kali delta x delta p tepat hbar/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung varian posisi dan momentum dari paket Gaussian dan membuktikan batas minimum Heisenberg.</p>
  <h4>Poin bahasan</h4>
  <p>Paket Gaussian di ruang-x dan ruang-p; distribusi probabilitas |psi(x)|^2 dan |phi(p)|^2; peran fase linear p_0 x/hbar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>psi(x) = (2 pi sigma_x^2)^(-1/4) exp(-(x-x_0)^2/(4 sigma_x^2) + i p_0 x / hbar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi standar deviasi posisi sigma_x dari |psi(x)|^2; (2) transformasi Fourier ke phi(p); (3) baca sigma_p = hbar/(2 sigma_x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika elektron dilokalisasi dalam sigma_x = 1 nm, ketidakpastian momentum minimumnya adalah sigma_p = hbar/(2 nm) = 5,27 x 10^(-26) kg m/s. Latihan: Apakah faktor fase exp(i p_0 x/hbar) mengubah sigma_x atau sigma_p? Jawaban: Tidak, hanya menggeser rata-rata &lt;p&gt; ke p_0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pelebaran paket Gaussian seiring waktu dirujuk ke buku Dinamika Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.4; dari Bab 13.A ke Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara sigma_x di |psi|^2 (penyebut 4 sigma_x^2) dan lebar pada psi(x) (penyebut 2 sigma_x^2).</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Kelengkapan dan Teorema Plancherel</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kekekalan hasil kali dalam di bawah transformasi Fourier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa operator Fourier F bersifat uniter pada L^2(R).</p>
  <h4>Poin bahasan</h4>
  <p>F^dagger = F^(-1); kekekalan jarak ||F psi|| = ||psi||; nilai eigen operator Fourier (+1, -1, +i, -i).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;phi|psi&gt; = integral phi*(x) psi(x) dx = integral phi_hat*(p) psi_hat(p) dp.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Sisipkan integral |p&gt;&lt;p| dp di dalam &lt;phi|psi&gt;; (2) gunakan definisi &lt;p|psi&gt; = psi_hat(p); (3) simpulkan kesamaan inner product.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi Hermite-Gaussian psi_n(x) merupakan eigenstate operator Fourier dengan nilai eigen (-i)^n, sehingga bentuk fungsionalnya identik di ruang-x dan ruang-p. Latihan: Berapa nilai eigen Fourier untuk keadaan dasar Gaussian psi_0(x)? Jawaban: (-i)^0 = +1.</p>
  <h4>Batas Cakupan</h4>
  <p>Transformasi Fourier cepat (FFT) untuk komputasi numerik berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.7; dari Bab 13.B ke Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor hbar saat memeriksa kesamaan norma dalam satuan SI.</p>
  </details>
  <details>
  <summary><h3>D. Dualitas Lebar Waktu-Energi dan Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan superposisi eigenstate energi dengan evolusi waktu dan pelebaran spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan delta E * delta t &gt;= hbar/2 melalui kecepatan perubahan nilai ekspektasi observable.</p>
  <h4>Poin bahasan</h4>
  <p>Tafsiran Mandelstam-Tamm untuk delta t; lebar garis alami pada transisi atom; perbedaan peran waktu t sebagai parameter (bukan operator Hermitian).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>delta E * tau_A &gt;= hbar/2 dengan tau_A = delta A / |d&lt;A&gt;/dt|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan persamaan Ehrenfest d&lt;A&gt;/dt = (1/i hbar)&lt;[A, H]&gt;; (2) terapkan ketidaksamaan Robertson delta A delta H &gt;= |&lt;[A,H]&gt;|/2; (3) susun ulang untuk tau_A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan tereksitasi atom dengan waktu hidup tau = 10 ns memiliki ketidakpastian energi garis spektrum minimal delta E ~ hbar/(2 tau) = 3,29 x 10^(-8) eV. Latihan: Apakah t merupakan operator Hermitian seperti x dalam mekanika kuantum nonrelativistik? Jawaban: Tidak, t adalah parameter skalar eksternal.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori waktu kedatangan (time-of-arrival) lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.5; dari Bab 13.C ke Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan delta E delta t &gt;= hbar/2 dengan hubungan operator kanonik seperti [x, p] = i hbar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Operasional Blok III: Ruang Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan basis posisi, basis momentum, domain L^2, dan paket gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan transisi dari psi(x) ke phi(p), ekspektasi energi kinetik, dan verifikasi ketidakpastian.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist manipulasi L^2; pemilihan representasi paling efisien (x vs p); konfirmasi sifat self-adjoint.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;T&gt; = integral (p^2/(2m)) |phi(p)|^2 dp = (hbar^2/(2m)) integral |psi'(x)|^2 dx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pastikan psi in D(x) cap D(p); (2) hitung ekspektasi di ruang-x atau ruang-p yang paling sederhana; (3) uji delta x delta p &gt;= hbar/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk paket Gaussian dengan sigma_x = a, &lt;T&gt; = sigma_p^2/(2m) = hbar^2/(8 m a^2) ketika p_0 = 0. Latihan: Mengapa &lt;T&gt; sama dengan sigma_p^2/(2m) saat p_0 = 0? Jawaban: Karena &lt;p^2&gt; = &lt;p&gt;^2 + sigma_p^2 = sigma_p^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan aplikasi ke qubit dan sistem komposit dimulai di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.4-3.5; dari Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur integral ruang-x dengan faktor p tanpa transformasi Fourier terlebih dulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Ruang Hilbert Qubit dan Bola Bloch</h2></summary>
<p><strong>Catatan:</strong> Menerapkan seluruh formalisme Hilbert C^2 pada sistem kuantum dua tingkat.</p>
  <details>
  <summary><h3>A. Parametrisasi Bola Bloch untuk Keadaan Murni</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh sinar keadaan C^2 ke permukaan bola satuan S^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi sembarang qubit ternormalisasi menjadi sudut polar theta dan azimut phi di bola Bloch.</p>
  <h4>Poin bahasan</h4>
  <p>Eliminasi fase global; arti fisis theta dalam [0, pi] dan phi dalam [0, 2pi); vektor Bloch r.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|psi&gt; = cos(theta/2)|0&gt; + e^(i phi) sin(theta/2)|1&gt;; r = (sin theta cos phi, sin theta sin phi, cos theta).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Faktorkan fase agar amplitudo |0&gt; real tak negatif; (2) baca cos(theta/2) = |c_0|; (3) baca phi = arg(c_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan |+i&gt; = (|0&gt; + i|1&gt;)/sqrt(2) memiliki theta = pi/2 dan phi = pi/2, terletak di sumbu +y bola Bloch (r = (0, 1, 0)). Latihan: Di mana letak |1&gt; dan |-&gt; di bola Bloch? Jawaban: |1&gt; di kutub selatan (0, 0, -1) dan |-&gt; di sumbu -x (-1, 0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Generalisasi untuk qutrit (SU(3)) berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.2; lanjut ke Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua keadaan orthogonal |0&gt; dan |1&gt; terpisah sudut 90 derajat di bola Bloch (padahal terpisah 180 derajat).</p>
  </details>
  <details>
  <summary><h3>B. Matriks Pauli sebagai Basis Operator Hermitian C^2</h3></summary>
  <p><strong>Catatan:</strong> Mengekspansi sembarang operator 2x2 ke dalam {I, sigma_x, sigma_y, sigma_z}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung koefisien ekspansi a_mu = Tr(A sigma_mu)/2 menggunakan sifat ortogonalitas Hilbert-Schmidt.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat Tr(sigma_i sigma_j) = 2 delta_{ij}; dekomposisi operator rapat rho = (I + r.sigma)/2; produk Pauli.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A = a_0 I + a.sigma dengan a_0 = Tr(A)/2 dan a_k = Tr(A sigma_k)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung Tr(A) untuk a_0; (2) kalikan A dengan tiap sigma_k dan ambil setengah jejaknya; (3) verifikasi rekonstruksi matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyektor |0&gt;&lt;0| = [[1,0],[0,0]] memiliki a_0 = 1/2 dan a_z = 1/2, sehingga |0&gt;&lt;0| = (I + sigma_z)/2. Latihan: Ekspansi proyektor |+&gt;&lt;+| dalam basis Pauli. Jawaban: (I + sigma_x)/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri grup SU(2) dikaji mendalam di buku Momentum Sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.2; dari Bab 14.A ke Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktor 2 saat menghitung koefisien a_k = Tr(A sigma_k)/2.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Qubit pada Sumbu Sembarang n</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang dan nilai ekspektasi operator sigma.n menggunakan hasil kali titik Bloch.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa P(+n) = (1 + n.r)/2 dan &lt;sigma.n&gt; = n.r secara geometris.</p>
  <h4>Poin bahasan</h4>
  <p>Proyektor P_{+-n} = (I +- n.sigma)/2; sudut antar vektor Bloch r dan sumbu ukur n; kasus orthogonal r = -n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P(+n) = |&lt;+n|psi&gt;|^2 = cos^2(gamma/2) = (1 + n.r)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan vektor satuan sumbu ukur n dan vektor Bloch r; (2) hitung titik n.r = cos(gamma); (3) evaluasi (1 +- n.r)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk |psi&gt; = |+&gt; (r = (1,0,0)) yang diukur pada sumbu n = (1/2, 0, sqrt(3)/2), n.r = 0,5 sehingga peluang hasil +1 adalah (1+0,5)/2 = 75%. Latihan: Berapa nilai ekspektasi &lt;sigma.n&gt;? Jawaban: 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran POVM umum dibahas ringkas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.2; dari Bab 14.B ke Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memakai sin^2(gamma/2) untuk peluang hasil +1 sejajar sumbu ukur.</p>
  </details>
  <details>
  <summary><h3>D. Gerbang Kuantum Satu Qubit sebagai Rotasi Bloch</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan operator uniter U in SU(2) sebagai rotasi vektor Bloch sebesar sudut alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung R_n(alpha) = exp(-i alpha n.sigma/2) = cos(alpha/2)I - i sin(alpha/2) n.sigma.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor setengah sudut spinor; periode 4 pi untuk tanda ket (-I); aksi gerbang X, Y, Z, dan Hadamard.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_n(alpha) = cos(alpha/2) I - i sin(alpha/2) (n.sigma).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan sumbu rotasi n dan sudut alpha; (2) evaluasi matriks R_n(alpha); (3) cek bahwa vektor Bloch r berputar sebesar alpha.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gerbang Hadamard H adalah rotasi pi mengelilingi sumbu n = (1,0,1)/sqrt(2), menukar sumbu z dengan sumbu x. Latihan: Apa hasil dari R_z(2 pi)|psi&gt;? Jawaban: -|psi&gt; (berubah fase global -1, fisik tetap sama).</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian kuantum multi-qubit dikaji di buku Komputasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.2; dari Bab 14.C ke Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 1/2 dalam eksponen rotasi spin-1/2.</p>
  </details>
  <details>
  <summary><h3>E. Volume Dalam Bola Bloch: Keadaan Campuran</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan panjang vektor Bloch ||r|| &lt; 1 dengan ketidakmurnian keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kemurnian Tr(rho^2) = (1 + ||r||^2)/2 dan membedakan titik permukaan dari interior bola.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan campuran maksimal rho = I/2 di pusat bola; batas ketaknegatifan eigenstate (1 +- ||r||)/2 &gt;= 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>rho = (I + r.sigma)/2; ||r|| &lt;= 1; Tr(rho^2) = (1 + ||r||^2)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ubah matriks rapat rho ke vektor Bloch r; (2) hitung panjang ||r||; (3) evaluasi kemurnian dan nilai eigen lambda_+- = (1 +- ||r||)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Campuran klasik 75% |0&gt; dan 25% |1&gt; memiliki rho = diag(0,75, 0,25), r = (0, 0, 0,5), dan kemurnian Tr(rho^2) = 0,75^2 + 0,25^2 = 0,625 = (1+0,25)/2. Latihan: Berapa nilai ||r|| untuk campuran maksimal? Jawaban: 0 (kemurnian 1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Entropi von Neumann dan dekoherensi dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.4; dari Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira vektor Bloch r = (0, 0, 0,5) merepresentasikan suatu keadaan murni.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Operator Densitas dan Dekoherensi Dasar</h2></summary>
<p><strong>Catatan:</strong> Menggeneralisasi konsep vektor keadaan murni ke matriks rapat untuk sistem statistik.</p>
  <details>
  <summary><h3>A. Definisi Matriks Rapat untuk Keadaan Murni dan Campuran</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan rho = sum p_i |psi_i&gt;&lt;psi_i| beserta tiga syarat matematisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi Hermiticity, jejak satu, dan semidefinit positif pada matriks rapat.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat rho = rho^dagger, Tr(rho) = 1, rho &gt;= 0; kriteria kemurnian Tr(rho^2) = 1 vs &lt; 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>rho = sum_i p_i |psi_i&gt;&lt;psi_i| dengan p_i &gt;= 0, sum p_i = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun |psi_i&gt;&lt;psi_i| untuk tiap anggota ansambel; (2) beri bobot p_i dan jumlahkan; (3) uji Tr(rho) = 1 dan Tr(rho^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan murni |+&gt;&lt;+| = [[0,5, 0,5],[0,5, 0,5]] memiliki elemen luar diagonal 0,5 (koherensi) dan Tr(rho^2) = 1, sedangkan campuran 50:50 Z adalah [[0,5, 0],[0, 0,5]] dengan Tr(rho^2) = 0,5. Latihan: Dapatkah dua ansambel berbeda menghasilkan matriks rapat yang sama? Jawaban: Ya (ambigu ansambel kuantum).</p>
  <h4>Batas Cakupan</h4>
  <p>Dinamika persamaan master Lindblad dirujuk ke buku Fisika Kuantum Lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.4; lanjut ke Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap elemen luar diagonal matriks rapat wajib bernilai real.</p>
  </details>
  <details>
  <summary><h3>B. Nilai Ekspektasi dan Evolusi Liouville-von Neumann</h3></summary>
  <p><strong>Catatan:</strong> Menghitung &lt;A&gt; = Tr(rho A) dan dinamika i hbar d rho/dt = [H, rho].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan gerak von Neumann dari persamaan Schrödinger pada keadaan murni.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan von Neumann dengan tanda minus berlawanan dibanding Heisenberg; kekekalan kemurnian di bawah evolusi uniter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;A&gt; = Tr(rho A); i hbar d rho / dt = [H, rho]; rho(t) = U(t) rho(0) U^dagger(t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung turunan d/dt(|psi&gt;&lt;psi|); (2) substitusikan persamaan Schrödinger dan adjoinnya; (3) kenali bentuk komutator [H, rho].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sistem termal seimbang rho = exp(-beta H)/Z, [H, rho] = 0 sehingga matriks rapat stasioner (d rho/dt = 0). Latihan: Apakah evolusi uniter dapat mengubah keadaan campuran menjadi murni? Jawaban: Tidak, karena Tr(U rho U^dagger)^2 = Tr(rho^2) konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Termodinamika kuantum lanjutan tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.4; dari Bab 15.A ke Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda menjadi -[H, rho] saat menyalin persamaan Heisenberg.</p>
  </details>
  <details>
  <summary><h3>C. Partial Trace dan Ruang Subsistem</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh keadaan lokal subsistem A dari keadaan gabungan AB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung reduced density matrix rho_A = Tr_B(rho_{AB}) untuk keadaan terpisah maupun terbelit.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi jejak parsial; munculnya keadaan campuran lokal dari keadaan global murni terbelit (entanglement).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>rho_A = sum_b &lt;b|_B rho_{AB} |b&gt;_B; &lt;A otimes I_B&gt; = Tr_A(rho_A A).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tuliskan rho_{AB} dalam basis tensor |a, b&gt;; (2) jumlahkan elemen diagonal hanya atas indeks b; (3) periksa Tr(rho_A) = 1 dan kemurniannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan Bell |Phi+&gt; = (|00&gt;+|11&gt;)/sqrt(2), partial trace atas B memberi rho_A = 0,5|0&gt;&lt;0| + 0,5|1&gt;&lt;1| = I/2 (campuran maksimal meski global murni!). Latihan: Berapa rho_A untuk keadaan produk |0&gt; otimes |+&gt;? Jawaban: |0&gt;&lt;0| (tetap murni).</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi ukuran keterkaitan penuh dibahas pada buku Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.10; dari Bab 15.B ke Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Berpikir bahwa subsistem dari keadaan global murni pasti juga murni.</p>
  </details>
  <details>
  <summary><h3>D. Entropi von Neumann dan Ukuran Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketidaktahuan klasik/keterkaitan menggunakan S(rho) = -Tr(rho log rho).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung entropi von Neumann dari nilai eigen matriks rapat.</p>
  <h4>Poin bahasan</h4>
  <p>S = -sum lambda_i log_2(lambda_i); S = 0 untuk murni; S_max = log_2(d) untuk campuran maksimal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S(rho) = -sum_i lambda_i log_2(lambda_i) (satuan bit) atau -sum lambda_i ln(lambda_i) (nat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cari nilai eigen lambda_i dari rho; (2) abaikan suku lambda_i = 0 dengan konvensi 0 log 0 = 0; (3) jumlahkan -lambda_i log_2(lambda_i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk keadaan Bell |Phi+&gt;, rho_A = I/2 memiliki lambda_1 = lambda_2 = 0,5 sehingga S(rho_A) = -2(0,5 log_2 0,5) = 1 bit (keterkaitan maksimal dua qubit). Latihan: Berapa S(rho) jika rho = diag(1, 0, 0)? Jawaban: 0 bit (keadaan murni).</p>
  <h4>Batas Cakupan</h4>
  <p>Entropi relatif dan ketidaksamaan subaditivitas kuat di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.4; dari Bab 15.C ke Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil logaritma elemen diagonal matriks rapat secara langsung padahal rho belum didiagonalisasi.</p>
  </details>
  <details>
  <summary><h3>E. Dekoherensi: Hilangnya Elemen Luar Diagonal</h3></summary>
  <p><strong>Catatan:</strong> Memahami transisi kuantum ke klasik akibat interaksi dengan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana peluruhan koherensi off-diagonal mengubah superposisi murni menjadi campuran statistik.</p>
  <h4>Poin bahasan</h4>
  <p>Kanal phase damping; peluruhan exp(-gamma t) pada elemen rho_{01}; bertahannya populasi diagonal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>rho(t) = [[p, c e^(-gamma t)],[c* e^(-gamma t), 1-p]].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pertahankan elemen diagonal rho_{00}, rho_{11}; (2) kalikan elemen luar diagonal dengan faktor peluruhan e^(-gamma t); (3) periksa batas t -&gt; inf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan awal |+&gt;&lt;+| (p=0,5, c=0,5), saat t &gt;&gt; 1/gamma matriks rapat meluruh menjadi diag(0,5, 0,5) sehingga interferensi X hilang total sementara distribusi Z tetap 50:50. Latihan: Berapa kemurnian Tr(rho^2) pada t = 0 dibanding t -&gt; inf? Jawaban: Turun dari 1 menjadi 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Model lingkungan Caldeira-Leggett penuh dibahas pada buku Sistem Kuantum Terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.4; dari Bab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dekoherensi fase mengubah peluang pengukuran di basis energi Z.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Prinsip Ketidakpastian Umum (Robertson-Schrödinger)</h2></summary>
<p><strong>Catatan:</strong> Menurunkan batas bawah hasil kali deviasi standar dari geometri ruang Hilbert.</p>
  <details>
  <summary><h3>A. Penurunan Ketidaksamaan Robertson dari Cauchy-Schwarz</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan delta A delta B &gt;= |&lt;[A, B]&gt;|/2 untuk sembarang dua observable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan ketidaksamaan Robertson menggunakan operator pergeseran dA = A - &lt;A&gt; dan Cauchy-Schwarz.</p>
  <h4>Poin bahasan</h4>
  <p>Pecahan Hermitian dan anti-Hermitian dari dA dB; implikasi untuk operator tak komut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>delta A * delta B &gt;= (1/2) |&lt;[A, B]&gt;|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan |f&gt; = (A - &lt;A&gt;)|psi&gt; dan |g&gt; = (B - &lt;B&gt;)|psi&gt;; (2) terapkan ||f||^2 ||g||^2 &gt;= |&lt;f|g&gt;|^2 &gt;= (Im&lt;f|g&gt;)^2; (3) identifikasi 2i Im&lt;f|g&gt; = &lt;[A,B]&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A = sigma_x dan B = sigma_y pada |0&gt;, delta sigma_x = 1, delta sigma_y = 1, dan |&lt;2i sigma_z&gt;|/2 = |2|/2 = 1 (batas minimum tepat tercapai!). Latihan: Apa batas Robertson untuk [sigma_x, sigma_y] pada keadaan |+&gt;? Jawaban: |&lt;2i sigma_z&gt;|/2 = 0 (batas trivial karena &lt;sigma_z&gt; = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ketidakpastian entropik tidak menjadi bahasan utama.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.5; Sakurai dan Napolitano (2020), Bab 1.4; lanjut ke Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa batas bawah Robertson = 0 menjamin kedua observable dapat diukur pasti bersama.</p>
  </details>
  <details>
  <summary><h3>B. Suku Kovarians dan Bentuk Schrödinger yang Lebih Ketat</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan suku antikomutator simetris untuk memperketat batas bawah ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan suku (1/2)&lt;{dA, dB}&gt; yang berasal dari bagian real &lt;f|g&gt;.</p>
  <h4>Poin bahasan</h4>
  <p>Batas bawah lengkap (delta A)^2 (delta B)^2 &gt;= |&lt;[A,B]&gt;|^2/4 + |&lt;{dA, dB}&gt;|^2/4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(delta A)^2 (delta B)^2 &gt;= (1/4)|&lt;[A, B]&gt;|^2 + (1/4)|&lt;{dA, dB}&gt;|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pertahankan kedua bagian Re&lt;f|g&gt; dan Im&lt;f|g&gt; dalam Cauchy-Schwarz; (2) nyatakan 2 Re&lt;f|g&gt; = &lt;{dA, dB}&gt;; (3) evaluasi kedua suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket gelombang Gaussian yang sedang melebar seiring waktu memiliki korelasi posisi-momentum tak nol (&lt;{dx, dp}&gt; != 0), sehingga melampaui hbar/2 namun tetap memenuhi persamaan Schrödinger secara eksak. Latihan: Kapan batas Robertson dan Schrödinger bernilai sama? Jawaban: Saat kovarians &lt;{dA, dB}&gt; = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan tertekan (squeezed states) penuh dibahas di Buku 21 dan Optika Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.4; dari Bab 16.A ke Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan minimum Schrödinger harus memiliki korelasi posisi-momentum nol.</p>
  </details>
  <details>
  <summary><h3>C. Syarat Keadaan Ketidakpastian Minimum</h3></summary>
  <p><strong>Catatan:</strong> Menemukan keadaan |psi&gt; yang tepat menyaturasi ketidaksamaan Robertson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan diferensial (A - &lt;A&gt;)|psi&gt; = i lambda (B - &lt;B&gt;)|psi&gt; dengan lambda real.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi kesamaan Cauchy-Schwarz |f&gt; = c|g&gt;; syarat c imajiner murni (Re&lt;f|g&gt; = 0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(A - &lt;A&gt;)|psi&gt; = i lambda (B - &lt;B&gt;)|psi&gt; dengan lambda in R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan syarat kesamaan |f&gt; = c|g&gt;; (2) paksa Re&lt;f|g&gt; = 0 sehingga c = i lambda; (3) selesaikan persamaan eigen atau diferensial yang dihasilkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A = x dan B = p, persamaan (x - x_0) psi = lambda hbar d psi/dx (setelah faktor i) langsung menghasilkan solusi paket Gaussian! Latihan: Apa hubungan antara lambda dengan delta x dan delta p? Jawaban: |lambda| = delta x / delta p.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi keadaan koheren Glauber dirinci di Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.5; dari Bab 16.B ke Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa c harus imajiner murni agar batas Robertson tepat tercapai.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian Tiga Komponen Momentum Sudut</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan ketidaksamaan Robertson pada [L_x, L_y] = i hbar L_z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas delta L_x delta L_y &gt;= (hbar/2)|&lt;L_z&gt;| dan implikasi fisis untuk eigenstate L_z.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan |l, m&gt;: &lt;L_x&gt; = &lt;L_y&gt; = 0 dan delta L_x = delta L_y = hbar sqrt((l(l+1)-m^2)/2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>delta L_x * delta L_y &gt;= (hbar/2) |&lt;L_z&gt;|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusikan komutator siklik momentum sudut ke Robertson; (2) hitung ekspektasi L_x^2 + L_y^2 = L^2 - L_z^2; (3) uji pada keadaan |l, m=+-l&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk keadaan ekstrem |l, m=l&gt;, delta L_x = delta L_y = hbar sqrt(l/2), sehingga hasil kalinya hbar^2 l / 2 tepat sama dengan (hbar/2)|&lt;L_z&gt;| (saturasi!). Latihan: Bagaimana untuk |l=1, m=0&gt;? Jawaban: delta L_x = delta L_y = hbar, batas bawah 0 (tidak saturasi).</p>
  <h4>Batas Cakupan</h4>
  <p>Penambahan momentum sudut Clebsch-Gordan dirujuk ke buku Momentum Sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.3; dari Bab 16.C ke Bab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keadaan l=1, m=0 memiliki delta L_x = 0 karena &lt;L_z&gt; = 0.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi Ketidaksamaan pada Sistem Fisik Nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi energi titik nol dan ukuran atom hidrogen secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan delta x * delta p ~ hbar untuk menaksir skala energi minimum tanpa memecahkan PDB.</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi energi dasar osilator harmonik; estimasi radius Bohr atom hidrogen; alasan atom tidak runtuh ke inti.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E(r) ~ hbar^2 / (2 m r^2) - e^2 / (4 pi eps_0 r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ganti p ~ hbar/r pada energi kinetik; (2) minimalkan fungsi E(r) terhadap r; (3) bandingkan hasil dengan nilai eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Minimisasi E(r) = hbar^2/(2 m r^2) - e^2/(4 pi eps_0 r) menghasilkan r_min = 4 pi eps_0 hbar^2 / (m e^2) = a_0 = 0,0529 nm dan E_min = -13,6 eV (tepat eksak!). Latihan: Bagaimana energi titik nol osilator harmonik dari estimasi delta x delta p = hbar/2? Jawaban: E_min = hbar omega / 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hitung eksak atom hidrogen dibahas terpisah pada buku Fisika Atom.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.5; dari Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa estimasi ketidakpastian hanya memberi orde besaran kecuali pada sistem kuadratik tertentu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ruang Produk Tensor dan Sistem Komposit</h2></summary>
<p><strong>Catatan:</strong> Membangun ruang Hilbert gabungan untuk dua atau lebih partikel kuantum.</p>
  <details>
  <summary><h3>A. Definisi Ruang Produk Tensor H_A otimes H_B</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua ruang Hilbert menjadi satu ruang berdimensi perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis vektor basis produk |a&gt; otimes |b&gt; = |a, b&gt; dan menghitung hasil kali dalam gabungannya.</p>
  <h4>Poin bahasan</h4>
  <p>Kelinearan ganda tensor; basis orthonormal gabungan; perkalian dimensi d_A d_B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;a', b'|a, b&gt; = &lt;a'|a&gt;_A &lt;b'|b&gt;_B; dim(H_A otimes H_B) = dim(H_A) dim(H_B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih basis {|a&gt;} di H_A dan {|b&gt;} di H_B; (2) pasangkan semua kombinasi terurut |a, b&gt;; (3) gunakan produk Kronecker untuk vektor kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika |0&gt; = [1,0]^T dan |+&gt; = [1,1]^T/sqrt(2), maka |0&gt; otimes |+&gt; = [1/sqrt(2), 1/sqrt(2), 0, 0]^T in C^4. Latihan: Berapa dimensi ruang Hilbert 3 qubit? Jawaban: 2^3 = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang simetris/antisimetris partikel identik dibahas pada Bab 17.E.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.10; lanjut ke Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dimensi subsistem alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>B. Operator Produk Tensor dan Komutativitas Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan operator lokal A otimes I dan I otimes B pada keadaan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung aksi (A otimes B)|u, v&gt; = (A|u&gt;) otimes (B|v&gt;) dan menunjukkan [A otimes I, I otimes B] = 0.</p>
  <h4>Poin bahasan</h4>
  <p>Produk Kronecker matriks; aturan perkalian (A otimes B)(C otimes D) = (AC) otimes (BD); independensi operator berbeda subsistem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(A otimes B)(C otimes D) = (AC) otimes (BD); Tr(A otimes B) = Tr(A) Tr(B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan faktor subsistem A bersama A dan B bersama B; (2) bentuk matriks blok 4x4 (untuk 2 qubit) via Kronecker; (3) uji komutator operator lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Operator X otimes Z pada |01&gt; memberi (X|0&gt;) otimes (Z|1&gt;) = |1&gt; otimes (-|1&gt;) = -|11&gt;. Latihan: Hitung Tr(Z otimes I). Jawaban: Tr(Z) Tr(I) = 0 x 2 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hamiltonian interaksi Heisenberg J sigma_1.sigma_2 dikaji di buku Magnetisme.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.10; dari Bab 17.A ke Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan urutan indeks saat menghitung produk Kronecker matriks non-diagonal.</p>
  </details>
  <details>
  <summary><h3>C. Keadaan Terpisah (Separable) vs Terbelit (Entangled)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keadaan produk |phi&gt;|chi&gt; dari superposisi tak terfaktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah suatu keadaan 2-qubit murni terbelit menggunakan determinan matriks koefisien.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat separabilitas c_{00} c_{11} - c_{01} c_{10} = 0; empat keadaan Bell orthonormal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|psi&gt; = sum c_{ij} |i, j&gt; separable iff det(C) = 0 (rank matriks koefisien C = 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun koefisien c_{ij} ke matriks 2x2 C; (2) hitung det(C); (3) jika det(C) = 0 maka produk, jika tidak maka terbelit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan |psi&gt; = (|00&gt; + |01&gt; + |10&gt; + |11&gt;)/2 memiliki C = 0,5[[1,1],[1,1]] dengan det(C) = 0 sehingga separable (|+&gt;|+&gt;). Sebaliknya |Phi+&gt; memberi C = diag(1,1)/sqrt(2) dengan det(C) = 0,5 != 0 (terbelit maksimal). Latihan: Apakah (|00&gt; + |10&gt;)/sqrt(2) terbelit? Jawaban: Tidak, dapat difaktorkan menjadi |+&gt;|0&gt;.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria PPT Peres-Horodecki untuk keadaan campuran dirujuk ke buku Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.10; dari Bab 17.B ke Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap keadaan yang terdiri dari beberapa suku |ij&gt; pasti terbelit.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi Schmidt untuk Keadaan Bipartit Murni</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan sembarang keadaan komposit murni dalam bentuk jumlah diagonal tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan dekomposisi nilai singular (SVD) matriks koefisien C ke bentuk Schmidt.</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan Schmidt r_S; kekekalan koefisien lambda_k &gt;= 0; kriteria keterkaitan r_S &gt; 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|psi&gt; = sum_{k=1}^{r_S} lambda_k |u_k&gt;_A |v_k&gt;_B dengan sum lambda_k^2 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun matriks koefisien C_{ij}; (2) hitung SVD C = U Sigma V^dagger; (3) ambil nilai singular sebagai lambda_k dan kolom U, V* sebagai basis Schmidt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan |Psi-&gt; = (|01&gt; - |10&gt;)/sqrt(2) memiliki koefisien Schmidt lambda_1 = lambda_2 = 1/sqrt(2) (r_S = 2), sehingga entropi keterkaitannya 1 bit. Latihan: Berapa bilangan Schmidt r_S untuk keadaan separable? Jawaban: Tepat 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Generalisasi tiga partikel (GHZ vs W) tidak selalu memiliki dekomposisi Schmidt.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.10; dari Bab 17.C ke Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan Schmidt bergantung pada pemilihan basis lokal A atau B (padahal invarian uniter lokal).</p>
  </details>
  <details>
  <summary><h3>E. Partikel Identik: Simetrisasi Boson dan Antisimetrisasi Fermion</h3></summary>
  <p><strong>Catatan:</strong> Membatasi ruang produk tensor menjadi subruang simetris atau antisimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun keadaan dua boson (simetris) dan dua fermion (antisimetris / determinan Slater).</p>
  <h4>Poin bahasan</h4>
  <p>Operator tukar P_{12}; larangan Pauli untuk fermion; keadaan singlet spin dan triplet spin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|psi_S&gt; = (|ab&gt; + |ba&gt;)/sqrt(2) (a != b); |psi_A&gt; = (|ab&gt; - |ba&gt;)/sqrt(2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa jenis partikel (boson vs fermion); (2) terapkan operator simetrisasi S atau antisimetrisasi A; (3) normalisasi ulang (perhatikan kasus a = b untuk boson).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua fermion identik pada keadaan dasar spin berbeda menempati fungsi ruang simetris phi_0(x_1) phi_0(x_2) dikalikan spin singlet antisimetris (|up down&gt; - |down up&gt;)/sqrt(2). Latihan: Apa hasil jika dua fermion mencoba menempati keadaan kuantum |a&gt; yang sama? Jawaban: |aa&gt; - |aa&gt; = 0 (Prinsip Larangan Pauli).</p>
  <h4>Batas Cakupan</h4>
  <p>Formalisme kuantisasi kedua ruang Fock dirujuk ke buku Teori Kuantum Medan.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 5.1; dari Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 1/sqrt(2) pada keadaan simetris a != b, atau memakainya saat a = b.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Konsep dan Peta Postulat Mekanika Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menutup Buku 25 dengan merangkum keenam postulat mekanika kuantum dalam bahasa Hilbert.</p>
  <details>
  <summary><h3>A. Postulat 1 dan 2: Keadaan dan Observable</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis peran ruang Hilbert untuk vektor keadaan dan operator Hermitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum postulat keadaan (sinar di H) dan postulat observable (operator self-adjoint).</p>
  <h4>Poin bahasan</h4>
  <p>Kesesuaian semua bab sebelumnya; alasan bilangan kompleks dan sifat self-adjoint.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan: sinar |psi&gt; in H; Observable: A = A^dagger pada domain D(A) padat di H.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ruang Hilbert sistem H; (2) definisikan seluruh operator observable dasar; (3) verifikasi relasi komutasi kanonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada partikel 1D, H = L^2(R), x dan p adalah observable self-adjoint dengan [x, p] = i hbar. Latihan: Mengapa operator non-Hermitian tidak mewakili besaran terukur standar? Jawaban: Nilai eigennya dapat kompleks dan eigenstate-nya tidak dijamin orthogonal.</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi POVM umum dibahas sekilas di buku Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 4.1; Sakurai dan Napolitano (2020), Bab 1.2-1.4; lanjut ke Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa dua ket yang berbeda faktor fase global e^(i alpha) mewakili keadaan fisik yang identik.</p>
  </details>
  <details>
  <summary><h3>B. Postulat 3 dan 4: Probabilitas Born dan Kolaps Proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis aturan Born dan pembaruan keadaan pasca-pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan hasil kali dalam Dirac ke probabilitas terukur dan proyektor Lüders.</p>
  <h4>Poin bahasan</h4>
  <p>P(a) = &lt;psi|P_a|psi&gt;; pembaruan |psi'&gt; = P_a|psi&gt;/sqrt(P(a)); pengukuran degenerat vs non-degenerat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P(a) = ||P_a|psi&gt;||^2; |psi&gt; -&gt; P_a|psi&gt; / ||P_a|psi&gt;||.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk proyektor spektral P_a untuk hasil ukur a; (2) hitung peluang P(a) = &lt;psi|P_a|psi&gt;; (3) normalisasi ulang proyeksi untuk keadaan pasca-ukur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 2 qubit |psi&gt; = (|00&gt; + |01&gt; + |11&gt;)/sqrt(3), mengukur qubit pertama sebagai 0 memakai P_0 otimes I memberi peluang 2/3 dan keadaan pasca-ukur (|00&gt;+|01&gt;)/sqrt(2). Latihan: Apa yang salah jika seseorang meruntuhkan keadaan ke |00&gt; saja? Jawaban: Menghancurkan koherensi subruang degenerat (aturan Lüders mewajibkan proyeksi subruang).</p>
  <h4>Batas Cakupan</h4>
  <p>Diskusi interpretasi pengukuran (Copenhagen, Many-Worlds) di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.4; Griffiths dan Schroeter (2018), Bab 3.4; dari Bab 18.A ke Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan non-degenerat |a&gt;&lt;a| ketika hasil ukur a memiliki degenerasi lebih dari 1.</p>
  </details>
  <details>
  <summary><h3>C. Postulat 5 dan 6: Evolusi Uniter dan Sistem Komposit</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan dinamika waktu Schrödinger dan aturan produk tensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan evolusi uniter U(t) = exp(-iHt/hbar) dan komposisi H_A otimes H_B.</p>
  <h4>Poin bahasan</h4>
  <p>Konservasi norma ||psi(t)|| = ||psi(0)||; reversibilitas waktu uniter; jembatan menuju buku lanjutan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>i hbar d|psi&gt;/dt = H|psi&gt;; H_{AB} = H_A otimes I_B + I_A otimes H_B + H_{int}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bangun Hamiltonian total H pada ruang tensor; (2) bentuk operator uniter U(t) untuk H bebas waktu; (3) terapkan pada |psi(0)&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Norma tetap lestari karena d/dt &lt;psi|psi&gt; = (1/i hbar)&lt;psi|(H - H^dagger)|psi&gt; = 0 berkat Hermiticity H. Latihan: Apakah H_{int} = 0 memungkinkan keadaan awal produk menjadi terbelit? Jawaban: Tidak, U(t) terfaktorisasi menjadi U_A(t) otimes U_B(t).</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi gangguan non-Hermitian atau peluruhan terbuka berada di luar lingkup.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 4.2-4.3; dari Bab 18.B ke Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan e^(-iHt/hbar) langsung ketika H bergantung pada waktu (memerlukan time-ordering).</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku Lain dalam Rumpun Fisika Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan posisi Buku 25 terhadap Buku 20, 21, 22, dan teori kuantum medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengorganisasi urutan baca pembaca dari fondasi ruang Hilbert menuju aplikasi lanjut.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan ke Osilator Harmonik (Buku 21), Scattering (Buku 20), Grid Finit (Buku 22), dan Teori Kuantum Medan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta prasyarat: Buku 25 -&gt; {Buku 20, 21, 22} -&gt; Teori Kuantum Medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan bahasa bra-ket dan teorema spektral untuk Buku 21; (2) gunakan basis kontinu |k&gt; untuk Buku 20; (3) gunakan aproksimasi matriks terpotong untuk Buku 22.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan koheren |alpha&gt; di Buku 21 adalah superposisi tak hingga eigenstate |n&gt; ruang Hilbert osilator harmonik yang bersifat overcomplete. Latihan: Buku mana yang mengkaji diskritisasi ruang L^2 menjadi kisi finit? Jawaban: Buku 22.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang materi teknis hamburan maupun solver matriks grid finit.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1-4; Sakurai dan Napolitano (2020), Bab 1-3; dari Bab 18.C ke Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke metode aproksimasi lanjut sebelum mantap dalam manipulasi bra-ket dan proyeksi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Mandiri Ruang Hilbert dan Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar verifikasi akhir untuk pembaca dalam setiap soal mekanika kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengumpulkan pemeriksaan wajib dari seluruh 18 bab ke dalam satu daftar periksa operasional.</p>
  <h4>Poin bahasan</h4>
  <p>Validasi normalisasi, konjugat kompleks, Hermiticity, batas domain, komutator, dan keterkaitan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist 6 poin: [1] Norma=1; [2] Fase relatif; [3] Hermitian; [4] Domain; [5] Sum P_n=I; [6] Sum prob=1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Normalisasi vektor dan cek fase relatif; (2) uji Hermiticity dan syarat batas domain; (3) cek jumlah probabilitas di basis baru tepat 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum melaporkan probabilitas akhir P(a) pada soal qubit 2-tingkat, selalu periksa 0 &lt;= P(a) &lt;= 1 dan P(a) + P(not a) = 1. Latihan: Pemeriksaan cepat apa yang dapat mendeteksi kesalahan konjugat kompleks pada &lt;u|v&gt;? Jawaban: Periksa &lt;u|v&gt; == &lt;v|u&gt;*.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh rangkaian Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3; Sakurai dan Napolitano (2020), Bab 1; Shankar (1994), Bab 1 &amp; 4; dari Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan hasil akhir perhitungan matriks tanpa menguji apakah Tr(rho) = 1 atau sum |c_n|^2 = 1.</p>
  </details>
</details>


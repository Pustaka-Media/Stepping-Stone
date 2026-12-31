<h1>Osilator Harmonik Kuantum: Dari Foton ke Fonon</h1>

<h2>Daftar Bab Buku 21</h2>
<p><strong>Bidang / Cabang / Rumpun:</strong> 03. FISIKA / 04. Fisika Kuantum / Metode Hampiran dan Aplikasi Mekanika Kuantum</p>
<p><strong>Batas Cakupan:</strong> Solusi ladder operators a dan a^dagger; energi (n+1/2) hbar omega; operator number N; nilai harap x, p, dan teorema virial; metode analitik polinomial Hermite; evolusi waktu dan keadaan koheren; tingkat Landau; metode perturbasi anharmonik &amp; WKB; serta aplikasi foton di cavity dan pengantar fonon di padatan. TIDAK membahas fonon di kristal 3D secara detail (cabang Fisika Zat Padat dan Material).</p>

<h2>Daftar Rujukan Utama</h2>
<ul>
<li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). Introduction to Quantum Mechanics (ed. ke-3). Cambridge University Press.</li>
<li>Sakurai, J. J., &amp; Napolitano, J. (2020). Modern Quantum Mechanics (ed. ke-3). Cambridge University Press.</li>
<li>Shankar, R. (1994). Principles of Quantum Mechanics (ed. ke-2). Plenum Press / Springer.</li>
</ul>

<details>
<summary><h2>Bab 1: Peta Buku, Osilator Harmonik, dan Kuantisasi Energi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menempatkan osilator harmonik kuantum sebagai model universal dari getaran molekul hingga foton dan fonon.</p>
  <details>
  <summary><h3>A. Mengapa Osilator Harmonik Muncul di Mana-Mana</h3></summary>
  <p><strong>Catatan:</strong> Ekspansi Taylor di sekitar minimum potensial</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara matematis mengapa setiap potensial halus di sekitar titik setimbang menyerupai parabola harmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Pendekatan V(x) ~ V(x_0) + (1/2) V''(x_0)(x - x_0)^2; peran pada fisika atom, molekul, optika kuantum, dan zat padat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta pegas efektif k_eff = V''(x_0) (N/m); frekuensi sudut omega = sqrt(k_eff / m) (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cari titik minimum V'(x_0) = 0; (2) hitung turunan kedua V''(x_0) &gt; 0; (3) tentukan omega = sqrt(V''(x_0)/m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Molekul HCl memiliki k_eff = 516 N/m dan massa tereduksi mu = 1,627e-27 kg sehingga omega = 5,63e14 rad/s (energi kuantum hbar omega = 0,371 eV). Latihan: Jika massa tereduksi digandakan menjadi 2 mu pada k_eff sama, berapa faktor perubahan omega? Jawaban: Turun menjadi 1/sqrt(2) = 0,707 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suku anharmonik kuat yang memicu disosiasi ikatan (disinggung di Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3; Sakurai dan Napolitano (2020), Bab 2.3. Melanjutkan Buku 20 menuju Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan pendekatan harmonik jauh dari titik setimbang tempat turunan ketiga dan keempat sudah besar.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Notasi Operator Tangga dan Variabel Tak Berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan a, a^dagger, N, xi, dan satuan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan konvensi simbol untuk metode aljabar (ladder operator) dan metode analitik (polinomial Hermite).</p>
  <h4>Poin bahasan</h4>
  <p>Variabel xi = sqrt(m omega / hbar) x; operator anihilasi a dan kreasi a^dagger; operator jumlah N = a^dagger a.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a = sqrt(m omega / (2 hbar)) (x + i p / (m omega)); [a, a^dagger] = 1; skala panjang x_0 = sqrt(hbar / (m omega)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung panjang karakteristik x_0; (2) nyatakan posisi x = x_0 xi; (3) konversi semua energi ke kelipatan hbar omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk elektron terperangkap di frekuensi omega = 1,0e15 rad/s, panjang karakteristik osilator adalah x_0 = sqrt(1,055e-34 / 9,109e-16) = 0,340 nm. Latihan: Berapa nilai x_0 jika omega diperbesar 4 kali? Jawaban: 0,170 nm (setengahnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan satuan natural hbar = 1 secara tercampur dengan SI.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3; Griffiths dan Schroeter (2018), Bab 2.3.1. Menuju perbandingan klasik Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa operator a dan a^dagger bersifat non-Hermitian sehingga bukan observabel langsung.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Osilator Klasik dan Osilator Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Spektrum diskrit dan energi titik nol</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan distribusi probabilitas kuantum |psi_n(x)|^2 terhadap probabilitas klasik di dalam sumur parabola.</p>
  <h4>Poin bahasan</h4>
  <p>Energi kontinu klasik vs diskrit E_n = (n + 1/2) hbar omega; penetrasi terowongan melewati titik balik klasik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo klasik A = sqrt((2n + 1) hbar / (m omega)); probabilitas klasik P_kl(x) = 1 / (pi sqrt(A^2 - x^2)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung amplitudo titik balik A untuk bilangan kuantum n; (2) bandingkan simpul |psi_n|^2 terhadap P_kl(x); (3) periksa batas korespondensi n &gt;&gt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 0 (keadaan dasar), puncak probabilitas kuantum berada di tengah x = 0, sedangkan probabilitas klasik justru paling kecil di x = 0 dan memuncak di tepi x = +/- A. Latihan: Berapa persen energi titik nol dibanding energi total pada n = 1? Jawaban: (0,5 / 1,5) = 33,3%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi mekanika klasik berbasis koordinat sudut-aksi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2; Shankar (1994), Bab 7.3. Menuju satuan energi Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira partikel kuantum pada n = 0 paling sering berada di tepi titik balik seperti bandul klasik.</p>
  </details>
  <details>
  <summary><h3>D. Satuan Energi Foton, Fonon, dan Orde Besar Nyata</h3></summary>
  <p><strong>Catatan:</strong> Konversi hbar omega dalam eV, meV, dan cm^-1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kuantum energi getaran untuk sistem molekul, fonon padatan, dan foton rongga optik.</p>
  <h4>Poin bahasan</h4>
  <p>Skala getaran molekul (~0,1-0,5 eV), fonon akustik/optik (~10-100 meV), foton tampak (~2 eV), dan foton gelombang mikro (~20 ueV).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1 eV = 1,602e-19 J; hbar = 6,582e-16 eV s; konversi suhu ekuivalen T_eq = hbar omega / k_B (K).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung E = hbar omega dalam joule; (2) bagi dengan 1,602e-19 untuk eV; (3) bagi dengan k_B = 8,617e-5 eV/K untuk suhu karakteristik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mode gelombang mikro f = 5,0 GHz pada cavity superkonduktor memiliki hbar omega = 20,7 ueV (suhu ekuivalen 0,24 K) sehingga pada suhu ruang 300 K terisi rata-rata ~1250 foton termal. Latihan: Berapa suhu ekuivalen fonon berenergi 25,8 meV? Jawaban: 300 K.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektroskopi Raman lengkap (cabang Fisika Atom, Molekul, dan Optik).</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.1. Menuju motivasi kuantisasi medan Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua osilator kuantum berada di keadaan dasar pada suhu kamar tanpa mengecek rasio hbar omega / (k_B T).</p>
  </details>
  <details>
  <summary><h3>E. Dari Osilator Mekanis ke Kuanta Medan (Foton dan Fonon)</h3></summary>
  <p><strong>Catatan:</strong> Analogi tunggal Hamiltonian kuadratik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana setiap mode normal elektromagnetik atau getaran kisi kristal berperilaku identik dengan satu osilator harmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Penggantian posisi x menjadi koordinat normal kisi Q_k (fonon) atau kuadratur medan q_k (foton).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hamiltonian mode H_k = hbar omega_k (a_k^dagger a_k + 1/2); jumlah kuanta n_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Uraikan medan atau kisi ke dalam mode normal Fourier; (2) identifikasi frekuensi mode omega_k; (3) terapkan operator tangga independen pada tiap mode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sebuah mode rongga optik menyimpan n = 100 foton pada lambda = 1000 nm (hbar omega = 1,24 eV), total energi eksitasinya di atas vakum adalah 124 eV. Latihan: Apa nama kuanta energi untuk getaran elastis kisi padatan? Jawaban: Fonon.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori pita fonon kristal 3D rinci berada di cabang Fisika Zat Padat dan Material.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3 dan Bab 7.11. Menuju peta 18 bab Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fonon adalah partikel materi fundamental yang memiliki massa diam seperti elektron.</p>
  </details>
  <details>
  <summary><h3>F. Peta Blok 18 Bab Buku 21</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur empat blok dari aljabar tangga ke foton &amp; fonon</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan panduan belajar sistematis sepanjang 18 bab dan 91 subbab.</p>
  <h4>Poin bahasan</h4>
  <p>Blok I Metode Aljabar &amp; Operator Tangga (Bab 1-5, 26 subbab); Blok II Metode Analitik, Hermite, &amp; Dinamika (Bab 6-10, 25 subbab); Blok III Osilator 2D/3D, Keadaan Koheren, &amp; Perturbasi (Bab 11-14, 20 subbab); Blok IV Aplikasi Foton di Cavity, Fonon di Padatan, &amp; Sintesis (Bab 15-18, 20 subbab).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total 18 bab, 91 subbab (Bab 1: A-F; Bab 2-18: A-E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Mulai dari Blok I untuk menguasai komutator [a, a^dagger] = 1; (2) pelajari Blok II untuk polinomial Hermite dan ketidakpastian; (3) terapkan di Blok III-IV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca fisika optik dapat memfokuskan perhatian pada Bab 2, Bab 3, Bab 12 (keadaan koheren), dan Bab 16 (foton di cavity). Latihan: Di blok mana aplikasi fonon pada padatan dibahas? Jawaban: Blok IV (Bab 17).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail struktur kristal fonon (ranah Fisika Zat Padat dan Material).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3; Sakurai dan Napolitano (2020), Bab 2.3; Shankar (1994), Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal polinomial Hermite sebelum memahami manipulasi jauh lebih cepat melalui operator tangga Bab 2-4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Metode Aljabar: Operator Tangga a dan a^dagger</h2></summary>
<p><strong>Catatan:</strong> Menurunkan seluruh spektrum energi osilator harmonik tanpa menyelesaikan persamaan diferensial.</p>
  <details>
  <summary><h3>A. Faktorisasi Hamiltonian dengan Operator a dan a^dagger</h3></summary>
  <p><strong>Catatan:</strong> Bentuk H = hbar omega (a^dagger a + 1/2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memfaktorkan penjumlahan kuadrat p^2 + m^2 omega^2 x^2 menjadi perkalian operator non-komutatif.</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta komutator [x, p] = i hbar memunculkan suku tambahan 1/2 hbar omega; pembuktian [a, a^dagger] = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a_pm = sqrt(1 / (2 hbar m omega)) (m omega x -/+ i p); H = hbar omega (a^dagger a + 1/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan a^dagger a; (2) pisahkan suku x^2, p^2, dan komutator i[x, p] = -hbar; (3) bagi dengan 2 hbar m omega lalu susun ulang menjadi H.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung [a, a^dagger] memberi (1/(2 hbar m omega)) (-2 i m omega [x, p]) = 1,00 eksak. Latihan: Apa hasil komutator [a, a]? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas generalisasi operator tangga supersimetris (SUSY QM).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1; Sakurai dan Napolitano (2020), Bab 2.3.1. Berlanjut ke aksi naik-turun Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan a dan a^dagger seperti bilangan biasa sehingga menghilangkan suku +1/2 dari komutator.</p>
  </details>
  <details>
  <summary><h3>B. Komutator [H, a] = -hbar omega a dan [H, a^dagger] = +hbar omega a^dagger</h3></summary>
  <p><strong>Catatan:</strong> Bukti efek menaikkan dan menurunkan energi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika |psi&gt; memiliki energi E, maka a^dagger |psi&gt; memiliki energi E + hbar omega dan a|psi&gt; memiliki E - hbar omega.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan identitas [AB, C] = A[B, C] + [A, C]B; interpretasi tangga beranak tangga seragam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta E = hbar omega (J atau eV); operator tangga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi H (a^dagger |E&gt;) = (a^dagger H + hbar omega a^dagger)|E&gt;; (2) tarik |E&gt; sebagai eigenstate; (3) simpulkan nilai eigen baru E + hbar omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika keadaan |psi&gt; berenergi E = 3,5 hbar omega, maka a^dagger |psi&gt; berenergi 4,5 hbar omega dan a^2 |psi&gt; berenergi 1,5 hbar omega. Latihan: Berapa energi dari (a^dagger)^3 a |psi&gt;? Jawaban: 5,5 hbar omega.</p>
  <h4>Batas Cakupan</h4>
  <p>Normalisasi faktor sqrt(n) dihitung pada Bab 3.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1. Menuju keadaan dasar Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa urutan tanda minus pada [H, a] = -hbar omega a.</p>
  </details>
  <details>
  <summary><h3>C. Keberadaan Keadaan Dasar a|0&gt; = 0 dan Energi Titik Nol</h3></summary>
  <p><strong>Catatan:</strong> Batas bawah E_0 = (1/2) hbar omega</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tangga energi wajib berhenti di bawah agar tidak melanggar syarat energi positif.</p>
  <h4>Poin bahasan</h4>
  <p>Pertidaksamaan &lt;H&gt; &gt;= 0; penyelesaian persamaan diferensial orde pertama a psi_0(x) = 0 menghasilkan fungsi Gaussian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>psi_0(x) = (m omega / (pi hbar))^(1/4) exp(-m omega x^2 / (2 hbar)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan a psi_0 = 0; (2) ubah p -&gt; -i hbar d/dx; (3) integralkan d(psi_0)/dx = -(m omega/hbar) x psi_0 dan normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan dasar x_0 = 0,20 nm, nilai puncak probabilitas di x = 0 adalah |psi_0(0)|^2 = 1/(sqrt(pi) x_0) = 2,821 nm^-1. Latihan: Berapa lebar simpangan baku posisi Delta x pada keadaan dasar? Jawaban: x_0 / sqrt(2) = 0,141 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Keterkaitan energi titik nol dengan prinsip ketidakpastian dibahas di Bab 5.B.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1; Sakurai dan Napolitano (2020), Bab 2.3.1. Menuju spektrum E_n Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi dasar osilator harmonik dapat bernilai nol seperti sumur klasik diam.</p>
  </details>
  <details>
  <summary><h3>D. Spektrum Energi Diskrit E_n = (n + 1/2) hbar omega</h3></summary>
  <p><strong>Catatan:</strong> Penomoran n = 0, 1, 2, ...</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan seluruh spektrum energi osilator harmonik satu dimensi secara eksklusif dari keadaan dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Aksi berulang a^dagger pada |0&gt;; sifat jarak antar tingkat seragam; non-degenerasi di 1D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n = 0, 1, 2, ... (bilangan kuantum utama); E_n = (n + 1/2) hbar omega.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Mulai dari E_0 = (1/2) hbar omega; (2) terapkan a^dagger sebanyak n kali; (3) verifikasi jarak E_(n+1) - E_n = hbar omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk osilator dengan hbar omega = 0,20 eV, lima tingkat terbawah adalah 0,10; 0,30; 0,50; 0,70; dan 0,90 eV. Latihan: Berapa energi foton yang diserap saat transisi dari n = 2 ke n = 5? Jawaban: 3 x 0,20 = 0,60 eV.</p>
  <h4>Batas Cakupan</h4>
  <p>Degenerasi muncul pada osilator 2D dan 3D (Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1. Berlanjut ke sifat anti-Hermitian dan batas operator Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai penomoran bilangan kuantum dari n = 1 seperti sumur tak hingga sehingga E_1 keliru ditulis 1,5 hbar omega.</p>
  </details>
  <details>
  <summary><h3>E. Konfirmasi Aljabar Ketidakadaan Keadaan Berenergi Negatif</h3></summary>
  <p><strong>Catatan:</strong> Bukti dari &lt;psi|a^dagger a|psi&gt; = ||a|psi&gt;||^2 &gt;= 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan secara rigoris bahwa seluruh nilai eigen operator N bersifat bulat tak negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa a|0&gt; = 0 adalah satu-satunya cara agar tangga berhenti tanpa melompat melewati nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Norm kuadrat ||a|psi&gt;||^2 &gt;= 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ekspektasi N = a^dagger a pada eigenstate |n&gt;; (2) identifikasi n = ||a|n&gt;||^2 &gt;= 0; (3) simpulkan n harus bilangan bulat &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika n bukan bilangan bulat (misalnya n = 1,5), menerapkan a dua kali akan menghasilkan ||a^2|1,5&gt;||^2 = 1,5 x 0,5 x (-0,5) &lt; 0 yang mustahil dalam ruang Hilbert. Latihan: Berapa norm kuadrat dari a|0&gt;? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 2 sebelum pendalaman operator jumlah N di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.1. Mengantar operator number Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap a|0&gt; menghasilkan suatu keadaan baru berenergi -0,5 hbar omega.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Operator Number N = a^dagger a dan Ortonormalitas Basis</h2></summary>
<p><strong>Catatan:</strong> Mengkaji struktur matriks dan aturan normalisasi basis Fock {|n&gt;}.</p>
  <details>
  <summary><h3>A. Sifat Hermitian dan Eigenstate Operator Number N</h3></summary>
  <p><strong>Catatan:</strong> N|n&gt; = n|n&gt; dan [H, N] = 0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa N adalah observabel Hermitian yang berbagi eigenbasis penuh dengan Hamiltonian H.</p>
  <h4>Poin bahasan</h4>
  <p>Ortonormalitas &lt;m|n&gt; = delta_mn; hubungan resolusi identitas sum |n&gt;&lt;n| = I.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N = a^dagger a (tak berdimensi); eigenstate |n&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Cek N^dagger = (a^dagger a)^dagger = a^dagger a = N; (2) verifikasi N(a^dagger|n&gt;) = (n+1)(a^dagger|n&gt;); (3) tulis identitas sum |n&gt;&lt;n| = I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk keadaan superposisi |psi&gt; = (|0&gt; + 2|3&gt;)/sqrt(5), nilai harap jumlah kuanta &lt;N&gt; = (0 + 4 x 3)/5 = 2,40. Latihan: Hitung probabilitas mengukur energi 3,5 hbar omega pada keadaan tersebut. Jawaban: 4/5 = 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Fock multi-partikel relativistik.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.1. Berlanjut ke faktor normalisasi Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira operator N dan a saling komut, padahal [N, a] = -a.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Normalisasi sqrt(n) dan sqrt(n+1)</h3></summary>
  <p><strong>Catatan:</strong> a|n&gt; = sqrt(n)|n-1&gt; dan a^dagger|n&gt; = sqrt(n+1)|n+1&gt;</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan konstanta normalisasi eksak saat menerapkan operator tangga pada basis ternormalisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pembuktian dari &lt;n|a^dagger a|n&gt; = n dan &lt;n|a a^dagger|n&gt; = n + 1; konstruksi |n&gt; = (a^dagger)^n / sqrt(n!) |0&gt;.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta c_n = sqrt(n); d_n = sqrt(n+1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung norm kuadrat &lt;n|a^dagger a|n&gt; = n; (2) ambil akar positif sebagai koefisien a|n&gt;; (3) lakukan serupa untuk a^dagger|n&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menerapkan a^dagger a a^dagger pada |2&gt; memberi sqrt(3) x sqrt(3) x sqrt(3) = 3 sqrt(3) |2&gt; = ... (koreksi: a^dagger|2&gt; = sqrt(3)|3&gt;; a|3&gt; = sqrt(3)|2&gt;; a^dagger|2&gt; = sqrt(3)|3&gt; -&gt; 3 sqrt(3) |3&gt;). Latihan: Hitung hasil dari a^2 |4&gt;. Jawaban: sqrt(4 x 3) |2&gt; = 2 sqrt(3) |2&gt;.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan langsung untuk menghitung elemen matriks x dan p di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.1; Griffiths dan Schroeter (2018), Bab 2.3.1. Menuju matriks N, a, a^dagger Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan sqrt(n!) ketika membangun keadaan |n&gt; dari (a^dagger)^n |0&gt;.</p>
  </details>
  <details>
  <summary><h3>C. Representasi Matriks Tak Hingga a, a^dagger, N, dan H</h3></summary>
  <p><strong>Catatan:</strong> Matriks tridiagonal dan bidiagonal dalam basis |n&gt;</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun representasi matriks eksplisit operator dasar osilator harmonik pada subruang terpotong.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen matriks &lt;m|a|n&gt; = sqrt(n) delta_(m, n-1); diagonal N dan H.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks a (superdiagonal); a^dagger (subdiagonal); N = diag(0, 1, 2, ...).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung &lt;m|a|n&gt; untuk m, n = 0, 1, 2, 3; (2) ambil konjugat transpos untuk a^dagger; (3) kalikan a^dagger a untuk memverifikasi N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam basis 4x4 terpotong (n = 0..3), matriks H = hbar omega diag(0,5; 1,5; 2,5; 3,5) dan elemen (1,2) dari a adalah sqrt(2) = 1,414. Latihan: Berapa nilai elemen (2,1) dari a^dagger? Jawaban: sqrt(2) = 1,414.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemotongan matriks ini dipakai dalam perhitungan numerik perturbasi (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.1. Berlanjut ke sifat anti-simetri matriks x dan p Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung [a, a^dagger] pada matriks terpotong N x N dan bingung mengapa elemen pojok bawah bernilai -(N-1) alih-alih +1.</p>
  </details>
  <details>
  <summary><h3>D. Komutator Penting [N, a] dan [N, a^dagger]</h3></summary>
  <p><strong>Catatan:</strong> Interpretasi menaikkan/menurunkan jumlah kuanta</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan relasi komutator dasar yang dipakai berulang pada evolusi waktu Heisenberg.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti [N, a] = -a dan [N, a^dagger] = +a^dagger menggunakan [AB, C].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator N, a, a^dagger.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Uraikan [a^dagger a, a] = a^dagger[a, a] + [a^dagger, a]a; (2) substitusikan [a^dagger, a] = -1; (3) dapatkan -a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan hasil itu pada persamaan Heisenberg d(a)/dt = (i/hbar)[H, a] = -i omega a langsung memberi solusi a(t) = a(0) e^(-i omega t). Latihan: Berapa solusi Heisenberg untuk a^dagger(t)? Jawaban: a^dagger(0) e^(+i omega t).</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan penuh pada dinamika Heisenberg diulas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.2. Menuju superposisi Fock Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira operator jumlah kuanta N berubah terhadap waktu pada osilator harmonik bebas.</p>
  </details>
  <details>
  <summary><h3>E. Superposisi Keadaan Bilangan dan Nilai Harap Observabel</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi interferensi antar tingkat n bersebelahan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai harap energi, posisi, dan momentum pada keadaan superposisi basis Fock.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa &lt;x&gt; = 0 pada keadaan |n&gt; murni namun tak nol dan berosilasi pada (|0&gt; + |1&gt;)/sqrt(2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan |psi&gt; = sum c_n |n&gt; dengan sum |c_n|^2 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Normalisasi koefisien c_n; (2) hitung &lt;E&gt; = sum |c_n|^2 (n + 1/2) hbar omega; (3) evaluasi &lt;x&gt; menggunakan a + a^dagger.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada |psi&gt; = (|0&gt; + |1&gt;)/sqrt(2), nilai harap energi adalah 0,5(0,5 + 1,5) hbar omega = 1,0 hbar omega, dan &lt;x(t)&gt; = (x_0/sqrt(2)) cos(omega t). Latihan: Berapa &lt;x(t)&gt; pada superposisi (|0&gt; + |2&gt;)/sqrt(2)? Jawaban: 0 (karena |Delta n| = 2 != 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan seleksi dipol dijelaskan lebih lanjut pada Bab 16.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1. Membuka perhitungan nilai harap x dan p Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira superposisi dua keadaan paritas sama (misalnya |0&gt; dan |2&gt;) menghasilkan osilasi &lt;x(t)&gt;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Nilai Harap Posisi, Momentum, dan Teorema Virial</h2></summary>
<p><strong>Catatan:</strong> Mengevaluasi seluruh momen posisi dan momentum secara instan dengan operator tangga.</p>
  <details>
  <summary><h3>A. Menyatakan x dan p dalam a dan a^dagger</h3></summary>
  <p><strong>Catatan:</strong> Penggantian aljabar cepat tanpa integral Gaussian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan bentuk eksplisit operator posisi x dan momentum p dalam kombinasi linear a dan a^dagger.</p>
  <h4>Poin bahasan</h4>
  <p>x = sqrt(hbar/(2 m omega))(a + a^dagger); p = i sqrt(hbar m omega / 2)(a^dagger - a).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor skala x_0 = sqrt(hbar/(m omega)); p_0 = sqrt(hbar m omega).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jumlahkan a dan a^dagger untuk mengeliminasi p; (2) kurangkan a dari a^dagger untuk mengeliminasi x; (3) cek sifat Hermitian keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk elektron dengan m = 9,11e-31 kg dan omega = 1,0e15 rad/s, p_0 = 3,10e-25 kg m/s dan x_0 = 0,340 nm (cek x_0 p_0 = hbar). Latihan: Berapa hasil kali x_0 p_0 untuk setiap osilator harmonik? Jawaban: Tepat hbar.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan langsung untuk menghitung matriks dipol transisi di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1; Sakurai dan Napolitano (2020), Bab 2.3.1. Menuju evaluasi &lt;x^2&gt; dan &lt;p^2&gt; Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah meletakkan tanda minus pada p = i sqrt(hbar m omega/2)(a^dagger - a).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung &lt;x&gt;, &lt;p&gt;, &lt;x^2&gt;, dan &lt;p^2&gt; pada Keadaan |n&gt;</h3></summary>
  <p><strong>Catatan:</strong> Hasil cepat (n + 1/2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi rata-rata dan varians posisi serta momentum untuk setiap bilangan kuantum n.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa &lt;x&gt; = &lt;p&gt; = 0; penentuan &lt;x^2&gt; = (n + 1/2) x_0^2 dan &lt;p^2&gt; = (n + 1/2) p_0^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Varians posisi (Delta x)^2 = &lt;x^2&gt;; varians momentum (Delta p)^2 = &lt;p^2&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ekspansikan (a + a^dagger)^2 = a^2 + a a^dagger + a^dagger a + (a^dagger)^2; (2) buang suku a^2 dan (a^dagger)^2 karena diagonal; (3) gunakan &lt;n|a a^dagger + a^dagger a|n&gt; = 2n + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 3 dengan x_0 = 0,20 nm, &lt;x^2&gt; = 3,5 x 0,04 = 0,14 nm^2 sehingga Delta x = 0,374 nm. Latihan: Berapa rasio Delta x(n=4) terhadap Delta x(n=0)? Jawaban: sqrt(4,5 / 0,5) = 3,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan bukti ketidakpastian Heisenberg Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1. Menuju Teorema Virial Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung suku komutator a a^dagger = n + 1 sehingga keliru memperoleh &lt;x^2&gt; proportional n saja.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian Teorema Virial: &lt;T&gt; = &lt;V&gt; = E_n / 2</h3></summary>
  <p><strong>Catatan:</strong> Pembagian rata energi kinetik dan potensial</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesamaan rata-rata energi kinetik dan energi potensial pada setiap eigenstate osilator harmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi &lt;x^2&gt; dan &lt;p^2&gt; ke &lt;V&gt; dan &lt;T&gt;; kaitan dengan bentuk umum 2&lt;T&gt; = &lt;x dV/dx&gt;.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;T&gt; = &lt;p^2&gt;/(2m); &lt;V&gt; = (1/2) m omega^2 &lt;x^2&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi &lt;T&gt; = (1/2)(n + 1/2) hbar omega; (2) evaluasi &lt;V&gt; = (1/2)(n + 1/2) hbar omega; (3) verifikasi &lt;T&gt; + &lt;V&gt; = E_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tingkat n = 2 dengan hbar omega = 0,40 eV, E_2 = 1,00 eV terbagi persis menjadi &lt;T&gt; = 0,50 eV dan &lt;V&gt; = 0,50 eV. Latihan: Apakah kesamaan &lt;T&gt; = &lt;V&gt; tetap berlaku untuk potensial anharmonik x^4? Jawaban: Tidak, untuk x^4 berlaku &lt;T&gt; = 2 &lt;V&gt;.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk keadaan stasioner (bukan sesaat pada keadaan koheren berosilasi).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1; Shankar (1994), Bab 7.3. Menuju momen orde tinggi Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi kinetik dan potensial sama besar setiap saat (t) pada superposisi koheren.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi &lt;x^4&gt; untuk Koreksi Perturbasi Anharmonik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung elemen matriks diagonal x^4</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai harap &lt;n|x^4|n&gt; sebagai modal utama teori perturbasi orde satu pada osilator anharmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Pencacahan enam lintasan penyamaan jumlah a dan a^dagger pada (a + a^dagger)^4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>&lt;n|x^4|n&gt; = (3/4)(2n^2 + 2n + 1) x_0^4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kumpulkan seluruh suku dengan 2 buah a dan 2 buah a^dagger (6 permutasi); (2) evaluasi aksi tiap permutasi pada |n&gt;; (3) jumlahkan menjadi (6n^2 + 6n + 3)/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 0, &lt;0|x^4|0&gt; = (3/4) x_0^4 = 0,75 x_0^4; pada n = 1, nilainya (3/4)(5) x_0^4 = 3,75 x_0^4 (lima kali lipat!). Latihan: Berapa &lt;2|x^4|2&gt; dalam satuan x_0^4? Jawaban: (3/4)(8 + 4 + 1) = 9,75 x_0^4.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi perturbasi penuh diuraikan di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 7.1. Menuju aturan seleksi Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung &lt;x^4&gt; sebagai &lt;x^2&gt;^2 (yang keliru memberi 0,25 x_0^4 di n = 0 alih-alih 0,75 x_0^4).</p>
  </details>
  <details>
  <summary><h3>E. Aturan Seleksi Elemen Matriks &lt;m|x|n&gt; dan &lt;m|p|n&gt;</h3></summary>
  <p><strong>Catatan:</strong> Transisi dipol hanya Delta n = +/- 1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa operator posisi dan momentum hanya menghubungkan tingkat energi yang bersebelahan.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi &lt;m|a + a^dagger|n&gt;; keterkaitan dengan aturan seleksi inframerah molekul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta n = +/- 1; |&lt;n+1|x|n&gt;|^2 = (n+1) x_0^2 / 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Nyatakan x dalam a + a^dagger; (2) manfaatkan ortonormalitas &lt;m|n&gt;; (3) simpulkan hanya m = n +/- 1 yang tak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 0 -&gt; 1, |&lt;1|x|0&gt;|^2 = 0,5 x_0^2; untuk n = 1 -&gt; 2, intensitas transisinya berlipat ganda menjadi 1,0 x_0^2. Latihan: Berapa nilai elemen matriks &lt;3|x|0&gt;? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi overtone (Delta n = +/- 2) muncul akibat anharmonisitas (Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.1. Membuka kajian prinsip ketidakpastian Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aturan seleksi Delta n = +/- 1 tetap eksak untuk molekul nyata yang memiliki suku anharmonik x^3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Prinsip Ketidakpastian pada Basis Bilangan dan Minimum Heisenberg</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan hasil kali Delta x Delta p = (n + 1/2) hbar pada keadaan |n&gt;.</p>
  <details>
  <summary><h3>A. Evaluasi Delta x Delta p pada Eigenstate |n&gt;</h3></summary>
  <p><strong>Catatan:</strong> Nilai (n + 1/2) hbar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hasil kali ketidakpastian posisi-momentum untuk seluruh tingkat energi n.</p>
  <h4>Poin bahasan</h4>
  <p>Keadaan dasar n = 0 tepat menyentuh batas minimum hbar/2; kenaikan linear terhadap n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta x Delta p = (n + 1/2) hbar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil Delta x = sqrt(n + 1/2) x_0; (2) ambil Delta p = sqrt(n + 1/2) p_0; (3) kalikan keduanya memakai x_0 p_0 = hbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 0, Delta x Delta p = 0,5 hbar; pada n = 10, nilainya 10,5 hbar (21 kali batas minimum). Latihan: Tingkat energi n mana yang memiliki ketidakpastian tepat 3,5 hbar? Jawaban: n = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan koheren yang menjaga batas minimum di energi besar dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1. Menuju penurunan energi titik nol Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua keadaan stasioner |n&gt; memenuhi batas minimum Heisenberg hbar/2.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Energi Titik Nol dari Prinsip Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Minimisasi E(Delta x) = (Delta p)^2/(2m) + (1/2) m omega^2 (Delta x)^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan kembali energi dasar E_0 = (1/2) hbar omega murni dari batasan Heisenberg.</p>
  <h4>Poin bahasan</h4>
  <p>Konflik antara energi kinetik (mengembang) dan potensial (menyempit); titik optimum keseimbangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_min saat dE/d(Delta x) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusi Delta p = hbar/(2 Delta x) ke &lt;H&gt;; (2) turunkan terhadap Delta x dan samakan nol; (3) dapatkan Delta x_opt = x_0/sqrt(2) dan E_min = (1/2) hbar omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Delta x dipersempit dua kali lebih kecil dari x_0/sqrt(2), energi potensial turun menjadi 1/4 tetapi energi kinetik melonjak 4 kali sehingga E_total naik menjadi (4 + 0,25)/2 = 2,125 x 0,5 hbar omega. Latihan: Berapa E_total bila Delta x dua kali terlalu lebar? Jawaban: Tetap 2,125 E_0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi batas bawah umum pada potensial tak harmonik.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.2. Menuju ketidakpastian energi-waktu Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Delta p = hbar / Delta x (tanpa faktor 2) sehingga menghasilkan nilai minimum 2 kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian Energi-Waktu pada Transisi Osilator</h3></summary>
  <p><strong>Catatan:</strong> Lebar garis radiatif alami</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan umur hidup tingkat eksitasi n dengan ketidakpastian energi transisi Delta E.</p>
  <h4>Poin bahasan</h4>
  <p>Laju emisi spontan proporsional n; lebar garis alami membesar untuk tingkat n lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta E tau &gt;= hbar/2; Delta f = 1/(2pi tau).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan waktu hidup keadaan eksitasi tau_n ~ tau_1 / n; (2) hitung Delta E = hbar/tau_n; (3) evaluasi lebar garis spektral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika keadaan n = 1 memiliki waktu hidup tau_1 = 10 ns, keadaan n = 4 memiliki tau_4 ~ 2,5 ns dengan pelebaran garis sekitar 63,7 MHz. Latihan: Mengapa keadaan dasar n = 0 memiliki lebar garis teoretis nol? Jawaban: Karena tidak dapat meluruh lebih rendah (tau tak hingga).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelebaran Doppler termal.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 3.5.3. Menuju ketidakpastian angka-fase Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketidakpastian waktu berarti waktu t merupakan operator Hermitian seperti posisi x.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakpastian pada Keadaan Terkopel dan Squeezed (Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan ke osilator mekanis</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan sekilas bagaimana memodulasi frekuensi pegas omega(t) menekan Delta x di bawah x_0/sqrt(2).</p>
  <h4>Poin bahasan</h4>
  <p>Analogi mekanis squeezed state optik; osilasi parametrik pegas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter squeezing r; Delta x = (x_0/sqrt(2)) e^-r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ubah konstanta pegas secara periodik pada 2 omega; (2) amati penyusutan varians posisi pada fase tertentu; (3) periksa pelebaran momentum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ion terperangkap berfrekuensi 1 MHz dengan x_0 = 10 nm, squeezing 6 dB menekan Delta x dari 7,07 nm menjadi 3,54 nm. Latihan: Apa yang terjadi pada Delta p saat Delta x ditekan menjadi setengahnya? Jawaban: Berlipat ganda dua kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Formalisme optika kuantum penuh squeezed state dibahas di Buku 32 (cabang AMO).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Menutup Blok I sebelum metode analitik Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan pegas adiabatik lambat dapat menghasilkan squeezing kuat (padahal perubahan non-adiabatik yang dibutuhkan).</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman Keunggulan Metode Aljabar atas Analitik</h3></summary>
  <p><strong>Catatan:</strong> Kapan harus memilih operator tangga vs Hermite</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan pedoman kapan memakai metode Bab 2-4 vs metode diferensial Bab 6-7.</p>
  <h4>Poin bahasan</h4>
  <p>Operator tangga unggul untuk energi, matriks, dan dinamika; metode analitik unggul untuk plot psi_n(x) dan titik simpul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria komputasi vs visualisasi spasial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika ditanya &lt;x^k&gt;, transisi, atau waktu t -&gt; pakai operator tangga; (2) jika ditanya nilai psi_n(x) di titik x tertentu -&gt; pakai polinomial Hermite.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung &lt;10|x^2|10&gt; dengan integral polinomial Hermite memerlukan puluhan baris aljabar, sedangkan dengan operator tangga cukup satu baris: 10,5 x_0^2. Latihan: Metode mana paling cocok untuk menggambar grafik probabilitas |psi_3(x)|^2? Jawaban: Metode analitik (polinomial Hermite).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Blok I menuju Blok II.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3. Membuka metode analitik Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan integral polinomial Hermite secara manual untuk menghitung elemen matriks transisi sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Metode Analitik: Persamaan Diferensial dan Polinomial Hermite</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan persamaan Schrödinger 1D secara langsung untuk memperoleh fungsi gelombang spasial psi_n(x).</p>
  <details>
  <summary><h3>A. Pengubahan ke Variabel Tak Berdimensi xi</h3></summary>
  <p><strong>Catatan:</strong> Penyederhanaan persamaan d^2 psi / dxi^2 = (xi^2 - K) psi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan persamaan Schrödinger osilator harmonik menjadi bentuk baku tak berdimensi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi xi = x / x_0 dan parameter energi K = 2E / (hbar omega).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>xi (tak berdimensi); K = 2E / (hbar omega).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusikan x = x_0 xi; (2) kumpulkan konstanta m, omega, hbar ke K; (3) periksa perilaku asimtotik |xi| &gt;&gt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi E = 2,5 hbar omega bersesuaian dengan K = 5,0; pada jarak xi = 4,0 maka xi^2 = 16 &gt;&gt; 5 sehingga solusi didominasi eksponensial e^(-xi^2/2). Latihan: Berapa nilai K untuk keadaan dasar E_0? Jawaban: K = 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi untuk energi sembarang yang meledak di tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2. Berlanjut ke metode deret pangkat Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghilangkan solusi e^(+xi^2/2) yang tidak dapat dinormalisasi.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan Ekor Gaussian dan Solusi Deret Pangkat</h3></summary>
  <p><strong>Catatan:</strong> Relasi rekurensi koefisien a_(j+2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan syarat kuantisasi energi langsung dari kebutuhan memotong deret pangkat agar fungsi normalizable.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi psi(xi) = h(xi) e^(-xi^2/2); persamaan Hermite h'' - 2 xi h' + (K - 1) h = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien deret a_j; rekurensi a_(j+2) = ((2j + 1 - K)/((j+1)(j+2))) a_j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan deret sum a_j xi^j ke persamaan Hermite; (2) samakan koefisien pangkat xi^j dengan nol; (3) hentikan deret dengan memilih K = 2n + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika K = 5, maka untuk deret genap (a_0 = 1, a_1 = 0), koefisien a_2 = (-4/2) = -2 dan a_4 = 0 sehingga deret berhenti menjadi polinomial 1 - 2 xi^2. Latihan: Berapa nilai a_2 jika K = 1? Jawaban: 0 (menghasilkan konstanta 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Konvergensi deret tak berhenti berujung e^(+xi^2) yang merusak normalisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2. Menuju polinomial Hermite Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memisahkan paritas genap dan ganjil sehingga mencampur suku tak teratur.</p>
  </details>
  <details>
  <summary><h3>C. Polinomial Hermite Fisik H_n(xi)</h3></summary>
  <p><strong>Catatan:</strong> Empat polinomial pertama dan fungsi pembangkit</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan dan mengevaluasi nilai polinomial Hermite H_0 sampai H_4 beserta rumus Rodrigues.</p>
  <h4>Poin bahasan</h4>
  <p>H_0=1; H_1=2xi; H_2=4xi^2-2; H_3=8xi^3-12xi; rumus Rodrigues H_n = (-1)^n e^(xi^2) (d/dxi)^n e^(-xi^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H_n(xi) polinomial berderajat n dengan paritas (-1)^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan relasi rekurensi H_(n+1) = 2 xi H_n - 2n H_(n-1); (2) evaluasi di titik xi yang diminta; (3) periksa simetri genap/ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada xi = 1, H_0(1) = 1, H_1(1) = 2, H_2(1) = 2, H_3(1) = -4. Latihan: Hitung H_4(0) menggunakan rumus rekurensi. Jawaban: -6 H_2(0) = -6(-2) = +12.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan tertukar dengan polinomial Hermite probabilistik He_n(x).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2; Shankar (1994), Bab 7.3. Menuju normalisasi psi_n Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konvensi Hermite probabilistik He_2 = x^2 - 1 tanpa menyesuaikan faktor skala sqrt(2).</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Gelombang Ternormalisasi Lengkap psi_n(x)</h3></summary>
  <p><strong>Catatan:</strong> Faktor 1/sqrt(2^n n!) (m omega / pi hbar)^(1/4)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun ekspresi eksak psi_n(x) dan memverifikasi integral normalisasi terhadap dx.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat ortogonalitas polinomial Hermite berbobot e^(-xi^2); perhitungan nilai di titik x tertentu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>psi_n(x) (m^(-1/2)); faktor normalisasi A_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung faktor A_n = (m omega / (pi hbar))^(1/4) / sqrt(2^n n!); (2) kalikan dengan H_n(x/x_0) exp(-x^2/(2 x_0^2)); (3) periksa integral |psi_n|^2 dx = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 1, |psi_1(x)|^2 bernilai nol di x = 0 dan mencapai puncak ganda di xi = +/- 1 (x = +/- x_0) sebesar 2 x (1/sqrt(pi) x_0) e^-1 = 0,415 / x_0. Latihan: Berapa nilai psi_2(0) dalam satuan x_0^(-1/2)? Jawaban: (-2 / sqrt(8 sqrt(pi))) = -0,531.</p>
  <h4>Batas Cakupan</h4>
  <p>Visualisasi numerik fungsi gelombang untuk potensial sembarang dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2. Menuju paritas dan simpul Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan faktor 1/sqrt(2^n n!) menjadi 1/(2^n n!) saat memeriksa normalisasi.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Simpul (Node Theorem) dan Simetri Paritas</h3></summary>
  <p><strong>Catatan:</strong> Tepat n simpul pada psi_n(x)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan jumlah titik nol dan paritas untuk mengenali tingkat energi n secara visual.</p>
  <h4>Poin bahasan</h4>
  <p>Paritas (-1)^n (genap untuk n genap, ganjil untuk n ganjil); jarak antar simpul semakin rapat di tengah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah simpul dalam = n (tidak termasuk batas tak hingga).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa simetri terhadap x = 0; (2) hitung berapa kali kurva psi_n memotong sumbu horizontal; (3) identifikasi bilangan kuantum n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi psi_3(x) bersifat ganjil (melewati nol di x = 0) dan memotong sumbu lagi di xi = +/- sqrt(3/2) = +/- 1,225, total tepat 3 simpul. Latihan: Di mana letak kedua simpul dari psi_2(x)? Jawaban: xi = +/- 1/sqrt(2) = +/- 0,707.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema simpul Sturm-Liouville berlaku umum di 1D (dipakai pada Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2. Membuka kajian penetrasi klasik Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ekor asimtotik nol di +/- tak hingga sebagai bagian dari hitungan simpul dalam n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Daerah Terlarang Klasik dan Terowongan Kuantum</h2></summary>
<p><strong>Catatan:</strong> Menghitung probabilitas menemukan partikel di luar titik balik klasik x &gt; A.</p>
  <details>
  <summary><h3>A. Penentuan Titik Balik Klasik A_n = sqrt(2n + 1) x_0</h3></summary>
  <p><strong>Catatan:</strong> Batas energi E_n = V(A_n)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lokasi tepat di mana energi kinetik klasik bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan pertumbuhan A_n ~ sqrt(2n) terhadap ukuran fisik atom atau molekul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A_n (m); bilangan kuantum n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Samakan (1/2) m omega^2 A_n^2 = (n + 1/2) hbar omega; (2) selesaikan A_n = sqrt(2n + 1) x_0; (3) konversi ke nanometer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 0, A_0 = 1,00 x_0; pada n = 4, A_4 = 3,00 x_0 (jarak tempuh meluas 3 kali). Latihan: Berapa nilai n ketika titik balik klasik A_n mencapai 5,00 x_0? Jawaban: 2n + 1 = 25 -&gt; n = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk osilator harmonik ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2. Menuju probabilitas terlarang Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus A_n = sqrt(2n) x_0 pada n = 0 sehingga keliru mendapat A_0 = 0.</p>
  </details>
  <details>
  <summary><h3>B. Probabilitas di Daerah Terlarang Klasik untuk n = 0</h3></summary>
  <p><strong>Catatan:</strong> P(|x| &gt; x_0) = 15,7%</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang eksak menemukan osilator keadaan dasar di luar batas klasik menggunakan fungsi error.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi 2 int_1^inf (1/sqrt(pi)) e^(-xi^2) dxi = erfc(1) ~ 0,1573.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi error komplementer erfc(z); batas klasik xi = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ubah batas integrasi ke xi = +/- 1; (2) kenali bentuk Gaussian standar sigma = 1/sqrt(2); (3) baca nilai 1 - erf(1) = 0,1573.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan dasar n = 0, terdapat 15,7% peluang menemukan partikel berada di daerah di mana energi kinetik klasiknya negatif. Latihan: Berapa persen peluang partikel berada di DALAM batas klasik |x| &lt;= x_0? Jawaban: 84,3%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi integral numerik erfc manual.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2; Shankar (1994), Bab 7.3. Menuju penurunan di n besar Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira probabilitas di daerah terlarang langsung menjadi nol seperti pada sumur tak hingga.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Probabilitas Terlarang pada n Besar</h3></summary>
  <p><strong>Catatan:</strong> Limit korespondensi Bohr n -&gt; tak hingga</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa fraksi probabilitas di luar titik balik mengecil lambat sebagai n^(-1/3).</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi n = 0 (15,7%), n = 1 (11,2%), n = 2 (9,5%), n = 10 (5,7%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_out(n) ~ C n^(-1/3) untuk n &gt;&gt; 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung fungsi Airy dekat titik balik; (2) amati rasio ekor luar dibanding integral total; (3) verifikasi peluruhan monoton menuju 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat bilangan kuantum naik dari n = 0 ke n = 10, peluang terlarang turun hampir tiga kali lipat dari 15,7% ke 5,7%. Latihan: Apa arti fisis ketika P_out -&gt; 0 pada n -&gt; tak hingga? Jawaban: Pemulihan batas mekanika klasik (korespondensi Bohr).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis WKB titik balik osilator dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.3. Menuju perbandingan P_n dan P_kl Bab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka peluruhan probabilitas terlarang hilang secepat eksponensial terhadap n.</p>
  </details>
  <details>
  <summary><h3>D. Pencocokan Distribusi Probabilitas Kuantum vs Klasik</h3></summary>
  <p><strong>Catatan:</strong> Rata-rata lokal |psi_n|^2 mengikuti 1/(pi sqrt(A^2 - x^2))</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan puncak amplitudo fungsi gelombang di tepi terhadap bagian tengah untuk n tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Panjang gelombang lokal de Broglie memendek di tengah dan memanjang dekat titik balik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_kl(x) = 1 / (pi sqrt(A_n^2 - x^2)) untuk |x| &lt; A_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi P_kl di x = 0 (= 1/(pi A_n)); (2) evaluasi di x = 0,8 A_n (= 1,67/(pi A_n)); (3) bandingkan dengan amplop puncak |psi_n|^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 10 (A = 4,58 x_0), P_kl(0) = 0,0695 / x_0, jauh lebih rendah dari amplop di tepi dekat titik balik. Latihan: Mengapa amplitudo gelombang membesar di dekat titik balik? Jawaban: Karena kecepatan klasik melambat sehingga partikel menghabiskan lebih banyak waktu di sana.</p>
  <h4>Batas Cakupan</h4>
  <p>Visualisasi komputer dibahas pada Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.2. Menuju momen paritas Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap puncak osilasi |psi_n|^2 di n besar sama tinggi di seluruh lebar sumur.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Penetrasi Ekor pada Spektroskopi Molekul</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran Franck-Condon dasar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas bagaimana lebar fungsi gelombang dasar memengaruhi lebar pita serapan vibrasi molekul.</p>
  <h4>Poin bahasan</h4>
  <p>Tumpang tindih &lt;psi'_v|psi_0&gt; akibat pergeseran titik setimbang ikatan antar keadaan elektronik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Franck-Condon q_v0 = |&lt;psi'_v|psi_0&gt;|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan pergeseran jarak ikatan Delta R; (2) hitung parameter Huang-Rhys S = (Delta R / (sqrt(2) x_0))^2; (3) hitung distribusi Poisson q_v0 = e^-S S^v / v!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila S = 1,0, transisi terkuat terjadi pada v = 0 dan v = 1 dengan faktor Franck-Condon masing-masing e^-1 = 0,368. Latihan: Jika tidak ada pergeseran ikatan (S = 0), transisi v mana saja yang muncul? Jawaban: Hanya v = 0 -&gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan lengkap spektroskopi elektronik molekuler berada di cabang AMO.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.3. Membuka dinamika waktu Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika energi foton cukup, transisi vibrasi tertinggi selalu paling kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Evolusi Waktu dan Dinamika Osilator Harmonik</h2></summary>
<p><strong>Catatan:</strong> Menganalisis pergerakan paket gelombang dalam gambaran Schrödinger dan Heisenberg.</p>
  <details>
  <summary><h3>A. Evolusi Waktu Keadaan Stasioner vs Superposisi</h3></summary>
  <p><strong>Catatan:</strong> Faktor fase e^(-i (n+1/2) omega t)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ketetapan kerapatan probabilitas keadaan stasioner dari osilasi periodik superposisi.</p>
  <h4>Poin bahasan</h4>
  <p>Periode osilasi klasik T = 2pi/omega; kembalinya keadaan persis ke bentuk awal (quantum revival).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode T = 2pi / omega (s); faktor fase global e^(-i omega t/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Kalikan tiap komponen c_n |n&gt; dengan e^(-i E_n t/hbar); (2) faktorkan e^(-i omega t/2); (3) hitung |psi(x, t)|^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada superposisi (|0&gt; + |1&gt;)/sqrt(2), fase relatif berputar sebesar omega t sehingga kerapatan probabilitas bolak-balik sempurna dengan periode tepat T = 2pi/omega. Latihan: Berapa periode osilasi kerapatan probabilitas untuk (|0&gt; + |2&gt;)/sqrt(2)? Jawaban: T/2 = pi/omega.</p>
  <h4>Batas Cakupan</h4>
  <p>Fenomena fractional revival pada potensial anharmonik tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1. Berlanjut ke gambaran Heisenberg Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh superposisi keadaan osilator hanya berosilasi dengan periode 2pi/omega saja.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Gerak Heisenberg untuk x(t) dan p(t)</h3></summary>
  <p><strong>Catatan:</strong> Identitas eksak dengan gerak harmonik klasik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan evolusi operator posisi dan momentum dalam gambaran Heisenberg.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi x(t) = x(0) cos(omega t) + (p(0)/(m omega)) sin(omega t); konsistensi komutator [x(t), p(t)] = i hbar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator bergantung waktu x(t), p(t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis dx/dt = p/m dan dp/dt = -m omega^2 x; (2) pecahkan sistem linear orde dua; (3) periksa [x(t), p(t)] = i hbar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada t = T/4 (omega t = pi/2), operator posisi berubah penuh menjadi p(0)/(m omega) dan momentum menjadi -m omega x(0). Latihan: Bagaimana bentuk x(t) pada t = T/2? Jawaban: -x(0).</p>
  <h4>Batas Cakupan</h4>
  <p>Diterapkan pada dinamika keadaan koheren di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.2. Menuju Teorema Ehrenfest Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira operator posisi dan momentum berhenti berubah saat sistem berada di eigenstate energi.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Ehrenfest pada Osilator Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Exactness tanpa koreksi kuantum tambahan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa nilai harap &lt;x(t)&gt; dan &lt;p(t)&gt; mematuhi hukum Newton klasik secara eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat khusus potensial kuadratik &lt;V'(x)&gt; = V'(&lt;x&gt;); ketiadaan koreksi suku varians.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d&lt;x&gt;/dt = &lt;p&gt;/m; d&lt;p&gt;/dt = -m omega^2 &lt;x&gt;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil nilai harap persamaan gerak Heisenberg; (2) gunakan linearitas gaya -m omega^2 x; (3) integralkan untuk memperoleh orbit elips ruang fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket gelombang yang dilepas dari &lt;x(0)&gt; = 2,0 nm dengan &lt;p(0)&gt; = 0 bergerak mengikuti &lt;x(t)&gt; = 2,0 cos(omega t) nm tanpa peduli bentuk lebar paket awalnya. Latihan: Apakah teorema ini tetap eksak tanpa koreksi untuk potensial x^4? Jawaban: Tidak, muncul suku &lt;x^3&gt; != &lt;x&gt;^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Dampak pelebaran paket Gaussian dibahas di Bab 8.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 1.6 dan Bab 2.3. Menuju breathing mode Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan seluruh paket gelombang selalu berosilasi tanpa berubah lebar hanya karena &lt;x(t)&gt; sinusoidal.</p>
  </details>
  <details>
  <summary><h3>D. Paket Gelombang Berdenyut (Breathing Mode)</h3></summary>
  <p><strong>Catatan:</strong> Osilasi lebar Delta x(t) pada frekuensi 2 omega</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis paket Gaussian awal yang lebarnya tidak sama dengan lebar keadaan dasar x_0/sqrt(2).</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan gerak pusat (&lt;x(t)&gt;) dan osilasi lebar (&lt;(Delta x)^2(t)&gt;); hubungan dengan squeezing.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lebar awal sigma_0; rasio kompresi s = sigma_0 / (x_0/sqrt(2)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk paket Gaussian terpusat di 0 dengan lebar sigma_0 != x_0/sqrt(2); (2) evaluasi varians di t = T/4; (3) amati pembalikan rasio 1/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket yang awalnya dipersempit menjadi setengah lebar dasar (s = 0,5) akan melebar mencapai dua kali lebar dasar (s = 2,0) seperempat periode kemudian. Latihan: Pada t berapa lebar paket kembali persis ke nilai awal 0,5? Jawaban: Setengah periode t = T/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan erat dengan rotasi elips squeezing di Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.2. Menuju propagator Mehler Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira paket Gaussian lebar sembarang akan diam bentuknya seperti keadaan dasar.</p>
  </details>
  <details>
  <summary><h3>E. Propagator Osilator Harmonik (Rumus Mehler, Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Amplitude perpindahan K(x, t; x', 0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan kernel evolusi waktu eksak untuk osilator harmonik 1D.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk Feynman path integral eksak; singularitas pemfokusan ulang setiap setengah periode t = k pi / omega.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Propagator K(x, t; x', 0) (m^-1); frekuensi omega.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis K dalam ekspansi eigenstate sum psi_n(x) psi_n*(x') e^(-i E_n t/hbar); (2) jumlahkan memakai identitas Mehler; (3) uji batas t -&gt; 0 menjadi delta(x - x').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada t = pi/(2 omega), propagator menjadi transformasi Fourier murni yang menukar profil fungsi gelombang posisi menjadi profil momentum. Latihan: Apa bentuk K(x, T; x', 0) setelah satu periode penuh T = 2pi/omega? Jawaban: -delta(x - x') (karena faktor fase e^(-i pi) = -1 dari energi titik nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan path integral penuh tidak dibahas rinci di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.6. Membuka kajian potensial setengah harmonik dan 2D/3D Bab 9-11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus global (-1) dari energi titik nol setelah evolusi satu periode penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Osilator Setengah Harmonik dan Potensial Terpotong</h2></summary>
<p><strong>Catatan:</strong> Menerapkan syarat batas dinding keras di x = 0 untuk memisahkan spektrum ganjil.</p>
  <details>
  <summary><h3>A. Osilator Setengah Harmonik: V(x) = inf untuk x &lt;= 0</h3></summary>
  <p><strong>Catatan:</strong> Seleksi hanya eigenstate ganjil</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan spektrum energi dan fungsi gelombang osilator harmonik yang dibatasi dinding keras di titik asal.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat batas psi(0) = 0 secara otomatis menyaring seluruh solusi genap dan menyisakan hanya n = 1, 3, 5, ...</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum E_k = (2k + 3/2) hbar omega untuk k = 0, 1, 2, ...</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil fungsi gelombang osilator penuh psi_n(x) dengan n ganjil; (2) potong domain ke x &gt; 0; (3) kalikan normalisasi dengan sqrt(2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Energi keadaan dasar osilator setengah harmonik adalah 1,5 hbar omega (tiga kali lebih tinggi dari osilator penuh!), dan tingkat pertamanya 3,5 hbar omega. Latihan: Berapa jarak antar tingkat energi berurutan? Jawaban: 2 hbar omega.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model dinding terbatas di x = 0.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3. Menuju potensial linier ditambah parabola Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi dasar setengah harmonik tetap 0,5 hbar omega.</p>
  </details>
  <details>
  <summary><h3>B. Osilator Harmonik dalam Medan Listrik Seragam (Pergeseran)</h3></summary>
  <p><strong>Catatan:</strong> H = p^2/(2m) + (1/2)m omega^2 x^2 - q E x</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan osilator bermuatan dalam medan listrik eksternal secara eksak dengan melengkapi kuadrat.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran titik setimbang x_eq = q E / (m omega^2); penurunan seragam seluruh energi sebesar q^2 E^2 / (2 m omega^2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran Delta E_Stark = -q^2 E^2 / (2 m omega^2); pergeseran pusat x_eq.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Lengkapi kuadrat x^2 - 2 x_eq x = (x - x_eq)^2 - x_eq^2; (2) identifikasi Hamiltonian osilator tergeser; (3) baca energi baru E_n = (n+1/2)hbar omega - (1/2) m omega^2 x_eq^2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika energi pergeseran polarisasi Stark adalah -0,05 eV pada n = 0, maka seluruh tingkat n = 1, 2, 3 juga turun tepat -0,05 eV sehingga jarak antar tingkat tetap hbar omega. Latihan: Apakah frekuensi serapan foton berubah akibat medan listrik seragam pada osilator harmonik ideal? Jawaban: Tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dengan teori perturbasi orde dua diulas di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Menuju model osilator teredam/dipaksa Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efek Stark linier muncul pada eigenstate osilator harmonik bebas medan.</p>
  </details>
  <details>
  <summary><h3>C. Osilator Harmonik Relativistik (Pengantar Batas Kecepatan)</h3></summary>
  <p><strong>Catatan:</strong> Koreksi kinetik -p^4 / (8 m^3 c^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung koreksi energi relativistik orde pertama pada tingkat energi osilator harmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi perturbasi -&lt;p^4&gt; / (8 m^3 c^2) yang merusak keseragaman jarak antar tingkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta E_rel = -(3/(32 m c^2))(2n^2 + 2n + 1)(hbar omega)^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan analogi &lt;x^4&gt; untuk menghitung &lt;p^4&gt; = (3/4)(2n^2+2n+1) p_0^4; (2) kalikan dengan -1/(8 m^3 c^2); (3) amati pergeseran negatif semakin besar pada n tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila rasio hbar omega / (m c^2) = 1,0e-4, koreksi relatif pada n = 0 sekitar -9,4e-5 kali E_0. Latihan: Apakah jarak antar tingkat energi E_(n+1) - E_n membesar atau mengecil akibat efek relativistik? Jawaban: Mengecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan Dirac oscillator penuh berada di cabang TQM.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 7.1. Menuju osilator terkopel Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koreksi relativistik hanya dari -&lt;p^2&gt;^2 alih-alih -&lt;p^4&gt;.</p>
  </details>
  <details>
  <summary><h3>D. Dua Osilator Harmonik Terkopel (Mode Normal)</h3></summary>
  <p><strong>Catatan:</strong> Transformasi ke koordinat pusat massa dan relatif</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan dua pegas terkopel menjadi dua osilator harmonik independen dengan frekuensi berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Koordinat X_+ = (x_1 + x_2)/sqrt(2) dan X_- = (x_1 - x_2)/sqrt(2); frekuensi mode simetris omega dan antisimetris omega'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta pegas kopling k_c; omega_- = sqrt(omega^2 + 2 k_c / m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tuliskan potensial pasangan (1/2)k(x_1^2+x_2^2) + (1/2)k_c(x_1-x_2)^2; (2) substitusi X_+ dan X_-; (3) jumlahkan spektrum kedua mode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika k_c = 1,5 k, maka omega_+ = omega dan omega_- = sqrt(4) omega = 2 omega sehingga energi dasar total adalah (0,5 + 1,0) hbar omega = 1,5 hbar omega. Latihan: Berapa energi dasar jika kopling k_c = 0? Jawaban: 1,0 hbar omega.</p>
  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke N atom rantai 1D menjadi dasar fonon Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.4. Menutup Bab 9 menuju gambaran energi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan energi kopling secara kasar tanpa mendiagonalisasi mode normal terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Osilator dengan Frekuensi Berubah Mendadak (Sudden Approx)</h3></summary>
  <p><strong>Catatan:</strong> Peluang bertahan di keadaan dasar setelah omega -&gt; 2 omega</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung probabilitas sistem tetap berada di keadaan dasar baru ketika konstanta pegas berubah seketika.</p>
  <h4>Poin bahasan</h4>
  <p>Integral tumpang tindih |&lt;0'|0&gt;|^2 antara dua Gaussian berbeda lebar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio frekuensi gamma = omega' / omega; P(0 -&gt; 0') = 2 sqrt(gamma) / (gamma + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan fungsi gelombang awal psi_0(x) tanpa berubah sesaat setelah loncatan; (2) hitung &lt;psi'_0|psi_0&gt;; (3) kuadratkan untuk probabilitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila frekuensi pegas tiba-tiba dilipatgandakan (gamma = 2), peluang tetap di keadaan dasar baru adalah 2 sqrt(2)/3 = 0,943 (94,3%). Latihan: Berapa peluang bertahan di keadaan dasar jika gamma = 4? Jawaban: 4 / 5 = 0,80 (80%).</p>
  <h4>Batas Cakupan</h4>
  <p>Perubahan lambat adiabatik menjaga peluang mendekati 100%.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 11.4. Menuju perbandingan 2D/3D Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem langsung turun ke keadaan dasar baru tanpa menghitung tumpang tindih dengan keadaan eksitasi n' genap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Representasi Momentum dan Fungsi Gelombang Ruang-k</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan simetri sempurna antara fungsi gelombang posisi dan momentum pada osilator harmonik.</p>
  <details>
  <summary><h3>A. Transformasi Fourier Psi_n(p) dari psi_n(x)</h3></summary>
  <p><strong>Catatan:</strong> Invariansi bentuk polinomial Hermite</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa fungsi gelombang momentum osilator harmonik memiliki bentuk identik dengan fungsi gelombang posisi.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat eigenfungsi transformasi Fourier dari psi_n(xi); faktor fase (-i)^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p_0 = sqrt(hbar m omega); eta = p / p_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Terapkan transformasi Fourier 1/sqrt(2pi hbar) int e^(-i p x / hbar) psi_n(x) dx; (2) kenali bentuk H_n(eta) e^(-eta^2/2); (3) periksa normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 0, |phi_0(p)|^2 = (1/(sqrt(pi) p_0)) e^(-p^2/p_0^2), memberi simpangan baku Delta p = p_0/sqrt(2). Latihan: Berapa faktor fase antara posisi dan momentum untuk n = 2? Jawaban: (-i)^2 = -1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang fase Wigner secara rinci (diulas pada Bab 12.E).</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.3. Melanjutkan Bab 9 menuju operator translasi Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lebar distribusi momentum menyempit saat energi n dinaikkan (padahal keduanya melebar).</p>
  </details>
  <details>
  <summary><h3>B. Operator Translasi Spasial T(d) = exp(-i p d / hbar)</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran paket Gaussian dasar</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggeser pusat fungsi gelombang keadaan dasar sejauh d menggunakan operator momentum.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas T(d)|0&gt; = |alpha&gt; dengan alpha = d / (sqrt(2) x_0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak pergeseran d (m); operator translasi uniter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Substitusikan p dalam a^dagger - a; (2) cocokkan dengan bentuk D(alpha); (3) hitung energi rata-rata baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika keadaan dasar digeser sejauh d = 2 x_0, nilai alpha = sqrt(2) sehingga energi rata-ratanya naik dari 0,5 menjadi (2 + 0,5) = 2,5 hbar omega. Latihan: Berapa rata-rata jumlah kuanta &lt;N&gt; saat d = 0? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan translasi langsung dengan keadaan koheren Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 1.6 dan Bab 2.3. Menuju momentum sudut 2D Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi gelombang tergeser masih tetap merupakan eigenstate Hamiltonian.</p>
  </details>
  <details>
  <summary><h3>C. Osilator Harmonik Terbalik (Inverted Oscillator, Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Potensial -(1/2) m omega^2 x^2 dan hamburan parabolik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan spektrum kontinu dan sifat peluruhan lokal pada puncak penghalang parabolik.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda negatif konstanta pegas; eksponensial kompleks Weber; analogi optika terbalik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi E; parameter omega_inv.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan persamaan d^2psi/dx^2 + (2m/hbar^2)(E + (1/2)m omega^2 x^2) psi = 0; (2) evaluasi peluang tembus Hill-Wheeler T = 1/(1 + exp(-2pi E/(hbar omega))).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tepat di puncak penghalang (E = 0), peluang tembus kuantum Hill-Wheeler bernilai tepat 0,50 (50%). Latihan: Jika E = +hbar omega / (2pi), berapa peluang tembusnya? Jawaban: 1/(1 + e^-1) = 0,731.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi lengkap fungsi silinder parabolik.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.1. Menuju osilator 2D/3D Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira partikel dengan energi tepat di puncak parabola (E = 0) pasti 100% lolos secara kuantum.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Gelombang Osilator dalam Statistik Termal</h3></summary>
  <p><strong>Catatan:</strong> Kerapatan probabilitas Gaussian pada suhu T</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung distribusi posisi total ketika osilator berada dalam kesetimbangan termal Boltzmann.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan bobot e^(-beta E_n) |psi_n(x)|^2; lebar posisi termal efektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>beta = 1 / (k_B T); n_bar = 1/(e^(beta hbar omega) - 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung n_bar(T); (2) evaluasi &lt;x^2&gt;_T = (n_bar + 1/2) x_0^2; (3) bandingkan batas T -&gt; 0 dan limit klasik k_B T / (m omega^2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T &gt;&gt; hbar omega/k_B, n_bar ~ k_B T/(hbar omega) sehingga &lt;x^2&gt;_T ~ k_B T / (m omega^2), tepat memulihkan teorema ekipartisi klasik. Latihan: Berapa &lt;x^2&gt;_T saat suhu mendekati nol mutlak? Jawaban: (1/2) x_0^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan fungsi partisi statistik lengkap berada di cabang Termodinamika dan Fisika Statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.4. Menuju osilator 2D Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lebar posisi termal lenyap menjadi nol pada suhu 0 K.</p>
  </details>
  <details>
  <summary><h3>E. Konfirmasi Kekekalan Norma Numerik pada Basis Truncated</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi sifat diagonalisasi terbatas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa seberapa besar orde matriks N yang diperlukan agar tingkat bawah konvergen.</p>
  <h4>Poin bahasan</h4>
  <p>Uji nilai eigen matriks H_N terhadap nilai eksak (n + 0,5) hbar omega.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi pemotongan basis N_max.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Susun matriks H ukuran N_max x N_max; (2) diagonalisasi; (3) bandingkan tingkat ke-k terhadap (k + 0,5) hbar omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk osilator murni, seluruh nilai eigen tepat bahkan di basis kecil; bila ditambah perturbasi x^4 lemah, N_max = 20 biasanya cukup untuk akurasi 5 digit pada 5 tingkat terbawah. Latihan: Berapa galat elemen [a, a^dagger] di baris terakhir matriks N = 5? Jawaban: -4 alih-alih +1.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi jembatan langsung ke Buku 22 (Grid Finit dan Nilai Eigen).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Membuka osilator multidimensi Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan N_max = 4 untuk menghitung tingkat ke-3 saat ada perturbasi anharmonik kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Osilator Harmonik 2D dan 3D serta Degenerasi</h2></summary>
<p><strong>Catatan:</strong> Memperluas metode tangga ke dimensi lebih tinggi dan mengkaji simetri SU(2) serta SU(3).</p>
  <details>
  <summary><h3>A. Osilator Harmonik 2D Isotropik</h3></summary>
  <p><strong>Catatan:</strong> Spektrum E = (n_x + n_y + 1) hbar omega dan degenerasi (N + 1)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi total dan tingkat degenerasi pada osilator dua dimensi berfrekuensi sama.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan variabel x dan y; operator tangga a_x dan a_y independen; bilangan kuantum total N = n_x + n_y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N = n_x + n_y; energi E_N = (N + 1) hbar omega; degenerasi g(N) = N + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk H = H_x + H_y; (2) jumlahkan energi E_(n_x) + E_(n_y); (3) cacah pasangan (n_x, n_y) berjumlah N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada N = 2, energi E_2 = 3 hbar omega memiliki 3 keadaan degenerat: (2,0), (1,1), dan (0,2). Latihan: Berapa energi dasar dan degenerasi pada N = 0? Jawaban: E_0 = 1,0 hbar omega dengan degenerasi 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Osilator 2D dalam medan magnet (tingkat Landau) dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3; Griffiths dan Schroeter (2018), Bab 4.1. Berlanjut ke osilator 3D Bab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan energi dasar 2D sebagai 0,5 hbar omega (lupa menjumlahkan 0,5 dari kedua sumbu).</p>
  </details>
  <details>
  <summary><h3>B. Osilator Harmonik 2D Anisotropik dan Lissajous</h3></summary>
  <p><strong>Catatan:</strong> Frekuensi omega_x != omega_y</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis pemecahan degenerasi ketika kedua sumbu memiliki konstanta pegas berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Hilangnya degenerasi umum; degenerasi rasional saat omega_x / omega_y berupa bilangan pecahan sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E = (n_x + 1/2) hbar omega_x + (n_y + 1/2) hbar omega_y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung masing-masing kuantum hbar omega_x dan hbar omega_y; (2) susun tabel tingkat energi terurut; (3) periksa apakah ada kombinasi berimpit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila omega_y = 2 omega_x, maka keadaan (n_x=2, n_y=0) dan (n_x=0, n_y=1) sama-sama berenergi 3,5 hbar omega_x (degenerasi rasional). Latihan: Berapa energi dasar jika omega_y = 3 omega_x? Jawaban: 2,0 hbar omega_x.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas orbit klasik Lissajous tak tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.1. Menuju osilator 3D Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio frekuensi irasional masih menghasilkan degenerasi sistematis seperti osilator isotropik.</p>
  </details>
  <details>
  <summary><h3>C. Osilator Harmonik 3D Isotropik</h3></summary>
  <p><strong>Catatan:</strong> Spektrum E_N = (N + 3/2) hbar omega</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung energi total dan rumus degenerasi segitiga (N+1)(N+2)/2 untuk osilator 3D.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan pada model kulit inti atom (nuclear shell model) dan sumur kuantum bola.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N = n_x + n_y + n_z; degenerasi g(N) = (N+1)(N+2)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tambahkan sumbu z ke sistem 2D; (2) hitung energi dasar (3/2) hbar omega; (3) evaluasi g(N) untuk N = 0, 1, 2, 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada N = 2, E_2 = 3,5 hbar omega memiliki degenerasi (3 x 4)/2 = 6 keadaan. Latihan: Berapa degenerasi pada kulit N = 3? Jawaban: (4 x 5)/2 = 10 keadaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemisahan koordinat bola dibahas pada Bab 11.D.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.2; Shankar (1994), Bab 12.6. Menuju basis bola Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan faktor 1/2 dari sumbu ketiga sehingga menulis energi dasar 3D sebagai 1,0 hbar omega.</p>
  </details>
  <details>
  <summary><h3>D. Osilator 3D dalam Koordinat Bola dan Paritas</h3></summary>
  <p><strong>Catatan:</strong> Bilangan kuantum radial n_r dan orbital l</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan kulit N menjadi subkulit momentum sudut l sesuai aturan paritas.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan N = 2 n_r + l; mengapa N genap hanya memuat l genap dan N ganjil hanya memuat l ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_r = 0, 1, 2, ...; l = N, N-2, ..., 0 atau 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan nilai N; (2) daftar semua l dengan paritas sama &lt;= N; (3) verifikasi sum (2l + 1) = (N+1)(N+2)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk N = 3 (ganjil), subkulit yang hadir adalah l = 1 (p, 3 keadaan) dan l = 3 (f, 7 keadaan); jumlah 3 + 7 = 10, cocok tepat dengan degenerasi Kartesius. Latihan: Subkulit apa saja yang mengisi kulit N = 2? Jawaban: l = 0 (s, 1 keadaan) dan l = 2 (d, 5 keadaan), total 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Kopling spin-orbit pengubah bilangan ajaib inti berada di cabang Fisika Nuklir.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 4.2. Menuju operator momentum sudut 2D Bab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan subkulit p (l=1) ke dalam kulit N = 2 yang berparitas genap.</p>
  </details>
  <details>
  <summary><h3>E. Operator Kuanta Melingkar a_+ dan a_- dalam 2D</h3></summary>
  <p><strong>Catatan:</strong> Basis momentum sudut L_z = hbar (n_+ - n_-)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan operator tangga kanan dan kiri yang sekaligus mendiagonalisasi H dan L_z.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi a_+/- = (a_x -/+ i a_y)/sqrt(2); nilai eigen L_z = hbar m.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_+, n_- &gt;= 0; bilangan kuantum azimut m = n_+ - n_-.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk a_+ dan a_-; (2) periksa H = hbar omega (N_+ + N_- + 1); (3) baca momentum sudut L_z = hbar (N_+ - N_-).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan dengan n_+ = 2 dan n_- = 0 memiliki energi E = 3 hbar omega dan momentum sudut L_z = +2 hbar (sirkulasi berlawanan jarum jam). Latihan: Berapa L_z jika n_+ = 1 dan n_- = 1? Jawaban: 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi fondasi langsung bagi tingkat Landau Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 3.10. Membuka kajian keadaan koheren Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira eigenstate Kartesius |1, 0&gt; memiliki nilai pasti momentum sudut L_z (padahal L_z = 0 hanya rata-rata).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Keadaan Koheren Osilator Harmonik (Glauber)</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan keadaan paling klasik yang berosilasi tanpa menyebar.</p>
  <details>
  <summary><h3>A. Definisi Keadaan Koheren a|alpha&gt; = alpha|alpha&gt;</h3></summary>
  <p><strong>Catatan:</strong> Ekspansi Poisson dalam basis |n&gt;</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun keadaan koheren dari kombinasi superposisi bilangan n yang meminimalkan ketidakpastian.</p>
  <h4>Poin bahasan</h4>
  <p>Koefisien c_n = e^(-|alpha|^2/2) alpha^n / sqrt(n!); probabilitas energi P(n) = e^(-|alpha|^2) |alpha|^(2n)/n!.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter kompleks alpha; &lt;N&gt; = |alpha|^2; varians (Delta N)^2 = |alpha|^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan |alpha| dari rata-rata kuanta energi; (2) substitusi ke rumus Poisson; (3) periksa nilai harap &lt;E&gt; = (|alpha|^2 + 1/2) hbar omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk alpha = 2, rata-rata kuanta &lt;N&gt; = 4,0 dan energi total &lt;E&gt; = 4,5 hbar omega dengan peluang di keadaan dasar P(0) = e^-4 = 1,83%. Latihan: Berapa simpangan baku jumlah kuanta Delta N untuk alpha = 3? Jawaban: 3,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail interferometri optika kuantum keadaan koheren berada di Buku 32 (cabang AMO).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3.1; Griffiths dan Schroeter (2018), Bab 2.3. Menuju gerak klasik Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keadaan koheren adalah eigenstate dari operator Hamiltonian H.</p>
  </details>
  <details>
  <summary><h3>B. Osilasi Klasik &lt;x(t)&gt; dan &lt;p(t)&gt; Tanpa Pelebaran</h3></summary>
  <p><strong>Catatan:</strong> Minimum Heisenberg sepanjang waktu</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa paket keadaan koheren berosilasi persis mengikuti orbit harmonik klasik tanpa pernah melebar.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi &lt;x(t)&gt; = sqrt(2) x_0 |alpha| cos(omega t - phi); varians tetap konstan Delta x = x_0/sqrt(2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo orbit A = sqrt(2) x_0 |alpha|; sudut fase awal phi = arg(alpha).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung alpha(t) = alpha e^(-i omega t); (2) evaluasi &lt;x(t)&gt; = sqrt(2) x_0 Re(alpha(t)); (3) cek Delta x Delta p = hbar/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika |alpha| = 10, amplitudo gerak pusat adalah 14,14 x_0 sedangkan lebar paketnya tetap 0,707 x_0 (hanya 5% dari amplitudo!). Latihan: Pada nilai |alpha| berapa rasio Delta x / A turun di bawah 1%? Jawaban: |alpha| &gt;= 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan batas klasik osilator makroskopis.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3.1. Menuju operator pergeseran Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira amplitudo klasik A = |alpha| x_0 tanpa faktor sqrt(2).</p>
  </details>
  <details>
  <summary><h3>C. Operator Pergeseran D(alpha) pada Osilator Mekanis</h3></summary>
  <p><strong>Catatan:</strong> D(alpha)|0&gt; = |alpha&gt;</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa keadaan koheren dibangun dari keadaan dasar dengan pergeseran di ruang fase x-p.</p>
  <h4>Poin bahasan</h4>
  <p>Relasi D(alpha) = exp(alpha a^dagger - alpha* a); transformasi D^dagger a D = a + alpha.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran posisi x_d = sqrt(2) x_0 Re(alpha) dan momentum p_d = sqrt(2) p_0 Im(alpha).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Uraikan alpha ke bagian riil dan imajiner; (2) petakan ke pergeseran awal (x_d, p_d); (3) terapkan D(alpha) pada vakum |0&gt;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil alpha = 2i menggeser osilator ke posisi x_d = 0 dengan dorongan momentum awal p_d = 2 sqrt(2) p_0 = 2,828 p_0. Latihan: Nilai alpha mana yang sesuai dengan melepas osilator dari diam di x_d = 3 sqrt(2) x_0? Jawaban: alpha = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Diterapkan pada pemaksaan osilator Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Menuju ketidakpastian Bab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan pergeseran momentum p_d tanpa menyertakan faktor imajiner i pada alpha.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakortogonalan dan Kelengkapan Lebih (Overcomplete)</h3></summary>
  <p><strong>Catatan:</strong> Tumpang tindih e^(-|alpha-beta|^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dua keadaan koheren berbeda tidak ortogonal namun tetap membentuk resolusi identitas.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus |&lt;beta|alpha&gt;|^2 = e^(-|alpha - beta|^2); integral (1/pi) int |alpha&gt;&lt;alpha| d^2 alpha = I.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak kompleks |alpha - beta|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung jarak kuadrat |alpha - beta|^2; (2) evaluasi eksponensial negatifnya; (3) periksa batas |alpha - beta| -&gt; tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keadaan |alpha = 1&gt; dan |beta = 0&gt; memiliki tumpang tindih |&lt;0|1&gt;|^2 = e^-1 = 0,368 (36,8%), sangat jauh dari ortogonal. Latihan: Berapa tumpang tindih jika alpha = 2 dan beta = -2? Jawaban: e^-16 = 1,13e-7.</p>
  <h4>Batas Cakupan</h4>
  <p>Penting dalam representasi path integral keadaan koheren.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Menuju visualisasi ruang fase Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan {|alpha&gt;} membentuk basis ortonormal seperti basis Fock {|n&gt;}.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Orbit Ruang Fase dan Distribusi Wigner</h3></summary>
  <p><strong>Catatan:</strong> Lingkaran vakum mengorbit titik asal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambarkan evolusi keadaan koheren sebagai lingkaran berputar berjari-jari konstan di bidang x-p.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi Wigner Gaussian positif; rotasi sudut omega t searah jarum jam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat ruang fase (x/x_0, p/p_0); jari-jari lingkaran 1/sqrt(2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Plot titik pusat di (Re alpha, Im alpha) sqrt(2); (2) gambar lingkaran ketidakpastian tetap di sekelilingnya; (3) putar vektor posisi terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi besar alpha = 10, ukuran lingkaran 0,707 tampak seperti titik klasik yang mengorbit lingkaran berjari-jari 14,14. Latihan: Pada t = T/4, ke kuadran mana titik yang berawal di sumbu +x berpindah? Jawaban: Sumbu -p.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup kajian keadaan koheren sebelum beralih ke medan magnet Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3. Membuka aplikasi tingkat Landau Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar fungsi Wigner keadaan koheren berbentuk elips berdenyut (padahal tetap bulat).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Elektron dalam Medan Magnet: Tingkat Landau</h2></summary>
<p><strong>Catatan:</strong> Memetakan gerak siklotron bermuatan dalam medan magnet seragam tepat ke osilator harmonik 1D.</p>
  <details>
  <summary><h3>A. Hamiltonian Minimal Coupling pada Gauge Landau</h3></summary>
  <p><strong>Catatan:</strong> Penggantian p -&gt; p - q A dengan A = (0, B x, 0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana gerak partikel bermuatan dalam medan magnet B z_hat tereduksi menjadi osilator harmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi siklotron omega_c = |q| B / m; pusat pemandu orbit x_0 = p_y / (q B).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B (T); omega_c (rad/s); panjang magnetik l_B = sqrt(hbar / (|q| B)) (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Masukkan A = (0, B x, 0) ke H = (p - qA)^2/(2m); (2) pisahkan momentum bebas p_y dan p_z; (3) identifikasi osilator harmonik sumbu x berpusat di x_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elektron dalam medan magnet kuat B = 10 T memiliki frekuensi siklotron omega_c = 1,759e12 rad/s (hbar omega_c = 1,158 meV) dan panjang magnetik l_B = 8,11 nm. Latihan: Berapa panjang magnetik l_B pada B = 2,5 T? Jawaban: 2 x 8,11 = 16,2 nm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek Hall kuantum fraksional.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.7; Griffiths dan Schroeter (2018), Bab 4.5. Menuju spektrum energi Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa dalam gauge Landau, sumbu y tampak bebas tetapi p_y tetap masuk sebagai penggeser pusat orbit x_0.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Energi Tingkat Landau E_n = (n + 1/2) hbar omega_c</h3></summary>
  <p><strong>Catatan:</strong> Kuantisasi energi siklotron</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak tingkat energi magnetik dan membandingkannya dengan energi termal k_B T.</p>
  <h4>Poin bahasan</h4>
  <p>Suku gerak bebas p_z^2/(2m) sepanjang medan; pengabaian spin Zeeman sementara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n = 0, 1, 2, ... (indeks Landau); hbar omega_c (meV).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung hbar omega_c = (0,1158 meV/T) x B untuk elektron bebas; (2) tambahkan energi dasar 0,5 hbar omega_c; (3) cek kondisi observasi hbar omega_c &gt;&gt; k_B T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada B = 10 T, hbar omega_c = 1,16 meV (suhu ekuivalen 13,4 K), sehingga observasi tingkat Landau memerlukan pendinginan kriogenik sekitar 1-4 K. Latihan: Berapa hbar omega_c dalam semikonduktor bermassa efektif m* = 0,067 m_e pada B = 10 T? Jawaban: 1,158 / 0,067 = 17,3 meV.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek massa efektif padat dibahas di cabang Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.7. Menuju degenerasi makroskopis Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengamati osilasi kuantum Landau pada suhu ruang untuk elektron bebas pada medan magnet biasa.</p>
  </details>
  <details>
  <summary><h3>C. Degenerasi Makroskopis Tingkat Landau</h3></summary>
  <p><strong>Catatan:</strong> g = |q| B A / h = Phi_B / Phi_0</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung berapa banyak keadaan elektron yang dapat menempati satu tingkat Landau pada sampel seluas A.</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan dengan kuantum fluks magnetik Phi_0 = h / e = 4,136e-15 Wb.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas sampel 2D A (m^2); kerapatan degenerasi n_L = B / Phi_0 (m^-2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung fluks magnetik total Phi_B = B A; (2) bagi dengan kuantum fluks Phi_0 = h/e; (3) bulatkan ke kapasitas keadaan per tingkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada B = 10 T, kerapatan keadaan per tingkat Landau adalah 10 / 4,136e-15 = 2,418e15 m^-2 (2,42e11 cm^-2). Latihan: Jika kerapatan elektron 2D sama dengan 4,84e11 cm^-2, berapa faktor pengisian nu pada B = 10 T? Jawaban: nu = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar fisis Efek Hall Kuantum Integer (IQHE).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.7. Menuju efek Zeeman spin Bab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Phi_0 = h / (2e) (kuantum fluks superkonduktor) alih-alih h / e untuk elektron tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Penambahan Kopling Spin Zeeman</h3></summary>
  <p><strong>Catatan:</strong> E_(n, m_s) = (n + 1/2) hbar omega_c + g mu_B B m_s</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan kuantisasi orbital Landau dengan pemecahan spin Zeeman dalam medan magnet.</p>
  <h4>Poin bahasan</h4>
  <p>Kesamaan unik hbar omega_c = 2 mu_B B untuk elektron bebas g = 2 sehingga tingkat saling berimpit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>mu_B = e hbar / (2 m_e) = 5,788e-5 eV/T; m_s = +/- 1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung suku orbital (n + 0,5) hbar omega_c; (2) tambahkan +/- 0,5 g mu_B B; (3) amati tingkat dasar n=0, spin-down tepat bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk elektron bebas (g = 2), keadaan (n=0, spin-up) dan (n=1, spin-down) keduanya berenergi tepat 1,0 hbar omega_c. Latihan: Berapa energi tingkat dasar (n=0, spin-down) untuk elektron bebas g = 2? Jawaban: 0 (tepat saling membatalkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Anomali g-2 elektron dibahas di cabang TQM.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.7. Menuju gauge simetrik Bab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan faktor g* != 2 saat memodelkan sumur kuantum semikonduktor.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan dengan Osilator 2D pada Gauge Simetrik</h3></summary>
  <p><strong>Catatan:</strong> A = (1/2) B x r</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan tingkat Landau kembali ke operator tangga melingkar Bab 11.E.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi Fock-Darwin; penggunaan pada titik kuantum magnetik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter l_B; bilangan kuantum n_r dan m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ganti gauge Landau ke gauge simetrik; (2) identifikasi dua operator tangga a_+ dan a_-; (3) verifikasi degenerasi bebas terhadap m &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada keadaan dasar tingkat Landau (n = 0), fungsi gelombang simetrik berbentuk z^m exp(-|z|^2 / (4 l_B^2)) dengan puncak jari-jari di r = sqrt(2m) l_B. Latihan: Di jari-jari mana puncak probabilitas keadaan m = 8 berada? Jawaban: 4 l_B.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup aplikasi medan magnet sebelum masuk ke osilator anharmonik Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.7. Membuka kajian perturbasi &amp; WKB Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perubahan gauge mengubah spektrum energi atau degenerasi tingkat Landau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Hampiran WKB dan Osilator Anharmonik</h2></summary>
<p><strong>Catatan:</strong> Menguji metode hampiran semiklasik dan perturbasi terhadap solusi eksak osilator harmonik.</p>
  <details>
  <summary><h3>A. Kuantisasi Bohr-Sommerfeld / WKB pada Sumur Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Tepat eksak untuk semua n!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa aturan kuantisasi WKB int p dx = (n + 1/2) pi hbar menghasilkan spektrum eksak osilator harmonik.</p>
  <h4>Poin bahasan</h4>
  <p>Dua titik balik lunak menyumbang fase Maslov 2 x pi/4 = pi/2; integral luas elips ruang fase.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksi klasik oint p dx = 2pi E / omega.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung integral luas elips p(x) = sqrt(2m(E - (1/2)m omega^2 x^2)); (2) samakan dengan (n + 1/2) h; (3) dapatkan E_n = (n + 1/2) hbar omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi E = 5,5 hbar omega, luas elips ruang fase adalah oint p dx = 11 pi hbar = 5,5 h, tepat cocok dengan n = 5. Latihan: Berapa fase Maslov total untuk dua titik balik lunak? Jawaban: pi/2 (setara konstanta +1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode WKB umum dibahas lebih lengkap di buku terpisah dalam rumpun ini.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 9.2. Berlanjut ke perturbasi anharmonik x^4 Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap WKB hanya akurat di n sangat besar pada osilator harmonik, padahal untuk potensial kuadratik murni hasilnya eksak di semua n.</p>
  </details>
  <details>
  <summary><h3>B. Perturbasi Anharmonik Kuartik H' = lambda x^4</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran energi orde satu yang melanggar keseragaman</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung koreksi energi tingkat ke-n akibat suku non-harmonik orde empat.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan hasil &lt;n|x^4|n&gt; dari Bab 4.D; pelebaran jarak antar tingkat energi untuk lambda &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>lambda (J/m^4); parameter tanpa dimensi epsilon = lambda x_0^4 / (hbar omega).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung E_n^(1) = lambda &lt;n|x^4|n&gt;; (2) substitusikan (3/4)(2n^2 + 2n + 1) x_0^4; (3) cek syarat epsilon n &lt;&lt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila epsilon = 0,010, koreksi pada n = 0 adalah +0,0075 hbar omega (1,5% dari E_0), sedangkan pada n = 5 naik menjadi +0,4575 hbar omega. Latihan: Berapa koreksi orde satu untuk n = 2 pada epsilon = 0,010? Jawaban: 0,0975 hbar omega.</p>
  <h4>Batas Cakupan</h4>
  <p>Deret perturbasi x^4 bersifat asimtotik (divergen di orde sangat tinggi).</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 7.1. Menuju perturbasi kubik x^3 Bab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fakta bahwa berapapun kecilnya lambda &gt; 0, koreksi n besar selalu melampaui jarak tingkat hbar omega.</p>
  </details>
  <details>
  <summary><h3>C. Perturbasi Anharmonik Kubik H' = g x^3</h3></summary>
  <p><strong>Catatan:</strong> Orde satu nol, koreksi negatif orde dua</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa suku asimetris x^3 hanya muncul mulai perturbasi orde kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Paritas ganjil memaksa &lt;n|x^3|n&gt; = 0; aturan seleksi Delta n = +/- 1 dan +/- 3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g (J/m^3); E_n^(2) = -(g^2 x_0^6 / (hbar omega)) (30 n^2 + 30 n + 11) / 16.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan simetri paritas untuk memastikan E_n^(1) = 0; (2) hitung elemen matriks off-diagonal ke n +/- 1 dan n +/- 3; (3) jumlahkan suku perturbasi orde dua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk g x_0^3 / (hbar omega) = 0,10, koreksi orde dua di keadaan dasar n = 0 adalah -0,01 x 11 / 16 = -0,00688 hbar omega. Latihan: Berapa tanda koreksi orde dua pada keadaan dasar setiap sistem? Jawaban: Selalu negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Suku kubik menyebabkan jarak tingkat vibrasi molekul semakin menyempit di n tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.1. Menuju metode variasional Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung E_n^(2) untuk x^3 dengan hanya memasukkan keadaan antara n +/- 1 dan melupakan n +/- 3.</p>
  </details>
  <details>
  <summary><h3>D. Metode Variasional pada Osilator Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Uji fungsi Gaussian dan fungsi non-Gaussian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi batas atas energi Rayleigh-Ritz menggunakan fungsi uji coba.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil eksak bila fungsi uji berupa Gaussian; galat kecil pada fungsi eksponensial atau rasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_var = &lt;psi_trial|H|psi_trial&gt; / &lt;psi_trial|psi_trial&gt; &gt;= E_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih fungsi uji berparameter alpha; (2) hitung &lt;T&gt; dan &lt;V&gt;; (3) minimisasi terhadap alpha dan bandingkan dengan 0,5 hbar omega.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi uji Cauchy-Lorentz psi(x) = 1/(x^2 + a^2) memberi E_var = 0,559 hbar omega (hanya 11,8% di atas eksak!). Latihan: Berapa persen galat jika fungsi uji Gaussian e^(-b x^2) dioptimalkan? Jawaban: 0% (tepat eksak).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode variasional umum dibahas di buku sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 8.1. Menuju getaran molekul Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi variasional boleh lebih rendah dari energi dasar eksak.</p>
  </details>
  <details>
  <summary><h3>E. Getaran Molekul Diatomik: Model Morse vs Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Batas disosiasi ikatan kimia</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan potensi harmonik parabola dengan potensial Morse yang memungkinkan molekul putus.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter kedalaman disosiasi D_e dan konstanta anharmonisitas x_e; jarak tingkat menyempit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>E_v = hbar omega_0 (v + 1/2) - x_e hbar omega_0 (v + 1/2)^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi omega_0 dan x_e dari spektrum inframerah; (2) hitung jarak tingkat E_(v+1) - E_v; (3) temukan batas disosiasi saat jarak tingkat menyentuh nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Molekul CO memiliki hbar omega_0 = 2170 cm^-1 dan x_e omega_0 = 13,3 cm^-1 sehingga jarak v=0-&gt;1 adalah 2143 cm^-1 dan v=1-&gt;2 menyusut ke 2117 cm^-1. Latihan: Berapa banyak tingkat vibrasi terikat kasar untuk x_e = 0,0061? Jawaban: Sekitar 1/(2 x_e) ~ 82 tingkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Spektroskopi rotasi-vibrasi lengkap berada di cabang AMO.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.3. Membuka aplikasi fonon di padatan dan foton di cavity Bab 15-17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model harmonik murni untuk menghitung energi disosiasi ikatan molekul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Osilator Dipaksa (Driven) dan Transisi Antar Tingkat</h2></summary>
<p><strong>Catatan:</strong> Mengkaji bagaimana gaya luar F(t) mengeksitasi osilator dari keadaan dasar ke keadaan koheren.</p>
  <details>
  <summary><h3>A. Hamiltonian Osilator Dipaksa F(t) x</h3></summary>
  <p><strong>Catatan:</strong> Pembangkitan keadaan koheren oleh gaya klasik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa gaya eksternal F(t) mengubah keadaan dasar |0&gt; tepat menjadi keadaan koheren |alpha(t)&gt;.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus alpha(t) = (i / sqrt(2 hbar m omega)) int_0^t F(t') e^(i omega t') dt'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya luar F(t) (N); spektrum Fourier F_tilde(omega).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Integralkan F(t') e^(i omega t') sepanjang durasi gaya; (2) hitung |alpha|^2 sebagai rata-rata kuanta terserap; (3) evaluasi distribusi Poisson P(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika energi klasik yang dipindahkan gaya ke osilator diam sebesar W_kl = 2,5 hbar omega, maka &lt;n&gt; = 2,5 dan peluang sistem tetap di n = 0 adalah e^-2,5 = 8,2%. Latihan: Berapa peluang tereksitasi ke n = 1 pada W_kl = 2,5 hbar omega? Jawaban: 2,5 e^-2,5 = 20,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar fisis kopling medan klasik pada rongga optik.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.7. Menuju gaya resonansi Bab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gaya dorong singkat pada resonansi hanya memindahkan sistem ke n = 1 saja.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Sinusoidal Resonansi vs Non-Resonansi</h3></summary>
  <p><strong>Catatan:</strong> Pertumbuhan kuadratik energi pada resonansi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi perpindahan energi saat frekuensi gaya cocok atau melenceng dari omega.</p>
  <h4>Poin bahasan</h4>
  <p>Detuning Delta = omega_drive - omega; osilasi Rabi-klasik energi di luar resonansi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo gaya F_0 (N); detuning Delta (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Integralkan sin(omega_drive t) e^(i omega t); (2) amati pertumbuhan linier |alpha| proporsional t saat Delta = 0; (3) amati osilasi terikat saat Delta != 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat Delta = 0, energi terserap tumbuh sebagai t^2; jika detuning Delta != 0, energi maksimum dibatasi (F_0^2 / (2 m Delta^2)). Latihan: Jika detuning diperbesar 2 kali lipat, berapa penurunan energi maksimum yang terserap? Jawaban: Turun menjadi 1/4 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Efek redaman disipasi membatasi pertumbuhan tak hingga (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.7. Menuju aplikasi energi pulsa Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi osilator harmonik terresonansi tumbuh linear terhadap waktu (padahal kuadratik t^2 tanpa redaman).</p>
  </details>
  <details>
  <summary><h3>C. Aturan Emas Fermi untuk Gaya Sinusoidal Lemah</h3></summary>
  <p><strong>Catatan:</strong> Laju transisi 0 -&gt; 1 pada perturbasi harmonik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan laju serapan energi dari tingkat n ke n + 1 menggunakan perturbasi bergantung waktu orde satu.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor elemen matriks |&lt;n+1|x|n&gt;|^2 = (n+1) x_0^2 / 2; mengapa serapan lebih cepat pada n tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F_0 (N); waktu durasi pulsa tau.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan c_1(t) = (-i/hbar) &lt;1|F_0 x/2|0&gt; tau pada resonansi; (2) kuadratkan untuk probabilitas P_(0-&gt;1); (3) cek batas P &lt;&lt; 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila probabilitas transisi 0 -&gt; 1 dalam 1 ns adalah 0,02, maka pada tingkat awal n = 4 probabilitas transisi 4 -&gt; 5 mencapai 5 x 0,02 = 0,10. Latihan: Berapa rasio probabilitas transisi 2 -&gt; 3 terhadap 0 -&gt; 1? Jawaban: 3 banding 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk gaya kuat diperlukan solusi eksak keadaan koheren Bab 15.A.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 11.2. Menuju transisi dipol rongga Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor (n + 1) saat menghitung laju eksitasi dari tingkat n &gt; 0.</p>
  </details>
  <details>
  <summary><h3>D. Sifat Simetri Penyerapan dan Emisi Terstimulasi</h3></summary>
  <p><strong>Catatan:</strong> Laju naik (n+1) vs laju turun n</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan rasio koefisien Einstein B dan A langsung dari sifat operator a^dagger dan a.</p>
  <h4>Poin bahasan</h4>
  <p>Keterkaitan probabilitas penyerapan (n+1) dan emisi (n) dengan faktor statistik bosonik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah foton rongga n; rasio (n+1)/n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi |&lt;n+1|a^dagger|n&gt;|^2 = n + 1; (2) evaluasi |&lt;n-1|a|n&gt;|^2 = n; (3) identifikasi suku +1 sebagai emisi spontan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam mode rongga berisi tepat n = 10 foton, laju emisi terstimulasi 10 kali laju emisi spontan, sedangkan laju total emisi adalah 11 kali emisi spontan. Latihan: Apa yang terjadi saat n = 0 (vakum)? Jawaban: Laju emisi terstimulasi 0, namun emisi spontan tetap 1 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman interaksi atom-rongga dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.8. Menuju aplikasi foton di cavity Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa asal suku +1 dari komutator [a, a^dagger] = 1 yang melahirkan emisi spontan.</p>
  </details>
  <details>
  <summary><h3>E. Konfirmasi Kekekalan Norma pada Sistem Terdorong</h3></summary>
  <p><strong>Catatan:</strong> Cek sum P(n, t) = 1 sepanjang evolusi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi probabilitas Poisson saat gaya luar bekerja.</p>
  <h4>Poin bahasan</h4>
  <p>Normalisasi eksak fungsi pembangkit D(alpha(t)) yang bersifat uniter.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total probabilitas sum_(n=0)^inf P(n, t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung alpha(t); (2) bentuk P(n) = e^(-|alpha|^2) |alpha|^(2n)/n!; (3) pastikan penjumlahan total selalu 1,000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada |alpha| = 1, P(0)=0,368, P(1)=0,368, P(2)=0,184, P(3)=0,061, P(&gt;=4)=0,019 sehingga jumlah total tepat 1,000. Latihan: Berapa peluang mendeteksi &gt;= 1 kuanta saat |alpha| = 1? Jawaban: 1 - 0,368 = 0,632.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup persiapan menuju aplikasi foton dan fonon.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Membuka aplikasi foton di cavity Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hanya suku 0 dan 1 pada gaya kuat lalu mengira norm tidak kekal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Foton di Dalam Rongga (Cavity QED Dasar)</h2></summary>
<p><strong>Catatan:</strong> Menerapkan kuantisasi osilator harmonik pada mode elektromagnetik di antara dua cermin.</p>
  <details>
  <summary><h3>A. Kuantisasi Mode Tunggal di Rongga Fabry-Perot</h3></summary>
  <p><strong>Catatan:</strong> Mode gelombang berdiri k_m = m pi / L</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan frekuensi sudut dan energi medan listrik per foton di dalam rongga optik panjang L.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat batas E = 0 pada kedua cermin ideal; kerapatan energi medan elektromagnetik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang rongga L (m); volume mode V (m^3); frekuensi omega_m = m pi c / L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan k_m = m pi / L; (2) hitung energi vakum per mode hbar omega_m / 2; (3) tentukan medan listrik vakum E_vac = sqrt(hbar omega / (2 eps_0 V)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rongga gelombang mikro panjang L = 1,0 cm (V = 1,0e-6 m^3) mode m = 1 memiliki f = 15 GHz dan medan listrik per foton E_vac = sqrt(1,055e-34 x 9,42e10 / (2 x 8,85e-12 x 1e-6)) = 0,0237 V/m. Latihan: Berapa E_vac jika volume rongga diperkecil 100 kali? Jawaban: Naik 10 kali menjadi 0,237 V/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Interaksi multi-mode penuh dibahas pada cabang AMO (Buku 32).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 7.11; Griffiths dan Schroeter (2018), Bab 11. Menuju model Jaynes-Cummings Bab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran volume mode V sehingga mengira kuat medan satu foton hanya bergantung pada frekuensi.</p>
  </details>
  <details>
  <summary><h3>B. Model Jaynes-Cummings: Atom Dua Tingkat dan Satu Foton</h3></summary>
  <p><strong>Catatan:</strong> Osilasi Rabi vakum</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pertukaran energi bolak-balik antara satu atom dan satu foton di dalam rongga.</p>
  <h4>Poin bahasan</h4>
  <p>Hamiltonian H_JC = hbar omega a^dagger a + (1/2) hbar omega_0 sigma_z + hbar g (a sigma_+ + a^dagger sigma_-).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta kopling g (rad/s); frekuensi Rabi pada n foton Omega_n = 2 g sqrt(n + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pasangkan keadaan |e, n&gt; dan |g, n+1&gt;; (2) bentuk matriks 2x2 pada resonansi; (3) baca pemisahan energi 2 hbar g sqrt(n + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meski rongga awalnya kosong (n = 0), atom tereksitasi |e, 0&gt; tetap bertukar energi dengan |g, 1&gt; pada frekuensi Rabi vakum 2 g. Latihan: Berapa rasio frekuensi Rabi saat n = 3 dibanding n = 0? Jawaban: sqrt(4/1) = 2,0 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi model Rabi penuh tanpa approksimasi gelombang putar (RWA).</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.8. Menuju rezim strong coupling Bab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap atom tereksitasi di rongga vakum resonansi tinggi tidak akan berosilasi kembali menyerap fotonnya sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Kualitas Q Rongga dan Laju Kehilangan Foton</h3></summary>
  <p><strong>Catatan:</strong> kappa = omega / Q</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai berapa lama satu foton bertahan memantul di dalam rongga sebelum bocor keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan Q terhadap reflektansi cermin R; syarat strong coupling g &gt; (kappa, gamma).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Q (tak berdimensi); laju peluruhan energi rongga kappa (s^-1); umur foton tau_cav = 1/kappa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung kappa = omega / Q; (2) hitung waktu hidup foton tau_cav = Q / omega; (3) bandingkan dengan periode osilasi Rabi pi/g.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rongga gelombang mikro f = 5 GHz (omega = 3,14e10 rad/s) dengan Q = 1,0e8 memiliki umur foton tau_cav = 3,18 ms. Latihan: Berapa nilai kappa untuk rongga Q = 1,0e6 pada frekuensi sama? Jawaban: 3,14e4 s^-1 (umur 31,8 us).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fabrikasi cermin dielektrik Bragg.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.8. Menuju aplikasi superkonduktor Bab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur laju peluruhan amplitudo medan (kappa/2) dengan laju peluruhan energi/foton (kappa).</p>
  </details>
  <details>
  <summary><h3>D. Sirkuit LC Superkonduktor sebagai Osilator Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Transmon dan kuantisasi fluks-muatan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana induktor L dan kapasitor C tanpa hambatan membentuk osilator kuantum buatan.</p>
  <h4>Poin bahasan</h4>
  <p>Analogi muatan Q &lt;-&gt; posisi x dan fluks Phi &lt;-&gt; momentum p; frekuensi omega = 1/sqrt(LC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi L (H); kapasitansi C (F); impedansi karakteristik Z_0 = sqrt(L/C) (ohm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis H = Q^2/(2C) + Phi^2/(2L); (2) terapkan [Q, Phi] = i hbar; (3) nyatakan Q dan Phi dalam operator tangga a dan a^dagger.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Resonator LC dengan L = 10 nH dan C = 100 fF berfrekuensi f = 1/(2pi sqrt(1e-21)) = 5,03 GHz (hbar omega = 20,8 ueV) dengan Z_0 = 316 ohm. Latihan: Berapa frekuensi jika C dinaikkan menjadi 400 fF? Jawaban: 2,52 GHz (setengahnya).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan anharmonisitas Josephson junction untuk qubit dibahas di cabang Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Menutup Bab 16 menuju fonon di padatan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sirkuit LC biasa (linier) bisa langsung dipakai sebagai qubit tanpa elemen nonlinier Josephson.</p>
  </details>
  <details>
  <summary><h3>E. Deteksi Foton Non-Destruktif (QND) pada Rongga</h3></summary>
  <p><strong>Catatan:</strong> Pembacaan dispersif tanpa menyerap foton</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep menggeser frekuensi resonansi atom sebanding jumlah foton n di rongga.</p>
  <h4>Poin bahasan</h4>
  <p>Hamiltonian dispersif H_disp ~ (hbar g^2 / Delta) a^dagger a sigma_z; syarat Delta &gt;&gt; g.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Detuning besar Delta (rad/s); pergeseran AC Stark per foton chi = g^2 / Delta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan |Delta| &gt;&gt; g; (2) ukur pergeseran frekuensi atom sebesar 2 chi n; (3) baca nilai n tanpa menghancurkan foton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika g/(2pi) = 50 MHz dan Delta/(2pi) = 1000 MHz, pergeseran frekuensi per foton adalah chi/(2pi) = 2,5 MHz. Latihan: Berapa total pergeseran frekuensi jika terdapat n = 4 foton di rongga? Jawaban: 10,0 MHz (atau 20 MHz penuh antar tingkat).</p>
  <h4>Batas Cakupan</h4>
  <p>Protokol pemetaan state penuh berada di cabang Informasi Kuantum.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 5.8. Membuka aplikasi fonon di padatan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rezim resonansi Delta = 0 untuk pembacaan QND yang justru menyerap foton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Fonon di Dalam Padatan (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Menerapkan kuantisasi mode normal osilator harmonik pada getaran kisi atom 1D.</p>
  <details>
  <summary><h3>A. Rantai Atom 1D Seragam dan Hubungan Dispersi</h3></summary>
  <p><strong>Catatan:</strong> omega(q) = 2 sqrt(K/M) |sin(q a / 2)|</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi getaran mode normal fonon akustik pada rantai atom linier.</p>
  <h4>Poin bahasan</h4>
  <p>Kopling pegas K antar atom bermassa M berjarak kisi a; batas zona Brillouin -pi/a hingga pi/a.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta pegas kisi K (N/m); massa atom M (kg); jarak kisi a (m); bilangan gelombang q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis persamaan gerak Newton untuk atom ke-j; (2) masukkan gelombang bidang u_j = A e^(i(q j a - omega t)); (3) selesaikan omega(q).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk omega_max = 2 sqrt(K/M) = 4,0e13 rad/s, di tepi zona Brillouin (q = pi/a) frekuensi mencapai 4,0e13 rad/s; di tengah zona (q = pi/(2a)) bernilai 2,83e13 rad/s. Latihan: Bagaimana perilaku omega(q) saat q a &lt;&lt; 1? Jawaban: Linear omega ~ v_s q (kecepatan bunyi v_s = a sqrt(K/M)).</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur pita fonon 3D kristal nyata dibahas di cabang Fisika Zat Padat dan Material.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.4. Berlanjut ke kuantisasi fonon Bab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap frekuensi getaran kisi tidak memiliki batas atas seperti gelombang suara di medium kontinu.</p>
  </details>
  <details>
  <summary><h3>B. Kuantisasi Energi Fonon dan Jumlah Fonon Termal</h3></summary>
  <p><strong>Catatan:</strong> E_q = hbar omega_q (n_q + 1/2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan tiap mode gelombang normal q ke dalam satu osilator harmonik kuantum independen.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi Planck-Bose-Einstein untuk rata-rata fonon termal pada suhu T.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n_q = 1 / (exp(hbar omega_q / (k_B T)) - 1); energi titik nol kisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung energi fonon hbar omega_q; (2) bagi dengan k_B T; (3) evaluasi jumlah fonon termal n_q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fonon energi 25 meV pada suhu kamar (k_B T = 25,85 meV) memiliki jumlah fonon rata-rata n_q = 1/(e^0,967 - 1) = 0,613. Latihan: Berapa nilai n_q untuk fonon 50 meV di suhu 77 K (k_B T = 6,64 meV)? Jawaban: 1/(e^7,53 - 1) = 5,4e-4 (hampir membeku).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi fonon-fonon anharmonik (konduktivitas termal).</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.4. Menuju kapasitas panas Einstein Bab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kapasitas panas padatan dengan memakai energi klasik k_B T di suhu kriogenik rendah.</p>
  </details>
  <details>
  <summary><h3>C. Model Einstein untuk Kapasitas Panas Padatan</h3></summary>
  <p><strong>Catatan:</strong> Koreksi kuantum hukum Dulong-Petit</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan penurunan kapasitas panas padatan saat suhu turun di bawah suhu Einstein Theta_E.</p>
  <h4>Poin bahasan</h4>
  <p>Asumsi N atom 3D = 3N osilator harmonik independen berfrekuensi sama omega_E.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Theta_E = hbar omega_E / k_B; C_V = 3 N k_B (x^2 e^x) / (e^x - 1)^2 dengan x = Theta_E / T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan x = Theta_E / T; (2) hitung faktor Einstein (x^2 e^x)/(e^x - 1)^2; (3) cek batas tinggi (1) dan rendah (e^-x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = Theta_E (x = 1), kapasitas panas turun menjadi 3 N k_B x (2,718 / 1,718^2) = 0,921 x 3 N k_B. Latihan: Berapa batas suhu tinggi dari C_V Einstein? Jawaban: 3 R per mol (hukum Dulong-Petit).</p>
  <h4>Batas Cakupan</h4>
  <p>Model Debye T^3 dibahas rinci di Fisika Zat Padat dan Fisika Statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3. Menuju perbandingan fonon vs foton Bab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus C_V = 3R pada suhu sangat rendah mendekati nol mutlak.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Foton vs Fonon sebagai Boson Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Persamaan dan perbedaan fundamental</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kuanta elektromagnetik (foton) dengan kuanta getaran kisi (fonon) dalam satu tabel konsep.</p>
  <h4>Poin bahasan</h4>
  <p>Sama: Hamiltonian a^dagger a + 1/2, statistik Bose-Einstein, tanpa kekekalan jumlah partikel. Beda: medium pembawa, kecepatan c vs v_s, cutoff zona Brillouin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan rambat c = 3e8 m/s vs v_s ~ 5000 m/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bandingkan panjang gelombang pada energi sama; (2) evaluasi skala momentum hbar q; (3) rangkum peran medium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada energi 0,05 eV, panjang gelombang foton inframerah sekitar 24,8 um sedangkan fonon akustik (v_s = 5000 m/s) hanya sekitar 0,41 nm (orde jarak atom!). Latihan: Mana yang memiliki momentum jauh lebih besar pada energi yang sama? Jawaban: Fonon (faktor c / v_s ~ 60.000 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas cakupan terhadap Fisika Zat Padat.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.4. Menuju batas cakupan Bab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan fonon mendekati kecepatan cahaya c.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Terhadap Fisika Zat Padat Kristal</h3></summary>
  <p><strong>Catatan:</strong> Demarkasi tegas menuju cabang Zat Padat</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan model pengantar osilator 1D Buku 21 dari analisis kristalografi 3D, cabang optik-akustik, dan hamburan neutron inelastik.</p>
  <h4>Poin bahasan</h4>
  <p>Topik yang dilimpahkan: kristal diatomik, zona Brillouin 3D, interaksi elektron-fonon BCS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cabang tujuan: 06. Fisika Zat Padat dan Material (rumpun Fonon dan Sifat Termal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan Buku 21 untuk fondasi aljabar a, a^dagger dan energi kuanta; (2) alihkan perhitungan sifat termal material nyata ke cabang Fisika Zat Padat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung energi satu kuantum getaran kisi hbar omega = 30 meV termasuk lingkup Buku 21; memetakan seluruh spektrum dispersi silikon 3D berada di cabang Fisika Zat Padat. Latihan: Cabang mana yang mengkaji teori superkonduktivitas BCS akibat pasangan Cooper berperantara fonon? Jawaban: Fisika Zat Padat dan Material.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 menuju sintesis akhir Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7.4. Menuju sintesis akhir Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperpanjang bab kristalografi kompleks di dalam buku mekanika kuantum dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Persamaan, dan Transisi ke Buku 22</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh hasil osilator harmonik kuantum sebelum masuk ke metode grid numerik.</p>
  <details>
  <summary><h3>A. Tabel Sintesis Rumus Pokok Osilator Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Delapan persamaan kunci satu halaman</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengompilasi operator tangga, energi, normalisasi, ketidakpastian, keadaan koheren, dan Landau.</p>
  <h4>Poin bahasan</h4>
  <p>H, [a, a^dagger]=1, E_n, &lt;x^2&gt;, &lt;x^4&gt;, H_n, alpha(t), dan omega_c.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala dasar x_0 = sqrt(hbar/(m omega)) dan p_0 = sqrt(hbar m omega).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan x_0 dan p_0; (2) pilih metode aljabar atau analitik; (3) periksa konsistensi dimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 2, E_2 = 2,5 hbar omega, &lt;x^2&gt; = 2,5 x_0^2, &lt;p^2&gt; = 2,5 p_0^2, Delta x Delta p = 2,5 hbar, dan &lt;T&gt; = &lt;V&gt; = 1,25 hbar omega. Latihan: Verifikasi &lt;x^2&gt; + &lt;p^2&gt;/(m^2 omega^2) pada n = 2. Jawaban: 5,0 x_0^2 (= 2 E_2 / (m omega^2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkuman ringkas seluruh 18 bab.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3; Sakurai dan Napolitano (2020), Bab 2.3. Menuju audit kesalahan Bab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai E_n dan n pada rumus x_0 atau p_0.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Diagnostik Cepat Pemecahan Soal Osilator</h3></summary>
  <p><strong>Catatan:</strong> Empat pertanyaan verifikasi sebelum menjawab</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan algoritma cepat bagi pembaca untuk memastikan solusi soal bebas galat tanda dan faktor.</p>
  <h4>Poin bahasan</h4>
  <p>Cek n mulai dari 0; cek faktor 1/2; cek paritas (-1)^n; cek batas T -&gt; 0 dan n -&gt; tak hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks n &gt;= 0; faktor normalisasi sqrt(n!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Identifikasi dimensi (1D/2D/3D); (2) periksa apakah ada pergeseran medan luar atau anharmonisitas; (3) verifikasi satuan energi hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum menghitung &lt;3|x^4|3&gt;, uji dulu &lt;0|x^4|0&gt; = 0,75 x_0^4 untuk memastikan faktor (3/4)(2n^2+2n+1) tepat. Latihan: Berapa nilai &lt;3|x^4|3&gt; dalam satuan x_0^4? Jawaban: (3/4)(18 + 6 + 1) = 18,75 x_0^4.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkuat akurasi sebelum studi kasus Bab 18.C.</p>
  <h4>Keterkaitan</h4>
  <p>Shankar (1994), Bab 7. Menuju uji terpadu Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung &lt;x^4&gt; memakai nilai ekspektasi &lt;x^2&gt; dikuadratkan.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kompetensi Terpadu: Osilator Terkopel ke Rongga</h3></summary>
  <p><strong>Catatan:</strong> Energi total mode hibrida fonon-foton</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan osilator mekanis, foton cavity, dan kopling suhu dalam satu perhitungan terintegrasi.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung hbar omega, jumlah kuanta termal, dan energi dasar sistem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>omega_m (mekanis); omega_c (rongga); T (suhu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Evaluasi hbar omega untuk kedua mode; (2) hitung jumlah kuanta termal masing-masing pada T = 10 K; (3) tentukan pergeseran energi akibat kopling.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mode optik 100 THz (0,414 eV) memiliki n_th ~ 0 pada T = 300 K, sedangkan mode mekanis 10 MHz (41,4 neV) memiliki n_th ~ 625.000 pada suhu sama. Latihan: Berapa suhu agar mode mekanis 10 MHz memiliki n_th ~ 1? Jawaban: Sekitar 0,7 mK (kriogenik dalam).</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan keterpaduan konsep Bab 1, 16, dan 17.</p>
  <h4>Keterkaitan</h4>
  <p>Sakurai dan Napolitano (2020), Bab 2.3 dan Bab 5.8. Menuju jembatan Buku 22 Bab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mode mekanis MHz dan mode optik THz sama-sama berada di keadaan dasar pada suhu kamar.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Konseptual Menuju Buku 22 (Grid Finit)</h3></summary>
  <p><strong>Catatan:</strong> Dari solusi analitik parabola ke nilai eigen numerik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan potensial tidak lagi bisa diselesaikan dengan operator tangga dan memerlukan metode grid finit.</p>
  <h4>Poin bahasan</h4>
  <p>Potensial double-well, sumur terbatas kompleks, dan verifikasi numerik terhadap spektrum eksak osilator harmonik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spasi grid dx; matriks tridiagonal Hamiltonian H_ij.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan osilator harmonik sebagai tolok ukur (benchmark) kode grid finit; (2) tambahkan suku anharmonik atau penghalang tengah untuk double-well; (3) ekstrak nilai eigen matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kode grid finit Buku 22 dijalankan pada V(x) = 0,5 x^2 (hbar = m = omega = 1) dengan dx = 0,10, lima nilai eigen pertama harus mendekati 0,500; 1,500; 2,500; 3,500; dan 4,500. Latihan: Berapa selisih energi akibat diskritisasi jika dx terlalu kasar? Jawaban: Muncul galat numerik orde O(dx^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode grid finit dikupas tuntas pada Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018), Bab 2.3. Menuju daftar periksa akhir Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai kode numerik untuk potensial rumit tanpa mengujinya lebih dulu pada osilator harmonik eksak.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Naskah Buku 21</h3></summary>
  <p><strong>Catatan:</strong> Audit akhir kelengkapan dan batas cakupan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan seluruh 18 bab dan 91 subbab memenuhi standar kualitas dan bebas tumpang tindih.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi pemisahan terhadap Fisika Zat Padat (fonon 3D) dan Optika Kuantum (squeezing penuh).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>18 bab, 91 subbab; 3 rujukan utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Audit seluruh faktor sqrt(n) dan 1/2; (2) periksa seluruh perhitungan numerik; (3) pastikan rujukan sumber primer lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seluruh 91 subbab kini memuat perhitungan numerik terverifikasi (mulai x_0 = 0,340 nm di Bab 1.B hingga E_n = (n+1/2) hbar omega di Bab 18.D). Latihan: Sebutkan rujukan utama untuk metode aljabar operator tangga buku ini. Jawaban: Griffiths dan Schroeter (2018), Bab 2.3.1 serta Sakurai dan Napolitano (2020), Bab 2.3.1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup resmi Blueprint Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Griffiths dan Schroeter (2018); Sakurai dan Napolitano (2020); Shankar (1994). Menutup rangkaian Buku 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada faktor fase propagator atau menukar konvensi Hermite fisik vs probabilistik.</p>
  </details>
</details>

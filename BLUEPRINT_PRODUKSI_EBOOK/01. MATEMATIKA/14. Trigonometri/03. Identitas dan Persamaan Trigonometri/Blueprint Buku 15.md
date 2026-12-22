<h1>Pertidaksamaan Trigonometri</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> Blueprint ini merancang struktur buku <em>Pertidaksamaan Trigonometri</em> pada Bidang 01. MATEMATIKA, cabang 14. Trigonometri, rumpun 03. Identitas dan Persamaan Trigonometri. Cakupan utamanya adalah analisis tanda, penyelesaian pertidaksamaan elementer dan majemuk, bentuk kuadrat, linear amplitudo-fase, rasional, nilai mutlak, akar dan pangkat, sistem satu variabel, solusi umum periodik, metode grafik dan taksiran numerik dasar, pertidaksamaan klasik serta sudut segitiga, aplikasi terbatas pada rentang aman, dan protokol verifikasi kesalahan. Pembuktian identitas fundamental menjadi milik Buku 10, identitas jumlah/selisih dan sudut ganda milik Buku 11–12, rumus hasil kali milik Buku 13, persamaan trigonometri murni milik Buku 14, serta pemodelan periodik lengkap milik Buku 08.</p>

<p><strong>Ringkasan struktur:</strong> 19 bab, 99 subbab, 99 Brief lengkap (7 label wajib dan 1 label opsional <code>Kesalahan umum</code> pada urutan terakhir). Variasi jumlah bab dipilih 19 bab agar berbeda dari buku tetangga (Buku 10: 23 bab, Buku 11: 22 bab, Buku 12: 20 bab, Buku 13: 20 bab, Buku 14: 22 bab).</p>

<details>
<summary><h2>Bab 1: Pengantar dan Struktur Pertidaksamaan Trigonometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan kerangka dasar pertidaksamaan trigonometri sebagai masalah penentuan interval sudut yang memenuhi hubungan urutan, bukan sekadar titik akar. Pembahasan berfokus pada perbedaan sifat solusi terhadap persamaan trigonometri, disiplin domain, jenis interval, strategi umum, dan verifikasi titik uji dengan merujuk pada Abramson dkk. (2021) dan Stewart, Redlin, serta Watson (2016).</p>

  <details>
  <summary><h3>A. Membedakan pertidaksamaan dan persamaan trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan pertidaksamaan dan persamaan trigonometri dalam kerangka Pengantar dan Struktur Pertidaksamaan Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan struktur solusi berupa titik diskret pada persamaan dan gabungan interval kontinu pada pertidaksamaan trigonometri.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan f(x) = c menghasilkan titik-titik terisolasi; pertidaksamaan f(x) &gt; c atau f(x) ≤ c menghasilkan himpunan interval pada garis bilangan atau busur lingkaran satuan; peran persamaan terkait sebagai pencari titik batas; dampak tanda ketidaksamaan ketat vs tak ketat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f(x) simbol fungsi trigonometri; c konstanta real; simbol ketidaksamaan &lt;, ≤, &gt;, ≥; himpunan penyelesaian S = {x in D | f(x) &gt; c}; titik batas x_0 memenuhi f(x_0) = c atau diskontinuitas f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah sementara ketidaksamaan menjadi persamaan f(x) = c untuk memperoleh kandidat titik batas. 2. Identifikasi titik diskontinuitas f pada domain D. 3. Partisi D menggunakan seluruh titik batas tersebut. 4. Tentukan tanda atau nilai f(x) - c pada tiap subinterval. 5. Pilih subinterval yang memenuhi ketidaksamaan awal (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 2pi), sin x = 1/2 hanya memberi dua titik {pi/6, 5pi/6}, sedangkan sin x &gt; 1/2 memberi interval (pi/6, 5pi/6). Latihan: bandingkan jumlah elemen solusi cos x = 0 dan himpunan solusi cos x ≥ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas perbandingan konseptual dan alur umum tanpa menyelesaikan bentuk kuadrat, rasional, atau nilai mutlak. Teknik pencarian akar persamaan rinci menjadi milik Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk seluruh bab pertidaksamaan dalam Buku 15 dan merujuk pada hasil akar persamaan dari Buku 14 serta fungsi dasar pada Buku 05 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penyelesaian sin x &gt; 1/2 cukup ditulis sebagai x &gt; pi/6 tanpa membatasi ujung atas di 5pi/6 dan tanpa memperhitungkan keperiodikan.</p>
  </details>

  <details>
  <summary><h3>B. Domain kerja dan batasan himpunan semesta</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah domain kerja dan batasan himpunan semesta dalam kerangka Pengantar dan Struktur Pertidaksamaan Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan domain kerja D secara eksplisit sebelum mempartisi himpunan penyelesaian pertidaksamaan trigonometri.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan domain terbatas [0, 2pi), [-pi, pi], atau [0, pi] dengan domain seluruh bilangan real R; pengaruh fungsi tak terdefinisi seperti tan x, cot x, sec x, dan csc x; penulisan himpunan irisan S_akhir = S_awal irisan D.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D himpunan semesta variabel sudut x (umumnya dalam radian); Dom(f) domain alami fungsi; irisan ditulis dengan simbol irisan; konversi derajat ke radian x_rad = x_deg * pi/180.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat batas domain eksplisit dari soal. 2. Tentukan Dom(f) dengan mengecualikan pembuat nol penyebut (mis. cos x = 0 untuk tan x dan sec x). 3. Bentuk domain efektif D_eff = D irisan Dom(f). 4. Pastikan setiap titik uji dan interval akhir berada di dalam D_eff (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tan x ≥ 1 pada [0, pi], domain efektifnya adalah [0, pi/2) gabungan (pi/2, pi], sehingga solusi menjadi [pi/4, pi/2). Latihan: tuliskan domain efektif untuk sec x + csc x &gt; 0 pada (-pi, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mencakup domain fungsi trigonometri invers (arcsin, arccos) secara menyeluruh; materi itu hanya muncul seperlunya saat menaksir batas non-istimewa.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat wajib untuk Bab 5 (tangen/kotangen), Bab 6 (sekan/kosekan), dan Bab 11 (pertidaksamaan rasional) (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan titik x = pi/2 dalam jawaban pertidaksamaan yang memuat tan x atau sec x hanya karena tanda soal berupa ≥ atau ≤.</p>
  </details>

  <details>
  <summary><h3>C. Notasi interval terbuka, tertutup, dan setengah terbuka</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah notasi interval terbuka, tertutup, dan setengah terbuka dalam kerangka Pengantar dan Struktur Pertidaksamaan Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan himpunan solusi pertidaksamaan secara presisi menggunakan notasi interval dan simbol gabungan tanpa ambiguitas ujung.</p>

  <h4>Poin bahasan</h4>
  <p>Pembedaan kurung biasa (a, b) untuk ketidaksamaan ketat dan kurung siku [a, b] untuk ketidaksamaan tak ketat; interval setengah terbuka [a, b) dan (a, b]; aturan ujung tak hingga atau titik asimtot yang selalu memakai kurung biasa; simbol gabungan U untuk komponen terpisah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(a, b) = {x | a &lt; x &lt; b}; [a, b] = {x | a ≤ x ≤ b}; [a, b) = {x | a ≤ x &lt; b}; himpunan kosong ditulis {}; gabungan dua interval ditulis I_1 U I_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan kurung siku hanya jika titik ujung termasuk dalam D_eff dan memenuhi ketidaksamaan. 2. Gunakan kurung biasa untuk ketidaksamaan ketat (&lt;, &gt;), untuk titik asimtot, dan untuk batas tak hingga. 3. Urutkan interval dari nilai kiri terkecil ke kanan terbesar. 4. Hindari penulisan tumpang tindih atau [b, a] dengan b &gt; a (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi sin x ≥ 0 pada [0, 2pi) adalah [0, pi] U {0} disederhanakan menjadi [0, pi], bukan [0, pi] U [2pi, 2pi] karena 2pi tidak termasuk domain. Latihan: perbaiki penulisan [pi/2, pi] untuk cot x ≤ 0 pada (0, pi) (jawaban: [pi/2, pi)).</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi notasi interval ke notasi umum periodik dengan indeks k in Z dibahas khusus pada Bab 15, bukan diperluas di subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan disiplin domain dari Subbab 1.B dan dipakai konsisten di seluruh subbab hingga Bab 19 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup interval di 2pi dengan kurung siku padahal domain yang diminta adalah setengah terbuka [0, 2pi).</p>
  </details>

  <details>
  <summary><h3>D. Strategi umum penyelesaian satu periode</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah strategi umum penyelesaian satu periode dalam kerangka Pengantar dan Struktur Pertidaksamaan Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur kerja standar lima langkah untuk menyelesaikan pertidaksamaan trigonometri dalam satu periode dasar.</p>

  <h4>Poin bahasan</h4>
  <p>Memindahkan seluruh suku ke ruas kiri menjadi g(x) ≥ 0; mencari akar dan titik singular pada satu periode [0, T); memetakan partisi pada garis bilangan atau lingkaran satuan; mengevaluasi tanda tiap subinterval; memperluas ke domain soal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>g(x) = LHS(x) - RHS(x); periode dasar T = 2pi untuk sin, cos, sec, csc dan T = pi untuk tan, cot; partisi a_0 &lt; a_1 &lt; ... &lt; a_m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Normalisasi ke bentuk g(x) ? 0. 2. Selesaikan g(x) = 0 dan tentukan titik diskontinuitas pada [0, T). 3. Urutkan semua titik kritis. 4. Uji satu titik interior per subinterval atau gunakan kontinuitas dan sifat akar. 5. Susun gabungan interval sesuai tanda soal (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 2cos x - 1 ≤ 0 pada [0, 2pi), bentuk g(x) = 2cos x - 1 memiliki nol di pi/3 dan 5pi/3; uji x = pi memberi 2(-1) - 1 = -3 ≤ 0, sehingga solusinya [pi/3, 5pi/3]. Latihan: terapkan 5 langkah pada 2sin x + sqrt(3) &gt; 0 di [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas manipulasi kuadrat, substitusi R sin(x+phi), maupun fungsi majemuk; fokusnya hanya kerangka kerja sistematis satu periode.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai templat algoritmis yang dimodifikasi pada Bab 3 sampai Bab 13 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membagi kedua ruas dengan fungsi trigonometri seperti sin x atau cos x tanpa mengetahui tanda positif atau negatifnya pada setiap subinterval.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi titik uji interior dan batas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi titik uji interior dan batas dalam kerangka Pengantar dan Struktur Pertidaksamaan Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kebenaran himpunan penyelesaian melalui pengujian titik interior, titik ujung, dan sifat simetri fungsi.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan titik uji sudut istimewa di tengah setiap subinterval; pengecekan langsung titik ujung untuk memastikan status terbuka/tertutup; uji titik di luar interval solusi (negatif check) untuk menghindari kehilangan busur; deteksi cepat kesalahan melalui paritas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik uji interior x_u in (a_i, a_{i+1}); residu r(x_u) = LHS(x_u) - RHS(x_u); indikator valid jika tanda r(x_u) sesuai ketidaksamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil minimal satu titik uji pada tiap subinterval yang diterima maupun yang ditolak. 2. Substitusikan ke pertidaksamaan awal (bukan bentuk hasil penyederhanaan). 3. Cek nilai di titik batas apabila tanda berupa ≤ atau ≥. 4. Konfirmasi tidak ada pembagian oleh nol di titik uji atau batas (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menguji solusi (pi/6, 5pi/6) dari sin x &gt; 1/2, uji x = pi/2 (sin = 1 &gt; 1/2, valid), x = 0 (sin = 0 &lt; 1/2, tertolak), x = pi (sin = 0 &lt; 1/2, tertolak), dan ujung pi/6 (sin = 1/2, tidak memenuhi &gt;). Latihan: uji klaim solusi [0, pi/3) untuk cos x &gt; 1/2 pada [0, 2pi) dan temukan busur yang hilang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian numerik untuk sudut non-istimewa menggunakan metode bagi dua dibahas di Bab 16, bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat kontrol mutu yang wajib dipakai sebelum menyimpulkan jawaban pada setiap latihan Bab 2–19 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji titik hanya pada bentuk yang sudah dikuadratkan sehingga akar semu lolos dari pemeriksaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Lingkaran Satuan, Kuadran, dan Tanda Fungsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan tanda enam fungsi trigonometri secara geometris pada lingkaran satuan sehingga pembaca dapat langsung membaca busur solusi tanpa menghafal tabel secara mekanis. Uraian mengacu pada Gelfand dan Saul (2001) serta Axler (2017).</p>

  <details>
  <summary><h3>A. Peta tanda enam fungsi pada empat kuadran</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah peta tanda enam fungsi pada empat kuadran dalam kerangka Lingkaran Satuan, Kuadran, dan Tanda Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tanda positif dan negatif dari sinus, kosinus, tangen, kotangen, sekan, dan kosekan pada Kuadran I hingga IV.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi koordinat (x, y) = (cos theta, sin theta) pada lingkaran satuan x^2 + y^2 = 1; implikasi tanda pada rasio tan = y/x dan cot = x/y; kesamaan tanda antara fungsi dan kebalikannya (sec dengan cos, csc dengan sin).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik P(cos theta, sin theta); KI: x&gt;0, y&gt;0; KII: x&lt;0, y&gt;0; KIII: x&lt;0, y&lt;0; KIV: x&gt;0, y&lt;0; tanda sgn(f(theta)) in {-1, 0, +1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kuadran dari rentang sudut theta. 2. Tentukan tanda x (kosinus) dan y (sinus). 3. Turunkan tanda rasio (tan, cot) dari aturan tanda hasil bagi. 4. Turunkan tanda sec dan csc mengikuti pasangan resiprokalnya (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (pi/2, pi) yaitu KII, sin theta &gt; 0, csc theta &gt; 0, sedangkan cos, sec, tan, cot semuanya negatif. Latihan: tentukan semua kuadran tempat tan theta &gt; 0 sekaligus sin theta &lt; 0 (jawaban: KIII, yaitu (pi, 3pi/2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan nilai numerik fungsi secara kontinu, hanya tanda aljabar dan kuadran tempat fungsi berada.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi geometris untuk Bab 3–6 dan Bab 14 (irisan sistem pertidaksamaan) (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tan theta selalu positif ketika sin theta positif, padahal di KII sin theta positif tetapi tan theta negatif karena cos theta negatif.</p>
  </details>

  <details>
  <summary><h3>B. Nilai dan perilaku pada sudut kuadran batas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah nilai dan perilaku pada sudut kuadran batas dalam kerangka Lingkaran Satuan, Kuadran, dan Tanda Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi nilai eksak dan titik tak terdefinisi pada sudut batas kuadran 0, pi/2, pi, 3pi/2, dan 2pi.</p>

  <h4>Poin bahasan</h4>
  <p>Nilai (cos theta, sin theta) pada keempat perpotongan sumbu; asal munculnya nilai nol dan tak terdefinisi pada tan, cot, sec, dan csc; konsekuensi pada pertidaksamaan ketat vs tak ketat di sudut sumbu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut sumbu theta = k*pi/2 untuk k in Z; nilai: theta=0 → (1,0), pi/2 → (0,1), pi → (-1,0), 3pi/2 → (0,-1); tanda tak terdefinisi ditulis td.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah sudut batas termasuk dalam kandidat titik kritis. 2. Evaluasi nilai koordinat (x, y) di sumbu. 3. Tandai fungsi dengan penyebut nol sebagai diskontinuitas (wajib kurung biasa). 4. Masukkan sudut bernilai nol hanya jika ketidaksamaan memakai ≤ atau ≥ (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 2pi), sin x ≥ 0 memuat 0 dan pi sehingga menghasilkan [0, pi], sedangkan sin x &gt; 0 menghasilkan (0, pi). Latihan: tentukan himpunan penyelesaian cot x ≥ 0 dan cos x ≤ 0 pada [0, 2pi) dengan perhatian khusus pada sudut pi/2 dan pi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas limit kiri dan kanan secara formal seperti pada kalkulus; hanya identifikasi titik nol dan ketakterdefinisian.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat aturan titik ujung terbuka/tertutup dari Subbab 1.C dan langsung dipakai pada Bab 5 dan 6 (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis cot(0) = 0 padahal cos(0)/sin(0) = 1/0 tidak terdefinisi.</p>
  </details>

  <details>
  <summary><h3>C. Membaca busur solusi langsung dari lingkaran satuan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca busur solusi langsung dari lingkaran satuan dalam kerangka Lingkaran Satuan, Kuadran, dan Tanda Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan garis vertikal x = a dan garis horizontal y = b menjadi busur sudut yang memenuhi pertidaksamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Interpretasi cos theta &gt; a sebagai bagian lingkaran di kanan garis x = a; sin theta &gt; b sebagai bagian di atas garis y = b; orientasi pembacaan berlawanan arah jarum jam dari 0 ke 2pi; cara membaca busur yang melintasi sumbu x positif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis potong vertikal x = a; garis potong horizontal y = b; busur dari sudut alpha ke beta ditulis (alpha, beta) jika alpha &lt; beta; jika melintasi 0, pecah menjadi [0, alpha) U (beta, 2pi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar lingkaran satuan dan garis batas y = b (untuk sinus) atau x = a (untuk kosinus). 2. Tandai dua titik potong dan sudutnya di [0, 2pi). 3. Arsir busur sesuai sisi yang diminta (atas/bawah atau kanan/kiri). 4. Baca sudut secara monoton naik dari 0 hingga 2pi (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cos theta &gt; sqrt(2)/2 pada [0, 2pi), garis x = sqrt(2)/2 memotong lingkaran di pi/4 dan 7pi/4; busur di kanan garis adalah [0, pi/4) U (7pi/4, 2pi). Latihan: tentukan busur sin theta ≤ -1/2 pada [-pi, pi] (jawaban: [-5pi/6, -pi/6]).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk satu fungsi sinus atau kosinus; garis miring untuk tangen dan gabungan dibahas pada Bab 5 dan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi intuisi visual utama bagi Bab 3 dan Bab 4 (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca busur melintasi 0 sebagai (7pi/4, pi/4), yang merupakan interval kosong karena batas kiri lebih besar dari batas kanan.</p>
  </details>

  <details>
  <summary><h3>D. Simetri genap, ganjil, dan identitas komplemen</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah simetri genap, ganjil, dan identitas komplemen dalam kerangka Lingkaran Satuan, Kuadran, dan Tanda Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat simetri fungsi trigonometri untuk memetakan solusi dari domain [0, pi] ke [-pi, pi] atau [0, 2pi).</p>

  <h4>Poin bahasan</h4>
  <p>Sifat genap cos(-x) = cos x dan sec(-x) = sec x; sifat ganjil sin(-x) = -sin x, tan(-x) = -tan x, cot(-x) = -cot x, csc(-x) = -csc x; transformasi refleksi terhadap sumbu y dan terhadap titik asal; kegunaan untuk mempercepat pembacaan interval simetris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Genap: f(-x) = f(x); Ganjil: f(-x) = -f(x); Komplemen: sin(pi/2 - x) = cos x; pemetaan interval x in (a, b) menjadi -x in (-b, -a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa paritas f untuk menentukan apakah solusi simetris terhadap 0. 2. Jika genap, cukup selesaikan di [0, pi] lalu cerminkan ke [-pi, 0]. 3. Jika ganjil dan ketidaksamaan berupa |f(x)| &gt; c atau f(x) = 0, manfaatkan simetri nilai mutlak. 4. Cek ulang tanda apabila mengganti x dengan -x pada fungsi ganjil (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena cos x genap, solusi cos x ≥ 1/2 di [-pi, pi] langsung diperoleh dari [0, pi/3] dicerminkan menjadi [-pi/3, pi/3]. Latihan: gunakan sifat ganjil sinus untuk memetakan solusi sin x &gt; 1/2 pada (0, pi) menjadi solusi sin x &lt; -1/2 pada (-pi, 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas jumlah/selisih dan sudut ganda yang lebih luas dirujuk ke Buku 11 dan Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penyederhanaan Bab 4 (kosinus) dan Bab 12 (nilai mutlak trigonometri) (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencerminkan interval solusi sin x &gt; 1/2 secara langsung ke (-5pi/6, -pi/6) tanpa membalik tanda ketidaksamaan.</p>
  </details>

  <details>
  <summary><h3>E. Peta diskontinuitas dan bahaya asimtot</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah peta diskontinuitas dan bahaya asimtot dalam kerangka Lingkaran Satuan, Kuadran, dan Tanda Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi seluruh lokasi diskontinuitas vertikal bagi empat fungsi non-polinomial pada sembarang domain terbatas.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus posisi asimtot tan x dan sec x di x = pi/2 + k*pi; posisi asimtot cot x dan csc x di x = k*pi; perubahan tanda lompat dari +tak hingga ke -tak hingga di sekitar asimtot; larangan menganggap dua sisi asimtot menyatu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimtot tan/sec: A_1 = {pi/2 + k*pi | k in Z}; asimtot cot/csc: A_2 = {k*pi | k in Z}; batas kiri x → a^- dan kanan x → a^+.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua fungsi yang memiliki penyebut sin x atau cos x. 2. Hitung seluruh titik nol penyebut yang jatuh di dalam domain D. 3. Tandai titik-titik itu sebagai pemisah partisi wajib terbuka. 4. Evaluasi tanda secara terpisah di kiri dan kanan setiap asimtot (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 2pi), tan x &lt; 1 tidak boleh ditulis sebagai (-pi/2, pi/4) karena mengandung x = pi/2; pada [0, 2pi) solusinya [0, pi/4) U (pi/2, 5pi/4) U (3pi/2, 2pi). Latihan: daftarkan semua asimtot dari cot(2x) pada [0, pi] (jawaban: 0, pi/2, pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi jenis diskontinuitas dalam analisis real, melainkan dampaknya terhadap partisi interval pertidaksamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar kehati-hatian untuk Bab 5, Bab 6, Bab 11, dan Bab 19 (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua interval yang dipisahkan oleh asimtot sehingga titik tak terdefinisi masuk ke dalam himpunan penyelesaian.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pertidaksamaan Sinus Elementer</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara tuntas pertidaksamaan dasar berbentuk sin x &gt; a, sin x ≥ a, sin x &lt; a, dan sin x ≤ a pada satu periode maupun domain umum, termasuk kasus ekstrem dan nol. Penyajian mengikuti Abramson dkk. (2021) dan Gelfand serta Saul (2001).</p>

  <details>
  <summary><h3>A. Pertidaksamaan sin x &gt; a dan sin x ≥ a untuk |a| &lt; 1</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan sin x &gt; a dan sin x ≥ a untuk |a| &lt; 1 dalam kerangka Pertidaksamaan Sinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan sinus lebih besar daripada konstanta real a dengan |a| &lt; 1 pada domain [0, 2pi) dan [-pi, pi].</p>

  <h4>Poin bahasan</h4>
  <p>Nilai batas utama alpha = arcsin(a) di [-pi/2, pi/2]; pasangan sudut suplemen pi - alpha; pembedaan kasus a &gt; 0 (busur tunggal di KI–KII) dan a &lt; 0 (dua busur terpisah di [0, 2pi) yang menyatu di [-pi, pi]).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha = arcsin(a) in (-pi/2, pi/2); solusi untuk a &gt; 0 di [0, 2pi) adalah (alpha, pi - alpha); untuk a &lt; 0 di [0, 2pi) adalah [0, pi + alpha_pos) U (2pi - alpha_pos, 2pi) dengan alpha_pos = |alpha|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan -1 &lt; a &lt; 1. 2. Hitung alpha = arcsin(a). 3. Tentukan dua titik potong garis y = a dengan lingkaran satuan di [0, 2pi). 4. Ambil busur di atas garis y = a. 5. Gunakan kurung siku bila tanda ≥ dan kurung biasa bila tanda &gt; (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x ≥ sqrt(3)/2 pada [0, 2pi) memiliki alpha = pi/3 dan suplemen 2pi/3, sehingga solusinya [pi/3, 2pi/3]. Untuk sin x &gt; -1/2 pada [0, 2pi), titik potong di 7pi/6 dan 11pi/6, sehingga solusinya [0, 7pi/6) U (11pi/6, 2pi). Latihan: selesaikan sin x ≥ sqrt(2)/2 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyelesaikan argumen tunggal x; argumen linear omega x + phi ditangani pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 2.C secara formal dan menjadi basis untuk Subbab 3.B sampai 3.F (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Untuk sin x &gt; -1/2, menuliskan interval terbalik (7pi/6, 11pi/6) padahal daerah itu justru tempat sin x &lt; -1/2.</p>
  </details>

  <details>
  <summary><h3>B. Pertidaksamaan sin x &lt; a dan sin x ≤ a untuk |a| &lt; 1</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan sin x &lt; a dan sin x ≤ a untuk |a| &lt; 1 dalam kerangka Pertidaksamaan Sinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan interval solusi ketika nilai sinus berada di bawah garis ambang y = a untuk -1 &lt; a &lt; 1.</p>

  <h4>Poin bahasan</h4>
  <p>Komplemen dari himpunan solusi sin x ≥ a terhadap domain D; visualisasi busur di bawah garis y = a; contoh kasus a positif (terpecah di 0 dan 2pi) dan a negatif (busur tunggal di KIII–KIV).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S_{sin x &lt; a} = D \ S_{sin x ≥ a}; untuk a &lt; 0 di [0, 2pi), sudut batasnya pi + |arcsin(a)| dan 2pi - |arcsin(a)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari dua akar sin x = a pada [0, 2pi). 2. Arsir busur bagian bawah lingkaran satuan. 3. Pastikan titik ujung 0 ikut jika a &gt; 0 dan 0 berada di dalam domain. 4. Tulis gabungan interval dari kiri ke kanan (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x ≤ -sqrt(2)/2 pada [0, 2pi) menghasilkan satu busur utuh [5pi/4, 7pi/4]. Sedangkan sin x &lt; 1/2 pada [0, 2pi) menghasilkan [0, pi/6) U (5pi/6, 2pi). Latihan: selesaikan sin x &lt; -sqrt(3)/2 pada [-pi, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kombinasi dua pertidaksamaan sinus sekaligus; irisan sistem dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Pasangan komplemen langsung dari Subbab 3.A (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan subinterval [0, pi/6) saat menyelesaikan sin x &lt; 1/2 pada [0, 2pi).</p>
  </details>

  <details>
  <summary><h3>C. Kasus ekstrem |a| ≥ 1</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus ekstrem |a| ≥ 1 dalam kerangka Pertidaksamaan Sinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara cepat apakah pertidaksamaan sinus memiliki solusi kosong, titik tunggal, atau seluruh domain saat |a| ≥ 1.</p>

  <h4>Poin bahasan</h4>
  <p>Rentang nilai [-1, 1] sebagai batas mutlak sinus; kasus |a| &gt; 1 (selalu benar atau himpunan kosong); kasus batas a = 1 (sin x ≥ 1 hanya titik pi/2, sin x &gt; 1 kosong, sin x &lt; 1 semua kecuali pi/2); kasus batas a = -1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua x in R, -1 ≤ sin x ≤ 1; himpunan kosong {}; titik terisolasi {pi/2 + 2k*pi}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan konstanta a terhadap -1 dan 1 sebelum menggunakan arcsin. 2. Jika a &gt; 1: sin x &gt; a atau ≥ a kosong, sin x &lt; a atau ≤ a adalah seluruh D. 3. Jika a = 1: bedakan ketat vs tak ketat. 4. Lakukan analisis simetris untuk a ≤ -1 (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x ≤ -1 pada [0, 2pi) menghasilkan himpunan titik tunggal {3pi/2}, sedangkan sin x &lt; -1 menghasilkan {}. Untuk sin x &lt; 1 pada [0, 2pi), solusinya [0, pi/2) U (pi/2, 2pi). Latihan: tentukan solusi sin x ≥ 1.2 dan sin x ≤ 1.2 pada R.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya kasus konstanta real a; kasus ekspresi variabel f(x) seperti sin x ≤ cos x berada di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah pemakaian arcsin(a) di luar domain [-1, 1] pada Bab 7 dan 8 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung arcsin(2) atau menyimpulkan sin x ≥ 1 tidak memiliki solusi sama sekali.</p>
  </details>

  <details>
  <summary><h3>D. Kasus nol sin x &gt; 0, ≥ 0, &lt; 0, dan ≤ 0</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus nol sin x &gt; 0, ≥ 0, &lt; 0, dan ≤ 0 dalam kerangka Pertidaksamaan Sinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan empat bentuk pertidaksamaan tanda sinus terhadap nol secara presisi pada berbagai domain.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan tanda sinus dengan setengah bidang atas dan bawah; penentuan status sudut 0, pi, dan 2pi; pemanfaatan hasil ini sebagai bahan utama tabel tanda pada Bab 10 dan Bab 11.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin x &gt; 0 ⇔ x in (2k*pi, (2k+1)pi); sin x &lt; 0 ⇔ x in ((2k+1)pi, (2k+2)pi) untuk k in Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan akar sin x = 0 di x = k*pi. 2. Tentukan kuadran positif (KI, KII) dan negatif (KIII, KIV). 3. Sesuaikan status terbuka/tertutup titik k*pi dengan tanda ketidaksamaan (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [-pi, pi], sin x ≥ 0 memiliki solusi [0, pi] U {-pi} karena sin(-pi) = 0! Pada [0, 2pi), sin x &lt; 0 adalah (pi, 2pi). Latihan: tentukan solusi sin x ≤ 0 pada [-2pi, 2pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sin(nx) dengan n &gt; 1; lihat Bab 7 untuk penskalaan argumen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi blok bangunan utama untuk pertidaksamaan rasional Bab 11 dan akar Bab 13 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan titik terisolasi x = -pi pada domain tertutup [-pi, pi] ketika menyelesaikan sin x ≥ 0.</p>
  </details>

  <details>
  <summary><h3>E. Pendekatan arcsin untuk ambang non-istimewa</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pendekatan arcsin untuk ambang non-istimewa dalam kerangka Pertidaksamaan Sinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan solusi eksak dalam bentuk arcsin(a) dan taksiran desimalnya ketika a bukan nilai sudut istimewa.</p>

  <h4>Poin bahasan</h4>
  <p>Pemanfaatan nilai utama alpha = arcsin(a); koreksi kuadran jika a &lt; 0 supaya kedua batas jatuh di [0, 2pi); pembulatan konservatif bila soal menuntut nilai pasti berada di dalam interval solusi (bukan batas luar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha = arcsin(a); untuk a = 0.3, alpha ≈ 0.3047 rad dan pi - alpha ≈ 2.8369 rad; rentang ketelitian ±0.0001 rad.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan |a| &lt; 1. 2. Hitung alpha = arcsin(a) dalam radian (bukan derajat). 3. Jika a &gt; 0, pakai (alpha, pi - alpha). 4. Jika a &lt; 0, pakai pi - alpha (di KII/KIII) dan 2pi + alpha (di KIV) agar seluruh batas positif di [0, 2pi) (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi sin x &gt; 0.6 pada [0, 2pi) ditulis eksak sebagai (arcsin(0.6), pi - arcsin(0.6)) ≈ (0.6435, 2.4981). Untuk sin x &lt; -0.4 pada [0, 2pi), alpha = -arcsin(0.4) ≈ -0.4115, sehingga solusi (pi + arcsin(0.4), 2pi - arcsin(0.4)) ≈ (3.5531, 5.8717). Latihan: nyatakan solusi eksak sin x ≥ -0.7 di [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma komputasi numerik pencarian akar dibahas di Bab 16; di sini cukup representasi arcsin eksak dan taksiran dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.A–3.B untuk konstanta sembarang dan menyiapkan Bab 16 serta Bab 18 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Meninggalkan kalkulator pada mode derajat sehingga arcsin(0.5) tertulis 30 lalu digabung dengan pi menjadi pi - 30.</p>
  </details>

  <details>
  <summary><h3>F. Penulisan solusi umum periodik 2pi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penulisan solusi umum periodik 2pi dalam kerangka Pertidaksamaan Sinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeneralisasi himpunan solusi satu periode menjadi himpunan solusi pada seluruh garis bilangan real R.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur pergeseran periodik + 2k*pi dengan k in Z; pemilihan representasi paling ringkas (contoh: menghindari pemecahan dua busur jika pergeseran ke [-pi, pi] menyatukannya); verifikasi k = -1, 0, 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U_{k in Z} (alpha + 2k*pi, pi - alpha + 2k*pi); indeks k bilangan bulat (k in Z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan satu komponen busur utuh yang mewakili satu periode penuh sepanjang 2pi. 2. Tambahkan + 2k*pi pada kedua ujung interval. 3. Cantumkan kuantifier 'untuk setiap k in Z'. 4. Uji nilai k = 0 dan k = -1 untuk memastikan tidak ada celah atau duplikasi (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x ≥ -1/2 pada R paling ringkas ditulis sebagai gabungan k in Z dari [-pi/6 + 2k*pi, 7pi/6 + 2k*pi] (satu interval utuh per periode, panjang 4pi/3). Latihan: tuliskan solusi umum sin x &lt; sqrt(3)/2 pada R dalam bentuk satu busur utuh per periode.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggabungan dua atau lebih interval berbeda periode dibahas lengkap pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 3 sekaligus transisi ke pola serupa untuk kosinus pada Bab 4 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan syarat 'k in Z' atau hanya menambahkan + 2k*pi pada salah satu ujung interval.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Pertidaksamaan Kosinus Elementer</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas penyelesaian pertidaksamaan dasar berbentuk cos x &gt; a, cos x ≥ a, cos x &lt; a, dan cos x ≤ a dengan memanfaatkan simetri genap kosinus terhadap sumbu horizontal pada lingkaran satuan.</p>

  <details>
  <summary><h3>A. Pertidaksamaan cos x &gt; a dan cos x ≥ a untuk |a| &lt; 1</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan cos x &gt; a dan cos x ≥ a untuk |a| &lt; 1 dalam kerangka Pertidaksamaan Kosinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan kosinus lebih besar dari konstanta a dengan |a| &lt; 1 pada [0, 2pi) dan [-pi, pi].</p>

  <h4>Poin bahasan</h4>
  <p>Nilai batas utama beta = arccos(a) in (0, pi); simetri titik potong terhadap sumbu x di beta dan 2pi - beta (atau -beta); keuntungan domain [-pi, pi] yang selalu menghasilkan satu interval utuh (-beta, beta).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>beta = arccos(a) in (0, pi); di [-pi, pi]: (-beta, beta); di [0, 2pi): [0, beta) U (2pi - beta, 2pi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan -1 &lt; a &lt; 1. 2. Hitung beta = arccos(a) in (0, pi). 3. Di [0, 2pi), arsir busur kanan: [0, beta) U (2pi - beta, 2pi). 4. Perhatikan bahwa x = 0 memberi cos(0) = 1 &gt; a sehingga selalu termasuk bila 0 in D (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos x &gt; 1/2 pada [0, 2pi) memberi beta = pi/3 sehingga solusinya [0, pi/3) U (5pi/3, 2pi), sedangkan pada R ditulis (-pi/3 + 2k*pi, pi/3 + 2k*pi). Latihan: selesaikan cos x ≥ -sqrt(2)/2 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya argumen tunggal x; pergeseran fase dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Subbab 3.A namun menggunakan simetri sumbu x dan fungsi arccos (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi cos x &gt; 1/2 pada [0, 2pi) sebagai (pi/3, 5pi/3), yaitu sisi kiri tempat kosinus justru bernilai kurang dari 1/2.</p>
  </details>

  <details>
  <summary><h3>B. Pertidaksamaan cos x &lt; a dan cos x ≤ a untuk |a| &lt; 1</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan cos x &lt; a dan cos x ≤ a untuk |a| &lt; 1 dalam kerangka Pertidaksamaan Kosinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan interval busur di sebelah kiri garis vertikal x = a pada lingkaran satuan.</p>

  <h4>Poin bahasan</h4>
  <p>Karena 0 selalu memiliki cos(0) = 1, daerah cos x &lt; a untuk semua a &lt; 1 selalu berupa satu busur utuh (beta, 2pi - beta) di [0, 2pi) dengan beta = arccos(a).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk |a| &lt; 1 dan beta = arccos(a): solusi cos x &lt; a pada [0, 2pi) adalah (beta, 2pi - beta); solusi cos x ≤ a adalah [beta, 2pi - beta].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung beta = arccos(a) in (0, pi). 2. Ambil pasangan bawah 2pi - beta in (pi, 2pi). 3. Karena beta &lt; pi &lt; 2pi - beta, susun langsung satu interval (beta, 2pi - beta) tanpa dipecah. 4. Sesuaikan kurung siku/biasa sesuai tanda soal (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos x ≤ -1/2 pada [0, 2pi) memiliki beta = 2pi/3 sehingga solusinya [2pi/3, 4pi/3]. Latihan: selesaikan cos x &lt; sqrt(3)/2 pada [0, 2pi) dan verifikasi di x = pi (cos pi = -1 &lt; sqrt(3)/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kombinasi cos x dengan fungsi lain atau konstanta berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4.A dan memudahkan penyusunan solusi umum (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus suplemen pi - beta (milik sinus) untuk mencari titik potong kedua kosinus alih-alih 2pi - beta.</p>
  </details>

  <details>
  <summary><h3>C. Kasus ekstrem |a| ≥ 1 dan kasus nol</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus ekstrem |a| ≥ 1 dan kasus nol dalam kerangka Pertidaksamaan Kosinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani batas ekstrem cos x terhadap -1, 0, dan 1 secara tepat pada domain tertutup maupun setengah terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Titik maksimum cos x = 1 di x = 2k*pi dan minimum cos x = -1 di x = (2k+1)pi; kasus cos x ≥ 0 (KI dan KIV) vs cos x ≤ 0 (KII dan KIII); status titik 0, pi/2, 3pi/2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos x = 1 ⇔ x = 2k*pi; cos x = -1 ⇔ x = (2k+1)pi; cos x = 0 ⇔ x = pi/2 + k*pi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah |a| ≥ 1 untuk menghindari arccos tak valid. 2. Untuk a = 0 pada [0, 2pi): cos x &gt; 0 adalah [0, pi/2) U (3pi/2, 2pi); cos x &lt; 0 adalah (pi/2, 3pi/2). 3. Perhatikan status titik x = 0 dan 2pi bila domain adalah [0, 2pi] (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 2pi], cos x ≥ 1 menghasilkan {0, 2pi}; pada [0, 2pi) hanya {0}. Latihan: tentukan solusi cos x &gt; -1 pada [0, 2pi) (jawaban: [0, pi) U (pi, 2pi)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fungsi cos(omega x) yang menggeser posisi titik ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Pararel dengan Subbab 3.C–3.D dan menjadi masukan utama tabel tanda Bab 11 (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan cos x &gt; -1 pada [0, 2pi) sama dengan seluruh [0, 2pi) padahal titik x = pi memberi cos(pi) = -1.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan cepat sinus dan kosinus via pergeseran fase</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbandingan cepat sinus dan kosinus via pergeseran fase dalam kerangka Pertidaksamaan Kosinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pertidaksamaan kosinus ke sinus (atau sebaliknya) melalui identitas cofunction pi/2 - x atau x + pi/2.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan cos x = sin(x + pi/2) = sin(pi/2 - x); menggeser busur solusi sinus sejauh pi/2 ke kiri untuk mendapatkan busur kosinus; verifikasi panjang interval yang tidak berubah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos x = sin(x + pi/2); jika sin u &gt; a pada (alpha, pi - alpha), maka x = u - pi/2 berada di (alpha - pi/2, pi/2 - alpha).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis cos x sebagai sin(x + pi/2). 2. Selesaikan pertidaksamaan sinus untuk u = x + pi/2. 3. Kurangkan pi/2 dari setiap batas interval. 4. Reduksi kembali ke domain target (mis. [0, 2pi)) dengan menambah/mengurang 2pi bila perlu (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos x &gt; 1/2 ⇔ sin(x + pi/2) &gt; 1/2 ⇒ pi/6 + 2k*pi &lt; x + pi/2 &lt; 5pi/6 + 2k*pi ⇒ -pi/3 + 2k*pi &lt; x &lt; pi/3 + 2k*pi. Latihan: turunkan solusi cos x ≤ 0 dari solusi sin u ≤ 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pergeseran fase tunggal pi/2; identitas gabungan sudut majemuk ada di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju Bab 7 (Argumen Linear dan Pergeseran Fase) (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah arah menggeser: menambah pi/2 ke hasil solusi u alih-alih mengurangnya untuk mendapatkan x.</p>
  </details>

  <details>
  <summary><h3>E. Solusi umum periodik kosinus dengan notasi ringkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah solusi umum periodik kosinus dengan notasi ringkas dalam kerangka Pertidaksamaan Kosinus Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun bentuk paling ringkas solusi umum cos x &gt; a dan cos x &lt; a pada seluruh bilangan real R.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan bentuk (-beta + 2k*pi, beta + 2k*pi) untuk cos x &gt; a (satu interval utuh per periode); bentuk (beta + 2k*pi, 2pi - beta + 2k*pi) untuk cos x &lt; a; ekspresi arccos untuk nilai non-istimewa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos x &gt; a ⇔ |x - 2k*pi| &lt; arccos(a) untuk suatu k in Z; beta = arccos(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan beta = arccos(a) in (0, pi). 2. Untuk tanda &gt; atau ≥, gunakan interval simetris di sekitar 2k*pi: (-beta + 2k*pi, beta + 2k*pi). 3. Untuk tanda &lt; atau ≤, gunakan interval simetris di sekitar (2k+1)pi: (beta + 2k*pi, 2pi - beta + 2k*pi). 4. Verifikasi panjang total interval ditambah komplemennya tepat 2pi (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos x ≥ 0.4 pada R ditulis ringkas sebagai U_{k in Z} [-arccos(0.4) + 2k*pi, arccos(0.4) + 2k*pi]. Latihan: tuliskan solusi umum cos x &lt; -0.25 dalam bentuk gabungan k in Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penyederhanaan irisan dua periode berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 4 sebelum berpindah ke fungsi berperiode pi di Bab 5 (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis (arccos(a) + 2k*pi, -arccos(a) + 2k*pi) dengan ujung kiri lebih besar dari ujung kanan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pertidaksamaan Tangen dan Kotangen Elementer</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah pertidaksamaan tangen dan kotangen yang berperiode pi dan memiliki asimtot vertikal di setiap periode. Penekanan utama diberikan pada pemotongan interval oleh asimtot dan pembacaan rentang dari sumbu tangen pada lingkaran satuan.</p>

  <details>
  <summary><h3>A. Pertidaksamaan tan x &gt; a dan tan x ≥ a</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan tan x &gt; a dan tan x ≥ a dalam kerangka Pertidaksamaan Tangen dan Kotangen Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan tangen lebih besar dari bilangan real sembarang a pada satu periode dan domain [0, 2pi).</p>

  <h4>Poin bahasan</h4>
  <p>Sifat tan x naik ketat pada (-pi/2, pi/2) dengan rentang seluruh bilangan real R; tidak adanya kasus himpunan kosong untuk a berapa pun; batas kanan selalu terbuka di pi/2 karena asimtot vertikal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha = arctan(a) in (-pi/2, pi/2); solusi satu periode: (alpha, pi/2) untuk &gt;, dan [alpha, pi/2) untuk ≥; solusi umum: U_{k in Z} (alpha + k*pi, pi/2 + k*pi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung alpha = arctan(a) in (-pi/2, pi/2). 2. Bentuk interval dasar (alpha, pi/2) atau [alpha, pi/2) tanpa pernah menutup pi/2. 3. Tambahkan kelipatan k*pi untuk mendapatkan semua cabang di dalam domain target D. 4. Potong bagian yang berada di luar D (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan x ≥ 1 pada [0, 2pi) memberi [pi/4, pi/2) U [5pi/4, 3pi/2). Untuk tan x &gt; -sqrt(3) pada [0, 2pi), alpha = -pi/3, sehingga cabang pada D adalah [0, pi/2) U (2pi/3, 3pi/2) U (5pi/3, 2pi). Latihan: selesaikan tan x ≥ sqrt(3)/3 pada [-pi, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tan(omega x + phi) (lihat Bab 7) maupun ekspresi rasional yang memuat tan x (lihat Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan disiplin asimtot dari Subbab 2.E dan periode pi (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi tan x ≥ 1 sebagai [pi/4, pi/2] dengan kurung siku di pi/2 atau hanya memberi satu interval pada domain [0, 2pi).</p>
  </details>

  <details>
  <summary><h3>B. Pertidaksamaan tan x &lt; a dan tan x ≤ a</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan tan x &lt; a dan tan x ≤ a dalam kerangka Pertidaksamaan Tangen dan Kotangen Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan tangen kurang dari bilangan real a dengan menjaga batas kiri terbuka pada -pi/2 + k*pi.</p>

  <h4>Poin bahasan</h4>
  <p>Cabang dasar (-pi/2, alpha) untuk &lt; dan (-pi/2, alpha] untuk ≤; penanganan pemotongan domain [0, 2pi) ketika alpha &gt; 0 maupun alpha &lt; 0; sifat kontinu per cabang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>alpha = arctan(a) in (-pi/2, pi/2); solusi dasar (-pi/2, alpha) atau (-pi/2, alpha].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan alpha = arctan(a). 2. Bentuk cabang (-pi/2, alpha] (sesuaikan kurung pada alpha). 3. Geser dengan k*pi untuk k = -1, 0, 1, 2 yang beririsan dengan domain D. 4. Ambil irisan tiap cabang dengan D (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan x ≤ 1 pada [0, 2pi): cabang k=0 menghasilkan [0, pi/4], cabang k=1 memberi (pi/2, 5pi/4], cabang k=2 memberi (3pi/2, 2pi). Gabungan akhirnya [0, pi/4] U (pi/2, 5pi/4] U (3pi/2, 2pi). Latihan: selesaikan tan x &lt; -1 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup nilai mutlak |tan x| &lt; a (Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Komplemen dari Subbab 5.A pada domain efektif D \ {pi/2 + k*pi} (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi tan x &lt; 1 pada [0, 2pi) sebagai [0, pi/4) U (pi/4, 5pi/4) yang keliru menyertakan pi/2.</p>
  </details>

  <details>
  <summary><h3>C. Pertidaksamaan cot x &gt; a dan cot x &lt; a</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan cot x &gt; a dan cot x &lt; a dalam kerangka Pertidaksamaan Tangen dan Kotangen Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan kotangen secara langsung menggunakan sifat turun ketat cot x pada (0, pi).</p>

  <h4>Poin bahasan</h4>
  <p>Asimtot cot x berada di x = k*pi; karena cot x turun ketat pada (0, pi), ketidaksamaan cot x &gt; a memilih sisi kiri (0, gamma) sedangkan cot x &lt; a memilih sisi kanan (gamma, pi) dengan gamma = arccot(a) in (0, pi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>gamma = arccot(a) in (0, pi); jika a &gt; 0, gamma = arctan(1/a); jika a &lt; 0, gamma = pi + arctan(1/a); jika a = 0, gamma = pi/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gamma = arccot(a) in (0, pi). 2. Untuk cot x &gt; a ambil (0, gamma); untuk cot x &lt; a ambil (gamma, pi). 3. Ubah tanda ketidaksamaan jika mengonversi ke 1/tan x karena tan x = 0 juga dilarang. 4. Perluas dengan k*pi lalu iris dengan D (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cot x ≥ sqrt(3) pada [0, 2pi) memiliki gamma = pi/6; solusi akhirnya (0, pi/6] U (pi, 7pi/6]. Untuk cot x &lt; -1 pada [0, 2pi), gamma = 3pi/4; solusinya (3pi/4, pi) U (7pi/4, 2pi). Latihan: selesaikan cot x &gt; 0 dan cot x ≤ 1 pada (0, pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan kotangen tercampur dengan sinus/kosinus.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi empat fungsi dasar selain sinus dan kosinus (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis arccot(-1) = -pi/4 lalu menulis interval (0, -pi/4) yang salah; pada cabang (0, pi), arccot(-1) adalah 3pi/4.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan periodisitas pi vs 2pi pada domain gabungan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbedaan periodisitas pi vs 2pi pada domain gabungan dalam kerangka Pertidaksamaan Tangen dan Kotangen Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi jumlah cabang solusi tangen/kotangen di dalam satu interval panjang 2pi atau lebih.</p>

  <h4>Poin bahasan</h4>
  <p>Satu periode sinus/kosinus (2pi) memuat tepat dua periode penuh tangen/kotangen; cara menghitung jumlah cabang tanpa terlewat saat domain tidak mulai dari 0; risiko kehilangan setengah solusi jika memakai periode 2pi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode dasar tan/cot adalah T = pi; dalam [0, 2pi) terdapat tepat 2 solusi unik untuk tan x = a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi panjang domain D dengan pi untuk memperkirakan banyaknya cabang (2 untuk panjang 2pi). 2. Tuliskan seluruh indeks k yang mungkin memberi irisan tak kosong dengan D. 3. Periksa ujung kiri dan kanan domain terhadap cabang pertama dan terakhir (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan x &gt; 0 pada [-pi, 2pi) memiliki 3 cabang penuh: (-pi, -pi/2) U (0, pi/2) U (pi, 3pi/2). Latihan: hitung dan tuliskan semua cabang tan x ≤ sqrt(3) pada [-pi/2, 3pi/2].</p>

  <h4>Batas Cakupan</h4>
  <p>Irisan sistem campuran periode pi dan 2pi dibahas sistematis pada Bab 14 dan Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pengaman penting sebelum Bab 7 dan Bab 14 (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan satu solusi di [0, 2pi) untuk tan x &gt; sqrt(3) dengan memakai + 2k*pi alih-alih + k*pi.</p>
  </details>

  <details>
  <summary><h3>E. Konversi rentang dasar (-pi/2, pi/2) ke [0, 2pi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah konversi rentang dasar (-pi/2, pi/2) ke [0, 2pi) dalam kerangka Pertidaksamaan Tangen dan Kotangen Elementer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur mekanis yang bebas salah saat menggeser interval tangen dari cabang utama ke domain non-negatif [0, 2pi).</p>

  <h4>Poin bahasan</h4>
  <p>Pengambilan nilai k = 0, 1, 2; pemotongan cabang k = 0 di 0 bila alpha &lt; 0; pemotongan cabang k = 2 di 2pi bila diperlukan; verifikasi titik ujung x = 0 dan x = 2pi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cabang k = 0: (-pi/2, pi/2); k = 1: (pi/2, 3pi/2); k = 2: (3pi/2, 5pi/2); irisan dengan [0, 2pi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk interval solusi pada k = 0. 2. Hitung pula k = 1 dan k = 2 (atau k = -1 jika D memuat nilai negatif). 3. Iris setiap interval dengan [0, 2pi). 4. Evaluasi nilai tan(0) = 0 jika x = 0 berada tepat pada batas (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tan x &gt; -1 pada [0, 2pi), cabang k=0 (-pi/4, pi/2) dipotong menjadi [0, pi/2); k=1 memberi (3pi/4, 3pi/2); k=2 (7pi/4, 5pi/2) dipotong menjadi (7pi/4, 2pi). Perhatikan x = 0 masuk karena tan 0 = 0 &gt; -1. Latihan: konversikan solusi umum tan x &lt; -sqrt(3)/3 ke [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya konversi domain linear tanpa perubahan frekuensi argumen.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 5.A–5.B dengan standar penulisan jawaban [0, 2pi) di seluruh buku (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis (0, pi/2) alih-alih [0, pi/2) untuk tan x &gt; -1 pada [0, 2pi) padahal x = 0 memenuhi pertidaksamaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pertidaksamaan Sekan dan Kosekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan pertidaksamaan sec x dan csc x dengan mengubahnya secara aman menjadi pertidaksamaan kosinus dan sinus melalui analisis tanda serta pemisahan kasus |a| &lt; 1, |a| = 1, dan |a| &gt; 1.</p>

  <details>
  <summary><h3>A. Pertidaksamaan sec x &gt; a dan sec x ≥ a melalui kosinus</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan sec x &gt; a dan sec x ≥ a melalui kosinus dalam kerangka Pertidaksamaan Sekan dan Kosekan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pertidaksamaan sec x &gt; a menjadi kasus kosinus yang ekuivalen tanpa melakukan perkalian silang yang salah tanda.</p>

  <h4>Poin bahasan</h4>
  <p>Ekuivalensi sec x = 1/cos x; sifat bahwa jika a &gt; 0, maka 1/cos x &gt; a ekuivalen dengan 0 &lt; cos x &lt; 1/a; jika a &lt; 0, maka 1/cos x &gt; a dipenuhi oleh semua cos x &gt; 0 ditambah cos x &lt; 1/a; jika a = 0, ekuivalen dengan cos x &gt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sec x = 1/cos x dengan cos x ≠ 0; untuk a &gt; 0: sec x &gt; a ⇔ 0 &lt; cos x &lt; 1/a; untuk a &lt; 0: sec x &gt; a ⇔ cos x &gt; 0 atau cos x &lt; 1/a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan kasus tanda a (a &gt; 0, a = 0, a &lt; 0). 2. Jika a &gt; 0, selesaikan 0 &lt; cos x &lt; 1/a (cek pula apakah 1/a ≤ 1). 3. Jika a &lt; 0, gabungkan daerah cos x &gt; 0 dengan cos x &lt; 1/a. 4. Pastikan titik cos x = 0 selalu terbuka (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sec x ≥ 2 pada [0, 2pi) ekuivalen dengan 0 &lt; cos x ≤ 1/2, sehingga solusinya [pi/3, pi/2) U (3pi/2, 5pi/3]. Sedangkan sec x &gt; -2 pada [0, 2pi) ekuivalen dengan cos x &gt; 0 atau cos x &lt; -1/2, sehingga solusinya [0, pi/2) U (2pi/3, 4pi/3) U (3pi/2, 2pi). Latihan: selesaikan sec x &gt; sqrt(2) pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspresi gabungan sec x + tan x; itu termasuk Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 4 (kosinus) dengan tambahan kendala penyebut tak nol (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan sec x ≥ -2 dengan cos x menjadi 1 ≥ -2cos x tanpa memisah kasus cos x &gt; 0 dan cos x &lt; 0.</p>
  </details>

  <details>
  <summary><h3>B. Pertidaksamaan csc x &lt; a dan csc x ≤ a melalui sinus</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan csc x &lt; a dan csc x ≤ a melalui sinus dalam kerangka Pertidaksamaan Sekan dan Kosekan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan kosekan dengan mengubahnya secara aman ke bentuk pertidaksamaan sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Kasus a &gt; 0 (csc x &lt; a ⇔ sin x &lt; 0 atau sin x &gt; 1/a); kasus a = 0 (csc x &lt; 0 ⇔ sin x &lt; 0); kasus a &lt; 0 (csc x &lt; a ⇔ 1/a &lt; sin x &lt; 0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>csc x = 1/sin x dengan sin x ≠ 0; untuk a &lt; 0: csc x &lt; a ⇔ 1/a &lt; sin x &lt; 0; untuk a &gt; 0: csc x &lt; a ⇔ sin x &lt; 0 atau sin x &gt; 1/a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda a. 2. Gunakan sifat resiprokal yang membalik arah ketidaksamaan hanya bila kedua ruas bertanda sama. 3. Kecualikan selalu sin x = 0 (x = k*pi). 4. Susun gabungan interval berurutan (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: csc x ≤ -2 pada [0, 2pi) ekuivalen dengan -1/2 ≤ sin x &lt; 0, memberi (pi, 7pi/6] U [11pi/6, 2pi). Latihan: selesaikan csc x &lt; 2 pada [0, 2pi) dan verifikasi di x = pi/6 (csc = 2, tidak memenuhi &lt;) serta x = 3pi/2 (csc = -1 &lt; 2, memenuhi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya kosekan murni; kombinasi dengan kuadrat dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 3 secara langsung pada kebalikan sinus (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi csc x &lt; 2 hanya sebagai sin x &gt; 1/2 sehingga seluruh daerah negatif (pi, 2pi) hilang.</p>
  </details>

  <details>
  <summary><h3>C. Penanganan khusus konstanta |a| &lt; 1</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penanganan khusus konstanta |a| &lt; 1 dalam kerangka Pertidaksamaan Sekan dan Kosekan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan sec x dan csc x saat konstanta a berada di celah terlarang (-1, 1).</p>

  <h4>Poin bahasan</h4>
  <p>Karena rentang sec x dan csc x adalah (-tak hingga, -1] U [1, tak hingga), maka untuk |a| &lt; 1: |sec x| &gt; a selalu benar di seluruh domain efektif; sec x &gt; a cukup menjadi cos x &gt; 0; sec x &lt; a cukup menjadi cos x &lt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Range(sec) = Range(csc) = (-infty, -1] U [1, infty); celah nilai kosong (-1, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah -1 &lt; a &lt; 1. 2. Jangan memakai arccos(1/a) karena |1/a| &gt; 1. 3. Sederhanakan langsung menjadi syarat tanda fungsi induknya (cos x &gt; 0 atau &lt; 0; sin x &gt; 0 atau &lt; 0). 4. Tetap kecualikan titik asimtot (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sec x ≥ 1/2 pada [0, 2pi), nilai sec tidak mungkin di (0, 1), sehingga ini ekuivalen dengan sec x ≥ 1 yaitu cos x &gt; 0, memberi [0, pi/2) U (3pi/2, 2pi). Latihan: selesaikan csc x &gt; -0.5 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada nilai konstan |a| &lt; 1 tanpa perubahan argumen.</p>

  <h4>Keterkaitan</h4>
  <p>Analogi dari kasus ekstrem Bab 3.C dan 4.C untuk fungsi resiprokal (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung arccos(2) ketika menyelesaikan sec x &gt; 1/2 lalu mengira tidak ada solusi.</p>
  </details>

  <details>
  <summary><h3>D. Pertidaksamaan nilai mutlak resiprokal |sec x| ≥ a dan |csc x| ≤ a</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan nilai mutlak resiprokal |sec x| ≥ a dan |csc x| ≤ a dalam kerangka Pertidaksamaan Sekan dan Kosekan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan yang melibatkan |sec x| dan |csc x| melalui reduksi ke |cos x| dan |sin x|.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk a ≥ 1: |sec x| ≥ a ekuivalen dengan 0 &lt; |cos x| ≤ 1/a, dan |sec x| ≤ a ekuivalen dengan |cos x| ≥ 1/a (yang otomatis menghindari nol); pola identik untuk kosekan dan sinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a ≥ 1: |sec x| &gt; a ⇔ 0 &lt; |cos x| &lt; 1/a; |sec x| &lt; a ⇔ |cos x| &gt; 1/a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi nilai a: jika a &lt; 1, |sec x| ≥ a berlaku di seluruh Dom(sec), sedangkan |sec x| ≤ a kosong. 2. Jika a ≥ 1, balik pertidaksamaan dan jaga agar penyebut ≠ 0. 3. Selesaikan pertidaksamaan |cos x| atau |sin x| pada keempat kuadran (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |sec x| ≤ 2 pada [0, 2pi) ⇔ |cos x| ≥ 1/2, memberi [0, pi/3] U [2pi/3, 4pi/3] U [5pi/3, 2pi). Latihan: selesaikan |csc x| &gt; sqrt(2) pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Pertidaksamaan nilai mutlak umum yang lebih kompleks dibahas pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan antara resiprokal (Bab 6) dan nilai mutlak (Bab 12) (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan titik x = pi/2 dan 3pi/2 pada jawaban |sec x| ≥ 2.</p>
  </details>

  <details>
  <summary><h3>E. Tabel pemetaan cepat fungsi resiprokal</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah tabel pemetaan cepat fungsi resiprokal dalam kerangka Pertidaksamaan Sekan dan Kosekan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum aturan konversi tanda dari pertidaksamaan sec/csc ke cos/sin ke dalam tabel keputusan yang bebas ambiguitas.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan sistematis seluruh kombinasi tanda (&lt;, ≤, &gt;, ≥) dengan selang nilai a in (-infty, -1), {-1}, (-1, 0), {0}, (0, 1), {1}, (1, infty); uji konsistensi pada titik sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks konversi (bentuk sec/csc, rentang a) → bentuk ekuivalen dalam (cos/sin) beserta larangan penyebut = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi rentang a pada tujuh kelas nilai. 2. Baca ekuivalensi dalam fungsi induk (cos atau sin). 3. Verifikasi satu nilai sampel dari masing-masing rentang positif dan negatif. 4. Tulis himpunan solusi akhir dalam bentuk interval terbuka/tertutup yang benar (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = 1, sec x ≥ 1 ⇔ cos x &gt; 0; sec x &gt; 1 ⇔ 0 &lt; cos x &lt; 1 (mengecualikan x = 2k*pi!). Latihan: buktikan bahwa pada [0, 2pi), sec x ≤ -1 ekuivalen dengan cos x &lt; 0, sedangkan sec x &lt; -1 mengecualikan x = pi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya rangkuman operasional fungsi resiprokal tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok pertidaksamaan elementer (Bab 3–6) sebelum masuk ke transformasi argumen di Bab 7 (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sec x &gt; 1 ekuivalen dengan cos x &gt; 0 sehingga keliru menyertakan x = 0 tempat sec(0) = 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pertidaksamaan dengan Argumen Linear dan Sudut Majemuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas penyelesaian pertidaksamaan dasar ke argumen linear omega*x + phi melalui teknik substitusi variabel antara u, penskalaan domain, penanganan koefisien negatif, dan penyaringan seluruh cabang solusi kembali ke domain awal.</p>

  <details>
  <summary><h3>A. Substitusi u = omega*x + phi dan pemetaan domain</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah substitusi u = omega*x + phi dan pemetaan domain dalam kerangka Pertidaksamaan dengan Argumen Linear dan Sudut Majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan domain x ke domain variabel bantu u agar tidak ada cabang solusi yang terlewat atau berlebih.</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi linear interval: jika a ≤ x &lt; b dan omega &gt; 0, maka omega*a + phi ≤ u &lt; omega*b + phi; pemecahan pertidaksamaan elementer pada u; pemetaan balik x = (u - phi)/omega.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>u = omega*x + phi; D_u = {omega*x + phi | x in D}; x = (u - phi)/omega; kelipatan periodik 2k*pi atau k*pi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan substitusi u = omega*x + phi. 2. Hitung rentang D_u secara eksak dari domain D. 3. Selesaikan pertidaksamaan elementer dalam u di seluruh D_u (bukan hanya [0, 2pi)). 4. Kembalikan setiap ujung interval u ke x dengan x = (u - phi)/omega (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(2x - pi/3) &gt; 1/2 pada [0, pi]. Dengan u = 2x - pi/3, D_u = [-pi/3, 5pi/3]. Pada D_u, sin u &gt; 1/2 memberi (pi/6, 5pi/6). Kembalikan ke x: pi/4 &lt; x &lt; 7pi/12. Latihan: selesaikan cos(3x + pi/4) ≤ 0 pada [0, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya argumen linear dalam x; argumen kuadrat seperti sin(x^2) tidak tercakup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur standar untuk seluruh Bab 8–10 dan aplikasi waktu pada Bab 18 (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan sin(2x) &gt; 1/2 hanya di [0, 2pi) lalu membagi dua tanpa memperluas u hingga 4pi saat domain x adalah [0, 2pi).</p>
  </details>

  <details>
  <summary><h3>B. Penskalaan periode dan penghitungan jumlah siklus</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penskalaan periode dan penghitungan jumlah siklus dalam kerangka Pertidaksamaan dengan Argumen Linear dan Sudut Majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah pengulangan busur solusi akibat perubahan frekuensi omega pada domain tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Periode baru T_baru = 2pi/|omega| untuk sin/cos/sec/csc dan T_baru = pi/|omega| untuk tan/cot; cara menentukan banyak siklus di dalam domain panjang L; menjaga keteraturan ujung kiri dan kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_baru = T_dasar / |omega|; banyak siklus penuh N = floor(L / T_baru); panjang interval solusi diskalakan oleh faktor 1/|omega|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung periode efektif T_baru. 2. Cari solusi satu siklus pertama. 3. Geser sejauh m*T_baru untuk setiap bilangan bulat m yang masih beririsan dengan D. 4. Potong cabang pertama dan terakhir tepat di batas D (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos(4x) ≥ sqrt(2)/2 pada [0, 2pi) memiliki T_baru = pi/2 (4 siklus penuh). Satu siklus dasar [-pi/16, pi/16] memberi total 4 busur penuh dalam [0, 2pi): [0, pi/16] U [7pi/16, 9pi/16] U [15pi/16, 17pi/16] U [23pi/16, 25pi/16] U [31pi/16, 2pi). Latihan: tentukan panjang total solusi sin(3x) &gt; 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi dengan dua frekuensi berbeda seperti sin(2x) &gt; cos(3x); kasus itu disinggung pada Bab 10 dan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 7.A dan dipakai saat menghitung duty cycle di Bab 16 (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser solusi sin(2x) &gt; 1/2 dengan + 2k*pi (periode lama) alih-alih + k*pi (periode baru pi).</p>
  </details>

  <details>
  <summary><h3>C. Penanganan koefisien negatif omega &lt; 0</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penanganan koefisien negatif omega &lt; 0 dalam kerangka Pertidaksamaan dengan Argumen Linear dan Sudut Majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan arah ketidaksamaan ketika argumen memiliki koefisien x negatif seperti sin(-2x + pi/4) &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <p>Dua strategi ekuivalen: (1) gunakan sifat genap/ganjil terlebih dulu (mis. sin(-A) = -sin(A) dan cos(-A) = cos(A)), atau (2) biarkan u = omega*x + phi lalu balik tanda ketidaksamaan saat membagi dengan omega &lt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(phi - omega*x) = -sin(omega*x - phi); cos(phi - omega*x) = cos(omega*x - phi); jika a &lt; u &lt; b dan omega &lt; 0, maka (b - phi)/omega &lt; x &lt; (a - phi)/omega.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Direkomendasikan menormalisasi koefisien x menjadi positif memakai paritas fungsi. 2. Jika memakai substitusi langsung, balik kedua tanda ketidaksamaan dan tukar posisi batas kiri-kanan saat membagi oleh omega &lt; 0. 3. Uji satu titik interior pada ekspresi awal (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos(pi/3 - 2x) ≥ 1/2 sama dengan cos(2x - pi/3) ≥ 1/2 karena cos genap; pada [0, pi], u = 2x - pi/3 in [-pi/3, 5pi/3] memberi [-pi/3, pi/3] U {5pi/3} sehingga x in [0, pi/3] U {pi}. Latihan: selesaikan sin(pi/6 - x) &gt; 1/2 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk koefisien real konstan omega ≠ 0; kasus omega = 0 tereduksi menjadi konstanta.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan sifat paritas dari Subbab 2.D untuk mencegah galat pembalikan tanda (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi interval 0 &lt; -2x &lt; pi dengan -2 lalu menulis 0 &lt; x &lt; -pi/2 tanpa menukar arah ketidaksamaan.</p>
  </details>

  <details>
  <summary><h3>D. Penyaringan solusi umum ke domain terbatas [0, T)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penyaringan solusi umum ke domain terbatas [0, t) dalam kerangka Pertidaksamaan dengan Argumen Linear dan Sudut Majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring himpunan solusi umum berbentuk indeks k in Z ke dalam domain tertutup maupun setengah terbuka tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Penyusunan pertidaksamaan indeks k agar komponen solusi beririsan dengan [L, R]; pengecekan ujung terpotong (clipping); pemastian tidak ada komponen k yang terlewat di ujung kiri L atau kanan R.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat irisan [a_k, b_k] irisan [L, R] ≠ {} adalah a_k ≤ R dan b_k ≥ L (ketat bila kurung biasa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan interval umum (a + k*T_baru, b + k*T_baru). 2. Selesaikan b + k*T_baru &gt; L dan a + k*T_baru &lt; R untuk menemukan rentang integer k. 3. Evaluasi tiap k yang memenuhi. 4. Ambil irisan masing-masing dengan D = [L, R] (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari solusi umum tan(2x) ≥ 1 yaitu [pi/8 + k*pi/2, pi/4 + k*pi/2), syarat irisan dengan [0, pi] adalah k in {0, 1}, memberi [pi/8, pi/4) U [5pi/8, 3pi/4). Cek k = -1 memberi [-3pi/8, -pi/4) di luar [0, pi]. Latihan: saring solusi umum sin(2x + pi/6) ≤ -1/2 ke domain [0, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Penggabungan dua keluarga interval yang saling berdekatan dianalisis di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan akurasi pemotongan domain untuk semua bab lanjutan (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencoba k = 0 dan k = 1 tanpa memeriksa k = -1 saat ada pergeseran fase positif yang menggeser cabang ke kiri.</p>
  </details>

  <details>
  <summary><h3>E. Pertidaksamaan tangen dan kotangen berargumen linear</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan tangen dan kotangen berargumen linear dalam kerangka Pertidaksamaan dengan Argumen Linear dan Sudut Majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan tan(omega*x + phi) dan cot(omega*x + phi) dengan melacak posisi seluruh asimtot yang ikut bergeser.</p>

  <h4>Poin bahasan</h4>
  <p>Asimtot tan(omega*x + phi) terletak di omega*x + phi = pi/2 + k*pi; penskalaan jarak antar-asimtot menjadi pi/|omega|; contoh kasus domain memuat beberapa asimtot sekaligus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimtot baru: x = (pi/2 - phi + k*pi)/omega untuk tan, dan x = (-phi + k*pi)/omega untuk cot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi u = omega*x + phi dan petakan D ke D_u. 2. Selesaikan tan u atau cot u pada D_u dengan seluruh asimtot tetap terbuka. 3. Kembalikan setiap batas interval dan asimtot ke x. 4. Urutkan dari kiri ke kanan (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan(2x - pi/4) &lt; sqrt(3) pada [0, pi]. D_u = [-pi/4, 7pi/4]. Cabang tan u &lt; sqrt(3) pada D_u: [-pi/4, pi/3) U (pi/2, 4pi/3) U (3pi/2, 7pi/4]. Konversi ke x: [0, 7pi/24) U (3pi/8, 19pi/24) U (7pi/8, pi]. Latihan: selesaikan cot(3x) ≥ 1 pada (0, pi/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rasional yang memuat tan(omega x) di penyebut sekaligus pembilang.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5 dengan teknik substitusi linear Bab 7 (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan fakta bahwa asimtot x = pi/2 ikut berubah menjadi x = (pi/2 - phi)/omega ketika argumen ditransformasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pertidaksamaan Bentuk Kuadrat dalam Satu Fungsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah pertidaksamaan kuadrat trigonometri dengan substitusi t = f(x). Kekhususan utamanya adalah kendala rentang |t| ≤ 1 untuk sinus/kosinus dan ketakterbatasan rentang untuk tangen, sesuai metode Sullivan (2020) dan Stewart dkk. (2016).</p>

  <details>
  <summary><h3>A. Substitusi t = f(x) dan kendala rentang variabel baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah substitusi t = f(x) dan kendala rentang variabel baru dalam kerangka Pertidaksamaan Bentuk Kuadrat dalam Satu Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi pertidaksamaan kuadrat trigonometri menjadi pertidaksamaan polinomial derajat dua disertai kendala rentang fungsi induk.</p>

  <h4>Poin bahasan</h4>
  <p>Penetapan t = sin x atau t = cos x dengan kendala wajib -1 ≤ t ≤ 1; t = tan x atau t = cot x dengan t in R; t = sec x atau csc x dengan |t| ≥ 1; pentingnya mengiris solusi aljabar dengan rentang t sebelum kembali ke x.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(t) = a*t^2 + b*t + c ? 0; kendala: sin/cos → t in [-1, 1]; tan/cot → t in R; sec/csc → t in (-infty, -1] U [1, infty).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan seluruh suku hanya memuat satu fungsi f(x). 2. Ganti f(x) = t dan catat himpunan rentang R_f. 3. Selesaikan pertidaksamaan kuadrat P(t) ? 0 secara aljabar. 4. Iris himpunan solusi t dengan R_f (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2sin^2 x - 3sin x - 2 ≤ 0. Dengan t = sin x in [-1, 1], (2t+1)(t-2) ≤ 0 memberi t in [-1/2, 2]. Iris dengan [-1, 1] menjadi t in [-1/2, 1], sehingga di [0, 2pi) solusinya [0, 7pi/6] U [11pi/6, 2pi). Latihan: tuliskan himpunan t efektif untuk cos^2 x + cos x - 2 &lt; 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup persamaan dua fungsi yang perlu identitas Pythagoras terlebih dahulu (lihat Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar pertidaksamaan kuadrat dengan Bab 3–6 (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan (2t+1)(t-2) ≤ 0 lalu mencoba mencari sudut x dengan sin x = 2 sebagai batas atas.</p>
  </details>

  <details>
  <summary><h3>B. Pemfaktoran kuadrat sinus dan kosinus</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemfaktoran kuadrat sinus dan kosinus dalam kerangka Pertidaksamaan Bentuk Kuadrat dalam Satu Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan kuadrat murni melalui pemfaktoran, metode garis bilangan t, dan pemetaan balik ke sudut.</p>

  <h4>Poin bahasan</h4>
  <p>Pemfaktoran bentuk ax^2 + bx + c dan selisih kuadrat; penentuan tanda + / - / + pada garis bilangan t; translasi interval t = (t_1, t_2) menjadi gabungan busur di lingkaran satuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a(t - t_1)(t - t_2) &gt; 0; jika a &gt; 0, solusi di luar akar (-infty, t_1) U (t_2, infty); jika tanda &lt;, solusi di antara akar (t_1, t_2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindahkan semua suku ke satu ruas dengan koefisien a &gt; 0. 2. Faktorkan P(t) menjadi a(t - t_1)(t - t_2). 3. Pilih daerah di antara akar (&lt;) atau di luar akar (&gt;). 4. Iris dengan [-1, 1]. 5. Ubah tiap segmen t menjadi interval x (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2cos^2 x - cos x - 1 &gt; 0 pada [0, 2pi). (2t+1)(t-1) &gt; 0 memberi t &lt; -1/2 atau t &gt; 1. Iris dengan [-1, 1] hanya menyisakan -1 ≤ t &lt; -1/2, sehingga cos x &lt; -1/2 ⇒ x in (2pi/3, 4pi/3). Latihan: selesaikan 2sin^2 x - sin x ≥ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya bentuk yang mudah difaktorkan; akar irasional dibahas pada Subbab 8.E.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Subbab 8.A dengan pola akar ganda (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cos x &lt; -1/2 mengharuskan kita mengecualikan cos x = -1 pada tanda &gt;, padahal -1 &lt; -1/2 tetap memenuhi 2(-1)^2 - (-1) - 1 = 2 &gt; 0.</p>
  </details>

  <details>
  <summary><h3>C. Metode garis bilangan t dan pemetaan balik ke busur</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah metode garis bilangan t dan pemetaan balik ke busur dalam kerangka Pertidaksamaan Bentuk Kuadrat dalam Satu Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan dua atau lebih interval t yang terpisah secara sistematis menjadi himpunan sudut terurut pada [0, 2pi).</p>

  <h4>Poin bahasan</h4>
  <p>Menangani kasus t in [-1, t_1) U (t_2, 1] yang menghasilkan hingga empat busur terpisah; pengurutan titik batas sudut secara monoton naik; pengecekan ulang agar tidak ada busur ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan T^{-1}: (t_1, t_2) → gabungan interval di [0, 2pi) dengan t = f(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai garis horizontal y = t_1 dan y = t_2 (untuk sin) atau vertikal x = t_1 dan x = t_2 (untuk cos) pada lingkaran satuan. 2. Arsir pita di antara atau di luar kedua garis tersebut. 3. Baca semua busur terarsir berlawanan arah jarum jam dari 0 hingga 2pi (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 1/2 ≤ sin x &lt; sqrt(3)/2 pada [0, 2pi), pita horizontal antara y = 1/2 dan y = sqrt(3)/2 memotong dua busur terpisah: [pi/6, pi/3) U (2pi/3, 5pi/6]. Latihan: petakan solusi 0 &lt; cos^2 x ≤ 1/4 ke [0, 2pi) (jawaban: 4 busur).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi komposisi f(g(x)) bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kebingungan urutan interval saat satu himpunan t pecah menjadi banyak busur x (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur status terbuka dan tertutup antara batas t_1 (mis. ≤) dan batas t_2 (mis. &lt;) ketika menulis busur kedua di KII.</p>
  </details>

  <details>
  <summary><h3>D. Kasus diskriminan negatif dan nol (definit positif/negatif)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus diskriminan negatif dan nol (definit positif/negatif) dalam kerangka Pertidaksamaan Bentuk Kuadrat dalam Satu Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pertidaksamaan kuadrat trigonometri dengan diskriminan Delta ≤ 0 yang berujung pada seluruh domain atau titik terisolasi.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus diskriminan Delta = b^2 - 4ac; kondisi Delta &lt; 0 (bentuk definit positif jika a &gt; 0, definit negatif jika a &lt; 0); kondisi Delta = 0 (akar kembar t_0 = -b/(2a), hanya relevan jika t_0 in R_f).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Delta = b^2 - 4ac; P(t) = a(t + b/(2a))^2 - Delta/(4a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Delta sebelum memaksakan pemfaktoran. 2. Jika Delta &lt; 0 dan a &gt; 0: P(t) &gt; 0 benar di semua D_eff, P(t) &lt; 0 kosong. 3. Jika Delta = 0: periksa apakah t_0 in R_f; jika tidak, maka P(t) = 0 tak pernah tercapai sehingga &gt; dan ≥ bernilai sama (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin^2 x - sin x + 1 &gt; 0 memiliki Delta = 1 - 4 = -3 &lt; 0, maka benar untuk semua x in R. Untuk sin^2 x - 2sin x + 1 &gt; 0 ⇔ (sin x - 1)^2 &gt; 0, solusinya R \ {pi/2 + 2k*pi}. Latihan: selesaikan cos^2 x + 4cos x + 4 ≥ 0 dan cos^2 x + 4cos x + 4 &gt; 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis definit hanya untuk derajat dua dalam satu fungsi trigonometri.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi seluruh kasus kuadrat sebelum beranjak ke akar kuadrat irasional (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan (sin x - 1)^2 ≥ 0 memiliki solusi berbeda dari (sin x - 1)^2 &gt; 0 saat diminta pertidaksamaan ketat tanpa mengecualikan pi/2.</p>
  </details>

  <details>
  <summary><h3>E. Akar irasional menggunakan rumus kuadratik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah akar irasional menggunakan rumus kuadratik dalam kerangka Pertidaksamaan Bentuk Kuadrat dalam Satu Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan kuadrat trigonometri ketika akar polinomial P(t) tidak rasional.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan rumus abc t_{1,2} = (-b +- sqrt(b^2 - 4ac))/(2a); pengecekan apakah t_1, t_2 jatuh di [-1, 1] secara numerik; penulisan batas sudut eksak memakai arcsin/arccos.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>t_{1,2} = (-b +- sqrt(Delta))/(2a); perbandingan terhadap -1 dan 1 tanpa pembulatan prematur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Delta &gt; 0 dan nilai akar eksak t_1 &lt; t_2. 2. Taksir posisi numerik t_1, t_2 terhadap -1 dan 1 untuk membuang akar di luar rentang. 3. Nyatakan batas sudut eksak dalam bentuk arcsin(t_i) atau arccos(t_i). 4. Verifikasi dengan titik uji istimewa di sekitar batas (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin^2 x + sin x - 1 &gt; 0 memberi akar t_{1,2} = (-1 +- sqrt(5))/2. Karena (-1 - sqrt(5))/2 ≈ -1.618 &lt; -1 dan (-1 + sqrt(5))/2 ≈ 0.618 in (-1, 1), maka solusinya adalah sin x &gt; (sqrt(5)-1)/2, yaitu (arcsin((sqrt(5)-1)/2), pi - arcsin((sqrt(5)-1)/2)) pada [0, 2pi). Latihan: selesaikan cos^2 x - cos x - 1 ≤ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode numerik untuk polinomial berderajat ≥ 3.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 8.B dan 3.E ke situasi koefisien umum (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang akar irasional secara keliru karena salah menaksir nilai sqrt(5) ≈ 2.236.</p>
  </details>

  <details>
  <summary><h3>F. Pertidaksamaan kuadrat dalam tan x, cot x, sec x, dan csc x</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan kuadrat dalam tan x, cot x, sec x, dan csc x dalam kerangka Pertidaksamaan Bentuk Kuadrat dalam Satu Fungsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan kuadrat pada empat fungsi tak terbatas dengan tetap menjaga pengecualian asimtot.</p>

  <h4>Poin bahasan</h4>
  <p>Keunggulan tan x dan cot x karena rentangnya seluruh R (tidak ada akar yang terbuang), tetapi asimtot wajib memotong setiap interval solusi; kendala |t| ≥ 1 pada sec x dan csc x.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(tan x) ? 0 dengan x ≠ pi/2 + k*pi; P(sec x) ? 0 dengan |sec x| ≥ 1 dan cos x ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi t = tan x (atau sec x). 2. Selesaikan P(t) ? 0. 3. Jika t = tan x, langsung ubah ke interval sudut lalu potong oleh asimtot pi/2 + k*pi. 4. Jika t = sec x, iris dulu dengan (-infty, -1] U [1, infty) sebelum memetakan ke x (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan^2 x - 3 ≤ 0 pada [0, pi) memberi -sqrt(3) ≤ tan x ≤ sqrt(3). Karena asimtot x = pi/2 berada di tengah, solusinya terpecah menjadi [0, pi/3] U [2pi/3, pi). Latihan: selesaikan sec^2 x - 2sec x ≥ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan yang mencampur tan^2 x dan sec x (itu masuk Bab 10 melalui 1 + tan^2 x = sec^2 x).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik Bab 5, 6, dan 8 menjadi keahlian utuh (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan solusi tan^2 x ≤ 3 pada [0, pi) sebagai [0, pi/3] tanpa menyertakan cabang (2pi/3, pi) yang juga memenuhi -sqrt(3) ≤ tan x ≤ 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Pertidaksamaan Bentuk Linear a sin x + b cos x terhadap c</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bentuk klasik linear homogen dan non-homogen a sin x + b cos x ? c melalui metode reduksi amplitudo-fase R sin(x + phi) serta alternatif substitusi setengah sudut Weierstrass.</p>

  <details>
  <summary><h3>A. Reduksi ke bentuk amplitudo-fase R sin(x + phi) &gt; c</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah reduksi ke bentuk amplitudo-fase r sin(x + phi) &gt; c dalam kerangka Pertidaksamaan Bentuk Linear a sin x + b cos x terhadap c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah kombinasi linear a sin x + b cos x menjadi satu fungsi sinus tunggal agar dapat diselesaikan dengan Bab 3 dan Bab 7.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus R = sqrt(a^2 + b^2); penentuan sudut fase phi dari cos phi = a/R dan sin phi = b/R (atau versi kosinus R cos(x - psi)); identifikasi kuadran phi berdasarkan tanda (a, b).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a sin x + b cos x = R sin(x + phi), dengan R = sqrt(a^2 + b^2) &gt; 0, cos phi = a/R, sin phi = b/R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan a dan b tidak keduanya nol. 2. Hitung R = sqrt(a^2 + b^2). 3. Tentukan kuadran phi dari titik (a, b) (hindari arctan(b/a) mentah jika a &lt; 0). 4. Tulis ulang menjadi sin(x + phi) ? c/R. 5. Selesaikan dengan metode substitusi Bab 7 (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x + sqrt(3) cos x &gt; 1 pada [0, 2pi). R = 2, cos phi = 1/2, sin phi = sqrt(3)/2 ⇒ phi = pi/3. Jadi sin(x + pi/3) &gt; 1/2. Dengan u = x + pi/3 in [pi/3, 7pi/3], didapat [pi/3, 5pi/6) U (13pi/6, 7pi/3), sehingga x in [0, pi/2) U (11pi/6, 2pi). Latihan: ubah sqrt(3) sin x - cos x ≤ -1 ke bentuk amplitudo-fase dan selesaikan di [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku apabila frekuensi sinus dan kosinus identik; untuk a sin(2x) + b cos x gunakan metode lain.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan identitas jumlah sudut (Buku 11) dengan pertidaksamaan linear (Bab 7) (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan phi = arctan(b/a) tanpa menambahkan pi ketika a &lt; 0 sehingga tanda hasil reduksi terbalik.</p>
  </details>

  <details>
  <summary><h3>B. Syarat eksistensi |c| ≤ sqrt(a^2 + b^2)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah syarat eksistensi |c| ≤ sqrt(a^2 + b^2) dalam kerangka Pertidaksamaan Bentuk Linear a sin x + b cos x terhadap c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara instan apakah pertidaksamaan a sin x + b cos x ? c selalu benar, tidak punya solusi, atau berbentuk interval.</p>

  <h4>Poin bahasan</h4>
  <p>Nilai maksimum adalah R = sqrt(a^2 + b^2) dan minimum adalah -R; klasifikasi kasus |c| &gt; R, c = R, dan c = -R; kaitannya dengan pertidaksamaan Cauchy-Schwarz.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>-R ≤ a sin x + b cos x ≤ R dengan R = sqrt(a^2 + b^2); bukti via (a sin x + b cos x)^2 ≤ (a^2 + b^2)(sin^2 x + cos^2 x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung R = sqrt(a^2 + b^2) dan bandingkan |c| terhadap R. 2. Jika c &gt; R, tanda &gt; atau ≥ menghasilkan {}. 3. Jika c &lt; -R, tanda &gt; atau ≥ berlaku di seluruh D. 4. Jika c = R, tanda ≥ hanya memuat titik puncak sin(x + phi) = 1 (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 sin x + 4 cos x &gt; 5 memiliki R = 5 = c sehingga himpunan penyelesaiannya {}. Jika tandanya ≥, maka solusinya titik tunggal x = pi/2 - arcsin(4/5) + 2k*pi. Latihan: tentukan solusi 5 sin x - 12 cos x ≤ -14 pada R.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus dengan parameter a, b bergantung pada x.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah perhitungan sia-sia atau arcsin(c/R) di luar domain [-1, 1] (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis batas 3 sin x + 4 cos x ≤ 7 sebagai arcsin(7/5) yang tidak terdefinisi.</p>
  </details>

  <details>
  <summary><h3>C. Bentuk alternatif R cos(x - psi) &gt; c</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah bentuk alternatif r cos(x - psi) &gt; c dalam kerangka Pertidaksamaan Bentuk Linear a sin x + b cos x terhadap c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan a sin x + b cos x ? c dalam bentuk kosinus untuk memanfaatkan simetri genap kosinus.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas a cos x + b sin x = R cos(x - psi) dengan cos psi = a/R dan sin psi = b/R; efisiensi ketika solusi dicari pada domain simetris di sekitar psi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a cos x + b sin x = R cos(x - psi), R = sqrt(a^2 + b^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun koefisien kosinus di depan. 2. Hitung R dan psi sesuai kuadran (a, b). 3. Ubah menjadi cos(x - psi) ? c/R. 4. Gunakan interval simetris (-beta, beta) untuk u = x - psi bila tanda &gt; atau ≥ (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos x - sin x ≥ sqrt(2)/2 pada [0, 2pi). R = sqrt(2), psi = -pi/4 (atau 7pi/4). Jadi cos(x + pi/4) ≥ 1/2, memberi |x + pi/4 - 2k*pi| ≤ pi/3 ⇒ [0, pi/12] U [17pi/12, 2pi). Latihan: bandingkan hasil sin x + cos x &gt; 1 memakai bentuk R sin dan R cos.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya alternatif setara untuk Subbab 9.A.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simetri kosinus (Bab 4) dengan kombinasi linear (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menukar tanda menjadi cos(x + psi) padahal cos(x - psi) = cos x cos psi + sin x sin psi.</p>
  </details>

  <details>
  <summary><h3>D. Metode substitusi setengah sudut t = tan(x/2)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah metode substitusi setengah sudut t = tan(x/2) dalam kerangka Pertidaksamaan Bentuk Linear a sin x + b cos x terhadap c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan substitusi Weierstrass sebagai metode alternatif untuk mengubah pertidaksamaan linear menjadi pertidaksamaan rasional aljabar.</p>

  <h4>Poin bahasan</h4>
  <p>Substitusi sin x = 2t/(1 + t^2) dan cos x = (1 - t^2)/(1 + t^2) dengan t = tan(x/2); keuntungan penyebut 1 + t^2 &gt; 0 selalu positif; keharusan memeriksa titik x = (2k+1)pi secara terpisah karena tan(x/2) tak terdefinisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>t = tan(x/2); sin x = 2t/(1+t^2), cos x = (1-t^2)/(1+t^2); karena 1 + t^2 &gt; 0, pengalian kedua ruas tidak membalik tanda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji secara langsung apakah x = pi + 2k*pi memenuhi pertidaksamaan awal. 2. Untuk x ≠ pi + 2k*pi, substitusi t = tan(x/2) lalu kalikan kedua ruas dengan 1 + t^2 &gt; 0. 3. Selesaikan pertidaksamaan kuadrat dalam t. 4. Konversikan interval t ke x/2 lalu kalikan 2. 5. Gabungkan titik x = pi jika lulus langkah 1 (Andreescu &amp; Feng, 2005).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 sin x + 4 cos x ≥ 4 pada [0, 2pi). Uji x = pi: -4 ≥ 4 (salah). Substitusi: 6t + 4(1 - t^2) ≥ 4(1 + t^2) ⇔ 6t - 8t^2 ≥ 0 ⇔ 2t(3 - 4t) ≥ 0 ⇒ 0 ≤ t ≤ 3/4. Jadi 0 ≤ x/2 ≤ arctan(3/4) ⇒ [0, 2 arctan(3/4)]. Latihan: uji kasus x = pi pada 3 sin x - 4 cos x ≥ 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan substitusi setengah sudut pada fungsi rasional umum disinggung pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan jalur aljabar penuh ketika identitas amplitudo-fase kurang nyaman (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan solusi x = pi pada pertidaksamaan seperti sin x - cos x &gt; 0 hanya karena tidak terjangkau oleh substitusi t = tan(x/2).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan strategi amplitudo-fase vs setengah sudut</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbandingan strategi amplitudo-fase vs setengah sudut dalam kerangka Pertidaksamaan Bentuk Linear a sin x + b cos x terhadap c.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode tercepat dan paling minim risiko galat antara reduksi R sin(x + phi) dan substitusi t = tan(x/2).</p>

  <h4>Poin bahasan</h4>
  <p>Kelebihan metode amplitudo-fase (tidak kehilangan titik x = pi, langsung memberi interval sudut); kelebihan metode setengah sudut (mengubah sudut irasional ke akar kuadrat aljabar t); perbandingan akurasi ujung interval.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria pemilihan: sudut istimewa/R rasional → amplitudo-fase; kebutuhan ekspresi rasional/tangen → setengah sudut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa rasio b/a: jika menghasilkan sudut istimewa (1, sqrt(3), 1/sqrt(3)), gunakan R sin atau R cos. 2. Jika soal melibatkan pembagian dengan a sin x + b cos x + d, pertimbangkan t = tan(x/2). 3. Selalu lakukan uji titik x = pi bila memakai metode kedua (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sin x + cos x &gt; 1, amplitudo-fase memberi hasil instan (0, pi/2) dalam 3 baris, sedangkan t = tan(x/2) memberi 2t + 1 - t^2 &gt; 1 + t^2 ⇔ t(1 - t) &gt; 0 ⇒ 0 &lt; t &lt; 1 ⇒ (0, pi/2). Latihan: pilih metode terbaik untuk 5 sin x + 12 cos x &lt; 13 dan jelaskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan hanya pada kelas linear homogen/non-homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum memasuki campuran dua fungsi non-linear di Bab 10 (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih substitusi t = tan(x/2) untuk soal sudut istimewa lalu melakukan kesalahan aljabar dan kehilangan titik batas pi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pertidaksamaan Campuran Dua Fungsi dan Identitas Pengurang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan penyederhanaan pertidaksamaan yang memuat dua fungsi trigonometri berbeda atau sudut ganda menggunakan identitas Pythagoras, sudut ganda, dan jumlah-ke-hasil kali sebelum analisis tanda.</p>

  <details>
  <summary><h3>A. Reduksi ke satu fungsi dengan identitas Pythagoras</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah reduksi ke satu fungsi dengan identitas pythagoras dalam kerangka Pertidaksamaan Campuran Dua Fungsi dan Identitas Pengurang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah campuran sin^2 x dan cos x (atau tan^2 x dan sec x) menjadi satu fungsi tunggal tanpa mengubah domain.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan sin^2 x = 1 - cos^2 x, cos^2 x = 1 - sin^2 x, tan^2 x = sec^2 x - 1, cot^2 x = csc^2 x - 1; kehati-hatian pada domain saat mengganti tan^2 x yang memuat larangan cos x = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin^2 x + cos^2 x = 1; 1 + tan^2 x = sec^2 x (cos x ≠ 0); 1 + cot^2 x = csc^2 x (sin x ≠ 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan fungsi berpangkat satu sebagai variabel utama t. 2. Ganti fungsi berpangkat dua memakai identitas Pythagoras. 3. Catat syarat domain asli sebelum penyederhanaan. 4. Selesaikan sebagai pertidaksamaan kuadrat Bab 8 (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2sin^2 x + 3cos x &gt; 0 pada [0, 2pi). Ganti sin^2 x = 1 - cos^2 x: 2 - 2cos^2 x + 3cos x &gt; 0 ⇔ 2cos^2 x - 3cos x - 2 &lt; 0 ⇔ (2cos x + 1)(cos x - 2) &lt; 0. Karena cos x - 2 &lt; 0 selalu benar, cukup 2cos x + 1 &gt; 0 ⇒ cos x &gt; -1/2 ⇒ [0, 2pi/3) U (4pi/3, 2pi). Latihan: selesaikan tan^2 x - 2sec x + 1 ≤ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian identitas Pythagoras (milik Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah bentuk campuran menjadi format siap pakai untuk Bab 8 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti sin^2 x dengan 1 - cos^2 x lalu keliru mendistribusikan tanda minus menjadi -1 - cos^2 x.</p>
  </details>

  <details>
  <summary><h3>B. Eliminasi sudut ganda sin 2x dan cos 2x</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah eliminasi sudut ganda sin 2x dan cos 2x dalam kerangka Pertidaksamaan Campuran Dua Fungsi dan Identitas Pengurang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan yang mencampur sudut x dan sudut 2x melalui pemilihan identitas sudut ganda yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga varian cos 2x (cos^2 - sin^2, 2cos^2 - 1, 1 - 2sin^2); faktorisasi sin 2x = 2 sin x cos x untuk memunculkan faktor bersama; pencegahan pembagian dengan sin x atau cos x.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin 2x = 2 sin x cos x; cos 2x = 2cos^2 x - 1 = 1 - 2sin^2 x = cos^2 x - sin^2 x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika ada cos 2x bersama cos x, pilih 2cos^2 x - 1; bersama sin x, pilih 1 - 2sin^2 x. 2. Jika ada sin 2x bersama sin x atau cos x, faktorkan ke satu ruas menjadi sin x (2cos x - 1) ? 0. 3. Buat tabel tanda untuk masing-masing faktor (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin 2x &gt; sin x pada [0, 2pi) ⇔ sin x (2cos x - 1) &gt; 0. Titik kritis: 0, pi/3, pi, 5pi/3. Uji tanda memberi (0, pi/3) U (pi, 5pi/3). Latihan: selesaikan cos 2x + cos x ≥ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sudut tiga kali lipat kecuali sebagai latihan pengayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan identitas sudut ganda (Buku 12) secara operasional untuk pertidaksamaan (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi kedua ruas sin 2x &gt; sin x dengan sin x menjadi cos x &gt; 1/2 sehingga solusi pada kuadran III (pi, 5pi/3) hilang seluruhnya.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi jumlah-ke-hasil kali untuk faktorisasi tanda</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah transformasi jumlah-ke-hasil kali untuk faktorisasi tanda dalam kerangka Pertidaksamaan Campuran Dua Fungsi dan Identitas Pengurang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah jumlah atau selisih sinus/kosinus menjadi bentuk perkalian agar tanda mudah ditentukan melalui tabel faktor.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan rumus sum-to-product untuk bentuk sin(ax) +- sin(bx) ? 0 dan cos(ax) +- cos(bx) ? 0; pentingnya mengalikan tanda dua faktor berperiode berbeda pada satu periode bersama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin A - sin B = 2 cos((A+B)/2) sin((A-B)/2); cos A + cos B = 2 cos((A+B)/2) cos((A-B)/2); cos A - cos B = -2 sin((A+B)/2) sin((A-B)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindahkan semua suku ke kiri sehingga ruas kanan adalah 0. 2. Terapkan rumus jumlah-ke-hasil kali. 3. Tentukan seluruh pembuat nol tiap faktor pada domain D. 4. Susun tabel tanda gabungan untuk menentukan interval solusi (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin 3x &gt; sin x pada [0, pi) ⇔ 2 cos 2x sin x &gt; 0. Pada (0, pi), sin x &gt; 0 selalu benar sehingga cukup cos 2x &gt; 0 ⇒ 2x in (0, pi/2) U (3pi/2, 2pi) ⇒ x in (0, pi/4) U (3pi/4, pi). Latihan: selesaikan cos 3x + cos x ≤ 0 pada [0, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan rumus jumlah-ke-hasil kali tetap berada di Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan untuk menyelesaikan pertidaksamaan multifrekuensi yang tampak rumit (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus di depan rumus cos A - cos B = -2 sin((A+B)/2) sin((A-B)/2).</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan langsung sin x &gt; cos x dan variasi kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbandingan langsung sin x &gt; cos x dan variasi kuadrat dalam kerangka Pertidaksamaan Campuran Dua Fungsi dan Identitas Pengurang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan perbandingan langsung antarfungsi dasar seperti sin x &gt; cos x, sin x ≥ |cos x|, dan sin^2 x &gt; cos^2 x.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga cara ekuivalen: (1) reduksi sin x - cos x = sqrt(2) sin(x - pi/4) &gt; 0; (2) membaca posisi relatif grafik y = sin x dan y = cos x; (3) membagi dengan cos x secara terpisah untuk cos x &gt; 0 dan cos x &lt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin x &gt; cos x ⇔ x in (pi/4 + 2k*pi, 5pi/4 + 2k*pi); sin^2 x &gt; cos^2 x ⇔ cos 2x &lt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari membagi sin x &gt; cos x dengan cos x tanpa memisah kasus. 2. Pindahkan menjadi sin x - cos x &gt; 0 atau pakai perpotongan di pi/4 dan 5pi/4. 3. Untuk bentuk kuadrat sin^2 x &gt; cos^2 x, ubah ke cos 2x &lt; 0 (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x &gt; cos x pada [0, 2pi) adalah (pi/4, 5pi/4). Sedangkan sin^2 x &gt; cos^2 x pada [0, 2pi) adalah (pi/4, 3pi/4) U (5pi/4, 7pi/4). Latihan: selesaikan sin x ≤ tan x pada (-pi/2, pi/2) tanpa membagi langsung dengan sin x.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk perbandingan tiga fungsi sekaligus tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan sintesis paling bersih antara Bab 9 dan Bab 10 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi sin x &gt; cos x dengan cos x menjadi tan x &gt; 1 sehingga kehilangan seluruh busur kuadran II dan III tempat cos x &lt; 0.</p>
  </details>

  <details>
  <summary><h3>E. Audit kesetaraan domain setelah substitusi identitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah audit kesetaraan domain setelah substitusi identitas dalam kerangka Pertidaksamaan Campuran Dua Fungsi dan Identitas Pengurang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah penerapan identitas trigonometri memperluas atau mempersempit domain efektif pertidaksamaan awal.</p>

  <h4>Poin bahasan</h4>
  <p>Bahaya mengganti tan x * cos x dengan sin x tanpa mencatat syarat cos x ≠ 0; mengganti sin 2x / sin x dengan 2 cos x tanpa mencatat sin x ≠ 0; prosedur mencatat kendala domain sejak baris pertama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D_awal ≠ D_setelah jika identitas menghapus penyebut atau faktor 0/0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar seluruh titik terlarang pada ekspresi awal sebelum manipulasi. 2. Lakukan penyederhanaan dengan membawa daftar larangan tersebut. 3. Kecualikan titik terlarang dari himpunan solusi akhir (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan x * cos x &gt; 0 pada [0, 2pi) disederhanakan menjadi sin x &gt; 0 dengan syarat cos x ≠ 0, sehingga x = pi/2 wajib dibuang: solusinya (0, pi/2) U (pi/2, pi). Latihan: temukan titik yang wajib dibuang dari (1 - cos^2 x)/sin x ≥ 1/2 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya audit domain akibat substitusi identitas trigonometri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke Bab 11 (Pertidaksamaan Rasional) dan Bab 19 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima x = pi/2 sebagai solusi tan x * cos x &gt; 0 karena bentuk sederhananya sin(pi/2) = 1 &gt; 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pertidaksamaan Rasional Trigonometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan metode tabel tanda pada hasil bagi P(x)/Q(x) ? 0 yang memuat fungsi trigonometri di pembilang dan penyebut. Aturan utama ialah larangan perkalian silang dengan penyebut bertanda berubah dan pengecualian ketat seluruh akar Q(x).</p>

  <details>
  <summary><h3>A. Penentuan titik nol pembilang dan penyebut</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penentuan titik nol pembilang dan penyebut dalam kerangka Pertidaksamaan Rasional Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan seluruh titik kritis (akar pembilang dan akar penyebut) pada satu periode sebelum membangun partisi.</p>

  <h4>Poin bahasan</h4>
  <p>Pemindahan seluruh suku ke satu ruas menjadi P(x)/Q(x) ? 0; penentuan titik nol P(x) = 0 (calon titik tertutup bila ≤ atau ≥) dan titik nol Q(x) = 0 (selalu terbuka); identifikasi diskontinuitas internal pada P atau Q.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>R(x) = P(x)/Q(x); himpunan kritis K = {x | P(x) = 0} U {x | Q(x) = 0} U Sing(P) U Sing(Q).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk satu pecahan tunggal P(x)/Q(x) ? 0 dengan menyamakan penyebut. 2. Selesaikan P(x) = 0 dan Q(x) = 0 pada domain D. 3. Tandai setiap titik dengan simbol 'o' (terbuka) atau '●' (tertutup). 4. Urutkan seluruh titik kritis dari terkecil ke terbesar (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (2sin x - 1)/(cos x) ≥ 0 pada [0, 2pi). Nol pembilang: pi/6, 5pi/6 (tertutup). Nol penyebut: pi/2, 3pi/2 (terbuka). Titik kritis terurut: pi/6 (●), pi/2 (o), 5pi/6 (●), 3pi/2 (o). Latihan: daftarkan titik kritis dan statusnya untuk (tan x - 1)/(2cos x + 1) ≤ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum membahas rasional dengan nilai mutlak atau akar (lihat Bab 12 dan 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin titik kritis Bab 1 ke bentuk pecahan (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penyebut dengan cara mengalikan silang Q(x) ke ruas kanan lalu menghilangkannya.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi tabel tanda rasional satu periode</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah konstruksi tabel tanda rasional satu periode dalam kerangka Pertidaksamaan Rasional Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tanda akhir P(x)/Q(x) pada setiap subinterval menggunakan tabel tanda faktor demi faktor.</p>

  <h4>Poin bahasan</h4>
  <p>Baris terpisah untuk setiap faktor pembilang dan penyebut; penentuan tanda (+ atau -) di tiap kolom subinterval; aturan perkalian tanda genap negatif menjadi positif dan ganjil negatif menjadi negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sgn(P(x)/Q(x)) = sgn(P(x)) * sgn(Q(x)) pada setiap subinterval di mana Q(x) ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat kolom untuk setiap subinterval di antara titik kritis berurutan. 2. Isi tanda tiap faktor (sebaiknya dengan menguji nilai atau memakai pengetahuan kuadran). 3. Kalikan seluruh tanda secara vertikal untuk memperoleh tanda R(x). 4. Pilih kolom sesuai tanda soal (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan (2sin x - 1)/(cos x) ≥ 0 pada [0, 2pi): [0, pi/6): (-)/(+) = (-); (pi/6, pi/2): (+)/(+) = (+); (pi/2, 5pi/6): (+)/(-) = (-); (5pi/6, 3pi/2): (-)/(-) = (+); (3pi/2, 2pi): (-)/(+) = (-). Solusi akhir: [pi/6, pi/2) U [5pi/6, 3pi/2). Latihan: susun tabel tanda untuk (sin x)/(1 - 2cos x) &lt; 0 di [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pada satu periode dasar; perluasan periodik mengikuti Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Metode sentral untuk seluruh variasi Bab 11 (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan titik x = 0 ke dalam evaluasi kolom pertama [0, pi/6) ketika domain berupa [0, 2pi).</p>
  </details>

  <details>
  <summary><h3>C. Pengecualian ketat akar penyebut pada tanda ≤ dan ≥</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengecualian ketat akar penyebut pada tanda ≤ dan ≥ dalam kerangka Pertidaksamaan Rasional Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada satu pun akar penyebut atau titik asimtot yang ikut tertutup pada solusi pertidaksamaan tak ketat.</p>

  <h4>Poin bahasan</h4>
  <p>Alasan mengapa Q(x) = 0 menyebabkan pecahan tak terdefinisi meskipun tanda berupa ≤ atau ≥; penanganan akar yang sama di pembilang dan penyebut (faktor lubang 0/0 tetap harus dikecualikan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika P(x_0) = 0 dan Q(x_0) = 0, maka x_0 tetap bukan anggota himpunan solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek irisan himpunan nol pembilang dan penyebut. 2. Setiap titik yang ada di nol penyebut wajib diberi kurung biasa, bahkan bila terhapus secara aljabar. 3. Periksa kembali seluruh kurung siku pada jawaban akhir terhadap syarat Q(x) ≠ 0 (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (sin x * cos x)/(sin x) ≥ 0 ekuivalen dengan cos x ≥ 0 dan sin x ≠ 0. Pada [0, 2pi), solusinya (0, pi/2] U [3pi/2, 2pi) — titik x = 0 dibuang karena membuat penyebut 0! Latihan: selesaikan (1 - cos^2 x)/(sin x) ≤ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas limit pecahan 0/0.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam audit domain Subbab 10.E pada konteks pecahan (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret sin x dari pembilang dan penyebut lalu menyertakan x = 0 dan x = pi ke dalam jawaban.</p>
  </details>

  <details>
  <summary><h3>D. Faktor berulang genap dan efek tidak berganti tanda</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah faktor berulang genap dan efek tidak berganti tanda dalam kerangka Pertidaksamaan Rasional Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani faktor berkuadrat seperti sin^2 x atau (cos x - 1/2)^2 di pembilang maupun penyebut yang tidak mengubah tanda di sekitar akarnya.</p>

  <h4>Poin bahasan</h4>
  <p>Perilaku tanda (+, +) atau (-, -) di kedua sisi akar berordo genap; kasus khusus titik tunggal terisolasi yang memenuhi ≥ atau ≤ ketika pembilang kuadrat bernilai 0 di tengah daerah negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x)^2 ≥ 0, tanda selalu non-negatif; titik f(x_0) = 0 tetap wajib diperiksa secara individual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap faktor berpangkat genap. 2. Di pembilang: periksa apakah titik nolnya menambah titik tunggal pada ≥ atau ≤, atau justru melubangi interval pada &gt; atau &lt;. 3. Di penyebut: titik nolnya selalu melubangi interval (kurung biasa). 4. Jangan mengasumsikan tanda selalu berganti selang-seling (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (sin^2 x)*(cos x) ≥ 0 pada [0, 2pi): cos x ≥ 0 memberi [0, pi/2] U [3pi/2, 2pi), ditambah titik nol sin^2 x = 0 yaitu x = pi! Solusi lengkap: [0, pi/2] U {pi} U [3pi/2, 2pi). Latihan: selesaikan (2cos x - 1)^2 / sin x &lt; 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya faktor multiplicity genap/ganjil pada pecahan trigonometri elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah jebakan tanda selang-seling otomatis pada tabel tanda (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan titik terisolasi {pi} pada (sin^2 x)(cos x) ≥ 0 karena mengira daerah sekitar pi semuanya negatif.</p>
  </details>

  <details>
  <summary><h3>E. Penyederhanaan bentuk pecahan non-nol RHS</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penyederhanaan bentuk pecahan non-nol rhs dalam kerangka Pertidaksamaan Rasional Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pertidaksamaan pecahan dengan konstanta tak nol di ruas kanan seperti (sin x + 1)/(sin x - 1) ≤ 2 tanpa perkalian silang.</p>

  <h4>Poin bahasan</h4>
  <p>Pindah ruas kanan ke kiri: P(x)/Q(x) - c ≤ 0 menjadi (P(x) - c*Q(x))/Q(x) ≤ 0; kasus khusus penyebut definit positif (seperti 2 + sin x &gt; 0 atau 1 + cos^2 x &gt; 0) yang justru aman untuk dikalikan silang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(x)/Q(x) ≤ c ⇔ (P(x) - c*Q(x))/Q(x) ≤ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah Q(x) definit positif (mis. 2 + sin x ≥ 1 &gt; 0 selalu) atau definit negatif. 2. Jika tanda Q(x) berubah, wajib pindahkan c ke kiri dan samakan penyebut. 3. Jika Q(x) selalu positif, pengalian silang sah dan menghemat langkah (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 - cos x)/(2 + cos x) ≥ 1/2. Karena 2 + cos x ≥ 1 &gt; 0 selalu, kalikan silang: 2 - 2cos x ≥ 2 + cos x ⇔ -3cos x ≥ 0 ⇔ cos x ≤ 0 ⇒ [pi/2, 3pi/2] pada [0, 2pi). Bandingkan dengan (1 + sin x)/(sin x) ≥ 2 yang penyebutnya berubah tanda sehingga wajib menjadi (1 - sin x)/sin x ≥ 0 ⇒ (0, pi) pada [0, 2pi). Latihan: selesaikan (2cos x)/(2cos x - 1) &gt; 1 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi rasional multi-variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum beralih ke nilai mutlak di Bab 12 (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan silang (1 + sin x)/sin x ≥ 2 dengan sin x sehingga memperoleh interval salah di kuadran III dan IV.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pertidaksamaan Nilai Mutlak Trigonometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas berbagai pola nilai mutlak pada fungsi trigonometri, mulai dari |f(x)| &lt; a dan |f(x)| &gt; a, pertidaksamaan ganda a &lt; |f(x)| &lt; b, hingga bentuk |f(x)| &lt; g(x) yang menuntut pengecekan tanda ruas kanan.</p>

  <details>
  <summary><h3>A. Pertidaksamaan |sin x| &lt; a dan |sin x| &gt; a</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan |sin x| &lt; a dan |sin x| &gt; a dalam kerangka Pertidaksamaan Nilai Mutlak Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan nilai mutlak sinus melalui penguraian menjadi pertidaksamaan ganda atau dua cabang.</p>

  <h4>Poin bahasan</h4>
  <p>Kasus a ≤ 0 (|sin x| &lt; a kosong; |sin x| &gt; a semua kecuali sin x = 0 bila a = 0); kasus 0 &lt; a &lt; 1 (|sin x| &lt; a ⇔ -a &lt; sin x &lt; a); simetri keempat kuadran yang memendekkan periode efektif menjadi pi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>|sin x| &lt; a ⇔ -a &lt; sin x &lt; a; |sin x| &gt; a ⇔ sin x &gt; a atau sin x &lt; -a (a &gt; 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda a terlebih dahulu (a &lt; 0, a = 0, 0 &lt; a &lt; 1, a ≥ 1). 2. Untuk 0 &lt; a &lt; 1, uraikan sesuai aturan nilai mutlak. 3. Manfaatkan simetri periode pi karena |-sin x| = |sin x|. 4. Verifikasi titik x = 0 dan x = pi (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |sin x| ≤ 1/2 pada [0, 2pi) ⇔ -1/2 ≤ sin x ≤ 1/2, memberi [0, pi/6] U [5pi/6, 7pi/6] U [11pi/6, 2pi). Pada R, cukup ditulis U_{k in Z} [-pi/6 + k*pi, pi/6 + k*pi]. Latihan: selesaikan |sin x| &gt; sqrt(3)/2 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup pergeseran vertikal seperti |sin x - 1/2| &lt; 1/4 (lihat Subbab 12.F).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3 dengan simetri nilai mutlak (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa |sin x| ≥ -1 selalu benar di seluruh R, atau menganggap |sin x| &gt; 0 berlaku di x = 0.</p>
  </details>

  <details>
  <summary><h3>B. Pertidaksamaan |cos x| ≤ a dan |cos x| ≥ a</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan |cos x| ≤ a dan |cos x| ≥ a dalam kerangka Pertidaksamaan Nilai Mutlak Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan interval solusi nilai mutlak kosinus menggunakan simetri sumbu x dan sumbu y.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan |cos x| ≤ a dengan busur di sekitar pi/2 dan 3pi/2; hubungan |cos x| ≥ a dengan busur di sekitar 0 dan pi; periode efektif pi untuk semua |cos x|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; a &lt; 1 dan beta = arccos(a): |cos x| ≤ a pada [0, pi] adalah [beta, pi - beta].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek posisi a terhadap 0 dan 1. 2. Hitung beta = arccos(a) in (0, pi/2). 3. Tentukan solusi pada [0, pi] lalu ulangi dengan pergeseran +pi untuk [pi, 2pi). 4. Pastikan kurung sesuai tanda ketat atau tak ketat (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |cos x| &lt; sqrt(2)/2 pada [0, 2pi) memberi (pi/4, 3pi/4) U (5pi/4, 7pi/4). Latihan: selesaikan |cos x| ≥ 1/2 pada [-pi, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya argumen tunggal x.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Subbab 12.A dan melengkapi Subbab 6.D (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis periode umum |cos x| ≥ a sebagai + 2k*pi sehingga hanya menangkap separuh solusi di [0, 2pi).</p>
  </details>

  <details>
  <summary><h3>C. Pertidaksamaan |tan x| &gt; a dan |tan x| ≤ a dengan batas asimtot</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan |tan x| &gt; a dan |tan x| ≤ a dengan batas asimtot dalam kerangka Pertidaksamaan Nilai Mutlak Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan nilai mutlak tangen sambil tetap menjaga keterbukaan titik asimtot x = pi/2 + k*pi.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk a ≥ 0: |tan x| ≤ a ⇔ -a ≤ tan x ≤ a, selalu terpotong di pi/2; |tan x| &gt; a ⇔ tan x &gt; a atau tan x &lt; -a, selalu terpecah oleh asimtot di tengahnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a &gt; 0, alpha = arctan(a) in (0, pi/2): |tan x| ≤ a pada (-pi/2, pi/2) adalah [-alpha, alpha]; |tan x| &gt; a adalah (-pi/2, -alpha) U (alpha, pi/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek a &lt; 0 (untuk ≤ kosong; untuk &gt; seluruh Dom(tan)). 2. Hitung alpha = arctan(a). 3. Untuk |tan x| ≤ a, susun cabang [-alpha + k*pi, alpha + k*pi]. 4. Untuk |tan x| &gt; a, susun (alpha + k*pi, pi - alpha + k*pi) tanpa menyertakan titik pi/2 + k*pi (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |tan x| &gt; 1 pada [0, pi) memberi (pi/4, pi/2) U (pi/2, 3pi/4). Latihan: selesaikan |tan x| ≤ sqrt(3)/3 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas |tan(x) + c| &gt; a dengan pergeseran non-nol.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 5 dengan aturan nilai mutlak (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi |tan x| &gt; 1 pada [0, pi) sebagai (pi/4, 3pi/4) sehingga titik asimtot x = pi/2 masuk ke dalam himpunan solusi.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk |f(x)| &lt; g(x) dan |f(x)| &gt; g(x)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah bentuk |f(x)| &lt; g(x) dan |f(x)| &gt; g(x) dalam kerangka Pertidaksamaan Nilai Mutlak Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan nilai mutlak yang ruas kanannya berupa fungsi trigonometri atau ekspresi bervariabel g(x).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan baku: |f(x)| &lt; g(x) ⇔ -g(x) &lt; f(x) &lt; g(x) (otomatis menuntut g(x) &gt; 0); |f(x)| &gt; g(x) ⇔ f(x) &gt; g(x) atau f(x) &lt; -g(x) (berlaku juga saat g(x) &lt; 0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>|f(x)| &lt; g(x) ⇔ (f(x) &lt; g(x)) irisan (f(x) &gt; -g(x)); |f(x)| &gt; g(x) ⇔ (f(x) &gt; g(x)) U (f(x) &lt; -g(x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk tanda &lt; atau ≤, pastikan syarat g(x) &gt; 0 (atau ≥ 0) terpenuhi lalu selesaikan sistem f &lt; g dan f &gt; -g. 2. Untuk tanda &gt; atau ≥, gabungkan solusi f &gt; g dengan f &lt; -g tanpa syarat g ≥ 0. 3. Verifikasi titik saat g(x) = 0 (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |sin x| &lt; cos x pada [0, 2pi). Wajib cos x &gt; 0 (KI dan KIV). Pada KI: sin x &lt; cos x ⇒ (0, pi/4); pada KIV: -sin x &lt; cos x ⇒ sin x + cos x &gt; 0 ⇒ (7pi/4, 2pi), serta x = 0 memberi 0 &lt; 1 (benar). Jadi solusi [0, pi/4) U (7pi/4, 2pi). Latihan: selesaikan |cos x| &gt; sin x pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bentuk dua nilai mutlak |f(x)| &lt; |g(x)| selain lewat pengkuadratan.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih ketelitian irisan vs gabungan sebelum Bab 14 (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat cos x &gt; 0 pada |sin x| &lt; cos x atau mengabaikan daerah negatif cos x saat menyelesaikan |sin x| &gt; cos x.</p>
  </details>

  <details>
  <summary><h3>E. Pertidaksamaan ganda a &lt; |f(x)| &lt; b</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan ganda a &lt; |f(x)| &lt; b dalam kerangka Pertidaksamaan Nilai Mutlak Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan nilai mutlak dua sisi berbentuk pita 0 ≤ a &lt; |f(x)| &lt; b.</p>

  <h4>Poin bahasan</h4>
  <p>Pemecahan menjadi dua pertidaksamaan yang diiriskan: |f(x)| &gt; a dan |f(x)| &lt; b; interpretasi geometris sebagai dua pita horizontal/vertikal simetris pada lingkaran satuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a &lt; |f(x)| &lt; b ⇔ (a &lt; f(x) &lt; b) U (-b &lt; f(x) &lt; -a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan a &lt; b dan b &gt; 0 (jika tidak, solusi kosong). 2. Bentuk dua pita positif (a, b) dan negatif (-b, -a). 3. Iris dengan rentang fungsi f. 4. Baca seluruh busur sudut terurut dari kiri ke kanan (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/2 ≤ |sin x| &lt; sqrt(3)/2 pada [0, 2pi) terdiri dari pita [1/2, sqrt(3)/2) dan (-sqrt(3)/2, -1/2], menghasilkan empat busur: [pi/6, pi/3) U (2pi/3, 5pi/6] U [7pi/6, 4pi/3) U (5pi/3, 11pi/6]. Latihan: selesaikan 0 &lt; |cos x| ≤ 1/2 pada [0, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya satu fungsi f(x) di dalam tanda mutlak.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Subbab 12.A–12.B pada pita ganda (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis satu busur di atas dan lupa menyertakan dua busur simetris di bawah sumbu x.</p>
  </details>

  <details>
  <summary><h3>F. Nilai mutlak dengan pergeseran konstanta |f(x) - c| &lt; d</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah nilai mutlak dengan pergeseran konstanta |f(x) - c| &lt; d dalam kerangka Pertidaksamaan Nilai Mutlak Trigonometri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan nilai mutlak bergeser |f(x) - c| &lt; d dengan mengubahnya ke rentang c - d &lt; f(x) &lt; c + d.</p>

  <h4>Poin bahasan</h4>
  <p>Pola jarak pada garis bilangan antara nilai fungsi f(x) dan titik pusat c sejauh kurang atau lebih dari d; pemotongan rentang oleh batas [-1, 1] untuk sinus dan kosinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>|f(x) - c| &lt; d ⇔ c - d &lt; f(x) &lt; c + d (untuk d &gt; 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda d (jika d &lt; 0, &lt; kosong dan &gt; seluruh D_eff). 2. Uraikan menjadi c - d &lt; f(x) &lt; c + d. 3. Iris dengan [-1, 1] jika f berupa sin atau cos. 4. Selesaikan sebagai pertidaksamaan pita pada Bab 3 atau Bab 4 (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |sin x - 1/2| ≤ 1/2 pada [0, 2pi) ⇔ 0 ≤ sin x ≤ 1, sehingga solusinya [0, pi]. Sedangkan |cos x + 1/2| &gt; 1/2 pada [0, 2pi) ⇔ cos x &gt; 0 atau cos x &lt; -1 (kosong), sehingga solusinya [0, pi/2) U (3pi/2, 2pi). Latihan: selesaikan |sin x - 1/4| &lt; 3/4 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi nilai mutlak bersarang ||sin x| - 1/2| &gt; c kecuali sebagai latihan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi alat praktis untuk batas toleransi Bab 18 (Axler, 2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung batas |cos x + 1/2| &gt; 1/2 hanya untuk bagian positif cos x &gt; 0 tanpa memeriksa bagian negatif cos x &lt; -1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pertidaksamaan Trigonometri dengan Bentuk Akar dan Pangkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan ketelitian domain pada pertidaksamaan irasional sqrt(f(x)) ? g(x) serta perbedaan sifat monotonitas pangkat ganjil dan pangkat genap fungsi trigonometri.</p>

  <details>
  <summary><h3>A. Syarat domain dalam tanda akar f(x) ≥ 0</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah syarat domain dalam tanda akar f(x) ≥ 0 dalam kerangka Pertidaksamaan Trigonometri dengan Bentuk Akar dan Pangkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan domain definisi riil bagi ekspresi sqrt(f(x)) sebelum melakukan manipulasi aljabar apa pun.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat mutlak radicand f(x) ≥ 0; contoh sqrt(sin x) yang membatasi domain ke [0, pi] per periode; contoh sqrt(cos x - 1/2) yang membatasi ke [-pi/3, pi/3] per periode.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dom(sqrt(f(x))) = {x in D | f(x) ≥ 0}; nilai akar utama selalu tak negatif: sqrt(f(x)) ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua bentuk akar genap di dalam pertidaksamaan. 2. Selesaikan syarat f(x) ≥ 0 sebagai sistem awal. 3. Simpan himpunan D_akar ini untuk mengiris setiap hasil penyelesaian akhir (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sqrt(2sin x - 1) ≤ 1 pada [0, 2pi), syarat domainnya 2sin x - 1 ≥ 0 ⇔ sin x ≥ 1/2, yaitu [pi/6, 5pi/6]. Latihan: tentukan domain riil D_akar dari sqrt(tan x - 1) pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Akar pangkat ganjil seperti cbrt(sin x) tidak membatasi tanda radicand; disinggung singkat di Subbab 13.D.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak untuk Subbab 13.B, 13.C, dan 13.E (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengkuadratkan sqrt(2sin x - 1) ≤ 1 menjadi 2sin x - 1 ≤ 1 sehingga memperoleh seluruh [0, 2pi) dan mengabaikan syarat 2sin x - 1 ≥ 0.</p>
  </details>

  <details>
  <summary><h3>B. Kasus sqrt(f(x)) &gt; g(x) dengan pemisahan dua kasus</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus sqrt(f(x)) &gt; g(x) dengan pemisahan dua kasus dalam kerangka Pertidaksamaan Trigonometri dengan Bentuk Akar dan Pangkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan akar lebih besar daripada fungsi g(x) melalui gabungan dua kasus yang saling lepas.</p>

  <h4>Poin bahasan</h4>
  <p>Kasus 1: g(x) &lt; 0 (selalu terpenuhi asalkan f(x) ≥ 0 karena akar tak negatif); Kasus 2: g(x) ≥ 0 (kedua ruas tak negatif sehingga aman dikuadratkan menjadi f(x) &gt; [g(x)]^2); hasil akhir adalah Kasus 1 U Kasus 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sqrt(f) &gt; g ⇔ [f ≥ 0 dan g &lt; 0] U [g ≥ 0 dan f &gt; g^2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan syarat Kasus 1: f(x) ≥ 0 irisan g(x) &lt; 0. 2. Tuliskan syarat Kasus 2: g(x) ≥ 0 irisan f(x) &gt; [g(x)]^2 (syarat f ≥ 0 otomatis terpenuhi di sini). 3. Selesaikan masing-masing sistem. 4. Ambil gabungan kedua kasus (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sqrt(sin x) &gt; cos x pada [0, 2pi). Kasus 1: sin x ≥ 0 dan cos x &lt; 0 ⇒ (pi/2, pi]. Kasus 2: cos x ≥ 0 dan sin x &gt; cos^2 x = 1 - sin^2 x ⇒ sin^2 x + sin x - 1 &gt; 0 dengan cos x ≥ 0 ⇒ (arcsin((sqrt(5)-1)/2), pi/2]. Gabungan: (arcsin((sqrt(5)-1)/2), pi]. Latihan: selesaikan sqrt(2cos x) &gt; 1 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jumlah dua akar sqrt(f) + sqrt(g) &gt; c.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus kuadratik Bab 8.E dan sistem irisan Bab 14 (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkuadratkan kedua ruas saat g(x) &lt; 0 sehingga membuang seluruh daerah (pi/2, pi] yang sebenarnya memenuhi sqrt(sin x) ≥ 0 &gt; cos x.</p>
  </details>

  <details>
  <summary><h3>C. Kasus sqrt(f(x)) &lt; g(x) dengan syarat tiga serangkai</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus sqrt(f(x)) &lt; g(x) dengan syarat tiga serangkai dalam kerangka Pertidaksamaan Trigonometri dengan Bentuk Akar dan Pangkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pertidaksamaan akar lebih kecil daripada fungsi g(x) sebagai irisan tiga syarat simultan.</p>

  <h4>Poin bahasan</h4>
  <p>Karena sqrt(f(x)) ≥ 0, wajib g(x) &gt; 0 (atau ≥ 0 jika ≤); syarat domain f(x) ≥ 0; syarat kuadrat f(x) &lt; [g(x)]^2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sqrt(f) &lt; g ⇔ f ≥ 0 irisan g &gt; 0 irisan f &lt; g^2; untuk ≤, syaratnya f ≥ 0 irisan g ≥ 0 irisan f ≤ g^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ketiga syarat secara eksplisit. 2. Selesaikan masing-masing pada domain D. 3. Ambil irisan ketiganya. 4. Periksa titik ujung di mana f(x) = 0 atau g(x) = 0 (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sqrt(cos x) &lt; sin x pada [0, 2pi). Syarat: cos x ≥ 0 (KI, KIV), sin x &gt; 0 (KI, KII) → irisan awal KI (0, pi/2]. Syarat kuadrat: cos x &lt; sin^2 x = 1 - cos^2 x ⇔ cos^2 x + cos x - 1 &lt; 0 ⇒ cos x &lt; (sqrt(5)-1)/2. Solusi akhir: (arccos((sqrt(5)-1)/2), pi/2]. Latihan: selesaikan sqrt(1 - sin x) ≤ cos x pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya satu bentuk akar di ruas kiri.</p>

  <h4>Keterkaitan</h4>
  <p>Pasangan langsung Subbab 13.B (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan syarat g(x) &gt; 0 sehingga membiarkan daerah dengan g(x) &lt; 0 masuk setelah dikuadratkan.</p>
  </details>

  <details>
  <summary><h3>D. Pangkat ganjil vs pangkat genap fungsi trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pangkat ganjil vs pangkat genap fungsi trigonometri dalam kerangka Pertidaksamaan Trigonometri dengan Bentuk Akar dan Pangkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perilaku tanda dan pemetaan interval pada pertidaksamaan sin^n x, cos^n x, dan tan^n x untuk n ganjil vs n genap.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk n ganjil, x → x^n naik ketat pada R sehingga f(x)^n &gt; a ⇔ f(x) &gt; a^{1/n}; untuk n genap, f(x)^n &gt; a ⇔ |f(x)| &gt; a^{1/n} (saat a &gt; 0); kasus c = 0 untuk keduanya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n ganjil: f^n &gt; a ⇔ f &gt; a^{1/n}; n genap (a &gt; 0): f^n &gt; a ⇔ |f| &gt; a^{1/n}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa paritas pangkat n. 2. Jika n ganjil, langsung ambil akar pangkat n (mempertahankan tanda negatif). 3. Jika n genap, periksa tanda a; bila a &gt; 0 ubah ke nilai mutlak |f(x)| lalu selesaikan via Bab 12 (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin^3 x ≤ -1/8 pada [0, 2pi) ⇔ sin x ≤ -1/2 ⇒ [7pi/6, 11pi/6]. Bandingkan dengan cos^4 x ≥ 1/16 ⇔ |cos x| ≥ 1/2 ⇒ [0, pi/3] U [2pi/3, 4pi/3] U [5pi/3, 2pi). Latihan: selesaikan tan^3 x &gt; -sqrt(3)^3 pada (-pi/2, pi/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan derajat tinggi campuran seperti sin^4 x + cos^4 x &gt; a (diringkas sebagai latihan pengayaan Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan sifat pangkat dengan nilai mutlak Bab 12 (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrak akar genap sin^2 x &gt; 1/4 menjadi sin x &gt; 1/2 saja dan melupakan cabang sin x &lt; -1/2.</p>
  </details>

  <details>
  <summary><h3>E. Penyaringan akar semu dan verifikasi substitusional</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penyaringan akar semu dan verifikasi substitusional dalam kerangka Pertidaksamaan Trigonometri dengan Bentuk Akar dan Pangkat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan protokol pemeriksaan akhir untuk mendeteksi dan membuang interval semu yang muncul akibat pengkuadratan.</p>

  <h4>Poin bahasan</h4>
  <p>Penyebab munculnya interval semu (tanda berlawanan sebelum dikuadratkan); uji titik representatif pada pertidaksamaan awal sebelum pengkuadratan; pengecekan ulang titik batas domain akar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Implikasi satu arah A ⇒ B tidak menjamin B ⇒ A; setiap x in S_kandidat wajib diuji pada pernyataan asli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan S_kandidat dengan D_akar dan syarat tanda g(x). 2. Pilih satu titik uji interior di tiap komponen interval. 3. Evaluasi LHS dan RHS asli (termasuk tanda akar positif). 4. Buang setiap komponen yang gagal uji (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menyelesaikan sqrt(sin x) = -1/2 (atau ≤ -1/2), pengkuadratan memberi sin x ≤ 1/4 yang tampak valid, namun substitusi balik x = 0 memberi sqrt(0) = 0 &gt; -1/2 (gagal). Solusi sebenarnya {}. Latihan: periksa klaim solusi [0, pi] untuk sqrt(cos x) ≥ sin x pada [0, 2pi) dan buang bagian yang tidak valid.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya verifikasi akar semu akibat operasi pengkuadratan dan akar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok teknik aljabar (Bab 7–13) sebelum memasuki sistem pertidaksamaan di Bab 14 (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik uji ke persamaan hasil kuadrat f(x) &lt; g(x)^2 alih-alih ke pertidaksamaan irasional aslinya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Sistem Pertidaksamaan Trigonometri Satu Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas penyelesaian simultan dua atau lebih pertidaksamaan trigonometri dalam satu variabel x melalui irisan himpunan interval, penentuan periode persekutuan, serta deteksi himpunan kosong maupun titik terisolasi.</p>

  <details>
  <summary><h3>A. Irisan dua interval pada satu periode [0, 2pi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah irisan dua interval pada satu periode [0, 2pi) dalam kerangka Sistem Pertidaksamaan Trigonometri Satu Variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan himpunan solusi sistem dua pertidaksamaan trigonometri pada [0, 2pi) melalui operasi irisan interval.</p>

  <h4>Poin bahasan</h4>
  <p>Penyelesaian terpisah S_1 dan S_2; penyusunan kedua himpunan pada dua garis bilangan sejajar dengan skala identik; pengambilan daerah tumpang tindih; aturan kurung ujung irisan (terbuka mengalahkan tertutup).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S = S_1 irisan S_2; (a, b) irisan [a, b] = (a, b); [a, c] irisan [c, b] = {c}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan pertidaksamaan pertama untuk mendapat S_1 di [0, 2pi). 2. Selesaikan pertidaksamaan kedua untuk mendapat S_2 di [0, 2pi). 3. Sejajarkan semua titik batas dari S_1 dan S_2. 4. Ambil irisan tiap pasangan komponen interval dan terapkan aturan kurung terketat (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x ≥ 1/2 dan cos x &lt; 0 pada [0, 2pi). S_1 = [pi/6, 5pi/6], S_2 = (pi/2, 3pi/2). Irisannya (pi/2, 5pi/6]. Latihan: cari irisan dari sin x &gt; 0 dan cos x ≥ -1/2 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sistem satu variabel; sistem dua variabel x dan y tidak dibahas dalam buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan seluruh teknik Bab 3–13 sebagai penghasil himpunan S_1 dan S_2 (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil gabungan U (atau) alih-alih irisan (dan) ketika diminta menyelesaikan sistem pertidaksamaan.</p>
  </details>

  <details>
  <summary><h3>B. Sistem dengan periode berbeda (pi dan 2pi)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah sistem dengan periode berbeda (pi dan 2pi) dalam kerangka Sistem Pertidaksamaan Trigonometri Satu Variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan periode bersama terkecil (KPK periode) untuk sistem yang memuat fungsi berperiode pi, 2pi, atau 2pi/n.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus periode gabungan T_sistem = KPK(T_1, T_2) untuk rasio periode rasional; pencacahan seluruh cabang fungsi berperiode lebih pendek di dalam satu T_sistem; perluasan solusi umum memakai indeks k in Z.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika T_1 = p/q * pi dan T_2 = r/s * pi, maka T_sistem = KPK(p, r) / FPB(q, s) * pi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung periode masing-masing pertidaksamaan T_1 dan T_2. 2. Tentukan periode bersama T_sistem = KPK(T_1, T_2). 3. Tulis seluruh cabang S_1 dan S_2 pada [0, T_sistem). 4. Lakukan irisan lalu tambahkan + k*T_sistem (k in Z) (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan x ≥ 1 (periode pi) dan cos x &gt; 0 (periode 2pi) memiliki T_sistem = 2pi. Pada [0, 2pi): S_1 = [pi/4, pi/2) U [5pi/4, 3pi/2), S_2 = [0, pi/2) U (3pi/2, 2pi). Irisannya [pi/4, pi/2). Solusi umum: [pi/4 + 2k*pi, pi/2 + 2k*pi). Latihan: selesaikan sistem sin(2x) &gt; 0 dan cos x ≤ 0 pada R.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rasio periode rasional; rasio irasional (mis. sin x dan sin(sqrt(2) x)) tidak bersifat periodik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan Subbab 5.D dan 7.B ke konteks sistem simultan (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengiris tan x ≥ 1 pada [0, pi) saja dengan cos x &gt; 0 pada [0, pi) sehingga keliru menggunakan periode pi untuk solusi umum sistem.</p>
  </details>

  <details>
  <summary><h3>C. Visualisasi busur bertumpuk pada lingkaran satuan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah visualisasi busur bertumpuk pada lingkaran satuan dalam kerangka Sistem Pertidaksamaan Trigonometri Satu Variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecahkan sistem pertidaksamaan secara cepat dan minim galat dengan menumpuk arsir busur pada satu lingkaran satuan.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan dua gaya arsir atau radius lingkaran konsentris (lingkaran dalam untuk S_1, lingkaran luar untuk S_2); pembacaan langsung segmen yang memiliki dua arsir sekaligus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Busur S_1 pada radius r_1 dan busur S_2 pada radius r_2; solusi adalah sektor sudut yang terarsir di kedua cincin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar lingkaran satuan dengan dua cincin konsentris tipis. 2. Arsir S_1 di cincin dalam dan S_2 di cincin luar. 3. Tandai semua sudut pembatas dari kedua himpunan. 4. Baca sektor sudut yang terarsir ganda dari 0 ke 2pi (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sin x &gt; -1/2, cos x &lt; sqrt(2)/2, dan tan x &gt; 0 pada [0, 2pi), cincin tan x &gt; 0 hanya menyisakan KI (0, pi/2) dan KIII (pi, 3pi/2). Pada KI, cos x &lt; sqrt(2)/2 memotong menjadi (pi/4, pi/2). Pada KIII, sin x &gt; -1/2 memotong menjadi (pi, 7pi/6). Hasil: (pi/4, pi/2) U (pi, 7pi/6). Latihan: gambar cincin konsentris untuk sin x ≤ 1/2 dan tan x ≥ -1 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya efektif untuk 2–3 syarat sederhana pada satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif visual bagi metode garis bilangan Subbab 14.A (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk arsir tanpa membedakan kurung terbuka/tertutup sehingga titik batas yang gugur ikut tertulis tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Sistem campuran dengan batas aljabar x in [p, q]</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah sistem campuran dengan batas aljabar x in [p, q] dalam kerangka Sistem Pertidaksamaan Trigonometri Satu Variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan irisan antara himpunan solusi trigonometri dan pertidaksamaan aljabar biasa dalam x seperti x^2 ≤ 4.</p>

  <h4>Poin bahasan</h4>
  <p>Konversi batas aljabar ke nilai numerik radian (mis. |x| ≤ 2 berarti [-2, 2] rad); perbandingan nilai desimal pi/6 ≈ 0.5236, pi/3 ≈ 1.0472, pi/2 ≈ 1.5708 terhadap bilangan bulat p dan q.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S_akhir = S_trig irisan S_aljabar; acuan: pi ≈ 3.1416, pi/2 ≈ 1.5708, pi/3 ≈ 1.0472, pi/4 ≈ 0.7854, pi/6 ≈ 0.5236.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan pertidaksamaan aljabar dalam x untuk mendapat interval bilangan real D_alj. 2. Hitung hampiran radian titik batas trigonometri di sekitar ujung D_alj. 3. Pilih hanya cabang trigonometri yang beririsan dengan D_alj. 4. Tulis batas campuran secara eksak (mis. [pi/6, 2]) (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x &gt; 1/2 dan x^2 &lt; 4. Dari aljabar didapat (-2, 2). Karena pi/6 ≈ 0.5236 &lt; 2 &lt; 5pi/6 ≈ 2.6180, irisannya adalah (pi/6, 2). Latihan: selesaikan cos x ≥ 0 dan 1 ≤ x ≤ 5 pada R.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan transenden campuran seperti sin x &gt; x/2 secara analitik penuh (taksiran numeriknya ada di Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kemampuan memadukan batas sudut dan batas fisis pada Bab 18 (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan 2 radian secara salah dengan pi/2 (mengira 2 &lt; pi/2 ≈ 1.5708) atau membandingkan derajat dengan radian.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan himpunan kosong dan titik tunggal terisolasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penanganan himpunan kosong dan titik tunggal terisolasi dalam kerangka Sistem Pertidaksamaan Trigonometri Satu Variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali sistem yang saling bertentangan (solusi {}) maupun yang bersinggungan di tepat satu titik batas.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh irisan dua syarat kontradiktif (mis. sin x &gt; 1/2 dan sin x &lt; 0); contoh persinggungan tepat pada sudut kuadran (mis. sin x ≥ 1 dan cos x ≤ 0 memberi {pi/2}); keharusan membedakan {x_0} dari [].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S_1 irisan S_2 = {}; [a, x_0] irisan [x_0, b] = {x_0}; (a, x_0) irisan [x_0, b] = {}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ujung-ujung berdekatan antara interval S_1 dan S_2. 2. Jika dua interval hanya bertemu di satu titik x_0, cek apakah KEDUANYA memakai kurung siku. 3. Jika keduanya tertutup, tulis {x_0}; jika salah satu terbuka, irisan di titik itu kosong (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin x ≥ sqrt(2)/2 dan cos x ≥ sqrt(2)/2 pada [0, 2pi) memberi [pi/4, 3pi/4] irisan ([0, pi/4] U [7pi/4, 2pi)) = {pi/4}. Jika salah satu tanda diubah menjadi ketat (&gt;), solusinya menjadi {}. Latihan: tentukan solusi sistem sin x ≥ 1/2, cos x ≤ -sqrt(3)/2, dan tan x ≥ -sqrt(3)/3 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pada sistem pertidaksamaan trigonometri satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum beralih ke manipulasi himpunan dan notasi umum di Bab 15 (Gelfand &amp; Saul, 2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis [pi/4, pi/4] sebagai interval atau membuang titik {pi/4} karena mengira kedua syarat tidak bertumpang tindih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Solusi Umum Periodik, Gabungan Interval, dan Notasi Himpunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan kerapian dan keekonomisan penulisan himpunan solusi akhir: menggabungkan interval yang melintasi batas 0/2pi, menyederhanakan periode efektif, dan mengonversi antar-notasi tanpa duplikasi.</p>

  <details>
  <summary><h3>A. Penggabungan interval lintas batas 0 dan 2pi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penggabungan interval lintas batas 0 dan 2pi dalam kerangka Solusi Umum Periodik, Gabungan Interval, dan Notasi Himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan dua potongan interval [0, a) U (2pi - b, 2pi) menjadi satu busur periodik utuh (-b + 2k*pi, a + 2k*pi).</p>

  <h4>Poin bahasan</h4>
  <p>Alasan mengapa batas 0 dan 2pi hanyalah potongan buatan pada lingkaran satuan; prosedur menggeser komponen kanan sebesar -2pi agar menyatu dengan komponen kiri; verifikasi titik x = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[0, a) U (2pi - b, 2pi) berulang setiap 2pi ⇔ (-b + 2k*pi, a + 2k*pi) untuk k in Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah solusi pada [0, 2pi) memuat baik [0, a) maupun (c, 2pi). 2. Geser komponen kanan sebesar -2pi menjadi (c - 2pi, 0). 3. Gabungkan dengan [0, a) menjadi satu interval tunggal (c - 2pi, a). 4. Tambahkan + 2k*pi pada kedua ujung (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos x ≥ sqrt(3)/2 pada [0, 2pi) tertulis [0, pi/6] U [11pi/6, 2pi). Geser kanan -2pi menjadi [-pi/6, 0). Gabungan dengan [0, pi/6] menghasilkan [-pi/6 + 2k*pi, pi/6 + 2k*pi] untuk k in Z. Latihan: satukan [0, pi/4) U (3pi/4, 2pi) menjadi satu interval umum per periode.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk solusi umum pada R; untuk domain terbatas [0, 2pi) tetap wajib ditulis terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan penulisan umum dari Bab 3.F dan 4.E (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser komponen kanan ke -2pi tetapi membiarkan titik x = 0 terpotong sebagai (-pi/6, 0) U (0, pi/6).</p>
  </details>

  <details>
  <summary><h3>B. Penulisan himpunan solusi umum dengan indeks k in Z</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penulisan himpunan solusi umum dengan indeks k in z dalam kerangka Solusi Umum Periodik, Gabungan Interval, dan Notasi Himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menstandarkan penggunaan kuantifier bilangan bulat k in Z dan simbol gabungan indeks untuk multi-komponen.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan antara penulisan per kalimat 'a + 2k*pi &lt; x &lt; b + 2k*pi, k in Z' dan notasi gabungan terindeks; menghindari penggunaan dua indeks berbeda kecuali komponen benar-benar tidak seperioda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S = U_{k in Z} (a_k, b_k) atau {x in R | a + k*T &lt; x &lt; b + k*T, k in Z}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi periode terkecil T dari seluruh komponen solusi. 2. Pastikan setiap batas kiri dan kanan memakai kelipatan integer dari T. 3. Cantumkan k in Z tepat satu kali dengan jelas. 4. Cek untuk k = -1, 0, 1 agar tidak ada interval yang saling bertumpuk (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(2x) &gt; 1/2 ditulis {x in R | pi/12 + k*pi &lt; x &lt; 5pi/12 + k*pi, k in Z}. Latihan: tulis ulang [0, pi/6] U [5pi/6, 7pi/6] U [11pi/6, 2pi) (solusi |sin x| ≤ 1/2 pada [0, 2pi)) menjadi satu rumus terindeks k in Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan formal teori himpunan tingkat lanjut (aksiomatik).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konvensi baku bagi seluruh kunci jawaban soal R dalam buku ini (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan + 2k*pi pada batas kiri dan + k*pi pada batas kanan sehingga lebar interval berubah setiap nilai k.</p>
  </details>

  <details>
  <summary><h3>C. Penyederhanaan periode efektif akibat simetri</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penyederhanaan periode efektif akibat simetri dalam kerangka Solusi Umum Periodik, Gabungan Interval, dan Notasi Himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi penulisan dua busur berperiode 2pi yang berjarak tepat pi menjadi satu keluarga interval berperiode pi.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan dua busur I_1 dan I_2 di [0, 2pi) berulang simetris (I_2 = I_1 + pi); manfaat penyederhanaan pada pertidaksamaan kuadrat genap (cos^2 x &gt; a), nilai mutlak (|sin x| &lt; a), dan sudut ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika S_{1 periode} = (a, b) U (a + pi, b + pi) dengan periode 2pi, maka S_R = U_{k in Z} (a + k*pi, b + k*pi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih antara ujung kiri busur kedua dan ujung kiri busur pertama, serta ujung kanan kedua dan pertama. 2. Jika keduanya sama dengan T/2 (mis. pi) dan status kurung identik, gabungkan menjadi satu keluarga berperiode T/2. 3. Periksa panjang dan status ujung untuk k = 0 dan k = 1 (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos^2 x &gt; 3/4 pada [0, 2pi) memberi [0, pi/6) U (5pi/6, 7pi/6) U (11pi/6, 2pi). Setelah digeser, ini setara dengan (-pi/6, pi/6) dan (5pi/6, 7pi/6) yang berjarak tepat pi, sehingga disederhanakan menjadi U_{k in Z} (-pi/6 + k*pi, pi/6 + k*pi). Latihan: periksa apakah solusi sin x cos x &gt; 0 pada [0, 2pi) dapat disederhanakan ke periode pi.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya bila pergeseran tepat membagi periode menjadi bagian identik; untuk busur tak simetris tetap tulis dua keluarga.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil Bab 8, 10, dan 12 ke bentuk teringkas (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan dua interval yang selisih ujung kirinya pi tetapi panjangnya berbeda menjadi satu rumus berperiode pi.</p>
  </details>

  <details>
  <summary><h3>D. Konversi antara notasi interval dan notasi pembentuk himpunan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah konversi antara notasi interval dan notasi pembentuk himpunan dalam kerangka Solusi Umum Periodik, Gabungan Interval, dan Notasi Himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan secara bolak-balik dan tanpa galat antara notasi interval [a, b], notasi pertidaksamaan ganda a ≤ x ≤ b, dan notasi pembentuk himpunan.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan padanan kurung siku dengan ≤ / ≥ dan kurung biasa dengan &lt; / &gt;; konversi gabungan U dengan kata hubung 'atau' (disjungsi); penulisan himpunan berlubang D \ {x_0}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>[a, b) ⇔ {x in R | a ≤ x &lt; b}; I_1 U I_2 ⇔ x in I_1 atau x in I_2; D \ {x_0} ⇔ x in D dan x ≠ x_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jenis ujung (terbuka/tertutup) pada notasi asal. 2. Salin ke bentuk target satu komponen demi satu komponen. 3. Gunakan kata 'atau' untuk gabungan komponen terpisah (jangan gunakan 'dan'). 4. Verifikasi keekivalenan dengan satu titik dalam, satu titik luar, dan titik ujung (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (pi/4, pi/2) U (pi/2, 3pi/4] setara dengan {x in R | pi/4 &lt; x ≤ 3pi/4, x ≠ pi/2}. Latihan: ubah {x in [0, 2pi) | x ≤ pi/3 atau x &gt; 5pi/3} ke notasi interval dan periksa batas 0 serta 2pi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi interval di ruang berdimensi lebih tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi bahasa matematis di seluruh buku (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis (pi/4, pi/2) dan (pi/2, 3pi/4) dengan kata hubung 'dan' sehingga secara logika berarti irisan (himpunan kosong).</p>
  </details>

  <details>
  <summary><h3>E. Audit ketunggalan dan keterpisahan komponen solusi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah audit ketunggalan dan keterpisahan komponen solusi dalam kerangka Solusi Umum Periodik, Gabungan Interval, dan Notasi Himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan himpunan solusi akhir ditulis dalam bentuk kanonik: saling lepas, berurutan naik, dan tanpa interval kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Pengurutan naik dari kiri ke kanan; penggabungan dua komponen yang bersambung [a, c) U [c, b] menjadi [a, b]; pembuangan interval kosong seperti (a, a) atau [b, a] dengan b &gt; a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kanonik S = U_{i=1}^m I_i dengan sup(I_i) ≤ inf(I_{i+1}) dan tidak dapat digabung lagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh interval berdasarkan batas kiri. 2. Jika ujung kanan I_i sama dengan ujung kiri I_{i+1} dan minimal satu tertutup, gabungkan menjadi satu interval. 3. Buang interval degenerasi (a, a) dan periksa apakah [a, a] seharusnya ditulis {a}. 4. Pastikan tidak ada tumpang tindih (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [0, pi/2) U [pi/2, pi] disederhanakan menjadi [0, pi]; (0, pi/2) U (pi/2, pi) tidak dapat digabung karena pi/2 terbuka di keduanya. Latihan: audit dan rapikan bentuk [pi/3, 2pi/3) U [pi/2, pi] U {pi} U (pi, pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya audit bentuk penulisan himpunan solusi satu dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pemeriksaan sebelum masuk ke metode grafik Bab 16 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan [pi/6, pi/2) U [pi/2, 5pi/6] tertulis terpisah padahal fungsi kontinu dan terdefinisi di x = pi/2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Metode Grafik dan Penaksiran Lebar Interval</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan pembacaan visual grafik fungsi trigonometri dengan metode penaksiran numerik dasar untuk akar tak istimewa, perhitungan panjang total himpunan solusi, dan rasio cakupan ambang (duty cycle).</p>

  <details>
  <summary><h3>A. Pembacaan grafik terhadap garis ambang y = a</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembacaan grafik terhadap garis ambang y = a dalam kerangka Metode Grafik dan Penaksiran Lebar Interval.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan interval solusi pertidaksamaan f(x) &gt; a atau f(x) ≤ a langsung dari sketsa grafik y = f(x) dan garis horizontal y = a.</p>

  <h4>Poin bahasan</h4>
  <p>Arti geometris f(x) &gt; a sebagai segmen kurva tepat di atas garis y = a; pembacaan absis titik potong sebagai batas interval; identifikasi cepat asimtot vertikal dari grafik tan, cot, sec, csc.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S = {x in D | kurva y = f(x) berada di atas garis y = a} untuk f(x) &gt; a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar satu periode penuh kurva y = f(x) dengan titik puncak, lembah, nol, dan asimtot. 2. Tarik garis horizontal y = a. 3. Proyeksi vertikal semua segmen kurva di atas/bawah garis ke sumbu x. 4. Sesuaikan kurung terbuka/tertutup (Axler, 2017).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik y = 2sin x - 1 terhadap sumbu x (y = 0) memotong di pi/6 dan 5pi/6 dalam [0, 2pi); bagian kurva di atas sumbu x langsung terbaca (pi/6, 5pi/6). Latihan: gunakan sketsa grafik untuk menentukan solusi cos(2x) ≤ -1/2 pada [0, pi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti aljabar eksak untuk sudut istimewa, melainkan berperan sebagai alat verifikasi dan intuisi.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 2.C namun pada koordinat Kartesius alih-alih lingkaran satuan (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai y pada titik puncak alih-alih absis x pada titik potong saat menuliskan interval solusi.</p>
  </details>

  <details>
  <summary><h3>B. Perpotongan dua kurva y = f(x) dan y = g(x)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah perpotongan dua kurva y = f(x) dan y = g(x) dalam kerangka Metode Grafik dan Penaksiran Lebar Interval.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan himpunan solusi f(x) &gt; g(x) dengan mencari titik potong kedua kurva dan membandingkan posisi relatifnya.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep selisih vertikal d(x) = f(x) - g(x); perubahan dominasi kurva di setiap titik potong transversal; kasus singgungan (kurva hanya menyentuh lalu memantul tanpa bertukar posisi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f(x) &gt; g(x) ⇔ kurva f berada di atas kurva g ⇔ d(x) = f(x) - g(x) &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sketsa kedua kurva pada sistem sumbu yang sama di domain D. 2. Tandai seluruh absis perpotongan f(x) = g(x). 3. Di tiap subinterval, identifikasi kurva mana yang lebih tinggi. 4. Perhatikan titik singgung agar tidak menganggap selalu ada pertukaran tanda (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 2pi), grafik y = sin x dan y = cos x berpotongan di pi/4 dan 5pi/4; kurva sin x di atas cos x pada (pi/4, 5pi/4). Untuk y = sin x dan y = 1, kurva hanya bersinggungan di pi/2 tanpa melintas. Latihan: bandingkan grafik y = sin x dan y = sin(2x) pada [0, pi] untuk menyelesaikan sin(2x) &gt; sin x.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya kurva satu variabel yang mudah disketsa atau dihitung secara elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 10.D dan mempersiapkan perbandingan fungsi non-trigonometri seperti sin x vs x (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap titik perpotongan selalu diikuti pertukaran kurva atas dan bawah (mengabaikan titik singgung).</p>
  </details>

  <details>
  <summary><h3>C. Penaksiran akar batas dengan metode bagi dua (bisection)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah penaksiran akar batas dengan metode bagi dua (bisection) dalam kerangka Metode Grafik dan Penaksiran Lebar Interval.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir batas interval solusi dari pertidaksamaan transenden atau sudut non-istimewa dengan ketelitian terkendali.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat perubahan tanda f(a) - g(a) dan f(b) - g(b) berlawanan (Teorema Nilai Antara); iterasi titik tengah m = (a + b)/2; batas galat |x* - m_n| ≤ (b - a)/2^n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>h(x) = f(x) - g(x); jika h(a)*h(b) &lt; 0, maka akar x* in (a, b); iterasi m = (a+b)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk fungsi selisih h(x) = f(x) - g(x) yang kontinu pada [a, b]. 2. Verifikasi h(a)*h(b) &lt; 0. 3. Hitung titik tengah m dan tanda h(m). 4. Ganti ujung interval yang tandanya sama dengan h(m). 5. Hentikan saat lebar interval ≤ 2*epsilon (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaksir akar x* dari cos x = x (batas untuk cos x &gt; x pada [0, pi/2]). Pada [0, 1]: h(0) = 1 &gt; 0, h(1) ≈ -0.4597 &lt; 0. Iterasi: m_1 = 0.5 → h(0.5) ≈ 0.3776 &gt; 0; m_2 = 0.75 → h(0.75) ≈ -0.0183 &lt; 0; m_3 = 0.625 → h(0.625) ≈ 0.1860 &gt; 0; m_4 = 0.6875 → h(0.6875) ≈ 0.0853 &gt; 0; jadi x* ≈ 0.74 (eksak ≈ 0.7391). Latihan: lakukan 3 iterasi bagi dua untuk sin x = 0.4 pada [0, pi/2].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya metode bagi dua elementer; metode Newton-Raphson berada di luar cakupan prakalulus buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Subbab 3.E ketika batas tidak dapat dinyatakan dalam arcsin/arccos/arctan sederhana (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan metode bagi dua melewati titik asimtot tan x di pi/2 sehingga menyangka perubahan tanda + ke - menandakan akar.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan panjang total himpunan solusi dalam satu periode</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah perhitungan panjang total himpunan solusi dalam satu periode dalam kerangka Metode Grafik dan Penaksiran Lebar Interval.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran total (jumlah panjang seluruh komponen interval saling lepas) himpunan solusi pada domain terbatas.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi panjang interval mu((a, b)) = mu([a, b]) = b - a; sifat penjumlahan pada interval saling lepas; panjang titik terisolasi bernilai 0; efek penskalaan 1/|omega| terhadap panjang total.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L_total = sum_{i=1}^m (b_i - a_i) untuk interval I_i saling lepas; status ujung terbuka/tertutup tidak mengubah panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan himpunan solusi sudah dalam bentuk kanonik (saling lepas dan terurut). 2. Hitung b_i - a_i untuk tiap interval. 3. Jumlahkan seluruh panjang tersebut. 4. Cek bahwa 0 ≤ L_total ≤ panjang domain D (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi |sin x| ≤ 1/2 pada [0, 2pi) adalah [0, pi/6] U [5pi/6, 7pi/6] U [11pi/6, 2pi). Panjang total = pi/6 + pi/3 + pi/6 = 2pi/3. Bandingkan dengan |sin(3x)| ≤ 1/2 pada [0, 2pi): panjang total tetap 2pi/3 karena 3 siklus × (2pi/9) = 2pi/3! Latihan: hitung panjang total solusi cos x &gt; -1/2 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori ukuran Lebesgue abstrak; cukup panjang gabungan hingga interval elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metrik rasio cakupan pada Subbab 16.E dan durasi aktif pada Bab 18 (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan panjang interval yang saling tumpang tindih sehingga menghasilkan total panjang melebihi 2pi.</p>
  </details>

  <details>
  <summary><h3>E. Rasio cakupan (duty cycle) ambang pada sinyal periodik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah rasio cakupan (duty cycle) ambang pada sinyal periodik dalam kerangka Metode Grafik dan Penaksiran Lebar Interval.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung proporsi waktu atau sudut dalam satu periode ketika nilai fungsi trigonometri melampaui ambang tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus duty cycle eta = L_total / T; sifat invariansi eta terhadap frekuensi omega dan pergeseran fase phi; rumus tertutup untuk sin(x) &gt; a: eta = (pi - 2*arcsin(a))/(2pi) = 1/2 - arcsin(a)/pi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>eta = L_total / T in [0, 1]; persen cakupan = 100% * eta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang total solusi L_total dalam satu periode penuh T. 2. Bagi L_total dengan T. 3. Nyatakan dalam pecahan eksak dan persentase. 4. Gunakan simetri untuk mengecek (mis. a = 0 selalu memberi eta = 50%) (Sullivan, 2020).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sin x ≥ sqrt(3)/2, L_total = 2pi/3 - pi/3 = pi/3, sehingga eta = (pi/3)/(2pi) = 1/6 ≈ 16.67%. Untuk sin x ≥ 1/2, L_total = 2pi/3, sehingga eta = 1/3 ≈ 33.33%. Latihan: hitung duty cycle untuk |cos(5x)| ≤ sqrt(2)/2 dan jelaskan mengapa hasilnya tidak bergantung pada angka 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya rasio cakupan untuk sinyal sinus/kosinus tunggal atau transformasi linearnya.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung kuantitatif langsung menuju Bab 18 (Aplikasi Rentang Aman) (Sullivan, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi panjang solusi pada domain [0, 2pi) dengan pi alih-alih 2pi sehingga memperoleh rasio dua kali lipat dari seharusnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pertidaksamaan Klasik dan Analisis Sudut Segitiga</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pertidaksamaan trigonometri analitik klasik yang berlaku universal (seperti sin x &lt; x &lt; tan x dan pertidaksamaan Jordan) serta pertidaksamaan sudut segitiga A + B + C = pi merujuk pada Andreescu dan Feng (2005) serta Gelfand dan Saul (2001).</p>

  <details>
  <summary><h3>A. Pertidaksamaan dasar sin x &lt; x &lt; tan x untuk 0 &lt; x &lt; pi/2</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan dasar sin x &lt; x &lt; tan x untuk 0 &lt; x &lt; pi/2 dalam kerangka Pertidaksamaan Klasik dan Analisis Sudut Segitiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara geometris perbandingan luas pada lingkaran satuan bahwa sin x &lt; x &lt; tan x berlaku untuk seluruh sudut lancip positif.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan luas tiga bangun bersarang: segitiga OAP (luas (1/2)sin x), juring lingkaran OAP (luas (1/2)x), dan segitiga siku-siku besar OAT (luas (1/2)tan x); konsekuensi batas cos x &lt; sin x / x &lt; 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 &lt; x &lt; pi/2 (x dalam radian): 0 &lt; sin x &lt; x &lt; tan x; akibatnya cos x &lt; (sin x)/x &lt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar lingkaran satuan berjari-jari 1 dengan sudut pusat x in (0, pi/2) dalam radian. 2. Hitung luas segitiga dalam = (1/2)sin x, luas juring = (1/2)x, dan luas segitiga luar = (1/2)tan x. 3. Dari ketidaksamaan luas bersarang, kalikan 2 untuk memperoleh sin x &lt; x &lt; tan x. 4. Bagi dengan sin x &gt; 0 dan balik untuk mendapat cos x &lt; (sin x)/x &lt; 1 (Gelfand &amp; Saul, 2001).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji x = pi/6 ≈ 0.5236: sin(pi/6) = 0.5 &lt; 0.5236 &lt; tan(pi/6) ≈ 0.5774. Cek akibat: cos(pi/6) ≈ 0.8660 &lt; 0.5/0.5236 ≈ 0.9549 &lt; 1. Latihan: gunakan sin x &lt; x untuk membuktikan bahwa tidak ada x &gt; 0 yang memenuhi sin x = 1.1x.</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib dalam satuan radian; pernyataan ini salah dalam derajat (mis. sin 30 deg = 0.5 &lt; 30, tetapi tan 89 deg ≈ 57.3 &lt; 89!).</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi klasik yang mendasari hampiran sudut kecil pendulum di Bab 18.C (Andreescu &amp; Feng, 2005).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pertidaksamaan sin x &lt; x &lt; tan x dengan memasukkan sudut x dalam derajat.</p>
  </details>

  <details>
  <summary><h3>B. Pertidaksamaan Jordan (2/pi)x ≤ sin x pada [0, pi/2]</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan jordan (2/pi)x ≤ sin x pada [0, pi/2] dalam kerangka Pertidaksamaan Klasik dan Analisis Sudut Segitiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan batas bawah linear terbaik bagi sin x pada sudut lancip [0, pi/2] beserta interpretasi tali busur cekung.</p>

  <h4>Poin bahasan</h4>
  <p>Geometri tali busur yang menghubungkan (0, 0) ke (pi/2, 1) pada grafik cekung ke bawah y = sin x; verifikasi titik kesamaan hanya di x = 0 dan x = pi/2; perbandingan terhadap batas atas sin x ≤ x.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ x ≤ pi/2: (2/pi)x ≤ sin x ≤ x; kesamaan kiri di x = 0 atau pi/2, kesamaan kanan di x = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi bahwa grafik y = sin x cekung ke bawah pada [0, pi/2] (kemiringan menurun). 2. Bentuk persamaan garis tali busur dari (0, 0) ke (pi/2, 1) yaitu y = (2/pi)x. 3. Karena kurva berada di atas tali busur, simpulkan (2/pi)x ≤ sin x. 4. Uji titik tengah x = pi/4 untuk verifikasi numerik (Andreescu &amp; Feng, 2005).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = pi/4 ≈ 0.7854: (2/pi)(pi/4) = 0.5 ≤ sin(pi/4) ≈ 0.7071 ≤ 0.7854. Pada x = pi/6: 1/3 ≈ 0.3333 ≤ 0.5 ≤ 0.5236. Latihan: gunakan batas Jordan untuk membuktikan sin(pi/10) ≥ 0.2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti kecekungan tanpa kalkulus cukup memakai intuisi geometri tali busur dan tabel kemiringan secant.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas atas Subbab 17.A menjadi pengapit dua sisi bagi sinus (Andreescu &amp; Feng, 2005).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan (2/pi)x ≤ sin x pada x &gt; pi/2 (mis. x = pi memberi 2 ≤ 0, salah fatal).</p>
  </details>

  <details>
  <summary><h3>C. Pertidaksamaan sudut segitiga A + B + C = pi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pertidaksamaan sudut segitiga a + b + c = pi dalam kerangka Pertidaksamaan Klasik dan Analisis Sudut Segitiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan hubungan A + B + C = pi untuk menyederhanakan dan membuktikan pertidaksamaan trigonometri pada segitiga sembarang.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas reduksi sin C = sin(A + B) dan cos C = -cos(A + B); transformasi jumlah kosinus menjadi bentuk terfaktor; kasus khusus segitiga lancip vs tumpul.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada segitiga ABC: A, B, C &gt; 0 dan A + B + C = pi; sin(A/2) &gt; 0, cos(A/2) &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan salah satu sudut (biasanya C) sebagai pi - (A + B). 2. Ubah dua suku pertama memakai rumus jumlah-ke-hasil kali. 3. Keluarkan faktor positif sin(C/2) atau cos(C/2). 4. Manfaatkan batas -1 ≤ cos((A-B)/2) ≤ 1 (Andreescu &amp; Feng, 2005).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan sin A + sin B &gt; sin C pada segitiga ABC. Karena A+B+C = pi, sin A + sin B = 2 sin((A+B)/2) cos((A-B)/2) = 2 cos(C/2) cos((A-B)/2), sedangkan sin C = 2 sin(C/2) cos(C/2). Karena cos(C/2) &gt; 0, cukup buktikan cos((A-B)/2) &gt; sin(C/2) = cos((A+B)/2), yang benar karena 0 ≤ |A-B|/2 &lt; (A+B)/2 &lt; pi/2 dan kosinus turun ketat di [0, pi/2]. Latihan: uji ketidaksamaan tan A + tan B + tan C &gt; 0 untuk segitiga lancip.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sudut dalam segitiga Euclidean (jumlah pi).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus jumlah-ke-hasil kali dari Subbab 10.C pada konteks geometri segitiga (Andreescu &amp; Feng, 2005).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cos A &gt; 0 selalu benar untuk setiap sudut segitiga, padahal pada segitiga tumpul salah satu kosinus bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>D. Pembuktian cos A + cos B + cos C ≤ 3/2</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembuktian cos a + cos b + cos c ≤ 3/2 dalam kerangka Pertidaksamaan Klasik dan Analisis Sudut Segitiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan pertidaksamaan klasik maksimum jumlah kosinus sudut segitiga dan menentukan kapan kesamaan tercapai.</p>

  <h4>Poin bahasan</h4>
  <p>Dua metode bukti: (1) reduksi ke bentuk kuadrat dalam cos(C/2) atau sin(C/2); (2) bentuk identitas cos A + cos B + cos C = 1 + 4 sin(A/2) sin(B/2) sin(C/2) digabung AM-GM. Kasus kesamaan tepat saat A = B = C = pi/3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A + cos B + cos C ≤ 3/2 pada setiap segitiga ABC; kesamaan ⇔ segitiga sama sisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan cos A + cos B = 2 cos((A+B)/2) cos((A-B)/2) = 2 sin(C/2) cos((A-B)/2). 2. Gunakan cos C = 1 - 2sin^2(C/2). 3. Dari cos((A-B)/2) ≤ 1, peroleh cos A + cos B + cos C ≤ 1 + 2sin(C/2) - 2sin^2(C/2). 4. Lengkapi kuadrat: 3/2 - 2(sin(C/2) - 1/2)^2 ≤ 3/2 (Andreescu &amp; Feng, 2005).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga siku-siku (90, 60, 30) memberi 0 + 0.5 + 0.8660 = 1.3660 &lt; 1.5. Segitiga sama sisi (60, 60, 60) memberi 0.5 + 0.5 + 0.5 = 1.5 (kesamaan). Latihan: gunakan langkah kuadrat di atas untuk menentukan batas bawah cos A + cos B + cos C pada segitiga tak degenerasi (jawaban: &gt; 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bukti aljabar-trigonometri elementer tanpa menggunakan teorema Jensen multivariabel.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh puncak penggunaan identitas sudut setengah dan kuadrat dalam pembuktian ketidaksamaan (Andreescu &amp; Feng, 2005).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan ≤ 3/2 tanpa membuktikan syarat tercapainya kesamaan (sin(C/2) = 1/2 dan A = B).</p>
  </details>

  <details>
  <summary><h3>E. Optimasi sederhana berbasis pertidaksamaan trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah optimasi sederhana berbasis pertidaksamaan trigonometri dalam kerangka Pertidaksamaan Klasik dan Analisis Sudut Segitiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai maksimum dan minimum ekspresi trigonometri menggunakan pertidaksamaan AM-GM dan Cauchy-Schwarz.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk a sin^2 x + b csc^2 x ≥ 2 sqrt(ab) untuk sin x ≠ 0; bentuk a sin x + b cos x ≤ sqrt(a^2 + b^2); pemeriksaan wajib apakah nilai yang menghasilkan kesamaan benar-benar dapat dicapai oleh x.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AM-GM: (u + v)/2 ≥ sqrt(uv) untuk u, v ≥ 0; kesamaan ⇔ u = v.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan setiap suku bernilai non-negatif sebelum memakai AM-GM. 2. Terapkan pertidaksamaan untuk memperoleh batas bawah/atas. 3. Selesaikan syarat kesamaan u = v untuk mencari sudut x yang nyata. 4. Jika x tidak ada di domain real, batas tersebut tidak tercapai (bukan nilai minimum sejati) (Andreescu &amp; Feng, 2005).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cari nilai minimum 4 sin^2 x + csc^2 x untuk sin x ≠ 0. Dengan AM-GM: ≥ 2 sqrt(4 sin^2 x * csc^2 x) = 4. Syarat kesamaan: 4 sin^2 x = 1/sin^2 x ⇔ sin^4 x = 1/4 ⇔ sin^2 x = 1/2 (tercapai di x = pi/4 + k*pi/2). Latihan: periksa apakah nilai minimum 9 sin^2 x + csc^2 x sama dengan 6 atau lebih besar (petunjuk: cek apakah sin^2 x = 1/3 mungkin).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya optimasi elementer tanpa turunan (kalkulus).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 9.B (Cauchy-Schwarz) dengan teknik olimpiade ringan (Andreescu &amp; Feng, 2005).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan AM-GM pada sin^2 x + 4 csc^2 x dan langsung menjawab minimum 4 tanpa menyadari syarat kesamaan sin^2 x = 2 mustahil dipenuhi.</p>
  </details>

  <details>
  <summary><h3>F. Pemeriksaan kasus kesamaan (equality case)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeriksaan kasus kesamaan (equality case) dalam kerangka Pertidaksamaan Klasik dan Analisis Sudut Segitiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan klaim batas ekstrem dengan membuktikan keberadaan titik sudut yang benar-benar mencapai tanda sama dengan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan antara batas (bound) dan ekstrem (maximum/minimum); contoh jebakan batas longgar; uji balik seluruh syarat kesamaan secara bersamaan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>m adalah minimum sejati f pada D ⇔ (forall x in D, f(x) ≥ m) DAN (exists x_0 in D, f(x_0) = m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dari setiap langkah pertidaksamaan yang digunakan, catat syarat kesamaannya. 2. Cari irisan seluruh syarat kesamaan tersebut di dalam domain D. 3. Substitusikan titik x_0 yang ditemukan ke ekspresi asli untuk memastikan nilainya tepat sama dengan batas (Andreescu &amp; Feng, 2005).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sin^2 x + 4 csc^2 x, AM-GM memberi ≥ 4 (batas sah), namun syarat kesamaan sin^2 x = 2 mustahil! Minimum sejatinya dicapai di ujung rentang sin^2 x = 1 yaitu 1 + 4 = 5 (karena g(t) = t + 4/t turun ketat pada (0, 1]). Latihan: tentukan nilai minimum sejati cos^2 x + 9 sec^2 x (jawaban: 10, bukan 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya pemeriksaan kesamaan untuk pertidaksamaan trigonometri elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan standar rigor pembuktian matematika yang utuh (Andreescu &amp; Feng, 2005).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bukti f(x) ≥ m sudah cukup untuk menyimpulkan bahwa m adalah nilai minimum fungsi f.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Terbatas pada Rentang Aman dan Batas Operasional</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan pertidaksamaan trigonometri ke beberapa kasus fisis-teknis terisolasi yang berfokus pada penentuan interval aman atau ambang kerja. Pemodelan lengkap sistem periodik tetap berada di Buku 08.</p>

  <details>
  <summary><h3>A. Rentang waktu aman simpangan getaran harmonik sederhana</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah rentang waktu aman simpangan getaran harmonik sederhana dalam kerangka Aplikasi Terbatas pada Rentang Aman dan Batas Operasional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan interval waktu t dalam satu periode ketika simpangan osilasi x(t) = A sin(omega*t + phi) tetap berada di dalam batas toleransi |x(t)| ≤ x_max.</p>

  <h4>Poin bahasan</h4>
  <p>Translasi kendala fisis ke pertidaksamaan |sin(omega*t + phi)| ≤ x_max / A; identifikasi durasi aman total per periode; interpretasi satuan detik dan radian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x(t) = A sin(omega*t + phi); syarat aman |x(t)| ≤ x_max ⇔ |sin(omega*t + phi)| ≤ x_max/A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan satuan omega dalam rad/s dan A &gt; 0. 2. Bagi batas x_max dengan A; jika x_max ≥ A, seluruh waktu aman. 3. Selesaikan pertidaksamaan nilai mutlak (Bab 12.A) dalam u = omega*t + phi. 4. Kembalikan ke waktu t in [0, T] (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x(t) = 10 sin(pi*t) cm dengan batas aman |x(t)| ≤ 5 cm pada t in [0, 2] s. Didapat |sin(pi*t)| ≤ 1/2 ⇒ pi*t in [0, pi/6] U [5pi/6, 7pi/6] U [11pi/6, 2pi], sehingga t in [0, 1/6] U [5/6, 7/6] U [11/6, 2] s (total 2/3 s aman per siklus 2 s). Latihan: tentukan durasi aman dalam satu periode jika batas diperketat menjadi |x(t)| ≤ 5 sqrt(2) cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas redaman, resonansi, maupun penurunan hukum Hooke; fokus murni pada penyelesaian pertidaksamaan waktunya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7, 12, dan 16.E pada kasus kinematika sederhana (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa satuan omega (rad/s vs derajat/s) sebelum membagi interval sudut dengan omega.</p>
  </details>

  <details>
  <summary><h3>B. Sudut elevasi pencahayaan dan ambang efisiensi panel surya</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah sudut elevasi pencahayaan dan ambang efisiensi panel surya dalam kerangka Aplikasi Terbatas pada Rentang Aman dan Batas Operasional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rentang sudut elevasi matahari theta yang menjaga komponen intensitas tegak lurus I(theta) = I_0 sin theta berada di atas ambang daya.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum proyeksi kosinus sudut datang atau sinus elevasi; konversi syarat I(theta) ≥ eta * I_0 menjadi sin theta ≥ eta; pembatasan domain fisis theta in [0, pi] (di atas cakrawala).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I(theta) = I_0 sin theta untuk theta in [0, pi]; ambang I(theta) ≥ I_min ⇔ sin theta ≥ I_min / I_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan domain fisis sudut elevasi [0, pi]. 2. Normalisasi rasio I_min/I_0 in [0, 1]. 3. Selesaikan sin theta ≥ r pada [0, pi] untuk mendapat [arcsin(r), pi - arcsin(r)]. 4. Hitung lebar sudut kerja efektif pi - 2*arcsin(r) (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panel horizontal butuh minimal 50% intensitas puncak I_0, sehingga sin theta ≥ 0.5 ⇒ theta in [pi/6, 5pi/6] (30 derajat sampai 150 derajat). Latihan: tentukan rentang sudut elevasi agar intensitas minimal 86.6% dari I_0.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan atenuasi atmosfer dan kemiringan atap tiga dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung pertidaksamaan sinus dasar Bab 3.A dengan domain fisis [0, pi] (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan + 2k*pi ke jawaban sudut elevasi fisis padahal matahari hanya berada di atas cakrawala pada [0, pi].</p>
  </details>

  <details>
  <summary><h3>C. Batas keabsahan hampiran sudut kecil pendulum</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah batas keabsahan hampiran sudut kecil pendulum dalam kerangka Aplikasi Terbatas pada Rentang Aman dan Batas Operasional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rentang sudut simpangan maksimum theta_0 agar galat relatif antara sin theta dan theta tetap di bawah toleransi tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan hampiran sin theta ≈ theta dari Bab 17.A; definisi galat relatif e(theta) = |theta - sin theta| / |sin theta| (atau terhadap theta); penaksiran ambang theta untuk toleransi 1% dan 5%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>e(theta) = (theta - sin theta)/theta ≤ tol untuk 0 &lt; theta &lt; pi/2; karena sin theta &lt; theta, tanda mutlak hilang untuk theta &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan batas toleransi galat relatif dalam bentuk desimal (mis. 0.01 untuk 1%). 2. Uji beberapa sudut acuan dalam radian memakai kalkulator atau deret Taylor sin theta ≈ theta - theta^3/6. 3. Peroleh batas atas |theta| ≤ theta_max. 4. Konversikan theta_max ke derajat bila diperlukan (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan pendekatan theta^2/6 ≤ 0.01, didapat theta ≤ sqrt(0.06) ≈ 0.2449 rad ≈ 14.0 derajat (eksak: pada 0.244 rad, (0.244 - sin 0.244)/0.244 ≈ 0.99%). Untuk toleransi 5%, theta ≤ sqrt(0.30) ≈ 0.548 rad ≈ 31.4 derajat. Latihan: cek galat relatif sin theta terhadap theta tepat pada theta = pi/12 (15 derajat).</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan formal deret Taylor tidak diwajibkan; cukup dipakai sebagai penaksir dibandingkan uji langsung nilai sin theta.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan praktis dari ketidaksamaan klasik Bab 17.A (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sudut 15 derajat langsung ke rumus theta^2/6 ≤ tol tanpa mengonversinya ke radian (pi/12 ≈ 0.2618 rad).</p>
  </details>

  <details>
  <summary><h3>D. Interval sudut pandang tanpa halangan optik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah interval sudut pandang tanpa halangan optik dalam kerangka Aplikasi Terbatas pada Rentang Aman dan Batas Operasional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rentang sudut elevasi atau azimut kamera/sensor ketika tinggi garis pandang harus melampaui rintangan dengan kendala sudut.</p>

  <h4>Poin bahasan</h4>
  <p>Pemodelan jarak horizontal d dan tinggi rintangan h melalui tan theta ≥ h/d; kombinasi dua syarat (batas bawah rintangan dan batas atas ruang pandang) menjadi sistem pertidaksamaan tangen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>h_min/d ≤ tan theta ≤ h_max/d dengan theta in (-pi/2, pi/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan masing-masing rintangan sebagai batas pada tan theta. 2. Selesaikan masing-masing menggunakan arctan pada domain fisis (-pi/2, pi/2). 3. Ambil irisan interval apabila terdapat beberapa rintangan sekaligus (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor pada jarak horizontal d = 10 m harus melewati pagar setinggi 5.77 m (tan theta ≥ 0.577) dan tidak melampaui plafon setinggi 10 m (tan theta ≤ 1.0). Solusi: [arctan(0.577), arctan(1.0)] ≈ [pi/6, pi/4] (30 derajat sampai 45 derajat). Latihan: tentukan rentang sudut bila tinggi pagar naik menjadi 17.32 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembiasan optik atau kelengkungan bumi.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5.A–5.B dan sistem irisan Bab 14.A (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sudut elevasi selalu bisa diperluas hingga pi/2 untuk objek yang berjarak horizontal d &gt; 0.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi satuan radian, detik, dan pembulatan konservatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah interpretasi satuan radian, detik, dan pembulatan konservatif dalam kerangka Aplikasi Terbatas pada Rentang Aman dan Batas Operasional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan hasil akhir pertidaksamaan aplikasi ditulis dalam satuan fisis yang benar dengan arah pembulatan yang menjaga keamanan batas.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan pembulatan matematis terdekat (nearest) vs pembulatan ke dalam interval (inward/conservative rounding); aturan bahwa untuk batas aman [a, b], a dibulatkan ke ATAS dan b dibulatkan ke BAWAH.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika [a_eksak, b_eksak] adalah interval aman, maka [ceil_d(a_eksak), floor_d(b_eksak)] tetap berada sepenuhnya di dalam interval aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan seluruh batas interval ke satuan akhir yang diminta soal (detik, derajat, atau meter). 2. Untuk batas aman, bulatkan ujung kiri ke atas dan ujung kanan ke bawah. 3. Uji balik nilai hasil pembulatan ke dalam pertidaksamaan awal untuk memastikan margin keselamatan tidak terlanggar (Stewart dkk., 2016).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika batas aman sudut adalah [0.5236, 2.6180] rad ([30.00 deg, 150.00 deg]), atau [0.6435, 2.4981] rad, pembulatan 2 desimal yang konservatif adalah [0.65, 2.49] rad (bukan [0.64, 2.50] yang keluar sedikit dari daerah aman). Latihan: bulatkan konservatif ke 1 desimal derajat rentang aman [arcsin(0.6), pi - arcsin(0.6)].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya kaidah pelaporan akhir pada soal aplikasi pertidaksamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 sebelum sintesis diagnosis kesalahan di Bab 19 (Stewart dkk., 2016).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan ujung interval keluar sehingga titik uji tepat pada angka hasil pembulatan justru melanggar ambang batas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Diagnosis Kesalahan Umum, Verifikasi, dan Studi Kasus Sintesis</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum kesalahan tersering dalam penyelesaian pertidaksamaan trigonometri, merumuskan protokol verifikasi 4 langkah, dan memandu satu studi kasus sintesis lengkap dari perumusan domain hingga audit hasil akhir.</p>

  <details>
  <summary><h3>A. Kesalahan membagi atau mengalikan dengan ekspresi bertanda berubah</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesalahan membagi atau mengalikan dengan ekspresi bertanda berubah dalam kerangka Diagnosis Kesalahan Umum, Verifikasi, dan Studi Kasus Sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi dan memperbaiki kesalahan fatal akibat membagi atau mengalikan kedua ruas pertidaksamaan dengan sin x, cos x, atau ekspresi penyebut bertanda tidak tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Audit contoh salah: membagi sin 2x &gt; sin x dengan sin x; mengalikan (cos x - 1)/sin x &gt; 0 dengan sin x; membandingkan himpunan solusi yang hilang atau muncul secara semu; aturan pengganti berupa pemfaktoran dan tabel tanda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip urutan: jika a &gt; b dan c &lt; 0, maka ac &lt; bc; jika tanda c bergantung pada x, pemisahan kasus wajib dilakukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa setiap langkah aljabar dari baris ke baris: tandai setiap pembagian atau perkalian yang memuat variabel x. 2. Tanyakan apakah ekspresi tersebut selalu &gt; 0 di seluruh domain efektif. 3. Jika tidak, batalkan langkah itu, pindahkan semua suku ke kiri, faktorkan, dan gunakan tabel tanda (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang siswa menyelesaikan sin x cos x ≥ (1/2) sin x dengan mencoret sin x sehingga mendapat cos x ≥ 1/2 ([0, pi/3] U [5pi/3, 2pi)). Padahal sin x = 0 (yaitu 0, pi) juga solusi, dan saat sin x &lt; 0 (yaitu (pi, 2pi)) tandanya berbalik menjadi cos x ≤ 1/2, memberi (pi, 5pi/3]! Solusi benar: [0, pi/3] U [pi, 5pi/3]. Latihan: perbaiki pengerjaan salah '1/cos x &lt; 2 ⇒ 1 &lt; 2cos x ⇒ cos x &gt; 1/2'.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya audit kesalahan aljabar arah ketidaksamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum peringatan dari Bab 1.D, 6.A, 10.B, dan 11.E (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima pengerjaan yang 'kebetulan' benar di Kuadran I tanpa menguji Kuadran II, III, dan IV.</p>
  </details>

  <details>
  <summary><h3>B. Kesalahan batas ujung: asimtot tertutup dan titik nol hilang</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesalahan batas ujung: asimtot tertutup dan titik nol hilang dalam kerangka Diagnosis Kesalahan Umum, Verifikasi, dan Studi Kasus Sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit seluruh tanda kurung siku/biasa dan keberadaan titik terisolasi pada himpunan solusi pertidaksamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Empat sumber salah ujung: (1) menutup titik asimtot tan/cot/sec/csc; (2) menutup akar penyebut pecahan; (3) melupakan titik batas domain 0 atau 2pi; (4) membuang titik nol terisolasi pada tanda ≥ atau ≤.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar cek ujung: {x | Q(x) = 0} selalu terbuka; {x | P(x) = 0 dan Q(x) ≠ 0} tertutup hanya untuk ≤ / ≥.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lingkari seluruh kurung siku '[' dan ']' pada jawaban akhir. 2. Substitusikan masing-masing nilai tersebut ke fungsi awal: pastikan terdefinisi dan memenuhi tanda. 3. Lingkari seluruh titik pembuat nol penyebut dan asimtot: pastikan tidak satu pun masuk ke interval. 4. Cek batas ujung domain D (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim solusi tan x ≤ 1 di [0, 2pi) tertulis [0, pi/4] U [pi/2, 5pi/4] — kurung siku di pi/2 salah fatal dan interval (3pi/2, 2pi) hilang. Jawaban benar: [0, pi/4] U (pi/2, 5pi/4] U (3pi/2, 2pi). Latihan: audit kurung pada jawaban [0, pi/2] U [3pi/2, 2pi] untuk csc x * sin x ≥ 0 pada [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidaksamaan multi-variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan disiplin domain dari Bab 1.B, 2.E, 5, 6, dan 11.C (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tan x * cot x = 1 sehingga menulis solusi tan x * cot x ≥ 1 pada [0, 2pi) sebagai seluruh [0, 2pi) padahal semua kelipatan pi/2 terlarang.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan penggabungan interval dan lompatan periode</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesalahan penggabungan interval dan lompatan periode dalam kerangka Diagnosis Kesalahan Umum, Verifikasi, dan Studi Kasus Sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesalahan ketika menulis solusi umum berindeks k in Z serta penggabungan komponen yang terpisah oleh asimtot atau daerah negatif.</p>

  <h4>Poin bahasan</h4>
  <p>Kesalahan memakai + 2k*pi untuk tangen/kotangen; kesalahan menggabungkan (-pi/2, pi/4) dan (pi/4, 3pi/4) melompati pi/2; kesalahan lupa memetakan u ke x saat menggunakan domain [0, 2pi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_tan = pi, T_sin = 2pi, T_{sin(nx)} = 2pi/|n|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan periode pada rumus solusi umum dengan periode asli fungsi di soal. 2. Pastikan dua interval yang digabung tidak mengapit titik terlarang. 3. Uji solusi umum dengan k = -1, 0, dan 1 untuk memverifikasi kelengkapan cabang (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk tan(2x) &gt; 0, seorang siswa menulis (0 + 2k*pi, pi/4 + 2k*pi), melewatkan 3 dari 4 cabang di dalam [0, 2pi). Periode benar adalah pi/2 sehingga solusi umumnya (k*pi/2, pi/4 + k*pi/2). Latihan: periksa klaim solusi umum (pi/6 + 2k*pi, 5pi/6 + 2k*pi) untuk |sin x| &gt; 1/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya audit konsistensi periodisitas dan penggabungan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaudit penerapan Bab 5.D, 7.B, dan Bab 15 (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek solusi hanya pada k = 0 sehingga periode yang terlalu besar tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>D. Protokol verifikasi 4 langkah sebelum finalisasi jawaban</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah protokol verifikasi 4 langkah sebelum finalisasi jawaban dalam kerangka Diagnosis Kesalahan Umum, Verifikasi, dan Studi Kasus Sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa ringkas empat tahap (Domain – Batas – Uji Interior – Periodisitas) pada setiap penyelesaian pertidaksamaan trigonometri.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah 1 Domain (seluruh penyebut tak nol dan radicand ≥ 0); Langkah 2 Batas (seluruh akar dan asimtot terurut, kurung benar); Langkah 3 Uji Interior (satu titik uji di tiap interval diterima dan ditolak); Langkah 4 Periodisitas &amp; Kanonik (seluruh cabang terwakili tanpa tumpang tindih).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist D-B-U-P: Domain → Batas → Uji Interior → Periodisitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi D_eff sebelum mulai dan di akhir. 2. Cocokkan status terbuka/tertutup setiap batas dengan ekspresi asli. 3. Substitusikan minimal satu titik dari setiap interval masuk dan setiap interval keluar ke ekspresi asli. 4. Rapikan notasi ke bentuk kanonik (Bab 15.E) (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji klaim salah (0, pi/3) U (2pi/3, pi) untuk sistem sin x &gt; 0 dan cos x &lt; 1/2 di [0, pi]. Uji x = pi/6 memberi sin = 1/2 &gt; 0 tetapi cos = sqrt(3)/2 &gt; 1/2 (gagal!). Uji x = pi/2 memberi sin = 1 &gt; 0 dan cos = 0 &lt; 1/2 (memenuhi, tetapi hilang dari klaim!). Dengan D-B-U-P, solusi dikoreksi menjadi (pi/3, pi). Latihan: jalankan D-B-U-P pada solusi klaim [0, pi/2) untuk tan x &gt; 0 di [0, 2pi).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai protokol mutu mandiri bagi seluruh soal dalam Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik verifikasi Bab 1.E dan 13.E menjadi satu prosedur final (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah uji pada subinterval yang ditolak sehingga busur solusi tambahan yang terlewat tidak pernah ditemukan.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus sintesis: pertidaksamaan rasional-mutlak campuran</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah studi kasus sintesis: pertidaksamaan rasional-mutlak campuran dalam kerangka Diagnosis Kesalahan Umum, Verifikasi, dan Studi Kasus Sintesis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan secara utuh satu soal sintesis yang memadukan nilai mutlak, reduksi batas, tabel tanda rasional, dan protokol D-B-U-P.</p>

  <h4>Poin bahasan</h4>
  <p>Soal sintesis: (|2cos x - 1| - 1) / (sin x - cos x) ≤ 0 pada [0, 2pi); pemetaan seluruh titik kritis pembilang dan penyebut; konstruksi tabel tanda 5 subinterval; pemeriksaan nilai ujung, titik terisolasi {0}, dan verifikasi D-B-U-P.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>LHS = (|2cos x - 1| - 1) / (sin x - cos x); domain efektif: [0, 2pi) \ {pi/4, 5pi/4}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan penyebut nol: sin x = cos x ⇔ x in {pi/4, 5pi/4} (terbuka). 2. Cari nol pembilang: |2cos x - 1| = 1 ⇔ cos x = 1 (x = 0) atau cos x = 0 (x = pi/2, 3pi/2), semuanya tertutup. 3. Urutkan titik kritis: 0 (●), pi/4 (o), pi/2 (●), 5pi/4 (o), 3pi/2 (●). 4. Uji tanda tiap subinterval langsung ke LHS: (0, pi/4) via pi/6 → (-)/(-) = (+); (pi/4, pi/2) via pi/3 → (-)/(+) = (-); (pi/2, 5pi/4) via pi → (+)/(+) = (+); (5pi/4, 3pi/2) via 4pi/3 → (+)/(-) = (-); (3pi/2, 2pi) via 5pi/3 → (-)/(-) = (+). 5. Gabungkan daerah bertanda (-) bersama titik nol pembilang yang valid: {0} U (pi/4, pi/2] U (5pi/4, 3pi/2] (Abramson dkk., 2021).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi: di x = 0 didapat (|2 - 1| - 1)/(0 - 1) = 0 ≤ 0 (sah); di x = pi/3 didapat (0 - 1)/(sqrt(3)/2 - 1/2) &lt; 0 (sah); di x = pi didapat (| -2 - 1| - 1)/(0 + 1) = 2 &gt; 0 (tertolak); di x = 4pi/3 didapat (| -1 - 1| - 1)/(-sqrt(3)/2 + 1/2) = 1/(-0.366) &lt; 0 (sah); di x = 5pi/3 didapat (0 - 1)/(-sqrt(3)/2 - 1/2) &gt; 0 (tertolak). Latihan: selesaikan variasi (|2sin x - 1| - 1)/(sin x + cos x) ≥ 0 pada [0, 2pi) memakai protokol D-B-U-P.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintesis ini berada pada domain [0, 2pi) dan mengakhiri keseluruhan materi Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 1, 2, 10.D, 11, 12, dan 19.D dalam satu alur penyelesaian lengkap (Abramson dkk., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak tanda pembilang |2cos x - 1| - 1 berganti selang-seling tanpa melakukan uji nilai langsung di setiap subinterval.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh referensi di bawah ini telah diverifikasi terhadap katalog penerbit resmi dan digunakan secara langsung dalam perancangan konsep, metode, notasi, serta latihan Buku 15.</p>
<ol>
  <li>Abramson, J., Falduto, V., Gross, R., Lippman, D., Rasmussen, M., Norwood, R., Belloit, N., Whipple, H., Magnier, J.-M., &amp; Fernandez, C. (2021). <em>Algebra and Trigonometry 2e</em>. OpenStax, Rice University. ISBN 978-1-71149-404-3. (Bab 9: <em>Trigonometric Identities and Equations</em>, khususnya 9.5 <em>Solving Trigonometric Equations</em>).</li>
  <li>Andreescu, T., &amp; Feng, Z. (2005). <em>103 Trigonometry Problems: From the Training of the USA IMO Team</em>. Birkhäuser Boston. ISBN 978-0-8176-4334-6.</li>
  <li>Axler, S. (2017). <em>Precalculus: A Prelude to Calculus</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-1-119-32151-4 (cetak 978-1-119-05581-5). (Bab 4–5: fungsi dan aljabar trigonometri).</li>
  <li>Gelfand, I. M., &amp; Saul, M. (2001). <em>Trigonometry</em>. Birkhäuser Boston. ISBN 978-3-7643-3914-2.</li>
  <li>Stewart, J., Redlin, L., &amp; Watson, S. (2016). <em>Precalculus: Mathematics for Calculus</em> (7th ed.). Cengage Learning. ISBN 978-1-305-07175-9.</li>
  <li>Sullivan, M. (2020). <em>Precalculus</em> (11th ed.). Pearson. ISBN 978-0-13-518940-5. (Bab 6–7: fungsi trigonometri dan trigonometri analitik; metode tabel tanda pertidaksamaan).</li>
</ol>
</details>
